"""OAuth sign-in ("Log in with ...") for MCP servers that need it, using the MCP SDK's OAuthApp.

Visitors have no AgentTrial account, so each browser gets an anonymous session id in a
cookie. Tokens are kept in memory only (InMemoryOAuthStore), under that session id,
and are gone when the server restarts. Flow:
  1. POST /api/oauth/start {url}  -> the server's sign-in link (opened in a new window)
  2. the sign-in page sends the browser to /api/oauth/{issuer}/callback
  3. we swap the code for a token; the next check or scan for that URL uses it
"""

import os
import secrets

import httpx2
from mcp.client.oauth import InMemoryOAuthStore, OAuthApp, OAuthError, PreRegistrationRequiredError

from engine.settings import ssl_context

PUBLIC_URL = os.environ.get("AGENTTRIAL_PUBLIC_URL", "http://127.0.0.1:8000").rstrip("/")
COOKIE = "agenttrial_session"
CALLBACK_PATH = "/api/oauth/{issuer_hash}/callback"

app = OAuthApp(
    "AgentTrial",
    store=InMemoryOAuthStore(),
    redirect_uri=PUBLIC_URL + CALLBACK_PATH,
    registration_params={"client_uri": PUBLIC_URL},
    http_client_factory=lambda: httpx2.AsyncClient(verify=ssl_context(), timeout=30),
)


def new_session_id():
    return secrets.token_urlsafe(24)


def auth_for(url, session_id):
    """The SDK's httpx2.Auth for this visitor and server."""
    return app.auth(url, user_id=session_id)


async def signed_in_auth(url, session_id):
    """The sign-in to use for a check or scan, or None if this visitor has not signed in to this server."""
    if not session_id:
        return None
    try:
        auth = auth_for(url, session_id)
        return auth if (await auth.status()).state == "authorized" else None
    except OAuthError:
        return None


async def start(url, session_id):
    """Return the sign-in link, or raise ValueError with a plain reason."""
    try:
        request = await auth_for(url, session_id).start_authorization(session_id=session_id)
    except PreRegistrationRequiredError:
        raise ValueError("This server only accepts apps it registered in advance, so sign-in from AgentTrial "
                         "is not possible. Use an access token instead.") from None
    except OAuthError as err:
        raise ValueError(f"The server's sign-in did not start: {err}") from None
    return request.url


async def finish(callback_url, session_id):
    """Swap the code in the callback URL for a token. Returns the MCP server URL."""
    result = await app.finish_authorization(callback_url, user_id=session_id, session_id=session_id)
    return result.server_url
