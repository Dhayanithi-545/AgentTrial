"""Judge: deterministic rules decide pass/fail (no AI judge)."""

import json
import math
import re


def normalize(value):
    """Compare strings loosely: lower case, without spaces and , . / - _ * ^ (like BFCL)."""
    if isinstance(value, str):
        return re.sub(r"[\s,./\-_*^]", "", value.lower())
    return value


def value_matches(actual, acceptable):
    """Does one argument value pass? `acceptable` is one of:
      ["inv_3", "INV-3"]                 exact list (loose string match)
      {"contains": ["timer", "python"]}  free text that must mention every word (search queries)
      {"any": true}                      any non-empty value
    """
    if isinstance(acceptable, dict):
        return rule_matches(actual, acceptable)
    for want in acceptable:
        if isinstance(want, bool) or isinstance(actual, bool):
            if actual is want:
                return True
        elif isinstance(want, (int, float)) and isinstance(actual, (int, float)):
            if math.isclose(actual, want, rel_tol=1e-6):
                return True
        elif normalize(actual) == normalize(want):
            return True
    return False


def rule_matches(actual, rule):
    if actual is None or actual == "" or actual == [] or actual == {}:
        return False
    if "contains" in rule:
        text = (actual if isinstance(actual, str) else json.dumps(actual)).lower()
        return all(str(word).lower() in text for word in rule["contains"])
    return bool(rule.get("any"))


def call_matches(call, expected, schemas):
    """Right tool, every expected argument has an acceptable value, no made-up arguments."""
    if call["tool"] != expected["tool"]:
        return False
    known = set(schemas.get(call["tool"], {}).get("properties", {}))
    if set(call["args"]) - known:
        return False
    return all(k in call["args"] and value_matches(call["args"][k], ok) for k, ok in expected["args"].items())


def expected_steps(task):
    """Each expected step is a list of acceptable alternatives."""
    return [step if isinstance(step, list) else [step] for step in task["expected_calls"]]


def judge(task, run, schemas):
    """Return (passed, label). Labels: ENV_ERROR, NO_TOOL_USED, TOO_MANY_STEPS,
    WRONG_TOOL, UNCLEAR_ERROR, BAD_ARGS. MISSING_INFO is only set by a human."""
    if run["env_error"]:
        return False, "ENV_ERROR"
    calls, steps = run["calls"], expected_steps(task)
    if not steps:  # correct behaviour is to call nothing
        return (True, None) if not calls else (False, "WRONG_TOOL")
    if not calls:
        return False, "NO_TOOL_USED"
    done, last = 0, -1
    for i, call in enumerate(calls):  # expected steps must happen in order
        if done < len(steps) and any(call_matches(call, alt, schemas) for alt in steps[done]):
            done, last = done + 1, i
    if done == len(steps):
        return True, None
    if run["hit_step_cap"]:
        return False, "TOO_MANY_STEPS"
    wanted = {alt["tool"] for alt in steps[done]}
    tries = [c for c in calls[last + 1:] if c["tool"] in wanted]  # tries after the last good step
    if not tries:
        return False, "WRONG_TOOL"
    if any(c["is_error"] for c in tries):
        return False, "UNCLEAR_ERROR"  # got an error back and could not recover
    return False, "BAD_ARGS"
