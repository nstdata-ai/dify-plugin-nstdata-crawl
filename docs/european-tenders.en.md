# Import the European tender workflows into Dify

English · [Chinese](european-tenders.zh-CN.md)

Install **Nstdata Crawl** and test a scrape first. The plugin supplies the tools. Each workflow below is a separate Dify **Chatflow** you create by importing its YAML file. You can import either one independently. [Plugin installation guide](install.en.md)

| What would you like to do? | English template for Marketplace 0.3.0 | First message |
| --- | --- | --- |
| Find buyers for a product and read up to two notices | [European Tender Scout](../examples/workflows/european-tender-scout.marketplace.en.yml) | `MRI equipment` |
| Compare notices for one category across successive checks | [European Tender Watch](../examples/workflows/european-tender-watch.marketplace.en.yml) | `Follow MRI equipment` |

**Match the installation source.** The table is for [Dify Marketplace](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl) 0.3.0. For GitHub Release v0.3.0 use [Scout for GitHub](../examples/workflows/european-tender-scout.en.yml) or [Watch for GitHub](../examples/workflows/european-tender-watch.en.yml). The packages have different identifiers but the workflows perform the same checks. If Dify reports a missing dependency, check the workspace, plugin source and version.

**Which one fits?** Use Scout to find hospitals buying MRI equipment. Use Watch to track changes to deadlines or scope in that category. Either can run independently. Neither requires a language model. Live checks require outbound access to TED search and the hosted Nstdata MCP.

**For a presentation**, select **Show recorded example** in Preview after importing either template. It displays excerpts saved from actual Crawl results on December 10, 2026, with links to TED. This command runs without a live scrape. Use the category prompts above for a live check.

## 1. Import one file

1. Open a template from the table and select **Download raw file** on GitHub to save the `.yml` file.
2. In Dify **Studio**, select **Create → Import App → From file**. In an empty workspace, you can also select **Import App** directly.
3. For a Marketplace installation, choose `european-tender-scout.marketplace.en.yml` or `european-tender-watch.marketplace.en.yml`, then click **Create**. Import the files separately if you want both apps.

<img src="images/quickstart/import-app.png" width="480" alt="Dify Import App dialog with the Scout Marketplace template selected">

If **Install Integration** appears, check the publisher **nstdata-dev**, plugin **nstdata-crawl** and version **0.3.0**. Confirm the source matches your template and click **Install**. If the canvas still shows **Install** after installation finishes, refresh the page.

## 2. Verify the tool connection

The screenshots below show a fresh import before credentials were configured. If you see an orange **Authorization required** label, select that node and open **API Key Authorization Configuration** in the right panel. Follow the [installation guide](install.en.md) to add your workspace’s Crawl API key or select a saved credential. Check each scrape node listed below and confirm the warning has cleared. The templates contain no API keys.

TED’s public search supplies notice records. Nstdata Crawl reads selected notice pages. If TED search fails, check the HTTP status in the run log before treating the result as an empty search.

The canvas labels, commands and report text are in English. For an English end-user interface, also set the published web app’s **display language** to **English**. Official buyer names and linked source notices retain their original spelling.

### Find the rendering control in the tender templates

Select a **Scrape webpage** node below. Find **Render JavaScript** and **JS wait (ms)** in its settings panel.

| Template | Select these nodes | Output to inspect |
| --- | --- | --- |
| Scout | **Crawl the first notice** and **Crawl the second notice**, configured separately | Inspect each node’s `text` and `truncated` and compare the TED notice number with the buyer card. |
| Watch | **Verify the first notice with Crawl** | The buyer-search branch also contains **Crawl the first notice** and **Crawl the second notice**. When the comparison finds new or changed notices, this branch checks the first notice in the sorted report. The full list of changes comes from TED’s structured records. |

Both templates start with rendering off and a `5000` ms wait value. Enable rendering on the relevant node when needed and choose a wait of `1000–30000` ms. The TED search node finds the notice IDs. The Crawl nodes handle rendering and body extraction.

**How source verification works.** The workflow checks the publication number and procurement description in Crawl Markdown and rejects truncated text. If verification fails, it requests the official TED XML for that number. It quotes the XML only if its publication number matches and it contains a procurement description. If neither source yields a verified body, the report keeps the search record’s lot description when available and links the notice for review. Recorded examples are available only through the explicit demo command.

## 3. Run the example you chose

### Scout · Find buyers

Start with a built-in product name. For other categories, use an eight-digit Common Procurement Vocabulary (CPV) code. For example, `CPV 45312100` covers fire alarm installation. Only the built-in names and the specified code format are recognized.

In **Preview**, send `MRI equipment`, `Fire alarm installation`, or an eight-digit category such as `CPV 33113000`. The workflow checks up to 20 recent competition notices from the last 90 days and selects up to two different buyers. Open the linked TED notice to verify the deadline and original wording. If a page cannot be read, the card identifies the structured TED record as its source.

![How the Scout workflow selects buyers and reads TED notices](images/en/05-europe-flow.png)

