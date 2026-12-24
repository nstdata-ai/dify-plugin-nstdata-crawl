# Install Nstdata Crawl in Dify

English · [Chinese](install.zh-CN.md)

Install the plugin from Dify Marketplace, connect your Nstdata Crawl API key, then run one scrape. You can do all three in your workspace before importing a workflow. You’ll need workspace permission to install plugins and an Nstdata account with Crawl access.

## 1. Find the plugin in Marketplace

Open **Marketplace** in Dify and search for **Nstdata Crawl**. If the search is sensitive to spaces, try `nstdata`. Open **nstdata-crawl** by **nstdata-dev**. [Official listing](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl)

![Searching for nstdata in Dify Marketplace](images/quickstart/market-search-field.png)

## 2. Install it in your workspace

Click **Install** and confirm the target workspace. If an older version is installed, update **nstdata-crawl** to **0.3.0 or later** in that workspace’s plugin manager. For self-hosted deployments, Marketplace lists **Dify 1.20.0** as the minimum version.

Open **Integrations → Tools → Tool Plugin → nstdata-crawl** and check for five tools.

- **Single pages** — Scrape webpage, Webpage to knowledge document, and Extract product quote. The B2B workflow uses Scrape webpage.
- **Multiple pages** — Start a job with Crawl website and use Get website crawl results to read its status and pages.

![Install button in Marketplace](images/quickstart/market-install-action.png)

## 3. Connect your Crawl API key

Open **API Key Authorization Configuration** on the installed plugin. Give the credential a name such as `Nstdata Crawl – Team`, paste your own **Nstdata API Key**, choose who may use it, and click **Save**. Get the key from the Nstdata dashboard using an account with Crawl access. Scrapes use that account’s credits. [Nstdata dashboard](https://app.nstdata.io/)

![Empty Nstdata API key form in Dify](images/quickstart/credential.png)

## 4. Scrape one page and check the result

1. In **Studio**, create a **Workflow** and add a tool after **User Input** (shown as **Start** in some versions).
2. Choose **nstdata-crawl → Scrape webpage**. Select the saved credential if prompted. Set **Webpage URL** to `https://example.com/`.
3. Add an **Output** node. Name its output `markdown` and map it to **Scrape webpage → text**. Run the workflow.
4. Look for the page body in `markdown`. In our self-hosted test, it began **“This domain is for use in documentation examples”**. The tool’s `truncated` flag tells you if the text is partial. A successful save in the credential form alone does not test a scrape.

![The Markdown body returned by a real scrape of example.com](images/quickstart/smoke-result.png)

**Test a dynamic page (0.3.0).** Select the same **Scrape webpage** node on the canvas and change the URL to `https://quotes.toscrape.com/js/`. In that node’s settings, enable **Render JavaScript** and set **JS wait (ms)** to `5000`. Run again and look for a quotation and its author in the mapped `markdown` output. The setting applies to this node.

After the test, [import Website to Knowledge Base or B2B Website Research and Email Drafts](../examples/workflows/README.md). Import the app separately and configure the exporter or model required by your workflow.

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

## Alternative installation methods

| When to use it | Steps |
| --- | --- |
| **GitHub** — select a specific release | Under **Tool Plugin → Install → GitHub**, paste `https://github.com/nstdata-ai/dify-plugin-nstdata-crawl`. Select a release, select its matching `.difypkg` asset, and confirm. |
| **Local Package File** — you already have the release file | Download the `.difypkg` attached to the release. In Dify, choose **Install → Local Package File**, select that file, and confirm the publisher and version. |

Use a release file accepted by your workspace’s signature policy. After either method, continue with the credential and test steps above. [GitHub releases](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases)
