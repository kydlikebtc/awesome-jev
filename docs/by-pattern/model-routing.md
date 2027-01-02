# Model routing

<sub>[awesome-jev](../../README.md) · [中文](model-routing.zh-CN.md)</sub>

_Pick which downstream model or tier should handle a request._

Every catalogued example of this decision — 172 of them. The same rows, with caveats, are in [the index](../../README.md#model-routing); [the site](https://kydlikebtc.github.io/awesome-jev/?p=model-routing&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#model-routing): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 2 · call site 159 · wire shape 5 · example only 2 · independent reports 0 · negative results 1 · no file cited 6. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [Cookbook: Structured data extraction cascade](https://docs.typesafe.ai/cookbooks/sde_cascade) <sub>`Official docs` · `Py`</sub>
- [Pattern: Intent routing](https://docs.typesafe.ai/patterns/intent-routing) <sub>`Official docs` · `Py` · `choice`</sub>

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

- **[Cookbook: Structured data extraction cascade](https://docs.typesafe.ai/cookbooks/sde_cascade)** ⭐ — A two-stage mini-then-verify-then-reasoning cascade that reaches most of a big reasoning model's quality at a fraction of the cost.
  <sub>`Official docs` · `Py`</sub>

- **[Pattern: Intent routing](https://docs.typesafe.ai/patterns/intent-routing)** ⭐ — Classify an incoming request and route it to the cheapest adequate handler: deterministic code, a specialist LLM, or a person.
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[@langchain/typesafe](https://github.com/langchain-ai/langchainjs)** — The JavaScript counterpart of the LangChain integration, with the same classifier and middleware shapes.
  <sub>`Integration` · ★10k+ · `TS` · `choice` · `score` · `noul` · call site [`libs/providers/langchain-typesafe/src/classifier.ts`](https://github.com/langchain-ai/langchainjs/blob/HEAD/libs/providers/langchain-typesafe/src/classifier.ts), read by a model 2026-11-19</sub>

- **[AgentScope](https://github.com/agentscope-ai/agentscope)** — Multi-agent framework whose classifier models include Jev: JevClassifierModel sends binary, choice and score questions to System One through TypeSafe's Python SDK, and the ModelRouter middleware asks a classifier one choice per reply to pick the chat model that answers. <sub>(written by a model)</sub>
  <sub>`Project` · ★10k+ · agentscope-ai · `Py` · `choice` · `noul` · `score` · call site [`src/agentscope/classifier/_jev/_model.py`](https://github.com/agentscope-ai/agentscope/blob/HEAD/src/agentscope/classifier/_jev/_model.py), read by a model 2026-11-12</sub>

- **[claude-code-templates: three Jev plugins](https://github.com/davila7/claude-code-templates)** — Three independently installable Claude Code plugins — guardrails, model router and skill suggestion — each with its own hooks and tests.
  <sub>`Plugin` · ★10k+ · `Py` · `TS` · `choice` · `score` · `noul` · call site [`scripts/jev-spike.mjs`](https://github.com/davila7/claude-code-templates/blob/HEAD/scripts/jev-spike.mjs), read 2026-09-22</sub>

- **[Hindsight](https://github.com/hindsightai/hindsight)** — Agent memory server that can hand two jobs to a decision model: re-ranking a recall pool with one Noul per candidate, optionally dropping unhelpful and duplicate memories, and settling easy consolidation cases with Choice questions before the LLM sees them. <sub>(written by a model)</sub>
  <sub>`Project` · ★10k+ · vectorize-io · `Py` · `noul` · `choice` · call site [`hindsight-api-slim/hindsight_api/engine/decision_model.py`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-api-slim/hindsight_api/engine/decision_model.py), read by a model 2026-11-05</sub>

- **[oh-my-pi](https://github.com/can1357/oh-my-pi)** — ⌥ Coding agent with the IDE wired in
  <sub>`Project` · ★10k+ · can1357 · `TS` · call site [`packages/ai/src/judgment/native.ts`](https://github.com/can1357/oh-my-pi/blob/HEAD/packages/ai/src/judgment/native.ts), read by a model 2026-11-05</sub>

- **[openwork](https://github.com/different-ai/openwork)** — Open-source alternative to Claude Cowork, built on opencode. Its gateway's Auto route asks Jev one Score per Smart Router task and one for the thinking level, then routes the prompt by the answers; without a TypeSafe key it takes the fallback route. <sub>(written by a model)</sub>
  <sub>`Project` · ★10k+ · different-ai · `TS` · `score` · call site [`ee/apps/gateway/src/auto-router/jev.ts`](https://github.com/different-ai/openwork/blob/HEAD/ee/apps/gateway/src/auto-router/jev.ts), read by a model 2026-11-05</sub>

- **[Harness](https://github.com/autonomous-ai/openharness)** — Command center that runs coding agents such as Claude Code and Codex side by side across machines. Its ⌘B router asks Jev 1.13 through OpenRouter's Decisions API, in one request of Choice questions, which session, project and agent a new task goes to. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · autonomous-ai · `TS` · `choice` · call site [`cli/src/lib/jev/jevClient.ts`](https://github.com/autonomous-ai/openharness/blob/HEAD/cli/src/lib/jev/jevClient.ts), read by a model 2026-11-05</sub>

- **[hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills)** — Nine agent skills plus a CLI covering model routing, memory filtering, turn retention, one-of-many skill selection and next-action choice.
  <sub>`Plugin` · ★1k+ · `Py` · `choice` · `score` · `noul` · call site [`jevkit/client.py`](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py), read 2026-09-22 · ⚠ `measured, not adopted`</sub>

- **[agent-router](https://github.com/nidhi-singh02/agent-router)** — CLI that picks the coding agent, model and effort for a task and starts it in Herdr: fixed rules filter by quota and a 40% reserve on shared accounts, Jev ranks the rest and picks the effort, and an unsure pick on a consequential task goes back to you. Cursor, Claude Code, Codex or OpenCode. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · nidhi-singh02 · `TS` · call site [`packages/router/src/semantic/typesafe-client.ts`](https://github.com/nidhi-singh02/agent-router/blob/HEAD/packages/router/src/semantic/typesafe-client.ts), read 2026-09-22</sub>

- **[Astra-Ares](https://github.com/miuuyy/Astra-Ares)** — Runs a patched Codex CLI in which Jev reads bounded task context and, with two choices, picks the reasoning effort for GPT-6's next response and how many responses (1, 2, 5 or 10) it should last; GPT-6 can change effort without breaking the prompt cache. An experimental reference implementation. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · miuuyy · `JS` · call site [`src/jev.mjs`](https://github.com/miuuyy/Astra-Ares/blob/HEAD/src/jev.mjs), read 2026-09-24</sub>

- **[Claude Model Router](https://github.com/alexei-led/claude-router)** — Claude Code mod that picks the model and effort for each turn and each subagent from a classifier's advice. Jev is the default classifier: one choice for the tier and one for the turn's activity, re-asked every few requests. Clef, OpenAI or a local Ollama model can stand in. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · alexei-led · `JS` · `choice` · call site [`lib/classifier-apis.mjs`](https://github.com/alexei-led/claude-router/blob/HEAD/lib/classifier-apis.mjs), read by a model 2026-10-31</sub>

- **[Claude x Jev](https://github.com/charlesdove977/claude-x-jev)** — Claude Code skill and commands in which Jev, through OpenRouter, sorts and Claude writes: classify, check or score batches, send only unsure items to Claude, verify Claude's drafts, and gate tool calls with a PreToolUse hook that asks whether a call can be undone and whether it serves the task. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · charlesdove977 · `Py` · `choice` · `noul` · `score` · call site [`skill/scripts/jev.py`](https://github.com/charlesdove977/claude-x-jev/blob/HEAD/skill/scripts/jev.py), read by a model 2026-10-30 · ⚠ `marketing`</sub>

- **[decision-cascade](https://github.com/slavabars/decision-cascade)** — Local decision engine in the spirit of Jev: trained decision heads answer noul, choice and score questions with calibrated probabilities on your own hardware, and only uncertain questions escalate to a remote model. Its server answers POST /v1/systemone in Jev's request shape. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · slavabars · `Py` · `noul` · `choice` · `score` · cited file [`api/server/main.py`](https://github.com/slavabars/decision-cascade/blob/HEAD/api/server/main.py), read by a model 2026-11-12 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[distill](https://github.com/samuelfaj/distill)** — Coding-agent harness and TUI for Grok and Codex subscriptions and any OpenAI-compatible model, built to spend fewer tokens. When a model tier's effort is left on auto, the default, Jev picks the reasoning effort for every call; the client reaches Jev through OpenRouter by default. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · samuelfaj · `Rs` · call site [`crates/codegen/distill-workspace/src/jev/client.rs`](https://github.com/samuelfaj/distill/blob/HEAD/crates/codegen/distill-workspace/src/jev/client.rs), read 2026-09-22</sub>

- **[Herdr-Jev](https://github.com/flaviomartil/herdr-jev)** — Plugin for Herdr and AI-Harness that routes coding-agent turns: Jev scores each task's difficulty and scope, picks its intent and the tool or skill to use, and other questions gate diffs and read agent panes, before work goes to a worker model with independent review. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · flaviomartil · `TS` · `score` · `choice` · `noul` · call site [`src/routing/questions.ts`](https://github.com/flaviomartil/herdr-jev/blob/HEAD/src/routing/questions.ts), read by a model 2026-11-28</sub>

- **[HiRoute](https://github.com/higress-group/HiRoute)** — Desktop router for Codex, Claude Code and other agents that sends routine turns to economical models and complex work to your primary model: a decision model such as Jev scores how simple each turn is and its category, and a trust level sets the bar a new model must clear. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · higress-group · `Rs` · `TS` · `Py` · `score` · `choice` · call site [`decision-extensions/extensions/jev-decider/jev_decider/settings.py`](https://github.com/higress-group/HiRoute/blob/HEAD/decision-extensions/extensions/jev-decider/jev_decider/settings.py), read by a model 2026-12-25 · ⚠ `vendor numbers`</sub>

- **[jev-codex-router](https://github.com/0xNatoshi/jev-codex-router)** — Judges how hard a coding turn is, then picks the model tier, reasoning depth and speed mode to match.
  <sub>`Plugin` · ★100+ · `JS` · `choice` · `score` · call site [`server/jev_server.py`](https://github.com/0xNatoshi/jev-codex-router/blob/HEAD/server/jev_server.py), read 2026-09-22 · ⚠ `archived`</sub>

- **[jev-eval-agent](https://github.com/vinilana/jev-eval-agent)** — An agent that routes evaluation work through typed decisions.
  <sub>`Project` · ★100+ · vinilana · `TS` · call site [`agent/lib/jev-router.ts`](https://github.com/vinilana/jev-eval-agent/blob/HEAD/agent/lib/jev-router.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-review](https://github.com/devagrawal09/jev-review)** — Pre-screens code review with Jev to surface high-risk changes for a more expensive model or a person, with a local dashboard.
  <sub>`Project` · ★100+ · `TS` · `choice` · `score` · `noul` · call site [`src/review/codebase-judgments.ts`](https://github.com/devagrawal09/jev-review/blob/HEAD/src/review/codebase-judgments.ts), read 2026-09-22</sub>

- **[jev-router](https://github.com/gargpratyush/jev-router)** — Per-turn model routing for Claude Code and OpenAI Codex: on each fresh user turn Jev chooses the model tier from the models the account has and scores task complexity, reasoning and tool complexity, and the launcher runs the real CLI on the chosen model, keeping its login, tools and sessions. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · gargpratyush · `JS` · `choice` · `score` · call site [`src/router.mjs`](https://github.com/gargpratyush/jev-router/blob/HEAD/src/router.mjs), read by a model 2026-12-03</sub>

- **[jevrouter](https://github.com/BillionsBobby/JevRouter)** — A router for models, tools and subagents.
  <sub>`Project` · ★100+ · billionsbobby · `TS` · call site [`functions/api/jev.js`](https://github.com/BillionsBobby/JevRouter/blob/HEAD/functions/api/jev.js), read 2026-09-22</sub>

- **[Keel](https://github.com/codejunkie99/keel)** — macOS coding workspace in Rust for Claude Code, Codex and other coding agents. For a fresh task, an opt-in Jev selector asks one `choice` over the installed provider/model routes plus `escalate`, and a `noul` per route (does it directly help?); the host validates the pick or falls back. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · codejunkie99 · `Rs` · `choice` · `noul` · call site [`crates/jev-core/src/lib.rs`](https://github.com/codejunkie99/keel/blob/HEAD/crates/jev-core/src/lib.rs), read by a model 2026-10-29</sub>

- **[Yielded Agent](https://github.com/yielded-dev/agent)** — TypeScript runtime for durable agent threads on Effect and Effect AI. Its AutoModel picks a model profile when a thread is created, asking a decision model through Decision.classify which of the application's described models fits, and keeps that choice for later runs; the docs example uses Jev. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · yielded-dev · `TS` · `choice` · cited file [`docs/snippets/travel-planner/auto-model.ts`](https://github.com/yielded-dev/agent/blob/HEAD/docs/snippets/travel-planner/auto-model.ts), read by a model 2026-11-05</sub>

- **[AI 海龟汤 (AI Turtle Soup)](https://github.com/zerotang05/situation-puzzle)** — Lateral-thinking puzzle game hosted by Jev: each player question gets a choice of Yes, No or Irrelevant, a written solution is ruled Solved, Close or Not yet, and submitted puzzles are reviewed before the public library. A verdict below the confidence threshold goes to a MiniMax model. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · zerotang05 · `TS` · `choice` · call site [`packages/jev/src/config.ts`](https://github.com/zerotang05/situation-puzzle/blob/HEAD/packages/jev/src/config.ts), read by a model 2026-11-12</sub>

- **[Codex Jev Router](https://github.com/suenot/codex-jev-router)** — Uses Jev Choice and Noul judgments on short task summaries to select a Codex subagent model and reasoning effort with a Sol fallback.
  <sub>`Project` · ★10+ · suenot · `JS` · `choice` · `noul` · call site [`src/router.mjs`](https://github.com/suenot/codex-jev-router/blob/HEAD/src/router.mjs), read 2026-09-24 · ⚠ `AI-written` `self-submitted`</sub>

- **[Codex Sift](https://github.com/romanmeclazcke/codex-sift)** — Model router for the OpenAI Codex CLI: on each user turn Jev says what kind of turn it is, how hard it is, and whether it needs diagnosis, planning, many files or sensitive areas such as auth or payments; a YAML policy turns those answers into a cheap, middle or strong model lane. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · romanmeclazcke · `TS` · `choice` · `score` · `noul` · call site [`src/jev.ts`](https://github.com/romanmeclazcke/codex-sift/blob/HEAD/src/jev.ts), read by a model 2026-11-28 · ⚠ `vendor numbers`</sub>

- **[dsh-jev-plugin](https://github.com/jackie-cqz/dsh-jev-plugin)** — DeepSeek Harness plugin that gives agents Jev's noul, choice and score as tools, and can also use Jev as a pre-execution risk gate (a score over risk levels that denies a tool call, asks for approval or lets it run), a review of tool results and a model router. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · jackie-cqz · `TS` · `noul` · `choice` · `score` · call site [`src/client.ts`](https://github.com/jackie-cqz/dsh-jev-plugin/blob/HEAD/src/client.ts), read by a model 2026-11-08</sub>

- **[Hermes Switchyard](https://github.com/bgrablin/hermes-switchyard)** — Hermes Agent plugin that hands a session's small decisions to Jev and acts on the answers within limits you set: the reasoning effort each turn needs, which skill to load, which control to click in computer use, and re-ranking past-session search, with a local receipt of each. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · bgrablin · `Py` · `choice` · `noul` · `score` · call site [`hermes_switchyard/client.py`](https://github.com/bgrablin/hermes-switchyard/blob/HEAD/hermes_switchyard/client.py), read by a model 2026-11-07</sub>

- **[james_library](https://github.com/topherchris420/james_library)** — R.A.I.N. Lab is an experimental scientific-agent architecture that separates fast local judgment, independent probabilistic evaluation, multi-agent deliberation, evidence, and authorization into distinct computational layers.🐙(Predates Karpathy's AutoResearch) <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · topherchris420 · `Rs` · call site [`james_library/judgment/typesafe.py`](https://github.com/topherchris420/james_library/blob/HEAD/james_library/judgment/typesafe.py), read 2026-09-24 · ⚠ `archived`</sub>

- **[Jev Agent auto Orchestration (JAO)](https://github.com/ysu7120-lab/Jev-Agent-auto-orchestration)** — Claude Code plugin that asks Jev about each prompt before sending it, deciding where, by whom, with which model and how deeply it is handled: light turns go to a small model, ordinary edits to a mid model, and hard questions stay with the model you chose, in a separate session. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · ysu7120-lab · `TS` · `noul` · `choice` · `score` · call site [`plugins/jao-orchestrator/hooks/jev.ts`](https://github.com/ysu7120-lab/Jev-Agent-auto-orchestration/blob/HEAD/plugins/jao-orchestrator/hooks/jev.ts), read by a model 2026-12-18</sub>

- **[jev-auto-router](https://github.com/miniLV/Jev-Auto-Router)** — Jev Auto Router (Jev Router): experimental per-call GPT model routing for Codex via TypeSafe Jev and a local Responses proxy, with independent task verification. <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · ★10+ · minilv · `TS` · call site [`src/codex-router/jev.ts`](https://github.com/miniLV/Jev-Auto-Router/blob/HEAD/src/codex-router/jev.ts), read by a model 2026-11-05</sub>

- **[jev-blindspot](https://github.com/jsk4581/jev-blindspot)** — A side-panel assistant that finds the blind spots in your prompts. For Claude Code and Codex CLI. <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · ★10+ · jsk4581 · `TS` · call site [`scripts/gate-tune.mjs`](https://github.com/jsk4581/jev-blindspot/blob/HEAD/scripts/gate-tune.mjs), read 2026-09-24</sub>

- **[jev-demo](https://github.com/soyjorgepilo/jev-demo)** — Three Spanish-language demos of one pattern, Jev decides and code acts: Jira ticket triage that applies, marks for review or escalates; a pre-flight pass that flags functions before Claude explains only those; and a PR router sending each pull request to rules, Haiku or Sonnet. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · soyjorgepilo · `TS` · `choice` · `noul` · `score` · call site [`shared/jev.ts`](https://github.com/soyjorgepilo/jev-demo/blob/HEAD/shared/jev.ts), read by a model 2026-11-04 · ⚠ `one commit` `no licence` `3rd-party key`</sub>

- **[jev-effort-router](https://github.com/AlphaPerseii3000/jev-effort-router)** — Hermes Agent plugin that asks Jev on every turn for two choices, which model slot and which reasoning effort fit the task, then rewrites the request; a confidence guard degrades weak answers and every route or skip is recorded. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · AlphaPerseii3000 · `Py` · `choice` · call site [`client.py`](https://github.com/AlphaPerseii3000/jev-effort-router/blob/HEAD/client.py), read by a model 2026-11-13</sub>

- **[jev-engineering](https://github.com/eugeniughelbur/jev-engineering)** — Claude Code PreToolUse gate: regex hard rules and a read-only allowlist first, then one Noul and one Choice decide allow, ask or deny, so clearly safe commands skip the permission prompt. Codex, Cursor and OpenCode adapters, plus a review-router GitHub Action.
  <sub>`Plugin` · ★10+ · eugeniughelbur · `Py` · `noul` · `choice` · call site [`jev_gate.py`](https://github.com/eugeniughelbur/jev-engineering/blob/HEAD/jev_gate.py), read 2026-09-28 · ⚠ `self-submitted`</sub>

- **[jev-for-all](https://github.com/emirbartu/jev-for-all)** — Connects Jev to OpenCode, Claude Code, Hermes and pi through one shared decision contract: Jev picks the model tier from the first prompt, which skill to load and which tools a step needs, and can start a lean session without skills or MCP servers. It does nothing when Jev is slow or unsure. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · emirbartu · `TS` · `choice` · `noul` · call site [`src/jev.ts`](https://github.com/emirbartu/jev-for-all/blob/HEAD/src/jev.ts), read by a model 2026-11-02</sub>

- **[jev-kit](https://github.com/jonathanavis96/jev-kit)** — Claude Code kit: a PreToolUse guard where a free pre-filter passes about 93% of tool calls and Jev judges the rest (allow, warn, rewrite or block; fails open), sub-agent sizing, and Jev wired into file search, browsing and review. The author reports 9/9 browser runs at 0.0008 USD of Claude spend. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · jonathanavis96 · `Py` · `choice` · `noul` · call site [`vendor/jev-ultrafast/jev_ultrafast/model.py`](https://github.com/jonathanavis96/jev-kit/blob/HEAD/vendor/jev-ultrafast/jev_ultrafast/model.py), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[jev-mcp](https://github.com/burnigtm/jev-mcp)** — MCP server that puts TypeSafe Jev on the coding loop in Cursor, Codex, and any MCP client <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · burnigtm · `TS` · call site [`src/typesafe.ts`](https://github.com/burnigtm/jev-mcp/blob/HEAD/src/typesafe.ts), read 2026-09-24</sub>

- **[jev-opus](https://github.com/WXK-AI/jev-opus)** — Runs Claude Code on Opus 5.5 with Jev re-picking the effort level when a prompt arrives and after every tool batch (up after a failing test, back down once it passes), sent as per-message effort statements so the prompt cache survives. Works as a local gateway or a headless driver. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · wxk-ai · `TS` · call site [`dist/config.js`](https://github.com/WXK-AI/jev-opus/blob/HEAD/dist/config.js), read by a model 2026-10-24</sub>

- **[jev-pilot](https://github.com/akramovic1/jev-pilot)** — Claude Code plugin that asks Jev about each prompt before the turn: which reasoning effort it needs, which model and effort a subagent should get, whether to work directly, delegate or run in parallel, and which one skill applies. It raises effort once when tool calls keep failing. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · akramovic1 · `TS` · `choice` · `noul` · call site [`hooks/model-router.policy.ts`](https://github.com/akramovic1/jev-pilot/blob/HEAD/hooks/model-router.policy.ts), read by a model 2026-11-04</sub>

- **[jev-router](https://github.com/prismhq/jev-router)** — Open-source LLM router that uses TypeSafe's Jev to pick a model, on top of LiteLLM <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · prismhq · `Py` · call site [`jev_router/deciders.py`](https://github.com/prismhq/jev-router/blob/HEAD/jev_router/deciders.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-router](https://github.com/hyspacex/jev-router)** — Self-hosted model router for coding agents and OpenAI-compatible clients. When a task starts it asks Jev, in one call, the task type (choice), its difficulty (score) and whether a wrong answer would do harm or needs faithfulness (nouls); YAML rules then pick the session's model and effort. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · hyspacex · `Py` · `choice` · `score` · `noul` · call site [`src/jev_router/deciders/jev.py`](https://github.com/hyspacex/jev-router/blob/HEAD/src/jev_router/deciders/jev.py), read by a model 2026-11-13</sub>

- **[jev-router](https://github.com/rajdhakad9826/jev-router)** — LLM router that picks the cheapest model capable of handling a query, using TypeSafe's Jev for fast classification instead of an LLM call. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · rajdhakad9826 · `TS` · call site [`src/jev/classifier.ts`](https://github.com/rajdhakad9826/jev-router/blob/HEAD/src/jev/classifier.ts), read 2026-09-24</sub>

- **[jev-router (dirien)](https://github.com/dirien/jev-router)** — Local pass-through proxy for Claude Code and the Codex CLI: on each message a person writes, Jev picks the model tier the work needs (a Choice), with optional yes/no guards for risky operations and routing claims; within a session it only moves up, to protect the prompt cache. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · dirien · `JS` · `choice` · `noul` · call site [`src/jev.mjs`](https://github.com/dirien/jev-router/blob/HEAD/src/jev.mjs), read by a model 2026-11-02</sub>

- **[jev-router (dominicrico)](https://github.com/dominicrico/jev-router)** — Claude Code plugin that sends each prompt, step and subagent to the cheapest Claude model that can do the job (Haiku, Sonnet, Opus or Fable) and caps reasoning effort: Jev picks the model and effort as a Choice, and a live band above the prompt shows every pick. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · dominicrico · `TS` · `choice` · call site [`hooks/register.tsx`](https://github.com/dominicrico/jev-router/blob/HEAD/hooks/register.tsx), read by a model 2026-11-02</sub>

- **[jev-router (effort edition)](https://github.com/globalmpc/jev-router-effort)** — Local proxy that routes each coding-CLI turn (Claude Code, Codex, Antigravity, GLM) to the cheapest sufficient model and reasoning effort: it sends Jev the prompt, task context and available models, and Jev picks the model and effort and scores the task's complexity; failure keeps the current model. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · globalmpc · `JS` · `choice` · `score` · call site [`src/router.mjs`](https://github.com/globalmpc/jev-router-effort/blob/HEAD/src/router.mjs), read by a model 2026-11-27</sub>

- **[jev-use](https://github.com/shitianfang/jev-use)** — An agent plugin that hands steps needing no text output to Jev instead of the main model.
  <sub>`Plugin` · ★10+ · shitianfang · `JS` · call site [`src/backends/typesafe.ts`](https://github.com/shitianfang/jev-use/blob/HEAD/src/backends/typesafe.ts), read 2026-09-22</sub>

- **[JevAgentHarness](https://github.com/JevAgentHarness/JevAgentHarness)** — Local OpenAI-compatible proxy for coding agents: before each step it asks Jev whether the agent's next step is routine or hard and sends it to a cheap or strong model, and optional decision points predict the tool, accept a finish, flag a stuck agent or give risky commands a second look. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · JevAgentHarness · `Py` · `choice` · call site [`src/jevagentharness/decision.py`](https://github.com/JevAgentHarness/JevAgentHarness/blob/HEAD/src/jevagentharness/decision.py), read by a model 2026-11-27 · ⚠ `vendor numbers`</sub>

- **[JevDo](https://github.com/yinhong-zhou/jevdo)** — Loop for DeepSeek Harness (DSH) in which Jev decides each step: run a saved, validated Action (a command or script bound to a project), call the main model, ask for clarification or finish. The main model handles new problems and saves reusable Actions for later sessions. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · yinhong-zhou · `TS` · `choice` · call site [`src/decision.ts`](https://github.com/yinhong-zhou/jevdo/blob/HEAD/src/decision.ts), read by a model 2026-11-01</sub>

- **[Jevia](https://github.com/assistant-ui/jevia)** — Local-first model router for coding harnesses (Claude Code, Codex, OpenCode, Gemini CLI, Cursor Agent): for each task Jev chooses a capability tier, informed by your safety policy and recorded outcomes of earlier routes, and the tier maps to whichever models the harness offers. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · assistant-ui · `Rs` · `choice` · call site [`crates/jevia-core/src/jev.rs`](https://github.com/assistant-ui/jevia/blob/HEAD/crates/jevia-core/src/jev.rs), read by a model 2026-11-07</sub>

- **[jevonian](https://github.com/xinyao27/jevonian)** — A local endpoint between a coding agent and its providers that routes each turn to the most cost-effective capable model, manages quota and cache, and logs every routing decision to a local ledger.
  <sub>`Project` · ★10+ · xinyao27 · `Go` · `TS` · call site [`internal/brain/client.go`](https://github.com/xinyao27/jevonian/blob/HEAD/internal/brain/client.go), read by a model 2026-11-05</sub>

- **[Jevstiller](https://github.com/tomerglick57/Jevstiller)** — Proxy in front of a repeated Jev classification call: it forwards to Jev at first, trains a small local model on Jev's own answers and probabilities, and answers locally once it agrees with Jev on held-out traffic. The author reports 61.7% of Banking77 answered locally at 99.4% agreement. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · tomerglick57 · `Py` · `choice` · `noul` · call site [`jevstiller/teachers/jev.py`](https://github.com/tomerglick57/Jevstiller/blob/HEAD/jevstiller/teachers/jev.py), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[NetworkChuck's Jev guide](https://github.com/thenetworkchuck/jev-guide)** — Companion guide to NetworkChuck's Jev video, in five chapters from the Playground to code: curl calls with noul, choice and score questions, TypeSafe's skill for a coding agent, and a Bun model router where one choice question picks a small, medium or large model for each prompt. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · thenetworkchuck · `TS` · `choice` · call site [`examples/router/router.ts`](https://github.com/thenetworkchuck/jev-guide/blob/HEAD/examples/router/router.ts), read by a model 2026-11-06</sub>

- **[omo-jev-plugin](https://github.com/brianhong-dev/omo-jev-plugin)** — Plugin for the OmO and senpi coding agents that asks Jev which loaded skill and next tool fit the task, whether recent results repeat a failure and whether the work looks complete; in act mode also which model and thinking level to use and whether to block a tool call. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · brianhong-dev · `TS` · `noul` · `choice` · `score` · call site [`src/decision.ts`](https://github.com/brianhong-dev/omo-jev-plugin/blob/HEAD/src/decision.ts), read by a model 2026-11-01</sub>

- **[OpenCode plugin for decision models](https://github.com/atvari-eu/opencode-decisions)** — OpenCode plugin where Jev screens tool results for junk and prompt injection, vets permission requests, picks the model and reasoning effort for each turn, keeps or drops tool calls during compaction, checks whether the agent stopped early and searches code by meaning. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · atvari-eu · `TS` · `noul` · `choice` · `score` · call site [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts), read by a model 2026-11-20</sub>

- **[optim-jev](https://github.com/Oqura-ai/optim-jev)** — Claude Code plugin (Codex too) with three Jev tools: jev-compacter asks which stale tool calls and outputs can be dropped when context is compacted, jev-router picks a model and effort for each subagent, and jev-skills sends a short relevant skill list per prompt instead of the whole catalog. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · Oqura-ai · `Py` · `noul` · call site [`src/optim_jev/tools/jev_compacter/jev.py`](https://github.com/Oqura-ai/optim-jev/blob/HEAD/src/optim_jev/tools/jev_compacter/jev.py), read by a model 2026-10-30</sub>

- **[Pi Jev Router (win4r)](https://github.com/win4r/pi-jev-router)** — Task-boundary model router for the Pi coding agent: at a new task Jev chooses the minimum capability tier and answers yes/no questions on whether the context is sufficient and what the consequences are, and code picks among the user's configured models; "continue" keeps the current task's model. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · win4r · `TS` · `choice` · `noul` · call site [`src/classifier.ts`](https://github.com/win4r/pi-jev-router/blob/HEAD/src/classifier.ts), read by a model 2026-11-27</sub>

- **[pi-jev](https://github.com/iefnaf/pi-jev)** — Pi extension suite powered by Jev: selective context compaction and model routing <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · iefnaf · `TS` · call site [`src/vendor/fast-jev-compaction/request.ts`](https://github.com/iefnaf/pi-jev/blob/HEAD/src/vendor/fast-jev-compaction/request.ts), read 2026-09-24</sub>

- **[pi-jev-model-router](https://github.com/da-vinci-noob/pi-jev-model-router)** — Extension for the pi coding agent that picks the model for each request: Jev names the kind of work, scores its complexity and the capability it deserves, and says whether it needs deep reasoning, while code composes those into a tier and weighs it against the spend caps and the budget used so far. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · da-vinci-noob · `TS` · `choice` · `noul` · `score` · call site [`extensions/pi-jev-model-router/jev.ts`](https://github.com/da-vinci-noob/pi-jev-model-router/blob/HEAD/extensions/pi-jev-model-router/jev.ts), read by a model 2026-11-04</sub>

- **[pi-jev-router](https://github.com/mejiasd3v/pi-jev-router)** — Automatic model routing for Pi using TypeSafe's Jev through Vercel AI Gateway <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · mejiasd3v · `JS` · call site [`index.ts`](https://github.com/mejiasd3v/pi-jev-router/blob/HEAD/index.ts), read 2026-09-22</sub>

- **[pi-jewter](https://github.com/bobuk/pi-jewter)** — Pi extension that picks a model for each agent step: with jewter/auto selected, before each step it asks Jev what kind of task it is and how much capability it needs, then chooses one of your configured models and a thinking level. It also offers optional context compaction. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · bobuk · `TS` · `choice` · `score` · call site [`src/jev/types.ts`](https://github.com/bobuk/pi-jewter/blob/HEAD/src/jev/types.ts), read by a model 2026-12-11</sub>

- **[pi-model-router](https://github.com/alexei-led/pi-model-router)** — Model router for the Pi coding agent that can ask a classifier registered in Pi, Jev 1.16 in its reference config, at most four choices in one request: whether the request starts a new task, which configured route fits the work underway, the task's goal and its phase. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · alexei-led · `TS` · `choice` · cited file [`docs/examples/classifier-catalog.ts`](https://github.com/alexei-led/pi-model-router/blob/HEAD/docs/examples/classifier-catalog.ts), read by a model 2026-11-19</sub>

- **[pi-shift-router](https://github.com/green-dalii/pi-shift-router)** — Extension for the pi coding agent that routes each turn between a fast and a smart model tier, with failover on rate limits and exhausted quotas. Its judge can be a decision model such as Jev: one choice picks the tier and one noul decides whether to hand the task to subagents. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · green-dalii · `TS` · `choice` · `noul` · call site [`src/judge.ts`](https://github.com/green-dalii/pi-shift-router/blob/HEAD/src/judge.ts), read by a model 2026-11-03</sub>

- **[slo-router](https://github.com/zeeshan8281/slo-router)** — SLO-aware LLM inference router with Jev decisions, live queue metrics, counterfactual evaluation, and reproducible latency/cost benchmarks <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · zeeshan8281 · `Py` · call site [`slo_router/core.py`](https://github.com/zeeshan8281/slo-router/blob/HEAD/slo_router/core.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[stuntd](https://github.com/bladedevoff/stuntd)** — Local proxy that learns your app's typed LLM decisions and answers them with a Laya head. Jev and OpenAI compatible. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · bladedevoff · `Py` · call site [`stuntd/jev/answer.py`](https://github.com/bladedevoff/stuntd/blob/HEAD/stuntd/jev/answer.py), read 2026-09-24</sub>

- **[switchboard](https://github.com/ruban-24/switchboard)** — An open-source, model-agnostic decision router for Claude Code and Codex. <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · ★10+ · ruban-24 · `TS` · call site [`src/jev.ts`](https://github.com/ruban-24/switchboard/blob/HEAD/src/jev.ts), read 2026-09-22 · ⚠ `archived`</sub>

- **[understudy](https://github.com/Endgame-Labs/understudy)** — CPU-only drop-in proxy for System One models: it forwards each /v1/systemone request to a lead model such as Jev, trains small CPU models on the lead's answers per question, serves a question from its student once it nears parity, and keeps auditing the student against the lead. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Endgame-Labs · `Rs` · `choice` · `noul` · `score` · call site [`src/serve.rs`](https://github.com/Endgame-Labs/understudy/blob/HEAD/src/serve.rs), read by a model 2026-11-13</sub>

- **[00.Decision_Router](https://github.com/gary3207/00.decision_router)** — Router that picks a model and reasoning effort from the models the user allows: once per main turn Jev judges the work's category, difficulty and importance, and code chooses the model and effort from A/B results, scores, cost and quota. <sub>(written by a model)</sub>
  <sub>`Plugin` · gary3207 · `Py` · `choice` · `score` · `noul` · call site [`source/decision-router/decision.py`](https://github.com/gary3207/00.decision_router/blob/HEAD/source/decision-router/decision.py), read by a model 2027-01-02</sub>

- **[auto-mode-for-paseo](https://github.com/obetomuniz/auto-mode-for-paseo)** — A Paseo provider that uses TypeSafe Jev to route each Codex turn.
  <sub>`Plugin` · obetomuniz · `TS` · call site [`server/jev.ts`](https://github.com/obetomuniz/auto-mode-for-paseo/blob/HEAD/server/jev.ts), read 2026-09-22</sub>

- **[Building a Harness with Jev](https://www.langchain.com/blog/building-a-harness-with-jev)** — LangChain's explainer and integration walkthrough: the three question types, plus model routing and gating risky tool calls before they run.
  <sub>`Article` · Sydney Runkle, Hunter Lovell · `Py` · ⚠ `vendor numbers`</sub>

- **[claude-jev-router](https://github.com/sutan13/claude-jev-router)** — Claude Code plugin that sends each prompt you type to Jev with three questions: the cheapest Claude tier that can handle it, the thinking effort it needs, and whether it continues the previous request; a risk tolerance picks the tier, and a cache guard avoids costly mid-chat model switches. <sub>(written by a model)</sub>
  <sub>`Plugin` · sutan13 · `TS` · `choice` · `score` · `noul` · call site [`hooks/router.ts`](https://github.com/sutan13/claude-jev-router/blob/HEAD/hooks/router.ts), read by a model 2026-12-26</sub>

- **[ClauJev](https://github.com/civalski/claujev)** — Claude Code plugin in which Jev checks Claude's work before the reply reaches you: scores and nouls compare the turn's real git diff with what Claude says it did and send it back when the work looks unfinished; Jev also scores each request to suggest an effort level and routes subagents. <sub>(written by a model)</sub>
  <sub>`Plugin` · civalski · `JS` · `choice` · `score` · `noul` · call site [`plugins/claujev/hooks/claujev.mjs`](https://github.com/civalski/claujev/blob/HEAD/plugins/claujev/hooks/claujev.mjs), read by a model 2026-11-10</sub>

- **[codex-jev-router](https://github.com/tiandee/codex-jev-router)** — Wrapper for the Codex CLI that runs a local proxy and, on each fresh turn, asks Jev a choice of Codex model and scores for task complexity, reasoning required and tool complexity, then sets the model and reasoning effort; without Jev, Codex keeps its current settings. <sub>(written by a model)</sub>
  <sub>`Plugin` · tiandee · `JS` · `choice` · `score` · call site [`src/jev-client.mjs`](https://github.com/tiandee/codex-jev-router/blob/HEAD/src/jev-client.mjs), read by a model 2026-11-10</sub>

- **[codex-router](https://github.com/alexei-led/codex-router)** — Wrapper for Codex CLI that picks the model and reasoning effort for each turn: Jev classifies the prompt, a task-goal anchor and recent dialogue with a route choice, a continuation noul and activity and phase choices, and the router weighs that with cache state and tool results before it switches. <sub>(written by a model)</sub>
  <sub>`Plugin` · alexei-led · `Go` · `choice` · `noul` · call site [`internal/classifier/systemone.go`](https://github.com/alexei-led/codex-router/blob/HEAD/internal/classifier/systemone.go), read by a model 2026-11-25</sub>

- **[Coding Router Jev](https://github.com/guanghuang/coding-router-jev)** — Wrappers for the Codex and Claude Code CLIs and a Pi extension that send each user turn to Jev, which scores task complexity, reasoning and tool needs and chooses a model tier, a reasoning effort and a sensitivity level; the wrapper then starts the agent with that model. <sub>(written by a model)</sub>
  <sub>`Plugin` · guanghuang · `TS` · `score` · `choice` · call site [`src/router.ts`](https://github.com/guanghuang/coding-router-jev/blob/HEAD/src/router.ts), read by a model 2026-11-22</sub>

- **[Decision Router](https://github.com/frankievalentine/claude-decision-router)** — Claude Code plugin that picks the Claude model for each message: a decision model rates how hard the prompt is, how much code it involves and whether it touches security, and the answers choose the model so a subscription goes further; Jev on TypeSafe's API is one of four backends. <sub>(written by a model)</sub>
  <sub>`Plugin` · frankievalentine · `TS` · `score` · `choice` · `noul` · call site [`plugin/src/classifier.ts`](https://github.com/frankievalentine/claude-decision-router/blob/HEAD/plugin/src/classifier.ts), read by a model 2026-12-08</sub>

- **[DESIGN:OS Generative UI](https://github.com/jangtrinh/design-os-generative-ui)** — Streaming UI runtime for AI agents that renders live HTML, charts and WebGL widgets. Its composer first asks a local Laya model which widget and layout fit a request (choices) and whether it is about dashboards, landing pages or alerts (nouls), and asks Jev the same when Laya is unsure. <sub>(written by a model)</sub>
  <sub>`Plugin` · jangtrinh · `TS` · `choice` · `noul` · call site [`src/engine/jev-adapter.ts`](https://github.com/jangtrinh/design-os-generative-ui/blob/HEAD/src/engine/jev-adapter.ts), read by a model 2026-11-18</sub>

- **[DOXA](https://github.com/docwilde/doxa)** — Rust terminal workspace for coding agents: at the start of each turn Jev chooses which configured model or agent CLI handles it, from owner-written descriptions, and in agent fleets Jev can also judge each peer message with yes/no questions about scope, authority changes, secrets and human review. <sub>(written by a model)</sub>
  <sub>`Project` · docwilde · `Rs` · `choice` · `noul` · call site [`rust/doxa-router/src/lib.rs`](https://github.com/docwilde/doxa/blob/HEAD/rust/doxa-router/src/lib.rs), read by a model 2026-11-28</sub>

- **[dsh-jev-thinking](https://github.com/kyan001/dsh-jev-thinking)** — DeepSeek Harness plugin that asks Jev one choice question for every message, how much internal reasoning the work needs, and writes the answer into the model request's reasoning effort. <sub>(written by a model)</sub>
  <sub>`Plugin` · kyan001 · `JS` · `choice` · call site [`index.js`](https://github.com/kyan001/dsh-jev-thinking/blob/HEAD/index.js), read by a model 2026-12-21 · ⚠ `archived`</sub>

- **[dsh-plugin-jev-effort-selector](https://github.com/justhalfbit/dsh-plugin-jev-effort-selector)** — A DeepSeek Harness plugin that picks the reasoning level automatically: Jev judges how much thought each message deserves, follow-ups inherit the topic's depth, low confidence rounds up, and any failure falls back silently.
  <sub>`Plugin` · justhalfbit · `JS` · call site [`lib/client.js`](https://github.com/justhalfbit/dsh-plugin-jev-effort-selector/blob/HEAD/lib/client.js), read 2026-09-24</sub>

- **[DuckDB Dual Cognition](https://github.com/prasanthj/duckdb-dual-cognition)** — Native DuckDB extension whose SQL functions ask Jev choices, scores and nouls over every row in batches, including picking a row's foreign key from candidates or answering ambiguous or no_match, and send only rows below a confidence threshold to an OpenAI model for reasoning. <sub>(written by a model)</sub>
  <sub>`Plugin` · prasanthj · `C++` · `choice` · `score` · `noul` · call site [`src/dc_extension.cpp`](https://github.com/prasanthj/duckdb-dual-cognition/blob/HEAD/src/dc_extension.cpp), read by a model 2026-11-11 · ⚠ `3rd-party key`</sub>

- **[effortless-hermes](https://github.com/ivcained/effortless-hermes)** — Hermes agent plugin that picks the reasoning effort for each turn: once per user turn Jev reads the next message and recent context and chooses an effort level, and the request is rewritten before it ships so easy questions run cheap. <sub>(written by a model)</sub>
  <sub>`Plugin` · ivcained · `Py` · `choice` · call site [`judge.py`](https://github.com/ivcained/effortless-hermes/blob/HEAD/judge.py), read by a model 2027-01-01</sub>

- **[Frontier Orchestration](https://github.com/bebecap/frontier-orchestration)** — Agent skill that routes high-stakes work across Claude, Codex and Gemini: a System One model picks the model for each task and gates the pick as act, escalate or reject with a review tier and effort level, and a model from another vendor reviews the result. <sub>(written by a model)</sub>
  <sub>`Plugin` · bebecap · `Py` · `choice` · `noul` · `score` · call site [`skills/frontier-orchestration/scripts/fo_config.py`](https://github.com/bebecap/frontier-orchestration/blob/HEAD/skills/frontier-orchestration/scripts/fo_config.py), read by a model 2026-12-13</sub>

- **[Hermes Adaptive Effort](https://github.com/atostivint/hermes-adaptive-effort)** — Hermes agent plugin that sets the reasoning effort of each outgoing model request: a separate decision model, Jev by default, scores how much effort the task needs before the first reply, and the plugin writes that level into the request while the conversation model still answers. <sub>(written by a model)</sub>
  <sub>`Plugin` · atostivint · `Py` · `score` · `choice` · `noul` · call site [`jev_client.py`](https://github.com/atostivint/hermes-adaptive-effort/blob/HEAD/jev_client.py), read by a model 2026-11-29</sub>

- **[hermes-jev-router](https://github.com/ussyverse/hermes-jev-router)** — Experimental Hermes plugin: Jev-assisted model routing plans with budget and capability constraints. API access pending. <sub>(upstream description)</sub>
  <sub>`Plugin` · ussyverse · `Py` · call site [`jev.py`](https://github.com/ussyverse/hermes-jev-router/blob/HEAD/jev.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[Hiep Paseo plugins](https://github.com/hieppp/hiep-paseo-plugin)** — Plugins for the Paseo agent app, three of them on Jev: a permission gate that asks a noul on whether a shell command is read-only and a choice to allow, deny or escalate it to you, an orchestrator that routes delegated tasks to a model and effort, and an MCP evaluation tool. <sub>(written by a model)</sub>
  <sub>`Plugin` · hieppp · `TS` · `noul` · `choice` · call site [`plugins/jev-permission-gate/server/jev-worker.ts`](https://github.com/hieppp/hiep-paseo-plugin/blob/HEAD/plugins/jev-permission-gate/server/jev-worker.ts), read by a model 2026-11-10 · ⚠ `no licence`</sub>

- **[honest-jev](https://github.com/bitskc/honest-jev)** — Guard hooks and skills for coding agents: local rules block dangerous commands with no model call, and an optional self-hosted MCP toolbox asks Jev to judge commands, pick a model tier for a task and check whether claims of finished, tested work are backed by evidence. <sub>(written by a model)</sub>
  <sub>`Plugin` · bitskc · `JS` · `noul` · `choice` · `score` · call site [`server/src/kit/jev.mjs`](https://github.com/bitskc/honest-jev/blob/HEAD/server/src/kit/jev.mjs), read by a model 2026-12-07</sub>

- **[janus](https://github.com/FirasSX914/Janus)** — Measure when to use Jev and other models on your data, then route accordingly. <sub>(upstream description)</sub>
  <sub>`Project` · firassx914 · `Py` · call site [`experiments/run_jev.py`](https://github.com/FirasSX914/Janus/blob/HEAD/experiments/run_jev.py), read 2026-09-22</sub>

- **[jcm-router](https://github.com/adarshmishra07/jcm-router)** — Local proxy that picks the Claude model and effort per message using TypeSafe Jev. Routes subagents, leaves your cached main chat alone. <sub>(upstream description)</sub>
  <sub>`Project` · adarshmishra07 · `TS` · call site [`src/jev.ts`](https://github.com/adarshmishra07/jcm-router/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[Jeffort](https://github.com/andrewstephenson-v1/jeffort)** — Claude Code mod that sets Claude's effort level for each turn: Jev scores the prompt on reasoning depth, scope, stakes and ambiguity, with a noul on whether it only says to carry on with the previous request, and Jeffort maps the scores to an effort level, leaving the model unchanged. <sub>(written by a model)</sub>
  <sub>`Plugin` · andrewstephenson-v1 · `TS` · `score` · `noul` · call site [`hooks/register.tsx`](https://github.com/andrewstephenson-v1/jeffort/blob/HEAD/hooks/register.tsx), read by a model 2026-11-21</sub>

- **[jeffort (vntrungld)](https://github.com/vntrungld/jeffort)** — Claude Code mod that asks Jev how much effort each typed prompt needs, with yes/no signals and an effort score, then sends every request of that turn at that effort without changing the model; a choice on each subagent's kind of work routes its model. <sub>(written by a model)</sub>
  <sub>`Plugin` · vntrungld · `TS` · `noul` · `score` · `choice` · call site [`hooks/lib/questions.ts`](https://github.com/vntrungld/jeffort/blob/HEAD/hooks/lib/questions.ts), read by a model 2026-12-01 · ⚠ `vendor numbers`</sub>

- **[jev (Claude Code plugin, zachshallbetter)](https://github.com/zachshallbetter/claude-jev)** — Claude Code plugin that sorts, triages, flags or scores piles of text with Jev using presets or your own questions, calibrates thresholds on labelled examples, and optionally sizes each prompt to suggest a model and auto-approves Bash commands Jev is sure are routine. <sub>(written by a model)</sub>
  <sub>`Plugin` · zachshallbetter · `Py` · `choice` · `noul` · `score` · call site [`skills/jev/scripts/jev.py`](https://github.com/zachshallbetter/claude-jev/blob/HEAD/skills/jev/scripts/jev.py), read by a model 2026-12-16</sub>

- **[Jev Advisor (orca-jev-advisor)](https://github.com/ab2webco/orca-jev-advisor)** — Orca Lab plugin, with Claude Code adapters, that judges each command an agent is about to run: it asks Jev whether a team policy covers it, whether it is easy to reverse, whether its effect leaves the machine and how bad a mistake would be, and scores task complexity to route models. <sub>(written by a model)</sub>
  <sub>`Plugin` · ab2webco · `TS` · `choice` · `noul` · `score` · call site [`src/core/decisions.ts`](https://github.com/ab2webco/orca-jev-advisor/blob/HEAD/src/core/decisions.ts), read by a model 2026-12-02 · ⚠ `no licence` `vendor numbers`</sub>

- **[Jev AI Skill](https://github.com/King4s/Jev-AI-Skill)** — One skill plus an MCP server for Claude Code, Codex and Hermes. Its Gate tools ask Jev whether an event needs an agent at all, which review findings the evidence closes, which route to take (choice), whether work is done and whether to ask the owner (nouls). <sub>(written by a model)</sub>
  <sub>`Plugin` · King4s · `Py` · `choice` · `noul` · call site [`jev_mcp.py`](https://github.com/King4s/Jev-AI-Skill/blob/HEAD/jev_mcp.py), read by a model 2026-11-14</sub>

- **[Jev AI Use Cases](https://medium.com/data-science-in-your-pocket/jev-ai-use-cases-9a87d57ac3b4)** — Walks through use case after use case — agent routing, an in-agent decision layer, ticket triage — each with a concrete option set and a sample response.
  <sub>`Tutorial` · Mehul Gupta · `Py` · `choice` · ⚠ `paywall`</sub>

- **[Jev Atlas](https://github.com/gorock007/jev-atlas)** — Independent field guide to Jev (build blueprints, a claims tracker, a read-only MCP server). Its author's agent-handoff helper asks Jev a dozen nouls to lint each task brief, a size score logged as a shadow routing verdict, and a choice for what each worker terminal is doing. <sub>(written by a model)</sub>
  <sub>`Project` · gorock007 · `sh` · `TS` · `noul` · `score` · `choice` · call site [`handoffs/bin/jev.sh`](https://github.com/gorock007/jev-atlas/blob/HEAD/handoffs/bin/jev.sh), read by a model 2026-12-31</sub>

- **[Jev Claude Router (DarkisuSu)](https://github.com/DarkisuSu/Jev-Claude-Router)** — Claude Code plugin that asks Jev on each new prompt which local skills fit and which Claude model and effort to use. Model routing starts as a dry run that only reports its pick until the user turns it on. <sub>(written by a model)</sub>
  <sub>`Plugin` · DarkisuSu · `TS` · `noul` · `choice` · `score` · call site [`plugins/jev-router/hooks/questions.ts`](https://github.com/DarkisuSu/Jev-Claude-Router/blob/HEAD/plugins/jev-router/hooks/questions.ts), read by a model 2026-12-13 · ⚠ `no licence`</sub>

- **[Jev Foundry Judge](https://github.com/nguyennhianhtri/jev-foundry-judge)** — Jev as the judge for Azure AI Foundry agent evaluation: four drop-in evaluators (intent resolution, task adherence, tool call accuracy, groundedness) split each metric into small typed questions answered in one call per conversation. The same pattern runs a model router with one choice per prompt. <sub>(written by a model)</sub>
  <sub>`Project` · nguyennhianhtri · `Py` · `noul` · `score` · `choice` · call site [`src/jev_foundry_judge/jev_client.py`](https://github.com/nguyennhianhtri/jev-foundry-judge/blob/HEAD/src/jev_foundry_judge/jev_client.py), read by a model 2026-11-23</sub>

- **[Jev Model Router](https://github.com/zerone-agents/jev-model-router)** — Model router for AI agents behind OpenAI Chat Completions and Anthropic Messages endpoints. With model auto, each request asks Jev to choose a model from your plain-language descriptions of their strengths, cost and speed, and the reasoning effort (choices). <sub>(written by a model)</sub>
  <sub>`Project` · zerone-agents · `Go` · `choice` · call site [`internal/decision/jev.go`](https://github.com/zerone-agents/jev-model-router/blob/HEAD/internal/decision/jev.go), read by a model 2026-11-17 · ⚠ `3rd-party key` `vendor numbers`</sub>

- **[Jev Orchestration](https://github.com/gkrtjd99/Jev_Orchestration)** — Claude Code and Codex hooks that fire when the main agent delegates to a subagent: Jev picks which confirmed model profile and effort level the subagent should run with and which skills it should get, so each subagent gets only the skills it needs. <sub>(written by a model)</sub>
  <sub>`Plugin` · gkrtjd99 · `JS` · `choice` · `noul` · call site [`orchestration/src/jev.mjs`](https://github.com/gkrtjd99/Jev_Orchestration/blob/HEAD/orchestration/src/jev.mjs), read by a model 2027-01-02</sub>

- **[JEV Orchestrator](https://github.com/hiyoku/jev-orc)** — Claude Code plugin that sends every Agent spawn through Jev: two scores (how hard the task is, how much reasoning it needs) and nouls (does it edit files, run shell commands, need the web, library docs or a browser) pick the subagent's model, effort and tool profile. <sub>(written by a model)</sub>
  <sub>`Plugin` · hiyoku · `TS` · `score` · `noul` · call site [`src/jev/client.ts`](https://github.com/hiyoku/jev-orc/blob/HEAD/src/jev/client.ts), read by a model 2026-11-13</sub>

- **[Jev Router](https://github.com/AIAnytime/Jev-Router)** — OpenAI-compatible router that asks Jev, in one call, which eligible model fits a request (choice), how demanding it is (score), whether it needs a frontier model (noul) and the task kind (choice), optionally with guardrail nouls and which tools are relevant; a policy engine then picks the model. <sub>(written by a model)</sub>
  <sub>`Project` · AIAnytime · `Py` · `choice` · `score` · `noul` · call site [`jev_router/engine/jev_client.py`](https://github.com/AIAnytime/Jev-Router/blob/HEAD/jev_router/engine/jev_client.py), read by a model 2026-11-13</sub>

- **[Jev Router Playground](https://github.com/hugo-alves/jev-router-playground)** — Browser playground for model routing: you build a pool of OpenRouter models with descriptions and give Jev a task; Jev answers one noul per candidate on whether it fits, the highest probability is the pick, and you compare it with the model you judge best. <sub>(written by a model)</sub>
  <sub>`Project` · hugo-alves · `JS` · `noul` · call site [`app.js`](https://github.com/hugo-alves/jev-router-playground/blob/HEAD/app.js), read by a model 2026-11-24</sub>

- **[Jev Routing](https://github.com/createrW/jev-routing)** — Multi-tenant BYOK LLM gateway in Go: for each request Jev picks the kind of task the user is asking for and scores how hard it is, and the gateway routes the request to a model on that basis, with a reservation ledger for spend. <sub>(written by a model)</sub>
  <sub>`Project` · createrW · `Go` · `choice` · `score` · call site [`internal/jev/http.go`](https://github.com/createrW/jev-routing/blob/HEAD/internal/jev/http.go), read by a model 2026-12-30</sub>

- **[Jev Skills](https://github.com/n23eos/jev-skills)** — Fourteen skills for Claude Code and Codex in which Jev makes one bounded choice: which installed skill to read, which configured model to use, which file, test or component to look at first, or which plan, tool or review action comes next. The coding agent does the work. <sub>(written by a model)</sub>
  <sub>`Plugin` · n23eos · `Py` · `choice` · call site [`src/jev_skills/core.py`](https://github.com/n23eos/jev-skills/blob/HEAD/src/jev_skills/core.py), read by a model 2026-11-13</sub>

- **[Jev Switch](https://github.com/ARCJ137442/SysTorch)** — Lightweight gateway that serves POST /v1/systemone and routes each call through an editable graph of upstreams (TypeSafe, Vercel, OpenRouter, Laya or a local server) with priorities and failover. Rust daemon with a React console, Tauri desktop app and Docker image. Chinese-first docs. <sub>(written by a model)</sub>
  <sub>`Project` · arcj137442 · `Rs` · `TS` · call site [`rs/crates/systorch-daemon/src/admin.rs`](https://github.com/ARCJ137442/SysTorch/blob/HEAD/rs/crates/systorch-daemon/src/admin.rs), read by a model 2026-10-24</sub>

- **[jev-agent-router](https://github.com/CiroVilmer/jev-agent-router)** — Claude Code mod that picks the model and effort of each subagent Claude launches while it builds, from the subagent's task type, such as review, build, fix or explore, which Jev classifies; reviews go to the strongest model and exploration to a fast one. <sub>(written by a model)</sub>
  <sub>`Plugin` · CiroVilmer · `TS` · `choice` · call site [`router/src/clasificadores/jev.ts`](https://github.com/CiroVilmer/jev-agent-router/blob/HEAD/router/src/clasificadores/jev.ts), read by a model 2026-12-29</sub>

- **[jev-cascade](https://github.com/rlisml/jev-cascade)** — Not Jev: code for a paper on confidence cascades over prefill-only decision models: a small open model answers every item over its full label menu, and only the least-confident fraction is re-asked of a larger one, all through Jev-shaped /v1/systemone requests to a local server. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · rlisml · `Py` · `choice` · cited file [`scripts/battery_jev.py`](https://github.com/rlisml/jev-cascade/blob/HEAD/scripts/battery_jev.py), read by a model 2026-12-24 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[jev-claude-router](https://github.com/Flam1ngFir3ball/jev-claude-router)** — Claude Code plugin that picks the model tier and effort for every turn: Jev chooses which tier should handle the prompt and scores how much thinking it takes, and the plugin checks the answer against context size, confidence and price before rewriting each model request. <sub>(written by a model)</sub>
  <sub>`Plugin` · Flam1ngFir3ball · `TS` · `choice` · `score` · call site [`hooks/jev.ts`](https://github.com/Flam1ngFir3ball/jev-claude-router/blob/HEAD/hooks/jev.ts), read by a model 2026-11-29</sub>

- **[jev-claw](https://github.com/trietphan/jev-claw)** — OpenClaw plugin that adds a jev_route tool and an opt-in hook: for each meaningful coding task it asks Jev the task type, complexity and risk (choices) and whether a second opinion would help (noul), then applies the user's routing policy in code to pick the model. <sub>(written by a model)</sub>
  <sub>`Plugin` · trietphan · `JS` · `choice` · `noul` · call site [`route.js`](https://github.com/trietphan/jev-claw/blob/HEAD/route.js), read by a model 2026-11-15</sub>

- **[jev-codex-bridge](https://github.com/ansidium/jev-codex-bridge)** — Model and reasoning routing for Codex Desktop and CLI, with a Windows service and validated updates <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · ansidium · `JS` · call site [`src/router.mjs`](https://github.com/ansidium/jev-codex-bridge/blob/HEAD/src/router.mjs), read 2026-09-24</sub>

- **[jev-codex-pilot](https://github.com/Charlyhno-eng/jev-codex-pilot)** — Smart Codex overlay with JEV model routing, context optimization & Kanban automation. Reduce tokens, keep control
  <sub>`Plugin` · charlyhno-eng · `TS` · `choice` · `score` · `noul` · call site [`src/core/hooks/jev-client.ts`](https://github.com/Charlyhno-eng/jev-codex-pilot/blob/HEAD/src/core/hooks/jev-client.ts), read 2026-09-24</sub>

- **[jev-cognitive-mcp](https://github.com/zhand333/jev-cognitive-mcp)** — Advisory MCP checks for coding agents: after regex rules screen commands and secrets, Jev answers nouls on whether a command is destructive, exfiltrates data or leaks a secret, picks a model tier for a task, reviews a claimed completion and reranks candidates; offline code weighs escalation. <sub>(written by a model)</sub>
  <sub>`Plugin` · zhand333 · `Py` · `noul` · `choice` · `score` · call site [`jev_kit/core.py`](https://github.com/zhand333/jev-cognitive-mcp/blob/HEAD/jev_kit/core.py), read by a model 2026-12-10 · ⚠ `marketing`</sub>

- **[jev-effort-router](https://github.com/hasanzaman22/jev-effort-router)** — Claude Code plugin that picks the effort level for every prompt: it asks Jev how much thinking the prompt needs and how risky it is, then runs the turn at the lowest effort that should still get it right, leaning toward more effort when Jev is unsure; the model stays the one you chose. <sub>(written by a model)</sub>
  <sub>`Plugin` · hasanzaman22 · `Py` · `score` · `noul` · call site [`jev_router/judgments.py`](https://github.com/hasanzaman22/jev-effort-router/blob/HEAD/jev_router/judgments.py), read by a model 2026-12-26</sub>

- **[jev-gate](https://github.com/MongLong0214/jev-gate)** — Not every coding task needs your best model. Experimental Jev-powered model routing for Claude Code — V3 prototype runs today, V4 routes at the task boundary. <sub>(upstream description)</sub>
  <sub>`Plugin` · monglong0214 · `TS` · call site [`src/jev.ts`](https://github.com/MongLong0214/jev-gate/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[jev-harness](https://github.com/Talya1412/jev-harness)** — Fourteen packages that put Jev into agent harnesses (Oh My Pi, Pi, Claude Code, any MCP client), GitHub Actions, CLIs and a VS Code extension, on a core of 23 patterns: a destructive-command gate, skill and effort routing, tool picks, ranking, injection checks and step verification. <sub>(written by a model)</sub>
  <sub>`Plugin` · Talya1412 · `TS` · `choice` · `noul` · `score` · call site [`packages/core/src/patterns.ts`](https://github.com/Talya1412/jev-harness/blob/HEAD/packages/core/src/patterns.ts), read by a model 2026-12-02 · ⚠ `vendor numbers` `archived`</sub>

- **[jev-harness-router](https://github.com/JoacoMarc/jev-harness-router)** — Per-turn router for agent harnesses: one 350ms Jev call picks the model tier, effort, tools and skill, behind a hard deadline with a regex fallback. Claude Agent SDK adapter included. <sub>(upstream description)</sub>
  <sub>`SDK` · joacomarc · `TS` · call site [`src/jev.ts`](https://github.com/JoacoMarc/jev-harness-router/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[jev-hooks (commit reviewer)](https://github.com/7hemas7er/jev-hooks)** — Claude Code plugin that reviews each git commit: the diff is split into chunks, Jev answers the questions in a checks file, and a policy file turns the probabilities into block, security review, nits or merge. An optional router sets each turn's effort from seven questions. <sub>(written by a model)</sub>
  <sub>`Plugin` · 7hemas7er · `TS` · `noul` · `choice` · `score` · call site [`src/core/backend.ts`](https://github.com/7hemas7er/jev-hooks/blob/HEAD/src/core/backend.ts), read by a model 2026-12-23</sub>

- **[jev-laya-dsh](https://github.com/alexdoandev/jev-laya-dsh)** — Not Jev: a local System One layer for DeepSeek Harness agents on Laya, an open model. Before each step it asks a choice of task type, a noul on whether code is needed and a score of urgency; before a risky tool call, three nouls on whether it is destructive, irreversible or global. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · alexdoandev · `JS` · cited file [`packages/dsh-jev-router/lib/index.js`](https://github.com/alexdoandev/jev-laya-dsh/blob/HEAD/packages/dsh-jev-router/lib/index.js), read by a model 2026-11-19 · ⚠ `not Jev itself`</sub>

- **[jev-model-router](https://github.com/az9713/jev-model-router)** — Jev (TypeSafe) model router on the Vercel AI Gateway <sub>(upstream description)</sub>
  <sub>`Project` · az9713 · `JS` · call site [`probe.mjs`](https://github.com/az9713/jev-model-router/blob/HEAD/probe.mjs), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-model-router](https://github.com/Mandrilsquad1441/jev-model-router)** — Pick the best AI model and reasoning effort for any task in ~1s. Plugin for Claude Code, Claude Desktop and Codex, powered by TypeSafe's Jev decision model and live OpenRouter pricing. Balance intelligence, speed and cost, or choose your priority. <sub>(upstream description)</sub>
  <sub>`Plugin` · mandrilsquad1441 · `TS` · call site [`plugins/jev-model-router/dist/cli.mjs`](https://github.com/Mandrilsquad1441/jev-model-router/blob/HEAD/plugins/jev-model-router/dist/cli.mjs), read 2026-09-24</sub>

- **[jev-model-router](https://github.com/satviksinha/jev-model-router)** — Model router for Claude Code using Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · satviksinha · `TS` · call site [`scripts/check-jev.mjs`](https://github.com/satviksinha/jev-model-router/blob/HEAD/scripts/check-jev.mjs), read 2026-09-24</sub>

- **[jev-route](https://github.com/junkaleb-hash/jev-omp)** — Small CLI that asks Jev closed questions about a task brief to advise on Orca worker seat selection, which seat and which tier should take the task, and reads account quota and health; it also has a Pi integration. <sub>(written by a model)</sub>
  <sub>`Project` · junkaleb-hash · `TS` · call site [`lib/jev-router/config.ts`](https://github.com/junkaleb-hash/jev-omp/blob/HEAD/lib/jev-router/config.ts), read by a model 2026-12-28</sub>

- **[Jev-Routed Temporal Granularity for Causal Video Generation](https://github.com/j1s4nn/jev-adaptive-granularity-WM)** — Code and audit artifacts for a paper on routing a causal video generator between frame-wise, chunked and hold modes: Jev reads each segment's context and judges whether a coarse chunk would drift, how hard the next frames are and what kind of motion it is. <sub>(written by a model)</sub>
  <sub>`Case study` · j1s4nn · `Py` · `noul` · `score` · `choice` · call site [`colab/a100_online_jev.py`](https://github.com/j1s4nn/jev-adaptive-granularity-WM/blob/HEAD/colab/a100_online_jev.py), read by a model 2026-11-29 · ⚠ `vendor numbers`</sub>

- **[jev-router](https://github.com/pyxl-dev/jev-router)** — Mod for Claude Code that asks Jev, through OpenRouter, how much reasoning effort each message's task needs (low, medium or high, one choice question). At 60% confidence or more it sets that effort on the same model, so the prompt cache stays; otherwise the app's own setting applies. <sub>(written by a model)</sub>
  <sub>`Plugin` · pyxl-dev · `TS` · `choice` · call site [`hooks/register.tsx`](https://github.com/pyxl-dev/jev-router/blob/HEAD/hooks/register.tsx), read by a model 2026-11-24</sub>

- **[jev-router (Anthropic-compatible gateway)](https://github.com/covre81/jev-router)** — Local Anthropic-compatible gateway for Claude Code that has Jev classify each turn, then sends simple and medium turns to Gemini Flash or Argon through the Antigravity CLI, coding turns to the Cursor CLI, and risky work or anything the cheaper tiers fail on to Claude unchanged. <sub>(written by a model)</sub>
  <sub>`Project` · covre81 · `TS` · `noul` · `score` · call site [`src/config.ts`](https://github.com/covre81/jev-router/blob/HEAD/src/config.ts), read by a model 2026-12-23</sub>

- **[jev-router (Claude Code mod)](https://github.com/bender-88/jev-router)** — Claude Code mod that has Jev classify each subagent task and each main turn as trivial, standard or hard with a choice question, then runs it on Haiku, Sonnet or Opus accordingly, and shows Jev's latest decision in a band above the prompt. <sub>(written by a model)</sub>
  <sub>`Plugin` · bender-88 · `TS` · `choice` · call site [`hooks/register.tsx`](https://github.com/bender-88/jev-router/blob/HEAD/hooks/register.tsx), read by a model 2026-12-21</sub>

- **[jev-router (hectorj2f)](https://github.com/hectorj2f/jev-router)** — Picks the model for each subagent dispatch in Claude Code and Codex: it asks Jev five atomic questions about the task, depth and breadth as scores and whether it is mechanical, irreversible or ambiguous, and combines the answers in code with your cost tolerance. <sub>(written by a model)</sub>
  <sub>`Plugin` · hectorj2f · `Py` · `score` · `noul` · call site [`jev.py`](https://github.com/hectorj2f/jev-router/blob/HEAD/jev.py), read by a model 2026-12-14 · ⚠ `vendor numbers`</sub>

- **[jev-router (Hoppin-Sorter)](https://github.com/Hoppin-Sorter/jev-router)** — Prompt hook that asks Jev, before each prompt, how hard the task is, what subject and output it involves and which of your skills fits, then lets code pick the model, a subject specialist where evidence supports one, and optionally the reasoning effort. <sub>(written by a model)</sub>
  <sub>`Plugin` · Hoppin-Sorter · `TS` · `choice` · `noul` · call site [`lib/jev-router.ts`](https://github.com/Hoppin-Sorter/jev-router/blob/HEAD/lib/jev-router.ts), read by a model 2026-12-09</sub>

- **[jev-smart-router](https://github.com/rmosleydb/jev-smart-router)** — JEV Smart Router — a Databricks App that uses TypeSafe JEV to pick which model answers each message, then runs inference on the chosen Databricks Foundation Model API endpoint. <sub>(upstream description)</sub>
  <sub>`Project` · rmosleydb · `Py` · call site [`src/app.py`](https://github.com/rmosleydb/jev-smart-router/blob/HEAD/src/app.py), read 2026-09-24</sub>

- **[jev-synthetic-survey](https://github.com/jjd-lab/jev-synthetic-survey)** — Jev vs GPT-4.1 as synthetic survey respondents on Twin-2K-500. How you ask mattered more than which model you used. <sub>(upstream description)</sub>
  <sub>`Project` · jjd-lab · `Py` · call site [`scripts/twin2k/jev_client.py`](https://github.com/jjd-lab/jev-synthetic-survey/blob/HEAD/scripts/twin2k/jev_client.py), read 2026-09-22</sub>

- **[jev-toolkit (Wrenik)](https://github.com/Wrenik/jev-toolkit)** — Learning project that puts Jev beside a generative LLM: the LLM writes, Jev answers yes/no, pick-one and rating questions about it with probabilities, and code acts on them, with a Claude Code mod that asks Jev which model a task needs. <sub>(written by a model)</sub>
  <sub>`Project` · Wrenik · `Py` · `noul` · `choice` · `score` · call site [`src/jev_core/jev.py`](https://github.com/Wrenik/jev-toolkit/blob/HEAD/src/jev_core/jev.py), read by a model 2026-12-08 · ⚠ `archived`</sub>

- **[jev_router](https://github.com/twilso24/jev_router)** — Agent Zero plugin that routes each chat message to a model: one Jev batch asks the task class, how complex it is, whether it needs vision and whether a specialist agent should take it, and the answers pick the provider and model from your pool. <sub>(written by a model)</sub>
  <sub>`Plugin` · twilso24 · `Py` · `choice` · `score` · `noul` · call site [`helpers/signals.py`](https://github.com/twilso24/jev_router/blob/HEAD/helpers/signals.py), read by a model 2026-12-07</sub>

- **[JevGAG · DDAG](https://github.com/j1s4nn/JevGAG)** — Research on adaptive temporal granularity for causal video generation: Jev serves as an off-device oracle that signals when a generator needs fine per-frame compute, and in the cited critic experiment it answers nouls on sampled frames, a visible discontinuity and physical plausibility. <sub>(written by a model)</sub>
  <sub>`Project` · j1s4nn · `Py` · `noul` · call site [`ddag/experiments/10_jev_critic/jcd.py`](https://github.com/j1s4nn/JevGAG/blob/HEAD/ddag/experiments/10_jev_critic/jcd.py), read by a model 2026-11-25 · ⚠ `vendor numbers`</sub>

- **[langchain-typesafe](https://docs.langchain.com/oss/python/integrations/providers/typesafe)** — The LangChain integration: a classifier plus experimental middleware for model routing and for gating risky tool calls before they run.
  <sub>`Integration` · `Py` · `choice` · `score` · `noul` · ⚠ `early access`</sub>

- **[loadout](https://github.com/erik-hedstrom/loadout)** — Skill loader for Claude Code and Codex that keeps skills out of every request: a prompt hook asks Jev whether a skill is needed, how well each shortlisted skill fits and which one to load, and adds only that one; a launcher also asks for the cheapest model tier that can do the work. <sub>(written by a model)</sub>
  <sub>`Plugin` · erik-hedstrom · `TS` · `choice` · `noul` · `score` · call site [`src/route.ts`](https://github.com/erik-hedstrom/loadout/blob/HEAD/src/route.ts), read by a model 2026-12-02 · ⚠ `vendor numbers`</sub>

- **[Mercury Agent](https://github.com/ms1963/Mercury-Agent-featuring-Jev)** — Self-hosted TypeScript agent platform with a CLI, a web UI, chat gateways and multi-agent workflows, plus an optional Jev decision engine reached through OpenRouter that routes tasks between models, judges risk, triages incoming messages and drives reflection. <sub>(written by a model)</sub>
  <sub>`Project` · ms1963 · `TS` · `choice` · `noul` · `score` · call site [`packages/core/src/decision/jev.ts`](https://github.com/ms1963/Mercury-Agent-featuring-Jev/blob/HEAD/packages/core/src/decision/jev.ts), read by a model 2026-12-13</sub>

- **[Model router for Claude Code](https://github.com/TechPreacher/model-router)** — Routes each Claude Code message to the smallest model that can do the job well: Jev sizes the job with a choice question, and one of four helper agents on Haiku, Sonnet, Opus or Fable does it. <sub>(written by a model)</sub>
  <sub>`Plugin` · TechPreacher · `Py` · `choice` · call site [`files/router.py`](https://github.com/TechPreacher/model-router/blob/HEAD/files/router.py), read by a model 2026-12-21</sub>

- **[model-effort-router](https://github.com/cmdaltctr/model-effort-router)** — Claude Code mod that asks Jev to rate each prompt and then sets the main conversation's reasoning effort and each subagent's model and effort when it starts, showing what was sent in the prompt footer. <sub>(written by a model)</sub>
  <sub>`Plugin` · cmdaltctr · `TS` · `score` · `choice` · `noul` · call site [`hooks/policy.ts`](https://github.com/cmdaltctr/model-effort-router/blob/HEAD/hooks/policy.ts), read by a model 2026-12-14</sub>

- **[model-picker](https://github.com/Tatendaz/model-picker)** — Codex and Claude Code plugin that suggests a model and effort level as a task grows: when the work gets harder it asks Jev which of the host's models and effort levels fit, and shows the answer in chat without changing any setting. <sub>(written by a model)</sub>
  <sub>`Plugin` · Tatendaz · `Py` · `choice` · call site [`plugins/codex-model-advisor/scripts/advisor.py`](https://github.com/Tatendaz/model-picker/blob/HEAD/plugins/codex-model-advisor/scripts/advisor.py), read by a model 2026-12-09</sub>

- **[model-router](https://github.com/Akurganow/model-router)** — Plugin for Claude Code, Oh My Pi, OpenClaw and Hermes Agent that picks the model and effort for each subagent task: it asks a decision model, Jev by default, two score questions (how much judgment the task needs and how much work it takes) and maps the answers to a tier. <sub>(written by a model)</sub>
  <sub>`Plugin` · Akurganow · `TS` · `score` · call site [`src/core/scoring/provider-modules/typesafe.ts`](https://github.com/Akurganow/model-router/blob/HEAD/src/core/scoring/provider-modules/typesafe.ts), read by a model 2026-12-02</sub>

- **[model-router-python](https://github.com/TheCoder30ec4/model_router_python)** — Python library that, for each prompt, drops models whose context, output or budget cannot fit, then asks Jev to choose among the rest with their live prices and limits, and returns the model id for your code to call; Jev is reached through jevai.org or OpenRouter. <sub>(written by a model)</sub>
  <sub>`Project` · TheCoder30ec4 · `Py` · `choice` · call site [`src/model_router/jev.py`](https://github.com/TheCoder30ec4/model_router_python/blob/HEAD/src/model_router/jev.py), read by a model 2026-11-11</sub>

- **[ModelRudder](https://github.com/cybrking/modelrudder)** — Advisory launcher for Codex and Claude Code on macOS that asks Jev one choice per task: which of four model profiles, from a light GPT-6 Luna setting to GPT-6 Astra, is the lightest adequate one. It shows the advice as a note and leaves switching the model to you. <sub>(written by a model)</sub>
  <sub>`Plugin` · cybrking · `TS` · `choice` · call site [`src/adapters/jev.ts`](https://github.com/cybrking/modelrudder/blob/HEAD/src/adapters/jev.ts), read by a model 2026-11-21</sub>

- **[omp-maestro](https://github.com/hsmoviich/omp-maestro)** — Plugin and skill bundle for the oh-my-pi coding agent whose own part is a Jev router: Jev picks the worker class for a task and whether to delegate it, and for each prompt the model tier, how complex it is and whether a cheaper model is safe. <sub>(written by a model)</sub>
  <sub>`Plugin` · hsmoviich · `TS` · `choice` · `noul` · `score` · call site [`extensions/jev-router.ts`](https://github.com/hsmoviich/omp-maestro/blob/HEAD/extensions/jev-router.ts), read by a model 2026-12-09</sub>

- **[Open Model Gateway](https://github.com/Arwin-K/open-model-gateway)** — Not Jev: terminal app that routes each prompt to a local Qwen model on Apple Silicon by asking a decision model, in Jev's choice shape, which tier can answer it: an in-process Laya by default, or NVIDIA's Nemotron 3.5 Decision through Ollama's System One endpoint, with a DistilBERT fallback. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · Arwin-K · `Py` · `choice` · cited file [`src/laya_gateway/routing/nemotron.py`](https://github.com/Arwin-K/open-model-gateway/blob/HEAD/src/laya_gateway/routing/nemotron.py), read by a model 2026-12-24 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[opencode-jev-pre-llm](https://github.com/murilogteixeira/opencode-jev-pre-llm)** — OpenCode plugin that asks Jev about each prompt before the LLM reasons: whether it has a single objectively correct answer, how deterministic it is, and whether a direct answer or reasoning is needed, then injects that hint into the session. It fails open when Jev is offline. <sub>(written by a model)</sub>
  <sub>`Plugin` · murilogteixeira · `TS` · `noul` · `score` · `choice` · call site [`src/jev/client.ts`](https://github.com/murilogteixeira/opencode-jev-pre-llm/blob/HEAD/src/jev/client.ts), read by a model 2026-12-15</sub>

- **[pi-auto](https://github.com/ekil1100/pi-auto)** — Pi extension that picks the current model's thinking effort before each task: a selector, Jev by default when its credentials are set, answers one choice over the efforts the answering model supports, and the extension sends the task at that effort without switching the model. <sub>(written by a model)</sub>
  <sub>`Plugin` · ekil1100 · `TS` · `choice` · call site [`src/classifier.ts`](https://github.com/ekil1100/pi-auto/blob/HEAD/src/classifier.ts), read by a model 2026-12-01</sub>

- **[pi-jev-pilot](https://github.com/ttdua/pi-jev-pilot)** — Extension for the Pi coding agent that lets Jev decide how Pi works on each prompt and each subagent: the main session's effort, each worker's model and effort, the one skill a prompt needs, and advice on how to split the work, using model tiers you configure. <sub>(written by a model)</sub>
  <sub>`Plugin` · ttdua · `TS` · call site [`src/jev/client.ts`](https://github.com/ttdua/pi-jev-pilot/blob/HEAD/src/jev/client.ts), read by a model 2026-12-27</sub>

- **[pi-jev-router](https://github.com/philippdubach/pi-jev-router)** — A minimal Pareto-optimal OpenRouter model router for pi, based on Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · philippdubach · `TS` · call site [`src/classifier.ts`](https://github.com/philippdubach/pi-jev-router/blob/HEAD/src/classifier.ts), read 2026-09-24</sub>

- **[pi-jev-router (Caph-dev)](https://github.com/Caph-dev/pi-jev-router)** — Extension for the pi coding agent that registers one virtual model and routes each request to a configured model: Jev is asked whether the prompt is standard or complex work, and the answer, with the execution phase, picks the slot while routine follow-ups stay on the implementation model. <sub>(written by a model)</sub>
  <sub>`Plugin` · Caph-dev · `TS` · `choice` · call site [`extensions/lib/classifier.ts`](https://github.com/Caph-dev/pi-jev-router/blob/HEAD/extensions/lib/classifier.ts), read by a model 2026-12-08</sub>

- **[pi-typesafe-router](https://github.com/jekozyra/pi-typesafe-router)** — A Pi extension that has Jev classify each request and route it to the right model, off until you configure the mappings.
  <sub>`Plugin` · jekozyra · `TS` · call site [`src/config.ts`](https://github.com/jekozyra/pi-typesafe-router/blob/HEAD/src/config.ts), read 2026-09-24</sub>

- **[pydecide](https://github.com/gopaljigaur/decide)** — Python library that speaks to decision models through one API (TypeSafe's Jev, OpenRouter, OpenAI's Decisions endpoint, open laya models, CrossEncoders, a JSON-prompted LLM) and chains them: a backend that errors or answers below its confidence threshold passes the question on. <sub>(written by a model)</sub>
  <sub>`SDK` · gopaljigaur · `Py` · `choice` · `score` · `noul` · call site [`decide/backends/typesafe.py`](https://github.com/gopaljigaur/decide/blob/HEAD/decide/backends/typesafe.py), read by a model 2026-11-25</sub>

- **[reasoning-router](https://github.com/robertn702/reasoning-router)** — Asks a classifier such as Jev how much reasoning effort each step of a coding session needs, with one choice question, so one strong model handles quick edits and hard debugging without switching effort by hand; works in OpenCode, Pi, Codex CLI and any client behind its local proxy. <sub>(written by a model)</sub>
  <sub>`Plugin` · robertn702 · `TS` · `choice` · call site [`packages/classifiers/src/jev.ts`](https://github.com/robertn702/reasoning-router/blob/HEAD/packages/classifiers/src/jev.ts), read by a model 2026-11-07</sub>

- **[reflex](https://github.com/ursuciprian/reflex)** — Pre-execution hook for Claude Code, Codex CLI, opencode and pi. Before a tool runs it can ask Jev whether the call mutates, exfiltrates or strays off task (nouls), its blast radius (score) and environment (choice); it also guards against prompt injection and picks a LiteLLM model. <sub>(written by a model)</sub>
  <sub>`Plugin` · ursuciprian · `JS` · `noul` · `score` · `choice` · call site [`providers.mjs`](https://github.com/ursuciprian/reflex/blob/HEAD/providers.mjs), read by a model 2026-11-14</sub>

- **[router-jev](https://github.com/alejandroparis17/router-jev)** — Claude Code hook and skill that routes each task by weight among Claude Code, Codex and Antigravity: it asks Jev six questions about each prompt, how heavy it is, what kind of task, whether it depends on the conversation, is sensitive or irreversible, or needs a decision first. <sub>(written by a model)</sub>
  <sub>`Plugin` · alejandroparis17 · `JS` · `choice` · `score` · `noul` · call site [`jev.js`](https://github.com/alejandroparis17/router-jev/blob/HEAD/jev.js), read by a model 2026-12-28</sub>

- **[s1kit](https://github.com/Eliot5566/s1kit)** — Python CLI, library and GitHub Action that tests, calibrates and routes System One decision models on your own cases: it runs one suite against every configured model, Jev among them, picks a confidence cutoff per question for a target precision, and escalates from the cheapest model when unsure. <sub>(written by a model)</sub>
  <sub>`Project` · Eliot5566 · `Py` · call site [`src/s1kit/providers.py`](https://github.com/Eliot5566/s1kit/blob/HEAD/src/s1kit/providers.py), read by a model 2026-12-24</sub>

- **[smart-switch](https://github.com/reycn/smart-switch)** — Reimagined window switcher for macOS using frontier artificial intelligence. Predicted by TypeSafe's Jev model <sub>(upstream description)</sub>
  <sub>`Project` · reycn · `Swift` · call site [`core/src/lib.rs`](https://github.com/reycn/smart-switch/blob/HEAD/core/src/lib.rs), read 2026-09-22</sub>

- **[sommelier](https://github.com/wide3751/sommelier)** — Claude Code mod that picks the model and effort for each request: Jev scores how much reasoning it needs and answers nouls on whether it starts a new task and whether it is high-risk, and code maps that onto a Haiku, Sonnet, Opus ladder; an optional choice suggests a skill. <sub>(written by a model)</sub>
  <sub>`Plugin` · wide3751 · `TS` · `score` · `noul` · `choice` · call site [`hooks/register.ts`](https://github.com/wide3751/sommelier/blob/HEAD/hooks/register.ts), read by a model 2026-11-09</sub>

- **[spending-effort-with-jev](https://github.com/Yaxin9Luo/spending-effort-with-jev)** — Claude Code mod that reads each message you send and asks Jev a choice for the /effort level the task deserves and a noul on whether a long hand-off is still ambiguous; when the session's level looks wrong it offers a one-key switch, and it warns about fuzzy specs. <sub>(written by a model)</sub>
  <sub>`Plugin` · Yaxin9Luo · `TS` · `choice` · `noul` · call site [`plugins/spending-effort-with-jev/hooks/judge.ts`](https://github.com/Yaxin9Luo/spending-effort-with-jev/blob/HEAD/plugins/spending-effort-with-jev/hooks/judge.ts), read by a model 2026-11-10</sub>

- **[stuntdouble](https://github.com/ReallyArtificial/stuntdouble)** — A drop-in /v1/systemone proxy: the app keeps calling Jev while local decision models answer the same requests in the shadow, then it reports whether they would have decided the same — per question, per confidence band, at the app's own decide() — plus Brier, ECE, latency and cost.
  <sub>`Project` · Really Artificial · `JS` · `choice` · `score` · `noul` · call site [`src/backends.mjs`](https://github.com/ReallyArtificial/stuntdouble/blob/HEAD/src/backends.mjs), read 2026-09-24 · ⚠ `AI-written`</sub>

- **[switchboard](https://github.com/aniruddh-krovvidi/switchboard)** — Guardrail + model router for LLM gateways on TypeSafe's Jev (System One model), with an independent accuracy/calibration/latency evaluation. Stdlib Python. <sub>(upstream description)</sub>
  <sub>`Project` · aniruddh-krovvidi · `Py` · call site [`jev.py`](https://github.com/aniruddh-krovvidi/switchboard/blob/HEAD/jev.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[Switchboard](https://github.com/gauravlahoti/Switchboard)** — IT service desk agent with a fast and a slow model: Jev decides whether a message is a real IT request, whether the person has permission and whether an action needs approval, and Gemini is called only when that reasoning is needed. <sub>(written by a model)</sub>
  <sub>`Project` · gauravlahoti · `Py` · `noul` · `choice` · `score` · call site [`app/jev.py`](https://github.com/gauravlahoti/Switchboard/blob/HEAD/app/jev.py), read by a model 2026-12-19</sub>

- **[system-one-router](https://github.com/mmornati/system-one-router)** — OpenAI- and Anthropic-compatible gateway where a System One model picks the System Two LLM for every prompt: it asks Jev about the prompt's difficulty and risk and routes to the cheapest model that is good enough. <sub>(written by a model)</sub>
  <sub>`Project` · mmornati · `Go` · `score` · `choice` · `noul` · call site [`internal/decision/decision.go`](https://github.com/mmornati/system-one-router/blob/HEAD/internal/decision/decision.go), read by a model 2026-12-18</sub>

- **[thinkdial](https://github.com/DmitryBMsk/thinkdial)** — Claude Code mod that sets reasoning effort per task: before each turn, and for each subagent and Codex delegation, Jev answers a choice of task tier, a 0–3 effort score and a noul on whether the task is risky, and the hook raises or lowers effort past confidence bars; every failure is fail-open. <sub>(written by a model)</sub>
  <sub>`Plugin` · DmitryBMsk · `TS` · `choice` · `score` · `noul` · call site [`hooks/policy.ts`](https://github.com/DmitryBMsk/thinkdial/blob/HEAD/hooks/policy.ts), read by a model 2026-12-24</sub>

- **[tiershift](https://github.com/iamvatsalpatel/tiershift)** — Model router that starts each request on the cheapest tier and lifts it only when Jev's signals (multi-step reasoning, difficulty, stakes, safety) cross a YAML policy. On its author's 120 prompts it matched the flagship's quality at 40% less cost; the fast model alone did as well at 3% of the cost. <sub>(written by a model)</sub>
  <sub>`Project` · iamvatsalpatel · `TS` · call site [`bench/experiments/gate-experiment.ts`](https://github.com/iamvatsalpatel/tiershift/blob/HEAD/bench/experiments/gate-experiment.ts), read 2026-09-22</sub>

- **[todo-jev](https://github.com/maker-KK/todo-jev)** — Task-routing experiment that picks a handling path before an AI agent acts: it asks Jev which task type or specialist skill fits a request and whether it can be handled locally without a large model, and routes it to a local rule, a skill or a foundation model. <sub>(written by a model)</sub>
  <sub>`Project` · maker-KK · `Py` · `choice` · `noul` · call site [`app/classifier.py`](https://github.com/maker-KK/todo-jev/blob/HEAD/app/classifier.py), read by a model 2026-12-06</sub>

- **[typesafe-cascade](https://github.com/monumei/typesafe-cascade)** — TypeScript classifier that asks Jev a typed choice question first and takes its label when the confidence clears your threshold; below it, on an error or past the deadline, the request goes to your System 2, such as an LLM or a rules engine. <sub>(written by a model)</sub>
  <sub>`SDK` · monumei · `TS` · `choice` · call site [`src/cascade.ts`](https://github.com/monumei/typesafe-cascade/blob/HEAD/src/cascade.ts), read by a model 2026-12-15</sub>

- **[Veilgate](https://github.com/rajdeepratan/veilgate)** — PII and data-loss redaction firewall for LLM pipelines: regex finds candidate spans, Jev judges each one with yes/no and score questions (personal data, secrets, regulated data, severity), and the span is allowed, redacted, rerouted to a local model or blocked, then restored in the reply. <sub>(written by a model)</sub>
  <sub>`Project` · rajdeepratan · `TS` · `noul` · `score` · call site [`packages/core/src/jev/adapter.ts`](https://github.com/rajdeepratan/veilgate/blob/HEAD/packages/core/src/jev/adapter.ts), read by a model 2026-12-19</sub>

- **[XavierJev](https://github.com/liu-x27/XavierJev)** — A local decision layer in Jev's shape: yes/no, choice and rubric questions read off one token's logprobs from a local model, with a Claude Code permission gate measured on held-out command sets.
  <sub>`Jev-like alternative` · Xinyu Liu · `TS` · `noul` · `choice` · `score` · cited file [`src/gate.ts`](https://github.com/liu-x27/XavierJev/blob/HEAD/src/gate.ts), read 2026-09-25 · ⚠ `not Jev itself` `AI-written`</sub>

- **[Jev router: how model routing works, and 16 routers compared](https://madewithjev.com/jev-router)** — Explains a router that asks Jev which model, tool or skill the next turn needs before anything is spent, why routing down and back up can cost more than not routing, and compares 16 routers for Claude Code, Codex and OpenRouter.
  <sub>`Article` · Jon Kraayenbrink · ⚠ `self-submitted`</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
