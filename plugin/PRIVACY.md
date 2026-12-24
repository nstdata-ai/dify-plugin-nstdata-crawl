# Nstdata Crawl privacy notice

This notice covers the tools in the Nstdata Crawl plugin for Dify. The workspace operator chooses which public pages to retrieve and which downstream nodes receive the results.

## Credential and outbound requests

Dify manages the user's Nstdata API key as a workspace tool credential. On save, the plugin sends it as an HTTPS header to `mcp.nstdata.io` to check tool availability. Saving the key does not submit a scrape. A submission sends the public HTTP(S) seed URL and selected extraction settings to the same host. Site crawls may retrieve linked pages within the requested budget. Result reads send the existing task ID, cursor or content reference. Nstdata retrieves the page on behalf of the account and may charge its Crawl credits. When Nstdata returns a content reference, the plugin reads it from the same service. The target website does not receive the Nstdata API key from the plugin. Public URLs can themselves include sensitive query parameters. Supply public links intended for retrieval.

## Optional proxy, selectors and cookies

If configured, a submission sends a country code, removal selectors and JavaScript wait settings to the hosted service. Cookies are optional, stored in a separate masked field of the Dify credential, and disabled by default. Saving a credential checks cookie syntax locally. Only explicitly enabled submissions send cookies to Nstdata for use on the target site. The plugin requires HTTPS on port 443 and checks each domain against the exact seed hostname. Nstdata handles browser cookie scope, redirects and discovered pages. Avoid multi-page cookies unless all pages are authorized. Never send personal sessions. Use a separate restricted credential and remove or rotate it after use. Access to the credential can grant access to private page content. A page can echo its own cookies or other sensitive content into results. Review output before logging, indexing, exporting or sharing it.

## What Dify receives

| Tool | Data returned to the workspace |
| --- | --- |
| Scrape webpage | Main-content Markdown and a flag indicating whether content was truncated. |
| Webpage to knowledge document | For a complete, nonempty document, Markdown text, a downloadable Markdown file and passages with source URLs, headings and content-derived identifiers. Partial or empty documents return status and no ingestible passages. A downstream node controls indexing. |
| Extract product quote | The source URL, time of observation, available product and offer details, and the supporting price text when the offer can be identified. Ambiguous or partial content produces a review status. |
| Crawl website | A task ID for a bounded site crawl. |
| Get website crawl results | Task status, URLs, per-page Markdown or errors, truncation flags and a pagination cursor. |

The plugin processes outputs in memory. It does not maintain a database, write the page or key to its own logs, use analytics, or send extracted data to another extraction or language-model provider. Dify may store credentials, generated files, run history and outputs according to the workspace configuration. Workspace owners control deletion of those copies and any downstream knowledge base, email or export they configure. Nstdata processes the submitted URL and crawl instructions to retrieve the page. URLs and returned content may contain personal information. Its hosted service may process target URLs, request metadata and usage logs for service delivery, billing and security. The [Nstdata Privacy Policy](https://www.nstdata.io/privacy) explains retention, sharing and how to exercise data rights. Workspace owners can follow the privacy contact in that policy for service-side deletion requests. For questions about the Dify plugin, contact [developer@nstdata.io](mailto:developer@nstdata.io).

## Retrieval limits

The plugin rejects embedded URL credentials, obvious local hostnames and nonpublic IP literals. DNS and destination redirect checks during retrieval are handled by the hosted service. Requests bearing the workspace key do not follow HTTP redirects. A single-page scrape requests a 30-second upstream timeout, extended to allow a longer selected render wait. The client budgets 60 seconds for submission and any reference reads and returns up to 32,000 characters. A timeout after submission may consume credits. The plugin does not automatically resubmit the scrape and reports errors without forwarding remote error bodies.
