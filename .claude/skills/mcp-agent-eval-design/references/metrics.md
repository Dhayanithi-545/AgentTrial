# Metrics

## Pass rate with an honest range
Pass rate = passed / judged tasks (`ENV_ERROR` excluded and reported separately).
Always show a **Wilson 95% interval** (normal intervals are wrong for small n):
```
p = x/n, z = 1.96
center = (p + z²/(2n)) / (1 + z²/n)
half   = z * sqrt(p(1-p)/n + z²/(4n²)) / (1 + z²/n)
interval = center ± half
```
Examples: 27/30 → about 74%–97%. 11/25 → about 27%–63%. 5/5 → about 57%–100%.
Python: `statsmodels.stats.proportion.proportion_confint(x, n, method="wilson")`, or the formula above (no dependency).

## Consistency over k trials
- **Mean pass rate**: average over all trials.
- **pass^k**: share of tasks that passed **all** k trials. For n trials with c passes: pass^k = mean over tasks of C(c,k)/C(n,k). Drops fast for unreliable agents (tau-bench: 61% pass^1 → under 25% pass^8).
- **Flaky task**: passed in some trials, failed in others. List them.

## Tool selection (per tool T)
- **Precision(T)** = correct calls of T / all calls of T.
- **Recall(T)** = correct calls of T / tasks expecting T.
- **F1(T)** = 2PR / (P + R). **Accuracy** = tasks with the right tool / all tasks.
Low precision: models call T when they should not. Low recall: models miss T. Mark tools with < ~5 expected tasks "low confidence".

## Confusion matrix
Rows = expected tool, columns = called tool (plus a "none" column). Off-diagonal cells are confused pairs; rewrite those pairs together.

Example (GitHub's): 10 tasks expect `list_issues`, 10 expect `search_issues`; `list_issues` is called in 3 `search_issues` tasks.
| Expected \ Called | search_issues | list_issues |
|---|---|---|
| search_issues | 7 | 3 |
| list_issues | 0 | 10 |
Precision(list_issues) = 10/13 = 0.77. Recall(search_issues) = 7/10 = 0.70.

## Argument quality (only when the tool was right)
- **Hallucination rate**: calls with arg names the schema does not define.
- **All expected args provided**.
- **All required args provided** (schema `required`).
- **Exact value match**: values in the acceptable list.

## Efficiency
Steps per task, input and output tokens per task, cost per task (tokens × price; state price source and date). Report before and after: richer descriptions raised steps ~67% in one study.

## Before and after (paired)
For each task: before pass/fail vs after pass/fail → fixed, broken, same. Report all three counts. For a significance hint on paired data use McNemar's test on (fixed, broken); with tiny counts, just report the counts and say "indicative". Report tuning and held-out separately; held-out is the number to trust.
