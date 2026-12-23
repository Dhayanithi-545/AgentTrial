"""Connector: open a connection to an MCP server, list its tools, call a tool.

A target is either a URL (remote server, Streamable HTTP) or a command that
starts a local server (stdio). Login headers are only used for URLs.
When connecting fails, diagnose() sends one small request to explain why in plain words.
"""

import asyncio
import json
import os
import shlex
import sys
from contextlib import asynccontextmanager
from urllib.parse import urlsplit, urlunsplit

import httpx2
from mcp import Client, MCPError, StdioServerParameters
from mcp.client.streamable_http import streamable_http_client

from .settings import CONNECT_TIMEOUT, REMOTE_CALL_GAP, ROOT, TOOL_CALL_TIMEOUT, ssl_context


class ConnectError(Exception):
    """Could not connect. The message says why, in plain words, and what to do.
    oauth=True means the server needs a login and offers OAuth sign-in."""

    def __init__(self, message, oauth=False):
        super().__init__(message)
        self.oauth = oauth


def is_remote(target):
    return target.startswith(("http://", "https://"))


def safe_url(target):
    """Hide secrets for logs and reports: drop user:password and query values."""
    if not is_remote(target):
        return target
    parts = urlsplit(target)
    host = parts.hostname or ""
    if parts.port:
        host += f":{parts.port}"
    query = "&".join(f"{p.split('=')[0]}=***" for p in parts.query.split("&") if p)
    return urlunsplit((parts.scheme, host, parts.path, query, ""))


def http_client(headers=None, auth=None):
    # Long read timeout: servers may keep a stream open while a tool runs.
    return httpx2.AsyncClient(headers=headers or {}, auth=auth, verify=ssl_context(),
                              timeout=httpx2.Timeout(CONNECT_TIMEOUT, read=300))


@asynccontextmanager
async def _http_transport(url, headers, auth):
    async with http_client(headers, auth) as http, streamable_http_client(url, http_client=http) as streams:
        yield streams


def make_client(target, headers=None, auth=None):
    """A URL means a remote server; anything else is a command that starts a local server.
    auth: an OAuth sign-in (httpx2.Auth from the MCP SDK) for servers that need one."""
    if is_remote(target):
        return Client(_http_transport(target, headers, auth))
    parts = shlex.split(target, posix=os.name != "nt")
    if parts[0] in ("python", "python3", "py"):
        parts[0] = sys.executable  # use this virtual env's Python
    return Client(StdioServerParameters(command=parts[0], args=parts[1:], cwd=str(ROOT)))


@asynccontextmanager
async def connect(target, headers=None, auth=None):
    """Open a connection or raise ConnectError with a clear reason."""
    client = make_client(target, headers, auth)
    try:
        async with asyncio.timeout(CONNECT_TIMEOUT):
            await client.__aenter__()
    except Exception as err:  # noqa: BLE001 - every failure becomes one clear message
        message, oauth = await diagnose(target, headers, err, signed_in=auth is not None)
        raise ConnectError(message, oauth) from None
    try:
        yield client
    finally:
        try:
            await client.__aexit__(None, None, None)
        except Exception:  # noqa: BLE001 - closing errors do not matter once we are done
            pass


def leaf_errors(err):
    """Python wraps errors in groups; return the real ones inside."""
    if isinstance(err, BaseExceptionGroup):
        return [leaf for inner in err.exceptions for leaf in leaf_errors(inner)]
    return [err]


async def diagnose(target, headers, err, signed_in=False):
    """Turn a failed connection into (one plain sentence, whether OAuth sign-in is offered)."""
    leaves = leaf_errors(err)
    kinds = {type(e).__name__ for e in leaves}
    if not is_remote(target):
        if kinds & {"FileNotFoundError", "PermissionError"}:
            return f"Could not start the local server command: {target}", False
        return f"The local server started but did not speak MCP: {leaves[0]}", False
    if kinds & {"AuthorizationRequiredError", "AuthorizationFailedError"}:
        return "The sign-in expired or was refused. Sign in again.", True
    if "PreRegistrationRequiredError" in kinds:
        return ("This server only accepts apps it registered in advance, so sign-in from AgentTrial is not possible. "
                "Use an access token instead."), False
    if "ConnectError" in kinds:
        return "Could not reach the server. Check the URL and your internet connection.", False
    if kinds & {"TimeoutError", "ReadTimeout", "ConnectTimeout"}:
        return f"The server did not answer within {CONNECT_TIMEOUT} seconds.", False
    status, auth_header = await probe_status(target, headers)
    if status in (401, 403) or "error=" in auth_header:  # some servers send 400 + error="invalid_token"
        oauth = "resource_metadata" in auth_header and not headers
        if headers or signed_in:
            return f"The server rejected the login details (HTTP {status}). Check the token, header or sign-in.", oauth
        how = "Sign in with the server, or add a token." if oauth else "Add a token or API key header."
        return f"This server needs a login (HTTP {status}). {how}", oauth
    if status == 404:
        return "No MCP server at this URL (HTTP 404). Check the path; it often ends in /mcp.", False
    if status in (405, 406, 415):
        return f"This URL is not a Streamable HTTP MCP server (HTTP {status}). Old SSE-only servers are not supported.", False
    if status and status >= 500:
        return f"The server had an internal error (HTTP {status}). Try again later.", False
    return f"The server did not complete the MCP handshake: {leaves[0]}", False


async def probe_status(url, headers):
    """Send one MCP 'initialize' request and return (HTTP status, WWW-Authenticate header)."""
    body = {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
        "protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "agenttrial", "version": "0.2"}}}
    try:
        async with http_client(headers) as http:
            reply = await http.post(url, json=body, headers={"Accept": "application/json, text/event-stream"})
        return reply.status_code, reply.headers.get("www-authenticate", "")
    except httpx2.HTTPError:
        return None, ""


async def list_target_tools(client):
    tools = []
    for t in (await client.list_tools()).tools:
        tools.append({
            "name": t.name,
            "description": t.description or "",
            "input_schema": t.input_schema or {"type": "object", "properties": {}},
            "annotations": t.annotations.model_dump(exclude_none=True) if t.annotations else {},
        })
    return tools


async def call_target(client, name, args, allowed_names, remote):
    """Call one tool. Returns (is_error, text). Tools not on the allowlist are never called."""
    if name not in allowed_names:
        return True, f"Tool '{name}' is not available."
    if remote:
        await asyncio.sleep(REMOTE_CALL_GAP)
    try:
        async with asyncio.timeout(TOOL_CALL_TIMEOUT):
            result = await client.call_tool(name, args)
    except MCPError as err:
        return True, f"Protocol error: {err}"
    except TimeoutError:
        return True, f"The tool did not answer within {TOOL_CALL_TIMEOUT} seconds."
    if result.structured_content is not None:
        text = json.dumps(result.structured_content)
    else:
        text = "\n".join(getattr(block, "text", "") for block in result.content)
    return bool(result.is_error), text[:2000]
