<p align="center">
  <img src="docs/images/nstdata-banner.png" alt="Nstdata — Power AI Agent with Internet Data" width="960">
</p>

<h1 align="center">Nstdata Crawl for Dify</h1>
<p align="center">在 Dify 工作流中抓取网页、生成带出处的知识库文档，或提取商品报价。</p>

<p align="center">
  <a href="https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl"><img alt="从 Dify 官方市场安装" src="https://img.shields.io/badge/%E4%BB%8E%20Dify%20%E5%AE%98%E6%96%B9%E5%B8%82%E5%9C%BA%E5%AE%89%E8%A3%85-375DFB?style=for-the-badge"></a>
  <a href="docs/install.zh-CN.md"><img alt="快速开始" src="https://img.shields.io/badge/%E5%BF%AB%E9%80%9F%E5%BC%80%E5%A7%8B-4F46E5?style=for-the-badge"></a>
  <a href="docs/european-tenders.zh-CN.md"><img alt="招采工作流" src="https://img.shields.io/badge/%E6%8B%9B%E9%87%87%E5%B7%A5%E4%BD%9C%E6%B5%81-374151?style=for-the-badge"></a>
</p>

[English](README.md) · **简体中文**

## 从 Dify 官方市场安装

所有工具共用工作区的 Crawl API Key，通过 Nstdata 云托管 Crawl MCP 抓取。

1. 搜索 **Nstdata Crawl**，选择发布者 **nstdata-dev** 的 **nstdata-crawl**，点击安装。[官方市场](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl)
2. 打开插件的 **API Key 授权配置**，保存有 Crawl 权限的 Nstdata Key。[获取 Key](https://app.nstdata.io/)
3. 用 **Scrape webpage** 抓取 `https://example.com/`，在 `text` 里查看返回的 Markdown。[图文安装教程及备用安装方式](docs/install.zh-CN.md)

## 工具怎么选

> **0.3.0 已在 [Dify 官方市场](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl) 上线。** 如果工作区仍只显示三个工具，请先更新插件。新版支持 JS 渲染和多页抓取，共提供五个工具。

| 工具 | 返回内容 | 怎么接到下一步 |
| --- | --- | --- |
| 抓取网页 | Markdown 正文，以及表示返回文本是否被截断的 `truncated` | 把正文交给摘要或原文证据提取节点。 |
| 网页转知识库文档 | 可下载的 Markdown，以及带标题、稳定 ID 和来源链接的分块 | 仅将 `status=ready` 的分块入库。网页不完整时分块列表为空。 |
| 提取商品报价 | 所选规格、页面标价、库存状态和原文证据 | 对齐规格后跨店比价。将 `needs_review` 的结果转人工核对。 |
| 多页抓取网站 | 站点任务 ID | 从起始网址发现站内链接。最大页数默认 3（含起始页），深度默认 1。 |
| 读取多页抓取结果 | 状态、每页 Markdown 和游标 | 轮询同一任务 ID。完成后每批读取两页，使用返回的 `next_cursor` 作为 `after_cursor` 继续。 |

### 在画布里开启 JS 渲染（0.3.0）

1. 在 Dify Studio 打开工作流，点击需要读取动态内容的工具节点。**抓取网页、网页转知识库文档、提取商品报价、多页抓取网站**都提供此设置。
2. 在该节点的设置里打开 **JS 渲染**，将 **渲染等待（毫秒）** 设为 `5000`。开关默认关闭，等待可设为 1000～30000 毫秒。每个节点独立设置。
3. 单页抓取后查看节点的 `text`，核对预期标题、报价或公告编号。即使 `truncated=false`，返回的文本也可能只是验证页。遇到验证提示或空正文时，保留原文链接供复核。

### 把多页结果交给下游

将 **多页抓取网站** 输出的 `crawl_id` 绑定到 **读取多页抓取结果 → 站点任务 ID**，首次将游标留空。默认最多 3 页（含入口），深度为 1。任务仍在进行时，稍后用同一个 ID 查询。返回 `completed` 后，逐条读取 `pages` 中的 `url` 和 `markdown`，检查各页的错误和截断标记。若有 `next_cursor`，将它传给同一结果工具的 `after_cursor` 读取下一批，每批最多两页。

单页工具每次提交一次可能计费的抓取。多页任务可能按多页计费。插件会读取正文引用，最多返回 32,000 个 Unicode 字符，并标记截断。提交后超时不会自动再次抓取。[隐私与数据说明](plugin/PRIVACY.md)。[Nstdata 隐私政策](https://www.nstdata.io/privacy) · [插件支持邮箱](mailto:developer@nstdata.io)。

## 导入欧洲招采工作流

**[图文教程 · 下载模板、导入 Dify、验证结果、发布网页](docs/european-tenders.zh-CN.md)**

欧盟招标公告平台 TED 提供公告记录，Nstdata Crawl 核验原文。下面两个示例都是独立的对话流（Chatflow），无需另外配置大模型。

| 你想知道什么 | 下载英文 Dify 模板 | 第一次运行会看到什么 |
| --- | --- | --- |
| 最近有哪些采购方值得跟进？ | [Scout 即时查询](examples/workflows/european-tender-scout.marketplace.en.yml) | 输入 `MRI equipment`。TED 检索近期公告，Crawl 读最多两家买方的公告正文。卡片给出买方、截止时间、原文链接，并说明正文是否得到核验。 |
| 上次看过的品类，今天有哪些变化？ | [Watch 品类订阅](examples/workflows/european-tender-watch.marketplace.en.yml) | 输入 `Follow MRI equipment` 建立基线，之后在同一对话输入 `Check for updates`。有变更时可对照前后两份公告。 |

表中模板适用于官方市场版 0.3.0。点击文件页的 **Download raw file**，然后在 **工作室 → 导入应用 → 从文件** 选择下载的 `.yml`。选好工作区凭据后，在 **预览** 输入表中指令。Watch 需要手动检查，定时推送需另配任务。使用 GitHub 发行包的用户请从上方教程选择对应模板。

<details>
<summary>查看 Watch 运行截图：投标截止日变更前后</summary>

历史示例中，一家捷克医院把投标截止日期从 **2026 年 12 月 31 日**延到 **2027 年 1 月 6 日**。导入指南提供两条回放指令，可查看这次变更和原文链接。

<img src="docs/images/quickstart/watch-result.png" alt="Dify Watch 运行结果：一条新增公告、一条延期公告及 TED 原文链接" width="700">

</details>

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
