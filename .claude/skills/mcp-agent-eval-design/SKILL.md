---
name: mcp-agent-eval-design
description: How to design and score evaluations of AI agents using MCP tools - writing realistic test tasks with expected calls and acceptable argument values, running multi-step agent loops with repeated trials and shuffled tool order, deterministic BFCL-style grading, failure labels, per-tool precision/recall/F1, confusion matrices, argument metrics, pass^k consistency, Wilson intervals and paired before/after comparison. Use this skill whenever the user or you work on task generation, the runner, the judge, scoring, metrics, benchmark datasets, model comparison, flaky results, statistics, or before-and-after comparisons in AgentTrial or any tool-calling evaluation, even if the word "evaluation" is not used.
---

# MCP agent evaluation design

Goal: numbers a founder can trust. One inflated score destroys credibility, so rigor beats speed.

## Workflow
1. **Read the tools** (name, title, description, inputSchema). This is all the agent sees.
2. **Design tasks** (below). The builder reviews them by hand: bad tasks give false scores.
3. **Run** each task on each model, **k ≥ 3 trials**, with a step cap (default 10, max 20), token cap, low temperature where supported, and **tool order shuffled per trial** (models favor tools listed first).
4. **Judge** with deterministic rules. A model only explains failures.
5. **Aggregate** metrics, confusion matrix, intervals.
6. **Report** counts, ranges, sample size and caveats.

## Designing tasks
- 20 to 30 tasks per target for a first pass, called "indicative" in reports.
- Mix: ~40% easy (one obvious tool), ~40% medium (args must be extracted from wording), ~20% tricky (ambiguous wording or confusable tools).
- Add 2–3 **no-tool tasks** (`expected_calls: []`): requests no tool can serve. They show whether the agent abstains correctly.
- Write the way users talk. **Never put tool or argument names in task text** ("fuzzy" tasks, as in MCP-Bench).
- Each expected arg maps to a **list of acceptable values** (e.g. `["inv_2"]`, or `["2026-12-01", "2026-12-01T00:00:00Z"]`). Allow `acceptable_tools` when two tools are both correct.
- Multi-step tasks: ordered `expected_calls`; later calls must use earlier results.
- Cover every tool; give each confusable pair several tasks. A tool with fewer than ~5 expected tasks gets "low confidence" next to its precision/recall.
- Split into **tuning** (fixer may see) and **held-out** (never shown to the fixer, ~40%). Split before any rewriting.
- Task data must match what the target really returns. For third-party servers: read-only tools only (see `mcp-safe-testing`).
- LLM-generated tasks: generate, filter, then human review. Never ship unreviewed generated tasks.

## Grading rules (deterministic, BFCL-style)
- Tool: called tool in `acceptable_tools` (or expected tool).
- Strings: case-insensitive, trimmed, punctuation-light comparison. Numbers: int accepted for float, not float for int; small tolerance only when the task allows. Booleans: exact. Lists: order matters unless stated. Dicts: key order ignored. Dates: normalize only when the task fixes the format.
- Extra optional args that the schema defines: allowed. Args the schema does not define: **hallucinated → BAD_ARGS**.
- Pass = all expected calls matched, within the step cap, no hallucinated args.
- Labels (first matching rule wins): `ENV_ERROR` (rate limit, auth expiry, server down, timeout: excluded from description scores and retried once) → `NO_TOOL_USED` → `WRONG_TOOL` → `BAD_ARGS` → `TOO_MANY_STEPS` → `UNCLEAR_ERROR` (agent got `isError` result and could not recover) → `MISSING_INFO` (task needs info the tools cannot give; the only label a model may propose, a human confirms).
- A model judge may explain failures. It never decides pass/fail. If used: different model family than the agent, average several judge runs.

## Metrics
Formulas and examples: `references/metrics.md`. Always report: pass rate with **Wilson 95% interval**, per-model pass rate, **pass^k** (passed all k trials) next to mean pass rate, flaky tasks (pass sometimes), per-tool precision/recall/F1, confusion matrix and top confused pairs, the 4 argument metrics, average steps and tokens per task.

## Before vs after
- Same tasks, same models, same k, same settings. Only the override changes.
- Compare **per task (paired)**: tasks fixed, tasks broken, unchanged. Report broken tasks too.
- Trust the **held-out** delta. If intervals overlap heavily, say "no clear improvement".

## Reproducibility
Cache model calls by hash of (model, messages, tools, settings). Keep raw logs. Record exact model string, provider and date with every result.

## Pitfalls
`references/pitfalls.md`. Top ones: leakage into held-out, tool names in task text, tiny samples, position bias, environment errors counted as failures, overfitting rewrites.
