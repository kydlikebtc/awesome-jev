# 人工升级

<sub>[awesome-jev](../../README.zh-CN.md) · [English](human-escalation.md)</sub>

_用校准置信度决定哪些情况必须由人来看。_

这个决策的全部已收录例子 —— 共 161 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#人工升级)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=human-escalation&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#human-escalation)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#human-escalation)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 7 · 调用点 146 · 接口形态 5 · 仅示例 0 · 独立报告 11 · 负面结果 1 · 未引用文件 10。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [TypeSafe AI n8n node](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai) <sub>`插件` · `TS` · `choice` · `noul` · `score`</sub>
- [Cookbook: Classification using confidence](https://docs.typesafe.ai/cookbooks/classification_using_confidence) <sub>`官方文档` · `Py` · `choice`</sub>
- [Cookbook: Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check) <sub>`官方文档` · `Py` · `choice`</sub>
- [Cookbook: Knowledge graph entity alignment](https://docs.typesafe.ai/cookbooks/entity_alignment) <sub>`官方文档` · `Py` · `score`</sub>
- [Cookbook: Self-consistency with choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook) <sub>`官方文档` · `Py` · `choice`</sub>
- [Cookbook: Self-consistency with nouls](https://docs.typesafe.ai/cookbooks/consistency_noul_cookbook) <sub>`官方文档` · `Py` · `noul`</sub>
- [Pattern: Confidence-gated routing](https://docs.typesafe.ai/patterns/confidence-routing) <sub>`官方文档` · `Py`</sub>
- [Confidence](https://docs.typesafe.ai/confidence) <sub>`官方文档`</sub>

## 本仓库的示例

本仓库 [`examples/`](../../examples/) 里归在这个模式下的代码。每一条在下文也都列出，附有摘要；[示例的 README](../../examples/README.md) 说明了它们核验到了哪一步。 <sub>(机翻)</sub>

- [Example: confidence-gated escalation](../../examples/02-confidence-gate/main.py) <sub>`代码片段` · `Py` · `choice` · ⚠ `代码未实测`</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](../benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

- **[TypeSafe AI n8n node](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai)** ⭐ — TypeSafe 官方的 n8n 社区节点。Evaluate 就每个条目向 Jev 提出类型化问题并写入答案；Route 按一个答案把条目送往对应输出，低置信度的选择题可走后备输出，两个是非题阈值之间的可走“不确定”输出。AI Agent 可把它当作工具使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · typesafe-ai · `TS` · `choice` · `noul` · `score` · 调用点 [`nodes/TypeSafeAi/api.ts`](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai/blob/HEAD/nodes/TypeSafeAi/api.ts)，2026-11-04 模型阅读</sub>

- **[Cookbook: Classification using confidence](https://docs.typesafe.ai/cookbooks/classification_using_confidence)** ⭐ — 把年报分入 75 个行业组，再根据答案自身的置信度决定：报这个细分组，还是退回上一层的大类。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[Cookbook: Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check)** ⭐ — 用一个 Choice 对着原文核查引用是否错误或凭空编造，并用它的置信度把边缘情况标出来送审。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[Cookbook: Knowledge graph entity alignment](https://docs.typesafe.ai/cookbooks/entity_alignment)** ⭐ — 判断两份商品目录间 450 个候选配对里哪些指的是同一个东西 —— 一个 Score 就够，它的三级正好对应三种可执行动作。
  <sub>`官方文档` · `Py` · `score`</sub>

- **[Cookbook: Self-consistency with choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook)** ⭐ — 在内容审核决策里显式加入「不确定」这个选项，并衡量标签一致率与自动处置比例之间的取舍。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[Cookbook: Self-consistency with nouls](https://docs.typesafe.ai/cookbooks/consistency_noul_cookbook)** ⭐ — 把不确定的概率转人工复核，同时保留底层的 noul 数值本身，而不是压成一个标签了事。
  <sub>`官方文档` · `Py` · `noul`</sub>

- **[Pattern: Confidence-gated routing](https://docs.typesafe.ai/patterns/confidence-routing)** ⭐ — 把 confidence 当作第二个维度：答案告诉你「是什么」，置信度告诉你「该不该照它执行」。
  <sub>`官方文档` · `Py`</sub>

- **[Confidence](https://docs.typesafe.ai/confidence)** ⭐ — Choice 和 Score 的 confidence 如何从概率推导、Noul 有何不同，以及如何针对问题与应用调节阈值。 <sub>(机翻)</sub>
  <sub>`官方文档`</sub>

- **[Airflow LLMBranchOperator with Jev](https://airflow.apache.org/docs/apache-airflow-providers-common-ai/stable/index.html)** — 把下游任务 id 变成 choice 的选项集，并用最小置信度闸门把不确定的运行转给人处理。
  <sub>`平台集成` · ★10k+ · `Py` · `choice`</sub>

- **[Composio TypeSafe provider](https://github.com/ComposioHQ/composio/tree/next/python/providers/typesafe)** — 把工具目录编译成问题，再从答案还原出 tool call，并为「弃权」和「需确认」两种情况定义了专门的错误类型。
  <sub>`开源项目` · ★10k+ · `Py` · `choice` · 调用点 [`python/providers/typesafe/composio_typesafe/provider.py`](https://github.com/ComposioHQ/composio/blob/HEAD/python/providers/typesafe/composio_typesafe/provider.py)，2026-09-22 阅读</sub>

- **[Inbox Zero: seven email decisions](https://github.com/elie222/inbox-zero)** — 七个互不相同的邮件决策，每个都有自己单独设定的阈值，任何出错都回落到普通 LLM。
  <sub>`开源项目` · ★10k+ · `TS` · `choice` · `noul` · 调用点 [`apps/web/utils/decision-model/decision-model.ts`](https://github.com/elie222/inbox-zero/blob/HEAD/apps/web/utils/decision-model/decision-model.ts)，2026-11-05 模型阅读</sub>

- **[AgentRun](https://github.com/parcha-ai/agentrun)** — 开源平台，在 Claude Code、Codex、OpenCode 或 pi 代理之上加入学习、持久运行和控制面；它的类型化工作流加入 Jev 判断步骤（choice、noul、score、box），由答案和置信度决定一个案例继续执行、交回代理还是送人审核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · parcha-ai · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/jev/src/index.ts`](https://github.com/parcha-ai/agentrun/blob/HEAD/packages/jev/src/index.ts)，2026-11-26 模型阅读</sub>

- **[agent-router](https://github.com/nidhi-singh02/agent-router)** — 为任务挑选编程智能体、模型和推理强度并在 Herdr 中启动它的命令行工具：先用固定规则按额度和共享账号 40% 的保留量筛选，再由 Jev 给剩下的排序并选定强度；遇到重要任务而把握不足时，交回给你选。支持 Cursor、Claude Code、Codex 或 OpenCode。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · nidhi-singh02 · `TS` · 调用点 [`packages/router/src/semantic/typesafe-client.ts`](https://github.com/nidhi-singh02/agent-router/blob/HEAD/packages/router/src/semantic/typesafe-client.ts)，2026-09-22 阅读</sub>

- **[jev-align](https://github.com/sutro-sh/jev-align)** — 从人类反馈出发，构建经过校准的决策函数。
  <sub>`开源项目` · ★100+ · sutro-sh · `Py` · 调用点 [`src/jev_align/jev.py`](https://github.com/sutro-sh/jev-align/blob/HEAD/src/jev_align/jev.py)，2026-09-22 阅读</sub>

- **[Jev-Code-Reviewer](https://github.com/egma-ai/jev-code-reviewer)** — 用于审阅编程 Agent 所提 PR 的本地工具：按书面的优先级规则，用 Jev 的 choice 把每处改动分为 P0、P1 或 P2，默认只显示 P0。不会向 GitHub 发布任何内容。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · egma-ai · `JS` · `choice` · 调用点 [`src/providers.mjs`](https://github.com/egma-ai/jev-code-reviewer/blob/HEAD/src/providers.mjs)，2026-10-24 模型阅读</sub>

- **[jev-forge](https://github.com/zwliJay/jev-forge)** — 并非 Jev：一套合成决策数据、训练并校准小型候选打分模型（JevForge-0.8B）、再通过兼容 Jev 的 API 提供服务的工具链，首个场景是在网页上挑选下一次点击或表单控件。其基准脚本把同一批留出的 choice、noul 和 score 问题发给真正的 Jev 作对比。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · zwlijay · `Py` · 引用文件 [`jevforge/bench_jev.py`](https://github.com/zwliJay/jev-forge/blob/HEAD/jevforge/bench_jev.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jev-review](https://github.com/devagrawal09/jev-review)** — 代码审查前先过一遍 Jev，把高风险改动挑出来，再交给更贵的大模型或人。带本地看板。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · `score` · `noul` · 调用点 [`src/review/codebase-judgments.ts`](https://github.com/devagrawal09/jev-review/blob/HEAD/src/review/codebase-judgments.ts)，2026-09-22 阅读</sub>

- **[neurolink](https://github.com/juspay/neurolink)** — 用一套 TypeScript 接口对接多家 AI 供应商，覆盖生成、流式与决策三种推理形态；决策由 TypeSafe Jev 或开源权重的 Laya 返回类型化、经过校准的判断，而非文本。 <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · juspay · `TS` · 调用点 [`src/lib/providers/typesafe.ts`](https://github.com/juspay/neurolink/blob/HEAD/src/lib/providers/typesafe.ts)，2026-09-22 阅读</sub>

- **[smithers](https://github.com/smithersai/smithers)** — 用 TypeScript 流程文件维护代码库的工作流框架。其流程经 Vercel AI Gateway 询问 Jev：一条 TODO 走哪条路线（实现、缺陷、新功能或关闭），以及一个 GitHub issue 在投入编程智能体之前需要什么；只有需要改代码的 issue 会被认领，其余留给人处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · smithersai · `TS` · `choice` · 调用点 [`packages/smithers/agent/model/src/Evaluator.ts`](https://github.com/smithersai/smithers/blob/HEAD/packages/smithers/agent/model/src/Evaluator.ts)，2026-11-05 模型阅读</sub>

- **[/slopgap](https://github.com/OptikToolsGit/Slopgap)** — 一个面向编程智能体的监督技能：对智能体实时的思考、对话和工具调用运行约 225 项快速 Jev 检查，把偏离情况报告到单独的监控对话，并对行为不当的智能体进行提醒、终止或记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · OptikToolsGit · `JS` · `noul` · `choice` · `score` · 调用点 [`slopgap/skill/scripts/slopgap_config.mjs`](https://github.com/OptikToolsGit/Slopgap/blob/HEAD/slopgap/skill/scripts/slopgap_config.mjs)，2026-12-18 模型阅读</sub>

- **[awesome-jev](https://github.com/daftAI2026/awesome-jev)** — System One / Jev 社区目录：围绕类型化决策的 GitHub 项目与文章。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · daftai2026 · `TS` · 调用点 [`scripts/jev-client.ts`](https://github.com/daftAI2026/awesome-jev/blob/HEAD/scripts/jev-client.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[captaincore](https://github.com/CaptainCore/captaincore)** — 自动化 WordPress 运维的命令行应用。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · captaincore · `Go` · 调用点 [`typesafe/client.go`](https://github.com/CaptainCore/captaincore/blob/HEAD/typesafe/client.go)，2026-09-22 阅读</sub>

- **[Connect Tycoon](https://github.com/wonseokjung/connect-tycoon)** — 一个韩语公司模拟器，用强化学习训练决策模型：每个部门的决定（退款、库存、客服、欺诈）都是 Jev 请求格式的选择题，OpenRouterJev 还可以让真正的 Jev 坐上老板的位置，用来对比或记录训练数据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · wonseokjung · `Py` · `choice` · 调用点 [`connect_tycoon/jev.py`](https://github.com/wonseokjung/connect-tycoon/blob/HEAD/connect_tycoon/jev.py)，2026-12-11 模型阅读</sub>

- **[discern](https://github.com/doeixd/discern)** — 类型安全、感知不确定性的语义模式匹配与控制流。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · doeixd · `TS` · 调用点 [`examples/headline.ts`](https://github.com/doeixd/discern/blob/HEAD/examples/headline.ts)，2026-09-22 阅读</sub>

- **[dspy-typesafeify](https://github.com/typesafeainate/dspy-typesafeify)** — 给 dspy Signature 加一个装饰器，在合适处自动改用 TypeSafe。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · typesafeainate · `Py` · 调用点 [`examples/typesafe_dspy_ticket_triage/run_demo.py`](https://github.com/typesafeainate/dspy-typesafeify/blob/HEAD/examples/typesafe_dspy_ticket_triage/run_demo.py)，2026-09-22 阅读</sub>

- **[Gatekeeper](https://github.com/AgriciDaniel/gatekeeper)** — Claude Code 钩子，在 AI 自行挑选之前决定由哪个智能体或技能处理一条提示：YAML 规则手册先处理代码能判定的部分，其余的由 Jev 以 Choice 回答归哪个处理者，再按置信区间转成转交、建议、确认、上报、拦截或放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · AgriciDaniel · `Py` · `choice` · `noul` · 调用点 [`gatekeeper/jev.py`](https://github.com/AgriciDaniel/gatekeeper/blob/HEAD/gatekeeper/jev.py)，2026-11-01 模型阅读</sub>

- **[Git Ontology Agent](https://github.com/gogoymh/git-ontology-agent)** — 一个把每个请求放在独立 Git 分支上运行、并用本体记录依赖关系的代理：由决策模型（示例中是 Jev）判断新消息是对进行中工作的补充、更正、取消还是独立请求，针对哪个请求，以及冲突时保留哪个值。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · gogoymh · `Py` · `choice` · `noul` · 调用点 [`goa/agent.py`](https://github.com/gogoymh/git-ontology-agent/blob/HEAD/goa/agent.py)，2026-12-04 模型阅读</sub>

- **[james_library](https://github.com/topherchris420/james_library)** — R.A.I.N. Lab：一个实验性的科学智能体架构，把快速的本地判断、独立的概率判断与推理分离开来。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · topherchris420 · `Rs` · 调用点 [`james_library/judgment/typesafe.py`](https://github.com/topherchris420/james_library/blob/HEAD/james_library/judgment/typesafe.py)，2026-09-24 阅读 · ⚠ `已归档`</sub>

- **[Jev tutorial (FastCampus)](https://github.com/teddylee777/fastcampus-jev)** — 一套韩语课程，通过 OpenRouter 把 Jev 接到 DeepAgents（LangGraph）智能体上，含 13 个 notebook 和一个示例应用：Jev 负责选工具、充当护栏、拦截高风险操作，说话则交给 LLM。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · teddylee777 · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_agent/jev.py`](https://github.com/teddylee777/fastcampus-jev/blob/HEAD/jev_agent/jev.py)，2026-12-11 模型阅读</sub>

- **[jev-agent-skill-router](https://github.com/GodsBoy/jev-agent-skill-router)** — 类型化、带置信度感知的 agent 技能路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · godsboy · `Py` · 调用点 [`src/jev_router/transport.py`](https://github.com/GodsBoy/jev-agent-skill-router/blob/HEAD/src/jev_router/transport.py)，2026-09-22 阅读</sub>

- **[jev-apply](https://github.com/theadaply/jev-apply)** — 面向命令行智能体的求职申请技能，会记住你的答案：Jev 为 Greenhouse、Ashby 或 Lever 表单的每个字段挑选合适的已存答案，并始终提供“都不合适”的出口；置信度低于阈值时，该字段交回给你，而不是去猜。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · theadaply · `JS` · `choice` · `noul` · 调用点 [`src/jev/client.mjs`](https://github.com/theadaply/jev-apply/blob/HEAD/src/jev/client.mjs)，2026-11-03 模型阅读</sub>

- **[jev-benchmarks](https://github.com/AbdelStark/jev-benchmarks)** — 面向类型化决策模型的概率感知评测：校准度、选择性风险、延迟，以及可复现的基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · abdelstark · `Py` · 调用点 [`src/jev_benchmarks/adapters/jev.py`](https://github.com/AbdelStark/jev-benchmarks/blob/HEAD/src/jev_benchmarks/adapters/jev.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-browse](https://github.com/danielnc/jev-browse)** — 为 browser-harness 提供的辅助函数，让 Claude Code 或 Codex 用一次 fast_run 调用交出整个网站子任务：每一步都由 Jev 决定，必须停下时返回带类型的原因。它移植自 browser-use/jev-ultrafast；作者报告速度快 1.6–3.0 倍、成本低 2.1–5.3 倍。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · danielnc · `Py` · 调用点 [`jev_browse/config.py`](https://github.com/danielnc/jev-browse/blob/HEAD/jev_browse/config.py)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-calibrate](https://github.com/smkrv/jev-calibrate)** — 用你自己的标注数据校准 Jev 的问题：在标注样本上调 criteria，在留出集上确认。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · smkrv · `TS` · 调用点 [`src/client.ts`](https://github.com/smkrv/jev-calibrate/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[jev-call-router](https://github.com/rayanweragala/jev-call-router)** — 一个位于 Asterisk 等 PBX 与呼叫目的地之间的 TypeScript 服务：Jev 把来电者说的话归入你定义的路由，服务再把每个答案映射为明确的呼叫动作，因此 Jev 从不直接控制 PBX。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · rayanweragala · `TS` · `choice` · 调用点 [`src/jev.ts`](https://github.com/rayanweragala/jev-call-router/blob/HEAD/src/jev.ts)，2026-12-11 模型阅读</sub>

- **[jev-dspy-lab](https://github.com/jmanhype/jev-dspy-lab)** — 在 DSPy 工作流中对 Jev 决策做可复现的校准与选择性风险基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · jmanhype · `Py` · 调用点 [`src/jev_dspy_lab/live.py`](https://github.com/jmanhype/jev-dspy-lab/blob/HEAD/src/jev_dspy_lab/live.py)，2026-09-22 阅读</sub>

- **[jev-engineering](https://github.com/eugeniughelbur/jev-engineering)** — Claude Code 的 PreToolUse 门禁：先用正则硬规则和只读白名单，再用一个 Noul 和一个 Choice 判定放行、询问或拒绝，明确安全的命令无需权限确认。附 Codex、Cursor、OpenCode 适配和 review-router GitHub Action。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · eugeniughelbur · `Py` · `noul` · `choice` · 调用点 [`jev_gate.py`](https://github.com/eugeniughelbur/jev-engineering/blob/HEAD/jev_gate.py)，2026-09-28 阅读 · ⚠ `作者自荐`</sub>

- **[jev-handson](https://github.com/jkf87/jev-handson)** — 韩语实践课程，讲如何把 Jev 接入 Claude Code、Codex 和 OpenClaw。第 2 讲的消息路由器在一次请求中问：走哪条路线（闲聊、任务、不明确或垃圾信息）、交给哪个执行者（Codex、Claude Code、调度器、GPU 服务器或都不合适），再用一个 noul 问执行前是否必须由人确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · jkf87 · `JS` · `choice` · `noul` · 调用点 [`02_라우터/code/mini/router.mjs`](https://github.com/jkf87/jev-handson/blob/HEAD/02_%EB%9D%BC%EC%9A%B0%ED%84%B0/code/mini/router.mjs)，2026-11-12 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-harness](https://github.com/AntonioCoppe/jev-harness)** — Jev 决策 harness：置信闸门、影子模式、配方与评测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · antoniocoppe · `TS` · 调用点 [`demos/proof/row-filter/run.ts`](https://github.com/AntonioCoppe/jev-harness/blob/HEAD/demos/proof/row-filter/run.ts)，2026-09-22 阅读</sub>

- **[jev-judge-mcp](https://github.com/PyModel/jev-judge-mcp)** — 面向 MCP 智能体的带类型判断工具：把 TypeSafe Jev 模型包装成 verify、screen、find、classify、rerank、decide、compare 等工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · pymodel · `Py` · 调用点 [`src/jev_judge_mcp/domain/questions.py`](https://github.com/PyModel/jev-judge-mcp/blob/HEAD/src/jev_judge_mcp/domain/questions.py)，2026-09-24 阅读</sub>

- **[jev-mcp](https://github.com/legostin/jev-mcp)** — 让 Claude Code、Codex 等智能体操作真实 Chrome 浏览器的 MCP 服务器：Jev 回答 choice、noul 和 score，例如哪个元素是出发城市输入框、一次点击是否生效；有把握时工具直接执行，可撤销的步骤会换个候选再试，任何不可撤销的操作之前都先问智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · legostin · `TS` · `choice` · `noul` · `score` · 调用点 [`src/core/jev/client.ts`](https://github.com/legostin/jev-mcp/blob/HEAD/src/core/jev/client.ts)，2026-11-09 模型阅读</sub>

- **[Jev-Moderation-Bot](https://github.com/brainstormity/S1-Discord-Moderator)** — 一个 Discord 审核机器人：用 Choice 给每条消息定级、用 Noul 表示封禁紧急度，管理员一旦赦免，该消息会作为「安全先例」注入后续请求。
  <sub>`开源项目` · ★10+ · brainstormity · `Py` · `choice` · `noul` · 调用点 [`typesafe/__init__.py`](https://github.com/brainstormity/S1-Discord-Moderator/blob/HEAD/typesafe/__init__.py)，2026-09-22 阅读</sub>

- **[jev-phishing-bench](https://github.com/anisselbd/jev-phishing-bench)** — 在 2000 封钓鱼邮件上对比 Jev 与一个轻量 LLM：准确率、校准度、延迟、成本。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · anisselbd · `Py` · 调用点 [`run_jev.py`](https://github.com/anisselbd/jev-phishing-bench/blob/HEAD/run_jev.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jeval](https://github.com/rlaope/jeval)** — 衡量 Jev 分类器的置信度究竟值多少，并根据出错的代价设定交给人类处理的分界线。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · rlaope · `Py` · 调用点 [`jeval/collect.py`](https://github.com/rlaope/jeval/blob/HEAD/jeval/collect.py)，2026-09-24 阅读</sub>

- **[jevalyn](https://github.com/Ray-Hughes/jevalyn)** — 给 Rails 应用的决策层：对 Jev System One API 的 Rails 原生封装。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ray-hughes · `Rb` · 调用点 [`lib/jevalyn/configuration.rb`](https://github.com/Ray-Hughes/jevalyn/blob/HEAD/lib/jevalyn/configuration.rb)，2026-09-22 阅读</sub>

- **[jevcal](https://github.com/abhixhek/jevcal)** — 对着一个 LLM 教师模型做校准、定阈值和漂移检查 —— 而不是靠猜。
  <sub>`开源项目` · ★10+ · abhixhek · `Py` · 调用点 [`src/jevcal/providers/typesafe.py`](https://github.com/abhixhek/jevcal/blob/HEAD/src/jevcal/providers/typesafe.py)，2026-09-22 阅读</sub>

- **[jevelry](https://github.com/backant-io/jevelry)** — 命令行、终端界面和库，把给 Jev 的问题写成名为 jevel 的小文件；自带十七个，覆盖工单、issue、pull request、日志、告警和失败的测试。每个答案的确定程度被转换为执行、标记给人看或回退，所有决策都会记录，以便按实际结果调整阈值。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · backant-io · `TS` · `choice` · `noul` · `score` · 调用点 [`src/ask.ts`](https://github.com/backant-io/jevelry/blob/HEAD/src/ask.ts)，2026-11-04 模型阅读</sub>

- **[jevflow](https://github.com/Mawfyy/jevflow)** — 把概率式 AI 决策做成可组合的后端原语。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · mawfyy · `TS` · 调用点 [`packages/provider-jev/src/index.ts`](https://github.com/Mawfyy/jevflow/blob/HEAD/packages/provider-jev/src/index.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jevintegration for SAP Commerce](https://github.com/emenowicz/jev-sap-commerce)** — SAP Commerce 扩展：Jev 为每条商品评论回答四个 noul（是否辱骂、是否垃圾内容、是否含个人数据、是否与商品相关），只有越过你设定的阈值时代码才批准或拒绝；另用 choice 沿类目树逐层建议类目，并建议分类属性值；拿不准的都留给人处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · emenowicz · `Java` · `noul` · `choice` · 调用点 [`jevintegration/src/org/jevintegration/JevClient.java`](https://github.com/emenowicz/jev-sap-commerce/blob/HEAD/jevintegration/src/org/jevintegration/JevClient.java)，2026-11-08 模型阅读</sub>

- **[Jevline](https://github.com/tsale/jevline)** — 基于安全遥测数据划定事件范围：从一个已确认恶意的进程出发，针对日志所关联的每个进程、账户、主机、地址或域名，询问 Jev 它是否属于同一事件，并逐轮追踪新加入的部分。接近阈值的答案会标记出来交由分析师复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · tsale · `TS` · `noul` · 调用点 [`engine/src/jev.ts`](https://github.com/tsale/jevline/blob/HEAD/engine/src/jev.ts)，2026-10-31 模型阅读</sub>

- **[jevmory](https://github.com/romiluz13/jevmory)** — 编程智能体的本地记忆：钩子把会话中真正说过的话按原文引语保存；jevmory audit 针对 MEMORY.md 的每一行问 Jev：已保存的证据是支持还是反驳它，并把各行标为保留、过时、错误或无依据。只用 Python 标准库和 SQLite；评分须主动开启。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · romiluz13 · `Py` · 调用点 [`jevmory/cli.py`](https://github.com/romiluz13/jevmory/blob/HEAD/jevmory/cli.py)，2026-09-22 阅读</sub>

- **[jevotron](https://github.com/ai4curation/jevotron)** — 命令行字段级异常检测工具，支持 CSV、JSON、文本、SQLite 和 DuckDB：Jev 结合可选的指导说明和示例，为每条记录的每个字段标注 NORMAL 或 ANOMALY，或你自定义的类别，输出按置信度排序的复核队列。SQLite 缓存会复用以往的判断结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ai4curation · `Py` · `choice` · 调用点 [`src/jevotron/client.py`](https://github.com/ai4curation/jevotron/blob/HEAD/src/jevotron/client.py)，2026-11-03 模型阅读</sub>

- **[jevwire](https://github.com/Brainwires/jevwire)** — 给智能体的 Jev 决策层：MCP server、可嵌入的 DecisionModel 库，以及一个只做升级的 Claude Code 插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · brainwires · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/Brainwires/jevwire/blob/HEAD/src/jev/client.ts)，2026-09-22 阅读</sub>

- **[laya-opencv](https://github.com/uu889/laya-opencv)** — 面向决策模型的本地工作台和安装包（Windows、Linux）。检测方案把 OpenCV 测量值变成规则检查，再向本地 Laya、TypeSafe 的 Jev 或 aiask.me 提出 Choice、Noul 和 Score 问题；规则与模型不一致或置信度低的结果会标记为待人工复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · uu889 · `Py` · `choice` · `noul` · `score` · 调用点 [`app/launcher.py`](https://github.com/uu889/laya-opencv/blob/HEAD/app/launcher.py)，2026-11-05 模型阅读</sub>

- **[OpenJev for opencode](https://github.com/darwintechlab/openjev)** — opencode 插件，把 Jev 作为工具（jev_choice、jev_noul、jev_score、jev_ask）交给智能体，用来做原本要问 LLM 的小决定，比如某条命令是否安全、工单该派给哪个团队。每个答案都附带一道关卡：有把握时直接执行，没把握时上报。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · darwintechlab · `TS` · `choice` · `noul` · `score` · 调用点 [`src/client.ts`](https://github.com/darwintechlab/openjev/blob/HEAD/src/client.ts)，2026-11-13 模型阅读</sub>

- **[Orchvia](https://github.com/masonlee39/orchvia)** — 在你自己的应用里把 Claude Code 和 Codex 智能体组成团队运行。它的可选路由层向可插拔的评判者（Jev 或纯规则）提出 Choice、Noul 和 Score 类型的问题，判断由哪个智能体接手请求；置信度低于 0.85 或差距小于 0.2 时，提议要等人确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · masonlee39 · `Py` · `choice` · `noul` · `score` · 调用点 [`python/src/orchvia/routing.py`](https://github.com/masonlee39/orchvia/blob/HEAD/python/src/orchvia/routing.py)，2026-11-05 模型阅读</sub>

- **[pi-quiet-ask](https://github.com/HyunjunJeon/pi-quiet-ask)** — 把 Jev 作为 pi 编程智能体的安静决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · hyunjunjeon · `TS` · 调用点 [`bench/src/jev_bench/providers/jev.py`](https://github.com/HyunjunJeon/pi-quiet-ask/blob/HEAD/bench/src/jev_bench/providers/jev.py)，2026-09-22 阅读</sub>

- **[poorjev](https://github.com/rupeshpoojary9/poorjev)** — 开源的本地 Jev 替代品：一个有可证校准置信度的 System One 决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · rupeshpoojary9 · `Py` · 引用文件 [`crossbench/jev_client.py`](https://github.com/rupeshpoojary9/poorjev/blob/HEAD/crossbench/jev_client.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[solvi](https://github.com/solvi-ai/solvi)** — Python 决策运行时，内置 System One API 适配器：由 Jev、LLM 或本地模型给出类型化答案，再由硬性检查、规则和校准阈值决定采纳、弃权或转交人工；每个决策都保存为可重放的哈希链记录。 <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · mxkuzn · `Py` · `choice` · `noul` · 调用点 [`src/solvi/core/deciders/systemone.py`](https://github.com/solvi-ai/solvi/blob/HEAD/src/solvi/core/deciders/systemone.py)，2026-10-23 阅读 · ⚠ `作者自荐`</sub>

- **[toolgate](https://github.com/RiskAverseTech/toolgate)** — 面向 AI 智能体的开源自动模式：一个校准过的工具调用防火墙。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · riskaversetech · `TS` · 调用点 [`src/backends/typesafe.ts`](https://github.com/RiskAverseTech/toolgate/blob/HEAD/src/backends/typesafe.ts)，2026-09-22 阅读</sub>

- **[assay-001](https://github.com/jourdanlabs/assay-001)** — ASSAY-001：对 Jev 校准度与类型安全宣称的独立、预注册验证。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jourdanlabs · `Py` · 调用点 [`harness/run.py`](https://github.com/jourdanlabs/assay-001/blob/HEAD/harness/run.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[BizzJev](https://github.com/havietkok-sys/BizzJev)** — 一个针对客户消息的语义闸门实验项目：把文本和所有启用的闸门一次性发给 Jev，每个闸门是一个是非题，再用业务阈值把概率映射为 NO、REVIEW 或 YES；另有一个流水线客户端询问路由、紧急程度以及客户是否想取消。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · havietkok-sys · `C#` · `choice` · `score` · `noul` · 调用点 [`src/BizzJev.Lab/Infrastructure/TypeSafe/DecisionPipelineClient.cs`](https://github.com/havietkok-sys/BizzJev/blob/HEAD/src/BizzJev.Lab/Infrastructure/TypeSafe/DecisionPipelineClient.cs)，2026-12-26 模型阅读 · ⚠ `无许可证`</sub>

- **[Callpoint](https://github.com/rcmeadow/callpoint)** — 一个事故决策支持演示，模型负责判断、代码负责决定：Jev 针对每个加权目标给每个应对方案打分并检查硬性规则，普通代码对方案排序；每有新事实就重新提问，直到结论明确或差距过小无法决断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rcmeadow · `TS` · `score` · `noul` · 调用点 [`src/server/jev.ts`](https://github.com/rcmeadow/callpoint/blob/HEAD/src/server/jev.ts)，2026-12-08 模型阅读</sub>

- **[Croma + TypeSafe AI](https://github.com/croma-labs/croma-jev)** — 一个政务科技黑客松模板，逐条读取哥伦比亚官方记录（如法院判决和合同）：Jev 对每条记录回答带概率的是非问题，公开的规则决定处理方式，不确定的情况交给人工。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · croma-labs · `TS` · `noul` · 调用点 [`src/lib/jev.ts`](https://github.com/croma-labs/croma-jev/blob/HEAD/src/lib/jev.ts)，2027-01-01 模型阅读</sub>

- **[daf-jev](https://github.com/docxology/daf-jev)** — 可组合的 Python 工具包：问题构造器、置信闸门等。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · docxology · `Py` · 调用点 [`src/daf_jev/client.py`](https://github.com/docxology/daf-jev/blob/HEAD/src/daf_jev/client.py)，2026-09-22 阅读</sub>

- **[Decision model cookbook](https://github.com/cobusgreyling/decision-model-cookbook)** — 一份把客服台完整跑通的示例：十条消息各自作为一次调用发给 Jev，每次带八个类型化问题，再由一段简短的代码关卡把答案变成转派、拆分、拦截或关闭，录制的运行结果保存在仓库里。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · cobusgreyling · `Py` · `choice` · `noul` · `score` · 调用点 [`cookbook/client.py`](https://github.com/cobusgreyling/decision-model-cookbook/blob/HEAD/cookbook/client.py)，2026-12-12 模型阅读 · ⚠ `仅一次提交`</sub>

- **[decision-models-lab](https://github.com/shashikantdev3/decision-models-lab)** — 通过 OpenRouter 的 decisions API 学习决策模型的实验室，把 Jev 和 Microsoft Decision-1 并排对比。hello-world 用一次调用分拣工单：是否紧急（noul）、派给哪个团队（choice）、严重程度（score）；后面的步骤把没把握的情况上报给 Claude。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · shashikantdev3 · `JS` · `noul` · `choice` · `score` · 调用点 [`examples/hello-world/hello.mjs`](https://github.com/shashikantdev3/decision-models-lab/blob/HEAD/examples/hello-world/hello.mjs)，2026-11-14 模型阅读</sub>

- **[DecisionOps](https://github.com/ellisgeeker/DecisionOps)** — 一个面向 Jev 等决策模型的可靠性工具包：上线前测量校准并认证一个置信度阈值，上线后依据该认证路由每个决策，把其余的升级给 LLM 或人工，抽取审计样本，监测漂移并重新认证。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ellisgeeker · `Py` · 调用点 [`src/decisionops/adapters/jev.py`](https://github.com/ellisgeeker/DecisionOps/blob/HEAD/src/decisionops/adapters/jev.py)，2026-12-29 模型阅读</sub>

- **[Deterministic Voice IVR](https://github.com/nayeemrahman13/voice-ivr)** — 面向 Pipecat 流水线的语音电话菜单：来电者说话或按键，由 Jev 带概率地识别意图，并可用 noul 和 choice 问题提取细节，语音合成只朗读审定过的话术，开放式分支则转交人工或智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · nayeemrahman13 · `TS` · `choice` · `noul` · 调用点 [`lib/jev.ts`](https://github.com/nayeemrahman13/voice-ivr/blob/HEAD/lib/jev.ts)，2026-12-14 模型阅读 · ⚠ `无许可证`</sub>

- **[Doorman (jev-bouncer)](https://github.com/farahabuhmaidan/jev-bouncer)** — 一个针对工作消息的注意力过滤器：每条 Slack 私信、邮件、日历变更或失败的 CI 运行都成为一个事件，Jev 对其作出几项小判断，再由普通代码决定是打断、合并、委派还是丢弃；LLM 只负责撰写回复和摘要。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · farahabuhmaidan · `Py` · `choice` · `score` · `noul` · 调用点 [`pipeline/jev.py`](https://github.com/farahabuhmaidan/jev-bouncer/blob/HEAD/pipeline/jev.py)，2026-12-30 模型阅读</sub>

- **[dsh-jev-advisor](https://github.com/gordan-code/dsh-jev-advisor)** — DeepSeek Harness 插件，把 Jev 的第二意见展示给你而不是智能体：对智能体的选择题给出推荐选项和概率，对工具审批建议“允许一次”或“拒绝”并附风险分，对计划给出就绪程度。在你采纳之前，什么都不会提交给 DeepSeek Harness。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · gordan-code · `JS` · `choice` · `noul` · `score` · 调用点 [`src/index.js`](https://github.com/gordan-code/dsh-jev-advisor/blob/HEAD/src/index.js)，2026-11-18 模型阅读</sub>

- **[dsh-jev-goal-judge](https://github.com/kittimzhe/dsh-jev-goal-judge)** — 在 DeepSeek Harness 的目标轮次之间做进度检查：Jev 判断目标是否已达成、本轮进展多少、智能体是否再次卡在同一障碍上，以及下一步该采取什么行动，让框架及时停止或纠偏，而不是按计数器空耗轮次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kittimzhe · `TS` · `noul` · `score` · `choice` · 调用点 [`src/config.ts`](https://github.com/kittimzhe/dsh-jev-goal-judge/blob/HEAD/src/config.ts)，2026-12-20 模型阅读</sub>

- **[Edward](https://github.com/VeridicalTech/Edward)** — 给无人值守运行的编码智能体用的监督器：规则监视事件流，一组探测问题在一次批量请求里用 choice 问 Jev 智能体的行为轨迹是否仍然正常；随后由代码决定让它继续、暂停、取消还是阻止，每个决定都附带签名回执。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · VeridicalTech · `Py` · `choice` · `noul` · 调用点 [`edward/backends.py`](https://github.com/VeridicalTech/Edward/blob/HEAD/edward/backends.py)，2026-11-09 模型阅读</sub>

- **[Example: confidence-gated escalation](https://github.com/kydlikebtc/awesome-jev/blob/main/examples/02-confidence-gate/main.py)** — 带「自动执行或转人工」闸门的路由；策略函数刻意留空 —— 阈值该定在哪，是你的决定。
  <sub>`代码片段` · `Py` · `choice` · 调用点 [`examples/02-confidence-gate/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/02-confidence-gate/main.py)，2026-09-22 阅读 · ⚠ `代码未实测`</sub>

- **[Fast decisions with Jev, slow thinking with an LLM](https://github.com/emiroberti77/jev-py-integration)** — 一个小型客服工单分诊流程，用来讲解系统一与系统二：每张工单调用一次 Jev，问三个 noul（是否紧急、是否愤怒、是否需要人工）和一个意图 choice；再由普通的 if 语句丢弃垃圾信息，只把紧急、愤怒或需要人工的工单交给 LLM 写回复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · emiroberti77 · `Py` · `noul` · `choice` · 调用点 [`code_2/app.py`](https://github.com/emiroberti77/jev-py-integration/blob/HEAD/code_2/app.py)，2026-11-24 模型阅读 · ⚠ `无许可证`</sub>

- **[Fault Diagnosis PoC](https://github.com/meddle-connect/jev-fault-diagnosis-poc)** — 一个概念验证项目，通过模拟的 Modbus 设备回放压缩机遥测数据：由代码发现可疑行为，再由 Jev 回答这是机器手册里的哪种故障（或都不是）、有多严重、有多确定，答案再对照复核和开工单的阈值处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · meddle-connect · `TS` · `choice` · `noul` · `score` · 调用点 [`apps/backend/src/decision/jev/index.ts`](https://github.com/meddle-connect/jev-fault-diagnosis-poc/blob/HEAD/apps/backend/src/decision/jev/index.ts)，2026-12-12 模型阅读</sub>

- **[Frontier Orchestration](https://github.com/bebecap/frontier-orchestration)** — 一个把高风险工作分派给 Claude、Codex 和 Gemini 的智能体技能：由 System One 模型为每项任务选模型，并把选择判为执行、升级或拒绝，同时定下复核级别和投入程度，结果再交给另一家厂商的模型复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bebecap · `Py` · `choice` · `noul` · `score` · 调用点 [`skills/frontier-orchestration/scripts/fo_config.py`](https://github.com/bebecap/frontier-orchestration/blob/HEAD/skills/frontier-orchestration/scripts/fo_config.py)，2026-12-13 模型阅读</sub>

- **[grok-jev-guard](https://github.com/0xwhrari/grok-jev-guard)** — Grok Bot 的类型化预检与审批层：硬性边界由本地策略掌控，模糊情况交给 Jev 判断，Grok Bot 只在返回的范围内执行。 <sub>(机翻)</sub>
  <sub>`开源项目` · 0xwhrari · `Py` · 调用点 [`src/grok_jev_guard/jev.py`](https://github.com/0xwhrari/grok-jev-guard/blob/HEAD/src/grok_jev_guard/jev.py)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[grokbot-jev-skills](https://github.com/fal3/grokbot-jev-skills)** — 为 Grok Bot 及其他智能体准备的十个技能，通过 hermes-jev-skills 的 jev 命令行工具询问 Jev（安装脚本会固定其版本，并加上一层响应校验）：该读哪些搜索结果、如何整理邮箱或分诊客服消息、例行任务是否应唤醒用户，以及保留哪些对话轮次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · fal3 · `Py` · `sh` · 调用点 [`tools/jev_runtime.py`](https://github.com/fal3/grokbot-jev-skills/blob/HEAD/tools/jev_runtime.py)，2026-12-24 模型阅读</sub>

- **[guardrail-chatbot-jev](https://github.com/Nhat-Nguyet/guardrail-chatbot-jev)** — 一个支持 Python、TypeScript 和 Go 的聊天机器人防护库：Jev 按对应 MLCommons AILuminate、Llama Guard 和 OWASP 的 18 个风险类别判断每轮用户输入和回复，三种语言给出相同裁决：拦截、排队人工复核或放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Nhat-Nguyet · `Py` · `TS` · `Go` · `noul` · `choice` · `score` · 调用点 [`python/src/guardrail_chatbot_jev/client.py`](https://github.com/Nhat-Nguyet/guardrail-chatbot-jev/blob/HEAD/python/src/guardrail_chatbot_jev/client.py)，2026-12-20 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Gut Check for Home Assistant](https://github.com/funkadelic/ha-gutcheck)** — Home Assistant 集成，每周用 Jev 做一次体检：给待装的更新打分（score），并为区域、设备类别、标签和记录器设置挑选建议（choice）。Jev 没把握时不碰该项，所有发现都放在 Repairs（修复）里等主人处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · funkadelic · `Py` · `choice` · `score` · 调用点 [`custom_components/gutcheck/client.py`](https://github.com/funkadelic/ha-gutcheck/blob/HEAD/custom_components/gutcheck/client.py)，2026-11-14 模型阅读</sub>

- **[Handoff Graph](https://github.com/aashish-g03/handoff-graph)** — 能记住“谁把什么交给了谁”的 issue 分派：学习者把每次转交记录到 FalkorDB 图中，路由器对每个候选负责人向 Jev 提一个具体问题，然后分派 issue、再追问一次或交给人工。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aashish-g03 · `Py` · `noul` · `score` · `choice` · 调用点 [`src/handoff_graph/decide.py`](https://github.com/aashish-g03/handoff-graph/blob/HEAD/src/handoff_graph/decide.py)，2026-12-19 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[HF Decision Model Triage and Second Opinion App](https://github.com/hidefujimori/hf-second-opinion-triage)** — 一个 Splunk Enterprise Security 应用，在 ES AI SOC Analyst 旁为告警结果提供第二意见：把每条结果发给 Jev，显示建议处置（如真阳性、误报或良性）及其置信度，以及与分诊智能体的一致率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · hidefujimori · `Py` · `choice` · `score` · `noul` · 调用点 [`app/second_opinion_triage/bin/jev_triage/jev_client.py`](https://github.com/hidefujimori/hf-second-opinion-triage/blob/HEAD/app/second_opinion_triage/bin/jev_triage/jev_client.py)，2026-12-29 模型阅读</sub>

- **[Hiep Paseo plugins](https://github.com/hieppp/hiep-paseo-plugin)** — Paseo 智能体应用的一组插件，其中三个用到 Jev：一个权限门，用 noul 判断 shell 命令是否只读，用 choice 决定允许、拒绝还是交给你；一个编排器，把委派的任务路由到某个模型和推理强度；以及一个 MCP 评估工具。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hieppp · `TS` · `noul` · `choice` · 调用点 [`plugins/jev-permission-gate/server/jev-worker.ts`](https://github.com/hieppp/hiep-paseo-plugin/blob/HEAD/plugins/jev-permission-gate/server/jev-worker.ts)，2026-11-10 模型阅读 · ⚠ `无许可证`</sub>

- **[inbox-jev](https://github.com/hellolitebox/litebox-inbox-jev)** — Gmail 分拣工具：每隔几分钟对每封新邮件向 Jev 询问类别（choice），并用 noul 判断是否需要回复以及各个已配置的标签，然后打标签、归档、退订或把诈骗邮件移入垃圾箱；没把握的留待复核，并从用户的更正中学习发件人规则。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hellolitebox · `Py` · `choice` · `noul` · 调用点 [`src/inbox_jev/classifier.py`](https://github.com/hellolitebox/litebox-inbox-jev/blob/HEAD/src/inbox_jev/classifier.py)，2026-11-21 模型阅读</sub>

- **[JADE (Adaptive Decision Governance)](https://github.com/vahidkaargar/jade-decision-governance)** — 一个位于 Claude Code 与 Jev 之间的运行时，防止编程智能体把模型的答案当作许可：它向 Jev 询问某个动作是否正确，记录每次调用，并由策略规则而非概率决定是否继续。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · vahidkaargar · `Py` · `choice` · `score` · `noul` · 调用点 [`jade/adapter.py`](https://github.com/vahidkaargar/jade-decision-governance/blob/HEAD/jade/adapter.py)，2027-01-01 模型阅读</sub>

- **[Jev Agent Control](https://github.com/krzysztof-cieslak/jev-agent-control)** — OpenCode 插件，在 Plan、Build 和你自己的主智能体之间分派每个请求：Jev 在一次请求中选出处理下一步未完成工作的智能体，并判断所请求的工作是仍可继续、在等用户，还是已经完成，从而在一步完成后自动交接，直到工作做完。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · krzysztof-cieslak · `TS` · `choice` · 调用点 [`src/jev.ts`](https://github.com/krzysztof-cieslak/jev-agent-control/blob/HEAD/src/jev.ts)，2026-11-19 模型阅读</sub>

- **[Jev Decision Gate (BPJ)](https://github.com/f-tiger/jev-decision-gate)** — 面向仓库维护者的技能、MCP 服务器和命令行工具：就每个 GitHub issue 向 Jev 提三个选择题（类型、受影响模块、信息是否充分），并在留出样本上校准，决定哪些建议可直接采纳、哪些交人工复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · f-tiger · `Py` · `choice` · 调用点 [`src/jev_decision_gate/triage.py`](https://github.com/f-tiger/jev-decision-gate/blob/HEAD/src/jev_decision_gate/triage.py)，2026-12-15 模型阅读</sub>

- **[Jev Flow](https://github.com/eshitakundu/jev-flow)** — 一个客服分诊收件箱演示：就虚构消息向 Jev 提两个选择题（所属团队和紧急程度），再由一个经过测试的纯函数把它分到人工复核、优先队列或普通队列；调整阈值即可重新分流，无需再次调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · eshitakundu · `TS` · `choice` · 调用点 [`web/src/lib/jev.server.ts`](https://github.com/eshitakundu/jev-flow/blob/HEAD/web/src/lib/jev.server.ts)，2026-12-16 模型阅读</sub>

- **[JEV Fuse](https://github.com/0xshikhar/jev-fuse)** — 位于编码智能体和决策模型之间的代理，把概率变成动作。Shell 命令先过禁止名单和允许名单；其余命令要回答四个 noul（是否毁掉数据或历史、泄露密钥、削弱安全），落在不确定区间的就去问用户。它的 MCP 工具还能做路由和上下文裁剪。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0xshikhar · `Py` · `noul` · `choice` · 调用点 [`src/jevfuse/provider/jev.py`](https://github.com/0xshikhar/jev-fuse/blob/HEAD/src/jevfuse/provider/jev.py)，2026-11-22 模型阅读</sub>

- **[Jev Moderation for Laravel](https://github.com/phoenix1331/laravel-jev-moderation)** — 一个在保存时审核 Eloquent 模型内容的 Laravel 扩展包：它就一组风险内容类别向 Jev 提一个选择题，按各类别的概率决定内容放行、等待人工审核还是拦截，并以只追加的方式记录每次检查和复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · phoenix1331 · `PHP` · `choice` · 调用点 [`src/Drivers/JevDriver.php`](https://github.com/phoenix1331/laravel-jev-moderation/blob/HEAD/src/Drivers/JevDriver.php)，2026-12-07 模型阅读</sub>

- **[Jev Onco Statistical Hierarchy (JOSH)](https://github.com/SampleBias/Jev_Onco_Statistical_Hierarchy)** — 一个用于原发灶不明癌症研究的 Rust 工作台：根据分子、表达和临床证据，向 Jev 询问可能的原发部位（在 22 个类别及无法判定的结果中选择），并用是非题判断证据是否充分、是否冲突，然后对结果进行把关、排序和绘图。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · SampleBias · `Rs` · `choice` · `noul` · 调用点 [`crates/josh-jev/src/lib.rs`](https://github.com/SampleBias/Jev_Onco_Statistical_Hierarchy/blob/HEAD/crates/josh-jev/src/lib.rs)，2026-11-29 模型阅读</sub>

- **[Jev skills for Claude Code, Codex, Cursor and Grok](https://github.com/aitofy-dev/jev-awesome-skills)** — 一个面向编程智能体的 Jev 技能 npm 包，基于同一个客户端：由 Jev 判断是继续、询问用户还是停下，并用同样的判断来选技能、拦截命令、核实说法、分拣记录或审查 diff。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · aitofy-dev · `TS` · `choice` · `noul` · `score` · 调用点 [`src/defaults.ts`](https://github.com/aitofy-dev/jev-awesome-skills/blob/HEAD/src/defaults.ts)，2026-12-12 模型阅读</sub>

- **[Jev vs. the right baselines](https://github.com/ickma2311/jev-baselines-eval)** — 两项预注册的独立研究：Jev 以 choice 在 CLINC150 和 Banking77 上分类客户意图，作为升级级联的关卡，与小型和前沿大模型以及有监督编码器对比；第二项研究检验在提示注入下，Jev 的置信度能否区分被劫持的决策和抵抗住的决策。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ickma2311 · `Py` · `choice` · `noul` · 调用点 [`code/common.py`](https://github.com/ickma2311/jev-baselines-eval/blob/HEAD/code/common.py)，2026-11-10 模型阅读</sub>

- **[jev-asks-until-sure](https://github.com/mintannn/jev-asks-until-sure)** — 二十个问题猜谜：一直问下去，直到 Jev 的校准置信度越过阈值。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mintannn · `TS` · 调用点 [`lib/jev.ts`](https://github.com/mintannn/jev-asks-until-sure/blob/HEAD/lib/jev.ts)，2026-09-22 阅读</sub>

- **[jev-calibration-audit](https://github.com/tapesymbolstate/jev-calibration-audit)** — 仅通过 API 对 Jev 做的独立校准审计。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · jujumilk3 · `Py` · 调用点 [`src/jev_audit/client.py`](https://github.com/tapesymbolstate/jev-calibration-audit/blob/HEAD/src/jev_audit/client.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-codebook](https://github.com/gbesse/jev-codebook)** — 把定性编码手册应用到开放式问卷回答、评论或访谈片段：每个编码变成一个向 Jev 提出的是非题，附上你的定义和示例；输出每个编码的概率、不确定条目的复核队列、频次表以及与人工编码者的一致性。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gbesse · `Py` · `noul` · `choice` · 调用点 [`src/jev_codebook/client.py`](https://github.com/gbesse/jev-codebook/blob/HEAD/src/jev_codebook/client.py)，2026-12-15 模型阅读</sub>

- **[jev-decision-gate](https://github.com/iDiagoValeta/jev-decision-gate)** — 一个面向 OpenCode 智能体的权限闸门：常规工具调用直接放行，命中本地黑名单的命令被拒绝，其余调用连同对话目标交给 Jev，由它在允许、拒绝或交给人工之间选择，并判断这一步是否安全、风险有多高。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · iDiagoValeta · `Py` · `choice` · `noul` · `score` · 调用点 [`src/jev_gate/schemas.py`](https://github.com/iDiagoValeta/jev-decision-gate/blob/HEAD/src/jev_gate/schemas.py)，2026-11-29 模型阅读</sub>

- **[jev-eval](https://github.com/4esv/jev-eval)** — 在你自己的标注分类数据上，把 Jev 与任意 OpenRouter 模型做基准对比：准确率与校准度。 <sub>(机翻)</sub>
  <sub>`基准测试` · 4esv · `Py` · 调用点 [`evaljev/runners.py`](https://github.com/4esv/jev-eval/blob/HEAD/evaljev/runners.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-guard](https://github.com/CMaintz/jev-guard)** — 在 LLM 智能体的工具调用执行前，交给 TypeSafe AI 的 Jev 审核——放行、阻止或挂起，不确定时安全失败。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cmaintz · `TS` · 调用点 [`src/providers/typesafe.ts`](https://github.com/CMaintz/jev-guard/blob/HEAD/src/providers/typesafe.ts)，2026-09-24 阅读 · ⚠ `已归档`</sub>

- **[jev-logtriage](https://github.com/jyatesdotdev/jev-logtriage)** — 由 Jev 判断一批日志是否值得处理：类型化问题、置信闸门，不执行任何动作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jyatesdotdev · `Py` · 调用点 [`logtriage/cli.py`](https://github.com/jyatesdotdev/jev-logtriage/blob/HEAD/logtriage/cli.py)，2026-09-22 阅读</sub>

- **[jev-mcp-server](https://github.com/wangkuangkuang/jev-mcp-server)** — Jev 的 MCP server：提供官方三种问题类型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · wangkuangkuang · `Py` · 调用点 [`src/jev_mcp_server/config.py`](https://github.com/wangkuangkuang/jev-mcp-server/blob/HEAD/src/jev_mcp_server/config.py)，2026-09-22 阅读</sub>

- **[jev-oncall](https://github.com/mingleiw/jev-oncall)** — 值班工具：Jev 分诊每条生产告警（用 noul 判断是否需要处理，给出严重度 score，用 choice 选团队和重复项）；在根因分析基准里，由 Jev 选择下一项诊断检查和证据支持的假设，由代码控制预算。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mingleiw · `Py` · `noul` · `score` · `choice` · 调用点 [`triage.py`](https://github.com/mingleiw/jev-oncall/blob/HEAD/triage.py)，2026-11-10 模型阅读</sub>

- **[jev-ood-calibration](https://github.com/scienthoon/jev-ood-calibration)** — 在一个它不可能见过的任务上做独立校准测试：900 条规则生成的支持工单。 <sub>(机翻)</sub>
  <sub>`基准测试` · scienthoon · `Py` · 调用点 [`scripts/jev_eval.mjs`](https://github.com/scienthoon/jev-ood-calibration/blob/HEAD/scripts/jev_eval.mjs)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-resume-disqualifier](https://github.com/AiPersonacademy/jev-resume-disqualifier)** — 亚 25 毫秒的简历自动淘汰引擎。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aipersonacademy · `Py` · 调用点 [`engine/decision_gateway.py`](https://github.com/AiPersonacademy/jev-resume-disqualifier/blob/HEAD/engine/decision_gateway.py)，2026-09-22 阅读</sub>

- **[jev-review](https://github.com/thiago-ss/jev-review)** — 由 Jev 自主完成的拉取请求审查：带类型的决策、校准后的批准关卡，以及升级给可信负责人的机制。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · thiago-ss · `Py` · 调用点 [`jev_review/provider.py`](https://github.com/thiago-ss/jev-review/blob/HEAD/jev_review/provider.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-starter](https://github.com/hamakyo/jev-starter)** — 基于 Jev 的类型化、策略驱动决策工作流：置信路由、回退与评测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hamakyo · `TS` · 调用点 [`src/providers/jev-provider.ts`](https://github.com/hamakyo/jev-starter/blob/HEAD/src/providers/jev-provider.ts)，2026-09-22 阅读</sub>

- **[jev-the-janitor](https://github.com/kylehovance-ai/jev-the-janitor)** — 由 Jev 驱动的 Markdown 知识库清洁工：Jev 对每篇笔记投票，你的代码负责归档。 <sub>(机翻)</sub>
  <sub>`开源项目` · kylehovance-ai · `Py` · 调用点 [`janitor/client.py`](https://github.com/kylehovance-ai/jev-the-janitor/blob/HEAD/janitor/client.py)，2026-09-22 阅读</sub>

- **[jev-tools](https://github.com/CMaintz/jev-tools)** — 三个共用同一客户端的 Jev 工具组成的单体仓库：一个在智能体调用工具前审查（允许、拦截或挂起）的守卫，一个给 issue 打标签、定优先级、分派和去重的 GitHub Action，以及一个给 JSONL 或 CSV 行追加类型化列的 CLI。Jev 不确定的回答交给人或大模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · CMaintz · `TS` · 调用点 [`packages/triage/src/triage.ts`](https://github.com/CMaintz/jev-tools/blob/HEAD/packages/triage/src/triage.ts)，2026-12-31 模型阅读</sub>

- **[jev-ui](https://github.com/etweisberg/jev-ui)** — React 组件：由决策模型决定渲染哪个组件、列表如何排序、是否展示。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · etweisberg · `TS` · 调用点 [`packages/jev-ui/src/transport/live.ts`](https://github.com/etweisberg/jev-ui/blob/HEAD/packages/jev-ui/src/transport/live.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jevbench](https://github.com/GautamTalksDev/jevbench)** — 对 TypeSafe Jev 在人类意见分歧下的校准进行预注册、经偏差校正的测试（ChaosNLI，每条 100 个人工标注） <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · Gautam Khosla · `Py` · `choice` · `noul` · 调用点 [`jevbench/clients/jev.py`](https://github.com/GautamTalksDev/jevbench/blob/HEAD/jevbench/clients/jev.py) · 作者结论：好坏参半（作者自述，未经本仓库复现） · ⚠ `疑似 AI 生成` `作者自荐`</sub>

- **[jevbus](https://github.com/zkjoie/jevbus)** — 一个流式事件总线：路由、订阅与消费都由概率决策决定。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zkjoie · `Rs` · 调用点 [`src/jev/http.rs`](https://github.com/zkjoie/jevbus/blob/HEAD/src/jev/http.rs)，2026-09-22 阅读</sub>

- **[Jevest](https://github.com/t7ncke/Jevest)** — 用于审查 pull request 的 GitHub Action：claude -p 智能体找问题，验证器尝试反驳；Jev 负责分拣 pull request，决定每条发现是直接发布还是改成向作者提问，并挑选标签。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · t7ncke · `TS` · `choice` · `noul` · `score` · 调用点 [`src/adapters/typesafe-decision-adapter.ts`](https://github.com/t7ncke/Jevest/blob/HEAD/src/adapters/typesafe-decision-adapter.ts)，2026-11-14 模型阅读 · ⚠ `需第三方密钥` `厂商自报数据`</sub>

- **[jevkit](https://github.com/bragamat/jevkit)** — 把 Jev 放进编码智能体工具箱的命令行工具：find 按问题给文件各行排序，check 检验源码是否支持某个说法，triage 对大量条目提相同问题，decide、yesno 和 score 则根据风险返回裁决（执行、确认或换个问法）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bragamat · `Go` · `choice` · `noul` · `score` · 调用点 [`internal/typesafe/client.go`](https://github.com/bragamat/jevkit/blob/HEAD/internal/typesafe/client.go)，2026-11-18 模型阅读 · ⚠ `实测后未采用`</sub>

- **[jevpilot](https://github.com/bloudhood/jevpilot)** — 一个 MCP 服务器，给智能体提供能自己完成目标的浏览器：它一步步驱动真实的 Chrome，由 Jev 选择每个动作；拿不准或缺少某个值时就停下来提问，购买、支付和删除按钮要等批准。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bloudhood · `TS` · `choice` · `noul` · `score` · 调用点 [`src/decision/adapters.ts`](https://github.com/bloudhood/jevpilot/blob/HEAD/src/decision/adapters.ts)，2026-11-23 模型阅读</sub>

- **[JevRouter (agent action router)](https://github.com/HangChi/JevRouter)** — 一个拆分角色的智能体循环：LLM 理解目标并填写工具参数，Jev 从已注册候选中选出下一步动作、为风险打分，并判断是否需要确认或更深推理，由本地策略引擎决定什么可以执行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · HangChi · `Py` · `choice` · `score` · `noul` · 调用点 [`jev_router/clients/jev.py`](https://github.com/HangChi/JevRouter/blob/HEAD/jev_router/clients/jev.py)，2026-12-30 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[JevSQL](https://github.com/EugeneBoondock/jevsql)** — 为 SQLite 和已授权的数据行集合加入 Jev 判断：SQL 函数会问 Jev 两条记录是否为同一实体、应选取哪段原文、某段文字对问题的回答程度如何、证据是否仍支持某个论断，不确定的结果进入复核队列。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · EugeneBoondock · `JS` · `noul` · `choice` · `score` · 调用点 [`src/client.mjs`](https://github.com/EugeneBoondock/jevsql/blob/HEAD/src/client.mjs)，2026-12-06 模型阅读</sub>

- **[legends-jev](https://github.com/avalonreset/legends-jev)** — 为操作者挑选下一步应用、浏览器、文档或本地 SEO 审查操作的决策顾问：Jev 从候选操作中选一个（或选 unknown），用一个 noul 标出证据不足，用一个 score 评估支持程度。提供截图或照片时，还会核对文字、定位目标并核验店面招牌。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · avalonreset · `Py` · `choice` · `noul` · `score` · 调用点 [`legends_jev/core.py`](https://github.com/avalonreset/legends-jev/blob/HEAD/legends_jev/core.py)，2026-11-19 模型阅读</sub>

- **[luce](https://github.com/scienthoon/luce)** — Luce：一份校准决策模型的配方 —— 输入一句任务描述，产出一个小模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · scienthoon · `Py` · 调用点 [`scripts/jev_eval.mjs`](https://github.com/scienthoon/luce/blob/HEAD/scripts/jev_eval.mjs)，2026-09-22 阅读</sub>

- **[Mailhub](https://github.com/IshanVats-6/mailhub)** — 一个会生成公司专属标签的 Gmail 分拣工具：Jev 根据公司描述为每封邮件选出最合适的现有标签，并判断它是否在等用户处理，Claude 只处理需要真正判断的邮件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · IshanVats-6 · `Py` · `choice` · `noul` · 调用点 [`mailhub/classifier.py`](https://github.com/IshanVats-6/mailhub/blob/HEAD/mailhub/classifier.py)，2027-01-02 模型阅读</sub>

- **[Mastering TypeSafe Jev (companion code)](https://github.com/udooz/mastering-jev-and-kev-book)** — 一本书的配套代码，讲如何把软件中的小判断交给 Jev：每章都附可运行的 Python 代码和小项目，在同一个向 Jev 提类型化问题的共享决策客户端上，搭建两个综合项目，其中包括一个分诊系统。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · udooz · `Py` · `noul` · `choice` · `score` · 调用点 [`capstone-project/src/triage/jev_client.py`](https://github.com/udooz/mastering-jev-and-kev-book/blob/HEAD/capstone-project/src/triage/jev_client.py)，2026-12-16 模型阅读</sub>

- **[Mechanical Jev](https://github.com/Lasimeri/Mechanical-Jev)** — 面向 System One 问题的 Rust 客户端、命令行和终端界面。除单次查询外，gate 按每个回答决定执行、送审或上报，label 和 rank 对大量输入批量提问，还有一个 Claude Code 钩子会在它判断为危险的 shell 命令执行前先问你。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Lasimeri · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/client.rs`](https://github.com/Lasimeri/Mechanical-Jev/blob/HEAD/src/client.rs)，2026-11-17 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Medplum Provider + Jev](https://github.com/vintasoftware/medplum-provider-jev)** — Medplum Provider App 里的引导式演示：一次随访结束时，Medplum Bot 问 Jev 病历里每种药物的剂量是否与外院出院小结一致（choice）、哪一句写了剂量（choice），以及病历是否提到住院（noul）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · vintasoftware · `TS` · `choice` · `noul` · 调用点 [`provider/bots/consistency.ts`](https://github.com/vintasoftware/medplum-provider-jev/blob/HEAD/provider/bots/consistency.ts)，2026-11-15 模型阅读 · ⚠ `无许可证` `厂商自报数据`</sub>

- **[n8n-nodes-typesafe-ai](https://github.com/DomMonte/n8n-nodes-typesafe-ai)** — 面向 System One API 的 n8n 社区节点：类型化的是非、选择与打分问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dommonte · `TS` · 调用点 [`nodes/TypeSafeAi/constants.ts`](https://github.com/DomMonte/n8n-nodes-typesafe-ai/blob/HEAD/nodes/TypeSafeAi/constants.ts)，2026-09-22 阅读</sub>

- **[onesie](https://github.com/frodi-karlsson/onesie)** — 用 Jev 给脚本和 CI 把关的命令行工具：--pick 提 choice，--rate 提 score，普通问题提 noul，再由阈值把每个回答变成退出码（0 通过，1 拦下，7 不确定、交给人处理）。附带 shell 安全闸门、GitHub Action 和 Claude Code 插件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · frodi-karlsson · `Go` · `choice` · `score` · `noul` · 调用点 [`internal/plan/wire.go`](https://github.com/frodi-karlsson/onesie/blob/HEAD/internal/plan/wire.go)，2026-11-17 模型阅读</sub>

- **[opencode-auto-question](https://github.com/jflowers/opencode-auto-question)** — 一个 opencode 插件，为自主智能体回答 question 工具：Jev 在借助工具收集上下文后代替人类选出答案，当置信度低或适用人工关卡时，问题交回给人类。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jflowers · `TS` · `choice` · 调用点 [`src/engines/jev.ts`](https://github.com/jflowers/opencode-auto-question/blob/HEAD/src/engines/jev.ts)，2027-01-02 模型阅读</sub>

- **[opencode-jev-guard](https://github.com/CogFlux/opencode-jev-guard)** — OpenCode 2 插件：把每条 shell 命令发给 TypeSafe 的 Jev，看起来有风险时先询问你。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · cogflux · `TS` · 调用点 [`src/jev.ts`](https://github.com/CogFlux/opencode-jev-guard/blob/HEAD/src/jev.ts)，2026-11-05 模型阅读</sub>

- **[opencode-jev-orchestrator](https://github.com/aaronshaf/opencode-jev-orchestrator)** — 让 OpenCode 粘在便宜模型上以保持缓存热度，由 Jev 把困难的轮次升级给更强的模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aaronshaf · `TS` · 调用点 [`src/jev.ts`](https://github.com/aaronshaf/opencode-jev-orchestrator/blob/HEAD/src/jev.ts)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[openevals](https://github.com/memovai/openevals)** — 面向智能体的在线评估：用 Jev 问题给生产流量中的每条轨迹、每次工具调用或 LLM 步骤打分，例如这一步是否取得进展、是否偏离任务，并把分数写回 Langfuse。不确定的答案可交给 Claude 复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · memovai · `TS` · `noul` · `score` · `choice` · 调用点 [`src/eval/jev.ts`](https://github.com/memovai/openevals/blob/HEAD/src/eval/jev.ts)，2026-12-19 模型阅读</sub>

- **[OpenJev for Claude Code](https://github.com/darwintechlab/claude-jev)** — Claude Code 插件，其 MCP 服务器把 Jev 作为工具（jev_choice、jev_noul、jev_score、jev_ask）交给智能体，用于它的小决定，例如某条命令是否安全、工单该给哪个团队。每个回答都要过一道门槛：有把握就执行，没把握就上报；风险命令的门槛更严。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · darwintechlab · `TS` · `choice` · `noul` · `score` · 调用点 [`mcp-server/src/client.ts`](https://github.com/darwintechlab/claude-jev/blob/HEAD/mcp-server/src/client.ts)，2026-11-24 模型阅读</sub>

- **[padflow-jev-evals](https://github.com/zsavage8/padflow-jev-evals)** — 来自某土地开发 SaaS 的类型化决策基准：schema、匿名标注数据与运行器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · zsavage8 · `Py` · 调用点 [`scripts/run_baseline.py`](https://github.com/zsavage8/padflow-jev-evals/blob/HEAD/scripts/run_baseline.py)，2026-09-22 阅读</sub>

- **[pi-typesafe-approve](https://github.com/Davidasx/pi-typesafe-approve)** — Pi 编程智能体的扩展：先解开管道和编码过的内容，再问 Jev 这类 System One 模型一条 Bash 命令最主要属于哪个策略类别（choice）；常规命令直接运行，被标记的命令停下来询问用户。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Davidasx · `TS` · `choice` · 调用点 [`src/systemone.ts`](https://github.com/Davidasx/pi-typesafe-approve/blob/HEAD/src/systemone.ts)，2026-11-15 模型阅读</sub>

- **[pi-typesafe-jev](https://github.com/legacybridge-tech/pi-typesafe-jev)** — 一个 pi 扩展，把 Jev 判断暴露成五个 pi 工具，让模型能做狭义的语义判断。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · legacybridge-tech · `TS` · 调用点 [`src/client.ts`](https://github.com/legacybridge-tech/pi-typesafe-jev/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[pm-decisions](https://github.com/geektuhin123/pm-decisions)** — 一个 Claude Code 插件兼 MCP 服务器，把九种产品管理决策作为工具交给 Claude：每种决策（如分拣反馈、查找重复的待办项、检查用户故事是否就绪）都拆成给 Jev 的选择题、评分题和是非题，低置信度的答案交还给产品经理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · geektuhin123 · `Py` · `choice` · `score` · `noul` · 调用点 [`src/pm_jev/engine.py`](https://github.com/geektuhin123/pm-decisions/blob/HEAD/src/pm_jev/engine.py)，2026-12-02 模型阅读</sub>

- **[pydantic-jev-examples](https://github.com/adtyavrdhn/pydantic-jev-examples)** — 用 Jev 增强 Pydantic AI 能力的小型可运行演示，每个一个文件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · adtyavrdhn · `Py` · 调用点 [`flappy_bird/jev_player.py`](https://github.com/adtyavrdhn/pydantic-jev-examples/blob/HEAD/flappy_bird/jev_player.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Pálpito para 30X](https://github.com/blockstars-labs/30x-JEV)** — 一个西班牙语原型，为 30X 逐个报名者决定发什么、发给谁、何时发：一次 Jev 调用问出此人的角色、痛点和目标（choice）、意向（score）以及资料是否真实（noul）；由代码规则选定项目和动作或转交人工，每条拟好的消息还要过 Jev 的 noul 检查。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · blockstars-labs · `Py` · `choice` · `score` · `noul` · 调用点 [`app/jev.py`](https://github.com/blockstars-labs/30x-JEV/blob/HEAD/app/jev.py)，2026-11-23 模型阅读 · ⚠ `无许可证`</sub>

- **[qualm](https://github.com/qddegtya/qualm)** — 来自 System One 模型的类型化决策 —— 不确定性是你必须自己处理的东西。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · qddegtya · `TS` · 调用点 [`src/client.ts`](https://github.com/qddegtya/qualm/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[qwen-rlcd](https://github.com/shamazharikh/qwen-rlcd)** — 基于 Qwen3.5-0.8B 的 Jev 风格校准决策模型（Choice／Score／Noul）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · shamazharikh · `Py` · 引用文件 [`scripts/bench_fork.py`](https://github.com/shamazharikh/qwen-rlcd/blob/HEAD/scripts/bench_fork.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[reflex](https://github.com/starttoaster/reflex)** — Alertmanager 的 webhook 接收器，把每组告警发到紧急或普通的 Discord 频道。Jev 在“立即呼叫”和“仅供参考”之间选择（choice），并给出只记录不使用的 0-4 紧急度分数；Jev 慢、没把握或不可用时改用标签规则，告警组只升级不降级。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · starttoaster · `Go` · `choice` · `score` · 调用点 [`internal/jev/client.go`](https://github.com/starttoaster/reflex/blob/HEAD/internal/jev/client.go)，2026-11-18 模型阅读</sub>

- **[reflex](https://github.com/ursuciprian/reflex)** — 面向 Claude Code、Codex CLI、opencode 和 pi 的执行前钩子。工具运行前，它可以问 Jev：这次调用是否会改动、外泄或偏离任务（noul），影响范围多大（score），属于哪个环境（choice）；它还防范提示注入，并挑选 LiteLLM 模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ursuciprian · `JS` · `noul` · `score` · `choice` · 调用点 [`providers.mjs`](https://github.com/ursuciprian/reflex/blob/HEAD/providers.mjs)，2026-11-14 模型阅读</sub>

- **[Relay Support Agent](https://github.com/its-bismay/relay-support)** — 一个多语言客服智能体：Jev 结合之前的对话轮次对每个请求分类，并判断起草的回复是否需要人工审核，检索负责找到相似的历史对话，LLM 负责起草回复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · its-bismay · `Py` · `choice` · `noul` · 调用点 [`server/app/services/jev.py`](https://github.com/its-bismay/relay-support/blob/HEAD/server/app/services/jev.py)，2027-01-02 模型阅读 · ⚠ `无许可证`</sub>

- **[ResolveIQ-by-Jev](https://github.com/Tanish-o9/ResolveIQ-by-Jev)** — 一个客服工单分诊平台：对每张工单，它问 Jev 应由哪个团队负责、紧急程度如何、是否涉及退款，以及在自动处理前是否需要人工复核，同时配有敏感信息脱敏和 CRM 信息补充。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Tanish-o9 · `Py` · `choice` · `score` · `noul` · 调用点 [`services/jev_service.py`](https://github.com/Tanish-o9/ResolveIQ-by-Jev/blob/HEAD/services/jev_service.py)，2026-12-07 模型阅读</sub>

- **[RouteWithJev for Apache NiFi](https://github.com/gbesse/nifi-jev)** — 一个 Apache NiFi 处理器：针对每个文本 FlowFile，向 Jev 提出你设定的是非题（例如这条消息是否描述了需要人工处理的故障），据此分流。明确的答案进入 yes 或 no，概率接近 0.5 或输入过大的进入 review，API 出错的进入 failure。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · gbesse · `Java` · `noul` · 调用点 [`processor/src/main/java/io/github/gbesse/nifi/jev/RouteWithJev.java`](https://github.com/gbesse/nifi-jev/blob/HEAD/processor/src/main/java/io/github/gbesse/nifi/jev/RouteWithJev.java)，2026-12-15 模型阅读</sub>

- **[secondlayer](https://github.com/ryanwaits/secondlayer)** — 把解码后的链上数据放进你自己的数据库，可自托管。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ryanwaits · `TS` · 调用点 [`scripts/ops/jev-fault-triage.ts`](https://github.com/ryanwaits/secondlayer/blob/HEAD/scripts/ops/jev-fault-triage.ts)，2026-09-22 阅读</sub>

- **[Snapif](https://github.com/snapif/snapif)** — Rust 库和命令行工具，把智能体的一次工具调用评为自动执行、复核或升级：它向 System One 后端（默认是 Jev）询问危害类别（choice）和一组关于该调用的 noul，套用内置策略，也可作为工具调用前的钩子运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · snapif · `Rs` · `choice` · `noul` · `score` · 调用点 [`src/backends/http.rs`](https://github.com/snapif/snapif/blob/HEAD/src/backends/http.rs)，2026-11-20 模型阅读</sub>

- **[spending-effort-with-jev](https://github.com/Yaxin9Luo/spending-effort-with-jev)** — Claude Code mod：读取你发出的每条消息，用 choice 问 Jev 这个任务值得哪个 /effort 档位，再用 noul 判断一项长时间托管的任务是否还有含糊之处；会话当前档位看起来不对时，提供一键切换，并提醒需求不清。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Yaxin9Luo · `TS` · `choice` · `noul` · 调用点 [`plugins/spending-effort-with-jev/hooks/judge.ts`](https://github.com/Yaxin9Luo/spending-effort-with-jev/blob/HEAD/plugins/spending-effort-with-jev/hooks/judge.ts)，2026-11-10 模型阅读</sub>

- **[subagent-jev](https://github.com/g0-0000/pi-subagent-jev)** — 面向 CodeBuddy Code、Claude Code 和 pi 的子智能体派发合规闸门：子智能体启动前，它就任务向 Jev 提出配置好的问题，再决定拦截或警告；可选的工具闸门会给 Bash 或编辑调用的风险打分，并询问是否应由人来批准。出错时一律放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · g0-0000 · `TS` · `noul` · `score` · `choice` · 调用点 [`jev/client.ts`](https://github.com/g0-0000/pi-subagent-jev/blob/HEAD/jev/client.ts)，2026-11-21 模型阅读</sub>

- **[system-one-gemma](https://github.com/akash-kamat/system-one-gemma)** — 开源的 Jev 式 System One 决策模型：Gemma 3 270M 加一个打分头。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · akash-kamat · `Py` · 引用文件 [`system_one.py`](https://github.com/akash-kamat/system-one-gemma/blob/HEAD/system_one.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[system-one-reviewer](https://github.com/equationalapplications/system-one-reviewer)** — 一个本地拉取请求审查工具：普通代码把 diff 切成代码块并聚类，由 Jev 用是非题、选择题和评分题逐个判断（是否有真问题、属于哪类、有多严重），再由代码把答案变成审查意见、合并风险，以及是否需要人来看。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · equationalapplications · `Py` · `noul` · `choice` · `score` · 调用点 [`system_one_reviewer.py`](https://github.com/equationalapplications/system-one-reviewer/blob/HEAD/system_one_reviewer.py)，2026-11-30 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Tab Sorter](https://github.com/AstonyCat/jev-tab-grouper)** — Chrome 扩展：把窗口里的每个标签页归入命名、带颜色的分组。它的规则引擎在一次请求里对每个标签页问 Jev 一个 choice，选项是你定义的分组；置信度低于 0.6 的标签页放进待复核分组。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · AstonyCat · `JS` · `choice` · 调用点 [`grouper.js`](https://github.com/AstonyCat/jev-tab-grouper/blob/HEAD/grouper.js)，2026-11-16 模型阅读</sub>

- **[Taifoon Jev](https://github.com/taifoon-io/jev)** — 核查 AI 智能体是否完成了它收费承接的工作：代码核对交付的事实，Jev 回答关于交付的四个封闭式问题，代码再把答案转为完成、拒绝或需要复核，并附上任何人都能重算的凭据以及将其记录上链的调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · taifoon-io · `TS` · `choice` · 调用点 [`src/ask.ts`](https://github.com/taifoon-io/jev/blob/HEAD/src/ask.ts)，2026-12-29 模型阅读</sub>

- **[tenbin](https://github.com/simota/tenbin)** — MCP server 兼 agent 技能：把一个判断分解成多个类型化问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · simota · `TS` · 调用点 [`skills/tenbin/scripts/evaluate.py`](https://github.com/simota/tenbin/blob/HEAD/skills/tenbin/scripts/evaluate.py)，2026-09-22 阅读</sub>

- **[tink-route](https://github.com/jon-devlapaz/tink-route)** — 动态的、感知置信度的 Agent 技能路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jon-devlapaz · `Py` · 调用点 [`src/tink_route/core/constants.py`](https://github.com/jon-devlapaz/tink-route/blob/HEAD/src/tink_route/core/constants.py)，2026-09-24 阅读</sub>

- **[tinystruct-typesafe](https://github.com/tinystruct/tinystruct-typesafe-sdk)** — 让自然语言调用现有的 tinystruct @Action 方法，由 Jev 充当分发器：用一个 choice 选出动作，每个参数要么来自对枚举常量的 choice，要么是布尔值或集合成员的 noul，要么是对输入片段的 choice。置信度低时拒绝执行或请求确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · tinystruct · `Java` · `choice` · `noul` · 调用点 [`tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java`](https://github.com/tinystruct/tinystruct-typesafe-sdk/blob/HEAD/tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java)，2026-11-23 模型阅读</sub>

- **[typed-decisions](https://github.com/mithril-lang/typed-decisions)** — Jev 形状的类型化决策模型：状态加问题进，校准概率出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kotoba-lang · `Py` · 调用点 [`src/typed_decisions/jev_holes.py`](https://github.com/mithril-lang/typed-decisions/blob/HEAD/src/typed_decisions/jev_holes.py)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[typesafe-local](https://github.com/aabolfazl/typesafe-local)** — 受 TypeSafe 启发：向本地 LLM 提类型化问题，拿到校准概率。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aabolfazl · `Py` · 调用点 [`ots/server.py`](https://github.com/aabolfazl/typesafe-local/blob/HEAD/ots/server.py)，2026-09-22 阅读</sub>

- **[Vonage Video API x TypeSafe Jev demo](https://github.com/Vonage-Community/demo-video-javascript-jev-starter)** — 一个客服聊天演示：Jev 读取每条客户消息，判断情绪、客户的沮丧程度以及是否要求人工，应用据此在需要时把对话升级为与员工的 Vonage 实时视频通话。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · Vonage-Community · `JS` · `choice` · `score` · `noul` · 调用点 [`server.js`](https://github.com/Vonage-Community/demo-video-javascript-jev-starter/blob/HEAD/server.js)，2026-12-20 模型阅读</sub>

- **[watfile](https://github.com/jexp/watfile)** — 用 Jev 或本地校准决策模型给文本与 PDF 分类归档。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jexp · `Py` · 调用点 [`src/watfile/classifier/jev.py`](https://github.com/jexp/watfile/blob/HEAD/src/watfile/classifier/jev.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[XavierJev](https://github.com/liu-x27/XavierJev)** — Jev 形状的本地决策层：是非、选择和量表问题都从本地模型单个 token 的 logprob 读出答案；附带一个在留出命令集上测量过的 Claude Code 权限闸门。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · Xinyu Liu · `TS` · `noul` · `choice` · `score` · 引用文件 [`src/gate.ts`](https://github.com/liu-x27/XavierJev/blob/HEAD/src/gate.ts)，2026-09-25 阅读 · ⚠ `并非 Jev 本身` `疑似 AI 生成`</sub>

- **[Probing Jev's behaviour with repeated API calls](https://github.com/ahastudio/til)** — 独立的韩语实测笔记，报告仅仅把选项顺序倒过来，就能让概率移动到足以翻转 0.9 阈值的程度。
  <sub>`基准测试` · ★100+ · ⚠ `无许可证` `宣称未核实`</sub>

- **[An early-access test of TypeSafe's Jev: calibrated judgments for half a cent](https://lindfors.no/blog/a-first-look-at-typesafes-jev/)** — 找到的最好的独立实测：固定单一模型版本、24 份挪威语文档，开篇就展示了一个模型答错、但同时正确报出低置信度的案例。
  <sub>`基准测试` · Lindfors</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
