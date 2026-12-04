# Find European public buyers for your product with Dify and Nstdata Crawl

[简体中文](european-tenders.zh-CN.md) · English

Two hospitals can buy the same type of MRI scanner and need very different bids. A Czech notice included eight years of post-warranty service. A Polish hospital asked for delivery, installation and commissioning. This workflow starts with the product you sell and brings the buyer’s words, deadline and notice link into one conversation.

![From a product query to a sourced buyer brief](images/en/05-europe-flow.png)

## Try it in Dify

1. Follow the [installation guide](install.en.md) and import the [English TED workflow](../examples/workflows/european-tender-scout.en.yml) into Studio.
2. Open **Preview** and send **MRI equipment** or **Fire alarm installation**. For another procurement category, enter `CPV` followed by its eight-digit code, such as `CPV 33113000`. CPV is the Common Procurement Vocabulary used to classify public purchases.
3. Read the buyer, scope and local deadline. Follow **Open the original TED notice** to check lot documents and amendments before acting. TED search requires no separate key. Up to two selected notices are sent to Nstdata Crawl per query.

![English template imported into the Dify canvas](images/en/06-canvas.png)

| Step on the canvas | What happens |
| --- | --- |
| Map the product to a CPV code | The supported product phrases and explicit CPV codes become search criteria. Other input returns examples you can try. |
| Search TED notices | The HTTP node requests competition notices published in the past 90 days and reads up to 20 entries from the newest page. Publication date and submission deadline are separate fields. |
| Select notices from distinct buyers | The code node removes duplicate procedures and selects up to two buyers, prioritizing verifiable upcoming single-lot deadlines. The answer distinguishes zero matches from a failed search. |
| Crawl the first or second notice | The Nstdata **Scrape webpage** tool retrieves the selected notice as Markdown. The second call runs only when a second buyer is available. Quotations may be in the buyer’s language. |
| Build the buyer brief | The workflow combines the index fields with verified page text and links to the source. If the full text cannot be verified, the card identifies which details came from TED’s structured record. |

![The first Crawl node selected in the English canvas](images/en/09-crawl-node.png)

## What the saved examples show

**MRI equipment.** The Czech project sought one 3T scanner with accessories and 96 months of post-warranty service. The Polish hospital’s evaluation gave 60 points to price, 20 to the warranty period and 20 to quality. A sales team could check its local service partner for the first bid and model warranty options for the second. [Read the English case record](../examples/results/mri-equipment.en.md).

![English rendering of the saved MRI buyer briefs, with original notice excerpts](images/en/07-archived-result.png)

**Fire alarm installation.** The search surfaced a Czech design-and-build parking structure and a Norwegian framework for electrical works. Both are relevant leads for a supplier, but a category match alone does not tell you whether to bid directly or approach a contractor. [Read the English case record](../examples/results/fire-alarm-installation.en.md).

The illustrated cases come from the December 4, 2026 self-hosted runs. In a later replay, TED initially returned HTTP 503. On retry the index responded, but neither notice yielded readable Markdown. The workflow still returned the index fields and original links, marking the scope as unverified. Historical excerpts and deadlines should be checked against the latest notice.
