# Dify 的 Nstdata Crawl 工具插件

[English](README.md) · 简体中文

把公开网页接进 Dify 工作流。给插件一个网址，就能获得 Markdown 正文、带原文出处的知识库文档，或某个商品规格的报价。单页与多页工具共用工作区凭据，通过 Nstdata 云托管 Crawl MCP 抓取网页。

## 从 Dify 官方市场安装

1. 搜索 **Nstdata Crawl**，选择发布者 **nstdata-dev** 的 **nstdata-crawl**，点击安装。[官方市场](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl)
2. 打开插件的 **API Key 授权配置**，保存有 Crawl 权限的 Nstdata Key。[获取 Key](https://app.nstdata.io/)
3. 用 **Scrape webpage** 抓取 `https://example.com/`，在 `text` 里查看返回的 Markdown。[图文安装教程及备用安装方式](docs/install.zh-CN.md)

## 工具怎么选

| 工具 | 返回内容 | 怎么接到下一步 |
| --- | --- | --- |
| 抓取网页 | Markdown 正文和完整性标记 `truncated` | 把正文交给摘要或原文证据提取节点。 |
| 网页转知识库文档 | 可下载的 Markdown，以及带标题、稳定 ID 和来源链接的分块 | 仅将 `status=ready` 的分块入库。网页不完整时分块列表为空。 |
| 提取商品报价 | 所选规格、页面标价、库存状态和原文证据 | 对齐规格后跨店比价。将 `needs_review` 的结果转人工核对。 |
| 多页抓取网站 | 站点任务 ID | 从起始网址发现站内链接。最大页数默认 3（含起始页），深度默认 1。 |
| 读取多页抓取结果 | 状态、每页 Markdown 和游标 | 轮询同一任务 ID。完成后每批读取两页，使用返回的 `next_cursor` 作为 `after_cursor` 继续。 |

**动态网页（v0.3.0）**：如果所需内容在网页加载后才出现，在提交任务的工具中打开「JS 渲染」。等待时间可设为 1000–30000 毫秒，默认 5000 毫秒。渲染默认关闭。将正文交给下游前，请核对是否包含所需内容。

单页工具每次提交一次可能计费的抓取。多页任务可能按多页计费。插件会读取正文引用，最多返回 32,000 个 Unicode 字符，并标记截断。提交后超时不会自动再次抓取。[隐私与数据说明](plugin/PRIVACY.md)。[Nstdata 隐私政策](https://www.nstdata.io/privacy) · [插件支持邮箱](mailto:developer@nstdata.io)。

## 导入欧洲招采工作流

[查一次公告（Scout）](examples/workflows/european-tender-scout.en.yml)，查看当前机会并打开原文。[持续跟踪变化（Watch）](examples/workflows/european-tender-watch.en.yml)，首次建立基线，后续检查只列出所关注品类的新增公告和变更。下载所需的英文 YAML，在工作室导入后选择自己的工作区凭据。[英文模板和导入步骤](docs/european-tenders.zh-CN.md)

![Scout 工作流英文图解](docs/images/en/05-europe-flow.png)

[医疗设备示例](examples/results/mri-equipment.zh-CN.md) · [建筑消防示例](examples/results/fire-alarm-installation.zh-CN.md)

## 开发与打包

[插件源码](plugin/) 包含工具定义、凭据校验、运行代码和单元测试。在仓库根目录使用 Python 3.12、已激活的虚拟环境和 Dify 插件 CLI 执行以下命令。

```sh
python -m pip install -r plugin/requirements.txt
(cd plugin && python -m unittest discover -s tests -v)
dify plugin package ./plugin
```

[MIT 许可证](LICENSE) · [云托管 Crawl MCP 文档](https://github.com/nstdata-ai/nstdata-mcp-server)
