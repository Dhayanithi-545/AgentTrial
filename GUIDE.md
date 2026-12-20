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
src/practice_server.py  (or any MCP server / URL)
        │  MCP (stdio or HTTP)
        ▼
src/agenttrial.py
  1 settings ─ 2 safety filter ─ 3 AI model calls (cache, limits, budget)
        │
  4 runner: model sees tools → calls → reads result → repeats   ◄── data/tasks.json
        │
  5 judge (pass/fail + label) → 6 metrics
        │
  7 fixer (rewrites descriptions from tuning failures only)
        │
  4 runner again with the rewrite (target untouched) → 6 metrics → paired compare
        │
  8 report → results/<date>/report.md, results.json, patch.json

tests/test_agenttrial.py checks sections 2, 4, 5, 6, 7 offline.
```

### File cards

**src/agenttrial.py**: the whole engine.
- Main parts: `classify_tool` (safety), `LLM.chat` (one function for all providers + cache), `run_task` (agent loop), `judge` (rules decide pass/fail), `summarize` (metrics), `propose_fixes` (fixer), `write_report`, `cmd_scan` (the full pipeline).
- What could break: provider model names change; free-tier limits change; a new MCP SDK version renames things.
- Try it: `python src/agenttrial.py scan --models mock --trials 2`

**src/practice_server.py**: our weak practice target.
- 8 billing tools that work correctly but have bad descriptions (vague, look-alike pairs, unstated formats, useless errors). `refund_invoice` is a write tool, so it must be skipped.
- Try it: `python src/agenttrial.py tools`

**data/tasks.json**: 24 tasks. Each has the request, the expected tool calls, and acceptable values. Steps can list alternatives (e.g. `find_customer` or `list_customers`). `"expected_calls": []` means "the right move is to call nothing".

**tests/test_agenttrial.py**: 18 offline tests. Run `python -m unittest discover tests -v`.

## Decisions

Made by Claude while you were away. Change any of them; each says when to revisit.

| Date | Decision | Options considered | Chosen | Why | Revisit if |
|---|---|---|---|---|---|
| 12-20 | Language | Python, TypeScript, Rust | Python | You know it; the official MCP SDK and eval tools are strongest in Python | Clients need a TS package |
| 12-20 | File layout | many modules; few files | 1 engine file + 1 server + 1 test file | You asked for the fewest files; sections inside the file keep it readable | The engine passes ~1,200 lines |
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
