"""Task Check (rules, no AI): keep only tasks that are well formed and can really succeed.

A bad task gives a false score, so every AI-written task must pass all checks:
  1. shape is right (text, split, expected calls)
  2. expected tools exist and are allowed; arguments exist in the tool's schema
  3. the request does not give away the tool name
  4. example_args pass the task's own rules and fill every required argument
  5. calling the tool with example_args works (no error, real content)
"""

from .connect import call_target
from .judge import expected_steps, value_matches
from .safety import words_of

MIN_OUTPUT_CHARS = 20  # shorter answers are usually "nothing found"


def problem_with(task, tools_by_name):
    """Return a reason the task is bad, or None. No server calls."""
    if not isinstance(task.get("task"), str) or len(task["task"]) < 10:
        return "missing request text"
    if not isinstance(task.get("expected_calls"), list):
        return "expected_calls is not a list"
    request = " ".join(words_of(task["task"]))
    for step in expected_steps(task):
        for alt in step:
            tool = tools_by_name.get(alt.get("tool")) if isinstance(alt, dict) else None
            if tool is None:
                return f"unknown or blocked tool {alt.get('tool') if isinstance(alt, dict) else alt}"
            if " ".join(words_of(tool["name"])) in request:
                return f"request gives away the tool name {tool['name']}"
            schema = tool["input_schema"]
            rules, example = alt.get("args") or {}, alt.get("example_args") or {}
            if not isinstance(rules, dict) or not isinstance(example, dict):
                return "args or example_args is not an object"
            unknown = (set(rules) | set(example)) - set(schema.get("properties", {}))
            if unknown:
                return f"made-up argument {sorted(unknown)[0]} for {tool['name']}"
            missing = set(schema.get("required", [])) - set(example)
            if missing:
                return f"example_args misses required {sorted(missing)[0]}"
            for name, rule in rules.items():
                if not isinstance(rule, (list, dict)) or not value_matches(example.get(name), rule):
                    return f"example_args do not pass the rule for {name}"
    return None


async def dry_run(task, client, allowed_names, remote):
    """Call each expected tool once with its example_args (first alternative). Return a reason or None."""
    for step in expected_steps(task):
        alt = step[0]
        is_error, output = await call_target(client, alt["tool"], alt.get("example_args") or {}, allowed_names, remote)
        if is_error:
            return f"{alt['tool']} returned an error: {output[:80]}"
        if len(output.strip()) < MIN_OUTPUT_CHARS:
            return f"{alt['tool']} returned almost nothing"
    return None


async def check_tasks(tasks, tools, client, remote):
    """Return (kept, dropped). dropped = [{"task": text, "reason": why}]."""
    tools_by_name = {t["name"]: t for t in tools}
    allowed_names = set(tools_by_name)
    kept, dropped = [], []
    for task in tasks:
        reason = problem_with(task, tools_by_name) or await dry_run(task, client, allowed_names, remote)
        if reason:
            dropped.append({"task": str(task.get("task"))[:120], "reason": reason})
        else:
            kept.append(task)
    return renumber(kept), dropped


def renumber(tasks):
    """Fresh ids; make sure both splits exist so the held-out proof is possible."""
    for i, task in enumerate(tasks):
        task["id"] = f"a{i + 1:02d}"
        if task.get("split") not in ("tuning", "heldout"):
            task["split"] = "tuning"
    if len(tasks) >= 2 and len({t["split"] for t in tasks}) == 1:
        for i, task in enumerate(tasks):
            task["split"] = "heldout" if i % 3 == 2 else "tuning"
    return tasks
