# Import the European tender workflows into Dify

English · [Chinese](european-tenders.zh-CN.md)

Install **Nstdata Crawl** and test a scrape first. The plugin supplies the tools. Each workflow below is a separate Dify **Chatflow** you create by importing its YAML file. You can import either one independently. [Plugin installation guide](install.en.md)

| What would you like to do? | English workflow file | First message |
| --- | --- | --- |
| Find buyers for a product and read up to two notices | [European Tender Scout](../examples/workflows/european-tender-scout.en.yml) | `MRI equipment` |
| Compare notices for one category across successive checks | [European Tender Watch](../examples/workflows/european-tender-watch.en.yml) | `Follow MRI equipment` |

## 1. Import one file

Save the chosen `.yml` file to your computer. On GitHub, open the file and use **Download raw file**. In Dify **Studio**, open **Create → Import App → From file**. Choose the file and click **Create**. A workspace with an empty Studio may show **Import App** directly. The screenshot shows the Scout file. Use the same dialog for Watch.

![Import App dialog with the English Scout file selected](images/quickstart/import-app.png)

## 2. Verify the tool connection

Open the imported canvas. Select a **Crawl** tool node and check that it uses **nstdata-dev/nstdata-crawl → Scrape webpage**. Select the workspace credential you tested if prompted. The YAML contains no API key. TED’s public search supplies notice metadata, and Nstdata Crawl reads selected notice pages. If TED search fails, check the HTTP status in the run log before treating the result as an empty search.

The canvas labels, commands and report text are in English. For an English end-user interface, also set the published web app’s **display language** to **English**. Official buyer names and linked source notices retain their original spelling.

## 3. Run the example you chose

**Scout** — In **Preview**, send `MRI equipment`, `Fire alarm installation`, or an eight-digit category such as `CPV 33113000`. The workflow checks up to 20 recent competition notices from the last 90 days and selects up to two different buyers. Open the linked TED notice to verify the deadline and original wording. If a page cannot be read, the card identifies the structured TED record as its source.

![How the Scout workflow selects buyers and reads TED notices](images/en/05-europe-flow.png)

**Watch** — In a fresh chat, send `Follow MRI equipment` or `Follow CPV 33113000`. The first check creates a baseline. Later, send `Check for updates` in the **same conversation**. The report lists new notices and changes to tracked fields with source links. Use `My subscription` to check the category, `Unfollow` to stop following it, or a separate conversation for another category.

### Reproduce a real deadline change

In a **separate chat** with Watch, run the following messages one at a time.

1. `Replay 2026-12-03 33113000` — establishes the historical baseline.
2. `Replay 2026-12-04 33113000` — in the recorded run, one notice was new and one changed. The Czech hospital’s submission deadline moved from **December 31, 2026** to **January 6, 2027**, both at 10:00 local time. The report links both versions, and Nstdata Crawl verified the revised notice.
3. Repeat the second message. With the same source records, the expected result is **No new notices or changes to tracked fields**.

![English Watch report with the old and new deadlines and both TED source links](images/quickstart/watch-result.png)

The sample is a historical comparison. Live searches depend on the notices available on the day of the run. [Earlier notice](https://ted.europa.eu/en/notice/-/detail/830516-2026) · [Revised notice](https://ted.europa.eu/en/notice/-/detail/846742-2026)

## Daily checks and delivery

Importing Watch enables interactive checks. To run it daily in another deployment, publish the Chatflow, then configure a scheduler to call its chat API. Start the subscription through that API and save the returned `conversation_id`. For subsequent calls, send `Check for updates` with the same `user` and `conversation_id`. Deliver a digest only when it reports new or changed notices. Keep the Dify app API key in the scheduler’s credentials. The Nstdata key stays in the plugin connection. The YAML carries workflow logic only. The scheduler and email destination belong to the deployment.

For a broad CPV category, a check may exceed the 50-notice limit. Watch reports that the check was incomplete and keeps the previous baseline, so a failed or oversized search never becomes a “no changes” report.
