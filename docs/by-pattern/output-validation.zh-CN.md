# 输出校验

<sub>[awesome-jev](../../README.zh-CN.md) · [English](output-validation.md)</sub>

_在输出到达用户前，按评分标准检查模型产出。_

这个决策的全部已收录例子 —— 共 262 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#输出校验)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=output-validation&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#output-validation)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#output-validation)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 2 · 调用点 256 · 接口形态 2 · 仅示例 0 · 独立报告 16 · 负面结果 1 · 未引用文件 4。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [Cookbook: Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check) <sub>`官方文档` · `Py` · `choice`</sub>
- [Cookbook: Guardrails for LLMs](https://docs.typesafe.ai/cookbooks/llm_guardrails) <sub>`官方文档` · `Py` · `noul` · `score`</sub>

## 本仓库的示例

本仓库没有这个模式的示例；已有的示例见 [`examples/`](../../examples/)。 <sub>(机翻)</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](../benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

- **[Cookbook: Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check)** ⭐ — 用一个 Choice 对着原文核查引用是否错误或凭空编造，并用它的置信度把边缘情况标出来送审。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[Cookbook: Guardrails for LLMs](https://docs.typesafe.ai/cookbooks/llm_guardrails)** ⭐ — 用一次请求筛查 LLM 应用的每一条进出消息，既点明风险类型、又给「照做会造成多大危害」打分。
  <sub>`官方文档` · `Py` · `noul` · `score`</sub>

- **[AgentRun](https://github.com/parcha-ai/agentrun)** — 开源平台，在 Claude Code、Codex、OpenCode 或 pi 代理之上加入学习、持久运行和控制面；它的类型化工作流加入 Jev 判断步骤（choice、noul、score、box），由答案和置信度决定一个案例继续执行、交回代理还是送人审核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · parcha-ai · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/jev/src/index.ts`](https://github.com/parcha-ai/agentrun/blob/HEAD/packages/jev/src/index.ts)，2026-11-26 模型阅读</sub>

- **[celesto](https://github.com/CelestoAI/celesto)** — 给 AI 智能体的安全持久化计算环境。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · celestoai · `Py` · 调用点 [`examples/pr-review-jev/models.py`](https://github.com/CelestoAI/celesto/blob/HEAD/examples/pr-review-jev/models.py)，2026-09-22 阅读</sub>

- **[latitude-llm](https://github.com/latitude-dev/latitude-llm)** — 面向 AI 智能体的开源可观测性平台，在调用轨迹里标出智能体出错的地方。一个默认关闭的预分类器问 Jev 每个标记维度一个 noul，一次调用最多 11 个；概率达到阈值时，抽样本会跳过的会话会交给该标记的 LLM 分类。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · latitude-dev · `TS` · 调用点 [`packages/platform/ai-jev/src/jev-shadow-decision-provider.ts`](https://github.com/latitude-dev/latitude-llm/blob/HEAD/packages/platform/ai-jev/src/jev-shadow-decision-provider.ts)，2026-09-22 阅读</sub>

- **[reticle](https://github.com/reticlehq/reticle)** — 通过实际操作正在运行的应用来核实 AI 智能体说的“完成”，给出通过、失败或无法判断。其基准测试框架就采集到的证据用一次调用问 Jev：五个 noul（预期结果是否发生、采集是否干净、应用是否报错等）、一个通过／失败／未知的 choice，以及一个严重程度 score。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · reticlehq · `TS` · 调用点 [`bench/harness/jev.mjs`](https://github.com/reticlehq/reticle/blob/HEAD/bench/harness/jev.mjs)，2026-09-24 阅读</sub>

- **[abide](https://github.com/coldteadotai/abide)** — 接入 Claude Code、Codex、OpenCode 和 Pi，在每次编辑或每一轮，就 AGENTS.md 或 CLAUDE.md 中的每条规则问 Jev 一个是非题，只给它看规则和 diff；违反的规则会退回给智能体修改。在 93 个回放的会话中，Jev 标出了 39 次编辑，其中 10 次经审阅者确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · coldteadotai · `TS` · 调用点 [`packages/cli/src/lib/jev.ts`](https://github.com/coldteadotai/abide/blob/HEAD/packages/cli/src/lib/jev.ts)，2026-09-24 阅读</sub>

- **[arc-cua](https://github.com/shhivv/arc-cua)** — 面向计算机操作智能体的 macOS 动作循环：规划方交出一个有边界的桌面子任务，Jev 以 `choice` 问题从窗口实际提供的元素中选出下一步界面操作及其目标，并对每条成功标准再问一个 `choice`；字面文本只来自规划方。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · shhivv · `Py` · `choice` · 调用点 [`src/arc_cua/policies/typesafe.py`](https://github.com/shhivv/arc-cua/blob/HEAD/src/arc_cua/policies/typesafe.py)，2026-10-29 模型阅读</sub>

- **[atomic](https://github.com/bastani-inc/atomic)** — 编程智能体运行时：工作流是带版本的 TypeScript 阶段，包含可执行检查、评审关卡和人工审批。其 AI 包从 models.dev 收录 Jev，作为 5 家提供方上的 System One 决策模型，与聊天模型分开列出；README 没有说明工作流在哪里调用它。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · bastani-inc · `TS` · 调用点 [`packages/ai/src/decision-models.generated.ts`](https://github.com/bastani-inc/atomic/blob/HEAD/packages/ai/src/decision-models.generated.ts)，2026-09-24 阅读</sub>

- **[Canny](https://github.com/qkal/Canny)** — 防 Coding Agent 嘴硬说自己做完了。看工具输出、代码 diff 和测试结果，再判断完成声明靠不靠谱。
  <sub>`开源项目` · ★100+ · `TS` · `noul` · `score` · 调用点 [`src/jev.ts`](https://github.com/qkal/Canny/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[Claude x Jev](https://github.com/charlesdove977/claude-x-jev)** — Claude Code 技能及配套命令：由 Jev（经 OpenRouter）负责分拣，Claude 负责写作。可以批量分类、核查或打分，只把不确定的条目交给 Claude，核对 Claude 的草稿，并用 PreToolUse 钩子把关工具调用，询问该调用能否撤销、是否服务于当前任务。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · charlesdove977 · `Py` · `choice` · `noul` · `score` · 调用点 [`skill/scripts/jev.py`](https://github.com/charlesdove977/claude-x-jev/blob/HEAD/skill/scripts/jev.py)，2026-10-30 模型阅读 · ⚠ `营销内容`</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)** — DeepSeek Harness 插件，提供 12 项需手动开启的功能，用 Jev 作为判断模型：技能选择和 glob 结果排序（每个候选一个 `noul`）、完成度与目标检查、偏离提醒、插话路由、工具输出和测试日志过滤，以及对单个工作区操作的审批。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · luobosibing2 · `TS` · `noul` · 调用点 [`packages/jev/src/selection.ts`](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts)，2026-10-28 模型阅读</sub>

- **[fastbrowse](https://github.com/agent-labs-dev/fastbrowse)** — 浏览器智能体：每个页面被索引成候选控件，由 Jev 选出下一步，因此不会点击页面上没有的东西；规划和阅读由 Gemini Flash 负责，答案引用页面原文。维护者记录的 46 个任务中成功率为 99.2%，托管版 Browser Use 为 97.8%，而成本不到其十分之一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · agent-labs-dev · `Rs` · `Py` · 调用点 [`crates/fastbrowse-clients/src/system_one.rs`](https://github.com/agent-labs-dev/fastbrowse/blob/HEAD/crates/fastbrowse-clients/src/system_one.rs)，2026-11-05 模型阅读</sub>

- **[formanator](https://github.com/timrogers/formanator)** — 从命令行或 MCP 客户端提交 Forma 福利报销。使用 --category-provider jev 时，Jev 用一个 choice 从 Forma 允许的“福利加类别”组合（另加 no_match）中挑一个，只看商家和描述；置信度低于 0.5 或无匹配时，回退到配置好的 LLM。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · timrogers · `Rs` · 调用点 [`src/typesafe.rs`](https://github.com/timrogers/formanator/blob/HEAD/src/typesafe.rs)，2026-09-22 阅读</sub>

- **[Herdr-Jev](https://github.com/flaviomartil/herdr-jev)** — 一个面向 Herdr 和 AI-Harness 的插件，为编程智能体的回合做路由：Jev 给每个任务的难度和范围打分，选出意图以及要用的工具或技能，其他问题则把关代码差异、读取智能体窗格状态，然后再把工作交给带独立评审的执行模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · flaviomartil · `TS` · `score` · `choice` · `noul` · 调用点 [`src/routing/questions.ts`](https://github.com/flaviomartil/herdr-jev/blob/HEAD/src/routing/questions.ts)，2026-11-28 模型阅读</sub>

- **[jev-eval-agent](https://github.com/vinilana/jev-eval-agent)** — 一个把评测工作通过类型化决策来路由的智能体。
  <sub>`开源项目` · ★100+ · vinilana · `TS` · 调用点 [`agent/lib/jev-router.ts`](https://github.com/vinilana/jev-eval-agent/blob/HEAD/agent/lib/jev-router.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-guard](https://github.com/leepokai/jev-guard)** — 给编程智能体用的安全钩子：每次工具调用前，Jev 判断这次调用可能造成多大危害、是不是用户要求的、是否在执行不可信的文字，再由代码决定拒绝、询问还是放行；调用返回后，Jev 扫描结果中的提示注入。支持 Claude Code、Codex、Cursor 等。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · leepokai · `JS` · 调用点 [`src/jev.js`](https://github.com/leepokai/jev-guard/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[jev-lint](https://github.com/mizchi/jev-lint)** — 检查解析器查不出的问题的 lint 工具：由 ast-grep 挑出代码，再就每处匹配向 Jev 提出该规则的一句话问题，例如上方注释是否说了代码里不成立的事，概率超过规则的阈值就报出。随附 99 条规则，出自 48 个问题；被判断的代码会发送到 API。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · mizchi · `TS` · 调用点 [`src/jev.ts`](https://github.com/mizchi/jev-lint/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[jev-mcp](https://github.com/jkudish/jev-mcp)** — 现成的 Agent 判断工具箱：事实核验、内容筛查、语义排序、分类和信息提取，各自独立成工具。
  <sub>`插件` · ★100+ · `JS` · `choice` · `score` · `noul` · 调用点 [`src/provider.ts`](https://github.com/jkudish/jev-mcp/blob/HEAD/src/provider.ts)，2026-09-22 阅读</sub>

- **[jev-review](https://github.com/NiazMorshed2007/jev-review)** — 一个本地优先的 MCP 插件，供编程智能体做持续的代码质量审查。
  <sub>`插件` · ★100+ · niazmorshed2007 · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/NiazMorshed2007/jev-review/blob/HEAD/src/jev/client.ts)，2026-09-22 阅读</sub>

- **[Jevlint (codegirl-007)](https://github.com/codegirl-007/jevlint)** — 按自然语言规则检查代码的 linter：用 Tree-sitter 提取每个代码单元，Jev 对每条规则回答一个 `choice`（通过、失败，可选跳过或弃权），只有置信度达到该规则的下限时才报告失败。也支持 OpenAI、OpenRouter 和 Cloudflare 后端。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · codegirl-007 · `Go` · `choice` · 调用点 [`internal/evaluation/client.go`](https://github.com/codegirl-007/jevlint/blob/HEAD/internal/evaluation/client.go)，2026-10-26 模型阅读</sub>

- **[OntoSmith](https://github.com/dongbumlee/ontosmith)** — 基于 Neo4j、以本体为先的知识图谱构建工具：廉价模型在人工批准的模式下提出实体和三元组，Jev 用 noul 关卡（是否同一实体、关系是否成立、公理是否接纳）和关系标签上的 choice 逐一判断，只写入经过判断、带证据片段的事实。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · dongbumlee · `Py` · `noul` · `choice` · `score` · 调用点 [`pipeline/decisions.py`](https://github.com/dongbumlee/ontosmith/blob/HEAD/pipeline/decisions.py)，2026-11-26 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[openwhisper](https://github.com/Knuckles92/OpenWhisper)** — 基于 Whisper 的本地语音转写、听写与会议记录。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · knuckles92 · `Py` · 调用点 [`benchmarks/typesafe_experiments.py`](https://github.com/Knuckles92/OpenWhisper/blob/HEAD/benchmarks/typesafe_experiments.py)，2026-09-22 阅读</sub>

- **[oxlint-plugin-jev](https://github.com/wobsoriano/oxlint-plugin-jev)** — oxlint 插件：一条规则就是针对函数、调用、JSX 元素或整个文件的是非题；每个匹配都交给 Jev，当“是”的概率超过阈值时报错。 <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · wobsoriano · `TS` · 调用点 [`src/jev.ts`](https://github.com/wobsoriano/oxlint-plugin-jev/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[perch: semantic code linting](https://github.com/lakeday-org/perch)** — 先用 tree-sitter 找出并排序方法，再把用户自写的 YAML 规则编译成 noul；严重度取评分量表的期望值，而不是概率最高的那一档。
  <sub>`开源项目` · ★100+ · `JS` · `choice` · `score` · `noul` · 调用点 [`src/cli.js`](https://github.com/lakeday-org/perch/blob/HEAD/src/cli.js)，2026-09-22 阅读</sub>

- **[stanley-code](https://github.com/devagrawal09/stanley-code)** — 检查代码改动的命令行工具：用一次 Jev 的 choice 把每个请求分派给某个工作流或判为 cannot_tell；每个工作流都是代码，针对有限的证据向 Jev 提小问题，例如某个改动块是否属于这项任务、测试是否被削弱。其他请求交给编程智能体，并为这类请求起草一个工作流。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · devagrawal09 · `TS` · 调用点 [`src/adapters/jev.ts`](https://github.com/devagrawal09/stanley-code/blob/HEAD/src/adapters/jev.ts)，2026-09-22 阅读</sub>

- **[supercov](https://github.com/supercorp-ai/supercov)** — 给编程智能体用的代码质量与覆盖率判断，Rust 实现。
  <sub>`开源项目` · ★100+ · supercorp-ai · `Rs` · 调用点 [`crates/supercov-cli/src/quality.rs`](https://github.com/supercorp-ai/supercov/blob/HEAD/crates/supercov-cli/src/quality.rs)，2026-09-22 阅读</sub>

- **[vexjoy-agent](https://github.com/notque/vexjoy-agent)** — 由 44 个智能体、63 个技能和 79 个钩子组成的工具包，按大白话请求分派。它的 /d 路由器请 Jev 给请求分类，并在派发前确认所选路线不会改变用户要的结果；它的自动压缩插件在上下文超过 60% 后，对每个难以判断的工具调用提三个 noul，并逐字裁剪。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · notque · `Py` · 调用点 [`plugins/jev-auto-compact/hooks/jev-auto-compact.mjs`](https://github.com/notque/vexjoy-agent/blob/HEAD/plugins/jev-auto-compact/hooks/jev-auto-compact.mjs)，2026-09-22 阅读</sub>

- **[/slopgap](https://github.com/OptikToolsGit/Slopgap)** — 一个面向编程智能体的监督技能：对智能体实时的思考、对话和工具调用运行约 225 项快速 Jev 检查，把偏离情况报告到单独的监控对话，并对行为不当的智能体进行提醒、终止或记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · OptikToolsGit · `JS` · `noul` · `choice` · `score` · 调用点 [`slopgap/skill/scripts/slopgap_config.mjs`](https://github.com/OptikToolsGit/Slopgap/blob/HEAD/slopgap/skill/scripts/slopgap_config.mjs)，2026-12-18 模型阅读</sub>

- **[adhere](https://github.com/darkmatter/adhere)** — 用来检查普通 linter 查不了的规则的 linter，规则以 Markdown 写成，附“应当”和“不应当”的示例。它询问 Jev 每个文件是否违反每条规则，报告概率高于阈值的规则并标出 Jev 指向的代码片段；adhere validate 会找出本可由普通 linter 检查或彼此矛盾的规则。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · darkmatter · `TS` · `noul` · `choice` · 调用点 [`src/providers/jev.ts`](https://github.com/darkmatter/adhere/blob/HEAD/src/providers/jev.ts)，2026-11-06 模型阅读</sub>

- **[atoma](https://github.com/atoma-run/atoma)** — 协调多个 AI 智能体、把一个请求变成成品的平台。其中有边界的决策由 Jev 来做：哪个智能体或已存的配方接手某项任务（并对每个候选是否合适提一个 noul），以及某个计划或结果能否获批；Jev 拿不准的答案会交回给本次运行的模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · atoma-run · `TS` · `choice` · `noul` · 调用点 [`src/core/jev.ts`](https://github.com/atoma-run/atoma/blob/HEAD/src/core/jev.ts)，2026-11-06 模型阅读</sub>

- **[augustus](https://github.com/24601/Augustus)** — 面向决策模型这一类别的 agent 技能：分类器、编解码器、专用 AR 头、System One。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · 24601 · `Py` · 调用点 [`.agents/skills/augustus/SKILL.md`](https://github.com/24601/Augustus/blob/HEAD/.agents/skills/augustus/SKILL.md)，2026-09-24 阅读</sub>

- **[citation-verifier](https://github.com/MarissaFamularo/citation-verifier)** — 核查每篇被引论文是否支持引用它的那句话：一个模型证明引文，Jev 打分，人来裁定。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · marissafamularo · `JS` · 调用点 [`src/lib/typesafe.js`](https://github.com/MarissaFamularo/citation-verifier/blob/HEAD/src/lib/typesafe.js)，2026-09-22 阅读</sub>

- **[claude-jev](https://github.com/0x7067/claude-jev)** — Claude Code 与 Pi 插件，把智能体的小判断交给 Jev：一次编辑是否违反 CLAUDE.md 中的规则（违反则拦下并给出 file:line 引用）、压缩时逐字保留哪些上下文块、为每个子智能体选模型档位并用 noul 检查其任务说明，以及为每条提示给出路由提示。所有钩子都失败即放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · 0x7067 · `Py` · 调用点 [`scripts/jev.py`](https://github.com/0x7067/claude-jev/blob/HEAD/scripts/jev.py)，2026-09-22 阅读</sub>

- **[claude-referee](https://github.com/ismaildasci/claude-referee)** — 非官方的 Claude Code 插件，用 Jev 核查“已完成”之类的声明和小的判断，并在本地记录每次核查：done、decide、judge、claims 等命令把 noul、choice 或 score 问题合并成一个请求；Stop 钩子在没有任何已计数的检查支持某个声明时记录下来，soft 模式下还会发出警告。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · ismaildasci · `TS` · `noul` · `choice` · `score` · 调用点 [`src/engine/client.ts`](https://github.com/ismaildasci/claude-referee/blob/HEAD/src/engine/client.ts)，2026-11-07 模型阅读</sub>

- **[Clean Code Review](https://github.com/frostney/clean-code-review)** — 一个代码审查工具，可审查公开的 GitHub PR、diff 或单个文件：对每个代码文件，它经 Vercel AI Gateway 向 Jev 提一组取自 Robert C. Martin《代码整洁之道》的问题（关于命名、函数、注释和坏味道的评分题和是非题），再由一个写作模型把答案写成审查意见。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · frostney · `TS` · `noul` · `score` · 调用点 [`agent/lib/judging/judge.ts`](https://github.com/frostney/clean-code-review/blob/HEAD/agent/lib/judging/judge.ts)，2026-12-05 模型阅读</sub>

- **[cmd-mod-jev-nudge](https://github.com/CommandCodeAI/cmd-mod-jev-nudge)** — Command Code 的 mod：当智能体在还有工作未完成时停下，由 Jev 判断后推它继续。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · commandcodeai · `TS` · 调用点 [`src/protocol.ts`](https://github.com/CommandCodeAI/cmd-mod-jev-nudge/blob/HEAD/src/protocol.ts)，2026-09-24 阅读</sub>

- **[cultivar](https://github.com/pinecone-io/cultivar)** — 在沙盒里跨环境测试你的 Agent 技能与文档。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · pinecone-io · `Py` · 调用点 [`evals/framework/typesafe_grader.py`](https://github.com/pinecone-io/cultivar/blob/HEAD/evals/framework/typesafe_grader.py)，2026-09-22 阅读</sub>

- **[diffjury](https://github.com/raihankhan-rk/diffjury)** — PR 风险路由器兼代码审查教练。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · raihankhan-rk · `TS` · 调用点 [`src/lib/review.ts`](https://github.com/raihankhan-rk/diffjury/blob/HEAD/src/lib/review.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[dsh-jev-plugin](https://github.com/jackie-cqz/dsh-jev-plugin)** — DeepSeek Harness 插件：把 Jev 的 noul、choice 和 score 作为工具提供给智能体，还可以把 Jev 用作执行前的风险关卡（对风险等级打分，据此拒绝工具调用、请求批准或放行）、工具结果的复核以及模型路由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jackie-cqz · `TS` · `noul` · `choice` · `score` · 调用点 [`src/client.ts`](https://github.com/jackie-cqz/dsh-jev-plugin/blob/HEAD/src/client.ts)，2026-11-08 模型阅读</sub>

- **[dsh-jev-tools](https://github.com/HorusJiang/dsh-jev-tools)** — DeepSeek Harness 插件，在工具输出进入上下文之前先问 Jev：长篇读取或抓取结果里哪些段落相关（按排序保留，不卡阈值）；抓回的页面里有没有针对 AI 的指令（概率达到 0.75 时附提醒，内容原样保留）；推荐哪一个技能；以及每条“完成”声明有没有证据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · horusjiang · `TS` · 调用点 [`src/config.ts`](https://github.com/HorusJiang/dsh-jev-tools/blob/HEAD/src/config.ts)，2026-09-24 阅读</sub>

- **[ErisLint](https://github.com/Eriskii/ErisLint)** — 一个 Rust 编写的代码质量检查工具，规则由你用 JSON 定义：它询问 Jev 某个函数是否不必要地复杂、命名是否有误导、注释是否有价值，并按你的阈值把答案映射为警告或错误。提供命令行和可选的 VS Code 扩展。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Eriskii · `Rs` · `choice` · 调用点 [`src/jev.rs`](https://github.com/Eriskii/ErisLint/blob/HEAD/src/jev.rs)，2026-12-18 模型阅读</sub>

- **[Gallant](https://github.com/madxmike/gallant)** — 用 Go 写的 linter，规则就是向决策模型提出的、关于文件文本的问题，以 noul、choice 或 score 作答并与置信度阈值比较。默认通过 OpenCode Zen 免费提供的 Jev 模型询问 Jev；其他提供方可接 Liquid、Cloudflare 或本地模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · madxmike · `Go` · `noul` · `choice` · `score` · 调用点 [`eval/opencode/opencode.go`](https://github.com/madxmike/gallant/blob/HEAD/eval/opencode/opencode.go)，2026-11-06 模型阅读</sub>

- **[hermes-jev](https://github.com/keeltrace/hermes-nerve)** — 类型化的 System One 决策、排序、校验，以及可选启用的 Hermes 工具闸门。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · keeltrace · `Py` · 调用点 [`hermes_nerve/client.py`](https://github.com/keeltrace/hermes-nerve/blob/HEAD/hermes_nerve/client.py)，2026-09-22 阅读</sub>

- **[hermes-jev-plugin](https://github.com/ajensenwaud/hermes-jev-plugin)** — 给 Hermes Agent 的 Jev 决策工具：check／route／score／evaluate 四件套。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · ajensenwaud · `Py` · 调用点 [`client.py`](https://github.com/ajensenwaud/hermes-jev-plugin/blob/HEAD/client.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[invalidate](https://github.com/chopratejas/invalidate)** — AI 记忆的失效层：每条事实都有租期，新证据会终结它。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · chopratejas · `Py` · 调用点 [`evals/screen_matrix.py`](https://github.com/chopratejas/invalidate/blob/HEAD/evals/screen_matrix.py)，2026-09-22 阅读</sub>

- **[james_library](https://github.com/topherchris420/james_library)** — R.A.I.N. Lab：一个实验性的科学智能体架构，把快速的本地判断、独立的概率判断与推理分离开来。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · topherchris420 · `Rs` · 调用点 [`james_library/judgment/typesafe.py`](https://github.com/topherchris420/james_library/blob/HEAD/james_library/judgment/typesafe.py)，2026-09-24 阅读 · ⚠ `已归档`</sub>

- **[jeff](https://github.com/Alurith/jeff)** — 只读的 Go 命令行工具，在本地或 CI 中用 Jev 按规则检查源文件：每条规则（失败路径完整性、未声明的副作用、重复的策略、名称与行为矛盾）对每个文件是一个是非题，由规则自带的阈值决定通过、失败或无法判定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Alurith · `Go` · `noul` · 调用点 [`internal/typesafe/client.go`](https://github.com/Alurith/jeff/blob/HEAD/internal/typesafe/client.go)，2026-10-31 模型阅读</sub>

- **[jes](https://github.com/everafterlabs/jes)** — 面向 AI 智能体的开源护栏：由策略向决策模型询问提示、检索到的网页、技能、子智能体、工具调用、工具结果或回复中是否含有提示注入、越狱、数据泄露或高风险操作，并按你自己设定的阈值拦截。密钥和个人信息会先在本地脱敏。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · everafterlabs · `Py` · `noul` · `choice` · 调用点 [`src/jes/backend.py`](https://github.com/everafterlabs/jes/blob/HEAD/src/jes/backend.py)，2026-11-02 模型阅读</sub>

- **[JEV Jornada](https://github.com/caio-moliveira/workshop-jev)** — 工作坊用的 LangGraph 销售智能体（葡萄牙语）：其中的决策（三个护栏是非题、一个从七个查询中选出能回答问题者的选择题、三个检查回复是否忠实的是非题）交给 Jev、OpenAI 或 Anthropic 的 LLM，或两者同时处理，并对比准确率、延迟、token 和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · caio-moliveira · `Py` · `noul` · `choice` · 调用点 [`backend/app/providers/jev.py`](https://github.com/caio-moliveira/workshop-jev/blob/HEAD/backend/app/providers/jev.py)，2026-11-03 模型阅读 · ⚠ `无许可证` `需第三方密钥`</sub>

- **[Jev Workflows](https://github.com/integrate-your-mind/jev-codex-plugin)** — 面向 Codex 和 Claude Code 的插件，通过 MCP 工具把智能体的小判断交给 Jev：在现有候选中对决策分类，根据证据诊断失败的命令，检查证据是否支持“已完成”的说法及每条验收标准，或就同一状态提出类型化问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · integrate-your-mind · `TS` · `choice` · `noul` · `score` · 调用点 [`source/jev-workflows/src/contracts.ts`](https://github.com/integrate-your-mind/jev-codex-plugin/blob/HEAD/source/jev-workflows/src/contracts.ts)，2026-11-04 模型阅读</sub>

- **[jev-auto-router](https://github.com/miniLV/Jev-Auto-Router)** — 实验性的逐次调用 GPT 模型路由，通过 Jev 与一个本地 Rescue 层为 Codex 服务。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · minilv · `TS` · 调用点 [`src/codex-router/jev.ts`](https://github.com/miniLV/Jev-Auto-Router/blob/HEAD/src/codex-router/jev.ts)，2026-11-05 模型阅读</sub>

- **[jev-axi](https://github.com/shiftynick/jev-axi)** — 一个把 Jev 放在编程代理之前的命令行工具：Claude Code 或 Codex 钩子询问每条命令是否具有破坏性、是否泄露密钥，据此拦截或请人确认；内置流程还能审查 diff、分析构建日志、把关提交和推送、为文件排序，并附 GitHub Action。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · shiftynick · `TS` · `noul` · `score` · `choice` · 调用点 [`src/recipes/questions.ts`](https://github.com/shiftynick/jev-axi/blob/HEAD/src/recipes/questions.ts)，2026-12-04 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-belay](https://github.com/valentynkit/jev-belay)** — Claude Code 的 Stop 钩子：在未经验证的“完成”之前拦下——读取会话记录找证据，只问 Jev 一次，其余情况一律放行。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · valentynkit · `JS` · 调用点 [`belay.mjs`](https://github.com/valentynkit/jev-belay/blob/HEAD/belay.mjs)，2026-09-24 阅读</sub>

- **[jev-browser](https://github.com/polku-learning/jev-browser)** — 一个基于 Jev 与 Playwright 的统一内核：带类型的 SDK、常驻 CLI，以及带原生浏览器操作和确定性断言的 MCP 服务器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · tontoko · `JS` · 调用点 [`src/decision.ts`](https://github.com/polku-learning/jev-browser/blob/HEAD/src/decision.ts)，2026-09-24 阅读</sub>

- **[jev-chat-windows-deepseek-jev](https://github.com/Aimark-dai/jev-chat-windows-deepseek-jev)** — Windows 微信回复助手：大模型生成话术、Jev 判断排序，支持可取消的三秒自动发送。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · aimark-dai · `Py` · 调用点 [`core/typesafe_client.py`](https://github.com/Aimark-dai/jev-chat-windows-deepseek-jev/blob/HEAD/core/typesafe_client.py)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[jev-cli (jevctl)](https://github.com/Nasrallah-AL/jev-cli)** — 一个用于类型化判断的命令行工具（npm 包 jevctl）：verify 命令问 Jev 证据是支持、反驳还是未涉及每条论断，以及论断依据哪条证据；其他命令可检测注入、分类、抽取、查找、重排序、匹配、路由、把关工具调用和压缩对话记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Nasrallah-AL · `TS` · `choice` · 调用点 [`src/core/verify.ts`](https://github.com/Nasrallah-AL/jev-cli/blob/HEAD/src/core/verify.ts)，2026-12-04 模型阅读</sub>

- **[jev-code](https://github.com/FrancoisChastel/jev-code)** — 把 Jev 作为工具接入多个编程智能体。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · francoischastel · `TS` · 调用点 [`integrations/opencode/jev.ts`](https://github.com/FrancoisChastel/jev-code/blob/HEAD/integrations/opencode/jev.ts)，2026-09-22 阅读</sub>

- **[jev-column-race](https://github.com/goodrahstar/jev-column-race)** — Jev 对比一个轻量 LLM：标注 1000 条应用评论，快 4.1 倍、便宜 7 倍。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · goodrahstar · `JS` · 调用点 [`lib/racers.mjs`](https://github.com/goodrahstar/jev-column-race/blob/HEAD/lib/racers.mjs)，2026-09-22 阅读</sub>

- **[jev-commit](https://github.com/valentynkit/jev-commit)** — 一个 pre-commit 钩子：一次调用判断提交信息与 diff 是否相符。
  <sub>`开源项目` · ★10+ · valentynkit · `Py` · 调用点 [`jev_commit/jev.py`](https://github.com/valentynkit/jev-commit/blob/HEAD/jev_commit/jev.py)，2026-09-22 阅读</sub>

- **[jev-cua](https://github.com/ronadin2002/jev-cua)** — 用语音和文字控制 macOS：一个悬浮栏，由 Jev 实时选择界面操作，并持续执行“观察—行动—验证”循环。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ronadin2002 · `Swift` · 调用点 [`Sources/Core.swift`](https://github.com/ronadin2002/jev-cua/blob/HEAD/Sources/Core.swift)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-e2e](https://github.com/perixtar/jev-e2e)** — 为网页应用编写自然语言的端到端测试，由 Jev 与 Playwright 驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · perixtar · `TS` · 调用点 [`src/runner.ts`](https://github.com/perixtar/jev-e2e/blob/HEAD/src/runner.ts)，2026-09-24 阅读</sub>

- **[jev-enforce](https://github.com/erkamyaman/jev-enforce)** — 一个 Claude Code 插件，按你的 CLAUDE.md 或 AGENTS.md 检查每次回复和每次文件编辑：每条规则对应一个 Jev noul，全部放在一个请求里；违反的规则会通过 Stop 或 PostToolUse 钩子被引用回去，让 Claude 在同一轮内修正。也提供可用于 CI 的命令行工具。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · erkamyaman · `TS` · `noul` · 调用点 [`dist/src/jev.js`](https://github.com/erkamyaman/jev-enforce/blob/HEAD/dist/src/jev.js)，2026-10-24 模型阅读</sub>

- **[jev-feels](https://github.com/Qew7/jev-feels)** — 把语义决策变成普通 Ruby —— feels?、decide、score，以及 Rails 校验与模式匹配。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · qew7 · `Rb` · 调用点 [`lib/jev/client.rb`](https://github.com/Qew7/jev-feels/blob/HEAD/lib/jev/client.rb)，2026-09-22 阅读</sub>

- **[jev-judge-mcp](https://github.com/PyModel/jev-judge-mcp)** — 面向 MCP 智能体的带类型判断工具：把 TypeSafe Jev 模型包装成 verify、screen、find、classify、rerank、decide、compare 等工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · pymodel · `Py` · 调用点 [`src/jev_judge_mcp/domain/questions.py`](https://github.com/PyModel/jev-judge-mcp/blob/HEAD/src/jev_judge_mcp/domain/questions.py)，2026-09-24 阅读</sub>

- **[jev-libero](https://github.com/Dimweaker/jev-libero)** — 精细的机器人控制，带物理预览与可配置的 LIBERO 任务。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dimweaker · `Py` · 调用点 [`src/jev_libero/client.py`](https://github.com/Dimweaker/jev-libero/blob/HEAD/src/jev_libero/client.py)，2026-09-22 阅读</sub>

- **[jev-lint](https://github.com/ckorhonen/jev-lint)** — 面向编程 Agent 的模糊 linter：Agent 写完文件后，团队用自然语言写的每条规则都作为一个 Jev noul 来问，约 0.3 秒后 Agent 就能知道自己违反了哪些规则。可以从仓库自动生成规则；也可改用 Cloudflare 或 OpenAI 作为评判。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · ckorhonen · `TS` · `noul` · 调用点 [`src/jev.ts`](https://github.com/ckorhonen/jev-lint/blob/HEAD/src/jev.ts)，2026-10-24 模型阅读</sub>

- **[jev-mcp](https://github.com/burnigtm/jev-mcp)** — 把 TypeSafe Jev 接入 Cursor、Codex 等任意 MCP 客户端编码流程的 MCP 服务器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · burnigtm · `TS` · 调用点 [`src/typesafe.ts`](https://github.com/burnigtm/jev-mcp/blob/HEAD/src/typesafe.ts)，2026-09-24 阅读</sub>

- **[jev-pref](https://github.com/doeixd/jev-pref)** — 把 AGENTS.md 里的偏好变成一个由 Jev 驱动的快速 AI linter。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · doeixd · `JS` · 调用点 [`packages/jev-pref/src/config.js`](https://github.com/doeixd/jev-pref/blob/HEAD/packages/jev-pref/src/config.js)，2026-09-22 阅读</sub>

- **[jev-rag-benchmark](https://github.com/erendikmenn/jev-rag-benchmark)** — 可复现的基准：衡量 Jev 在 RAG 里的重排质量、延迟与成本。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · erendikmenn · `Py` · 调用点 [`src/jev_rag_benchmark/rerankers.py`](https://github.com/erendikmenn/jev-rag-benchmark/blob/HEAD/src/jev_rag_benchmark/rerankers.py)，2026-09-22 阅读 · 作者结论：有利（作者自述，未经本仓库复现）</sub>

- **[jev-recruiter](https://github.com/skeptrunedev/jev-recruiter)** — 由 Jev 驱动的领英招聘智能体：浏览相关档案并保存链接。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · skeptrunedev · `Py` · 调用点 [`jev_ultrafast/decision_provider.py`](https://github.com/skeptrunedev/jev-recruiter/blob/HEAD/jev_ultrafast/decision_provider.py)，2026-09-22 阅读</sub>

- **[jev-security-scan](https://github.com/win4r/jev-security-scan)** — 使用 TypeSafe Jev 审查 Skill 与 MCP 的可疑行为，结合静态证据并明确标注覆盖范围。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · win4r · `Py` · 调用点 [`scripts/jev_client.py`](https://github.com/win4r/jev-security-scan/blob/HEAD/scripts/jev_client.py)，2026-09-24 阅读</sub>

- **[jev-spec](https://github.com/nozomi-koborinai/jev-spec)** — 每次提交都检查规格漂移：用 Jev 对照你的 Markdown 规格检查代码。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · nozomi-koborinai · `TS` · 调用点 [`src/evaluator/jev-evaluator.ts`](https://github.com/nozomi-koborinai/jev-spec/blob/HEAD/src/evaluator/jev-evaluator.ts)，2026-09-22 阅读</sub>

- **[jev-subtitle-translator](https://github.com/GeekLinkDev/jev-subtitle-translator)** — 用结构化 LLM 输出翻译 SRT 字幕，并让 Jev 检查每一条译文。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · geeklinkdev · `Py` · 调用点 [`src/jev_subtitle_translator/cli.py`](https://github.com/GeekLinkDev/jev-subtitle-translator/blob/HEAD/src/jev_subtitle_translator/cli.py)，2026-09-24 阅读</sub>

- **[jev-trip](https://github.com/liaoyuhua/jev-trip)** — 两个大脑，一次旅行。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · liaoyuhua · `TS` · 调用点 [`lib/providers/jev.ts`](https://github.com/liaoyuhua/jev-trip/blob/HEAD/lib/providers/jev.ts)，2026-09-24 阅读</sub>

- **[jev-ui-test](https://github.com/buer2233/jev-ui-test)** — 基于 jev-ultrafast 分支改造的 UI 自动化测试框架：用例以自然语言 YAML 编写并由 pytest 执行，Jev 为每一步选出操作和目标；语义断言对页面上的每条原子陈述问一个 `noul`，通过阈值留在测试代码里。作者报告每次操作决策的中位耗时为 458 毫秒。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · buer2233 · `Py` · `noul` · 调用点 [`jev_ultrafast/framework/judge.py`](https://github.com/buer2233/jev-ui-test/blob/HEAD/jev_ultrafast/framework/judge.py)，2026-10-28 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev_project_context](https://github.com/poiuyjie/jev_project_context)** — 面向 AI 编程智能体的证据优先长期实验记忆技能，可选接入 Jev 决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · poiuyjie · `Py` · 调用点 [`scripts/jev_client.py`](https://github.com/poiuyjie/jev_project_context/blob/HEAD/scripts/jev_client.py)，2026-09-22 阅读</sub>

- **[Jevboard](https://github.com/asheehuang/jevboard)** — Windows 系统匣工具，在按 Enter 之前修正微软注音的同音字错误：读取输入法为每个字位提供的候选，在一次请求中为每个字位向 Jev 提一个 Choice 问题，再给出修改建议，按 Tab 套用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · asheehuang · `C#` · `choice` · 调用点 [`src/JevClient.cs`](https://github.com/asheehuang/jevboard/blob/HEAD/src/JevClient.cs)，2026-11-02 模型阅读</sub>

- **[Jevflow](https://github.com/parth1811/jevflow)** — Claude Code 插件，让智能体按一份分阶段计划工作，每个阶段都有完成标准和检查。每次智能体想停下时，它运行这些检查并询问 Jev：工作处于哪个阶段、进展到哪一步、是否卡住、偏离目标或过早宣称完成；再由经过测试的策略决定继续、进入下一阶段还是结束。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · parth1811 · `Py` · `choice` · `noul` · `score` · 调用点 [`plugin/jevflow/judge.py`](https://github.com/parth1811/jevflow/blob/HEAD/plugin/jevflow/judge.py)，2026-11-04 模型阅读</sub>

- **[jevlint](https://github.com/iamtoomas/JevLint)** — 可配置的语义 lint，带文件级 NOUL 判断与一个「魔法字符串」插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · huntedman · `TS` · 调用点 [`src/jev-client.ts`](https://github.com/iamtoomas/JevLint/blob/HEAD/src/jev-client.ts)，2026-09-22 阅读</sub>

- **[jevlint](https://github.com/Ice-Hazymoon/jevlint)** — 针对语法类 linter 无法检查的代码审查规则的 linter：每条规则写成一个通俗英文的是非问题，例如密钥是否被写进日志；Jev 对每条规则、每段代码给出一个概率，结果像普通 linter 一样按文件、行号、规则 ID 和退出码报告。规则用测试样例检验。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Ice-Hazymoon · `TS` · `noul` · `choice` · 调用点 [`src/client.ts`](https://github.com/Ice-Hazymoon/jevlint/blob/HEAD/src/client.ts)，2026-11-03 模型阅读</sub>

- **[jevloop](https://github.com/zjunlp/JevLoop)** — 决策不再消耗大模型调用的智能体循环：零依赖、可离线运行。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zjunlp · `TS` · 调用点 [`bench/compare.ts`](https://github.com/zjunlp/JevLoop/blob/HEAD/bench/compare.ts)，2026-09-22 阅读</sub>

- **[JevPR](https://github.com/HexyeDEV/JevPR)** — 由 Jev 自动完成的 PR 风险审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · hexyedev · `Py` · 调用点 [`src/JevPR/providers/jev.py`](https://github.com/HexyeDEV/JevPR/blob/HEAD/src/JevPR/providers/jev.py)，2026-09-24 阅读</sub>

- **[jevreel](https://github.com/DeepAleph/jevreel)** — 无需向量嵌入的视频搜索 MCP 服务器和智能体技能：把视频帧排成每张六十帧、带标注的缩略图拼版，由 Jev 对每张拼版回答一个是非题（是否出现在这一分钟）和一个“在哪里”的 choice，再在完整帧上复核最佳时间窗。智能体得到时刻、时间点和概率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · DeepAleph · `Py` · `noul` · `choice` · `score` · 调用点 [`src/jevreel/judge.py`](https://github.com/DeepAleph/jevreel/blob/HEAD/src/jevreel/judge.py)，2026-10-31 模型阅读</sub>

- **[jgrep (npm: jevgrep)](https://github.com/kyu1204/jgrep)** — 按代码的作用来 grep：对每个代码块、diff 块或 CSV 行问一个 Noul，输出带概率的 file:line 命中。--diff 用一条英文规则在 CI 里为 PR 把关（退出码 0 命中 / 1 干净 / 2 出错）；--tests 列出一次 diff 可能影响的测试文件。
  <sub>`开源项目` · ★10+ · kyu1204 · `TS` · `noul` · `choice` · `score` · 调用点 [`src/providers.ts`](https://github.com/kyu1204/jgrep/blob/HEAD/src/providers.ts)，2026-09-23 阅读 · ⚠ `宣称未核实` `作者自荐`</sub>

- **[judgelint](https://github.com/jpcamara/judgelint)** — 一个检查用自然语言写成的代码约定的工具：约定以要点形式写在 README 里，它对每个文件、每条要点询问 Jev 该文件是否违反了规则（是非题，带选项的规则用选择题），然后像普通 linter 一样报告带行号的违规并返回退出码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jpcamara · `Rs` · `noul` · `choice` · 调用点 [`src/protocol.rs`](https://github.com/jpcamara/judgelint/blob/HEAD/src/protocol.rs)，2026-11-28 模型阅读</sub>

- **[lejudge-jev-jepa](https://github.com/AbdelStark/lejudge-jev-jepa)** — 为 JEPA 世界模型规划写自然语言约束，由决策模型而非 LLM 来判定。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · abdelstark · `Py` · 调用点 [`lejudge/judge/jev.py`](https://github.com/AbdelStark/lejudge-jev-jepa/blob/HEAD/lejudge/judge/jev.py)，2026-09-24 阅读</sub>

- **[lintus](https://github.com/virolea/lintus)** — 一个用自然语言写规则的代码检查器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · virolea · `Rs` · 调用点 [`crates/jev/src/client.rs`](https://github.com/virolea/lintus/blob/HEAD/crates/jev/src/client.rs)，2026-09-24 阅读</sub>

- **[OpenCode plugin for decision models](https://github.com/atvari-eu/opencode-decisions)** — OpenCode 插件，由 Jev 筛查工具结果中的垃圾内容和提示注入、审查权限请求、为每一轮选择模型和推理强度、在上下文压缩时决定保留或丢弃工具调用、检查智能体是否过早停下，并按语义搜索代码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · atvari-eu · `TS` · `noul` · `choice` · `score` · 调用点 [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts)，2026-11-20 模型阅读</sub>

- **[patdown](https://github.com/tyler-dot-earth/patdown)** — 用 Jev 做拦截、引导与「模糊 lint」，让智能体遵守你的规则与约定。含 CLI 与 GitHub Action。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · tyler-dot-earth · `TS` · 调用点 [`apps/patdown/src/typesafe-judge.ts`](https://github.com/tyler-dot-earth/patdown/blob/HEAD/apps/patdown/src/typesafe-judge.ts)，2026-09-22 阅读</sub>

- **[Pi Jev Guard](https://github.com/zszz3/Pi-Jev-Guide)** — Pi 编程智能体的插件，在工具调用执行前检查：本地规则对高风险 Shell 命令要求确认或直接拦截，Jev 对每次调用回答四个是非题（是否有破坏性、是否未经授权外传数据、是否偏离任务、是否违反规则）。它还会脱敏工具输出中的凭据，并提醒智能体做验证。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · zszz3 · `TS` · `noul` · `choice` · 调用点 [`src/judge.ts`](https://github.com/zszz3/Pi-Jev-Guide/blob/HEAD/src/judge.ts)，2026-11-01 模型阅读</sub>

- **[pi-heed](https://github.com/Nyarlathoteppppp/pi-heed)** — 给 pi 编程智能体的运行时约束：每个有副作用的工具调用执行前，先对照你说过的话检查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · nyarlathoteppppp · `TS` · 调用点 [`bench/jev-lab.ts`](https://github.com/Nyarlathoteppppp/pi-heed/blob/HEAD/bench/jev-lab.ts)，2026-09-22 阅读</sub>

- **[pi-quiet-ask](https://github.com/HyunjunJeon/pi-quiet-ask)** — 把 Jev 作为 pi 编程智能体的安静决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · hyunjunjeon · `TS` · 调用点 [`bench/src/jev_bench/providers/jev.py`](https://github.com/HyunjunJeon/pi-quiet-ask/blob/HEAD/bench/src/jev_bench/providers/jev.py)，2026-09-22 阅读</sub>

- **[riff](https://github.com/scale-venture-partners/riff)** — 小而快的文风 linter：ruff 式的规则编码，由 Jev 支撑。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · scale-venture-partners · `Py` · 调用点 [`src/riff/backend.py`](https://github.com/scale-venture-partners/riff/blob/HEAD/src/riff/backend.py)，2026-11-05 模型阅读</sub>

- **[RLCDAlignBench (Just Ask Jev)](https://github.com/sumleo/rlcdalignbench)** — 基准数据集和论文代码（arXiv 2609.29429），检验 Jev 作为零样本检测器识别 AI 对齐失败的能力：涵盖 44 个基准、十类失败（从谄媚、越狱到奖励投机）的 7,193 条已标注模型输出。每个样本以一次请求发给 Jev，附带一组类型化问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · sumleo · `Py` · `noul` · `choice` · `score` · 调用点 [`code/run_jev.py`](https://github.com/sumleo/rlcdalignbench/blob/HEAD/code/run_jev.py)，2026-11-01 模型阅读</sub>

- **[Sedum (npm: sedum-cli)](https://github.com/sedum-dev/sedum)** — 在 Playwright 代码旁用纯英文句子编写浏览器端到端测试。目标模式下，由 Jev 的 Choice 选出每一步操作（点击、输入、完成或受阻）及其目标；逐句步骤每句用一个 Choice；每条验证断言是两个 Noul（holds、contradicted）。动作由 Playwright 执行，阈值由代码判定。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · sedum-dev · `TS` · `choice` · `noul` · 调用点 [`packages/provider-typesafe/src/index.ts`](https://github.com/sedum-dev/sedum/blob/HEAD/packages/provider-typesafe/src/index.ts)，2026-09-30 阅读 · ⚠ `宣称未核实` `作者自荐`</sub>

- **[smartmoney-cub](https://github.com/myc0576/SmartMoney-Cub)** — 只读的交易日志与复盘 harness：Jev 类型化判断、智能体集成，以及一个可复现的金融基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · myc0576 · `Py` · 调用点 [`src/smartmoney_cub_harness/jev/direct.py`](https://github.com/myc0576/SmartMoney-Cub/blob/HEAD/src/smartmoney_cub_harness/jev/direct.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[snifftest](https://github.com/DanRWilloughby/snifftest)** — 识别 AI 写作痕迹的文风 linter：零依赖，可计数规则外加一个判断模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · danrwilloughby · `TS` · 调用点 [`src/jev.ts`](https://github.com/DanRWilloughby/snifftest/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[solvi](https://github.com/solvi-ai/solvi)** — Python 决策运行时，内置 System One API 适配器：由 Jev、LLM 或本地模型给出类型化答案，再由硬性检查、规则和校准阈值决定采纳、弃权或转交人工；每个决策都保存为可重放的哈希链记录。 <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · mxkuzn · `Py` · `choice` · `noul` · 调用点 [`src/solvi/core/deciders/systemone.py`](https://github.com/solvi-ai/solvi/blob/HEAD/src/solvi/core/deciders/systemone.py)，2026-10-23 阅读 · ⚠ `作者自荐`</sub>

- **[st-jeved](https://github.com/mossyfield/ST-jeved)** — SillyTavern 扩展：度量每条回复，并在规则命中时指导叙述者。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · mossyfield · `JS` · 调用点 [`src/classifier.js`](https://github.com/mossyfield/ST-jeved/blob/HEAD/src/classifier.js)，2026-09-22 阅读</sub>

- **[stingray](https://github.com/nanako0129/stingray)** — Claude Code 的 Stop 钩子，拦截做到一半就停下的轮次：由 Jev 判断这一轮是否什么都没做、宣称了工具调用无法佐证的操作、承诺监看并未运行的工作，或用错了回复语言，钩子随后以一段固定提示阻止停止。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · nanako0129 · `sh` · `noul` · 调用点 [`hooks/stingray.sh`](https://github.com/nanako0129/stingray/blob/HEAD/hooks/stingray.sh)，2026-11-04 模型阅读</sub>

- **[taste-lint](https://github.com/mblode/taste-lint)** — 在发布前拦住 AI 水文。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · mblode · `TS` · 调用点 [`src/map/jev.ts`](https://github.com/mblode/taste-lint/blob/HEAD/src/map/jev.ts)，2026-09-22 阅读</sub>

- **[typed_evals](https://github.com/TrustifAI/typed_evals)** — 为 LLM 与智能体输出提供快速、带类型、经校准的评估，由 Jev 驱动，附带简单且与框架无关的 Python API。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · trustifai · `Py` · 调用点 [`typed_evals/backends/jev.py`](https://github.com/TrustifAI/typed_evals/blob/HEAD/typed_evals/backends/jev.py)，2026-09-24 阅读</sub>

- **[vibecheck](https://github.com/RafalWilinski/vibecheck)** — Chrome 扩展：发推之前先用 Jev 给你的帖子做个氛围检查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · rafalwilinski · `JS` · 调用点 [`background.js`](https://github.com/RafalWilinski/vibecheck/blob/HEAD/background.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[When Jev Helps and Hurts](https://github.com/0xCavaliers/Jev_Workflow)** — 论文《When Jev Helps and Hurts》的配套代码：在 OfficeQA Pro、ALFWorld 和 SpreadsheetBench 的智能体工作流中，把部分高层决策（如选择下一步动作、检查结果）交给 Jev，其余由主 LLM 完成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · 0xCavaliers · `Py` · `choice` · `noul` · 调用点 [`skillopt/model/jev_client.py`](https://github.com/0xCavaliers/Jev_Workflow/blob/HEAD/skillopt/model/jev_client.py)，2026-12-11 模型阅读</sub>

- **[yoshi](https://github.com/compozy/yoshi)** — 给 Claude Code 和 Codex 做的上下文裁剪代理：由 Jev 判断哪些历史还需要 —— 实测而非宣称。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · compozy · `TS` · 调用点 [`benchmarks/jev-calibrate.ts`](https://github.com/compozy/yoshi/blob/HEAD/benchmarks/jev-calibrate.ts)，2026-09-22 阅读</sub>

- **[agent-gate-loop](https://github.com/Ripwords/agent-gate-loop)** — 可复用的 GitHub Action：由检查、AI 审查者与 Jev 共同把关的智能体修复循环。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ripwords · `TS` · 调用点 [`src/jev.ts`](https://github.com/Ripwords/agent-gate-loop/blob/HEAD/src/jev.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[agent-handoff-gate](https://github.com/zsoXi/agent-handoff-gate)** — 面向证据感知的智能体交接与有界工作续跑的实验性协议。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · zsoxi · `Py` · 调用点 [`tools/build_benchmark_prompts.py`](https://github.com/zsoXi/agent-handoff-gate/blob/HEAD/tools/build_benchmark_prompts.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `已归档`</sub>

- **[AiWrangler](https://github.com/kodr-pro/AiWrangler)** — 一套护栏工具，依据项目自身的规范文档评判编程代理的计划和 diff：先运行确定性检查，再由 Jev 回答是非题、选择题和评分题，判断改动是否遵循协议规范、评审规则和已记录的裁决。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kodr-pro · `TS` · `noul` · `choice` · `score` · 调用点 [`src/jev/client.ts`](https://github.com/kodr-pro/AiWrangler/blob/HEAD/src/jev/client.ts)，2026-12-06 模型阅读</sub>

- **[android-jev](https://github.com/FZ2000/android-jev)** — 一个通过 adb 控制安卓手机的 MCP 工具：每一步先读取屏幕，再问 Jev 下一步的操作、目标和应用（choice），目标是否已完成，以及这一步是否后果重大、是否已获授权（noul），最后核对结果，再如实报告是否成功。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · FZ2000 · `Py` · `choice` · `noul` · 调用点 [`src/phone_control/jev.py`](https://github.com/FZ2000/android-jev/blob/HEAD/src/phone_control/jev.py)，2026-11-24 模型阅读</sub>

- **[Antigravity + Jev Skills](https://github.com/ajackti/antigravity-jev-skills)** — 一组智能体技能：由外部 Antigravity 工作者实现和修复代码，Jev 用类型化问题对证据分诊，再由独立审查者和只读的 Codex 审查检查结果。包含用于有界工程任务以及量化与风险审查的执行器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ajackti · `Py` · `noul` · `choice` · `score` · 调用点 [`jev-calibrated-decisions/scripts/jev.py`](https://github.com/ajackti/antigravity-jev-skills/blob/HEAD/jev-calibrated-decisions/scripts/jev.py)，2026-12-21 模型阅读 · ⚠ `无许可证`</sub>

- **[assay-001](https://github.com/jourdanlabs/assay-001)** — ASSAY-001：对 Jev 校准度与类型安全宣称的独立、预注册验证。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jourdanlabs · `Py` · 调用点 [`harness/run.py`](https://github.com/jourdanlabs/assay-001/blob/HEAD/harness/run.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Astra + Jev](https://github.com/Oranquelui/astra-jev-harness)** — 面向 Codex Desktop、Codex CLI 和 Claude Code 的智能体技能和运行框架。编码模型写代码之前，它对每个候选文件向 Jev 提一个 noul（任务是否需要它），只保留有把握的“是”，任何回答不确定时就全部保留；它也用来筛选测试证据和长日志。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Oranquelui · `Go` · `noul` · 调用点 [`internal/harness/provider.go`](https://github.com/Oranquelui/astra-jev-harness/blob/HEAD/internal/harness/provider.go)，2026-11-17 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Blackrose](https://github.com/Dino-Kupinic/blackrose)** — 面向 LLM 应用的决策层，提供 Python 和 JavaScript 版本：它就模型的输入和输出向决策模型提出类型化问题（是非题、评分等级、封闭选项），在你自己的代码里套用你设定的置信度阈值，返回允许、复核或拦截及理由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Dino-Kupinic · `Py` · `noul` · `score` · `choice` · 调用点 [`packages/python/src/blackrose/providers/typesafe.py`](https://github.com/Dino-Kupinic/blackrose/blob/HEAD/packages/python/src/blackrose/providers/typesafe.py)，2026-11-28 模型阅读</sub>

- **[c9r plugins (browser-check, soft-lint)](https://github.com/c9r-dev/plugins)** — 供 Claude Code 和 Codex 使用、以 Jev 为分类器的插件：browser-check 在真实浏览器里执行用平实英语写的检查清单，问每一步指的是哪个元素（choice）、每项检查是否成立（noul）；soft-lint 针对 diff 新增的代码行提出是非规则问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · c9r-dev · `TS` · `choice` · `noul` · 调用点 [`shared/classifier.ts`](https://github.com/c9r-dev/plugins/blob/HEAD/shared/classifier.ts)，2026-11-13 模型阅读</sub>

- **[cairn-jev-lab](https://github.com/Cairn-ink/cairn-jev-lab)** — 测试你的 AI 应该记住什么：实验性的、感知来源的记忆准入评估器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cairn-ink · `JS` · 调用点 [`src/jev.mjs`](https://github.com/Cairn-ink/cairn-jev-lab/blob/HEAD/src/jev.mjs)，2026-09-22 阅读</sub>

- **[Can Jev's Box find AI-image hallucinations?](https://github.com/RINNECODER/jev-box-study)** — 一份实地报告及在线应用，用 Jev 的图像输入检查 AI 生成图片中的幻觉：用选择题和是非题判断图片类型、版面与可见问题，再用 box 问题定位问题所在。共七个流水线版本，附原始评分 JSON。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`落地案例` · RINNECODER · `JS` · `choice` · `noul` · 调用点 [`app/api/check.js`](https://github.com/RINNECODER/jev-box-study/blob/HEAD/app/api/check.js)，2026-12-16 模型阅读</sub>

- **[check-risk](https://github.com/moezubair/check-risk)** — 用确定性规则加 Jev 评估代码变更风险的 CLI 与 GitHub Action。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · moezubair · `TS` · 调用点 [`src/jev.ts`](https://github.com/moezubair/check-risk/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[ClauJev](https://github.com/civalski/claujev)** — 让 Jev 在回复到达你之前检查 Claude 工作的 Claude Code 插件：用 score 和 noul 把本轮真实的 git diff 与 Claude 自称做了的事对比，看起来没做完就让它回去补完；Jev 还会给每个请求打分以建议推理强度，并为子智能体选路由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · civalski · `JS` · `choice` · `score` · `noul` · 调用点 [`plugins/claujev/hooks/claujev.mjs`](https://github.com/civalski/claujev/blob/HEAD/plugins/claujev/hooks/claujev.mjs)，2026-11-10 模型阅读</sub>

- **[clear-head](https://github.com/VladyslavHontar/clear-head)** — Claude Code Stop 钩子：核对 AI 助手的声明与它这轮实际读过的内容是否相符。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · vladyslavhontar · `Py` · 调用点 [`stop_verify.py`](https://github.com/VladyslavHontar/clear-head/blob/HEAD/stop_verify.py)，2026-09-22 阅读</sub>

- **[Codex Decision](https://github.com/elhaus-tools/Codex-Decision)** — 面向 Codex 的 VS Code 扩展：对长工具输出的每一行用一个 noul 问决策模型，这一行是否包含任务需要的发现，然后缩短输出并链接到原文。它的 MCP 工具还会给上下文候选打分、给测试失败分类、核对完成声明。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · philippelhaus · `Rs` · `noul` · `score` · `choice` · 调用点 [`rust/decision/src/provider.rs`](https://github.com/elhaus-tools/Codex-Decision/blob/HEAD/rust/decision/src/provider.rs)，2026-11-21 模型阅读</sub>

- **[Convoy](https://github.com/gokulnair2001/Convoy)** — 一个面向 iOS、Android 和 Web 的语义化端到端测试工具：你用自然语言描述每一步，它把实时无障碍树整理成元素表，询问 Jev 哪个控件符合意图并点击，再用同样方式检查预期结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gokulnair2001 · `TS` · `choice` · `noul` · `score` · 调用点 [`src/jev/client.ts`](https://github.com/gokulnair2001/Convoy/blob/HEAD/src/jev/client.ts)，2026-12-18 模型阅读</sub>

- **[Cribrix](https://github.com/david96182/cribrix)** — 一个精确优先的 RAG 编排器，让流程可以拒答：Jev 为每个问题选择路由，为检索到的每个片段的相关性打分，判断它是否回答了问题或夹带注入指令，并在返回前逐条核查草拟答案中的论断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · david96182 · `Py` · `choice` · `score` · `noul` · 调用点 [`cribrix/clients/jev.py`](https://github.com/david96182/cribrix/blob/HEAD/cribrix/clients/jev.py)，2026-12-07 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[DataJevBench](https://github.com/datajuicer/DataJevBench)** — 一个包含 500 道数据工作流决策题的中英文基准：保留哪些记录、选哪种处理方案、输出质量如何、证据是否充分以及下一步该做什么。它把每道题作为一个选择题或打分题发送到 System One 端点，并对各模型排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · datajuicer · `Py` · `choice` · `score` · 调用点 [`datajevbench/engines.py`](https://github.com/datajuicer/DataJevBench/blob/HEAD/datajevbench/engines.py)，2026-12-19 模型阅读</sub>

- **[DecisionOps](https://github.com/ellisgeeker/DecisionOps)** — 一个面向 Jev 等决策模型的可靠性工具包：上线前测量校准并认证一个置信度阈值，上线后依据该认证路由每个决策，把其余的升级给 LLM 或人工，抽取审计样本，监测漂移并重新认证。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ellisgeeker · `Py` · 调用点 [`src/decisionops/adapters/jev.py`](https://github.com/ellisgeeker/DecisionOps/blob/HEAD/src/decisionops/adapters/jev.py)，2026-12-29 模型阅读</sub>

- **[dinostomp](https://github.com/collapseindex/dinostomp)** — 面向 AI 评测的验证层：检查的是测量工具本身，而不仅仅是分数——数据、评分器、运行、数字与结论。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · collapseindex · `Py` · 调用点 [`audits/xstest-refusal-guards/compare.py`](https://github.com/collapseindex/dinostomp/blob/HEAD/audits/xstest-refusal-guards/compare.py)，2026-09-24 阅读</sub>

- **[dsh-fact-check](https://github.com/7starsseeker/dsh-fact-check)** — DeepSeek Harness 的事实核查技能，其中可选的 Jev 层提出事实性 noul，比如证据是否支持某条论断、是否已足够停止搜索、来源是否为一手来源；Jev 只能下调论断的可信等级，不能上调。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · 7starsseeker · `JS` · `noul` · 调用点 [`tools/jev-verdict.mjs`](https://github.com/7starsseeker/dsh-fact-check/blob/HEAD/tools/jev-verdict.mjs)，2026-11-11 模型阅读</sub>

- **[dsh-jev-advisor](https://github.com/gordan-code/dsh-jev-advisor)** — DeepSeek Harness 插件，把 Jev 的第二意见展示给你而不是智能体：对智能体的选择题给出推荐选项和概率，对工具审批建议“允许一次”或“拒绝”并附风险分，对计划给出就绪程度。在你采纳之前，什么都不会提交给 DeepSeek Harness。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · gordan-code · `JS` · `choice` · `noul` · `score` · 调用点 [`src/index.js`](https://github.com/gordan-code/dsh-jev-advisor/blob/HEAD/src/index.js)，2026-11-18 模型阅读</sub>

- **[dsh-jev-verify](https://github.com/xienda/dsh-jev-verify)** — 给 DeepSeek Harness 的 Jev 决策工具与实时验证基准。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · xienda · `JS` · 调用点 [`lib/index.js`](https://github.com/xienda/dsh-jev-verify/blob/HEAD/lib/index.js)，2026-09-22 阅读</sub>

- **[evalr](https://github.com/alexnodeland/lattice/tree/main/packages/evalr)** — 用于对智能体系统做类型化评估的 Python 库：决策评估器通过 pydantic-ai 把 Pydantic 判定类型的每个字段变成向 Jev 提出的是非题或选择题；当 pydantic-ai 移交、或某个字段的置信度过低时，就把输入交给语言模型评审。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · alexnodeland · `Py` · `noul` · `choice` · 调用点 [`packages/evalr/src/evalr/decision/evaluators.py`](https://github.com/alexnodeland/lattice/blob/HEAD/packages/evalr/src/evalr/decision/evaluators.py)，2026-12-03 模型阅读</sub>

- **[Footwork](https://github.com/Tom-R-Main/Footwork)** — 经过验证的浏览器智能体：在任意 LLM 浏览器智能体前加一道便宜的 Jev 防护（经证据检查的完成判断、破坏性操作关卡）。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tom-r-main · `Py` · 调用点 [`jevdual/evals/runner.py`](https://github.com/Tom-R-Main/Footwork/blob/HEAD/jevdual/evals/runner.py)，2026-09-24 阅读</sub>

- **[Frontier Orchestration](https://github.com/bebecap/frontier-orchestration)** — 一个把高风险工作分派给 Claude、Codex 和 Gemini 的智能体技能：由 System One 模型为每项任务选模型，并把选择判为执行、升级或拒绝，同时定下复核级别和投入程度，结果再交给另一家厂商的模型复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bebecap · `Py` · `choice` · `noul` · `score` · 调用点 [`skills/frontier-orchestration/scripts/fo_config.py`](https://github.com/bebecap/frontier-orchestration/blob/HEAD/skills/frontier-orchestration/scripts/fo_config.py)，2026-12-13 模型阅读</sub>

- **[Gemini + Jev Bridge for Codex](https://github.com/helikirmi2/codex-gemini-jev-bridge)** — 一个本地 MCP 服务器，让 Codex 把常规的起草和分析工作交给 Gemini，再由 Jev 按每条验收标准以“通过、不通过、证据不足”的选择题检查草稿，之后由 Codex 审阅并应用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · helikirmi2 · `JS` · `choice` · 调用点 [`core.mjs`](https://github.com/helikirmi2/codex-gemini-jev-bridge/blob/HEAD/core.mjs)，2026-12-19 模型阅读</sub>

- **[GraphPaper](https://github.com/AronAxe/GraphPaper)** — 一个本地优先的写作工作室，面向非虚构、虚构和科学书稿，把资料变成知识图谱、写作角度、大纲和草稿；可选的 Jev 问题用于引导资料挑选、图谱探索、修改检查和研究分流，并展示答案的概率分布。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · AronAxe · `Py` · `noul` · `score` · `choice` · 调用点 [`graphpaper/jev_budget.py`](https://github.com/AronAxe/GraphPaper/blob/HEAD/graphpaper/jev_budget.py)，2026-11-29 模型阅读</sub>

- **[honest-jev](https://github.com/bitskc/honest-jev)** — 一套面向编码代理的防护钩子和技能：本地规则直接拦截危险命令，不调用模型；可选的自托管 MCP 工具箱则让 Jev 判断命令风险、为任务选择模型档位，并检查“已完成、已测试”之类的说法是否有证据支撑。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bitskc · `JS` · `noul` · `choice` · `score` · 调用点 [`server/src/kit/jev.mjs`](https://github.com/bitskc/honest-jev/blob/HEAD/server/src/kit/jev.mjs)，2026-12-07 模型阅读</sub>

- **[hookgate](https://github.com/Allan-Nava/hookgate)** — Claude Code 和 Codex CLI 钩子：PreToolUse 关卡询问 Jev 某条 shell 命令应允许、询问还是拒绝，Stop 关卡询问完成声明是否有实际工作支撑；有把握的答案直接执行，不确定的交给人类。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Allan-Nava · `JS` · `choice` · `noul` · 调用点 [`bin/lib/jev.mjs`](https://github.com/Allan-Nava/hookgate/blob/HEAD/bin/lib/jev.mjs)，2026-12-30 模型阅读</sub>

- **[human-compiler](https://github.com/asfarsadewa/human-compiler)** — 人类语言的编译器：粘贴文本，得到诊断，由 Jev 度量。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · asfarsadewa · `TS` · 调用点 [`src/worker/index.ts`](https://github.com/asfarsadewa/human-compiler/blob/HEAD/src/worker/index.ts)，2026-09-22 阅读</sub>

- **[hunch](https://github.com/Kelbie/hunch)** — 用 Jev、大白话规则与 Agent 技能做语义代码审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kelbie · `TS` · 调用点 [`packages/core/src/jev.ts`](https://github.com/Kelbie/hunch/blob/HEAD/packages/core/src/jev.ts)，2026-09-22 阅读</sub>

- **[IntentSQL](https://github.com/Amine-LG/IntentSQL)** — 把英语问题变成只读的 SQLite 查询：由代码定位取值、列出选项，Jev 以有限的 choice 在其中挑选（列、筛选、分组、排序、连接），再由代码把这份有类型的计划变成确定的参数化 SQL，并用 noul 和 choice 核对对问题的理解。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Amine-LG · `Py` · `choice` · `noul` · 调用点 [`intentsql/jev.py`](https://github.com/Amine-LG/IntentSQL/blob/HEAD/intentsql/jev.py)，2026-11-14 模型阅读</sub>

- **[jackalope](https://github.com/Jackalope-Dev/jackalope)** — 面向编程智能体、并行 Git worktree 与代码审查的桌面工作区。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jackalope-dev · `Rs` · 调用点 [`apps/desktop/src-tauri/src/commands/jev.rs`](https://github.com/Jackalope-Dev/jackalope/blob/HEAD/apps/desktop/src-tauri/src/commands/jev.rs)，2026-09-22 阅读</sub>

- **[Jev AI Skill](https://github.com/King4s/Jev-AI-Skill)** — 一个技能加一个 MCP 服务器，供 Claude Code、Codex 和 Hermes 使用。它的 Gate 工具问 Jev：某个事件是否真的需要智能体，证据能关闭哪些审查发现，走哪条路线（choice），工作是否完成、是否要问主人（noul）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · King4s · `Py` · `choice` · `noul` · 调用点 [`jev_mcp.py`](https://github.com/King4s/Jev-AI-Skill/blob/HEAD/jev_mcp.py)，2026-11-14 模型阅读</sub>

- **[Jev as an LLM Safety Guardrail](https://github.com/anrgusc/llm-safe-jev)** — 一篇关于用 Jev 作为 LLM 安全护栏的论文的复现仓库：Jev 用是非题判断提示和回复是否有害，研究比较不同阈值下的输入过滤、选择性输出审查和过度拒答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`落地案例` · anrgusc · `Py` · `noul` · 调用点 [`src/jev_repro/protocol.py`](https://github.com/anrgusc/llm-safe-jev/blob/HEAD/src/jev_repro/protocol.py)，2026-12-21 模型阅读</sub>

- **[Jev Atlas](https://github.com/gorock007/jev-atlas)** — 一个关于 Jev 的独立实用指南（构建蓝图、说法核查表、只读 MCP 服务器）。作者的智能体交接脚本向 Jev 提十几个 noul 来检查每份任务简报，提一个工作量 score 并作为影子路由结论记录，再用一个 choice 判断每个工作终端在做什么。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gorock007 · `sh` · `TS` · `noul` · `score` · `choice` · 调用点 [`handoffs/bin/jev.sh`](https://github.com/gorock007/jev-atlas/blob/HEAD/handoffs/bin/jev.sh)，2026-12-31 模型阅读</sub>

- **[Jev by Example](https://github.com/ReallyArtificial/jev-by-example)** — 十个可运行的 JavaScript 智能体决策，一个文件一个：新记忆与旧记忆冲突时该改还是该留、工具返回 200 是否真的完成了任务、写入超时后该重试还是该对账、上下文分块在预算内如何取舍、压缩后的交接是否丢掉了某条禁令。Jev 只回答带类型的问题，阈值和最终提案由普通代码决定。
  <sub>`开源项目` · Really Artificial · `JS` · `choice` · `score` · `noul` · 调用点 [`src/client.mjs`](https://github.com/ReallyArtificial/jev-by-example/blob/HEAD/src/client.mjs)，2026-09-22 阅读 · ⚠ `疑似 AI 生成`</sub>

- **[Jev Eye](https://github.com/bismawy/pi-jev-eye)** — Pi 编程智能体的一个监督器：正则规则在本地拦下破坏性命令和泄露的密钥；每份至少 10 行的改动都交给 Jev，用 noul 判断其中是否有偷懒的桩代码或未完成的工作，在需审查的轮次还会问它是否满足了请求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bismawy · `TS` · `noul` · 调用点 [`extensions/gate.ts`](https://github.com/bismawy/pi-jev-eye/blob/HEAD/extensions/gate.ts)，2026-11-25 模型阅读</sub>

- **[Jev for QA / SDET demos](https://github.com/gauravkhuraana/jev-qa-demos)** — 面向测试人员的 Jev 视频演示代码，经 Vercel AI Gateway 和 AI SDK 调用：按根因（choice）、对发布的影响（score）以及重试能否通过（noul）分诊失败的 CI 测试，并用 noul 审查智能体要执行的命令、检查 RAG 回答是否有依据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · gauravkhuraana · `TS` · `choice` · `score` · `noul` · 调用点 [`src/lib/triage.ts`](https://github.com/gauravkhuraana/jev-qa-demos/blob/HEAD/src/lib/triage.ts)，2026-11-20 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Foundry Judge](https://github.com/nguyennhianhtri/jev-foundry-judge)** — 把 Jev 用作 Azure AI Foundry 智能体评估的评判者：四个可直接替换的评估器（意图解析、任务遵循、工具调用准确性、有据性）把每个指标拆成小的类型化问题，每段对话一次调用答完。同样的模式还驱动一个模型路由器，每条提示一个 choice。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nguyennhianhtri · `Py` · `noul` · `score` · `choice` · 调用点 [`src/jev_foundry_judge/jev_client.py`](https://github.com/nguyennhianhtri/jev-foundry-judge/blob/HEAD/src/jev_foundry_judge/jev_client.py)，2026-11-23 模型阅读</sub>

- **[Jev Gate (lymagics)](https://github.com/lymagics/jev-gate)** — 一个针对 linter 看不出的代码规则的 CI 检查，例如类是否按其本质命名、except 块是否吞掉了错误：你把每条规则写成是非题，由 Jev 针对改动的代码作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lymagics · `Py` · `noul` · 调用点 [`jev_gate/typesafe_connection.py`](https://github.com/lymagics/jev-gate/blob/HEAD/jev_gate/typesafe_connection.py)，2026-12-28 模型阅读</sub>

- **[Jev Humanize Writing](https://github.com/win4r/jev-humanize-writing)** — 一个智能体写作技能加 Python 审校工具，用于轻度润色中英文文章：宿主智能体负责改写，Jev 负责诊断编辑问题、检查改写是否丢了限定条件或事实，并比较不同版本是否更清楚，关键词则由代码保护。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · win4r · `Py` · `choice` · `noul` · `score` · 调用点 [`scripts/jev_client.py`](https://github.com/win4r/jev-humanize-writing/blob/HEAD/scripts/jev_client.py)，2026-12-12 模型阅读</sub>

- **[Jev Linter Action](https://github.com/sable-inc/jev-linter-action)** — 一个用你自己写的是非题审查仓库文件的 GitHub Action：Jev 为每道题返回概率，只有每个预期答案都达到设定阈值时检查才通过。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · sable-inc · `JS` · `noul` · 调用点 [`src/lint.mjs`](https://github.com/sable-inc/jev-linter-action/blob/HEAD/src/lint.mjs)，2026-12-09 模型阅读</sub>

- **[Jev PR Quality](https://github.com/rawtreedb/jev-pr-quality)** — 用 Jev 审查每个 pull request 的 GitHub Action：在 19 个软件质量维度上，每个维度用 noul 判断是否适用，用 score 打 1 到 10 分，再用 choice 选出最严重的缺陷；它在 PR 上发评论，任何维度低于阈值时检查失败。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rawtreedb · `JS` · `noul` · `score` · `choice` · 调用点 [`scripts/jev-review/review.mjs`](https://github.com/rawtreedb/jev-pr-quality/blob/HEAD/scripts/jev-review/review.mjs)，2026-11-10 模型阅读</sub>

- **[Jev skills for Claude Code, Codex, Cursor and Grok](https://github.com/aitofy-dev/jev-awesome-skills)** — 一个面向编程智能体的 Jev 技能 npm 包，基于同一个客户端：由 Jev 判断是继续、询问用户还是停下，并用同样的判断来选技能、拦截命令、核实说法、分拣记录或审查 diff。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · aitofy-dev · `TS` · `choice` · `noul` · `score` · 调用点 [`src/defaults.ts`](https://github.com/aitofy-dev/jev-awesome-skills/blob/HEAD/src/defaults.ts)，2026-12-12 模型阅读</sub>

- **[Jev Unpack](https://github.com/lucaminudel/jev-unpack-hook)** — 面向 Codex 和 Claude Code 的 Stop 钩子：把智能体每条较长的消息发给 Jev，用两个 choice 问其中有几个请求、几个要点；一条消息里捆了好几个时，钩子会拦下结束，让智能体带着上下文一次只提一个请求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · lucaminudel · `Py` · `choice` · 调用点 [`src/jev_unpack/interaction_protocol_review_with_jev.py`](https://github.com/lucaminudel/jev-unpack-hook/blob/HEAD/src/jev_unpack/interaction_protocol_review_with_jev.py)，2026-11-23 模型阅读</sub>

- **[jev-agent-skill](https://github.com/yuyang2230/jev-agent-skill)** — 给 AI 智能体的免费类型化判断：把分类／筛查／打分／校验卸载给 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · yuyang2230 · `Py` · 调用点 [`jev.py`](https://github.com/yuyang2230/jev-agent-skill/blob/HEAD/jev.py)，2026-09-22 阅读</sub>

- **[jev-align](https://github.com/caiovicentino/jev-align)** — 面向 LLM 回复与智能体计划的校准对齐验证器，由 Jev 驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · caiovicentino · `JS` · 调用点 [`src/jev.mjs`](https://github.com/caiovicentino/jev-align/blob/HEAD/src/jev.mjs)，2026-09-24 阅读</sub>

- **[jev-behavior-study](https://github.com/RINNECODER/jev-behavior-study)** — 独立的 Jev 1.13.0 行为研究：报告、受控提示实验、原始结果与离线验证。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rinnecoder · `Py` · 调用点 [`behavior_study.py`](https://github.com/RINNECODER/jev-behavior-study/blob/HEAD/behavior_study.py)，2026-09-22 阅读</sub>

- **[jev-bench](https://github.com/TheWayWithin/jev-bench)** — 引用的来源真的这么说了吗？一个包含 42 条论断的基准：Jev（TypeSafe System One）对比 GPT 与 Claude 等模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · thewaywithin · `Py` · 调用点 [`run.py`](https://github.com/TheWayWithin/jev-bench/blob/HEAD/run.py)，2026-09-24 阅读</sub>

- **[jev-browser (anandrajaram21)](https://github.com/anandrajaram21/jev-browser)** — 一个用于复现缺陷报告的浏览器智能体：由 agent-browser 负责点击和输入，每个决定都交给 Jev，例如下一步操作和缺陷是否复现，另由经 OpenRouter 调用的文本模型把报告整理成目标、起始网址和检查项。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · anandrajaram21 · `TS` · `choice` · `noul` · `score` · 调用点 [`src/cli.ts`](https://github.com/anandrajaram21/jev-browser/blob/HEAD/src/cli.ts)，2026-12-14 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-browser-pilot](https://github.com/aidil2105/jev-browser-pilot)** — 给浏览器与桌面自动化的有界决策层：只做决策的模型负责选择。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aidil2105 · `Py` · 调用点 [`src/jev_pilot/providers/jev.py`](https://github.com/aidil2105/jev-browser-pilot/blob/HEAD/src/jev_pilot/providers/jev.py)，2026-09-22 阅读</sub>

- **[jev-browser-qa](https://github.com/jonymusky/jev-browser-qa)** — 一个由 Playwright 操作浏览器、由 Jev 做判断的浏览器测试工具：自然语言断言问 Jev 页面是否呈现了预期结果，自愈定位器问哪个控件符合描述，目标驱动的循环则问下一步该点哪个控件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jonymusky · `TS` · `noul` · `choice` · 调用点 [`src/jev/client.ts`](https://github.com/jonymusky/jev-browser-qa/blob/HEAD/src/jev/client.ts)，2026-12-06 模型阅读</sub>

- **[jev-code-review-benchmark](https://github.com/gemanor/jev-code-review-benchmark)** — 在 Python 代码审查规则上比较 Jev、Gemini Flash 与 Claude Fable：成本、速度、准确率与一致性。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · gemanor · `Py` · 调用点 [`determinest/clients.py`](https://github.com/gemanor/jev-code-review-benchmark/blob/HEAD/determinest/clients.py)，2026-09-24 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-codes](https://github.com/Kushwho/jev-codes)** — 用 TypeSafe Jev 模型对照 YAML 编码规范包审计你的 git diff，可从 CLI 或 AI 智能体的命令中调用。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kushwho · `TS` · 调用点 [`src/scorer/jev.ts`](https://github.com/Kushwho/jev-codes/blob/HEAD/src/scorer/jev.ts)，2026-09-24 阅读</sub>

- **[jev-cognitive-mcp](https://github.com/zhand333/jev-cognitive-mcp)** — 为编程智能体提供建议性检查的 MCP 服务器：先用正则规则筛查命令和密钥，再由 Jev 以 noul 判断命令是否具破坏性、是否外泄数据或泄露密钥，为任务选择模型档位，审查声称已完成的工作并重排候选；由离线代码权衡是否上报。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · zhand333 · `Py` · `noul` · `choice` · `score` · 调用点 [`jev_kit/core.py`](https://github.com/zhand333/jev-cognitive-mcp/blob/HEAD/jev_kit/core.py)，2026-12-10 模型阅读 · ⚠ `营销内容`</sub>

- **[jev-compare](https://github.com/sixdjango/jev-compare)** — 一个用 Jev 做 AI 图像比对的 npm 包：给定候选图和参考图，它返回 1–10 的相似度分数、两张图中以框标出的差异区域，以及每处差异的类型、所涉元素和中英文修改建议。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · sixdjango · `TS` · `score` · `choice` · `noul` · 调用点 [`src/compare.ts`](https://github.com/sixdjango/jev-compare/blob/HEAD/src/compare.ts)，2026-12-14 模型阅读</sub>

- **[jev-debtgate](https://github.com/smlayero/jev-debtgate)** — 由 Jev 驱动的技术债关卡，面向编码智能体与 CI。自带 TypeSafe API key 即可使用。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · smlayero · `TS` · 调用点 [`src/jev.ts`](https://github.com/smlayero/jev-debtgate/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[jev-decisions](https://github.com/bojansandhaus/jev-decisions-hermes)** — 给 Hermes 及其他智能体的 Jev 决策插件：工具风险审查与人工批准。 <sub>(机翻)</sub>
  <sub>`插件` · bojansandhaus · `Py` · 调用点 [`jev_client.py`](https://github.com/bojansandhaus/jev-decisions-hermes/blob/HEAD/jev_client.py)，2026-09-22 阅读</sub>

- **[jev-demos](https://github.com/mani-aiml/jev-demos)** — 作者系列视频背后的演示：在所引的演示里，Jev 为每个候选查询回答一个 noul，决定客服智能体要取哪些记录，然后由 Claude 一次性写出回答；其他演示让 Jev 与 Laya 给 500 条 AI 写的回答打分，并测试把 Jev 用作复核关卡时能否被提示注入攻破。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · mani-aiml · `Py` · `noul` · 调用点 [`jev-fetches-claude-writes/agent_jev_first.py`](https://github.com/mani-aiml/jev-demos/blob/HEAD/jev-fetches-claude-writes/agent_jev_first.py)，2026-11-08 模型阅读</sub>

- **[jev-demos](https://github.com/DataGobes/jev-demos)** — 五个演示：Cringe-o-Meter 用八个并行判断给 LinkedIn 草稿打分；semsql 把 jev_noul、jev_choice、jev_score 做成 DuckDB 的 SQL 函数；VISUALIZE 让 Jev 判断哪种图表能回答问题；用英语句子写的 dbt 测试；以及在 Databricks 上的同类做法。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · DataGobes · `Py` · `noul` · `choice` · `score` · 调用点 [`02-semsql/src/semsql/backend.py`](https://github.com/DataGobes/jev-demos/blob/HEAD/02-semsql/src/semsql/backend.py)，2026-11-14 模型阅读</sub>

- **[jev-dev-harness](https://github.com/jev-merge-queue-lab/jev-dev-harness)** — 一个把 Jev 接入编程代理工作流的开发者工具集：其工具守卫询问一条 shell 命令属于哪一类、是否需要人工确认以及破坏性有多大，其他模块还负责为上下文排序和审查补丁。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · celolopes · `TS` · `choice` · `noul` · `score` · 调用点 [`src/tool-guard/evaluator.ts`](https://github.com/jev-merge-queue-lab/jev-dev-harness/blob/HEAD/src/tool-guard/evaluator.ts)，2026-12-06 模型阅读</sub>

- **[jev-enhanced-plugin](https://github.com/JiaWeiXie/decision-enhanced-plugin)** — 一个适用于 Codex、Claude Code 和 Oh My Pi 的智能体插件，含七个技能，每个都是代码审查、润色等现有技能再加一个来自 Jev 的类型化判断。判断仅供参考，从不批准改动或删除发现。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · JiaWeiXie · `JS` · `noul` · `choice` · `score` · 调用点 [`src/jev.mjs`](https://github.com/JiaWeiXie/decision-enhanced-plugin/blob/HEAD/src/jev.mjs)，2026-12-14 模型阅读</sub>

- **[jev-enterprise-decision-fabric](https://github.com/ghubnab99/jev-enterprise-decision-fabric)** — 让大量语义决策走同一条经过验证的路径的架构，附带标注数据集。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ghubnab99 · `C#` · 调用点 [`src/DecisionFabric.TypeSafe/TypeSafeClientOptions.cs`](https://github.com/ghubnab99/jev-enterprise-decision-fabric/blob/HEAD/src/DecisionFabric.TypeSafe/TypeSafeClientOptions.cs)，2026-09-22 阅读</sub>

- **[jev-exploration](https://github.com/SamuelSacco/jev-exploration)** — Jev 探索性合集：宣称核查、实时演示与可运行代码。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · samuelsacco · `Py` · 调用点 [`jevlab/client.py`](https://github.com/SamuelSacco/jev-exploration/blob/HEAD/jevlab/client.py)，2026-09-22 阅读</sub>

- **[jev-for-engineers](https://github.com/Foadsf/jev-for-engineers)** — 八个最小可运行示例：把 Jev 用在机械与电气工程场景。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · foadsf · `Py` · 调用点 [`jev.py`](https://github.com/Foadsf/jev-for-engineers/blob/HEAD/jev.py)，2026-09-22 阅读</sub>

- **[jev-gates](https://github.com/rashedInt32/jev-gates)** — 给 Claude Code 的六道校准闸门：规则、范围、意图、完成度等。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · rashedint32 · `JS` · 调用点 [`lib/jev.mjs`](https://github.com/rashedInt32/jev-gates/blob/HEAD/lib/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-guard](https://github.com/muratcakmak/jev-guard)** — 为 Claude Code 提供概率评分的护栏：拒绝违反规则的修改和未经要求的部署，并把文档路由到合适的位置。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · muratcakmak · `TS` · 调用点 [`scripts/jev-lint.ts`](https://github.com/muratcakmak/jev-guard/blob/HEAD/scripts/jev-lint.ts)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-guardrails](https://github.com/deepansh-saxena/jev-guardrails)** — 一个模拟运营商客服智能体，用同样的 25 条规则和阈值把护栏做了两遍（LLM 评判和 Jev），再在 51 个带标注的案例上对比。Jev 在一次请求中为每条规则回答一个 noul，用 choice 判断范围和受理部门，并对每次工具调用给出允许、确认或拦截。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · deepansh-saxena · `Py` · `noul` · `choice` · 调用点 [`tlife_agent/guardrails/backends/jev_backend.py`](https://github.com/deepansh-saxena/jev-guardrails/blob/HEAD/tlife_agent/guardrails/backends/jev_backend.py)，2026-11-19 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-ios-bridge](https://github.com/hugues-vnsgn/jev-ios-bridge)** — Claude Code 插件和 MCP 服务器，用脚本检查 iOS 和 Android 应用：在每个检查点，它把屏幕文字发给 Jev，对每条断言（例如“订单总额显示为 5 美元”）问一个 noul，这样保存的脚本无需 Claude 参与即可重跑。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hugues-vnsgn · `TS` · `noul` · 调用点 [`src/scripted/jev.ts`](https://github.com/hugues-vnsgn/jev-ios-bridge/blob/HEAD/src/scripted/jev.ts)，2026-11-16 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-judge](https://github.com/00200200/jev-judge)** — 一个针对已录制 LLM 输出的测试运行器：你用 YAML 为每条输出写断言，jev-judge 请 Jev 判定，结果可导出用于本地开发或 CI。离线 mock 让你无需密钥就能试用流程。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 00200200 · `Py` · 调用点 [`jev_judge/client.py`](https://github.com/00200200/jev-judge/blob/HEAD/jev_judge/client.py)，2026-12-14 模型阅读</sub>

- **[jev-labs](https://github.com/copyleftdev/jev-labs)** — 绝不自信地犯错：围绕 Jev 的 TLA+ 验证共识内核。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · copyleftdev · `Py` · 调用点 [`consensus/rust/consensus-kernel/src/jev.rs`](https://github.com/copyleftdev/jev-labs/blob/HEAD/consensus/rust/consensus-kernel/src/jev.rs)，2026-09-22 阅读</sub>

- **[jev-lm](https://github.com/y0usaf/jev-lm)** — 输出层就是 Jev 的词级语言模型：n-gram 起草，Noul 做分块校验。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · y0usaf · `TS` · 调用点 [`python/jev_lm/api.py`](https://github.com/y0usaf/jev-lm/blob/HEAD/python/jev_lm/api.py)，2026-09-22 阅读</sub>

- **[jev-max](https://github.com/saloni-garg/jev-max)** — 浏览器智能体：每一步用一次 Jev 请求选出操作（choice），并在同一次调用中为每种可能的操作从元素表中选出目标，元素表可深入 shadow root 和 iframe。智能体停止前，另用一个 Jev noul 确认目标已经达成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · saloni-garg · `Py` · `choice` · `noul` · 调用点 [`jev_max/model.py`](https://github.com/saloni-garg/jev-max/blob/HEAD/jev_max/model.py)，2026-11-20 模型阅读</sub>

- **[jev-no-bullshit](https://github.com/greghavens/jev-no-bullshit)** — 一个适用于 Claude Code、Codex 等编程助手的钩子：对照助手实际做过的事检查每份最终总结，就未经验证的说法、含糊措辞和避重就轻向 Jev 提是非题；若有一项成立，就让助手回去如实说明它做了什么。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · greghavens · `Py` · `noul` · 调用点 [`jev-no-bullshit`](https://github.com/greghavens/jev-no-bullshit/blob/HEAD/jev-no-bullshit)，2026-12-25 模型阅读</sub>

- **[jev-oas-sentinel](https://github.com/ShuhanSun/jev-oas-sentinel)** — 用确定性检查加 Jev 语义判断，揪出藏在 OpenAPI 描述文字里的破坏性变更。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · shuhansun · `Py` · 调用点 [`src/jev_oas_sentinel/jev.py`](https://github.com/ShuhanSun/jev-oas-sentinel/blob/HEAD/src/jev_oas_sentinel/jev.py)，2026-09-22 阅读</sub>

- **[jev-pr-judge](https://github.com/juanegido/jev-pr-judge)** — 用 TypeSafe System One（Jev）为拉取请求给出类型化结论：一次并行调用，策略写在代码里，可作为 GitHub Action 使用。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · juanegido · `TS` · 调用点 [`dist/action/index.js`](https://github.com/juanegido/jev-pr-judge/blob/HEAD/dist/action/index.js)，2026-09-24 阅读</sub>

- **[jev-preflight](https://github.com/muse0509/jev-preflight)** — 给 Claude Code 的有界 Jev 风险检查：八个风险维度、一次请求。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · muse0509 · `Go` · 调用点 [`internal/jev/client.go`](https://github.com/muse0509/jev-preflight/blob/HEAD/internal/jev/client.go)，2026-09-22 阅读</sub>

- **[jev-reasoning-navigator](https://github.com/AndreuVM/praxeon)** — JEV 推理导航器：面向自主 LLM 智能体的认知监督、防止循环与反幻觉引擎。 <sub>(机翻)</sub>
  <sub>`开源项目` · andreuvm · `Py` · 调用点 [`praxeon/core/typesafe_client.py`](https://github.com/AndreuVM/praxeon/blob/HEAD/praxeon/core/typesafe_client.py)，2026-09-24 阅读</sub>

- **[jev-resume-analyzer](https://github.com/awun8191/jev-resume-analyzer)** — 用 Jev、React 与 FastAPI 做简历诊断与岗位匹配。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · awun8191 · `Py` · 调用点 [`backend/app/gateways/typesafe.py`](https://github.com/awun8191/jev-resume-analyzer/blob/HEAD/backend/app/gateways/typesafe.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-review](https://github.com/thiago-ss/jev-review)** — 由 Jev 自主完成的拉取请求审查：带类型的决策、校准后的批准关卡，以及升级给可信负责人的机制。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · thiago-ss · `Py` · 调用点 [`jev_review/provider.py`](https://github.com/thiago-ss/jev-review/blob/HEAD/jev_review/provider.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-review (cntryl)](https://github.com/cntryl/jev-review)** — 一个本地命令行工具，用 Jev 进行类型化评审，涵盖代码、找 bug、性能优化、文档和 GitHub issue：每种模式都向 Jev 提固定的是非、选择和打分问题（例如测试强度、失败原子性），并把待办分诊批量归入 P0 至 P3 并打标签。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cntryl · `TS` · `noul` · `choice` · `score` · 调用点 [`src/jev.ts`](https://github.com/cntryl/jev-review/blob/HEAD/src/jev.ts)，2026-12-16 模型阅读</sub>

- **[jev-review-action](https://github.com/fatwang2/jev-review-action)** — 可配置的 GitHub 提交审查与 PR 分类，不使用任何文本生成模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fatwang2 · `JS` · 调用点 [`src/jev.mjs`](https://github.com/fatwang2/jev-review-action/blob/HEAD/src/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-rust-review](https://github.com/kindintelligence/jev-rust-review)** — 给 Claude Code 与编程智能体的 Rust 感知代码审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kindintelligence · `Rs` · 调用点 [`src/jev.rs`](https://github.com/kindintelligence/jev-rust-review/blob/HEAD/src/jev.rs)，2026-09-22 阅读</sub>

- **[jev-shadcn-lint-eval](https://github.com/blas0/jev-shadcn-lint-eval)** — 给某 lint 工具做的二次评估：用 Jev 评判 linter 的判断。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · blas0 · `JS` · 调用点 [`run-rule-cases.mjs`](https://github.com/blas0/jev-shadcn-lint-eval/blob/HEAD/run-rule-cases.mjs)，2026-09-22 阅读</sub>

- **[jev-suite](https://github.com/klauswg/jev-suite)** — 基于 Jev（TypeSafe System One）的四个决策质量工具：Jev 回答结构化问题，最终决定权留在确定性代码手里。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · klauswg · `Java` · 调用点 [`jev-fidelity/src/main/java/com/jevsuite/fidelity/eval/EvalRunner.java`](https://github.com/klauswg/jev-suite/blob/HEAD/jev-fidelity/src/main/java/com/jevsuite/fidelity/eval/EvalRunner.java)，2026-09-24 阅读</sub>

- **[jev-test](https://github.com/mity-prodgen/jev-test)** — 三篇 Jev 测评文章背后的测试工具：检验 Jev 的置信度是否有意义；让 Jev 判断某个论断是否有来源段落支持，并与大模型评判对比；以及把 Jev 用在 RAG 里做重排序，包括某个片段自身的文字能否改变它的排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · mity-prodgen · `Py` · `choice` · `score` · `noul` · 调用点 [`jev_harness/client.py`](https://github.com/mity-prodgen/jev-test/blob/HEAD/jev_harness/client.py)，2026-11-11 模型阅读</sub>

- **[jev-the-janitor](https://github.com/kylehovance-ai/jev-the-janitor)** — 由 Jev 驱动的 Markdown 知识库清洁工：Jev 对每篇笔记投票，你的代码负责归档。 <sub>(机翻)</sub>
  <sub>`开源项目` · kylehovance-ai · `Py` · 调用点 [`janitor/client.py`](https://github.com/kylehovance-ai/jev-the-janitor/blob/HEAD/janitor/client.py)，2026-09-22 阅读</sub>

- **[jev-toolkit](https://github.com/jbt95/jev-toolkit)** — 一个小型 stdio MCP 服务器，提供三个 Jev 工具：typesafe_ask 做结构化判断，typesafe_rank 按相关性为给定候选排序，typesafe_verify 依据给定证据核对论断，均以是非题、选择题或评分题发送，并记录在本地日志中。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jbt95 · `TS` · `noul` · `choice` · `score` · 调用点 [`src/core/sdk-client.ts`](https://github.com/jbt95/jev-toolkit/blob/HEAD/src/core/sdk-client.ts)，2026-12-06 模型阅读</sub>

- **[jev-toolkit (Wrenik)](https://github.com/Wrenik/jev-toolkit)** — 一个把 Jev 放在生成式 LLM 旁边的学习项目：LLM 负责写，Jev 就其输出回答带概率的是非题、单选题和评分题，再由代码据此行动，另附一个问 Jev 某项任务需要哪个模型的 Claude Code 插件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Wrenik · `Py` · `noul` · `choice` · `score` · 调用点 [`src/jev_core/jev.py`](https://github.com/Wrenik/jev-toolkit/blob/HEAD/src/jev_core/jev.py)，2026-12-08 模型阅读 · ⚠ `已归档`</sub>

- **[jev-verify](https://github.com/StillOSdev/jev-verify)** — 检查一份公开的 Jev 输出是否真的由 Jev 产生，并标记可疑的发布内容。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · stillmarcus24 · `JS` · 调用点 [`scripts/live_confirm.cjs`](https://github.com/StillOSdev/jev-verify/blob/HEAD/scripts/live_confirm.cjs)，2026-09-24 阅读</sub>

- **[jevarena](https://github.com/chenmingtang830/jevarena)** — 开源的自带 key 竞技场，用来评测 Jev 与其他 AI 裁判：找出失败案例，比较质量、成本与延迟。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · chenmingtang830 · `TS` · 调用点 [`jevjudge/providers.py`](https://github.com/chenmingtang830/jevarena/blob/HEAD/jevjudge/providers.py)，2026-09-24 阅读</sub>

- **[jevcheck](https://github.com/sathariels/jevcheck)** — 针对 Jev 模型升级的回归测试：合约固定基线模型、样例和期望答案，jevcheck 用候选模型跑一遍，报告答案翻转和置信度下降并给出精确差异，遇到破坏性变化就让构建失败。录制的答案可以在 CI 中无密钥回放。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sathariels · `Py` · `choice` · `noul` · `score` · 调用点 [`src/jevcheck/client.py`](https://github.com/sathariels/jevcheck/blob/HEAD/src/jevcheck/client.py)，2026-11-22 模型阅读</sub>

- **[Jevest](https://github.com/t7ncke/Jevest)** — 用于审查 pull request 的 GitHub Action：claude -p 智能体找问题，验证器尝试反驳；Jev 负责分拣 pull request，决定每条发现是直接发布还是改成向作者提问，并挑选标签。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · t7ncke · `TS` · `choice` · `noul` · `score` · 调用点 [`src/adapters/typesafe-decision-adapter.ts`](https://github.com/t7ncke/Jevest/blob/HEAD/src/adapters/typesafe-decision-adapter.ts)，2026-11-14 模型阅读 · ⚠ `需第三方密钥` `厂商自报数据`</sub>

- **[JevGAG · DDAG](https://github.com/j1s4nn/JevGAG)** — 关于因果视频生成中自适应时间粒度的研究：Jev 充当设备外的预言者，提示生成器何时需要逐帧精细计算；在所引的评审实验中，它针对抽取的帧回答 noul：是否有可见的不连续、动作是否物理上合理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · j1s4nn · `Py` · `noul` · 调用点 [`ddag/experiments/10_jev_critic/jcd.py`](https://github.com/j1s4nn/JevGAG/blob/HEAD/ddag/experiments/10_jev_critic/jcd.py)，2026-11-25 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevgate](https://github.com/Tech-Byte-Frontier/jevgate)** — 面向 CI 与编码智能体的代码审查关卡：就函数、文件、测试与依赖向 TypeSafe Jev 提出小而具体的类型化问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tech-byte-frontier · `Rs` · 调用点 [`src/provider.rs`](https://github.com/Tech-Byte-Frontier/jevgate/blob/HEAD/src/provider.rs)，2026-09-24 阅读</sub>

- **[jevguard](https://github.com/Jhonnyr97/JevGuard)** — Claude Code 与 Codex CLI 插件：用 System One 判断校验智能体是否遵守项目规则。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jhonnyr97 · `TS` · 调用点 [`dist/bin/jevguard-hook.js`](https://github.com/Jhonnyr97/JevGuard/blob/HEAD/dist/bin/jevguard-hook.js)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[JevGuard MCP](https://github.com/seb4ez/jevguard-mcp)** — 一个零依赖的 MCP 服务器，为智能体提供默认由 Jev 支持的决策工具：判断一条 shell 命令可以自主运行、需要人工批准还是必须拒绝，检查代码补丁，并用决策缓存和概率校准来评估调用方自己的问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · seb4ez · `Py` · 调用点 [`jevguard_mcp/tools.py`](https://github.com/seb4ez/jevguard-mcp/blob/HEAD/jevguard_mcp/tools.py)，2026-12-26 模型阅读</sub>

- **[jevibe-check](https://github.com/sriganesh/jevibe-check)** — 给 Bluesky 帖子与草稿做实时语气标注。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sriganesh · `JS` · 调用点 [`extension/background.js`](https://github.com/sriganesh/jevibe-check/blob/HEAD/extension/background.js)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jevkit](https://github.com/ariel-frischer/jevkit)** — 用 Rust 写的快速 CLI：类型化决策，付费之前先离线 lint。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ariel-frischer · `Rs` · 调用点 [`src/auth.rs`](https://github.com/ariel-frischer/jevkit/blob/HEAD/src/auth.rs)，2026-09-22 阅读</sub>

- **[jevkit](https://github.com/bragamat/jevkit)** — 把 Jev 放进编码智能体工具箱的命令行工具：find 按问题给文件各行排序，check 检验源码是否支持某个说法，triage 对大量条目提相同问题，decide、yesno 和 score 则根据风险返回裁决（执行、确认或换个问法）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bragamat · `Go` · `choice` · `noul` · `score` · 调用点 [`internal/typesafe/client.go`](https://github.com/bragamat/jevkit/blob/HEAD/internal/typesafe/client.go)，2026-11-18 模型阅读 · ⚠ `实测后未采用`</sub>

- **[jevmate](https://github.com/GastonGelhorn/jevmate)** — 一个命令行工具、MCP 服务器兼 Claude Code 和 Codex 插件，让 Jev 先替编码代理做重复性的判断：它为文件、测试和 diff 片段排序，其钩子会问某条命令是否具有破坏性、抓取到的内容里是否藏有针对 AI 的指令，只把不确定的区间留给代理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · GastonGelhorn · `Py` · `noul` · `score` · 调用点 [`jev/hooks.py`](https://github.com/GastonGelhorn/jevmate/blob/HEAD/jev/hooks.py)，2026-12-02 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevmcp](https://github.com/eaisdevelopment/jevmcp)** — 一个面向 Claude Code 和 Codex 的插件，把 Jev 用作贯穿软件生命周期的日常工具：对照规格和规则检查代码、核查文档中的陈述并分诊 CI 失败，在几秒内筛查每一项，让智能体只把精力花在 Jev 标记出的项目上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · eaisdevelopment · `Py` · `choice` · `score` · `noul` · 调用点 [`plugins/jevmcp/scripts/spec_drift.py`](https://github.com/eaisdevelopment/jevmcp/blob/HEAD/plugins/jevmcp/scripts/spec_drift.py)，2026-12-29 模型阅读</sub>

- **[JevRAG](https://github.com/ajanm007/jevrag)** — Python 库：把 RAG 里的五个判断变成由 Jev 回答的 noul：已有证据是否足够、可以停止检索，块该在哪里切分，哪些段落值得放进上下文，答案是否有依据，缓存的答案能否安全复用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ajanm007 · `Py` · `noul` · 调用点 [`jevrag/decision.py`](https://github.com/ajanm007/jevrag/blob/HEAD/jevrag/decision.py)，2026-11-10 模型阅读</sub>

- **[Jevris](https://github.com/CryptVenture/Jevris)** — 一个运行在 Claude Code、Codex、Kilo、OpenCode 或 Antigravity 旁边的本地决策控制面：规则、预算、权限和验证都留在它自己的代码中，只向 Jev 提有界问题，例如从一组中选一个、打分或回答都不是。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · CryptVenture · `TS` · `choice` · `score` · `noul` · 调用点 [`packages/provider-typesafe/src/native-transport.ts`](https://github.com/CryptVenture/Jevris/blob/HEAD/packages/provider-typesafe/src/native-transport.ts)，2026-12-23 模型阅读</sub>

- **[jevsume](https://github.com/unownone/jevsume)** — 由 Jev 驱动的 ATS 友好简历评审。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · unownone · `TS` · 调用点 [`packages/jev/http.ts`](https://github.com/unownone/jevsume/blob/HEAD/packages/jev/http.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[JevTest](https://github.com/CorieW/JevTest)** — 用 Jev 做有边界的探索式浏览器测试，配合确定性断言和可回放的证据。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · coriew · `TS` · 调用点 [`src/jev.ts`](https://github.com/CorieW/JevTest/blob/HEAD/src/jev.ts)，2026-09-24 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jevtest](https://github.com/realZachi/jevtest)** — 面向 Vitest 与 Jest 的语义测试匹配器，由 TypeSafe Jev 模型驱动。用自然语言写期望。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · realzachi · `TS` · 调用点 [`packages/jevtest/src/types.ts`](https://github.com/realZachi/jevtest/blob/HEAD/packages/jevtest/src/types.ts)，2026-09-24 阅读</sub>

- **[jevvium](https://github.com/AndresCarreonDiaz/jevvium)** — 把用平实语言写的测试计划变成 Appium 测试：每一步由 Jev 从屏幕控件中挑选下一次点击、输入或滚动，决定每个输入框填什么，并判断目标是否已达成，探索出的路径随后生成测试。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · AndresCarreonDiaz · `TS` · `choice` · `noul` · 调用点 [`src/providers/jev.ts`](https://github.com/AndresCarreonDiaz/jevvium/blob/HEAD/src/providers/jev.ts)，2026-12-08 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jod](https://github.com/mateonunez/jod)** — 构建在 Jev 之上的语义 schema：先在本地校验状态，再投影出类型化答案。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mateonunez · `TS` · 调用点 [`e2e/support.ts`](https://github.com/mateonunez/jod/blob/HEAD/e2e/support.ts)，2026-09-22 阅读</sub>

- **[Juger vite, bloquer juste](https://github.com/lorenzorama/juger-vite-bloquer-juste)** — 一场演讲（IndabaX Madagascar 2026）的演示代码，展示一个遭受提示注入的邮件智能体：Jev 的 noul 把对 AI 下指令的来信隔离，并拦下偏离用户请求或泄露机密的草稿；影子配置只观察不拦截，每次运行再由 Jev 的 score 对照标准集打分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lorenzorama · `Py` · `noul` · 调用点 [`backend/app/guard.py`](https://github.com/lorenzorama/juger-vite-bloquer-juste/blob/HEAD/backend/app/guard.py)，2026-11-24 模型阅读</sub>

- **[kblam](https://github.com/hungryboygeorge/kblam)** — 并非 Jev：一个扁平文件知识库，防止大模型智能体存入与已有发现重复或相互覆盖的发现。每条新发现都以 Jev 的请求格式与最相似的几条比较（一个关系 choice 和一个修订 noul），默认发给 OpenRouter 上 Liquid 的决策模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · hungryboygeorge · `Py` · `choice` · `noul` · 引用文件 [`src/kblam/decider.py`](https://github.com/hungryboygeorge/kblam/blob/HEAD/src/kblam/decider.py)，2026-12-31 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Leash](https://github.com/CMaintz/leash)** — 对照项目 CLAUDE.md 或 AGENTS.md 中无法用 linter 检查的规则评判编程智能体的每一轮：由 Jev 回答每条规则是否被违反，Leash 告诉智能体具体违反了哪条规则，让它先改正再继续；确定性检查优先，并带有棘轮机制。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · CMaintz · `TS` · `choice` · `score` · `noul` · 调用点 [`src/provider.ts`](https://github.com/CMaintz/leash/blob/HEAD/src/provider.ts)，2026-12-27 模型阅读</sub>

- **[LGTM](https://github.com/Temikus/lgtm)** — 一个用 Jev 给 pull request 打分的 CLI 和 GitHub Action：它就 PR 提类型化问题，例如 diff 是否与描述一致、是否超出范围、有无恶意和安全错误、是否有测试，再把答案变成结论，不写评论也不合并。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · Temikus · `Go` · `noul` · `score` · `choice` · 调用点 [`internal/jev/client.go`](https://github.com/Temikus/lgtm/blob/HEAD/internal/jev/client.go)，2026-12-12 模型阅读</sub>

- **[limpet](https://github.com/noplan-inc/limpet)** — 一个 Stop 钩子，阻止编程智能体过早收工 —— 用大白话写规则，由 Jev 裁定。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · noplan-inc · `Py` · 调用点 [`limpet.py`](https://github.com/noplan-inc/limpet/blob/HEAD/limpet.py)，2026-09-22 阅读</sub>

- **[Lisa](https://github.com/turenlabs/lisa)** — 一个用 Jev 审查每个 pull request 的 GitHub Action，发现问题就让检查失败：它就 diff 的每一部分提是非题，例如是否加入了密钥、安全漏洞、提示注入或不必要的复杂度，另可选一个许可证选择题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · turenlabs · `Py` · `noul` · `choice` · 调用点 [`lisa/api.py`](https://github.com/turenlabs/lisa/blob/HEAD/lisa/api.py)，2026-12-09 模型阅读</sub>

- **[lossless-rewrite](https://github.com/dttfrancesco/lossless-rewrite)** — AI 文本改写与文档摘要，由 Jev 检查是否遗漏了观点并自动修复。提供本地编辑器。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dttfrancesco · `TS` · 调用点 [`lib/decision/client.ts`](https://github.com/dttfrancesco/lossless-rewrite/blob/HEAD/lib/decision/client.ts)，2026-09-24 阅读</sub>

- **[Moongate](https://github.com/brickfrog/moongate)** — 在真实的 Git 改动上测试代码审查策略：由你决定审查者应看到什么、每项改动如何处理，Moongate 回放录制好的 Jev 答案，展示拟议策略会拦下或打断什么，因此测试可在 CI 中无密钥运行；实时审查仅作参考。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · brickfrog · 调用点 [`src/runner/jev.mbt`](https://github.com/brickfrog/moongate/blob/HEAD/src/runner/jev.mbt)，2026-12-28 模型阅读</sub>

- **[n8n-nodes-jev-classification](https://github.com/khmuhtadin/n8n-nodes-jev-classification)** — Jev 的 n8n 社区节点：带校准概率的文本分类、打分与检查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · khmuhtadin · `TS` · 调用点 [`nodes/JevClassification/JevClassification.node.ts`](https://github.com/khmuhtadin/n8n-nodes-jev-classification/blob/HEAD/nodes/JevClassification/JevClassification.node.ts)，2026-09-22 阅读</sub>

- **[omp-jevify](https://github.com/ericjuta/omp-jevify)** — Oh My Pi 插件，提供 jevify 技能和一个提取工具：先准备有出处的证据，再通过宿主的 judge_batch 让 Jev 判断反复出现的评分标准问题，例如改动的代码块是否符合声明的约定、审查发现是否与所引代码相符。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ericjuta · `Py` · 调用点 [`skills/jevify/jevify.py`](https://github.com/ericjuta/omp-jevify/blob/HEAD/skills/jevify/jevify.py)，2026-12-24 模型阅读</sub>

- **[omp-typesafe](https://github.com/siddicky/omp-typesafe)** — 为 omp 编码智能体提供的 TypeSafe AI（Jev）对抗式审查器与 typesafe_ask 工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · siddicky · `TS` · 调用点 [`src/client.ts`](https://github.com/siddicky/omp-typesafe/blob/HEAD/src/client.ts)，2026-09-24 阅读</sub>

- **[open-jev-approvals](https://github.com/alexj11324/open-jev-approvals)** — 给 Codex 与 Claude Code 的二值批准闸门：每次被拦截的工具调用都要审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · alexj11324 · `Go` · 引用文件 [`internal/jev/client.go`](https://github.com/alexj11324/open-jev-approvals/blob/HEAD/internal/jev/client.go)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[OpenClaw + Jev](https://github.com/Hyper-AI-Lab/openclaw-jev)** — 一个面向 OpenClaw 智能体的控制平面：Jev 把每条 Slack 消息路由到其所属的工作，Jev 不确定时交给 LLM 分析器，每次执行都作为持久的 Temporal 工作流运行，并在到达用户前由独立评估器审核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Hyper-AI-Lab · `Py` · `choice` · `score` · `noul` · 调用点 [`app/decisions/jev.py`](https://github.com/Hyper-AI-Lab/openclaw-jev/blob/HEAD/app/decisions/jev.py)，2027-01-01 模型阅读</sub>

- **[openclaw-typesafe-ai](https://github.com/Olli0103/openclaw-typesafe-ai)** — 给 OpenClaw 的可选类型化 Jev 决策，带 SecretRef 凭据与严格的 API 校验。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · olli0103 · `TS` · 调用点 [`src/client.ts`](https://github.com/Olli0103/openclaw-typesafe-ai/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[openevals](https://github.com/memovai/openevals)** — 面向智能体的在线评估：用 Jev 问题给生产流量中的每条轨迹、每次工具调用或 LLM 步骤打分，例如这一步是否取得进展、是否偏离任务，并把分数写回 Langfuse。不确定的答案可交给 Claude 复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · memovai · `TS` · `noul` · `score` · `choice` · 调用点 [`src/eval/jev.ts`](https://github.com/memovai/openevals/blob/HEAD/src/eval/jev.ts)，2026-12-19 模型阅读</sub>

- **[pi-jev-code](https://github.com/KamilPostrozny/pi-jev-code)** — 单智能体的 Pi 编程协处理器，带 Jev 语义闸门与基线对比 diff 审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kamilpostrozny · `TS` · 调用点 [`src/index.ts`](https://github.com/KamilPostrozny/pi-jev-code/blob/HEAD/src/index.ts)，2026-09-22 阅读</sub>

- **[pi-jev-todo-audit](https://github.com/xz-dev/pi-jev-todo-audit)** — Pi 扩展，检查 rpiv-todo 看板是否与编码会话中可见的工作一致。它对每个任务提出 choice 问题，例如证据支持哪种状态变化、由哪条来源支撑，然后给出建议；它从不自己改动看板。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · xz-dev · `TS` · `choice` · 调用点 [`questions.ts`](https://github.com/xz-dev/pi-jev-todo-audit/blob/HEAD/questions.ts)，2026-11-17 模型阅读</sub>

- **[plan-anchor](https://github.com/randlee/plan-anchor)** — 一个适用于 Claude Code、Codex 和 Cursor 的技能：把你在规划时陈述的事实记录为编号锚点，转为类型化 Jev 问题，再让 Jev 据此检查计划、交付成果和需求记录，每条发现都会引用你的原话。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · randlee · `Py` · `choice` · 调用点 [`plugins/sc-plan-anchor/install/templates/skills/plan-anchoring/scripts/jev_judge.py.j2`](https://github.com/randlee/plan-anchor/blob/HEAD/plugins/sc-plan-anchor/install/templates/skills/plan-anchoring/scripts/jev_judge.py.j2)，2026-12-22 模型阅读</sub>

- **[playwright-jev](https://github.com/AdriaanVE/playwright-jev)** — @playwright/test 的附加组件：在测试套件原本要全部重跑或花一轮 LLM 的地方，向 Jev 提小的类型化问题：用 choice 判断失败的根因并据此重试和修复，用 score 裁剪快照、排列测试顺序，用 noul 核验步骤和断言，再用 choice 修复定位器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · AdriaanVE · `TS` · `choice` · `noul` · `score` · 调用点 [`src/providers/openrouter.ts`](https://github.com/AdriaanVE/playwright-jev/blob/HEAD/src/providers/openrouter.ts)，2026-11-23 模型阅读</sub>

- **[plotveil](https://github.com/Dearest/plotveil)** — YouTube 评论的安静剧透拦截器：每条评论一次类型化 Noul 决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dearest · `TS` · 调用点 [`scripts/evaluate-jev.ts`](https://github.com/Dearest/plotveil/blob/HEAD/scripts/evaluate-jev.ts)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[profanity-checker](https://github.com/4rays/profanity-checker)** — 用 Jev 检查脏话的 Cloudflare Worker。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 4rays · `TS` · 调用点 [`src/endpoints/profanityCheck.ts`](https://github.com/4rays/profanity-checker/blob/HEAD/src/endpoints/profanityCheck.ts)，2026-09-22 阅读</sub>

- **[pydantic-jev-examples](https://github.com/adtyavrdhn/pydantic-jev-examples)** — 用 Jev 增强 Pydantic AI 能力的小型可运行演示，每个一个文件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · adtyavrdhn · `Py` · 调用点 [`flappy_bird/jev_player.py`](https://github.com/adtyavrdhn/pydantic-jev-examples/blob/HEAD/flappy_bird/jev_player.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[pytest-jev](https://github.com/allebee/pytest-jev)** — 给 pytest 的语义断言：测试 LLM 应用输出的含义，由 Jev 判定。 <sub>(机翻)</sub>
  <sub>`插件` · allebee · `Py` · 调用点 [`src/pytest_jev/judge.py`](https://github.com/allebee/pytest-jev/blob/HEAD/src/pytest_jev/judge.py)，2026-09-22 阅读</sub>

- **[Qualixar Jev Decision Layer](https://github.com/qualixar/decision-layer)** — 插件加本地 MCP 服务器：让智能体每次把一个封闭问题交给 Jev，比如该用哪个工具、技能或格式，草稿是否符合要求，请求该归哪个团队，共 55 个配方；本地策略关卡检查每个类型化答案并记录凭据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · qualixar · `Py` · `choice` · `score` · `noul` · 调用点 [`plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py`](https://github.com/qualixar/decision-layer/blob/HEAD/plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py)，2026-11-10 模型阅读</sub>

- **[ReadyCode Reader](https://github.com/ReadycodeAI/readycode-reader)** — 一个 MCP 服务器，针对超大 PDF、Word 文件和电子表格回答问题，并给出带出处的段落。它就每个候选段落向 Jev 提是非题：是否切题、是否试图指挥 AI、段落之间是否矛盾、是否足以作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ReadycodeAI · `JS` · `noul` · 调用点 [`src/core.cjs`](https://github.com/ReadycodeAI/readycode-reader/blob/HEAD/src/core.cjs)，2026-12-15 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[reflex-computer-use](https://github.com/8itlab/reflex-computer-use)** — 面向编程智能体的计算机操作 MCP 服务器，支持 macOS、Windows 和远程 Windows：读取无障碍树，把小决定交给 Jev，例如某个目标指的是哪个元素（choice），屏幕上是否有某物、操作是否成功、是否加载完（noul），也可以看截图来判断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · 8itlab · `Py` · `choice` · `noul` · 调用点 [`reflexcu/core.py`](https://github.com/8itlab/reflex-computer-use/blob/HEAD/reflexcu/core.py)，2026-11-15 模型阅读</sub>

- **[Second Judge](https://github.com/xenstar/second-judge)** — 面向编程智能体的 MCP 服务器：12 个类型化工具向 Jev 提出 Choice、Score 和 Noul 问题，用于对照证据核查声明、在不可信内容进入上下文前进行筛查、审查 diff，并对完成声明设门；格式错误或低置信度的回答按失败关闭处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · xenstar · `TS` · `choice` · `score` · `noul` · 调用点 [`src/server.ts`](https://github.com/xenstar/second-judge/blob/HEAD/src/server.ts)，2026-12-16 模型阅读 · ⚠ `作者自荐`</sub>

- **[semantic-assert](https://github.com/mondaychen/semantic-assert)** — 用来断言“真实需求”的测试库。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · mondaychen · `TS` · 调用点 [`packages/semantic-assert-typesafe/src/client.ts`](https://github.com/mondaychen/semantic-assert/blob/HEAD/packages/semantic-assert-typesafe/src/client.ts)，2026-09-24 阅读</sub>

- **[semantic-lint](https://github.com/schalkneethling/semantic-lint)** — 一个针对 HTML 和代码的语义检查器原型：每条规则就候选位置向 Jev 提原子化的是非题和选择题，例如字段标签要求填自由文本、输入框却是数字类型，或链接文字是否说明了去向，并附概率报告问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · schalkneethling · `TS` · `noul` · `choice` · 调用点 [`src/engine/client.ts`](https://github.com/schalkneethling/semantic-lint/blob/HEAD/src/engine/client.ts)，2026-12-13 模型阅读</sub>

- **[stepwarden](https://github.com/getexcited/stepwarden)** — 智能体的每一次工具调用在执行前都过一遍检查的 Claude Code 插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · getexcited · `TS` · 调用点 [`lib/jev.ts`](https://github.com/getexcited/stepwarden/blob/HEAD/lib/jev.ts)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[system-one-playground](https://github.com/DonaldMurillo/system-one-playground)** — 可读的脚本、语义代码检查、一个 Go System One 客户端与配套 Studio。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · donaldmurillo · `Go` · 调用点 [`typesafe/client.go`](https://github.com/DonaldMurillo/system-one-playground/blob/HEAD/typesafe/client.go)，2026-09-22 阅读</sub>

- **[system-one-reviewer](https://github.com/equationalapplications/system-one-reviewer)** — 一个本地拉取请求审查工具：普通代码把 diff 切成代码块并聚类，由 Jev 用是非题、选择题和评分题逐个判断（是否有真问题、属于哪类、有多严重），再由代码把答案变成审查意见、合并风险，以及是否需要人来看。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · equationalapplications · `Py` · `noul` · `choice` · `score` · 调用点 [`system_one_reviewer.py`](https://github.com/equationalapplications/system-one-reviewer/blob/HEAD/system_one_reviewer.py)，2026-11-30 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Taifoon Jev](https://github.com/taifoon-io/jev)** — 核查 AI 智能体是否完成了它收费承接的工作：代码核对交付的事实，Jev 回答关于交付的四个封闭式问题，代码再把答案转为完成、拒绝或需要复核，并附上任何人都能重算的凭据以及将其记录上链的调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · taifoon-io · `TS` · `choice` · 调用点 [`src/ask.ts`](https://github.com/taifoon-io/jev/blob/HEAD/src/ask.ts)，2026-12-29 模型阅读</sub>

- **[tenbin](https://github.com/simota/tenbin)** — MCP server 兼 agent 技能：把一个判断分解成多个类型化问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · simota · `TS` · 调用点 [`skills/tenbin/scripts/evaluate.py`](https://github.com/simota/tenbin/blob/HEAD/skills/tenbin/scripts/evaluate.py)，2026-09-22 阅读</sub>

- **[tripwire](https://github.com/noelzappy/tripwire)** — 在用户看到之前先审判每一条 LLM 响应。提供 AI SDK middleware 与 OpenAI 兼容代理。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · noelzappy · `TS` · 调用点 [`src/judge/jev.ts`](https://github.com/noelzappy/tripwire/blob/HEAD/src/judge/jev.ts)，2026-09-22 阅读</sub>

- **[typesafe-ai-firewall](https://github.com/AnshChoudhary/typesafe-ai-firewall)** — 智能体工具调用执行前防火墙的影子模式验证 harness。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · anshchoudhary · `Py` · 调用点 [`firewall/judge.py`](https://github.com/AnshChoudhary/typesafe-ai-firewall/blob/HEAD/firewall/judge.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-as-a-judge](https://github.com/E-FL/typesafe-as-a-judge)** — 给 Codex 与 Claude Code 的非官方社区 MCP 插件，用 Jev 做有界路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · e-fl · `JS` · 调用点 [`server/judge.mjs`](https://github.com/E-FL/typesafe-as-a-judge/blob/HEAD/server/judge.mjs)，2026-09-22 阅读</sub>

- **[typesafe-jev-calibrate-for-code-review](https://github.com/Selmar/typesafe-jev-calibrate-for-code-review)** — 关于为代码审查校准 Jev 的研究。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · selmar · `Py` · 调用点 [`calibrate.py`](https://github.com/Selmar/typesafe-jev-calibrate-for-code-review/blob/HEAD/calibrate.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-migration-guard](https://github.com/opaielsheikh/typesafe-migration-guard)** — 由 Jev 驱动的数据库迁移安全自动审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · opaielsheikh · `TS` · 调用点 [`lib/typesafe.ts`](https://github.com/opaielsheikh/typesafe-migration-guard/blob/HEAD/lib/typesafe.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[typesafeai-review](https://github.com/rbalch/typesafeai-review)** — 用 Typesafe.AI 生成 diff 审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rbalch · `Py` · 调用点 [`src/typesafe_review/ask.py`](https://github.com/rbalch/typesafeai-review/blob/HEAD/src/typesafe_review/ask.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Umby's Jev Stack](https://github.com/Umbylicus/umby-jev-stack)** — 一组共十四项、通过 HTTP 调用 Jev 的代理技能：仓库和 diff 审查针对每类缺陷提独立的是非题，其他技能筛查密钥泄露、破坏性变更、危险命令和提示注入，分诊 issue，在浏览器中测试网站，以及挑选站内链接目标。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Umbylicus · `JS` · `noul` · `choice` · `score` · 调用点 [`skills/umby-jev-link/lib.mjs`](https://github.com/Umbylicus/umby-jev-stack/blob/HEAD/skills/umby-jev-link/lib.mjs)，2026-12-08 模型阅读</sub>

- **[utsuwa](https://github.com/3208noname-arch/utsuwa)** — 一个让在 Obsidian 笔记库中用 Markdown 定义性格的智能体常驻 Discord 闲聊的框架：由 Jev 决定是否回复、回复草稿是否自洽且值得发送，以及哪些约定已经兑现，LLM 只负责撰写文字。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 3208noname-arch · `Py` · `choice` · `noul` · 调用点 [`harness/api.py`](https://github.com/3208noname-arch/utsuwa/blob/HEAD/harness/api.py)，2026-12-28 模型阅读</sub>

- **[zod-jev](https://github.com/jomatsu/zod-jev)** — Zod 校验结构，Jev 校验含义：把 schema 上的语义检查（是否含个人数据、价格是否合理、类别是否匹配）一次性发给 Jev，得到的校准概率再转成 Zod 的校验问题。 <sub>(机翻)</sub>
  <sub>`SDK` · jomatsu · `TS` · 调用点 [`src/types.ts`](https://github.com/jomatsu/zod-jev/blob/HEAD/src/types.ts)，2026-09-24 阅读</sub>

- **[Testing TypeSafe Jev, Mistral and Gemini for local event validation](https://nearhere.events/blog/typesafe-jev-mistral-gemini-event-validation)** — 找到的唯一三方横评，每个模型分别调过提示词，且明确把范围限定在单一任务上、不做通用排名。
  <sub>`基准测试` · Near Here</sub>

- **[TypeSafe's Jev: Can decision models replace LLM judges?](https://arize.com/blog/typesafe-jev-llm-judge/)** — 汇总了目前已有的第三方评测，并讨论决策模型能在多大程度上顶替 LLM 评判者。
  <sub>`文章` · Laurie Voss</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
