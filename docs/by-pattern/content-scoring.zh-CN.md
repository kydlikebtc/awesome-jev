# 内容评分

<sub>[awesome-jev](../../README.zh-CN.md) · [English](content-scoring.md)</sub>

_在有序量表上给质量、风险或相关性打分。_

这个决策的全部已收录例子 —— 共 279 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#内容评分)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=content-scoring&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#content-scoring)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#content-scoring)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 2 · 调用点 270 · 接口形态 5 · 仅示例 0 · 独立报告 15 · 负面结果 1 · 未引用文件 4。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [Cookbook: Self-consistency with choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook) <sub>`官方文档` · `Py` · `choice`</sub>
- [Pattern: Composite scoring](https://docs.typesafe.ai/patterns/composite-scoring) <sub>`官方文档` · `Py` · `score`</sub>

## 本仓库的示例

本仓库没有这个模式的示例；已有的示例见 [`examples/`](../../examples/)。 <sub>(机翻)</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](../benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

- **[Cookbook: Self-consistency with choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook)** ⭐ — 在内容审核决策里显式加入「不确定」这个选项，并衡量标签一致率与自动处置比例之间的取舍。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[Pattern: Composite scoring](https://docs.typesafe.ai/patterns/composite-scoring)** ⭐ — 把一个笼统的判断拆成若干原子评分，再用你自己代码里的权重（而不是提示词里的）组合起来。
  <sub>`官方文档` · `Py` · `score`</sub>

- **[AutoGPT TypeSafe blocks](https://github.com/Significant-Gravitas/AutoGPT/tree/master/autogpt_platform/backend/backend/blocks/typesafe)** — 七个生产级 block（choice/score/yes-no/ask-many/route/pick-best/filter），带 UTF-8 字节预算、逐字报文留存和十一个测试文件。
  <sub>`开源项目` · ★100k+ · `Py` · `choice` · `score` · `noul` · 调用点 [`autogpt_platform/backend/backend/blocks/typesafe/_client.py`](https://github.com/Significant-Gravitas/AutoGPT/blob/HEAD/autogpt_platform/backend/backend/blocks/typesafe/_client.py)，2026-09-22 阅读</sub>

- **[DeepEval](https://github.com/confident-ai/deepeval)** — 一个 LLM 评测框架，可在现有指标以及 JevEval 中用 Jev 充当评判者；JevEval 是由 Jev 打分的自定义指标：问题由你编写，Jev 针对每个测试用例给出校准概率而非生成文本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10k+ · confident-ai · `Py` · 调用点 [`deepeval/models/system_one/typesafe_model.py`](https://github.com/confident-ai/deepeval/blob/HEAD/deepeval/models/system_one/typesafe_model.py)，2026-12-25 模型阅读</sub>

- **[worldmonitor: news threat classification](https://github.com/koala73/worldmonitor)** — 用两个 Choice 判断威胁等级与类别；盲测发现 Jev 只是与原有模型打平，于是一直保持影子运行。
  <sub>`基准测试` · ★10k+ · `TS` · `choice` · 调用点 [`shared/jev-classify.js`](https://github.com/koala73/worldmonitor/blob/HEAD/shared/jev-classify.js)，2026-09-22 阅读 · 作者结论：不利（作者自述，未经本仓库复现） · ⚠ `仅影子运行`</sub>

- **[ai-cookbook: Jev track](https://github.com/daveebbelaar/ai-cookbook)** — 一套循序渐进的课程：从第一次调用、逐个原语、state 形状与 criteria，一直到工单分拣和多步工作流，并对应了全部四个官方模式。
  <sub>`教程` · ★1k+ · `Py` · `choice` · `score` · `noul` · 调用点 [`models/jev/06-criteria.py`](https://github.com/daveebbelaar/ai-cookbook/blob/HEAD/models/jev/06-criteria.py)，2026-09-22 阅读</sub>

- **[gptcache](https://github.com/zilliztech/GPTCache)** — 面向 LLM 调用的语义缓存。其 Jev 评估器针对一条缓存答案和一个新请求问若干 noul：任务和上下文是否一致、格式是否合适、是否缺少内容、答案是否仍然新鲜；只有最低的一项也超过阈值（示例中为 0.70）才复用答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · zilliztech · `Py` · 调用点 [`gptcache/similarity_evaluation/jev.py`](https://github.com/zilliztech/GPTCache/blob/HEAD/gptcache/similarity_evaluation/jev.py)，2026-09-22 阅读</sub>

- **[jev-chat-jarvis](https://github.com/jev-chat/jev-chat-jarvis)** — 一个 Android 回复副驾：从屏幕文本判断意图、时机和风险，OCR 与文案起草交给另外的模型。
  <sub>`开源项目` · ★1k+ · `Java` · `choice` · `score` · `noul` · 调用点 [`cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt`](https://github.com/jev-chat/jev-chat-jarvis/blob/HEAD/cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt)，2026-09-22 阅读</sub>

- **[jev-seo](https://github.com/AgriciDaniel/jev-seo)** — 从一个首页网址出发的 SEO 审计：抓取整站，检查 52 条规则和 Core Web Vitals，并就每个页面向 Jev 提出 choice、score 和 noul 问题（页面类型、搜索意图、有用程度、可信度、开头是否直奔主题）。代码只采用达到 0.80 置信度的明确答案，再给修复项排序。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · agricidaniel · `Py` · 调用点 [`jevseo/jev.py`](https://github.com/AgriciDaniel/jev-seo/blob/HEAD/jevseo/jev.py)，2026-09-24 阅读</sub>

- **[pg-jev](https://github.com/realZachi/pg-jev)** — 一个真正的 PostgreSQL 扩展，把三个原语暴露成 SQL 函数 —— 语义判断可以直接写进任意行类型的 WHERE 子句。
  <sub>`开源项目` · ★1k+ · `Py` · `sh` · `choice` · `score` · `noul` · 调用点 [`sql/jev--0.2.0.sql`](https://github.com/realZachi/pg-jev/blob/HEAD/sql/jev--0.2.0.sql)，2026-09-22 阅读</sub>

- **[beebots](https://github.com/imikerussell/beebots)** — 三个交易机器人在 OKX 永续合约上比赛，默认是模拟盘：每一步由 Jev（或 Gemini）用 choice 从合法动作中选出，再用 score 给出信心；另有确定性的备用选择器、纯代码写的风控层，以及显示每个决策由谁做出的实时面板。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · imikerussell · `TS` · `choice` · `score` · 调用点 [`src/jev.ts`](https://github.com/imikerussell/beebots/blob/HEAD/src/jev.ts)，2026-10-24 模型阅读</sub>

- **[crush-monitor](https://github.com/FerryCorleone/crush-monitor)** — 在本机运行的网页工具，分析你粘贴的与心仪对象的微信聊天记录。对每条消息，Jev 在 12 类情绪和 35 类意图中给出概率，各展示最高的三项，并为好感信号和你自己的回复打分（回复按 SSS 到 D 分档）。也可以改用文本 LLM 代替 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · ferrycorleone · `TS` · 调用点 [`server/provider-config.ts`](https://github.com/FerryCorleone/crush-monitor/blob/HEAD/server/provider-config.ts)，2026-09-24 阅读</sub>

- **[dasheng](https://github.com/wquguru/dasheng)** — 英文朗读练习：流式 ASR 模型负责转写，对齐找出念得不一样的词，只把这些词交给 Jev 判：用 noul 判断是不是同一个词，用 choice 判断错误类型，再用 1 到 5 分的 score 判断整句意思是否走样。发音不打分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · wquguru · `JS` · 调用点 [`lib/jev.js`](https://github.com/wquguru/dasheng/blob/HEAD/lib/jev.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-as-a-judge](https://github.com/danielgshea/jev-as-a-judge)** — 把 Jev 当作智能体评测的评委，与 GPT-5.6 Luna、GPT-5.6 Terra 和 Claude Sonnet 4.6 比较：一个天气智能体的五次固定运行，每次评 100 遍，给出质量分和通过与否。Jev 在全部 500 次判定中都与人工标注一致，其他三者为 99.8%、96.4% 和 80.0%；只有一位审阅者、五次运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · danielgshea · `Py` · 调用点 [`src/evals/judges/__init__.py`](https://github.com/danielgshea/jev-as-a-judge/blob/HEAD/src/evals/judges/__init__.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-chat-jarvis-mac](https://github.com/jev-chat/jev-chat-jarvis-mac)** — 微信消息意图识别悬浮窗（macOS）：看屏加本地小模型判断意图与风险，再生成回复候选。纯只读。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · jev-chat · `Py` · 调用点 [`src/judge_jev.py`](https://github.com/jev-chat/jev-chat-jarvis-mac/blob/HEAD/src/judge_jev.py)，2026-09-22 阅读</sub>

- **[jev-chat-windows](https://github.com/jev-chat/jev-chat-windows)** — 微信（Windows）旁挂回复辅助：截图加本地 OCR 读消息，Jev 判断意图，生成候选，发送永远手动。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · jev-chat · `Py` · 调用点 [`core/jev_client.py`](https://github.com/jev-chat/jev-chat-windows/blob/HEAD/core/jev_client.py)，2026-09-22 阅读</sub>

- **[jev-forge](https://github.com/zwliJay/jev-forge)** — 并非 Jev：一套合成决策数据、训练并校准小型候选打分模型（JevForge-0.8B）、再通过兼容 Jev 的 API 提供服务的工具链，首个场景是在网页上挑选下一次点击或表单控件。其基准脚本把同一批留出的 choice、noul 和 score 问题发给真正的 Jev 作对比。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · zwlijay · `Py` · 引用文件 [`jevforge/bench_jev.py`](https://github.com/zwliJay/jev-forge/blob/HEAD/jevforge/bench_jev.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jev-job-search](https://github.com/qbeka/jev-job-search)** — 在编程智能体里运行的求职申请工具：经 TypeSafe 或 OpenRouter 问 Jev 每个职位是否是带薪的软件岗位、级别和入职时间是否合适、技术栈匹配度如何，以及每个表单字段该填哪条已存答案或哪个选项，然后在 Chrome 里填好表单等你确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · qbeka · `TS` · `noul` · `choice` · `score` · 调用点 [`src/jev/client.ts`](https://github.com/qbeka/jev-job-search/blob/HEAD/src/jev/client.ts)，2026-11-19 模型阅读</sub>

- **[jev-lint](https://github.com/mizchi/jev-lint)** — 检查解析器查不出的问题的 lint 工具：由 ast-grep 挑出代码，再就每处匹配向 Jev 提出该规则的一句话问题，例如上方注释是否说了代码里不成立的事，概率超过规则的阈值就报出。随附 99 条规则，出自 48 个问题；被判断的代码会发送到 API。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · mizchi · `TS` · 调用点 [`src/jev.ts`](https://github.com/mizchi/jev-lint/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[jev-review](https://github.com/NiazMorshed2007/jev-review)** — 一个本地优先的 MCP 插件，供编程智能体做持续的代码质量审查。
  <sub>`插件` · ★100+ · niazmorshed2007 · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/NiazMorshed2007/jev-review/blob/HEAD/src/jev/client.ts)，2026-09-22 阅读</sub>

- **[jev-review](https://github.com/devagrawal09/jev-review)** — 代码审查前先过一遍 Jev，把高风险改动挑出来，再交给更贵的大模型或人。带本地看板。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · `score` · `noul` · 调用点 [`src/review/codebase-judgments.ts`](https://github.com/devagrawal09/jev-review/blob/HEAD/src/review/codebase-judgments.ts)，2026-09-22 阅读</sub>

- **[jevlint](https://github.com/INDXDev/jevlint)** — 一个基于模型的代码检查工具，告诉你先重构哪里：Jev 按 clean code、SOLID 等预设里的原则给仓库中每个文件打分（有序等级题和是非题），选择题则把代码与规格对照；最乱、改动最多的文件排在最前，并附上交给编程智能体的修复提示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · INDXDev · `TS` · `score` · `noul` · `choice` · 调用点 [`src/decision/providers.ts`](https://github.com/INDXDev/jevlint/blob/HEAD/src/decision/providers.ts)，2026-11-27 模型阅读</sub>

- **[jevmeter](https://github.com/ChetasLua/jevmeter)** — 给视频里的每一句话打分，并把结果渲染成一个实时仪表。
  <sub>`开源项目` · ★100+ · chetaslua · `Py` · 调用点 [`jevmeter/score.py`](https://github.com/ChetasLua/jevmeter/blob/HEAD/jevmeter/score.py)，2026-09-22 阅读</sub>

- **[killmyidea](https://github.com/monteduro/killmyidea)** — 输入一个创业点子，Jev 从多个维度打分，最后给你 KILL、FIX 或 SHIP。
  <sub>`开源项目` · ★100+ · `TS` · `score` · `choice` · 调用点 [`src/lib/typesafe.ts`](https://github.com/monteduro/killmyidea/blob/HEAD/src/lib/typesafe.ts)，2026-09-22 阅读</sub>

- **[llm2jev](https://github.com/Yinsongxu/LLM2Jev)** — 把本地语言模型改造成 Jev 兼容的结构化决策引擎，输出 Choice、Score、Noul。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · yinsongxu · `Py` · 调用点 [`src/llm2jev/server/sglang_server.py`](https://github.com/Yinsongxu/LLM2Jev/blob/HEAD/src/llm2jev/server/sglang_server.py)，2026-09-24 阅读</sub>

- **[neurolink](https://github.com/juspay/neurolink)** — 用一套 TypeScript 接口对接多家 AI 供应商，覆盖生成、流式与决策三种推理形态；决策由 TypeSafe Jev 或开源权重的 Laya 返回类型化、经过校准的判断，而非文本。 <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · juspay · `TS` · 调用点 [`src/lib/providers/typesafe.ts`](https://github.com/juspay/neurolink/blob/HEAD/src/lib/providers/typesafe.ts)，2026-09-22 阅读</sub>

- **[OS1](https://github.com/nickvasilescu/os1-her)** — 一个屏幕呈现克制的实时语音助手：其调度器问 Jev 是否需要显示可视界面、显示哪一个，为用户最新一句话的温度、节奏和压迫感打分，并判断它是否要求不可撤销的操作、是否值得记住。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · nickvasilescu · `Py` · `noul` · `choice` · `score` · 调用点 [`services/orchestrator/os1_orchestrator/director.py`](https://github.com/nickvasilescu/os1-her/blob/HEAD/services/orchestrator/os1_orchestrator/director.py)，2026-12-04 模型阅读 · ⚠ `仅一次提交`</sub>

- **[perch: semantic code linting](https://github.com/lakeday-org/perch)** — 先用 tree-sitter 找出并排序方法，再把用户自写的 YAML 规则编译成 noul；严重度取评分量表的期望值，而不是概率最高的那一档。
  <sub>`开源项目` · ★100+ · `JS` · `choice` · `score` · `noul` · 调用点 [`src/cli.js`](https://github.com/lakeday-org/perch/blob/HEAD/src/cli.js)，2026-09-22 阅读</sub>

- **[Pi Durable News Agent](https://github.com/disler/pi-durable-news-agent)** — 基于 pi-durable 的主动式新闻智能体，每隔几分钟检查 28 个信息源：Jev 用相关性 score 和主题 choice 剔除偏题内容，用 noul 合并重复报道，为重要性打分，并对每条保留的新闻在 Hype、Facts 和 Signal 三个维度上评分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · disler · `TS` · `score` · `choice` · `noul` · 调用点 [`apps/shared/packages/jev/src/client.ts`](https://github.com/disler/pi-durable-news-agent/blob/HEAD/apps/shared/packages/jev/src/client.ts)，2026-12-17 模型阅读 · ⚠ `仅一次提交` `需第三方密钥`</sub>

- **[supercov](https://github.com/supercorp-ai/supercov)** — 给编程智能体用的代码质量与覆盖率判断，Rust 实现。
  <sub>`开源项目` · ★100+ · supercorp-ai · `Rs` · 调用点 [`crates/supercov-cli/src/quality.rs`](https://github.com/supercorp-ai/supercov/blob/HEAD/crates/supercov-cli/src/quality.rs)，2026-09-22 阅读</sub>

- **[sys1grep](https://github.com/uehaj/sys1grep)** — 按含义 grep 的工具，现名 sys1grep：对每一行，Jev 回答一个 noul，判断这一行是否符合给定含义（例如“网络故障”），再由阈值决定是否匹配。多个含义可用 AND、OR、NOT 组合，可先用正则预筛行，含义和文本可以是不同语言。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · uehaj · `JS` · 调用点 [`sys1grep.mjs`](https://github.com/uehaj/sys1grep/blob/HEAD/sys1grep.mjs)，2026-11-05 模型阅读</sub>

- **[VideoAdGuard](https://github.com/VideoAIGuard/plugin)** — 浏览器扩展，根据 B 站视频的字幕找出植入广告片段并跳过；它的 System One 选项在一次请求里为每条字幕和每个关联商品各问 Jev 一个 noul，把高概率字幕连成广告区间，并为视频文案的“AI 感”打分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · zerotang05 · `TS` · `noul` · `score` · 调用点 [`src/services/llm/system-one.ts`](https://github.com/VideoAIGuard/plugin/blob/HEAD/src/services/llm/system-one.ts)，2026-11-26 模型阅读</sub>

- **[狗头军师 Jev Chat](https://github.com/shengjidaguai-china/goutoujunshi-chat)** — 聊天回复助手（桌面悬浮窗、Android 悬浮助手、iOS 键盘），基于 Jev Android。它根据可见对话或截图向 Jev 询问字面问题、对方意图、危险程度、是否现在回复以及最佳行动，再让 Jev 在起草的回复中挑选。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · shengjidaguai-china · `Kt` · `choice` · `score` · `noul` · 调用点 [`integrations/jev_android/app/src/main/java/com/jev/probe/jev/JevQuestions.kt`](https://github.com/shengjidaguai-china/goutoujunshi-chat/blob/HEAD/integrations/jev_android/app/src/main/java/com/jev/probe/jev/JevQuestions.kt)，2026-10-26 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[anydecisionmodel](https://github.com/mattt/AnyDecisionModel)** — 一个 Swift 包：从语言模型获取类型化决策（概率、选择与分数）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · mattt · `Swift` · 调用点 [`Sources/AnyDecisionModel/Models/SystemOneDecisionModel.swift`](https://github.com/mattt/AnyDecisionModel/blob/HEAD/Sources/AnyDecisionModel/Models/SystemOneDecisionModel.swift)，2026-12-24 模型阅读</sub>

- **[aside-jev](https://github.com/himomohi/aside-jev)** — 让 Aside 智能体用 Jev 做决策（Choice／Score／Noul）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · himomohi · `Py` · 调用点 [`src/aside_jev/jev.py`](https://github.com/himomohi/aside-jev/blob/HEAD/src/aside_jev/jev.py)，2026-09-22 阅读</sub>

- **[call-coach-ai](https://github.com/ZeroGold/call-coach-ai)** — 由 Jev 驱动的通话教练。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zerogold · `TS` · 调用点 [`lib/coach.mjs`](https://github.com/ZeroGold/call-coach-ai/blob/HEAD/lib/coach.mjs)，2026-11-05 模型阅读</sub>

- **[citation-verifier](https://github.com/MarissaFamularo/citation-verifier)** — 核查每篇被引论文是否支持引用它的那句话：一个模型证明引文，Jev 打分，人来裁定。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · marissafamularo · `JS` · 调用点 [`src/lib/typesafe.js`](https://github.com/MarissaFamularo/citation-verifier/blob/HEAD/src/lib/typesafe.js)，2026-09-22 阅读</sub>

- **[Clean Code Review](https://github.com/frostney/clean-code-review)** — 一个代码审查工具，可审查公开的 GitHub PR、diff 或单个文件：对每个代码文件，它经 Vercel AI Gateway 向 Jev 提一组取自 Robert C. Martin《代码整洁之道》的问题（关于命名、函数、注释和坏味道的评分题和是非题），再由一个写作模型把答案写成审查意见。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · frostney · `TS` · `noul` · `score` · 调用点 [`agent/lib/judging/judge.ts`](https://github.com/frostney/clean-code-review/blob/HEAD/agent/lib/judging/judge.ts)，2026-12-05 模型阅读</sub>

- **[CodeOtter](https://github.com/dharmeshgurnani/CodeOtter)** — 一个自托管的 AI 代码审查工具，为每个 pull request 打分：配置了 System One 模型时，由它负责六项 0–100 分和九道是非合并关卡，审查文字则由语言模型撰写。设置了 TYPESAFE_API_KEY 时，默认的 System One 提供方就是 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dharmeshgurnani · `TS` · 调用点 [`core/models.ts`](https://github.com/dharmeshgurnani/CodeOtter/blob/HEAD/core/models.ts)，2026-12-11 模型阅读</sub>

- **[dbt_decisions](https://github.com/dbt-labs/dbt-decisions)** — dbt Labs 推出的 dbt 包，把 Jev 这类决策模型放进 SQL：宏针对某一列提出是非题、选择题或有序等级题，例如支持工单的客户是否可能流失、属于哪类问题，并返回概率、所选项或等级。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · dbt-labs · `Py` · `noul` · `choice` · `score` · 调用点 [`functions/snowflake/decisions_ask_json.py`](https://github.com/dbt-labs/dbt-decisions/blob/HEAD/functions/snowflake/decisions_ask_json.py)，2026-11-28 模型阅读</sub>

- **[ErisLint](https://github.com/Eriskii/ErisLint)** — 一个 Rust 编写的代码质量检查工具，规则由你用 JSON 定义：它询问 Jev 某个函数是否不必要地复杂、命名是否有误导、注释是否有价值，并按你的阈值把答案映射为警告或错误。提供命令行和可选的 VS Code 扩展。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Eriskii · `Rs` · `choice` · 调用点 [`src/jev.rs`](https://github.com/Eriskii/ErisLint/blob/HEAD/src/jev.rs)，2026-12-18 模型阅读</sub>

- **[Evaluating and Benchmarking the System One Model Jev](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking)** — 一篇 arXiv 论文的代码：在 37 个公开数据集上以 choice、noul 和 score 零样本测试 Jev，并用同样的请求给两个开源权重大模型打分作对比；另有一个序列决策部分，让 Jev 在 ALFWorld、TextWorld、FrozenLake 等五个环境里每步选一个动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · AppliedMachineLearning-Lab · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_benchmarking/runner.py`](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking/blob/HEAD/jev_benchmarking/runner.py)，2026-11-10 模型阅读</sub>

- **[ha-jev](https://github.com/AboveColin/HA-Jev)** — 一个 Home Assistant 集成：把关于家的类型化答案变成传感器，提供可用于自动化的 noul、choice 和 score 动作，以及一个对话代理。 <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · abovecolin · `Py` · `noul` · `choice` · `score` · 调用点 [`custom_components/jev/services.py`](https://github.com/AboveColin/HA-Jev/blob/HEAD/custom_components/jev/services.py)，2026-09-30 阅读 · ⚠ `疑似 AI 生成` `作者自荐`</sub>

- **[HelpMe JEV](https://github.com/GuSheng107/helpme-jev)** — 一个自托管的助手，帮你应对棘手对话和日常决策：Jev 分析聊天中的意图、风险、情绪和需求，回答你自己提出的是非、选择和打分问题，并对大模型起草的候选回复排序。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · GuSheng107 · `Py` · `noul` · `choice` · `score` · 调用点 [`app/clients/jev_client.py`](https://github.com/GuSheng107/helpme-jev/blob/HEAD/app/clients/jev_client.py)，2026-12-18 模型阅读</sub>

- **[hookmeter-jev](https://github.com/ehui1226/hookmeter-jev)** — 毫秒级的社交媒体爆款开头遥测与辅助工具（Chrome 扩展 + JEV System 1）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · ehui1226 · `Py` · 调用点 [`jev_mcp_server.py`](https://github.com/ehui1226/hookmeter-jev/blob/HEAD/jev_mcp_server.py)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[IntelliPrompter](https://github.com/finetuningsingh/intelliprompter)** — 一个列要点而非逐字稿的提词器：你用自己的话、按任意顺序讲，Jev 对最新的讲话给每个未讲到的要点打分，看讲到了多少，分数够高时页面就把该要点勾掉，长长的清单不会漏讲。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · finetuningsingh · `JS` · `score` · 调用点 [`prompter.js`](https://github.com/finetuningsingh/intelliprompter/blob/HEAD/prompter.js)，2026-11-28 模型阅读</sub>

- **[Jev Chat Jarvis (iOS keyboard)](https://github.com/jev-chat/jev-chat-jarvis-ios)** — Jev Chat Jarvis 的 iOS 键盘版：在任意聊天 App 中复制一条消息，自定义键盘就会显示 Jev 对其意图（`choice`）和风险（`score`）的判断，以及由 Jev 用另一道 `choice` 排序的候选回复，点一下即可插入。可选的扩展通过本地 OCR 读取屏幕。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jev-chat · `Swift` · `choice` · `score` · 调用点 [`Shared/JevJudge.swift`](https://github.com/jev-chat/jev-chat-jarvis-ios/blob/HEAD/Shared/JevJudge.swift)，2026-10-30 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[Jev Highlight Cutter](https://github.com/gnipbao/jev-highlight-cutter)** — 智能体技能加 Python CLI，把长访谈、播客和直播剪成目标时长的高光合辑：Jev 就每个转录窗口的信息价值、开头吸引力、完整性、情绪和偏好契合度打分，并回答若干是非题把关，再由本地 FFmpeg 剪出选中的片段。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · gnipbao · `Py` · `score` · `noul` · 调用点 [`scripts/jev.py`](https://github.com/gnipbao/jev-highlight-cutter/blob/HEAD/scripts/jev.py)，2026-11-02 模型阅读 · ⚠ `仅一次提交`</sub>

- **[jev playground (deepdave98)](https://github.com/deepdave98/jev-playground)** — 每周一个的市场销售（GTM）实验，均用 Jev 完成并与 Claude 对比：线索分拣和路由、交易风险、回复分拣、从通话摘要中提取 MEDDPICC 字段、重复账户识别、已流失交易的重新激活，另有一个 MCP 服务器。共享客户端在取整前减去实测的 0.30 分数偏差。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · deepdave98 · `Py` · `noul` · `choice` · `score` · 调用点 [`common/jev.py`](https://github.com/deepdave98/jev-playground/blob/HEAD/common/jev.py)，2026-10-31 模型阅读 · ⚠ `无许可证`</sub>

- **[JEV Trading Command Center](https://github.com/mars-tw/jev-trading-command-center)** — 带 3D 指挥中心界面的模拟交易研究应用。针对一个 USDT 合约标的，它向 Jev 询问接下来 1 到 4 根 K 线的方向（做多、做空或不交易），用一个 `score` 评估入场质量，再用三个 `noul` 判断是否为有效形态、是否有陷阱风险、风险是否可接受；每次模拟开仓都由代码依据这些答案把关。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · mars-tw · `Py` · `choice` · `score` · `noul` · 调用点 [`scanner/jev_client.py`](https://github.com/mars-tw/jev-trading-command-center/blob/HEAD/scanner/jev_client.py)，2026-10-28 模型阅读</sub>

- **[jev-blindspot](https://github.com/jsk4581/jev-blindspot)** — 一个侧边栏助手，帮你找出提示词中的盲点。适用于 Claude Code 与 Codex CLI。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jsk4581 · `TS` · 调用点 [`scripts/gate-tune.mjs`](https://github.com/jsk4581/jev-blindspot/blob/HEAD/scripts/gate-tune.mjs)，2026-09-24 阅读</sub>

- **[jev-calibrate](https://github.com/smkrv/jev-calibrate)** — 用你自己的标注数据校准 Jev 的问题：在标注样本上调 criteria，在留出集上确认。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · smkrv · `TS` · 调用点 [`src/client.ts`](https://github.com/smkrv/jev-calibrate/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[jev-chat-windows-deepseek-jev](https://github.com/Aimark-dai/jev-chat-windows-deepseek-jev)** — Windows 微信回复助手：大模型生成话术、Jev 判断排序，支持可取消的三秒自动发送。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · aimark-dai · `Py` · 调用点 [`core/typesafe_client.py`](https://github.com/Aimark-dai/jev-chat-windows-deepseek-jev/blob/HEAD/core/typesafe_client.py)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[jev-code](https://github.com/FrancoisChastel/jev-code)** — 把 Jev 作为工具接入多个编程智能体。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · francoischastel · `TS` · 调用点 [`integrations/opencode/jev.ts`](https://github.com/FrancoisChastel/jev-code/blob/HEAD/integrations/opencode/jev.ts)，2026-09-22 阅读</sub>

- **[jev-datafusion](https://github.com/parable-work/jev-datafusion)** — 一个 Rust crate，把 Jev 注册为 Apache DataFusion 中的 SQL 函数：noul、choice、score 以及多问题的 ask 按行执行，一条查询就能给所有工单打分，或在数仓规模上为一整年的邮件分流。支持 TypeSafe、OpenRouter 或任何 /v1/systemone 端点。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · parable-work · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/provider.rs`](https://github.com/parable-work/jev-datafusion/blob/HEAD/src/provider.rs)，2026-11-03 模型阅读</sub>

- **[jev-dataops](https://github.com/RenaGao/jev-dataops)** — 由 Jev 驱动的开源工作台：流式数据筛选、质量评估、自动 LoRA 训练与留出集模型评估。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · renagao · `Py` · 调用点 [`jev_dataops/jev.py`](https://github.com/RenaGao/jev-dataops/blob/HEAD/jev_dataops/jev.py)，2026-09-24 阅读</sub>

- **[jev-feels](https://github.com/Qew7/jev-feels)** — 把语义决策变成普通 Ruby —— feels?、decide、score，以及 Rails 校验与模式匹配。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · qew7 · `Rb` · 调用点 [`lib/jev/client.rb`](https://github.com/Qew7/jev-feels/blob/HEAD/lib/jev/client.rb)，2026-09-22 阅读</sub>

- **[jev-local](https://github.com/us/jev-local)** — 本地的 Jev 兼容评估服务：POST /v1/systemone，支持类型化的 noul／choice／score。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · us · `Py` · 引用文件 [`src/jevlocal/app.py`](https://github.com/us/jev-local/blob/HEAD/src/jevlocal/app.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[jev-mcp](https://github.com/blakestone-x/jev-mcp)** — 一个 MCP server，把分类、打分、检查、匹配、筛选暴露给任意智能体。
  <sub>`插件` · ★10+ · blakestone-x · `Py` · 调用点 [`jev_mcp/client.py`](https://github.com/blakestone-x/jev-mcp/blob/HEAD/jev_mcp/client.py)，2026-09-22 阅读</sub>

- **[Jev-Moderation-Bot](https://github.com/brainstormity/S1-Discord-Moderator)** — 一个 Discord 审核机器人：用 Choice 给每条消息定级、用 Noul 表示封禁紧急度，管理员一旦赦免，该消息会作为「安全先例」注入后续请求。
  <sub>`开源项目` · ★10+ · brainstormity · `Py` · `choice` · `noul` · 调用点 [`typesafe/__init__.py`](https://github.com/brainstormity/S1-Discord-Moderator/blob/HEAD/typesafe/__init__.py)，2026-09-22 阅读</sub>

- **[JEV-Paper-Radar](https://github.com/Eliot5566/paper-radar)** — 让 Jev 每天早上读完 arXiv 的新论文，挑出少数值得你读的几篇。用自然语言描述兴趣，输出校准概率，每天约 0.06 美元，fork 即用。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · eliot5566 · `Py` · 调用点 [`paper_radar/backends/__init__.py`](https://github.com/Eliot5566/paper-radar/blob/HEAD/paper_radar/backends/__init__.py)，2026-09-24 阅读</sub>

- **[jev-remix-cutter](https://github.com/gnipbao/jev-remix-cutter)** — 智能体技能加 Python CLI，用获授权的视频素材剪辑混剪：镜头检测、节拍或旁白槽位、由 Jev 判断每个镜头与每个槽位的契合度、受约束的选角编排、本地渲染和审片页，并附原创度和素材授权报告。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · gnipbao · `Py` · 调用点 [`_vendor/jevkit/jev.py`](https://github.com/gnipbao/jev-remix-cutter/blob/HEAD/_vendor/jevkit/jev.py)，2026-11-02 模型阅读 · ⚠ `仅一次提交`</sub>

- **[jev-rs](https://github.com/yijunyu/jev-rs)** — 用一次 prefill 从任意 LLM 得到 System One 判断的 Rust 兼容服务。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · yijunyu · `Rs` · 调用点 [`src/backend/typesafe.rs`](https://github.com/yijunyu/jev-rs/blob/HEAD/src/backend/typesafe.rs)，2026-09-22 阅读</sub>

- **[jev-test-filter](https://github.com/mizchi/jev-test-filter)** — 用 Jev 给每个测试相对 git diff 打分，并产出测试框架所需的过滤参数。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · mizchi · `TS` · 调用点 [`src/jev.ts`](https://github.com/mizchi/jev-test-filter/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[jev-trader](https://github.com/buberlo/jev-trader)** — 模拟盘做市系统：每个 300 毫秒的区块用一次调用向 Jev 提出六个判断——市场状态和方向（choice）、成交流是否有毒、流动性是否偏薄（是非题）、报价环境好坏以及减仓的紧迫程度（score）。由代码执行策略和硬性风控否决。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · buberlo · `Py` · `choice` · `noul` · `score` · 调用点 [`src/jev_trader/judgment/client.py`](https://github.com/buberlo/jev-trader/blob/HEAD/src/jev_trader/judgment/client.py)，2026-10-31 模型阅读 · ⚠ `仅一次提交`</sub>

- **[jev-trades](https://github.com/zadescoxp/Jev-Trades)** — 用 Jev 驱动的交易机器人。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zadescoxp · `Py` · 调用点 [`pipeline/paper_trader.py`](https://github.com/zadescoxp/Jev-Trades/blob/HEAD/pipeline/paper_trader.py)，2026-09-22 阅读</sub>

- **[jev-yaba-wechat](https://github.com/wuxie888/jev-yaba-wechat)** — 微信里的话不知道怎么接？macOS 悬浮聊天助手：识别消息意图与沟通风险，GPT 生成多种话术，Jev 评估候选，一键填入微信。话我帮你想，发送你来定。
  <sub>`开源项目` · ★10+ · wuxie888 · `Py` · 调用点 [`src/judge_jev.py`](https://github.com/wuxie888/jev-yaba-wechat/blob/HEAD/src/judge_jev.py)，2026-09-24 阅读</sub>

- **[jevalyn](https://github.com/Ray-Hughes/jevalyn)** — 给 Rails 应用的决策层：对 Jev System One API 的 Rails 原生封装。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ray-hughes · `Rb` · 调用点 [`lib/jevalyn/configuration.rb`](https://github.com/Ray-Hughes/jevalyn/blob/HEAD/lib/jevalyn/configuration.rb)，2026-09-22 阅读</sub>

- **[jevclip](https://github.com/cclank/jevclip)** — 根据字幕剪辑视频：Jev 逐段阅读约 20 秒的片段并回答五个问题（属于八类内容中的哪一类、信息密度 0–3 分、有无缺乏依据的说法、脱离前文能否看懂、是否切合你的关注点）；由代码取舍、排序，剪出 3 分钟高亮版和去水完整版。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · cclank · `Py` · `choice` · `score` · `noul` · 调用点 [`jevclip/jev.py`](https://github.com/cclank/jevclip/blob/HEAD/jevclip/jev.py)，2026-10-31 模型阅读</sub>

- **[jevcut](https://github.com/VBS2004/jevcut)** — 把长视频剪成排好序的短片：代码列出片段所有可能的起止位置，Jev 只评判每个候选边界会剪出的片段，用 noul 判断它是否从半句话开始或结束、能否独立成立、是不是广告，用 choice 在候选之间挑选，用 score 评估开头抓不抓人。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · VBS2004 · `Py` · `noul` · `choice` · `score` · 调用点 [`src/jevcut/backends.py`](https://github.com/VBS2004/jevcut/blob/HEAD/src/jevcut/backends.py)，2026-11-09 模型阅读</sub>

- **[Jevflake](https://github.com/KranzL/Jevflake)** — dbt 包（附 Terraform 模块），让 Snowflake 就表中的行向 Jev 提问：它配置对 api.typesafe.ai 的外部访问，创建 SQL 函数 jev_noul、jev_choice、jev_score 和 jev_ask，并提供 dbt 宏和测试，使答案只存一次、可复用、可校验。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · KranzL · `Py` · `noul` · `choice` · `score` · 调用点 [`macros/setup/handler.sql`](https://github.com/KranzL/Jevflake/blob/HEAD/macros/setup/handler.sql)，2026-11-02 模型阅读</sub>

- **[jevflow](https://github.com/Mawfyy/jevflow)** — 把概率式 AI 决策做成可组合的后端原语。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · mawfyy · `TS` · 调用点 [`packages/provider-jev/src/index.ts`](https://github.com/Mawfyy/jevflow/blob/HEAD/packages/provider-jev/src/index.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jevframe](https://github.com/ktaletsk/jevframe)** — 给 pandas 和 Polars 的语义 AI：用自然语言问题对 DataFrame 的行做分类、情感分析与打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ktaletsk · `Py` · 调用点 [`src/jevframe/_engine.py`](https://github.com/ktaletsk/jevframe/blob/HEAD/src/jevframe/_engine.py)，2026-09-22 阅读</sub>

- **[jevgpt](https://github.com/Bewinxed/jevgpt)** — 用一个不会生成文本的模型搭的聊天机器人（自回归驱动）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bewinxed · `TS` · 调用点 [`src/jevgpt/sampler.py`](https://github.com/Bewinxed/jevgpt/blob/HEAD/src/jevgpt/sampler.py)，2026-09-22 阅读</sub>

- **[jevlint](https://github.com/iamtoomas/JevLint)** — 可配置的语义 lint，带文件级 NOUL 判断与一个「魔法字符串」插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · huntedman · `TS` · 调用点 [`src/jev-client.ts`](https://github.com/iamtoomas/JevLint/blob/HEAD/src/jev-client.ts)，2026-09-22 阅读</sub>

- **[jevlogs](https://github.com/reachjalil/jevlogs)** — 面向 OpenTelemetry 的开源 Jev 日志分拣：在昂贵的 LLM 分析之前先给信号打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · reachjalil · `JS` · 调用点 [`benchmarks/pager/run-jev-v2.mjs`](https://github.com/reachjalil/jevlogs/blob/HEAD/benchmarks/pager/run-jev-v2.mjs)，2026-09-22 阅读</sub>

- **[jevmory](https://github.com/romiluz13/jevmory)** — 编程智能体的本地记忆：钩子把会话中真正说过的话按原文引语保存；jevmory audit 针对 MEMORY.md 的每一行问 Jev：已保存的证据是支持还是反驳它，并把各行标为保留、过时、错误或无依据。只用 Python 标准库和 SQLite；评分须主动开启。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · romiluz13 · `Py` · 调用点 [`jevmory/cli.py`](https://github.com/romiluz13/jevmory/blob/HEAD/jevmory/cli.py)，2026-09-22 阅读</sub>

- **[jevocks](https://github.com/unicodeveloper/jevocks)** — 用 Jev 看每日股票状态。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · unicodeveloper · `TS` · 调用点 [`src/lib/classify.ts`](https://github.com/unicodeveloper/jevocks/blob/HEAD/src/lib/classify.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[JevScout](https://github.com/hqman/JevScout)** — 在真实公司官网上找工作的编码智能体技能：Chrome 负责看和操作，Jev 为每个链接和职位打分，宿主 LLM 从不决定点哪里。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · hqman · `Py` · 调用点 [`jev_job_hunter/jev.py`](https://github.com/hqman/JevScout/blob/HEAD/jev_job_hunter/jev.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jevseo](https://github.com/epergaboni/jevseo)** — 由 Jev 驱动的类型化 SEO／AEO／GEO 判断，代码掌管其余。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · epergaboni · `TS` · 调用点 [`src/lib/typesafe/client.ts`](https://github.com/epergaboni/jevseo/blob/HEAD/src/lib/typesafe/client.ts)，2026-09-22 阅读</sub>

- **[jevtown](https://github.com/gaborishka/jevtown)** — 一个社交网络：真人写帖，一万个 AI 人格来回应。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · gaborishka · `JS` · 调用点 [`public/shared/jev.js`](https://github.com/gaborishka/jevtown/blob/HEAD/public/shared/jev.js)，2026-09-22 阅读</sub>

- **[jsort](https://github.com/keltokhy/jsort)** — 按含义排序：沿着一条用自然语言描述的维度给文本行排序，依据是 TypeSafe Jev 判定的两两比较。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · keltokhy · `Py` · 调用点 [`bench/local_models.py`](https://github.com/keltokhy/jsort/blob/HEAD/bench/local_models.py)，2026-09-24 阅读</sub>

- **[local-jev](https://github.com/amithgc/local-jev)** — 本地离线的 System One 服务，兼容 Jev API，回答类型化的是非问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · amithgc · `Py` · 调用点 [`src/local_jev/ui/app.js`](https://github.com/amithgc/local-jev/blob/HEAD/src/local_jev/ui/app.js)，2026-09-22 阅读</sub>

- **[MetaCog](https://github.com/ItIsCuthNotCup/MetaCog)** — 推理时的“元认知”：用一个小而快的裁判为大模型的答案打分并引导其推理；Jev 是它可用的裁判之一。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · itiscuthnotcup · `Py` · 调用点 [`examples/jev_best_of_n.py`](https://github.com/ItIsCuthNotCup/MetaCog/blob/HEAD/examples/jev_best_of_n.py)，2026-09-24 阅读</sub>

- **[Netizen](https://github.com/seheta/netizen)** — 在帖子发布前模拟印尼网民的反应。Jev 在一次请求中针对每个人设（如网约摩的司机或水军）回答：会不会停下来看、会做什么、立场如何、评论起什么作用；另外判断帖子是否涉及敏感话题、能传播多广。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · seheta · `Py` · `noul` · `choice` · `score` · 调用点 [`spike/spike.py`](https://github.com/seheta/netizen/blob/HEAD/spike/spike.py)，2026-11-12 模型阅读</sub>

- **[omp-jev-compaction](https://github.com/jerryfane/omp-jev-compaction)** — 给 omp 做的逐字保留式 Jev 打分上下文削减。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jerryfane · `TS` · 调用点 [`src/vendor/fast-jev/request.ts`](https://github.com/jerryfane/omp-jev-compaction/blob/HEAD/src/vendor/fast-jev/request.ts)，2026-09-22 阅读</sub>

- **[plugins](https://github.com/cline/plugins)** — Cline CLI 与扩展的官方精选插件集。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · cline · `TS` · 调用点 [`plugins/jev-browser/src/jev-model.ts`](https://github.com/cline/plugins/blob/HEAD/plugins/jev-browser/src/jev-model.ts)，2026-09-22 阅读</sub>

- **[poorjev](https://github.com/rupeshpoojary9/poorjev)** — 开源的本地 Jev 替代品：一个有可证校准置信度的 System One 决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · rupeshpoojary9 · `Py` · 引用文件 [`crossbench/jev_client.py`](https://github.com/rupeshpoojary9/poorjev/blob/HEAD/crossbench/jev_client.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[prompt2jev](https://github.com/sumleo/prompt2jev)** — 把自然语言、LLM 提示或跑提示的代码，转换成一个 Jev 决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · sumleo · `Py` · 调用点 [`skills/prompt2jev/scripts/prompt2jev.py`](https://github.com/sumleo/prompt2jev/blob/HEAD/skills/prompt2jev/scripts/prompt2jev.py)，2026-09-22 阅读</sub>

- **[Sales Copilot](https://github.com/felipearian/playbook-sales-copilot)** — 一个销售通话副驾：每句发言都用一次请求向 Jev 提出约 37 个问题，实时更新成交概率、通话所处阶段，以及从 15 步话术手册中选出的下一步最佳动作和建议话术。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · felipenunes07 · `Py` · `noul` · `choice` · `score` · 调用点 [`copilot/jev_client.py`](https://github.com/felipearian/playbook-sales-copilot/blob/HEAD/copilot/jev_client.py)，2026-12-18 模型阅读 · ⚠ `无许可证`</sub>

- **[SemDecide](https://github.com/sharziki/semdecide)** — 把 Jev 做成命令行。Shell 里直接分类、打分、过滤，适合接爬虫、CI 和数据流水线。
  <sub>`插件` · ★10+ · `Py` · `sh` · `choice` · `score` · `noul` · 调用点 [`src/reflex_guard/providers/typesafe.py`](https://github.com/sharziki/semdecide/blob/HEAD/src/reflex_guard/providers/typesafe.py)，2026-09-22 阅读</sub>

- **[Slop Filter](https://github.com/adamnroman/slop-filter)** — Chrome 和 Firefox 扩展，隐藏 X、LinkedIn、Reddit 和 YouTube 上由 AI 写成的帖子和评论：Jev 针对每段文字的写法回答 30 个细分的是非题，代码统计标点和套话词汇，再用根据你自己的标注拟合的权重合成一个分数。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · adamnroman · `JS` · `noul` · 调用点 [`src/jev-client.js`](https://github.com/adamnroman/slop-filter/blob/HEAD/src/jev-client.js)，2026-11-01 模型阅读</sub>

- **[slop-grader](https://github.com/lukstei/slop-grader)** — 基于规则的文本评分器：每条规则并行跑过每一行，不跳读、不漏行。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · lukstei · `TS` · 调用点 [`src/providers/jev.ts`](https://github.com/lukstei/slop-grader/blob/HEAD/src/providers/jev.ts)，2026-09-22 阅读</sub>

- **[smartmoney-cub](https://github.com/myc0576/SmartMoney-Cub)** — 只读的交易日志与复盘 harness：Jev 类型化判断、智能体集成，以及一个可复现的金融基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · myc0576 · `Py` · 调用点 [`src/smartmoney_cub_harness/jev/direct.py`](https://github.com/myc0576/SmartMoney-Cub/blob/HEAD/src/smartmoney_cub_harness/jev/direct.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[snifftest](https://github.com/DanRWilloughby/snifftest)** — 识别 AI 写作痕迹的文风 linter：零依赖，可计数规则外加一个判断模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · danrwilloughby · `TS` · 调用点 [`src/jev.ts`](https://github.com/DanRWilloughby/snifftest/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[st-jeved](https://github.com/mossyfield/ST-jeved)** — SillyTavern 扩展：度量每条回复，并在规则命中时指导叙述者。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · mossyfield · `JS` · 调用点 [`src/classifier.js`](https://github.com/mossyfield/ST-jeved/blob/HEAD/src/classifier.js)，2026-09-22 阅读</sub>

- **[toolgate](https://github.com/RiskAverseTech/toolgate)** — 面向 AI 智能体的开源自动模式：一个校准过的工具调用防火墙。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · riskaversetech · `TS` · 调用点 [`src/backends/typesafe.ts`](https://github.com/RiskAverseTech/toolgate/blob/HEAD/src/backends/typesafe.ts)，2026-09-22 阅读</sub>

- **[typed-decision-bert](https://github.com/hawkymisc/typed-decision-bert)** — 非官方概念验证：用 BERT 式编码器做类型化决策引擎。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · hawkymisc · `Py` · 调用点 [`src/jevbert/api/routes.py`](https://github.com/hawkymisc/typed-decision-bert/blob/HEAD/src/jevbert/api/routes.py)，2026-09-22 阅读</sub>

- **[typesafe-jev](https://github.com/gtaras7/typesafe-jev)** — 用 Jev 筛选一整个文件夹的简历：类型化判断、可编辑的策略、免费重新打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · gtaras7 · `TS` · 调用点 [`cv-screen/src/cli.ts`](https://github.com/gtaras7/typesafe-jev/blob/HEAD/cv-screen/src/cli.ts)，2026-09-22 阅读</sub>

- **[vibecheck](https://github.com/jlowin/vibecheck)** — 把 System One 调用变成普通 Python 值的库：check（是/否）、classify（选一个）、label（选出所有适用项）和 score，支持阈值、“不确定”回答，以及把针对同一数据的多个问题合并成一批。可对接 TypeSafe 或任何兼容服务器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · jlowin · `Py` · `noul` · 调用点 [`src/vibecheck/backends.py`](https://github.com/jlowin/vibecheck/blob/HEAD/src/vibecheck/backends.py)，2026-10-24 模型阅读 · ⚠ `无许可证`</sub>

- **[Working-Memory-Jev](https://github.com/AustinAWay/Working-Memory-Jev)** — Passage：帮助教师找出教学文本中可能让学习者同时记住过多概念的地方，借助真实的 Jev API 追踪活跃的概念组与认知负荷的变化。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · austinaway · `Py` · 调用点 [`backend/jev.py`](https://github.com/AustinAWay/Working-Memory-Jev/blob/HEAD/backend/jev.py)，2026-09-24 阅读</sub>

- **[x-filter](https://github.com/dfolloni82/x-filter)** — 一个清理 X 时间线的 Chrome 扩展：你写下想看和不想看的内容，Jev 针对每条帖子就这些规则回答是非题，不通过的帖子折叠成一行低调的提示，点击即可展开。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dfolloni82 · `JS` · `noul` · 调用点 [`src/background.js`](https://github.com/dfolloni82/x-filter/blob/HEAD/src/background.js)，2026-12-25 模型阅读</sub>

- **[x-scanner](https://github.com/oso95/x-scanner)** — Chrome 扩展：给你在 X 上滑过的每条帖子打上类型化 Jev 判断与实时评分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · oso95 · `TS` · 调用点 [`src/shared/jev.ts`](https://github.com/oso95/x-scanner/blob/HEAD/src/shared/jev.ts)，2026-09-22 阅读</sub>

- **[xscout](https://github.com/ethan-ab/xscout-jev)** — 按一份个人配置监视 X 上重要的动态：Jev 对每条帖子判断话题和发帖人、检查排除条件、为重要性和相关性打分并选出适用的行动，再由确定性规则结合热度，把“重大”“趋势”或“值得注意”的提醒连同起草提示词发到 Slack。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ethan-ab · `TS` · `choice` · `noul` · `score` · 调用点 [`src/jev.ts`](https://github.com/ethan-ab/xscout-jev/blob/HEAD/src/jev.ts)，2026-11-04 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[yoshi](https://github.com/compozy/yoshi)** — 给 Claude Code 和 Codex 做的上下文裁剪代理：由 Jev 判断哪些历史还需要 —— 实测而非宣称。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · compozy · `TS` · 调用点 [`benchmarks/jev-calibrate.ts`](https://github.com/compozy/yoshi/blob/HEAD/benchmarks/jev-calibrate.ts)，2026-09-22 阅读</sub>

- **[弦外之音 JevGuide](https://github.com/nisaka520/jevguide)** — 面向微信的 Android 无障碍应用：读取屏幕上的聊天内容，在一次请求中向 Jev 提出八个问题——对方的意图、情绪和着急程度，是否需要回复、回复是否有风险，该怎么做，适合哪种回复风格，以及关系进展（攻略度）评分。随后由聊天模型起草三条回复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · nisaka520 · `Kt` · `choice` · `score` · `noul` · 调用点 [`app/src/main/java/io/github/nisaka520/jevguide/Prompt.kt`](https://github.com/nisaka520/jevguide/blob/HEAD/app/src/main/java/io/github/nisaka520/jevguide/Prompt.kt)，2026-10-31 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[A deep dive into Jev, TypeSafe's System One model](https://flaviocopes.com/jev/)** — 技术密度最高的独立讲解：JS / Python / AI SDK 三种代码、三种应答结构、进阶模式，还诚实列出了模型的失效场景。
  <sub>`教程` · Flavio Copes · `JS` · `Py` · `TS` · `choice` · `score` · `noul`</sub>

- **[a0-typesafe-ai](https://github.com/3clyp50/a0-typesafe-ai)** — 给 Agent Zero 的 Jev 判断，带类型化工具与概率卡片。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 3clyp50 · `Py` · 调用点 [`tools/typesafe_query.py`](https://github.com/3clyp50/a0-typesafe-ai/blob/HEAD/tools/typesafe_query.py)，2026-09-22 阅读</sub>

- **[Abstract Sift](https://github.com/ValiusSciences/abstract-sift)** — 一个本地命令行工具，按研究兴趣文本筛选学术会议摘要：由 Jev、OpenAI 的决策 API 或二者同时，对每篇摘要的每条标准回答一道是非题；支持并发、断点续跑、费用统计和导出，两者同时运行时报告一致与分歧。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ValiusSciences · `Py` · `noul` · 调用点 [`src/abstract_sift/core.py`](https://github.com/ValiusSciences/abstract-sift/blob/HEAD/src/abstract_sift/core.py)，2026-12-01 模型阅读</sub>

- **[ai-provider-for-jev](https://github.com/soderlind/ai-provider-for-jev)** — 把 WordPress 接到 Jev 上做结构化决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · soderlind · `PHP` · 调用点 [`src/js/client.js`](https://github.com/soderlind/ai-provider-for-jev/blob/HEAD/src/js/client.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[anofox-decide](https://github.com/DataZooDE/anofox-decide)** — DuckDB 扩展，可在 SQL 里调用决策模型：noul、choice、score 函数并发作用于表中各行，decide_answers 则把关于同一段文本的多个问题放进一个请求。TypeSafe 上的 Jev 是它的远程提供方之一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · DataZooDE · `C++` · `noul` · `choice` · `score` · 调用点 [`src/decide_remote.cpp`](https://github.com/DataZooDE/anofox-decide/blob/HEAD/src/decide_remote.cpp)，2026-11-17 模型阅读</sub>

- **[Antibait](https://github.com/mormonnegro/antibait)** — 一个 Chrome 和 Brave 扩展，在 X、Reddit、YouTube 等网站上隐藏愤怒诱饵和标题党：Jev 针对每条帖子的语气回答四到六个是非题外加一个主题选择题，基于本地嵌入的小型个人过滤器则从你的标记中学习。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mormonnegro · `JS` · `noul` · `choice` · 调用点 [`src/lib/jev.js`](https://github.com/mormonnegro/antibait/blob/HEAD/src/lib/jev.js)，2026-12-25 模型阅读 · ⚠ `无许可证`</sub>

- **[Apartment Hunter](https://github.com/itsmartinwho/apartment-hunter)** — 一个跨 StreetEasy 和 Zillow 的找房工具，为用户给房源排序：Jev 为景观、采光、窗户、装修和空间等照片特征打分并回答是非检查，结果进入用户可用滑块调整的排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · itsmartinwho · `Py` · `score` · `noul` · 调用点 [`apartment_hunter/jev.py`](https://github.com/itsmartinwho/apartment-hunter/blob/HEAD/apartment_hunter/jev.py)，2027-01-01 模型阅读</sub>

- **[arxiv-jev-digest](https://github.com/monkeypox966/arxiv-jev-digest)** — 每日 arXiv 摘要：对每篇新论文，按配置的每个兴趣和每个排除条件各向 Jev 提一个 noul，保留超过阈值的论文，再交给另一个模型写摘要。它在 GitHub Actions 上定时运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · monkeypox966 · `Py` · `noul` · 调用点 [`src/arxiv_digest/clients.py`](https://github.com/monkeypox966/arxiv-jev-digest/blob/HEAD/src/arxiv_digest/clients.py)，2026-11-22 模型阅读</sub>

- **[ask-jev-ai](https://github.com/waynesutton/ask-jev-ai)** — 一面公开的墙：任何人用三到十五个词提问，由 Jev 作答。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · waynesutton · `JS` · 调用点 [`convex/lib/typesafe.ts`](https://github.com/waynesutton/ask-jev-ai/blob/HEAD/convex/lib/typesafe.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[AskAway Model](https://github.com/KeepGlide/askaway-model)** — 一个本地 MCP 服务，把 Claude Code、Claude Desktop 和 Codex 的明确选择交给 Jev：在智能体提出的方案中做一次选择，或对一批项目分类、核验、打分或排序，置信度门槛由每次查询的风险决定，并记录每次查询和回答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · KeepGlide · `TS` · `choice` · `score` · `noul` · 调用点 [`gateway/src/providers.json`](https://github.com/KeepGlide/askaway-model/blob/HEAD/gateway/src/providers.json)，2026-12-27 模型阅读</sub>

- **[astrbot_plugin_jev](https://github.com/czyczy23/astrbot_plugin_jev)** — AstrBot 群聊插件的分支，在机器人插话之前询问 System One 决策模型：是否值得开口（noul）、话题相关度（score）以及以何种方式加入（choice）。提供方设为 OpenRouter 时由 Jev 作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · czyczy23 · `Py` · `noul` · `score` · `choice` · 调用点 [`utils/systemone_judge.py`](https://github.com/czyczy23/astrbot_plugin_jev/blob/HEAD/utils/systemone_judge.py)，2026-11-20 模型阅读</sub>

- **[book-aurora](https://github.com/dani1005/book-aurora)** — Jev 几秒钟读完一整本小说，每个段落都变成一行颜色。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dani1005 · `TS` · 调用点 [`server/jev.ts`](https://github.com/dani1005/book-aurora/blob/HEAD/server/jev.ts)，2026-09-24 阅读</sub>

- **[buildornot](https://github.com/blakestone-x/buildornot)** — 一条命令告诉你某个业余项目值不值得做：在 GitHub 和 Hacker News 上搜索已有方案，询问 Jev 每个结果是否在做同一件事，并为可行性、痛点和触达打分，最后合成为 BUILD、MAYBE 或 DON'T BUILD 并附上理由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · blakestone-x · `Py` · `score` · `noul` · 调用点 [`buildornot.py`](https://github.com/blakestone-x/buildornot/blob/HEAD/buildornot.py)，2026-12-29 模型阅读</sub>

- **[Call Coach](https://github.com/byrondarlison/call-coach)** — Mac 上用于面试和需求访谈的实时清单。每段转写完成后，Jev 选出问的是清单上的哪个问题，用 noul 判断每个问题是否已被回答、某个回答是否值得追问，并察觉通话是否要结束。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · byrondarlison · `Py` · `Swift` · `noul` · `choice` · 调用点 [`callcoach/jev.py`](https://github.com/byrondarlison/call-coach/blob/HEAD/callcoach/jev.py)，2026-11-22 模型阅读</sub>

- **[Callpoint](https://github.com/rcmeadow/callpoint)** — 一个事故决策支持演示，模型负责判断、代码负责决定：Jev 针对每个加权目标给每个应对方案打分并检查硬性规则，普通代码对方案排序；每有新事实就重新提问，直到结论明确或差距过小无法决断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rcmeadow · `TS` · `score` · `noul` · 调用点 [`src/server/jev.ts`](https://github.com/rcmeadow/callpoint/blob/HEAD/src/server/jev.ts)，2026-12-08 模型阅读</sub>

- **[clarity-judge](https://github.com/TypeSafeAI/clarity-judge)** — 由 TypeSafe AI Jev 模型驱动的多维度写作质量检查器：每项检查独立命名，各自给出结论。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bunsdev · `TS` · 调用点 [`lib/jevClient.ts`](https://github.com/TypeSafeAI/clarity-judge/blob/HEAD/lib/jevClient.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[claude-jev](https://github.com/buchmark/claude-jev)** — Claude Code 插件：用 TypeSafe Jev 为审查发现、调试假设和设计方案打分，给出校准概率。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · buchmark · `TS` · 调用点 [`src/infrastructure/typesafe-jev.ts`](https://github.com/buchmark/claude-jev/blob/HEAD/src/infrastructure/typesafe-jev.ts)，2026-09-24 阅读</sub>

- **[clear-head](https://github.com/VladyslavHontar/clear-head)** — Claude Code Stop 钩子：核对 AI 助手的声明与它这轮实际读过的内容是否相符。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · vladyslavhontar · `Py` · 调用点 [`stop_verify.py`](https://github.com/VladyslavHontar/clear-head/blob/HEAD/stop_verify.py)，2026-09-22 阅读</sub>

- **[ComfyUI-Jev](https://github.com/hndrr/ComfyUI-Jev)** — ComfyUI 自定义节点：Jev Interpret 在候选里做选择、判断条件、给文本打分、从文本中挑出数值（choice、noul、score）；Jev Skill Choice 为请求挑选本地 SKILL.md 技能；结果再传给其他节点。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hndrr · `Py` · `choice` · `noul` · `score` · 调用点 [`api.py`](https://github.com/hndrr/ComfyUI-Jev/blob/HEAD/api.py)，2026-11-13 模型阅读</sub>

- **[CourtVision](https://github.com/aiden-guan/courtvision)** — 仅凭画面，在 Mac 上把单机位篮球视频转成回合、球权和技术统计；可选的 Jev 比赛语境会问打法类型（choice）、球权摘要是否清楚、某次进攻是否算精彩（noul）以及当时局面有多关键（score），用来引导解说。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aiden-guan · `Py` · `choice` · `noul` · `score` · 调用点 [`courtvision/decision/client.py`](https://github.com/aiden-guan/courtvision/blob/HEAD/courtvision/decision/client.py)，2026-11-25 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[datafusion-jev](https://github.com/hotdata-dev/datafusion-jev)** — 一个 Rust crate，为 DataFusion 56 的 SQL 增加 prompt_jev 函数：每行文本连同查询里写的问题发给 Jev，返回一个概率、列表中的一个选项或量表上的分数。批处理、重试和结果类型都由 crate 处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · hotdata-dev · `Rs` · 调用点 [`src/udf.rs`](https://github.com/hotdata-dev/datafusion-jev/blob/HEAD/src/udf.rs)，2026-12-11 模型阅读</sub>

- **[decide-mcp](https://github.com/dakdevs/decide-mcp)** — 可配置的决策 MCP server，带百分比分数与偏好画像。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · dakdevs · `TS` · 调用点 [`src/config.ts`](https://github.com/dakdevs/decide-mcp/blob/HEAD/src/config.ts)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[DeciFlow](https://github.com/call518/deciflow-ai-decision)** — 把来自本地、SSH 或 HDFS 的文本日志和对话记录变成带类型判定的 Web 应用：每个配置对每个事件提出一个分类 choice、一个 score 和一个 noul，保留证据供人复核，之后还可以运行 Python 动作。Jev 是 Laya 之外的付费引擎。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · call518 · `Py` · `choice` · `score` · `noul` · 调用点 [`deciflow/classifier.py`](https://github.com/call518/deciflow-ai-decision/blob/HEAD/deciflow/classifier.py)，2026-11-21 模型阅读</sub>

- **[Decision Lab](https://github.com/IslamBaraka90/jev-typesafe-real-financial-use-cases)** — 一个包含五十个金融演示的网站：就账本、订单、欺诈、钱包、交易和申报文件，把同样的类型化 choice、score 和 noul 发给 Jev，用已知数据给答案打分，并在日 K 线上回测 Jev 的交易决策；录制好的答案无需密钥即可重放。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · IslamBaraka90 · `JS` · `choice` · `noul` · `score` · 调用点 [`src/services/demo-runner.js`](https://github.com/IslamBaraka90/jev-typesafe-real-financial-use-cases/blob/HEAD/src/services/demo-runner.js)，2026-11-10 模型阅读</sub>

- **[decision-first](https://github.com/harrymunro/decision-first)** — 适用于 Claude Code、Codex、Cursor 等的智能体技能：当某一步工作是有界判断（分类、分诊、排序、路由、筛选、核验、把关）时，智能体先通过附带的脚本向 Jev 发送 noul、choice 或 score 问题，再考虑写正则或 LLM 提示，并记录每次尝试，无论是否采用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · harrymunro · `Py` · 调用点 [`skills/decision-first/scripts/ask.py`](https://github.com/harrymunro/decision-first/blob/HEAD/skills/decision-first/scripts/ask.py)，2026-09-22 阅读</sub>

- **[deslop](https://github.com/yoichiojima-2/deslop)** — 给网页的广告、垃圾内容、SEO 和二手内容打分。一个基于 TypeSafe Jev 的智能体技能：每页四个概率。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · yoichiojima-2 · `Py` · 调用点 [`skills/deslop/jev.py`](https://github.com/yoichiojima-2/deslop/blob/HEAD/skills/deslop/jev.py)，2026-09-24 阅读</sub>

- **[DGUI-HyperMem](https://github.com/ctaxnagomi/dgui-hypermem)** — 运行在 Cloudflare Workers 上的自托管长期记忆 MCP 服务器。Jev 给每条新记忆标注类型（choice）、判断它是否值得长期保留（noul）并给重要性打分；召回时用每个候选一个 noul 对向量和全文检索的候选重新排序，还会判断新记忆是否取代旧记忆。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ctaxnagomi · `TS` · `choice` · `noul` · `score` · 调用点 [`src/jev.ts`](https://github.com/ctaxnagomi/dgui-hypermem/blob/HEAD/src/jev.ts)，2026-11-21 模型阅读</sub>

- **[docfriction](https://github.com/cyruspastelero/docfriction)** — 一个为文档页面生成“摩擦日志”的命令行工具：逐节遍历页面，就每一节向 Jev 提一组固定的类型化问题（例如缺少前置条件、步骤不清楚），并把发现作为线索交给写作者。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cyruspastelero · `Py` · `noul` · `choice` · `score` · 调用点 [`src/docfriction/jev.py`](https://github.com/cyruspastelero/docfriction/blob/HEAD/src/docfriction/jev.py)，2026-12-16 模型阅读</sub>

- **[draftpulse](https://github.com/pbember/draftpulse)** — 实验性的 X 草稿传播度实时评分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · pekth · `TS` · 调用点 [`server/analyze.ts`](https://github.com/pbember/draftpulse/blob/HEAD/server/analyze.ts)，2026-09-22 阅读 · ⚠ `无许可证` `已归档`</sub>

- **[dsh-jev](https://github.com/noetion/dsh-jev)** — 注册 jev_ask 的 DSH 包，提供 noul、choice、score 三种答案。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · noetion · `TS` · 调用点 [`src/client.ts`](https://github.com/noetion/dsh-jev/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[dsh-jev-decide](https://github.com/nanami-0713/dsh-jev-decide)** — DSH 插件：把 Jev 注册成一个智能体工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · nanami-0713 · `JS` · 调用点 [`lib/index.js`](https://github.com/nanami-0713/dsh-jev-decide/blob/HEAD/lib/index.js)，2026-09-22 阅读</sub>

- **[dsh-jev-prune](https://github.com/yangyu666/dsh-jev-prune)** — 给 DeepSeek Harness 的 Jev 判定式上下文压缩：语义化的工具结果裁剪。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · yangyu666 · `JS` · 调用点 [`src/jev.js`](https://github.com/yangyu666/dsh-jev-prune/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[dsh-jev-verify](https://github.com/xienda/dsh-jev-verify)** — 给 DeepSeek Harness 的 Jev 决策工具与实时验证基准。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · xienda · `JS` · 调用点 [`lib/index.js`](https://github.com/xienda/dsh-jev-verify/blob/HEAD/lib/index.js)，2026-09-22 阅读</sub>

- **[Elo Jev 4 Investment Ideas](https://github.com/didierrlopes/elo-jev-4-investment-ideas)** — 一个本地循环赛工具，用来决定哪些投资想法值得进一步研究：每个想法在你设定权重的每项标准上与其他所有想法两两比较，由 Jev 在该标准上选出更强的一方，结果汇总为 Elo 排名和可展开查看的对阵矩阵。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · didierrlopes · `JS` · `choice` · 调用点 [`judge.mjs`](https://github.com/didierrlopes/elo-jev-4-investment-ideas/blob/HEAD/judge.mjs)，2026-11-29 模型阅读</sub>

- **[fast-resume-scoring](https://github.com/dphbfs/fast-resume-scoring)** — 用一次 Jev 请求为简历与职位描述的匹配程度打分：询问简历中的证据对职位每项要求的满足程度，再把答案换算成带解释的匹配分数；可作为命令行工具、供编程智能体使用的 MCP 服务器或在 Docker 中运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dphbfs · `Go` · `choice` · `score` · 调用点 [`internal/adapter/jev/client.go`](https://github.com/dphbfs/fast-resume-scoring/blob/HEAD/internal/adapter/jev/client.go)，2026-12-27 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[FeedGate](https://github.com/zsoxi/feedgate)** — 一个过滤社交信息流噪音的 Chrome 扩展：对每条帖子向 Jev 询问是否属于不受欢迎的广告、信息流垃圾、诱导互动、低信息量内容或疑似诈骗，只有超过明确阈值才可撤销地隐藏；仅仅带有推广性质不构成隐藏理由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zsoxi · `JS` · `noul` · 调用点 [`src/typesafe.js`](https://github.com/zsoxi/feedgate/blob/HEAD/src/typesafe.js)，2026-12-16 模型阅读</sub>

- **[github-issue-classification-using-jev](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev)** — 基于 Jev 的 GitHub issue 分类器。 <sub>(机翻)</sub>
  <sub>`开源项目` · kalyanm45 · `Py` · 调用点 [`src/ghtriage/adapters/typesafe.py`](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev/blob/HEAD/src/ghtriage/adapters/typesafe.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[goFate!](https://github.com/cp-yu/gofate-)** — 一款快节奏的人生模拟网页游戏，一个人约十分钟就从出生走到死亡：结果由规则、Jev 对每个事件给出的概率和骰子共同裁定，LLM 只负责撰写文字。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cp-yu · `TS` · `choice` · `score` · `noul` · 调用点 [`src/foundation/judge.ts`](https://github.com/cp-yu/gofate-/blob/HEAD/src/foundation/judge.ts)，2027-01-02 模型阅读</sub>

- **[gpt-vs-jev](https://github.com/TanayPadar/gpt-vs-jev)** — 在同一输入上对比 GPT 的生成式语言与 JEV 的结构化 Noul 决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tanaypadar · `TS` · 调用点 [`lib/jev.ts`](https://github.com/TanayPadar/gpt-vs-jev/blob/HEAD/lib/jev.ts)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[GraphPaper](https://github.com/AronAxe/GraphPaper)** — 一个本地优先的写作工作室，面向非虚构、虚构和科学书稿，把资料变成知识图谱、写作角度、大纲和草稿；可选的 Jev 问题用于引导资料挑选、图谱探索、修改检查和研究分流，并展示答案的概率分布。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · AronAxe · `Py` · `noul` · `score` · `choice` · 调用点 [`graphpaper/jev_budget.py`](https://github.com/AronAxe/GraphPaper/blob/HEAD/graphpaper/jev_budget.py)，2026-11-29 模型阅读</sub>

- **[grokbot-jev-jobs](https://github.com/mcgalleg/grokbot-jev-jobs)** — 求职流水线，用 Jev 按简历给公开职位打分：先只看标题做一次初筛，再对完整职位描述提出十四个问题（choice、score 和是否有硬性障碍的是非题），由代码合成一个分数。售前岗位会被忽略，点 Apply 按钮会把职位交给一个填表机器人。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mcgalleg · `TS` · `choice` · `score` · `noul` · 调用点 [`lib/jev/model.ts`](https://github.com/mcgalleg/grokbot-jev-jobs/blob/HEAD/lib/jev/model.ts)，2026-11-22 模型阅读 · ⚠ `无许可证`</sub>

- **[heist-one](https://github.com/AbdelStark/heist-one)** — 可观测的浏览器潜行游戏：Jev 做类型化的守卫判断，确定性代码掌管世界规则。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · abdelstark · `TS` · 调用点 [`apps/server/src/jev.ts`](https://github.com/AbdelStark/heist-one/blob/HEAD/apps/server/src/jev.ts)，2026-09-22 阅读</sub>

- **[Heliotrope](https://github.com/StellarieX/Heliotrope)** — 一个家庭用电与电动车充电调度器，在共用馈线上比较多种充电方案：配置后，Jev 会给每个保存的家庭负载分类（能否以及如何错峰、属于哪类），并为每个电器的重要程度打分，调度器据此安排。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · StellarieX · `Py` · `choice` · `score` · 调用点 [`backend/app/services/jev_client.py`](https://github.com/StellarieX/Heliotrope/blob/HEAD/backend/app/services/jev_client.py)，2026-12-12 模型阅读</sub>

- **[heyreach-jev-bot](https://github.com/matthew004-web/heyreach-jev-bot)** — HeyReach 外联助手：让 Jev 给每个 LinkedIn 潜在客户的匹配度打分（score），给首条消息的各个版本和回复概率打分，并选出最佳消息（choice）；然后把客户名单和草稿（DRAFT）活动写回 HeyReach，自己从不发送任何消息。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · matthew004-web · `Py` · `score` · `noul` · `choice` · 调用点 [`gtm_bot/jev.py`](https://github.com/matthew004-web/heyreach-jev-bot/blob/HEAD/gtm_bot/jev.py)，2026-11-14 模型阅读 · ⚠ `无许可证` `需第三方密钥`</sub>

- **[hush](https://github.com/emreozyoruk/hush)** — 不确定时保持沉默的 issue 分拣：校准过的标签，含垃圾与重复检测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · emreozyoruk · `JS` · 调用点 [`src/jev.js`](https://github.com/emreozyoruk/hush/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[instruct-jev](https://github.com/ctaxnagomi/instruct-jev)** — INSTRUCT_JEV：Jev／System One 指令语料库（choice／noul／score）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ctaxnagomi · `Py` · 调用点 [`DeckerGUI_JEV-CorpusDGUI/build_instruct_jev.py`](https://github.com/ctaxnagomi/instruct-jev/blob/HEAD/DeckerGUI_JEV-CorpusDGUI/build_instruct_jev.py)，2026-09-22 阅读</sub>

- **[Jeff](https://github.com/saembit/jeff-bot)** — 一个 Discord 机器人，每项功能都是一个 Jev 问题：/settle 从两个答案中选出更好的，/rank 按每条标准给条目打分，论坛帖子会被打上合适的标签或不打，帮助频道会判断一条消息是不是某条 FAQ 能回答的问题，桌游的神谕和赔率游戏则用 noul。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · saembit · `Py` · `choice` · `noul` · `score` · 调用点 [`src/utils/jev.py`](https://github.com/saembit/jeff-bot/blob/HEAD/src/utils/jev.py)，2026-11-24 模型阅读</sub>

- **[JEV Attack Surface Analysis](https://github.com/franciscocarloserra/jev-attack-surface-analysis)** — 在给定美元预算内绘制 Python 或 JavaScript 后端的攻击面：由 Jev 判断哪些目录是生产代码、给每个文件的暴露程度打分、判断每个函数的角色，再挑出不可信输入到达危险调用的那一行，交给智能体去核实。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · franciscocarloserra · `Py` · `noul` · `score` · `choice` · 调用点 [`attack_surface_scan.py`](https://github.com/franciscocarloserra/jev-attack-surface-analysis/blob/HEAD/attack_surface_scan.py)，2026-11-30 模型阅读</sub>

- **[Jev Benchmark](https://github.com/yididev/jev-benchmark)** — 基于评分细则的零样本分类、链式决策树执行和考试评分基准。每份文档以一个 choice 发给 Jev，criteria 是细则中各文件夹的完整描述，并与两个 Claude 模型、OpenJev 和其他开源权重决策模型比较准确率、校准和价格。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · yididev · `Py` · `choice` · 调用点 [`arms/jev.py`](https://github.com/yididev/jev-benchmark/blob/HEAD/arms/jev.py)，2026-11-18 模型阅读</sub>

- **[Jev Bookmarks](https://github.com/kitepon/jev-bookmarks)** — 一个维护小型项目级地址簿的命令行工具：Jev 用选择题从你的 Chrome 历史中挑出起始页，由浏览器智能体打开，再由 Jev 用是非题判断到达的页面是否值得保留。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kitepon · `Py` · `choice` · `noul` · 调用点 [`src/jev_bookmarks/typesafe.py`](https://github.com/kitepon/jev-bookmarks/blob/HEAD/src/jev_bookmarks/typesafe.py)，2026-12-20 模型阅读</sub>

- **[Jev eSketcher](https://github.com/faizullah9181/jev-esketcher)** — 一个生成式绘画工具：你在线稿上选中一部分，Jev 用选择题决定它采用哪套配色、哪种颜料材质和哪种处理方式，并在画面上显示概率分布，然后材质飞到画布上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · faizullah9181 · `Py` · `choice` · 调用点 [`backend/app/services/jev.py`](https://github.com/faizullah9181/jev-esketcher/blob/HEAD/backend/app/services/jev.py)，2026-12-07 模型阅读</sub>

- **[Jev Flywheel](https://github.com/AnthusAI/Jev-Flywheel)** — 一个按评分标准给文本打分的研究演示：Jev 在一次请求中回答关于每条文本的一组简单问题，一个可读的小模型把答案汇成结论；当人工判断与之不符时，循环会调整各答案的权重或提出一个新问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · AnthusAI · `Py` · `noul` · `choice` · `score` · 调用点 [`jev_flywheel/jev.py`](https://github.com/AnthusAI/Jev-Flywheel/blob/HEAD/jev_flywheel/jev.py)，2026-12-19 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jev for Google Sheets](https://github.com/Cab14bacc/jev-sheets)** — 一个 Google Sheets 插件，用公式就单元格中的文本询问 Jev：JEV_IF 和 JEV_PROB 提是非题，JEV_CHOICE 从你的类别中选一个，JEV_SCORE 把文本放到你的量表上，置信度低于你设定的值时返回 UNSURE。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · Cab14bacc · `TS` · 调用点 [`src/core/protocol.ts`](https://github.com/Cab14bacc/jev-sheets/blob/HEAD/src/core/protocol.ts)，2026-12-15 模型阅读</sub>

- **[Jev for Marketers](https://github.com/brent-phillips/jev-for-marketers)** — 一份面向营销运营决策的 Jev 实操指南，附带一个 Claude 技能和四个可修改的配方：线索分配、素材打标、回复分拣和口径检查；批处理脚本逐行读取 CSV，按每个配方向 Jev 提出选择题、评分题和是非题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · brent-phillips · `Py` · 调用点 [`jev-marketing-decisions/scripts/jev_batch.py`](https://github.com/brent-phillips/jev-for-marketers/blob/HEAD/jev-marketing-decisions/scripts/jev_batch.py)，2026-12-01 模型阅读</sub>

- **[Jev for QA / SDET demos](https://github.com/gauravkhuraana/jev-qa-demos)** — 面向测试人员的 Jev 视频演示代码，经 Vercel AI Gateway 和 AI SDK 调用：按根因（choice）、对发布的影响（score）以及重试能否通过（noul）分诊失败的 CI 测试，并用 noul 审查智能体要执行的命令、检查 RAG 回答是否有依据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · gauravkhuraana · `TS` · `choice` · `score` · `noul` · 调用点 [`src/lib/triage.ts`](https://github.com/gauravkhuraana/jev-qa-demos/blob/HEAD/src/lib/triage.ts)，2026-11-20 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Humanize Writing](https://github.com/win4r/jev-humanize-writing)** — 一个智能体写作技能加 Python 审校工具，用于轻度润色中英文文章：宿主智能体负责改写，Jev 负责诊断编辑问题、检查改写是否丢了限定条件或事实，并比较不同版本是否更清楚，关键词则由代码保护。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · win4r · `Py` · `choice` · `noul` · `score` · 调用点 [`scripts/jev_client.py`](https://github.com/win4r/jev-humanize-writing/blob/HEAD/scripts/jev_client.py)，2026-12-12 模型阅读</sub>

- **[Jev Mail (KirtanUgreja)](https://github.com/KirtanUgreja/jev-mail)** — Chrome 和 Brave 扩展，用每封邮件一次 Jev 请求来整理 Gmail：用 choice 判断类别和优先级，用 noul 判断是否重要、是否需要回复、是否未经请求、是否垃圾邮件等。它会打上 Jev 标签、可以自动归档，并按发件人清理垃圾邮件，先预览、只移到回收站、可一键撤销。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · KirtanUgreja · `JS` · `choice` · `noul` · 调用点 [`src/common/jev.js`](https://github.com/KirtanUgreja/jev-mail/blob/HEAD/src/common/jev.js)，2026-11-23 模型阅读</sub>

- **[Jev Paper Trader](https://github.com/MojoAI-King/jev-paper-trader)** — 用虚拟的 10 万美元在真实的 Polymarket 和 Kalshi 预测市场上模拟交易：Jev 对每个市场回答五道是非题（是否结算为 YES、是否为 NO、规则是否清楚、信息是否足够、结果是否已定），只有 policy.json 的每道关卡都通过才下虚拟注。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · MojoAI-King · `Py` · `noul` · 调用点 [`papertrade/judge.py`](https://github.com/MojoAI-King/jev-paper-trader/blob/HEAD/papertrade/judge.py)，2026-11-30 模型阅读 · ⚠ `无许可证` `厂商自报数据`</sub>

- **[Jev Persian Benchmark](https://github.com/armanjr/jev-persian-benchmark)** — 在 480 道自编通用波斯语题、560 道文学题和一个古典诗歌试点上，把 Jev 与开源决策模型对比的基准：以 choice、noul 和 score 提问，保存原始响应并在本地评分；Jev 在 choice 和 noul 准确率上领先。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · armanjr · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_benchmark/runner.py`](https://github.com/armanjr/jev-persian-benchmark/blob/HEAD/jev_benchmark/runner.py)，2026-11-11 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev PR Quality](https://github.com/rawtreedb/jev-pr-quality)** — 用 Jev 审查每个 pull request 的 GitHub Action：在 19 个软件质量维度上，每个维度用 noul 判断是否适用，用 score 打 1 到 10 分，再用 choice 选出最严重的缺陷；它在 PR 上发评论，任何维度低于阈值时检查失败。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rawtreedb · `JS` · `noul` · `score` · `choice` · 调用点 [`scripts/jev-review/review.mjs`](https://github.com/rawtreedb/jev-pr-quality/blob/HEAD/scripts/jev-review/review.mjs)，2026-11-10 模型阅读</sub>

- **[Jev Tweet Radar](https://github.com/ddnim/jev-tweet-radar)** — Chrome 扩展：对 X 时间线上的每条帖子调用 Jev 一次，提出一组 noul，例如按你的目标是否值得互动、是否会火、是否垃圾或 AI 写的，并把概率显示在头像旁；它可以把符合过滤条件的帖子调淡，也会给你自己的草稿和回复打分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ddnim · `JS` · `noul` · 调用点 [`background.js`](https://github.com/ddnim/jev-tweet-radar/blob/HEAD/background.js)，2026-11-22 模型阅读</sub>

- **[Jev × DimABSA](https://github.com/zhangyiqun018/jev-dimabsa)** — 只用 Jev、不生成文本也不微调的 SemEval-2026 任务 3（DimABSA）参赛系统：用 score 把每个方面词的效价和唤醒度放到 1 到 9 的刻度上，再用 choice 和 noul 抽取方面词、观点词和类别组成的三元组与四元组。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · zhangyiqun018 · `Py` · `score` · `choice` · `noul` · 调用点 [`jev/client.py`](https://github.com/zhangyiqun018/jev-dimabsa/blob/HEAD/jev/client.py)，2026-11-10 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev × FHIR Decision Layer](https://github.com/budityw23/fhir_jev)** — 一个面向 FHIR R4 临床工作流的概念验证决策层：Jev 为 Patient 和 Observation 记录的质量打分、按类型路由 FHIR Bundle，并检测印度尼西亚的法定报告传染病，返回带概率的类型化决策；所有数据均为合成数据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · budityw23 · `Py` · `choice` · `score` · `noul` · 调用点 [`src/jev_fhir/jev_client/client.py`](https://github.com/budityw23/fhir_jev/blob/HEAD/src/jev_fhir/jev_client/client.py)，2026-12-30 模型阅读</sub>

- **[jev-as-quant](https://github.com/jiayylu/jev-as-quant)** — 把类型化 System-1 决策作为量化研究栈的判断层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jiayylu · `Py` · 调用点 [`src/jevquant/engines/jev.py`](https://github.com/jiayylu/jev-as-quant/blob/HEAD/src/jevquant/engines/jev.py)，2026-09-22 阅读</sub>

- **[jev-asks-until-sure](https://github.com/mintannn/jev-asks-until-sure)** — 二十个问题猜谜：一直问下去，直到 Jev 的校准置信度越过阈值。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mintannn · `TS` · 调用点 [`lib/jev.ts`](https://github.com/mintannn/jev-asks-until-sure/blob/HEAD/lib/jev.ts)，2026-09-22 阅读</sub>

- **[jev-builder-loop](https://github.com/rainbowpuffpuff/jev-builder-loop)** — Grok 技能：把 Jev 当作构建者循环里的判断传感器（先验 × 概率 → 下一步）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · rainbowpuffpuff · `Py` · 调用点 [`scripts/loop.py`](https://github.com/rainbowpuffpuff/jev-builder-loop/blob/HEAD/scripts/loop.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-carryforward](https://github.com/dharun-cohere/jev-carryforward)** — 把上一轮会话知道的东西，对照这一轮正在做的事打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · dharundp6 · `TS` · 调用点 [`src/gateway.ts`](https://github.com/dharun-cohere/jev-carryforward/blob/HEAD/src/gateway.ts)，2026-09-22 阅读</sub>

- **[jev-certify](https://github.com/nikkoxgonzales/jev-certify)** — 给 Jev 的有限样本保证：用保形风险控制把校准概率转成可证的约束。 <sub>(机翻)</sub>
  <sub>`基准测试` · nikkoxgonzales · `Py` · 调用点 [`jev_certify/analysis.py`](https://github.com/nikkoxgonzales/jev-certify/blob/HEAD/jev_certify/analysis.py)，2026-09-22 阅读</sub>

- **[jev-compaction](https://github.com/picaye/jev-compaction)** — 从不做摘要的 Hermes 会话上下文压缩：每次工具调用都被打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · picaye · `JS` · 调用点 [`hermes-compact.mjs`](https://github.com/picaye/jev-compaction/blob/HEAD/hermes-compact.mjs)，2026-09-22 阅读</sub>

- **[jev-compare](https://github.com/sixdjango/jev-compare)** — 一个用 Jev 做 AI 图像比对的 npm 包：给定候选图和参考图，它返回 1–10 的相似度分数、两张图中以框标出的差异区域，以及每处差异的类型、所涉元素和中英文修改建议。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · sixdjango · `TS` · `score` · `choice` · `noul` · 调用点 [`src/compare.ts`](https://github.com/sixdjango/jev-compare/blob/HEAD/src/compare.ts)，2026-12-14 模型阅读</sub>

- **[jev-decision-lab](https://github.com/jlov7/jev-decision-lab)** — 一个本地实验室，观察 Jev 在真实业务场景上的判断表现。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jlov7 · `Py` · 调用点 [`jev_lab/adapters.py`](https://github.com/jlov7/jev-decision-lab/blob/HEAD/jev_lab/adapters.py)，2026-09-22 阅读</sub>

- **[jev-demos](https://github.com/DataGobes/jev-demos)** — 五个演示：Cringe-o-Meter 用八个并行判断给 LinkedIn 草稿打分；semsql 把 jev_noul、jev_choice、jev_score 做成 DuckDB 的 SQL 函数；VISUALIZE 让 Jev 判断哪种图表能回答问题；用英语句子写的 dbt 测试；以及在 Databricks 上的同类做法。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · DataGobes · `Py` · `noul` · `choice` · `score` · 调用点 [`02-semsql/src/semsql/backend.py`](https://github.com/DataGobes/jev-demos/blob/HEAD/02-semsql/src/semsql/backend.py)，2026-11-14 模型阅读</sub>

- **[jev-dsl](https://github.com/inanna-malick/jev-dsl)** — 面向智能体的 Haskell DSL：类型化数据包、类型推断，答案与问题同构。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · inanna-malick · `Hs` · 调用点 [`scripts/curate-fixtures.py`](https://github.com/inanna-malick/jev-dsl/blob/HEAD/scripts/curate-fixtures.py)，2026-09-22 阅读</sub>

- **[jev-enhanced-plugin](https://github.com/JiaWeiXie/decision-enhanced-plugin)** — 一个适用于 Codex、Claude Code 和 Oh My Pi 的智能体插件，含七个技能，每个都是代码审查、润色等现有技能再加一个来自 Jev 的类型化判断。判断仅供参考，从不批准改动或删除发现。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · JiaWeiXie · `JS` · `noul` · `choice` · `score` · 调用点 [`src/jev.mjs`](https://github.com/JiaWeiXie/decision-enhanced-plugin/blob/HEAD/src/jev.mjs)，2026-12-14 模型阅读</sub>

- **[jev-gates](https://github.com/rashedInt32/jev-gates)** — 给 Claude Code 的六道校准闸门：规则、范围、意图、完成度等。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · rashedint32 · `JS` · 调用点 [`lib/jev.mjs`](https://github.com/rashedInt32/jev-gates/blob/HEAD/lib/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-hooks](https://github.com/microchipgnu/jev-hooks)** — 把类型化 Jev 判断组合成 React 与后端程序里的响应式语义状态。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · microchipgnu · `TS` · 调用点 [`src/adapters/typesafe.ts`](https://github.com/microchipgnu/jev-hooks/blob/HEAD/src/adapters/typesafe.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-humanizer](https://github.com/snjrusmn/jev-humanizer)** — 一个给 Claude Code、Codex 等 AI 智能体用的去“AI 腔”技能：不让模型自己找套话，而是由审查脚本就每段文字向 Jev 提是非题，例如是否有官腔、陈词滥调或虚假强调，再由智能体改写 Jev 标出的部分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · snjrusmn · `Py` · `noul` · 调用点 [`jev_humanizer/audit.py`](https://github.com/snjrusmn/jev-humanizer/blob/HEAD/jev_humanizer/audit.py)，2026-12-12 模型阅读</sub>

- **[jev-imdb-benchmark](https://github.com/rahulbansalc6414/jev-imdb-benchmark)** — 让 Jev 处理 5,000 条 IMDB 影评，在一次调用中提三个问题：影评的情感倾向、是否含剧透以及写得好不好，并报告准确率、校准度、延迟和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · rahulbansalc6414 · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_analyzer.py`](https://github.com/rahulbansalc6414/jev-imdb-benchmark/blob/HEAD/jev_analyzer.py)，2026-12-20 模型阅读</sub>

- **[jev-judgment](https://github.com/HyunjunJeon/jev-judgment)** — Agent 技能：把编程智能体的封闭式判断交给 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hyunjunjeon · `Py` · 调用点 [`skills/jev-judgment/scripts/jev.py`](https://github.com/HyunjunJeon/jev-judgment/blob/HEAD/skills/jev-judgment/scripts/jev.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-llm-router-benchmark](https://github.com/erendikmenn/jev-llm-router-benchmark)** — 以基准驱动的 Jev 路由器与评判者，服务于成本可控的 LLM 编程流程。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · erendikmenn · `Py` · 调用点 [`src/jev_router/providers/review.py`](https://github.com/erendikmenn/jev-llm-router-benchmark/blob/HEAD/src/jev_router/providers/review.py)，2026-09-22 阅读</sub>

- **[jev-mcp](https://github.com/codaaiteam/jev-mcp)** — 为 Claude Code、Codex、Cursor 和 Pi 智能体提供 Jev 工具的 MCP 服务器：分类（choice）、按智能体定义的刻度打分、判断是或否（noul），并在执行 shell 命令或编辑文件之前把关，给出风险分数、是否触及生产或数据的 noul，以及允许、确认或阻止的 choice。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · codaaiteam · `JS` · `choice` · `score` · `noul` · 调用点 [`src/index.js`](https://github.com/codaaiteam/jev-mcp/blob/HEAD/src/index.js)，2026-11-20 模型阅读</sub>

- **[jev-mcp-server](https://github.com/wangkuangkuang/jev-mcp-server)** — Jev 的 MCP server：提供官方三种问题类型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · wangkuangkuang · `Py` · 调用点 [`src/jev_mcp_server/config.py`](https://github.com/wangkuangkuang/jev-mcp-server/blob/HEAD/src/jev_mcp_server/config.py)，2026-09-22 阅读</sub>

- **[jev-mode](https://github.com/ddfeyes/jev-mode)** — 编程智能体总在不难的决策上烧上下文 —— 分拣 400 条工单之类的活儿不该这么贵。 <sub>(机翻)</sub>
  <sub>`开源项目` · ddfeyes · `Py` · 调用点 [`src/jev_mode/client.py`](https://github.com/ddfeyes/jev-mode/blob/HEAD/src/jev_mode/client.py)，2026-09-22 阅读</sub>

- **[jev-model-router](https://github.com/lucianfialho/jev-model-router)** — 用 Jev 做成本优化的 OpenRouter 模型路由，带实时全目录。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lucianfialho · `Py` · 调用点 [`src/model_router/classifier.py`](https://github.com/lucianfialho/jev-model-router/blob/HEAD/src/model_router/classifier.py)，2026-09-22 阅读</sub>

- **[jev-ood-calibration](https://github.com/scienthoon/jev-ood-calibration)** — 在一个它不可能见过的任务上做独立校准测试：900 条规则生成的支持工单。 <sub>(机翻)</sub>
  <sub>`基准测试` · scienthoon · `Py` · 调用点 [`scripts/jev_eval.mjs`](https://github.com/scienthoon/jev-ood-calibration/blob/HEAD/scripts/jev_eval.mjs)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-orderby-bench](https://github.com/yodablocks/jev-orderby-bench)** — 按 Jev 概率做 ORDER BY 能否给出站得住脚的排序？独立的排序、校准与不变量实测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · yodablocks · `Py` · 调用点 [`harness/client.py`](https://github.com/yodablocks/jev-orderby-bench/blob/HEAD/harness/client.py)，2026-09-22 阅读</sub>

- **[jev-packs](https://github.com/dtduc-git/jev-packs)** — 证据门控的 Jev 问题包注册表：精选问题、黄金样例与实测证据。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dtduc-git · `Py` · 调用点 [`scripts/refresh.py`](https://github.com/dtduc-git/jev-packs/blob/HEAD/scripts/refresh.py)，2026-09-22 阅读</sub>

- **[jev-paper-judge](https://github.com/JacobLinCool/jev-paper-judge)** — 几秒内给出论文反馈。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jacoblincool · `TS` · 调用点 [`scripts/lib/typesafe.mjs`](https://github.com/JacobLinCool/jev-paper-judge/blob/HEAD/scripts/lib/typesafe.mjs)，2026-09-22 阅读</sub>

- **[jev-riffs](https://github.com/hazlema/jev-riffs)** — 音乐模式提取工具：代码把 MIDI 旋律转成半音音程并挖出重复片段，然后用一次批量请求让 Jev 给每个候选作为动机的重要性打分（每个候选一个 score）。网页界面绘制钢琴卷帘并播放每个动机。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hazlema · `TS` · `score` · 调用点 [`src/rip.ts`](https://github.com/hazlema/jev-riffs/blob/HEAD/src/rip.ts)，2026-11-16 模型阅读</sub>

- **[jev-rl](https://github.com/Bring-AI/jev-rl)** — JEV 强化学习：用 JEV 提供的奖励训练四款经典游戏，附可复现实验与检查点。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bring-ai · `Py` · 调用点 [`src/jev_reward/judges.py`](https://github.com/Bring-AI/jev-rl/blob/HEAD/src/jev_reward/judges.py)，2026-09-24 阅读</sub>

- **[jev-score](https://github.com/a-Fig/jev-score)** — 由 Jev 驱动的本地优先文档评估工作区。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · a-fig · `JS` · 调用点 [`src/jev.mjs`](https://github.com/a-Fig/jev-score/blob/HEAD/src/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-seo](https://github.com/DeployMates/jev-seo)** — 审计企业网站的 SEO 与 AI 搜索引擎可见性。确定性爬虫先测量每个页面，然后用一次请求把一批狭窄的类型化问题发给 Jev，答案以概率形式呈现在看板上。 <sub>(机翻)</sub>
  <sub>`开源项目` · vakandi · `TS` · `choice` · `score` · `noul` · 调用点 [`server/src/jevClient.ts`](https://github.com/DeployMates/jev-seo/blob/HEAD/server/src/jevClient.ts)，2026-09-30 阅读 · ⚠ `代码未实测` `无许可证` `疑似 AI 生成` `作者自荐`</sub>

- **[jev-shadcn-lint-eval](https://github.com/blas0/jev-shadcn-lint-eval)** — 给某 lint 工具做的二次评估：用 Jev 评判 linter 的判断。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · blas0 · `JS` · 调用点 [`run-rule-cases.mjs`](https://github.com/blas0/jev-shadcn-lint-eval/blob/HEAD/run-rule-cases.mjs)，2026-09-22 阅读</sub>

- **[jev-skill-gate](https://github.com/ShivamPansuriya/jev-skill-gate)** — 用 Jev 把 Claude Code 的技能清单削减约 75%：给每个已安装技能打相关性分，其余隐藏。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · shivampansuriya · `JS` · 调用点 [`src/providers/typesafe.mjs`](https://github.com/ShivamPansuriya/jev-skill-gate/blob/HEAD/src/providers/typesafe.mjs)，2026-09-24 阅读</sub>

- **[jev-songwriter](https://github.com/beingcognitive/jev-songwriter)** — 一个一个音符都写不出的决策模型却写出了歌：代码负责计算，Jev 负责评判。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · beingcognitive · `JS` · 调用点 [`lib/jev.js`](https://github.com/beingcognitive/jev-songwriter/blob/HEAD/lib/jev.js)，2026-09-22 阅读</sub>

- **[Jev-test](https://github.com/WeSecureYou/Jev-test)** — 一个 CLI 与 REST API：让 Jev 评估某个职业受 AI 裁员冲击的程度、未来走向、对人类问责的需要以及整体韧性。 <sub>(机翻)</sub>
  <sub>`开源项目` · wesecureyou · `TS` · 调用点 [`src/services/jevClient.ts`](https://github.com/WeSecureYou/Jev-test/blob/HEAD/src/services/jevClient.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-trace-classifier](https://github.com/sypherin/jev-trace-classifier)** — 把 Jev 的 noul 原语应用到一个共谋语料库上。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · sypherin · `Py` · 调用点 [`jev_client.py`](https://github.com/sypherin/jev-trace-classifier/blob/HEAD/jev_client.py)，2026-09-22 阅读</sub>

- **[jev-ui](https://github.com/etweisberg/jev-ui)** — React 组件：由决策模型决定渲染哪个组件、列表如何排序、是否展示。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · etweisberg · `TS` · 调用点 [`packages/jev-ui/src/transport/live.ts`](https://github.com/etweisberg/jev-ui/blob/HEAD/packages/jev-ui/src/transport/live.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-wingman](https://github.com/1104480426-hash/jev-wingman)** — 基于 Jev 的聊天决策辅助，不挑 App（QQ／微信／飞书皆可），端上返回类型化判断。 <sub>(机翻)</sub>
  <sub>`开源项目` · 1104480426-hash · `Java` · 调用点 [`app/src/ai/jev/assist/Prefs.java`](https://github.com/1104480426-hash/jev-wingman/blob/HEAD/app/src/ai/jev/assist/Prefs.java)，2026-09-22 阅读</sub>

- **[jev-workbench](https://github.com/molis-ai/jev-workbench)** — 在 Jev 之上构建带版本的判断函数，之后反复调用同一个已发布版本。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · molis-ai · `TS` · 调用点 [`apps/server/src/provider.ts`](https://github.com/molis-ai/jev-workbench/blob/HEAD/apps/server/src/provider.ts)，2026-09-22 阅读</sub>

- **[jev-wrapped](https://github.com/gaborishka/jev-wrapped)** — Telegram 频道年度透视：Jev 评判一年的帖子，生成一张卡片，跑在一个 Cloudflare Worker 上。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gaborishka · `JS` · 调用点 [`shared/jev.js`](https://github.com/gaborishka/jev-wrapped/blob/HEAD/shared/jev.js)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-yt-time-saver](https://github.com/jaibhasin/jev-yt-time-saver)** — Chrome 扩展：用 Jev 遮住让人分心的 YouTube 视频，想看随时可展开。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jaibhasin · `JS` · 调用点 [`background/background.js`](https://github.com/jaibhasin/jev-yt-time-saver/blob/HEAD/background/background.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jevaluate](https://github.com/ElshinQ/jevaluate)** — 先评估再信任：实战笔记、可运行脚本与一个 agent 技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · elshinq · `JS` · 调用点 [`scripts/jev.mjs`](https://github.com/ElshinQ/jevaluate/blob/HEAD/scripts/jev.mjs)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jevalyzer](https://github.com/killerz3/jevalyzer)** — 给你磁盘上已有的编码智能体会话打分（Claude Code、Codex CLI、opencode、Gemini CLI、Antigravity）。每轮对话连同 7 个或 21 个问题（score、choice 和是非题）发给 Jev，答案汇总成报告，列出出错之处和你实际更偏好的模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · killerz3 · `TS` · `choice` · `score` · `noul` · 调用点 [`src/core/evaluate.ts`](https://github.com/killerz3/jevalyzer/blob/HEAD/src/core/evaluate.ts)，2026-11-17 模型阅读</sub>

- **[jevbus](https://github.com/zkjoie/jevbus)** — 一个流式事件总线：路由、订阅与消费都由概率决策决定。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zkjoie · `Rs` · 调用点 [`src/jev/http.rs`](https://github.com/zkjoie/jevbus/blob/HEAD/src/jev/http.rs)，2026-09-22 阅读</sub>

- **[jevchik](https://github.com/smixs/jevchik)** — Telegram 群机器人，针对每条消息询问 Jev：0 到 4 的有用度评分（score）计入成员的 karma；四个垃圾信息 noul 和一个资料推广 noul 用来筛查新成员；粗鲁与否的 noul、语气 choice，以及是否回答、提问、致谢、刷屏的 noul 决定它的回复和管理动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · smixs · `TS` · `noul` · `score` · `choice` · 调用点 [`src/adapters/jev.ts`](https://github.com/smixs/jevchik/blob/HEAD/src/adapters/jev.ts)，2026-11-14 模型阅读</sub>

- **[jevmetrics](https://github.com/ishantanu/jevmetrics)** — 一个实验性的 OpenTelemetry Collector 指标处理器：根据元数据让 Jev 判断每个指标在运维上的价值，再由确定性策略决定保留哪些。 <sub>(机翻)</sub>
  <sub>`开源项目` · ishantanu · `Go` · 调用点 [`internal/evaluator/jev.go`](https://github.com/ishantanu/jevmetrics/blob/HEAD/internal/evaluator/jev.go)，2026-09-24 阅读</sub>

- **[jevmoji](https://github.com/cheeaun/jevmoji)** — 输入任意内容，得到由 Jev 打分（0–3）的相关表情符号。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cheeaun · `JS` · 调用点 [`js/jev-chunked.js`](https://github.com/cheeaun/jevmoji/blob/HEAD/js/jev-chunked.js)，2026-09-24 阅读</sub>

- **[JevPromptCoach](https://github.com/CrowdLinker/JevPromptCoach)** — 给你向编码智能体提问的方式打分，并显示你的习惯是否在进步的 Claude Code 插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · crowdlinker · `TS` · 调用点 [`src/jev.ts`](https://github.com/CrowdLinker/JevPromptCoach/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[jevriel](https://github.com/thehan-co/jevriel)** — 给你的 AI 装上 JEV 的翅膀：用于构建与升级的技能与插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · thehan-co · `JS` · 调用点 [`vendor/typesafe-as-a-judge/judge.mjs`](https://github.com/thehan-co/jevriel/blob/HEAD/vendor/typesafe-as-a-judge/judge.mjs)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[jevseek](https://github.com/morcoan/JMP)** — 本地编程工作区：由 Jev 路由动作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · morcoan · `Py` · 调用点 [`benchmarks/compare_deliberation.py`](https://github.com/morcoan/JMP/blob/HEAD/benchmarks/compare_deliberation.py)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[jevshield](https://github.com/lgy1027/jevshield)** — 亚 100 毫秒的智能体工具调用安全闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lgy1027 · `Py` · 调用点 [`jevshield/client.py`](https://github.com/lgy1027/jevshield/blob/HEAD/jevshield/client.py)，2026-09-22 阅读</sub>

- **[jevslop](https://github.com/TKY-27/JevSlop)** — 用 Jev 判定 note 文章是否为 AI 水文的站点。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tky-27 · `TS` · 调用点 [`lib/jev.ts`](https://github.com/TKY-27/JevSlop/blob/HEAD/lib/jev.ts)，2026-09-22 阅读</sub>

- **[jevtest](https://github.com/joshhu/jevtest)** — 情绪测谎器：嘴上说「好」，心里真的好吗？用 Jev 实时判断并与普通 LLM 对照。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · joshhu · `TS` · 调用点 [`main.py`](https://github.com/joshhu/jevtest/blob/HEAD/main.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[JevTools](https://github.com/RileyCarney/JevTools)** — Jev 的本地仪表盘和命令行演示：用六个问题（score、noul 和一个 choice）并行评估一条商品评论并汇总成综合分，对话题分类（choice），还能运行自定义决定；每个请求和答案都记录到本地 SQLite 文件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · RileyCarney · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_demo.py`](https://github.com/RileyCarney/JevTools/blob/HEAD/jev_demo.py)，2026-11-13 模型阅读</sub>

- **[judge_rails](https://github.com/just-the-v/judge_rails)** — 一个 Ruby gem，把判断模型对文本的回答变成普通的 ActiveRecord 属性：你在模型上声明类型化问题，它去问 Jev，并把概率存成一列，可建索引、排序、分页，并会自动保持更新。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · just-the-v · `Rb` · 调用点 [`lib/judge/configuration.rb`](https://github.com/just-the-v/judge_rails/blob/HEAD/lib/judge/configuration.rb)，2026-12-14 模型阅读</sub>

- **[judgekit](https://github.com/lexingtonhibiki/judgekit)** — Python 库和命令行工具：用一个 YAML 任务（classify、route、score 或 verify）先跑免费的本地关键词规则，再交给模型。它的 TypeSafe 提供方对每条输入只问 Jev 一个问题：在任务标签里做 choice、按刻度给 score，或者为 verify 问一个 noul。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lexingtonhibiki · `Py` · `choice` · `score` · `noul` · 调用点 [`judgekit/providers/typesafe.py`](https://github.com/lexingtonhibiki/judgekit/blob/HEAD/judgekit/providers/typesafe.py)，2026-11-15 模型阅读</sub>

- **[judging-with-typesafe](https://github.com/carlsonchik/judging-with-typesafe)** — 给 Letta 智能体的技能：通过 System One 按给定标准做判断（俄语）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · carlsonchik · `Py` · 调用点 [`skills/judging-with-typesafe/scripts/typesafe.py`](https://github.com/carlsonchik/judging-with-typesafe/blob/HEAD/skills/judging-with-typesafe/scripts/typesafe.py)，2026-09-22 阅读</sub>

- **[leanest](https://github.com/baronunread/leanest)** — 本地优先的测试选择器：用 Jev 判断哪些测试受某次变更影响。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · baronunread · `TS` · 调用点 [`packages/judge/src/providers/jev.ts`](https://github.com/baronunread/leanest/blob/HEAD/packages/judge/src/providers/jev.ts)，2026-09-22 阅读</sub>

- **[LGTM](https://github.com/Temikus/lgtm)** — 一个用 Jev 给 pull request 打分的 CLI 和 GitHub Action：它就 PR 提类型化问题，例如 diff 是否与描述一致、是否超出范围、有无恶意和安全错误、是否有测试，再把答案变成结论，不写评论也不合并。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · Temikus · `Go` · `noul` · `score` · `choice` · 调用点 [`internal/jev/client.go`](https://github.com/Temikus/lgtm/blob/HEAD/internal/jev/client.go)，2026-12-12 模型阅读</sub>

- **[limpet](https://github.com/noplan-inc/limpet)** — 一个 Stop 钩子，阻止编程智能体过早收工 —— 用大白话写规则，由 Jev 裁定。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · noplan-inc · `Py` · 调用点 [`limpet.py`](https://github.com/noplan-inc/limpet/blob/HEAD/limpet.py)，2026-09-22 阅读</sub>

- **[LinkScout](https://github.com/ianTPE/linkscout)** — 一个浏览器扩展加 Cloudflare Worker，在点击前为搜索结果页上的链接打分：Jev 评估每个页面的相关性和深度、标记 SEO 垃圾内容、选出类别并找出关键段落，以徽章形式显示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ianTPE · `TS` · `choice` · `score` · `noul` · 调用点 [`worker/src/judge.ts`](https://github.com/ianTPE/linkscout/blob/HEAD/worker/src/judge.ts)，2027-01-02 模型阅读</sub>

- **[llama-index-jev](https://github.com/WiktorB2004/llama-index-jev)** — 由 Jev 驱动的 LlamaIndex 重排器与路由器 —— 类型化的分数与选择，比 LLM-as-judge 便宜。 <sub>(机翻)</sub>
  <sub>`开源项目` · wiktorb2004 · `Py` · 调用点 [`packages/llama-index-postprocessor-jev/llama_index/postprocessor/jev/openrouter.py`](https://github.com/WiktorB2004/llama-index-jev/blob/HEAD/packages/llama-index-postprocessor-jev/llama_index/postprocessor/jev/openrouter.py)，2026-09-22 阅读</sub>

- **[luce](https://github.com/scienthoon/luce)** — Luce：一份校准决策模型的配方 —— 输入一句任务描述，产出一个小模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · scienthoon · `Py` · 调用点 [`scripts/jev_eval.mjs`](https://github.com/scienthoon/luce/blob/HEAD/scripts/jev_eval.mjs)，2026-09-22 阅读</sub>

- **[mcts-agent](https://github.com/lhemerly/mcts-agent)** — 用 System One 原语做判别式蒙特卡洛树搜索。 <sub>(机翻)</sub>
  <sub>`开源项目` · lhemerly · `Py` · 调用点 [`agent/system_one.py`](https://github.com/lhemerly/mcts-agent/blob/HEAD/agent/system_one.py)，2026-09-22 阅读</sub>

- **[Morning AI Brief (You.com and Jev for n8n)](https://github.com/youdotcom-oss/n8n-ai-brief-workflow)** — 一个 n8n 工作流，每个工作日向 Slack 发送 AI 新闻简报：You.com 搜索最新报道并撰写带引用的简报，Jev 对每篇文章做判断（是否报道了新进展、是否切题、团队应有多关注），决定发布哪些内容。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · youdotcom-oss · `Py` · `noul` · `score` · 调用点 [`workflow.json`](https://github.com/youdotcom-oss/n8n-ai-brief-workflow/blob/HEAD/workflow.json)，2026-12-16 模型阅读</sub>

- **[n8n-nodes-jev-classification](https://github.com/khmuhtadin/n8n-nodes-jev-classification)** — Jev 的 n8n 社区节点：带校准概率的文本分类、打分与检查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · khmuhtadin · `TS` · 调用点 [`nodes/JevClassification/JevClassification.node.ts`](https://github.com/khmuhtadin/n8n-nodes-jev-classification/blob/HEAD/nodes/JevClassification/JevClassification.node.ts)，2026-09-22 阅读</sub>

- **[n8n-nodes-typesafe-ai](https://github.com/DomMonte/n8n-nodes-typesafe-ai)** — 面向 System One API 的 n8n 社区节点：类型化的是非、选择与打分问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dommonte · `TS` · 调用点 [`nodes/TypeSafeAi/constants.ts`](https://github.com/DomMonte/n8n-nodes-typesafe-ai/blob/HEAD/nodes/TypeSafeAi/constants.ts)，2026-09-22 阅读</sub>

- **[NYC 311 JEV Heatmaps](https://github.com/Jev-Engineering/jev-311-heatmap)** — 研究演示：让 Jev 判断纽约 311 投诉描述——若情况属实，其潜在影响有多大（score）、是否构成可信的安全隐患（noul）以及属于哪类问题（choice），再把缓存的答案画到 500 米网格的地图上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · CompleteTech-LLC-AI-Research · `Py` · `score` · `noul` · `choice` · 调用点 [`generate_heatmap.py`](https://github.com/Jev-Engineering/jev-311-heatmap/blob/HEAD/generate_heatmap.py)，2026-11-20 模型阅读</sub>

- **[omp-jevens-classifier](https://github.com/STRML/omp-jevens-classifier)** — 给 OMP 的模型裁决式权限闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · strml · `TS` · 调用点 [`jev.ts`](https://github.com/STRML/omp-jevens-classifier/blob/HEAD/jev.ts)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[OneClip](https://github.com/janmm97/oneclip)** — 一个开源视频剪辑工具，把长视频、播客和直播剪成带字幕的短片：Jev 根据转录稿为候选片段的开头吸引力打分，从而排出值得剪辑的精彩片段。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · janmm97 · `TS` · `choice` · `score` · `noul` · 调用点 [`packages/core/src/one/client.ts`](https://github.com/janmm97/oneclip/blob/HEAD/packages/core/src/one/client.ts)，2027-01-01 模型阅读</sub>

- **[openevals](https://github.com/memovai/openevals)** — 面向智能体的在线评估：用 Jev 问题给生产流量中的每条轨迹、每次工具调用或 LLM 步骤打分，例如这一步是否取得进展、是否偏离任务，并把分数写回 Langfuse。不确定的答案可交给 Claude 复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · memovai · `TS` · `noul` · `score` · `choice` · 调用点 [`src/eval/jev.ts`](https://github.com/memovai/openevals/blob/HEAD/src/eval/jev.ts)，2026-12-19 模型阅读</sub>

- **[padflow-jev-evals](https://github.com/zsavage8/padflow-jev-evals)** — 来自某土地开发 SaaS 的类型化决策基准：schema、匿名标注数据与运行器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · zsavage8 · `Py` · 调用点 [`scripts/run_baseline.py`](https://github.com/zsavage8/padflow-jev-evals/blob/HEAD/scripts/run_baseline.py)，2026-09-22 阅读</sub>

- **[pagegrade](https://github.com/kitze/pagegrade)** — 给页面各区块的清晰度、文案与页面 SEO 打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kitze · `TS` · 调用点 [`lib/jev.ts`](https://github.com/kitze/pagegrade/blob/HEAD/lib/jev.ts)，2026-09-22 阅读</sub>

- **[Photo Ferret](https://github.com/jonessteven/photo-ferret)** — 照片图库，筛选条件来自 Jev：每上传一张照片，它在一次请求里问 Jev 画面中天空、水或雪占多少、有多壮观或多荒野（score），是否有人、野生动物或鸟（noul），主体是什么（choice），另外还有一个质量分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jonessteven · `TS` · `score` · `noul` · `choice` · 调用点 [`server/jev.ts`](https://github.com/jonessteven/photo-ferret/blob/HEAD/server/jev.ts)，2026-11-16 模型阅读</sub>

- **[pi-jev-permit](https://github.com/kurihada/pi-jev-permit)** — 给 Pi 编程智能体的 Jev 权限闸门：审判每一次 bash 与写入。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kurihada · `TS` · 调用点 [`src/jev.ts`](https://github.com/kurihada/pi-jev-permit/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[pi-typesafe-jev](https://github.com/legacybridge-tech/pi-typesafe-jev)** — 一个 pi 扩展，把 Jev 判断暴露成五个 pi 工具，让模型能做狭义的语义判断。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · legacybridge-tech · `TS` · 调用点 [`src/client.ts`](https://github.com/legacybridge-tech/pi-typesafe-jev/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[pytest-jev](https://github.com/allebee/pytest-jev)** — 给 pytest 的语义断言：测试 LLM 应用输出的含义，由 Jev 判定。 <sub>(机翻)</sub>
  <sub>`插件` · allebee · `Py` · 调用点 [`src/pytest_jev/judge.py`](https://github.com/allebee/pytest-jev/blob/HEAD/src/pytest_jev/judge.py)，2026-09-22 阅读</sub>

- **[qwen-rlcd](https://github.com/shamazharikh/qwen-rlcd)** — 基于 Qwen3.5-0.8B 的 Jev 风格校准决策模型（Choice／Score／Noul）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · shamazharikh · `Py` · 引用文件 [`scripts/bench_fork.py`](https://github.com/shamazharikh/qwen-rlcd/blob/HEAD/scripts/bench_fork.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[rubikjev](https://github.com/0xtrou/rubikjev)** — 用魔方谜题挑战 Jev 的智力。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0xtrou · `TS` · 调用点 [`src/server/jev-engine.ts`](https://github.com/0xtrou/rubikjev/blob/HEAD/src/server/jev-engine.ts)，2026-09-22 阅读 · ⚠ `无许可证` `已归档`</sub>

- **[s1-rs](https://github.com/AbdelStark/s1-rs)** — Rust 的类型化 System One 层（Choice／Score／Noul）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · abdelstark · `Rs` · 调用点 [`crates/s1/src/typesafe_rs.rs`](https://github.com/AbdelStark/s1-rs/blob/HEAD/crates/s1/src/typesafe_rs.rs)，2026-09-22 阅读</sub>

- **[s1s](https://github.com/cpaczek/s1s)** — System One 搜索：用类型化判断与仓库证据导航与追踪代码。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cpaczek · `TS` · 调用点 [`src/client.ts`](https://github.com/cpaczek/s1s/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[Sael](https://github.com/cipherTing/sael)** — 部署在 OpenAI 和 Anthropic 格式 AI 服务前面的文本审查网关：Jev 针对每一轮用户输入回答一组 noul 和 score，网关按你在控制台设置的规则和阈值拦截或记录，其余请求原样转发。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cipherTing · `Go` · `noul` · `score` · 调用点 [`cli/internal/questions/moderation.go`](https://github.com/cipherTing/sael/blob/HEAD/cli/internal/questions/moderation.go)，2026-11-11 模型阅读</sub>

- **[shady-town](https://github.com/tpaulshippy/shady-town)** — Shady Town：客厅电视上的社交推理派对游戏，由 Jev 主持。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tpaulshippy · `Rb` · 调用点 [`lib/shady_town/evaluator.rb`](https://github.com/tpaulshippy/shady-town/blob/HEAD/lib/shady_town/evaluator.rb)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[SignalLens](https://github.com/xinian5216/chat-signal-analyzer)** — 一个本地优先的工具，分析聊天记录中可观察的情绪、对话和关系信号：脱敏后询问 Jev 每个消息窗口的情绪和意图，并为热情、投入、特殊关注和证据强度打分，再用固定公式汇总成关系画像。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · xinian5216 · `Py` · `choice` · `score` · 调用点 [`analyzer.py`](https://github.com/xinian5216/chat-signal-analyzer/blob/HEAD/analyzer.py)，2026-12-27 模型阅读</sub>

- **[Skillfeed](https://github.com/iikareem/skillfeed)** — 按你的技能排序的技术阅读信息流：它从 Hacker News、Dev.to、Hashnode 和 Lobsters 拉取当天的文章，对每篇文章向 Jev 提一个 score 问题（从差到优），看它与你对自己所知领域的简短描述有多匹配，再按分数排序。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · iikareem · `TS` · `score` · 调用点 [`src/evaluation/providers/vercel-gateway.ts`](https://github.com/iikareem/skillfeed/blob/HEAD/src/evaluation/providers/vercel-gateway.ts)，2026-11-23 模型阅读</sub>

- **[Slop Mop](https://github.com/tomfrazier/slopmop)** — LinkedIn 浏览器扩展，它的服务器就每条帖子问 Jev 十二个问题：九个“水文”迹象和两个反向迹象（个人语气、有用程度）用 score，另加一个“是否像模型起草”的问题。答案和互动数据合成一个分数，用来折叠或标出帖子。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tomfrazier · `TS` · `score` · `noul` · 调用点 [`slopmop-server/src/jevRequest.ts`](https://github.com/tomfrazier/slopmop/blob/HEAD/slopmop-server/src/jevRequest.ts)，2026-11-15 模型阅读</sub>

- **[sloppy-jevs-extension](https://github.com/neddes/sloppy-jevs-extension)** — 开源 Chrome 扩展：用 Jev 过滤 AI 生成的文字与广告。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · neddes · `JS` · 调用点 [`background.js`](https://github.com/neddes/sloppy-jevs-extension/blob/HEAD/background.js)，2026-09-22 阅读</sub>

- **[Smart Actions for Eidos](https://github.com/eidos-space/eidos-smart-actions-plugin)** — 一个 Eidos 插件，用于对表格行执行可复用的操作：你选择输入字段、定义规则并指定输出字段，Jev 对请求分类、标记紧急程度并给反馈打分，把答案写回 .eidos 文件。也可让对话模型起草操作供你审阅。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · eidos-space · `TS` · `choice` · `noul` · `score` · 调用点 [`src/core.ts`](https://github.com/eidos-space/eidos-smart-actions-plugin/blob/HEAD/src/core.ts)，2026-12-20 模型阅读</sub>

- **[system-one-gemma](https://github.com/akash-kamat/system-one-gemma)** — 开源的 Jev 式 System One 决策模型：Gemma 3 270M 加一个打分头。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · akash-kamat · `Py` · 引用文件 [`system_one.py`](https://github.com/akash-kamat/system-one-gemma/blob/HEAD/system_one.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[tenbin](https://github.com/simota/tenbin)** — MCP server 兼 agent 技能：把一个判断分解成多个类型化问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · simota · `TS` · 调用点 [`skills/tenbin/scripts/evaluate.py`](https://github.com/simota/tenbin/blob/HEAD/skills/tenbin/scripts/evaluate.py)，2026-09-22 阅读</sub>

- **[trading-bot-jev](https://github.com/Spykoninho/trading-bot-jev)** — 加密货币趋势跟随交易机器人，默认纸面交易，让 Jev 阅读每条新闻：主要涉及哪个资产（choice）、预期价格影响（score）、是否重要、是否为不利的监管行动（noul），外加针对各新闻源的问题。代码再把这些答案变成一个小幅偏置和买入否决。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Spykoninho · `TS` · `choice` · `score` · `noul` · 调用点 [`src/brain.ts`](https://github.com/Spykoninho/trading-bot-jev/blob/HEAD/src/brain.ts)，2026-11-18 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[transcript-scorecard](https://github.com/brandonbryant12/transcript-scorecard)** — 实时客服通话评分演示。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · brandonbryant12 · `TS` · 调用点 [`apps/api/src/decisions/adapters/jev.adapter.ts`](https://github.com/brandonbryant12/transcript-scorecard/blob/HEAD/apps/api/src/decisions/adapters/jev.adapter.ts)，2026-11-19 模型阅读 · ⚠ `无许可证`</sub>

- **[tripwire](https://github.com/noelzappy/tripwire)** — 在用户看到之前先审判每一条 LLM 响应。提供 AI SDK middleware 与 OpenAI 兼容代理。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · noelzappy · `TS` · 调用点 [`src/judge/jev.ts`](https://github.com/noelzappy/tripwire/blob/HEAD/src/judge/jev.ts)，2026-09-22 阅读</sub>

- **[typed-decisions](https://github.com/mithril-lang/typed-decisions)** — Jev 形状的类型化决策模型：状态加问题进，校准概率出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kotoba-lang · `Py` · 调用点 [`src/typed_decisions/jev_holes.py`](https://github.com/mithril-lang/typed-decisions/blob/HEAD/src/typed_decisions/jev_holes.py)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[typesafe-as-a-judge](https://github.com/E-FL/typesafe-as-a-judge)** — 给 Codex 与 Claude Code 的非官方社区 MCP 插件，用 Jev 做有界路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · e-fl · `JS` · 调用点 [`server/judge.mjs`](https://github.com/E-FL/typesafe-as-a-judge/blob/HEAD/server/judge.mjs)，2026-09-22 阅读</sub>

- **[typesafe-cli](https://github.com/y0usaf/typesafe-cli)** — 在 shell 里向 Jev 提类型化问题：noul、choice、score 都以数字返回，而不是散文。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · y0usaf · `TS` · 调用点 [`src/cli.ts`](https://github.com/y0usaf/typesafe-cli/blob/HEAD/src/cli.ts)，2026-09-22 阅读</sub>

- **[typesafe-demo-mcp](https://github.com/bestagentkits/typesafe-demo-mcp)** — 把 System One 判断暴露成智能体工具的 MCP server。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bestagentkits · `TS` · 调用点 [`src/typesafe.ts`](https://github.com/bestagentkits/typesafe-demo-mcp/blob/HEAD/src/typesafe.ts)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[typesafe-jev-bridge](https://github.com/RevocGG/typesafe-jev-bridge)** — 在任何地方使用 Jev：零依赖的 OpenAI 兼容封装。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · revocgg · `JS` · 调用点 [`typesafe-bridge/demo.py`](https://github.com/RevocGG/typesafe-jev-bridge/blob/HEAD/typesafe-bridge/demo.py)，2026-09-22 阅读</sub>

- **[typesafe-local](https://github.com/aabolfazl/typesafe-local)** — 受 TypeSafe 启发：向本地 LLM 提类型化问题，拿到校准概率。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aabolfazl · `Py` · 调用点 [`ots/server.py`](https://github.com/aabolfazl/typesafe-local/blob/HEAD/ots/server.py)，2026-09-22 阅读</sub>

- **[typesafe-showcase](https://github.com/Ashadeepa/typesafe-showcase)** — 展示 Jev 的 Next.js 界面：并行 Noul 判断与实时结果。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ashadeepa · `TS` · 调用点 [`lib/typesafe-client.ts`](https://github.com/Ashadeepa/typesafe-showcase/blob/HEAD/lib/typesafe-client.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-triage-guard](https://github.com/shivam2003-dev/typesafe-triage-guard)** — 基于 Jev 的三条可组合判断流水线：工单分拣、可观测性等。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · shivam2003-dev · `Py` · 调用点 [`src/triage/mock.py`](https://github.com/shivam2003-dev/typesafe-triage-guard/blob/HEAD/src/triage/mock.py)，2026-09-22 阅读</sub>

- **[typesafeai-review](https://github.com/rbalch/typesafeai-review)** — 用 Typesafe.AI 生成 diff 审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rbalch · `Py` · 调用点 [`src/typesafe_review/ask.py`](https://github.com/rbalch/typesafeai-review/blob/HEAD/src/typesafe_review/ask.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[undertone](https://github.com/nuu-maan/undertone)** — 在你打字时读出消息语气的文本框：一次 Jev 请求用 choice 判断整体语气，用 noul 判断是否阴阳怪气、讽刺、过度道歉、咄咄逼人，以及能否发给上司，再用 score 评估紧迫程度和正式程度；代码把这些答案变成结论和修改提示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nuu-maan · `TS` · `choice` · `noul` · `score` · 调用点 [`src/lib/jev/questions.ts`](https://github.com/nuu-maan/undertone/blob/HEAD/src/lib/jev/questions.ts)，2026-11-09 模型阅读 · ⚠ `无许可证`</sub>

- **[vgi-typesafe](https://github.com/Query-farm/vgi-typesafe)** — 一个 VGI worker，把 System One 的 choice／noul／score 以可 LATERAL 连接的表函数形式暴露给 DuckDB／SQL。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · query-farm · `Py` · 调用点 [`vgi_typesafe/typesafe_api.py`](https://github.com/Query-farm/vgi-typesafe/blob/HEAD/vgi_typesafe/typesafe_api.py)，2026-09-22 阅读</sub>

- **[Viva Recall](https://github.com/jacquescogal/viva-recall)** — 一款用自己的话作答的桌面抽认卡应用：由 LLM 把预期答案拆成若干小的是非检查，Jev 为每项检查给出校准概率，代码据此得出判定，再由 FSRS 安排下次复习。申诉智能体可以修改这些检查。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jacquescogal · `TS` · `noul` · 调用点 [`src/main/marker/jev.ts`](https://github.com/jacquescogal/viva-recall/blob/HEAD/src/main/marker/jev.ts)，2026-12-22 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[wagtail-jev](https://github.com/rinti/wagtail-jev)** — 一个为 Wagtail CMS 编辑页添加两个按钮的扩展：一个逐个问 Jev 站点的每个标签是否适用于该页面并添加适用的标签，另一个按编辑自定义的品质（如可读性或情绪）为页面或某个字段打分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · rinti · `Py` · `noul` · `score` · 调用点 [`src/wagtail_jev/client.py`](https://github.com/rinti/wagtail-jev/blob/HEAD/src/wagtail_jev/client.py)，2026-12-09 模型阅读</sub>

- **[watfile](https://github.com/jexp/watfile)** — 用 Jev 或本地校准决策模型给文本与 PDF 分类归档。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jexp · `Py` · 调用点 [`src/watfile/classifier/jev.py`](https://github.com/jexp/watfile/blob/HEAD/src/watfile/classifier/jev.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[X Reply Judge (Clef / Jev)](https://github.com/liaocaoxuezhe/x-reply-judge-jev)** — Chrome 扩展：在 X 上的每条帖子或回复旁加一个徽标，显示对这段文字是否由 AI 写成的实验性估计：它只把文字发给 Jev，提一个 noul，并按概率给徽标上色。静音和屏蔽按钮只在点击时才生效。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · liaocaoxuezhe · `JS` · `noul` · 调用点 [`api.js`](https://github.com/liaocaoxuezhe/x-reply-judge-jev/blob/HEAD/api.js)，2026-11-23 模型阅读</sub>

- **[your-signal](https://github.com/MithrilMan/your-signal)** — 开源的自带密钥 Chrome 扩展：个人化、可撤销的 X 时间线过滤。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · mithrilman · `JS` · 调用点 [`eval/run.py`](https://github.com/MithrilMan/your-signal/blob/HEAD/eval/run.py)，2026-09-22 阅读</sub>

- **[YouTube Shorts automation](https://github.com/bigmo6286/youtube-shorts-automation)** — 一个处理流程：查找热门 YouTube Shorts，让 Jev 判断每个视频的形式、主题、开头钩子，以及其吸引力、可复制性和长青程度，据此排名并找出无露脸创作者可以模仿的形式，再借助 Claude 等工具撰写、配音、渲染并可选上传一条新的 Short。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bigmo6286 · `Py` · `choice` · `score` · `noul` · 调用点 [`shorts_pipeline/judge.py`](https://github.com/bigmo6286/youtube-shorts-automation/blob/HEAD/shorts_pipeline/judge.py)，2026-12-27 模型阅读 · ⚠ `无许可证`</sub>

- **[zcode-jev](https://github.com/Zahrannnn/zcode-jev)** — 给编程智能体的类型化判断层：从需求文档到发布的各道闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · zahrannnn · `TS` · 调用点 [`src/backends/jev.ts`](https://github.com/Zahrannnn/zcode-jev/blob/HEAD/src/backends/jev.ts)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jevai.org community showcase cases](https://www.jevai.org/cases)** — 九个社区演练场景：意图路由、发票分类、新闻过滤、商品打标、内容审核、主张核验、CSV 校验等。
  <sub>`开源项目` · ⚠ `宣称未核实`</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
