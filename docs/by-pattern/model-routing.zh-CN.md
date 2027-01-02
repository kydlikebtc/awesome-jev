# 模型路由

<sub>[awesome-jev](../../README.zh-CN.md) · [English](model-routing.md)</sub>

_选择由哪个下游模型或档位处理请求。_

这个决策的全部已收录例子 —— 共 172 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#模型路由)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=model-routing&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#model-routing)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#model-routing)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 2 · 调用点 159 · 接口形态 5 · 仅示例 2 · 独立报告 0 · 负面结果 1 · 未引用文件 6。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [Cookbook: Structured data extraction cascade](https://docs.typesafe.ai/cookbooks/sde_cascade) <sub>`官方文档` · `Py`</sub>
- [Pattern: Intent routing](https://docs.typesafe.ai/patterns/intent-routing) <sub>`官方文档` · `Py` · `choice`</sub>

## 本仓库的示例

本仓库没有这个模式的示例；已有的示例见 [`examples/`](../../examples/)。 <sub>(机翻)</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

- **[Cookbook: Structured data extraction cascade](https://docs.typesafe.ai/cookbooks/sde_cascade)** ⭐ — 「小模型 → 校验 → 推理模型」的两段级联，用一小部分成本拿到接近大推理模型的质量。
  <sub>`官方文档` · `Py`</sub>

- **[Pattern: Intent routing](https://docs.typesafe.ai/patterns/intent-routing)** ⭐ — 对进来的请求做分类，路由到足够用的最便宜那个处理方：确定性代码、专用 LLM、或人。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[@langchain/typesafe](https://github.com/langchain-ai/langchainjs)** — LangChain 集成的 JavaScript 对应版本，分类器与 middleware 形状一致。
  <sub>`平台集成` · ★10k+ · `TS` · `choice` · `score` · `noul` · 调用点 [`libs/providers/langchain-typesafe/src/classifier.ts`](https://github.com/langchain-ai/langchainjs/blob/HEAD/libs/providers/langchain-typesafe/src/classifier.ts)，2026-11-19 模型阅读</sub>

- **[AgentScope](https://github.com/agentscope-ai/agentscope)** — 多智能体框架，其分类器模型包括 Jev：JevClassifierModel 通过 TypeSafe 的 Python SDK 把二元、choice 和 score 问题发给 System One；ModelRouter 中间件在每次回复时让分类器做一个 choice，选出由哪个聊天模型作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10k+ · agentscope-ai · `Py` · `choice` · `noul` · `score` · 调用点 [`src/agentscope/classifier/_jev/_model.py`](https://github.com/agentscope-ai/agentscope/blob/HEAD/src/agentscope/classifier/_jev/_model.py)，2026-11-12 模型阅读</sub>

- **[claude-code-templates: three Jev plugins](https://github.com/davila7/claude-code-templates)** — 三个可独立安装的 Claude Code 插件 —— 护栏、模型路由、技能推荐 —— 各自带 hook 和测试。
  <sub>`插件` · ★10k+ · `Py` · `TS` · `choice` · `score` · `noul` · 调用点 [`scripts/jev-spike.mjs`](https://github.com/davila7/claude-code-templates/blob/HEAD/scripts/jev-spike.mjs)，2026-09-22 阅读</sub>

- **[Hindsight](https://github.com/hindsightai/hindsight)** — 智能体记忆服务器，可以把两件事交给决策模型：对召回候选逐条提一个 Noul 问题来重排，并可选地剔除无用和重复的记忆；在 LLM 处理之前，先用 Choice 问题判定简单的整合情形。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10k+ · vectorize-io · `Py` · `noul` · `choice` · 调用点 [`hindsight-api-slim/hindsight_api/engine/decision_model.py`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-api-slim/hindsight_api/engine/decision_model.py)，2026-11-05 模型阅读</sub>

- **[oh-my-pi](https://github.com/can1357/oh-my-pi)** — 深度整合 IDE 的编程智能体。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10k+ · can1357 · `TS` · 调用点 [`packages/ai/src/judgment/native.ts`](https://github.com/can1357/oh-my-pi/blob/HEAD/packages/ai/src/judgment/native.ts)，2026-11-05 模型阅读</sub>

- **[openwork](https://github.com/different-ai/openwork)** — Claude Cowork 的开源替代品，基于 opencode 构建。它的网关在 Auto 路由中为每个 Smart Router 任务向 Jev 提一个 Score 问题，再为思考强度提一个，然后按回答路由提示；没有 TypeSafe 密钥时走后备路由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10k+ · different-ai · `TS` · `score` · 调用点 [`ee/apps/gateway/src/auto-router/jev.ts`](https://github.com/different-ai/openwork/blob/HEAD/ee/apps/gateway/src/auto-router/jev.ts)，2026-11-05 模型阅读</sub>

- **[Harness](https://github.com/autonomous-ai/openharness)** — 在多台机器上并排运行 Claude Code、Codex 等编码智能体的指挥中心。它的 ⌘B 路由器通过 OpenRouter 的 Decisions API，在一次请求里用 Choice 问题询问 Jev 1.13：新任务该交给哪个会话、哪个项目和哪个智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · autonomous-ai · `TS` · `choice` · 调用点 [`cli/src/lib/jev/jevClient.ts`](https://github.com/autonomous-ai/openharness/blob/HEAD/cli/src/lib/jev/jevClient.ts)，2026-11-05 模型阅读</sub>

- **[hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills)** — 九个 agent 技能加一个 CLI，覆盖模型路由、记忆过滤、对话轮保留、多选一技能选择和下一步动作决策。
  <sub>`插件` · ★1k+ · `Py` · `choice` · `score` · `noul` · 调用点 [`jevkit/client.py`](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py)，2026-09-22 阅读 · ⚠ `实测后未采用`</sub>

- **[agent-router](https://github.com/nidhi-singh02/agent-router)** — 为任务挑选编程智能体、模型和推理强度并在 Herdr 中启动它的命令行工具：先用固定规则按额度和共享账号 40% 的保留量筛选，再由 Jev 给剩下的排序并选定强度；遇到重要任务而把握不足时，交回给你选。支持 Cursor、Claude Code、Codex 或 OpenCode。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · nidhi-singh02 · `TS` · 调用点 [`packages/router/src/semantic/typesafe-client.ts`](https://github.com/nidhi-singh02/agent-router/blob/HEAD/packages/router/src/semantic/typesafe-client.ts)，2026-09-22 阅读</sub>

- **[Astra-Ares](https://github.com/miuuyy/Astra-Ares)** — 运行一个打过补丁的 Codex CLI：Jev 读取有限的任务上下文，用两个 choice 选出 GPT-6 下一次回复的推理力度，以及这个力度持续几次回复（1、2、5 或 10）；GPT-6 改变推理力度不会破坏提示缓存。属于实验性的参考实现。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · miuuyy · `JS` · 调用点 [`src/jev.mjs`](https://github.com/miuuyy/Astra-Ares/blob/HEAD/src/jev.mjs)，2026-09-24 阅读</sub>

- **[Claude Model Router](https://github.com/alexei-led/claude-router)** — Claude Code 模组：根据分类器的建议为每一轮对话和每个子智能体选择模型和推理强度。默认分类器是 Jev：一个 choice 判断档位，另一个判断本轮的活动类型，每隔几次请求重新询问。也可以改用 Clef、OpenAI 或本地 Ollama 模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · alexei-led · `JS` · `choice` · 调用点 [`lib/classifier-apis.mjs`](https://github.com/alexei-led/claude-router/blob/HEAD/lib/classifier-apis.mjs)，2026-10-31 模型阅读</sub>

- **[Claude x Jev](https://github.com/charlesdove977/claude-x-jev)** — Claude Code 技能及配套命令：由 Jev（经 OpenRouter）负责分拣，Claude 负责写作。可以批量分类、核查或打分，只把不确定的条目交给 Claude，核对 Claude 的草稿，并用 PreToolUse 钩子把关工具调用，询问该调用能否撤销、是否服务于当前任务。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · charlesdove977 · `Py` · `choice` · `noul` · `score` · 调用点 [`skill/scripts/jev.py`](https://github.com/charlesdove977/claude-x-jev/blob/HEAD/skill/scripts/jev.py)，2026-10-30 模型阅读 · ⚠ `营销内容`</sub>

- **[decision-cascade](https://github.com/slavabars/decision-cascade)** — 一个本地决策引擎，思路与 Jev 相同：训练好的决策头在你自己的硬件上回答 noul、choice 和 score 问题，给出校准过的概率，只有不确定的问题才升级给远程模型。其服务器按 Jev 的请求格式响应 POST /v1/systemone。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · slavabars · `Py` · `noul` · `choice` · `score` · 引用文件 [`api/server/main.py`](https://github.com/slavabars/decision-cascade/blob/HEAD/api/server/main.py)，2026-11-12 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[distill](https://github.com/samuelfaj/distill)** — 面向 Grok、Codex 订阅及任何兼容 OpenAI 协议的模型的编程智能体 harness 和 TUI，目标是少花 token。模型档位的推理力度保持默认的 auto 时，由 Jev 为每次调用挑选推理力度；客户端默认经 OpenRouter 调用 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · samuelfaj · `Rs` · 调用点 [`crates/codegen/distill-workspace/src/jev/client.rs`](https://github.com/samuelfaj/distill/blob/HEAD/crates/codegen/distill-workspace/src/jev/client.rs)，2026-09-22 阅读</sub>

- **[Herdr-Jev](https://github.com/flaviomartil/herdr-jev)** — 一个面向 Herdr 和 AI-Harness 的插件，为编程智能体的回合做路由：Jev 给每个任务的难度和范围打分，选出意图以及要用的工具或技能，其他问题则把关代码差异、读取智能体窗格状态，然后再把工作交给带独立评审的执行模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · flaviomartil · `TS` · `score` · `choice` · `noul` · 调用点 [`src/routing/questions.ts`](https://github.com/flaviomartil/herdr-jev/blob/HEAD/src/routing/questions.ts)，2026-11-28 模型阅读</sub>

- **[HiRoute](https://github.com/higress-group/HiRoute)** — 一款面向 Codex、Claude Code 等智能体的桌面路由器，把日常轮次交给经济型模型，复杂工作交给主力模型：由 Jev 等决策模型为每一轮的难易程度和类别打分，信任级别决定新模型需要达到的门槛。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · higress-group · `Rs` · `TS` · `Py` · `score` · `choice` · 调用点 [`decision-extensions/extensions/jev-decider/jev_decider/settings.py`](https://github.com/higress-group/HiRoute/blob/HEAD/decision-extensions/extensions/jev-decider/jev_decider/settings.py)，2026-12-25 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-codex-router](https://github.com/0xNatoshi/jev-codex-router)** — 先让 Jev 判断这一轮编程任务有多难，再决定模型档位、推理深度和速度模式。
  <sub>`插件` · ★100+ · `JS` · `choice` · `score` · 调用点 [`server/jev_server.py`](https://github.com/0xNatoshi/jev-codex-router/blob/HEAD/server/jev_server.py)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[jev-eval-agent](https://github.com/vinilana/jev-eval-agent)** — 一个把评测工作通过类型化决策来路由的智能体。
  <sub>`开源项目` · ★100+ · vinilana · `TS` · 调用点 [`agent/lib/jev-router.ts`](https://github.com/vinilana/jev-eval-agent/blob/HEAD/agent/lib/jev-router.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-review](https://github.com/devagrawal09/jev-review)** — 代码审查前先过一遍 Jev，把高风险改动挑出来，再交给更贵的大模型或人。带本地看板。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · `score` · `noul` · 调用点 [`src/review/codebase-judgments.ts`](https://github.com/devagrawal09/jev-review/blob/HEAD/src/review/codebase-judgments.ts)，2026-09-22 阅读</sub>

- **[jev-router](https://github.com/gargpratyush/jev-router)** — 为 Claude Code 和 OpenAI Codex 做逐轮模型路由：每当用户开始新的一轮，Jev 从账户可用的模型中选出档位，并为任务复杂度、所需推理和工具复杂度打分；启动器随后用选中的模型运行真正的 CLI，保留其登录、工具和会话。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · gargpratyush · `JS` · `choice` · `score` · 调用点 [`src/router.mjs`](https://github.com/gargpratyush/jev-router/blob/HEAD/src/router.mjs)，2026-12-03 模型阅读</sub>

- **[jevrouter](https://github.com/BillionsBobby/JevRouter)** — 面向模型、工具和子智能体的路由器。
  <sub>`开源项目` · ★100+ · billionsbobby · `TS` · 调用点 [`functions/api/jev.js`](https://github.com/BillionsBobby/JevRouter/blob/HEAD/functions/api/jev.js)，2026-09-22 阅读</sub>

- **[Keel](https://github.com/codejunkie99/keel)** — 本地优先的 macOS 编程工作区（Rust），运行 Claude Code、Codex 等编程智能体。对新任务，可选的 Jev 选择器用一个 `choice` 在已安装的提供方与模型路线及 `escalate` 之间选择，并对每条路线问一个 `noul`（它是否直接有助于完成任务？）；宿主校验所选路线，不通过则回退。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · codejunkie99 · `Rs` · `choice` · `noul` · 调用点 [`crates/jev-core/src/lib.rs`](https://github.com/codejunkie99/keel/blob/HEAD/crates/jev-core/src/lib.rs)，2026-10-29 模型阅读</sub>

- **[Yielded Agent](https://github.com/yielded-dev/agent)** — 基于 Effect 与 Effect AI 的 TypeScript 持久化智能体线程运行时。它的 AutoModel 在创建线程时通过 Decision.classify 询问决策模型：应用描述的哪个模型配置合适，并在之后的运行中沿用这一选择；文档示例使用 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · yielded-dev · `TS` · `choice` · 引用文件 [`docs/snippets/travel-planner/auto-model.ts`](https://github.com/yielded-dev/agent/blob/HEAD/docs/snippets/travel-planner/auto-model.ts)，2026-11-05 模型阅读</sub>

- **[AI 海龟汤 (AI Turtle Soup)](https://github.com/zerotang05/situation-puzzle)** — 由 Jev 主持的海龟汤推理游戏：玩家的每个提问由 choice 回答“是、否或无关”，写下的还原被判为“还原成功、接近或尚未”，投稿的题目先经审核再进入公开题库。置信度低于阈值的判定交给 MiniMax 模型重判。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zerotang05 · `TS` · `choice` · 调用点 [`packages/jev/src/config.ts`](https://github.com/zerotang05/situation-puzzle/blob/HEAD/packages/jev/src/config.ts)，2026-11-12 模型阅读</sub>

- **[Codex Jev Router](https://github.com/suenot/codex-jev-router)** — 使用 Jev 的 Choice 和 Noul 判断简短任务摘要，为 Codex 子代理选择模型与推理档位；不确定时回退到 Sol。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · suenot · `JS` · `choice` · `noul` · 调用点 [`src/router.mjs`](https://github.com/suenot/codex-jev-router/blob/HEAD/src/router.mjs)，2026-09-24 阅读 · ⚠ `疑似 AI 生成` `作者自荐`</sub>

- **[Codex Sift](https://github.com/romanmeclazcke/codex-sift)** — 面向 OpenAI Codex CLI 的模型路由器：每个用户回合，Jev 判断这是哪类回合、有多难，以及是否需要诊断、先做计划、涉及很多文件或认证、支付等敏感区域；YAML 策略再把这些答案换成便宜、中等或最强的模型通道。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · romanmeclazcke · `TS` · `choice` · `score` · `noul` · 调用点 [`src/jev.ts`](https://github.com/romanmeclazcke/codex-sift/blob/HEAD/src/jev.ts)，2026-11-28 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[dsh-jev-plugin](https://github.com/jackie-cqz/dsh-jev-plugin)** — DeepSeek Harness 插件：把 Jev 的 noul、choice 和 score 作为工具提供给智能体，还可以把 Jev 用作执行前的风险关卡（对风险等级打分，据此拒绝工具调用、请求批准或放行）、工具结果的复核以及模型路由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jackie-cqz · `TS` · `noul` · `choice` · `score` · 调用点 [`src/client.ts`](https://github.com/jackie-cqz/dsh-jev-plugin/blob/HEAD/src/client.ts)，2026-11-08 模型阅读</sub>

- **[Hermes Switchyard](https://github.com/bgrablin/hermes-switchyard)** — Hermes Agent 插件，把会话中的小决策交给 Jev，并在你设定的范围内依据答案行动：每一轮需要多少推理力度、加载哪个技能、计算机操作中点击哪个控件，以及对历史会话搜索结果重新排序；每次决策都会留下本地记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · bgrablin · `Py` · `choice` · `noul` · `score` · 调用点 [`hermes_switchyard/client.py`](https://github.com/bgrablin/hermes-switchyard/blob/HEAD/hermes_switchyard/client.py)，2026-11-07 模型阅读</sub>

- **[james_library](https://github.com/topherchris420/james_library)** — R.A.I.N. Lab：一个实验性的科学智能体架构，把快速的本地判断、独立的概率判断与推理分离开来。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · topherchris420 · `Rs` · 调用点 [`james_library/judgment/typesafe.py`](https://github.com/topherchris420/james_library/blob/HEAD/james_library/judgment/typesafe.py)，2026-09-24 阅读 · ⚠ `已归档`</sub>

- **[Jev Agent auto Orchestration (JAO)](https://github.com/ysu7120-lab/Jev-Agent-auto-orchestration)** — 一个 Claude Code 插件：每条提示发出前先问 Jev，决定在哪里、由谁、用哪个模型、以多深的程度处理：简单回合交给小模型，普通修改交给中档模型，难题仍由你选的模型在单独会话中回答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · ysu7120-lab · `TS` · `noul` · `choice` · `score` · 调用点 [`plugins/jao-orchestrator/hooks/jev.ts`](https://github.com/ysu7120-lab/Jev-Agent-auto-orchestration/blob/HEAD/plugins/jao-orchestrator/hooks/jev.ts)，2026-12-18 模型阅读</sub>

- **[jev-auto-router](https://github.com/miniLV/Jev-Auto-Router)** — 实验性的逐次调用 GPT 模型路由，通过 Jev 与一个本地 Rescue 层为 Codex 服务。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · minilv · `TS` · 调用点 [`src/codex-router/jev.ts`](https://github.com/miniLV/Jev-Auto-Router/blob/HEAD/src/codex-router/jev.ts)，2026-11-05 模型阅读</sub>

- **[jev-blindspot](https://github.com/jsk4581/jev-blindspot)** — 一个侧边栏助手，帮你找出提示词中的盲点。适用于 Claude Code 与 Codex CLI。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jsk4581 · `TS` · 调用点 [`scripts/gate-tune.mjs`](https://github.com/jsk4581/jev-blindspot/blob/HEAD/scripts/gate-tune.mjs)，2026-09-24 阅读</sub>

- **[jev-demo](https://github.com/soyjorgepilo/jev-demo)** — 三个西班牙语演示，展示同一模式：Jev 决策、代码执行。Jira 工单分诊，按结果直接应用、标记复核或升级；预检扫描先标出有问题的函数，再只让 Claude 解释这些函数；PR 路由把每个 pull request 分给规则、Haiku 或 Sonnet。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · soyjorgepilo · `TS` · `choice` · `noul` · `score` · 调用点 [`shared/jev.ts`](https://github.com/soyjorgepilo/jev-demo/blob/HEAD/shared/jev.ts)，2026-11-04 模型阅读 · ⚠ `仅一次提交` `无许可证` `需第三方密钥`</sub>

- **[jev-effort-router](https://github.com/AlphaPerseii3000/jev-effort-router)** — Hermes Agent 插件：每一轮都向 Jev 问两个 choice，哪个模型档位、哪种推理强度适合当前任务，然后改写请求；置信度护栏会削弱不可靠的答案，每次路由或跳过都有记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · AlphaPerseii3000 · `Py` · `choice` · 调用点 [`client.py`](https://github.com/AlphaPerseii3000/jev-effort-router/blob/HEAD/client.py)，2026-11-13 模型阅读</sub>

- **[jev-engineering](https://github.com/eugeniughelbur/jev-engineering)** — Claude Code 的 PreToolUse 门禁：先用正则硬规则和只读白名单，再用一个 Noul 和一个 Choice 判定放行、询问或拒绝，明确安全的命令无需权限确认。附 Codex、Cursor、OpenCode 适配和 review-router GitHub Action。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · eugeniughelbur · `Py` · `noul` · `choice` · 调用点 [`jev_gate.py`](https://github.com/eugeniughelbur/jev-engineering/blob/HEAD/jev_gate.py)，2026-09-28 阅读 · ⚠ `作者自荐`</sub>

- **[jev-for-all](https://github.com/emirbartu/jev-for-all)** — 通过一套共享的决策约定把 Jev 接入 OpenCode、Claude Code、Hermes 和 pi：Jev 根据首条提示选择模型档位，判断该加载哪个技能、某一步需要哪些工具，并可启动不带技能和 MCP 服务器的精简会话。Jev 响应慢或拿不准时，它什么也不做。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · emirbartu · `TS` · `choice` · `noul` · 调用点 [`src/jev.ts`](https://github.com/emirbartu/jev-for-all/blob/HEAD/src/jev.ts)，2026-11-02 模型阅读</sub>

- **[jev-kit](https://github.com/jonathanavis96/jev-kit)** — 一套 Claude Code 工具包：PreToolUse 守卫先用免费的代码预筛放行约 93% 的工具调用，其余交给 Jev 判断（放行、警告、改写或拦截，出错时默认放行）；还能为子 Agent 选择合适的规格，并把 Jev 接入文件搜索、浏览和代码审阅。作者报告浏览器任务 9/9 成功，Claude 花费仅 0.0008 美元。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jonathanavis96 · `Py` · `choice` · `noul` · 调用点 [`vendor/jev-ultrafast/jev_ultrafast/model.py`](https://github.com/jonathanavis96/jev-kit/blob/HEAD/vendor/jev-ultrafast/jev_ultrafast/model.py)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-mcp](https://github.com/burnigtm/jev-mcp)** — 把 TypeSafe Jev 接入 Cursor、Codex 等任意 MCP 客户端编码流程的 MCP 服务器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · burnigtm · `TS` · 调用点 [`src/typesafe.ts`](https://github.com/burnigtm/jev-mcp/blob/HEAD/src/typesafe.ts)，2026-09-24 阅读</sub>

- **[jev-opus](https://github.com/WXK-AI/jev-opus)** — 让 Claude Code 在 Opus 5.5 上运行，并由 Jev 在每次收到提示和每批工具调用之后重新选择推理强度（测试失败时调高，通过后调回），以逐条消息的强度声明发送，从而保住提示缓存。可作为本地网关或无界面驱动器使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · wxk-ai · `TS` · 调用点 [`dist/config.js`](https://github.com/WXK-AI/jev-opus/blob/HEAD/dist/config.js)，2026-10-24 模型阅读</sub>

- **[jev-pilot](https://github.com/akramovic1/jev-pilot)** — Claude Code 插件，在每一轮开始前就提示词询问 Jev：需要多大的推理力度、子智能体该用哪个模型和力度、应直接做、委派还是并行，以及适用哪一个技能。工具调用屡次失败时，它会把力度上调一次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · akramovic1 · `TS` · `choice` · `noul` · 调用点 [`hooks/model-router.policy.ts`](https://github.com/akramovic1/jev-pilot/blob/HEAD/hooks/model-router.policy.ts)，2026-11-04 模型阅读</sub>

- **[jev-router](https://github.com/prismhq/jev-router)** — 开源 LLM 路由器，在 LiteLLM 之上用 Jev 选模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · prismhq · `Py` · 调用点 [`jev_router/deciders.py`](https://github.com/prismhq/jev-router/blob/HEAD/jev_router/deciders.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-router](https://github.com/hyspacex/jev-router)** — 面向编程智能体和 OpenAI 兼容客户端的自托管模型路由器。新任务开始时，它在一次调用里问 Jev：任务类型（choice）、难度（score），以及答错是否会造成损害、是否需要忠实于原文（noul）；再由 YAML 规则为整个会话选定模型和推理强度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · hyspacex · `Py` · `choice` · `score` · `noul` · 调用点 [`src/jev_router/deciders/jev.py`](https://github.com/hyspacex/jev-router/blob/HEAD/src/jev_router/deciders/jev.py)，2026-11-13 模型阅读</sub>

- **[jev-router](https://github.com/rajdhakad9826/jev-router)** — LLM 路由器：用 TypeSafe Jev 做快速分类，而不是再调一次 LLM，为每个查询挑出能胜任的最便宜模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · rajdhakad9826 · `TS` · 调用点 [`src/jev/classifier.ts`](https://github.com/rajdhakad9826/jev-router/blob/HEAD/src/jev/classifier.ts)，2026-09-24 阅读</sub>

- **[jev-router (dirien)](https://github.com/dirien/jev-router)** — 面向 Claude Code 和 Codex CLI 的本地直通代理：每当人写一条消息，Jev 就判断这项工作需要哪一档模型（一个 Choice），并可选用是非题守护高风险操作和试图指定路由的文字；同一会话内只升不降，以保护提示缓存。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · dirien · `JS` · `choice` · `noul` · 调用点 [`src/jev.mjs`](https://github.com/dirien/jev-router/blob/HEAD/src/jev.mjs)，2026-11-02 模型阅读</sub>

- **[jev-router (dominicrico)](https://github.com/dominicrico/jev-router)** — Claude Code 插件，把每条提示、每个步骤和每个子智能体交给能胜任的最便宜的 Claude 模型（Haiku、Sonnet、Opus 或 Fable），并限制推理强度：由 Jev 以 Choice 选出模型和强度，提示框上方的实时横条显示每次选择。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · dominicrico · `TS` · `choice` · 调用点 [`hooks/register.tsx`](https://github.com/dominicrico/jev-router/blob/HEAD/hooks/register.tsx)，2026-11-02 模型阅读</sub>

- **[jev-router (effort edition)](https://github.com/globalmpc/jev-router-effort)** — 一个本地代理，把编程命令行工具（Claude Code、Codex、Antigravity、GLM）的每一轮交给够用且最便宜的模型和推理强度：它把提示、任务上下文和可用模型发给 Jev，由 Jev 选出档位和推理强度并给任务复杂度打分；任何失败都保留当前模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · globalmpc · `JS` · `choice` · `score` · 调用点 [`src/router.mjs`](https://github.com/globalmpc/jev-router-effort/blob/HEAD/src/router.mjs)，2026-11-27 模型阅读</sub>

- **[jev-use](https://github.com/shitianfang/jev-use)** — 一个智能体插件：把不需要文本输出的步骤交给 Jev，而不是主模型。
  <sub>`插件` · ★10+ · shitianfang · `JS` · 调用点 [`src/backends/typesafe.ts`](https://github.com/shitianfang/jev-use/blob/HEAD/src/backends/typesafe.ts)，2026-09-22 阅读</sub>

- **[JevAgentHarness](https://github.com/JevAgentHarness/JevAgentHarness)** — 一个给编程智能体用的本地 OpenAI 兼容代理：每一步之前问 Jev，智能体的下一步是例行还是困难，再把它交给便宜或强的模型；可选的决策点还能预测工具、接受完成、标出卡住的智能体，或让高风险命令再过一遍。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · JevAgentHarness · `Py` · `choice` · 调用点 [`src/jevagentharness/decision.py`](https://github.com/JevAgentHarness/JevAgentHarness/blob/HEAD/src/jevagentharness/decision.py)，2026-11-27 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[JevDo](https://github.com/yinhong-zhou/jevdo)** — DeepSeek Harness（DSH）的一个 Loop，由 Jev 决定每一步：运行已保存并验证过的 Action（绑定到项目的命令或脚本）、调用主模型、请求澄清或结束。主模型处理新问题，并把可复用的做法保存为 Action，留给之后的会话。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · yinhong-zhou · `TS` · `choice` · 调用点 [`src/decision.ts`](https://github.com/yinhong-zhou/jevdo/blob/HEAD/src/decision.ts)，2026-11-01 模型阅读</sub>

- **[Jevia](https://github.com/assistant-ui/jevia)** — 面向编程工具（Claude Code、Codex、OpenCode、Gemini CLI、Cursor Agent）的本地优先模型路由器：对每个任务由 Jev 选择一个能力档位，参考你的安全策略和以往路由的执行结果记录，再把档位映射到该工具可用的模型上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · assistant-ui · `Rs` · `choice` · 调用点 [`crates/jevia-core/src/jev.rs`](https://github.com/assistant-ui/jevia/blob/HEAD/crates/jevia-core/src/jev.rs)，2026-11-07 模型阅读</sub>

- **[jevonian](https://github.com/xinyao27/jevonian)** — 位于编码智能体与各模型提供方之间的本地端点：把每一轮路由到性价比最高且能胜任的模型，管理配额与缓存，并把每次路由决策记入本地账本。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · xinyao27 · `Go` · `TS` · 调用点 [`internal/brain/client.go`](https://github.com/xinyao27/jevonian/blob/HEAD/internal/brain/client.go)，2026-11-05 模型阅读</sub>

- **[Jevstiller](https://github.com/tomerglick57/Jevstiller)** — 放在重复性 Jev 分类调用前面的代理：起初全部转发给 Jev，用 Jev 自己的答案和概率训练一个本地小模型，等它在留出流量上与 Jev 足够一致后改为本地作答。作者报告 Banking77 上有 61.7% 的消息由本地回答，与 Jev 的一致率为 99.4%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · tomerglick57 · `Py` · `choice` · `noul` · 调用点 [`jevstiller/teachers/jev.py`](https://github.com/tomerglick57/Jevstiller/blob/HEAD/jevstiller/teachers/jev.py)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[NetworkChuck's Jev guide](https://github.com/thenetworkchuck/jev-guide)** — NetworkChuck 的 Jev 视频配套指南，分五章从 Playground 讲到代码：用 curl 发送 noul、choice 和 score 问题，为编程智能体安装 TypeSafe 的技能，以及一个 Bun 写的模型路由器：用一个 choice 问题为每条提示选择小、中或大模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · thenetworkchuck · `TS` · `choice` · 调用点 [`examples/router/router.ts`](https://github.com/thenetworkchuck/jev-guide/blob/HEAD/examples/router/router.ts)，2026-11-06 模型阅读</sub>

- **[omo-jev-plugin](https://github.com/brianhong-dev/omo-jev-plugin)** — 面向 OmO 和 senpi 编程智能体的插件：询问 Jev 哪个已加载的技能和下一个工具适合当前任务、最近的结果是否在重复失败、工作是否看起来已完成；在 act 模式下还会决定使用哪个模型和思考级别，以及是否拦截某个工具调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · brianhong-dev · `TS` · `noul` · `choice` · `score` · 调用点 [`src/decision.ts`](https://github.com/brianhong-dev/omo-jev-plugin/blob/HEAD/src/decision.ts)，2026-11-01 模型阅读</sub>

- **[OpenCode plugin for decision models](https://github.com/atvari-eu/opencode-decisions)** — OpenCode 插件，由 Jev 筛查工具结果中的垃圾内容和提示注入、审查权限请求、为每一轮选择模型和推理强度、在上下文压缩时决定保留或丢弃工具调用、检查智能体是否过早停下，并按语义搜索代码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · atvari-eu · `TS` · `noul` · `choice` · `score` · 调用点 [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts)，2026-11-20 模型阅读</sub>

- **[optim-jev](https://github.com/Oqura-ai/optim-jev)** — Claude Code 插件（也支持 Codex），包含三个向 Jev 提问的工具：jev-compacter 在压缩上下文时判断哪些过期的工具调用和输出可以丢弃，jev-router 为每个子智能体选择模型和推理强度，jev-skills 为每条提示只发送一份简短且相关的技能列表，而不是整个目录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · Oqura-ai · `Py` · `noul` · 调用点 [`src/optim_jev/tools/jev_compacter/jev.py`](https://github.com/Oqura-ai/optim-jev/blob/HEAD/src/optim_jev/tools/jev_compacter/jev.py)，2026-10-30 模型阅读</sub>

- **[Pi Jev Router (win4r)](https://github.com/win4r/pi-jev-router)** — 一个面向 Pi 编程智能体、在任务边界处工作的模型路由器：遇到新任务时，Jev 选出最低够用的能力档位，并以是非题判断上下文是否充分、后果如何，再由代码在用户配置的模型中挑选；“continue”沿用当前任务的模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · win4r · `TS` · `choice` · `noul` · 调用点 [`src/classifier.ts`](https://github.com/win4r/pi-jev-router/blob/HEAD/src/classifier.ts)，2026-11-27 模型阅读</sub>

- **[pi-jev](https://github.com/iefnaf/pi-jev)** — 由 Jev 驱动的 Pi 扩展套件：选择性上下文压缩与模型路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · iefnaf · `TS` · 调用点 [`src/vendor/fast-jev-compaction/request.ts`](https://github.com/iefnaf/pi-jev/blob/HEAD/src/vendor/fast-jev-compaction/request.ts)，2026-09-24 阅读</sub>

- **[pi-jev-model-router](https://github.com/da-vinci-noob/pi-jev-model-router)** — pi 编程智能体的扩展，为每个请求选择模型：Jev 判断工作类型，为其复杂度和应得的模型能力打分，并判断是否需要深度推理；代码再把这些组合成一个档位，并结合花费上限和已用预算加以权衡。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · da-vinci-noob · `TS` · `choice` · `noul` · `score` · 调用点 [`extensions/pi-jev-model-router/jev.ts`](https://github.com/da-vinci-noob/pi-jev-model-router/blob/HEAD/extensions/pi-jev-model-router/jev.ts)，2026-11-04 模型阅读</sub>

- **[pi-jev-router](https://github.com/mejiasd3v/pi-jev-router)** — 通过 Vercel AI Gateway 为 Pi 做自动模型路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · mejiasd3v · `JS` · 调用点 [`index.ts`](https://github.com/mejiasd3v/pi-jev-router/blob/HEAD/index.ts)，2026-09-22 阅读</sub>

- **[pi-jewter](https://github.com/bobuk/pi-jewter)** — 一个 Pi 扩展，为智能体的每一步挑选模型：选中 jewter/auto 后，每一步之前它都会问 Jev 这是什么任务、需要多强的能力，再从你配置的模型中选一个并设定思考强度。它还提供可选的上下文压缩。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · bobuk · `TS` · `choice` · `score` · 调用点 [`src/jev/types.ts`](https://github.com/bobuk/pi-jewter/blob/HEAD/src/jev/types.ts)，2026-12-11 模型阅读</sub>

- **[pi-model-router](https://github.com/alexei-led/pi-model-router)** — Pi 编程智能体的模型路由器，可以向 Pi 中注册的分类器（其参考配置用的是 Jev 1.16）在一次请求中最多问四个 choice：当前请求是否开启新任务、哪条已配置的路由适合正在进行的工作、任务的目标，以及所处阶段。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · alexei-led · `TS` · `choice` · 引用文件 [`docs/examples/classifier-catalog.ts`](https://github.com/alexei-led/pi-model-router/blob/HEAD/docs/examples/classifier-catalog.ts)，2026-11-19 模型阅读</sub>

- **[pi-shift-router](https://github.com/green-dalii/pi-shift-router)** — pi 编程智能体的扩展，把每一轮对话分配给快速档或高能力档模型，并在限流或额度耗尽时自动切换。其判定器可以是 Jev 这样的决策模型：一个选择题决定档位，一个是非题决定是否把任务交给子智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · green-dalii · `TS` · `choice` · `noul` · 调用点 [`src/judge.ts`](https://github.com/green-dalii/pi-shift-router/blob/HEAD/src/judge.ts)，2026-11-03 模型阅读</sub>

- **[slo-router](https://github.com/zeeshan8281/slo-router)** — 感知 SLO 的 LLM 推理路由器：由 Jev 做决策，结合实时队列指标、反事实评估与可复现的延迟测试。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zeeshan8281 · `Py` · 调用点 [`slo_router/core.py`](https://github.com/zeeshan8281/slo-router/blob/HEAD/slo_router/core.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[stuntd](https://github.com/bladedevoff/stuntd)** — 本地代理：学习应用里带类型的 LLM 决策，并用一个 Laya 头来回答。兼容 Jev 与 OpenAI 接口。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bladedevoff · `Py` · 调用点 [`stuntd/jev/answer.py`](https://github.com/bladedevoff/stuntd/blob/HEAD/stuntd/jev/answer.py)，2026-09-24 阅读</sub>

- **[switchboard](https://github.com/ruban-24/switchboard)** — 开源、模型无关的决策路由器，面向 Claude Code 和 Codex。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · ruban-24 · `TS` · 调用点 [`src/jev.ts`](https://github.com/ruban-24/switchboard/blob/HEAD/src/jev.ts)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[understudy](https://github.com/Endgame-Labs/understudy)** — 面向 System One 模型、只用 CPU 的即插即用代理：把每个 /v1/systemone 请求转发给 Jev 等主模型，按问题用主模型的答案训练小型 CPU 模型；某个问题的学生模型接近主模型水平后就由它作答，并持续用主模型抽查它。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Endgame-Labs · `Rs` · `choice` · `noul` · `score` · 调用点 [`src/serve.rs`](https://github.com/Endgame-Labs/understudy/blob/HEAD/src/serve.rs)，2026-11-13 模型阅读</sub>

- **[00.Decision_Router](https://github.com/gary3207/00.decision_router)** — 一个从用户允许的模型中选择模型和推理强度的路由器：每个主对话回合 Jev 判断工作的类别、难度和重要性，再由代码依据 A/B 测试结果、评分、成本和配额选定模型与强度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · gary3207 · `Py` · `choice` · `score` · `noul` · 调用点 [`source/decision-router/decision.py`](https://github.com/gary3207/00.decision_router/blob/HEAD/source/decision-router/decision.py)，2027-01-02 模型阅读</sub>

- **[auto-mode-for-paseo](https://github.com/obetomuniz/auto-mode-for-paseo)** — 一个 Paseo provider，用 Jev 路由 Codex 的每一轮。 <sub>(机翻)</sub>
  <sub>`插件` · obetomuniz · `TS` · 调用点 [`server/jev.ts`](https://github.com/obetomuniz/auto-mode-for-paseo/blob/HEAD/server/jev.ts)，2026-09-22 阅读</sub>

- **[Building a Harness with Jev](https://www.langchain.com/blog/building-a-harness-with-jev)** — LangChain 的讲解兼集成实操：三种问题类型，加上模型路由、以及在高风险工具调用执行前拦截它。
  <sub>`文章` · Sydney Runkle, Hunter Lovell · `Py` · ⚠ `厂商自报数据`</sub>

- **[claude-jev-router](https://github.com/sutan13/claude-jev-router)** — 一个 Claude Code 插件，把你输入的每条提示连同三个问题发给 Jev：能处理它的最便宜的 Claude 档位、所需的思考力度，以及它是否延续上一条请求；由风险容忍度决定档位，缓存保护在重写提示缓存代价更高时避免切换模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · sutan13 · `TS` · `choice` · `score` · `noul` · 调用点 [`hooks/router.ts`](https://github.com/sutan13/claude-jev-router/blob/HEAD/hooks/router.ts)，2026-12-26 模型阅读</sub>

- **[ClauJev](https://github.com/civalski/claujev)** — 让 Jev 在回复到达你之前检查 Claude 工作的 Claude Code 插件：用 score 和 noul 把本轮真实的 git diff 与 Claude 自称做了的事对比，看起来没做完就让它回去补完；Jev 还会给每个请求打分以建议推理强度，并为子智能体选路由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · civalski · `JS` · `choice` · `score` · `noul` · 调用点 [`plugins/claujev/hooks/claujev.mjs`](https://github.com/civalski/claujev/blob/HEAD/plugins/claujev/hooks/claujev.mjs)，2026-11-10 模型阅读</sub>

- **[codex-jev-router](https://github.com/tiandee/codex-jev-router)** — Codex CLI 的包装器：运行一个本地代理，每个新回合用 choice 问 Jev 该用哪个 Codex 模型，再用 score 评估任务复杂度、所需推理和工具复杂度，据此设定模型和推理强度；Jev 不可用时，Codex 保持当前设置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · tiandee · `JS` · `choice` · `score` · 调用点 [`src/jev-client.mjs`](https://github.com/tiandee/codex-jev-router/blob/HEAD/src/jev-client.mjs)，2026-11-10 模型阅读</sub>

- **[codex-router](https://github.com/alexei-led/codex-router)** — 一个 Codex CLI 的包装器，为每一轮选择模型和推理力度：Jev 依据提示、有界的任务目标锚点和近期对话，回答一个路由 choice、一个是否延续的 noul 以及活动和阶段的 choice；路由器再结合缓存状态和工具结果决定是否切换。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · alexei-led · `Go` · `choice` · `noul` · 调用点 [`internal/classifier/systemone.go`](https://github.com/alexei-led/codex-router/blob/HEAD/internal/classifier/systemone.go)，2026-11-25 模型阅读</sub>

- **[Coding Router Jev](https://github.com/guanghuang/coding-router-jev)** — Codex 和 Claude Code 命令行的包装器以及一个 Pi 扩展：把每个用户回合发给 Jev，由它给任务复杂度、推理需求和工具需求打分，并选出模型档位、推理强度和敏感级别；包装器随后用这个模型启动智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · guanghuang · `TS` · `score` · `choice` · 调用点 [`src/router.ts`](https://github.com/guanghuang/coding-router-jev/blob/HEAD/src/router.ts)，2026-11-22 模型阅读</sub>

- **[Decision Router](https://github.com/frankievalentine/claude-decision-router)** — 一个为每条消息挑选 Claude 模型的 Claude Code 插件：决策模型评估提示的难度、涉及多少代码以及是否触及安全问题，再据此选择模型，让订阅额度用得更久；TypeSafe API 上的 Jev 是四种后端之一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · frankievalentine · `TS` · `score` · `choice` · `noul` · 调用点 [`plugin/src/classifier.ts`](https://github.com/frankievalentine/claude-decision-router/blob/HEAD/plugin/src/classifier.ts)，2026-12-08 模型阅读</sub>

- **[DESIGN:OS Generative UI](https://github.com/jangtrinh/design-os-generative-ui)** — 面向 AI 智能体的流式 UI 运行时，可渲染实时 HTML、图表和 WebGL 组件。它的编排器先问本地 Laya 模型哪个组件和布局适合请求（choice）以及请求是否关于仪表盘、落地页或告警（noul），Laya 没有把握时再把同样的问题发给 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jangtrinh · `TS` · `choice` · `noul` · 调用点 [`src/engine/jev-adapter.ts`](https://github.com/jangtrinh/design-os-generative-ui/blob/HEAD/src/engine/jev-adapter.ts)，2026-11-18 模型阅读</sub>

- **[DOXA](https://github.com/docwilde/doxa)** — 一个面向编程智能体的 Rust 终端工作区：每个回合开始时，Jev 根据所有者写的描述选出由哪个已配置的模型或智能体 CLI 处理；在智能体编队中，Jev 还能用是非题审查每条同伴消息是否越界、是否要求改变权限、是否涉及密钥、是否需要人工复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · docwilde · `Rs` · `choice` · `noul` · 调用点 [`rust/doxa-router/src/lib.rs`](https://github.com/docwilde/doxa/blob/HEAD/rust/doxa-router/src/lib.rs)，2026-11-28 模型阅读</sub>

- **[dsh-jev-thinking](https://github.com/kyan001/dsh-jev-thinking)** — 一个 DeepSeek Harness 插件：对每条消息向 Jev 提一道选择题，判断这项工作需要多少内部推理，并把答案写入模型请求的推理强度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kyan001 · `JS` · `choice` · 调用点 [`index.js`](https://github.com/kyan001/dsh-jev-thinking/blob/HEAD/index.js)，2026-12-21 模型阅读 · ⚠ `已归档`</sub>

- **[dsh-plugin-jev-effort-selector](https://github.com/justhalfbit/dsh-plugin-jev-effort-selector)** — DeepSeek Harness (DSH) 推理等级自动选择插件：由 Jev System One 模型判断每条消息值多少思考量，按模型声明的等级自动推导档位，上下文信封让「继续」这类追问继承话题深度，低置信度向上取，任何失败都静默沿用原等级。 \| Jev-driven reasoning effort per message: per-model ladders derived from what each model advertises, a fixed-size context envelope so follow-ups inherit topic depth…
  <sub>`插件` · justhalfbit · `JS` · 调用点 [`lib/client.js`](https://github.com/justhalfbit/dsh-plugin-jev-effort-selector/blob/HEAD/lib/client.js)，2026-09-24 阅读</sub>

- **[DuckDB Dual Cognition](https://github.com/prasanthj/duckdb-dual-cognition)** — 原生 DuckDB 扩展：用 SQL 函数批量对每一行问 Jev choice、score 和 noul，包括从候选里为一行挑出外键，或答 ambiguous、no_match；只有置信度低于阈值的行才交给 OpenAI 模型去推理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · prasanthj · `C++` · `choice` · `score` · `noul` · 调用点 [`src/dc_extension.cpp`](https://github.com/prasanthj/duckdb-dual-cognition/blob/HEAD/src/dc_extension.cpp)，2026-11-11 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[effortless-hermes](https://github.com/ivcained/effortless-hermes)** — 一个 Hermes 智能体插件，为每一轮选择推理强度：每个用户回合 Jev 读取下一条消息和近期上下文并选出强度等级，请求在发出前被改写，让简单问题以低成本运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ivcained · `Py` · `choice` · 调用点 [`judge.py`](https://github.com/ivcained/effortless-hermes/blob/HEAD/judge.py)，2027-01-01 模型阅读</sub>

- **[Frontier Orchestration](https://github.com/bebecap/frontier-orchestration)** — 一个把高风险工作分派给 Claude、Codex 和 Gemini 的智能体技能：由 System One 模型为每项任务选模型，并把选择判为执行、升级或拒绝，同时定下复核级别和投入程度，结果再交给另一家厂商的模型复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bebecap · `Py` · `choice` · `noul` · `score` · 调用点 [`skills/frontier-orchestration/scripts/fo_config.py`](https://github.com/bebecap/frontier-orchestration/blob/HEAD/skills/frontier-orchestration/scripts/fo_config.py)，2026-12-13 模型阅读</sub>

- **[Hermes Adaptive Effort](https://github.com/atostivint/hermes-adaptive-effort)** — 一个 Hermes 智能体插件，为每个发出的模型请求设定推理力度：由一个独立的决策模型（默认是 Jev）判断任务在首次回复前需要多少推理力度，插件把该等级写入请求，对话仍由原来的模型回答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · atostivint · `Py` · `score` · `choice` · `noul` · 调用点 [`jev_client.py`](https://github.com/atostivint/hermes-adaptive-effort/blob/HEAD/jev_client.py)，2026-11-29 模型阅读</sub>

- **[hermes-jev-router](https://github.com/ussyverse/hermes-jev-router)** — 实验性 Hermes 插件：带预算与能力约束的 Jev 辅助模型路由方案。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ussyverse · `Py` · 调用点 [`jev.py`](https://github.com/ussyverse/hermes-jev-router/blob/HEAD/jev.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[Hiep Paseo plugins](https://github.com/hieppp/hiep-paseo-plugin)** — Paseo 智能体应用的一组插件，其中三个用到 Jev：一个权限门，用 noul 判断 shell 命令是否只读，用 choice 决定允许、拒绝还是交给你；一个编排器，把委派的任务路由到某个模型和推理强度；以及一个 MCP 评估工具。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hieppp · `TS` · `noul` · `choice` · 调用点 [`plugins/jev-permission-gate/server/jev-worker.ts`](https://github.com/hieppp/hiep-paseo-plugin/blob/HEAD/plugins/jev-permission-gate/server/jev-worker.ts)，2026-11-10 模型阅读 · ⚠ `无许可证`</sub>

- **[honest-jev](https://github.com/bitskc/honest-jev)** — 一套面向编码代理的防护钩子和技能：本地规则直接拦截危险命令，不调用模型；可选的自托管 MCP 工具箱则让 Jev 判断命令风险、为任务选择模型档位，并检查“已完成、已测试”之类的说法是否有证据支撑。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bitskc · `JS` · `noul` · `choice` · `score` · 调用点 [`server/src/kit/jev.mjs`](https://github.com/bitskc/honest-jev/blob/HEAD/server/src/kit/jev.mjs)，2026-12-07 模型阅读</sub>

- **[janus](https://github.com/FirasSX914/Janus)** — 先在你自己的数据上衡量何时该用 Jev、何时该用别的模型，再据此路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · firassx914 · `Py` · 调用点 [`experiments/run_jev.py`](https://github.com/FirasSX914/Janus/blob/HEAD/experiments/run_jev.py)，2026-09-22 阅读</sub>

- **[jcm-router](https://github.com/adarshmishra07/jcm-router)** — 本地代理：逐条消息用 Jev 选择 Claude 模型与推理强度，并路由子智能体。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · adarshmishra07 · `TS` · 调用点 [`src/jev.ts`](https://github.com/adarshmishra07/jcm-router/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[Jeffort](https://github.com/andrewstephenson-v1/jeffort)** — 一个 Claude Code 模组，为每一轮设置 Claude 的投入程度：Jev 从推理深度、范围、风险和模糊程度四个方面给提示打分，并用一个 noul 判断它是否只是让助手继续上一个请求，Jeffort 再把分数映射成投入等级，模型保持不变。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · andrewstephenson-v1 · `TS` · `score` · `noul` · 调用点 [`hooks/register.tsx`](https://github.com/andrewstephenson-v1/jeffort/blob/HEAD/hooks/register.tsx)，2026-11-21 模型阅读</sub>

- **[jeffort (vntrungld)](https://github.com/vntrungld/jeffort)** — 一个 Claude Code 模组：针对用户输入的每条提示词，用几道是非信号题和一道力度评分题询问 Jev 需要多少推理力度，然后以该力度发送这一轮的所有请求，不更换模型；另有一道选择题判断每个子智能体的工作类型，据此分配模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · vntrungld · `TS` · `noul` · `score` · `choice` · 调用点 [`hooks/lib/questions.ts`](https://github.com/vntrungld/jeffort/blob/HEAD/hooks/lib/questions.ts)，2026-12-01 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev (Claude Code plugin, zachshallbetter)](https://github.com/zachshallbetter/claude-jev)** — 一个 Claude Code 插件：用预设或你自己的问题，借助 Jev 对大批文本进行分类、分诊、标记或打分；用标注样本校准阈值；还可选择为每条提示估计规模以推荐模型，并自动批准 Jev 确信属于常规操作的 Bash 命令。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · zachshallbetter · `Py` · `choice` · `noul` · `score` · 调用点 [`skills/jev/scripts/jev.py`](https://github.com/zachshallbetter/claude-jev/blob/HEAD/skills/jev/scripts/jev.py)，2026-12-16 模型阅读</sub>

- **[Jev Advisor (orca-jev-advisor)](https://github.com/ab2webco/orca-jev-advisor)** — 一个 Orca Lab 插件（附 Claude Code 适配器），在代理执行每条命令之前做出判断：它问 Jev 团队策略是否覆盖该命令、是否容易撤销、影响是否会离开本机、出错后果有多严重，并为任务复杂度打分以分派模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ab2webco · `TS` · `choice` · `noul` · `score` · 调用点 [`src/core/decisions.ts`](https://github.com/ab2webco/orca-jev-advisor/blob/HEAD/src/core/decisions.ts)，2026-12-02 模型阅读 · ⚠ `无许可证` `厂商自报数据`</sub>

- **[Jev AI Skill](https://github.com/King4s/Jev-AI-Skill)** — 一个技能加一个 MCP 服务器，供 Claude Code、Codex 和 Hermes 使用。它的 Gate 工具问 Jev：某个事件是否真的需要智能体，证据能关闭哪些审查发现，走哪条路线（choice），工作是否完成、是否要问主人（noul）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · King4s · `Py` · `choice` · `noul` · 调用点 [`jev_mcp.py`](https://github.com/King4s/Jev-AI-Skill/blob/HEAD/jev_mcp.py)，2026-11-14 模型阅读</sub>

- **[Jev AI Use Cases](https://medium.com/data-science-in-your-pocket/jev-ai-use-cases-9a87d57ac3b4)** — 逐个用例走一遍 —— 智能体路由、智能体内部的决策层、工单分拣 —— 每个都给出具体的选项集和示例响应。
  <sub>`教程` · Mehul Gupta · `Py` · `choice` · ⚠ `付费墙`</sub>

- **[Jev Atlas](https://github.com/gorock007/jev-atlas)** — 一个关于 Jev 的独立实用指南（构建蓝图、说法核查表、只读 MCP 服务器）。作者的智能体交接脚本向 Jev 提十几个 noul 来检查每份任务简报，提一个工作量 score 并作为影子路由结论记录，再用一个 choice 判断每个工作终端在做什么。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gorock007 · `sh` · `TS` · `noul` · `score` · `choice` · 调用点 [`handoffs/bin/jev.sh`](https://github.com/gorock007/jev-atlas/blob/HEAD/handoffs/bin/jev.sh)，2026-12-31 模型阅读</sub>

- **[Jev Claude Router (DarkisuSu)](https://github.com/DarkisuSu/Jev-Claude-Router)** — 一个 Claude Code 插件，在每条新提示时询问 Jev 哪些本地技能合适、该用哪个 Claude 模型和推理强度。模型路由默认是演练模式，只报告选择，等用户开启后才真正切换。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · DarkisuSu · `TS` · `noul` · `choice` · `score` · 调用点 [`plugins/jev-router/hooks/questions.ts`](https://github.com/DarkisuSu/Jev-Claude-Router/blob/HEAD/plugins/jev-router/hooks/questions.ts)，2026-12-13 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Foundry Judge](https://github.com/nguyennhianhtri/jev-foundry-judge)** — 把 Jev 用作 Azure AI Foundry 智能体评估的评判者：四个可直接替换的评估器（意图解析、任务遵循、工具调用准确性、有据性）把每个指标拆成小的类型化问题，每段对话一次调用答完。同样的模式还驱动一个模型路由器，每条提示一个 choice。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nguyennhianhtri · `Py` · `noul` · `score` · `choice` · 调用点 [`src/jev_foundry_judge/jev_client.py`](https://github.com/nguyennhianhtri/jev-foundry-judge/blob/HEAD/src/jev_foundry_judge/jev_client.py)，2026-11-23 模型阅读</sub>

- **[Jev Model Router](https://github.com/zerone-agents/jev-model-router)** — 面向 AI 智能体的模型路由器，提供 OpenAI Chat Completions 和 Anthropic Messages 端点。模型设为 auto 时，每个请求都让 Jev 根据你用自然语言写的各模型长处、成本和速度描述选出模型和推理强度（choice）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zerone-agents · `Go` · `choice` · 调用点 [`internal/decision/jev.go`](https://github.com/zerone-agents/jev-model-router/blob/HEAD/internal/decision/jev.go)，2026-11-17 模型阅读 · ⚠ `需第三方密钥` `厂商自报数据`</sub>

- **[Jev Orchestration](https://github.com/gkrtjd99/Jev_Orchestration)** — 在主智能体向子智能体委派任务时触发的 Claude Code 和 Codex 钩子：Jev 选出子智能体应使用哪个已确认的模型配置和推理强度，以及应获得哪些技能，让每个子智能体只拿到所需技能。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · gkrtjd99 · `JS` · `choice` · `noul` · 调用点 [`orchestration/src/jev.mjs`](https://github.com/gkrtjd99/Jev_Orchestration/blob/HEAD/orchestration/src/jev.mjs)，2027-01-02 模型阅读</sub>

- **[JEV Orchestrator](https://github.com/hiyoku/jev-orc)** — Claude Code 插件，让每次 Agent 派生都先经过 Jev：两个 score（任务有多难、需要多少推理）和若干 noul（是否要改文件、跑 shell 命令、上网、查库文档或用浏览器）决定子智能体的模型、推理强度和工具配置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hiyoku · `TS` · `score` · `noul` · 调用点 [`src/jev/client.ts`](https://github.com/hiyoku/jev-orc/blob/HEAD/src/jev/client.ts)，2026-11-13 模型阅读</sub>

- **[Jev Router](https://github.com/AIAnytime/Jev-Router)** — OpenAI 兼容的路由器：在一次调用里问 Jev 哪个候选模型适合这个请求（choice）、请求有多难（score）、是否需要前沿模型（noul）以及任务类型（choice），可选再问护栏类 noul 和哪些工具相关；然后由策略引擎选定模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · AIAnytime · `Py` · `choice` · `score` · `noul` · 调用点 [`jev_router/engine/jev_client.py`](https://github.com/AIAnytime/Jev-Router/blob/HEAD/jev_router/engine/jev_client.py)，2026-11-13 模型阅读</sub>

- **[Jev Router Playground](https://github.com/hugo-alves/jev-router-playground)** — 一个用于模型路由的浏览器试验场：你用 OpenRouter 的模型和描述组成候选池，再给 Jev 一项任务；Jev 对每个候选回答一个是否合适的 noul，概率最高者即为选择，你再把它与你认为最好的模型比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hugo-alves · `JS` · `noul` · 调用点 [`app.js`](https://github.com/hugo-alves/jev-router-playground/blob/HEAD/app.js)，2026-11-24 模型阅读</sub>

- **[Jev Routing](https://github.com/createrW/jev-routing)** — 一个用 Go 编写的多租户 BYOK LLM 网关：对每个请求，Jev 判断用户要求的任务类型并为其难度打分，网关据此把请求路由到相应模型，并用预留账本控制花费。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · createrW · `Go` · `choice` · `score` · 调用点 [`internal/jev/http.go`](https://github.com/createrW/jev-routing/blob/HEAD/internal/jev/http.go)，2026-12-30 模型阅读</sub>

- **[Jev Skills](https://github.com/n23eos/jev-skills)** — 供 Claude Code 和 Codex 使用的十四个技能，每个技能里 Jev 只做一个有界的 choice：读哪个已装技能、用哪个已配置模型、先看哪个文件、测试或组件，或者下一步用哪个方案、工具或评审动作。具体工作仍由编程智能体完成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · n23eos · `Py` · `choice` · 调用点 [`src/jev_skills/core.py`](https://github.com/n23eos/jev-skills/blob/HEAD/src/jev_skills/core.py)，2026-11-13 模型阅读</sub>

- **[Jev Switch](https://github.com/ARCJ137442/SysTorch)** — 一个轻量的 Jev 协议网关：对外提供 POST /v1/systemone，并按可编辑的路由图把每次调用转发到上游（TypeSafe、Vercel、OpenRouter、Laya 或本地服务），支持优先级和故障切换。Rust 守护进程，附带 React 控制台、Tauri 桌面应用和 Docker 镜像。文档以中文为主。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · arcj137442 · `Rs` · `TS` · 调用点 [`rs/crates/systorch-daemon/src/admin.rs`](https://github.com/ARCJ137442/SysTorch/blob/HEAD/rs/crates/systorch-daemon/src/admin.rs)，2026-10-24 模型阅读</sub>

- **[jev-agent-router](https://github.com/CiroVilmer/jev-agent-router)** — 一个 Claude Code 模组，根据 Claude 构建过程中启动的每个子智能体的任务类型（如审查、构建、修复或探索，由 Jev 分类）选择其模型和思考力度；审查交给最强的模型，探索交给快速模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · CiroVilmer · `TS` · `choice` · 调用点 [`router/src/clasificadores/jev.ts`](https://github.com/CiroVilmer/jev-agent-router/blob/HEAD/router/src/clasificadores/jev.ts)，2026-12-29 模型阅读</sub>

- **[jev-cascade](https://github.com/rlisml/jev-cascade)** — 不是 Jev：一篇关于“仅预填充”决策模型置信度级联的论文代码：小型开放模型先在完整标签菜单上回答每一项，只有最没把握的那部分再交给更大的模型重答，全部通过 Jev 结构的 /v1/systemone 请求发给本地服务器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · rlisml · `Py` · `choice` · 引用文件 [`scripts/battery_jev.py`](https://github.com/rlisml/jev-cascade/blob/HEAD/scripts/battery_jev.py)，2026-12-24 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[jev-claude-router](https://github.com/Flam1ngFir3ball/jev-claude-router)** — 一个 Claude Code 插件，为每个回合选择模型档位和推理力度：Jev 选出应处理该提示的档位，并评估需要多少思考，插件再结合上下文大小、置信度和价格核对答案，然后改写该回合的每个模型请求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Flam1ngFir3ball · `TS` · `choice` · `score` · 调用点 [`hooks/jev.ts`](https://github.com/Flam1ngFir3ball/jev-claude-router/blob/HEAD/hooks/jev.ts)，2026-11-29 模型阅读</sub>

- **[jev-claw](https://github.com/trietphan/jev-claw)** — OpenClaw 插件，提供 jev_route 工具和一个可选的钩子：对每个有分量的编程任务，问 Jev 任务类型、复杂度和风险（choice），以及第二意见是否有用（noul），再由代码执行用户的路由策略来选模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · trietphan · `JS` · `choice` · `noul` · 调用点 [`route.js`](https://github.com/trietphan/jev-claw/blob/HEAD/route.js)，2026-11-15 模型阅读</sub>

- **[jev-codex-bridge](https://github.com/ansidium/jev-codex-bridge)** — 为 Codex 桌面版与 CLI 做模型和推理力度路由，附带 Windows 服务与经过验证的更新。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ansidium · `JS` · 调用点 [`src/router.mjs`](https://github.com/ansidium/jev-codex-bridge/blob/HEAD/src/router.mjs)，2026-09-24 阅读</sub>

- **[jev-codex-pilot](https://github.com/Charlyhno-eng/jev-codex-pilot)** — 带 JEV 模型路由、上下文优化与看板自动化的 Codex 覆盖层。 <sub>(机翻)</sub>
  <sub>`插件` · charlyhno-eng · `TS` · `choice` · `score` · `noul` · 调用点 [`src/core/hooks/jev-client.ts`](https://github.com/Charlyhno-eng/jev-codex-pilot/blob/HEAD/src/core/hooks/jev-client.ts)，2026-09-24 阅读</sub>

- **[jev-cognitive-mcp](https://github.com/zhand333/jev-cognitive-mcp)** — 为编程智能体提供建议性检查的 MCP 服务器：先用正则规则筛查命令和密钥，再由 Jev 以 noul 判断命令是否具破坏性、是否外泄数据或泄露密钥，为任务选择模型档位，审查声称已完成的工作并重排候选；由离线代码权衡是否上报。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · zhand333 · `Py` · `noul` · `choice` · `score` · 调用点 [`jev_kit/core.py`](https://github.com/zhand333/jev-cognitive-mcp/blob/HEAD/jev_kit/core.py)，2026-12-10 模型阅读 · ⚠ `营销内容`</sub>

- **[jev-effort-router](https://github.com/hasanzaman22/jev-effort-router)** — 一个 Claude Code 插件，为每条提示选择思考力度：询问 Jev 该提示需要多少思考、风险有多大，然后以仍能做对的最低力度运行这一轮，Jev 不确定时偏向更高力度；模型仍是你选定的那个。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hasanzaman22 · `Py` · `score` · `noul` · 调用点 [`jev_router/judgments.py`](https://github.com/hasanzaman22/jev-effort-router/blob/HEAD/jev_router/judgments.py)，2026-12-26 模型阅读</sub>

- **[jev-gate](https://github.com/MongLong0214/jev-gate)** — 不是每个编程任务都需要你最好的模型：实验性的 Jev 模型路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · monglong0214 · `TS` · 调用点 [`src/jev.ts`](https://github.com/MongLong0214/jev-gate/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[jev-harness](https://github.com/Talya1412/jev-harness)** — 十四个软件包，把 Jev 接入代理框架（Oh My Pi、Pi、Claude Code 和任意 MCP 客户端）、GitHub Actions、命令行工具和 VS Code 扩展，核心是 23 种模式：破坏性命令拦截、技能和思考力度路由、工具挑选、排序、注入检查和步骤校验。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Talya1412 · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/core/src/patterns.ts`](https://github.com/Talya1412/jev-harness/blob/HEAD/packages/core/src/patterns.ts)，2026-12-02 模型阅读 · ⚠ `厂商自报数据` `已归档`</sub>

- **[jev-harness-router](https://github.com/JoacoMarc/jev-harness-router)** — 面向智能体框架的逐轮路由器：一次约 350 毫秒的 Jev 调用选出模型档位、推理力度、工具与技能，并有硬性兜底。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · joacomarc · `TS` · 调用点 [`src/jev.ts`](https://github.com/JoacoMarc/jev-harness-router/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[jev-hooks (commit reviewer)](https://github.com/7hemas7er/jev-hooks)** — 一个审查每次 git commit 的 Claude Code 插件：把 diff 切成块，由 Jev 回答检查文件中的问题，再由策略文件把概率转为拦截、安全审查、小问题或合并。可选的路由器根据七个问题设定每一轮的推理强度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · 7hemas7er · `TS` · `noul` · `choice` · `score` · 调用点 [`src/core/backend.ts`](https://github.com/7hemas7er/jev-hooks/blob/HEAD/src/core/backend.ts)，2026-12-23 模型阅读</sub>

- **[jev-laya-dsh](https://github.com/alexdoandev/jev-laya-dsh)** — 并非 Jev：基于开源模型 Laya、为 DeepSeek Harness 智能体加上的本地 System One 层。每一步之前，它问一个任务类型的 choice、一个是否需要动代码的 noul 和一个紧急程度的 score；有风险的工具调用之前，再用三个 noul 问它是否具有破坏性、是否不可逆、是否影响全局。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · alexdoandev · `JS` · 引用文件 [`packages/dsh-jev-router/lib/index.js`](https://github.com/alexdoandev/jev-laya-dsh/blob/HEAD/packages/dsh-jev-router/lib/index.js)，2026-11-19 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jev-model-router](https://github.com/az9713/jev-model-router)** — 运行在 Vercel AI Gateway 上的 Jev（TypeSafe）模型路由器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · az9713 · `JS` · 调用点 [`probe.mjs`](https://github.com/az9713/jev-model-router/blob/HEAD/probe.mjs)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-model-router](https://github.com/Mandrilsquad1441/jev-model-router)** — 约 1 秒内为任意任务选出最合适的 AI 模型与推理力度。适用于 Claude Code、Claude Desktop 与 Codex 的插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · mandrilsquad1441 · `TS` · 调用点 [`plugins/jev-model-router/dist/cli.mjs`](https://github.com/Mandrilsquad1441/jev-model-router/blob/HEAD/plugins/jev-model-router/dist/cli.mjs)，2026-09-24 阅读</sub>

- **[jev-model-router](https://github.com/satviksinha/jev-model-router)** — 为 Claude Code 打造的模型路由器，基于 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · satviksinha · `TS` · 调用点 [`scripts/check-jev.mjs`](https://github.com/satviksinha/jev-model-router/blob/HEAD/scripts/check-jev.mjs)，2026-09-24 阅读</sub>

- **[jev-route](https://github.com/junkaleb-hash/jev-omp)** — 一个小型命令行工具，就任务简介向 Jev 提出封闭式问题，为 Orca 工作席位的选择提供建议，即该由哪个席位、哪个档位承接任务，并读取账户配额和健康状况；还带有 Pi 集成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · junkaleb-hash · `TS` · 调用点 [`lib/jev-router/config.ts`](https://github.com/junkaleb-hash/jev-omp/blob/HEAD/lib/jev-router/config.ts)，2026-12-28 模型阅读</sub>

- **[Jev-Routed Temporal Granularity for Causal Video Generation](https://github.com/j1s4nn/jev-adaptive-granularity-WM)** — 一篇论文的代码和审计材料，研究如何让因果视频生成器在逐帧、分块和保持三种模式间切换：Jev 读取每个片段的上下文，判断粗粒度分块是否会漂移、接下来几帧有多难预测，以及属于哪种运动。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`落地案例` · j1s4nn · `Py` · `noul` · `score` · `choice` · 调用点 [`colab/a100_online_jev.py`](https://github.com/j1s4nn/jev-adaptive-granularity-WM/blob/HEAD/colab/a100_online_jev.py)，2026-11-29 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-router](https://github.com/pyxl-dev/jev-router)** — 一个 Claude Code 模组：每条消息发出前，经 OpenRouter 问 Jev 这项任务需要多少推理力度（低、中或高，一个 choice 问题）。置信度达到 60% 时就在同一个模型上设定该力度，提示缓存得以保留；否则沿用应用自身的设置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · pyxl-dev · `TS` · `choice` · 调用点 [`hooks/register.tsx`](https://github.com/pyxl-dev/jev-router/blob/HEAD/hooks/register.tsx)，2026-11-24 模型阅读</sub>

- **[jev-router (Anthropic-compatible gateway)](https://github.com/covre81/jev-router)** — 一个面向 Claude Code 的本地 Anthropic 兼容网关：让 Jev 对每轮对话分类，再把简单和中等的轮次经 Antigravity CLI 交给 Gemini Flash 或 Argon，把编码轮次交给 Cursor CLI，有风险的工作或较便宜档位失败的内容则原样交给 Claude。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · covre81 · `TS` · `noul` · `score` · 调用点 [`src/config.ts`](https://github.com/covre81/jev-router/blob/HEAD/src/config.ts)，2026-12-23 模型阅读</sub>

- **[jev-router (Claude Code mod)](https://github.com/bender-88/jev-router)** — 一个 Claude Code 模组：让 Jev 用选择题把每个子智能体任务和每轮主对话分为简单、标准或困难，再据此分别用 Haiku、Sonnet 或 Opus 运行，并在输入框上方的横条中显示 Jev 的最新决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bender-88 · `TS` · `choice` · 调用点 [`hooks/register.tsx`](https://github.com/bender-88/jev-router/blob/HEAD/hooks/register.tsx)，2026-12-21 模型阅读</sub>

- **[jev-router (hectorj2f)](https://github.com/hectorj2f/jev-router)** — 为 Claude Code 和 Codex 的每次子智能体派发挑选模型：它就任务向 Jev 提五个原子化问题，深度和广度用打分，是否机械性、不可逆或含糊用是非题，再在代码里结合你的成本容忍度得出结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hectorj2f · `Py` · `score` · `noul` · 调用点 [`jev.py`](https://github.com/hectorj2f/jev-router/blob/HEAD/jev.py)，2026-12-14 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-router (Hoppin-Sorter)](https://github.com/Hoppin-Sorter/jev-router)** — 一个提示钩子，在每次提示前问 Jev：任务有多难、涉及什么主题、需要什么输出，以及你的哪项技能适用，然后由代码选择模型（在有依据时选用主题专长模型），并可选地设定推理强度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Hoppin-Sorter · `TS` · `choice` · `noul` · 调用点 [`lib/jev-router.ts`](https://github.com/Hoppin-Sorter/jev-router/blob/HEAD/lib/jev-router.ts)，2026-12-09 模型阅读</sub>

- **[jev-smart-router](https://github.com/rmosleydb/jev-smart-router)** — JEV Smart Router：一个 Databricks 应用，用 TypeSafe JEV 选择由哪个模型回答每条消息，再执行推理。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rmosleydb · `Py` · 调用点 [`src/app.py`](https://github.com/rmosleydb/jev-smart-router/blob/HEAD/src/app.py)，2026-09-24 阅读</sub>

- **[jev-synthetic-survey](https://github.com/jjd-lab/jev-synthetic-survey)** — 把 Jev 与 GPT-4.1 当作合成问卷受访者做对比 —— 怎么问比用哪个模型更重要。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jjd-lab · `Py` · 调用点 [`scripts/twin2k/jev_client.py`](https://github.com/jjd-lab/jev-synthetic-survey/blob/HEAD/scripts/twin2k/jev_client.py)，2026-09-22 阅读</sub>

- **[jev-toolkit (Wrenik)](https://github.com/Wrenik/jev-toolkit)** — 一个把 Jev 放在生成式 LLM 旁边的学习项目：LLM 负责写，Jev 就其输出回答带概率的是非题、单选题和评分题，再由代码据此行动，另附一个问 Jev 某项任务需要哪个模型的 Claude Code 插件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Wrenik · `Py` · `noul` · `choice` · `score` · 调用点 [`src/jev_core/jev.py`](https://github.com/Wrenik/jev-toolkit/blob/HEAD/src/jev_core/jev.py)，2026-12-08 模型阅读 · ⚠ `已归档`</sub>

- **[jev_router](https://github.com/twilso24/jev_router)** — 一个 Agent Zero 插件，为每条聊天消息选择模型：一次 Jev 批量请求判断任务类别、复杂程度、是否需要视觉能力以及是否该交给专门代理，再据此从你的模型池中选出提供方和模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · twilso24 · `Py` · `choice` · `score` · `noul` · 调用点 [`helpers/signals.py`](https://github.com/twilso24/jev_router/blob/HEAD/helpers/signals.py)，2026-12-07 模型阅读</sub>

- **[JevGAG · DDAG](https://github.com/j1s4nn/JevGAG)** — 关于因果视频生成中自适应时间粒度的研究：Jev 充当设备外的预言者，提示生成器何时需要逐帧精细计算；在所引的评审实验中，它针对抽取的帧回答 noul：是否有可见的不连续、动作是否物理上合理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · j1s4nn · `Py` · `noul` · 调用点 [`ddag/experiments/10_jev_critic/jcd.py`](https://github.com/j1s4nn/JevGAG/blob/HEAD/ddag/experiments/10_jev_critic/jcd.py)，2026-11-25 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[langchain-typesafe](https://docs.langchain.com/oss/python/integrations/providers/typesafe)** — LangChain 集成：一个分类器，外加用于模型路由、以及在高风险工具调用执行前拦截它的实验性 middleware。
  <sub>`平台集成` · `Py` · `choice` · `score` · `noul` · ⚠ `需早期访问`</sub>

- **[loadout](https://github.com/erik-hedstrom/loadout)** — 一个用于 Claude Code 和 Codex 的技能加载器，让技能不必出现在每个请求里：提示钩子问 Jev 是否需要技能、候选技能各自有多契合、该加载哪一个，然后只加入那一个；启动器还会问能完成任务的最便宜模型档位。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · erik-hedstrom · `TS` · `choice` · `noul` · `score` · 调用点 [`src/route.ts`](https://github.com/erik-hedstrom/loadout/blob/HEAD/src/route.ts)，2026-12-02 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Mercury Agent](https://github.com/ms1963/Mercury-Agent-featuring-Jev)** — 一个自托管的 TypeScript 智能体平台，带命令行、网页界面、聊天网关和多智能体工作流，另有一个经 OpenRouter 调用、可选的 Jev 决策引擎，负责在模型间分派任务、判断风险、分拣来信并驱动反思。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ms1963 · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/core/src/decision/jev.ts`](https://github.com/ms1963/Mercury-Agent-featuring-Jev/blob/HEAD/packages/core/src/decision/jev.ts)，2026-12-13 模型阅读</sub>

- **[Model router for Claude Code](https://github.com/TechPreacher/model-router)** — 把每条 Claude Code 消息交给能胜任的最小模型：Jev 用选择题评估任务大小，再由运行在 Haiku、Sonnet、Opus 或 Fable 上的四个辅助智能体之一完成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · TechPreacher · `Py` · `choice` · 调用点 [`files/router.py`](https://github.com/TechPreacher/model-router/blob/HEAD/files/router.py)，2026-12-21 模型阅读</sub>

- **[model-effort-router](https://github.com/cmdaltctr/model-effort-router)** — 一个 Claude Code mod：请 Jev 为每条提示打分，再据此设定主对话的推理强度，以及每个子智能体启动时的模型和强度，并在提示页脚显示实际发送的内容。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · cmdaltctr · `TS` · `score` · `choice` · `noul` · 调用点 [`hooks/policy.ts`](https://github.com/cmdaltctr/model-effort-router/blob/HEAD/hooks/policy.ts)，2026-12-14 模型阅读</sub>

- **[model-picker](https://github.com/Tatendaz/model-picker)** — 一个为 Codex 和 Claude Code 提供的插件，随着任务变复杂而推荐模型和推理强度：当工作变难时，它问 Jev 宿主的哪个模型和强度档位合适，并在对话中给出答案，但不会改动任何设置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Tatendaz · `Py` · `choice` · 调用点 [`plugins/codex-model-advisor/scripts/advisor.py`](https://github.com/Tatendaz/model-picker/blob/HEAD/plugins/codex-model-advisor/scripts/advisor.py)，2026-12-09 模型阅读</sub>

- **[model-router](https://github.com/Akurganow/model-router)** — 一个用于 Claude Code、Oh My Pi、OpenClaw 和 Hermes Agent 的插件，为每个子代理任务挑选模型和思考力度：它向决策模型（默认是 Jev）提出两道评分题，即任务需要多少判断、工作量有多大，再把答案映射到某一档。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Akurganow · `TS` · `score` · 调用点 [`src/core/scoring/provider-modules/typesafe.ts`](https://github.com/Akurganow/model-router/blob/HEAD/src/core/scoring/provider-modules/typesafe.ts)，2026-12-02 模型阅读</sub>

- **[model-router-python](https://github.com/TheCoder30ec4/model_router_python)** — Python 库：针对每个提示，先排除上下文、输出长度或预算不合适的模型，再结合实时价格和限额让 Jev 从剩下的模型里选一个，返回模型 id 由你的代码去调用；经 jevai.org 或 OpenRouter 调用 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · TheCoder30ec4 · `Py` · `choice` · 调用点 [`src/model_router/jev.py`](https://github.com/TheCoder30ec4/model_router_python/blob/HEAD/src/model_router/jev.py)，2026-11-11 模型阅读</sub>

- **[ModelRudder](https://github.com/cybrking/modelrudder)** — 面向 macOS 上 Codex 和 Claude Code 的建议式启动器：每个任务向 Jev 提出一个 choice，在从轻量的 GPT-6 Luna 到 GPT-6 Astra 的四档模型配置中选出够用的最轻一档。它只以提示的形式给出建议，换不换模型由你决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · cybrking · `TS` · `choice` · 调用点 [`src/adapters/jev.ts`](https://github.com/cybrking/modelrudder/blob/HEAD/src/adapters/jev.ts)，2026-11-21 模型阅读</sub>

- **[omp-maestro](https://github.com/hsmoviich/omp-maestro)** — 一个面向 oh-my-pi 编码代理的插件和技能合集，作者自己写的部分是一个 Jev 路由器：Jev 为任务选择执行者类别、判断是否委派，并针对每个提示选择模型档位、评估复杂度以及换用更便宜的模型是否稳妥。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hsmoviich · `TS` · `choice` · `noul` · `score` · 调用点 [`extensions/jev-router.ts`](https://github.com/hsmoviich/omp-maestro/blob/HEAD/extensions/jev-router.ts)，2026-12-09 模型阅读</sub>

- **[Open Model Gateway](https://github.com/Arwin-K/open-model-gateway)** — 不是 Jev：一个终端应用，在 Apple Silicon 上把每条提示路由到本地 Qwen 模型：它以 Jev 的 choice 结构询问决策模型哪一档能回答——默认是进程内的 Laya，也可以通过 Ollama 的 System One 端点使用 NVIDIA 的 Nemotron 3.5 Decision，并以 DistilBERT 作为后备。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · Arwin-K · `Py` · `choice` · 引用文件 [`src/laya_gateway/routing/nemotron.py`](https://github.com/Arwin-K/open-model-gateway/blob/HEAD/src/laya_gateway/routing/nemotron.py)，2026-12-24 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[opencode-jev-pre-llm](https://github.com/murilogteixeira/opencode-jev-pre-llm)** — 一个 OpenCode 插件，在大模型推理之前就每条提示询问 Jev：是否只有唯一客观正确的答案、确定性有多高、该直接作答还是需要推理，然后把这一提示注入会话。Jev 不可用时放行，不影响会话。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · murilogteixeira · `TS` · `noul` · `score` · `choice` · 调用点 [`src/jev/client.ts`](https://github.com/murilogteixeira/opencode-jev-pre-llm/blob/HEAD/src/jev/client.ts)，2026-12-15 模型阅读</sub>

- **[pi-auto](https://github.com/ekil1100/pi-auto)** — 一个 Pi 扩展，在每个任务开始前为当前模型选定思考力度：选择器（在配置了凭据时默认是 Jev）针对回答模型支持的力度档位回答一道选择题，扩展再以该力度发送任务，不切换模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ekil1100 · `TS` · `choice` · 调用点 [`src/classifier.ts`](https://github.com/ekil1100/pi-auto/blob/HEAD/src/classifier.ts)，2026-12-01 模型阅读</sub>

- **[pi-jev-pilot](https://github.com/ttdua/pi-jev-pilot)** — 一个 Pi 编程智能体的扩展，让 Jev 决定 Pi 如何处理每条提示和每个子智能体：主会话的思考力度、每个工作者的模型和力度、一条提示所需的那一项技能，以及如何拆分工作的建议，所用模型档位由你配置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ttdua · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/ttdua/pi-jev-pilot/blob/HEAD/src/jev/client.ts)，2026-12-27 模型阅读</sub>

- **[pi-jev-router](https://github.com/philippdubach/pi-jev-router)** — 为 pi 打造的极简帕累托最优 OpenRouter 模型路由器，基于 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · philippdubach · `TS` · 调用点 [`src/classifier.ts`](https://github.com/philippdubach/pi-jev-router/blob/HEAD/src/classifier.ts)，2026-09-24 阅读</sub>

- **[pi-jev-router (Caph-dev)](https://github.com/Caph-dev/pi-jev-router)** — 一个 pi 编码代理扩展，注册一个虚拟模型，把每个请求路由到配置好的模型：它问 Jev 该提示属于普通工作还是复杂工作，再结合执行阶段选择模型槽位，常规的后续请求则留在实现模型上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Caph-dev · `TS` · `choice` · 调用点 [`extensions/lib/classifier.ts`](https://github.com/Caph-dev/pi-jev-router/blob/HEAD/extensions/lib/classifier.ts)，2026-12-08 模型阅读</sub>

- **[pi-typesafe-router](https://github.com/jekozyra/pi-typesafe-router)** — 一个 Pi 扩展：让 Jev 为每个请求分类并路由到合适的模型；在你配置好映射之前默认关闭。 <sub>(机翻)</sub>
  <sub>`插件` · jekozyra · `TS` · 调用点 [`src/config.ts`](https://github.com/jekozyra/pi-typesafe-router/blob/HEAD/src/config.ts)，2026-09-24 阅读</sub>

- **[pydecide](https://github.com/gopaljigaur/decide)** — 一个 Python 库，用同一套 API 调用各种决策模型（TypeSafe 的 Jev、OpenRouter、OpenAI 的 Decisions 端点、开源的 laya 模型、CrossEncoder、按 JSON 提示的 LLM），并把它们串成链：出错或置信度低于阈值的后端会把问题交给下一个。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · gopaljigaur · `Py` · `choice` · `score` · `noul` · 调用点 [`decide/backends/typesafe.py`](https://github.com/gopaljigaur/decide/blob/HEAD/decide/backends/typesafe.py)，2026-11-25 模型阅读</sub>

- **[reasoning-router](https://github.com/robertn702/reasoning-router)** — 用一个 choice 问题询问 Jev 等分类器：编程会话中的每一步需要多少推理力度，这样一个强模型就能同时处理快速修改和疑难调试，而无需手动切换力度；可用于 OpenCode、Pi、Codex CLI，以及任何经其本地代理接入的客户端。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · robertn702 · `TS` · `choice` · 调用点 [`packages/classifiers/src/jev.ts`](https://github.com/robertn702/reasoning-router/blob/HEAD/packages/classifiers/src/jev.ts)，2026-11-07 模型阅读</sub>

- **[reflex](https://github.com/ursuciprian/reflex)** — 面向 Claude Code、Codex CLI、opencode 和 pi 的执行前钩子。工具运行前，它可以问 Jev：这次调用是否会改动、外泄或偏离任务（noul），影响范围多大（score），属于哪个环境（choice）；它还防范提示注入，并挑选 LiteLLM 模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ursuciprian · `JS` · `noul` · `score` · `choice` · 调用点 [`providers.mjs`](https://github.com/ursuciprian/reflex/blob/HEAD/providers.mjs)，2026-11-14 模型阅读</sub>

- **[router-jev](https://github.com/alejandroparis17/router-jev)** — 一个 Claude Code 钩子和技能，按任务轻重把每项任务交给 Claude Code、Codex 和 Antigravity 中合适的智能体：就每条提示向 Jev 提出六个问题，包括任务轻重、类型、是否依赖对话、是否敏感或不可逆，以及是否需要先做决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · alejandroparis17 · `JS` · `choice` · `score` · `noul` · 调用点 [`jev.js`](https://github.com/alejandroparis17/router-jev/blob/HEAD/jev.js)，2026-12-28 模型阅读</sub>

- **[s1kit](https://github.com/Eliot5566/s1kit)** — Python 命令行工具、库和 GitHub Action，用你自己的标注样例测试、校准和路由 System One 决策模型：它让每个已配置的模型（包括 Jev）跑同一套测试，按目标精度为每个问题选出置信度阈值，并在没把握时从最便宜的模型逐级升级。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Eliot5566 · `Py` · 调用点 [`src/s1kit/providers.py`](https://github.com/Eliot5566/s1kit/blob/HEAD/src/s1kit/providers.py)，2026-12-24 模型阅读</sub>

- **[smart-switch](https://github.com/reycn/smart-switch)** — 用前沿 AI 重新想象的 macOS 窗口切换器，由 Jev 做预测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · reycn · `Swift` · 调用点 [`core/src/lib.rs`](https://github.com/reycn/smart-switch/blob/HEAD/core/src/lib.rs)，2026-09-22 阅读</sub>

- **[sommelier](https://github.com/wide3751/sommelier)** — 为每个请求挑选模型和推理强度的 Claude Code mod：Jev 用 score 评估请求需要多少推理，用 noul 判断它是否开启新任务、是否属于高风险操作，代码再把结果映射到 Haiku、Sonnet、Opus 的阶梯上；可选的 choice 会建议一个技能。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · wide3751 · `TS` · `score` · `noul` · `choice` · 调用点 [`hooks/register.ts`](https://github.com/wide3751/sommelier/blob/HEAD/hooks/register.ts)，2026-11-09 模型阅读</sub>

- **[spending-effort-with-jev](https://github.com/Yaxin9Luo/spending-effort-with-jev)** — Claude Code mod：读取你发出的每条消息，用 choice 问 Jev 这个任务值得哪个 /effort 档位，再用 noul 判断一项长时间托管的任务是否还有含糊之处；会话当前档位看起来不对时，提供一键切换，并提醒需求不清。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Yaxin9Luo · `TS` · `choice` · `noul` · 调用点 [`plugins/spending-effort-with-jev/hooks/judge.ts`](https://github.com/Yaxin9Luo/spending-effort-with-jev/blob/HEAD/plugins/spending-effort-with-jev/hooks/judge.ts)，2026-11-10 模型阅读</sub>

- **[stuntdouble](https://github.com/ReallyArtificial/stuntdouble)** — 一个即插即用的 /v1/systemone 代理：应用照常调用 Jev，本地决策模型在影子里回答同样的请求，再报告它们是否会做出同样的决策 —— 按问题、按置信区间、按应用自己的 decide() 分别统计，并给出 Brier、ECE、延迟与成本。回答“能不能换成本地模型”这个问题。
  <sub>`开源项目` · Really Artificial · `JS` · `choice` · `score` · `noul` · 调用点 [`src/backends.mjs`](https://github.com/ReallyArtificial/stuntdouble/blob/HEAD/src/backends.mjs)，2026-09-24 阅读 · ⚠ `疑似 AI 生成`</sub>

- **[switchboard](https://github.com/aniruddh-krovvidi/switchboard)** — 基于 TypeSafe Jev（System One 模型）的 LLM 网关护栏与模型路由器，附带独立的准确率与校准评估。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aniruddh-krovvidi · `Py` · 调用点 [`jev.py`](https://github.com/aniruddh-krovvidi/switchboard/blob/HEAD/jev.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[Switchboard](https://github.com/gauravlahoti/Switchboard)** — 一个采用快慢双模型的 IT 服务台智能体：由 Jev 判断消息是否为真实的 IT 请求、请求者是否有权限、操作是否需要审批，只有需要推理时才调用 Gemini。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gauravlahoti · `Py` · `noul` · `choice` · `score` · 调用点 [`app/jev.py`](https://github.com/gauravlahoti/Switchboard/blob/HEAD/app/jev.py)，2026-12-19 模型阅读</sub>

- **[system-one-router](https://github.com/mmornati/system-one-router)** — 一个兼容 OpenAI 和 Anthropic 接口的网关：由 System One 模型为每条提示挑选 System Two 大模型；它向 Jev 询问提示的难度和风险，并路由到足够胜任的最便宜模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mmornati · `Go` · `score` · `choice` · `noul` · 调用点 [`internal/decision/decision.go`](https://github.com/mmornati/system-one-router/blob/HEAD/internal/decision/decision.go)，2026-12-18 模型阅读</sub>

- **[thinkdial](https://github.com/DmitryBMsk/thinkdial)** — Claude Code mod，按任务设定推理力度：在每一轮之前，以及每个子智能体和 Codex 委派之前，由 Jev 回答任务层级的 choice、0–3 的力度 score，以及任务是否有风险的 noul；只有越过置信度门槛时，钩子才提高或降低力度；任何失败都按放行处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · DmitryBMsk · `TS` · `choice` · `score` · `noul` · 调用点 [`hooks/policy.ts`](https://github.com/DmitryBMsk/thinkdial/blob/HEAD/hooks/policy.ts)，2026-12-24 模型阅读</sub>

- **[tiershift](https://github.com/iamvatsalpatel/tiershift)** — 模型路由器：每个请求都从最便宜的档位开始，只有当 Jev 给出的信号（多步推理、难度、风险高低、安全）越过 YAML 策略时才往上升。在作者的 120 条提示上，它以低 40% 的成本达到旗舰模型的质量；而单用快速模型也得到同样的分数，成本只有 3%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · iamvatsalpatel · `TS` · 调用点 [`bench/experiments/gate-experiment.ts`](https://github.com/iamvatsalpatel/tiershift/blob/HEAD/bench/experiments/gate-experiment.ts)，2026-09-22 阅读</sub>

- **[todo-jev](https://github.com/maker-KK/todo-jev)** — 一个在 AI 代理行动前选择处理路径的任务路由实验：它问 Jev 某个请求属于哪种任务类型或适合哪项专项技能、能否不用大模型在本地处理，然后把请求交给本地规则、技能或基础模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · maker-KK · `Py` · `choice` · `noul` · 调用点 [`app/classifier.py`](https://github.com/maker-KK/todo-jev/blob/HEAD/app/classifier.py)，2026-12-06 模型阅读</sub>

- **[typesafe-cascade](https://github.com/monumei/typesafe-cascade)** — 一个 TypeScript 分类器：先向 Jev 提一个类型化选择题，置信度达到你的阈值就采用其标签；低于阈值、出错或超时，则把请求交给你的 System 2，例如大模型或规则引擎。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · monumei · `TS` · `choice` · 调用点 [`src/cascade.ts`](https://github.com/monumei/typesafe-cascade/blob/HEAD/src/cascade.ts)，2026-12-15 模型阅读</sub>

- **[Veilgate](https://github.com/rajdeepratan/veilgate)** — 面向 LLM 流水线的个人信息与数据防泄漏脱敏防火墙：先用正则找出可疑片段，再由 Jev 用是非题和打分题判断每段（个人信息、密钥、受监管数据、敏感程度），然后放行、脱敏、转交本地模型或拦截，并在回复中还原。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rajdeepratan · `TS` · `noul` · `score` · 调用点 [`packages/core/src/jev/adapter.ts`](https://github.com/rajdeepratan/veilgate/blob/HEAD/packages/core/src/jev/adapter.ts)，2026-12-19 模型阅读</sub>

- **[XavierJev](https://github.com/liu-x27/XavierJev)** — Jev 形状的本地决策层：是非、选择和量表问题都从本地模型单个 token 的 logprob 读出答案；附带一个在留出命令集上测量过的 Claude Code 权限闸门。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · Xinyu Liu · `TS` · `noul` · `choice` · `score` · 引用文件 [`src/gate.ts`](https://github.com/liu-x27/XavierJev/blob/HEAD/src/gate.ts)，2026-09-25 阅读 · ⚠ `并非 Jev 本身` `疑似 AI 生成`</sub>

- **[Jev router: how model routing works, and 16 routers compared](https://madewithjev.com/jev-router)** — 讲解用 Jev 在花钱之前判断下一轮该用哪个模型、工具或 skill 的路由器，说明先降级再升级为什么可能比不路由更贵，并对比了 16 个面向 Claude Code、Codex 和 OpenRouter 的路由器。 <sub>(机翻)</sub>
  <sub>`文章` · Jon Kraayenbrink · ⚠ `作者自荐`</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
