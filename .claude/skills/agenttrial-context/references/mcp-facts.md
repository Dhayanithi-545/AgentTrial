# MCP facts (verified 2026-12-14; re-check before coding)

## Spec
- Current stable spec: **2026-07-28** (previous: 2025-11-25). https://modelcontextprotocol.io/specification/latest
- 2026-07-28 made MCP **stateless**: no `initialize` handshake, no sessions, no `ping`. Each request carries protocol version and capabilities in `_meta`. Servers implement `server/discover`.
- `tools/list` must not vary per connection (may vary by authorization). Servers SHOULD keep a stable order.
- Many live third-party servers still speak 2025-xx versions. The SDK negotiates versions; test both.

## Tool definition fields
`name` (required, 1–128 chars, `A-Za-z0-9_-.`), `title`, `description`, `icons`, `inputSchema` (required, JSON Schema 2020-12), `outputSchema`, `annotations`.

Annotations (all hints): `readOnlyHint` (default false), `destructiveHint` (default true), `idempotentHint` (default false), `openWorldHint` (default true).
Spec: clients "MUST consider tool annotations to be untrusted unless they come from trusted servers". Never use them alone to decide a tool is safe.

## Errors
- **Protocol errors**: JSON-RPC errors (unknown tool, malformed request). Python client raises `MCPError`.
- **Tool execution errors**: a normal result with `isError: true` (Python: `is_error`). Meant to be shown to the model so it can recover. This is where `UNCLEAR_ERROR` failures come from.
- `structuredContent` must match `outputSchema` when one is defined.

## Transports and auth
- stdio and **Streamable HTTP**. Old HTTP+SSE transport is deprecated.
- Remote auth: OAuth 2.1 + PKCE. stdio servers take credentials from environment variables.

## Python SDK (package `mcp`, v2.3.0, Oct 2026)
```python
from mcp import Client
async with Client("http://localhost:8000/mcp") as client:   # Streamable HTTP URL
    tools = (await client.list_tools()).tools
    result = await client.call_tool("add", {"a": 1, "b": 2})
    if not result.is_error:
        print(result.structured_content)
```
- stdio: pass `StdioServerParameters` to `Client(...)`. In-process: pass the server object.
- Server: `from mcp.server import MCPServer` (v1's `FastMCP` import no longer works).
- Python fields are snake_case (`input_schema`, `is_error`); wire format is camelCase.
- Standalone `fastmcp` (PrefectHQ, v4.x) is a different third-party package.
- Unverified: minimum Python (PyPI says 3.10, README says 3.11). Use 3.11+.

## TypeScript SDK
v2 split into `@modelcontextprotocol/client` and `@modelcontextprotocol/server`. Legacy `@modelcontextprotocol/sdk` v1 still patched.

## MCP Inspector
Official debugger: `npx @modelcontextprotocol/inspector` (web UI), `--cli` for scripts. Useful to show the builder "what the agent sees".
