# nstdata-crawl for Dify

Give **Scrape webpage** a public URL to get its main text as Markdown. It uses the hosted Nstdata Crawl MCP with your own Nstdata account.

## Import a workflow

[Download the templates and follow the setup guide](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/blob/main/examples/workflows/README.md). In Dify Studio, choose **Create → Import App** and select one `.yml` or `.ifpkg` file. Configure the required credentials in your workspace.

- **Website to Knowledge Base** reads up to three pages from a public documentation site. Markdown Exporter creates a [file with source links](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/blob/main/examples/results/knowledge-sample.md). Review it and upload it to Dify Knowledge. No language model is required.
- **B2B Website Research and Email Drafts** uses DeepSeek to weigh evidence from one or two public company pages against your offer. Check the [research report and draft](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/blob/main/examples/results/prospect-brief.md) for an example. The workflow can recommend skipping outreach and never sends email.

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

### Crawl options in 0.4.0

Set these in **Scrape webpage**, **Webpage to knowledge document**, **Extract product quote** or **Crawl website**. Options apply only to new submissions. Existing workflows keep their defaults. Looking up a task does not resubmit it.

| Setting | How to use it |
| --- | --- |
| Proxy Country | Enter a two-letter code such as `US`, `DE` or `JP`. Leave blank for default routing. Proxy traffic may incur separate charges. Language and cookies can also affect the region a site displays. |
| Remove Selectors | Enter CSS selectors such as `nav, footer, .ad` to remove matching elements before extraction. |
| Wait for Selector | Enable **Render JavaScript**, then enter a CSS selector. You can also set the render wait time. The selector is ignored when rendering is off. |
| Use Cookies | Off by default. Save authorized cookies in a dedicated credential and keep them out of the workflow. |

**Try a dynamic page.** Use `https://quotes.toscrape.com/js/`, set country to `US`, enable JavaScript with a `3000` ms wait, wait for `.quote` and remove `.tags`. Look for quotes and authors without the tag list. This public page needs no login.

**Optional cookie example.** Create a separate plugin credential in Dify, enter your API key and save the following example in **Cookies JSON (optional)**. Select this credential on the tool and enable **Use cookies**.

```json
[{"domain":"quotes.toscrape.com","name":"locale","value":"en"}]
```

Each entry requires `domain`, `name` and `value`. Submissions require HTTPS on port 443 and an exact hostname match. The path defaults to `/`, `httpOnly` defaults to `true`, and `secure` must be `true`. Site crawls apply settings to the crawl. Enabling cookies shares them with Nstdata for requests to the target. Use only authorized, low-privilege, short-lived cookies. Avoid personal sessions. Restrict access to the credential and results because websites can return private data.
