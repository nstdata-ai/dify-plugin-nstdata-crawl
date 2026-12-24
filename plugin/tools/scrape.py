from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from crawl import scrape


class ScrapeWebpage(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        text, partial = scrape(self.runtime.credentials.get("api_key", ""), tool_parameters.get("url"), tool_parameters,
                               self.runtime.credentials.get("cookie_secret"))
        yield self.create_text_message(text)
        yield self.create_variable_message("truncated", partial)
