# Dify 实战工作流

| 选择模板 | 提供什么 | 得到什么 |
| --- | --- | --- |
| [网页转知识库助手](website-to-knowledge-base.marketplace.en.yml) | 公开文档入口 | 可下载的 Markdown，按小节保留原文链接 |
| [B2B 客户开发助手](b2b-prospect-research.marketplace.en.yml) | 英文官网页面、卖方产品和调研目标 | 附官网摘录的调研报告，符合条件时附英文邮件草稿 |

[English](README.md) · [实测报告节选和英文邮件](../results/prospect-brief.md)

先在 Dify 插件市场安装 [Nstdata Crawl](https://marketplace.dify.ai/plugin/nstdata-dev/nstdata-crawl)，核对作者 `nstdata-dev`，在工作区的工具凭据中填入自己的 API Key。不要把密钥或客户隐私放进表单。网页转知识库无需大模型。B2B 助手另需官方 DeepSeek 模型插件。实测环境为 Dify 社区版 1.21.0 和市场版 Nstdata Crawl 0.3.0。

## 下载和导入

两个工作流的界面都是英文。每行选一个文件，点击链接后若浏览器显示文本，请保存原文件并保留扩展名。需要配置凭据时参考[插件安装教程](../../docs/install.zh-CN.md)。

| 工作流 | Dify DSL | Dify app |
| --- | --- | --- |
| 网页转知识库 | [YML](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/main/examples/workflows/website-to-knowledge-base.marketplace.en.yml) | [IFPKG](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/main/examples/workflows/Website-to-Knowledge-Base.ifpkg) |
| B2B 客户开发 | [YML](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/main/examples/workflows/b2b-prospect-research.marketplace.en.yml) | [IFPKG](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/main/examples/workflows/B2B-Prospect-Research.ifpkg) |

## 1 · 网页转知识库助手

```mermaid
flowchart LR
    A[文档网址] --> B[多页抓取或续查]
    B --> C[核对来源和正文]
    C --> D[下载 Markdown]
    D -. 手动上传 .-> E[Dify 知识库]
```

**只想看看知识库效果？** 直接下载[官网文档实测 Markdown 节选](https://raw.githubusercontent.com/nstdata-ai/dify-plugin-nstdata-crawl/main/examples/results/knowledge-sample.md)，从第 4 步开始，无需再次抓取。

1. **安装文件导出工具。** 在市场另装 [Markdown Exporter](https://marketplace.dify.ai/plugin/bowenliang123/md_exporter)，作者为 `bowenliang123`。本次用 4.0.0 的 Markdown ⮕ MD 工具生成下载文件。B2B 客户开发助手无需这个插件。
2. **导入工作流。** 在工作室点击「创建 → 导入应用」，选择[英文 YML](website-to-knowledge-base.marketplace.en.yml)。支持应用包的版本也可以选 [IFPKG](Website-to-Knowledge-Base.ifpkg)，两个格式选一种即可。确认依赖正常、Crawl 工具已授权。
3. **运行并下载。** 点击「测试运行」，保留默认的 [Crawl 操作指南](https://docs.nstdata.io/docs/crawl/workflow)，首次留空 `Resume ID`。`Render JavaScript` 默认关闭，只在正文需要脚本加载时再开启。阅读 `report` 核对收录和跳过的页面，从 `files` 下载 .md 文件。
4. **导入知识库。** 打开「知识库」，新建私有测试库或选择已有的测试库，选择上传文件，直接上传 .md。文档选择通用文本，索引选经济模式做关键词检索。工作流在下载文件这一步结束，不会自动写入你的知识库。
5. **预览分段。** 自动分段可以直接使用。为了让每段都带原文链接，建议自定义分段，分隔符填 `\n\n---\n\n`，即上下各空一行的三个短横线。最大分段长度填 1200，重叠填 0，关闭网址移除和连续空白清理。先预览，再保存并处理。其他网站的超长小节仍可能被拆开。
6. **测试召回。** 等待索引完成，在「召回测试」里分别输入 `jsRender`、`screenshotRef`、`maxPages` 和「截图」。点开结果，查看 `Source` 后面的链接。这次完整实测得到 35 个正文小节和 38 条字段索引。下载样本只保留其中 7 段，方便试用。字段索引保留原文句子或代码示例，示例值不能直接当作默认值。

### 如何看结果

新任务从一个入口出发，最多抓 3 页，包含入口页，链接深度为 1，可能按页消耗额度。站内链接由网站决定，可能包含其他语言。只收录同一 HTTPS 主机下符合条件的页面，按标题分节并对重复正文去重。已截断、读取失败、带查询参数或有明显验证提示的页面会被跳过。仍需检查原文是否符合预期。

| 状态 | 下一步 |
| --- | --- |
| `ready` | 核对本批次的来源后下载。这个状态不表示全站已抓完。 |
| `partial` | 先核对跳过的页面和原因，再决定是否导入其余内容。 |
| `pending` | 保留原网址，将输出的 `crawl_id` 填入 `Resume ID` 后再次运行，只查询已有任务。 |
| `unavailable` | 在 [Crawl 控制台](https://app.nstdata.io/) 查任务 ID。任务还在运行或已完成时可用原 ID 续查。若任务已经失败，先查看错误再决定是否重新提交。用原 ID 续查无法重启失败任务。 |
| `submission_unknown` | 先查 Crawl 控制台的任务历史，防止重复计费。 |
| 其他状态 | 按 `report` 检查网址和任务是否一致，页面过大时换用范围更小的文档入口。 |

只填写有权处理的公开文档。不要输入私有地址、登录链接、密钥或客户资料。工作区可能保留运行和抓取记录。

查询任务异常时，工具最多重试一次。已完成的页面如遇正文读取异常，工作流会用相同任务和游标补读该批一次。若仍读不到入口页的结果，返回 `unavailable`，不导出文件。不会自动重提抓取。短小但有实质步骤的教程可以保留，空页、已识别的验证提示和不完整页面会跳过。导入前仍需检查是否有网站特有的访问提示。

## 2 · B2B 客户开发助手

```mermaid
flowchart LR
    A[企业网页] --> B[检查正文]
    B -->|有效| C[DeepSeek 分析]
    C -->|引用通过且值得联系| D[起草和核对邮件]
    B -->|抓取异常| E[暂停并说明原因]
    C -->|依据不足| E
```

**这家公司适合买我们的产品，还是值得一起开发一个功能？** 输入企业官网上的一页产品说明或帮助文档，查看客户业务、已有功能、可能的合作切入点、反对理由和下一步。英文开发信只在有具体理由时生成，始终由人决定是否联系。

### 第一次运行

1. 在 Dify 工作室点击「创建 → 导入应用」，选择 [IFPKG](B2B-Prospect-Research.ifpkg) 或 [YML](b2b-prospect-research.marketplace.en.yml)，任选一种。
2. 在插件市场安装 [Nstdata Crawl](https://marketplace.dify.ai/plugin/nstdata-dev/nstdata-crawl) 和 [DeepSeek 模型插件](https://marketplace.dify.ai/plugin/langgenius/deepseek)，核对发布方分别是 `nstdata-dev`、`langgenius`。测试版本分别为 0.3.0 和 0.0.29。
3. 在工作区的工具凭据中配置 Nstdata API Key，确认两个抓取节点均使用已有授权。
4. 在工作区「设置 → 模型供应商 → DeepSeek」配置自己的 DeepSeek API Key。确认两个大模型节点都能选择 `deepseek-flash`。缺少模型可能会在执行前报错。
5. 进入「测试运行」，保留默认的 [Help Scout 来源管理页](https://docs.helpscout.com/article/1799-manage-scout-sources)和卖方介绍，其他选项先不动。核对报告有没有分清站内 Docs 和外部网页两种来源的更新方式。
6. 将 `Research goal` 改成 `Sell to the company` 再试一次。卖给平台本身时，需要看得到它自己使用产品的证据。切换成 `Propose an integration` 时，检查双方的功能如何互补。默认 `Assess both` 会同时考虑两种可能。
7. 替换网址和卖方说明，确认卖方能兑现自己写下的能力。需要补充证据时，打开第二页开关，填写同站产品页或帮助页。留空时尝试跟随一条站内关联链接，找不到则只读首页。

### 怎么读结果

| 状态 | 建议 |
| --- | --- |
| `draft_ready` | 检查 `report` 里的原文和反对理由。按 `opening_evidence` 核对 `email_draft` 的第一句话，再自行核实收件对象。 |
| `verify` | 依据有限，先核实报告中的问题。 |
| `skip` | 相关性弱或已有功能覆盖，暂停联系。 |
| `invalid_input` | 改正输入。网址需为公开 HTTPS 地址，不含端口、查询参数或登录信息。 |
| `source_review` | 有页面抓取异常、被截断、出现常见验证提示或有效文本太少。检查来源，必要时改用更具体的页面。 |
| `analysis_review` / `draft_review` | 分析或邮件未通过检查，或写作模型建议暂缓。查看 `report`，检查模型授权与原文。 |

`Render JavaScript` 和第二页默认关闭。仅在网页依赖脚本时开启渲染，不能保证解决验证页。开启第二页后，如实际请求的第二页异常，整次停止起草。若只想看第一页，先核查第二页为何异常，再自行决定是否单页重跑。出现 `Crawl tool error` 时，Dify 可能显示部分成功。先核查失败节点和 Crawl 任务记录，避免重复计费。`empty response` 才表示工具返回了空文本。

每次最多请求两页、调用两次 DeepSeek，可能产生抓取与模型费用。抓取网址交给 Nstdata，筛选后的公开英文摘录、企业名或域名、调研目标和卖方介绍会用于模型分析。工作区可能留存输入与输出。只处理有权使用的公开内容，勿填凭据或个人资料。

编号来自本次抓取，摘录会清理 Markdown 标记及多余空白。长页会节选，来源链接是请求地址。程序校验引用编号、格式与对应原文，无法证明每个模型判断都正确。合作提议里的定时比对是示例设想，本模板不做定时监控，不连接邮箱或 CRM。不同运行的判断和措辞可能变化。

检查 Dify 显示的运行状态和工作流输出中的 `status`。例如，模型可能认为双方不匹配，此时 `skip` 是一条完整的分析结论。Dify 显示「部分成功」时，展开运行详情，检查哪个工具或模型节点异常。不要仅凭运行状态判断文件或草稿是否可用。

[查看报告节选和邮件草稿](../results/prospect-brief.md)
