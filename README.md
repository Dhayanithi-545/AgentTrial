# AgentTrial

Tests whether real AI agents can use an MCP server, finds **why** they fail, rewrites the weak tool descriptions, and **proves** the rewrite helps on tasks the fixer never saw.

```
target server -> list tools -> safety filter -> agent runs tasks -> judge -> metrics
             -> fixer rewrites descriptions -> re-run same tasks -> before/after report
```

## Files (that's all of them)

| File | What it is |
|---|---|
| `agenttrial.py` | The whole engine and the command line. Sections 1–9, read top to bottom. |
| `practice_server.py` | A small billing MCP server with deliberately weak tool descriptions. Our practice target. |
| `tasks.json` | 24 test tasks for the practice server (14 tuning, 10 held-out). |
| `test_agenttrial.py` | Offline tests for the judge, safety filter, metrics, fixer and runner. |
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
python -m unittest -v                         # offline tests, no keys needed
python agenttrial.py tools                    # see tools exactly as the agent sees them
python agenttrial.py scan --models mock       # offline demo with a keyword baseline (not an AI)
python agenttrial.py scan --models groq:llama-3.3-70b-versatile,gemini:gemini-2.5-flash-lite --trials 3
python agenttrial.py draft-tasks --model groq:llama-3.3-70b-versatile --target "python my_server.py"
```

Each scan writes `results/<date-time>/report.md`, `results.json` and `patch.json` (the suggested fixes).

Model names change often. Check the provider's model list if a name fails.

## Safety

- Only tools that are clearly read-only reach the agent. Write and unknown tools are skipped. `--allow-write` works only for local servers you own.
- Remote servers are called at most once per second. Every scan has a hard budget of AI calls and tokens.
- Tool results are passed to the model as data, never as instructions.
- AgentTrial is not a security scanner. No fuzzing or probing.
