# AgentTrial Guide

One file for everything that is not code: status, how the files connect, decisions, words, and what we learned.

## Status (2026-12-20)

Built and tested offline: practice server, connector, safety filter, 24 tasks, agent runner, judge, metrics, fixer, before/after proof, report, command line, task drafting.

**Not done yet (needs you):**
1. **A real-model scan.** No API key was on this machine. Put your Groq and Gemini keys in `.env`, then run the scan command in the README. This is the first real proof.
2. **Review `data/tasks.json`.** You are the human reviewer. Bad tasks give false scores.
3. **Real third-party targets (phase 9).** You must approve each server first (see the safety skill).
4. **Web page (phase 8b).** Skipped on purpose to keep files minimal. The CLI + `report.md` is enough for a done-for-you service.

## How the files connect

```
src/practice_server.py  or any MCP server URL (+ optional login header)
        │  MCP (stdio or Streamable HTTP)
        ▼
src/agenttrial.py   command line: tools, scan, draft-tasks
        │ uses
        ▼
src/engine/
  settings  folders, providers, limits, .env, certificates (truststore)
  connect   connect + login headers + clear errors (diagnose), list tools, call a tool
  safety    read-only / likely-read-only / unsure / write
  llm       AI calls: cache, rate limit, budget, model check
  runner    agent loop: model → tool call → result → repeat   ◄── data/tasks.json
  judge     fixed rules: pass/fail + failure label
  metrics   scores, ranges, before/after compare
  task_builder  AI agent: explore the server with safe calls, write tasks
  task_check    rules: test-call each task, drop bad ones
  fixer     AI agent: rewrite weak descriptions (tuning failures only)
  instant_check rules: grade descriptions and inputs, look-alike tools, token size (no AI)
  pipeline  LangGraph graph: inspect (+ Instant Check) → build → check → run → fix → re-run → report
  report    results/<date>/report.md, results.json, patch.json

tests/test_agenttrial.py checks safety, connect, judge, metrics, fixer, runner offline.
```

### File cards

**src/agenttrial.py**: the command line only. Reads options, builds login headers from env vars, calls the engine, prints clear "Stopped: ..." messages.
- Try it: `python src/agenttrial.py tools --target https://learn.microsoft.com/api/mcp`

**src/engine/connect.py**: talks to MCP servers.
- Main parts: `connect()` (opens with a 30 s limit; on failure `diagnose()` sends one small request and explains: needs login, wrong path, not MCP, unreachable), `safe_url()` (hides secrets in reports), `call_target()` (only allowlisted tools).
- What could break: a new MCP SDK version renames the transport function; servers that only speak the old SSE transport.

**src/engine/safety.py**: decides which tools may be called.
- Main parts: `classify_tool()`: first verb in the name decides; danger words (delete, pay, send...) anywhere mean write; server hints only count together with the name. `allowed_tools()`: read-only always; likely-read-only/unsure only if the user confirms; write never on remote servers.
- What could break: an odd tool name with no known verb is "unsure" (safe side, but the user must confirm).

**src/engine/llm.py**: one function for all AI providers (OpenAI format), cache, rate limit, retries, budget. `verify_models()` stops early if a model name is retired. `SetupError` = wrong key or model (no retry).

**src/engine/pipeline.py**: the LangGraph graph. Each step is a node; they share one state dict. `run_scan()` connects, runs the graph and returns the final state. Used by the CLI now and the web app later.
- What could break: a LangGraph major version changes `StateGraph`; a node returning a key not in `ScanState`.

**src/engine/task_builder.py** (AI agent): `explore()` runs up to 10 model-proposed safe calls to learn real data; `write_tasks()` writes tasks with rules (`["exact"]`, `{"contains": [...]}`, `{"any": true}`) plus `example_args`. `parse_json()` keeps whole items if a reply was cut off.

**src/engine/task_check.py** (rules): drops tasks that name the tool, use made-up arguments, break their own rules, or fail / return almost nothing when test-called.

