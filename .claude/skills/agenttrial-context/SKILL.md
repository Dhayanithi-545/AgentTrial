---
name: agenttrial-context
description: Core background for the AgentTrial project, a done-for-you service that tests whether real AI agents can use a startup's MCP server, finds why they fail, rewrites the tool metadata, and proves the improvement with before/after numbers on held-out tasks. Use this skill whenever working in the AgentTrial repo or whenever the user mentions AgentTrial, MCP servers, tool descriptions, agent usability, tool-calling evaluation, task generation for MCP, scorecards, the model matrix, competitors, or the MCP SDK, even if they do not say "AgentTrial". Read it before designing, coding, explaining or writing anything about the product so answers match the goals, vocabulary, data formats, current MCP facts and constraints.
---

# AgentTrial: project context

## What the product is
Behavioral QA for MCP servers. Real AI agents attempt realistic tasks against a target server. We record what they call, judge pass or fail, label why failures happen, rewrite weak tool metadata, re-run the same tasks plus held-out tasks, and report a before and after score.

Pitch: "We ran real agents on your MCP server: X of Y tasks passed. Here is why the rest failed, the fix, and proof the fix works on tasks the fixer never saw."

## Scope decisions already made (2026-12-14)
- **v1 tests MCP servers only.** Plain REST/OpenAPI APIs come later, if ever.
- **Done-for-you service first.** The builder runs scans and sends reports. No self-serve web app, logins or billing until clients ask for it. The engine must still be reusable (30-day pivot option).
- **Builder works on Windows 11 mostly, Ubuntu sometimes.** Code, paths and commands must work on both (use `pathlib`, avoid shell-only tricks, give both command forms when they differ).

## Why it exists
- An agent sees only a tool's `name`, `title`, `description`, `inputSchema` (and sometimes `outputSchema`, `annotations`). Never the code. Vague text, near-identical tools and unhelpful error messages make agents pick the wrong tool, send bad arguments or get stuck.
- Research: 97% of 856 real MCP tools had at least one description defect; 56% had an unclear purpose (arXiv 2602.14878).
- Startups test that tools work when called correctly. Few test whether a model chooses and calls them correctly. Failures are silent.

Never describe developers as careless. We are an outside QA team with fresh eyes, many models and measured numbers.

## The honest competitive picture
Most pieces exist and are often free: agent-run tool evals (MCPJam, Arcade evals, mcp-evals, mcp-gauntlet), static description graders (Glama TDQS, Smithery score, Arcade ToolBench), description optimizers (Opik), and Anthropic's public guide on optimizing tools with evals. Details: `references/landscape.md`.

**Our edge is the package, not the tech:** realistic tasks written for the client, several models, labeled root causes, rewrites of descriptions **and error messages**, and before/after proof on held-out tasks, done for them. This edge is easy to copy, so speed, honesty and trust matter. Never claim "nobody else does this".

## What the client receives
1. Scorecard: pass rate on 20 to 30 tasks, with an uncertainty range.
2. Model matrix: score per model (2 to 3 models).
3. Failure list with causes.
4. Fix patch: rewritten descriptions, schemas, error messages.
5. Proof: before vs after on tuning tasks **and held-out tasks**.
6. Cost report: steps and tokens per task, before vs after.
7. Monitor (later): re-run after releases, ideally as a GitHub Action in their CI.

## Not in scope
Static-only linting, security scanning or penetration testing, large enterprises, building or hosting MCP servers.

## Shared vocabulary and formats
- **Target**: MCP server under test. **Task**: realistic user request plus expected behavior. **Run**: one model attempting one task once. **Trial**: one of the k repeated runs of the same task. **Override**: replacing tool metadata in memory when sending tools to the model (target untouched). **Tuning set**: tasks the fixer may see. **Held-out set**: tasks never shown to the fixer; the proof.
- Task format (JSON):
```json
{"id":"t01","task":"Refund the open invoice for Acme.","expected_calls":[{"tool":"do_refund","args":{"invoice_id":["inv_2"]}}],"acceptable_tools":["do_refund"],"difficulty":"easy","split":"tuning"}
```
  - Each expected arg maps to a **list of acceptable values**. `expected_calls: []` means the correct behavior is to call no tool.
  - Multi-step tasks list calls in order.
- Pass: every expected call made with all expected args matching an acceptable value, no undefined args, within the step cap.
- Failure labels (use exactly these): `WRONG_TOOL`, `BAD_ARGS`, `UNCLEAR_ERROR`, `MISSING_INFO`, `TOO_MANY_STEPS`, `NO_TOOL_USED`, `ENV_ERROR`. `ENV_ERROR` (rate limit, expired token, server down) is excluded from description scores.

## Current MCP facts
Spec 2026-07-28 is current. Python SDK `mcp` v2 renamed `FastMCP` to `MCPServer`. Tool annotations are untrusted hints. See `references/mcp-facts.md` and re-check docs before writing SDK code.

## Business facts
- Builder: Dhayanithi, solo, zero network, zero budget until the first paying client. Free tiers and local models first.
- Buyers: small startups that recently shipped an MCP server. Channels: LinkedIn, Reddit, X, cold email.
- Prices (free scan, $149 to $299 audit, $99 to $199 per month monitor) are hypotheses, never facts.
- 30-day checkpoint: continue or pivot the same engine.
- Market risk: few funded startups have shipped MCP servers yet; newer models tolerate weak descriptions better, so gains may be small. Report honestly either way.

## Related skills
`agenttrial-phase-mentor` (how to work with the builder), `mcp-agent-eval-design` (tasks, judge, metrics), `mcp-safe-testing` (before any third-party server), `tool-description-rewriting` (fixer), `agenttrial-report-writer` (reports), `agenttrial-gtm-outreach` (selling). Links: `references/resources.md`.
