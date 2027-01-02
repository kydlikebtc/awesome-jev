# Human escalation

<sub>[awesome-jev](../../README.md) · [中文](human-escalation.zh-CN.md)</sub>

_Use calibrated confidence to decide what a person must see._

Every catalogued example of this decision — 161 of them. The same rows, with caveats, are in [the index](../../README.md#human-escalation); [the site](https://kydlikebtc.github.io/awesome-jev/?p=human-escalation&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#human-escalation): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 7 · call site 146 · wire shape 5 · example only 0 · independent reports 11 · negative results 1 · no file cited 10. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [TypeSafe AI n8n node](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai) <sub>`Plugin` · `TS` · `choice` · `noul` · `score`</sub>
- [Cookbook: Classification using confidence](https://docs.typesafe.ai/cookbooks/classification_using_confidence) <sub>`Official docs` · `Py` · `choice`</sub>
- [Cookbook: Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check) <sub>`Official docs` · `Py` · `choice`</sub>
- [Cookbook: Knowledge graph entity alignment](https://docs.typesafe.ai/cookbooks/entity_alignment) <sub>`Official docs` · `Py` · `score`</sub>
- [Cookbook: Self-consistency with choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook) <sub>`Official docs` · `Py` · `choice`</sub>
- [Cookbook: Self-consistency with nouls](https://docs.typesafe.ai/cookbooks/consistency_noul_cookbook) <sub>`Official docs` · `Py` · `noul`</sub>
- [Pattern: Confidence-gated routing](https://docs.typesafe.ai/patterns/confidence-routing) <sub>`Official docs` · `Py`</sub>
- [Confidence](https://docs.typesafe.ai/confidence) <sub>`Official docs`</sub>

## Examples in this repository

Code under this repository's [`examples/`](../../examples/) filed under this pattern. Each is also listed below, with its summary; [the examples' README](../../examples/README.md) says how far they have been checked.

- [Example: confidence-gated escalation](../../examples/02-confidence-gate/main.py) <sub>`Snippet` · `Py` · `choice` · ⚠ `code untested`</sub>

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](../benchmarks.md) sets every benchmark's measurement side by side.

- **[TypeSafe AI n8n node](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai)** ⭐ — TypeSafe's own n8n community node. Evaluate asks Jev typed questions about each item and adds the answers; Route sends each item to an output by one answer, with a fallback output for low-confidence choices and an uncertain one between two noul thresholds. AI Agents can use it as a tool. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · typesafe-ai · `TS` · `choice` · `noul` · `score` · call site [`nodes/TypeSafeAi/api.ts`](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai/blob/HEAD/nodes/TypeSafeAi/api.ts), read by a model 2026-11-04</sub>

- **[Cookbook: Classification using confidence](https://docs.typesafe.ai/cookbooks/classification_using_confidence)** ⭐ — Classifies annual reports into 75 industry groups, then reads the answer's own confidence to decide whether to report that group or the broader division above it.
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check)** ⭐ — Catches wrong or invented citations against the source document with one Choice, using its confidence to flag borderline cases for review.
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Knowledge graph entity alignment](https://docs.typesafe.ai/cookbooks/entity_alignment)** ⭐ — Decides which of 450 candidate pairs from two product catalogues describe the same thing, with one Score whose three levels are the three available actions.
  <sub>`Official docs` · `Py` · `score`</sub>

- **[Cookbook: Self-consistency with choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook)** ⭐ — Adds an explicit "uncertain" outcome to moderation decisions and measures label agreement against the share of actions taken automatically.
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Self-consistency with nouls](https://docs.typesafe.ai/cookbooks/consistency_noul_cookbook)** ⭐ — Routes uncertain probabilities to human review while keeping the underlying noul values visible rather than collapsing them to a label.
  <sub>`Official docs` · `Py` · `noul`</sub>

- **[Pattern: Confidence-gated routing](https://docs.typesafe.ai/patterns/confidence-routing)** ⭐ — Treat confidence as a second axis: the answer tells you what, the confidence tells you whether to act on it.
  <sub>`Official docs` · `Py`</sub>

- **[Confidence](https://docs.typesafe.ai/confidence)** ⭐ — How Choice and Score confidence is derived from probabilities, how Noul differs, and how to tune thresholds for the question and application.
  <sub>`Official docs`</sub>

- **[Airflow LLMBranchOperator with Jev](https://airflow.apache.org/docs/apache-airflow-providers-common-ai/stable/index.html)** — Turns downstream task ids into a choice option set, with a minimum-confidence gate that routes uncertain runs to a human.
  <sub>`Integration` · ★10k+ · `Py` · `choice`</sub>

- **[Composio TypeSafe provider](https://github.com/ComposioHQ/composio/tree/next/python/providers/typesafe)** — Compiles a tool catalogue into questions and reconstructs tool calls from the answers, with typed errors for abstention and confirmation-required cases.
  <sub>`Project` · ★10k+ · `Py` · `choice` · call site [`python/providers/typesafe/composio_typesafe/provider.py`](https://github.com/ComposioHQ/composio/blob/HEAD/python/providers/typesafe/composio_typesafe/provider.py), read 2026-09-22</sub>

- **[Inbox Zero: seven email decisions](https://github.com/elie222/inbox-zero)** — Seven distinct email decisions, each with its own separately chosen threshold, falling back to the normal LLM on any error.
  <sub>`Project` · ★10k+ · `TS` · `choice` · `noul` · call site [`apps/web/utils/decision-model/decision-model.ts`](https://github.com/elie222/inbox-zero/blob/HEAD/apps/web/utils/decision-model/decision-model.ts), read by a model 2026-11-05</sub>

- **[AgentRun](https://github.com/parcha-ai/agentrun)** — Open-source platform that runs Claude Code, Codex, OpenCode or pi agents with learning, durable runs and a control plane; its typed workflows add Jev judge steps (choice, noul, score, box) whose answers and confidence decide whether a case goes on, back to an agent, or to review. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · parcha-ai · `TS` · `choice` · `noul` · `score` · call site [`packages/jev/src/index.ts`](https://github.com/parcha-ai/agentrun/blob/HEAD/packages/jev/src/index.ts), read by a model 2026-11-26</sub>

- **[agent-router](https://github.com/nidhi-singh02/agent-router)** — CLI that picks the coding agent, model and effort for a task and starts it in Herdr: fixed rules filter by quota and a 40% reserve on shared accounts, Jev ranks the rest and picks the effort, and an unsure pick on a consequential task goes back to you. Cursor, Claude Code, Codex or OpenCode. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · nidhi-singh02 · `TS` · call site [`packages/router/src/semantic/typesafe-client.ts`](https://github.com/nidhi-singh02/agent-router/blob/HEAD/packages/router/src/semantic/typesafe-client.ts), read 2026-09-22</sub>

- **[jev-align](https://github.com/sutro-sh/jev-align)** — Builds calibrated decision functions from human feedback.
  <sub>`Project` · ★100+ · sutro-sh · `Py` · call site [`src/jev_align/jev.py`](https://github.com/sutro-sh/jev-align/blob/HEAD/src/jev_align/jev.py), read 2026-09-22</sub>

- **[Jev-Code-Reviewer](https://github.com/egma-ai/jev-code-reviewer)** — Local reviewer for coding agents' pull requests: each change is classified P0, P1 or P2 by Jev choices against a written priority policy, and only P0 changes are shown by default. Posts nothing to GitHub. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · egma-ai · `JS` · `choice` · call site [`src/providers.mjs`](https://github.com/egma-ai/jev-code-reviewer/blob/HEAD/src/providers.mjs), read by a model 2026-10-24</sub>

- **[jev-forge](https://github.com/zwliJay/jev-forge)** — Not Jev: a toolkit that synthesizes decision data, trains and calibrates small candidate scorers (JevForge-0.8B) and serves them behind a Jev-compatible API, first for picking the next click or form control on a web page. Its benchmark sends the same held-out choice, noul and score questions to Jev. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · zwlijay · `Py` · cited file [`jevforge/bench_jev.py`](https://github.com/zwliJay/jev-forge/blob/HEAD/jevforge/bench_jev.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[jev-review](https://github.com/devagrawal09/jev-review)** — Pre-screens code review with Jev to surface high-risk changes for a more expensive model or a person, with a local dashboard.
  <sub>`Project` · ★100+ · `TS` · `choice` · `score` · `noul` · call site [`src/review/codebase-judgments.ts`](https://github.com/devagrawal09/jev-review/blob/HEAD/src/review/codebase-judgments.ts), read 2026-09-22</sub>

- **[neurolink](https://github.com/juspay/neurolink)** — The pipe layer of an AI nervous system: one interface connecting provider neurons to an application, across three inference types — generate, stream, and decide. Decide returns typed, calibrated judgments (boolean/choice/score) via TypeSafe Jev or the open-weights Laya, not text.
  <sub>`Plugin` · ★100+ · juspay · `TS` · call site [`src/lib/providers/typesafe.ts`](https://github.com/juspay/neurolink/blob/HEAD/src/lib/providers/typesafe.ts), read 2026-09-22</sub>

- **[smithers](https://github.com/smithersai/smithers)** — Workflow framework that maintains a codebase from TypeScript flow files. Its flows ask Jev, via the Vercel AI Gateway, which route a TODO takes (implement, bug, feature or close) and what a GitHub issue needs before a coding agent takes it; only code changes are claimed, the rest wait for a person. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · smithersai · `TS` · `choice` · call site [`packages/smithers/agent/model/src/Evaluator.ts`](https://github.com/smithersai/smithers/blob/HEAD/packages/smithers/agent/model/src/Evaluator.ts), read by a model 2026-11-05</sub>

- **[/slopgap](https://github.com/OptikToolsGit/Slopgap)** — Supervisor skill for coding agents that runs about 225 fast Jev checks on the agent's live thinking, chat and tool calls, flags drift to a separate monitor chat, and nudges, stops or logs an agent that misbehaves. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · OptikToolsGit · `JS` · `noul` · `choice` · `score` · call site [`slopgap/skill/scripts/slopgap_config.mjs`](https://github.com/OptikToolsGit/Slopgap/blob/HEAD/slopgap/skill/scripts/slopgap_config.mjs), read by a model 2026-12-18</sub>

- **[awesome-jev](https://github.com/daftAI2026/awesome-jev)** — TypeSafe System One / Jev community directory — GitHub projects & posts around typed decisions (typesafe.ai)
  <sub>`Project` · ★10+ · daftai2026 · `TS` · call site [`scripts/jev-client.ts`](https://github.com/daftAI2026/awesome-jev/blob/HEAD/scripts/jev-client.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[captaincore](https://github.com/CaptainCore/captaincore)** — 👨🏽‍💻 CaptainCore is a command line application for automating WordPress maintenance. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · captaincore · `Go` · call site [`typesafe/client.go`](https://github.com/CaptainCore/captaincore/blob/HEAD/typesafe/client.go), read 2026-09-22</sub>

- **[Connect Tycoon](https://github.com/wonseokjung/connect-tycoon)** — Korean company simulator for training a decision model by reinforcement learning: every department decision (refunds, stock, support, fraud) is a choice question in Jev's request shape, and OpenRouterJev can seat the real Jev in the boss's chair to compare or log training data. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · wonseokjung · `Py` · `choice` · call site [`connect_tycoon/jev.py`](https://github.com/wonseokjung/connect-tycoon/blob/HEAD/connect_tycoon/jev.py), read by a model 2026-12-11</sub>

- **[discern](https://github.com/doeixd/discern)** — Craft Type-Safe Uncertainty-aware semantic pattern matching, control flow, and smart procedures for Effect DecisionModel and Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · doeixd · `TS` · call site [`examples/headline.ts`](https://github.com/doeixd/discern/blob/HEAD/examples/headline.ts), read 2026-09-22</sub>

- **[dspy-typesafeify](https://github.com/typesafeainate/dspy-typesafeify)** — Add a decorator for dspy Signatures that automatically uses TypeSafe where relevant <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · typesafeainate · `Py` · call site [`examples/typesafe_dspy_ticket_triage/run_demo.py`](https://github.com/typesafeainate/dspy-typesafeify/blob/HEAD/examples/typesafe_dspy_ticket_triage/run_demo.py), read 2026-09-22</sub>

- **[Gatekeeper](https://github.com/AgriciDaniel/gatekeeper)** — Claude Code hook that decides which agent or skill should handle a prompt before the AI picks one: YAML rulebooks settle what code can, Jev answers which handler owns the rest as a Choice, and confidence bands turn that into route, suggest, confirm, escalate, block or allow. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · AgriciDaniel · `Py` · `choice` · `noul` · call site [`gatekeeper/jev.py`](https://github.com/AgriciDaniel/gatekeeper/blob/HEAD/gatekeeper/jev.py), read by a model 2026-11-01</sub>

- **[Git Ontology Agent](https://github.com/gogoymh/git-ontology-agent)** — Agent that runs each request on its own Git branch with an ontology of dependencies: a decision model, Jev in its examples, judges whether a new message supplements, corrects, cancels or is independent of the work in progress, which request it is about, and which value to keep in a conflict. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · gogoymh · `Py` · `choice` · `noul` · call site [`goa/agent.py`](https://github.com/gogoymh/git-ontology-agent/blob/HEAD/goa/agent.py), read by a model 2026-12-04</sub>

- **[james_library](https://github.com/topherchris420/james_library)** — R.A.I.N. Lab is an experimental scientific-agent architecture that separates fast local judgment, independent probabilistic evaluation, multi-agent deliberation, evidence, and authorization into distinct computational layers.🐙(Predates Karpathy's AutoResearch) <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · topherchris420 · `Rs` · call site [`james_library/judgment/typesafe.py`](https://github.com/topherchris420/james_library/blob/HEAD/james_library/judgment/typesafe.py), read 2026-09-24 · ⚠ `archived`</sub>

- **[Jev tutorial (FastCampus)](https://github.com/teddylee777/fastcampus-jev)** — Korean course that attaches Jev to a DeepAgents (LangGraph) agent through OpenRouter, with 13 notebooks and a sample app: Jev picks tools, acts as a guardrail and gates risky actions, while the LLM does the talking. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · teddylee777 · `Py` · `choice` · `noul` · `score` · call site [`jev_agent/jev.py`](https://github.com/teddylee777/fastcampus-jev/blob/HEAD/jev_agent/jev.py), read by a model 2026-12-11</sub>

- **[jev-agent-skill-router](https://github.com/GodsBoy/jev-agent-skill-router)** — Typed, confidence-aware agent skill routing with TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · godsboy · `Py` · call site [`src/jev_router/transport.py`](https://github.com/GodsBoy/jev-agent-skill-router/blob/HEAD/src/jev_router/transport.py), read 2026-09-22</sub>

- **[jev-apply](https://github.com/theadaply/jev-apply)** — Job-application skill for CLI agents with a memory of your answers: Jev picks which saved answer fills each field of a Greenhouse, Ashby or Lever form, with an explicit none-of-these exit, and below a confidence threshold the field goes back to you instead of being guessed. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · theadaply · `JS` · `choice` · `noul` · call site [`src/jev/client.mjs`](https://github.com/theadaply/jev-apply/blob/HEAD/src/jev/client.mjs), read by a model 2026-11-03</sub>

- **[jev-benchmarks](https://github.com/AbdelStark/jev-benchmarks)** — Probability-aware evaluation for typed decision models: calibration, selective risk, latency, and reproducible benchmarks. <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · abdelstark · `Py` · call site [`src/jev_benchmarks/adapters/jev.py`](https://github.com/AbdelStark/jev-benchmarks/blob/HEAD/src/jev_benchmarks/adapters/jev.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-browse](https://github.com/danielnc/jev-browse)** — Helpers for browser-harness that let Claude Code or Codex hand off a whole website sub-task in one fast_run call, with each step decided by Jev and a typed reason returned when it must stop. A port of browser-use/jev-ultrafast; the author reports 1.6–3.0x faster and 2.1–5.3x cheaper runs. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · danielnc · `Py` · call site [`jev_browse/config.py`](https://github.com/danielnc/jev-browse/blob/HEAD/jev_browse/config.py), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[jev-calibrate](https://github.com/smkrv/jev-calibrate)** — Calibrate Jev questions against your own labels: tune criteria on labelled examples, confirm on a held-out set, get a verdict per question. Unofficial. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · smkrv · `TS` · call site [`src/client.ts`](https://github.com/smkrv/jev-calibrate/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[jev-call-router](https://github.com/rayanweragala/jev-call-router)** — TypeScript service between a PBX such as Asterisk and call destinations: Jev classifies what a caller says into routes you define, and the service maps each answer to an explicit call action, so Jev never controls the PBX itself. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · rayanweragala · `TS` · `choice` · call site [`src/jev.ts`](https://github.com/rayanweragala/jev-call-router/blob/HEAD/src/jev.ts), read by a model 2026-12-11</sub>

- **[jev-dspy-lab](https://github.com/jmanhype/jev-dspy-lab)** — Reproducible calibration and selective-risk benchmarks for Jev/TypeSafe decisions in DSPy workflows <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · jmanhype · `Py` · call site [`src/jev_dspy_lab/live.py`](https://github.com/jmanhype/jev-dspy-lab/blob/HEAD/src/jev_dspy_lab/live.py), read 2026-09-22</sub>

- **[jev-engineering](https://github.com/eugeniughelbur/jev-engineering)** — Claude Code PreToolUse gate: regex hard rules and a read-only allowlist first, then one Noul and one Choice decide allow, ask or deny, so clearly safe commands skip the permission prompt. Codex, Cursor and OpenCode adapters, plus a review-router GitHub Action.
  <sub>`Plugin` · ★10+ · eugeniughelbur · `Py` · `noul` · `choice` · call site [`jev_gate.py`](https://github.com/eugeniughelbur/jev-engineering/blob/HEAD/jev_gate.py), read 2026-09-28 · ⚠ `self-submitted`</sub>

- **[jev-handson](https://github.com/jkf87/jev-handson)** — Korean hands-on lectures on wiring Jev into Claude Code, Codex and OpenClaw. The lecture 2 message router asks in one request a choice of route (chat, task, unclear or spam), a choice of worker (Codex, Claude Code, a scheduler, a GPU server or none) and a noul on whether a person must confirm first. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · jkf87 · `JS` · `choice` · `noul` · call site [`02_라우터/code/mini/router.mjs`](https://github.com/jkf87/jev-handson/blob/HEAD/02_%EB%9D%BC%EC%9A%B0%ED%84%B0/code/mini/router.mjs), read by a model 2026-11-12 · ⚠ `no licence`</sub>

- **[jev-harness](https://github.com/AntonioCoppe/jev-harness)** — Decision harness for TypeSafe Jev — confidence gates, shadow mode, recipes, and evals. Claude CLI 48.9s → Jev 1.3s on the same row-filter job. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · antoniocoppe · `TS` · call site [`demos/proof/row-filter/run.ts`](https://github.com/AntonioCoppe/jev-harness/blob/HEAD/demos/proof/row-filter/run.ts), read 2026-09-22</sub>

- **[jev-judge-mcp](https://github.com/PyModel/jev-judge-mcp)** — Typed judgment tools for MCP agents. TypeSafe's Jev model as verify, screen, find, classify, rerank, decide, compare, extract, review, gate, and score: the model judges, policy decides auto, review, or escalate. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · pymodel · `Py` · call site [`src/jev_judge_mcp/domain/questions.py`](https://github.com/PyModel/jev-judge-mcp/blob/HEAD/src/jev_judge_mcp/domain/questions.py), read 2026-09-24</sub>

- **[jev-mcp](https://github.com/legostin/jev-mcp)** — MCP server that lets Claude Code, Codex and other agents drive a real Chrome browser: Jev answers choices, nouls and scores, such as which element is the departure-city input or whether a click worked; it acts when sure, retries reversible steps and asks the agent before anything irreversible. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · legostin · `TS` · `choice` · `noul` · `score` · call site [`src/core/jev/client.ts`](https://github.com/legostin/jev-mcp/blob/HEAD/src/core/jev/client.ts), read by a model 2026-11-09</sub>

- **[Jev-Moderation-Bot](https://github.com/brainstormity/S1-Discord-Moderator)** — A Discord moderation bot: a Choice tiers each message while a Noul carries ban urgency, and an admin pardon is fed back as a safe precedent in later requests.
  <sub>`Project` · ★10+ · brainstormity · `Py` · `choice` · `noul` · call site [`typesafe/__init__.py`](https://github.com/brainstormity/S1-Discord-Moderator/blob/HEAD/typesafe/__init__.py), read 2026-09-22</sub>

- **[jev-phishing-bench](https://github.com/anisselbd/jev-phishing-bench)** — Jev (TypeSafe) vs Claude Haiku 4.5 on 2 000 phishing emails: accuracy, calibration, latency, cost. Reproducible benchmark. <sub>(earlier upstream description)</sub>
  <sub>`Benchmark` · ★10+ · anisselbd · `Py` · call site [`run_jev.py`](https://github.com/anisselbd/jev-phishing-bench/blob/HEAD/run_jev.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jeval](https://github.com/rlaope/jeval)** — Measures what your Jev classifier's confidence is really worth, and sets the human hand-off line from what a mistake costs. <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · rlaope · `Py` · call site [`jeval/collect.py`](https://github.com/rlaope/jeval/blob/HEAD/jeval/collect.py), read 2026-09-24</sub>

- **[jevalyn](https://github.com/Ray-Hughes/jevalyn)** — The decision layer for your Rails app. A Rails-native wrapper around TypeSafe's Jev System One API: typed, calibrated decisions in your control flow. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · ray-hughes · `Rb` · call site [`lib/jevalyn/configuration.rb`](https://github.com/Ray-Hughes/jevalyn/blob/HEAD/lib/jevalyn/configuration.rb), read 2026-09-22</sub>

- **[jevcal](https://github.com/abhixhek/jevcal)** — Calibrate, threshold and drift-check a decision model against an LLM teacher instead of guessing a cutoff.
  <sub>`Project` · ★10+ · abhixhek · `Py` · call site [`src/jevcal/providers/typesafe.py`](https://github.com/abhixhek/jevcal/blob/HEAD/src/jevcal/providers/typesafe.py), read 2026-09-22</sub>

- **[jevelry](https://github.com/backant-io/jevelry)** — CLI, TUI and library keeping questions for Jev in small files called jevels; seventeen ship, for tickets, issues, pull requests, logs, alerts and failing tests. Each answer's certainty becomes act, mark for a person, or fall back, and every decision is logged so thresholds can be tuned on outcomes. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · backant-io · `TS` · `choice` · `noul` · `score` · call site [`src/ask.ts`](https://github.com/backant-io/jevelry/blob/HEAD/src/ask.ts), read by a model 2026-11-04</sub>

- **[jevflow](https://github.com/Mawfyy/jevflow)** — Probabilistic AI decisions as composable backend primitives — typed judgments (noul/score/choice), deterministic thresholds, and explainable workflows. Powered by TypeSafe's Jev, provider-agnostic. <sub>(upstream description)</sub>
  <sub>`Integration` · ★10+ · mawfyy · `TS` · call site [`packages/provider-jev/src/index.ts`](https://github.com/Mawfyy/jevflow/blob/HEAD/packages/provider-jev/src/index.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jevintegration for SAP Commerce](https://github.com/emenowicz/jev-sap-commerce)** — SAP Commerce extension: Jev answers four nouls per product review (abusive, spam, personal data, on topic) so code approves or rejects only past your thresholds, and choices suggest categories, level by level down the tree, and attribute values; anything unsure stays with a person. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · emenowicz · `Java` · `noul` · `choice` · call site [`jevintegration/src/org/jevintegration/JevClient.java`](https://github.com/emenowicz/jev-sap-commerce/blob/HEAD/jevintegration/src/org/jevintegration/JevClient.java), read by a model 2026-11-08</sub>

- **[Jevline](https://github.com/tsale/jevline)** — Scopes an incident from security telemetry: from one confirmed-malicious process, it asks Jev of every process, account, host, address or domain the logs link to whether it belongs to the same incident, and follows what joins round by round. Answers near the threshold are marked for analyst review. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · tsale · `TS` · `noul` · call site [`engine/src/jev.ts`](https://github.com/tsale/jevline/blob/HEAD/engine/src/jev.ts), read by a model 2026-10-31</sub>

- **[jevmory](https://github.com/romiluz13/jevmory)** — Local memory for coding agents: hooks store what sessions actually said as verbatim quotes, and jevmory audit asks Jev, for each line of a MEMORY.md, whether stored evidence supports or contradicts it, marking it keep, stale, wrong or unsupported. Python standard library, SQLite; grading is opt-in. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · romiluz13 · `Py` · call site [`jevmory/cli.py`](https://github.com/romiluz13/jevmory/blob/HEAD/jevmory/cli.py), read 2026-09-22</sub>

- **[jevotron](https://github.com/ai4curation/jevotron)** — Command-line field-level anomaly detection for CSV, JSON, text, SQLite and DuckDB: Jev labels each field of each entry NORMAL or ANOMALY, or with your own classes, given optional guidance and exemplars, and the output is a review queue sorted by confidence. SQLite caching reuses past answers. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · ai4curation · `Py` · `choice` · call site [`src/jevotron/client.py`](https://github.com/ai4curation/jevotron/blob/HEAD/src/jevotron/client.py), read by a model 2026-11-03</sub>

- **[jevwire](https://github.com/Brainwires/jevwire)** — Jev decision layer for agents: MCP server, embeddable DecisionModel library, and an escalate-only Claude Code plugin (TypeSafe AI's Jev) <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · brainwires · `TS` · call site [`src/jev/client.ts`](https://github.com/Brainwires/jevwire/blob/HEAD/src/jev/client.ts), read 2026-09-22</sub>

- **[laya-opencv](https://github.com/uu889/laya-opencv)** — Local workbench and installer (Windows, Linux) for decision models. Inspection recipes turn OpenCV measurements into rule checks, then ask Choice, Noul and Score questions of local Laya, TypeSafe's Jev or aiask.me; disagreements and low-confidence answers are flagged for review. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · uu889 · `Py` · `choice` · `noul` · `score` · call site [`app/launcher.py`](https://github.com/uu889/laya-opencv/blob/HEAD/app/launcher.py), read by a model 2026-11-05</sub>

- **[OpenJev for opencode](https://github.com/darwintechlab/openjev)** — opencode plugin that gives the agent Jev as tools (jev_choice, jev_noul, jev_score, jev_ask) for the small decisions it would otherwise ask an LLM, such as whether a command is safe or which team gets a ticket. Each answer comes with a gate that acts when confident and escalates when not. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · darwintechlab · `TS` · `choice` · `noul` · `score` · call site [`src/client.ts`](https://github.com/darwintechlab/openjev/blob/HEAD/src/client.ts), read by a model 2026-11-13</sub>

- **[Orchvia](https://github.com/masonlee39/orchvia)** — Runs Claude Code and Codex agents as a team from your own application. Its optional routing layer asks a pluggable judge, Jev or plain rules, typed Choice, Noul and Score questions about which agent takes a request; below 0.85 confidence or a 0.2 margin the proposal waits for a person. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · masonlee39 · `Py` · `choice` · `noul` · `score` · call site [`python/src/orchvia/routing.py`](https://github.com/masonlee39/orchvia/blob/HEAD/python/src/orchvia/routing.py), read by a model 2026-11-05</sub>

- **[pi-quiet-ask](https://github.com/HyunjunJeon/pi-quiet-ask)** — TypeSafe Jev as the pi coding agent's quiet decision layer <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · hyunjunjeon · `TS` · call site [`bench/src/jev_bench/providers/jev.py`](https://github.com/HyunjunJeon/pi-quiet-ask/blob/HEAD/bench/src/jev_bench/providers/jev.py), read 2026-09-22</sub>

- **[poorjev](https://github.com/rupeshpoojary9/poorjev)** — Open-source, local Jev alternative: a System One decision layer with provably calibrated confidence (ECE 0.170→0.071). Typed decisions, runs offline, no API key, no waitlist. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · rupeshpoojary9 · `Py` · cited file [`crossbench/jev_client.py`](https://github.com/rupeshpoojary9/poorjev/blob/HEAD/crossbench/jev_client.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[solvi](https://github.com/solvi-ai/solvi)** — Python runtime with a System One API adapter: Jev, an LLM or a local checkpoint proposes typed answers; hard checks, rules and calibrated thresholds decide, abstain or escalate to a person, and every decision is a hash-chained replayable trace.
  <sub>`SDK` · ★10+ · mxkuzn · `Py` · `choice` · `noul` · call site [`src/solvi/core/deciders/systemone.py`](https://github.com/solvi-ai/solvi/blob/HEAD/src/solvi/core/deciders/systemone.py), read 2026-10-23 · ⚠ `self-submitted`</sub>

- **[toolgate](https://github.com/RiskAverseTech/toolgate)** — Open auto mode for AI agents — a calibrated tool-call firewall powered by TypeSafe Jev. Ships as a Claude Code hook <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · ★10+ · riskaversetech · `TS` · call site [`src/backends/typesafe.ts`](https://github.com/RiskAverseTech/toolgate/blob/HEAD/src/backends/typesafe.ts), read 2026-09-22</sub>

- **[assay-001](https://github.com/jourdanlabs/assay-001)** — ASSAY-001: independent, pre-registered verification of TypeSafe Jev's calibration and type-safety claims. Split verdict, published in full. <sub>(upstream description)</sub>
  <sub>`Project` · jourdanlabs · `Py` · call site [`harness/run.py`](https://github.com/jourdanlabs/assay-001/blob/HEAD/harness/run.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[BizzJev](https://github.com/havietkok-sys/BizzJev)** — Experimental lab for semantic gates on customer messages: it sends the text and every active gate to Jev in one request, each gate a yes/no question, and maps the probabilities to NO, REVIEW or YES with business thresholds; a pipeline client also asks routing, urgency and cancellation. <sub>(written by a model)</sub>
  <sub>`Project` · havietkok-sys · `C#` · `choice` · `score` · `noul` · call site [`src/BizzJev.Lab/Infrastructure/TypeSafe/DecisionPipelineClient.cs`](https://github.com/havietkok-sys/BizzJev/blob/HEAD/src/BizzJev.Lab/Infrastructure/TypeSafe/DecisionPipelineClient.cs), read by a model 2026-12-26 · ⚠ `no licence`</sub>

- **[Callpoint](https://github.com/rcmeadow/callpoint)** — Incident decision-support demo where the model judges and code decides: Jev rates every response option against every weighted goal and checks the hard rules, plain code ranks the options, and each new fact re-asks the questions until the call is clear or too close to make. <sub>(written by a model)</sub>
  <sub>`Project` · rcmeadow · `TS` · `score` · `noul` · call site [`src/server/jev.ts`](https://github.com/rcmeadow/callpoint/blob/HEAD/src/server/jev.ts), read by a model 2026-12-08</sub>

- **[Croma + TypeSafe AI](https://github.com/croma-labs/croma-jev)** — GovTech hackathon template that reads official Colombian records, such as court rulings and contracts, one by one: Jev answers yes/no questions about each with a probability, visible rules decide the action, and unsure cases go to a person. <sub>(written by a model)</sub>
  <sub>`Project` · croma-labs · `TS` · `noul` · call site [`src/lib/jev.ts`](https://github.com/croma-labs/croma-jev/blob/HEAD/src/lib/jev.ts), read by a model 2027-01-01</sub>

- **[daf-jev](https://github.com/docxology/daf-jev)** — daf-jev: composable Python toolkit for TypeSafe's Jev (System One) decision API — question builders, confidence gates, evaluator, calibration, CLI, MCP server, agent skill <sub>(upstream description)</sub>
  <sub>`Plugin` · docxology · `Py` · call site [`src/daf_jev/client.py`](https://github.com/docxology/daf-jev/blob/HEAD/src/daf_jev/client.py), read 2026-09-22</sub>

- **[Decision model cookbook](https://github.com/cobusgreyling/decision-model-cookbook)** — Cookbook that runs a support desk end to end: each of ten messages goes to Jev as one call with eight typed questions, and a short gate in code turns the answers into route, split, block or close, with the recorded run kept in the repository. <sub>(written by a model)</sub>
  <sub>`Tutorial` · cobusgreyling · `Py` · `choice` · `noul` · `score` · call site [`cookbook/client.py`](https://github.com/cobusgreyling/decision-model-cookbook/blob/HEAD/cookbook/client.py), read by a model 2026-12-12 · ⚠ `one commit`</sub>

- **[decision-models-lab](https://github.com/shashikantdev3/decision-models-lab)** — Learning lab on decision models through OpenRouter's decisions API, with Jev and Microsoft Decision-1 side by side. The hello-world triages a ticket in one call, asking whether it is urgent (noul), which team gets it (choice) and how severe it is (score); later steps escalate unsure cases to Claude. <sub>(written by a model)</sub>
  <sub>`Tutorial` · shashikantdev3 · `JS` · `noul` · `choice` · `score` · call site [`examples/hello-world/hello.mjs`](https://github.com/shashikantdev3/decision-models-lab/blob/HEAD/examples/hello-world/hello.mjs), read by a model 2026-11-14</sub>

- **[DecisionOps](https://github.com/ellisgeeker/DecisionOps)** — Reliability toolkit for decision models such as Jev: before go-live it measures calibration and certifies a confidence threshold, and after go-live it routes each decision with that certificate, escalating the rest to an LLM or a person, samples an audit set, watches for drift and recertifies. <sub>(written by a model)</sub>
  <sub>`Project` · ellisgeeker · `Py` · call site [`src/decisionops/adapters/jev.py`](https://github.com/ellisgeeker/DecisionOps/blob/HEAD/src/decisionops/adapters/jev.py), read by a model 2026-12-29</sub>

- **[Deterministic Voice IVR](https://github.com/nayeemrahman13/voice-ivr)** — Voice phone menus for Pipecat pipelines: callers speak or press digits, Jev classifies their intent with probabilities and can extract details with noul and choice questions, and text-to-speech reads only approved scripts or hands open-ended branches to a person or agent. <sub>(written by a model)</sub>
  <sub>`Integration` · nayeemrahman13 · `TS` · `choice` · `noul` · call site [`lib/jev.ts`](https://github.com/nayeemrahman13/voice-ivr/blob/HEAD/lib/jev.ts), read by a model 2026-12-14 · ⚠ `no licence`</sub>

- **[Doorman (jev-bouncer)](https://github.com/farahabuhmaidan/jev-bouncer)** — Attention filter for work pings: each Slack DM, email, calendar change or failed CI run becomes one event, Jev answers a few small judgments about it, and plain code decides whether to interrupt, batch, delegate or drop it; an LLM only writes replies and the digest. <sub>(written by a model)</sub>
  <sub>`Project` · farahabuhmaidan · `Py` · `choice` · `score` · `noul` · call site [`pipeline/jev.py`](https://github.com/farahabuhmaidan/jev-bouncer/blob/HEAD/pipeline/jev.py), read by a model 2026-12-30</sub>

- **[dsh-jev-advisor](https://github.com/gordan-code/dsh-jev-advisor)** — DeepSeek Harness plugin that shows you, not the agent, a Jev second opinion: a recommended option with probabilities for the agent's multiple-choice questions, allow once or reject with a risk score for tool approvals, and readiness for plans. Nothing reaches the harness until you adopt it. <sub>(written by a model)</sub>
  <sub>`Plugin` · gordan-code · `JS` · `choice` · `noul` · `score` · call site [`src/index.js`](https://github.com/gordan-code/dsh-jev-advisor/blob/HEAD/src/index.js), read by a model 2026-11-18</sub>

- **[dsh-jev-goal-judge](https://github.com/kittimzhe/dsh-jev-goal-judge)** — Progress check between DeepSeek Harness goal rounds: Jev judges whether the goal is achieved, how much progress the round made, whether the agent hit the same obstacle again and which action fits next, so the harness stops or steers instead of burning rounds on a counter. <sub>(written by a model)</sub>
  <sub>`Plugin` · kittimzhe · `TS` · `noul` · `score` · `choice` · call site [`src/config.ts`](https://github.com/kittimzhe/dsh-jev-goal-judge/blob/HEAD/src/config.ts), read by a model 2026-12-20</sub>

- **[Edward](https://github.com/VeridicalTech/Edward)** — Supervisor for coding agents that run unattended: rules watch the event stream, and a probe battery asks Jev, in one batched request of choices, whether the agent's trajectory still looks right; code then lets it go on, pauses, cancels or blocks it, with a signed receipt for each decision. <sub>(written by a model)</sub>
  <sub>`Project` · VeridicalTech · `Py` · `choice` · `noul` · call site [`edward/backends.py`](https://github.com/VeridicalTech/Edward/blob/HEAD/edward/backends.py), read by a model 2026-11-09</sub>

- **[Example: confidence-gated escalation](https://github.com/kydlikebtc/awesome-jev/blob/main/examples/02-confidence-gate/main.py)** — Routing with an act-or-escalate gate, where the policy function is deliberately left unimplemented because the thresholds are yours to choose.
  <sub>`Snippet` · `Py` · `choice` · call site [`examples/02-confidence-gate/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/02-confidence-gate/main.py), read 2026-09-22 · ⚠ `code untested`</sub>

- **[Fast decisions with Jev, slow thinking with an LLM](https://github.com/emiroberti77/jev-py-integration)** — Small support-ticket triage pipeline that explains System One and System Two: one Jev call per ticket asks three nouls (urgent, angry, needs a human) and an intent choice; plain if statements drop spam and send only urgent, angry or human-needed tickets to an LLM for a written reply. <sub>(written by a model)</sub>
  <sub>`Tutorial` · emiroberti77 · `Py` · `noul` · `choice` · call site [`code_2/app.py`](https://github.com/emiroberti77/jev-py-integration/blob/HEAD/code_2/app.py), read by a model 2026-11-24 · ⚠ `no licence`</sub>

- **[Fault Diagnosis PoC](https://github.com/meddle-connect/jev-fault-diagnosis-poc)** — Proof of concept that replays compressor telemetry through an emulated Modbus device: code spots suspicious behaviour, then Jev answers which fault from the machine's manual explains it (or none), how severe it is and how sure, and the answer is checked against review and ticket thresholds. <sub>(written by a model)</sub>
  <sub>`Project` · meddle-connect · `TS` · `choice` · `noul` · `score` · call site [`apps/backend/src/decision/jev/index.ts`](https://github.com/meddle-connect/jev-fault-diagnosis-poc/blob/HEAD/apps/backend/src/decision/jev/index.ts), read by a model 2026-12-12</sub>

- **[Frontier Orchestration](https://github.com/bebecap/frontier-orchestration)** — Agent skill that routes high-stakes work across Claude, Codex and Gemini: a System One model picks the model for each task and gates the pick as act, escalate or reject with a review tier and effort level, and a model from another vendor reviews the result. <sub>(written by a model)</sub>
  <sub>`Plugin` · bebecap · `Py` · `choice` · `noul` · `score` · call site [`skills/frontier-orchestration/scripts/fo_config.py`](https://github.com/bebecap/frontier-orchestration/blob/HEAD/skills/frontier-orchestration/scripts/fo_config.py), read by a model 2026-12-13</sub>

- **[grok-jev-guard](https://github.com/0xwhrari/grok-jev-guard)** — A typed preflight and approval layer for Grok Bot: local policy owns the hard boundaries, Jev judges the ambiguous cases, and Grok Bot executes within the envelope it gets back.
  <sub>`Project` · 0xwhrari · `Py` · call site [`src/grok_jev_guard/jev.py`](https://github.com/0xwhrari/grok-jev-guard/blob/HEAD/src/grok_jev_guard/jev.py), read 2026-09-24 · ⚠ `one commit`</sub>

- **[grokbot-jev-skills](https://github.com/fal3/grokbot-jev-skills)** — Ten skills for Grok Bot and other agents that ask Jev through hermes-jev-skills' jev CLI, pinned by its installer behind a response check: which search results to read, how to sort a mailbox or triage support messages, whether a routine should wake the user, which transcript turns to keep. <sub>(written by a model)</sub>
  <sub>`Plugin` · fal3 · `Py` · `sh` · call site [`tools/jev_runtime.py`](https://github.com/fal3/grokbot-jev-skills/blob/HEAD/tools/jev_runtime.py), read by a model 2026-12-24</sub>

- **[guardrail-chatbot-jev](https://github.com/Nhat-Nguyet/guardrail-chatbot-jev)** — Guardrail for chatbots in Python, TypeScript and Go: Jev judges each user turn and reply against 18 hazard categories mapped to MLCommons AILuminate, Llama Guard and OWASP, and the library holds, queues for review or allows it with the same verdicts in all three languages. <sub>(written by a model)</sub>
  <sub>`SDK` · Nhat-Nguyet · `Py` · `TS` · `Go` · `noul` · `choice` · `score` · call site [`python/src/guardrail_chatbot_jev/client.py`](https://github.com/Nhat-Nguyet/guardrail-chatbot-jev/blob/HEAD/python/src/guardrail_chatbot_jev/client.py), read by a model 2026-12-20 · ⚠ `vendor numbers`</sub>

- **[Gut Check for Home Assistant](https://github.com/funkadelic/ha-gutcheck)** — Home Assistant integration that runs a weekly checkup with Jev: it scores pending updates and chooses areas, device classes, labels and recorder settings to suggest. When Jev is unsure it leaves the item alone, and every finding waits in Repairs for the owner. <sub>(written by a model)</sub>
  <sub>`Integration` · funkadelic · `Py` · `choice` · `score` · call site [`custom_components/gutcheck/client.py`](https://github.com/funkadelic/ha-gutcheck/blob/HEAD/custom_components/gutcheck/client.py), read by a model 2026-11-14</sub>

- **[Handoff Graph](https://github.com/aashish-g03/handoff-graph)** — Issue routing that remembers who hands what to whom: a learner records each handoff in a FalkorDB graph, and a router asks Jev one narrow question per candidate owner, then routes the issue, asks a second question or hands it to a human. <sub>(written by a model)</sub>
  <sub>`Project` · aashish-g03 · `Py` · `noul` · `score` · `choice` · call site [`src/handoff_graph/decide.py`](https://github.com/aashish-g03/handoff-graph/blob/HEAD/src/handoff_graph/decide.py), read by a model 2026-12-19 · ⚠ `vendor numbers`</sub>

- **[HF Decision Model Triage and Second Opinion App](https://github.com/hidefujimori/hf-second-opinion-triage)** — Splunk Enterprise Security app that gives a second opinion on findings beside the ES AI SOC Analyst: it sends each finding to Jev and shows a suggested disposition, such as true positive, false positive or benign, with its confidence and how often it agrees with the triage agent. <sub>(written by a model)</sub>
  <sub>`Integration` · hidefujimori · `Py` · `choice` · `score` · `noul` · call site [`app/second_opinion_triage/bin/jev_triage/jev_client.py`](https://github.com/hidefujimori/hf-second-opinion-triage/blob/HEAD/app/second_opinion_triage/bin/jev_triage/jev_client.py), read by a model 2026-12-29</sub>

- **[Hiep Paseo plugins](https://github.com/hieppp/hiep-paseo-plugin)** — Plugins for the Paseo agent app, three of them on Jev: a permission gate that asks a noul on whether a shell command is read-only and a choice to allow, deny or escalate it to you, an orchestrator that routes delegated tasks to a model and effort, and an MCP evaluation tool. <sub>(written by a model)</sub>
  <sub>`Plugin` · hieppp · `TS` · `noul` · `choice` · call site [`plugins/jev-permission-gate/server/jev-worker.ts`](https://github.com/hieppp/hiep-paseo-plugin/blob/HEAD/plugins/jev-permission-gate/server/jev-worker.ts), read by a model 2026-11-10 · ⚠ `no licence`</sub>

- **[inbox-jev](https://github.com/hellolitebox/litebox-inbox-jev)** — Gmail triage that every few minutes asks Jev each new email's category (choice) and nouls on whether it needs a reply and on each configured tag, then labels, archives, unsubscribes or moves scams to spam, leaves what it is unsure of for review and learns sender rules from corrections. <sub>(written by a model)</sub>
  <sub>`Project` · hellolitebox · `Py` · `choice` · `noul` · call site [`src/inbox_jev/classifier.py`](https://github.com/hellolitebox/litebox-inbox-jev/blob/HEAD/src/inbox_jev/classifier.py), read by a model 2026-11-21</sub>

- **[JADE (Adaptive Decision Governance)](https://github.com/vahidkaargar/jade-decision-governance)** — Runtime that sits between Claude Code and Jev so a coding agent cannot treat a model's answer as permission: it asks Jev whether an action is right, journals every call, and lets policy rules rather than the probability decide what proceeds. <sub>(written by a model)</sub>
  <sub>`Project` · vahidkaargar · `Py` · `choice` · `score` · `noul` · call site [`jade/adapter.py`](https://github.com/vahidkaargar/jade-decision-governance/blob/HEAD/jade/adapter.py), read by a model 2027-01-01</sub>

- **[Jev Agent Control](https://github.com/krzysztof-cieslak/jev-agent-control)** — OpenCode plugin that routes each request between Plan, Build and your own primary agents: in one request Jev picks the agent for the next unfinished step and says whether the requested work is still actionable, waiting for the user or complete, so finished steps hand off until the work is done. <sub>(written by a model)</sub>
  <sub>`Plugin` · krzysztof-cieslak · `TS` · `choice` · call site [`src/jev.ts`](https://github.com/krzysztof-cieslak/jev-agent-control/blob/HEAD/src/jev.ts), read by a model 2026-11-19</sub>

- **[Jev Decision Gate (BPJ)](https://github.com/f-tiger/jev-decision-gate)** — Skill, MCP server and CLI for repository maintainers that asks Jev three choice questions about each GitHub issue, its kind, affected module and whether it has enough information, and calibrates on held-out cases which suggestions may be accepted and which go to review. <sub>(written by a model)</sub>
  <sub>`Plugin` · f-tiger · `Py` · `choice` · call site [`src/jev_decision_gate/triage.py`](https://github.com/f-tiger/jev-decision-gate/blob/HEAD/src/jev_decision_gate/triage.py), read by a model 2026-12-15</sub>

- **[Jev Flow](https://github.com/eshitakundu/jev-flow)** — Support-triage inbox demo that asks Jev two choice questions about a fictional message, its team and its urgency, and lets a pure, tested function route it to human review, a priority queue or a standard queue; moving the threshold reroutes without a new call. <sub>(written by a model)</sub>
  <sub>`Project` · eshitakundu · `TS` · `choice` · call site [`web/src/lib/jev.server.ts`](https://github.com/eshitakundu/jev-flow/blob/HEAD/web/src/lib/jev.server.ts), read by a model 2026-12-16</sub>

- **[JEV Fuse](https://github.com/0xshikhar/jev-fuse)** — Proxy between coding agents and a decision model that turns probabilities into actions. Shell commands pass a denylist and an allowlist; the rest get four nouls (destroys data or history, leaks secrets, weakens security), and doubtful ones ask the user. Its MCP tools also route and prune context. <sub>(written by a model)</sub>
  <sub>`Project` · 0xshikhar · `Py` · `noul` · `choice` · call site [`src/jevfuse/provider/jev.py`](https://github.com/0xshikhar/jev-fuse/blob/HEAD/src/jevfuse/provider/jev.py), read by a model 2026-11-22</sub>

- **[Jev Moderation for Laravel](https://github.com/phoenix1331/laravel-jev-moderation)** — Laravel package that moderates Eloquent models on save: it asks Jev a choice question over risky content categories, and each category's probability decides whether the content passes, waits for a human or is blocked, with an append-only history of every check and review. <sub>(written by a model)</sub>
  <sub>`Integration` · phoenix1331 · `PHP` · `choice` · call site [`src/Drivers/JevDriver.php`](https://github.com/phoenix1331/laravel-jev-moderation/blob/HEAD/src/Drivers/JevDriver.php), read by a model 2026-12-07</sub>

- **[Jev Onco Statistical Hierarchy (JOSH)](https://github.com/SampleBias/Jev_Onco_Statistical_Hierarchy)** — Rust workbench for cancer-of-unknown-primary research: from molecular, expression and clinical evidence it asks Jev for the likely primary site (a choice over 22 classes plus unresolved outcomes) and yes/no questions on evidence sufficiency and conflicts, then gates, ranks and charts the result. <sub>(written by a model)</sub>
  <sub>`Project` · SampleBias · `Rs` · `choice` · `noul` · call site [`crates/josh-jev/src/lib.rs`](https://github.com/SampleBias/Jev_Onco_Statistical_Hierarchy/blob/HEAD/crates/josh-jev/src/lib.rs), read by a model 2026-11-29</sub>

- **[Jev skills for Claude Code, Codex, Cursor and Grok](https://github.com/aitofy-dev/jev-awesome-skills)** — npm package of Jev skills for coding agents, built on one client: Jev decides whether to proceed, ask the user or stop, and the same judgment routes a skill, guards a command, verifies a claim, triages a record or reviews a diff. <sub>(written by a model)</sub>
  <sub>`Plugin` · aitofy-dev · `TS` · `choice` · `noul` · `score` · call site [`src/defaults.ts`](https://github.com/aitofy-dev/jev-awesome-skills/blob/HEAD/src/defaults.ts), read by a model 2026-12-12</sub>

- **[Jev vs. the right baselines](https://github.com/ickma2311/jev-baselines-eval)** — Two pre-registered studies: Jev classifies customer intents on CLINC150 and Banking77 as a choice, as the gate of an escalation cascade, against LLMs and a supervised encoder; the second asks whether, under prompt injection, Jev's confidence separates hijacked decisions from resisted ones. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ickma2311 · `Py` · `choice` · `noul` · call site [`code/common.py`](https://github.com/ickma2311/jev-baselines-eval/blob/HEAD/code/common.py), read by a model 2026-11-10</sub>

- **[jev-asks-until-sure](https://github.com/mintannn/jev-asks-until-sure)** — A twenty-questions guesser that keeps asking until Jev's calibrated confidence crosses a threshold — or gives up and says so <sub>(upstream description)</sub>
  <sub>`Project` · mintannn · `TS` · call site [`lib/jev.ts`](https://github.com/mintannn/jev-asks-until-sure/blob/HEAD/lib/jev.ts), read 2026-09-22</sub>

- **[jev-calibration-audit](https://github.com/tapesymbolstate/jev-calibration-audit)** — Independent API-only calibration audit of TypeSafe AI's Jev decision model <sub>(upstream description)</sub>
  <sub>`Benchmark` · jujumilk3 · `Py` · call site [`src/jev_audit/client.py`](https://github.com/tapesymbolstate/jev-calibration-audit/blob/HEAD/src/jev_audit/client.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-codebook](https://github.com/gbesse/jev-codebook)** — Applies a qualitative codebook to open-ended survey answers, reviews or interview excerpts: each code becomes a yes/no question to Jev with your definition and examples, and you get per-code probabilities, a review queue of uncertain rows, frequency tables and agreement with human coders. <sub>(written by a model)</sub>
  <sub>`Project` · gbesse · `Py` · `noul` · `choice` · call site [`src/jev_codebook/client.py`](https://github.com/gbesse/jev-codebook/blob/HEAD/src/jev_codebook/client.py), read by a model 2026-12-15</sub>

- **[jev-decision-gate](https://github.com/iDiagoValeta/jev-decision-gate)** — Permission gate for OpenCode agents: routine tool calls pass, commands on a local kill-list are denied, and everything else goes to Jev with the conversation's objective, which chooses allow, deny or ask a human and judges whether the step is safe and how risky it is. <sub>(written by a model)</sub>
  <sub>`Plugin` · iDiagoValeta · `Py` · `choice` · `noul` · `score` · call site [`src/jev_gate/schemas.py`](https://github.com/iDiagoValeta/jev-decision-gate/blob/HEAD/src/jev_gate/schemas.py), read by a model 2026-11-29</sub>

- **[jev-eval](https://github.com/4esv/jev-eval)** — Benchmark TypeSafe Jev against any OpenRouter model on your own labelled classification data: accuracy, calibration, latency, cost
  <sub>`Benchmark` · 4esv · `Py` · call site [`evaljev/runners.py`](https://github.com/4esv/jev-eval/blob/HEAD/evaljev/runners.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-guard](https://github.com/CMaintz/jev-guard)** — Vets an LLM agent's tool calls through TypeSafe AI's Jev before they run — allow, block, or hold, failing safe on uncertainty. <sub>(upstream description)</sub>
  <sub>`Project` · cmaintz · `TS` · call site [`src/providers/typesafe.ts`](https://github.com/CMaintz/jev-guard/blob/HEAD/src/providers/typesafe.ts), read 2026-09-24 · ⚠ `archived`</sub>

- **[jev-logtriage](https://github.com/jyatesdotdev/jev-logtriage)** — Jev decides whether a batch of logs is worth acting on. Typed questions, confidence gates, nothing executed. <sub>(upstream description)</sub>
  <sub>`Project` · jyatesdotdev · `Py` · call site [`logtriage/cli.py`](https://github.com/jyatesdotdev/jev-logtriage/blob/HEAD/logtriage/cli.py), read 2026-09-22</sub>

- **[jev-mcp-server](https://github.com/wangkuangkuang/jev-mcp-server)** — MCP server for Jev (TypeSafe System One): the three official question types — choice, score, noul — plus batch classify. Calibrated probabilities, ~0.5s, <$0.001/call. <sub>(upstream description)</sub>
  <sub>`Plugin` · wangkuangkuang · `Py` · call site [`src/jev_mcp_server/config.py`](https://github.com/wangkuangkuang/jev-mcp-server/blob/HEAD/src/jev_mcp_server/config.py), read 2026-09-22</sub>

- **[jev-oncall](https://github.com/mingleiw/jev-oncall)** — On-call tooling in which Jev triages each production alert (a noul on whether it is actionable, a severity score, a choice of team and of a duplicate) and, in a root-cause benchmark, picks the next diagnostic check and the supported hypothesis while code enforces budgets. <sub>(written by a model)</sub>
  <sub>`Project` · mingleiw · `Py` · `noul` · `score` · `choice` · call site [`triage.py`](https://github.com/mingleiw/jev-oncall/blob/HEAD/triage.py), read by a model 2026-11-10</sub>

- **[jev-ood-calibration](https://github.com/scienthoon/jev-ood-calibration)** — Independent calibration test of TypeSafe's Jev on a task it cannot have seen: 900 rule-generated support tickets (choice / score / boolean) plus 3 public benchmarks via Vercel AI Gateway. Raw responses, ECE with noise floor, temperature refit, per-type sign of miscalibration. Reproducible for ~
  <sub>`Benchmark` · scienthoon · `Py` · call site [`scripts/jev_eval.mjs`](https://github.com/scienthoon/jev-ood-calibration/blob/HEAD/scripts/jev_eval.mjs), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-resume-disqualifier](https://github.com/AiPersonacademy/jev-resume-disqualifier)** — Jev Resume Disqualifier: Sub-25ms automated resume knockout engine powered by TypeSafe Jev System One decision intelligence. Eliminates 80% of unqualified applicants with deterministic date math & EEOC-safe rejection notices. <sub>(upstream description)</sub>
  <sub>`Project` · aipersonacademy · `Py` · call site [`engine/decision_gateway.py`](https://github.com/AiPersonacademy/jev-resume-disqualifier/blob/HEAD/engine/decision_gateway.py), read 2026-09-22</sub>

- **[jev-review](https://github.com/thiago-ss/jev-review)** — Autonomous Jev pull-request review with typed decisions, calibrated approval gates, and trusted-owner escalation <sub>(upstream description)</sub>
  <sub>`Project` · thiago-ss · `Py` · call site [`jev_review/provider.py`](https://github.com/thiago-ss/jev-review/blob/HEAD/jev_review/provider.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-starter](https://github.com/hamakyo/jev-starter)** — Typed, policy-driven decision workflows on top of TypeSafe AI Jev: confidence routing, fallbacks, evaluation, and RAG patterns for TypeScript apps. <sub>(upstream description)</sub>
  <sub>`Plugin` · hamakyo · `TS` · call site [`src/providers/jev-provider.ts`](https://github.com/hamakyo/jev-starter/blob/HEAD/src/providers/jev-provider.ts), read 2026-09-22</sub>

- **[jev-the-janitor](https://github.com/kylehovance-ai/jev-the-janitor)** — A janitor for markdown vaults powered by TypeSafe Jev: Jev votes on each note, your code files it, you review the low-confidence pile.
  <sub>`Project` · kylehovance-ai · `Py` · call site [`janitor/client.py`](https://github.com/kylehovance-ai/jev-the-janitor/blob/HEAD/janitor/client.py), read 2026-09-22</sub>

- **[jev-tools](https://github.com/CMaintz/jev-tools)** — Monorepo of three Jev tools on one shared client: a guard that vets an agent's tool calls (allow, block or hold), a GitHub Action that labels, prioritises, routes and dedupes issues, and a CLI that adds typed columns to JSONL or CSV rows. Answers Jev is unsure of go to a person or an LLM. <sub>(written by a model)</sub>
  <sub>`Project` · CMaintz · `TS` · call site [`packages/triage/src/triage.ts`](https://github.com/CMaintz/jev-tools/blob/HEAD/packages/triage/src/triage.ts), read by a model 2026-12-31</sub>

- **[jev-ui](https://github.com/etweisberg/jev-ui)** — React components that resolve which component to render, how to order a list, and whether to show an affordance — from calibrated judgments returned by TypeSafe's Jev. <sub>(upstream description)</sub>
  <sub>`Project` · etweisberg · `TS` · call site [`packages/jev-ui/src/transport/live.ts`](https://github.com/etweisberg/jev-ui/blob/HEAD/packages/jev-ui/src/transport/live.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jevbench](https://github.com/GautamTalksDev/jevbench)** — Preregistered, bias-corrected test of TypeSafe Jev's calibration under human disagreement (ChaosNLI, 100 labels per item) <sub>(upstream description)</sub>
  <sub>`Benchmark` · Gautam Khosla · `Py` · `choice` · `noul` · call site [`jevbench/clients/jev.py`](https://github.com/GautamTalksDev/jevbench/blob/HEAD/jevbench/clients/jev.py) · author's conclusion: mixed (author-stated, not reproduced here) · ⚠ `AI-written` `self-submitted`</sub>

- **[jevbus](https://github.com/zkjoie/jevbus)** — A streaming event bus whose routing, subscription and consumption are decided by a probabilistic judge. The reference judge is TypeSafe AI's Jev (System One) model: send it a payload and a set of typed questions, get back calibrated probabilities instead of prose. <sub>(upstream description)</sub>
  <sub>`Project` · zkjoie · `Rs` · call site [`src/jev/http.rs`](https://github.com/zkjoie/jevbus/blob/HEAD/src/jev/http.rs), read 2026-09-22</sub>

- **[Jevest](https://github.com/t7ncke/Jevest)** — GitHub Action for pull request review: a claude -p agent finds issues and a verifier tries to refute them, while Jev triages the pull request, decides whether each finding is published or turned into a question for the author, and picks its labels. <sub>(written by a model)</sub>
  <sub>`Project` · t7ncke · `TS` · `choice` · `noul` · `score` · call site [`src/adapters/typesafe-decision-adapter.ts`](https://github.com/t7ncke/Jevest/blob/HEAD/src/adapters/typesafe-decision-adapter.ts), read by a model 2026-11-14 · ⚠ `3rd-party key` `vendor numbers`</sub>

- **[jevkit](https://github.com/bragamat/jevkit)** — Command line toolkit that puts Jev in a coding agent's toolbox: find ranks a file's lines for a question, check tests whether the source backs a claim, triage asks the same questions about many items, and decide, yesno and score return a verdict (act, confirm or rephrase) tuned to the risk. <sub>(written by a model)</sub>
  <sub>`Project` · bragamat · `Go` · `choice` · `noul` · `score` · call site [`internal/typesafe/client.go`](https://github.com/bragamat/jevkit/blob/HEAD/internal/typesafe/client.go), read by a model 2026-11-18 · ⚠ `measured, not adopted`</sub>

- **[jevpilot](https://github.com/bloudhood/jevpilot)** — MCP server that gives an agent a browser that finishes a goal on its own: it drives a real Chrome step by step with Jev choosing each action, stops with a question when unsure or a value is missing, and holds buy, pay and delete buttons for approval. <sub>(written by a model)</sub>
  <sub>`Plugin` · bloudhood · `TS` · `choice` · `noul` · `score` · call site [`src/decision/adapters.ts`](https://github.com/bloudhood/jevpilot/blob/HEAD/src/decision/adapters.ts), read by a model 2026-11-23</sub>

- **[JevRouter (agent action router)](https://github.com/HangChi/JevRouter)** — Agent loop that splits roles: an LLM understands the goal and fills tool arguments, Jev picks the next action from registered candidates, scores its risk and says whether it needs confirmation or deeper reasoning, and a local policy engine decides what may run. <sub>(written by a model)</sub>
  <sub>`Project` · HangChi · `Py` · `choice` · `score` · `noul` · call site [`jev_router/clients/jev.py`](https://github.com/HangChi/JevRouter/blob/HEAD/jev_router/clients/jev.py), read by a model 2026-12-30 · ⚠ `vendor numbers`</sub>

- **[JevSQL](https://github.com/EugeneBoondock/jevsql)** — Adds Jev judgments to SQLite and to already-authorized row sets: SQL functions ask Jev whether two records are the same entity, which exact source span to pick, how well a passage answers a question and whether evidence still supports a claim, with review queues for uncertain results. <sub>(written by a model)</sub>
  <sub>`Project` · EugeneBoondock · `JS` · `noul` · `choice` · `score` · call site [`src/client.mjs`](https://github.com/EugeneBoondock/jevsql/blob/HEAD/src/client.mjs), read by a model 2026-12-06</sub>

- **[legends-jev](https://github.com/avalonreset/legends-jev)** — Decision adviser for an operator choosing the next app, browser, document or local SEO review action: Jev picks one candidate action or unknown, a noul flags thin evidence and a score rates support. With screenshots or photos it also checks text, locates targets and verifies storefront signs. <sub>(written by a model)</sub>
  <sub>`Plugin` · avalonreset · `Py` · `choice` · `noul` · `score` · call site [`legends_jev/core.py`](https://github.com/avalonreset/legends-jev/blob/HEAD/legends_jev/core.py), read by a model 2026-11-19</sub>

- **[luce](https://github.com/scienthoon/luce)** — Luce: a recipe for calibrated decision models — a sentence about your task in, a small model that answers typed questions with honest probabilities out (init → synth → train → eval → serve) <sub>(upstream description)</sub>
  <sub>`Project` · scienthoon · `Py` · call site [`scripts/jev_eval.mjs`](https://github.com/scienthoon/luce/blob/HEAD/scripts/jev_eval.mjs), read 2026-09-22</sub>

- **[Mailhub](https://github.com/IshanVats-6/mailhub)** — Gmail sorter that grows company-specific labels: Jev picks the best existing label for each email given a description of the company and says whether it is waiting on the user, and Claude handles only the mail that needs real judgment. <sub>(written by a model)</sub>
  <sub>`Project` · IshanVats-6 · `Py` · `choice` · `noul` · call site [`mailhub/classifier.py`](https://github.com/IshanVats-6/mailhub/blob/HEAD/mailhub/classifier.py), read by a model 2027-01-02</sub>

- **[Mastering TypeSafe Jev (companion code)](https://github.com/udooz/mastering-jev-and-kev-book)** — Companion code for a book on moving small judgments in software into Jev: every chapter ships working Python and a mini-project, building two capstones, including a triage system, on one shared decision client that asks Jev typed questions. <sub>(written by a model)</sub>
  <sub>`Tutorial` · udooz · `Py` · `noul` · `choice` · `score` · call site [`capstone-project/src/triage/jev_client.py`](https://github.com/udooz/mastering-jev-and-kev-book/blob/HEAD/capstone-project/src/triage/jev_client.py), read by a model 2026-12-16</sub>

- **[Mechanical Jev](https://github.com/Lasimeri/Mechanical-Jev)** — Rust client, command line and terminal interface for System One questions. Besides one-off queries, its gate acts, asks for review or escalates on each answer, label and rank run questions over many inputs, and a Claude Code hook asks you before a shell command it reads as risky. <sub>(written by a model)</sub>
  <sub>`SDK` · Lasimeri · `Rs` · `noul` · `choice` · `score` · call site [`src/client.rs`](https://github.com/Lasimeri/Mechanical-Jev/blob/HEAD/src/client.rs), read by a model 2026-11-17 · ⚠ `vendor numbers`</sub>

- **[Medplum Provider + Jev](https://github.com/vintasoftware/medplum-provider-jev)** — Guided demo in the Medplum Provider App: when a follow-up visit is finished, a Medplum Bot asks Jev whether the note's dose of each medication agrees with the outside discharge summary (choice), which sentence states it (choice) and whether the note mentions the hospital stay (noul). <sub>(written by a model)</sub>
  <sub>`Project` · vintasoftware · `TS` · `choice` · `noul` · call site [`provider/bots/consistency.ts`](https://github.com/vintasoftware/medplum-provider-jev/blob/HEAD/provider/bots/consistency.ts), read by a model 2026-11-15 · ⚠ `no licence` `vendor numbers`</sub>

- **[n8n-nodes-typesafe-ai](https://github.com/DomMonte/n8n-nodes-typesafe-ai)** — n8n community node for the TypeSafe AI System One API — typed yes/no, choice and score questions with calibrated probabilities <sub>(upstream description)</sub>
  <sub>`Project` · dommonte · `TS` · call site [`nodes/TypeSafeAi/constants.ts`](https://github.com/DomMonte/n8n-nodes-typesafe-ai/blob/HEAD/nodes/TypeSafeAi/constants.ts), read 2026-09-22</sub>

- **[onesie](https://github.com/frodi-karlsson/onesie)** — Command line tool that gates scripts and CI on Jev: --pick asks a choice, --rate a score and a plain question a noul, and thresholds turn each answer into an exit code (0 pass, 1 block, 7 unsure: hand off to a person). It ships a shell-safety gate, a GitHub Action and a Claude Code plugin. <sub>(written by a model)</sub>
  <sub>`Project` · frodi-karlsson · `Go` · `choice` · `score` · `noul` · call site [`internal/plan/wire.go`](https://github.com/frodi-karlsson/onesie/blob/HEAD/internal/plan/wire.go), read by a model 2026-11-17</sub>

- **[opencode-auto-question](https://github.com/jflowers/opencode-auto-question)** — opencode plugin that answers the question tool for autonomous agents: Jev picks an answer on the human's behalf, after gathering context with tools, and the question goes back to the human when confidence is low or a human gate applies. <sub>(written by a model)</sub>
  <sub>`Plugin` · jflowers · `TS` · `choice` · call site [`src/engines/jev.ts`](https://github.com/jflowers/opencode-auto-question/blob/HEAD/src/engines/jev.ts), read by a model 2027-01-02</sub>

- **[opencode-jev-guard](https://github.com/CogFlux/opencode-jev-guard)** — OpenCode 2 plugin that sends every shell command (local or via FarHand) to TypeSafe's Jev and asks you first when it leaves files outside the project, installs software globally, changes global settings, is harmful or exposes private data <sub>(upstream description)</sub>
  <sub>`Plugin` · cogflux · `TS` · call site [`src/jev.ts`](https://github.com/CogFlux/opencode-jev-guard/blob/HEAD/src/jev.ts), read by a model 2026-11-05</sub>

- **[opencode-jev-orchestrator](https://github.com/aaronshaf/opencode-jev-orchestrator)** — Keeps OpenCode on a cheap sticky model for warm cache; Jev escalates hard turns to stronger subagents. <sub>(upstream description)</sub>
  <sub>`Project` · aaronshaf · `TS` · call site [`src/jev.ts`](https://github.com/aaronshaf/opencode-jev-orchestrator/blob/HEAD/src/jev.ts), read 2026-09-22 · ⚠ `archived`</sub>

- **[openevals](https://github.com/memovai/openevals)** — Online evaluation for agents: it grades every trace and every tool call or LLM step of production traffic with Jev questions, such as whether a step made progress or stayed on task, and writes the scores back into Langfuse. Unsure answers can go to Claude for a second opinion. <sub>(written by a model)</sub>
  <sub>`Project` · memovai · `TS` · `noul` · `score` · `choice` · call site [`src/eval/jev.ts`](https://github.com/memovai/openevals/blob/HEAD/src/eval/jev.ts), read by a model 2026-12-19</sub>

- **[OpenJev for Claude Code](https://github.com/darwintechlab/claude-jev)** — Claude Code plugin whose MCP server gives the agent Jev tools (jev_choice, jev_noul, jev_score, jev_ask) for small decisions, such as whether a command is safe or which team gets a ticket. Each answer meets a gate that acts when confident and escalates when not; risky commands meet a stricter one. <sub>(written by a model)</sub>
  <sub>`Plugin` · darwintechlab · `TS` · `choice` · `noul` · `score` · call site [`mcp-server/src/client.ts`](https://github.com/darwintechlab/claude-jev/blob/HEAD/mcp-server/src/client.ts), read by a model 2026-11-24</sub>

- **[padflow-jev-evals](https://github.com/zsavage8/padflow-jev-evals)** — Typed-decision benchmark from PadFlow (land development SaaS): schemas, anonymized labeled rows, and a runner for confidence-calibrated models like TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Benchmark` · zsavage8 · `Py` · call site [`scripts/run_baseline.py`](https://github.com/zsavage8/padflow-jev-evals/blob/HEAD/scripts/run_baseline.py), read 2026-09-22</sub>

- **[pi-typesafe-approve](https://github.com/Davidasx/pi-typesafe-approve)** — Pi coding-agent extension that asks a System One model such as Jev which policy category a Bash command most importantly falls in (choice), decoding pipes and encoded payloads first; routine commands run without a prompt and anything flagged stops and asks the user. <sub>(written by a model)</sub>
  <sub>`Plugin` · Davidasx · `TS` · `choice` · call site [`src/systemone.ts`](https://github.com/Davidasx/pi-typesafe-approve/blob/HEAD/src/systemone.ts), read by a model 2026-11-15</sub>

- **[pi-typesafe-jev](https://github.com/legacybridge-tech/pi-typesafe-jev)** — A pi extension that exposes TypeSafe (Jev, System One) judgments as five pi tools, so a model can make narrow semantic judgments while your code and your users keep control of thresholds, weights, and actions. <sub>(upstream description)</sub>
  <sub>`Plugin` · legacybridge-tech · `TS` · call site [`src/client.ts`](https://github.com/legacybridge-tech/pi-typesafe-jev/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[pm-decisions](https://github.com/geektuhin123/pm-decisions)** — Claude Code plugin and MCP server that gives Claude nine product-management decisions as tools: each, such as triaging feedback, finding backlog duplicates or checking a story is ready, becomes choice, score and noul questions for Jev, and low-confidence answers go back to the PM. <sub>(written by a model)</sub>
  <sub>`Plugin` · geektuhin123 · `Py` · `choice` · `score` · `noul` · call site [`src/pm_jev/engine.py`](https://github.com/geektuhin123/pm-decisions/blob/HEAD/src/pm_jev/engine.py), read by a model 2026-12-02</sub>

- **[pydantic-jev-examples](https://github.com/adtyavrdhn/pydantic-jev-examples)** — Pydantic AI capabilities made stronger with Jev: small runnable demos, one file each <sub>(upstream description)</sub>
  <sub>`Project` · adtyavrdhn · `Py` · call site [`flappy_bird/jev_player.py`](https://github.com/adtyavrdhn/pydantic-jev-examples/blob/HEAD/flappy_bird/jev_player.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Pálpito para 30X](https://github.com/blockstars-labs/30x-JEV)** — Spanish prototype deciding, per sign-up, what 30X sends, to whom and when: one Jev call asks the person's role, pain and goal (choices), intent (score) and whether the profile is genuine (noul); code rules pick the program and action or hand off to a person, and Jev nouls check each drafted message. <sub>(written by a model)</sub>
  <sub>`Project` · blockstars-labs · `Py` · `choice` · `score` · `noul` · call site [`app/jev.py`](https://github.com/blockstars-labs/30x-JEV/blob/HEAD/app/jev.py), read by a model 2026-11-23 · ⚠ `no licence`</sub>

- **[qualm](https://github.com/qddegtya/qualm)** — Typed decisions from a System One model, where uncertainty is something you have to handle. <sub>(upstream description)</sub>
  <sub>`Project` · qddegtya · `TS` · call site [`src/client.ts`](https://github.com/qddegtya/qualm/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[qwen-rlcd](https://github.com/shamazharikh/qwen-rlcd)** — Jev-style calibrated decision model (Choice/Score/Noul) on Qwen3.5-0.8B <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · shamazharikh · `Py` · cited file [`scripts/bench_fork.py`](https://github.com/shamazharikh/qwen-rlcd/blob/HEAD/scripts/bench_fork.py), read 2026-09-22 · ⚠ `not Jev itself` `no licence`</sub>

- **[reflex](https://github.com/starttoaster/reflex)** — Alertmanager webhook receiver that routes each alert group to an urgent or an informational Discord channel. Jev chooses page now or informational (choice) and gives a 0-4 urgency score that is only logged; when Jev is slow, unsure or down, label rules route instead, and groups only escalate. <sub>(written by a model)</sub>
  <sub>`Project` · starttoaster · `Go` · `choice` · `score` · call site [`internal/jev/client.go`](https://github.com/starttoaster/reflex/blob/HEAD/internal/jev/client.go), read by a model 2026-11-18</sub>

- **[reflex](https://github.com/ursuciprian/reflex)** — Pre-execution hook for Claude Code, Codex CLI, opencode and pi. Before a tool runs it can ask Jev whether the call mutates, exfiltrates or strays off task (nouls), its blast radius (score) and environment (choice); it also guards against prompt injection and picks a LiteLLM model. <sub>(written by a model)</sub>
  <sub>`Plugin` · ursuciprian · `JS` · `noul` · `score` · `choice` · call site [`providers.mjs`](https://github.com/ursuciprian/reflex/blob/HEAD/providers.mjs), read by a model 2026-11-14</sub>

- **[Relay Support Agent](https://github.com/its-bismay/relay-support)** — Multilingual customer-support agent: Jev classifies each request in the context of earlier turns and says whether a drafted reply needs human review, while retrieval finds similar past conversations and an LLM drafts the reply. <sub>(written by a model)</sub>
  <sub>`Project` · its-bismay · `Py` · `choice` · `noul` · call site [`server/app/services/jev.py`](https://github.com/its-bismay/relay-support/blob/HEAD/server/app/services/jev.py), read by a model 2027-01-02 · ⚠ `no licence`</sub>

- **[ResolveIQ-by-Jev](https://github.com/Tanish-o9/ResolveIQ-by-Jev)** — Customer-support triage hub: for each ticket it asks Jev which team should own it, how urgent it is, whether it is about a refund and whether a human should review it before any automated action, alongside PII masking and CRM enrichment. <sub>(written by a model)</sub>
  <sub>`Project` · Tanish-o9 · `Py` · `choice` · `score` · `noul` · call site [`services/jev_service.py`](https://github.com/Tanish-o9/ResolveIQ-by-Jev/blob/HEAD/services/jev_service.py), read by a model 2026-12-07</sub>

- **[RouteWithJev for Apache NiFi](https://github.com/gbesse/nifi-jev)** — Apache NiFi processor that routes each text FlowFile by asking Jev a yes/no question you set, such as whether a message describes an outage needing a person. Clear answers go to yes or no, probabilities near 0.5 and oversized inputs to review, and API errors to failure. <sub>(written by a model)</sub>
  <sub>`Integration` · gbesse · `Java` · `noul` · call site [`processor/src/main/java/io/github/gbesse/nifi/jev/RouteWithJev.java`](https://github.com/gbesse/nifi-jev/blob/HEAD/processor/src/main/java/io/github/gbesse/nifi/jev/RouteWithJev.java), read by a model 2026-12-15</sub>

- **[secondlayer](https://github.com/ryanwaits/secondlayer)** — Decoded Stacks data in your own database. Self-hosted. <sub>(earlier upstream description)</sub>
  <sub>`Project` · ryanwaits · `TS` · call site [`scripts/ops/jev-fault-triage.ts`](https://github.com/ryanwaits/secondlayer/blob/HEAD/scripts/ops/jev-fault-triage.ts), read 2026-09-22</sub>

- **[Snapif](https://github.com/snapif/snapif)** — Rust library and CLI that scores one agent tool call as Auto, Review or Escalate: it asks a System One backend, Jev by default, for a harm-class choice and a battery of nouls about the call, applies a shipped policy, and can run as a pre-tool-use hook. <sub>(written by a model)</sub>
  <sub>`Project` · snapif · `Rs` · `choice` · `noul` · `score` · call site [`src/backends/http.rs`](https://github.com/snapif/snapif/blob/HEAD/src/backends/http.rs), read by a model 2026-11-20</sub>

- **[spending-effort-with-jev](https://github.com/Yaxin9Luo/spending-effort-with-jev)** — Claude Code mod that reads each message you send and asks Jev a choice for the /effort level the task deserves and a noul on whether a long hand-off is still ambiguous; when the session's level looks wrong it offers a one-key switch, and it warns about fuzzy specs. <sub>(written by a model)</sub>
  <sub>`Plugin` · Yaxin9Luo · `TS` · `choice` · `noul` · call site [`plugins/spending-effort-with-jev/hooks/judge.ts`](https://github.com/Yaxin9Luo/spending-effort-with-jev/blob/HEAD/plugins/spending-effort-with-jev/hooks/judge.ts), read by a model 2026-11-10</sub>

- **[subagent-jev](https://github.com/g0-0000/pi-subagent-jev)** — Compliance gate for subagent dispatches in CodeBuddy Code, Claude Code and pi: before a subagent starts it asks configured Jev questions about the task and blocks or warns, and an opt-in tool gate scores a Bash or edit call's risk and asks whether a person should approve it. Errors fail open. <sub>(written by a model)</sub>
  <sub>`Plugin` · g0-0000 · `TS` · `noul` · `score` · `choice` · call site [`jev/client.ts`](https://github.com/g0-0000/pi-subagent-jev/blob/HEAD/jev/client.ts), read by a model 2026-11-21</sub>

- **[system-one-gemma](https://github.com/akash-kamat/system-one-gemma)** — Open-source Jev-style System One decision model. Gemma 3 270M with a scoring head — fast, calibrated decisions in a single forward pass. No text generation. Inspired by TypeSafe.ai's Jev. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · akash-kamat · `Py` · cited file [`system_one.py`](https://github.com/akash-kamat/system-one-gemma/blob/HEAD/system_one.py), read 2026-09-22 · ⚠ `not Jev itself` `no licence`</sub>

- **[system-one-reviewer](https://github.com/equationalapplications/system-one-reviewer)** — Local pull-request reviewer: plain code splits a diff into hunks and clusters, Jev judges each with yes/no, choice and score questions (is there a real issue, of what kind, how severe), and code turns the answers into findings, a merge risk and whether a person should look. <sub>(written by a model)</sub>
  <sub>`Project` · equationalapplications · `Py` · `noul` · `choice` · `score` · call site [`system_one_reviewer.py`](https://github.com/equationalapplications/system-one-reviewer/blob/HEAD/system_one_reviewer.py), read by a model 2026-11-30 · ⚠ `vendor numbers`</sub>

- **[Tab Sorter](https://github.com/AstonyCat/jev-tab-grouper)** — Chrome extension that sorts every tab in a window into named, coloured groups. Its rules engine asks Jev one choice per tab, over the groups you define, in a single request; a tab whose answer falls below 0.6 confidence goes to a review group. <sub>(written by a model)</sub>
  <sub>`Plugin` · AstonyCat · `JS` · `choice` · call site [`grouper.js`](https://github.com/AstonyCat/jev-tab-grouper/blob/HEAD/grouper.js), read by a model 2026-11-16</sub>

- **[Taifoon Jev](https://github.com/taifoon-io/jev)** — Checks whether an AI agent did the work it was paid for: code checks the facts of the delivery, Jev answers four closed questions about it, and code turns the answers into complete, reject or needs review, with a receipt anyone can recompute and the calls that record it on chain. <sub>(written by a model)</sub>
  <sub>`Project` · taifoon-io · `TS` · `choice` · call site [`src/ask.ts`](https://github.com/taifoon-io/jev/blob/HEAD/src/ask.ts), read by a model 2026-12-29</sub>

- **[tenbin](https://github.com/simota/tenbin)** — MCP server and agent skill for the TypeSafe AI System One API (Jev): decompose a judgment into Choice / Score / Noul questions, lint them, measure on labelled data, and put calibrated thresholds in code <sub>(upstream description)</sub>
  <sub>`Plugin` · simota · `TS` · call site [`skills/tenbin/scripts/evaluate.py`](https://github.com/simota/tenbin/blob/HEAD/skills/tenbin/scripts/evaluate.py), read 2026-09-22</sub>

- **[tink-route](https://github.com/jon-devlapaz/tink-route)** — Dynamic, confidence-aware Agent Skill routing with TypeSafe Jev and Tink <sub>(upstream description)</sub>
  <sub>`Plugin` · jon-devlapaz · `Py` · call site [`src/tink_route/core/constants.py`](https://github.com/jon-devlapaz/tink-route/blob/HEAD/src/tink_route/core/constants.py), read 2026-09-24</sub>

- **[tinystruct-typesafe](https://github.com/tinystruct/tinystruct-typesafe-sdk)** — Lets natural language call existing tinystruct @Action methods with Jev as the dispatcher: a choice picks the action, and each argument comes from a choice over the enum's constants, a noul for a boolean or set member, or a choice over input spans. Low confidence is refused or asks for confirmation. <sub>(written by a model)</sub>
  <sub>`Integration` · tinystruct · `Java` · `choice` · `noul` · call site [`tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java`](https://github.com/tinystruct/tinystruct-typesafe-sdk/blob/HEAD/tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java), read by a model 2026-11-23</sub>

- **[typed-decisions](https://github.com/mithril-lang/typed-decisions)** — Jev-shaped typed-decision model (state + Choice/Score/Noul questions -> calibrated probabilities, one pass) on ModernBERT / DeBERTa / LLaDA-MoE, with measured latency, accuracy, calibration and training cost <sub>(upstream description)</sub>
  <sub>`Project` · kotoba-lang · `Py` · call site [`src/typed_decisions/jev_holes.py`](https://github.com/mithril-lang/typed-decisions/blob/HEAD/src/typed_decisions/jev_holes.py), read 2026-09-22 · ⚠ `archived`</sub>

- **[typesafe-local](https://github.com/aabolfazl/typesafe-local)** — Inspired by TypeSafe Ai, Ask a local LLM typed questions, get calibrated probabilities instead of text. Structured output without generation or parsing. MLX / Apple Silicon. <sub>(upstream description)</sub>
  <sub>`Project` · aabolfazl · `Py` · call site [`ots/server.py`](https://github.com/aabolfazl/typesafe-local/blob/HEAD/ots/server.py), read 2026-09-22</sub>

- **[Vonage Video API x TypeSafe Jev demo](https://github.com/Vonage-Community/demo-video-javascript-jev-starter)** — Support chat demo: Jev reads each customer message and judges sentiment, how frustrated the customer is and whether they ask for a human, and the app escalates the chat to a live Vonage video call with an employee when it should. <sub>(written by a model)</sub>
  <sub>`Tutorial` · Vonage-Community · `JS` · `choice` · `score` · `noul` · call site [`server.js`](https://github.com/Vonage-Community/demo-video-javascript-jev-starter/blob/HEAD/server.js), read by a model 2026-12-20</sub>

- **[watfile](https://github.com/jexp/watfile)** — Text/PDF - File categorization and sorting with Typesafe AI Jev or local calibrated decision model <sub>(upstream description)</sub>
  <sub>`Project` · jexp · `Py` · call site [`src/watfile/classifier/jev.py`](https://github.com/jexp/watfile/blob/HEAD/src/watfile/classifier/jev.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[XavierJev](https://github.com/liu-x27/XavierJev)** — A local decision layer in Jev's shape: yes/no, choice and rubric questions read off one token's logprobs from a local model, with a Claude Code permission gate measured on held-out command sets.
  <sub>`Jev-like alternative` · Xinyu Liu · `TS` · `noul` · `choice` · `score` · cited file [`src/gate.ts`](https://github.com/liu-x27/XavierJev/blob/HEAD/src/gate.ts), read 2026-09-25 · ⚠ `not Jev itself` `AI-written`</sub>

- **[Probing Jev's behaviour with repeated API calls](https://github.com/ahastudio/til)** — Independent Korean-language notes reporting that reversing the order of options shifted a probability enough to flip a 0.9 threshold.
  <sub>`Benchmark` · ★100+ · ⚠ `no licence` `unverified claims`</sub>

- **[An early-access test of TypeSafe's Jev: calibrated judgments for half a cent](https://lindfors.no/blog/a-first-look-at-typesafes-jev/)** — The best independent test found: 24 Norwegian documents on one pinned model version, opening with a case the model got wrong while correctly reporting low confidence.
  <sub>`Benchmark` · Lindfors</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
