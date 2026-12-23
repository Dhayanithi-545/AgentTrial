# AgentTrial

Tests whether real AI agents can use an MCP server, finds **why** they fail, rewrites the weak tool descriptions, and **proves** the rewrite helps on tasks the fixer never saw.

```
target server -> list tools -> safety filter -> agent runs tasks -> judge -> metrics
             -> fixer rewrites descriptions -> re-run same tasks -> before/after report
```

## Folders

```
AgentTrial/
├── src/          the app code (src/engine/ = the engine, src/agenttrial.py = command line)
├── data/         test tasks
├── tests/        offline tests
├── .claude/      Claude Code skills for this project
└── README.md, GUIDE.md, PROGRESS.html, requirements.txt, .env.example
```

Not in git (stay on your PC only): `results/` (scan reports), `reports/` and `research_notes/` (private research), `.cache/`, `.venv/`, `.env`.

## Files

| File | What it is |
|---|---|
| `src/agenttrial.py` | The command line: `tools`, `scan`, `draft-tasks`. |
| `src/engine/` | The engine, one small module per job: connect, safety, llm, task_builder, task_check, runner, judge, metrics, fixer, report, and `pipeline.py` (LangGraph graph that links them). |
| `src/practice_server.py` | A small billing MCP server with deliberately weak tool descriptions. Our practice target. |
| `data/tasks.json` | 24 test tasks for the practice server (14 tuning, 10 held-out). |
| `tests/test_agenttrial.py` | Offline tests for the judge, safety filter, metrics, fixer and runner. |
| `GUIDE.md` | Decisions, glossary, file map and learning log. |
| `PROGRESS.html` | Build progress page. Open it in a browser. |

## Setup (Windows PowerShell / Ubuntu bash)

```bash
python -m venv .venv
.venv\Scripts\activate          # Ubuntu: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env          # Ubuntu: cp .env.example .env   then add your keys
```

## Use

```bash
python -m unittest discover tests -v              # offline tests, no keys needed
python src/agenttrial.py tools                    # see tools exactly as the agent sees them
python src/agenttrial.py tools --target https://learn.microsoft.com/api/mcp    # any public MCP server
python src/agenttrial.py check --target https://learn.microsoft.com/api/mcp    # Instant Check: grade descriptions in seconds, no AI
python src/agenttrial.py scan --models mock       # offline demo with a keyword baseline (not an AI)
python src/agenttrial.py scan --tasks data/tasks.json --trials 3          # your own hand-written tasks
python src/agenttrial.py auto --target https://learn.microsoft.com/api/mcp     # AI writes + checks tasks, then scans
python src/agenttrial.py auto --target URL --tasks-only                         # only build tasks, to review them
```

Each scan writes `results/<date-time>/report.md`, `results.json`, `tasks.json` and `patch.json` (the suggested fixes).

`auto` = the Task Builder AI explores the server and writes tasks, Task Check test-calls each one and drops bad ones, then the scan runs. AI-written tasks are labelled as such in the report.

Model names change often. If a name is retired, the scan stops at once and lists the models that exist.

### Servers that need a login

Secrets come from environment variables (put them in `.env`), never from the command line:

```bash
python src/agenttrial.py tools --target https://api.githubcopilot.com/mcp/ --token-env GITHUB_TOKEN   # Authorization: Bearer ...
python src/agenttrial.py tools --target URL --header-env X-API-Key=MY_KEY                           # any header name
```

If connecting fails, you get one plain sentence: needs a login, wrong path, not an MCP server, or not reachable.

### Tools marked "likely-read-only" or "unsure"

They are not called until you confirm them: `--allow-tools name1,name2`. Write tools are never called on remote servers.

## Web app

```bash
cd web && npm install && npm run build && cd ..               # build the frontend once (Node 20+)
python -m uvicorn api.app:app --app-dir src --port 8000      # then open http://127.0.0.1:8000
```

The frontend (`web/`, React + TypeScript + Vite, designed with Hallmark's Wayfind theme) is served by the API from `web/dist`.
For frontend work: run the API on port 8000, then `cd web && npm run dev` (Vite forwards `/api` to it).

API (also at `/api/docs`): `POST /api/check` (tools + Instant Check, no AI), `POST /api/scans` (start a full scan),
`GET /api/scans/{id}/events` (live progress), `GET /api/scans/{id}` (results), `GET /api/scans/{id}/report.md`.

Web settings (optional, in `.env`, see `.env.example`): `AGENTTRIAL_PUBLIC_URL`, `AGENTTRIAL_WEB_MODELS`,
`AGENTTRIAL_WEB_TASKS` (default 8), `AGENTTRIAL_WEB_TRIALS` (default 1).

- Only public `https` links are accepted; private and internal addresses are blocked.
- Server logins: a token/header, or **Sign in with the server** (OAuth) when it offers it. Kept in memory only.
- AI: visitors use our shared free key (2 scans per day) or paste **their own free Groq or Gemini key**
  (checked first, used for that scan only, never saved; 10 scans per day).
- Limits: 30 checks per hour per visitor, 2 scans running at once, 45 s per tool call, 30 min per scan.

## Deploy (one container)

```bash
docker build -t agenttrial .
docker run -p 8000:8000 --env-file .env -e AGENTTRIAL_PUBLIC_URL=https://your-domain agenttrial
```

Run **one** worker: scans, live progress and sign-ins live in memory. Reports are saved in `results/`
(mount it as a volume to keep them). Any host that runs a Docker container works (Render, Fly.io, Railway, a VPS).
Put it behind HTTPS: OAuth sign-in needs an https `AGENTTRIAL_PUBLIC_URL` in production.

## Safety

- Only tools that are clearly read-only reach the agent. Write and unknown tools are skipped. `--allow-write` works only for local servers you own.
- Remote servers are called at most once per second. Every scan has a hard budget of AI calls and tokens.
- Tool results are passed to the model as data, never as instructions.
- AgentTrial is not a security scanner. No fuzzing or probing.
