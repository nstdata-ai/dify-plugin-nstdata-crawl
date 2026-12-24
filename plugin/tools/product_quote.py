from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from crawl import public_url, scrape
from product_quote import extract_quote


class ExtractProductQuote(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        url = public_url(tool_parameters.get("url"))
        text, partial = scrape(self.runtime.credentials.get("api_key", ""), url, tool_parameters,
                               self.runtime.credentials.get("cookie_secret"))
        quote = extract_quote(url, text, partial)
        yield self.create_variable_message("quote", quote)
        yield self.create_variable_message("status", quote["status"])
        if quote["status"] == "observed":
            description = " · ".join(str(v) for v in (quote["product"], quote["variant"], quote["displayed_price"], quote["availability"]) if v)
            yield self.create_text_message(f"{description}\n\nEvidence: {quote['evidence']}\n\nSource: <{url}>")
        else:
            yield self.create_text_message(f"Needs review: {quote['reason']}\n\nSource: <{url}>")