**src/engine/runner.py, judge.py, metrics.py, fixer.py, report.py**: the same logic as before, moved out of the old single file. `run_all()` now takes a `progress` function so the web app can stream progress.

**src/practice_server.py**: our weak practice target.
- 8 billing tools that work correctly but have bad descriptions (vague, look-alike pairs, unstated formats, useless errors). `refund_invoice` is a write tool, so it must be skipped.
- Try it: `python src/agenttrial.py tools`

**data/tasks.json**: 24 tasks. Each has the request, the expected tool calls, and acceptable values. Steps can list alternatives (e.g. `find_customer` or `list_customers`). `"expected_calls": []` means "the right move is to call nothing".

**tests/test_agenttrial.py**: 21 offline tests. Run `python -m unittest discover tests -v`.

## Decisions

Made by Claude while you were away. Change any of them; each says when to revisit.

| Date | Decision | Options considered | Chosen | Why | Revisit if |
|---|---|---|---|---|---|
| 12-20 | Language | Python, TypeScript, Rust | Python | You know it; the official MCP SDK and eval tools are strongest in Python | Clients need a TS package |
| 12-20 | File layout | many modules; few files | 1 engine file + 1 server + 1 test file | You asked for the fewest files; sections inside the file keep it readable | The engine passes ~1,200 lines (done 12-22: split into `src/engine/` for the web app) |
| 12-20 | Calling AI models | provider SDKs; LiteLLM; plain HTTP | Plain HTTP (`urllib`) to the OpenAI-compatible endpoint | Groq, Gemini, OpenRouter, Cerebras all support it; zero extra dependencies | A provider drops that format |
| 12-20 | Dependencies | many; minimal | Only `mcp` | Fewer things to break or explain | — |
| 12-20 | Storage | SQLite; JSON files | JSON files in `results/` | Simple to open and explain | You run hundreds of scans |
| 12-20 | Tests | pytest; unittest | `unittest` (built in) | No extra dependency | — |
| 12-20 | Judge | AI judge; rules | Rules only (BFCL-style loose string match, no made-up args) | Repeatable and unbiased; an AI judge can be wrong | — |
| 12-20 | Fixer input | give it task text; only failure summaries | Only failure summaries + tool definitions + sample outputs | It cannot copy the test, so held-out proof stays honest | — |
| 12-20 | Accept a fix | always; only if held-out does not drop | Only if held-out does not drop | Research showed rewrites often overfit | — |
| 12-20 | Default models | many | `groq:llama-3.3-70b-versatile`, `gemini:gemini-2.5-flash-lite` | Both listed as free with tool calling in our research | Names retire; check provider lists |
| 12-20 | Offline baseline | none; keyword "mock" | `mock` keyword baseline | Lets you run the whole pipeline with no key; clearly labelled "not an AI" | — |
| 12-20 | Interface | CLI; web app | CLI only | Minimal files; done-for-you service only needs a report | Clients want self-serve |
| 12-20 | Git | branch + merge per phase; commit to main | Commit to `main` per phase and push | You were away and asked me not to stop; nothing to merge | You are back: use branches again |
| 12-20 | Folders (your request) | flat; `src/` `data/` `tests/` | `src/` code, `data/` tasks, `tests/` tests | Easy to see what is code, data and checks | — |
| 12-20 | Private files (your request) | commit; ignore | `reports/`, `research_notes/`, `results/` git-ignored and removed from GitHub | Private research and client data stay on your PC (older commits still hold the research) | — |
| 12-20 | Removed `AGENTTRIAL_SKILLS_INSTALL.md` | keep; remove | Remove | Skills are installed; fewer files (it stays in git history) | — |
| 12-22 | Agents (your pick) | plain Python; LangGraph + LangChain | LangGraph + LangChain | You chose it: one clear graph with live progress per step | It slows us down or breaks often |
| 12-22 | Number of AI agents (your request: "right amount") | 8; 3 | 3: Task Builder, Test Agent, Fixer. Other 7 steps use rules | Each AI agent does a job only AI can do; safety, checks, judge and report must be predictable | Task quality is too low with one builder |
| 12-22 | App stack (Claude picked, you asked) | Python API + TS React; all TypeScript | Python (FastAPI + LangGraph) backend, TypeScript React (Vite) frontend, designed with Hallmark | Engine is Python and tested; LangGraph is strongest in Python; TS is best for a real frontend | — |
| 12-22 | Who pays AI calls (your pick) | our free keys + limit; users bring key | Our free Groq/Gemini keys with a daily limit per visitor; optional own key | No-login site must work at once | Free limits run out |
| 12-22 | Interface | CLI only | CLI + no-login web app | Real servers need self-serve checks (replaces 12-20 "CLI only") | — |
| 12-22 | HTTPS certificates | turn off strict check; truststore | `truststore` (asks Windows/Ubuntu, like a browser) | Office network certificate broke every AI call on Python 3.14 | — |
| 12-22 | Safety labels | 3 labels; 4 labels | read-only / likely-read-only / unsure / write; user confirms the middle two | Old filter blocked good tools on 4 of 6 real servers | — |
| 12-22 | Default models | Llama 3.3 70B + Gemini | `groq:openai/gpt-oss-120b`, `groq:qwen/qwen3.8-27b` | Llama 3.3 70B retired on Groq; only Groq key works now; 2 model families | Groq list changes |
| 12-22 | Research folders (your request) | private; public | `reports/`, `research_notes/` pushed to GitHub (checked: no secrets) | You asked to publish them | — |
| 12-22 | LangChain part | add langchain-openai model wrapper; only langchain-core (comes with LangGraph) | Only `langgraph` (+ `langchain-core`) | Our `llm.py` already has cache, rate limit, budget; a second model layer would duplicate it | We need LangChain tools/agents |
| 12-22 | Free-text argument rules | exact only; contains words; AI judge | `{"contains": [...]}` and `{"any": true}` rules, still checked by fixed code | Search queries can't match exactly; judge must stay repeatable | — |
| 12-23 | Who pays AI calls (your update: "I can't afford keys") | shared only; visitor key only; both | Both: visitor's own free Groq/Gemini key (checked first, memory only) or shared free key (2/day) | Free tiers are ~100 calls/day per model; a scan needs ~60 | — |
| 12-23 | Server sign-in | tokens only; OAuth with stored tokens; OAuth in memory | MCP SDK `OAuthApp`, in-memory store, anonymous session cookie | No accounts; nothing secret on disk | You add accounts |
| 12-23 | Frontend look | dealt themes | Hallmark theme Wayfind (light, Chivo Mono self-hosted, ink borders) | A live departures board fits a live scan; self-hosted font avoids a Google call per visitor | — |
| 12-23 | Time limits | none; per call; per scan | 45 s per tool call, 30 min per web scan | A hung tool call froze a real scan | — |
| 12-23 | Deploy | many services; one container | One Docker container, one worker | Jobs and sign-ins live in memory | Traffic needs more than one worker |
| 12-22 | Judge stays rules | — | LangGraph agents never decide pass/fail | Pass/fail must be repeatable and trusted | — |

