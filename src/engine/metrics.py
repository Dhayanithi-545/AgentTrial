"""Metrics: pass rates with honest ranges, per-tool scores, argument quality, before/after."""

import math

from .judge import expected_steps, value_matches


def wilson(passed, total, z=1.96):
    """95% range for a pass rate. Honest for small samples, unlike a plain percentage."""
    if total == 0:
        return 0.0, 0.0
    p = passed / total
    center = (p + z * z / (2 * total)) / (1 + z * z / total)
    half = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / (1 + z * z / total)
    return max(0.0, center - half), min(1.0, center + half)


def pass_hat_k(results, k):
    """Share of (task, model) pairs that passed in ALL k trials (tau-bench pass^k)."""
    groups = {}
    for r in results:
        groups.setdefault((r["task_id"], r["model"]), []).append(r["passed"])
    scores = [math.comb(sum(v), k) / math.comb(len(v), k) for v in groups.values() if len(v) >= k]
    return sum(scores) / len(scores) if scores else 0.0


def summarize(results, tasks, schemas):
    """All the numbers for the report. ENV_ERROR runs are left out of scores."""
    task_by_id = {t["id"]: t for t in tasks}
    judged = [r for r in results if r["label"] != "ENV_ERROR"]
    passed = sum(r["passed"] for r in judged)
    low, high = wilson(passed, len(judged))
    summary = {"runs": len(results), "judged": len(judged), "passed": passed, "range": [low, high],
               "env_errors": len(results) - len(judged), "labels": {}, "per_model": {}, "confusion": {},
               "per_tool": {}, "args": {}, "flaky": []}
    for r in judged:
        if r["label"]:
            summary["labels"][r["label"]] = summary["labels"].get(r["label"], 0) + 1
    for model in sorted({r["model"] for r in results}):
        mine = [r for r in judged if r["model"] == model]
        trials = max((r["trial"] for r in mine), default=0) + 1
        summary["per_model"][model] = {"passed": sum(r["passed"] for r in mine), "judged": len(mine),
                                       "pass_all_trials": pass_hat_k(mine, trials)}
    by_pair = {}
    for r in judged:
        by_pair.setdefault((r["task_id"], r["model"]), []).append(r["passed"])
    summary["flaky"] = sorted({f"{t} ({m})" for (t, m), v in by_pair.items() if 0 < sum(v) < len(v)})

    # Tool choice: first expected tool vs first tool the agent called.
    counts = {}
    arg_calls = []
    for r in judged:
        steps = expected_steps(task_by_id[r["task_id"]])
        expected = steps[0][0]["tool"] if steps else "(none)"
        called = r["calls"][0]["tool"] if r["calls"] else "(none)"
        if steps and called in {alt["tool"] for alt in steps[0]}:
            called = expected  # an acceptable alternative counts as correct
        row = summary["confusion"].setdefault(expected, {})
        row[called] = row.get(called, 0) + 1
        for name in {expected, called} - {"(none)"}:
            counts.setdefault(name, {"right": 0, "expected": 0, "called": 0})
        if expected != "(none)":
            counts[expected]["expected"] += 1
        if called != "(none)":
            counts[called]["called"] += 1
        if expected == called and expected != "(none)":
            counts[expected]["right"] += 1
        alts = {alt["tool"]: alt for step in steps for alt in step}
        arg_calls += [(c, alts[c["tool"]]) for c in r["calls"] if c["tool"] in alts]
    for name, c in counts.items():
        precision = c["right"] / c["called"] if c["called"] else 0.0
        recall = c["right"] / c["expected"] if c["expected"] else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        summary["per_tool"][name] = {"precision": precision, "recall": recall, "f1": f1,
                                     "expected": c["expected"], "low_confidence": c["expected"] < 5}

    # Argument quality, only for calls to a tool the task expected.
    n = len(arg_calls) or 1
    def made_up(c):
        return bool(set(c["args"]) - set(schemas.get(c["tool"], {}).get("properties", {})))
    def required_ok(c):
        return all(k in c["args"] for k in schemas.get(c["tool"], {}).get("required", []))
    summary["args"] = {
        "calls": len(arg_calls),
        "made_up_arg_rate": sum(made_up(c) for c, _ in arg_calls) / n,
        "all_expected_given": sum(all(k in c["args"] for k in e["args"]) for c, e in arg_calls) / n,
        "all_required_given": sum(required_ok(c) for c, _ in arg_calls) / n,
        "exact_values": sum(all(k in c["args"] and value_matches(c["args"][k], v) for k, v in e["args"].items())
                            for c, e in arg_calls) / n,
    }
    summary["avg_steps"] = sum(r["steps"] for r in judged) / (len(judged) or 1)
    summary["avg_tokens"] = sum(r["tokens_in"] + r["tokens_out"] for r in judged) / (len(judged) or 1)
    return summary


def compare(before, after):
    """Paired before/after per (task, model, trial): how many got fixed or broken."""
    old = {(r["task_id"], r["model"], r["trial"]): r["passed"] for r in before if r["label"] != "ENV_ERROR"}
    new = {(r["task_id"], r["model"], r["trial"]): r["passed"] for r in after if r["label"] != "ENV_ERROR"}
    both = old.keys() & new.keys()
    return {"fixed": sum(new[k] and not old[k] for k in both), "broken": sum(old[k] and not new[k] for k in both),
            "before": sum(old[k] for k in both), "after": sum(new[k] for k in both), "pairs": len(both)}


def split_summary(results, tasks, schemas):
    ids = {split: {t["id"] for t in tasks if t["split"] == split} for split in ("tuning", "heldout")}
    out = {"all": summarize(results, tasks, schemas)}
    for split, chosen in ids.items():
        out[split] = summarize([r for r in results if r["task_id"] in chosen], tasks, schemas)
    return out
