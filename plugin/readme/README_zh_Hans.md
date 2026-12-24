# nstdata-crawl 网页抓取

在 Dify 的工作流里输入一个公开网址，获得可交给 AI 总结的 Markdown 正文。

## 导入工作流

[下载模板并查看分步教程](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/blob/main/examples/workflows/README.zh-CN.md)。在 Dify 工作室选择「创建 → 导入应用」，导入一个 `.yml` 或 `.ifpkg` 文件，再在工作区配置所需凭据。

- **网页转知识库助手** 从公开文档网址出发，最多读取 3 页。Markdown Exporter 会生成[带来源链接的 Markdown 文件](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/blob/main/examples/results/knowledge-sample.md)，核对后可手动上传到 Dify 知识库。无需配置大模型。
- **B2B 客户开发助手** 用 DeepSeek 对照你的产品介绍和企业官网的一到两页原文，分析合作机会和不适合联系的理由。证据充分时才起草英文邮件，不会自动发送。[查看调研报告和邮件样例](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/blob/main/examples/results/prospect-brief.md)

## 测试单页抓取

1. 安装插件后，在「集成 → 工具」里找到 nstdata-crawl，填写已有 Crawl 权限的 Nstdata API Key。密钥可在 [Nstdata 控制台](https://app.nstdata.io/) 管理。保存密钥只检查工具列表，不会创建抓取任务。
2. 打开工作流，在画布上点「＋ → 工具 → nstdata-crawl → 抓取网页」。
3. 在「网页网址」填入要抓取的地址，或选择上一步输入的网址变量。运行一次会提交一次抓取，使用密钥所属账户的额度。
4. 在「输出」节点选择抓取节点的 `text`，即可看到正文。如果要总结，把 `text` 传给大模型节点。

插件通过 HTTPS 访问内置地址 `mcp.nstdata.io`。每次最多返回 32,000 个字符。如果服务或插件截短了正文，`truncated` 会显示为真。超时后任务可能已被受理，再次运行可能再次扣费。

## 在画布上选择工具

| 工具 | 可以传给下游的结果 |
| --- | --- |
| 抓取网页 | `text` 是网页正文，`truncated` 表示内容是否被截短。 |
| 网页转知识库文档 | `files` 提供可下载的 Markdown 文件，`text` 提供文档正文，`chunks` 包含标题路径、稳定 ID、原文和来源链接。可用条件节点将 `status=ready` 的文档送去入库。 |
| 提取商品报价 | `quote` 包含选中规格、原始标价、可确认的币种、库存和报价依据。有多种价格或缺少报价时，按 `status=needs_review` 分流。 |
| 多页抓取网站 | 从起始页发现站内链接，返回一个任务 ID。最大页数默认 3，深度默认 1。 |
| 读取多页抓取结果 | 查询同一个任务 ID。完成后每批返回两页，传回游标可继续读取。 |

工具共用工作区凭据。提交新任务时可打开「JS 渲染」并填写 1000–30000 毫秒的等待时间，默认 5000 毫秒。渲染默认关闭。知识库索引和多个商品间的比较可以接在工具下游。

插件支持邮箱为 [developer@nstdata.io](mailto:developer@nstdata.io)。[插件数据处理说明](../PRIVACY.md) · [Nstdata 隐私政策](https://www.nstdata.io/privacy)。

### 0.4.0 的抓取选项

在「抓取网页」「网页转知识库文档」「提取商品报价」或「多页抓取网站」的设置中配置以下选项。选项只在新提交的任务中生效，查询已有任务不会重新抓取。旧工作流可沿用原配置。

| 选项 | 用法 |
| --- | --- |
| 代理国家 · Proxy Country | 填写两位国家代码，如 `US`、`DE` 或 `JP`。留空沿用服务默认路由。代理流量可能单独计费，网站也可能根据语言或 Cookie 选择地区。 |
| 移除网页元素 · Remove Selectors | 填写 CSS 选择器，如 `nav, footer, .ad`，在提取前移除匹配的内容。 |
| 等待指定元素出现 · Wait for Selector | 先开启 JS 渲染，再填写 CSS 选择器。可与渲染等待时间一起使用。关闭 JS 时忽略此设置。 |
| 使用 Cookie · Use Cookies | 默认关闭。只在你有权访问的站点使用专用凭据，避免把 Cookie 写进工作流。 |

**试一次动态网页。** 输入 `https://quotes.toscrape.com/js/`，代理国家填 `US`，开启 JS 渲染并设为 `3000` 毫秒，等待 `.quote`，移除 `.tags`。运行后检查正文中的作者和名言，标签栏应已移除。这个公开示例无需登录。

**可选的 Cookie 示例。** 在 Dify 的插件授权配置中添加一份专用凭据，填写 API Key，在 **Cookie JSON（可选）** 中保存下面的示例。选择这份凭据并在工具里打开 **使用 Cookie**。

```json
[{"domain":"quotes.toscrape.com","name":"locale","value":"en"}]
```

每项必须有 `domain`、`name`、`value`。只接受与提交网址主机名完全匹配的域名、HTTPS 和默认端口 443。默认 `path` 为 `/`，`httpOnly` 为 `true`，`secure` 必须为 `true`。多页任务会将设置用于站点抓取。启用后，Nstdata 会收到 Cookie 并用于向目标站点发送请求。只使用低权限、短期 Cookie，避免个人登录凭证。限制可使用凭据和查看结果的成员，网页可能回显私人数据。
