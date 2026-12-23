"""AgentTrial web API (FastAPI). No login: visitors paste an MCP server link.

Run (Windows or Ubuntu, from the project folder):
  python -m uvicorn api.app:app --app-dir src --port 8000
Then open http://127.0.0.1:8000  (the built frontend in web/dist is served at /).
"""

import asyncio
import json

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from engine.connect import ConnectError, connect, list_target_tools, safe_url
from engine.instant_check import instant_check
from engine.llm import LLM, EnvError, SetupError
from engine.safety import classify_tool
from engine.settings import RESULTS_DIR, ROOT, load_env

load_env()
from . import jobs  # noqa: E402  (reads AGENTTRIAL_WEB_* settings after .env is loaded)
from .guard import RateLimiter, Rejected, check_url, clean_headers  # noqa: E402

app = FastAPI(title="AgentTrial", docs_url="/api/docs", openapi_url="/api/openapi.json")
check_limit = RateLimiter(30, 3600, "30 checks per hour")
shared_limit = RateLimiter(2, 86400, "2 scans per day on our shared free AI key; add your own free key for more")
own_key_limit = RateLimiter(10, 86400, "10 scans per day")
FINISHED = {"done", "stopped", "failed"}


class Target(BaseModel):
    url: str = Field(max_length=2000)
    headers: dict[str, str] = Field(default_factory=dict)


class AiKey(BaseModel):
    provider: str = Field(pattern="^(groq|gemini)$")
    key: str = Field(min_length=10, max_length=300)


class ScanRequest(Target):
    confirmed_tools: list[str] = Field(default_factory=list, max_length=200)
    agree: bool = False  # "I own this server or I am allowed to test it"
    ai: AiKey | None = None  # the visitor's own free AI key; used for this scan only, never saved


def visitor(request: Request):
    return request.client.host if request.client else "unknown"


@app.exception_handler(Rejected)
async def rejected(_, err: Rejected):
    return JSONResponse({"error": str(err)}, status_code=400)


@app.exception_handler(ConnectError)
async def connect_failed(_, err: ConnectError):
    return JSONResponse({"error": str(err)}, status_code=422)


@app.get("/api/health")
async def health():
    return {"ok": True, "shared_models": jobs.SHARED_MODELS, "own_key_models": jobs.PROVIDER_MODELS,
            "tasks_per_scan": jobs.WEB_TASKS}


@app.post("/api/check")
async def check(body: Target, request: Request):
    """Connect, list tools with safety labels, run the Instant Check. Seconds, no AI."""
    url, headers = check_url(body.url), clean_headers(body.headers)
    check_limit.hit(visitor(request))
    async with connect(url, headers) as client:
        tools = await list_target_tools(client)
    return {"target": safe_url(url), "instant": instant_check(tools),
            "tools": [{"name": t["name"], "description": t["description"], "safety": classify_tool(t),
                       "inputs": list(t["input_schema"].get("properties", {}))} for t in tools]}


@app.post("/api/scans")
async def start_scan(body: ScanRequest, request: Request):
    if not body.agree:
        raise Rejected("Please confirm you own this server or are allowed to test it.")
    url, headers = check_url(body.url), clean_headers(body.headers)
    keys = {body.ai.provider: body.ai.key.strip()} if body.ai else {}
    if keys:
        await check_ai_key(keys)
    (own_key_limit if keys else shared_limit).hit(visitor(request))
    job = jobs.start(url, headers, body.confirmed_tools, keys)
    return {"id": job.id}


async def check_ai_key(keys):
    """Try the visitor's key before the scan starts, so a typo fails in seconds, not minutes."""
    try:
        await asyncio.to_thread(LLM(keys=keys).verify_models, jobs.models_for(keys))
    except (SetupError, EnvError) as err:
        raise Rejected(str(err)) from None


@app.get("/api/scans/{job_id}")
async def scan_status(job_id: str):
    job = jobs.jobs.get(job_id)
    view = jobs.load_view(job_id)
    if not job and not view:
        return JSONResponse({"error": "No scan with this id."}, status_code=404)
    return {"job": job.summary() if job else {"id": job_id, "status": view["status"]}, "result": view}


@app.get("/api/scans/{job_id}/events")
async def scan_events(job_id: str, after: int = -1):
    """Server-Sent Events: one 'data: {...}' line per progress event, until the scan ends."""
    job = jobs.jobs.get(job_id)
    if not job:
        return JSONResponse({"error": "This scan is not running (it may have finished: load its results)."}, status_code=404)

    async def stream():
        sent = after
        while True:
            async with job.changed:  # events are added under this lock, so none can slip past
                if len(job.events) - 1 <= sent:
                    try:
                        await asyncio.wait_for(job.changed.wait(), timeout=15)
                    except TimeoutError:
                        pass
                new = job.events[sent + 1:]
            if not new:
                yield ": keep-alive\n\n"  # comment line keeps proxies from closing the stream
            for event in new:
                yield f"data: {json.dumps(event, default=str)}\n\n"
                sent = event["seq"]
                if event["step"] == "status" and event["data"] in FINISHED:
                    return

    return StreamingResponse(stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache"})


@app.get("/api/scans/{job_id}/report.md")
async def report_file(job_id: str):
    path = RESULTS_DIR / job_id / "report.md"
    if not jobs.load_view(job_id) or not path.exists():
        return JSONResponse({"error": "No report for this scan."}, status_code=404)
    return FileResponse(path, media_type="text/markdown", filename=f"agenttrial-{job_id}.md")


WEB_DIST = ROOT / "web" / "dist"
if WEB_DIST.exists():
    app.mount("/assets", StaticFiles(directory=WEB_DIST / "assets"), name="assets")

    @app.get("/{path:path}", include_in_schema=False)
    async def frontend(path: str):
        """Single-page app: real files if they exist, else index.html (the app's router decides)."""
        file = (WEB_DIST / path).resolve()
        if path and file.is_file() and WEB_DIST.resolve() in file.parents:
            return FileResponse(file)
        return FileResponse(WEB_DIST / "index.html")
