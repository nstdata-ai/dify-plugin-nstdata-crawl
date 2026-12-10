import json
import unittest
from unittest.mock import patch

import httpx

import crawl


class CrawlTests(unittest.TestCase):
    def transport(self, handler):
        original = httpx.Client
        def client(**kwargs):
            return original(transport=httpx.MockTransport(handler), **kwargs)
        self.addCleanup(patch.stopall)
        patch.object(crawl.httpx, "Client", side_effect=client).start()

    def serve(self, *payloads):
        calls = []
        replies = iter(payloads)
        def handle(request):
            self.assertEqual(str(request.url), crawl.MCP_URL)
            self.assertEqual(request.headers["X-API-Key"], "fixture")
            body = json.loads(request.content)
            calls.append(body)
            return httpx.Response(200, json={"jsonrpc": "2.0", "id": 1, "result": next(replies)})
        self.transport(handle)
        return calls

    def test_save_credentials_only_lists_tools(self):
        calls = self.serve({"tools": [{"name": crawl.SCRAPE}]})
        crawl.validate_key("fixture")
        self.assertEqual([x["method"] for x in calls], ["tools/list"])

    def test_inline_result(self):
        calls = self.serve({"structuredContent": {"status": "completed", "data": {"markdown": "# Title"}}})
        self.assertEqual(crawl.scrape("fixture", "https://example.com"), ("# Title", False))
        self.assertEqual(calls[0]["params"]["arguments"]["formats"], ["markdown"])
        self.assertEqual(len(calls), 1)

    def test_js_options_in_transmitted_mcp_request(self):
        for setting, expected in (({}, None), ({"js_render": False, "wait_ms": 2}, None),
                                  ({"js_render": True, "wait_ms": 2200}, {"waitFor": 2200}),
                                  ({"js_render": True}, {"waitFor": 5000})):
            calls = self.serve({"structuredContent": {"data": {"markdown": "# Page"}}})
            crawl.scrape("fixture", "https://example.com", setting)
            self.assertEqual(calls[0]["params"]["arguments"]["options"].get("jsRender"), expected)
            patch.stopall()
        for wait in (999, 30001, 1200.5, True):
            with self.assertRaises(crawl.CrawlError):
                crawl.render_options({"js_render": True, "wait_ms": wait})
        self.assertGreater(crawl.render_options({"js_render": True, "wait_ms": 30000})["timeout"], 30000)

    def test_reference_with_unicode_offsets(self):
        calls = self.serve({"structuredContent": {"data": {"markdownRef": "fixture-ref"}}},
                           {"structuredContent": {"text": "你好", "offset": 0, "nextOffset": 2}},
                           {"structuredContent": {"text": "🕊", "offset": 2}})
        self.assertEqual(crawl.scrape("fixture", "https://example.com"), ("你好🕊", False))
        self.assertEqual([x["params"]["name"] for x in calls], [crawl.SCRAPE, crawl.READ, crawl.READ])

    def test_marker_for_partial_content(self):
        self.serve({"structuredContent": {"data": {"markdown": "a" * 32001}}})
        text, partial = crawl.scrape("fixture", "https://example.com")
        self.assertEqual(len(text), 32000)
        self.assertTrue(partial)

    def test_recovery_reference(self):
        self.serve({"isError": True, "structuredContent": {"error": {
            "code": "OUTPUT_LIMIT", "recovery": {"markdownRef": "r", "truncated": True}}}},
            {"structuredContent": {"offset": 0, "text": "Partial"}})
        self.assertEqual(crawl.scrape("fixture", "https://example.com"), ("Partial", True))

    def test_credential_redirect_and_errors_are_sanitized(self):
        requests = []
        def handle(request):
            requests.append(request)
            return httpx.Response(307, headers={"Location": "https://other.example/"}, text="private echo")
        self.transport(handle)
        with self.assertRaisesRegex(crawl.CrawlError, "HTTP 307"):
            crawl.validate_key("fixture")
        self.assertEqual(len(requests), 1)

    def test_no_automatic_resubmission(self):
        calls = self.serve({"isError": True, "structuredContent": {"error": {"message": "private echo"}}})
        with self.assertRaisesRegex(crawl.CrawlError, "could not retrieve"):
            crawl.scrape("fixture", "https://example.com")
        self.assertEqual(len(calls), 1)

    def test_reject_invalid_inputs_before_network(self):
        for value in ["file:///etc/foo", "https://user:pass@example.com", "http://127.0.0.1/",
                      "http://localhost", "http://[::1]/", "https://example.com:abc", None]:
            with self.subTest(value=value), self.assertRaises(crawl.CrawlError):
                crawl.public_url(value)

    def test_empty_or_pending_is_not_success(self):
        self.serve({"structuredContent": {"data": {"markdown": " "}}},
                   {"structuredContent": {"status": "processing", "data": {"markdown": "pending"}}})
        for _ in range(2):
            with self.assertRaises(crawl.CrawlError):
                crawl.scrape("fixture", "https://example.com")

    def test_no_progress_is_an_error(self):
        self.serve({"structuredContent": {"data": {"markdownRef": "r"}}},
                   {"structuredContent": {"text": "", "offset": 0, "nextOffset": 0}})
        with self.assertRaisesRegex(crawl.CrawlError, "continuation"):
            crawl.scrape("fixture", "https://example.com")

    def test_event_stream_with_notifications(self):
        packet = json.dumps({"jsonrpc": "2.0", "id": 1, "result": {"tools": [{"name": crawl.SCRAPE}]}})
        body = 'data: {"method":"notifications/progress"}\n\nevent: message\ndata: ' + packet + "\n\n"
        self.transport(lambda request: httpx.Response(200, headers={"Content-Type": "text/event-stream"}, text=body))
        crawl.validate_key("fixture")
