# Support triage

<sub>[awesome-jev](../../README.md) · [中文](support-triage.zh-CN.md)</sub>

_Route support tickets and conversations by intent and urgency._

Every catalogued example of this decision — 43 of them. The same rows, with caveats, are in [the index](../../README.md#support-triage); [the site](https://kydlikebtc.github.io/awesome-jev/?p=support-triage&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#support-triage): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 1 · call site 38 · wire shape 0 · example only 0 · independent reports 3 · negative results 0 · no file cited 5. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [WorkflowEvals](https://github.com/typesafe-ai/workflowevals) <sub>`Benchmark` · `Py` · `noul` · `choice` · `score` · ⚠ `one commit` `vendor numbers`</sub>
- [Quickstart](https://docs.typesafe.ai/introduction/quickstart) <sub>`Official docs` · `Py` · `TS` · `sh` · `choice` · `score` · `noul`</sub>

## Examples in this repository

Code under this repository's [`examples/`](../../examples/) filed under this pattern. Each is also listed below, with its summary; [the examples' README](../../examples/README.md) says how far they have been checked.

- [Example: three primitives in one request](../../examples/01-three-primitives/main.py) <sub>`Snippet` · `Py` · `choice` · `score` · `noul` · ⚠ `code untested`</sub>

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

- **[WorkflowEvals](https://github.com/typesafe-ai/workflowevals)** ⭐ — TypeSafe's code for reproducing its WorkflowEvals site: four business workflows (invoice approval and fraud triage, customer-service routing and actions, agent-run action selection, security-alert triage), 705 cases scored against OpenAI, Anthropic and consensus references. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · typesafe-ai · `Py` · `noul` · `choice` · `score` · call site [`core/clients.py`](https://github.com/typesafe-ai/workflowevals/blob/HEAD/core/clients.py), read by a model 2026-11-02 · ⚠ `one commit` `vendor numbers`</sub>

- **[Quickstart](https://docs.typesafe.ai/introduction/quickstart)** ⭐ — The canonical first call: one support ticket, one Choice, one Score and one Noul in a single request, in Python, JS and cURL.
  <sub>`Official docs` · `Py` · `TS` · `sh` · `choice` · `score` · `noul`</sub>

- **[ai-cookbook: Jev track](https://github.com/daveebbelaar/ai-cookbook)** — A graded course from a first call through each primitive, state shapes and criteria, to ticket triage and a multi-step workflow, mirroring all four official patterns.
  <sub>`Tutorial` · ★1k+ · `Py` · `choice` · `score` · `noul` · call site [`models/jev/06-criteria.py`](https://github.com/daveebbelaar/ai-cookbook/blob/HEAD/models/jev/06-criteria.py), read 2026-09-22</sub>

- **[tev1-4B-experimental](https://github.com/togethercomputer/tev1)** — Together AI fine-tuned Qwen3.5-4B to answer decisions with one option letter. In a paired rerun of three public Jev benchmarks it scored 50.6% on phishing against Jev 1.13's 62.9%, 93.3% on tool risk for both, and 96.3% against 100% on ticket routing. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★100+ · togethercomputer · `Py` · `choice` · call site [`evaluation/public-third-party/run.py`](https://github.com/togethercomputer/tev1/blob/HEAD/evaluation/public-third-party/run.py), read by a model 2026-11-05</sub>

- **[dspy-typesafeify](https://github.com/typesafeainate/dspy-typesafeify)** — Add a decorator for dspy Signatures that automatically uses TypeSafe where relevant <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · typesafeainate · `Py` · call site [`examples/typesafe_dspy_ticket_triage/run_demo.py`](https://github.com/typesafeainate/dspy-typesafeify/blob/HEAD/examples/typesafe_dspy_ticket_triage/run_demo.py), read 2026-09-22</sub>

- **[Jev + BigQuery + Cloud Run](https://github.com/jeffonelson/jev-bigquery-cloudrun)** — Example that classifies support tickets from SQL: a BigQuery remote function sends ticket batches to a private Cloud Run adapter, which asks Jev which team owns each ticket, whether it is urgent or blocked, and whether its resolution is supported, then returns one JSON result per ticket. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · jeffonelson · `Py` · `choice` · `noul` · call site [`support.py`](https://github.com/jeffonelson/jev-bigquery-cloudrun/blob/HEAD/support.py), read by a model 2026-12-11 · ⚠ `no licence`</sub>

- **[jev-demo](https://github.com/soyjorgepilo/jev-demo)** — Three Spanish-language demos of one pattern, Jev decides and code acts: Jira ticket triage that applies, marks for review or escalates; a pre-flight pass that flags functions before Claude explains only those; and a PR router sending each pull request to rules, Haiku or Sonnet. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · soyjorgepilo · `TS` · `choice` · `noul` · `score` · call site [`shared/jev.ts`](https://github.com/soyjorgepilo/jev-demo/blob/HEAD/shared/jev.ts), read by a model 2026-11-04 · ⚠ `one commit` `no licence` `3rd-party key`</sub>

- **[jevelry](https://github.com/backant-io/jevelry)** — CLI, TUI and library keeping questions for Jev in small files called jevels; seventeen ship, for tickets, issues, pull requests, logs, alerts and failing tests. Each answer's certainty becomes act, mark for a person, or fall back, and every decision is logged so thresholds can be tuned on outcomes. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · backant-io · `TS` · `choice` · `noul` · `score` · call site [`src/ask.ts`](https://github.com/backant-io/jevelry/blob/HEAD/src/ask.ts), read by a model 2026-11-04</sub>

- **[spring-ai-typesafe](https://spring.io/blog/2026/09/21/spring-ai-typesafe-structured-judgment)** — A community Spring AI starter bringing typed decisions to Java, with a builder API over the three question types.
  <sub>`Integration` · ★10+ · `Java` · `choice` · `score` · `noul` · call site [`examples/src/main/java/org/springaicommunity/typesafe/demo/JevQuickstart.java`](https://github.com/spring-ai-community/spring-ai-typesafe/blob/HEAD/examples/src/main/java/org/springaicommunity/typesafe/demo/JevQuickstart.java), read 2026-09-22 · ⚠ `archived`</sub>

- **[typesafe-playground](https://github.com/kavehmz/typesafe-playground)** — Interactive experiments with TypeSafe Jev, from support routing to 3D driving simulations with real AI decisions and visible sensor inputs. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · kavehmz · `JS` · call site [`demo01/server.mjs`](https://github.com/kavehmz/typesafe-playground/blob/HEAD/demo01/server.mjs), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Antigravity + Jev Skills](https://github.com/ajackti/antigravity-jev-skills)** — Agent skills where external Antigravity workers implement and fix code, Jev triages the evidence with typed questions, and independent reviewers plus a read-only Codex review check the result. Includes runners for bounded engineering tasks and for quant and risk review. <sub>(written by a model)</sub>
  <sub>`Plugin` · ajackti · `Py` · `noul` · `choice` · `score` · call site [`jev-calibrated-decisions/scripts/jev.py`](https://github.com/ajackti/antigravity-jev-skills/blob/HEAD/jev-calibrated-decisions/scripts/jev.py), read by a model 2026-12-21 · ⚠ `no licence`</sub>

- **[BizzJev](https://github.com/havietkok-sys/BizzJev)** — Experimental lab for semantic gates on customer messages: it sends the text and every active gate to Jev in one request, each gate a yes/no question, and maps the probabilities to NO, REVIEW or YES with business thresholds; a pipeline client also asks routing, urgency and cancellation. <sub>(written by a model)</sub>
  <sub>`Project` · havietkok-sys · `C#` · `choice` · `score` · `noul` · call site [`src/BizzJev.Lab/Infrastructure/TypeSafe/DecisionPipelineClient.cs`](https://github.com/havietkok-sys/BizzJev/blob/HEAD/src/BizzJev.Lab/Infrastructure/TypeSafe/DecisionPipelineClient.cs), read by a model 2026-12-26 · ⚠ `no licence`</sub>

- **[BotStory](https://github.com/Incluwin/BotStory)** — A MapleStory v83 server whose autonomous companions, residents and citizens can ask Jev for optional typed judgments: the intent of chat no classifier matched, replies to trade offers and party-quest questions, the Director's next action and training map, new character names and player reports. <sub>(written by a model)</sub>
  <sub>`Project` · Incluwin · `Java` · `choice` · `noul` · `score` · call site [`src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java`](https://github.com/Incluwin/BotStory/blob/HEAD/src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java), read by a model 2026-12-31</sub>

- **[Building with Jev and System One Models](https://github.com/apurvamisra/system_one_model_course)** — Jupyter companion to Apurva Misra's O'Reilly course on Jev: eight notebooks send choice, score and noul questions through TypeSafe's Python SDK, build a support-triage policy, ask about screenshots, rerank retrieved documents and compare two Jev versions with OpenAI's Decisions and Responses APIs. <sub>(written by a model)</sub>
  <sub>`Tutorial` · apurvamisra · `Py` · `choice` · `score` · `noul` · call site [`notebooks/01_output_types.ipynb`](https://github.com/apurvamisra/system_one_model_course/blob/HEAD/notebooks/01_output_types.ipynb), read by a model 2026-12-24 · ⚠ `one commit` `no licence`</sub>

- **[Decision model cookbook](https://github.com/cobusgreyling/decision-model-cookbook)** — Cookbook that runs a support desk end to end: each of ten messages goes to Jev as one call with eight typed questions, and a short gate in code turns the answers into route, split, block or close, with the recorded run kept in the repository. <sub>(written by a model)</sub>
  <sub>`Tutorial` · cobusgreyling · `Py` · `choice` · `noul` · `score` · call site [`cookbook/client.py`](https://github.com/cobusgreyling/decision-model-cookbook/blob/HEAD/cookbook/client.py), read by a model 2026-12-12 · ⚠ `one commit`</sub>

- **[Example: three primitives in one request](https://github.com/kydlikebtc/awesome-jev/blob/main/examples/01-three-primitives/main.py)** — A minimal first call asking a choice, a score and a noul together, annotated with the asymmetries that catch people out.
  <sub>`Snippet` · `Py` · `choice` · `score` · `noul` · call site [`examples/01-three-primitives/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/01-three-primitives/main.py), read 2026-09-22 · ⚠ `code untested`</sub>

- **[Fast decisions with Jev, slow thinking with an LLM](https://github.com/emiroberti77/jev-py-integration)** — Small support-ticket triage pipeline that explains System One and System Two: one Jev call per ticket asks three nouls (urgent, angry, needs a human) and an intent choice; plain if statements drop spam and send only urgent, angry or human-needed tickets to an LLM for a written reply. <sub>(written by a model)</sub>
  <sub>`Tutorial` · emiroberti77 · `Py` · `noul` · `choice` · call site [`code_2/app.py`](https://github.com/emiroberti77/jev-py-integration/blob/HEAD/code_2/app.py), read by a model 2026-11-24 · ⚠ `no licence`</sub>

- **[GoodHunch](https://github.com/onlydole/goodhunch)** — Deterministic-first GitHub Actions tools for maintainers: they triage security reports, check dependency updates for supply-chain risk and catch docs that drift from code changes; when plain code cannot decide, each asks Jev a few narrow yes/no questions in parallel. <sub>(written by a model)</sub>
  <sub>`Project` · onlydole · `TS` · `noul` · call site [`packages/core/src/client.ts`](https://github.com/onlydole/goodhunch/blob/HEAD/packages/core/src/client.ts), read by a model 2026-12-28</sub>

- **[grokbot-jev-skills](https://github.com/fal3/grokbot-jev-skills)** — Ten skills for Grok Bot and other agents that ask Jev through hermes-jev-skills' jev CLI, pinned by its installer behind a response check: which search results to read, how to sort a mailbox or triage support messages, whether a routine should wake the user, which transcript turns to keep. <sub>(written by a model)</sub>
  <sub>`Plugin` · fal3 · `Py` · `sh` · call site [`tools/jev_runtime.py`](https://github.com/fal3/grokbot-jev-skills/blob/HEAD/tools/jev_runtime.py), read by a model 2026-12-24</sub>

- **[Handoff Graph](https://github.com/aashish-g03/handoff-graph)** — Issue routing that remembers who hands what to whom: a learner records each handoff in a FalkorDB graph, and a router asks Jev one narrow question per candidate owner, then routes the issue, asks a second question or hands it to a human. <sub>(written by a model)</sub>
  <sub>`Project` · aashish-g03 · `Py` · `noul` · `score` · `choice` · call site [`src/handoff_graph/decide.py`](https://github.com/aashish-g03/handoff-graph/blob/HEAD/src/handoff_graph/decide.py), read by a model 2026-12-19 · ⚠ `vendor numbers`</sub>

- **[hermes-loopguard](https://github.com/DECRUX9812/hermes-loopguard)** — Hermes Agent plugin that keeps cron and kanban automations from waking a frontier model for nothing: one Jev call per item decides whether it changed, how to triage it and whether a failed task should retry, and the agent wakes only for admitted items. <sub>(written by a model)</sub>
  <sub>`Plugin` · DECRUX9812 · `Py` · `noul` · `choice` · `score` · call site [`src/hermes_loopguard/backends/typesafe.py`](https://github.com/DECRUX9812/hermes-loopguard/blob/HEAD/src/hermes_loopguard/backends/typesafe.py), read by a model 2026-12-18</sub>

- **[HF Decision Model Triage and Second Opinion App](https://github.com/hidefujimori/hf-second-opinion-triage)** — Splunk Enterprise Security app that gives a second opinion on findings beside the ES AI SOC Analyst: it sends each finding to Jev and shows a suggested disposition, such as true positive, false positive or benign, with its confidence and how often it agrees with the triage agent. <sub>(written by a model)</sub>
  <sub>`Integration` · hidefujimori · `Py` · `choice` · `score` · `noul` · call site [`app/second_opinion_triage/bin/jev_triage/jev_client.py`](https://github.com/hidefujimori/hf-second-opinion-triage/blob/HEAD/app/second_opinion_triage/bin/jev_triage/jev_client.py), read by a model 2026-12-29</sub>

- **[Intent Routing with TypeSafe's JEV Model](https://github.com/viniciusfinger/jev-intent-classification)** — Intent classifier for customer support conversations: it asks Jev, through the TypeSafe Python SDK pointed at OpenRouter, which primary intent a customer's message has, and returns the intent with its probabilities so routing stays configurable. <sub>(written by a model)</sub>
  <sub>`Project` · viniciusfinger · `Py` · `choice` · call site [`main.py`](https://github.com/viniciusfinger/jev-intent-classification/blob/HEAD/main.py), read by a model 2026-12-12 · ⚠ `no licence`</sub>

- **[Jev AI Use Cases](https://medium.com/data-science-in-your-pocket/jev-ai-use-cases-9a87d57ac3b4)** — Walks through use case after use case — agent routing, an in-agent decision layer, ticket triage — each with a concrete option set and a sample response.
  <sub>`Tutorial` · Mehul Gupta · `Py` · `choice` · ⚠ `paywall`</sub>

- **[Jev Decision Gate (BPJ)](https://github.com/f-tiger/jev-decision-gate)** — Skill, MCP server and CLI for repository maintainers that asks Jev three choice questions about each GitHub issue, its kind, affected module and whether it has enough information, and calibrates on held-out cases which suggestions may be accepted and which go to review. <sub>(written by a model)</sub>
  <sub>`Plugin` · f-tiger · `Py` · `choice` · call site [`src/jev_decision_gate/triage.py`](https://github.com/f-tiger/jev-decision-gate/blob/HEAD/src/jev_decision_gate/triage.py), read by a model 2026-12-15</sub>

- **[Jev Feedback Triage](https://github.com/danvega/jev-feedback-triage)** — Spring Boot example of the Decision API new in Spring AI 2.1: for each customer message, Jev answers whether it is urgent, which team (billing, technical or sales) should handle it, and how the customer feels. <sub>(written by a model)</sub>
  <sub>`Tutorial` · danvega · `Java` · `noul` · `choice` · `score` · call site [`src/main/java/dev/danvega/triage/FeedbackTriageApplication.java`](https://github.com/danvega/jev-feedback-triage/blob/HEAD/src/main/java/dev/danvega/triage/FeedbackTriageApplication.java), read by a model 2026-12-13 · ⚠ `one commit` `no licence`</sub>

- **[Jev Flow](https://github.com/eshitakundu/jev-flow)** — Support-triage inbox demo that asks Jev two choice questions about a fictional message, its team and its urgency, and lets a pure, tested function route it to human review, a priority queue or a standard queue; moving the threshold reroutes without a new call. <sub>(written by a model)</sub>
  <sub>`Project` · eshitakundu · `TS` · `choice` · call site [`web/src/lib/jev.server.ts`](https://github.com/eshitakundu/jev-flow/blob/HEAD/web/src/lib/jev.server.ts), read by a model 2026-12-16</sub>

- **[Jev on AI/ML API](https://docs.aimlapi.com/api-references/decision-models/typesafe/jev)** — Another gateway route, notable because its endpoint path and request envelope differ again from both the native API and Cloudflare's.
  <sub>`Integration` · `Py` · `noul` · `choice` · `score`</sub>

- **[Jev on Cloudflare Workers AI](https://developers.cloudflare.com/ai/models/typesafe/jev/)** — Workers AI binding and REST samples asking a noul, a choice and a score in one call, with the full response including per-answer confidence.
  <sub>`Integration` · `TS` · `sh` · `noul` · `choice` · `score`</sub>

- **[Jev Playground](https://github.com/haibt163/jev)** — Playground that gives Jev messy real-world input and turns it into typed judgments for application code: for example a support router where Jev picks the intent and handler, scores urgency and says whether a human is needed, and the app decides. <sub>(written by a model)</sub>
  <sub>`Tutorial` · haibt163 · `TS` · `choice` · `score` · `noul` · call site [`src/lib/jev/core/typesafe.server.ts`](https://github.com/haibt163/jev/blob/HEAD/src/lib/jev/core/typesafe.server.ts), read by a model 2027-01-02 · ⚠ `no licence`</sub>

- **[jev-guardrails](https://github.com/deepansh-saxena/jev-guardrails)** — Mock carrier support agent whose guardrails are built twice on the same 25 rules and thresholds, an LLM judge and Jev, then measured on 51 labelled cases. Jev answers in one request a noul per rule, choices of scope and desk, and allow, confirm or block for each tool call. <sub>(written by a model)</sub>
  <sub>`Benchmark` · deepansh-saxena · `Py` · `noul` · `choice` · call site [`tlife_agent/guardrails/backends/jev_backend.py`](https://github.com/deepansh-saxena/jev-guardrails/blob/HEAD/tlife_agent/guardrails/backends/jev_backend.py), read by a model 2026-11-19 · ⚠ `no licence`</sub>

- **[jev-review (cntryl)](https://github.com/cntryl/jev-review)** — Local CLI that runs typed Jev reviews of code, bug hunts, optimisations, documents and GitHub issues: for each mode it asks Jev fixed yes/no, choice and score questions, such as test strength or failure atomicity, and batches backlog triage into P0 to P3 with labels. <sub>(written by a model)</sub>
  <sub>`Project` · cntryl · `TS` · `noul` · `choice` · `score` · call site [`src/jev.ts`](https://github.com/cntryl/jev-review/blob/HEAD/src/jev.ts), read by a model 2026-12-16</sub>

- **[jev-tools](https://github.com/CMaintz/jev-tools)** — Monorepo of three Jev tools on one shared client: a guard that vets an agent's tool calls (allow, block or hold), a GitHub Action that labels, prioritises, routes and dedupes issues, and a CLI that adds typed columns to JSONL or CSV rows. Answers Jev is unsure of go to a person or an LLM. <sub>(written by a model)</sub>
  <sub>`Project` · CMaintz · `TS` · call site [`packages/triage/src/triage.ts`](https://github.com/CMaintz/jev-tools/blob/HEAD/packages/triage/src/triage.ts), read by a model 2026-12-31</sub>

- **[jev-triage](https://github.com/boldbug1/jev-triage)** — Go command-line tool that sorts messages by urgency: one Jev request per message asks a choice of kind (bug, billing, feature request, account, other), a 0–3 urgency score and a noul on whether the sender sounds frustrated. Below 0.8 category confidence a message goes to a review-by-hand list. <sub>(written by a model)</sub>
  <sub>`Project` · boldbug1 · `Go` · call site [`main.go`](https://github.com/boldbug1/jev-triage/blob/HEAD/main.go), read 2026-09-24</sub>

- **[jev-triage (danfry1)](https://github.com/danfry1/jev-triage)** — GitHub Action that triages each new issue with one Jev request: a yes/no question per existing repository label, a choice of which recent open issue it duplicates, and whether it is spam, acting only above the confidence you set; spam can be closed automatically. <sub>(written by a model)</sub>
  <sub>`Integration` · danfry1 · `TS` · `noul` · `choice` · call site [`src/main.ts`](https://github.com/danfry1/jev-triage/blob/HEAD/src/main.ts), read by a model 2026-12-16</sub>

- **[jevmcp](https://github.com/eaisdevelopment/jevmcp)** — Plugin for Claude Code and Codex that uses Jev as routine tooling across the software lifecycle: it checks code against its specs and rules, checks doc claims and triages CI failures, screening every item in seconds so the agent spends its own effort only on what Jev flags. <sub>(written by a model)</sub>
  <sub>`Plugin` · eaisdevelopment · `Py` · `choice` · `score` · `noul` · call site [`plugins/jevmcp/scripts/spec_drift.py`](https://github.com/eaisdevelopment/jevmcp/blob/HEAD/plugins/jevmcp/scripts/spec_drift.py), read by a model 2026-12-29</sub>

- **[Mastering TypeSafe Jev (companion code)](https://github.com/udooz/mastering-jev-and-kev-book)** — Companion code for a book on moving small judgments in software into Jev: every chapter ships working Python and a mini-project, building two capstones, including a triage system, on one shared decision client that asks Jev typed questions. <sub>(written by a model)</sub>
  <sub>`Tutorial` · udooz · `Py` · `noul` · `choice` · `score` · call site [`capstone-project/src/triage/jev_client.py`](https://github.com/udooz/mastering-jev-and-kev-book/blob/HEAD/capstone-project/src/triage/jev_client.py), read by a model 2026-12-16</sub>

- **[Mercury Agent](https://github.com/ms1963/Mercury-Agent-featuring-Jev)** — Self-hosted TypeScript agent platform with a CLI, a web UI, chat gateways and multi-agent workflows, plus an optional Jev decision engine reached through OpenRouter that routes tasks between models, judges risk, triages incoming messages and drives reflection. <sub>(written by a model)</sub>
  <sub>`Project` · ms1963 · `TS` · `choice` · `noul` · `score` · call site [`packages/core/src/decision/jev.ts`](https://github.com/ms1963/Mercury-Agent-featuring-Jev/blob/HEAD/packages/core/src/decision/jev.ts), read by a model 2026-12-13</sub>

- **[Relay Support Agent](https://github.com/its-bismay/relay-support)** — Multilingual customer-support agent: Jev classifies each request in the context of earlier turns and says whether a drafted reply needs human review, while retrieval finds similar past conversations and an LLM drafts the reply. <sub>(written by a model)</sub>
  <sub>`Project` · its-bismay · `Py` · `choice` · `noul` · call site [`server/app/services/jev.py`](https://github.com/its-bismay/relay-support/blob/HEAD/server/app/services/jev.py), read by a model 2027-01-02 · ⚠ `no licence`</sub>

- **[ResolveIQ-by-Jev](https://github.com/Tanish-o9/ResolveIQ-by-Jev)** — Customer-support triage hub: for each ticket it asks Jev which team should own it, how urgent it is, whether it is about a refund and whether a human should review it before any automated action, alongside PII masking and CRM enrichment. <sub>(written by a model)</sub>
  <sub>`Project` · Tanish-o9 · `Py` · `choice` · `score` · `noul` · call site [`services/jev_service.py`](https://github.com/Tanish-o9/ResolveIQ-by-Jev/blob/HEAD/services/jev_service.py), read by a model 2026-12-07</sub>

- **[Switchboard](https://github.com/gauravlahoti/Switchboard)** — IT service desk agent with a fast and a slow model: Jev decides whether a message is a real IT request, whether the person has permission and whether an action needs approval, and Gemini is called only when that reasoning is needed. <sub>(written by a model)</sub>
  <sub>`Project` · gauravlahoti · `Py` · `noul` · `choice` · `score` · call site [`app/jev.py`](https://github.com/gauravlahoti/Switchboard/blob/HEAD/app/jev.py), read by a model 2026-12-19</sub>

- **[Vonage Video API x TypeSafe Jev demo](https://github.com/Vonage-Community/demo-video-javascript-jev-starter)** — Support chat demo: Jev reads each customer message and judges sentiment, how frustrated the customer is and whether they ask for a human, and the app escalates the chat to a live Vonage video call with an employee when it should. <sub>(written by a model)</sub>
  <sub>`Tutorial` · Vonage-Community · `JS` · `choice` · `score` · `noul` · call site [`server.js`](https://github.com/Vonage-Community/demo-video-javascript-jev-starter/blob/HEAD/server.js), read by a model 2026-12-20</sub>

- **[Support-routing benchmark: 100 held-out cases](https://decisionmodelhub.com/benchmarks/support-routing)** — Compares Jev with Clef, Clef Flash, OpenAI's Decisions API and a GPT-6 Luna structured-output baseline on 100 held-out fictional support messages, each routed to one of five team labels; every case and recorded answer can be downloaded.
  <sub>`Benchmark` · DecisionModelHub · ⚠ `self-submitted`</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
