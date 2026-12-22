# Two Dify workflows for public websites

| Workflow | Start with | Get |
| --- | --- | --- |
| [Website to Knowledge Base](website-to-knowledge-base.marketplace.en.yml) | A public documentation URL | A downloadable Markdown document with source links |
| [B2B Website Research and Email Drafts](b2b-prospect-research.marketplace.en.yml) | An English product page and what you sell | Source excerpts, a suggested team, a question to test and, when justified, an email draft |

[简体中文](README.zh-CN.md) · [Sample report and draft](../results/prospect-brief.md)

Install [Nstdata Crawl](https://marketplace.dify.ai/plugin/nstdata-dev/nstdata-crawl) from Dify Marketplace. Check the publisher `nstdata-dev`, then configure your own API key in the workspace tool credentials. Keep keys and private customer details out of run inputs. The knowledge workflow requires no model. The B2B workflow uses DeepSeek. Tests used Dify Community Edition 1.21.0 and Nstdata Crawl 0.3.0.

## Download and import

Both workflows use English labels. Choose one file per row. If your browser displays text, save the raw file with its original extension. See the [plugin setup guide](../../docs/install.en.md) for credentials.

| Workflows | Dify DSL | Dify app |
| --- | --- | --- |
| Website to Knowledge Base | [YML](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/main/examples/workflows/website-to-knowledge-base.marketplace.en.yml) | [IFPKG](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/main/examples/workflows/Website-to-Knowledge-Base.ifpkg) |
| B2B research | [YML](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/main/examples/workflows/b2b-prospect-research.marketplace.en.yml) | [IFPKG](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/main/examples/workflows/B2B-Prospect-Research.ifpkg) |

## Website to Knowledge Base

```mermaid
flowchart LR
    A[Documentation URL] --> B[Crawl or resume]
    B --> C[Check sources and pages]
    C --> D[Download Markdown]
    D -. Manual upload .-> E[Dify Knowledge]
```

**Want to try retrieval first?** Download the [sample Markdown excerpt](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/main/examples/results/knowledge-sample.md) and start at step 4. No crawl is needed for that test.

1. Install [Markdown Exporter](https://marketplace.dify.ai/plugin/bowenliang123/md_exporter) by `bowenliang123` as well. The workflow uses the Markdown to MD tool to create a file. We tested version 4.0.0.
2. In Dify Studio, choose **Create → Import App** and select the [YML file](website-to-knowledge-base.marketplace.en.yml). The [IFPKG](Website-to-Knowledge-Base.ifpkg) is an alternative for versions that support app packages. Choose one format. Check that the two tools resolve and that Crawl has a workspace credential.
3. Choose **Test Run**. Keep [the Nstdata Crawl guide](https://docs.nstdata.io/docs/crawl/workflow) as the public URL. Leave **Resume ID** empty and **Render JavaScript** off. Open the report, check the sources and download the .md file from `files`. Enable rendering only for pages that need it. It does not guarantee access.
4. In **Knowledge**, create a private knowledge base or open a test one. Upload the downloaded .md file as a document. Choose General text and Economical indexing for a keyword test. This workflow never writes directly to your knowledge base.
5. Automatic splitting works. To preserve the source line with each section, use custom splitting. Set the delimiter to `\n\n---\n\n` (a line with three hyphens between blank lines), maximum chunk length to 1,200 and overlap to 0. Turn off URL removal and whitespace cleanup. Preview before starting the index. Longer sections on other sites may still be split.
6. When indexing completes, use **Retrieval Test** with `jsRender`, `screenshotRef` or `maxPages`. Open a hit and follow its `Source` URL. The full test produced 35 content sections and 38 short field references. The download above contains seven selected segments. A field reference quotes a documentation line or example value. An example value is not a recommended default.

### Reading the report

A new run requests at most three pages including the starting page, with one level of link discovery. It may use Crawl credits. Page order and languages depend on the website. Qualifying pages on the same HTTPS host are sorted, deduplicated and split by heading. The file omits obvious verification pages, failed or truncated pages and URLs with query strings. Review the source before using any content.

| Status | Action |
| --- | --- |
| `ready` | Check the included URLs, then download. This covers the returned batch, not the entire site. |
| `partial` | Inspect the skipped URLs before using the remaining sections. |
| `pending` | Keep the original URL and paste `crawl_id` into **Resume ID** to read the same task. |
| `unavailable` | Look up the ID in the [Crawl dashboard](https://app.nstdata.io/). Resume a running or completed job. If it failed, inspect the error before starting over. Reusing an ID cannot restart a failed job. |
| `submission_unknown` | Check Crawl task history before paying for a new run. |
| Other results | Read `report`. Reject private URLs, check source mismatches and use a smaller section for oversized jobs. |

Use only sites you may process. Never submit sign-in links, credentials, private addresses or customer records. The crawl and selected pages may be logged by your workspace.

A failed lookup can retry once. If a completed page result cannot be read, the workflow asks for that batch once more using the same task and cursor. If the starting page result remains unreadable, it returns `unavailable` without a file. It never automatically submits a new crawl. A useful short guide may be kept. Empty pages, known verification prompts and incomplete pages are skipped. Review the output for site-specific access messages before indexing.

## B2B Website Research and Email Drafts

```mermaid
flowchart LR
    A[Company website] --> B[Check text]
    B -->|Usable| C[DeepSeek assessment]
    C -->|Fit with citations| D[Draft and check email]
    B -->|Read failed| E[Hold with reasons]
    C -->|Weak evidence| E
```

Would you sell to the company or build a feature together? Start with a public product page or a support article. Compare a potential use case with what the company already offers, including reasons to walk away.

1. In Dify Studio, choose **Create → Import App**. Open the [IFPKG](B2B-Prospect-Research.ifpkg) or the [YML](b2b-prospect-research.marketplace.en.yml). Choose one.
2. Install the official [DeepSeek model provider](https://marketplace.dify.ai/plugin/langgenius/deepseek) by langgenius alongside Nstdata Crawl. The tested DeepSeek plugin version is 0.0.29.
3. In the workspace tool credentials, connect your Nstdata account with your own key. Check both Crawl nodes.
4. Open **Settings → Model Provider → DeepSeek** and enter your own DeepSeek API key. Verify that both model nodes can use `deepseek-flash`. A missing model can prevent the workflow from starting.
5. Open **Test Run** with the default [Help Scout source guide](https://docs.helpscout.com/article/1799-manage-scout-sources). Check whether the analysis distinguishes website refreshes from Docs updates.
6. Keep **Assess both** to compare buyer and partner roles. Choose **Sell to the company** to require a direct use case or **Propose an integration** to evaluate a joint feature.
7. Replace the URL and offer. For a second source, enable **Read a second page if available**. Specify a supporting page on the same site or leave it blank for one automatic link selection. If no suitable link is found, the primary page is used alone.

### Review each outcome

| Status | Next step |
| --- | --- |
| `draft_ready` | Inspect `report`, open the sources and compare the first line of `email_draft` with `opening_evidence`. Verify the recipient separately. |
| `verify` | Resolve the open question before drafting. |
| `skip` | The offer may be unrelated or already covered. Stop here. |
| `invalid_input` | Provide an HTTPS public page without credentials, ports or query parameters and a plain English offer. |
| `source_review` | Check for blocked, incomplete, short or unreadable pages. A failed second read holds the draft, even if the first read worked. For `Crawl tool error`, Dify may show partial success. Check the tool node and task history before spending credits on another run. An `empty response` means the tool returned no usable text. |
| `analysis_review` or `draft_review` | Check model access, the evidence, the writer's decision and output validity. |

Both the second page and JavaScript rendering are off by default. Enable rendering only for pages that need it. It cannot guarantee access. Each run can use up to two Crawl requests and two DeepSeek calls. Charges may apply. Send only authorized public URLs to Crawl. The model receives selected public excerpts and the business inputs. Workspace run history may store this data.

Excerpts are normalized for Markdown and whitespace. Long pages are sampled. Source links show the requested URLs. Valid reference IDs do not prove that every inference is correct. The example pitch describes a proposed integration. This workflow performs research on demand, sends no email and makes no CRM updates. Results can vary across runs.

Check both Dify’s execution status and the workflow’s `status` output. A `skip` can be a completed assessment of a poor fit. If Dify reports partial success, inspect the tool or model step in the run history before relying on a file or draft.

[Read the sample report and draft](../results/prospect-brief.md)
