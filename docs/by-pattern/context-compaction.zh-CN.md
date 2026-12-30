# 上下文压缩

<sub>[awesome-jev](../../README.zh-CN.md) · [English](context-compaction.md)</sub>

_判断哪些工具调用和结果仍然相关，从而丢弃过期上下文。_

这个决策的全部已收录例子 —— 共 83 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#上下文压缩)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=context-compaction&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#context-compaction)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#context-compaction)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 0 · 调用点 83 · 接口形态 0 · 仅示例 0 · 独立报告 2 · 负面结果 2 · 未引用文件 0。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

目录里没有归在这个模式下的 TypeSafe AI 官方材料。 <sub>(机翻)</sub>

## 本仓库的示例

本仓库没有这个模式的示例；已有的示例见 [`examples/`](../../examples/)。 <sub>(机翻)</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](../benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

- **[Hermes Agent: Jev compaction evaluation](https://github.com/NousResearch/hermes-agent)** — 把 Jev 压缩方案移植过来，与自家在用的摘要器对比实测，最后公开结论：不采用。
  <sub>`基准测试` · ★100k+ · `Py` · `noul` · 调用点 [`evals/compaction/jev_arm.py`](https://github.com/NousResearch/hermes-agent/blob/HEAD/evals/compaction/jev_arm.py)，2026-09-22 阅读 · 作者结论：不利（作者自述，未经本仓库复现）</sub>

- **[jcode: memory recall without embeddings](https://github.com/1jehuang/jcode)** — 把记忆召回的整套检索栈替换掉 —— 不用 embedding、不用 BM25、不用重排器 —— 改为对每条候选记忆批量问一个 Noul。
  <sub>`开源项目` · ★10k+ · `Rs` · `noul` · 调用点 [`crates/jcode-base/src/jev.rs`](https://github.com/1jehuang/jcode/blob/HEAD/crates/jcode-base/src/jev.rs)，2026-09-22 阅读</sub>

- **[fast-jev-compaction](https://github.com/tamaratran/fast-jev-compaction)** — 一个 Claude Code 插件，用逐条决策取代压缩式摘要：过期的工具调用被丢弃或截断，保留下来的全部逐字不变。
  <sub>`插件` · ★1k+ · tamaratran · `TS` · `noul` · 调用点 [`src/request.ts`](https://github.com/tamaratran/fast-jev-compaction/blob/HEAD/src/request.ts)，2026-09-22 阅读</sub>

- **[hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills)** — 九个 agent 技能加一个 CLI，覆盖模型路由、记忆过滤、对话轮保留、多选一技能选择和下一步动作决策。
  <sub>`插件` · ★1k+ · `Py` · `choice` · `score` · `noul` · 调用点 [`jevkit/client.py`](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py)，2026-09-22 阅读 · ⚠ `实测后未采用`</sub>

- **[jevgrep (dzhng)](https://github.com/dzhng/jevgrep)** — 一个命令行工具和 Agent 技能，用“这段代码做什么”来找代码：`jg "遥测事件是如何记录的？" ./repo` 让 Jev 在目录、文件和声明层面判断相关性，返回相关文件、阅读线索和原文摘录。作者报告在 10 个 SWE-bench 任务上同样解决 8 个，成本约低 30%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · dzhng · `TS` · `noul` · 调用点 [`packages/core/test-node/provider-protocol.mjs`](https://github.com/dzhng/jevgrep/blob/HEAD/packages/core/test-node/provider-protocol.mjs)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[compact-adviser](https://github.com/kunchenguid/compact-adviser)** — 只回答一个问题的插件：现在该不该 /compact。一次 Jev 请求问两个 choice（最近一段工作是否已完成；是亲手干活还是在协调他人），由代码合成一个分数，随着上下文变满，门槛从 0.90 放宽到 0.50。它给出提示；在 Pi 和 Claude Code 上若你开启，也可以自动压缩。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · kunchenguid · `TS` · 调用点 [`packages/claude-mod/lib/judge.ts`](https://github.com/kunchenguid/compact-adviser/blob/HEAD/packages/claude-mod/lib/judge.ts)，2026-09-22 阅读</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)** — DeepSeek Harness 插件，提供 12 项需手动开启的功能，用 Jev 作为判断模型：技能选择和 glob 结果排序（每个候选一个 `noul`）、完成度与目标检查、偏离提醒、插话路由、工具输出和测试日志过滤，以及对单个工作区操作的审批。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · luobosibing2 · `TS` · `noul` · 调用点 [`packages/jev/src/selection.ts`](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts)，2026-10-28 模型阅读</sub>

- **[jev-pruner](https://github.com/tamaratran/jev-pruner)** — 在模型看到之前先修剪冗长的 shell 输出，每个片段问一个 Noul。
  <sub>`插件` · ★100+ · tamaratran · `TS` · `noul` · 调用点 [`src/jev.ts`](https://github.com/tamaratran/jev-pruner/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[mu](https://github.com/qybaihe/mu)** — 基于 pi 的编程 Agent（命令行和桌面端），在 40 个决策点上问 Jev：工具输出的哪些片段进上下文、哪些过期的工具结果可以丢掉、被规则拦下的命令是不是用户要的、抓取的网页和 MCP 输出里有没有注入的指令。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · qybaihe · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/kyrn-judge/src/providers/typesafe.ts`](https://github.com/qybaihe/mu/blob/HEAD/packages/kyrn-judge/src/providers/typesafe.ts) · ⚠ `作者自荐`</sub>

- **[Quicksilver](https://github.com/UditAkhourii/quicksilver)** — 一个 Claude Code 技能，把“是否相关”的判断交给 Jev：对每个文件、每行日志或每张工单问一个 noul（例如“这些文件里哪些处理鉴权？”），并行询问并按概率排序，于是 Claude 拿到的是带置信度的候选清单，而不必通读全部内容。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · uditakhourii · `JS` · `noul` · 调用点 [`skills/quicksilver/scripts/qs.mjs`](https://github.com/UditAkhourii/quicksilver/blob/HEAD/skills/quicksilver/scripts/qs.mjs)，2026-10-24 模型阅读</sub>

- **[Winnow](https://github.com/GhalebDweikat/winnow)** — 给 Claude Code 做上下文垃圾回收。Read / Bash / Grep 吐一大堆时，Jev 先判断哪些真和当前任务有关。
  <sub>`插件` · ★100+ · `Py` · `noul` · 调用点 [`sidecar/src/winnow/judge.py`](https://github.com/GhalebDweikat/winnow/blob/HEAD/sidecar/src/winnow/judge.py)，2026-09-22 阅读</sub>

- **[claude-jev](https://github.com/0x7067/claude-jev)** — Claude Code 与 Pi 插件，把智能体的小判断交给 Jev：一次编辑是否违反 CLAUDE.md 中的规则（违反则拦下并给出 file:line 引用）、压缩时逐字保留哪些上下文块、为每个子智能体选模型档位并用 noul 检查其任务说明，以及为每条提示给出路由提示。所有钩子都失败即放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · 0x7067 · `Py` · 调用点 [`scripts/jev.py`](https://github.com/0x7067/claude-jev/blob/HEAD/scripts/jev.py)，2026-09-22 阅读</sub>

- **[dsh-jev-tools](https://github.com/HorusJiang/dsh-jev-tools)** — DeepSeek Harness 插件，在工具输出进入上下文之前先问 Jev：长篇读取或抓取结果里哪些段落相关（按排序保留，不卡阈值）；抓回的页面里有没有针对 AI 的指令（概率达到 0.75 时附提醒，内容原样保留）；推荐哪一个技能；以及每条“完成”声明有没有证据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · horusjiang · `TS` · 调用点 [`src/config.ts`](https://github.com/HorusJiang/dsh-jev-tools/blob/HEAD/src/config.ts)，2026-09-24 阅读</sub>

- **[DSPy System One agent patterns](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns)** — 一个分六步的 DSPy 教程，逐步搭出一个编程智能体：前沿模型在 dspy.RLM 沙箱里写代码，Jev 则通过 DSPy 的 TypeSafe LM 回答智能体的封闭式问题：命令能否直接运行、哪个工具合适、某段历史有多重要、某一步能否委托出去。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · cmpnd-ai · `Py` · `noul` · `choice` · `score` · 调用点 [`config.py`](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns/blob/HEAD/config.py)，2026-12-11 模型阅读 · ⚠ `无许可证`</sub>

- **[fast-compact](https://github.com/NodarDavituri/fast-compact)** — 大约一秒释放 Claude Code 上下文、又不做摘要的插件：对每条较早的长工具输出，Jev 用一个 noul 判断后续步骤是否还需要它，判为需要的保留原文，其余只留开头和结尾，全文另存到文件里供 Claude 读回。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · NodarDavituri · `TS` · `noul` · 调用点 [`src/jev.ts`](https://github.com/NodarDavituri/fast-compact/blob/HEAD/src/jev.ts)，2026-11-09 模型阅读</sub>

- **[fast-dev-compaction](https://github.com/leonaaardob/fast-dev-compaction)** — Codex 插件：在会话压缩前后，由 Jev 引导逐字恢复上下文。移植自 tamaratran/fast-jev-compaction，适配 Codex 的生命周期钩子。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · leonaaardob · `TS` · 调用点 [`src/request.ts`](https://github.com/leonaaardob/fast-dev-compaction/blob/HEAD/src/request.ts)，2026-09-24 阅读</sub>

- **[fast-jev-compaction-opencode](https://github.com/overbit/fast-jev-compaction-opencode)** — OpenCode V2 插件，以分类代替摘要来压缩上下文：它用 noul 问题询问 Jev，每个已完成的工具调用及其输出是否仍有用，保留有用的，丢弃可以重新读取或重新运行的；分类失败或节省太少时回退到 OpenCode 自带的压缩。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · overbit · `TS` · `noul` · 调用点 [`src/request.ts`](https://github.com/overbit/fast-jev-compaction-opencode/blob/HEAD/src/request.ts)，2026-11-06 模型阅读</sub>

- **[jev](https://github.com/BorisLeMeec/jev)** — 一个 Jev 的 Claude Code 插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · borislemeec · `Go` · 调用点 [`internal/typesafe/client.go`](https://github.com/BorisLeMeec/jev/blob/HEAD/internal/typesafe/client.go)，2026-09-22 阅读</sub>

- **[jev-compaction-plus](https://github.com/cth9191/jev-compaction-plus)** — 由 Jev 完成而非写摘要的 Claude Code 上下文压缩：对每个旧的工具结果，Jev 判断助手是否仍需要它的原文；保留的结果一字不改，丢弃的移入 Claude 可以回读的“抽屉”文件。它是 fast-jev-compaction 的分支，针对超大会话做了三处修复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · cth9191 · `TS` · `noul` · 调用点 [`hooks/fast-jev.ts`](https://github.com/cth9191/jev-compaction-plus/blob/HEAD/hooks/fast-jev.ts)，2026-10-31 模型阅读</sub>

- **[jev-rules](https://github.com/EliaAlberti/jev-rules)** — 由 Jev 挑出哪些规则适用于当前提示，让模型只看到相关的那些。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · eliaalberti · `JS` · 调用点 [`plugins/jev-rules/hooks/lib/jev.mjs`](https://github.com/EliaAlberti/jev-rules/blob/HEAD/plugins/jev-rules/hooks/lib/jev.mjs)，2026-09-22 阅读</sub>

- **[jev_project_context](https://github.com/poiuyjie/jev_project_context)** — 面向 AI 编程智能体的证据优先长期实验记忆技能，可选接入 Jev 决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · poiuyjie · `Py` · 调用点 [`scripts/jev_client.py`](https://github.com/poiuyjie/jev_project_context/blob/HEAD/scripts/jev_client.py)，2026-09-22 阅读</sub>

- **[lcc](https://github.com/lucasmartins-ai/lcc)** — 本地上下文编译器（lcc）：在提示上下文送达模型之前清洗、去重并压缩，并报告每一处改动。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · lucasmartins-ai · `Py` · 调用点 [`src/lcc/relevance/jev.py`](https://github.com/lucasmartins-ai/lcc/blob/HEAD/src/lcc/relevance/jev.py)，2026-09-24 阅读</sub>

- **[omp-jev-compaction](https://github.com/jerryfane/omp-jev-compaction)** — 给 omp 做的逐字保留式 Jev 打分上下文削减。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jerryfane · `TS` · 调用点 [`src/vendor/fast-jev/request.ts`](https://github.com/jerryfane/omp-jev-compaction/blob/HEAD/src/vendor/fast-jev/request.ts)，2026-09-22 阅读</sub>

- **[OpenCode plugin for decision models](https://github.com/atvari-eu/opencode-decisions)** — OpenCode 插件，由 Jev 筛查工具结果中的垃圾内容和提示注入、审查权限请求、为每一轮选择模型和推理强度、在上下文压缩时决定保留或丢弃工具调用、检查智能体是否过早停下，并按语义搜索代码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · atvari-eu · `TS` · `noul` · `choice` · `score` · 调用点 [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts)，2026-11-20 模型阅读</sub>

- **[optim-jev](https://github.com/Oqura-ai/optim-jev)** — Claude Code 插件（也支持 Codex），包含三个向 Jev 提问的工具：jev-compacter 在压缩上下文时判断哪些过期的工具调用和输出可以丢弃，jev-router 为每个子智能体选择模型和推理强度，jev-skills 为每条提示只发送一份简短且相关的技能列表，而不是整个目录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · Oqura-ai · `Py` · `noul` · 调用点 [`src/optim_jev/tools/jev_compacter/jev.py`](https://github.com/Oqura-ai/optim-jev/blob/HEAD/src/optim_jev/tools/jev_compacter/jev.py)，2026-10-30 模型阅读</sub>

- **[pi-fast-jev-compaction (joelhooks)](https://github.com/joelhooks/pi-fast-jev-compaction)** — 一个 Pi 扩展，在原样保留对话文本的同时清理过时的工具历史：对每个符合条件的工具调用，它向 Jev 提两道是非题（是否保留调用、是否保留结果），据此保留、截断或删除；不够时由 Pi 自带的摘要压缩接手。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · joelhooks · `TS` · `noul` · 调用点 [`src/core/request.ts`](https://github.com/joelhooks/pi-fast-jev-compaction/blob/HEAD/src/core/request.ts)，2026-12-05 模型阅读</sub>

- **[pi-jev](https://github.com/iefnaf/pi-jev)** — 由 Jev 驱动的 Pi 扩展套件：选择性上下文压缩与模型路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · iefnaf · `TS` · 调用点 [`src/vendor/fast-jev-compaction/request.ts`](https://github.com/iefnaf/pi-jev/blob/HEAD/src/vendor/fast-jev-compaction/request.ts)，2026-09-24 阅读</sub>

- **[pi-jev-context](https://github.com/Nyarlathoteppppp/pi-jev-context)** — 一个 Pi 扩展：感知新鲜度的读取去重、Jev 日志过滤，模型表现优先、省 token 其次。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · nyarlathoteppppp · `TS` · 调用点 [`bench/experimental/jev.ts`](https://github.com/Nyarlathoteppppp/pi-jev-context/blob/HEAD/bench/experimental/jev.ts)，2026-09-22 阅读</sub>

- **[pi-jewter](https://github.com/bobuk/pi-jewter)** — 一个 Pi 扩展，为智能体的每一步挑选模型：选中 jewter/auto 后，每一步之前它都会问 Jev 这是什么任务、需要多强的能力，再从你配置的模型中选一个并设定思考强度。它还提供可选的上下文压缩。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · bobuk · `TS` · `choice` · `score` · 调用点 [`src/jev/types.ts`](https://github.com/bobuk/pi-jewter/blob/HEAD/src/jev/types.ts)，2026-12-11 模型阅读</sub>

- **[save-token-jev-clean](https://github.com/IAmUnbounded/save-token-jev-clean)** — 为编码智能体提供可移植的、由 Jev 引导的上下文压缩：不让另一个 LLM 把旧上下文改写成有损摘要，而是由 Jev 判断哪些工具调用和结果仍然重要，用户与助手的文字保持原样。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · iamunbounded · `TS` · 调用点 [`src/cli.ts`](https://github.com/IAmUnbounded/save-token-jev-clean/blob/HEAD/src/cli.ts)，2026-09-24 阅读</sub>

- **[skimmer](https://github.com/dorkitude/skimmer)** — 把网页、文件和列表精简到只剩与目标相关部分的命令行工具：每个约 2,000 字符的片段或列表项向 Jev 提一个是非题——它对目标有没有帮助，只按原顺序返回保留的部分。可选的第二个问题会标出试图操纵读者的文本，但这只是过滤器，不是安全边界。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dorkitude · `Go` · `noul` · 调用点 [`internal/jev/client.go`](https://github.com/dorkitude/skimmer/blob/HEAD/internal/jev/client.go)，2026-10-31 模型阅读</sub>

- **[yoshi](https://github.com/compozy/yoshi)** — 给 Claude Code 和 Codex 做的上下文裁剪代理：由 Jev 判断哪些历史还需要 —— 实测而非宣称。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · compozy · `TS` · 调用点 [`benchmarks/jev-calibrate.ts`](https://github.com/compozy/yoshi/blob/HEAD/benchmarks/jev-calibrate.ts)，2026-09-22 阅读</sub>

- **[alphaoptimizer](https://github.com/alpha-tales/alphaoptimizer)** — 由 Jev 驱动的 Codex 输出优化，让庞大的工具结果保持简洁可用。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · alpha-tales · `TS` · 调用点 [`dist/src/providers/jev.js`](https://github.com/alpha-tales/alphaoptimizer/blob/HEAD/dist/src/providers/jev.js)，2026-09-22 阅读</sub>

- **[Astra + Jev](https://github.com/Oranquelui/astra-jev-harness)** — 面向 Codex Desktop、Codex CLI 和 Claude Code 的智能体技能和运行框架。编码模型写代码之前，它对每个候选文件向 Jev 提一个 noul（任务是否需要它），只保留有把握的“是”，任何回答不确定时就全部保留；它也用来筛选测试证据和长日志。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Oranquelui · `Go` · `noul` · 调用点 [`internal/harness/provider.go`](https://github.com/Oranquelui/astra-jev-harness/blob/HEAD/internal/harness/provider.go)，2026-11-17 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[cairn-jev-lab](https://github.com/Cairn-ink/cairn-jev-lab)** — 测试你的 AI 应该记住什么：实验性的、感知来源的记忆准入评估器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cairn-ink · `JS` · 调用点 [`src/jev.mjs`](https://github.com/Cairn-ink/cairn-jev-lab/blob/HEAD/src/jev.mjs)，2026-09-22 阅读</sub>

- **[claude-jev-advisor](https://github.com/delt96/claude-jev-advisor)** — 一组向 Jev 提是非题的 Claude Code 钩子：一个在对话很长且工作告一段落时，于回合结束建议 /compact 或 /clear；另一个在命令将删除无法恢复的真实文件之前先询问。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · delt96 · `TS` · `noul` · 调用点 [`src/jev.ts`](https://github.com/delt96/claude-jev-advisor/blob/HEAD/src/jev.ts)，2026-12-23 模型阅读</sub>

- **[Codex Decision](https://github.com/philippelhaus/codex-decision)** — 面向 Codex 的 VS Code 扩展：对长工具输出的每一行用一个 noul 问决策模型，这一行是否包含任务需要的发现，然后缩短输出并链接到原文。它的 MCP 工具还会给上下文候选打分、给测试失败分类、核对完成声明。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · philippelhaus · `Rs` · `noul` · `score` · `choice` · 调用点 [`rust/decision/src/provider.rs`](https://github.com/philippelhaus/codex-decision/blob/HEAD/rust/decision/src/provider.rs)，2026-11-21 模型阅读</sub>

- **[Codex Jev](https://github.com/Hyper-AI-Lab/codex-jev)** — 一个面向 Codex 的检索层（MCP 服务器）：先在本地找出候选的代码、测试、配置和日志片段，再可以就每个片段问 Jev 一个 noul（它是否是该查询的有用证据），并就每条给定要求各问一个，最后按相关性和覆盖面返回一组有上限、标明出处的证据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Hyper-AI-Lab · `JS` · `noul` · 调用点 [`src/investigator.mjs`](https://github.com/Hyper-AI-Lab/codex-jev/blob/HEAD/src/investigator.mjs)，2026-11-24 模型阅读</sub>

- **[deepseek-harness-jev-pre-compaction](https://github.com/wjw66/deepseek-harness-jev-pre-compaction)** — 给 DeepSeek Harness 的压缩前顾问，在标准压缩流程之前运行。 <sub>(机翻)</sub>
  <sub>`开源项目` · wjw66 · `TS` · 调用点 [`src/jev/protocol.ts`](https://github.com/wjw66/deepseek-harness-jev-pre-compaction/blob/HEAD/src/jev/protocol.ts)，2026-09-22 阅读</sub>

- **[dsh-jev-prune](https://github.com/yangyu666/dsh-jev-prune)** — 给 DeepSeek Harness 的 Jev 判定式上下文压缩：语义化的工具结果裁剪。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · yangyu666 · `JS` · 调用点 [`src/jev.js`](https://github.com/yangyu666/dsh-jev-prune/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[dsh-memory-hybrid](https://github.com/dolou12388/dsh-memory-hybrid)** — 一个为 DeepSeek Harness 提供长期记忆的插件，记忆有轻重、会遗忘、可复活：开启后，它会问 Jev 每条候选记忆属于哪一类、值不值得长期保留，再据此决定是否以及如何存储。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · dolou12388 · `JS` · `choice` · 调用点 [`plugin/src/pipeline/extract.js`](https://github.com/dolou12388/dsh-memory-hybrid/blob/HEAD/plugin/src/pipeline/extract.js)，2026-12-09 模型阅读</sub>

- **[dsh-plugin-jev-compaction](https://github.com/yytbit/dsh-plugin-jev-compaction)** — 面向 DeepSeek Harness 的上下文压缩：窗口将满时，Jev 给每条消息对当前任务的重要程度打分，插件保留重要消息、压缩其余消息，而不是先删最旧的。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · yytbit · `TS` · `score` · 调用点 [`src/jev.ts`](https://github.com/yytbit/dsh-plugin-jev-compaction/blob/HEAD/src/jev.ts)，2026-12-21 模型阅读</sub>

- **[fast-compaction-dsh](https://github.com/kolawong/fast-compaction-dsh)** — 给 DeepSeek Harness 的判定式上下文压缩，取代有损的 LLM 摘要。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kolawong · `TS` · 调用点 [`src/jev.ts`](https://github.com/kolawong/fast-compaction-dsh/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[fast-jev for OpenCode](https://github.com/nrdz-labs/fast-jev-opencode)** — 从每个发出的模型请求里修剪过时工具调用和大块结果的 OpenCode 插件：Jev 对每次调用回答两个 noul，即这次调用是否应保留、它的完整输出是否应保留，其余由代码删除或截断；已存的历史和 OpenCode 自己的压缩都不受影响。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · nrdz-labs · `TS` · `noul` · 调用点 [`jev.ts`](https://github.com/nrdz-labs/fast-jev-opencode/blob/HEAD/jev.ts)，2026-11-09 模型阅读</sub>

- **[genigrep](https://github.com/Cloudgeni-ai/genigrep)** — 面向编码智能体和人的代码搜索：ripgrep 根据问题和关键词找出候选文件，再由 Jev 用 noul 给文件排序并检查每段内容（是否相关、是否覆盖问题的这一部分），只输出能回答问题的段落。它有命令行、MCP 服务器、库和技能几种形式。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Cloudgeni-ai · `TS` · `noul` · 调用点 [`src/engine/client.ts`](https://github.com/Cloudgeni-ai/genigrep/blob/HEAD/src/engine/client.ts)，2026-11-18 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[grokbot-jev-skills](https://github.com/fal3/grokbot-jev-skills)** — 为 Grok Bot 及其他智能体准备的十个技能，通过 hermes-jev-skills 的 jev 命令行工具询问 Jev（安装脚本会固定其版本，并加上一层响应校验）：该读哪些搜索结果、如何整理邮箱或分诊客服消息、例行任务是否应唤醒用户，以及保留哪些对话轮次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · fal3 · `Py` · `sh` · 调用点 [`tools/jev_runtime.py`](https://github.com/fal3/grokbot-jev-skills/blob/HEAD/tools/jev_runtime.py)，2026-12-24 模型阅读</sub>

- **[herrscher-jev-compactor](https://github.com/Herrscherd/herrscher-jev-compactor)** — 一个压缩阶段：在会话后端总结对话之前，询问 Jev 助手仍需要哪些工具调用，并从历史中删去其余调用，其他内容原样保留，不写任何摘要。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Herrscherd · `Go` · `noul` · 调用点 [`client.go`](https://github.com/Herrscherd/herrscher-jev-compactor/blob/HEAD/client.go)，2026-12-29 模型阅读</sub>

- **[Jev by Example](https://github.com/ReallyArtificial/jev-by-example)** — 十个可运行的 JavaScript 智能体决策，一个文件一个：新记忆与旧记忆冲突时该改还是该留、工具返回 200 是否真的完成了任务、写入超时后该重试还是该对账、上下文分块在预算内如何取舍、压缩后的交接是否丢掉了某条禁令。Jev 只回答带类型的问题，阈值和最终提案由普通代码决定。
  <sub>`开源项目` · Really Artificial · `JS` · `choice` · `score` · `noul` · 调用点 [`src/client.mjs`](https://github.com/ReallyArtificial/jev-by-example/blob/HEAD/src/client.mjs)，2026-09-22 阅读 · ⚠ `疑似 AI 生成`</sub>

- **[Jev Codex Token Saver](https://github.com/jcressler/jev-codex-token-saver)** — Codex 插件：它的 MCP 服务器在本地搜索工作区或给大日志分组，然后对每段候选摘录问 Jev 一个 noul，判断其中是否有回答查询、满足每项需求的证据，只把选中的原文摘录返回给 Codex。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jcressler · `JS` · `noul` · 调用点 [`src/investigator.mjs`](https://github.com/jcressler/jev-codex-token-saver/blob/HEAD/src/investigator.mjs)，2026-11-10 模型阅读</sub>

- **[Jev Filter](https://github.com/apixly-ai/jev-filter)** — 一个面向代理工具结果的语义过滤器：它问 Jev 哪些搜索结果、代码符号和日志行与任务相关，只让精简的类型化证据进入代理上下文；对简短的浏览器或桌面目标，还问下一步该用哪个已观察到的控件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · apixly-ai · `Py` · `choice` · `noul` · 调用点 [`src/jev_context/provider.py`](https://github.com/apixly-ai/jev-filter/blob/HEAD/src/jev_context/provider.py)，2026-12-07 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[JEV Fuse](https://github.com/0xshikhar/jev-fuse)** — 位于编码智能体和决策模型之间的代理，把概率变成动作。Shell 命令先过禁止名单和允许名单；其余命令要回答四个 noul（是否毁掉数据或历史、泄露密钥、削弱安全），落在不确定区间的就去问用户。它的 MCP 工具还能做路由和上下文裁剪。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0xshikhar · `Py` · `noul` · `choice` · 调用点 [`src/jevfuse/provider/jev.py`](https://github.com/0xshikhar/jev-fuse/blob/HEAD/src/jevfuse/provider/jev.py)，2026-11-22 模型阅读</sub>

- **[JEV Research MCP](https://github.com/merth1470/jev-research-mcp)** — 自托管的 MCP 服务器，用于编码智能体的网络调研：先搜索，再对每条搜索结果向 Jev 提一个 noul 决定是否抓取，把页面解析成块后再逐块询问是否是有用的证据，最后在 token 预算内返回带来源的精简证据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · merth1470 · `Py` · `noul` · 调用点 [`src/jev_research_mcp/jev/http_provider.py`](https://github.com/merth1470/jev-research-mcp/blob/HEAD/src/jev_research_mcp/jev/http_provider.py)，2026-11-18 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[jev-claude-router](https://github.com/Flam1ngFir3ball/jev-claude-router)** — 一个 Claude Code 插件，为每个回合选择模型档位和推理力度：Jev 选出应处理该提示的档位，并评估需要多少思考，插件再结合上下文大小、置信度和价格核对答案，然后改写该回合的每个模型请求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Flam1ngFir3ball · `TS` · `choice` · `score` · 调用点 [`hooks/jev.ts`](https://github.com/Flam1ngFir3ball/jev-claude-router/blob/HEAD/hooks/jev.ts)，2026-11-29 模型阅读</sub>

- **[jev-compact](https://github.com/fatelei/jev-compact)** — 为 OpenAI Codex CLI 提供由 Jev 打分的上下文压缩——在压缩前为每个工具调用打分，并恢复关键内容。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · fatelei · `TS` · 调用点 [`plugins/jev-compact/dist/fast-jev.mjs`](https://github.com/fatelei/jev-compact/blob/HEAD/plugins/jev-compact/dist/fast-jev.mjs)，2026-09-24 阅读</sub>

- **[jev-compaction](https://github.com/picaye/jev-compaction)** — 从不做摘要的 Hermes 会话上下文压缩：每次工具调用都被打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · picaye · `JS` · 调用点 [`hermes-compact.mjs`](https://github.com/picaye/jev-compaction/blob/HEAD/hermes-compact.mjs)，2026-09-22 阅读</sub>

- **[jev-compaction](https://github.com/Waxmell114514/jev-compaction)** — 只能打分、不能写作的上下文压缩器——因此智能体的记忆里不可能出现对话记录中从未有过的事实。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · waxmell114514 · `Py` · 调用点 [`jevctx/jev.py`](https://github.com/Waxmell114514/jev-compaction/blob/HEAD/jevctx/jev.py)，2026-09-24 阅读</sub>

- **[jev-compactor](https://github.com/edwardyen724-g/jev-compactor)** — 不做摘要的智能体上下文压缩：Jev 判断每条消息与当前目标的相关性，无关消息被原样删除；同一次调用还会标记破坏性命令、数据外泄、反复空转和目标偏移。提供库、命令行和 MCP 服务器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · edwardyen724-g · `TS` · `noul` · `choice` · `score` · 调用点 [`packages/jev-compactor/src/jev.ts`](https://github.com/edwardyen724-g/jev-compactor/blob/HEAD/packages/jev-compactor/src/jev.ts)，2026-12-19 模型阅读</sub>

- **[jev-docs](https://github.com/chenrui333/jev-docs)** — 社区维护的 Jev／System One API、SDK 与智能体指南的变更史。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · chenrui333 · `Py` · 调用点 [`src/jev_docs/sync.py`](https://github.com/chenrui333/jev-docs/blob/HEAD/src/jev_docs/sync.py)，2026-09-22 阅读</sub>

- **[jev-hooks (nine Claude Code hooks)](https://github.com/austpryb/jev-hooks)** — 九个 Claude Code 钩子，向 Jev 提出有界问题：某条 shell 命令是否危险到需要询问、哪些提示和结论必须在压缩后保留，以及其他原本由框架自行信任的关卡。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · austpryb · `Py` · `choice` · `score` · `noul` · 调用点 [`lib/jev.py`](https://github.com/austpryb/jev-hooks/blob/HEAD/lib/jev.py)，2026-12-30 模型阅读</sub>

- **[jevbrief](https://github.com/Parthkomalwad/jevbrief)** — Python 库（PyPI 上名为 jevbrief）：把网页、日志等原始来源整理成给 Jev 的精简状态：规则保留要紧的事实，并为每一项删除记下原因，然后向 Jev 问一个类型化的问题，并保存可以重放的记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Parthkomalwad · `Py` · `choice` · `noul` · `score` · 调用点 [`jevbrief/jev.py`](https://github.com/Parthkomalwad/jevbrief/blob/HEAD/jevbrief/jev.py)，2026-11-10 模型阅读</sub>

- **[jevprune](https://github.com/ibrahemid/jevprune)** — 根据任务描述为编码智能体过滤命令输出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ibrahemid · `TS` · 调用点 [`src/typesafe-client.ts`](https://github.com/ibrahemid/jevprune/blob/HEAD/src/typesafe-client.ts)，2026-09-24 阅读</sub>

- **[jevskill](https://github.com/lazniak/jevskill)** — 供 Claude Code、Codex 等 20 多种智能体使用的技能，把大段工具输出交给 Jev 而不是主模型：先把日志切成块，问 Jev 哪些块要紧，只把少数相关的行传下去。它的脚本也能在命令行里提任意 noul、choice 或 score 问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · lazniak · `Py` · `noul` · `choice` · `score` · 调用点 [`skills/jev/scripts/jev_query.py`](https://github.com/lazniak/jevskill/blob/HEAD/skills/jev/scripts/jev_query.py)，2026-11-15 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[JevTrace](https://github.com/123wwwa/JevTrace)** — 在 token 预算内返回某个编码任务所需的 JS/TS 代码：由 TypeScript 编译器追踪调用、类型、调用方和测试，Jev 为每个候选判断相关性（noul）并选出下一个要查看的（choice）。它以 MCP 服务器形式供 Claude Code、Codex 和 Cursor 使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 123wwwa · `TS` · `noul` · `choice` · 调用点 [`src/decision-backends.ts`](https://github.com/123wwwa/JevTrace/blob/HEAD/src/decision-backends.ts)，2026-11-18 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jit-context](https://github.com/wojciechwiesner/jit-context)** — JIT-JEV 上下文操作系统：面向 AI 智能体的认知运行时与 JEV System 1 上下文关卡。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · wojciechwiesner · `Py` · 调用点 [`src/cognitive/jev_engine.py`](https://github.com/wojciechwiesner/jit-context/blob/HEAD/src/cognitive/jev_engine.py)，2026-09-24 阅读</sub>

- **[jselect](https://github.com/keltokhy/jselect)** — 在 token 预算内给 AI 挑出有用证据：快速、带来源链接的上下文选择器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · keltokhy · `Py` · 调用点 [`src/jselect/judge.py`](https://github.com/keltokhy/jselect/blob/HEAD/src/jselect/judge.py)，2026-09-22 阅读</sub>

- **[ldraw-nova](https://github.com/anteloc/ldraw-nova)** — 一个把模型构想变成 LDraw 乐高模型的智能体工作流，附物理校验和可视化证据；其中的 lucix 技能把长文档切成若干节，询问 Jev 每一节是否为当前任务所需，智能体只阅读保留的部分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · anteloc · `Py` · `noul` · 调用点 [`.agents/skills/lucix/scripts/lucix/jev.py`](https://github.com/anteloc/ldraw-nova/blob/HEAD/.agents/skills/lucix/scripts/lucix/jev.py)，2026-12-25 模型阅读</sub>

- **[Memworthy](https://github.com/AfnanHussain10/Memworthy)** — 一个决定智能体该记住什么的 Python 库：对每条候选记忆，它向决策模型提类型化问题，例如这是长期事实还是一时状态、是谁的事实、是否更正了旧记忆、是否含有密钥，再由策略把答案变成保存、更新或忽略。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · AfnanHussain10 · `Py` · `noul` · `choice` · `score` · 调用点 [`src/memworthy/judges/jev.py`](https://github.com/AfnanHussain10/Memworthy/blob/HEAD/src/memworthy/judges/jev.py)，2026-12-13 模型阅读</sub>

- **[Mnemon](https://github.com/grivn/mnemon-memory-agent)** — 长期记忆智能体：保存原始、带日期的记录，等问题到来时再判断。对检索返回的每条记录，它在一次请求里问 Jev 下一条回复是否应该用它、以及后来的消息是否让它不再有效（每条两个 noul）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · grivn · `TS` · `noul` · 调用点 [`plugins/dsh-mnemon-strategy-jev-optmem/src/judge.ts`](https://github.com/grivn/mnemon-memory-agent/blob/HEAD/plugins/dsh-mnemon-strategy-jev-optmem/src/judge.ts)，2026-11-16 模型阅读 · ⚠ `需第三方密钥` `厂商自报数据`</sub>

- **[omp-statify](https://github.com/d3d0n/omp-statify)** — 一个 Oh My Pi 扩展：在任何工具的大段文本结果进入智能体上下文前，用 Jev 挑出有用部分；Jev 用是非题判断每个片段，低置信度的片段会保留显示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · d3d0n · `TS` · `noul` · 调用点 [`src/index.ts`](https://github.com/d3d0n/omp-statify/blob/HEAD/src/index.ts)，2026-12-21 模型阅读 · ⚠ `无许可证`</sub>

- **[OpenCode Jev Compaction](https://github.com/christian-taillon/opencode-jev-compactor)** — 一个接入 OpenCode 原生会话压缩的插件：它读取对话记录，就其中的工具证据向 Jev 提几个范围很窄的问题，并可能在 OpenCode 自己的压缩提示后追加简短指引。摘要本身从不由 Jev 撰写。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · christian-taillon · `TS` · `choice` · `score` · `noul` · 调用点 [`src/plugin/options.ts`](https://github.com/christian-taillon/opencode-jev-compactor/blob/HEAD/src/plugin/options.ts)，2026-12-11 模型阅读 · ⚠ `已归档`</sub>

- **[opencode-context-pruner](https://github.com/hoshinodis/opencode-context-pruner)** — 一个 OpenCode 插件，用于精简发往模型的请求：由 Jev 判断每个过时的工具调用及其结果，决定在请求视图中保留、截断还是删除，默认只处理压缩请求，保存的会话历史保持不变。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hoshinodis · `TS` · `noul` · 调用点 [`src/vendor/request.ts`](https://github.com/hoshinodis/opencode-context-pruner/blob/HEAD/src/vendor/request.ts)，2026-12-25 模型阅读</sub>

- **[opencode-jev-safe-compact](https://github.com/lewistouchtech/opencode-jev-safe-compact)** — 一个 OpenCode 插件，其 /jev-compact 命令修剪会话中的工具历史：它就每次工具调用向 Jev 提是非题，仍有用的输出原样保留，其余缩成首尾片段，调用本身从不删除。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · lewistouchtech · `TS` · `noul` · 调用点 [`src/jev.ts`](https://github.com/lewistouchtech/opencode-jev-safe-compact/blob/HEAD/src/jev.ts)，2026-12-15 模型阅读</sub>

- **[pi-fast-jev-compaction](https://github.com/KamilPostrozny/pi-fast-jev-compaction)** — 给 pi 的快速 JEV 压缩扩展。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kamilpostrozny · `TS` · 调用点 [`extensions/fast-jev-core.ts`](https://github.com/KamilPostrozny/pi-fast-jev-compaction/blob/HEAD/extensions/fast-jev-core.ts)，2026-09-22 阅读</sub>

- **[pi-jev-compact](https://github.com/ilkerulusoy/pi-jev-compact)** — 为 Pi 提供选择性的逐字上下文压缩：Jev 为每个工具调用及其结果打分，不再需要的被丢弃，其余原样保留，不让 LLM 写摘要。 <sub>(机翻)</sub>
  <sub>`插件` · ilkerulusoy · `TS` · 调用点 [`src/core/jev.ts`](https://github.com/ilkerulusoy/pi-jev-compact/blob/HEAD/src/core/jev.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[pi-jev-compaction](https://github.com/nourhelmi/pi-jev-compaction)** — 为 Pi 自动清理 Jev 上下文：保留对话，修剪过期的工具输出，无需重跑命令即可取回原始内容。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · nourhelmi · `TS` · 调用点 [`src/pruning.ts`](https://github.com/nourhelmi/pi-jev-compaction/blob/HEAD/src/pruning.ts)，2026-09-24 阅读</sub>

- **[pi-jev-context](https://github.com/kevinpita/pi-jev-context)** — 为 Pi 提供可逆的上下文修剪，由 TypeSafe Jev 驱动：保留有用的上下文，同时不删除会话历史。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kevinpita · `TS` · 调用点 [`src/jev.ts`](https://github.com/kevinpita/pi-jev-context/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[pi-jev-context-curator](https://github.com/Shashank-H/pi-jev-context-curator)** — 基于 Jev 的 pi 上下文整理器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · shashank-h · `TS` · 调用点 [`extensions/curator-jev/config.ts`](https://github.com/Shashank-H/pi-jev-context-curator/blob/HEAD/extensions/curator-jev/config.ts)，2026-09-24 阅读</sub>

- **[pi-sieve](https://github.com/risingpresage/pi-sieve)** — 一组 Pi 编程智能体扩展：语义路由、由 Jev 或 Clef 决定保留哪些历史内容的上下文压缩、持久标签页和一套防护工具，把 Pi 的分类器问题映射为 Jev 的是非题、选择题和打分题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · risingpresage · `TS` · `noul` · `choice` · `score` · 调用点 [`src/classifier-adapter.ts`](https://github.com/risingpresage/pi-sieve/blob/HEAD/src/classifier-adapter.ts)，2026-12-21 模型阅读</sub>

- **[pi-skimmer](https://github.com/jon-devlapaz/pi-skimmer)** — Pi 编程智能体的一个扩展，提供 skim_text 和 filter_items 两个工具：把给定的文本或 JSON 记录拆成单元，就每个单元问 Jev 一个 noul（它是否有助于达成既定目标），保留相关片段及其行号范围，Jev 未判断的内容一律不丢。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jon-devlapaz · `TS` · `noul` · 调用点 [`extensions/skimmer/core.ts`](https://github.com/jon-devlapaz/pi-skimmer/blob/HEAD/extensions/skimmer/core.ts)，2026-11-24 模型阅读 · ⚠ `已归档`</sub>

- **[playwright-jev](https://github.com/AdriaanVE/playwright-jev)** — @playwright/test 的附加组件：在测试套件原本要全部重跑或花一轮 LLM 的地方，向 Jev 提小的类型化问题：用 choice 判断失败的根因并据此重试和修复，用 score 裁剪快照、排列测试顺序，用 noul 核验步骤和断言，再用 choice 修复定位器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · AdriaanVE · `TS` · `choice` · `noul` · `score` · 调用点 [`src/providers/openrouter.ts`](https://github.com/AdriaanVE/playwright-jev/blob/HEAD/src/providers/openrouter.ts)，2026-11-23 模型阅读</sub>

- **[Semble + Jev (sj)](https://github.com/fatelei/semble-jev)** — 面向 Codex 和 Claude 的代码搜索 CLI 与智能体技能：Semble 在本地检索出最靠前的代码片段，再用一次 Jev 请求为每个片段问一个相关性 noul，只保留高于 0.5 的，让智能体少读代码；--local 会跳过 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · fatelei · `Py` · `noul` · 调用点 [`src/semble_jev/backend.py`](https://github.com/fatelei/semble-jev/blob/HEAD/src/semble_jev/backend.py)，2026-11-10 模型阅读</sub>

- **[smoking-extraction-benchmark](https://github.com/vclic/smoking-extraction-benchmark)** — 合成的吸烟史抽取基准：对比 Jev 与 OpenAI 结构化输出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · vclic · `Py` · 调用点 [`smoking_eval/providers.py`](https://github.com/vclic/smoking-extraction-benchmark/blob/HEAD/smoking_eval/providers.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[tokencrunch](https://github.com/eyaltoledano/tokencrunch)** — 在上下文压缩前就为编程智能体精简上下文：把冗长日志转存到磁盘，防止重复读取和循环，并用本地重排模型缩小读取与搜索范围；在混合或纯 Jev 模式下，还会就哪些行相关向 Jev 提是非题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · eyaltoledano · `Rs` · `noul` · 调用点 [`src/jev.rs`](https://github.com/eyaltoledano/tokencrunch/blob/HEAD/src/jev.rs)，2026-12-18 模型阅读 · ⚠ `厂商自报数据`</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
