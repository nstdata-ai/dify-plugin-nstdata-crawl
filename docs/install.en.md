# Install Nstdata Crawl in Dify

English · [Chinese](install.zh-CN.md)

Install the plugin from Dify Marketplace, connect your Nstdata Crawl API key, then run one scrape. You can do all three in your workspace before importing a tender workflow. You’ll need workspace permission to install plugins and an Nstdata account with Crawl access.

## 1. Find the plugin in Marketplace

Open **Marketplace** in Dify and search for **Nstdata Crawl**. If the search is sensitive to spaces, try `nstdata`. Open **nstdata-crawl** by **nstdata-dev**. [Official listing](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl)

![Marketplace search for nstdata returns the Nstdata Crawl plugin](images/quickstart/search.png)

**Identify the plugin.** The v0.2.2 release icon includes the `nstdata` wordmark. Marketplace search and the listing currently show the blue-and-purple symbol. Check the plugin name **nstdata-crawl** and publisher **nstdata-dev** when installing.

![Icon shown in the GitHub v0.2.2 release](images/quickstart/release-icon.png)

## 2. Install it in your workspace

Click **Install**, select the intended workspace if prompted, and confirm. Back in Dify, open **Integrations → Tools → Tool Plugin** and select **nstdata-crawl**. The installed tool provider lists **Scrape webpage**, **Webpage to knowledge document**, and **Extract product quote**.

![Official Nstdata Crawl listing with the publisher and Install button](images/quickstart/marketplace.png)

## 3. Connect your Crawl API key

Open **API Key Authorization Configuration** on the installed plugin. Give the credential a name such as `Nstdata Crawl – Team`, paste your own **Nstdata API Key**, choose who may use it, and click **Save**. Get the key from the Nstdata dashboard using an account with Crawl access. Scrapes use that account’s credits. [Nstdata dashboard](https://app.nstdata.io/)

![Empty Nstdata API key form in Dify](images/quickstart/credential.png)

## 4. Scrape one page and check the result

1. In **Studio**, create a **Workflow** and add a tool after **User Input** (shown as **Start** in some versions).
2. Choose **nstdata-crawl → Scrape webpage**. Select the saved credential if prompted. Set **Webpage URL** to `https://example.com/`.
3. Add an **Output** node. Name its output `markdown` and map it to **Scrape webpage → text**. Run the workflow.
4. Look for the page body in `markdown`. In our self-hosted test, it began **“This domain is for use in documentation examples”**. The tool’s `truncated` flag tells you if the text is partial. A successful save in the credential form alone does not test a scrape.

![The Markdown body returned by a real scrape of example.com](images/quickstart/smoke-result.png)

The plugin is ready to use in your own workflows. To try the European tender examples, continue to the [separate workflow import guide](european-tenders.en.md).

## Alternative installation methods

| When to use it | Steps |
| --- | --- |
| **GitHub** — select a specific release | Under **Tool Plugin → Install → GitHub**, paste `https://github.com/nstdata-ai/dify-plugin-nstdata-crawl`. Select a release, select its matching `.difypkg` asset, and confirm. |
| **Local Package File** — you already have the release file | Download the `.difypkg` attached to the release. In Dify, choose **Install → Local Package File**, select that file, and confirm the publisher and version. |

Use a release file accepted by your workspace’s signature policy. After either method, continue with the credential and test steps above. [GitHub releases](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases)
