# Search & ranking

<sub>[awesome-jev](../../README.md) · [中文](search-ranking.zh-CN.md)</sub>

_Score or re-rank candidates from a cheaper retrieval step._

Every catalogued example of this decision — 160 of them. The same rows, with caveats, are in [the index](../../README.md#search--ranking); [the site](https://kydlikebtc.github.io/awesome-jev/?p=search-ranking&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#search-ranking): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 3 · call site 156 · wire shape 0 · example only 0 · independent reports 11 · negative results 3 · no file cited 4. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [Cookbook: Classifying RAG passages](https://docs.typesafe.ai/cookbooks/classifying_rag_passages) <sub>`Official docs` · `Py`</sub>
- [Cookbook: Line-by-line search](https://docs.typesafe.ai/cookbooks/semantic_find) <sub>`Official docs` · `Py` · `choice` · `noul`</sub>
- [Cookbook: Re-ranking](https://docs.typesafe.ai/cookbooks/rerank_typesafe) <sub>`Official docs` · `Py`</sub>

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](../benchmarks.md) sets every benchmark's measurement side by side.

- **[Cookbook: Classifying RAG passages](https://docs.typesafe.ai/cookbooks/classifying_rag_passages)** ⭐ — Scores each retrieved passage, then decides in code which reach the answering model — keeping contradictory ones flagged and dropping ones carrying prompt injection.
  <sub>`Official docs` · `Py`</sub>

- **[Cookbook: Line-by-line search](https://docs.typesafe.ai/cookbooks/semantic_find)** ⭐ — Semantic search over a terms-of-service document: one request scores 218 line ids with a Choice, and a Noul checks whether the document answers at all.
  <sub>`Official docs` · `Py` · `choice` · `noul`</sub>

- **[Cookbook: Re-ranking](https://docs.typesafe.ai/cookbooks/rerank_typesafe)** ⭐ — Re-ranks 30-passage BM25 shortlists for 40 legal queries with one question per query-candidate pair, reporting large top-1 and top-10 gains.
  <sub>`Official docs` · `Py`</sub>

- **[AutoGPT TypeSafe blocks](https://github.com/Significant-Gravitas/AutoGPT/tree/master/autogpt_platform/backend/backend/blocks/typesafe)** — Seven production blocks — choice, score, yes/no, ask-many, route, pick-best, filter — with a UTF-8 byte budget, verbatim wire capture and eleven test files.
  <sub>`Project` · ★100k+ · `Py` · `choice` · `score` · `noul` · call site [`autogpt_platform/backend/backend/blocks/typesafe/_client.py`](https://github.com/Significant-Gravitas/AutoGPT/blob/HEAD/autogpt_platform/backend/backend/blocks/typesafe/_client.py), read 2026-09-22</sub>

- **[FastMCP jev_search transform](https://github.com/PrefectHQ/fastmcp/blob/main/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py)** — Two-stage MCP tool search: a wide Choice coarse-ranks the whole catalogue, then a shortlist gets full descriptions plus one Noul each to decide whether it does the job at all.
  <sub>`Project` · ★10k+ · `Py` · `choice` · `noul` · call site [`fastmcp_slim/fastmcp/experimental/transforms/jev_search.py`](https://github.com/PrefectHQ/fastmcp/blob/HEAD/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py), read 2026-09-22</sub>

- **[Hindsight](https://github.com/hindsightai/hindsight)** — Agent memory server that can hand two jobs to a decision model: re-ranking a recall pool with one Noul per candidate, optionally dropping unhelpful and duplicate memories, and settling easy consolidation cases with Choice questions before the LLM sees them. <sub>(written by a model)</sub>
  <sub>`Project` · ★10k+ · vectorize-io · `Py` · `noul` · `choice` · call site [`hindsight-api-slim/hindsight_api/engine/decision_model.py`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-api-slim/hindsight_api/engine/decision_model.py), read by a model 2026-11-05</sub>

- **[jcode: memory recall without embeddings](https://github.com/1jehuang/jcode)** — Replaces the whole retrieval stack for memory recall — no embeddings, no BM25, no reranker — with one batched Noul per candidate memory.
  <sub>`Project` · ★10k+ · `Rs` · `noul` · call site [`crates/jcode-base/src/jev.rs`](https://github.com/1jehuang/jcode/blob/HEAD/crates/jcode-base/src/jev.rs), read 2026-09-22</sub>

- **[LanceDB TypeSafeReranker](https://github.com/lancedb/lancedb/blob/main/python/python/lancedb/rerankers/typesafe.py)** — A vector-database reranker that asks one Noul per result and uses the yes-probability as an absolute relevance score, comparable across queries.
  <sub>`Project` · ★10k+ · `Py` · `noul` · call site [`python/python/lancedb/rerankers/typesafe.py`](https://github.com/lancedb/lancedb/blob/HEAD/python/python/lancedb/rerankers/typesafe.py), read 2026-09-22</sub>

- **[oh-my-pi](https://github.com/can1357/oh-my-pi)** — ⌥ Coding agent with the IDE wired in
  <sub>`Project` · ★10k+ · can1357 · `TS` · call site [`packages/ai/src/judgment/native.ts`](https://github.com/can1357/oh-my-pi/blob/HEAD/packages/ai/src/judgment/native.ts), read by a model 2026-11-05</sub>

- **[OpenViking: retrieval reranking](https://github.com/volcengine/OpenViking)** — One Noul per candidate document in a single batched request, with the yes-probability used directly as the relevance score.
  <sub>`Project` · ★10k+ · `Py` · `noul` · call site [`openviking/models/rerank/jev_rerank.py`](https://github.com/volcengine/OpenViking/blob/HEAD/openviking/models/rerank/jev_rerank.py), read 2026-09-22</sub>

- **[XERJ](https://github.com/xerj-org/xerj)** — Local-first search engine and MCP server in one Rust binary. Its optional `rerank` stage asks Jev one `noul` per top hit (does `document` answer the query in the state?) and re-sorts by the probabilities. The authors report FiQA nDCG@10 rising from 0.24 to 0.36, about $0.64 for 648 searches. <sub>(written by a model)</sub>
  <sub>`Project` · ★10k+ · xerj-org · `Rs` · `noul` · call site [`engine/crates/xerj-rerank/src/lib.rs`](https://github.com/xerj-org/xerj/blob/HEAD/engine/crates/xerj-rerank/src/lib.rs), read by a model 2026-10-26 · ⚠ `vendor numbers`</sub>

- **[jev-chat-jarvis](https://github.com/jev-chat/jev-chat-jarvis)** — An Android reply co-pilot that judges intent, timing and risk from on-screen text, while separate models handle OCR and drafting.
  <sub>`Project` · ★1k+ · `Java` · `choice` · `score` · `noul` · call site [`cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt`](https://github.com/jev-chat/jev-chat-jarvis/blob/HEAD/cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt), read 2026-09-22</sub>

- **[jevgrep (dzhng)](https://github.com/dzhng/jevgrep)** — CLI and agent skill that finds code by asking what it does: `jg "How are telemetry events recorded?" ./repo` has Jev judge relevance across folders, files and declarations and returns files and verbatim excerpts. The author reports the same 8 of 10 SWE-bench tasks solved at ~30% lower cost. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · dzhng · `TS` · `noul` · call site [`packages/core/test-node/provider-protocol.mjs`](https://github.com/dzhng/jevgrep/blob/HEAD/packages/core/test-node/provider-protocol.mjs), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[kody](https://github.com/kody-hq/kody)** — Cloud home for an AI agent's memory, keys, code and automations, served over MCP from Cloudflare Workers. On paid plans, when hybrid search returns an unclear pool, Jev scores each candidate on a four-level relevance rubric and weak ones are dropped; failure or low confidence keeps the hybrid order. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★1k+ · kentcdodds · `TS` · call site [`packages/worker/src/mcp/tools/search-jev-rerank.ts`](https://github.com/kody-hq/kody/blob/HEAD/packages/worker/src/mcp/tools/search-jev-rerank.ts), read 2026-09-22</sub>

- **[memsearch](https://github.com/zilliztech/memsearch)** — Shared semantic memory for AI coding agents such as Claude Code and Codex, kept as Markdown with a Milvus index. Optional Jev reranking sends the query and every candidate in one request, a noul per passage on whether it states what the query asks, and sorts results by those probabilities. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★1k+ · zilliztech · `Py` · call site [`src/memsearch/jev_reranker.py`](https://github.com/zilliztech/memsearch/blob/HEAD/src/memsearch/jev_reranker.py), read 2026-09-22</sub>

- **[no-mistakes: Jev review pre-brief, measured and retired](https://github.com/kunchenguid/no-mistakes/pull/1165)** — One Score per candidate file to pre-brief code review — measured twice, then removed: more billed input for essentially no wall-clock gain, and offline replay showed the candidate list could not reach where review findings land.
  <sub>`Benchmark` · ★1k+ · `Go` · `score` · author's conclusion: unfavourable (author-stated, not reproduced here)</sub>

- **[pg-jev](https://github.com/realZachi/pg-jev)** — A real PostgreSQL extension exposing the primitives as SQL functions, so a semantic decision can appear in a WHERE clause over any row type.
  <sub>`Project` · ★1k+ · `Py` · `sh` · `choice` · `score` · `noul` · call site [`sql/jev--0.2.0.sql`](https://github.com/realZachi/pg-jev/blob/HEAD/sql/jev--0.2.0.sql), read 2026-09-22</sub>

- **[Apple RAG](https://github.com/BingoWon/apple-rag-mcp)** — MCP server and CLI over Apple developer documentation and WWDC transcripts: hybrid symbol and vector recall finds candidate passages, then Jev scores each from unrelated to directly useful for the query, respecting its API, platform and OS version constraints; the best return with URLs. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · BingoWon · `TS` · `score` · call site [`worker/services/reranker.ts`](https://github.com/BingoWon/apple-rag-mcp/blob/HEAD/worker/services/reranker.ts), read by a model 2026-11-27</sub>

- **[Blink](https://github.com/ellipsis-dev/blink)** — Uses Jev as a codebase navigator: at each directory level it decides which files are most relevant to the question, then descends.
  <sub>`Project` · ★100+ · `TS` · `choice` · call site [`src/search.ts`](https://github.com/ellipsis-dev/blink/blob/HEAD/src/search.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Coding Agent Toolkit](https://github.com/GaganSD/coding-agent-toolkit)** — Extensions for the Pi coding agent. In pi-web-search, Jev judges each search result: whether its excerpt answers the query, is off-topic or is self-contained, which safety category it falls in such as prompt injection, and whether the results together answer without another search. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · GaganSD · `TS` · `noul` · `choice` · call site [`pi-web-search/src/classifier/judge.ts`](https://github.com/GaganSD/coding-agent-toolkit/blob/HEAD/pi-web-search/src/classifier/judge.ts), read by a model 2026-11-27</sub>

- **[deepdoc](https://github.com/oqura-ai/deepdoc)** — Local deep-research tool that turns your own files into a Markdown report: Jev answers four nouls on each passage Qdrant returns (relevant, usable evidence, contradicts the query, prompt injection) to filter and rerank it, then one noul per required subsection decides whether to research again. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · oqura-ai · `Py` · `noul` · call site [`deepresearch/jev_integration.py`](https://github.com/oqura-ai/deepdoc/blob/HEAD/deepresearch/jev_integration.py), read by a model 2026-12-10 · ⚠ `3rd-party key`</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)** — DeepSeek Harness plugin with twelve opt-in features using Jev as the judgment model: skill selection and glob-result ranking (one `noul` per candidate), completion and goal checks, drift reminders, interjection routing, tool-output and test-log filtering, and approval of single workspace operations. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · luobosibing2 · `TS` · `noul` · call site [`packages/jev/src/selection.ts`](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts), read by a model 2026-10-28</sub>

- **[hippo-memory](https://github.com/kitfunso/hippo-memory)** — Biologically-inspired memory for AI agents. Decay, retrieval strengthening, consolidation. Zero runtime deps, SQLite, MCP. Benchmarked retrieval with an opt-in TypeSafe Jev reranker.
  <sub>`Benchmark` · ★100+ · kitfunso · `TS` · call site [`src/infra/rerankers/endpoint.ts`](https://github.com/kitfunso/hippo-memory/blob/HEAD/src/infra/rerankers/endpoint.ts), read by a model 2026-11-05 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jegrep](https://github.com/can1357/jegrep)** — Semantic grep for code with no index or embeddings: Jev nouls judge each path, then the passages read, against your description, each a yes probability so thresholds hold across batches; hits come back as line ranges. The author puts a typical search over a few thousand files at about $0.005. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · can1357 · `Rs` · call site [`src/jev.rs`](https://github.com/can1357/jegrep/blob/HEAD/src/jev.rs), read 2026-09-22</sub>

- **[jev-doc-search](https://github.com/VectifyAI/jev-doc-search)** — Tutorial for finding the page that answers a question in a long PDF with Jev's `Choice`: one option per page for short documents, and for long ones a walk down a PageIndex tree, one small `Choice` per level over section titles and summaries, so neither the 255-option nor the 32k-token limit is hit. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★100+ · VectifyAI · `Py` · `choice` · call site [`page_search.py`](https://github.com/VectifyAI/jev-doc-search/blob/HEAD/page_search.py), read by a model 2026-10-26 · ⚠ `3rd-party key`</sub>

- **[jev-mcp](https://github.com/jkudish/jev-mcp)** — A ready-made judgement toolbox for agents: fact verification, content screening, semantic ranking, classification and extraction as separate tools.
  <sub>`Plugin` · ★100+ · `JS` · `choice` · `score` · `noul` · call site [`src/provider.ts`](https://github.com/jkudish/jev-mcp/blob/HEAD/src/provider.ts), read 2026-09-22</sub>

- **[jev-search](https://github.com/superagents-lab/jev-search)** — Jev-driven web search: chooses the recency window and the best query rewrite, then reranks results in batches with one noul each.
  <sub>`Project` · ★100+ · `TS` · `choice` · `noul` · call site [`src/lib/typesafe.ts`](https://github.com/superagents-lab/jev-search/blob/HEAD/src/lib/typesafe.ts), read 2026-09-22</sub>

- **[jev-shell-history](https://github.com/mrnugget/jev-shell-history)** — Fish-style zsh history autosuggestions, ranked by Jev rather than by recency.
  <sub>`Project` · ★100+ · mrnugget · `TS` · call site [`src/cli.ts`](https://github.com/mrnugget/jev-shell-history/blob/HEAD/src/cli.ts), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[jev4pg](https://github.com/Sheltercosmo/jev4pg)** — Natural-language SQL and 41 semantic operators for PostgreSQL. Filtering, extraction, ranking, matching and verification go to Jev in bounded batches with validated answers; a choice option needs 0.55 and a noul 0.8 to count. The authors report 98% accuracy against 92% for pg-jev's request path. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · Sheltercosmo · `Py` · `choice` · `noul` · call site [`sdd/generic/jev.py`](https://github.com/Sheltercosmo/jev4pg/blob/HEAD/sdd/generic/jev.py), read by a model 2026-10-26 · ⚠ `vendor numbers`</sub>

- **[Jevbox](https://github.com/extend-hq/jevbox)** — Self-hosted, permission-aware document library whose search runs on a decision model: Jev walks categories, documents and sections with choice questions in a beam search, scores each source passage's usefulness, and picks folders for new documents; a chat model then answers with citations. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · extend-hq · `TS` · `choice` · `score` · call site [`server/jev.ts`](https://github.com/extend-hq/jevbox/blob/HEAD/server/jev.ts), read by a model 2026-11-26 · ⚠ `3rd-party key`</sub>

- **[jevgrep](https://github.com/nassim-arifette/jevgrep)** — Code search for agents that lack the symbol name: it splits the authorized repository into fragments, asks a Jev noul per fragment whether it answers your question, and returns the exact excerpts with paths and line numbers, via CLI or local MCP. Remote calls stay off until enabled per project. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · nassim-arifette · `TS` · call site [`experiments/jev-contract/probe.mjs`](https://github.com/nassim-arifette/jevgrep/blob/HEAD/experiments/jev-contract/probe.mjs), read 2026-09-24</sub>

- **[jevmem](https://github.com/Avinash-jetwani/jevmem)** — Project memory for Claude Code, Cursor and Codex: a Jev noul asks if a decision is worth keeping, kept ones go to JEVMEM.md and return when relevant, and edits and commands are checked against them. Author's runs: Claude followed them in 66 of 72 sessions, 28 without, 67 with a hand-kept CLAUDE.md. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · avinash-jetwani · `TS` · call site [`src/jev.ts`](https://github.com/Avinash-jetwani/jevmem/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[jgrep](https://github.com/keltokhy/jgrep)** — grep where the pattern is a description: each line becomes one Jev noul, matched at probability 0.5 by default, judged concurrently and printed in input order, so it works on tail -f. On 994 Hacker News titles the author measured 4.6 seconds and $0.012 for one description. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · keltokhy · `Py` · call site [`bench/code_review.py`](https://github.com/keltokhy/jgrep/blob/HEAD/bench/code_review.py), read 2026-09-22</sub>

- **[neo4jev](https://github.com/jexp/neo4jev)** — Puts Jev inside a knowledge graph traversal: at each node it decides which edge is most worth following.
  <sub>`Project` · ★100+ · `Py` · `choice` · call site [`src/neo4jev/navigator.py`](https://github.com/jexp/neo4jev/blob/HEAD/src/neo4jev/navigator.py), read 2026-09-22</sub>

- **[neurolink](https://github.com/juspay/neurolink)** — The pipe layer of an AI nervous system: one interface connecting provider neurons to an application, across three inference types — generate, stream, and decide. Decide returns typed, calibrated judgments (boolean/choice/score) via TypeSafe Jev or the open-weights Laya, not text.
  <sub>`Plugin` · ★100+ · juspay · `TS` · call site [`src/lib/providers/typesafe.ts`](https://github.com/juspay/neurolink/blob/HEAD/src/lib/providers/typesafe.ts), read 2026-09-22</sub>

- **[RikkaHub Plus · Lantern](https://github.com/MiaoWuNYA/rikkahub-sillytavern-android)** — Android chat client for SillyTavern-style character roleplay, a Kotlin fork of RikkaHub. Optional Jev decisioning asks a `noul` per stored memory (is it relevant to this conversation?) in place of embedding search, and gives the main model a `judge` tool for yes/no, choice and score questions. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · MiaoWuNYA · `Kt` · `noul` · `choice` · `score` · call site [`app/src/main/java/me/rerere/rikkahub/data/ai/jev/JevPrompts.kt`](https://github.com/MiaoWuNYA/rikkahub-sillytavern-android/blob/HEAD/app/src/main/java/me/rerere/rikkahub/data/ai/jev/JevPrompts.kt), read by a model 2026-10-29 · ⚠ `3rd-party key`</sub>

- **[SiftRank](https://github.com/noperator/siftrank)** — Go CLI and library that ranks large collections of text against a prompt over repeated randomized batches. With `--provider jev`, each batch becomes one Jev request with a `noul` per pair of items (should this one rank ahead of that one?), and the summed probabilities order the batch. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · noperator · `Go` · `noul` · call site [`pkg/siftrank/jev_provider.go`](https://github.com/noperator/siftrank/blob/HEAD/pkg/siftrank/jev_provider.go), read by a model 2026-10-29</sub>

- **[skillbox](https://github.com/kitze/skillbox)** — Self-hosted, versioned skills library for AI agents with MCP and scoped clients: its optional recommendations ask Jev one score question per candidate skill, rating from 0 to 4 how useful it is for the task, and fall back to deterministic search without a key or on failure. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · kitze · `TS` · `score` · call site [`src/server/recommendations.ts`](https://github.com/kitze/skillbox/blob/HEAD/src/server/recommendations.ts), read by a model 2026-12-04</sub>

- **[skillranker](https://github.com/Dicklesworthstone/skillranker)** — Ranks an agent's skills for the next step using live session context, with Claude Code hooks.
  <sub>`Plugin` · ★100+ · dicklesworthstone · `Rs` · call site [`src/jev/endpoint.rs`](https://github.com/Dicklesworthstone/skillranker/blob/HEAD/src/jev/endpoint.rs), read 2026-09-22</sub>

- **[sys1grep](https://github.com/uehaj/sys1grep)** — grep by meaning, now named sys1grep: for every line Jev answers a noul on whether the line matches a meaning, such as network failure, and a threshold decides. Meanings combine with AND, OR and NOT, a regex can prefilter lines, and the meaning and the text can be in different languages. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · uehaj · `JS` · call site [`sys1grep.mjs`](https://github.com/uehaj/sys1grep/blob/HEAD/sys1grep.mjs), read by a model 2026-11-05</sub>

- **[vector-graph-rag](https://github.com/zilliztech/vector-graph-rag)** — Graph RAG that stores entities and relations as vectors in Milvus, no graph database. Two-stage Jev reranking asks a noul per candidate relation against the query, then scores the passages of the top relations; by the author's run, 86.61% average Recall@5 on MuSiQue and 2Wiki, 1,000 questions each. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · zilliztech · `Py` · call site [`src/vector_graph_rag/llm/jev.py`](https://github.com/zilliztech/vector-graph-rag/blob/HEAD/src/vector_graph_rag/llm/jev.py), read 2026-09-22</sub>

- **[warrenduffer](https://github.com/arimanyus/warrenduffer)** — Intraday trading bot for Indian stocks placing real orders, with no paper mode: Jev ranks Nifty 50 names in two stages and decides take-profit and exits; code sizes each trade, sets the stop and halts at the daily loss cap, via Zerodha Kite or Kotak Neo. A replay runs the same loop on a past day. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · arimanyus · `TS` · call site [`src/model/jev.ts`](https://github.com/arimanyus/warrenduffer/blob/HEAD/src/model/jev.ts), read 2026-09-24</sub>

- **[webctl](https://github.com/dorkitude/webctl)** — Web search CLI for agents: it queries 3 search backends, has Jev score each result against the query and goal (on topic, from a good source), keeps the best and dedupes them with MinHash and Jev. With --filter-chunks it scrapes the top pages and keeps only the chunks Jev judges relevant. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · dorkitude · `Go` · call site [`internal/jev/client.go`](https://github.com/dorkitude/webctl/blob/HEAD/internal/jev/client.go), read 2026-09-22</sub>

- **[狗头军师 Jev Chat](https://github.com/shengjidaguai-china/goutoujunshi-chat)** — Chat-reply assistant (desktop overlay, Android floating assistant, iOS keyboard) built on Jev Android. From the visible chat or a screenshot it asks Jev the literal question, the other person's intent, a danger level, whether to reply now and the best action, then has Jev pick among drafted replies. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · shengjidaguai-china · `Kt` · `choice` · `score` · `noul` · call site [`integrations/jev_android/app/src/main/java/com/jev/probe/jev/JevQuestions.kt`](https://github.com/shengjidaguai-china/goutoujunshi-chat/blob/HEAD/integrations/jev_android/app/src/main/java/com/jev/probe/jev/JevQuestions.kt), read by a model 2026-10-26 · ⚠ `3rd-party key`</sub>

- **[Ad Lab](https://github.com/artemnovitckii/ad-pattern-lab)** — Turns competitor ads into a searchable research library: Jev reads each creative image directly and classifies it along seven dimensions with choice and score questions, so you can filter and find examples worth studying before making your next ad. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · artemnovitckii · `JS` · `choice` · `score` · call site [`lib/providers.mjs`](https://github.com/artemnovitckii/ad-pattern-lab/blob/HEAD/lib/providers.mjs), read by a model 2026-12-18</sub>

- **[App Store Indexor](https://github.com/soloiaros/archies-appstore-lookup)** — Finds App Store apps from a loose description: embeddings and keywords shortlist at most 120, then one Jev request through OpenRouter asks a noul per app on whether it fits; apps under 30% are dropped, and when the best is under 65% one more request adds apps sharing the hits' tags. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · soloiaros · `TS` · `noul` · call site [`lib/jev/score.ts`](https://github.com/soloiaros/archies-appstore-lookup/blob/HEAD/lib/jev/score.ts), read by a model 2026-12-10</sub>

- **[every](https://github.com/sufianetaouil/every)** — Ask a yes/no question of every function in a codebase. Ranked answers in seconds, for cents. Grep whose pattern is a question, powered by TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · sufianetaouil · `Py` · call site [`reference/probe_jev.py`](https://github.com/sufianetaouil/every/blob/HEAD/reference/probe_jev.py), read 2026-09-22</sub>

- **[grev](https://github.com/aurorainfra/grev)** — Unix filters that ask questions instead of matching patterns: `grev 'is a vegan meal' menu.txt` keeps the lines Jev says yes to, with related tools that use a choice's confidence or a path score. Pins jev-1.13.0 because thresholds are tuned per model version. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · aurorainfra · `Go` · call site [`internal/jev/price.go`](https://github.com/aurorainfra/grev/blob/HEAD/internal/jev/price.go), read by a model 2026-10-24</sub>

- **[HelpMe JEV](https://github.com/GuSheng107/helpme-jev)** — Self-hosted helper for tricky conversations and everyday decisions: Jev analyzes a chat's intent, risk, emotion and needs, answers your own yes/no, choice and score questions, and ranks candidate replies that an LLM drafts. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · GuSheng107 · `Py` · `noul` · `choice` · `score` · call site [`app/clients/jev_client.py`](https://github.com/GuSheng107/helpme-jev/blob/HEAD/app/clients/jev_client.py), read by a model 2026-12-18</sub>

- **[Hermes Switchyard](https://github.com/bgrablin/hermes-switchyard)** — Hermes Agent plugin that hands a session's small decisions to Jev and acts on the answers within limits you set: the reasoning effort each turn needs, which skill to load, which control to click in computer use, and re-ranking past-session search, with a local receipt of each. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · bgrablin · `Py` · `choice` · `noul` · `score` · call site [`hermes_switchyard/client.py`](https://github.com/bgrablin/hermes-switchyard/blob/HEAD/hermes_switchyard/client.py), read by a model 2026-11-07</sub>

- **[hermes-jev](https://github.com/keeltrace/hermes-nerve)** — Typed System One decisions, ranking, verification, and an opt-in Hermes tool gate using TypeSafe Jev.
  <sub>`Project` · ★10+ · keeltrace · `Py` · call site [`hermes_nerve/client.py`](https://github.com/keeltrace/hermes-nerve/blob/HEAD/hermes_nerve/client.py), read 2026-09-22</sub>

- **[hev reranker](https://github.com/hev/reranker)** — Python library from the talk Decision Models as Rerankers: rerank() scores documents with a decision model, Jev by default, asking a noul relevance question per document, one at a time or in a batch, or one choice over all the documents, and returns them best first. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · hev · `Py` · `noul` · `choice` · call site [`hev_rerank/jev.py`](https://github.com/hev/reranker/blob/HEAD/hev_rerank/jev.py), read by a model 2026-12-04</sub>

- **[jev](https://github.com/BorisLeMeec/jev)** — A claude code plugin for jev <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · borislemeec · `Go` · call site [`internal/typesafe/client.go`](https://github.com/BorisLeMeec/jev/blob/HEAD/internal/typesafe/client.go), read 2026-09-22</sub>

- **[Jev Account Filter](https://github.com/caiweihan/jev-account-filter)** — Screens video-platform accounts (Douyin, Kuaishou, YouTube, Bilibili) as dataset sources: from an account's titles, thumbnails, name and bio, one Jev request picks its category, the probability it is relevant, each video's relevance and the best video. Sign-language creators are the tested case. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · caiweihan · `Py` · `choice` · `noul` · call site [`account_filter/screening/classifier.py`](https://github.com/caiweihan/jev-account-filter/blob/HEAD/account_filter/screening/classifier.py), read by a model 2026-10-31</sub>

- **[Jev Chat Jarvis (iOS keyboard)](https://github.com/jev-chat/jev-chat-jarvis-ios)** — iOS keyboard version of Jev Chat Jarvis: copy a message in any chat app and the custom keyboard shows Jev's read of its intent (a `choice`) and risk (a `score`), plus drafted replies that Jev ranks with another `choice`; one tap inserts a reply. An optional extension reads the screen by local OCR. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · jev-chat · `Swift` · `choice` · `score` · call site [`Shared/JevJudge.swift`](https://github.com/jev-chat/jev-chat-jarvis-ios/blob/HEAD/Shared/JevJudge.swift), read by a model 2026-10-30 · ⚠ `3rd-party key`</sub>

- **[Jev Graph Search](https://github.com/Emlembow/jev-graph-search)** — Finds notes and passages in a local Obsidian vault or Logseq folder for an AI agent: it builds a shortlist on your machine, then asks Jev a relevance noul per candidate and ranks by it, returning the original passage with its source. Comes as a CLI and an agent skill. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Emlembow · `JS` · `noul` · call site [`src/jev.js`](https://github.com/Emlembow/jev-graph-search/blob/HEAD/src/jev.js), read by a model 2026-11-03</sub>

- **[Jev RAG](https://github.com/aifabrice/jev-rag)** — Indexes local documents with SQLite FTS5/BM25, then asks one Jev Noul per candidate passage and sorts by the returned relevance probability before optionally generating a cited answer.
  <sub>`Project` · ★10+ · aifabrice · `Py` · `noul` · call site [`local_kb.py`](https://github.com/aifabrice/jev-rag/blob/HEAD/local_kb.py), read 2026-09-26 · ⚠ `3rd-party key` `AI-written` `self-submitted`</sub>

- **[JEV Reranking Comparisons](https://github.com/carlaiau/jev-reranking)** — Benchmark of Jev as a zero-shot reranker: one noul per query and candidate asks whether it is relevant, and the probabilities reorder BM25 runs on MS MARCO passage and document sets (TREC DL 2019) and TREC-1 WSJ, against published BERT rerankers, with time and cost. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · carlaiau · `Py` · `noul` · call site [`reranking/jev.py`](https://github.com/carlaiau/jev-reranking/blob/HEAD/reranking/jev.py), read by a model 2026-11-07</sub>

- **[jev-axi](https://github.com/shiftynick/jev-axi)** — CLI that puts Jev in front of coding agents: a Claude Code or Codex hook asks whether each command is destructive or leaks secrets and blocks it or asks, and recipes review diffs, triage build logs, gate commits and pushes, and rank files; a GitHub Action is included. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · shiftynick · `TS` · `noul` · `score` · `choice` · call site [`src/recipes/questions.ts`](https://github.com/shiftynick/jev-axi/blob/HEAD/src/recipes/questions.ts), read by a model 2026-12-04 · ⚠ `vendor numbers`</sub>

- **[jev-cli (jevctl)](https://github.com/Nasrallah-AL/jev-cli)** — Command-line tool (npm jevctl) for typed judgments: verify asks Jev whether evidence supports, contradicts or says nothing about each claim and which item it rests on, and other commands screen for injection, classify, extract, find, rerank, match, route, gate tool calls and compact transcripts. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Nasrallah-AL · `TS` · `choice` · call site [`src/core/verify.ts`](https://github.com/Nasrallah-AL/jev-cli/blob/HEAD/src/core/verify.ts), read by a model 2026-12-04</sub>

- **[jev-judge-mcp](https://github.com/PyModel/jev-judge-mcp)** — Typed judgment tools for MCP agents. TypeSafe's Jev model as verify, screen, find, classify, rerank, decide, compare, extract, review, gate, and score: the model judges, policy decides auto, review, or escalate. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · pymodel · `Py` · call site [`src/jev_judge_mcp/domain/questions.py`](https://github.com/PyModel/jev-judge-mcp/blob/HEAD/src/jev_judge_mcp/domain/questions.py), read 2026-09-24</sub>

- **[jev-rag-benchmark](https://github.com/erendikmenn/jev-rag-benchmark)** — Reproducible benchmark for measuring Jev reranking quality, latency, and cost in RAG <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · erendikmenn · `Py` · call site [`src/jev_rag_benchmark/rerankers.py`](https://github.com/erendikmenn/jev-rag-benchmark/blob/HEAD/src/jev_rag_benchmark/rerankers.py), read 2026-09-22 · author's conclusion: favourable (author-stated, not reproduced here)</sub>

- **[jev-recall](https://github.com/samdotmak/jev-recall)** — Retrieve by relevance, not resemblance: filter an AI assistant's memories with TypeSafe's Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · samdotmak · `TS` · call site [`src/jev_recall/core.py`](https://github.com/samdotmak/jev-recall/blob/HEAD/src/jev_recall/core.py), read 2026-09-22</sub>

- **[jev-rerank-bench](https://github.com/anessbelbati/jev-rerank-bench)** — An independent head-to-head against dedicated rerankers across fourteen datasets.
  <sub>`Benchmark` · ★10+ · anessbelbati · `Py` · call site [`rerankers/jev.py`](https://github.com/anessbelbati/jev-rerank-bench/blob/HEAD/rerankers/jev.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-reranker](https://github.com/hotchpotch/jev-reranker)** — Jev-powered relevance filtering and reranking for RAG in Python. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · hotchpotch · `Py` · call site [`src/jev_reranker/reranker.py`](https://github.com/hotchpotch/jev-reranker/blob/HEAD/src/jev_reranker/reranker.py), read 2026-09-24</sub>

- **[jev-retrieval](https://github.com/romeromarcelo/jev-retrieval)** — Semantic code and document search CLI — BM25 recall + TypeSafe Jev calibrated precision <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · romeromarcelo · `Rs` · call site [`src/jev/client.rs`](https://github.com/romeromarcelo/jev-retrieval/blob/HEAD/src/jev/client.rs), read 2026-09-24</sub>

- **[jev-search](https://github.com/larguesa/jev-search)** — Experimental semantic line search with TypeSafe Jev via OpenRouter. Python CLI with no runtime dependencies. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · larguesa · `Py` · call site [`jev_search.py`](https://github.com/larguesa/jev-search/blob/HEAD/jev_search.py), read 2026-09-22</sub>

- **[jev-search-rerank-eval](https://github.com/zhuyansen/jev-search-rerank-eval)** — Does a TypeSafe Jev rerank beat embedding search? Graded relevance eval (9,831 pairs, 164 zh/en queries) over the Agent Skills Hub catalog, with the judge-circularity bias measured. <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · zhuyansen · `Py` · call site [`src/jse/openrouter.py`](https://github.com/zhuyansen/jev-search-rerank-eval/blob/HEAD/src/jse/openrouter.py), read 2026-09-24 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-skill-router](https://github.com/shimo4228/jev-skill-router)** — Claude Code hook asking Jev which installed skill fits each prompt: a choice ranks all skills beside three noul gates, then a choice and a noul per skill judge the top three, none suggested under 0.30. Shadow mode only logs; in the author's week, 28 of 539 suggestions were followed by that skill. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · shimo4228 · `Py` · call site [`scripts/jev_client.py`](https://github.com/shimo4228/jev-skill-router/blob/HEAD/scripts/jev_client.py), read 2026-09-22 · ⚠ `measured, not adopted`</sub>

- **[jevcrawl](https://github.com/RayenMlayeh/jevcrawl)** — MCP server and CLI that crawls a website for an agent's question. Per page, one Jev request asks a `noul` for every text block (does it help answer the goal?) and two for every link (leads to the answer, or to a section about it); a last `noul` asks whether the kept excerpts fully answer the goal. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · RayenMlayeh · `Py` · `noul` · call site [`jevcrawl/decide/questions.py`](https://github.com/RayenMlayeh/jevcrawl/blob/HEAD/jevcrawl/decide/questions.py), read by a model 2026-10-28 · ⚠ `vendor numbers`</sub>

- **[JevGPT: Thinking Fast and Slow in Autonomous Research](https://github.com/sunyasheng/JevGPT)** — Research agent from arXiv 2610.18272. GPT-5.5 plans searches and writes the answer; in BrowseComp-Plus QA, Jev answers a Choice over numbered source lines (where is the answer) and a Noul (does the region address it) per document region and query, in parallel. GPT gets the original lines.
  <sub>`Project` · ★10+ · sunyasheng · `TS` · `Py` · `choice` · `noul` · call site [`runtime/pi-serini/src/extensions/jev_find_v1.ts`](https://github.com/sunyasheng/JevGPT/blob/HEAD/runtime/pi-serini/src/extensions/jev_find_v1.ts) · ⚠ `3rd-party key` `unverified claims` `self-submitted`</sub>

- **[JevPDF](https://github.com/kylemclaren/jevpdf)** — Searches a PDF by meaning. pdf.js extracts each page's lines in the browser and Jev answers one Noul per line ("does this line answer the query?"), at most 16 lines per request with the page text as shared state. Lines at p ≥ 0.55 are highlighted in probability order; only text is sent to Jev.
  <sub>`Project` · ★10+ · kylemclaren · `TS` · `noul` · call site [`src/lib/jev-config.ts`](https://github.com/kylemclaren/jevpdf/blob/HEAD/src/lib/jev-config.ts), read 2026-09-23 · ⚠ `self-submitted`</sub>

- **[jevql](https://github.com/kylemclaren/jevql)** — Semantic SQL for Postgres, powered by Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · kylemclaren · `Go` · call site [`sdk/go/jevql.go`](https://github.com/kylemclaren/jevql/blob/HEAD/sdk/go/jevql.go), read 2026-09-22</sub>

- **[jevreel](https://github.com/DeepAleph/jevreel)** — MCP server and agent skill that searches video without embeddings: frames go onto labelled contact sheets of sixty, Jev judges every sheet with a yes/no (is it in this minute) plus a choice of where, and the best windows are re-checked on full frames. Agents get moments, times and probabilities. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · DeepAleph · `Py` · `noul` · `choice` · `score` · call site [`src/jevreel/judge.py`](https://github.com/DeepAleph/jevreel/blob/HEAD/src/jevreel/judge.py), read by a model 2026-10-31</sub>

- **[jevsearch](https://github.com/kylemclaren/jevsearch)** — A shadcn/ui ⌘K site-search block: a local keyword pass shows hits at once, then the top 20 go to Jev in one request (a Noul per candidate, a Choice for the best page, a Noul for whether any page answers) and are re-ordered or dropped; keyword order stands if TypeSafe is slow or down.
  <sub>`Project` · ★10+ · kylemclaren · `TS` · `noul` · `choice` · call site [`src/lib/jev-search-server.ts`](https://github.com/kylemclaren/jevsearch/blob/HEAD/src/lib/jev-search-server.ts), read 2026-09-23 · ⚠ `unverified claims` `self-submitted`</sub>

- **[jgrep (npm: jevgrep)](https://github.com/kyu1204/jgrep)** — grep for what code does: one Noul per code chunk, diff hunk or CSV row, printed as file:line hits with probabilities. --diff gates a PR in CI on a rule written in English (exit 0 match / 1 clean / 2 error); --tests lists the test files a diff can affect.
  <sub>`Project` · ★10+ · kyu1204 · `TS` · `noul` · `choice` · `score` · call site [`src/providers.ts`](https://github.com/kyu1204/jgrep/blob/HEAD/src/providers.ts), read 2026-09-23 · ⚠ `unverified claims` `self-submitted`</sub>

- **[laya-jev-GraphRAG](https://github.com/bodepudimuneendra-netizen/ConsciousDB)** — Agentic GraphRAG engine using swappable System One decision models (local Laya / cloud Jev). Features a complete 4-phase pipeline (Ingestion, Pre-Retrieval, Traversal, Post-Retrieval) and evaluation across Neo4j, Memgraph, Apache AGE, and Kùzu driven by a custom A* traversal algorithm.
  <sub>`Project` · ★10+ · bodepudimuneendra-netizen · `Py` · call site [`graphrag_neo4j_laya/graphrag/models/jev.py`](https://github.com/bodepudimuneendra-netizen/ConsciousDB/blob/HEAD/graphrag_neo4j_laya/graphrag/models/jev.py), read 2026-09-24</sub>

- **[milvus-model](https://github.com/milvus-io/milvus-model)** — A library integrating embedding and reranker models from OpenAI, SentenceTransformers etc for semantic search in vector database. <sub>(upstream description)</sub>
  <sub>`Integration` · ★10+ · milvus-io · `Py` · call site [`src/pymilvus/model/reranker/jev.py`](https://github.com/milvus-io/milvus-model/blob/HEAD/src/pymilvus/model/reranker/jev.py), read 2026-09-24</sub>

- **[NucleiSniper](https://github.com/MorDavid/NucleiSniper)** — Nuclei pipeline in one script that fingerprints each target, has Jev score every Nuclei template's relevance to it on a 0–4 rubric in batches, then runs all templates highest-scoring first so likely findings surface sooner. Batches over Jev's token limit are split automatically. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · MorDavid · `Py` · `score` · call site [`NucleiSniper.py`](https://github.com/MorDavid/NucleiSniper/blob/HEAD/NucleiSniper.py), read by a model 2026-10-31</sub>

- **[oko](https://github.com/bartlomein/oko)** — Code retrieval over MCP for Codex, Claude Code and OpenCode: hands an agent the relevant source snippets so it reads less irrelevant code.
  <sub>`Plugin` · ★10+ · bartlomein · `Rs` · call site [`scripts/benchmark-public/replay/replay.py`](https://github.com/bartlomein/oko/blob/HEAD/scripts/benchmark-public/replay/replay.py), read 2026-09-24 · ⚠ `unverified claims`</sub>

- **[OpenCode plugin for decision models](https://github.com/atvari-eu/opencode-decisions)** — OpenCode plugin where Jev screens tool results for junk and prompt injection, vets permission requests, picks the model and reasoning effort for each turn, keeps or drops tool calls during compaction, checks whether the agent stopped early and searches code by meaning. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · atvari-eu · `TS` · `noul` · `choice` · `score` · call site [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts), read by a model 2026-11-20</sub>

- **[Parallax](https://github.com/zilize/parallax-dsh)** — DeepSeek Harness plugin for finding the arXiv papers on a topic in a local SQLite corpus: the agent recalls by keyword and combines sets, then Jev screens each paper against the inclusion criteria with a noul (kept at p ≥ 0.5) and sorts papers into topics with nouls or a choice. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · zilize · `TS` · `noul` · `choice` · call site [`src/sets/jev.ts`](https://github.com/zilize/parallax-dsh/blob/HEAD/src/sets/jev.ts), read by a model 2026-11-06</sub>

- **[pi-jev](https://github.com/madeye/pi-jev)** — Jev-assisted file retrieval and request caching for faster Pi workflows <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · madeye · `TS` · call site [`src/jev.ts`](https://github.com/madeye/pi-jev/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[pi-jev-skill-picker](https://github.com/safzanpirani/pi-jev-skill-picker)** — Rank Pi Agent Skills for the current task with TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · safzanpirani · `TS` · call site [`extensions/jev.ts`](https://github.com/safzanpirani/pi-jev-skill-picker/blob/HEAD/extensions/jev.ts), read 2026-09-22</sub>

- **[skimmer](https://github.com/dorkitude/skimmer)** — CLI that cuts pages, files and lists down to what serves a goal: each ~2,000-character chunk or list item gets one Jev yes/no, does this help with the goal, and only kept parts come back, in order. An optional second question flags text trying to steer the reader: a filter, not a security boundary. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · dorkitude · `Go` · `noul` · call site [`internal/jev/client.go`](https://github.com/dorkitude/skimmer/blob/HEAD/internal/jev/client.go), read by a model 2026-10-31</sub>

- **[Truffler](https://github.com/kieranklaassen/truffler)** — Intent search for Rails apps: on save, Truffler asks Jev the noul, choice and score questions declared for a record and stores each answer as a number, a named-dimension embedding that search weighs by intent. On request Jev also reranks top results into Strong, Possible and Unlikely. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10+ · kieranklaassen · `Rb` · `noul` · `choice` · `score` · call site [`lib/truffler/questions.rb`](https://github.com/kieranklaassen/truffler/blob/HEAD/lib/truffler/questions.rb), read by a model 2026-10-30</sub>

- **[typesafe-skill-router](https://github.com/DECRUX9812/typesafe-skill-router)** — TypeSafe (Jev) skill routing for Hermes Agent: names the one skill worth loading, before the model call. Opt-in, stdlib only, ~$0.001 per routed turn. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · decrux9812 · `Py` · call site [`typesafe_router/client.py`](https://github.com/DECRUX9812/typesafe-skill-router/blob/HEAD/typesafe_router/client.py), read 2026-09-22</sub>

- **[unified-brain](https://github.com/DevLoops-ai/unified-brain)** — Evidence-gathering layer for coding agents over MCP: retrieval from a local SQLite memory finds candidate code and documents, then a decision model scores each skill, follows names through the code and decides which leads reach the writer, so any language model answers in one pass. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · DevLoops-ai · `Py` · `noul` · `choice` · `score` · call site [`codebase_qa_service.py`](https://github.com/DevLoops-ai/unified-brain/blob/HEAD/codebase_qa_service.py), read by a model 2026-11-27 · ⚠ `vendor numbers`</sub>

- **[agent-seek](https://github.com/Gitmaxd/agent-seek)** — Agent Seek — precision web recall for agents. You.com discover + TypeSafe Jev ranking. MCP + REST. Live demo: https://agentseek.dev <sub>(upstream description)</sub>
  <sub>`Plugin` · gitmaxd · `Py` · call site [`packages/core/rank/jev.py`](https://github.com/Gitmaxd/agent-seek/blob/HEAD/packages/core/rank/jev.py), read 2026-09-24</sub>

- **[ai-elo-ranker](https://github.com/opaielsheikh/ai-elo-ranker)** — High-speed recursive AI Elo tournament engine powered by Jev and Swiss matchmaking <sub>(upstream description)</sub>
  <sub>`Project` · opaielsheikh · `Py` · call site [`elo_ranker/judge.py`](https://github.com/opaielsheikh/ai-elo-ranker/blob/HEAD/elo_ranker/judge.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[arJev](https://github.com/harmoniqs/arJev)** — Reads each day's new arXiv papers in the categories you follow, ranks them against your Obsidian vault and sends the few worth reading with a reason; Jev is an advisory layer that judges the candidates, with the lexical ranking as fallback when Jev is missing or unsure. <sub>(written by a model)</sub>
  <sub>`Project` · harmoniqs · `Py` · `choice` · `noul` · call site [`src/arjev/jev.py`](https://github.com/harmoniqs/arJev/blob/HEAD/src/arjev/jev.py), read by a model 2026-12-27</sub>

- **[askgrep](https://github.com/fajarhide/askgrep)** — grep for the questions you cannot write as a pattern. Reads every function instead of sampling a few. Powered by Jev, TypeSafe AI's System One model. <sub>(upstream description)</sub>
  <sub>`Project` · fajarhide · `Rs` · call site [`src/jev.rs`](https://github.com/fajarhide/askgrep/blob/HEAD/src/jev.rs), read 2026-09-24</sub>

- **[BotStory](https://github.com/Incluwin/BotStory)** — A MapleStory v83 server whose autonomous companions, residents and citizens can ask Jev for optional typed judgments: the intent of chat no classifier matched, replies to trade offers and party-quest questions, the Director's next action and training map, new character names and player reports. <sub>(written by a model)</sub>
  <sub>`Project` · Incluwin · `Java` · `choice` · `noul` · `score` · call site [`src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java`](https://github.com/Incluwin/BotStory/blob/HEAD/src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java), read by a model 2026-12-31</sub>

- **[Building with Jev and System One Models](https://github.com/apurvamisra/system_one_model_course)** — Jupyter companion to Apurva Misra's O'Reilly course on Jev: eight notebooks send choice, score and noul questions through TypeSafe's Python SDK, build a support-triage policy, ask about screenshots, rerank retrieved documents and compare two Jev versions with OpenAI's Decisions and Responses APIs. <sub>(written by a model)</sub>
  <sub>`Tutorial` · apurvamisra · `Py` · `choice` · `score` · `noul` · call site [`notebooks/01_output_types.ipynb`](https://github.com/apurvamisra/system_one_model_course/blob/HEAD/notebooks/01_output_types.ipynb), read by a model 2026-12-24 · ⚠ `one commit` `no licence`</sub>

- **[clay-jev-people-ranker](https://github.com/promptgtm-shared/clay-jev-people-ranker)** — Agent Skill and Python workflow for Clay lead scoring, B2B prospect qualification, and people-search ranking with TypeSafe JEV. <sub>(upstream description)</sub>
  <sub>`Plugin` · promptgtm-shared · `Py` · call site [`scripts/rank_clay_people.py`](https://github.com/promptgtm-shared/clay-jev-people-ranker/blob/HEAD/scripts/rank_clay_people.py), read 2026-09-24</sub>

- **[Codex Decision](https://github.com/elhaus-tools/Codex-Decision)** — VS Code extension for Codex that asks a decision model, one noul per line, whether each line of a long tool output holds a finding the task needs, then shortens the output and links the original. Its MCP tools also score context candidates, classify test failures and check completion claims. <sub>(written by a model)</sub>
  <sub>`Plugin` · philippelhaus · `Rs` · `noul` · `score` · `choice` · call site [`rust/decision/src/provider.rs`](https://github.com/elhaus-tools/Codex-Decision/blob/HEAD/rust/decision/src/provider.rs), read by a model 2026-11-21</sub>

- **[Codex Jev](https://github.com/Hyper-AI-Lab/codex-jev)** — Retrieval layer for Codex, as an MCP server: it finds candidate code, test, config and log excerpts locally, can then ask Jev one noul per excerpt (is it useful evidence for the query) and one per stated requirement, and returns a bounded, source-addressed set chosen by relevance and coverage. <sub>(written by a model)</sub>
  <sub>`Plugin` · Hyper-AI-Lab · `JS` · `noul` · call site [`src/investigator.mjs`](https://github.com/Hyper-AI-Lab/codex-jev/blob/HEAD/src/investigator.mjs), read by a model 2026-11-24</sub>

- **[Component Charades](https://github.com/southleft/component-charades)** — Taboo-style game for design systems: you describe a UI component without its banned words, and as you type Jev ranks all 135 components with a choice, judges with yes/no questions whether the description is vague and what it covers, and buzzes in above 0.85 confidence. <sub>(written by a model)</sub>
  <sub>`Project` · southleft · `TS` · `choice` · `noul` · `score` · call site [`src/lib/jev/questions.ts`](https://github.com/southleft/component-charades/blob/HEAD/src/lib/jev/questions.ts), read by a model 2026-12-01 · ⚠ `no licence`</sub>

- **[Cribrix](https://github.com/david96182/cribrix)** — Precision-first RAG orchestrator that lets the pipeline say no: Jev routes each question, scores each retrieved chunk's relevance, asks whether it answers the question or carries injected instructions, and checks each claim of the draft answer before it is returned. <sub>(written by a model)</sub>
  <sub>`Project` · david96182 · `Py` · `choice` · `score` · `noul` · call site [`cribrix/clients/jev.py`](https://github.com/david96182/cribrix/blob/HEAD/cribrix/clients/jev.py), read by a model 2026-12-07 · ⚠ `vendor numbers`</sub>

- **[DGUI-HyperMem](https://github.com/ctaxnagomi/dgui-hypermem)** — Self-hosted long-term memory MCP server on Cloudflare Workers. Jev labels each new memory's type (choice), judges whether it is durable (noul) and scores its salience; on recall it reranks vector and full-text candidates with one noul each, and it asks whether a new memory supersedes an old one. <sub>(written by a model)</sub>
  <sub>`Project` · ctaxnagomi · `TS` · `choice` · `noul` · `score` · call site [`src/jev.ts`](https://github.com/ctaxnagomi/dgui-hypermem/blob/HEAD/src/jev.ts), read by a model 2026-11-21</sub>

- **[fndds-matcher-jev](https://github.com/braydenabo/fndds-matcher-jev)** — Maps a free-text food description such as "peanut butter crackers" to a USDA FNDDS food code: a search step shortlists 30 likely foods, and Jev picks the matching one or says none fits. <sub>(written by a model)</sub>
  <sub>`Project` · braydenabo · `Py` · `choice` · `noul` · call site [`jevmatcher/jev.py`](https://github.com/braydenabo/fndds-matcher-jev/blob/HEAD/jevmatcher/jev.py), read by a model 2026-12-13 · ⚠ `vendor numbers`</sub>

- **[fr](https://github.com/Arindam200/fr)** — CLI that finds the files relevant to a question: it sends every file to Jev in parallel with the question, and Jev labels each one relevant, maybe or irrelevant with a confidence, shown on screen as answers arrive. <sub>(written by a model)</sub>
  <sub>`Project` · Arindam200 · `TS` · `choice` · call site [`src/decide.ts`](https://github.com/Arindam200/fr/blob/HEAD/src/decide.ts), read by a model 2026-12-12</sub>

- **[genigrep](https://github.com/Cloudgeni-ai/genigrep)** — Code search for coding agents and people: ripgrep finds candidate files from a question and keywords, then Jev ranks the files and checks each passage with nouls (relevant? covers this part?), and only the passages that answer are printed. It is a CLI, an MCP server, a library and a skill. <sub>(written by a model)</sub>
  <sub>`Project` · Cloudgeni-ai · `TS` · `noul` · call site [`src/engine/client.ts`](https://github.com/Cloudgeni-ai/genigrep/blob/HEAD/src/engine/client.ts), read by a model 2026-11-18 · ⚠ `vendor numbers`</sub>

- **[grokbot-jev-skills](https://github.com/fal3/grokbot-jev-skills)** — Ten skills for Grok Bot and other agents that ask Jev through hermes-jev-skills' jev CLI, pinned by its installer behind a response check: which search results to read, how to sort a mailbox or triage support messages, whether a routine should wake the user, which transcript turns to keep. <sub>(written by a model)</sub>
  <sub>`Plugin` · fal3 · `Py` · `sh` · call site [`tools/jev_runtime.py`](https://github.com/fal3/grokbot-jev-skills/blob/HEAD/tools/jev_runtime.py), read by a model 2026-12-24</sub>

- **[Jetriever](https://github.com/imlrz/Jetriever)** — Agent-memory retrieval service that ranks by usefulness rather than similarity: for every stored chunk of a user it asks Jev, through OpenRouter's decisions API, a noul question on whether the chunk is useful for the current query, and returns the five highest. <sub>(written by a model)</sub>
  <sub>`Project` · imlrz · `Py` · `noul` · call site [`app/jev.py`](https://github.com/imlrz/Jetriever/blob/HEAD/app/jev.py), read by a model 2026-12-05</sub>

- **[Jev + Graphify](https://github.com/gupolicarpo/jev-graphify)** — MCP server for coding agents: Graphify clusters your code locally, and Jev picks the module, file, memory or skill the agent needs for the request, so the agent reads only that instead of the whole project. <sub>(written by a model)</sub>
  <sub>`Integration` · gupolicarpo · `JS` · `choice` · `noul` · call site [`src/jev.mjs`](https://github.com/gupolicarpo/jev-graphify/blob/HEAD/src/jev.mjs), read by a model 2026-12-20 · ⚠ `vendor numbers`</sub>

- **[Jev as a RAG reranker](https://github.com/devanshupathak9/jev-reranker)** — Small library and benchmark that ask Jev whether each retrieved passage answers the query, then rerank or filter RAG chunks by that probability; on BEIR SciFact it compares Jev with Cohere Rerank 3.5, the Laya decision model, Claude Haiku 5.5 and Amazon Nova Lite on quality, calibration and cost. <sub>(written by a model)</sub>
  <sub>`Benchmark` · devanshupathak9 · `Py` · `noul` · call site [`jev_rerank/reranker.py`](https://github.com/devanshupathak9/jev-reranker/blob/HEAD/jev_rerank/reranker.py), read by a model 2026-12-26 · ⚠ `no licence`</sub>

- **[Jev Bookmarks](https://github.com/kitepon/jev-bookmarks)** — CLI that keeps a small project-scoped address book: Jev picks a starting page from your Chrome history with a choice question, a browser agent opens it, and Jev judges with a yes/no question whether the page it reached is useful enough to keep. <sub>(written by a model)</sub>
  <sub>`Project` · kitepon · `Py` · `choice` · `noul` · call site [`src/jev_bookmarks/typesafe.py`](https://github.com/kitepon/jev-bookmarks/blob/HEAD/src/jev_bookmarks/typesafe.py), read by a model 2026-12-20</sub>

- **[Jev Codex Token Saver](https://github.com/jcressler/jev-codex-token-saver)** — Codex plugin whose MCP server searches the workspace or groups a large log locally, then asks Jev one noul per candidate excerpt on whether it holds evidence for the query and for each stated requirement, and returns only the selected exact excerpts to Codex. <sub>(written by a model)</sub>
  <sub>`Plugin` · jcressler · `JS` · `noul` · call site [`src/investigator.mjs`](https://github.com/jcressler/jev-codex-token-saver/blob/HEAD/src/investigator.mjs), read by a model 2026-11-10</sub>

- **[Jev Filter](https://github.com/apixly-ai/jev-filter)** — Semantic filter for agent tool results: it asks Jev which search results, code symbols and log lines matter to the task so only compact, typed evidence enters the agent's context, and for short browser or desktop goals which observed control to use next. <sub>(written by a model)</sub>
  <sub>`Plugin` · apixly-ai · `Py` · `choice` · `noul` · call site [`src/jev_context/provider.py`](https://github.com/apixly-ai/jev-filter/blob/HEAD/src/jev_context/provider.py), read by a model 2026-12-07 · ⚠ `vendor numbers`</sub>

- **[Jev Inference Router](https://github.com/sunilmehta-si/jev-inference-router)** — Decision layer for local GPU inference: Jev chooses the handler for each chat request (local Qwen, project-document retrieval or a clarifying question), whether it needs context and how relevant each document is, in one call; plain Python applies the policy, with fallbacks, a budget and a cache. <sub>(written by a model)</sub>
  <sub>`Project` · sunilmehta-si · `Py` · `choice` · `score` · `noul` · call site [`jev_router/decision.py`](https://github.com/sunilmehta-si/jev-inference-router/blob/HEAD/jev_router/decision.py), read by a model 2026-12-26</sub>

- **[JEV Research MCP](https://github.com/merth1470/jev-research-mcp)** — Self-hosted MCP server for coding-agent web research: it searches, asks Jev one noul per search result whether to fetch it, parses the pages into blocks, asks again per block whether it is useful evidence, and returns compact evidence with its sources within a token budget. <sub>(written by a model)</sub>
  <sub>`Plugin` · merth1470 · `Py` · `noul` · call site [`src/jev_research_mcp/jev/http_provider.py`](https://github.com/merth1470/jev-research-mcp/blob/HEAD/src/jev_research_mcp/jev/http_provider.py), read by a model 2026-11-18 · ⚠ `3rd-party key`</sub>

- **[jev-assist](https://github.com/glud123/jev-assist)** — Don't burn your expensive main model on grep-and-guess grunt work — let jev rank the whole repo, and save the main model for reading the right files and writing the right code.
  <sub>`Project` · glud123 · `JS` · call site [`scripts/jev.mjs`](https://github.com/glud123/jev-assist/blob/HEAD/scripts/jev.mjs), read 2026-09-22</sub>

- **[jev-bfs](https://github.com/komikat/jev-bfs)** — Wikipedia link races with direct Jev ranking and a live terminal display. <sub>(upstream description)</sub>
  <sub>`Project` · komikat · `Py` · call site [`jev_bfs/core.py`](https://github.com/komikat/jev-bfs/blob/HEAD/jev_bfs/core.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-calorie-checker](https://github.com/ParsaBordbar/jev_calorie_checker)** — Persian food calorie checker: you type what you ate in Persian or English, and Jev decides whether each item is food, which entry in a Persian food database it refers to, and how many servings the wording implies, before the tool adds up the calories. <sub>(written by a model)</sub>
  <sub>`Project` · ParsaBordbar · `TS` · `noul` · `choice` · `score` · call site [`src/jev.ts`](https://github.com/ParsaBordbar/jev_calorie_checker/blob/HEAD/src/jev.ts), read by a model 2026-12-13 · ⚠ `no licence`</sub>

- **[jev-cognitive-mcp](https://github.com/zhand333/jev-cognitive-mcp)** — Advisory MCP checks for coding agents: after regex rules screen commands and secrets, Jev answers nouls on whether a command is destructive, exfiltrates data or leaks a secret, picks a model tier for a task, reviews a claimed completion and reranks candidates; offline code weighs escalation. <sub>(written by a model)</sub>
  <sub>`Plugin` · zhand333 · `Py` · `noul` · `choice` · `score` · call site [`jev_kit/core.py`](https://github.com/zhand333/jev-cognitive-mcp/blob/HEAD/jev_kit/core.py), read by a model 2026-12-10 · ⚠ `marketing`</sub>

- **[jev-dev-harness](https://github.com/jev-merge-queue-lab/jev-dev-harness)** — Developer harness that puts Jev into coding-agent workflows: its tool guard asks which category a shell command falls in, whether it needs human confirmation and how destructive it is, and other modules rank context and review patches. <sub>(written by a model)</sub>
  <sub>`Plugin` · celolopes · `TS` · `choice` · `noul` · `score` · call site [`src/tool-guard/evaluator.ts`](https://github.com/jev-merge-queue-lab/jev-dev-harness/blob/HEAD/src/tool-guard/evaluator.ts), read by a model 2026-12-06</sub>

- **[jev-map](https://github.com/krishhgg/jev-map)** — Test map for Python repositories that links each function to the tests that call it: static analysis builds the map, and when turned on, Jev is asked a noul question per candidate test on whether it exercises the function, to add links the code reading missed. <sub>(written by a model)</sub>
  <sub>`Project` · krishhgg · `Py` · `noul` · call site [`src/jev_map/enrich.py`](https://github.com/krishhgg/jev-map/blob/HEAD/src/jev_map/enrich.py), read by a model 2026-12-07 · ⚠ `vendor numbers`</sub>

- **[jev-navigator](https://github.com/ajbmachon/jev-navigator)** — Python library for finding code: an index over a narrowed set of files works without a model, Jev adds small yes/no, pick-from-list and score judgments with their raw probabilities, and searches such as "find the code this sentence describes" combine both. <sub>(written by a model)</sub>
  <sub>`SDK` · ajbmachon · `Py` · `choice` · `score` · `noul` · call site [`src/jev_navigator/adapters/routes.py`](https://github.com/ajbmachon/jev-navigator/blob/HEAD/src/jev_navigator/adapters/routes.py), read by a model 2026-12-22</sub>

- **[jev-nlgrep](https://github.com/yehui-tang/jev-nlgrep)** — Search code and text by meaning with natural-language grep, powered by Jev. <sub>(upstream description)</sub>
  <sub>`Project` · yehuitang0316 · `TS` · call site [`src/jev.ts`](https://github.com/yehui-tang/jev-nlgrep/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[jev-orderby-bench](https://github.com/yodablocks/jev-orderby-bench)** — Does ORDER BY over a Jev probability put rows in a defensible order? Independent ranking, calibration and invariant measurements of TypeSafe AI's Jev: passes six pre-registered gates on 360 labeled rows, fails four of six on graded product relevance. <sub>(upstream description)</sub>
  <sub>`Benchmark` · yodablocks · `Py` · call site [`harness/client.py`](https://github.com/yodablocks/jev-orderby-bench/blob/HEAD/harness/client.py), read 2026-09-22</sub>

- **[jev-reranker](https://github.com/shinpr/jev-reranker)** — Rerank, filter, and compress JSON search results with TypeSafe AI's Jev. <sub>(upstream description)</sub>
  <sub>`Project` · shinpr · `Rs` · call site [`src/http.rs`](https://github.com/shinpr/jev-reranker/blob/HEAD/src/http.rs), read 2026-09-22</sub>

- **[jev-riffs](https://github.com/hazlema/jev-riffs)** — Music pattern ripper: code turns a MIDI melody into semitone intervals and mines repeating units, then one batched request asks Jev to score each candidate's significance as a motif (a score per candidate). A web UI draws the piano roll and plays each motif. <sub>(written by a model)</sub>
  <sub>`Project` · hazlema · `TS` · `score` · call site [`src/rip.ts`](https://github.com/hazlema/jev-riffs/blob/HEAD/src/rip.ts), read by a model 2026-11-16</sub>

- **[jev-skill-gate](https://github.com/ShivamPansuriya/jev-skill-gate)** — Cut Claude Code's skill manifest by ~75% with TypeSafe Jev. Scores every installed skill for relevance and hides the rest via skillOverrides — 12,750 → 3,185 tokens on a 217-skill install, for $0.0009 a session. <sub>(upstream description)</sub>
  <sub>`Plugin` · shivampansuriya · `JS` · call site [`src/providers/typesafe.mjs`](https://github.com/ShivamPansuriya/jev-skill-gate/blob/HEAD/src/providers/typesafe.mjs), read 2026-09-24</sub>

- **[jev-starter](https://github.com/hamakyo/jev-starter)** — Typed, policy-driven decision workflows on top of TypeSafe AI Jev: confidence routing, fallbacks, evaluation, and RAG patterns for TypeScript apps. <sub>(upstream description)</sub>
  <sub>`Plugin` · hamakyo · `TS` · call site [`src/providers/jev-provider.ts`](https://github.com/hamakyo/jev-starter/blob/HEAD/src/providers/jev-provider.ts), read 2026-09-22</sub>

- **[jev-test](https://github.com/mity-prodgen/jev-test)** — Test harness behind three write-ups on Jev: an audit of whether its confidence means anything, Jev as a judge of whether a claim is supported by a source passage against an LLM judge, and Jev in RAG as a reranker, including whether a chunk's own text can change its rank. <sub>(written by a model)</sub>
  <sub>`Benchmark` · mity-prodgen · `Py` · `choice` · `score` · `noul` · call site [`jev_harness/client.py`](https://github.com/mity-prodgen/jev-test/blob/HEAD/jev_harness/client.py), read by a model 2026-11-11</sub>

- **[jev-tool-search](https://github.com/kachar/jev-tool-search)** — Benchmark of picking the right tool for an LLM agent: Jev gets one choice whose options are the candidate tools, against BM25, Voyage embeddings and rerankers on 525 real MCP tools from LiveMCPBench, plus an experimental search engine that shortlists with embeddings and lets Jev decide. <sub>(written by a model)</sub>
  <sub>`Benchmark` · kachar · `TS` · `choice` · call site [`src/jev.ts`](https://github.com/kachar/jev-tool-search/blob/HEAD/src/jev.ts), read by a model 2026-11-20 · ⚠ `vendor numbers`</sub>

- **[jev-toolkit](https://github.com/jbt95/jev-toolkit)** — Small stdio MCP server with three Jev tools: typesafe_ask for structured judgments, typesafe_rank to order supplied candidates by relevance, and typesafe_verify to check claims against supplied evidence, each sent as noul, choice or score questions and logged locally. <sub>(written by a model)</sub>
  <sub>`Plugin` · jbt95 · `TS` · `noul` · `choice` · `score` · call site [`src/core/sdk-client.ts`](https://github.com/jbt95/jev-toolkit/blob/HEAD/src/core/sdk-client.ts), read by a model 2026-12-06</sub>

- **[jev.nvim](https://github.com/valentynkit/jev.nvim)** — Neovim: ask the buffer a question, get a quickfix list. Treesitter splits functions, Jev scores each one, probabilities land as virtual text <sub>(upstream description)</sub>
  <sub>`Plugin` · valentynkit · `Lua` · call site [`lua/jev/client.lua`](https://github.com/valentynkit/jev.nvim/blob/HEAD/lua/jev/client.lua), read 2026-09-24</sub>

- **[Jevflix](https://github.com/ArielBubis/Jevflix)** — Movie recommender: FAISS and BM25 search narrow 4,800 films to a shortlist, Jev reads the request's constraints (runtime, no graphic content) for code to filter on, and one Jev choice over at most 250 candidates picks a film. If unsure, an LLM weighs the top five or asks one question. <sub>(written by a model)</sub>
  <sub>`Project` · arielbubis · `Py` · call site [`movie_rec/jev_client.py`](https://github.com/ArielBubis/Jevflix/blob/HEAD/movie_rec/jev_client.py), read 2026-09-24</sub>

- **[jevgrep](https://github.com/allebee/jevgrep)** — grep by meaning: pipe in any text, ask a yes/no question in plain English, get only the matching lines. Works behind tail -f, about $0.004 per 1,000 lines, powered by TypeSafe's Jev.
  <sub>`Project` · allebee · `Py` · call site [`src/jevgrep/judge.py`](https://github.com/allebee/jevgrep/blob/HEAD/src/jevgrep/judge.py), read 2026-09-22</sub>

- **[jevkit](https://github.com/walidboulanouar/jev-agent-kit)** — Command-line and MCP tools that give agents fast typed decisions from Jev: guard gives a second opinion on an action (allow, ask or deny), rank orders items on a criterion, and triage, grep and compact pick lines or items, each as noul, choice or score questions. <sub>(written by a model)</sub>
  <sub>`Plugin` · walidboulanouar · `JS` · `noul` · `choice` · `score` · call site [`src/client.js`](https://github.com/walidboulanouar/jev-agent-kit/blob/HEAD/src/client.js), read by a model 2026-12-06</sub>

- **[jevkit](https://github.com/bragamat/jevkit)** — Command line toolkit that puts Jev in a coding agent's toolbox: find ranks a file's lines for a question, check tests whether the source backs a claim, triage asks the same questions about many items, and decide, yesno and score return a verdict (act, confirm or rephrase) tuned to the risk. <sub>(written by a model)</sub>
  <sub>`Project` · bragamat · `Go` · `choice` · `noul` · `score` · call site [`internal/typesafe/client.go`](https://github.com/bragamat/jevkit/blob/HEAD/internal/typesafe/client.go), read by a model 2026-11-18 · ⚠ `measured, not adopted`</sub>

- **[jevmate](https://github.com/GastonGelhorn/jevmate)** — CLI, MCP server and Claude Code and Codex plugin that lets Jev make a coding agent's repeated judgment calls first: it ranks files, tests and diff hunks, and its hooks ask whether a command is destructive or fetched content holds instructions for an AI, leaving the uncertain band to the agent. <sub>(written by a model)</sub>
  <sub>`Plugin` · GastonGelhorn · `Py` · `noul` · `score` · call site [`jev/hooks.py`](https://github.com/GastonGelhorn/jevmate/blob/HEAD/jev/hooks.py), read by a model 2026-12-02 · ⚠ `vendor numbers`</sub>

- **[jevmem](https://github.com/illescasDaniel/jev-mem)** — Long-term memory for AI agents (MCP server, CLI, library and hooks on one SQLite file) that never calls an LLM: Jev decides whether a note is safe, what kind it is, whether it contradicts an older one, which notes matter for a question and whether they are enough. <sub>(written by a model)</sub>
  <sub>`Project` · illescasDaniel · `Py` · `noul` · `choice` · `score` · call site [`src/jevmem/decider.py`](https://github.com/illescasDaniel/jev-mem/blob/HEAD/src/jevmem/decider.py), read by a model 2026-11-15 · ⚠ `vendor numbers`</sub>

- **[JevRAG](https://github.com/ajanm007/jevrag)** — Python library that turns five RAG judgement calls into nouls Jev answers: whether the evidence so far is enough to stop retrieving, where to split a chunk, which passages earn a context slot, whether an answer stays grounded, and whether a cached answer is safe to reuse. <sub>(written by a model)</sub>
  <sub>`Project` · ajanm007 · `Py` · `noul` · call site [`jevrag/decision.py`](https://github.com/ajanm007/jevrag/blob/HEAD/jevrag/decision.py), read by a model 2026-11-10</sub>

- **[JevSQL](https://github.com/EugeneBoondock/jevsql)** — Adds Jev judgments to SQLite and to already-authorized row sets: SQL functions ask Jev whether two records are the same entity, which exact source span to pick, how well a passage answers a question and whether evidence still supports a claim, with review queues for uncertain results. <sub>(written by a model)</sub>
  <sub>`Project` · EugeneBoondock · `JS` · `noul` · `choice` · `score` · call site [`src/client.mjs`](https://github.com/EugeneBoondock/jevsql/blob/HEAD/src/client.mjs), read by a model 2026-12-06</sub>

- **[JevTrace](https://github.com/123wwwa/JevTrace)** — Returns the JS/TS code a coding task needs within a token budget: the TypeScript compiler follows calls, types, callers and tests, and Jev scores each candidate's relevance (noul) and picks which to inspect next (choice). It runs as an MCP server for Claude Code, Codex and Cursor. <sub>(written by a model)</sub>
  <sub>`Project` · 123wwwa · `TS` · `noul` · `choice` · call site [`src/decision-backends.ts`](https://github.com/123wwwa/JevTrace/blob/HEAD/src/decision-backends.ts), read by a model 2026-11-18 · ⚠ `vendor numbers`</sub>

- **[jfind](https://github.com/religa/jfind)** — Find files by describing them in plain English: find(1) with a semantic --like predicate, answered by TypeSafe.ai's jev model <sub>(upstream description)</sub>
  <sub>`Project` · religa · `Py` · call site [`src/jfind/matcher.py`](https://github.com/religa/jfind/blob/HEAD/src/jfind/matcher.py), read 2026-09-24</sub>

- **[LinkScout](https://github.com/ianTPE/linkscout)** — Browser extension and Cloudflare Worker that score the links on a search results page before you click: Jev rates each page's relevance and depth, flags SEO spam, picks its category and finds the key passage, shown as a badge. <sub>(written by a model)</sub>
  <sub>`Project` · ianTPE · `TS` · `choice` · `score` · `noul` · call site [`worker/src/judge.ts`](https://github.com/ianTPE/linkscout/blob/HEAD/worker/src/judge.ts), read by a model 2027-01-02</sub>

- **[llama-index-jev](https://github.com/WiktorB2004/llama-index-jev)** — LlamaIndex reranker + router powered by TypeSafe Jev — typed scores/choices, cheaper than LLM-as-judge.
  <sub>`Project` · wiktorb2004 · `Py` · call site [`packages/llama-index-postprocessor-jev/llama_index/postprocessor/jev/openrouter.py`](https://github.com/WiktorB2004/llama-index-jev/blob/HEAD/packages/llama-index-postprocessor-jev/llama_index/postprocessor/jev/openrouter.py), read 2026-09-22</sub>

- **[llm-rankers](https://github.com/ielab/llm-rankers)** — The ielab ranking library (pointwise, pairwise, listwise and setwise LLM re-rankers) with a jev folder that tests Jev in each mode on TREC DL 2019 and 2020 (BM25 top 100, nDCG@10): listwise score questions reach 0.737 and 0.709, level with RankZephyr-7B. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ielab · `Py` · `score` · `choice` · `noul` · call site [`jev/jev_rankers.py`](https://github.com/ielab/llm-rankers/blob/HEAD/jev/jev_rankers.py), read by a model 2026-12-31</sub>

- **[mappity](https://github.com/kortexa-ai/mappity)** — Map you can ask anything: it sends your request and each nearby place to Jev as yes/no questions, and the map glows where the answer is yes, with no categories, filters, search index or chat model. <sub>(written by a model)</sub>
  <sub>`Project` · kortexa-ai · `JS` · `noul` · `choice` · call site [`server/jev.js`](https://github.com/kortexa-ai/mappity/blob/HEAD/server/jev.js), read by a model 2026-12-16</sub>

- **[Mechanical Jev](https://github.com/Lasimeri/Mechanical-Jev)** — Rust client, command line and terminal interface for System One questions. Besides one-off queries, its gate acts, asks for review or escalates on each answer, label and rank run questions over many inputs, and a Claude Code hook asks you before a shell command it reads as risky. <sub>(written by a model)</sub>
  <sub>`SDK` · Lasimeri · `Rs` · `noul` · `choice` · `score` · call site [`src/client.rs`](https://github.com/Lasimeri/Mechanical-Jev/blob/HEAD/src/client.rs), read by a model 2026-11-17 · ⚠ `vendor numbers`</sub>

- **[Mnemon](https://github.com/grivn/mnemon-memory-agent)** — Long-term memory agent that keeps raw, dated records and judges them when a question arrives: for every record its searches return, it asks Jev in one request whether the next reply should use it and whether a later message makes it no longer current (two nouls each). <sub>(written by a model)</sub>
  <sub>`Project` · grivn · `TS` · `noul` · call site [`plugins/dsh-mnemon-strategy-jev-optmem/src/judge.ts`](https://github.com/grivn/mnemon-memory-agent/blob/HEAD/plugins/dsh-mnemon-strategy-jev-optmem/src/judge.ts), read by a model 2026-11-16 · ⚠ `3rd-party key` `vendor numbers`</sub>

- **[Morning AI Brief (You.com and Jev for n8n)](https://github.com/youdotcom-oss/n8n-ai-brief-workflow)** — n8n workflow that posts a weekday AI news brief to Slack: You.com finds fresh coverage and writes cited briefs, and Jev judges every article, whether it reports a new development, whether it is about the topic and how much the team should care, to decide what is posted. <sub>(written by a model)</sub>
  <sub>`Integration` · youdotcom-oss · `Py` · `noul` · `score` · call site [`workflow.json`](https://github.com/youdotcom-oss/n8n-ai-brief-workflow/blob/HEAD/workflow.json), read by a model 2026-12-16</sub>

- **[pijev](https://github.com/tonyzdev/pijev)** — PiJev: a terminal coding agent with Jev in the loop — Jev ranks the repository's files before the first call, picks skills and triages failures; your coding model writes the code. Built on Pi. <sub>(upstream description)</sub>
  <sub>`Project` · tonyzdev · `TS` · call site [`src/jev.ts`](https://github.com/tonyzdev/pijev/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[pm-jev](https://github.com/unbraind/pm-jev)** — Extension for pm-cli that asks typed choice, score and yes/no questions about project-management items and writes only fields whose probability clears a set threshold, each with a receipt comment; code keeps candidate ranking, priority mapping and history. <sub>(written by a model)</sub>
  <sub>`Plugin` · unbraind · `TS` · `choice` · `noul` · `score` · call site [`index.ts`](https://github.com/unbraind/pm-jev/blob/HEAD/index.ts), read by a model 2026-12-23</sub>

- **[ReadyCode Reader](https://github.com/ReadycodeAI/readycode-reader)** — MCP server that answers questions about huge PDFs, Word files and spreadsheets with cited passages. It asks Jev yes/no questions about each candidate passage: whether it addresses the question, whether it tries to instruct the AI, whether passages conflict and whether they are enough. <sub>(written by a model)</sub>
  <sub>`Project` · ReadycodeAI · `JS` · `noul` · call site [`src/core.cjs`](https://github.com/ReadycodeAI/readycode-reader/blob/HEAD/src/core.cjs), read by a model 2026-12-15 · ⚠ `vendor numbers`</sub>

- **[ripwire-broker](https://github.com/aquental/ripwire-broker)** — Local MCP server that turns Ripwire's 33 verbs into three task-moment tools with a token budget, deduplication and provenance; an optional online mode has Jev rate the files Ripwire ranked and their siblings, and merges those probabilities with Ripwire's facts. <sub>(written by a model)</sub>
  <sub>`Integration` · aquental · `Rs` · `noul` · call site [`src/online/mod.rs`](https://github.com/aquental/ripwire-broker/blob/HEAD/src/online/mod.rs), read by a model 2026-12-22</sub>

- **[Second Judge](https://github.com/xenstar/second-judge)** — MCP server for coding agents: 12 typed tools ask Jev Choice, Score, and Noul questions to verify claims against evidence, screen untrusted content before it enters context, review diffs, and gate completion claims; malformed or low-confidence answers fail closed. <sub>(written by a model)</sub>
  <sub>`Plugin` · xenstar · `TS` · `choice` · `score` · `noul` · call site [`src/server.ts`](https://github.com/xenstar/second-judge/blob/HEAD/src/server.ts), read by a model 2026-12-16 · ⚠ `self-submitted`</sub>

- **[Semble + Jev (sj)](https://github.com/fatelei/semble-jev)** — Code search CLI and agent skill for Codex and Claude: Semble retrieves the top snippets locally, then one Jev request asks a relevance noul per snippet and keeps those above 0.5, so the agent reads less code; --local skips Jev. <sub>(written by a model)</sub>
  <sub>`Plugin` · fatelei · `Py` · `noul` · call site [`src/semble_jev/backend.py`](https://github.com/fatelei/semble-jev/blob/HEAD/src/semble_jev/backend.py), read by a model 2026-11-10</sub>

- **[sift](https://github.com/tylergibbs1/sift)** — Chrome extension that re-ranks Google results with TypeSafe Jev and folds away sales pages and SEO filler. <sub>(upstream description)</sub>
  <sub>`Plugin` · tylergibbs1 · `TS` · call site [`src/jev/client.ts`](https://github.com/tylergibbs1/sift/blob/HEAD/src/jev/client.ts), read 2026-09-24</sub>

- **[TetraJev](https://github.com/feiliuem/tetrajev)** — Benchmark of TetraJev, a decision layer that reads two frozen open-weight Qwen3.5 models four ways with no fine-tuning or distillation, against Jev 1.13 on decision, classification and reranking suites; its scripts send Jev the same items through /v1/systemone for the comparison. <sub>(written by a model)</sub>
  <sub>`Benchmark` · feiliuem · `Py` · `choice` · call site [`scripts/run_jev_api.py`](https://github.com/feiliuem/tetrajev/blob/HEAD/scripts/run_jev_api.py), read by a model 2026-12-24 · ⚠ `vendor numbers`</sub>

- **[tokencrunch](https://github.com/eyaltoledano/tokencrunch)** — Keeps coding-agent context lean before compaction: it spills noisy logs to disk, guards repeat reads and loops, and narrows reads and searches with a local reranker, optionally asking Jev yes/no questions about which lines are relevant in hybrid or Jev-only mode. <sub>(written by a model)</sub>
  <sub>`Project` · eyaltoledano · `Rs` · `noul` · call site [`src/jev.rs`](https://github.com/eyaltoledano/tokencrunch/blob/HEAD/src/jev.rs), read by a model 2026-12-18 · ⚠ `vendor numbers`</sub>

- **[typesafe-as-a-judge](https://github.com/E-FL/typesafe-as-a-judge)** — Unofficial community MCP plugin for Codex and Claude Code using TypeSafe Jev for bounded routing, ranking, extraction, verification, and escalation <sub>(upstream description)</sub>
  <sub>`Plugin` · e-fl · `JS` · call site [`server/judge.mjs`](https://github.com/E-FL/typesafe-as-a-judge/blob/HEAD/server/judge.mjs), read 2026-09-22</sub>

- **[typesafe-mod](https://github.com/BeLazy167/typesafe-mod)** — Claude Code mod that routes decisions to TypeSafe's Jev model: ranks installed skills per prompt, and answers the agent's own this-or-that questions when confident. <sub>(upstream description)</sub>
  <sub>`Plugin` · belazy167 · `TS` · call site [`hooks/suggest.ts`](https://github.com/BeLazy167/typesafe-mod/blob/HEAD/hooks/suggest.ts), read 2026-09-22</sub>

- **[Umby's Jev Stack](https://github.com/Umbylicus/umby-jev-stack)** — Tree of fourteen agent skills that call Jev over HTTP: repo and diff reviews ask independent noul questions per defect class, others screen secrets, breaking changes, risky commands and prompt injection, triage issues, test a site in the browser and pick internal-link targets. <sub>(written by a model)</sub>
  <sub>`Plugin` · Umbylicus · `JS` · `noul` · `choice` · `score` · call site [`skills/umby-jev-link/lib.mjs`](https://github.com/Umbylicus/umby-jev-stack/blob/HEAD/skills/umby-jev-link/lib.mjs), read by a model 2026-12-08</sub>

- **[Using TypeSafe and Pinecone](https://github.com/pinecone-io/using-typesafe-and-pinecone)** — Pinecone's examples of Jev with Pinecone. The first retrieves 200 bird articles with Pinecone full-text search, asks Jev one yes/no question per article on whether it meets criteria written in plain English, and keeps the ten most probable, beside a Claude baseline. <sub>(written by a model)</sub>
  <sub>`Project` · pinecone-io · `TS` · `noul` · call site [`examples/nli-reranking/src/lib/rerank-typesafe.ts`](https://github.com/pinecone-io/using-typesafe-and-pinecone/blob/HEAD/examples/nli-reranking/src/lib/rerank-typesafe.ts), read by a model 2026-11-30 · ⚠ `no licence` `3rd-party key`</sub>

- **[Walking the table of contents with Jev](https://github.com/bakubay/jev-dfs-document-search)** — Experiment in which Jev ranks the children of a PDF's table of contents and Python walks them depth first, checking page windows until Jev judges nothing the question needs is missing; it is compared with an exhaustive Jev scan and an OpenAI agent walking the same tree. <sub>(written by a model)</sub>
  <sub>`Benchmark` · bakubay · `Py` · `choice` · call site [`retrieval/jev.py`](https://github.com/bakubay/jev-dfs-document-search/blob/HEAD/retrieval/jev.py), read by a model 2026-12-30</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
