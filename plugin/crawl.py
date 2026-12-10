"""The two read paths used by the single-page tool on Nstdata's stateless MCP server."""
from ipaddress import ip_address
from time import monotonic
from urllib.parse import urlsplit

import httpx
from httpx_sse import EventSource

MCP_URL = "https://mcp.nstdata.io/crawl"
SCRAPE = "nstdata_crawl_scrape"
READ = "nstdata_crawl_read_result"
MAX_CHARS = 32000


class CrawlError(RuntimeError):
    """Safe to show to a workflow user."""


def public_url(value: str) -> str:
    if not isinstance(value, str):
        raise CrawlError("Enter a public HTTP or HTTPS webpage URL.")
    url = value.strip()
    try:
        parts = urlsplit(url)
        host = (parts.hostname or "").rstrip(".").lower()
        port = parts.port
    except ValueError:
        raise CrawlError("The webpage URL is invalid.") from None
    if (parts.scheme not in ("http", "https") or not host or parts.username is not None
            or parts.password is not None or port == 0 or len(url) > 8192
            or "\\" in url or any(c.isspace() or ord(c) < 32 for c in url)):
        raise CrawlError("Enter a public HTTP or HTTPS webpage URL without a username or password.")
    try:
        address = ip_address(host)
        public = address.is_global and not address.is_multicast
    except ValueError:
        public = "." in host and not host.endswith((".localhost", ".local", ".internal"))
    if not public:
        raise CrawlError("Enter a publicly accessible webpage URL.")
    return url


def connection(key: str) -> httpx.Client:
    if not isinstance(key, str) or not key.strip() or not key.strip().isascii() or not all(
        33 <= ord(c) <= 126 for c in key.strip()
    ):
        raise CrawlError("Enter your Nstdata API key in the plugin credentials.")
    return httpx.Client(headers={
        "X-API-Key": key.strip(),
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": "2025-11-25",
    }, follow_redirects=False)


def rpc(client: httpx.Client, method: str, params: dict, deadline: float) -> dict:
    remaining = deadline - monotonic()
    if remaining <= 0:
        raise CrawlError("The time limit was reached. A submitted scrape may have used credits.")
    # Each stateless request has its own response stream and request ID.
    body = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    try:
        with client.stream("POST", MCP_URL, json=body, timeout=httpx.Timeout(remaining, connect=min(8, remaining))) as response:
            if response.status_code in (401, 403):
                raise CrawlError("Nstdata rejected the API key. Check the key and its Crawl access.")
            if response.status_code == 429:
                raise CrawlError("Nstdata rate limit reached. Check your account limits.")
            if response.status_code != 200:
                raise CrawlError(f"Nstdata returned HTTP {response.status_code}. Check service availability and credits.")
            if response.headers.get("content-type", "").split(";")[0].strip() == "text/event-stream":
                for event in EventSource(response).iter_sse():
                    if monotonic() >= deadline:
                        raise CrawlError("Nstdata took too long to respond.")
                    if event.event == "message" and event.data:
                        message = event.json()
                        if isinstance(message, dict) and message.get("id") == 1:
                            break
                else:
                    raise CrawlError("Nstdata closed the stream without a result.")
            else:
                response.read()
                message = response.json()
    except httpx.HTTPError:
        raise CrawlError("Could not reach Nstdata or the request timed out. A submitted scrape may have used credits.") from None
    except ValueError:
        raise CrawlError("Nstdata returned an unreadable response.") from None
    if not isinstance(message, dict) or message.get("id") != 1 or not isinstance(message.get("result"), dict):
        raise CrawlError("Nstdata could not complete the MCP request.")
    return message["result"]


def validate_key(key: str):
    with connection(key) as client:
        result = rpc(client, "tools/list", {}, monotonic() + 15)
    if not any(isinstance(tool, dict) and tool.get("name") == SCRAPE for tool in result.get("tools", [])):
        raise CrawlError("The Nstdata scrape tool is unavailable for this credential.")


def call_tool(client, name, args, deadline):
    result = rpc(client, "tools/call", {"name": name, "arguments": args}, deadline)
    payload = result.get("structuredContent")
    if not isinstance(payload, dict):
        raise CrawlError("Nstdata returned no structured result.")
    if result.get("isError"):
        error = payload.get("error")
        if isinstance(error, dict) and error.get("code") == "OUTPUT_LIMIT":
            recovery = error.get("recovery")
            if name == SCRAPE and isinstance(recovery, dict) and recovery.get("markdownRef"):
                return {"data": recovery}
            raise CrawlError("The page exceeds the Nstdata response limit. Try a shorter page.")
        raise CrawlError("Nstdata could not retrieve this page. Check the URL, Crawl access and available credits.")
    return payload


def integer_option(value, label, minimum, maximum):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not minimum <= value <= maximum or int(value) != value:
        raise CrawlError(f"{label} must be a whole number between {minimum} and {maximum}.")
    return int(value)


def render_options(parameters):
    enabled = parameters.get("js_render", False)
    if enabled in (False, None, "false", ""):
        return {}
    if enabled not in (True, "true"):
        raise CrawlError("Invalid JS rendering setting.")
    wait = integer_option(parameters.get("wait_ms", 5000), "JS wait (ms)", 1000, 30000)
    return {"jsRender": {"waitFor": wait}, **({"timeout": wait + 10000} if wait > 20000 else {})}


def scrape(key: str, url: str, parameters=None) -> tuple[str, bool]:
    target = public_url(url)
    options = {"onlyMainContent": True, "timeout": 30000, **render_options(parameters or {})}
    deadline = monotonic() + 60
    with connection(key) as client:
        page = call_tool(client, SCRAPE, {
            "url": target, "mode": "sync", "formats": ["markdown"], "options": options,
        }, deadline)
        if page.get("success") is False or page.get("status") not in (None, "completed"):
            raise CrawlError("The scrape did not finish successfully. No new task was submitted.")
        return read_markdown(client, page, deadline)


def read_markdown(client, page, deadline):
    data = page.get("data")
    if not isinstance(data, dict):
        raise CrawlError("The page returned no readable Markdown.")
    text = data.get("markdown")
    partial = data.get("truncated") is True
    if isinstance(text, str) and text.strip():
        return text[:MAX_CHARS], partial or len(text) > MAX_CHARS
    ref = data.get("markdownRef")
    if not isinstance(ref, str) or not ref:
        raise CrawlError("The page returned no readable Markdown.")
    chunks = []
    offset = 0
    while offset < MAX_CHARS:
        length = min(4000, MAX_CHARS - offset)
        chunk = call_tool(client, READ, {
            "ref": ref, "format": "markdown", "offset": offset, "length": length,
        }, deadline)
        part = chunk.get("text")
        if not isinstance(part, str) or len(part) > length or chunk.get("offset") != offset:
            raise CrawlError("Nstdata returned an invalid Markdown chunk.")
        chunks.append(part)
        offset += len(part)
        if chunk.get("nextOffset") is None:
            break
        if not part or chunk["nextOffset"] != offset:
            raise CrawlError("Nstdata returned an invalid continuation offset.")
    else:
        partial = True
    text = "".join(chunks)
    if not text.strip():
        raise CrawlError("The page returned no readable Markdown.")
    return text, partial
