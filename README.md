<p align="center">
  <img src="docs/images/nstdata-banner.png" alt="Nstdata — Power AI Agent with Internet Data" width="960">
</p>

<h1 align="center">Nstdata Crawl for Dify</h1>
<p align="center">Turn webpages into Markdown, source-linked knowledge documents, and product quotes in Dify.</p>

<p align="center">
  <a href="https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl"><img alt="Install from Dify Marketplace" src="https://img.shields.io/badge/Install%20from%20Dify%20Marketplace-375DFB?style=for-the-badge"></a>
  <a href="docs/install.en.md"><img alt="Quick start" src="https://img.shields.io/badge/Quick%20start-4F46E5?style=for-the-badge"></a>
  <a href="examples/workflows/README.md"><img alt="Workflows" src="https://img.shields.io/badge/Workflows-374151?style=for-the-badge"></a>
</p>

**English** · [简体中文](README.zh-CN.md)

## Install from Dify Marketplace

All tools use the hosted Nstdata Crawl MCP with one Crawl API key per workspace.

1. Search for **Nstdata Crawl**, select **nstdata-crawl** by **nstdata-dev**, and click **Install**. [Marketplace listing](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl)
2. Open **API Key Authorization Configuration** on the plugin and save a Nstdata key with Crawl access. [Get a key](https://app.nstdata.io/)
3. Run **Scrape webpage** on `https://example.com/` and read the Markdown from `text`. [Illustrated installation guide and alternative methods](docs/install.en.md)

## Choose a tool

> **Version 0.3.0 is available on [Dify Marketplace](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl).** If your workspace still shows only three tools, update the plugin. This release adds JavaScript rendering and two site crawl tools, bringing the total to five.

| Tool | What it returns | Example next step |
| --- | --- | --- |
| Scrape webpage | Main-content Markdown and `truncated`, which indicates whether the returned text was cut short | Send the text to a summary or evidence-extraction step. |
| Webpage to knowledge document | A Markdown file and source-linked chunks with headings and stable IDs | Index the chunks when `status=ready`. Partial pages return no chunks. |
| Extract product quote | A quote with the selected option, displayed price, availability and supporting text | Compare the same variant across stores. Route `needs_review` to a person. |
| Crawl website | A crawl ID | Start at a public URL and follow internal links. Set maximum pages (default 3, including the seed) and depth (default 1). |
| Get website crawl results | Status, pages with Markdown and a cursor | Poll using the same crawl ID. When completed, pass `next_cursor` as `after_cursor` to read the next batch of two pages. |

### Enable JavaScript rendering on the canvas (0.3.0)

1. In Dify Studio, open your workflow and select the node that reads the dynamic page. **Scrape webpage**, **Webpage to knowledge document**, **Extract product quote**, and **Crawl website** each have their own setting.
2. In the node settings, enable **Render JavaScript** and set **JS wait (ms)** to `5000`. Rendering defaults to off. The wait accepts 1,000–30,000 milliseconds.
3. For a single-page scrape, open the node’s `text` output and look for the expected title, price, or notice number. A verification prompt can also have `truncated=false`. If the text is empty or contains a challenge, keep the source link for review.

### Pass a site crawl to the next node

Bind the `crawl_id` output of **Crawl website** to **Get website crawl results → Crawl ID**. Leave the cursor empty on the first call. The defaults cover up to three pages including the seed, at depth one. While the job is running, check the same ID again later. Once `status` is `completed`, read each entry in `pages` for its `url` and `markdown`, and check for per-page errors or truncation. If `next_cursor` has a value, pass it as `after_cursor` to the same results tool for the next batch of up to two pages.

Each single-page operation submits one potentially billable scrape. A site crawl may use credits for multiple pages. The plugin follows content references and returns up to 32,000 Unicode characters. It reports truncation and does not automatically resubmit a timed-out scrape. [Privacy and data handling](plugin/PRIVACY.md). [Nstdata Privacy Policy](https://www.nstdata.io/privacy) · [Plugin support](mailto:developer@nstdata.io).

## Import a Dify workflow

[Setup guide and downloads](examples/workflows/README.md) · [中文教程](examples/workflows/README.zh-CN.md)

| Question | Workflow | First run |
| --- | --- | --- |
| Can readers trace each knowledge base answer to its source? | [Website to Knowledge Base](examples/workflows/website-to-knowledge-base.marketplace.en.yml) | Collect up to three pages and download Markdown with a source URL per section. Review the [sample file](examples/results/knowledge-sample.md) before uploading to Knowledge. |
| Is this company worth contacting? | [B2B Website Research and Email Drafts](examples/workflows/b2b-prospect-research.marketplace.en.yml) | DeepSeek weighs a potential fit against contrary evidence. It holds the draft when evidence is weak. [See a research excerpt and email](examples/results/prospect-brief.md). |

Both templates use Nstdata Crawl from Dify Marketplace. Install Markdown Exporter for the first workflow or the DeepSeek provider with a model key for the second. Choose either the `.yml` or the `.ifpkg` file in Dify Studio. Uploading a document and sending a message remain manual steps.

## Develop and package

The [plugin source](plugin/) contains the provider, tool definitions, tests and pinned Python dependencies. From the repository root, run the following commands with Python 3.12, an active virtual environment and the Dify plugin CLI.

```sh
python -m pip install -r plugin/requirements.txt
(cd plugin && python -m unittest discover -s tests -v)
dify plugin package ./plugin
```

[MIT license](LICENSE) · [Hosted Crawl MCP documentation](https://github.com/nstdata-ai/nstdata-mcp-server)
