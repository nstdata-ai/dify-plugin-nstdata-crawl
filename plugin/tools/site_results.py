from time import monotonic

from dify_plugin import Tool

from crawl import CrawlError, call_tool, connection, read_markdown


class SiteResults(Tool):
    def _invoke(self, tool_parameters):
        crawl_id = str(tool_parameters.get("crawl_id") or "").strip()
        if not crawl_id:
            raise CrawlError("Enter the ID from Crawl website.")
        deadline = monotonic() + 60
        with connection(self.runtime.credentials.get("api_key", "")) as client:
            state = call_tool(client, "nstdata_crawl_status", {"crawlId": crawl_id}, deadline)
            status = state.get("status")
            if not isinstance(status, str):
                raise CrawlError("Missing site crawl status.")
            rows = []
            next_cursor = ""
            if status == "completed":
                args = {"crawlId": crawl_id, "limit": 2}
                if tool_parameters.get("after_cursor"):
                    args["afterCursor"] = tool_parameters["after_cursor"]
                batch = call_tool(client, "nstdata_crawl_pages", args, deadline)
                if not isinstance(batch.get("data"), list):
                    raise CrawlError("The service returned an invalid page batch.")
                next_cursor = batch.get("nextCursor") or ""
                for page in batch["data"]:
                    row = {k: page[k] for k in ("url", "taskId", "status", "success", "errorCode") if k in page}
                    if page.get("status") == "completed" and page.get("success") is not False:
                        try:
                            row["markdown"], row["truncated"] = read_markdown(client, page, deadline)
                        except CrawlError as error:
                            row["error"] = str(error)
                    rows.append(row)
        yield self.create_variable_message("status", status)
        yield self.create_variable_message("next_cursor", next_cursor)
        yield self.create_variable_message("pages", rows)
        yield self.create_json_message({"crawl_id": crawl_id, "status": status, "pages": rows, "next_cursor": next_cursor})
