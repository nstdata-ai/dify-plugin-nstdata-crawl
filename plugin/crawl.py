"""The two read paths used by the single-page tool on Nstdata's stateless MCP server."""
import json
import re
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
    rendering = {"waitFor": wait}
    selector = option_text(parameters, "wait_for_selector")
    if len(selector) > 8192:
        raise CrawlError("Use a CSS selector of at most 8192 characters.")
    if selector:
        rendering["waitForSelector"] = selector
    return {"jsRender": rendering, **({"timeout": wait + 10000} if wait > 20000 else {})}


def cookies_for_url(raw, url=None):
    error = "Use a Cookies JSON array with name, value and the exact HTTPS domain in your credential."
    if not isinstance(raw, str) or len(raw) > 32768:
        raise CrawlError(error)
    try:
        entries = json.loads(raw)
    except (ValueError, RecursionError):
        raise CrawlError(error) from None
    if not isinstance(entries, list) or not 1 <= len(entries) <= 100:
        raise CrawlError(error)
    target = urlsplit(url) if url else None
    if target and (target.scheme != "https" or target.port not in (443, None)):
        raise CrawlError("Cookies require HTTPS on port 443.")
    cookies = []
    for item in entries:
        if not isinstance(item, dict) or item.keys() - {"name", "value", "domain", "path", "secure", "httpOnly"}:
            raise CrawlError(error)
        name, value, domain = item.get("name"), item.get("value"), item.get("domain")
        path, http_only = item.get("path", "/"), item.get("httpOnly", True)
        if (not isinstance(domain, str) or not re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z][a-z0-9-]+", domain, re.I | re.ASCII)
                or (target and domain.lower() != target.hostname)
                or (cookies and cookies[0]["domain"] != domain.lower())
                or not isinstance(name, str) or not re.fullmatch(r"[!#$%&'*+.^_`|~0-9a-zA-Z-]+", name)
                or not isinstance(value, str) or len(value) > 8192 or re.search(r'[^!-~]|[",;\\]', value)
                or not isinstance(path, str) or not path.startswith("/") or re.search(r"[^!-~]|;", path)
                or not isinstance(http_only, bool) or item.get("secure", True) is not True):
            raise CrawlError(error)
        cookies.append(dict(domain=domain.lower(), name=name, value=value, path=path, httpOnly=http_only, secure=True))
    return cookies


def option_text(parameters, name):
    value = parameters.get(name)
    if value is None:
        return ""
    if not isinstance(value, str):
        raise CrawlError("Use text for the country and CSS selectors.")
    return value.strip()


def submission_options(url, parameters, cookie_secret):
    options = render_options(parameters)
    country = option_text(parameters, "proxy_country")
    if country:
        if not re.fullmatch("[A-Za-z]{2}", country):
            raise CrawlError("Enter a two-letter proxy country code or leave it empty.")
        options["proxy"] = {"country": country.upper()}
    selectors = [s.strip() for s in option_text(parameters, "remove_selectors").splitlines() if s.strip()]
    if len(selectors) > 100 or any(len(s) > 8192 for s in selectors):
        raise CrawlError("Use up to 100 CSS selectors of at most 8192 characters each.")
    if selectors:
        options["removeSelectors"] = selectors
    use_cookies = parameters.get("use_cookies")
    if use_cookies is True or use_cookies == "true":
        options["cookies"] = cookies_for_url(cookie_secret, url)
    elif use_cookies not in (False, "false", None, ""):
        raise CrawlError("Invalid cookie setting.")
    return options


def scrape(key: str, url: str, parameters=None, cookie_secret=None) -> tuple[str, bool]:
    target = public_url(url)
    options = {"onlyMainContent": True, "timeout": 30000, **submission_options(target, parameters or {}, cookie_secret)}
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
