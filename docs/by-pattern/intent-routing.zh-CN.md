# 意图路由

<sub>[awesome-jev](../../README.zh-CN.md) · [English](intent-routing.md)</sub>

_判断用户意图，把请求分流到正确的分支。_

这个决策的全部已收录例子 —— 共 96 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#意图路由)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=intent-routing&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#intent-routing)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#intent-routing)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 3 · 调用点 84 · 接口形态 0 · 仅示例 1 · 独立报告 6 · 负面结果 0 · 未引用文件 11。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [TypeSafe AI n8n node](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai) <sub>`插件` · `TS` · `choice` · `noul` · `score`</sub>
- [Demo: Smart home assistant](https://docs.typesafe.ai/demos/smart-home) <sub>`官方文档` · `Py`</sub>
- [Pattern: Confidence-gated routing](https://docs.typesafe.ai/patterns/confidence-routing) <sub>`官方文档` · `Py`</sub>
- [Pattern: Intent routing](https://docs.typesafe.ai/patterns/intent-routing) <sub>`官方文档` · `Py` · `choice`</sub>

## 本仓库的示例

本仓库 [`examples/`](../../examples/) 里归在这个模式下的代码。每一条在下文也都列出，附有摘要；[示例的 README](../../examples/README.md) 说明了它们核验到了哪一步。 <sub>(机翻)</sub>

- [Example: confidence-gated escalation](../../examples/02-confidence-gate/main.py) <sub>`代码片段` · `Py` · `choice` · ⚠ `代码未实测`</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](../benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

- **[TypeSafe AI n8n node](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai)** ⭐ — TypeSafe 官方的 n8n 社区节点。Evaluate 就每个条目向 Jev 提出类型化问题并写入答案；Route 按一个答案把条目送往对应输出，低置信度的选择题可走后备输出，两个是非题阈值之间的可走“不确定”输出。AI Agent 可把它当作工具使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · typesafe-ai · `TS` · `choice` · `noul` · `score` · 调用点 [`nodes/TypeSafeAi/api.ts`](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai/blob/HEAD/nodes/TypeSafeAi/api.ts)，2026-11-04 模型阅读</sub>

- **[Demo: Smart home assistant](https://docs.typesafe.ai/demos/smart-home)** ⭐ — 一个可运行的智能家居助手示例，用类型化决策来解析用户请求。
  <sub>`官方文档` · `Py`</sub>

- **[Pattern: Confidence-gated routing](https://docs.typesafe.ai/patterns/confidence-routing)** ⭐ — 把 confidence 当作第二个维度：答案告诉你「是什么」，置信度告诉你「该不该照它执行」。
  <sub>`官方文档` · `Py`</sub>

- **[Pattern: Intent routing](https://docs.typesafe.ai/patterns/intent-routing)** ⭐ — 对进来的请求做分类，路由到足够用的最便宜那个处理方：确定性代码、专用 LLM、或人。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[AutoGPT TypeSafe blocks](https://github.com/Significant-Gravitas/AutoGPT/tree/master/autogpt_platform/backend/backend/blocks/typesafe)** — 七个生产级 block（choice/score/yes-no/ask-many/route/pick-best/filter），带 UTF-8 字节预算、逐字报文留存和十一个测试文件。
  <sub>`开源项目` · ★100k+ · `Py` · `choice` · `score` · `noul` · 调用点 [`autogpt_platform/backend/backend/blocks/typesafe/_client.py`](https://github.com/Significant-Gravitas/AutoGPT/blob/HEAD/autogpt_platform/backend/backend/blocks/typesafe/_client.py)，2026-09-22 阅读</sub>

- **[Airflow LLMBranchOperator with Jev](https://airflow.apache.org/docs/apache-airflow-providers-common-ai/stable/index.html)** — 把下游任务 id 变成 choice 的选项集，并用最小置信度闸门把不确定的运行转给人处理。
  <sub>`平台集成` · ★10k+ · `Py` · `choice`</sub>

- **[Inbox Zero: seven email decisions](https://github.com/elie222/inbox-zero)** — 七个互不相同的邮件决策，每个都有自己单独设定的阈值，任何出错都回落到普通 LLM。
  <sub>`开源项目` · ★10k+ · `TS` · `choice` · `noul` · 调用点 [`apps/web/utils/decision-model/decision-model.ts`](https://github.com/elie222/inbox-zero/blob/HEAD/apps/web/utils/decision-model/decision-model.ts)，2026-11-05 模型阅读</sub>

- **[ai-cookbook: Jev track](https://github.com/daveebbelaar/ai-cookbook)** — 一套循序渐进的课程：从第一次调用、逐个原语、state 形状与 criteria，一直到工单分拣和多步工作流，并对应了全部四个官方模式。
  <sub>`教程` · ★1k+ · `Py` · `choice` · `score` · `noul` · 调用点 [`models/jev/06-criteria.py`](https://github.com/daveebbelaar/ai-cookbook/blob/HEAD/models/jev/06-criteria.py)，2026-09-22 阅读</sub>

- **[Harness](https://github.com/autonomous-ai/openharness)** — 在多台机器上并排运行 Claude Code、Codex 等编码智能体的指挥中心。它的 ⌘B 路由器通过 OpenRouter 的 Decisions API，在一次请求里用 Choice 问题询问 Jev 1.13：新任务该交给哪个会话、哪个项目和哪个智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · autonomous-ai · `TS` · `choice` · 调用点 [`cli/src/lib/jev/jevClient.ts`](https://github.com/autonomous-ai/openharness/blob/HEAD/cli/src/lib/jev/jevClient.ts)，2026-11-05 模型阅读</sub>

- **[jev-chat-jarvis](https://github.com/jev-chat/jev-chat-jarvis)** — 一个 Android 回复副驾：从屏幕文本判断意图、时机和风险，OCR 与文案起草交给另外的模型。
  <sub>`开源项目` · ★1k+ · `Java` · `choice` · `score` · `noul` · 调用点 [`cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt`](https://github.com/jev-chat/jev-chat-jarvis/blob/HEAD/cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt)，2026-09-22 阅读</sub>

- **[Real Python: hello-jev](https://github.com/realpython/materials/tree/master/hello-jev)** — 带对照组的教学示例：同一个问询台任务，一份是只认 Y/N 的纯 Python 写法，旁边是一个能读出意图的 Noul。
  <sub>`教程` · ★1k+ · Real Python · `Py` · `noul` · 调用点 [`hello-jev/jev_noul.py`](https://github.com/realpython/materials/blob/HEAD/hello-jev/jev_noul.py)，2026-09-22 阅读</sub>

- **[shapeshift](https://github.com/anishfn/shapeshift)** — 一个随输入变成合适卡片的文本框（日程、清单、计时器、分账等）。配置 TypeSafe 密钥后，一次 Jev 调用回答 14 个问题：用 choice 选卡片类型，另有若干 choice、noul 和 score，例如紧急程度、是否视频通话；日期和金额由代码解析。离线时由关键词规则作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · anishfn · `TS` · 调用点 [`src/lib/jev/client.ts`](https://github.com/anishfn/shapeshift/blob/HEAD/src/lib/jev/client.ts)，2026-09-24 阅读</sub>

- **[vellum-assistant](https://github.com/vellum-ai/vellum-assistant)** — 个人 AI 助手，拥有八种记忆，可在各种应用和聊天渠道中工作。它的实验性 TypeSafe 提供方把对话作为状态发给 Jev，默认只问一个 noul：最新一条消息是否要求执行某个具体操作，并以 JSON 形式回复答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · vellum-ai · `TS` · 调用点 [`assistant/src/providers/jev/client.ts`](https://github.com/vellum-ai/vellum-assistant/blob/HEAD/assistant/src/providers/jev/client.ts)，2026-09-22 阅读</sub>

- **[foreman](https://github.com/thruwire/foreman)** — 一个「软件工厂工头」，用 Jev 决定智能体流水线下一步该做什么。
  <sub>`开源项目` · ★100+ · thruwire · `Py` · 调用点 [`src/foreman/decision_models/jev.py`](https://github.com/thruwire/foreman/blob/HEAD/src/foreman/decision_models/jev.py)，2026-11-05 模型阅读</sub>

- **[Hey Jev](https://github.com/henryklunaris/hey-jev)** — macOS 语音助手：本地 Whisper 转写指令后，一次 Jev 请求同时问完所有问题（请求类别、是否复合、目标、应用、动作、音量级别），题型有 `choice`、`noul` 和 `score`；代码通过 AppleScript 执行动作，只有常识性问题才交给 LLM。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · henryklunaris · `Py` · `choice` · `noul` · `score` · 调用点 [`siri.py`](https://github.com/henryklunaris/hey-jev/blob/HEAD/siri.py)，2026-10-29 模型阅读 · ⚠ `无许可证` `需第三方密钥`</sub>

- **[hyperedit](https://github.com/kevinbadi/hyperedit)** — 一个 AI 视频编辑器：把编辑指令路由到具体操作、目标片段和轨道，并以关键词路由作为兜底。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · `noul` · 调用点 [`scripts/jev.js`](https://github.com/kevinbadi/hyperedit/blob/HEAD/scripts/jev.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-chat-jarvis-mac](https://github.com/jev-chat/jev-chat-jarvis-mac)** — 微信消息意图识别悬浮窗（macOS）：看屏加本地小模型判断意图与风险，再生成回复候选。纯只读。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · jev-chat · `Py` · 调用点 [`src/judge_jev.py`](https://github.com/jev-chat/jev-chat-jarvis-mac/blob/HEAD/src/judge_jev.py)，2026-09-22 阅读</sub>

- **[jev-chat-windows](https://github.com/jev-chat/jev-chat-windows)** — 微信（Windows）旁挂回复辅助：截图加本地 OCR 读消息，Jev 判断意图，生成候选，发送永远手动。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · jev-chat · `Py` · 调用点 [`core/jev_client.py`](https://github.com/jev-chat/jev-chat-windows/blob/HEAD/core/jev_client.py)，2026-09-22 阅读</sub>

- **[jev-chat: a tool-calling chatbot with no LLM](https://github.com/w3cj/jev-chat)** — 一个完全不含语言模型的 tool calling 聊天机器人：一次请求同时问清请求类型、该调哪个工具、以及每个工具的参数。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · `noul` · 调用点 [`apps/server/src/jev/client.ts`](https://github.com/w3cj/jev-chat/blob/HEAD/apps/server/src/jev/client.ts)，2026-09-22 阅读</sub>

- **[jev-search](https://github.com/superagents-lab/jev-search)** — Jev 驱动的网页搜索：先选时间窗口和最佳查询改写，再分批对结果逐条用 noul 重排。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · `noul` · 调用点 [`src/lib/typesafe.ts`](https://github.com/superagents-lab/jev-search/blob/HEAD/src/lib/typesafe.ts)，2026-09-22 阅读</sub>

- **[jev-social](https://github.com/socai-io/jev-social)** — 只读的 Instagram、TikTok 与 LinkedIn 调研：Jev 先路由平台，再从最新浏览器证据中选择受限的 socai CLI 动作；代码校验目标并保留来源链接。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · socai-io · `JS` · `choice` · 调用点 [`src/actions.js`](https://github.com/socai-io/jev-social/blob/HEAD/src/actions.js)，2026-09-23 阅读 · ⚠ `需第三方密钥`</sub>

- **[jev-voice](https://github.com/kevinbadi/jev-voice)** — 用语音控制 Mac：whisper.cpp 在本地转写，再由一个约 250 毫秒的 Jev 请求把命令变成一个动作及其参数，参数从代码列出的候选中选出，例如已安装的应用。多步任务会在辅助功能树上跑智能体循环，上限为 40 个动作、80 次 Jev 调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · kevinbadi · `Py` · 调用点 [`jev_voice/config.py`](https://github.com/kevinbadi/jev-voice/blob/HEAD/jev_voice/config.py)，2026-09-22 阅读</sub>

- **[jev-voice-browser](https://github.com/moritzkremb/jev-voice-browser)** — 语音驱动的浏览器控制：目标选项每次请求都按当前实时元素列表重建，并且总是包含一个 none 选项。
  <sub>`开源项目` · ★100+ · `JS` · `choice` · `score` · `noul` · 调用点 [`src/jev.js`](https://github.com/moritzkremb/jev-voice-browser/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[mu](https://github.com/qybaihe/mu)** — 基于 pi 的编程 Agent（命令行和桌面端），在 40 个决策点上问 Jev：工具输出的哪些片段进上下文、哪些过期的工具结果可以丢掉、被规则拦下的命令是不是用户要的、抓取的网页和 MCP 输出里有没有注入的指令。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · qybaihe · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/kyrn-judge/src/providers/typesafe.ts`](https://github.com/qybaihe/mu/blob/HEAD/packages/kyrn-judge/src/providers/typesafe.ts) · ⚠ `作者自荐`</sub>

- **[OS1](https://github.com/nickvasilescu/os1-her)** — 一个屏幕呈现克制的实时语音助手：其调度器问 Jev 是否需要显示可视界面、显示哪一个，为用户最新一句话的温度、节奏和压迫感打分，并判断它是否要求不可撤销的操作、是否值得记住。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · nickvasilescu · `Py` · `noul` · `choice` · `score` · 调用点 [`services/orchestrator/os1_orchestrator/director.py`](https://github.com/nickvasilescu/os1-her/blob/HEAD/services/orchestrator/os1_orchestrator/director.py)，2026-12-04 模型阅读 · ⚠ `仅一次提交`</sub>

- **[smithers](https://github.com/smithersai/smithers)** — 用 TypeScript 流程文件维护代码库的工作流框架。其流程经 Vercel AI Gateway 询问 Jev：一条 TODO 走哪条路线（实现、缺陷、新功能或关闭），以及一个 GitHub issue 在投入编程智能体之前需要什么；只有需要改代码的 issue 会被认领，其余留给人处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · smithersai · `TS` · `choice` · 调用点 [`packages/smithers/agent/model/src/Evaluator.ts`](https://github.com/smithersai/smithers/blob/HEAD/packages/smithers/agent/model/src/Evaluator.ts)，2026-11-05 模型阅读</sub>

- **[stanley-code](https://github.com/devagrawal09/stanley-code)** — 检查代码改动的命令行工具：用一次 Jev 的 choice 把每个请求分派给某个工作流或判为 cannot_tell；每个工作流都是代码，针对有限的证据向 Jev 提小问题，例如某个改动块是否属于这项任务、测试是否被削弱。其他请求交给编程智能体，并为这类请求起草一个工作流。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · devagrawal09 · `TS` · 调用点 [`src/adapters/jev.ts`](https://github.com/devagrawal09/stanley-code/blob/HEAD/src/adapters/jev.ts)，2026-09-22 阅读</sub>

- **[taskuary](https://github.com/ldbumble/taskuary)** — 本地优先的工作助手：把邮件、聊天和工单变成任务，交给你的编程智能体去做，未经你批准什么都不会发出。配置 TypeSafe 密钥后由 Jev 分诊：状态里带上你的资料和过往判断，用 noul 按你会怎么判断来提问，例如这一项要不要建成任务。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · ldbumble · `Py` · `noul` · 调用点 [`taskuary/decide.py`](https://github.com/ldbumble/taskuary/blob/HEAD/taskuary/decide.py)，2026-12-10 模型阅读</sub>

- **[狗头军师 Jev Chat](https://github.com/shengjidaguai-china/goutoujunshi-chat)** — 聊天回复助手（桌面悬浮窗、Android 悬浮助手、iOS 键盘），基于 Jev Android。它根据可见对话或截图向 Jev 询问字面问题、对方意图、危险程度、是否现在回复以及最佳行动，再让 Jev 在起草的回复中挑选。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · shengjidaguai-china · `Kt` · `choice` · `score` · `noul` · 调用点 [`integrations/jev_android/app/src/main/java/com/jev/probe/jev/JevQuestions.kt`](https://github.com/shengjidaguai-china/goutoujunshi-chat/blob/HEAD/integrations/jev_android/app/src/main/java/com/jev/probe/jev/JevQuestions.kt)，2026-10-26 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[Apparite](https://github.com/dglazkov/jev2ui)** — 把文字描述变成可点击应用样稿、并按 DESIGN.md 上色的设计工具：Jev 在一次 choice 和 noul 请求里决定一个界面有哪些区块、用什么布局和图标，以及后续每条消息要求改什么；文字由一个小型 Gemini 模型撰写，界面由代码拼装。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dglazkov · `TS` · `choice` · `noul` · `score` · 调用点 [`src/server/plan.ts`](https://github.com/dglazkov/jev2ui/blob/HEAD/src/server/plan.ts)，2026-11-09 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[DMB: decision-model benchmark](https://github.com/nibzard/decision-model-benchmark)** — 针对“从列表中选一项并给出置信度”这类 API 的基准测试：比较 Jev、带结构化输出的 LLM 和确定性基线的准确率、延迟、成本、失败率和置信度。作者报告 jev-latest 在 Banking77 上为 79.2%，CLINC150 上为 88.6%，NLU++ 上微平均 F1 为 48.3%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · nibzard · `Py` · `choice` · 调用点 [`src/dmb/contenders/jev.py`](https://github.com/nibzard/decision-model-benchmark/blob/HEAD/src/dmb/contenders/jev.py)，2026-11-04 模型阅读 · ⚠ `无许可证`</sub>

- **[Gatekeeper](https://github.com/AgriciDaniel/gatekeeper)** — Claude Code 钩子，在 AI 自行挑选之前决定由哪个智能体或技能处理一条提示：YAML 规则手册先处理代码能判定的部分，其余的由 Jev 以 Choice 回答归哪个处理者，再按置信区间转成转交、建议、确认、上报、拦截或放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · AgriciDaniel · `Py` · `choice` · `noul` · 调用点 [`gatekeeper/jev.py`](https://github.com/AgriciDaniel/gatekeeper/blob/HEAD/gatekeeper/jev.py)，2026-11-01 模型阅读</sub>

- **[Git Ontology Agent](https://github.com/gogoymh/git-ontology-agent)** — 一个把每个请求放在独立 Git 分支上运行、并用本体记录依赖关系的代理：由决策模型（示例中是 Jev）判断新消息是对进行中工作的补充、更正、取消还是独立请求，针对哪个请求，以及冲突时保留哪个值。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · gogoymh · `Py` · `choice` · `noul` · 调用点 [`goa/agent.py`](https://github.com/gogoymh/git-ontology-agent/blob/HEAD/goa/agent.py)，2026-12-04 模型阅读</sub>

- **[GoEventBus](https://github.com/protocol-lattice/goeventbus)** — 高性能的 Go 事件总线，带一个可选的决策层：当确定性规则和缓存的决策都匹配不上某个事件的状态时，由 Jev（经 OpenRouter 的 Decisions API 调用）从有限的候选集中选出要执行的事件类型，执行本身仍留在总线内部。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · protocol-lattice · `Go` · `choice` · 调用点 [`jev.go`](https://github.com/protocol-lattice/goeventbus/blob/HEAD/jev.go)，2026-11-06 模型阅读</sub>

- **[Gut](https://github.com/vinibrsl/gut)** — 用于 LLM 决策的 Elixir DSL：Gut.feel(subject, question, choices) 返回你给定的某个 Elixir 值，例如应处理某张工单的团队。其 Jev 适配器通过 ReqLLM 以一个 Choice 问题提问；其他适配器可用任意 ReqLLM 模型、Ollama 或你自己的代码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · vinibrsl · `Ex` · `choice` · 调用点 [`lib/gut/req_llm/jev.ex`](https://github.com/vinibrsl/gut/blob/HEAD/lib/gut/req_llm/jev.ex)，2026-11-02 模型阅读</sub>

- **[ha-jev](https://github.com/AboveColin/HA-Jev)** — 一个 Home Assistant 集成：把关于家的类型化答案变成传感器，提供可用于自动化的 noul、choice 和 score 动作，以及一个对话代理。 <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · abovecolin · `Py` · `noul` · `choice` · `score` · 调用点 [`custom_components/jev/services.py`](https://github.com/AboveColin/HA-Jev/blob/HEAD/custom_components/jev/services.py)，2026-09-30 阅读 · ⚠ `疑似 AI 生成` `作者自荐`</sub>

- **[hono-jev-router](https://github.com/yusukebe/hono-jev-router)** — 按语义路由 HTTP 请求 —— 给 Web 框架做的语义路由器。
  <sub>`开源项目` · ★10+ · yusukebe · `TS` · 调用点 [`src/index.ts`](https://github.com/yusukebe/hono-jev-router/blob/HEAD/src/index.ts)，2026-09-22 阅读</sub>

- **[Jev Agent auto Orchestration (JAO)](https://github.com/ysu7120-lab/Jev-Agent-auto-orchestration)** — 一个 Claude Code 插件：每条提示发出前先问 Jev，决定在哪里、由谁、用哪个模型、以多深的程度处理：简单回合交给小模型，普通修改交给中档模型，难题仍由你选的模型在单独会话中回答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · ysu7120-lab · `TS` · `noul` · `choice` · `score` · 调用点 [`plugins/jao-orchestrator/hooks/jev.ts`](https://github.com/ysu7120-lab/Jev-Agent-auto-orchestration/blob/HEAD/plugins/jao-orchestrator/hooks/jev.ts)，2026-12-18 模型阅读</sub>

- **[Jev Chat Jarvis (iOS keyboard)](https://github.com/jev-chat/jev-chat-jarvis-ios)** — Jev Chat Jarvis 的 iOS 键盘版：在任意聊天 App 中复制一条消息，自定义键盘就会显示 Jev 对其意图（`choice`）和风险（`score`）的判断，以及由 Jev 用另一道 `choice` 排序的候选回复，点一下即可插入。可选的扩展通过本地 OCR 读取屏幕。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jev-chat · `Swift` · `choice` · `score` · 调用点 [`Shared/JevJudge.swift`](https://github.com/jev-chat/jev-chat-jarvis-ios/blob/HEAD/Shared/JevJudge.swift)，2026-10-30 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[jev playground (deepdave98)](https://github.com/deepdave98/jev-playground)** — 每周一个的市场销售（GTM）实验，均用 Jev 完成并与 Claude 对比：线索分拣和路由、交易风险、回复分拣、从通话摘要中提取 MEDDPICC 字段、重复账户识别、已流失交易的重新激活，另有一个 MCP 服务器。共享客户端在取整前减去实测的 0.30 分数偏差。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · deepdave98 · `Py` · `noul` · `choice` · `score` · 调用点 [`common/jev.py`](https://github.com/deepdave98/jev-playground/blob/HEAD/common/jev.py)，2026-10-31 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev steer or queue](https://github.com/Larkspur-Wang/Jev_steer_or_queue)** — 面向 Claude Code（以及较弱支持的 Codex CLI）的钩子：在智能体忙碌时你又发来一条消息，由 Jev 判断该如何处理——立即引导当前任务、作为独立请求排队到本轮结束后执行，还是中断并结束本轮。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · Larkspur-Wang · `Py` · `choice` · `noul` · 调用点 [`claude-code/scripts/jev_router.py`](https://github.com/Larkspur-Wang/Jev_steer_or_queue/blob/HEAD/claude-code/scripts/jev_router.py)，2026-11-02 模型阅读</sub>

- **[jev-ai-sdk-form-router](https://github.com/vercel-labs/jev-ai-sdk-form-router)** — 用 Jev 和 AI SDK 把表单提交路由给合适的负责人。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · vercel-labs · `TS` · 调用点 [`components/routing-result.tsx`](https://github.com/vercel-labs/jev-ai-sdk-form-router/blob/HEAD/components/routing-result.tsx)，2026-09-24 阅读</sub>

- **[jev-call-router](https://github.com/rayanweragala/jev-call-router)** — 一个位于 Asterisk 等 PBX 与呼叫目的地之间的 TypeScript 服务：Jev 把来电者说的话归入你定义的路由，服务再把每个答案映射为明确的呼叫动作，因此 Jev 从不直接控制 PBX。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · rayanweragala · `TS` · `choice` · 调用点 [`src/jev.ts`](https://github.com/rayanweragala/jev-call-router/blob/HEAD/src/jev.ts)，2026-12-11 模型阅读</sub>

- **[jev-canvas](https://github.com/gaborishka/jev-canvas)** — 用语音加手指指向在 tldraw 画布上作画：由 Jev 决定动作与目标。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · gaborishka · `JS` · 调用点 [`server/decide.js`](https://github.com/gaborishka/jev-canvas/blob/HEAD/server/decide.js)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-chat-windows-deepseek-jev](https://github.com/Aimark-dai/jev-chat-windows-deepseek-jev)** — Windows 微信回复助手：大模型生成话术、Jev 判断排序，支持可取消的三秒自动发送。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · aimark-dai · `Py` · 调用点 [`core/typesafe_client.py`](https://github.com/Aimark-dai/jev-chat-windows-deepseek-jev/blob/HEAD/core/typesafe_client.py)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[jev-handson](https://github.com/jkf87/jev-handson)** — 韩语实践课程，讲如何把 Jev 接入 Claude Code、Codex 和 OpenClaw。第 2 讲的消息路由器在一次请求中问：走哪条路线（闲聊、任务、不明确或垃圾信息）、交给哪个执行者（Codex、Claude Code、调度器、GPU 服务器或都不合适），再用一个 noul 问执行前是否必须由人确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · jkf87 · `JS` · `choice` · `noul` · 调用点 [`02_라우터/code/mini/router.mjs`](https://github.com/jkf87/jev-handson/blob/HEAD/02_%EB%9D%BC%EC%9A%B0%ED%84%B0/code/mini/router.mjs)，2026-11-12 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-mail-classifier](https://github.com/parth-kp/jev-mail-classifier)** — 用 Jev 给收件箱分类：打标、移动、标记、通知，全部配置驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · parth-kp · `Py` · 调用点 [`jev_mail/providers/typesafe_direct.py`](https://github.com/parth-kp/jev-mail-classifier/blob/HEAD/jev_mail/providers/typesafe_direct.py)，2026-09-22 阅读</sub>

- **[jev-phishing-bench](https://github.com/anisselbd/jev-phishing-bench)** — 在 2000 封钓鱼邮件上对比 Jev 与一个轻量 LLM：准确率、校准度、延迟、成本。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · anisselbd · `Py` · 调用点 [`run_jev.py`](https://github.com/anisselbd/jev-phishing-bench/blob/HEAD/run_jev.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-trip](https://github.com/liaoyuhua/jev-trip)** — 两个大脑，一次旅行。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · liaoyuhua · `TS` · 调用点 [`lib/providers/jev.ts`](https://github.com/liaoyuhua/jev-trip/blob/HEAD/lib/providers/jev.ts)，2026-09-24 阅读</sub>

- **[jevcache](https://github.com/kushals256/jevcache)** — 当 TypeSafe Jev 判断意图相同时，跳过昂贵的 LLM 调用。一个兼容 OpenAI 的本地缓存代理。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · kushals256 · `TS` · 调用点 [`scripts/eval.ts`](https://github.com/kushals256/jevcache/blob/HEAD/scripts/eval.ts)，2026-09-24 阅读</sub>

- **[jevyoumean](https://github.com/syumai/jevyoumean)** — 给任意 CLI 的语义化「你是不是想输入」：用 Jev 匹配子命令。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · syumai · `Go` · 调用点 [`internal/jev/client.go`](https://github.com/syumai/jevyoumean/blob/HEAD/internal/jev/client.go)，2026-09-22 阅读</sub>

- **[Orchvia](https://github.com/masonlee39/orchvia)** — 在你自己的应用里把 Claude Code 和 Codex 智能体组成团队运行。它的可选路由层向可插拔的评判者（Jev 或纯规则）提出 Choice、Noul 和 Score 类型的问题，判断由哪个智能体接手请求；置信度低于 0.85 或差距小于 0.2 时，提议要等人确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · masonlee39 · `Py` · `choice` · `noul` · `score` · 调用点 [`python/src/orchvia/routing.py`](https://github.com/masonlee39/orchvia/blob/HEAD/python/src/orchvia/routing.py)，2026-11-05 模型阅读</sub>

- **[pi-model-router](https://github.com/alexei-led/pi-model-router)** — Pi 编程智能体的模型路由器，可以向 Pi 中注册的分类器（其参考配置用的是 Jev 1.16）在一次请求中最多问四个 choice：当前请求是否开启新任务、哪条已配置的路由适合正在进行的工作、任务的目标，以及所处阶段。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · alexei-led · `TS` · `choice` · 引用文件 [`docs/examples/classifier-catalog.ts`](https://github.com/alexei-led/pi-model-router/blob/HEAD/docs/examples/classifier-catalog.ts)，2026-11-19 模型阅读</sub>

- **[pi-quiet-ask](https://github.com/HyunjunJeon/pi-quiet-ask)** — 把 Jev 作为 pi 编程智能体的安静决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · hyunjunjeon · `TS` · 调用点 [`bench/src/jev_bench/providers/jev.py`](https://github.com/HyunjunJeon/pi-quiet-ask/blob/HEAD/bench/src/jev_bench/providers/jev.py)，2026-09-22 阅读</sub>

- **[RoboDiag Harness](https://github.com/yuebit/robodiag-harness)** — 面向 ROS 2 机器人的诊断工具：由 Jev 把每个请求分为查询、诊断、操作或闲聊，并在诊断时挑选下一个只读的取证工具。代码要求诊断结束前至少有一项健康测试和一次实时测量，再由聊天模型解释证据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · yuebit · `Py` · `choice` · 调用点 [`src/robodiag_jev.py`](https://github.com/yuebit/robodiag-harness/blob/HEAD/src/robodiag_jev.py)，2026-11-01 模型阅读</sub>

- **[SpotAsk](https://github.com/shiquda/spotask)** — 用自己的 API 密钥快速提问的 Mac 菜单栏应用。它的 External Ask 可以让 Jev 这样的决策模型用一个 choice 问题决定问题发往哪里（ChatGPT、Perplexity 等网页 AI、本地 CLI 智能体或桌面应用），再在行内确认，或在置信度高于阈值时直接发送。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · shiquda · `Swift` · `choice` · 调用点 [`Sources/SpotAsk/Decision/DecisionRouting.swift`](https://github.com/shiquda/spotask/blob/HEAD/Sources/SpotAsk/Decision/DecisionRouting.swift)，2026-11-06 模型阅读</sub>

- **[TypeSafe Conversation for Home Assistant](https://github.com/the-sof/home-assistant-typesafe-conversation-agent)** — Home Assistant 的对话代理，用 System One 模型而不是 LLM 来做决定：根据 Jev 对所指意图、设备和数值的类型化回答，由代码解析设备指令和关于家中状态的问题；答案存疑时会追问或回退，而不是猜测。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · the-sof · `Py` · `choice` · `noul` · 调用点 [`custom_components/typesafe_conversation/system_one.py`](https://github.com/the-sof/home-assistant-typesafe-conversation-agent/blob/HEAD/custom_components/typesafe_conversation/system_one.py)，2026-11-07 模型阅读</sub>

- **[typesafe-jev-workflow](https://github.com/GiesN/typesafe-jev-workflow)** — 一个小型异步 LangGraph 工作流：把模拟邮件交给 Jev 做带类型的 Choice（发票或一般邮件），再路由到演示处理器。分类会真实调用 API；处理器只设置去向。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · giesn · `Py` · 调用点 [`src/typesafe_ai_langgraph/typesafe_ai_langgraph_workflow.py`](https://github.com/GiesN/typesafe-jev-workflow/blob/HEAD/src/typesafe_ai_langgraph/typesafe_ai_langgraph_workflow.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[A deep dive into Jev, TypeSafe's System One model](https://flaviocopes.com/jev/)** — 技术密度最高的独立讲解：JS / Python / AI SDK 三种代码、三种应答结构、进阶模式，还诚实列出了模型的失效场景。
  <sub>`教程` · Flavio Copes · `JS` · `Py` · `TS` · `choice` · `score` · `noul`</sub>

- **[BotStory](https://github.com/Incluwin/BotStory)** — 一个 MapleStory v83 服务器，其中自主行动的同伴、居民和市民可以向 Jev 请求可选的类型化判断：没有分类器匹配的聊天意图、对交易报价和组队任务提问的回复、Director 的下一步行动和练级地图、新角色名以及玩家举报。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Incluwin · `Java` · `choice` · `noul` · `score` · 调用点 [`src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java`](https://github.com/Incluwin/BotStory/blob/HEAD/src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java)，2026-12-31 模型阅读</sub>

- **[ComfyUI System One](https://github.com/dante01yoon/ComfyUI-SystemOne)** — ComfyUI 自定义节点：根据类型化判断为工作流分支，比如提示词想要哪种风格、是否对儿童过于血腥、是否提到了真实人物；用一个下拉框就能在 Jev、Laya 和 Cloudflare 的 Clef 之间切换后端。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · dante01yoon · `Py` · `choice` · `noul` · `score` · 调用点 [`systemone/backends.py`](https://github.com/dante01yoon/ComfyUI-SystemOne/blob/HEAD/systemone/backends.py)，2026-11-11 模型阅读</sub>

- **[Cribrix](https://github.com/david96182/cribrix)** — 一个精确优先的 RAG 编排器，让流程可以拒答：Jev 为每个问题选择路由，为检索到的每个片段的相关性打分，判断它是否回答了问题或夹带注入指令，并在返回前逐条核查草拟答案中的论断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · david96182 · `Py` · `choice` · `score` · `noul` · 调用点 [`cribrix/clients/jev.py`](https://github.com/david96182/cribrix/blob/HEAD/cribrix/clients/jev.py)，2026-12-07 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Deterministic Voice IVR](https://github.com/nayeemrahman13/voice-ivr)** — 面向 Pipecat 流水线的语音电话菜单：来电者说话或按键，由 Jev 带概率地识别意图，并可用 noul 和 choice 问题提取细节，语音合成只朗读审定过的话术，开放式分支则转交人工或智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · nayeemrahman13 · `TS` · `choice` · `noul` · 调用点 [`lib/jev.ts`](https://github.com/nayeemrahman13/voice-ivr/blob/HEAD/lib/jev.ts)，2026-12-14 模型阅读 · ⚠ `无许可证`</sub>

- **[Doppio](https://github.com/bigai-nlco/doppio)** — 一个 macOS 全双工语音智能体，边说边听，并在你的应用里操作。Jev 结合截图，从屏幕上的候选项（或「无」）中选出下一步桌面操作，判断请求要达成什么，并放行或拒绝有风险的输入；Jev 不确定时由推理大模型裁决。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bigai-nlco · `Py` · `choice` · 调用点 [`doppio/providers/choices.py`](https://github.com/bigai-nlco/doppio/blob/HEAD/doppio/providers/choices.py)，2026-12-31 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[ElBruno.AI.Decisions](https://github.com/elbruno/ElBruno.AI.Decisions)** — NuGet 上的统一 .NET API，用于分类、路由、按评分标准打分和命题判断，返回概率分布；其中一个包原生调用 Jev 的 POST /v1/systemone，另有调用微软 Foundry 决策模型和通过 Ollama 调用本地模型的包。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · elbruno · `C#` · `choice` · `score` · `noul` · 调用点 [`src/ElBruno.AI.Decisions.Jev/JevClient.cs`](https://github.com/elbruno/ElBruno.AI.Decisions/blob/HEAD/src/ElBruno.AI.Decisions.Jev/JevClient.cs)，2026-11-11 模型阅读</sub>

- **[Email classifier bake-off: spaCy vs Jev vs Claude](https://github.com/oluies/jev-vs-spacy)** — 一个 Braintrust 评测，在同样的两类邮件任务（垃圾邮件识别，以及英语和瑞典语的客服路由）上，用相同的测试行和评分器比较 spaCy 文本分类器、Jev、开源 Laya 模型和 Claude。Jev 通过 Pydantic AI 调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · oluies · `Py` · `choice` · 调用点 [`settings.py`](https://github.com/oluies/jev-vs-spacy/blob/HEAD/settings.py)，2026-12-12 模型阅读</sub>

- **[Example: confidence-gated escalation](https://github.com/kydlikebtc/awesome-jev/blob/main/examples/02-confidence-gate/main.py)** — 带「自动执行或转人工」闸门的路由；策略函数刻意留空 —— 阈值该定在哪，是你的决定。
  <sub>`代码片段` · `Py` · `choice` · 调用点 [`examples/02-confidence-gate/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/02-confidence-gate/main.py)，2026-09-22 阅读 · ⚠ `代码未实测`</sub>

- **[Home Assistant TypeSafe Integration](https://github.com/allenporter/home-assistant-typesafe)** — 一个 Home Assistant 对话集成，用 Jev 处理语音和文字指令：根据类型化回答而非生成文本，对每句话的意图分类、解析目标实体并控制设备。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · allenporter · `Py` · `choice` · `noul` · `score` · 调用点 [`custom_components/typesafe/client.py`](https://github.com/allenporter/home-assistant-typesafe/blob/HEAD/custom_components/typesafe/client.py)，2026-12-25 模型阅读</sub>

- **[Intent Routing with TypeSafe's JEV Model](https://github.com/viniciusfinger/jev-intent-classification)** — 一个客服对话意图分类器：它通过指向 OpenRouter 的 TypeSafe Python SDK 询问 Jev，客户消息的主要意图是什么，并返回意图及其概率分布，路由规则仍可自行配置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · viniciusfinger · `Py` · `choice` · 调用点 [`main.py`](https://github.com/viniciusfinger/jev-intent-classification/blob/HEAD/main.py)，2026-12-12 模型阅读 · ⚠ `无许可证`</sub>

- **[IntentSQL](https://github.com/Amine-LG/IntentSQL)** — 把英语问题变成只读的 SQLite 查询：由代码定位取值、列出选项，Jev 以有限的 choice 在其中挑选（列、筛选、分组、排序、连接），再由代码把这份有类型的计划变成确定的参数化 SQL，并用 noul 和 choice 核对对问题的理解。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Amine-LG · `Py` · `choice` · `noul` · 调用点 [`intentsql/jev.py`](https://github.com/Amine-LG/IntentSQL/blob/HEAD/intentsql/jev.py)，2026-11-14 模型阅读</sub>

- **[Jev Agent Control](https://github.com/krzysztof-cieslak/jev-agent-control)** — OpenCode 插件，在 Plan、Build 和你自己的主智能体之间分派每个请求：Jev 在一次请求中选出处理下一步未完成工作的智能体，并判断所请求的工作是仍可继续、在等用户，还是已经完成，从而在一步完成后自动交接，直到工作做完。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · krzysztof-cieslak · `TS` · `choice` · 调用点 [`src/jev.ts`](https://github.com/krzysztof-cieslak/jev-agent-control/blob/HEAD/src/jev.ts)，2026-11-19 模型阅读</sub>

- **[Jev AI Use Cases](https://medium.com/data-science-in-your-pocket/jev-ai-use-cases-9a87d57ac3b4)** — 逐个用例走一遍 —— 智能体路由、智能体内部的决策层、工单分拣 —— 每个都给出具体的选项集和示例响应。
  <sub>`教程` · Mehul Gupta · `Py` · `choice` · ⚠ `付费墙`</sub>

- **[Jev Chat Gate](https://github.com/pandore/jev-chat-gate)** — 让群聊智能体在有用时无需被 @ 也能加入对话。对每条未 @ 的消息，Jev 回答四个 noul（是否是开放的请求、是否针对他人或情绪激烈、是否已有人回答、智能体能否补充具体内容），再由阈值决定主模型是否可以回复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · pandore · `JS` · `noul` · 调用点 [`src/jev.js`](https://github.com/pandore/jev-chat-gate/blob/HEAD/src/jev.js)，2026-11-18 模型阅读</sub>

- **[Jev for Marketers](https://github.com/brent-phillips/jev-for-marketers)** — 一份面向营销运营决策的 Jev 实操指南，附带一个 Claude 技能和四个可修改的配方：线索分配、素材打标、回复分拣和口径检查；批处理脚本逐行读取 CSV，按每个配方向 Jev 提出选择题、评分题和是非题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · brent-phillips · `Py` · 调用点 [`jev-marketing-decisions/scripts/jev_batch.py`](https://github.com/brent-phillips/jev-for-marketers/blob/HEAD/jev-marketing-decisions/scripts/jev_batch.py)，2026-12-01 模型阅读</sub>

- **[JEV Fuse](https://github.com/0xshikhar/jev-fuse)** — 位于编码智能体和决策模型之间的代理，把概率变成动作。Shell 命令先过禁止名单和允许名单；其余命令要回答四个 noul（是否毁掉数据或历史、泄露密钥、削弱安全），落在不确定区间的就去问用户。它的 MCP 工具还能做路由和上下文裁剪。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0xshikhar · `Py` · `noul` · `choice` · 调用点 [`src/jevfuse/provider/jev.py`](https://github.com/0xshikhar/jev-fuse/blob/HEAD/src/jevfuse/provider/jev.py)，2026-11-22 模型阅读</sub>

- **[Jev Inference Router](https://github.com/sunilmehta-si/jev-inference-router)** — 一个面向本地 GPU 推理的决策层：Jev 在一次调用中为每个聊天请求选择处理方式（本地 Qwen、项目文档检索或追问澄清），判断是否需要上下文以及每份文档的相关程度；由普通 Python 执行策略，并配有熔断、关键词回退、预算和缓存。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sunilmehta-si · `Py` · `choice` · `score` · `noul` · 调用点 [`jev_router/decision.py`](https://github.com/sunilmehta-si/jev-inference-router/blob/HEAD/jev_router/decision.py)，2026-12-26 模型阅读</sub>

- **[Jev on Netlify AI Gateway](https://www.netlify.com/changelog/typesafe-jev-ai-gateway/)** — 在 Netlify function 里零配置调用：直接用官方 SDK，不需要 API key、baseURL 或 provider 配置，按 Netlify credits 计费。
  <sub>`平台集成` · `TS` · `choice`</sub>

- **[Jev Routing](https://github.com/createrW/jev-routing)** — 一个用 Go 编写的多租户 BYOK LLM 网关：对每个请求，Jev 判断用户要求的任务类型并为其难度打分，网关据此把请求路由到相应模型，并用预留账本控制花费。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · createrW · `Go` · `choice` · `score` · 调用点 [`internal/jev/http.go`](https://github.com/createrW/jev-routing/blob/HEAD/internal/jev/http.go)，2026-12-30 模型阅读</sub>

- **[jev-dynamic-ui](https://github.com/felixglush/jev-dynamic-ui)** — 一个银行业务聊天界面，根据客户输入打开对应的预制表单并预先填写：Jev 用选择题从十四种操作中选出一种并填写选项字段，微调模型填写自由文本字段，消息未提及的内容留空。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · felixglush · `TS` · `choice` · `score` · 调用点 [`src/lib/jev/classify.ts`](https://github.com/felixglush/jev-dynamic-ui/blob/HEAD/src/lib/jev/classify.ts)，2026-12-23 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-eval](https://github.com/Shogo-nfrealmusic/jev-eval)** — 第三方在相同条件下对比 Jev 与两款 LLM：为面向日本游客的摄影服务路由预订咨询，共六十条四种语言的合成消息。 <sub>(机翻)</sub>
  <sub>`基准测试` · shogo-nfrealmusic · `TS` · 调用点 [`src/jev.ts`](https://github.com/Shogo-nfrealmusic/jev-eval/blob/HEAD/src/jev.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-inbox-queue](https://github.com/tusharck/jev-inbox-queue)** — 用 Jev（TypeSafe System One）把收件箱变成一个简短的行动队列。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tusharck · `Py` · 调用点 [`inbox_queue/classify.py`](https://github.com/tusharck/jev-inbox-queue/blob/HEAD/inbox_queue/classify.py)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-vs-cosine](https://github.com/Madheshvivekanandan/jev-vs-cosine)** — 一个可复现的基准测试：询问 Jev 每条消息属于 Banking77 中的哪个意图，并与普通嵌入余弦相似度、交叉编码器重排器以及小型逻辑回归分类器比较，分有无标注样例两种情况，另含刁钻问题和印式英语探针。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · Madheshvivekanandan · `Py` · `choice` · 调用点 [`app/clients/typesafe_jev_decider.py`](https://github.com/Madheshvivekanandan/jev-vs-cosine/blob/HEAD/app/clients/typesafe_jev_decider.py)，2026-12-28 模型阅读</sub>

- **[JevT++](https://github.com/wiatrM/jevtpp)** — 一个 C++20 库，通过编译期模式把运行时的文本、JSON 或对象转换为枚举、布尔值和分数，提供完整概率分布并支持显式弃权。可在进程内运行本地 Laya 模型（ONNX Runtime 或 ggml），也可通过可选的远程后端调用 Jev；附带延迟指标和马里奥游戏演示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · wiatrm · `C++` · 调用点 [`include/jevt/remote.hpp`](https://github.com/wiatrM/jevtpp/blob/HEAD/include/jevt/remote.hpp)，2026-10-24 模型阅读</sub>

- **[judgekit](https://github.com/lexingtonhibiki/judgekit)** — Python 库和命令行工具：用一个 YAML 任务（classify、route、score 或 verify）先跑免费的本地关键词规则，再交给模型。它的 TypeSafe 提供方对每条输入只问 Jev 一个问题：在任务标签里做 choice、按刻度给 score，或者为 verify 问一个 noul。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lexingtonhibiki · `Py` · `choice` · `score` · `noul` · 调用点 [`judgekit/providers/typesafe.py`](https://github.com/lexingtonhibiki/judgekit/blob/HEAD/judgekit/providers/typesafe.py)，2026-11-15 模型阅读</sub>

- **[langchain-typesafe](https://docs.langchain.com/oss/python/integrations/providers/typesafe)** — LangChain 集成：一个分类器，外加用于模型路由、以及在高风险工具调用执行前拦截它的实验性 middleware。
  <sub>`平台集成` · `Py` · `choice` · `score` · `noul` · ⚠ `需早期访问`</sub>

- **[langgraph-jev-router](https://github.com/JTankariya/langgraph-jev-router)** — 一个 Python 包，把 Jev 放在现有的 LangGraph 路由器前面：用一个 choice 问题为新的用户消息选路由，只有 Jev 有把握时才由它决定；置信度低、出错、未知路由以及对话中途的消息都交给你原有的路由器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · JTankariya · `Py` · `choice` · 调用点 [`src/langgraph_jev_router/backends.py`](https://github.com/JTankariya/langgraph-jev-router/blob/HEAD/src/langgraph_jev_router/backends.py)，2026-11-24 模型阅读</sub>

- **[OpenClaw + Jev](https://github.com/Hyper-AI-Lab/openclaw-jev)** — 一个面向 OpenClaw 智能体的控制平面：Jev 把每条 Slack 消息路由到其所属的工作，Jev 不确定时交给 LLM 分析器，每次执行都作为持久的 Temporal 工作流运行，并在到达用户前由独立评估器审核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Hyper-AI-Lab · `Py` · `choice` · `score` · `noul` · 调用点 [`app/decisions/jev.py`](https://github.com/Hyper-AI-Lab/openclaw-jev/blob/HEAD/app/decisions/jev.py)，2027-01-01 模型阅读</sub>

- **[pi-sieve](https://github.com/risingpresage/pi-sieve)** — 一组 Pi 编程智能体扩展：语义路由、由 Jev 或 Clef 决定保留哪些历史内容的上下文压缩、持久标签页和一套防护工具，把 Pi 的分类器问题映射为 Jev 的是非题、选择题和打分题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · risingpresage · `TS` · `noul` · `choice` · `score` · 调用点 [`src/classifier-adapter.ts`](https://github.com/risingpresage/pi-sieve/blob/HEAD/src/classifier-adapter.ts)，2026-12-21 模型阅读</sub>

- **[question-kit](https://github.com/Engid/question-kit)** — 面向 Jev 的 TypeScript 构件库，Python 移植版在预览中；其中包括一个服务智能体：你把服务描述成数据，由代码执行流程，Jev 读取客户的每一轮发言，判断意图、某一步需要的值以及流程没写明的判断，每个结论都要过置信度关卡。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Engid · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/question-kit/core/typesafe.ts`](https://github.com/Engid/question-kit/blob/HEAD/packages/question-kit/core/typesafe.ts)，2026-11-11 模型阅读</sub>

- **[Skarva](https://github.com/david-lockley/Skarva)** — 一个类似 Figma 的画布，用来搭建 AI 智能体工作流：你把积木连起来，在每个分支处，应用根据相连的积木生成一道选择题，问 Jev 该走哪条路，例如上网调研，或生成 Word、Excel 文件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · david-lockley · `Rs` · `choice` · 调用点 [`src/jev.rs`](https://github.com/david-lockley/Skarva/blob/HEAD/src/jev.rs)，2026-12-12 模型阅读</sub>

- **[todo-jev](https://github.com/maker-KK/todo-jev)** — 一个在 AI 代理行动前选择处理路径的任务路由实验：它问 Jev 某个请求属于哪种任务类型或适合哪项专项技能、能否不用大模型在本地处理，然后把请求交给本地规则、技能或基础模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · maker-KK · `Py` · `choice` · `noul` · 调用点 [`app/classifier.py`](https://github.com/maker-KK/todo-jev/blob/HEAD/app/classifier.py)，2026-12-06 模型阅读</sub>

- **[Using TypeSafe Jev with the AI SDK](https://vercel.com/kb/guide/typesafe-jev-and-ai-sdk)** — Vercel 最完整的实操指南：单问题与多问题调用、按概率阈值路由，以及用 mock evaluation 模型写单元测试。
  <sub>`教程` · `TS` · `noul` · `choice` · `score`</sub>

- **[utsuwa](https://github.com/3208noname-arch/utsuwa)** — 一个让在 Obsidian 笔记库中用 Markdown 定义性格的智能体常驻 Discord 闲聊的框架：由 Jev 决定是否回复、回复草稿是否自洽且值得发送，以及哪些约定已经兑现，LLM 只负责撰写文字。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 3208noname-arch · `Py` · `choice` · `noul` · 调用点 [`harness/api.py`](https://github.com/3208noname-arch/utsuwa/blob/HEAD/harness/api.py)，2026-12-28 模型阅读</sub>

- **[Wingman](https://github.com/chyiiiiiiiiiiii/jev-wingman)** — 一个 macOS 菜单栏助手，读取你面前的聊天并给出三条回复建议：由 Jev 判断消息想要什么、是否需要回复、多快回复以及哪种回复方式合适，再由 LLM 撰写回复；你选一条并自己按回车发送。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · chyiiiiiiiiiiii · `Swift` · `choice` · `noul` · 调用点 [`Sources/Wingman/Brain.swift`](https://github.com/chyiiiiiiiiiiii/jev-wingman/blob/HEAD/Sources/Wingman/Brain.swift)，2026-12-27 模型阅读</sub>

- **[Jev router: how model routing works, and 16 routers compared](https://madewithjev.com/jev-router)** — 讲解用 Jev 在花钱之前判断下一轮该用哪个模型、工具或 skill 的路由器，说明先降级再升级为什么可能比不路由更贵，并对比了 16 个面向 Claude Code、Codex 和 OpenRouter 的路由器。 <sub>(机翻)</sub>
  <sub>`文章` · Jon Kraayenbrink · ⚠ `作者自荐`</sub>

- **[jevai.org community showcase cases](https://www.jevai.org/cases)** — 九个社区演练场景：意图路由、发票分类、新闻过滤、商品打标、内容审核、主张核验、CSV 校验等。
  <sub>`开源项目` · ⚠ `宣称未核实`</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
