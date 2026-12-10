from time import monotonic

from dify_plugin import Tool

from crawl import CrawlError, call_tool, connection, integer_option, public_url, render_options


class SiteCrawl(Tool):
    def _invoke(self, tool_parameters):
        args = {
            "url": public_url(tool_parameters.get("url")),
            "maxPages": integer_option(tool_parameters.get("max_pages", 3), "Max pages", 1, 10),
            "maxDepth": integer_option(tool_parameters.get("max_depth", 1), "Max depth", 0, 10),
            "formats": ["markdown"],
            "options": {"onlyMainContent": False, **render_options(tool_parameters)},
        }
        with connection(self.runtime.credentials.get("api_key", "")) as client:
            result = call_tool(client, "nstdata_crawl_start", args, monotonic() + 45)
        crawl_id = result.get("id")
        if not isinstance(crawl_id, str) or not crawl_id.strip():
            raise CrawlError("No crawl ID was returned. Check task history before resubmitting.")
        yield self.create_variable_message("crawl_id", crawl_id)
        yield self.create_text_message(crawl_id)
