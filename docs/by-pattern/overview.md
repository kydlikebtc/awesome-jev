# Overview

<sub>[awesome-jev](../../README.md) · [中文](overview.zh-CN.md)</sub>

_Surveys the model or the space rather than one pattern._

Every catalogued example of this decision — 632 of them. The same rows, with caveats, are in [the index](../../README.md#overview); [the site](https://kydlikebtc.github.io/awesome-jev/?p=overview&lang=en) can filter them further by language, primitive and kind.

What `overview` means in this catalogue, and why a project with code filed only under it counts as not yet indexed by pattern: [docs/patterns.md](../patterns.md#overview).

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 6 · call site 462 · wire shape 129 · example only 0 · independent reports 39 · negative results 0 · no file cited 41. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [Official agent skill for Claude Code](https://docs.typesafe.ai/agent-skill) <sub>`Official docs` · `sh`</sub>
- [typesafe-ai/skills](https://github.com/typesafe-ai/skills) <sub>`Plugin` · `sh`</sub>
- [@typesafe-ai/sdk (TypeScript / JavaScript)](https://github.com/typesafe-ai/typesafe-sdk-js) <sub>`SDK` · `TS` · `JS` · `choice` · `score` · `noul`</sub>
- [system-one-adapter-python](https://github.com/typesafe-ai/system-one-adapter-python) <sub>`SDK` · `Py`</sub>
- [typesafe-sdk (Python)](https://github.com/typesafe-ai/typesafe-sdk-python) <sub>`SDK` · `Py` · `choice` · `score` · `noul`</sub>
- [API reference](https://docs.typesafe.ai/api) <sub>`Official docs` · `sh` · `Py` · `TS`</sub>
- [Models, pricing and limits](https://docs.typesafe.ai/models) <sub>`Official docs` · `sh` · `Py` · `TS`</sub>
- [Primitives: Choice, Score, Noul](https://docs.typesafe.ai/primitives) <sub>`Official docs` · `Py` · `TS` · `choice` · `score` · `noul`</sub>
- [Introducing System One models and Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) <sub>`Article` · ⚠ `vendor numbers`</sub>
- [Jev 1.13 known limitations](https://docs.typesafe.ai/model-jaggedness/jev-1.13) <sub>`Official docs`</sub>
- [Use case map](https://docs.typesafe.ai/concepts/use-case-map) <sub>`Official docs`</sub>

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](../benchmarks.md) sets every benchmark's measurement side by side.

- **[Official agent skill for Claude Code](https://docs.typesafe.ai/agent-skill)** ⭐ — Installs a TypeSafe skill into Claude Code so an agent can write correct Jev calls without you pasting the API shape each time.
  <sub>`Official docs` · ★1k+ · `sh`</sub>

- **[typesafe-ai/skills](https://github.com/typesafe-ai/skills)** ⭐ — The official agent-skills repository behind the Claude Code plugin, holding the SKILL.md that teaches an agent the System One API.
  <sub>`Plugin` · ★1k+ · `sh`</sub>

- **[@typesafe-ai/sdk (TypeScript / JavaScript)](https://github.com/typesafe-ai/typesafe-sdk-js)** ⭐ — The official TypeScript client. Ships ESM, CJS and type declarations, with lowercase choice()/score()/noul() helper factories.
  <sub>`SDK` · ★100+ · `TS` · `JS` · `choice` · `score` · `noul` · call site [`src/types.ts`](https://github.com/typesafe-ai/typesafe-sdk-js/blob/HEAD/src/types.ts), read 2026-09-22</sub>

- **[system-one-adapter-python](https://github.com/typesafe-ai/system-one-adapter-python)** ⭐ — A drop-in TypeSafeClient replacement backed by ordinary LLM APIs, so you can run Jev-shaped code without Jev access.
  <sub>`SDK` · ★100+ · `Py` · cited file [`src/system_one_adapter/_client.py`](https://github.com/typesafe-ai/system-one-adapter-python/blob/HEAD/src/system_one_adapter/_client.py)</sub>

- **[typesafe-sdk (Python)](https://github.com/typesafe-ai/typesafe-sdk-python)** ⭐ — The official Python client. Sync and async clients, retry policy with retry-after support, and Choice/Score/Noul helper classes.
  <sub>`SDK` · ★100+ · `Py` · `choice` · `score` · `noul` · call site [`src/typesafe_sdk/_core/client/aio/client.py`](https://github.com/typesafe-ai/typesafe-sdk-python/blob/HEAD/src/typesafe_sdk/_core/client/aio/client.py), read 2026-09-22</sub>

- **[API reference](https://docs.typesafe.ai/api)** ⭐ — POST /v1/systemone request and response shapes for the core Choice, Score and Noul questions, plus request validation and HTTP error handling.
  <sub>`Official docs` · `sh` · `Py` · `TS`</sub>

- **[Models, pricing and limits](https://docs.typesafe.ai/models)** ⭐ — Native Jev 1.16/1.14/1.13 IDs, aliases, pricing and limits: $0.042/Mtok input, free output, 64k tokens per request and 32k per question by default. Text is the default; images and 262k long context require experimental opt-ins.
  <sub>`Official docs` · `sh` · `Py` · `TS`</sub>

- **[Primitives: Choice, Score, Noul](https://docs.typesafe.ai/primitives)** ⭐ — How to choose and combine the core Choice, Score and Noul question types and define their criteria. Choice supports up to 255 options and Score 2-10 levels.
  <sub>`Official docs` · `Py` · `TS` · `choice` · `score` · `noul`</sub>

- **[Introducing System One models and Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev)** ⭐ — The launch post: what a System One model is, why decisions were split from generation, and the vendor's latency and cost claims.
  <sub>`Article` · Diogo Almeida · ⚠ `vendor numbers`</sub>

- **[Jev 1.13 known limitations](https://docs.typesafe.ai/model-jaggedness/jev-1.13)** ⭐ — The vendor's Jev 1.13 limitations: literal reading, arithmetic and counting, date comparison, indirection, large noisy states and adversarial content.
  <sub>`Official docs`</sub>

- **[Use case map](https://docs.typesafe.ai/concepts/use-case-map)** ⭐ — The vendor's own taxonomy: five headline categories, nineteen industry groups, and ten decision shapes from classification through to structured data extraction.
  <sub>`Official docs`</sub>

- **[langchain](https://github.com/langchain-ai/langchain)** — Framework for building agents and LLM apps. Its TypeSafe package wraps Jev as a LangChain runnable: one request asks noul, choice and score questions about text, JSON or chat messages and returns each answer's probabilities and confidence, so code can act, route or ask a person. <sub>(written by a model)</sub>
  <sub>`Project` · ★100k+ · langchain-ai · `Py` · call site [`libs/partners/typesafe/langchain_typesafe/classifier.py`](https://github.com/langchain-ai/langchain/blob/HEAD/libs/partners/typesafe/langchain_typesafe/classifier.py), read 2026-09-22</sub>

- **[OpenCode Zen: Jev resale](https://github.com/anomalyco/opencode)** — A coding agent whose hosted gateway resells Jev, including a free tier model id.
  <sub>`Integration` · ★100k+ · `TS` · call site [`packages/ai/src/providers/opencode.ts`](https://github.com/anomalyco/opencode/blob/HEAD/packages/ai/src/providers/opencode.ts), read by a model 2026-11-12</sub>

- **[@effect/ai-typesafe](https://github.com/Effect-TS/effect)** — Implements Effect's DecisionModel interface over Jev, with an unusually candid caveat about unverified rounding behaviour.
  <sub>`Integration` · ★10k+ · `TS` · `choice` · `score` · `noul` · call site [`packages/ai/typesafe/src/TypeSafeDecisionModel.ts`](https://github.com/Effect-TS/effect/blob/HEAD/packages/ai/typesafe/src/TypeSafeDecisionModel.ts), read 2026-09-22</sub>

- **[Agent Development Kit (ADK) for Python](https://github.com/google/adk-python)** — Google's open-source Agent Development Kit for Python: its TypesafeClassifier sends choice, binary and score questions to Jev (jev-latest by default) on POST /v1/systemone, a binary question as a noul, and the experimental ClassifierNode routes a workflow on the answers. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10k+ · google · `Py` · `choice` · `noul` · `score` · call site [`src/google/adk/integrations/typesafe/_typesafe_classifier.py`](https://github.com/google/adk-python/blob/HEAD/src/google/adk/integrations/typesafe/_typesafe_classifier.py), read by a model 2026-12-17</sub>

- **[ai](https://github.com/vercel/ai)** — The AI Toolkit for TypeScript. From the creators of Next.js, the AI SDK is a free open-source library for building AI-powered applications and agents <sub>(upstream description)</sub>
  <sub>`SDK` · ★10k+ · vercel · `TS` · call site [`examples/ai-functions/src/decide/typesafe-ai/basic.ts`](https://github.com/vercel/ai/blob/HEAD/examples/ai-functions/src/decide/typesafe-ai/basic.ts), read 2026-09-22</sub>

- **[Bifrost TypeSafe gateway route](https://github.com/maximhq/bifrost/tree/dev/core/providers/typesafe)** — A Go gateway provider that passes the native API through one-to-one, so the official SDKs work by changing only the base URL.
  <sub>`Project` · ★10k+ · `Go` · call site [`core/providers/typesafe/typesafe.go`](https://github.com/maximhq/bifrost/blob/HEAD/core/providers/typesafe/typesafe.go)</sub>

- **[kev](https://github.com/jaredpalmer/kev)** — A trainable, self-hostable family of Jev-like decision models with a System One compatible API, so the official SDK can point at your own server.
  <sub>`Jev-like alternative` · ★10k+ · Jared Palmer · `Py` · `choice` · `score` · `noul` · cited file [`playground/scripts/jev-evaluate.mjs`](https://github.com/jaredpalmer/kev/blob/HEAD/playground/scripts/jev-evaluate.mjs), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[laya](https://github.com/NandhaKishorM/laya)** — A reimplementation of the System One interface, not Jev: its own non-autoregressive checkpoints answer typed choice, score and noul questions over text or JSON in one forward pass, 33 ms for one question on a T4 by the author's measurement, in 100+ languages, with a router that picks the checkpoint. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10k+ · nandhakishorm · `Py` · cited file [`laya-ts/src/shortlist.ts`](https://github.com/NandhaKishorM/laya/blob/HEAD/laya-ts/src/shortlist.ts), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[litellm](https://github.com/BerriAI/litellm)** — AI gateway that calls 100+ LLM providers through one OpenAI-format API. Its TypeSafe guardrail compacts context: for each finished tool exchange in a request it asks Jev a noul, whether the result is still needed for the task, and blanks the results judged no longer relevant. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10k+ · berriai · `Py` · call site [`litellm/proxy/guardrails/guardrail_hooks/typesafe/typesafe.py`](https://github.com/BerriAI/litellm/blob/HEAD/litellm/proxy/guardrails/guardrail_hooks/typesafe/typesafe.py), read 2026-09-22</sub>

- **[Opik TypeSafe tracker](https://github.com/comet-ml/opik/blob/main/sdks/python/src/opik/integrations/typesafe/opik_tracker.py)** — Wraps the sync and async clients so every system_one call is recorded as a traced span.
  <sub>`Project` · ★10k+ · `Py` · call site [`sdks/python/src/opik/integrations/typesafe/opik_tracker.py`](https://github.com/comet-ml/opik/blob/HEAD/sdks/python/src/opik/integrations/typesafe/opik_tracker.py)</sub>

- **[pydantic-ai](https://github.com/pydantic/pydantic-ai)** — Python agent framework, typed end to end, where any model is a string swap away. Its TypeSafe model runs Jev as a decision model: an agent whose job is to decide something uses Jev like any other model, with its output type and tools turned into choice, noul and score questions. <sub>(written by a model)</sub>
  <sub>`Project` · ★10k+ · pydantic · `Py` · call site [`pydantic_ai_slim/pydantic_ai/models/typesafe.py`](https://github.com/pydantic/pydantic-ai/blob/HEAD/pydantic_ai_slim/pydantic_ai/models/typesafe.py), read 2026-09-22</sub>

- **[ax](https://github.com/ax-llm/ax)** — DSPy-style framework for typed LLM programs, TypeScript first and also compiled to Python, Java, C++, Go and Rust. Its native TypeSafe client sends boolean, class and ordered-score signatures to Jev as noul, choice and score questions, and can keep each answer's probabilities and confidence. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · ax-llm · `TS` · call site [`src/ax/ai/typesafe/client.ts`](https://github.com/ax-llm/ax/blob/HEAD/src/ax/ai/typesafe/client.ts), read 2026-09-22</sub>

- **[CLM (Contrastive Language Models)](https://github.com/contrastive-lm/clm)** — CLM-8B, a System One model trained contrastively to connect states with actions, served behind a TypeSafe-compatible API that takes Jev's `noul`, `choice` and `score` questions unchanged. State and action embeddings are cached separately, and a second endpoint ranks candidate answers. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★1k+ · contrastive-lm · `Py` · cited file [`src/clm/server.py`](https://github.com/contrastive-lm/clm/blob/HEAD/src/clm/server.py), read by a model 2026-10-29 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[decider](https://github.com/Mapika/decider)** — A family of System One-style models fine-tuned from an open base for one-pass typed decisions.
  <sub>`Jev-like alternative` · ★1k+ · mapika · `Py` · cited file [`decider/bench/loadtest.py`](https://github.com/Mapika/decider/blob/HEAD/decider/bench/loadtest.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[deep-searcher](https://github.com/zilliztech/deep-searcher)** — Deep-research tool that searches private data in a vector database such as Milvus and reasons over it with an LLM. Its evaluation compares the LLM's own decision to stop searching with a Jev noul on whether the gathered context is enough to answer, over 100 questions. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★1k+ · zilliztech · `Py` · call site [`evaluation/jev_stopping/run_full100.py`](https://github.com/zilliztech/deep-searcher/blob/HEAD/evaluation/jev_stopping/run_full100.py), read 2026-09-22</sub>

- **[DeepOpen](https://github.com/deepopen-com/deepopen)** — Python SDK that runs Laya's open encoder checkpoints locally on Jev-style `noul`, `choice` and `score` questions over text or JSON. A router picks the English, multilingual or typed-decisions checkpoint; the repository adds question templates and Banking77 and CLINC150 intent-classification recipes. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★1k+ · deepopen-com · `Py` · cited file [`deepopen/agent.py`](https://github.com/deepopen-com/deepopen/blob/HEAD/deepopen/agent.py), read by a model 2026-10-29 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[http4k Connect: TypeSafe client](https://github.com/http4k/http4k)** — Kotlin client for TypeSafe's API in http4k Connect: a SystemOne action posts a state and Choice, Noul or Score questions to /v1/systemone with jev-latest as the default model, and a fake TypeSafe server answers the same requests in tests. <sub>(written by a model)</sub>
  <sub>`SDK` · ★1k+ · http4k · `Kt` · call site [`connect/ai/typesafe/client/src/main/kotlin/org/http4k/connect/typesafe/action/SystemOne.kt`](https://github.com/http4k/http4k/blob/HEAD/connect/ai/typesafe/client/src/main/kotlin/org/http4k/connect/typesafe/action/SystemOne.kt), read by a model 2026-11-05</sub>

- **[Jeff](https://github.com/firelex/jeff)** — Library of open decision functions: each adapter answers one narrow question, such as whether a text tries to take control of the model reading it, with a typed result and a calibrated confidence, and abstains when unsure. Its server still answers POST /v1/systemone in Jev's request shape. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★1k+ · firelex · `Py` · cited file [`apps/server/src/jeff_server/systemone.py`](https://github.com/firelex/jeff/blob/HEAD/apps/server/src/jeff_server/systemone.py), read by a model 2026-11-12 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[jevlike](https://github.com/vinnylarouge/jevlike)** — An independent, trainable model with the same input and output shape as Jev: text plus N options in, one probability per option out, in a single pass.
  <sub>`Jev-like alternative` · ★1k+ · vinnylarouge · `Py` · ⚠ `not Jev itself`</sub>

- **[Kiln: Jev adapter](https://github.com/Kiln-AI/Kiln)** — A JSON-Schema-to-question compiler wired into the adapter registry, with an honest note on what it cannot serve.
  <sub>`Integration` · ★1k+ · `Py` · `choice` · `score` · `noul` · call site [`libs/core/kiln_ai/adapters/jev/jev_client.py`](https://github.com/Kiln-AI/Kiln/blob/HEAD/libs/core/kiln_ai/adapters/jev/jev_client.py), read 2026-09-22</sub>

- **[Laravel AI SDK](https://github.com/laravel/ai)** — Laravel's official AI SDK for PHP: beside text, images, audio and embeddings, its classification API asks typed boolean, choice and score questions about a state, and its TypeSafe provider sends them to Jev (jev-latest by default) on POST /v1/systemone, with images through TypeSafe's image header. <sub>(written by a model)</sub>
  <sub>`SDK` · ★1k+ · laravel · `PHP` · `noul` · `choice` · `score` · call site [`src/Gateway/TypeSafeGateway.php`](https://github.com/laravel/ai/blob/HEAD/src/Gateway/TypeSafeGateway.php), read by a model 2026-12-03</sub>

- **[laya](https://github.com/receptron/laya)** — Node.js and TypeScript runner, via ONNX Runtime, for Laya, an open-weight model that copies Jev's System One interface: one forward pass answers choice, score and noul questions about a state, matching the Python reference to four decimals, about 140 ms for three questions on a warm Apple CPU. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · receptron · `TS` · call site [`src/laya.ts`](https://github.com/receptron/laya/blob/HEAD/src/laya.ts), read 2026-09-22</sub>

- **[laya-mlx](https://github.com/mizorewww/laya-mlx)** — Runs Laya's open-weight typed-decision checkpoints, not Jev, natively on Apple Silicon with MLX and no PyTorch or cloud API. Choice, score and noul answers come from one forward pass: 13.4 ms median for a short English decision, 7.4 ms multilingual, by the author's benchmark. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★1k+ · mizorewww · `Py` · cited file [`laya_mlx/serve.py`](https://github.com/mizorewww/laya-mlx/blob/HEAD/laya_mlx/serve.py), read by a model 2026-11-05 · ⚠ `not Jev itself`</sub>

- **[NanoJev](https://github.com/TianyuCodings/NanoJev)** — A self-described nano replica of Jev, for reading rather than for production.
  <sub>`Jev-like alternative` · ★1k+ · `Py` · cited file [`scripts/jev_probe.mjs`](https://github.com/TianyuCodings/NanoJev/blob/HEAD/scripts/jev_probe.mjs) · ⚠ `not Jev itself`</sub>

- **[NeoHorse](https://github.com/TokenRhythm/NeoHorse)** — TokenRhythm's open-weight model family for agent workflows. NeoHorse-Jev-4B, built on NeoHorse-1-4B, answers Choice, Noul and Score by prefill-only inference behind a /v1/systemone-shaped runtime for vLLM, SGLang or Python. The authors report 77.70 across six text benchmark groups. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★1k+ · TokenRhythm · `Py` · cited file [`jev/infer/sglang/jev_runtime/schema.py`](https://github.com/TokenRhythm/NeoHorse/blob/HEAD/jev/infer/sglang/jev_runtime/schema.py), read by a model 2026-10-26 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Ollaya](https://github.com/ollaya-dev/ollaya)** — Runs open decision models locally the way Ollama runs LLMs: pull a model by name and serve it behind a /v1/systemone-compatible daemon, so the TypeSafe SDK works unchanged. The README reports 0.724 typed-decision accuracy for its recommended winnow:e4b against TypeSafe's 0.738 for Jev. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★1k+ · ollaya-dev · `Py` · cited file [`convert/ollaya_convert/bench_public.py`](https://github.com/ollaya-dev/ollaya/blob/HEAD/convert/ollaya_convert/bench_public.py), read by a model 2026-10-24 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[rig-typesafeai](https://github.com/0xPlaygrounds/rig)** — A Rust integration with compile-time-checked option counts, so an over-255 Choice fails to build rather than at runtime.
  <sub>`Integration` · ★1k+ · `Rs` · `choice` · `score` · `noul` · call site [`crates/rig-typesafeai/src/wire.rs`](https://github.com/0xPlaygrounds/rig/blob/HEAD/crates/rig-typesafeai/src/wire.rs), read 2026-09-22</sub>

- **[ruby_llm: TypeSafe provider](https://github.com/crmne/ruby_llm)** — A Ruby provider with a dedicated System One protocol, the main route into Jev from Ruby.
  <sub>`Integration` · ★1k+ · `Rb` · `choice` · `score` · `noul` · call site [`lib/ruby_llm/providers/typesafe.rb`](https://github.com/crmne/ruby_llm/blob/HEAD/lib/ruby_llm/providers/typesafe.rb), read 2026-09-22</sub>

- **[SemIf](https://github.com/TheoLeeCJ/SemIf-OpenJev)** — An independent semantic-if implementation that states up front it is unaffiliated with Jev or TypeSafe.
  <sub>`Jev-like alternative` · ★1k+ · `Py` · ⚠ `not Jev itself`</sub>

- **[StartLux-Decision](https://github.com/StartLuxLabs/StartLux-Decision)** — StartLux's open decision models (0.8B to 27B) with an engine and HTTP server answering choice, noul and score behind a /v1/systemone-compatible API on vLLM, llama.cpp or MLX. AutoThink reasons only below a probability gate. The authors report ranking first on Decision Index 0.3.2. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★1k+ · StartLuxLabs · `Py` · cited file [`v1/startlux_decision/jevfmt.py`](https://github.com/StartLuxLabs/StartLux-Decision/blob/HEAD/v1/startlux_decision/jevfmt.py), read by a model 2026-10-28 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Strands Decider](https://github.com/strands-labs/strands-decider)** — Open decision model for Strands Agents workflows: a 2B Qwen3.5 model, plus Gemma 4 sizes up to 26B-A4B, served behind a /v1/systemone-shaped endpoint and answering noul, choice and score with a confidence. The authors report 180 of 231 public JevBench tasks for the 2B and 207 for the 26B-A4B. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★1k+ · strands-labs · `Py` · cited file [`examples/strands/_client.py`](https://github.com/strands-labs/strands-decider/blob/HEAD/examples/strands/_client.py), read by a model 2026-10-26 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Yao Agents](https://github.com/YaoApp/yao)** — Self-hosted agent workspace that runs agents across your own devices with a task board, isolated workspaces and an open API. Its provider presets carry TypeSafe AI, with jev-latest, as the one decision-model provider beside its text models. <sub>(written by a model)</sub>
  <sub>`Integration` · ★1k+ · yaoapp · `Go` · call site [`llmprovider/presets.yml`](https://github.com/YaoApp/yao/blob/HEAD/llmprovider/presets.yml), read by a model 2026-11-12</sub>

- **[10 Levels of Jev](https://github.com/disler/ten-levels-of-jev)** — Thirty uses of Jev arranged in ten levels, from one smart if statement in plain code to hooks and tools inside the pi coding agent and finally an agent that writes its own questions. A live lab, terminal runner, offline mock with 201 tests and a companion YouTube video. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★100+ · disler · `TS` · `noul` · `choice` · `score` · call site [`.claude/skills/hyper-jev/templates/starter/src/core/client.ts`](https://github.com/disler/ten-levels-of-jev/blob/HEAD/.claude/skills/hyper-jev/templates/starter/src/core/client.ts), read by a model 2026-10-24 · ⚠ `one commit`</sub>

- **[advocaat](https://github.com/pithings/advocaat)** — A small typed client for asking questions about your own data.
  <sub>`SDK` · ★100+ · pithings · `TS` · call site [`src/api.ts`](https://github.com/pithings/advocaat/blob/HEAD/src/api.ts), read 2026-09-22</sub>

- **[AI Backends](https://github.com/donvito/ai-backends)** — Self-hostable API server of ready-made AI endpoints for app builders: its /api/v1/evaluate endpoint passes a caller's state and typed questions to Jev, directly at api.typesafe.ai or as typesafe-ai/jev through the Vercel AI Gateway, and returns Jev's answers. <sub>(written by a model)</sub>
  <sub>`Integration` · ★100+ · donvito · `TS` · call site [`src/services/typesafe.ts`](https://github.com/donvito/ai-backends/blob/HEAD/src/services/typesafe.ts), read by a model 2026-12-17</sub>

- **[AI SDK for Python](https://github.com/vercel-labs/ai-python)** — Vercel's AI SDK for Python, in public beta: its experimental decide() asks typed predicate, choice and score questions about a state; the TypeSafe provider sends them to Jev on POST /v1/systemone, a predicate as a noul, and the AI Gateway provider reaches Jev through Vercel's gateway. <sub>(written by a model)</sub>
  <sub>`SDK` · ★100+ · vercel-labs · `Py` · `noul` · `choice` · `score` · call site [`src/ai/providers/typesafe/protocol.py`](https://github.com/vercel-labs/ai-python/blob/HEAD/src/ai/providers/typesafe/protocol.py), read by a model 2026-12-10</sub>

- **[ai-cli](https://github.com/vercel-labs/ai-cli)** — Vercel Labs' command-line tool for making text, images, video and audio through AI Gateway; its decide command asks typed boolean, choice and score questions about stdin and images, and its default evaluation model is TypeSafe's Jev (typesafe-ai/jev) through AI SDK. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · vercel-labs · `TS` · `noul` · `choice` · `score` · call site [`packages/ai-cli/src/commands/decide.ts`](https://github.com/vercel-labs/ai-cli/blob/HEAD/packages/ai-cli/src/commands/decide.ts), read by a model 2026-12-03 · ⚠ `no licence`</sub>

- **[AIWG](https://github.com/jmagly/aiwg)** — Project context and specialist workflows for the AI tools you already use; its opt-in decision engine offloads bounded decisions, defined as normalized rulesets, to Jev as choice, score or yes/no questions, with a confidence score and a fallback to the assistant's own reasoning. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · jmagly · `TS` · `choice` · `score` · `noul` · call site [`src/decision/adapters/jev.ts`](https://github.com/jmagly/aiwg/blob/HEAD/src/decision/adapters/jev.ts), read by a model 2026-12-25</sub>

- **[awesome-jev (fatwang2)](https://github.com/fatwang2/awesome-jev)** — A sibling directory whose submissions are reviewed by Jev itself, with a notably thorough list of multi-language community clients.
  <sub>`Project` · ★100+ · fatwang2 · `JS` · call site [`.github/workflows/jev-review.yml`](https://github.com/fatwang2/awesome-jev/blob/HEAD/.github/workflows/jev-review.yml)</sub>

- **[Building with TypeSafe Jev](https://github.com/aaddrick/building-with-typesafe-jev)** — Unofficial agent skill that teaches coding agents to design for Jev rather than treat it as a chat model: typed questions, thresholds on calibrated confidence, and links to 150+ community projects sorted by shape with a code sketch for each. Installs in Claude Code, Codex and others. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · aaddrick · `Py` · `noul` · call site [`evals/runs/2026-09-26T11-43-49Z-none/outputs/log-labeler/with-1/label_logs.py`](https://github.com/aaddrick/building-with-typesafe-jev/blob/HEAD/evals/runs/2026-09-26T11-43-49Z-none/outputs/log-labeler/with-1/label_logs.py), read by a model 2026-10-24</sub>

- **[Codemode](https://github.com/shift-labs-ai/codemode)** — Code mode for agents: 204 bundled plugins turn APIs and host functions into actions that agent-written JavaScript calls in a QuickJS sandbox. Its TypeSafe plugin sends a state and choice, score or noul questions to Jev, and first checks the request against Jev's token ceilings. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · michaelliv · `TS` · call site [`packages/codemode-plugins/typesafe/src/shared.ts`](https://github.com/shift-labs-ai/codemode/blob/HEAD/packages/codemode-plugins/typesafe/src/shared.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Convex Coding Evals](https://github.com/convex/convex-evals)** — Convex's coding benchmark adds a decision-model track: 108 multiple-choice questions on Convex knowledge, four options each, covering 90 of its 112 coding evals. Jev answers each as one `choice` through OpenRouter's decisions endpoint; language models answer them through chat completions. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★100+ · convex · `TS` · `choice` · call site [`runner/decisions/providers.ts`](https://github.com/convex/convex-evals/blob/HEAD/runner/decisions/providers.ts), read by a model 2026-10-29</sub>

- **[Decision Index](https://github.com/apolinario/decision-index)** — Reproduction kit for the Decision Index, a leaderboard of typed decision engines (Jev and open models answering choice and noul questions) on 37 public benchmarks, scored chance-corrected. Its http engine sends each request unchanged to any /v1/systemone server; jev-1.13.0 is the reference. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★100+ · apolinario · `Py` · call site [`decision_index/engines/http.py`](https://github.com/apolinario/decision-index/blob/HEAD/decision_index/engines/http.py), read by a model 2026-10-30</sub>

- **[djev](https://github.com/mmastrac/djev)** — Not Jev: a server answering Jev-style questions with DiffusionGemma on vLLM. The answer template is seeded on the canvas with only its slots left as noise, so one denoise step gives a distribution per slot. It serves Jev's request and answer shapes for noul, choice and score, plus span questions. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · mmastrac · `Py` · cited file [`structured_server.py`](https://github.com/mmastrac/djev/blob/HEAD/structured_server.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[djev-spark](https://github.com/mmastrac/djev-spark)** — Container recipe that serves DiffusionGemma 26B-A4B, not Jev, on a DGX Spark through vLLM, with the djev server in front answering Jev-style noul, choice and score requests on /v1/systemone. The cited probe times one choice and one noul over documents of growing length. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · mmastrac · `TS` · call site [`scripts/long-context-probe.py`](https://github.com/mmastrac/djev-spark/blob/HEAD/scripts/long-context-probe.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Drex](https://github.com/nace-ai/drex-decision-models)** — Open-weight decision model from Nace.AI, a Qwen3.6-35B-A3B MoE with a Kev pointer head, that answers choice, score and noul questions in the System One request format over states of at most 131,072 tokens; self-hosted through Nace's llama.cpp or Ollama forks, or through Nace's hosted API.
  <sub>`Jev-like alternative` · ★100+ · Nace.AI · `Py` · `choice` · `score` · `noul` · cited file [`kev/api.py`](https://github.com/nace-ai/drex-decision-models/blob/HEAD/kev/api.py), read by a model 2026-10-25 · ⚠ `not Jev itself` `vendor numbers` `self-submitted`</sub>

- **[Flide](https://github.com/omnijev/flide)** — Inference server for Jev-style decision models behind Jev's /v1/systemone API. It forks the state's computed cache into every question, so each answer matches the question asked alone, and serves open decision models such as OneJev and Open-Jev or Qwen3.5 and Gemma 4 chat models. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · omnijev · `Py` · cited file [`plugins/flide_onejev/format.py`](https://github.com/omnijev/flide/blob/HEAD/plugins/flide_onejev/format.py), read by a model 2026-11-06 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[imajev](https://github.com/mohit67890/imajev)** — Small open models (2B, 4B, 9B) that read the photos, records and text a business already has and answer in the options you set, each with a probability and an explicit can't-tell, so a system acts when sure and hands the rest to a person. The author reports first place of 91 on JevBench v1.4.2.2. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · mohit67890 · `Py` · cited file [`results/benchmarks/fast-decisions/imajev-4b/run_fastdec.py`](https://github.com/mohit67890/imajev/blob/HEAD/results/benchmarks/fast-decisions/imajev-4b/run_fastdec.py), read by a model 2026-10-24 · ⚠ `not Jev itself` `vendor numbers` `marketing`</sub>

- **[Instructor for PHP](https://github.com/cognesy/instructor-php)** — PHP monorepo for structured LLM output whose Polyglot package has a typed Decision API: `Decision::using('typesafe')` sends Jev `noul`, `choice` and `score` questions and returns typed answers with probabilities and confidence. The same API has drivers for other System One providers. <sub>(written by a model)</sub>
  <sub>`SDK` · ★100+ · cognesy · `PHP` · `noul` · `choice` · `score` · call site [`packages/polyglot/src/Decision/Drivers/TypeSafe/TypesafeRequestAdapter.php`](https://github.com/cognesy/instructor-php/blob/HEAD/packages/polyglot/src/Decision/Drivers/TypeSafe/TypesafeRequestAdapter.php), read by a model 2026-10-29</sub>

- **[ippon](https://github.com/sqwishai/ippon)** — Sqwish Labs' runtime for local decision models on Apple silicon Macs: it serves Jev's System One shape at POST /v1/systemone, Perplexity's and SGLang's /v1/decisions and its own /v1/decide for its Kettei Core and Kettei Dot models and other open decision models, with plugins for coding agents. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · sqwishai · `Py` · cited file [`src/ippon/serve.py`](https://github.com/sqwishai/ippon/blob/HEAD/src/ippon/serve.py), read by a model 2026-12-10 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Jeeves](https://github.com/PostHog/jeeves)** — PostHog's open 9B Jev-like model (Qwen3.5-9B, LoRA, pointer head) that answers noul, choice and score directly when confident and reasons first when not, with a diffusion drafter, training code and data. The authors report it ahead of Jev on JevBench's public tiers. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · posthog · `Py` · cited file [`sdk/jeeves_sdk/__init__.py`](https://github.com/PostHog/jeeves/blob/HEAD/sdk/jeeves_sdk/__init__.py), read by a model 2026-10-24 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[jeff](https://github.com/logan-markewich/jeff)** — Self-hosted reimplementation of Jev's System One API, not Jev: GLiFormer, a 400M-parameter encoder, answers choice, score and noul questions, so the official SDK works by pointing its base URL at it. Cheaper but less accurate: 75.5% on AG News topics against Jev's 90.5%, by the author's run. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · logan-markewich · `Py` · cited file [`bench/jevbench.py`](https://github.com/logan-markewich/jeff/blob/HEAD/bench/jevbench.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[Jev](https://github.com/cobusgreyling/Jev)** — Unofficial Jev showcase and lab: a smart-home demo that asks 13 questions in one call and lets code flip the lights, a playground for choice, score and noul with a policy in code, a cost lab, and a JS package that routes models and screens inputs for agent loops. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · cobusgreyling · `Py` · call site [`jev_lab/client.py`](https://github.com/cobusgreyling/Jev/blob/HEAD/jev_lab/client.py), read 2026-09-24</sub>

- **[jev (jevos)](https://github.com/feder-cr/jev)** — One CPU-only binary that serves an open model, jevos-v5, behind Jev's POST /v1/systemone: noul, choice and score answers with probabilities in about 30–130 ms on a laptop, no Python. Weights on Hugging Face and as GGUF; the author's 7-task benchmark has Jev ahead on accuracy. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · feder-cr · `C++` · cited file [`src/server.cpp`](https://github.com/feder-cr/jev/blob/HEAD/src/server.cpp), read by a model 2026-10-24 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Jev workflow builder](https://github.com/ctnicholas/jev-workflow-builder)** — Liveblocks demo of a multiplayer workflow builder: people wire Jev nodes, whose choice, score and noul questions they write, together with LLM nodes on a shared canvas, call a workflow through a REST API and preview test runs; the server sends each Jev node's questions to the TypeSafe API. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · ctnicholas · `TS` · call site [`app/workflow/server/typesafe.ts`](https://github.com/ctnicholas/jev-workflow-builder/blob/HEAD/app/workflow/server/typesafe.ts), read by a model 2026-12-10 · ⚠ `no licence` `3rd-party key`</sub>

- **[jev-docs-zh](https://github.com/datawhalechina/jev-cookbook)** — Jev 模型（TypeSafe AI）官方使用文档的中文翻译 \| Unofficial Chinese translation of the official Jev (TypeSafe AI) docs — https://docs.typesafe.ai
  <sub>`Project` · ★100+ · bald0wang · `Py` · call site [`dist/assets/search-index.js`](https://github.com/datawhalechina/jev-cookbook/blob/HEAD/dist/assets/search-index.js), read 2026-09-22</sub>

- **[jev-experiments](https://github.com/dabit3/jev-experiments)** — Nader Dabit's collection of small Jev experiments, one per folder: a commit reviewer, a shell guard, a send guard, a log sentinel, instant search, reranking, a voice-turn detector and more.
  <sub>`Project` · ★100+ · dabit3 · `TS` · call site [`commit-sentry/src/jev.ts`](https://github.com/dabit3/jev-experiments/blob/HEAD/commit-sentry/src/jev.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-foundation-models](https://github.com/peterfriese/system-one-foundation-models)** — Swift 6 bridge letting Apple's Foundation Models call Jev and similar models: a @Generable type's Bool fields become nouls, enums choices and @Guide ranges scores, answered against app state with probabilities. Jev's API is the default; on-device Core ML and self-hosted backends are optional. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · peterfriese · `Swift` · call site [`Sources/JevFoundationModels/JevLanguageModel.swift`](https://github.com/peterfriese/system-one-foundation-models/blob/HEAD/Sources/JevFoundationModels/JevLanguageModel.swift), read 2026-09-22</sub>

- **[jev-skill](https://github.com/wuyoscar/jev-skill)** — An agent skill plus CLI that validates all three primitives, requires explicit consent before a billed call, and forbids inventing output when simulating.
  <sub>`Plugin` · ★100+ · `Py` · `choice` · `score` · `noul` · call site [`skills/jev/scripts/jev.py`](https://github.com/wuyoscar/jev-skill/blob/HEAD/skills/jev/scripts/jev.py), read 2026-09-22</sub>

- **[Jev-Style](https://github.com/lawrence3699/jev-style)** — Small local decision models on Qwen3.5 (2B and 0.8B) with a /v1/systemone server, an MCP server with decide, noul, choice and score tools, a Claude Code PreToolUse guard and an eval command for your own labels. The author reports 73.6% on JevBench v1.4.1's public items, self-run. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · lawrence3699 · `Py` · cited file [`jev_style/client.py`](https://github.com/lawrence3699/jev-style/blob/HEAD/jev_style/client.py), read by a model 2026-10-24 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Jeva](https://github.com/LiQiiiii/Jeva)** — Research System One model from the National University of Singapore (Jeva-4B). The encoder reads the state and each option separately, so option order does not matter, options can be cached and a null answer is explicit. Its Python `system_one` takes Jev-style Choice, Noul and Score questions. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · LiQiiiii · `Py` · cited file [`src/jeva/inference.py`](https://github.com/LiQiiiii/Jeva/blob/HEAD/src/jeva/inference.py), read by a model 2026-10-28 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[JevAny](https://github.com/SimpleJev/JevAny)** — JevAny: a calibrated decision layer for RL, agents and model harnesses that returns typed answers and option probabilities in one prefill pass — an open 27B model on a Qwen backbone, not Jev.
  <sub>`Jev-like alternative` · ★100+ · weitianxin · `Py` · cited file [`jevany/api.py`](https://github.com/SimpleJev/JevAny/blob/HEAD/jevany/api.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[jevbench](https://github.com/fstandhartinger/jevbench)** — Benchmark Heaven's benchmark for Jev and Jev-compatible decision models: noul, choice and score tasks, sent through a /v1/systemone adapter and scored for accuracy, calibration, latency and cost. Release v1.6.1 (2026-10-06); some inputs are sealed, so it cannot be fully rerun independently. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★100+ · fstandhartinger · `Py` · call site [`jevbench/adapters/typesafe.py`](https://github.com/fstandhartinger/jevbench/blob/HEAD/jevbench/adapters/typesafe.py), read 2026-09-22</sub>

- **[jevchat](https://github.com/kyle-pena-nlp/jevchat)** — Turns Jev into a chatbot <sub>(upstream description)</sub>
  <sub>`Project` · ★100+ · kyle-pena-nlp · `Py` · call site [`jevchat/client.py`](https://github.com/kyle-pena-nlp/jevchat/blob/HEAD/jevchat/client.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jevk5](https://github.com/allebee/jevk5)** — Open-weight reimplementation of Jev's interface, not Jev: Qwen3.5-4B with a distilled LoRA answers noul, choice and score questions through a TypeSafe-style endpoint, about 13 ms on an H100. JevBench v1.4 ranked its v0.2 second of 76 systems, at 62.04 to Jev's 63.29. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · allebee · `Py` · cited file [`jevk5/prompt.py`](https://github.com/allebee/jevk5/blob/HEAD/jevk5/prompt.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[Jevmind](https://github.com/dealerdefi/Jevmind)** — An agent's decisions pulled out of its prose into one place: typed answers with a confidence, behind a gate written in code, sealed in a ledger, graded and learned from. Runs offline on a local rules brain; Jev can be swapped in with one flag.
  <sub>`Project` · ★100+ · dealerdefi · `Py` · call site [`src/jevmind/brain.py`](https://github.com/dealerdefi/Jevmind/blob/HEAD/src/jevmind/brain.py), read 2026-09-24</sub>

- **[jiwo](https://github.com/jiwidi/jiwo)** — Open decision models on Qwen3.5 (jiwo-0.8b and jiwo-4b) that answer Jev's POST /v1/systemone request with a probability for every option in one forward pass, generating no text. The author reports public Decision Index 0.3 scores of 29.58 and 46.06 and a median request of about 50 ms on one H100. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · jiwidi · `Py` · cited file [`src/jiwo/cli.py`](https://github.com/jiwidi/jiwo/blob/HEAD/src/jiwo/cli.py), read by a model 2026-10-26 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[laya-php](https://github.com/marcreichel/laya-php)** — PHP 8.4 and Laravel SDK for Laya, the open multilingual decision engine: describe a decision as a readonly class with enums, and laya-serve's /v1/systemone endpoint answers it as a typed object with a confidence per answer. It adds a fake for tests, caching, events and batch prediction. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · marcreichel · `PHP` · cited file [`src/Laya.php`](https://github.com/marcreichel/laya-php/blob/HEAD/src/Laya.php), read by a model 2026-10-28 · ⚠ `not Jev itself`</sub>

- **[laya-server](https://github.com/1Panel-dev/laya-server)** — Not Jev: a self-hosted server and web console for Laya's decision models that takes Jev's request format at the same path, with API keys, usage stats and the multilingual model in one Docker image. Answers come from Laya, so thresholds tuned on Jev's noul, choice or score answers may not carry over. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · 1panel-dev · `TS` · cited file [`backend/server/main.py`](https://github.com/1Panel-dev/laya-server/blob/HEAD/backend/server/main.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[localjev](https://github.com/githubnext/localjev)** — GitHub Next's local, Jev-compatible POST /v1/systemone API in TypeScript, reading probabilities from a DiffusionGemma model through a one-step structured read on a patched vLLM. It reimplements the wire, not the model.
  <sub>`Jev-like alternative` · ★100+ · githubnext · `TS` · cited file [`src/server.ts`](https://github.com/githubnext/localjev/blob/HEAD/src/server.ts), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[Micdrop](https://github.com/Godefroy/micdrop)** — Open-source TypeScript SDK for real-time voice conversations with AI on your own Node server; its @micdrop/typesafe package classifies each user turn with Jev when it ends, asking the choice, score and noul questions the developer defines, with the turn before as history. <sub>(written by a model)</sub>
  <sub>`Integration` · ★100+ · Godefroy · `TS` · `choice` · `score` · `noul` · call site [`packages/typesafe/src/TypesafeClassifier.ts`](https://github.com/Godefroy/micdrop/blob/HEAD/packages/typesafe/src/TypesafeClassifier.ts), read by a model 2026-12-17</sub>

- **[OneJev](https://github.com/OmniJev/OneJev)** — Multimodal open decision model on Qwen (0.8B, 4B, 9B and 27B) that returns calibrated probabilities for typed questions about screenshots, photos, video and text, with a local server the official TypeSafe SDK talks to unchanged. The authors report 69.49 for the 27B on the public Decision Index 0.3. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · omnijev · `Py` · cited file [`examples/official_sdk.py`](https://github.com/OmniJev/OneJev/blob/HEAD/examples/official_sdk.py), read by a model 2026-10-24 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[open-jev](https://github.com/daseinlabs/open-jev)** — Local reimplementation of System One-style option scoring, not Jev: Gemma 3 4B prefills the context once and scores every pre-written option in one forward pass, a softmax giving each option's probability, on MLX or PyTorch, with per-task fine-tuning. A Doom demo picks actions this way. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · daseinlabs · `Py` · cited file [`openjev/server.py`](https://github.com/daseinlabs/open-jev/blob/HEAD/openjev/server.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[Open-Jev](https://github.com/Zefan-Cai/Open-Jev)** — Open-Jev-27B, an open-weight model that returns typed probabilities for a context, questions and candidates without generating an answer — a Jev-style decision model you can run yourself.
  <sub>`Jev-like alternative` · ★100+ · zefan-cai · `Py` · cited file [`jev/eval_frontier.py`](https://github.com/Zefan-Cai/Open-Jev/blob/HEAD/jev/eval_frontier.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[OpenAI Scala Client](https://github.com/cequence-io/openai-scala-client)** — Async Scala client for OpenAI and many other providers: its typesafe-client module sends System One requests with noul, choice, score and box questions to Jev on TypeSafe's API, or through OpenRouter or Vercel AI Gateway, with routines for typed decisions and re-ranking. <sub>(written by a model)</sub>
  <sub>`SDK` · ★100+ · cequence-io · `Scala` · `noul` · `choice` · `score` · call site [`typesafe-client/src/main/scala/io/cequence/openaiscala/typesafe/service/impl/TypeSafeServiceImpl.scala`](https://github.com/cequence-io/openai-scala-client/blob/HEAD/typesafe-client/src/main/scala/io/cequence/openaiscala/typesafe/service/impl/TypeSafeServiceImpl.scala), read by a model 2026-12-04</sub>

- **[OpenDecision](https://github.com/deepanwadhwa/OpenDecision)** — An open-source semantic decision engine running a local zero-shot model, with a FastAPI server proven wire-compatible with the official SDK.
  <sub>`Jev-like alternative` · ★100+ · deepanwadhwa · `Py` · `choice` · `score` · `noul` · cited file [`examples/m3_typesafe_sdk_demo.py`](https://github.com/deepanwadhwa/OpenDecision/blob/HEAD/examples/m3_typesafe_sdk_demo.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[openjev](https://github.com/razorback16/openjev)** — A Jev-compatible decision server on an open diffusion model.
  <sub>`Jev-like alternative` · ★100+ · razorback16 · `Py` · cited file [`openjev/api.py`](https://github.com/razorback16/openjev/blob/HEAD/openjev/api.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[OpenJev](https://github.com/SiliconLabAI/OpenJev)** — Open-source playground for System One-style questions, not Jev: you write a state and choice, score and noul questions and get typed answers from one of three backends, an LLM scoring each option, one JSON call to any OpenAI-compatible model, or Mapika's open decider weights. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · siliconlabai · `TS` · cited file [`src/App.tsx`](https://github.com/SiliconLabAI/OpenJev/blob/HEAD/src/App.tsx), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[openjev-sglang](https://github.com/ekzhang/openjev-sglang)** — A Jev-compatible endpoint served from open models, prefill only.
  <sub>`Jev-like alternative` · ★100+ · ekzhang · `Py` · cited file [`src/openjev/api.py`](https://github.com/ekzhang/openjev-sglang/blob/HEAD/src/openjev/api.py), read 2026-09-22 · ⚠ `not Jev itself` `no licence` `archived`</sub>

- **[Phocinae-Largha-150M-v1](https://github.com/Phocinae/Phocinae-Largha-150M-v1)** — A 144.3M-parameter bilingual (English and Chinese) typed decision model fine-tuned from mmBERT-small, answering noul, choice and score with zero output tokens through a /v1/systemone-compatible server, and runnable on CPU. The card leads with 0.791 typed accuracy in English and 0.848 in Chinese. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · Phocinae · `Py` · cited file [`tools/check_server_documented_api.py`](https://github.com/Phocinae/Phocinae-Largha-150M-v1/blob/HEAD/tools/check_server_documented_api.py), read by a model 2026-10-26 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[pi-fabric](https://github.com/fabric-runtime/pi-fabric)** — Runtime that gives the Pi coding agent one programmable tool for tools, MCP servers, agents and workflows, run as checked TypeScript or sandboxed Python. Its Jev skills add typed judgments: a foreman that watches coding work each turn and flags blockers, and bounded loops such as ticket triage. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · monotykamary · `TS` · call site [`src/jev/routes.ts`](https://github.com/fabric-runtime/pi-fabric/blob/HEAD/src/jev/routes.ts), read 2026-09-22</sub>

- **[reflex](https://github.com/kshetrajna12/reflex)** — Open re-creation of Jev on a frozen open-weights model (Qwen3.5-4B by default): a FastAPI server answers Jev's POST /v1/systemone request with a probability for every option in one forward pass on your own GPU, in about 200 ms, and a WebGPU demo runs in the browser. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · kshetrajna12 · `Py` · cited file [`src/reflex/server.py`](https://github.com/kshetrajna12/reflex/blob/HEAD/src/reflex/server.py), read by a model 2026-12-04 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[req_llm](https://github.com/agentjido/req_llm)** — Elixir library that gives LLM providers one request and response shape, built on Req and Finch. Its evaluate/4 sends named choice, boolean and score questions about a text or JSON state to Jev, directly or through OpenRouter, and returns each answer's probabilities; TypeSafe serves no chat. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · agentjido · `Ex` · call site [`lib/req_llm/providers/typesafe.ex`](https://github.com/agentjido/req_llm/blob/HEAD/lib/req_llm/providers/typesafe.ex), read 2026-09-22</sub>

- **[rizzo-flow](https://github.com/Rizzo-AI-Academy/rizzo-flow)** — Local reimplementation of Jev's interface, not Jev: the open Spark-X2.5 model with the author's LoRA fine-tune, on llama.cpp, answers noul, choice and score questions on a Jev-style endpoint. On typed-decisions it scored 0.648 to the base model's 0.574, below Jev; probabilities are uncalibrated. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · rizzo-ai-academy · `Py` · cited file [`src/rizzo_flow/compat.py`](https://github.com/Rizzo-AI-Academy/rizzo-flow/blob/HEAD/src/rizzo_flow/compat.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[RSI-Jev](https://github.com/Shanghua-Gao/RSI-Jev)** — An agent loop that proposes hypotheses, pre-registers predictions, trains and retires open decision models answering noul, choice and score in the /v1/systemone shape; 496 experiments written up, failures included. The author reports 65.64 on the public Decision Index 0.3 set for the 27B VL model. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · shanghua-gao · `Py` · cited file [`rsijev/contract.py`](https://github.com/Shanghua-Gao/RSI-Jev/blob/HEAD/rsijev/contract.py), read by a model 2026-10-24 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[simple-jev](https://github.com/featherless-ai/simple-jev)** — Turns any open-weights model into a Jev-shaped endpoint by reading next-token logits, with the server constructing the JSON rather than the model generating it.
  <sub>`Jev-like alternative` · ★100+ · `Py` · cited file [`hf-server/hf_server.py`](https://github.com/featherless-ai/simple-jev/blob/HEAD/hf-server/hf_server.py) · ⚠ `not Jev itself`</sub>

- **[typesafe-mcp](https://github.com/itsmostafa/system-one-connector)** — The easiest first step once you have a key: registers Jev into Claude Code, Claude Desktop, Codex and Pi with one command.
  <sub>`Plugin` · ★100+ · `Go` · `choice` · `score` · `noul` · call site [`cmd/evaluate/main.go`](https://github.com/itsmostafa/system-one-connector/blob/HEAD/cmd/evaluate/main.go), read 2026-09-22</sub>

- **[Valen](https://github.com/Valen-Team/Valen)** — Apache-2.0 multimodal decision models (Valen-Decision-1.5, 0.8B to 27B) answering `choice`, `score` and `noul` questions about text, images and video, plus `bbox` questions that return a box. Native, ONNX and GGUF weights, training code, and `/v1/systemone` serving via vLLM, SGLang or llama.cpp.
  <sub>`Jev-like alternative` · ★100+ · Valen-Team · `Py` · cited file [`serving/vllm/src/valen_vllm/endpoint.py`](https://github.com/Valen-Team/Valen/blob/HEAD/serving/vllm/src/valen_vllm/endpoint.py), read by a model 2026-11-13 · ⚠ `not Jev itself` `vendor numbers` `self-submitted`</sub>

- **[vLLM Jev](https://github.com/mode-io/vllm-jev)** — vLLM-based serving engine for open Jev-shaped decision models such as Valen: scores choice, noul and score candidates through prefill with shared-prefix reuse, with image and video inputs and an MLX path for Apple Silicon. The author reports 4.3× over Valen's PyTorch reference on one video run. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · mode-io · `Py` · cited file [`vllm_jev/endpoint.py`](https://github.com/mode-io/vllm-jev/blob/HEAD/vllm_jev/endpoint.py), read by a model 2026-10-24 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[von](https://github.com/wfzyx/von)** — Archived reimplementation of the System One interface, not Jev: a 395M-parameter ModernBERT encoder that answers choice, noul and score questions in one forward pass on CPU or GPU, served on a /v1/systemone endpoint, so code written for Jev can switch by changing the base URL. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · wfzyx · `Py` · cited file [`js/src/client.ts`](https://github.com/wfzyx/von/blob/HEAD/js/src/client.ts), read 2026-09-24 · ⚠ `not Jev itself` `archived`</sub>

- **[arbiter](https://github.com/0xBakeer/arbiter)** — Serving layer for typed-decision models on your GPU or Mac: Laya's three checkpoints today, routed per request, behind a Jev-compatible /v1/systemone, with micro-batching, a playground, an MCP server and a Claude Code plugin. The author measured one question in 20.9 ms and fifty in 152 ms on a GB10. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · 0xBakeer · `Py` · cited file [`server/app.py`](https://github.com/0xBakeer/arbiter/blob/HEAD/server/app.py), read by a model 2026-10-31 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Ask Jev (问问 Jev)](https://github.com/kuhung/ask-jev)** — Retro web app for everyday dilemmas: it asks Jev a noul question for should-I questions, a choice among your options for pick-one questions, and a score for how rational or impulsive a choice is, and shows the verdict with its confidence. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · kuhung · `TS` · `noul` · `choice` · `score` · call site [`app/api/jev/route.ts`](https://github.com/kuhung/ask-jev/blob/HEAD/app/api/jev/route.ts), read by a model 2026-12-05 · ⚠ `no licence`</sub>

- **[ask-jev-skill](https://github.com/shantanugoel/ask-jev-skill)** — Skill for Hermes, and other agents, to ask typesafe's jev <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · shantanugoel · `Py` · call site [`scripts/askjev.py`](https://github.com/shantanugoel/ask-jev-skill/blob/HEAD/scripts/askjev.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[awesome-jev-prompts](https://github.com/vicfei/awesome-jev-prompts)** — Question-design pattern library for Jev typed decisions: 51 entries / 9 categories (choice, score, noul, routing, guardrails, calibration, embodied & multimodal, anti-patterns), bilingual EN/中文, each entry sourced under a four-level verification policy.
  <sub>`Tutorial` · ★10+ · vicfei · `Py` · ⚠ `self-submitted`</sub>

- **[BrighTO-Router](https://github.com/thusinh1969/BrighTO_Router)** — Not Jev: a self-hosted Rust LLM gateway and load balancer whose /v1/systemone and /v1/decisions routes forward Jev-shaped Choice and Noul requests to Jev-compatible backends such as Ollaya with Laya or Quyết, beside its chat, embedding, rerank and transcription routes. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · thusinh1969 · `Rs` · `choice` · `noul` · cited file [`src/handlers.rs`](https://github.com/thusinh1969/BrighTO_Router/blob/HEAD/src/handlers.rs), read by a model 2026-11-05 · ⚠ `not Jev itself`</sub>

- **[Bud Decision Studio](https://github.com/BudEcosystem/Bud-Decision-Studio)** — Desktop app for macOS, Windows and Linux that installs a local engine and runs eleven open decision models (Kev, Laya, Lev and others) behind TypeSafe's /v1/systemone API and the OpenRouter and Vercel gateway routes, with a playground, evaluation, decision history and a trainer. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · BudEcosystem · `Py` · cited file [`basal/server.py`](https://github.com/BudEcosystem/Bud-Decision-Studio/blob/HEAD/basal/server.py), read by a model 2026-10-28 · ⚠ `not Jev itself` `no licence`</sub>

- **[CARVE](https://github.com/futurixai-and-quantum-works/carve-jev)** — Open Jev-like model family on Qwen3.8-27B served by vLLM: each question is answered with one output token by scoring only the candidate letters mapped to its options, behind a TypeSafe-compatible /v1/systemone server for noul, choice and score. Profiles trade zero-shot speed for few-shot accuracy. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · futurixai-and-quantum-works · `Py` · cited file [`src/carve/server.py`](https://github.com/futurixai-and-quantum-works/carve-jev/blob/HEAD/src/carve/server.py), read by a model 2026-11-04 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[choosekit](https://github.com/notxf1le/choosekit)** — TypeScript library that scores a fixed set of choices from a model's log probabilities through llama.cpp, Ollama or OpenRouter. Its benchmarks put Jev 1.13 at 53.6% on a 1,000-question SuperGPQA sample, and level with a local Qwen 3.8 27B on SemIf's 144 cases at 96.53%. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · notxf1le · `TS` · `JS` · `choice` · call site [`benchmarks/run-supergpqa.mjs`](https://github.com/notxf1le/choosekit/blob/HEAD/benchmarks/run-supergpqa.mjs), read by a model 2026-11-05</sub>

- **[Decis](https://github.com/chaitin/Decis)** — Self-hostable inference server for open decision models that implements the /v1/systemone contract, so the official TypeSafe SDK only needs base_url changed. One Docker image per engine with weights inside (laya-multilingual, kev-0.8b and two Jeff builds), plus a game playground. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · chaitin · `Py` · cited file [`examples/python_sdk.py`](https://github.com/chaitin/Decis/blob/HEAD/examples/python_sdk.py), read by a model 2026-10-24 · ⚠ `not Jev itself`</sub>

- **[decision-cli](https://github.com/cafe3310/decision-cli)** — Runs local LLMs on Apple Silicon (MLX) as decision models by reading the candidate tokens' logits from one prefill step, and serves them through Jev's POST /v1/systemone shape (noul, choice, score) and a batch CLI with a SQLite cache. Text and images. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · cafe3310 · `Go` · cited file [`internal/server/server.go`](https://github.com/cafe3310/decision-cli/blob/HEAD/internal/server/server.go), read by a model 2026-11-13 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[diffusion-jev-sglang](https://github.com/Hangzhi/diffusion-jev-sglang)** — A Jev-like decision engine powered by DiffusionGemma and SGLang. Jev with eyes. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · hangzhi · `Py` · cited file [`scripts/compare_jevbench.py`](https://github.com/Hangzhi/diffusion-jev-sglang/blob/HEAD/scripts/compare_jevbench.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[dohnuts.cpp](https://github.com/DreamBlooms/dohnuts.cpp)** — The same decisions, on CPU. System One model that can run on your Personal Computer. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · dreamblooms · `C++` · cited file [`scripts/compare/ref_decider.py`](https://github.com/DreamBlooms/dohnuts.cpp/blob/HEAD/scripts/compare/ref_decider.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[duckdb-jev](https://github.com/colliber/duckdb-jev)** — DuckDB extension: typed Jev answers as real SQL types <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · colliber · `C++` · call site [`src/include/jev_secret.hpp`](https://github.com/colliber/duckdb-jev/blob/HEAD/src/include/jev_secret.hpp), read 2026-09-24</sub>

- **[edgejev](https://github.com/yzfly/edgejev)** — 离线可用的本地类型化决策：4 核 CPU 单题 15.6ms。Local & offline Jev / System One inference on CPU — ONNX + INT8, no torch at runtime. 支持 laya / kev / PlayJev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · yzfly · `Py` · call site [`edgejev/serve.py`](https://github.com/yzfly/edgejev/blob/HEAD/edgejev/serve.py), read 2026-09-22</sub>

- **[EuLLM](https://github.com/eullm/eullm)** — Local-first inference engine in one binary, from a Raspberry Pi to EuroHPC machines, with Ollama and OpenAI APIs and a /v1/systemone decision mode in Jev's request shape: a local model reads noul, choice and score answers from its next-token probabilities, so a Jev client can point at it. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · eullm · `Rs` · cited file [`engine/src/api/systemone.rs`](https://github.com/eullm/eullm/blob/HEAD/engine/src/api/systemone.rs), read by a model 2026-11-27 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[fastjev](https://github.com/chengyongru/fastjev)** — SDK-first, independently maintained SemIf fork for fast, self-hosted semantic decisions. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · chengyongru · `Py` · cited file [`demo/jev-ultrafast/record.py`](https://github.com/chengyongru/fastjev/blob/HEAD/demo/jev-ultrafast/record.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[Fovea-4B](https://github.com/sivasuthan9/fovea)** — Open 4B decision model for images: given a photo, document, receipt, chart or screenshot, a JSON state and a typed noul, choice or score question, it returns a probability for every allowed answer in one forward pass, served over TypeSafe's System One API so its clients work unchanged. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · sivasuthan9 · `Py` · cited file [`fovea_sdk/server.py`](https://github.com/sivasuthan9/fovea/blob/HEAD/fovea_sdk/server.py), read by a model 2026-11-12 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[go-jev](https://github.com/mattn/go-jev)** — Go SDK and CLI for TypeSafe Jev: typed decisions (yes/no, choice, score) from a model <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · mattn · `Go` · call site [`jev.go`](https://github.com/mattn/go-jev/blob/HEAD/jev.go), read 2026-09-24</sub>

- **[go-system-one](https://github.com/rcarmo/go-system-one)** — when a gopher met Jev <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · rcarmo · `Go` · call site [`docs/benchmarks/data/jevbench-public-20260923/protocol/aggregate.py`](https://github.com/rcarmo/go-system-one/blob/HEAD/docs/benchmarks/data/jevbench-public-20260923/protocol/aggregate.py), read 2026-09-24</sub>

- **[Groot 1](https://github.com/leofmarciano/groot)** — Open typed-decision models (482M Groot 1 and 149M Groot 1 S, on mmBERT) that speak the System One request format, with choice, score and noul questions, so existing jev-latest clients can point at them; trained in English and Portuguese, with a pure Bend forward pass. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · leofmarciano · `Py` · cited file [`groot1/bench.py`](https://github.com/leofmarciano/groot/blob/HEAD/groot1/bench.py), read by a model 2026-11-06 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[GS1 (General System One)](https://github.com/bigai-nlco/GS1)** — Family of open decision models from BIGAI that answer choice, noul and score questions with probabilities and no generated tokens, served by a FastAPI app on Jev's POST /v1/systemone path so Jev clients can point at it. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · bigai-nlco · `Py` · cited file [`gs1/api/app.py`](https://github.com/bigai-nlco/GS1/blob/HEAD/gs1/api/app.py), read by a model 2026-12-11 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[gutsy](https://github.com/kouhxp/gutsy)** — Local decision model gutsy-0.8b (a Qwen3.5-0.8B fine-tune, GGUF on llama.cpp) that answers yes/no, choice and score with calibrated probabilities on an ordinary CPU, behind /v1/systemone and the /api/alpha/decisions and /v1/decisions paths. The author reports a validation calibration error of 0.022. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · kouhxp · `Py` · cited file [`gutsy-inference/gutsy_inference/server.py`](https://github.com/kouhxp/gutsy/blob/HEAD/gutsy-inference/gutsy_inference/server.py), read by a model 2026-10-30 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[hunch](https://github.com/carldaws/hunch)** — Probabilistic control flow for Ruby and Rails - powered by TypeSafe's Jev <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · carldaws · `Rb` · call site [`lib/hunch/backends/system_one.rb`](https://github.com/carldaws/hunch/blob/HEAD/lib/hunch/backends/system_one.rb), read by a model 2026-11-05</sub>

- **[is-jeven](https://github.com/wobsoriano/is-jeven)** — Is it even? Ask Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · wobsoriano · `JS` · call site [`index.js`](https://github.com/wobsoriano/is-jeven/blob/HEAD/index.js), read 2026-09-24</sub>

- **[Jebadiah](https://github.com/getainode/jebadiah)** — Open decision models trained with AINode's trainer on public data that answer typed questions with calibrated probabilities from single label-token logits, served behind Jev's /v1/systemone wire shape and AINode's /v1/decide; the repository holds the trainer, evaluators and every run's results. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · getainode · `Py` · cited file [`server/src/jebadiah_server/app.py`](https://github.com/getainode/jebadiah/blob/HEAD/server/src/jebadiah_server/app.py), read by a model 2026-11-07 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[jeq](https://github.com/cristianoliveira/jeq)** — What happens when jev meets jq? Intelligence you can pipe for quick experimentation and scripts <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · cristianoliveira · `Go` · call site [`internal/infra/typesafeapi/client.go`](https://github.com/cristianoliveira/jeq/blob/HEAD/internal/infra/typesafeapi/client.go), read 2026-09-24</sub>

- **[Jev](https://github.com/mayank953/Jev)** — Six live, side-by-side demos of Jev deciding while an LLM writes the words and code owns the control flow; the LLM side switches between Claude and Kimi models.
  <sub>`Project` · ★10+ · mayank953 · `JS` · call site [`src/jev.ts`](https://github.com/mayank953/Jev/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[jev](https://github.com/okooo5km/jev)** — Typed decisions from the shell: an unofficial stdlib-Python CLI and Agent Skill for TypeSafe's Jev model, via the TypeSafe API (default) or OpenRouter. Yes/no, choice and ordinal scores with calibrated probabilities, semantic grep and batch mode. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · okooo5km · `Py` · call site [`jev/scripts/jev`](https://github.com/okooo5km/jev/blob/HEAD/jev/scripts/jev), read 2026-09-24</sub>

- **[jev (Elixir/OTP)](https://github.com/dannote/jev)** — Jev as an OTP process: reply from a GenServer and pattern match on the answer.
  <sub>`SDK` · ★10+ · dannote · `Ex` · call site [`lib/jev/http.ex`](https://github.com/dannote/jev/blob/HEAD/lib/jev/http.ex), read 2026-09-22</sub>

- **[Jev Cookbook](https://github.com/Jev-Engineering/cookbook)** — Curriculum of Jupyter notebook recipes for typed decisions with Jev on text and images, from a first Choice question through Noul, Score and Box, across 15 categories and five levels. Recipes run offline on synthetic fixtures or recorded responses; live calls are opt-in. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · Jev-Engineering · `Py` · `choice` · `noul` · `score` · call site [`src/jev_cookbook/live.py`](https://github.com/Jev-Engineering/cookbook/blob/HEAD/src/jev_cookbook/live.py), read by a model 2026-11-01</sub>

- **[Jev Crash Course](https://github.com/aianytime/jev-crash-course)** — Eleven small runnable web demos teaching Jev, each with a whiteboard and a YouTube lesson: the three question types, where Jev fits, text analysis, Jev against an LLM and an agent, Jev in SQL, contract review, browser tests, prompt injection, a game and Jev against Laya. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · aianytime · `Py` · `noul` · `choice` · `score` · call site [`04-jev-vs-llm-vs-agents/app.py`](https://github.com/aianytime/jev-crash-course/blob/HEAD/04-jev-vs-llm-vs-agents/app.py), read by a model 2026-11-02 · ⚠ `3rd-party key`</sub>

- **[Jev Mode](https://github.com/tiffygk/jev-mode)** — Plugin marketplace of Claude Code and Codex skills for building with Jev: Jevaluate has an LLM rate how well a project uses Jev, Jev Sources points an agent at TypeSafe's docs, a five-level study course, and the retired Jev Lens, whose check asks Jev nouls and choices about a finished state. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · tiffygk · `Py` · `noul` · `choice` · call site [`archive/jev-lens/scripts/jev_check.py`](https://github.com/tiffygk/jev-mode/blob/HEAD/archive/jev-lens/scripts/jev_check.py), read by a model 2026-11-03</sub>

- **[Jev TypeScript demo (gopinav)](https://github.com/gopinav/jev-demo)** — Numbered TypeScript scenarios on Jev practice: shaping the state (objects over strings, facts not math), writing questions (Noul or Choice, when to Score, narrow questions, one call, picking a value) and using answers (Jev or code decides, trust, risk thresholds, combining answers). <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · gopinav · `TS` · `noul` · `choice` · `score` · call site [`3-answers/01-jev-or-code/001-route-tickets.ts`](https://github.com/gopinav/jev-demo/blob/HEAD/3-answers/01-jev-or-code/001-route-tickets.ts), read by a model 2026-11-01 · ⚠ `no licence`</sub>

- **[jev-android](https://github.com/dougsong/jev-android)** — A Kotlin Android SDK for UI automation powered by TypeSafe Jev, with an accessibility runtime and sample app. <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · dougsong · `Kt` · call site [`sdk/src/main/kotlin/io/github/jevandroid/JevProvider.kt`](https://github.com/dougsong/jev-android/blob/HEAD/sdk/src/main/kotlin/io/github/jevandroid/JevProvider.kt), read 2026-09-22</sub>

- **[jev-anything](https://github.com/grandamenium/jev-anything)** — Agent skill for Codex and Claude Code that makes the coding agent design one bounded Jev decision (classifier, router, scorer or guardrail) before writing code: contract, criteria, fallback and an evaluation plan, then a Python or TypeScript client and a blind-label tuning loop. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · grandamenium · `Py` · `noul` · `choice` · `score` · call site [`scaffolding/jev_client.py`](https://github.com/grandamenium/jev-anything/blob/HEAD/scaffolding/jev_client.py), read by a model 2026-10-31 · ⚠ `one commit`</sub>

- **[jev-cli](https://github.com/tumf/jev-cli)** — Small dependency-free CLI for TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · tumf · `Py` · call site [`src/jev_cli/__init__.py`](https://github.com/tumf/jev-cli/blob/HEAD/src/jev_cli/__init__.py), read 2026-09-22</sub>

- **[jev-cli](https://github.com/shaharia-lab/jev-cli)** — Command-line tool for TypeSafe AI's Jev model. Ask yes/no, multiple-choice and rubric questions about any text and get calibrated probabilities back. Answers become exit codes for shells and CI, JSON for scripts, and MCP tools for AI agents. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · shaharia-lab · `Rs` · call site [`crates/jev-cli/src/cli.rs`](https://github.com/shaharia-lab/jev-cli/blob/HEAD/crates/jev-cli/src/cli.rs), read 2026-09-24</sub>

- **[jev-cookbook](https://github.com/paramjeetn/jev-cookbook)** — The complete cookbook for Jev by TypeSafe AI — 120+ use cases, 10 runnable examples, 4 composition patterns, and first-principles theory for the world's first System One AI model. <sub>(upstream description)</sub>
  <sub>`Tutorial` · ★10+ · paramjeetn · `Py` · call site [`examples/01-customer-support-triage/triage.py`](https://github.com/paramjeetn/jev-cookbook/blob/HEAD/examples/01-customer-support-triage/triage.py), read 2026-09-24</sub>

- **[jev-explained](https://github.com/davila7/jev-explained)** — Jev Explained <sub>(upstream description)</sub>
  <sub>`Tutorial` · ★10+ · davila7 · `TS` · call site [`src/lib/providers.ts`](https://github.com/davila7/jev-explained/blob/HEAD/src/lib/providers.ts), read 2026-09-24</sub>

- **[jev-leftpad](https://github.com/f/jev-leftpad)** — Left-pad strings with TypeSafe AI's Jev. For reasons. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · f · `JS` · call site [`src/index.js`](https://github.com/f/jev-leftpad/blob/HEAD/src/index.js), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-paint](https://github.com/achimala/jev-paint)** — Use Jev to make art! <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · achimala · `JS` · call site [`web/jev.mjs`](https://github.com/achimala/jev-paint/blob/HEAD/web/jev.mjs), read 2026-09-22</sub>

- **[jev-php](https://github.com/f-lombardo/jev-php)** — Small unofficial PHP library, extracted from LLPhant, that sends a state and typed noul, choice and score questions to Jev's POST /v1/systemone and returns value objects with each answer and its token usage. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · f-lombardo · `PHP` · `noul` · `choice` · `score` · call site [`src/Classification/JevClassifier.php`](https://github.com/f-lombardo/jev-php/blob/HEAD/src/Classification/JevClassifier.php), read by a model 2026-11-08</sub>

- **[jev-playground](https://github.com/mizchi/jev-playground)** — A playground for calling Jev from MoonBit, with a CLI per question type (score, choice, noul) and measured reports on which composition patterns win.
  <sub>`Project` · ★10+ · mizchi · `TS` · call site [`experiments/agent-questions/src/spec.ts`](https://github.com/mizchi/jev-playground/blob/HEAD/experiments/agent-questions/src/spec.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[Jev-Quantum](https://github.com/karminski/Jev-Quantum)** — A Jev-protocol random baseline: it speaks noul, choice and score but reads no prompt, answering from a fast pseudo-random generator — a mock, and a lower bound for routing evaluations.
  <sub>`Jev-like alternative` · ★10+ · karminski · `Rs` · cited file [`crates/jev-quantum-bench/src/config.rs`](https://github.com/karminski/Jev-Quantum/blob/HEAD/crates/jev-quantum-bench/src/config.rs), read 2026-09-24 · ⚠ `not Jev itself` `one commit`</sub>

- **[jev-recipes](https://github.com/agencyenterprise/jev-recipes)** — 80+ composable TypeScript recipes powered by Jev for AI agents, retrieval, answer verification, and conversation workflows.
  <sub>`Project` · ★10+ · agencyenterprise · `TS` · call site [`examples/checkers/ai.mjs`](https://github.com/agencyenterprise/jev-recipes/blob/HEAD/examples/checkers/ai.mjs), read 2026-09-24</sub>

- **[jev-register-tool](https://github.com/2951461586/Jev-Register-Tool)** — TypeSafe（Jev / System One）申请 → 确认邮件 → 获批 → 注册 → 建 API Key 全链路工具，纯 HTTP 无浏览器 <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · 2951461586 · `Py` · call site [`src/typesafe.py`](https://github.com/2951461586/Jev-Register-Tool/blob/HEAD/src/typesafe.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-spring-boot-starter](https://github.com/danvega/jev-spring-boot-starter)** — A simple Spring Boot 4 starter for TypeSafe Jev using Spring MVC and RestClient <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · danvega · `Java` · call site [`src/main/java/dev/danvega/jev/autoconfigure/JevProperties.java`](https://github.com/danvega/jev-spring-boot-starter/blob/HEAD/src/main/java/dev/danvega/jev/autoconfigure/JevProperties.java), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[jev-studio](https://github.com/utk2103/jev-studio)** — if you're experimenting with jev it will be easier from here <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · utk2103 · `Py` · call site [`jev_studio/cli/provider.py`](https://github.com/utk2103/jev-studio/blob/HEAD/jev_studio/cli/provider.py), read 2026-09-22</sub>

- **[jev-to-answer](https://github.com/csskrtao/jev-to-answer)** — A Book of Answers toy: ask a question and Jev picks the answer.
  <sub>`Project` · ★10+ · csskrtao · `JS` · call site [`src/jev.js`](https://github.com/csskrtao/jev-to-answer/blob/HEAD/src/jev.js), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-tree](https://github.com/Chuf-H/jev-tree)** — Jev-native probability tree and graph runtime for verifiable multi-step decision making. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · chuf-h · `Py` · call site [`src/jevtree/providers.py`](https://github.com/Chuf-H/jev-tree/blob/HEAD/src/jevtree/providers.py), read 2026-09-24</sub>

- **[jev-vs-ml](https://github.com/QuicqDev/Jev-vs-ML)** — Jev-vs-ML <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · quicqdev · `Py` · call site [`jevbench_v4/providers.py`](https://github.com/QuicqDev/Jev-vs-ML/blob/HEAD/jevbench_v4/providers.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev4k](https://github.com/pambrose/jev4k)** — A Kotlin DSL and client for TypeSafe's Jev model <sub>(earlier upstream description)</sub>
  <sub>`SDK` · ★10+ · pambrose · `Kt` · call site [`src/commonMain/kotlin/com/pambrose/jev4k/JevConfig.kt`](https://github.com/pambrose/jev4k/blob/HEAD/src/commonMain/kotlin/com/pambrose/jev4k/JevConfig.kt), read 2026-09-22</sub>

- **[jev_local](https://github.com/Argos1111/jev_local)** — Replicating Jev with a local LLM <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · argos1111 · `Py` · cited file [`tools/verify_api.py`](https://github.com/Argos1111/jev_local/blob/HEAD/tools/verify_api.py), read 2026-09-24 · ⚠ `not Jev itself` `no licence`</sub>

- **[JevalKit](https://github.com/valen-team/jevalkit)** — Evaluation toolkit for Jev-like decision models: one command runs any of 20 model families, hosted Jev among them, over eight prepared benchmarks (JevBench, Decision Index, JevAlt-Bench and others) as typed choice, noul and score questions, and builds a leaderboard with probability metrics. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · valen-team · `Py` · `choice` · `noul` · `score` · call site [`jevalkit/models/jev.py`](https://github.com/valen-team/jevalkit/blob/HEAD/jevalkit/models/jev.py), read by a model 2026-11-08 · ⚠ `vendor numbers`</sub>

- **[JevAlt](https://github.com/mertkayacs/jevalt)** — Open 4B decision models for English, Turkish and German (Deem-4B, Karar-4B, Wähler-4B) that run on a CPU in about 3 GB of RAM and serve Jev's POST /v1/systemone shape with choice, score and noul questions, plus optional reasoning and abstain fields. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · mertkayacs · `Py` · cited file [`src/jevalt/server.py`](https://github.com/mertkayacs/jevalt/blob/HEAD/src/jevalt/server.py), read by a model 2026-11-10 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[JevBench](https://github.com/JevBench/jevbench)** — Metamorphic coherence benchmark for typed decision models: 50 laws of probability and choice (a question and its negation sum to one, removing an option keeps the others' proportions) frozen into 12,000 tests over noul, choice and score, run on 21 open models through POST /v1/systemone. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · JevBench · `Py` · cited file [`src/jevbench/backends.py`](https://github.com/JevBench/jevbench/blob/HEAD/src/jevbench/backends.py), read by a model 2026-12-03 · ⚠ `not Jev itself`</sub>

- **[jevcore](https://github.com/PerryLink/jevcore)** — Jev for DeepSeek Harness, other MCP hosts and plain Node: a core library of noul, choice and score calls, and a DSH plugin and MCP server exposing the same three Jev tools with two opt-in gates. Nothing is sent until a live provider is set up, and the startup log says what will be sent where. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · perrylink · `TS` · call site [`packages/cli/src/runtime.ts`](https://github.com/PerryLink/jevcore/blob/HEAD/packages/cli/src/runtime.ts), read 2026-09-24</sub>

- **[JevEmbed](https://github.com/HITsz-TMG/JevEmbed)** — Toolkit that turns embedding models into choice, score and noul answerers: data synthesis, fine-tuning, a /v1/systemone server, a benchmark module and a playground. Released fine-tuned Qwen3-Embedding and KaLM checkpoints and a 1.67M-question dataset on Hugging Face. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · hitsz-tmg · `Py` · cited file [`src/jevembed/server.py`](https://github.com/HITsz-TMG/JevEmbed/blob/HEAD/src/jevembed/server.py), read by a model 2026-10-24 · ⚠ `not Jev itself`</sub>

- **[jeview](https://github.com/andududu/jeview)** — An unofficial local visualizer for Jev (TypeSafe): a live view of every call your code makes. Not affiliated with TypeSafe AI. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · andududu · `JS` · call site [`jeview.ts`](https://github.com/andududu/jeview/blob/HEAD/jeview.ts), read 2026-09-22</sub>

- **[jevify](https://github.com/altryne/jevify)** — An agent skill to discover TypeSafe Jev opportunities, design typed questions, and learn from recent community experiments. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · altryne · `Py` · call site [`scripts/jev_client.py`](https://github.com/altryne/jevify/blob/HEAD/scripts/jev_client.py), read 2026-09-22</sub>

- **[jevify](https://github.com/fidecastro/jevify)** — Supersimple way to serve LLMs as a Jev-like endpoint <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · fidecastro · `Py` · cited file [`jevify/api/app.py`](https://github.com/fidecastro/jevify/blob/HEAD/jevify/api/app.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[jevmlx](https://github.com/bnsd55/jevmlx)** — Local typed-decision engine for Apple Silicon: it scores every allowed option of every field from the logits of one MLX forward pass on an open model (Qwen2.5-7B by default), and its server also answers Jev's POST /v1/systemone request, with a TypeScript client. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · bnsd55 · `Py` · cited file [`jevmlx/serve.py`](https://github.com/bnsd55/jevmlx/blob/HEAD/jevmlx/serve.py), read by a model 2026-12-04 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[jevper](https://github.com/zhulinchng/jevper)** — Jev-shaped (TypeSafe System One) classification wrapper over OpenAI-like clients: probabilities and confidence instead of prose
  <sub>`Jev-like alternative` · ★10+ · zhulinchng · `Py` · cited file [`src/jevper/types.py`](https://github.com/zhulinchng/jevper/blob/HEAD/src/jevper/types.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[jevthoven](https://github.com/cocktailpeanut/jevthoven)** — AI Music (MIDI) generator powered by Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · cocktailpeanut · `TS` · call site [`app/scripts/live-smoke.mjs`](https://github.com/cocktailpeanut/jevthoven/blob/HEAD/app/scripts/live-smoke.mjs), read 2026-09-22</sub>

- **[jevvy](https://github.com/PanAchy/jevvy)** — Jev-powered plugins for coding agents <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · panachy · `TS` · call site [`packages/core/src/typesafe.ts`](https://github.com/PanAchy/jevvy/blob/HEAD/packages/core/src/typesafe.ts), read 2026-09-22</sub>

- **[Jeyzma](https://github.com/hybridgroup/jeyzma)** — Runs open System One decision models entirely in the browser: Go compiled with TinyGo to WebAssembly runs llama.cpp through yzma's exp/decide package on WebGPU or the CPU, answers noul, choice and score questions with probabilities, and accepts TypeSafe /v1/systemone requests. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · hybridgroup · `Go` · cited file [`main.go`](https://github.com/hybridgroup/jeyzma/blob/HEAD/main.go), read by a model 2026-11-06 · ⚠ `not Jev itself`</sub>

- **[jpp](https://github.com/Towow-ai/jpp)** — J++: an experimental language with standalone source and a Rust runtime. Compose questions and methods. 独立源码，组合问题与方法。 <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · towow-ai · `Rs` · call site [`src/foundation/clients/eye_client.py`](https://github.com/Towow-ai/jpp/blob/HEAD/src/foundation/clients/eye_client.py), read 2026-09-24</sub>

- **[judgy](https://github.com/feuersteiner/judgy)** — Zero-dependency TypeScript utilities for decision models, like Lodash where the callback is a sentence: filter, some, every, find, rank, tag and match a list by asking Jev about each item, with text, image, video or PDF context. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · feuersteiner · `TS` · call site [`src/providers/systemone/index.ts`](https://github.com/feuersteiner/judgy/blob/HEAD/src/providers/systemone/index.ts), read by a model 2026-12-18</sub>

- **[kojev](https://github.com/ItisNoMatter/kojev)** — Kotlin Multiplatform client for Jev that returns your own enum/sealed types instead of string keys. <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · itisnomatter · `Kt` · call site [`src/commonTest/kotlin/io/github/itisnomatter/kojev/JevClientTest.kt`](https://github.com/ItisNoMatter/kojev/blob/HEAD/src/commonTest/kotlin/io/github/itisnomatter/kojev/JevClientTest.kt), read 2026-09-22</sub>

- **[Laya on Bun](https://github.com/ali-master/usejev)** — Runs Laya, an open decision model, locally with Bun and native ONNX inference behind TypeSafe's /v1/systemone API, so the official @typesafe-ai/sdk works with a changed base URL. Includes an English and Persian playground with 16 demos; Python is used once to export the model. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · ali-master · `TS` · cited file [`apps/server/src/app.ts`](https://github.com/ali-master/usejev/blob/HEAD/apps/server/src/app.ts), read by a model 2026-11-03 · ⚠ `not Jev itself` `no licence`</sub>

- **[laya-jev-lab](https://github.com/yibie/laya-jev-lab)** — Independent measurements of typed-decision models: Jev (TypeSafe API) vs Laya (open weights), and a local-first cascade that matches Jev's accuracy at 1.8x the speed <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · yibie · `Py` · call site [`cascade/run2-jev.mjs`](https://github.com/yibie/laya-jev-lab/blob/HEAD/cascade/run2-jev.mjs), read 2026-09-22 · ⚠ `one commit`</sub>

- **[laya-vs-jev-arena](https://github.com/PromptEngineer48/laya-vs-jev-arena)** — Laya (open source, local) vs TypeSafe Jev (API): two AI models race in Snake and fight in a Mortal-Kombat-style arena. Every move is a real model decision. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · promptengineer48 · `JS` · call site [`server.py`](https://github.com/PromptEngineer48/laya-vs-jev-arena/blob/HEAD/server.py), read 2026-09-22</sub>

- **[learn-jev-end-to-end](https://github.com/harshithsunku/learn-jev-end-to-end)** — Learn Jev end to end: a free hands-on course. Build 13 AI agent use cases with a fast brain (Jev) and a slow brain (LLM). One OpenRouter key. <sub>(upstream description)</sub>
  <sub>`Tutorial` · ★10+ · harshithsunku · `Py` · call site [`app.py`](https://github.com/harshithsunku/learn-jev-end-to-end/blob/HEAD/app.py), read 2026-09-24</sub>

- **[legalforecastbench](https://github.com/johnhughes3/LegalForecastBench)** — LegalForecast-MTD benchmark alpha and official evaluation workflows <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · johnhughes3 · `Py` · call site [`legalforecast/jev/execution.py`](https://github.com/johnhughes3/LegalForecastBench/blob/HEAD/legalforecast/jev/execution.py), read 2026-09-22</sub>

- **[lev](https://github.com/Abhinavexists/lev)** — Interfaze's open System One model (Qwen3.5-4B, LoRA) and its levbench harness: one forward pass answers yes/no, choice and score from logits, served behind /v1/systemone for TypeSafe clients. The authors report 74.3% macro accuracy on 13 S1Bench subsets, against 76.1% for Jev in the same harness. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · Abhinavexists · `Py` · cited file [`packages/lev/src/lev/server.py`](https://github.com/Abhinavexists/lev/blob/HEAD/packages/lev/src/lev/server.py), read by a model 2026-10-30 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[lev](https://github.com/franckverrot/lev)** — A clone of kev, Jared Palmer's open Jev-style decision model, with the Qwen backbone swapped for LiquidAI's LFM2.5-350M and its own 350M weights: its server answers Jev's POST /v1/systemone with noul, choice and score from one forward pass, and an x-ray page traces a request. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · franckverrot · `Py` · cited file [`lev/serve.py`](https://github.com/franckverrot/lev/blob/HEAD/lev/serve.py), read by a model 2026-12-03 · ⚠ `not Jev itself` `one commit` `vendor numbers`</sub>

- **[Lev (OpenLAIR)](https://github.com/OpenLAIR/lev)** — Recurrent language models adapted into typed decision models: a pointer head gives a probability for each option after every recurrent step, so one checkpoint answers at several depths, and a server takes TypeSafe's /v1/systemone request shape. Code, three checkpoints and datasets are public. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · OpenLAIR · `Py` · cited file [`kev/api.py`](https://github.com/OpenLAIR/lev/blob/HEAD/kev/api.py), read by a model 2026-11-27 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[litjev](https://github.com/zhengxuyu/litjev)** — Turn any off-the-shelf LLM into a Jev -like decision layer <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · zhengxuyu · `Py` · cited file [`src/litjev/api.py`](https://github.com/zhengxuyu/litjev/blob/HEAD/src/litjev/api.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[llm-typesafe](https://github.com/simonw/llm-typesafe)** — LLM plugin for accessing Jev and other TypeSafe AI models <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · simonw · `Py` · call site [`llm_typesafe.py`](https://github.com/simonw/llm-typesafe/blob/HEAD/llm_typesafe.py), read 2026-09-24</sub>

- **[loki](https://github.com/wundercorp/loki)** — The agent that evolves with you 𖤍 <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · wundercorp · `Py` · call site [`agent/typesafe_client.py`](https://github.com/wundercorp/loki/blob/HEAD/agent/typesafe_client.py), read 2026-09-22</sub>

- **[Mica](https://github.com/akivet/mica)** — HTTP server for Mica v0.5 4B, an open decision model that answers noul, choice and score with a probability per answer behind /v1/systemone, on INT8 CUDA or llama.cpp GGUF, with an abstain threshold for unsure cases. The author reports 97.3% of answers unchanged when options are shuffled. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · akivet · `Py` · cited file [`mica/server.py`](https://github.com/akivet/mica/blob/HEAD/mica/server.py), read by a model 2026-10-30 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[MicroLLM](https://github.com/jmrenouard/MicroLLM)** — Tiny CPU decision engine (pip micro-jev) that answers yes/no, choice, rating, multi-tag and tool-safety checks in under a millisecond with a calibrated probability, and serves Jev's POST /v1/systemone request; it escalates uncertain cases to an LLM. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · jmrenouard · `Py` · cited file [`src/microllm/server.py`](https://github.com/jmrenouard/MicroLLM/blob/HEAD/src/microllm/server.py), read by a model 2026-12-05 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[midscene-jev-runner](https://github.com/KiritoKing/midscene-jev-runner)** — Community-maintained JEV runner integration for Midscene Test <sub>(upstream description)</sub>
  <sub>`Integration` · ★10+ · kiritoking · `TS` · call site [`src/constants.ts`](https://github.com/KiritoKing/midscene-jev-runner/blob/HEAD/src/constants.ts), read 2026-09-22</sub>

- **[notjev](https://github.com/9pings/notjev)** — Super fast Jev like server, model agnostic, working with any OpenAI compatible endpoint <sub>(earlier upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · 9pings · `JS` · cited file [`bin/notjev.js`](https://github.com/9pings/notjev/blob/HEAD/bin/notjev.js), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[NotJev : Kev](https://github.com/arjun988/Kev)** — Self-hosted System One decision engine in TypeScript that serves POST /v1/systemone with choice, score and noul over a model you bring (Ollama, vLLM or any OpenAI-compatible server) or a built-in mock, with an SDK, a CLI, an MCP server and a playground. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · arjun988 · `TS` · cited file [`benchmarks/suites/openjev-heldout/run.ts`](https://github.com/arjun988/Kev/blob/HEAD/benchmarks/suites/openjev-heldout/run.ts), read by a model 2026-11-01 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Nouli](https://github.com/nouli-ai/nouli)** — Terminal app, CLI and Rust library for decision networks: small decisions chained into bigger ones, each step a noul, choice or score question to a decision model, every step traced. Its setup connects TypeSafe's jev-latest, Jev through OpenRouter, Cloudflare's Clef, Ollama or llama.cpp. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · nouli-ai · `Rs` · `choice` · `noul` · `score` · call site [`nouli-cli/src/connect/recipes.rs`](https://github.com/nouli-ai/nouli/blob/HEAD/nouli-cli/src/connect/recipes.rs), read by a model 2026-11-12</sub>

- **[Ollajev](https://github.com/nvkudva/ollajev)** — Ollama-style runner for open decision models from Hugging Face (Vega by default, also Clef and others) behind POST /v1/systemone, so typesafe-sdk works by changing the base URL: pull, list, run, serve, a terminal model manager and a browser playground, with image, audio and video input. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · nvkudva · `Py` · cited file [`src/ollajev/_vendor/kev/api.py`](https://github.com/nvkudva/ollajev/blob/HEAD/src/ollajev/_vendor/kev/api.py), read by a model 2026-11-02 · ⚠ `not Jev itself`</sub>

- **[open-spark-jev](https://github.com/abhishek085/open-spark-jev)** — Open-source, local decision models inspired by TypeSafe’s Jev and System One - built on Qwen3 for NVIDIA DGX Spark. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · abhishek085 · `Py` · call site [`open_spark_jev/eval/speed_vs_generation.py`](https://github.com/abhishek085/open-spark-jev/blob/HEAD/open_spark_jev/eval/speed_vs_generation.py), read 2026-09-22</sub>

- **[OpenDecider](https://github.com/manjunathshiva/opendecider)** — Open System 1 decision models (nano to large, distilled onto Qwen3) answering choice, score and noul with calibrated probabilities, served behind a drop-in /v1/systemone so Jev clients and TypeSafe's SDK work by changing the base URL. The author reports 0.735 for small against 0.730 for Jev 1.13. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · manjunathshiva · `Py` · cited file [`opendecider/serve.py`](https://github.com/manjunathshiva/opendecider/blob/HEAD/opendecider/serve.py), read by a model 2026-10-31 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[OpenJev](https://github.com/GPT-AGI/OpenJev)** — Jev-compatible System 开源Jev
  <sub>`Jev-like alternative` · ★10+ · gpt-agi · `Py` · cited file [`src/openjev/core/primitives.py`](https://github.com/GPT-AGI/OpenJev/blob/HEAD/src/openjev/core/primitives.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[OpenJev](https://github.com/zhangcy122/OpenJev)** — OpenJev: Open-source alternative to TypeSafe Jev. Typed probabilistic decision API (Choice, Noul, Score) powered by open LLMs & constrained logprob calibration.
  <sub>`Jev-like alternative` · ★10+ · zhangcy122 · `Py` · cited file [`examples/benchmark_jev_vs_ollama.py`](https://github.com/zhangcy122/OpenJev/blob/HEAD/examples/benchmark_jev_vs_ollama.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[OpenJev (alanhuangyoo)](https://github.com/alanhuangyoo/OpenJev)** — Open decision models (OpenJev-1.7B, 4B, 8B; package wev-ai) behind POST /v1/systemone, distilled from a browser agent's typed requests on live sites. Besides choice, yes/no and score, they pick a browser agent's next operation and element. The author reports 39 to 41 of 153 live tasks for the 4B. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · alanhuangyoo · `Py` · cited file [`wev/serve.py`](https://github.com/alanhuangyoo/OpenJev/blob/HEAD/wev/serve.py), read by a model 2026-10-28 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[OpenJev-4B](https://github.com/ejhshen/OpenJev)** — Open 4B decision model built on Qwen3.5-4B's text backbone: given a state, a question and request-defined options, it predicts a probability per option with an order-independent head, post-trained by SFT and REINFORCE, and its runtime serves TypeSafe's /v1/systemone shape for choice, noul and score. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · ejhshen · `Py` · cited file [`src/openjev/api/typesafe.py`](https://github.com/ejhshen/OpenJev/blob/HEAD/src/openjev/api/typesafe.py), read by a model 2026-11-27 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[OpenJevSwift](https://github.com/algorythm-canada/openjevswift)** — Native Swift port of the OpenJev decision server: one openjev binary serves DiffusionGemma 26B-A4B or JevK5 on MLX, or Verdict or Laya on Core ML, behind OpenJev's /v1/systemone API on a Mac, and the same libraries answer noul, choice and score questions inside an iPhone or Mac app. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · algorythm-canada · `Swift` · cited file [`Sources/OpenJevCore/Engine/SystemOneService.swift`](https://github.com/algorythm-canada/openjevswift/blob/HEAD/Sources/OpenJevCore/Engine/SystemOneService.swift), read by a model 2026-11-04 · ⚠ `not Jev itself`</sub>

- **[OpenSourceJev](https://github.com/sabeel111/OpenSourceJev)** — Turning an LLM model into a Jev like System. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · sabeel111 · `Py` · cited file [`app/main.py`](https://github.com/sabeel111/OpenSourceJev/blob/HEAD/app/main.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[openthai-systemone](https://github.com/iapp-technology/openthai-systemone)** — OpenThai-SystemOne: open Thai + English System One decision model (0.8B, 256-way slot head, Apache-2.0) <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · iapp-technology · `Py` · call site [`openthai_systemone/server.py`](https://github.com/iapp-technology/openthai-systemone/blob/HEAD/openthai_systemone/server.py), read 2026-09-22</sub>

- **[openvons (open-Jev)](https://github.com/genai-craft/openvons)** — Decision layer that makes language, vision and speech models answer finite options with calibrated probabilities, always with a none-of-the-above option: its language server puts a trained head on a frozen LLM and also answers Jev's POST /v1/systemone request with noul, choice and score questions. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · genai-craft · `Py` · cited file [`openvons/lm/api/server.py`](https://github.com/genai-craft/openvons/blob/HEAD/openvons/lm/api/server.py), read by a model 2026-12-05 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[pijev](https://github.com/TypeLLM/pijev)** — Averages Jev's answers over option orderings — all permutations in one request — with Brier score and log loss guaranteed no worse than the average across the orderings included. A one-line import change.
  <sub>`SDK` · ★10+ · typellm · `Py` · call site [`pijev/__init__.py`](https://github.com/TypeLLM/pijev/blob/HEAD/pijev/__init__.py), read 2026-09-24</sub>

- **[PlayJev](https://github.com/OmniJev/PlayJev)** — Qwen3.5-0.8B fine-tuned to play ten browser games from raw pixels: its server takes Jev's POST /v1/systemone request with game frames in the state and one choice question over the moves, and answers in one forward pass, about 43 ms on an H200. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · OmniJev · `Py` · cited file [`playjev/serve.py`](https://github.com/OmniJev/PlayJev/blob/HEAD/playjev/serve.py), read by a model 2026-12-04 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[ProbabilityBench](https://github.com/ishida-lab/probabilitybench)** — Benchmark of reported probabilities against exact ground truth: simulated text worlds (peer review, covert transfer, credit risk) whose positive-outcome probability is known. Its example asks Jev 1.13 and other decision models a noul over OpenRouter and scores KL divergence against cost. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · ishida-lab · `Py` · `noul` · call site [`examples/decision_models.py`](https://github.com/ishida-lab/probabilitybench/blob/HEAD/examples/decision_models.py), read by a model 2026-11-04 · ⚠ `one commit`</sub>

- **[refgarden](https://github.com/AlbionaHoti/refgarden)** — A spatial reference explorer for creators. Local Jev query choices, metadata highlights and source-linked collections. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · albionahoti · `TS` · cited file [`src/jev-connection.ts`](https://github.com/AlbionaHoti/refgarden/blob/HEAD/src/jev-connection.ts), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[ruby_decision_model](https://github.com/obie/ruby_decision_model)** — Ruby client for decision models such as Typesafe Jev <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · obie · `Rb` · call site [`lib/ruby_decision_model/providers/typesafe.rb`](https://github.com/obie/ruby_decision_model/blob/HEAD/lib/ruby_decision_model/providers/typesafe.rb), read 2026-09-22</sub>

- **[ruby_llm-typesafe](https://github.com/kieranklaassen/ruby_llm-typesafe)** — A structured-output provider for a Ruby LLM library.
  <sub>`Integration` · ★10+ · kieranklaassen · `Rb` · call site [`lib/ruby_llm/providers/typesafe.rb`](https://github.com/kieranklaassen/ruby_llm-typesafe/blob/HEAD/lib/ruby_llm/providers/typesafe.rb), read 2026-09-22</sub>

- **[ruling](https://github.com/bradAGI/ruling)** — Typed, calibrated decisions from a local model. No text generated. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · bradagi · `Py` · cited file [`ruling/against.py`](https://github.com/bradAGI/ruling/blob/HEAD/ruling/against.py), read 2026-09-24 · ⚠ `not Jev itself` `unverified claims`</sub>

- **[S1MB (System One Mosaic Benchmark)](https://github.com/hotchpotch/S1MB)** — Benchmark that puts System One decision models, Jev among them, through the same 100+ English, Japanese and vision tasks as choice, noul and score questions, with a public leaderboard. Its TypeSafe adapter sends each case to Jev's /v1/systemone; other adapters cover open and hosted rivals. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · hotchpotch · `Py` · `choice` · `noul` · `score` · call site [`evaluator/src/s1mb/adapters/typesafe.py`](https://github.com/hotchpotch/S1MB/blob/HEAD/evaluator/src/s1mb/adapters/typesafe.py), read by a model 2026-11-13</sub>

- **[scala-jev-sdk](https://github.com/ticofab/scala-jev-sdk)** — Scala 3 client for Jev with no effect system of its own: it sends noul, choice, score and box questions about a state to TypeSafe's System One API through any sttp backend (Future, blocking, cats-effect, ZIO, Monix or Pekko), with typed answers and retries. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · ticofab · `Scala` · `noul` · `choice` · `score` · call site [`core/src/main/scala/io/github/ticofab/jev/JevClient.scala`](https://github.com/ticofab/scala-jev-sdk/blob/HEAD/core/src/main/scala/io/github/ticofab/jev/JevClient.scala), read by a model 2026-12-05</sub>

- **[SelfJev](https://github.com/jwuthri-cloud/selfjev)** — Self-hosted decision server: its own 4B vision model (selfjev-4b-vision) runs on your GPU behind Jev's request and answer shape at /v1/systemone, /api/alpha/decisions and /v1/decisions, so Jev clients keep their model name. It adds a multi type for select-all questions and a Python SDK. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · jwuthri-cloud · `Py` · cited file [`src/selfjev/server/app.py`](https://github.com/jwuthri-cloud/selfjev/blob/HEAD/src/selfjev/server/app.py), read by a model 2026-11-06 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[snap](https://github.com/emnlmn/snap)** — Typed decisions from unstructured state: one forward pass, zero generated text. Local, deterministic, Jev-compatible. Not affiliated with typesafe.ai. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · emnlmn · `Rs` · cited file [`src/api.rs`](https://github.com/emnlmn/snap/blob/HEAD/src/api.rs), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[snapjudge](https://github.com/Micha0827/snapjudge)** — Typed decisions (choice / score / yes-no) from local Qwen models on Apple Silicon. Probabilities come straight from the logits, no text generation. TypeSafe-compatible HTTP API, runs on MLX. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · micha0827 · `Py` · cited file [`eval/extern/typesafe_public.py`](https://github.com/Micha0827/snapjudge/blob/HEAD/eval/extern/typesafe_public.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[sokudan](https://github.com/hiroki-abe-58/sokudan)** — Japanese System One decision model on a ModernBERT backbone (314.6M parameters, runs on a CPU) that reads typed answers with probabilities off a decision head, and serves them on a /v1/systemone-compatible endpoint so Jev clients can point at it. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · hiroki-abe-58 · `Py` · cited file [`sokudan/serve/app.py`](https://github.com/hiroki-abe-58/sokudan/blob/HEAD/sokudan/serve/app.py), read by a model 2026-12-11 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[solar-mini4-jev](https://github.com/hunkim/solar-mini4-jev)** — A drop-in wrapper that exposes Upstage's Solar models through the Jev System One API shape — noul, choice and score with the same schema — with a hosted bring-your-own-key endpoint.
  <sub>`Jev-like alternative` · ★10+ · hunkim · `Py` · cited file [`jev_ref.py`](https://github.com/hunkim/solar-mini4-jev/blob/HEAD/jev_ref.py), read 2026-09-24 · ⚠ `not Jev itself` `no licence`</sub>

- **[soupbase](https://github.com/spoonnotfound/soupbase)** — Jev x 海龟汤 <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · spoonnotfound · `TS` · call site [`src/server/providers.ts`](https://github.com/spoonnotfound/soupbase/blob/HEAD/src/server/providers.ts), read 2026-09-24</sub>

- **[SparkScore](https://github.com/Enntity/sparkscore)** — Packaging that serves the open d3-ultra decision model, quantized to NVFP4, on one NVIDIA DGX Spark with the Atlas engine, behind an API in the shape of Jev's that accepts the model name jev-latest; demos route support tickets and read photos through /v1/systemone. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · Enntity · `JS` · cited file [`demo/app.js`](https://github.com/Enntity/sparkscore/blob/HEAD/demo/app.js), read by a model 2026-11-27 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[stefafafan/jev](https://github.com/stefafafan/jev)** — Unofficial Unix command-line client for Jev, written in Go: pipe state on stdin, ask one noul, choice or score question per call and get the full answer as JSON, leaving thresholds to downstream tools such as jq. Works through TypeSafe, Cloudflare Workers AI or Vercel AI Gateway. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · stefafafan · `Go` · `noul` · `choice` · `score` · call site [`internal/provider/typesafe.go`](https://github.com/stefafafan/jev/blob/HEAD/internal/provider/typesafe.go), read by a model 2026-11-03</sub>

- **[Super Decider](https://github.com/Singularity-Compute/super-decider)** — Open-weights diffusion decision model with a Jev-compatible API: a server in front of vLLM takes Jev's /v1/systemone body (noul, choice, score, plus span questions) and answers with a probability per option, writing a short thought first only when unsure. Self-hosted or on its hosted endpoint. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · Singularity-Compute · `Py` · cited file [`runtime/structured_server.py`](https://github.com/Singularity-Compute/super-decider/blob/HEAD/runtime/structured_server.py), read by a model 2026-11-27 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[swift-jev](https://github.com/d-date/swift-jev)** — A Swift client for TypeSafe AI's Jev — typed judgements, not text <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · d-date · `Swift` · call site [`Sources/Jev/Transport.swift`](https://github.com/d-date/swift-jev/blob/HEAD/Sources/Jev/Transport.swift), read 2026-09-24</sub>

- **[swift-typesafe](https://github.com/ainame/swift-typesafe)** — Unofficial Swift SDK for TypeSafe <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · ainame · `Swift` · call site [`Sources/TypeSafe/TypeSafeClient.swift`](https://github.com/ainame/swift-typesafe/blob/HEAD/Sources/TypeSafe/TypeSafeClient.swift), read 2026-09-22</sub>

- **[SwiftJev](https://github.com/soundblaster/swiftjev)** — Swift package that plugs Jev into SwiftDecision as a DecisionBackend: it sends typed noul, choice and score prompts to TypeSafe's hosted System One API and returns validated probability distributions in option order, leaving the pick to SwiftDecision's own acceptance policy. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · soundblaster · `Swift` · `noul` · `choice` · `score` · call site [`Sources/SwiftJev/JevDecisionBackend.swift`](https://github.com/soundblaster/swiftjev/blob/HEAD/Sources/SwiftJev/JevDecisionBackend.swift), read by a model 2026-11-08</sub>

- **[sys1](https://github.com/alvarobartt/sys1)** — System One compatible API for open decision models, e.g. Laya, written in Rust.
  <sub>`Jev-like alternative` · ★10+ · alvarobartt · `Rs` · cited file [`src/api.rs`](https://github.com/alvarobartt/sys1/blob/HEAD/src/api.rs), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[system-one](https://github.com/iamaamir/system-one)** — Provider-neutral System One runtime for TypeScript and Pi <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · iamaamir · `TS` · call site [`pi-system-one/src/tool.ts`](https://github.com/iamaamir/system-one/blob/HEAD/pi-system-one/src/tool.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[SystemOne Client](https://github.com/schainks/system_one_client)** — Elixir client for System One decision models that returns typed answers with their full probability distributions (top-k over a choice, a threshold on a noul, a level cut on a score), with providers for TypeSafe's Jev, OpenRouter's decisions endpoint and models that are not Jev. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · schainks · `Ex` · `noul` · `choice` · `score` · call site [`lib/system_one_client/provider.ex`](https://github.com/schainks/system_one_client/blob/HEAD/lib/system_one_client/provider.ex), read by a model 2026-11-08</sub>

- **[this-that-model](https://github.com/flock-io/this-that-model)** — 1.9B typed-decision model from FLock.io and the University of Oxford that returns an option index and a probability in one forward pass (31.4 ms); its server also answers Jev's POST /v1/systemone request, and the model is free on the FLock API. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · flock-io · `Py` · cited file [`thisthat/server.py`](https://github.com/flock-io/this-that-model/blob/HEAD/thisthat/server.py), read by a model 2026-12-04 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[tinyjev](https://github.com/ankit-aglawe/tinyjev)** — A tiny jev-like model that answers Choice, Score and Noul questions in one forward pass and returns calibrated probabilities. MLX or PyTorch, fully offline, System One compatible. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · ankit-aglawe · `Py` · cited file [`tinyjev/cli.py`](https://github.com/ankit-aglawe/tinyjev/blob/HEAD/tinyjev/cli.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[train-jev](https://github.com/shibing624/train-jev)** — Trains and serves its own Jev-style decision models: Qwen3.5 and Qwen3.8 with LoRA and a decision head, distilled from Jev 1.13's outputs, behind a /v1/systemone-compatible server that answers noul, choice and score questions, images included. 4B and 27B adapters are on Hugging Face. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · shibing624 · `Py` · cited file [`trainjev/serve.py`](https://github.com/shibing624/train-jev/blob/HEAD/trainjev/serve.py), read by a model 2026-11-03 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[typesafe](https://github.com/krzyzanowskim/TypeSafe)** — TypeSafe SDK in Swift <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · krzyzanowskim · `Swift` · call site [`Sources/TypeSafe/TypeSafeClient.swift`](https://github.com/krzyzanowskim/TypeSafe/blob/HEAD/Sources/TypeSafe/TypeSafeClient.swift), read 2026-09-22</sub>

- **[typesafe-ai](https://github.com/Twister915/typesafe-ai)** — Typed TypeSafe AI clients for Rust, with async and blocking backends and observable retries. <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · twister915 · `Rs` · call site [`examples/tsg/main.rs`](https://github.com/Twister915/typesafe-ai/blob/HEAD/examples/tsg/main.rs), read 2026-09-22</sub>

- **[typesafe-ai-benchmark](https://github.com/iammrduncan/inference-benchmarks)** — A gateway that mimics the structured-output shape, used to benchmark against it.
  <sub>`Benchmark` · ★10+ · iammrduncan · `TS` · call site [`packages/decisions/src/jev.ts`](https://github.com/iammrduncan/inference-benchmarks/blob/HEAD/packages/decisions/src/jev.ts), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[typesafe-playground](https://github.com/TypeSafeAI/typesafe-playground)** — Community TypeSafe AI playground: 110 use cases, games, dilemmas and model challenges, with editable prompts, A/B comparisons and a mobile-friendly UI. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · typesafeai · `TS` · call site [`lib/callJev.ts`](https://github.com/TypeSafeAI/typesafe-playground/blob/HEAD/lib/callJev.ts), read 2026-09-24</sub>

- **[typesafe-sdk-go](https://github.com/atharvamhaske/typesafe-sdk-go)** — unofficial go sdk for typesafe ai. not affiliated with or endorsed by typesafe ai. a side project built to fill the missing go sdk gap, for the community to use. <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · atharvamhaske · `Go` · call site [`typesafe.go`](https://github.com/atharvamhaske/typesafe-sdk-go/blob/HEAD/typesafe.go), read 2026-09-24</sub>

- **[typesafe-sdk-java](https://github.com/Premo-Cloud/typesafe-sdk-java)** — Community Java client for the TypeSafe System One API (unofficial)
  <sub>`SDK` · ★10+ · premo-cloud · `Java` · call site [`typesafe-sdk/src/main/java/io/github/premocloud/typesafe/TypeSafeClient.java`](https://github.com/Premo-Cloud/typesafe-sdk-java/blob/HEAD/typesafe-sdk/src/main/java/io/github/premocloud/typesafe/TypeSafeClient.java), read 2026-09-22</sub>

- **[typesafeai-dotnet-sdk](https://github.com/saibimajdi/typesafeai-dotnet-sdk)** — Community .NET SDK for the TypeSafe AI System One API — typed noul, choice, and score questions with structured, confidence-scored answers. Not affiliated with TypeSafe AI. <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · saibimajdi · `C#` · call site [`examples/TypeSafe.BureauOfBadIdeas/Program.cs`](https://github.com/saibimajdi/typesafeai-dotnet-sdk/blob/HEAD/examples/TypeSafe.BureauOfBadIdeas/Program.cs), read 2026-09-22</sub>

- **[Vev](https://github.com/Xiaooolong/vev)** — Open decision models (vev-4b and vev-9b, fine-tuned from Qwen3.5) served behind POST /v1/systemone that also take images: yes/no, choice and graded questions about text, JSON or screenshots, with a probability for every answer in about 40 ms on your own GPU. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · Xiaooolong · `Py` · cited file [`conformance/conftest.py`](https://github.com/Xiaooolong/vev/blob/HEAD/conformance/conftest.py), read by a model 2026-11-01 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Visual Jev](https://github.com/guanxuyu-sv/Visual-Jev)** — Vision decision model, a LoRA on Qwen3-VL-4B: it takes Jev's request shape (a state and named choice questions) with an image, encodes the image and context once and returns probabilities over each question's choices; its benchmark sends the same questions to TypeSafe's Jev. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · guanxuyu-sv · `Py` · cited file [`code/examples/quickstart.py`](https://github.com/guanxuyu-sv/Visual-Jev/blob/HEAD/code/examples/quickstart.py), read by a model 2026-12-04 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[WaterSheep](https://github.com/SamratDuttaOfficial/WaterSheep)** — Open, Apache-2.0 alternative to Jev: a ModernBERT fine-tune served locally on POST /v1/systemone that answers noul, choice and score questions, plus multi-label ones, with a probability for every option.
  <sub>`Jev-like alternative` · ★10+ · SamratDuttaOfficial · `Py` · cited file [`watersheep/cli.py`](https://github.com/SamratDuttaOfficial/WaterSheep/blob/HEAD/watersheep/cli.py), read 2026-10-03 · ⚠ `not Jev itself` `self-submitted`</sub>

- **[werr](https://github.com/pCwOrM/werr)** — Zero-memory System-1 decision engine & TypeSafe Jev wire-compatible runtime powered by Mandelbrot wave dynamics (The Zero-VRAM Gauntlet). <sub>(earlier upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · pcworm · `Py` · cited file [`werr/server.py`](https://github.com/pCwOrM/werr/blob/HEAD/werr/server.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[what-the-jev?!](https://github.com/keta1930/what-the-jev)** — Experiment framework and showcase that runs Jev on many tasks at scale, from knowledge-cutoff probes to paper reading, ethics dilemmas and prompt-injection detection, and publishes the responses and findings on a bilingual site. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · keta1930 · `Py` · `choice` · `noul` · `score` · call site [`src/decision_models/runner.py`](https://github.com/keta1930/what-the-jev/blob/HEAD/src/decision_models/runner.py), read by a model 2026-12-18</sub>

- **[/v1/decisions and /v1/systemone on LiteLLM](https://docs.litellm.ai/docs/decisions)** — LiteLLM proxy routes for decision models, Jev among them: POST /v1/systemone takes Jev's own request and answers in its shape, and POST /v1/decisions takes OpenAI's Decisions format, where a yes/no question is a predicate. Clients use a LiteLLM key, and each request's cost is tracked. <sub>(written by a model)</sub>
  <sub>`Integration` · `sh`</sub>

- **[@adaptive-ds/jev](https://github.com/david1gp/jev)** — Result-based TypeScript client and command-line interface for Jev, Cloudflare Clef and OpenAI Decisions: send text or structured state with named choice, score and yes/no questions and get validated typed answers, probabilities and token usage without thrown errors. <sub>(written by a model)</sub>
  <sub>`SDK` · david1gp · `TS` · call site [`src/system/systemOneClientCreate.ts`](https://github.com/david1gp/jev/blob/HEAD/src/system/systemOneClientCreate.ts), read by a model 2026-12-30</sub>

- **[@ai-sdk/typesafe-ai provider](https://ai-sdk.dev/providers/ai-sdk-providers/typesafe-ai)** — The AI SDK provider package for calling TypeSafe directly, with a sample covering all three question types and nested criteria shapes.
  <sub>`SDK` · `TS` · `JS` · `choice` · `score` · `noul`</sub>

- **[adk-go-typesafe](https://github.com/craigh33/adk-go-typesafe)** — Go integration of TypeSafe System One for Google's Agent Development Kit (adk-go): a typed HTTP client for choice, score, noul and image box questions, an ADK function tool, a classification and routing agent, assessment callbacks and dynamic context filtering. <sub>(written by a model)</sub>
  <sub>`Integration` · craigh33 · `Go` · `choice` · `score` · `noul` · call site [`typesafe/client.go`](https://github.com/craigh33/adk-go-typesafe/blob/HEAD/typesafe/client.go), read by a model 2026-11-22</sub>

- **[Agent Decision Lab](https://github.com/Sandeep-BA/agent-decision-lab)** — 100 runnable Java recipes for bounded review and routing tasks on one guardrail runtime, with synthetic fixtures and an architecture article series; an optional adapter asks Jev each recipe's decision as a choice question over its allowed choices. <sub>(written by a model)</sub>
  <sub>`Tutorial` · Sandeep-BA · `Java` · `choice` · call site [`src/main/java/com/belgavi/agents/JevClient.java`](https://github.com/Sandeep-BA/agent-decision-lab/blob/HEAD/src/main/java/com/belgavi/agents/JevClient.java), read by a model 2026-12-23</sub>

- **[antigravity-mcp-semantic-search-with-typesafeai](https://github.com/greenyamao/Antigravity-mcp-semantic-search-with-TypeSafeAi)** — Fast semantic code search & diff sanity auditor for AI coding assistants (Antigravity, Cursor, Claude Code) powered by TypeSafe System One. <sub>(upstream description)</sub>
  <sub>`Benchmark` · greenyamao · `Py` · call site [`mcp_server.py`](https://github.com/greenyamao/Antigravity-mcp-semantic-search-with-TypeSafeAi/blob/HEAD/mcp_server.py), read 2026-09-22</sub>

- **[askif](https://github.com/asakaxgit/askif)** — TypeScript toolkit for typed decisions in your code, ask.if, ask.switch and ask.score: a provider-neutral core with the chain logic, a backend contract and a mock for tests, plus @askif/jev, a ready-to-use bundle that answers them with TypeSafe's Jev. <sub>(written by a model)</sub>
  <sub>`SDK` · asakaxgit · `TS` · call site [`packages/jev/src/index.ts`](https://github.com/asakaxgit/askif/blob/HEAD/packages/jev/src/index.ts), read by a model 2026-12-28</sub>

- **[audio-jevlike](https://github.com/alperiox/audio-jevlike)** — Prosodia: an audio-native Jev-shaped decision model — typed calibrated decisions from speech, no ASR <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · alperiox · `Py` · cited file [`space/prosodia/evaluation/baselines.py`](https://github.com/alperiox/audio-jevlike/blob/HEAD/space/prosodia/evaluation/baselines.py), read 2026-09-24 · ⚠ `not Jev itself` `no licence`</sub>

- **[Awesome Jev Apps](https://github.com/justmalhar/awesome-jev-apps)** — One hundred small runnable apps that use Jev, from inbox triage and feed ranking to finance and developer tools: each asks Jev noul, choice and score questions about its own state through a shared provider that reaches TypeSafe's API, OpenRouter or Vercel AI Gateway. <sub>(written by a model)</sub>
  <sub>`Project` · justmalhar · `Py` · `noul` · `choice` · `score` · call site [`_shared/jev_provider.py`](https://github.com/justmalhar/awesome-jev-apps/blob/HEAD/_shared/jev_provider.py), read by a model 2026-12-06</sub>

- **[awesome-ai-quant](https://github.com/vicfei/awesome-ai-quant)** — Curated reading map for AI engineers entering quantitative finance: trading agents, LLM factor mining, decision models in markets, tabular FMs — each entry annotated with why AI engineers should care.
  <sub>`Tutorial` · vicfei · `Py` · ⚠ `self-submitted`</sub>

- **[awesome-jev-use-cases](https://github.com/SeeAPI/awesome-jev-use-cases)** — Explore real-world use cases and projects built with TypeSafe AI's Jev: content moderation, AI agents, model routing, and semantic search. Curated by SeeAPI. <sub>(upstream description)</sub>
  <sub>`Project` · seeapi · `Py` · call site [`recipes/model-routing/run.py`](https://github.com/SeeAPI/awesome-jev-use-cases/blob/HEAD/recipes/model-routing/run.py), read 2026-09-24</sub>

- **[Bongard](https://github.com/agentbull/bongard)** — Not Jev: an open model, bongard-mini, trained on judgments, semantic relations and action outcomes, that reads a situation once and returns a distribution per question, over text or images; its HTTP service answers Jev's POST /v1/systemone wire format. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · agentbull · `Py` · cited file [`bongard/server.py`](https://github.com/agentbull/bongard/blob/HEAD/bongard/server.py), read by a model 2026-11-19 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Build Your Own JEV Locally: Run a 100% Private AI Agent on Your Machine](https://medium.com/coding-nexus/build-your-own-jev-locally-run-a-100-private-ai-agent-on-your-machine-bb98126d394a)** — Despite the title, this does not run Jev. It builds a Jev-like decision engine from an open LLM using constrained next-token scoring.
  <sub>`Jev-like alternative` · DataScience Nexus · `Py` · ⚠ `not Jev itself` `code untested` `paywall`</sub>

- **[can-jev-bayes](https://github.com/TomRichner/can-jev-bayes)** — Jev Bayes, No? Testing TypeSafe AI's Jev against Bayesian-optimal strategies, and testing if Jev can effectivly use Bayesian priors. <sub>(upstream description)</sub>
  <sub>`Benchmark` · tomrichner · `Py` · call site [`src/jevbandits/client.py`](https://github.com/TomRichner/can-jev-bayes/blob/HEAD/src/jevbandits/client.py), read 2026-09-24</sub>

- **[cap-decisions](https://github.com/hendrik77/cap-decisions)** — Plugin that adds an internal decision service to SAP CAP Node.js applications: it evaluates choice, score and yes/no questions against one text or JSON state through any endpoint that speaks Jev's protocol, with TypeSafe's Jev as a preset. <sub>(written by a model)</sub>
  <sub>`Integration` · hendrik77 · `TS` · call site [`package.json`](https://github.com/hendrik77/cap-decisions/blob/HEAD/package.json), read by a model 2026-12-23</sub>

- **[chat2jev](https://github.com/Chandler-Sun/chat2jev)** — Convert legacy chat completion API request to Typesafe jev API <sub>(upstream description)</sub>
  <sub>`SDK` · chandler-sun · `TS` · call site [`src/lib/typesafe.ts`](https://github.com/Chandler-Sun/chat2jev/blob/HEAD/src/lib/typesafe.ts), read 2026-09-24</sub>

- **[CMaintz.Jev.Client (.NET)](https://github.com/CMaintz/jev-dotnet)** — Small dependency-free .NET client for Jev: it sends a state and typed choice, score and noul questions to TypeSafe's System One API and returns typed answers with confidence, so code can act on confident answers and escalate the rest. <sub>(written by a model)</sub>
  <sub>`SDK` · CMaintz · `C#` · `choice` · `score` · `noul` · call site [`src/Jev.Client/JevClient.cs`](https://github.com/CMaintz/jev-dotnet/blob/HEAD/src/Jev.Client/JevClient.cs), read by a model 2026-12-07</sub>

- **[CogJev](https://github.com/dengzhe-hou/CogJev)** — Benchmark of decision models on 24 established cognitive experiments. Jev 1.14 answers each trial as a choice, or a noul for probability reports, scored next to four open decision models, three language-model controls and uniform choice, separating acting in the task from predicting human choices. <sub>(written by a model)</sub>
  <sub>`Benchmark` · Dengzhe Hou · `Py` · `choice` · `noul` · call site [`examples/templates/decision_api_choice.py`](https://github.com/dengzhe-hou/CogJev/blob/HEAD/examples/templates/decision_api_choice.py), read by a model 2026-11-20 · ⚠ `self-submitted`</sub>

- **[cu-Jev](https://github.com/dtunai/cu-Jev)** — cuda-Jev — a CUDA-native Jev System One decision inference engine. Jev compatible API, examples, and reproducible benchmarks. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · dtunai · `C` · cited file [`python/cujev/systemone.py`](https://github.com/dtunai/cu-Jev/blob/HEAD/python/cujev/systemone.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[decido](https://github.com/yairshy/decido)** — Probabilistic decisions for Python. Use Jev or bring your own provider; crawl with Playwright. <sub>(upstream description)</sub>
  <sub>`Integration` · yairshy · `Py` · call site [`src/decido/providers/typesafe.py`](https://github.com/yairshy/decido/blob/HEAD/src/decido/providers/typesafe.py), read 2026-09-22</sub>

- **[Decima](https://github.com/amyrmahdy/decima)** — Not Jev: small local judges that run on a CPU and return calibrated probabilities for a situation, a question and options, served behind Jev's POST /v1/systemone shape (and /v1/decisions) so the official SDK works against it unchanged. Presets cover triage, agent gating and prompt-injection checks. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · amyrmahdy · `Py` · cited file [`decima/serve.py`](https://github.com/amyrmahdy/decima/blob/HEAD/decima/serve.py), read by a model 2026-11-22 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Decision Engine for PHP](https://github.com/swisnl/decisionengine)** — PHP library with a Laravel bridge for typed decisions in application code: a fluent API asks choice, score and noul questions about an array of application state and sends them to Jev on TypeSafe's API by default, with parallel requests, retries and fakes for tests. <sub>(written by a model)</sub>
  <sub>`SDK` · swisnl · `PHP` · `choice` · `score` · `noul` · call site [`src/Engines/Jev/JevEngine.php`](https://github.com/swisnl/decisionengine/blob/HEAD/src/Engines/Jev/JevEngine.php), read by a model 2026-12-02</sub>

- **[Decision model demos](https://github.com/jimbobbennett/decision-models-talk)** — Small self-contained demos for a talk on decision models: the basics of sending state and questions to Jev, a tic-tac-toe player, an angry-customer guardrail and an is-it-a-bird image check. <sub>(written by a model)</sub>
  <sub>`Tutorial` · jimbobbennett · `JS` · `choice` · `score` · `noul` · call site [`01-jev-basics/server.mjs`](https://github.com/jimbobbennett/decision-models-talk/blob/HEAD/01-jev-basics/server.mjs), read by a model 2027-01-01</sub>

- **[Decision Models Under Pressure](https://github.com/gazelle93/decision-models-under-pressure)** — Study of eight decision systems, Jev among them, on one choice task as it gets harder: the candidate list grows to 128, the option order is shuffled, and the wrong answers get harder. It asks Jev each case through OpenRouter's /v1/systemone and keeps a resumable cost ledger. <sub>(written by a model)</sub>
  <sub>`Benchmark` · gazelle93 · `Py` · `choice` · call site [`harness/models/jev.py`](https://github.com/gazelle93/decision-models-under-pressure/blob/HEAD/harness/models/jev.py), read by a model 2026-11-15 · ⚠ `no licence`</sub>

- **[decision-bench](https://github.com/Hanno-Labs/decision-bench)** — Open benchmark runtime for document-grounded decision models <sub>(upstream description)</sub>
  <sub>`Benchmark` · hanno-labs · `Py` · call site [`src/decision_bench/models/jev_openrouter.py`](https://github.com/Hanno-Labs/decision-bench/blob/HEAD/src/decision_bench/models/jev_openrouter.py), read 2026-09-24 · ⚠ `archived`</sub>

- **[decision-circuits](https://github.com/Barneyjm/decision-circuits)** — Decision circuits: typed questions to a System One model, calibrated probabilities back, gates in code. Zero-dependency Python SDK with LangChain, OpenAI Agents, and Claude Agent SDK integrations. <sub>(upstream description)</sub>
  <sub>`SDK` · barneyjm · `Py` · call site [`examples/02_jev_backend.py`](https://github.com/Barneyjm/decision-circuits/blob/HEAD/examples/02_jev_backend.py), read 2026-09-24</sub>

- **[decision-drift](https://github.com/bomliu/decision-drift)** — Open tracker for decision models such as Jev, Cloudflare Clef and Perplexity Decider: every hosted decision model on OpenRouter gets the same frozen probe suite each day, and it reports drift beyond each model's noise floor, silent snapshot swaps, and sensitivity to option order and paraphrase. <sub>(written by a model)</sub>
  <sub>`Benchmark` · bomliu · `TS` · call site [`src/lib.ts`](https://github.com/bomliu/decision-drift/blob/HEAD/src/lib.ts), read by a model 2026-12-27</sub>

- **[decision-model-sdk-rust](https://github.com/zchee/decision-model-sdk-rust)** — Async Rust client for the System One API, ported from typesafe-sdk-python 0.7.2: typed choice, noul and score questions, a derive macro for question sets, HTTP/2, and no default base URL, so callers name TypeSafe's endpoint themselves. <sub>(written by a model)</sub>
  <sub>`SDK` · zchee · `Rs` · `choice` · `noul` · `score` · call site [`crates/sdk/src/client.rs`](https://github.com/zchee/decision-model-sdk-rust/blob/HEAD/crates/sdk/src/client.rs), read by a model 2026-11-14</sub>

- **[decision-toolkit](https://github.com/gia-uh/decision-toolkit)** — Local-first toolkit that runs open-weight decision models in-process on CPU with ONNX and answers typed choice, yes/no and score questions with a probability for every option, as a library, a CLI or a REST server that speaks Jev's /v1/systemone request shape. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · gia-uh · `Py` · `choice` · `noul` · `score` · cited file [`src/decision_toolkit/server.py`](https://github.com/gia-uh/decision-toolkit/blob/HEAD/src/decision_toolkit/server.py), read by a model 2026-12-25 · ⚠ `not Jev itself`</sub>

- **[decisionkit](https://github.com/adityajha2005/decisionkit)** — Provider-neutral CLI, Claude Code plugin and MCP server for closed-form decisions in agents, scripts and CI: yes or no, pick one, rate on a scale or rank candidates; through Jev each becomes a noul, choice or score answered with probabilities, so confident answers act and the rest go to a person. <sub>(written by a model)</sub>
  <sub>`Plugin` · adityajha2005 · `TS` · `noul` · `choice` · `score` · call site [`src/providers/jev.ts`](https://github.com/adityajha2005/decisionkit/blob/HEAD/src/providers/jev.ts), read by a model 2026-11-09</sub>

- **[DecisionKit (.NET)](https://github.com/iamjonatha/decisionkit-dotnet)** — Strongly typed, provider-independent decision engine for .NET: an application models a decision as typed noul, choice and score questions and runs it against a pluggable provider, with Jev on TypeSafe's API as the first production provider. <sub>(written by a model)</sub>
  <sub>`SDK` · iamjonatha · `C#` · `noul` · `choice` · `score` · call site [`src/DecisionKit.Jev/Protocol/JevProtocol.cs`](https://github.com/iamjonatha/decisionkit-dotnet/blob/HEAD/src/DecisionKit.Jev/Protocol/JevProtocol.cs), read by a model 2026-12-09</sub>

- **[DecisionsDotNet](https://github.com/HillPhelmuth/DecisionsDotNet)** — .NET 10 SDK for asking yes/no, choice and score questions from C# and branching on calibrated probabilities, through TypeSafe's Jev directly or the decision APIs of OpenRouter, OpenAI and Microsoft, with dependency injection, batching, bounded retries and a fallback client. <sub>(written by a model)</sub>
  <sub>`SDK` · HillPhelmuth · `C#` · `choice` · `score` · `noul` · call site [`DecisionsDotNet/TypeSafeDecisionsClient.cs`](https://github.com/HillPhelmuth/DecisionsDotNet/blob/HEAD/DecisionsDotNet/TypeSafeDecisionsClient.cs), read by a model 2026-12-26</sub>

- **[e-jev](https://github.com/edamlabs/e-jev)** — Self-hosted server in Jev's request shape over a catalogue of decision backends: by default it reads option-letter logprobs from any vLLM-style LLM, and it can also use other open decision models or any native /v1/systemone server, falling down the list when one fails. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · edamlabs · `Py` · cited file [`src/e_jev/api/router/systemone.py`](https://github.com/edamlabs/e-jev/blob/HEAD/src/e_jev/api/router/systemone.py), read by a model 2026-12-06 · ⚠ `not Jev itself`</sub>

- **[el-jev](https://github.com/vijaycinn/el-jev)** — A System-1 gate for GitHub Copilot CLI: before the agent works, a decision model answers intent and execution tier as choices and whether deep analysis is needed as a noul, and a pre-tool hook enforces the tool budget. It sends Jev's System One shape to Microsoft's md1 model on Azure AI Foundry. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · vijaycinn · `Py` · cited file [`eljev/engines/md1.py`](https://github.com/vijaycinn/el-jev/blob/HEAD/eljev/engines/md1.py), read by a model 2026-12-10 · ⚠ `not Jev itself`</sub>

- **[ex_typesafe_ai](https://github.com/iamtalha-arshad/ex_typesafe_ai)** — Unofficial Elixir client for TypeSafe's API, on Hex as ex_typesafe_ai: builds noul, choice and score questions, sends them with one state to /v1/systemone and returns typed answer structs grouped by primitive, with retries that honour Retry-After and typed errors. <sub>(written by a model)</sub>
  <sub>`SDK` · iamtalha-arshad · `Ex` · `noul` · `choice` · `score` · call site [`lib/type_safe.ex`](https://github.com/iamtalha-arshad/ex_typesafe_ai/blob/HEAD/lib/type_safe.ex), read by a model 2026-11-19</sub>

- **[Falcon](https://github.com/nocoo/falcon)** — Native macOS proxy and observer for Jev calls from local agents: tools call POST /v1/systemone or an MCP jev_decide tool on 127.0.0.1 with per-source keys, Falcon forwards to TypeSafe directly or through your own Cloudflare relay, and keeps seven days of decisions to review, star and export. <sub>(written by a model)</sub>
  <sub>`Project` · nocoo · `Swift` · `TS` · call site [`Sources/FalconCore/Domain/Models.swift`](https://github.com/nocoo/falcon/blob/HEAD/Sources/FalconCore/Domain/Models.swift), read by a model 2026-12-10</sub>

- **[fuzzy-jev](https://github.com/dsaad68/fuzzy-jev)** — Rust client, CLI and Python package for OpenRouter's decision models, Jev by default: ask choice, score or noul questions about text or images and get probabilities back. A rules file reads those probabilities as fuzzy truth values and combines them with AND, OR, NOT and hedges into decisions. <sub>(written by a model)</sub>
  <sub>`SDK` · dsaad68 · `Rs` · `choice` · `score` · `noul` · call site [`src/lib.rs`](https://github.com/dsaad68/fuzzy-jev/blob/HEAD/src/lib.rs), read by a model 2026-11-21</sub>

- **[go-discern](https://github.com/mrz1836/go-discern)** — Small typed Go decision layer for System One APIs: it validates questions, sends them to Jev on TypeSafe's API, or to Cloudflare's Clef, and returns typed results with policies for thresholds and recommendations. <sub>(written by a model)</sub>
  <sub>`SDK` · mrz1836 · `Go` · call site [`jev/jev.go`](https://github.com/mrz1836/go-discern/blob/HEAD/jev/jev.go), read by a model 2026-12-08</sub>

- **[gojev](https://github.com/taigrr/gojev)** — Go harness and CLI for System One decision models: typed yes/no, choice and score helpers send a state and questions to Jev through Vercel AI Gateway (the CLI's default) or TypeSafe's API, or to Kev or Cloudflare's Clef, built on the author's forks of the fantasy and catwalk libraries. <sub>(written by a model)</sub>
  <sub>`SDK` · taigrr · `Go` · `noul` · `choice` · `score` · call site [`cmd/gojev/main.go`](https://github.com/taigrr/gojev/blob/HEAD/cmd/gojev/main.go), read by a model 2026-12-01</sub>

- **[gut](https://github.com/Kungie/gut)** — Python library (gutfeel on PyPI) that makes a judgement call one line: likely asks Jev a noul, classify a choice over an Enum and rate a score over your levels, and with ask_human it returns UNSURE between thresholds; a CLI and an MCP server wrap the same calls. <sub>(written by a model)</sub>
  <sub>`SDK` · Kungie · `Py` · `noul` · `choice` · `score` · call site [`src/gut/_backends/jev.py`](https://github.com/Kungie/gut/blob/HEAD/src/gut/_backends/jev.py), read by a model 2026-11-09</sub>

- **[Hunch](https://github.com/carldaws/hunch-ts)** — TypeScript library for probabilistic control flow: you ask a System One model questions about text or app data in plain calls such as almostCertainly("this order is fraudulent"), and use the answers in ordinary if statements. The README and example use Jev through OpenRouter. <sub>(written by a model)</sub>
  <sub>`SDK` · carldaws · `TS` · call site [`example/lib/hunch.ts`](https://github.com/carldaws/hunch-ts/blob/HEAD/example/lib/hunch.ts), read by a model 2026-12-14</sub>

- **[hunch-js](https://github.com/steven-shoemaker/hunch-js)** — Jev judgments as TypeScript functions over arrays: classify, score, check, where, extract, pick, rank, verify. LLMs propose, Jev decides. <sub>(upstream description)</sub>
  <sub>`SDK` · steven-shoemaker · `TS` · call site [`src/gateway.ts`](https://github.com/steven-shoemaker/hunch-js/blob/HEAD/src/gateway.ts), read 2026-09-24</sub>

- **[jear](https://github.com/iJ03l/jear)** — Jev-routed client for NEAR AI Cloud inference and IronClaw agents. <sub>(upstream description)</sub>
  <sub>`SDK` · ij03l · `Rs` · call site [`src/jev_wire.rs`](https://github.com/iJ03l/jear/blob/HEAD/src/jev_wire.rs), read 2026-09-22</sub>

- **[jeff-cli](https://github.com/saembit/jeff-cli)** — jeff, a Go CLI for Jev: from a shell script, give it state and a question with fixed answers and get calibrated probabilities back, with a rank command and meaningful exit codes.
  <sub>`Project` · saembit · `Go` · call site [`pkg/jev/client.go`](https://github.com/saembit/jeff-cli/blob/HEAD/pkg/jev/client.go), read 2026-09-24</sub>

- **[jev](https://github.com/anilsenay/jev)** — Unofficial Go client for TypeSafe's System One API and its model, Jev. <sub>(upstream description)</sub>
  <sub>`SDK` · anilsenay · `Go` · call site [`client.go`](https://github.com/anilsenay/jev/blob/HEAD/client.go), read 2026-09-24</sub>

- **[jev](https://github.com/kataras/jev)** — A Go client for the TypeSafe AI's System One API and its model, Jev. <sub>(upstream description)</sub>
  <sub>`SDK` · kataras · `Go` · call site [`client.go`](https://github.com/kataras/jev/blob/HEAD/client.go), read 2026-09-24</sub>

- **[jev (Go)](https://github.com/drpaneas/jev)** — Unofficial Go client for Jev using only the standard library: it sends choice, noul and score questions about a state to TypeSafe's System One API, for picking values, estimating probabilities and scoring against a rubric, with a triage example. <sub>(written by a model)</sub>
  <sub>`SDK` · drpaneas · `Go` · `choice` · `noul` · `score` · call site [`client.go`](https://github.com/drpaneas/jev/blob/HEAD/client.go), read by a model 2026-12-06</sub>

- **[Jev Agent Tools](https://github.com/jkudish/jev-agent-tools)** — Node library with one ask() that sends your typed questions to Jev through TypeSafe, OpenRouter, Cloudflare or Vercel AI Gateway, picked from the environment, and validates every answer before returning it, so a malformed response comes back as a typed rejection instead of a verdict. <sub>(written by a model)</sub>
  <sub>`SDK` · jkudish · `TS` · `choice` · `score` · `noul` · call site [`src/transports/typesafe.ts`](https://github.com/jkudish/jev-agent-tools/blob/HEAD/src/transports/typesafe.ts), read by a model 2026-11-10</sub>

- **[Jev API Experiments](https://github.com/bipinrajc/jev-api-experiments)** — Empirical research repository that characterizes the Jev API through controlled experiments with choice, score and yes/no questions, saving the raw evidence and updating its hypotheses only after measurement, to inform a later football analytics product. <sub>(written by a model)</sub>
  <sub>`Benchmark` · bipinrajc · `Py` · `choice` · `score` · `noul` · call site [`src/jev_client.py`](https://github.com/bipinrajc/jev-api-experiments/blob/HEAD/src/jev_client.py), read by a model 2026-12-29 · ⚠ `no licence`</sub>

- **[Jev Arena (Jev contre Claude Opus)](https://github.com/alanece/jev-arena)** — Live side-by-side arena: Jev and Claude Opus each make the same decisions in four events, with real requests, real pages and paper-trading orders, and the real cost of every decision is shown. <sub>(written by a model)</sub>
  <sub>`Benchmark` · alanece · `Py` · `choice` · `noul` · `score` · call site [`arena/app/core/deciders.py`](https://github.com/alanece/jev-arena/blob/HEAD/arena/app/core/deciders.py), read by a model 2026-12-20</sub>

- **[Jev Bush](https://github.com/artalis-io/jev-bush)** — CPU-first decision engine in C for DiffusionGemma that turns a state, a natural-language predicate and a candidate set into a probability distribution by reading candidate logits, and serves it over HTTP in Jev's /v1/systemone request shape. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · artalis-io · `C` · cited file [`src/serving/http/openjev.c`](https://github.com/artalis-io/jev-bush/blob/HEAD/src/serving/http/openjev.c), read by a model 2026-12-18 · ⚠ `not Jev itself`</sub>

- **[Jev Decision](https://github.com/Coding-Dev-Tools/jev-decision)** — Portable client, CLI and MCP server that give coding-agent harnesses (Claude Code, Codex, Cursor, Gemini CLI, OpenCode and others) budgeted Jev decisions: yes/no, choice and score answers under a shared daily budget ledger. Results are advice only and never grant a permission. <sub>(written by a model)</sub>
  <sub>`SDK` · Coding-Dev-Tools · `Py` · call site [`jev_decision/client.py`](https://github.com/Coding-Dev-Tools/jev-decision/blob/HEAD/jev_decision/client.py), read by a model 2026-12-15</sub>

- **[Jev Decision MCP](https://github.com/amidabuddha/jev-decision-mcp)** — Local stdio MCP server with one tool, jev_decide, that sends an agent's typed choice, score and noul questions about a JSON state to a decision API through TypeSafe's official SDK, batching independent questions in one call and returning the answers with their probabilities. <sub>(written by a model)</sub>
  <sub>`Plugin` · amidabuddha · `TS` · call site [`src/decision.ts`](https://github.com/amidabuddha/jev-decision-mcp/blob/HEAD/src/decision.ts), read by a model 2026-12-17</sub>

- **[Jev decisions for TYPO3](https://github.com/dirnbauer/typo3-webcon-jev)** — TYPO3 extension that lets editors define decisions as ordinary records: a named set of questions about one kind of state, a confidence threshold and what to do below it, answered by Jev, with a backend playground, a log of every call with latency and cost, and optional powermail form integrations. <sub>(written by a model)</sub>
  <sub>`Integration` · dirnbauer · `PHP` · call site [`Classes/Client/HttpJevClient.php`](https://github.com/dirnbauer/typo3-webcon-jev/blob/HEAD/Classes/Client/HttpJevClient.php), read by a model 2026-12-28</sub>

- **[Jev DevTools](https://github.com/diegoag64/jev-devtools)** — React inspector for Jev requests: a Node server adapter wraps the TypeSafe SDK client's fetch and records each request's state, questions, answers, probabilities, retries and errors for an in-app panel; an optional flow API draws requests and app steps as diagrams. <sub>(written by a model)</sub>
  <sub>`Project` · diegoag64 · `TS` · call site [`packages/jev-devtools/server/index.ts`](https://github.com/diegoag64/jev-devtools/blob/HEAD/packages/jev-devtools/server/index.ts), read by a model 2026-11-09</sub>

- **[Jev Explained: How to Add Fast, Typed Decisions to an AI Agent](https://aihubmix.com/blog/jev-explained-how-to-add-fast-typed-decisions-to-an-ai-agent)** — A third-party explainer with a useful architecture sketch and an unusually honest list of cases where you should not use a decision model.
  <sub>`Article` · `Py` · ⚠ `code untested`</sub>

- **[Jev Heuristic Adapter](https://github.com/Ki-Seki/jev-heuristic-adapter)** — Adapter that answers Jev's request shape without calling Jev: compile() asks an LLM to write a reusable Python program for each fixed question from examples, and system_one() runs those programs locally on new states and returns answers in the TypeSafe SDK's types. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · Ki-Seki · `Py` · cited file [`src/jev_heuristic_adapter/_client.py`](https://github.com/Ki-Seki/jev-heuristic-adapter/blob/HEAD/src/jev_heuristic_adapter/_client.py), read by a model 2026-12-08 · ⚠ `not Jev itself` `no licence`</sub>

- **[Jev Hub](https://github.com/shiiivvaam/jev-hub)** — Guide and examples behind jevhub.io: a plain-English explainer of how a Jev request works and how to turn confidence into actions, a quickstart in curl, Node and Python that sends one email to Jev with a choice, a score and a noul, and ready-to-run request files for 16 use cases. <sub>(written by a model)</sub>
  <sub>`Tutorial` · shiiivvaam · `Py` · `choice` · `score` · `noul` · call site [`quickstart/quickstart.py`](https://github.com/shiiivvaam/jev-hub/blob/HEAD/quickstart/quickstart.py), read by a model 2026-12-17</sub>

- **[Jev Hub (netcode001)](https://github.com/netcode001/jev)** — Source of jev-ai.live, an unofficial information hub about Jev: a sign-up guide, code-first guides on state design, ticket triage and launch checks, a price comparison with LLMs, and a browser playground that sends your own key, or a few sponsored plays a day, through its proxy to TypeSafe's API. <sub>(written by a model)</sub>
  <sub>`Tutorial` · netcode001 · `JS` · `Py` · call site [`_worker.js`](https://github.com/netcode001/jev/blob/HEAD/_worker.js), read by a model 2026-12-31 · ⚠ `no licence`</sub>

- **[Jev Inspector](https://github.com/diegoag64/jev-inspector)** — Desktop inspector for Jev traffic: a local relay forwards your backend's requests to the TypeSafe API unchanged and keeps a bounded history, and the Rust app shows each request, its answers with probabilities, a diagram of every question, diffs against a baseline and estimated cost. <sub>(written by a model)</sub>
  <sub>`Project` · diegoag64 · `Rs` · call site [`crates/jev-bridge/src/main.rs`](https://github.com/diegoag64/jev-inspector/blob/HEAD/crates/jev-bridge/src/main.rs), read by a model 2026-11-29</sub>

- **[Jev projects](https://github.com/az9713/jev-projects)** — Small Node demos of Jev reached through the Vercel AI Gateway, each one file with the questions at the top and a page that draws the decisions, including Jev playing ViZDoom: it aims, survives and navigates by choosing actions frame by frame. <sub>(written by a model)</sub>
  <sub>`Tutorial` · az9713 · `JS` · `choice` · `score` · call site [`lib.mjs`](https://github.com/az9713/jev-projects/blob/HEAD/lib.mjs), read by a model 2026-12-29 · ⚠ `no licence`</sub>

- **[Jev Talks](https://github.com/zie1ony/jev-talks)** — Experiment that makes Jev answer questions in words although it cannot write: each round, choices scout likely next words from a 3,000-word vocabulary, nouls judge 240 candidate phrases as a continuation, and a score grades three parallel answers to keep the best. <sub>(written by a model)</sub>
  <sub>`Project` · zie1ony · `Py` · `choice` · `noul` · `score` · call site [`talk.py`](https://github.com/zie1ony/jev-talks/blob/HEAD/talk.py), read by a model 2026-11-10 · ⚠ `no licence`</sub>

- **[Jev Workshop](https://github.com/fnusatvik07/jev-workshop)** — Workshop for learning or teaching Jev: five notebooks that run against the live API, a 48-slide deck with speaker notes, small apps and live builds such as a RAG answer grader that asks whether an answer is faithful, relevant, complete or a refusal. <sub>(written by a model)</sub>
  <sub>`Tutorial` · fnusatvik07 · `Py` · `noul` · `choice` · `score` · call site [`live-builds/jev_evals.py`](https://github.com/fnusatvik07/jev-workshop/blob/HEAD/live-builds/jev_evals.py), read by a model 2026-12-20</sub>

- **[JEV 调研报告 (JEV Research Report)](https://github.com/chorylee7/jev)** — Chinese research report, with an English version, on Jev and its open alternatives: pricing, latency, accuracy and calibration claims graded by source, a scenario guide and risk checklists. Its eval scaffold runs labelled cases against Jev, Laya or a mock and reports accuracy, abstentions and ECE. <sub>(written by a model)</sub>
  <sub>`Article` · chorylee7 · `Py` · call site [`eval/jev_client.py`](https://github.com/chorylee7/jev/blob/HEAD/eval/jev_client.py), read by a model 2026-11-19 · ⚠ `vendor numbers`</sub>

- **[Jev's Playground](https://github.com/ahmar004/jev-playground)** — Interactive website that teaches where System One models like Jev work well, where they break, and where a frontier LLM or plain code is better: eight levels (predict, play, reveal, check) and races where Jev and an LLM do the same job at their real latency, with nouls, choices and scores. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ahmar004 · `TS` · `noul` · `choice` · `score` · call site [`src/runner/providers/typesafe.ts`](https://github.com/ahmar004/jev-playground/blob/HEAD/src/runner/providers/typesafe.ts), read by a model 2026-11-25 · ⚠ `no licence`</sub>

- **[Jev, job by job](https://github.com/WeBuildDatabases/jev-job-by-job)** — Plain-English field guide that tests Jev on the 20 jobs TypeSafe's cookbooks teach, with its own 307 fictional data-work examples marked core or edge, and reports where it holds up, where it picks the nearest wrong option, and how a none-of-these option fixes most of that. <sub>(written by a model)</sub>
  <sub>`Article` · WeBuildDatabases · `Py` · call site [`tests/jev.py`](https://github.com/WeBuildDatabases/jev-job-by-job/blob/HEAD/tests/jev.py), read by a model 2026-12-01</sub>

- **[jev-acento](https://github.com/marcosmartinez/jev-acento)** — ¿Jev entiende tu acento? Pre-registered audit of TypeSafe AI's Jev on Spanish — accuracy, calibration and token cost — plus a CLI to run the same comparison on your own labelled data. <sub>(upstream description)</sub>
  <sub>`Benchmark` · marcosmartinez · `Py` · call site [`src/jev_acento/providers.py`](https://github.com/marcosmartinez/jev-acento/blob/HEAD/src/jev_acento/providers.py), read 2026-09-24</sub>

- **[jev-agent-failure-benchmark](https://github.com/TokenTrim/jev-agent-failure-benchmark)** — Benchmarking Jev (Typesafe.ai) against a strong LLM on the Who&When Pro agent-failure-attribution benchmark (text subset). <sub>(upstream description)</sub>
  <sub>`Benchmark` · tokentrim · `Py` · call site [`src/jevbench/backends/jev.py`](https://github.com/TokenTrim/jev-agent-failure-benchmark/blob/HEAD/src/jevbench/backends/jev.py), read 2026-09-22</sub>

- **[jev-agent-toolkit](https://github.com/reiswaffel78/jev-agent-toolkit)** — Agent skill that teaches coding agents such as Claude Code, Codex and Cursor to use Jev as a bounded judgment layer, with an optional MCP server whose jev_evaluate tool sends the agent's own state and typed questions to Jev through the official SDK. <sub>(written by a model)</sub>
  <sub>`Plugin` · reiswaffel78 · `TS` · call site [`mcp/jev/src/index.ts`](https://github.com/reiswaffel78/jev-agent-toolkit/blob/HEAD/mcp/jev/src/index.ts), read by a model 2026-12-12</sub>

- **[jev-answers](https://github.com/amooebrahim/jev-answers)** — Small MCP server and CLI with one tool, jev_ask, that sends files and typed questions to Jev and returns the raw answer unchanged, keeping each request's inputs and response in its own session folder. <sub>(written by a model)</sub>
  <sub>`Integration` · amooebrahim · `JS` · call site [`src/providers/typesafe.js`](https://github.com/amooebrahim/jev-answers/blob/HEAD/src/providers/typesafe.js), read by a model 2026-12-21</sub>

- **[jev-benchmark](https://github.com/wondertwins/jev-benchmark)** — Benchmarks and a playground for TypeSafe's Jev (System One) model: chess, and who-is-the-player-talking-to for speech-to-text game NPCs <sub>(upstream description)</sub>
  <sub>`Benchmark` · wondertwins · `Py` · call site [`jevcommon/client.py`](https://github.com/wondertwins/jev-benchmark/blob/HEAD/jevcommon/client.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-bot](https://github.com/nssmd/jev-bot)** — Self-hosted Jev decision workbench and Feishu bot: automatic choices, probabilities, and experimental word/character writing. <sub>(upstream description)</sub>
  <sub>`Project` · nssmd · `JS` · call site [`gateway.mjs`](https://github.com/nssmd/jev-bot/blob/HEAD/gateway.mjs), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-bun1](https://github.com/heiwa4126/jev-bun1)** — TypeSafe の Jev を TypeScript SDK で使ってみる最初の 1 歩 <sub>(upstream description)</sub>
  <sub>`SDK` · heiwa4126 · `TS` · call site [`src/ex0.ts`](https://github.com/heiwa4126/jev-bun1/blob/HEAD/src/ex0.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-chat](https://github.com/adhyaay-karnwal/jev-chat)** — A chatbot from typed Jev decisions: hierarchical speculative decoding over System One probabilities. <sub>(upstream description)</sub>
  <sub>`Project` · adhyaay-karnwal · `Py` · call site [`src/jevchat/client.py`](https://github.com/adhyaay-karnwal/jev-chat/blob/HEAD/src/jevchat/client.py), read 2026-09-22</sub>

- **[jev-cli (fiale-plus)](https://github.com/fiale-plus/jev-cli)** — Unofficial command-line client for Jev built for agents and scripts: it sends a state and a question file to System One, prints machine-readable answers with usage and estimated cost, runs JSONL batches, lints question files offline and applies an accept, review or deny policy to saved answers. <sub>(written by a model)</sub>
  <sub>`SDK` · fiale-plus · `TS` · call site [`src/commands/decide.ts`](https://github.com/fiale-plus/jev-cli/blob/HEAD/src/commands/decide.ts), read by a model 2026-12-26</sub>

- **[jev-cli (gmaxxxie)](https://github.com/gmaxxxie/jev-cli)** — Command-line client for Jev: it sends a state and your noul, choice or score questions to TypeSafe's API by default, or through OpenRouter or a local router, and prints the structured answers, with an extension that adds it to the pi coding agent. <sub>(written by a model)</sub>
  <sub>`SDK` · gmaxxxie · `Py` · call site [`bin/jev`](https://github.com/gmaxxxie/jev-cli/blob/HEAD/bin/jev), read by a model 2026-12-07</sub>

- **[jev-client](https://github.com/darup67/jev-client)** — A personal, dependency-free Jev client in Python and Node that never throws (no key, a timeout or an outage return nothing), pins Jev 1.14, logs every call, and puts a shared answer cache in front of Jev that re-asks a few percent of hits to measure how far a reused answer drifts. <sub>(written by a model)</sub>
  <sub>`SDK` · darup67 · `Py` · `noul` · call site [`jev.py`](https://github.com/darup67/jev-client/blob/HEAD/jev.py), read by a model 2026-11-26 · ⚠ `shadow mode`</sub>

- **[jev-connector](https://github.com/juanlentino/tribar-connector-for-typesafe-jev)** — WordPress connector for TypeSafe Jev: typed, confidence-scored answers your code can branch on. <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · juanlentino · `PHP` · call site [`includes/class-client.php`](https://github.com/juanlentino/tribar-connector-for-typesafe-jev/blob/HEAD/includes/class-client.php), read 2026-09-24</sub>

- **[jev-cyrillic-audit](https://github.com/tonysafonov/jev-cyrillic-audit)** — Does TypeSafe's Jev keep its accuracy and calibration on Russian? Independent RU vs EN audit (ECE, reliability diagrams, paired bootstrap) on parallel human-labelled data. <sub>(upstream description)</sub>
  <sub>`Benchmark` · ahtoooxa · `Py` · call site [`src/jev_cyrillic_audit/run.py`](https://github.com/tonysafonov/jev-cyrillic-audit/blob/HEAD/src/jev_cyrillic_audit/run.py), read 2026-09-24</sub>

- **[jev-decision-models-xai](https://github.com/j2launay/jev-decision-models-xai)** — Not Jev: code, data and results of a paper auditing seven open-weight Jev-style decision models served by Ollama, asked through their /v1/systemone endpoint: whether their confidence is calibrated, how much one question shifts another, how they resist prompt injection and what SHAP explains. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · j2launay · `Py` · `choice` · `score` · `noul` · cited file [`jev_xai/client.py`](https://github.com/j2launay/jev-decision-models-xai/blob/HEAD/jev_xai/client.py), read by a model 2026-12-24 · ⚠ `not Jev itself`</sub>

- **[jev-does-not-play-dice](https://github.com/KantaHayashiAI/jev-does-not-play-dice)** — Experiments on Jev’s probability calibration, uncertainty reporting, and forecast probability preservation. <sub>(upstream description)</sub>
  <sub>`Benchmark` · kantahayashiai · `JS` · call site [`src/run.mjs`](https://github.com/KantaHayashiAI/jev-does-not-play-dice/blob/HEAD/src/run.mjs), read 2026-09-24</sub>

- **[jev-driver](https://github.com/Shearerbeard/jev-driver)** — Typed Rust driver for Jev's System One API: derive macros turn a state struct, option sets, rubrics and yes/no statements into Rust types, and unknown option keys, unasked answers, missing criteria or unnormalised distributions come back as errors, not silent defaults. <sub>(written by a model)</sub>
  <sub>`SDK` · Shearerbeard · `Rs` · `choice` · `score` · `noul` · call site [`jev-driver/src/client.rs`](https://github.com/Shearerbeard/jev-driver/blob/HEAD/jev-driver/src/client.rs), read by a model 2026-11-30</sub>

- **[jev-fabric](https://github.com/fabric-runtime/jev-fabric)** — Process orchestrator for coding agents, written in Rust and built into one small executable: it owns each process, its deadline and bounded logs, and asks Jev a typed choice, noul or score question only when the agent tells it to, so the answer feeds a branch the agent already wrote. <sub>(written by a model)</sub>
  <sub>`Project` · fabric-runtime · `Rs` · `TS` · `Py` · `sh` · `choice` · `noul` · `score` · call site [`crates/jev-core/src/jev_client.rs`](https://github.com/fabric-runtime/jev-fabric/blob/HEAD/crates/jev-core/src/jev_client.rs), read by a model 2026-12-24</sub>

- **[Jev-Frame](https://github.com/chayan-bit/Jev-Frame)** — Python framework for typed Jev decision agents: you describe tools, judgments, candidate sets and completion contracts, and it compiles them into choice, noul and score questions for TypeSafe's API, tracks evidence with provenance and returns a typed result or an explicit unresolved outcome. <sub>(written by a model)</sub>
  <sub>`SDK` · chayan-bit · `Py` · `choice` · `noul` · `score` · call site [`src/jev_frame/provider.py`](https://github.com/chayan-bit/Jev-Frame/blob/HEAD/src/jev_frame/provider.py), read by a model 2026-12-07</sub>

- **[jev-go](https://github.com/guillemus/jev-go)** — Unofficial Go SDK for TypeSafe AI's Jev API <sub>(upstream description)</sub>
  <sub>`SDK` · guillemus · `Go` · call site [`jev.go`](https://github.com/guillemus/jev-go/blob/HEAD/jev.go), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-go](https://github.com/Gaurav-Gosain/jev-go)** — Go client for TypeSafe's System One API and its model Jev: typed judgments and calibrated probabilities instead of generated text <sub>(upstream description)</sub>
  <sub>`SDK` · gaurav-gosain · `Go` · call site [`client.go`](https://github.com/Gaurav-Gosain/jev-go/blob/HEAD/client.go), read 2026-09-24 · ⚠ `one commit`</sub>

- **[jev-go](https://github.com/stumble/jev-go)** — Community Go SDK for Jev's System One API: it sends noul, choice and score questions about a state to TypeSafe's API directly or through Vercel AI Gateway, with validation, retries and a jev command-line tool. <sub>(written by a model)</sub>
  <sub>`SDK` · stumble · `Go` · `noul` · `choice` · `score` · call site [`client.go`](https://github.com/stumble/jev-go/blob/HEAD/client.go), read by a model 2026-12-05</sub>

- **[jev-go-sdk](https://github.com/ajayk/jev-go-sdk)** — Dependency-free Go client for TypeSafe AI's System One API and the Jev model <sub>(upstream description)</sub>
  <sub>`SDK` · ajayk · `Go` · call site [`client.go`](https://github.com/ajayk/jev-go-sdk/blob/HEAD/client.go), read 2026-09-24</sub>

- **[jev-grug](https://github.com/mkotlikov/jev-grug)** — Helping JEV speak <3 <sub>(upstream description)</sub>
  <sub>`Project` · mkotlikov · `TS` · call site [`lib/jev.ts`](https://github.com/mkotlikov/jev-grug/blob/HEAD/lib/jev.ts), read 2026-09-22</sub>

- **[jev-java](https://github.com/Olti1947/jev-java)** — Idiomatic Java SDK for TypeSafe AI Jev System One decision engine <sub>(upstream description)</sub>
  <sub>`SDK` · olti1947 · `Java` · call site [`src/main/java/io/github/Olti1947/jev/JevClient.java`](https://github.com/Olti1947/jev-java/blob/HEAD/src/main/java/io/github/Olti1947/jev/JevClient.java), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-java](https://github.com/gudcks/jev-java)** — Unofficial Java SDK for TypeSafe Jev and Vercel AI Gateway, with Spring Boot and WebClient support <sub>(upstream description)</sub>
  <sub>`SDK` · gudcks0305 · `Java` · call site [`jev-cloudflare/src/main/java/io/github/gudcks0305/jev/cloudflare/CloudflareJevClient.java`](https://github.com/gudcks/jev-java/blob/HEAD/jev-cloudflare/src/main/java/io/github/gudcks0305/jev/cloudflare/CloudflareJevClient.java), read 2026-09-24</sub>

- **[jev-java (CMaintz)](https://github.com/CMaintz/jev-java)** — Small, dependency-free Java client for Jev: you send a piece of state and a set of typed questions and get back typed answers with calibrated confidence that your code can act on, with request validation and retries. <sub>(written by a model)</sub>
  <sub>`SDK` · CMaintz · `Java` · call site [`src/main/java/io/github/cmaintz/jev/ApiRequests.java`](https://github.com/CMaintz/jev-java/blob/HEAD/src/main/java/io/github/cmaintz/jev/ApiRequests.java), read by a model 2026-12-29</sub>

- **[jev-jp-address](https://github.com/smasato/jev-jp-address)** — Jev (TypeSafe) 性能評価プロジェクト — 日本郵便 KEN_ALL をマスタに、AI SDK 経由の Jev が住所のあいまい一致にどこまで使えるかを検証 <sub>(upstream description)</sub>
  <sub>`SDK` · smasato · `TS` · call site [`src/jev.ts`](https://github.com/smasato/jev-jp-address/blob/HEAD/src/jev.ts), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[jev-kit (keiffff)](https://github.com/keiffff/jev-kit)** — Application boundary around Jev built on the official TypeScript SDK: versioned decision contracts fix which context is sent and what each choice, noul or score question means, reject malformed answers and keep decisions stable enough to drive control flow. <sub>(written by a model)</sub>
  <sub>`SDK` · keiffff · `TS` · `choice` · `noul` · `score` · call site [`packages/decision-contract/src/index.ts`](https://github.com/keiffff/jev-kit/blob/HEAD/packages/decision-contract/src/index.ts), read by a model 2026-12-09</sub>

- **[jev-korean-benchmark](https://github.com/mahlernim/jev-korean-benchmark)** — Reproducible early-access evaluation of Jev on Korean understanding and medical text, with runtime and cost evidence <sub>(upstream description)</sub>
  <sub>`Benchmark` · mahlernim · `Py` · call site [`jevbench/medqa_run.py`](https://github.com/mahlernim/jev-korean-benchmark/blob/HEAD/jevbench/medqa_run.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here) · ⚠ `no licence`</sub>

- **[jev-lab](https://github.com/danielhirt/jev-lab)** — Experiments on TypeSafe Jev (System One decision model) via OpenRouter: repeatability, perturbation, and LLM baseline comparison <sub>(upstream description)</sub>
  <sub>`Benchmark` · danielhirt · `TS` · call site [`packages/codenames/src/judge.ts`](https://github.com/danielhirt/jev-lab/blob/HEAD/packages/codenames/src/judge.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-lab](https://github.com/llt22/jev-lab)** — Hands-on research lab for TypeSafe's Jev (System One model): reproducible benchmarks of Noul/Choice/Score primitives, confidence gating, fan-out latency, agent control — plus a living audit of the Jev ecosystem. <sub>(upstream description)</sub>
  <sub>`Benchmark` · llt22 · `Py` · call site [`experiments/json-render-jev/src/demo.tsx`](https://github.com/llt22/jev-lab/blob/HEAD/experiments/json-render-jev/src/demo.tsx), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-lab](https://github.com/Menny1337/jev-lab)** — TypeScript experiments, evaluations, and latency benchmarks for TypeSafe's Jev model <sub>(upstream description)</sub>
  <sub>`Benchmark` · menny1337 · `TS` · call site [`src/client.ts`](https://github.com/Menny1337/jev-lab/blob/HEAD/src/client.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-little-airways](https://github.com/lbotinelly/jev-little-airways)** — A show-and-tell capability study for Jev, TypeSafe's System One decision model. <sub>(upstream description)</sub>
  <sub>`Benchmark` · lbotinelly · `TS` · call site [`demo/js/jev-monitor.mjs`](https://github.com/lbotinelly/jev-little-airways/blob/HEAD/demo/js/jev-monitor.mjs), read 2026-09-22</sub>

- **[jev-mcp](https://github.com/arunav25/jev-mcp)** — Connect JEV to MCP clients and compare its judgments against general-purpose LLMs using shared datasets and measurable accuracy. <sub>(upstream description)</sub>
  <sub>`Plugin` · arunav25 · `JS` · call site [`eval/adapters/jev.js`](https://github.com/arunav25/jev-mcp/blob/HEAD/eval/adapters/jev.js), read 2026-09-24</sub>

- **[jev-mcp](https://github.com/BYK/jev-mcp)** — An eval-first MCP server for TypeSafe's Jev, a System One model that returns typed judgments (noul, choice, score) with probabilities instead of generated text. <sub>(upstream description)</sub>
  <sub>`Plugin` · byk · `TS` · call site [`src/typesafe.ts`](https://github.com/BYK/jev-mcp/blob/HEAD/src/typesafe.ts), read 2026-09-24</sub>

- **[jev-mcp](https://github.com/freepik-company/jev-mcp)** — MCP server for typed decisions with Jev / System One via OpenRouter or TypeSafe <sub>(upstream description)</sub>
  <sub>`Plugin` · freepik-company · `Go` · call site [`internal/config/config.go`](https://github.com/freepik-company/jev-mcp/blob/HEAD/internal/config/config.go), read 2026-09-24</sub>

- **[jev-mcp](https://github.com/rashedInt32/jev-mcp)** — MCP server exposing TypeSafe Jev as typed, calibrated judgment tools: classify, score, check, batched ask. Ships as a Claude Code plugin. <sub>(upstream description)</sub>
  <sub>`Plugin` · rashedint32 · `TS` · call site [`src/index.ts`](https://github.com/rashedInt32/jev-mcp/blob/HEAD/src/index.ts), read 2026-09-24</sub>

- **[jev-mcp](https://github.com/songokou1983/jev-mcp)** — Local MCP server, documented in Chinese, that gives Claude Code and Codex Jev as tools: classify (a choice), check (a noul), rate (a score), a batch judge that sends each item alone and a raw System One call, with a confidence gate, a session budget, a cache and a pinned jev-1.13.0. <sub>(written by a model)</sub>
  <sub>`Plugin` · songokou1983 · `Py` · `choice` · `noul` · `score` · call site [`src/jev_mcp/server.py`](https://github.com/songokou1983/jev-mcp/blob/HEAD/src/jev_mcp/server.py), read by a model 2026-11-19 · ⚠ `no licence`</sub>

- **[jev-mcp (Rust)](https://github.com/rgryta/jev-mcp)** — MCP server in Rust over streamable HTTP that lets an agent send one piece of content with several typed Jev questions in a single ask call and returns Jev's answers unchanged, so the agent can triage many items cheaply and read only the promising ones. <sub>(written by a model)</sub>
  <sub>`Integration` · rgryta · `Rs` · call site [`src/jev.rs`](https://github.com/rgryta/jev-mcp/blob/HEAD/src/jev.rs), read by a model 2026-12-22 · ⚠ `no licence`</sub>

- **[jev-msw](https://github.com/royalpinto007/jev-msw)** — Not Jev: contract-aware MSW handlers that answer the official TypeScript SDK's POST /v1/systemone in tests, so Jev-driven code can be tested with set choices, scores and nouls and no API calls, key, latency or credits. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · royalpinto007 · `TS` · cited file [`src/create-jev.ts`](https://github.com/royalpinto007/jev-msw/blob/HEAD/src/create-jev.ts), read by a model 2026-11-23 · ⚠ `not Jev itself`</sub>

- **[jev-no-enem](https://github.com/patryckalves/jev-no-enem)** — Reproducible benchmark evaluating TypeSafe AI's Jev (System One paradigm) on Brazil's ENEM 2025 standardized exam. Evaluates typed decision-making, domain-specific accuracy, and RLCD uncertainty calibration against open LLM baselines with an interactive GitHub Pages dashboard. <sub>(upstream description)</sub>
  <sub>`Benchmark` · patryckalves · `Py` · call site [`src/evaluate_jev.py`](https://github.com/patryckalves/jev-no-enem/blob/HEAD/src/evaluate_jev.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-php-sdk](https://github.com/mzainzulifqar/jev-php-sdk)** — PHP SDK for TypeSafe's Jev: send text and typed questions, get typed answers with calibrated confidence. PHP 8.1+, works with any PSR-18 client, Laravel 8–13. <sub>(upstream description)</sub>
  <sub>`SDK` · mzainzulifqar · `PHP` · call site [`src/Jev.php`](https://github.com/mzainzulifqar/jev-php-sdk/blob/HEAD/src/Jev.php), read 2026-09-24</sub>

- **[jev-playground](https://github.com/wustep/jev-playground)** — Can a System One model steer music? Jev picks the plan (enums only); code renders sheet, audio and MIDI. <sub>(upstream description)</sub>
  <sub>`Project` · wustep · `TS` · call site [`src/planner/jev/systemOne.ts`](https://github.com/wustep/jev-playground/blob/HEAD/src/planner/jev/systemOne.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-playground (exponen-agi)](https://github.com/exponen-agi/jev-playground)** — Sixteen cookbooks and sixteen simulations that show where Jev can replace a step in an agent or a workflow, each asking it choices, nouls and scores through the official Python SDK, with notes on what each answer drives. <sub>(written by a model)</sub>
  <sub>`Tutorial` · exponen-agi · `Py` · `choice` · `noul` · `score` · call site [`cookbooks/_shared/clients.py`](https://github.com/exponen-agi/jev-playground/blob/HEAD/cookbooks/_shared/clients.py), read by a model 2026-11-22</sub>

- **[jev-research](https://github.com/sherajdev/jev-research)** — Practical guide to using TypeSafe Jev with Herdr and Claude, Codex, Hermes, and browser agents. <sub>(upstream description)</sub>
  <sub>`Tutorial` · sherajdev · `TS` · call site [`jev-router.ts`](https://github.com/sherajdev/jev-research/blob/HEAD/jev-router.ts), read 2026-09-24</sub>

- **[jev-routing-experiment](https://github.com/TokenTrim/jev-routing-experiment)** — Benchmarking TypeSafe's Jev decision model as a cost-efficient LLM router on RouterArena <sub>(upstream description)</sub>
  <sub>`Benchmark` · tokentrim · `Py` · call site [`jev_router/jev.py`](https://github.com/TokenTrim/jev-routing-experiment/blob/HEAD/jev_router/jev.py), read 2026-09-22</sub>

- **[jev-rs](https://github.com/abeldzan/jev-rs)** — Async-first Rust SDK for the TypeSafe AI API <sub>(upstream description)</sub>
  <sub>`SDK` · abeldzan · `Rs` · call site [`src/response.rs`](https://github.com/abeldzan/jev-rs/blob/HEAD/src/response.rs), read 2026-09-24</sub>

- **[jev-samples](https://github.com/aarora79/jev-samples)** — Runnable Jev samples, each keeping its questions and weights in a questions.yml: a README check, an AGENTS.md readiness score with seventeen questions, pull request and issue triage, and a MovieLens next-watch ranker that ranks by one choice's probabilities, measured against baselines. <sub>(written by a model)</sub>
  <sub>`Tutorial` · aarora79 · `Py` · `Go` · `choice` · `score` · `noul` · call site [`samples/agents-md-readiness/agents_md_readiness.py`](https://github.com/aarora79/jev-samples/blob/HEAD/samples/agents-md-readiness/agents_md_readiness.py), read by a model 2026-11-22 · ⚠ `no licence`</sub>

- **[jev-sdk-go](https://github.com/HomayoonAlimohammadi/jev-sdk-go)** — Zero-dependency Go client for TypeSafe's Jev: you name each question about a piece of content and the answers come back under those names with the probabilities behind them; it works against TypeSafe directly or through OpenRouter. <sub>(written by a model)</sub>
  <sub>`SDK` · HomayoonAlimohammadi · `Go` · call site [`client.go`](https://github.com/HomayoonAlimohammadi/jev-sdk-go/blob/HEAD/client.go), read by a model 2026-12-26</sub>

- **[jev-sdk-java](https://github.com/luigivis/jev-sdk-java)** — Type-safe Java 21 client for the TypeSafe AI Jev (System One) decision API <sub>(upstream description)</sub>
  <sub>`SDK` · luigivis · `Java` · call site [`src/main/java/com/luigivismara/jev/JevClient.java`](https://github.com/luigivis/jev-sdk-java/blob/HEAD/src/main/java/com/luigivismara/jev/JevClient.java), read 2026-09-22</sub>

- **[jev-sim](https://github.com/dashbi1/jev-sim)** — Jev-compatible /v1/systemone server reading typed decisions from LLM logits, benchmarked against TypeSafe's Jev on the same items via JevBench <sub>(upstream description)</sub>
  <sub>`Benchmark` · dashbi1 · `Py` · call site [`jev_sim/cli.py`](https://github.com/dashbi1/jev-sim/blob/HEAD/jev_sim/cli.py), read 2026-09-22</sub>

- **[jev-skills](https://github.com/laguagu/jev-skills)** — Practical agent skills and examples for building with Jev. API setup, routing, ranking, and evidence checks. <sub>(upstream description)</sub>
  <sub>`Plugin` · laguagu · `JS` · call site [`examples/decisions/run.mjs`](https://github.com/laguagu/jev-skills/blob/HEAD/examples/decisions/run.mjs), read 2026-09-24</sub>

- **[jev-state](https://github.com/suranjaychandra/jev-state)** — TypeScript library that turns raw app and game state into state Jev reads well, banding numbers, counting and pruning in code because Jev reads numbers as text, and a benchmark that asks Jev the same choice question about raw and projected state. <sub>(written by a model)</sub>
  <sub>`SDK` · suranjaychandra · `TS` · `choice` · call site [`bench/run.ts`](https://github.com/suranjaychandra/jev-state/blob/HEAD/bench/run.ts), read by a model 2026-12-09</sub>

- **[jev-symfony-bundle](https://github.com/vbcherepanov/jev-symfony-bundle)** — Unofficial Symfony bundle for TypeSafe AI's Jev: typed client, validator constraints, Messenger, Workflow guards and profiler panel <sub>(upstream description)</sub>
  <sub>`SDK` · vbcherepanov · `PHP` · call site [`src/Client/JevClientInterface.php`](https://github.com/vbcherepanov/jev-symfony-bundle/blob/HEAD/src/Client/JevClientInterface.php), read 2026-09-24</sub>

- **[jev-x-kit](https://github.com/Kadihx/jev-x-kit)** — Offline $0 decision layer for coding agents: Choice/Score/Noul primitives, BELKI confidence gatekeeper, ultra-planning, red-teaming, research and RLVR self-improvement -- as an MCP server + CLI + Claude Code skill. <sub>(upstream description)</sub>
  <sub>`Project` · kadihx · `TS` · call site [`src/core/providers/typesafe-native.ts`](https://github.com/Kadihx/jev-x-kit/blob/HEAD/src/core/providers/typesafe-native.ts), read 2026-09-24</sub>

- **[jev-xray](https://github.com/aishwary-dongre/jev-xray)** — Python library for decision forensics: it ablates parts of the state, asks Jev the identical question again and measures how far the answer moved, so a user can see which segments drove a choice, score or yes/no answer and whether their effects add up. <sub>(written by a model)</sub>
  <sub>`SDK` · aishwary-dongre · `Py` · call site [`src/jev_xray/transport/http.py`](https://github.com/aishwary-dongre/jev-xray/blob/HEAD/src/jev_xray/transport/http.py), read by a model 2026-12-30</sub>

- **[Jev.Net](https://github.com/brightshore/jev-net)** — Unofficial .NET client for Jev with one dependency, ported from TypeSafe's Python SDK 0.7.4: typed noul, choice and score questions sent to /v1/systemone, with retries, timeouts and extra headers per call. <sub>(written by a model)</sub>
  <sub>`SDK` · brightshore · `C#` · `noul` · `choice` · `score` · call site [`src/Jev.Net/TypeSafeClient.cs`](https://github.com/brightshore/jev-net/blob/HEAD/src/Jev.Net/TypeSafeClient.cs), read by a model 2026-11-17</sub>

- **[jev4mellea](https://github.com/SoundBlaster/Jev4Mellea)** — Jev adapter for Mellea <sub>(upstream description)</sub>
  <sub>`Integration` · soundblaster · `Py` · call site [`src/mellea_jev/providers/typesafe.py`](https://github.com/SoundBlaster/Jev4Mellea/blob/HEAD/src/mellea_jev/providers/typesafe.py), read 2026-09-22</sub>

- **[jev4s](https://github.com/maxtrezzi/jev4s)** — Unofficial Scala client for Jev, for Scala 3 and 2.13: questions and answers are typed (a named tuple of Choice, Noul, Score and Box questions, enums derived as options and levels), so a wrong name or type is a compile error, and the 2.13 build asks Jev about each row of a Spark 4 Dataset. <sub>(written by a model)</sub>
  <sub>`SDK` · maxtrezzi · `Scala` · `choice` · `noul` · `score` · call site [`scala3/src/main/scala/io/github/maxtrezzi/jev4s/JdkTransport.scala`](https://github.com/maxtrezzi/jev4s/blob/HEAD/scala3/src/main/scala/io/github/maxtrezzi/jev4s/JdkTransport.scala), read by a model 2026-11-26</sub>

- **[jev_jsonschema](https://github.com/Kiln-AI/jev_jsonschema)** — Run a JSON Schema through TypeSafe's Jev API, and get JSON back. <sub>(upstream description)</sub>
  <sub>`Project` · kiln-ai · `Py` · call site [`src/jev_jsonschema/client.py`](https://github.com/Kiln-AI/jev_jsonschema/blob/HEAD/src/jev_jsonschema/client.py), read 2026-09-22</sub>

- **[JevApi](https://github.com/jawzod3th/jevapi)** — .NET tooling for Jev's System One API: an AOT-safe client with typed noul, choice and score answers, a fluent request builder, retries on rate limits and overload, and dependency injection, plus an MCP server that exposes evaluate, batch evaluate and question checks to agents. <sub>(written by a model)</sub>
  <sub>`SDK` · jawzod3th · `C#` · `noul` · `choice` · `score` · call site [`TypeSafe.Client/TypeSafeClient.cs`](https://github.com/jawzod3th/jevapi/blob/HEAD/TypeSafe.Client/TypeSafeClient.cs), read by a model 2026-12-01</sub>

- **[JevBench](https://github.com/Leanmcp/jevbench)** — Open framework and paper for benchmarking typed decision models: datasets in six clusters (science, tool calling, business, selection, ranking, judging) asked as choice, noul and score questions of 17 models, Jev among them, with one index per model and the data on Hugging Face. <sub>(written by a model)</sub>
  <sub>`Benchmark` · Leanmcp · `Py` · `choice` · `noul` · `score` · call site [`jev_bench/workspace/common.py`](https://github.com/Leanmcp/jevbench/blob/HEAD/jev_bench/workspace/common.py), read by a model 2026-11-15</sub>

- **[jevclient](https://github.com/AboveColin/jevclient)** — Async Python client for TypeSafe Jev. Typed questions in, probabilities and choices out, no prose to parse. <sub>(upstream description)</sub>
  <sub>`SDK` · abovecolin · `Py` · call site [`jevclient/const.py`](https://github.com/AboveColin/jevclient/blob/HEAD/jevclient/const.py), read 2026-09-22</sub>

- **[jevcompat](https://github.com/mandu5/jevcompat)** — Conformance kit for servers that copy Jev's POST /v1/systemone: a spec of 48 requirements, a test runner that scores a server against it, a recording proxy and a mock server. It does not test TypeSafe's own API, whose terms forbid security testing, so its results cover open servers only. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · mandu5 · `Py` · cited file [`src/jevcompat/client.py`](https://github.com/mandu5/jevcompat/blob/HEAD/src/jevcompat/client.py), read by a model 2026-11-14 · ⚠ `not Jev itself`</sub>

- **[jevgo](https://github.com/fgn/jevgo)** — Go client for TypeSafe AI's System One API (Jev), with optional Langfuse instrumentation <sub>(upstream description)</sub>
  <sub>`SDK` · fgn · `Go` · call site [`client.go`](https://github.com/fgn/jevgo/blob/HEAD/client.go), read 2026-09-22</sub>

- **[jevgo](https://github.com/devbackend/jevgo)** — Unofficial Go client for the TypeSafe AI System One API (Jev) — typed questions in, calibrated answers out. <sub>(upstream description)</sub>
  <sub>`SDK` · devbackend · `Go` · call site [`client.go`](https://github.com/devbackend/jevgo/blob/HEAD/client.go), read 2026-09-24 · ⚠ `one commit`</sub>

- **[Jevify](https://github.com/uspraveen/jevify)** — Turns an open Hugging Face model into a Jev-style decision model with a one-pass readout and an optional fine-tune, serves Jev's POST /v1/systemone shape so the official SDK works unchanged, and publishes jev-bench, a calibration benchmark that also scores hosted Jev. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · uspraveen · `Py` · cited file [`jevify/server.py`](https://github.com/uspraveen/jevify/blob/HEAD/jevify/server.py), read by a model 2026-11-10 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[jevlang](https://github.com/sumanmichael/jevlang)** — The simplest way to write decision workflows in Python. Python with a smart if. <sub>(upstream description)</sub>
  <sub>`SDK` · sumanmichael · `Py` · call site [`jevlang/backend.py`](https://github.com/sumanmichael/jevlang/blob/HEAD/jevlang/backend.py), read 2026-09-24 · ⚠ `one commit`</sub>

- **[Jevlin](https://github.com/copyleftdev/jevlin)** — Typed Zig SDK for Jev: you declare yes/no, choice and score questions in one request and get probabilities and Zig enums back, so a choice answer is a value of your own enum type. Experimental and independent of TypeSafe. <sub>(written by a model)</sub>
  <sub>`SDK` · copyleftdev · call site [`src/http.zig`](https://github.com/copyleftdev/jevlin/blob/HEAD/src/http.zig), read by a model 2026-12-15</sub>

- **[jevoss](https://github.com/mertkayacs/jevoss)** — Evaluation toolkit for any server that speaks Jev's /v1/systemone: 16 suites of choice, noul and score cases, five probes, a calibration report and a side-by-side compare. Its endpoint defaults to localhost, and the FAQ says to point --endpoint at hosted Jev with your own key. <sub>(written by a model)</sub>
  <sub>`Benchmark` · mertkayacs · `Py` · `choice` · `noul` · `score` · call site [`src/jevoss/runner.py`](https://github.com/mertkayacs/jevoss/blob/HEAD/src/jevoss/runner.py), read by a model 2026-11-14 · ⚠ `vendor numbers`</sub>

- **[JevOut](https://github.com/xzx34/JevOut)** — Research on whether decision models can tell useful context from a distraction: short, natural-looking additions that keep the task and the right answer can flip a correct decision to a chosen wrong one. It reports a 61.4% targeted flip rate on Jev over seven datasets, higher on three open systems. <sub>(written by a model)</sub>
  <sub>`Benchmark` · xzx34 · `Py` · `choice` · `noul` · call site [`context_optimization/targets.py`](https://github.com/xzx34/JevOut/blob/HEAD/context_optimization/targets.py), read by a model 2026-11-23</sub>

- **[JevPolicy](https://github.com/Sanoy24/jevpolicy)** — TypeScript decision runtime that turns Jev's judgments through Vercel AI Gateway into versioned, replayable application decisions: the app supplies state and facts, Jev answers typed questions, and a deterministic policy decides. <sub>(written by a model)</sub>
  <sub>`SDK` · Sanoy24 · `TS` · `noul` · `choice` · `score` · call site [`src/providers/vercel-jev/adapter.ts`](https://github.com/Sanoy24/jevpolicy/blob/HEAD/src/providers/vercel-jev/adapter.ts), read by a model 2026-12-08</sub>

- **[jevsbistro](https://github.com/andrewsilber/JevsBistro)** — 3D restaurant service simulator for benchmarking low-latency decision models <sub>(upstream description)</sub>
  <sub>`Benchmark` · andrewsilber · `TS` · call site [`src/jev/protocol.ts`](https://github.com/andrewsilber/JevsBistro/blob/HEAD/src/jev/protocol.ts), read 2026-09-22</sub>

- **[jevseek](https://github.com/blingdivinity/jevseek)** — DeepSeek proposes the next token, TypeSafe's Jev chooses it: a decision model used as a sampler <sub>(upstream description)</sub>
  <sub>`Project` · blingdivinity · `Py` · call site [`src/jevseek/jev.py`](https://github.com/blingdivinity/jevseek/blob/HEAD/src/jevseek/jev.py), read 2026-09-24</sub>

- **[jevtok](https://github.com/LabGuy94/jevtok)** — Exact token counting and request-cost prediction for TypeSafe's Jev (tiktoken-style) <sub>(upstream description)</sub>
  <sub>`Project` · labguy94 · `Py` · call site [`src/jevtok/cli.py`](https://github.com/LabGuy94/jevtok/blob/HEAD/src/jevtok/cli.py), read 2026-09-22</sub>

- **[JRK.JevRunner](https://github.com/jeppevammenkristensen/jev-runner)** — .NET client for Jev and the TypeSafe System One API: you submit application state and named questions built with typed builders and read typed responses; source generators and an imaging package add generated queries and image input. <sub>(written by a model)</sub>
  <sub>`SDK` · jeppevammenkristensen · `C#` · call site [`JRK.JevRunner/JevEndpoints.cs`](https://github.com/jeppevammenkristensen/jev-runner/blob/HEAD/JRK.JevRunner/JevEndpoints.cs), read by a model 2026-12-27</sub>

- **[judgment](https://github.com/chussenot/judgment)** — Rust crate and jud command line for typed judgments: a decision is written as a file of questions and thresholds, Jev answers it (noul, choice or score, images included), each answer can only be read as the type asked, and recorded answers let the decision be tested and tuned with no key. <sub>(written by a model)</sub>
  <sub>`SDK` · chussenot · `Rs` · `noul` · `choice` · `score` · call site [`src/client.rs`](https://github.com/chussenot/judgment/blob/HEAD/src/client.rs), read by a model 2026-11-25</sub>

- **[Kkdev92.Jev](https://github.com/kkdev92/jev-dotnet)** — Unofficial .NET 10 SDK for Jev: you declare your questions once as a typed decision plan, the SDK validates and encodes them once and reuses the bytes on every call, and answers come back through typed handles only after the response has been checked against the contract. <sub>(written by a model)</sub>
  <sub>`SDK` · kkdev92 · `C#` · call site [`src/Kkdev92.Jev/Generated/JevContract.g.cs`](https://github.com/kkdev92/jev-dotnet/blob/HEAD/src/Kkdev92.Jev/Generated/JevContract.g.cs), read by a model 2026-12-27</sub>

- **[KLibJev](https://github.com/BoD/klibjev)** — Kotlin Multiplatform client for Jev: evaluate text or structured data with noul, choice and score questions and get typed answers with probabilities; since 1.1.0 it also sends images and Box questions. Published on Maven Central. <sub>(written by a model)</sub>
  <sub>`SDK` · BoD · `Kt` · `noul` · `choice` · `score` · call site [`library/src/commonMain/kotlin/org/jraf/klibjev/client/JevClient.kt`](https://github.com/BoD/klibjev/blob/HEAD/library/src/commonMain/kotlin/org/jraf/klibjev/client/JevClient.kt), read by a model 2026-11-23</sub>

- **[kneejerk](https://github.com/moudrkat/kneejerk)** — C library that runs Jev-like decision models from GGUF on the device, using llama.cpp's code with the server cut away: it takes the same System One JSON request llama-server's /v1/systemone takes and returns typed answers, with a CLI and a Capacitor plugin for apps. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · moudrkat · `C` · cited file [`include/systemone.h`](https://github.com/moudrkat/kneejerk/blob/HEAD/include/systemone.h), read by a model 2026-11-30 · ⚠ `not Jev itself`</sub>

- **[kunobi-jev](https://github.com/kunobi-ninja/kunobi-decision)** — Rust client for the TypeSafe System One API (Jev) <sub>(upstream description)</sub>
  <sub>`SDK` · kunobi-ninja · `Rs` · call site [`src/client/mod.rs`](https://github.com/kunobi-ninja/kunobi-decision/blob/HEAD/src/client/mod.rs), read 2026-09-22</sub>

- **[Laravel TypeSafe Jev](https://github.com/Butochnikov/laravel-typesafe-jev)** — Unofficial Laravel integration for a community TypeSafe PHP SDK: package discovery, configuration, a facade and a recording fake for tests around the SDK's client, which sends noul, choice and score questions to Jev on TypeSafe's API. <sub>(written by a model)</sub>
  <sub>`Integration` · Butochnikov · `PHP` · `noul` · `choice` · `score` · call site [`config/jev.php`](https://github.com/Butochnikov/laravel-typesafe-jev/blob/HEAD/config/jev.php), read by a model 2026-12-06 · ⚠ `one commit`</sub>

- **[laya-java](https://github.com/apscot/laya-java)** — Not Jev: runs Laya's open typed-decision models inside the JVM, with no Python or GPU, behind a JDK HTTP server that answers Jev's POST /v1/systemone and an OpenAI-style /v1/decisions, plus a small Java client and a Gradle plugin. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · apscot · `Java` · cited file [`laya-api/src/main/java/io/github/apscot/laya/api/LayaHttpServer.java`](https://github.com/apscot/laya-java/blob/HEAD/laya-api/src/main/java/io/github/apscot/laya/api/LayaHttpServer.java), read by a model 2026-11-19 · ⚠ `not Jev itself`</sub>

- **[Light Decision MCP](https://github.com/light-cheng/Light-Decision-MCP)** — Vendor-agnostic MCP server and Magpie plugin for System One decision models: the agent sends typed questions through a local Magpie gateway or straight to TypeSafe Jev, Google, Perplexity, OpenAI or a local server, and gets normalized answers back. <sub>(written by a model)</sub>
  <sub>`Integration` · light-cheng · `JS` · call site [`src/backends/systemone.mjs`](https://github.com/light-cheng/Light-Decision-MCP/blob/HEAD/src/backends/systemone.mjs), read by a model 2026-12-21</sub>

- **[LLM Router](https://github.com/autremachine/bosco)** — OpenAI-compatible load balancer for LLM and embedding servers spread over a LAN (llama.cpp, Ollama, vLLM, LM Studio) with an admin console; it added a POST /v1/systemone route that forwards Jev-shaped requests to whichever machine serves the requested local decision model. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · autremachine · `Py` · cited file [`llm_router/api.py`](https://github.com/autremachine/bosco/blob/HEAD/llm_router/api.py), read by a model 2026-12-03 · ⚠ `not Jev itself`</sub>

- **[mcps: TypeSafe server](https://github.com/foreverworks/mcps)** — MCP server, part of a collection for a company's everyday work, that lets an AI assistant ask Jev typed choice, score and yes/no questions over a state through TypeSafe's API, with plugins for Claude Code, Cursor and other clients. <sub>(written by a model)</sub>
  <sub>`Integration` · foreverworks · `TS` · call site [`servers/typesafe/src/infra/typesafeApi.ts`](https://github.com/foreverworks/mcps/blob/HEAD/servers/typesafe/src/infra/typesafeApi.ts), read by a model 2026-12-18</sub>

- **[metajev](https://github.com/YYTbit/metajev)** — Library that keeps decision-model answers apart from what you do about them: it records each probability distribution under a key built from the state, question and model, and thresholds, review bands, routing and spend limits live in a separate policy that reads the record. <sub>(written by a model)</sub>
  <sub>`SDK` · YYTbit · `Py` · call site [`src/metajev/providers/typesafe.py`](https://github.com/YYTbit/metajev/blob/HEAD/src/metajev/providers/typesafe.py), read by a model 2026-12-21</sub>

- **[Minos.NET](https://github.com/MarcelRoozekrans/Minos.NET)** — Unofficial .NET client for Jev's /v1/systemone. You declare noul, choice and score questions as a C# type and a source generator writes the request and the answer parsing at compile time, so it runs under Native AOT; an IDecisionClient sends it to TypeSafe or through OpenRouter. <sub>(written by a model)</sub>
  <sub>`SDK` · MarcelRoozekrans · `C#` · `noul` · `choice` · `score` · call site [`src/Minos.NET.SystemOne/SystemOneDecisionClient.cs`](https://github.com/MarcelRoozekrans/Minos.NET/blob/HEAD/src/Minos.NET.SystemOne/SystemOneDecisionClient.cs), read by a model 2026-11-17</sub>

- **[n8n-nodes-jev](https://github.com/vibe-with-me-tools/n8n-nodes-jev)** — Helper n8n community node for Jev by TypeSafe. Classify, route, and score text with questions you define, and get a probability for every answer so unsure items can go to review. <sub>(upstream description)</sub>
  <sub>`Plugin` · vibe-with-me-tools · `TS` · call site [`nodes/Jev/shared/descriptions.ts`](https://github.com/vibe-with-me-tools/n8n-nodes-jev/blob/HEAD/nodes/Jev/shared/descriptions.ts), read 2026-09-24</sub>

- **[new-api-plugin-typesafe](https://github.com/FFatTiger/new-api-plugin-typesafe)** — TypeSafe AI System One (Jev) task plugin for QuantumNous/new-api — native /v1/systemone, synchronous evaluation, token billing <sub>(upstream description)</sub>
  <sub>`Plugin` · ffattiger · `JS` · call site [`plugins/tasks/typesafe/1.1.0/plugin.js`](https://github.com/FFatTiger/new-api-plugin-typesafe/blob/HEAD/plugins/tasks/typesafe/1.1.0/plugin.js), read 2026-09-22</sub>

- **[node-decision-model](https://github.com/fraserxu/node-decision-model)** — Decision-model interface for Node.js: one client sends typed questions about a state to a provider behind it, by default Jev through OpenRouter, or TypeSafe's native API, and returns calibrated answers, with a command-line tool. <sub>(written by a model)</sub>
  <sub>`SDK` · fraserxu · `TS` · call site [`src/providers/open-router.ts`](https://github.com/fraserxu/node-decision-model/blob/HEAD/src/providers/open-router.ts), read by a model 2026-12-09</sub>

- **[nu_plugin_jev](https://github.com/gleb-chipiga/nu_plugin_jev)** — Nushell plugin for Jev: jev ask sends several named questions about one state in one request, jev annotate asks them for every table row with bounded streaming, and constructors build noul, choice and score questions as ordinary Nu records, with a dry run that needs no key. <sub>(written by a model)</sub>
  <sub>`SDK` · gleb-chipiga · `Rs` · `noul` · `choice` · `score` · call site [`src/api/client.rs`](https://github.com/gleb-chipiga/nu_plugin_jev/blob/HEAD/src/api/client.rs), read by a model 2026-11-22</sub>

- **[OpenJev](https://github.com/lookski/openjev)** — Turns a local LLM into a Jev-style decision engine by masked-logit softmax over the answer tokens, behind the same system_one call and a local POST /v1/systemone server; the same interface can point at an OpenAI-compatible API or at TypeSafe's hosted Jev. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · lookski · `Py` · cited file [`openjev/server.py`](https://github.com/lookski/openjev/blob/HEAD/openjev/server.py), read by a model 2026-11-10 · ⚠ `not Jev itself`</sub>

- **[OpenJev](https://github.com/xingwudao/OpenJev)** — OpenJev: an independent Jev-inspired System One decision API based on TypeSafe.ai concepts. Choice, score and noul primitives, local mock server, Python and TypeScript SDKs. Real inference planned; not affiliated with TypeSafe AI. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · xingwudao · `Py` · cited file [`sdk/python/openjev/__init__.py`](https://github.com/xingwudao/OpenJev/blob/HEAD/sdk/python/openjev/__init__.py), read 2026-09-24 · ⚠ `not Jev itself` `no licence`</sub>

- **[origin-civilization](https://github.com/JacquesGariepy/ORIGIN-CIVILIZATION)** — AI life-and-civilization simulation: TypeSafe Jev makes every decision (typed, probabilistic, auditable); LLMs plan — OpenAI-compatible APIs, local models (Ollama, LM Studio), Claude Code, Codex. <sub>(upstream description)</sub>
  <sub>`Benchmark` · jacquesgariepy · `TS` · call site [`legacy/source/providers.js`](https://github.com/JacquesGariepy/ORIGIN-CIVILIZATION/blob/HEAD/legacy/source/providers.js), read 2026-09-22</sub>

- **[pi-classifier](https://github.com/abhishek944/astack/tree/main/packages/pi-classifier)** — Pi extension for typed, probabilistic decisions: its classify tool sends choice, score and yes-or-no questions to one configured decision route, with optional fallback and comparisons; TypeSafe's Jev is one built-in provider beside Microsoft, OpenAI, Perplexity, Sarvam, Liquid and Cloudflare. <sub>(written by a model)</sub>
  <sub>`Plugin` · abhishek944 · `TS` · call site [`packages/pi-classifier/src/config.ts`](https://github.com/abhishek944/astack/blob/HEAD/packages/pi-classifier/src/config.ts), read by a model 2026-12-24 · ⚠ `no licence`</sub>

- **[PlayJev (MoeclubM)](https://github.com/MoeclubM/PlayJev)** — Visual IDE for Jev requests: compose state and typed questions with image assets, preview and validate the request JSON, send it through a same-origin proxy, and read the answers as visual cards. An LLM can draft a whole request from one sentence. <sub>(written by a model)</sub>
  <sub>`Project` · MoeclubM · `JS` · call site [`server/proxy.mjs`](https://github.com/MoeclubM/PlayJev/blob/HEAD/server/proxy.mjs), read by a model 2026-12-11</sub>

- **[protoc-gen-jev](https://github.com/bufbuild/protoc-gen-jev)** — Protobuf plugin that turns decisions defined in .proto files into typed Jev clients for Go, TypeScript and Python: bool fields become nouls, numeric fields scores on a rubric, and enums, strings or routing oneofs choices, with thresholds set in schema options. <sub>(written by a model)</sub>
  <sub>`SDK` · bufbuild · `Go` · `TS` · `Py` · `choice` · `noul` · `score` · call site [`pkg/jev/client.go`](https://github.com/bufbuild/protoc-gen-jev/blob/HEAD/pkg/jev/client.go), read by a model 2026-11-16</sub>

- **[Reading Jev](https://github.com/kuhung/understanding-jev)** — Bilingual deep dive on Jev's latency, calibration and limits from more than 10,000 API probes, with a local reproduction and production advice; its live demo asks Jev, through OpenRouter's decisions API, a noul, a choice and a score question about the text you enter. <sub>(written by a model)</sub>
  <sub>`Article` · kuhung · `JS` · `noul` · `choice` · `score` · call site [`api/decide.js`](https://github.com/kuhung/understanding-jev/blob/HEAD/api/decide.js), read by a model 2026-12-05 · ⚠ `no licence`</sub>

- **[ReflexBench](https://github.com/brida-ai/reflexbench)** — Open benchmark for System One decision engines that sends the same typed choice, score and noul requests to Jev and six open models on a frozen 111-case hard set, reporting accuracy, calibration, option-order stability and latency separately; Jev leads raw accuracy at 73%. <sub>(written by a model)</sub>
  <sub>`Benchmark` · brida-ai · `Py` · `choice` · `score` · `noul` · call site [`reflexbench/systemone_http.py`](https://github.com/brida-ai/reflexbench/blob/HEAD/reflexbench/systemone_http.py), read by a model 2026-11-10 · ⚠ `vendor numbers`</sub>

- **[rlcd-gateway](https://github.com/JimmyWesley/rlcd-gateway)** — Self-hosted Go gateway for coding agents and SDK apps with routing, context pruning and a dashboard, plus a drop-in proxy for /v1/systemone that forwards each request unchanged to Jev or open-rlcd, logs every decision, scores outcomes (accuracy, ECE) and can mirror traffic to Jev. <sub>(written by a model)</sub>
  <sub>`Project` · JimmyWesley · `Go` · call site [`gateway/internal/decisions/proxy.go`](https://github.com/JimmyWesley/rlcd-gateway/blob/HEAD/gateway/internal/decisions/proxy.go), read by a model 2026-11-14</sub>

- **[Rone](https://github.com/oteissonniere/rone)** — Not Jev: a Rust CLI, MCP server and local web console that turns saved presets into Jev-shaped requests (a state with typed choice, score and noul questions) and prints the answers; it targets a local Laya server by default, and Jev, Clef or any compatible endpoint is a profile the user adds. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · oteissonniere · `Rs` · cited file [`src/lib.rs`](https://github.com/oteissonniere/rone/blob/HEAD/src/lib.rs), read by a model 2026-12-24 · ⚠ `not Jev itself`</sub>

- **[Ru-Jev](https://github.com/beskvladimir-create/ru-jev)** — Open Russian-first typed-decision model on a 307M mmBERT encoder that runs on CPU, with its training, evaluation and serving code: the server takes Jev's POST /v1/systemone request with noul, choice and score questions and answers locally, so the text never leaves the host. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · beskvladimir-create · `Py` · cited file [`serve/app.py`](https://github.com/beskvladimir-create/ru-jev/blob/HEAD/serve/app.py), read by a model 2026-12-02 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[rust-sysone](https://github.com/zcoder-run/rust-sysone)** — System One TypeSafe AI Rust Client (unofficial) <sub>(upstream description)</sub>
  <sub>`Project` · zcoder-run · `Rs` · call site [`src/adapter/adapter_kind.rs`](https://github.com/zcoder-run/rust-sysone/blob/HEAD/src/adapter/adapter_kind.rs), read by a model 2026-11-05</sub>

- **[S1-Core](https://github.com/acbcore-labs/s1-core)** — Python harness for System One decision models such as Jev: it wraps a backend (a hosted /v1/systemone API, local MLX or ONNX decoders, llama.cpp logit extractors) in a deterministic control loop with fail-closed calibration gates. <sub>(written by a model)</sub>
  <sub>`SDK` · acbcore-labs · `Py` · call site [`src/s1core/backends/typesafe.py`](https://github.com/acbcore-labs/s1-core/blob/HEAD/src/s1core/backends/typesafe.py), read by a model 2026-12-14</sub>

- **[s1_ruby](https://github.com/innocentdiaz/s1_ruby)** — Makes S1-model 'measurement' (and the collapse that follows it) a Ruby primitive. <sub>(upstream description)</sub>
  <sub>`SDK` · innocentdiaz · `Rb` · call site [`lib/s1/providers/typesafe.rb`](https://github.com/innocentdiaz/s1_ruby/blob/HEAD/lib/s1/providers/typesafe.rb), read 2026-09-24 · ⚠ `one commit`</sub>

- **[s1flow](https://github.com/gotalab/s1flow)** — Toolkit that measures on your own labeled cases how much work each decision model, such as Jev, Clef, d1 or OpenAI's Decisions API, can take over at the accuracy you need, then runs the chosen setup in your app. <sub>(written by a model)</sub>
  <sub>`SDK` · gotalab · `Py` · call site [`src/s1flow/client/providers/typesafe.py`](https://github.com/gotalab/s1flow/blob/HEAD/src/s1flow/client/providers/typesafe.py), read by a model 2026-12-23</sub>

- **[Sapho](https://github.com/agent-ix/sapho)** — Rust library and CLI for compound decisions: it splits a decision into simple noul, choice and score questions, asks a System One model such as Jev each one, and combines the answers with rules you write, recording every value; layered setups escalate unsure answers to a larger model. <sub>(written by a model)</sub>
  <sub>`SDK` · agent-ix · `Rs` · `noul` · `choice` · `score` · call site [`crates/sapho-jev/src/lib.rs`](https://github.com/agent-ix/sapho/blob/HEAD/crates/sapho-jev/src/lib.rs), read by a model 2026-12-06</sub>

- **[sqlite3-jev](https://github.com/mattn/sqlite3-jev)** — SQLite extension that calls TypeSafe Jev (or tensai serve) from SQL <sub>(upstream description)</sub>
  <sub>`Plugin` · mattn · `C` · call site [`jev.c`](https://github.com/mattn/sqlite3-jev/blob/HEAD/jev.c), read 2026-09-24 · ⚠ `one commit`</sub>

- **[sysone-bench](https://github.com/instax-dutta/sysone-bench)** — First independent head-to-head benchmark of System One decision models (Laya vs Jev) on byte-identical inputs <sub>(upstream description)</sub>
  <sub>`Benchmark` · instax-dutta · `Py` · call site [`runners/jev_runner.py`](https://github.com/instax-dutta/sysone-bench/blob/HEAD/runners/jev_runner.py), read 2026-09-22</sub>

- **[System 1 Decision Benchmark](https://github.com/etsabary/system-1-decision-benchmark)** — Benchmark of 1,456 choice questions in 43 categories (reasoning, routing, tool use, authority and more) put to decision models, Jev among them through OpenRouter's decisions API, and to general LLMs, with accuracy, latency and cost per configuration and an interactive report. <sub>(written by a model)</sub>
  <sub>`Benchmark` · etsabary · `Py` · `choice` · call site [`scripts/run_benchmark.py`](https://github.com/etsabary/system-1-decision-benchmark/blob/HEAD/scripts/run_benchmark.py), read by a model 2026-11-15</sub>

- **[System One for Delphi](https://github.com/danieleteti/systemone-delphi)** — A one-unit Delphi client (RTL only) for System One models: typed Choice, Score and Noul questions from a fluent builder, answers with probabilities and confidence, sent to Jev's /v1/systemone or a local Ollama server, or put to any OpenAI-compatible chat model through an adapter. <sub>(written by a model)</sub>
  <sub>`SDK` · danieleteti · `Pas` · `choice` · `score` · `noul` · call site [`sources/SystemOne.Client.pas`](https://github.com/danieleteti/systemone-delphi/blob/HEAD/sources/SystemOne.Client.pas), read by a model 2026-11-26</sub>

- **[System One lab](https://github.com/baldellimtt/systemone-lab)** — Not Jev: a hands-on lab for System One decisions whose quick start runs the open Laya model locally behind Jev's POST /v1/systemone shape, with examples for the three primitives, ticket routing, an agent judge and thresholds, and a playground UI. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · baldellimtt · `Py` · cited file [`jev_lab/client.py`](https://github.com/baldellimtt/systemone-lab/blob/HEAD/jev_lab/client.py), read by a model 2026-11-24 · ⚠ `not Jev itself` `one commit`</sub>

- **[system-one (asynq-io)](https://github.com/asynq-io/system-one)** — Vendor-neutral Python SDK for System One models with one contract, ask(state, questions) returning answers over noul, choice and score, so switching providers is a config change. It has presets for hosted Jev and Jev through OpenRouter. <sub>(written by a model)</sub>
  <sub>`SDK` · asynq-io · `Py` · call site [`system_one/settings.py`](https://github.com/asynq-io/system-one/blob/HEAD/system_one/settings.py), read by a model 2026-12-13</sub>

- **[system-one (desplega-ai)](https://github.com/desplega-ai/system-one)** — TypeScript library with one typed API over System One decision models: send a state of text, JSON, images or audio with yes/no, choice and score questions to Jev through OpenRouter, Vercel AI Gateway or TypeSafe, or to other providers, plus an arcade where decision models play games. <sub>(written by a model)</sub>
  <sub>`SDK` · desplega-ai · `TS` · `noul` · `choice` · `score` · call site [`packages/ai/src/providers.ts`](https://github.com/desplega-ai/system-one/blob/HEAD/packages/ai/src/providers.ts), read by a model 2026-12-01</sub>

- **[system-one for Hermes Agent](https://github.com/salismt/hermes-system-one)** — Hermes Agent plugin that puts System One decision models behind one tool: the agent asks typed questions and gets calibrated probabilities, with Jev as the default provider. Switching to Liquid, Upstage, Azure or a local Ollama model is a setting, with spend caps checked before each call. <sub>(written by a model)</sub>
  <sub>`Plugin` · salismt · `Py` · call site [`system_one/providers.py`](https://github.com/salismt/hermes-system-one/blob/HEAD/system_one/providers.py), read by a model 2026-12-19</sub>

- **[system-one-adapter-rust](https://github.com/codeitlikemiley/system-one-adapter-rust)** — Rust port of TypeSafe system-one-adapter (LLM-backed system_one evaluations) <sub>(upstream description)</sub>
  <sub>`Integration` · codeitlikemiley · `Rs` · call site [`src/client.rs`](https://github.com/codeitlikemiley/system-one-adapter-rust/blob/HEAD/src/client.rs), read 2026-09-22</sub>

- **[system2](https://github.com/jhartquist/system2)** — Unofficial idiomatic Rust SDK for Jev's System One API: questions and states can be plain strings or built from your own enums, structs and images, and each answer returns the values you passed in with their probabilities. <sub>(written by a model)</sub>
  <sub>`SDK` · jhartquist · `Rs` · `noul` · `choice` · `score` · call site [`system2/src/client.rs`](https://github.com/jhartquist/system2/blob/HEAD/system2/src/client.rs), read by a model 2026-11-29</sub>

- **[SystemOne Decisions](https://github.com/bartczernicki/SystemOneDecisionsConsole)** — A .NET console of 20 business-decision examples (ticket routing, claims triage, an Eisenhower matrix, binomial and Poisson-binomial conversion forecasts) that sends System One requests to Microsoft Foundry's Decision-1.1 or a local LM Studio model, and Decisions API requests to GPT-6-Luna. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · bartczernicki · `C#` · cited file [`SystemOneDecisionsConsole/Models/SystemOneModels.cs`](https://github.com/bartczernicki/SystemOneDecisionsConsole/blob/HEAD/SystemOneDecisionsConsole/Models/SystemOneModels.cs), read by a model 2026-12-03 · ⚠ `not Jev itself` `no licence`</sub>

- **[SystemOneDotNet](https://github.com/daniel-nordstein/SystemOneDotNet)** — .NET client for TypeSafe System One (Jev) — typed questions in, typed answers with probabilities and confidence out. No prompt engineering, no output parsing. <sub>(upstream description)</sub>
  <sub>`SDK` · jabbakadabra · `C#` · call site [`samples/SystemOneDotNet.Sample/Program.cs`](https://github.com/daniel-nordstein/SystemOneDotNet/blob/HEAD/samples/SystemOneDotNet.Sample/Program.cs), read 2026-09-24</sub>

- **[SystemOneDSL (Elixir)](https://github.com/boxxxie/jev_dsl)** — Compile-time Elixir macro DSL for declaring choice, score and yes/no questions and contracts, with a content-addressed cache and a runner over ReqLLM evaluation; Jev is the default model, and other providers' decision models can be selected. <sub>(written by a model)</sub>
  <sub>`SDK` · boxxxie · `Ex` · call site [`lib/system_one_dsl/runner.ex`](https://github.com/boxxxie/jev_dsl/blob/HEAD/lib/system_one_dsl/runner.ex), read by a model 2026-12-30</sub>

- **[taurus-jev-sdk-go](https://github.com/KKloudTarus/taurus-jev-sdk-go)** — Unofficial Go client for Jev with no dependencies outside the standard library: typed noul, choice and score questions to /v1/systemone, with responses missing a required field rejected rather than coerced, the API key masked in errors and logs, and the bearer token never sent on redirects. <sub>(written by a model)</sub>
  <sub>`SDK` · KKloudTarus · `Go` · `noul` · `choice` · `score` · call site [`jev.go`](https://github.com/KKloudTarus/taurus-jev-sdk-go/blob/HEAD/jev.go), read by a model 2026-11-18</sub>

- **[ThinkThen](https://github.com/botassembly/thinkthen)** — Command line tool with SDKs for 13 languages and DuckDB, SQLite and PostgreSQL extensions, offering ten functions over text, such as decide, choose, tag, score, rank and find, each sent to Jev as nouls, choices or scores; decide prints true, false, or unsure between two bars. <sub>(written by a model)</sub>
  <sub>`SDK` · botassembly · `Rs` · `noul` · `choice` · `score` · call site [`crates/thinkthen/src/core/adapter/systemone.rs`](https://github.com/botassembly/thinkthen/blob/HEAD/crates/thinkthen/src/core/adapter/systemone.rs), read by a model 2026-11-09</sub>

- **[tinyjevclient](https://github.com/tinyhumansai/tinydecisionmodels)** — An integration with jev by typesafe.ai in Rust
  <sub>`Integration` · tinyhumansai · `Rs` · call site [`crates/tinyjevclient/src/client/test.rs`](https://github.com/tinyhumansai/tinydecisionmodels/blob/HEAD/crates/tinyjevclient/src/client/test.rs), read 2026-09-22 · ⚠ `archived`</sub>

- **[Tracing Jev calls with Langfuse](https://langfuse.com/integrations/model-providers/typesafe)** — The only platform with dedicated Jev observability: an OpenInference instrumentor that traces every decision call over OpenTelemetry.
  <sub>`Integration` · `Py` · `choice` · `score` · `noul`</sub>

- **[Trio-Spark](https://github.com/machinefi/trio-spark)** — Public home of MachineFi's hosted decision model, which picks the best of two to eight moves for a text, image or short video state and takes Jev's POST /v1/systemone shape; the repository holds API clients and demos such as ticket routing and comment moderation. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · machinefi · `Py` · cited file [`demos/comment-bouncer/run.py`](https://github.com/machinefi/trio-spark/blob/HEAD/demos/comment-bouncer/run.py), read by a model 2026-11-11 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[tryjev](https://github.com/sugarforever/tryjev)** — Hosted playground for Jev: preset scenarios, an editable state and typed noul, choice and score questions, and answers with probabilities, sent with your own key through OpenRouter, Vercel AI Gateway or TypeSafe's API. <sub>(written by a model)</sub>
  <sub>`Project` · sugarforever · `TS` · `noul` · `choice` · `score` · call site [`src/lib/server/providers.ts`](https://github.com/sugarforever/tryjev/blob/HEAD/src/lib/server/providers.ts), read by a model 2026-11-10</sub>

- **[typesafe](https://github.com/mattneel/typesafe)** — An idiomatic Elixir client for the TypeSafe AI API <sub>(upstream description)</sub>
  <sub>`SDK` · mattneel · `Ex` · call site [`lib/typesafe/req.ex`](https://github.com/mattneel/typesafe/blob/HEAD/lib/typesafe/req.ex), read 2026-09-24</sub>

- **[TypeSafe AI Jev now available on AI Gateway](https://vercel.com/changelog/typesafe-ai-jev-now-available-on-ai-gateway)** — Vercel's launch note for Jev on AI Gateway, with an experimental_evaluate sample using the model string typesafe-ai/jev.
  <sub>`Integration` · `TS` · `noul`</sub>

- **[TypeSafe AI SDK for Go](https://github.com/captain-corgi/typesafe-sdk-go)** — Community Go SDK for TypeSafe's API, with no runtime dependencies (the standard library only) and parity with the Python SDK 0.7.5: typed noul, choice and score questions about any state, images included, in one request. <sub>(written by a model)</sub>
  <sub>`SDK` · captain-corgi · `Go` · `noul` · `choice` · `score` · call site [`client.go`](https://github.com/captain-corgi/typesafe-sdk-go/blob/HEAD/client.go), read by a model 2026-11-08</sub>

- **[TypeSafe C++ SDK](https://github.com/pewriebontal/typesafe-sdk-cpp)** — C++20 SDK for TypeSafe's System One API: a builder configures the client from TYPESAFE_API_KEY or for OpenRouter, Choice, Score and Noul questions are typed so answers arrive as fields, and it sends requests to Jev synchronously or as futures and lists the account's models. <sub>(written by a model)</sub>
  <sub>`SDK` · pewriebontal · `C++` · `choice` · `score` · `noul` · call site [`src/client.cpp`](https://github.com/pewriebontal/typesafe-sdk-cpp/blob/HEAD/src/client.cpp), read by a model 2026-11-20</sub>

- **[TypeSafe for Rust](https://github.com/phiat/typesafe-rust-sdk)** — Unofficial Rust client for Jev's System One API that follows the official Python SDK's environment variables, defaults, retries and error kinds: async and blocking clients send a state with named yes/no, choice and score questions and return typed answers with probabilities. <sub>(written by a model)</sub>
  <sub>`SDK` · phiat · `Rs` · `noul` · `choice` · `score` · call site [`src/request.rs`](https://github.com/phiat/typesafe-rust-sdk/blob/HEAD/src/request.rs), read by a model 2026-11-30</sub>

- **[TypeSafe models in Pydantic AI](https://pydantic.dev/docs/ai/models/typesafe/)** — First-party Pydantic AI support: an Agent with output_type=bool over the typesafe:jev-latest model string.
  <sub>`Integration` · `Py`</sub>

- **[TypeSafe Unofficial CLI](https://github.com/gajaguar/typesafe-cli)** — Unofficial command-line interface for TypeSafe's System One models on TypeSafe or OpenRouter, built on typesafe-sdk: it sends a state and your questions to Jev, runs batches, and prints the typed answers. <sub>(written by a model)</sub>
  <sub>`SDK` · gajaguar · `Py` · call site [`src/typesafe_unofficial_cli/runtime/client_factory.py`](https://github.com/gajaguar/typesafe-cli/blob/HEAD/src/typesafe_unofficial_cli/runtime/client_factory.py), read by a model 2026-12-28</sub>

- **[TypeSafe Use Case Lab](https://github.com/chaitanya-y/typesafe-jev-workflows)** — Local app with 32 small working adaptations of TypeSafe's use case map: each example has editable fields, its workflow code and a scope statement, previews against authored sample answers without a call, and runs against Jev once you add a key. <sub>(written by a model)</sub>
  <sub>`Tutorial` · chaitanya-y · `JS` · `choice` · `score` · `noul` · call site [`engine.mjs`](https://github.com/chaitanya-y/typesafe-jev-workflows/blob/HEAD/engine.mjs), read by a model 2026-12-22 · ⚠ `one commit` `no licence`</sub>

- **[typesafe-ai-go](https://github.com/kisshan13/typesafe-ai-go)** — Community-maintained Go SDK for the TypeSafe AI System One evaluation API, with typed questions, fluent builders, retries, and examples. <sub>(upstream description)</sub>
  <sub>`SDK` · kisshan13 · `Go` · call site [`types.go`](https://github.com/kisshan13/typesafe-ai-go/blob/HEAD/types.go), read 2026-09-24</sub>

- **[typesafe-ai-java](https://github.com/jamilxt/typesafe-ai-java)** — Community-maintained Java SDK for the TypeSafe AI System One (Jev) API. Not an official TypeSafe product. <sub>(upstream description)</sub>
  <sub>`SDK` · jamilxt · `Java` · call site [`typesafe-ai-java-core/src/main/java/ai/typesafe/TypeSafeClient.java`](https://github.com/jamilxt/typesafe-ai-java/blob/HEAD/typesafe-ai-java-core/src/main/java/ai/typesafe/TypeSafeClient.java), read 2026-09-24 · ⚠ `no licence`</sub>

- **[typesafe-ai-php](https://github.com/sanmai/typesafe-ai-php)** — PHP SDK for Jev: a TypeSafeClient, a fluent SystemOneRequest builder for state and typed questions, and a SystemOneResult keyed by question ID. PHP 8.2+, installed with Composer. <sub>(written by a model)</sub>
  <sub>`SDK` · sanmai · `PHP` · call site [`src/TypeSafeClient.php`](https://github.com/sanmai/typesafe-ai-php/blob/HEAD/src/TypeSafeClient.php), read by a model 2026-10-24</sub>

- **[typesafe-ai-php-client](https://github.com/basi/typesafe-ai-php-client)** — PHP client for the TypeSafe System One API: you send a state and named yes/no, choice or score questions and read each answer with its calibrated probabilities, with typed requests and responses, no retries on POST by default, and a testing helper. <sub>(written by a model)</sub>
  <sub>`SDK` · basi · `PHP` · call site [`src/Client.php`](https://github.com/basi/typesafe-ai-php-client/blob/HEAD/src/Client.php), read by a model 2026-12-28</sub>

- **[typesafe-ai-rails](https://github.com/GenieRobot/typesafe-ai-rails)** — Community Rails integration for TypeSafe AI's System One API on the community typesafe-sdk gem: Rails configuration, persisted usage and cost telemetry, and an opt-in confidence policy for Choice and Score answers.
  <sub>`SDK` · genierobot · `Rb` · call site [`lib/typesafe/rails/client.rb`](https://github.com/GenieRobot/typesafe-ai-rails/blob/HEAD/lib/typesafe/rails/client.rb), read 2026-09-24</sub>

- **[typesafe-ai-rs](https://github.com/gilljon/typesafe-ai-rs)** — Independent async and blocking Rust SDK for the TypeSafe AI System One API <sub>(upstream description)</sub>
  <sub>`SDK` · gilljon · `Rs` · call site [`src/lib.rs`](https://github.com/gilljon/typesafe-ai-rs/blob/HEAD/src/lib.rs), read 2026-09-22</sub>

- **[typesafe-ai-ruby](https://github.com/hnegishi/typesafe-ai-ruby)** — Ruby client for the TypeSafe AI(Jev) System One API <sub>(upstream description)</sub>
  <sub>`SDK` · hnegishi · `Rb` · call site [`lib/typesafe/constants.rb`](https://github.com/hnegishi/typesafe-ai-ruby/blob/HEAD/lib/typesafe/constants.rb), read 2026-09-22</sub>

- **[typesafe-ai-sdk (Rust)](https://github.com/aoprisan/typesafe-ai-rust-sdk)** — Unofficial Rust client for Jev's System One API that mirrors the official Python SDK's settings, retries and error handling: send a state with named yes/no, choice and score questions and get typed answers, with async and blocking clients and a derive macro for rubrics. <sub>(written by a model)</sub>
  <sub>`SDK` · aoprisan · `Rs` · `noul` · `choice` · `score` · call site [`src/client.rs`](https://github.com/aoprisan/typesafe-ai-rust-sdk/blob/HEAD/src/client.rs), read by a model 2026-11-29</sub>

- **[typesafe-client](https://github.com/JedimEmO/typesafe-client)** — Unofficial typed async Rust client for the TypeSafe System One API <sub>(upstream description)</sub>
  <sub>`SDK` · jedimemo · `Rs` · call site [`crates/typesafe-client/src/client/mod.rs`](https://github.com/JedimEmO/typesafe-client/blob/HEAD/crates/typesafe-client/src/client/mod.rs), read 2026-09-22</sub>

- **[typesafe-client (Go and Rust)](https://github.com/haileyok/typesafe-client)** — Unofficial Go (stdlib only) and Rust clients for the System One API with typed noul, choice and score questions, the official SDKs' retry policy, typed errors with request IDs, response validation, GET /v1/models and gateway support. <sub>(written by a model)</sub>
  <sub>`SDK` · haileyok · `Go` · `Rs` · `noul` · `choice` · `score` · call site [`go/typesafe.go`](https://github.com/haileyok/typesafe-client/blob/HEAD/go/typesafe.go), read by a model 2026-10-24</sub>

- **[TypeSafe-compatible API on Vercel AI Gateway](https://vercel.com/docs/ai-gateway/sdks-and-apis/typesafe)** — Point the official TypeSafe SDK at Vercel by changing one baseURL, or call the gateway's systemone endpoint directly with cURL.
  <sub>`Integration` · `TS` · `sh` · `noul`</sub>

- **[typesafe-go](https://github.com/zhirschtritt/typesafe-go)** — Idiomatic Go SDK for the TypeSafe AI API <sub>(upstream description)</sub>
  <sub>`SDK` · zhirschtritt · `Go` · call site [`client.go`](https://github.com/zhirschtritt/typesafe-go/blob/HEAD/client.go), read 2026-09-22</sub>

- **[typesafe-go](https://github.com/cole-gillespie/typesafe-go)** — unofficial go SDK for typesafe AI, with typed answers, retries, and context support <sub>(upstream description)</sub>
  <sub>`SDK` · cole-gillespie · `Go` · call site [`client.go`](https://github.com/cole-gillespie/typesafe-go/blob/HEAD/client.go), read 2026-09-24 · ⚠ `one commit`</sub>

- **[typesafe-go](https://github.com/Nibir1/typesafe-go)** — A zero-dependency community Go SDK, including a static analyser that flags poorly designed questions at compile time.
  <sub>`SDK` · Nibir1 · `Go` · `choice` · `score` · `noul` · call site [`cmd/typesafe/main.go`](https://github.com/Nibir1/typesafe-go/blob/HEAD/cmd/typesafe/main.go), read 2026-09-22 · ⚠ `code untested`</sub>

- **[typesafe-go](https://github.com/Shubham510/typesafe-go)** — Unofficial Go SDK for TypeSafe AI's System One API (Jev). <sub>(upstream description)</sub>
  <sub>`SDK` · shubham510 · `Go` · call site [`client.go`](https://github.com/Shubham510/typesafe-go/blob/HEAD/client.go), read 2026-09-24</sub>

- **[typesafe-java](https://github.com/dfa1/typesafe-java)** — Java 21 client and CLI for the TypeSafe API: send a state with noul, choice and score questions and get typed answers back, with local clients that run Laya, Clef or a small Qwen model on the CPU instead. <sub>(written by a model)</sub>
  <sub>`SDK` · dfa1 · `Java` · call site [`client-http/src/main/java/io/github/dfa1/typesafe/client/http/DefaultTypeSafeClient.java`](https://github.com/dfa1/typesafe-java/blob/HEAD/client-http/src/main/java/io/github/dfa1/typesafe/client/http/DefaultTypeSafeClient.java), read by a model 2026-12-23</sub>

- **[typesafe-jev (Ruby)](https://github.com/dtheofr/typesafe-jev-ruby)** — Ruby client for Jev with no runtime dependencies: it sends a state and noul, choice and score questions to TypeSafe's System One API through Net::HTTP and returns typed, probabilistic answers for plain Ruby or Rails. <sub>(written by a model)</sub>
  <sub>`SDK` · dtheofr · `Rb` · `noul` · `choice` · `score` · call site [`lib/typesafe/client.rb`](https://github.com/dtheofr/typesafe-jev-ruby/blob/HEAD/lib/typesafe/client.rb), read by a model 2026-12-08</sub>

- **[typesafe-rs](https://github.com/AbdelStark/typesafe-rs)** — Latency-first Rust SDK for TypeSafe System One. <sub>(upstream description)</sub>
  <sub>`SDK` · abdelstark · `Rs` · call site [`crates/typesafe-rs-mock/src/lib.rs`](https://github.com/AbdelStark/typesafe-rs/blob/HEAD/crates/typesafe-rs-mock/src/lib.rs), read 2026-09-22</sub>

- **[typesafe-sdk](https://github.com/joshmn/typesafe-sdk)** — Ruby client for typesafe.ai <sub>(upstream description)</sub>
  <sub>`SDK` · joshmn · `Rb` · call site [`lib/typesafe/sdk.rb`](https://github.com/joshmn/typesafe-sdk/blob/HEAD/lib/typesafe/sdk.rb), read 2026-09-22</sub>

- **[typesafe-sdk](https://github.com/binnash/typesafe-sdk)** — PHP & Laravel SDK for TypeSafe AI's JEV Model series <sub>(upstream description)</sub>
  <sub>`SDK` · binnash · `PHP` · call site [`config/typesafe.php`](https://github.com/binnash/typesafe-sdk/blob/HEAD/config/typesafe.php), read 2026-09-24 · ⚠ `no licence`</sub>

- **[typesafe-sdk](https://github.com/typesafe-sdk-csharp/typesafe-sdk)** — An unofficial .NET SDK for TypeSafe AI, published on NuGet, with deterministic question building and high-throughput verification.
  <sub>`SDK` · typesafe-sdk-csharp · `C#` · call site [`src/TypeSafe.AI/TypeSafeClientOptions.cs`](https://github.com/typesafe-sdk-csharp/typesafe-sdk/blob/HEAD/src/TypeSafe.AI/TypeSafeClientOptions.cs), read 2026-09-24</sub>

- **[typesafe-sdk-dotnet](https://github.com/hardkoded/typesafe-sdk-dotnet)** — Unofficial .NET port of the TypeSafe AI client SDK (typed questions & answers) <sub>(upstream description)</sub>
  <sub>`SDK` · hardkoded · `C#` · call site [`src/TypeSafe.AI.Sdk/TypeSafeClient.cs`](https://github.com/hardkoded/typesafe-sdk-dotnet/blob/HEAD/src/TypeSafe.AI.Sdk/TypeSafeClient.cs), read 2026-09-24</sub>

- **[typesafe-sdk-go](https://github.com/Tangerg/typesafe-sdk-go)** — Go SDK for the TypeSafe AI API — typed questions in, probability distributions out. <sub>(upstream description)</sub>
  <sub>`SDK` · tangerg · `Go` · call site [`client.go`](https://github.com/Tangerg/typesafe-sdk-go/blob/HEAD/client.go), read 2026-09-22</sub>

- **[typesafe-sdk-go](https://github.com/dwisiswant0/typesafe-sdk-go)** — Go SDK for TypeSafe AI. <sub>(upstream description)</sub>
  <sub>`SDK` · dwisiswant0 · `Go` · call site [`client.go`](https://github.com/dwisiswant0/typesafe-sdk-go/blob/HEAD/client.go), read 2026-09-24 · ⚠ `one commit`</sub>

- **[typesafe-sdk-go](https://github.com/SergeAx/typesafe-sdk-go)** — TypeSafe.AI Go SDK <sub>(upstream description)</sub>
  <sub>`SDK` · sergeax · `Go` · call site [`config.go`](https://github.com/SergeAx/typesafe-sdk-go/blob/HEAD/config.go), read 2026-09-24</sub>

- **[typesafe-sdk-go](https://github.com/valksor/typesafe-sdk-go)** — Unofficial Go SDK for the TypeSafe AI System One API — 1:1 parity with the official JS and Python SDKs. Not affiliated with TypeSafe AI. <sub>(upstream description)</sub>
  <sub>`SDK` · valksor · `Go` · call site [`client.go`](https://github.com/valksor/typesafe-sdk-go/blob/HEAD/client.go), read 2026-09-24</sub>

- **[typesafe-sdk-kotlin](https://github.com/ufec/typesafe-sdk-kotlin)** — A Kotlin SDK for TypeSafe AI, ported from the official JavaScript SDK with its deviations documented; ask typed questions about text and get typed answers back.
  <sub>`SDK` · ufec · `Kt` · call site [`src/commonMain/kotlin/me/ethanxu/typesafe/sdk/TypeSafeClient.kt`](https://github.com/ufec/typesafe-sdk-kotlin/blob/HEAD/src/commonMain/kotlin/me/ethanxu/typesafe/sdk/TypeSafeClient.kt), read 2026-09-24</sub>

- **[typesafe-sdk-php](https://github.com/Fox-Islam/typesafe-sdk-php)** — Unofficial PHP library for the TypeSafe API <sub>(upstream description)</sub>
  <sub>`SDK` · fox-islam · `PHP` · call site [`src/TypeSafe.php`](https://github.com/Fox-Islam/typesafe-sdk-php/blob/HEAD/src/TypeSafe.php), read 2026-09-24</sub>

- **[typesafe-sdk-php](https://github.com/valksor/typesafe-sdk-php)** — Unofficial PHP SDK for the TypeSafe AI System One API — 1:1 parity with the official JS and Python SDKs. Not affiliated with TypeSafe AI. <sub>(upstream description)</sub>
  <sub>`SDK` · valksor · `PHP` · call site [`src/Client.php`](https://github.com/valksor/typesafe-sdk-php/blob/HEAD/src/Client.php), read 2026-09-24</sub>

- **[typesafe-sdk-ruby](https://github.com/afurm/typesafe-sdk-ruby)** — Unofficial Ruby SDK for the TypeSafe AI API (Jev model) - typed questions, retries, and typed errors. Community port of typesafe-sdk-js. <sub>(upstream description)</sub>
  <sub>`SDK` · afurm · `Rb` · call site [`lib/typesafe/sdk/client.rb`](https://github.com/afurm/typesafe-sdk-ruby/blob/HEAD/lib/typesafe/sdk/client.rb), read 2026-09-24</sub>

- **[typesafe-sdk-rust](https://github.com/codeitlikemiley/typesafe-sdk-rust)** — Rust SDK for the TypeSafe AI API <sub>(upstream description)</sub>
  <sub>`SDK` · codeitlikemiley · `Rs` · call site [`src/client.rs`](https://github.com/codeitlikemiley/typesafe-sdk-rust/blob/HEAD/src/client.rs), read 2026-09-22</sub>

- **[typesafe-sdk-swift](https://github.com/alterhq/typesafe-sdk-swift)** — Unofficial Swift library for the TypeSafe API <sub>(upstream description)</sub>
  <sub>`SDK` · alterhq · `Swift` · call site [`Sources/TypeSafe/TypeSafeClient.swift`](https://github.com/alterhq/typesafe-sdk-swift/blob/HEAD/Sources/TypeSafe/TypeSafeClient.swift), read 2026-09-22 · ⚠ `one commit`</sub>

- **[typesafe-sdk-swift](https://github.com/InsaneArts/typesafe-sdk-swift)** — Swift SDK for TypeSafe AI <sub>(upstream description)</sub>
  <sub>`SDK` · insanearts · `Swift` · call site [`Sources/TypeSafe/Client.swift`](https://github.com/InsaneArts/typesafe-sdk-swift/blob/HEAD/Sources/TypeSafe/Client.swift), read 2026-09-24</sub>

- **[typesafe-sdk-swift](https://github.com/marandaneto/typesafe-sdk-swift)** — typesafe-sdk-js and typesafe-sdk-python port for swift <sub>(upstream description)</sub>
  <sub>`SDK` · marandaneto · `Swift` · call site [`Sources/TypeSafe/TypeSafeClient.swift`](https://github.com/marandaneto/typesafe-sdk-swift/blob/HEAD/Sources/TypeSafe/TypeSafeClient.swift), read 2026-09-24</sub>

- **[typesafe-ui](https://github.com/TypeSafeAI/typesafe-ui)** — shadcn-style reusable components and blocks for using TypeSafe AI. <sub>(upstream description)</sub>
  <sub>`Project` · bunsdev · `TS` · call site [`apps/web/components/demos.tsx`](https://github.com/TypeSafeAI/typesafe-ui/blob/HEAD/apps/web/components/demos.tsx), read 2026-09-24 · ⚠ `no licence`</sub>

- **[typesafe4s](https://github.com/gruggiero/typesafe4s)** — Scala 3 SDK for TypeSafe's System One API: send state and typed questions, get typed answers with probabilities, with a wire codec, retries, batching, JSON adapters and facades for several effect backends. <sub>(written by a model)</sub>
  <sub>`SDK` · gruggiero · `Scala` · call site [`typesafe4s-client/shared/src/main/scala/typesafe4s/client/TypesafeConfig.scala`](https://github.com/gruggiero/typesafe4s/blob/HEAD/typesafe4s-client/shared/src/main/scala/typesafe4s/client/TypesafeConfig.scala), read by a model 2026-12-12</sub>

- **[typesafe_ai](https://github.com/hfiguera/typesafe_ai)** — An Elixir client for TypeSafe AI with typed responses and bounded concurrency <sub>(upstream description)</sub>
  <sub>`SDK` · hfiguera · `Ex` · call site [`bench/recorded/tail-investigation/versions/async-timers/lib/typesafe/client.ex`](https://github.com/hfiguera/typesafe_ai/blob/HEAD/bench/recorded/tail-investigation/versions/async-timers/lib/typesafe/client.ex), read 2026-09-24</sub>

- **[typesafe_ai](https://github.com/typesend/typesafe_ai)** — Typed Elixir client for TypeSafe AI and its Jev System One model, with offline test stubs, concurrent fan-out, and atom-keyed answers. <sub>(upstream description)</sub>
  <sub>`SDK` · typesend · `Ex` · call site [`lib/typesafe_api/client.ex`](https://github.com/typesend/typesafe_ai/blob/HEAD/lib/typesafe_api/client.ex), read 2026-09-24</sub>

- **[typesafe_sdk (Elixir)](https://github.com/nshkrdotcom/typesafe_sdk)** — An Elixir port of the official SDK.
  <sub>`SDK` · nshkrdotcom · `Ex` · call site [`codegen/typesafe_sdk/codegen/source/openapi.ex`](https://github.com/nshkrdotcom/typesafe_sdk/blob/HEAD/codegen/typesafe_sdk/codegen/source/openapi.ex), read 2026-09-22</sub>

- **[typesafe_sdk_ex](https://github.com/vinnie357/typesafe_sdk_ex)** — Typesafe AI SDK in Elixir using Req <sub>(upstream description)</sub>
  <sub>`SDK` · vinnie357 · `Ex` · call site [`lib/type_safe.ex`](https://github.com/vinnie357/typesafe_sdk_ex/blob/HEAD/lib/type_safe.ex), read 2026-09-22</sub>

- **[typesafeai-go](https://github.com/chez-shanpu/typesafeai-go)** — Go SDK for TypeSafe AI API https://docs.typesafe.ai/api <sub>(upstream description)</sub>
  <sub>`SDK` · chez-shanpu · `Go` · call site [`systemone.go`](https://github.com/chez-shanpu/typesafeai-go/blob/HEAD/systemone.go), read 2026-09-22</sub>

- **[typesafeai.net](https://github.com/Hawxy/TypeSafeAI.Net)** — .NET SDK for the TypeSafe AI platform <sub>(upstream description)</sub>
  <sub>`SDK` · hawxy · `C#` · call site [`src/TypeSafeAI.Extensions.AI/Evaluation/TypeSafeEvaluator.cs`](https://github.com/Hawxy/TypeSafeAI.Net/blob/HEAD/src/TypeSafeAI.Extensions.AI/Evaluation/TypeSafeEvaluator.cs), read 2026-09-22</sub>

- **[TypeSafeSharp](https://github.com/sanamhub/typesafe-dotnet)** — Unofficial .NET client for TypeSafe's System One API and Jev on NuGet, for netstandard2.0 and net10.0, with the official SDKs' retries, errors and key handling, typed choice, score and noul answers, batching, dependency injection and OpenTelemetry tracing. <sub>(written by a model)</sub>
  <sub>`SDK` · sanamhub · `C#` · `choice` · `score` · `noul` · call site [`src/TypeSafeSharp/TypeSafeClient.cs`](https://github.com/sanamhub/typesafe-dotnet/blob/HEAD/src/TypeSafeSharp/TypeSafeClient.cs), read by a model 2026-11-11</sub>

- **[Typewright](https://github.com/Jev-Engineering/TypeWright)** — Declarative compiler for typed Jev decisions: you declare state, decisions and labelled examples in YAML, and it searches prompts with DSPy and GEPA, fits noul thresholds, score cuts and review gates on separate data, and freezes a checksummed JSON program that a light runtime sends to Jev. <sub>(written by a model)</sub>
  <sub>`Project` · Jev-Engineering · `Py` · `noul` · `choice` · `score` · call site [`src/typewright/backends.py`](https://github.com/Jev-Engineering/TypeWright/blob/HEAD/src/typewright/backends.py), read by a model 2026-11-09 · ⚠ `code untested`</sub>

- **[Unofficial TypeSafe.ai .NET SDK](https://github.com/laurentkempe/typesafejevplayground)** — Unofficial .NET port of TypeSafe's JavaScript SDK (C# 15, System.Text.Json, no runtime dependencies) that sends typed noul, choice and score questions to Jev's /v1/systemone, with an MCP server sample; it is the code behind the author's blog posts. <sub>(written by a model)</sub>
  <sub>`SDK` · laurentkempe · `C#` · `noul` · `choice` · `score` · call site [`src/TypeSafe/TypeSafeClient.cs`](https://github.com/laurentkempe/typesafejevplayground/blob/HEAD/src/TypeSafe/TypeSafeClient.cs), read by a model 2026-11-08 · ⚠ `no licence` `AI-written`</sub>

- **[Verdict](https://github.com/Manavarya09/verdict)** — Small multilingual decision models (the default has 118M parameters and runs on a CPU) with choose, score and check calls, a server that takes Jev's POST /v1/systemone shape so existing integrations can switch by base URL, and training on your own labels. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · Manavarya09 · `Py` · cited file [`src/verdict/server.py`](https://github.com/Manavarya09/verdict/blob/HEAD/src/verdict/server.py), read by a model 2026-11-11 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[verdict4s](https://github.com/softinio/verdict4s)** — Scala 3 client for typed decision models, Jev and OpenAI Decisions, cross-built for the JVM and Scala.js: the same typed choice, score and yes/no questions about program state work with either vendor. <sub>(written by a model)</sub>
  <sub>`SDK` · softinio · `Scala` · call site [`verdict4s-core/src/jev/JevVendor.scala`](https://github.com/softinio/verdict4s/blob/HEAD/verdict4s-core/src/jev/JevVendor.scala), read by a model 2027-01-01</sub>

- **[Wald-4B](https://github.com/org2AI/wald-4b)** — Open 4B decision model fine-tuned from Qwen that reads a probability for every option from its option-letter logits, thinks briefly only when unsure, reads images, and serves Jev's POST /v1/systemone shape on your own GPU, with GGUF builds for llama.cpp. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · org2AI · `Py` · cited file [`server/src/wald_serve/native.py`](https://github.com/org2AI/wald-4b/blob/HEAD/server/src/wald_serve/native.py), read by a model 2026-11-10 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[warp-sys-one](https://github.com/fini/warped-sys1-lab)** — Local workbench for Jev experiments: each experiment is a JSON file of state and noul, choice or score questions, with inputs, file variables and cases. A SvelteKit UI or the CLI sends each case to Jev, shows the probabilities and compares past runs. <sub>(written by a model)</sub>
  <sub>`Project` · fini · `TS` · `noul` · `choice` · `score` · call site [`src/lib/server/runner.ts`](https://github.com/fini/warped-sys1-lab/blob/HEAD/src/lib/server/runner.ts), read by a model 2026-11-16 · ⚠ `no licence`</sub>

- **[what-is-jev](https://github.com/tunahanshn09/what-is-jev)** — Independent, source-linked research on TypeSafe AI's Jev (System One), with 947 rubric-scored public repositories, recurring patterns, datasets, and bilingual documentation. <sub>(upstream description)</sub>
  <sub>`Benchmark` · g0runmezadam · `Py`</sub>

- **[zh-decision-bench](https://github.com/CodyQin/zh-decision-bench)** — Calibration benchmark for decision models on Chinese tasks (voice and support routing, urgency, scam detection, escalation): it asks Jev and open models choice, noul and score questions and reports accuracy, calibration error, option-order flips and Traditional Chinese flips. <sub>(written by a model)</sub>
  <sub>`Benchmark` · CodyQin · `Py` · `choice` · `noul` · `score` · call site [`src/jev_adapter.py`](https://github.com/CodyQin/zh-decision-bench/blob/HEAD/src/jev_adapter.py), read by a model 2026-11-15</sub>

- **[zio-decisions](https://github.com/jamesward/zio-decisions)** — Scala 3 and ZIO library for decision models: typed noul, choice and score questions asked in one round trip and answered with typed probabilities, composable middleware, and agent loops where the decision model picks each step; its TypeSafe provider sends them to Jev (jev-latest by default). <sub>(written by a model)</sub>
  <sub>`SDK` · jamesward · `Scala` · `noul` · `choice` · `score` · call site [`src/main/scala/com/jamesward/zio_decisions/typesafe/TypeSafe.scala`](https://github.com/jamesward/zio-decisions/blob/HEAD/src/main/scala/com/jamesward/zio_decisions/typesafe/TypeSafe.scala), read by a model 2026-12-10</sub>

- **[awesome-jev (heyjunpenn)](https://github.com/heyjunpenn/awesome-jev)** — The broadest sibling directory: hundreds of projects in six languages, with a README that is itself the parsed data source.
  <sub>`Project` · ★1k+ · heyjunpenn</sub>

- **[awesome-jev (yibie)](https://github.com/yibie/awesome-jev)** — Currently the most-starred sibling directory in this space.
  <sub>`Project` · ★1k+ · ⚠ `no licence`</sub>

- **[awesome-jev-projects](https://github.com/logicrw/awesome-jev-projects)** — A sibling directory aiming at ecosystem breadth with commit-pinned sources, four README languages and a generated site.
  <sub>`Project` · ★100+ · logicrw</sub>

- **[A new kind of AI model from a ChatGPT inventor is thrilling developers](https://techcrunch.com/2026/09/18/a-new-kind-of-ai-model-from-a-chatgpt-inventor-is-thrilling-developers/)** — The only launch coverage with first-hand developer quotes rather than vendor figures, including a caution that interpreting the thresholds is now your job.
  <sub>`Article` · Tim Fernholz</sub>

- **[AI model "Jev" to make machines decide faster](https://www.heise.de/en/news/AI-model-Jev-to-make-machines-decide-faster-11457071.html)** — Focuses on the missing explainability — the model returns no reasoning in language — and on every published benchmark coming from the vendor.
  <sub>`Article` · Tomislav Bezmalinović</sub>

- **[Decision Models](https://decisionmodels.io)** — Hosted API that takes Jev's POST /v1/systemone request shape and answers noul, choice and score questions with probabilities from open models (s1-fast, s1-pro, reax-1.5; s1-vision and reax-1.5 also take one image); EU tier available, from $0.032 per 1M input tokens, output free.
  <sub>`Jev-like alternative` · Florian Standhartinger · ⚠ `not Jev itself` `self-submitted`</sub>

- **[Hacker News: Introducing System One Models and Jev](https://news.ycombinator.com/item?id=49717558)** — The launch thread, and the densest single collection of scepticism: unsupported RLCD claims, apples-to-oranges latency comparisons, and the deliberate absence of public benchmarks.
  <sub>`Discussion`</sub>

- **[Jev (AI model) on Wikipedia](https://en.wikipedia.org/wiki/Jev_(AI_model))** — Most useful as an index: its reference list is a fast route to the coverage worth reading.
  <sub>`Article`</sub>

- **[Jev by TypeSafe: A Decision Model for AI Agents](https://beam.ai/agentic-insights/jev-typesafe-ai-agents)** — An agent-builder's framing of where a decision model sits in an agent stack.
  <sub>`Article` · ⚠ `marketing`</sub>

- **[Jev Cuts AI Decision Costs 100x And Vercel, Cloudflare Rushed To Add It](https://www.forbes.com/sites/josipamajic/2026/09/19/jev-cuts-ai-decision-costs-100x-and-vercel-cloudflare-rushed-to-add-it/)** — Mainstream coverage of the launch and the speed with which gateways added support.
  <sub>`Article` · Josipa Majic Predin · ⚠ `vendor numbers` `paywall`</sub>

- **[Jev From TypeSafe is a New Class of AI Model that is FAST and CHEAP - But There is a Caveat!](https://youtube.com/watch?v=qdji39XXgEY)** — A review that puts the limitation in the title rather than burying it.
  <sub>`Video` · Gary Explains</sub>

- **[Jev in the Wild: A Data-Driven Analysis of the Jev Model's Functionality, Applications and Ecosystem](https://arxiv.org/abs/2609.30216)** — The first data-driven survey and analysis of Jev's application ecosystem examines 2,170 public GitHub projects, documenting rapid early growth, application domains, and decision-use patterns.
  <sub>`Article` · Guoming Ling, Muen Xue, and Zijian Ye</sub>

- **[Jev: System One models for Prod, not God](https://www.latent.space/p/jev)** — The only long-form founder interview: why RLHF was the wrong optimisation target, why public benchmarks were withheld, and the all-synthetic data approach.
  <sub>`Discussion` · Latent Space</sub>

- **[Jev: TypeSafe's System One Model Explained](https://www.datacamp.com/blog/system-one-models-jev)** — A neutral survey of the architecture, the claimed benchmarks and the pricing, which states plainly that no large independent reproduction had surfaced.
  <sub>`Article` · Matt Crabtree</sub>

- **[jevai.org community app gallery](https://www.jevai.org/apps)** — Thirty-six community builds curated from social posts: browser agents, spreadsheet tooling, inbox search by intent, ad blocking with judgement, games and robotics.
  <sub>`Project` · ⚠ `unverified claims`</sub>

- **[jevai.org community site](https://www.jevai.org/)** — An unaffiliated community site with a playground, a preset decision API, an MCP server, downloadable skills and a gallery of community apps.
  <sub>`Project` · ⚠ `3rd-party key` `unverified claims`</sub>

- **[OneHot](https://docs.sqwish.ai/guides/jev-migration)** — Sqwish Labs' hosted API that takes Jev's POST /v1/systemone request shape and answers noul, choice and score questions with probabilities from its own kettei-fat, kettei-chub and kettei-core models; from $0.02 per 1M input tokens, output free. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · Sqwish Labs · ⚠ `not Jev itself` `self-submitted`</sub>

- **[RLCD explained: Reinforcement Learning for Calibrated Decisions](https://systemonemodels.org/guides/rlcd-explained/)** — An independent write-up whose most useful finding is a negative one: there is no paper, no reward function, no dataset description and no reproducible evaluation for RLCD.
  <sub>`Article`</sub>

- **[TypeSafe AI debuts model for machines that plays Doom](https://www.theregister.com/ai-and-ml/2026/09/16/typesafe-ai-debuts-model-for-machines-that-plays-doom/5296711)** — The most sceptical mainstream piece: it challenges the no-hallucination framing on the grounds that a well-formed answer is not the same as a correct one.
  <sub>`Article` · Thomas Claburn</sub>

- **[TypeSafe on OpenRouter](https://openrouter.ai/typesafe)** — OpenRouter's listing for Jev, with its own model ids and the unusual pricing shape of paid input and free output.
  <sub>`Integration`</sub>

<a name="unindexed"></a>

## Not yet indexed by pattern

Projects and plugins with code, 122 of them, whose only pattern is `overview` and whose rows record no `patterns_reviewed`. `overview` is also where the keyword rules put a description they could not place, so these rows may never have been placed at all. A row leaves this list when a person gives it a pattern, or reads it against [the patterns](../patterns.md#overview) and records the date in `patterns_reviewed`. The [review queue](../review-queue.md#unsorted-overview) lists them with the rules' suggestion.

- **[aiavatarkit](https://github.com/uezo/aiavatarkit)** — Toolkit for voice AI avatars in apps, phone lines, signage and the metaverse. Its Jev turn-end gate asks a noul on the transcript, whether the assistant should stay silent and leave the user's turn open, and maps that probability to a wait of 0.4 to 2 seconds; on any error the turn ends. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · uezo · `Py` · call site [`aiavatar/sts/vad/turn_end_gates/jev.py`](https://github.com/uezo/aiavatarkit/blob/HEAD/aiavatar/sts/vad/turn_end_gates/jev.py), read 2026-09-22</sub>

- **[aegis: TypeSafe as a first-class provider](https://github.com/dvjn/aegis)** — A personal Rust AI gateway with a TypeSafe provider, usage extraction and alias resolution tested against real response bodies.
  <sub>`Project` · dvjn · `Rs` · call site [`crates/aegis/src/providers.rs`](https://github.com/dvjn/aegis/blob/HEAD/crates/aegis/src/providers.rs) · ⚠ `code untested` `no licence`</sub>

- **[agent-jev-tetris](https://github.com/Yasserbhb/Agent-JEV-Tetris)** — using the new model JEV to play the game tetris <sub>(upstream description)</sub>
  <sub>`Project` · yasserbhb · `TS` · call site [`server.mjs`](https://github.com/Yasserbhb/Agent-JEV-Tetris/blob/HEAD/server.mjs), read 2026-09-22 · ⚠ `no licence`</sub>

- **[ailerix](https://github.com/tylerjharden/ailerix)** — Type-safe model router. Jev (System One) banks each request to a typed catalog route. <sub>(upstream description)</sub>
  <sub>`Project` · tylerjharden · `TS` · call site [`src/app/docs/page.tsx`](https://github.com/tylerjharden/ailerix/blob/HEAD/src/app/docs/page.tsx), read 2026-09-22 · ⚠ `no licence`</sub>

- **[askjev](https://github.com/pZacca/askjev)** — Unofficial MCP server for Jev (Typesafe AI) <sub>(upstream description)</sub>
  <sub>`Plugin` · pzacca · `TS` · call site [`src/jev.ts`](https://github.com/pZacca/askjev/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[askjev](https://github.com/brian-w-zhang/askjev)** — One person's map of what Jev is like: over a million closed questions from 312 sources, filed on a tree of 1,737 topics, each answered by Jev as a noul, choice or score and shown next to real people's answers where they exist, with questions on taste, ethics, dates and pressure to conform. <sub>(written by a model)</sub>
  <sub>`Project` · brian-w-zhang · `Py` · `noul` · `choice` · `score` · call site [`src/askjev/jev.py`](https://github.com/brian-w-zhang/askjev/blob/HEAD/src/askjev/jev.py), read by a model 2026-11-25 · ⚠ `no licence`</sub>

- **[AskJev-MCP](https://github.com/cbruyndoncx/AskJev-MCP)** — MCP server for TypeSafe's System One API (Jev): typed choice/noul/score judgments with calibrated probabilities and confidence <sub>(upstream description)</sub>
  <sub>`Plugin` · cbruyndoncx · `JS` · call site [`src/index.ts`](https://github.com/cbruyndoncx/AskJev-MCP/blob/HEAD/src/index.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[barrunto](https://github.com/elpumberto/barrunto)** — A Chrome extension that brings TypeSafe's Jev to X.com to analyze posts as you browse <sub>(upstream description)</sub>
  <sub>`Plugin` · elpumberto · `TS` · call site [`src/jev/real.ts`](https://github.com/elpumberto/barrunto/blob/HEAD/src/jev/real.ts), read 2026-09-22</sub>

- **[beatjev](https://github.com/lambertsj/beatjev)** — try to beat jev <sub>(upstream description)</sub>
  <sub>`Project` · lambertsj · `JS` · call site [`src/worker.js`](https://github.com/lambertsj/beatjev/blob/HEAD/src/worker.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[bes-kelime-jev](https://github.com/mahmut-gundogdu/bes-kelime-jev)** — Ne yazarsanız yazın, beş kelimeden biriyle cevap veren sohbet botu. Kelimeyi TypeSafe AI'ın Jev evaluation modeli seçer. <sub>(upstream description)</sub>
  <sub>`Project` · mahmut-gundogdu · `TS` · call site [`src/jev.ts`](https://github.com/mahmut-gundogdu/bes-kelime-jev/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[claude-jev-mod](https://github.com/chrishan17/claude-jev-mod)** — Claude Code mod that adds $.jev to the engine interface, so any plugin above it can ask Jev a map of choice, score and yes/no questions over one state and read calibrated probabilities back, for example whether a command destroys work. <sub>(written by a model)</sub>
  <sub>`Plugin` · chrishan17 · `TS` · call site [`hooks/providers.ts`](https://github.com/chrishan17/claude-jev-mod/blob/HEAD/hooks/providers.ts), read by a model 2026-12-16</sub>

- **[Clef Airy Decisions API Tester](https://github.com/ajdunn2/clef-airy)** — Desktop app for composing and sending requests to decision APIs, with presets for Jev, local Ollama and Cloudflare Workers AI: the user saves an API URL and model, writes the state and questions, and inspects the typed answers. <sub>(written by a model)</sub>
  <sub>`Project` · ajdunn2 · `PHP` · call site [`app/Services/SystemOneClient.php`](https://github.com/ajdunn2/clef-airy/blob/HEAD/app/Services/SystemOneClient.php), read by a model 2026-12-30</sub>

- **[codex-jev-preflight](https://github.com/wellkilo/codex-jev-preflight)** — Fail-open Codex UserPromptSubmit hook that injects TypeSafe Jev pre-task routing metadata. <sub>(upstream description)</sub>
  <sub>`Plugin` · wellkilo · `Py` · call site [`configure_jev.py`](https://github.com/wellkilo/codex-jev-preflight/blob/HEAD/configure_jev.py), read 2026-09-22</sub>

- **[commentcop](https://github.com/ntedvs/commentcop)** — Put your code comments on trial. Powered by Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ntedvs · `TS` · call site [`src/judge.ts`](https://github.com/ntedvs/commentcop/blob/HEAD/src/judge.ts), read 2026-09-22</sub>

- **[cyber-breach-jev](https://github.com/rchovatiya88/cyber-breach-jev)** — Cyber-Breach: The Jev Protocol - A tactical cyberpunk arena combat game powered by TypeSafe AI Jev System One decision model <sub>(upstream description)</sub>
  <sub>`Project` · rchovatiya88 · `JS` · call site [`backend/jev_client.py`](https://github.com/rchovatiya88/cyber-breach-jev/blob/HEAD/backend/jev_client.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[dbt_jev](https://github.com/smithclay/dbt_jev)** — use jev in dbt <sub>(upstream description)</sub>
  <sub>`Plugin` · smithclay · `Py` · call site [`src/dbt_jev/runtime.py`](https://github.com/smithclay/dbt_jev/blob/HEAD/src/dbt_jev/runtime.py), read 2026-09-24</sub>

- **[decision-gate](https://github.com/zachlandes/decision-gate)** — Rate and spend limits for code that calls Jev in a loop: every request waits for room under the account's rate limit, all callers pause together on a slow-down, a daily spend ceiling per key is checked, and an answer cache stops paying twice for the same question. <sub>(written by a model)</sub>
  <sub>`Project` · zachlandes · `JS` · call site [`lib/providers/typesafe.mjs`](https://github.com/zachlandes/decision-gate/blob/HEAD/lib/providers/typesafe.mjs), read by a model 2026-11-23</sub>

- **[dgp](https://github.com/numerous-com/dgp)** — Decision Graph Protocol (DGP) by Numerous ApS: open-source contracts for decision-based AI agents, TypeSafe Jev orchestration, guarded actions, and assessment batching. <sub>(upstream description)</sub>
  <sub>`Project` · numerous-com · `Py` · call site [`dgp_demo/providers.py`](https://github.com/numerous-com/dgp/blob/HEAD/dgp_demo/providers.py), read 2026-09-24 · ⚠ `archived`</sub>

- **[dsh-decide](https://github.com/calmzealA/dsh-decide)** — Decision-model tools for DeepSeek Harness: one pair of agent tools that send a state and typed questions to TypeSafe Jev, TokenRhythm NeoHorse-Jev, OpenAI Decisions or a local System One server and return probabilities, labels or scores. <sub>(written by a model)</sub>
  <sub>`Plugin` · calmzealA · `JS` · call site [`lib/providers.js`](https://github.com/calmzealA/dsh-decide/blob/HEAD/lib/providers.js), read by a model 2026-12-20</sub>

- **[dsh-jev-kit](https://github.com/jackchen13755/dsh-jev-kit)** — Jev decision toolbox for DeepSeek Harness that turns Jev into 23 named judgments the agent can call at any time, each a structured if statement: given a state, whether something is present, which category it belongs to or how severe it is, with probabilities. <sub>(written by a model)</sub>
  <sub>`Plugin` · jackchen13755 · `TS` · `choice` · `score` · `noul` · call site [`src/index.ts`](https://github.com/jackchen13755/dsh-jev-kit/blob/HEAD/src/index.ts), read by a model 2026-12-29</sub>

- **[dsh-system1](https://github.com/exoticknight/dsh-system1)** — System One plugin for DeepSeek Harness: ctx.system1.decide() classifies, filters or scores, Locate finds text passages, image regions or video time ranges, and Extract reads named values, each also as an agent tool, routed to Jev or other decision models through provider components. <sub>(written by a model)</sub>
  <sub>`Plugin` · exoticknight · `TS` · call site [`src/providers/typesafe/adapter.ts`](https://github.com/exoticknight/dsh-system1/blob/HEAD/src/providers/typesafe/adapter.ts), read by a model 2026-12-27</sub>

- **[everything-about-jev](https://github.com/qingshungLI/everything-about-jev)** — tell you everything about jev,TypeSafe AI's System One model for typed decisions. <sub>(upstream description)</sub>
  <sub>`Project` · qingshungli · `Py` · call site [`demos/python/jev_demo.py`](https://github.com/qingshungLI/everything-about-jev/blob/HEAD/demos/python/jev_demo.py), read 2026-09-22</sub>

- **[extremely-specific-council](https://github.com/cbetz/extremely-specific-council)** — Twelve members. Zero qualifications. A playful TypeSafe AI council with animated votes, inspectable decisions, and shareable verdicts. <sub>(upstream description)</sub>
  <sub>`Project` · cbetz · `TS` · call site [`lib/engine.ts`](https://github.com/cbetz/extremely-specific-council/blob/HEAD/lib/engine.ts), read 2026-09-22</sub>

- **[financialpredictionjev](https://github.com/thodoh1/FinancialPredictionJev)** — Using Jev to test how well it predicts financial markets(just like most llms as of september 2026, it doesnt do that good) <sub>(upstream description)</sub>
  <sub>`Project` · thodoh1 · `Py` · call site [`untitled15.py`](https://github.com/thodoh1/FinancialPredictionJev/blob/HEAD/untitled15.py), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[frost](https://github.com/marcus/frost)** — A flexible and configurable CLI model router using TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Project` · marcus · `Go` · call site [`internal/analyzer/typesafe/typesafe.go`](https://github.com/marcus/frost/blob/HEAD/internal/analyzer/typesafe/typesafe.go), read 2026-09-22</sub>

- **[functions](https://github.com/TrainLCD/Functions)** — 👷 Cloudflare Workers for the TrainLCD mobile app. <sub>(upstream description)</sub>
  <sub>`Project` · trainlcd · `TS` · call site [`src/cli/typesafe-triage-spike.ts`](https://github.com/TrainLCD/Functions/blob/HEAD/src/cli/typesafe-triage-spike.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[git-jev-stage](https://github.com/ibrahemid/git-jev-stage)** — Select Git changes for staging with a plain-language description. <sub>(upstream description)</sub>
  <sub>`Project` · ibrahemid · `TS` · call site [`src/core/jevClient.ts`](https://github.com/ibrahemid/git-jev-stage/blob/HEAD/src/core/jevClient.ts), read 2026-09-22</sub>

- **[golla-jev](https://github.com/fivetaku/golla-jev)** — Claude Code plugin that takes a description of your office work, such as filing receipts or deciding whether an email needs a reply, and returns a design that leaves the choice among fixed options to Jev, with a bench script that runs the designed questions against Jev. <sub>(written by a model)</sub>
  <sub>`Plugin` · fivetaku · `Py` · `choice` · `noul` · `score` · call site [`skills/golla-jev/bench/run.py`](https://github.com/fivetaku/golla-jev/blob/HEAD/skills/golla-jev/bench/run.py), read by a model 2026-12-16</sub>

- **[got-jev](https://github.com/phureewat29/jev-got)** — Jev (TypeSafe AI) PoC through Game of Thrones <sub>(upstream description)</sub>
  <sub>`Project` · phureewat29 · `TS` · call site [`src/core/providers/TypeSafe.ts`](https://github.com/phureewat29/jev-got/blob/HEAD/src/core/providers/TypeSafe.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[ha-conversation-jev](https://github.com/luxus/ha-conversation-jev)** — Home Assistant custom component: Conversation agent with Jev fast-path + Grok fallback <sub>(upstream description)</sub>
  <sub>`Project` · luxus · `Py` · call site [`custom_components/jev_assist/jev_client.py`](https://github.com/luxus/ha-conversation-jev/blob/HEAD/custom_components/jev_assist/jev_client.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[harden-jev-decides](https://github.com/tylerjharden/harden-jev-decides)** — JEV picks which stream idea becomes the live MVP. TypeSafe System One decision board. <sub>(upstream description)</sub>
  <sub>`Project` · tylerjharden · `TS` · call site [`src/lib/jev/run.ts`](https://github.com/tylerjharden/harden-jev-decides/blob/HEAD/src/lib/jev/run.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Here we go Jev](https://github.com/creativoma/here-we-go-jev)** — One-page playground and test bench for Jev: load an example state and typed questions, pick a backend and run it. Every backend speaks the same /v1/systemone contract, so the UI, scripts and official SDKs can switch between real Jev, an LLM stand-in and a mock. <sub>(written by a model)</sub>
  <sub>`Project` · creativoma · `TS` · call site [`src/backends/proxy.ts`](https://github.com/creativoma/here-we-go-jev/blob/HEAD/src/backends/proxy.ts), read by a model 2026-12-16</sub>

- **[Jev AI](https://github.com/alexsasha2750/jev-ai)** — Static browser app for structured decisions with Jev through Pollinations: you enter a context and questions with answer options or score levels, and it sends them as choice or score questions and shows each option's probability, with usage and cost history. <sub>(written by a model)</sub>
  <sub>`Project` · alexsasha2750 · `JS` · `choice` · `score` · call site [`app.js`](https://github.com/alexsasha2750/jev-ai/blob/HEAD/app.js), read by a model 2026-12-08</sub>

- **[JEV Broker](https://github.com/AlekseiUL/jev-broker)** — Local HTTP MCP tool for agents on Hermes: the agent gathers its own evidence and defines named noul, choice or score questions, and the broker validates them, sends them to Jev through OpenRouter and returns audited typed answers. <sub>(written by a model)</sub>
  <sub>`Plugin` · AlekseiUL · `Go` · call site [`internal/broker/config.go`](https://github.com/AlekseiUL/jev-broker/blob/HEAD/internal/broker/config.go), read by a model 2026-12-09</sub>

- **[Jev Dashboard (jev-laya-toolkit)](https://github.com/codelivin/jev-laya-toolkit)** — Local web dashboard for trying Jev: write a state and at most eight choice, noul and score questions, send them through a small Python proxy to OpenCode Zen's free Jev route by default or another System One endpoint, and see each answer charted with latency and tokens. <sub>(written by a model)</sub>
  <sub>`Project` · codelivin · `JS` · `Py` · `choice` · `noul` · `score` · call site [`index.html`](https://github.com/codelivin/jev-laya-toolkit/blob/HEAD/index.html), read by a model 2026-11-30 · ⚠ `one commit` `no licence`</sub>

- **[Jev Decision Lab](https://github.com/inematds/jev)** — Lab for defining, testing and comparing AI decisions: the user writes choice, score and yes/no questions, sends them with a state to Jev directly or through OpenRouter, and compares the typed answers, with a course in Portuguese. <sub>(written by a model)</sub>
  <sub>`Project` · inematds · `Py` · call site [`jev_lab/core.py`](https://github.com/inematds/jev/blob/HEAD/jev_lab/core.py), read by a model 2027-01-02</sub>

- **[jev drone cam](https://github.com/twidtwid/jev-dronecam)** — Demo in which a simulated drone finds a photographed object in a room: each camera frame goes to Jev with the destination photo, asking where the destination is in the frame and whether it is visible at all, and plain code flies to the box Jev draws or moves on in its sweep. <sub>(written by a model)</sub>
  <sub>`Project` · twidtwid · `Py` · `noul` · call site [`server.py`](https://github.com/twidtwid/jev-dronecam/blob/HEAD/server.py), read by a model 2026-12-26</sub>

- **[Jev Lab](https://github.com/BrendanH18/jev-lab)** — Local workbench and demos for Jev on the TypeSafe Python SDK: a playground, email screening, command dispatch, damage-photo claims, review triage, a support chat, handbook search and 20 Questions, plus a Workbench that runs typed questions over labelled rows to tune a gate. <sub>(written by a model)</sub>
  <sub>`Project` · BrendanH18 · `Py` · `choice` · `score` · `noul` · call site [`jev/client.py`](https://github.com/BrendanH18/jev-lab/blob/HEAD/jev/client.py), read by a model 2026-12-02</sub>

- **[Jev Observer](https://github.com/LimePencil/jev-observer)** — Local proxy and dashboard for Jev: an application sends its requests through it to TypeSafe or another provider, and it saves each question and answer so you can inspect decisions, group repeated questions and compare their statistics when a question's definition changes. It asks Jev nothing itself. <sub>(written by a model)</sub>
  <sub>`Project` · LimePencil · `Rs` · call site [`src/config.rs`](https://github.com/LimePencil/jev-observer/blob/HEAD/src/config.rs), read by a model 2026-11-25</sub>

- **[Jev skill (marcodicesare-dev)](https://github.com/marcodicesare-dev/jev-skill)** — Agent skill for Claude Code, Codex and other coding agents that helps find one repeated, bounded decision in a workflow and test it on labelled examples with Jev, plus a script that sends a state and questions to Jev. Comes with a long guide on where Jev helped and where it did not. <sub>(written by a model)</sub>
  <sub>`Plugin` · marcodicesare-dev · `Py` · call site [`tools/jev.py`](https://github.com/marcodicesare-dev/jev-skill/blob/HEAD/tools/jev.py), read by a model 2026-12-15</sub>

- **[Jev Starter](https://github.com/YanfLIZi56/jev-starter)** — Browser console for Jev: build noul, choice and score questions without code, run them through a small FastAPI backend that calls Jev, then export the request as Python, JavaScript or cURL, or as an example JSON others can start from. <sub>(written by a model)</sub>
  <sub>`Project` · YanfLIZi56 · `Py` · `noul` · `choice` · `score` · call site [`backend/main.py`](https://github.com/YanfLIZi56/jev-starter/blob/HEAD/backend/main.py), read by a model 2026-11-18</sub>

- **[Jev Workflow](https://github.com/westjean/jev-workflow)** — Toolkit for designing Jev decision workflows: a skill for Claude Code, Codex and Hermes that helps write and test typed questions offline, plus an opt-in live client and MCP server that send them to Jev through OpenRouter by default or to TypeSafe's API. <sub>(written by a model)</sub>
  <sub>`Plugin` · cathy-kim · `Py` · call site [`plugins/jev/skills/jev-decisions/scripts/jev_workflow/capabilities.py`](https://github.com/westjean/jev-workflow/blob/HEAD/plugins/jev/skills/jev-decisions/scripts/jev_workflow/capabilities.py), read by a model 2026-12-08</sub>

- **[jev-acp](https://github.com/formulahendry/jev-acp)** — Use Jev typed decisions from any ACP (Agent Client Protocol) client or IDE <sub>(upstream description)</sub>
  <sub>`Project` · formulahendry · `TS` · call site [`src/engine.ts`](https://github.com/formulahendry/jev-acp/blob/HEAD/src/engine.ts), read 2026-09-22</sub>

- **[jev-agent-skill](https://github.com/frederico-kluser/jev-agent-skill)** — Agent skill for fast decisions with Jev: the agent sends a state and typed questions and gets calibrated probabilities with action bands back, with examples for ticket triage and a prompt-injection guard. OpenRouter is the recommended route. <sub>(written by a model)</sub>
  <sub>`Plugin` · frederico-kluser · `JS` · call site [`scripts/lib/client.mjs`](https://github.com/frederico-kluser/jev-agent-skill/blob/HEAD/scripts/lib/client.mjs), read by a model 2026-12-21</sub>

- **[jev-anotacao-sentencas](https://github.com/lab-dados/jev-anotacao-sentencas)** — Jev (TypeSafe) vs. Gemini 3.8 Flash vs. GPT-5.6 Luna na anotação estruturada de sentenças do TJSP: qualidade, tempo e custo <sub>(upstream description)</sub>
  <sub>`Project` · lab-dados · `Py` · call site [`src/jevtest/clientes.py`](https://github.com/lab-dados/jev-anotacao-sentencas/blob/HEAD/src/jevtest/clientes.py), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[jev-broadcast-lab](https://github.com/4anti/jev-broadcast-lab)** — Testing Lab for Jev AI <sub>(upstream description)</sub>
  <sub>`Project` · 4anti · `JS` · call site [`web/shared/jev-client.js`](https://github.com/4anti/jev-broadcast-lab/blob/HEAD/web/shared/jev-client.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-calculator](https://github.com/pc418/jev-calculator)** — A probabilistic AI calculator powered by Jev.
  <sub>`Project` · pc418 · `TS` · call site [`shared/protocol.ts`](https://github.com/pc418/jev-calculator/blob/HEAD/shared/protocol.ts), read 2026-09-24</sub>

- **[jev-ci-selector](https://github.com/guilhem/jev-ci-selector)** — CI task selection for GitHub Actions with Jev and a pure policy engine; current selection is applied by default, with an explicit shadow mode for observation.
  <sub>`Project` · guilhem · `TS` · call site [`src/jev.ts`](https://github.com/guilhem/jev-ci-selector/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[jev-cli](https://github.com/jtsang4/jev-cli)** — CLI for TypeSafe AI's Jev evaluation model — typed questions in, structured JSON answers out <sub>(upstream description)</sub>
  <sub>`Project` · jtsang4 · `TS` · call site [`src/providers/jev.ts`](https://github.com/jtsang4/jev-cli/blob/HEAD/src/providers/jev.ts), read 2026-09-24</sub>

- **[jev-cli](https://github.com/portlandhodl/jev-cli)** — Agent-facing command line for Jev on the unofficial jev-sdk Rust crate: predict asks a noul on whether an action will succeed, choose picks one of several paths, score rates against levels, and ask sends a full request, so a shell script can gate on a threshold before it acts. <sub>(written by a model)</sub>
  <sub>`Project` · portlandhodl · `Rs` · `noul` · `choice` · `score` · call site [`src/run.rs`](https://github.com/portlandhodl/jev-cli/blob/HEAD/src/run.rs), read by a model 2026-11-24</sub>

- **[jev-cloud-quiz](https://github.com/minorun365/jev-cloud-quiz)** — A demo in which Jev judges, with probabilities, which of the three big clouds a feature name belongs to.
  <sub>`Project` · minorun365 · `TS` · call site [`server/server.mjs`](https://github.com/minorun365/jev-cloud-quiz/blob/HEAD/server/server.mjs), read 2026-09-24</sub>

- **[jev-codex-router-skill](https://github.com/455-dIAO/jev-codex-router-skill)** — Portable Codex Skill for Jev model and reasoning-effort routing, with safe installation and Chinese usage guides <sub>(upstream description)</sub>
  <sub>`Plugin` · 455-diao · `Py` · call site [`jev-codex-router/scripts/route.py`](https://github.com/455-dIAO/jev-codex-router-skill/blob/HEAD/jev-codex-router/scripts/route.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-cvss](https://github.com/Red5d/jev-cvss)** — Fast CVSS scoring from vulnerability descriptions using Typesafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · red5d · `Py` · call site [`cvss31_jev.py`](https://github.com/Red5d/jev-cvss/blob/HEAD/cvss31_jev.py), read 2026-09-22</sub>

- **[jev-demo](https://github.com/sawzhang/jev-demo)** — Jev (TypeSafe System One) 学习与实测：概念文档 + 5 个可运行 demo + 可复现压测。实测 jev-1.13.0：扇出几乎免费，40 问与 1 问等延迟。 <sub>(upstream description)</sub>
  <sub>`Project` · sawzhang · `TS` · call site [`demo/jev_lite.py`](https://github.com/sawzhang/jev-demo/blob/HEAD/demo/jev_lite.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-demo](https://github.com/PenglongHuang/jev-demo)** — A zero-dependency web bench for TypeSafe Jev with three presets — browser actions, intent recognition and agent context pruning: send state and typed questions, get calibrated structured answers.
  <sub>`Project` · penglonghuang · `JS` · call site [`public/js/app.js`](https://github.com/PenglongHuang/jev-demo/blob/HEAD/public/js/app.js), read 2026-09-24</sub>

- **[jev-eval](https://github.com/CMaintz/jev-eval)** — Measures and calibrates Jev on your own labelled data: give it a dataset and your Jev questions, and it reports per-question accuracy and whether the confidence can be trusted, then picks the cut-point for confidence-gated workflows in a form the SDKs can load. <sub>(written by a model)</sub>
  <sub>`Project` · CMaintz · `Py` · call site [`src/jev_eval/provider.py`](https://github.com/CMaintz/jev-eval/blob/HEAD/src/jev_eval/provider.py), read by a model 2026-12-19</sub>

- **[jev-evaluation](https://github.com/willkelly/jev-evaluation)** — An adversarial evaluation of TypeSafe's jev decision model: nine experiments and 28 predictions fixed before any data was collected. 123,805 requests, $12.69. <sub>(upstream description)</sub>
  <sub>`Project` · willkelly · `Py` · call site [`jeveval/config.py`](https://github.com/willkelly/jev-evaluation/blob/HEAD/jeveval/config.py), read 2026-09-22</sub>

- **[jev-expert (Claude Code skill)](https://github.com/slashdaemon/jev-expert)** — Claude Code skill that serves as a reference for Jev: the API contract, calibration quirks, weak spots, integration patterns, real-time loops, gateway dialects and an audit of community SDKs, with a dependency-free Java client and a script that replays captured fixtures against the live API. <sub>(written by a model)</sub>
  <sub>`Plugin` · slashdaemon · `Java` · call site [`examples/JevClient.java`](https://github.com/slashdaemon/jev-expert/blob/HEAD/examples/JevClient.java), read by a model 2026-12-22 · ⚠ `no licence`</sub>

- **[jev-eyes](https://github.com/LeddoEngano/jev-eyes)** — Give Jev eyes — honest, local image perception for TypeSafe's text-only System One model. OCR + spatial layout → Jev state. CLI, MCP server, agent skill. <sub>(upstream description)</sub>
  <sub>`Plugin` · leddoengano · `Py` · call site [`benchmarks/jev_accuracy.py`](https://github.com/LeddoEngano/jev-eyes/blob/HEAD/benchmarks/jev_accuracy.py), read 2026-09-22</sub>

- **[jev-freeform](https://github.com/kesku/jev-freeform)** — An observable raw-character chat experiment powered entirely by TypeSafe Jev Choice <sub>(upstream description)</sub>
  <sub>`Project` · kesku · `JS` · call site [`main.mjs`](https://github.com/kesku/jev-freeform/blob/HEAD/main.mjs), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-games](https://github.com/shantanugoel/jev-games)** — Visual Jev lab for multiple games and emulator platforms <sub>(upstream description)</sub>
  <sub>`Project` · shantanugoel · `Py` · call site [`src/jev_games/games/mario/policy.py`](https://github.com/shantanugoel/jev-games/blob/HEAD/src/jev_games/games/mario/policy.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-gomoku](https://github.com/XieChengYuan/jev-gomoku)** — 弈瞬：双 Jev 五子棋九宫格输入实验台，逐手查看模型决策，支持真实对局回放与实时对战。 <sub>(upstream description)</sub>
  <sub>`Project` · xiechengyuan · `JS` · call site [`server.mjs`](https://github.com/XieChengYuan/jev-gomoku/blob/HEAD/server.mjs), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[jev-mcp](https://github.com/CodeIA-Academy/jev-mcp)** — Minimal dependency-free MCP server that gives Claude Code, Codex, Cursor and other agents an ask_jev tool: the agent passes a state and typed choice, score or noul questions, the server checks them and posts them to Jev, and it returns the answers with their confidence and usage. <sub>(written by a model)</sub>
  <sub>`Plugin` · CodeIA-Academy · `Py` · `choice` · `score` · `noul` · call site [`server.py`](https://github.com/CodeIA-Academy/jev-mcp/blob/HEAD/server.py), read by a model 2026-11-20</sub>

- **[jev-mcp](https://github.com/rajasekharponakala/jev-mcp)** — MCP server wrapping TypeSafe's Jev System One models — typed noul/choice/score judgments for AI agents <sub>(upstream description)</sub>
  <sub>`Plugin` · rajasekharponakala · `Py` · call site [`server.py`](https://github.com/rajasekharponakala/jev-mcp/blob/HEAD/server.py), read 2026-09-24</sub>

- **[jev-mcp-spring](https://github.com/Ashfaqbs/jev-mcp-spring)** — Java/Spring Boot MCP server for TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · ashfaqbs · `Java` · call site [`src/main/java/dev/ashfaqbs/jevmcp/tools/JevTools.java`](https://github.com/Ashfaqbs/jev-mcp-spring/blob/HEAD/src/main/java/dev/ashfaqbs/jevmcp/tools/JevTools.java), read 2026-09-24</sub>

- **[jev-measured](https://github.com/WallerChen/jev-measured)** — Measured cost, latency and raw output from the live Jev API (TypeSafe AI System One model) across 8 use cases — reproducible <sub>(earlier upstream description)</sub>
  <sub>`Project` · wallerchen · `Py` · call site [`bench/accuracy.py`](https://github.com/WallerChen/jev-measured/blob/HEAD/bench/accuracy.py), read 2026-09-22</sub>

- **[jev-pick-and-place-study](https://github.com/tryaksh/jev-pick-and-place-study)** — A small reproducible MuJoCo pilot comparing Jev, Claude Haiku, and reactive rules for pick-and-place. <sub>(upstream description)</sub>
  <sub>`Project` · tryaksh · `Py` · call site [`compare.py`](https://github.com/tryaksh/jev-pick-and-place-study/blob/HEAD/compare.py), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[jev-pii-checker](https://github.com/coo-quack/jev-pii-checker)** — CLI that finds PII in text with TypeSafe Jev: presence, sensitivity, and located spans <sub>(upstream description)</sub>
  <sub>`Project` · coo-quack · `TS` · call site [`src/judge.ts`](https://github.com/coo-quack/jev-pii-checker/blob/HEAD/src/judge.ts), read 2026-09-22</sub>

- **[jev-playground](https://github.com/Little-Planet-Labs/jev-playground)** — A small Next.js app for experimenting with TypeSafe AI's Jev model (System One) <sub>(upstream description)</sub>
  <sub>`Project` · little-planet-labs · `TS` · call site [`src/app/api/evaluate/route.ts`](https://github.com/Little-Planet-Labs/jev-playground/blob/HEAD/src/app/api/evaluate/route.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-practice-speed](https://github.com/tubone24/jev-practice-speed)** — A WebGL demo where you play the card game Speed against a CPU whose brain is TypeSafe AI's Jev. The whole point of the app is to measure and show Jev's decision speed and decision accuracy in real time. <sub>(upstream description)</sub>
  <sub>`Project` · tubone24 · `JS` · call site [`src/core/jev-core.js`](https://github.com/tubone24/jev-practice-speed/blob/HEAD/src/core/jev-core.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-repl](https://github.com/aoprisan/jev-ts-repl)** — Terminal REPL for shaping System One requests before writing code: set a state, add named noul, choice and score questions, send them to Jev and read the typed answers and distributions. Lessons, a one-page sketch editor, code generation, cost estimates and an MCP server for agents ship with it. <sub>(written by a model)</sub>
  <sub>`Project` · aoprisan · `TS` · `noul` · `choice` · `score` · call site [`src/typesafe/client.ts`](https://github.com/aoprisan/jev-ts-repl/blob/HEAD/src/typesafe/client.ts), read by a model 2026-11-21</sub>

- **[jev-skill](https://github.com/abhisheksharma001/jev-skill)** — Agent skill on where Jev fits and how to ship it: a go or no-go fit check, a scanner for decision calls in a codebase, question rewriting with a referee, multi-Jev ensembles, a cascade to a frontier model, threshold calibration and rollout recipes, over a small dependency-free Jev client. <sub>(written by a model)</sub>
  <sub>`Plugin` · abhisheksharma001 · `Py` · call site [`skills/decision-model/scripts/jev_client.py`](https://github.com/abhisheksharma001/jev-skill/blob/HEAD/skills/decision-model/scripts/jev_client.py), read by a model 2026-12-01 · ⚠ `vendor numbers`</sub>

- **[jev-snake](https://github.com/iammusham/jev-snake)** — An experimental Snake environment where the game engine owns deterministic rules and TypeSafe AI's Jev makes the movement decision from structured state on every tick. <sub>(upstream description)</sub>
  <sub>`Project` · iammusham · `Py` · call site [`snake_game/jev_agent.py`](https://github.com/iammusham/jev-snake/blob/HEAD/snake_game/jev_agent.py), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[jev-swap](https://github.com/0xjba/jev-swap)** — CLI that scans a TypeScript, JavaScript or Python codebase for LLM calls that are really decisions (enums, booleans, small ranges, yes/no prompts), writes a Jev module for each with a confidence-gated fallback, and shadow-tests the conversions on recorded traffic before you switch. <sub>(written by a model)</sub>
  <sub>`Project` · 0xjba · `TS` · `choice` · `noul` · `score` · call site [`src/shadow.ts`](https://github.com/0xjba/jev-swap/blob/HEAD/src/shadow.ts), read by a model 2026-11-22 · ⚠ `shadow mode`</sub>

- **[jev-torneo-animales](https://github.com/hectorlcastro09/jev-torneo-animales)** — Winner-stays-on animal tournament refereed by Jev (TypeSafe System One): a local game to feel how fast typed decisions are. UI in Spanish. <sub>(upstream description)</sub>
  <sub>`Project` · hectorlcastro09 · `TS` · call site [`motor.py`](https://github.com/hectorlcastro09/jev-torneo-animales/blob/HEAD/motor.py), read 2026-09-22</sub>

- **[jev2048](https://github.com/KyleKreuter/jev2048)** — Let Jev (TypeSafeAI) solve 2048 <sub>(upstream description)</sub>
  <sub>`Project` · kylekreuter · `TS` · call site [`backend/jev.py`](https://github.com/KyleKreuter/jev2048/blob/HEAD/backend/jev.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jevals](https://github.com/dayhaysoos/jevals)** — Local evaluation workbench for TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · dayhaysoos · `TS` · call site [`src/server.ts`](https://github.com/dayhaysoos/jevals/blob/HEAD/src/server.ts), read 2026-09-24</sub>

- **[JEVals](https://github.com/duberblock/jevals)** — Playground that sends a System One request with noul, choice and score questions to real Jev and to an LLM emulator, then compares the answers question by question, with an independent answer and a judge, across three web screens. <sub>(written by a model)</sub>
  <sub>`Project` · duberblock · `Py` · `noul` · `choice` · `score` · call site [`apps/api/app/providers/jev.py`](https://github.com/duberblock/jevals/blob/HEAD/apps/api/app/providers/jev.py), read by a model 2026-11-17 · ⚠ `3rd-party key`</sub>

- **[jevcode](https://github.com/miounet11/jevcode)** — JevCode: technical solutions and best practices for Jev (TypeSafe System One), with a companion website.
  <sub>`Project` · miounet11 · `TS` · call site [`scripts/build-jev-cards.mjs`](https://github.com/miounet11/jevcode/blob/HEAD/scripts/build-jev-cards.mjs), read 2026-09-24 · ⚠ `no licence`</sub>

- **[JevGPT](https://github.com/idlivada/JevGPT)** — Experiment that writes text with a model that does not write: at each step Jev chooses the next word, or a whole short continuation, from a list of candidate options, and the chosen options are strung into sentences. <sub>(written by a model)</sub>
  <sub>`Project` · idlivada · `TS` · `choice` · call site [`lib/backends/typesafe.ts`](https://github.com/idlivada/JevGPT/blob/HEAD/lib/backends/typesafe.ts), read by a model 2027-01-01</sub>

- **[jevi](https://github.com/bitomule/jevi)** — Shell front end for Jev: pipe in a text, ask a yes/no, multiple-choice or rubric question, and branch on the answer and its probability. Question sets keep wording and thresholds together, images can be attached, and it ships as one static binary safe to call from a git hook. <sub>(written by a model)</sub>
  <sub>`Project` · bitomule · `Rs` · `noul` · `choice` · `score` · call site [`src/provider.rs`](https://github.com/bitomule/jevi/blob/HEAD/src/provider.rs), read by a model 2026-11-22</sub>

- **[JevLens](https://github.com/a742987/JevLens)** — Local MCP server and web panel that records every Jev decision an agent makes: its jev_ask tool forwards the agent's state and questions to Jev, logs the request, answers and probabilities to a daily JSONL file, and shows them on a dashboard. It fails open to an undecided result. <sub>(written by a model)</sub>
  <sub>`Project` · a742987 · `TS` · call site [`src/jev.ts`](https://github.com/a742987/JevLens/blob/HEAD/src/jev.ts), read by a model 2026-12-15 · ⚠ `archived`</sub>

- **[jevlint](https://github.com/Fox-Islam/jevlint)** — Linter for Jev queries: it reads the state and questions you would send to System One and reports where the query is written in a way the model is documented to handle badly; its probe command sends the query to Jev to check whether the answer actually settles the question. <sub>(written by a model)</sub>
  <sub>`Project` · Fox-Islam · `TS` · call site [`js/src/typesafe/client.ts`](https://github.com/Fox-Islam/jevlint/blob/HEAD/js/src/typesafe/client.ts), read by a model 2026-12-26</sub>

- **[Jevometry](https://github.com/Kunyanli230/Jevometry)** — an Information-Geometric Analysis Toolkit for any System-one (Jev, Jevlike) agent systems <sub>(upstream description)</sub>
  <sub>`Project` · kunyanli230 · `Py` · call site [`src/jevometry/adapters/typesafe.py`](https://github.com/Kunyanli230/Jevometry/blob/HEAD/src/jevometry/adapters/typesafe.py), read 2026-09-24</sub>

- **[jevpad](https://github.com/agenteer/jevpad)** — Scratchpad for Jev questions: write the questions you want answered about a piece of text, run them, and see exactly what Jev was asked and what it answered, with HTML reports and a comparison of direct and gateway routes. <sub>(written by a model)</sub>
  <sub>`Project` · agenteer · `Py` · call site [`jevpad/jev.py`](https://github.com/agenteer/jevpad/blob/HEAD/jevpad/jev.py), read by a model 2026-12-21</sub>

- **[jevscope](https://github.com/jeiel85/jevscope)** — Local-first visual decision debugger and regression testbench for TypeSafe AI Jev <sub>(upstream description)</sub>
  <sub>`Project` · jeiel85 · `TS` · call site [`packages/provider-typesafe/src/index.ts`](https://github.com/jeiel85/jevscope/blob/HEAD/packages/provider-typesafe/src/index.ts), read 2026-09-24</sub>

- **[JevTape](https://github.com/Hugo-DDT/JevTape)** — A record-and-replay tool for Jev decisions: a CLI, a local proxy and JSON tapes, with replay fully offline.
  <sub>`Project` · hugo-ddt · `Java` · call site [`src/main/java/io/jevtape/cassette/RecordedRequest.java`](https://github.com/Hugo-DDT/JevTape/blob/HEAD/src/main/java/io/jevtape/cassette/RecordedRequest.java), read 2026-09-24</sub>

- **[jevtok-ts](https://github.com/aarzhaev/jevtok-ts)** — Offline token counting and request accounting for Jev in Node.js, a TypeScript port of jevtok. The library counts a request's tokens with no network call, and its CLI can send the same requests to Jev through TypeSafe or OpenRouter to compare the predicted counts with the usage Jev reports. <sub>(written by a model)</sub>
  <sub>`Project` · aarzhaev · `TS` · call site [`src/cli.ts`](https://github.com/aarzhaev/jevtok-ts/blob/HEAD/src/cli.ts), read by a model 2026-11-20</sub>

- **[KITE](https://github.com/HengyuLi-Ozaki-lab/kite_population_simulator)** — Research code for population experiments that use Jev as a typed behavioral kernel: simulated respondents' answers come from Jev, pinned to a versioned model, with sparse corrections from a flagship LLM and the human-model discrepancy propagated into the results; it accompanies an arXiv preprint. <sub>(written by a model)</sub>
  <sub>`Project` · HengyuLi-Ozaki-lab · `Py` · `choice` · `score` · `noul` · call site [`src/kite/kernel/jev.py`](https://github.com/HengyuLi-Ozaki-lab/kite_population_simulator/blob/HEAD/src/kite/kernel/jev.py), read by a model 2026-12-26</sub>

- **[labs](https://github.com/kiarina/labs)** — Small, independent projects for experiments, research, and investigations. <sub>(upstream description)</sub>
  <sub>`Project` · kiarina · `Py` · call site [`2026/09/17/typesafe-jev-evaluation/client.py`](https://github.com/kiarina/labs/blob/HEAD/2026/09/17/typesafe-jev-evaluation/client.py), read 2026-09-22</sub>

- **[magic-jev-ball](https://github.com/mikecann/magic-jev-ball)** — A Magic 8 Ball that asks Jev instead of picking at random. Convex + AI Gateway + three.js. <sub>(upstream description)</sub>
  <sub>`Project` · mikecann · `TS` · call site [`convex/jev.ts`](https://github.com/mikecann/magic-jev-ball/blob/HEAD/convex/jev.ts), read 2026-09-24</sub>

- **[mimicry](https://github.com/jxucoder/mimicry)** — Rewrite AI drafts in your own voice with a bounded TypeSafe feedback loop. <sub>(upstream description)</sub>
  <sub>`Project` · jxucoder · `Py` · call site [`src/mimicry/engine.py`](https://github.com/jxucoder/mimicry/blob/HEAD/src/mimicry/engine.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[n8n-nodes-typesafe](https://github.com/Biztactix/n8n-nodes-typesafe)** — Typesafe AI Node for N8N <sub>(upstream description)</sub>
  <sub>`Plugin` · biztactix · `TS` · call site [`nodes/TypeSafe/TypeSafe.node.ts`](https://github.com/Biztactix/n8n-nodes-typesafe/blob/HEAD/nodes/TypeSafe/TypeSafe.node.ts), read 2026-09-24</sub>

- **[n8n-nodes-typesafe-jev](https://github.com/n3ndor/n8n-nodes-typesafe-jev)** — n8n community node for TypeSafe Jev structured AI decisions <sub>(upstream description)</sub>
  <sub>`Project` · n3ndor · `TS` · call site [`nodes/TypeSafeJev/transport.ts`](https://github.com/n3ndor/n8n-nodes-typesafe-jev/blob/HEAD/nodes/TypeSafeJev/transport.ts), read 2026-09-22</sub>

- **[open-jev-bridge](https://github.com/louis-szeto/open-jev-bridge)** — MCP plugin to connect jev-like system one API (local hosted or typesafe jev) to codex and claude code for decision tasks like compaction, verification judgement, etc. <sub>(upstream description)</sub>
  <sub>`Plugin` · louis-szeto · `JS` · call site [`bin/open-jev-bridge.mjs`](https://github.com/louis-szeto/open-jev-bridge/blob/HEAD/bin/open-jev-bridge.mjs), read 2026-09-24</sub>

- **[openpave-jev](https://github.com/cnrai/openpave-jev)** — A jev command and skill for PAVE and Claude that asks a decision model typed questions (choice, score, noul) to classify, route, score and gate without an LLM round trip, with a confidence floor that exits non-zero when the model is unsure. <sub>(written by a model)</sub>
  <sub>`Plugin` · cnrai · `JS` · `choice` · `score` · `noul` · call site [`lib/http.js`](https://github.com/cnrai/openpave-jev/blob/HEAD/lib/http.js), read by a model 2026-11-23</sub>

- **[openpoke-meets-jev](https://github.com/0xShin0221/openpoke-meets-jev)** — Open source implementation of Poke <sub>(upstream description)</sub>
  <sub>`Project` · 0xshin0221 · `Py` · call site [`server/jev/client.py`](https://github.com/0xShin0221/openpoke-meets-jev/blob/HEAD/server/jev/client.py), read 2026-09-22</sub>

- **[pi-agent-foreman](https://github.com/alexshpunt/pi-agent-foreman)** — Send Pi agents back to work when they stop before the job is done. <sub>(upstream description)</sub>
  <sub>`Project` · alexshpunt · `TS` · call site [`src/classifier.ts`](https://github.com/alexshpunt/pi-agent-foreman/blob/HEAD/src/classifier.ts), read by a model 2026-11-05</sub>

- **[pi-typesafe](https://github.com/twilwa/pi-typesafe)** — Pi coding-agent extension built on the TypeSafe AI System One API (Jev) <sub>(upstream description)</sub>
  <sub>`Plugin` · twilwa · `TS` · call site [`scripts/jev-bench.ts`](https://github.com/twilwa/pi-typesafe/blob/HEAD/scripts/jev-bench.ts), read 2026-09-24</sub>

- **[pong-jev](https://github.com/safzanpirani/pong-jev)** — TypeSafe's Jev plays Atari Pong. One typed Choice question per frame, no coordinates sent to the model. <sub>(upstream description)</sub>
  <sub>`Project` · safzanpirani · `TS` · call site [`src/jev.ts`](https://github.com/safzanpirani/pong-jev/blob/HEAD/src/jev.ts), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[r2r-jev](https://github.com/Thneoly/r2r-jev)** — Persistent governance for AI agents — turn Jev judgments into replayable relation state with R2R. <sub>(upstream description)</sub>
  <sub>`Project` · thneoly · `Rs` · call site [`src/jev.rs`](https://github.com/Thneoly/r2r-jev/blob/HEAD/src/jev.rs), read 2026-09-24</sub>

- **[research_desk](https://github.com/0xnairb/research_desk)** — TypeSafe Jev demonstration for new analyzation — experimenting with Jev for fast analysis of news and tickers <sub>(upstream description)</sub>
  <sub>`Project` · 0xnairb · `Py` · call site [`app/desk/pipeline.py`](https://github.com/0xnairb/research_desk/blob/HEAD/app/desk/pipeline.py), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[risc-jev](https://github.com/i2cjak/RISC-jeV)** — I tortured Jev into being a RISC-V CPU. <sub>(upstream description)</sub>
  <sub>`Project` · i2cjak · `Py` · call site [`jev.py`](https://github.com/i2cjak/RISC-jeV/blob/HEAD/jev.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[river-run-typesafe](https://github.com/ashaazami/river-run-typesafe)** — River shooter game in Python, inspired by Atari's River Raid, played by a TypeSafe AI pilot <sub>(upstream description)</sub>
  <sub>`Project` · ashaazami · `Py` · call site [`typesafe_pilot/pilot.py`](https://github.com/ashaazami/river-run-typesafe/blob/HEAD/typesafe_pilot/pilot.py), read 2026-09-22</sub>

- **[s1 (s1-tui)](https://github.com/tnaftali/s1-tui)** — Terminal UI for System One typed decisions: you type a state and one noul, choice or score question and see the answer with its confidence and full probability spread, from a local Laya model on Apple Silicon (the default) or from Jev on TypeSafe's API. <sub>(written by a model)</sub>
  <sub>`Project` · tnaftali · `Py` · `noul` · `choice` · `score` · call site [`s1.py`](https://github.com/tnaftali/s1-tui/blob/HEAD/s1.py), read by a model 2026-12-02</sub>

- **[scam-shield](https://github.com/ShupingR/scam-shield)** — Scam text message filter powered by TypeSafe's Jev model <sub>(upstream description)</sub>
  <sub>`Project` · shupingr · `TS` · call site [`src/server/check.ts`](https://github.com/ShupingR/scam-shield/blob/HEAD/src/server/check.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[search-function-test](https://github.com/Shifros/Search-Function-Test)** — A test project based on Jev AI, the goal is to build a search function for a blog/article website that has 100s of articles to search from, So the user can actually use the search as chat to question anything and find related answers/articles <sub>(upstream description)</sub>
  <sub>`Project` · shifros · `JS` · call site [`htr-hero/src/lib/typesafeSearch.js`](https://github.com/Shifros/Search-Function-Test/blob/HEAD/htr-hero/src/lib/typesafeSearch.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[second-thought](https://github.com/KNambiarDJsc/second-thought)** — Learning infrastructure for typed probabilistic decisions from System One models (Laya, and typed-decision providers you bring yourself). <sub>(upstream description)</sub>
  <sub>`Project` · knambiardjsc · `Py` · call site [`src/second_thought/adapters/jev.py`](https://github.com/KNambiarDJsc/second-thought/blob/HEAD/src/second_thought/adapters/jev.py), read 2026-09-24</sub>

- **[should-ai-kill-us-all](https://github.com/hellogumbo/should-ai-kill-us-all)** — We ask Jev, TypeSafe AI's System One model, whether AI should kill us all. Every ten minutes. Using the actual headlines. <sub>(upstream description)</sub>
  <sub>`Project` · hellogumbo · `JS` · call site [`functions/api/verdict.js`](https://github.com/hellogumbo/should-ai-kill-us-all/blob/HEAD/functions/api/verdict.js), read 2026-09-22</sub>

- **[System One Playground](https://github.com/dasultras/systemone-playground)** — Web playground for asking atomic choice, noul and score questions and comparing up to three System One models side by side, hosted Jev or local models on Ollama or vLLM, with confidence, margin, entropy and a traffic-light verdict for each answer. <sub>(written by a model)</sub>
  <sub>`Project` · dasultras · `TS` · call site [`lib/backend.ts`](https://github.com/dasultras/systemone-playground/blob/HEAD/lib/backend.ts), read by a model 2026-12-13</sub>

- **[systemone-lite](https://github.com/fritzprix/systemone-lite)** — Toy local System One–style decision API (Jev-shaped). Not affiliated with TypeSafe. <sub>(upstream description)</sub>
  <sub>`Project` · fritzprix · `Py` · call site [`scripts/jevbench_eval.py`](https://github.com/fritzprix/systemone-lite/blob/HEAD/scripts/jevbench_eval.py), read 2026-09-22</sub>

- **[tempo-jev-demo](https://github.com/mychaelangelo/tempo-jev-demo)** — A natural-language task workspace comparing performance across AI models (TypeSafe's Jev, GPT-5.6 Luna, and Gemini 3.8 Flash) <sub>(upstream description)</sub>
  <sub>`Project` · mychaelangelo · `TS` · call site [`src/server/providers/typesafe.ts`](https://github.com/mychaelangelo/tempo-jev-demo/blob/HEAD/src/server/providers/typesafe.ts), read 2026-09-22</sub>

- **[TypeSafe CLI](https://github.com/geilt/typesafe-cli)** — Standard-library Python CLI and agent skill for Jev: it evaluates a state against typed choice, score and noul questions given as flags or JSON, and prints structured answers. The skill tells coding agents when to call it, and USE-CASES.md says when a typed judgment beats a chat model. <sub>(written by a model)</sub>
  <sub>`Project` · geilt · `Py` · `choice` · `score` · `noul` · call site [`typesafe`](https://github.com/geilt/typesafe-cli/blob/HEAD/typesafe), read by a model 2026-11-20 · ⚠ `one commit` `no licence`</sub>

- **[typesafe-assist](https://github.com/JanOstrowka/typesafe-assist)** — Home Assistant Assist conversation agent powered by TypeSafe's Jev (System One) model <sub>(upstream description)</sub>
  <sub>`Project` · janostrowka · `Py` · call site [`custom_components/typesafe_conversation/api.py`](https://github.com/JanOstrowka/typesafe-assist/blob/HEAD/custom_components/typesafe_conversation/api.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[typesafe-comment](https://github.com/Hexdigest123/typesafe-comment)** — Small Python package that uses typesafe.ai to evaluate code comments on certain heuristics <sub>(upstream description)</sub>
  <sub>`Project` · hexdigest123 · `Py` · call site [`typesafe_comment/client.py`](https://github.com/Hexdigest123/typesafe-comment/blob/HEAD/typesafe_comment/client.py), read 2026-09-22 · ⚠ `archived`</sub>

- **[typesafe-jev-examples](https://github.com/rajivkuriakose/typesafe-jev-examples)** — Worked examples for TypeSafe's Jev System One decision model, runnable today through OpenRouter <sub>(upstream description)</sub>
  <sub>`Project` · rajivkuriakose · `Py` · call site [`src/jevx/client.py`](https://github.com/rajivkuriakose/typesafe-jev-examples/blob/HEAD/src/jevx/client.py), read 2026-09-22</sub>

- **[typesafe-jev-mcp](https://github.com/anasbekheit/typesafe-jev-mcp)** — MCP server exposing TypeSafe's Jev model as a typed evaluate tool. <sub>(upstream description)</sub>
  <sub>`Plugin` · anasbekheit · `Rs` · call site [`src/jev.rs`](https://github.com/anasbekheit/typesafe-jev-mcp/blob/HEAD/src/jev.rs), read 2026-09-22</sub>

- **[typesafe-jev-tools](https://github.com/wotai-dev/typesafe-jev-tools)** — A Claude Code hook that asks whether the decision you are writing needs a model at all. Includes a measured 149-row comparison of TypeSafe Jev against Claude Haiku 4.5. <sub>(upstream description)</sub>
  <sub>`Plugin` · wotai-dev · `TS` · call site [`hooks/typesafe-check.sh`](https://github.com/wotai-dev/typesafe-jev-tools/blob/HEAD/hooks/typesafe-check.sh), read 2026-09-24</sub>

- **[typesafe_chess_eval](https://github.com/AliceRoselia/Typesafe_chess_eval)** — An evaluation of typesafe AI chess. As it turns out, the AI isn't doing really well even though chess is not a particularly open-ended game. Still, it's only a prototype and this probably wasn't optimzied for games. <sub>(upstream description)</sub>
  <sub>`Project` · aliceroselia · `Py` · call site [`Chess.py`](https://github.com/AliceRoselia/Typesafe_chess_eval/blob/HEAD/Chess.py), read 2026-09-22</sub>

- **[typesafeai-cli](https://github.com/maddygoround/typesafeai-cli)** — Give your AI agent a CLI companion who has access to TypeSafe AI's Jev. <sub>(upstream description)</sub>
  <sub>`Project` · maddygoround · `Py` · call site [`src/typesafe_cli/client.py`](https://github.com/maddygoround/typesafeai-cli/blob/HEAD/src/typesafe_cli/client.py), read 2026-09-24</sub>

- **[vd-jev](https://github.com/ondata/vd-jev)** — VisiData plugin that asks a closed question about every cell of a text column through OpenRouter's decision models, Jev by default, and writes the answers back as typed columns: a noul probability, a choice label or a score position, each with its confidence and per-option probabilities. <sub>(written by a model)</sub>
  <sub>`Plugin` · ondata · `Py` · `noul` · `choice` · `score` · call site [`vd_jev.py`](https://github.com/ondata/vd-jev/blob/HEAD/vd_jev.py), read by a model 2026-11-21</sub>

- **[wellposed](https://github.com/suraj-phanindra/wellposed)** — Lint your jev requests before they come back confidently wrong.
  <sub>`Project` · suraj-phanindra · `JS` · call site [`skills/wellposed/scripts/semantic.mjs`](https://github.com/suraj-phanindra/wellposed/blob/HEAD/skills/wellposed/scripts/semantic.mjs), read 2026-09-24</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
