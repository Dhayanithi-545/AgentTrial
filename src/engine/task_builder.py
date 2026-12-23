"""Task Builder (AI agent): learn what a server holds, then write realistic test tasks.

1. explore(): the model proposes a few sample calls; we run them (allowlisted tools only)
   so tasks use values that really exist on the server.
2. write_tasks(): the model writes tasks from the tools + the real sample data.
Task Check (task_check.py) then tests every task with fixed rules.
"""

import json
import re

from .connect import call_target

MAX_EXPLORE_CALLS = 10
WRITE_MAX_TOKENS = 8000    # tasks are long JSON; the default limit cut replies off
EXPLORE_MAX_TOKENS = 4000  # reasoning models think first; 2048 left no room for the answer
EXPLORE_PROMPT = """You are exploring an MCP server so you can later write test tasks for it.
Tools (JSON):
{tools}

Propose up to {limit} sample calls that a curious user would make to discover what data this server has.
Use realistic, popular values (e.g. well-known products, libraries, places). Every required argument must be filled.
Return ONLY a JSON list: [{{"tool": "name", "args": {{...}}}}]"""

WRITE_PROMPT = """Write {count} realistic test tasks for an AI agent that can use these tools:
{tools}

Real sample calls and what the server returned:
{samples}

Rules:
- Write each request the way a real user talks. NEVER use tool names or argument names in the request.
- Mix: 40% easy (one obvious tool), 40% medium (values must be pulled from the wording), 20% tricky (two tools could fit).
- Add 2 requests that no tool can do, with "expected_calls": [].
- Only use values that really exist in the sample data, so every task can succeed.
- For each expected call give:
  "args": the rule each IMPORTANT argument must pass. Use
     ["exact value", "other accepted spelling"]  for ids, names, enum values, numbers
     {{"contains": ["word1", "word2"]}}            for free text like search queries (1-3 single key nouns the user said, e.g. "Kubernetes"; no phrases or verb forms)
     {{"any": true}}                                when any sensible value is fine
  Leave out optional arguments the user did not ask about.
  "example_args": one complete, valid set of arguments that passes the rules (we call the tool with it to check the task).
- Put about 40% of tasks in "split": "heldout", the rest in "tuning".

Return ONLY a JSON list like:
[{{"id": "t01", "split": "tuning", "difficulty": "easy", "task": "...",
  "expected_calls": [{{"tool": "...", "args": {{"query": {{"contains": ["timer"]}}}}, "example_args": {{"query": "timer trigger"}}}}]}}]"""


def parse_json(text, opener):
    """Pull the first JSON list ('[') or object ('{') out of a model reply.

    If a list was cut off (the reply hit its length limit), keep the items that arrived whole.
    """
    text = re.sub(r"```(?:json)?", "", text or "")
    start = text.find(opener)
    if start == -1:
        return None
    end = text.rfind("]" if opener == "[" else "}")
    if end > start:
        try:
            return json.loads(text[start:end + 1])
        except json.JSONDecodeError:
            pass
    return salvage_list(text[start:]) if opener == "[" else None


def salvage_list(text):
    """'[{...}, {...}, {"half' -> the whole items only."""
    items, decoder, i = [], json.JSONDecoder(), 1
    while True:
        while i < len(text) and text[i] in " \n\r\t,":
            i += 1
        try:
            item, i = decoder.raw_decode(text, i)
        except json.JSONDecodeError:
            return items or None
        items.append(item)


def tools_for_prompt(tools):
    return json.dumps([{"name": t["name"], "description": t["description"][:600],
                        "input_schema": t["input_schema"]} for t in tools], indent=1)


async def explore(llm, model, client, tools, remote):
    """Run a few model-proposed sample calls. Returns [{tool, args, is_error, output}]."""
    reply = await llm.achat(model, [{"role": "user", "content": EXPLORE_PROMPT.format(
        tools=tools_for_prompt(tools), limit=MAX_EXPLORE_CALLS)}], [], salt="explore", max_tokens=EXPLORE_MAX_TOKENS)
    proposals = parse_json(reply["content"], "[") or []
    allowed = {t["name"] for t in tools}
    samples = []
    for call in proposals[:MAX_EXPLORE_CALLS]:
        if not isinstance(call, dict) or call.get("tool") not in allowed or not isinstance(call.get("args"), dict):
            continue
        is_error, output = await call_target(client, call["tool"], call["args"], allowed, remote)
        samples.append({"tool": call["tool"], "args": call["args"], "is_error": is_error, "output": output[:700]})
    return samples


async def write_tasks(llm, model, tools, samples, count):
    """Ask the model for tasks. Returns a list (maybe empty); Task Check filters it."""
    prompt = WRITE_PROMPT.format(count=count, tools=tools_for_prompt(tools),
                                 samples=json.dumps(samples, indent=1)[:12000])
    reply = await llm.achat(model, [{"role": "user", "content": prompt}], [], salt="tasks", max_tokens=WRITE_MAX_TOKENS)
    tasks = parse_json(reply["content"], "[") or []
    return [t for t in tasks if isinstance(t, dict)]
