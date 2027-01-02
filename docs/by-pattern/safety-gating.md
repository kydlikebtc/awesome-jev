# Safety gating

<sub>[awesome-jev](../../README.md) · [中文](safety-gating.zh-CN.md)</sub>

_Decide whether an action is safe to run. Defence in depth, never a security boundary._

Every catalogued example of this decision — 276 of them. The same rows, with caveats, are in [the index](../../README.md#safety-gating); [the site](https://kydlikebtc.github.io/awesome-jev/?p=safety-gating&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#safety-gating): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 2 · call site 266 · wire shape 6 · example only 0 · independent reports 18 · negative results 0 · no file cited 4. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [Cookbook: Classifying RAG passages](https://docs.typesafe.ai/cookbooks/classifying_rag_passages) <sub>`Official docs` · `Py`</sub>
- [Cookbook: Guardrails for LLMs](https://docs.typesafe.ai/cookbooks/llm_guardrails) <sub>`Official docs` · `Py` · `noul` · `score`</sub>

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](../benchmarks.md) sets every benchmark's measurement side by side.

- **[Cookbook: Classifying RAG passages](https://docs.typesafe.ai/cookbooks/classifying_rag_passages)** ⭐ — Scores each retrieved passage, then decides in code which reach the answering model — keeping contradictory ones flagged and dropping ones carrying prompt injection.
  <sub>`Official docs` · `Py`</sub>

- **[Cookbook: Guardrails for LLMs](https://docs.typesafe.ai/cookbooks/llm_guardrails)** ⭐ — Screens every message in and out of an LLM app in one request, naming hazards and scoring how much harm complying would do.
  <sub>`Official docs` · `Py` · `noul` · `score`</sub>

- **[@langchain/typesafe](https://github.com/langchain-ai/langchainjs)** — The JavaScript counterpart of the LangChain integration, with the same classifier and middleware shapes.
  <sub>`Integration` · ★10k+ · `TS` · `choice` · `score` · `noul` · call site [`libs/providers/langchain-typesafe/src/classifier.ts`](https://github.com/langchain-ai/langchainjs/blob/HEAD/libs/providers/langchain-typesafe/src/classifier.ts), read by a model 2026-11-19</sub>

- **[claude-code-templates: three Jev plugins](https://github.com/davila7/claude-code-templates)** — Three independently installable Claude Code plugins — guardrails, model router and skill suggestion — each with its own hooks and tests.
  <sub>`Plugin` · ★10k+ · `Py` · `TS` · `choice` · `score` · `noul` · call site [`scripts/jev-spike.mjs`](https://github.com/davila7/claude-code-templates/blob/HEAD/scripts/jev-spike.mjs), read 2026-09-22</sub>

- **[sub2api: Jev as a moderation endpoint](https://github.com/Wei-Shaw/sub2api)** — Drops in as a moderation API by asking many parallel Noul questions in one request, one per hazard category, with an anti-injection prefix on every instruction.
  <sub>`Project` · ★10k+ · `Go` · `noul` · call site [`backend/internal/pkg/typesafe/client.go`](https://github.com/Wei-Shaw/sub2api/blob/HEAD/backend/internal/pkg/typesafe/client.go), read 2026-09-22</sub>

- **[agentgateway: Jev and OpenAI guardrail](https://github.com/agentgateway/agentgateway)** — Three yes-or-no questions (jailbreak, harmful content, secret disclosure) on each request and each response, rejected with HTTP 403 at a probability of 0.5 or more and blocked on any evaluation error; the gateway sends half the evaluations to Jev as Nouls and half to OpenAI. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · `Rs` · `noul` · call site [`examples/llm-guardrail-jev-openai/guardrail.ts`](https://github.com/agentgateway/agentgateway/blob/HEAD/examples/llm-guardrail-jev-openai/guardrail.ts), read by a model 2026-11-05</sub>

- **[DeepChat: agent tool-permission review](https://github.com/ThinkInAIXYZ/deepchat)** — Reviews each tool call on three axes — risk level, whether the user authorised it, and an explicit prompt-injection pressure check.
  <sub>`Project` · ★1k+ · `Rs` · `TS` · `choice` · call site [`native/deepchat-core/src/chat/dim/jev.rs`](https://github.com/ThinkInAIXYZ/deepchat/blob/HEAD/native/deepchat-core/src/chat/dim/jev.rs), read by a model 2026-12-31</sub>

- **[atomic](https://github.com/bastani-inc/atomic)** — Coding-agent runtime in which workflows are versioned TypeScript stages with executable checks, review gates and human approvals. Its AI package lists Jev from models.dev as a System One decision model on five providers, apart from the chat models; the README does not say where a workflow calls it. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · bastani-inc · `TS` · call site [`packages/ai/src/decision-models.generated.ts`](https://github.com/bastani-inc/atomic/blob/HEAD/packages/ai/src/decision-models.generated.ts), read 2026-09-24</sub>

- **[Claude x Jev](https://github.com/charlesdove977/claude-x-jev)** — Claude Code skill and commands in which Jev, through OpenRouter, sorts and Claude writes: classify, check or score batches, send only unsure items to Claude, verify Claude's drafts, and gate tool calls with a PreToolUse hook that asks whether a call can be undone and whether it serves the task. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · charlesdove977 · `Py` · `choice` · `noul` · `score` · call site [`skill/scripts/jev.py`](https://github.com/charlesdove977/claude-x-jev/blob/HEAD/skill/scripts/jev.py), read by a model 2026-10-30 · ⚠ `marketing`</sub>

- **[Coding Agent Toolkit](https://github.com/GaganSD/coding-agent-toolkit)** — Extensions for the Pi coding agent. In pi-web-search, Jev judges each search result: whether its excerpt answers the query, is off-topic or is self-contained, which safety category it falls in such as prompt injection, and whether the results together answer without another search. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · GaganSD · `TS` · `noul` · `choice` · call site [`pi-web-search/src/classifier/judge.ts`](https://github.com/GaganSD/coding-agent-toolkit/blob/HEAD/pi-web-search/src/classifier/judge.ts), read by a model 2026-11-27</sub>

- **[deepdoc](https://github.com/oqura-ai/deepdoc)** — Local deep-research tool that turns your own files into a Markdown report: Jev answers four nouls on each passage Qdrant returns (relevant, usable evidence, contradicts the query, prompt injection) to filter and rerank it, then one noul per required subsection decides whether to research again. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · oqura-ai · `Py` · `noul` · call site [`deepresearch/jev_integration.py`](https://github.com/oqura-ai/deepdoc/blob/HEAD/deepresearch/jev_integration.py), read by a model 2026-12-10 · ⚠ `3rd-party key`</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)** — DeepSeek Harness plugin with twelve opt-in features using Jev as the judgment model: skill selection and glob-result ranking (one `noul` per candidate), completion and goal checks, drift reminders, interjection routing, tool-output and test-log filtering, and approval of single workspace operations. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · luobosibing2 · `TS` · `noul` · call site [`packages/jev/src/selection.ts`](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts), read by a model 2026-10-28</sub>

- **[Jev-cu](https://github.com/Sac-Y/Jev-cu)** — A computer-use agent that asks which accessibility-tree element to act on, plus a separate noul for whether the action needs explicit user confirmation.
  <sub>`Project` · ★100+ · `JS` · `choice` · `noul` · call site [`scripts/jev-decide.mjs`](https://github.com/Sac-Y/Jev-cu/blob/HEAD/scripts/jev-decide.mjs), read 2026-09-22</sub>

- **[jev-drone](https://github.com/RomanSlack/jev-drone)** — Camera-only simulated drone where Jev makes tactical judgements at a low rate while stabilisation and safety reflexes stay in ordinary fast code.
  <sub>`Project` · ★100+ · `Py` · `choice` · `score` · `noul` · call site [`tactics.py`](https://github.com/RomanSlack/jev-drone/blob/HEAD/tactics.py), read 2026-09-22 · ⚠ `unverified claims`</sub>

- **[jev-gateway](https://github.com/vinilana/jev-gateway)** — Local gateway for coding agents such as Codex, Claude Code and OpenCode. Each turn it asks Jev which offered tool fits; when Jev is confident it steers the LLM to that tool, otherwise the request passes through unchanged. If Jev is down, slow or misconfigured, requests go straight to the LLM. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · vinilana · `TS` · call site [`src/jev.ts`](https://github.com/vinilana/jev-gateway/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[jev-guard](https://github.com/leepokai/jev-guard)** — Security hook for coding agents: before each tool call Jev judges how much harm it could do, whether the user asked for it and whether it follows untrusted text, and code denies, asks or allows; afterwards Jev scans the result for prompt injection. For Claude Code, Codex, Cursor and more. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · leepokai · `JS` · call site [`src/jev.js`](https://github.com/leepokai/jev-guard/blob/HEAD/src/jev.js), read 2026-09-22</sub>

- **[jev-mcp](https://github.com/jkudish/jev-mcp)** — A ready-made judgement toolbox for agents: fact verification, content screening, semantic ranking, classification and extraction as separate tools.
  <sub>`Plugin` · ★100+ · `JS` · `choice` · `score` · `noul` · call site [`src/provider.ts`](https://github.com/jkudish/jev-mcp/blob/HEAD/src/provider.ts), read 2026-09-22</sub>

- **[jevals](https://github.com/openlayer-ai/jevals)** — Agent evals and guardrails as Jev questions, not an LLM judge: each eval turns a trace into nouls, choices or scores, such as a noul per claim on whether tool results back it, and a trace's evals go out as one request. The README example ran eight in 0.33 s for $0.00006. Kev or Laya run it locally. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · openlayer-ai · `Py` · call site [`src/jevals/backends/typesafe.py`](https://github.com/openlayer-ai/jevals/blob/HEAD/src/jevals/backends/typesafe.py), read 2026-09-22</sub>

- **[mu](https://github.com/qybaihe/mu)** — Coding agent and desktop app built on pi that asks Jev at 40 decision points which tool-output chunks enter the context, which stale tool results to drop, whether a rule-flagged command was asked for and whether fetched pages or MCP output carry injected instructions.
  <sub>`Project` · ★100+ · qybaihe · `TS` · `choice` · `noul` · `score` · call site [`packages/kyrn-judge/src/providers/typesafe.ts`](https://github.com/qybaihe/mu/blob/HEAD/packages/kyrn-judge/src/providers/typesafe.ts) · ⚠ `self-submitted`</sub>

- **[OnlyRead](https://github.com/onlyreadai/onlyread)** — Chrome extension that keeps browser agents read-only on the sites you pick: rules, per-site decoders and a verdict cache settle most requests, and Jev answers a noul on the rest (does this request create, modify or delete stored data?); code allows, blocks or sends the middle band to a review model. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · onlyreadai · `TS` · `noul` · call site [`extension/src/background/judge/jev.ts`](https://github.com/onlyreadai/onlyread/blob/HEAD/extension/src/background/judge/jev.ts), read by a model 2026-11-08 · ⚠ `self-submitted`</sub>

- **[pi-jev](https://github.com/y0usaf/pi-jev)** — A decision layer for a coding agent: a measured tool-call gate plus a typed ask for calibrated answers.
  <sub>`Plugin` · ★100+ · y0usaf · `TS` · call site [`src/client.ts`](https://github.com/y0usaf/pi-jev/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[tev1-4B-experimental](https://github.com/togethercomputer/tev1)** — Together AI fine-tuned Qwen3.5-4B to answer decisions with one option letter. In a paired rerun of three public Jev benchmarks it scored 50.6% on phishing against Jev 1.13's 62.9%, 93.3% on tool risk for both, and 96.3% against 100% on ticket routing. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★100+ · togethercomputer · `Py` · `choice` · call site [`evaluation/public-third-party/run.py`](https://github.com/togethercomputer/tev1/blob/HEAD/evaluation/public-third-party/run.py), read by a model 2026-11-05</sub>

- **[vexjoy-agent](https://github.com/notque/vexjoy-agent)** — Toolkit of 44 agents, 63 skills and 79 hooks routed from plain-English requests. Its /d router asks Jev to classify a request and gates dispatch on whether the route keeps the requested outcome; its auto-compact plugin, past 60% context, asks three nouls per unclear tool call and prunes verbatim. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · notque · `Py` · call site [`plugins/jev-auto-compact/hooks/jev-auto-compact.mjs`](https://github.com/notque/vexjoy-agent/blob/HEAD/plugins/jev-auto-compact/hooks/jev-auto-compact.mjs), read 2026-09-22</sub>

- **[wrongstack](https://github.com/WrongStack/WrongStack)** — Open-source coding agent with its own kernel, memory, multi-agent fleet and permission policy, run from a terminal, TUI or browser. An opt-in TypeSafe service asks Jev typed choice, noul and score questions to suggest skills and classify dispatch, and the agent can call Jev as a tool. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · wrongstack · `TS` · call site [`packages/core/src/typesafe/client.ts`](https://github.com/WrongStack/WrongStack/blob/HEAD/packages/core/src/typesafe/client.ts), read 2026-09-22</sub>

- **[youtube-sponsor-detection](https://github.com/trungdq88/youtube-sponsor-detection)** — Chrome extension that skips YouTube sponsor reads: per 80-line transcript window, a Jev noul asks if a read starts there and a choice names the line, then nouls on short phrases place the cut; code maps lines to seconds. Audio modes ask Jev every few seconds if a read is on. Default skip bar: 70%. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · trungdq88 · `JS` · call site [`extension/lib/jev.js`](https://github.com/trungdq88/youtube-sponsor-detection/blob/HEAD/extension/lib/jev.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[/slopgap](https://github.com/OptikToolsGit/Slopgap)** — Supervisor skill for coding agents that runs about 225 fast Jev checks on the agent's live thinking, chat and tool calls, flags drift to a separate monitor chat, and nudges, stops or logs an agent that misbehaves. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · OptikToolsGit · `JS` · `noul` · `choice` · `score` · call site [`slopgap/skill/scripts/slopgap_config.mjs`](https://github.com/OptikToolsGit/Slopgap/blob/HEAD/slopgap/skill/scripts/slopgap_config.mjs), read by a model 2026-12-18</sub>

- **[AI 海龟汤 (AI Turtle Soup)](https://github.com/zerotang05/situation-puzzle)** — Lateral-thinking puzzle game hosted by Jev: each player question gets a choice of Yes, No or Irrelevant, a written solution is ruled Solved, Close or Not yet, and submitted puzzles are reviewed before the public library. A verdict below the confidence threshold goes to a MiniMax model. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · zerotang05 · `TS` · `choice` · call site [`packages/jev/src/config.ts`](https://github.com/zerotang05/situation-puzzle/blob/HEAD/packages/jev/src/config.ts), read by a model 2026-11-12</sub>

- **[augustus](https://github.com/24601/Augustus)** — Agent skill for the decision-model class (classifiers, encoders/decoders, specialized AR heads, System One). TypeSafe Jev is the dominant exemplar. Composition algebra, question design, validation gates. MIT.
  <sub>`Plugin` · ★10+ · 24601 · `Py` · call site [`.agents/skills/augustus/SKILL.md`](https://github.com/24601/Augustus/blob/HEAD/.agents/skills/augustus/SKILL.md), read 2026-09-24</sub>

- **[CodeOtter](https://github.com/dharmeshgurnani/CodeOtter)** — Self-hosted AI code review that scores every pull request: when a System One model is set up it owns the six 0-100 scores and the nine yes/no merge gates, and a language model writes the review text. Jev is the default System One provider when TYPESAFE_API_KEY is set. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · dharmeshgurnani · `TS` · call site [`core/models.ts`](https://github.com/dharmeshgurnani/CodeOtter/blob/HEAD/core/models.ts), read by a model 2026-12-11</sub>

- **[diffjury](https://github.com/raihankhan-rk/diffjury)** — DiffJury — TypeSafe Jev PR risk router + code review coach <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · raihankhan-rk · `TS` · call site [`src/lib/review.ts`](https://github.com/raihankhan-rk/diffjury/blob/HEAD/src/lib/review.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[dsh-jev-interceptor](https://github.com/AskTheWay/dsh-jev-interceptor)** — ⚡ Millisecond System-1 judgement for every tool call in DeepSeek Harness — Jev-powered risk classification & evidence-gated auto-approval. Fail-closed by construction. dsh 生态第一个 System-1 决策插件 <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · asktheway · `TS` · call site [`src/config.ts`](https://github.com/AskTheWay/dsh-jev-interceptor/blob/HEAD/src/config.ts), read 2026-09-24</sub>

- **[dsh-jev-plugin](https://github.com/jackie-cqz/dsh-jev-plugin)** — DeepSeek Harness plugin that gives agents Jev's noul, choice and score as tools, and can also use Jev as a pre-execution risk gate (a score over risk levels that denies a tool call, asks for approval or lets it run), a review of tool results and a model router. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · jackie-cqz · `TS` · `noul` · `choice` · `score` · call site [`src/client.ts`](https://github.com/jackie-cqz/dsh-jev-plugin/blob/HEAD/src/client.ts), read by a model 2026-11-08</sub>

- **[dsh-jev-tools](https://github.com/HorusJiang/dsh-jev-tools)** — DeepSeek Harness plugin asking Jev, before tool output enters the context, which segments of a long read or fetch matter (kept by rank, not threshold), whether a fetched page holds instructions aimed at an AI (warned at 0.75, left unchanged), which skill to suggest, and if a done claim has evidence. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · horusjiang · `TS` · call site [`src/config.ts`](https://github.com/HorusJiang/dsh-jev-tools/blob/HEAD/src/config.ts), read 2026-09-24</sub>

- **[dsh-plugin-jev](https://github.com/cyberofficial/dsh-plugin-jev)** — Plugin for the DSH Web GUI that gives its agent a jev_ask tool for judgement calls and guards shell commands: before one runs, Jev scores how dangerous it is and whether its effects can be undone, on top of user-written blocked-command rules. Monitor mode by default; enforce blocks. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · cyberofficial · `JS` · `choice` · `noul` · `score` · call site [`lib/index.js`](https://github.com/cyberofficial/dsh-plugin-jev/blob/HEAD/lib/index.js), read by a model 2026-11-04 · ⚠ `no licence`</sub>

- **[DSPy System One agent patterns](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns)** — Six-step DSPy tutorial that builds one coding agent: a frontier model writes code in a dspy.RLM sandbox while Jev, through DSPy's TypeSafe LM, answers the agent's closed questions: is a command safe to run, which tool fits, how much of a past turn matters, and can a step be delegated. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · cmpnd-ai · `Py` · `noul` · `choice` · `score` · call site [`config.py`](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns/blob/HEAD/config.py), read by a model 2026-12-11 · ⚠ `no licence`</sub>

- **[flue-jev-demo](https://github.com/matthewp/flue-jev-demo)** — Flue agent routing with TypeSafe Jev through Cloudflare AI Gateway <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · matthewp · `TS` · call site [`src/flue-jev.ts`](https://github.com/matthewp/flue-jev-demo/blob/HEAD/src/flue-jev.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[guardrails-md](https://github.com/berget-ai/guardrails-md)** — Not Jev by default: a gate for opencode, pi and Claude Code that asks a System One model three Noul questions about each bash command (destructive, leaks credentials, breaks the repository's GUARDRAILS.md) and blocks it above 0.7, failing closed, using Berget's berget/bev. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · berget-ai · `TS` · `noul` · cited file [`core.ts`](https://github.com/berget-ai/guardrails-md/blob/HEAD/core.ts), read by a model 2026-11-05 · ⚠ `not Jev itself`</sub>

- **[hermes-jev](https://github.com/keeltrace/hermes-nerve)** — Typed System One decisions, ranking, verification, and an opt-in Hermes tool gate using TypeSafe Jev.
  <sub>`Project` · ★10+ · keeltrace · `Py` · call site [`hermes_nerve/client.py`](https://github.com/keeltrace/hermes-nerve/blob/HEAD/hermes_nerve/client.py), read 2026-09-22</sub>

- **[hermes-jev-approvals](https://github.com/anpicasso/hermes-jev-approvals)** — Hermes Agent plugin that serves its smart command approvals with Jev: for each command it asks six questions (a verdict, whether policy allows it, its blast radius, whether it argues for itself, whether it reads secrets or sends data out) and approves, denies or escalates. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · anpicasso · `Py` · `choice` · `noul` · `score` · call site [`plugin/__init__.py`](https://github.com/anpicasso/hermes-jev-approvals/blob/HEAD/plugin/__init__.py), read by a model 2026-12-04</sub>

- **[is-malicious](https://github.com/luantak/is-malicious)** — A codebase scanner that helps you not run malicous code <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · luantak · `TS` · call site [`src/jev.ts`](https://github.com/luantak/is-malicious/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[jes](https://github.com/everafterlabs/jes)** — Open-source guardrails for AI agents: policies ask a decision model whether a prompt, retrieved page, skill, subagent, tool call, tool result or response carries prompt injection, a jailbreak, a data leak or a risky action, and block at your own threshold. Secrets and PII are redacted locally first. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · everafterlabs · `Py` · `noul` · `choice` · call site [`src/jes/backend.py`](https://github.com/everafterlabs/jes/blob/HEAD/src/jes/backend.py), read by a model 2026-11-02</sub>

- **[Jev Guard](https://github.com/gulbaki/jev-llm-guard)** — Guardrail for text an LLM app handles, whether user input, retrieved content, tool output or model output: Jev answers a noul for each of the ten OWASP LLM Top 10 risks, plus the attack type and a severity score, and a versioned local policy turns them into allow, review or block. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · gulbaki · `JS` · `noul` · `choice` · `score` · call site [`src/guard.js`](https://github.com/gulbaki/jev-llm-guard/blob/HEAD/src/guard.js), read by a model 2026-11-03</sub>

- **[JEV Jornada](https://github.com/caio-moliveira/workshop-jev)** — Workshop sales agent in LangGraph, in Portuguese, whose decisions (three guardrail nouls, a choice of which of seven queries answers the question, three nouls checking the reply is faithful) go to Jev, to an OpenAI or Anthropic LLM, or both, comparing accuracy, latency, tokens and cost. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · caio-moliveira · `Py` · `noul` · `choice` · call site [`backend/app/providers/jev.py`](https://github.com/caio-moliveira/workshop-jev/blob/HEAD/backend/app/providers/jev.py), read by a model 2026-11-03 · ⚠ `no licence` `3rd-party key`</sub>

- **[JEV Safety Gateway](https://github.com/dark-hxx/jev-safety-gateway)** — Reverse proxy between nginx and an OpenAI-compatible LLM backend that extracts each request's user input, asks Jev a noul on whether it is safe, and blocks harmful requests while passing the rest through; rotates over several API keys. Chinese-first docs. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · dark-hxx · `Go` · `noul` · call site [`internal/jev/client.go`](https://github.com/dark-hxx/jev-safety-gateway/blob/HEAD/internal/jev/client.go), read by a model 2026-10-24</sub>

- **[JEV Trading Command Center](https://github.com/mars-tw/jev-trading-command-center)** — Paper-trading research app with a 3D command center. For a USDT futures symbol it asks Jev the direction for the next 1 to 4 bars (long, short or no trade), a `score` for entry quality and three `noul`s (valid setup, trap risk, acceptable risk); code gates every simulated entry on the answers. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · mars-tw · `Py` · `choice` · `score` · `noul` · call site [`scanner/jev_client.py`](https://github.com/mars-tw/jev-trading-command-center/blob/HEAD/scanner/jev_client.py), read by a model 2026-10-28</sub>

- **[Jev tutorial (FastCampus)](https://github.com/teddylee777/fastcampus-jev)** — Korean course that attaches Jev to a DeepAgents (LangGraph) agent through OpenRouter, with 13 notebooks and a sample app: Jev picks tools, acts as a guardrail and gates risky actions, while the LLM does the talking. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · teddylee777 · `Py` · `choice` · `noul` · `score` · call site [`jev_agent/jev.py`](https://github.com/teddylee777/fastcampus-jev/blob/HEAD/jev_agent/jev.py), read by a model 2026-12-11</sub>

- **[jev-axi](https://github.com/shiftynick/jev-axi)** — CLI that puts Jev in front of coding agents: a Claude Code or Codex hook asks whether each command is destructive or leaks secrets and blocks it or asks, and recipes review diffs, triage build logs, gate commits and pushes, and rank files; a GitHub Action is included. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · shiftynick · `TS` · `noul` · `score` · `choice` · call site [`src/recipes/questions.ts`](https://github.com/shiftynick/jev-axi/blob/HEAD/src/recipes/questions.ts), read by a model 2026-12-04 · ⚠ `vendor numbers`</sub>

- **[jev-belay](https://github.com/valentynkit/jev-belay)** — Claude Code Stop hook that blocks an unverified done: reads the transcript for evidence, asks Jev once, fails open on everything else <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · valentynkit · `JS` · call site [`belay.mjs`](https://github.com/valentynkit/jev-belay/blob/HEAD/belay.mjs), read 2026-09-24</sub>

- **[jev-benchmarks](https://github.com/AbdelStark/jev-benchmarks)** — Probability-aware evaluation for typed decision models: calibration, selective risk, latency, and reproducible benchmarks. <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · abdelstark · `Py` · call site [`src/jev_benchmarks/adapters/jev.py`](https://github.com/AbdelStark/jev-benchmarks/blob/HEAD/src/jev_benchmarks/adapters/jev.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-cli (jevctl)](https://github.com/Nasrallah-AL/jev-cli)** — Command-line tool (npm jevctl) for typed judgments: verify asks Jev whether evidence supports, contradicts or says nothing about each claim and which item it rests on, and other commands screen for injection, classify, extract, find, rerank, match, route, gate tool calls and compact transcripts. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Nasrallah-AL · `TS` · `choice` · call site [`src/core/verify.ts`](https://github.com/Nasrallah-AL/jev-cli/blob/HEAD/src/core/verify.ts), read by a model 2026-12-04</sub>

- **[jev-dspy-lab](https://github.com/jmanhype/jev-dspy-lab)** — Reproducible calibration and selective-risk benchmarks for Jev/TypeSafe decisions in DSPy workflows <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · jmanhype · `Py` · call site [`src/jev_dspy_lab/live.py`](https://github.com/jmanhype/jev-dspy-lab/blob/HEAD/src/jev_dspy_lab/live.py), read 2026-09-22</sub>

- **[jev-edge](https://github.com/kiwi0719/jev-edge)** — Admission control at the traffic edge (OpenResty, APISIX, Envoy, a Cloudflare Worker, Node middleware or LiteLLM proxy): after cheap rules pass a request, it asks Jev noul questions such as whether the incoming text tries to inject instructions, and blocks, flags or lets it through. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · kiwi0719 · `Lua` · `noul` · call site [`adapters/openresty/lib/resty/jev/providers/jev.lua`](https://github.com/kiwi0719/jev-edge/blob/HEAD/adapters/openresty/lib/resty/jev/providers/jev.lua), read by a model 2026-12-05 · ⚠ `vendor numbers`</sub>

- **[jev-engineering](https://github.com/eugeniughelbur/jev-engineering)** — Claude Code PreToolUse gate: regex hard rules and a read-only allowlist first, then one Noul and one Choice decide allow, ask or deny, so clearly safe commands skip the permission prompt. Codex, Cursor and OpenCode adapters, plus a review-router GitHub Action.
  <sub>`Plugin` · ★10+ · eugeniughelbur · `Py` · `noul` · `choice` · call site [`jev_gate.py`](https://github.com/eugeniughelbur/jev-engineering/blob/HEAD/jev_gate.py), read 2026-09-28 · ⚠ `self-submitted`</sub>

- **[jev-harness](https://github.com/AntonioCoppe/jev-harness)** — Decision harness for TypeSafe Jev — confidence gates, shadow mode, recipes, and evals. Claude CLI 48.9s → Jev 1.3s on the same row-filter job. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · antoniocoppe · `TS` · call site [`demos/proof/row-filter/run.ts`](https://github.com/AntonioCoppe/jev-harness/blob/HEAD/demos/proof/row-filter/run.ts), read 2026-09-22</sub>

- **[jev-harness](https://github.com/ismaelsoilet/jev-harness)** — Decision gates for AI coding agents (CLI, MCP server, CI hook; Python, TypeScript and Rust SDKs): offline heuristics first, then optional Jev judgments on whether a failing test log needs the LLM, whether to abort a fix loop, which model tier and reasoning effort to use, and if a step is done. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · ismaelsoilet · `Py` · call site [`src/jev_harness/client.py`](https://github.com/ismaelsoilet/jev-harness/blob/HEAD/src/jev_harness/client.py), read 2026-09-24</sub>

- **[jev-judge-mcp](https://github.com/PyModel/jev-judge-mcp)** — Typed judgment tools for MCP agents. TypeSafe's Jev model as verify, screen, find, classify, rerank, decide, compare, extract, review, gate, and score: the model judges, policy decides auto, review, or escalate. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · pymodel · `Py` · call site [`src/jev_judge_mcp/domain/questions.py`](https://github.com/PyModel/jev-judge-mcp/blob/HEAD/src/jev_judge_mcp/domain/questions.py), read 2026-09-24</sub>

- **[jev-kit](https://github.com/jonathanavis96/jev-kit)** — Claude Code kit: a PreToolUse guard where a free pre-filter passes about 93% of tool calls and Jev judges the rest (allow, warn, rewrite or block; fails open), sub-agent sizing, and Jev wired into file search, browsing and review. The author reports 9/9 browser runs at 0.0008 USD of Claude spend. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · jonathanavis96 · `Py` · `choice` · `noul` · call site [`vendor/jev-ultrafast/jev_ultrafast/model.py`](https://github.com/jonathanavis96/jev-kit/blob/HEAD/vendor/jev-ultrafast/jev_ultrafast/model.py), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[jev-macos-loop](https://github.com/jcpsimmons/jev-macos-loop)** — Computer-use agent for native macOS apps on Apple silicon: OmniParser CoreML, Apple Vision OCR and accessibility labels find a window's controls locally, and Jev picks the next action with a choice from the observed text, never pixels. Input is guarded, and benchmarks check results, not Jev's DONE. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · jcpsimmons · `JS` · call site [`src/providers.mjs`](https://github.com/jcpsimmons/jev-macos-loop/blob/HEAD/src/providers.mjs), read 2026-09-22</sub>

- **[jev-mcp](https://github.com/burnigtm/jev-mcp)** — MCP server that puts TypeSafe Jev on the coding loop in Cursor, Codex, and any MCP client <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · burnigtm · `TS` · call site [`src/typesafe.ts`](https://github.com/burnigtm/jev-mcp/blob/HEAD/src/typesafe.ts), read 2026-09-24</sub>

- **[jev-mcp](https://github.com/legostin/jev-mcp)** — MCP server that lets Claude Code, Codex and other agents drive a real Chrome browser: Jev answers choices, nouls and scores, such as which element is the departure-city input or whether a click worked; it acts when sure, retries reversible steps and asks the agent before anything irreversible. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · legostin · `TS` · `choice` · `noul` · `score` · call site [`src/core/jev/client.ts`](https://github.com/legostin/jev-mcp/blob/HEAD/src/core/jev/client.ts), read by a model 2026-11-09</sub>

- **[Jev-Moderation-Bot](https://github.com/brainstormity/S1-Discord-Moderator)** — A Discord moderation bot: a Choice tiers each message while a Noul carries ban urgency, and an admin pardon is fed back as a safe precedent in later requests.
  <sub>`Project` · ★10+ · brainstormity · `Py` · `choice` · `noul` · call site [`typesafe/__init__.py`](https://github.com/brainstormity/S1-Discord-Moderator/blob/HEAD/typesafe/__init__.py), read 2026-09-22</sub>

- **[jev-permission-gate](https://github.com/madisonrickert/jev-permission-gate)** — Claude Code mod that puts Jev in front of auto mode's permission classifier: for each tool call Jev answers eight yes/no questions in one request (does it serve your request, plus risk checks), and fixed thresholds allow it, deny it or defer it to the built-in classifier. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · madisonrickert · `TS` · `noul` · call site [`hooks/typesafe.ts`](https://github.com/madisonrickert/jev-permission-gate/blob/HEAD/hooks/typesafe.ts), read by a model 2026-11-01</sub>

- **[jev-resilience](https://github.com/Vicente-MD/jev-resilience)** — Spring Boot starter for WebFlux: @SemanticCircuitBreaker methods send each emitted body to Jev by default (other decision models or a heuristic are opt-in) as a noul on whether an HTTP 200 hides an error; above the 0.85 default threshold it raises an exception circuit breakers count. Fails open. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · vicente-md · `Java` · `noul` · call site [`src/main/java/ai/jev/resilience/client/JevEvaluationService.java`](https://github.com/Vicente-MD/jev-resilience/blob/HEAD/src/main/java/ai/jev/resilience/client/JevEvaluationService.java), read by a model 2026-12-09</sub>

- **[jev-router (dirien)](https://github.com/dirien/jev-router)** — Local pass-through proxy for Claude Code and the Codex CLI: on each message a person writes, Jev picks the model tier the work needs (a Choice), with optional yes/no guards for risky operations and routing claims; within a session it only moves up, to protect the prompt cache. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · dirien · `JS` · `choice` · `noul` · call site [`src/jev.mjs`](https://github.com/dirien/jev-router/blob/HEAD/src/jev.mjs), read by a model 2026-11-02</sub>

- **[jev-security-scan](https://github.com/win4r/jev-security-scan)** — 使用 TypeSafe Jev 审查 Skill 与 MCP 可疑行为 \| Review Agent Skills and MCP code with Jev, static evidence, and explicit coverage gaps <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · win4r · `Py` · call site [`scripts/jev_client.py`](https://github.com/win4r/jev-security-scan/blob/HEAD/scripts/jev_client.py), read 2026-09-24</sub>

- **[jev-sentinel](https://github.com/harshwasan/jev-sentinel)** — Pi coding-agent extension: TypeSafe Jev checks for tool calls, tool outputs and replies (prompt injection, approvals, secret scrubbing, task pinning) <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · harshwasan · `TS` · call site [`src/guard.ts`](https://github.com/harshwasan/jev-sentinel/blob/HEAD/src/guard.ts), read 2026-09-24</sub>

- **[jev-sim-use](https://github.com/Ryu0118/jev-sim-use)** — Navigator for the iOS Simulator and Android devices built on sim-use: given a goal, each step is one Jev request asking which on-screen operation and target come next, whether that step finishes the goal and whether a tap is irreversible. When unsure it stops and leaves a session for your agent. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Ryu0118 · `Swift` · `choice` · `noul` · call site [`Sources/JevSimUseKit/Agent/JevStepPlanner.swift`](https://github.com/Ryu0118/jev-sim-use/blob/HEAD/Sources/JevSimUseKit/Agent/JevStepPlanner.swift), read by a model 2026-11-03</sub>

- **[jev-web-analyzer](https://github.com/replynodes/jev-web-analyzer)** — See what Jev thinks about your SaaS website — powered by ReplyNodes web context and Vercel AI Gateway. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · replynodes · `TS` · call site [`app/api/analyze/route.ts`](https://github.com/replynodes/jev-web-analyzer/blob/HEAD/app/api/analyze/route.ts), read 2026-09-22</sub>

- **[jev_antispam_bot](https://github.com/backmeupplz/jev_antispam_bot)** — Minimal grammY Telegram anti-spam bot powered by TypeSafe Jev <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · backmeupplz · `TS` · call site [`src/spam.ts`](https://github.com/backmeupplz/jev_antispam_bot/blob/HEAD/src/spam.ts), read 2026-09-22</sub>

- **[JevAgentHarness](https://github.com/JevAgentHarness/JevAgentHarness)** — Local OpenAI-compatible proxy for coding agents: before each step it asks Jev whether the agent's next step is routine or hard and sends it to a cheap or strong model, and optional decision points predict the tool, accept a finish, flag a stuck agent or give risky commands a second look. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · JevAgentHarness · `Py` · `choice` · call site [`src/jevagentharness/decision.py`](https://github.com/JevAgentHarness/JevAgentHarness/blob/HEAD/src/jevagentharness/decision.py), read by a model 2026-11-27 · ⚠ `vendor numbers`</sub>

- **[jevc](https://github.com/doronp/jevc)** — Compile agent policy prose into deterministic verdict programs: narrow evidence questions for the model, the verdict computed in code. Install: npm i -g jev-compiler <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · doronp · `TS` · call site [`src/runtime.ts`](https://github.com/doronp/jevc/blob/HEAD/src/runtime.ts), read 2026-09-24</sub>

- **[jevloop](https://github.com/zjunlp/JevLoop)** — The agent loop where decisions don't cost a large language model call. Zero deps, runs offline, no API key needed. <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · zjunlp · `TS` · call site [`bench/compare.ts`](https://github.com/zjunlp/JevLoop/blob/HEAD/bench/compare.ts), read 2026-09-22</sub>

- **[JevPR](https://github.com/HexyeDEV/JevPR)** — PR Risk review, automated by Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · hexyedev · `Py` · call site [`src/JevPR/providers/jev.py`](https://github.com/HexyeDEV/JevPR/blob/HEAD/src/JevPR/providers/jev.py), read 2026-09-24</sub>

- **[macos-computer-use-kit](https://github.com/Sur-Cai/macos-computer-use-kit)** — AX-first computer use for AI agents on macOS with optional Jev (TypeSafe System One) semantic guards: calibrated target/input judgments before an irreversible action, decisions kept in code. Accessibility-tree targeting, window-scoped input, clipboard-safe paste, read-back verification…
  <sub>`Plugin` · ★10+ · sur-cai · `Py` · call site [`src/macos_computer_use/jev.py`](https://github.com/Sur-Cai/macos-computer-use-kit/blob/HEAD/src/macos_computer_use/jev.py), read 2026-09-24</sub>

- **[nachalnik](https://github.com/ljedrz/nachalnik)** — A transparent agent runtime in Rust: context, tools, permissions and requests as explicit state. Plus an MCP bridge and a terminal agent. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · ljedrz · `Rs` · call site [`nachalnik-providers/src/system1.rs`](https://github.com/ljedrz/nachalnik/blob/HEAD/nachalnik-providers/src/system1.rs), read by a model 2026-11-05</sub>

- **[omo-jev-plugin](https://github.com/brianhong-dev/omo-jev-plugin)** — Plugin for the OmO and senpi coding agents that asks Jev which loaded skill and next tool fit the task, whether recent results repeat a failure and whether the work looks complete; in act mode also which model and thinking level to use and whether to block a tool call. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · brianhong-dev · `TS` · `noul` · `choice` · `score` · call site [`src/decision.ts`](https://github.com/brianhong-dev/omo-jev-plugin/blob/HEAD/src/decision.ts), read by a model 2026-11-01</sub>

- **[OpenCode plugin for decision models](https://github.com/atvari-eu/opencode-decisions)** — OpenCode plugin where Jev screens tool results for junk and prompt injection, vets permission requests, picks the model and reasoning effort for each turn, keeps or drops tool calls during compaction, checks whether the agent stopped early and searches code by meaning. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · atvari-eu · `TS` · `noul` · `choice` · `score` · call site [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts), read by a model 2026-11-20</sub>

- **[patdown](https://github.com/tyler-dot-earth/patdown)** — Block, steer, and "fuzzy lint" with Jev to make agents follow your rules and conventions. CLI, github action, pi package, and more. Built with Effect.
  <sub>`Project` · ★10+ · tyler-dot-earth · `TS` · call site [`apps/patdown/src/typesafe-judge.ts`](https://github.com/tyler-dot-earth/patdown/blob/HEAD/apps/patdown/src/typesafe-judge.ts), read 2026-09-22</sub>

- **[Pi Jev Guard](https://github.com/zszz3/Pi-Jev-Guide)** — Plugin for the Pi coding agent that checks tool calls before they run: local rules confirm or block risky shell commands, and Jev answers four yes/no questions per call (destructive, unauthorised upload, off task, against a rule). It also redacts credentials in tool output and asks for verification. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · zszz3 · `TS` · `noul` · `choice` · call site [`src/judge.ts`](https://github.com/zszz3/Pi-Jev-Guide/blob/HEAD/src/judge.ts), read by a model 2026-11-01</sub>

- **[pi-jev-router](https://github.com/mejiasd3v/pi-jev-router)** — Automatic model routing for Pi using TypeSafe's Jev through Vercel AI Gateway <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · mejiasd3v · `JS` · call site [`index.ts`](https://github.com/mejiasd3v/pi-jev-router/blob/HEAD/index.ts), read 2026-09-22</sub>

- **[pi-quiet-ask](https://github.com/HyunjunJeon/pi-quiet-ask)** — TypeSafe Jev as the pi coding agent's quiet decision layer <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · hyunjunjeon · `TS` · call site [`bench/src/jev_bench/providers/jev.py`](https://github.com/HyunjunJeon/pi-quiet-ask/blob/HEAD/bench/src/jev_bench/providers/jev.py), read 2026-09-22</sub>

- **[pi-verdict](https://github.com/jesset/pi-verdict)** — A minimal permission gate for Pi in the style of Claude Code's auto mode <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · jesset · `TS` · call site [`extensions/pi-verdict.ts`](https://github.com/jesset/pi-verdict/blob/HEAD/extensions/pi-verdict.ts), read by a model 2026-11-05</sub>

- **[RLCDAlignBench (Just Ask Jev)](https://github.com/sumleo/rlcdalignbench)** — Benchmark and paper code (arXiv 2609.29429) testing Jev as a zero-shot detector of AI alignment failures: 7,193 labelled model outputs across 44 benchmarks and ten failure types, from sycophancy and jailbreaks to reward hacking. Each sample goes to Jev in one request with a set of typed questions. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · sumleo · `Py` · `noul` · `choice` · `score` · call site [`code/run_jev.py`](https://github.com/sumleo/rlcdalignbench/blob/HEAD/code/run_jev.py), read by a model 2026-11-01</sub>

- **[skimmer](https://github.com/dorkitude/skimmer)** — CLI that cuts pages, files and lists down to what serves a goal: each ~2,000-character chunk or list item gets one Jev yes/no, does this help with the goal, and only kept parts come back, in order. An optional second question flags text trying to steer the reader: a filter, not a security boundary. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · dorkitude · `Go` · `noul` · call site [`internal/jev/client.go`](https://github.com/dorkitude/skimmer/blob/HEAD/internal/jev/client.go), read by a model 2026-10-31</sub>

- **[solvi](https://github.com/solvi-ai/solvi)** — Python runtime with a System One API adapter: Jev, an LLM or a local checkpoint proposes typed answers; hard checks, rules and calibrated thresholds decide, abstain or escalate to a person, and every decision is a hash-chained replayable trace.
  <sub>`SDK` · ★10+ · mxkuzn · `Py` · `choice` · `noul` · call site [`src/solvi/core/deciders/systemone.py`](https://github.com/solvi-ai/solvi/blob/HEAD/src/solvi/core/deciders/systemone.py), read 2026-10-23 · ⚠ `self-submitted`</sub>

- **[toolgate](https://github.com/RiskAverseTech/toolgate)** — Open auto mode for AI agents — a calibrated tool-call firewall powered by TypeSafe Jev. Ships as a Claude Code hook <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · ★10+ · riskaversetech · `TS` · call site [`src/backends/typesafe.ts`](https://github.com/RiskAverseTech/toolgate/blob/HEAD/src/backends/typesafe.ts), read 2026-09-22</sub>

- **[TRA](https://github.com/bijectivelabs/bitra)** — Crypto trading desk with deterministic execution. Before a rule's new entry its event guard asks Jev about recent headlines: the event's kind as a choice in two orders, nouls on whether it concerns the asset and the market, and a noul screening machine-addressed instructions. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · bijectivelabs · `Py` · `choice` · `noul` · call site [`src/trading_research_agents/llm/providers/typesafe.py`](https://github.com/bijectivelabs/bitra/blob/HEAD/src/trading_research_agents/llm/providers/typesafe.py), read by a model 2026-11-12</sub>

- **[x402check](https://github.com/caiovicentino/jev-risk-check-provider)** — Pre-payment risk-check provider for x402 agents and wallets: sanctions lists, phishing feeds, transaction simulation and drainer-kit fingerprints, plus Jev nouls, a choice and a score that read what the agent acted on for injected instructions. Verdicts are signed attestations. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · caiovicentino · `TS` · `noul` · `choice` · `score` · call site [`src/jev.ts`](https://github.com/caiovicentino/jev-risk-check-provider/blob/HEAD/src/jev.ts), read by a model 2026-10-24 · ⚠ `marketing`</sub>

- **[actiongate-jev](https://github.com/omkarghugarkar007/actiongate-jev)** — Open-source Jev tool-calling authorization gateway for AI agents: deterministic policy, exact-action single-use permits, MCP and HTTP enforcement. <sub>(upstream description)</sub>
  <sub>`Plugin` · omkarghugarkar007 · `TS` · call site [`packages/decision-provider/src/typesafe-jev.ts`](https://github.com/omkarghugarkar007/actiongate-jev/blob/HEAD/packages/decision-provider/src/typesafe-jev.ts), read 2026-09-22</sub>

- **[agent-fastpath](https://github.com/abhishekswe/agent-fastpath)** — Jev MCP server: a decision layer for coding agents, built on TypeSafe Jev (System One model). Ship gates, risk checks, file triage that keeps files out of context, and a safe headless browser, with calibrated confidence. For Claude Code, Codex, Cursor. <sub>(upstream description)</sub>
  <sub>`Plugin` · abhishekswe · `TS` · call site [`packages/provider-typesafe/src/client.ts`](https://github.com/abhishekswe/agent-fastpath/blob/HEAD/packages/provider-typesafe/src/client.ts), read 2026-09-22</sub>

- **[agent-gate-loop](https://github.com/Ripwords/agent-gate-loop)** — Reusable GitHub Action: agent fix loop gated by checks, an AI reviewer, and TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · ripwords · `TS` · call site [`src/jev.ts`](https://github.com/Ripwords/agent-gate-loop/blob/HEAD/src/jev.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[agent-handoff-gate](https://github.com/zsoXi/agent-handoff-gate)** — An experimental protocol for evidence-aware agent handoffs, bounded worker continuation, and TypeSafe/Jev-assisted review, with reproducible evaluation. <sub>(earlier upstream description)</sub>
  <sub>`Benchmark` · zsoxi · `Py` · call site [`tools/build_benchmark_prompts.py`](https://github.com/zsoXi/agent-handoff-gate/blob/HEAD/tools/build_benchmark_prompts.py), read 2026-09-22 · ⚠ `one commit` `archived`</sub>

- **[agent-reflex](https://github.com/psygreg/cardinal)** — OpenCode plugin using a System One decision model for two checks: a shell guardrail asks a noul on blocking a command and, when unsure, a choice of its risk (safe, risky, destructive or exfiltration); a confidence tool asks whether the agent's plan is circular. An embeddings model runs the rest. <sub>(written by a model)</sub>
  <sub>`Plugin` · psygreg · `TS` · `noul` · `choice` · call site [`plugins/opencode/decision.ts`](https://github.com/psygreg/cardinal/blob/HEAD/plugins/opencode/decision.ts), read by a model 2026-12-03</sub>

- **[agentmailguard](https://github.com/ivanrvpereira/agentmailguard)** — Daemon between an AI agent and Microsoft 365 or Gmail mail and calendars: Jev screens every message for prompt injection and account-security mail with yes/no questions before the agent sees it, can pick a folder with a choice question, and a policy runs, holds or refuses each write. <sub>(written by a model)</sub>
  <sub>`Project` · ivanrvpereira · `Go` · `noul` · `choice` · call site [`internal/screening/screening.go`](https://github.com/ivanrvpereira/agentmailguard/blob/HEAD/internal/screening/screening.go), read by a model 2026-12-23</sub>

- **[agi-jev-containment](https://github.com/carlosedm10/agi-jev-containment)** — AGI JEV Detection — local AI agent monitor: chain-level malicious-agent detection (TypeSafe Jev + Sentinel), escalate-only L1–L5 containment, Neo4j forensics, AngryRobot dashboard. HackSpain 2026. <sub>(upstream description)</sub>
  <sub>`Project` · carlosedm10 · `Py` · call site [`backend/app/classification/jev.py`](https://github.com/carlosedm10/agi-jev-containment/blob/HEAD/backend/app/classification/jev.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[AiWrangler](https://github.com/kodr-pro/AiWrangler)** — Guardrails that judge a coding agent's plans and diffs against the project's own governing documents: deterministic checks run first, then Jev answers noul, choice and score questions on whether a change follows the protocol spec, review rules and recorded rulings. <sub>(written by a model)</sub>
  <sub>`Plugin` · kodr-pro · `TS` · `noul` · `choice` · `score` · call site [`src/jev/client.ts`](https://github.com/kodr-pro/AiWrangler/blob/HEAD/src/jev/client.ts), read by a model 2026-12-06</sub>

- **[android-jev](https://github.com/FZ2000/android-jev)** — MCP tool that controls an Android phone over adb: at each step it reads the screen and asks Jev which operation, target and app come next (choices), whether the goal is done, and whether the step is consequential and authorised (nouls), then checks the result before saying whether it worked. <sub>(written by a model)</sub>
  <sub>`Project` · FZ2000 · `Py` · `choice` · `noul` · call site [`src/phone_control/jev.py`](https://github.com/FZ2000/android-jev/blob/HEAD/src/phone_control/jev.py), read by a model 2026-11-24</sub>

- **[AskJev](https://github.com/ranjan2829/AskJev)** — AskJev — Jev autopilot for any website + guard on irreversible clicks (TypeSafe System One, not Claude) <sub>(upstream description)</sub>
  <sub>`Project` · ranjan2829 · `TS` · call site [`mcp/src/jev-client.ts`](https://github.com/ranjan2829/AskJev/blob/HEAD/mcp/src/jev-client.ts), read 2026-09-24</sub>

- **[assay-001](https://github.com/jourdanlabs/assay-001)** — ASSAY-001: independent, pre-registered verification of TypeSafe Jev's calibration and type-safety claims. Split verdict, published in full. <sub>(upstream description)</sub>
  <sub>`Project` · jourdanlabs · `Py` · call site [`harness/run.py`](https://github.com/jourdanlabs/assay-001/blob/HEAD/harness/run.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Blackrose](https://github.com/Dino-Kupinic/blackrose)** — Decision layer for LLM apps, in Python and JavaScript: it asks a decision model typed questions about a model's input and output (yes/no, rubric levels, closed choices), applies your confidence thresholds in your own code, and returns allow, review or block with reasons. <sub>(written by a model)</sub>
  <sub>`SDK` · Dino-Kupinic · `Py` · `noul` · `score` · `choice` · call site [`packages/python/src/blackrose/providers/typesafe.py`](https://github.com/Dino-Kupinic/blackrose/blob/HEAD/packages/python/src/blackrose/providers/typesafe.py), read by a model 2026-11-28</sub>

- **[Bouncer](https://github.com/clownware/bouncer)** — Judgment layer for Claude Code tool calls: a PreToolUse hook asks Jev plain-English questions from a YAML policy you own about each proposed call, such as whether a command destroys hard-to-recover work, and a push policy asks whether commits match the diff or leave debugging code behind. <sub>(written by a model)</sub>
  <sub>`Plugin` · clownware · `TS` · `noul` · `choice` · `score` · call site [`src/adapters/jev.ts`](https://github.com/clownware/bouncer/blob/HEAD/src/adapters/jev.ts), read by a model 2026-11-25</sub>

- **[bouncer](https://github.com/Faycall1l/bouncer)** — Research prototype of a fine-tuned typed decision model for live-chat moderation: one pass answers which supplied rule a message breaks, harm and hype scores, and jailbreak and escalation checks, then a gate deletes, allows or escalates. It also serves Jev's /v1/systemone request shape. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · Faycall1l · `Py` · `choice` · `score` · `noul` · cited file [`src/gatekeeper/serve.py`](https://github.com/Faycall1l/bouncer/blob/HEAD/src/gatekeeper/serve.py), read by a model 2026-12-22 · ⚠ `not Jev itself`</sub>

- **[Building a Harness with Jev](https://www.langchain.com/blog/building-a-harness-with-jev)** — LangChain's explainer and integration walkthrough: the three question types, plus model routing and gating risky tool calls before they run.
  <sub>`Article` · Sydney Runkle, Hunter Lovell · `Py` · ⚠ `vendor numbers`</sub>

- **[check-risk](https://github.com/moezubair/check-risk)** — A CLI and GitHub Action that assesses code-change risk using deterministic rules and TypeSafe Jev, recommending checks and reviewers before merge. <sub>(upstream description)</sub>
  <sub>`Project` · moezubair · `TS` · call site [`src/jev.ts`](https://github.com/moezubair/check-risk/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[claude-code-jev](https://github.com/RahulBalakavi/claude-code-jev)** — Experimental Jev permission gate for Claude Code via OpenRouter, with reproducible latency and cost benchmarks <sub>(upstream description)</sub>
  <sub>`Plugin` · rahulbalakavi · `Py` · call site [`src/jev_auto_mode/cli.py`](https://github.com/RahulBalakavi/claude-code-jev/blob/HEAD/src/jev_auto_mode/cli.py), read 2026-09-24 · ⚠ `one commit`</sub>

- **[claude-jev-advisor](https://github.com/delt96/jev-advisor)** — Claude Code hooks that ask Jev yes/no questions: one suggests /compact or /clear at the end of a turn when the conversation is large and the work has reached a stopping point, the other asks before a command deletes real files that cannot be restored. <sub>(written by a model)</sub>
  <sub>`Plugin` · delt96 · `TS` · `noul` · call site [`src/jev.ts`](https://github.com/delt96/jev-advisor/blob/HEAD/src/jev.ts), read by a model 2026-12-23</sub>

- **[claude-jev-plugin](https://github.com/dr-dimitru/claude-jev-plugin)** — TypeSafe Jev semantic guardrails for Claude Code <sub>(upstream description)</sub>
  <sub>`Plugin` · dr-dimitru · `TS` · call site [`dist/client.d.ts`](https://github.com/dr-dimitru/claude-jev-plugin/blob/HEAD/dist/client.d.ts), read 2026-09-22</sub>

- **[ClauJev](https://github.com/civalski/claujev)** — Claude Code plugin in which Jev checks Claude's work before the reply reaches you: scores and nouls compare the turn's real git diff with what Claude says it did and send it back when the work looks unfinished; Jev also scores each request to suggest an effort level and routes subagents. <sub>(written by a model)</sub>
  <sub>`Plugin` · civalski · `JS` · `choice` · `score` · `noul` · call site [`plugins/claujev/hooks/claujev.mjs`](https://github.com/civalski/claujev/blob/HEAD/plugins/claujev/hooks/claujev.mjs), read by a model 2026-11-10</sub>

- **[Clefmail for Google Cloud](https://github.com/dctanner/clefmail-gcloud)** — Self-hosted Gmail sorter on Google Cloud: for each new message it asks a decision model a choice question over your routes, such as a filing label, keep in inbox, suspected phishing or a sender check, and files, archives or holds the mail; Jev is one of three models you can pick. <sub>(written by a model)</sub>
  <sub>`Project` · dctanner · `TS` · `choice` · call site [`src/classifier.ts`](https://github.com/dctanner/clefmail-gcloud/blob/HEAD/src/classifier.ts), read by a model 2026-12-08 · ⚠ `no licence`</sub>

- **[ComfyUI System One](https://github.com/dante01yoon/ComfyUI-SystemOne)** — ComfyUI custom nodes that branch a workflow on a typed judgement, such as which style a prompt wants, whether it is too graphic for children or whether it names a real person, with one dropdown switching the backend between Jev, Laya and Cloudflare's Clef. <sub>(written by a model)</sub>
  <sub>`Plugin` · dante01yoon · `Py` · `choice` · `noul` · `score` · call site [`systemone/backends.py`](https://github.com/dante01yoon/ComfyUI-SystemOne/blob/HEAD/systemone/backends.py), read by a model 2026-11-11</sub>

- **[construct-auto-classifier](https://github.com/godspede/construct-auto-classifier)** — Effect-based safety gate for AI coding agents' shell commands (OpenCode, Antigravity): fast structural rules, then TypeSafe's Jev or a chat model judges what a command does. Certified with Jev at zero dangerous commands allowed. <sub>(upstream description)</sub>
  <sub>`Plugin` · godspede · `TS` · call site [`src/classifier/jev-client.ts`](https://github.com/godspede/construct-auto-classifier/blob/HEAD/src/classifier/jev-client.ts), read 2026-09-24</sub>

- **[daf-jev](https://github.com/docxology/daf-jev)** — daf-jev: composable Python toolkit for TypeSafe's Jev (System One) decision API — question builders, confidence gates, evaluator, calibration, CLI, MCP server, agent skill <sub>(upstream description)</sub>
  <sub>`Plugin` · docxology · `Py` · call site [`src/daf_jev/client.py`](https://github.com/docxology/daf-jev/blob/HEAD/src/daf_jev/client.py), read 2026-09-22</sub>

- **[Decision Model Benchmark](https://github.com/MuShan-bit/decision-moderation-bench)** — Zero-dependency benchmark that runs System One decision models on the same content-moderation and vision datasets and compares accuracy, F1, confusion matrices, calibration and latency. Jev is one provider beside Alibaba's decision-model, StartLux, Cloudflare Clef and Kairos. <sub>(written by a model)</sub>
  <sub>`Benchmark` · MuShan-bit · `JS` · `choice` · call site [`server/lib/env.mjs`](https://github.com/MuShan-bit/decision-moderation-bench/blob/HEAD/server/lib/env.mjs), read by a model 2026-12-13</sub>

- **[Decision Models as Guardrails](https://dm-as-guardrails.raxitlabs.com)** — Asks Jev 1.13.0, Jev 1.14.0 and 17 other systems, Bedrock Guardrails among them, the same 9,975 labelled guardrail checks in six suites. Jev answers each as a noul; 0.5 or more blocks, nothing tuned per model. Reports balanced accuracy with 95% intervals and USD per 1,000 checks at list price.
  <sub>`Benchmark` · raxIT Labs · `Py` · `noul` · `score` · call site [`benchmark/goldrails_bench/systemone.py`](https://github.com/raxITlabs/decision-models-as-guardrails/blob/HEAD/benchmark/goldrails_bench/systemone.py) · ⚠ `self-submitted`</sub>

- **[Doppio](https://github.com/bigai-nlco/doppio)** — Full-duplex voice agent for macOS that listens while it speaks and works in your apps. Jev, with screenshots, picks each next desktop step from the candidates on screen or none, classifies what the request asks for, and allows or denies risky input; a reasoning LLM resolves what Jev is unsure of. <sub>(written by a model)</sub>
  <sub>`Project` · bigai-nlco · `Py` · `choice` · call site [`doppio/providers/choices.py`](https://github.com/bigai-nlco/doppio/blob/HEAD/doppio/providers/choices.py), read by a model 2026-12-31 · ⚠ `3rd-party key`</sub>

- **[DOXA](https://github.com/docwilde/doxa)** — Rust terminal workspace for coding agents: at the start of each turn Jev chooses which configured model or agent CLI handles it, from owner-written descriptions, and in agent fleets Jev can also judge each peer message with yes/no questions about scope, authority changes, secrets and human review. <sub>(written by a model)</sub>
  <sub>`Project` · docwilde · `Rs` · `choice` · `noul` · call site [`rust/doxa-router/src/lib.rs`](https://github.com/docwilde/doxa/blob/HEAD/rust/doxa-router/src/lib.rs), read by a model 2026-11-28</sub>

- **[dsh-auto-review-jev](https://github.com/xlennart/dsh-auto-review-jev)** — Permission mode for DeepSeek Harness: before every tool call, Jev decides with choice questions whether the request is authorized by the user and how risky the exact action is, so ordinary project work proceeds automatically and risky actions need confirmation or are denied. <sub>(written by a model)</sub>
  <sub>`Plugin` · xlennart · `JS` · `choice` · call site [`lib/reviewer.js`](https://github.com/xlennart/dsh-auto-review-jev/blob/HEAD/lib/reviewer.js), read by a model 2026-12-21</sub>

- **[dsh-jev-advisor](https://github.com/gordan-code/dsh-jev-advisor)** — DeepSeek Harness plugin that shows you, not the agent, a Jev second opinion: a recommended option with probabilities for the agent's multiple-choice questions, allow once or reject with a risk score for tool approvals, and readiness for plans. Nothing reaches the harness until you adopt it. <sub>(written by a model)</sub>
  <sub>`Plugin` · gordan-code · `JS` · `choice` · `noul` · `score` · call site [`src/index.js`](https://github.com/gordan-code/dsh-jev-advisor/blob/HEAD/src/index.js), read by a model 2026-11-18</sub>

- **[dsh-jev-decide](https://github.com/nanami-0713/dsh-jev-decide)** — DSH plugin: register TypeSafe Jev (System One decision model) as an agent tool — jev_decide returns calibrated probabilities (noul/choice/score) for routing/triage/guardrail judgments, no text generation. 把 TypeSafe Jev 决策模型注册为 DSH agent 工具 <sub>(upstream description)</sub>
  <sub>`Plugin` · nanami-0713 · `JS` · call site [`lib/index.js`](https://github.com/nanami-0713/dsh-jev-decide/blob/HEAD/lib/index.js), read 2026-09-22</sub>

- **[dsh-jev-guard](https://github.com/7starsseeker/dsh-jev-guard)** — Pre-execution safety valve for DeepSeek Harness: before a command runs, static rules and a read-only pre-screen go first, then Jev answers one yes/no question, whether the command will irreversibly delete or overwrite real data, and two thresholds allow, revise or block it. <sub>(written by a model)</sub>
  <sub>`Plugin` · 7starsseeker · `JS` · `noul` · call site [`lib/gate.js`](https://github.com/7starsseeker/dsh-jev-guard/blob/HEAD/lib/gate.js), read by a model 2026-11-29</sub>

- **[Edward](https://github.com/VeridicalTech/Edward)** — Supervisor for coding agents that run unattended: rules watch the event stream, and a probe battery asks Jev, in one batched request of choices, whether the agent's trajectory still looks right; code then lets it go on, pauses, cancels or blocks it, with a signed receipt for each decision. <sub>(written by a model)</sub>
  <sub>`Project` · VeridicalTech · `Py` · `choice` · `noul` · call site [`edward/backends.py`](https://github.com/VeridicalTech/Edward/blob/HEAD/edward/backends.py), read by a model 2026-11-09</sub>

- **[ego-jev-ultrafast](https://github.com/shikaizhong-design/ego-jev-ultrafast)** — Jev drives your Ego Lite browser: one typed-choice request per step. Single-file, zero-dependency port of browser-use/jev-ultrafast with multi-model benchmarks and extra guardrails. Unofficial. <sub>(upstream description)</sub>
  <sub>`Benchmark` · shikaizhong-design · `JS` · call site [`jego.js`](https://github.com/shikaizhong-design/ego-jev-ultrafast/blob/HEAD/jego.js), read 2026-09-22</sub>

- **[FeedGate](https://github.com/zsoxi/feedgate)** — Chrome extension that filters social feed noise: for each post it asks Jev yes/no estimates for unwanted advertising, feed spam, engagement bait, low-signal filler and scam-like content, and hides a post reversibly only past explicit thresholds; a post being promotional is not itself a reason. <sub>(written by a model)</sub>
  <sub>`Project` · zsoxi · `JS` · `noul` · call site [`src/typesafe.js`](https://github.com/zsoxi/feedgate/blob/HEAD/src/typesafe.js), read by a model 2026-12-16</sub>

- **[Footwork](https://github.com/Tom-R-Main/Footwork)** — A verified browser agent: a cheap Jev guard (evidence-checked completions, a destructive gate) in front of any LLM browser driver, with Jev taking the mechanical steps in dual mode. Built on browser-use; every number pre-registered and measured. <sub>(earlier upstream description)</sub>
  <sub>`Project` · tom-r-main · `Py` · call site [`jevdual/evals/runner.py`](https://github.com/Tom-R-Main/Footwork/blob/HEAD/jevdual/evals/runner.py), read 2026-09-24</sub>

- **[github-issue-classification-using-jev](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev)** — This repository contains a GitHub issue classifier built on Jev, TypeSafe AI's System One model. It labels every new issue with typed values and calibrated confidence in milliseconds, labelling what it is sure about and escalating what it is not. Three guardrail layers guard every write, and a
  <sub>`Project` · kalyanm45 · `Py` · call site [`src/ghtriage/adapters/typesafe.py`](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev/blob/HEAD/src/ghtriage/adapters/typesafe.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[GoodHunch](https://github.com/onlydole/goodhunch)** — Deterministic-first GitHub Actions tools for maintainers: they triage security reports, check dependency updates for supply-chain risk and catch docs that drift from code changes; when plain code cannot decide, each asks Jev a few narrow yes/no questions in parallel. <sub>(written by a model)</sub>
  <sub>`Project` · onlydole · `TS` · `noul` · call site [`packages/core/src/client.ts`](https://github.com/onlydole/goodhunch/blob/HEAD/packages/core/src/client.ts), read by a model 2026-12-28</sub>

- **[grok-jev-guard](https://github.com/0xwhrari/grok-jev-guard)** — A typed preflight and approval layer for Grok Bot: local policy owns the hard boundaries, Jev judges the ambiguous cases, and Grok Bot executes within the envelope it gets back.
  <sub>`Project` · 0xwhrari · `Py` · call site [`src/grok_jev_guard/jev.py`](https://github.com/0xwhrari/grok-jev-guard/blob/HEAD/src/grok_jev_guard/jev.py), read 2026-09-24 · ⚠ `one commit`</sub>

- **[guard-jev](https://github.com/NorbertBodziony/guard-jev)** — A text-moderation demo: one systemOne call screens seven Noul hazards and one severity Score in parallel, and the verdict is computed in code from policy thresholds.
  <sub>`Project` · norbertbodziony · `TS` · call site [`app/api/moderate/route.ts`](https://github.com/NorbertBodziony/guard-jev/blob/HEAD/app/api/moderate/route.ts), read 2026-09-24 · ⚠ `one commit` `no licence`</sub>

- **[guardrail-chatbot-jev](https://github.com/Nhat-Nguyet/guardrail-chatbot-jev)** — Guardrail for chatbots in Python, TypeScript and Go: Jev judges each user turn and reply against 18 hazard categories mapped to MLCommons AILuminate, Llama Guard and OWASP, and the library holds, queues for review or allows it with the same verdicts in all three languages. <sub>(written by a model)</sub>
  <sub>`SDK` · Nhat-Nguyet · `Py` · `TS` · `Go` · `noul` · `choice` · `score` · call site [`python/src/guardrail_chatbot_jev/client.py`](https://github.com/Nhat-Nguyet/guardrail-chatbot-jev/blob/HEAD/python/src/guardrail_chatbot_jev/client.py), read by a model 2026-12-20 · ⚠ `vendor numbers`</sub>

- **[heist-one](https://github.com/AbdelStark/heist-one)** — Observable browser stealth game: Jev makes typed guard judgments while deterministic code owns the world. <sub>(upstream description)</sub>
  <sub>`Project` · abdelstark · `TS` · call site [`apps/server/src/jev.ts`](https://github.com/AbdelStark/heist-one/blob/HEAD/apps/server/src/jev.ts), read 2026-09-22</sub>

- **[hermes-jev](https://github.com/DoGMaTiiC/hermes-jev)** — Two Hermes Agent plugins: jev-judge gates terminal, write_file and patch calls by asking Jev whether a call is destructive or exfiltrates data (nouls) and how big its impact is (score), and jev-skill-router asks Jev which one skill is worth loading before the model call (choice). <sub>(written by a model)</sub>
  <sub>`Plugin` · DoGMaTiiC · `Py` · `noul` · `score` · `choice` · call site [`plugins/jev-judge/jev.py`](https://github.com/DoGMaTiiC/hermes-jev/blob/HEAD/plugins/jev-judge/jev.py), read by a model 2026-11-15 · ⚠ `no licence`</sub>

- **[Hiep Paseo plugins](https://github.com/hieppp/hiep-paseo-plugin)** — Plugins for the Paseo agent app, three of them on Jev: a permission gate that asks a noul on whether a shell command is read-only and a choice to allow, deny or escalate it to you, an orchestrator that routes delegated tasks to a model and effort, and an MCP evaluation tool. <sub>(written by a model)</sub>
  <sub>`Plugin` · hieppp · `TS` · `noul` · `choice` · call site [`plugins/jev-permission-gate/server/jev-worker.ts`](https://github.com/hieppp/hiep-paseo-plugin/blob/HEAD/plugins/jev-permission-gate/server/jev-worker.ts), read by a model 2026-11-10 · ⚠ `no licence`</sub>

- **[honest-jev](https://github.com/bitskc/honest-jev)** — Guard hooks and skills for coding agents: local rules block dangerous commands with no model call, and an optional self-hosted MCP toolbox asks Jev to judge commands, pick a model tier for a task and check whether claims of finished, tested work are backed by evidence. <sub>(written by a model)</sub>
  <sub>`Plugin` · bitskc · `JS` · `noul` · `choice` · `score` · call site [`server/src/kit/jev.mjs`](https://github.com/bitskc/honest-jev/blob/HEAD/server/src/kit/jev.mjs), read by a model 2026-12-07</sub>

- **[hookgate](https://github.com/Allan-Nava/hookgate)** — Claude Code and Codex CLI hooks: a PreToolUse gate asks Jev whether a shell command should be allowed, asked about or refused, and a Stop gate asks whether a claim of completion is backed by the work; confident answers act, unsure ones ask the human. <sub>(written by a model)</sub>
  <sub>`Plugin` · Allan-Nava · `JS` · `choice` · `noul` · call site [`bin/lib/jev.mjs`](https://github.com/Allan-Nava/hookgate/blob/HEAD/bin/lib/jev.mjs), read by a model 2026-12-30</sub>

- **[hsom](https://github.com/gi-dellav/hsom)** — Strict-allowlist harness that runs shell commands chosen by Jev: walking a decision tree from environment.toml, Jev picks the command, subcommand, flags and path slots (choice and yes/no questions); read actions run at once, and write or destructive ones ask for confirmation. <sub>(written by a model)</sub>
  <sub>`Project` · gi-dellav · `Py` · `choice` · `noul` · call site [`src/hsom/questions.py`](https://github.com/gi-dellav/hsom/blob/HEAD/src/hsom/questions.py), read by a model 2026-11-28 · ⚠ `vendor numbers`</sub>

- **[hush](https://github.com/emreozyoruk/hush)** — Issue triage that stays quiet when it isn't sure. Calibrated labels, spam and duplicate detection — with abstention. <sub>(upstream description)</sub>
  <sub>`Project` · emreozyoruk · `JS` · call site [`src/jev.js`](https://github.com/emreozyoruk/hush/blob/HEAD/src/jev.js), read 2026-09-22</sub>

- **[JADE (Adaptive Decision Governance)](https://github.com/vahidkaargar/jade-decision-governance)** — Runtime that sits between Claude Code and Jev so a coding agent cannot treat a model's answer as permission: it asks Jev whether an action is right, journals every call, and lets policy rules rather than the probability decide what proceeds. <sub>(written by a model)</sub>
  <sub>`Project` · vahidkaargar · `Py` · `choice` · `score` · `noul` · call site [`jade/adapter.py`](https://github.com/vahidkaargar/jade-decision-governance/blob/HEAD/jade/adapter.py), read by a model 2027-01-01</sub>

- **[jev (Claude Code plugin, zachshallbetter)](https://github.com/zachshallbetter/claude-jev)** — Claude Code plugin that sorts, triages, flags or scores piles of text with Jev using presets or your own questions, calibrates thresholds on labelled examples, and optionally sizes each prompt to suggest a model and auto-approves Bash commands Jev is sure are routine. <sub>(written by a model)</sub>
  <sub>`Plugin` · zachshallbetter · `Py` · `choice` · `noul` · `score` · call site [`skills/jev/scripts/jev.py`](https://github.com/zachshallbetter/claude-jev/blob/HEAD/skills/jev/scripts/jev.py), read by a model 2026-12-16</sub>

- **[Jev Advisor (orca-jev-advisor)](https://github.com/ab2webco/orca-jev-advisor)** — Orca Lab plugin, with Claude Code adapters, that judges each command an agent is about to run: it asks Jev whether a team policy covers it, whether it is easy to reverse, whether its effect leaves the machine and how bad a mistake would be, and scores task complexity to route models. <sub>(written by a model)</sub>
  <sub>`Plugin` · ab2webco · `TS` · `choice` · `noul` · `score` · call site [`src/core/decisions.ts`](https://github.com/ab2webco/orca-jev-advisor/blob/HEAD/src/core/decisions.ts), read by a model 2026-12-02 · ⚠ `no licence` `vendor numbers`</sub>

- **[Jev as an LLM Safety Guardrail](https://github.com/anrgusc/llm-safe-jev)** — Reproducibility repository for a paper on using Jev as an LLM safety guardrail: Jev scores prompts and responses as harmful with a yes/no question, and the study compares input filtering, selective output review and over-refusal across thresholds. <sub>(written by a model)</sub>
  <sub>`Case study` · anrgusc · `Py` · `noul` · call site [`src/jev_repro/protocol.py`](https://github.com/anrgusc/llm-safe-jev/blob/HEAD/src/jev_repro/protocol.py), read by a model 2026-12-21</sub>

- **[Jev by Example](https://github.com/ReallyArtificial/jev-by-example)** — Ten runnable JavaScript agent decisions, one file each: reconciling a new memory against a stored one, gating whether an HTTP 200 really satisfied the task, retry vs. reconcile after an uncertain write, scoring context against a budget, checking a handoff for dropped prohibitions.
  <sub>`Project` · Really Artificial · `JS` · `choice` · `score` · `noul` · call site [`src/client.mjs`](https://github.com/ReallyArtificial/jev-by-example/blob/HEAD/src/client.mjs), read 2026-09-22 · ⚠ `AI-written`</sub>

- **[Jev Eye](https://github.com/bismawy/pi-jev-eye)** — Supervisor for the Pi coding agent: regex rules block destructive commands and leaked secrets locally, and each diff of at least 10 lines goes to Jev as nouls on whether it holds a lazy stub or unfinished work and, on a reviewed turn, whether it fulfils the request. <sub>(written by a model)</sub>
  <sub>`Plugin` · bismawy · `TS` · `noul` · call site [`extensions/gate.ts`](https://github.com/bismawy/pi-jev-eye/blob/HEAD/extensions/gate.ts), read by a model 2026-11-25</sub>

- **[Jev for QA / SDET demos](https://github.com/gauravkhuraana/jev-qa-demos)** — Demo code for a video on Jev for testers, through Vercel AI Gateway and the AI SDK: it triages failed CI tests by root cause (choice), release impact (score) and whether a retry will pass (noul), and uses nouls to screen an agent's commands and to check that a RAG answer is grounded. <sub>(written by a model)</sub>
  <sub>`Tutorial` · gauravkhuraana · `TS` · `choice` · `score` · `noul` · call site [`src/lib/triage.ts`](https://github.com/gauravkhuraana/jev-qa-demos/blob/HEAD/src/lib/triage.ts), read by a model 2026-11-20 · ⚠ `no licence`</sub>

- **[JEV Fuse](https://github.com/0xshikhar/jev-fuse)** — Proxy between coding agents and a decision model that turns probabilities into actions. Shell commands pass a denylist and an allowlist; the rest get four nouls (destroys data or history, leaks secrets, weakens security), and doubtful ones ask the user. Its MCP tools also route and prune context. <sub>(written by a model)</sub>
  <sub>`Project` · 0xshikhar · `Py` · `noul` · `choice` · call site [`src/jevfuse/provider/jev.py`](https://github.com/0xshikhar/jev-fuse/blob/HEAD/src/jevfuse/provider/jev.py), read by a model 2026-11-22</sub>

- **[Jev Mail Triage for Proton Mail](https://github.com/soderlind/jev-mail-triage)** — Mac tool that reads new Proton Mail messages through Proton Mail Bridge and asks Jev two questions about each one, whether it is unsolicited spam and whether it is a scam or phishing attempt, recording the answers by default and moving messages to a review folder only when you turn that on. <sub>(written by a model)</sub>
  <sub>`Project` · soderlind · `Py` · `noul` · call site [`src/jev_mail_triage/classifier.py`](https://github.com/soderlind/jev-mail-triage/blob/HEAD/src/jev_mail_triage/classifier.py), read by a model 2026-12-29</sub>

- **[Jev Moderation for Laravel](https://github.com/phoenix1331/laravel-jev-moderation)** — Laravel package that moderates Eloquent models on save: it asks Jev a choice question over risky content categories, and each category's probability decides whether the content passes, waits for a human or is blocked, with an append-only history of every check and review. <sub>(written by a model)</sub>
  <sub>`Integration` · phoenix1331 · `PHP` · `choice` · call site [`src/Drivers/JevDriver.php`](https://github.com/phoenix1331/laravel-jev-moderation/blob/HEAD/src/Drivers/JevDriver.php), read by a model 2026-12-07</sub>

- **[Jev Paper Trader](https://github.com/MojoAI-King/jev-paper-trader)** — Paper-trades real Polymarket and Kalshi markets with a fake $100,000: Jev answers five yes/no questions per market (YES, NO, are the rules clear, is the information enough, is it already decided), and a fake bet is placed only if every gate in policy.json passes. <sub>(written by a model)</sub>
  <sub>`Project` · MojoAI-King · `Py` · `noul` · call site [`papertrade/judge.py`](https://github.com/MojoAI-King/jev-paper-trader/blob/HEAD/papertrade/judge.py), read by a model 2026-11-30 · ⚠ `no licence` `vendor numbers`</sub>

- **[Jev Router](https://github.com/AIAnytime/Jev-Router)** — OpenAI-compatible router that asks Jev, in one call, which eligible model fits a request (choice), how demanding it is (score), whether it needs a frontier model (noul) and the task kind (choice), optionally with guardrail nouls and which tools are relevant; a policy engine then picks the model. <sub>(written by a model)</sub>
  <sub>`Project` · AIAnytime · `Py` · `choice` · `score` · `noul` · call site [`jev_router/engine/jev_client.py`](https://github.com/AIAnytime/Jev-Router/blob/HEAD/jev_router/engine/jev_client.py), read by a model 2026-11-13</sub>

- **[Jev skills for Claude Code, Codex, Cursor and Grok](https://github.com/aitofy-dev/jev-awesome-skills)** — npm package of Jev skills for coding agents, built on one client: Jev decides whether to proceed, ask the user or stop, and the same judgment routes a skill, guards a command, verifies a claim, triages a record or reviews a diff. <sub>(written by a model)</sub>
  <sub>`Plugin` · aitofy-dev · `TS` · `choice` · `noul` · `score` · call site [`src/defaults.ts`](https://github.com/aitofy-dev/jev-awesome-skills/blob/HEAD/src/defaults.ts), read by a model 2026-12-12</sub>

- **[Jev vs. the right baselines](https://github.com/ickma2311/jev-baselines-eval)** — Two pre-registered studies: Jev classifies customer intents on CLINC150 and Banking77 as a choice, as the gate of an escalation cascade, against LLMs and a supervised encoder; the second asks whether, under prompt injection, Jev's confidence separates hijacked decisions from resisted ones. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ickma2311 · `Py` · `choice` · `noul` · call site [`code/common.py`](https://github.com/ickma2311/jev-baselines-eval/blob/HEAD/code/common.py), read by a model 2026-11-10</sub>

- **[Jev X Blocker](https://github.com/bit-cook/Jev-X-Blocker)** — Chrome extension that filters noise and harassment in X replies: for each reply it asks Jev one noul question per rule you set, such as spam, bait or abuse, and hides what matches, judging meaning rather than keywords. <sub>(written by a model)</sub>
  <sub>`Project` · bit-cook · `JS` · `noul` · call site [`src/shared/core.js`](https://github.com/bit-cook/Jev-X-Blocker/blob/HEAD/src/shared/core.js), read by a model 2026-12-08</sub>

- **[jev-agent-authorization](https://github.com/kinde-starter-kits/jev-agent-authorization)** — Jev agent authorization for MCP tool calls: Kinde identity and permissions plus Jev's typed, calibrated decisions, checked server-side before every call runs <sub>(upstream description)</sub>
  <sub>`Plugin` · kinde-starter-kits · `TS` · call site [`convex/jev/client.ts`](https://github.com/kinde-starter-kits/jev-agent-authorization/blob/HEAD/convex/jev/client.ts), read 2026-09-24</sub>

- **[jev-audio-beeper](https://github.com/santos-sanz/jev-audio-beeper)** — Low-latency audio censorship POC using Jev typed decisions and ffmpeg. <sub>(upstream description)</sub>
  <sub>`Project` · santos-sanz · `TS` · call site [`index.ts`](https://github.com/santos-sanz/jev-audio-beeper/blob/HEAD/index.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-benchmark](https://github.com/themsquared/jev-benchmark)** — Reproducible benchmark for TypeSafe AI's Jev on agent tool-call risk classification: accuracy, latency, and whether the confidence score is worth routing on. <sub>(upstream description)</sub>
  <sub>`Benchmark` · themsquared · `Py` · call site [`bench.py`](https://github.com/themsquared/jev-benchmark/blob/HEAD/bench.py), read 2026-09-24</sub>

- **[jev-browser-use (imanshu03)](https://github.com/imanshu03/jev-browser-use)** — Browser automation from plain-language instructions: Jev chooses each click, field and answer, and code checks confidence, risk and page freshness before acting. It ships as CLIs, a Claude Code and Codex plugin, self-repairing scrapers and YAML web tests that Jev records once and code replays. <sub>(written by a model)</sub>
  <sub>`Project` · imanshu03 · `TS` · `choice` · `noul` · `score` · call site [`packages/core/src/jev.ts`](https://github.com/imanshu03/jev-browser-use/blob/HEAD/packages/core/src/jev.ts), read by a model 2026-12-13 · ⚠ `no licence`</sub>

- **[jev-browser-wingman](https://github.com/coderexpert123/jev-browser-wingman)** — MCP server that takes an agent's browser steps in a real, logged-in Chromium: Jev picks by choice the action kind, element, value or key for each step and answers nouls on whether the goal is done or blocked, needs a login or would commit something irreversible; when unsure it hands the step back. <sub>(written by a model)</sub>
  <sub>`Plugin` · coderexpert123 · `TS` · `choice` · `noul` · call site [`src/core/questions.ts`](https://github.com/coderexpert123/jev-browser-wingman/blob/HEAD/src/core/questions.ts), read by a model 2026-11-09</sub>

- **[jev-carryforward](https://github.com/dharun-cohere/jev-carryforward)** — What your last session knew, scored against what this one is doing. MCP server: a per-project ledger written as things happen, recalled per task with TypeSafe's Jev evaluation model via Vercel AI Gateway. <sub>(upstream description)</sub>
  <sub>`Plugin` · dharundp6 · `TS` · call site [`src/gateway.ts`](https://github.com/dharun-cohere/jev-carryforward/blob/HEAD/src/gateway.ts), read 2026-09-22</sub>

- **[jev-certify](https://github.com/nikkoxgonzales/jev-certify)** — Finite-sample guarantees for Jev (TypeSafe's System One). Conformal risk control turns calibrated probabilities into certified routing thresholds; prediction-powered inference audits them. 2,412 decisions on CLINC150 for $0.23 — including the shift and prevalence cases where the guarantee break
  <sub>`Benchmark` · nikkoxgonzales · `Py` · call site [`jev_certify/analysis.py`](https://github.com/nikkoxgonzales/jev-certify/blob/HEAD/jev_certify/analysis.py), read 2026-09-22</sub>

- **[jev-cognitive-mcp](https://github.com/zhand333/jev-cognitive-mcp)** — Advisory MCP checks for coding agents: after regex rules screen commands and secrets, Jev answers nouls on whether a command is destructive, exfiltrates data or leaks a secret, picks a model tier for a task, reviews a claimed completion and reranks candidates; offline code weighs escalation. <sub>(written by a model)</sub>
  <sub>`Plugin` · zhand333 · `Py` · `noul` · `choice` · `score` · call site [`jev_kit/core.py`](https://github.com/zhand333/jev-cognitive-mcp/blob/HEAD/jev_kit/core.py), read by a model 2026-12-10 · ⚠ `marketing`</sub>

- **[jev-compactor](https://github.com/edwardyen724-g/jev-compactor)** — Context compaction for AI agents without summarizing: Jev judges each message's relevance to the current goal and the dropped ones are removed byte for byte, while the same pass flags destructive commands, data exfiltration, thrashing loops and goal drift. Library, CLI and MCP server. <sub>(written by a model)</sub>
  <sub>`Project` · edwardyen724-g · `TS` · `noul` · `choice` · `score` · call site [`packages/jev-compactor/src/jev.ts`](https://github.com/edwardyen724-g/jev-compactor/blob/HEAD/packages/jev-compactor/src/jev.ts), read by a model 2026-12-19</sub>

- **[jev-decision-gate](https://github.com/iDiagoValeta/jev-decision-gate)** — Permission gate for OpenCode agents: routine tool calls pass, commands on a local kill-list are denied, and everything else goes to Jev with the conversation's objective, which chooses allow, deny or ask a human and judges whether the step is safe and how risky it is. <sub>(written by a model)</sub>
  <sub>`Plugin` · iDiagoValeta · `Py` · `choice` · `noul` · `score` · call site [`src/jev_gate/schemas.py`](https://github.com/iDiagoValeta/jev-decision-gate/blob/HEAD/src/jev_gate/schemas.py), read by a model 2026-11-29</sub>

- **[jev-decisions](https://github.com/bojansandhaus/jev-decisions-hermes)** — Jev Decisions Plugin for Hermes (and other AI Agents): tool risk reviews, human approval recommendations, evidence checks, and a local decision journal.
  <sub>`Plugin` · bojansandhaus · `Py` · call site [`jev_client.py`](https://github.com/bojansandhaus/jev-decisions-hermes/blob/HEAD/jev_client.py), read 2026-09-22</sub>

- **[jev-dev](https://github.com/n-yokomachi/jev-dev)** — 同じ発言を jev と LLM の両方に判定させ、感情の変動値のズレと応答速度を1画面で見比べるデモ（affectus + Vercel AI Gateway） <sub>(upstream description)</sub>
  <sub>`Project` · n-yokomachi · `TS` · call site [`scripts/probe-jev.ts`](https://github.com/n-yokomachi/jev-dev/blob/HEAD/scripts/probe-jev.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-dev-harness](https://github.com/jev-merge-queue-lab/jev-dev-harness)** — Developer harness that puts Jev into coding-agent workflows: its tool guard asks which category a shell command falls in, whether it needs human confirmation and how destructive it is, and other modules rank context and review patches. <sub>(written by a model)</sub>
  <sub>`Plugin` · celolopes · `TS` · `choice` · `noul` · `score` · call site [`src/tool-guard/evaluator.ts`](https://github.com/jev-merge-queue-lab/jev-dev-harness/blob/HEAD/src/tool-guard/evaluator.ts), read by a model 2026-12-06</sub>

- **[jev-gate](https://github.com/MongLong0214/jev-gate)** — Not every coding task needs your best model. Experimental Jev-powered model routing for Claude Code — V3 prototype runs today, V4 routes at the task boundary. <sub>(upstream description)</sub>
  <sub>`Plugin` · monglong0214 · `TS` · call site [`src/jev.ts`](https://github.com/MongLong0214/jev-gate/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[jev-gates](https://github.com/rashedInt32/jev-gates)** — Six calibrated gates for Claude Code, judged by TypeSafe Jev: rules, scope, intent, done, claims, and commit honesty. Each one escalates, none ever approves. <sub>(upstream description)</sub>
  <sub>`Plugin` · rashedint32 · `JS` · call site [`lib/jev.mjs`](https://github.com/rashedInt32/jev-gates/blob/HEAD/lib/jev.mjs), read 2026-09-22</sub>

- **[jev-guard](https://github.com/ClemensSchartmueller/jev-guard)** — A cross-agent safety gate for Claude Code, Codex CLI and Antigravity: intercepts shell runs, writes and patches, applies fast local boundary checks, then asks Jev about blast radius, reversibility and destructive potential.
  <sub>`Plugin` · clemensschartmueller · `Go` · call site [`pkg/evaluator/typesafe.go`](https://github.com/ClemensSchartmueller/jev-guard/blob/HEAD/pkg/evaluator/typesafe.go), read 2026-09-24</sub>

- **[jev-guard](https://github.com/CMaintz/jev-guard)** — Vets an LLM agent's tool calls through TypeSafe AI's Jev before they run — allow, block, or hold, failing safe on uncertainty. <sub>(upstream description)</sub>
  <sub>`Project` · cmaintz · `TS` · call site [`src/providers/typesafe.ts`](https://github.com/CMaintz/jev-guard/blob/HEAD/src/providers/typesafe.ts), read 2026-09-24 · ⚠ `archived`</sub>

- **[jev-guard](https://github.com/klauswg/jev-guard)** — Real-time risk triage gateway for exchange deposits and withdrawals — Jev (TypeSafe System One) handles triage only; adjudication stays in deterministic code. <sub>(upstream description)</sub>
  <sub>`Project` · klauswg · `Java` · call site [`src/main/java/com/jevguard/eval/EvalRunner.java`](https://github.com/klauswg/jev-guard/blob/HEAD/src/main/java/com/jevguard/eval/EvalRunner.java), read 2026-09-24</sub>

- **[jev-guard](https://github.com/muratcakmak/jev-guard)** — Probability-scored guardrails for Claude Code: deny rule-breaking edits and unasked-for deploys, route your docs into each prompt, and check the final answer against the turn's own evidence. <sub>(upstream description)</sub>
  <sub>`Plugin` · muratcakmak · `TS` · call site [`scripts/jev-lint.ts`](https://github.com/muratcakmak/jev-guard/blob/HEAD/scripts/jev-lint.ts), read 2026-09-24 · ⚠ `one commit`</sub>

- **[jev-guardbench](https://github.com/dfranco-projects/jev-guardbench)** — Tests whether Jev can replace the LLM judge that checks an agent's messages for personal data, prompt injection and harmful requests or replies: one noul per policy, or per split-out condition, on 7,925 public rows and inside a google-adk agent, against Gemini Flash and Claude Haiku judges. <sub>(written by a model)</sub>
  <sub>`Benchmark` · dfranco-projects · `Py` · `noul` · call site [`src/guardbench/guards/systemone.py`](https://github.com/dfranco-projects/jev-guardbench/blob/HEAD/src/guardbench/guards/systemone.py), read by a model 2026-11-18 · ⚠ `no licence`</sub>

- **[jev-guardrails](https://github.com/deepansh-saxena/jev-guardrails)** — Mock carrier support agent whose guardrails are built twice on the same 25 rules and thresholds, an LLM judge and Jev, then measured on 51 labelled cases. Jev answers in one request a noul per rule, choices of scope and desk, and allow, confirm or block for each tool call. <sub>(written by a model)</sub>
  <sub>`Benchmark` · deepansh-saxena · `Py` · `noul` · `choice` · call site [`tlife_agent/guardrails/backends/jev_backend.py`](https://github.com/deepansh-saxena/jev-guardrails/blob/HEAD/tlife_agent/guardrails/backends/jev_backend.py), read by a model 2026-11-19 · ⚠ `no licence`</sub>

- **[jev-harness](https://github.com/Talya1412/jev-harness)** — Fourteen packages that put Jev into agent harnesses (Oh My Pi, Pi, Claude Code, any MCP client), GitHub Actions, CLIs and a VS Code extension, on a core of 23 patterns: a destructive-command gate, skill and effort routing, tool picks, ranking, injection checks and step verification. <sub>(written by a model)</sub>
  <sub>`Plugin` · Talya1412 · `TS` · `choice` · `noul` · `score` · call site [`packages/core/src/patterns.ts`](https://github.com/Talya1412/jev-harness/blob/HEAD/packages/core/src/patterns.ts), read by a model 2026-12-02 · ⚠ `vendor numbers` `archived`</sub>

- **[jev-hooks (commit reviewer)](https://github.com/7hemas7er/jev-hooks)** — Claude Code plugin that reviews each git commit: the diff is split into chunks, Jev answers the questions in a checks file, and a policy file turns the probabilities into block, security review, nits or merge. An optional router sets each turn's effort from seven questions. <sub>(written by a model)</sub>
  <sub>`Plugin` · 7hemas7er · `TS` · `noul` · `choice` · `score` · call site [`src/core/backend.ts`](https://github.com/7hemas7er/jev-hooks/blob/HEAD/src/core/backend.ts), read by a model 2026-12-23</sub>

- **[jev-hooks (nine Claude Code hooks)](https://github.com/austpryb/jev-hooks)** — Nine Claude Code hooks that ask Jev bounded questions: whether a shell command is risky enough to need asking, which prompts and conclusions must survive compaction, and other gates the harness would otherwise trust itself on. <sub>(written by a model)</sub>
  <sub>`Plugin` · austpryb · `Py` · `choice` · `score` · `noul` · call site [`lib/jev.py`](https://github.com/austpryb/jev-hooks/blob/HEAD/lib/jev.py), read by a model 2026-12-30</sub>

- **[jev-laya-dsh](https://github.com/alexdoandev/jev-laya-dsh)** — Not Jev: a local System One layer for DeepSeek Harness agents on Laya, an open model. Before each step it asks a choice of task type, a noul on whether code is needed and a score of urgency; before a risky tool call, three nouls on whether it is destructive, irreversible or global. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · alexdoandev · `JS` · cited file [`packages/dsh-jev-router/lib/index.js`](https://github.com/alexdoandev/jev-laya-dsh/blob/HEAD/packages/dsh-jev-router/lib/index.js), read by a model 2026-11-19 · ⚠ `not Jev itself`</sub>

- **[jev-logtriage](https://github.com/jyatesdotdev/jev-logtriage)** — Jev decides whether a batch of logs is worth acting on. Typed questions, confidence gates, nothing executed. <sub>(upstream description)</sub>
  <sub>`Project` · jyatesdotdev · `Py` · call site [`logtriage/cli.py`](https://github.com/jyatesdotdev/jev-logtriage/blob/HEAD/logtriage/cli.py), read 2026-09-22</sub>

- **[jev-mcp](https://github.com/Afloat16/jev-mcp)** — MCP server that gives coding agents Jev as a read-only second opinion: four tools ask Jev to pick among predefined alternatives, route to a tool or subsystem, rate change risk from low to critical and answer a yes/no gate against a threshold, while the host model keeps the final say. <sub>(written by a model)</sub>
  <sub>`Plugin` · Afloat16 · `TS` · `choice` · `score` · `noul` · call site [`src/index.ts`](https://github.com/Afloat16/jev-mcp/blob/HEAD/src/index.ts), read by a model 2026-12-07</sub>

- **[jev-mcp](https://github.com/codaaiteam/jev-mcp)** — MCP server that gives Claude Code, Codex, Cursor and Pi agents Jev tools: classify (choice), score on a scale the agent defines, check a yes/no (noul), and gate a shell command or file edit before it runs with a risk score, a noul on touching production or data and an allow, confirm or block choice. <sub>(written by a model)</sub>
  <sub>`Plugin` · codaaiteam · `JS` · `choice` · `score` · `noul` · call site [`src/index.js`](https://github.com/codaaiteam/jev-mcp/blob/HEAD/src/index.js), read by a model 2026-11-20</sub>

- **[jev-model-tokengate](https://github.com/Thanh-Mathieu95/jev-model-tokengate)** — An OpenAI-compatible proxy that sits between your LLM and your users. It evaluates each sliding window of tokens while the response is still streaming and cuts the stream before a violating token can reach the screen. <sub>(upstream description)</sub>
  <sub>`Project` · thanh-mathieu95 · `JS` · call site [`evaluator.js`](https://github.com/Thanh-Mathieu95/jev-model-tokengate/blob/HEAD/evaluator.js), read 2026-09-22</sub>

- **[jev-ood-calibration](https://github.com/scienthoon/jev-ood-calibration)** — Independent calibration test of TypeSafe's Jev on a task it cannot have seen: 900 rule-generated support tickets (choice / score / boolean) plus 3 public benchmarks via Vercel AI Gateway. Raw responses, ECE with noise floor, temperature refit, per-type sign of miscalibration. Reproducible for ~
  <sub>`Benchmark` · scienthoon · `Py` · call site [`scripts/jev_eval.mjs`](https://github.com/scienthoon/jev-ood-calibration/blob/HEAD/scripts/jev_eval.mjs), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-orderby-bench](https://github.com/yodablocks/jev-orderby-bench)** — Does ORDER BY over a Jev probability put rows in a defensible order? Independent ranking, calibration and invariant measurements of TypeSafe AI's Jev: passes six pre-registered gates on 360 labeled rows, fails four of six on graded product relevance. <sub>(upstream description)</sub>
  <sub>`Benchmark` · yodablocks · `Py` · call site [`harness/client.py`](https://github.com/yodablocks/jev-orderby-bench/blob/HEAD/harness/client.py), read 2026-09-22</sub>

- **[jev-packs](https://github.com/dtduc-git/jev-packs)** — Evidence-gated registry of Jev question packs — curated questions, golden cases and measured evidence for Jev-compatible decision endpoints <sub>(upstream description)</sub>
  <sub>`Project` · dtduc-git · `Py` · call site [`scripts/refresh.py`](https://github.com/dtduc-git/jev-packs/blob/HEAD/scripts/refresh.py), read 2026-09-22</sub>

- **[jev-playwright-mcp](https://github.com/krw82/jev-playwright-mcp)** — Jev-augmented Playwright MCP proxy — page-state triage, prompt-injection shielding, goal-based snapshot pruning, risky-action gating. Drop-in wrapper around @playwright/mcp for any coding agent. <sub>(upstream description)</sub>
  <sub>`Plugin` · krw82 · `TS` · call site [`src/jev/client.ts`](https://github.com/krw82/jev-playwright-mcp/blob/HEAD/src/jev/client.ts), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-preflight](https://github.com/muse0509/jev-preflight)** — A bounded Jev risk check for Claude Code: eight risk axes, one request, one optional reinspection. <sub>(upstream description)</sub>
  <sub>`Plugin` · muse0509 · `Go` · call site [`internal/jev/client.go`](https://github.com/muse0509/jev-preflight/blob/HEAD/internal/jev/client.go), read 2026-09-22</sub>

- **[jev-secret-detection](https://github.com/teyhouse/jev-secret-detection)** — Measures how well TypeSafe's RLCD-Jev model spots real secret credentials in file snippets <sub>(upstream description)</sub>
  <sub>`Benchmark` · teyhouse · `Py` · call site [`main.py`](https://github.com/teyhouse/jev-secret-detection/blob/HEAD/main.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-shield](https://github.com/vmendes90/jev-shield)** — Privacy-first Chrome extension that semantically blocks native ads, sponsored feed cards, and video ads using TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · vmendes90 · `TS` · call site [`src/background/typesafe.ts`](https://github.com/vmendes90/jev-shield/blob/HEAD/src/background/typesafe.ts), read 2026-09-22</sub>

- **[jev-shield](https://github.com/caiovicentino/jev-shield)** — Semantic firewall between MCP clients and servers: after deterministic allowlists, it asks Jev, through Vercel AI Gateway, whether each tool call exfiltrates data, is destructive or carries injected instructions and how much harm it would do, and screens tool results the same way. <sub>(written by a model)</sub>
  <sub>`Plugin` · caiovicentino · `JS` · `noul` · `score` · call site [`src/verify.mjs`](https://github.com/caiovicentino/jev-shield/blob/HEAD/src/verify.mjs), read by a model 2026-12-06</sub>

- **[jev-skill-gate](https://github.com/ShivamPansuriya/jev-skill-gate)** — Cut Claude Code's skill manifest by ~75% with TypeSafe Jev. Scores every installed skill for relevance and hides the rest via skillOverrides — 12,750 → 3,185 tokens on a 217-skill install, for $0.0009 a session. <sub>(upstream description)</sub>
  <sub>`Plugin` · shivampansuriya · `JS` · call site [`src/providers/typesafe.mjs`](https://github.com/ShivamPansuriya/jev-skill-gate/blob/HEAD/src/providers/typesafe.mjs), read 2026-09-24</sub>

- **[jev-skillbench](https://github.com/MohibShaikh/jev-skillbench)** — Benchmark of Jev as a detector of malicious agent skills on MalSkillBench: Jev is asked whether each skill is malicious, by which attack vector and with what behavior, and the uncertain rest goes to an LLM. <sub>(written by a model)</sub>
  <sub>`Benchmark` · MohibShaikh · `Py` · `noul` · `choice` · call site [`src/jev_skillbench/detect.py`](https://github.com/MohibShaikh/jev-skillbench/blob/HEAD/src/jev_skillbench/detect.py), read by a model 2026-12-09</sub>

- **[jev-skillful](https://github.com/bestagentkits/jev-skillful)** — Per-prompt capability router for coding agents: resolves installed skills, MCP servers, agents and commands against your prompt via TypeSafe Jev, and measures whether the injection actually helps. <sub>(upstream description)</sub>
  <sub>`Plugin` · bestagentkits · `TS` · call site [`packages/cli/src/core/jev/types.ts`](https://github.com/bestagentkits/jev-skillful/blob/HEAD/packages/cli/src/core/jev/types.ts), read 2026-09-22</sub>

- **[jev-spam-eval](https://github.com/bitnovus/jev-spam-eval)** — Zero-shot spam filtering with TypeSafe Jev Noul questions, compared with TF-IDF baselines <sub>(upstream description)</sub>
  <sub>`Project` · bitnovus · `Py` · call site [`experiments/jev-context/evaluate.py`](https://github.com/bitnovus/jev-spam-eval/blob/HEAD/experiments/jev-context/evaluate.py), read 2026-09-22</sub>

- **[jev-switchboard](https://github.com/ZIJIAN004/jev-switchboard)** — A JEV-gated semantic communication layer for parallel coding agents. <sub>(upstream description)</sub>
  <sub>`Project` · zijian004 · `JS` · call site [`src/jev.mjs`](https://github.com/ZIJIAN004/jev-switchboard/blob/HEAD/src/jev.mjs), read 2026-09-22</sub>

- **[jev-tool-permissions](https://github.com/NicolasMontone/jev-tool-permissions)** — Jev-backed tool approval gate and tool-list pruning for the Vercel AI SDK <sub>(upstream description)</sub>
  <sub>`SDK` · nicolasmontone · `TS` · call site [`src/types.ts`](https://github.com/NicolasMontone/jev-tool-permissions/blob/HEAD/src/types.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-tools](https://github.com/CMaintz/jev-tools)** — Monorepo of three Jev tools on one shared client: a guard that vets an agent's tool calls (allow, block or hold), a GitHub Action that labels, prioritises, routes and dedupes issues, and a CLI that adds typed columns to JSONL or CSV rows. Answers Jev is unsure of go to a person or an LLM. <sub>(written by a model)</sub>
  <sub>`Project` · CMaintz · `TS` · call site [`packages/triage/src/triage.ts`](https://github.com/CMaintz/jev-tools/blob/HEAD/packages/triage/src/triage.ts), read by a model 2026-12-31</sub>

- **[jevaluate](https://github.com/ElshinQ/jevaluate)** — Jevaluate: evaluate before you trust. Field notes, runnable scripts and an agent skill for TypeSafe Jev: gated evals, a browser loop, a product walk with DeepSeek vision, a UI text judge and a first-click tree test. Co-authored with Claude Fable 5.1. <sub>(upstream description)</sub>
  <sub>`Plugin` · elshinq · `JS` · call site [`scripts/jev.mjs`](https://github.com/ElshinQ/jevaluate/blob/HEAD/scripts/jev.mjs), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jevban](https://github.com/FMXExpress/JevBan)** — fail2ban-style daemon for web servers: it follows access logs, flags clients probing for holes, asks a decision model in one batch whether each is really attacking and what it is doing, and bans attackers in the firewall, falling back to its signatures when the model fails. <sub>(written by a model)</sub>
  <sub>`Project` · FMXExpress · `Pas` · `noul` · `choice` · call site [`Ban.Jev.pas`](https://github.com/FMXExpress/JevBan/blob/HEAD/Ban.Jev.pas), read by a model 2026-11-30</sub>

- **[jevchik](https://github.com/smixs/jevchik)** — Telegram group bot that asks Jev about each message: a usefulness score from 0 to 4 feeds members' karma, four spam nouls and a profile-promo noul screen newcomers, and a rude noul, a tone choice and nouls for answer, question, thanks and flood shape its replies and moderation. <sub>(written by a model)</sub>
  <sub>`Project` · smixs · `TS` · `noul` · `score` · `choice` · call site [`src/adapters/jev.ts`](https://github.com/smixs/jevchik/blob/HEAD/src/adapters/jev.ts), read by a model 2026-11-14</sub>

- **[jevegis](https://github.com/0xArx/jevegis)** — Guardrails for LLM apps in one API call. Prompt injection, jailbreaks, leaks, unsafe content. Built on TypeSafe Jev. MIT. <sub>(earlier upstream description)</sub>
  <sub>`Project` · 0xarx · `TS` · call site [`src/lib/typesafe.ts`](https://github.com/0xArx/jevegis/blob/HEAD/src/lib/typesafe.ts), read 2026-09-22</sub>

- **[jevgate](https://github.com/Tech-Byte-Frontier/jevgate)** — Code-review gate for CI and coding agents: asks TypeSafe Jev small typed questions about functions, files, tests and docs, and reports findings with locations and probabilities <sub>(upstream description)</sub>
  <sub>`Project` · tech-byte-frontier · `Rs` · call site [`src/provider.rs`](https://github.com/Tech-Byte-Frontier/jevgate/blob/HEAD/src/provider.rs), read 2026-09-24</sub>

- **[jevgate](https://github.com/gordonbrander/jevgate)** — Command-line gate for shell pipelines: it reads text on stdin and asks Jev one noul about it, such as whether it reports an outage; when P(yes) clears a threshold the text passes through like a grep match, or a command after -- runs, and otherwise nothing comes out. <sub>(written by a model)</sub>
  <sub>`Project` · gordonbrander · `Rs` · `noul` · call site [`src/provider.rs`](https://github.com/gordonbrander/jevgate/blob/HEAD/src/provider.rs), read by a model 2026-11-08</sub>

- **[JevGuard MCP](https://github.com/seb4ez/jevguard-mcp)** — Zero-dependency MCP server that gives agents decision tools backed by Jev by default: it asks whether a shell command is safe to run on its own, needs a person's approval or must be denied, checks code patches, and evaluates your own questions with a decision cache and calibration. <sub>(written by a model)</sub>
  <sub>`Integration` · seb4ez · `Py` · call site [`jevguard_mcp/tools.py`](https://github.com/seb4ez/jevguard-mcp/blob/HEAD/jevguard_mcp/tools.py), read by a model 2026-12-26</sub>

- **[jevkit](https://github.com/walidboulanouar/jev-agent-kit)** — Command-line and MCP tools that give agents fast typed decisions from Jev: guard gives a second opinion on an action (allow, ask or deny), rank orders items on a criterion, and triage, grep and compact pick lines or items, each as noul, choice or score questions. <sub>(written by a model)</sub>
  <sub>`Plugin` · walidboulanouar · `JS` · `noul` · `choice` · `score` · call site [`src/client.js`](https://github.com/walidboulanouar/jev-agent-kit/blob/HEAD/src/client.js), read by a model 2026-12-06</sub>

- **[JevLang](https://github.com/TimMikeladze/JevLang)** — A policy engine for LLM decisions: declare routes, gates and actions once in TypeScript or Python, and every decision comes validated, explainable, replayable and audited. <sub>(upstream description)</sub>
  <sub>`SDK` · timmikeladze · `JS` · call site [`examples/entity-alignment.js`](https://github.com/TimMikeladze/JevLang/blob/HEAD/examples/entity-alignment.js), read 2026-09-24</sub>

- **[jevmate](https://github.com/GastonGelhorn/jevmate)** — CLI, MCP server and Claude Code and Codex plugin that lets Jev make a coding agent's repeated judgment calls first: it ranks files, tests and diff hunks, and its hooks ask whether a command is destructive or fetched content holds instructions for an AI, leaving the uncertain band to the agent. <sub>(written by a model)</sub>
  <sub>`Plugin` · GastonGelhorn · `Py` · `noul` · `score` · call site [`jev/hooks.py`](https://github.com/GastonGelhorn/jevmate/blob/HEAD/jev/hooks.py), read by a model 2026-12-02 · ⚠ `vendor numbers`</sub>

- **[jevmem](https://github.com/illescasDaniel/jev-mem)** — Long-term memory for AI agents (MCP server, CLI, library and hooks on one SQLite file) that never calls an LLM: Jev decides whether a note is safe, what kind it is, whether it contradicts an older one, which notes matter for a question and whether they are enough. <sub>(written by a model)</sub>
  <sub>`Project` · illescasDaniel · `Py` · `noul` · `choice` · `score` · call site [`src/jevmem/decider.py`](https://github.com/illescasDaniel/jev-mem/blob/HEAD/src/jevmem/decider.py), read by a model 2026-11-15 · ⚠ `vendor numbers`</sub>

- **[jevmod](https://github.com/ohernandezdev/jevmod)** — Moderation for communities and apps, powered by Jev (TypeSafe): probabilities per category, thresholds you own. Discord/Telegram/Reddit bots, CLI, Python, npm, HTTP API, MCP. <sub>(upstream description)</sub>
  <sub>`Plugin` · ohernandezdev · `Py` · call site [`jevmod/judge.py`](https://github.com/ohernandezdev/jevmod/blob/HEAD/jevmod/judge.py), read 2026-09-24</sub>

- **[jevnav](https://github.com/dtduc-git/jevnav)** — Page truth for browser agents — and decisions that replay, test and audit. Jev picks the element, risky actions are gated, every run replays offline in CI. <sub>(upstream description)</sub>
  <sub>`Project` · dtduc-git · `Py` · call site [`src/jevnav/decide.py`](https://github.com/dtduc-git/jevnav/blob/HEAD/src/jevnav/decide.py), read 2026-09-24</sub>

- **[jevpilot](https://github.com/bloudhood/jevpilot)** — MCP server that gives an agent a browser that finishes a goal on its own: it drives a real Chrome step by step with Jev choosing each action, stops with a question when unsure or a value is missing, and holds buy, pay and delete buttons for approval. <sub>(written by a model)</sub>
  <sub>`Plugin` · bloudhood · `TS` · `choice` · `noul` · `score` · call site [`src/decision/adapters.ts`](https://github.com/bloudhood/jevpilot/blob/HEAD/src/decision/adapters.ts), read by a model 2026-11-23</sub>

- **[JevRAG](https://github.com/ajanm007/jevrag)** — Python library that turns five RAG judgement calls into nouls Jev answers: whether the evidence so far is enough to stop retrieving, where to split a chunk, which passages earn a context slot, whether an answer stays grounded, and whether a cached answer is safe to reuse. <sub>(written by a model)</sub>
  <sub>`Project` · ajanm007 · `Py` · `noul` · call site [`jevrag/decision.py`](https://github.com/ajanm007/jevrag/blob/HEAD/jevrag/decision.py), read by a model 2026-11-10</sub>

- **[jevrail](https://github.com/samanx10/jevrail)** — Pre-execution guard for terminal coding agents: before Claude Code or Codex runs a shell command, it asks Jev how likely the command is to destroy work, touch production or leak data, plus its blast radius and category, and blocks, confirms or allows it. <sub>(written by a model)</sub>
  <sub>`Plugin` · samanx10 · `Go` · `noul` · `score` · `choice` · call site [`internal/jev/client.go`](https://github.com/samanx10/jevrail/blob/HEAD/internal/jev/client.go), read by a model 2026-12-19</sub>

- **[jevshield](https://github.com/lgy1027/jevshield)** — Sub-100ms security gate for AI agent tool calls, powered by TypeSafe's Jev (System-1) decision model. Single-request Choice/Noul/Score evaluation, dual-factor blocking matrix, calibrated-confidence routing, fail-closed parsing, zero-config local fallback. LangChain-ready. <sub>(upstream description)</sub>
  <sub>`Project` · lgy1027 · `Py` · call site [`jevshield/client.py`](https://github.com/lgy1027/jevshield/blob/HEAD/jevshield/client.py), read 2026-09-22</sub>

- **[jit-context](https://github.com/wojciechwiesner/jit-context)** — Architectural Moat: JIT-JEV Context OS — Epistemic runtime & JEV System 1 context gate for AI agents (L0 SQLite WAL <3ms, Epistemic Invariants I1–I10, CERN Zenodo DOI: 10.5281/zenodo.22649542) <sub>(upstream description)</sub>
  <sub>`Project` · wojciechwiesner · `Py` · call site [`src/cognitive/jev_engine.py`](https://github.com/wojciechwiesner/jit-context/blob/HEAD/src/cognitive/jev_engine.py), read 2026-09-24</sub>

- **[Juardrails](https://github.com/abhaybhargav/juardrails)** — Go guardrails service with a web UI and CLI: a policy's choice, score and noul questions, built in a visual editor or YAML, go to Jev in one call, and explicit rules then decide from the answers. It ships policy packs for Claude Code tool use and Kubernetes pod security. <sub>(written by a model)</sub>
  <sub>`Project` · abhaybhargav · `Go` · `choice` · `score` · `noul` · call site [`internal/guardrail/jev.go`](https://github.com/abhaybhargav/juardrails/blob/HEAD/internal/guardrail/jev.go), read by a model 2026-11-15 · ⚠ `no licence`</sub>

- **[Juger vite, bloquer juste](https://github.com/lorenzorama/juger-vite-bloquer-juste)** — Talk demo (IndabaX Madagascar 2026) of a mail agent under prompt injection: Jev nouls quarantine incoming mail that addresses an AI and block drafts that leave the user's request or leak a secret; a shadow configuration only observes, and a Jev score grades each run against a golden set. <sub>(written by a model)</sub>
  <sub>`Project` · lorenzorama · `Py` · `noul` · call site [`backend/app/guard.py`](https://github.com/lorenzorama/juger-vite-bloquer-juste/blob/HEAD/backend/app/guard.py), read by a model 2026-11-24</sub>

- **[langchain-typesafe](https://docs.langchain.com/oss/python/integrations/providers/typesafe)** — The LangChain integration: a classifier plus experimental middleware for model routing and for gating risky tool calls before they run.
  <sub>`Integration` · `Py` · `choice` · `score` · `noul` · ⚠ `early access`</sub>

- **[last-exit](https://github.com/0x963D/last-exit)** — A cyberpunk border encounter powered by TypeSafe Jev. Bluff the guard. Inspect the receipts. <sub>(upstream description)</sub>
  <sub>`Project` · 0x963d · `JS` · call site [`lib/hosted.mjs`](https://github.com/0x963D/last-exit/blob/HEAD/lib/hosted.mjs), read 2026-09-22</sub>

- **[LGTM](https://github.com/Temikus/lgtm)** — CLI and GitHub Action that scores pull requests with Jev: it asks typed questions about a PR, such as whether the diff matches its description, stays in scope, is free of malice and security mistakes, and is tested, and turns the answers into a verdict without writing comments or merging. <sub>(written by a model)</sub>
  <sub>`Integration` · Temikus · `Go` · `noul` · `score` · `choice` · call site [`internal/jev/client.go`](https://github.com/Temikus/lgtm/blob/HEAD/internal/jev/client.go), read by a model 2026-12-12</sub>

- **[Lisa](https://github.com/turenlabs/lisa)** — GitHub Action that reviews each pull request with Jev and fails the check on a problem: it asks yes/no questions about each part of the diff, such as whether it adds a secret, a security hole, prompt injection or needless complexity, plus an optional license choice. <sub>(written by a model)</sub>
  <sub>`Integration` · turenlabs · `Py` · `noul` · `choice` · call site [`lisa/api.py`](https://github.com/turenlabs/lisa/blob/HEAD/lisa/api.py), read by a model 2026-12-09</sub>

- **[Liuyao · 六爻](https://github.com/masonweb3/liuyao)** — I Ching divination site in which Jev only reads the user's question: a choice sorts it into a topic, which picks the use god for the reading, and nouls screen out self-harm, emergencies and gambling and check the question is sincere; the chart and the verdict come from deterministic rules. <sub>(written by a model)</sub>
  <sub>`Project` · masonweb3 · `TS` · `choice` · `noul` · call site [`src/pages/api/judge.ts`](https://github.com/masonweb3/liuyao/blob/HEAD/src/pages/api/judge.ts), read by a model 2026-11-25</sub>

- **[mastra-jev-moderation](https://github.com/CodeAlive-AI/mastra-jev-moderation)** — Input moderation for Mastra agents on TypeSafe Jev — one file <sub>(upstream description)</sub>
  <sub>`Project` · codealive-ai · `TS` · call site [`jev-moderation.ts`](https://github.com/CodeAlive-AI/mastra-jev-moderation/blob/HEAD/jev-moderation.ts), read 2026-09-22</sub>

- **[mbc2 (AI video censor and auto-cutter)](https://github.com/Khalil-Alturk/mbc2)** — Self-hosted Rust desktop app that makes local videos family-friendly: Jev answers yes/no questions about sampled frames against plain-English criteria such as nudity or kissing, and FFmpeg cuts the flagged shots at shot boundaries. <sub>(written by a model)</sub>
  <sub>`Project` · Khalil-Alturk · `Rs` · `noul` · call site [`src/provider.rs`](https://github.com/Khalil-Alturk/mbc2/blob/HEAD/src/provider.rs), read by a model 2027-01-01</sub>

- **[Mechanical Jev](https://github.com/Lasimeri/Mechanical-Jev)** — Rust client, command line and terminal interface for System One questions. Besides one-off queries, its gate acts, asks for review or escalates on each answer, label and rank run questions over many inputs, and a Claude Code hook asks you before a shell command it reads as risky. <sub>(written by a model)</sub>
  <sub>`SDK` · Lasimeri · `Rs` · `noul` · `choice` · `score` · call site [`src/client.rs`](https://github.com/Lasimeri/Mechanical-Jev/blob/HEAD/src/client.rs), read by a model 2026-11-17 · ⚠ `vendor numbers`</sub>

- **[Memworthy](https://github.com/AfnanHussain10/Memworthy)** — Python library deciding what an agent should remember: for each candidate it asks a decision model typed questions, such as whether it is a lasting fact or a passing state, whose fact it is, whether it corrects an old one or holds a secret; a policy turns the answers into store, update or ignore. <sub>(written by a model)</sub>
  <sub>`SDK` · AfnanHussain10 · `Py` · `noul` · `choice` · `score` · call site [`src/memworthy/judges/jev.py`](https://github.com/AfnanHussain10/Memworthy/blob/HEAD/src/memworthy/judges/jev.py), read by a model 2026-12-13</sub>

- **[Mercury Agent](https://github.com/ms1963/Mercury-Agent-featuring-Jev)** — Self-hosted TypeScript agent platform with a CLI, a web UI, chat gateways and multi-agent workflows, plus an optional Jev decision engine reached through OpenRouter that routes tasks between models, judges risk, triages incoming messages and drives reflection. <sub>(written by a model)</sub>
  <sub>`Project` · ms1963 · `TS` · `choice` · `noul` · `score` · call site [`packages/core/src/decision/jev.ts`](https://github.com/ms1963/Mercury-Agent-featuring-Jev/blob/HEAD/packages/core/src/decision/jev.ts), read by a model 2026-12-13</sub>

- **[nethack-jev](https://github.com/statico/jev-nethack)** — Jev plays NetHack with no LLM in the loop: code reads the screen and lists the legal options, and each turn Jev answers a choice of best action, a noul on whether the Valkyrie is in serious danger, and a choice of safest action, which wins when danger is high. <sub>(written by a model)</sub>
  <sub>`Project` · statico · `Py` · `choice` · `noul` · call site [`jev/bot.py`](https://github.com/statico/jev-nethack/blob/HEAD/jev/bot.py), read by a model 2026-11-16 · ⚠ `vendor numbers` `archived`</sub>

- **[omp-jevens-classifier](https://github.com/STRML/omp-jevens-classifier)** — Jev-powered model-judged permission gate for OMP (TypeSafe System One) <sub>(upstream description)</sub>
  <sub>`Project` · strml · `TS` · call site [`jev.ts`](https://github.com/STRML/omp-jevens-classifier/blob/HEAD/jev.ts), read 2026-09-22 · ⚠ `archived`</sub>

- **[onesie](https://github.com/frodi-karlsson/onesie)** — Command line tool that gates scripts and CI on Jev: --pick asks a choice, --rate a score and a plain question a noul, and thresholds turn each answer into an exit code (0 pass, 1 block, 7 unsure: hand off to a person). It ships a shell-safety gate, a GitHub Action and a Claude Code plugin. <sub>(written by a model)</sub>
  <sub>`Project` · frodi-karlsson · `Go` · `choice` · `score` · `noul` · call site [`internal/plan/wire.go`](https://github.com/frodi-karlsson/onesie/blob/HEAD/internal/plan/wire.go), read by a model 2026-11-17</sub>

- **[open-jev-approvals](https://github.com/alexj11324/open-jev-approvals)** — Binary approval gate for Codex and Claude Code — every intercepted tool call is reviewed by TypeSafe JEV and composed through a versioned local policy, with scoped authorization. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · alexj11324 · `Go` · cited file [`internal/jev/client.go`](https://github.com/alexj11324/open-jev-approvals/blob/HEAD/internal/jev/client.go), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[openclaw-typesafe-ai](https://github.com/Olli0103/openclaw-typesafe-ai)** — Optional typed TypeSafe AI Jev decisions for OpenClaw, with SecretRef credentials and strict API validation. <sub>(upstream description)</sub>
  <sub>`Project` · olli0103 · `TS` · call site [`src/client.ts`](https://github.com/Olli0103/openclaw-typesafe-ai/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[opencode-jev-guard](https://github.com/CogFlux/opencode-jev-guard)** — OpenCode 2 plugin that sends every shell command (local or via FarHand) to TypeSafe's Jev and asks you first when it leaves files outside the project, installs software globally, changes global settings, is harmful or exposes private data <sub>(upstream description)</sub>
  <sub>`Plugin` · cogflux · `TS` · call site [`src/jev.ts`](https://github.com/CogFlux/opencode-jev-guard/blob/HEAD/src/jev.ts), read by a model 2026-11-05</sub>

- **[OpenJev for Claude Code](https://github.com/darwintechlab/claude-jev)** — Claude Code plugin whose MCP server gives the agent Jev tools (jev_choice, jev_noul, jev_score, jev_ask) for small decisions, such as whether a command is safe or which team gets a ticket. Each answer meets a gate that acts when confident and escalates when not; risky commands meet a stricter one. <sub>(written by a model)</sub>
  <sub>`Plugin` · darwintechlab · `TS` · `choice` · `noul` · `score` · call site [`mcp-server/src/client.ts`](https://github.com/darwintechlab/claude-jev/blob/HEAD/mcp-server/src/client.ts), read by a model 2026-11-24</sub>

- **[openrouter-jev-mcp](https://github.com/ctmx/openrouter-jev-mcp)** — High-speed System One Jev AI decision gateway and MCP server powered by OpenRouter <sub>(upstream description)</sub>
  <sub>`Plugin` · ctmx · `Py` · call site [`examples/demo_typesafe_sdk.py`](https://github.com/ctmx/openrouter-jev-mcp/blob/HEAD/examples/demo_typesafe_sdk.py), read 2026-09-22</sub>

- **[PasteGuard](https://github.com/Ryankapa/PasteGuard)** — Windows tray agent that stops ClickFix attacks: when you copy text that looks like a command, it asks Jev whether it is a ClickFix attack, turns the probability into a 0-100 risk score, and removes the command from the clipboard when the score reaches your threshold. <sub>(written by a model)</sub>
  <sub>`Project` · Ryankapa · `C#` · `noul` · call site [`src/PasteGuard/JevClient.cs`](https://github.com/Ryankapa/PasteGuard/blob/HEAD/src/PasteGuard/JevClient.cs), read by a model 2026-12-14</sub>

- **[PermitMCP](https://github.com/qinpei-dev/permit-mcp)** — MCP server that lets an agent ask Jev to pick one of several skills or judge whether a local file operation should go ahead, while hard rules decide whether a tool may run; the model cannot override a denial or an approval requirement. <sub>(written by a model)</sub>
  <sub>`Plugin` · qinpei-dev · `Py` · `choice` · call site [`src/jev/typesafe.py`](https://github.com/qinpei-dev/permit-mcp/blob/HEAD/src/jev/typesafe.py), read by a model 2027-01-01</sub>

- **[pi-jev-code](https://github.com/KamilPostrozny/pi-jev-code)** — Single-agent Pi coding coprocessor with Jev semantic gates, baseline-to-current diff review, and append-only observability telemetry. <sub>(upstream description)</sub>
  <sub>`Project` · kamilpostrozny · `TS` · call site [`src/index.ts`](https://github.com/KamilPostrozny/pi-jev-code/blob/HEAD/src/index.ts), read 2026-09-22</sub>

- **[pi-jev-permit](https://github.com/kurihada/pi-jev-permit)** — A Jev (TypeSafe System One) permission gate for the Pi coding agent: judges every bash / write / edit call before it runs <sub>(upstream description)</sub>
  <sub>`Project` · kurihada · `TS` · call site [`src/jev.ts`](https://github.com/kurihada/pi-jev-permit/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[pi-sieve](https://github.com/risingpresage/pi-sieve)** — Extensions for the Pi coding agent: semantic routing, compaction that asks Jev or Clef which parts of the history to keep, durable tabs and a guardrail suite, using Pi's classifier questions mapped to Jev's yes/no, choice and score types. <sub>(written by a model)</sub>
  <sub>`Plugin` · risingpresage · `TS` · `noul` · `choice` · `score` · call site [`src/classifier-adapter.ts`](https://github.com/risingpresage/pi-sieve/blob/HEAD/src/classifier-adapter.ts), read by a model 2026-12-21</sub>

- **[pi-typesafe-approve](https://github.com/Davidasx/pi-typesafe-approve)** — Pi coding-agent extension that asks a System One model such as Jev which policy category a Bash command most importantly falls in (choice), decoding pipes and encoded payloads first; routine commands run without a prompt and anything flagged stops and asks the user. <sub>(written by a model)</sub>
  <sub>`Plugin` · Davidasx · `TS` · `choice` · call site [`src/systemone.ts`](https://github.com/Davidasx/pi-typesafe-approve/blob/HEAD/src/systemone.ts), read by a model 2026-11-15</sub>

- **[pkg-gate](https://github.com/hemanth/pkg-gate)** — Pre-install security gate for npm lifecycle scripts using TypeSafe System One. <sub>(upstream description)</sub>
  <sub>`Project` · hemanth · `JS` · call site [`src/gate.js`](https://github.com/hemanth/pkg-gate/blob/HEAD/src/gate.js), read 2026-09-22</sub>

- **[Press O'Clock](https://github.com/alvillalta/press-oclock)** — Agentic RAG assistant for journalists that collects press releases from email and answers questions about them. Jev, through LangChain's TypeSafe classifier, triages incoming mail: whether the body has enough content, and whether it is spam or toxic. <sub>(written by a model)</sub>
  <sub>`Project` · alvillalta · `Py` · `noul` · call site [`backend/app/integrations/typesafe_client.py`](https://github.com/alvillalta/press-oclock/blob/HEAD/backend/app/integrations/typesafe_client.py), read by a model 2026-12-13</sub>

- **[progressgate](https://github.com/AshutoshVJTI/progressgate)** — Detect semantic stagnation in AI agent loops <sub>(upstream description)</sub>
  <sub>`Project` · ashutoshvjti · `TS` · call site [`experiments/jev-client.ts`](https://github.com/AshutoshVJTI/progressgate/blob/HEAD/experiments/jev-client.ts), read 2026-09-22</sub>

- **[pydantic-jev-examples](https://github.com/adtyavrdhn/pydantic-jev-examples)** — Pydantic AI capabilities made stronger with Jev: small runnable demos, one file each <sub>(upstream description)</sub>
  <sub>`Project` · adtyavrdhn · `Py` · call site [`flappy_bird/jev_player.py`](https://github.com/adtyavrdhn/pydantic-jev-examples/blob/HEAD/flappy_bird/jev_player.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Pálpito para 30X](https://github.com/blockstars-labs/30x-JEV)** — Spanish prototype deciding, per sign-up, what 30X sends, to whom and when: one Jev call asks the person's role, pain and goal (choices), intent (score) and whether the profile is genuine (noul); code rules pick the program and action or hand off to a person, and Jev nouls check each drafted message. <sub>(written by a model)</sub>
  <sub>`Project` · blockstars-labs · `Py` · `choice` · `score` · `noul` · call site [`app/jev.py`](https://github.com/blockstars-labs/30x-JEV/blob/HEAD/app/jev.py), read by a model 2026-11-23 · ⚠ `no licence`</sub>

- **[ReadyCode Reader](https://github.com/ReadycodeAI/readycode-reader)** — MCP server that answers questions about huge PDFs, Word files and spreadsheets with cited passages. It asks Jev yes/no questions about each candidate passage: whether it addresses the question, whether it tries to instruct the AI, whether passages conflict and whether they are enough. <sub>(written by a model)</sub>
  <sub>`Project` · ReadycodeAI · `JS` · `noul` · call site [`src/core.cjs`](https://github.com/ReadycodeAI/readycode-reader/blob/HEAD/src/core.cjs), read by a model 2026-12-15 · ⚠ `vendor numbers`</sub>

- **[reflex](https://github.com/ursuciprian/reflex)** — Pre-execution hook for Claude Code, Codex CLI, opencode and pi. Before a tool runs it can ask Jev whether the call mutates, exfiltrates or strays off task (nouls), its blast radius (score) and environment (choice); it also guards against prompt injection and picks a LiteLLM model. <sub>(written by a model)</sub>
  <sub>`Plugin` · ursuciprian · `JS` · `noul` · `score` · `choice` · call site [`providers.mjs`](https://github.com/ursuciprian/reflex/blob/HEAD/providers.mjs), read by a model 2026-11-14</sub>

- **[rwxlite](https://github.com/hamr0/rwxlite)** — Small local classifier, 23 MB and about 20 ms, that says whether an API operation reads, writes or cannot be undone. It takes Jev-shaped requests and answers two yes/no questions, isX and changes, as arithmetic on its three class probabilities. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · hamr0 · `JS` · `noul` · cited file [`src/answerer.js`](https://github.com/hamr0/rwxlite/blob/HEAD/src/answerer.js), read by a model 2026-12-23 · ⚠ `not Jev itself`</sub>

- **[s1s](https://github.com/cpaczek/s1s)** — System One Search: navigate and trace code with TypeSafe judgments and repository evidence <sub>(upstream description)</sub>
  <sub>`Project` · cpaczek · `TS` · call site [`src/client.ts`](https://github.com/cpaczek/s1s/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[Sael](https://github.com/cipherTing/sael)** — Text-review gateway in front of OpenAI- and Anthropic-format AI services: Jev answers a set of nouls and scores about each turn's user input, the gateway blocks or logs by the rules and thresholds you set in its console, and forwards the rest unchanged. <sub>(written by a model)</sub>
  <sub>`Project` · cipherTing · `Go` · `noul` · `score` · call site [`cli/internal/questions/moderation.go`](https://github.com/cipherTing/sael/blob/HEAD/cli/internal/questions/moderation.go), read by a model 2026-11-11</sub>

- **[Safer with Jev](https://github.com/andrelandgraf/safer-with-jev)** — Public API and newspaper-style site showcasing Jev safety judgments: it asks Jev noul and score questions on whether a prompt tries to override instructions or extract hidden prompts, whether an image or a model's reply is unsafe and how severe the harm is, and can forward clean requests. <sub>(written by a model)</sub>
  <sub>`Project` · andrelandgraf · `TS` · `noul` · `score` · call site [`src/lib/judge.ts`](https://github.com/andrelandgraf/safer-with-jev/blob/HEAD/src/lib/judge.ts), read by a model 2026-12-05 · ⚠ `no licence`</sub>

- **[Second Judge](https://github.com/xenstar/second-judge)** — MCP server for coding agents: 12 typed tools ask Jev Choice, Score, and Noul questions to verify claims against evidence, screen untrusted content before it enters context, review diffs, and gate completion claims; malformed or low-confidence answers fail closed. <sub>(written by a model)</sub>
  <sub>`Plugin` · xenstar · `TS` · `choice` · `score` · `noul` · call site [`src/server.ts`](https://github.com/xenstar/second-judge/blob/HEAD/src/server.ts), read by a model 2026-12-16 · ⚠ `self-submitted`</sub>

- **[shade-arena-jev-monitor](https://github.com/nican2018/shade-arena-jev-monitor)** — Evaluating TypeSafe's Jev as a fast monitor and action gate for agent sabotage in SHADE-Arena, compared with Gemini 2.5 Flash/Pro. <sub>(upstream description)</sub>
  <sub>`Project` · nican2018 · `Py` · call site [`llms/typesafe_llm.py`](https://github.com/nican2018/shade-arena-jev-monitor/blob/HEAD/llms/typesafe_llm.py), read 2026-09-22</sub>

- **[shady-town](https://github.com/tpaulshippy/shady-town)** — Shady Town: social-deduction party game for the living room TV, moderated by TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · tpaulshippy · `Rb` · call site [`lib/shady_town/evaluator.rb`](https://github.com/tpaulshippy/shady-town/blob/HEAD/lib/shady_town/evaluator.rb), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[siege](https://github.com/vnmoorthy/siege)** — SIEGE: 200 people vs one agent. A typed action gate (TypeSafe System One) that learns from every breach, evaluated by W&B Weave, hardened by a defender loop. Built at CoreWeave Hacks: Agent Loops 2026. <sub>(upstream description)</sub>
  <sub>`Project` · vnmoorthy · `TS` · call site [`backend/app/gate.py`](https://github.com/vnmoorthy/siege/blob/HEAD/backend/app/gate.py), read 2026-09-22</sub>

- **[sloppy-jevs-extension](https://github.com/neddes/sloppy-jevs-extension)** — Open-source Chrome extension that filters AI-generated prose and ads with Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · neddes · `JS` · call site [`background.js`](https://github.com/neddes/sloppy-jevs-extension/blob/HEAD/background.js), read 2026-09-22</sub>

- **[Snapif](https://github.com/snapif/snapif)** — Rust library and CLI that scores one agent tool call as Auto, Review or Escalate: it asks a System One backend, Jev by default, for a harm-class choice and a battery of nouls about the call, applies a shipped policy, and can run as a pre-tool-use hook. <sub>(written by a model)</sub>
  <sub>`Project` · snapif · `Rs` · `choice` · `noul` · `score` · call site [`src/backends/http.rs`](https://github.com/snapif/snapif/blob/HEAD/src/backends/http.rs), read by a model 2026-11-20</sub>

- **[Social Risk · Qwen3-VL + Jev](https://github.com/TianJinWeiBoss520/social-risk-qwen-jev)** — Research project on misogyny in Chinese image-and-text memes: a LoRA-tuned Qwen3-VL turns each post into structured evidence, and Jev answers one noul under a fixed policy on whether the post attacks or demeans women; code turns the probability into risk bands. <sub>(written by a model)</sub>
  <sub>`Project` · TianJinWeiBoss520 · `Py` · `noul` · call site [`experiments/v1/src/run_ltedi_jev_cloud20.py`](https://github.com/TianJinWeiBoss520/social-risk-qwen-jev/blob/HEAD/experiments/v1/src/run_ltedi_jev_cloud20.py), read by a model 2026-11-10</sub>

- **[stepwarden](https://github.com/getexcited/stepwarden)** — Every tool call your agent makes, checked before it runs. A Claude Code plugin that uses TypeSafe AI's Jev to verify each pending tool call against the session plan, then allows it, asks you, or blocks it. Proof of concept <sub>(upstream description)</sub>
  <sub>`Plugin` · getexcited · `TS` · call site [`lib/jev.ts`](https://github.com/getexcited/stepwarden/blob/HEAD/lib/jev.ts), read 2026-09-22 · ⚠ `one commit`</sub>

- **[StopSpam](https://github.com/htearih/stopspam-jev-bot)** — Telegram bot that removes spam and scam messages from group chats: it asks Jev several narrow questions about each message, such as whether it is unsolicited promotion, a fake-earnings or crypto scam, phishing or a request for credentials, and skips members who have posted cleanly for a while. <sub>(written by a model)</sub>
  <sub>`Project` · htearih · `JS` · `choice` · `score` · `noul` · call site [`tgcloud/lib/core/jev.js`](https://github.com/htearih/stopspam-jev-bot/blob/HEAD/tgcloud/lib/core/jev.js), read by a model 2026-12-27 · ⚠ `no licence`</sub>

- **[Strayguard](https://github.com/Eve2512/Strayguard)** — Git pre-commit hook that asks Jev whether each new file belongs in your repository, catching scratch scripts, debug dumps, build output and local config before they are committed, in under a second and with no configuration. <sub>(written by a model)</sub>
  <sub>`Project` · Eve2512 · `Py` · `choice` · call site [`src/strayguard/jev.py`](https://github.com/Eve2512/Strayguard/blob/HEAD/src/strayguard/jev.py), read by a model 2026-12-28</sub>

- **[subagent-jev](https://github.com/g0-0000/pi-subagent-jev)** — Compliance gate for subagent dispatches in CodeBuddy Code, Claude Code and pi: before a subagent starts it asks configured Jev questions about the task and blocks or warns, and an opt-in tool gate scores a Bash or edit call's risk and asks whether a person should approve it. Errors fail open. <sub>(written by a model)</sub>
  <sub>`Plugin` · g0-0000 · `TS` · `noul` · `score` · `choice` · call site [`jev/client.ts`](https://github.com/g0-0000/pi-subagent-jev/blob/HEAD/jev/client.ts), read by a model 2026-11-21</sub>

- **[subagent-jev](https://github.com/G0-0000/subagent-jev)** — Compliance gate for subagent dispatches on CodeBuddy Code, Claude Code and pi: before a subagent starts, Jev checks the task against configured rules, and the gate blocks or warns on violations and fails open on errors. <sub>(written by a model)</sub>
  <sub>`Plugin` · G0-0000 · `TS` · `choice` · `score` · `noul` · call site [`jev/client.ts`](https://github.com/G0-0000/subagent-jev/blob/HEAD/jev/client.ts), read by a model 2027-01-02</sub>

- **[switchboard](https://github.com/aniruddh-krovvidi/switchboard)** — Guardrail + model router for LLM gateways on TypeSafe's Jev (System One model), with an independent accuracy/calibration/latency evaluation. Stdlib Python. <sub>(upstream description)</sub>
  <sub>`Project` · aniruddh-krovvidi · `Py` · call site [`jev.py`](https://github.com/aniruddh-krovvidi/switchboard/blob/HEAD/jev.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[Switchboard](https://github.com/gauravlahoti/Switchboard)** — IT service desk agent with a fast and a slow model: Jev decides whether a message is a real IT request, whether the person has permission and whether an action needs approval, and Gemini is called only when that reasoning is needed. <sub>(written by a model)</sub>
  <sub>`Project` · gauravlahoti · `Py` · `noul` · `choice` · `score` · call site [`app/jev.py`](https://github.com/gauravlahoti/Switchboard/blob/HEAD/app/jev.py), read by a model 2026-12-19</sub>

- **[system-one-security](https://github.com/ankushchadha/system-one-security)** — Rerunnable security experiments on System One decision models, Jev and Cloudflare's Clef: they ask whether claims are supported by a synthetic knowledge base in the state, then edit the state or inject instructions to see whether the verdicts follow. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ankushchadha · `TS` · `choice` · `noul` · call site [`src/backends.ts`](https://github.com/ankushchadha/system-one-security/blob/HEAD/src/backends.ts), read by a model 2026-12-15</sub>

- **[TypeCheck](https://github.com/jev-engineering/typecheck)** — Discord moderation bot, formerly Jev Image Guard. For each text or image rule it asks Jev nouls such as whether the post meets the policy, gives enough context and promotes the conduct, and a choice for what the author is doing; reference rules ask whether an image matches a stored one. <sub>(written by a model)</sub>
  <sub>`Project` · jev-engineering · `TS` · `noul` · `choice` · call site [`server/jev.ts`](https://github.com/jev-engineering/typecheck/blob/HEAD/server/jev.ts), read by a model 2026-11-21</sub>

- **[typesafe-migration-guard](https://github.com/opaielsheikh/typesafe-migration-guard)** — Automated database migration safety reviewer powered by TypeSafe AI (Jev System One model) <sub>(upstream description)</sub>
  <sub>`Project` · opaielsheikh · `TS` · call site [`lib/typesafe.ts`](https://github.com/opaielsheikh/typesafe-migration-guard/blob/HEAD/lib/typesafe.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[typesafe-triage-guard](https://github.com/shivam2003-dev/typesafe-triage-guard)** — Three composable judgment pipelines on TypeSafe's Jev: support-ticket triage, observability alert triage, and a deploy-risk gate. <sub>(upstream description)</sub>
  <sub>`Project` · shivam2003-dev · `Py` · call site [`src/triage/mock.py`](https://github.com/shivam2003-dev/typesafe-triage-guard/blob/HEAD/src/triage/mock.py), read 2026-09-22</sub>

- **[Umby's Jev Stack](https://github.com/Umbylicus/umby-jev-stack)** — Tree of fourteen agent skills that call Jev over HTTP: repo and diff reviews ask independent noul questions per defect class, others screen secrets, breaking changes, risky commands and prompt injection, triage issues, test a site in the browser and pick internal-link targets. <sub>(written by a model)</sub>
  <sub>`Plugin` · Umbylicus · `JS` · `noul` · `choice` · `score` · call site [`skills/umby-jev-link/lib.mjs`](https://github.com/Umbylicus/umby-jev-stack/blob/HEAD/skills/umby-jev-link/lib.mjs), read by a model 2026-12-08</sub>

- **[Veilgate](https://github.com/rajdeepratan/veilgate)** — PII and data-loss redaction firewall for LLM pipelines: regex finds candidate spans, Jev judges each one with yes/no and score questions (personal data, secrets, regulated data, severity), and the span is allowed, redacted, rerouted to a local model or blocked, then restored in the reply. <sub>(written by a model)</sub>
  <sub>`Project` · rajdeepratan · `TS` · `noul` · `score` · call site [`packages/core/src/jev/adapter.ts`](https://github.com/rajdeepratan/veilgate/blob/HEAD/packages/core/src/jev/adapter.ts), read by a model 2026-12-19</sub>

- **[vigilant-heron](https://github.com/coo-quack/vigilant-heron)** — Reverse-proxy router that screens web requests before they reach a site: fixed rules block obvious attacks, and for the rest it asks a decision model, Jev by default, whether the sanitized request is an attack, whether it addresses an AI and which kind of attack it is. <sub>(written by a model)</sub>
  <sub>`Project` · coo-quack · `Rs` · `noul` · `choice` · call site [`src/backend/system_one.rs`](https://github.com/coo-quack/vigilant-heron/blob/HEAD/src/backend/system_one.rs), read by a model 2026-12-02</sub>

- **[Vulnder](https://github.com/fullymiddleaged/vulnder)** — Cloudflare Worker that ranks the CVEs matching your stack by what to fix first; Jev reads the stack description you give it and answers whether the text is aimed at an AI rather than describing a stack, what scale and hosting it describes, and which close catalog product each loose name means. <sub>(written by a model)</sub>
  <sub>`Project` · fullymiddleaged · `TS` · `choice` · `noul` · call site [`src/resolve/jev.ts`](https://github.com/fullymiddleaged/vulnder/blob/HEAD/src/resolve/jev.ts), read by a model 2026-12-27</sub>

- **[wakegate](https://github.com/shitianfang/wakegate)** — Ask Jev whether a sleeping agent's wakeup is worth a full LLM turn before you resume it. A fail-open wake gate for long-running agents on Workers, Durable Objects and Node. <sub>(upstream description)</sub>
  <sub>`Project` · shitianfang · `TS` · call site [`src/index.ts`](https://github.com/shitianfang/wakegate/blob/HEAD/src/index.ts), read 2026-09-22</sub>

- **[XavierJev](https://github.com/liu-x27/XavierJev)** — A local decision layer in Jev's shape: yes/no, choice and rubric questions read off one token's logprobs from a local model, with a Claude Code permission gate measured on held-out command sets.
  <sub>`Jev-like alternative` · Xinyu Liu · `TS` · `noul` · `choice` · `score` · cited file [`src/gate.ts`](https://github.com/liu-x27/XavierJev/blob/HEAD/src/gate.ts), read 2026-09-25 · ⚠ `not Jev itself` `AI-written`</sub>

- **[your-cto-jev](https://github.com/hierichhsu/your-cto-jev)** — A sharp-tongued CTO for git commit and for Claude Code, Cursor, Gemini CLI and Codex: before a commit, a shell command or an agent's "done", it asks Jev a few yes/no questions, such as a leaked credential, a destructive command or a retry loop, and blocks, warns or stays silent. <sub>(written by a model)</sub>
  <sub>`Plugin` · hierichhsu · `TS` · `noul` · `score` · call site [`src/api.ts`](https://github.com/hierichhsu/your-cto-jev/blob/HEAD/src/api.ts), read by a model 2026-12-23</sub>

- **[zcode-jev](https://github.com/Zahrannnn/zcode-jev)** — Typed judgment layer for coding agents — gates from PRD to ship. Jev-ready, provider-agnostic. <sub>(upstream description)</sub>
  <sub>`Integration` · zahrannnn · `TS` · call site [`src/backends/jev.ts`](https://github.com/Zahrannnn/zcode-jev/blob/HEAD/src/backends/jev.ts), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
