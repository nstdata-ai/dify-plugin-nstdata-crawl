# Nstdata Crawl for Dify

English · [简体中文](README.zh-CN.md)

Turn a public webpage into Markdown, a source-linked knowledge document, or a product quote in a Dify workflow. Single-page tools and site crawls use the hosted Nstdata Crawl MCP and one workspace API key.

## Install from Dify Marketplace

1. Search for **Nstdata Crawl**, select **nstdata-crawl** by **nstdata-dev**, and click **Install**. [Marketplace listing](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl)
2. Open **API Key Authorization Configuration** on the plugin and save a Nstdata key with Crawl access. [Get a key](https://app.nstdata.io/)
3. Run **Scrape webpage** on `https://example.com/` and read the Markdown from `text`. [Illustrated installation guide and alternative methods](docs/install.en.md)

## Choose a tool

| Tool | What it returns | Example next step |
| --- | --- | --- |
| Scrape webpage | Main-content Markdown and a `truncated` flag | Send the text to a summary or evidence-extraction step. |
| Webpage to knowledge document | A Markdown file and source-linked chunks with headings and stable IDs | Index the chunks when `status=ready`. Partial pages return no chunks. |
| Extract product quote | A quote with the selected option, displayed price, availability and supporting text | Compare the same variant across stores. Route `needs_review` to a person. |
| Crawl website | A crawl ID | Start at a public URL and follow internal links. Set maximum pages (default 3, including the seed) and depth (default 1). |
| Get website crawl results | Status, pages with Markdown and a cursor | Poll using the same crawl ID. When completed, pass `next_cursor` as `after_cursor` to read the next batch of two pages. |

**Dynamic pages (v0.3.0).** Enable **Render JavaScript** on the submitting tool when the content loads after the initial HTML. Set the wait to 1,000–30,000 ms (default 5,000). Rendering is off by default. Check the Markdown for the content you need before sending it downstream.

Each single-page operation submits one potentially billable scrape. A site crawl may use credits for multiple pages. The plugin follows content references and returns up to 32,000 Unicode characters. It reports truncation and does not automatically resubmit a timed-out scrape. [Privacy and data handling](plugin/PRIVACY.md). [Nstdata Privacy Policy](https://www.nstdata.io/privacy) · [Plugin support](mailto:developer@nstdata.io).

## Try the European tender workflows

[Find notices with Scout](examples/workflows/european-tender-scout.en.yml) to see current opportunities and their sources. [Track changes with Watch](examples/workflows/european-tender-watch.en.yml) to establish a baseline, then see new notices and revised deadlines for your category. Download an English YAML file, import it in Studio, then select your workspace credential. [Workflow files and import steps](docs/european-tenders.en.md)

![European Tender Scout workflow](docs/images/en/05-europe-flow.png)

[Recorded MRI example](examples/results/mri-equipment.en.md) · [Recorded fire alarm example](examples/results/fire-alarm-installation.en.md)

## Develop and package

The [plugin source](plugin/) contains the provider, tool definitions, tests and pinned Python dependencies. From the repository root, run the following commands with Python 3.12, an active virtual environment and the Dify plugin CLI.

```sh
python -m pip install -r plugin/requirements.txt
(cd plugin && python -m unittest discover -s tests -v)
dify plugin package ./plugin
```

[MIT license](LICENSE) · [Hosted Crawl MCP documentation](https://github.com/nstdata-ai/nstdata-mcp-server)
