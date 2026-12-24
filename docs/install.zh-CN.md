# 在 Dify 安装 Nstdata Crawl

简体中文 · [English](install.en.md)

先在 Dify 官方市场安装插件，再配置 Nstdata Crawl API Key，用一个网页验证抓取。准备好有插件安装权限的 Dify 工作区，以及已开通 Crawl 的 Nstdata 账号，就可以开始。

## 第一步　在官方市场搜索 Nstdata Crawl

打开 Dify 的 **Marketplace（插件市场）**，搜索 **Nstdata Crawl**。如果带空格的名称没有匹配结果，输入 `nstdata` 即可。点开 **nstdata-crawl**，核对发布者是 **nstdata-dev**。[打开官方插件页](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl)

![在 Dify 官方市场输入 nstdata](images/quickstart/market-search-field.png)

## 第二步　安装到自己的工作区

点击 **Install（安装）**，选择目标工作区并确认。已有旧版时，在该工作区的插件管理页将 **nstdata-crawl** 更新到 **0.3.0 或更高版本**。自托管用户请先核对 Dify 版本，市场标注的最低版本为 **1.20.0**。

在 **Integrations → Tools → Tool Plugin（集成 → 工具 → 工具插件）** 打开 **nstdata-crawl**，确认能看到五个工具。

- **单页处理**　抓取网页、网页转知识库文档、提取商品报价。B2B 客户开发助手使用「抓取网页」。
- **多页处理**　用「多页抓取网站」提交任务，再用「读取多页抓取结果」查询任务并读取各页正文。

![官方市场安装按钮](images/quickstart/market-install-action.png)

## 第三步　配置 Crawl API Key

在插件详情里点 **API Key Authorization Configuration（API Key 授权配置）**。给凭据取名，例如 `Nstdata Crawl – Team`，在 **Nstdata API Key** 中填写自己的 Key，选择允许使用的成员，点击 **Save（保存）**。Key 可从已开通 Crawl 的账号控制台获取，抓取用量计入该账号。[Nstdata 控制台](https://app.nstdata.io/)

![英文凭据表单，API Key 输入框为空](images/quickstart/credential.png)

## 第四步　抓一个网页，确认能拿到正文

1. 在 **Studio（工作室）** 新建 **Workflow（工作流）**，在 **User Input（用户输入，部分版本叫 Start）** 后添加工具节点。
2. 选择 **nstdata-crawl → Scrape webpage**。若提示选择凭据，选刚才保存的那一项。在 **Webpage URL** 中填写 `https://example.com/`。
3. 添加 **Output（输出）** 节点，新建输出变量 `markdown`，把值绑定到 **Scrape webpage → text**，运行工作流。
4. 打开输出查看 `markdown`。本次自托管实测返回的正文以 **“This domain is for use in documentation examples”** 开头。工具输出里的 `truncated` 表示正文是否被截断。看到实际正文，就验证了从凭据到抓取的完整链路。

![真实抓取 example.com 后返回的英文正文](images/quickstart/smoke-result.png)

**测试动态网页（0.3.0）。** 点击画布上刚用过的「抓取网页」，把网址改为 `https://quotes.toscrape.com/js/`。在该节点设置中打开 **JS 渲染**，将 **渲染等待（毫秒）** 设为 `5000`。再次运行，在映射的 `markdown` 输出中找一条引文和作者。这个开关只作用于当前节点。

抓取测试通过后，可以[下载并导入网页转知识库助手或 B2B 客户开发助手](../examples/workflows/README.zh-CN.md)。安装插件后还需单独导入应用，并按模板配置文件导出工具或 DeepSeek。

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

## 备用安装方式

| 适用情况 | 操作 |
| --- | --- |
| **GitHub 安装**：需要指定版本 | 在 **工具插件 → 安装 → GitHub** 粘贴 `https://github.com/nstdata-ai/dify-plugin-nstdata-crawl`，选择所需 Release 和同版本的 `.difypkg` 附件，然后确认安装。 |
| **本地包安装**：手头已有文件 | 从 Release 下载 `.difypkg` 附件，在 **安装 → Local Package File（本地集成包）** 中选中该文件，核对发布者和版本后确认。 |

选择工作区签名策略接受的发行包。通过以上任一入口安装后，都可以回到第三、四步配置 Key 并验证抓取。[GitHub 发行版本](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases)
