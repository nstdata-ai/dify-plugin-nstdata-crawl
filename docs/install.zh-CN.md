# 在 Dify 安装 Nstdata Crawl 0.2.2，导入欧洲招采助手

简体中文 · [English](install.en.md)

适用环境为 **Dify Community Edition 1.20.0**。以下操作适用于独立自托管工作区，配图来自 Dify 的实际界面。准备一个有安装权限的工作区账号、[0.2.2 插件包](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases/download/v0.2.2/nstdata-crawl-0.2.2.difypkg) （从文件安装时使用）和一个开通 Crawl 的 Nstdata API Key。[观看英文配音部署录屏](nstdata-dify-install.mp4)

### 第一步　在 Dify 通过 GitHub 安装

打开 **集成 → 工具 → 工具插件 → 安装 → GitHub**，粘贴仓库地址 `https://github.com/nstdata-ai/dify-plugin-nstdata-crawl`。点下一步，选择版本 **v0.2.2** 和文件 **nstdata-crawl-0.2.2.difypkg**，核对名称与作者，点击 **安装**。看到工具插件卡片后继续第二步。

如果下拉列表只有旧版本，可以先核对 [GitHub 最新发行版](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases/latest)。Dify 的版本列表可能暂时使用缓存。稍后重试，或下载 v0.2.2 的附件，按下方步骤从文件安装。

GitHub 安装截图摄于 v0.2.1。选择此次发布的 v0.2.2 即可。

![在 Dify 的 GitHub 窗口选中 v0.2.1 和对应的插件包](images/github/01-github-release.zh-CN.png)

![从 GitHub 安装后，工作区列出三个工具](images/github/03-installed-tools.zh-CN.png)

#### 也可以从本地文件安装

以下本地文件安装截图和录屏摄于 v0.2.0。按相同步骤选择 v0.2.2 的插件包即可。

在左侧进入 **集成 → 工具 → 工具插件**。点击页面上方 **安装**，选择 **本地集成包**，在文件选择器中打开下载的 `nstdata-crawl-0.2.2.difypkg`。

![Dify 中文界面的「安装」和「本地集成包」入口](images/zh-CN/01-install-menu.png)

安装确认框里查看名称 `nstdata-crawl`、作者 `nstdata-dev` 和版本 `0.2.2`，点击 **安装**。首次安装会下载 Python 依赖，保持页面打开。安装完成后回到 **工具插件**，点开插件卡片。

![中文界面中的安装成功提示及 0.2.0 版本号](images/zh-CN/02-package.png)

本次安装包是上架前的开发包。若出现签名验证提示，请使用公司允许测试开发包的独立自托管工作区，或请管理员协助。本次使用的测试实例仅在本机开放；日常工作区保留原签名策略。Dify Cloud 的安装情况尚未实测。

**管理员如何准备相同的本机测试环境。** 本次使用单独的 Docker Compose 项目、空数据库和仅绑定回环地址的 Web 端口。在这个测试项目的 `docker/.env` 中将 `FORCE_VERIFYING_SIGNATURE` 设为 `false`，并在对应的 Compose 目录执行 `docker compose up -d --no-deps --force-recreate plugin_daemon`，即可按上面的界面安装未签名候选包。常规生产实例保留签名验证。测试结束可停止该独立项目。已有公司签名策略的工作区请按管理员提供的受信安装方式部署。

### 第二步　为工作区设置凭据

插件详情应列出三个工具。点 **API Key 授权配置**，为凭据取一个容易辨认的名称，在 **Nstdata API Key** 中填入自己的 Key，按工作区需要选择可使用的成员，再点 **保存**。Key 可在 [Nstdata 控制台](https://app.nstdata.io/) 取得。保存时仅验证能否列出 Crawl 工具，执行抓取才会使用该账户的额度。

![插件详情里列出的三种工具](images/zh-CN/03-tools.png)

![Dify 的凭据设置位置，图中 Key 输入框为空](images/zh-CN/04-credential.png)

### 第三步　先用一个网址确认成功

在 **工作室** 创建「工作流」，在「开始」节点之后添加工具 **nstdata-crawl → 抓取网页**，在「网页网址」中填写 `https://example.com/`，运行该节点。打开输出，检查 `text` 内有 **Example Domain** 和正文，并查看 `truncated`。需要让终端用户看见正文时，再将 `text` 连接到「输出」节点。

| 接下来的任务 | 选择的工具 | 下游读取 |
| --- | --- | --- |
| 阅读一份公开采购公告 | 抓取网页 | Markdown 正文 `text`，完整性标记 `truncated` |
| 把产品文档整理成可入库的资料 | 网页转知识库文档 | `status=ready` 时取 `files` 或带原文链接的 `chunks`，再接自己的入库步骤 |
| 读取某个规格的报价 | 提取商品报价 | 读取 `quote` 的标价、规格、库存和证据；遇到 `needs_review` 时转人工复核 |

### 第四步　导入欧洲招标示例

在 **工作室 → 导入应用 → 从文件** 选择 [欧洲 TED 工作流](../examples/workflows/european-tender-scout.zh-CN.yml)，点击 **创建**。已有应用的工作区也可以从 **创建** 菜单找到导入入口。打开画布，检查两处「Crawl · 读取采购单位公告」都绑定到刚安装的插件；若提示选择凭据，选择本工作区已有的 Nstdata 凭据。在预览对话发送 `医疗 核磁共振`，结果会给出采购人、需求、截止时点和原公告链接。[工作流图解与结果示例](european-tenders.zh-CN.md)

![选择欧洲模板后，核对 DSL 文件再创建应用](images/zh-CN/08-import.png)

### 常见卡点

- **能装插件，运行时提示凭据无效**：核对所选凭据是否具有 Crawl 权限，检查工作区能否通过 HTTPS 访问 `mcp.nstdata.io`。
- **上传成功但安装还在进行**：自托管的 plugin daemon 需要能下载 Python 依赖。在插件任务中查看结果。
- **插件能抓普通网页，招采助手却没有返回买家**：先看 TED 搜索节点的 HTTP 状态。上游服务暂时不可用与零匹配是两种结果，可从运行记录区分。
