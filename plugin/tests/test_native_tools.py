import unittest

from knowledge_document import prepare_document
from product_quote import extract_quote


class KnowledgeDocumentTests(unittest.TestCase):
    url = "https://example.org/docs/cache"

    def test_evidence_links_code_blocks_and_repeatable_ids(self):
        md = "# Cache\n\n## Purge[¶](#purge)\n\nClear the cache.\n\n" + chr(96)*3 + "\n# shell comment\npip cache purge\n" + chr(96)*3
        doc = prepare_document(self.url, md, False)
        self.assertEqual(doc["status"], "ready")
        chunk, = doc["chunks"]
        self.assertEqual(chunk["headings"], ["Cache", "Purge"])
        self.assertEqual(chunk["citation"], self.url + "#purge")
        self.assertIn("# shell comment", chunk["text"])
        self.assertIn(self.url, doc["markdown"])
        self.assertEqual(doc["chunks"], prepare_document(self.url, md, False)["chunks"])

    def test_incomplete_or_empty_source_is_not_ingested(self):
        for md, partial, status in [("# Title\n\nSome text", True, "partial"), ("# Heading only", False, "empty")]:
            doc = prepare_document(self.url, md, partial)
            self.assertEqual((doc["status"], doc["markdown"], doc["chunks"]), (status, "", []))


class ProductQuoteTests(unittest.TestCase):
    def quote(self, md, partial=False):
        return extract_quote("https://shop.example.org/pico", md, partial)

    def test_selected_variant_with_gallery_and_ancillary_prices(self):
        md = "![Pico](pico.png)\n\nOption:With Headers\n\nWithout Headers\n\nWith Headers\n\nPrice:\nSale price £4.80\nStock:\nIn stock\nQuantity:\n## Related products\n£1.00"
        row = self.quote(md)
        self.assertEqual((row["product"],row["variant"],row["displayed_price"],row["price"],row["currency"],row["availability"]), ("Pico","With Headers","£4.80","4.80","GBP","In stock"))
        self.assertEqual(row["evidence"], "Sale price £4.80")

    def test_unclear_conditions_missing_price_and_partial_page(self):
        for md, partial in [("# Board\n$10\n$12", False), ("# Board\nfrom $10\n$12", False), ("# Board\n$10", True), ("# Board\n## Related products\n£4", False), ("# Board\n£3.000", False)]:
            row = self.quote(md, partial)
            self.assertEqual(row["status"], "needs_review")
            self.assertIsNone(row["price"])

    def test_keeps_currency_symbol_and_does_not_assume_usd(self):
        row = self.quote("# Board\nSKU: A1\n$10.00\nSold out")
        self.assertEqual((row["displayed_price"],row["currency"],row["sku"],row["availability"]),("$10.00",None,"A1","Sold out"))

    def test_currency_after_local_decimal(self):
        row = self.quote("# Board\n12,50 EUR")
        self.assertEqual((row["price"],row["currency"]), ("12.50","EUR"))