## Glossary

- **Agent**: an AI model that can call tools, not just chat.
- **MCP (Model Context Protocol)**: a standard way for agents to connect to products. A product publishes an **MCP server** that lists **tools**.
- **Tool metadata**: what the agent sees for each tool: name, description, input schema. Never the code.
- **Input schema**: the list of inputs a tool takes, with types.
- **Annotations / readOnlyHint**: labels a server puts on tools ("this only reads"). Only hints: a server can be wrong.
- **Target**: the MCP server we test.
- **Task**: a realistic request plus the tool calls we expect.
- **Run / trial**: one model trying one task once. We repeat each task several times (trials) because models are random.
- **Override**: replacing a tool's description in memory before showing it to the model. The real server is not changed.
- **Tuning set / held-out set**: tasks the fixer may learn from / tasks it never sees. Held-out results are the honest proof.
- **Failure labels**: `WRONG_TOOL`, `BAD_ARGS`, `UNCLEAR_ERROR` (got an error, could not recover), `NO_TOOL_USED`, `TOO_MANY_STEPS`, `ENV_ERROR` (rate limit or network; not counted), `MISSING_INFO` (set by a human).
- **Precision / recall (per tool)**: precision = when the agent called this tool, how often it was right. Recall = when this tool was needed, how often the agent picked it.
- **Confusion table**: which tool the agent picked instead of the right one.
- **Wilson range**: an honest "likely between X% and Y%" for small samples.
- **Pass all trials (pass^k)**: share of tasks that passed every trial. Shows reliability, not luck.
- **Paired compare**: the same task, model and trial before vs after: how many got fixed, how many broke.
- **Cache**: saved AI replies, so re-running the same thing costs nothing.
- **Streamable HTTP**: the current way an MCP server talks over the web (one URL, usually ending in `/mcp`).
- **HTTP status**: a number a web server sends back. 200 = ok, 401 = login needed, 404 = nothing here, 405 = this URL does not accept that request.
- **Bearer token / API key header**: a secret sent with each request to prove who you are. We read it from an environment variable, never from code.
- **OAuth**: a "Log in with..." flow where the user signs in on the provider's page and we get a token. Planned for phase F.
- **Certificate (HTTPS)**: proof that a website is who it says it is. Office networks often use their own, which Python may reject.
- **truststore**: a small library that lets Python check certificates the way Windows / Ubuntu do.
- **LangGraph**: a library to build a program as a graph of steps (nodes) that share one state. We use it to link the scan steps and stream progress.
- **Node / state / edge (LangGraph)**: node = one step; state = the shared dict of results; edge = which step runs next (can depend on the state).
- **Task Builder**: our AI agent that explores a server and writes test tasks.
- **Task Check**: fixed rules that test-call each task and drop the bad ones.
- **Dry run**: calling the expected tool once with example inputs to prove a task can succeed.
- **Keyword baseline (`mock`)**: picks the tool whose words match the request most. Not an AI. Shows how much the description words matter.

