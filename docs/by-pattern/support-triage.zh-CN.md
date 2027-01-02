# 工单分拣

<sub>[awesome-jev](../../README.zh-CN.md) · [English](support-triage.md)</sub>

_按意图和紧急度路由支持工单与会话。_

这个决策的全部已收录例子 —— 共 43 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#工单分拣)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=support-triage&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#support-triage)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#support-triage)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 1 · 调用点 38 · 接口形态 0 · 仅示例 0 · 独立报告 3 · 负面结果 0 · 未引用文件 5。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [WorkflowEvals](https://github.com/typesafe-ai/workflowevals) <sub>`基准测试` · `Py` · `noul` · `choice` · `score` · ⚠ `仅一次提交` `厂商自报数据`</sub>
- [Quickstart](https://docs.typesafe.ai/introduction/quickstart) <sub>`官方文档` · `Py` · `TS` · `sh` · `choice` · `score` · `noul`</sub>

## 本仓库的示例

本仓库 [`examples/`](../../examples/) 里归在这个模式下的代码。每一条在下文也都列出，附有摘要；[示例的 README](../../examples/README.md) 说明了它们核验到了哪一步。 <sub>(机翻)</sub>

- [Example: three primitives in one request](../../examples/01-three-primitives/main.py) <sub>`代码片段` · `Py` · `choice` · `score` · `noul` · ⚠ `代码未实测`</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

- **[WorkflowEvals](https://github.com/typesafe-ai/workflowevals)** ⭐ — TypeSafe 用于复现其 WorkflowEvals 评测网站的代码：四个业务流程（发票审批与欺诈分拣、客服路由与处置、智能体运行中的动作选择、安全告警分拣），共 705 个案例，以 OpenAI、Anthropic 及共识结果为参考来评分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · typesafe-ai · `Py` · `noul` · `choice` · `score` · 调用点 [`core/clients.py`](https://github.com/typesafe-ai/workflowevals/blob/HEAD/core/clients.py)，2026-11-02 模型阅读 · ⚠ `仅一次提交` `厂商自报数据`</sub>

- **[Quickstart](https://docs.typesafe.ai/introduction/quickstart)** ⭐ — 官方第一课：一条工单，一次请求里同时问一个 Choice、一个 Score 和一个 Noul，给了 Python / JS / cURL 三种写法。
  <sub>`官方文档` · `Py` · `TS` · `sh` · `choice` · `score` · `noul`</sub>

- **[ai-cookbook: Jev track](https://github.com/daveebbelaar/ai-cookbook)** — 一套循序渐进的课程：从第一次调用、逐个原语、state 形状与 criteria，一直到工单分拣和多步工作流，并对应了全部四个官方模式。
  <sub>`教程` · ★1k+ · `Py` · `choice` · `score` · `noul` · 调用点 [`models/jev/06-criteria.py`](https://github.com/daveebbelaar/ai-cookbook/blob/HEAD/models/jev/06-criteria.py)，2026-09-22 阅读</sub>

- **[tev1-4B-experimental](https://github.com/togethercomputer/tev1)** — Together AI 微调 Qwen3.5-4B，用一个选项字母回答决策问题。在对三个公开 Jev 基准的配对重跑中，它在钓鱼邮件上得 50.6%，Jev 1.13 为 62.9%；工具风险上两者都是 93.3%；工单路由上为 96.3%，Jev 为 100%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★100+ · togethercomputer · `Py` · `choice` · 调用点 [`evaluation/public-third-party/run.py`](https://github.com/togethercomputer/tev1/blob/HEAD/evaluation/public-third-party/run.py)，2026-11-05 模型阅读</sub>

- **[dspy-typesafeify](https://github.com/typesafeainate/dspy-typesafeify)** — 给 dspy Signature 加一个装饰器，在合适处自动改用 TypeSafe。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · typesafeainate · `Py` · 调用点 [`examples/typesafe_dspy_ticket_triage/run_demo.py`](https://github.com/typesafeainate/dspy-typesafeify/blob/HEAD/examples/typesafe_dspy_ticket_triage/run_demo.py)，2026-09-22 阅读</sub>

- **[Jev + BigQuery + Cloud Run](https://github.com/jeffonelson/jev-bigquery-cloudrun)** — 一个从 SQL 里给客服工单分类的示例：BigQuery 远程函数把工单批量发给私有的 Cloud Run 适配器，适配器询问 Jev 每张工单归哪个团队、是否紧急或受阻、处理结果是否有依据，再为每张工单返回一条 JSON 结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · jeffonelson · `Py` · `choice` · `noul` · 调用点 [`support.py`](https://github.com/jeffonelson/jev-bigquery-cloudrun/blob/HEAD/support.py)，2026-12-11 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-demo](https://github.com/soyjorgepilo/jev-demo)** — 三个西班牙语演示，展示同一模式：Jev 决策、代码执行。Jira 工单分诊，按结果直接应用、标记复核或升级；预检扫描先标出有问题的函数，再只让 Claude 解释这些函数；PR 路由把每个 pull request 分给规则、Haiku 或 Sonnet。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · soyjorgepilo · `TS` · `choice` · `noul` · `score` · 调用点 [`shared/jev.ts`](https://github.com/soyjorgepilo/jev-demo/blob/HEAD/shared/jev.ts)，2026-11-04 模型阅读 · ⚠ `仅一次提交` `无许可证` `需第三方密钥`</sub>

- **[jevelry](https://github.com/backant-io/jevelry)** — 命令行、终端界面和库，把给 Jev 的问题写成名为 jevel 的小文件；自带十七个，覆盖工单、issue、pull request、日志、告警和失败的测试。每个答案的确定程度被转换为执行、标记给人看或回退，所有决策都会记录，以便按实际结果调整阈值。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · backant-io · `TS` · `choice` · `noul` · `score` · 调用点 [`src/ask.ts`](https://github.com/backant-io/jevelry/blob/HEAD/src/ask.ts)，2026-11-04 模型阅读</sub>

- **[spring-ai-typesafe](https://spring.io/blog/2026/09/21/spring-ai-typesafe-structured-judgment)** — 社区维护的 Spring AI starter，把类型化决策带到 Java，用 builder API 封装三种问题类型。
  <sub>`平台集成` · ★10+ · `Java` · `choice` · `score` · `noul` · 调用点 [`examples/src/main/java/org/springaicommunity/typesafe/demo/JevQuickstart.java`](https://github.com/spring-ai-community/spring-ai-typesafe/blob/HEAD/examples/src/main/java/org/springaicommunity/typesafe/demo/JevQuickstart.java)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[typesafe-playground](https://github.com/kavehmz/typesafe-playground)** — 围绕 Jev 的交互式实验，从工单路由到带真实 AI 决策的 3D 驾驶仿真。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · kavehmz · `JS` · 调用点 [`demo01/server.mjs`](https://github.com/kavehmz/typesafe-playground/blob/HEAD/demo01/server.mjs)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Antigravity + Jev Skills](https://github.com/ajackti/antigravity-jev-skills)** — 一组智能体技能：由外部 Antigravity 工作者实现和修复代码，Jev 用类型化问题对证据分诊，再由独立审查者和只读的 Codex 审查检查结果。包含用于有界工程任务以及量化与风险审查的执行器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ajackti · `Py` · `noul` · `choice` · `score` · 调用点 [`jev-calibrated-decisions/scripts/jev.py`](https://github.com/ajackti/antigravity-jev-skills/blob/HEAD/jev-calibrated-decisions/scripts/jev.py)，2026-12-21 模型阅读 · ⚠ `无许可证`</sub>

- **[BizzJev](https://github.com/havietkok-sys/BizzJev)** — 一个针对客户消息的语义闸门实验项目：把文本和所有启用的闸门一次性发给 Jev，每个闸门是一个是非题，再用业务阈值把概率映射为 NO、REVIEW 或 YES；另有一个流水线客户端询问路由、紧急程度以及客户是否想取消。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · havietkok-sys · `C#` · `choice` · `score` · `noul` · 调用点 [`src/BizzJev.Lab/Infrastructure/TypeSafe/DecisionPipelineClient.cs`](https://github.com/havietkok-sys/BizzJev/blob/HEAD/src/BizzJev.Lab/Infrastructure/TypeSafe/DecisionPipelineClient.cs)，2026-12-26 模型阅读 · ⚠ `无许可证`</sub>

- **[BotStory](https://github.com/Incluwin/BotStory)** — 一个 MapleStory v83 服务器，其中自主行动的同伴、居民和市民可以向 Jev 请求可选的类型化判断：没有分类器匹配的聊天意图、对交易报价和组队任务提问的回复、Director 的下一步行动和练级地图、新角色名以及玩家举报。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Incluwin · `Java` · `choice` · `noul` · `score` · 调用点 [`src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java`](https://github.com/Incluwin/BotStory/blob/HEAD/src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java)，2026-12-31 模型阅读</sub>

- **[Building with Jev and System One Models](https://github.com/apurvamisra/system_one_model_course)** — Apurva Misra 的 O'Reilly Jev 课程配套 Jupyter 笔记本：八个笔记本通过 TypeSafe 的 Python SDK 发送 choice、score 和 noul 问题，构建客服分诊策略，就截图提问，对检索到的文档重排序，并把两个 Jev 版本与 OpenAI 的 Decisions 和 Responses API 对比。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · apurvamisra · `Py` · `choice` · `score` · `noul` · 调用点 [`notebooks/01_output_types.ipynb`](https://github.com/apurvamisra/system_one_model_course/blob/HEAD/notebooks/01_output_types.ipynb)，2026-12-24 模型阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[Decision model cookbook](https://github.com/cobusgreyling/decision-model-cookbook)** — 一份把客服台完整跑通的示例：十条消息各自作为一次调用发给 Jev，每次带八个类型化问题，再由一段简短的代码关卡把答案变成转派、拆分、拦截或关闭，录制的运行结果保存在仓库里。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · cobusgreyling · `Py` · `choice` · `noul` · `score` · 调用点 [`cookbook/client.py`](https://github.com/cobusgreyling/decision-model-cookbook/blob/HEAD/cookbook/client.py)，2026-12-12 模型阅读 · ⚠ `仅一次提交`</sub>

- **[Example: three primitives in one request](https://github.com/kydlikebtc/awesome-jev/blob/main/examples/01-three-primitives/main.py)** — 最小化的第一次调用：同时问一个 choice、一个 score 和一个 noul，并标注了容易踩的那几处不对称。
  <sub>`代码片段` · `Py` · `choice` · `score` · `noul` · 调用点 [`examples/01-three-primitives/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/01-three-primitives/main.py)，2026-09-22 阅读 · ⚠ `代码未实测`</sub>

- **[Fast decisions with Jev, slow thinking with an LLM](https://github.com/emiroberti77/jev-py-integration)** — 一个小型客服工单分诊流程，用来讲解系统一与系统二：每张工单调用一次 Jev，问三个 noul（是否紧急、是否愤怒、是否需要人工）和一个意图 choice；再由普通的 if 语句丢弃垃圾信息，只把紧急、愤怒或需要人工的工单交给 LLM 写回复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · emiroberti77 · `Py` · `noul` · `choice` · 调用点 [`code_2/app.py`](https://github.com/emiroberti77/jev-py-integration/blob/HEAD/code_2/app.py)，2026-11-24 模型阅读 · ⚠ `无许可证`</sub>

- **[GoodHunch](https://github.com/onlydole/goodhunch)** — 一组面向维护者、以确定性检查为先的 GitHub Actions 工具：分诊安全报告、检查依赖更新的供应链风险，并发现与代码改动脱节的文档；普通代码无法判断时，每个工具并行向 Jev 提出几个具体的是非题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · onlydole · `TS` · `noul` · 调用点 [`packages/core/src/client.ts`](https://github.com/onlydole/goodhunch/blob/HEAD/packages/core/src/client.ts)，2026-12-28 模型阅读</sub>

- **[grokbot-jev-skills](https://github.com/fal3/grokbot-jev-skills)** — 为 Grok Bot 及其他智能体准备的十个技能，通过 hermes-jev-skills 的 jev 命令行工具询问 Jev（安装脚本会固定其版本，并加上一层响应校验）：该读哪些搜索结果、如何整理邮箱或分诊客服消息、例行任务是否应唤醒用户，以及保留哪些对话轮次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · fal3 · `Py` · `sh` · 调用点 [`tools/jev_runtime.py`](https://github.com/fal3/grokbot-jev-skills/blob/HEAD/tools/jev_runtime.py)，2026-12-24 模型阅读</sub>

- **[Handoff Graph](https://github.com/aashish-g03/handoff-graph)** — 能记住“谁把什么交给了谁”的 issue 分派：学习者把每次转交记录到 FalkorDB 图中，路由器对每个候选负责人向 Jev 提一个具体问题，然后分派 issue、再追问一次或交给人工。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aashish-g03 · `Py` · `noul` · `score` · `choice` · 调用点 [`src/handoff_graph/decide.py`](https://github.com/aashish-g03/handoff-graph/blob/HEAD/src/handoff_graph/decide.py)，2026-12-19 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[hermes-loopguard](https://github.com/DECRUX9812/hermes-loopguard)** — 一个 Hermes Agent 插件，避免定时任务和看板自动化白白唤醒前沿大模型：每个条目调用一次 Jev，判断它是否有变化、如何分诊、失败任务是否该重试，只有通过筛选的条目才会唤醒智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · DECRUX9812 · `Py` · `noul` · `choice` · `score` · 调用点 [`src/hermes_loopguard/backends/typesafe.py`](https://github.com/DECRUX9812/hermes-loopguard/blob/HEAD/src/hermes_loopguard/backends/typesafe.py)，2026-12-18 模型阅读</sub>

- **[HF Decision Model Triage and Second Opinion App](https://github.com/hidefujimori/hf-second-opinion-triage)** — 一个 Splunk Enterprise Security 应用，在 ES AI SOC Analyst 旁为告警结果提供第二意见：把每条结果发给 Jev，显示建议处置（如真阳性、误报或良性）及其置信度，以及与分诊智能体的一致率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · hidefujimori · `Py` · `choice` · `score` · `noul` · 调用点 [`app/second_opinion_triage/bin/jev_triage/jev_client.py`](https://github.com/hidefujimori/hf-second-opinion-triage/blob/HEAD/app/second_opinion_triage/bin/jev_triage/jev_client.py)，2026-12-29 模型阅读</sub>

- **[Intent Routing with TypeSafe's JEV Model](https://github.com/viniciusfinger/jev-intent-classification)** — 一个客服对话意图分类器：它通过指向 OpenRouter 的 TypeSafe Python SDK 询问 Jev，客户消息的主要意图是什么，并返回意图及其概率分布，路由规则仍可自行配置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · viniciusfinger · `Py` · `choice` · 调用点 [`main.py`](https://github.com/viniciusfinger/jev-intent-classification/blob/HEAD/main.py)，2026-12-12 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev AI Use Cases](https://medium.com/data-science-in-your-pocket/jev-ai-use-cases-9a87d57ac3b4)** — 逐个用例走一遍 —— 智能体路由、智能体内部的决策层、工单分拣 —— 每个都给出具体的选项集和示例响应。
  <sub>`教程` · Mehul Gupta · `Py` · `choice` · ⚠ `付费墙`</sub>

- **[Jev Decision Gate (BPJ)](https://github.com/f-tiger/jev-decision-gate)** — 面向仓库维护者的技能、MCP 服务器和命令行工具：就每个 GitHub issue 向 Jev 提三个选择题（类型、受影响模块、信息是否充分），并在留出样本上校准，决定哪些建议可直接采纳、哪些交人工复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · f-tiger · `Py` · `choice` · 调用点 [`src/jev_decision_gate/triage.py`](https://github.com/f-tiger/jev-decision-gate/blob/HEAD/src/jev_decision_gate/triage.py)，2026-12-15 模型阅读</sub>

- **[Jev Feedback Triage](https://github.com/danvega/jev-feedback-triage)** — 一个 Spring Boot 示例，演示 Spring AI 2.1 新增的 Decision API：对每条客户消息，Jev 回答是否紧急、该由哪个团队（账务、技术或销售）处理，以及客户的情绪如何。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · danvega · `Java` · `noul` · `choice` · `score` · 调用点 [`src/main/java/dev/danvega/triage/FeedbackTriageApplication.java`](https://github.com/danvega/jev-feedback-triage/blob/HEAD/src/main/java/dev/danvega/triage/FeedbackTriageApplication.java)，2026-12-13 模型阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[Jev Flow](https://github.com/eshitakundu/jev-flow)** — 一个客服分诊收件箱演示：就虚构消息向 Jev 提两个选择题（所属团队和紧急程度），再由一个经过测试的纯函数把它分到人工复核、优先队列或普通队列；调整阈值即可重新分流，无需再次调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · eshitakundu · `TS` · `choice` · 调用点 [`web/src/lib/jev.server.ts`](https://github.com/eshitakundu/jev-flow/blob/HEAD/web/src/lib/jev.server.ts)，2026-12-16 模型阅读</sub>

- **[Jev on AI/ML API](https://docs.aimlapi.com/api-references/decision-models/typesafe/jev)** — 又一个网关接入路径，值得记一笔是因为它的端点路径和请求外壳跟原生 API、跟 Cloudflare 都不一样。
  <sub>`平台集成` · `Py` · `noul` · `choice` · `score`</sub>

- **[Jev on Cloudflare Workers AI](https://developers.cloudflare.com/ai/models/typesafe/jev/)** — Workers AI binding 与 REST 示例：一次调用同时问 noul、choice、score，并给出含逐答案置信度的完整响应。
  <sub>`平台集成` · `TS` · `sh` · `noul` · `choice` · `score`</sub>

- **[Jev Playground](https://github.com/haibt163/jev)** — 一个演练场，把杂乱的真实输入交给 Jev，变成供应用代码使用的类型化判断：例如在支持路由中，Jev 选出意图和处理方、为紧急程度打分并判断是否需要人工，再由应用作决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · haibt163 · `TS` · `choice` · `score` · `noul` · 调用点 [`src/lib/jev/core/typesafe.server.ts`](https://github.com/haibt163/jev/blob/HEAD/src/lib/jev/core/typesafe.server.ts)，2027-01-02 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-guardrails](https://github.com/deepansh-saxena/jev-guardrails)** — 一个模拟运营商客服智能体，用同样的 25 条规则和阈值把护栏做了两遍（LLM 评判和 Jev），再在 51 个带标注的案例上对比。Jev 在一次请求中为每条规则回答一个 noul，用 choice 判断范围和受理部门，并对每次工具调用给出允许、确认或拦截。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · deepansh-saxena · `Py` · `noul` · `choice` · 调用点 [`tlife_agent/guardrails/backends/jev_backend.py`](https://github.com/deepansh-saxena/jev-guardrails/blob/HEAD/tlife_agent/guardrails/backends/jev_backend.py)，2026-11-19 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-review (cntryl)](https://github.com/cntryl/jev-review)** — 一个本地命令行工具，用 Jev 进行类型化评审，涵盖代码、找 bug、性能优化、文档和 GitHub issue：每种模式都向 Jev 提固定的是非、选择和打分问题（例如测试强度、失败原子性），并把待办分诊批量归入 P0 至 P3 并打标签。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cntryl · `TS` · `noul` · `choice` · `score` · 调用点 [`src/jev.ts`](https://github.com/cntryl/jev-review/blob/HEAD/src/jev.ts)，2026-12-16 模型阅读</sub>

- **[jev-tools](https://github.com/CMaintz/jev-tools)** — 三个共用同一客户端的 Jev 工具组成的单体仓库：一个在智能体调用工具前审查（允许、拦截或挂起）的守卫，一个给 issue 打标签、定优先级、分派和去重的 GitHub Action，以及一个给 JSONL 或 CSV 行追加类型化列的 CLI。Jev 不确定的回答交给人或大模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · CMaintz · `TS` · 调用点 [`packages/triage/src/triage.ts`](https://github.com/CMaintz/jev-tools/blob/HEAD/packages/triage/src/triage.ts)，2026-12-31 模型阅读</sub>

- **[jev-triage](https://github.com/boldbug1/jev-triage)** — 按紧急程度给消息排序的 Go 命令行工具：每条消息发一次 Jev 请求，问一个类型 choice（bug、计费、功能请求、账户、其他）、一个 0–3 的紧急程度 score，以及一个“发信人是否显得沮丧”的 noul。类别置信度低于 0.8 的消息放进人工复核列表。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · boldbug1 · `Go` · 调用点 [`main.go`](https://github.com/boldbug1/jev-triage/blob/HEAD/main.go)，2026-09-24 阅读</sub>

- **[jev-triage (danfry1)](https://github.com/danfry1/jev-triage)** — 一个 GitHub Action，用一次 Jev 请求为每个新 issue 分诊：对仓库已有的每个标签各提一个是非题，从近期未关闭的 issue 中选出它可能重复的那个，并判断是否为垃圾内容；只在超过你设定的置信度时才执行，垃圾 issue 可自动关闭。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · danfry1 · `TS` · `noul` · `choice` · 调用点 [`src/main.ts`](https://github.com/danfry1/jev-triage/blob/HEAD/src/main.ts)，2026-12-16 模型阅读</sub>

- **[jevmcp](https://github.com/eaisdevelopment/jevmcp)** — 一个面向 Claude Code 和 Codex 的插件，把 Jev 用作贯穿软件生命周期的日常工具：对照规格和规则检查代码、核查文档中的陈述并分诊 CI 失败，在几秒内筛查每一项，让智能体只把精力花在 Jev 标记出的项目上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · eaisdevelopment · `Py` · `choice` · `score` · `noul` · 调用点 [`plugins/jevmcp/scripts/spec_drift.py`](https://github.com/eaisdevelopment/jevmcp/blob/HEAD/plugins/jevmcp/scripts/spec_drift.py)，2026-12-29 模型阅读</sub>

- **[Mastering TypeSafe Jev (companion code)](https://github.com/udooz/mastering-jev-and-kev-book)** — 一本书的配套代码，讲如何把软件中的小判断交给 Jev：每章都附可运行的 Python 代码和小项目，在同一个向 Jev 提类型化问题的共享决策客户端上，搭建两个综合项目，其中包括一个分诊系统。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · udooz · `Py` · `noul` · `choice` · `score` · 调用点 [`capstone-project/src/triage/jev_client.py`](https://github.com/udooz/mastering-jev-and-kev-book/blob/HEAD/capstone-project/src/triage/jev_client.py)，2026-12-16 模型阅读</sub>

- **[Mercury Agent](https://github.com/ms1963/Mercury-Agent-featuring-Jev)** — 一个自托管的 TypeScript 智能体平台，带命令行、网页界面、聊天网关和多智能体工作流，另有一个经 OpenRouter 调用、可选的 Jev 决策引擎，负责在模型间分派任务、判断风险、分拣来信并驱动反思。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ms1963 · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/core/src/decision/jev.ts`](https://github.com/ms1963/Mercury-Agent-featuring-Jev/blob/HEAD/packages/core/src/decision/jev.ts)，2026-12-13 模型阅读</sub>

- **[Relay Support Agent](https://github.com/its-bismay/relay-support)** — 一个多语言客服智能体：Jev 结合之前的对话轮次对每个请求分类，并判断起草的回复是否需要人工审核，检索负责找到相似的历史对话，LLM 负责起草回复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · its-bismay · `Py` · `choice` · `noul` · 调用点 [`server/app/services/jev.py`](https://github.com/its-bismay/relay-support/blob/HEAD/server/app/services/jev.py)，2027-01-02 模型阅读 · ⚠ `无许可证`</sub>

- **[ResolveIQ-by-Jev](https://github.com/Tanish-o9/ResolveIQ-by-Jev)** — 一个客服工单分诊平台：对每张工单，它问 Jev 应由哪个团队负责、紧急程度如何、是否涉及退款，以及在自动处理前是否需要人工复核，同时配有敏感信息脱敏和 CRM 信息补充。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Tanish-o9 · `Py` · `choice` · `score` · `noul` · 调用点 [`services/jev_service.py`](https://github.com/Tanish-o9/ResolveIQ-by-Jev/blob/HEAD/services/jev_service.py)，2026-12-07 模型阅读</sub>

- **[Switchboard](https://github.com/gauravlahoti/Switchboard)** — 一个采用快慢双模型的 IT 服务台智能体：由 Jev 判断消息是否为真实的 IT 请求、请求者是否有权限、操作是否需要审批，只有需要推理时才调用 Gemini。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gauravlahoti · `Py` · `noul` · `choice` · `score` · 调用点 [`app/jev.py`](https://github.com/gauravlahoti/Switchboard/blob/HEAD/app/jev.py)，2026-12-19 模型阅读</sub>

- **[Vonage Video API x TypeSafe Jev demo](https://github.com/Vonage-Community/demo-video-javascript-jev-starter)** — 一个客服聊天演示：Jev 读取每条客户消息，判断情绪、客户的沮丧程度以及是否要求人工，应用据此在需要时把对话升级为与员工的 Vonage 实时视频通话。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · Vonage-Community · `JS` · `choice` · `score` · `noul` · 调用点 [`server.js`](https://github.com/Vonage-Community/demo-video-javascript-jev-starter/blob/HEAD/server.js)，2026-12-20 模型阅读</sub>

- **[Support-routing benchmark: 100 held-out cases](https://decisionmodelhub.com/benchmarks/support-routing)** — 在 100 条留出的虚构客服消息上，将 Jev 与 Clef、Clef Flash、OpenAI 的 Decisions API 以及 GPT-6 Luna 结构化输出基线进行对比：每条消息路由到五个团队标签之一；所有用例和各模型的作答记录均可下载。 <sub>(机翻)</sub>
  <sub>`基准测试` · DecisionModelHub · ⚠ `作者自荐`</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
