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


def stem(word):
    """identities -> identity, docs -> doc, searches -> search: plurals must not fail a run."""
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 4 and word.endswith(("ches", "shes", "sses", "xes")):
        return word[:-2]
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def text_words(value):
    text = value if isinstance(value, str) else json.dumps(value)
    return {stem(w) for w in re.findall(r"[a-z0-9]+", text.lower())}


def rule_matches(actual, rule):
    if actual is None or actual == "" or actual == [] or actual == {}:
        return False
    if "contains" in rule:
        # Every word of every phrase must appear, in any order, ignoring case and plurals.
        have = text_words(actual)
        return all(text_words(str(phrase)) <= have for phrase in rule["contains"])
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


def describe_rule(rule):
    """Plain words for an argument rule, for traces and reports."""
    if isinstance(rule, dict):
        if "contains" in rule:
            return "text mentioning " + " and ".join(f'"{w}"' for w in rule["contains"])
        return "any value"
    if not rule:
        return "any value"
    if len(rule) == 1:
        return json.dumps(rule[0])
    return "one of " + ", ".join(json.dumps(v) for v in rule)


def explain(task, run, label, schemas=None):
    """One sentence a founder can read: why this run passed or failed."""
    steps = expected_steps(task)
    wanted = " then ".join(" or ".join(alt["tool"] for alt in step) for step in steps) or "no tool"
    called = [c["tool"] for c in run["calls"]]
    if label is None:
        return "Correctly called no tool." if not steps else f"Called {wanted} with the right inputs."
    if label == "ENV_ERROR":
        return "A network or rate-limit problem stopped this run, so it is not counted."
    if label == "NO_TOOL_USED":
        return f"Answered without calling a tool. It needed {wanted}."
    if label == "TOO_MANY_STEPS":
        return f"Used {run['steps']} steps without finishing. It needed {wanted}."
    if label == "WRONG_TOOL":
        if not steps:
            return f"Should have called no tool, but called {', '.join(called)}."
        return f"Needed {wanted}, but called {', '.join(called) or 'nothing'}."
    if label == "UNCLEAR_ERROR":
        failed = next((c for c in run["calls"] if c["is_error"]), None)
        message = (failed or {}).get("output", "")[:90].replace("\n", " ")
        return f"Called {failed['tool'] if failed else wanted}, got an error ({message}) and did not recover."
    if label == "BAD_ARGS":
        return bad_args_reason(steps, run, schemas or {}) or f"Called {wanted}, but with wrong inputs."
    return label


def bad_args_reason(steps, run, schemas):
    """Find the first argument that broke its rule."""
    alts = {alt["tool"]: alt for step in steps for alt in step}
    for call in run["calls"]:
        alt = alts.get(call["tool"])
        if not alt:
            continue
        made_up = set(call["args"]) - set(schemas.get(call["tool"], {}).get("properties", {}))
        if schemas and made_up:
            return f"Called {call['tool']} with an input that does not exist: {sorted(made_up)[0]}."
        for name, rule in alt["args"].items():
            if name not in call["args"]:
                return f"Called {call['tool']} without the input {name} (needed {describe_rule(rule)})."
            if not value_matches(call["args"][name], rule):
                return (f"Called {call['tool']} with {name} = {json.dumps(call['args'][name])[:60]}, "
                        f"but it needed {describe_rule(rule)}.")
    return None
