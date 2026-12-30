# Context compaction

<sub>[awesome-jev](../../README.md) · [中文](context-compaction.zh-CN.md)</sub>

_Decide which tool calls and results still matter so stale context can be dropped._

Every catalogued example of this decision — 83 of them. The same rows, with caveats, are in [the index](../../README.md#context-compaction); [the site](https://kydlikebtc.github.io/awesome-jev/?p=context-compaction&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#context-compaction): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 0 · call site 83 · wire shape 0 · example only 0 · independent reports 2 · negative results 2 · no file cited 0. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

The catalogue files nothing TypeSafe AI publishes under this pattern.

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](../benchmarks.md) sets every benchmark's measurement side by side.

- **[Hermes Agent: Jev compaction evaluation](https://github.com/NousResearch/hermes-agent)** — Ported the Jev compaction approach, measured it against their shipping summariser, and published the conclusion not to adopt it.
  <sub>`Benchmark` · ★100k+ · `Py` · `noul` · call site [`evals/compaction/jev_arm.py`](https://github.com/NousResearch/hermes-agent/blob/HEAD/evals/compaction/jev_arm.py), read 2026-09-22 · author's conclusion: unfavourable (author-stated, not reproduced here)</sub>

- **[jcode: memory recall without embeddings](https://github.com/1jehuang/jcode)** — Replaces the whole retrieval stack for memory recall — no embeddings, no BM25, no reranker — with one batched Noul per candidate memory.
  <sub>`Project` · ★10k+ · `Rs` · `noul` · call site [`crates/jcode-base/src/jev.rs`](https://github.com/1jehuang/jcode/blob/HEAD/crates/jcode-base/src/jev.rs), read 2026-09-22</sub>

- **[fast-jev-compaction](https://github.com/tamaratran/fast-jev-compaction)** — A Claude Code plugin that replaces the compaction summary with per-item decisions: stale tool calls are dropped or truncated, everything kept stays verbatim.
  <sub>`Plugin` · ★1k+ · tamaratran · `TS` · `noul` · call site [`src/request.ts`](https://github.com/tamaratran/fast-jev-compaction/blob/HEAD/src/request.ts), read 2026-09-22</sub>

- **[hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills)** — Nine agent skills plus a CLI covering model routing, memory filtering, turn retention, one-of-many skill selection and next-action choice.
  <sub>`Plugin` · ★1k+ · `Py` · `choice` · `score` · `noul` · call site [`jevkit/client.py`](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py), read 2026-09-22 · ⚠ `measured, not adopted`</sub>

- **[jevgrep (dzhng)](https://github.com/dzhng/jevgrep)** — CLI and agent skill that finds code by asking what it does: `jg "How are telemetry events recorded?" ./repo` has Jev judge relevance across folders, files and declarations and returns files and verbatim excerpts. The author reports the same 8 of 10 SWE-bench tasks solved at ~30% lower cost. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · dzhng · `TS` · `noul` · call site [`packages/core/test-node/provider-protocol.mjs`](https://github.com/dzhng/jevgrep/blob/HEAD/packages/core/test-node/provider-protocol.mjs), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[compact-adviser](https://github.com/kunchenguid/compact-adviser)** — Plugin answering one question, should I /compact now: one Jev request asks two choices (is the latest unit of work finished; hands-on or coordination), combined in code into a score whose floor relaxes from 0.90 to 0.50 as the context fills. It hints, or compacts on Pi and Claude Code if you opt in. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · kunchenguid · `TS` · call site [`packages/claude-mod/lib/judge.ts`](https://github.com/kunchenguid/compact-adviser/blob/HEAD/packages/claude-mod/lib/judge.ts), read 2026-09-22</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)** — DeepSeek Harness plugin with twelve opt-in features using Jev as the judgment model: skill selection and glob-result ranking (one `noul` per candidate), completion and goal checks, drift reminders, interjection routing, tool-output and test-log filtering, and approval of single workspace operations. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · luobosibing2 · `TS` · `noul` · call site [`packages/jev/src/selection.ts`](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts), read by a model 2026-10-28</sub>

- **[jev-pruner](https://github.com/tamaratran/jev-pruner)** — Trims long shell output before the model sees it, asking one Noul per chunk.
  <sub>`Plugin` · ★100+ · tamaratran · `TS` · `noul` · call site [`src/jev.ts`](https://github.com/tamaratran/jev-pruner/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[mu](https://github.com/qybaihe/mu)** — Coding agent and desktop app built on pi that asks Jev at 40 decision points which tool-output chunks enter the context, which stale tool results to drop, whether a rule-flagged command was asked for and whether fetched pages or MCP output carry injected instructions.
  <sub>`Project` · ★100+ · qybaihe · `TS` · `choice` · `noul` · `score` · call site [`packages/kyrn-judge/src/providers/typesafe.ts`](https://github.com/qybaihe/mu/blob/HEAD/packages/kyrn-judge/src/providers/typesafe.ts) · ⚠ `self-submitted`</sub>

- **[Quicksilver](https://github.com/UditAkhourii/quicksilver)** — Claude Code skill that hands relevance calls to Jev: one noul per file, log line or ticket ('which of these files handle auth?'), asked in parallel and sorted by probability, so Claude gets a shortlist with confidences instead of reading everything. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · uditakhourii · `JS` · `noul` · call site [`skills/quicksilver/scripts/qs.mjs`](https://github.com/UditAkhourii/quicksilver/blob/HEAD/skills/quicksilver/scripts/qs.mjs), read by a model 2026-10-24</sub>

- **[Winnow](https://github.com/GhalebDweikat/winnow)** — Context garbage collection for Claude Code: when Read, Bash or Grep dump a wall of output, each chunk is judged for relevance to the current task.
  <sub>`Plugin` · ★100+ · `Py` · `noul` · call site [`sidecar/src/winnow/judge.py`](https://github.com/GhalebDweikat/winnow/blob/HEAD/sidecar/src/winnow/judge.py), read 2026-09-22</sub>

- **[claude-jev](https://github.com/0x7067/claude-jev)** — Claude Code and Pi plugin that sends small judgments to Jev: whether an edit breaks a rule in CLAUDE.md (blocked with a file:line citation), which context blocks to keep verbatim at compaction, a model tier per subagent with nouls on its brief, and a routing hint per prompt. Every hook fails open. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · 0x7067 · `Py` · call site [`scripts/jev.py`](https://github.com/0x7067/claude-jev/blob/HEAD/scripts/jev.py), read 2026-09-22</sub>

- **[dsh-jev-tools](https://github.com/HorusJiang/dsh-jev-tools)** — DeepSeek Harness plugin asking Jev, before tool output enters the context, which segments of a long read or fetch matter (kept by rank, not threshold), whether a fetched page holds instructions aimed at an AI (warned at 0.75, left unchanged), which skill to suggest, and if a done claim has evidence. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · horusjiang · `TS` · call site [`src/config.ts`](https://github.com/HorusJiang/dsh-jev-tools/blob/HEAD/src/config.ts), read 2026-09-24</sub>

- **[DSPy System One agent patterns](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns)** — Six-step DSPy tutorial that builds one coding agent: a frontier model writes code in a dspy.RLM sandbox while Jev, through DSPy's TypeSafe LM, answers the agent's closed questions: is a command safe to run, which tool fits, how much of a past turn matters, and can a step be delegated. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · cmpnd-ai · `Py` · `noul` · `choice` · `score` · call site [`config.py`](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns/blob/HEAD/config.py), read by a model 2026-12-11 · ⚠ `no licence`</sub>

- **[fast-compact](https://github.com/NodarDavituri/fast-compact)** — Claude Code plugin that frees context in about a second without summarising: Jev answers one noul per older, long tool output on whether later steps still need it, those rated needed stay whole, and the rest are cut to their start and end, with the full text saved for Claude to read back. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · NodarDavituri · `TS` · `noul` · call site [`src/jev.ts`](https://github.com/NodarDavituri/fast-compact/blob/HEAD/src/jev.ts), read by a model 2026-11-09</sub>

- **[fast-dev-compaction](https://github.com/leonaaardob/fast-dev-compaction)** — Codex plugin: verbatim Jev-guided context restoration around session compaction. Port of tamaratran/fast-jev-compaction to Codex lifecycle hooks. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · leonaaardob · `TS` · call site [`src/request.ts`](https://github.com/leonaaardob/fast-dev-compaction/blob/HEAD/src/request.ts), read 2026-09-24</sub>

- **[fast-jev-compaction-opencode](https://github.com/overbit/fast-jev-compaction-opencode)** — OpenCode V2 plugin that compacts context by classifying instead of summarizing: it asks Jev, with noul questions, whether each completed tool call and its output still matter, keeps those and drops what can be re-read or re-run, and falls back to OpenCode's compaction if that fails or saves little. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · overbit · `TS` · `noul` · call site [`src/request.ts`](https://github.com/overbit/fast-jev-compaction-opencode/blob/HEAD/src/request.ts), read by a model 2026-11-06</sub>

- **[jev](https://github.com/BorisLeMeec/jev)** — A claude code plugin for jev <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · borislemeec · `Go` · call site [`internal/typesafe/client.go`](https://github.com/BorisLeMeec/jev/blob/HEAD/internal/typesafe/client.go), read 2026-09-22</sub>

- **[jev-compaction-plus](https://github.com/cth9191/jev-compaction-plus)** — Claude Code compaction by Jev instead of a summary: for every old tool result Jev answers whether the assistant still needs it word for word; kept results stay verbatim and dropped ones move to a drawer file Claude can read back. A fork of fast-jev-compaction with three fixes for huge sessions. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · cth9191 · `TS` · `noul` · call site [`hooks/fast-jev.ts`](https://github.com/cth9191/jev-compaction-plus/blob/HEAD/hooks/fast-jev.ts), read by a model 2026-10-31</sub>

- **[jev-rules](https://github.com/EliaAlberti/jev-rules)** — Jev picks which of your rules apply to each prompt, so Claude only sees the ones that matter. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · eliaalberti · `JS` · call site [`plugins/jev-rules/hooks/lib/jev.mjs`](https://github.com/EliaAlberti/jev-rules/blob/HEAD/plugins/jev-rules/hooks/lib/jev.mjs), read 2026-09-22</sub>

- **[jev_project_context](https://github.com/poiuyjie/jev_project_context)** — Evidence-first long-term experiment memory skill for AI coding agents, with optional Jev decision-model layers <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · poiuyjie · `Py` · call site [`scripts/jev_client.py`](https://github.com/poiuyjie/jev_project_context/blob/HEAD/scripts/jev_client.py), read 2026-09-22</sub>

- **[lcc](https://github.com/lucasmartins-ai/lcc)** — Local Context Compiler (lcc): clean, dedupe and compact prompt context before it reaches the model, then report every block dropped, the cache tokens a pass invalidates and when pruning pays off. Runs offline with a local 1K decision model. MIT, no API key, zero telemetry. <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · lucasmartins-ai · `Py` · call site [`src/lcc/relevance/jev.py`](https://github.com/lucasmartins-ai/lcc/blob/HEAD/src/lcc/relevance/jev.py), read 2026-09-24</sub>

- **[omp-jev-compaction](https://github.com/jerryfane/omp-jev-compaction)** — Verbatim Jev-scored context reduction for omp, over TypeSafe or OpenRouter <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · jerryfane · `TS` · call site [`src/vendor/fast-jev/request.ts`](https://github.com/jerryfane/omp-jev-compaction/blob/HEAD/src/vendor/fast-jev/request.ts), read 2026-09-22</sub>

- **[OpenCode plugin for decision models](https://github.com/atvari-eu/opencode-decisions)** — OpenCode plugin where Jev screens tool results for junk and prompt injection, vets permission requests, picks the model and reasoning effort for each turn, keeps or drops tool calls during compaction, checks whether the agent stopped early and searches code by meaning. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · atvari-eu · `TS` · `noul` · `choice` · `score` · call site [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts), read by a model 2026-11-20</sub>

- **[optim-jev](https://github.com/Oqura-ai/optim-jev)** — Claude Code plugin (Codex too) with three Jev tools: jev-compacter asks which stale tool calls and outputs can be dropped when context is compacted, jev-router picks a model and effort for each subagent, and jev-skills sends a short relevant skill list per prompt instead of the whole catalog. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · Oqura-ai · `Py` · `noul` · call site [`src/optim_jev/tools/jev_compacter/jev.py`](https://github.com/Oqura-ai/optim-jev/blob/HEAD/src/optim_jev/tools/jev_compacter/jev.py), read by a model 2026-10-30</sub>

- **[pi-fast-jev-compaction (joelhooks)](https://github.com/joelhooks/pi-fast-jev-compaction)** — Pi extension that prunes stale tool history while keeping conversation text verbatim: for each eligible tool call it asks Jev two noul questions, whether to keep the call and whether to keep its result, and keeps, trims or drops them; Pi's own summary compaction takes over when that is not enough. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · joelhooks · `TS` · `noul` · call site [`src/core/request.ts`](https://github.com/joelhooks/pi-fast-jev-compaction/blob/HEAD/src/core/request.ts), read by a model 2026-12-05</sub>

- **[pi-jev](https://github.com/iefnaf/pi-jev)** — Pi extension suite powered by Jev: selective context compaction and model routing <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · iefnaf · `TS` · call site [`src/vendor/fast-jev-compaction/request.ts`](https://github.com/iefnaf/pi-jev/blob/HEAD/src/vendor/fast-jev-compaction/request.ts), read 2026-09-24</sub>

- **[pi-jev-context](https://github.com/Nyarlathoteppppp/pi-jev-context)** — Model performance first. Token savings second. A Pi extension with freshness-aware read dedupe, Jev log filtering, and searchable verbatim recall. Keeps existing message history intact. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · nyarlathoteppppp · `TS` · call site [`bench/experimental/jev.ts`](https://github.com/Nyarlathoteppppp/pi-jev-context/blob/HEAD/bench/experimental/jev.ts), read 2026-09-22</sub>

- **[pi-jewter](https://github.com/bobuk/pi-jewter)** — Pi extension that picks a model for each agent step: with jewter/auto selected, before each step it asks Jev what kind of task it is and how much capability it needs, then chooses one of your configured models and a thinking level. It also offers optional context compaction. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · bobuk · `TS` · `choice` · `score` · call site [`src/jev/types.ts`](https://github.com/bobuk/pi-jewter/blob/HEAD/src/jev/types.ts), read by a model 2026-12-11</sub>

- **[save-token-jev-clean](https://github.com/IAmUnbounded/save-token-jev-clean)** — Portable, Jev-guided context compaction for coding agents: instead of an LLM rewriting old context into a lossy summary, Jev decides which tool calls and results still matter, and user and assistant text is kept verbatim.
  <sub>`Plugin` · ★10+ · iamunbounded · `TS` · call site [`src/cli.ts`](https://github.com/IAmUnbounded/save-token-jev-clean/blob/HEAD/src/cli.ts), read 2026-09-24</sub>

- **[skimmer](https://github.com/dorkitude/skimmer)** — CLI that cuts pages, files and lists down to what serves a goal: each ~2,000-character chunk or list item gets one Jev yes/no, does this help with the goal, and only kept parts come back, in order. An optional second question flags text trying to steer the reader: a filter, not a security boundary. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · dorkitude · `Go` · `noul` · call site [`internal/jev/client.go`](https://github.com/dorkitude/skimmer/blob/HEAD/internal/jev/client.go), read by a model 2026-10-31</sub>

- **[yoshi](https://github.com/compozy/yoshi)** — Context-pruning proxy for Claude Code and Codex: Jev judges which history is still needed, measured not claimed. POC here now, heading soon into https://github.com/compozy/compozy <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · compozy · `TS` · call site [`benchmarks/jev-calibrate.ts`](https://github.com/compozy/yoshi/blob/HEAD/benchmarks/jev-calibrate.ts), read 2026-09-22</sub>

- **[alphaoptimizer](https://github.com/alpha-tales/alphaoptimizer)** — Jev-powered output optimization for Codex, built to keep large tool results concise and usable. <sub>(upstream description)</sub>
  <sub>`Plugin` · alpha-tales · `TS` · call site [`dist/src/providers/jev.js`](https://github.com/alpha-tales/alphaoptimizer/blob/HEAD/dist/src/providers/jev.js), read 2026-09-22</sub>

- **[Astra + Jev](https://github.com/Oranquelui/astra-jev-harness)** — Agent skills and a harness for Codex Desktop, Codex CLI and Claude Code. Before the coding model writes code, it asks Jev one noul per candidate file (does the task need it?) and keeps only sure yeses, keeping everything when any answer is unsure; it also sorts test evidence and long logs. <sub>(written by a model)</sub>
  <sub>`Plugin` · Oranquelui · `Go` · `noul` · call site [`internal/harness/provider.go`](https://github.com/Oranquelui/astra-jev-harness/blob/HEAD/internal/harness/provider.go), read by a model 2026-11-17 · ⚠ `vendor numbers`</sub>

- **[cairn-jev-lab](https://github.com/Cairn-ink/cairn-jev-lab)** — Test what your AI should remember. An experimental, source-aware memory admission evaluator powered by Jev, with editable cases and inspectable results. <sub>(upstream description)</sub>
  <sub>`Project` · cairn-ink · `JS` · call site [`src/jev.mjs`](https://github.com/Cairn-ink/cairn-jev-lab/blob/HEAD/src/jev.mjs), read 2026-09-22</sub>

- **[claude-jev-advisor](https://github.com/delt96/claude-jev-advisor)** — Claude Code hooks that ask Jev yes/no questions: one suggests /compact or /clear at the end of a turn when the conversation is large and the work has reached a stopping point, the other asks before a command deletes real files that cannot be restored. <sub>(written by a model)</sub>
  <sub>`Plugin` · delt96 · `TS` · `noul` · call site [`src/jev.ts`](https://github.com/delt96/claude-jev-advisor/blob/HEAD/src/jev.ts), read by a model 2026-12-23</sub>

- **[Codex Decision](https://github.com/philippelhaus/codex-decision)** — VS Code extension for Codex that asks a decision model, one noul per line, whether each line of a long tool output holds a finding the task needs, then shortens the output and links the original. Its MCP tools also score context candidates, classify test failures and check completion claims. <sub>(written by a model)</sub>
  <sub>`Plugin` · philippelhaus · `Rs` · `noul` · `score` · `choice` · call site [`rust/decision/src/provider.rs`](https://github.com/philippelhaus/codex-decision/blob/HEAD/rust/decision/src/provider.rs), read by a model 2026-11-21</sub>

- **[Codex Jev](https://github.com/Hyper-AI-Lab/codex-jev)** — Retrieval layer for Codex, as an MCP server: it finds candidate code, test, config and log excerpts locally, can then ask Jev one noul per excerpt (is it useful evidence for the query) and one per stated requirement, and returns a bounded, source-addressed set chosen by relevance and coverage. <sub>(written by a model)</sub>
  <sub>`Plugin` · Hyper-AI-Lab · `JS` · `noul` · call site [`src/investigator.mjs`](https://github.com/Hyper-AI-Lab/codex-jev/blob/HEAD/src/investigator.mjs), read by a model 2026-11-24</sub>

- **[deepseek-harness-jev-pre-compaction](https://github.com/wjw66/deepseek-harness-jev-pre-compaction)** — A pre-compaction advisor for DeepSeek Harness. Runs before the standard `compaction-basic` backend, using TypeSafe JEV to safely prune low-value tool results from model context. Original session events stay in the append-only log; only the model-visible view is replaced with compact markers or
  <sub>`Project` · wjw66 · `TS` · call site [`src/jev/protocol.ts`](https://github.com/wjw66/deepseek-harness-jev-pre-compaction/blob/HEAD/src/jev/protocol.ts), read 2026-09-22</sub>

- **[dsh-jev-prune](https://github.com/yangyu666/dsh-jev-prune)** — Jev-judged context compaction for DeepSeek Harness: semantic tool-result pruning + deterministic receipt compaction <sub>(upstream description)</sub>
  <sub>`Project` · yangyu666 · `JS` · call site [`src/jev.js`](https://github.com/yangyu666/dsh-jev-prune/blob/HEAD/src/jev.js), read 2026-09-22</sub>

- **[dsh-memory-hybrid](https://github.com/dolou12388/dsh-memory-hybrid)** — Long-term memory plugin for DeepSeek Harness with weighted, forgetting and revivable memories: when turned on, Jev is asked what kind of memory each candidate is and how much it is worth keeping, and the answer decides whether and how it is stored. <sub>(written by a model)</sub>
  <sub>`Plugin` · dolou12388 · `JS` · `choice` · call site [`plugin/src/pipeline/extract.js`](https://github.com/dolou12388/dsh-memory-hybrid/blob/HEAD/plugin/src/pipeline/extract.js), read by a model 2026-12-09</sub>

- **[dsh-plugin-jev-compaction](https://github.com/yytbit/dsh-plugin-jev-compaction)** — Context compaction for DeepSeek Harness: when the window fills, Jev scores how much each message matters to the task, and the plugin keeps the important ones and compacts the rest instead of dropping the oldest first. <sub>(written by a model)</sub>
  <sub>`Plugin` · yytbit · `TS` · `score` · call site [`src/jev.ts`](https://github.com/yytbit/dsh-plugin-jev-compaction/blob/HEAD/src/jev.ts), read by a model 2026-12-21</sub>

- **[fast-compaction-dsh](https://github.com/kolawong/fast-compaction-dsh)** — Verdict-based context compaction for DeepSeek Harness — replaces lossy LLM summaries with fast keep/truncate/drop decisions from jev-latest; everything kept stays verbatim. Port of tamaratran/fast-jev-compaction. <sub>(upstream description)</sub>
  <sub>`Project` · kolawong · `TS` · call site [`src/jev.ts`](https://github.com/kolawong/fast-compaction-dsh/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[fast-jev for OpenCode](https://github.com/nrdz-labs/fast-jev-opencode)** — OpenCode plugin that prunes stale tool calls and bulky results from each outgoing model request: Jev answers two nouls per call, whether the call and whether its full output should stay, and code drops or truncates the rest; stored history and OpenCode's own compaction are untouched. <sub>(written by a model)</sub>
  <sub>`Plugin` · nrdz-labs · `TS` · `noul` · call site [`jev.ts`](https://github.com/nrdz-labs/fast-jev-opencode/blob/HEAD/jev.ts), read by a model 2026-11-09</sub>

- **[genigrep](https://github.com/Cloudgeni-ai/genigrep)** — Code search for coding agents and people: ripgrep finds candidate files from a question and keywords, then Jev ranks the files and checks each passage with nouls (relevant? covers this part?), and only the passages that answer are printed. It is a CLI, an MCP server, a library and a skill. <sub>(written by a model)</sub>
  <sub>`Project` · Cloudgeni-ai · `TS` · `noul` · call site [`src/engine/client.ts`](https://github.com/Cloudgeni-ai/genigrep/blob/HEAD/src/engine/client.ts), read by a model 2026-11-18 · ⚠ `vendor numbers`</sub>

- **[grokbot-jev-skills](https://github.com/fal3/grokbot-jev-skills)** — Ten skills for Grok Bot and other agents that ask Jev through hermes-jev-skills' jev CLI, pinned by its installer behind a response check: which search results to read, how to sort a mailbox or triage support messages, whether a routine should wake the user, which transcript turns to keep. <sub>(written by a model)</sub>
  <sub>`Plugin` · fal3 · `Py` · `sh` · call site [`tools/jev_runtime.py`](https://github.com/fal3/grokbot-jev-skills/blob/HEAD/tools/jev_runtime.py), read by a model 2026-12-24</sub>

- **[herrscher-jev-compactor](https://github.com/Herrscherd/herrscher-jev-compactor)** — Compaction stage that, before a session's backend summarises its conversation, asks Jev which tool calls the assistant still needs and prunes the others from the history, keeping everything else verbatim with no summary written. <sub>(written by a model)</sub>
  <sub>`Plugin` · Herrscherd · `Go` · `noul` · call site [`client.go`](https://github.com/Herrscherd/herrscher-jev-compactor/blob/HEAD/client.go), read by a model 2026-12-29</sub>

- **[Jev by Example](https://github.com/ReallyArtificial/jev-by-example)** — Ten runnable JavaScript agent decisions, one file each: reconciling a new memory against a stored one, gating whether an HTTP 200 really satisfied the task, retry vs. reconcile after an uncertain write, scoring context against a budget, checking a handoff for dropped prohibitions.
  <sub>`Project` · Really Artificial · `JS` · `choice` · `score` · `noul` · call site [`src/client.mjs`](https://github.com/ReallyArtificial/jev-by-example/blob/HEAD/src/client.mjs), read 2026-09-22 · ⚠ `AI-written`</sub>

- **[Jev Codex Token Saver](https://github.com/jcressler/jev-codex-token-saver)** — Codex plugin whose MCP server searches the workspace or groups a large log locally, then asks Jev one noul per candidate excerpt on whether it holds evidence for the query and for each stated requirement, and returns only the selected exact excerpts to Codex. <sub>(written by a model)</sub>
  <sub>`Plugin` · jcressler · `JS` · `noul` · call site [`src/investigator.mjs`](https://github.com/jcressler/jev-codex-token-saver/blob/HEAD/src/investigator.mjs), read by a model 2026-11-10</sub>

- **[Jev Filter](https://github.com/apixly-ai/jev-filter)** — Semantic filter for agent tool results: it asks Jev which search results, code symbols and log lines matter to the task so only compact, typed evidence enters the agent's context, and for short browser or desktop goals which observed control to use next. <sub>(written by a model)</sub>
  <sub>`Plugin` · apixly-ai · `Py` · `choice` · `noul` · call site [`src/jev_context/provider.py`](https://github.com/apixly-ai/jev-filter/blob/HEAD/src/jev_context/provider.py), read by a model 2026-12-07 · ⚠ `vendor numbers`</sub>

- **[JEV Fuse](https://github.com/0xshikhar/jev-fuse)** — Proxy between coding agents and a decision model that turns probabilities into actions. Shell commands pass a denylist and an allowlist; the rest get four nouls (destroys data or history, leaks secrets, weakens security), and doubtful ones ask the user. Its MCP tools also route and prune context. <sub>(written by a model)</sub>
  <sub>`Project` · 0xshikhar · `Py` · `noul` · `choice` · call site [`src/jevfuse/provider/jev.py`](https://github.com/0xshikhar/jev-fuse/blob/HEAD/src/jevfuse/provider/jev.py), read by a model 2026-11-22</sub>

- **[JEV Research MCP](https://github.com/merth1470/jev-research-mcp)** — Self-hosted MCP server for coding-agent web research: it searches, asks Jev one noul per search result whether to fetch it, parses the pages into blocks, asks again per block whether it is useful evidence, and returns compact evidence with its sources within a token budget. <sub>(written by a model)</sub>
  <sub>`Plugin` · merth1470 · `Py` · `noul` · call site [`src/jev_research_mcp/jev/http_provider.py`](https://github.com/merth1470/jev-research-mcp/blob/HEAD/src/jev_research_mcp/jev/http_provider.py), read by a model 2026-11-18 · ⚠ `3rd-party key`</sub>

- **[jev-claude-router](https://github.com/Flam1ngFir3ball/jev-claude-router)** — Claude Code plugin that picks the model tier and effort for every turn: Jev chooses which tier should handle the prompt and scores how much thinking it takes, and the plugin checks the answer against context size, confidence and price before rewriting each model request. <sub>(written by a model)</sub>
  <sub>`Plugin` · Flam1ngFir3ball · `TS` · `choice` · `score` · call site [`hooks/jev.ts`](https://github.com/Flam1ngFir3ball/jev-claude-router/blob/HEAD/hooks/jev.ts), read by a model 2026-11-29</sub>

- **[jev-compact](https://github.com/fatelei/jev-compact)** — Jev-scored context compaction for OpenAI Codex CLI — scores every tool call before compaction and restores critical tool outputs verbatim after it <sub>(upstream description)</sub>
  <sub>`Plugin` · fatelei · `TS` · call site [`plugins/jev-compact/dist/fast-jev.mjs`](https://github.com/fatelei/jev-compact/blob/HEAD/plugins/jev-compact/dist/fast-jev.mjs), read 2026-09-24</sub>

- **[jev-compaction](https://github.com/picaye/jev-compaction)** — Context compaction for Hermes sessions that never summarises: every tool call is scored by TypeSafe's Jev model, stale calls are dropped, everything kept stays verbatim. <sub>(upstream description)</sub>
  <sub>`Project` · picaye · `JS` · call site [`hermes-compact.mjs`](https://github.com/picaye/jev-compaction/blob/HEAD/hermes-compact.mjs), read 2026-09-22</sub>

- **[jev-compaction](https://github.com/Waxmell114514/jev-compaction)** — A context compactor that can only score, never write — so an agent's memory can't hold a fact the transcript never contained. Working demo, runs offline. <sub>(upstream description)</sub>
  <sub>`Project` · waxmell114514 · `Py` · call site [`jevctx/jev.py`](https://github.com/Waxmell114514/jev-compaction/blob/HEAD/jevctx/jev.py), read 2026-09-24</sub>

- **[jev-compactor](https://github.com/edwardyen724-g/jev-compactor)** — Context compaction for AI agents without summarizing: Jev judges each message's relevance to the current goal and the dropped ones are removed byte for byte, while the same pass flags destructive commands, data exfiltration, thrashing loops and goal drift. Library, CLI and MCP server. <sub>(written by a model)</sub>
  <sub>`Project` · edwardyen724-g · `TS` · `noul` · `choice` · `score` · call site [`packages/jev-compactor/src/jev.ts`](https://github.com/edwardyen724-g/jev-compactor/blob/HEAD/packages/jev-compactor/src/jev.ts), read by a model 2026-12-19</sub>

- **[jev-docs](https://github.com/chenrui333/jev-docs)** — Community-maintained history of Jev / TypeSafe System One APIs, SDKs, agent guidance, and engineering best practices. <sub>(upstream description)</sub>
  <sub>`SDK` · chenrui333 · `Py` · call site [`src/jev_docs/sync.py`](https://github.com/chenrui333/jev-docs/blob/HEAD/src/jev_docs/sync.py), read 2026-09-22</sub>

- **[jev-hooks (nine Claude Code hooks)](https://github.com/austpryb/jev-hooks)** — Nine Claude Code hooks that ask Jev bounded questions: whether a shell command is risky enough to need asking, which prompts and conclusions must survive compaction, and other gates the harness would otherwise trust itself on. <sub>(written by a model)</sub>
  <sub>`Plugin` · austpryb · `Py` · `choice` · `score` · `noul` · call site [`lib/jev.py`](https://github.com/austpryb/jev-hooks/blob/HEAD/lib/jev.py), read by a model 2026-12-30</sub>

- **[jevbrief](https://github.com/Parthkomalwad/jevbrief)** — Python library (jevbrief on PyPI) that turns a raw source such as a web page or a log into a small state for Jev: rules keep the facts that matter and record a reason for every drop, then it asks Jev one typed question and keeps a trace that can be replayed. <sub>(written by a model)</sub>
  <sub>`SDK` · Parthkomalwad · `Py` · `choice` · `noul` · `score` · call site [`jevbrief/jev.py`](https://github.com/Parthkomalwad/jevbrief/blob/HEAD/jevbrief/jev.py), read by a model 2026-11-10</sub>

- **[jevprune](https://github.com/ibrahemid/jevprune)** — Filter command output for coding agents using a task description. <sub>(upstream description)</sub>
  <sub>`Project` · ibrahemid · `TS` · call site [`src/typesafe-client.ts`](https://github.com/ibrahemid/jevprune/blob/HEAD/src/typesafe-client.ts), read 2026-09-24</sub>

- **[jevskill](https://github.com/lazniak/jevskill)** — Agent skill for Claude Code, Codex and 20 other agents that hands big tool output to Jev instead of the main model: it splits a log into blocks, asks Jev which ones matter, and passes only the few relevant lines on. Its script also asks any noul, choice or score question from the command line. <sub>(written by a model)</sub>
  <sub>`Plugin` · lazniak · `Py` · `noul` · `choice` · `score` · call site [`skills/jev/scripts/jev_query.py`](https://github.com/lazniak/jevskill/blob/HEAD/skills/jev/scripts/jev_query.py), read by a model 2026-11-15 · ⚠ `vendor numbers`</sub>

- **[JevTrace](https://github.com/123wwwa/JevTrace)** — Returns the JS/TS code a coding task needs within a token budget: the TypeScript compiler follows calls, types, callers and tests, and Jev scores each candidate's relevance (noul) and picks which to inspect next (choice). It runs as an MCP server for Claude Code, Codex and Cursor. <sub>(written by a model)</sub>
  <sub>`Project` · 123wwwa · `TS` · `noul` · `choice` · call site [`src/decision-backends.ts`](https://github.com/123wwwa/JevTrace/blob/HEAD/src/decision-backends.ts), read by a model 2026-11-18 · ⚠ `vendor numbers`</sub>

- **[jit-context](https://github.com/wojciechwiesner/jit-context)** — Architectural Moat: JIT-JEV Context OS — Epistemic runtime & JEV System 1 context gate for AI agents (L0 SQLite WAL <3ms, Epistemic Invariants I1–I10, CERN Zenodo DOI: 10.5281/zenodo.22649542) <sub>(upstream description)</sub>
  <sub>`Project` · wojciechwiesner · `Py` · call site [`src/cognitive/jev_engine.py`](https://github.com/wojciechwiesner/jit-context/blob/HEAD/src/cognitive/jev_engine.py), read 2026-09-24</sub>

- **[jselect](https://github.com/keltokhy/jselect)** — Useful evidence for your AI, within a token budget. A fast, source-linked context selector for files, records, and agents. <sub>(upstream description)</sub>
  <sub>`Project` · keltokhy · `Py` · call site [`src/jselect/judge.py`](https://github.com/keltokhy/jselect/blob/HEAD/src/jselect/judge.py), read 2026-09-22</sub>

- **[ldraw-nova](https://github.com/anteloc/ldraw-nova)** — Agent workflow that turns a model idea into an LDraw LEGO model with physics checks and visual evidence; its lucix skill splits long documents into sections and asks Jev whether each one is needed for the task, so the agent reads only the kept sections. <sub>(written by a model)</sub>
  <sub>`Project` · anteloc · `Py` · `noul` · call site [`.agents/skills/lucix/scripts/lucix/jev.py`](https://github.com/anteloc/ldraw-nova/blob/HEAD/.agents/skills/lucix/scripts/lucix/jev.py), read by a model 2026-12-25</sub>

- **[Memworthy](https://github.com/AfnanHussain10/Memworthy)** — Python library deciding what an agent should remember: for each candidate it asks a decision model typed questions, such as whether it is a lasting fact or a passing state, whose fact it is, whether it corrects an old one or holds a secret; a policy turns the answers into store, update or ignore. <sub>(written by a model)</sub>
  <sub>`SDK` · AfnanHussain10 · `Py` · `noul` · `choice` · `score` · call site [`src/memworthy/judges/jev.py`](https://github.com/AfnanHussain10/Memworthy/blob/HEAD/src/memworthy/judges/jev.py), read by a model 2026-12-13</sub>

- **[Mnemon](https://github.com/grivn/mnemon-memory-agent)** — Long-term memory agent that keeps raw, dated records and judges them when a question arrives: for every record its searches return, it asks Jev in one request whether the next reply should use it and whether a later message makes it no longer current (two nouls each). <sub>(written by a model)</sub>
  <sub>`Project` · grivn · `TS` · `noul` · call site [`plugins/dsh-mnemon-strategy-jev-optmem/src/judge.ts`](https://github.com/grivn/mnemon-memory-agent/blob/HEAD/plugins/dsh-mnemon-strategy-jev-optmem/src/judge.ts), read by a model 2026-11-16 · ⚠ `3rd-party key` `vendor numbers`</sub>

- **[omp-statify](https://github.com/d3d0n/omp-statify)** — Oh My Pi extension that uses Jev to pick the useful parts of large text results from any tool before they enter the agent's context: Jev judges each chunk with a yes/no question and low-confidence chunks stay visible. <sub>(written by a model)</sub>
  <sub>`Plugin` · d3d0n · `TS` · `noul` · call site [`src/index.ts`](https://github.com/d3d0n/omp-statify/blob/HEAD/src/index.ts), read by a model 2026-12-21 · ⚠ `no licence`</sub>

- **[OpenCode Jev Compaction](https://github.com/christian-taillon/opencode-jev-compactor)** — OpenCode plugin that hooks native session compaction: it reads the transcript, asks Jev narrow questions about the tool evidence in it, and may append short guidance to OpenCode's own compaction prompt. Jev never writes the summary. <sub>(written by a model)</sub>
  <sub>`Plugin` · christian-taillon · `TS` · `choice` · `score` · `noul` · call site [`src/plugin/options.ts`](https://github.com/christian-taillon/opencode-jev-compactor/blob/HEAD/src/plugin/options.ts), read by a model 2026-12-11 · ⚠ `archived`</sub>

- **[opencode-context-pruner](https://github.com/hoshinodis/opencode-context-pruner)** — OpenCode plugin that prunes the outgoing model request: Jev judges each stale tool call and result, which is kept, truncated or dropped from the request view, by default only for compaction requests, while the saved session history stays untouched. <sub>(written by a model)</sub>
  <sub>`Plugin` · hoshinodis · `TS` · `noul` · call site [`src/vendor/request.ts`](https://github.com/hoshinodis/opencode-context-pruner/blob/HEAD/src/vendor/request.ts), read by a model 2026-12-25</sub>

- **[opencode-jev-safe-compact](https://github.com/lewistouchtech/opencode-jev-safe-compact)** — OpenCode plugin whose /jev-compact command prunes a session's tool history: it asks Jev yes/no questions about each tool call and keeps the outputs that still matter verbatim, shortens the rest to head and tail, and never removes the call itself. <sub>(written by a model)</sub>
  <sub>`Plugin` · lewistouchtech · `TS` · `noul` · call site [`src/jev.ts`](https://github.com/lewistouchtech/opencode-jev-safe-compact/blob/HEAD/src/jev.ts), read by a model 2026-12-15</sub>

- **[pi-fast-jev-compaction](https://github.com/KamilPostrozny/pi-fast-jev-compaction)** — Fast JEV compaction extension for pi <sub>(upstream description)</sub>
  <sub>`Plugin` · kamilpostrozny · `TS` · call site [`extensions/fast-jev-core.ts`](https://github.com/KamilPostrozny/pi-fast-jev-compaction/blob/HEAD/extensions/fast-jev-core.ts), read 2026-09-22</sub>

- **[pi-jev-compact](https://github.com/ilkerulusoy/pi-jev-compact)** — Selective, verbatim context compaction for Pi: Jev scores every tool call and result, unneeded calls are dropped and the rest stays verbatim, with no LLM-written summary.
  <sub>`Plugin` · ilkerulusoy · `TS` · call site [`src/core/jev.ts`](https://github.com/ilkerulusoy/pi-jev-compact/blob/HEAD/src/core/jev.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[pi-jev-compaction](https://github.com/nourhelmi/pi-jev-compaction)** — Automatic Jev context clearing for Pi. Keep the conversation, prune stale tool output, retrieve originals without rerunning commands. <sub>(upstream description)</sub>
  <sub>`Plugin` · nourhelmi · `TS` · call site [`src/pruning.ts`](https://github.com/nourhelmi/pi-jev-compaction/blob/HEAD/src/pruning.ts), read 2026-09-24</sub>

- **[pi-jev-context](https://github.com/kevinpita/pi-jev-context)** — Reversible context pruning for Pi, powered by TypeSafe Jev. Keep useful context without deleting session history. <sub>(upstream description)</sub>
  <sub>`Plugin` · kevinpita · `TS` · call site [`src/jev.ts`](https://github.com/kevinpita/pi-jev-context/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[pi-jev-context-curator](https://github.com/Shashank-H/pi-jev-context-curator)** — A Jev based context curator for pi <sub>(upstream description)</sub>
  <sub>`Plugin` · shashank-h · `TS` · call site [`extensions/curator-jev/config.ts`](https://github.com/Shashank-H/pi-jev-context-curator/blob/HEAD/extensions/curator-jev/config.ts), read 2026-09-24</sub>

- **[pi-sieve](https://github.com/risingpresage/pi-sieve)** — Extensions for the Pi coding agent: semantic routing, compaction that asks Jev or Clef which parts of the history to keep, durable tabs and a guardrail suite, using Pi's classifier questions mapped to Jev's yes/no, choice and score types. <sub>(written by a model)</sub>
  <sub>`Plugin` · risingpresage · `TS` · `noul` · `choice` · `score` · call site [`src/classifier-adapter.ts`](https://github.com/risingpresage/pi-sieve/blob/HEAD/src/classifier-adapter.ts), read by a model 2026-12-21</sub>

- **[pi-skimmer](https://github.com/jon-devlapaz/pi-skimmer)** — Extension for the Pi coding agent with two tools, skim_text and filter_items: it splits supplied text or JSON records into units and asks Jev one noul per unit on whether it would help reach the stated goal, keeping relevant chunks with their line ranges and never dropping what Jev did not judge. <sub>(written by a model)</sub>
  <sub>`Plugin` · jon-devlapaz · `TS` · `noul` · call site [`extensions/skimmer/core.ts`](https://github.com/jon-devlapaz/pi-skimmer/blob/HEAD/extensions/skimmer/core.ts), read by a model 2026-11-24 · ⚠ `archived`</sub>

- **[playwright-jev](https://github.com/AdriaanVE/playwright-jev)** — Add-on for @playwright/test that asks Jev small typed questions where a suite would rerun everything or spend an LLM turn: a choice for a failure's root cause that drives retry and heal, scores to prune snapshots and order tests, nouls to verify steps and assertions, and a choice to heal locators. <sub>(written by a model)</sub>
  <sub>`Plugin` · AdriaanVE · `TS` · `choice` · `noul` · `score` · call site [`src/providers/openrouter.ts`](https://github.com/AdriaanVE/playwright-jev/blob/HEAD/src/providers/openrouter.ts), read by a model 2026-11-23</sub>

- **[Semble + Jev (sj)](https://github.com/fatelei/semble-jev)** — Code search CLI and agent skill for Codex and Claude: Semble retrieves the top snippets locally, then one Jev request asks a relevance noul per snippet and keeps those above 0.5, so the agent reads less code; --local skips Jev. <sub>(written by a model)</sub>
  <sub>`Plugin` · fatelei · `Py` · `noul` · call site [`src/semble_jev/backend.py`](https://github.com/fatelei/semble-jev/blob/HEAD/src/semble_jev/backend.py), read by a model 2026-11-10</sub>

- **[smoking-extraction-benchmark](https://github.com/vclic/smoking-extraction-benchmark)** — Synthetic smoking-history extraction benchmark comparing TypeSafe Jev and OpenAI structured outputs, with reproducible accuracy, cost, and latency results. <sub>(upstream description)</sub>
  <sub>`Benchmark` · vclic · `Py` · call site [`smoking_eval/providers.py`](https://github.com/vclic/smoking-extraction-benchmark/blob/HEAD/smoking_eval/providers.py), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[tokencrunch](https://github.com/eyaltoledano/tokencrunch)** — Keeps coding-agent context lean before compaction: it spills noisy logs to disk, guards repeat reads and loops, and narrows reads and searches with a local reranker, optionally asking Jev yes/no questions about which lines are relevant in hybrid or Jev-only mode. <sub>(written by a model)</sub>
  <sub>`Project` · eyaltoledano · `Rs` · `noul` · call site [`src/jev.rs`](https://github.com/eyaltoledano/tokencrunch/blob/HEAD/src/jev.rs), read by a model 2026-12-18 · ⚠ `vendor numbers`</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
