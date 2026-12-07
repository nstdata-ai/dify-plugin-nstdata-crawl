# Dify 的 Nstdata Crawl 工具插件

[English](README.md) · 简体中文

把公开网页接进 Dify 工作流。给插件一个网址，就能获得 Markdown 正文、带原文出处的知识库文档，或某个商品规格的报价。三个工具共用工作区凭据，通过 Nstdata 云托管 Crawl MCP 抓取网页。

在 Dify 市场中搜索 **Nstdata Crawl** 即可安装当前获批版本。[打开官方市场](https://marketplace.dify.ai/plugin/nstdata-dev/nstdata-crawl)

## 从 GitHub 安装 v0.2.2

1. 在 Dify 打开 **集成 → 工具 → 工具插件 → 安装 → GitHub**，粘贴仓库地址 `https://github.com/nstdata-ai/dify-plugin-nstdata-crawl`。
2. 选择 **v0.2.2**，再选择 **nstdata-crawl-0.2.2.difypkg**，确认安装。也可以下载同一文件，在 Dify 选择「本地集成包」。这个发行包未签名，请使用允许安装它的自托管工作区。[下载插件包](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases/download/v0.2.2/nstdata-crawl-0.2.2.difypkg)。
3. 打开 **nstdata-crawl → API Key 授权配置**，填入有 Crawl 权限的 Key 并保存。插件运行环境需要能通过 HTTPS 访问 `mcp.nstdata.io`。[获取 Key](https://app.nstdata.io/)。
4. 在工作室新建 **用户输入 → 抓取网页 → 输出**，将网址设为 `https://example.com/`，把工具的 `text` 连到输出。运行后，Markdown 中应能看到 **Example Domain**。[图文安装教程](docs/install.zh-CN.md)。

## 三个工具怎么选

| 工具 | 返回内容 | 怎么接到下一步 |
| --- | --- | --- |
| 抓取网页 | Markdown 正文和完整性标记 `truncated` | 把正文交给摘要或原文证据提取节点。 |
| 网页转知识库文档 | 可下载的 Markdown，以及带标题、稳定 ID 和来源链接的分块 | 仅将 `status=ready` 的分块入库。网页不完整时分块列表为空。 |
| 提取商品报价 | 所选规格、页面标价、库存状态和原文证据 | 对齐规格后跨店比价。将 `needs_review` 的结果转人工核对。 |

每次工具调用处理一个网址，提交一次可能计费的抓取。插件会读取正文引用，最多返回 32,000 个 Unicode 字符，并标记截断。提交后超时不会自动再次抓取。[隐私与数据说明](plugin/PRIVACY.md)。[Nstdata 隐私政策](https://www.nstdata.io/privacy) · [插件支持邮箱](mailto:developer@nstdata.io)。

## 用欧洲招采助手找潜在买家

输入「医疗 核磁共振」或「建筑 消防报警安装」，工作流会搜索欧盟 TED 采购索引，选出最多两家不同的采购单位，再调用 Crawl 核实公告。每张买家卡片都有原文链接，列出可查的截止时间和采购条款。正文取不到时，卡片会标明哪些信息来自索引。

![欧洲公开招采示例，从产品词到带原文的买家简报](docs/images/05-europe-flow.png)

下载 YAML，在 **工作室 → 导入应用 → 从文件** 选择模板，导入后选择你自己的工作区凭据。模板不含任何 Key。

[下载中文工作流](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/v0.2.2/examples/workflows/european-tender-scout.zh-CN.yml) · [工作流图解](docs/european-tenders.zh-CN.md) · [医疗设备示例](examples/results/mri-equipment.zh-CN.md) · [建筑消防示例](examples/results/fire-alarm-installation.zh-CN.md) · [安装录屏，演示本地文件方式](docs/nstdata-dify-install.mp4)

## 开发与打包

[插件源码](plugin/) 包含工具定义、凭据校验、运行代码和单元测试。在仓库根目录使用 Python 3.12、已激活的虚拟环境和 Dify 插件 CLI 执行以下命令。

```sh
python -m pip install -r plugin/requirements.txt
(cd plugin && python -m unittest discover -s tests -v)
dify plugin package ./plugin
```

[MIT 许可证](LICENSE) · [云托管 Crawl MCP 文档](https://github.com/nstdata-ai/nstdata-mcp-server)
