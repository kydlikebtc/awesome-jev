# Output validation

<sub>[awesome-jev](../../README.md) · [中文](output-validation.zh-CN.md)</sub>

_Check a model's output against a rubric before it reaches a user._

Every catalogued example of this decision — 262 of them. The same rows, with caveats, are in [the index](../../README.md#output-validation); [the site](https://kydlikebtc.github.io/awesome-jev/?p=output-validation&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#output-validation): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 2 · call site 256 · wire shape 2 · example only 0 · independent reports 16 · negative results 1 · no file cited 4. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [Cookbook: Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check) <sub>`Official docs` · `Py` · `choice`</sub>
- [Cookbook: Guardrails for LLMs](https://docs.typesafe.ai/cookbooks/llm_guardrails) <sub>`Official docs` · `Py` · `noul` · `score`</sub>

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](../benchmarks.md) sets every benchmark's measurement side by side.

- **[Cookbook: Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check)** ⭐ — Catches wrong or invented citations against the source document with one Choice, using its confidence to flag borderline cases for review.
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Guardrails for LLMs](https://docs.typesafe.ai/cookbooks/llm_guardrails)** ⭐ — Screens every message in and out of an LLM app in one request, naming hazards and scoring how much harm complying would do.
  <sub>`Official docs` · `Py` · `noul` · `score`</sub>

- **[AgentRun](https://github.com/parcha-ai/agentrun)** — Open-source platform that runs Claude Code, Codex, OpenCode or pi agents with learning, durable runs and a control plane; its typed workflows add Jev judge steps (choice, noul, score, box) whose answers and confidence decide whether a case goes on, back to an agent, or to review. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · parcha-ai · `TS` · `choice` · `noul` · `score` · call site [`packages/jev/src/index.ts`](https://github.com/parcha-ai/agentrun/blob/HEAD/packages/jev/src/index.ts), read by a model 2026-11-26</sub>

- **[celesto](https://github.com/CelestoAI/celesto)** — Secure and persistent computer for AI agents -- build your own Grokbot, and Muse.
  <sub>`Project` · ★1k+ · celestoai · `Py` · call site [`examples/pr-review-jev/models.py`](https://github.com/CelestoAI/celesto/blob/HEAD/examples/pr-review-jev/models.py), read 2026-09-22</sub>

- **[latitude-llm](https://github.com/latitude-dev/latitude-llm)** — Open-source observability for AI agents that flags where agents fail in their traces. An off-by-default pre-classifier asks Jev one noul per flagger dimension, at most 11 per call; when a probability reaches the threshold, a session sampling would skip goes to that flagger's LLM classification. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · latitude-dev · `TS` · call site [`packages/platform/ai-jev/src/jev-shadow-decision-provider.ts`](https://github.com/latitude-dev/latitude-llm/blob/HEAD/packages/platform/ai-jev/src/jev-shadow-decision-provider.ts), read 2026-09-22</sub>

- **[reticle](https://github.com/reticlehq/reticle)** — Checks an agent's "done" by driving the running app and returning pass, fail or cannot tell. Its benchmark harness asks Jev, in one call on captured evidence, five nouls (did the intended consequence happen, is the capture clean, did the app error), a pass/fail/unknown choice and a severity score. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · reticlehq · `TS` · call site [`bench/harness/jev.mjs`](https://github.com/reticlehq/reticle/blob/HEAD/bench/harness/jev.mjs), read 2026-09-24</sub>

- **[abide](https://github.com/coldteadotai/abide)** — Hooks into Claude Code, Codex, OpenCode and Pi and, on every edit or turn, asks Jev one yes-or-no question per rule in AGENTS.md or CLAUDE.md, showing only the rule and the diff; a broken rule goes back to the agent to fix. On 93 replayed sessions Jev flagged 39 edits; a reviewer confirmed 10. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · coldteadotai · `TS` · call site [`packages/cli/src/lib/jev.ts`](https://github.com/coldteadotai/abide/blob/HEAD/packages/cli/src/lib/jev.ts), read 2026-09-24</sub>

- **[arc-cua](https://github.com/shhivv/arc-cua)** — macOS action loop for computer-use agents: a planner hands off a bounded desktop subtask, and Jev picks each next UI operation and target from what the window exposes, as `choice` questions, with one more `choice` per success criterion; literal text only ever comes from the planner. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · shhivv · `Py` · `choice` · call site [`src/arc_cua/policies/typesafe.py`](https://github.com/shhivv/arc-cua/blob/HEAD/src/arc_cua/policies/typesafe.py), read by a model 2026-10-29</sub>

- **[atomic](https://github.com/bastani-inc/atomic)** — Coding-agent runtime in which workflows are versioned TypeScript stages with executable checks, review gates and human approvals. Its AI package lists Jev from models.dev as a System One decision model on five providers, apart from the chat models; the README does not say where a workflow calls it. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · bastani-inc · `TS` · call site [`packages/ai/src/decision-models.generated.ts`](https://github.com/bastani-inc/atomic/blob/HEAD/packages/ai/src/decision-models.generated.ts), read 2026-09-24</sub>

- **[Canny](https://github.com/qkal/Canny)** — Guards against a coding agent claiming it finished: reads tool output, the diff and test results, then judges whether the completion claim holds.
  <sub>`Project` · ★100+ · `TS` · `noul` · `score` · call site [`src/jev.ts`](https://github.com/qkal/Canny/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[Claude x Jev](https://github.com/charlesdove977/claude-x-jev)** — Claude Code skill and commands in which Jev, through OpenRouter, sorts and Claude writes: classify, check or score batches, send only unsure items to Claude, verify Claude's drafts, and gate tool calls with a PreToolUse hook that asks whether a call can be undone and whether it serves the task. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · charlesdove977 · `Py` · `choice` · `noul` · `score` · call site [`skill/scripts/jev.py`](https://github.com/charlesdove977/claude-x-jev/blob/HEAD/skill/scripts/jev.py), read by a model 2026-10-30 · ⚠ `marketing`</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)** — DeepSeek Harness plugin with twelve opt-in features using Jev as the judgment model: skill selection and glob-result ranking (one `noul` per candidate), completion and goal checks, drift reminders, interjection routing, tool-output and test-log filtering, and approval of single workspace operations. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · luobosibing2 · `TS` · `noul` · call site [`packages/jev/src/selection.ts`](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts), read by a model 2026-10-28</sub>

- **[fastbrowse](https://github.com/agent-labs-dev/fastbrowse)** — Browser agent: each page is indexed into candidate controls and Jev chooses the next one, so it cannot click what is not there; a Gemini Flash LLM plans and reads, and answers cite the page. Its maintainer recorded 99.2% on 46 tasks against 97.8% for hosted Browser Use, at under a tenth of the cost. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · agent-labs-dev · `Rs` · `Py` · call site [`crates/fastbrowse-clients/src/system_one.rs`](https://github.com/agent-labs-dev/fastbrowse/blob/HEAD/crates/fastbrowse-clients/src/system_one.rs), read by a model 2026-11-05</sub>

- **[formanator](https://github.com/timrogers/formanator)** — Submits Forma benefit claims from the command line or an MCP client. With --category-provider jev, Jev picks the benefit and category with a choice over the pairs Forma allows plus no_match, seeing only merchant and description; under 0.5 confidence or no match it falls back to the configured LLM. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · timrogers · `Rs` · call site [`src/typesafe.rs`](https://github.com/timrogers/formanator/blob/HEAD/src/typesafe.rs), read 2026-09-22</sub>

- **[Herdr-Jev](https://github.com/flaviomartil/herdr-jev)** — Plugin for Herdr and AI-Harness that routes coding-agent turns: Jev scores each task's difficulty and scope, picks its intent and the tool or skill to use, and other questions gate diffs and read agent panes, before work goes to a worker model with independent review. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · flaviomartil · `TS` · `score` · `choice` · `noul` · call site [`src/routing/questions.ts`](https://github.com/flaviomartil/herdr-jev/blob/HEAD/src/routing/questions.ts), read by a model 2026-11-28</sub>

- **[jev-eval-agent](https://github.com/vinilana/jev-eval-agent)** — An agent that routes evaluation work through typed decisions.
  <sub>`Project` · ★100+ · vinilana · `TS` · call site [`agent/lib/jev-router.ts`](https://github.com/vinilana/jev-eval-agent/blob/HEAD/agent/lib/jev-router.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-guard](https://github.com/leepokai/jev-guard)** — Security hook for coding agents: before each tool call Jev judges how much harm it could do, whether the user asked for it and whether it follows untrusted text, and code denies, asks or allows; afterwards Jev scans the result for prompt injection. For Claude Code, Codex, Cursor and more. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · leepokai · `JS` · call site [`src/jev.js`](https://github.com/leepokai/jev-guard/blob/HEAD/src/jev.js), read 2026-09-22</sub>

- **[jev-lint](https://github.com/mizchi/jev-lint)** — Linter for what parsers miss: ast-grep picks the code, Jev is asked each rule's one-sentence question about every match, such as whether the comment above claims something untrue of the code, and matches over the cutoff are flagged. 99 rules ship, from 48 questions; judged code goes to the API. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · mizchi · `TS` · call site [`src/jev.ts`](https://github.com/mizchi/jev-lint/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[jev-mcp](https://github.com/jkudish/jev-mcp)** — A ready-made judgement toolbox for agents: fact verification, content screening, semantic ranking, classification and extraction as separate tools.
  <sub>`Plugin` · ★100+ · `JS` · `choice` · `score` · `noul` · call site [`src/provider.ts`](https://github.com/jkudish/jev-mcp/blob/HEAD/src/provider.ts), read 2026-09-22</sub>

- **[jev-review](https://github.com/NiazMorshed2007/jev-review)** — A local-first MCP plugin for continuous code-quality review by coding agents.
  <sub>`Plugin` · ★100+ · niazmorshed2007 · `TS` · call site [`src/jev/client.ts`](https://github.com/NiazMorshed2007/jev-review/blob/HEAD/src/jev/client.ts), read 2026-09-22</sub>

- **[Jevlint (codegirl-007)](https://github.com/codegirl-007/jevlint)** — Linter that checks code against plain-language rules: Tree-sitter extracts each code unit and Jev answers one `choice` per rule (pass, fail, optionally skip or abstain); a failure is reported only when its confidence reaches the rule's floor. Other backends: OpenAI, OpenRouter, Cloudflare. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · codegirl-007 · `Go` · `choice` · call site [`internal/evaluation/client.go`](https://github.com/codegirl-007/jevlint/blob/HEAD/internal/evaluation/client.go), read by a model 2026-10-26</sub>

- **[OntoSmith](https://github.com/dongbumlee/ontosmith)** — Ontology-driven knowledge-graph builder on Neo4j: cheap models propose entities and triples under a schema a person approved, and Jev judges each with noul gates (same entity, relation holds, axiom admitted) and a choice of relation label, so only judged facts with their evidence span are written. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · dongbumlee · `Py` · `noul` · `choice` · `score` · call site [`pipeline/decisions.py`](https://github.com/dongbumlee/ontosmith/blob/HEAD/pipeline/decisions.py), read by a model 2026-11-26 · ⚠ `3rd-party key`</sub>

- **[openwhisper](https://github.com/Knuckles92/OpenWhisper)** — Local speech-to-text, dictation, and meetings with Whisper and OpenAI API. Optional Windows x64 engines: Parakeet, Qwen3-ASR, Nemotron Streaming, and Moonshine.
  <sub>`Project` · ★100+ · knuckles92 · `Py` · call site [`benchmarks/typesafe_experiments.py`](https://github.com/Knuckles92/OpenWhisper/blob/HEAD/benchmarks/typesafe_experiments.py), read 2026-09-22</sub>

- **[oxlint-plugin-jev](https://github.com/wobsoriano/oxlint-plugin-jev)** — An oxlint rule that is a yes/no question about a function, call, JSX element or file: each match goes to Jev, and the plugin reports an error when the yes-probability clears your cutoff.
  <sub>`Plugin` · ★100+ · wobsoriano · `TS` · call site [`src/jev.ts`](https://github.com/wobsoriano/oxlint-plugin-jev/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[perch: semantic code linting](https://github.com/lakeday-org/perch)** — Tree-sitter finds and ranks methods, then user-authored YAML rules compile into nouls, with severity read as the rubric's expected value rather than the top band.
  <sub>`Project` · ★100+ · `JS` · `choice` · `score` · `noul` · call site [`src/cli.js`](https://github.com/lakeday-org/perch/blob/HEAD/src/cli.js), read 2026-09-22</sub>

- **[stanley-code](https://github.com/devagrawal09/stanley-code)** — Code-change checker CLI: a Jev choice routes each request to a workflow or cannot_tell; each workflow is code asking Jev small questions about bounded evidence, such as whether a hunk belongs to the task or a test got weaker. Other requests go to a coding agent, and a workflow for them is drafted. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · devagrawal09 · `TS` · call site [`src/adapters/jev.ts`](https://github.com/devagrawal09/stanley-code/blob/HEAD/src/adapters/jev.ts), read 2026-09-22</sub>

- **[supercov](https://github.com/supercorp-ai/supercov)** — Code quality and coverage judgements for coding agents, in Rust.
  <sub>`Project` · ★100+ · supercorp-ai · `Rs` · call site [`crates/supercov-cli/src/quality.rs`](https://github.com/supercorp-ai/supercov/blob/HEAD/crates/supercov-cli/src/quality.rs), read 2026-09-22</sub>

- **[vexjoy-agent](https://github.com/notque/vexjoy-agent)** — Toolkit of 44 agents, 63 skills and 79 hooks routed from plain-English requests. Its /d router asks Jev to classify a request and gates dispatch on whether the route keeps the requested outcome; its auto-compact plugin, past 60% context, asks three nouls per unclear tool call and prunes verbatim. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · notque · `Py` · call site [`plugins/jev-auto-compact/hooks/jev-auto-compact.mjs`](https://github.com/notque/vexjoy-agent/blob/HEAD/plugins/jev-auto-compact/hooks/jev-auto-compact.mjs), read 2026-09-22</sub>

- **[/slopgap](https://github.com/OptikToolsGit/Slopgap)** — Supervisor skill for coding agents that runs about 225 fast Jev checks on the agent's live thinking, chat and tool calls, flags drift to a separate monitor chat, and nudges, stops or logs an agent that misbehaves. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · OptikToolsGit · `JS` · `noul` · `choice` · `score` · call site [`slopgap/skill/scripts/slopgap_config.mjs`](https://github.com/OptikToolsGit/Slopgap/blob/HEAD/slopgap/skill/scripts/slopgap_config.mjs), read by a model 2026-12-18</sub>

- **[adhere](https://github.com/darkmatter/adhere)** — Linter for rules a normal linter cannot check, written as Markdown with should and should-not examples. It asks Jev whether each file breaks each rule and reports those above a threshold with the part of the file Jev points at; adhere validate flags rules a linter could check or that contradict. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · darkmatter · `TS` · `noul` · `choice` · call site [`src/providers/jev.ts`](https://github.com/darkmatter/adhere/blob/HEAD/src/providers/jev.ts), read by a model 2026-11-06</sub>

- **[atoma](https://github.com/atoma-run/atoma)** — Platform that coordinates AI agents to turn a request into finished work. Jev takes its bounded decisions: which agent or stored recipe takes a task, with a noul on whether each candidate fits, and whether a plan or result can be approved; unsure answers go back to the run's models. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · atoma-run · `TS` · `choice` · `noul` · call site [`src/core/jev.ts`](https://github.com/atoma-run/atoma/blob/HEAD/src/core/jev.ts), read by a model 2026-11-06</sub>

- **[augustus](https://github.com/24601/Augustus)** — Agent skill for the decision-model class (classifiers, encoders/decoders, specialized AR heads, System One). TypeSafe Jev is the dominant exemplar. Composition algebra, question design, validation gates. MIT.
  <sub>`Plugin` · ★10+ · 24601 · `Py` · call site [`.agents/skills/augustus/SKILL.md`](https://github.com/24601/Augustus/blob/HEAD/.agents/skills/augustus/SKILL.md), read 2026-09-24</sub>

- **[citation-verifier](https://github.com/MarissaFamularo/citation-verifier)** — Check whether each cited paper supports the sentence citing it. Claude proves the quote, TypeSafe's Jev scores it, a human decides. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · marissafamularo · `JS` · call site [`src/lib/typesafe.js`](https://github.com/MarissaFamularo/citation-verifier/blob/HEAD/src/lib/typesafe.js), read 2026-09-22</sub>

- **[claude-jev](https://github.com/0x7067/claude-jev)** — Claude Code and Pi plugin that sends small judgments to Jev: whether an edit breaks a rule in CLAUDE.md (blocked with a file:line citation), which context blocks to keep verbatim at compaction, a model tier per subagent with nouls on its brief, and a routing hint per prompt. Every hook fails open. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · 0x7067 · `Py` · call site [`scripts/jev.py`](https://github.com/0x7067/claude-jev/blob/HEAD/scripts/jev.py), read 2026-09-22</sub>

- **[claude-referee](https://github.com/ismaildasci/claude-referee)** — Unofficial Claude Code plugin that checks "done" claims and small judgement calls with Jev and keeps a local receipt of each: commands (done, decide, judge, claims) batch nouls, choices or scores into one request, and a Stop hook records, or in soft mode warns, when no counted check backs a claim. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · ismaildasci · `TS` · `noul` · `choice` · `score` · call site [`src/engine/client.ts`](https://github.com/ismaildasci/claude-referee/blob/HEAD/src/engine/client.ts), read by a model 2026-11-07</sub>

- **[Clean Code Review](https://github.com/frostney/clean-code-review)** — Reviewer for a public GitHub pull request, a diff or a file: for every code file it asks Jev, through Vercel AI Gateway, a question set drawn from Robert C. Martin's Clean Code (score and noul questions on naming, functions, comments and smells), and a writing model drafts the review. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · frostney · `TS` · `noul` · `score` · call site [`agent/lib/judging/judge.ts`](https://github.com/frostney/clean-code-review/blob/HEAD/agent/lib/judging/judge.ts), read by a model 2026-12-05</sub>

- **[cmd-mod-jev-nudge](https://github.com/CommandCodeAI/cmd-mod-jev-nudge)** — Command Code mod: nudges the agent to keep going when it stops with work left, judged by Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · commandcodeai · `TS` · call site [`src/protocol.ts`](https://github.com/CommandCodeAI/cmd-mod-jev-nudge/blob/HEAD/src/protocol.ts), read 2026-09-24</sub>

- **[cultivar](https://github.com/pinecone-io/cultivar)** — Use cultivar to test your Agent Skills and Docs by running them in sandboxes, and across different agents. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · pinecone-io · `Py` · call site [`evals/framework/typesafe_grader.py`](https://github.com/pinecone-io/cultivar/blob/HEAD/evals/framework/typesafe_grader.py), read 2026-09-22</sub>

- **[diffjury](https://github.com/raihankhan-rk/diffjury)** — DiffJury — TypeSafe Jev PR risk router + code review coach <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · raihankhan-rk · `TS` · call site [`src/lib/review.ts`](https://github.com/raihankhan-rk/diffjury/blob/HEAD/src/lib/review.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[dsh-jev-plugin](https://github.com/jackie-cqz/dsh-jev-plugin)** — DeepSeek Harness plugin that gives agents Jev's noul, choice and score as tools, and can also use Jev as a pre-execution risk gate (a score over risk levels that denies a tool call, asks for approval or lets it run), a review of tool results and a model router. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · jackie-cqz · `TS` · `noul` · `choice` · `score` · call site [`src/client.ts`](https://github.com/jackie-cqz/dsh-jev-plugin/blob/HEAD/src/client.ts), read by a model 2026-11-08</sub>

- **[dsh-jev-tools](https://github.com/HorusJiang/dsh-jev-tools)** — DeepSeek Harness plugin asking Jev, before tool output enters the context, which segments of a long read or fetch matter (kept by rank, not threshold), whether a fetched page holds instructions aimed at an AI (warned at 0.75, left unchanged), which skill to suggest, and if a done claim has evidence. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · horusjiang · `TS` · call site [`src/config.ts`](https://github.com/HorusJiang/dsh-jev-tools/blob/HEAD/src/config.ts), read 2026-09-24</sub>

- **[ErisLint](https://github.com/Eriskii/ErisLint)** — Rust linter for code-quality rules you write in JSON: it asks Jev whether a function is needlessly complicated, a name is misleading or a comment adds anything, and maps the answers to warnings or errors by your thresholds. CLI with an optional VS Code extension. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Eriskii · `Rs` · `choice` · call site [`src/jev.rs`](https://github.com/Eriskii/ErisLint/blob/HEAD/src/jev.rs), read by a model 2026-12-18</sub>

- **[Gallant](https://github.com/madxmike/gallant)** — Go linter whose rules are questions for a decision model about a file's text, answered as noul, choice or score against a confidence threshold. By default it asks Jev through OpenCode Zen's free Jev model; other providers serve Liquid's, Cloudflare's or local models. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · madxmike · `Go` · `noul` · `choice` · `score` · call site [`eval/opencode/opencode.go`](https://github.com/madxmike/gallant/blob/HEAD/eval/opencode/opencode.go), read by a model 2026-11-06</sub>

- **[hermes-jev](https://github.com/keeltrace/hermes-nerve)** — Typed System One decisions, ranking, verification, and an opt-in Hermes tool gate using TypeSafe Jev.
  <sub>`Project` · ★10+ · keeltrace · `Py` · call site [`hermes_nerve/client.py`](https://github.com/keeltrace/hermes-nerve/blob/HEAD/hermes_nerve/client.py), read 2026-09-22</sub>

- **[hermes-jev-plugin](https://github.com/ajensenwaud/hermes-jev-plugin)** — TypeSafe Jev (System One) decision tools for Hermes Agent: jev_check / jev_route / jev_score / jev_evaluate <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · ajensenwaud · `Py` · call site [`client.py`](https://github.com/ajensenwaud/hermes-jev-plugin/blob/HEAD/client.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[invalidate](https://github.com/chopratejas/invalidate)** — The invalidation layer for AI memory. Every fact gets a lease; new evidence ends it. Built on TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · chopratejas · `Py` · call site [`evals/screen_matrix.py`](https://github.com/chopratejas/invalidate/blob/HEAD/evals/screen_matrix.py), read 2026-09-22</sub>

- **[james_library](https://github.com/topherchris420/james_library)** — R.A.I.N. Lab is an experimental scientific-agent architecture that separates fast local judgment, independent probabilistic evaluation, multi-agent deliberation, evidence, and authorization into distinct computational layers.🐙(Predates Karpathy's AutoResearch) <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · topherchris420 · `Rs` · call site [`james_library/judgment/typesafe.py`](https://github.com/topherchris420/james_library/blob/HEAD/james_library/judgment/typesafe.py), read 2026-09-24 · ⚠ `archived`</sub>

- **[jeff](https://github.com/Alurith/jeff)** — Read-only Go CLI that checks source files against rules with Jev, locally or in CI: each rule (failure-path integrity, undisclosed side effects, duplicated policy, names contradicting behaviour) is a yes/no question per file, and the rule's thresholds decide pass, fail or inconclusive. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Alurith · `Go` · `noul` · call site [`internal/typesafe/client.go`](https://github.com/Alurith/jeff/blob/HEAD/internal/typesafe/client.go), read by a model 2026-10-31</sub>

- **[jes](https://github.com/everafterlabs/jes)** — Open-source guardrails for AI agents: policies ask a decision model whether a prompt, retrieved page, skill, subagent, tool call, tool result or response carries prompt injection, a jailbreak, a data leak or a risky action, and block at your own threshold. Secrets and PII are redacted locally first. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · everafterlabs · `Py` · `noul` · `choice` · call site [`src/jes/backend.py`](https://github.com/everafterlabs/jes/blob/HEAD/src/jes/backend.py), read by a model 2026-11-02</sub>

- **[JEV Jornada](https://github.com/caio-moliveira/workshop-jev)** — Workshop sales agent in LangGraph, in Portuguese, whose decisions (three guardrail nouls, a choice of which of seven queries answers the question, three nouls checking the reply is faithful) go to Jev, to an OpenAI or Anthropic LLM, or both, comparing accuracy, latency, tokens and cost. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · caio-moliveira · `Py` · `noul` · `choice` · call site [`backend/app/providers/jev.py`](https://github.com/caio-moliveira/workshop-jev/blob/HEAD/backend/app/providers/jev.py), read by a model 2026-11-03 · ⚠ `no licence` `3rd-party key`</sub>

- **[Jev Workflows](https://github.com/integrate-your-mind/jev-codex-plugin)** — Codex and Claude Code plugin whose MCP tools put an agent's small judgements to Jev: classify a decision among the candidates it has, diagnose a failed command from its evidence, check whether evidence supports a completion claim and each acceptance criterion, or ask typed questions about one state. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · integrate-your-mind · `TS` · `choice` · `noul` · `score` · call site [`source/jev-workflows/src/contracts.ts`](https://github.com/integrate-your-mind/jev-codex-plugin/blob/HEAD/source/jev-workflows/src/contracts.ts), read by a model 2026-11-04</sub>

- **[jev-auto-router](https://github.com/miniLV/Jev-Auto-Router)** — Jev Auto Router (Jev Router): experimental per-call GPT model routing for Codex via TypeSafe Jev and a local Responses proxy, with independent task verification. <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · ★10+ · minilv · `TS` · call site [`src/codex-router/jev.ts`](https://github.com/miniLV/Jev-Auto-Router/blob/HEAD/src/codex-router/jev.ts), read by a model 2026-11-05</sub>

- **[jev-axi](https://github.com/shiftynick/jev-axi)** — CLI that puts Jev in front of coding agents: a Claude Code or Codex hook asks whether each command is destructive or leaks secrets and blocks it or asks, and recipes review diffs, triage build logs, gate commits and pushes, and rank files; a GitHub Action is included. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · shiftynick · `TS` · `noul` · `score` · `choice` · call site [`src/recipes/questions.ts`](https://github.com/shiftynick/jev-axi/blob/HEAD/src/recipes/questions.ts), read by a model 2026-12-04 · ⚠ `vendor numbers`</sub>

- **[jev-belay](https://github.com/valentynkit/jev-belay)** — Claude Code Stop hook that blocks an unverified done: reads the transcript for evidence, asks Jev once, fails open on everything else <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · valentynkit · `JS` · call site [`belay.mjs`](https://github.com/valentynkit/jev-belay/blob/HEAD/belay.mjs), read 2026-09-24</sub>

- **[jev-browser](https://github.com/polku-learning/jev-browser)** — One grounded Jev/Playwright core: typed SDK, persistent CLI, and MCP server with native browser operations and deterministic assertions. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · tontoko · `JS` · call site [`src/decision.ts`](https://github.com/polku-learning/jev-browser/blob/HEAD/src/decision.ts), read 2026-09-24</sub>

- **[jev-chat-windows-deepseek-jev](https://github.com/Aimark-dai/jev-chat-windows-deepseek-jev)** — Windows 微信回复助手：DeepSeek 官方生成话术，TypeSafe JEV 官方判断排序，支持可取消的 3 秒自动发送。
  <sub>`Project` · ★10+ · aimark-dai · `Py` · call site [`core/typesafe_client.py`](https://github.com/Aimark-dai/jev-chat-windows-deepseek-jev/blob/HEAD/core/typesafe_client.py), read 2026-09-22 · ⚠ `archived`</sub>

- **[jev-cli (jevctl)](https://github.com/Nasrallah-AL/jev-cli)** — Command-line tool (npm jevctl) for typed judgments: verify asks Jev whether evidence supports, contradicts or says nothing about each claim and which item it rests on, and other commands screen for injection, classify, extract, find, rerank, match, route, gate tool calls and compact transcripts. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Nasrallah-AL · `TS` · `choice` · call site [`src/core/verify.ts`](https://github.com/Nasrallah-AL/jev-cli/blob/HEAD/src/core/verify.ts), read by a model 2026-12-04</sub>

- **[jev-code](https://github.com/FrancoisChastel/jev-code)** — Jev, TypeSafe's System One classifier, as a tool inside Claude Code, Codex, Pi, and OpenCode: typed classify, check, score, rank, and ask, plus one-command setup. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · francoischastel · `TS` · call site [`integrations/opencode/jev.ts`](https://github.com/FrancoisChastel/jev-code/blob/HEAD/integrations/opencode/jev.ts), read 2026-09-22</sub>

- **[jev-column-race](https://github.com/goodrahstar/jev-column-race)** — Jev vs Gemini 3.8 Flash: labelling 1,000 app reviews, 4.1× faster and 7× cheaper <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · goodrahstar · `JS` · call site [`lib/racers.mjs`](https://github.com/goodrahstar/jev-column-race/blob/HEAD/lib/racers.mjs), read 2026-09-22</sub>

- **[jev-commit](https://github.com/valentynkit/jev-commit)** — A pre-commit hook: one call judges whether the commit message matches the diff.
  <sub>`Project` · ★10+ · valentynkit · `Py` · call site [`jev_commit/jev.py`](https://github.com/valentynkit/jev-commit/blob/HEAD/jev_commit/jev.py), read 2026-09-22</sub>

- **[jev-cua](https://github.com/ronadin2002/jev-cua)** — Voice and text control for macOS. One floating bar, live UI action selection with Jev, and a continuous observe–act–verify loop. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · ronadin2002 · `Swift` · call site [`Sources/Core.swift`](https://github.com/ronadin2002/jev-cua/blob/HEAD/Sources/Core.swift), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-e2e](https://github.com/perixtar/jev-e2e)** — Natural-language end-to-end tests for web apps, powered by Jev and Playwright. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · perixtar · `TS` · call site [`src/runner.ts`](https://github.com/perixtar/jev-e2e/blob/HEAD/src/runner.ts), read 2026-09-24</sub>

- **[jev-enforce](https://github.com/erkamyaman/jev-enforce)** — Claude Code plugin that checks every reply and file edit against your CLAUDE.md or AGENTS.md: one Jev noul per rule in a single request, and broken rules are quoted back as a Stop or PostToolUse block so Claude fixes them in the same turn. Also a CLI for CI. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · erkamyaman · `TS` · `noul` · call site [`dist/src/jev.js`](https://github.com/erkamyaman/jev-enforce/blob/HEAD/dist/src/jev.js), read by a model 2026-10-24</sub>

- **[jev-feels](https://github.com/Qew7/jev-feels)** — Semantic decisions as ordinary Ruby — feels?, decide, score, Rails validations and pattern matching powered by Jev
  <sub>`Project` · ★10+ · qew7 · `Rb` · call site [`lib/jev/client.rb`](https://github.com/Qew7/jev-feels/blob/HEAD/lib/jev/client.rb), read 2026-09-22</sub>

- **[jev-judge-mcp](https://github.com/PyModel/jev-judge-mcp)** — Typed judgment tools for MCP agents. TypeSafe's Jev model as verify, screen, find, classify, rerank, decide, compare, extract, review, gate, and score: the model judges, policy decides auto, review, or escalate. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · pymodel · `Py` · call site [`src/jev_judge_mcp/domain/questions.py`](https://github.com/PyModel/jev-judge-mcp/blob/HEAD/src/jev_judge_mcp/domain/questions.py), read 2026-09-24</sub>

- **[jev-libero](https://github.com/Dimweaker/jev-libero)** — Fine-grained robot control with Jev, physics previews, and configurable LIBERO tasks. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · dimweaker · `Py` · call site [`src/jev_libero/client.py`](https://github.com/Dimweaker/jev-libero/blob/HEAD/src/jev_libero/client.py), read 2026-09-22</sub>

- **[jev-lint](https://github.com/ckorhonen/jev-lint)** — Fuzzy linter for coding agents: after an agent writes a file, each of the team's plain-language rules is asked as a Jev noul, and about 0.3 s later the agent hears which rules it broke. Can generate rules from the repository; Cloudflare and OpenAI judges as alternatives. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · ckorhonen · `TS` · `noul` · call site [`src/jev.ts`](https://github.com/ckorhonen/jev-lint/blob/HEAD/src/jev.ts), read by a model 2026-10-24</sub>

- **[jev-mcp](https://github.com/burnigtm/jev-mcp)** — MCP server that puts TypeSafe Jev on the coding loop in Cursor, Codex, and any MCP client <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · burnigtm · `TS` · call site [`src/typesafe.ts`](https://github.com/burnigtm/jev-mcp/blob/HEAD/src/typesafe.ts), read 2026-09-24</sub>

- **[jev-pref](https://github.com/doeixd/jev-pref)** — Turn your AGENTS.md preferences into a fast, Jev-powered AI linter. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · doeixd · `JS` · call site [`packages/jev-pref/src/config.js`](https://github.com/doeixd/jev-pref/blob/HEAD/packages/jev-pref/src/config.js), read 2026-09-22</sub>

- **[jev-rag-benchmark](https://github.com/erendikmenn/jev-rag-benchmark)** — Reproducible benchmark for measuring Jev reranking quality, latency, and cost in RAG <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · erendikmenn · `Py` · call site [`src/jev_rag_benchmark/rerankers.py`](https://github.com/erendikmenn/jev-rag-benchmark/blob/HEAD/src/jev_rag_benchmark/rerankers.py), read 2026-09-22 · author's conclusion: favourable (author-stated, not reproduced here)</sub>

- **[jev-recruiter](https://github.com/skeptrunedev/jev-recruiter)** — A Jev powered LinkedIn recruiting agent. Watch it browse relevant profiles, save links, and review evidence against your hiring brief. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · skeptrunedev · `Py` · call site [`jev_ultrafast/decision_provider.py`](https://github.com/skeptrunedev/jev-recruiter/blob/HEAD/jev_ultrafast/decision_provider.py), read 2026-09-22</sub>

- **[jev-security-scan](https://github.com/win4r/jev-security-scan)** — 使用 TypeSafe Jev 审查 Skill 与 MCP 可疑行为 \| Review Agent Skills and MCP code with Jev, static evidence, and explicit coverage gaps <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · win4r · `Py` · call site [`scripts/jev_client.py`](https://github.com/win4r/jev-security-scan/blob/HEAD/scripts/jev_client.py), read 2026-09-24</sub>

- **[jev-spec](https://github.com/nozomi-koborinai/jev-spec)** — ⚡ Catch spec drift on every commit: check your code against your Markdown specs with TypeSafe AI's Jev model. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · nozomi-koborinai · `TS` · call site [`src/evaluator/jev-evaluator.ts`](https://github.com/nozomi-koborinai/jev-spec/blob/HEAD/src/evaluator/jev-evaluator.ts), read 2026-09-22</sub>

- **[jev-subtitle-translator](https://github.com/GeekLinkDev/jev-subtitle-translator)** — Translate SRT subtitles with structured LLM output and check every translation with Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · geeklinkdev · `Py` · call site [`src/jev_subtitle_translator/cli.py`](https://github.com/GeekLinkDev/jev-subtitle-translator/blob/HEAD/src/jev_subtitle_translator/cli.py), read 2026-09-24</sub>

- **[jev-trip](https://github.com/liaoyuhua/jev-trip)** — Two Minds, One Trip. https://jev-trip.vercel.app/ <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · liaoyuhua · `TS` · call site [`lib/providers/jev.ts`](https://github.com/liaoyuhua/jev-trip/blob/HEAD/lib/providers/jev.ts), read 2026-09-24</sub>

- **[jev-ui-test](https://github.com/buer2233/jev-ui-test)** — UI test framework, a fork of jev-ultrafast: natural-language YAML cases run by pytest, Jev picks each step's action and target, and semantic assertions ask one `noul` per atomic claim about the page, with thresholds left in test code. The author reports a 458 ms median per action decision. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · buer2233 · `Py` · `noul` · call site [`jev_ultrafast/framework/judge.py`](https://github.com/buer2233/jev-ui-test/blob/HEAD/jev_ultrafast/framework/judge.py), read by a model 2026-10-28 · ⚠ `vendor numbers`</sub>

- **[jev_project_context](https://github.com/poiuyjie/jev_project_context)** — Evidence-first long-term experiment memory skill for AI coding agents, with optional Jev decision-model layers <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · poiuyjie · `Py` · call site [`scripts/jev_client.py`](https://github.com/poiuyjie/jev_project_context/blob/HEAD/scripts/jev_client.py), read 2026-09-22</sub>

- **[Jevboard](https://github.com/asheehuang/jevboard)** — Windows tray tool that fixes homophone errors in Microsoft Bopomofo input before you press Enter: it reads the IME's candidates for each character position and asks Jev one Choice per position in a single request, then suggests corrections you apply with Tab. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · asheehuang · `C#` · `choice` · call site [`src/JevClient.cs`](https://github.com/asheehuang/jevboard/blob/HEAD/src/JevClient.cs), read by a model 2026-11-02</sub>

- **[Jevflow](https://github.com/parth1811/jevflow)** — Claude Code plugin that holds the agent to a phased plan, each phase with a definition of done and a check. At each stop it runs them and asks Jev which phase the work is in, how far it got, and whether it is stuck, off goal or claiming done early; a tested policy says go on, next phase or done. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · parth1811 · `Py` · `choice` · `noul` · `score` · call site [`plugin/jevflow/judge.py`](https://github.com/parth1811/jevflow/blob/HEAD/plugin/jevflow/judge.py), read by a model 2026-11-04</sub>

- **[jevlint](https://github.com/iamtoomas/JevLint)** — Configurable semantic linting powered by Jev, with file-level NOUL judgments and a magic-strings plugin. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · huntedman · `TS` · call site [`src/jev-client.ts`](https://github.com/iamtoomas/JevLint/blob/HEAD/src/jev-client.ts), read 2026-09-22</sub>

- **[jevlint](https://github.com/Ice-Hazymoon/jevlint)** — Linter for code-review rules syntax cannot decide, each written as a plain-English yes/no question such as whether a secret reaches a log: Jev returns a probability per rule and chunk of code, reported like any linter's hits with files, lines, rule ids and exit codes. Rules are tested on fixtures. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Ice-Hazymoon · `TS` · `noul` · `choice` · call site [`src/client.ts`](https://github.com/Ice-Hazymoon/jevlint/blob/HEAD/src/client.ts), read by a model 2026-11-03</sub>

- **[jevloop](https://github.com/zjunlp/JevLoop)** — The agent loop where decisions don't cost a large language model call. Zero deps, runs offline, no API key needed. <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · zjunlp · `TS` · call site [`bench/compare.ts`](https://github.com/zjunlp/JevLoop/blob/HEAD/bench/compare.ts), read 2026-09-22</sub>

- **[JevPR](https://github.com/HexyeDEV/JevPR)** — PR Risk review, automated by Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · hexyedev · `Py` · call site [`src/JevPR/providers/jev.py`](https://github.com/HexyeDEV/JevPR/blob/HEAD/src/JevPR/providers/jev.py), read 2026-09-24</sub>

- **[jevreel](https://github.com/DeepAleph/jevreel)** — MCP server and agent skill that searches video without embeddings: frames go onto labelled contact sheets of sixty, Jev judges every sheet with a yes/no (is it in this minute) plus a choice of where, and the best windows are re-checked on full frames. Agents get moments, times and probabilities. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · DeepAleph · `Py` · `noul` · `choice` · `score` · call site [`src/jevreel/judge.py`](https://github.com/DeepAleph/jevreel/blob/HEAD/src/jevreel/judge.py), read by a model 2026-10-31</sub>

- **[jgrep (npm: jevgrep)](https://github.com/kyu1204/jgrep)** — grep for what code does: one Noul per code chunk, diff hunk or CSV row, printed as file:line hits with probabilities. --diff gates a PR in CI on a rule written in English (exit 0 match / 1 clean / 2 error); --tests lists the test files a diff can affect.
  <sub>`Project` · ★10+ · kyu1204 · `TS` · `noul` · `choice` · `score` · call site [`src/providers.ts`](https://github.com/kyu1204/jgrep/blob/HEAD/src/providers.ts), read 2026-09-23 · ⚠ `unverified claims` `self-submitted`</sub>

- **[judgelint](https://github.com/jpcamara/judgelint)** — Linter for conventions written in plain English as bullets in a README: for each file and each bullet it asks Jev whether the file breaks the rule (yes/no questions, or choice questions for rules with options), then reports violations with line numbers and an exit code like any linter. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · jpcamara · `Rs` · `noul` · `choice` · call site [`src/protocol.rs`](https://github.com/jpcamara/judgelint/blob/HEAD/src/protocol.rs), read by a model 2026-11-28</sub>

- **[lejudge-jev-jepa](https://github.com/AbdelStark/lejudge-jev-jepa)** — Natural-language constraints for JEPA world-model planning, judged by a decision model instead of an LLM. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · abdelstark · `Py` · call site [`lejudge/judge/jev.py`](https://github.com/AbdelStark/lejudge-jev-jepa/blob/HEAD/lejudge/judge/jev.py), read 2026-09-24</sub>

- **[lintus](https://github.com/virolea/lintus)** — A linter whose rules are written in plain language. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · virolea · `Rs` · call site [`crates/jev/src/client.rs`](https://github.com/virolea/lintus/blob/HEAD/crates/jev/src/client.rs), read 2026-09-24</sub>

- **[OpenCode plugin for decision models](https://github.com/atvari-eu/opencode-decisions)** — OpenCode plugin where Jev screens tool results for junk and prompt injection, vets permission requests, picks the model and reasoning effort for each turn, keeps or drops tool calls during compaction, checks whether the agent stopped early and searches code by meaning. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · atvari-eu · `TS` · `noul` · `choice` · `score` · call site [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts), read by a model 2026-11-20</sub>

- **[patdown](https://github.com/tyler-dot-earth/patdown)** — Block, steer, and "fuzzy lint" with Jev to make agents follow your rules and conventions. CLI, github action, pi package, and more. Built with Effect.
  <sub>`Project` · ★10+ · tyler-dot-earth · `TS` · call site [`apps/patdown/src/typesafe-judge.ts`](https://github.com/tyler-dot-earth/patdown/blob/HEAD/apps/patdown/src/typesafe-judge.ts), read 2026-09-22</sub>

- **[Pi Jev Guard](https://github.com/zszz3/Pi-Jev-Guide)** — Plugin for the Pi coding agent that checks tool calls before they run: local rules confirm or block risky shell commands, and Jev answers four yes/no questions per call (destructive, unauthorised upload, off task, against a rule). It also redacts credentials in tool output and asks for verification. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · zszz3 · `TS` · `noul` · `choice` · call site [`src/judge.ts`](https://github.com/zszz3/Pi-Jev-Guide/blob/HEAD/src/judge.ts), read by a model 2026-11-01</sub>

- **[pi-heed](https://github.com/Nyarlathoteppppp/pi-heed)** — Runtime constraints for the pi coding agent: checks every side-effecting tool call against what you said, before it runs. Powered by TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · nyarlathoteppppp · `TS` · call site [`bench/jev-lab.ts`](https://github.com/Nyarlathoteppppp/pi-heed/blob/HEAD/bench/jev-lab.ts), read 2026-09-22</sub>

- **[pi-quiet-ask](https://github.com/HyunjunJeon/pi-quiet-ask)** — TypeSafe Jev as the pi coding agent's quiet decision layer <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · hyunjunjeon · `TS` · call site [`bench/src/jev_bench/providers/jev.py`](https://github.com/HyunjunJeon/pi-quiet-ask/blob/HEAD/bench/src/jev_bench/providers/jev.py), read 2026-09-22</sub>

- **[riff](https://github.com/scale-venture-partners/riff)** — A small, fast prose linter: ruff-style rule codes for writing, backed by TypeSafe's Jev model <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · scale-venture-partners · `Py` · call site [`src/riff/backend.py`](https://github.com/scale-venture-partners/riff/blob/HEAD/src/riff/backend.py), read by a model 2026-11-05</sub>

- **[RLCDAlignBench (Just Ask Jev)](https://github.com/sumleo/rlcdalignbench)** — Benchmark and paper code (arXiv 2609.29429) testing Jev as a zero-shot detector of AI alignment failures: 7,193 labelled model outputs across 44 benchmarks and ten failure types, from sycophancy and jailbreaks to reward hacking. Each sample goes to Jev in one request with a set of typed questions. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · sumleo · `Py` · `noul` · `choice` · `score` · call site [`code/run_jev.py`](https://github.com/sumleo/rlcdalignbench/blob/HEAD/code/run_jev.py), read by a model 2026-11-01</sub>

- **[Sedum (npm: sedum-cli)](https://github.com/sedum-dev/sedum)** — Plain-English browser end-to-end tests next to Playwright code. In goal mode a Jev Choice picks each next operation (click, type, done or blocked) and its target; authored steps use a Choice per sentence; each verify claim is two Nouls (holds, contradicted). Playwright acts; code applies thresholds.
  <sub>`Project` · ★10+ · sedum-dev · `TS` · `choice` · `noul` · call site [`packages/provider-typesafe/src/index.ts`](https://github.com/sedum-dev/sedum/blob/HEAD/packages/provider-typesafe/src/index.ts), read 2026-09-30 · ⚠ `unverified claims` `self-submitted`</sub>

- **[smartmoney-cub](https://github.com/myc0576/SmartMoney-Cub)** — Read-only trading journal and review harness: Jev typed judgments, agent integration, and a reproducible finance benchmark. No orders, no advice. <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · myc0576 · `Py` · call site [`src/smartmoney_cub_harness/jev/direct.py`](https://github.com/myc0576/SmartMoney-Cub/blob/HEAD/src/smartmoney_cub_harness/jev/direct.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[snifftest](https://github.com/DanRWilloughby/snifftest)** — A prose linter that sniffs out AI writing tells. Zero dependencies, countable rules plus one judgment model. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · danrwilloughby · `TS` · call site [`src/jev.ts`](https://github.com/DanRWilloughby/snifftest/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[solvi](https://github.com/solvi-ai/solvi)** — Python runtime with a System One API adapter: Jev, an LLM or a local checkpoint proposes typed answers; hard checks, rules and calibrated thresholds decide, abstain or escalate to a person, and every decision is a hash-chained replayable trace.
  <sub>`SDK` · ★10+ · mxkuzn · `Py` · `choice` · `noul` · call site [`src/solvi/core/deciders/systemone.py`](https://github.com/solvi-ai/solvi/blob/HEAD/src/solvi/core/deciders/systemone.py), read 2026-10-23 · ⚠ `self-submitted`</sub>

- **[st-jeved](https://github.com/mossyfield/ST-jeved)** — SillyTavern extension that measures each reply and instructs the narrator only when a rule matches. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · mossyfield · `JS` · call site [`src/classifier.js`](https://github.com/mossyfield/ST-jeved/blob/HEAD/src/classifier.js), read 2026-09-22</sub>

- **[stingray](https://github.com/nanako0129/stingray)** — Claude Code Stop hook that catches turns that stop half-done: Jev judges whether the turn did nothing, declared an action its tool calls do not back, promised to watch work that is not running, or answered in the wrong language, and the hook blocks the stop with a fixed nudge. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · nanako0129 · `sh` · `noul` · call site [`hooks/stingray.sh`](https://github.com/nanako0129/stingray/blob/HEAD/hooks/stingray.sh), read by a model 2026-11-04</sub>

- **[taste-lint](https://github.com/mblode/taste-lint)** — Catch AI slop before you ship. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · mblode · `TS` · call site [`src/map/jev.ts`](https://github.com/mblode/taste-lint/blob/HEAD/src/map/jev.ts), read 2026-09-22</sub>

- **[typed_evals](https://github.com/TrustifAI/typed_evals)** — Fast, typed, calibrated evaluations for LLM and agent outputs, powered by Jev — with simple, framework-agnostic Python APIs <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · trustifai · `Py` · call site [`typed_evals/backends/jev.py`](https://github.com/TrustifAI/typed_evals/blob/HEAD/typed_evals/backends/jev.py), read 2026-09-24</sub>

- **[vibecheck](https://github.com/RafalWilinski/vibecheck)** — Chrome extension: vibe-check your X posts with TypeSafe's Jev before you hit Post <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · rafalwilinski · `JS` · call site [`background.js`](https://github.com/RafalWilinski/vibecheck/blob/HEAD/background.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[When Jev Helps and Hurts](https://github.com/0xCavaliers/Jev_Workflow)** — Code for the paper "When Jev Helps and Hurts", which hands selected high-level decisions in OfficeQA Pro, ALFWorld and SpreadsheetBench agent workflows to Jev, such as picking the next action or checking a result, while the host LLM does the rest. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · 0xCavaliers · `Py` · `choice` · `noul` · call site [`skillopt/model/jev_client.py`](https://github.com/0xCavaliers/Jev_Workflow/blob/HEAD/skillopt/model/jev_client.py), read by a model 2026-12-11</sub>

- **[yoshi](https://github.com/compozy/yoshi)** — Context-pruning proxy for Claude Code and Codex: Jev judges which history is still needed, measured not claimed. POC here now, heading soon into https://github.com/compozy/compozy <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · compozy · `TS` · call site [`benchmarks/jev-calibrate.ts`](https://github.com/compozy/yoshi/blob/HEAD/benchmarks/jev-calibrate.ts), read 2026-09-22</sub>

- **[agent-gate-loop](https://github.com/Ripwords/agent-gate-loop)** — Reusable GitHub Action: agent fix loop gated by checks, an AI reviewer, and TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · ripwords · `TS` · call site [`src/jev.ts`](https://github.com/Ripwords/agent-gate-loop/blob/HEAD/src/jev.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[agent-handoff-gate](https://github.com/zsoXi/agent-handoff-gate)** — An experimental protocol for evidence-aware agent handoffs, bounded worker continuation, and TypeSafe/Jev-assisted review, with reproducible evaluation. <sub>(earlier upstream description)</sub>
  <sub>`Benchmark` · zsoxi · `Py` · call site [`tools/build_benchmark_prompts.py`](https://github.com/zsoXi/agent-handoff-gate/blob/HEAD/tools/build_benchmark_prompts.py), read 2026-09-22 · ⚠ `one commit` `archived`</sub>

- **[AiWrangler](https://github.com/kodr-pro/AiWrangler)** — Guardrails that judge a coding agent's plans and diffs against the project's own governing documents: deterministic checks run first, then Jev answers noul, choice and score questions on whether a change follows the protocol spec, review rules and recorded rulings. <sub>(written by a model)</sub>
  <sub>`Plugin` · kodr-pro · `TS` · `noul` · `choice` · `score` · call site [`src/jev/client.ts`](https://github.com/kodr-pro/AiWrangler/blob/HEAD/src/jev/client.ts), read by a model 2026-12-06</sub>

- **[android-jev](https://github.com/FZ2000/android-jev)** — MCP tool that controls an Android phone over adb: at each step it reads the screen and asks Jev which operation, target and app come next (choices), whether the goal is done, and whether the step is consequential and authorised (nouls), then checks the result before saying whether it worked. <sub>(written by a model)</sub>
  <sub>`Project` · FZ2000 · `Py` · `choice` · `noul` · call site [`src/phone_control/jev.py`](https://github.com/FZ2000/android-jev/blob/HEAD/src/phone_control/jev.py), read by a model 2026-11-24</sub>

- **[Antigravity + Jev Skills](https://github.com/ajackti/antigravity-jev-skills)** — Agent skills where external Antigravity workers implement and fix code, Jev triages the evidence with typed questions, and independent reviewers plus a read-only Codex review check the result. Includes runners for bounded engineering tasks and for quant and risk review. <sub>(written by a model)</sub>
  <sub>`Plugin` · ajackti · `Py` · `noul` · `choice` · `score` · call site [`jev-calibrated-decisions/scripts/jev.py`](https://github.com/ajackti/antigravity-jev-skills/blob/HEAD/jev-calibrated-decisions/scripts/jev.py), read by a model 2026-12-21 · ⚠ `no licence`</sub>

- **[assay-001](https://github.com/jourdanlabs/assay-001)** — ASSAY-001: independent, pre-registered verification of TypeSafe Jev's calibration and type-safety claims. Split verdict, published in full. <sub>(upstream description)</sub>
  <sub>`Project` · jourdanlabs · `Py` · call site [`harness/run.py`](https://github.com/jourdanlabs/assay-001/blob/HEAD/harness/run.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Astra + Jev](https://github.com/Oranquelui/astra-jev-harness)** — Agent skills and a harness for Codex Desktop, Codex CLI and Claude Code. Before the coding model writes code, it asks Jev one noul per candidate file (does the task need it?) and keeps only sure yeses, keeping everything when any answer is unsure; it also sorts test evidence and long logs. <sub>(written by a model)</sub>
  <sub>`Plugin` · Oranquelui · `Go` · `noul` · call site [`internal/harness/provider.go`](https://github.com/Oranquelui/astra-jev-harness/blob/HEAD/internal/harness/provider.go), read by a model 2026-11-17 · ⚠ `vendor numbers`</sub>

- **[Blackrose](https://github.com/Dino-Kupinic/blackrose)** — Decision layer for LLM apps, in Python and JavaScript: it asks a decision model typed questions about a model's input and output (yes/no, rubric levels, closed choices), applies your confidence thresholds in your own code, and returns allow, review or block with reasons. <sub>(written by a model)</sub>
  <sub>`SDK` · Dino-Kupinic · `Py` · `noul` · `score` · `choice` · call site [`packages/python/src/blackrose/providers/typesafe.py`](https://github.com/Dino-Kupinic/blackrose/blob/HEAD/packages/python/src/blackrose/providers/typesafe.py), read by a model 2026-11-28</sub>

- **[c9r plugins (browser-check, soft-lint)](https://github.com/c9r-dev/plugins)** — Claude Code and Codex plugins that use Jev as their classifier: browser-check runs a plain-English checklist in a real browser, asking which element each step means (choice) and whether each check holds (noul); soft-lint asks yes/no rules about the lines a diff adds. <sub>(written by a model)</sub>
  <sub>`Plugin` · c9r-dev · `TS` · `choice` · `noul` · call site [`shared/classifier.ts`](https://github.com/c9r-dev/plugins/blob/HEAD/shared/classifier.ts), read by a model 2026-11-13</sub>

- **[cairn-jev-lab](https://github.com/Cairn-ink/cairn-jev-lab)** — Test what your AI should remember. An experimental, source-aware memory admission evaluator powered by Jev, with editable cases and inspectable results. <sub>(upstream description)</sub>
  <sub>`Project` · cairn-ink · `JS` · call site [`src/jev.mjs`](https://github.com/Cairn-ink/cairn-jev-lab/blob/HEAD/src/jev.mjs), read 2026-09-22</sub>

- **[Can Jev's Box find AI-image hallucinations?](https://github.com/RINNECODER/jev-box-study)** — Field report and live app that use Jev's image input to check AI-generated images for hallucinations: choice and yes/no questions about the medium, layout and visible problems, and box questions that locate the spot. Seven pipeline versions with raw score JSON. <sub>(written by a model)</sub>
  <sub>`Case study` · RINNECODER · `JS` · `choice` · `noul` · call site [`app/api/check.js`](https://github.com/RINNECODER/jev-box-study/blob/HEAD/app/api/check.js), read by a model 2026-12-16</sub>

- **[check-risk](https://github.com/moezubair/check-risk)** — A CLI and GitHub Action that assesses code-change risk using deterministic rules and TypeSafe Jev, recommending checks and reviewers before merge. <sub>(upstream description)</sub>
  <sub>`Project` · moezubair · `TS` · call site [`src/jev.ts`](https://github.com/moezubair/check-risk/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[ClauJev](https://github.com/civalski/claujev)** — Claude Code plugin in which Jev checks Claude's work before the reply reaches you: scores and nouls compare the turn's real git diff with what Claude says it did and send it back when the work looks unfinished; Jev also scores each request to suggest an effort level and routes subagents. <sub>(written by a model)</sub>
  <sub>`Plugin` · civalski · `JS` · `choice` · `score` · `noul` · call site [`plugins/claujev/hooks/claujev.mjs`](https://github.com/civalski/claujev/blob/HEAD/plugins/claujev/hooks/claujev.mjs), read by a model 2026-11-10</sub>

- **[clear-head](https://github.com/VladyslavHontar/clear-head)** — Claude Code Stop hook that checks an AI assistant's claims against what it actually read this session, using TypeSafe's Jev as the judge <sub>(upstream description)</sub>
  <sub>`Plugin` · vladyslavhontar · `Py` · call site [`stop_verify.py`](https://github.com/VladyslavHontar/clear-head/blob/HEAD/stop_verify.py), read 2026-09-22</sub>

- **[Codex Decision](https://github.com/elhaus-tools/Codex-Decision)** — VS Code extension for Codex that asks a decision model, one noul per line, whether each line of a long tool output holds a finding the task needs, then shortens the output and links the original. Its MCP tools also score context candidates, classify test failures and check completion claims. <sub>(written by a model)</sub>
  <sub>`Plugin` · philippelhaus · `Rs` · `noul` · `score` · `choice` · call site [`rust/decision/src/provider.rs`](https://github.com/elhaus-tools/Codex-Decision/blob/HEAD/rust/decision/src/provider.rs), read by a model 2026-11-21</sub>

- **[Convoy](https://github.com/gokulnair2001/Convoy)** — Semantic end-to-end testing for iOS, Android and web: you describe each step in plain language, it dumps the live accessibility tree into an element table, asks Jev which control matches the intent and taps it, and checks the expected outcome the same way. <sub>(written by a model)</sub>
  <sub>`Project` · gokulnair2001 · `TS` · `choice` · `noul` · `score` · call site [`src/jev/client.ts`](https://github.com/gokulnair2001/Convoy/blob/HEAD/src/jev/client.ts), read by a model 2026-12-18</sub>

- **[Cribrix](https://github.com/david96182/cribrix)** — Precision-first RAG orchestrator that lets the pipeline say no: Jev routes each question, scores each retrieved chunk's relevance, asks whether it answers the question or carries injected instructions, and checks each claim of the draft answer before it is returned. <sub>(written by a model)</sub>
  <sub>`Project` · david96182 · `Py` · `choice` · `score` · `noul` · call site [`cribrix/clients/jev.py`](https://github.com/david96182/cribrix/blob/HEAD/cribrix/clients/jev.py), read by a model 2026-12-07 · ⚠ `vendor numbers`</sub>

- **[DataJevBench](https://github.com/datajuicer/DataJevBench)** — Benchmark of 500 data-workflow decisions in English and Chinese: which records to keep, which processing plan fits, how good an output is, whether evidence is enough and what to do next. It sends each task to a System One endpoint as one choice or score question and ranks the models. <sub>(written by a model)</sub>
  <sub>`Benchmark` · datajuicer · `Py` · `choice` · `score` · call site [`datajevbench/engines.py`](https://github.com/datajuicer/DataJevBench/blob/HEAD/datajevbench/engines.py), read by a model 2026-12-19</sub>

- **[DecisionOps](https://github.com/ellisgeeker/DecisionOps)** — Reliability toolkit for decision models such as Jev: before go-live it measures calibration and certifies a confidence threshold, and after go-live it routes each decision with that certificate, escalating the rest to an LLM or a person, samples an audit set, watches for drift and recertifies. <sub>(written by a model)</sub>
  <sub>`Project` · ellisgeeker · `Py` · call site [`src/decisionops/adapters/jev.py`](https://github.com/ellisgeeker/DecisionOps/blob/HEAD/src/decisionops/adapters/jev.py), read by a model 2026-12-29</sub>

- **[dinostomp](https://github.com/collapseindex/dinostomp)** — A verification layer for AI evaluations. Checks the instrument, not just the score: data, scorer, runs, numbers, claims, and itself. <sub>(upstream description)</sub>
  <sub>`Project` · collapseindex · `Py` · call site [`audits/xstest-refusal-guards/compare.py`](https://github.com/collapseindex/dinostomp/blob/HEAD/audits/xstest-refusal-guards/compare.py), read 2026-09-24</sub>

- **[dsh-fact-check](https://github.com/7starsseeker/dsh-fact-check)** — Fact-check skill for DeepSeek Harness whose optional Jev layer asks factual nouls, such as whether the evidence supports a claim, whether it is enough to stop searching, and whether a source is primary; Jev may only downgrade a claim's tier, never raise it. <sub>(written by a model)</sub>
  <sub>`Plugin` · 7starsseeker · `JS` · `noul` · call site [`tools/jev-verdict.mjs`](https://github.com/7starsseeker/dsh-fact-check/blob/HEAD/tools/jev-verdict.mjs), read by a model 2026-11-11</sub>

- **[dsh-jev-advisor](https://github.com/gordan-code/dsh-jev-advisor)** — DeepSeek Harness plugin that shows you, not the agent, a Jev second opinion: a recommended option with probabilities for the agent's multiple-choice questions, allow once or reject with a risk score for tool approvals, and readiness for plans. Nothing reaches the harness until you adopt it. <sub>(written by a model)</sub>
  <sub>`Plugin` · gordan-code · `JS` · `choice` · `noul` · `score` · call site [`src/index.js`](https://github.com/gordan-code/dsh-jev-advisor/blob/HEAD/src/index.js), read by a model 2026-11-18</sub>

- **[dsh-jev-verify](https://github.com/xienda/dsh-jev-verify)** — Jev (TypeSafe System One) decision tools + live verification benchmark for DeepSeek Harness: jev_decision (choice/score/noul) and jev_verify, honest by design. <sub>(earlier upstream description)</sub>
  <sub>`Benchmark` · xienda · `JS` · call site [`lib/index.js`](https://github.com/xienda/dsh-jev-verify/blob/HEAD/lib/index.js), read 2026-09-22</sub>

- **[evalr](https://github.com/alexnodeland/lattice/tree/main/packages/evalr)** — Python library for typed evaluation of agent systems: a decision evaluator turns each field of a Pydantic verdict type into a yes/no or choice question for Jev through pydantic-ai, and hands the input to a language-model judge when pydantic-ai hands off or a field's confidence is too low. <sub>(written by a model)</sub>
  <sub>`Project` · alexnodeland · `Py` · `noul` · `choice` · call site [`packages/evalr/src/evalr/decision/evaluators.py`](https://github.com/alexnodeland/lattice/blob/HEAD/packages/evalr/src/evalr/decision/evaluators.py), read by a model 2026-12-03</sub>

- **[Footwork](https://github.com/Tom-R-Main/Footwork)** — A verified browser agent: a cheap Jev guard (evidence-checked completions, a destructive gate) in front of any LLM browser driver, with Jev taking the mechanical steps in dual mode. Built on browser-use; every number pre-registered and measured. <sub>(earlier upstream description)</sub>
  <sub>`Project` · tom-r-main · `Py` · call site [`jevdual/evals/runner.py`](https://github.com/Tom-R-Main/Footwork/blob/HEAD/jevdual/evals/runner.py), read 2026-09-24</sub>

- **[Frontier Orchestration](https://github.com/bebecap/frontier-orchestration)** — Agent skill that routes high-stakes work across Claude, Codex and Gemini: a System One model picks the model for each task and gates the pick as act, escalate or reject with a review tier and effort level, and a model from another vendor reviews the result. <sub>(written by a model)</sub>
  <sub>`Plugin` · bebecap · `Py` · `choice` · `noul` · `score` · call site [`skills/frontier-orchestration/scripts/fo_config.py`](https://github.com/bebecap/frontier-orchestration/blob/HEAD/skills/frontier-orchestration/scripts/fo_config.py), read by a model 2026-12-13</sub>

- **[Gemini + Jev Bridge for Codex](https://github.com/helikirmi2/codex-gemini-jev-bridge)** — Local MCP server that lets Codex hand routine drafting and analysis to Gemini, then has Jev check the draft against each acceptance criterion with a pass, fail or insufficient-evidence choice before Codex reviews and applies it. <sub>(written by a model)</sub>
  <sub>`Integration` · helikirmi2 · `JS` · `choice` · call site [`core.mjs`](https://github.com/helikirmi2/codex-gemini-jev-bridge/blob/HEAD/core.mjs), read by a model 2026-12-19</sub>

- **[GraphPaper](https://github.com/AronAxe/GraphPaper)** — Local-first writing studio for nonfiction, fiction and scientific manuscripts that turns sources into a knowledge graph, an angle, an outline and a draft; optional Jev questions guide source selection, graph exploration, edit checks and research triage, shown with their distributions. <sub>(written by a model)</sub>
  <sub>`Project` · AronAxe · `Py` · `noul` · `score` · `choice` · call site [`graphpaper/jev_budget.py`](https://github.com/AronAxe/GraphPaper/blob/HEAD/graphpaper/jev_budget.py), read by a model 2026-11-29</sub>

- **[honest-jev](https://github.com/bitskc/honest-jev)** — Guard hooks and skills for coding agents: local rules block dangerous commands with no model call, and an optional self-hosted MCP toolbox asks Jev to judge commands, pick a model tier for a task and check whether claims of finished, tested work are backed by evidence. <sub>(written by a model)</sub>
  <sub>`Plugin` · bitskc · `JS` · `noul` · `choice` · `score` · call site [`server/src/kit/jev.mjs`](https://github.com/bitskc/honest-jev/blob/HEAD/server/src/kit/jev.mjs), read by a model 2026-12-07</sub>

- **[hookgate](https://github.com/Allan-Nava/hookgate)** — Claude Code and Codex CLI hooks: a PreToolUse gate asks Jev whether a shell command should be allowed, asked about or refused, and a Stop gate asks whether a claim of completion is backed by the work; confident answers act, unsure ones ask the human. <sub>(written by a model)</sub>
  <sub>`Plugin` · Allan-Nava · `JS` · `choice` · `noul` · call site [`bin/lib/jev.mjs`](https://github.com/Allan-Nava/hookgate/blob/HEAD/bin/lib/jev.mjs), read by a model 2026-12-30</sub>

- **[human-compiler](https://github.com/asfarsadewa/human-compiler)** — A compiler for human language. Paste text, get diagnostics. Measured by TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Project` · asfarsadewa · `TS` · call site [`src/worker/index.ts`](https://github.com/asfarsadewa/human-compiler/blob/HEAD/src/worker/index.ts), read 2026-09-22</sub>

- **[hunch](https://github.com/Kelbie/hunch)** — Semantic code review with Jev, plain-English rules and Agent Skills. <sub>(upstream description)</sub>
  <sub>`Project` · kelbie · `TS` · call site [`packages/core/src/jev.ts`](https://github.com/Kelbie/hunch/blob/HEAD/packages/core/src/jev.ts), read 2026-09-22</sub>

- **[IntentSQL](https://github.com/Amine-LG/IntentSQL)** — Turns an English question into read-only SQLite: code grounds values and builds the options, Jev picks among them (column, filter, grouping, sort, join) as bounded choices, and code turns the typed plan into deterministic parameterized SQL, with noul and choice checks on the reading. <sub>(written by a model)</sub>
  <sub>`Project` · Amine-LG · `Py` · `choice` · `noul` · call site [`intentsql/jev.py`](https://github.com/Amine-LG/IntentSQL/blob/HEAD/intentsql/jev.py), read by a model 2026-11-14</sub>

- **[jackalope](https://github.com/Jackalope-Dev/jackalope)** — A desktop workspace for coding agents, parallel Git worktrees, and code review. <sub>(earlier upstream description)</sub>
  <sub>`Project` · jackalope-dev · `Rs` · call site [`apps/desktop/src-tauri/src/commands/jev.rs`](https://github.com/Jackalope-Dev/jackalope/blob/HEAD/apps/desktop/src-tauri/src/commands/jev.rs), read 2026-09-22</sub>

- **[Jev AI Skill](https://github.com/King4s/Jev-AI-Skill)** — One skill plus an MCP server for Claude Code, Codex and Hermes. Its Gate tools ask Jev whether an event needs an agent at all, which review findings the evidence closes, which route to take (choice), whether work is done and whether to ask the owner (nouls). <sub>(written by a model)</sub>
  <sub>`Plugin` · King4s · `Py` · `choice` · `noul` · call site [`jev_mcp.py`](https://github.com/King4s/Jev-AI-Skill/blob/HEAD/jev_mcp.py), read by a model 2026-11-14</sub>

- **[Jev as an LLM Safety Guardrail](https://github.com/anrgusc/llm-safe-jev)** — Reproducibility repository for a paper on using Jev as an LLM safety guardrail: Jev scores prompts and responses as harmful with a yes/no question, and the study compares input filtering, selective output review and over-refusal across thresholds. <sub>(written by a model)</sub>
  <sub>`Case study` · anrgusc · `Py` · `noul` · call site [`src/jev_repro/protocol.py`](https://github.com/anrgusc/llm-safe-jev/blob/HEAD/src/jev_repro/protocol.py), read by a model 2026-12-21</sub>

- **[Jev Atlas](https://github.com/gorock007/jev-atlas)** — Independent field guide to Jev (build blueprints, a claims tracker, a read-only MCP server). Its author's agent-handoff helper asks Jev a dozen nouls to lint each task brief, a size score logged as a shadow routing verdict, and a choice for what each worker terminal is doing. <sub>(written by a model)</sub>
  <sub>`Project` · gorock007 · `sh` · `TS` · `noul` · `score` · `choice` · call site [`handoffs/bin/jev.sh`](https://github.com/gorock007/jev-atlas/blob/HEAD/handoffs/bin/jev.sh), read by a model 2026-12-31</sub>

- **[Jev by Example](https://github.com/ReallyArtificial/jev-by-example)** — Ten runnable JavaScript agent decisions, one file each: reconciling a new memory against a stored one, gating whether an HTTP 200 really satisfied the task, retry vs. reconcile after an uncertain write, scoring context against a budget, checking a handoff for dropped prohibitions.
  <sub>`Project` · Really Artificial · `JS` · `choice` · `score` · `noul` · call site [`src/client.mjs`](https://github.com/ReallyArtificial/jev-by-example/blob/HEAD/src/client.mjs), read 2026-09-22 · ⚠ `AI-written`</sub>

- **[Jev Eye](https://github.com/bismawy/pi-jev-eye)** — Supervisor for the Pi coding agent: regex rules block destructive commands and leaked secrets locally, and each diff of at least 10 lines goes to Jev as nouls on whether it holds a lazy stub or unfinished work and, on a reviewed turn, whether it fulfils the request. <sub>(written by a model)</sub>
  <sub>`Plugin` · bismawy · `TS` · `noul` · call site [`extensions/gate.ts`](https://github.com/bismawy/pi-jev-eye/blob/HEAD/extensions/gate.ts), read by a model 2026-11-25</sub>

- **[Jev for QA / SDET demos](https://github.com/gauravkhuraana/jev-qa-demos)** — Demo code for a video on Jev for testers, through Vercel AI Gateway and the AI SDK: it triages failed CI tests by root cause (choice), release impact (score) and whether a retry will pass (noul), and uses nouls to screen an agent's commands and to check that a RAG answer is grounded. <sub>(written by a model)</sub>
  <sub>`Tutorial` · gauravkhuraana · `TS` · `choice` · `score` · `noul` · call site [`src/lib/triage.ts`](https://github.com/gauravkhuraana/jev-qa-demos/blob/HEAD/src/lib/triage.ts), read by a model 2026-11-20 · ⚠ `no licence`</sub>

- **[Jev Foundry Judge](https://github.com/nguyennhianhtri/jev-foundry-judge)** — Jev as the judge for Azure AI Foundry agent evaluation: four drop-in evaluators (intent resolution, task adherence, tool call accuracy, groundedness) split each metric into small typed questions answered in one call per conversation. The same pattern runs a model router with one choice per prompt. <sub>(written by a model)</sub>
  <sub>`Project` · nguyennhianhtri · `Py` · `noul` · `score` · `choice` · call site [`src/jev_foundry_judge/jev_client.py`](https://github.com/nguyennhianhtri/jev-foundry-judge/blob/HEAD/src/jev_foundry_judge/jev_client.py), read by a model 2026-11-23</sub>

- **[Jev Gate (lymagics)](https://github.com/lymagics/jev-gate)** — CI check for code rules a linter cannot see, such as whether a class is named for what it is or an except block swallows an error: you write each rule as a yes/no question, and Jev answers it for the changed code. <sub>(written by a model)</sub>
  <sub>`Project` · lymagics · `Py` · `noul` · call site [`jev_gate/typesafe_connection.py`](https://github.com/lymagics/jev-gate/blob/HEAD/jev_gate/typesafe_connection.py), read by a model 2026-12-28</sub>

- **[Jev Humanize Writing](https://github.com/win4r/jev-humanize-writing)** — Agent writing skill plus a Python review tool for light editing of Chinese and English prose: the host agent writes revisions, and Jev diagnoses editorial problems, checks whether a revision lost a caveat or fact, and compares versions for clarity, while code protects key terms. <sub>(written by a model)</sub>
  <sub>`Plugin` · win4r · `Py` · `choice` · `noul` · `score` · call site [`scripts/jev_client.py`](https://github.com/win4r/jev-humanize-writing/blob/HEAD/scripts/jev_client.py), read by a model 2026-12-12</sub>

- **[Jev Linter Action](https://github.com/sable-inc/jev-linter-action)** — GitHub Action that reviews repository files with your own yes/no questions: Jev returns a probability for each, and the action passes only when every expected answer meets its configured threshold. <sub>(written by a model)</sub>
  <sub>`Integration` · sable-inc · `JS` · `noul` · call site [`src/lint.mjs`](https://github.com/sable-inc/jev-linter-action/blob/HEAD/src/lint.mjs), read by a model 2026-12-09</sub>

- **[Jev PR Quality](https://github.com/rawtreedb/jev-pr-quality)** — GitHub Action that reviews each pull request's diff with Jev across 19 software-quality dimensions: per dimension a noul on whether it applies, a score from 1 to 10 and a choice of its worst weakness; it comments on the PR and fails the check below your threshold. <sub>(written by a model)</sub>
  <sub>`Project` · rawtreedb · `JS` · `noul` · `score` · `choice` · call site [`scripts/jev-review/review.mjs`](https://github.com/rawtreedb/jev-pr-quality/blob/HEAD/scripts/jev-review/review.mjs), read by a model 2026-11-10</sub>

- **[Jev skills for Claude Code, Codex, Cursor and Grok](https://github.com/aitofy-dev/jev-awesome-skills)** — npm package of Jev skills for coding agents, built on one client: Jev decides whether to proceed, ask the user or stop, and the same judgment routes a skill, guards a command, verifies a claim, triages a record or reviews a diff. <sub>(written by a model)</sub>
  <sub>`Plugin` · aitofy-dev · `TS` · `choice` · `noul` · `score` · call site [`src/defaults.ts`](https://github.com/aitofy-dev/jev-awesome-skills/blob/HEAD/src/defaults.ts), read by a model 2026-12-12</sub>

- **[Jev Unpack](https://github.com/lucaminudel/jev-unpack-hook)** — Stop hook for Codex and Claude Code that sends each long agent message to Jev with two choices, how many asks and how many points it holds; when a message bundles several, the hook blocks the stop and has the agent present them one ask at a time with context. <sub>(written by a model)</sub>
  <sub>`Plugin` · lucaminudel · `Py` · `choice` · call site [`src/jev_unpack/interaction_protocol_review_with_jev.py`](https://github.com/lucaminudel/jev-unpack-hook/blob/HEAD/src/jev_unpack/interaction_protocol_review_with_jev.py), read by a model 2026-11-23</sub>

- **[jev-agent-skill](https://github.com/yuyang2230/jev-agent-skill)** — Free typed judgments for AI agents: offload classify/screen/score/verify to Jev (TypeSafe System One) via OpenCode Zen. Claude Code / ZCode skill. 给AI代理省token的免费决策分流技能 <sub>(upstream description)</sub>
  <sub>`Plugin` · yuyang2230 · `Py` · call site [`jev.py`](https://github.com/yuyang2230/jev-agent-skill/blob/HEAD/jev.py), read 2026-09-22</sub>

- **[jev-align](https://github.com/caiovicentino/jev-align)** — Calibrated alignment verifier for LLM responses and agent plans — powered by Jev <sub>(upstream description)</sub>
  <sub>`Project` · caiovicentino · `JS` · call site [`src/jev.mjs`](https://github.com/caiovicentino/jev-align/blob/HEAD/src/jev.mjs), read 2026-09-24</sub>

- **[jev-behavior-study](https://github.com/RINNECODER/jev-behavior-study)** — Independent Jev 1.13.0 behavior study: report, controlled prompt experiments, raw results, and offline verification. <sub>(upstream description)</sub>
  <sub>`Project` · rinnecoder · `Py` · call site [`behavior_study.py`](https://github.com/RINNECODER/jev-behavior-study/blob/HEAD/behavior_study.py), read 2026-09-22</sub>

- **[jev-bench](https://github.com/TheWayWithin/jev-bench)** — Does the cited source actually say it? A 42-claim benchmark: Jev (TypeSafe System One) against GPT-5.4, Claude Sonnet 5 and Gemini 3.1 Pro. <sub>(upstream description)</sub>
  <sub>`Benchmark` · thewaywithin · `Py` · call site [`run.py`](https://github.com/TheWayWithin/jev-bench/blob/HEAD/run.py), read 2026-09-24</sub>

- **[jev-browser (anandrajaram21)](https://github.com/anandrajaram21/jev-browser)** — Browser agent for reproducing bug reports: agent-browser clicks and types while Jev makes every decision, such as the next action and whether the bug was reproduced, and a text model through OpenRouter turns the report into a goal, start URL and checks. <sub>(written by a model)</sub>
  <sub>`Project` · anandrajaram21 · `TS` · `choice` · `noul` · `score` · call site [`src/cli.ts`](https://github.com/anandrajaram21/jev-browser/blob/HEAD/src/cli.ts), read by a model 2026-12-14 · ⚠ `no licence`</sub>

- **[jev-browser-pilot](https://github.com/aidil2105/jev-browser-pilot)** — A bounded decision layer for browser and desktop automation: a decision-only model picks one next step; the code owns perception, content, actuation and verification. <sub>(upstream description)</sub>
  <sub>`Project` · aidil2105 · `Py` · call site [`src/jev_pilot/providers/jev.py`](https://github.com/aidil2105/jev-browser-pilot/blob/HEAD/src/jev_pilot/providers/jev.py), read 2026-09-22</sub>

- **[jev-browser-qa](https://github.com/jonymusky/jev-browser-qa)** — Browser QA where Playwright drives and Jev judges: natural-language assertions ask Jev whether the page shows the expected result, self-healing locators ask which control matches a description, and goal-driven loops ask which control to click next. <sub>(written by a model)</sub>
  <sub>`Project` · jonymusky · `TS` · `noul` · `choice` · call site [`src/jev/client.ts`](https://github.com/jonymusky/jev-browser-qa/blob/HEAD/src/jev/client.ts), read by a model 2026-12-06</sub>

- **[jev-code-review-benchmark](https://github.com/gemanor/jev-code-review-benchmark)** — Comparing Jev, Gemini Flash, and Claude Fable on Python code review rules: cost, speed, accuracy, and consistency. Includes results, charts, and reproducible experiments. <sub>(upstream description)</sub>
  <sub>`Benchmark` · gemanor · `Py` · call site [`determinest/clients.py`](https://github.com/gemanor/jev-code-review-benchmark/blob/HEAD/determinest/clients.py), read 2026-09-24 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-codes](https://github.com/Kushwho/jev-codes)** — Audit your git diff against YAML coding-standards packs using TypeSafe's Jev model, from a CLI or your AI agent's command/skill. <sub>(upstream description)</sub>
  <sub>`Project` · kushwho · `TS` · call site [`src/scorer/jev.ts`](https://github.com/Kushwho/jev-codes/blob/HEAD/src/scorer/jev.ts), read 2026-09-24</sub>

- **[jev-cognitive-mcp](https://github.com/zhand333/jev-cognitive-mcp)** — Advisory MCP checks for coding agents: after regex rules screen commands and secrets, Jev answers nouls on whether a command is destructive, exfiltrates data or leaks a secret, picks a model tier for a task, reviews a claimed completion and reranks candidates; offline code weighs escalation. <sub>(written by a model)</sub>
  <sub>`Plugin` · zhand333 · `Py` · `noul` · `choice` · `score` · call site [`jev_kit/core.py`](https://github.com/zhand333/jev-cognitive-mcp/blob/HEAD/jev_kit/core.py), read by a model 2026-12-10 · ⚠ `marketing`</sub>

- **[jev-compare](https://github.com/sixdjango/jev-compare)** — npm package for AI image comparison with Jev: given a candidate and a reference image it returns a 1-10 similarity score, the differing regions as boxes in both images, and each difference's type, element and a fix suggestion in English or Chinese. <sub>(written by a model)</sub>
  <sub>`SDK` · sixdjango · `TS` · `score` · `choice` · `noul` · call site [`src/compare.ts`](https://github.com/sixdjango/jev-compare/blob/HEAD/src/compare.ts), read by a model 2026-12-14</sub>

- **[jev-debtgate](https://github.com/smlayero/jev-debtgate)** — Jev-powered technical debt gate for coding agents and CI. Bring your own TypeSafe API key. <sub>(upstream description)</sub>
  <sub>`Project` · smlayero · `TS` · call site [`src/jev.ts`](https://github.com/smlayero/jev-debtgate/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[jev-decisions](https://github.com/bojansandhaus/jev-decisions-hermes)** — Jev Decisions Plugin for Hermes (and other AI Agents): tool risk reviews, human approval recommendations, evidence checks, and a local decision journal.
  <sub>`Plugin` · bojansandhaus · `Py` · call site [`jev_client.py`](https://github.com/bojansandhaus/jev-decisions-hermes/blob/HEAD/jev_client.py), read 2026-09-22</sub>

- **[jev-demos](https://github.com/mani-aiml/jev-demos)** — Demos behind the author's videos: in the cited one Jev decides, with a noul per candidate lookup, which records a support agent fetches, and Claude then writes the answer once; others grade 500 AI-written answers against Laya and test prompt injection on Jev as a review gate. <sub>(written by a model)</sub>
  <sub>`Tutorial` · mani-aiml · `Py` · `noul` · call site [`jev-fetches-claude-writes/agent_jev_first.py`](https://github.com/mani-aiml/jev-demos/blob/HEAD/jev-fetches-claude-writes/agent_jev_first.py), read by a model 2026-11-08</sub>

- **[jev-demos](https://github.com/DataGobes/jev-demos)** — Five demos: a Cringe-o-Meter that scores a LinkedIn draft with eight parallel judgments, semsql (jev_noul, jev_choice and jev_score as DuckDB SQL functions), VISUALIZE (Jev picks which chart answers the question), dbt tests written as English sentences, and the same on Databricks. <sub>(written by a model)</sub>
  <sub>`Project` · DataGobes · `Py` · `noul` · `choice` · `score` · call site [`02-semsql/src/semsql/backend.py`](https://github.com/DataGobes/jev-demos/blob/HEAD/02-semsql/src/semsql/backend.py), read by a model 2026-11-14</sub>

- **[jev-dev-harness](https://github.com/jev-merge-queue-lab/jev-dev-harness)** — Developer harness that puts Jev into coding-agent workflows: its tool guard asks which category a shell command falls in, whether it needs human confirmation and how destructive it is, and other modules rank context and review patches. <sub>(written by a model)</sub>
  <sub>`Plugin` · celolopes · `TS` · `choice` · `noul` · `score` · call site [`src/tool-guard/evaluator.ts`](https://github.com/jev-merge-queue-lab/jev-dev-harness/blob/HEAD/src/tool-guard/evaluator.ts), read by a model 2026-12-06</sub>

- **[jev-enhanced-plugin](https://github.com/JiaWeiXie/decision-enhanced-plugin)** — Agent plugin for Codex, Claude Code and Oh My Pi with seven skills, each an existing skill such as code review or a humanizer plus one typed judgment from Jev. The judgment is advisory: it never approves a change or removes a finding. <sub>(written by a model)</sub>
  <sub>`Plugin` · JiaWeiXie · `JS` · `noul` · `choice` · `score` · call site [`src/jev.mjs`](https://github.com/JiaWeiXie/decision-enhanced-plugin/blob/HEAD/src/jev.mjs), read by a model 2026-12-14</sub>

- **[jev-enterprise-decision-fabric](https://github.com/ghubnab99/jev-enterprise-decision-fabric)** — Architecture for running many semantic decisions through one validated path, with a labelled 111-case benchmark comparing TypeSafe Jev against a Claude baseline, and a dashboard for inspecting any single decision. Experimental, not production. <sub>(upstream description)</sub>
  <sub>`Benchmark` · ghubnab99 · `C#` · call site [`src/DecisionFabric.TypeSafe/TypeSafeClientOptions.cs`](https://github.com/ghubnab99/jev-enterprise-decision-fabric/blob/HEAD/src/DecisionFabric.TypeSafe/TypeSafeClientOptions.cs), read 2026-09-22</sub>

- **[jev-exploration](https://github.com/SamuelSacco/jev-exploration)** — Jev (TypeSafe) exploratory thread: claim audit, live demos, and runnable code <sub>(upstream description)</sub>
  <sub>`Benchmark` · samuelsacco · `Py` · call site [`jevlab/client.py`](https://github.com/SamuelSacco/jev-exploration/blob/HEAD/jevlab/client.py), read 2026-09-22</sub>

- **[jev-for-engineers](https://github.com/Foadsf/jev-for-engineers)** — Eight minimal working examples of TypeSafe's Jev (a System One model) applied to mechanical and electrical engineering: CAD/CAE/CAM routing, FEM result triage, DFM screening, BOM alignment, hallucination-proof extraction. Zero dependencies. <sub>(upstream description)</sub>
  <sub>`Project` · foadsf · `Py` · call site [`jev.py`](https://github.com/Foadsf/jev-for-engineers/blob/HEAD/jev.py), read 2026-09-22</sub>

- **[jev-gates](https://github.com/rashedInt32/jev-gates)** — Six calibrated gates for Claude Code, judged by TypeSafe Jev: rules, scope, intent, done, claims, and commit honesty. Each one escalates, none ever approves. <sub>(upstream description)</sub>
  <sub>`Plugin` · rashedint32 · `JS` · call site [`lib/jev.mjs`](https://github.com/rashedInt32/jev-gates/blob/HEAD/lib/jev.mjs), read 2026-09-22</sub>

- **[jev-guard](https://github.com/muratcakmak/jev-guard)** — Probability-scored guardrails for Claude Code: deny rule-breaking edits and unasked-for deploys, route your docs into each prompt, and check the final answer against the turn's own evidence. <sub>(upstream description)</sub>
  <sub>`Plugin` · muratcakmak · `TS` · call site [`scripts/jev-lint.ts`](https://github.com/muratcakmak/jev-guard/blob/HEAD/scripts/jev-lint.ts), read 2026-09-24 · ⚠ `one commit`</sub>

- **[jev-guardrails](https://github.com/deepansh-saxena/jev-guardrails)** — Mock carrier support agent whose guardrails are built twice on the same 25 rules and thresholds, an LLM judge and Jev, then measured on 51 labelled cases. Jev answers in one request a noul per rule, choices of scope and desk, and allow, confirm or block for each tool call. <sub>(written by a model)</sub>
  <sub>`Benchmark` · deepansh-saxena · `Py` · `noul` · `choice` · call site [`tlife_agent/guardrails/backends/jev_backend.py`](https://github.com/deepansh-saxena/jev-guardrails/blob/HEAD/tlife_agent/guardrails/backends/jev_backend.py), read by a model 2026-11-19 · ⚠ `no licence`</sub>

- **[jev-ios-bridge](https://github.com/hugues-vnsgn/jev-ios-bridge)** — Claude Code plugin and MCP server that runs scripted checks of iOS and Android apps: at each checkpoint it sends Jev the screen's text and asks one noul per claim, such as "The order total reads $5", so a saved script reruns without Claude in the loop. <sub>(written by a model)</sub>
  <sub>`Plugin` · hugues-vnsgn · `TS` · `noul` · call site [`src/scripted/jev.ts`](https://github.com/hugues-vnsgn/jev-ios-bridge/blob/HEAD/src/scripted/jev.ts), read by a model 2026-11-16 · ⚠ `vendor numbers`</sub>

- **[jev-judge](https://github.com/00200200/jev-judge)** — Test runner for recorded LLM outputs: you write assertions about each output in YAML, jev-judge asks Jev to judge them, and the results export for local development or CI. An offline mock lets you try the workflow without a key. <sub>(written by a model)</sub>
  <sub>`Project` · 00200200 · `Py` · call site [`jev_judge/client.py`](https://github.com/00200200/jev-judge/blob/HEAD/jev_judge/client.py), read by a model 2026-12-14</sub>

- **[jev-labs](https://github.com/copyleftdev/jev-labs)** — Never confidently wrong: a TLA+-verified consensus kernel around TypeSafe's Jev, run through 1,680 chaos-tested pharmacy decisions with zero wrong verdicts. Film, code, and every captured call. <sub>(upstream description)</sub>
  <sub>`Project` · copyleftdev · `Py` · call site [`consensus/rust/consensus-kernel/src/jev.rs`](https://github.com/copyleftdev/jev-labs/blob/HEAD/consensus/rust/consensus-kernel/src/jev.rs), read 2026-09-22</sub>

- **[jev-lm](https://github.com/y0usaf/jev-lm)** — A word-level language model whose output layer is Jev: n-gram drafter, Noul chunk verification, bits-per-token eval <sub>(upstream description)</sub>
  <sub>`Project` · y0usaf · `TS` · call site [`python/jev_lm/api.py`](https://github.com/y0usaf/jev-lm/blob/HEAD/python/jev_lm/api.py), read 2026-09-22</sub>

- **[jev-max](https://github.com/saloni-garg/jev-max)** — Browser agent where one Jev request per step picks the operation (choice) and, in the same call, the target element for each possible operation from a table that reaches into shadow roots and iframes. A separate Jev noul checks that the goal is met before the agent stops. <sub>(written by a model)</sub>
  <sub>`Project` · saloni-garg · `Py` · `choice` · `noul` · call site [`jev_max/model.py`](https://github.com/saloni-garg/jev-max/blob/HEAD/jev_max/model.py), read by a model 2026-11-20</sub>

- **[jev-no-bullshit](https://github.com/greghavens/jev-no-bullshit)** — Hook for Claude Code, Codex and other coding assistants that checks each final summary against what the assistant actually did, asking Jev yes/no questions about unverified claims, weasel words and paltering, and sends the assistant back to say plainly what it did when one holds. <sub>(written by a model)</sub>
  <sub>`Plugin` · greghavens · `Py` · `noul` · call site [`jev-no-bullshit`](https://github.com/greghavens/jev-no-bullshit/blob/HEAD/jev-no-bullshit), read by a model 2026-12-25</sub>

- **[jev-oas-sentinel](https://github.com/ShuhanSun/jev-oas-sentinel)** — Catch breaking API behavior hidden in OpenAPI prose with deterministic checks and TypeSafe JEV System One semantic review. <sub>(upstream description)</sub>
  <sub>`Project` · shuhansun · `Py` · call site [`src/jev_oas_sentinel/jev.py`](https://github.com/ShuhanSun/jev-oas-sentinel/blob/HEAD/src/jev_oas_sentinel/jev.py), read 2026-09-22</sub>

- **[jev-pr-judge](https://github.com/juanegido/jev-pr-judge)** — Typed verdicts on pull requests with TypeSafe System One (Jev): one parallel call, policy in code, usable as a GitHub Action <sub>(upstream description)</sub>
  <sub>`Project` · juanegido · `TS` · call site [`dist/action/index.js`](https://github.com/juanegido/jev-pr-judge/blob/HEAD/dist/action/index.js), read 2026-09-24</sub>

- **[jev-preflight](https://github.com/muse0509/jev-preflight)** — A bounded Jev risk check for Claude Code: eight risk axes, one request, one optional reinspection. <sub>(upstream description)</sub>
  <sub>`Plugin` · muse0509 · `Go` · call site [`internal/jev/client.go`](https://github.com/muse0509/jev-preflight/blob/HEAD/internal/jev/client.go), read 2026-09-22</sub>

- **[jev-reasoning-navigator](https://github.com/AndreuVM/praxeon)** — JEV Reasoning Navigator: Cognitive supervision, loop prevention, and anti-hallucination engine for autonomous LLM agents using TypeSafe AI
  <sub>`Project` · andreuvm · `Py` · call site [`praxeon/core/typesafe_client.py`](https://github.com/AndreuVM/praxeon/blob/HEAD/praxeon/core/typesafe_client.py), read 2026-09-24</sub>

- **[jev-resume-analyzer](https://github.com/awun8191/jev-resume-analyzer)** — CV diagnostics and job alignment with TypeSafe Jev, React and FastAPI <sub>(earlier upstream description)</sub>
  <sub>`Project` · awun8191 · `Py` · call site [`backend/app/gateways/typesafe.py`](https://github.com/awun8191/jev-resume-analyzer/blob/HEAD/backend/app/gateways/typesafe.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-review](https://github.com/thiago-ss/jev-review)** — Autonomous Jev pull-request review with typed decisions, calibrated approval gates, and trusted-owner escalation <sub>(upstream description)</sub>
  <sub>`Project` · thiago-ss · `Py` · call site [`jev_review/provider.py`](https://github.com/thiago-ss/jev-review/blob/HEAD/jev_review/provider.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-review (cntryl)](https://github.com/cntryl/jev-review)** — Local CLI that runs typed Jev reviews of code, bug hunts, optimisations, documents and GitHub issues: for each mode it asks Jev fixed yes/no, choice and score questions, such as test strength or failure atomicity, and batches backlog triage into P0 to P3 with labels. <sub>(written by a model)</sub>
  <sub>`Project` · cntryl · `TS` · `noul` · `choice` · `score` · call site [`src/jev.ts`](https://github.com/cntryl/jev-review/blob/HEAD/src/jev.ts), read by a model 2026-12-16</sub>

- **[jev-review-action](https://github.com/fatwang2/jev-review-action)** — Configurable GitHub submission review and PR classification with TypeSafe Jev. No text-generation model. <sub>(upstream description)</sub>
  <sub>`Project` · fatwang2 · `JS` · call site [`src/jev.mjs`](https://github.com/fatwang2/jev-review-action/blob/HEAD/src/jev.mjs), read 2026-09-22</sub>

- **[jev-rust-review](https://github.com/kindintelligence/jev-rust-review)** — Rust-aware code review for Claude Code and coding agents, powered by TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · kindintelligence · `Rs` · call site [`src/jev.rs`](https://github.com/kindintelligence/jev-rust-review/blob/HEAD/src/jev.rs), read 2026-09-22</sub>

- **[jev-shadcn-lint-eval](https://github.com/blas0/jev-shadcn-lint-eval)** — A small second eval for shadcn-ui/lint that uses TypeSafe's Jev to judge the linter's own output. <sub>(upstream description)</sub>
  <sub>`Project` · blas0 · `JS` · call site [`run-rule-cases.mjs`](https://github.com/blas0/jev-shadcn-lint-eval/blob/HEAD/run-rule-cases.mjs), read 2026-09-22</sub>

- **[jev-suite](https://github.com/klauswg/jev-suite)** — Four decision-quality tools on Jev (TypeSafe System One): Jev answers structured questions, deterministic code keeps the final say. <sub>(upstream description)</sub>
  <sub>`Project` · klauswg · `Java` · call site [`jev-fidelity/src/main/java/com/jevsuite/fidelity/eval/EvalRunner.java`](https://github.com/klauswg/jev-suite/blob/HEAD/jev-fidelity/src/main/java/com/jevsuite/fidelity/eval/EvalRunner.java), read 2026-09-24</sub>

- **[jev-test](https://github.com/mity-prodgen/jev-test)** — Test harness behind three write-ups on Jev: an audit of whether its confidence means anything, Jev as a judge of whether a claim is supported by a source passage against an LLM judge, and Jev in RAG as a reranker, including whether a chunk's own text can change its rank. <sub>(written by a model)</sub>
  <sub>`Benchmark` · mity-prodgen · `Py` · `choice` · `score` · `noul` · call site [`jev_harness/client.py`](https://github.com/mity-prodgen/jev-test/blob/HEAD/jev_harness/client.py), read by a model 2026-11-11</sub>

- **[jev-the-janitor](https://github.com/kylehovance-ai/jev-the-janitor)** — A janitor for markdown vaults powered by TypeSafe Jev: Jev votes on each note, your code files it, you review the low-confidence pile.
  <sub>`Project` · kylehovance-ai · `Py` · call site [`janitor/client.py`](https://github.com/kylehovance-ai/jev-the-janitor/blob/HEAD/janitor/client.py), read 2026-09-22</sub>

- **[jev-toolkit](https://github.com/jbt95/jev-toolkit)** — Small stdio MCP server with three Jev tools: typesafe_ask for structured judgments, typesafe_rank to order supplied candidates by relevance, and typesafe_verify to check claims against supplied evidence, each sent as noul, choice or score questions and logged locally. <sub>(written by a model)</sub>
  <sub>`Plugin` · jbt95 · `TS` · `noul` · `choice` · `score` · call site [`src/core/sdk-client.ts`](https://github.com/jbt95/jev-toolkit/blob/HEAD/src/core/sdk-client.ts), read by a model 2026-12-06</sub>

- **[jev-toolkit (Wrenik)](https://github.com/Wrenik/jev-toolkit)** — Learning project that puts Jev beside a generative LLM: the LLM writes, Jev answers yes/no, pick-one and rating questions about it with probabilities, and code acts on them, with a Claude Code mod that asks Jev which model a task needs. <sub>(written by a model)</sub>
  <sub>`Project` · Wrenik · `Py` · `noul` · `choice` · `score` · call site [`src/jev_core/jev.py`](https://github.com/Wrenik/jev-toolkit/blob/HEAD/src/jev_core/jev.py), read by a model 2026-12-08 · ⚠ `archived`</sub>

- **[jev-verify](https://github.com/StillOSdev/jev-verify)** — Check whether a published Jev output was actually produced by Jev. Implements the Yurin confidence identity; flags published fixtures that violate it. <sub>(upstream description)</sub>
  <sub>`Project` · stillmarcus24 · `JS` · call site [`scripts/live_confirm.cjs`](https://github.com/StillOSdev/jev-verify/blob/HEAD/scripts/live_confirm.cjs), read 2026-09-24</sub>

- **[jevarena](https://github.com/chenmingtang830/jevarena)** — Open-source BYOK arena for Jev and other AI judges. Find failures, compare quality, cost, and latency. <sub>(upstream description)</sub>
  <sub>`Benchmark` · chenmingtang830 · `TS` · call site [`jevjudge/providers.py`](https://github.com/chenmingtang830/jevarena/blob/HEAD/jevjudge/providers.py), read 2026-09-24</sub>

- **[jevcheck](https://github.com/sathariels/jevcheck)** — Regression tests for Jev model upgrades: a contract pins the baseline model, fixtures and expected answers, and jevcheck runs a candidate model against it, reporting answer flips and confidence drops with exact diffs and failing on a breaking change. Recorded answers replay in CI without a key. <sub>(written by a model)</sub>
  <sub>`Project` · sathariels · `Py` · `choice` · `noul` · `score` · call site [`src/jevcheck/client.py`](https://github.com/sathariels/jevcheck/blob/HEAD/src/jevcheck/client.py), read by a model 2026-11-22</sub>

- **[Jevest](https://github.com/t7ncke/Jevest)** — GitHub Action for pull request review: a claude -p agent finds issues and a verifier tries to refute them, while Jev triages the pull request, decides whether each finding is published or turned into a question for the author, and picks its labels. <sub>(written by a model)</sub>
  <sub>`Project` · t7ncke · `TS` · `choice` · `noul` · `score` · call site [`src/adapters/typesafe-decision-adapter.ts`](https://github.com/t7ncke/Jevest/blob/HEAD/src/adapters/typesafe-decision-adapter.ts), read by a model 2026-11-14 · ⚠ `3rd-party key` `vendor numbers`</sub>

- **[JevGAG · DDAG](https://github.com/j1s4nn/JevGAG)** — Research on adaptive temporal granularity for causal video generation: Jev serves as an off-device oracle that signals when a generator needs fine per-frame compute, and in the cited critic experiment it answers nouls on sampled frames, a visible discontinuity and physical plausibility. <sub>(written by a model)</sub>
  <sub>`Project` · j1s4nn · `Py` · `noul` · call site [`ddag/experiments/10_jev_critic/jcd.py`](https://github.com/j1s4nn/JevGAG/blob/HEAD/ddag/experiments/10_jev_critic/jcd.py), read by a model 2026-11-25 · ⚠ `vendor numbers`</sub>

- **[jevgate](https://github.com/Tech-Byte-Frontier/jevgate)** — Code-review gate for CI and coding agents: asks TypeSafe Jev small typed questions about functions, files, tests and docs, and reports findings with locations and probabilities <sub>(upstream description)</sub>
  <sub>`Project` · tech-byte-frontier · `Rs` · call site [`src/provider.rs`](https://github.com/Tech-Byte-Frontier/jevgate/blob/HEAD/src/provider.rs), read 2026-09-24</sub>

- **[jevguard](https://github.com/Jhonnyr97/JevGuard)** — Claude Code + Codex CLI plugin that verifies the agent follows project rules through a System One (Jev) model <sub>(upstream description)</sub>
  <sub>`Plugin` · jhonnyr97 · `TS` · call site [`dist/bin/jevguard-hook.js`](https://github.com/Jhonnyr97/JevGuard/blob/HEAD/dist/bin/jevguard-hook.js), read 2026-09-22 · ⚠ `one commit`</sub>

- **[JevGuard MCP](https://github.com/seb4ez/jevguard-mcp)** — Zero-dependency MCP server that gives agents decision tools backed by Jev by default: it asks whether a shell command is safe to run on its own, needs a person's approval or must be denied, checks code patches, and evaluates your own questions with a decision cache and calibration. <sub>(written by a model)</sub>
  <sub>`Integration` · seb4ez · `Py` · call site [`jevguard_mcp/tools.py`](https://github.com/seb4ez/jevguard-mcp/blob/HEAD/jevguard_mcp/tools.py), read by a model 2026-12-26</sub>

- **[jevibe-check](https://github.com/sriganesh/jevibe-check)** — A live tone labeler for Bluesky posts and drafts, using TypeSafe's Jev API. <sub>(upstream description)</sub>
  <sub>`Project` · sriganesh · `JS` · call site [`extension/background.js`](https://github.com/sriganesh/jevibe-check/blob/HEAD/extension/background.js), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jevkit](https://github.com/ariel-frischer/jevkit)** — Fast Rust CLI for TypeSafe Jev: typed decisions, offline linting before you pay <sub>(upstream description)</sub>
  <sub>`Project` · ariel-frischer · `Rs` · call site [`src/auth.rs`](https://github.com/ariel-frischer/jevkit/blob/HEAD/src/auth.rs), read 2026-09-22</sub>

- **[jevkit](https://github.com/bragamat/jevkit)** — Command line toolkit that puts Jev in a coding agent's toolbox: find ranks a file's lines for a question, check tests whether the source backs a claim, triage asks the same questions about many items, and decide, yesno and score return a verdict (act, confirm or rephrase) tuned to the risk. <sub>(written by a model)</sub>
  <sub>`Project` · bragamat · `Go` · `choice` · `noul` · `score` · call site [`internal/typesafe/client.go`](https://github.com/bragamat/jevkit/blob/HEAD/internal/typesafe/client.go), read by a model 2026-11-18 · ⚠ `measured, not adopted`</sub>

- **[jevmate](https://github.com/GastonGelhorn/jevmate)** — CLI, MCP server and Claude Code and Codex plugin that lets Jev make a coding agent's repeated judgment calls first: it ranks files, tests and diff hunks, and its hooks ask whether a command is destructive or fetched content holds instructions for an AI, leaving the uncertain band to the agent. <sub>(written by a model)</sub>
  <sub>`Plugin` · GastonGelhorn · `Py` · `noul` · `score` · call site [`jev/hooks.py`](https://github.com/GastonGelhorn/jevmate/blob/HEAD/jev/hooks.py), read by a model 2026-12-02 · ⚠ `vendor numbers`</sub>

- **[jevmcp](https://github.com/eaisdevelopment/jevmcp)** — Plugin for Claude Code and Codex that uses Jev as routine tooling across the software lifecycle: it checks code against its specs and rules, checks doc claims and triages CI failures, screening every item in seconds so the agent spends its own effort only on what Jev flags. <sub>(written by a model)</sub>
  <sub>`Plugin` · eaisdevelopment · `Py` · `choice` · `score` · `noul` · call site [`plugins/jevmcp/scripts/spec_drift.py`](https://github.com/eaisdevelopment/jevmcp/blob/HEAD/plugins/jevmcp/scripts/spec_drift.py), read by a model 2026-12-29</sub>

- **[JevRAG](https://github.com/ajanm007/jevrag)** — Python library that turns five RAG judgement calls into nouls Jev answers: whether the evidence so far is enough to stop retrieving, where to split a chunk, which passages earn a context slot, whether an answer stays grounded, and whether a cached answer is safe to reuse. <sub>(written by a model)</sub>
  <sub>`Project` · ajanm007 · `Py` · `noul` · call site [`jevrag/decision.py`](https://github.com/ajanm007/jevrag/blob/HEAD/jevrag/decision.py), read by a model 2026-11-10</sub>

- **[Jevris](https://github.com/CryptVenture/Jevris)** — Local decision control plane beside Claude Code, Codex, Kilo, OpenCode or Antigravity: rules, budgets, permissions and verification stay in its own code, and Jev is asked only bounded questions, such as picking one of a set, scoring something or saying none of the above. <sub>(written by a model)</sub>
  <sub>`Plugin` · CryptVenture · `TS` · `choice` · `score` · `noul` · call site [`packages/provider-typesafe/src/native-transport.ts`](https://github.com/CryptVenture/Jevris/blob/HEAD/packages/provider-typesafe/src/native-transport.ts), read by a model 2026-12-23</sub>

- **[jevsume](https://github.com/unownone/jevsume)** — ATS-friendly resume review powered by Jev (TypeSafe System One). The frontend extracts resume text the way a parser would, then a Cloudflare Worker runs typed JEV questions and composes a JevScore. <sub>(upstream description)</sub>
  <sub>`Project` · unownone · `TS` · call site [`packages/jev/http.ts`](https://github.com/unownone/jevsume/blob/HEAD/packages/jev/http.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[JevTest](https://github.com/CorieW/JevTest)** — Bounded exploratory browser testing with Jev, deterministic assertions, and replayable evidence. <sub>(upstream description)</sub>
  <sub>`Project` · coriew · `TS` · call site [`src/jev.ts`](https://github.com/CorieW/JevTest/blob/HEAD/src/jev.ts), read 2026-09-24 · ⚠ `one commit` `no licence`</sub>

- **[jevtest](https://github.com/realZachi/jevtest)** — Semantic test matchers for Vitest and Jest, powered by TypeSafe's Jev model. Write expectations in plain English, get calibrated probabilities back. <sub>(upstream description)</sub>
  <sub>`SDK` · realzachi · `TS` · call site [`packages/jevtest/src/types.ts`](https://github.com/realZachi/jevtest/blob/HEAD/packages/jevtest/src/types.ts), read 2026-09-24</sub>

- **[jevvium](https://github.com/AndresCarreonDiaz/jevvium)** — Turns a plain-language test plan into an Appium test: at each step Jev picks the next tap, keystroke or scroll from the screen's controls and what to type into each field, and judges whether the goal is reached, and the explored path becomes a test. <sub>(written by a model)</sub>
  <sub>`Project` · AndresCarreonDiaz · `TS` · `choice` · `noul` · call site [`src/providers/jev.ts`](https://github.com/AndresCarreonDiaz/jevvium/blob/HEAD/src/providers/jev.ts), read by a model 2026-12-08 · ⚠ `vendor numbers`</sub>

- **[jod](https://github.com/mateonunez/jod)** — Semantic schemas over TypeSafe's Jev — validate the state locally, then project typed answers. <sub>(upstream description)</sub>
  <sub>`Project` · mateonunez · `TS` · call site [`e2e/support.ts`](https://github.com/mateonunez/jod/blob/HEAD/e2e/support.ts), read 2026-09-22</sub>

- **[Juger vite, bloquer juste](https://github.com/lorenzorama/juger-vite-bloquer-juste)** — Talk demo (IndabaX Madagascar 2026) of a mail agent under prompt injection: Jev nouls quarantine incoming mail that addresses an AI and block drafts that leave the user's request or leak a secret; a shadow configuration only observes, and a Jev score grades each run against a golden set. <sub>(written by a model)</sub>
  <sub>`Project` · lorenzorama · `Py` · `noul` · call site [`backend/app/guard.py`](https://github.com/lorenzorama/juger-vite-bloquer-juste/blob/HEAD/backend/app/guard.py), read by a model 2026-11-24</sub>

- **[kblam](https://github.com/hungryboygeorge/kblam)** — Not Jev: a flat-file knowledge base that stops LLM agents from storing findings that duplicate or override others. Each new finding is compared with the most similar ones in Jev's request shape, a relation choice and a revision noul, sent by default to Liquid's decision model on OpenRouter. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · hungryboygeorge · `Py` · `choice` · `noul` · cited file [`src/kblam/decider.py`](https://github.com/hungryboygeorge/kblam/blob/HEAD/src/kblam/decider.py), read by a model 2026-12-31 · ⚠ `not Jev itself`</sub>

- **[Leash](https://github.com/CMaintz/leash)** — Judges every turn of a coding agent against the project's un-lintable rules from CLAUDE.md or AGENTS.md: Jev answers whether each rule was broken, and Leash tells the agent exactly which rule it broke so it fixes it before moving on, with deterministic checks first and a ratchet. <sub>(written by a model)</sub>
  <sub>`Plugin` · CMaintz · `TS` · `choice` · `score` · `noul` · call site [`src/provider.ts`](https://github.com/CMaintz/leash/blob/HEAD/src/provider.ts), read by a model 2026-12-27</sub>

- **[LGTM](https://github.com/Temikus/lgtm)** — CLI and GitHub Action that scores pull requests with Jev: it asks typed questions about a PR, such as whether the diff matches its description, stays in scope, is free of malice and security mistakes, and is tested, and turns the answers into a verdict without writing comments or merging. <sub>(written by a model)</sub>
  <sub>`Integration` · Temikus · `Go` · `noul` · `score` · `choice` · call site [`internal/jev/client.go`](https://github.com/Temikus/lgtm/blob/HEAD/internal/jev/client.go), read by a model 2026-12-12</sub>

- **[limpet](https://github.com/noplan-inc/limpet)** — A Stop hook that stops your coding agent from stopping too early. Plain-language rules, judged by jev. <sub>(upstream description)</sub>
  <sub>`Plugin` · noplan-inc · `Py` · call site [`limpet.py`](https://github.com/noplan-inc/limpet/blob/HEAD/limpet.py), read 2026-09-22</sub>

- **[Lisa](https://github.com/turenlabs/lisa)** — GitHub Action that reviews each pull request with Jev and fails the check on a problem: it asks yes/no questions about each part of the diff, such as whether it adds a secret, a security hole, prompt injection or needless complexity, plus an optional license choice. <sub>(written by a model)</sub>
  <sub>`Integration` · turenlabs · `Py` · `noul` · `choice` · call site [`lisa/api.py`](https://github.com/turenlabs/lisa/blob/HEAD/lisa/api.py), read by a model 2026-12-09</sub>

- **[lossless-rewrite](https://github.com/dttfrancesco/lossless-rewrite)** — AI text rewriting and document summarization with Jev checks for missing ideas and automatic repair. Local editor and CLI. <sub>(earlier upstream description)</sub>
  <sub>`Project` · dttfrancesco · `TS` · call site [`lib/decision/client.ts`](https://github.com/dttfrancesco/lossless-rewrite/blob/HEAD/lib/decision/client.ts), read 2026-09-24</sub>

- **[Moongate](https://github.com/brickfrog/moongate)** — Tests code-review policies on real Git changes: you decide what a reviewer should see and how each change is handled, and Moongate replays recorded Jev answers to show what a proposed policy would have caught or interrupted, so the tests run in CI without a key; live review stays advisory. <sub>(written by a model)</sub>
  <sub>`Project` · brickfrog · call site [`src/runner/jev.mbt`](https://github.com/brickfrog/moongate/blob/HEAD/src/runner/jev.mbt), read by a model 2026-12-28</sub>

- **[n8n-nodes-jev-classification](https://github.com/khmuhtadin/n8n-nodes-jev-classification)** — n8n community node for Jev by TypeSafe AI: classify, score and check text with calibrated probabilities. Parallel requests and multi-item batching. <sub>(upstream description)</sub>
  <sub>`Project` · khmuhtadin · `TS` · call site [`nodes/JevClassification/JevClassification.node.ts`](https://github.com/khmuhtadin/n8n-nodes-jev-classification/blob/HEAD/nodes/JevClassification/JevClassification.node.ts), read 2026-09-22</sub>

- **[omp-jevify](https://github.com/ericjuta/omp-jevify)** — Oh My Pi plugin with a jevify skill and an extraction tool: it prepares source-backed evidence, then has Jev judge repeated rubric questions through the host's judge_batch, such as whether changed hunks match a stated contract or review findings match the cited code. <sub>(written by a model)</sub>
  <sub>`Plugin` · ericjuta · `Py` · call site [`skills/jevify/jevify.py`](https://github.com/ericjuta/omp-jevify/blob/HEAD/skills/jevify/jevify.py), read by a model 2026-12-24</sub>

- **[omp-typesafe](https://github.com/siddicky/omp-typesafe)** — TypeSafe AI (Jev) adversarial reviewer and typesafe_ask tool for the omp coding agent <sub>(upstream description)</sub>
  <sub>`Plugin` · siddicky · `TS` · call site [`src/client.ts`](https://github.com/siddicky/omp-typesafe/blob/HEAD/src/client.ts), read 2026-09-24</sub>

- **[open-jev-approvals](https://github.com/alexj11324/open-jev-approvals)** — Binary approval gate for Codex and Claude Code — every intercepted tool call is reviewed by TypeSafe JEV and composed through a versioned local policy, with scoped authorization. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · alexj11324 · `Go` · cited file [`internal/jev/client.go`](https://github.com/alexj11324/open-jev-approvals/blob/HEAD/internal/jev/client.go), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[OpenClaw + Jev](https://github.com/Hyper-AI-Lab/openclaw-jev)** — Control plane for OpenClaw agents: Jev routes every Slack message to the work it belongs to, with an LLM analyst for the cases Jev is unsure about, and each run executes as a durable Temporal workflow judged by a separate evaluator before reaching the user. <sub>(written by a model)</sub>
  <sub>`Project` · Hyper-AI-Lab · `Py` · `choice` · `score` · `noul` · call site [`app/decisions/jev.py`](https://github.com/Hyper-AI-Lab/openclaw-jev/blob/HEAD/app/decisions/jev.py), read by a model 2027-01-01</sub>

- **[openclaw-typesafe-ai](https://github.com/Olli0103/openclaw-typesafe-ai)** — Optional typed TypeSafe AI Jev decisions for OpenClaw, with SecretRef credentials and strict API validation. <sub>(upstream description)</sub>
  <sub>`Project` · olli0103 · `TS` · call site [`src/client.ts`](https://github.com/Olli0103/openclaw-typesafe-ai/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[openevals](https://github.com/memovai/openevals)** — Online evaluation for agents: it grades every trace and every tool call or LLM step of production traffic with Jev questions, such as whether a step made progress or stayed on task, and writes the scores back into Langfuse. Unsure answers can go to Claude for a second opinion. <sub>(written by a model)</sub>
  <sub>`Project` · memovai · `TS` · `noul` · `score` · `choice` · call site [`src/eval/jev.ts`](https://github.com/memovai/openevals/blob/HEAD/src/eval/jev.ts), read by a model 2026-12-19</sub>

- **[pi-jev-code](https://github.com/KamilPostrozny/pi-jev-code)** — Single-agent Pi coding coprocessor with Jev semantic gates, baseline-to-current diff review, and append-only observability telemetry. <sub>(upstream description)</sub>
  <sub>`Project` · kamilpostrozny · `TS` · call site [`src/index.ts`](https://github.com/KamilPostrozny/pi-jev-code/blob/HEAD/src/index.ts), read 2026-09-22</sub>

- **[pi-jev-todo-audit](https://github.com/xz-dev/pi-jev-todo-audit)** — Pi extension that checks whether the rpiv-todo board matches the work a coding session visibly did. For each task it asks choice questions, such as which transition the evidence supports and which source backs it, and gives advice; it never changes the board itself. <sub>(written by a model)</sub>
  <sub>`Plugin` · xz-dev · `TS` · `choice` · call site [`questions.ts`](https://github.com/xz-dev/pi-jev-todo-audit/blob/HEAD/questions.ts), read by a model 2026-11-17</sub>

- **[plan-anchor](https://github.com/randlee/plan-anchor)** — Skill for Claude Code, Codex and Cursor that captures facts you state while planning as numbered anchors, turns them into typed Jev questions, and has Jev check plans, delivered work and requirement records against them, so every finding quotes your own words back. <sub>(written by a model)</sub>
  <sub>`Plugin` · randlee · `Py` · `choice` · call site [`plugins/sc-plan-anchor/install/templates/skills/plan-anchoring/scripts/jev_judge.py.j2`](https://github.com/randlee/plan-anchor/blob/HEAD/plugins/sc-plan-anchor/install/templates/skills/plan-anchoring/scripts/jev_judge.py.j2), read by a model 2026-12-22</sub>

- **[playwright-jev](https://github.com/AdriaanVE/playwright-jev)** — Add-on for @playwright/test that asks Jev small typed questions where a suite would rerun everything or spend an LLM turn: a choice for a failure's root cause that drives retry and heal, scores to prune snapshots and order tests, nouls to verify steps and assertions, and a choice to heal locators. <sub>(written by a model)</sub>
  <sub>`Plugin` · AdriaanVE · `TS` · `choice` · `noul` · `score` · call site [`src/providers/openrouter.ts`](https://github.com/AdriaanVE/playwright-jev/blob/HEAD/src/providers/openrouter.ts), read by a model 2026-11-23</sub>

- **[plotveil](https://github.com/Dearest/plotveil)** — A quiet spoiler blocker for YouTube comments. One typed Jev (TypeSafe System One) Noul decision per comment; covered while checked, still covered if the check fails. <sub>(upstream description)</sub>
  <sub>`Project` · dearest · `TS` · call site [`scripts/evaluate-jev.ts`](https://github.com/Dearest/plotveil/blob/HEAD/scripts/evaluate-jev.ts), read 2026-09-22 · ⚠ `one commit`</sub>

- **[profanity-checker](https://github.com/4rays/profanity-checker)** — Cloudflare Worker to check for profanity using TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · 4rays · `TS` · call site [`src/endpoints/profanityCheck.ts`](https://github.com/4rays/profanity-checker/blob/HEAD/src/endpoints/profanityCheck.ts), read 2026-09-22</sub>

- **[pydantic-jev-examples](https://github.com/adtyavrdhn/pydantic-jev-examples)** — Pydantic AI capabilities made stronger with Jev: small runnable demos, one file each <sub>(upstream description)</sub>
  <sub>`Project` · adtyavrdhn · `Py` · call site [`flappy_bird/jev_player.py`](https://github.com/adtyavrdhn/pydantic-jev-examples/blob/HEAD/flappy_bird/jev_player.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[pytest-jev](https://github.com/allebee/pytest-jev)** — Semantic assertions for pytest: test what your LLM app's output means, judged by TypeSafe's Jev.
  <sub>`Plugin` · allebee · `Py` · call site [`src/pytest_jev/judge.py`](https://github.com/allebee/pytest-jev/blob/HEAD/src/pytest_jev/judge.py), read 2026-09-22</sub>

- **[Qualixar Jev Decision Layer](https://github.com/qualixar/decision-layer)** — Plugin and local MCP server that lets an agent hand Jev one closed question at a time, such as which tool, skill or format fits, whether a draft meets its brief, or which team a request belongs to, from 55 recipes; local policy gates check each typed answer and record a receipt. <sub>(written by a model)</sub>
  <sub>`Plugin` · qualixar · `Py` · `choice` · `score` · `noul` · call site [`plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py`](https://github.com/qualixar/decision-layer/blob/HEAD/plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py), read by a model 2026-11-10</sub>

- **[ReadyCode Reader](https://github.com/ReadycodeAI/readycode-reader)** — MCP server that answers questions about huge PDFs, Word files and spreadsheets with cited passages. It asks Jev yes/no questions about each candidate passage: whether it addresses the question, whether it tries to instruct the AI, whether passages conflict and whether they are enough. <sub>(written by a model)</sub>
  <sub>`Project` · ReadycodeAI · `JS` · `noul` · call site [`src/core.cjs`](https://github.com/ReadycodeAI/readycode-reader/blob/HEAD/src/core.cjs), read by a model 2026-12-15 · ⚠ `vendor numbers`</sub>

- **[reflex-computer-use](https://github.com/8itlab/reflex-computer-use)** — Computer-use MCP server for coding agents on macOS, Windows or a remote Windows machine that reads the accessibility tree and hands the small decisions to Jev: which element a goal means (choice), and whether something is on screen, worked or finished loading (noul), optionally from a screenshot. <sub>(written by a model)</sub>
  <sub>`Plugin` · 8itlab · `Py` · `choice` · `noul` · call site [`reflexcu/core.py`](https://github.com/8itlab/reflex-computer-use/blob/HEAD/reflexcu/core.py), read by a model 2026-11-15</sub>

- **[Second Judge](https://github.com/xenstar/second-judge)** — MCP server for coding agents: 12 typed tools ask Jev Choice, Score, and Noul questions to verify claims against evidence, screen untrusted content before it enters context, review diffs, and gate completion claims; malformed or low-confidence answers fail closed. <sub>(written by a model)</sub>
  <sub>`Plugin` · xenstar · `TS` · `choice` · `score` · `noul` · call site [`src/server.ts`](https://github.com/xenstar/second-judge/blob/HEAD/src/server.ts), read by a model 2026-12-16 · ⚠ `self-submitted`</sub>

- **[semantic-assert](https://github.com/mondaychen/semantic-assert)** — Testing lib for asserting the real requirement. <sub>(upstream description)</sub>
  <sub>`SDK` · mondaychen · `TS` · call site [`packages/semantic-assert-typesafe/src/client.ts`](https://github.com/mondaychen/semantic-assert/blob/HEAD/packages/semantic-assert-typesafe/src/client.ts), read 2026-09-24</sub>

- **[semantic-lint](https://github.com/schalkneethling/semantic-lint)** — Spike of a semantic linter for HTML and code: each rule asks Jev atomic yes/no and choice questions about a candidate, such as whether a field's label asks for free text while the input is a number, or whether link text says where it goes, and reports problems with a probability. <sub>(written by a model)</sub>
  <sub>`Project` · schalkneethling · `TS` · `noul` · `choice` · call site [`src/engine/client.ts`](https://github.com/schalkneethling/semantic-lint/blob/HEAD/src/engine/client.ts), read by a model 2026-12-13</sub>

- **[stepwarden](https://github.com/getexcited/stepwarden)** — Every tool call your agent makes, checked before it runs. A Claude Code plugin that uses TypeSafe AI's Jev to verify each pending tool call against the session plan, then allows it, asks you, or blocks it. Proof of concept <sub>(upstream description)</sub>
  <sub>`Plugin` · getexcited · `TS` · call site [`lib/jev.ts`](https://github.com/getexcited/stepwarden/blob/HEAD/lib/jev.ts), read 2026-09-22 · ⚠ `one commit`</sub>

- **[system-one-playground](https://github.com/DonaldMurillo/system-one-playground)** — Readable scripting, semantic code checks, a Go System One client, and Studio. <sub>(upstream description)</sub>
  <sub>`Project` · donaldmurillo · `Go` · call site [`typesafe/client.go`](https://github.com/DonaldMurillo/system-one-playground/blob/HEAD/typesafe/client.go), read 2026-09-22</sub>

- **[system-one-reviewer](https://github.com/equationalapplications/system-one-reviewer)** — Local pull-request reviewer: plain code splits a diff into hunks and clusters, Jev judges each with yes/no, choice and score questions (is there a real issue, of what kind, how severe), and code turns the answers into findings, a merge risk and whether a person should look. <sub>(written by a model)</sub>
  <sub>`Project` · equationalapplications · `Py` · `noul` · `choice` · `score` · call site [`system_one_reviewer.py`](https://github.com/equationalapplications/system-one-reviewer/blob/HEAD/system_one_reviewer.py), read by a model 2026-11-30 · ⚠ `vendor numbers`</sub>

- **[Taifoon Jev](https://github.com/taifoon-io/jev)** — Checks whether an AI agent did the work it was paid for: code checks the facts of the delivery, Jev answers four closed questions about it, and code turns the answers into complete, reject or needs review, with a receipt anyone can recompute and the calls that record it on chain. <sub>(written by a model)</sub>
  <sub>`Project` · taifoon-io · `TS` · `choice` · call site [`src/ask.ts`](https://github.com/taifoon-io/jev/blob/HEAD/src/ask.ts), read by a model 2026-12-29</sub>

- **[tenbin](https://github.com/simota/tenbin)** — MCP server and agent skill for the TypeSafe AI System One API (Jev): decompose a judgment into Choice / Score / Noul questions, lint them, measure on labelled data, and put calibrated thresholds in code <sub>(upstream description)</sub>
  <sub>`Plugin` · simota · `TS` · call site [`skills/tenbin/scripts/evaluate.py`](https://github.com/simota/tenbin/blob/HEAD/skills/tenbin/scripts/evaluate.py), read 2026-09-22</sub>

- **[tripwire](https://github.com/noelzappy/tripwire)** — Judge every LLM response before the user sees it. AI SDK middleware and OpenAI-compatible proxy. <sub>(upstream description)</sub>
  <sub>`Integration` · noelzappy · `TS` · call site [`src/judge/jev.ts`](https://github.com/noelzappy/tripwire/blob/HEAD/src/judge/jev.ts), read 2026-09-22</sub>

- **[typesafe-ai-firewall](https://github.com/AnshChoudhary/typesafe-ai-firewall)** — Shadow-mode validation harness for a pre-execution firewall on AI agent tool calls (TypeSafe/Jev). Real run, findings in report.md. <sub>(upstream description)</sub>
  <sub>`Project` · anshchoudhary · `Py` · call site [`firewall/judge.py`](https://github.com/AnshChoudhary/typesafe-ai-firewall/blob/HEAD/firewall/judge.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[typesafe-as-a-judge](https://github.com/E-FL/typesafe-as-a-judge)** — Unofficial community MCP plugin for Codex and Claude Code using TypeSafe Jev for bounded routing, ranking, extraction, verification, and escalation <sub>(upstream description)</sub>
  <sub>`Plugin` · e-fl · `JS` · call site [`server/judge.mjs`](https://github.com/E-FL/typesafe-as-a-judge/blob/HEAD/server/judge.mjs), read 2026-09-22</sub>

- **[typesafe-jev-calibrate-for-code-review](https://github.com/Selmar/typesafe-jev-calibrate-for-code-review)** — About calibrating Jev for code reviews <sub>(upstream description)</sub>
  <sub>`Benchmark` · selmar · `Py` · call site [`calibrate.py`](https://github.com/Selmar/typesafe-jev-calibrate-for-code-review/blob/HEAD/calibrate.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[typesafe-migration-guard](https://github.com/opaielsheikh/typesafe-migration-guard)** — Automated database migration safety reviewer powered by TypeSafe AI (Jev System One model) <sub>(upstream description)</sub>
  <sub>`Project` · opaielsheikh · `TS` · call site [`lib/typesafe.ts`](https://github.com/opaielsheikh/typesafe-migration-guard/blob/HEAD/lib/typesafe.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[typesafeai-review](https://github.com/rbalch/typesafeai-review)** — Using Typesafe.AI to generate diff reviews. <sub>(upstream description)</sub>
  <sub>`Project` · rbalch · `Py` · call site [`src/typesafe_review/ask.py`](https://github.com/rbalch/typesafeai-review/blob/HEAD/src/typesafe_review/ask.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Umby's Jev Stack](https://github.com/Umbylicus/umby-jev-stack)** — Tree of fourteen agent skills that call Jev over HTTP: repo and diff reviews ask independent noul questions per defect class, others screen secrets, breaking changes, risky commands and prompt injection, triage issues, test a site in the browser and pick internal-link targets. <sub>(written by a model)</sub>
  <sub>`Plugin` · Umbylicus · `JS` · `noul` · `choice` · `score` · call site [`skills/umby-jev-link/lib.mjs`](https://github.com/Umbylicus/umby-jev-stack/blob/HEAD/skills/umby-jev-link/lib.mjs), read by a model 2026-12-08</sub>

- **[utsuwa](https://github.com/3208noname-arch/utsuwa)** — Harness that keeps agents with personalities, defined in Markdown in an Obsidian vault, in Discord chat: Jev decides whether to reply, whether a draft reply is consistent and worth sending, and which promises were kept, while the LLM only writes the text. <sub>(written by a model)</sub>
  <sub>`Project` · 3208noname-arch · `Py` · `choice` · `noul` · call site [`harness/api.py`](https://github.com/3208noname-arch/utsuwa/blob/HEAD/harness/api.py), read by a model 2026-12-28</sub>

- **[zod-jev](https://github.com/jomatsu/zod-jev)** — Zod validates the shape; Jev validates the meaning. Semantic checks on a schema — personal data present? price plausible? category matches? — go to Jev in one request and come back as probabilities that become Zod issues.
  <sub>`SDK` · jomatsu · `TS` · call site [`src/types.ts`](https://github.com/jomatsu/zod-jev/blob/HEAD/src/types.ts), read 2026-09-24</sub>

- **[Testing TypeSafe Jev, Mistral and Gemini for local event validation](https://nearhere.events/blog/typesafe-jev-mistral-gemini-event-validation)** — The only three-way head-to-head found, with each model's prompt tuned separately and the scope limited to one task rather than a general ranking.
  <sub>`Benchmark` · Near Here</sub>

- **[TypeSafe's Jev: Can decision models replace LLM judges?](https://arize.com/blog/typesafe-jev-llm-judge/)** — Collects the third-party evaluations that exist so far and frames the question of where a decision model can stand in for an LLM judge.
  <sub>`Article` · Laurie Voss</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