## Learning log

### Phase 0: interview and research (2026-12-14)
Built: research on MCP, evaluation methods, competitors, free AI tiers. Skills rewritten from research.
Learned: agents see only metadata; tools to test agents exist and are often free; our edge is the done-for-you service plus held-out proof.

### Phases 1–8: design to command line (2026-12-20)
Built: everything in "Status" above, in 4 code/data files.
Learned:
- The MCP Python SDK v2 renamed `FastMCP` to `MCPServer`, and errors must use `ToolError` or the message is hidden from the agent.
- Tests caught two real bugs: the safety filter missed "Sends", and calls made in the wrong order were mislabelled `BAD_ARGS`.
- First offline result: the keyword baseline passed 15 of 48 runs (31%, likely 20–45%) on the weak practice server.
- A hand-written fix made the keyword baseline **worse** (held-out 8 → 3), and the tool honestly marked it "NOT recommended". Longer descriptions add misleading words for a keyword matcher. Real models may behave differently, which is exactly what a real scan must show.

Open questions:
- How do real free models score on the practice server, before and after the AI fixer?
- Are the default model names still live on Groq and Gemini?
- Which 3 public servers will you approve for phase 9?

Next: add your keys, run a real scan, review `data/tasks.json`, choose phase-9 targets.

## Questions to check your understanding

1. If an agent keeps calling `list_invoices` when it should call `search_invoices`, which part of the report shows it, and what would the fixer change?
2. Why does the fixer never see the task text?
3. Why is a rate-limit failure labelled `ENV_ERROR` and left out of the score?
