# Nstdata Crawl for Dify

English · [简体中文](README.zh-CN.md)

Turn a public webpage into Markdown, a source-linked knowledge document, or a product quote in a Dify workflow. All three tools use the hosted Nstdata Crawl MCP and one workspace API key.

Search for **Nstdata Crawl** in Dify Marketplace to install the currently approved version. [Open the Marketplace listing](https://marketplace.dify.ai/plugin/nstdata-dev/nstdata-crawl)

## Install v0.2.2 from GitHub

1. Open **Integrations → Tools → Tool Plugin → Install → GitHub** in your Dify workspace. Enter `https://github.com/nstdata-ai/dify-plugin-nstdata-crawl`.
2. Select **v0.2.2**, choose **nstdata-crawl-0.2.2.difypkg**, and confirm installation. You can also download the same file and select **Local Package File**. This release is unsigned. Use a self-hosted workspace whose installation policy accepts it. [Download the release asset](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases/download/v0.2.2/nstdata-crawl-0.2.2.difypkg).
3. Open **nstdata-crawl → API Key Authorization Configuration** and save a key with Crawl access. The plugin runtime needs outbound HTTPS access to `mcp.nstdata.io`. [Get a key](https://app.nstdata.io/).
4. Create a workflow with **User Input → Scrape webpage → Output**. Give the tool `https://example.com/`, bind Output to the tool’s `text`, and run it. The Markdown should contain **Example Domain**. [Illustrated setup guide](docs/install.en.md).

## Choose a tool

| Tool | What it returns | Example next step |
| --- | --- | --- |
| Scrape webpage | Main-content Markdown and a `truncated` flag | Send the text to a summary or evidence-extraction step. |
| Webpage to knowledge document | A Markdown file and source-linked chunks with headings and stable IDs | Index the chunks when `status=ready`. Partial pages return no chunks. |
| Extract product quote | A quote with the selected option, displayed price, availability and supporting text | Compare the same variant across stores. Route `needs_review` to a person. |

Each call takes one URL and submits one potentially billable scrape. The plugin follows content references and returns up to 32,000 Unicode characters. It reports truncation and does not automatically resubmit a timed-out scrape. [Privacy and data handling](plugin/PRIVACY.md). [Nstdata Privacy Policy](https://www.nstdata.io/privacy) · [Plugin support](mailto:developer@nstdata.io).

## Try the European Tender Scout

Enter **MRI equipment** or **Fire alarm installation**. The workflow searches the EU’s TED procurement index, chooses up to two distinct buyers, then uses Crawl to check their notices. Each brief includes a source link, the published deadline when available, and relevant terms. When notice text is unavailable, it labels what came from the index.

![European tender workflow, from a product query to two source-linked buyer briefs](docs/images/en/05-europe-flow.png)

Download the YAML and open **Studio → Import App → From File**. After import, select your own plugin credential. The examples include no credentials.

[Download English workflow](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/v0.2.2/examples/workflows/european-tender-scout.en.yml) · [Workflow walkthrough](docs/european-tenders.en.md) · [Example MRI results](examples/results/mri-equipment.en.md) · [Example fire alarm results](examples/results/fire-alarm-installation.en.md) · [Installation video, local-file method](docs/nstdata-dify-install.mp4)

## Develop and package

The [plugin source](plugin/) contains the provider, tool definitions, tests and pinned Python dependencies. From the repository root, run the following commands with Python 3.12, an active virtual environment and the Dify plugin CLI.

```sh
python -m pip install -r plugin/requirements.txt
(cd plugin && python -m unittest discover -s tests -v)
dify plugin package ./plugin
```

[MIT license](LICENSE) · [Hosted Crawl MCP documentation](https://github.com/nstdata-ai/nstdata-mcp-server)
