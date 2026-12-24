<p align="center">
  <img src="docs/images/nstdata-banner.png" alt="Nstdata — Power AI Agent with Internet Data" width="960">
</p>

<h1 align="center">Nstdata Crawl for Dify</h1>
<p align="center">在 Dify 工作流中抓取网页、生成带出处的知识库文档，或提取商品报价。</p>

<p align="center">
  <a href="https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl"><img alt="从 Dify 官方市场安装" src="https://img.shields.io/badge/%E4%BB%8E%20Dify%20%E5%AE%98%E6%96%B9%E5%B8%82%E5%9C%BA%E5%AE%89%E8%A3%85-375DFB?style=for-the-badge"></a>
  <a href="docs/install.zh-CN.md"><img alt="快速开始" src="https://img.shields.io/badge/%E5%BF%AB%E9%80%9F%E5%BC%80%E5%A7%8B-4F46E5?style=for-the-badge"></a>
  <a href="examples/workflows/README.zh-CN.md"><img alt="工作流模板" src="https://img.shields.io/badge/%E5%B7%A5%E4%BD%9C%E6%B5%81%E6%A8%A1%E6%9D%BF-374151?style=for-the-badge"></a>
</p>

[English](README.md) · **简体中文**

## 从 Dify 官方市场安装

所有工具共用工作区的 Crawl API Key，通过 Nstdata 云托管 Crawl MCP 抓取。

1. 搜索 **Nstdata Crawl**，选择发布者 **nstdata-dev** 的 **nstdata-crawl**，点击安装。[官方市场](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl)
2. 打开插件的 **API Key 授权配置**，保存有 Crawl 权限的 Nstdata Key。[获取 Key](https://app.nstdata.io/)
3. 用 **Scrape webpage** 抓取 `https://example.com/`，在 `text` 里查看返回的 Markdown。[图文安装教程及备用安装方式](docs/install.zh-CN.md)

## 工具怎么选

> **版本提示**　0.3.0 支持五个工具和 JS 渲染。下方四项新设置需要 **0.4.0** 或更高版本。如果市场尚未提供新版本，可从 [GitHub Releases](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases) 下载，或等待市场更新。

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

### 把多页结果交给下游

将 **多页抓取网站** 输出的 `crawl_id` 绑定到 **读取多页抓取结果 → 站点任务 ID**，首次将游标留空。默认最多 3 页（含入口），深度为 1。任务仍在进行时，稍后用同一个 ID 查询。返回 `completed` 后，逐条读取 `pages` 中的 `url` 和 `markdown`，检查各页的错误和截断标记。若有 `next_cursor`，将它传给同一结果工具的 `after_cursor` 读取下一批，每批最多两页。

单页工具每次提交一次可能计费的抓取。多页任务可能按多页计费。插件会读取正文引用，最多返回 32,000 个 Unicode 字符，并标记截断。提交后超时不会自动再次抓取。[隐私与数据说明](plugin/PRIVACY.md)。[Nstdata 隐私政策](https://www.nstdata.io/privacy) · [插件支持邮箱](mailto:developer@nstdata.io)。

## 两个可导入的 Dify 工作流

[分步教程与下载](examples/workflows/README.zh-CN.md) · [English guide](examples/workflows/README.md)

| 想解决的问题 | 导入文件 | 第一次运行 |
| --- | --- | --- |
| 如何让知识库的回答能追溯到原文？ | [网页转知识库助手](examples/workflows/website-to-knowledge-base.marketplace.en.yml) | 从一个文档网址读取最多 3 页，下载带出处的 Markdown，人工核对后导入 Dify 知识库。[文件节选](examples/results/knowledge-sample.md) |
| 这家企业值得联系吗？ | [B2B 客户开发助手](examples/workflows/b2b-prospect-research.marketplace.en.yml) | DeepSeek 根据官网原文分析合作机会和反对理由。证据不足时暂缓起草。[报告和英文邮件样例](examples/results/prospect-brief.md) |

两个模板都使用市场版 Nstdata Crawl。第一个另需 Markdown Exporter，第二个另需 DeepSeek 模型插件和模型密钥。下载对应的英文 `.yml` 或 `.ifpkg`，在 Dify 工作室导入任意一种格式。模板不会自动写入知识库或发送邮件。

## 开发与打包

[插件源码](plugin/) 包含工具定义、凭据校验、运行代码和单元测试。在仓库根目录使用 Python 3.12、已激活的虚拟环境和 Dify 插件 CLI 执行以下命令。

```sh
python -m pip install -r plugin/requirements.txt
(cd plugin && python -m unittest discover -s tests -v)
dify plugin package ./plugin
```

[MIT 许可证](LICENSE) · [云托管 Crawl MCP 文档](https://github.com/nstdata-ai/nstdata-mcp-server)
