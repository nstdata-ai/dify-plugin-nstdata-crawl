# nstdata-crawl 网页抓取

在 Dify 的工作流里输入一个公开网址，获得可交给 AI 总结的 Markdown 正文。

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

三个工具共用工作区凭据，每次调用各抓取一个网址。知识库索引和多个商品间的比较可以接在工具下游。

插件支持邮箱为 [developer@nstdata.io](mailto:developer@nstdata.io)。[插件数据处理说明](../PRIVACY.md) · [Nstdata 隐私政策](https://www.nstdata.io/privacy)。
