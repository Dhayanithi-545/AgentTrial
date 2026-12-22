"""Fixer (rewrite weak tool metadata from tuning failures) and task drafting."""

import json
import re

from .judge import expected_steps


FIXER_PROMPT = """You improve MCP tool metadata so AI agents pick the right tool and fill arguments correctly.

Rules:
- First sentence: what the tool does, in plain user words.
- Say when to use it and when NOT to (name the similar tool to use instead).
- Only concrete limitations. No vague warnings.
- Describe each parameter: meaning, format, allowed values, an example, and where to get the value.
- Under 80 words per description. Only describe behaviour you can see in the definitions and sample outputs. Do not invent features.
- Do not mention specific customers, dates or requests from the failure list; write general guidance.

Current tools (JSON):
{tools}

Sample outputs seen from the tools:
{samples}

Observed agent failures (expected tool, what the agent did, label):
{failures}

Return ONLY JSON: {{"tool_name": {{"description": "...", "params": {{"param": "..."}}, "why": "one line"}}}}.
Include only tools that should change."""


def propose_fixes(llm, model, tools, tuning_runs, tasks):
    """Ask a model for better descriptions. It never sees the task text, so it cannot copy the test."""
    task_by_id = {t["id"]: t for t in tasks}
    failures, samples = [], {}
    for r in tuning_runs:
        for c in r["calls"]:
            if not c["is_error"]:
                samples.setdefault(c["tool"], c["output"][:200])
        if r["passed"] or r["label"] == "ENV_ERROR":
            continue
        steps = expected_steps(task_by_id[r["task_id"]])
        failures.append({"expected": [alt["tool"] for step in steps for alt in step] or "no tool",
                         "agent_called": [{"tool": c["tool"], "args": c["args"], "error": c["output"][:120] if c["is_error"] else None}
                                          for c in r["calls"]],
                         "label": r["label"]})
    if not failures:
        return {}
    shown = [{"name": t["name"], "description": t["description"], "input_schema": t["input_schema"]} for t in tools]
    prompt = FIXER_PROMPT.format(tools=json.dumps(shown, indent=1), samples=json.dumps(samples, indent=1),
                                 failures=json.dumps(failures[:40], indent=1))
    reply = llm.chat(model, [{"role": "user", "content": prompt}], [], salt="fixer")
    match = re.search(r"\{.*\}", reply["content"], re.S)
    try:
        fixes = json.loads(match.group(0)) if match else {}
    except json.JSONDecodeError:
        return {}
    names = {t["name"] for t in tools}
    return {name: fix for name, fix in fixes.items() if name in names and isinstance(fix, dict)}


TASK_PROMPT = """Write {count} realistic test tasks for an AI agent that can use these tools:
{tools}

Rules:
- Write each request the way a real user talks. NEVER use tool names or argument names in the request.
- About 40% easy (one obvious tool), 40% medium (values must be pulled from the wording), 20% tricky (two tools could fit).
- Include 2 requests that no tool can do (expected_calls: []).
- Each expected call lists the acceptable values for each argument, e.g. {{"id": ["inv_3"]}}.
- Only use values that the server really has (see sample data below) so the task can succeed.
- Put about 40% of tasks in split "heldout", the rest in "tuning".

Sample data from the server:
{samples}

Return ONLY a JSON list like:
[{{"id": "g01", "split": "tuning", "difficulty": "easy", "task": "...", "expected_calls": [{{"tool": "...", "args": {{"arg": ["value"]}}}}]}}]"""


def draft_tasks(llm, model, tools, samples, count=24):
    """Draft tasks with a model. A human MUST review them: bad tasks give false scores."""
    shown = [{"name": t["name"], "description": t["description"], "input_schema": t["input_schema"]} for t in tools]
    prompt = TASK_PROMPT.format(count=count, tools=json.dumps(shown, indent=1), samples=json.dumps(samples, indent=1))
    reply = llm.chat(model, [{"role": "user", "content": prompt}], [], salt="tasks")
    match = re.search(r"\[.*\]", reply["content"], re.S)
    tasks = json.loads(match.group(0)) if match else []
    names = {t["name"] for t in tools}
    return [t for t in tasks if all(
        (alt.get("tool") in names) for step in expected_steps(t) for alt in step)]
