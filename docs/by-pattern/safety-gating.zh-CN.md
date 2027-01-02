# 安全闸门

<sub>[awesome-jev](../../README.zh-CN.md) · [English](safety-gating.md)</sub>

_在执行前判断一个动作是否安全。属纵深防御，绝不是安全边界。_

这个决策的全部已收录例子 —— 共 276 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#安全闸门)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=safety-gating&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#safety-gating)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#safety-gating)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 2 · 调用点 266 · 接口形态 6 · 仅示例 0 · 独立报告 18 · 负面结果 0 · 未引用文件 4。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [Cookbook: Classifying RAG passages](https://docs.typesafe.ai/cookbooks/classifying_rag_passages) <sub>`官方文档` · `Py`</sub>
- [Cookbook: Guardrails for LLMs](https://docs.typesafe.ai/cookbooks/llm_guardrails) <sub>`官方文档` · `Py` · `noul` · `score`</sub>

## 本仓库的示例

本仓库没有这个模式的示例；已有的示例见 [`examples/`](../../examples/)。 <sub>(机翻)</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](../benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

- **[Cookbook: Classifying RAG passages](https://docs.typesafe.ai/cookbooks/classifying_rag_passages)** ⭐ — 给每条召回的段落打分，再由代码决定哪些能进入回答模型 —— 矛盾的标记保留，夹带提示注入的直接丢弃。
  <sub>`官方文档` · `Py`</sub>

- **[Cookbook: Guardrails for LLMs](https://docs.typesafe.ai/cookbooks/llm_guardrails)** ⭐ — 用一次请求筛查 LLM 应用的每一条进出消息，既点明风险类型、又给「照做会造成多大危害」打分。
  <sub>`官方文档` · `Py` · `noul` · `score`</sub>

- **[@langchain/typesafe](https://github.com/langchain-ai/langchainjs)** — LangChain 集成的 JavaScript 对应版本，分类器与 middleware 形状一致。
  <sub>`平台集成` · ★10k+ · `TS` · `choice` · `score` · `noul` · 调用点 [`libs/providers/langchain-typesafe/src/classifier.ts`](https://github.com/langchain-ai/langchainjs/blob/HEAD/libs/providers/langchain-typesafe/src/classifier.ts)，2026-11-19 模型阅读</sub>

- **[claude-code-templates: three Jev plugins](https://github.com/davila7/claude-code-templates)** — 三个可独立安装的 Claude Code 插件 —— 护栏、模型路由、技能推荐 —— 各自带 hook 和测试。
  <sub>`插件` · ★10k+ · `Py` · `TS` · `choice` · `score` · `noul` · 调用点 [`scripts/jev-spike.mjs`](https://github.com/davila7/claude-code-templates/blob/HEAD/scripts/jev-spike.mjs)，2026-09-22 阅读</sub>

- **[sub2api: Jev as a moderation endpoint](https://github.com/Wei-Shaw/sub2api)** — 作为审核 API 的直接替代：一次请求并行问多个 Noul，每个危害类别一个，且每条指令都带反注入前缀。
  <sub>`开源项目` · ★10k+ · `Go` · `noul` · 调用点 [`backend/internal/pkg/typesafe/client.go`](https://github.com/Wei-Shaw/sub2api/blob/HEAD/backend/internal/pkg/typesafe/client.go)，2026-09-22 阅读</sub>

- **[agentgateway: Jev and OpenAI guardrail](https://github.com/agentgateway/agentgateway)** — 对每个请求和每条回复提出三个是非问题（越狱、有害内容、泄露机密），概率达到 0.5 即以 HTTP 403 拒绝，评估出错时同样拦截；网关把一半评估以 Noul 形式发给 Jev，另一半发给 OpenAI。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · `Rs` · `noul` · 调用点 [`examples/llm-guardrail-jev-openai/guardrail.ts`](https://github.com/agentgateway/agentgateway/blob/HEAD/examples/llm-guardrail-jev-openai/guardrail.ts)，2026-11-05 模型阅读</sub>

- **[DeepChat: agent tool-permission review](https://github.com/ThinkInAIXYZ/deepchat)** — 从三个维度审查每次工具调用：风险等级、用户是否授权、以及一个显式的提示注入压力检查。
  <sub>`开源项目` · ★1k+ · `Rs` · `TS` · `choice` · 调用点 [`native/deepchat-core/src/chat/dim/jev.rs`](https://github.com/ThinkInAIXYZ/deepchat/blob/HEAD/native/deepchat-core/src/chat/dim/jev.rs)，2026-12-31 模型阅读</sub>

- **[atomic](https://github.com/bastani-inc/atomic)** — 编程智能体运行时：工作流是带版本的 TypeScript 阶段，包含可执行检查、评审关卡和人工审批。其 AI 包从 models.dev 收录 Jev，作为 5 家提供方上的 System One 决策模型，与聊天模型分开列出；README 没有说明工作流在哪里调用它。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · bastani-inc · `TS` · 调用点 [`packages/ai/src/decision-models.generated.ts`](https://github.com/bastani-inc/atomic/blob/HEAD/packages/ai/src/decision-models.generated.ts)，2026-09-24 阅读</sub>

- **[Claude x Jev](https://github.com/charlesdove977/claude-x-jev)** — Claude Code 技能及配套命令：由 Jev（经 OpenRouter）负责分拣，Claude 负责写作。可以批量分类、核查或打分，只把不确定的条目交给 Claude，核对 Claude 的草稿，并用 PreToolUse 钩子把关工具调用，询问该调用能否撤销、是否服务于当前任务。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · charlesdove977 · `Py` · `choice` · `noul` · `score` · 调用点 [`skill/scripts/jev.py`](https://github.com/charlesdove977/claude-x-jev/blob/HEAD/skill/scripts/jev.py)，2026-10-30 模型阅读 · ⚠ `营销内容`</sub>

- **[Coding Agent Toolkit](https://github.com/GaganSD/coding-agent-toolkit)** — 一组 Pi 编程智能体扩展。在 pi-web-search 中，Jev 评判每条搜索结果：摘录是否回答了查询、是否跑题、是否自成一体、属于哪种安全类别（如提示注入），以及这些结果合起来是否无需再搜就能作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · GaganSD · `TS` · `noul` · `choice` · 调用点 [`pi-web-search/src/classifier/judge.ts`](https://github.com/GaganSD/coding-agent-toolkit/blob/HEAD/pi-web-search/src/classifier/judge.ts)，2026-11-27 模型阅读</sub>

- **[deepdoc](https://github.com/oqura-ai/deepdoc)** — 本地深度研究工具，把你自己的文件整理成 Markdown 报告：Jev 对 Qdrant 返回的每个段落回答四个 noul（是否相关、能否作为证据、是否与查询前提矛盾、是否含提示注入），据此过滤并重排；再对每个必需小节回答一个 noul，决定是否再研究一轮。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · oqura-ai · `Py` · `noul` · 调用点 [`deepresearch/jev_integration.py`](https://github.com/oqura-ai/deepdoc/blob/HEAD/deepresearch/jev_integration.py)，2026-12-10 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)** — DeepSeek Harness 插件，提供 12 项需手动开启的功能，用 Jev 作为判断模型：技能选择和 glob 结果排序（每个候选一个 `noul`）、完成度与目标检查、偏离提醒、插话路由、工具输出和测试日志过滤，以及对单个工作区操作的审批。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · luobosibing2 · `TS` · `noul` · 调用点 [`packages/jev/src/selection.ts`](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts)，2026-10-28 模型阅读</sub>

- **[Jev-cu](https://github.com/Sac-Y/Jev-cu)** — 一个 computer-use 智能体：判断该对无障碍树里哪个元素操作，并单独用一个 noul 判断这个动作是否需要用户显式确认。
  <sub>`开源项目` · ★100+ · `JS` · `choice` · `noul` · 调用点 [`scripts/jev-decide.mjs`](https://github.com/Sac-Y/Jev-cu/blob/HEAD/scripts/jev-decide.mjs)，2026-09-22 阅读</sub>

- **[jev-drone](https://github.com/RomanSlack/jev-drone)** — 拿 Jev 控无人机。底层飞控继续负责稳定和安全，Jev 只做爬升、刹车、穿越障碍这类上层判断。
  <sub>`开源项目` · ★100+ · `Py` · `choice` · `score` · `noul` · 调用点 [`tactics.py`](https://github.com/RomanSlack/jev-drone/blob/HEAD/tactics.py)，2026-09-22 阅读 · ⚠ `宣称未核实`</sub>

- **[jev-gateway](https://github.com/vinilana/jev-gateway)** — 面向 Codex、Claude Code、OpenCode 等编程智能体的本地网关。每一轮它都问 Jev 现有工具里哪个合适；Jev 有把握时就引导 LLM 调用该工具，否则请求原样放行。Jev 宕机、变慢或配置有误时，请求直接发给 LLM。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · vinilana · `TS` · 调用点 [`src/jev.ts`](https://github.com/vinilana/jev-gateway/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[jev-guard](https://github.com/leepokai/jev-guard)** — 给编程智能体用的安全钩子：每次工具调用前，Jev 判断这次调用可能造成多大危害、是不是用户要求的、是否在执行不可信的文字，再由代码决定拒绝、询问还是放行；调用返回后，Jev 扫描结果中的提示注入。支持 Claude Code、Codex、Cursor 等。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · leepokai · `JS` · 调用点 [`src/jev.js`](https://github.com/leepokai/jev-guard/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[jev-mcp](https://github.com/jkudish/jev-mcp)** — 现成的 Agent 判断工具箱：事实核验、内容筛查、语义排序、分类和信息提取，各自独立成工具。
  <sub>`插件` · ★100+ · `JS` · `choice` · `score` · `noul` · 调用点 [`src/provider.ts`](https://github.com/jkudish/jev-mcp/blob/HEAD/src/provider.ts)，2026-09-22 阅读</sub>

- **[jevals](https://github.com/openlayer-ai/jevals)** — 用 Jev 问题而不是 LLM 评审来做智能体评测与护栏：每项评测把一条 trace 变成 noul、choice 或 score，例如对每个论断用一个 noul 判断工具结果是否支持它；一条 trace 的所有评测合并成一个请求发出。README 的例子用 0.33 秒、0.00006 美元跑完八项。也可在本地用 Kev 或 Laya 运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · openlayer-ai · `Py` · 调用点 [`src/jevals/backends/typesafe.py`](https://github.com/openlayer-ai/jevals/blob/HEAD/src/jevals/backends/typesafe.py)，2026-09-22 阅读</sub>

- **[mu](https://github.com/qybaihe/mu)** — 基于 pi 的编程 Agent（命令行和桌面端），在 40 个决策点上问 Jev：工具输出的哪些片段进上下文、哪些过期的工具结果可以丢掉、被规则拦下的命令是不是用户要的、抓取的网页和 MCP 输出里有没有注入的指令。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · qybaihe · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/kyrn-judge/src/providers/typesafe.ts`](https://github.com/qybaihe/mu/blob/HEAD/packages/kyrn-judge/src/providers/typesafe.ts) · ⚠ `作者自荐`</sub>

- **[OnlyRead](https://github.com/onlyreadai/onlyread)** — 让浏览器里的 AI 智能体在你选定的网站上只能读不能写的 Chrome 扩展：规则、按站点的解码器和判定缓存先处理大部分请求，其余的由 Jev 回答一个 noul（这个请求会不会创建、修改或删除服务器上存储的数据？）；代码据此放行、拦截，或把中间地带交给复核模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · onlyreadai · `TS` · `noul` · 调用点 [`extension/src/background/judge/jev.ts`](https://github.com/onlyreadai/onlyread/blob/HEAD/extension/src/background/judge/jev.ts)，2026-11-08 模型阅读 · ⚠ `作者自荐`</sub>

- **[pi-jev](https://github.com/y0usaf/pi-jev)** — 给编程智能体做的决策层：一个可度量的工具调用闸门，外加一个返回校准答案的类型化提问。
  <sub>`插件` · ★100+ · y0usaf · `TS` · 调用点 [`src/client.ts`](https://github.com/y0usaf/pi-jev/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[tev1-4B-experimental](https://github.com/togethercomputer/tev1)** — Together AI 微调 Qwen3.5-4B，用一个选项字母回答决策问题。在对三个公开 Jev 基准的配对重跑中，它在钓鱼邮件上得 50.6%，Jev 1.13 为 62.9%；工具风险上两者都是 93.3%；工单路由上为 96.3%，Jev 为 100%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★100+ · togethercomputer · `Py` · `choice` · 调用点 [`evaluation/public-third-party/run.py`](https://github.com/togethercomputer/tev1/blob/HEAD/evaluation/public-third-party/run.py)，2026-11-05 模型阅读</sub>

- **[vexjoy-agent](https://github.com/notque/vexjoy-agent)** — 由 44 个智能体、63 个技能和 79 个钩子组成的工具包，按大白话请求分派。它的 /d 路由器请 Jev 给请求分类，并在派发前确认所选路线不会改变用户要的结果；它的自动压缩插件在上下文超过 60% 后，对每个难以判断的工具调用提三个 noul，并逐字裁剪。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · notque · `Py` · 调用点 [`plugins/jev-auto-compact/hooks/jev-auto-compact.mjs`](https://github.com/notque/vexjoy-agent/blob/HEAD/plugins/jev-auto-compact/hooks/jev-auto-compact.mjs)，2026-09-22 阅读</sub>

- **[wrongstack](https://github.com/WrongStack/WrongStack)** — 开源编程智能体，自带内核、记忆、多智能体编队和权限策略，可在终端、TUI 或浏览器中使用。可选开启的 TypeSafe 服务会向 Jev 提出类型化的 choice、noul 和 score 问题，用于推荐技能和给派发分类，智能体也可以把 Jev 当作工具调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · wrongstack · `TS` · 调用点 [`packages/core/src/typesafe/client.ts`](https://github.com/WrongStack/WrongStack/blob/HEAD/packages/core/src/typesafe/client.ts)，2026-09-22 阅读</sub>

- **[youtube-sponsor-detection](https://github.com/trungdq88/youtube-sponsor-detection)** — 跳过 YouTube 赞助口播的 Chrome 扩展：字幕按每 80 行分窗，用 Jev 的 noul 判断口播是否从这里开始，用 choice 指出是哪一行，再对短语逐个用 noul 定下切点；由代码把行号换算成秒数。音频模式每隔几秒问 Jev 口播是否正在播放。默认把握达到 70% 才跳过。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · trungdq88 · `JS` · 调用点 [`extension/lib/jev.js`](https://github.com/trungdq88/youtube-sponsor-detection/blob/HEAD/extension/lib/jev.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[/slopgap](https://github.com/OptikToolsGit/Slopgap)** — 一个面向编程智能体的监督技能：对智能体实时的思考、对话和工具调用运行约 225 项快速 Jev 检查，把偏离情况报告到单独的监控对话，并对行为不当的智能体进行提醒、终止或记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · OptikToolsGit · `JS` · `noul` · `choice` · `score` · 调用点 [`slopgap/skill/scripts/slopgap_config.mjs`](https://github.com/OptikToolsGit/Slopgap/blob/HEAD/slopgap/skill/scripts/slopgap_config.mjs)，2026-12-18 模型阅读</sub>

- **[AI 海龟汤 (AI Turtle Soup)](https://github.com/zerotang05/situation-puzzle)** — 由 Jev 主持的海龟汤推理游戏：玩家的每个提问由 choice 回答“是、否或无关”，写下的还原被判为“还原成功、接近或尚未”，投稿的题目先经审核再进入公开题库。置信度低于阈值的判定交给 MiniMax 模型重判。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zerotang05 · `TS` · `choice` · 调用点 [`packages/jev/src/config.ts`](https://github.com/zerotang05/situation-puzzle/blob/HEAD/packages/jev/src/config.ts)，2026-11-12 模型阅读</sub>

- **[augustus](https://github.com/24601/Augustus)** — 面向决策模型这一类别的 agent 技能：分类器、编解码器、专用 AR 头、System One。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · 24601 · `Py` · 调用点 [`.agents/skills/augustus/SKILL.md`](https://github.com/24601/Augustus/blob/HEAD/.agents/skills/augustus/SKILL.md)，2026-09-24 阅读</sub>

- **[CodeOtter](https://github.com/dharmeshgurnani/CodeOtter)** — 一个自托管的 AI 代码审查工具，为每个 pull request 打分：配置了 System One 模型时，由它负责六项 0–100 分和九道是非合并关卡，审查文字则由语言模型撰写。设置了 TYPESAFE_API_KEY 时，默认的 System One 提供方就是 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dharmeshgurnani · `TS` · 调用点 [`core/models.ts`](https://github.com/dharmeshgurnani/CodeOtter/blob/HEAD/core/models.ts)，2026-12-11 模型阅读</sub>

- **[diffjury](https://github.com/raihankhan-rk/diffjury)** — PR 风险路由器兼代码审查教练。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · raihankhan-rk · `TS` · 调用点 [`src/lib/review.ts`](https://github.com/raihankhan-rk/diffjury/blob/HEAD/src/lib/review.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[dsh-jev-interceptor](https://github.com/AskTheWay/dsh-jev-interceptor)** — 为 DeepSeek Harness 中的每一次工具调用提供毫秒级 System-1 判断——由 Jev 驱动的风险分类与证据检查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · asktheway · `TS` · 调用点 [`src/config.ts`](https://github.com/AskTheWay/dsh-jev-interceptor/blob/HEAD/src/config.ts)，2026-09-24 阅读</sub>

- **[dsh-jev-plugin](https://github.com/jackie-cqz/dsh-jev-plugin)** — DeepSeek Harness 插件：把 Jev 的 noul、choice 和 score 作为工具提供给智能体，还可以把 Jev 用作执行前的风险关卡（对风险等级打分，据此拒绝工具调用、请求批准或放行）、工具结果的复核以及模型路由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jackie-cqz · `TS` · `noul` · `choice` · `score` · 调用点 [`src/client.ts`](https://github.com/jackie-cqz/dsh-jev-plugin/blob/HEAD/src/client.ts)，2026-11-08 模型阅读</sub>

- **[dsh-jev-tools](https://github.com/HorusJiang/dsh-jev-tools)** — DeepSeek Harness 插件，在工具输出进入上下文之前先问 Jev：长篇读取或抓取结果里哪些段落相关（按排序保留，不卡阈值）；抓回的页面里有没有针对 AI 的指令（概率达到 0.75 时附提醒，内容原样保留）；推荐哪一个技能；以及每条“完成”声明有没有证据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · horusjiang · `TS` · 调用点 [`src/config.ts`](https://github.com/HorusJiang/dsh-jev-tools/blob/HEAD/src/config.ts)，2026-09-24 阅读</sub>

- **[dsh-plugin-jev](https://github.com/cyberofficial/dsh-plugin-jev)** — DSH Web GUI 的插件：为其智能体提供 jev_ask 工具，用于需要判断的场合，并守护 shell 命令：命令运行前，在用户编写的禁止命令规则之外，由 Jev 评估其危险程度以及后果能否撤销。默认只监控，开启 enforce 才会拦截。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · cyberofficial · `JS` · `choice` · `noul` · `score` · 调用点 [`lib/index.js`](https://github.com/cyberofficial/dsh-plugin-jev/blob/HEAD/lib/index.js)，2026-11-04 模型阅读 · ⚠ `无许可证`</sub>

- **[DSPy System One agent patterns](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns)** — 一个分六步的 DSPy 教程，逐步搭出一个编程智能体：前沿模型在 dspy.RLM 沙箱里写代码，Jev 则通过 DSPy 的 TypeSafe LM 回答智能体的封闭式问题：命令能否直接运行、哪个工具合适、某段历史有多重要、某一步能否委托出去。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · cmpnd-ai · `Py` · `noul` · `choice` · `score` · 调用点 [`config.py`](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns/blob/HEAD/config.py)，2026-12-11 模型阅读 · ⚠ `无许可证`</sub>

- **[flue-jev-demo](https://github.com/matthewp/flue-jev-demo)** — 通过 Cloudflare AI Gateway 用 Jev 做 Flue 智能体路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · matthewp · `TS` · 调用点 [`src/flue-jev.ts`](https://github.com/matthewp/flue-jev-demo/blob/HEAD/src/flue-jev.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[guardrails-md](https://github.com/berget-ai/guardrails-md)** — 默认不是 Jev：一个用于 opencode、pi 和 Claude Code 的闸门，对每条 bash 命令向 System One 模型提三个 Noul 问题（是否具破坏性、是否泄露凭据、是否违反仓库的 GUARDRAILS.md），超过 0.7 就拦截，端点出错时也拦截，默认使用 Berget 的 berget/bev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · berget-ai · `TS` · `noul` · 引用文件 [`core.ts`](https://github.com/berget-ai/guardrails-md/blob/HEAD/core.ts)，2026-11-05 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[hermes-jev](https://github.com/keeltrace/hermes-nerve)** — 类型化的 System One 决策、排序、校验，以及可选启用的 Hermes 工具闸门。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · keeltrace · `Py` · 调用点 [`hermes_nerve/client.py`](https://github.com/keeltrace/hermes-nerve/blob/HEAD/hermes_nerve/client.py)，2026-09-22 阅读</sub>

- **[hermes-jev-approvals](https://github.com/anpicasso/hermes-jev-approvals)** — 一个用 Jev 处理 Hermes Agent 智能命令审批的插件：对每条命令提六个问题（结论、策略是否允许、影响范围、命令是否在为自己辩护、是否读取密钥或向外发送数据），据此批准、拒绝或升级给人。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · anpicasso · `Py` · `choice` · `noul` · `score` · 调用点 [`plugin/__init__.py`](https://github.com/anpicasso/hermes-jev-approvals/blob/HEAD/plugin/__init__.py)，2026-12-04 模型阅读</sub>

- **[is-malicious](https://github.com/luantak/is-malicious)** — 代码库扫描器，帮你避免运行恶意代码。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · luantak · `TS` · 调用点 [`src/jev.ts`](https://github.com/luantak/is-malicious/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[jes](https://github.com/everafterlabs/jes)** — 面向 AI 智能体的开源护栏：由策略向决策模型询问提示、检索到的网页、技能、子智能体、工具调用、工具结果或回复中是否含有提示注入、越狱、数据泄露或高风险操作，并按你自己设定的阈值拦截。密钥和个人信息会先在本地脱敏。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · everafterlabs · `Py` · `noul` · `choice` · 调用点 [`src/jes/backend.py`](https://github.com/everafterlabs/jes/blob/HEAD/src/jes/backend.py)，2026-11-02 模型阅读</sub>

- **[Jev Guard](https://github.com/gulbaki/jev-llm-guard)** — 面向 LLM 应用所处理文本的护栏，涵盖用户输入、检索内容、工具输出或模型输出：Jev 针对 OWASP LLM Top 10 的十类风险各回答一个是非题，另给出攻击类型和严重度评分，再由带版本号的本地策略将其转为放行、复核或拦截。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · gulbaki · `JS` · `noul` · `choice` · `score` · 调用点 [`src/guard.js`](https://github.com/gulbaki/jev-llm-guard/blob/HEAD/src/guard.js)，2026-11-03 模型阅读</sub>

- **[JEV Jornada](https://github.com/caio-moliveira/workshop-jev)** — 工作坊用的 LangGraph 销售智能体（葡萄牙语）：其中的决策（三个护栏是非题、一个从七个查询中选出能回答问题者的选择题、三个检查回复是否忠实的是非题）交给 Jev、OpenAI 或 Anthropic 的 LLM，或两者同时处理，并对比准确率、延迟、token 和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · caio-moliveira · `Py` · `noul` · `choice` · 调用点 [`backend/app/providers/jev.py`](https://github.com/caio-moliveira/workshop-jev/blob/HEAD/backend/app/providers/jev.py)，2026-11-03 模型阅读 · ⚠ `无许可证` `需第三方密钥`</sub>

- **[JEV Safety Gateway](https://github.com/dark-hxx/jev-safety-gateway)** — 位于 nginx 与 OpenAI 兼容大模型后端之间的反向代理：取出每个请求中的用户输入，用一个 noul 让 Jev 判断是否安全，拦截有害请求、放行正常请求；可在多个 API 密钥之间轮换。文档以中文为主。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dark-hxx · `Go` · `noul` · 调用点 [`internal/jev/client.go`](https://github.com/dark-hxx/jev-safety-gateway/blob/HEAD/internal/jev/client.go)，2026-10-24 模型阅读</sub>

- **[JEV Trading Command Center](https://github.com/mars-tw/jev-trading-command-center)** — 带 3D 指挥中心界面的模拟交易研究应用。针对一个 USDT 合约标的，它向 Jev 询问接下来 1 到 4 根 K 线的方向（做多、做空或不交易），用一个 `score` 评估入场质量，再用三个 `noul` 判断是否为有效形态、是否有陷阱风险、风险是否可接受；每次模拟开仓都由代码依据这些答案把关。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · mars-tw · `Py` · `choice` · `score` · `noul` · 调用点 [`scanner/jev_client.py`](https://github.com/mars-tw/jev-trading-command-center/blob/HEAD/scanner/jev_client.py)，2026-10-28 模型阅读</sub>

- **[Jev tutorial (FastCampus)](https://github.com/teddylee777/fastcampus-jev)** — 一套韩语课程，通过 OpenRouter 把 Jev 接到 DeepAgents（LangGraph）智能体上，含 13 个 notebook 和一个示例应用：Jev 负责选工具、充当护栏、拦截高风险操作，说话则交给 LLM。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · teddylee777 · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_agent/jev.py`](https://github.com/teddylee777/fastcampus-jev/blob/HEAD/jev_agent/jev.py)，2026-12-11 模型阅读</sub>

- **[jev-axi](https://github.com/shiftynick/jev-axi)** — 一个把 Jev 放在编程代理之前的命令行工具：Claude Code 或 Codex 钩子询问每条命令是否具有破坏性、是否泄露密钥，据此拦截或请人确认；内置流程还能审查 diff、分析构建日志、把关提交和推送、为文件排序，并附 GitHub Action。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · shiftynick · `TS` · `noul` · `score` · `choice` · 调用点 [`src/recipes/questions.ts`](https://github.com/shiftynick/jev-axi/blob/HEAD/src/recipes/questions.ts)，2026-12-04 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-belay](https://github.com/valentynkit/jev-belay)** — Claude Code 的 Stop 钩子：在未经验证的“完成”之前拦下——读取会话记录找证据，只问 Jev 一次，其余情况一律放行。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · valentynkit · `JS` · 调用点 [`belay.mjs`](https://github.com/valentynkit/jev-belay/blob/HEAD/belay.mjs)，2026-09-24 阅读</sub>

- **[jev-benchmarks](https://github.com/AbdelStark/jev-benchmarks)** — 面向类型化决策模型的概率感知评测：校准度、选择性风险、延迟，以及可复现的基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · abdelstark · `Py` · 调用点 [`src/jev_benchmarks/adapters/jev.py`](https://github.com/AbdelStark/jev-benchmarks/blob/HEAD/src/jev_benchmarks/adapters/jev.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-cli (jevctl)](https://github.com/Nasrallah-AL/jev-cli)** — 一个用于类型化判断的命令行工具（npm 包 jevctl）：verify 命令问 Jev 证据是支持、反驳还是未涉及每条论断，以及论断依据哪条证据；其他命令可检测注入、分类、抽取、查找、重排序、匹配、路由、把关工具调用和压缩对话记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Nasrallah-AL · `TS` · `choice` · 调用点 [`src/core/verify.ts`](https://github.com/Nasrallah-AL/jev-cli/blob/HEAD/src/core/verify.ts)，2026-12-04 模型阅读</sub>

- **[jev-dspy-lab](https://github.com/jmanhype/jev-dspy-lab)** — 在 DSPy 工作流中对 Jev 决策做可复现的校准与选择性风险基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · jmanhype · `Py` · 调用点 [`src/jev_dspy_lab/live.py`](https://github.com/jmanhype/jev-dspy-lab/blob/HEAD/src/jev_dspy_lab/live.py)，2026-09-22 阅读</sub>

- **[jev-edge](https://github.com/kiwi0719/jev-edge)** — 一个部署在流量边缘的准入控制组件（OpenResty、APISIX、Envoy、Cloudflare Worker、Node 中间件或 LiteLLM 代理）：请求通过廉价规则后，它向 Jev 提是非题，例如传入文本是否试图注入指令，再决定拦截、标记还是放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · kiwi0719 · `Lua` · `noul` · 调用点 [`adapters/openresty/lib/resty/jev/providers/jev.lua`](https://github.com/kiwi0719/jev-edge/blob/HEAD/adapters/openresty/lib/resty/jev/providers/jev.lua)，2026-12-05 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-engineering](https://github.com/eugeniughelbur/jev-engineering)** — Claude Code 的 PreToolUse 门禁：先用正则硬规则和只读白名单，再用一个 Noul 和一个 Choice 判定放行、询问或拒绝，明确安全的命令无需权限确认。附 Codex、Cursor、OpenCode 适配和 review-router GitHub Action。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · eugeniughelbur · `Py` · `noul` · `choice` · 调用点 [`jev_gate.py`](https://github.com/eugeniughelbur/jev-engineering/blob/HEAD/jev_gate.py)，2026-09-28 阅读 · ⚠ `作者自荐`</sub>

- **[jev-harness](https://github.com/AntonioCoppe/jev-harness)** — Jev 决策 harness：置信闸门、影子模式、配方与评测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · antoniocoppe · `TS` · 调用点 [`demos/proof/row-filter/run.ts`](https://github.com/AntonioCoppe/jev-harness/blob/HEAD/demos/proof/row-filter/run.ts)，2026-09-22 阅读</sub>

- **[jev-harness](https://github.com/ismaelsoilet/jev-harness)** — 面向 AI 编码智能体的决策关卡，提供 CLI、MCP 服务器、CI 钩子以及 Python、TypeScript 和 Rust SDK：先用离线启发式规则，再可选地交给 Jev 判断：失败的测试日志是否需要动用 LLM、是否中止反复修改的循环、该用哪个模型档位和推理力度、某一步是否已完成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · ismaelsoilet · `Py` · 调用点 [`src/jev_harness/client.py`](https://github.com/ismaelsoilet/jev-harness/blob/HEAD/src/jev_harness/client.py)，2026-09-24 阅读</sub>

- **[jev-judge-mcp](https://github.com/PyModel/jev-judge-mcp)** — 面向 MCP 智能体的带类型判断工具：把 TypeSafe Jev 模型包装成 verify、screen、find、classify、rerank、decide、compare 等工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · pymodel · `Py` · 调用点 [`src/jev_judge_mcp/domain/questions.py`](https://github.com/PyModel/jev-judge-mcp/blob/HEAD/src/jev_judge_mcp/domain/questions.py)，2026-09-24 阅读</sub>

- **[jev-kit](https://github.com/jonathanavis96/jev-kit)** — 一套 Claude Code 工具包：PreToolUse 守卫先用免费的代码预筛放行约 93% 的工具调用，其余交给 Jev 判断（放行、警告、改写或拦截，出错时默认放行）；还能为子 Agent 选择合适的规格，并把 Jev 接入文件搜索、浏览和代码审阅。作者报告浏览器任务 9/9 成功，Claude 花费仅 0.0008 美元。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jonathanavis96 · `Py` · `choice` · `noul` · 调用点 [`vendor/jev-ultrafast/jev_ultrafast/model.py`](https://github.com/jonathanavis96/jev-kit/blob/HEAD/vendor/jev-ultrafast/jev_ultrafast/model.py)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-macos-loop](https://github.com/jcpsimmons/jev-macos-loop)** — 面向 Apple 芯片上原生 macOS 应用的 computer use 智能体：由 OmniParser CoreML、Apple Vision OCR 和辅助功能标签在本机找出窗口里的控件，再由 Jev 根据观察到的文字（从不看像素）用 choice 选下一步动作。输入前有防护检查，基准测试核对的是实际结果，而不是 Jev 的 DONE 判断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jcpsimmons · `JS` · 调用点 [`src/providers.mjs`](https://github.com/jcpsimmons/jev-macos-loop/blob/HEAD/src/providers.mjs)，2026-09-22 阅读</sub>

- **[jev-mcp](https://github.com/burnigtm/jev-mcp)** — 把 TypeSafe Jev 接入 Cursor、Codex 等任意 MCP 客户端编码流程的 MCP 服务器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · burnigtm · `TS` · 调用点 [`src/typesafe.ts`](https://github.com/burnigtm/jev-mcp/blob/HEAD/src/typesafe.ts)，2026-09-24 阅读</sub>

- **[jev-mcp](https://github.com/legostin/jev-mcp)** — 让 Claude Code、Codex 等智能体操作真实 Chrome 浏览器的 MCP 服务器：Jev 回答 choice、noul 和 score，例如哪个元素是出发城市输入框、一次点击是否生效；有把握时工具直接执行，可撤销的步骤会换个候选再试，任何不可撤销的操作之前都先问智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · legostin · `TS` · `choice` · `noul` · `score` · 调用点 [`src/core/jev/client.ts`](https://github.com/legostin/jev-mcp/blob/HEAD/src/core/jev/client.ts)，2026-11-09 模型阅读</sub>

- **[Jev-Moderation-Bot](https://github.com/brainstormity/S1-Discord-Moderator)** — 一个 Discord 审核机器人：用 Choice 给每条消息定级、用 Noul 表示封禁紧急度，管理员一旦赦免，该消息会作为「安全先例」注入后续请求。
  <sub>`开源项目` · ★10+ · brainstormity · `Py` · `choice` · `noul` · 调用点 [`typesafe/__init__.py`](https://github.com/brainstormity/S1-Discord-Moderator/blob/HEAD/typesafe/__init__.py)，2026-09-22 阅读</sub>

- **[jev-permission-gate](https://github.com/madisonrickert/jev-permission-gate)** — Claude Code 的一个 mod，把 Jev 放在自动模式的权限分类器之前：对每个工具调用，Jev 在一次请求中回答八个是非题（是否服务于你的请求，以及若干风险检查），再按固定阈值放行、拒绝或交回内置分类器处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · madisonrickert · `TS` · `noul` · 调用点 [`hooks/typesafe.ts`](https://github.com/madisonrickert/jev-permission-gate/blob/HEAD/hooks/typesafe.ts)，2026-11-01 模型阅读</sub>

- **[jev-resilience](https://github.com/Vicente-MD/jev-resilience)** — 面向 WebFlux 的 Spring Boot Starter：标注了 @SemanticCircuitBreaker 的方法默认把每个发出的响应体发给 Jev（也可改用其他决策模型或启发式规则），用一个 noul 判断这个 HTTP 200 是否掩盖了错误；超过默认阈值 0.85 就抛出熔断器可以计数的异常。失败即放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · vicente-md · `Java` · `noul` · 调用点 [`src/main/java/ai/jev/resilience/client/JevEvaluationService.java`](https://github.com/Vicente-MD/jev-resilience/blob/HEAD/src/main/java/ai/jev/resilience/client/JevEvaluationService.java)，2026-12-09 模型阅读</sub>

- **[jev-router (dirien)](https://github.com/dirien/jev-router)** — 面向 Claude Code 和 Codex CLI 的本地直通代理：每当人写一条消息，Jev 就判断这项工作需要哪一档模型（一个 Choice），并可选用是非题守护高风险操作和试图指定路由的文字；同一会话内只升不降，以保护提示缓存。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · dirien · `JS` · `choice` · `noul` · 调用点 [`src/jev.mjs`](https://github.com/dirien/jev-router/blob/HEAD/src/jev.mjs)，2026-11-02 模型阅读</sub>

- **[jev-security-scan](https://github.com/win4r/jev-security-scan)** — 使用 TypeSafe Jev 审查 Skill 与 MCP 的可疑行为，结合静态证据并明确标注覆盖范围。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · win4r · `Py` · 调用点 [`scripts/jev_client.py`](https://github.com/win4r/jev-security-scan/blob/HEAD/scripts/jev_client.py)，2026-09-24 阅读</sub>

- **[jev-sentinel](https://github.com/harshwasan/jev-sentinel)** — Pi 编码智能体扩展：用 TypeSafe Jev 检查工具调用、工具输出和回复（提示注入、审批、敏感信息等）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · harshwasan · `TS` · 调用点 [`src/guard.ts`](https://github.com/harshwasan/jev-sentinel/blob/HEAD/src/guard.ts)，2026-09-24 阅读</sub>

- **[jev-sim-use](https://github.com/Ryu0118/jev-sim-use)** — 基于 sim-use 的 iOS 模拟器和 Android 设备导航工具：给定目标后，每一步都是一次 Jev 请求，询问接下来执行哪个屏幕操作、作用于哪个目标、这一步是否完成目标，以及点击是否不可撤销。拿不准时它会停下，并留下会话供你的智能体接手。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Ryu0118 · `Swift` · `choice` · `noul` · 调用点 [`Sources/JevSimUseKit/Agent/JevStepPlanner.swift`](https://github.com/Ryu0118/jev-sim-use/blob/HEAD/Sources/JevSimUseKit/Agent/JevStepPlanner.swift)，2026-11-03 模型阅读</sub>

- **[jev-web-analyzer](https://github.com/replynodes/jev-web-analyzer)** — 看看 Jev 怎么评价你的 SaaS 网站。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · replynodes · `TS` · 调用点 [`app/api/analyze/route.ts`](https://github.com/replynodes/jev-web-analyzer/blob/HEAD/app/api/analyze/route.ts)，2026-09-22 阅读</sub>

- **[jev_antispam_bot](https://github.com/backmeupplz/jev_antispam_bot)** — 基于 grammY 的极简 Telegram 反垃圾机器人。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · backmeupplz · `TS` · 调用点 [`src/spam.ts`](https://github.com/backmeupplz/jev_antispam_bot/blob/HEAD/src/spam.ts)，2026-09-22 阅读</sub>

- **[JevAgentHarness](https://github.com/JevAgentHarness/JevAgentHarness)** — 一个给编程智能体用的本地 OpenAI 兼容代理：每一步之前问 Jev，智能体的下一步是例行还是困难，再把它交给便宜或强的模型；可选的决策点还能预测工具、接受完成、标出卡住的智能体，或让高风险命令再过一遍。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · JevAgentHarness · `Py` · `choice` · 调用点 [`src/jevagentharness/decision.py`](https://github.com/JevAgentHarness/JevAgentHarness/blob/HEAD/src/jevagentharness/decision.py)，2026-11-27 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevc](https://github.com/doronp/jevc)** — 把智能体的策略文字编译成确定性的裁决程序：给模型窄的证据问题，裁决由编译出的代码给出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · doronp · `TS` · 调用点 [`src/runtime.ts`](https://github.com/doronp/jevc/blob/HEAD/src/runtime.ts)，2026-09-24 阅读</sub>

- **[jevloop](https://github.com/zjunlp/JevLoop)** — 决策不再消耗大模型调用的智能体循环：零依赖、可离线运行。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zjunlp · `TS` · 调用点 [`bench/compare.ts`](https://github.com/zjunlp/JevLoop/blob/HEAD/bench/compare.ts)，2026-09-22 阅读</sub>

- **[JevPR](https://github.com/HexyeDEV/JevPR)** — 由 Jev 自动完成的 PR 风险审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · hexyedev · `Py` · 调用点 [`src/JevPR/providers/jev.py`](https://github.com/HexyeDEV/JevPR/blob/HEAD/src/JevPR/providers/jev.py)，2026-09-24 阅读</sub>

- **[macos-computer-use-kit](https://github.com/Sur-Cai/macos-computer-use-kit)** — 面向 macOS AI 智能体的、以辅助功能为先的电脑操作工具包，可选配 Jev（TypeSafe System One）语义护栏。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · sur-cai · `Py` · 调用点 [`src/macos_computer_use/jev.py`](https://github.com/Sur-Cai/macos-computer-use-kit/blob/HEAD/src/macos_computer_use/jev.py)，2026-09-24 阅读</sub>

- **[nachalnik](https://github.com/ljedrz/nachalnik)** — 一个透明的 Rust 智能体运行时：上下文、工具、权限与请求都是显式状态，另附 MCP 桥接。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · ljedrz · `Rs` · 调用点 [`nachalnik-providers/src/system1.rs`](https://github.com/ljedrz/nachalnik/blob/HEAD/nachalnik-providers/src/system1.rs)，2026-11-05 模型阅读</sub>

- **[omo-jev-plugin](https://github.com/brianhong-dev/omo-jev-plugin)** — 面向 OmO 和 senpi 编程智能体的插件：询问 Jev 哪个已加载的技能和下一个工具适合当前任务、最近的结果是否在重复失败、工作是否看起来已完成；在 act 模式下还会决定使用哪个模型和思考级别，以及是否拦截某个工具调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · brianhong-dev · `TS` · `noul` · `choice` · `score` · 调用点 [`src/decision.ts`](https://github.com/brianhong-dev/omo-jev-plugin/blob/HEAD/src/decision.ts)，2026-11-01 模型阅读</sub>

- **[OpenCode plugin for decision models](https://github.com/atvari-eu/opencode-decisions)** — OpenCode 插件，由 Jev 筛查工具结果中的垃圾内容和提示注入、审查权限请求、为每一轮选择模型和推理强度、在上下文压缩时决定保留或丢弃工具调用、检查智能体是否过早停下，并按语义搜索代码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · atvari-eu · `TS` · `noul` · `choice` · `score` · 调用点 [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts)，2026-11-20 模型阅读</sub>

- **[patdown](https://github.com/tyler-dot-earth/patdown)** — 用 Jev 做拦截、引导与「模糊 lint」，让智能体遵守你的规则与约定。含 CLI 与 GitHub Action。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · tyler-dot-earth · `TS` · 调用点 [`apps/patdown/src/typesafe-judge.ts`](https://github.com/tyler-dot-earth/patdown/blob/HEAD/apps/patdown/src/typesafe-judge.ts)，2026-09-22 阅读</sub>

- **[Pi Jev Guard](https://github.com/zszz3/Pi-Jev-Guide)** — Pi 编程智能体的插件，在工具调用执行前检查：本地规则对高风险 Shell 命令要求确认或直接拦截，Jev 对每次调用回答四个是非题（是否有破坏性、是否未经授权外传数据、是否偏离任务、是否违反规则）。它还会脱敏工具输出中的凭据，并提醒智能体做验证。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · zszz3 · `TS` · `noul` · `choice` · 调用点 [`src/judge.ts`](https://github.com/zszz3/Pi-Jev-Guide/blob/HEAD/src/judge.ts)，2026-11-01 模型阅读</sub>

- **[pi-jev-router](https://github.com/mejiasd3v/pi-jev-router)** — 通过 Vercel AI Gateway 为 Pi 做自动模型路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · mejiasd3v · `JS` · 调用点 [`index.ts`](https://github.com/mejiasd3v/pi-jev-router/blob/HEAD/index.ts)，2026-09-22 阅读</sub>

- **[pi-quiet-ask](https://github.com/HyunjunJeon/pi-quiet-ask)** — 把 Jev 作为 pi 编程智能体的安静决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · hyunjunjeon · `TS` · 调用点 [`bench/src/jev_bench/providers/jev.py`](https://github.com/HyunjunJeon/pi-quiet-ask/blob/HEAD/bench/src/jev_bench/providers/jev.py)，2026-09-22 阅读</sub>

- **[pi-verdict](https://github.com/jesset/pi-verdict)** — 给 Pi 的最小权限闸门，仿照 Claude Code 的自动模式。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jesset · `TS` · 调用点 [`extensions/pi-verdict.ts`](https://github.com/jesset/pi-verdict/blob/HEAD/extensions/pi-verdict.ts)，2026-11-05 模型阅读</sub>

- **[RLCDAlignBench (Just Ask Jev)](https://github.com/sumleo/rlcdalignbench)** — 基准数据集和论文代码（arXiv 2609.29429），检验 Jev 作为零样本检测器识别 AI 对齐失败的能力：涵盖 44 个基准、十类失败（从谄媚、越狱到奖励投机）的 7,193 条已标注模型输出。每个样本以一次请求发给 Jev，附带一组类型化问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · sumleo · `Py` · `noul` · `choice` · `score` · 调用点 [`code/run_jev.py`](https://github.com/sumleo/rlcdalignbench/blob/HEAD/code/run_jev.py)，2026-11-01 模型阅读</sub>

- **[skimmer](https://github.com/dorkitude/skimmer)** — 把网页、文件和列表精简到只剩与目标相关部分的命令行工具：每个约 2,000 字符的片段或列表项向 Jev 提一个是非题——它对目标有没有帮助，只按原顺序返回保留的部分。可选的第二个问题会标出试图操纵读者的文本，但这只是过滤器，不是安全边界。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dorkitude · `Go` · `noul` · 调用点 [`internal/jev/client.go`](https://github.com/dorkitude/skimmer/blob/HEAD/internal/jev/client.go)，2026-10-31 模型阅读</sub>

- **[solvi](https://github.com/solvi-ai/solvi)** — Python 决策运行时，内置 System One API 适配器：由 Jev、LLM 或本地模型给出类型化答案，再由硬性检查、规则和校准阈值决定采纳、弃权或转交人工；每个决策都保存为可重放的哈希链记录。 <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · mxkuzn · `Py` · `choice` · `noul` · 调用点 [`src/solvi/core/deciders/systemone.py`](https://github.com/solvi-ai/solvi/blob/HEAD/src/solvi/core/deciders/systemone.py)，2026-10-23 阅读 · ⚠ `作者自荐`</sub>

- **[toolgate](https://github.com/RiskAverseTech/toolgate)** — 面向 AI 智能体的开源自动模式：一个校准过的工具调用防火墙。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · riskaversetech · `TS` · 调用点 [`src/backends/typesafe.ts`](https://github.com/RiskAverseTech/toolgate/blob/HEAD/src/backends/typesafe.ts)，2026-09-22 阅读</sub>

- **[TRA](https://github.com/bijectivelabs/bitra)** — 执行完全确定的加密货币交易台。规则开新仓之前，其事件守卫会就近期新闻标题询问 Jev：用 choice 判断事件类型（正反两种选项顺序各问一次），用 noul 判断是否涉及该资产和整个市场，再用一个 noul 筛查写给机器的指令。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bijectivelabs · `Py` · `choice` · `noul` · 调用点 [`src/trading_research_agents/llm/providers/typesafe.py`](https://github.com/bijectivelabs/bitra/blob/HEAD/src/trading_research_agents/llm/providers/typesafe.py)，2026-11-12 模型阅读</sub>

- **[x402check](https://github.com/caiovicentino/jev-risk-check-provider)** — 面向 x402 Agent 和钱包的付款前风险检查服务：结合制裁名单、钓鱼情报、交易模拟和盗币工具包指纹，再用 Jev 的多个 noul、一个 choice 和一个 score 检查 Agent 所依据的内容里有没有被注入的指令。结论以签名证明的形式给出。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · caiovicentino · `TS` · `noul` · `choice` · `score` · 调用点 [`src/jev.ts`](https://github.com/caiovicentino/jev-risk-check-provider/blob/HEAD/src/jev.ts)，2026-10-24 模型阅读 · ⚠ `营销内容`</sub>

- **[actiongate-jev](https://github.com/omkarghugarkar007/actiongate-jev)** — 开源的智能体工具调用授权网关：确定性策略加 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · omkarghugarkar007 · `TS` · 调用点 [`packages/decision-provider/src/typesafe-jev.ts`](https://github.com/omkarghugarkar007/actiongate-jev/blob/HEAD/packages/decision-provider/src/typesafe-jev.ts)，2026-09-22 阅读</sub>

- **[agent-fastpath](https://github.com/abhishekswe/agent-fastpath)** — Jev MCP server：给编程智能体的决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · abhishekswe · `TS` · 调用点 [`packages/provider-typesafe/src/client.ts`](https://github.com/abhishekswe/agent-fastpath/blob/HEAD/packages/provider-typesafe/src/client.ts)，2026-09-22 阅读</sub>

- **[agent-gate-loop](https://github.com/Ripwords/agent-gate-loop)** — 可复用的 GitHub Action：由检查、AI 审查者与 Jev 共同把关的智能体修复循环。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ripwords · `TS` · 调用点 [`src/jev.ts`](https://github.com/Ripwords/agent-gate-loop/blob/HEAD/src/jev.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[agent-handoff-gate](https://github.com/zsoXi/agent-handoff-gate)** — 面向证据感知的智能体交接与有界工作续跑的实验性协议。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · zsoxi · `Py` · 调用点 [`tools/build_benchmark_prompts.py`](https://github.com/zsoXi/agent-handoff-gate/blob/HEAD/tools/build_benchmark_prompts.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `已归档`</sub>

- **[agent-reflex](https://github.com/psygreg/cardinal)** — OpenCode 插件，只把 System One 决策模型用于两类判断：shell 防护先用 noul 判断是否拦截命令，拿不准时再用 choice 判断风险（safe、risky、destructive 或 exfiltration）；置信度工具询问智能体的计划是否在原地打转。其余功能由嵌入模型完成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · psygreg · `TS` · `noul` · `choice` · 调用点 [`plugins/opencode/decision.ts`](https://github.com/psygreg/cardinal/blob/HEAD/plugins/opencode/decision.ts)，2026-12-03 模型阅读</sub>

- **[agentmailguard](https://github.com/ivanrvpereira/agentmailguard)** — 一个位于 AI 智能体与 Microsoft 365 或 Gmail 邮件和日历之间的守护进程：在智能体看到邮件之前，Jev 用是非题筛查每封邮件是否含提示注入或涉及账户安全，可用选择题挑选文件夹，并由策略决定每次写操作是执行、暂缓还是拒绝。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ivanrvpereira · `Go` · `noul` · `choice` · 调用点 [`internal/screening/screening.go`](https://github.com/ivanrvpereira/agentmailguard/blob/HEAD/internal/screening/screening.go)，2026-12-23 模型阅读</sub>

- **[agi-jev-containment](https://github.com/carlosedm10/agi-jev-containment)** — 本地 AI 智能体监控：链路级恶意智能体检测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · carlosedm10 · `Py` · 调用点 [`backend/app/classification/jev.py`](https://github.com/carlosedm10/agi-jev-containment/blob/HEAD/backend/app/classification/jev.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[AiWrangler](https://github.com/kodr-pro/AiWrangler)** — 一套护栏工具，依据项目自身的规范文档评判编程代理的计划和 diff：先运行确定性检查，再由 Jev 回答是非题、选择题和评分题，判断改动是否遵循协议规范、评审规则和已记录的裁决。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kodr-pro · `TS` · `noul` · `choice` · `score` · 调用点 [`src/jev/client.ts`](https://github.com/kodr-pro/AiWrangler/blob/HEAD/src/jev/client.ts)，2026-12-06 模型阅读</sub>

- **[android-jev](https://github.com/FZ2000/android-jev)** — 一个通过 adb 控制安卓手机的 MCP 工具：每一步先读取屏幕，再问 Jev 下一步的操作、目标和应用（choice），目标是否已完成，以及这一步是否后果重大、是否已获授权（noul），最后核对结果，再如实报告是否成功。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · FZ2000 · `Py` · `choice` · `noul` · 调用点 [`src/phone_control/jev.py`](https://github.com/FZ2000/android-jev/blob/HEAD/src/phone_control/jev.py)，2026-11-24 模型阅读</sub>

- **[AskJev](https://github.com/ranjan2829/AskJev)** — AskJev：适用于任意网站的 Jev 自动驾驶，并对不可逆的点击加一道防护（使用 TypeSafe System One，而不是 Claude）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ranjan2829 · `TS` · 调用点 [`mcp/src/jev-client.ts`](https://github.com/ranjan2829/AskJev/blob/HEAD/mcp/src/jev-client.ts)，2026-09-24 阅读</sub>

- **[assay-001](https://github.com/jourdanlabs/assay-001)** — ASSAY-001：对 Jev 校准度与类型安全宣称的独立、预注册验证。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jourdanlabs · `Py` · 调用点 [`harness/run.py`](https://github.com/jourdanlabs/assay-001/blob/HEAD/harness/run.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Blackrose](https://github.com/Dino-Kupinic/blackrose)** — 面向 LLM 应用的决策层，提供 Python 和 JavaScript 版本：它就模型的输入和输出向决策模型提出类型化问题（是非题、评分等级、封闭选项），在你自己的代码里套用你设定的置信度阈值，返回允许、复核或拦截及理由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Dino-Kupinic · `Py` · `noul` · `score` · `choice` · 调用点 [`packages/python/src/blackrose/providers/typesafe.py`](https://github.com/Dino-Kupinic/blackrose/blob/HEAD/packages/python/src/blackrose/providers/typesafe.py)，2026-11-28 模型阅读</sub>

- **[Bouncer](https://github.com/clownware/bouncer)** — 面向 Claude Code 工具调用的判断层：PreToolUse 钩子按你自己的 YAML 策略，就每次拟议的调用向 Jev 提出白话问题，例如某条命令是否会毁掉难以恢复的工作；推送策略则会问提交说明是否与改动相符、是否遗留了调试代码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · clownware · `TS` · `noul` · `choice` · `score` · 调用点 [`src/adapters/jev.ts`](https://github.com/clownware/bouncer/blob/HEAD/src/adapters/jev.ts)，2026-11-25 模型阅读</sub>

- **[bouncer](https://github.com/Faycall1l/bouncer)** — 一个研究原型：为实时聊天审核微调的类型化决策模型，一次推理即可回答消息违反了哪条给定规则、危害与热度评分以及越狱和升级检查，再由门控决定删除、放行或升级。它还以 Jev 的 /v1/systemone 请求格式提供服务。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · Faycall1l · `Py` · `choice` · `score` · `noul` · 引用文件 [`src/gatekeeper/serve.py`](https://github.com/Faycall1l/bouncer/blob/HEAD/src/gatekeeper/serve.py)，2026-12-22 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Building a Harness with Jev](https://www.langchain.com/blog/building-a-harness-with-jev)** — LangChain 的讲解兼集成实操：三种问题类型，加上模型路由、以及在高风险工具调用执行前拦截它。
  <sub>`文章` · Sydney Runkle, Hunter Lovell · `Py` · ⚠ `厂商自报数据`</sub>

- **[check-risk](https://github.com/moezubair/check-risk)** — 用确定性规则加 Jev 评估代码变更风险的 CLI 与 GitHub Action。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · moezubair · `TS` · 调用点 [`src/jev.ts`](https://github.com/moezubair/check-risk/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[claude-code-jev](https://github.com/RahulBalakavi/claude-code-jev)** — 经由 OpenRouter 为 Claude Code 提供实验性的 Jev 权限关卡，附可复现的延迟与成本基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · rahulbalakavi · `Py` · 调用点 [`src/jev_auto_mode/cli.py`](https://github.com/RahulBalakavi/claude-code-jev/blob/HEAD/src/jev_auto_mode/cli.py)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[claude-jev-advisor](https://github.com/delt96/jev-advisor)** — 一组向 Jev 提是非题的 Claude Code 钩子：一个在对话很长且工作告一段落时，于回合结束建议 /compact 或 /clear；另一个在命令将删除无法恢复的真实文件之前先询问。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · delt96 · `TS` · `noul` · 调用点 [`src/jev.ts`](https://github.com/delt96/jev-advisor/blob/HEAD/src/jev.ts)，2026-12-23 模型阅读</sub>

- **[claude-jev-plugin](https://github.com/dr-dimitru/claude-jev-plugin)** — 给 Claude Code 的 Jev 语义护栏。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · dr-dimitru · `TS` · 调用点 [`dist/client.d.ts`](https://github.com/dr-dimitru/claude-jev-plugin/blob/HEAD/dist/client.d.ts)，2026-09-22 阅读</sub>

- **[ClauJev](https://github.com/civalski/claujev)** — 让 Jev 在回复到达你之前检查 Claude 工作的 Claude Code 插件：用 score 和 noul 把本轮真实的 git diff 与 Claude 自称做了的事对比，看起来没做完就让它回去补完；Jev 还会给每个请求打分以建议推理强度，并为子智能体选路由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · civalski · `JS` · `choice` · `score` · `noul` · 调用点 [`plugins/claujev/hooks/claujev.mjs`](https://github.com/civalski/claujev/blob/HEAD/plugins/claujev/hooks/claujev.mjs)，2026-11-10 模型阅读</sub>

- **[Clefmail for Google Cloud](https://github.com/dctanner/clefmail-gcloud)** — 一个部署在 Google Cloud 上的 Gmail 自动分拣工具：每来一封新邮件，就就你设定的去向向决策模型提一个选择题，比如归档标签、留在收件箱、疑似钓鱼或核验发件人，然后归档、存档或暂扣邮件；Jev 是三种可选模型之一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dctanner · `TS` · `choice` · 调用点 [`src/classifier.ts`](https://github.com/dctanner/clefmail-gcloud/blob/HEAD/src/classifier.ts)，2026-12-08 模型阅读 · ⚠ `无许可证`</sub>

- **[ComfyUI System One](https://github.com/dante01yoon/ComfyUI-SystemOne)** — ComfyUI 自定义节点：根据类型化判断为工作流分支，比如提示词想要哪种风格、是否对儿童过于血腥、是否提到了真实人物；用一个下拉框就能在 Jev、Laya 和 Cloudflare 的 Clef 之间切换后端。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · dante01yoon · `Py` · `choice` · `noul` · `score` · 调用点 [`systemone/backends.py`](https://github.com/dante01yoon/ComfyUI-SystemOne/blob/HEAD/systemone/backends.py)，2026-11-11 模型阅读</sub>

- **[construct-auto-classifier](https://github.com/godspede/construct-auto-classifier)** — 面向 AI 编码智能体 shell 命令的安全关卡（OpenCode、Antigravity）：先用快速的结构规则，再交给 TypeSafe Jev 判断。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · godspede · `TS` · 调用点 [`src/classifier/jev-client.ts`](https://github.com/godspede/construct-auto-classifier/blob/HEAD/src/classifier/jev-client.ts)，2026-09-24 阅读</sub>

- **[daf-jev](https://github.com/docxology/daf-jev)** — 可组合的 Python 工具包：问题构造器、置信闸门等。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · docxology · `Py` · 调用点 [`src/daf_jev/client.py`](https://github.com/docxology/daf-jev/blob/HEAD/src/daf_jev/client.py)，2026-09-22 阅读</sub>

- **[Decision Model Benchmark](https://github.com/MuShan-bit/decision-moderation-bench)** — 一个零依赖的跑分台，让多个 System One 决策模型在同样的内容审核和视觉数据集上作答，比较准确率、F1、混淆矩阵、校准和延迟。经 TypeSafe 网关调用的 Jev 是其中一个提供方，其余还有阿里云 decision-model、StartLux、Cloudflare Clef 和 Kairos。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · MuShan-bit · `JS` · `choice` · 调用点 [`server/lib/env.mjs`](https://github.com/MuShan-bit/decision-moderation-bench/blob/HEAD/server/lib/env.mjs)，2026-12-13 模型阅读</sub>

- **[Decision Models as Guardrails](https://dm-as-guardrails.raxitlabs.com)** — 让 Jev 1.13.0、Jev 1.14.0 及其他 17 个系统（包括 Bedrock Guardrails）回答同样的 9,975 条带标注的护栏检查，分为六个套件。Jev 以 noul 回答每条检查，概率达到 0.5 或以上即拦截，不对任何模型单独调参。报告平衡准确率（含 95% 区间）以及按公开价格计算的每 1,000 次检查的美元成本。 <sub>(机翻)</sub>
  <sub>`基准测试` · raxIT Labs · `Py` · `noul` · `score` · 调用点 [`benchmark/goldrails_bench/systemone.py`](https://github.com/raxITlabs/decision-models-as-guardrails/blob/HEAD/benchmark/goldrails_bench/systemone.py) · ⚠ `作者自荐`</sub>

- **[Doppio](https://github.com/bigai-nlco/doppio)** — 一个 macOS 全双工语音智能体，边说边听，并在你的应用里操作。Jev 结合截图，从屏幕上的候选项（或「无」）中选出下一步桌面操作，判断请求要达成什么，并放行或拒绝有风险的输入；Jev 不确定时由推理大模型裁决。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bigai-nlco · `Py` · `choice` · 调用点 [`doppio/providers/choices.py`](https://github.com/bigai-nlco/doppio/blob/HEAD/doppio/providers/choices.py)，2026-12-31 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[DOXA](https://github.com/docwilde/doxa)** — 一个面向编程智能体的 Rust 终端工作区：每个回合开始时，Jev 根据所有者写的描述选出由哪个已配置的模型或智能体 CLI 处理；在智能体编队中，Jev 还能用是非题审查每条同伴消息是否越界、是否要求改变权限、是否涉及密钥、是否需要人工复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · docwilde · `Rs` · `choice` · `noul` · 调用点 [`rust/doxa-router/src/lib.rs`](https://github.com/docwilde/doxa/blob/HEAD/rust/doxa-router/src/lib.rs)，2026-11-28 模型阅读</sub>

- **[dsh-auto-review-jev](https://github.com/xlennart/dsh-auto-review-jev)** — 一个 DeepSeek Harness 权限模式：每次工具调用前，Jev 用选择题判断该请求是否得到用户授权、该操作风险有多高，使普通项目工作自动进行，高风险操作需确认或被拒绝。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · xlennart · `JS` · `choice` · 调用点 [`lib/reviewer.js`](https://github.com/xlennart/dsh-auto-review-jev/blob/HEAD/lib/reviewer.js)，2026-12-21 模型阅读</sub>

- **[dsh-jev-advisor](https://github.com/gordan-code/dsh-jev-advisor)** — DeepSeek Harness 插件，把 Jev 的第二意见展示给你而不是智能体：对智能体的选择题给出推荐选项和概率，对工具审批建议“允许一次”或“拒绝”并附风险分，对计划给出就绪程度。在你采纳之前，什么都不会提交给 DeepSeek Harness。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · gordan-code · `JS` · `choice` · `noul` · `score` · 调用点 [`src/index.js`](https://github.com/gordan-code/dsh-jev-advisor/blob/HEAD/src/index.js)，2026-11-18 模型阅读</sub>

- **[dsh-jev-decide](https://github.com/nanami-0713/dsh-jev-decide)** — DSH 插件：把 Jev 注册成一个智能体工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · nanami-0713 · `JS` · 调用点 [`lib/index.js`](https://github.com/nanami-0713/dsh-jev-decide/blob/HEAD/lib/index.js)，2026-09-22 阅读</sub>

- **[dsh-jev-guard](https://github.com/7starsseeker/dsh-jev-guard)** — 一个面向 DeepSeek Harness 的执行前安全阀：命令运行前先过静态规则和只读预筛，再由 Jev 回答一个是非题，即该命令是否会不可逆地删除或覆盖真实数据，两道阈值决定放行、改写还是拦截。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · 7starsseeker · `JS` · `noul` · 调用点 [`lib/gate.js`](https://github.com/7starsseeker/dsh-jev-guard/blob/HEAD/lib/gate.js)，2026-11-29 模型阅读</sub>

- **[Edward](https://github.com/VeridicalTech/Edward)** — 给无人值守运行的编码智能体用的监督器：规则监视事件流，一组探测问题在一次批量请求里用 choice 问 Jev 智能体的行为轨迹是否仍然正常；随后由代码决定让它继续、暂停、取消还是阻止，每个决定都附带签名回执。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · VeridicalTech · `Py` · `choice` · `noul` · 调用点 [`edward/backends.py`](https://github.com/VeridicalTech/Edward/blob/HEAD/edward/backends.py)，2026-11-09 模型阅读</sub>

- **[ego-jev-ultrafast](https://github.com/shikaizhong-design/ego-jev-ultrafast)** — Jev 驱动你的轻量浏览器：每步一次类型化选择请求，单文件零依赖。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · shikaizhong-design · `JS` · 调用点 [`jego.js`](https://github.com/shikaizhong-design/ego-jev-ultrafast/blob/HEAD/jego.js)，2026-09-22 阅读</sub>

- **[FeedGate](https://github.com/zsoxi/feedgate)** — 一个过滤社交信息流噪音的 Chrome 扩展：对每条帖子向 Jev 询问是否属于不受欢迎的广告、信息流垃圾、诱导互动、低信息量内容或疑似诈骗，只有超过明确阈值才可撤销地隐藏；仅仅带有推广性质不构成隐藏理由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zsoxi · `JS` · `noul` · 调用点 [`src/typesafe.js`](https://github.com/zsoxi/feedgate/blob/HEAD/src/typesafe.js)，2026-12-16 模型阅读</sub>

- **[Footwork](https://github.com/Tom-R-Main/Footwork)** — 经过验证的浏览器智能体：在任意 LLM 浏览器智能体前加一道便宜的 Jev 防护（经证据检查的完成判断、破坏性操作关卡）。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tom-r-main · `Py` · 调用点 [`jevdual/evals/runner.py`](https://github.com/Tom-R-Main/Footwork/blob/HEAD/jevdual/evals/runner.py)，2026-09-24 阅读</sub>

- **[github-issue-classification-using-jev](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev)** — 基于 Jev 的 GitHub issue 分类器。 <sub>(机翻)</sub>
  <sub>`开源项目` · kalyanm45 · `Py` · 调用点 [`src/ghtriage/adapters/typesafe.py`](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev/blob/HEAD/src/ghtriage/adapters/typesafe.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[GoodHunch](https://github.com/onlydole/goodhunch)** — 一组面向维护者、以确定性检查为先的 GitHub Actions 工具：分诊安全报告、检查依赖更新的供应链风险，并发现与代码改动脱节的文档；普通代码无法判断时，每个工具并行向 Jev 提出几个具体的是非题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · onlydole · `TS` · `noul` · 调用点 [`packages/core/src/client.ts`](https://github.com/onlydole/goodhunch/blob/HEAD/packages/core/src/client.ts)，2026-12-28 模型阅读</sub>

- **[grok-jev-guard](https://github.com/0xwhrari/grok-jev-guard)** — Grok Bot 的类型化预检与审批层：硬性边界由本地策略掌控，模糊情况交给 Jev 判断，Grok Bot 只在返回的范围内执行。 <sub>(机翻)</sub>
  <sub>`开源项目` · 0xwhrari · `Py` · 调用点 [`src/grok_jev_guard/jev.py`](https://github.com/0xwhrari/grok-jev-guard/blob/HEAD/src/grok_jev_guard/jev.py)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[guard-jev](https://github.com/NorbertBodziony/guard-jev)** — 一个文本审核演示：一次 systemOne 调用并行检查七个 Noul 风险项和一个严重程度 Score，最终结论由代码按策略阈值计算。 <sub>(机翻)</sub>
  <sub>`开源项目` · norbertbodziony · `TS` · 调用点 [`app/api/moderate/route.ts`](https://github.com/NorbertBodziony/guard-jev/blob/HEAD/app/api/moderate/route.ts)，2026-09-24 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[guardrail-chatbot-jev](https://github.com/Nhat-Nguyet/guardrail-chatbot-jev)** — 一个支持 Python、TypeScript 和 Go 的聊天机器人防护库：Jev 按对应 MLCommons AILuminate、Llama Guard 和 OWASP 的 18 个风险类别判断每轮用户输入和回复，三种语言给出相同裁决：拦截、排队人工复核或放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Nhat-Nguyet · `Py` · `TS` · `Go` · `noul` · `choice` · `score` · 调用点 [`python/src/guardrail_chatbot_jev/client.py`](https://github.com/Nhat-Nguyet/guardrail-chatbot-jev/blob/HEAD/python/src/guardrail_chatbot_jev/client.py)，2026-12-20 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[heist-one](https://github.com/AbdelStark/heist-one)** — 可观测的浏览器潜行游戏：Jev 做类型化的守卫判断，确定性代码掌管世界规则。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · abdelstark · `TS` · 调用点 [`apps/server/src/jev.ts`](https://github.com/AbdelStark/heist-one/blob/HEAD/apps/server/src/jev.ts)，2026-09-22 阅读</sub>

- **[hermes-jev](https://github.com/DoGMaTiiC/hermes-jev)** — 两个 Hermes Agent 插件：jev-judge 在 terminal、write_file 和 patch 调用前把关，问 Jev 这次调用是否具破坏性、是否外泄数据（noul）以及影响多大（score）；jev-skill-router 在模型调用前问 Jev 哪一个技能值得加载（choice）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · DoGMaTiiC · `Py` · `noul` · `score` · `choice` · 调用点 [`plugins/jev-judge/jev.py`](https://github.com/DoGMaTiiC/hermes-jev/blob/HEAD/plugins/jev-judge/jev.py)，2026-11-15 模型阅读 · ⚠ `无许可证`</sub>

- **[Hiep Paseo plugins](https://github.com/hieppp/hiep-paseo-plugin)** — Paseo 智能体应用的一组插件，其中三个用到 Jev：一个权限门，用 noul 判断 shell 命令是否只读，用 choice 决定允许、拒绝还是交给你；一个编排器，把委派的任务路由到某个模型和推理强度；以及一个 MCP 评估工具。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hieppp · `TS` · `noul` · `choice` · 调用点 [`plugins/jev-permission-gate/server/jev-worker.ts`](https://github.com/hieppp/hiep-paseo-plugin/blob/HEAD/plugins/jev-permission-gate/server/jev-worker.ts)，2026-11-10 模型阅读 · ⚠ `无许可证`</sub>

- **[honest-jev](https://github.com/bitskc/honest-jev)** — 一套面向编码代理的防护钩子和技能：本地规则直接拦截危险命令，不调用模型；可选的自托管 MCP 工具箱则让 Jev 判断命令风险、为任务选择模型档位，并检查“已完成、已测试”之类的说法是否有证据支撑。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bitskc · `JS` · `noul` · `choice` · `score` · 调用点 [`server/src/kit/jev.mjs`](https://github.com/bitskc/honest-jev/blob/HEAD/server/src/kit/jev.mjs)，2026-12-07 模型阅读</sub>

- **[hookgate](https://github.com/Allan-Nava/hookgate)** — Claude Code 和 Codex CLI 钩子：PreToolUse 关卡询问 Jev 某条 shell 命令应允许、询问还是拒绝，Stop 关卡询问完成声明是否有实际工作支撑；有把握的答案直接执行，不确定的交给人类。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Allan-Nava · `JS` · `choice` · `noul` · 调用点 [`bin/lib/jev.mjs`](https://github.com/Allan-Nava/hookgate/blob/HEAD/bin/lib/jev.mjs)，2026-12-30 模型阅读</sub>

- **[hsom](https://github.com/gi-dellav/hsom)** — 一个严格白名单的执行框架，运行由 Jev 选出的 shell 命令：沿着 environment.toml 定义的决策树，Jev 依次选出命令、子命令、参数和路径槽（选择题和是非题）；只读操作直接运行，写入或破坏性操作需要确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gi-dellav · `Py` · `choice` · `noul` · 调用点 [`src/hsom/questions.py`](https://github.com/gi-dellav/hsom/blob/HEAD/src/hsom/questions.py)，2026-11-28 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[hush](https://github.com/emreozyoruk/hush)** — 不确定时保持沉默的 issue 分拣：校准过的标签，含垃圾与重复检测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · emreozyoruk · `JS` · 调用点 [`src/jev.js`](https://github.com/emreozyoruk/hush/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[JADE (Adaptive Decision Governance)](https://github.com/vahidkaargar/jade-decision-governance)** — 一个位于 Claude Code 与 Jev 之间的运行时，防止编程智能体把模型的答案当作许可：它向 Jev 询问某个动作是否正确，记录每次调用，并由策略规则而非概率决定是否继续。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · vahidkaargar · `Py` · `choice` · `score` · `noul` · 调用点 [`jade/adapter.py`](https://github.com/vahidkaargar/jade-decision-governance/blob/HEAD/jade/adapter.py)，2027-01-01 模型阅读</sub>

- **[jev (Claude Code plugin, zachshallbetter)](https://github.com/zachshallbetter/claude-jev)** — 一个 Claude Code 插件：用预设或你自己的问题，借助 Jev 对大批文本进行分类、分诊、标记或打分；用标注样本校准阈值；还可选择为每条提示估计规模以推荐模型，并自动批准 Jev 确信属于常规操作的 Bash 命令。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · zachshallbetter · `Py` · `choice` · `noul` · `score` · 调用点 [`skills/jev/scripts/jev.py`](https://github.com/zachshallbetter/claude-jev/blob/HEAD/skills/jev/scripts/jev.py)，2026-12-16 模型阅读</sub>

- **[Jev Advisor (orca-jev-advisor)](https://github.com/ab2webco/orca-jev-advisor)** — 一个 Orca Lab 插件（附 Claude Code 适配器），在代理执行每条命令之前做出判断：它问 Jev 团队策略是否覆盖该命令、是否容易撤销、影响是否会离开本机、出错后果有多严重，并为任务复杂度打分以分派模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ab2webco · `TS` · `choice` · `noul` · `score` · 调用点 [`src/core/decisions.ts`](https://github.com/ab2webco/orca-jev-advisor/blob/HEAD/src/core/decisions.ts)，2026-12-02 模型阅读 · ⚠ `无许可证` `厂商自报数据`</sub>

- **[Jev as an LLM Safety Guardrail](https://github.com/anrgusc/llm-safe-jev)** — 一篇关于用 Jev 作为 LLM 安全护栏的论文的复现仓库：Jev 用是非题判断提示和回复是否有害，研究比较不同阈值下的输入过滤、选择性输出审查和过度拒答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`落地案例` · anrgusc · `Py` · `noul` · 调用点 [`src/jev_repro/protocol.py`](https://github.com/anrgusc/llm-safe-jev/blob/HEAD/src/jev_repro/protocol.py)，2026-12-21 模型阅读</sub>

- **[Jev by Example](https://github.com/ReallyArtificial/jev-by-example)** — 十个可运行的 JavaScript 智能体决策，一个文件一个：新记忆与旧记忆冲突时该改还是该留、工具返回 200 是否真的完成了任务、写入超时后该重试还是该对账、上下文分块在预算内如何取舍、压缩后的交接是否丢掉了某条禁令。Jev 只回答带类型的问题，阈值和最终提案由普通代码决定。
  <sub>`开源项目` · Really Artificial · `JS` · `choice` · `score` · `noul` · 调用点 [`src/client.mjs`](https://github.com/ReallyArtificial/jev-by-example/blob/HEAD/src/client.mjs)，2026-09-22 阅读 · ⚠ `疑似 AI 生成`</sub>

- **[Jev Eye](https://github.com/bismawy/pi-jev-eye)** — Pi 编程智能体的一个监督器：正则规则在本地拦下破坏性命令和泄露的密钥；每份至少 10 行的改动都交给 Jev，用 noul 判断其中是否有偷懒的桩代码或未完成的工作，在需审查的轮次还会问它是否满足了请求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bismawy · `TS` · `noul` · 调用点 [`extensions/gate.ts`](https://github.com/bismawy/pi-jev-eye/blob/HEAD/extensions/gate.ts)，2026-11-25 模型阅读</sub>

- **[Jev for QA / SDET demos](https://github.com/gauravkhuraana/jev-qa-demos)** — 面向测试人员的 Jev 视频演示代码，经 Vercel AI Gateway 和 AI SDK 调用：按根因（choice）、对发布的影响（score）以及重试能否通过（noul）分诊失败的 CI 测试，并用 noul 审查智能体要执行的命令、检查 RAG 回答是否有依据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · gauravkhuraana · `TS` · `choice` · `score` · `noul` · 调用点 [`src/lib/triage.ts`](https://github.com/gauravkhuraana/jev-qa-demos/blob/HEAD/src/lib/triage.ts)，2026-11-20 模型阅读 · ⚠ `无许可证`</sub>

- **[JEV Fuse](https://github.com/0xshikhar/jev-fuse)** — 位于编码智能体和决策模型之间的代理，把概率变成动作。Shell 命令先过禁止名单和允许名单；其余命令要回答四个 noul（是否毁掉数据或历史、泄露密钥、削弱安全），落在不确定区间的就去问用户。它的 MCP 工具还能做路由和上下文裁剪。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0xshikhar · `Py` · `noul` · `choice` · 调用点 [`src/jevfuse/provider/jev.py`](https://github.com/0xshikhar/jev-fuse/blob/HEAD/src/jevfuse/provider/jev.py)，2026-11-22 模型阅读</sub>

- **[Jev Mail Triage for Proton Mail](https://github.com/soderlind/jev-mail-triage)** — 一个 Mac 工具，通过 Proton Mail Bridge 读取 Proton Mail 新邮件，并就每封邮件询问 Jev 两个问题：是否为不请自来的垃圾邮件，是否为诈骗或钓鱼；默认只记录答案，只有开启后才把邮件移到复核文件夹。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · soderlind · `Py` · `noul` · 调用点 [`src/jev_mail_triage/classifier.py`](https://github.com/soderlind/jev-mail-triage/blob/HEAD/src/jev_mail_triage/classifier.py)，2026-12-29 模型阅读</sub>

- **[Jev Moderation for Laravel](https://github.com/phoenix1331/laravel-jev-moderation)** — 一个在保存时审核 Eloquent 模型内容的 Laravel 扩展包：它就一组风险内容类别向 Jev 提一个选择题，按各类别的概率决定内容放行、等待人工审核还是拦截，并以只追加的方式记录每次检查和复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · phoenix1331 · `PHP` · `choice` · 调用点 [`src/Drivers/JevDriver.php`](https://github.com/phoenix1331/laravel-jev-moderation/blob/HEAD/src/Drivers/JevDriver.php)，2026-12-07 模型阅读</sub>

- **[Jev Paper Trader](https://github.com/MojoAI-King/jev-paper-trader)** — 用虚拟的 10 万美元在真实的 Polymarket 和 Kalshi 预测市场上模拟交易：Jev 对每个市场回答五道是非题（是否结算为 YES、是否为 NO、规则是否清楚、信息是否足够、结果是否已定），只有 policy.json 的每道关卡都通过才下虚拟注。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · MojoAI-King · `Py` · `noul` · 调用点 [`papertrade/judge.py`](https://github.com/MojoAI-King/jev-paper-trader/blob/HEAD/papertrade/judge.py)，2026-11-30 模型阅读 · ⚠ `无许可证` `厂商自报数据`</sub>

- **[Jev Router](https://github.com/AIAnytime/Jev-Router)** — OpenAI 兼容的路由器：在一次调用里问 Jev 哪个候选模型适合这个请求（choice）、请求有多难（score）、是否需要前沿模型（noul）以及任务类型（choice），可选再问护栏类 noul 和哪些工具相关；然后由策略引擎选定模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · AIAnytime · `Py` · `choice` · `score` · `noul` · 调用点 [`jev_router/engine/jev_client.py`](https://github.com/AIAnytime/Jev-Router/blob/HEAD/jev_router/engine/jev_client.py)，2026-11-13 模型阅读</sub>

- **[Jev skills for Claude Code, Codex, Cursor and Grok](https://github.com/aitofy-dev/jev-awesome-skills)** — 一个面向编程智能体的 Jev 技能 npm 包，基于同一个客户端：由 Jev 判断是继续、询问用户还是停下，并用同样的判断来选技能、拦截命令、核实说法、分拣记录或审查 diff。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · aitofy-dev · `TS` · `choice` · `noul` · `score` · 调用点 [`src/defaults.ts`](https://github.com/aitofy-dev/jev-awesome-skills/blob/HEAD/src/defaults.ts)，2026-12-12 模型阅读</sub>

- **[Jev vs. the right baselines](https://github.com/ickma2311/jev-baselines-eval)** — 两项预注册的独立研究：Jev 以 choice 在 CLINC150 和 Banking77 上分类客户意图，作为升级级联的关卡，与小型和前沿大模型以及有监督编码器对比；第二项研究检验在提示注入下，Jev 的置信度能否区分被劫持的决策和抵抗住的决策。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ickma2311 · `Py` · `choice` · `noul` · 调用点 [`code/common.py`](https://github.com/ickma2311/jev-baselines-eval/blob/HEAD/code/common.py)，2026-11-10 模型阅读</sub>

- **[Jev X Blocker](https://github.com/bit-cook/Jev-X-Blocker)** — 一个过滤 X 回复区噪音和骚扰的 Chrome 扩展：对每条回复，按你设定的每条规则（如垃圾信息、钓鱼引流或辱骂）向 Jev 提一个是非题，隐藏符合的内容，按语义而不是关键词判断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bit-cook · `JS` · `noul` · 调用点 [`src/shared/core.js`](https://github.com/bit-cook/Jev-X-Blocker/blob/HEAD/src/shared/core.js)，2026-12-08 模型阅读</sub>

- **[jev-agent-authorization](https://github.com/kinde-starter-kits/jev-agent-authorization)** — 面向 MCP 工具调用的 Jev 智能体授权：结合 Kinde 的身份与权限，以及 Jev 的类型化校准决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kinde-starter-kits · `TS` · 调用点 [`convex/jev/client.ts`](https://github.com/kinde-starter-kits/jev-agent-authorization/blob/HEAD/convex/jev/client.ts)，2026-09-24 阅读</sub>

- **[jev-audio-beeper](https://github.com/santos-sanz/jev-audio-beeper)** — 用 Jev 类型化决策加 ffmpeg 实现的低延迟音频消音原型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · santos-sanz · `TS` · 调用点 [`index.ts`](https://github.com/santos-sanz/jev-audio-beeper/blob/HEAD/index.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-benchmark](https://github.com/themsquared/jev-benchmark)** — TypeSafe AI Jev 在智能体工具调用风险分类上的可复现基准：准确率、延迟，以及其置信度是否可信。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · themsquared · `Py` · 调用点 [`bench.py`](https://github.com/themsquared/jev-benchmark/blob/HEAD/bench.py)，2026-09-24 阅读</sub>

- **[jev-browser-use (imanshu03)](https://github.com/imanshu03/jev-browser-use)** — 根据自然语言指令自动操作浏览器：由 Jev 选择每一次点击、要填的字段和答案，代码在执行前检查置信度、风险和页面是否最新。它提供命令行、Claude Code 与 Codex 插件、可自我修复的抓取器，以及由 Jev 录制一次、之后由代码回放的 YAML 网页测试。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · imanshu03 · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/core/src/jev.ts`](https://github.com/imanshu03/jev-browser-use/blob/HEAD/packages/core/src/jev.ts)，2026-12-13 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-browser-wingman](https://github.com/coderexpert123/jev-browser-wingman)** — 在真实、已登录的 Chromium 里接手智能体浏览器操作的 MCP 服务器：每一步由 Jev 用 choice 选出动作类型、元素、填写的值或按键，并用 noul 判断目标是否已完成、是否受阻、是否要求登录、下一步是否会做出无法撤销的提交；拿不准时把这一步交回给智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · coderexpert123 · `TS` · `choice` · `noul` · 调用点 [`src/core/questions.ts`](https://github.com/coderexpert123/jev-browser-wingman/blob/HEAD/src/core/questions.ts)，2026-11-09 模型阅读</sub>

- **[jev-carryforward](https://github.com/dharun-cohere/jev-carryforward)** — 把上一轮会话知道的东西，对照这一轮正在做的事打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · dharundp6 · `TS` · 调用点 [`src/gateway.ts`](https://github.com/dharun-cohere/jev-carryforward/blob/HEAD/src/gateway.ts)，2026-09-22 阅读</sub>

- **[jev-certify](https://github.com/nikkoxgonzales/jev-certify)** — 给 Jev 的有限样本保证：用保形风险控制把校准概率转成可证的约束。 <sub>(机翻)</sub>
  <sub>`基准测试` · nikkoxgonzales · `Py` · 调用点 [`jev_certify/analysis.py`](https://github.com/nikkoxgonzales/jev-certify/blob/HEAD/jev_certify/analysis.py)，2026-09-22 阅读</sub>

- **[jev-cognitive-mcp](https://github.com/zhand333/jev-cognitive-mcp)** — 为编程智能体提供建议性检查的 MCP 服务器：先用正则规则筛查命令和密钥，再由 Jev 以 noul 判断命令是否具破坏性、是否外泄数据或泄露密钥，为任务选择模型档位，审查声称已完成的工作并重排候选；由离线代码权衡是否上报。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · zhand333 · `Py` · `noul` · `choice` · `score` · 调用点 [`jev_kit/core.py`](https://github.com/zhand333/jev-cognitive-mcp/blob/HEAD/jev_kit/core.py)，2026-12-10 模型阅读 · ⚠ `营销内容`</sub>

- **[jev-compactor](https://github.com/edwardyen724-g/jev-compactor)** — 不做摘要的智能体上下文压缩：Jev 判断每条消息与当前目标的相关性，无关消息被原样删除；同一次调用还会标记破坏性命令、数据外泄、反复空转和目标偏移。提供库、命令行和 MCP 服务器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · edwardyen724-g · `TS` · `noul` · `choice` · `score` · 调用点 [`packages/jev-compactor/src/jev.ts`](https://github.com/edwardyen724-g/jev-compactor/blob/HEAD/packages/jev-compactor/src/jev.ts)，2026-12-19 模型阅读</sub>

- **[jev-decision-gate](https://github.com/iDiagoValeta/jev-decision-gate)** — 一个面向 OpenCode 智能体的权限闸门：常规工具调用直接放行，命中本地黑名单的命令被拒绝，其余调用连同对话目标交给 Jev，由它在允许、拒绝或交给人工之间选择，并判断这一步是否安全、风险有多高。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · iDiagoValeta · `Py` · `choice` · `noul` · `score` · 调用点 [`src/jev_gate/schemas.py`](https://github.com/iDiagoValeta/jev-decision-gate/blob/HEAD/src/jev_gate/schemas.py)，2026-11-29 模型阅读</sub>

- **[jev-decisions](https://github.com/bojansandhaus/jev-decisions-hermes)** — 给 Hermes 及其他智能体的 Jev 决策插件：工具风险审查与人工批准。 <sub>(机翻)</sub>
  <sub>`插件` · bojansandhaus · `Py` · 调用点 [`jev_client.py`](https://github.com/bojansandhaus/jev-decisions-hermes/blob/HEAD/jev_client.py)，2026-09-22 阅读</sub>

- **[jev-dev](https://github.com/n-yokomachi/jev-dev)** — 把同一句话同时交给 Jev 和 LLM 判定，在一屏内对比情绪波动值与响应速度（日语）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · n-yokomachi · `TS` · 调用点 [`scripts/probe-jev.ts`](https://github.com/n-yokomachi/jev-dev/blob/HEAD/scripts/probe-jev.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-dev-harness](https://github.com/jev-merge-queue-lab/jev-dev-harness)** — 一个把 Jev 接入编程代理工作流的开发者工具集：其工具守卫询问一条 shell 命令属于哪一类、是否需要人工确认以及破坏性有多大，其他模块还负责为上下文排序和审查补丁。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · celolopes · `TS` · `choice` · `noul` · `score` · 调用点 [`src/tool-guard/evaluator.ts`](https://github.com/jev-merge-queue-lab/jev-dev-harness/blob/HEAD/src/tool-guard/evaluator.ts)，2026-12-06 模型阅读</sub>

- **[jev-gate](https://github.com/MongLong0214/jev-gate)** — 不是每个编程任务都需要你最好的模型：实验性的 Jev 模型路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · monglong0214 · `TS` · 调用点 [`src/jev.ts`](https://github.com/MongLong0214/jev-gate/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[jev-gates](https://github.com/rashedInt32/jev-gates)** — 给 Claude Code 的六道校准闸门：规则、范围、意图、完成度等。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · rashedint32 · `JS` · 调用点 [`lib/jev.mjs`](https://github.com/rashedInt32/jev-gates/blob/HEAD/lib/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-guard](https://github.com/ClemensSchartmueller/jev-guard)** — 面向 Claude Code、Codex CLI 与 Antigravity 的跨智能体安全关卡：拦截 shell 执行、文件写入和补丁，先做快速的本地边界检查，再让 Jev 判断影响范围、可逆性与破坏性。 <sub>(机翻)</sub>
  <sub>`插件` · clemensschartmueller · `Go` · 调用点 [`pkg/evaluator/typesafe.go`](https://github.com/ClemensSchartmueller/jev-guard/blob/HEAD/pkg/evaluator/typesafe.go)，2026-09-24 阅读</sub>

- **[jev-guard](https://github.com/CMaintz/jev-guard)** — 在 LLM 智能体的工具调用执行前，交给 TypeSafe AI 的 Jev 审核——放行、阻止或挂起，不确定时安全失败。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cmaintz · `TS` · 调用点 [`src/providers/typesafe.ts`](https://github.com/CMaintz/jev-guard/blob/HEAD/src/providers/typesafe.ts)，2026-09-24 阅读 · ⚠ `已归档`</sub>

- **[jev-guard](https://github.com/klauswg/jev-guard)** — 面向交易所充值与提现的实时风险分诊网关——Jev（TypeSafe System One）只负责分诊，裁决另有机制。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · klauswg · `Java` · 调用点 [`src/main/java/com/jevguard/eval/EvalRunner.java`](https://github.com/klauswg/jev-guard/blob/HEAD/src/main/java/com/jevguard/eval/EvalRunner.java)，2026-09-24 阅读</sub>

- **[jev-guard](https://github.com/muratcakmak/jev-guard)** — 为 Claude Code 提供概率评分的护栏：拒绝违反规则的修改和未经要求的部署，并把文档路由到合适的位置。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · muratcakmak · `TS` · 调用点 [`scripts/jev-lint.ts`](https://github.com/muratcakmak/jev-guard/blob/HEAD/scripts/jev-lint.ts)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-guardbench](https://github.com/dfranco-projects/jev-guardbench)** — 测试 Jev 能否取代检查智能体消息的 LLM 评审，检查个人信息、提示注入以及有害的请求或回复：每条策略一个 noul，或按拆分出的条件各一个，在 7,925 条公开数据上以及 google-adk 智能体内运行，对比 Gemini Flash 和 Claude Haiku 评审。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · dfranco-projects · `Py` · `noul` · 调用点 [`src/guardbench/guards/systemone.py`](https://github.com/dfranco-projects/jev-guardbench/blob/HEAD/src/guardbench/guards/systemone.py)，2026-11-18 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-guardrails](https://github.com/deepansh-saxena/jev-guardrails)** — 一个模拟运营商客服智能体，用同样的 25 条规则和阈值把护栏做了两遍（LLM 评判和 Jev），再在 51 个带标注的案例上对比。Jev 在一次请求中为每条规则回答一个 noul，用 choice 判断范围和受理部门，并对每次工具调用给出允许、确认或拦截。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · deepansh-saxena · `Py` · `noul` · `choice` · 调用点 [`tlife_agent/guardrails/backends/jev_backend.py`](https://github.com/deepansh-saxena/jev-guardrails/blob/HEAD/tlife_agent/guardrails/backends/jev_backend.py)，2026-11-19 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-harness](https://github.com/Talya1412/jev-harness)** — 十四个软件包，把 Jev 接入代理框架（Oh My Pi、Pi、Claude Code 和任意 MCP 客户端）、GitHub Actions、命令行工具和 VS Code 扩展，核心是 23 种模式：破坏性命令拦截、技能和思考力度路由、工具挑选、排序、注入检查和步骤校验。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Talya1412 · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/core/src/patterns.ts`](https://github.com/Talya1412/jev-harness/blob/HEAD/packages/core/src/patterns.ts)，2026-12-02 模型阅读 · ⚠ `厂商自报数据` `已归档`</sub>

- **[jev-hooks (commit reviewer)](https://github.com/7hemas7er/jev-hooks)** — 一个审查每次 git commit 的 Claude Code 插件：把 diff 切成块，由 Jev 回答检查文件中的问题，再由策略文件把概率转为拦截、安全审查、小问题或合并。可选的路由器根据七个问题设定每一轮的推理强度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · 7hemas7er · `TS` · `noul` · `choice` · `score` · 调用点 [`src/core/backend.ts`](https://github.com/7hemas7er/jev-hooks/blob/HEAD/src/core/backend.ts)，2026-12-23 模型阅读</sub>

- **[jev-hooks (nine Claude Code hooks)](https://github.com/austpryb/jev-hooks)** — 九个 Claude Code 钩子，向 Jev 提出有界问题：某条 shell 命令是否危险到需要询问、哪些提示和结论必须在压缩后保留，以及其他原本由框架自行信任的关卡。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · austpryb · `Py` · `choice` · `score` · `noul` · 调用点 [`lib/jev.py`](https://github.com/austpryb/jev-hooks/blob/HEAD/lib/jev.py)，2026-12-30 模型阅读</sub>

- **[jev-laya-dsh](https://github.com/alexdoandev/jev-laya-dsh)** — 并非 Jev：基于开源模型 Laya、为 DeepSeek Harness 智能体加上的本地 System One 层。每一步之前，它问一个任务类型的 choice、一个是否需要动代码的 noul 和一个紧急程度的 score；有风险的工具调用之前，再用三个 noul 问它是否具有破坏性、是否不可逆、是否影响全局。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · alexdoandev · `JS` · 引用文件 [`packages/dsh-jev-router/lib/index.js`](https://github.com/alexdoandev/jev-laya-dsh/blob/HEAD/packages/dsh-jev-router/lib/index.js)，2026-11-19 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jev-logtriage](https://github.com/jyatesdotdev/jev-logtriage)** — 由 Jev 判断一批日志是否值得处理：类型化问题、置信闸门，不执行任何动作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jyatesdotdev · `Py` · 调用点 [`logtriage/cli.py`](https://github.com/jyatesdotdev/jev-logtriage/blob/HEAD/logtriage/cli.py)，2026-09-22 阅读</sub>

- **[jev-mcp](https://github.com/Afloat16/jev-mcp)** — 一个 MCP 服务，把 Jev 作为只读的第二意见提供给编码代理：四个工具分别让 Jev 在预设方案中挑选、路由到某个工具或子系统、把变更风险从低到严重打分，以及按阈值回答是非题，最终决定仍由宿主模型做出。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Afloat16 · `TS` · `choice` · `score` · `noul` · 调用点 [`src/index.ts`](https://github.com/Afloat16/jev-mcp/blob/HEAD/src/index.ts)，2026-12-07 模型阅读</sub>

- **[jev-mcp](https://github.com/codaaiteam/jev-mcp)** — 为 Claude Code、Codex、Cursor 和 Pi 智能体提供 Jev 工具的 MCP 服务器：分类（choice）、按智能体定义的刻度打分、判断是或否（noul），并在执行 shell 命令或编辑文件之前把关，给出风险分数、是否触及生产或数据的 noul，以及允许、确认或阻止的 choice。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · codaaiteam · `JS` · `choice` · `score` · `noul` · 调用点 [`src/index.js`](https://github.com/codaaiteam/jev-mcp/blob/HEAD/src/index.js)，2026-11-20 模型阅读</sub>

- **[jev-model-tokengate](https://github.com/Thanh-Mathieu95/jev-model-tokengate)** — OpenAI 兼容代理，夹在你的 LLM 与用户之间，逐窗口评估输出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · thanh-mathieu95 · `JS` · 调用点 [`evaluator.js`](https://github.com/Thanh-Mathieu95/jev-model-tokengate/blob/HEAD/evaluator.js)，2026-09-22 阅读</sub>

- **[jev-ood-calibration](https://github.com/scienthoon/jev-ood-calibration)** — 在一个它不可能见过的任务上做独立校准测试：900 条规则生成的支持工单。 <sub>(机翻)</sub>
  <sub>`基准测试` · scienthoon · `Py` · 调用点 [`scripts/jev_eval.mjs`](https://github.com/scienthoon/jev-ood-calibration/blob/HEAD/scripts/jev_eval.mjs)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-orderby-bench](https://github.com/yodablocks/jev-orderby-bench)** — 按 Jev 概率做 ORDER BY 能否给出站得住脚的排序？独立的排序、校准与不变量实测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · yodablocks · `Py` · 调用点 [`harness/client.py`](https://github.com/yodablocks/jev-orderby-bench/blob/HEAD/harness/client.py)，2026-09-22 阅读</sub>

- **[jev-packs](https://github.com/dtduc-git/jev-packs)** — 证据门控的 Jev 问题包注册表：精选问题、黄金样例与实测证据。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dtduc-git · `Py` · 调用点 [`scripts/refresh.py`](https://github.com/dtduc-git/jev-packs/blob/HEAD/scripts/refresh.py)，2026-09-22 阅读</sub>

- **[jev-playwright-mcp](https://github.com/krw82/jev-playwright-mcp)** — Jev 增强的 Playwright MCP 代理：页面状态分拣与提示注入防护。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · krw82 · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/krw82/jev-playwright-mcp/blob/HEAD/src/jev/client.ts)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-preflight](https://github.com/muse0509/jev-preflight)** — 给 Claude Code 的有界 Jev 风险检查：八个风险维度、一次请求。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · muse0509 · `Go` · 调用点 [`internal/jev/client.go`](https://github.com/muse0509/jev-preflight/blob/HEAD/internal/jev/client.go)，2026-09-22 阅读</sub>

- **[jev-secret-detection](https://github.com/teyhouse/jev-secret-detection)** — 衡量 Jev 在文件片段中识别真实密钥凭据的能力。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · teyhouse · `Py` · 调用点 [`main.py`](https://github.com/teyhouse/jev-secret-detection/blob/HEAD/main.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-shield](https://github.com/vmendes90/jev-shield)** — 隐私优先的 Chrome 扩展：语义拦截原生广告与赞助信息流卡片。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · vmendes90 · `TS` · 调用点 [`src/background/typesafe.ts`](https://github.com/vmendes90/jev-shield/blob/HEAD/src/background/typesafe.ts)，2026-09-22 阅读</sub>

- **[jev-shield](https://github.com/caiovicentino/jev-shield)** — 一个位于任意 MCP 客户端和服务端之间的语义防火墙：在确定性的白名单之后，它经 Vercel AI Gateway 问 Jev 每次工具调用是否外泄数据、是否具有破坏性、是否夹带注入指令以及危害有多大，并以同样方式检查工具结果，再决定拦截或放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · caiovicentino · `JS` · `noul` · `score` · 调用点 [`src/verify.mjs`](https://github.com/caiovicentino/jev-shield/blob/HEAD/src/verify.mjs)，2026-12-06 模型阅读</sub>

- **[jev-skill-gate](https://github.com/ShivamPansuriya/jev-skill-gate)** — 用 Jev 把 Claude Code 的技能清单削减约 75%：给每个已安装技能打相关性分，其余隐藏。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · shivampansuriya · `JS` · 调用点 [`src/providers/typesafe.mjs`](https://github.com/ShivamPansuriya/jev-skill-gate/blob/HEAD/src/providers/typesafe.mjs)，2026-09-24 阅读</sub>

- **[jev-skillbench](https://github.com/MohibShaikh/jev-skillbench)** — 一个在 MalSkillBench 上把 Jev 当作恶意代理技能检测器的基准测试：问 Jev 每项技能是否恶意、通过哪种攻击途径、有何种行为，不确定的部分再交给 LLM。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · MohibShaikh · `Py` · `noul` · `choice` · 调用点 [`src/jev_skillbench/detect.py`](https://github.com/MohibShaikh/jev-skillbench/blob/HEAD/src/jev_skillbench/detect.py)，2026-12-09 模型阅读</sub>

- **[jev-skillful](https://github.com/bestagentkits/jev-skillful)** — 给编程智能体的逐提示能力路由器：解析已安装的技能、MCP server 与子智能体。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bestagentkits · `TS` · 调用点 [`packages/cli/src/core/jev/types.ts`](https://github.com/bestagentkits/jev-skillful/blob/HEAD/packages/cli/src/core/jev/types.ts)，2026-09-22 阅读</sub>

- **[jev-spam-eval](https://github.com/bitnovus/jev-spam-eval)** — 用 Jev 的 Noul 问题做零样本垃圾邮件过滤，并与 TF-IDF 基线对比。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bitnovus · `Py` · 调用点 [`experiments/jev-context/evaluate.py`](https://github.com/bitnovus/jev-spam-eval/blob/HEAD/experiments/jev-context/evaluate.py)，2026-09-22 阅读</sub>

- **[jev-switchboard](https://github.com/ZIJIAN004/jev-switchboard)** — 给并行编程智能体的 JEV 门控语义通信层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zijian004 · `JS` · 调用点 [`src/jev.mjs`](https://github.com/ZIJIAN004/jev-switchboard/blob/HEAD/src/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-tool-permissions](https://github.com/NicolasMontone/jev-tool-permissions)** — 给 Vercel AI SDK 的 Jev 工具批准闸门与工具列表裁剪。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · nicolasmontone · `TS` · 调用点 [`src/types.ts`](https://github.com/NicolasMontone/jev-tool-permissions/blob/HEAD/src/types.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-tools](https://github.com/CMaintz/jev-tools)** — 三个共用同一客户端的 Jev 工具组成的单体仓库：一个在智能体调用工具前审查（允许、拦截或挂起）的守卫，一个给 issue 打标签、定优先级、分派和去重的 GitHub Action，以及一个给 JSONL 或 CSV 行追加类型化列的 CLI。Jev 不确定的回答交给人或大模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · CMaintz · `TS` · 调用点 [`packages/triage/src/triage.ts`](https://github.com/CMaintz/jev-tools/blob/HEAD/packages/triage/src/triage.ts)，2026-12-31 模型阅读</sub>

- **[jevaluate](https://github.com/ElshinQ/jevaluate)** — 先评估再信任：实战笔记、可运行脚本与一个 agent 技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · elshinq · `JS` · 调用点 [`scripts/jev.mjs`](https://github.com/ElshinQ/jevaluate/blob/HEAD/scripts/jev.mjs)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jevban](https://github.com/FMXExpress/JevBan)** — 一个类似 fail2ban 的 Web 服务器守护进程：跟踪访问日志，标出试探漏洞的客户端，一次批量询问决策模型每个客户端是否真在攻击、在做什么，并在防火墙里封禁攻击者；模型出错时退回到特征规则。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · FMXExpress · `Pas` · `noul` · `choice` · 调用点 [`Ban.Jev.pas`](https://github.com/FMXExpress/JevBan/blob/HEAD/Ban.Jev.pas)，2026-11-30 模型阅读</sub>

- **[jevchik](https://github.com/smixs/jevchik)** — Telegram 群机器人，针对每条消息询问 Jev：0 到 4 的有用度评分（score）计入成员的 karma；四个垃圾信息 noul 和一个资料推广 noul 用来筛查新成员；粗鲁与否的 noul、语气 choice，以及是否回答、提问、致谢、刷屏的 noul 决定它的回复和管理动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · smixs · `TS` · `noul` · `score` · `choice` · 调用点 [`src/adapters/jev.ts`](https://github.com/smixs/jevchik/blob/HEAD/src/adapters/jev.ts)，2026-11-14 模型阅读</sub>

- **[jevegis](https://github.com/0xArx/jevegis)** — 一次 API 调用搞定 LLM 应用的护栏：提示注入、越狱、泄露与不安全内容。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0xarx · `TS` · 调用点 [`src/lib/typesafe.ts`](https://github.com/0xArx/jevegis/blob/HEAD/src/lib/typesafe.ts)，2026-09-22 阅读</sub>

- **[jevgate](https://github.com/Tech-Byte-Frontier/jevgate)** — 面向 CI 与编码智能体的代码审查关卡：就函数、文件、测试与依赖向 TypeSafe Jev 提出小而具体的类型化问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tech-byte-frontier · `Rs` · 调用点 [`src/provider.rs`](https://github.com/Tech-Byte-Frontier/jevgate/blob/HEAD/src/provider.rs)，2026-09-24 阅读</sub>

- **[jevgate](https://github.com/gordonbrander/jevgate)** — 用于 shell 管道的命令行关卡：它从标准输入读取文本，就文本问 Jev 一个 noul，比如它是否在报告故障；P(yes) 超过阈值时，文本像 grep 匹配一样原样输出，或者运行 -- 之后的命令，否则什么也不输出。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gordonbrander · `Rs` · `noul` · 调用点 [`src/provider.rs`](https://github.com/gordonbrander/jevgate/blob/HEAD/src/provider.rs)，2026-11-08 模型阅读</sub>

- **[JevGuard MCP](https://github.com/seb4ez/jevguard-mcp)** — 一个零依赖的 MCP 服务器，为智能体提供默认由 Jev 支持的决策工具：判断一条 shell 命令可以自主运行、需要人工批准还是必须拒绝，检查代码补丁，并用决策缓存和概率校准来评估调用方自己的问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · seb4ez · `Py` · 调用点 [`jevguard_mcp/tools.py`](https://github.com/seb4ez/jevguard-mcp/blob/HEAD/jevguard_mcp/tools.py)，2026-12-26 模型阅读</sub>

- **[jevkit](https://github.com/walidboulanouar/jev-agent-kit)** — 一组命令行和 MCP 工具，为代理提供来自 Jev 的快速类型化决策：guard 对某个操作给出第二意见（允许、询问或拒绝），rank 按标准为条目排序，triage、grep 和 compact 挑选行或条目，均以是非题、选择题或评分题实现。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · walidboulanouar · `JS` · `noul` · `choice` · `score` · 调用点 [`src/client.js`](https://github.com/walidboulanouar/jev-agent-kit/blob/HEAD/src/client.js)，2026-12-06 模型阅读</sub>

- **[JevLang](https://github.com/TimMikeladze/JevLang)** — 面向 LLM 决策的策略引擎：用 TypeScript 或 Python 一次性声明路由、关卡和动作，每个决策都可追溯。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · timmikeladze · `JS` · 调用点 [`examples/entity-alignment.js`](https://github.com/TimMikeladze/JevLang/blob/HEAD/examples/entity-alignment.js)，2026-09-24 阅读</sub>

- **[jevmate](https://github.com/GastonGelhorn/jevmate)** — 一个命令行工具、MCP 服务器兼 Claude Code 和 Codex 插件，让 Jev 先替编码代理做重复性的判断：它为文件、测试和 diff 片段排序，其钩子会问某条命令是否具有破坏性、抓取到的内容里是否藏有针对 AI 的指令，只把不确定的区间留给代理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · GastonGelhorn · `Py` · `noul` · `score` · 调用点 [`jev/hooks.py`](https://github.com/GastonGelhorn/jevmate/blob/HEAD/jev/hooks.py)，2026-12-02 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevmem](https://github.com/illescasDaniel/jev-mem)** — AI 智能体的长期记忆（基于一个 SQLite 文件的 MCP 服务器、命令行、库和钩子），从不调用 LLM：由 Jev 判断一条笔记是否安全、属于哪类、是否与旧笔记矛盾、哪些笔记与问题相关，以及是否已经够用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · illescasDaniel · `Py` · `noul` · `choice` · `score` · 调用点 [`src/jevmem/decider.py`](https://github.com/illescasDaniel/jev-mem/blob/HEAD/src/jevmem/decider.py)，2026-11-15 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevmod](https://github.com/ohernandezdev/jevmod)** — 面向社区和应用的内容审核，由 Jev（TypeSafe）驱动：按类别给出概率，阈值由你掌控。支持 Discord。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ohernandezdev · `Py` · 调用点 [`jevmod/judge.py`](https://github.com/ohernandezdev/jevmod/blob/HEAD/jevmod/judge.py)，2026-09-24 阅读</sub>

- **[jevnav](https://github.com/dtduc-git/jevnav)** — 为浏览器智能体提供“页面真相”，以及可回放、可测试、可审计的决策。Jev 选择元素，高风险操作需要把关。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dtduc-git · `Py` · 调用点 [`src/jevnav/decide.py`](https://github.com/dtduc-git/jevnav/blob/HEAD/src/jevnav/decide.py)，2026-09-24 阅读</sub>

- **[jevpilot](https://github.com/bloudhood/jevpilot)** — 一个 MCP 服务器，给智能体提供能自己完成目标的浏览器：它一步步驱动真实的 Chrome，由 Jev 选择每个动作；拿不准或缺少某个值时就停下来提问，购买、支付和删除按钮要等批准。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bloudhood · `TS` · `choice` · `noul` · `score` · 调用点 [`src/decision/adapters.ts`](https://github.com/bloudhood/jevpilot/blob/HEAD/src/decision/adapters.ts)，2026-11-23 模型阅读</sub>

- **[JevRAG](https://github.com/ajanm007/jevrag)** — Python 库：把 RAG 里的五个判断变成由 Jev 回答的 noul：已有证据是否足够、可以停止检索，块该在哪里切分，哪些段落值得放进上下文，答案是否有依据，缓存的答案能否安全复用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ajanm007 · `Py` · `noul` · 调用点 [`jevrag/decision.py`](https://github.com/ajanm007/jevrag/blob/HEAD/jevrag/decision.py)，2026-11-10 模型阅读</sub>

- **[jevrail](https://github.com/samanx10/jevrail)** — 面向终端编程智能体的执行前守卫：在 Claude Code 或 Codex 运行 shell 命令前，询问 Jev 该命令有多大可能毁掉工作、触及生产环境或泄露数据，以及影响范围和类别，然后拦截、要求确认或放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · samanx10 · `Go` · `noul` · `score` · `choice` · 调用点 [`internal/jev/client.go`](https://github.com/samanx10/jevrail/blob/HEAD/internal/jev/client.go)，2026-12-19 模型阅读</sub>

- **[jevshield](https://github.com/lgy1027/jevshield)** — 亚 100 毫秒的智能体工具调用安全闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lgy1027 · `Py` · 调用点 [`jevshield/client.py`](https://github.com/lgy1027/jevshield/blob/HEAD/jevshield/client.py)，2026-09-22 阅读</sub>

- **[jit-context](https://github.com/wojciechwiesner/jit-context)** — JIT-JEV 上下文操作系统：面向 AI 智能体的认知运行时与 JEV System 1 上下文关卡。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · wojciechwiesner · `Py` · 调用点 [`src/cognitive/jev_engine.py`](https://github.com/wojciechwiesner/jit-context/blob/HEAD/src/cognitive/jev_engine.py)，2026-09-24 阅读</sub>

- **[Juardrails](https://github.com/abhaybhargav/juardrails)** — 带网页界面和命令行的 Go 护栏服务：在可视化编辑器或 YAML 里定义的策略问题（choice、score、noul）一次调用发给 Jev，再由明确的规则根据答案做决定。附带用于 Claude Code 工具调用和 Kubernetes Pod 安全的策略包。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · abhaybhargav · `Go` · `choice` · `score` · `noul` · 调用点 [`internal/guardrail/jev.go`](https://github.com/abhaybhargav/juardrails/blob/HEAD/internal/guardrail/jev.go)，2026-11-15 模型阅读 · ⚠ `无许可证`</sub>

- **[Juger vite, bloquer juste](https://github.com/lorenzorama/juger-vite-bloquer-juste)** — 一场演讲（IndabaX Madagascar 2026）的演示代码，展示一个遭受提示注入的邮件智能体：Jev 的 noul 把对 AI 下指令的来信隔离，并拦下偏离用户请求或泄露机密的草稿；影子配置只观察不拦截，每次运行再由 Jev 的 score 对照标准集打分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lorenzorama · `Py` · `noul` · 调用点 [`backend/app/guard.py`](https://github.com/lorenzorama/juger-vite-bloquer-juste/blob/HEAD/backend/app/guard.py)，2026-11-24 模型阅读</sub>

- **[langchain-typesafe](https://docs.langchain.com/oss/python/integrations/providers/typesafe)** — LangChain 集成：一个分类器，外加用于模型路由、以及在高风险工具调用执行前拦截它的实验性 middleware。
  <sub>`平台集成` · `Py` · `choice` · `score` · `noul` · ⚠ `需早期访问`</sub>

- **[last-exit](https://github.com/0x963D/last-exit)** — 由 Jev 驱动的赛博朋克边境遭遇战：忽悠守卫，检查凭据。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0x963d · `JS` · 调用点 [`lib/hosted.mjs`](https://github.com/0x963D/last-exit/blob/HEAD/lib/hosted.mjs)，2026-09-22 阅读</sub>

- **[LGTM](https://github.com/Temikus/lgtm)** — 一个用 Jev 给 pull request 打分的 CLI 和 GitHub Action：它就 PR 提类型化问题，例如 diff 是否与描述一致、是否超出范围、有无恶意和安全错误、是否有测试，再把答案变成结论，不写评论也不合并。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · Temikus · `Go` · `noul` · `score` · `choice` · 调用点 [`internal/jev/client.go`](https://github.com/Temikus/lgtm/blob/HEAD/internal/jev/client.go)，2026-12-12 模型阅读</sub>

- **[Lisa](https://github.com/turenlabs/lisa)** — 一个用 Jev 审查每个 pull request 的 GitHub Action，发现问题就让检查失败：它就 diff 的每一部分提是非题，例如是否加入了密钥、安全漏洞、提示注入或不必要的复杂度，另可选一个许可证选择题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · turenlabs · `Py` · `noul` · `choice` · 调用点 [`lisa/api.py`](https://github.com/turenlabs/lisa/blob/HEAD/lisa/api.py)，2026-12-09 模型阅读</sub>

- **[Liuyao · 六爻](https://github.com/masonweb3/liuyao)** — 一个六爻占卜网站，Jev 只读用户的问题：用 choice 把问题归入某个主题，由此确定用神；再用 noul 筛掉自伤、紧急情况和赌博，并判断问题是否诚心；排盘和吉凶都由确定性规则得出。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · masonweb3 · `TS` · `choice` · `noul` · 调用点 [`src/pages/api/judge.ts`](https://github.com/masonweb3/liuyao/blob/HEAD/src/pages/api/judge.ts)，2026-11-25 模型阅读</sub>

- **[mastra-jev-moderation](https://github.com/CodeAlive-AI/mastra-jev-moderation)** — 给 Mastra 智能体的输入审核，基于 Jev，单文件实现。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · codealive-ai · `TS` · 调用点 [`jev-moderation.ts`](https://github.com/CodeAlive-AI/mastra-jev-moderation/blob/HEAD/jev-moderation.ts)，2026-09-22 阅读</sub>

- **[mbc2 (AI video censor and auto-cutter)](https://github.com/Khalil-Alturk/mbc2)** — 一款自托管的 Rust 桌面应用，让本地视频适合全家观看：Jev 按照裸露、接吻等通俗英文标准对抽样帧回答是非问题，再由 FFmpeg 在镜头边界剪掉被标记的镜头。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Khalil-Alturk · `Rs` · `noul` · 调用点 [`src/provider.rs`](https://github.com/Khalil-Alturk/mbc2/blob/HEAD/src/provider.rs)，2027-01-01 模型阅读</sub>

- **[Mechanical Jev](https://github.com/Lasimeri/Mechanical-Jev)** — 面向 System One 问题的 Rust 客户端、命令行和终端界面。除单次查询外，gate 按每个回答决定执行、送审或上报，label 和 rank 对大量输入批量提问，还有一个 Claude Code 钩子会在它判断为危险的 shell 命令执行前先问你。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Lasimeri · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/client.rs`](https://github.com/Lasimeri/Mechanical-Jev/blob/HEAD/src/client.rs)，2026-11-17 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Memworthy](https://github.com/AfnanHussain10/Memworthy)** — 一个决定智能体该记住什么的 Python 库：对每条候选记忆，它向决策模型提类型化问题，例如这是长期事实还是一时状态、是谁的事实、是否更正了旧记忆、是否含有密钥，再由策略把答案变成保存、更新或忽略。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · AfnanHussain10 · `Py` · `noul` · `choice` · `score` · 调用点 [`src/memworthy/judges/jev.py`](https://github.com/AfnanHussain10/Memworthy/blob/HEAD/src/memworthy/judges/jev.py)，2026-12-13 模型阅读</sub>

- **[Mercury Agent](https://github.com/ms1963/Mercury-Agent-featuring-Jev)** — 一个自托管的 TypeScript 智能体平台，带命令行、网页界面、聊天网关和多智能体工作流，另有一个经 OpenRouter 调用、可选的 Jev 决策引擎，负责在模型间分派任务、判断风险、分拣来信并驱动反思。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ms1963 · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/core/src/decision/jev.ts`](https://github.com/ms1963/Mercury-Agent-featuring-Jev/blob/HEAD/packages/core/src/decision/jev.ts)，2026-12-13 模型阅读</sub>

- **[nethack-jev](https://github.com/statico/jev-nethack)** — 让 Jev 玩 NetHack，全程没有 LLM：代码读取屏幕并列出合法选项，每回合 Jev 回答一个选最佳行动的 choice、一个判断女武神是否身处致命危险的 noul，以及一个选最安全行动的 choice，危险高时采用后者。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · statico · `Py` · `choice` · `noul` · 调用点 [`jev/bot.py`](https://github.com/statico/jev-nethack/blob/HEAD/jev/bot.py)，2026-11-16 模型阅读 · ⚠ `厂商自报数据` `已归档`</sub>

- **[omp-jevens-classifier](https://github.com/STRML/omp-jevens-classifier)** — 给 OMP 的模型裁决式权限闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · strml · `TS` · 调用点 [`jev.ts`](https://github.com/STRML/omp-jevens-classifier/blob/HEAD/jev.ts)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[onesie](https://github.com/frodi-karlsson/onesie)** — 用 Jev 给脚本和 CI 把关的命令行工具：--pick 提 choice，--rate 提 score，普通问题提 noul，再由阈值把每个回答变成退出码（0 通过，1 拦下，7 不确定、交给人处理）。附带 shell 安全闸门、GitHub Action 和 Claude Code 插件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · frodi-karlsson · `Go` · `choice` · `score` · `noul` · 调用点 [`internal/plan/wire.go`](https://github.com/frodi-karlsson/onesie/blob/HEAD/internal/plan/wire.go)，2026-11-17 模型阅读</sub>

- **[open-jev-approvals](https://github.com/alexj11324/open-jev-approvals)** — 给 Codex 与 Claude Code 的二值批准闸门：每次被拦截的工具调用都要审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · alexj11324 · `Go` · 引用文件 [`internal/jev/client.go`](https://github.com/alexj11324/open-jev-approvals/blob/HEAD/internal/jev/client.go)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[openclaw-typesafe-ai](https://github.com/Olli0103/openclaw-typesafe-ai)** — 给 OpenClaw 的可选类型化 Jev 决策，带 SecretRef 凭据与严格的 API 校验。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · olli0103 · `TS` · 调用点 [`src/client.ts`](https://github.com/Olli0103/openclaw-typesafe-ai/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[opencode-jev-guard](https://github.com/CogFlux/opencode-jev-guard)** — OpenCode 2 插件：把每条 shell 命令发给 TypeSafe 的 Jev，看起来有风险时先询问你。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · cogflux · `TS` · 调用点 [`src/jev.ts`](https://github.com/CogFlux/opencode-jev-guard/blob/HEAD/src/jev.ts)，2026-11-05 模型阅读</sub>

- **[OpenJev for Claude Code](https://github.com/darwintechlab/claude-jev)** — Claude Code 插件，其 MCP 服务器把 Jev 作为工具（jev_choice、jev_noul、jev_score、jev_ask）交给智能体，用于它的小决定，例如某条命令是否安全、工单该给哪个团队。每个回答都要过一道门槛：有把握就执行，没把握就上报；风险命令的门槛更严。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · darwintechlab · `TS` · `choice` · `noul` · `score` · 调用点 [`mcp-server/src/client.ts`](https://github.com/darwintechlab/claude-jev/blob/HEAD/mcp-server/src/client.ts)，2026-11-24 模型阅读</sub>

- **[openrouter-jev-mcp](https://github.com/ctmx/openrouter-jev-mcp)** — 由 OpenRouter 驱动的高速 System One 决策网关与 MCP server。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ctmx · `Py` · 调用点 [`examples/demo_typesafe_sdk.py`](https://github.com/ctmx/openrouter-jev-mcp/blob/HEAD/examples/demo_typesafe_sdk.py)，2026-09-22 阅读</sub>

- **[PasteGuard](https://github.com/Ryankapa/PasteGuard)** — 一个阻止 ClickFix 攻击的 Windows 托盘程序：当你复制了看起来像命令的文本时，它问 Jev 这是否是 ClickFix 攻击，把概率换算成 0–100 的风险分，分数达到阈值就把命令从剪贴板中移除。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Ryankapa · `C#` · `noul` · 调用点 [`src/PasteGuard/JevClient.cs`](https://github.com/Ryankapa/PasteGuard/blob/HEAD/src/PasteGuard/JevClient.cs)，2026-12-14 模型阅读</sub>

- **[PermitMCP](https://github.com/qinpei-dev/permit-mcp)** — 一个 MCP 服务器，让智能体请 Jev 从多个技能中选一个，或判断某个本地文件操作是否应放行，而工具能否执行由硬性规则决定；模型无法推翻拒绝或审批要求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · qinpei-dev · `Py` · `choice` · 调用点 [`src/jev/typesafe.py`](https://github.com/qinpei-dev/permit-mcp/blob/HEAD/src/jev/typesafe.py)，2027-01-01 模型阅读</sub>

- **[pi-jev-code](https://github.com/KamilPostrozny/pi-jev-code)** — 单智能体的 Pi 编程协处理器，带 Jev 语义闸门与基线对比 diff 审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kamilpostrozny · `TS` · 调用点 [`src/index.ts`](https://github.com/KamilPostrozny/pi-jev-code/blob/HEAD/src/index.ts)，2026-09-22 阅读</sub>

- **[pi-jev-permit](https://github.com/kurihada/pi-jev-permit)** — 给 Pi 编程智能体的 Jev 权限闸门：审判每一次 bash 与写入。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kurihada · `TS` · 调用点 [`src/jev.ts`](https://github.com/kurihada/pi-jev-permit/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[pi-sieve](https://github.com/risingpresage/pi-sieve)** — 一组 Pi 编程智能体扩展：语义路由、由 Jev 或 Clef 决定保留哪些历史内容的上下文压缩、持久标签页和一套防护工具，把 Pi 的分类器问题映射为 Jev 的是非题、选择题和打分题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · risingpresage · `TS` · `noul` · `choice` · `score` · 调用点 [`src/classifier-adapter.ts`](https://github.com/risingpresage/pi-sieve/blob/HEAD/src/classifier-adapter.ts)，2026-12-21 模型阅读</sub>

- **[pi-typesafe-approve](https://github.com/Davidasx/pi-typesafe-approve)** — Pi 编程智能体的扩展：先解开管道和编码过的内容，再问 Jev 这类 System One 模型一条 Bash 命令最主要属于哪个策略类别（choice）；常规命令直接运行，被标记的命令停下来询问用户。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Davidasx · `TS` · `choice` · 调用点 [`src/systemone.ts`](https://github.com/Davidasx/pi-typesafe-approve/blob/HEAD/src/systemone.ts)，2026-11-15 模型阅读</sub>

- **[pkg-gate](https://github.com/hemanth/pkg-gate)** — 用 System One 给 npm 生命周期脚本做安装前安全闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hemanth · `JS` · 调用点 [`src/gate.js`](https://github.com/hemanth/pkg-gate/blob/HEAD/src/gate.js)，2026-09-22 阅读</sub>

- **[Press O'Clock](https://github.com/alvillalta/press-oclock)** — 一个面向记者的智能体式 RAG 助手，收集邮件中的新闻稿并回答相关问题。Jev 通过 LangChain 的 TypeSafe 分类器对来信做分拣：正文内容是否足够、是否为垃圾邮件或有害内容。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · alvillalta · `Py` · `noul` · 调用点 [`backend/app/integrations/typesafe_client.py`](https://github.com/alvillalta/press-oclock/blob/HEAD/backend/app/integrations/typesafe_client.py)，2026-12-13 模型阅读</sub>

- **[progressgate](https://github.com/AshutoshVJTI/progressgate)** — 检测 AI 智能体循环中的语义停滞。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ashutoshvjti · `TS` · 调用点 [`experiments/jev-client.ts`](https://github.com/AshutoshVJTI/progressgate/blob/HEAD/experiments/jev-client.ts)，2026-09-22 阅读</sub>

- **[pydantic-jev-examples](https://github.com/adtyavrdhn/pydantic-jev-examples)** — 用 Jev 增强 Pydantic AI 能力的小型可运行演示，每个一个文件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · adtyavrdhn · `Py` · 调用点 [`flappy_bird/jev_player.py`](https://github.com/adtyavrdhn/pydantic-jev-examples/blob/HEAD/flappy_bird/jev_player.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Pálpito para 30X](https://github.com/blockstars-labs/30x-JEV)** — 一个西班牙语原型，为 30X 逐个报名者决定发什么、发给谁、何时发：一次 Jev 调用问出此人的角色、痛点和目标（choice）、意向（score）以及资料是否真实（noul）；由代码规则选定项目和动作或转交人工，每条拟好的消息还要过 Jev 的 noul 检查。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · blockstars-labs · `Py` · `choice` · `score` · `noul` · 调用点 [`app/jev.py`](https://github.com/blockstars-labs/30x-JEV/blob/HEAD/app/jev.py)，2026-11-23 模型阅读 · ⚠ `无许可证`</sub>

- **[ReadyCode Reader](https://github.com/ReadycodeAI/readycode-reader)** — 一个 MCP 服务器，针对超大 PDF、Word 文件和电子表格回答问题，并给出带出处的段落。它就每个候选段落向 Jev 提是非题：是否切题、是否试图指挥 AI、段落之间是否矛盾、是否足以作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ReadycodeAI · `JS` · `noul` · 调用点 [`src/core.cjs`](https://github.com/ReadycodeAI/readycode-reader/blob/HEAD/src/core.cjs)，2026-12-15 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[reflex](https://github.com/ursuciprian/reflex)** — 面向 Claude Code、Codex CLI、opencode 和 pi 的执行前钩子。工具运行前，它可以问 Jev：这次调用是否会改动、外泄或偏离任务（noul），影响范围多大（score），属于哪个环境（choice）；它还防范提示注入，并挑选 LiteLLM 模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ursuciprian · `JS` · `noul` · `score` · `choice` · 调用点 [`providers.mjs`](https://github.com/ursuciprian/reflex/blob/HEAD/providers.mjs)，2026-11-14 模型阅读</sub>

- **[rwxlite](https://github.com/hamr0/rwxlite)** — 一个小型本地分类器（23 MB，约 20 毫秒），判断某个 API 操作是读取、写入还是不可撤销。它接受 Jev 格式的请求，并基于三类概率计算回答 isX 和 changes 两个是非题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · hamr0 · `JS` · `noul` · 引用文件 [`src/answerer.js`](https://github.com/hamr0/rwxlite/blob/HEAD/src/answerer.js)，2026-12-23 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[s1s](https://github.com/cpaczek/s1s)** — System One 搜索：用类型化判断与仓库证据导航与追踪代码。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cpaczek · `TS` · 调用点 [`src/client.ts`](https://github.com/cpaczek/s1s/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[Sael](https://github.com/cipherTing/sael)** — 部署在 OpenAI 和 Anthropic 格式 AI 服务前面的文本审查网关：Jev 针对每一轮用户输入回答一组 noul 和 score，网关按你在控制台设置的规则和阈值拦截或记录，其余请求原样转发。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cipherTing · `Go` · `noul` · `score` · 调用点 [`cli/internal/questions/moderation.go`](https://github.com/cipherTing/sael/blob/HEAD/cli/internal/questions/moderation.go)，2026-11-11 模型阅读</sub>

- **[Safer with Jev](https://github.com/andrelandgraf/safer-with-jev)** — 一个展示 Jev 安全判断的公开 API 和报纸风格网站：它向 Jev 提是非题和评分题，判断提示是否试图覆盖指令或套取隐藏提示、图片或模型回复是否不安全以及危害有多严重，并可把通过检查的请求转发出去。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · andrelandgraf · `TS` · `noul` · `score` · 调用点 [`src/lib/judge.ts`](https://github.com/andrelandgraf/safer-with-jev/blob/HEAD/src/lib/judge.ts)，2026-12-05 模型阅读 · ⚠ `无许可证`</sub>

- **[Second Judge](https://github.com/xenstar/second-judge)** — 面向编程智能体的 MCP 服务器：12 个类型化工具向 Jev 提出 Choice、Score 和 Noul 问题，用于对照证据核查声明、在不可信内容进入上下文前进行筛查、审查 diff，并对完成声明设门；格式错误或低置信度的回答按失败关闭处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · xenstar · `TS` · `choice` · `score` · `noul` · 调用点 [`src/server.ts`](https://github.com/xenstar/second-judge/blob/HEAD/src/server.ts)，2026-12-16 模型阅读 · ⚠ `作者自荐`</sub>

- **[shade-arena-jev-monitor](https://github.com/nican2018/shade-arena-jev-monitor)** — 评估 Jev 作为智能体破坏行为的快速监控与动作闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nican2018 · `Py` · 调用点 [`llms/typesafe_llm.py`](https://github.com/nican2018/shade-arena-jev-monitor/blob/HEAD/llms/typesafe_llm.py)，2026-09-22 阅读</sub>

- **[shady-town](https://github.com/tpaulshippy/shady-town)** — Shady Town：客厅电视上的社交推理派对游戏，由 Jev 主持。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tpaulshippy · `Rb` · 调用点 [`lib/shady_town/evaluator.rb`](https://github.com/tpaulshippy/shady-town/blob/HEAD/lib/shady_town/evaluator.rb)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[siege](https://github.com/vnmoorthy/siege)** — SIEGE：200 人对战一个智能体，一道会学习的类型化动作闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · vnmoorthy · `TS` · 调用点 [`backend/app/gate.py`](https://github.com/vnmoorthy/siege/blob/HEAD/backend/app/gate.py)，2026-09-22 阅读</sub>

- **[sloppy-jevs-extension](https://github.com/neddes/sloppy-jevs-extension)** — 开源 Chrome 扩展：用 Jev 过滤 AI 生成的文字与广告。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · neddes · `JS` · 调用点 [`background.js`](https://github.com/neddes/sloppy-jevs-extension/blob/HEAD/background.js)，2026-09-22 阅读</sub>

- **[Snapif](https://github.com/snapif/snapif)** — Rust 库和命令行工具，把智能体的一次工具调用评为自动执行、复核或升级：它向 System One 后端（默认是 Jev）询问危害类别（choice）和一组关于该调用的 noul，套用内置策略，也可作为工具调用前的钩子运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · snapif · `Rs` · `choice` · `noul` · `score` · 调用点 [`src/backends/http.rs`](https://github.com/snapif/snapif/blob/HEAD/src/backends/http.rs)，2026-11-20 模型阅读</sub>

- **[Social Risk · Qwen3-VL + Jev](https://github.com/TianJinWeiBoss520/social-risk-qwen-jev)** — 关于中文图文表情包中厌女内容的研究项目：经过 LoRA 微调的 Qwen3-VL 把每条内容转成结构化证据，Jev 按固定政策回答一个 noul，判断内容是否攻击或贬低女性；代码再把概率分成风险等级。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · TianJinWeiBoss520 · `Py` · `noul` · 调用点 [`experiments/v1/src/run_ltedi_jev_cloud20.py`](https://github.com/TianJinWeiBoss520/social-risk-qwen-jev/blob/HEAD/experiments/v1/src/run_ltedi_jev_cloud20.py)，2026-11-10 模型阅读</sub>

- **[stepwarden](https://github.com/getexcited/stepwarden)** — 智能体的每一次工具调用在执行前都过一遍检查的 Claude Code 插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · getexcited · `TS` · 调用点 [`lib/jev.ts`](https://github.com/getexcited/stepwarden/blob/HEAD/lib/jev.ts)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[StopSpam](https://github.com/htearih/stopspam-jev-bot)** — 一个从群聊中删除垃圾和诈骗消息的 Telegram 机器人：针对每条消息向 Jev 提出若干具体问题，例如是否为不请自来的推广、虚假收益或加密货币骗局、钓鱼或索要凭证，并跳过一段时间内发言正常的成员。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · htearih · `JS` · `choice` · `score` · `noul` · 调用点 [`tgcloud/lib/core/jev.js`](https://github.com/htearih/stopspam-jev-bot/blob/HEAD/tgcloud/lib/core/jev.js)，2026-12-27 模型阅读 · ⚠ `无许可证`</sub>

- **[Strayguard](https://github.com/Eve2512/Strayguard)** — 一个 Git 提交前钩子，询问 Jev 每个新文件是否属于你的仓库，在提交前拦下临时脚本、调试转储、构建产物和本地配置，耗时不到一秒且无需配置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Eve2512 · `Py` · `choice` · 调用点 [`src/strayguard/jev.py`](https://github.com/Eve2512/Strayguard/blob/HEAD/src/strayguard/jev.py)，2026-12-28 模型阅读</sub>

- **[subagent-jev](https://github.com/g0-0000/pi-subagent-jev)** — 面向 CodeBuddy Code、Claude Code 和 pi 的子智能体派发合规闸门：子智能体启动前，它就任务向 Jev 提出配置好的问题，再决定拦截或警告；可选的工具闸门会给 Bash 或编辑调用的风险打分，并询问是否应由人来批准。出错时一律放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · g0-0000 · `TS` · `noul` · `score` · `choice` · 调用点 [`jev/client.ts`](https://github.com/g0-0000/pi-subagent-jev/blob/HEAD/jev/client.ts)，2026-11-21 模型阅读</sub>

- **[subagent-jev](https://github.com/G0-0000/subagent-jev)** — 一个面向 CodeBuddy Code、Claude Code 和 pi 的子智能体派发合规关卡：在子智能体启动前，Jev 按配置的规则检查任务，关卡对违规进行拦截或警告，出错时放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · G0-0000 · `TS` · `choice` · `score` · `noul` · 调用点 [`jev/client.ts`](https://github.com/G0-0000/subagent-jev/blob/HEAD/jev/client.ts)，2027-01-02 模型阅读</sub>

- **[switchboard](https://github.com/aniruddh-krovvidi/switchboard)** — 基于 TypeSafe Jev（System One 模型）的 LLM 网关护栏与模型路由器，附带独立的准确率与校准评估。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aniruddh-krovvidi · `Py` · 调用点 [`jev.py`](https://github.com/aniruddh-krovvidi/switchboard/blob/HEAD/jev.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[Switchboard](https://github.com/gauravlahoti/Switchboard)** — 一个采用快慢双模型的 IT 服务台智能体：由 Jev 判断消息是否为真实的 IT 请求、请求者是否有权限、操作是否需要审批，只有需要推理时才调用 Gemini。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gauravlahoti · `Py` · `noul` · `choice` · `score` · 调用点 [`app/jev.py`](https://github.com/gauravlahoti/Switchboard/blob/HEAD/app/jev.py)，2026-12-19 模型阅读</sub>

- **[system-one-security](https://github.com/ankushchadha/system-one-security)** — 针对 System One 决策模型（Jev 和 Cloudflare 的 Clef）的可复现安全实验：先询问 state 中的合成知识库是否支持某些说法，再修改 state 或注入指令，看判定是否随之改变。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ankushchadha · `TS` · `choice` · `noul` · 调用点 [`src/backends.ts`](https://github.com/ankushchadha/system-one-security/blob/HEAD/src/backends.ts)，2026-12-15 模型阅读</sub>

- **[TypeCheck](https://github.com/jev-engineering/typecheck)** — Discord 审核机器人，前身是 Jev Image Guard。对每条文本或图片规则，它向 Jev 提出若干 noul，例如帖子是否符合该政策、上下文是否充分、是否在宣扬该行为，再用一个 choice 判断作者在做什么；参考图规则则问图片是否与存档的图片相符。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jev-engineering · `TS` · `noul` · `choice` · 调用点 [`server/jev.ts`](https://github.com/jev-engineering/typecheck/blob/HEAD/server/jev.ts)，2026-11-21 模型阅读</sub>

- **[typesafe-migration-guard](https://github.com/opaielsheikh/typesafe-migration-guard)** — 由 Jev 驱动的数据库迁移安全自动审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · opaielsheikh · `TS` · 调用点 [`lib/typesafe.ts`](https://github.com/opaielsheikh/typesafe-migration-guard/blob/HEAD/lib/typesafe.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-triage-guard](https://github.com/shivam2003-dev/typesafe-triage-guard)** — 基于 Jev 的三条可组合判断流水线：工单分拣、可观测性等。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · shivam2003-dev · `Py` · 调用点 [`src/triage/mock.py`](https://github.com/shivam2003-dev/typesafe-triage-guard/blob/HEAD/src/triage/mock.py)，2026-09-22 阅读</sub>

- **[Umby's Jev Stack](https://github.com/Umbylicus/umby-jev-stack)** — 一组共十四项、通过 HTTP 调用 Jev 的代理技能：仓库和 diff 审查针对每类缺陷提独立的是非题，其他技能筛查密钥泄露、破坏性变更、危险命令和提示注入，分诊 issue，在浏览器中测试网站，以及挑选站内链接目标。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Umbylicus · `JS` · `noul` · `choice` · `score` · 调用点 [`skills/umby-jev-link/lib.mjs`](https://github.com/Umbylicus/umby-jev-stack/blob/HEAD/skills/umby-jev-link/lib.mjs)，2026-12-08 模型阅读</sub>

- **[Veilgate](https://github.com/rajdeepratan/veilgate)** — 面向 LLM 流水线的个人信息与数据防泄漏脱敏防火墙：先用正则找出可疑片段，再由 Jev 用是非题和打分题判断每段（个人信息、密钥、受监管数据、敏感程度），然后放行、脱敏、转交本地模型或拦截，并在回复中还原。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rajdeepratan · `TS` · `noul` · `score` · 调用点 [`packages/core/src/jev/adapter.ts`](https://github.com/rajdeepratan/veilgate/blob/HEAD/packages/core/src/jev/adapter.ts)，2026-12-19 模型阅读</sub>

- **[vigilant-heron](https://github.com/coo-quack/vigilant-heron)** — 一个反向代理路由器，在 Web 请求到达站点前进行筛查：明显的攻击由固定规则拦截，其余请求交给决策模型（默认是 Jev），问它经过清理的请求是不是攻击、是否在对 AI 下指令，以及属于哪类攻击。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · coo-quack · `Rs` · `noul` · `choice` · 调用点 [`src/backend/system_one.rs`](https://github.com/coo-quack/vigilant-heron/blob/HEAD/src/backend/system_one.rs)，2026-12-02 模型阅读</sub>

- **[Vulnder](https://github.com/fullymiddleaged/vulnder)** — 一个 Cloudflare Worker，按优先修复顺序对与你技术栈匹配的 CVE 排序；Jev 读取你提供的技术栈描述，判断这段文字是否针对 AI 而非描述技术栈、描述的规模和托管方式，以及每个模糊名称对应目录中哪个相近产品。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fullymiddleaged · `TS` · `choice` · `noul` · 调用点 [`src/resolve/jev.ts`](https://github.com/fullymiddleaged/vulnder/blob/HEAD/src/resolve/jev.ts)，2026-12-27 模型阅读</sub>

- **[wakegate](https://github.com/shitianfang/wakegate)** — 在唤醒一个休眠智能体之前，先问 Jev 这次唤醒是否值得一次完整的 LLM 轮次。失败时默认放行。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · shitianfang · `TS` · 调用点 [`src/index.ts`](https://github.com/shitianfang/wakegate/blob/HEAD/src/index.ts)，2026-09-22 阅读</sub>

- **[XavierJev](https://github.com/liu-x27/XavierJev)** — Jev 形状的本地决策层：是非、选择和量表问题都从本地模型单个 token 的 logprob 读出答案；附带一个在留出命令集上测量过的 Claude Code 权限闸门。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · Xinyu Liu · `TS` · `noul` · `choice` · `score` · 引用文件 [`src/gate.ts`](https://github.com/liu-x27/XavierJev/blob/HEAD/src/gate.ts)，2026-09-25 阅读 · ⚠ `并非 Jev 本身` `疑似 AI 生成`</sub>

- **[your-cto-jev](https://github.com/hierichhsu/your-cto-jev)** — 一个说话尖刻的 CTO，挂在 git commit 以及 Claude Code、Cursor、Gemini CLI 和 Codex 上：在提交、执行 shell 命令或智能体宣布完成之前，它向 Jev 提几个是非题，例如是否泄露凭据、命令是否具破坏性、是否陷入重试循环，然后拦截、警告或保持沉默。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hierichhsu · `TS` · `noul` · `score` · 调用点 [`src/api.ts`](https://github.com/hierichhsu/your-cto-jev/blob/HEAD/src/api.ts)，2026-12-23 模型阅读</sub>

- **[zcode-jev](https://github.com/Zahrannnn/zcode-jev)** — 给编程智能体的类型化判断层：从需求文档到发布的各道闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · zahrannnn · `TS` · 调用点 [`src/backends/jev.ts`](https://github.com/Zahrannnn/zcode-jev/blob/HEAD/src/backends/jev.ts)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
