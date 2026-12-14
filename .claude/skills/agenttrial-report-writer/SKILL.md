---
name: agenttrial-report-writer
description: How to write AgentTrial reports and public benchmark posts that a startup founder can read in two minutes, trust, and act on - headline counts with uncertainty ranges, findings, model matrix, confused tools, fix patch, paired before/after proof on held-out tasks, regressions and caveats. Use this skill whenever creating, formatting or reviewing a scan report, scorecard, fix patch document, before-and-after comparison, case study, or anonymized benchmark of MCP servers, and whenever turning run results into text, tables or HTML for a client or the public. Use it even for rough drafts, because wording that overstates results damages trust.
---

# Writing AgentTrial reports

Readers are busy founders and CTOs. They want: how bad is it, why, what do I change, will it work. They will forward it, so it must stand alone.

## Structure (this order)
1. **Headline.** "Agents completed 11 of 25 tasks (44%, likely range 27–63%). After the suggested fixes: 19 of 25 (76%) on the same models; on tasks we held back from the fixer, 8 of 10." Counts first, percent second, range for small samples.
2. **What we tested.** Date, exact model names, tasks, trials per task, tools tested of total, tools skipped and why (e.g. write tools skipped for safety).
3. **Top 3 findings.** Plain English, each with one example task and what the agent did.
4. **Model matrix.** Before/after per model.
5. **Where agents get confused.** Top confused pairs, plain labels.
6. **Fix patch.** Old and new text per tool, reason, effect.
7. **Proof.** Tuning and held-out separately: before, after, tasks fixed, tasks broken, steps and tokens per task.
8. **Caveats.** Sample size, trials, flaky tasks, what was not tested, `ENV_ERROR` count.
9. **Next step.** One action for this week.

Skeleton: `assets/report-template.md`.

## Writing rules
- Plain English, short sentences. Define terms once.
- Never overstate. Small samples are "indicative". Say "improved on our held-out tasks", never "fixed".
- If the fix did not help, or helped one model and hurt another, say so and say what to try next.
- **Always list regressions** (tasks or tools that got worse).
- If ranges overlap heavily, say "no clear improvement".
- Do not blame developers: "agents were confused by", not "your description is bad".
- Quality findings are "failures" or "issues". "Vulnerability" only for real security flaws, which never go into reports or posts (see `mcp-safe-testing`).
- Every number from a real run, with run date and model names. Never invent or round up.
- Redact secrets and personal data from examples.

## Public benchmark posts
- Anonymize servers by default. Name a company only with written agreement.
- Show the method in a few lines, sample size, models, trials, date.
- Medians and ranges, top failure patterns with a short example each.
- Limitations section. Never claim to rank products.

## Formats
Markdown first, then one self-contained HTML file that prints cleanly to PDF. First screen: headline and top 3 findings, readable without scrolling.
