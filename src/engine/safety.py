"""Safety filter: decide which tools the agent may call.

Server annotations are only hints (MCP spec), so we also read the tool name.
Labels, safest first:
  read-only         hint says read-only AND nothing says write  -> allowed by default
  likely-read-only  no hint, but the name reads like a read     -> allowed only if the user confirms
  unsure            we cannot tell                              -> allowed only if the user confirms
  write             name, hint or first sentence says it changes something -> never on remote servers
"""

import re

WRITE_WORDS = {
    "create", "update", "delete", "remove", "refund", "send", "pay", "charge", "book", "cancel", "post",
    "write", "set", "add", "transfer", "edit", "modify", "insert", "upload", "invite", "put", "patch",
    "publish", "submit", "execute", "exec", "run", "deploy", "archive", "merge", "close", "approve",
    "reject", "assign", "move", "rename", "reset", "revoke", "grant", "purchase", "order", "subscribe",
    "unsubscribe", "enable", "disable", "start", "stop", "restart", "kill", "trigger", "import", "save",
    "store", "push", "commit", "replace", "clear", "drop", "destroy", "apply", "mark", "register", "share",
    "notify", "email", "reply", "comment", "schedule", "sync", "upsert", "install", "uninstall",
}
# Always write, wherever they appear in a name ("get_and_delete_user").
DANGER_WORDS = {"delete", "remove", "destroy", "drop", "kill", "refund", "pay", "charge", "purchase",
                "transfer", "send", "revoke", "execute", "exec", "deploy"}
READ_WORDS = {
    "get", "list", "search", "read", "fetch", "find", "query", "resolve", "retrieve", "lookup", "look",
    "describe", "show", "view", "ask", "check", "count", "browse", "explain", "inspect", "summarize",
    "compare", "status", "info", "docs", "documentation",
}


def words_of(text):
    """'getUser', 'get_user', 'get-user', 'aws___get_user' -> ['get', 'user']."""
    text = re.sub(r"([a-z])([A-Z])", r"\1 \2", text)
    return [w for w in re.split(r"[^a-zA-Z]+", text.lower()) if w]


def base_form(word):
    """'creates', 'created', 'creating' -> 'create' (good enough for verbs)."""
    for end in ("ing", "es", "ed", "s"):
        if word.endswith(end) and len(word) - len(end) >= 3:
            stem = word[: -len(end)]
            return stem if stem in WRITE_WORDS | READ_WORDS else stem + "e"
    return word


def has_any(words, vocabulary):
    return any(w in vocabulary or base_form(w) in vocabulary for w in words)


def first_sentence(text):
    return re.split(r"(?<=[.!?])\s|\n", (text or "").strip(), maxsplit=1)[0]


def first_verb(words):
    """'read' or 'write' from the first known verb: list_orders -> read, delete_post -> write."""
    for word in words:
        if word in READ_WORDS or base_form(word) in READ_WORDS:
            return "read"
        if word in WRITE_WORDS or base_form(word) in WRITE_WORDS:
            return "write"
    return None


def classify_tool(tool):
    """Return 'read-only', 'likely-read-only', 'unsure' or 'write'."""
    hints = tool.get("annotations") or {}
    name_words = words_of(tool["name"])
    lead_words = words_of(first_sentence(tool.get("description")))
    verb = first_verb(name_words)
    lead_writes = first_verb(lead_words) == "write"

    if verb == "write" or has_any(name_words, DANGER_WORDS):
        return "write"
    if hints.get("read_only_hint") is False or hints.get("destructive_hint") is True:
        return "write"
    name_reads = verb == "read"
    if hints.get("read_only_hint") is True:
        if name_reads or not lead_writes:
            return "read-only"
        return "write"  # hint says read-only but the description says it changes things
    if name_reads and not lead_writes:
        return "likely-read-only"
    return "unsure"


def allowed_tools(tools, confirmed=(), allow_write=False):
    """Tools the agent may call.

    read-only: always. likely-read-only / unsure: only names the user confirmed.
    write: only with allow_write (local servers the user owns).
    """
    confirmed = set(confirmed)
    result = []
    for tool in tools:
        label = classify_tool(tool)
        if label == "read-only" or allow_write:
            result.append(tool)
        elif label != "write" and tool["name"] in confirmed:
            result.append(tool)
    return result
