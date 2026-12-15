# 在 Dify 导入欧洲招采工作流

简体中文 · [English](european-tenders.en.md)

先安装 **Nstdata Crawl** 并完成一次测试抓取。插件提供工具，下面两个示例各自是一份可导入 Dify 的 **Chatflow（对话流）**。按用途任选一个即可。两个模板的画布、提示词和报告说明均为英文。[插件安装教程](install.zh-CN.md)

| 想做什么 | 官方市场版 0.3.0 英文模板 | 第一句输入 |
| --- | --- | --- |
| 按产品找买方，读取最多两份采购公告 | [European Tender Scout](../examples/workflows/european-tender-scout.marketplace.en.yml) | `MRI equipment` |
| 关注一个采购品类，对比历次检查中的新增和变更 | [European Tender Watch](../examples/workflows/european-tender-watch.marketplace.en.yml) | `Follow MRI equipment` |

**先看插件来源。** 上表对应 [Dify 官方市场](https://marketplace.dify.ai/plugins/nstdata-dev/nstdata-crawl) 的 0.3.0。如果你从 GitHub Release 安装了 v0.3.0，请改用 [Scout 发行包版](../examples/workflows/european-tender-scout.en.yml) 或 [Watch 发行包版](../examples/workflows/european-tender-watch.en.yml)。两种来源的插件标识不同，模板的查询和核验逻辑相同。若导入时提示缺少插件，先核对工作区、安装来源和版本。

**怎么选？** 如果销售团队想找正在采购磁共振设备的医院，从 Scout 开始。如果已经在跟进这类项目，想知道哪些截止日或采购范围变了，选 Watch。两者可以独立使用，无需先跑 Scout。模板没有大模型节点，实时查询需要 Dify 能访问 TED 检索服务和 Nstdata 托管 MCP。

**现场演示**　导入任一英文模板后，在预览对话点 **Show recorded example**。它直接展示 2026 年 12 月 10 日留存的 Crawl 公告正文摘录及 TED 原文链接，无需现场联网抓取。要演示实时抓取，请使用表中的品类指令。

## 第一步　导入一个模板

1. 打开上表中的模板，点击 GitHub 文件页的 **Download raw file**，将 `.yml` 保存到电脑。
2. 在 Dify **Studio（工作室）** 里选择 **Create（创建）→ Import App（导入应用）→ From file（从文件）**。空工作区也可以直接点 **Import App**。
3. 从官方市场安装插件的用户，选择 `european-tender-scout.marketplace.en.yml` 或 `european-tender-watch.marketplace.en.yml`，点击 **Create**。如果两个都要用，分别导入一次。

<img src="images/quickstart/import-app.png" width="480" alt="Dify 导入窗口中选中的 Scout 官方市场版模板">

如果出现 **Install Integration**，请先核对发布者 **nstdata-dev**、插件 **nstdata-crawl** 和版本 **0.3.0**。确认与模板来源一致后点击 **Install**。安装完成后，若节点仍显示 **Install**，刷新画布。

## 第二步　确认模板使用本工作区的凭据

下方画布截图展示刚导入、尚未配置凭据的工作区。若看到橙色的 **Authorization required**，点击该抓取节点，在右侧打开 **API Key Authorization Configuration**，按[插件安装教程](install.zh-CN.md)配置本工作区的 Crawl API Key。已有凭据时直接选择即可。逐个检查下表中的抓取节点，确认提示已消失。模板不包含密钥。

TED 公共检索提供公告记录，Nstdata Crawl 读取选中的公告正文。如果检索失败，先看 TED 搜索节点返回的 HTTP 状态，再判断是否真的没有公告。

模板里的画布标签、指令和报告说明均为英文。如果发布后对话页的按钮仍显示中文，把该 Web 应用的**界面语言**也设为 **English**。采购单位使用官方名称，原公告链接保留原文。

### 在招采模板里找 JS 渲染

以下节点都使用「抓取网页」。在右侧设置面板找到 **Render JavaScript（JS 渲染）** 和 **JS wait (ms)（渲染等待）**。

| 模板 | 画布上点哪个节点 | 查看哪个输出 |
| --- | --- | --- |
| Scout | **Crawl the first notice**、**Crawl the second notice**，分别配置 | 查看每个节点的 `text` 和 `truncated`，对照该卡片的 TED 公告编号。 |
| Watch | **Verify the first notice with Crawl** | 买方查询分支另有 **Crawl the first notice** 和 **Crawl the second notice**。有新增或变更时，订阅分支核验排序后的第一份公告，完整的变更清单来自 TED 结构化记录。 |

两个模板的默认设置均为关闭渲染、等待值 `5000` 毫秒。按需点开表中的节点启用渲染，等待可设为 `1000–30000` 毫秒。TED 搜索节点负责查找公告 ID；渲染设置在读取公告正文的 Crawl 节点里。

**怎样判断读到了原文？** 先核对 Crawl Markdown 中的公告编号与采购描述，并检查截断标记。核验失败时，工作流按同一编号读取 TED 官方 XML；只有 XML 内的发布编号匹配且包含采购说明，报告才引用该段原文并注明 XML 来源。如果两个正文来源都不可用，报告保留 TED 检索记录中的标段说明（如有）与原文链接，标明正文待核验。固定演示样例仅由上述演示指令调用。

## 第三步　在预览对话里试用

### Scout 即时查询

先试一个内置品类。要查其他品类，请使用欧盟公共采购分类（CPV）的八位代码，例如 `CPV 45312100` 代表火灾报警系统安装。模板只识别预设品类名称和指定格式的代码。

在 **Preview（预览）** 输入 `MRI equipment`、`Fire alarm installation` 或 `CPV 33113000`。它会从最近 90 天内最新的最多 20 条竞争类公告中选择最多两家不同买方。点击结果中的 TED 链接核对截止时间及条款。正文读取失败时，卡片会注明哪些信息来自 TED 结构化记录。

![Scout 英文工作流图解，从选择产品到核验公告](images/en/05-europe-flow.png)

**读一张 Scout 卡片。** 先看买方、公告编号和发布日期，再看截止时间是否带时区。模板优先选择能确认未来截止时间的单标段项目；遇到多个标段或日期不明确时，打开原公告核对对应标段。TED 检索能找到一条记录，即使正文请求只得到访问提示。HTML 未核验时，先看卡片是否附有已核对编号的 TED XML 摘录。如果只有检索记录，跟进前应打开原公告核对条款。

#### Scout 画布 · 从买方名单到公告原文

[打开 Scout 完整画布，放大查看 25 个节点](images/quickstart/scout-canvas.png)

[![Scout 完整画布，从左侧品类输入到右侧买方简报](images/quickstart/scout-canvas.png)](images/quickstart/scout-canvas.png)

从左往右看。**Any buyers found?** 判断有没有符合条件的买方。找到后，**Crawl the first notice** 读取第一份公告，**Build the buyer brief** 检查正文并生成卡片。若正文无法核验，**Need the official XML?** 会引导流程读取 TED 官方 XML。第二家买方也走相同的核验步骤。

![Scout 局部，买方筛选、抓取第一份公告和 XML 判断](images/quickstart/scout-detail.png)

### Watch 品类订阅

1. 新开对话输入 `Follow MRI equipment` 或 `Follow CPV 33113000`。看到 `Baseline saved`，表示 Watch 已保存最近七天的检索记录。首次不会把已有公告当作新增推送。
2. 稍后在**同一对话**输入 `Check for updates`。Watch 会对比上一次成功检查的记录。输入 `My subscription` 可查看当前品类，输入 `Unfollow` 可取消关注。跟踪另一个品类时，请另开对话。

#### Watch 画布 · 从上次记录到本次变化

[打开 Watch 完整画布，放大查看 44 个节点](images/quickstart/watch-canvas.png)

[![Watch 完整画布，上方为订阅核对，下方为买方查询](images/quickstart/watch-canvas.png)](images/quickstart/watch-canvas.png)

关注品类时看画布上方。**Compare notices with the baseline** 比较 TED 记录。发现新增或变更时，**Verify the first notice with Crawl** 只核验报告中排在第一位的公告正文，变更项优先。首次建立基线或没有变化时，流程直接返回检查结果，抓取节点不会运行。

![Watch 局部，有变化时核验首份公告，无变化时保存记录并返回结果](images/quickstart/watch-detail.png)

| 报告提示 | 怎么理解 |
| --- | --- |
| `Changed` | 匹配到了之前的记录。查看前后两份原文链接，核对截止时间、标题、买方、更正说明或采购范围。 |
| `New` | 在已保存的记录中没有匹配项。买方名称或标段标题变化、多标段项目更换公告编号时，修订公告也可能显示为新增。跟进前请核对采购程序编号和标段。 |
| `No new notices or changes to tracked fields` | 本次比对完成，未发现新增或监测字段变化。 |
| `Check incomplete` | 本次未完成，保留上一次成功的基线。请查看原因后再查。 |

Watch 只在能确定单个标段和唯一截止日期时比较截止日期。多个标段可能各有期限，请打开 TED 原文逐项确认。

### 亲自复现一次真实延期

请在 Watch 里另开一个对话，按日期顺序发送以下指令。`Replay` 需要联网查询历史公告，有变更时可能产生抓取用量。

1. `Replay 2026-12-03 33113000`，建立历史基线。
2. `Replay 2026-12-04 33113000`。实测返回一条新增、一条变更。捷克医院的投标截止从 **2026 年 12 月 31 日** 延至 **2027 年 1 月 6 日**，均为当地时间 10:00。结果附有前后两份公告链接，Nstdata Crawl 也核验了新版正文。
3. 再输入一次第二条。在源记录相同的情况下，预期返回 **No new notices or changes to tracked fields**，表示没有新的变更。

![英文工作流的实测日报，显示延期前后时间和两份原文链接](images/quickstart/watch-result.png)

这是一次历史回放，实时查询结果取决于当天可查的公告。[上次公告](https://ted.europa.eu/en/notice/-/detail/830516-2026) · [本次公告](https://ted.europa.eu/en/notice/-/detail/846742-2026)

## 第四步　发布 Web 应用并分享给团队

1. 在 **预览** 完成一次实时查询。Scout 要能看到买方卡片及 TED 来源，Watch 要能保存关注并在同一会话检查更新。`Show recorded example` 只用于展示历史结果。
2. 在选定的对话流右上角点 **Publish（发布）**，确认发布当前版本。在 **Access Point（访问入口）** 复制 Web App 链接。两个应用分别发布，各自有独立链接。
3. 设置好访问权限后，将 Web 应用链接发给团队，请一位团队成员用自己的账号打开链接测试。如果使用自托管 Dify，请分享团队可访问的域名。其他电脑无法通过 `localhost` 访问你的实例。不要分享编辑器地址或 API Key。
4. 每位团队成员首次使用 Watch 时，都需要在自己的对话中输入 `Follow MRI equipment` 建立订阅。以后回到同一对话检查更新。预览中的订阅不会自动同步给团队成员。

[查看 Dify 发布说明](https://docs.dify.ai/en/cloud/use-dify/publish/README)

## 如果需要每天检查并投递

导入 Watch 后即可在对话中手动检查。在其他环境部署每日推送时，先发布 Chatflow，再用自己的定时任务调用其对话 API。通过 API 发起第一次关注，保存返回的 `conversation_id`。以后使用相同的 `user` 和 `conversation_id` 发送 `Check for updates`，只在报告有新增或变更时投递。Dify 应用 API Key 放在定时任务的凭据中，Nstdata Key 保存在插件连接里。定时器和收件地址需要在部署环境单独配置。

如果品类太宽，单次检索超过 50 条，助手会提示本次检查未完成并保留原基线，避免把超量或失败误报为“没有变化”。
