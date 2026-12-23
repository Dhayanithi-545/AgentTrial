"""Talking to AI models: one function for every provider, with cache, rate limit, retries and budget."""

import asyncio
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request

from .settings import CACHE_DIR, MAX_LLM_CALLS, MAX_TOKENS, PROVIDERS, ssl_context


MAX_RETRY_WAIT = 60  # seconds; a longer Retry-After means a daily limit, so stop instead of waiting


class EnvError(Exception):
    """Rate limit, bad key, network or server problem. Not the target's fault."""


class BudgetExceeded(Exception):
    pass


class QuotaExceeded(Exception):
    """The provider's daily (or long) limit is used up. Waiting minutes would look like a freeze."""


class SetupError(Exception):
    """Wrong API key or unknown model. Retrying will not help; the user must fix the setup."""


class LLM:
    def __init__(self, max_calls=MAX_LLM_CALLS, max_tokens=MAX_TOKENS, keys=None):
        """keys: {"groq": "..."} from a web visitor, used for this scan only (memory, never saved).
        Without one, the key comes from the environment (.env)."""
        self.calls = 0
        self.tokens = 0
        self.max_calls, self.max_tokens = max_calls, max_tokens
        self.keys = dict(keys or {})
        self.last_call = {}
        self.ssl = ssl_context()

    def key_for(self, provider):
        return self.keys.get(provider) or os.environ.get(PROVIDERS[provider]["key"])

    def where_key(self, provider):
        return "your API key" if provider in self.keys else f"{PROVIDERS[provider]['key']} in .env"

    def check(self, models):
        """Fail early, before any work, if a provider is unknown or its key is missing."""
        for model in models:
            provider = model.partition(":")[0]
            if provider == "mock":
                continue
            if provider not in PROVIDERS:
                raise SetupError(f"Unknown provider '{provider}'. Use one of: {', '.join(PROVIDERS)}, mock")
            if not self.key_for(provider):
                raise SetupError(f"Missing an API key for {provider}. Add {PROVIDERS[provider]['key']} to .env.")

    def verify_models(self, models):
        """Ask each provider which models exist, so a retired name fails at once with a clear list."""
        for provider in sorted({m.partition(":")[0] for m in models} - {"mock"}):
            known = self._model_list(provider)
            for model in models:
                prov, _, name = model.partition(":")
                if known is not None and prov == provider and name not in known:
                    raise SetupError(f"{provider} has no model '{name}'. Available: {', '.join(sorted(known))}")

    def _model_list(self, provider):
        """Model names from the provider, or None if it cannot say. Retries short network blips."""
        cfg = PROVIDERS[provider]
        request = urllib.request.Request(
            cfg["url"].replace("/chat/completions", "/models"),
            headers={"Authorization": f"Bearer {self.key_for(provider)}", "User-Agent": "agenttrial/0.2"})
        for attempt in range(3):
            try:
                with urllib.request.urlopen(request, timeout=30, context=self.ssl) as response:
                    return {m["id"].removeprefix("models/") for m in json.loads(response.read())["data"]}
            except urllib.error.HTTPError as err:
                if err.code in (400, 401, 403):
                    raise SetupError(f"{provider} rejected {self.where_key(provider)} ({err.code}). Check the key.")
                return None  # cannot check; the scan itself will report problems
            except (urllib.error.URLError, TimeoutError) as err:
                if attempt == 2:
                    raise EnvError(f"Could not reach {provider}: {err}")
                time.sleep(5)

    async def achat(self, model, messages, tools, salt="", max_tokens=None):
        """chat() in a worker thread, so a web server stays responsive while the model thinks."""
        return await asyncio.to_thread(self.chat, model, messages, tools, salt, max_tokens)

    def chat(self, model, messages, tools, salt="", max_tokens=None):
        """Send one chat request. Returns the reply. Same request twice = read from cache."""
        payload = {"model": model, "messages": messages, "tools": tools, "salt": salt}
        if max_tokens:  # only in the key when set, so old cache entries stay valid
            payload["max_tokens"] = max_tokens
        key = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
        cache_file = CACHE_DIR / f"{key}.json"
        if cache_file.exists():
            return json.loads(cache_file.read_text(encoding="utf-8"))

        provider, _, name = model.partition(":")
        if provider == "mock":
            result = mock_chat(messages, tools)
        else:
            result = self._call_provider(provider, name, messages, tools, max_tokens)
        CACHE_DIR.mkdir(exist_ok=True)
        cache_file.write_text(json.dumps(result), encoding="utf-8")
        return result

    def _call_provider(self, provider, name, messages, tools, max_tokens=None):
        self.check([f"{provider}:{name}"])
        cfg = PROVIDERS[provider]
        if self.calls >= self.max_calls or self.tokens >= self.max_tokens:
            raise BudgetExceeded(f"Budget reached: {self.calls} calls, {self.tokens} tokens.")

        body = {"model": name, "messages": messages, "temperature": 0}
        if max_tokens:
            body["max_tokens"] = max_tokens
        if tools:
            body["tools"] = tools
        for attempt in range(4):
            wait = cfg["min_gap"] - (time.time() - self.last_call.get(provider, 0))
            if wait > 0:
                time.sleep(wait)
            self.last_call[provider] = time.time()
            request = urllib.request.Request(
                cfg["url"], data=json.dumps(body).encode(), method="POST",
                headers={"Authorization": f"Bearer {self.key_for(provider)}", "Content-Type": "application/json",
                         "User-Agent": "agenttrial/0.2"})
            try:
                with urllib.request.urlopen(request, timeout=90, context=self.ssl) as response:
                    data = json.loads(response.read())
                break
            except urllib.error.HTTPError as err:
                full = err.read().decode(errors="replace")[:3000]
                detail = full[:300]
                retry_after = err.headers.get("Retry-After")
                if err.code == 429 and ("PerDay" in full or "per day" in full.lower()):
                    raise QuotaExceeded(f"{provider} model {name}: free daily limit used up. "
                                        "Try again tomorrow, or use another model, key or provider.")
                if err.code == 429 and retry_after and retry_after.isdigit() and int(retry_after) > MAX_RETRY_WAIT:
                    minutes = int(retry_after) // 60 + 1
                    raise QuotaExceeded(f"{provider} model {name}: free limit used up. "
                                        f"Try again in about {minutes} min, or use another key or provider.")
                if err.code in (429, 500, 502, 503, 504) and attempt < 3:
                    time.sleep(float(retry_after) if retry_after and retry_after.isdigit() else 10 * 2 ** attempt)
                    continue
                if err.code in (401, 403):
                    raise SetupError(f"{provider} rejected {self.where_key(provider)} ({err.code}). Check the key.")
                if err.code == 404:
                    raise SetupError(f"{provider} model '{name}' is not available to this key: {detail[:160]}")
                raise EnvError(f"{provider} HTTP {err.code}: {detail}")
            except (urllib.error.URLError, TimeoutError) as err:
                if attempt < 3:
                    time.sleep(5 * 2 ** attempt)
                    continue
                raise EnvError(f"{provider} network error: {err}")

        self.calls += 1
        message = data["choices"][0]["message"]
        usage = data.get("usage") or {}
        self.tokens += usage.get("total_tokens", 0)
        # extra_content: Gemini 3 puts a "thought signature" here that must be sent back on the next turn.
        calls = [{"id": c.get("id") or f"call_{i}", "name": c["function"]["name"],
                  "arguments": c["function"].get("arguments") or "{}",
                  **({"extra_content": c["extra_content"]} if c.get("extra_content") else {})}
                 for i, c in enumerate(message.get("tool_calls") or [])]
        return {"content": message.get("content") or "", "tool_calls": calls,
                "usage": {"input": usage.get("prompt_tokens", 0), "output": usage.get("completion_tokens", 0)}}


