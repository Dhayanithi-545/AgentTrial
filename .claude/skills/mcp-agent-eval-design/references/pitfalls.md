# Evaluation pitfalls

1. **Leakage.** Fixer sees a task that later "proves" the fix. Keep a held-out set, split before rewriting.
2. **Overfitting rewrites.** One public project found every rewrite raised tuning accuracy and lowered held-out accuracy. Accept a rewrite only if held-out does not drop.
3. **Tool names in task text.** Too easy, unlike real users.
4. **Tiny samples.** 25 tasks swing by many points. Show counts, Wilson ranges, repeat trials, say "indicative".
5. **Lucky passes.** One pass on a vague tool can be chance. Use k ≥ 3 trials and pass^k.
6. **Position bias.** Models pick the first of similar tools far more often (80% in one study). Shuffle tool order per trial.
7. **Grader bias.** LLM judges favor long answers, their own style and first options. Deterministic pass/fail only.
8. **Environment failures.** Rate limits, expired tokens, empty test data, sandbox errors look like description failures. Label `ENV_ERROR`, retry once, exclude from description scores.
9. **Silent model changes.** Free tiers and aliases change. Record exact model string, provider and date.
10. **Overlong descriptions.** Success rises but steps and tokens rise more. Report both.
11. **Mutating the target.** Write tools change state and corrupt later runs. Read-only, or a sandbox with reset.
12. **Prompt injection in tool output.** Third-party results can carry instructions. Treat as data; never give the agent extra powers.
13. **Unsupported settings.** Some models ignore or reject temperature or tool_choice. Record what was actually applied.
