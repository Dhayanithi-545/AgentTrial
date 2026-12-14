---
name: tool-description-rewriting
description: Craft for rewriting MCP tool descriptions, input schemas and error messages so AI agents pick the right tool and fill arguments correctly, and for proving the rewrite helped on held-out tasks without overfitting. Use this skill whenever working on the AgentTrial fixer, writing a fix patch for a client, analyzing confused tool pairs, diagnosing description smells, improving a vague or overlapping tool description, designing error messages that help an agent recover, or measuring the token and step cost of richer descriptions. Also use it when reviewing anyone's MCP server metadata, even if they only ask for "better descriptions".
---

# Rewriting tool metadata

The agent sees only name, title, description and schema. The rewrite is the main deliverable, so it must be correct, short, and **proven on held-out tasks**.

## What a good description contains (research-based)
Use these components, in this order (from "MCP Tool Descriptions Are Smelly", arXiv 2602.14878):
1. **Purpose**: what it does, first sentence, in user words.
2. **Guidelines**: when to use it, and when **not** to (name the similar tool to use instead).
3. **Limitations**: concrete limits only (max results, needs an id first, read-only). Never vague or contradictory limits; those caused regressions in the study.
4. **Parameter explanation**: meaning, format, allowed values, where to get the value ("get it from list_customers").
Skip **examples** by default (no measurable gain in the study). Add one only for a tricky format.

Also state side effects (changes data, irreversible) and what comes back (return shape).

## Evidence to keep in mind
- Fixing **functionality** smells (unclear purpose, overlapping tools, missing "when to use") helped tool selection most; conciseness fixes barely mattered (arXiv 2602.18914).
- Full rewrites raised median success ~6 points but raised steps ~67% and tokens 20–40%, and **made 17% of cases worse**. So: short rewrites, measure cost, report regressions.
- Rewrites tuned on training tasks can lower held-out accuracy. Overfitting is the default, not the exception.

## Smells to look for
Unclear purpose · missing usage guidance (no "when to use") · overlapping tools (near-identical names or text) · unstated limitations · opaque parameters (`id`, `data`, `query` without meaning or format) · no return description · missing side effects · overlong text that buries the key sentence · undeclared or non-existent behavior · errors like "error" or "400" with no cause or next step.

## Error messages that let an agent recover
What went wrong + which argument + what to do next: "Missing 'invoice_id'. Call list_invoices with the customer name to find it." No secrets or internals.

## Process
1. Group failures by confused tool pair and by tool (from the confusion matrix).
2. Draft rewrites from **tuning-set failures only**. **Never copy task wording or task-specific values into descriptions**: that teaches to the test.
3. Keep each description under ~80 words unless the tool is truly complex.
4. Re-run tuning **and** held-out tasks with the rewrite as an in-memory override (target untouched), same models, same k.
5. **Accept a rewrite only if held-out pass rate does not drop** and steps/tokens growth is reported. Check per tool and per model: a rewrite that helps one model may hurt another.
6. If it does not help, revise once, then report honestly. Never cherry-pick runs.
7. Only describe real behavior. Check docs or a safe read-only call. If unsure, flag it for the client.
8. Suggest renames last, as optional, with a migration note (renames break users).

## Patch output (per tool)
Current text · proposed text · why (failing task ids, smell names) · measured effect on tuning and held-out (counts) · token change · regressions, if any. For code-based servers, include the exact docstring/schema change.

Before/after examples: `references/patterns.md`.
