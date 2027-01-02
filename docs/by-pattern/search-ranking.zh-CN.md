# 检索与排序

<sub>[awesome-jev](../../README.zh-CN.md) · [English](search-ranking.md)</sub>

_对来自廉价检索步骤的候选做打分或重排。_

这个决策的全部已收录例子 —— 共 160 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#检索与排序)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=search-ranking&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#search-ranking)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#search-ranking)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 3 · 调用点 156 · 接口形态 0 · 仅示例 0 · 独立报告 11 · 负面结果 3 · 未引用文件 4。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [Cookbook: Classifying RAG passages](https://docs.typesafe.ai/cookbooks/classifying_rag_passages) <sub>`官方文档` · `Py`</sub>
- [Cookbook: Line-by-line search](https://docs.typesafe.ai/cookbooks/semantic_find) <sub>`官方文档` · `Py` · `choice` · `noul`</sub>
- [Cookbook: Re-ranking](https://docs.typesafe.ai/cookbooks/rerank_typesafe) <sub>`官方文档` · `Py`</sub>

## 本仓库的示例

本仓库没有这个模式的示例；已有的示例见 [`examples/`](../../examples/)。 <sub>(机翻)</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](../benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

- **[Cookbook: Classifying RAG passages](https://docs.typesafe.ai/cookbooks/classifying_rag_passages)** ⭐ — 给每条召回的段落打分，再由代码决定哪些能进入回答模型 —— 矛盾的标记保留，夹带提示注入的直接丢弃。
  <sub>`官方文档` · `Py`</sub>

- **[Cookbook: Line-by-line search](https://docs.typesafe.ai/cookbooks/semantic_find)** ⭐ — 对一份服务条款做语义检索：一次请求用 Choice 给 218 个行号打分，同时用 Noul 判断文档里到底有没有答案。
  <sub>`官方文档` · `Py` · `choice` · `noul`</sub>

- **[Cookbook: Re-ranking](https://docs.typesafe.ai/cookbooks/rerank_typesafe)** ⭐ — 对 40 个法律检索问题各取 30 条 BM25 候选，按「问题-候选」逐对提问重排，top-1 与 top-10 准确率均大幅提升。
  <sub>`官方文档` · `Py`</sub>

- **[AutoGPT TypeSafe blocks](https://github.com/Significant-Gravitas/AutoGPT/tree/master/autogpt_platform/backend/backend/blocks/typesafe)** — 七个生产级 block（choice/score/yes-no/ask-many/route/pick-best/filter），带 UTF-8 字节预算、逐字报文留存和十一个测试文件。
  <sub>`开源项目` · ★100k+ · `Py` · `choice` · `score` · `noul` · 调用点 [`autogpt_platform/backend/backend/blocks/typesafe/_client.py`](https://github.com/Significant-Gravitas/AutoGPT/blob/HEAD/autogpt_platform/backend/backend/blocks/typesafe/_client.py)，2026-09-22 阅读</sub>

- **[FastMCP jev_search transform](https://github.com/PrefectHQ/fastmcp/blob/main/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py)** — 两段式 MCP 工具检索：先用一个宽 Choice 对整个目录粗排，再给候选短名单配完整描述，每个候选各配一个 Noul 判断它到底是否胜任。
  <sub>`开源项目` · ★10k+ · `Py` · `choice` · `noul` · 调用点 [`fastmcp_slim/fastmcp/experimental/transforms/jev_search.py`](https://github.com/PrefectHQ/fastmcp/blob/HEAD/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py)，2026-09-22 阅读</sub>

- **[Hindsight](https://github.com/hindsightai/hindsight)** — 智能体记忆服务器，可以把两件事交给决策模型：对召回候选逐条提一个 Noul 问题来重排，并可选地剔除无用和重复的记忆；在 LLM 处理之前，先用 Choice 问题判定简单的整合情形。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10k+ · vectorize-io · `Py` · `noul` · `choice` · 调用点 [`hindsight-api-slim/hindsight_api/engine/decision_model.py`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-api-slim/hindsight_api/engine/decision_model.py)，2026-11-05 模型阅读</sub>

- **[jcode: memory recall without embeddings](https://github.com/1jehuang/jcode)** — 把记忆召回的整套检索栈替换掉 —— 不用 embedding、不用 BM25、不用重排器 —— 改为对每条候选记忆批量问一个 Noul。
  <sub>`开源项目` · ★10k+ · `Rs` · `noul` · 调用点 [`crates/jcode-base/src/jev.rs`](https://github.com/1jehuang/jcode/blob/HEAD/crates/jcode-base/src/jev.rs)，2026-09-22 阅读</sub>

- **[LanceDB TypeSafeReranker](https://github.com/lancedb/lancedb/blob/main/python/python/lancedb/rerankers/typesafe.py)** — 向量数据库的重排器：对每条结果问一个 Noul，把「是」的概率当作绝对相关性分数 —— 可以跨查询比较。
  <sub>`开源项目` · ★10k+ · `Py` · `noul` · 调用点 [`python/python/lancedb/rerankers/typesafe.py`](https://github.com/lancedb/lancedb/blob/HEAD/python/python/lancedb/rerankers/typesafe.py)，2026-09-22 阅读</sub>

- **[oh-my-pi](https://github.com/can1357/oh-my-pi)** — 深度整合 IDE 的编程智能体。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10k+ · can1357 · `TS` · 调用点 [`packages/ai/src/judgment/native.ts`](https://github.com/can1357/oh-my-pi/blob/HEAD/packages/ai/src/judgment/native.ts)，2026-11-05 模型阅读</sub>

- **[OpenViking: retrieval reranking](https://github.com/volcengine/OpenViking)** — 单次批量请求里对每个候选文档问一个 Noul，直接把「是」的概率当相关性分数。
  <sub>`开源项目` · ★10k+ · `Py` · `noul` · 调用点 [`openviking/models/rerank/jev_rerank.py`](https://github.com/volcengine/OpenViking/blob/HEAD/openviking/models/rerank/jev_rerank.py)，2026-09-22 阅读</sub>

- **[XERJ](https://github.com/xerj-org/xerj)** — 一个本地优先的搜索引擎兼 MCP 服务器，打包为单个 Rust 二进制文件。可选的 `rerank` 阶段对每条靠前结果向 Jev 提一个 `noul`（`document` 是否回答了 state 中的查询？），再按概率重新排序。作者报告 FiQA 上的 nDCG@10 从 0.24 升至 0.36，总共 648 次搜索花费约 0.64 美元。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10k+ · xerj-org · `Rs` · `noul` · 调用点 [`engine/crates/xerj-rerank/src/lib.rs`](https://github.com/xerj-org/xerj/blob/HEAD/engine/crates/xerj-rerank/src/lib.rs)，2026-10-26 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-chat-jarvis](https://github.com/jev-chat/jev-chat-jarvis)** — 一个 Android 回复副驾：从屏幕文本判断意图、时机和风险，OCR 与文案起草交给另外的模型。
  <sub>`开源项目` · ★1k+ · `Java` · `choice` · `score` · `noul` · 调用点 [`cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt`](https://github.com/jev-chat/jev-chat-jarvis/blob/HEAD/cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt)，2026-09-22 阅读</sub>

- **[jevgrep (dzhng)](https://github.com/dzhng/jevgrep)** — 一个命令行工具和 Agent 技能，用“这段代码做什么”来找代码：`jg "遥测事件是如何记录的？" ./repo` 让 Jev 在目录、文件和声明层面判断相关性，返回相关文件、阅读线索和原文摘录。作者报告在 10 个 SWE-bench 任务上同样解决 8 个，成本约低 30%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · dzhng · `TS` · `noul` · 调用点 [`packages/core/test-node/provider-protocol.mjs`](https://github.com/dzhng/jevgrep/blob/HEAD/packages/core/test-node/provider-protocol.mjs)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[kody](https://github.com/kody-hq/kody)** — AI 智能体的云端之家：记忆、密钥、代码和自动化都通过 Cloudflare Workers 上的 MCP 提供。付费方案下，当混合检索返回的候选难分高下时，Jev 按四级相关性评分给每个候选打分，弱匹配被去掉；调用失败或置信度过低时保留原来的混合排序。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★1k+ · kentcdodds · `TS` · 调用点 [`packages/worker/src/mcp/tools/search-jev-rerank.ts`](https://github.com/kody-hq/kody/blob/HEAD/packages/worker/src/mcp/tools/search-jev-rerank.ts)，2026-09-22 阅读</sub>

- **[memsearch](https://github.com/zilliztech/memsearch)** — 供 Claude Code、Codex 等 AI 编程智能体共用的语义记忆，以 Markdown 文件保存，用 Milvus 建索引。可选的 Jev 重排把查询和全部候选放进一次请求，对每段候选提一个 noul，问它是否陈述了查询要找的信息，再按这些概率排序。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★1k+ · zilliztech · `Py` · 调用点 [`src/memsearch/jev_reranker.py`](https://github.com/zilliztech/memsearch/blob/HEAD/src/memsearch/jev_reranker.py)，2026-09-22 阅读</sub>

- **[no-mistakes: Jev review pre-brief, measured and retired](https://github.com/kunchenguid/no-mistakes/pull/1165)** — 为代码审查预选上下文：每个候选文件问一个 Score —— 测了两次后被移除：计费输入明显增加、耗时几乎没有收益；离线回放还表明，候选列表根本够不到审查发现实际所在的位置。
  <sub>`基准测试` · ★1k+ · `Go` · `score` · 作者结论：不利（作者自述，未经本仓库复现）</sub>

- **[pg-jev](https://github.com/realZachi/pg-jev)** — 一个真正的 PostgreSQL 扩展，把三个原语暴露成 SQL 函数 —— 语义判断可以直接写进任意行类型的 WHERE 子句。
  <sub>`开源项目` · ★1k+ · `Py` · `sh` · `choice` · `score` · `noul` · 调用点 [`sql/jev--0.2.0.sql`](https://github.com/realZachi/pg-jev/blob/HEAD/sql/jev--0.2.0.sql)，2026-09-22 阅读</sub>

- **[Apple RAG](https://github.com/BingoWon/apple-rag-mcp)** — 一个面向 Apple 开发者文档和 WWDC 讲座文字稿的 MCP 服务器和命令行工具：先用符号与向量混合召回候选段落，再由 Jev 按查询的 API、平台和系统版本要求，给每段从“无关”到“直接有用”打分，最好的段落连同 URL 返回。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · BingoWon · `TS` · `score` · 调用点 [`worker/services/reranker.ts`](https://github.com/BingoWon/apple-rag-mcp/blob/HEAD/worker/services/reranker.ts)，2026-11-27 模型阅读</sub>

- **[Blink](https://github.com/ellipsis-dev/blink)** — 把 Jev 当代码库导航器。每走到一层目录，就判断哪些文件和当前问题最相关，再继续往下找。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · 调用点 [`src/search.ts`](https://github.com/ellipsis-dev/blink/blob/HEAD/src/search.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Coding Agent Toolkit](https://github.com/GaganSD/coding-agent-toolkit)** — 一组 Pi 编程智能体扩展。在 pi-web-search 中，Jev 评判每条搜索结果：摘录是否回答了查询、是否跑题、是否自成一体、属于哪种安全类别（如提示注入），以及这些结果合起来是否无需再搜就能作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · GaganSD · `TS` · `noul` · `choice` · 调用点 [`pi-web-search/src/classifier/judge.ts`](https://github.com/GaganSD/coding-agent-toolkit/blob/HEAD/pi-web-search/src/classifier/judge.ts)，2026-11-27 模型阅读</sub>

- **[deepdoc](https://github.com/oqura-ai/deepdoc)** — 本地深度研究工具，把你自己的文件整理成 Markdown 报告：Jev 对 Qdrant 返回的每个段落回答四个 noul（是否相关、能否作为证据、是否与查询前提矛盾、是否含提示注入），据此过滤并重排；再对每个必需小节回答一个 noul，决定是否再研究一轮。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · oqura-ai · `Py` · `noul` · 调用点 [`deepresearch/jev_integration.py`](https://github.com/oqura-ai/deepdoc/blob/HEAD/deepresearch/jev_integration.py)，2026-12-10 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)** — DeepSeek Harness 插件，提供 12 项需手动开启的功能，用 Jev 作为判断模型：技能选择和 glob 结果排序（每个候选一个 `noul`）、完成度与目标检查、偏离提醒、插话路由、工具输出和测试日志过滤，以及对单个工作区操作的审批。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · luobosibing2 · `TS` · `noul` · 调用点 [`packages/jev/src/selection.ts`](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts)，2026-10-28 模型阅读</sub>

- **[hippo-memory](https://github.com/kitfunso/hippo-memory)** — 受生物启发的智能体记忆：衰减、检索强化与巩固。零运行时依赖，基于 SQLite。 <sub>(机翻)</sub>
  <sub>`基准测试` · ★100+ · kitfunso · `TS` · 调用点 [`src/infra/rerankers/endpoint.ts`](https://github.com/kitfunso/hippo-memory/blob/HEAD/src/infra/rerankers/endpoint.ts)，2026-11-05 模型阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jegrep](https://github.com/can1357/jegrep)** — 不建索引、不用向量嵌入的代码语义 grep：用 Jev 的 noul 先判断每个路径、再判断读到的段落是否符合你的描述，每个都给出“是”的概率，所以阈值在各批之间可比；结果以行范围返回。作者估计，在几千个文件中做一次典型搜索约花 0.005 美元。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · can1357 · `Rs` · 调用点 [`src/jev.rs`](https://github.com/can1357/jegrep/blob/HEAD/src/jev.rs)，2026-09-22 阅读</sub>

- **[jev-doc-search](https://github.com/VectifyAI/jev-doc-search)** — 教程：用 Jev 的 `Choice` 在长 PDF 中找到回答问题的那一页。短文档每页一个选项；长文档则沿 PageIndex 树逐层向下，每层对章节标题和摘要做一次小规模 `Choice`，从而避开 255 个选项和 32k token 的上限。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★100+ · VectifyAI · `Py` · `choice` · 调用点 [`page_search.py`](https://github.com/VectifyAI/jev-doc-search/blob/HEAD/page_search.py)，2026-10-26 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[jev-mcp](https://github.com/jkudish/jev-mcp)** — 现成的 Agent 判断工具箱：事实核验、内容筛查、语义排序、分类和信息提取，各自独立成工具。
  <sub>`插件` · ★100+ · `JS` · `choice` · `score` · `noul` · 调用点 [`src/provider.ts`](https://github.com/jkudish/jev-mcp/blob/HEAD/src/provider.ts)，2026-09-22 阅读</sub>

- **[jev-search](https://github.com/superagents-lab/jev-search)** — Jev 驱动的网页搜索：先选时间窗口和最佳查询改写，再分批对结果逐条用 noul 重排。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · `noul` · 调用点 [`src/lib/typesafe.ts`](https://github.com/superagents-lab/jev-search/blob/HEAD/src/lib/typesafe.ts)，2026-09-22 阅读</sub>

- **[jev-shell-history](https://github.com/mrnugget/jev-shell-history)** — Fish 风格的 zsh 历史自动建议，由 Jev 排序而不是按时间。
  <sub>`开源项目` · ★100+ · mrnugget · `TS` · 调用点 [`src/cli.ts`](https://github.com/mrnugget/jev-shell-history/blob/HEAD/src/cli.ts)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jev4pg](https://github.com/Sheltercosmo/jev4pg)** — 为 PostgreSQL 提供自然语言 SQL 和 41 个语义算子。过滤、抽取、排序、匹配和核验以有上限的批次交给 Jev，答案须先通过校验；choice 选项需达 0.55、noul 需达 0.8 才算成立。作者报告其准确率为 98%，pg-jev 的请求路径为 92%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · Sheltercosmo · `Py` · `choice` · `noul` · 调用点 [`sdd/generic/jev.py`](https://github.com/Sheltercosmo/jev4pg/blob/HEAD/sdd/generic/jev.py)，2026-10-26 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jevbox](https://github.com/extend-hq/jevbox)** — 自托管、带权限控制的文档库，搜索由决策模型完成：Jev 用 choice 问题在类别、文档和章节之间做束搜索，为每段来源文字的有用程度打分，并为新文档选文件夹；随后由聊天模型给出带引用的回答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · extend-hq · `TS` · `choice` · `score` · 调用点 [`server/jev.ts`](https://github.com/extend-hq/jevbox/blob/HEAD/server/jev.ts)，2026-11-26 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[jevgrep](https://github.com/nassim-arifette/jevgrep)** — 为不知道符号名的智能体做的代码搜索：把已授权的仓库切成片段，对每个片段用一个 Jev noul 判断它是否回答了你的问题，再返回原样的代码摘录及其路径和行号；可通过命令行或本地 MCP 使用。远程调用默认关闭，需按项目开启。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · nassim-arifette · `TS` · 调用点 [`experiments/jev-contract/probe.mjs`](https://github.com/nassim-arifette/jevgrep/blob/HEAD/experiments/jev-contract/probe.mjs)，2026-09-24 阅读</sub>

- **[jevmem](https://github.com/Avinash-jetwani/jevmem)** — 为 Claude Code、Cursor 和 Codex 提供项目记忆：用 Jev 的 noul 判断聊天中的一个决定值不值得保留，保留的写进 JEVMEM.md，相关时再带回来；文件编辑和命令会先对照这些记录检查。作者的测试中，Claude 在 72 次会话里有 66 次遵循了这些决定，不用它时是 28 次，手动维护 CLAUDE.md 时是 67 次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · avinash-jetwani · `TS` · 调用点 [`src/jev.ts`](https://github.com/Avinash-jetwani/jevmem/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[jgrep](https://github.com/keltokhy/jgrep)** — 以描述为模式的 grep：每一行变成一个 Jev noul，默认概率达到 0.5 即算匹配；并发判断、按输入顺序输出，所以也能用在 tail -f 上。作者在 994 条 Hacker News 标题上测得，一条描述用时 4.6 秒、花费 0.012 美元。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · keltokhy · `Py` · 调用点 [`bench/code_review.py`](https://github.com/keltokhy/jgrep/blob/HEAD/bench/code_review.py)，2026-09-22 阅读</sub>

- **[neo4jev](https://github.com/jexp/neo4jev)** — 把 Jev 塞进知识图谱。每走到一个节点，判断下一条最值得走的边，再一路找下去。
  <sub>`开源项目` · ★100+ · `Py` · `choice` · 调用点 [`src/neo4jev/navigator.py`](https://github.com/jexp/neo4jev/blob/HEAD/src/neo4jev/navigator.py)，2026-09-22 阅读</sub>

- **[neurolink](https://github.com/juspay/neurolink)** — 用一套 TypeScript 接口对接多家 AI 供应商，覆盖生成、流式与决策三种推理形态；决策由 TypeSafe Jev 或开源权重的 Laya 返回类型化、经过校准的判断，而非文本。 <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · juspay · `TS` · 调用点 [`src/lib/providers/typesafe.ts`](https://github.com/juspay/neurolink/blob/HEAD/src/lib/providers/typesafe.ts)，2026-09-22 阅读</sub>

- **[RikkaHub Plus · Lantern](https://github.com/MiaoWuNYA/rikkahub-sillytavern-android)** — 面向 SillyTavern 式角色扮演的 Android 聊天客户端，是 RikkaHub 的 Kotlin 分支。可选的 Jev 决策功能对每条记忆问一个 `noul`（它与当前对话是否相关？），以此代替嵌入检索；还给主模型一个 `judge` 工具，用于是非、选择和评分问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · MiaoWuNYA · `Kt` · `noul` · `choice` · `score` · 调用点 [`app/src/main/java/me/rerere/rikkahub/data/ai/jev/JevPrompts.kt`](https://github.com/MiaoWuNYA/rikkahub-sillytavern-android/blob/HEAD/app/src/main/java/me/rerere/rikkahub/data/ai/jev/JevPrompts.kt)，2026-10-29 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[SiftRank](https://github.com/noperator/siftrank)** — 按提示词给大量文本排序的 Go 命令行工具和库，做法是反复随机分批比较。使用 `--provider jev` 时，每批成为一次 Jev 请求，每对条目问一个 `noul`（这一条是否应排在那一条之前？），按概率之和给该批排序。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · noperator · `Go` · `noul` · 调用点 [`pkg/siftrank/jev_provider.go`](https://github.com/noperator/siftrank/blob/HEAD/pkg/siftrank/jev_provider.go)，2026-10-29 模型阅读</sub>

- **[skillbox](https://github.com/kitze/skillbox)** — 一个自托管、带版本管理的 AI 代理技能库，支持 MCP 和按范围授权的客户端：可选的推荐功能为每个候选技能向 Jev 提一道评分题，按 0 到 4 评估它对当前任务有多大用处；没有密钥或调用失败时退回确定性搜索。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · kitze · `TS` · `score` · 调用点 [`src/server/recommendations.ts`](https://github.com/kitze/skillbox/blob/HEAD/src/server/recommendations.ts)，2026-12-04 模型阅读</sub>

- **[skillranker](https://github.com/Dicklesworthstone/skillranker)** — 用当前会话上下文给智能体的技能排序以决定下一步，带 Claude Code hook。
  <sub>`插件` · ★100+ · dicklesworthstone · `Rs` · 调用点 [`src/jev/endpoint.rs`](https://github.com/Dicklesworthstone/skillranker/blob/HEAD/src/jev/endpoint.rs)，2026-09-22 阅读</sub>

- **[sys1grep](https://github.com/uehaj/sys1grep)** — 按含义 grep 的工具，现名 sys1grep：对每一行，Jev 回答一个 noul，判断这一行是否符合给定含义（例如“网络故障”），再由阈值决定是否匹配。多个含义可用 AND、OR、NOT 组合，可先用正则预筛行，含义和文本可以是不同语言。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · uehaj · `JS` · 调用点 [`sys1grep.mjs`](https://github.com/uehaj/sys1grep/blob/HEAD/sys1grep.mjs)，2026-11-05 模型阅读</sub>

- **[vector-graph-rag](https://github.com/zilliztech/vector-graph-rag)** — 把实体和关系作为向量存进 Milvus 的 Graph RAG，无需图数据库。两阶段 Jev 重排先针对查询给每条候选关系提一个 noul，再给排名靠前的关系所指向的段落打分；按作者的测试，在 MuSiQue 和 2Wiki（各 1,000 题）上平均 Recall@5 为 86.61%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · zilliztech · `Py` · 调用点 [`src/vector_graph_rag/llm/jev.py`](https://github.com/zilliztech/vector-graph-rag/blob/HEAD/src/vector_graph_rag/llm/jev.py)，2026-09-22 阅读</sub>

- **[warrenduffer](https://github.com/arimanyus/warrenduffer)** — 面向印度股票的日内交易机器人，下的是真实订单，没有模拟盘：Jev 分两轮给 Nifty 50 成分股排序，并决定止盈和离场；代码负责每笔仓位、设置止损，并在触及每日亏损上限时停止交易，经 Zerodha Kite 或 Kotak Neo 下单。回放功能可在过去某一天的数据上跑同一套循环。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · arimanyus · `TS` · 调用点 [`src/model/jev.ts`](https://github.com/arimanyus/warrenduffer/blob/HEAD/src/model/jev.ts)，2026-09-24 阅读</sub>

- **[webctl](https://github.com/dorkitude/webctl)** — 给智能体用的网页搜索 CLI：同时查询 3 个搜索后端，让 Jev 结合查询和目标给每条结果打分（是否切题、来源是否可靠），保留高分结果，再用 MinHash 和 Jev 去重。加 --filter-chunks 时会抓取排名靠前的页面，只保留 Jev 判为相关的段落。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · dorkitude · `Go` · 调用点 [`internal/jev/client.go`](https://github.com/dorkitude/webctl/blob/HEAD/internal/jev/client.go)，2026-09-22 阅读</sub>

- **[狗头军师 Jev Chat](https://github.com/shengjidaguai-china/goutoujunshi-chat)** — 聊天回复助手（桌面悬浮窗、Android 悬浮助手、iOS 键盘），基于 Jev Android。它根据可见对话或截图向 Jev 询问字面问题、对方意图、危险程度、是否现在回复以及最佳行动，再让 Jev 在起草的回复中挑选。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · shengjidaguai-china · `Kt` · `choice` · `score` · `noul` · 调用点 [`integrations/jev_android/app/src/main/java/com/jev/probe/jev/JevQuestions.kt`](https://github.com/shengjidaguai-china/goutoujunshi-chat/blob/HEAD/integrations/jev_android/app/src/main/java/com/jev/probe/jev/JevQuestions.kt)，2026-10-26 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[Ad Lab](https://github.com/artemnovitckii/ad-pattern-lab)** — 把竞争对手的广告整理成可检索的研究库：Jev 直接读取每张广告创意图片，用选择题和打分题从七个维度对其分类，方便你在制作下一条广告前筛选、找到值得研究的样例。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · artemnovitckii · `JS` · `choice` · `score` · 调用点 [`lib/providers.mjs`](https://github.com/artemnovitckii/ad-pattern-lab/blob/HEAD/lib/providers.mjs)，2026-12-18 模型阅读</sub>

- **[App Store Indexor](https://github.com/soloiaros/archies-appstore-lookup)** — 根据一句模糊的描述查找 App Store 应用：先用嵌入和关键词筛出至多 120 个，再经 OpenRouter 向 Jev 发一次请求，对每个应用问一个 noul，判断它是否符合描述；概率低于 30% 的应用会被剔除；最高概率低于 65% 时，再发一次请求，加入与命中应用标签相同的应用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · soloiaros · `TS` · `noul` · 调用点 [`lib/jev/score.ts`](https://github.com/soloiaros/archies-appstore-lookup/blob/HEAD/lib/jev/score.ts)，2026-12-10 模型阅读</sub>

- **[every](https://github.com/sufianetaouil/every)** — 对代码库里每一个函数问一个是非问题，几秒内得到排序结果 —— 模式本身是一个问题的 grep。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · sufianetaouil · `Py` · 调用点 [`reference/probe_jev.py`](https://github.com/sufianetaouil/every/blob/HEAD/reference/probe_jev.py)，2026-09-22 阅读</sub>

- **[grev](https://github.com/aurorainfra/grev)** — 用提问代替模式匹配的 Unix 过滤工具：`grev 'is a vegan meal' menu.txt` 只保留 Jev 回答“是”的行；配套工具还会用到 choice 的置信度或路径分数。默认固定 jev-1.13.0，因为阈值是按模型版本调的。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · aurorainfra · `Go` · 调用点 [`internal/jev/price.go`](https://github.com/aurorainfra/grev/blob/HEAD/internal/jev/price.go)，2026-10-24 模型阅读</sub>

- **[HelpMe JEV](https://github.com/GuSheng107/helpme-jev)** — 一个自托管的助手，帮你应对棘手对话和日常决策：Jev 分析聊天中的意图、风险、情绪和需求，回答你自己提出的是非、选择和打分问题，并对大模型起草的候选回复排序。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · GuSheng107 · `Py` · `noul` · `choice` · `score` · 调用点 [`app/clients/jev_client.py`](https://github.com/GuSheng107/helpme-jev/blob/HEAD/app/clients/jev_client.py)，2026-12-18 模型阅读</sub>

- **[Hermes Switchyard](https://github.com/bgrablin/hermes-switchyard)** — Hermes Agent 插件，把会话中的小决策交给 Jev，并在你设定的范围内依据答案行动：每一轮需要多少推理力度、加载哪个技能、计算机操作中点击哪个控件，以及对历史会话搜索结果重新排序；每次决策都会留下本地记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · bgrablin · `Py` · `choice` · `noul` · `score` · 调用点 [`hermes_switchyard/client.py`](https://github.com/bgrablin/hermes-switchyard/blob/HEAD/hermes_switchyard/client.py)，2026-11-07 模型阅读</sub>

- **[hermes-jev](https://github.com/keeltrace/hermes-nerve)** — 类型化的 System One 决策、排序、校验，以及可选启用的 Hermes 工具闸门。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · keeltrace · `Py` · 调用点 [`hermes_nerve/client.py`](https://github.com/keeltrace/hermes-nerve/blob/HEAD/hermes_nerve/client.py)，2026-09-22 阅读</sub>

- **[hev reranker](https://github.com/hev/reranker)** — 一个出自讲座《Decision Models as Rerankers》的 Python 库：rerank() 用决策模型（默认 Jev）为文档打分，可逐篇或批量为每篇文档提一道相关性是非题，也可对全部文档提一道选择题，然后按得分从高到低返回。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · hev · `Py` · `noul` · `choice` · 调用点 [`hev_rerank/jev.py`](https://github.com/hev/reranker/blob/HEAD/hev_rerank/jev.py)，2026-12-04 模型阅读</sub>

- **[jev](https://github.com/BorisLeMeec/jev)** — 一个 Jev 的 Claude Code 插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · borislemeec · `Go` · 调用点 [`internal/typesafe/client.go`](https://github.com/BorisLeMeec/jev/blob/HEAD/internal/typesafe/client.go)，2026-09-22 阅读</sub>

- **[Jev Account Filter](https://github.com/caiweihan/jev-account-filter)** — 把视频平台账号（抖音、快手、YouTube、哔哩哔哩）作为数据集来源进行筛选：根据账号的视频标题、封面缩略图、名称和简介，用一次 Jev 请求判断其类别、相关概率、每个视频的相关度以及最佳视频。手语创作者是已验证的场景。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · caiweihan · `Py` · `choice` · `noul` · 调用点 [`account_filter/screening/classifier.py`](https://github.com/caiweihan/jev-account-filter/blob/HEAD/account_filter/screening/classifier.py)，2026-10-31 模型阅读</sub>

- **[Jev Chat Jarvis (iOS keyboard)](https://github.com/jev-chat/jev-chat-jarvis-ios)** — Jev Chat Jarvis 的 iOS 键盘版：在任意聊天 App 中复制一条消息，自定义键盘就会显示 Jev 对其意图（`choice`）和风险（`score`）的判断，以及由 Jev 用另一道 `choice` 排序的候选回复，点一下即可插入。可选的扩展通过本地 OCR 读取屏幕。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jev-chat · `Swift` · `choice` · `score` · 调用点 [`Shared/JevJudge.swift`](https://github.com/jev-chat/jev-chat-jarvis-ios/blob/HEAD/Shared/JevJudge.swift)，2026-10-30 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[Jev Graph Search](https://github.com/Emlembow/jev-graph-search)** — 为 AI 智能体在本地 Obsidian 库或 Logseq 文件夹中查找笔记和段落：先在本机生成候选短名单，再就每个候选向 Jev 提一个相关性是非题并据此排序，返回原文段落及其出处。提供命令行工具和智能体技能两种形式。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Emlembow · `JS` · `noul` · 调用点 [`src/jev.js`](https://github.com/Emlembow/jev-graph-search/blob/HEAD/src/jev.js)，2026-11-03 模型阅读</sub>

- **[Jev RAG](https://github.com/aifabrice/jev-rag)** — 用 SQLite FTS5/BM25 索引本地文档，再对每个候选文段询问一个 Jev Noul，按返回的相关性概率重排，并可选生成带引用的回答。
  <sub>`开源项目` · ★10+ · aifabrice · `Py` · `noul` · 调用点 [`local_kb.py`](https://github.com/aifabrice/jev-rag/blob/HEAD/local_kb.py)，2026-09-26 阅读 · ⚠ `需第三方密钥` `疑似 AI 生成` `作者自荐`</sub>

- **[JEV Reranking Comparisons](https://github.com/carlaiau/jev-reranking)** — 把 Jev 当作零样本重排器的基准：对每个查询与候选各问一个是否相关的 noul，用概率对 MS MARCO 段落和文档集（TREC DL 2019）以及 TREC-1 WSJ 上的 BM25 结果重新排序，与已发表的 BERT 重排器对比，并记录耗时和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · carlaiau · `Py` · `noul` · 调用点 [`reranking/jev.py`](https://github.com/carlaiau/jev-reranking/blob/HEAD/reranking/jev.py)，2026-11-07 模型阅读</sub>

- **[jev-axi](https://github.com/shiftynick/jev-axi)** — 一个把 Jev 放在编程代理之前的命令行工具：Claude Code 或 Codex 钩子询问每条命令是否具有破坏性、是否泄露密钥，据此拦截或请人确认；内置流程还能审查 diff、分析构建日志、把关提交和推送、为文件排序，并附 GitHub Action。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · shiftynick · `TS` · `noul` · `score` · `choice` · 调用点 [`src/recipes/questions.ts`](https://github.com/shiftynick/jev-axi/blob/HEAD/src/recipes/questions.ts)，2026-12-04 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-cli (jevctl)](https://github.com/Nasrallah-AL/jev-cli)** — 一个用于类型化判断的命令行工具（npm 包 jevctl）：verify 命令问 Jev 证据是支持、反驳还是未涉及每条论断，以及论断依据哪条证据；其他命令可检测注入、分类、抽取、查找、重排序、匹配、路由、把关工具调用和压缩对话记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Nasrallah-AL · `TS` · `choice` · 调用点 [`src/core/verify.ts`](https://github.com/Nasrallah-AL/jev-cli/blob/HEAD/src/core/verify.ts)，2026-12-04 模型阅读</sub>

- **[jev-judge-mcp](https://github.com/PyModel/jev-judge-mcp)** — 面向 MCP 智能体的带类型判断工具：把 TypeSafe Jev 模型包装成 verify、screen、find、classify、rerank、decide、compare 等工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · pymodel · `Py` · 调用点 [`src/jev_judge_mcp/domain/questions.py`](https://github.com/PyModel/jev-judge-mcp/blob/HEAD/src/jev_judge_mcp/domain/questions.py)，2026-09-24 阅读</sub>

- **[jev-rag-benchmark](https://github.com/erendikmenn/jev-rag-benchmark)** — 可复现的基准：衡量 Jev 在 RAG 里的重排质量、延迟与成本。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · erendikmenn · `Py` · 调用点 [`src/jev_rag_benchmark/rerankers.py`](https://github.com/erendikmenn/jev-rag-benchmark/blob/HEAD/src/jev_rag_benchmark/rerankers.py)，2026-09-22 阅读 · 作者结论：有利（作者自述，未经本仓库复现）</sub>

- **[jev-recall](https://github.com/samdotmak/jev-recall)** — 按相关性而非相似度召回：用 Jev 过滤 AI 助手的记忆。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · samdotmak · `TS` · 调用点 [`src/jev_recall/core.py`](https://github.com/samdotmak/jev-recall/blob/HEAD/src/jev_recall/core.py)，2026-09-22 阅读</sub>

- **[jev-rerank-bench](https://github.com/anessbelbati/jev-rerank-bench)** — 与专用重排模型在 14 个数据集上的独立横评。
  <sub>`基准测试` · ★10+ · anessbelbati · `Py` · 调用点 [`rerankers/jev.py`](https://github.com/anessbelbati/jev-rerank-bench/blob/HEAD/rerankers/jev.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-reranker](https://github.com/hotchpotch/jev-reranker)** — 用 Jev 为 Python 的 RAG 做相关性过滤与重排。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · hotchpotch · `Py` · 调用点 [`src/jev_reranker/reranker.py`](https://github.com/hotchpotch/jev-reranker/blob/HEAD/src/jev_reranker/reranker.py)，2026-09-24 阅读</sub>

- **[jev-retrieval](https://github.com/romeromarcelo/jev-retrieval)** — 语义化的代码与文档检索 CLI：BM25 负责召回，TypeSafe Jev 负责校准后的精确筛选。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · romeromarcelo · `Rs` · 调用点 [`src/jev/client.rs`](https://github.com/romeromarcelo/jev-retrieval/blob/HEAD/src/jev/client.rs)，2026-09-24 阅读</sub>

- **[jev-search](https://github.com/larguesa/jev-search)** — 通过 OpenRouter 用 Jev 做实验性语义行检索的 Python CLI。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · larguesa · `Py` · 调用点 [`jev_search.py`](https://github.com/larguesa/jev-search/blob/HEAD/jev_search.py)，2026-09-22 阅读</sub>

- **[jev-search-rerank-eval](https://github.com/zhuyansen/jev-search-rerank-eval)** — TypeSafe Jev 重排能否胜过向量检索？在 Agent Skills Hub 目录上做分级相关性评测（9,831 对、164 条中英文查询），并测量了“裁判循环”偏差。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · zhuyansen · `Py` · 调用点 [`src/jse/openrouter.py`](https://github.com/zhuyansen/jev-search-rerank-eval/blob/HEAD/src/jse/openrouter.py)，2026-09-24 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-skill-router](https://github.com/shimo4228/jev-skill-router)** — Claude Code 钩子：每条提示都问 Jev 哪个已安装的技能合适。先用一个 choice 给全部技能排序，同时用三个 noul 判断提示本身；再用 choice 和逐个技能的 noul 评判前三名，低于 0.30 就不推荐。影子模式只记日志；作者用了一周，539 次推荐中只有 28 次随后调用了该技能。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · shimo4228 · `Py` · 调用点 [`scripts/jev_client.py`](https://github.com/shimo4228/jev-skill-router/blob/HEAD/scripts/jev_client.py)，2026-09-22 阅读 · ⚠ `实测后未采用`</sub>

- **[jevcrawl](https://github.com/RayenMlayeh/jevcrawl)** — 为智能体的问题爬取网站的 MCP 服务器和命令行工具。每个页面发一次 Jev 请求：对每个文本块问一个 `noul`（它是否有助于回答目标问题？），对每个链接问两个（是否直接通向答案页，或通向相关栏目）；最后再用一个 `noul` 判断保留的摘录是否已完整回答问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · RayenMlayeh · `Py` · `noul` · 调用点 [`jevcrawl/decide/questions.py`](https://github.com/RayenMlayeh/jevcrawl/blob/HEAD/jevcrawl/decide/questions.py)，2026-10-28 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[JevGPT: Thinking Fast and Slow in Autonomous Research](https://github.com/sunyasheng/JevGPT)** — 论文 arXiv 2610.18272 的研究 Agent。GPT-5.5 规划检索并写出答案；在 BrowseComp-Plus 问答中，对每个被检查的文档区域和每个查询，Jev 回答一个 Choice（在编号的原文行中选出答案所在行）和一个 Noul（该区域是否涉及该查询），在多个文档上并行运行。GPT 拿到的是原文行。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · sunyasheng · `TS` · `Py` · `choice` · `noul` · 调用点 [`runtime/pi-serini/src/extensions/jev_find_v1.ts`](https://github.com/sunyasheng/JevGPT/blob/HEAD/runtime/pi-serini/src/extensions/jev_find_v1.ts) · ⚠ `需第三方密钥` `宣称未核实` `作者自荐`</sub>

- **[JevPDF](https://github.com/kylemclaren/jevpdf)** — 按语义搜索 PDF：pdf.js 在浏览器里逐页提取文本行，Jev 对每一行回答一个 Noul（“这一行是否回答了查询？”），每批最多 16 行、共享整页文本作为 state；概率不低于 0.55 的行被高亮并按概率排序。只发送文本，API key 由服务端代理持有。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · kylemclaren · `TS` · `noul` · 调用点 [`src/lib/jev-config.ts`](https://github.com/kylemclaren/jevpdf/blob/HEAD/src/lib/jev-config.ts)，2026-09-23 阅读 · ⚠ `作者自荐`</sub>

- **[jevql](https://github.com/kylemclaren/jevql)** — 给 Postgres 用的语义 SQL，由 Jev 驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · kylemclaren · `Go` · 调用点 [`sdk/go/jevql.go`](https://github.com/kylemclaren/jevql/blob/HEAD/sdk/go/jevql.go)，2026-09-22 阅读</sub>

- **[jevreel](https://github.com/DeepAleph/jevreel)** — 无需向量嵌入的视频搜索 MCP 服务器和智能体技能：把视频帧排成每张六十帧、带标注的缩略图拼版，由 Jev 对每张拼版回答一个是非题（是否出现在这一分钟）和一个“在哪里”的 choice，再在完整帧上复核最佳时间窗。智能体得到时刻、时间点和概率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · DeepAleph · `Py` · `noul` · `choice` · `score` · 调用点 [`src/jevreel/judge.py`](https://github.com/DeepAleph/jevreel/blob/HEAD/src/jevreel/judge.py)，2026-10-31 模型阅读</sub>

- **[jevsearch](https://github.com/kylemclaren/jevsearch)** — shadcn/ui 的 ⌘K 站内搜索组件：先用本地关键词匹配立即出结果，再把前 20 条一次性发给 Jev（每个候选一个 Noul、一个选出最佳页面的 Choice、一个判断是否有页面能回答的 Noul），据此重排或剔除结果；TypeSafe 变慢或不可用时保留关键词排序。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · kylemclaren · `TS` · `noul` · `choice` · 调用点 [`src/lib/jev-search-server.ts`](https://github.com/kylemclaren/jevsearch/blob/HEAD/src/lib/jev-search-server.ts)，2026-09-23 阅读 · ⚠ `宣称未核实` `作者自荐`</sub>

- **[jgrep (npm: jevgrep)](https://github.com/kyu1204/jgrep)** — 按代码的作用来 grep：对每个代码块、diff 块或 CSV 行问一个 Noul，输出带概率的 file:line 命中。--diff 用一条英文规则在 CI 里为 PR 把关（退出码 0 命中 / 1 干净 / 2 出错）；--tests 列出一次 diff 可能影响的测试文件。
  <sub>`开源项目` · ★10+ · kyu1204 · `TS` · `noul` · `choice` · `score` · 调用点 [`src/providers.ts`](https://github.com/kyu1204/jgrep/blob/HEAD/src/providers.ts)，2026-09-23 阅读 · ⚠ `宣称未核实` `作者自荐`</sub>

- **[laya-jev-GraphRAG](https://github.com/bodepudimuneendra-netizen/ConsciousDB)** — 一个智能体式 GraphRAG 引擎，可切换 System One 决策模型（本地 Laya 或云端 Jev）。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bodepudimuneendra-netizen · `Py` · 调用点 [`graphrag_neo4j_laya/graphrag/models/jev.py`](https://github.com/bodepudimuneendra-netizen/ConsciousDB/blob/HEAD/graphrag_neo4j_laya/graphrag/models/jev.py)，2026-09-24 阅读</sub>

- **[milvus-model](https://github.com/milvus-io/milvus-model)** — 把 OpenAI、SentenceTransformers 等嵌入与重排模型集成进来的库，用于 Milvus 等向量数据库中的语义检索；Jev 是其中一个可用的重排器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · milvus-io · `Py` · 调用点 [`src/pymilvus/model/reranker/jev.py`](https://github.com/milvus-io/milvus-model/blob/HEAD/src/pymilvus/model/reranker/jev.py)，2026-09-24 阅读</sub>

- **[NucleiSniper](https://github.com/MorDavid/NucleiSniper)** — 单脚本的 Nuclei 扫描流水线：先为每个目标做指纹识别，再让 Jev 按 0–4 分的评分标准分批给每个 Nuclei 模板与该目标的相关度打分，然后按得分从高到低运行全部模板，让可能的发现更早出现。超出 Jev token 上限的批次会自动拆分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · MorDavid · `Py` · `score` · 调用点 [`NucleiSniper.py`](https://github.com/MorDavid/NucleiSniper/blob/HEAD/NucleiSniper.py)，2026-10-31 模型阅读</sub>

- **[oko](https://github.com/bartlomein/oko)** — 通过 MCP 为 Codex、Claude Code 与 OpenCode 做代码检索：直接给出相关源码片段，让智能体少读无关代码。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · bartlomein · `Rs` · 调用点 [`scripts/benchmark-public/replay/replay.py`](https://github.com/bartlomein/oko/blob/HEAD/scripts/benchmark-public/replay/replay.py)，2026-09-24 阅读 · ⚠ `宣称未核实`</sub>

- **[OpenCode plugin for decision models](https://github.com/atvari-eu/opencode-decisions)** — OpenCode 插件，由 Jev 筛查工具结果中的垃圾内容和提示注入、审查权限请求、为每一轮选择模型和推理强度、在上下文压缩时决定保留或丢弃工具调用、检查智能体是否过早停下，并按语义搜索代码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · atvari-eu · `TS` · `noul` · `choice` · `score` · 调用点 [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts)，2026-11-20 模型阅读</sub>

- **[Parallax](https://github.com/zilize/parallax-dsh)** — DeepSeek Harness 插件，用于在本地 SQLite 语料库中查找某个主题的 arXiv 论文：智能体按关键词召回并组合集合，然后由 Jev 用一个 noul 按纳入标准筛选每篇论文（p ≥ 0.5 保留），再用多个 noul 或一个 choice 把论文分到各主题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · zilize · `TS` · `noul` · `choice` · 调用点 [`src/sets/jev.ts`](https://github.com/zilize/parallax-dsh/blob/HEAD/src/sets/jev.ts)，2026-11-06 模型阅读</sub>

- **[pi-jev](https://github.com/madeye/pi-jev)** — 用 Jev 辅助文件检索与请求缓存，让 Pi 工作流更快。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · madeye · `TS` · 调用点 [`src/jev.ts`](https://github.com/madeye/pi-jev/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[pi-jev-skill-picker](https://github.com/safzanpirani/pi-jev-skill-picker)** — 用 Jev 给当前任务的 Pi Agent 技能排序。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · safzanpirani · `TS` · 调用点 [`extensions/jev.ts`](https://github.com/safzanpirani/pi-jev-skill-picker/blob/HEAD/extensions/jev.ts)，2026-09-22 阅读</sub>

- **[skimmer](https://github.com/dorkitude/skimmer)** — 把网页、文件和列表精简到只剩与目标相关部分的命令行工具：每个约 2,000 字符的片段或列表项向 Jev 提一个是非题——它对目标有没有帮助，只按原顺序返回保留的部分。可选的第二个问题会标出试图操纵读者的文本，但这只是过滤器，不是安全边界。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dorkitude · `Go` · `noul` · 调用点 [`internal/jev/client.go`](https://github.com/dorkitude/skimmer/blob/HEAD/internal/jev/client.go)，2026-10-31 模型阅读</sub>

- **[Truffler](https://github.com/kieranklaassen/truffler)** — 面向 Rails 应用的意图搜索：每当记录被保存，Truffler 就向 Jev 提出为它声明的是非题、choice 和 score 问题，并把每个答案存成数值，使记录形成按名称分维的嵌入，搜索时按意图加权。用户需要时，Jev 还会把靠前结果重排为“很可能”“可能”“不太可能”三档。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · kieranklaassen · `Rb` · `noul` · `choice` · `score` · 调用点 [`lib/truffler/questions.rb`](https://github.com/kieranklaassen/truffler/blob/HEAD/lib/truffler/questions.rb)，2026-10-30 模型阅读</sub>

- **[typesafe-skill-router](https://github.com/DECRUX9812/typesafe-skill-router)** — 给 Hermes Agent 的技能路由：在模型调用之前，指出唯一值得加载的那个技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · decrux9812 · `Py` · 调用点 [`typesafe_router/client.py`](https://github.com/DECRUX9812/typesafe-skill-router/blob/HEAD/typesafe_router/client.py)，2026-09-22 阅读</sub>

- **[unified-brain](https://github.com/DevLoops-ai/unified-brain)** — 一个通过 MCP 为编程智能体收集证据的层：先从本地 SQLite 记忆中检索候选代码和文档，再由决策模型给每个技能打分、顺着名字追踪代码，并决定哪些线索交给写作模型，让任意语言模型一次作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · DevLoops-ai · `Py` · `noul` · `choice` · `score` · 调用点 [`codebase_qa_service.py`](https://github.com/DevLoops-ai/unified-brain/blob/HEAD/codebase_qa_service.py)，2026-11-27 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[agent-seek](https://github.com/Gitmaxd/agent-seek)** — Agent Seek——为智能体提供精准的网页召回：You.com 负责发现，TypeSafe Jev 负责排序。提供 MCP 与 REST。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · gitmaxd · `Py` · 调用点 [`packages/core/rank/jev.py`](https://github.com/Gitmaxd/agent-seek/blob/HEAD/packages/core/rank/jev.py)，2026-09-24 阅读</sub>

- **[ai-elo-ranker](https://github.com/opaielsheikh/ai-elo-ranker)** — 由 Jev 驱动的高速递归 AI Elo 锦标赛引擎，采用瑞士轮匹配。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · opaielsheikh · `Py` · 调用点 [`elo_ranker/judge.py`](https://github.com/opaielsheikh/ai-elo-ranker/blob/HEAD/elo_ranker/judge.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[arJev](https://github.com/harmoniqs/arJev)** — 每天读取你关注的 arXiv 分类中的新论文，对照你的 Obsidian 笔记库排名，只把值得一读的几篇连同理由发给你；Jev 作为建议性的中间层评判候选论文，没有密钥、服务中断或置信度低时退回词法排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · harmoniqs · `Py` · `choice` · `noul` · 调用点 [`src/arjev/jev.py`](https://github.com/harmoniqs/arJev/blob/HEAD/src/arjev/jev.py)，2026-12-27 模型阅读</sub>

- **[askgrep](https://github.com/fajarhide/askgrep)** — 为那些写不成正则的问题而生的 grep：逐个读取每个函数而不是抽样，由 TypeSafe Jev 驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fajarhide · `Rs` · 调用点 [`src/jev.rs`](https://github.com/fajarhide/askgrep/blob/HEAD/src/jev.rs)，2026-09-24 阅读</sub>

- **[BotStory](https://github.com/Incluwin/BotStory)** — 一个 MapleStory v83 服务器，其中自主行动的同伴、居民和市民可以向 Jev 请求可选的类型化判断：没有分类器匹配的聊天意图、对交易报价和组队任务提问的回复、Director 的下一步行动和练级地图、新角色名以及玩家举报。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Incluwin · `Java` · `choice` · `noul` · `score` · 调用点 [`src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java`](https://github.com/Incluwin/BotStory/blob/HEAD/src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java)，2026-12-31 模型阅读</sub>

- **[Building with Jev and System One Models](https://github.com/apurvamisra/system_one_model_course)** — Apurva Misra 的 O'Reilly Jev 课程配套 Jupyter 笔记本：八个笔记本通过 TypeSafe 的 Python SDK 发送 choice、score 和 noul 问题，构建客服分诊策略，就截图提问，对检索到的文档重排序，并把两个 Jev 版本与 OpenAI 的 Decisions 和 Responses API 对比。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · apurvamisra · `Py` · `choice` · `score` · `noul` · 调用点 [`notebooks/01_output_types.ipynb`](https://github.com/apurvamisra/system_one_model_course/blob/HEAD/notebooks/01_output_types.ipynb)，2026-12-24 模型阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[clay-jev-people-ranker](https://github.com/promptgtm-shared/clay-jev-people-ranker)** — 面向 Clay 的智能体技能与 Python 工作流：用 TypeSafe Jev 做线索评分、B2B 潜在客户筛选与人物搜索排序。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · promptgtm-shared · `Py` · 调用点 [`scripts/rank_clay_people.py`](https://github.com/promptgtm-shared/clay-jev-people-ranker/blob/HEAD/scripts/rank_clay_people.py)，2026-09-24 阅读</sub>

- **[Codex Decision](https://github.com/elhaus-tools/Codex-Decision)** — 面向 Codex 的 VS Code 扩展：对长工具输出的每一行用一个 noul 问决策模型，这一行是否包含任务需要的发现，然后缩短输出并链接到原文。它的 MCP 工具还会给上下文候选打分、给测试失败分类、核对完成声明。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · philippelhaus · `Rs` · `noul` · `score` · `choice` · 调用点 [`rust/decision/src/provider.rs`](https://github.com/elhaus-tools/Codex-Decision/blob/HEAD/rust/decision/src/provider.rs)，2026-11-21 模型阅读</sub>

- **[Codex Jev](https://github.com/Hyper-AI-Lab/codex-jev)** — 一个面向 Codex 的检索层（MCP 服务器）：先在本地找出候选的代码、测试、配置和日志片段，再可以就每个片段问 Jev 一个 noul（它是否是该查询的有用证据），并就每条给定要求各问一个，最后按相关性和覆盖面返回一组有上限、标明出处的证据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Hyper-AI-Lab · `JS` · `noul` · 调用点 [`src/investigator.mjs`](https://github.com/Hyper-AI-Lab/codex-jev/blob/HEAD/src/investigator.mjs)，2026-11-24 模型阅读</sub>

- **[Component Charades](https://github.com/southleft/component-charades)** — 一个面向设计系统的「禁词猜谜」游戏：你在不说禁用词的前提下描述一个 UI 组件，边输入边由 Jev 用一道选择题给全部 135 个组件排序，用是非题判断描述是否含糊、讲到了哪些方面，置信度超过 0.85 就抢答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · southleft · `TS` · `choice` · `noul` · `score` · 调用点 [`src/lib/jev/questions.ts`](https://github.com/southleft/component-charades/blob/HEAD/src/lib/jev/questions.ts)，2026-12-01 模型阅读 · ⚠ `无许可证`</sub>

- **[Cribrix](https://github.com/david96182/cribrix)** — 一个精确优先的 RAG 编排器，让流程可以拒答：Jev 为每个问题选择路由，为检索到的每个片段的相关性打分，判断它是否回答了问题或夹带注入指令，并在返回前逐条核查草拟答案中的论断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · david96182 · `Py` · `choice` · `score` · `noul` · 调用点 [`cribrix/clients/jev.py`](https://github.com/david96182/cribrix/blob/HEAD/cribrix/clients/jev.py)，2026-12-07 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[DGUI-HyperMem](https://github.com/ctaxnagomi/dgui-hypermem)** — 运行在 Cloudflare Workers 上的自托管长期记忆 MCP 服务器。Jev 给每条新记忆标注类型（choice）、判断它是否值得长期保留（noul）并给重要性打分；召回时用每个候选一个 noul 对向量和全文检索的候选重新排序，还会判断新记忆是否取代旧记忆。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ctaxnagomi · `TS` · `choice` · `noul` · `score` · 调用点 [`src/jev.ts`](https://github.com/ctaxnagomi/dgui-hypermem/blob/HEAD/src/jev.ts)，2026-11-21 模型阅读</sub>

- **[fndds-matcher-jev](https://github.com/braydenabo/fndds-matcher-jev)** — 把“花生酱饼干”这类自由文本食物描述对应到美国农业部 FNDDS 食物编码：先由检索步骤挑出 30 个可能的食物，再由 Jev 选出匹配的一项，或判断都不合适。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · braydenabo · `Py` · `choice` · `noul` · 调用点 [`jevmatcher/jev.py`](https://github.com/braydenabo/fndds-matcher-jev/blob/HEAD/jevmatcher/jev.py)，2026-12-13 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[fr](https://github.com/Arindam200/fr)** — 一个找出与问题相关文件的命令行工具：它把每个文件连同问题并行发给 Jev，Jev 给每个文件标上相关、可能相关或无关并附置信度，答案一到就显示在屏幕上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Arindam200 · `TS` · `choice` · 调用点 [`src/decide.ts`](https://github.com/Arindam200/fr/blob/HEAD/src/decide.ts)，2026-12-12 模型阅读</sub>

- **[genigrep](https://github.com/Cloudgeni-ai/genigrep)** — 面向编码智能体和人的代码搜索：ripgrep 根据问题和关键词找出候选文件，再由 Jev 用 noul 给文件排序并检查每段内容（是否相关、是否覆盖问题的这一部分），只输出能回答问题的段落。它有命令行、MCP 服务器、库和技能几种形式。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Cloudgeni-ai · `TS` · `noul` · 调用点 [`src/engine/client.ts`](https://github.com/Cloudgeni-ai/genigrep/blob/HEAD/src/engine/client.ts)，2026-11-18 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[grokbot-jev-skills](https://github.com/fal3/grokbot-jev-skills)** — 为 Grok Bot 及其他智能体准备的十个技能，通过 hermes-jev-skills 的 jev 命令行工具询问 Jev（安装脚本会固定其版本，并加上一层响应校验）：该读哪些搜索结果、如何整理邮箱或分诊客服消息、例行任务是否应唤醒用户，以及保留哪些对话轮次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · fal3 · `Py` · `sh` · 调用点 [`tools/jev_runtime.py`](https://github.com/fal3/grokbot-jev-skills/blob/HEAD/tools/jev_runtime.py)，2026-12-24 模型阅读</sub>

- **[Jetriever](https://github.com/imlrz/Jetriever)** — 一个按有用性而非相似度排序的代理记忆检索服务：对某个用户存储的每个片段，它经 OpenRouter 的决策 API 向 Jev 提一道是非题，问该片段对当前查询是否有用，并返回得分最高的五个。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · imlrz · `Py` · `noul` · 调用点 [`app/jev.py`](https://github.com/imlrz/Jetriever/blob/HEAD/app/jev.py)，2026-12-05 模型阅读</sub>

- **[Jev + Graphify](https://github.com/gupolicarpo/jev-graphify)** — 一个面向编程智能体的 MCP 服务器：Graphify 在本地把代码聚类，Jev 为当前请求挑出智能体需要的模块、文件、记忆或技能，让智能体只读这些内容，而不必通读整个项目。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · gupolicarpo · `JS` · `choice` · `noul` · 调用点 [`src/jev.mjs`](https://github.com/gupolicarpo/jev-graphify/blob/HEAD/src/jev.mjs)，2026-12-20 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jev as a RAG reranker](https://github.com/devanshupathak9/jev-reranker)** — 一个小型库和基准测试：询问 Jev 每段检索到的文本是否回答了查询，再按该概率对 RAG 文本块重排或过滤；在 BEIR SciFact 上从质量、校准、延迟和成本方面比较 Jev 与 Cohere Rerank 3.5、Laya 决策模型、Claude Haiku 5.5 和 Amazon Nova Lite。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · devanshupathak9 · `Py` · `noul` · 调用点 [`jev_rerank/reranker.py`](https://github.com/devanshupathak9/jev-reranker/blob/HEAD/jev_rerank/reranker.py)，2026-12-26 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Bookmarks](https://github.com/kitepon/jev-bookmarks)** — 一个维护小型项目级地址簿的命令行工具：Jev 用选择题从你的 Chrome 历史中挑出起始页，由浏览器智能体打开，再由 Jev 用是非题判断到达的页面是否值得保留。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kitepon · `Py` · `choice` · `noul` · 调用点 [`src/jev_bookmarks/typesafe.py`](https://github.com/kitepon/jev-bookmarks/blob/HEAD/src/jev_bookmarks/typesafe.py)，2026-12-20 模型阅读</sub>

- **[Jev Codex Token Saver](https://github.com/jcressler/jev-codex-token-saver)** — Codex 插件：它的 MCP 服务器在本地搜索工作区或给大日志分组，然后对每段候选摘录问 Jev 一个 noul，判断其中是否有回答查询、满足每项需求的证据，只把选中的原文摘录返回给 Codex。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jcressler · `JS` · `noul` · 调用点 [`src/investigator.mjs`](https://github.com/jcressler/jev-codex-token-saver/blob/HEAD/src/investigator.mjs)，2026-11-10 模型阅读</sub>

- **[Jev Filter](https://github.com/apixly-ai/jev-filter)** — 一个面向代理工具结果的语义过滤器：它问 Jev 哪些搜索结果、代码符号和日志行与任务相关，只让精简的类型化证据进入代理上下文；对简短的浏览器或桌面目标，还问下一步该用哪个已观察到的控件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · apixly-ai · `Py` · `choice` · `noul` · 调用点 [`src/jev_context/provider.py`](https://github.com/apixly-ai/jev-filter/blob/HEAD/src/jev_context/provider.py)，2026-12-07 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jev Inference Router](https://github.com/sunilmehta-si/jev-inference-router)** — 一个面向本地 GPU 推理的决策层：Jev 在一次调用中为每个聊天请求选择处理方式（本地 Qwen、项目文档检索或追问澄清），判断是否需要上下文以及每份文档的相关程度；由普通 Python 执行策略，并配有熔断、关键词回退、预算和缓存。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sunilmehta-si · `Py` · `choice` · `score` · `noul` · 调用点 [`jev_router/decision.py`](https://github.com/sunilmehta-si/jev-inference-router/blob/HEAD/jev_router/decision.py)，2026-12-26 模型阅读</sub>

- **[JEV Research MCP](https://github.com/merth1470/jev-research-mcp)** — 自托管的 MCP 服务器，用于编码智能体的网络调研：先搜索，再对每条搜索结果向 Jev 提一个 noul 决定是否抓取，把页面解析成块后再逐块询问是否是有用的证据，最后在 token 预算内返回带来源的精简证据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · merth1470 · `Py` · `noul` · 调用点 [`src/jev_research_mcp/jev/http_provider.py`](https://github.com/merth1470/jev-research-mcp/blob/HEAD/src/jev_research_mcp/jev/http_provider.py)，2026-11-18 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[jev-assist](https://github.com/glud123/jev-assist)** — 别让昂贵的主模型干「grep 加猜」的粗活 —— 让 Jev 先把整个仓库排一遍序。 <sub>(机翻)</sub>
  <sub>`开源项目` · glud123 · `JS` · 调用点 [`scripts/jev.mjs`](https://github.com/glud123/jev-assist/blob/HEAD/scripts/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-bfs](https://github.com/komikat/jev-bfs)** — 用 Jev 直接排序来跑维基百科链接竞速，带实时终端显示。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · komikat · `Py` · 调用点 [`jev_bfs/core.py`](https://github.com/komikat/jev-bfs/blob/HEAD/jev_bfs/core.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-calorie-checker](https://github.com/ParsaBordbar/jev_calorie_checker)** — 一个波斯菜热量查询工具：你用波斯语或英语输入吃了什么，由 Jev 判断每一项是不是食物、对应波斯食物数据库中的哪一条、措辞意味着几份，工具再算出总热量。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ParsaBordbar · `TS` · `noul` · `choice` · `score` · 调用点 [`src/jev.ts`](https://github.com/ParsaBordbar/jev_calorie_checker/blob/HEAD/src/jev.ts)，2026-12-13 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-cognitive-mcp](https://github.com/zhand333/jev-cognitive-mcp)** — 为编程智能体提供建议性检查的 MCP 服务器：先用正则规则筛查命令和密钥，再由 Jev 以 noul 判断命令是否具破坏性、是否外泄数据或泄露密钥，为任务选择模型档位，审查声称已完成的工作并重排候选；由离线代码权衡是否上报。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · zhand333 · `Py` · `noul` · `choice` · `score` · 调用点 [`jev_kit/core.py`](https://github.com/zhand333/jev-cognitive-mcp/blob/HEAD/jev_kit/core.py)，2026-12-10 模型阅读 · ⚠ `营销内容`</sub>

- **[jev-dev-harness](https://github.com/jev-merge-queue-lab/jev-dev-harness)** — 一个把 Jev 接入编程代理工作流的开发者工具集：其工具守卫询问一条 shell 命令属于哪一类、是否需要人工确认以及破坏性有多大，其他模块还负责为上下文排序和审查补丁。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · celolopes · `TS` · `choice` · `noul` · `score` · 调用点 [`src/tool-guard/evaluator.ts`](https://github.com/jev-merge-queue-lab/jev-dev-harness/blob/HEAD/src/tool-guard/evaluator.ts)，2026-12-06 模型阅读</sub>

- **[jev-map](https://github.com/krishhgg/jev-map)** — 一个面向 Python 仓库的测试地图，把每个函数关联到调用它的测试：先用静态分析建图；开启后，会针对每个候选测试向 Jev 提一个是非题，判断它是否覆盖该函数，以补上读代码时漏掉的关联。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · krishhgg · `Py` · `noul` · 调用点 [`src/jev_map/enrich.py`](https://github.com/krishhgg/jev-map/blob/HEAD/src/jev_map/enrich.py)，2026-12-07 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-navigator](https://github.com/ajbmachon/jev-navigator)** — 一个用于查找代码的 Python 库：对收窄后的文件集合建立的索引无需模型即可使用，Jev 提供带原始概率的是非、列表选择和打分等小判断，"找出这句话描述的代码"等搜索则把两者结合起来。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ajbmachon · `Py` · `choice` · `score` · `noul` · 调用点 [`src/jev_navigator/adapters/routes.py`](https://github.com/ajbmachon/jev-navigator/blob/HEAD/src/jev_navigator/adapters/routes.py)，2026-12-22 模型阅读</sub>

- **[jev-nlgrep](https://github.com/yehui-tang/jev-nlgrep)** — 用自然语言 grep 按含义搜索代码与文本。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · yehuitang0316 · `TS` · 调用点 [`src/jev.ts`](https://github.com/yehui-tang/jev-nlgrep/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[jev-orderby-bench](https://github.com/yodablocks/jev-orderby-bench)** — 按 Jev 概率做 ORDER BY 能否给出站得住脚的排序？独立的排序、校准与不变量实测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · yodablocks · `Py` · 调用点 [`harness/client.py`](https://github.com/yodablocks/jev-orderby-bench/blob/HEAD/harness/client.py)，2026-09-22 阅读</sub>

- **[jev-reranker](https://github.com/shinpr/jev-reranker)** — 用 Jev 对 JSON 搜索结果做重排、过滤与压缩。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · shinpr · `Rs` · 调用点 [`src/http.rs`](https://github.com/shinpr/jev-reranker/blob/HEAD/src/http.rs)，2026-09-22 阅读</sub>

- **[jev-riffs](https://github.com/hazlema/jev-riffs)** — 音乐模式提取工具：代码把 MIDI 旋律转成半音音程并挖出重复片段，然后用一次批量请求让 Jev 给每个候选作为动机的重要性打分（每个候选一个 score）。网页界面绘制钢琴卷帘并播放每个动机。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hazlema · `TS` · `score` · 调用点 [`src/rip.ts`](https://github.com/hazlema/jev-riffs/blob/HEAD/src/rip.ts)，2026-11-16 模型阅读</sub>

- **[jev-skill-gate](https://github.com/ShivamPansuriya/jev-skill-gate)** — 用 Jev 把 Claude Code 的技能清单削减约 75%：给每个已安装技能打相关性分，其余隐藏。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · shivampansuriya · `JS` · 调用点 [`src/providers/typesafe.mjs`](https://github.com/ShivamPansuriya/jev-skill-gate/blob/HEAD/src/providers/typesafe.mjs)，2026-09-24 阅读</sub>

- **[jev-starter](https://github.com/hamakyo/jev-starter)** — 基于 Jev 的类型化、策略驱动决策工作流：置信路由、回退与评测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hamakyo · `TS` · 调用点 [`src/providers/jev-provider.ts`](https://github.com/hamakyo/jev-starter/blob/HEAD/src/providers/jev-provider.ts)，2026-09-22 阅读</sub>

- **[jev-test](https://github.com/mity-prodgen/jev-test)** — 三篇 Jev 测评文章背后的测试工具：检验 Jev 的置信度是否有意义；让 Jev 判断某个论断是否有来源段落支持，并与大模型评判对比；以及把 Jev 用在 RAG 里做重排序，包括某个片段自身的文字能否改变它的排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · mity-prodgen · `Py` · `choice` · `score` · `noul` · 调用点 [`jev_harness/client.py`](https://github.com/mity-prodgen/jev-test/blob/HEAD/jev_harness/client.py)，2026-11-11 模型阅读</sub>

- **[jev-tool-search](https://github.com/kachar/jev-tool-search)** — 为 LLM 智能体挑选正确工具的基准：Jev 收到一个 choice，选项是候选工具，在 LiveMCPBench 的 525 个真实 MCP 工具上与 BM25、Voyage 嵌入和重排模型对比；另有一个实验性搜索引擎，先用嵌入筛出候选再由 Jev 决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · kachar · `TS` · `choice` · 调用点 [`src/jev.ts`](https://github.com/kachar/jev-tool-search/blob/HEAD/src/jev.ts)，2026-11-20 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-toolkit](https://github.com/jbt95/jev-toolkit)** — 一个小型 stdio MCP 服务器，提供三个 Jev 工具：typesafe_ask 做结构化判断，typesafe_rank 按相关性为给定候选排序，typesafe_verify 依据给定证据核对论断，均以是非题、选择题或评分题发送，并记录在本地日志中。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jbt95 · `TS` · `noul` · `choice` · `score` · 调用点 [`src/core/sdk-client.ts`](https://github.com/jbt95/jev-toolkit/blob/HEAD/src/core/sdk-client.ts)，2026-12-06 模型阅读</sub>

- **[jev.nvim](https://github.com/valentynkit/jev.nvim)** — Neovim 插件：向当前缓冲区提问，得到 quickfix 列表。Treesitter 切分函数，Jev 给每个函数打分，概率以虚拟文本显示。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · valentynkit · `Lua` · 调用点 [`lua/jev/client.lua`](https://github.com/valentynkit/jev.nvim/blob/HEAD/lua/jev/client.lua)，2026-09-24 阅读</sub>

- **[Jevflix](https://github.com/ArielBubis/Jevflix)** — 电影推荐器：FAISS 与 BM25 检索把 4,800 部电影缩成短名单，Jev 读出请求里的约束（片长、不要血腥画面）供代码过滤，再由一次覆盖最多 250 个候选的 Jev choice 选出一部影片。没有把握时，由 LLM 权衡前五名或追问一个问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · arielbubis · `Py` · 调用点 [`movie_rec/jev_client.py`](https://github.com/ArielBubis/Jevflix/blob/HEAD/movie_rec/jev_client.py)，2026-09-24 阅读</sub>

- **[jevgrep](https://github.com/allebee/jevgrep)** — 按含义 grep：管道传入任意文本，用大白话问一个是非问题，只留下匹配的行。 <sub>(机翻)</sub>
  <sub>`开源项目` · allebee · `Py` · 调用点 [`src/jevgrep/judge.py`](https://github.com/allebee/jevgrep/blob/HEAD/src/jevgrep/judge.py)，2026-09-22 阅读</sub>

- **[jevkit](https://github.com/walidboulanouar/jev-agent-kit)** — 一组命令行和 MCP 工具，为代理提供来自 Jev 的快速类型化决策：guard 对某个操作给出第二意见（允许、询问或拒绝），rank 按标准为条目排序，triage、grep 和 compact 挑选行或条目，均以是非题、选择题或评分题实现。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · walidboulanouar · `JS` · `noul` · `choice` · `score` · 调用点 [`src/client.js`](https://github.com/walidboulanouar/jev-agent-kit/blob/HEAD/src/client.js)，2026-12-06 模型阅读</sub>

- **[jevkit](https://github.com/bragamat/jevkit)** — 把 Jev 放进编码智能体工具箱的命令行工具：find 按问题给文件各行排序，check 检验源码是否支持某个说法，triage 对大量条目提相同问题，decide、yesno 和 score 则根据风险返回裁决（执行、确认或换个问法）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bragamat · `Go` · `choice` · `noul` · `score` · 调用点 [`internal/typesafe/client.go`](https://github.com/bragamat/jevkit/blob/HEAD/internal/typesafe/client.go)，2026-11-18 模型阅读 · ⚠ `实测后未采用`</sub>

- **[jevmate](https://github.com/GastonGelhorn/jevmate)** — 一个命令行工具、MCP 服务器兼 Claude Code 和 Codex 插件，让 Jev 先替编码代理做重复性的判断：它为文件、测试和 diff 片段排序，其钩子会问某条命令是否具有破坏性、抓取到的内容里是否藏有针对 AI 的指令，只把不确定的区间留给代理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · GastonGelhorn · `Py` · `noul` · `score` · 调用点 [`jev/hooks.py`](https://github.com/GastonGelhorn/jevmate/blob/HEAD/jev/hooks.py)，2026-12-02 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevmem](https://github.com/illescasDaniel/jev-mem)** — AI 智能体的长期记忆（基于一个 SQLite 文件的 MCP 服务器、命令行、库和钩子），从不调用 LLM：由 Jev 判断一条笔记是否安全、属于哪类、是否与旧笔记矛盾、哪些笔记与问题相关，以及是否已经够用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · illescasDaniel · `Py` · `noul` · `choice` · `score` · 调用点 [`src/jevmem/decider.py`](https://github.com/illescasDaniel/jev-mem/blob/HEAD/src/jevmem/decider.py)，2026-11-15 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[JevRAG](https://github.com/ajanm007/jevrag)** — Python 库：把 RAG 里的五个判断变成由 Jev 回答的 noul：已有证据是否足够、可以停止检索，块该在哪里切分，哪些段落值得放进上下文，答案是否有依据，缓存的答案能否安全复用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ajanm007 · `Py` · `noul` · 调用点 [`jevrag/decision.py`](https://github.com/ajanm007/jevrag/blob/HEAD/jevrag/decision.py)，2026-11-10 模型阅读</sub>

- **[JevSQL](https://github.com/EugeneBoondock/jevsql)** — 为 SQLite 和已授权的数据行集合加入 Jev 判断：SQL 函数会问 Jev 两条记录是否为同一实体、应选取哪段原文、某段文字对问题的回答程度如何、证据是否仍支持某个论断，不确定的结果进入复核队列。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · EugeneBoondock · `JS` · `noul` · `choice` · `score` · 调用点 [`src/client.mjs`](https://github.com/EugeneBoondock/jevsql/blob/HEAD/src/client.mjs)，2026-12-06 模型阅读</sub>

- **[JevTrace](https://github.com/123wwwa/JevTrace)** — 在 token 预算内返回某个编码任务所需的 JS/TS 代码：由 TypeScript 编译器追踪调用、类型、调用方和测试，Jev 为每个候选判断相关性（noul）并选出下一个要查看的（choice）。它以 MCP 服务器形式供 Claude Code、Codex 和 Cursor 使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 123wwwa · `TS` · `noul` · `choice` · 调用点 [`src/decision-backends.ts`](https://github.com/123wwwa/JevTrace/blob/HEAD/src/decision-backends.ts)，2026-11-18 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jfind](https://github.com/religa/jfind)** — 用自然语言描述来找文件：带语义 --like 条件的 find(1)，由 TypeSafe.ai 的 jev 回答。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · religa · `Py` · 调用点 [`src/jfind/matcher.py`](https://github.com/religa/jfind/blob/HEAD/src/jfind/matcher.py)，2026-09-24 阅读</sub>

- **[LinkScout](https://github.com/ianTPE/linkscout)** — 一个浏览器扩展加 Cloudflare Worker，在点击前为搜索结果页上的链接打分：Jev 评估每个页面的相关性和深度、标记 SEO 垃圾内容、选出类别并找出关键段落，以徽章形式显示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ianTPE · `TS` · `choice` · `score` · `noul` · 调用点 [`worker/src/judge.ts`](https://github.com/ianTPE/linkscout/blob/HEAD/worker/src/judge.ts)，2027-01-02 模型阅读</sub>

- **[llama-index-jev](https://github.com/WiktorB2004/llama-index-jev)** — 由 Jev 驱动的 LlamaIndex 重排器与路由器 —— 类型化的分数与选择，比 LLM-as-judge 便宜。 <sub>(机翻)</sub>
  <sub>`开源项目` · wiktorb2004 · `Py` · 调用点 [`packages/llama-index-postprocessor-jev/llama_index/postprocessor/jev/openrouter.py`](https://github.com/WiktorB2004/llama-index-jev/blob/HEAD/packages/llama-index-postprocessor-jev/llama_index/postprocessor/jev/openrouter.py)，2026-09-22 阅读</sub>

- **[llm-rankers](https://github.com/ielab/llm-rankers)** — ielab 的排序库（逐点、成对、列表式和集合式的大模型重排序器），其 jev 目录在 TREC DL 2019 和 2020（BM25 前 100，nDCG@10）上逐一测试 Jev 的各种方式：列表式 score 问题达到 0.737 和 0.709，与 RankZephyr-7B 持平。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ielab · `Py` · `score` · `choice` · `noul` · 调用点 [`jev/jev_rankers.py`](https://github.com/ielab/llm-rankers/blob/HEAD/jev/jev_rankers.py)，2026-12-31 模型阅读</sub>

- **[mappity](https://github.com/kortexa-ai/mappity)** — 一张可以随意提问的地图：把你的请求和附近每个地点作为是非题发给 Jev，答案为“是”的地方在地图上亮起，无需类别、筛选、搜索索引或对话模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kortexa-ai · `JS` · `noul` · `choice` · 调用点 [`server/jev.js`](https://github.com/kortexa-ai/mappity/blob/HEAD/server/jev.js)，2026-12-16 模型阅读</sub>

- **[Mechanical Jev](https://github.com/Lasimeri/Mechanical-Jev)** — 面向 System One 问题的 Rust 客户端、命令行和终端界面。除单次查询外，gate 按每个回答决定执行、送审或上报，label 和 rank 对大量输入批量提问，还有一个 Claude Code 钩子会在它判断为危险的 shell 命令执行前先问你。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Lasimeri · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/client.rs`](https://github.com/Lasimeri/Mechanical-Jev/blob/HEAD/src/client.rs)，2026-11-17 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Mnemon](https://github.com/grivn/mnemon-memory-agent)** — 长期记忆智能体：保存原始、带日期的记录，等问题到来时再判断。对检索返回的每条记录，它在一次请求里问 Jev 下一条回复是否应该用它、以及后来的消息是否让它不再有效（每条两个 noul）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · grivn · `TS` · `noul` · 调用点 [`plugins/dsh-mnemon-strategy-jev-optmem/src/judge.ts`](https://github.com/grivn/mnemon-memory-agent/blob/HEAD/plugins/dsh-mnemon-strategy-jev-optmem/src/judge.ts)，2026-11-16 模型阅读 · ⚠ `需第三方密钥` `厂商自报数据`</sub>

- **[Morning AI Brief (You.com and Jev for n8n)](https://github.com/youdotcom-oss/n8n-ai-brief-workflow)** — 一个 n8n 工作流，每个工作日向 Slack 发送 AI 新闻简报：You.com 搜索最新报道并撰写带引用的简报，Jev 对每篇文章做判断（是否报道了新进展、是否切题、团队应有多关注），决定发布哪些内容。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · youdotcom-oss · `Py` · `noul` · `score` · 调用点 [`workflow.json`](https://github.com/youdotcom-oss/n8n-ai-brief-workflow/blob/HEAD/workflow.json)，2026-12-16 模型阅读</sub>

- **[pijev](https://github.com/tonyzdev/pijev)** — PiJev：Jev 参与循环的终端编码智能体——在第一次调用前由 Jev 给仓库文件排序，并挑选技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tonyzdev · `TS` · 调用点 [`src/jev.ts`](https://github.com/tonyzdev/pijev/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[pm-jev](https://github.com/unbraind/pm-jev)** — 一个 pm-cli 扩展：针对项目管理条目提出类型化的选择、打分和是非题，只写入概率超过设定阈值的字段，并为每项附上回执注释；候选排序、优先级映射和历史仍由代码处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · unbraind · `TS` · `choice` · `noul` · `score` · 调用点 [`index.ts`](https://github.com/unbraind/pm-jev/blob/HEAD/index.ts)，2026-12-23 模型阅读</sub>

- **[ReadyCode Reader](https://github.com/ReadycodeAI/readycode-reader)** — 一个 MCP 服务器，针对超大 PDF、Word 文件和电子表格回答问题，并给出带出处的段落。它就每个候选段落向 Jev 提是非题：是否切题、是否试图指挥 AI、段落之间是否矛盾、是否足以作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ReadycodeAI · `JS` · `noul` · 调用点 [`src/core.cjs`](https://github.com/ReadycodeAI/readycode-reader/blob/HEAD/src/core.cjs)，2026-12-15 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[ripwire-broker](https://github.com/aquental/ripwire-broker)** — 一个本地 MCP 服务器，把 Ripwire 的 33 个动词整合为三个面向任务时机的工具，带 token 预算、去重和来源追溯；可选的在线模式让 Jev 为 Ripwire 排出的文件及其相邻文件打分，并把这些概率与 Ripwire 的事实合并。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · aquental · `Rs` · `noul` · 调用点 [`src/online/mod.rs`](https://github.com/aquental/ripwire-broker/blob/HEAD/src/online/mod.rs)，2026-12-22 模型阅读</sub>

- **[Second Judge](https://github.com/xenstar/second-judge)** — 面向编程智能体的 MCP 服务器：12 个类型化工具向 Jev 提出 Choice、Score 和 Noul 问题，用于对照证据核查声明、在不可信内容进入上下文前进行筛查、审查 diff，并对完成声明设门；格式错误或低置信度的回答按失败关闭处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · xenstar · `TS` · `choice` · `score` · `noul` · 调用点 [`src/server.ts`](https://github.com/xenstar/second-judge/blob/HEAD/src/server.ts)，2026-12-16 模型阅读 · ⚠ `作者自荐`</sub>

- **[Semble + Jev (sj)](https://github.com/fatelei/semble-jev)** — 面向 Codex 和 Claude 的代码搜索 CLI 与智能体技能：Semble 在本地检索出最靠前的代码片段，再用一次 Jev 请求为每个片段问一个相关性 noul，只保留高于 0.5 的，让智能体少读代码；--local 会跳过 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · fatelei · `Py` · `noul` · 调用点 [`src/semble_jev/backend.py`](https://github.com/fatelei/semble-jev/blob/HEAD/src/semble_jev/backend.py)，2026-11-10 模型阅读</sub>

- **[sift](https://github.com/tylergibbs1/sift)** — 用 TypeSafe Jev 重排 Google 搜索结果的 Chrome 扩展，并收起销售页面和 SEO 填充内容。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · tylergibbs1 · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/tylergibbs1/sift/blob/HEAD/src/jev/client.ts)，2026-09-24 阅读</sub>

- **[TetraJev](https://github.com/feiliuem/tetrajev)** — TetraJev 的基准测试：这个决策层以四种方式读取两个冻结的开放权重 Qwen3.5 模型，不做微调或蒸馏；它在决策、分类和重排序测试集上与 Jev 1.13 对比，其脚本通过 /v1/systemone 把相同的题目发给 Jev 进行比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · feiliuem · `Py` · `choice` · 调用点 [`scripts/run_jev_api.py`](https://github.com/feiliuem/tetrajev/blob/HEAD/scripts/run_jev_api.py)，2026-12-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[tokencrunch](https://github.com/eyaltoledano/tokencrunch)** — 在上下文压缩前就为编程智能体精简上下文：把冗长日志转存到磁盘，防止重复读取和循环，并用本地重排模型缩小读取与搜索范围；在混合或纯 Jev 模式下，还会就哪些行相关向 Jev 提是非题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · eyaltoledano · `Rs` · `noul` · 调用点 [`src/jev.rs`](https://github.com/eyaltoledano/tokencrunch/blob/HEAD/src/jev.rs)，2026-12-18 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[typesafe-as-a-judge](https://github.com/E-FL/typesafe-as-a-judge)** — 给 Codex 与 Claude Code 的非官方社区 MCP 插件，用 Jev 做有界路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · e-fl · `JS` · 调用点 [`server/judge.mjs`](https://github.com/E-FL/typesafe-as-a-judge/blob/HEAD/server/judge.mjs)，2026-09-22 阅读</sub>

- **[typesafe-mod](https://github.com/BeLazy167/typesafe-mod)** — Claude Code 模组：把决策路由给 Jev，逐会话给已安装技能排序。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · belazy167 · `TS` · 调用点 [`hooks/suggest.ts`](https://github.com/BeLazy167/typesafe-mod/blob/HEAD/hooks/suggest.ts)，2026-09-22 阅读</sub>

- **[Umby's Jev Stack](https://github.com/Umbylicus/umby-jev-stack)** — 一组共十四项、通过 HTTP 调用 Jev 的代理技能：仓库和 diff 审查针对每类缺陷提独立的是非题，其他技能筛查密钥泄露、破坏性变更、危险命令和提示注入，分诊 issue，在浏览器中测试网站，以及挑选站内链接目标。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Umbylicus · `JS` · `noul` · `choice` · `score` · 调用点 [`skills/umby-jev-link/lib.mjs`](https://github.com/Umbylicus/umby-jev-stack/blob/HEAD/skills/umby-jev-link/lib.mjs)，2026-12-08 模型阅读</sub>

- **[Using TypeSafe and Pinecone](https://github.com/pinecone-io/using-typesafe-and-pinecone)** — Pinecone 发布的 Jev 与 Pinecone 搭配示例。第一个示例用 Pinecone 全文检索取回 200 篇鸟类文章，再为每篇文章问 Jev 一道是非题，判断它是否符合用自然语言写的条件，保留概率最高的十篇，并与 Claude 基线并排对比。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · pinecone-io · `TS` · `noul` · 调用点 [`examples/nli-reranking/src/lib/rerank-typesafe.ts`](https://github.com/pinecone-io/using-typesafe-and-pinecone/blob/HEAD/examples/nli-reranking/src/lib/rerank-typesafe.ts)，2026-11-30 模型阅读 · ⚠ `无许可证` `需第三方密钥`</sub>

- **[Walking the table of contents with Jev](https://github.com/bakubay/jev-dfs-document-search)** — 一项实验：Jev 对 PDF 目录的子节点排序，Python 按深度优先遍历并检查页面窗口，直到 Jev 判断问题所需内容已无缺失；并与穷举式 Jev 扫描和遍历同一棵树的 OpenAI 智能体进行比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · bakubay · `Py` · `choice` · 调用点 [`retrieval/jev.py`](https://github.com/bakubay/jev-dfs-document-search/blob/HEAD/retrieval/jev.py)，2026-12-30 模型阅读</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
