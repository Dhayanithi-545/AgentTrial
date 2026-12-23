"""Guards for a public, no-login website.

1. check_url(): only public https MCP URLs. Blocks private/internal addresses, so nobody
   can use our server to reach machines inside a network (called SSRF).
2. RateLimiter: how many checks / scans one visitor (IP address) may start.
3. clean_headers(): only simple login headers pass; nothing that changes how HTTP works.
"""

import ipaddress
import os
import socket
import time
from urllib.parse import urlsplit

ALLOW_LOCAL = os.environ.get("AGENTTRIAL_ALLOW_LOCAL") == "1"  # only for development on your own PC
BLOCKED_HEADERS = {"host", "content-length", "content-type", "accept", "connection", "transfer-encoding",
                   "cookie", "mcp-session-id", "mcp-protocol-version"}


class Rejected(Exception):
    """The request is not allowed. The message is safe to show the visitor."""


def check_url(url):
    """Return the URL if it is a public https MCP endpoint, else raise Rejected."""
    url = (url or "").strip()
    parts = urlsplit(url)
    if parts.scheme != "https" and not (ALLOW_LOCAL and parts.scheme == "http"):
        raise Rejected("Use a full https:// link to the MCP server (for example https://example.com/mcp).")
    if not parts.hostname:
        raise Rejected("This link has no host name.")
    if parts.username or parts.password:
        raise Rejected("Do not put a username or password in the link. Use the login fields instead.")
    if not ALLOW_LOCAL:
        for address in resolve(parts.hostname, parts.port or 443):
            ip = ipaddress.ip_address(address)
            if not ip.is_global or ip.is_multicast:
                raise Rejected("This link points to a private or internal address. Only public servers can be tested.")
    return url


def resolve(host, port):
    try:
        return {info[4][0] for info in socket.getaddrinfo(host, port, proto=socket.IPPROTO_TCP)}
    except socket.gaierror:
        raise Rejected(f"Could not find the server '{host}'. Check the link.") from None


def clean_headers(headers):
    """Keep up to 5 simple login headers. Values stay in memory only."""
    headers = headers or {}
    if len(headers) > 5:
        raise Rejected("At most 5 login headers.")
    clean = {}
    for name, value in headers.items():
        name, value = str(name).strip(), str(value).strip()
        if not name or not value:
            continue
        if name.lower() in BLOCKED_HEADERS or not name.replace("-", "").isalnum() or len(value) > 4000:
            raise Rejected(f"The header '{name[:40]}' is not allowed.")
        clean[name] = value
    return clean


class RateLimiter:
    """At most `limit` actions per visitor in `window` seconds (kept in memory)."""

    def __init__(self, limit, window, label):
        self.limit, self.window, self.label = limit, window, label  # label: "3 scans per day"
        self.seen = {}

    def hit(self, visitor):
        now = time.time()
        recent = [t for t in self.seen.get(visitor, []) if now - t < self.window]
        if len(recent) >= self.limit:
            wait = int(self.window - (now - recent[0])) // 60 + 1
            raise Rejected(f"Limit reached ({self.label}). Try again in about {wait} min.")
        recent.append(now)
        self.seen[visitor] = recent
