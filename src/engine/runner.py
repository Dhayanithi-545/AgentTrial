"""Agent runner: the model sees the tools, calls them, reads results, repeats."""

import json
import random

from .connect import call_target
from .judge import explain, judge
from .llm import EnvError
from .settings import MAX_STEPS, SYSTEM_PROMPT


def to_model_tools(tools, overrides=None, order_seed=None):
    """Convert MCP tools to the OpenAI tool format, applying in-memory overrides.

    The target server is never changed: overrides only change what the model reads.
    Tool order is shuffled per trial because models favour tools listed first.
    """
    overrides = overrides or {}
    result = []
    for tool in tools:
        fix = overrides.get(tool["name"], {})
        schema = json.loads(json.dumps(tool["input_schema"]))  # deep copy
        for param, text in fix.get("params", {}).items():
            if param in schema.get("properties", {}):
                schema["properties"][param]["description"] = text
        result.append({"type": "function", "function": {
            "name": tool["name"], "description": fix.get("description", tool["description"]), "parameters": schema}})
    if order_seed is not None:
        random.Random(order_seed).shuffle(result)
    return result


async def run_task(llm, client, model, task, tools, overrides, trial, remote=False):
    """One model attempts one task once. Returns a log of everything it did."""
    model_tools = to_model_tools(tools, overrides, order_seed=f"{task['id']}-{trial}")
    allowed_names = {t["name"] for t in tools}
    messages = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": task["task"]}]
    run = {"task_id": task["id"], "model": model, "trial": trial, "calls": [], "steps": 0,
           "tokens_in": 0, "tokens_out": 0, "answer": "", "hit_step_cap": False, "env_error": None}
    try:
        for step in range(MAX_STEPS):
            reply = await llm.achat(model, messages, model_tools, salt=f"trial{trial}")
            run["steps"] += 1
            run["tokens_in"] += reply["usage"]["input"]
            run["tokens_out"] += reply["usage"]["output"]
            if not reply["tool_calls"]:
                run["answer"] = reply["content"]
                return run
            messages.append({"role": "assistant", "content": reply["content"], "tool_calls": [
                {"id": c["id"], "type": "function", "function": {"name": c["name"], "arguments": c["arguments"]},
                 **({"extra_content": c["extra_content"]} if c.get("extra_content") else {})}
                for c in reply["tool_calls"]]})
            for c in reply["tool_calls"]:
                try:
                    args = json.loads(c["arguments"] or "{}")
                    is_error, output = await call_target(client, c["name"], args, allowed_names, remote)
                except json.JSONDecodeError:
                    args, is_error, output = {"_raw": c["arguments"]}, True, "Arguments were not valid JSON."
                run["calls"].append({"tool": c["name"], "args": args, "is_error": is_error, "output": output[:500]})
                messages.append({"role": "tool", "tool_call_id": c["id"],
                                 "content": f"<tool_result>\n{output}\n</tool_result>"})
        run["hit_step_cap"] = True
    except EnvError as err:
        run["env_error"] = str(err)
    return run


def print_progress(run):
    """Default progress: one character per run. . pass, F fail, E env error."""
    print("." if run["passed"] else ("E" if run["label"] == "ENV_ERROR" else "F"), end="", flush=True)


async def run_all(llm, client, models, tasks, tools, overrides, trials, remote, progress=print_progress):
    """Every model x every task x every trial. Calls progress(run) after each run (the web app streams it)."""
    schemas = {t["name"]: t["input_schema"] for t in tools}
    results = []
    for model in models:
        if progress is print_progress:
            print(f"  {model}: ", end="", flush=True)
        for task in tasks:
            for trial in range(trials):
                run = await run_task(llm, client, model, task, tools, overrides, trial, remote)
                run["passed"], run["label"] = judge(task, run, schemas)
                run["why"] = explain(task, run, run["label"], schemas)
                results.append(run)
                progress(run)
        if progress is print_progress:
            print()
    return results
