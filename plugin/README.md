# nstdata-crawl for Dify

Give **Scrape webpage** a public URL to get its main text as Markdown. It uses the hosted Nstdata Crawl MCP with your own Nstdata account.

## Tools

| Workflow tool | Output |
| --- | --- |
| Scrape webpage | Main-content Markdown in `text`, plus `truncated`. |
| Webpage to knowledge document | A downloadable Markdown file in `files`, Markdown in `text`, and `chunks` with section headings, stable IDs and source links. Route pages with `status=ready` to your ingestion step. A partial page returns an empty chunk list. |
| Extract product quote | A `quote` object with the selected option, original price, currency when identifiable, availability and source evidence. Route `status=needs_review` separately when the page omits the offer or its meaning is ambiguous. |
| Crawl website | One crawl ID for the seed and discovered internal pages. Set the maximum pages and depth. |
| Get website crawl results | Poll the same ID. Once complete, read Markdown in batches of two pages. Pass the returned cursor for the next batch. |

All tools share one workspace credential. For dynamic pages, enable **Render JavaScript** on submission and choose a wait of 1,000–30,000 ms (default 5,000). Rendering is off by default. A site crawl defaults to three pages at depth one. Knowledge indexing and comparing multiple offers can be added downstream.

## Setup

1. Install the plugin in your Dify workspace. For local testing, use the Dify plugin debugger or import the versioned `.difypkg` into a workspace that accepts your package signature.
2. In **Integrations → Tools**, open **nstdata-crawl** and add your Nstdata API key. Get a key with Crawl access from the [Nstdata dashboard](https://app.nstdata.io/). Saving credentials lists available tools without submitting a scrape.
3. Allow outbound HTTPS from the plugin runtime to `mcp.nstdata.io`. The server address is included in the plugin.

## Usage

Add **Tools → nstdata-crawl → Scrape webpage** to a workflow. Set **Webpage URL** to a public URL or bind it to a user input. Run the node. Pass its **text** output to an LLM or an Output node. Each execution requests one potentially billable single-page scrape using the credential owner's credits.

Example workflow: **User Input (url) → Scrape webpage → Output (text)**. To summarize the page, insert an LLM node before Output and use the scrape node's text in its prompt.

The plugin requests main content in Markdown. Some pages have no readable text. Long pages may return a storage reference. The plugin reads that reference through the same MCP service and returns at most 32,000 Unicode characters. The **truncated** output is true if the service or the plugin reports partial content. A timeout after submission can still use credits. The plugin never retries the scrape automatically.

[Source repository](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl) · [Remote MCP documentation](https://github.com/nstdata-ai/nstdata-mcp-server/blob/main/docs/remote.md) · [Privacy](PRIVACY.md) · [Chinese README](readme/README_zh_Hans.md)

Plugin support: [developer@nstdata.io](mailto:developer@nstdata.io). [Nstdata Privacy Policy](https://www.nstdata.io/privacy).
