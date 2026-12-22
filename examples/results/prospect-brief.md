# Would Help Scout be a buyer or an integration partner?

[English guide](../workflows/README.md) · [中文教程](../workflows/README.zh-CN.md)

This excerpt comes from a Dify run on 22 December 2026. The input was [Help Scout’s guide to managing sources](https://docs.helpscout.com/article/1799-manage-scout-sources). The research goal was **Assess both**. The seller proposed comparing snapshots of public pages. Scheduled comparisons are a proposal, and the workflow runs on demand.

## Research excerpt

**Possible relationship** · partner

**What the company offers**

Help Scout answers customer questions using Docs, website, file, text, and past-reply sources.

**Observed workflow**

Website sources require a manual re-sync after changes; Scout does not pick up website changes on its own.

**Fit hypothesis**

Test a pre-refresh change-detection step: compare scheduled Markdown snapshots of public website sources and surface changed sentences before a user clicks Re-sync Website. This is distinct from Scout's immediate Docs sync and its manual website refresh.

**What could rule this out**

Scout already syncs Docs immediately and can ingest public pages and files, so the gap may be limited to website sources and may not justify a partnership.

**Question to resolve**

Would a change summary before manual website re-sync be useful enough to prototype with Scout's website-source workflow?

**Suggested team** · Scout product or integrations

**Next step**

Prototype snapshot comparison for one public website source and test whether it reduces unnecessary or missed re-syncs.

## Opening evidence · E19

> Scout doesn’t pick up website changes on its own.

Check the context in the source guide before using the draft. Automatic updates for Docs sites and manual refreshes for website sources are different features.

## Unsent draft

```text
Subject: Change summaries before website re-sync

Hi team,

Scout doesn't pick up website changes on its own, so a website source must be re-synced after edits.

Nstdata Crawl could compare scheduled Markdown snapshots of a public website source and show which sentences changed before someone clicks Re-sync Website.

Which website sources do customers most often re-sync unnecessarily or forget to refresh?
```

This example shows a hypothesis to test. It does not establish buyer intent or a business relationship. The workflow does not identify a recipient or send messages.
