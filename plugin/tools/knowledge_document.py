import re
from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from crawl import public_url, scrape
from knowledge_document import prepare_document


class WebpageToKnowledgeDocument(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        url = public_url(tool_parameters.get("url"))
        text, partial = scrape(self.runtime.credentials.get("api_key", ""), url, tool_parameters,
                               self.runtime.credentials.get("cookie_secret"))
        result = prepare_document(url, text, partial)
        document = result.pop("markdown")
        for key, value in result.items():
            yield self.create_variable_message(key, value)
        if document:
            yield self.create_text_message(document)
            name = re.sub(r"[^\w.-]+", "-", result["title"]).strip(".-")[:80] or "article"
            yield self.create_blob_message(document.encode("utf-8"), meta={"mime_type":"text/markdown","filename":name+".md"})
        else:
            yield self.create_text_message("Document omitted from ingestion: " + result["status"])
