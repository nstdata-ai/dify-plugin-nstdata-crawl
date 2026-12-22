# Scraping, crawling, and results

Source: https://docs.nstdata.io/docs/crawl/workflow

Learn how to scrape a page, crawl a site, check task status, and retrieve results.

---

## Scraping, crawling, and results / Crawl a website

Source: https://docs.nstdata.io/docs/crawl/workflow

A site crawl starts from one URL and automatically discovers and retrieves pages on the same site. Control the scope with a maximum depth, a page limit, and URL inclusion and exclusion rules.

Endpoint:

```
POST /api/v1/crawl
```

Request:

```
{
    "url": "https://example.com",
    "formats": ["markdown", "html"],
    "maxDepth": 3,
    "maxPages": 50,
    "includeUrls": ["*example.com/docs/*"],
    "excludeUrls": ["*example.com/admin/*"],
    "ignoreQuery": true,
    "onlyMainContent": true,
    "timeout": 60000
  }
```

Response:

```
{
    "code": 200,
    "err": false,
    "msg": "success",
    "data": {
      "id": "01KKKCD3KXW3TB5R8BBWDA3VYP",
      "status": "processing"
    }
  }
```

---

## Scraping, crawling, and results / Output formats / 3.5 Screenshot

Source: https://docs.nstdata.io/docs/crawl/workflow

Screenshot output captures the rendered page. It is suitable for visual archiving, page-state validation, and competitor monitoring. For dynamic pages, Crawl can complete JavaScript rendering and browser actions before taking the screenshot.

Suitable for:

- Page archiving

- Visual validation

- Competitor monitoring

- Compliance retention

- Page redesign monitoring

- Preserving visual evidence of advertisements, prices, rankings, and other page elements

- Investigating failed or unexpected scrape results

Characteristics:

- Preserves the visual state of a page

- Useful when text alone is not sufficient

- Use jsRender to wait for the page to render.

- Can capture the entire page or a selected element after browser actions

- The result usually contains a screenshotRef. Use it to retrieve the image from the storage endpoint.

---

## 抓取与结果 / 输出格式 / 3.5 Screenshot

Source: https://docs.nstdata.io/zh-CN/docs/crawl/workflow

Screenshot 输出用于生成页面截图，适合视觉留存、页面状态验证和竞品页面监控等场景。对于动态页面，可以先完成 JavaScript 渲染和交互动作，再进行截图。

适合：

- 页面归档

- 视觉校验

- 竞品监控

- 合规留存

- 页面改版监控

- 广告位、价格、排名等视觉证据保存

- 抓取失败或异常页面排查

特点：

- 可保存页面视觉状态

- 适合无法仅通过文本判断的页面

- 可配合 jsRender 等待页面渲染完成

- 可通过浏览器动作截取整页或指定元素区域

- 通常以 screenshotRef 返回，需要通过存储接口读取图片内容

---

## `jsRender` · 3.5 Screenshot

Source: https://docs.nstdata.io/docs/crawl/workflow

> Use jsRender to wait for the page to render.

---

## `screenshotRef` · 3.5 Screenshot

Source: https://docs.nstdata.io/docs/crawl/workflow

> The result usually contains a screenshotRef. Use it to retrieve the image from the storage endpoint.

---

## `maxPages` · Crawl a website

Source: https://docs.nstdata.io/docs/crawl/workflow

Example excerpt

```
"maxPages": 50,
```
