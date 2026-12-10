# 在 Dify 安装 Nstdata Crawl

简体中文 · [English](install.en.md)

先在 Dify 官方市场安装插件，再配置 Nstdata Crawl API Key，用一个网页验证抓取。准备好有插件安装权限的 Dify 工作区，以及已开通 Crawl 的 Nstdata 账号，就可以开始。

## 第一步　在官方市场搜索 Nstdata Crawl

打开 Dify 的 **Marketplace（插件市场）**，搜索 **Nstdata Crawl**。如果带空格的名称没有匹配结果，输入 `nstdata` 即可。点开 **nstdata-crawl**，核对发布者是 **nstdata-dev**。[打开官方插件页](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl)

![在 Dify 官方市场输入 nstdata](images/quickstart/market-search-field.png)

## 第二步　安装到自己的工作区

点击 **Install（安装）**，按提示选择目标工作区并确认。回到 Dify，进入 **Integrations → Tools → Tool Plugin（集成 → 工具 → 工具插件）**，打开 **nstdata-crawl**。详情页会列出 **Scrape webpage**（抓取网页）、**Webpage to knowledge document**（网页转知识库文档）和 **Extract product quote**（提取商品报价）。


**核对版本。** 上述三个工具可用于 `0.2.2`。安装 `0.3.0` 后还会看到「多页抓取网站」和「读取多页抓取结果」。如果市场提供的仍是旧版，需要立即使用新版时，可按文末的 GitHub 或本地包步骤安装。

| v0.2.2 插件包图标 | 官方市场的安装按钮 |
| --- | --- |
| <img src="images/quickstart/release-icon.png" width="100" alt="Nstdata Crawl v0.2.2"> | <img src="images/quickstart/market-install-action.png" width="230" alt="Install"> |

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

到这里就可以在自己的工作流里使用抓取工具。需要体验欧洲招采示例时，再看[单独的工作流导入教程](european-tenders.zh-CN.md)。

## 备用安装方式

| 适用情况 | 操作 |
| --- | --- |
| **GitHub 安装**：需要指定版本 | 在 **工具插件 → 安装 → GitHub** 粘贴 `https://github.com/nstdata-ai/dify-plugin-nstdata-crawl`，选择所需 Release 和同版本的 `.difypkg` 附件，然后确认安装。 |
| **本地包安装**：手头已有文件 | 从 Release 下载 `.difypkg` 附件，在 **安装 → Local Package File（本地集成包）** 中选中该文件，核对发布者和版本后确认。 |

选择工作区签名策略接受的发行包。通过以上任一入口安装后，都可以回到第三、四步配置 Key 并验证抓取。[GitHub 发行版本](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases)
