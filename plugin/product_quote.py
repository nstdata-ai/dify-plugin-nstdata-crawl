"""Extract one supported offer from the main-content Markdown, preserving its evidence."""
import re
from datetime import datetime, timezone
from urllib.parse import urlsplit

CURRENCY = r"(?:USD|CAD|AUD|HKD|GBP|EUR|JPY|CNY|US\$|CA\$|AU\$|HK\$|[$£€¥￥])"
NUMBER = r"\d+(?:[,.]\d+)*"
PRICE = re.compile(
    rf"(?:(?:sale price|current price|our price|price|售价|现价)\s*[:：]?\s*)?"
    rf"(?:(?P<prefix>{CURRENCY})\s*(?P<a>{NUMBER})|(?P<b>{NUMBER})\s*(?P<suffix>{CURRENCY}))",
    re.I,
)
CODES = {"US$": "USD", "CA$": "CAD", "AU$": "AUD", "HK$": "HKD", "£": "GBP", "€": "EUR"}
STOCK = re.compile(r"(?:in stock(?:\s*\(\d+ available\))?|out of stock|sold out|有货|缺货|售罄)", re.I)
QUALIFIER = re.compile(r"regular price|list price|was price|subscription|subscribe|starting at|\bfrom\b|per month|/mo\b|bulk price|每月|起售|原价|订阅|~~", re.I)
STOP = re.compile(r"^(?:#{1,6} |!\[|\[!\[|(?:there are )?multiple versions|related products|quantity[:：]?$)", re.I)


def normalize_amount(raw):
    if re.fullmatch(r"\d+(?:\.\d{1,2})?", raw):
        return raw
    if re.fullmatch(r"\d+,\d{1,2}", raw):
        return raw.replace(",", ".")
    if re.fullmatch(r"\d{1,3}(?:,\d{3})+\.\d{1,2}", raw):
        return raw.replace(",", "")
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+,\d{1,2}", raw):
        return raw.replace(".", "").replace(",", ".")
    return None  # A lone separator before three digits is locale-dependent.


def extract_quote(url, markdown, truncated):
    lines = [line.strip() for line in markdown.splitlines() if line.strip()]
    heading = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
    name = lines[heading][2:].strip() if heading is not None else None
    markers = [i for i, line in enumerate(lines) if re.fullmatch(r"(?:price|价格)\s*[:：]", line, re.I)]
    start = markers[0] if len(markers) == 1 else heading
    section = []
    if start is not None:
        for line in lines[start + 1:start + 26]:
            if STOP.search(line):
                break
            section.append(line)
    near = lines[max(0, start - 10):start] + section if start is not None else []
    option = next((m[1].strip() for line in near if (m := re.fullmatch(r"(?:option|variant|规格)\s*[:：]\s*(.+)", line, re.I))), None)
    sku = next((m[1] for line in near if (m := re.fullmatch(r"(?:SKU|product ID|model number)\s*[:：]\s*([\w./-]+)", line, re.I))), None)
    if not name and len(markers) == 1:
        image_labels = [m[1] for line in lines[:start] if (m := re.match(r"!\[([^\]]+)\]", line))]
        if image_labels and len(set(image_labels)) == 1:
            name = image_labels[0]
    quote = dict(status="needs_review", product=name, variant=option, sku=sku, source_url=url,
                 seller_host=urlsplit(url).hostname, captured_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                 price=None, currency=None, displayed_price=None, availability=next((s for s in section if STOCK.fullmatch(s)), None),
                 evidence=None, reason=None, truncated=truncated)
    candidates = {}
    for line in section:
        cleaned = line.replace("**", "").strip()
        match = PRICE.fullmatch(cleaned)
        if match:
            token = (match["prefix"] or match["suffix"]).upper()
            literal = match["a"] or match["b"]
            candidates[(token, literal)] = (line, cleaned[match.start("prefix" if match["prefix"] else "b"):])
    if truncated:
        quote["reason"] = "The crawler returned partial content."
    elif len(markers) > 1 or len(candidates) != 1 or any(QUALIFIER.search(line) for line in section):
        quote["reason"] = "No unambiguous single-item price in the main offer block."
    elif not (name or sku or option):
        quote["reason"] = "The price could not be tied to a product or selected variant."
    else:
        (token, literal), (line, display) = next(iter(candidates.items()))
        amount = normalize_amount(literal)
        if amount is None:
            quote["reason"] = "The numeric separator is ambiguous."
        else:
            currency = CODES.get(token, token if len(token) == 3 and token.isalpha() else None)
            quote.update(status="observed", price=amount, currency=currency, displayed_price=display, evidence=line,
                         reason=None if currency else "The currency symbol does not identify an ISO currency.")
    return quote
