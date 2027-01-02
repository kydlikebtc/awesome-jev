# 总览

<sub>[awesome-jev](../../README.zh-CN.md) · [English](overview.md)</sub>

_介绍模型或整个领域，而非单一模式。_

这个决策的全部已收录例子 —— 共 632 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#总览)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=overview&lang=zh)还能按语言、原语和形态进一步筛选。

`overview` 在本目录里是什么意思、为什么只归在它下面的带代码项目算作尚未按模式索引，见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#overview)（由模型从[英文版](../patterns.md#overview)译写，以英文版为准）。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 6 · 调用点 462 · 接口形态 129 · 仅示例 0 · 独立报告 39 · 负面结果 0 · 未引用文件 41。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [Official agent skill for Claude Code](https://docs.typesafe.ai/agent-skill) <sub>`官方文档` · `sh`</sub>
- [typesafe-ai/skills](https://github.com/typesafe-ai/skills) <sub>`插件` · `sh`</sub>
- [@typesafe-ai/sdk (TypeScript / JavaScript)](https://github.com/typesafe-ai/typesafe-sdk-js) <sub>`SDK` · `TS` · `JS` · `choice` · `score` · `noul`</sub>
- [system-one-adapter-python](https://github.com/typesafe-ai/system-one-adapter-python) <sub>`SDK` · `Py`</sub>
- [typesafe-sdk (Python)](https://github.com/typesafe-ai/typesafe-sdk-python) <sub>`SDK` · `Py` · `choice` · `score` · `noul`</sub>
- [API reference](https://docs.typesafe.ai/api) <sub>`官方文档` · `sh` · `Py` · `TS`</sub>
- [Models, pricing and limits](https://docs.typesafe.ai/models) <sub>`官方文档` · `sh` · `Py` · `TS`</sub>
- [Primitives: Choice, Score, Noul](https://docs.typesafe.ai/primitives) <sub>`官方文档` · `Py` · `TS` · `choice` · `score` · `noul`</sub>
- [Introducing System One models and Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) <sub>`文章` · ⚠ `厂商自报数据`</sub>
- [Jev 1.13 known limitations](https://docs.typesafe.ai/model-jaggedness/jev-1.13) <sub>`官方文档`</sub>
- [Use case map](https://docs.typesafe.ai/concepts/use-case-map) <sub>`官方文档`</sub>

## 本仓库的示例

本仓库没有这个模式的示例；已有的示例见 [`examples/`](../../examples/)。 <sub>(机翻)</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](../benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

- **[Official agent skill for Claude Code](https://docs.typesafe.ai/agent-skill)** ⭐ — 把 TypeSafe 官方技能装进 Claude Code，让智能体自己写出正确的 Jev 调用，不必每次手动贴 API 结构。
  <sub>`官方文档` · ★1k+ · `sh`</sub>

- **[typesafe-ai/skills](https://github.com/typesafe-ai/skills)** ⭐ — Claude Code 插件背后的官方技能仓库，里面的 SKILL.md 教会智能体如何使用 System One API。
  <sub>`插件` · ★1k+ · `sh`</sub>

- **[@typesafe-ai/sdk (TypeScript / JavaScript)](https://github.com/typesafe-ai/typesafe-sdk-js)** ⭐ — 官方 TypeScript 客户端。同时提供 ESM、CJS 和类型声明，辅助函数是小写的 choice()/score()/noul()。
  <sub>`SDK` · ★100+ · `TS` · `JS` · `choice` · `score` · `noul` · 调用点 [`src/types.ts`](https://github.com/typesafe-ai/typesafe-sdk-js/blob/HEAD/src/types.ts)，2026-09-22 阅读</sub>

- **[system-one-adapter-python](https://github.com/typesafe-ai/system-one-adapter-python)** ⭐ — 一个可直接替换 TypeSafeClient 的适配器，底层走普通 LLM API —— 没有 Jev 权限也能跑 Jev 形状的代码。
  <sub>`SDK` · ★100+ · `Py` · 引用文件 [`src/system_one_adapter/_client.py`](https://github.com/typesafe-ai/system-one-adapter-python/blob/HEAD/src/system_one_adapter/_client.py)</sub>

- **[typesafe-sdk (Python)](https://github.com/typesafe-ai/typesafe-sdk-python)** ⭐ — 官方 Python 客户端。含同步与异步客户端、支持 retry-after 的重试策略，以及 Choice/Score/Noul 辅助类。
  <sub>`SDK` · ★100+ · `Py` · `choice` · `score` · `noul` · 调用点 [`src/typesafe_sdk/_core/client/aio/client.py`](https://github.com/typesafe-ai/typesafe-sdk-python/blob/HEAD/src/typesafe_sdk/_core/client/aio/client.py)，2026-09-22 阅读</sub>

- **[API reference](https://docs.typesafe.ai/api)** ⭐ — POST /v1/systemone 的核心 Choice、Score、Noul 问题请求与应答结构，以及请求校验和 HTTP 错误处理。 <sub>(机翻)</sub>
  <sub>`官方文档` · `sh` · `Py` · `TS`</sub>

- **[Models, pricing and limits](https://docs.typesafe.ai/models)** ⭐ — 原生 Jev 1.16/1.14/1.13 的 ID、别名、价格与限制：输入 $0.042/Mtok，输出免费，默认每次请求 64k token、每个问题 32k。默认输入为文本；图像和 262k 长上下文需显式开启实验功能。 <sub>(机翻)</sub>
  <sub>`官方文档` · `sh` · `Py` · `TS`</sub>

- **[Primitives: Choice, Score, Noul](https://docs.typesafe.ai/primitives)** ⭐ — 核心 Choice、Score、Noul 问题类型的选择、组合与 criteria 写法；Choice 最多 255 个选项，Score 支持 2–10 级。 <sub>(机翻)</sub>
  <sub>`官方文档` · `Py` · `TS` · `choice` · `score` · `noul`</sub>

- **[Introducing System One models and Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev)** ⭐ — 发布博文：什么是 System One 模型、为什么要把决策从生成里拆出来，以及厂商自报的延迟与成本数字。
  <sub>`文章` · Diogo Almeida · ⚠ `厂商自报数据`</sub>

- **[Jev 1.13 known limitations](https://docs.typesafe.ai/model-jaggedness/jev-1.13)** ⭐ — 厂商列出的 Jev 1.13 局限：字面化理解、算术与计数、日期比较、间接指代、夹杂无关细节的长 state，以及对抗性内容。 <sub>(机翻)</sub>
  <sub>`官方文档`</sub>

- **[Use case map](https://docs.typesafe.ai/concepts/use-case-map)** ⭐ — 厂商自己的分类体系：五大类、十九个行业方向、十种决策形态（从分类一直到结构化数据抽取）。
  <sub>`官方文档`</sub>

- **[langchain](https://github.com/langchain-ai/langchain)** — 构建智能体和 LLM 应用的框架。它的 TypeSafe 包把 Jev 封装成 LangChain 的 runnable：一次请求可就文本、JSON 或聊天消息提出 noul、choice 和 score 问题，并返回每个答案的概率和置信度，由代码据此执行、路由或转交人工。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100k+ · langchain-ai · `Py` · 调用点 [`libs/partners/typesafe/langchain_typesafe/classifier.py`](https://github.com/langchain-ai/langchain/blob/HEAD/libs/partners/typesafe/langchain_typesafe/classifier.py)，2026-09-22 阅读</sub>

- **[OpenCode Zen: Jev resale](https://github.com/anomalyco/opencode)** — 一个编程智能体，其托管网关转售 Jev，还提供一个免费档位的模型 id。
  <sub>`平台集成` · ★100k+ · `TS` · 调用点 [`packages/ai/src/providers/opencode.ts`](https://github.com/anomalyco/opencode/blob/HEAD/packages/ai/src/providers/opencode.ts)，2026-11-12 模型阅读</sub>

- **[@effect/ai-typesafe](https://github.com/Effect-TS/effect)** — 在 Jev 之上实现 Effect 的 DecisionModel 接口，并罕见地坦白说明取整行为尚未核实。
  <sub>`平台集成` · ★10k+ · `TS` · `choice` · `score` · `noul` · 调用点 [`packages/ai/typesafe/src/TypeSafeDecisionModel.ts`](https://github.com/Effect-TS/effect/blob/HEAD/packages/ai/typesafe/src/TypeSafeDecisionModel.ts)，2026-09-22 阅读</sub>

- **[Agent Development Kit (ADK) for Python](https://github.com/google/adk-python)** — Google 开源的 Python 版智能体开发套件（ADK）：其 TypesafeClassifier 经 POST /v1/systemone 把 choice、binary 和 score 问题发给 Jev（默认 jev-latest），binary 问题以 noul 形式发送；实验性的 ClassifierNode 根据答案为工作流选择分支。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10k+ · google · `Py` · `choice` · `noul` · `score` · 调用点 [`src/google/adk/integrations/typesafe/_typesafe_classifier.py`](https://github.com/google/adk-python/blob/HEAD/src/google/adk/integrations/typesafe/_typesafe_classifier.py)，2026-12-17 模型阅读</sub>

- **[ai](https://github.com/vercel/ai)** — TypeScript 的 AI 工具包，来自 Next.js 的作者们。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10k+ · vercel · `TS` · 调用点 [`examples/ai-functions/src/decide/typesafe-ai/basic.ts`](https://github.com/vercel/ai/blob/HEAD/examples/ai-functions/src/decide/typesafe-ai/basic.ts)，2026-09-22 阅读</sub>

- **[Bifrost TypeSafe gateway route](https://github.com/maximhq/bifrost/tree/dev/core/providers/typesafe)** — 一个 Go 网关 provider，对原生 API 做一比一透传 —— 官方 SDK 只需改 base URL 即可使用。
  <sub>`开源项目` · ★10k+ · `Go` · 调用点 [`core/providers/typesafe/typesafe.go`](https://github.com/maximhq/bifrost/blob/HEAD/core/providers/typesafe/typesafe.go)</sub>

- **[kev](https://github.com/jaredpalmer/kev)** — 一套可训练、可自托管的 Jev-like 决策模型，API 与 System One 兼容 —— 官方 SDK 可以直接指向你自己的服务。
  <sub>`Jev 替代实现` · ★10k+ · Jared Palmer · `Py` · `choice` · `score` · `noul` · 引用文件 [`playground/scripts/jev-evaluate.mjs`](https://github.com/jaredpalmer/kev/blob/HEAD/playground/scripts/jev-evaluate.mjs)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[laya](https://github.com/NandhaKishorM/laya)** — System One 接口的重新实现，不是 Jev：用自己的非自回归检查点，在一次前向传播中回答关于文本或 JSON 的 choice、score 和 noul 问题；据作者在 T4 上的测量，单个问题 33 毫秒；支持 100 多种语言，并由路由器为每个请求挑选检查点。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10k+ · nandhakishorm · `Py` · 引用文件 [`laya-ts/src/shortlist.ts`](https://github.com/NandhaKishorM/laya/blob/HEAD/laya-ts/src/shortlist.ts)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[litellm](https://github.com/BerriAI/litellm)** — AI 网关：用一套 OpenAI 格式的 API 调用 100 多家 LLM 提供商。它的 TypeSafe 护栏负责压缩上下文：对请求中每段已完成的工具交互，向 Jev 提一个 noul，问该结果对当前任务是否仍有必要，并清空被判为不再相关的结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10k+ · berriai · `Py` · 调用点 [`litellm/proxy/guardrails/guardrail_hooks/typesafe/typesafe.py`](https://github.com/BerriAI/litellm/blob/HEAD/litellm/proxy/guardrails/guardrail_hooks/typesafe/typesafe.py)，2026-09-22 阅读</sub>

- **[Opik TypeSafe tracker](https://github.com/comet-ml/opik/blob/main/sdks/python/src/opik/integrations/typesafe/opik_tracker.py)** — 包装同步与异步客户端，把每次 system_one 调用记录成一个可追踪的 span。
  <sub>`开源项目` · ★10k+ · `Py` · 调用点 [`sdks/python/src/opik/integrations/typesafe/opik_tracker.py`](https://github.com/comet-ml/opik/blob/HEAD/sdks/python/src/opik/integrations/typesafe/opik_tracker.py)</sub>

- **[pydantic-ai](https://github.com/pydantic/pydantic-ai)** — 端到端类型化的 Python 智能体框架，换模型只需换一个字符串。它的 TypeSafe 模型把 Jev 当作决策模型运行：负责做决定的智能体可以像用其他模型一样用 Jev，其输出类型和工具会被转成 choice、noul 和 score 问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10k+ · pydantic · `Py` · 调用点 [`pydantic_ai_slim/pydantic_ai/models/typesafe.py`](https://github.com/pydantic/pydantic-ai/blob/HEAD/pydantic_ai_slim/pydantic_ai/models/typesafe.py)，2026-09-22 阅读</sub>

- **[ax](https://github.com/ax-llm/ax)** — DSPy 风格的类型化 LLM 程序框架，以 TypeScript 为主，也编译成 Python、Java、C++、Go 和 Rust 库。它的原生 TypeSafe 客户端把布尔、类别和有序评分签名作为 noul、choice 和 score 问题发给 Jev，并可保留每个答案的概率和置信度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · ax-llm · `TS` · 调用点 [`src/ax/ai/typesafe/client.ts`](https://github.com/ax-llm/ax/blob/HEAD/src/ax/ai/typesafe/client.ts)，2026-09-22 阅读</sub>

- **[CLM (Contrastive Language Models)](https://github.com/contrastive-lm/clm)** — 对比语言模型（CLM）：CLM-8B 是以对比学习目标训练、把 state 与动作联系起来的 System One 模型，部署在兼容 TypeSafe 的 API 之后，原样接受 Jev 的 `noul`、`choice` 和 `score` 问题。state 与动作的嵌入分开缓存，另有一个端点给候选答案排序。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★1k+ · contrastive-lm · `Py` · 引用文件 [`src/clm/server.py`](https://github.com/contrastive-lm/clm/blob/HEAD/src/clm/server.py)，2026-10-29 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[decider](https://github.com/Mapika/decider)** — 一族 System One 风格的模型，从开源基座微调而来，做单次类型化决策。
  <sub>`Jev 替代实现` · ★1k+ · mapika · `Py` · 引用文件 [`decider/bench/loadtest.py`](https://github.com/Mapika/decider/blob/HEAD/decider/bench/loadtest.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[deep-searcher](https://github.com/zilliztech/deep-searcher)** — 深度研究工具：在 Milvus 等向量数据库中检索私有数据，再用 LLM 推理作答。它的评测把 LLM 自己做出的停止检索决定，与 Jev 就已收集的上下文是否足以作答给出的 noul 相比较，共 100 道题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★1k+ · zilliztech · `Py` · 调用点 [`evaluation/jev_stopping/run_full100.py`](https://github.com/zilliztech/deep-searcher/blob/HEAD/evaluation/jev_stopping/run_full100.py)，2026-09-22 阅读</sub>

- **[DeepOpen](https://github.com/deepopen-com/deepopen)** — 在本地用 Laya 的开源编码器检查点回答 Jev 式 `noul`、`choice` 和 `score` 问题的 Python SDK，输入可以是文本或 JSON。路由器在英语、多语言和类型化决策三个检查点之间选择；仓库还提供问题模板，以及 Banking77 和 CLINC150 意图分类的训练方案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★1k+ · deepopen-com · `Py` · 引用文件 [`deepopen/agent.py`](https://github.com/deepopen-com/deepopen/blob/HEAD/deepopen/agent.py)，2026-10-29 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[http4k Connect: TypeSafe client](https://github.com/http4k/http4k)** — http4k Connect 中的 TypeSafe API Kotlin 客户端：SystemOne 动作把状态和 Choice、Noul 或 Score 问题发送到 /v1/systemone，默认模型为 jev-latest；另有一个模拟的 TypeSafe 服务器，在测试中应答同样的请求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★1k+ · http4k · `Kt` · 调用点 [`connect/ai/typesafe/client/src/main/kotlin/org/http4k/connect/typesafe/action/SystemOne.kt`](https://github.com/http4k/http4k/blob/HEAD/connect/ai/typesafe/client/src/main/kotlin/org/http4k/connect/typesafe/action/SystemOne.kt)，2026-11-05 模型阅读</sub>

- **[Jeff](https://github.com/firelex/jeff)** — 开源决策函数库：每个适配器只回答一个具体问题，例如一段文本是否试图控制读取它的模型，返回类型化结果和校准过的置信度，置信度不够时弃权。其服务器仍按 Jev 的请求格式响应 POST /v1/systemone。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★1k+ · firelex · `Py` · 引用文件 [`apps/server/src/jeff_server/systemone.py`](https://github.com/firelex/jeff/blob/HEAD/apps/server/src/jeff_server/systemone.py)，2026-11-12 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[jevlike](https://github.com/vinnylarouge/jevlike)** — 一个独立可训练的模型，输入输出形状与 Jev 相同：文本加 N 个选项进，每个选项一个概率出，单次前向完成。
  <sub>`Jev 替代实现` · ★1k+ · vinnylarouge · `Py` · ⚠ `并非 Jev 本身`</sub>

- **[Kiln: Jev adapter](https://github.com/Kiln-AI/Kiln)** — 一个接进 adapter registry 的「JSON Schema 转问题」编译器，并诚实说明了它无法支持的场景。
  <sub>`平台集成` · ★1k+ · `Py` · `choice` · `score` · `noul` · 调用点 [`libs/core/kiln_ai/adapters/jev/jev_client.py`](https://github.com/Kiln-AI/Kiln/blob/HEAD/libs/core/kiln_ai/adapters/jev/jev_client.py)，2026-09-22 阅读</sub>

- **[Laravel AI SDK](https://github.com/laravel/ai)** — Laravel 官方的 PHP AI SDK：除文本、图像、音频和嵌入外，它的分类 API 可以就一个状态提出类型化的布尔、choice 和 score 问题；其 TypeSafe 提供方把这些问题经 POST /v1/systemone 发给 Jev（默认 jev-latest），图片通过 TypeSafe 的图像请求头发送。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★1k+ · laravel · `PHP` · `noul` · `choice` · `score` · 调用点 [`src/Gateway/TypeSafeGateway.php`](https://github.com/laravel/ai/blob/HEAD/src/Gateway/TypeSafeGateway.php)，2026-12-03 模型阅读</sub>

- **[laya](https://github.com/receptron/laya)** — 通过 ONNX Runtime 在 Node.js 和 TypeScript 中运行 Laya（一个沿用 Jev 的 System One 接口的开放权重模型）：一次前向传播回答关于某个状态的 choice、score 和 noul 问题，结果与 Python 参考实现在小数点后四位一致；模型预热后，在 Apple 芯片的 CPU 上三个问题约 140 毫秒。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · receptron · `TS` · 调用点 [`src/laya.ts`](https://github.com/receptron/laya/blob/HEAD/src/laya.ts)，2026-09-22 阅读</sub>

- **[laya-mlx](https://github.com/mizorewww/laya-mlx)** — 用 MLX 在 Apple Silicon 上原生运行 Laya 的开放权重类型化决策检查点（不是 Jev），无需 PyTorch 或云端 API。choice、score 和 noul 答案来自一次前向传播：按作者的基准，英文短决策中位数 13.4 毫秒，多语言检查点 7.4 毫秒。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★1k+ · mizorewww · `Py` · 引用文件 [`laya_mlx/serve.py`](https://github.com/mizorewww/laya-mlx/blob/HEAD/laya_mlx/serve.py)，2026-11-05 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[NanoJev](https://github.com/TianyuCodings/NanoJev)** — 自称 Jev 的「nano 复刻版」，用途是拿来读，不是拿来上生产。
  <sub>`Jev 替代实现` · ★1k+ · `Py` · 引用文件 [`scripts/jev_probe.mjs`](https://github.com/TianyuCodings/NanoJev/blob/HEAD/scripts/jev_probe.mjs) · ⚠ `并非 Jev 本身`</sub>

- **[NeoHorse](https://github.com/TokenRhythm/NeoHorse)** — TokenRhythm 面向智能体工作流的开放权重模型系列。基于 NeoHorse-1-4B 的 NeoHorse-Jev-4B 通过仅预填充推理回答 Choice、Noul 和 Score，运行时沿用 /v1/systemone 的请求格式，可用 vLLM、SGLang 或 Python 部署。作者报告其在六组文本基准上平均得分 77.70。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★1k+ · TokenRhythm · `Py` · 引用文件 [`jev/infer/sglang/jev_runtime/schema.py`](https://github.com/TokenRhythm/NeoHorse/blob/HEAD/jev/infer/sglang/jev_runtime/schema.py)，2026-10-26 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Ollaya](https://github.com/ollaya-dev/ollaya)** — 像 Ollama 运行大模型那样在本地运行开源决策模型：按名称拉取模型，通过兼容 /v1/systemone 的守护进程提供服务，TypeSafe SDK 无需修改即可使用。README 报告其推荐模型 winnow:e4b 的类型化决策准确率为 0.724，TypeSafe 报告 Jev 为 0.738。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★1k+ · ollaya-dev · `Py` · 引用文件 [`convert/ollaya_convert/bench_public.py`](https://github.com/ollaya-dev/ollaya/blob/HEAD/convert/ollaya_convert/bench_public.py)，2026-10-24 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[rig-typesafeai](https://github.com/0xPlaygrounds/rig)** — Rust 集成，选项数量在编译期检查 —— 超过 255 个选项的 Choice 会编译失败，而不是运行时才报错。
  <sub>`平台集成` · ★1k+ · `Rs` · `choice` · `score` · `noul` · 调用点 [`crates/rig-typesafeai/src/wire.rs`](https://github.com/0xPlaygrounds/rig/blob/HEAD/crates/rig-typesafeai/src/wire.rs)，2026-09-22 阅读</sub>

- **[ruby_llm: TypeSafe provider](https://github.com/crmne/ruby_llm)** — 带专门 System One 协议的 Ruby provider，是 Ruby 侧接入 Jev 的主要路径。
  <sub>`平台集成` · ★1k+ · `Rb` · `choice` · `score` · `noul` · 调用点 [`lib/ruby_llm/providers/typesafe.rb`](https://github.com/crmne/ruby_llm/blob/HEAD/lib/ruby_llm/providers/typesafe.rb)，2026-09-22 阅读</sub>

- **[SemIf](https://github.com/TheoLeeCJ/SemIf-OpenJev)** — 一个独立的「语义 if」实现，开门见山声明与 Jev 和 TypeSafe 无隶属关系。
  <sub>`Jev 替代实现` · ★1k+ · `Py` · ⚠ `并非 Jev 本身`</sub>

- **[StartLux-Decision](https://github.com/StartLuxLabs/StartLux-Decision)** — StartLux 的开源决策模型（0.8B 到 27B，分 Instant 和 AutoThink 两类），以及在 vLLM、llama.cpp 或 MLX 上回答 choice、noul 和 score 的推理引擎与 HTTP 服务器，接口兼容 /v1/systemone。AutoThink 只在最高概率低于门槛时才进行推理。作者报告其在 Decision Index 0.3.2 排行榜上位列第一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★1k+ · StartLuxLabs · `Py` · 引用文件 [`v1/startlux_decision/jevfmt.py`](https://github.com/StartLuxLabs/StartLux-Decision/blob/HEAD/v1/startlux_decision/jevfmt.py)，2026-10-28 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Strands Decider](https://github.com/strands-labs/strands-decider)** — 面向 Strands Agents 工作流的开源决策模型：一个 2B 的 Qwen3.5 模型，另有最大到 26B-A4B 的 Gemma 4 版本，通过 /v1/systemone 格式的接口提供服务，回答 noul、choice 和 score 并附带置信度。作者报告 2B 版本在 231 个公开 JevBench 任务中答对 180 个，26B-A4B 答对 207 个。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★1k+ · strands-labs · `Py` · 引用文件 [`examples/strands/_client.py`](https://github.com/strands-labs/strands-decider/blob/HEAD/examples/strands/_client.py)，2026-10-26 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Yao Agents](https://github.com/YaoApp/yao)** — 可自托管的 Agent 工作空间，让 Agent 在你自己的多台设备上运行，提供任务看板、相互隔离的工作区和开放 API。它的模型提供商预设中，TypeSafe AI（jev-latest）是与各文本模型并列的唯一决策模型提供商。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★1k+ · yaoapp · `Go` · 调用点 [`llmprovider/presets.yml`](https://github.com/YaoApp/yao/blob/HEAD/llmprovider/presets.yml)，2026-11-12 模型阅读</sub>

- **[10 Levels of Jev](https://github.com/disler/ten-levels-of-jev)** — 把 Jev 的三十种用法排成十个层级：从普通代码里的一个“聪明的 if”，到 pi 编程 Agent 里的钩子和工具，最后是自己编写问题的 Agent。附带在线实验台、终端运行器、含 201 个测试的离线模拟器，以及配套的 YouTube 视频。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★100+ · disler · `TS` · `noul` · `choice` · `score` · 调用点 [`.claude/skills/hyper-jev/templates/starter/src/core/client.ts`](https://github.com/disler/ten-levels-of-jev/blob/HEAD/.claude/skills/hyper-jev/templates/starter/src/core/client.ts)，2026-10-24 模型阅读 · ⚠ `仅一次提交`</sub>

- **[advocaat](https://github.com/pithings/advocaat)** — 一个小巧的类型化客户端，用来对你自己的数据提问。
  <sub>`SDK` · ★100+ · pithings · `TS` · 调用点 [`src/api.ts`](https://github.com/pithings/advocaat/blob/HEAD/src/api.ts)，2026-09-22 阅读</sub>

- **[AI Backends](https://github.com/donvito/ai-backends)** — 可自托管的 API 服务器，为应用搭建者提供现成的 AI 端点：其 /api/v1/evaluate 端点把调用方的状态和类型化问题转给 Jev（直连 api.typesafe.ai，或经 Vercel AI Gateway 以 typesafe-ai/jev 调用），并返回 Jev 的答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★100+ · donvito · `TS` · 调用点 [`src/services/typesafe.ts`](https://github.com/donvito/ai-backends/blob/HEAD/src/services/typesafe.ts)，2026-12-17 模型阅读</sub>

- **[AI SDK for Python](https://github.com/vercel-labs/ai-python)** — Vercel 的 Python 版 AI SDK（公开测试版）：其实验性的 decide() 可以就一个状态提出类型化的 predicate、choice 和 score 问题；TypeSafe 提供方经 POST /v1/systemone 把问题发给 Jev（predicate 以 noul 形式发送），AI Gateway 提供方则经 Vercel 的网关调用 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★100+ · vercel-labs · `Py` · `noul` · `choice` · `score` · 调用点 [`src/ai/providers/typesafe/protocol.py`](https://github.com/vercel-labs/ai-python/blob/HEAD/src/ai/providers/typesafe/protocol.py)，2026-12-10 模型阅读</sub>

- **[ai-cli](https://github.com/vercel-labs/ai-cli)** — Vercel Labs 的命令行工具，通过 AI Gateway 生成文本、图像、视频和音频；它的 decide 命令可以就标准输入和图片提出类型化的布尔、choice 和 score 问题，默认的评估模型是经 AI SDK 调用的 TypeSafe Jev（typesafe-ai/jev）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · vercel-labs · `TS` · `noul` · `choice` · `score` · 调用点 [`packages/ai-cli/src/commands/decide.ts`](https://github.com/vercel-labs/ai-cli/blob/HEAD/packages/ai-cli/src/commands/decide.ts)，2026-12-03 模型阅读 · ⚠ `无许可证`</sub>

- **[AIWG](https://github.com/jmagly/aiwg)** — 为你已在使用的 AI 工具提供项目上下文和专业工作流；其可选的决策引擎把以规范化规则集定义的有界决策，以选择、打分或是非题的形式交给 Jev，附带置信度，并可退回助手自身的推理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · jmagly · `TS` · `choice` · `score` · `noul` · 调用点 [`src/decision/adapters/jev.ts`](https://github.com/jmagly/aiwg/blob/HEAD/src/decision/adapters/jev.ts)，2026-12-25 模型阅读</sub>

- **[awesome-jev (fatwang2)](https://github.com/fatwang2/awesome-jev)** — 一个同类目录，提交由 Jev 自己审核，其多语言社区客户端清单相当完整。
  <sub>`开源项目` · ★100+ · fatwang2 · `JS` · 调用点 [`.github/workflows/jev-review.yml`](https://github.com/fatwang2/awesome-jev/blob/HEAD/.github/workflows/jev-review.yml)</sub>

- **[Building with TypeSafe Jev](https://github.com/aaddrick/building-with-typesafe-jev)** — 非官方的 Agent 技能，教编程 Agent 按 Jev 的特点来设计，而不是把它当作聊天模型：类型化问题、基于校准置信度的阈值，以及按形态分类的 150 多个社区项目链接，每类附有代码示例。可安装到 Claude Code、Codex 等工具。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · aaddrick · `Py` · `noul` · 调用点 [`evals/runs/2026-09-26T11-43-49Z-none/outputs/log-labeler/with-1/label_logs.py`](https://github.com/aaddrick/building-with-typesafe-jev/blob/HEAD/evals/runs/2026-09-26T11-43-49Z-none/outputs/log-labeler/with-1/label_logs.py)，2026-10-24 模型阅读</sub>

- **[Codemode](https://github.com/shift-labs-ai/codemode)** — 给智能体的代码模式：内置 204 个插件，把各种 API 和主机功能变成动作，由智能体编写的 JavaScript 在 QuickJS 沙箱中调用。它的 TypeSafe 插件把状态和 choice、score 或 noul 问题发给 Jev，并先检查请求是否超出 Jev 的 token 上限。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · michaelliv · `TS` · 调用点 [`packages/codemode-plugins/typesafe/src/shared.ts`](https://github.com/shift-labs-ai/codemode/blob/HEAD/packages/codemode-plugins/typesafe/src/shared.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Convex Coding Evals](https://github.com/convex/convex-evals)** — Convex 的编程基准新增了决策模型赛道：108 道关于 Convex 知识的选择题，每题四个选项，覆盖其 112 个编程评测中的 90 个。Jev 通过 OpenRouter 的决策端点，以一个 `choice` 回答每道题；语言模型则通过聊天补全接口回答同样的问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★100+ · convex · `TS` · `choice` · 调用点 [`runner/decisions/providers.ts`](https://github.com/convex/convex-evals/blob/HEAD/runner/decisions/providers.ts)，2026-10-29 模型阅读</sub>

- **[Decision Index](https://github.com/apolinario/decision-index)** — Decision Index 的复现工具包。Decision Index 是类型化决策引擎（Jev 以及回答 choice 和 noul 问题的开源模型）的排行榜，涵盖 37 个公开基准，按扣除随机水平的方式计分。其 http 引擎把每个请求原样发给任何 /v1/systemone 服务器；参考模型为 jev-1.13.0。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★100+ · apolinario · `Py` · 调用点 [`decision_index/engines/http.py`](https://github.com/apolinario/decision-index/blob/HEAD/decision_index/engines/http.py)，2026-10-30 模型阅读</sub>

- **[djev](https://github.com/mmastrac/djev)** — 不是 Jev：一个在 vLLM 上用 DiffusionGemma 回答 Jev 式问题的服务。把答案模板预置到画布上，只把答案槽位留作噪声，于是一步去噪就能得到每个槽位的分布。它按 Jev 的请求和回答格式支持 noul、choice 和 score，另外加了 span 类问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · mmastrac · `Py` · 引用文件 [`structured_server.py`](https://github.com/mmastrac/djev/blob/HEAD/structured_server.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[djev-spark](https://github.com/mmastrac/djev-spark)** — 容器配方：在 DGX Spark 上通过 vLLM 运行 DiffusionGemma 26B-A4B（不是 Jev），前端的 djev 服务器按 Jev 的接口格式回答 noul、choice 和 score 请求（/v1/systemone）。所引用的探测脚本在越来越长的文档上，测量一次单选和一次是非判断各要多久。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · mmastrac · `TS` · 调用点 [`scripts/long-context-probe.py`](https://github.com/mmastrac/djev-spark/blob/HEAD/scripts/long-context-probe.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Drex](https://github.com/nace-ai/drex-decision-models)** — Nace.AI 的开放权重决策模型：基于 Qwen3.6-35B-A3B MoE，加 Kev 指针头，按 System One 请求格式回答 choice、score、noul 问题，状态最长 131,072 tokens；可用 Nace 的 llama.cpp 或 Ollama 分支自托管，也可用 Nace 的托管 API。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · Nace.AI · `Py` · `choice` · `score` · `noul` · 引用文件 [`kev/api.py`](https://github.com/nace-ai/drex-decision-models/blob/HEAD/kev/api.py)，2026-10-25 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据` `作者自荐`</sub>

- **[Flide](https://github.com/omnijev/flide)** — 为 Jev 风格决策模型提供推理的服务，对外提供 Jev 的 /v1/systemone API。它把状态已算好的缓存分叉给每个问题，使每个答案都与单独提问时一致；可服务 OneJev、Open-Jev 等开源决策模型，或 Qwen3.5、Gemma 4 聊天模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · omnijev · `Py` · 引用文件 [`plugins/flide_onejev/format.py`](https://github.com/omnijev/flide/blob/HEAD/plugins/flide_onejev/format.py)，2026-11-06 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[imajev](https://github.com/mohit67890/imajev)** — 小型开源模型（2B、4B、9B），读取企业已有的照片、记录和文本，按你设定的选项作答，每个答案附带概率和明确的“无法判断”，系统有把握时自动执行，其余交给人处理。作者报告在 JevBench v1.4.2.2 的 91 个模型中排名第一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · mohit67890 · `Py` · 引用文件 [`results/benchmarks/fast-decisions/imajev-4b/run_fastdec.py`](https://github.com/mohit67890/imajev/blob/HEAD/results/benchmarks/fast-decisions/imajev-4b/run_fastdec.py)，2026-10-24 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据` `营销内容`</sub>

- **[Instructor for PHP](https://github.com/cognesy/instructor-php)** — 面向结构化 LLM 输出的 PHP 单体仓库，其中的 Polyglot 包提供类型化的 Decision API：用 `Decision::using('typesafe')` 向 Jev 发送 `noul`、`choice` 和 `score` 问题，返回带有概率和置信度的类型化答案。同一套 API 也有面向其他 System One 提供方的驱动。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★100+ · cognesy · `PHP` · `noul` · `choice` · `score` · 调用点 [`packages/polyglot/src/Decision/Drivers/TypeSafe/TypesafeRequestAdapter.php`](https://github.com/cognesy/instructor-php/blob/HEAD/packages/polyglot/src/Decision/Drivers/TypeSafe/TypesafeRequestAdapter.php)，2026-10-29 模型阅读</sub>

- **[ippon](https://github.com/sqwishai/ippon)** — Sqwish Labs 的本地决策模型运行时，面向 Apple 芯片 Mac：它在 POST /v1/systemone 提供 Jev 的 System One 请求格式，另有 Perplexity 和 SGLang 的 /v1/decisions 以及自家的 /v1/decide，运行自家的 Kettei Core、Kettei Dot 和其他开源决策模型，并提供编程智能体插件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · sqwishai · `Py` · 引用文件 [`src/ippon/serve.py`](https://github.com/sqwishai/ippon/blob/HEAD/src/ippon/serve.py)，2026-12-10 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Jeeves](https://github.com/PostHog/jeeves)** — PostHog 的开源 9B 类 Jev 模型（Qwen3.5-9B + LoRA + 指针头）：有把握时直接回答 noul、choice 和 score，没把握时先推理再回答；附扩散草稿模型、训练代码和数据。作者报告它在 JevBench 公开层级上超过 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · posthog · `Py` · 引用文件 [`sdk/jeeves_sdk/__init__.py`](https://github.com/PostHog/jeeves/blob/HEAD/sdk/jeeves_sdk/__init__.py)，2026-10-24 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[jeff](https://github.com/logan-markewich/jeff)** — Jev 的 System One API 的自托管重新实现，不是 Jev：由 400M 参数的编码器 GLiFormer 回答 choice、score 和 noul 问题，把官方 SDK 的基础 URL 指向它即可使用。更便宜但不如 Jev 准确：按作者的测试，AG News 主题分类准确率 75.5%，Jev 为 90.5%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · logan-markewich · `Py` · 引用文件 [`bench/jevbench.py`](https://github.com/logan-markewich/jeff/blob/HEAD/bench/jevbench.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Jev](https://github.com/cobusgreyling/Jev)** — 非官方的 Jev 展示与实验室：智能家居演示在一次调用中提 13 个问题、由代码开关灯；演练场可试 choice、score 和 noul 并在代码里写策略；还有成本实验室，以及一个为智能体循环做模型路由和输入筛查的 JS 包。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · cobusgreyling · `Py` · 调用点 [`jev_lab/client.py`](https://github.com/cobusgreyling/Jev/blob/HEAD/jev_lab/client.py)，2026-09-24 阅读</sub>

- **[jev (jevos)](https://github.com/feder-cr/jev)** — 单个仅用 CPU 的二进制程序，在 Jev 的 POST /v1/systemone 接口后面提供开源模型 jevos-v5：在笔记本上约 30–130 毫秒给出带概率的 noul、choice 和 score 回答，不需要 Python。权重发布在 Hugging Face，也有 GGUF 版本；作者的 7 项任务基准中 Jev 的准确率更高。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · feder-cr · `C++` · 引用文件 [`src/server.cpp`](https://github.com/feder-cr/jev/blob/HEAD/src/server.cpp)，2026-10-24 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Jev workflow builder](https://github.com/ctnicholas/jev-workflow-builder)** — Liveblocks 的多人协作工作流构建器演示：多人在共享画布上把 Jev 节点（其 choice、score 和 noul 问题由用户编写）与 LLM 节点连在一起，可通过 REST API 调用工作流并预览试运行；服务端把每个 Jev 节点的问题发给 TypeSafe API。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · ctnicholas · `TS` · 调用点 [`app/workflow/server/typesafe.ts`](https://github.com/ctnicholas/jev-workflow-builder/blob/HEAD/app/workflow/server/typesafe.ts)，2026-12-10 模型阅读 · ⚠ `无许可证` `需第三方密钥`</sub>

- **[jev-docs-zh](https://github.com/datawhalechina/jev-cookbook)** — Jev 官方使用文档的非官方中文翻译。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · bald0wang · `Py` · 调用点 [`dist/assets/search-index.js`](https://github.com/datawhalechina/jev-cookbook/blob/HEAD/dist/assets/search-index.js)，2026-09-22 阅读</sub>

- **[jev-experiments](https://github.com/dabit3/jev-experiments)** — Nader Dabit 的一组 Jev 小实验，每个目录一个：提交审查、shell 防护、发送防护、日志哨兵、即时搜索、重排、语音轮次检测等。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · dabit3 · `TS` · 调用点 [`commit-sentry/src/jev.ts`](https://github.com/dabit3/jev-experiments/blob/HEAD/commit-sentry/src/jev.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-foundation-models](https://github.com/peterfriese/system-one-foundation-models)** — 让苹果 Foundation Models 框架调用 Jev 及同类模型的 Swift 6 桥接：@Generable 类型中的布尔字段变成 noul，枚举变成 choice，@Guide 的取值范围变成 score，对照应用状态作答并给出概率。默认使用 Jev 的接口，也可选用设备端 Core ML 或自托管的后端。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · peterfriese · `Swift` · 调用点 [`Sources/JevFoundationModels/JevLanguageModel.swift`](https://github.com/peterfriese/system-one-foundation-models/blob/HEAD/Sources/JevFoundationModels/JevLanguageModel.swift)，2026-09-22 阅读</sub>

- **[jev-skill](https://github.com/wuyoscar/jev-skill)** — 一个 agent 技能加 CLI：校验三种原语、在产生计费调用前要求明确同意、并禁止在模拟时编造输出。
  <sub>`插件` · ★100+ · `Py` · `choice` · `score` · `noul` · 调用点 [`skills/jev/scripts/jev.py`](https://github.com/wuyoscar/jev-skill/blob/HEAD/skills/jev/scripts/jev.py)，2026-09-22 阅读</sub>

- **[Jev-Style](https://github.com/lawrence3699/jev-style)** — 基于 Qwen3.5 的本地小型决策模型（2B 和 0.8B），附带 /v1/systemone 服务器、提供 decide/noul/choice/score 工具的 MCP 服务器、Claude Code 的 PreToolUse 守卫，以及针对自有标注数据的评估命令。作者自测在 JevBench v1.4.1 公开题上得分 73.6%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · lawrence3699 · `Py` · 引用文件 [`jev_style/client.py`](https://github.com/lawrence3699/jev-style/blob/HEAD/jev_style/client.py)，2026-10-24 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Jeva](https://github.com/LiQiiiii/Jeva)** — 来自新加坡国立大学的研究型 System One 模型（Jeva-4B）。编码器分别读取 state 和每个选项，因此选项顺序不影响结果，选项计算可以缓存，并显式给出“无合适选项”的概率。其 Python 方法 `system_one` 接受 Jev 式的 state 以及 Choice、Noul、Score 问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · LiQiiiii · `Py` · 引用文件 [`src/jeva/inference.py`](https://github.com/LiQiiiii/Jeva/blob/HEAD/src/jeva/inference.py)，2026-10-28 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[JevAny](https://github.com/SimpleJev/JevAny)** — JevAny：面向强化学习、智能体与模型框架的校准决策层，一次预填充即可返回带类型的答案和选项概率——一个基于 Qwen 骨干的开放 27B 模型，并不是 Jev。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · weitianxin · `Py` · 引用文件 [`jevany/api.py`](https://github.com/SimpleJev/JevAny/blob/HEAD/jevany/api.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jevbench](https://github.com/fstandhartinger/jevbench)** — Benchmark Heaven 维护的基准，评测 Jev 及兼容 Jev 的决策模型：通过 /v1/systemone 适配器把 noul、choice 和 score 任务发给各个系统，按准确率、校准、延迟和成本打分。当前版本 v1.6.1（2026-10-06）；部分输入是封存的，因此无法完全独立重跑。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★100+ · fstandhartinger · `Py` · 调用点 [`jevbench/adapters/typesafe.py`](https://github.com/fstandhartinger/jevbench/blob/HEAD/jevbench/adapters/typesafe.py)，2026-09-22 阅读</sub>

- **[jevchat](https://github.com/kyle-pena-nlp/jevchat)** — 把 Jev 变成聊天机器人。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · kyle-pena-nlp · `Py` · 调用点 [`jevchat/client.py`](https://github.com/kyle-pena-nlp/jevchat/blob/HEAD/jevchat/client.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jevk5](https://github.com/allebee/jevk5)** — Jev 接口的开放权重重新实现，不是 Jev：在 Qwen3.5-4B 上加一个蒸馏得到的 LoRA，通过与 TypeSafe 相同格式的端点回答是非、单选和评分三类问题，在 H100 上一次约 13 毫秒。JevBench v1.4 把它的 v0.2 版本排在 76 个系统中的第二名，得分 62.04，Jev 为 63.29。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · allebee · `Py` · 引用文件 [`jevk5/prompt.py`](https://github.com/allebee/jevk5/blob/HEAD/jevk5/prompt.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Jevmind](https://github.com/dealerdefi/Jevmind)** — 把智能体的决策从它的文字中抽离出来集中管理：带置信度的类型化答案，经过用代码写的关卡，封存进账本，被评分并用于学习。默认在本地规则大脑上离线运行，一个开关即可换成 Jev。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · dealerdefi · `Py` · 调用点 [`src/jevmind/brain.py`](https://github.com/dealerdefi/Jevmind/blob/HEAD/src/jevmind/brain.py)，2026-09-24 阅读</sub>

- **[jiwo](https://github.com/jiwidi/jiwo)** — 基于 Qwen3.5 的开源决策模型（jiwo-0.8b 和 jiwo-4b），以一次前向计算回答 Jev 的 POST /v1/systemone 请求，为每个选项给出概率，不生成文本。作者报告公开 Decision Index 0.3 得分分别为 29.58 和 46.06，在单张 H100 上请求中位耗时约 50 ms。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · jiwidi · `Py` · 引用文件 [`src/jiwo/cli.py`](https://github.com/jiwidi/jiwo/blob/HEAD/src/jiwo/cli.py)，2026-10-26 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[laya-php](https://github.com/marcreichel/laya-php)** — 面向 Laya（开源多语言决策引擎）的 PHP 8.4 和 Laravel SDK：把一个决策写成带枚举的只读类，laya-serve 的 /v1/systemone 接口就会返回填好的类型化对象，每个答案附带置信度。还提供用于测试的假实现、缓存、事件和批量预测。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · marcreichel · `PHP` · 引用文件 [`src/Laya.php`](https://github.com/marcreichel/laya-php/blob/HEAD/src/Laya.php)，2026-10-28 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[laya-server](https://github.com/1Panel-dev/laya-server)** — 不是 Jev：为 Laya 决策模型提供的自托管服务和网页控制台，在同一路径上接受 Jev 的请求格式；一个 Docker 镜像里包含 API 密钥管理、用量统计和多语言模型。回答来自 Laya，所以按 Jev 的 noul、choice 或 score 回答调好的阈值未必适用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · 1panel-dev · `TS` · 引用文件 [`backend/server/main.py`](https://github.com/1Panel-dev/laya-server/blob/HEAD/backend/server/main.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[localjev](https://github.com/githubnext/localjev)** — GitHub Next 用 TypeScript 写的本地 Jev 兼容 POST /v1/systemone 接口：在打过补丁的 vLLM 上，通过一步式结构化读取从 DiffusionGemma 模型得到概率。它重新实现的是协议，而不是模型。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · githubnext · `TS` · 引用文件 [`src/server.ts`](https://github.com/githubnext/localjev/blob/HEAD/src/server.ts)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Micdrop](https://github.com/Godefroy/micdrop)** — 开源 TypeScript SDK，用于在你自己的 Node 服务器上与 AI 进行实时语音对话；其 @micdrop/typesafe 包在每个用户发言轮次结束时用 Jev 对其分类，提出开发者定义的 choice、score 和 noul 问题，并把上一轮作为历史上下文。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★100+ · Godefroy · `TS` · `choice` · `score` · `noul` · 调用点 [`packages/typesafe/src/TypesafeClassifier.ts`](https://github.com/Godefroy/micdrop/blob/HEAD/packages/typesafe/src/TypesafeClassifier.ts)，2026-12-17 模型阅读</sub>

- **[OneJev](https://github.com/OmniJev/OneJev)** — 基于 Qwen 的多模态开源决策模型（0.8B、4B、9B 和 27B），针对截图、照片、视频和文本的类型化问题返回校准概率；附带本地服务器，官方 TypeSafe SDK 无需修改即可连接。作者报告 27B 版本在公开的 Decision Index 0.3 上得分 69.49。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · omnijev · `Py` · 引用文件 [`examples/official_sdk.py`](https://github.com/OmniJev/OneJev/blob/HEAD/examples/official_sdk.py)，2026-10-24 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[open-jev](https://github.com/daseinlabs/open-jev)** — System One 风格选项打分的本地重新实现，不是 Jev：Gemma 3 4B 先把上下文预填一次，再在一次前向传播中给所有预先写好的选项打分，经 softmax 得到每个选项的概率；可在 MLX 或 PyTorch 上运行，支持按任务微调。Doom 演示就这样挑选动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · daseinlabs · `Py` · 引用文件 [`openjev/server.py`](https://github.com/daseinlabs/open-jev/blob/HEAD/openjev/server.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Open-Jev](https://github.com/Zefan-Cai/Open-Jev)** — Open-Jev-27B：开放权重模型，针对给定的上下文、问题和候选项直接返回带类型的概率，而不生成答案——一个可以自己运行的 Jev 式决策模型。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · zefan-cai · `Py` · 引用文件 [`jev/eval_frontier.py`](https://github.com/Zefan-Cai/Open-Jev/blob/HEAD/jev/eval_frontier.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[OpenAI Scala Client](https://github.com/cequence-io/openai-scala-client)** — 一个面向 OpenAI 及众多其他服务商的异步 Scala 客户端：其 typesafe-client 模块把含是非题、选择题、评分题和 box 题的 System One 请求发给 TypeSafe API 上的 Jev，或经 OpenRouter、Vercel AI Gateway 转发，并提供类型化决策和重排序的例程。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★100+ · cequence-io · `Scala` · `noul` · `choice` · `score` · 调用点 [`typesafe-client/src/main/scala/io/cequence/openaiscala/typesafe/service/impl/TypeSafeServiceImpl.scala`](https://github.com/cequence-io/openai-scala-client/blob/HEAD/typesafe-client/src/main/scala/io/cequence/openaiscala/typesafe/service/impl/TypeSafeServiceImpl.scala)，2026-12-04 模型阅读</sub>

- **[OpenDecision](https://github.com/deepanwadhwa/OpenDecision)** — 一个开源语义决策引擎，本地跑零样本模型，其 FastAPI 服务已验证与官方 SDK 协议兼容。
  <sub>`Jev 替代实现` · ★100+ · deepanwadhwa · `Py` · `choice` · `score` · `noul` · 引用文件 [`examples/m3_typesafe_sdk_demo.py`](https://github.com/deepanwadhwa/OpenDecision/blob/HEAD/examples/m3_typesafe_sdk_demo.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[openjev](https://github.com/razorback16/openjev)** — 基于开源扩散模型的 Jev 兼容决策服务。
  <sub>`Jev 替代实现` · ★100+ · razorback16 · `Py` · 引用文件 [`openjev/api.py`](https://github.com/razorback16/openjev/blob/HEAD/openjev/api.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[OpenJev](https://github.com/SiliconLabAI/OpenJev)** — 开源的 System One 风格提问演练场，不是 Jev：写好状态和 choice、score、noul 问题，即可从三种后端之一拿到类型化答案：由 LLM 逐个选项打分、对任意 OpenAI 兼容模型发一次 JSON 调用，或使用 Mapika 的开放 decider 权重。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · siliconlabai · `TS` · 引用文件 [`src/App.tsx`](https://github.com/SiliconLabAI/OpenJev/blob/HEAD/src/App.tsx)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[openjev-sglang](https://github.com/ekzhang/openjev-sglang)** — 用开源模型提供的 Jev 兼容端点，仅做 prefill。
  <sub>`Jev 替代实现` · ★100+ · ekzhang · `Py` · 引用文件 [`src/openjev/api.py`](https://github.com/ekzhang/openjev-sglang/blob/HEAD/src/openjev/api.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身` `无许可证` `已归档`</sub>

- **[Phocinae-Largha-150M-v1](https://github.com/Phocinae/Phocinae-Largha-150M-v1)** — 一个 144.3M 参数的中英双语类型化决策模型，由 mmBERT-small 微调而来，通过兼容 /v1/systemone 的服务器以零输出 token 回答 noul、choice 和 score，可在 CPU 上运行。模型卡以英文类型化准确率 0.791、中文 0.848 为首要数字。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · Phocinae · `Py` · 引用文件 [`tools/check_server_documented_api.py`](https://github.com/Phocinae/Phocinae-Largha-150M-v1/blob/HEAD/tools/check_server_documented_api.py)，2026-10-26 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[pi-fabric](https://github.com/fabric-runtime/pi-fabric)** — 为 Pi 编程智能体提供的运行时：用一个可编程工具统一调用工具、MCP 服务器、智能体和工作流，以经检查的 TypeScript 或沙箱化的 Python 运行。它的 Jev 技能加入类型化判断：一个逐轮盯着编码工作并标出阻碍的“工头”，以及工单分诊之类的有界循环。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · monotykamary · `TS` · 调用点 [`src/jev/routes.ts`](https://github.com/fabric-runtime/pi-fabric/blob/HEAD/src/jev/routes.ts)，2026-09-22 阅读</sub>

- **[reflex](https://github.com/kshetrajna12/reflex)** — 一个在冻结的开源权重模型（默认 Qwen3.5-4B）上重建 Jev 的开源项目：FastAPI 服务在你自己的 GPU 上用一次前向计算回答 Jev 的 POST /v1/systemone 请求，为每个选项给出概率，耗时约 200 毫秒；另有可在浏览器中运行的 WebGPU 演示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · kshetrajna12 · `Py` · 引用文件 [`src/reflex/server.py`](https://github.com/kshetrajna12/reflex/blob/HEAD/src/reflex/server.py)，2026-12-04 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[req_llm](https://github.com/agentjido/req_llm)** — 基于 Req 和 Finch 的 Elixir 库，为各家 LLM 提供统一的请求和响应格式。它的 evaluate/4 把关于文本或 JSON 状态的具名 choice、布尔和 score 问题发给 Jev（直连或经 OpenRouter），并返回每个答案的概率；TypeSafe 不提供聊天。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · agentjido · `Ex` · 调用点 [`lib/req_llm/providers/typesafe.ex`](https://github.com/agentjido/req_llm/blob/HEAD/lib/req_llm/providers/typesafe.ex)，2026-09-22 阅读</sub>

- **[rizzo-flow](https://github.com/Rizzo-AI-Academy/rizzo-flow)** — Jev 接口的本地重新实现，不是 Jev：在 llama.cpp 上运行开放的 Spark-X2.5 模型及作者的 LoRA 微调，通过与 Jev 相同的端点回答 noul、choice 和 score 问题。在一个类型化决策基准上，它的准确率为 0.648，基础模型为 0.574，仍低于 Jev；其概率未经校准。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · rizzo-ai-academy · `Py` · 引用文件 [`src/rizzo_flow/compat.py`](https://github.com/Rizzo-AI-Academy/rizzo-flow/blob/HEAD/src/rizzo_flow/compat.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[RSI-Jev](https://github.com/Shanghua-Gao/RSI-Jev)** — 一个由 Agent 驱动的研究循环：提出假设、预先登记预测，然后训练并淘汰开源决策模型。这些模型按 /v1/systemone 格式回答 noul、choice 和 score。496 个实验全部写成记录，失败的也包括在内。作者报告 27B 视觉语言模型在公开的 Decision Index 0.3 集上得分 65.64。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · shanghua-gao · `Py` · 引用文件 [`rsijev/contract.py`](https://github.com/Shanghua-Gao/RSI-Jev/blob/HEAD/rsijev/contract.py)，2026-10-24 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[simple-jev](https://github.com/featherless-ai/simple-jev)** — 通过读取 next-token logits，把任意开源权重模型变成 Jev 形状的端点 —— JSON 由服务端组装，而不是模型生成。
  <sub>`Jev 替代实现` · ★100+ · `Py` · 引用文件 [`hf-server/hf_server.py`](https://github.com/featherless-ai/simple-jev/blob/HEAD/hf-server/hf_server.py) · ⚠ `并非 Jev 本身`</sub>

- **[typesafe-mcp](https://github.com/itsmostafa/system-one-connector)** — 最适合刚拿到 API 的人。把 Jev 接进 Claude Code、Claude Desktop、Codex 和 Pi，随时做 Choice / Score / Noul。
  <sub>`插件` · ★100+ · `Go` · `choice` · `score` · `noul` · 调用点 [`cmd/evaluate/main.go`](https://github.com/itsmostafa/system-one-connector/blob/HEAD/cmd/evaluate/main.go)，2026-09-22 阅读</sub>

- **[Valen](https://github.com/Valen-Team/Valen)** — Apache-2.0 开放多模态决策模型（Valen-Decision-1.5，0.8B 至 27B），回答关于文本、图片和视频的 `choice`、`score`、`noul` 问题，`bbox` 问题在同一次前向中返回目标框。提供原生、ONNX 和 GGUF 权重与训练代码，可通过 vLLM、SGLang 或补丁版 llama.cpp 以 `/v1/systemone` 提供服务。
  <sub>`Jev 替代实现` · ★100+ · Valen-Team · `Py` · 引用文件 [`serving/vllm/src/valen_vllm/endpoint.py`](https://github.com/Valen-Team/Valen/blob/HEAD/serving/vllm/src/valen_vllm/endpoint.py)，2026-11-13 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据` `作者自荐`</sub>

- **[vLLM Jev](https://github.com/mode-io/vllm-jev)** — 基于 vLLM 的推理引擎，用于 Valen 等开源的 Jev 形态决策模型：通过 prefill 并复用共享前缀为 choice、noul、score 候选打分，支持图像和视频输入，并为 Apple Silicon 提供 MLX 路径。作者报告在一次视频测试中比 Valen 的 PyTorch 参考实现快 4.3 倍。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · mode-io · `Py` · 引用文件 [`vllm_jev/endpoint.py`](https://github.com/mode-io/vllm-jev/blob/HEAD/vllm_jev/endpoint.py)，2026-10-24 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[von](https://github.com/wfzyx/von)** — 已归档的 System One 接口重新实现，不是 Jev：一个 395M 参数的 ModernBERT 编码器，在 CPU 或 GPU 上一次前向传播回答 choice、noul 和 score 问题，并通过 /v1/systemone 端点提供服务，为 Jev 写的代码只需改基础 URL 就能切换过来。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★100+ · wfzyx · `Py` · 引用文件 [`js/src/client.ts`](https://github.com/wfzyx/von/blob/HEAD/js/src/client.ts)，2026-09-24 阅读 · ⚠ `并非 Jev 本身` `已归档`</sub>

- **[arbiter](https://github.com/0xBakeer/arbiter)** — 在你自己的 GPU 或 Mac 上运行类型化决策模型的服务层：目前提供 Laya 的三个检查点并按请求路由，接口为兼容 Jev 的 /v1/systemone，附带微批处理、演练页面、MCP 服务器和 Claude Code 插件。作者在 GB10 上测得单个问题 20.9 毫秒、五十个问题 152 毫秒。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · 0xBakeer · `Py` · 引用文件 [`server/app.py`](https://github.com/0xBakeer/arbiter/blob/HEAD/server/app.py)，2026-10-31 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Ask Jev (问问 Jev)](https://github.com/kuhung/ask-jev)** — 一个复古风格的日常纠结决策网页应用：遇到“要不要”的问题向 Jev 提是非题，遇到“选哪个”的问题在你的选项中提选择题，并用评分题评估一个选择有多理性或冲动，然后展示结论及其置信度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · kuhung · `TS` · `noul` · `choice` · `score` · 调用点 [`app/api/jev/route.ts`](https://github.com/kuhung/ask-jev/blob/HEAD/app/api/jev/route.ts)，2026-12-05 模型阅读 · ⚠ `无许可证`</sub>

- **[ask-jev-skill](https://github.com/shantanugoel/ask-jev-skill)** — 给 Hermes 及其他智能体用的技能，用来向 Jev 提问。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · shantanugoel · `Py` · 调用点 [`scripts/askjev.py`](https://github.com/shantanugoel/ask-jev-skill/blob/HEAD/scripts/askjev.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[awesome-jev-prompts](https://github.com/vicfei/awesome-jev-prompts)** — Jev 类型化决策的问题设计模式库：51 条、9 大分类（选择/评分/判定/路由/护栏/校准/具身多模态/反模式等），中英双语，每条按四级验证政策标注来源（documented/community-observed/derived/measured）；带日期化生态编年史与每日 CI 链接检查。
  <sub>`教程` · ★10+ · vicfei · `Py` · ⚠ `作者自荐`</sub>

- **[BrighTO-Router](https://github.com/thusinh1969/BrighTO_Router)** — 不是 Jev：一个自托管的 Rust LLM 网关和负载均衡器，它的 /v1/systemone 和 /v1/decisions 路由把 Jev 格式的 Choice 和 Noul 请求转发给兼容 Jev 的后端，例如运行 Laya 的 Ollaya 或 Quyết，另有对话、嵌入、重排和转写路由。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · thusinh1969 · `Rs` · `choice` · `noul` · 引用文件 [`src/handlers.rs`](https://github.com/thusinh1969/BrighTO_Router/blob/HEAD/src/handlers.rs)，2026-11-05 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Bud Decision Studio](https://github.com/BudEcosystem/Bud-Decision-Studio)** — 适用于 macOS、Windows 和 Linux 的桌面应用：自动安装本地引擎，运行 Kev、Laya、Lev 等 11 个开源决策模型，对外提供 TypeSafe 的 /v1/systemone 接口以及 OpenRouter 和 Vercel 网关的路由，并带有试验场、评估、决策历史和训练功能。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · BudEcosystem · `Py` · 引用文件 [`basal/server.py`](https://github.com/BudEcosystem/Bud-Decision-Studio/blob/HEAD/basal/server.py)，2026-10-28 模型阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[CARVE](https://github.com/futurixai-and-quantum-works/carve-jev)** — 基于 Qwen3.8-27B、用 vLLM 部署的开源类 Jev 模型系列：每个问题只生成一个 token，只对映射到各选项的候选字母打分，并通过兼容 TypeSafe 的 /v1/systemone 服务回答是非题、选择题和打分题。不同配置在零样本速度和少样本准确率之间取舍。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · futurixai-and-quantum-works · `Py` · 引用文件 [`src/carve/server.py`](https://github.com/futurixai-and-quantum-works/carve-jev/blob/HEAD/src/carve/server.py)，2026-11-04 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[choosekit](https://github.com/notxf1le/choosekit)** — 一个 TypeScript 库，通过 llama.cpp、Ollama 或 OpenRouter，用模型的对数概率给一组固定选项打分。它的基准测试中，Jev 1.13 在 1,000 题的 SuperGPQA 样本上得 53.6%，在 SemIf 的 144 个用例上与本地 Qwen 3.8 27B 同为 96.53%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · notxf1le · `TS` · `JS` · `choice` · 调用点 [`benchmarks/run-supergpqa.mjs`](https://github.com/notxf1le/choosekit/blob/HEAD/benchmarks/run-supergpqa.mjs)，2026-11-05 模型阅读</sub>

- **[Decis](https://github.com/chaitin/Decis)** — 可自托管的开源决策模型推理服务器，实现了 /v1/systemone 协议，官方 TypeSafe SDK 只需改 base_url 即可接入。每个引擎一个内置权重的 Docker 镜像（laya-multilingual、kev-0.8b 和两个 Jeff 版本），另附游戏演示场。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · chaitin · `Py` · 引用文件 [`examples/python_sdk.py`](https://github.com/chaitin/Decis/blob/HEAD/examples/python_sdk.py)，2026-10-24 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[decision-cli](https://github.com/cafe3310/decision-cli)** — 在 Apple Silicon 上（MLX）把本地 LLM 当作决策模型运行：只做一步预填充，读取候选 token 的 logits；并通过 Jev 的 POST /v1/systemone 格式（noul、choice、score）和带 SQLite 缓存的批处理命令行提供服务。支持文本和图片。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · cafe3310 · `Go` · 引用文件 [`internal/server/server.go`](https://github.com/cafe3310/decision-cli/blob/HEAD/internal/server/server.go)，2026-11-13 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[diffusion-jev-sglang](https://github.com/Hangzhi/diffusion-jev-sglang)** — 由 DiffusionGemma 与 SGLang 驱动的类 Jev 决策引擎——“长了眼睛的 Jev”。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · hangzhi · `Py` · 引用文件 [`scripts/compare_jevbench.py`](https://github.com/Hangzhi/diffusion-jev-sglang/blob/HEAD/scripts/compare_jevbench.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[dohnuts.cpp](https://github.com/DreamBlooms/dohnuts.cpp)** — 同样的决策，在 CPU 上完成。一个能在个人电脑上运行的 System One 模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · dreamblooms · `C++` · 引用文件 [`scripts/compare/ref_decider.py`](https://github.com/DreamBlooms/dohnuts.cpp/blob/HEAD/scripts/compare/ref_decider.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[duckdb-jev](https://github.com/colliber/duckdb-jev)** — DuckDB 扩展：把 Jev 的类型化答案作为真正的 SQL 类型返回。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · colliber · `C++` · 调用点 [`src/include/jev_secret.hpp`](https://github.com/colliber/duckdb-jev/blob/HEAD/src/include/jev_secret.hpp)，2026-09-24 阅读</sub>

- **[edgejev](https://github.com/yzfly/edgejev)** — 离线可用的本地类型化决策：4 核 CPU 单题 15.6 毫秒，ONNX 加 INT8。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · yzfly · `Py` · 调用点 [`edgejev/serve.py`](https://github.com/yzfly/edgejev/blob/HEAD/edgejev/serve.py)，2026-09-22 阅读</sub>

- **[EuLLM](https://github.com/eullm/eullm)** — 一个单文件的本地优先推理引擎，从树莓派到 EuroHPC 超算都能运行，提供 Ollama 和 OpenAI 接口，以及按 Jev 请求格式的 /v1/systemone 决策模式：本地模型从下一个词元的概率读出 noul、choice 和 score 的答案，所以 Jev 客户端可以直接指向它。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · eullm · `Rs` · 引用文件 [`engine/src/api/systemone.rs`](https://github.com/eullm/eullm/blob/HEAD/engine/src/api/systemone.rs)，2026-11-27 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[fastjev](https://github.com/chengyongru/fastjev)** — 以 SDK 为先、独立维护的 SemIf 分支，用于快速的自托管语义决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · chengyongru · `Py` · 引用文件 [`demo/jev-ultrafast/record.py`](https://github.com/chengyongru/fastjev/blob/HEAD/demo/jev-ultrafast/record.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Fovea-4B](https://github.com/sivasuthan9/fovea)** — 面向图像的开源 4B 决策模型：给定一张照片、文档、收据、图表或截图，加上 JSON 状态和一个类型化的 noul、choice 或 score 问题，一次前向计算就为每个允许的答案给出概率；它通过 TypeSafe 的 System One API 提供服务，该 API 的客户端无需改动即可调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · sivasuthan9 · `Py` · 引用文件 [`fovea_sdk/server.py`](https://github.com/sivasuthan9/fovea/blob/HEAD/fovea_sdk/server.py)，2026-11-12 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[go-jev](https://github.com/mattn/go-jev)** — TypeSafe Jev 的 Go SDK 与 CLI：从模型获得带类型的决策（是非、选择、评分）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · mattn · `Go` · 调用点 [`jev.go`](https://github.com/mattn/go-jev/blob/HEAD/jev.go)，2026-09-24 阅读</sub>

- **[go-system-one](https://github.com/rcarmo/go-system-one)** — 当地鼠遇上 Jev：一个 Go 语言的 System One 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · rcarmo · `Go` · 调用点 [`docs/benchmarks/data/jevbench-public-20260923/protocol/aggregate.py`](https://github.com/rcarmo/go-system-one/blob/HEAD/docs/benchmarks/data/jevbench-public-20260923/protocol/aggregate.py)，2026-09-24 阅读</sub>

- **[Groot 1](https://github.com/leofmarciano/groot)** — 开源的类型化决策模型（基于 mmBERT 的 482M 参数 Groot 1 和 149M 参数 Groot 1 S），使用 System One 请求格式，支持 choice、score 和 noul 问题，现有的 jev-latest 客户端可直接改指向它；以英语和葡萄牙语训练，并有纯 Bend 实现的前向计算。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · leofmarciano · `Py` · 引用文件 [`groot1/bench.py`](https://github.com/leofmarciano/groot/blob/HEAD/groot1/bench.py)，2026-11-06 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[GS1 (General System One)](https://github.com/bigai-nlco/GS1)** — BIGAI 推出的一组开源决策模型，用概率回答 choice、noul 和 score 问题而不生成任何 token，由一个 FastAPI 应用在 Jev 的 POST /v1/systemone 路径上提供服务，Jev 客户端可以直接指向它。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · bigai-nlco · `Py` · 引用文件 [`gs1/api/app.py`](https://github.com/bigai-nlco/GS1/blob/HEAD/gs1/api/app.py)，2026-12-11 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[gutsy](https://github.com/kouhxp/gutsy)** — 本地决策模型 gutsy-0.8b（基于 Qwen3.5-0.8B 微调，以 GGUF 格式在 llama.cpp 上运行），在普通 CPU 上用校准过的概率回答是非题、choice 和 score，接口为 /v1/systemone 以及 /api/alpha/decisions 和 /v1/decisions 路径。作者报告其验证集校准误差为 0.022。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · kouhxp · `Py` · 引用文件 [`gutsy-inference/gutsy_inference/server.py`](https://github.com/kouhxp/gutsy/blob/HEAD/gutsy-inference/gutsy_inference/server.py)，2026-10-30 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[hunch](https://github.com/carldaws/hunch)** — 面向 Ruby 与 Rails 的概率化控制流，由 TypeSafe Jev 驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · carldaws · `Rb` · 调用点 [`lib/hunch/backends/system_one.rb`](https://github.com/carldaws/hunch/blob/HEAD/lib/hunch/backends/system_one.rb)，2026-11-05 模型阅读</sub>

- **[is-jeven](https://github.com/wobsoriano/is-jeven)** — 它是偶数吗？问 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · wobsoriano · `JS` · 调用点 [`index.js`](https://github.com/wobsoriano/is-jeven/blob/HEAD/index.js)，2026-09-24 阅读</sub>

- **[Jebadiah](https://github.com/getainode/jebadiah)** — 用 AINode 训练器在公开数据上训练的开源决策模型，从单个标签 token 的 logits 给出带校准概率的类型化回答；通过 Jev 的 /v1/systemone 请求格式和 AINode 的 /v1/decide 提供服务；仓库包含训练器、评测工具和每次运行的结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · getainode · `Py` · 引用文件 [`server/src/jebadiah_server/app.py`](https://github.com/getainode/jebadiah/blob/HEAD/server/src/jebadiah_server/app.py)，2026-11-07 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[jeq](https://github.com/cristianoliveira/jeq)** — 当 jev 遇上 jq 会怎样？可以用管道串联的“智能”，适合快速实验和脚本。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · cristianoliveira · `Go` · 调用点 [`internal/infra/typesafeapi/client.go`](https://github.com/cristianoliveira/jeq/blob/HEAD/internal/infra/typesafeapi/client.go)，2026-09-24 阅读</sub>

- **[Jev](https://github.com/mayank953/Jev)** — 六个实时并排的演示：Jev 负责决策，LLM 负责写字，代码掌控流程；LLM 一侧可在 Claude 与 Kimi 模型之间切换。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · mayank953 · `JS` · 调用点 [`src/jev.ts`](https://github.com/mayank953/Jev/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[jev](https://github.com/okooo5km/jev)** — 在命令行里做类型化决策：一个非官方的、只用标准库的 Python CLI 与智能体技能，面向 TypeSafe 的 Jev 模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · okooo5km · `Py` · 调用点 [`jev/scripts/jev`](https://github.com/okooo5km/jev/blob/HEAD/jev/scripts/jev)，2026-09-24 阅读</sub>

- **[jev (Elixir/OTP)](https://github.com/dannote/jev)** — 把 Jev 做成 OTP 进程：从 GenServer 回复，并对答案做模式匹配。
  <sub>`SDK` · ★10+ · dannote · `Ex` · 调用点 [`lib/jev/http.ex`](https://github.com/dannote/jev/blob/HEAD/lib/jev/http.ex)，2026-09-22 阅读</sub>

- **[Jev Cookbook](https://github.com/Jev-Engineering/cookbook)** — 用 Jev 做类型化决策的 Jupyter 笔记本教程合集，覆盖文本和图像：从第一个 Choice 问题开始，依次介绍 Noul、Score 和 Box，共 15 个类别、五个难度级别。教程默认离线运行，使用合成样例或录制的响应；实时调用需显式开启。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · Jev-Engineering · `Py` · `choice` · `noul` · `score` · 调用点 [`src/jev_cookbook/live.py`](https://github.com/Jev-Engineering/cookbook/blob/HEAD/src/jev_cookbook/live.py)，2026-11-01 模型阅读</sub>

- **[Jev Crash Course](https://github.com/aianytime/jev-crash-course)** — 十一个可直接运行的小型网页演示，配白板讲解和 YouTube 课程，讲解 Jev：三种问题类型、Jev 适合用在哪里、文本分析、Jev 与 LLM 和智能体的对比、在 SQL 中使用 Jev、合同审查、浏览器测试、提示注入、一个小游戏，以及 Jev 与 Laya 的对比。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · aianytime · `Py` · `noul` · `choice` · `score` · 调用点 [`04-jev-vs-llm-vs-agents/app.py`](https://github.com/aianytime/jev-crash-course/blob/HEAD/04-jev-vs-llm-vs-agents/app.py)，2026-11-02 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[Jev Mode](https://github.com/tiffygk/jev-mode)** — 面向 Claude Code 和 Codex 的技能插件市场，用于基于 Jev 开发：Jevaluate 让 LLM 评估一个项目对 Jev 的使用质量，Jev Sources 引导智能体查阅 TypeSafe 文档，另有五级学习课程，以及已退役的 Jev Lens，其可选检查会就最终状态向 Jev 提出是非题和选择题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · tiffygk · `Py` · `noul` · `choice` · 调用点 [`archive/jev-lens/scripts/jev_check.py`](https://github.com/tiffygk/jev-mode/blob/HEAD/archive/jev-lens/scripts/jev_check.py)，2026-11-03 模型阅读</sub>

- **[Jev TypeScript demo (gopinav)](https://github.com/gopinav/jev-demo)** — 按编号排列的 TypeScript 场景示例，讲解使用 Jev 的做法：如何组织 state（用对象而非字符串、给事实而非让它算）、如何写问题（Noul 还是 Choice、何时用 Score、问题要窄、一次调用、挑选值），以及如何使用答案（由 Jev 还是代码决定、是否信任、风险阈值、合并多个答案）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · gopinav · `TS` · `noul` · `choice` · `score` · 调用点 [`3-answers/01-jev-or-code/001-route-tickets.ts`](https://github.com/gopinav/jev-demo/blob/HEAD/3-answers/01-jev-or-code/001-route-tickets.ts)，2026-11-01 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-android](https://github.com/dougsong/jev-android)** — 由 Jev 驱动的 Kotlin Android UI 自动化 SDK，带无障碍运行时。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · dougsong · `Kt` · 调用点 [`sdk/src/main/kotlin/io/github/jevandroid/JevProvider.kt`](https://github.com/dougsong/jev-android/blob/HEAD/sdk/src/main/kotlin/io/github/jevandroid/JevProvider.kt)，2026-09-22 阅读</sub>

- **[jev-anything](https://github.com/grandamenium/jev-anything)** — 面向 Codex 和 Claude Code 的智能体技能：让编程智能体在写代码之前先设计一个边界清晰的 Jev 决策（分类器、路由器、评分器或护栏），包括决策约定、判定标准、后备方案和评估计划，再生成 Python 或 TypeScript 客户端以及盲标注调优流程。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · grandamenium · `Py` · `noul` · `choice` · `score` · 调用点 [`scaffolding/jev_client.py`](https://github.com/grandamenium/jev-anything/blob/HEAD/scaffolding/jev_client.py)，2026-10-31 模型阅读 · ⚠ `仅一次提交`</sub>

- **[jev-cli](https://github.com/tumf/jev-cli)** — 小巧的零依赖 Jev 命令行工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · tumf · `Py` · 调用点 [`src/jev_cli/__init__.py`](https://github.com/tumf/jev-cli/blob/HEAD/src/jev_cli/__init__.py)，2026-09-22 阅读</sub>

- **[jev-cli](https://github.com/shaharia-lab/jev-cli)** — TypeSafe AI Jev 模型的命令行工具：对任意文本提出是非题、多选题和评分题，并得到校准后的答案。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · shaharia-lab · `Rs` · 调用点 [`crates/jev-cli/src/cli.rs`](https://github.com/shaharia-lab/jev-cli/blob/HEAD/crates/jev-cli/src/cli.rs)，2026-09-24 阅读</sub>

- **[jev-cookbook](https://github.com/paramjeetn/jev-cookbook)** — TypeSafe AI Jev 的完整食谱：120 多个用例、10 个可运行示例、4 种组合模式。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · paramjeetn · `Py` · 调用点 [`examples/01-customer-support-triage/triage.py`](https://github.com/paramjeetn/jev-cookbook/blob/HEAD/examples/01-customer-support-triage/triage.py)，2026-09-24 阅读</sub>

- **[jev-explained](https://github.com/davila7/jev-explained)** — Jev 讲解。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · davila7 · `TS` · 调用点 [`src/lib/providers.ts`](https://github.com/davila7/jev-explained/blob/HEAD/src/lib/providers.ts)，2026-09-24 阅读</sub>

- **[jev-leftpad](https://github.com/f/jev-leftpad)** — 用 Jev 给字符串做左填充。就是想试试。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · f · `JS` · 调用点 [`src/index.js`](https://github.com/f/jev-leftpad/blob/HEAD/src/index.js)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-paint](https://github.com/achimala/jev-paint)** — 用 Jev 做艺术创作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · achimala · `JS` · 调用点 [`web/jev.mjs`](https://github.com/achimala/jev-paint/blob/HEAD/web/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-php](https://github.com/f-lombardo/jev-php)** — 从 LLPhant 中拆分出来的小型非官方 PHP 库：把一个 state 和类型化的 noul、choice、score 问题发送到 Jev 的 POST /v1/systemone，并以值对象返回每个答案及其 token 用量。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · f-lombardo · `PHP` · `noul` · `choice` · `score` · 调用点 [`src/Classification/JevClassifier.php`](https://github.com/f-lombardo/jev-php/blob/HEAD/src/Classification/JevClassifier.php)，2026-11-08 模型阅读</sub>

- **[jev-playground](https://github.com/mizchi/jev-playground)** — 一个从 MoonBit 调用 Jev 的演练场：每种问题类型（score、choice、noul）各有一个命令行入口，并附有哪种组合模式更好的实测报告。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · mizchi · `TS` · 调用点 [`experiments/agent-questions/src/spec.ts`](https://github.com/mizchi/jev-playground/blob/HEAD/experiments/agent-questions/src/spec.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[Jev-Quantum](https://github.com/karminski/Jev-Quantum)** — 兼容 Jev 协议的随机基线：讲 noul、choice、score，但不读提示词，答案来自高速伪随机数——可以当 mock，也可以作为路由评测的下界。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · karminski · `Rs` · 引用文件 [`crates/jev-quantum-bench/src/config.rs`](https://github.com/karminski/Jev-Quantum/blob/HEAD/crates/jev-quantum-bench/src/config.rs)，2026-09-24 阅读 · ⚠ `并非 Jev 本身` `仅一次提交`</sub>

- **[jev-recipes](https://github.com/agencyenterprise/jev-recipes)** — 80 多个由 Jev 驱动的可组合 TypeScript 配方，覆盖 AI 智能体、检索、答案校验与对话流程。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · agencyenterprise · `TS` · 调用点 [`examples/checkers/ai.mjs`](https://github.com/agencyenterprise/jev-recipes/blob/HEAD/examples/checkers/ai.mjs)，2026-09-24 阅读</sub>

- **[jev-register-tool](https://github.com/2951461586/Jev-Register-Tool)** — Jev 从申请到建密钥的全链路工具，纯 HTTP 无浏览器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · 2951461586 · `Py` · 调用点 [`src/typesafe.py`](https://github.com/2951461586/Jev-Register-Tool/blob/HEAD/src/typesafe.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-spring-boot-starter](https://github.com/danvega/jev-spring-boot-starter)** — 给 Spring Boot 4 的简单 Jev starter，基于 Spring MVC 与 RestClient。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · danvega · `Java` · 调用点 [`src/main/java/dev/danvega/jev/autoconfigure/JevProperties.java`](https://github.com/danvega/jev-spring-boot-starter/blob/HEAD/src/main/java/dev/danvega/jev/autoconfigure/JevProperties.java)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jev-studio](https://github.com/utk2103/jev-studio)** — 如果你在试用 Jev，从这里开始会更省事。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · utk2103 · `Py` · 调用点 [`jev_studio/cli/provider.py`](https://github.com/utk2103/jev-studio/blob/HEAD/jev_studio/cli/provider.py)，2026-09-22 阅读</sub>

- **[jev-to-answer](https://github.com/csskrtao/jev-to-answer)** — 答案之书jev
  <sub>`开源项目` · ★10+ · csskrtao · `JS` · 调用点 [`src/jev.js`](https://github.com/csskrtao/jev-to-answer/blob/HEAD/src/jev.js)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-tree](https://github.com/Chuf-H/jev-tree)** — 原生面向 Jev 的概率树与图运行时，用于可验证的多步决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · chuf-h · `Py` · 调用点 [`src/jevtree/providers.py`](https://github.com/Chuf-H/jev-tree/blob/HEAD/src/jevtree/providers.py)，2026-09-24 阅读</sub>

- **[jev-vs-ml](https://github.com/QuicqDev/Jev-vs-ML)** — Jev 与传统机器学习的对比。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · quicqdev · `Py` · 调用点 [`jevbench_v4/providers.py`](https://github.com/QuicqDev/Jev-vs-ML/blob/HEAD/jevbench_v4/providers.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev4k](https://github.com/pambrose/jev4k)** — Jev 的 Kotlin DSL 与客户端。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · pambrose · `Kt` · 调用点 [`src/commonMain/kotlin/com/pambrose/jev4k/JevConfig.kt`](https://github.com/pambrose/jev4k/blob/HEAD/src/commonMain/kotlin/com/pambrose/jev4k/JevConfig.kt)，2026-09-22 阅读</sub>

- **[jev_local](https://github.com/Argos1111/jev_local)** — 用本地 LLM 复刻 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · argos1111 · `Py` · 引用文件 [`tools/verify_api.py`](https://github.com/Argos1111/jev_local/blob/HEAD/tools/verify_api.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[JevalKit](https://github.com/valen-team/jevalkit)** — 面向类 Jev 决策模型的评测工具包：一条命令即可让 20 个模型家族中的任意一个（包括托管的 Jev）跑八个准备好的基准测试（JevBench、Decision Index、JevAlt-Bench 等），以类型化的 choice、noul 和 score 问题提问，并生成带概率指标的排行榜。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · valen-team · `Py` · `choice` · `noul` · `score` · 调用点 [`jevalkit/models/jev.py`](https://github.com/valen-team/jevalkit/blob/HEAD/jevalkit/models/jev.py)，2026-11-08 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[JevAlt](https://github.com/mertkayacs/jevalt)** — 面向英语、土耳其语和德语的开源 4B 决策模型（Deem-4B、Karar-4B、Wähler-4B），在 CPU 上约占 3 GB 内存，提供 Jev 的 POST /v1/systemone 请求格式，支持 choice、score 和 noul 问题，另有可选的 reasoning 和 abstain 字段。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · mertkayacs · `Py` · 引用文件 [`src/jevalt/server.py`](https://github.com/mertkayacs/jevalt/blob/HEAD/src/jevalt/server.py)，2026-11-10 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[JevBench](https://github.com/JevBench/jevbench)** — 面向类型化决策模型的蜕变一致性基准：把 50 条概率与选择规律（一个问题与其否定的概率之和为一、去掉一个选项后其余选项的比例不变等）固化为覆盖 noul、choice 和 score 的 12,000 个测试，经 POST /v1/systemone 在 21 个开源模型上运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · JevBench · `Py` · 引用文件 [`src/jevbench/backends.py`](https://github.com/JevBench/jevbench/blob/HEAD/src/jevbench/backends.py)，2026-12-03 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jevcore](https://github.com/PerryLink/jevcore)** — 为 DeepSeek Harness、其他 MCP 宿主和原生 Node 提供 Jev：核心库负责 noul、choice 和 score 调用，DSH 插件与 MCP 服务器提供同样的三个 Jev 工具和两个需手动开启的闸门。在配置真实的服务方之前不会发出任何数据，启动日志会写明将把什么发往哪里。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · perrylink · `TS` · 调用点 [`packages/cli/src/runtime.ts`](https://github.com/PerryLink/jevcore/blob/HEAD/packages/cli/src/runtime.ts)，2026-09-24 阅读</sub>

- **[JevEmbed](https://github.com/HITsz-TMG/JevEmbed)** — 把嵌入模型变成 choice、score、noul 作答器的工具包：包括数据合成、微调、/v1/systemone 服务器、基准测试模块和演示场。已在 Hugging Face 发布微调后的 Qwen3-Embedding 与 KaLM 模型，以及含 167 万道题的数据集。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · hitsz-tmg · `Py` · 引用文件 [`src/jevembed/server.py`](https://github.com/HITsz-TMG/JevEmbed/blob/HEAD/src/jevembed/server.py)，2026-10-24 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jeview](https://github.com/andududu/jeview)** — 非官方的本地可视化工具：实时查看你的代码发出的每一次 Jev 调用。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · andududu · `JS` · 调用点 [`jeview.ts`](https://github.com/andududu/jeview/blob/HEAD/jeview.ts)，2026-09-22 阅读</sub>

- **[jevify](https://github.com/altryne/jevify)** — 一个 agent 技能：发现适合用 Jev 的场景、设计类型化问题，并从近期社区实验中学习。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · altryne · `Py` · 调用点 [`scripts/jev_client.py`](https://github.com/altryne/jevify/blob/HEAD/scripts/jev_client.py)，2026-09-22 阅读</sub>

- **[jevify](https://github.com/fidecastro/jevify)** — 把任意 LLM 以类 Jev 端点形式提供服务的极简方案。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · fidecastro · `Py` · 引用文件 [`jevify/api/app.py`](https://github.com/fidecastro/jevify/blob/HEAD/jevify/api/app.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jevmlx](https://github.com/bnsd55/jevmlx)** — 一个面向 Apple Silicon 的本地类型化决策引擎：在开源模型（默认 Qwen2.5-7B）上用一次 MLX 前向计算的 logits 为每个字段的每个可选项打分；其服务端也回答 Jev 的 POST /v1/systemone 请求，并附 TypeScript 客户端。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · bnsd55 · `Py` · 引用文件 [`jevmlx/serve.py`](https://github.com/bnsd55/jevmlx/blob/HEAD/jevmlx/serve.py)，2026-12-04 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[jevper](https://github.com/zhulinchng/jevper)** — 形似 Jev（TypeSafe System One）的分类封装，基于类 OpenAI 客户端：给出概率与置信度，而不是文本。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · zhulinchng · `Py` · 引用文件 [`src/jevper/types.py`](https://github.com/zhulinchng/jevper/blob/HEAD/src/jevper/types.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jevthoven](https://github.com/cocktailpeanut/jevthoven)** — 由 Jev 驱动的 AI 音乐（MIDI）生成器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · cocktailpeanut · `TS` · 调用点 [`app/scripts/live-smoke.mjs`](https://github.com/cocktailpeanut/jevthoven/blob/HEAD/app/scripts/live-smoke.mjs)，2026-09-22 阅读</sub>

- **[jevvy](https://github.com/PanAchy/jevvy)** — 给编程智能体的 Jev 插件集。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · panachy · `TS` · 调用点 [`packages/core/src/typesafe.ts`](https://github.com/PanAchy/jevvy/blob/HEAD/packages/core/src/typesafe.ts)，2026-09-22 阅读</sub>

- **[Jeyzma](https://github.com/hybridgroup/jeyzma)** — 完全在浏览器里运行开源 System One 决策模型：用 TinyGo 编译成 WebAssembly 的 Go 代码通过 yzma 的 exp/decide 包运行 llama.cpp，使用 WebGPU 或 CPU，以概率回答 noul、choice 和 score 问题，并接受 TypeSafe 的 /v1/systemone 请求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · hybridgroup · `Go` · 引用文件 [`main.go`](https://github.com/hybridgroup/jeyzma/blob/HEAD/main.go)，2026-11-06 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jpp](https://github.com/Towow-ai/jpp)** — J++：一门实验性语言，拥有独立源码和 Rust 运行时，可以组合问题与方法。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · towow-ai · `Rs` · 调用点 [`src/foundation/clients/eye_client.py`](https://github.com/Towow-ai/jpp/blob/HEAD/src/foundation/clients/eye_client.py)，2026-09-24 阅读</sub>

- **[judgy](https://github.com/feuersteiner/judgy)** — 一套零依赖的 TypeScript 决策模型工具函数，类似回调是一句话的 Lodash：通过就每个元素询问 Jev，对列表执行 filter、some、every、find、rank、tag 和 match，可附带文本、图片、视频或 PDF 上下文。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · feuersteiner · `TS` · 调用点 [`src/providers/systemone/index.ts`](https://github.com/feuersteiner/judgy/blob/HEAD/src/providers/systemone/index.ts)，2026-12-18 模型阅读</sub>

- **[kojev](https://github.com/ItisNoMatter/kojev)** — Jev 的 Kotlin 多平台客户端：返回你自己的枚举／密封类型，而不是字符串。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · itisnomatter · `Kt` · 调用点 [`src/commonTest/kotlin/io/github/itisnomatter/kojev/JevClientTest.kt`](https://github.com/ItisNoMatter/kojev/blob/HEAD/src/commonTest/kotlin/io/github/itisnomatter/kojev/JevClientTest.kt)，2026-09-22 阅读</sub>

- **[Laya on Bun](https://github.com/ali-master/usejev)** — 借助 Bun 和原生 ONNX 推理在本地运行开源决策模型 Laya，并提供 TypeSafe 的 /v1/systemone API，因此官方 @typesafe-ai/sdk 只需更换 base URL 即可使用。附带英语和波斯语的试玩页，含 16 个演示；Python 只在导出模型时用一次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · ali-master · `TS` · 引用文件 [`apps/server/src/app.ts`](https://github.com/ali-master/usejev/blob/HEAD/apps/server/src/app.ts)，2026-11-03 模型阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[laya-jev-lab](https://github.com/yibie/laya-jev-lab)** — 类型化决策模型的独立实测：Jev 对比开源权重的 Laya。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · yibie · `Py` · 调用点 [`cascade/run2-jev.mjs`](https://github.com/yibie/laya-jev-lab/blob/HEAD/cascade/run2-jev.mjs)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[laya-vs-jev-arena](https://github.com/PromptEngineer48/laya-vs-jev-arena)** — Laya（开源本地）对比 Jev（API）：两个模型比赛贪吃蛇。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · promptengineer48 · `JS` · 调用点 [`server.py`](https://github.com/PromptEngineer48/laya-vs-jev-arena/blob/HEAD/server.py)，2026-09-22 阅读</sub>

- **[learn-jev-end-to-end](https://github.com/harshithsunku/learn-jev-end-to-end)** — 端到端学习 Jev 的免费实践课程：用“快脑”（Jev）加“慢脑”（LLM）构建 13 个智能体用例，只需一个 OpenRouter key。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · harshithsunku · `Py` · 调用点 [`app.py`](https://github.com/harshithsunku/learn-jev-end-to-end/blob/HEAD/app.py)，2026-09-24 阅读</sub>

- **[legalforecastbench](https://github.com/johnhughes3/LegalForecastBench)** — LegalForecast-MTD 基准 alpha 版与官方评测流程。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · johnhughes3 · `Py` · 调用点 [`legalforecast/jev/execution.py`](https://github.com/johnhughes3/LegalForecastBench/blob/HEAD/legalforecast/jev/execution.py)，2026-09-22 阅读</sub>

- **[lev](https://github.com/Abhinavexists/lev)** — Interfaze 的开源 System One 模型（Qwen3.5-4B 加 LoRA）及 levbench 评测工具：一次前向计算即可从 logits 中读出是非题、choice 和 score 的答案，通过 /v1/systemone 为任何 TypeSafe 客户端提供服务。作者报告其在 13 个 S1Bench 子集上的宏平均准确率为 74.3%，同一评测工具下 Jev 为 76.1%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · Abhinavexists · `Py` · 引用文件 [`packages/lev/src/lev/server.py`](https://github.com/Abhinavexists/lev/blob/HEAD/packages/lev/src/lev/server.py)，2026-10-30 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[lev](https://github.com/franckverrot/lev)** — kev（Jared Palmer 的开源 Jev 式决策模型）的克隆版：把 Qwen 主干换成 LiquidAI 的 LFM2.5-350M，并训练了自己的 3.5 亿参数权重；它的服务端用一次前向计算回答 Jev 的 POST /v1/systemone 请求中的 noul、choice 和 score，还有一个逐层追踪请求的 x-ray 页面。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · franckverrot · `Py` · 引用文件 [`lev/serve.py`](https://github.com/franckverrot/lev/blob/HEAD/lev/serve.py)，2026-12-03 模型阅读 · ⚠ `并非 Jev 本身` `仅一次提交` `厂商自报数据`</sub>

- **[Lev (OpenLAIR)](https://github.com/OpenLAIR/lev)** — 把循环语言模型改造成类型化决策模型：指针头在每个循环步之后为每个选项给出概率，所以同一检查点能在多个深度作答；服务器接受 TypeSafe 的 /v1/systemone 请求格式。代码、三个检查点和数据集均已公开。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · OpenLAIR · `Py` · 引用文件 [`kev/api.py`](https://github.com/OpenLAIR/lev/blob/HEAD/kev/api.py)，2026-11-27 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[litjev](https://github.com/zhengxuyu/litjev)** — 把任意现成 LLM 变成一个 Jev 式的决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · zhengxuyu · `Py` · 引用文件 [`src/litjev/api.py`](https://github.com/zhengxuyu/litjev/blob/HEAD/src/litjev/api.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[llm-typesafe](https://github.com/simonw/llm-typesafe)** — 为 LLM 命令行工具访问 Jev 及其他 TypeSafe AI 模型的插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · simonw · `Py` · 调用点 [`llm_typesafe.py`](https://github.com/simonw/llm-typesafe/blob/HEAD/llm_typesafe.py)，2026-09-24 阅读</sub>

- **[loki](https://github.com/wundercorp/loki)** — 与你一同演进的智能体。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · wundercorp · `Py` · 调用点 [`agent/typesafe_client.py`](https://github.com/wundercorp/loki/blob/HEAD/agent/typesafe_client.py)，2026-09-22 阅读</sub>

- **[Mica](https://github.com/akivet/mica)** — Mica v0.5 4B 的 HTTP 服务器。Mica 是开源决策模型，通过 /v1/systemone 回答 noul、choice 和 score，并给出每个答案的概率，可在 INT8 CUDA 或 llama.cpp GGUF 上运行，还可设置弃权阈值来标出不确定的情况。作者报告打乱选项顺序后 97.3% 的答案保持不变。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · akivet · `Py` · 引用文件 [`mica/server.py`](https://github.com/akivet/mica/blob/HEAD/mica/server.py)，2026-10-30 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[MicroLLM](https://github.com/jmrenouard/MicroLLM)** — 一个小型 CPU 决策引擎（pip 包 micro-jev），在不到一毫秒内回答是非、单选、评分、多标签和工具安全检查，并给出校准概率；它提供 Jev 的 POST /v1/systemone 接口，把没把握的情况升级给大模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · jmrenouard · `Py` · 引用文件 [`src/microllm/server.py`](https://github.com/jmrenouard/MicroLLM/blob/HEAD/src/microllm/server.py)，2026-12-05 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[midscene-jev-runner](https://github.com/KiritoKing/midscene-jev-runner)** — 社区维护的 Midscene Test JEV 运行器集成。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · kiritoking · `TS` · 调用点 [`src/constants.ts`](https://github.com/KiritoKing/midscene-jev-runner/blob/HEAD/src/constants.ts)，2026-09-22 阅读</sub>

- **[notjev](https://github.com/9pings/notjev)** — 超快的类 Jev 服务器，与模型无关，可对接任何 OpenAI 兼容端点。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · 9pings · `JS` · 引用文件 [`bin/notjev.js`](https://github.com/9pings/notjev/blob/HEAD/bin/notjev.js)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[NotJev : Kev](https://github.com/arjun988/Kev)** — 自托管的 System One 决策引擎（TypeScript），通过 POST /v1/systemone 提供 choice、score 和 noul，底层用你自带的模型（Ollama、vLLM 或任何兼容 OpenAI 的服务）或内置的模拟后端，另有 SDK、命令行工具、MCP 服务器和试玩页面。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · arjun988 · `TS` · 引用文件 [`benchmarks/suites/openjev-heldout/run.ts`](https://github.com/arjun988/Kev/blob/HEAD/benchmarks/suites/openjev-heldout/run.ts)，2026-11-01 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Nouli](https://github.com/nouli-ai/nouli)** — 用于构建决策网络的终端应用、命令行工具和 Rust 库：把小决策串成大决策，每一步都是发给决策模型的 noul、choice 或 score 问题，并记录每一步。其设置可以连接 TypeSafe 的 jev-latest、经 OpenRouter 的 Jev、Cloudflare 的 Clef、Ollama 或 llama.cpp。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · nouli-ai · `Rs` · `choice` · `noul` · `score` · 调用点 [`nouli-cli/src/connect/recipes.rs`](https://github.com/nouli-ai/nouli/blob/HEAD/nouli-cli/src/connect/recipes.rs)，2026-11-12 模型阅读</sub>

- **[Ollajev](https://github.com/nvkudva/ollajev)** — 类似 Ollama 的开源决策模型运行器，从 Hugging Face 拉取模型（默认 Vega，另有 Clef 等），通过 POST /v1/systemone 提供服务，因此只需修改 base URL 即可使用 typesafe-sdk：支持 pull、list、run、serve、终端模型管理器和浏览器试玩页，并可输入图像、音频和视频。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · nvkudva · `Py` · 引用文件 [`src/ollajev/_vendor/kev/api.py`](https://github.com/nvkudva/ollajev/blob/HEAD/src/ollajev/_vendor/kev/api.py)，2026-11-02 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[open-spark-jev](https://github.com/abhishek085/open-spark-jev)** — 受 Jev 与 System One 启发、基于 Qwen3 的开源本地决策模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · abhishek085 · `Py` · 调用点 [`open_spark_jev/eval/speed_vs_generation.py`](https://github.com/abhishek085/open-spark-jev/blob/HEAD/open_spark_jev/eval/speed_vs_generation.py)，2026-09-22 阅读</sub>

- **[OpenDecider](https://github.com/manjunathshiva/opendecider)** — 开源的 System 1 决策模型（从 nano 到 large，以开源模型为教师蒸馏到 Qwen3 上），用校准过的概率回答 choice、score 和 noul，并通过可直接替换的 /v1/systemone 提供服务，Jev 客户端和 TypeSafe SDK 只需改基础 URL 即可使用。作者报告 small 得分 0.735，Jev 1.13 为 0.730。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · manjunathshiva · `Py` · 引用文件 [`opendecider/serve.py`](https://github.com/manjunathshiva/opendecider/blob/HEAD/opendecider/serve.py)，2026-10-31 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[OpenJev](https://github.com/GPT-AGI/OpenJev)** — 兼容 Jev 的 System 开源 Jev。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · gpt-agi · `Py` · 引用文件 [`src/openjev/core/primitives.py`](https://github.com/GPT-AGI/OpenJev/blob/HEAD/src/openjev/core/primitives.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[OpenJev](https://github.com/zhangcy122/OpenJev)** — OpenJev：TypeSafe Jev 的开源替代品。由开源模型驱动的带类型概率决策 API（Choice、Noul、Score）。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · zhangcy122 · `Py` · 引用文件 [`examples/benchmark_jev_vs_ollama.py`](https://github.com/zhangcy122/OpenJev/blob/HEAD/examples/benchmark_jev_vs_ollama.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[OpenJev (alanhuangyoo)](https://github.com/alanhuangyoo/OpenJev)** — 开源决策模型（OpenJev-1.7B、4B 和 8B；Python 包 wev-ai），通过本地的 POST /v1/systemone 提供服务，训练方法是在真实网站上蒸馏浏览器智能体的类型化请求。除了 choice、是非题和 score，它还能为浏览器智能体选择下一步操作和元素。作者报告 4B 版本在 153 个真实任务中完成 39 到 41 个。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · alanhuangyoo · `Py` · 引用文件 [`wev/serve.py`](https://github.com/alanhuangyoo/OpenJev/blob/HEAD/wev/serve.py)，2026-10-28 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[OpenJev-4B](https://github.com/ejhshen/OpenJev)** — 一个基于 Qwen3.5-4B 文本主干的 4B 开源决策模型：给定状态、问题和请求里定义的选项，它用与顺序无关的决策头为每个选项预测概率，经 SFT 和 REINFORCE 后训练；其运行时按 TypeSafe 的 /v1/systemone 格式提供 choice、noul 和 score。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · ejhshen · `Py` · 引用文件 [`src/openjev/api/typesafe.py`](https://github.com/ejhshen/OpenJev/blob/HEAD/src/openjev/api/typesafe.py)，2026-11-27 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[OpenJevSwift](https://github.com/algorythm-canada/openjevswift)** — OpenJev 决策服务的原生 Swift 移植：一个 openjev 程序即可在 Mac 上通过 OpenJev 的 /v1/systemone API 提供 MLX 上的 DiffusionGemma 26B-A4B 或 JevK5，或 Core ML 上的 Verdict 或 Laya；同一套库也能在 iPhone 或 Mac 应用内回答是非题、选择题和打分题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · algorythm-canada · `Swift` · 引用文件 [`Sources/OpenJevCore/Engine/SystemOneService.swift`](https://github.com/algorythm-canada/openjevswift/blob/HEAD/Sources/OpenJevCore/Engine/SystemOneService.swift)，2026-11-04 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[OpenSourceJev](https://github.com/sabeel111/OpenSourceJev)** — 把 LLM 变成类 Jev 系统。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · sabeel111 · `Py` · 引用文件 [`app/main.py`](https://github.com/sabeel111/OpenSourceJev/blob/HEAD/app/main.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[openthai-systemone](https://github.com/iapp-technology/openthai-systemone)** — OpenThai-SystemOne：开源的泰语加英语 System One 决策模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · iapp-technology · `Py` · 调用点 [`openthai_systemone/server.py`](https://github.com/iapp-technology/openthai-systemone/blob/HEAD/openthai_systemone/server.py)，2026-09-22 阅读</sub>

- **[openvons (open-Jev)](https://github.com/genai-craft/openvons)** — 一个决策层，让语言、视觉和语音模型以校准过的概率回答有限选项，并始终带一个“以上皆非”选项：其语言服务在冻结的大模型上加训练好的输出头，也回答 Jev 的 POST /v1/systemone 请求（是非题、选择题和评分题）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · genai-craft · `Py` · 引用文件 [`openvons/lm/api/server.py`](https://github.com/genai-craft/openvons/blob/HEAD/openvons/lm/api/server.py)，2026-12-05 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[pijev](https://github.com/TypeLLM/pijev)** — 对 Jev 在不同选项顺序下的回答取平均——所有排列在一次请求中完成——并保证 Brier 分数与对数损失不劣于这些排列的平均水平。只需改一行 import。 <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · typellm · `Py` · 调用点 [`pijev/__init__.py`](https://github.com/TypeLLM/pijev/blob/HEAD/pijev/__init__.py)，2026-09-24 阅读</sub>

- **[PlayJev](https://github.com/OmniJev/PlayJev)** — 一个经微调、能直接从原始像素玩十款浏览器游戏的 Qwen3.5-0.8B 模型：其服务端接受 Jev 的 POST /v1/systemone 请求，state 中是游戏画面，另有一道针对可选操作的选择题，一次前向计算作答，在 H200 上约 43 毫秒。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · OmniJev · `Py` · 引用文件 [`playjev/serve.py`](https://github.com/OmniJev/PlayJev/blob/HEAD/playjev/serve.py)，2026-12-04 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[ProbabilityBench](https://github.com/ishida-lab/probabilitybench)** — 把模型报告的概率与精确真值对比的基准测试：在模拟的文本世界（同行评审、隐蔽传输、信用风险）中，正面结果的概率是已知的。其示例通过 OpenRouter 向 Jev 1.13 和其他决策模型提出是非题，并按 KL 散度与成本评分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · ishida-lab · `Py` · `noul` · 调用点 [`examples/decision_models.py`](https://github.com/ishida-lab/probabilitybench/blob/HEAD/examples/decision_models.py)，2026-11-04 模型阅读 · ⚠ `仅一次提交`</sub>

- **[refgarden](https://github.com/AlbionaHoti/refgarden)** — 面向创作者的空间参考浏览器：本地 Jev 查询选择、元数据高亮与带来源链接的合集。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · albionahoti · `TS` · 引用文件 [`src/jev-connection.ts`](https://github.com/AlbionaHoti/refgarden/blob/HEAD/src/jev-connection.ts)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[ruby_decision_model](https://github.com/obie/ruby_decision_model)** — 面向 Jev 这类决策模型的 Ruby 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · obie · `Rb` · 调用点 [`lib/ruby_decision_model/providers/typesafe.rb`](https://github.com/obie/ruby_decision_model/blob/HEAD/lib/ruby_decision_model/providers/typesafe.rb)，2026-09-22 阅读</sub>

- **[ruby_llm-typesafe](https://github.com/kieranklaassen/ruby_llm-typesafe)** — 给某个 Ruby LLM 库做的结构化输出 provider。
  <sub>`平台集成` · ★10+ · kieranklaassen · `Rb` · 调用点 [`lib/ruby_llm/providers/typesafe.rb`](https://github.com/kieranklaassen/ruby_llm-typesafe/blob/HEAD/lib/ruby_llm/providers/typesafe.rb)，2026-09-22 阅读</sub>

- **[ruling](https://github.com/bradAGI/ruling)** — 由本地模型给出带类型、经校准的决策，不生成文本。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · bradagi · `Py` · 引用文件 [`ruling/against.py`](https://github.com/bradAGI/ruling/blob/HEAD/ruling/against.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身` `宣称未核实`</sub>

- **[S1MB (System One Mosaic Benchmark)](https://github.com/hotchpotch/S1MB)** — 基准测试：让各家 System One 决策模型（包括 Jev）用 choice、noul、score 问题跑同样的 100 多项英文、日文和视觉任务，并有公开排行榜。它的 TypeSafe 适配器把每条用例发到 Jev 的 /v1/systemone；其他适配器覆盖开源和托管的竞品。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · hotchpotch · `Py` · `choice` · `noul` · `score` · 调用点 [`evaluator/src/s1mb/adapters/typesafe.py`](https://github.com/hotchpotch/S1MB/blob/HEAD/evaluator/src/s1mb/adapters/typesafe.py)，2026-11-13 模型阅读</sub>

- **[scala-jev-sdk](https://github.com/ticofab/scala-jev-sdk)** — 一个不绑定特定 effect 系统的 Scala 3 版 Jev 客户端：通过任意 sttp 后端（Future、阻塞调用、cats-effect、ZIO、Monix 或 Pekko）把关于某段 state 的是非题、选择题、评分题和 box 题发送到 TypeSafe 的 System One API，返回带类型的答案并支持重试。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · ticofab · `Scala` · `noul` · `choice` · `score` · 调用点 [`core/src/main/scala/io/github/ticofab/jev/JevClient.scala`](https://github.com/ticofab/scala-jev-sdk/blob/HEAD/core/src/main/scala/io/github/ticofab/jev/JevClient.scala)，2026-12-05 模型阅读</sub>

- **[SelfJev](https://github.com/jwuthri-cloud/selfjev)** — 自托管的决策服务：它自己的 4B 视觉模型（selfjev-4b-vision）在你的 GPU 上运行，以 Jev 的请求和回答格式在 /v1/systemone、/api/alpha/decisions 和 /v1/decisions 提供服务，Jev 客户端无需改模型名。它另加了用于多选题的 multi 类型，并提供 Python SDK。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · jwuthri-cloud · `Py` · 引用文件 [`src/selfjev/server/app.py`](https://github.com/jwuthri-cloud/selfjev/blob/HEAD/src/selfjev/server/app.py)，2026-11-06 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[snap](https://github.com/emnlmn/snap)** — 从非结构化状态得到类型化决策：一次前向传播、零生成文本。本地、确定性、兼容 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · emnlmn · `Rs` · 引用文件 [`src/api.rs`](https://github.com/emnlmn/snap/blob/HEAD/src/api.rs)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[snapjudge](https://github.com/Micha0827/snapjudge)** — 在 Apple Silicon 上用本地 Qwen 模型给出带类型的决策（choice / score / 是非），概率直接来自模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · micha0827 · `Py` · 引用文件 [`eval/extern/typesafe_public.py`](https://github.com/Micha0827/snapjudge/blob/HEAD/eval/extern/typesafe_public.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[sokudan](https://github.com/hiroki-abe-58/sokudan)** — 一个日语 System One 决策模型，基于 ModernBERT（314.6M 参数，可在 CPU 上运行），从决策头直接读出带概率的类型化答案，并通过兼容 /v1/systemone 的端点提供服务，Jev 客户端可以直接指向它。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · hiroki-abe-58 · `Py` · 引用文件 [`sokudan/serve/app.py`](https://github.com/hiroki-abe-58/sokudan/blob/HEAD/sokudan/serve/app.py)，2026-12-11 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[solar-mini4-jev](https://github.com/hunkim/solar-mini4-jev)** — 一个即插即用的封装：让 Upstage 的 Solar 模型以 Jev System One 的 API 形状对外提供服务——noul、choice、score 使用相同的 schema，并提供自带 key 的托管端点。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · hunkim · `Py` · 引用文件 [`jev_ref.py`](https://github.com/hunkim/solar-mini4-jev/blob/HEAD/jev_ref.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[soupbase](https://github.com/spoonnotfound/soupbase)** — Jev 版海龟汤。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · spoonnotfound · `TS` · 调用点 [`src/server/providers.ts`](https://github.com/spoonnotfound/soupbase/blob/HEAD/src/server/providers.ts)，2026-09-24 阅读</sub>

- **[SparkScore](https://github.com/Enntity/sparkscore)** — 一套打包方案：用 Atlas 引擎在一台 NVIDIA DGX Spark 上运行量化到 NVFP4 的开源决策模型 d3-ultra，对外提供 Jev 格式的接口并接受模型名 jev-latest；演示经 /v1/systemone 分派支持工单、识读照片。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · Enntity · `JS` · 引用文件 [`demo/app.js`](https://github.com/Enntity/sparkscore/blob/HEAD/demo/app.js)，2026-11-27 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[stefafafan/jev](https://github.com/stefafafan/jev)** — 非官方的 Jev Unix 命令行客户端，用 Go 编写：通过标准输入传入状态，每次调用提出一个是非题、选择题或打分题，以 JSON 返回完整答案，阈值交给 jq 等下游工具处理。可经由 TypeSafe、Cloudflare Workers AI 或 Vercel AI Gateway 调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · stefafafan · `Go` · `noul` · `choice` · `score` · 调用点 [`internal/provider/typesafe.go`](https://github.com/stefafafan/jev/blob/HEAD/internal/provider/typesafe.go)，2026-11-03 模型阅读</sub>

- **[Super Decider](https://github.com/Singularity-Compute/super-decider)** — 一个开放权重的扩散式决策模型，提供与 Jev 兼容的 API：vLLM 前面的服务器接受 Jev 的 /v1/systemone 请求体（noul、choice、score，另有 span 题），为每个选项给出概率，只在拿不准时先写一段简短思考。可自行部署，也可用其托管端点。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · Singularity-Compute · `Py` · 引用文件 [`runtime/structured_server.py`](https://github.com/Singularity-Compute/super-decider/blob/HEAD/runtime/structured_server.py)，2026-11-27 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[swift-jev](https://github.com/d-date/swift-jev)** — TypeSafe AI Jev 的 Swift 客户端：返回带类型的判断，而不是文本。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · d-date · `Swift` · 调用点 [`Sources/Jev/Transport.swift`](https://github.com/d-date/swift-jev/blob/HEAD/Sources/Jev/Transport.swift)，2026-09-24 阅读</sub>

- **[swift-typesafe](https://github.com/ainame/swift-typesafe)** — 非官方 Swift SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · ainame · `Swift` · 调用点 [`Sources/TypeSafe/TypeSafeClient.swift`](https://github.com/ainame/swift-typesafe/blob/HEAD/Sources/TypeSafe/TypeSafeClient.swift)，2026-09-22 阅读</sub>

- **[SwiftJev](https://github.com/soundblaster/swiftjev)** — 把 Jev 作为 DecisionBackend 接入 SwiftDecision 的 Swift 包：它向 TypeSafe 托管的 System One API 发送类型化的 noul、choice 和 score 提示，并按选项顺序返回经过校验的概率分布，最终选哪个由 SwiftDecision 自己的接受策略决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · soundblaster · `Swift` · `noul` · `choice` · `score` · 调用点 [`Sources/SwiftJev/JevDecisionBackend.swift`](https://github.com/soundblaster/swiftjev/blob/HEAD/Sources/SwiftJev/JevDecisionBackend.swift)，2026-11-08 模型阅读</sub>

- **[sys1](https://github.com/alvarobartt/sys1)** — 用 Rust 编写、兼容 System One 的 API，面向 Laya 等开放决策模型。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · alvarobartt · `Rs` · 引用文件 [`src/api.rs`](https://github.com/alvarobartt/sys1/blob/HEAD/src/api.rs)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[system-one](https://github.com/iamaamir/system-one)** — 面向 TypeScript 与 Pi 的、与提供方无关的 System One 运行时。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · iamaamir · `TS` · 调用点 [`pi-system-one/src/tool.ts`](https://github.com/iamaamir/system-one/blob/HEAD/pi-system-one/src/tool.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[SystemOne Client](https://github.com/schainks/system_one_client)** — 面向 System One 决策模型的 Elixir 客户端：返回带完整概率分布的类型化答案（choice 取前 k 个、noul 设阈值、score 按等级切分），支持 TypeSafe 的 Jev、OpenRouter 的 decisions 端点，以及并非 Jev 的模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · schainks · `Ex` · `noul` · `choice` · `score` · 调用点 [`lib/system_one_client/provider.ex`](https://github.com/schainks/system_one_client/blob/HEAD/lib/system_one_client/provider.ex)，2026-11-08 模型阅读</sub>

- **[this-that-model](https://github.com/flock-io/this-that-model)** — FLock.io 与牛津大学推出的 19 亿参数类型化决策模型，一次前向计算即返回选项序号和概率（31.4 毫秒）；其服务端也回答 Jev 的 POST /v1/systemone 请求，该模型在 FLock API 上可免费使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · flock-io · `Py` · 引用文件 [`thisthat/server.py`](https://github.com/flock-io/this-that-model/blob/HEAD/thisthat/server.py)，2026-12-04 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[tinyjev](https://github.com/ankit-aglawe/tinyjev)** — 一个微型类 Jev 模型：一次前向传播回答 Choice、Score 与 Noul 问题并返回校准概率。支持 MLX 或 PyTorch，完全离线，兼容 System One 接口。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · ankit-aglawe · `Py` · 引用文件 [`tinyjev/cli.py`](https://github.com/ankit-aglawe/tinyjev/blob/HEAD/tinyjev/cli.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[train-jev](https://github.com/shibing624/train-jev)** — 训练并部署自己的 Jev 式决策模型：以 Qwen3.5 和 Qwen3.8 为底座，加 LoRA 和决策头，蒸馏 Jev 1.13 的输出，并通过兼容 /v1/systemone 的服务回答是非题、选择题和打分题，也支持图片。4B 和 27B 适配器已发布在 Hugging Face。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · shibing624 · `Py` · 引用文件 [`trainjev/serve.py`](https://github.com/shibing624/train-jev/blob/HEAD/trainjev/serve.py)，2026-11-03 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[typesafe](https://github.com/krzyzanowskim/TypeSafe)** — Swift 版 TypeSafe SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · krzyzanowskim · `Swift` · 调用点 [`Sources/TypeSafe/TypeSafeClient.swift`](https://github.com/krzyzanowskim/TypeSafe/blob/HEAD/Sources/TypeSafe/TypeSafeClient.swift)，2026-09-22 阅读</sub>

- **[typesafe-ai](https://github.com/Twister915/typesafe-ai)** — Rust 的类型化客户端，含异步与阻塞后端，以及可观测的重试。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · twister915 · `Rs` · 调用点 [`examples/tsg/main.rs`](https://github.com/Twister915/typesafe-ai/blob/HEAD/examples/tsg/main.rs)，2026-09-22 阅读</sub>

- **[typesafe-ai-benchmark](https://github.com/iammrduncan/inference-benchmarks)** — 一个模仿其结构化输出形状的网关，用于与之对比测试。
  <sub>`基准测试` · ★10+ · iammrduncan · `TS` · 调用点 [`packages/decisions/src/jev.ts`](https://github.com/iammrduncan/inference-benchmarks/blob/HEAD/packages/decisions/src/jev.ts)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[typesafe-playground](https://github.com/TypeSafeAI/typesafe-playground)** — 社区版 TypeSafe AI 演练场：110 个用例、游戏、两难问题和模型挑战，可编辑提示、做 A/B 对比，并适配移动端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · typesafeai · `TS` · 调用点 [`lib/callJev.ts`](https://github.com/TypeSafeAI/typesafe-playground/blob/HEAD/lib/callJev.ts)，2026-09-24 阅读</sub>

- **[typesafe-sdk-go](https://github.com/atharvamhaske/typesafe-sdk-go)** — TypeSafe AI 的非官方 Go SDK，与 TypeSafe AI 无关、未获其背书，是为了填补空缺而做的业余项目。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · atharvamhaske · `Go` · 调用点 [`typesafe.go`](https://github.com/atharvamhaske/typesafe-sdk-go/blob/HEAD/typesafe.go)，2026-09-24 阅读</sub>

- **[typesafe-sdk-java](https://github.com/Premo-Cloud/typesafe-sdk-java)** — 社区维护的 Java 客户端（非官方）。 <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · premo-cloud · `Java` · 调用点 [`typesafe-sdk/src/main/java/io/github/premocloud/typesafe/TypeSafeClient.java`](https://github.com/Premo-Cloud/typesafe-sdk-java/blob/HEAD/typesafe-sdk/src/main/java/io/github/premocloud/typesafe/TypeSafeClient.java)，2026-09-22 阅读</sub>

- **[typesafeai-dotnet-sdk](https://github.com/saibimajdi/typesafeai-dotnet-sdk)** — 社区维护的 .NET SDK，支持 noul、choice、score 三种类型化问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · saibimajdi · `C#` · 调用点 [`examples/TypeSafe.BureauOfBadIdeas/Program.cs`](https://github.com/saibimajdi/typesafeai-dotnet-sdk/blob/HEAD/examples/TypeSafe.BureauOfBadIdeas/Program.cs)，2026-09-22 阅读</sub>

- **[Vev](https://github.com/Xiaooolong/vev)** — 开源决策模型（vev-4b 和 vev-9b，基于 Qwen3.5 微调），通过 POST /v1/systemone 提供服务，并且能看图：针对文本、JSON 或截图回答是非题、选择题和分级题，在你自己的 GPU 上约 40 毫秒为每个答案给出概率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · Xiaooolong · `Py` · 引用文件 [`conformance/conftest.py`](https://github.com/Xiaooolong/vev/blob/HEAD/conformance/conftest.py)，2026-11-01 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Visual Jev](https://github.com/guanxuyu-sv/Visual-Jev)** — 一个视觉决策模型，是 Qwen3-VL-4B 上的 LoRA：它接受 Jev 的请求格式（一段 state 和若干具名选择题）外加一张图片，只编码一次图片和上下文，返回每道题各选项的概率；其基准测试把同样的问题也发给 TypeSafe 的 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · guanxuyu-sv · `Py` · 引用文件 [`code/examples/quickstart.py`](https://github.com/guanxuyu-sv/Visual-Jev/blob/HEAD/code/examples/quickstart.py)，2026-12-04 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[WaterSheep](https://github.com/SamratDuttaOfficial/WaterSheep)** — 开源的 Jev 替代方案（Apache-2.0）：基于 ModernBERT 微调的模型，在本地通过 POST /v1/systemone 提供服务，回答 noul、choice、score 以及多标签问题，并为每个选项给出概率。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · SamratDuttaOfficial · `Py` · 引用文件 [`watersheep/cli.py`](https://github.com/SamratDuttaOfficial/WaterSheep/blob/HEAD/watersheep/cli.py)，2026-10-03 阅读 · ⚠ `并非 Jev 本身` `作者自荐`</sub>

- **[werr](https://github.com/pCwOrM/werr)** — 零记忆的 System-1 决策引擎，与 TypeSafe Jev 协议兼容的运行时，由“曼德博波动力学”驱动。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · pcworm · `Py` · 引用文件 [`werr/server.py`](https://github.com/pCwOrM/werr/blob/HEAD/werr/server.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[what-the-jev?!](https://github.com/keta1930/what-the-jev)** — 一个实验框架和展示站点：大规模地用 Jev 跑各种任务，从知识截止时间探测到论文阅读、伦理困境和提示注入检测，并在中英双语网站上公布回答和结论。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · keta1930 · `Py` · `choice` · `noul` · `score` · 调用点 [`src/decision_models/runner.py`](https://github.com/keta1930/what-the-jev/blob/HEAD/src/decision_models/runner.py)，2026-12-18 模型阅读</sub>

- **[/v1/decisions and /v1/systemone on LiteLLM](https://docs.litellm.ai/docs/decisions)** — LiteLLM 代理为决策模型（包括 Jev）提供的路由：POST /v1/systemone 接受 Jev 自己的请求并按其结构作答；POST /v1/decisions 使用 OpenAI 的 Decisions 格式，是非题在那里叫 predicate。客户端使用 LiteLLM 的密钥，每次请求的成本都会被记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · `sh`</sub>

- **[@adaptive-ds/jev](https://github.com/david1gp/jev)** — 一个基于 Result 的 TypeScript 客户端和命令行工具，支持 Jev、Cloudflare Clef 和 OpenAI Decisions：发送文本或结构化状态以及具名的选择、打分和是非问题，得到经校验的类型化答案、概率和 token 用量，而不会抛出错误。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · david1gp · `TS` · 调用点 [`src/system/systemOneClientCreate.ts`](https://github.com/david1gp/jev/blob/HEAD/src/system/systemOneClientCreate.ts)，2026-12-30 模型阅读</sub>

- **[@ai-sdk/typesafe-ai provider](https://ai-sdk.dev/providers/ai-sdk-providers/typesafe-ai)** — 直连 TypeSafe 的 AI SDK provider 包，示例覆盖三种问题类型以及嵌套的 criteria 写法。
  <sub>`SDK` · `TS` · `JS` · `choice` · `score` · `noul`</sub>

- **[adk-go-typesafe](https://github.com/craigh33/adk-go-typesafe)** — 面向 Google Agent Development Kit（adk-go）的 TypeSafe System One Go 集成：提供支持 choice、score、noul 和图片定位框问题的类型化 HTTP 客户端、一个 ADK 函数工具、一个分类与路由智能体、评估回调和动态上下文过滤。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · craigh33 · `Go` · `choice` · `score` · `noul` · 调用点 [`typesafe/client.go`](https://github.com/craigh33/adk-go-typesafe/blob/HEAD/typesafe/client.go)，2026-11-22 模型阅读</sub>

- **[Agent Decision Lab](https://github.com/Sandeep-BA/agent-decision-lab)** — 100 个可运行的 Java 示例，覆盖有界的审查和路由任务，共用一个护栏运行时，附合成样例和架构文章系列；可选的适配器把每个示例的决策作为选择题、在其允许的选项中交给 Jev 回答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · Sandeep-BA · `Java` · `choice` · 调用点 [`src/main/java/com/belgavi/agents/JevClient.java`](https://github.com/Sandeep-BA/agent-decision-lab/blob/HEAD/src/main/java/com/belgavi/agents/JevClient.java)，2026-12-23 模型阅读</sub>

- **[antigravity-mcp-semantic-search-with-typesafeai](https://github.com/greenyamao/Antigravity-mcp-semantic-search-with-TypeSafeAi)** — 给 AI 编程助手的快速语义代码搜索与 diff 合理性审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · greenyamao · `Py` · 调用点 [`mcp_server.py`](https://github.com/greenyamao/Antigravity-mcp-semantic-search-with-TypeSafeAi/blob/HEAD/mcp_server.py)，2026-09-22 阅读</sub>

- **[askif](https://github.com/asakaxgit/askif)** — 一个在代码中做类型化决策的 TypeScript 工具包，提供 ask.if、ask.switch 和 ask.score：与提供方无关的核心包含链式逻辑、后端契约和测试用的模拟后端，另有开箱即用的 @askif/jev 包，用 TypeSafe 的 Jev 作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · asakaxgit · `TS` · 调用点 [`packages/jev/src/index.ts`](https://github.com/asakaxgit/askif/blob/HEAD/packages/jev/src/index.ts)，2026-12-28 模型阅读</sub>

- **[audio-jevlike](https://github.com/alperiox/audio-jevlike)** — Prosodia：原生面向音频、形似 Jev 的决策模型——直接从语音给出校准的类型化决策，无需语音识别。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · alperiox · `Py` · 引用文件 [`space/prosodia/evaluation/baselines.py`](https://github.com/alperiox/audio-jevlike/blob/HEAD/space/prosodia/evaluation/baselines.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[Awesome Jev Apps](https://github.com/justmalhar/awesome-jev-apps)** — 一百个使用 Jev 的可运行小应用，涵盖收件箱分拣、信息流排序以及金融和开发者工具等：每个应用针对自己的 state 向 Jev 提是非题、选择题和评分题，通过一个共享的提供方连接 TypeSafe API、OpenRouter 或 Vercel AI Gateway。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · justmalhar · `Py` · `noul` · `choice` · `score` · 调用点 [`_shared/jev_provider.py`](https://github.com/justmalhar/awesome-jev-apps/blob/HEAD/_shared/jev_provider.py)，2026-12-06 模型阅读</sub>

- **[awesome-ai-quant](https://github.com/vicfei/awesome-ai-quant)** — AI 工程师进量化金融的阅读地图：交易 Agent、LLM 因子挖掘、市场中的决策模型、表格基础模型——每条标注 AI 视角注释。
  <sub>`教程` · vicfei · `Py` · ⚠ `作者自荐`</sub>

- **[awesome-jev-use-cases](https://github.com/SeeAPI/awesome-jev-use-cases)** — 浏览基于 TypeSafe AI Jev 构建的真实用例与项目：内容审核、AI 智能体、模型路由等。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · seeapi · `Py` · 调用点 [`recipes/model-routing/run.py`](https://github.com/SeeAPI/awesome-jev-use-cases/blob/HEAD/recipes/model-routing/run.py)，2026-09-24 阅读</sub>

- **[Bongard](https://github.com/agentbull/bongard)** — 并非 Jev：开源模型 bongard-mini，用判断、语义关系和行动结果训练，对一个情境只读一遍，为每个问题给出概率分布，可处理文本或图像；其 HTTP 服务按 Jev 的 POST /v1/systemone 线格式作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · agentbull · `Py` · 引用文件 [`bongard/server.py`](https://github.com/agentbull/bongard/blob/HEAD/bongard/server.py)，2026-11-19 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Build Your Own JEV Locally: Run a 100% Private AI Agent on Your Machine](https://medium.com/coding-nexus/build-your-own-jev-locally-run-a-100-private-ai-agent-on-your-machine-bb98126d394a)** — 标题误导：它并没有在跑 Jev，而是用开源 LLM 加受约束的 next-token 打分，自己搭一个 Jev-like 决策引擎。
  <sub>`Jev 替代实现` · DataScience Nexus · `Py` · ⚠ `并非 Jev 本身` `代码未实测` `付费墙`</sub>

- **[can-jev-bayes](https://github.com/TomRichner/can-jev-bayes)** — Jev 会贝叶斯吗？把 TypeSafe AI 的 Jev 与贝叶斯最优策略对比，并测试它能否有效使用贝叶斯推理。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · tomrichner · `Py` · 调用点 [`src/jevbandits/client.py`](https://github.com/TomRichner/can-jev-bayes/blob/HEAD/src/jevbandits/client.py)，2026-09-24 阅读</sub>

- **[cap-decisions](https://github.com/hendrik77/cap-decisions)** — 一个为 SAP CAP Node.js 应用添加内部决策服务的插件：通过任何支持 Jev 协议的端点，针对一段文本或 JSON 状态评估选择、打分和是非问题，并内置 TypeSafe 的 Jev 预设。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · hendrik77 · `TS` · 调用点 [`package.json`](https://github.com/hendrik77/cap-decisions/blob/HEAD/package.json)，2026-12-23 模型阅读</sub>

- **[chat2jev](https://github.com/Chandler-Sun/chat2jev)** — 把传统的 chat completion API 请求转换为 TypeSafe Jev API 请求。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · chandler-sun · `TS` · 调用点 [`src/lib/typesafe.ts`](https://github.com/Chandler-Sun/chat2jev/blob/HEAD/src/lib/typesafe.ts)，2026-09-24 阅读</sub>

- **[CMaintz.Jev.Client (.NET)](https://github.com/CMaintz/jev-dotnet)** — 一个小巧、无依赖的 .NET 版 Jev 客户端：把一段 state 和类型化的选择题、评分题、是非题发送到 TypeSafe 的 System One API，返回带置信度的类型化答案，让代码对把握大的答案直接行动，其余的再升级处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · CMaintz · `C#` · `choice` · `score` · `noul` · 调用点 [`src/Jev.Client/JevClient.cs`](https://github.com/CMaintz/jev-dotnet/blob/HEAD/src/Jev.Client/JevClient.cs)，2026-12-07 模型阅读</sub>

- **[CogJev](https://github.com/dengzhe-hou/CogJev)** — 在 24 个经典认知实验上评测决策模型。Jev 1.14 逐试次作答，选择题用 choice，概率报告用 noul，与四个开源决策模型、三个语言模型对照和均匀随机选择一起计分，把在任务中行动和预测人类选择分开评估。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · Dengzhe Hou · `Py` · `choice` · `noul` · 调用点 [`examples/templates/decision_api_choice.py`](https://github.com/dengzhe-hou/CogJev/blob/HEAD/examples/templates/decision_api_choice.py)，2026-11-20 模型阅读 · ⚠ `作者自荐`</sub>

- **[cu-Jev](https://github.com/dtunai/cu-Jev)** — cuda-Jev：原生 CUDA 的 Jev System One 决策推理引擎，提供 Jev 兼容 API、示例和可复现的基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · dtunai · `C` · 引用文件 [`python/cujev/systemone.py`](https://github.com/dtunai/cu-Jev/blob/HEAD/python/cujev/systemone.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[decido](https://github.com/yairshy/decido)** — 给 Python 的概率式决策：可用 Jev 也可自带 provider，配合 Playwright 抓取。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · yairshy · `Py` · 调用点 [`src/decido/providers/typesafe.py`](https://github.com/yairshy/decido/blob/HEAD/src/decido/providers/typesafe.py)，2026-09-22 阅读</sub>

- **[Decima](https://github.com/amyrmahdy/decima)** — 并非 Jev：在 CPU 上运行的小型本地判定模型，针对情境、问题和选项返回校准过的概率，架在 Jev 的 POST /v1/systemone 格式（以及 /v1/decisions）后面，官方 SDK 无需改动即可对接。预设涵盖分诊、智能体把关和提示注入检查。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · amyrmahdy · `Py` · 引用文件 [`decima/serve.py`](https://github.com/amyrmahdy/decima/blob/HEAD/decima/serve.py)，2026-11-22 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Decision Engine for PHP](https://github.com/swisnl/decisionengine)** — 一个带 Laravel 桥接的 PHP 库，用于在应用代码中做类型化决策：通过链式 API 针对一组应用状态提出选择题、评分题和是非题，默认发送给 TypeSafe API 上的 Jev，支持并行请求、重试和测试用的假实现。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · swisnl · `PHP` · `choice` · `score` · `noul` · 调用点 [`src/Engines/Jev/JevEngine.php`](https://github.com/swisnl/decisionengine/blob/HEAD/src/Engines/Jev/JevEngine.php)，2026-12-02 模型阅读</sub>

- **[Decision model demos](https://github.com/jimbobbennett/decision-models-talk)** — 为一场决策模型演讲准备的小型独立演示：向 Jev 发送状态和问题的基础用法、一个井字棋玩家、一个愤怒客户护栏，以及一个“是不是鸟”的图片检查。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · jimbobbennett · `JS` · `choice` · `score` · `noul` · 调用点 [`01-jev-basics/server.mjs`](https://github.com/jimbobbennett/decision-models-talk/blob/HEAD/01-jev-basics/server.mjs)，2027-01-01 模型阅读</sub>

- **[Decision Models Under Pressure](https://github.com/gazelle93/decision-models-under-pressure)** — 研究八个决策系统（包括 Jev）在同一个 choice 任务变难时的表现：候选列表增加到 128 个、选项顺序被打乱、错误答案越来越难分辨。它通过 OpenRouter 的 /v1/systemone 向 Jev 提交每条用例，并保留可续跑的成本账本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · gazelle93 · `Py` · `choice` · 调用点 [`harness/models/jev.py`](https://github.com/gazelle93/decision-models-under-pressure/blob/HEAD/harness/models/jev.py)，2026-11-15 模型阅读 · ⚠ `无许可证`</sub>

- **[decision-bench](https://github.com/Hanno-Labs/decision-bench)** — 面向基于文档的决策模型的开放基准运行框架。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · hanno-labs · `Py` · 调用点 [`src/decision_bench/models/jev_openrouter.py`](https://github.com/Hanno-Labs/decision-bench/blob/HEAD/src/decision_bench/models/jev_openrouter.py)，2026-09-24 阅读 · ⚠ `已归档`</sub>

- **[decision-circuits](https://github.com/Barneyjm/decision-circuits)** — 决策电路：向 System One 模型提出带类型的问题，拿回校准概率，关卡写在代码里。零依赖。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · barneyjm · `Py` · 调用点 [`examples/02_jev_backend.py`](https://github.com/Barneyjm/decision-circuits/blob/HEAD/examples/02_jev_backend.py)，2026-09-24 阅读</sub>

- **[decision-drift](https://github.com/bomliu/decision-drift)** — 一个开放、可复现的决策模型追踪器，覆盖 Jev、Cloudflare Clef、Perplexity Decider 等：OpenRouter 上的每个托管决策模型每天都跑同一套固定探针，报告超出各模型噪声底线的漂移、静默的快照替换，以及对选项顺序和改写措辞的敏感度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · bomliu · `TS` · 调用点 [`src/lib.ts`](https://github.com/bomliu/decision-drift/blob/HEAD/src/lib.ts)，2026-12-27 模型阅读</sub>

- **[decision-model-sdk-rust](https://github.com/zchee/decision-model-sdk-rust)** — System One API 的异步 Rust 客户端，移植自 typesafe-sdk-python 0.7.2：有类型的 choice、noul、score 问题，生成问题集的 derive 宏，HTTP/2；没有默认 base URL，调用方要自己写上 TypeSafe 的端点。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · zchee · `Rs` · `choice` · `noul` · `score` · 调用点 [`crates/sdk/src/client.rs`](https://github.com/zchee/decision-model-sdk-rust/blob/HEAD/crates/sdk/src/client.rs)，2026-11-14 模型阅读</sub>

- **[decision-toolkit](https://github.com/gia-uh/decision-toolkit)** — 一个本地优先的工具包：用 ONNX 在 CPU 上进程内运行开源权重决策模型，以每个选项的概率回答类型化的选择、是非和打分问题，可作为库、CLI 或以 Jev 的 /v1/systemone 请求格式提供服务的 REST 服务器使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · gia-uh · `Py` · `choice` · `noul` · `score` · 引用文件 [`src/decision_toolkit/server.py`](https://github.com/gia-uh/decision-toolkit/blob/HEAD/src/decision_toolkit/server.py)，2026-12-25 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[decisionkit](https://github.com/adityajha2005/decisionkit)** — 供智能体、脚本和 CI 做封闭式决策的 CLI、Claude Code 插件和 MCP 服务器，不绑定服务商：是或否、单选、按刻度打分或给候选排序；经由 Jev 时，每种都变成带概率作答的 noul、choice 或 score，有把握的答案直接执行，其余交给人。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · adityajha2005 · `TS` · `noul` · `choice` · `score` · 调用点 [`src/providers/jev.ts`](https://github.com/adityajha2005/decisionkit/blob/HEAD/src/providers/jev.ts)，2026-11-09 模型阅读</sub>

- **[DecisionKit (.NET)](https://github.com/iamjonatha/decisionkit-dotnet)** — 一个强类型、与提供方无关的 .NET 决策引擎：应用把一项决策建模为类型化的是非题、选择题和评分题，再交给可插拔的提供方执行，TypeSafe API 上的 Jev 是首个生产级提供方。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · iamjonatha · `C#` · `noul` · `choice` · `score` · 调用点 [`src/DecisionKit.Jev/Protocol/JevProtocol.cs`](https://github.com/iamjonatha/decisionkit-dotnet/blob/HEAD/src/DecisionKit.Jev/Protocol/JevProtocol.cs)，2026-12-09 模型阅读</sub>

- **[DecisionsDotNet](https://github.com/HillPhelmuth/DecisionsDotNet)** — 一个 .NET 10 SDK，用于在 C# 中提出是非、选择和打分问题，并依据校准后的概率进行分支；可直接调用 TypeSafe 的 Jev，或经 OpenRouter、OpenAI 和 Microsoft 的决策 API，支持依赖注入、批处理、有界重试和回退客户端。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · HillPhelmuth · `C#` · `choice` · `score` · `noul` · 调用点 [`DecisionsDotNet/TypeSafeDecisionsClient.cs`](https://github.com/HillPhelmuth/DecisionsDotNet/blob/HEAD/DecisionsDotNet/TypeSafeDecisionsClient.cs)，2026-12-26 模型阅读</sub>

- **[e-jev](https://github.com/edamlabs/e-jev)** — 一个按 Jev 请求格式自托管的服务，背后是一组可选的决策后端：默认从任意 vLLM 风格的大模型读取选项字母的 logprobs，也可使用其他开源决策模型或任意原生 /v1/systemone 服务，某个后端失败时依次换下一个。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · edamlabs · `Py` · 引用文件 [`src/e_jev/api/router/systemone.py`](https://github.com/edamlabs/e-jev/blob/HEAD/src/e_jev/api/router/systemone.py)，2026-12-06 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[el-jev](https://github.com/vijaycinn/el-jev)** — GitHub Copilot CLI 的 System-1 闸门：智能体开始工作前，由决策模型以 choice 回答意图和执行档位、以 noul 回答是否需要深入分析，再由工具调用前的钩子强制执行工具预算。它把 Jev 的 System One 格式请求发给 Azure AI Foundry 上微软的 md1 模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · vijaycinn · `Py` · 引用文件 [`eljev/engines/md1.py`](https://github.com/vijaycinn/el-jev/blob/HEAD/eljev/engines/md1.py)，2026-12-10 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[ex_typesafe_ai](https://github.com/iamtalha-arshad/ex_typesafe_ai)** — TypeSafe API 的非官方 Elixir 客户端，以 ex_typesafe_ai 发布在 Hex 上：构建 noul、choice 和 score 问题，与一个 state 一起发往 /v1/systemone，按原语分组返回带类型的回答结构体；重试时遵循 Retry-After，错误也有类型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · iamtalha-arshad · `Ex` · `noul` · `choice` · `score` · 调用点 [`lib/type_safe.ex`](https://github.com/iamtalha-arshad/ex_typesafe_ai/blob/HEAD/lib/type_safe.ex)，2026-11-19 模型阅读</sub>

- **[Falcon](https://github.com/nocoo/falcon)** — 原生 macOS 应用，代理并记录本机智能体对 Jev 的调用：各工具用各自的本地 key 调用 127.0.0.1 上的 POST /v1/systemone 或 MCP 工具 jev_decide，Falcon 直接或经你自己的 Cloudflare relay 转发给 TypeSafe，并保留七天的决策记录，供回看、加星和导出。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nocoo · `Swift` · `TS` · 调用点 [`Sources/FalconCore/Domain/Models.swift`](https://github.com/nocoo/falcon/blob/HEAD/Sources/FalconCore/Domain/Models.swift)，2026-12-10 模型阅读</sub>

- **[fuzzy-jev](https://github.com/dsaad68/fuzzy-jev)** — 面向 OpenRouter 决策模型的 Rust 客户端、命令行工具和 Python 包，默认使用 Jev：就文本或图片提出 choice、score 或 noul 问题，拿回概率。规则文件把这些概率当作模糊真值，用 AND、OR、NOT 和修饰词组合成决策。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · dsaad68 · `Rs` · `choice` · `score` · `noul` · 调用点 [`src/lib.rs`](https://github.com/dsaad68/fuzzy-jev/blob/HEAD/src/lib.rs)，2026-11-21 模型阅读</sub>

- **[go-discern](https://github.com/mrz1836/go-discern)** — 一个面向 System One API 的小型类型化 Go 决策层：它校验问题，发送到 TypeSafe API 上的 Jev 或 Cloudflare 的 Clef，并返回类型化结果，附带阈值和推荐策略。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · mrz1836 · `Go` · 调用点 [`jev/jev.go`](https://github.com/mrz1836/go-discern/blob/HEAD/jev/jev.go)，2026-12-08 模型阅读</sub>

- **[gojev](https://github.com/taigrr/gojev)** — 一个面向 System One 决策模型的 Go 工具集和命令行：类型化的是非题、选择题、评分题辅助函数把 state 和问题经 Vercel AI Gateway（命令行默认）或 TypeSafe API 发给 Jev，也可发给 Kev 或 Cloudflare 的 Clef；基于作者 fork 的 fantasy 和 catwalk 库。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · taigrr · `Go` · `noul` · `choice` · `score` · 调用点 [`cmd/gojev/main.go`](https://github.com/taigrr/gojev/blob/HEAD/cmd/gojev/main.go)，2026-12-01 模型阅读</sub>

- **[gut](https://github.com/Kungie/gut)** — 把一次判断写成一行代码的 Python 库（PyPI 上名为 gutfeel）：likely 向 Jev 问一个 noul，classify 在一个 Enum 上问 choice，rate 按你给的等级问 score；开启 ask_human 时，落在两个阈值之间会返回 UNSURE。还附带封装同样调用的 CLI 和 MCP 服务器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Kungie · `Py` · `noul` · `choice` · `score` · 调用点 [`src/gut/_backends/jev.py`](https://github.com/Kungie/gut/blob/HEAD/src/gut/_backends/jev.py)，2026-11-09 模型阅读</sub>

- **[Hunch](https://github.com/carldaws/hunch-ts)** — 一个用于概率式控制流的 TypeScript 库：你用 almostCertainly("this order is fraudulent") 这类普通调用，就文本或应用数据向 System One 模型提问，再把答案用在普通的 if 语句里。README 和示例通过 OpenRouter 使用 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · carldaws · `TS` · 调用点 [`example/lib/hunch.ts`](https://github.com/carldaws/hunch-ts/blob/HEAD/example/lib/hunch.ts)，2026-12-14 模型阅读</sub>

- **[hunch-js](https://github.com/steven-shoemaker/hunch-js)** — 把 Jev 判断变成作用于数组的 TypeScript 函数：classify、score、check、where、extract、pick、rank、verify。LLM 提议，Jev 决定。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · steven-shoemaker · `TS` · 调用点 [`src/gateway.ts`](https://github.com/steven-shoemaker/hunch-js/blob/HEAD/src/gateway.ts)，2026-09-24 阅读</sub>

- **[jear](https://github.com/iJ03l/jear)** — 由 Jev 路由的 NEAR AI Cloud 推理与智能体客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ij03l · `Rs` · 调用点 [`src/jev_wire.rs`](https://github.com/iJ03l/jear/blob/HEAD/src/jev_wire.rs)，2026-09-22 阅读</sub>

- **[jeff-cli](https://github.com/saembit/jeff-cli)** — jeff：用 Go 写的 Jev 命令行工具。在 shell 脚本里给它 state 和一个固定选项的问题，就能拿回校准概率；支持排序命令和有意义的退出码。 <sub>(机翻)</sub>
  <sub>`开源项目` · saembit · `Go` · 调用点 [`pkg/jev/client.go`](https://github.com/saembit/jeff-cli/blob/HEAD/pkg/jev/client.go)，2026-09-24 阅读</sub>

- **[jev](https://github.com/anilsenay/jev)** — TypeSafe System One API 及其模型 Jev 的非官方 Go 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · anilsenay · `Go` · 调用点 [`client.go`](https://github.com/anilsenay/jev/blob/HEAD/client.go)，2026-09-24 阅读</sub>

- **[jev](https://github.com/kataras/jev)** — TypeSafe AI System One API 及其模型 Jev 的 Go 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · kataras · `Go` · 调用点 [`client.go`](https://github.com/kataras/jev/blob/HEAD/client.go)，2026-09-24 阅读</sub>

- **[jev (Go)](https://github.com/drpaneas/jev)** — 一个只依赖标准库的非官方 Go 版 Jev 客户端：把关于某段 state 的选择题、是非题和评分题发送到 TypeSafe 的 System One API，用于挑选取值、估计概率和按评分标准打分，附一个分诊示例。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · drpaneas · `Go` · `choice` · `noul` · `score` · 调用点 [`client.go`](https://github.com/drpaneas/jev/blob/HEAD/client.go)，2026-12-06 模型阅读</sub>

- **[Jev Agent Tools](https://github.com/jkudish/jev-agent-tools)** — Node 库：一个 ask() 根据环境变量选择 TypeSafe、OpenRouter、Cloudflare 或 Vercel AI Gateway，把你的类型化问题发给 Jev，并在返回前校验每个答案，格式不对的响应会变成类型化的拒绝，而不是一个结论。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · jkudish · `TS` · `choice` · `score` · `noul` · 调用点 [`src/transports/typesafe.ts`](https://github.com/jkudish/jev-agent-tools/blob/HEAD/src/transports/typesafe.ts)，2026-11-10 模型阅读</sub>

- **[Jev API Experiments](https://github.com/bipinrajc/jev-api-experiments)** — 一个实证研究仓库，通过使用选择、打分和是非题的对照实验来刻画 Jev API 的特性，保存原始证据，只在测量后才更新假设，为日后的一款足球分析产品提供参考。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · bipinrajc · `Py` · `choice` · `score` · `noul` · 调用点 [`src/jev_client.py`](https://github.com/bipinrajc/jev-api-experiments/blob/HEAD/src/jev_client.py)，2026-12-29 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Arena (Jev contre Claude Opus)](https://github.com/alanece/jev-arena)** — 一个实时并排对比的竞技场：Jev 和 Claude Opus 在四个项目中做相同的决策，使用真实请求、真实网页和模拟账户的交易订单，并显示每次决策的真实成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · alanece · `Py` · `choice` · `noul` · `score` · 调用点 [`arena/app/core/deciders.py`](https://github.com/alanece/jev-arena/blob/HEAD/arena/app/core/deciders.py)，2026-12-20 模型阅读</sub>

- **[Jev Bush](https://github.com/artalis-io/jev-bush)** — 一个用 C 编写、优先在 CPU 上运行的 DiffusionGemma 决策引擎：通过读取候选项 logits，把 state、自然语言谓词和候选集合转换为概率分布，并通过 HTTP 以 Jev 的 /v1/systemone 请求格式提供服务。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · artalis-io · `C` · 引用文件 [`src/serving/http/openjev.c`](https://github.com/artalis-io/jev-bush/blob/HEAD/src/serving/http/openjev.c)，2026-12-18 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Jev Decision](https://github.com/Coding-Dev-Tools/jev-decision)** — 一个可移植的客户端、命令行和 MCP 服务器，为编程智能体框架（Claude Code、Codex、Cursor、Gemini CLI、OpenCode 等）提供有预算的 Jev 决策：在共享的每日预算账本下给出是非、选择和打分答案。结果仅作建议，从不授予权限。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Coding-Dev-Tools · `Py` · 调用点 [`jev_decision/client.py`](https://github.com/Coding-Dev-Tools/jev-decision/blob/HEAD/jev_decision/client.py)，2026-12-15 模型阅读</sub>

- **[Jev Decision MCP](https://github.com/amidabuddha/jev-decision-mcp)** — 本地 stdio MCP 服务器，只提供一个工具 jev_decide：通过 TypeSafe 官方 SDK，把智能体就某个 JSON 状态提出的类型化 choice、score 和 noul 问题发给决策 API，在一次调用中批量处理相互独立的问题，并返回带概率的答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · amidabuddha · `TS` · 调用点 [`src/decision.ts`](https://github.com/amidabuddha/jev-decision-mcp/blob/HEAD/src/decision.ts)，2026-12-17 模型阅读</sub>

- **[Jev decisions for TYPO3](https://github.com/dirnbauer/typo3-webcon-jev)** — 一个 TYPO3 扩展，让编辑以普通记录的形式定义决策：针对某类状态的一组命名问题、一个置信度阈值以及低于阈值时的处理方式，由 Jev 作答；附带后台试用区、记录每次调用延迟和费用的日志，以及可选的 powermail 表单集成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · dirnbauer · `PHP` · 调用点 [`Classes/Client/HttpJevClient.php`](https://github.com/dirnbauer/typo3-webcon-jev/blob/HEAD/Classes/Client/HttpJevClient.php)，2026-12-28 模型阅读</sub>

- **[Jev DevTools](https://github.com/diegoag64/jev-devtools)** — Jev 请求的 React 检查器：Node 服务端适配器包装 TypeSafe SDK 客户端的 fetch，记录每个请求的状态、问题、答案、概率、重试和错误，显示在应用内的面板里；可选的 flow API 把请求和应用步骤画成流程图。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · diegoag64 · `TS` · 调用点 [`packages/jev-devtools/server/index.ts`](https://github.com/diegoag64/jev-devtools/blob/HEAD/packages/jev-devtools/server/index.ts)，2026-11-09 模型阅读</sub>

- **[Jev Explained: How to Add Fast, Typed Decisions to an AI Agent](https://aihubmix.com/blog/jev-explained-how-to-add-fast-typed-decisions-to-an-ai-agent)** — 第三方解读文章，给了一张有用的架构草图，还罕见地诚实列出了「不该用决策模型」的场景。
  <sub>`文章` · `Py` · ⚠ `代码未实测`</sub>

- **[Jev Heuristic Adapter](https://github.com/Ki-Seki/jev-heuristic-adapter)** — 一个不调用 Jev、却按 Jev 请求格式作答的适配器：compile() 让一个 LLM 根据样例为每个固定问题编写可复用的 Python 程序，system_one() 在本地对新的 state 运行这些程序，并以 TypeSafe SDK 的类型返回答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · Ki-Seki · `Py` · 引用文件 [`src/jev_heuristic_adapter/_client.py`](https://github.com/Ki-Seki/jev-heuristic-adapter/blob/HEAD/src/jev_heuristic_adapter/_client.py)，2026-12-08 模型阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[Jev Hub](https://github.com/shiiivvaam/jev-hub)** — jevhub.io 背后的指南与示例仓库：用浅白的语言讲解 Jev 请求如何运作、如何把置信度变成行动；提供 curl、Node 和 Python 三种快速上手脚本，把一封邮件发给 Jev，问一个 choice、一个 score 和一个 noul；另有 16 个用例的可直接运行的请求文件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · shiiivvaam · `Py` · `choice` · `score` · `noul` · 调用点 [`quickstart/quickstart.py`](https://github.com/shiiivvaam/jev-hub/blob/HEAD/quickstart/quickstart.py)，2026-12-17 模型阅读</sub>

- **[Jev Hub (netcode001)](https://github.com/netcode001/jev)** — jev-ai.live 的源码，一个关于 Jev 的非官方信息站：有注册指南，关于 state 设计、工单分流和上线检查的代码优先教程，与大模型的价格对比，以及一个浏览器试用页，可用你自己的密钥或每天少量的赞助次数，经其代理发往 TypeSafe API。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · netcode001 · `JS` · `Py` · 调用点 [`_worker.js`](https://github.com/netcode001/jev/blob/HEAD/_worker.js)，2026-12-31 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Inspector](https://github.com/diegoag64/jev-inspector)** — 一个查看 Jev 流量的桌面检查工具：本地中继把后端的请求原样转发给 TypeSafe API 并保留有限的历史记录，Rust 应用展示每个请求、带概率的答案、每道题的示意图、与基准请求的差异对比以及估算费用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · diegoag64 · `Rs` · 调用点 [`crates/jev-bridge/src/main.rs`](https://github.com/diegoag64/jev-inspector/blob/HEAD/crates/jev-bridge/src/main.rs)，2026-11-29 模型阅读</sub>

- **[Jev projects](https://github.com/az9713/jev-projects)** — 一组通过 Vercel AI Gateway 调用 Jev 的小型 Node 演示，每个项目是一个把问题写在开头的文件，加一个绘制决策结果的页面，其中包括 Jev 玩 ViZDoom：逐帧选择动作来瞄准、生存和导航。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · az9713 · `JS` · `choice` · `score` · 调用点 [`lib.mjs`](https://github.com/az9713/jev-projects/blob/HEAD/lib.mjs)，2026-12-29 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Talks](https://github.com/zie1ony/jev-talks)** — 让不会写字的 Jev 用文字回答问题的实验：每一轮先用 choice 从 3,000 词的词表里找出可能的下一个词，再用 noul 判断 240 个候选短语接在后面是否通顺，最后用 score 给并行写出的三个答案打分，留下最好的一个。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zie1ony · `Py` · `choice` · `noul` · `score` · 调用点 [`talk.py`](https://github.com/zie1ony/jev-talks/blob/HEAD/talk.py)，2026-11-10 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Workshop](https://github.com/fnusatvik07/jev-workshop)** — 一套学习或讲授 Jev 的工作坊：五个连接真实 API 运行的 notebook、一份带讲稿的 48 页幻灯片、若干小应用和现场构建示例，例如一个判断 RAG 回答是否忠实、相关、完整或属于拒答的评分器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · fnusatvik07 · `Py` · `noul` · `choice` · `score` · 调用点 [`live-builds/jev_evals.py`](https://github.com/fnusatvik07/jev-workshop/blob/HEAD/live-builds/jev_evals.py)，2026-12-20 模型阅读</sub>

- **[JEV 调研报告 (JEV Research Report)](https://github.com/chorylee7/jev)** — 中文调研报告（附英文版），讲 Jev 是什么以及有哪些开源替代：按来源分级的价格、延迟、准确率和校准说法，场景选型指南和风险清单。其评估脚手架把你标注好的案例发给 Jev、Laya 或模拟后端，报告准确率、弃权率和 ECE。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`文章` · chorylee7 · `Py` · 调用点 [`eval/jev_client.py`](https://github.com/chorylee7/jev/blob/HEAD/eval/jev_client.py)，2026-11-19 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jev's Playground](https://github.com/ahmar004/jev-playground)** — 一个互动网站，讲解 Jev 这类系统一模型擅长什么、在哪里会失灵，以及何时前沿 LLM 或普通代码更合适：八个关卡（预测、上手、揭晓、核对），以及让 Jev 与 LLM 以真实延迟做同一件事的竞速，用到 noul、choice 和 score。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ahmar004 · `TS` · `noul` · `choice` · `score` · 调用点 [`src/runner/providers/typesafe.ts`](https://github.com/ahmar004/jev-playground/blob/HEAD/src/runner/providers/typesafe.ts)，2026-11-25 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev, job by job](https://github.com/WeBuildDatabases/jev-job-by-job)** — 一份通俗的实战指南：用自己编写的 307 个虚构数据工作示例（分为核心和边缘两类），测试 Jev 在 TypeSafe cookbook 所教的 20 类任务上的表现，报告它可靠的地方、在正确答案不在选项中时会挑最接近的错误选项，以及加一个「以上都不是」选项如何修好大部分问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`文章` · WeBuildDatabases · `Py` · 调用点 [`tests/jev.py`](https://github.com/WeBuildDatabases/jev-job-by-job/blob/HEAD/tests/jev.py)，2026-12-01 模型阅读</sub>

- **[jev-acento](https://github.com/marcosmartinez/jev-acento)** — Jev 听得懂你的口音吗？一项预先注册的、针对 TypeSafe AI Jev 西班牙语表现的审计——准确率、校准与 token 成本。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · marcosmartinez · `Py` · 调用点 [`src/jev_acento/providers.py`](https://github.com/marcosmartinez/jev-acento/blob/HEAD/src/jev_acento/providers.py)，2026-09-24 阅读</sub>

- **[jev-agent-failure-benchmark](https://github.com/TokenTrim/jev-agent-failure-benchmark)** — 在一个智能体失败归因基准上，把 Jev 与一个强 LLM 做对比测试。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · tokentrim · `Py` · 调用点 [`src/jevbench/backends/jev.py`](https://github.com/TokenTrim/jev-agent-failure-benchmark/blob/HEAD/src/jevbench/backends/jev.py)，2026-09-22 阅读</sub>

- **[jev-agent-toolkit](https://github.com/reiswaffel78/jev-agent-toolkit)** — 一个智能体技能，教 Claude Code、Codex、Cursor 等编程智能体把 Jev 当作有边界的判断层来用，另附一个可选的 MCP 服务器，其 jev_evaluate 工具通过官方 SDK 把智能体自己的 state 和类型化问题发给 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · reiswaffel78 · `TS` · 调用点 [`mcp/jev/src/index.ts`](https://github.com/reiswaffel78/jev-agent-toolkit/blob/HEAD/mcp/jev/src/index.ts)，2026-12-12 模型阅读</sub>

- **[jev-answers](https://github.com/amooebrahim/jev-answers)** — 一个小型 MCP 服务器和命令行工具，只提供一个工具 jev_ask：把文件和类型化问题发送给 Jev，原样返回答案，并把每次请求的输入和响应保存在各自的会话文件夹中。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · amooebrahim · `JS` · 调用点 [`src/providers/typesafe.js`](https://github.com/amooebrahim/jev-answers/blob/HEAD/src/providers/typesafe.js)，2026-12-21 模型阅读</sub>

- **[jev-benchmark](https://github.com/wondertwins/jev-benchmark)** — Jev 的基准与 playground：国际象棋，以及语音转写中的说话对象判定。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · wondertwins · `Py` · 调用点 [`jevcommon/client.py`](https://github.com/wondertwins/jev-benchmark/blob/HEAD/jevcommon/client.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-bot](https://github.com/nssmd/jev-bot)** — 自托管的 Jev 决策工作台与飞书机器人：自动选择、概率与证据。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nssmd · `JS` · 调用点 [`gateway.mjs`](https://github.com/nssmd/jev-bot/blob/HEAD/gateway.mjs)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-bun1](https://github.com/heiwa4126/jev-bun1)** — 用 TypeScript SDK 上手 Jev 的第一步（日语）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · heiwa4126 · `TS` · 调用点 [`src/ex0.ts`](https://github.com/heiwa4126/jev-bun1/blob/HEAD/src/ex0.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-chat](https://github.com/adhyaay-karnwal/jev-chat)** — 由类型化 Jev 决策构成的聊天机器人：在 System One 概率上做分层推测解码。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · adhyaay-karnwal · `Py` · 调用点 [`src/jevchat/client.py`](https://github.com/adhyaay-karnwal/jev-chat/blob/HEAD/src/jevchat/client.py)，2026-09-22 阅读</sub>

- **[jev-cli (fiale-plus)](https://github.com/fiale-plus/jev-cli)** — 一个面向智能体和脚本的非官方 Jev 命令行客户端：把状态和问题文件发送给 System One，输出带用量和预估费用的机器可读答案，支持 JSONL 批处理，不发起调用即可检查问题文件，并可离线对保存的答案应用接受、复核或拒绝策略。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · fiale-plus · `TS` · 调用点 [`src/commands/decide.ts`](https://github.com/fiale-plus/jev-cli/blob/HEAD/src/commands/decide.ts)，2026-12-26 模型阅读</sub>

- **[jev-cli (gmaxxxie)](https://github.com/gmaxxxie/jev-cli)** — 一个 Jev 命令行客户端：默认把 state 和你写的是非题、选择题或评分题发送到 TypeSafe API，也可经 OpenRouter 或本地路由发送，并输出结构化答案，另附一个把它接入 pi 编码代理的扩展。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · gmaxxxie · `Py` · 调用点 [`bin/jev`](https://github.com/gmaxxxie/jev-cli/blob/HEAD/bin/jev)，2026-12-07 模型阅读</sub>

- **[jev-client](https://github.com/darup67/jev-client)** — 个人自用、无依赖的 Jev 客户端（Python 和 Node 各一份），从不抛出异常（没有密钥、超时或服务中断时都返回空），固定使用 Jev 1.14，记录每次调用，并在 Jev 前加一层共享答案缓存，对少量命中重新提问，测量复用答案偏离多少。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · darup67 · `Py` · `noul` · 调用点 [`jev.py`](https://github.com/darup67/jev-client/blob/HEAD/jev.py)，2026-11-26 模型阅读 · ⚠ `仅影子运行`</sub>

- **[jev-connector](https://github.com/juanlentino/tribar-connector-for-typesafe-jev)** — TypeSafe Jev 的 WordPress 连接器：带类型、带置信度分数的答案，你的代码可以据此分支。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · juanlentino · `PHP` · 调用点 [`includes/class-client.php`](https://github.com/juanlentino/tribar-connector-for-typesafe-jev/blob/HEAD/includes/class-client.php)，2026-09-24 阅读</sub>

- **[jev-cyrillic-audit](https://github.com/tonysafonov/jev-cyrillic-audit)** — TypeSafe 的 Jev 在俄语上能保持准确率与校准吗？一项独立的俄英对照审计（ECE、可靠性图）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ahtoooxa · `Py` · 调用点 [`src/jev_cyrillic_audit/run.py`](https://github.com/tonysafonov/jev-cyrillic-audit/blob/HEAD/src/jev_cyrillic_audit/run.py)，2026-09-24 阅读</sub>

- **[jev-decision-models-xai](https://github.com/j2launay/jev-decision-models-xai)** — 不是 Jev：一篇论文的代码、数据和结果，审计由 Ollama 提供服务的七个开放权重 Jev 式决策模型，通过它们的 /v1/systemone 端点提问：置信度是否校准、一个问题对另一个问题的影响有多大、面对提示注入是否稳健，以及 SHAP 能解释什么。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · j2launay · `Py` · `choice` · `score` · `noul` · 引用文件 [`jev_xai/client.py`](https://github.com/j2launay/jev-decision-models-xai/blob/HEAD/jev_xai/client.py)，2026-12-24 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jev-does-not-play-dice](https://github.com/KantaHayashiAI/jev-does-not-play-dice)** — 关于 Jev 概率校准、不确定性表达以及预测概率保真度的实验。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · kantahayashiai · `JS` · 调用点 [`src/run.mjs`](https://github.com/KantaHayashiAI/jev-does-not-play-dice/blob/HEAD/src/run.mjs)，2026-09-24 阅读</sub>

- **[jev-driver](https://github.com/Shearerbeard/jev-driver)** — 一个 Jev System One API 的类型化 Rust 驱动：派生宏把状态结构体、选项集、评分细则和是非陈述变成 Rust 类型；未知选项键、未提问的答案、缺失的评分标准或未归一化的概率分布都作为错误返回，而不是悄悄用默认值。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Shearerbeard · `Rs` · `choice` · `score` · `noul` · 调用点 [`jev-driver/src/client.rs`](https://github.com/Shearerbeard/jev-driver/blob/HEAD/jev-driver/src/client.rs)，2026-11-30 模型阅读</sub>

- **[jev-fabric](https://github.com/fabric-runtime/jev-fabric)** — 面向编程智能体的进程编排器，用 Rust 编写并构建为一个小巧的可执行文件：它管理每个进程、它的期限和有上限的日志，只有在智能体要求时才向 Jev 提出带类型的 choice、noul 或 score 问题，让答案进入智能体事先写好的分支。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fabric-runtime · `Rs` · `TS` · `Py` · `sh` · `choice` · `noul` · `score` · 调用点 [`crates/jev-core/src/jev_client.rs`](https://github.com/fabric-runtime/jev-fabric/blob/HEAD/crates/jev-core/src/jev_client.rs)，2026-12-24 模型阅读</sub>

- **[Jev-Frame](https://github.com/chayan-bit/Jev-Frame)** — 一个用于构建类型化 Jev 决策代理的 Python 框架：你描述工具、判断、候选集合和完成契约，它把这些编译成发往 TypeSafe API 的选择题、是非题和评分题，带来源追踪证据，并返回类型化结果或明确的未决结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · chayan-bit · `Py` · `choice` · `noul` · `score` · 调用点 [`src/jev_frame/provider.py`](https://github.com/chayan-bit/Jev-Frame/blob/HEAD/src/jev_frame/provider.py)，2026-12-07 模型阅读</sub>

- **[jev-go](https://github.com/guillemus/jev-go)** — 非官方的 Jev Go SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · guillemus · `Go` · 调用点 [`jev.go`](https://github.com/guillemus/jev-go/blob/HEAD/jev.go)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-go](https://github.com/Gaurav-Gosain/jev-go)** — TypeSafe System One API 及其模型 Jev 的 Go 客户端：返回带类型的判断与校准概率，而不是生成文本。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · gaurav-gosain · `Go` · 调用点 [`client.go`](https://github.com/Gaurav-Gosain/jev-go/blob/HEAD/client.go)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-go](https://github.com/stumble/jev-go)** — 一个社区维护的 Go 版 Jev System One API SDK：把关于某段 state 的是非题、选择题和评分题直接发送到 TypeSafe API 或经 Vercel AI Gateway 转发，支持校验、重试，并附 jev 命令行工具。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · stumble · `Go` · `noul` · `choice` · `score` · 调用点 [`client.go`](https://github.com/stumble/jev-go/blob/HEAD/client.go)，2026-12-05 模型阅读</sub>

- **[jev-go-sdk](https://github.com/ajayk/jev-go-sdk)** — 无依赖的 Go 客户端，面向 TypeSafe AI 的 System One API 与 Jev 模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ajayk · `Go` · 调用点 [`client.go`](https://github.com/ajayk/jev-go-sdk/blob/HEAD/client.go)，2026-09-24 阅读</sub>

- **[jev-grug](https://github.com/mkotlikov/jev-grug)** — 帮 Jev 开口说话。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mkotlikov · `TS` · 调用点 [`lib/jev.ts`](https://github.com/mkotlikov/jev-grug/blob/HEAD/lib/jev.ts)，2026-09-22 阅读</sub>

- **[jev-java](https://github.com/Olti1947/jev-java)** — 地道的 Java SDK，对接 System One 决策引擎。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · olti1947 · `Java` · 调用点 [`src/main/java/io/github/Olti1947/jev/JevClient.java`](https://github.com/Olti1947/jev-java/blob/HEAD/src/main/java/io/github/Olti1947/jev/JevClient.java)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-java](https://github.com/gudcks/jev-java)** — TypeSafe Jev 与 Vercel AI Gateway 的非官方 Java SDK，支持 Spring Boot 与 WebClient。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · gudcks0305 · `Java` · 调用点 [`jev-cloudflare/src/main/java/io/github/gudcks0305/jev/cloudflare/CloudflareJevClient.java`](https://github.com/gudcks/jev-java/blob/HEAD/jev-cloudflare/src/main/java/io/github/gudcks0305/jev/cloudflare/CloudflareJevClient.java)，2026-09-24 阅读</sub>

- **[jev-java (CMaintz)](https://github.com/CMaintz/jev-java)** — 一个小巧、无依赖的 Jev Java 客户端：你发送一段状态和一组类型化问题，得到带校准置信度的类型化答案，代码可直接据此行动；带请求校验和重试。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · CMaintz · `Java` · 调用点 [`src/main/java/io/github/cmaintz/jev/ApiRequests.java`](https://github.com/CMaintz/jev-java/blob/HEAD/src/main/java/io/github/cmaintz/jev/ApiRequests.java)，2026-12-29 模型阅读</sub>

- **[jev-jp-address](https://github.com/smasato/jev-jp-address)** — Jev 性能评测项目：以日本邮政地址库为基准，检验它在地址模糊匹配上的可用性。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · smasato · `TS` · 调用点 [`src/jev.ts`](https://github.com/smasato/jev-jp-address/blob/HEAD/src/jev.ts)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jev-kit (keiffff)](https://github.com/keiffff/jev-kit)** — 一个基于官方 TypeScript SDK、包在 Jev 外层的应用边界：用带版本的决策契约固定发送哪些上下文以及每道选择题、是非题或评分题的含义，拒绝格式不对的答案，让决策稳定到足以驱动控制流程。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · keiffff · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/decision-contract/src/index.ts`](https://github.com/keiffff/jev-kit/blob/HEAD/packages/decision-contract/src/index.ts)，2026-12-09 模型阅读</sub>

- **[jev-korean-benchmark](https://github.com/mahlernim/jev-korean-benchmark)** — 可复现的早期访问评测：Jev 在韩语理解与医学文本上的表现，附运行时与成本证据。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · mahlernim · `Py` · 调用点 [`jevbench/medqa_run.py`](https://github.com/mahlernim/jev-korean-benchmark/blob/HEAD/jevbench/medqa_run.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现） · ⚠ `无许可证`</sub>

- **[jev-lab](https://github.com/danielhirt/jev-lab)** — 通过 OpenRouter 对 TypeSafe Jev（System One 决策模型）做的实验：可重复性、扰动敏感性与 LLM 基线对比。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · danielhirt · `TS` · 调用点 [`packages/codenames/src/judge.ts`](https://github.com/danielhirt/jev-lab/blob/HEAD/packages/codenames/src/judge.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-lab](https://github.com/llt22/jev-lab)** — TypeSafe Jev（System One 模型）的动手研究实验室：对 Noul/Choice/Score 原语的可复现基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · llt22 · `Py` · 调用点 [`experiments/json-render-jev/src/demo.tsx`](https://github.com/llt22/jev-lab/blob/HEAD/experiments/json-render-jev/src/demo.tsx)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-lab](https://github.com/Menny1337/jev-lab)** — 针对 TypeSafe Jev 模型的 TypeScript 实验、评测与延迟基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · menny1337 · `TS` · 调用点 [`src/client.ts`](https://github.com/Menny1337/jev-lab/blob/HEAD/src/client.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-little-airways](https://github.com/lbotinelly/jev-little-airways)** — Jev 的能力展示与研究：一次 show-and-tell 式的考察。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · lbotinelly · `TS` · 调用点 [`demo/js/jev-monitor.mjs`](https://github.com/lbotinelly/jev-little-airways/blob/HEAD/demo/js/jev-monitor.mjs)，2026-09-22 阅读</sub>

- **[jev-mcp](https://github.com/arunav25/jev-mcp)** — 把 JEV 接入 MCP 客户端，并用共享数据集和可衡量的指标，将它的判断与通用 LLM 进行对比。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · arunav25 · `JS` · 调用点 [`eval/adapters/jev.js`](https://github.com/arunav25/jev-mcp/blob/HEAD/eval/adapters/jev.js)，2026-09-24 阅读</sub>

- **[jev-mcp](https://github.com/BYK/jev-mcp)** — 以评测为先的 TypeSafe Jev MCP 服务器；Jev 是 System One 模型，返回带概率的类型化判断（noul、choice、score），而不是生成文本。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · byk · `TS` · 调用点 [`src/typesafe.ts`](https://github.com/BYK/jev-mcp/blob/HEAD/src/typesafe.ts)，2026-09-24 阅读</sub>

- **[jev-mcp](https://github.com/freepik-company/jev-mcp)** — 通过 OpenRouter 或 TypeSafe 调用 Jev / System One 做带类型决策的 MCP 服务器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · freepik-company · `Go` · 调用点 [`internal/config/config.go`](https://github.com/freepik-company/jev-mcp/blob/HEAD/internal/config/config.go)，2026-09-24 阅读</sub>

- **[jev-mcp](https://github.com/rashedInt32/jev-mcp)** — 把 TypeSafe Jev 暴露为带类型、经校准的判断工具的 MCP 服务器：classify、score、check 与批量提问，并以 Claude Code 插件形式发布。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · rashedint32 · `TS` · 调用点 [`src/index.ts`](https://github.com/rashedInt32/jev-mcp/blob/HEAD/src/index.ts)，2026-09-24 阅读</sub>

- **[jev-mcp](https://github.com/songokou1983/jev-mcp)** — 本地 MCP 服务器（中文文档），把 Jev 作为工具提供给 Claude Code 和 Codex：classify（choice）、check（noul）、rate（score）、逐条单独发送的批量评判，以及原始 System One 调用；带置信度门控、会话预算、缓存，并固定使用 jev-1.13.0。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · songokou1983 · `Py` · `choice` · `noul` · `score` · 调用点 [`src/jev_mcp/server.py`](https://github.com/songokou1983/jev-mcp/blob/HEAD/src/jev_mcp/server.py)，2026-11-19 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-mcp (Rust)](https://github.com/rgryta/jev-mcp)** — 一个用 Rust 编写、通过 streamable HTTP 提供服务的 MCP 服务器：智能体可在一次 ask 调用中针对一段内容发送多个类型化 Jev 问题，并原样取回 Jev 的回答，从而低成本地分诊大量条目，只阅读有希望的那些。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · rgryta · `Rs` · 调用点 [`src/jev.rs`](https://github.com/rgryta/jev-mcp/blob/HEAD/src/jev.rs)，2026-12-22 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-msw](https://github.com/royalpinto007/jev-msw)** — 并非 Jev：遵循接口约定的 MSW 处理器，在测试里应答官方 TypeScript SDK 发出的 POST /v1/systemone，让依赖 Jev 的代码可以用预设的 choice、score 和 noul 来测试，无需 API 调用、密钥、延迟或额度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · royalpinto007 · `TS` · 引用文件 [`src/create-jev.ts`](https://github.com/royalpinto007/jev-msw/blob/HEAD/src/create-jev.ts)，2026-11-23 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jev-no-enem](https://github.com/patryckalves/jev-no-enem)** — 在巴西 2025 年 ENEM 标准化考试上评测 TypeSafe AI Jev（System One 范式）的可复现基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · patryckalves · `Py` · 调用点 [`src/evaluate_jev.py`](https://github.com/patryckalves/jev-no-enem/blob/HEAD/src/evaluate_jev.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-php-sdk](https://github.com/mzainzulifqar/jev-php-sdk)** — TypeSafe Jev 的 PHP SDK：发送文本和带类型的问题，得到带校准置信度的类型化答案。支持 PHP 8.1+。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · mzainzulifqar · `PHP` · 调用点 [`src/Jev.php`](https://github.com/mzainzulifqar/jev-php-sdk/blob/HEAD/src/Jev.php)，2026-09-24 阅读</sub>

- **[jev-playground](https://github.com/wustep/jev-playground)** — System One 模型能否指挥音乐？Jev 只选方案（纯枚举），由代码渲染乐谱与音频。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · wustep · `TS` · 调用点 [`src/planner/jev/systemOne.ts`](https://github.com/wustep/jev-playground/blob/HEAD/src/planner/jev/systemOne.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-playground (exponen-agi)](https://github.com/exponen-agi/jev-playground)** — 十六个 cookbook 和十六个模拟，展示 Jev 可以替换智能体或工作流中的哪一步；每个都通过官方 Python SDK 向它提出 choice、noul 和 score，并说明每个答案驱动什么。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · exponen-agi · `Py` · `choice` · `noul` · `score` · 调用点 [`cookbooks/_shared/clients.py`](https://github.com/exponen-agi/jev-playground/blob/HEAD/cookbooks/_shared/clients.py)，2026-11-22 模型阅读</sub>

- **[jev-research](https://github.com/sherajdev/jev-research)** — 把 TypeSafe Jev 与 Herdr 以及 Claude、Codex、Hermes 和浏览器智能体结合使用的实用指南。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`教程` · sherajdev · `TS` · 调用点 [`jev-router.ts`](https://github.com/sherajdev/jev-research/blob/HEAD/jev-router.ts)，2026-09-24 阅读</sub>

- **[jev-routing-experiment](https://github.com/TokenTrim/jev-routing-experiment)** — 在 RouterArena 上把 Jev 当作低成本 LLM 路由器做基准测试。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · tokentrim · `Py` · 调用点 [`jev_router/jev.py`](https://github.com/TokenTrim/jev-routing-experiment/blob/HEAD/jev_router/jev.py)，2026-09-22 阅读</sub>

- **[jev-rs](https://github.com/abeldzan/jev-rs)** — 以异步为先的 TypeSafe AI API Rust SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · abeldzan · `Rs` · 调用点 [`src/response.rs`](https://github.com/abeldzan/jev-rs/blob/HEAD/src/response.rs)，2026-09-24 阅读</sub>

- **[jev-samples](https://github.com/aarora79/jev-samples)** — 可运行的 Jev 示例，每个都把问题和权重放在 questions.yml 里：README 检查、用十七个问题给 AGENTS.md 打就绪分、pull request 和 issue 分诊，以及一个 MovieLens 下一部观看排序器，用一个 choice 的概率作为排名并与基线对比。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · aarora79 · `Py` · `Go` · `choice` · `score` · `noul` · 调用点 [`samples/agents-md-readiness/agents_md_readiness.py`](https://github.com/aarora79/jev-samples/blob/HEAD/samples/agents-md-readiness/agents_md_readiness.py)，2026-11-22 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-sdk-go](https://github.com/HomayoonAlimohammadi/jev-sdk-go)** — 一个零依赖的 TypeSafe Jev Go 客户端：你为关于某段内容的每个问题命名，答案按这些名称返回并附带其背后的概率；可直接对接 TypeSafe，也可经 OpenRouter 使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · HomayoonAlimohammadi · `Go` · 调用点 [`client.go`](https://github.com/HomayoonAlimohammadi/jev-sdk-go/blob/HEAD/client.go)，2026-12-26 模型阅读</sub>

- **[jev-sdk-java](https://github.com/luigivis/jev-sdk-java)** — 类型安全的 Java 21 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · luigivis · `Java` · 调用点 [`src/main/java/com/luigivismara/jev/JevClient.java`](https://github.com/luigivis/jev-sdk-java/blob/HEAD/src/main/java/com/luigivismara/jev/JevClient.java)，2026-09-22 阅读</sub>

- **[jev-sim](https://github.com/dashbi1/jev-sim)** — 从 LLM logits 读出类型化决策的 Jev 兼容 /v1/systemone 服务，带基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · dashbi1 · `Py` · 调用点 [`jev_sim/cli.py`](https://github.com/dashbi1/jev-sim/blob/HEAD/jev_sim/cli.py)，2026-09-22 阅读</sub>

- **[jev-skills](https://github.com/laguagu/jev-skills)** — 用 Jev 构建应用的实用智能体技能与示例：API 配置、路由、排序与证据检查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · laguagu · `JS` · 调用点 [`examples/decisions/run.mjs`](https://github.com/laguagu/jev-skills/blob/HEAD/examples/decisions/run.mjs)，2026-09-24 阅读</sub>

- **[jev-state](https://github.com/suranjaychandra/jev-state)** — 一个 TypeScript 库，把原始的应用和游戏状态转成 Jev 更易读懂的 state：因为 Jev 把数字当文本读，所以数字分档、计数和裁剪都在代码中完成；另附一个基准测试，就原始和投影后的 state 向 Jev 提同一个选择题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · suranjaychandra · `TS` · `choice` · 调用点 [`bench/run.ts`](https://github.com/suranjaychandra/jev-state/blob/HEAD/bench/run.ts)，2026-12-09 模型阅读</sub>

- **[jev-symfony-bundle](https://github.com/vbcherepanov/jev-symfony-bundle)** — TypeSafe AI Jev 的非官方 Symfony bundle：带类型的客户端、校验约束、Messenger、Workflow 守卫等。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · vbcherepanov · `PHP` · 调用点 [`src/Client/JevClientInterface.php`](https://github.com/vbcherepanov/jev-symfony-bundle/blob/HEAD/src/Client/JevClientInterface.php)，2026-09-24 阅读</sub>

- **[jev-x-kit](https://github.com/Kadihx/jev-x-kit)** — 面向编码智能体的离线决策层：Choice/Score/Noul 原语、置信度守门与超规划，另可接入 TypeSafe 原生提供方。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kadihx · `TS` · 调用点 [`src/core/providers/typesafe-native.ts`](https://github.com/Kadihx/jev-x-kit/blob/HEAD/src/core/providers/typesafe-native.ts)，2026-09-24 阅读</sub>

- **[jev-xray](https://github.com/aishwary-dongre/jev-xray)** — 一个用于决策取证的 Python 库：它消融状态的部分内容，向 Jev 重新提出完全相同的问题，并测量答案移动了多少，让用户看出哪些片段驱动了某个选择、打分或是非答案，以及这些影响是否可以相加。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · aishwary-dongre · `Py` · 调用点 [`src/jev_xray/transport/http.py`](https://github.com/aishwary-dongre/jev-xray/blob/HEAD/src/jev_xray/transport/http.py)，2026-12-30 模型阅读</sub>

- **[Jev.Net](https://github.com/brightshore/jev-net)** — 非官方的 .NET Jev 客户端，只有一个依赖，移植自 TypeSafe 的 Python SDK 0.7.4：把带类型的 noul、choice、score 问题发往 /v1/systemone，支持重试、超时和逐次调用的额外请求头。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · brightshore · `C#` · `noul` · `choice` · `score` · 调用点 [`src/Jev.Net/TypeSafeClient.cs`](https://github.com/brightshore/jev-net/blob/HEAD/src/Jev.Net/TypeSafeClient.cs)，2026-11-17 模型阅读</sub>

- **[jev4mellea](https://github.com/SoundBlaster/Jev4Mellea)** — 给 Mellea 的 Jev 适配器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · soundblaster · `Py` · 调用点 [`src/mellea_jev/providers/typesafe.py`](https://github.com/SoundBlaster/Jev4Mellea/blob/HEAD/src/mellea_jev/providers/typesafe.py)，2026-09-22 阅读</sub>

- **[jev4s](https://github.com/maxtrezzi/jev4s)** — 非官方的 Jev Scala 客户端，支持 Scala 3 和 2.13：问题和答案都有类型（Choice、Noul、Score、Box 问题组成具名元组，枚举派生出选项和等级），写错名字或类型就是编译错误；2.13 版本可以就 Spark 4 Dataset 的每一行向 Jev 提问。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · maxtrezzi · `Scala` · `choice` · `noul` · `score` · 调用点 [`scala3/src/main/scala/io/github/maxtrezzi/jev4s/JdkTransport.scala`](https://github.com/maxtrezzi/jev4s/blob/HEAD/scala3/src/main/scala/io/github/maxtrezzi/jev4s/JdkTransport.scala)，2026-11-26 模型阅读</sub>

- **[jev_jsonschema](https://github.com/Kiln-AI/jev_jsonschema)** — 把一份 JSON Schema 丢给 Jev API，拿回 JSON。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kiln-ai · `Py` · 调用点 [`src/jev_jsonschema/client.py`](https://github.com/Kiln-AI/jev_jsonschema/blob/HEAD/src/jev_jsonschema/client.py)，2026-09-22 阅读</sub>

- **[JevApi](https://github.com/jawzod3th/jevapi)** — 一套面向 Jev System One API 的 .NET 工具：一个支持 AOT 的客户端，提供类型化的是非、选择、评分答案、流式请求构建器、限流和过载时的重试以及依赖注入；另有一个 MCP 服务器，向智能体提供单条评估、批量评估和问题检查工具。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · jawzod3th · `C#` · `noul` · `choice` · `score` · 调用点 [`TypeSafe.Client/TypeSafeClient.cs`](https://github.com/jawzod3th/jevapi/blob/HEAD/TypeSafe.Client/TypeSafeClient.cs)，2026-12-01 模型阅读</sub>

- **[JevBench](https://github.com/Leanmcp/jevbench)** — 评测类型化决策模型的开放框架和论文：六组数据集（科学、工具调用、商业、选择、排序、评判）以 choice、noul、score 问题交给 17 个模型（包括 Jev），每个模型给出一个综合指数，数据发布在 Hugging Face。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · Leanmcp · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_bench/workspace/common.py`](https://github.com/Leanmcp/jevbench/blob/HEAD/jev_bench/workspace/common.py)，2026-11-15 模型阅读</sub>

- **[jevclient](https://github.com/AboveColin/jevclient)** — Jev 的异步 Python 客户端：类型化问题进，概率与选择出，没有散文需要解析。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · abovecolin · `Py` · 调用点 [`jevclient/const.py`](https://github.com/AboveColin/jevclient/blob/HEAD/jevclient/const.py)，2026-09-22 阅读</sub>

- **[jevcompat](https://github.com/mandu5/jevcompat)** — 针对仿照 Jev 的 POST /v1/systemone 的服务器的一致性工具包：一份含 48 条要求的规范、按规范给服务器打分的测试运行器、一个录制代理和一个 mock 服务器。它不测试 TypeSafe 自己的 API（其条款禁止安全测试），所以结果只覆盖开源服务器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · mandu5 · `Py` · 引用文件 [`src/jevcompat/client.py`](https://github.com/mandu5/jevcompat/blob/HEAD/src/jevcompat/client.py)，2026-11-14 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jevgo](https://github.com/fgn/jevgo)** — System One API 的 Go 客户端，可选接入 Langfuse 观测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · fgn · `Go` · 调用点 [`client.go`](https://github.com/fgn/jevgo/blob/HEAD/client.go)，2026-09-22 阅读</sub>

- **[jevgo](https://github.com/devbackend/jevgo)** — TypeSafe AI System One API（Jev）的非官方 Go 客户端：输入带类型的问题，输出校准后的答案。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · devbackend · `Go` · 调用点 [`client.go`](https://github.com/devbackend/jevgo/blob/HEAD/client.go)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[Jevify](https://github.com/uspraveen/jevify)** — 把 Hugging Face 上的开源模型变成 Jev 式决策模型：一次前向读出答案，可选微调；提供 Jev 的 POST /v1/systemone 格式，官方 SDK 无需改动即可使用；还发布了 jev-bench，一个也给托管 Jev 打分的校准基准。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · uspraveen · `Py` · 引用文件 [`jevify/server.py`](https://github.com/uspraveen/jevify/blob/HEAD/jevify/server.py)，2026-11-10 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[jevlang](https://github.com/sumanmichael/jevlang)** — 用 Python 编写决策工作流最简单的方式：带“智能 if”的 Python。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · sumanmichael · `Py` · 调用点 [`jevlang/backend.py`](https://github.com/sumanmichael/jevlang/blob/HEAD/jevlang/backend.py)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[Jevlin](https://github.com/copyleftdev/jevlin)** — 一个面向 Jev 的类型化 Zig SDK：在一次请求中声明是非、选择和打分问题，返回概率和 Zig 枚举，因此选择题的答案就是你自定义枚举类型的值。处于实验阶段，与 TypeSafe 无关。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · copyleftdev · 调用点 [`src/http.zig`](https://github.com/copyleftdev/jevlin/blob/HEAD/src/http.zig)，2026-12-15 模型阅读</sub>

- **[jevoss](https://github.com/mertkayacs/jevoss)** — 面向任何支持 Jev 的 /v1/systemone 接口的服务器的评测工具包：16 组 choice、noul、score 用例，五个探针，一份校准报告和并排对比。端点默认是 localhost；FAQ 说明可以用 --endpoint 指向托管的 Jev，并使用自己的密钥。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · mertkayacs · `Py` · `choice` · `noul` · `score` · 调用点 [`src/jevoss/runner.py`](https://github.com/mertkayacs/jevoss/blob/HEAD/src/jevoss/runner.py)，2026-11-14 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[JevOut](https://github.com/xzx34/JevOut)** — 研究决策模型能否分清有用的上下文和干扰：一些简短、看似自然、不改变任务和正确答案的补充内容，就能把正确的判定翻转成预先指定的错误答案。它报告在七个数据集上对 Jev 的定向翻转率为 61.4%，在三个开源系统上更高。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · xzx34 · `Py` · `choice` · `noul` · 调用点 [`context_optimization/targets.py`](https://github.com/xzx34/JevOut/blob/HEAD/context_optimization/targets.py)，2026-11-23 模型阅读</sub>

- **[JevPolicy](https://github.com/Sanoy24/jevpolicy)** — 一个 TypeScript 决策运行时，把经 Vercel AI Gateway 得到的 Jev 判断变成有版本、可回放的应用决策：应用提供 state 和事实，Jev 回答类型化问题，再由确定性的策略作出决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Sanoy24 · `TS` · `noul` · `choice` · `score` · 调用点 [`src/providers/vercel-jev/adapter.ts`](https://github.com/Sanoy24/jevpolicy/blob/HEAD/src/providers/vercel-jev/adapter.ts)，2026-12-08 模型阅读</sub>

- **[jevsbistro](https://github.com/andrewsilber/JevsBistro)** — 用于低延迟决策模型基准测试的 3D 餐厅服务模拟器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · andrewsilber · `TS` · 调用点 [`src/jev/protocol.ts`](https://github.com/andrewsilber/JevsBistro/blob/HEAD/src/jev/protocol.ts)，2026-09-22 阅读</sub>

- **[jevseek](https://github.com/blingdivinity/jevseek)** — DeepSeek 提出下一个 token，由 TypeSafe 的 Jev 来选择：把决策模型用作采样器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · blingdivinity · `Py` · 调用点 [`src/jevseek/jev.py`](https://github.com/blingdivinity/jevseek/blob/HEAD/src/jevseek/jev.py)，2026-09-24 阅读</sub>

- **[jevtok](https://github.com/LabGuy94/jevtok)** — Jev 的精确 token 计数与请求成本预测（tiktoken 风格）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · labguy94 · `Py` · 调用点 [`src/jevtok/cli.py`](https://github.com/LabGuy94/jevtok/blob/HEAD/src/jevtok/cli.py)，2026-09-22 阅读</sub>

- **[JRK.JevRunner](https://github.com/jeppevammenkristensen/jev-runner)** — 一个面向 Jev 和 TypeSafe System One API 的 .NET 客户端：用类型化构建器提交应用状态和命名问题，并读取类型化的响应；源代码生成器和图像包分别提供生成的查询和图像输入。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · jeppevammenkristensen · `C#` · 调用点 [`JRK.JevRunner/JevEndpoints.cs`](https://github.com/jeppevammenkristensen/jev-runner/blob/HEAD/JRK.JevRunner/JevEndpoints.cs)，2026-12-27 模型阅读</sub>

- **[judgment](https://github.com/chussenot/judgment)** — 一个 Rust 包和 jud 命令行工具，用于类型化判断：一个决定写成一份含问题和阈值的文件，由 Jev 作答（noul、choice 或 score，可附图片）；每个回答只能按所问的类型读取，录下的回答让这个决定无需密钥就能测试和调参。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · chussenot · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/client.rs`](https://github.com/chussenot/judgment/blob/HEAD/src/client.rs)，2026-11-25 模型阅读</sub>

- **[Kkdev92.Jev](https://github.com/kkdev92/jev-dotnet)** — 一个非官方的 Jev .NET 10 SDK：你把问题一次性声明为类型化的决策计划，SDK 只校验和编码一次并在每次调用时复用这些字节，响应经契约校验后才通过类型化句柄返回答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · kkdev92 · `C#` · 调用点 [`src/Kkdev92.Jev/Generated/JevContract.g.cs`](https://github.com/kkdev92/jev-dotnet/blob/HEAD/src/Kkdev92.Jev/Generated/JevContract.g.cs)，2026-12-27 模型阅读</sub>

- **[KLibJev](https://github.com/BoD/klibjev)** — Jev 的 Kotlin Multiplatform 客户端：用 noul、choice 和 score 问题评估文本或结构化数据，得到带概率的类型化答案；从 1.1.0 起还能发送图片和 Box 问题。发布在 Maven Central。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · BoD · `Kt` · `noul` · `choice` · `score` · 调用点 [`library/src/commonMain/kotlin/org/jraf/klibjev/client/JevClient.kt`](https://github.com/BoD/klibjev/blob/HEAD/library/src/commonMain/kotlin/org/jraf/klibjev/client/JevClient.kt)，2026-11-23 模型阅读</sub>

- **[kneejerk](https://github.com/moudrkat/kneejerk)** — 一个 C 库，在设备上直接运行 GGUF 格式的类 Jev 决策模型，用的是 llama.cpp 的代码、去掉了服务器部分：它接受与 llama-server 的 /v1/systemone 相同的 System One JSON 请求并返回类型化答案，附带命令行工具和供应用使用的 Capacitor 插件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · moudrkat · `C` · 引用文件 [`include/systemone.h`](https://github.com/moudrkat/kneejerk/blob/HEAD/include/systemone.h)，2026-11-30 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[kunobi-jev](https://github.com/kunobi-ninja/kunobi-decision)** — System One API 的 Rust 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · kunobi-ninja · `Rs` · 调用点 [`src/client/mod.rs`](https://github.com/kunobi-ninja/kunobi-decision/blob/HEAD/src/client/mod.rs)，2026-09-22 阅读</sub>

- **[Laravel TypeSafe Jev](https://github.com/Butochnikov/laravel-typesafe-jev)** — 一个面向社区版 TypeSafe PHP SDK 的非官方 Laravel 集成：围绕 SDK 客户端提供包自动发现、配置、门面和用于测试的记录型假实现，该客户端把是非题、选择题和评分题发送到 TypeSafe API 上的 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · Butochnikov · `PHP` · `noul` · `choice` · `score` · 调用点 [`config/jev.php`](https://github.com/Butochnikov/laravel-typesafe-jev/blob/HEAD/config/jev.php)，2026-12-06 模型阅读 · ⚠ `仅一次提交`</sub>

- **[laya-java](https://github.com/apscot/laya-java)** — 并非 Jev：在 JVM 内运行 Laya 的开源类型化决策模型，不需要 Python 或 GPU；其 JDK HTTP 服务器响应 Jev 的 POST /v1/systemone 和 OpenAI 风格的 /v1/decisions，另附一个小型 Java 客户端和 Gradle 插件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · apscot · `Java` · 引用文件 [`laya-api/src/main/java/io/github/apscot/laya/api/LayaHttpServer.java`](https://github.com/apscot/laya-java/blob/HEAD/laya-api/src/main/java/io/github/apscot/laya/api/LayaHttpServer.java)，2026-11-19 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Light Decision MCP](https://github.com/light-cheng/Light-Decision-MCP)** — 一个不绑定厂商的 MCP 服务器和 Magpie 插件，面向 System One 决策模型：智能体通过本地 Magpie 网关，或直接向 TypeSafe Jev、Google、Perplexity、OpenAI 或本地服务器发送类型化问题，并得到统一格式的答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · light-cheng · `JS` · 调用点 [`src/backends/systemone.mjs`](https://github.com/light-cheng/Light-Decision-MCP/blob/HEAD/src/backends/systemone.mjs)，2026-12-21 模型阅读</sub>

- **[LLM Router](https://github.com/autremachine/bosco)** — 面向局域网内多台 LLM 和嵌入模型服务器（llama.cpp、Ollama、vLLM、LM Studio）的 OpenAI 兼容负载均衡器，带管理控制台；它新增了 POST /v1/systemone 路由，把 Jev 格式的请求转发给提供所请求本地决策模型的那台机器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · autremachine · `Py` · 引用文件 [`llm_router/api.py`](https://github.com/autremachine/bosco/blob/HEAD/llm_router/api.py)，2026-12-03 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[mcps: TypeSafe server](https://github.com/foreverworks/mcps)** — 一个 MCP 服务器，属于一套处理公司日常工作的服务器合集，让 AI 助手通过 TypeSafe API 就某个 state 向 Jev 提出类型化的选择、打分和是非问题，并提供 Claude Code、Cursor 等客户端的插件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · foreverworks · `TS` · 调用点 [`servers/typesafe/src/infra/typesafeApi.ts`](https://github.com/foreverworks/mcps/blob/HEAD/servers/typesafe/src/infra/typesafeApi.ts)，2026-12-18 模型阅读</sub>

- **[metajev](https://github.com/YYTbit/metajev)** — 一个把决策模型的答案与后续处理分开的库：它以状态、问题和模型生成的键记录每个概率分布，阈值、复核区间、路由和花费上限则放在读取这些记录的独立策略中。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · YYTbit · `Py` · 调用点 [`src/metajev/providers/typesafe.py`](https://github.com/YYTbit/metajev/blob/HEAD/src/metajev/providers/typesafe.py)，2026-12-21 模型阅读</sub>

- **[Minos.NET](https://github.com/MarcelRoozekrans/Minos.NET)** — 非官方的 .NET 客户端，对接 Jev 的 /v1/systemone。把 noul、choice、score 问题声明成 C# 类型，源代码生成器在编译时写好请求和答案解析，因此可在 Native AOT 下运行；由 IDecisionClient 发往 TypeSafe 或经 OpenRouter 发送。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · MarcelRoozekrans · `C#` · `noul` · `choice` · `score` · 调用点 [`src/Minos.NET.SystemOne/SystemOneDecisionClient.cs`](https://github.com/MarcelRoozekrans/Minos.NET/blob/HEAD/src/Minos.NET.SystemOne/SystemOneDecisionClient.cs)，2026-11-17 模型阅读</sub>

- **[n8n-nodes-jev](https://github.com/vibe-with-me-tools/n8n-nodes-jev)** — TypeSafe Jev 的 n8n 社区节点：用你定义的问题对文本做分类、路由与打分，并得到概率。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · vibe-with-me-tools · `TS` · 调用点 [`nodes/Jev/shared/descriptions.ts`](https://github.com/vibe-with-me-tools/n8n-nodes-jev/blob/HEAD/nodes/Jev/shared/descriptions.ts)，2026-09-24 阅读</sub>

- **[new-api-plugin-typesafe](https://github.com/FFatTiger/new-api-plugin-typesafe)** — 给 new-api 的 Jev 任务插件：原生 /v1/systemone、同步评估。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ffattiger · `JS` · 调用点 [`plugins/tasks/typesafe/1.1.0/plugin.js`](https://github.com/FFatTiger/new-api-plugin-typesafe/blob/HEAD/plugins/tasks/typesafe/1.1.0/plugin.js)，2026-09-22 阅读</sub>

- **[node-decision-model](https://github.com/fraserxu/node-decision-model)** — 一个面向 Node.js 的决策模型接口：一个客户端把关于 state 的类型化问题发给背后的提供方，默认经 OpenRouter 发给 Jev，也可走 TypeSafe 原生 API，并返回校准过的答案，另附命令行工具。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · fraserxu · `TS` · 调用点 [`src/providers/open-router.ts`](https://github.com/fraserxu/node-decision-model/blob/HEAD/src/providers/open-router.ts)，2026-12-09 模型阅读</sub>

- **[nu_plugin_jev](https://github.com/gleb-chipiga/nu_plugin_jev)** — Jev 的 Nushell 插件：jev ask 在一个请求里对同一状态提出多个命名问题，jev annotate 以有界流式方式对表格的每一行提问，构造器把 noul、choice 和 score 问题做成普通的 Nu 记录，演练模式无需密钥。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · gleb-chipiga · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/api/client.rs`](https://github.com/gleb-chipiga/nu_plugin_jev/blob/HEAD/src/api/client.rs)，2026-11-22 模型阅读</sub>

- **[OpenJev](https://github.com/lookski/openjev)** — 用对答案词元做掩码 logit softmax 的办法，把本地大模型变成 Jev 式的决策引擎，对外提供同样的 system_one 调用和本地 POST /v1/systemone 服务；同一接口也可以指向 OpenAI 兼容的 API，或 TypeSafe 托管的 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · lookski · `Py` · 引用文件 [`openjev/server.py`](https://github.com/lookski/openjev/blob/HEAD/openjev/server.py)，2026-11-10 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[OpenJev](https://github.com/xingwudao/OpenJev)** — OpenJev：受 Jev 启发、基于 TypeSafe.ai 理念的独立 System One 决策 API，提供 choice、score、noul 原语、本地模拟服务器以及 Python 和 TypeScript SDK。真实推理尚在计划中，与 TypeSafe AI 无关。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · xingwudao · `Py` · 引用文件 [`sdk/python/openjev/__init__.py`](https://github.com/xingwudao/OpenJev/blob/HEAD/sdk/python/openjev/__init__.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[origin-civilization](https://github.com/JacquesGariepy/ORIGIN-CIVILIZATION)** — AI 生命与文明模拟：每个决策都由 Jev 做出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · jacquesgariepy · `TS` · 调用点 [`legacy/source/providers.js`](https://github.com/JacquesGariepy/ORIGIN-CIVILIZATION/blob/HEAD/legacy/source/providers.js)，2026-09-22 阅读</sub>

- **[pi-classifier](https://github.com/abhishek944/astack/tree/main/packages/pi-classifier)** — Pi 扩展，用于带类型、带概率的决策：其 classify 工具把 choice、score 和是非问题发给一条已配置的决策路线，可选回退与对比；TypeSafe 的 Jev 是其内置提供方之一，此外还有 Microsoft、OpenAI、Perplexity、Sarvam、Liquid 和 Cloudflare。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · abhishek944 · `TS` · 调用点 [`packages/pi-classifier/src/config.ts`](https://github.com/abhishek944/astack/blob/HEAD/packages/pi-classifier/src/config.ts)，2026-12-24 模型阅读 · ⚠ `无许可证`</sub>

- **[PlayJev (MoeclubM)](https://github.com/MoeclubM/PlayJev)** — 一个用于编写 Jev 请求的可视化 IDE：组合 state、类型化问题和图片素材，预览并校验请求 JSON，经同源代理发送，再把答案读成可视化卡片。LLM 可以根据一句话起草整个请求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · MoeclubM · `JS` · 调用点 [`server/proxy.mjs`](https://github.com/MoeclubM/PlayJev/blob/HEAD/server/proxy.mjs)，2026-12-11 模型阅读</sub>

- **[protoc-gen-jev](https://github.com/bufbuild/protoc-gen-jev)** — Protobuf 插件：把 .proto 文件里定义的决策生成 Go、TypeScript 和 Python 的类型化 Jev 客户端。bool 字段变成 noul，数值字段变成按评分标准的 score，enum、字符串或路由 oneof 变成 choice，阈值写在 schema 选项里。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · bufbuild · `Go` · `TS` · `Py` · `choice` · `noul` · `score` · 调用点 [`pkg/jev/client.go`](https://github.com/bufbuild/protoc-gen-jev/blob/HEAD/pkg/jev/client.go)，2026-11-16 模型阅读</sub>

- **[Reading Jev](https://github.com/kuhung/understanding-jev)** — 一篇中英双语的 Jev 深度解读，基于一万多次 API 探测分析其延迟、校准和局限，附本地复现和生产部署建议；其在线演示经 OpenRouter 的决策 API，就你输入的文本向 Jev 提一道是非题、一道选择题和一道评分题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`文章` · kuhung · `JS` · `noul` · `choice` · `score` · 调用点 [`api/decide.js`](https://github.com/kuhung/understanding-jev/blob/HEAD/api/decide.js)，2026-12-05 模型阅读 · ⚠ `无许可证`</sub>

- **[ReflexBench](https://github.com/brida-ai/reflexbench)** — 面向 System One 决策引擎的开放基准：在冻结的 111 例困难集上，把同样的类型化 choice、score 和 noul 请求发给 Jev 和六个开源模型，分别报告准确率、校准、选项顺序稳定性和延迟；Jev 的原始准确率以 73% 领先。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · brida-ai · `Py` · `choice` · `score` · `noul` · 调用点 [`reflexbench/systemone_http.py`](https://github.com/brida-ai/reflexbench/blob/HEAD/reflexbench/systemone_http.py)，2026-11-10 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[rlcd-gateway](https://github.com/JimmyWesley/rlcd-gateway)** — 自托管的 Go 网关，面向编程智能体和 SDK 应用，提供路由、上下文裁剪和仪表盘；另有一个可直接替换的 /v1/systemone 代理，把每个请求原样转发给 Jev 或 open-rlcd，记录每个决定，按结果计算准确率和 ECE，还能把流量镜像给 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · JimmyWesley · `Go` · 调用点 [`gateway/internal/decisions/proxy.go`](https://github.com/JimmyWesley/rlcd-gateway/blob/HEAD/gateway/internal/decisions/proxy.go)，2026-11-14 模型阅读</sub>

- **[Rone](https://github.com/oteissonniere/rone)** — 不是 Jev：一个 Rust 命令行工具、MCP 服务器和本地网页控制台，把保存的预设转换成 Jev 结构的请求（一个状态加上带类型的 choice、score 和 noul 问题）并输出答案；它默认请求本地的 Laya 服务器，Jev、Clef 或任何兼容端点都是用户自行添加的配置档。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · oteissonniere · `Rs` · 引用文件 [`src/lib.rs`](https://github.com/oteissonniere/rone/blob/HEAD/src/lib.rs)，2026-12-24 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[Ru-Jev](https://github.com/beskvladimir-create/ru-jev)** — 一个以俄语为主的开源类型化决策模型，基于 3.07 亿参数的 mmBERT 编码器，可在 CPU 上运行，并附训练、评估和服务代码：服务端接受 Jev 的 POST /v1/systemone 请求（是非题、选择题和评分题）并在本地作答，文本不会离开主机。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · beskvladimir-create · `Py` · 引用文件 [`serve/app.py`](https://github.com/beskvladimir-create/ru-jev/blob/HEAD/serve/app.py)，2026-12-02 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[rust-sysone](https://github.com/zcoder-run/rust-sysone)** — 非官方的 System One Rust 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zcoder-run · `Rs` · 调用点 [`src/adapter/adapter_kind.rs`](https://github.com/zcoder-run/rust-sysone/blob/HEAD/src/adapter/adapter_kind.rs)，2026-11-05 模型阅读</sub>

- **[S1-Core](https://github.com/acbcore-labs/s1-core)** — 一个面向 Jev 等 System One 决策模型的 Python 运行框架：它把后端（托管的 /v1/systemone API、本地 MLX 或 ONNX 解码器、llama.cpp logit 提取器）包进一个确定性的控制循环，并配有失败即关闭的校准关卡。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · acbcore-labs · `Py` · 调用点 [`src/s1core/backends/typesafe.py`](https://github.com/acbcore-labs/s1-core/blob/HEAD/src/s1core/backends/typesafe.py)，2026-12-14 模型阅读</sub>

- **[s1_ruby](https://github.com/innocentdiaz/s1_ruby)** — 把 S1 模型的“测量”（以及随之而来的坍缩）变成 Ruby 的一个基本操作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · innocentdiaz · `Rb` · 调用点 [`lib/s1/providers/typesafe.rb`](https://github.com/innocentdiaz/s1_ruby/blob/HEAD/lib/s1/providers/typesafe.rb)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[s1flow](https://github.com/gotalab/s1flow)** — 一个工具包：在你自己的标注案例上衡量 Jev、Clef、d1 或 OpenAI Decisions API 等各个决策模型在所需准确率下能接手多少工作，再在你的应用中运行选定的配置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · gotalab · `Py` · 调用点 [`src/s1flow/client/providers/typesafe.py`](https://github.com/gotalab/s1flow/blob/HEAD/src/s1flow/client/providers/typesafe.py)，2026-12-23 模型阅读</sub>

- **[Sapho](https://github.com/agent-ix/sapho)** — 一个用于复合决策的 Rust 库和命令行工具：把一个决策拆成若干简单的是非题、选择题和评分题，逐一询问 Jev 等 System One 模型，再用你编写的规则组合答案并记录每个中间值；分层配置可把没把握的答案升级给更大的模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · agent-ix · `Rs` · `noul` · `choice` · `score` · 调用点 [`crates/sapho-jev/src/lib.rs`](https://github.com/agent-ix/sapho/blob/HEAD/crates/sapho-jev/src/lib.rs)，2026-12-06 模型阅读</sub>

- **[sqlite3-jev](https://github.com/mattn/sqlite3-jev)** — 在 SQL 中调用 TypeSafe Jev（或 tensai serve）的 SQLite 扩展。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · mattn · `C` · 调用点 [`jev.c`](https://github.com/mattn/sqlite3-jev/blob/HEAD/jev.c)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[sysone-bench](https://github.com/instax-dutta/sysone-bench)** — 首个独立的 System One 决策模型横评（Laya 对比 Jev）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · instax-dutta · `Py` · 调用点 [`runners/jev_runner.py`](https://github.com/instax-dutta/sysone-bench/blob/HEAD/runners/jev_runner.py)，2026-09-22 阅读</sub>

- **[System 1 Decision Benchmark](https://github.com/etsabary/system-1-decision-benchmark)** — 基准测试：1,456 道 choice 题，分 43 类（推理、路由、工具使用、权限等），交给各家决策模型（Jev 通过 OpenRouter 的 decisions API 参与）和通用 LLM，按配置报告准确率、延迟和成本，并有交互式报告。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · etsabary · `Py` · `choice` · 调用点 [`scripts/run_benchmark.py`](https://github.com/etsabary/system-1-decision-benchmark/blob/HEAD/scripts/run_benchmark.py)，2026-11-15 模型阅读</sub>

- **[System One for Delphi](https://github.com/danieleteti/systemone-delphi)** — 只有一个单元、仅依赖 RTL 的 Delphi System One 模型客户端：用链式构建器写出带类型的 Choice、Score、Noul 问题，答案带概率和置信度，可发往 Jev 的 /v1/systemone 或本地 Ollama 服务，也可通过适配器交给任何兼容 OpenAI 的聊天模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · danieleteti · `Pas` · `choice` · `score` · `noul` · 调用点 [`sources/SystemOne.Client.pas`](https://github.com/danieleteti/systemone-delphi/blob/HEAD/sources/SystemOne.Client.pas)，2026-11-26 模型阅读</sub>

- **[System One lab](https://github.com/baldellimtt/systemone-lab)** — 并非 Jev：一个动手学习系统一决策的实验项目，快速上手部分在本地运行开源的 Laya 模型，接口沿用 Jev 的 POST /v1/systemone 格式，附有三种原语、工单路由、智能体评审和阈值的示例，以及一个试验界面。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · baldellimtt · `Py` · 引用文件 [`jev_lab/client.py`](https://github.com/baldellimtt/systemone-lab/blob/HEAD/jev_lab/client.py)，2026-11-24 模型阅读 · ⚠ `并非 Jev 本身` `仅一次提交`</sub>

- **[system-one (asynq-io)](https://github.com/asynq-io/system-one)** — 一个厂商中立的 System One 模型 Python SDK，只有一个约定：ask(state, questions) 返回针对 noul、choice、score 的答案，因此换提供方只需改配置。它内置托管 Jev 和经 OpenRouter 调用 Jev 的预设。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · asynq-io · `Py` · 调用点 [`system_one/settings.py`](https://github.com/asynq-io/system-one/blob/HEAD/system_one/settings.py)，2026-12-13 模型阅读</sub>

- **[system-one (desplega-ai)](https://github.com/desplega-ai/system-one)** — 一个 TypeScript 库，为 System One 决策模型提供统一的类型化 API：把由文本、JSON、图片或音频组成的 state 连同是非题、选择题、评分题，经 OpenRouter、Vercel AI Gateway 或 TypeSafe 发给 Jev，也可发给其他服务；另附一个让决策模型对战小游戏的街机应用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · desplega-ai · `TS` · `noul` · `choice` · `score` · 调用点 [`packages/ai/src/providers.ts`](https://github.com/desplega-ai/system-one/blob/HEAD/packages/ai/src/providers.ts)，2026-12-01 模型阅读</sub>

- **[system-one for Hermes Agent](https://github.com/salismt/hermes-system-one)** — 一个 Hermes Agent 插件，把多家 System One 决策模型统一到一个工具后面：智能体提出类型化问题并得到校准概率，默认提供方为 Jev。切换到 Liquid、Upstage、Azure 或本地 Ollama 模型只需改设置，每次调用前都会检查花费上限。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · salismt · `Py` · 调用点 [`system_one/providers.py`](https://github.com/salismt/hermes-system-one/blob/HEAD/system_one/providers.py)，2026-12-19 模型阅读</sub>

- **[system-one-adapter-rust](https://github.com/codeitlikemiley/system-one-adapter-rust)** — 官方 system-one-adapter 的 Rust 移植（用 LLM 支撑 system_one 评估）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · codeitlikemiley · `Rs` · 调用点 [`src/client.rs`](https://github.com/codeitlikemiley/system-one-adapter-rust/blob/HEAD/src/client.rs)，2026-09-22 阅读</sub>

- **[system2](https://github.com/jhartquist/system2)** — 一个非官方、符合 Rust 习惯的 Jev System One API SDK：问题和 state 可以是普通字符串，也可以由你自己的枚举、结构体和图片构建，每个答案都会连同概率返回你传入的值。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · jhartquist · `Rs` · `noul` · `choice` · `score` · 调用点 [`system2/src/client.rs`](https://github.com/jhartquist/system2/blob/HEAD/system2/src/client.rs)，2026-11-29 模型阅读</sub>

- **[SystemOne Decisions](https://github.com/bartczernicki/SystemOneDecisionsConsole)** — 一个包含 20 个业务决策示例（工单分派、理赔分诊、艾森豪威尔矩阵、二项分布和泊松二项分布的转化预测）的 .NET 控制台程序，把 System One 请求发给 Microsoft Foundry 上的 Decision-1.1 或本地 LM Studio 模型，把 Decisions API 请求发给 GPT-6-Luna。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · bartczernicki · `C#` · 引用文件 [`SystemOneDecisionsConsole/Models/SystemOneModels.cs`](https://github.com/bartczernicki/SystemOneDecisionsConsole/blob/HEAD/SystemOneDecisionsConsole/Models/SystemOneModels.cs)，2026-12-03 模型阅读 · ⚠ `并非 Jev 本身` `无许可证`</sub>

- **[SystemOneDotNet](https://github.com/daniel-nordstein/SystemOneDotNet)** — TypeSafe System One（Jev）的 .NET 客户端：输入带类型的问题，输出带概率与置信度的类型化答案。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · jabbakadabra · `C#` · 调用点 [`samples/SystemOneDotNet.Sample/Program.cs`](https://github.com/daniel-nordstein/SystemOneDotNet/blob/HEAD/samples/SystemOneDotNet.Sample/Program.cs)，2026-09-24 阅读</sub>

- **[SystemOneDSL (Elixir)](https://github.com/boxxxie/jev_dsl)** — 一个编译期 Elixir 宏 DSL，用于声明选择、打分和是非问题及契约，带内容寻址缓存和基于 ReqLLM evaluation 的执行器；默认模型是 Jev，也可选择其他提供方的决策模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · boxxxie · `Ex` · 调用点 [`lib/system_one_dsl/runner.ex`](https://github.com/boxxxie/jev_dsl/blob/HEAD/lib/system_one_dsl/runner.ex)，2026-12-30 模型阅读</sub>

- **[taurus-jev-sdk-go](https://github.com/KKloudTarus/taurus-jev-sdk-go)** — 非官方的 Go Jev 客户端，除标准库外没有依赖：把带类型的 noul、choice、score 问题发往 /v1/systemone；缺少必填字段的响应会被拒绝而不是强行转换，API 密钥在错误和日志中被遮蔽，重定向时绝不发送 bearer token。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · KKloudTarus · `Go` · `noul` · `choice` · `score` · 调用点 [`jev.go`](https://github.com/KKloudTarus/taurus-jev-sdk-go/blob/HEAD/jev.go)，2026-11-18 模型阅读</sub>

- **[ThinkThen](https://github.com/botassembly/thinkthen)** — 命令行工具，附带 13 种语言的 SDK 以及 DuckDB、SQLite 和 PostgreSQL 扩展，提供十个处理文本的函数，例如 decide、choose、tag、score、rank 和 find，每个都以 noul、choice 或 score 发给 Jev；decide 输出 true、false，或在两条阈值之间输出 unsure。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · botassembly · `Rs` · `noul` · `choice` · `score` · 调用点 [`crates/thinkthen/src/core/adapter/systemone.rs`](https://github.com/botassembly/thinkthen/blob/HEAD/crates/thinkthen/src/core/adapter/systemone.rs)，2026-11-09 模型阅读</sub>

- **[tinyjevclient](https://github.com/tinyhumansai/tinydecisionmodels)** — Rust 版的 Jev 集成。 <sub>(机翻)</sub>
  <sub>`平台集成` · tinyhumansai · `Rs` · 调用点 [`crates/tinyjevclient/src/client/test.rs`](https://github.com/tinyhumansai/tinydecisionmodels/blob/HEAD/crates/tinyjevclient/src/client/test.rs)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[Tracing Jev calls with Langfuse](https://langfuse.com/integrations/model-providers/typesafe)** — 目前唯一有 Jev 专用可观测性的平台：一个 OpenInference instrumentor，通过 OpenTelemetry 追踪每次决策调用。
  <sub>`平台集成` · `Py` · `choice` · `score` · `noul`</sub>

- **[Trio-Spark](https://github.com/machinefi/trio-spark)** — MachineFi 托管决策模型的公开仓库：该模型针对文本、图片或短视频状态，从两到八个动作中挑出最佳的一个，并接受 Jev 的 POST /v1/systemone 请求格式；仓库里有 API 客户端和工单分流、评论审核等演示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · machinefi · `Py` · 引用文件 [`demos/comment-bouncer/run.py`](https://github.com/machinefi/trio-spark/blob/HEAD/demos/comment-bouncer/run.py)，2026-11-11 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[tryjev](https://github.com/sugarforever/tryjev)** — Jev 的在线试用页：提供预设场景、可编辑的状态和类型化的 noul、choice、score 问题，显示带概率的答案；用你自己的密钥经 OpenRouter、Vercel AI Gateway 或 TypeSafe API 发送。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sugarforever · `TS` · `noul` · `choice` · `score` · 调用点 [`src/lib/server/providers.ts`](https://github.com/sugarforever/tryjev/blob/HEAD/src/lib/server/providers.ts)，2026-11-10 模型阅读</sub>

- **[typesafe](https://github.com/mattneel/typesafe)** — 地道的 Elixir 版 TypeSafe AI API 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · mattneel · `Ex` · 调用点 [`lib/typesafe/req.ex`](https://github.com/mattneel/typesafe/blob/HEAD/lib/typesafe/req.ex)，2026-09-24 阅读</sub>

- **[TypeSafe AI Jev now available on AI Gateway](https://vercel.com/changelog/typesafe-ai-jev-now-available-on-ai-gateway)** — Vercel 在 AI Gateway 上线 Jev 的公告，附 experimental_evaluate 示例，模型串为 typesafe-ai/jev。
  <sub>`平台集成` · `TS` · `noul`</sub>

- **[TypeSafe AI SDK for Go](https://github.com/captain-corgi/typesafe-sdk-go)** — TypeSafe API 的社区版 Go SDK：没有运行时依赖（只用标准库），功能与 Python SDK 0.7.5 对齐；一次请求即可就任意 state（包括图片）提出类型化的 noul、choice 和 score 问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · captain-corgi · `Go` · `noul` · `choice` · `score` · 调用点 [`client.go`](https://github.com/captain-corgi/typesafe-sdk-go/blob/HEAD/client.go)，2026-11-08 模型阅读</sub>

- **[TypeSafe C++ SDK](https://github.com/pewriebontal/typesafe-sdk-cpp)** — TypeSafe System One API 的 C++20 SDK：通过构建器从 TYPESAFE_API_KEY 或为 OpenRouter 配置客户端，Choice、Score、Noul 问题都有类型，答案以字段形式返回；可同步或以 future 方式向 Jev 发送请求，并列出账户的模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · pewriebontal · `C++` · `choice` · `score` · `noul` · 调用点 [`src/client.cpp`](https://github.com/pewriebontal/typesafe-sdk-cpp/blob/HEAD/src/client.cpp)，2026-11-20 模型阅读</sub>

- **[TypeSafe for Rust](https://github.com/phiat/typesafe-rust-sdk)** — 一个非官方的 Jev System One API Rust 客户端，沿用官方 Python SDK 的环境变量、默认值、重试策略和错误类型：异步和阻塞客户端发送一个 state 和具名的是非题、选择题、评分题，返回带概率的类型化答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · phiat · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/request.rs`](https://github.com/phiat/typesafe-rust-sdk/blob/HEAD/src/request.rs)，2026-11-30 模型阅读</sub>

- **[TypeSafe models in Pydantic AI](https://pydantic.dev/docs/ai/models/typesafe/)** — Pydantic AI 的一方支持：用 typesafe:jev-latest 这个模型串、配 output_type=bool 建 Agent。
  <sub>`平台集成` · `Py`</sub>

- **[TypeSafe Unofficial CLI](https://github.com/gajaguar/typesafe-cli)** — 一个非官方的 TypeSafe System One 模型命令行工具，可经 TypeSafe 或 OpenRouter 使用，基于 typesafe-sdk 构建：把状态和你的问题发给 Jev，支持批处理，并输出类型化的答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · gajaguar · `Py` · 调用点 [`src/typesafe_unofficial_cli/runtime/client_factory.py`](https://github.com/gajaguar/typesafe-cli/blob/HEAD/src/typesafe_unofficial_cli/runtime/client_factory.py)，2026-12-28 模型阅读</sub>

- **[TypeSafe Use Case Lab](https://github.com/chaitanya-y/typesafe-jev-workflows)** — 一个本地应用，包含 32 个根据 TypeSafe 用例地图改编的小型可运行示例：每个示例都有可编辑字段、工作流代码和范围说明，可在不调用 API 的情况下用预写的样例回答预览，添加密钥后则调用 Jev 运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · chaitanya-y · `JS` · `choice` · `score` · `noul` · 调用点 [`engine.mjs`](https://github.com/chaitanya-y/typesafe-jev-workflows/blob/HEAD/engine.mjs)，2026-12-22 模型阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[typesafe-ai-go](https://github.com/kisshan13/typesafe-ai-go)** — 社区维护的 TypeSafe AI System One 评估 API 的 Go SDK，支持带类型的问题、流式构建器与重试。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · kisshan13 · `Go` · 调用点 [`types.go`](https://github.com/kisshan13/typesafe-ai-go/blob/HEAD/types.go)，2026-09-24 阅读</sub>

- **[typesafe-ai-java](https://github.com/jamilxt/typesafe-ai-java)** — 社区维护的 TypeSafe AI System One（Jev）API 的 Java SDK，并非 TypeSafe 官方产品。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · jamilxt · `Java` · 调用点 [`typesafe-ai-java-core/src/main/java/ai/typesafe/TypeSafeClient.java`](https://github.com/jamilxt/typesafe-ai-java/blob/HEAD/typesafe-ai-java-core/src/main/java/ai/typesafe/TypeSafeClient.java)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-ai-php](https://github.com/sanmai/typesafe-ai-php)** — Jev 的 PHP SDK：提供 TypeSafeClient、用于构建状态和类型化问题的链式 SystemOneRequest，以及按问题 ID 索引的 SystemOneResult。支持 PHP 8.2 及以上，通过 Composer 安装。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · sanmai · `PHP` · 调用点 [`src/TypeSafeClient.php`](https://github.com/sanmai/typesafe-ai-php/blob/HEAD/src/TypeSafeClient.php)，2026-10-24 模型阅读</sub>

- **[typesafe-ai-php-client](https://github.com/basi/typesafe-ai-php-client)** — 一个 TypeSafe System One API 的 PHP 客户端：发送状态和命名的是非、选择或打分问题，读取每个答案及其校准概率；请求和响应均为类型化，POST 默认不重试，并附带测试辅助工具。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · basi · `PHP` · 调用点 [`src/Client.php`](https://github.com/basi/typesafe-ai-php-client/blob/HEAD/src/Client.php)，2026-12-28 模型阅读</sub>

- **[typesafe-ai-rails](https://github.com/GenieRobot/typesafe-ai-rails)** — TypeSafe AI System One API 的社区版 Rails 集成，基于社区 typesafe-sdk gem：提供 Rails 配置、持久化的用量与成本记录，以及针对 Choice 和 Score 答案的可选置信度策略。 <sub>(机翻)</sub>
  <sub>`SDK` · genierobot · `Rb` · 调用点 [`lib/typesafe/rails/client.rb`](https://github.com/GenieRobot/typesafe-ai-rails/blob/HEAD/lib/typesafe/rails/client.rb)，2026-09-24 阅读</sub>

- **[typesafe-ai-rs](https://github.com/gilljon/typesafe-ai-rs)** — 独立的 Rust SDK，同时提供异步与阻塞两种形式。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · gilljon · `Rs` · 调用点 [`src/lib.rs`](https://github.com/gilljon/typesafe-ai-rs/blob/HEAD/src/lib.rs)，2026-09-22 阅读</sub>

- **[typesafe-ai-ruby](https://github.com/hnegishi/typesafe-ai-ruby)** — System One API 的 Ruby 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · hnegishi · `Rb` · 调用点 [`lib/typesafe/constants.rb`](https://github.com/hnegishi/typesafe-ai-ruby/blob/HEAD/lib/typesafe/constants.rb)，2026-09-22 阅读</sub>

- **[typesafe-ai-sdk (Rust)](https://github.com/aoprisan/typesafe-ai-rust-sdk)** — 一个非官方的 Jev System One API Rust 客户端，沿用官方 Python SDK 的配置、重试和错误处理：发送一个 state 和具名的是非题、选择题、评分题，取回类型化答案；提供异步和阻塞客户端，以及用于评分细则的派生宏。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · aoprisan · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/client.rs`](https://github.com/aoprisan/typesafe-ai-rust-sdk/blob/HEAD/src/client.rs)，2026-11-29 模型阅读</sub>

- **[typesafe-client](https://github.com/JedimEmO/typesafe-client)** — 非官方的类型化异步 Rust 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · jedimemo · `Rs` · 调用点 [`crates/typesafe-client/src/client/mod.rs`](https://github.com/JedimEmO/typesafe-client/blob/HEAD/crates/typesafe-client/src/client/mod.rs)，2026-09-22 阅读</sub>

- **[typesafe-client (Go and Rust)](https://github.com/haileyok/typesafe-client)** — 非官方的 System One API 客户端，提供 Go（仅用标准库）和 Rust 两个版本：支持类型化的 noul、choice、score 问题，沿用官方 SDK 的重试策略，带请求 ID 的类型化错误、响应校验、GET /v1/models 以及网关支持。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · haileyok · `Go` · `Rs` · `noul` · `choice` · `score` · 调用点 [`go/typesafe.go`](https://github.com/haileyok/typesafe-client/blob/HEAD/go/typesafe.go)，2026-10-24 模型阅读</sub>

- **[TypeSafe-compatible API on Vercel AI Gateway](https://vercel.com/docs/ai-gateway/sdks-and-apis/typesafe)** — 只改一个 baseURL 就能把官方 TypeSafe SDK 指向 Vercel，也可以直接用 cURL 调网关的 systemone 端点。
  <sub>`平台集成` · `TS` · `sh` · `noul`</sub>

- **[typesafe-go](https://github.com/zhirschtritt/typesafe-go)** — 地道的 Go SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · zhirschtritt · `Go` · 调用点 [`client.go`](https://github.com/zhirschtritt/typesafe-go/blob/HEAD/client.go)，2026-09-22 阅读</sub>

- **[typesafe-go](https://github.com/cole-gillespie/typesafe-go)** — TypeSafe AI 的非官方 Go SDK，支持带类型的答案、重试和 context。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · cole-gillespie · `Go` · 调用点 [`client.go`](https://github.com/cole-gillespie/typesafe-go/blob/HEAD/client.go)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[typesafe-go](https://github.com/Nibir1/typesafe-go)** — 零依赖的社区 Go SDK，还带一个静态分析器，能在编译期指出设计不良的问题。
  <sub>`SDK` · Nibir1 · `Go` · `choice` · `score` · `noul` · 调用点 [`cmd/typesafe/main.go`](https://github.com/Nibir1/typesafe-go/blob/HEAD/cmd/typesafe/main.go)，2026-09-22 阅读 · ⚠ `代码未实测`</sub>

- **[typesafe-go](https://github.com/Shubham510/typesafe-go)** — TypeSafe AI System One API（Jev）的非官方 Go SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · shubham510 · `Go` · 调用点 [`client.go`](https://github.com/Shubham510/typesafe-go/blob/HEAD/client.go)，2026-09-24 阅读</sub>

- **[typesafe-java](https://github.com/dfa1/typesafe-java)** — 一个面向 TypeSafe API 的 Java 21 客户端和 CLI：发送状态及 noul、choice、score 问题，取回类型化回答；另有本地客户端，可改在 CPU 上运行 Laya、Clef 或小型 Qwen 模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · dfa1 · `Java` · 调用点 [`client-http/src/main/java/io/github/dfa1/typesafe/client/http/DefaultTypeSafeClient.java`](https://github.com/dfa1/typesafe-java/blob/HEAD/client-http/src/main/java/io/github/dfa1/typesafe/client/http/DefaultTypeSafeClient.java)，2026-12-23 模型阅读</sub>

- **[typesafe-jev (Ruby)](https://github.com/dtheofr/typesafe-jev-ruby)** — 一个无运行时依赖的 Ruby 版 Jev 客户端：通过 Net::HTTP 把 state 和是非题、选择题、评分题发送到 TypeSafe 的 System One API，为纯 Ruby 或 Rails 返回类型化的概率答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · dtheofr · `Rb` · `noul` · `choice` · `score` · 调用点 [`lib/typesafe/client.rb`](https://github.com/dtheofr/typesafe-jev-ruby/blob/HEAD/lib/typesafe/client.rb)，2026-12-08 模型阅读</sub>

- **[typesafe-rs](https://github.com/AbdelStark/typesafe-rs)** — 以延迟为先的 System One Rust SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · abdelstark · `Rs` · 调用点 [`crates/typesafe-rs-mock/src/lib.rs`](https://github.com/AbdelStark/typesafe-rs/blob/HEAD/crates/typesafe-rs-mock/src/lib.rs)，2026-09-22 阅读</sub>

- **[typesafe-sdk](https://github.com/joshmn/typesafe-sdk)** — typesafe.ai 的 Ruby 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · joshmn · `Rb` · 调用点 [`lib/typesafe/sdk.rb`](https://github.com/joshmn/typesafe-sdk/blob/HEAD/lib/typesafe/sdk.rb)，2026-09-22 阅读</sub>

- **[typesafe-sdk](https://github.com/binnash/typesafe-sdk)** — 面向 TypeSafe AI JEV 模型系列的 PHP 与 Laravel SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · binnash · `PHP` · 调用点 [`config/typesafe.php`](https://github.com/binnash/typesafe-sdk/blob/HEAD/config/typesafe.php)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-sdk](https://github.com/typesafe-sdk-csharp/typesafe-sdk)** — TypeSafe AI 的非官方 .NET SDK，发布在 NuGet 上，提供确定性的问题构建与高吞吐的验证。 <sub>(机翻)</sub>
  <sub>`SDK` · typesafe-sdk-csharp · `C#` · 调用点 [`src/TypeSafe.AI/TypeSafeClientOptions.cs`](https://github.com/typesafe-sdk-csharp/typesafe-sdk/blob/HEAD/src/TypeSafe.AI/TypeSafeClientOptions.cs)，2026-09-24 阅读</sub>

- **[typesafe-sdk-dotnet](https://github.com/hardkoded/typesafe-sdk-dotnet)** — TypeSafe AI 客户端 SDK 的非官方 .NET 移植（带类型的问题与答案）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · hardkoded · `C#` · 调用点 [`src/TypeSafe.AI.Sdk/TypeSafeClient.cs`](https://github.com/hardkoded/typesafe-sdk-dotnet/blob/HEAD/src/TypeSafe.AI.Sdk/TypeSafeClient.cs)，2026-09-24 阅读</sub>

- **[typesafe-sdk-go](https://github.com/Tangerg/typesafe-sdk-go)** — Go SDK —— 类型化问题进，概率分布出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · tangerg · `Go` · 调用点 [`client.go`](https://github.com/Tangerg/typesafe-sdk-go/blob/HEAD/client.go)，2026-09-22 阅读</sub>

- **[typesafe-sdk-go](https://github.com/dwisiswant0/typesafe-sdk-go)** — TypeSafe AI 的 Go SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · dwisiswant0 · `Go` · 调用点 [`client.go`](https://github.com/dwisiswant0/typesafe-sdk-go/blob/HEAD/client.go)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[typesafe-sdk-go](https://github.com/SergeAx/typesafe-sdk-go)** — TypeSafe.AI 的 Go SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · sergeax · `Go` · 调用点 [`config.go`](https://github.com/SergeAx/typesafe-sdk-go/blob/HEAD/config.go)，2026-09-24 阅读</sub>

- **[typesafe-sdk-go](https://github.com/valksor/typesafe-sdk-go)** — TypeSafe AI System One API 的非官方 Go SDK，与官方 JS 和 Python SDK 一一对应，与 TypeSafe AI 无关。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · valksor · `Go` · 调用点 [`client.go`](https://github.com/valksor/typesafe-sdk-go/blob/HEAD/client.go)，2026-09-24 阅读</sub>

- **[typesafe-sdk-kotlin](https://github.com/ufec/typesafe-sdk-kotlin)** — TypeSafe AI 的 Kotlin SDK，移植自官方 JavaScript SDK，并记录了与原版的差异；针对一段文本提出带类型的问题，得到带类型的答案。 <sub>(机翻)</sub>
  <sub>`SDK` · ufec · `Kt` · 调用点 [`src/commonMain/kotlin/me/ethanxu/typesafe/sdk/TypeSafeClient.kt`](https://github.com/ufec/typesafe-sdk-kotlin/blob/HEAD/src/commonMain/kotlin/me/ethanxu/typesafe/sdk/TypeSafeClient.kt)，2026-09-24 阅读</sub>

- **[typesafe-sdk-php](https://github.com/Fox-Islam/typesafe-sdk-php)** — TypeSafe API 的非官方 PHP 库。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · fox-islam · `PHP` · 调用点 [`src/TypeSafe.php`](https://github.com/Fox-Islam/typesafe-sdk-php/blob/HEAD/src/TypeSafe.php)，2026-09-24 阅读</sub>

- **[typesafe-sdk-php](https://github.com/valksor/typesafe-sdk-php)** — TypeSafe AI System One API 的非官方 PHP SDK，与官方 JS 和 Python SDK 一一对应，与 TypeSafe AI 无关。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · valksor · `PHP` · 调用点 [`src/Client.php`](https://github.com/valksor/typesafe-sdk-php/blob/HEAD/src/Client.php)，2026-09-24 阅读</sub>

- **[typesafe-sdk-ruby](https://github.com/afurm/typesafe-sdk-ruby)** — TypeSafe AI API（Jev 模型）的非官方 Ruby SDK：带类型的问题、重试与类型化错误。社区移植版。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · afurm · `Rb` · 调用点 [`lib/typesafe/sdk/client.rb`](https://github.com/afurm/typesafe-sdk-ruby/blob/HEAD/lib/typesafe/sdk/client.rb)，2026-09-24 阅读</sub>

- **[typesafe-sdk-rust](https://github.com/codeitlikemiley/typesafe-sdk-rust)** — TypeSafe AI API 的 Rust SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · codeitlikemiley · `Rs` · 调用点 [`src/client.rs`](https://github.com/codeitlikemiley/typesafe-sdk-rust/blob/HEAD/src/client.rs)，2026-09-22 阅读</sub>

- **[typesafe-sdk-swift](https://github.com/alterhq/typesafe-sdk-swift)** — 非官方的 Swift 客户端库。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · alterhq · `Swift` · 调用点 [`Sources/TypeSafe/TypeSafeClient.swift`](https://github.com/alterhq/typesafe-sdk-swift/blob/HEAD/Sources/TypeSafe/TypeSafeClient.swift)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[typesafe-sdk-swift](https://github.com/InsaneArts/typesafe-sdk-swift)** — TypeSafe AI 的 Swift SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · insanearts · `Swift` · 调用点 [`Sources/TypeSafe/Client.swift`](https://github.com/InsaneArts/typesafe-sdk-swift/blob/HEAD/Sources/TypeSafe/Client.swift)，2026-09-24 阅读</sub>

- **[typesafe-sdk-swift](https://github.com/marandaneto/typesafe-sdk-swift)** — typesafe-sdk-js 与 typesafe-sdk-python 的 Swift 移植版。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · marandaneto · `Swift` · 调用点 [`Sources/TypeSafe/TypeSafeClient.swift`](https://github.com/marandaneto/typesafe-sdk-swift/blob/HEAD/Sources/TypeSafe/TypeSafeClient.swift)，2026-09-24 阅读</sub>

- **[typesafe-ui](https://github.com/TypeSafeAI/typesafe-ui)** — shadcn 风格的可复用组件与区块，用于接入 TypeSafe AI。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bunsdev · `TS` · 调用点 [`apps/web/components/demos.tsx`](https://github.com/TypeSafeAI/typesafe-ui/blob/HEAD/apps/web/components/demos.tsx)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[typesafe4s](https://github.com/gruggiero/typesafe4s)** — 一个面向 TypeSafe System One API 的 Scala 3 SDK：发送 state 和类型化问题，取回带概率的类型化答案，内含线路编解码、重试、批处理、JSON 适配器，以及适配多种效果系统后端的门面。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · gruggiero · `Scala` · 调用点 [`typesafe4s-client/shared/src/main/scala/typesafe4s/client/TypesafeConfig.scala`](https://github.com/gruggiero/typesafe4s/blob/HEAD/typesafe4s-client/shared/src/main/scala/typesafe4s/client/TypesafeConfig.scala)，2026-12-12 模型阅读</sub>

- **[typesafe_ai](https://github.com/hfiguera/typesafe_ai)** — TypeSafe AI 的 Elixir 客户端，提供带类型的响应和有界并发。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · hfiguera · `Ex` · 调用点 [`bench/recorded/tail-investigation/versions/async-timers/lib/typesafe/client.ex`](https://github.com/hfiguera/typesafe_ai/blob/HEAD/bench/recorded/tail-investigation/versions/async-timers/lib/typesafe/client.ex)，2026-09-24 阅读</sub>

- **[typesafe_ai](https://github.com/typesend/typesafe_ai)** — 面向 TypeSafe AI 及其 Jev System One 模型的带类型 Elixir 客户端，提供离线测试桩、并发扇出与原子化结果。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · typesend · `Ex` · 调用点 [`lib/typesafe_api/client.ex`](https://github.com/typesend/typesafe_ai/blob/HEAD/lib/typesafe_api/client.ex)，2026-09-24 阅读</sub>

- **[typesafe_sdk (Elixir)](https://github.com/nshkrdotcom/typesafe_sdk)** — 官方 SDK 的 Elixir 移植。
  <sub>`SDK` · nshkrdotcom · `Ex` · 调用点 [`codegen/typesafe_sdk/codegen/source/openapi.ex`](https://github.com/nshkrdotcom/typesafe_sdk/blob/HEAD/codegen/typesafe_sdk/codegen/source/openapi.ex)，2026-09-22 阅读</sub>

- **[typesafe_sdk_ex](https://github.com/vinnie357/typesafe_sdk_ex)** — 基于 Req 的 Elixir 版 TypeSafe AI SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · vinnie357 · `Ex` · 调用点 [`lib/type_safe.ex`](https://github.com/vinnie357/typesafe_sdk_ex/blob/HEAD/lib/type_safe.ex)，2026-09-22 阅读</sub>

- **[typesafeai-go](https://github.com/chez-shanpu/typesafeai-go)** — TypeSafe AI API 的 Go SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · chez-shanpu · `Go` · 调用点 [`systemone.go`](https://github.com/chez-shanpu/typesafeai-go/blob/HEAD/systemone.go)，2026-09-22 阅读</sub>

- **[typesafeai.net](https://github.com/Hawxy/TypeSafeAI.Net)** — 面向 TypeSafe AI 平台的 .NET SDK。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · hawxy · `C#` · 调用点 [`src/TypeSafeAI.Extensions.AI/Evaluation/TypeSafeEvaluator.cs`](https://github.com/Hawxy/TypeSafeAI.Net/blob/HEAD/src/TypeSafeAI.Extensions.AI/Evaluation/TypeSafeEvaluator.cs)，2026-09-22 阅读</sub>

- **[TypeSafeSharp](https://github.com/sanamhub/typesafe-dotnet)** — NuGet 上的 TypeSafe System One API 和 Jev 非官方 .NET 客户端，支持 netstandard2.0 和 net10.0，沿用官方 SDK 的重试、错误和密钥处理方式，提供类型化的 choice、score 和 noul 答案、批处理、依赖注入和 OpenTelemetry 追踪。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · sanamhub · `C#` · `choice` · `score` · `noul` · 调用点 [`src/TypeSafeSharp/TypeSafeClient.cs`](https://github.com/sanamhub/typesafe-dotnet/blob/HEAD/src/TypeSafeSharp/TypeSafeClient.cs)，2026-11-11 模型阅读</sub>

- **[Typewright](https://github.com/Jev-Engineering/TypeWright)** — 面向类型化 Jev 决策的声明式编译器：你用 YAML 声明状态、决策和带标签的样例，它用 DSPy 和 GEPA 搜索提示词，在另一份数据上拟合 noul 阈值、score 分界和复核门槛，再冻结成带校验和的 JSON 程序，由轻量运行时发给 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Jev-Engineering · `Py` · `noul` · `choice` · `score` · 调用点 [`src/typewright/backends.py`](https://github.com/Jev-Engineering/TypeWright/blob/HEAD/src/typewright/backends.py)，2026-11-09 模型阅读 · ⚠ `代码未实测`</sub>

- **[Unofficial TypeSafe.ai .NET SDK](https://github.com/laurentkempe/typesafejevplayground)** — TypeSafe JavaScript SDK 的非官方 .NET 移植版（C# 15、System.Text.Json、无运行时依赖），向 Jev 的 /v1/systemone 发送类型化的 noul、choice 和 score 问题，附带一个 MCP 服务器示例；是作者系列博客文章背后的代码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · laurentkempe · `C#` · `noul` · `choice` · `score` · 调用点 [`src/TypeSafe/TypeSafeClient.cs`](https://github.com/laurentkempe/typesafejevplayground/blob/HEAD/src/TypeSafe/TypeSafeClient.cs)，2026-11-08 模型阅读 · ⚠ `无许可证` `疑似 AI 生成`</sub>

- **[Verdict](https://github.com/Manavarya09/verdict)** — 小型多语言决策模型（默认模型 1.18 亿参数，CPU 即可运行），提供 choose、score 和 check 调用；服务器接受 Jev 的 POST /v1/systemone 请求格式，现有集成改个 base URL 就能切换；还支持用你自己的标注训练。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · Manavarya09 · `Py` · 引用文件 [`src/verdict/server.py`](https://github.com/Manavarya09/verdict/blob/HEAD/src/verdict/server.py)，2026-11-11 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[verdict4s](https://github.com/softinio/verdict4s)** — 一个面向类型化决策模型（Jev 和 OpenAI Decisions）的 Scala 3 客户端，可同时构建到 JVM 和 Scala.js：关于程序状态的同一组类型化选择、打分和是非问题可用于任一供应商。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · softinio · `Scala` · 调用点 [`verdict4s-core/src/jev/JevVendor.scala`](https://github.com/softinio/verdict4s/blob/HEAD/verdict4s-core/src/jev/JevVendor.scala)，2027-01-01 模型阅读</sub>

- **[Wald-4B](https://github.com/org2AI/wald-4b)** — 从 Qwen 微调的开源 4B 决策模型：从选项字母的 logit 读出每个选项的概率，只在不确定时短暂思考，能读图片，在你自己的 GPU 上提供 Jev 的 POST /v1/systemone 请求格式，另有供 llama.cpp 使用的 GGUF 版本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · org2AI · `Py` · 引用文件 [`server/src/wald_serve/native.py`](https://github.com/org2AI/wald-4b/blob/HEAD/server/src/wald_serve/native.py)，2026-11-10 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[warp-sys-one](https://github.com/fini/warped-sys1-lab)** — 本地 Jev 实验工作台：每个实验是一个 JSON 文件，包含 state 和 noul、choice 或 score 问题，以及输入、文件变量和用例。通过 SvelteKit 界面或命令行把每个用例发给 Jev，显示概率并对比历史运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fini · `TS` · `noul` · `choice` · `score` · 调用点 [`src/lib/server/runner.ts`](https://github.com/fini/warped-sys1-lab/blob/HEAD/src/lib/server/runner.ts)，2026-11-16 模型阅读 · ⚠ `无许可证`</sub>

- **[what-is-jev](https://github.com/tunahanshn09/what-is-jev)** — 关于 TypeSafe AI Jev（System One）的独立、有来源的研究，包含对 947 个公开仓库的评分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · g0runmezadam · `Py`</sub>

- **[zh-decision-bench](https://github.com/CodyQin/zh-decision-bench)** — 面向中文任务的决策模型校准基准（语音和客服路由、紧急程度、诈骗识别、上报）：向 Jev 和开源模型提出 choice、noul、score 问题，报告准确率、校准误差、选项顺序翻转率和繁体中文翻转率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · CodyQin · `Py` · `choice` · `noul` · `score` · 调用点 [`src/jev_adapter.py`](https://github.com/CodyQin/zh-decision-bench/blob/HEAD/src/jev_adapter.py)，2026-11-15 模型阅读</sub>

- **[zio-decisions](https://github.com/jamesward/zio-decisions)** — 面向决策模型的 Scala 3 与 ZIO 库：一次往返提出类型化的 noul、choice 和 score 问题并得到带类型的概率答案，支持可组合的中间件，以及由决策模型选择每一步的智能体循环；其 TypeSafe 提供方把问题发给 Jev（默认 jev-latest）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · jamesward · `Scala` · `noul` · `choice` · `score` · 调用点 [`src/main/scala/com/jamesward/zio_decisions/typesafe/TypeSafe.scala`](https://github.com/jamesward/zio-decisions/blob/HEAD/src/main/scala/com/jamesward/zio_decisions/typesafe/TypeSafe.scala)，2026-12-10 模型阅读</sub>

- **[awesome-jev (heyjunpenn)](https://github.com/heyjunpenn/awesome-jev)** — 覆盖最广的同类目录：数百个项目、六种语言，且它的 README 本身就是被解析的数据源。
  <sub>`开源项目` · ★1k+ · heyjunpenn</sub>

- **[awesome-jev (yibie)](https://github.com/yibie/awesome-jev)** — 目前这个领域里 star 数最高的同类目录。
  <sub>`开源项目` · ★1k+ · ⚠ `无许可证`</sub>

- **[awesome-jev-projects](https://github.com/logicrw/awesome-jev-projects)** — 一个同类目录，主打生态广度：来源锚定到具体 commit、四语 README、以及一个生成式站点。
  <sub>`开源项目` · ★100+ · logicrw</sub>

- **[A new kind of AI model from a ChatGPT inventor is thrilling developers](https://techcrunch.com/2026/09/18/a-new-kind-of-ai-model-from-a-chatgpt-inventor-is-thrilling-developers/)** — 唯一一篇引用了开发者一手说法（而非厂商数字）的发布报道，其中还提醒：解释阈值的责任现在落在你自己头上。
  <sub>`文章` · Tim Fernholz</sub>

- **[AI model "Jev" to make machines decide faster](https://www.heise.de/en/news/AI-model-Jev-to-make-machines-decide-faster-11457071.html)** — 重点落在可解释性的缺失 —— 模型不给出语言层面的理由 —— 以及所有已公布基准都出自厂商自己。
  <sub>`文章` · Tomislav Bezmalinović</sub>

- **[Decision Models](https://decisionmodels.io)** — 托管 API，接受 Jev 的 POST /v1/systemone 请求格式，用开源模型（s1-fast、s1-pro、reax-1.5；s1-vision 和 reax-1.5 还可接收一张图片）回答 noul、choice 和 score 问题并返回概率；提供欧盟层级，输入每百万 token 起价 0.032 美元，输出免费。 <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · Florian Standhartinger · ⚠ `并非 Jev 本身` `作者自荐`</sub>

- **[Hacker News: Introducing System One Models and Jev](https://news.ycombinator.com/item?id=49717558)** — 发布讨论帖，也是质疑最集中的地方：RLCD 缺乏支撑材料、延迟对比不对等、以及官方刻意不公开基准。
  <sub>`讨论`</sub>

- **[Jev (AI model) on Wikipedia](https://en.wikipedia.org/wiki/Jev_(AI_model))** — 最大价值在于当索引用：它的参考文献列表是找到值得读的报道的最快路径。
  <sub>`文章`</sub>

- **[Jev by TypeSafe: A Decision Model for AI Agents](https://beam.ai/agentic-insights/jev-typesafe-ai-agents)** — 从智能体开发者角度，讲决策模型在智能体技术栈里的位置。
  <sub>`文章` · ⚠ `营销内容`</sub>

- **[Jev Cuts AI Decision Costs 100x And Vercel, Cloudflare Rushed To Add It](https://www.forbes.com/sites/josipamajic/2026/09/19/jev-cuts-ai-decision-costs-100x-and-vercel-cloudflare-rushed-to-add-it/)** — 主流媒体对这次发布、以及各家网关上线速度的报道。
  <sub>`文章` · Josipa Majic Predin · ⚠ `厂商自报数据` `付费墙`</sub>

- **[Jev From TypeSafe is a New Class of AI Model that is FAST and CHEAP - But There is a Caveat!](https://youtube.com/watch?v=qdji39XXgEY)** — 一篇把限制直接写进标题、而不是藏在正文里的评测。
  <sub>`视频` · Gary Explains</sub>

- **[Jev in the Wild: A Data-Driven Analysis of the Jev Model's Functionality, Applications and Ecosystem](https://arxiv.org/abs/2609.30216)** — 首个基于数据的 Jev 应用生态综述与分析，研究 2,170 个公开 GitHub 项目，记录早期快速增长、应用领域和决策用途分布。 <sub>(机翻)</sub>
  <sub>`文章` · Guoming Ling, Muen Xue, and Zijian Ye</sub>

- **[Jev: System One models for Prod, not God](https://www.latent.space/p/jev)** — 唯一的长篇创始人访谈：为什么 RLHF 是错的优化目标、为什么不公开基准、以及全合成数据的路线。
  <sub>`讨论` · Latent Space</sub>

- **[Jev: TypeSafe's System One Model Explained](https://www.datacamp.com/blog/system-one-models-jev)** — 对架构、宣称的基准和定价的中立综述，并明确指出当时还没有出现大规模的独立复现。
  <sub>`文章` · Matt Crabtree</sub>

- **[jevai.org community app gallery](https://www.jevai.org/apps)** — 从社交帖子里策展的 36 个社区作品：浏览器智能体、表格工具、按意图搜邮箱、会判断的广告拦截、游戏与机器人。
  <sub>`开源项目` · ⚠ `宣称未核实`</sub>

- **[jevai.org community site](https://www.jevai.org/)** — 一个与官方无关的社区站：有 playground、预设决策 API、MCP 服务、可下载技能，以及一个社区应用展示廊。
  <sub>`开源项目` · ⚠ `需第三方密钥` `宣称未核实`</sub>

- **[OneHot](https://docs.sqwish.ai/guides/jev-migration)** — Sqwish Labs 的托管 API，接受 Jev 的 POST /v1/systemone 请求格式，用自家的 kettei-fat、kettei-chub 和 kettei-core 模型回答 noul、choice 和 score 问题并返回概率；输入每百万 token 起价 0.02 美元，输出免费。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · Sqwish Labs · ⚠ `并非 Jev 本身` `作者自荐`</sub>

- **[RLCD explained: Reinforcement Learning for Calibrated Decisions](https://systemonemodels.org/guides/rlcd-explained/)** — 一份独立整理，其最有价值的结论是否定性的：RLCD 没有论文、没有奖励函数、没有数据集说明、也没有可复现的评测。
  <sub>`文章`</sub>

- **[TypeSafe AI debuts model for machines that plays Doom](https://www.theregister.com/ai-and-ml/2026/09/16/typesafe-ai-debuts-model-for-machines-that-plays-doom/5296711)** — 最具怀疑视角的主流报道：它质疑「不会幻觉」的说法 —— 格式正确的答案不等于正确的答案。
  <sub>`文章` · Thomas Claburn</sub>

- **[TypeSafe on OpenRouter](https://openrouter.ai/typesafe)** — OpenRouter 上的 Jev 条目，有自己的模型 id，以及「输入收费、输出免费」这种少见的定价结构。
  <sub>`平台集成`</sub>

<a name="unindexed"></a>

## 尚未按模式索引

带代码的项目或插件，共 122 行：唯一的模式是 `overview`，且没有记录 `patterns_reviewed`。`overview` 也是关键词规则无法归类时给出的默认值，所以这些行可能从未被归类。有人为某行指定模式，或对照[决策模式](../patterns.zh-CN.md#overview)读过它并把日期记入 `patterns_reviewed` 后，该行就会离开此列表。[复核队列](../review-queue.md#unsorted-overview)列出了它们以及规则给出的建议。 <sub>(机翻)</sub>

- **[aiavatarkit](https://github.com/uezo/aiavatarkit)** — 为应用、电话、导览屏和元宇宙打造语音 AI 虚拟形象的工具包。它的 Jev 话轮结束闸门就转写文本提一个 noul：助手是否应保持沉默、让用户的话轮继续，并把这个概率换算成 0.4 到 2 秒的等待；出错时直接结束话轮。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · uezo · `Py` · 调用点 [`aiavatar/sts/vad/turn_end_gates/jev.py`](https://github.com/uezo/aiavatarkit/blob/HEAD/aiavatar/sts/vad/turn_end_gates/jev.py)，2026-09-22 阅读</sub>

- **[aegis: TypeSafe as a first-class provider](https://github.com/dvjn/aegis)** — 一个个人 Rust AI 网关，内置 TypeSafe provider，用真实响应体测试了用量提取与别名解析。
  <sub>`开源项目` · dvjn · `Rs` · 调用点 [`crates/aegis/src/providers.rs`](https://github.com/dvjn/aegis/blob/HEAD/crates/aegis/src/providers.rs) · ⚠ `代码未实测` `无许可证`</sub>

- **[agent-jev-tetris](https://github.com/Yasserbhb/Agent-JEV-Tetris)** — 用 JEV 玩俄罗斯方块。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · yasserbhb · `TS` · 调用点 [`server.mjs`](https://github.com/Yasserbhb/Agent-JEV-Tetris/blob/HEAD/server.mjs)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[ailerix](https://github.com/tylerjharden/ailerix)** — 类型安全的模型路由器：Jev 把每个请求归入一条类型化的目录路线。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tylerjharden · `TS` · 调用点 [`src/app/docs/page.tsx`](https://github.com/tylerjharden/ailerix/blob/HEAD/src/app/docs/page.tsx)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[askjev](https://github.com/pZacca/askjev)** — 非官方的 Jev MCP server。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · pzacca · `TS` · 调用点 [`src/jev.ts`](https://github.com/pZacca/askjev/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[askjev](https://github.com/brian-w-zhang/askjev)** — 一个人绘制的 Jev 性格地图：来自 312 个来源的一百多万道封闭式问题，归入一棵有 1,737 个主题的树，每题由 Jev 以 noul、choice 或 score 作答，并在有对照时与真人的回答并列，题目涉及品味、伦理、日期和从众压力。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · brian-w-zhang · `Py` · `noul` · `choice` · `score` · 调用点 [`src/askjev/jev.py`](https://github.com/brian-w-zhang/askjev/blob/HEAD/src/askjev/jev.py)，2026-11-25 模型阅读 · ⚠ `无许可证`</sub>

- **[AskJev-MCP](https://github.com/cbruyndoncx/AskJev-MCP)** — TypeSafe System One API（Jev）的 MCP 服务器：带校准概率的类型化 choice/noul/score 判断。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · cbruyndoncx · `JS` · 调用点 [`src/index.ts`](https://github.com/cbruyndoncx/AskJev-MCP/blob/HEAD/src/index.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[barrunto](https://github.com/elpumberto/barrunto)** — Chrome 扩展：在你浏览 X 时用 Jev 分析帖子。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · elpumberto · `TS` · 调用点 [`src/jev/real.ts`](https://github.com/elpumberto/barrunto/blob/HEAD/src/jev/real.ts)，2026-09-22 阅读</sub>

- **[beatjev](https://github.com/lambertsj/beatjev)** — 来试试能不能赢过 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lambertsj · `JS` · 调用点 [`src/worker.js`](https://github.com/lambertsj/beatjev/blob/HEAD/src/worker.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[bes-kelime-jev](https://github.com/mahmut-gundogdu/bes-kelime-jev)** — 无论你写什么，都只用五个词之一回答的聊天机器人（土耳其语）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mahmut-gundogdu · `TS` · 调用点 [`src/jev.ts`](https://github.com/mahmut-gundogdu/bes-kelime-jev/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[claude-jev-mod](https://github.com/chrishan17/claude-jev-mod)** — 一个 Claude Code mod，在引擎接口上加入 $.jev，让其上层的任何插件都能针对同一个 state 向 Jev 提一组选择、打分和是非问题并读回校准概率，例如某条命令是否会毁掉已有工作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · chrishan17 · `TS` · 调用点 [`hooks/providers.ts`](https://github.com/chrishan17/claude-jev-mod/blob/HEAD/hooks/providers.ts)，2026-12-16 模型阅读</sub>

- **[Clef Airy Decisions API Tester](https://github.com/ajdunn2/clef-airy)** — 一款用于编写并发送决策 API 请求的桌面应用，内置 Jev、本地 Ollama 和 Cloudflare Workers AI 预设：用户保存 API 地址和模型，编写状态和问题，并查看类型化答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ajdunn2 · `PHP` · 调用点 [`app/Services/SystemOneClient.php`](https://github.com/ajdunn2/clef-airy/blob/HEAD/app/Services/SystemOneClient.php)，2026-12-30 模型阅读</sub>

- **[codex-jev-preflight](https://github.com/wellkilo/codex-jev-preflight)** — 失败时放行的 Codex 钩子，在提交提示时注入 Jev 的任务前路由元数据。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · wellkilo · `Py` · 调用点 [`configure_jev.py`](https://github.com/wellkilo/codex-jev-preflight/blob/HEAD/configure_jev.py)，2026-09-22 阅读</sub>

- **[commentcop](https://github.com/ntedvs/commentcop)** — 审判你的代码注释，由 Jev 主持。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ntedvs · `TS` · 调用点 [`src/judge.ts`](https://github.com/ntedvs/commentcop/blob/HEAD/src/judge.ts)，2026-09-22 阅读</sub>

- **[cyber-breach-jev](https://github.com/rchovatiya88/cyber-breach-jev)** — 由 Jev 驱动的赛博朋克竞技场战斗游戏。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rchovatiya88 · `JS` · 调用点 [`backend/jev_client.py`](https://github.com/rchovatiya88/cyber-breach-jev/blob/HEAD/backend/jev_client.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[dbt_jev](https://github.com/smithclay/dbt_jev)** — 在 dbt 中使用 jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · smithclay · `Py` · 调用点 [`src/dbt_jev/runtime.py`](https://github.com/smithclay/dbt_jev/blob/HEAD/src/dbt_jev/runtime.py)，2026-09-24 阅读</sub>

- **[decision-gate](https://github.com/zachlandes/decision-gate)** — 为在循环里调用 Jev 的代码提供速率和花费限制：每个请求都等待账户速率限额内的空档，遇到降速信号时所有调用方一起暂停，按密钥检查每日花费上限，答案缓存避免为同一个问题付两次钱。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zachlandes · `JS` · 调用点 [`lib/providers/typesafe.mjs`](https://github.com/zachlandes/decision-gate/blob/HEAD/lib/providers/typesafe.mjs)，2026-11-23 模型阅读</sub>

- **[dgp](https://github.com/numerous-com/dgp)** — Numerous ApS 的决策图协议（DGP）：面向决策型 AI 智能体的开源契约，由 TypeSafe Jev 编排。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · numerous-com · `Py` · 调用点 [`dgp_demo/providers.py`](https://github.com/numerous-com/dgp/blob/HEAD/dgp_demo/providers.py)，2026-09-24 阅读 · ⚠ `已归档`</sub>

- **[dsh-decide](https://github.com/calmzealA/dsh-decide)** — 面向 DeepSeek Harness 的决策模型工具：一对智能体工具，把状态和类型化问题发送到 TypeSafe Jev、TokenRhythm NeoHorse-Jev、OpenAI Decisions 或本地 System One 服务器，并返回概率、标签或分数。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · calmzealA · `JS` · 调用点 [`lib/providers.js`](https://github.com/calmzealA/dsh-decide/blob/HEAD/lib/providers.js)，2026-12-20 模型阅读</sub>

- **[dsh-jev-kit](https://github.com/jackchen13755/dsh-jev-kit)** — 一个面向 DeepSeek Harness 的 Jev 决策工具箱，把 Jev 变成 23 个智能体可随时调用的具名判断，每个都是结构化的 if 语句：给定一段状态，判断有没有、属于哪一类、严重到几分，并给出概率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jackchen13755 · `TS` · `choice` · `score` · `noul` · 调用点 [`src/index.ts`](https://github.com/jackchen13755/dsh-jev-kit/blob/HEAD/src/index.ts)，2026-12-29 模型阅读</sub>

- **[dsh-system1](https://github.com/exoticknight/dsh-system1)** — 一个 DeepSeek Harness 的 System One 插件：ctx.system1.decide() 用于分类、过滤或打分，Locate 查找文本段落、图像区域或视频时间段，Extract 读取命名值，每项操作也都是智能体工具，通过提供方组件交给 Jev 或其他决策模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · exoticknight · `TS` · 调用点 [`src/providers/typesafe/adapter.ts`](https://github.com/exoticknight/dsh-system1/blob/HEAD/src/providers/typesafe/adapter.ts)，2026-12-27 模型阅读</sub>

- **[everything-about-jev](https://github.com/qingshungLI/everything-about-jev)** — 关于 Jev 这个类型化决策模型的全面介绍。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · qingshungli · `Py` · 调用点 [`demos/python/jev_demo.py`](https://github.com/qingshungLI/everything-about-jev/blob/HEAD/demos/python/jev_demo.py)，2026-09-22 阅读</sub>

- **[extremely-specific-council](https://github.com/cbetz/extremely-specific-council)** — 十二个成员、零资质：一个带动画投票的趣味 AI 议会。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cbetz · `TS` · 调用点 [`lib/engine.ts`](https://github.com/cbetz/extremely-specific-council/blob/HEAD/lib/engine.ts)，2026-09-22 阅读</sub>

- **[financialpredictionjev](https://github.com/thodoh1/FinancialPredictionJev)** — 用 Jev 测试它预测金融市场的能力。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · thodoh1 · `Py` · 调用点 [`untitled15.py`](https://github.com/thodoh1/FinancialPredictionJev/blob/HEAD/untitled15.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[frost](https://github.com/marcus/frost)** — 灵活可配置的 CLI 模型路由器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · marcus · `Go` · 调用点 [`internal/analyzer/typesafe/typesafe.go`](https://github.com/marcus/frost/blob/HEAD/internal/analyzer/typesafe/typesafe.go)，2026-09-22 阅读</sub>

- **[functions](https://github.com/TrainLCD/Functions)** — 某移动应用的 Cloudflare Workers 后端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · trainlcd · `TS` · 调用点 [`src/cli/typesafe-triage-spike.ts`](https://github.com/TrainLCD/Functions/blob/HEAD/src/cli/typesafe-triage-spike.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[git-jev-stage](https://github.com/ibrahemid/git-jev-stage)** — 用一句大白话描述来挑选要暂存的 Git 变更。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ibrahemid · `TS` · 调用点 [`src/core/jevClient.ts`](https://github.com/ibrahemid/git-jev-stage/blob/HEAD/src/core/jevClient.ts)，2026-09-22 阅读</sub>

- **[golla-jev](https://github.com/fivetaku/golla-jev)** — 一个 Claude Code 插件：输入你的办公事务描述（例如给收据归类、判断邮件是否需要回复），返回一份把固定选项之间的选择交给 Jev 的设计方案，并附带一个用 Jev 运行所设计问题的基准脚本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · fivetaku · `Py` · `choice` · `noul` · `score` · 调用点 [`skills/golla-jev/bench/run.py`](https://github.com/fivetaku/golla-jev/blob/HEAD/skills/golla-jev/bench/run.py)，2026-12-16 模型阅读</sub>

- **[got-jev](https://github.com/phureewat29/jev-got)** — 以《权力的游戏》为素材的 Jev 概念验证。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · phureewat29 · `TS` · 调用点 [`src/core/providers/TypeSafe.ts`](https://github.com/phureewat29/jev-got/blob/HEAD/src/core/providers/TypeSafe.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[ha-conversation-jev](https://github.com/luxus/ha-conversation-jev)** — Home Assistant 自定义组件：Jev 快路径加大模型兜底的对话智能体。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · luxus · `Py` · 调用点 [`custom_components/jev_assist/jev_client.py`](https://github.com/luxus/ha-conversation-jev/blob/HEAD/custom_components/jev_assist/jev_client.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[harden-jev-decides](https://github.com/tylerjharden/harden-jev-decides)** — 由 JEV 挑选哪个直播创意成为最小可行产品的决策看板。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tylerjharden · `TS` · 调用点 [`src/lib/jev/run.ts`](https://github.com/tylerjharden/harden-jev-decides/blob/HEAD/src/lib/jev/run.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Here we go Jev](https://github.com/creativoma/here-we-go-jev)** — 一个单页的 Jev 试验场和测试台：载入示例 state 和类型化问题，选择后端并运行。所有后端都遵循同一 /v1/systemone 协议，因此界面、脚本和官方 SDK 可在真实 Jev、大模型替身和模拟后端之间切换。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · creativoma · `TS` · 调用点 [`src/backends/proxy.ts`](https://github.com/creativoma/here-we-go-jev/blob/HEAD/src/backends/proxy.ts)，2026-12-16 模型阅读</sub>

- **[Jev AI](https://github.com/alexsasha2750/jev-ai)** — 一个通过 Pollinations 使用 Jev 做结构化决策的静态网页应用：你输入背景和带选项或分值档位的问题，它把这些作为选择题或评分题发送出去，并显示每个选项的概率，以及用量和费用记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · alexsasha2750 · `JS` · `choice` · `score` · 调用点 [`app.js`](https://github.com/alexsasha2750/jev-ai/blob/HEAD/app.js)，2026-12-08 模型阅读</sub>

- **[JEV Broker](https://github.com/AlekseiUL/jev-broker)** — 一个供 Hermes 上的代理使用的本地 HTTP MCP 工具：代理自行收集证据并定义命名的是非题、选择题或评分题，由它校验后经 OpenRouter 发给 Jev，返回经过审计的类型化答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · AlekseiUL · `Go` · 调用点 [`internal/broker/config.go`](https://github.com/AlekseiUL/jev-broker/blob/HEAD/internal/broker/config.go)，2026-12-09 模型阅读</sub>

- **[Jev Dashboard (jev-laya-toolkit)](https://github.com/codelivin/jev-laya-toolkit)** — 一个用来试用 Jev 的本地网页面板：写一个 state 和至多八道选择题、是非题、评分题，经一个小型 Python 代理发到 OpenCode Zen 的免费 Jev 路线（默认）或其他 System One 端点，并以图表展示每个答案及其延迟和 token 数。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · codelivin · `JS` · `Py` · `choice` · `noul` · `score` · 调用点 [`index.html`](https://github.com/codelivin/jev-laya-toolkit/blob/HEAD/index.html)，2026-11-30 模型阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[Jev Decision Lab](https://github.com/inematds/jev)** — 一个用于定义、测试和比较 AI 决策的实验室：用户编写选择、打分和是非问题，连同状态直接或通过 OpenRouter 发给 Jev，并比较类型化答案，另附葡萄牙语课程。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · inematds · `Py` · 调用点 [`jev_lab/core.py`](https://github.com/inematds/jev/blob/HEAD/jev_lab/core.py)，2027-01-02 模型阅读</sub>

- **[jev drone cam](https://github.com/twidtwid/jev-dronecam)** — 一个演示：模拟无人机在房间中寻找照片里的物体；每一帧画面连同目标照片发给 Jev，询问目标在画面中的位置以及是否可见，普通代码随后飞向 Jev 框出的位置，或继续按扫视路线前进。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · twidtwid · `Py` · `noul` · 调用点 [`server.py`](https://github.com/twidtwid/jev-dronecam/blob/HEAD/server.py)，2026-12-26 模型阅读</sub>

- **[Jev Lab](https://github.com/BrendanH18/jev-lab)** — 一个基于 TypeSafe Python SDK 的本地 Jev 工作台和演示集：包括试玩区、邮件筛查、命令分派、损坏照片理赔、评论分拣、客服对话、手册检索和二十问游戏，另有一个工作台，可在带标签的数据行上运行类型化问题来调校门槛。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · BrendanH18 · `Py` · `choice` · `score` · `noul` · 调用点 [`jev/client.py`](https://github.com/BrendanH18/jev-lab/blob/HEAD/jev/client.py)，2026-12-02 模型阅读</sub>

- **[Jev Observer](https://github.com/LimePencil/jev-observer)** — 一个面向 Jev 的本地代理和仪表盘：应用经它把请求发往 TypeSafe 或其他提供方，它保存每个问题和回答，方便查看决定、把重复的问题归组，并在问题定义改变时比较前后统计。它自己不向 Jev 提问。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · LimePencil · `Rs` · 调用点 [`src/config.rs`](https://github.com/LimePencil/jev-observer/blob/HEAD/src/config.rs)，2026-11-25 模型阅读</sub>

- **[Jev skill (marcodicesare-dev)](https://github.com/marcodicesare-dev/jev-skill)** — 一个面向 Claude Code、Codex 等编程智能体的技能：帮你在工作流中找出一个重复、有边界的决策，并用标注样本在 Jev 上测试；另附一个把 state 和问题发给 Jev 的脚本，以及一篇关于 Jev 何时有用、何时无用的长篇指南。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · marcodicesare-dev · `Py` · 调用点 [`tools/jev.py`](https://github.com/marcodicesare-dev/jev-skill/blob/HEAD/tools/jev.py)，2026-12-15 模型阅读</sub>

- **[Jev Starter](https://github.com/YanfLIZi56/jev-starter)** — Jev 的浏览器控制台：无需写代码就能配置 noul、choice 和 score 问题，通过一个调用 Jev 的小型 FastAPI 后端试跑，再把请求导出为 Python、JavaScript 或 cURL 代码，或导出成供他人参考的示例 JSON。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · YanfLIZi56 · `Py` · `noul` · `choice` · `score` · 调用点 [`backend/main.py`](https://github.com/YanfLIZi56/jev-starter/blob/HEAD/backend/main.py)，2026-11-18 模型阅读</sub>

- **[Jev Workflow](https://github.com/westjean/jev-workflow)** — 一个用于设计 Jev 决策流程的工具包：为 Claude Code、Codex 和 Hermes 提供的技能，帮助离线编写和测试类型化问题；另有需手动开启的在线客户端和 MCP 服务，默认经 OpenRouter 把问题发给 Jev，也可直连 TypeSafe API。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · cathy-kim · `Py` · 调用点 [`plugins/jev/skills/jev-decisions/scripts/jev_workflow/capabilities.py`](https://github.com/westjean/jev-workflow/blob/HEAD/plugins/jev/skills/jev-decisions/scripts/jev_workflow/capabilities.py)，2026-12-08 模型阅读</sub>

- **[jev-acp](https://github.com/formulahendry/jev-acp)** — 在任意 ACP（Agent Client Protocol）客户端或 IDE 里使用 Jev 类型化决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · formulahendry · `TS` · 调用点 [`src/engine.ts`](https://github.com/formulahendry/jev-acp/blob/HEAD/src/engine.ts)，2026-09-22 阅读</sub>

- **[jev-agent-skill](https://github.com/frederico-kluser/jev-agent-skill)** — 一个用 Jev 做快速决策的智能体技能：智能体发送状态和类型化问题，得到带行动区间的校准概率，附有工单分诊和提示注入防护示例。推荐通过 OpenRouter 调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · frederico-kluser · `JS` · 调用点 [`scripts/lib/client.mjs`](https://github.com/frederico-kluser/jev-agent-skill/blob/HEAD/scripts/lib/client.mjs)，2026-12-21 模型阅读</sub>

- **[jev-anotacao-sentencas](https://github.com/lab-dados/jev-anotacao-sentencas)** — Jev 与两个大模型在结构化句子标注上的对比（葡萄牙语）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lab-dados · `Py` · 调用点 [`src/jevtest/clientes.py`](https://github.com/lab-dados/jev-anotacao-sentencas/blob/HEAD/src/jevtest/clientes.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jev-broadcast-lab](https://github.com/4anti/jev-broadcast-lab)** — Jev 的测试实验室。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 4anti · `JS` · 调用点 [`web/shared/jev-client.js`](https://github.com/4anti/jev-broadcast-lab/blob/HEAD/web/shared/jev-client.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-calculator](https://github.com/pc418/jev-calculator)** — 由 Jev 驱动的概率化 AI 计算器。 <sub>(机翻)</sub>
  <sub>`开源项目` · pc418 · `TS` · 调用点 [`shared/protocol.ts`](https://github.com/pc418/jev-calculator/blob/HEAD/shared/protocol.ts)，2026-09-24 阅读</sub>

- **[jev-ci-selector](https://github.com/guilhem/jev-ci-selector)** — 为 GitHub Actions 做 CI 任务选择：Jev 加一个纯策略引擎；当前默认实际应用选择，可显式开启影子模式观察。 <sub>(机翻)</sub>
  <sub>`开源项目` · guilhem · `TS` · 调用点 [`src/jev.ts`](https://github.com/guilhem/jev-ci-selector/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[jev-cli](https://github.com/jtsang4/jev-cli)** — TypeSafe AI Jev 评估模型的命令行工具：输入带类型的问题，输出结构化的 JSON 答案。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jtsang4 · `TS` · 调用点 [`src/providers/jev.ts`](https://github.com/jtsang4/jev-cli/blob/HEAD/src/providers/jev.ts)，2026-09-24 阅读</sub>

- **[jev-cli](https://github.com/portlandhodl/jev-cli)** — 一个面向智能体的 Jev 命令行工具，基于非官方的 Rust 包 jev-sdk：predict 用 noul 问某个操作能否成功，choose 从几条路径中选一条，score 按等级评分，ask 发送完整请求，这样 shell 脚本在动手之前就能按阈值把关。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · portlandhodl · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/run.rs`](https://github.com/portlandhodl/jev-cli/blob/HEAD/src/run.rs)，2026-11-24 模型阅读</sub>

- **[jev-cloud-quiz](https://github.com/minorun365/jev-cloud-quiz)** — 一个演示：由 TypeSafe AI 的 System One 模型 Jev 带概率地判断某个功能名属于三大云中的哪一家。 <sub>(机翻)</sub>
  <sub>`开源项目` · minorun365 · `TS` · 调用点 [`server/server.mjs`](https://github.com/minorun365/jev-cloud-quiz/blob/HEAD/server/server.mjs)，2026-09-24 阅读</sub>

- **[jev-codex-router-skill](https://github.com/455-dIAO/jev-codex-router-skill)** — 可移植的 Codex 技能：Jev 模型与推理强度路由，含安全安装。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · 455-diao · `Py` · 调用点 [`jev-codex-router/scripts/route.py`](https://github.com/455-dIAO/jev-codex-router-skill/blob/HEAD/jev-codex-router/scripts/route.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-cvss](https://github.com/Red5d/jev-cvss)** — 从漏洞描述快速给出 CVSS 评分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · red5d · `Py` · 调用点 [`cvss31_jev.py`](https://github.com/Red5d/jev-cvss/blob/HEAD/cvss31_jev.py)，2026-09-22 阅读</sub>

- **[jev-demo](https://github.com/sawzhang/jev-demo)** — Jev 学习与实测：概念文档、5 个可运行 demo 与可复现压测 —— 实测扇出几乎免费。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sawzhang · `TS` · 调用点 [`demo/jev_lite.py`](https://github.com/sawzhang/jev-demo/blob/HEAD/demo/jev_lite.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-demo](https://github.com/PenglongHuang/jev-demo)** — TypeSafe Jev（System One 决策模型）零依赖网页体验台：浏览器操作 / 意图识别 / Agent 上下文裁剪三大预设场景，发送状态与类型化问题，拿到带校准概率的结构化答案
  <sub>`开源项目` · penglonghuang · `JS` · 调用点 [`public/js/app.js`](https://github.com/PenglongHuang/jev-demo/blob/HEAD/public/js/app.js)，2026-09-24 阅读</sub>

- **[jev-eval](https://github.com/CMaintz/jev-eval)** — 用你自己的标注数据测量并校准 Jev：提供数据集和你的 Jev 问题，它会报告每个问题的准确率以及置信度是否可信，再为基于置信度门控的工作流选出 SDK 可加载的阈值。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · CMaintz · `Py` · 调用点 [`src/jev_eval/provider.py`](https://github.com/CMaintz/jev-eval/blob/HEAD/src/jev_eval/provider.py)，2026-12-19 模型阅读</sub>

- **[jev-evaluation](https://github.com/willkelly/jev-evaluation)** — 对 Jev 的对抗性评测：九个实验与 28 条预测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · willkelly · `Py` · 调用点 [`jeveval/config.py`](https://github.com/willkelly/jev-evaluation/blob/HEAD/jeveval/config.py)，2026-09-22 阅读</sub>

- **[jev-expert (Claude Code skill)](https://github.com/slashdaemon/jev-expert)** — 一个作为 Jev 参考资料的 Claude Code 技能：涵盖 API 约定、校准特点、薄弱环节、集成模式、实时循环、各网关的协议差异以及社区 SDK 审查，附带一个无依赖的 Java 客户端和一个对线上 API 重放已捕获样例的脚本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · slashdaemon · `Java` · 调用点 [`examples/JevClient.java`](https://github.com/slashdaemon/jev-expert/blob/HEAD/examples/JevClient.java)，2026-12-22 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-eyes](https://github.com/LeddoEngano/jev-eyes)** — 给 Jev 装上眼睛 —— 为纯文本的 System One 模型提供诚实的本地图像感知。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · leddoengano · `Py` · 调用点 [`benchmarks/jev_accuracy.py`](https://github.com/LeddoEngano/jev-eyes/blob/HEAD/benchmarks/jev_accuracy.py)，2026-09-22 阅读</sub>

- **[jev-freeform](https://github.com/kesku/jev-freeform)** — 完全由 Jev Choice 驱动的可观测逐字符聊天实验。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kesku · `JS` · 调用点 [`main.mjs`](https://github.com/kesku/jev-freeform/blob/HEAD/main.mjs)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-games](https://github.com/shantanugoel/jev-games)** — 面向多种游戏与模拟器平台的可视化 Jev 实验室。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · shantanugoel · `Py` · 调用点 [`src/jev_games/games/mario/policy.py`](https://github.com/shantanugoel/jev-games/blob/HEAD/src/jev_games/games/mario/policy.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-gomoku](https://github.com/XieChengYuan/jev-gomoku)** — 弈瞬：双 Jev 五子棋实验台，逐手查看模型决策，支持对局回放与实时对战。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · xiechengyuan · `JS` · 调用点 [`server.mjs`](https://github.com/XieChengYuan/jev-gomoku/blob/HEAD/server.mjs)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jev-mcp](https://github.com/CodeIA-Academy/jev-mcp)** — 极简、无依赖的 MCP 服务器，为 Claude Code、Codex、Cursor 等智能体提供 ask_jev 工具：智能体传入 state 和带类型的 choice、score 或 noul 问题，服务器校验后发给 Jev，并返回答案及其置信度和用量。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · CodeIA-Academy · `Py` · `choice` · `score` · `noul` · 调用点 [`server.py`](https://github.com/CodeIA-Academy/jev-mcp/blob/HEAD/server.py)，2026-11-20 模型阅读</sub>

- **[jev-mcp](https://github.com/rajasekharponakala/jev-mcp)** — 封装 TypeSafe Jev System One 模型的 MCP 服务器——为 AI 智能体提供类型化的 noul/choice/score 判断。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · rajasekharponakala · `Py` · 调用点 [`server.py`](https://github.com/rajasekharponakala/jev-mcp/blob/HEAD/server.py)，2026-09-24 阅读</sub>

- **[jev-mcp-spring](https://github.com/Ashfaqbs/jev-mcp-spring)** — 面向 TypeSafe Jev 的 Java/Spring Boot MCP 服务器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ashfaqbs · `Java` · 调用点 [`src/main/java/dev/ashfaqbs/jevmcp/tools/JevTools.java`](https://github.com/Ashfaqbs/jev-mcp-spring/blob/HEAD/src/main/java/dev/ashfaqbs/jevmcp/tools/JevTools.java)，2026-09-24 阅读</sub>

- **[jev-measured](https://github.com/WallerChen/jev-measured)** — 在多个场景上实测 Jev 线上 API 的成本、延迟与原始输出。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · wallerchen · `Py` · 调用点 [`bench/accuracy.py`](https://github.com/WallerChen/jev-measured/blob/HEAD/bench/accuracy.py)，2026-09-22 阅读</sub>

- **[jev-pick-and-place-study](https://github.com/tryaksh/jev-pick-and-place-study)** — 小而可复现的 MuJoCo 试点：对比 Jev、某轻量 LLM 与反应式规则的抓取表现。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tryaksh · `Py` · 调用点 [`compare.py`](https://github.com/tryaksh/jev-pick-and-place-study/blob/HEAD/compare.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jev-pii-checker](https://github.com/coo-quack/jev-pii-checker)** — 用 Jev 在文本中定位 PII 的 CLI：存在性、敏感度与具体位置。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · coo-quack · `TS` · 调用点 [`src/judge.ts`](https://github.com/coo-quack/jev-pii-checker/blob/HEAD/src/judge.ts)，2026-09-22 阅读</sub>

- **[jev-playground](https://github.com/Little-Planet-Labs/jev-playground)** — 一个用来试验 TypeSafe AI Jev 模型（System One）的小型 Next.js 应用。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · little-planet-labs · `TS` · 调用点 [`src/app/api/evaluate/route.ts`](https://github.com/Little-Planet-Labs/jev-playground/blob/HEAD/src/app/api/evaluate/route.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-practice-speed](https://github.com/tubone24/jev-practice-speed)** — WebGL 演示：与一个大脑是 Jev 的 CPU 玩快速纸牌。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tubone24 · `JS` · 调用点 [`src/core/jev-core.js`](https://github.com/tubone24/jev-practice-speed/blob/HEAD/src/core/jev-core.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-repl](https://github.com/aoprisan/jev-ts-repl)** — 在写代码之前打磨 System One 请求的终端 REPL：设定 state，加入具名的 noul、choice 和 score 问题，发给 Jev，再阅读带类型的答案和概率分布。附带课程、单页草图编辑器、代码生成、费用估算，以及供智能体使用的 MCP 服务器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aoprisan · `TS` · `noul` · `choice` · `score` · 调用点 [`src/typesafe/client.ts`](https://github.com/aoprisan/jev-ts-repl/blob/HEAD/src/typesafe/client.ts)，2026-11-21 模型阅读</sub>

- **[jev-skill](https://github.com/abhisheksharma001/jev-skill)** — 一个讲 Jev 适用场景及如何上线的智能体技能：包括是否适用的判断检查、在代码库中查找决策调用的扫描器、带裁判的问题改写、多 Jev 集成、向前沿模型的级联、阈值校准和上线方案，底层是一个无依赖的小型 Jev 客户端。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · abhisheksharma001 · `Py` · 调用点 [`skills/decision-model/scripts/jev_client.py`](https://github.com/abhisheksharma001/jev-skill/blob/HEAD/skills/decision-model/scripts/jev_client.py)，2026-12-01 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-snake](https://github.com/iammusham/jev-snake)** — 实验性贪吃蛇环境：游戏引擎掌管确定性规则，Jev 负责决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · iammusham · `Py` · 调用点 [`snake_game/jev_agent.py`](https://github.com/iammusham/jev-snake/blob/HEAD/snake_game/jev_agent.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jev-swap](https://github.com/0xjba/jev-swap)** — 命令行工具：扫描 TypeScript、JavaScript 或 Python 代码库，找出其实是决策的 LLM 调用（枚举、布尔值、小范围整数、是非提示），为每处生成一个带置信度兜底的 Jev 模块，并在切换前用录制的流量对转换做影子测试。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0xjba · `TS` · `choice` · `noul` · `score` · 调用点 [`src/shadow.ts`](https://github.com/0xjba/jev-swap/blob/HEAD/src/shadow.ts)，2026-11-22 模型阅读 · ⚠ `仅影子运行`</sub>

- **[jev-torneo-animales](https://github.com/hectorlcastro09/jev-torneo-animales)** — 由 Jev 裁判的擂台式动物锦标赛，本地游戏。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hectorlcastro09 · `TS` · 调用点 [`motor.py`](https://github.com/hectorlcastro09/jev-torneo-animales/blob/HEAD/motor.py)，2026-09-22 阅读</sub>

- **[jev2048](https://github.com/KyleKreuter/jev2048)** — 让 Jev 解 2048。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kylekreuter · `TS` · 调用点 [`backend/jev.py`](https://github.com/KyleKreuter/jev2048/blob/HEAD/backend/jev.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jevals](https://github.com/dayhaysoos/jevals)** — TypeSafe Jev 的本地评估工作台。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dayhaysoos · `TS` · 调用点 [`src/server.ts`](https://github.com/dayhaysoos/jevals/blob/HEAD/src/server.ts)，2026-09-24 阅读</sub>

- **[JEVals](https://github.com/duberblock/jevals)** — 一个试验台：把含 noul、choice、score 问题的 System One 请求同时发给真实的 Jev 和一个 LLM 模拟器，再逐题比较答案，并附上独立答案和评判，分三个网页界面展示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · duberblock · `Py` · `noul` · `choice` · `score` · 调用点 [`apps/api/app/providers/jev.py`](https://github.com/duberblock/jevals/blob/HEAD/apps/api/app/providers/jev.py)，2026-11-17 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[jevcode](https://github.com/miounet11/jevcode)** — JevCode — Jev (TypeSafe System One) 技术解决方案与最佳实践 · https://www.jevcode.ai
  <sub>`开源项目` · miounet11 · `TS` · 调用点 [`scripts/build-jev-cards.mjs`](https://github.com/miounet11/jevcode/blob/HEAD/scripts/build-jev-cards.mjs)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[JevGPT](https://github.com/idlivada/JevGPT)** — 一项用不会写作的模型来写文本的实验：每一步由 Jev 从候选项列表中选出下一个词或一小段续写，再把选中的选项连成句子。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · idlivada · `TS` · `choice` · 调用点 [`lib/backends/typesafe.ts`](https://github.com/idlivada/JevGPT/blob/HEAD/lib/backends/typesafe.ts)，2027-01-01 模型阅读</sub>

- **[jevi](https://github.com/bitomule/jevi)** — Jev 的命令行前端：把文本通过管道传进去，提一个是非、多选或评分标准问题，然后根据答案和概率分支。问题集把措辞和阈值放在一起，可以附带图片，它是一个可以放心在 git 钩子里调用的单一静态二进制文件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bitomule · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/provider.rs`](https://github.com/bitomule/jevi/blob/HEAD/src/provider.rs)，2026-11-22 模型阅读</sub>

- **[JevLens](https://github.com/a742987/JevLens)** — 一个本地 MCP 服务器加网页面板，记录智能体做出的每一次 Jev 决策：其 jev_ask 工具把智能体的 state 和问题转发给 Jev，把请求、答案和概率写入每日 JSONL 文件，并在面板上展示。Jev 不可达时返回 undecided，不阻断运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · a742987 · `TS` · 调用点 [`src/jev.ts`](https://github.com/a742987/JevLens/blob/HEAD/src/jev.ts)，2026-12-15 模型阅读 · ⚠ `已归档`</sub>

- **[jevlint](https://github.com/Fox-Islam/jevlint)** — 一个 Jev 查询的检查工具：读取你将发给 System One 的状态和问题，指出查询中有哪些写法是文档所说模型处理不好的；其 probe 命令把查询发给 Jev，检查答案是否真正解决了问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Fox-Islam · `TS` · 调用点 [`js/src/typesafe/client.ts`](https://github.com/Fox-Islam/jevlint/blob/HEAD/js/src/typesafe/client.ts)，2026-12-26 模型阅读</sub>

- **[Jevometry](https://github.com/Kunyanli230/Jevometry)** — 面向任意 System One（Jev 及类 Jev）智能体系统的信息几何分析工具包。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kunyanli230 · `Py` · 调用点 [`src/jevometry/adapters/typesafe.py`](https://github.com/Kunyanli230/Jevometry/blob/HEAD/src/jevometry/adapters/typesafe.py)，2026-09-24 阅读</sub>

- **[jevpad](https://github.com/agenteer/jevpad)** — 一个 Jev 问题草稿本：写下你想就某段文本得到回答的问题并运行，就能看到 Jev 被问了什么、答了什么，附有 HTML 报告，以及直连与网关两种路径的比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · agenteer · `Py` · 调用点 [`jevpad/jev.py`](https://github.com/agenteer/jevpad/blob/HEAD/jevpad/jev.py)，2026-12-21 模型阅读</sub>

- **[jevscope](https://github.com/jeiel85/jevscope)** — 本地优先的可视化决策调试器与回归测试台，面向 TypeSafe AI Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jeiel85 · `TS` · 调用点 [`packages/provider-typesafe/src/index.ts`](https://github.com/jeiel85/jevscope/blob/HEAD/packages/provider-typesafe/src/index.ts)，2026-09-24 阅读</sub>

- **[JevTape](https://github.com/Hugo-DDT/JevTape)** — Jev 决策的 Record / Replay 工具：CLI + 本地代理 + JSON 磁带，回放彻底离线。
  <sub>`开源项目` · hugo-ddt · `Java` · 调用点 [`src/main/java/io/jevtape/cassette/RecordedRequest.java`](https://github.com/Hugo-DDT/JevTape/blob/HEAD/src/main/java/io/jevtape/cassette/RecordedRequest.java)，2026-09-24 阅读</sub>

- **[jevtok-ts](https://github.com/aarzhaev/jevtok-ts)** — 面向 Node.js 的 Jev 离线 token 计数和请求计量工具，是 jevtok 的 TypeScript 移植版。库本身不联网即可计算请求的 token 数，其 CLI 可以把同样的请求经 TypeSafe 或 OpenRouter 发给 Jev，比较预测的计数和 Jev 报告的用量。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aarzhaev · `TS` · 调用点 [`src/cli.ts`](https://github.com/aarzhaev/jevtok-ts/blob/HEAD/src/cli.ts)，2026-11-20 模型阅读</sub>

- **[KITE](https://github.com/HengyuLi-Ozaki-lab/kite_population_simulator)** — 一套群体实验研究代码，把 Jev 用作类型化的行为内核：模拟受访者的回答来自固定版本的 Jev，辅以少量旗舰 LLM 的校正，并把人类与模型之间的差异传递到结果中；它是一篇 arXiv 预印本的配套代码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · HengyuLi-Ozaki-lab · `Py` · `choice` · `score` · `noul` · 调用点 [`src/kite/kernel/jev.py`](https://github.com/HengyuLi-Ozaki-lab/kite_population_simulator/blob/HEAD/src/kite/kernel/jev.py)，2026-12-26 模型阅读</sub>

- **[labs](https://github.com/kiarina/labs)** — 用于实验、研究与调查的小型独立项目集。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kiarina · `Py` · 调用点 [`2026/09/17/typesafe-jev-evaluation/client.py`](https://github.com/kiarina/labs/blob/HEAD/2026/09/17/typesafe-jev-evaluation/client.py)，2026-09-22 阅读</sub>

- **[magic-jev-ball](https://github.com/mikecann/magic-jev-ball)** — 一个魔术 8 号球：不随机挑答案，而是去问 Jev。基于 Convex、AI Gateway 与 three.js。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mikecann · `TS` · 调用点 [`convex/jev.ts`](https://github.com/mikecann/magic-jev-ball/blob/HEAD/convex/jev.ts)，2026-09-24 阅读</sub>

- **[mimicry](https://github.com/jxucoder/mimicry)** — 用有界反馈循环把 AI 草稿改写成你自己的语气。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jxucoder · `Py` · 调用点 [`src/mimicry/engine.py`](https://github.com/jxucoder/mimicry/blob/HEAD/src/mimicry/engine.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[n8n-nodes-typesafe](https://github.com/Biztactix/n8n-nodes-typesafe)** — 用于 n8n 的 TypeSafe AI 节点。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · biztactix · `TS` · 调用点 [`nodes/TypeSafe/TypeSafe.node.ts`](https://github.com/Biztactix/n8n-nodes-typesafe/blob/HEAD/nodes/TypeSafe/TypeSafe.node.ts)，2026-09-24 阅读</sub>

- **[n8n-nodes-typesafe-jev](https://github.com/n3ndor/n8n-nodes-typesafe-jev)** — 面向 Jev 结构化 AI 决策的 n8n 社区节点。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · n3ndor · `TS` · 调用点 [`nodes/TypeSafeJev/transport.ts`](https://github.com/n3ndor/n8n-nodes-typesafe-jev/blob/HEAD/nodes/TypeSafeJev/transport.ts)，2026-09-22 阅读</sub>

- **[open-jev-bridge](https://github.com/louis-szeto/open-jev-bridge)** — 把类 Jev 的 System One API（本地托管或 TypeSafe Jev）接入 Codex 和 Claude Code 的 MCP 插件，用于决策任务。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · louis-szeto · `JS` · 调用点 [`bin/open-jev-bridge.mjs`](https://github.com/louis-szeto/open-jev-bridge/blob/HEAD/bin/open-jev-bridge.mjs)，2026-09-24 阅读</sub>

- **[openpave-jev](https://github.com/cnrai/openpave-jev)** — 面向 PAVE 和 Claude 的 jev 命令与技能：向决策模型提出类型化问题（choice、score、noul），无需 LLM 往返就能分类、路由、打分和把关，并设有置信度下限，模型拿不准时以非零码退出。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · cnrai · `JS` · `choice` · `score` · `noul` · 调用点 [`lib/http.js`](https://github.com/cnrai/openpave-jev/blob/HEAD/lib/http.js)，2026-11-23 模型阅读</sub>

- **[openpoke-meets-jev](https://github.com/0xShin0221/openpoke-meets-jev)** — 某助手产品的开源实现。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0xshin0221 · `Py` · 调用点 [`server/jev/client.py`](https://github.com/0xShin0221/openpoke-meets-jev/blob/HEAD/server/jev/client.py)，2026-09-22 阅读</sub>

- **[pi-agent-foreman](https://github.com/alexshpunt/pi-agent-foreman)** — 当 Pi 智能体在活没干完时停下，把它赶回去继续。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · alexshpunt · `TS` · 调用点 [`src/classifier.ts`](https://github.com/alexshpunt/pi-agent-foreman/blob/HEAD/src/classifier.ts)，2026-11-05 模型阅读</sub>

- **[pi-typesafe](https://github.com/twilwa/pi-typesafe)** — 基于 TypeSafe AI System One API（Jev）构建的 Pi 编码智能体扩展。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · twilwa · `TS` · 调用点 [`scripts/jev-bench.ts`](https://github.com/twilwa/pi-typesafe/blob/HEAD/scripts/jev-bench.ts)，2026-09-24 阅读</sub>

- **[pong-jev](https://github.com/safzanpirani/pong-jev)** — 让 Jev 玩雅达利乒乓：每帧一个类型化 Choice 问题，不发送坐标。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · safzanpirani · `TS` · 调用点 [`src/jev.ts`](https://github.com/safzanpirani/pong-jev/blob/HEAD/src/jev.ts)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[r2r-jev](https://github.com/Thneoly/r2r-jev)** — 面向 AI 智能体的持久化治理——用 R2R 把 Jev 的判断变成可回放的关系状态。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · thneoly · `Rs` · 调用点 [`src/jev.rs`](https://github.com/Thneoly/r2r-jev/blob/HEAD/src/jev.rs)，2026-09-24 阅读</sub>

- **[research_desk](https://github.com/0xnairb/research_desk)** — 用 Jev 做快速分析的演示。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0xnairb · `Py` · 调用点 [`app/desk/pipeline.py`](https://github.com/0xnairb/research_desk/blob/HEAD/app/desk/pipeline.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[risc-jev](https://github.com/i2cjak/RISC-jeV)** — 我把 Jev 折腾成了一个 RISC-V CPU。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · i2cjak · `Py` · 调用点 [`jev.py`](https://github.com/i2cjak/RISC-jeV/blob/HEAD/jev.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[river-run-typesafe](https://github.com/ashaazami/river-run-typesafe)** — Python 写的河流射击游戏，由 AI 飞行员驾驶。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ashaazami · `Py` · 调用点 [`typesafe_pilot/pilot.py`](https://github.com/ashaazami/river-run-typesafe/blob/HEAD/typesafe_pilot/pilot.py)，2026-09-22 阅读</sub>

- **[s1 (s1-tui)](https://github.com/tnaftali/s1-tui)** — 一个面向 System One 类型化决策的终端界面：输入一段 state 和一道是非题、选择题或评分题，即可看到答案及其置信度和完整概率分布，作答方是 Apple Silicon 上的本地 Laya 模型（默认）或 TypeSafe API 上的 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tnaftali · `Py` · `noul` · `choice` · `score` · 调用点 [`s1.py`](https://github.com/tnaftali/s1-tui/blob/HEAD/s1.py)，2026-12-02 模型阅读</sub>

- **[scam-shield](https://github.com/ShupingR/scam-shield)** — 由 Jev 驱动的诈骗短信过滤器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · shupingr · `TS` · 调用点 [`src/server/check.ts`](https://github.com/ShupingR/scam-shield/blob/HEAD/src/server/check.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[search-function-test](https://github.com/Shifros/Search-Function-Test)** — 基于 Jev 的试验项目，目标是给博客做搜索功能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · shifros · `JS` · 调用点 [`htr-hero/src/lib/typesafeSearch.js`](https://github.com/Shifros/Search-Function-Test/blob/HEAD/htr-hero/src/lib/typesafeSearch.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[second-thought](https://github.com/KNambiarDJsc/second-thought)** — 从 System One 模型（Laya，以及你自带的类型化决策服务）学习带类型概率决策的基础设施。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · knambiardjsc · `Py` · 调用点 [`src/second_thought/adapters/jev.py`](https://github.com/KNambiarDJsc/second-thought/blob/HEAD/src/second_thought/adapters/jev.py)，2026-09-24 阅读</sub>

- **[should-ai-kill-us-all](https://github.com/hellogumbo/should-ai-kill-us-all)** — 每十分钟问一次 Jev：AI 是否应该毁灭人类。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hellogumbo · `JS` · 调用点 [`functions/api/verdict.js`](https://github.com/hellogumbo/should-ai-kill-us-all/blob/HEAD/functions/api/verdict.js)，2026-09-22 阅读</sub>

- **[System One Playground](https://github.com/dasultras/systemone-playground)** — 一个网页试验场，可以提出原子化的 choice、noul、score 问题，并排比较至多三个 System One 模型（托管的 Jev，或 Ollama、vLLM 上的本地模型），每个答案都给出置信度、差值、熵和红绿灯式结论。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dasultras · `TS` · 调用点 [`lib/backend.ts`](https://github.com/dasultras/systemone-playground/blob/HEAD/lib/backend.ts)，2026-12-13 模型阅读</sub>

- **[systemone-lite](https://github.com/fritzprix/systemone-lite)** — 玩具级的本地 System One 风格决策 API，与官方无关。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fritzprix · `Py` · 调用点 [`scripts/jevbench_eval.py`](https://github.com/fritzprix/systemone-lite/blob/HEAD/scripts/jevbench_eval.py)，2026-09-22 阅读</sub>

- **[tempo-jev-demo](https://github.com/mychaelangelo/tempo-jev-demo)** — 自然语言任务工作区，横向对比多个 AI 模型的表现。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mychaelangelo · `TS` · 调用点 [`src/server/providers/typesafe.ts`](https://github.com/mychaelangelo/tempo-jev-demo/blob/HEAD/src/server/providers/typesafe.ts)，2026-09-22 阅读</sub>

- **[TypeSafe CLI](https://github.com/geilt/typesafe-cli)** — 仅用 Python 标准库的 Jev 命令行工具和智能体技能：按命令行参数或 JSON 给出的 choice、score、noul 问题评估 state，并输出结构化答案。技能告诉编码智能体何时调用它，USE-CASES.md 说明何时带类型的判断胜过聊天模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · geilt · `Py` · `choice` · `score` · `noul` · 调用点 [`typesafe`](https://github.com/geilt/typesafe-cli/blob/HEAD/typesafe)，2026-11-20 模型阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[typesafe-assist](https://github.com/JanOstrowka/typesafe-assist)** — 由 Jev 驱动的 Home Assistant 对话智能体。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · janostrowka · `Py` · 调用点 [`custom_components/typesafe_conversation/api.py`](https://github.com/JanOstrowka/typesafe-assist/blob/HEAD/custom_components/typesafe_conversation/api.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-comment](https://github.com/Hexdigest123/typesafe-comment)** — 用若干启发式规则评估代码注释的小型 Python 包。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hexdigest123 · `Py` · 调用点 [`typesafe_comment/client.py`](https://github.com/Hexdigest123/typesafe-comment/blob/HEAD/typesafe_comment/client.py)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[typesafe-jev-examples](https://github.com/rajivkuriakose/typesafe-jev-examples)** — Jev 的实战示例，今天就能通过 OpenRouter 跑起来。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rajivkuriakose · `Py` · 调用点 [`src/jevx/client.py`](https://github.com/rajivkuriakose/typesafe-jev-examples/blob/HEAD/src/jevx/client.py)，2026-09-22 阅读</sub>

- **[typesafe-jev-mcp](https://github.com/anasbekheit/typesafe-jev-mcp)** — 把 Jev 暴露成类型化 evaluate 工具的 MCP server。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · anasbekheit · `Rs` · 调用点 [`src/jev.rs`](https://github.com/anasbekheit/typesafe-jev-mcp/blob/HEAD/src/jev.rs)，2026-09-22 阅读</sub>

- **[typesafe-jev-tools](https://github.com/wotai-dev/typesafe-jev-tools)** — 一个 Claude Code 钩子：判断你正在写的这个决策到底需不需要模型。附带一份实测的 149 行对比。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · wotai-dev · `TS` · 调用点 [`hooks/typesafe-check.sh`](https://github.com/wotai-dev/typesafe-jev-tools/blob/HEAD/hooks/typesafe-check.sh)，2026-09-24 阅读</sub>

- **[typesafe_chess_eval](https://github.com/AliceRoselia/Typesafe_chess_eval)** — 对 Jev 下棋能力的评测 —— 结论是它下得并不好。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aliceroselia · `Py` · 调用点 [`Chess.py`](https://github.com/AliceRoselia/Typesafe_chess_eval/blob/HEAD/Chess.py)，2026-09-22 阅读</sub>

- **[typesafeai-cli](https://github.com/maddygoround/typesafeai-cli)** — 给你的 AI 智能体配一个能访问 TypeSafe AI Jev 的命令行伙伴。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · maddygoround · `Py` · 调用点 [`src/typesafe_cli/client.py`](https://github.com/maddygoround/typesafeai-cli/blob/HEAD/src/typesafe_cli/client.py)，2026-09-24 阅读</sub>

- **[vd-jev](https://github.com/ondata/vd-jev)** — VisiData 插件：通过 OpenRouter 的决策模型（默认 Jev）对文本列的每个单元格提出一个封闭式问题，再把答案写回为带类型的列：noul 概率、choice 标签或 score 位置，每个都带置信度和各选项的概率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ondata · `Py` · `noul` · `choice` · `score` · 调用点 [`vd_jev.py`](https://github.com/ondata/vd-jev/blob/HEAD/vd_jev.py)，2026-11-21 模型阅读</sub>

- **[wellposed](https://github.com/suraj-phanindra/wellposed)** — 在 jev 请求自信地给出错误答案之前，先对请求本身做检查。 <sub>(机翻)</sub>
  <sub>`开源项目` · suraj-phanindra · `JS` · 调用点 [`skills/wellposed/scripts/semantic.mjs`](https://github.com/suraj-phanindra/wellposed/blob/HEAD/skills/wellposed/scripts/semantic.mjs)，2026-09-24 阅读</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
