# 在 Dify 导入欧洲招采工作流

简体中文 · [English](european-tenders.en.md)

先安装 **Nstdata Crawl** 并完成一次测试抓取。插件提供工具，下面两个示例各自是一份可导入 Dify 的 **Chatflow（对话流）**。按用途任选一个即可。两个模板的画布、提示词和报告说明均为英文。[插件安装教程](install.zh-CN.md)

| 想做什么 | 英文工作流文件 | 第一句输入 |
| --- | --- | --- |
| 按产品找买方，读取最多两份采购公告 | [European Tender Scout](../examples/workflows/european-tender-scout.en.yml) | `MRI equipment` |
| 关注一个采购品类，对比历次检查中的新增和变更 | [European Tender Watch](../examples/workflows/european-tender-watch.en.yml) | `Follow MRI equipment` |

**现场演示**　导入任一英文模板后，在预览对话点 **Show recorded example**。它直接展示 2026 年 12 月 10 日留存的 Crawl 公告正文摘录及 TED 原文链接，无需现场联网抓取。要演示实时抓取，请使用表中的品类指令。

## 第一步　导入一个模板

把选中的 `.yml` 保存到电脑。如果是在 GitHub 查看文件，点 **Download raw file**。在 Dify **Studio（工作室）→ Create（创建）→ Import App（导入应用）→ From file（从文件）** 选择该文件，点击 **Create**。空工作区可能会直接显示 **Import App**。下图选中的是 Scout，导入 Watch 用同一个入口。

![英文导入窗口中选中的 Scout 模板](images/quickstart/import-app.png)

## 第二步　确认模板使用本工作区的凭据

打开导入后的画布，点一个 **Crawl** 工具节点，核对工具为 **nstdata-dev/nstdata-crawl → Scrape webpage**。如果提示选择凭据，选择安装时已经测试过的那一项。模板中没有 API Key。TED 公共检索提供公告记录，Nstdata Crawl 读取选中的公告正文。如果检索失败，先看 TED 搜索节点返回的 HTTP 状态，再判断是否真的没有公告。

模板里的画布标签、指令和报告说明均为英文。如果发布后对话页的按钮仍显示中文，把该 Web 应用的**界面语言**也设为 **English**。采购单位使用官方名称，原公告链接保留原文。

### 在招采模板里找 JS 渲染

