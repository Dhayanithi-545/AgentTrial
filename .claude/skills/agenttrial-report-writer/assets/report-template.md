# Agent Usability Report: [Company / Server name]

**Date:** [date] | **Models:** [exact model names] | **Tasks:** [n] ([t] tuning, [h] held-out) | **Trials per task:** [k] | **Tools tested:** [n of N]

## Headline
Agents completed **[X] of [Y] tasks ([P]%, likely range [L]–[U]%)**.
With the suggested fixes: **[X2] of [Y] ([P2]%)** on the same models. On tasks the fixer never saw: **[H1] → [H2] of [h]**.

## What we tested
[1 to 3 sentences. Tools skipped and why.]

## Top 3 findings
1. **[Finding]**: [example task] → [what the agent did] → [why]
2. ...
3. ...

## Model matrix
| Model | Before | After | Held-out before | Held-out after |
|---|---|---|---|---|

## Where agents get confused
| Expected tool | Agent called | Times |
|---|---|---|

## Fix patch
### [tool_name]
- Current: "[old]"
- Proposed: "[new]"
- Why: [reason, task ids]
- Effect: [counts before → after]; tokens [before → after]

## Proof
| Set | Before | After | Fixed | Broken | Avg steps (b/a) | Avg tokens (b/a) |
|---|---|---|---|---|---|---|
| Tuning tasks | | | | | | |
| Held-out tasks | | | | | | |

## Caveats
[Sample size, trials, flaky tasks, environment errors excluded, what was not tested.]

## Suggested next step
[One concrete action.]