**Read a Scout card.** Check the buyer, notice number and publication date, then look for a time zone on the deadline. Scout prioritizes single-lot opportunities with a verifiable upcoming deadline. If several lots have different dates or the deadline is ambiguous, open the relevant lot in the source. TED search can find a record even when the page request returns an access notice. If HTML verification fails, look for a linked TED XML excerpt. When only the search record is available, check the original tender terms before relying on the card.

#### Scout canvas · From buyer search to source notice

[Open the full Scout canvas and zoom in on all 25 nodes](images/quickstart/scout-canvas.png)

[![Full Scout canvas from category input to buyer briefs](images/quickstart/scout-canvas.png)](images/quickstart/scout-canvas.png)

Read from left to right. **Any buyers found?** checks whether the search returned a qualifying buyer. **Crawl the first notice** retrieves the page and **Build the buyer brief** checks the text and prepares the card. If verification fails, **Need the official XML?** routes the request to TED’s XML endpoint. A second buyer goes through the same checks.

![Scout detail showing the buyer check, first scrape and XML decision](images/quickstart/scout-detail.png)

### Watch · Monitor a category

1. In a new chat, send `Follow MRI equipment` or `Follow CPV 33113000`. Look for `Baseline saved`. Watch records notices from the last seven days without alerting you about existing entries.
2. Later, send `Check for updates` in the **same conversation**. Watch compares the results with the last successful check. Use `My subscription` to see the category or `Unfollow` to stop tracking it. Open a separate chat for another category.

#### Watch canvas · From a saved baseline to a change report

[Open the full Watch canvas and zoom in on all 44 nodes](images/quickstart/watch-canvas.png)

[![Full Watch canvas with subscription checks above the buyer search](images/quickstart/watch-canvas.png)](images/quickstart/watch-canvas.png)

Follow the upper branch for subscriptions. **Compare notices with the baseline** compares TED records. When it finds new or changed notices, **Verify the first notice with Crawl** checks the body of just the first notice in the report. Changes appear before new entries. The initial baseline and checks with no changes skip the scrape step.

![Watch detail showing the path to source verification and the path to a saved baseline](images/quickstart/watch-detail.png)

| Report message | What it means |
| --- | --- |
| `Changed` | Watch matched an earlier record. Use both source links to check the deadline, title, buyer, correction or procurement scope. |
| `New` | No saved record matched. A revised notice can appear as new if the buyer name or lot title changed or if a multi-lot project received a new notice number. Check the procedure identifier and lot before following up. |
| `No new notices or changes to tracked fields` | The comparison completed without finding a new entry or a change to a tracked field. |
| `Check incomplete` | Watch kept the last successful baseline. Check the reason and try again. |

Watch compares deadlines only when it can identify a single lot and one deadline date. For multiple lots, check each deadline in the original TED notice.

### Reproduce a real deadline change

Open a **separate chat** with Watch and send these messages in date order. `Replay` queries historical notices online and can use Crawl credits when it finds changes.

1. `Replay 2026-12-03 33113000` — establishes the historical baseline.
2. `Replay 2026-12-04 33113000` — in the recorded run, one notice was new and one changed. The Czech hospital’s submission deadline moved from **December 31, 2026** to **January 6, 2027**, both at 10:00 local time. The report links both versions, and Nstdata Crawl verified the revised notice.
3. Repeat the second message. With the same source records, the expected result is **No new notices or changes to tracked fields**.

![English Watch report with the old and new deadlines and both TED source links](images/quickstart/watch-result.png)

The sample is a historical comparison. Live searches depend on the notices available on the day of the run. [Earlier notice](https://ted.europa.eu/en/notice/-/detail/830516-2026) · [Revised notice](https://ted.europa.eu/en/notice/-/detail/846742-2026)

## 4. Share a web app with your team

1. Run a live check in **Preview**. Look for a buyer card with a TED link in Scout or a saved baseline and a follow-up check in Watch. `Show recorded example` only displays saved results.
2. Click **Publish** in the selected Chatflow and confirm the current version. Copy the Web App URL from **Access Point**. Publish each app separately for two distinct links.
3. Set access permissions, share the web app link with your team and ask a team member to test it with their own account. For self-hosted Dify, use a domain your team can reach. A `localhost` link points to the recipient’s computer. Keep editor URLs and API keys private.
4. Each team member starts Watch with `Follow MRI equipment` in their own web chat and returns to that conversation for subsequent checks. Preview subscriptions do not carry over.

[Dify publishing guide](https://docs.dify.ai/en/cloud/use-dify/publish/README)

## Daily checks and delivery

Importing Watch enables interactive checks. To run it daily in another deployment, publish the Chatflow, then configure a scheduler to call its chat API. Start the subscription through that API and save the returned `conversation_id`. For subsequent calls, send `Check for updates` with the same `user` and `conversation_id`. Deliver a digest only when it reports new or changed notices. Keep the Dify app API key in the scheduler’s credentials. The Nstdata key stays in the plugin connection. The YAML carries workflow logic only. The scheduler and email destination belong to the deployment.

For a broad CPV category, a check may exceed the 50-notice limit. Watch reports that the check was incomplete and keeps the previous baseline, so a failed or oversized search never becomes a “no changes” report.