def mock_chat(messages, tools):
    """Keyword baseline, NOT an AI: picks the tool whose words overlap the request most.

    Lets you run the whole pipeline offline. Its scores show how much the
    words in tool descriptions alone matter.
    """
    no_call = {"content": "Done.", "tool_calls": [], "usage": {"input": 0, "output": 0}}
    if any(m["role"] == "tool" for m in messages) or not tools:
        return no_call
    request = messages[-1]["content"]
    asked = set(re.findall(r"[a-z]+", request.lower()))

    def overlap(tool):
        f = tool["function"]
        text = f["name"].replace("_", " ") + " " + f.get("description", "")
        text += " " + " ".join(p.get("description", "") for p in f["parameters"].get("properties", {}).values())
        return len(asked & set(re.findall(r"[a-z]+", text.lower())))

    best = max(tools, key=overlap)
    if overlap(best) == 0:
        return no_call
    ids = re.findall(r"\b(?:cus|inv)_\d+\b", request)
    months = re.findall(r"\b20\d\d-\d\d\b", request)
    names = re.findall(r"\b[A-Z][a-z]+(?: [A-Z][a-z]+)*\b", request)
    args = {}
    for param in best["function"]["parameters"].get("required", []):
        if "month" in param and months:
            args[param] = months[0]
        elif ("id" in param or "customer" in param) and ids:
            args[param] = ids[0]
        elif names:
            args[param] = names[-1]
    call = {"id": "call_0", "name": best["function"]["name"], "arguments": json.dumps(args)}
    return {"content": "", "tool_calls": [call], "usage": {"input": 0, "output": 0}}
