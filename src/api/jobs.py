"""Scan jobs for the web app: run the pipeline in the background and keep its progress.

Each job has an id, a status (queued, running, done, stopped, failed) and a list of
progress events the browser streams. Results are saved in results/<id>/ (view.json
for the website, plus the usual report.md / results.json). Login headers live only
in memory while the job runs and are never written to disk.
"""

import asyncio
import json
import logging
import os
import secrets
import time

from engine.connect import ConnectError, safe_url
from engine.judge import describe_rule, expected_steps
from engine.llm import BudgetExceeded, EnvError, QuotaExceeded, SetupError
from engine.pipeline import run_scan, summaries
from engine.settings import RESULTS_DIR

log = logging.getLogger("agenttrial.jobs")
# Models per provider, checked 2026-12-23 (they must support tool calling on a free key).
PROVIDER_MODELS = {
    "groq": ["groq:openai/gpt-oss-20b", "groq:qwen/qwen3.8-27b"],
    "gemini": ["gemini:gemini-3.5-flash-lite", "gemini:gemini-3.1-flash-lite"],  # preview models: 20 requests/day
}
SHARED_MODELS = [m.strip() for m in os.environ.get(
    "AGENTTRIAL_WEB_MODELS", "groq:openai/gpt-oss-20b,gemini:gemini-3.5-flash-lite").split(",") if m.strip()]
WEB_TASKS = int(os.environ.get("AGENTTRIAL_WEB_TASKS", "8"))     # small: free AI tiers allow ~100 calls/day/model
WEB_TRIALS = int(os.environ.get("AGENTTRIAL_WEB_TRIALS", "1"))
MAX_RUNNING = 2
MAX_SCAN_SECONDS = 1800  # nothing may hang forever
KNOWN_ERRORS = (ConnectError, SetupError, QuotaExceeded, EnvError, BudgetExceeded)
running = asyncio.Semaphore(MAX_RUNNING)
jobs = {}


def models_for(keys):
    """A visitor's own key runs that provider's models; no key runs the shared models."""
    if keys:
        provider = next(iter(keys))
        return PROVIDER_MODELS[provider]
    return SHARED_MODELS


class Job:
    def __init__(self, url, headers, confirmed, keys=None, auth=None):
        self.id = secrets.token_urlsafe(9)
        self.url, self.headers, self.confirmed, self.auth = url, headers, confirmed, auth
        self.keys = dict(keys or {})  # visitor's AI key: memory only, cleared when the scan ends
        self.models = models_for(self.keys)
        self.status, self.error, self.created = "queued", None, time.time()
        self.events = []
        self.changed = asyncio.Condition()

    async def emit(self, step, item):
        if step == "run":
            item = compact_run(item, None)
        elif step == "tasks":
            item = [task_view(t) for t in item]
        event = {"seq": len(self.events), "step": step, "data": item}
        async with self.changed:
            self.events.append(event)
            self.changed.notify_all()

    def summary(self):
        return {"id": self.id, "status": self.status, "error": self.error, "target": safe_url(self.url),
                "events": len(self.events), "created": self.created}


def start(url, headers, confirmed, keys=None, auth=None):
    job = Job(url, headers, confirmed, keys, auth)
    jobs[job.id] = job
    asyncio.get_running_loop().create_task(run(job))
    return job


async def run(job):
    loop = asyncio.get_running_loop()
    # The pipeline calls emit() from normal code, so we schedule the async version.
    emit = lambda step, item: loop.create_task(job.emit(step, item))  # noqa: E731
    out_dir = RESULTS_DIR / job.id
    builder = job.models[-1] if not job.keys else job.models[0]  # shared: Gemini writes tasks, saving Groq calls
    inputs = {"target": job.url, "models": job.models, "trials": WEB_TRIALS, "confirmed": job.confirmed,
              "allow_write": False, "tasks": [], "task_count": WEB_TASKS, "builder_model": builder,
              "fixer_model": builder, "out_dir": str(out_dir)}
    async with running:
        job.status = "running"
        await job.emit("status", "running")
        try:
            async with asyncio.timeout(MAX_SCAN_SECONDS):
                final, llm = await run_scan(inputs, job.headers, emit, keys=job.keys, auth=job.auth)
            job.status = "done" if final.get("before_runs") else "stopped"
            job.error = final.get("stop_reason")
            save_view(out_dir, job, final, llm)
        except KNOWN_ERRORS as err:
            job.status, job.error = "failed", str(err)
        except TimeoutError:
            job.status, job.error = "failed", f"The scan took longer than {MAX_SCAN_SECONDS // 60} minutes and was stopped."
        except Exception:  # noqa: BLE001 - a visitor must never see a raw Python error
            log.exception("scan %s crashed", job.id)
            job.status, job.error = "failed", "Something went wrong on our side. Please try again later."
        finally:
            job.headers, job.keys, job.auth = {}, {}, None  # forget login details and AI keys when the scan ends
        await asyncio.sleep(0)  # let queued progress events land first
        await job.emit("status", job.status)


def save_view(out_dir, job, final, llm):
    """Everything the results page needs, in one JSON file."""
    view = {"id": job.id, "target": safe_url(job.url), "status": job.status, "stop_reason": final.get("stop_reason"),
            "models": job.models, "trials": WEB_TRIALS, "instant": final.get("instant"), "own_key": bool(job.keys),
            "tools": [{"name": t["name"], "description": t["description"]} for t in final.get("all_tools", [])],
            "tested_tools": [t["name"] for t in final.get("tools", [])],
            "tasks": [task_view(t) for t in final.get("tasks", [])],
            "dropped": final.get("dropped", []), "fixes": final.get("fixes", {}),
            "runs": [compact_run(r, "before") for r in final.get("before_runs", [])]
                    + [compact_run(r, "after") for r in final.get("after_runs", [])],
            "llm": {"calls": llm.calls, "tokens": llm.tokens}}
    if final.get("before_runs"):
        view["scores"] = summaries(final)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "view.json").write_text(json.dumps(view, indent=1, default=list), encoding="utf-8")


def compact_run(run, phase):
    """A run for the browser: every call with a short output, and the judge's reason."""
    return {"phase": phase, "task_id": run["task_id"], "model": run["model"], "trial": run["trial"],
            "passed": run["passed"], "label": run["label"], "why": run.get("why", ""), "steps": run["steps"],
            "calls": [{"tool": c["tool"], "args": c["args"], "is_error": c["is_error"], "output": c["output"][:300]}
                      for c in run["calls"]],
            "answer": (run.get("answer") or "")[:400]}


def task_view(task):
    """A task for the browser: the request and the expected calls with their rules in plain words."""
    steps = expected_steps(task)
    return {"id": task["id"], "split": task["split"], "task": task["task"],
            "expected": [alt["tool"] for step in steps for alt in step],
            "steps": [[{"tool": alt["tool"], "args": {k: describe_rule(v) for k, v in alt["args"].items()}}
                       for alt in step] for step in steps]}


def load_view(job_id):
    """Saved results, also after a server restart."""
    if not job_id.replace("-", "").replace("_", "").isalnum():
        return None
    path = RESULTS_DIR / job_id / "view.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