Scout 和 Watch 的 YAML 都绑定了 GitHub Release `v0.3.0` 的正式包。导入前，在工作区安装该版本并配置一次自己的 Crawl 凭据。若市场显示较早版本，可通过 Dify 的 GitHub 安装入口选择 `v0.3.0`（工作区须接受该发行包）。若工作区仅允许安装市场签名的插件，请等市场提供对应版本后安装。导入后，以下节点已包含 **JS 渲染** 和 **渲染等待（毫秒）**。 [下载 v0.3.0 正式包](https://github.com/nstdata-ai/dify-plugin-nstdata-crawl/releases/tag/v0.3.0)

| 模板 | 画布上点哪个节点 | 查看哪个输出 |
| --- | --- | --- |
| Scout | **Crawl the first notice**、**Crawl the second notice**，分别配置 | 查看每个节点的 `text` 和 `truncated`，对照该卡片的 TED 公告编号。 |
| Watch | **Verify the first notice with Crawl** | 买方查询分支另有 **Crawl the first notice** 和 **Crawl the second notice**。有新增或变更时，订阅分支核验排序后的第一份公告，完整的变更清单来自 TED 结构化记录。 |

两个模板的默认设置均为关闭渲染、等待值 `5000` 毫秒。按需点开表中的节点启用渲染，等待可设为 `1000–30000` 毫秒。TED 搜索节点负责查找公告 ID；渲染设置在读取公告正文的 Crawl 节点里。

**怎样判断读到了原文？** 先核对 Crawl Markdown 中的公告编号与采购描述，并检查截断标记。核验失败时，工作流按同一编号读取 TED 官方 XML；只有 XML 内的发布编号匹配且包含采购说明，报告才引用该段原文并注明 XML 来源。如果两个正文来源都不可用，报告保留 TED 检索记录中的标段说明（如有）与原文链接，标明正文待核验。固定演示样例仅由上述演示指令调用。

## 第三步　在预览对话里试用

**Scout 即时查询** — 在 **Preview（预览）** 输入 `MRI equipment`、`Fire alarm installation` 或 `CPV 33113000`。它会从最近 90 天内最新的最多 20 条竞争类公告中选择最多两家不同买方。点击结果中的 TED 链接核对截止时间及条款。正文读取失败时，卡片会注明哪些信息来自 TED 结构化记录。

![Scout 英文工作流图解，从选择产品到核验公告](images/en/05-europe-flow.png)

**读一张 Scout 卡片。** 先看买方、公告编号和发布日期，再看截止时间是否带时区。模板优先选择能确认未来截止时间的单标段项目；遇到多个标段或日期不明确时，打开原公告核对对应标段。TED 检索能找到一条记录，即使正文请求只得到访问提示。HTML 未核验时，先看卡片是否附有已核对编号的 TED XML 摘录。如果只有检索记录，跟进前应打开原公告核对条款。

在 2026 年 12 月 10 日的本地对照中，波兰公告 `840278-2026` 关闭渲染与开启后等待 5 秒，两次均返回 HTTP 200，取得相同的 6,976 个字符，正文中包含该公告编号。遇到结果可疑时，先核对编号、买方和采购内容，再决定这份卡片能否用于跟进。

**Watch 品类订阅** — 新开对话输入 `Follow MRI equipment` 或 `Follow CPV 33113000`，首次建立基线。之后在**同一对话**输入 `Check for updates`，即可查看新增及已监测字段的变更和原文链接。用 `My subscription` 查看当前品类，用 `Unfollow` 取消关注。关注第二个品类时另开对话。

Watch 比较可匹配记录的截止时间、标题、买方、官方更正说明和采购范围。报告提供当前公告链接；匹配到之前版本时也提供旧链接。空结果要看报告措辞：`No new notices or changes to tracked fields` 表示这次比对已完成；`Check incomplete` 表示需要再查，助手保留上一次成功的基线。

### 亲自复现一次真实延期

在 Watch 里另开一个对话，按顺序逐条输入：

1. `Replay 2026-12-03 33113000`，建立历史基线。
2. `Replay 2026-12-04 33113000`。实测返回一条新增、一条变更。捷克医院的投标截止从 **2026 年 12 月 31 日** 延至 **2027 年 1 月 6 日**，均为当地时间 10:00。结果附有前后两份公告链接，Nstdata Crawl 也核验了新版正文。
3. 再输入一次第二条。在源记录相同的情况下，预期返回 **No new notices or changes to tracked fields**，表示没有新的变更。

![英文工作流的实测日报，显示延期前后时间和两份原文链接](images/quickstart/watch-result.png)

这是一次历史回放，实时查询结果取决于当天可查的公告。[上次公告](https://ted.europa.eu/en/notice/-/detail/830516-2026) · [本次公告](https://ted.europa.eu/en/notice/-/detail/846742-2026)

## 如果需要每天检查并投递

导入 Watch 后即可在对话中手动检查。在其他环境部署每日推送时，先发布 Chatflow，再用自己的定时任务调用其对话 API。通过 API 发起第一次关注，保存返回的 `conversation_id`。以后使用相同的 `user` 和 `conversation_id` 发送 `Check for updates`，只在报告有新增或变更时投递。Dify 应用 API Key 放在定时任务的凭据中，Nstdata Key 保存在插件连接里。定时器和收件地址需要在部署环境单独配置。

如果品类太宽，单次检索超过 50 条，助手会提示本次检查未完成并保留原基线，避免把超量或失败误报为“没有变化”。
