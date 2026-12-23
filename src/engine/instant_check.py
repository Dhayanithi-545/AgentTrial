"""Instant Check (rules, no AI): grade each tool's metadata in seconds.

Agents only see name, description and input schema. These rules flag the
patterns that most often make agents pick the wrong tool or fill bad inputs.
Each finding costs points; a tool starts at 100. Grades: A >= 90, B >= 75, C >= 60, D >= 40, else F.
"""

import json
import re

from .safety import READ_WORDS, WRITE_WORDS, base_form, first_verb, words_of

PENALTY = {"high": 25, "medium": 10, "low": 4}
VAGUE_VERBS = {"get", "gets", "handle", "handles", "manage", "manages", "do", "does", "process", "processes",
               "data", "info", "stuff", "things", "usage", "helper", "utility"}
CHOICE_PARAMS = {"status", "state", "type", "kind", "mode", "format", "sort", "order", "level", "category", "unit"}
DATE_PARAMS = {"date", "month", "time", "day", "year", "since", "until", "from", "to", "start", "end", "period"}
FORMAT_HINT = re.compile(r"(yyyy|mm|dd|iso|8601|\d{4}-\d{2}|e\.g\.|example|format)", re.I)
LONG_DESCRIPTION = 1200   # characters; longer costs tokens on every request
TOOL_LIST_TOKEN_WARN = 8000
LOOKALIKE_SIMILARITY = 0.5


def finding(severity, rule, message, fix):
    return {"severity": severity, "rule": rule, "message": message, "fix": fix}


def check_description(tool):
    text = (tool.get("description") or "").strip()
    words = words_of(text)
    if not text:
        return [finding("high", "no-description", "The tool has no description.",
                        "Say in one sentence what it does, in the user's words.")]
    found = []
    if len(words) < 5 or (len(words) < 9 and set(words) & VAGUE_VERBS):
        found.append(finding("high", "vague-description", f'Description is too short or vague: "{text[:80]}".',
                             "Name the object and the result: what it returns and for which input."))
    if len(text) > LONG_DESCRIPTION:
        found.append(finding("low", "long-description", f"Description is {len(text)} characters long.",
                             "Keep the first sentence short; move rare details to parameter descriptions."))
    return found


def check_params(tool):
    found = []
    schema = tool.get("input_schema") or {}
    for name, spec in (schema.get("properties") or {}).items():
        spec = spec if isinstance(spec, dict) else {}
        desc = (spec.get("description") or "").strip()
        name_words = set(words_of(name))
        if not desc and not spec.get("enum"):
            found.append(finding("medium", "param-no-description", f"Input `{name}` has no description.",
                                 "Say what it means, its format, an example, and where to get the value."))
        if "type" not in spec and "anyOf" not in spec and "enum" not in spec and "$ref" not in spec:
            found.append(finding("low", "param-no-type", f"Input `{name}` has no type.", "Add a JSON Schema type."))
        if name_words & DATE_PARAMS and not FORMAT_HINT.search(desc + json.dumps(spec.get("examples", ""))):
            found.append(finding("medium", "date-no-format", f"Date/time input `{name}` does not state its format.",
                                 'State the format with an example, e.g. "YYYY-MM, like 2026-11".'))
        if name_words & CHOICE_PARAMS and not spec.get("enum") and not re.search(r"[,|/]|one of", desc, re.I):
            found.append(finding("medium", "choice-no-values", f"Input `{name}` looks like a fixed choice but lists no values.",
                                 "Add an enum or list the allowed values in the description."))
        if (name == "id" or name.endswith(("_id", "Id"))) and not re.search(r"(from|returned by|see|like|e\.g\.)", desc, re.I):
            found.append(finding("low", "id-no-source", f"ID input `{name}` does not say where to get the value.",
                                 "Name the tool that returns this ID, and show its shape (e.g. inv_123)."))
    return found


STOP_WORDS = {"a", "an", "the", "of", "for", "to", "and", "or", "by", "in", "on", "with", "from", "this", "that",
               "it", "is", "are", "be", "as", "at", "all", "any", "one", "your", "you", "use", "returns", "return"}


def object_words(tool):
    """What a tool is about, without verbs and filler: 'list_customers: Gets customers.' -> {'customer'}."""
    words = words_of(tool["name"] + " " + (tool.get("description") or ""))
    verbs = READ_WORDS | WRITE_WORDS
    kept = {w for w in words if w not in STOP_WORDS and w not in verbs and base_form(w) not in verbs}
    return {w[:-1] if w.endswith("s") and len(w) > 3 else w for w in kept}


def similarity(a, b):
    """Overlap (Jaccard) of what two tools are about."""
    wa, wb = object_words(a), object_words(b)
    return len(wa & wb) / len(wa | wb) if wa | wb else 0.0


def lookalike_pairs(tools):
    pairs = []
    for i, a in enumerate(tools):
        for b in tools[i + 1:]:
            verbs = {first_verb(words_of(a["name"])), first_verb(words_of(b["name"]))}
            if verbs == {"read", "write"}:
                continue  # reading vs changing the same thing is not a confusing pair
            score = similarity(a, b)
            if score >= LOOKALIKE_SIMILARITY:
                pairs.append({"tools": [a["name"], b["name"]], "similarity": round(score, 2)})
    return pairs


def grade(score):
    return next(letter for limit, letter in [(90, "A"), (75, "B"), (60, "C"), (40, "D"), (0, "F")] if score >= limit)


def tool_tokens(tool):
    """Rough token cost of one tool definition (4 characters per token)."""
    return len(json.dumps({"name": tool["name"], "description": tool.get("description"),
                           "input_schema": tool.get("input_schema")})) // 4


def instant_check(tools):
    """Return {score, grade, tools: [...], lookalikes: [...], tokens, notes}."""
    pairs = lookalike_pairs(tools)
    in_pair = {name for p in pairs for name in p["tools"]}
    results = []
    for tool in tools:
        found = check_description(tool) + check_params(tool)
        if tool["name"] in in_pair and not re.search(r"(instead|not for|use .* for|rather than)", tool.get("description") or "", re.I):
            other = next(n for p in pairs if tool["name"] in p["tools"] for n in p["tools"] if n != tool["name"])
            found.append(finding("medium", "lookalike-no-guidance", f"Looks like `{other}` but does not say when to use which.",
                                 f"Add: 'Use this when ...; for ... use {other} instead.'"))
        score = max(0, 100 - sum(PENALTY[f["severity"]] for f in found))
        results.append({"name": tool["name"], "score": score, "grade": grade(score), "findings": found,
                        "tokens": tool_tokens(tool)})
    total_tokens = sum(r["tokens"] for r in results)
    overall = round(sum(r["score"] for r in results) / len(results)) if results else 0
    notes = []
    if total_tokens > TOOL_LIST_TOKEN_WARN:
        notes.append(f"The tool list costs about {total_tokens} tokens on every request. Agents get worse with long lists.")
    return {"score": overall, "grade": grade(overall), "tools": sorted(results, key=lambda r: r["score"]),
            "lookalikes": pairs, "tokens": total_tokens, "notes": notes}
