import json
import unittest
from unittest.mock import patch

import httpx
import yaml
from dify_plugin.entities.tool import ToolRuntime
from pathlib import Path

import crawl
from tools.knowledge_document import WebpageToKnowledgeDocument
from tools.product_quote import ExtractProductQuote
from tools.scrape import ScrapeWebpage
from tools.site_crawl import SiteCrawl


COOKIE = dict(domain="example.org", name="locale", value="sample-private")
SETTINGS = dict(url="https://example.org/", js_render=True, wait_ms=2400,
                wait_for_selector=" #price ", proxy_country=" de ", use_cookies=True,
                remove_selectors="nav\n:is(.ad,.share)")


class SubmissionTests(unittest.TestCase):
    def test_all_submission_tools_send_settings_once(self):
        original = httpx.Client
        requests = []

        def handler(request):
            self.assertEqual(str(request.url), crawl.MCP_URL)
            params = json.loads(request.content)["params"]
            requests.append(params)
            result = {"id": "job", "status": "completed", "data": {"markdown": "# Hat\n\nPrice: US$12.00"}}
            return httpx.Response(200, json={"id": 1, "result": {"structuredContent": result}})

        runtime = ToolRuntime(credentials={"api_key": "fixture", "cookie_secret": json.dumps([COOKIE])},
                              user_id=None, session_id=None)
        with patch.object(crawl.httpx, "Client", side_effect=lambda **kw: original(transport=httpx.MockTransport(handler), **kw)):
            for cls in (ScrapeWebpage, WebpageToKnowledgeDocument, ExtractProductQuote, SiteCrawl):
                requests.clear()
                result = list(cls(runtime=runtime, session=None).invoke(SETTINGS.copy()))
                self.assertTrue(result)
                self.assertNotIn(COOKIE["value"], str(result))
                self.assertEqual(len(requests), 1)
                req = requests[0]
                self.assertEqual(req["name"], "nstdata_crawl_start" if cls == SiteCrawl else crawl.SCRAPE)
                options = req["arguments"]["options"]
                self.assertEqual(options["proxy"], {"country": "DE"})
                self.assertEqual(options["jsRender"], {"waitFor": 2400, "waitForSelector": "#price"})
                self.assertEqual(options["removeSelectors"], ["nav", ":is(.ad,.share)"])
                self.assertEqual(options["cookies"], [dict(COOKIE, secure=True, httpOnly=True, path="/")])

    def test_stale_fields_ignored_and_defaults_preserved(self):
        result = crawl.submission_options(SETTINGS["url"], dict(js_render=False, wait_for_selector="p",
                                          proxy_country="  ", use_cookies="false"), "invalid")
        self.assertEqual(result, {})
        self.assertEqual(crawl.submission_options(SETTINGS["url"], {}, None), {})

    def test_validation_is_local_and_sanitized(self):
        cases = [({"url": u}, None) for u in ("http://example.org", "https://example.org:8443",
                                               "https://example.org.other.com", "https://sub.example.org")]
        cases += [({"proxy_country": "USA"}, None), ({"remove_selectors": "a\n"*101}, None),
                  ({"wait_for_selector": "x"*8193}, None), ({}, "sample-private"), ({}, "[]"),
                  ({}, json.dumps([dict(COOKIE, secure=False)])), ({}, json.dumps([dict(COOKIE, value="bad\n")]))]
        with patch.object(crawl, "connection") as connection:
            for changes, raw in cases:
                params = dict(SETTINGS, **changes)
                with self.assertRaises(crawl.CrawlError) as error:
                    crawl.scrape("fixture", params["url"], params, raw or json.dumps([COOKIE]))
                self.assertNotIn(COOKIE["value"], str(error.exception))
            connection.assert_not_called()

    def test_settings_are_not_llm_inputs(self):
        root = Path(crawl.__file__).resolve().parent
        credential = yaml.safe_load((root/"provider/nstdata.yaml").read_text())["credentials_for_provider"]
        self.assertEqual(credential["cookie_secret"]["type"], "secret-input")
        self.assertFalse(credential["cookie_secret"]["required"])
        for f in (root / "tools").glob("*.yaml"):
            params = {p["name"]: p for p in yaml.safe_load(f.read_text())["parameters"]}
            for field in ("use_cookies", "remove_selectors", "proxy_country", "wait_for_selector"):
                if f.stem == "site_results":
                    self.assertNotIn(field, params)
                else:
                    self.assertEqual(params[field]["form"], "form")
            self.assertNotIn("cookie_secret", params)
