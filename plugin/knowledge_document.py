"""Build a Dify-ready Markdown document and section-level citations."""
from collections import Counter
import hashlib
import json
import re
from urllib.parse import urldefrag, urljoin

HEADING = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*)|$)")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
PERMALINK = re.compile(r"""\s*\[(?:¶|#|🔗)\]\(([^ )]+)(?:\s+["'][^)]*["'])?\)$""")


def markdown_blocks(lines):
    """Yield exclusive line ranges for headings, paragraphs and fenced blocks."""
    pos = 0
    while pos < len(lines):
        line = lines[pos]
        start = pos
        pos += 1
        if not line.strip():
            continue
        heading = HEADING.match(line)
        fence = FENCE.match(line)
        if heading:
            yield start, pos, heading
        elif fence:
            marker = fence[1]
            end = re.compile(r"^ {0,3}" + marker[0] + r"{" + str(len(marker)) + r",}[ \t]*$")
            while pos < len(lines):
                pos += 1
                if end.fullmatch(lines[pos - 1]):
                    break
            yield start, pos, None
        else:
            while pos < len(lines) and lines[pos].strip():
                if HEADING.match(lines[pos]) or FENCE.match(lines[pos]):
                    break
                pos += 1
            yield start, pos, None


def passages(markdown, url, limit):
    lines = markdown.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    headings = []
    citation = url
    first = None
    last = 0
    # Character offsets let us measure a candidate passage without rebuilding it.
    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line) + 1)
    for start, end, heading in markdown_blocks(lines):
        if first is not None and (heading or offsets[end] - offsets[first] - 1 > limit):
            yield [name for _, name in headings], citation, "\n".join(lines[first:last])
            first = None
        if heading:
            level = len(heading[1])
            block = re.sub(r"[ \t]+#+[ \t]*$", "", heading[2] or "").strip()
            while headings and headings[-1][0] >= level:
                headings.pop()
            link = PERMALINK.search(block)
            citation = url
            if link:
                destination, fragment = urldefrag(urljoin(url, link[1]))
                if destination == url and fragment:
                    citation = destination + "#" + fragment
                    block = block[:link.start()].strip()
            headings.append((level, block))
        else:
            if first is None:
                first = start
            last = end
    if first is not None:
        yield [name for _, name in headings], citation, "\n".join(lines[first:last])


def prepare_document(url, markdown, truncated):
    url = urldefrag(url)[0]
    header = next((h for _, _, h in markdown_blocks(markdown.splitlines()) if h), None)
    title = PERMALINK.sub("", header[2] or "").strip() if header else ""
    title = title or url
    chunks = []
    occurrences = Counter()
    if not truncated:
        for path, citation, text in passages(markdown, url, 1400):
            if not path and re.fullmatch(r"\s*\[(?:Back to top|Skip to content)\]\([^)]+\)\s*", text, re.I):
                continue
            digest = hashlib.sha256(json.dumps([url, path, text], ensure_ascii=False).encode()).hexdigest()
            occurrences[digest] += 1
            chunks.append(dict(id=f"{digest}-{occurrences[digest]}", title=title, headings=path,
                               source_url=url, citation=citation, text=text, oversize=len(text)>1400))
    status = "partial" if truncated else "ready" if chunks else "empty"
    document = f"Source: <{url}>\n\n{markdown.strip()}\n" if status == "ready" else ""
    if document and header is None:
        document = f"# {title}\n\n{document}"
    return dict(title=title, source_url=url, status=status, truncated=truncated,
                chunk_count=len(chunks), chunks=chunks, markdown=document)
