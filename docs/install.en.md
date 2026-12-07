# Install Nstdata Crawl in Dify and open the European tender workflow

[简体中文](install.zh-CN.md) · English

This walkthrough uses self-hosted Dify Community Edition 1.20.0. You need permission to install integrations, the [0.2.2 plugin package for file installation](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases/download/v0.2.2/nstdata-crawl-0.2.2.difypkg), and a [Nstdata account](https://app.nstdata.io/) with Crawl access. The screenshots show the English interface. [Watch the installation recording with English narration](nstdata-dify-install.mp4).

## Step 1. Install from GitHub

Open **Integrations → Tools → Tool Plugin → Install → GitHub**. Paste `https://github.com/nstdata-ai/dify-plugin-nstdata-crawl`. Continue, select release **v0.2.2** and asset **nstdata-crawl-0.2.2.difypkg**, then confirm **Install**. When the card appears, continue to Step 2.

If only an older version appears, check the [latest GitHub release](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases/latest). Dify can temporarily show a cached list. You can try again later or install the attached file using the steps below.

The GitHub installation screenshots show v0.2.1. Select v0.2.2 for this release.

![Dify shows the GitHub release and its package](images/github/01-github-release.png)

![The three tools available after installing the GitHub release](images/github/03-installed-tools.png)

### Install the same release from a file

The local-file screenshots and recording use v0.2.0. Select the v0.2.2 file when following the same steps.

Open **Integrations → Tools → Tool Plugin**. Click **Install → Local Package File** and select the downloaded `nstdata-crawl-0.2.2.difypkg`.

![Install menu with Local Package File in the English Dify interface](images/01-install-menu.png)

Check the name **nstdata-crawl**, author **nstdata-dev** and version **0.2.2**. Click **Install**. Once the plugin runtime has downloaded its dependencies, open the card in **Tool Plugin**.

![Package confirmation in Dify](images/02-package.png)

This package was tested in a separate self-hosted workspace that accepts unsigned development packages. Dify Cloud installation has not been tested. To reproduce that test, an administrator can set `FORCE_VERIFYING_SIGNATURE=false` in the isolated Compose project's `docker/.env` and run `docker compose up -d --no-deps --force-recreate plugin_daemon` from its Compose directory. Keep the production workspace’s signing policy in place.

## Step 2. Configure your workspace credential

The installed card lists three actions. Click **API Key Authorization Configuration**, give the credential a recognizable name, paste your own Nstdata Crawl key, choose who may use it and click **Save**. Saving checks tool availability. A subsequent scrape draws on the key owner’s Crawl credits.

![The installed plugin and its three actions](images/03-tools.png)
![Credential configuration with the API key field empty](images/04-credential.png)

## Step 3. Verify the connection with one page

Create a workflow in **Studio**. After **Start**, add **nstdata-crawl → Scrape webpage**, enter `https://example.com/` as **Webpage URL** and run the node. Look for **Example Domain** and the body in `text`. Inspect `truncated` to see whether the response is complete. Connect `text` to an **Output** node to show it to the user.

| Action | What the next node can use |
| --- | --- |
| Scrape webpage | Markdown in `text` and a `truncated` flag. |
| Webpage to knowledge document | For `status=ready`, a downloadable Markdown file and source-linked `chunks` to pass to your ingestion step. |
| Extract product quote | A `quote` with the product option, displayed price, availability and supporting text. Route `needs_review` cases to a person. |

## Step 4. Import the English example

In **Studio**, choose **Import App → From file**. If the workspace contains apps already, open **Create → Import App**. Select [european-tender-scout.en.yml](../examples/workflows/european-tender-scout.en.yml), then click **Create**. Open the canvas, check both Crawl nodes, and choose your workspace credential if prompted. In **Preview**, enter **MRI equipment**. Each buyer card links to its TED notice. [Walk through the European tender example](european-tenders.en.md).

![Import App dialog with the English tender template selected](images/en/08-import.png)

If installation stalls, check the plugin task and the daemon’s access to its Python dependencies. If credential validation fails, check Crawl access and outbound HTTPS to `mcp.nstdata.io`. If scraping works but the tender search fails, inspect the HTTP status on **Search TED notices** before interpreting an empty result.
