# Classification

<sub>[awesome-jev](../../README.md) · [中文](classification.zh-CN.md)</sub>

_Put an item into a taxonomy, including deep hierarchies walked with probabilities._

Every catalogued example of this decision — 387 of them. The same rows, with caveats, are in [the index](../../README.md#classification); [the site](https://kydlikebtc.github.io/awesome-jev/?p=classification&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#classification): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 4 · call site 372 · wire shape 6 · example only 0 · independent reports 42 · negative results 2 · no file cited 9. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [WorkflowEvals](https://github.com/typesafe-ai/workflowevals) <sub>`Benchmark` · `Py` · `noul` · `choice` · `score` · ⚠ `one commit` `vendor numbers`</sub>
- [Cookbook: Classification using confidence](https://docs.typesafe.ai/cookbooks/classification_using_confidence) <sub>`Official docs` · `Py` · `choice`</sub>
- [Cookbook: Hierarchical classification](https://docs.typesafe.ai/cookbooks/hierarchical_classification) <sub>`Official docs` · `Py` · `choice`</sub>
- [Cookbook: Knowledge graph entity alignment](https://docs.typesafe.ai/cookbooks/entity_alignment) <sub>`Official docs` · `Py` · `score`</sub>
- [Cookbook: Structure recovery](https://docs.typesafe.ai/cookbooks/autoformat) <sub>`Official docs` · `Py`</sub>

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](../benchmarks.md) sets every benchmark's measurement side by side.

- **[WorkflowEvals](https://github.com/typesafe-ai/workflowevals)** ⭐ — TypeSafe's code for reproducing its WorkflowEvals site: four business workflows (invoice approval and fraud triage, customer-service routing and actions, agent-run action selection, security-alert triage), 705 cases scored against OpenAI, Anthropic and consensus references. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · typesafe-ai · `Py` · `noul` · `choice` · `score` · call site [`core/clients.py`](https://github.com/typesafe-ai/workflowevals/blob/HEAD/core/clients.py), read by a model 2026-11-02 · ⚠ `one commit` `vendor numbers`</sub>

- **[Cookbook: Classification using confidence](https://docs.typesafe.ai/cookbooks/classification_using_confidence)** ⭐ — Classifies annual reports into 75 industry groups, then reads the answer's own confidence to decide whether to report that group or the broader division above it.
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Hierarchical classification](https://docs.typesafe.ai/cookbooks/hierarchical_classification)** ⭐ — Walks deep patent, retail, biomedical and source-code taxonomies with a parallel beam search over Choice probabilities.
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Knowledge graph entity alignment](https://docs.typesafe.ai/cookbooks/entity_alignment)** ⭐ — Decides which of 450 candidate pairs from two product catalogues describe the same thing, with one Score whose three levels are the three available actions.
  <sub>`Official docs` · `Py` · `score`</sub>

- **[Cookbook: Structure recovery](https://docs.typesafe.ai/cookbooks/autoformat)** ⭐ — Reconstructs Markdown from plain text that lost its formatting, in two requests: one restitches hard-wrapped lines, one classifies every block.
  <sub>`Official docs` · `Py`</sub>

- **[Inbox Zero: seven email decisions](https://github.com/elie222/inbox-zero)** — Seven distinct email decisions, each with its own separately chosen threshold, falling back to the normal LLM on any error.
  <sub>`Project` · ★10k+ · `TS` · `choice` · `noul` · call site [`apps/web/utils/decision-model/decision-model.ts`](https://github.com/elie222/inbox-zero/blob/HEAD/apps/web/utils/decision-model/decision-model.ts), read by a model 2026-11-05</sub>

- **[json-render](https://github.com/vercel-labs/json-render)** — Vercel Labs' generative UI framework. In its Jev experiment the model does not write JSON token by token — it only picks components, props and layout.
  <sub>`Project` · ★10k+ · Vercel Labs · `TS` · `choice` · call site [`apps/web/lib/jev/compose.ts`](https://github.com/vercel-labs/json-render/blob/HEAD/apps/web/lib/jev/compose.ts), read 2026-09-22</sub>

- **[worldmonitor: news threat classification](https://github.com/koala73/worldmonitor)** — Two Choice questions over threat level and category, held in shadow mode after a blind evaluation found Jev merely tied the incumbent model.
  <sub>`Benchmark` · ★10k+ · `TS` · `choice` · call site [`shared/jev-classify.js`](https://github.com/koala73/worldmonitor/blob/HEAD/shared/jev-classify.js), read 2026-09-22 · author's conclusion: unfavourable (author-stated, not reproduced here) · ⚠ `shadow mode`</sub>

- **[ContextGem](https://github.com/shcherbak-ai/contextgem)** — Python framework that extracts structured data from documents with LLMs and decision models. Given a decision model such as Jev, it asks a yes/no question per paragraph to find each aspect's clauses and turns Boolean, label and rating concepts into noul, choice and score questions. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · shcherbak-ai · `Py` · `noul` · `choice` · `score` · call site [`contextgem/internal/base/decision_models.py`](https://github.com/shcherbak-ai/contextgem/blob/HEAD/contextgem/internal/base/decision_models.py), read by a model 2026-11-06</sub>

- **[pg-jev](https://github.com/realZachi/pg-jev)** — A real PostgreSQL extension exposing the primitives as SQL functions, so a semantic decision can appear in a WHERE clause over any row type.
  <sub>`Project` · ★1k+ · `Py` · `sh` · `choice` · `score` · `noul` · call site [`sql/jev--0.2.0.sql`](https://github.com/realZachi/pg-jev/blob/HEAD/sql/jev--0.2.0.sql), read 2026-09-22</sub>

- **[332_lab-jev-chat](https://github.com/Liyucheng1997/332_lab-jev-chat)** — A Windows WeChat assistant: Jev judges the intent of each incoming message and DeepSeek suggests replies.
  <sub>`Project` · ★100+ · liyucheng1997 · `Kt` · call site [`windows/jev_windows/jev_api.py`](https://github.com/Liyucheng1997/332_lab-jev-chat/blob/HEAD/windows/jev_windows/jev_api.py), read 2026-09-24</sub>

- **[Blink](https://github.com/ellipsis-dev/blink)** — Uses Jev as a codebase navigator: at each directory level it decides which files are most relevant to the question, then descends.
  <sub>`Project` · ★100+ · `TS` · `choice` · call site [`src/search.ts`](https://github.com/ellipsis-dev/blink/blob/HEAD/src/search.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[classifier-dev](https://github.com/mrmps/classifier-dev)** — Zero-shot text classification over plain HTTP, no key or signup: labels and text in, a label and a calibrated confidence out, a thousand texts per request. Jev answers both tiers, a choice per text or a noul per label for multi-label; the smart tier re-asks answers below 0.7 of a reasoning model. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · mrmps · `TS` · call site [`src/jev.ts`](https://github.com/mrmps/classifier-dev/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[Claude x Jev](https://github.com/charlesdove977/claude-x-jev)** — Claude Code skill and commands in which Jev, through OpenRouter, sorts and Claude writes: classify, check or score batches, send only unsure items to Claude, verify Claude's drafts, and gate tool calls with a PreToolUse hook that asks whether a call can be undone and whether it serves the task. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · charlesdove977 · `Py` · `choice` · `noul` · `score` · call site [`skill/scripts/jev.py`](https://github.com/charlesdove977/claude-x-jev/blob/HEAD/skill/scripts/jev.py), read by a model 2026-10-30 · ⚠ `marketing`</sub>

- **[crush-monitor](https://github.com/FerryCorleone/crush-monitor)** — Local web tool that analyses a pasted WeChat chat with a crush. For each message Jev weighs 12 emotions and 35 intents, showing the top three of each, and it scores the affection signals and your own replies, graded SSS to D. Text LLMs can stand in for Jev. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · ferrycorleone · `TS` · call site [`server/provider-config.ts`](https://github.com/FerryCorleone/crush-monitor/blob/HEAD/server/provider-config.ts), read 2026-09-24</sub>

- **[dasheng](https://github.com/wquguru/dasheng)** — Read-aloud trainer for English: a streaming ASR model transcribes, alignment picks the words that differ, and Jev judges only those, a noul on whether it is the same word, a choice of error type, and a 1–5 score of whether the sentence kept its meaning. Pronunciation is not scored. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · wquguru · `JS` · call site [`lib/jev.js`](https://github.com/wquguru/dasheng/blob/HEAD/lib/jev.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[docjev](https://github.com/jerryjliu/docjev)** — Classifies and splits PDF, DOCX and PPTX files: LiteParse extracts page text locally, then Jev picks a document's category with a choice over your rules, or for a packet answers per page a category choice and a noul on whether a new document starts there. Its report covers 40 real PDFs. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · jerryjliu · `Py` · call site [`src/jev_docs/engines/jev.py`](https://github.com/jerryjliu/docjev/blob/HEAD/src/jev_docs/engines/jev.py), read 2026-09-22</sub>

- **[jev-arena](https://github.com/NanmiCoder/jev-arena)** — An introduction to Jev with hands-on tests: Choice, Score and Noul turn natural language into typed judgements for classification, scoring and routing, compared with DeepSeek on comment labelling, speed and results, with CSV import, replay and offline reports.
  <sub>`Benchmark` · ★100+ · nanmicoder · `JS` · call site [`src/backends/jev.mjs`](https://github.com/NanmiCoder/jev-arena/blob/HEAD/src/backends/jev.mjs), read 2026-09-24</sub>

- **[Jev-Code-Reviewer](https://github.com/egma-ai/jev-code-reviewer)** — Local reviewer for coding agents' pull requests: each change is classified P0, P1 or P2 by Jev choices against a written priority policy, and only P0 changes are shown by default. Posts nothing to GitHub. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · egma-ai · `JS` · `choice` · call site [`src/providers.mjs`](https://github.com/egma-ai/jev-code-reviewer/blob/HEAD/src/providers.mjs), read by a model 2026-10-24</sub>

- **[Jev-Interaction](https://github.com/native-bond-lab/Jev-Interaction)** — Full-duplex voice framework that writes turn-taking as questions for Jev: from the live transcript it asks whether the user has finished, what their words over the agent's line mean, which pace the call is in and whether to wait, yield, cut in or say "mm-hm"; any language model writes the words. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · native-bond-lab · `Py` · `choice` · call site [`jev_interaction/judge/client.py`](https://github.com/native-bond-lab/Jev-Interaction/blob/HEAD/jev_interaction/judge/client.py), read by a model 2026-11-27 · ⚠ `vendor numbers`</sub>

- **[jev-job-search](https://github.com/qbeka/jev-job-search)** — Job application tool run from a coding agent that asks Jev, through TypeSafe or OpenRouter, whether each posting is a paid software role at the right level and term, how well the stack matches, and which saved answer or option fits each form field, then fills the forms in Chrome for you to approve. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · qbeka · `TS` · `noul` · `choice` · `score` · call site [`src/jev/client.ts`](https://github.com/qbeka/jev-job-search/blob/HEAD/src/jev/client.ts), read by a model 2026-11-19</sub>

- **[jev-mcp](https://github.com/jkudish/jev-mcp)** — A ready-made judgement toolbox for agents: fact verification, content screening, semantic ranking, classification and extraction as separate tools.
  <sub>`Plugin` · ★100+ · `JS` · `choice` · `score` · `noul` · call site [`src/provider.ts`](https://github.com/jkudish/jev-mcp/blob/HEAD/src/provider.ts), read 2026-09-22</sub>

- **[Jev-X-Sentiment-Analysis](https://github.com/brainstormity/Jev-X-Sentiment-Analysis)** — An on-demand crypto market terminal: pick a coin and a tweet sample, and Jev turns market data, funding rates and social sentiment into a Buy, Sell, Hold or Take Profit decision card. It never places trades.
  <sub>`Project` · ★100+ · brainstormity · `Py` · call site [`app/services/typesafe_service.py`](https://github.com/brainstormity/Jev-X-Sentiment-Analysis/blob/HEAD/app/services/typesafe_service.py), read 2026-09-24</sub>

- **[jev4pg](https://github.com/Sheltercosmo/jev4pg)** — Natural-language SQL and 41 semantic operators for PostgreSQL. Filtering, extraction, ranking, matching and verification go to Jev in bounded batches with validated answers; a choice option needs 0.55 and a noul 0.8 to count. The authors report 98% accuracy against 92% for pg-jev's request path. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · Sheltercosmo · `Py` · `choice` · `noul` · call site [`sdd/generic/jev.py`](https://github.com/Sheltercosmo/jev4pg/blob/HEAD/sdd/generic/jev.py), read by a model 2026-10-26 · ⚠ `vendor numbers`</sub>

- **[Jevbox](https://github.com/extend-hq/jevbox)** — Self-hosted, permission-aware document library whose search runs on a decision model: Jev walks categories, documents and sections with choice questions in a beam search, scores each source passage's usefulness, and picks folders for new documents; a chat model then answers with citations. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · extend-hq · `TS` · `choice` · `score` · call site [`server/jev.ts`](https://github.com/extend-hq/jevbox/blob/HEAD/server/jev.ts), read by a model 2026-11-26 · ⚠ `3rd-party key`</sub>

- **[Jevmail](https://github.com/fazlerocks/jevmail)** — Open-source Gmail triage with read-only access: for each message it asks Jev, through Vercel AI Gateway, which of five trays it belongs in (needs reply, updates, promos, sales, spam), how urgent it is from 1 to 5, and whether a person wrote it to you. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · fazlerocks · `TS` · `choice` · `score` · `noul` · call site [`src/lib/classify.ts`](https://github.com/fazlerocks/jevmail/blob/HEAD/src/lib/classify.ts), read by a model 2026-12-04</sub>

- **[jevmem](https://github.com/Avinash-jetwani/jevmem)** — Project memory for Claude Code, Cursor and Codex: a Jev noul asks if a decision is worth keeping, kept ones go to JEVMEM.md and return when relevant, and edits and commands are checked against them. Author's runs: Claude followed them in 66 of 72 sessions, 28 without, 67 with a hand-kept CLAUDE.md. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · avinash-jetwani · `TS` · call site [`src/jev.ts`](https://github.com/Avinash-jetwani/jevmem/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[MinusPod](https://github.com/ttlequals0/MinusPod)** — Self-hosted server that strips ads from podcasts and YouTube shows: with System One chosen for detection, each transcript window goes to Jev as one request with a noul per line on whether it is advertising, code turns the probabilities into ad spans, and a choice names each break's category. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · ttlequals0 · `Py` · `TS` · `noul` · `choice` · call site [`src/systemone/protocol.py`](https://github.com/ttlequals0/MinusPod/blob/HEAD/src/systemone/protocol.py), read by a model 2026-12-17</sub>

- **[OnlyRead](https://github.com/onlyreadai/onlyread)** — Chrome extension that keeps browser agents read-only on the sites you pick: rules, per-site decoders and a verdict cache settle most requests, and Jev answers a noul on the rest (does this request create, modify or delete stored data?); code allows, blocks or sends the middle band to a review model. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · onlyreadai · `TS` · `noul` · call site [`extension/src/background/judge/jev.ts`](https://github.com/onlyreadai/onlyread/blob/HEAD/extension/src/background/judge/jev.ts), read by a model 2026-11-08 · ⚠ `self-submitted`</sub>

- **[OntoSmith](https://github.com/dongbumlee/ontosmith)** — Ontology-driven knowledge-graph builder on Neo4j: cheap models propose entities and triples under a schema a person approved, and Jev judges each with noul gates (same entity, relation holds, axiom admitted) and a choice of relation label, so only judged facts with their evidence span are written. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · dongbumlee · `Py` · `noul` · `choice` · `score` · call site [`pipeline/decisions.py`](https://github.com/dongbumlee/ontosmith/blob/HEAD/pipeline/decisions.py), read by a model 2026-11-26 · ⚠ `3rd-party key`</sub>

- **[orchestkit](https://github.com/yonatangross/orchestkit)** — Claude Code plugin of 110 skills, 36 agents and 163 hooks for review, testing, security and memory. Optionally, Jev is a second classifier of a session's work category: one choice over 9 categories from the git branch and first prompt; the cited script runs it on 150 held-out sessions. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · yonatangross · `TS` · call site [`docs/audits/jev-session-category-heldout-2026-09-17/run_jev_b.mjs`](https://github.com/yonatangross/orchestkit/blob/HEAD/docs/audits/jev-session-category-heldout-2026-09-17/run_jev_b.mjs), read 2026-09-22</sub>

- **[perch: semantic code linting](https://github.com/lakeday-org/perch)** — Tree-sitter finds and ranks methods, then user-authored YAML rules compile into nouls, with severity read as the rubric's expected value rather than the top band.
  <sub>`Project` · ★100+ · `JS` · `choice` · `score` · `noul` · call site [`src/cli.js`](https://github.com/lakeday-org/perch/blob/HEAD/src/cli.js), read 2026-09-22</sub>

- **[Pi Durable News Agent](https://github.com/disler/pi-durable-news-agent)** — Proactive news agent on pi-durable that checks 28 sources every few minutes: Jev drops off-topic items with a relevance score and topic choice, folds repeat coverage with nouls, scores importance, and rates each kept story on Hype, Facts and Signal. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · disler · `TS` · `score` · `choice` · `noul` · call site [`apps/shared/packages/jev/src/client.ts`](https://github.com/disler/pi-durable-news-agent/blob/HEAD/apps/shared/packages/jev/src/client.ts), read by a model 2026-12-17 · ⚠ `one commit` `3rd-party key`</sub>

- **[Practical Data](https://github.com/philrenaud/practical-data)** — Chrome extension that shades the comparable columns of HTML tables: for each table near the viewport Jev decides what kind of numbers a column holds, whether a higher value is better or worse for a typical reader, whether a log scale fits and whether edge rows are totals; code does the rest. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · philrenaud · `TS` · `choice` · `noul` · call site [`src/decide/model.ts`](https://github.com/philrenaud/practical-data/blob/HEAD/src/decide/model.ts), read by a model 2026-11-27</sub>

- **[taskuary](https://github.com/ldbumble/taskuary)** — Local-first work assistant that turns mail, chats and tickets into tasks your coding agents do, sending nothing until you approve. With a TypeSafe key, Jev triages: nouls asked as the owner would judge, with their profile and past verdicts in the state, such as whether to make an item a task. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · ldbumble · `Py` · `noul` · call site [`taskuary/decide.py`](https://github.com/ldbumble/taskuary/blob/HEAD/taskuary/decide.py), read by a model 2026-12-10</sub>

- **[tax-doc-classifier](https://github.com/kyotofin/tax-doc-classifier)** — Classifies tax document pages: one request per page asks Jev two choices, page kind (7 options) and IRS form (230 plus none), and a follow-up choice for five forms' schedules; criteria come from IRS PDFs and code gates at 0.95. Its author measured no strict error on 314 filled pages. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · kyotofin · `TS` · call site [`src/backend.ts`](https://github.com/kyotofin/tax-doc-classifier/blob/HEAD/src/backend.ts), read 2026-09-22</sub>

- **[tev1-4B-experimental](https://github.com/togethercomputer/tev1)** — Together AI fine-tuned Qwen3.5-4B to answer decisions with one option letter. In a paired rerun of three public Jev benchmarks it scored 50.6% on phishing against Jev 1.13's 62.9%, 93.3% on tool risk for both, and 96.3% against 100% on ticket routing. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★100+ · togethercomputer · `Py` · `choice` · call site [`evaluation/public-third-party/run.py`](https://github.com/togethercomputer/tev1/blob/HEAD/evaluation/public-third-party/run.py), read by a model 2026-11-05</sub>

- **[unclutter](https://github.com/kitze/unclutter)** — A browser extension that removes page clutter, with reusable template rules.
  <sub>`Project` · ★100+ · kitze · `TS` · call site [`lib/jev.ts`](https://github.com/kitze/unclutter/blob/HEAD/lib/jev.ts), read 2026-09-22</sub>

- **[VideoAdGuard](https://github.com/VideoAIGuard/plugin)** — Browser extension that finds sponsored segments in Bilibili videos from their subtitles and skips them; its System One option asks Jev one noul per caption and per linked product in one request, joins high-probability captions into ad ranges, and scores how AI-written a video's copy reads. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · zerotang05 · `TS` · `noul` · `score` · call site [`src/services/llm/system-one.ts`](https://github.com/VideoAIGuard/plugin/blob/HEAD/src/services/llm/system-one.ts), read by a model 2026-11-26</sub>

- **[youtube-sponsor-detection](https://github.com/trungdq88/youtube-sponsor-detection)** — Chrome extension that skips YouTube sponsor reads: per 80-line transcript window, a Jev noul asks if a read starts there and a choice names the line, then nouls on short phrases place the cut; code maps lines to seconds. Audio modes ask Jev every few seconds if a read is on. Default skip bar: 70%. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · trungdq88 · `JS` · call site [`extension/lib/jev.js`](https://github.com/trungdq88/youtube-sponsor-detection/blob/HEAD/extension/lib/jev.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Ad Lab](https://github.com/artemnovitckii/ad-pattern-lab)** — Turns competitor ads into a searchable research library: Jev reads each creative image directly and classifies it along seven dimensions with choice and score questions, so you can filter and find examples worth studying before making your next ad. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · artemnovitckii · `JS` · `choice` · `score` · call site [`lib/providers.mjs`](https://github.com/artemnovitckii/ad-pattern-lab/blob/HEAD/lib/providers.mjs), read by a model 2026-12-18</sub>

- **[AI 海龟汤 (AI Turtle Soup)](https://github.com/zerotang05/situation-puzzle)** — Lateral-thinking puzzle game hosted by Jev: each player question gets a choice of Yes, No or Irrelevant, a written solution is ruled Solved, Close or Not yet, and submitted puzzles are reviewed before the public library. A verdict below the confidence threshold goes to a MiniMax model. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · zerotang05 · `TS` · `choice` · call site [`packages/jev/src/config.ts`](https://github.com/zerotang05/situation-puzzle/blob/HEAD/packages/jev/src/config.ts), read by a model 2026-11-12</sub>

- **[Apparite](https://github.com/dglazkov/jev2ui)** — Design tool that turns a text prompt into a clickable app mock painted by a DESIGN.md: Jev decides, in one request of choices and nouls, which sections, layout and icon a screen gets, and what each later message asks to change; a small Gemini model writes the words and code assembles the screen. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · dglazkov · `TS` · `choice` · `noul` · `score` · call site [`src/server/plan.ts`](https://github.com/dglazkov/jev2ui/blob/HEAD/src/server/plan.ts), read by a model 2026-11-09 · ⚠ `3rd-party key`</sub>

- **[augustus](https://github.com/24601/Augustus)** — Agent skill for the decision-model class (classifiers, encoders/decoders, specialized AR heads, System One). TypeSafe Jev is the dominant exemplar. Composition algebra, question design, validation gates. MIT.
  <sub>`Plugin` · ★10+ · 24601 · `Py` · call site [`.agents/skills/augustus/SKILL.md`](https://github.com/24601/Augustus/blob/HEAD/.agents/skills/augustus/SKILL.md), read 2026-09-24</sub>

- **[awesome-jev](https://github.com/daftAI2026/awesome-jev)** — TypeSafe System One / Jev community directory — GitHub projects & posts around typed decisions (typesafe.ai)
  <sub>`Project` · ★10+ · daftai2026 · `TS` · call site [`scripts/jev-client.ts`](https://github.com/daftAI2026/awesome-jev/blob/HEAD/scripts/jev-client.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[captaincore](https://github.com/CaptainCore/captaincore)** — 👨🏽‍💻 CaptainCore is a command line application for automating WordPress maintenance. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · captaincore · `Go` · call site [`typesafe/client.go`](https://github.com/CaptainCore/captaincore/blob/HEAD/typesafe/client.go), read 2026-09-22</sub>

- **[commit-miner](https://github.com/devanshbatham/commit-miner)** — Classify Git commit diffs and messages with Jev. Bug fixes, security fixes/CWEs, and change types. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · devanshbatham · `Rs` · call site [`src/jev.rs`](https://github.com/devanshbatham/commit-miner/blob/HEAD/src/jev.rs), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Connect Tycoon](https://github.com/wonseokjung/connect-tycoon)** — Korean company simulator for training a decision model by reinforcement learning: every department decision (refunds, stock, support, fraud) is a choice question in Jev's request shape, and OpenRouterJev can seat the real Jev in the boss's chair to compare or log training data. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · wonseokjung · `Py` · `choice` · call site [`connect_tycoon/jev.py`](https://github.com/wonseokjung/connect-tycoon/blob/HEAD/connect_tycoon/jev.py), read by a model 2026-12-11</sub>

- **[cultivar](https://github.com/pinecone-io/cultivar)** — Use cultivar to test your Agent Skills and Docs by running them in sandboxes, and across different agents. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · pinecone-io · `Py` · call site [`evals/framework/typesafe_grader.py`](https://github.com/pinecone-io/cultivar/blob/HEAD/evals/framework/typesafe_grader.py), read 2026-09-22</sub>

- **[dbt_decisions](https://github.com/dbt-labs/dbt-decisions)** — dbt package from dbt Labs that puts Jev-class decision models inside SQL: macros ask a yes/no, choice or ordered-scale question about a column, such as whether a support ticket's customer is likely to churn or which kind of problem it is, and return the probability, choice or level. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10+ · dbt-labs · `Py` · `noul` · `choice` · `score` · call site [`functions/snowflake/decisions_ask_json.py`](https://github.com/dbt-labs/dbt-decisions/blob/HEAD/functions/snowflake/decisions_ask_json.py), read by a model 2026-11-28</sub>

- **[DMB: decision-model benchmark](https://github.com/nibzard/decision-model-benchmark)** — Benchmark of APIs that pick one option from a list with a confidence: Jev, LLMs with structured output and deterministic baselines, on accuracy, latency, cost, failures and confidence. The author reports jev-latest at 79.2% on Banking77, 88.6% on CLINC150 and 48.3% micro F1 on NLU++. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · nibzard · `Py` · `choice` · call site [`src/dmb/contenders/jev.py`](https://github.com/nibzard/decision-model-benchmark/blob/HEAD/src/dmb/contenders/jev.py), read by a model 2026-11-04 · ⚠ `no licence`</sub>

- **[DriveSceneMiner](https://github.com/bskkimm/drivesceneminer)** — Mines driving manoeuvres from recorded vehicle data: it turns motion, lane geometry and object interactions into readable evidence, Jev classifies each moment's lateral and longitudinal manoeuvre with choice questions, and the moments merge into timestamped, reviewable scenes. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · bskkimm · `Py` · `choice` · call site [`src/jevsceneminer/inference/jev.py`](https://github.com/bskkimm/drivesceneminer/blob/HEAD/src/jevsceneminer/inference/jev.py), read by a model 2026-11-07</sub>

- **[dsh-jev-interceptor](https://github.com/AskTheWay/dsh-jev-interceptor)** — ⚡ Millisecond System-1 judgement for every tool call in DeepSeek Harness — Jev-powered risk classification & evidence-gated auto-approval. Fail-closed by construction. dsh 生态第一个 System-1 决策插件 <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · asktheway · `TS` · call site [`src/config.ts`](https://github.com/AskTheWay/dsh-jev-interceptor/blob/HEAD/src/config.ts), read 2026-09-24</sub>

- **[duckdb-jev](https://github.com/prasanthj/duckdb-jev)** — High-throughput, robust native DuckDB extension for batched and streaming TypeSafe/Jev classification, scoring, and semantic predicates from SQL. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · prasanthj · `C++` · call site [`benchmarks/live.py`](https://github.com/prasanthj/duckdb-jev/blob/HEAD/benchmarks/live.py), read 2026-09-22</sub>

- **[Evaluating and Benchmarking the System One Model Jev](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking)** — Code for an arXiv paper that runs Jev zero-shot on 37 public datasets as choices, nouls and scores, against two open-weight LLMs scored on the same requests, plus a sequential track where Jev picks one action per step in five environments such as ALFWorld, TextWorld and FrozenLake. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · AppliedMachineLearning-Lab · `Py` · `choice` · `noul` · `score` · call site [`jev_benchmarking/runner.py`](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking/blob/HEAD/jev_benchmarking/runner.py), read by a model 2026-11-10</sub>

- **[evoke](https://github.com/evoke-build/evoke)** — Software, by reflex. A sentence becomes a call of a small program, chosen by Jev, TypeSafe AI's classifier, and run only when it is sure enough. Reflexes are recipes anyone can write, share and improve. A CLI you talk to, a package manager for reflexes from git, and a TypeScript SDK.
  <sub>`Project` · ★10+ · evoke-build · `Rs` · call site [`crates/evoke-adapters/src/systemone.rs`](https://github.com/evoke-build/evoke/blob/HEAD/crates/evoke-adapters/src/systemone.rs), read 2026-09-24</sub>

- **[grev](https://github.com/aurorainfra/grev)** — Unix filters that ask questions instead of matching patterns: `grev 'is a vegan meal' menu.txt` keeps the lines Jev says yes to, with related tools that use a choice's confidence or a path score. Pins jev-1.13.0 because thresholds are tuned per model version. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · aurorainfra · `Go` · call site [`internal/jev/price.go`](https://github.com/aurorainfra/grev/blob/HEAD/internal/jev/price.go), read by a model 2026-10-24</sub>

- **[Gut](https://github.com/vinibrsl/gut)** — Elixir DSL for LLM decisions: Gut.feel(subject, question, choices) returns one of your Elixir values, such as the team that should handle a ticket. Its Jev adapter asks the question as one Choice through ReqLLM; other adapters use any ReqLLM model, Ollama or your own code. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · vinibrsl · `Ex` · `choice` · call site [`lib/gut/req_llm/jev.ex`](https://github.com/vinibrsl/gut/blob/HEAD/lib/gut/req_llm/jev.ex), read by a model 2026-11-02</sub>

- **[ha-jev](https://github.com/AboveColin/HA-Jev)** — A Home Assistant integration: typed answers about the house as sensors, noul, choice and score actions for automations, and a conversation agent.
  <sub>`Integration` · ★10+ · abovecolin · `Py` · `noul` · `choice` · `score` · call site [`custom_components/jev/services.py`](https://github.com/AboveColin/HA-Jev/blob/HEAD/custom_components/jev/services.py), read 2026-09-30 · ⚠ `AI-written` `self-submitted`</sub>

- **[hunch](https://github.com/steven-shoemaker/hunch)** — Ask Jev over columns of data: closed-set questions, cached and joined back. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · steven-shoemaker · `Py` · call site [`src/hunch/client.py`](https://github.com/steven-shoemaker/hunch/blob/HEAD/src/hunch/client.py), read 2026-09-24</sub>

- **[Jev + BigQuery + Cloud Run](https://github.com/jeffonelson/jev-bigquery-cloudrun)** — Example that classifies support tickets from SQL: a BigQuery remote function sends ticket batches to a private Cloud Run adapter, which asks Jev which team owns each ticket, whether it is urgent or blocked, and whether its resolution is supported, then returns one JSON result per ticket. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · jeffonelson · `Py` · `choice` · `noul` · call site [`support.py`](https://github.com/jeffonelson/jev-bigquery-cloudrun/blob/HEAD/support.py), read by a model 2026-12-11 · ⚠ `no licence`</sub>

- **[Jev Account Filter](https://github.com/caiweihan/jev-account-filter)** — Screens video-platform accounts (Douyin, Kuaishou, YouTube, Bilibili) as dataset sources: from an account's titles, thumbnails, name and bio, one Jev request picks its category, the probability it is relevant, each video's relevance and the best video. Sign-language creators are the tested case. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · caiweihan · `Py` · `choice` · `noul` · call site [`account_filter/screening/classifier.py`](https://github.com/caiweihan/jev-account-filter/blob/HEAD/account_filter/screening/classifier.py), read by a model 2026-10-31</sub>

- **[Jev Ad Blocker](https://github.com/fazlerocks/jev-adblock)** — Chrome extension that blocks ads without filter lists: it describes each ad-shaped element in a few structural fields and asks Jev one choice per element in a single batched request (display ad, sponsored, consent or popup, own promo, content, UI); code hides those past a per-category threshold. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · fazlerocks · `TS` · `choice` · call site [`src/shared/jev/questions.ts`](https://github.com/fazlerocks/jev-adblock/blob/HEAD/src/shared/jev/questions.ts), read by a model 2026-11-08</sub>

- **[Jev and open decision-model benchmarks](https://github.com/akitaonrails/jev-docs-benchmarks)** — Benchmarks how reliably decision models apply supplied rules, how their probabilities behave and what decisions cost: hosted Jev against Microsoft Decision-1, OpenAI Decisions and open models such as Clef, Decision 3.0, Laya, Kev and Jebadiah, with frozen inputs and raw responses. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · akitaonrails · `Py` · `choice` · call site [`benchmark/tools/hosted.py`](https://github.com/akitaonrails/jev-docs-benchmarks/blob/HEAD/benchmark/tools/hosted.py), read by a model 2026-11-07 · ⚠ `no licence`</sub>

- **[Jev Guard](https://github.com/gulbaki/jev-llm-guard)** — Guardrail for text an LLM app handles, whether user input, retrieved content, tool output or model output: Jev answers a noul for each of the ten OWASP LLM Top 10 risks, plus the attack type and a severity score, and a versioned local policy turns them into allow, review or block. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · gulbaki · `JS` · `noul` · `choice` · `score` · call site [`src/guard.js`](https://github.com/gulbaki/jev-llm-guard/blob/HEAD/src/guard.js), read by a model 2026-11-03</sub>

- **[JEV Healthcare Lab](https://github.com/juneyaooo/jev-healthcare-lab)** — Benchmark of Jev on medical decisions (triage urgency, contraindications, medication choice, nursing, trial screening) as choice questions over 26 tasks and 1,514 judgements, against DeepSeek Flash and Qwen, with accuracy, sustained throughput and cost, and raw responses published. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · juneyaooo · `Py` · `choice` · call site [`scripts/run_model_evaluation.py`](https://github.com/juneyaooo/jev-healthcare-lab/blob/HEAD/scripts/run_model_evaluation.py), read by a model 2026-11-07 · ⚠ `no licence`</sub>

- **[JEV Sees](https://github.com/CharlesFeng0314/JEV_sees)** — Gives Jev vision: local Florence-2 and CLIP models find the objects in an image, video or RGB-D frame and keep their IDs across frames, then Jev answers a choice, noul or score about each relevant object (bus colour, pedestrian risk, animal motion). <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · charlesfeng0314 · `Py` · `choice` · `noul` · `score` · call site [`jev_sees/session.py`](https://github.com/CharlesFeng0314/JEV_sees/blob/HEAD/jev_sees/session.py), read by a model 2026-10-24</sub>

- **[jev-agent-browser](https://github.com/forvela/jev-agent-browser)** — Fast, bounded browser agents powered by Jev and agent-browser — typed actions, research, classification, and safe orchestration. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · forvela · `JS` · call site [`src/decision.js`](https://github.com/forvela/jev-agent-browser/blob/HEAD/src/decision.js), read 2026-09-22</sub>

- **[jev-blindspot](https://github.com/jsk4581/jev-blindspot)** — A side-panel assistant that finds the blind spots in your prompts. For Claude Code and Codex CLI. <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · ★10+ · jsk4581 · `TS` · call site [`scripts/gate-tune.mjs`](https://github.com/jsk4581/jev-blindspot/blob/HEAD/scripts/gate-tune.mjs), read 2026-09-24</sub>

- **[jev-calibrate](https://github.com/smkrv/jev-calibrate)** — Calibrate Jev questions against your own labels: tune criteria on labelled examples, confirm on a held-out set, get a verdict per question. Unofficial. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · smkrv · `TS` · call site [`src/client.ts`](https://github.com/smkrv/jev-calibrate/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[jev-chat-for-twitch](https://github.com/ethanplusai/jev-chat-for-twitch)** — Filter any live Twitch chat with Jev: a bring-your-own-key Chrome extension <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · ethanplusai · `JS` · call site [`extension/jev.mjs`](https://github.com/ethanplusai/jev-chat-for-twitch/blob/HEAD/extension/jev.mjs), read 2026-09-22</sub>

- **[jev-cli (jevctl)](https://github.com/Nasrallah-AL/jev-cli)** — Command-line tool (npm jevctl) for typed judgments: verify asks Jev whether evidence supports, contradicts or says nothing about each claim and which item it rests on, and other commands screen for injection, classify, extract, find, rerank, match, route, gate tool calls and compact transcripts. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Nasrallah-AL · `TS` · `choice` · call site [`src/core/verify.ts`](https://github.com/Nasrallah-AL/jev-cli/blob/HEAD/src/core/verify.ts), read by a model 2026-12-04</sub>

- **[jev-code](https://github.com/FrancoisChastel/jev-code)** — Jev, TypeSafe's System One classifier, as a tool inside Claude Code, Codex, Pi, and OpenCode: typed classify, check, score, rank, and ask, plus one-command setup. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · francoischastel · `TS` · call site [`integrations/opencode/jev.ts`](https://github.com/FrancoisChastel/jev-code/blob/HEAD/integrations/opencode/jev.ts), read 2026-09-22</sub>

- **[jev-column-race](https://github.com/goodrahstar/jev-column-race)** — Jev vs Gemini 3.8 Flash: labelling 1,000 app reviews, 4.1× faster and 7× cheaper <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · goodrahstar · `JS` · call site [`lib/racers.mjs`](https://github.com/goodrahstar/jev-column-race/blob/HEAD/lib/racers.mjs), read 2026-09-22</sub>

- **[jev-datafusion](https://github.com/parable-work/jev-datafusion)** — Rust crate that registers Jev as SQL functions in Apache DataFusion: noul, choice, score and a multi-question ask run per row, so one query can score every ticket or route a year of email at warehouse scale. Works with TypeSafe, OpenRouter or any /v1/systemone endpoint. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10+ · parable-work · `Rs` · `noul` · `choice` · `score` · call site [`src/provider.rs`](https://github.com/parable-work/jev-datafusion/blob/HEAD/src/provider.rs), read by a model 2026-11-03</sub>

- **[jev-gmail-ai-spam-filter-and-labeling](https://github.com/ilyamk/jev-gmail-ai-spam-filter-and-labeling)** — Self-hosted AI email classifier for Gmail powered by Jev. Create custom labels, organize your inbox, and filter spam with confidence and cost controls. <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · ilyamk · `JS` · call site [`CODE.gs`](https://github.com/ilyamk/jev-gmail-ai-spam-filter-and-labeling/blob/HEAD/CODE.gs), read 2026-09-24</sub>

- **[jev-ids](https://github.com/jev-sec/jev-ids)** — Blazing-Fast Token-Efficient Intrusion Detection System (IDS) based on TypeSafe's Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · jev-ids · `Py` · call site [`jev_ids/detectors/jev.py`](https://github.com/jev-sec/jev-ids/blob/HEAD/jev_ids/detectors/jev.py), read 2026-09-24</sub>

- **[jev-judge-mcp](https://github.com/PyModel/jev-judge-mcp)** — Typed judgment tools for MCP agents. TypeSafe's Jev model as verify, screen, find, classify, rerank, decide, compare, extract, review, gate, and score: the model judges, policy decides auto, review, or escalate. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · pymodel · `Py` · call site [`src/jev_judge_mcp/domain/questions.py`](https://github.com/PyModel/jev-judge-mcp/blob/HEAD/src/jev_judge_mcp/domain/questions.py), read 2026-09-24</sub>

- **[jev-linkmap](https://github.com/stas4000/jev-linkmap)** — Rebuilds a website's internal links: code crawls the site and shortlists 15 similar pages per page with anchor phrases already in its copy, then one Jev request per page asks, for each target, whether to link (yes/no) and which phrase is the anchor (choice). <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · stas4000 · `Py` · `noul` · `choice` · call site [`jev_linkmap/jev.py`](https://github.com/stas4000/jev-linkmap/blob/HEAD/jev_linkmap/jev.py), read by a model 2026-11-01</sub>

- **[Jev-Mail](https://github.com/vynnlee/jev-mail)** — Gmail inbox classifier that runs on Google Apps Script and is managed from a CLI: for each thread Jev judges whether it needs action, whether it deserves a star and which configured category it belongs to, and the worker labels, stars or archives it. Ambiguous answers stay in the inbox. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · vynnlee · `TS` · `noul` · `choice` · call site [`src/gas/worker.ts`](https://github.com/vynnlee/jev-mail/blob/HEAD/src/gas/worker.ts), read by a model 2026-11-03</sub>

- **[jev-mail-classifier](https://github.com/parth-kp/jev-mail-classifier)** — Classify your inbox with Jev (TypeSafe's System One model) — tag, move, flag, and notify, all config-driven. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · parth-kp · `Py` · call site [`jev_mail/providers/typesafe_direct.py`](https://github.com/parth-kp/jev-mail-classifier/blob/HEAD/jev_mail/providers/typesafe_direct.py), read 2026-09-22</sub>

- **[jev-mcp](https://github.com/blakestone-x/jev-mcp)** — An MCP server exposing classify, score, check, match and screen to any agent.
  <sub>`Plugin` · ★10+ · blakestone-x · `Py` · call site [`jev_mcp/client.py`](https://github.com/blakestone-x/jev-mcp/blob/HEAD/jev_mcp/client.py), read 2026-09-22</sub>

- **[jev-poly-crypto-demo](https://github.com/frankda/jev-poly-crypto-demo)** — A research tool for Polymarket's five-minute BTC Up/Down markets: live market data becomes Jev class scores, independent logic decides, and a dashboard shows it. Paper trading only; it never connects a wallet.
  <sub>`Project` · ★10+ · frankda · `TS` · call site [`scripts/check-jev.ts`](https://github.com/frankda/jev-poly-crypto-demo/blob/HEAD/scripts/check-jev.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-resilience](https://github.com/Vicente-MD/jev-resilience)** — Spring Boot starter for WebFlux: @SemanticCircuitBreaker methods send each emitted body to Jev by default (other decision models or a heuristic are opt-in) as a noul on whether an HTTP 200 hides an error; above the 0.85 default threshold it raises an exception circuit breakers count. Fails open. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · vicente-md · `Java` · `noul` · call site [`src/main/java/ai/jev/resilience/client/JevEvaluationService.java`](https://github.com/Vicente-MD/jev-resilience/blob/HEAD/src/main/java/ai/jev/resilience/client/JevEvaluationService.java), read by a model 2026-12-09</sub>

- **[jev-sift](https://github.com/kbhuw/jev-sift)** — Classify first. Read selectively. A portable agent plugin and MCP tool for batch text classification. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · kbhuw · `JS` · call site [`dist/server.mjs`](https://github.com/kbhuw/jev-sift/blob/HEAD/dist/server.mjs), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-skip](https://github.com/valentynkit/jev-skip)** — Skips video sponsor segments by reading the captions and deciding at watch time.
  <sub>`Project` · ★10+ · valentynkit · `TS` · call site [`lib/jev.ts`](https://github.com/valentynkit/jev-skip/blob/HEAD/lib/jev.ts), read 2026-09-22</sub>

- **[jev-trader](https://github.com/buberlo/jev-trader)** — Paper-trading market-making system that asks Jev six judgments in one call per 300 ms block: market regime and direction (choice), whether flow is toxic and liquidity thin (yes/no), how good quoting conditions are and how urgent cutting inventory is (score). Code applies policy and risk vetoes. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · buberlo · `Py` · `choice` · `noul` · `score` · call site [`src/jev_trader/judgment/client.py`](https://github.com/buberlo/jev-trader/blob/HEAD/src/jev_trader/judgment/client.py), read by a model 2026-10-31 · ⚠ `one commit`</sub>

- **[jev-tree](https://github.com/reachjalil/jev-tree)** — Recursive Jev choice over a taxonomy. Select from more than 255 options without breaking TypeSafe Jev's choice cap. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · reachjalil · `TS` · call site [`benchmarks/run.mjs`](https://github.com/reachjalil/jev-tree/blob/HEAD/benchmarks/run.mjs), read 2026-09-22</sub>

- **[jev-ultralightspeed](https://github.com/collapseindex/jev-ultralightspeed)** — Answers one question over a pile of text — tickets, reviews, logs — by packing many items into each request, and reports 32x the throughput of one request per item at 41% lower cost.
  <sub>`Project` · ★10+ · collapseindex · `Py` · call site [`src/jev_ultralightspeed/_settings.py`](https://github.com/collapseindex/jev-ultralightspeed/blob/HEAD/src/jev_ultralightspeed/_settings.py), read 2026-09-24 · ⚠ `unverified claims`</sub>

- **[Jev_Ontology](https://github.com/dagfinndybvig/Jev_Ontology)** — Trying to combine Jev with ontology <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · dagfinndybvig · `Py` · call site [`mvp_jev_ontology.py`](https://github.com/dagfinndybvig/Jev_Ontology/blob/HEAD/mvp_jev_ontology.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev_stock](https://github.com/sosopop/jev_stock)** — An experimental JEV-powered framework for forecasting short-term stock price direction from structured market data. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · sosopop · `Py` · call site [`jev_hk_predict.py`](https://github.com/sosopop/jev_stock/blob/HEAD/jev_hk_predict.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jevbench](https://github.com/dhruvmehra/jevbench)** — Small reproducible benchmark of Jev as a text classifier: one choice question per example over three public datasets, against the open Laya model, a small and a frontier LLM, fine-tuned DistilBERT and zero-shot BART, reporting accuracy, macro-F1, calibration, latency, throughput and cost. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · dhruvmehra · `Py` · `choice` · call site [`src/jevbench/classifiers/jev.py`](https://github.com/dhruvmehra/jevbench/blob/HEAD/src/jevbench/classifiers/jev.py), read by a model 2026-11-28</sub>

- **[JevBystander](https://github.com/Nisaka520/JevBystander)** — An Android accessibility reader for WeChat: it only reads the screen and pops three toasts — intent, emotion, urgency, a suggestion — and never writes or sends a reply. No third-party dependencies; an 861 KB APK.
  <sub>`Project` · ★10+ · nisaka520 · `Kt` · call site [`app/src/main/java/io/github/nisaka520/jevbystander/JevHttp.kt`](https://github.com/Nisaka520/JevBystander/blob/HEAD/app/src/main/java/io/github/nisaka520/jevbystander/JevHttp.kt), read 2026-09-24</sub>

- **[jevclip](https://github.com/cclank/jevclip)** — Cuts video from its subtitles: Jev reads each ~20-second segment and answers five questions (which of eight kinds of talk it is, information density 0–3, unfounded claims, whether it stands alone, whether it fits your focus); code keeps, ranks and cuts a 3-minute highlight and a trimmed full cut. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · cclank · `Py` · `choice` · `score` · `noul` · call site [`jevclip/jev.py`](https://github.com/cclank/jevclip/blob/HEAD/jevclip/jev.py), read by a model 2026-10-31</sub>

- **[jevcut](https://github.com/VBS2004/jevcut)** — Turns a long video into ranked short clips: code lists every place a clip could start or end, and Jev only judges the clip each candidate edge would make, with nouls on whether it starts or ends mid-thought, stands alone or is an ad, choices among candidates and scores for how it holds attention. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · VBS2004 · `Py` · `noul` · `choice` · `score` · call site [`src/jevcut/backends.py`](https://github.com/VBS2004/jevcut/blob/HEAD/src/jevcut/backends.py), read by a model 2026-11-09</sub>

- **[jevernetes](https://github.com/sunil-sadasivan/jevernetes)** — Live Kubernetes log analysis, contextual investigation, and agent handoff powered by Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · sunil-sadasivan · `Go` · call site [`internal/provider/provider.go`](https://github.com/sunil-sadasivan/jevernetes/blob/HEAD/internal/provider/provider.go), read by a model 2026-11-05</sub>

- **[jeveryword](https://github.com/jkrup/jeveryword)** — Text extraction with Jev: field extraction, PII detection and exact quotes, built on TypeSafe's Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · jkrup · `JS` · call site [`src/client.mjs`](https://github.com/jkrup/jeveryword/blob/HEAD/src/client.mjs), read 2026-09-22</sub>

- **[Jevflake](https://github.com/KranzL/Jevflake)** — dbt package (with a Terraform module) that lets Snowflake ask Jev about table rows: it sets up external access to api.typesafe.ai and creates SQL functions jev_noul, jev_choice, jev_score and jev_ask, plus dbt macros and tests so answers are stored once, reused and checked. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10+ · KranzL · `Py` · `noul` · `choice` · `score` · call site [`macros/setup/handler.sql`](https://github.com/KranzL/Jevflake/blob/HEAD/macros/setup/handler.sql), read by a model 2026-11-02</sub>

- **[jevframe](https://github.com/ktaletsk/jevframe)** — Semantic AI for pandas and Polars: classify text, analyze sentiment, and score DataFrame rows with natural-language questions and full probabilities using TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · ktaletsk · `Py` · call site [`src/jevframe/_engine.py`](https://github.com/ktaletsk/jevframe/blob/HEAD/src/jevframe/_engine.py), read 2026-09-22</sub>

- **[jevgraph](https://github.com/chenmingtang830/jevgraph)** — Evidence-backed knowledge graph construction with typed Jev relation decisions <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · chenmingtang830 · `Py` · call site [`src/jevgraph/benchmark.py`](https://github.com/chenmingtang830/jevgraph/blob/HEAD/src/jevgraph/benchmark.py), read 2026-09-22</sub>

- **[jevintegration for SAP Commerce](https://github.com/emenowicz/jev-sap-commerce)** — SAP Commerce extension: Jev answers four nouls per product review (abusive, spam, personal data, on topic) so code approves or rejects only past your thresholds, and choices suggest categories, level by level down the tree, and attribute values; anything unsure stays with a person. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · emenowicz · `Java` · `noul` · `choice` · call site [`jevintegration/src/org/jevintegration/JevClient.java`](https://github.com/emenowicz/jev-sap-commerce/blob/HEAD/jevintegration/src/org/jevintegration/JevClient.java), read by a model 2026-11-08</sub>

- **[JevIntent](https://github.com/Nisaka520/JevIntent)** — A WeChat plugin (FkWeChat): long-press a message to analyse its intent, emotion and a suggested reply stance, shown only as a local hint the sender never sees.
  <sub>`Project` · ★10+ · nisaka520 · `Java` · call site [`main.java`](https://github.com/Nisaka520/JevIntent/blob/HEAD/main.java), read 2026-09-24</sub>

- **[Jevline](https://github.com/tsale/jevline)** — Scopes an incident from security telemetry: from one confirmed-malicious process, it asks Jev of every process, account, host, address or domain the logs link to whether it belongs to the same incident, and follows what joins round by round. Answers near the threshold are marked for analyst review. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · tsale · `TS` · `noul` · call site [`engine/src/jev.ts`](https://github.com/tsale/jevline/blob/HEAD/engine/src/jev.ts), read by a model 2026-10-31</sub>

- **[jevlogs](https://github.com/reachjalil/jevlogs)** — Open-source Jev log triage for OpenTelemetry. Score the signal before expensive LLM analysis. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · reachjalil · `JS` · call site [`benchmarks/pager/run-jev-v2.mjs`](https://github.com/reachjalil/jevlogs/blob/HEAD/benchmarks/pager/run-jev-v2.mjs), read 2026-09-22</sub>

- **[jevotron](https://github.com/ai4curation/jevotron)** — Command-line field-level anomaly detection for CSV, JSON, text, SQLite and DuckDB: Jev labels each field of each entry NORMAL or ANOMALY, or with your own classes, given optional guidance and exemplars, and the output is a review queue sorted by confidence. SQLite caching reuses past answers. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · ai4curation · `Py` · `choice` · call site [`src/jevotron/client.py`](https://github.com/ai4curation/jevotron/blob/HEAD/src/jevotron/client.py), read by a model 2026-11-03</sub>

- **[Jevstiller](https://github.com/tomerglick57/Jevstiller)** — Proxy in front of a repeated Jev classification call: it forwards to Jev at first, trains a small local model on Jev's own answers and probabilities, and answers locally once it agrees with Jev on held-out traffic. The author reports 61.7% of Banking77 answered locally at 99.4% agreement. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · tomerglick57 · `Py` · `choice` · `noul` · call site [`jevstiller/teachers/jev.py`](https://github.com/tomerglick57/Jevstiller/blob/HEAD/jevstiller/teachers/jev.py), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[jgrep (npm: jevgrep)](https://github.com/kyu1204/jgrep)** — grep for what code does: one Noul per code chunk, diff hunk or CSV row, printed as file:line hits with probabilities. --diff gates a PR in CI on a rule written in English (exit 0 match / 1 clean / 2 error); --tests lists the test files a diff can affect.
  <sub>`Project` · ★10+ · kyu1204 · `TS` · `noul` · `choice` · `score` · call site [`src/providers.ts`](https://github.com/kyu1204/jgrep/blob/HEAD/src/providers.ts), read 2026-09-23 · ⚠ `unverified claims` `self-submitted`</sub>

- **[krasivo-jev](https://github.com/SergeyBazhmin/krasivo-jev)** — Datasets and training code for open System One models (Qwen3.5-2B with LoRA and a pointer head, trained on 100 Hugging Face datasets), plus an evaluation that asks hosted Jev the same test rows, one choice or noul question each, as the reference for accuracy, NLL and calibration. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · SergeyBazhmin · `Py` · `choice` · `noul` · call site [`src/jev_model/typesafe/client.py`](https://github.com/SergeyBazhmin/krasivo-jev/blob/HEAD/src/jev_model/typesafe/client.py), read by a model 2026-11-13 · ⚠ `no licence` `vendor numbers`</sub>

- **[Laser](https://github.com/iyassr/omarchy-laser)** — Focus-mode plugin for Omarchy and Hyprland on Linux: for each screen it asks Jev whether what is on it serves the task you declared (a noul) and which kind of activity it is (a choice), and when you drift it escalates from a red dot to a nudge, a red edge, a haze, then closing the tab. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · iyassr · `Py` · `noul` · `choice` · call site [`laser/jev.py`](https://github.com/iyassr/omarchy-laser/blob/HEAD/laser/jev.py), read by a model 2026-11-07</sub>

- **[laya-opencv](https://github.com/uu889/laya-opencv)** — Local workbench and installer (Windows, Linux) for decision models. Inspection recipes turn OpenCV measurements into rule checks, then ask Choice, Noul and Score questions of local Laya, TypeSafe's Jev or aiask.me; disagreements and low-confidence answers are flagged for review. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · uu889 · `Py` · `choice` · `noul` · `score` · call site [`app/launcher.py`](https://github.com/uu889/laya-opencv/blob/HEAD/app/launcher.py), read by a model 2026-11-05</sub>

- **[lkclean](https://github.com/stefw/lkclean)** — Chrome extension that cleans up your LinkedIn feed: hides engagement bait, self-promo and off-topic posts using Jev, TypeSafe AI's typed classification model — and explains every decision. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · stefw · `TS` · call site [`src/jev.ts`](https://github.com/stefw/lkclean/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[local-jev](https://github.com/amithgc/local-jev)** — A local, offline System One server compatible with TypeSafe's Jev API. It answers typed yes/no, category and score questions with small open models. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · amithgc · `Py` · call site [`src/local_jev/ui/app.js`](https://github.com/amithgc/local-jev/blob/HEAD/src/local_jev/ui/app.js), read 2026-09-22</sub>

- **[Natural Language Logic Interpreter](https://github.com/narphorium/nl-logic-interpreter)** — Step-through logic interpreter for facts and rules in plain English: it proves goals by SLD resolution as Prolog does, but Jev does the unification, with a choice on how two sentences relate, nouls on whether they state the same fact and choices that bind each variable to a phrase. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · narphorium · `TS` · `choice` · `noul` · call site [`src/server/aiUnifier.ts`](https://github.com/narphorium/nl-logic-interpreter/blob/HEAD/src/server/aiUnifier.ts), read by a model 2026-11-08</sub>

- **[Onion or Not?](https://github.com/andrisgauracs/onion-or-not)** — Web demo that asks whether a headline is satire from The Onion or real news, and shows three answers side by side with their confidence: Jev through the official Python SDK, Qwen3-8B read out by AnyJev, and the same Qwen3-8B without correction. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · andrisgauracs · `Py` · `choice` · call site [`onion_or_not/models.py`](https://github.com/andrisgauracs/onion-or-not/blob/HEAD/onion_or_not/models.py), read by a model 2026-12-11 · ⚠ `one commit`</sub>

- **[OpenJev for opencode](https://github.com/darwintechlab/openjev)** — opencode plugin that gives the agent Jev as tools (jev_choice, jev_noul, jev_score, jev_ask) for the small decisions it would otherwise ask an LLM, such as whether a command is safe or which team gets a ticket. Each answer comes with a gate that acts when confident and escalates when not. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · darwintechlab · `TS` · `choice` · `noul` · `score` · call site [`src/client.ts`](https://github.com/darwintechlab/openjev/blob/HEAD/src/client.ts), read by a model 2026-11-13</sub>

- **[Parallax](https://github.com/zilize/parallax-dsh)** — DeepSeek Harness plugin for finding the arXiv papers on a topic in a local SQLite corpus: the agent recalls by keyword and combines sets, then Jev screens each paper against the inclusion criteria with a noul (kept at p ≥ 0.5) and sorts papers into topics with nouls or a choice. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · zilize · `TS` · `noul` · `choice` · call site [`src/sets/jev.ts`](https://github.com/zilize/parallax-dsh/blob/HEAD/src/sets/jev.ts), read by a model 2026-11-06</sub>

- **[patrol-jev](https://github.com/patrol-jev/patrol-jev)** — Web app for Korean district-office street patrols: photos go in and a patrol log comes out as text or an .hwpx file. Claude or OpenAI turns each photo into text; Jev files it under one of four log sections, reads whether an address plate shows and judges whether two photos are the same spot. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · patrol-jev · `TS` · `choice` · `noul` · call site [`src/core/jev.ts`](https://github.com/patrol-jev/patrol-jev/blob/HEAD/src/core/jev.ts), read by a model 2026-11-02 · ⚠ `3rd-party key`</sub>

- **[pg_typesafe](https://github.com/giuliosmall/pg_typesafe)** — Pre-alpha PostgreSQL extension for TypeSafe AI (Jev) categorical classification <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · giuliosmall · `C` · call site [`sql/typesafe.sql`](https://github.com/giuliosmall/pg_typesafe/blob/HEAD/sql/typesafe.sql), read 2026-09-22</sub>

- **[Sales Copilot](https://github.com/felipearian/playbook-sales-copilot)** — Copilot for sales calls: on every utterance it asks Jev about 37 questions in one request and updates the live probability of closing, the stage of the call and the next best play from a 15-move playbook with a suggested line. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · felipenunes07 · `Py` · `noul` · `choice` · `score` · call site [`copilot/jev_client.py`](https://github.com/felipearian/playbook-sales-copilot/blob/HEAD/copilot/jev_client.py), read by a model 2026-12-18 · ⚠ `no licence`</sub>

- **[SemDecide](https://github.com/sharziki/semdecide)** — Jev as a command-line tool: classify, score and filter straight from a shell, for crawlers, CI and data pipelines.
  <sub>`Plugin` · ★10+ · `Py` · `sh` · `choice` · `score` · `noul` · call site [`src/reflex_guard/providers/typesafe.py`](https://github.com/sharziki/semdecide/blob/HEAD/src/reflex_guard/providers/typesafe.py), read 2026-09-22</sub>

- **[sharp](https://github.com/tshmieldev/sharp)** — Filter your X.com feed with Jev or any LLM <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · tshmieldev · `TS` · call site [`src/common/settings.ts`](https://github.com/tshmieldev/sharp/blob/HEAD/src/common/settings.ts), read 2026-09-24</sub>

- **[sift](https://github.com/bohutang/sift)** — Chrome extension that labels every post on X (Substance · Humor · Chit-chat · Promo · Junk · AI-written) with TypeSafe Jev, and hides the ones you don't want. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · bohutang · `JS` · call site [`background.js`](https://github.com/bohutang/sift/blob/HEAD/background.js), read 2026-09-22</sub>

- **[Slop Filter](https://github.com/adamnroman/slop-filter)** — Chrome and Firefox extension that hides AI-written posts and comments on X, LinkedIn, Reddit and YouTube: Jev answers 30 narrow yes/no questions about how each text is written, code counts punctuation and stock words, and weights fitted to your own labels combine them into one score. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · adamnroman · `JS` · `noul` · call site [`src/jev-client.js`](https://github.com/adamnroman/slop-filter/blob/HEAD/src/jev-client.js), read by a model 2026-11-01</sub>

- **[TRA](https://github.com/bijectivelabs/bitra)** — Crypto trading desk with deterministic execution. Before a rule's new entry its event guard asks Jev about recent headlines: the event's kind as a choice in two orders, nouls on whether it concerns the asset and the market, and a noul screening machine-addressed instructions. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · bijectivelabs · `Py` · `choice` · `noul` · call site [`src/trading_research_agents/llm/providers/typesafe.py`](https://github.com/bijectivelabs/bitra/blob/HEAD/src/trading_research_agents/llm/providers/typesafe.py), read by a model 2026-11-12</sub>

- **[typesafe-adblock](https://github.com/realZachi/typesafe-adblock)** — A Chrome extension that asks whether a DOM element is an advert.
  <sub>`Project` · ★10+ · realzachi · `JS` · call site [`src/typesafe.js`](https://github.com/realZachi/typesafe-adblock/blob/HEAD/src/typesafe.js), read 2026-09-22 · ⚠ `one commit`</sub>

- **[VerdictAD](https://github.com/sgstq0811/VerdictAD-Jev-AD)** — Training-free few-shot industrial anomaly detection: Cloudflare's open Jev-style model Clef-Flash 9B answers noul questions on whether a query image and its local windows show a defect against a few normal references, and the probabilities reweight an existing detector's image score and anomaly map. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · sgstq0811 · `Py` · `noul` · cited file [`verdictad/decider.py`](https://github.com/sgstq0811/VerdictAD-Jev-AD/blob/HEAD/verdictad/decider.py), read by a model 2026-11-05 · ⚠ `not Jev itself` `AI-written` `self-submitted`</sub>

- **[vibecheck](https://github.com/jlowin/vibecheck)** — Python library that turns System One calls into plain values: check (yes/no), classify (one option), label (every option that applies) and score, with thresholds, an unsure answer and batching of several questions about the same data. Works against TypeSafe or any compatible server. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · jlowin · `Py` · `noul` · call site [`src/vibecheck/backends.py`](https://github.com/jlowin/vibecheck/blob/HEAD/src/vibecheck/backends.py), read by a model 2026-10-24 · ⚠ `no licence`</sub>

- **[wechat-jev-assistant](https://github.com/yushen100/wechat-jev-assistant)** — A Windows WeChat conversation assistant: reads chats locally, redacts them, has TypeSafe Jev judge them, and keeps an encrypted history.
  <sub>`Project` · ★10+ · yushen100 · `Py` · call site [`src/wechat_jev/typesafe_client.py`](https://github.com/yushen100/wechat-jev-assistant/blob/HEAD/src/wechat_jev/typesafe_client.py), read 2026-09-24</sub>

- **[x-filter](https://github.com/dfolloni82/x-filter)** — Chrome extension that cleans up your X timeline: you write what you want to see and what you don't, Jev answers yes/no questions about each post against those rules, and posts that fail collapse into one discreet line you can click to open. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · dfolloni82 · `JS` · `noul` · call site [`src/background.js`](https://github.com/dfolloni82/x-filter/blob/HEAD/src/background.js), read by a model 2026-12-25</sub>

- **[x-scanner](https://github.com/oso95/x-scanner)** — Chrome extension that labels every post you scroll past on X with typed Jev judgments and a live cost counter <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · oso95 · `TS` · call site [`src/shared/jev.ts`](https://github.com/oso95/x-scanner/blob/HEAD/src/shared/jev.ts), read 2026-09-22</sub>

- **[xscout](https://github.com/ethan-ab/xscout-jev)** — Watches X for the updates that matter to one profile: Jev classifies each post's topic and speaker, checks exclusions, scores significance and relevance and picks the actions that apply, then deterministic rules add momentum and send big, trending or notable alerts to Slack with a drafting prompt. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · ethan-ab · `TS` · `choice` · `noul` · `score` · call site [`src/jev.ts`](https://github.com/ethan-ab/xscout-jev/blob/HEAD/src/jev.ts), read by a model 2026-11-04 · ⚠ `3rd-party key`</sub>

- **[xtags](https://github.com/manifoldor/xtags)** — 在 X 的时间线上，给每条帖子标出它想让你干什么。判断来自 Jev，一个只返回概率、不生成文本的模型。 <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · manifoldor · `JS` · call site [`extension/service.js`](https://github.com/manifoldor/xtags/blob/HEAD/extension/service.js), read 2026-09-22</sub>

- **[弦外之音 JevGuide](https://github.com/nisaka520/jevguide)** — Android accessibility app that reads a WeChat chat on screen and asks Jev eight questions in one request: the other person's intent, emotion and urgency, whether a reply is needed or risky, what to do, which reply style fits, and a relationship-progress score. A chat model drafts three replies. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · nisaka520 · `Kt` · `choice` · `score` · `noul` · call site [`app/src/main/java/io/github/nisaka520/jevguide/Prompt.kt`](https://github.com/nisaka520/jevguide/blob/HEAD/app/src/main/java/io/github/nisaka520/jevguide/Prompt.kt), read by a model 2026-10-31 · ⚠ `3rd-party key`</sub>

- **[言外 Yanwai](https://github.com/yirc99/yanwai)** — LSPosed/Xposed module for WeChat on Android: for a chat message and its context it asks Jev, in two rounds of `choice` questions, the sender's emotion (ten options), the chat scene and what reply the conversation is waiting for; an LLM then drafts replies or new topics. It never sends messages. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · yirc99 · `Kt` · `choice` · call site [`app/src/main/java/dev/jev/wechatmood/analysis/JevProtocol.kt`](https://github.com/yirc99/yanwai/blob/HEAD/app/src/main/java/dev/jev/wechatmood/analysis/JevProtocol.kt), read by a model 2026-10-30 · ⚠ `no licence` `3rd-party key`</sub>

- **[actual-jev](https://github.com/acifani/actual-jev)** — CLI that categorizes uncategorized Actual Budget transactions: for each one it asks Jev which of the budget's categories fits, with past categorized transactions as examples, and applies answers above a confidence threshold. A dry run previews the suggestions. <sub>(written by a model)</sub>
  <sub>`Integration` · acifani · `TS` · `choice` · call site [`src/classifier.ts`](https://github.com/acifani/actual-jev/blob/HEAD/src/classifier.ts), read by a model 2026-12-14</sub>

- **[agent-fastpath](https://github.com/abhishekswe/agent-fastpath)** — Jev MCP server: a decision layer for coding agents, built on TypeSafe Jev (System One model). Ship gates, risk checks, file triage that keeps files out of context, and a safe headless browser, with calibrated confidence. For Claude Code, Codex, Cursor. <sub>(upstream description)</sub>
  <sub>`Plugin` · abhishekswe · `TS` · call site [`packages/provider-typesafe/src/client.ts`](https://github.com/abhishekswe/agent-fastpath/blob/HEAD/packages/provider-typesafe/src/client.ts), read 2026-09-22</sub>

- **[agentmailguard](https://github.com/ivanrvpereira/agentmailguard)** — Daemon between an AI agent and Microsoft 365 or Gmail mail and calendars: Jev screens every message for prompt injection and account-security mail with yes/no questions before the agent sees it, can pick a folder with a choice question, and a policy runs, holds or refuses each write. <sub>(written by a model)</sub>
  <sub>`Project` · ivanrvpereira · `Go` · `noul` · `choice` · call site [`internal/screening/screening.go`](https://github.com/ivanrvpereira/agentmailguard/blob/HEAD/internal/screening/screening.go), read by a model 2026-12-23</sub>

- **[agi-jev-containment](https://github.com/carlosedm10/agi-jev-containment)** — AGI JEV Detection — local AI agent monitor: chain-level malicious-agent detection (TypeSafe Jev + Sentinel), escalate-only L1–L5 containment, Neo4j forensics, AngryRobot dashboard. HackSpain 2026. <sub>(upstream description)</sub>
  <sub>`Project` · carlosedm10 · `Py` · call site [`backend/app/classification/jev.py`](https://github.com/carlosedm10/agi-jev-containment/blob/HEAD/backend/app/classification/jev.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[ai-playlist-bucketer](https://github.com/gdsmith1/ai-playlist-bucketer)** — Sorts a playlist export into genre buckets: it groups albums by Last.fm tags into suggested buckets, then asks Jev how well each album fits each bucket you keep or write yourself, one score question per bucket, and writes one CSV per bucket plus a dashboard. <sub>(written by a model)</sub>
  <sub>`Project` · gdsmith1 · `Py` · `score` · call site [`bucketer/jev.py`](https://github.com/gdsmith1/ai-playlist-bucketer/blob/HEAD/bucketer/jev.py), read by a model 2026-12-26 · ⚠ `no licence`</sub>

- **[anofox-decide](https://github.com/DataZooDE/anofox-decide)** — DuckDB extension that asks decision models from SQL: noul, choice and score functions run over table rows concurrently, and decide_answers sends several questions about one text in a single request. Jev on TypeSafe is one of its remote providers. <sub>(written by a model)</sub>
  <sub>`Plugin` · DataZooDE · `C++` · `noul` · `choice` · `score` · call site [`src/decide_remote.cpp`](https://github.com/DataZooDE/anofox-decide/blob/HEAD/src/decide_remote.cpp), read by a model 2026-11-17</sub>

- **[Antibait](https://github.com/mormonnegro/antibait)** — Chrome and Brave extension that hides ragebait and clickbait on X, Reddit, YouTube and other sites: Jev answers four to six yes/no questions about each post's tone plus a topic choice, and a small personal filter on local embeddings learns from what you mark. <sub>(written by a model)</sub>
  <sub>`Project` · mormonnegro · `JS` · `noul` · `choice` · call site [`src/lib/jev.js`](https://github.com/mormonnegro/antibait/blob/HEAD/src/lib/jev.js), read by a model 2026-12-25 · ⚠ `no licence`</sub>

- **[astrbot_plugin_jev](https://github.com/czyczy23/astrbot_plugin_jev)** — Fork of an AstrBot group-chat plugin that asks a System One decision model, before the bot joins a conversation, whether it is worth speaking (noul), how relevant the topic is (score) and how to join in (choice). Jev answers when the provider is OpenRouter. <sub>(written by a model)</sub>
  <sub>`Plugin` · czyczy23 · `Py` · `noul` · `score` · `choice` · call site [`utils/systemone_judge.py`](https://github.com/czyczy23/astrbot_plugin_jev/blob/HEAD/utils/systemone_judge.py), read by a model 2026-11-20</sub>

- **[AutoLaya](https://github.com/DreamBlooms/Jev-AutoLaya)** — Local web workspace for building domain decision models: an LLM generates domain text, Jev as the teacher labels it with the choice, noul and score questions you define, people review the labels, and the frozen set trains a Laya or GLiNER model you evaluate and deploy yourself. <sub>(written by a model)</sub>
  <sub>`Project` · DreamBlooms · `Py` · `choice` · `score` · `noul` · call site [`backend/app/services/teachers/jev.py`](https://github.com/DreamBlooms/Jev-AutoLaya/blob/HEAD/backend/app/services/teachers/jev.py), read by a model 2026-12-01</sub>

- **[Awesome Jev — Verified](https://github.com/punk2898/awesome-jev-verified)** — A curated list of open-source Jev projects, each linked to the line of code that calls Jev; its classify script sends each listed repository to Jev through the Vercel AI Gateway with a choice of category, nouls on whether it really uses Jev and is reusable, and a score of maturity. <sub>(written by a model)</sub>
  <sub>`Project` · punk2898 · `JS` · `choice` · `noul` · `score` · call site [`scripts/classify.mjs`](https://github.com/punk2898/awesome-jev-verified/blob/HEAD/scripts/classify.mjs), read by a model 2026-12-17</sub>

- **[Basura Vision](https://github.com/sipelepis/basura-vision)** — Windows app and pipeline that finds waste in video and sorts each item into the four bins Philippine law requires: a local detector or Jev's own box search proposes regions, and Jev checks each crop is a separate solid object and picks its material, asked in two option orders. <sub>(written by a model)</sub>
  <sub>`Project` · sipelepis · `JS` · `choice` · `noul` · call site [`src/questions.js`](https://github.com/sipelepis/basura-vision/blob/HEAD/src/questions.js), read by a model 2026-11-30 · ⚠ `no licence` `vendor numbers`</sub>

- **[BotStory](https://github.com/Incluwin/BotStory)** — A MapleStory v83 server whose autonomous companions, residents and citizens can ask Jev for optional typed judgments: the intent of chat no classifier matched, replies to trade offers and party-quest questions, the Director's next action and training map, new character names and player reports. <sub>(written by a model)</sub>
  <sub>`Project` · Incluwin · `Java` · `choice` · `noul` · `score` · call site [`src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java`](https://github.com/Incluwin/BotStory/blob/HEAD/src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java), read by a model 2026-12-31</sub>

- **[btc-jev-signal](https://github.com/WebGrga/btc-jev-signal)** — Experimental multi-horizon BTC signal generator using TypeSafe Jev probabilities and Binance market data. <sub>(earlier upstream description)</sub>
  <sub>`Project` · webgrga · `TS` · call site [`src/experiment-jev.ts`](https://github.com/WebGrga/btc-jev-signal/blob/HEAD/src/experiment-jev.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[btx-skill-jev-judge](https://github.com/bitranox/btx-skill-jev-judge)** — Claude Code plugin with one skill, jev-judge: when the same judgment repeats over many items, such as labelling 600 support tickets, Claude hands it to Jev through a tested command-line tool that asks each item a noul, choice or score instead of reading every item into its own context. <sub>(written by a model)</sub>
  <sub>`Plugin` · bitranox · `Py` · `noul` · `choice` · `score` · call site [`src/btx_skill_jev_judge/adapters/jev/client.py`](https://github.com/bitranox/btx-skill-jev-judge/blob/HEAD/src/btx_skill_jev_judge/adapters/jev/client.py), read by a model 2026-11-25</sub>

- **[c9r plugins (browser-check, soft-lint)](https://github.com/c9r-dev/plugins)** — Claude Code and Codex plugins that use Jev as their classifier: browser-check runs a plain-English checklist in a real browser, asking which element each step means (choice) and whether each check holds (noul); soft-lint asks yes/no rules about the lines a diff adds. <sub>(written by a model)</sub>
  <sub>`Plugin` · c9r-dev · `TS` · `choice` · `noul` · call site [`shared/classifier.ts`](https://github.com/c9r-dev/plugins/blob/HEAD/shared/classifier.ts), read by a model 2026-11-13</sub>

- **[Call Coach](https://github.com/byrondarlison/call-coach)** — Live checklist for interviews and discovery calls on a Mac. After each transcribed turn Jev chooses which listed question was asked, asks nouls for whether each question is answered and whether an answer is worth a follow-up, and notices when the call is wrapping up. <sub>(written by a model)</sub>
  <sub>`Project` · byrondarlison · `Py` · `Swift` · `noul` · `choice` · call site [`callcoach/jev.py`](https://github.com/byrondarlison/call-coach/blob/HEAD/callcoach/jev.py), read by a model 2026-11-22</sub>

- **[candidate-experience-benchmark](https://github.com/adambkovacs/candidate-experience-benchmark)** — Benchmark of 60 synthetic candidate reviews, each with four choice judgments (sentiment, whether follow-up is needed, whether a serious concern is reported, testimonial potential), run on pinned hosted Jev against other decision models and general LLMs. <sub>(written by a model)</sub>
  <sub>`Benchmark` · adambkovacs · `Py` · `choice` · call site [`scripts/jev_benchmark.py`](https://github.com/adambkovacs/candidate-experience-benchmark/blob/HEAD/scripts/jev_benchmark.py), read by a model 2026-11-14</sub>

- **[classifier-bench](https://github.com/CMaintz/classifier-bench)** — Head-to-head benchmark of fast typed classifiers against LLMs: it sends the same 2,321 labeled cases across 31 tasks to Jev, OpenAI Decisions, Cloudflare Clef, Microsoft-Decision-1 and Claude models and reports latency tails, reliability, cost and calibration with confidence intervals. <sub>(written by a model)</sub>
  <sub>`Benchmark` · CMaintz · `Py` · `choice` · `score` · `noul` · call site [`src/classifier_bench/classifiers.py`](https://github.com/CMaintz/classifier-bench/blob/HEAD/src/classifier_bench/classifiers.py), read by a model 2026-12-30</sub>

- **[Clefmail for Google Cloud](https://github.com/dctanner/clefmail-gcloud)** — Self-hosted Gmail sorter on Google Cloud: for each new message it asks a decision model a choice question over your routes, such as a filing label, keep in inbox, suspected phishing or a sender check, and files, archives or holds the mail; Jev is one of three models you can pick. <sub>(written by a model)</sub>
  <sub>`Project` · dctanner · `TS` · `choice` · call site [`src/classifier.ts`](https://github.com/dctanner/clefmail-gcloud/blob/HEAD/src/classifier.ts), read by a model 2026-12-08 · ⚠ `no licence`</sub>

- **[Codex Decision](https://github.com/elhaus-tools/Codex-Decision)** — VS Code extension for Codex that asks a decision model, one noul per line, whether each line of a long tool output holds a finding the task needs, then shortens the output and links the original. Its MCP tools also score context candidates, classify test failures and check completion claims. <sub>(written by a model)</sub>
  <sub>`Plugin` · philippelhaus · `Rs` · `noul` · `score` · `choice` · call site [`rust/decision/src/provider.rs`](https://github.com/elhaus-tools/Codex-Decision/blob/HEAD/rust/decision/src/provider.rs), read by a model 2026-11-21</sub>

- **[ComfyUI System One](https://github.com/dante01yoon/ComfyUI-SystemOne)** — ComfyUI custom nodes that branch a workflow on a typed judgement, such as which style a prompt wants, whether it is too graphic for children or whether it names a real person, with one dropdown switching the backend between Jev, Laya and Cloudflare's Clef. <sub>(written by a model)</sub>
  <sub>`Plugin` · dante01yoon · `Py` · `choice` · `noul` · `score` · call site [`systemone/backends.py`](https://github.com/dante01yoon/ComfyUI-SystemOne/blob/HEAD/systemone/backends.py), read by a model 2026-11-11</sub>

- **[Component Charades](https://github.com/southleft/component-charades)** — Taboo-style game for design systems: you describe a UI component without its banned words, and as you type Jev ranks all 135 components with a choice, judges with yes/no questions whether the description is vague and what it covers, and buzzes in above 0.85 confidence. <sub>(written by a model)</sub>
  <sub>`Project` · southleft · `TS` · `choice` · `noul` · `score` · call site [`src/lib/jev/questions.ts`](https://github.com/southleft/component-charades/blob/HEAD/src/lib/jev/questions.ts), read by a model 2026-12-01 · ⚠ `no licence`</sub>

- **[Conjevture](https://github.com/nibzard/conjevture)** — TypeScript and Python library that computes the probability that a Boolean rule holds from uncertain judgments and declared dependencies. Its browser game asks Jev noul questions, or one status choice, about messy repair reports and combines the answers to decide when to dispatch drones. <sub>(written by a model)</sub>
  <sub>`Project` · nibzard · `JS` · `noul` · `choice` · call site [`examples/signal-workshop/provider.mjs`](https://github.com/nibzard/conjevture/blob/HEAD/examples/signal-workshop/provider.mjs), read by a model 2026-12-02</sub>

- **[CourtVision](https://github.com/aiden-guan/courtvision)** — Turns single-camera basketball video into plays, possessions and box scores on a Mac from the pixels alone; optional Jev play context asks the play type (choice), whether a possession summary is clear and a play a highlight (nouls) and how much was at stake (score) to steer the commentary. <sub>(written by a model)</sub>
  <sub>`Project` · aiden-guan · `Py` · `choice` · `noul` · `score` · call site [`courtvision/decision/client.py`](https://github.com/aiden-guan/courtvision/blob/HEAD/courtvision/decision/client.py), read by a model 2026-11-25 · ⚠ `vendor numbers`</sub>

- **[datafusion-jev](https://github.com/hotdata-dev/datafusion-jev)** — Rust crate that adds a prompt_jev function to DataFusion 56 SQL: each text row goes to Jev with a question written in the query and comes back as a probability, a choice from a list, or a score on a scale. The crate handles batching, retries and result types. <sub>(written by a model)</sub>
  <sub>`SDK` · hotdata-dev · `Rs` · call site [`src/udf.rs`](https://github.com/hotdata-dev/datafusion-jev/blob/HEAD/src/udf.rs), read by a model 2026-12-11</sub>

- **[DataJevBench](https://github.com/datajuicer/DataJevBench)** — Benchmark of 500 data-workflow decisions in English and Chinese: which records to keep, which processing plan fits, how good an output is, whether evidence is enough and what to do next. It sends each task to a System One endpoint as one choice or score question and ranks the models. <sub>(written by a model)</sub>
  <sub>`Benchmark` · datajuicer · `Py` · `choice` · `score` · call site [`datajevbench/engines.py`](https://github.com/datajuicer/DataJevBench/blob/HEAD/datajevbench/engines.py), read by a model 2026-12-19</sub>

- **[DecideBench](https://github.com/choyiny/decidebench)** — Benchmark asking whether cheap decision models can make the decisions a frontier LLM gets right: 450 items that Claude Opus solves at 99.3%, scoring 30 decision models on accuracy, cost per decision and latency, and reporting Pareto frontiers instead of a ranking. <sub>(written by a model)</sub>
  <sub>`Benchmark` · choyiny · `Py` · `choice` · call site [`decidebench/systems/jev.py`](https://github.com/choyiny/decidebench/blob/HEAD/decidebench/systems/jev.py), read by a model 2026-12-25</sub>

- **[decidekit](https://github.com/debuffjp/decidekit)** — A decision model that runs in the browser or Node: it picks one of your labels for a text with a confidence, learns from an LLM when unsure, and offers the shape of TypeSafe's SDK (client.systemOne({ state, questions })) for choice questions, so code written for Jev can run locally. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · debuffjp · `TS` · cited file [`src/typesafe.ts`](https://github.com/debuffjp/decidekit/blob/HEAD/src/typesafe.ts), read by a model 2026-11-13 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[DeciFlow](https://github.com/call518/deciflow-ai-decision)** — Web app that turns text logs and conversation records from local, SSH or HDFS sources into typed decisions: each profile asks a choice for the category, a score and a noul about every event, keeps the evidence for human review and can then run a Python action. Jev is the paid engine beside Laya. <sub>(written by a model)</sub>
  <sub>`Project` · call518 · `Py` · `choice` · `score` · `noul` · call site [`deciflow/classifier.py`](https://github.com/call518/deciflow-ai-decision/blob/HEAD/deciflow/classifier.py), read by a model 2026-11-21</sub>

- **[DeciLabel](https://github.com/EvanProgramming/decilabel)** — GitHub Action that labels new and updated issues and pull requests: a decisions API, Jev through OpenRouter by default, judges which of the repository's existing labels the evidence supports, and the action adds only those above a threshold, never removing or creating labels. <sub>(written by a model)</sub>
  <sub>`Plugin` · EvanProgramming · `TS` · `choice` · `noul` · call site [`src/decisions.ts`](https://github.com/EvanProgramming/decilabel/blob/HEAD/src/decisions.ts), read by a model 2026-12-01</sub>

- **[Decision Lab](https://github.com/IslamBaraka90/jev-typesafe-real-financial-use-cases)** — Site with fifty financial demos that put the same typed choices, scores and nouls about ledgers, orders, fraud, wallets, trades and filings to Jev, grade the answers against known data, and backtest Jev's trade decisions on daily candles; recorded answers replay without a key. <sub>(written by a model)</sub>
  <sub>`Project` · IslamBaraka90 · `JS` · `choice` · `noul` · `score` · call site [`src/services/demo-runner.js`](https://github.com/IslamBaraka90/jev-typesafe-real-financial-use-cases/blob/HEAD/src/services/demo-runner.js), read by a model 2026-11-10</sub>

- **[Decision Model Benchmark](https://github.com/MuShan-bit/decision-moderation-bench)** — Zero-dependency benchmark that runs System One decision models on the same content-moderation and vision datasets and compares accuracy, F1, confusion matrices, calibration and latency. Jev is one provider beside Alibaba's decision-model, StartLux, Cloudflare Clef and Kairos. <sub>(written by a model)</sub>
  <sub>`Benchmark` · MuShan-bit · `JS` · `choice` · call site [`server/lib/env.mjs`](https://github.com/MuShan-bit/decision-moderation-bench/blob/HEAD/server/lib/env.mjs), read by a model 2026-12-13</sub>

- **[Decision Model Workbench](https://github.com/BatuhanYilmaz26/decision-model-workbench)** — Local-first workbench for decision models: you define a task's allowed outcomes and examples, then call a hosted decision API such as TypeSafe's Jev directly or through OpenRouter, or train and evaluate a model of your own, from a browser app or an API. <sub>(written by a model)</sub>
  <sub>`Project` · BatuhanYilmaz26 · `Py` · call site [`decision_workbench/platform/hosted_transport.py`](https://github.com/BatuhanYilmaz26/decision-model-workbench/blob/HEAD/decision_workbench/platform/hosted_transport.py), read by a model 2026-12-07</sub>

- **[decision-models-lab](https://github.com/shashikantdev3/decision-models-lab)** — Learning lab on decision models through OpenRouter's decisions API, with Jev and Microsoft Decision-1 side by side. The hello-world triages a ticket in one call, asking whether it is urgent (noul), which team gets it (choice) and how severe it is (score); later steps escalate unsure cases to Claude. <sub>(written by a model)</sub>
  <sub>`Tutorial` · shashikantdev3 · `JS` · `noul` · `choice` · `score` · call site [`examples/hello-world/hello.mjs`](https://github.com/shashikantdev3/decision-models-lab/blob/HEAD/examples/hello-world/hello.mjs), read by a model 2026-11-14</sub>

- **[DecisionForge](https://github.com/Blackteaxx/DecisionForge)** — Toolkit that turns a decision scenario into a trained, evaluated decision model: it builds Jev-format choice, yes/no and score data from your materials, trains a native model and compares it with Jev, training-free methods and chat models on the same evaluation set, across seven domains. <sub>(written by a model)</sub>
  <sub>`Benchmark` · Blackteaxx · `Py` · `choice` · `noul` · `score` · call site [`src/decisionforge/eval/adapters/jev.py`](https://github.com/Blackteaxx/DecisionForge/blob/HEAD/src/decisionforge/eval/adapters/jev.py), read by a model 2026-11-28 · ⚠ `vendor numbers`</sub>

- **[DESIGN:OS Generative UI](https://github.com/jangtrinh/design-os-generative-ui)** — Streaming UI runtime for AI agents that renders live HTML, charts and WebGL widgets. Its composer first asks a local Laya model which widget and layout fit a request (choices) and whether it is about dashboards, landing pages or alerts (nouls), and asks Jev the same when Laya is unsure. <sub>(written by a model)</sub>
  <sub>`Plugin` · jangtrinh · `TS` · `choice` · `noul` · call site [`src/engine/jev-adapter.ts`](https://github.com/jangtrinh/design-os-generative-ui/blob/HEAD/src/engine/jev-adapter.ts), read by a model 2026-11-18</sub>

- **[DGUI-HyperMem](https://github.com/ctaxnagomi/dgui-hypermem)** — Self-hosted long-term memory MCP server on Cloudflare Workers. Jev labels each new memory's type (choice), judges whether it is durable (noul) and scores its salience; on recall it reranks vector and full-text candidates with one noul each, and it asks whether a new memory supersedes an old one. <sub>(written by a model)</sub>
  <sub>`Project` · ctaxnagomi · `TS` · `choice` · `noul` · `score` · call site [`src/jev.ts`](https://github.com/ctaxnagomi/dgui-hypermem/blob/HEAD/src/jev.ts), read by a model 2026-11-21</sub>

- **[discoprint](https://github.com/lirantal/discoprint)** — Classify an artist's discography by theme, mood, and lyrical complexity with Jev (TypeSafe AI), and view it as a colorful terminal dashboard <sub>(upstream description)</sub>
  <sub>`Project` · lirantal · `JS` · call site [`src/jev.ts`](https://github.com/lirantal/discoprint/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[Donjon](https://github.com/game-design-projects/donjon)** — Hand-drawn Godot dungeon crawler with Undertale-style fights where you can talk to the monsters: Jev reads each encounter and answers how the monster feels with a choice question, whether it would accept mercy, and how hard it presses its next attack. <sub>(written by a model)</sub>
  <sub>`Project` · game-design-projects · `choice` · `score` · `noul` · call site [`src/mind/jev_mind.gd`](https://github.com/game-design-projects/donjon/blob/HEAD/src/mind/jev_mind.gd), read by a model 2026-12-22 · ⚠ `no licence`</sub>

- **[Doorman (jev-bouncer)](https://github.com/farahabuhmaidan/jev-bouncer)** — Attention filter for work pings: each Slack DM, email, calendar change or failed CI run becomes one event, Jev answers a few small judgments about it, and plain code decides whether to interrupt, batch, delegate or drop it; an LLM only writes replies and the digest. <sub>(written by a model)</sub>
  <sub>`Project` · farahabuhmaidan · `Py` · `choice` · `score` · `noul` · call site [`pipeline/jev.py`](https://github.com/farahabuhmaidan/jev-bouncer/blob/HEAD/pipeline/jev.py), read by a model 2026-12-30</sub>

- **[dsh-fact-check](https://github.com/7starsseeker/dsh-fact-check)** — Fact-check skill for DeepSeek Harness whose optional Jev layer asks factual nouls, such as whether the evidence supports a claim, whether it is enough to stop searching, and whether a source is primary; Jev may only downgrade a claim's tier, never raise it. <sub>(written by a model)</sub>
  <sub>`Plugin` · 7starsseeker · `JS` · `noul` · call site [`tools/jev-verdict.mjs`](https://github.com/7starsseeker/dsh-fact-check/blob/HEAD/tools/jev-verdict.mjs), read by a model 2026-11-11</sub>

- **[dsh-jev-decide](https://github.com/nanami-0713/dsh-jev-decide)** — DSH plugin: register TypeSafe Jev (System One decision model) as an agent tool — jev_decide returns calibrated probabilities (noul/choice/score) for routing/triage/guardrail judgments, no text generation. 把 TypeSafe Jev 决策模型注册为 DSH agent 工具 <sub>(upstream description)</sub>
  <sub>`Plugin` · nanami-0713 · `JS` · call site [`lib/index.js`](https://github.com/nanami-0713/dsh-jev-decide/blob/HEAD/lib/index.js), read 2026-09-22</sub>

- **[dsh-memory-hybrid](https://github.com/dolou12388/dsh-memory-hybrid)** — Long-term memory plugin for DeepSeek Harness with weighted, forgetting and revivable memories: when turned on, Jev is asked what kind of memory each candidate is and how much it is worth keeping, and the answer decides whether and how it is stored. <sub>(written by a model)</sub>
  <sub>`Plugin` · dolou12388 · `JS` · `choice` · call site [`plugin/src/pipeline/extract.js`](https://github.com/dolou12388/dsh-memory-hybrid/blob/HEAD/plugin/src/pipeline/extract.js), read by a model 2026-12-09</sub>

- **[dsh-session-prefix](https://github.com/john-walks-slow/dsh-session-prefix)** — DeepSeek Harness plugin that classifies each session's state and shows it as an emoji prefix on the session title: it asks Jev, through OpenRouter's decisions API by default, one choice question over the configured states. <sub>(written by a model)</sub>
  <sub>`Plugin` · john-walks-slow · `TS` · `choice` · call site [`src/jev.ts`](https://github.com/john-walks-slow/dsh-session-prefix/blob/HEAD/src/jev.ts), read by a model 2026-12-05</sub>

- **[DuckDB Dual Cognition](https://github.com/prasanthj/duckdb-dual-cognition)** — Native DuckDB extension whose SQL functions ask Jev choices, scores and nouls over every row in batches, including picking a row's foreign key from candidates or answering ambiguous or no_match, and send only rows below a confidence threshold to an OpenAI model for reasoning. <sub>(written by a model)</sub>
  <sub>`Plugin` · prasanthj · `C++` · `choice` · `score` · `noul` · call site [`src/dc_extension.cpp`](https://github.com/prasanthj/duckdb-dual-cognition/blob/HEAD/src/dc_extension.cpp), read by a model 2026-11-11 · ⚠ `3rd-party key`</sub>

- **[DuoMind](https://github.com/j1s4nn/duomind)** — OpenAI-compatible local server that pairs a small llama.cpp model with Jev: 18 decision points before, during and after generation (needs reasoning, safety, format, should stop, needs retry) steer the local model. Prompts go to TypeSafe; generation stays local. <sub>(written by a model)</sub>
  <sub>`Project` · j1s4nn · `Py` · `noul` · `choice` · call site [`src/duomind/jev_client.py`](https://github.com/j1s4nn/duomind/blob/HEAD/src/duomind/jev_client.py), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[Eikos Arena](https://github.com/caiovicentino/eikos-arena)** — Paper-trading match between the author's open Eikos-27B and Jev on 14 Hyperliquid perpetuals: every 5 minutes both get the same snapshot and 28 questions (a long, flat or short choice and a will-it-rise noul per market), scored on account value and Brier score. <sub>(written by a model)</sub>
  <sub>`Benchmark` · caiovicentino · `Py` · `choice` · `noul` · call site [`arena/arena.py`](https://github.com/caiovicentino/eikos-arena/blob/HEAD/arena/arena.py), read by a model 2026-11-08</sub>

- **[ElBruno.AI.Decisions](https://github.com/elbruno/ElBruno.AI.Decisions)** — One .NET API on NuGet for classification, routing, rubric scoring and proposition checks that returns probability distributions, with a package that calls Jev's POST /v1/systemone natively beside packages for Microsoft's Foundry decision models and local models through Ollama. <sub>(written by a model)</sub>
  <sub>`SDK` · elbruno · `C#` · `choice` · `score` · `noul` · call site [`src/ElBruno.AI.Decisions.Jev/JevClient.cs`](https://github.com/elbruno/ElBruno.AI.Decisions/blob/HEAD/src/ElBruno.AI.Decisions.Jev/JevClient.cs), read by a model 2026-11-11</sub>

- **[Email classifier bake-off: spaCy vs Jev vs Claude](https://github.com/oluies/jev-vs-spacy)** — Braintrust eval that runs spaCy text classifiers, Jev, the open Laya model and Claude on the same two email tasks, spam detection and support routing in English and Swedish, with the same test rows and scorers. Jev is reached through Pydantic AI. <sub>(written by a model)</sub>
  <sub>`Benchmark` · oluies · `Py` · `choice` · call site [`settings.py`](https://github.com/oluies/jev-vs-spacy/blob/HEAD/settings.py), read by a model 2026-12-12</sub>

- **[emoji-jev](https://github.com/colinmcdermott/emoji-jev)** — Emoji autocomplete at the speed of typing. TypeSafe AI Jev on a Whop-hosted TanStack Start app. <sub>(upstream description)</sub>
  <sub>`Project` · colinmcdermott · `TS` · call site [`src/jev.ts`](https://github.com/colinmcdermott/emoji-jev/blob/HEAD/src/jev.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[ex-regex](https://github.com/nothans/ex-regex)** — Python library shaped like the re module whose find, replace, split, filter and extract decide each match by meaning: Jev judges candidate spans of the input, so every match is a verbatim slice with its offsets, never invented text. <sub>(written by a model)</sub>
  <sub>`Project` · nothans · `Py` · `noul` · `choice` · `score` · call site [`src/exregex/backends.py`](https://github.com/nothans/ex-regex/blob/HEAD/src/exregex/backends.py), read by a model 2026-11-11</sub>

- **[Fault Diagnosis PoC](https://github.com/meddle-connect/jev-fault-diagnosis-poc)** — Proof of concept that replays compressor telemetry through an emulated Modbus device: code spots suspicious behaviour, then Jev answers which fault from the machine's manual explains it (or none), how severe it is and how sure, and the answer is checked against review and ticket thresholds. <sub>(written by a model)</sub>
  <sub>`Project` · meddle-connect · `TS` · `choice` · `noul` · `score` · call site [`apps/backend/src/decision/jev/index.ts`](https://github.com/meddle-connect/jev-fault-diagnosis-poc/blob/HEAD/apps/backend/src/decision/jev/index.ts), read by a model 2026-12-12</sub>

- **[gavel (jif)](https://github.com/copyleftdev/gavel)** — Unix pipeline tool whose command jif works like grep but asks Jev a question about each record instead of matching a pattern, keeping or dropping the record, picking an option or giving a score, with bytes in, bytes out and grep's exit codes. <sub>(written by a model)</sub>
  <sub>`Project` · copyleftdev · `Rs` · call site [`crates/gavel-cli/src/live.rs`](https://github.com/copyleftdev/gavel/blob/HEAD/crates/gavel-cli/src/live.rs), read by a model 2027-01-02</sub>

- **[GeoDecisions](https://github.com/cruiseresearchgroup/geodecisions)** — Research benchmark of decision models' spatial awareness and geographic bias: geo-aware image classification of satellite, everyday and species photos from image, coordinates or both, and rating 2,000 world locations on objective and subjective topics. Jev is one of the models tested. <sub>(written by a model)</sub>
  <sub>`Benchmark` · cruiseresearchgroup · `Py` · `choice` · `score` · `noul` · call site [`src/modules/typesafe_jev.py`](https://github.com/cruiseresearchgroup/geodecisions/blob/HEAD/src/modules/typesafe_jev.py), read by a model 2026-12-22</sub>

- **[github-issue-classification-using-jev](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev)** — This repository contains a GitHub issue classifier built on Jev, TypeSafe AI's System One model. It labels every new issue with typed values and calibrated confidence in milliseconds, labelling what it is sure about and escalating what it is not. Three guardrail layers guard every write, and a
  <sub>`Project` · kalyanm45 · `Py` · call site [`src/ghtriage/adapters/typesafe.py`](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev/blob/HEAD/src/ghtriage/adapters/typesafe.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[gr-jev](https://github.com/Rushab1/gr-jev)** — Code for a paper on what decision models do when several choices are correct: given passages that are both needed, or identical options, Jev puts most of the probability on one, so a threshold for picking several choices misses some; the paper measures this across tasks. <sub>(written by a model)</sub>
  <sub>`Benchmark` · Rushab1 · `Py` · `choice` · `noul` · call site [`src/grjev/jev.py`](https://github.com/Rushab1/gr-jev/blob/HEAD/src/grjev/jev.py), read by a model 2026-11-29</sub>

- **[grokbot-jev-jobs](https://github.com/mcgalleg/grokbot-jev-jobs)** — Job search pipeline that scores public postings against a resume with Jev: a title-only triage, then fourteen questions over the full posting (choices, scores and yes/no blockers) that code combines into one score. Pre-sales roles are ignored; an Apply button hands a posting to a form-filling bot. <sub>(written by a model)</sub>
  <sub>`Project` · mcgalleg · `TS` · `choice` · `score` · `noul` · call site [`lib/jev/model.ts`](https://github.com/mcgalleg/grokbot-jev-jobs/blob/HEAD/lib/jev/model.ts), read by a model 2026-11-22 · ⚠ `no licence`</sub>

- **[guard-jev](https://github.com/NorbertBodziony/guard-jev)** — A text-moderation demo: one systemOne call screens seven Noul hazards and one severity Score in parallel, and the verdict is computed in code from policy thresholds.
  <sub>`Project` · norbertbodziony · `TS` · call site [`app/api/moderate/route.ts`](https://github.com/NorbertBodziony/guard-jev/blob/HEAD/app/api/moderate/route.ts), read 2026-09-24 · ⚠ `one commit` `no licence`</sub>

- **[Gut Check for Home Assistant](https://github.com/funkadelic/ha-gutcheck)** — Home Assistant integration that runs a weekly checkup with Jev: it scores pending updates and chooses areas, device classes, labels and recorder settings to suggest. When Jev is unsure it leaves the item alone, and every finding waits in Repairs for the owner. <sub>(written by a model)</sub>
  <sub>`Integration` · funkadelic · `Py` · `choice` · `score` · call site [`custom_components/gutcheck/client.py`](https://github.com/funkadelic/ha-gutcheck/blob/HEAD/custom_components/gutcheck/client.py), read by a model 2026-11-14</sub>

- **[HekaJev](https://github.com/zurk/hekajev)** — Answers questions about Git history: for each commit it asks Jev the filters written in YAML as nouls and each category set as one choice (or a noul per label), splits large commits, and saves the evidence, answers and cost behind every result in JSONL, logs and an HTML report. <sub>(written by a model)</sub>
  <sub>`Project` · zurk · `Py` · `noul` · `choice` · call site [`src/hekajev/jev.py`](https://github.com/zurk/hekajev/blob/HEAD/src/hekajev/jev.py), read by a model 2026-11-13</sub>

- **[Heliotrope](https://github.com/StellarieX/Heliotrope)** — Household and EV charging scheduler that compares charging plans on a shared feeder: when configured, Jev classifies each saved household load (how it can be scheduled, what kind it is) and scores how essential each appliance is, and the scheduler uses the answers. <sub>(written by a model)</sub>
  <sub>`Project` · StellarieX · `Py` · `choice` · `score` · call site [`backend/app/services/jev_client.py`](https://github.com/StellarieX/Heliotrope/blob/HEAD/backend/app/services/jev_client.py), read by a model 2026-12-12</sub>

- **[hermes-jev-curator](https://github.com/anpicasso/hermes-jev-curator)** — Typed Jev relation governance and safe archive plans for Hermes Curator <sub>(upstream description)</sub>
  <sub>`Project` · anpicasso · `Py` · call site [`plugin/transport.py`](https://github.com/anpicasso/hermes-jev-curator/blob/HEAD/plugin/transport.py), read 2026-09-24</sub>

- **[himalaya-jev-mail-classify](https://github.com/initrd/himalaya-jev-mail-classify)** — Label and prioritise Gmail with a language model. Reads mail through himalaya, classifies each thread with Jev (TypeSafe) over OpenRouter, and applies Gmail labels and colours. Dry run by default, idempotent, no state file. <sub>(upstream description)</sub>
  <sub>`Project` · initrd · `Py` · call site [`mail_classify.py`](https://github.com/initrd/himalaya-jev-mail-classify/blob/HEAD/mail_classify.py), read 2026-09-24</sub>

- **[hush](https://github.com/emreozyoruk/hush)** — Issue triage that stays quiet when it isn't sure. Calibrated labels, spam and duplicate detection — with abstention. <sub>(upstream description)</sub>
  <sub>`Project` · emreozyoruk · `JS` · call site [`src/jev.js`](https://github.com/emreozyoruk/hush/blob/HEAD/src/jev.js), read 2026-09-22</sub>

- **[inbox-jev](https://github.com/hellolitebox/litebox-inbox-jev)** — Gmail triage that every few minutes asks Jev each new email's category (choice) and nouls on whether it needs a reply and on each configured tag, then labels, archives, unsubscribes or moves scams to spam, leaves what it is unsure of for review and learns sender rules from corrections. <sub>(written by a model)</sub>
  <sub>`Project` · hellolitebox · `Py` · `choice` · `noul` · call site [`src/inbox_jev/classifier.py`](https://github.com/hellolitebox/litebox-inbox-jev/blob/HEAD/src/inbox_jev/classifier.py), read by a model 2026-11-21</sub>

- **[IronBee Express](https://github.com/ironbee-ai/ironbee-express)** — Goal-driven browser agent that also reviews the run: each step is one Jev choice over the page's offered controls, options and values, so model output never becomes a selector, and after the run Jev judges from the final page, API responses and backend logs whether the goal was met and why not. <sub>(written by a model)</sub>
  <sub>`Project` · ironbee-ai · `TS` · `choice` · call site [`src/engine/jev.ts`](https://github.com/ironbee-ai/ironbee-express/blob/HEAD/src/engine/jev.ts), read by a model 2026-12-31</sub>

- **[Jeff](https://github.com/saembit/jeff-bot)** — Discord bot in which every feature is a Jev question: /settle picks the better of two answers, /rank scores items on each criterion, forum posts get the fitting tag or none, help channels check whether a message is a question a FAQ entry answers, and tabletop oracle and odds games use nouls. <sub>(written by a model)</sub>
  <sub>`Project` · saembit · `Py` · `choice` · `noul` · `score` · call site [`src/utils/jev.py`](https://github.com/saembit/jeff-bot/blob/HEAD/src/utils/jev.py), read by a model 2026-11-24</sub>

- **[jev (Claude Code plugin, zachshallbetter)](https://github.com/zachshallbetter/claude-jev)** — Claude Code plugin that sorts, triages, flags or scores piles of text with Jev using presets or your own questions, calibrates thresholds on labelled examples, and optionally sizes each prompt to suggest a model and auto-approves Bash commands Jev is sure are routine. <sub>(written by a model)</sub>
  <sub>`Plugin` · zachshallbetter · `Py` · `choice` · `noul` · `score` · call site [`skills/jev/scripts/jev.py`](https://github.com/zachshallbetter/claude-jev/blob/HEAD/skills/jev/scripts/jev.py), read by a model 2026-12-16</sub>

- **[Jev Active Reply (AstrBot plugin)](https://github.com/muyouzhi6/astrbot_plugin_jev_active_reply)** — AstrBot plugin that decides when a bot joins a group chat: Jev answers yes/no questions on whether the latest message addresses the bot, continues its exchange, would welcome a short reply or would be intruded on, and only then the bot's main model writes the reply. <sub>(written by a model)</sub>
  <sub>`Plugin` · muyouzhi6 · `Py` · `noul` · call site [`policy.py`](https://github.com/muyouzhi6/astrbot_plugin_jev_active_reply/blob/HEAD/policy.py), read by a model 2026-11-30 · ⚠ `no licence`</sub>

- **[Jev Atlas](https://github.com/gorock007/jev-atlas)** — Independent field guide to Jev (build blueprints, a claims tracker, a read-only MCP server). Its author's agent-handoff helper asks Jev a dozen nouls to lint each task brief, a size score logged as a shadow routing verdict, and a choice for what each worker terminal is doing. <sub>(written by a model)</sub>
  <sub>`Project` · gorock007 · `sh` · `TS` · `noul` · `score` · `choice` · call site [`handoffs/bin/jev.sh`](https://github.com/gorock007/jev-atlas/blob/HEAD/handoffs/bin/jev.sh), read by a model 2026-12-31</sub>

- **[JEV Attack Surface Analysis](https://github.com/franciscocarloserra/jev-attack-surface-analysis)** — Maps a Python or JavaScript backend's attack surface within a dollar budget: Jev decides which directories hold production code, scores how exposed each file is, picks each function's role and then the line where untrusted input reaches a dangerous call, for an agent to validate. <sub>(written by a model)</sub>
  <sub>`Project` · franciscocarloserra · `Py` · `noul` · `score` · `choice` · call site [`attack_surface_scan.py`](https://github.com/franciscocarloserra/jev-attack-surface-analysis/blob/HEAD/attack_surface_scan.py), read by a model 2026-11-30</sub>

- **[Jev Benchmark](https://github.com/yididev/jev-benchmark)** — Benchmark of rubric-based zero-shot classification, chained decision-tree execution and exam grading. Each document goes to Jev as one choice whose criteria are the rubric's folder descriptions, against two Claude models, OpenJev and open-weight decision models on accuracy, calibration and price. <sub>(written by a model)</sub>
  <sub>`Benchmark` · yididev · `Py` · `choice` · call site [`arms/jev.py`](https://github.com/yididev/jev-benchmark/blob/HEAD/arms/jev.py), read by a model 2026-11-18</sub>

- **[JEV Book Tags](https://github.com/iamjonatha/jev-book-tags)** — calibre plugin that suggests subject and genre tags for books: it asks Jev one noul question for each enabled category, and one on whether the description or EPUB excerpts are enough to judge, and proposes a tag above its threshold for the user to review before applying. <sub>(written by a model)</sub>
  <sub>`Plugin` · iamjonatha · `Py` · `noul` · call site [`plugin/core.py`](https://github.com/iamjonatha/jev-book-tags/blob/HEAD/plugin/core.py), read by a model 2026-12-02</sub>

- **[Jev by Example](https://github.com/ReallyArtificial/jev-by-example)** — Ten runnable JavaScript agent decisions, one file each: reconciling a new memory against a stored one, gating whether an HTTP 200 really satisfied the task, retry vs. reconcile after an uncertain write, scoring context against a budget, checking a handoff for dropped prohibitions.
  <sub>`Project` · Really Artificial · `JS` · `choice` · `score` · `noul` · call site [`src/client.mjs`](https://github.com/ReallyArtificial/jev-by-example/blob/HEAD/src/client.mjs), read 2026-09-22 · ⚠ `AI-written`</sub>

- **[Jev Cards](https://github.com/Jose-Sabater/jevcards)** — Visual quiz game played against Jev on the same picture cards: the server sends each card's picture with one question, a choice among options described by where they are for pick and button cards, or a box for tap-the-place cards, and marks Jev's answer and time beside the player's. <sub>(written by a model)</sub>
  <sub>`Project` · Jose-Sabater · `TS` · `choice` · call site [`server/jev.ts`](https://github.com/Jose-Sabater/jevcards/blob/HEAD/server/jev.ts), read by a model 2026-11-20</sub>

- **[Jev Chat Gate](https://github.com/pandore/jev-chat-gate)** — Lets a group-chat agent join without being tagged when that is useful. For each untagged message Jev answers four nouls (is it an open request, is it aimed at someone else or heated, is it already answered, can the agent add something concrete) and thresholds decide whether the main model may reply. <sub>(written by a model)</sub>
  <sub>`Project` · pandore · `JS` · `noul` · call site [`src/jev.js`](https://github.com/pandore/jev-chat-gate/blob/HEAD/src/jev.js), read by a model 2026-11-18</sub>

- **[Jev Cleaning and Tagging](https://github.com/ClehmanGit/jev-cleaning-and-tagging)** — Pipeline that turns a folder of unlabeled documents (manuals, drawings, scans, invoices) into a tagged library: it cleans each file to text, asks Jev one yes/no question per tag in your taxonomy, and writes the kept tags into the file's own metadata, then verifies the write. <sub>(written by a model)</sub>
  <sub>`Project` · ClehmanGit · `Py` · `noul` · call site [`jevtag/judge.py`](https://github.com/ClehmanGit/jev-cleaning-and-tagging/blob/HEAD/jevtag/judge.py), read by a model 2026-12-15</sub>

- **[Jev Content Filter](https://github.com/Aladincz/Jev-Content-Filter)** — Browser extension that hides classified ads and auction listings you don't care about: you write your criteria in plain language, it asks Jev a noul question about each ad on the page, and the ads that do not match are collapsed. <sub>(written by a model)</sub>
  <sub>`Project` · Aladincz · `JS` · `noul` · call site [`src/api.js`](https://github.com/Aladincz/Jev-Content-Filter/blob/HEAD/src/api.js), read by a model 2026-12-09</sub>

- **[Jev Deterministic Decision Benchmark](https://github.com/etsabary/jev-deterministic-benchmark)** — Benchmark of 1,000 deterministic decisions across 25 reasoning families, each a choice among five options sent to Jev through TypeSafe, OpenRouter and Experiential Labs, recording the choice, its probabilities and the model each route returned. A later report adds 136 matched diagnostic questions. <sub>(written by a model)</sub>
  <sub>`Benchmark` · etsabary · `Py` · `choice` · call site [`run_benchmark.py`](https://github.com/etsabary/jev-deterministic-benchmark/blob/HEAD/run_benchmark.py), read by a model 2026-11-20 · ⚠ `no licence`</sub>

- **[Jev Driver](https://github.com/reinhard-z/vision-jev)** — Browser driving game: Florence-2 captions the image you drag onto the road, and a Cloudflare Worker asks Jev for the driving action, the object's category and the speed limit, each as a choice. <sub>(written by a model)</sub>
  <sub>`Project` · reinhard-z · `TS` · `choice` · call site [`worker/src/jev.ts`](https://github.com/reinhard-z/vision-jev/blob/HEAD/worker/src/jev.ts), read by a model 2026-11-14 · ⚠ `vendor numbers`</sub>

- **[Jev Feedback Triage](https://github.com/danvega/jev-feedback-triage)** — Spring Boot example of the Decision API new in Spring AI 2.1: for each customer message, Jev answers whether it is urgent, which team (billing, technical or sales) should handle it, and how the customer feels. <sub>(written by a model)</sub>
  <sub>`Tutorial` · danvega · `Java` · `noul` · `choice` · `score` · call site [`src/main/java/dev/danvega/triage/FeedbackTriageApplication.java`](https://github.com/danvega/jev-feedback-triage/blob/HEAD/src/main/java/dev/danvega/triage/FeedbackTriageApplication.java), read by a model 2026-12-13 · ⚠ `one commit` `no licence`</sub>

- **[Jev for Google Sheets](https://github.com/Cab14bacc/jev-sheets)** — Google Sheets add-on whose formulas ask Jev about the text in a cell: JEV_IF and JEV_PROB ask a yes/no question, JEV_CHOICE picks one of your categories and JEV_SCORE places the text on your scale, returning UNSURE below a confidence you set. <sub>(written by a model)</sub>
  <sub>`Integration` · Cab14bacc · `TS` · call site [`src/core/protocol.ts`](https://github.com/Cab14bacc/jev-sheets/blob/HEAD/src/core/protocol.ts), read by a model 2026-12-15</sub>

- **[Jev for Marketers](https://github.com/brent-phillips/jev-for-marketers)** — Hands-on guide to Jev for marketing-ops decisions, with a Claude skill and four editable recipes: lead routing, asset tagging, reply triage and an on-message check, run over a CSV by a batch script that asks Jev each recipe's choice, score and yes/no questions per row. <sub>(written by a model)</sub>
  <sub>`Tutorial` · brent-phillips · `Py` · call site [`jev-marketing-decisions/scripts/jev_batch.py`](https://github.com/brent-phillips/jev-for-marketers/blob/HEAD/jev-marketing-decisions/scripts/jev_batch.py), read by a model 2026-12-01</sub>

- **[Jev for QA / SDET demos](https://github.com/gauravkhuraana/jev-qa-demos)** — Demo code for a video on Jev for testers, through Vercel AI Gateway and the AI SDK: it triages failed CI tests by root cause (choice), release impact (score) and whether a retry will pass (noul), and uses nouls to screen an agent's commands and to check that a RAG answer is grounded. <sub>(written by a model)</sub>
  <sub>`Tutorial` · gauravkhuraana · `TS` · `choice` · `score` · `noul` · call site [`src/lib/triage.ts`](https://github.com/gauravkhuraana/jev-qa-demos/blob/HEAD/src/lib/triage.ts), read by a model 2026-11-20 · ⚠ `no licence`</sub>

- **[Jev Mail (KirtanUgreja)](https://github.com/KirtanUgreja/jev-mail)** — Chrome and Brave extension that triages Gmail with one Jev request per email: choices for category and priority and nouls such as important, needs a reply, unsolicited and junk. It applies Jev labels, can archive, and cleans up junk by sender with a preview, Trash only and an undo. <sub>(written by a model)</sub>
  <sub>`Project` · KirtanUgreja · `JS` · `choice` · `noul` · call site [`src/common/jev.js`](https://github.com/KirtanUgreja/jev-mail/blob/HEAD/src/common/jev.js), read by a model 2026-11-23</sub>

- **[Jev Mail Triage for Proton Mail](https://github.com/soderlind/jev-mail-triage)** — Mac tool that reads new Proton Mail messages through Proton Mail Bridge and asks Jev two questions about each one, whether it is unsolicited spam and whether it is a scam or phishing attempt, recording the answers by default and moving messages to a review folder only when you turn that on. <sub>(written by a model)</sub>
  <sub>`Project` · soderlind · `Py` · `noul` · call site [`src/jev_mail_triage/classifier.py`](https://github.com/soderlind/jev-mail-triage/blob/HEAD/src/jev_mail_triage/classifier.py), read by a model 2026-12-29</sub>

- **[Jev MCP Server](https://github.com/MattiooFR/mcp-server-jev)** — MCP server giving Codex, Claude and other clients two tools: jev_evaluate for mixed noul, choice and score questions about supplied content, and jev_classify, which asks one choice per item against shared class definitions with a required none class and returns each class with its probability. <sub>(written by a model)</sub>
  <sub>`Plugin` · MattiooFR · `JS` · `choice` · `noul` · `score` · call site [`src/client.mjs`](https://github.com/MattiooFR/mcp-server-jev/blob/HEAD/src/client.mjs), read by a model 2026-11-24</sub>

- **[Jev Moderation for Laravel](https://github.com/phoenix1331/laravel-jev-moderation)** — Laravel package that moderates Eloquent models on save: it asks Jev a choice question over risky content categories, and each category's probability decides whether the content passes, waits for a human or is blocked, with an append-only history of every check and review. <sub>(written by a model)</sub>
  <sub>`Integration` · phoenix1331 · `PHP` · `choice` · call site [`src/Drivers/JevDriver.php`](https://github.com/phoenix1331/laravel-jev-moderation/blob/HEAD/src/Drivers/JevDriver.php), read by a model 2026-12-07</sub>

- **[Jev Onco Statistical Hierarchy (JOSH)](https://github.com/SampleBias/Jev_Onco_Statistical_Hierarchy)** — Rust workbench for cancer-of-unknown-primary research: from molecular, expression and clinical evidence it asks Jev for the likely primary site (a choice over 22 classes plus unresolved outcomes) and yes/no questions on evidence sufficiency and conflicts, then gates, ranks and charts the result. <sub>(written by a model)</sub>
  <sub>`Project` · SampleBias · `Rs` · `choice` · `noul` · call site [`crates/josh-jev/src/lib.rs`](https://github.com/SampleBias/Jev_Onco_Statistical_Hierarchy/blob/HEAD/crates/josh-jev/src/lib.rs), read by a model 2026-11-29</sub>

- **[Jev Persian Benchmark](https://github.com/armanjr/jev-persian-benchmark)** — Benchmark of Jev against open decision models on 480 authored general Persian questions, 560 literary questions and a classical poetry pilot, asked as choices, nouls and scores with raw responses saved and scored locally; Jev leads on choice and noul accuracy. <sub>(written by a model)</sub>
  <sub>`Benchmark` · armanjr · `Py` · `choice` · `noul` · `score` · call site [`jev_benchmark/runner.py`](https://github.com/armanjr/jev-persian-benchmark/blob/HEAD/jev_benchmark/runner.py), read by a model 2026-11-11 · ⚠ `no licence`</sub>

- **[Jev Playground](https://github.com/haibt163/jev)** — Playground that gives Jev messy real-world input and turns it into typed judgments for application code: for example a support router where Jev picks the intent and handler, scores urgency and says whether a human is needed, and the app decides. <sub>(written by a model)</sub>
  <sub>`Tutorial` · haibt163 · `TS` · `choice` · `score` · `noul` · call site [`src/lib/jev/core/typesafe.server.ts`](https://github.com/haibt163/jev/blob/HEAD/src/lib/jev/core/typesafe.server.ts), read by a model 2027-01-02 · ⚠ `no licence`</sub>

- **[Jev plays Factorio](https://github.com/kgaspard/jev-factorio)** — Plays Factorio from screenshots to craft 10 red science packs. Each tick it sends Jev a screenshot or close-up and asks whether a resource or panel is visible (nouls), where it is (Box), which way it lies and which detour or side to take (choices); code then presses the keys. <sub>(written by a model)</sub>
  <sub>`Project` · kgaspard · `Py` · `noul` · `choice` · call site [`jev_factorio/brain.py`](https://github.com/kgaspard/jev-factorio/blob/HEAD/jev_factorio/brain.py), read by a model 2026-11-16 · ⚠ `no licence`</sub>

- **[Jev Playwright](https://github.com/arthurfiorette/jev-playwright)** — Playwright reporter that asks Jev which existing end-to-end tests a code change could affect and skips the clearly unrelated ones before any browser starts. Sends changed paths, patches and test bodies by default; its README warns it can miss affected tests. <sub>(written by a model)</sub>
  <sub>`Project` · arthurfiorette · `TS` · call site [`src/config.ts`](https://github.com/arthurfiorette/jev-playwright/blob/HEAD/src/config.ts), read by a model 2026-10-24</sub>

- **[Jev Unpack](https://github.com/lucaminudel/jev-unpack-hook)** — Stop hook for Codex and Claude Code that sends each long agent message to Jev with two choices, how many asks and how many points it holds; when a message bundles several, the hook blocks the stop and has the agent present them one ask at a time with context. <sub>(written by a model)</sub>
  <sub>`Plugin` · lucaminudel · `Py` · `choice` · call site [`src/jev_unpack/interaction_protocol_review_with_jev.py`](https://github.com/lucaminudel/jev-unpack-hook/blob/HEAD/src/jev_unpack/interaction_protocol_review_with_jev.py), read by a model 2026-11-23</sub>

- **[Jev vs. LLMs on Am I the Asshole](https://github.com/dchristopoulos/jev-aita)** — Benchmark that asks Jev and several LLMs to judge Reddit "Am I the Asshole?" posts, scoring each setup by Brier score against the verdicts and against how commenters split, along with latency and cost. <sub>(written by a model)</sub>
  <sub>`Benchmark` · dchristopoulos · `Py` · `choice` · `score` · `noul` · call site [`jevbench/client.py`](https://github.com/dchristopoulos/jev-aita/blob/HEAD/jevbench/client.py), read by a model 2026-12-29 · ⚠ `no licence`</sub>

- **[Jev vs. the right baselines](https://github.com/ickma2311/jev-baselines-eval)** — Two pre-registered studies: Jev classifies customer intents on CLINC150 and Banking77 as a choice, as the gate of an escalation cascade, against LLMs and a supervised encoder; the second asks whether, under prompt injection, Jev's confidence separates hijacked decisions from resisted ones. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ickma2311 · `Py` · `choice` · `noul` · call site [`code/common.py`](https://github.com/ickma2311/jev-baselines-eval/blob/HEAD/code/common.py), read by a model 2026-11-10</sub>

- **[Jev workshop exercises](https://github.com/jaimebuelta/jev-workshop)** — Exercises for a Jev workshop held on 24 October 2026: scripts ask Jev to filter horror movies with choice, score and yes/no questions, check an image, and verify movies inside a simple agent. <sub>(written by a model)</sub>
  <sub>`Tutorial` · jaimebuelta · `Py` · `choice` · `score` · `noul` · call site [`horror_movies/one/filter_movies_1984.py`](https://github.com/jaimebuelta/jev-workshop/blob/HEAD/horror_movies/one/filter_movies_1984.py), read by a model 2027-01-01 · ⚠ `no licence`</sub>

- **[Jev World Map](https://github.com/TheHazeEffect/jev-world-map)** — Type a yes/no statement such as "drives on the left" and a Cloudflare Worker asks Jev, in one request with one question per country, whether it is true for each of the 193 UN member states from that country's data; the map colours each country by the answer and shades it by confidence. <sub>(written by a model)</sub>
  <sub>`Tutorial` · TheHazeEffect · `JS` · `noul` · call site [`worker/jev.js`](https://github.com/TheHazeEffect/jev-world-map/blob/HEAD/worker/jev.js), read by a model 2026-12-22 · ⚠ `one commit`</sub>

- **[Jev X Blocker](https://github.com/bit-cook/Jev-X-Blocker)** — Chrome extension that filters noise and harassment in X replies: for each reply it asks Jev one noul question per rule you set, such as spam, bait or abuse, and hides what matches, judging meaning rather than keywords. <sub>(written by a model)</sub>
  <sub>`Project` · bit-cook · `JS` · `noul` · call site [`src/shared/core.js`](https://github.com/bit-cook/Jev-X-Blocker/blob/HEAD/src/shared/core.js), read by a model 2026-12-08</sub>

- **[Jev X Sentiment Analysis](https://github.com/aikeluargalee-archive/jev-v8)** — Crypto market terminal: for a coin you pick it gathers price, volume, RSI, funding and open interest plus 50 to 1,000 tweets, and Jev returns a buy, sell, hold or take-profit decision and a data-quality grade as choice questions, shown as a card with entry, stop and target levels. <sub>(written by a model)</sub>
  <sub>`Project` · aikeluargalee-archive · `Py` · `choice` · call site [`app/services/typesafe_service.py`](https://github.com/aikeluargalee-archive/jev-v8/blob/HEAD/app/services/typesafe_service.py), read by a model 2026-12-23 · ⚠ `archived`</sub>

- **[Jev × FHIR Decision Layer](https://github.com/budityw23/fhir_jev)** — Proof-of-concept decision layer for FHIR R4 clinical workflows: Jev scores the quality of Patient and Observation records, routes FHIR Bundles by type and detects Indonesian notifiable diseases, returning typed decisions with probabilities; all data is synthetic. <sub>(written by a model)</sub>
  <sub>`Project` · budityw23 · `Py` · `choice` · `score` · `noul` · call site [`src/jev_fhir/jev_client/client.py`](https://github.com/budityw23/fhir_jev/blob/HEAD/src/jev_fhir/jev_client/client.py), read by a model 2026-12-30</sub>

- **[Jev × LexGLUE](https://github.com/chepyle/jev-test)** — Reproducible zero-shot benchmark of Jev on all seven LexGLUE legal tasks: it freezes the official evaluation examples, sends typed decisions through OpenRouter, checkpoints every request, and reports micro and macro F1, usage and cost against an OpenAI model and open decision models. <sub>(written by a model)</sub>
  <sub>`Benchmark` · chepyle · `Py` · `choice` · `score` · `noul` · call site [`src/jev_test/client.py`](https://github.com/chepyle/jev-test/blob/HEAD/src/jev_test/client.py), read by a model 2026-12-29</sub>

- **[jev-agent-skill](https://github.com/yuyang2230/jev-agent-skill)** — Free typed judgments for AI agents: offload classify/screen/score/verify to Jev (TypeSafe System One) via OpenCode Zen. Claude Code / ZCode skill. 给AI代理省token的免费决策分流技能 <sub>(upstream description)</sub>
  <sub>`Plugin` · yuyang2230 · `Py` · call site [`jev.py`](https://github.com/yuyang2230/jev-agent-skill/blob/HEAD/jev.py), read 2026-09-22</sub>

- **[Jev-AutoYOLO](https://github.com/DreamBlooms/Jev-AutoYOLO)** — Web app that turns images or videos into a trained YOLO model: Jev auto-labels each image, asking whether each category is present, where it is (box questions) and how many there are, then SAM masks refine the labels, a person corrects them, and training runs in one click. <sub>(written by a model)</sub>
  <sub>`Project` · DreamBlooms · `Py` · `noul` · `choice` · call site [`backend/app/services/jev_service.py`](https://github.com/DreamBlooms/Jev-AutoYOLO/blob/HEAD/backend/app/services/jev_service.py), read by a model 2026-11-29</sub>

- **[jev-benchmark](https://github.com/themsquared/jev-benchmark)** — Reproducible benchmark for TypeSafe AI's Jev on agent tool-call risk classification: accuracy, latency, and whether the confidence score is worth routing on. <sub>(upstream description)</sub>
  <sub>`Benchmark` · themsquared · `Py` · call site [`bench.py`](https://github.com/themsquared/jev-benchmark/blob/HEAD/bench.py), read 2026-09-24</sub>

- **[jev-chess](https://github.com/hemanth/jev-chess)** — Chess moves, evaluations, persona opponents, and game classification with TypeSafe AI System One <sub>(upstream description)</sub>
  <sub>`Project` · hemanth · `TS` · call site [`src/typeSafeClient.ts`](https://github.com/hemanth/jev-chess/blob/HEAD/src/typeSafeClient.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-clean](https://github.com/Kunyanli230/jev-clean)** — decision-first data cleaning system powered by Jev <sub>(upstream description)</sub>
  <sub>`Project` · kunyanli230 · `Py` · call site [`src/idac/typesafe_client.py`](https://github.com/Kunyanli230/jev-clean/blob/HEAD/src/idac/typesafe_client.py), read 2026-09-24</sub>

- **[jev-codebook](https://github.com/gbesse/jev-codebook)** — Applies a qualitative codebook to open-ended survey answers, reviews or interview excerpts: each code becomes a yes/no question to Jev with your definition and examples, and you get per-code probabilities, a review queue of uncertain rows, frequency tables and agreement with human coders. <sub>(written by a model)</sub>
  <sub>`Project` · gbesse · `Py` · `noul` · `choice` · call site [`src/jev_codebook/client.py`](https://github.com/gbesse/jev-codebook/blob/HEAD/src/jev_codebook/client.py), read by a model 2026-12-15</sub>

- **[jev-document-classification](https://github.com/Charlyhno-eng/jev-document-classification)** — JEV Document Classification enables the rapid and cost-effective classification of text-based documents using AI, leveraging TypeSafe's "System One" model. <sub>(upstream description)</sub>
  <sub>`Project` · charlyhno-eng · `TS` · call site [`server/classification-cache.ts`](https://github.com/Charlyhno-eng/jev-document-classification/blob/HEAD/server/classification-cache.ts), read 2026-09-22</sub>

- **[jev-dsl](https://github.com/inanna-malick/jev-dsl)** — Agent-first Haskell DSL for TypeSafe's Jev judgment model: typed packets, inferred types, answers under the same labels <sub>(upstream description)</sub>
  <sub>`Project` · inanna-malick · `Hs` · call site [`scripts/curate-fixtures.py`](https://github.com/inanna-malick/jev-dsl/blob/HEAD/scripts/curate-fixtures.py), read 2026-09-22</sub>

- **[jev-eval](https://github.com/4esv/jev-eval)** — Benchmark TypeSafe Jev against any OpenRouter model on your own labelled classification data: accuracy, calibration, latency, cost
  <sub>`Benchmark` · 4esv · `Py` · call site [`evaljev/runners.py`](https://github.com/4esv/jev-eval/blob/HEAD/evaljev/runners.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-eval](https://github.com/onlyoneaman/jev-eval)** — TypeSafe's Jev vs gpt-5.4-mini and gpt-5.6-luna on four public classification sets: cases, per-item answers, scoring, charts <sub>(upstream description)</sub>
  <sub>`Benchmark` · onlyoneaman · `TS` · call site [`jev_eval/backends.py`](https://github.com/onlyoneaman/jev-eval/blob/HEAD/jev_eval/backends.py), read 2026-09-24 · ⚠ `one commit`</sub>

- **[jev-for-engineers](https://github.com/Foadsf/jev-for-engineers)** — Eight minimal working examples of TypeSafe's Jev (a System One model) applied to mechanical and electrical engineering: CAD/CAE/CAM routing, FEM result triage, DFM screening, BOM alignment, hallucination-proof extraction. Zero dependencies. <sub>(upstream description)</sub>
  <sub>`Project` · foadsf · `Py` · call site [`jev.py`](https://github.com/Foadsf/jev-for-engineers/blob/HEAD/jev.py), read 2026-09-22</sub>

- **[jev-guard](https://github.com/klauswg/jev-guard)** — Real-time risk triage gateway for exchange deposits and withdrawals — Jev (TypeSafe System One) handles triage only; adjudication stays in deterministic code. <sub>(upstream description)</sub>
  <sub>`Project` · klauswg · `Java` · call site [`src/main/java/com/jevguard/eval/EvalRunner.java`](https://github.com/klauswg/jev-guard/blob/HEAD/src/main/java/com/jevguard/eval/EvalRunner.java), read 2026-09-24</sub>

- **[jev-humanizer](https://github.com/snjrusmn/jev-humanizer)** — Anti-slop skill for AI agents such as Claude Code and Codex: instead of the model hunting for clichés itself, the audit script asks Jev yes/no questions about each passage, such as whether it holds bureaucratese, stock phrases or false emphasis, and the agent rewrites what Jev flags. <sub>(written by a model)</sub>
  <sub>`Plugin` · snjrusmn · `Py` · `noul` · call site [`jev_humanizer/audit.py`](https://github.com/snjrusmn/jev-humanizer/blob/HEAD/jev_humanizer/audit.py), read by a model 2026-12-12</sub>

- **[jev-imdb-benchmark](https://github.com/rahulbansalc6414/jev-imdb-benchmark)** — Runs Jev on 5,000 IMDB movie reviews with three questions in one call: the review's sentiment, whether it contains spoilers and how well it is written, and reports accuracy, calibration, latency and cost. <sub>(written by a model)</sub>
  <sub>`Benchmark` · rahulbansalc6414 · `Py` · `choice` · `noul` · `score` · call site [`jev_analyzer.py`](https://github.com/rahulbansalc6414/jev-imdb-benchmark/blob/HEAD/jev_analyzer.py), read by a model 2026-12-20</sub>

- **[Jev-It](https://github.com/ElMehdiBen/Jev-It)** — Studio that turns a conversation into a deployed Jev classifier: an AI builder drafts choice, score and noul questions you can edit, test against examples and deploy as immutable versions behind a classify endpoint that sends them to TypeSafe's API. <sub>(written by a model)</sub>
  <sub>`Project` · ElMehdiBen · `JS` · call site [`server.js`](https://github.com/ElMehdiBen/Jev-It/blob/HEAD/server.js), read by a model 2026-12-07</sub>

- **[jev-labeler-action](https://github.com/yamadashy/jev-labeler-action)** — Zero-config AI issue labeling with TypeSafe's Jev. No generated text. Unofficial. <sub>(upstream description)</sub>
  <sub>`Project` · yamadashy · `TS` · call site [`src/jev/client.ts`](https://github.com/yamadashy/jev-labeler-action/blob/HEAD/src/jev/client.ts), read 2026-09-24</sub>

- **[jev-labels (CompozyOS extension)](https://github.com/compozy/compozy-ext-jev-labels)** — CompozyOS extension in which Jev reads each root session after an agent turn and sets labels in five groups, such as the type of work, the business it belongs to and its status; a label a person changed is kept. <sub>(written by a model)</sub>
  <sub>`Plugin` · compozy · `Go` · `choice` · `noul` · call site [`jev.go`](https://github.com/compozy/compozy-ext-jev-labels/blob/HEAD/jev.go), read by a model 2027-01-02</sub>

- **[jev-linkedin-slop-filter](https://github.com/Arpit-Khandelwal/jev-linkedin-slop-filter)** — Slams a BAIT, CORP or BRAG stamp onto LinkedIn engagement-bait, judged live by Jev (TypeSafe System One). <sub>(upstream description)</sub>
  <sub>`Project` · arpit-khandelwal · `JS` · call site [`server/jev.js`](https://github.com/Arpit-Khandelwal/jev-linkedin-slop-filter/blob/HEAD/server/jev.js), read 2026-09-24</sub>

- **[jev-logtriage](https://github.com/jyatesdotdev/jev-logtriage)** — Jev decides whether a batch of logs is worth acting on. Typed questions, confidence gates, nothing executed. <sub>(upstream description)</sub>
  <sub>`Project` · jyatesdotdev · `Py` · call site [`logtriage/cli.py`](https://github.com/jyatesdotdev/jev-logtriage/blob/HEAD/logtriage/cli.py), read 2026-09-22</sub>

- **[jev-mail](https://github.com/muhammedilyasy/jev-mail)** — Chrome extension that triages Gmail with TypeSafe's Jev model: category, priority, spam % and reply % on every email. <sub>(upstream description)</sub>
  <sub>`Plugin` · muhammedilyasy · `JS` · call site [`src/common/jev.js`](https://github.com/muhammedilyasy/jev-mail/blob/HEAD/src/common/jev.js), read 2026-09-24</sub>

- **[jev-mcp](https://github.com/codaaiteam/jev-mcp)** — MCP server that gives Claude Code, Codex, Cursor and Pi agents Jev tools: classify (choice), score on a scale the agent defines, check a yes/no (noul), and gate a shell command or file edit before it runs with a risk score, a noul on touching production or data and an allow, confirm or block choice. <sub>(written by a model)</sub>
  <sub>`Plugin` · codaaiteam · `JS` · `choice` · `score` · `noul` · call site [`src/index.js`](https://github.com/codaaiteam/jev-mcp/blob/HEAD/src/index.js), read by a model 2026-11-20</sub>

- **[jev-mcp-server](https://github.com/wangkuangkuang/jev-mcp-server)** — MCP server for Jev (TypeSafe System One): the three official question types — choice, score, noul — plus batch classify. Calibrated probabilities, ~0.5s, <$0.001/call. <sub>(upstream description)</sub>
  <sub>`Plugin` · wangkuangkuang · `Py` · call site [`src/jev_mcp_server/config.py`](https://github.com/wangkuangkuang/jev-mcp-server/blob/HEAD/src/jev_mcp_server/config.py), read 2026-09-22</sub>

- **[jev-mode](https://github.com/ddfeyes/jev-mode)** — I kept watching coding agents burn context on decisions that aren't hard - triage 400 tickets, tag 600 files, route to one of six teams. jev-mode moves those verdicts to a typed-judgment model. I A/B'd it: 78% fewer tokens, 16x less work-attributable input, accuracy 96.1% vs 93.7%. Python, no d
  <sub>`Project` · ddfeyes · `Py` · call site [`src/jev_mode/client.py`](https://github.com/ddfeyes/jev-mode/blob/HEAD/src/jev_mode/client.py), read 2026-09-22</sub>

- **[jev-oncall](https://github.com/mingleiw/jev-oncall)** — On-call tooling in which Jev triages each production alert (a noul on whether it is actionable, a severity score, a choice of team and of a duplicate) and, in a root-cause benchmark, picks the next diagnostic check and the supported hypothesis while code enforces budgets. <sub>(written by a model)</sub>
  <sub>`Project` · mingleiw · `Py` · `noul` · `score` · `choice` · call site [`triage.py`](https://github.com/mingleiw/jev-oncall/blob/HEAD/triage.py), read by a model 2026-11-10</sub>

- **[jev-organize](https://github.com/nexibeo/jev-organize)** — Throw in a pile of company files and get them classified and organized by department, type, sensitivity, date, counterparty and PII, with an index for AI agents. Powered by TypeSafe's Jev on OpenRouter (17¢ per 1,000 files). Zero-dependency Node CLI + Claude skill + Codex agent. <sub>(upstream description)</sub>
  <sub>`Plugin` · nexibeo · `JS` · call site [`skills/jev-organize/scripts/src/jev.mjs`](https://github.com/nexibeo/jev-organize/blob/HEAD/skills/jev-organize/scripts/src/jev.mjs), read 2026-09-24</sub>

- **[jev-playwright-mcp](https://github.com/krw82/jev-playwright-mcp)** — Jev-augmented Playwright MCP proxy — page-state triage, prompt-injection shielding, goal-based snapshot pruning, risky-action gating. Drop-in wrapper around @playwright/mcp for any coding agent. <sub>(upstream description)</sub>
  <sub>`Plugin` · krw82 · `TS` · call site [`src/jev/client.ts`](https://github.com/krw82/jev-playwright-mcp/blob/HEAD/src/jev/client.ts), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-pr-labeler](https://github.com/1jehuang/jev-pr-labeler)** — Semantic GitHub PR labels using Jev's typed decisions, with conceptual scope instead of line counts <sub>(upstream description)</sub>
  <sub>`Project` · 1jehuang · `Py` · call site [`jev_labeler/classifier.py`](https://github.com/1jehuang/jev-pr-labeler/blob/HEAD/jev_labeler/classifier.py), read 2026-09-24</sub>

- **[jev-research-pipeline](https://github.com/shimo4228/jev-research-pipeline)** — Daily research monitor for standing questions: deterministic Python owns the loop, TypeSafe Jev screens sources per question, Qwen writes the notes (pilot) <sub>(earlier upstream description)</sub>
  <sub>`Project` · shimo4228 · `Py` · call site [`src/jev_research_pipeline/jev/core.py`](https://github.com/shimo4228/jev-research-pipeline/blob/HEAD/src/jev_research_pipeline/jev/core.py), read 2026-09-24</sub>

- **[jev-review-action](https://github.com/fatwang2/jev-review-action)** — Configurable GitHub submission review and PR classification with TypeSafe Jev. No text-generation model. <sub>(upstream description)</sub>
  <sub>`Project` · fatwang2 · `JS` · call site [`src/jev.mjs`](https://github.com/fatwang2/jev-review-action/blob/HEAD/src/jev.mjs), read 2026-09-22</sub>

- **[jev-secret-detection](https://github.com/teyhouse/jev-secret-detection)** — Measures how well TypeSafe's RLCD-Jev model spots real secret credentials in file snippets <sub>(upstream description)</sub>
  <sub>`Benchmark` · teyhouse · `Py` · call site [`main.py`](https://github.com/teyhouse/jev-secret-detection/blob/HEAD/main.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Jev-Sinhala capability probe](https://github.com/azri-muhsin/jev-sinhala-review)** — Zero-shot evaluation of Jev on six Sinhala and Sinhala-English code-mixed benchmarks, about 10,400 instances in all, measuring accuracy, consistency between choice, noul and score framings of the same question, calibration and sensitivity to script. <sub>(written by a model)</sub>
  <sub>`Benchmark` · azri-muhsin · `Py` · `choice` · `noul` · `score` · call site [`src/client.py`](https://github.com/azri-muhsin/jev-sinhala-review/blob/HEAD/src/client.py), read by a model 2026-12-14 · ⚠ `no licence`</sub>

- **[jev-slop-guard](https://github.com/davertor/jev-slop-guard)** — Jev Slop Guard — a Chrome extension that scores and stamps AI slop on your X and LinkedIn feeds as you scroll <sub>(upstream description)</sub>
  <sub>`Plugin` · davertor · `JS` · call site [`lib/jev.ts`](https://github.com/davertor/jev-slop-guard/blob/HEAD/lib/jev.ts), read 2026-09-24</sub>

- **[jev-table-import-mapper](https://github.com/DuvInc/jev-table-import-mapper)** — Maps the columns of a CSV a user uploads to your own fields: Jev answers yes/no questions about which column matches which field, and the library fills in the mapping screen with how sure it is about each match. <sub>(written by a model)</sub>
  <sub>`Project` · DuvInc · `JS` · `noul` · call site [`lib/jev.mjs`](https://github.com/DuvInc/jev-table-import-mapper/blob/HEAD/lib/jev.mjs), read by a model 2026-12-20</sub>

- **[jev-testing](https://github.com/mdmintz/jev-testing)** — Tests Jev at detecting CAPTCHAs with SeleniumBase: from a page's reduced HTML, Jev answers whether a CAPTCHA is present (noul), how confident it is on a 0-100 scale (score), and which kind it is, such as Turnstile, reCAPTCHA or hCaptcha (choice). <sub>(written by a model)</sub>
  <sub>`Project` · mdmintz · `Py` · `noul` · `score` · `choice` · call site [`seleniumbase_jev.py`](https://github.com/mdmintz/jev-testing/blob/HEAD/seleniumbase_jev.py), read by a model 2026-11-18</sub>

- **[jev-tools](https://github.com/CMaintz/jev-tools)** — Monorepo of three Jev tools on one shared client: a guard that vets an agent's tool calls (allow, block or hold), a GitHub Action that labels, prioritises, routes and dedupes issues, and a CLI that adds typed columns to JSONL or CSV rows. Answers Jev is unsure of go to a person or an LLM. <sub>(written by a model)</sub>
  <sub>`Project` · CMaintz · `TS` · call site [`packages/triage/src/triage.ts`](https://github.com/CMaintz/jev-tools/blob/HEAD/packages/triage/src/triage.ts), read by a model 2026-12-31</sub>

- **[jev-trace-classifier](https://github.com/sypherin/jev-trace-classifier)** — Application of TypeSafe Jev (noul judgment primitive) on the collusion.wiki corpus: agent vs human page authorship, head-to-head vs local Qwen3.8-Flash-Next <sub>(upstream description)</sub>
  <sub>`Benchmark` · sypherin · `Py` · call site [`jev_client.py`](https://github.com/sypherin/jev-trace-classifier/blob/HEAD/jev_client.py), read 2026-09-22</sub>

- **[jev-triage](https://github.com/cephalization/jev-triage)** — Uses typeful jev, zero sync to pull and sync large repositories for issue triage <sub>(earlier upstream description)</sub>
  <sub>`Project` · cephalization · `TS` · call site [`apps/api/src/worker/typesafe.ts`](https://github.com/cephalization/jev-triage/blob/HEAD/apps/api/src/worker/typesafe.ts), read 2026-09-22</sub>

- **[jev-triage (danfry1)](https://github.com/danfry1/jev-triage)** — GitHub Action that triages each new issue with one Jev request: a yes/no question per existing repository label, a choice of which recent open issue it duplicates, and whether it is spam, acting only above the confidence you set; spam can be closed automatically. <sub>(written by a model)</sub>
  <sub>`Integration` · danfry1 · `TS` · `noul` · `choice` · call site [`src/main.ts`](https://github.com/danfry1/jev-triage/blob/HEAD/src/main.ts), read by a model 2026-12-16</sub>

- **[jev-vs-cosine](https://github.com/Madheshvivekanandan/jev-vs-cosine)** — Reproducible benchmark that asks Jev which Banking77 intent each message belongs to and compares it with plain embedding cosine similarity, a cross-encoder reranker and a small logistic-regression classifier, with and without labelled examples, plus trick-question and Hinglish probes. <sub>(written by a model)</sub>
  <sub>`Benchmark` · Madheshvivekanandan · `Py` · `choice` · call site [`app/clients/typesafe_jev_decider.py`](https://github.com/Madheshvivekanandan/jev-vs-cosine/blob/HEAD/app/clients/typesafe_jev_decider.py), read by a model 2026-12-28</sub>

- **[jev-vs-pii](https://github.com/alanviollier/jev-vs-pii)** — Measures how well Jev finds personal information to mask, against Presidio, GLiNER, regex and current LLMs, on court judgments and synthetic text. Jev reads each passage with noul and choice questions about which words identify someone and what kind of information they are. <sub>(written by a model)</sub>
  <sub>`Benchmark` · alanviollier · `Py` · `noul` · `choice` · call site [`jev_vs_pii/clients/decisions.py`](https://github.com/alanviollier/jev-vs-pii/blob/HEAD/jev_vs_pii/clients/decisions.py), read by a model 2026-11-17</sub>

- **[jev-wingman](https://github.com/1104480426-hash/jev-wingman)** — 基于 Jev 的聊天决策辅助，不挑 App（QQ / 微信 / 飞书皆可）· An on-device chat co-pilot that returns typed verdicts instead of prose, built on Jev
  <sub>`Project` · 1104480426-hash · `Java` · call site [`app/src/ai/jev/assist/Prefs.java`](https://github.com/1104480426-hash/jev-wingman/blob/HEAD/app/src/ai/jev/assist/Prefs.java), read 2026-09-22</sub>

- **[jev-yt-time-saver](https://github.com/jaibhasin/jev-yt-time-saver)** — A Chrome extension that covers distracting YouTube videos with Jev. Show anyway whenever you want. <sub>(upstream description)</sub>
  <sub>`Plugin` · jaibhasin · `JS` · call site [`background/background.js`](https://github.com/jaibhasin/jev-yt-time-saver/blob/HEAD/background/background.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jevalyzer](https://github.com/killerz3/jevalyzer)** — Grades the coding-agent sessions already on your disk (Claude Code, Codex CLI, opencode, Gemini CLI, Antigravity). Each exchange goes to Jev with 7 or 21 questions (scores, choices and yes-or-no) and the answers become a report of failures and the model you actually prefer. <sub>(written by a model)</sub>
  <sub>`Project` · killerz3 · `TS` · `choice` · `score` · `noul` · call site [`src/core/evaluate.ts`](https://github.com/killerz3/jevalyzer/blob/HEAD/src/core/evaluate.ts), read by a model 2026-11-17</sub>

- **[Jevatar](https://github.com/AppChainAI/Jevatar)** — An AI companion that replies only with facial expressions. Jev (TypeSafe System One) judges your message and picks 1 of 14 moods; blobatar morphs its face. React + Vite + Bun. <sub>(upstream description)</sub>
  <sub>`Project` · appchainai · `TS` · call site [`server.ts`](https://github.com/AppChainAI/Jevatar/blob/HEAD/server.ts), read 2026-09-24</sub>

- **[jevban](https://github.com/FMXExpress/JevBan)** — fail2ban-style daemon for web servers: it follows access logs, flags clients probing for holes, asks a decision model in one batch whether each is really attacking and what it is doing, and bans attackers in the firewall, falling back to its signatures when the model fails. <sub>(written by a model)</sub>
  <sub>`Project` · FMXExpress · `Pas` · `noul` · `choice` · call site [`Ban.Jev.pas`](https://github.com/FMXExpress/JevBan/blob/HEAD/Ban.Jev.pas), read by a model 2026-11-30</sub>

- **[jevbench](https://github.com/GautamTalksDev/jevbench)** — Preregistered, bias-corrected test of TypeSafe Jev's calibration under human disagreement (ChaosNLI, 100 labels per item) <sub>(upstream description)</sub>
  <sub>`Benchmark` · Gautam Khosla · `Py` · `choice` · `noul` · call site [`jevbench/clients/jev.py`](https://github.com/GautamTalksDev/jevbench/blob/HEAD/jevbench/clients/jev.py) · author's conclusion: mixed (author-stated, not reproduced here) · ⚠ `AI-written` `self-submitted`</sub>

- **[jevchik](https://github.com/smixs/jevchik)** — Telegram group bot that asks Jev about each message: a usefulness score from 0 to 4 feeds members' karma, four spam nouls and a profile-promo noul screen newcomers, and a rude noul, a tone choice and nouls for answer, question, thanks and flood shape its replies and moderation. <sub>(written by a model)</sub>
  <sub>`Project` · smixs · `TS` · `noul` · `score` · `choice` · call site [`src/adapters/jev.ts`](https://github.com/smixs/jevchik/blob/HEAD/src/adapters/jev.ts), read by a model 2026-11-14</sub>

- **[Jevest](https://github.com/t7ncke/Jevest)** — GitHub Action for pull request review: a claude -p agent finds issues and a verifier tries to refute them, while Jev triages the pull request, decides whether each finding is published or turned into a question for the author, and picks its labels. <sub>(written by a model)</sub>
  <sub>`Project` · t7ncke · `TS` · `choice` · `noul` · `score` · call site [`src/adapters/typesafe-decision-adapter.ts`](https://github.com/t7ncke/Jevest/blob/HEAD/src/adapters/typesafe-decision-adapter.ts), read by a model 2026-11-14 · ⚠ `3rd-party key` `vendor numbers`</sub>

- **[JevEye](https://github.com/Adityakhalkar/JevEye)** — Ask Jev about an image. A CNN reports what it sees with a calibrated confidence or an abstention; Jev judges what it means. <sub>(upstream description)</sub>
  <sub>`Project` · adityakhalkar · `TS` · call site [`src/lib/jev.ts`](https://github.com/Adityakhalkar/JevEye/blob/HEAD/src/lib/jev.ts), read 2026-09-24</sub>

- **[jevgate](https://github.com/gordonbrander/jevgate)** — Command-line gate for shell pipelines: it reads text on stdin and asks Jev one noul about it, such as whether it reports an outage; when P(yes) clears a threshold the text passes through like a grep match, or a command after -- runs, and otherwise nothing comes out. <sub>(written by a model)</sub>
  <sub>`Project` · gordonbrander · `Rs` · `noul` · call site [`src/provider.rs`](https://github.com/gordonbrander/jevgate/blob/HEAD/src/provider.rs), read by a model 2026-11-08</sub>

- **[jevkit](https://github.com/walidboulanouar/jev-agent-kit)** — Command-line and MCP tools that give agents fast typed decisions from Jev: guard gives a second opinion on an action (allow, ask or deny), rank orders items on a criterion, and triage, grep and compact pick lines or items, each as noul, choice or score questions. <sub>(written by a model)</sub>
  <sub>`Plugin` · walidboulanouar · `JS` · `noul` · `choice` · `score` · call site [`src/client.js`](https://github.com/walidboulanouar/jev-agent-kit/blob/HEAD/src/client.js), read by a model 2026-12-06</sub>

- **[jevkit](https://github.com/bragamat/jevkit)** — Command line toolkit that puts Jev in a coding agent's toolbox: find ranks a file's lines for a question, check tests whether the source backs a claim, triage asks the same questions about many items, and decide, yesno and score return a verdict (act, confirm or rephrase) tuned to the risk. <sub>(written by a model)</sub>
  <sub>`Project` · bragamat · `Go` · `choice` · `noul` · `score` · call site [`internal/typesafe/client.go`](https://github.com/bragamat/jevkit/blob/HEAD/internal/typesafe/client.go), read by a model 2026-11-18 · ⚠ `measured, not adopted`</sub>

- **[Jevmail](https://github.com/hwong103/jevmail)** — Private Gmail triage on Cloudflare Workers: Workers AI's Jev picks each message's category and sender type, answers nouls on whether it needs a reply or an action and scores urgency and importance, filing it into trays; uncertain answers go to Review, and a person's correction sticks. <sub>(written by a model)</sub>
  <sub>`Project` · hwong103 · `TS` · `choice` · `noul` · `score` · call site [`src/server/classification/jev.ts`](https://github.com/hwong103/jevmail/blob/HEAD/src/server/classification/jev.ts), read by a model 2026-12-10</sub>

- **[jevmem](https://github.com/illescasDaniel/jev-mem)** — Long-term memory for AI agents (MCP server, CLI, library and hooks on one SQLite file) that never calls an LLM: Jev decides whether a note is safe, what kind it is, whether it contradicts an older one, which notes matter for a question and whether they are enough. <sub>(written by a model)</sub>
  <sub>`Project` · illescasDaniel · `Py` · `noul` · `choice` · `score` · call site [`src/jevmem/decider.py`](https://github.com/illescasDaniel/jev-mem/blob/HEAD/src/jevmem/decider.py), read by a model 2026-11-15 · ⚠ `vendor numbers`</sub>

- **[jevmod](https://github.com/ohernandezdev/jevmod)** — Moderation for communities and apps, powered by Jev (TypeSafe): probabilities per category, thresholds you own. Discord/Telegram/Reddit bots, CLI, Python, npm, HTTP API, MCP. <sub>(upstream description)</sub>
  <sub>`Plugin` · ohernandezdev · `Py` · call site [`jevmod/judge.py`](https://github.com/ohernandezdev/jevmod/blob/HEAD/jevmod/judge.py), read 2026-09-24</sub>

- **[jevopt](https://github.com/Ramneet-Singh/jevopt)** — Making intelligent compiler optimisation decisions with Jev <sub>(upstream description)</sub>
  <sub>`Project` · ramneet-singh · `Py` · call site [`src/jevopt/cli.py`](https://github.com/Ramneet-Singh/jevopt/blob/HEAD/src/jevopt/cli.py), read 2026-09-22</sub>

- **[jevskill](https://github.com/lazniak/jevskill)** — Agent skill for Claude Code, Codex and 20 other agents that hands big tool output to Jev instead of the main model: it splits a log into blocks, asks Jev which ones matter, and passes only the few relevant lines on. Its script also asks any noul, choice or score question from the command line. <sub>(written by a model)</sub>
  <sub>`Plugin` · lazniak · `Py` · `noul` · `choice` · `score` · call site [`skills/jev/scripts/jev_query.py`](https://github.com/lazniak/jevskill/blob/HEAD/skills/jev/scripts/jev_query.py), read by a model 2026-11-15 · ⚠ `vendor numbers`</sub>

- **[jevslop](https://github.com/TKY-27/JevSlop)** — Jevによるnote記事のAI Slop判定サイト <sub>(upstream description)</sub>
  <sub>`Project` · tky-27 · `TS` · call site [`lib/jev.ts`](https://github.com/TKY-27/JevSlop/blob/HEAD/lib/jev.ts), read 2026-09-22</sub>

- **[JEVsnap](https://github.com/brainstormity/jevsnap)** — Screenshot hotkey for macOS, Linux and Windows that blacks out secrets and personal data before the image reaches the clipboard: after local rules, Jev answers nouls on which OCR lines and words to hide, and an optional check finds what is left with box questions. <sub>(written by a model)</sub>
  <sub>`Project` · brainstormity · `TS` · `noul` · `choice` · call site [`desktop/src/core/jevClient.ts`](https://github.com/brainstormity/jevsnap/blob/HEAD/desktop/src/core/jevClient.ts), read by a model 2026-11-10 · ⚠ `one commit`</sub>

- **[Jevsome Projects](https://github.com/ozers/jevsome-projects)** — A directory of open-source projects that provably call Jev, each linked to its call site; its pipeline can ask Jev, in one request per repository, a choice of section, a noul on whether it is a real project (below 0.5 it is left out) and a score of how substantial it looks. <sub>(written by a model)</sub>
  <sub>`Project` · ozers · `JS` · `choice` · `noul` · `score` · call site [`pipeline/lib/jev.mjs`](https://github.com/ozers/jevsome-projects/blob/HEAD/pipeline/lib/jev.mjs), read by a model 2026-11-26</sub>

- **[Jevsus](https://github.com/2nd1st/Jevsus)** — Probe of what Jev answers when forced to call a statement true or false: one sentence, such as calling someone a dictator, is asked about many subjects in both option orders and several languages, and every probability is published in one table. <sub>(written by a model)</sub>
  <sub>`Benchmark` · 2nd1st · `Py` · `choice` · call site [`run.py`](https://github.com/2nd1st/Jevsus/blob/HEAD/run.py), read by a model 2026-12-13</sub>

- **[JevT++](https://github.com/wiatrM/jevtpp)** — C++20 library that turns runtime text, JSON or objects into enums, booleans and scores through compile-time schemas, with full distributions and explicit abstention. Runs local Laya models in-process (ONNX Runtime or ggml) or Jev through an opt-in remote backend; latency metrics and a Mario demo. <sub>(written by a model)</sub>
  <sub>`SDK` · wiatrm · `C++` · call site [`include/jevt/remote.hpp`](https://github.com/wiatrM/jevtpp/blob/HEAD/include/jevt/remote.hpp), read by a model 2026-10-24</sub>

- **[jevtest](https://github.com/joshhu/jevtest)** — 情緒測謊器：嘴上說「好」，心裡真的好嗎？用 TypeSafe Jev（System One 模型）透過 OpenRouter 即時判斷，並與一般 LLM 對照 <sub>(upstream description)</sub>
  <sub>`Project` · joshhu · `TS` · call site [`main.py`](https://github.com/joshhu/jevtest/blob/HEAD/main.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jevticktrouter](https://github.com/GhrezaKh74/JevTicktRouter)** — A .NET 10 and React 19 application for fast, structured AI-powered ticket triage using TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ghrezakh74 · `C#` · call site [`backend/JevTicketRouter.Application/Jev/Contracts/JevSystemOneRequest.cs`](https://github.com/GhrezaKh74/JevTicktRouter/blob/HEAD/backend/JevTicketRouter.Application/Jev/Contracts/JevSystemOneRequest.cs), read 2026-09-22 · ⚠ `no licence`</sub>

- **[JevTools](https://github.com/RileyCarney/JevTools)** — A local dashboard and CLI demo for Jev: it scores a product review with a six-question fan-out (scores, nouls and a choice) into a composite, classifies topics (choice) and runs custom decisions, logging every request and answer to a local SQLite file. <sub>(written by a model)</sub>
  <sub>`Project` · RileyCarney · `Py` · `choice` · `noul` · `score` · call site [`jev_demo.py`](https://github.com/RileyCarney/JevTools/blob/HEAD/jev_demo.py), read by a model 2026-11-13</sub>

- **[jevtriage](https://github.com/sathariels/jevtriage)** — GitHub Action + CLI: triage PRs with TypeSafe Jev (ready / needs review / risky) with confidence gates and jevcheck-friendly contracts. <sub>(upstream description)</sub>
  <sub>`Project` · sathariels · `Py` · call site [`src/jevtriage/client.py`](https://github.com/sathariels/jevtriage/blob/HEAD/src/jevtriage/client.py), read 2026-09-24</sub>

- **[JevX](https://github.com/vij-sameerb5/JevX)** — CLI and MCP server that finds hardcoded rules that are really judgement calls and asks Jev, per candidate, nouls on whether it needs judgement, has bounded outcomes and should stay exact code, plus choices for the primitive and kind; strong fits are rewritten with the old rule as fallback. <sub>(written by a model)</sub>
  <sub>`Project` · vij-sameerb5 · `TS` · `noul` · `choice` · call site [`packages/typesafe/src/decision.ts`](https://github.com/vij-sameerb5/JevX/blob/HEAD/packages/typesafe/src/decision.ts), read by a model 2026-11-10 · ⚠ `3rd-party key`</sub>

- **[jlink](https://github.com/keltokhy/jlink)** — Record linkage for economists: write the match rule in plain English, get a probability per pair, audit it, cite it. Python, CLI, Stata and R. <sub>(upstream description)</sub>
  <sub>`Project` · keltokhy · `Py` · call site [`bench/local_models.py`](https://github.com/keltokhy/jlink/blob/HEAD/bench/local_models.py), read 2026-09-24</sub>

- **[judge_rails](https://github.com/just-the-v/judge_rails)** — Ruby gem that turns a judgment model's answer about text into an ordinary ActiveRecord attribute: you declare typed questions on a model, it asks Jev and stores the probability as a column that can be indexed, sorted and paginated and is kept up to date. <sub>(written by a model)</sub>
  <sub>`SDK` · just-the-v · `Rb` · call site [`lib/judge/configuration.rb`](https://github.com/just-the-v/judge_rails/blob/HEAD/lib/judge/configuration.rb), read by a model 2026-12-14</sub>

- **[judgekit](https://github.com/lexingtonhibiki/judgekit)** — Python library and CLI that runs one YAML task (classify, route, score or verify) with free local keyword rules first, then a model. Its TypeSafe provider asks Jev one question per input: a choice over the task's labels, a score on its levels, or a noul for verify. <sub>(written by a model)</sub>
  <sub>`Project` · lexingtonhibiki · `Py` · `choice` · `score` · `noul` · call site [`judgekit/providers/typesafe.py`](https://github.com/lexingtonhibiki/judgekit/blob/HEAD/judgekit/providers/typesafe.py), read by a model 2026-11-15</sub>

- **[kblam](https://github.com/hungryboygeorge/kblam)** — Not Jev: a flat-file knowledge base that stops LLM agents from storing findings that duplicate or override others. Each new finding is compared with the most similar ones in Jev's request shape, a relation choice and a revision noul, sent by default to Liquid's decision model on OpenRouter. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · hungryboygeorge · `Py` · `choice` · `noul` · cited file [`src/kblam/decider.py`](https://github.com/hungryboygeorge/kblam/blob/HEAD/src/kblam/decider.py), read by a model 2026-12-31 · ⚠ `not Jev itself`</sub>

- **[lark-mbti-jev](https://github.com/akiiwa-games/lark-mbti-jev)** — Windows overlay for Feishu / Lark group chats that syncs history with lark-cli and asks Jev, per speaker, a choice on each MBTI axis (E/I, S/N, T/F, J/P) and one among the 16 types, with an unknown option; a label shows beside the name only when its probability clears a threshold. <sub>(written by a model)</sub>
  <sub>`Project` · akiiwa-games · `Py` · `choice` · call site [`feishu_mbti/classifier.py`](https://github.com/akiiwa-games/lark-mbti-jev/blob/HEAD/feishu_mbti/classifier.py), read by a model 2026-11-24</sub>

- **[Laya vs Jev on Open Food Facts](https://github.com/godatadriven/laya-vs-jev-on-open-food-facts-dataset)** — Benchmark that asks Jev and the open Laya decision model three questions about 90,000 Open Food Facts products, its food group, whether it is ultra-processed and its Nutri-Score, and scores them against the dataset's own labels, with calibration, throughput and cost. <sub>(written by a model)</sub>
  <sub>`Benchmark` · godatadriven · `Py` · `choice` · `noul` · `score` · call site [`harness/client.py`](https://github.com/godatadriven/laya-vs-jev-on-open-food-facts-dataset/blob/HEAD/harness/client.py), read by a model 2026-12-15 · ⚠ `no licence`</sub>

- **[legends-jev](https://github.com/avalonreset/legends-jev)** — Decision adviser for an operator choosing the next app, browser, document or local SEO review action: Jev picks one candidate action or unknown, a noul flags thin evidence and a score rates support. With screenshots or photos it also checks text, locates targets and verifies storefront signs. <sub>(written by a model)</sub>
  <sub>`Plugin` · avalonreset · `Py` · `choice` · `noul` · `score` · call site [`legends_jev/core.py`](https://github.com/avalonreset/legends-jev/blob/HEAD/legends_jev/core.py), read by a model 2026-11-19</sub>

- **[Liuyao · 六爻](https://github.com/masonweb3/liuyao)** — I Ching divination site in which Jev only reads the user's question: a choice sorts it into a topic, which picks the use god for the reading, and nouls screen out self-harm, emergencies and gambling and check the question is sincere; the chart and the verdict come from deterministic rules. <sub>(written by a model)</sub>
  <sub>`Project` · masonweb3 · `TS` · `choice` · `noul` · call site [`src/pages/api/judge.ts`](https://github.com/masonweb3/liuyao/blob/HEAD/src/pages/api/judge.ts), read by a model 2026-11-25</sub>

- **[Mailhub](https://github.com/IshanVats-6/mailhub)** — Gmail sorter that grows company-specific labels: Jev picks the best existing label for each email given a description of the company and says whether it is waiting on the user, and Claude handles only the mail that needs real judgment. <sub>(written by a model)</sub>
  <sub>`Project` · IshanVats-6 · `Py` · `choice` · `noul` · call site [`mailhub/classifier.py`](https://github.com/IshanVats-6/mailhub/blob/HEAD/mailhub/classifier.py), read by a model 2027-01-02</sub>

- **[Mastering TypeSafe Jev (companion code)](https://github.com/udooz/mastering-jev-and-kev-book)** — Companion code for a book on moving small judgments in software into Jev: every chapter ships working Python and a mini-project, building two capstones, including a triage system, on one shared decision client that asks Jev typed questions. <sub>(written by a model)</sub>
  <sub>`Tutorial` · udooz · `Py` · `noul` · `choice` · `score` · call site [`capstone-project/src/triage/jev_client.py`](https://github.com/udooz/mastering-jev-and-kev-book/blob/HEAD/capstone-project/src/triage/jev_client.py), read by a model 2026-12-16</sub>

- **[mbc2 (AI video censor and auto-cutter)](https://github.com/Khalil-Alturk/mbc2)** — Self-hosted Rust desktop app that makes local videos family-friendly: Jev answers yes/no questions about sampled frames against plain-English criteria such as nudity or kissing, and FFmpeg cuts the flagged shots at shot boundaries. <sub>(written by a model)</sub>
  <sub>`Project` · Khalil-Alturk · `Rs` · `noul` · call site [`src/provider.rs`](https://github.com/Khalil-Alturk/mbc2/blob/HEAD/src/provider.rs), read by a model 2027-01-01</sub>

- **[Mechanical Jev](https://github.com/Lasimeri/Mechanical-Jev)** — Rust client, command line and terminal interface for System One questions. Besides one-off queries, its gate acts, asks for review or escalates on each answer, label and rank run questions over many inputs, and a Claude Code hook asks you before a shell command it reads as risky. <sub>(written by a model)</sub>
  <sub>`SDK` · Lasimeri · `Rs` · `noul` · `choice` · `score` · call site [`src/client.rs`](https://github.com/Lasimeri/Mechanical-Jev/blob/HEAD/src/client.rs), read by a model 2026-11-17 · ⚠ `vendor numbers`</sub>

- **[MedDecide](https://github.com/abhinand5/MedDecide)** — Not Jev: Osler-9B and Osler-4B, open medical decision models that return calibrated probabilities for noul, choice and score questions about a clinical state, asked in Jev's request shape through a system_one method, plus MedDecide-Bench, a 14-model benchmark the authors' Osler-9B tops. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · abhinand5 · `Py` · `noul` · `choice` · `score` · cited file [`scripts/bench/eval_public_bench.py`](https://github.com/abhinand5/MedDecide/blob/HEAD/scripts/bench/eval_public_bench.py), read by a model 2026-12-24 · ⚠ `not Jev itself` `no licence` `vendor numbers`</sub>

- **[Medplum Provider + Jev](https://github.com/vintasoftware/medplum-provider-jev)** — Guided demo in the Medplum Provider App: when a follow-up visit is finished, a Medplum Bot asks Jev whether the note's dose of each medication agrees with the outside discharge summary (choice), which sentence states it (choice) and whether the note mentions the hospital stay (noul). <sub>(written by a model)</sub>
  <sub>`Project` · vintasoftware · `TS` · `choice` · `noul` · call site [`provider/bots/consistency.ts`](https://github.com/vintasoftware/medplum-provider-jev/blob/HEAD/provider/bots/consistency.ts), read by a model 2026-11-15 · ⚠ `no licence` `vendor numbers`</sub>

- **[Memworthy](https://github.com/AfnanHussain10/Memworthy)** — Python library deciding what an agent should remember: for each candidate it asks a decision model typed questions, such as whether it is a lasting fact or a passing state, whose fact it is, whether it corrects an old one or holds a secret; a policy turns the answers into store, update or ignore. <sub>(written by a model)</sub>
  <sub>`SDK` · AfnanHussain10 · `Py` · `noul` · `choice` · `score` · call site [`src/memworthy/judges/jev.py`](https://github.com/AfnanHussain10/Memworthy/blob/HEAD/src/memworthy/judges/jev.py), read by a model 2026-12-13</sub>

- **[metis](https://github.com/Ayush0054/metis)** — Metis: automatic GitHub issue triage powered by TypeSafe AI Jev. A reusable GitHub Action. <sub>(upstream description)</sub>
  <sub>`Project` · ayush0054 · `Py` · call site [`src/metis_workflow/integrations/jev.py`](https://github.com/Ayush0054/metis/blob/HEAD/src/metis_workflow/integrations/jev.py), read by a model 2026-11-05</sub>

- **[Mood Pixels](https://github.com/mahshid/mood-pixels)** — Small mood tracker: you pick one of five moods yourself or ask Jev to suggest one from your note with a choice question, plus whether to show a self-care nudge, and review the suggestion before saving. <sub>(written by a model)</sub>
  <sub>`Project` · mahshid · `TS` · `choice` · `noul` · call site [`src/app/api/jev/route.ts`](https://github.com/mahshid/mood-pixels/blob/HEAD/src/app/api/jev/route.ts), read by a model 2026-12-21</sub>

- **[Multi-Decision (KiraAI plugin)](https://github.com/2skr1996-cloud/kira-ai-plugin-multi-decision)** — KiraAI chat plugin that decides when a bot speaks in a group chat and how much history it carries. Its Jev step asks a decision model whether to reply now, as a reply or no-reply choice through the host or one noul through a System One endpoint; a chat model then writes. <sub>(written by a model)</sub>
  <sub>`Plugin` · 2skr1996-cloud · `Py` · `choice` · `noul` · call site [`state/jev_phase.py`](https://github.com/2skr1996-cloud/kira-ai-plugin-multi-decision/blob/HEAD/state/jev_phase.py), read by a model 2026-11-30</sub>

- **[mysql-ailike](https://github.com/maayanlevy/mysql-ailike)** — Natural-language row filtering for MySQL, powered by TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Plugin` · maayanlevy · `C++` · call site [`src/typesafe.h`](https://github.com/maayanlevy/mysql-ailike/blob/HEAD/src/typesafe.h), read 2026-09-24</sub>

- **[n8n-nodes-jev-classification](https://github.com/khmuhtadin/n8n-nodes-jev-classification)** — n8n community node for Jev by TypeSafe AI: classify, score and check text with calibrated probabilities. Parallel requests and multi-item batching. <sub>(upstream description)</sub>
  <sub>`Project` · khmuhtadin · `TS` · call site [`nodes/JevClassification/JevClassification.node.ts`](https://github.com/khmuhtadin/n8n-nodes-jev-classification/blob/HEAD/nodes/JevClassification/JevClassification.node.ts), read 2026-09-22</sub>

- **[Neutron Email Triage](https://github.com/geneonosis/neutron-email-triage)** — Desktop app and CLI that triages a Proton Mail inbox through Proton Mail Bridge: Jev sorts each email into keep, archive, review, trash or other with one choice question, with review as the safe default when unsure. <sub>(written by a model)</sub>
  <sub>`Project` · geneonosis · `TS` · `choice` · call site [`worker.ts`](https://github.com/geneonosis/neutron-email-triage/blob/HEAD/worker.ts), read by a model 2026-12-20</sub>

- **[notiq](https://github.com/chengyongru/notiq)** — Native Android notification filtering with natural-language rules, powered by Jev or self-hosted FastJev. <sub>(upstream description)</sub>
  <sub>`Project` · chengyongru · `Kt` · call site [`app/src/main/java/dev/notiq/data/Settings.kt`](https://github.com/chengyongru/notiq/blob/HEAD/app/src/main/java/dev/notiq/data/Settings.kt), read 2026-09-24 · ⚠ `one commit` `no licence`</sub>

- **[NYC 311 JEV Heatmaps](https://github.com/Jev-Engineering/jev-311-heatmap)** — Research demo that asks Jev about NYC 311 complaint descriptions: the potential impact of the condition if it exists as described (score), whether it is a plausible safety hazard (noul) and its issue category (choice), then maps the cached answers on a 500-metre grid. <sub>(written by a model)</sub>
  <sub>`Project` · CompleteTech-LLC-AI-Research · `Py` · `score` · `noul` · `choice` · call site [`generate_heatmap.py`](https://github.com/Jev-Engineering/jev-311-heatmap/blob/HEAD/generate_heatmap.py), read by a model 2026-11-20</sub>

- **[omp-jevens-classifier](https://github.com/STRML/omp-jevens-classifier)** — Jev-powered model-judged permission gate for OMP (TypeSafe System One) <sub>(upstream description)</sub>
  <sub>`Project` · strml · `TS` · call site [`jev.ts`](https://github.com/STRML/omp-jevens-classifier/blob/HEAD/jev.ts), read 2026-09-22 · ⚠ `archived`</sub>

- **[omp-jevify](https://github.com/ericjuta/omp-jevify)** — Oh My Pi plugin with a jevify skill and an extraction tool: it prepares source-backed evidence, then has Jev judge repeated rubric questions through the host's judge_batch, such as whether changed hunks match a stated contract or review findings match the cited code. <sub>(written by a model)</sub>
  <sub>`Plugin` · ericjuta · `Py` · call site [`skills/jevify/jevify.py`](https://github.com/ericjuta/omp-jevify/blob/HEAD/skills/jevify/jevify.py), read by a model 2026-12-24</sub>

- **[one-system](https://github.com/rawwerks/one-system)** — Use local and hosted classifiers aka decision models aka Jev-like models, all through a single TypeSafe API <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · rawwerks · `TS` · cited file [`examples/public_release_review.py`](https://github.com/rawwerks/one-system/blob/HEAD/examples/public_release_review.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[onesie](https://github.com/frodi-karlsson/onesie)** — Command line tool that gates scripts and CI on Jev: --pick asks a choice, --rate a score and a plain question a noul, and thresholds turn each answer into an exit code (0 pass, 1 block, 7 unsure: hand off to a person). It ships a shell-safety gate, a GitHub Action and a Claude Code plugin. <sub>(written by a model)</sub>
  <sub>`Project` · frodi-karlsson · `Go` · `choice` · `score` · `noul` · call site [`internal/plan/wire.go`](https://github.com/frodi-karlsson/onesie/blob/HEAD/internal/plan/wire.go), read by a model 2026-11-17</sub>

- **[Optio-Audio-Jev](https://github.com/idiap/optio-audio-jev)** — Two open audio decision models from Idiap: ask a choice, yes/no or 1-to-5 question about a clip and get a calibrated probability for every answer from one forward pass, served by optio-serve in Jev's /v1/systemone request shape with the audio inline. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · idiap · `Py` · `choice` · `noul` · `score` · cited file [`examples/api_client.py`](https://github.com/idiap/optio-audio-jev/blob/HEAD/examples/api_client.py), read by a model 2026-12-25 · ⚠ `not Jev itself`</sub>

- **[pgdocket](https://github.com/ElyasEbrahim/pgdocket)** — Durable decisions for Postgres: you declare a question about your rows once, such as whether a complaint is about debt collection, and pgdocket asks Jev, stores each answer as versioned data, keeps it current as rows change and calibrates it against your own labels. <sub>(written by a model)</sub>
  <sub>`Project` · ElyasEbrahim · `Py` · `noul` · `choice` · call site [`pgdocket/backend.py`](https://github.com/ElyasEbrahim/pgdocket/blob/HEAD/pgdocket/backend.py), read by a model 2026-12-19</sub>

- **[Photo Ferret](https://github.com/jonessteven/photo-ferret)** — Photo gallery whose filters come from Jev: for each uploaded photo it asks Jev in one request how much sky, water or snow it shows, how dramatic or wild it is (scores), whether it shows people, wildlife or birds (nouls) and its primary subject (choice), plus a quality score. <sub>(written by a model)</sub>
  <sub>`Project` · jonessteven · `TS` · `score` · `noul` · `choice` · call site [`server/jev.ts`](https://github.com/jonessteven/photo-ferret/blob/HEAD/server/jev.ts), read by a model 2026-11-16</sub>

- **[pi-jev-todo-audit](https://github.com/xz-dev/pi-jev-todo-audit)** — Pi extension that checks whether the rpiv-todo board matches the work a coding session visibly did. For each task it asks choice questions, such as which transition the evidence supports and which source backs it, and gives advice; it never changes the board itself. <sub>(written by a model)</sub>
  <sub>`Plugin` · xz-dev · `TS` · `choice` · call site [`questions.ts`](https://github.com/xz-dev/pi-jev-todo-audit/blob/HEAD/questions.ts), read by a model 2026-11-17</sub>

- **[pi-jfiles](https://github.com/fr0ziii/pi-jfiles)** — Pi extension that asks your own typed questions about whole project files through Pi's codemode: each selected file goes to Jev with yes/no, choice and score questions, such as whether it checks permissions or which layer it belongs to, and paths come back with answers and coverage. <sub>(written by a model)</sub>
  <sub>`Plugin` · fr0ziii · `TS` · `noul` · `choice` · `score` · call site [`src/file-classification.ts`](https://github.com/fr0ziii/pi-jfiles/blob/HEAD/src/file-classification.ts), read by a model 2026-11-28</sub>

- **[playwright-jev](https://github.com/AdriaanVE/playwright-jev)** — Add-on for @playwright/test that asks Jev small typed questions where a suite would rerun everything or spend an LLM turn: a choice for a failure's root cause that drives retry and heal, scores to prune snapshots and order tests, nouls to verify steps and assertions, and a choice to heal locators. <sub>(written by a model)</sub>
  <sub>`Plugin` · AdriaanVE · `TS` · `choice` · `noul` · `score` · call site [`src/providers/openrouter.ts`](https://github.com/AdriaanVE/playwright-jev/blob/HEAD/src/providers/openrouter.ts), read by a model 2026-11-23</sub>

- **[pm-decisions](https://github.com/geektuhin123/pm-decisions)** — Claude Code plugin and MCP server that gives Claude nine product-management decisions as tools: each, such as triaging feedback, finding backlog duplicates or checking a story is ready, becomes choice, score and noul questions for Jev, and low-confidence answers go back to the PM. <sub>(written by a model)</sub>
  <sub>`Plugin` · geektuhin123 · `Py` · `choice` · `score` · `noul` · call site [`src/pm_jev/engine.py`](https://github.com/geektuhin123/pm-decisions/blob/HEAD/src/pm_jev/engine.py), read by a model 2026-12-02</sub>

- **[pm-jev](https://github.com/unbraind/pm-jev)** — Extension for pm-cli that asks typed choice, score and yes/no questions about project-management items and writes only fields whose probability clears a set threshold, each with a receipt comment; code keeps candidate ranking, priority mapping and history. <sub>(written by a model)</sub>
  <sub>`Plugin` · unbraind · `TS` · `choice` · `noul` · `score` · call site [`index.ts`](https://github.com/unbraind/pm-jev/blob/HEAD/index.ts), read by a model 2026-12-23</sub>

- **[Press O'Clock](https://github.com/alvillalta/press-oclock)** — Agentic RAG assistant for journalists that collects press releases from email and answers questions about them. Jev, through LangChain's TypeSafe classifier, triages incoming mail: whether the body has enough content, and whether it is spam or toxic. <sub>(written by a model)</sub>
  <sub>`Project` · alvillalta · `Py` · `noul` · call site [`backend/app/integrations/typesafe_client.py`](https://github.com/alvillalta/press-oclock/blob/HEAD/backend/app/integrations/typesafe_client.py), read by a model 2026-12-13</sub>

- **[Privatemode Decisions vs. TypeSafe Jev vs. Laya](https://github.com/edgelesssys/privatemode-decisions-benchmark)** — Compares speed, accuracy, calibration and cost of three decision models on labelled public data. Each item goes to Jev as one choice question with the same state, options and instruction as Edgeless's Privatemode Decisions and the local Laya model get. <sub>(written by a model)</sub>
  <sub>`Benchmark` · edgelesssys · `Py` · `choice` · call site [`bench/adapters.py`](https://github.com/edgelesssys/privatemode-decisions-benchmark/blob/HEAD/bench/adapters.py), read by a model 2026-11-17 · ⚠ `vendor numbers`</sub>

- **[progressgate](https://github.com/AshutoshVJTI/progressgate)** — Detect semantic stagnation in AI agent loops <sub>(upstream description)</sub>
  <sub>`Project` · ashutoshvjti · `TS` · call site [`experiments/jev-client.ts`](https://github.com/AshutoshVJTI/progressgate/blob/HEAD/experiments/jev-client.ts), read 2026-09-22</sub>

- **[Pálpito para 30X](https://github.com/blockstars-labs/30x-JEV)** — Spanish prototype deciding, per sign-up, what 30X sends, to whom and when: one Jev call asks the person's role, pain and goal (choices), intent (score) and whether the profile is genuine (noul); code rules pick the program and action or hand off to a person, and Jev nouls check each drafted message. <sub>(written by a model)</sub>
  <sub>`Project` · blockstars-labs · `Py` · `choice` · `score` · `noul` · call site [`app/jev.py`](https://github.com/blockstars-labs/30x-JEV/blob/HEAD/app/jev.py), read by a model 2026-11-23 · ⚠ `no licence`</sub>

- **[Qualixar Jev Decision Layer](https://github.com/qualixar/decision-layer)** — Plugin and local MCP server that lets an agent hand Jev one closed question at a time, such as which tool, skill or format fits, whether a draft meets its brief, or which team a request belongs to, from 55 recipes; local policy gates check each typed answer and record a receipt. <sub>(written by a model)</sub>
  <sub>`Plugin` · qualixar · `Py` · `choice` · `score` · `noul` · call site [`plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py`](https://github.com/qualixar/decision-layer/blob/HEAD/plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py), read by a model 2026-11-10</sub>

- **[Quiet Feed](https://github.com/briwilcox/quiet-feed)** — Chrome extension that hides rage bait, LLM slop, AI video slop and topics you choose from the X home timeline: Jev, the default judge, answers one yes/no question per filter about each post's text and media labels, and a hidden post collapses to one line you can undo. <sub>(written by a model)</sub>
  <sub>`Plugin` · briwilcox · `TS` · `noul` · call site [`src/background/jev.ts`](https://github.com/briwilcox/quiet-feed/blob/HEAD/src/background/jev.ts), read by a model 2026-11-30</sub>

- **[reflex](https://github.com/starttoaster/reflex)** — Alertmanager webhook receiver that routes each alert group to an urgent or an informational Discord channel. Jev chooses page now or informational (choice) and gives a 0-4 urgency score that is only logged; when Jev is slow, unsure or down, label rules route instead, and groups only escalate. <sub>(written by a model)</sub>
  <sub>`Project` · starttoaster · `Go` · `choice` · `score` · call site [`internal/jev/client.go`](https://github.com/starttoaster/reflex/blob/HEAD/internal/jev/client.go), read by a model 2026-11-18</sub>

- **[Resurface](https://github.com/dolevhayut/resurface)** — Resume screening over a candidate database you already have: an LLM writes the screening questions once per job, Jev answers them for every resume as choice and noul questions, and each answer quotes the resume line that proves it. <sub>(written by a model)</sub>
  <sub>`Project` · dolevhayut · `TS` · `choice` · `noul` · call site [`src/lib/providers.ts`](https://github.com/dolevhayut/resurface/blob/HEAD/src/lib/providers.ts), read by a model 2026-12-08 · ⚠ `vendor numbers`</sub>

- **[RouteWithJev for Apache NiFi](https://github.com/gbesse/nifi-jev)** — Apache NiFi processor that routes each text FlowFile by asking Jev a yes/no question you set, such as whether a message describes an outage needing a person. Clear answers go to yes or no, probabilities near 0.5 and oversized inputs to review, and API errors to failure. <sub>(written by a model)</sub>
  <sub>`Integration` · gbesse · `Java` · `noul` · call site [`processor/src/main/java/io/github/gbesse/nifi/jev/RouteWithJev.java`](https://github.com/gbesse/nifi-jev/blob/HEAD/processor/src/main/java/io/github/gbesse/nifi/jev/RouteWithJev.java), read by a model 2026-12-15</sub>

- **[rubikjev](https://github.com/0xtrou/rubikjev)** — Challenge the Jev's intelligence in Rubik Cube puzzles <sub>(upstream description)</sub>
  <sub>`Project` · 0xtrou · `TS` · call site [`src/server/jev-engine.ts`](https://github.com/0xtrou/rubikjev/blob/HEAD/src/server/jev-engine.ts), read 2026-09-22 · ⚠ `no licence` `archived`</sub>

- **[Scientific Decision Evaluation](https://github.com/bydeng01/scientific-decision-eval)** — Code and data for the paper "Jev for Scientific Decisions": 20 choices in 10 cases from published studies, each asking which relation holds between samples. It asks Jev through OpenRouter's decisions API, five times per case, and scores the choices, outputs and labels. <sub>(written by a model)</sub>
  <sub>`Benchmark` · bydeng01 · `Py` · `choice` · call site [`development/s2_execution/providers.py`](https://github.com/bydeng01/scientific-decision-eval/blob/HEAD/development/s2_execution/providers.py), read by a model 2026-11-16</sub>

- **[Second Judge](https://github.com/xenstar/second-judge)** — MCP server for coding agents: 12 typed tools ask Jev Choice, Score, and Noul questions to verify claims against evidence, screen untrusted content before it enters context, review diffs, and gate completion claims; malformed or low-confidence answers fail closed. <sub>(written by a model)</sub>
  <sub>`Plugin` · xenstar · `TS` · `choice` · `score` · `noul` · call site [`src/server.ts`](https://github.com/xenstar/second-judge/blob/HEAD/src/server.ts), read by a model 2026-12-16 · ⚠ `self-submitted`</sub>

- **[secondlayer](https://github.com/ryanwaits/secondlayer)** — Decoded Stacks data in your own database. Self-hosted. <sub>(earlier upstream description)</sub>
  <sub>`Project` · ryanwaits · `TS` · call site [`scripts/ops/jev-fault-triage.ts`](https://github.com/ryanwaits/secondlayer/blob/HEAD/scripts/ops/jev-fault-triage.ts), read 2026-09-22</sub>

- **[semantic-lint](https://github.com/schalkneethling/semantic-lint)** — Spike of a semantic linter for HTML and code: each rule asks Jev atomic yes/no and choice questions about a candidate, such as whether a field's label asks for free text while the input is a number, or whether link text says where it goes, and reports problems with a probability. <sub>(written by a model)</sub>
  <sub>`Project` · schalkneethling · `TS` · `noul` · `choice` · call site [`src/engine/client.ts`](https://github.com/schalkneethling/semantic-lint/blob/HEAD/src/engine/client.ts), read by a model 2026-12-13</sub>

- **[SignalLens](https://github.com/xinian5216/chat-signal-analyzer)** — Local-first analyzer of emotional and relationship signals in chat exports: after redaction, it asks Jev each message window's emotion and intent and scores warmth, engagement, special attention and evidence strength, then builds a relationship profile with fixed formulas. <sub>(written by a model)</sub>
  <sub>`Project` · xinian5216 · `Py` · `choice` · `score` · call site [`analyzer.py`](https://github.com/xinian5216/chat-signal-analyzer/blob/HEAD/analyzer.py), read by a model 2026-12-27</sub>

- **[slop-block](https://github.com/alexzomai/slop-block)** — Chrome extension that filters the YouTube feed by tags you write in plain language: for each video card Jev answers whether it matches each enabled tag, and the extension keeps only matching videos or hides them, caching each decision for at most 30 days. <sub>(written by a model)</sub>
  <sub>`Plugin` · alexzomai · `TS` · `noul` · call site [`src/background/jev.ts`](https://github.com/alexzomai/slop-block/blob/HEAD/src/background/jev.ts), read by a model 2026-11-30</sub>

- **[Smart Actions for Eidos](https://github.com/eidos-space/eidos-smart-actions-plugin)** — Eidos plugin for reusable actions on table rows: you pick input fields, define rules and choose output fields, and Jev classifies requests, flags urgency and scores feedback, writing the answers back into your .eidos file. A chat model can draft an action for you to review. <sub>(written by a model)</sub>
  <sub>`Plugin` · eidos-space · `TS` · `choice` · `noul` · `score` · call site [`src/core.ts`](https://github.com/eidos-space/eidos-smart-actions-plugin/blob/HEAD/src/core.ts), read by a model 2026-12-20</sub>

- **[SmartDoc Vision](https://github.com/ImYoyoData/smart-doc-vision)** — Archive and document review platform in Go and Vue: beside general LLMs it sends scanned files, drawings and text to Jev with choice and yes/no questions from each review configuration, and keeps the results traceable for human re-review. <sub>(written by a model)</sub>
  <sub>`Project` · ImYoyoData · `Go` · `choice` · `noul` · call site [`backend/internal/ai/jev.go`](https://github.com/ImYoyoData/smart-doc-vision/blob/HEAD/backend/internal/ai/jev.go), read by a model 2027-01-01</sub>

- **[Social Risk · Qwen3-VL + Jev](https://github.com/TianJinWeiBoss520/social-risk-qwen-jev)** — Research project on misogyny in Chinese image-and-text memes: a LoRA-tuned Qwen3-VL turns each post into structured evidence, and Jev answers one noul under a fixed policy on whether the post attacks or demeans women; code turns the probability into risk bands. <sub>(written by a model)</sub>
  <sub>`Project` · TianJinWeiBoss520 · `Py` · `noul` · call site [`experiments/v1/src/run_ltedi_jev_cloud20.py`](https://github.com/TianJinWeiBoss520/social-risk-qwen-jev/blob/HEAD/experiments/v1/src/run_ltedi_jev_cloud20.py), read by a model 2026-11-10</sub>

- **[StopSpam](https://github.com/htearih/stopspam-jev-bot)** — Telegram bot that removes spam and scam messages from group chats: it asks Jev several narrow questions about each message, such as whether it is unsolicited promotion, a fake-earnings or crypto scam, phishing or a request for credentials, and skips members who have posted cleanly for a while. <sub>(written by a model)</sub>
  <sub>`Project` · htearih · `JS` · `choice` · `score` · `noul` · call site [`tgcloud/lib/core/jev.js`](https://github.com/htearih/stopspam-jev-bot/blob/HEAD/tgcloud/lib/core/jev.js), read by a model 2026-12-27 · ⚠ `no licence`</sub>

- **[Strayguard](https://github.com/Eve2512/Strayguard)** — Git pre-commit hook that asks Jev whether each new file belongs in your repository, catching scratch scripts, debug dumps, build output and local config before they are committed, in under a second and with no configuration. <sub>(written by a model)</sub>
  <sub>`Project` · Eve2512 · `Py` · `choice` · call site [`src/strayguard/jev.py`](https://github.com/Eve2512/Strayguard/blob/HEAD/src/strayguard/jev.py), read by a model 2026-12-28</sub>

- **[sys1bench](https://github.com/rssr25/sys1bench)** — A benchmark for typed System One decision models on generated, policy-labelled data. It runs Jev 1.13 (hosted), Laya and Kev (local) on accuracy across question wordings, calibration relative to noise, selective prediction and cost, ordinal scores and latency, and publishes the figures. <sub>(written by a model)</sub>
  <sub>`Benchmark` · rssr25 · `Py` · `choice` · `score` · `noul` · call site [`src/sys1bench/adapters/jev_typesafe.py`](https://github.com/rssr25/sys1bench/blob/HEAD/src/sys1bench/adapters/jev_typesafe.py), read by a model 2026-12-31</sub>

- **[System One Bench](https://github.com/alilibx/system-one-bench)** — Benchmark that sends byte-identical state and question bodies to Jev and other decision models, through OpenRouter, the TypeSafe API or local servers, and scores accuracy, calibration, latency and cost on 16 frozen labelled datasets in English, French and Arabic, with a vision track. <sub>(written by a model)</sub>
  <sub>`Benchmark` · alilibx · `Py` · `noul` · `choice` · `score` · call site [`run_jev.py`](https://github.com/alilibx/system-one-bench/blob/HEAD/run_jev.py), read by a model 2026-12-01</sub>

- **[Tab Sorter](https://github.com/AstonyCat/jev-tab-grouper)** — Chrome extension that sorts every tab in a window into named, coloured groups. Its rules engine asks Jev one choice per tab, over the groups you define, in a single request; a tab whose answer falls below 0.6 confidence goes to a review group. <sub>(written by a model)</sub>
  <sub>`Plugin` · AstonyCat · `JS` · `choice` · call site [`grouper.js`](https://github.com/AstonyCat/jev-tab-grouper/blob/HEAD/grouper.js), read by a model 2026-11-16</sub>

- **[tab-bouncer](https://github.com/MANISH007700/tab-bouncer)** — Chrome extension that closes the tabs you don't need, judged by TypeSafe's Jev in one call. Tell it what you're doing; it shows the rest the door. <sub>(upstream description)</sub>
  <sub>`Plugin` · manish007700 · `JS` · call site [`judge.js`](https://github.com/MANISH007700/tab-bouncer/blob/HEAD/judge.js), read 2026-09-24</sub>

- **[TetraJev](https://github.com/feiliuem/tetrajev)** — Benchmark of TetraJev, a decision layer that reads two frozen open-weight Qwen3.5 models four ways with no fine-tuning or distillation, against Jev 1.13 on decision, classification and reranking suites; its scripts send Jev the same items through /v1/systemone for the comparison. <sub>(written by a model)</sub>
  <sub>`Benchmark` · feiliuem · `Py` · `choice` · call site [`scripts/run_jev_api.py`](https://github.com/feiliuem/tetrajev/blob/HEAD/scripts/run_jev_api.py), read by a model 2026-12-24 · ⚠ `vendor numbers`</sub>

- **[Text classification with Jev](https://github.com/abhydesai/jev-text-classification)** — Runs Jev as a zero-shot text classifier with one choice question per document on IMDB, AG News and Banking77, and compares it with two chat models and a fine-tuned DistilBERT on accuracy and cost. <sub>(written by a model)</sub>
  <sub>`Benchmark` · abhydesai · `Py` · `choice` · call site [`classify_with_jev.py`](https://github.com/abhydesai/jev-text-classification/blob/HEAD/classify_with_jev.py), read by a model 2026-12-19</sub>

- **[trading-bot-jev](https://github.com/Spykoninho/trading-bot-jev)** — Crypto trend-following bot, paper trading by default, that has Jev read each news item: which asset it concerns (choice), its expected price impact (score), whether it is material or a hostile regulatory action (nouls), plus questions per source. Code turns these into a small bias and a buy veto. <sub>(written by a model)</sub>
  <sub>`Project` · Spykoninho · `TS` · `choice` · `score` · `noul` · call site [`src/brain.ts`](https://github.com/Spykoninho/trading-bot-jev/blob/HEAD/src/brain.ts), read by a model 2026-11-18 · ⚠ `vendor numbers`</sub>

- **[triagedy](https://github.com/m0rphtail/triagedy)** — Alert triage as a UNIX filter: JSONL security alerts in, typed decisions out. Runs on TypeSafe Jev or a local model; policy routing stays in code. <sub>(upstream description)</sub>
  <sub>`Project` · m0rphtail · `Rs` · call site [`src/backends/jev.rs`](https://github.com/m0rphtail/triagedy/blob/HEAD/src/backends/jev.rs), read 2026-09-22</sub>

- **[twitter-jev-guard](https://github.com/qs-lll/twitter-jev-guard)** — Uses TypeSafe Jev to spot low-quality, spam and advertising posts on the X/Twitter timeline and stamps a conspicuous translucent watermark over their text.
  <sub>`Plugin` · qs-lll · `JS` · call site [`extension/background.js`](https://github.com/qs-lll/twitter-jev-guard/blob/HEAD/extension/background.js), read 2026-09-24 · ⚠ `no licence`</sub>

- **[TypeCheck](https://github.com/jev-engineering/typecheck)** — Discord moderation bot, formerly Jev Image Guard. For each text or image rule it asks Jev nouls such as whether the post meets the policy, gives enough context and promotes the conduct, and a choice for what the author is doing; reference rules ask whether an image matches a stored one. <sub>(written by a model)</sub>
  <sub>`Project` · jev-engineering · `TS` · `noul` · `choice` · call site [`server/jev.ts`](https://github.com/jev-engineering/typecheck/blob/HEAD/server/jev.ts), read by a model 2026-11-21</sub>

- **[typesafe-ai-playground](https://github.com/markjaquith/typesafe-ai-playground)** — A playground for experiments around Jev, TypeSafe's System One model. <sub>(upstream description)</sub>
  <sub>`Project` · markjaquith · `Rs` · call site [`src/typesafe.rs`](https://github.com/markjaquith/typesafe-ai-playground/blob/HEAD/src/typesafe.rs), read 2026-09-22</sub>

- **[typesafe-cascade](https://github.com/monumei/typesafe-cascade)** — TypeScript classifier that asks Jev a typed choice question first and takes its label when the confidence clears your threshold; below it, on an error or past the deadline, the request goes to your System 2, such as an LLM or a rules engine. <sub>(written by a model)</sub>
  <sub>`SDK` · monumei · `TS` · `choice` · call site [`src/cascade.ts`](https://github.com/monumei/typesafe-cascade/blob/HEAD/src/cascade.ts), read by a model 2026-12-15</sub>

- **[typesafe-image-diffusion](https://github.com/Wizhill05/typesafe-image-diffusion)** — Diffusion-style pixel art out of a general classifier (TypeSafe Jev): 256 parallel pixel questions + refinement passes <sub>(upstream description)</sub>
  <sub>`Project` · wizhill05 · `TS` · call site [`fix_synthesizer.py`](https://github.com/Wizhill05/typesafe-image-diffusion/blob/HEAD/fix_synthesizer.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[typesafe-triage-guard](https://github.com/shivam2003-dev/typesafe-triage-guard)** — Three composable judgment pipelines on TypeSafe's Jev: support-ticket triage, observability alert triage, and a deploy-risk gate. <sub>(upstream description)</sub>
  <sub>`Project` · shivam2003-dev · `Py` · call site [`src/triage/mock.py`](https://github.com/shivam2003-dev/typesafe-triage-guard/blob/HEAD/src/triage/mock.py), read 2026-09-22</sub>

- **[undertone](https://github.com/nuu-maan/undertone)** — Text box that reads a message's tone as you type: one Jev request asks a choice for the overall tone, nouls for passive aggression, sarcasm, over-apologising, pushiness and whether it is safe to send a manager, and scores for urgency and formality; code turns them into a verdict and tips. <sub>(written by a model)</sub>
  <sub>`Project` · nuu-maan · `TS` · `choice` · `noul` · `score` · call site [`src/lib/jev/questions.ts`](https://github.com/nuu-maan/undertone/blob/HEAD/src/lib/jev/questions.ts), read by a model 2026-11-09 · ⚠ `no licence`</sub>

- **[Vellum](https://github.com/sanity-labs/vellum)** — Maps Markdown into a Sanity document without generating text: it asks Jev which block supplies each field and which field each block fills (choices), whether a disputed pairing is right (noul), and how page-builder sections nest; code copies the chosen text. <sub>(written by a model)</sub>
  <sub>`Project` · sanity-labs · `TS` · `choice` · `noul` · call site [`src/engine/jev/jev.ts`](https://github.com/sanity-labs/vellum/blob/HEAD/src/engine/jev/jev.ts), read by a model 2026-11-16 · ⚠ `vendor numbers`</sub>

- **[Vibefilter for Filament](https://github.com/vibefilter/filament)** — Laravel Filament table filter that turns a sentence such as "The customer is angry." into a zero-shot classifier: it sends the remaining rows' text to Jev in batches of 100, gets the probability that the statement is true for each row (noul), and keeps the rows above a threshold. <sub>(written by a model)</sub>
  <sub>`Plugin` · vibefilter · `PHP` · `noul` · call site [`src/Drivers/TypeSafeDriver.php`](https://github.com/vibefilter/filament/blob/HEAD/src/Drivers/TypeSafeDriver.php), read by a model 2026-11-15</sub>

- **[vigilant-heron](https://github.com/coo-quack/vigilant-heron)** — Reverse-proxy router that screens web requests before they reach a site: fixed rules block obvious attacks, and for the rest it asks a decision model, Jev by default, whether the sanitized request is an attack, whether it addresses an AI and which kind of attack it is. <sub>(written by a model)</sub>
  <sub>`Project` · coo-quack · `Rs` · `noul` · `choice` · call site [`src/backend/system_one.rs`](https://github.com/coo-quack/vigilant-heron/blob/HEAD/src/backend/system_one.rs), read by a model 2026-12-02</sub>

- **[Vulnder](https://github.com/fullymiddleaged/vulnder)** — Cloudflare Worker that ranks the CVEs matching your stack by what to fix first; Jev reads the stack description you give it and answers whether the text is aimed at an AI rather than describing a stack, what scale and hosting it describes, and which close catalog product each loose name means. <sub>(written by a model)</sub>
  <sub>`Project` · fullymiddleaged · `TS` · `choice` · `noul` · call site [`src/resolve/jev.ts`](https://github.com/fullymiddleaged/vulnder/blob/HEAD/src/resolve/jev.ts), read by a model 2026-12-27</sub>

- **[wagtail-jev](https://github.com/rinti/wagtail-jev)** — Wagtail CMS add-on with two editor buttons: one asks Jev, tag by tag, whether each of the site's tags applies to the page and adds those that do, and one rates the page or a field on a quality the editor defines, such as readability or mood. <sub>(written by a model)</sub>
  <sub>`Integration` · rinti · `Py` · `noul` · `score` · call site [`src/wagtail_jev/client.py`](https://github.com/rinti/wagtail-jev/blob/HEAD/src/wagtail_jev/client.py), read by a model 2026-12-09</sub>

- **[watfile](https://github.com/jexp/watfile)** — Text/PDF - File categorization and sorting with Typesafe AI Jev or local calibrated decision model <sub>(upstream description)</sub>
  <sub>`Project` · jexp · `Py` · call site [`src/watfile/classifier/jev.py`](https://github.com/jexp/watfile/blob/HEAD/src/watfile/classifier/jev.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[YouTube Shorts automation](https://github.com/bigmo6286/youtube-shorts-automation)** — Pipeline that finds trending YouTube Shorts and has Jev judge each video's format, topic, hook and how strong, replicable and evergreen it is, ranks them, works out which formats a faceless creator can copy, then writes, voices, renders and optionally uploads a new Short with Claude and other tools. <sub>(written by a model)</sub>
  <sub>`Project` · bigmo6286 · `Py` · `choice` · `score` · `noul` · call site [`shorts_pipeline/judge.py`](https://github.com/bigmo6286/youtube-shorts-automation/blob/HEAD/shorts_pipeline/judge.py), read by a model 2026-12-27 · ⚠ `no licence`</sub>

- **[YouTube Video Classifier with Jev](https://github.com/hosamn/JEV-Youtube-URL-Classification)** — Pipeline that reads a list of YouTube links, fetches each video's title, channel, description and tags with yt-dlp, and asks Jev the video's topic, its format, and whether it mainly teaches something, keeping the probability of each answer. <sub>(written by a model)</sub>
  <sub>`Project` · hosamn · `Py` · `choice` · `noul` · call site [`jev_classify.py`](https://github.com/hosamn/JEV-Youtube-URL-Classification/blob/HEAD/jev_classify.py), read by a model 2026-12-26 · ⚠ `no licence`</sub>

- **[Probing Jev's behaviour with repeated API calls](https://github.com/ahastudio/til)** — Independent Korean-language notes reporting that reversing the order of options shifted a probability enough to flip a 0.9 threshold.
  <sub>`Benchmark` · ★100+ · ⚠ `no licence` `unverified claims`</sub>

- **[An early-access test of TypeSafe's Jev: calibrated judgments for half a cent](https://lindfors.no/blog/a-first-look-at-typesafes-jev/)** — The best independent test found: 24 Norwegian documents on one pinned model version, opening with a case the model got wrong while correctly reporting low confidence.
  <sub>`Benchmark` · Lindfors</sub>

- **[Jev - The Ultimate Classification Model?](https://youtube.com/watch?v=X117w2Rark8)** — An ML engineer's walkthrough from the classification-task angle, which is the framing closest to what the model actually does.
  <sub>`Video` · Sam Witteveen</sub>

- **[jevai.org community showcase cases](https://www.jevai.org/cases)** — Nine worked community scenarios: intent routing, invoice classification, news filtering, product tagging, moderation, claim verification, CSV validation and more.
  <sub>`Project` · ⚠ `unverified claims`</sub>

- **[Testing TypeSafe Jev, Mistral and Gemini for local event validation](https://nearhere.events/blog/typesafe-jev-mistral-gemini-event-validation)** — The only three-way head-to-head found, with each model's prompt tuned separately and the scope limited to one task rather than a general ranking.
  <sub>`Benchmark` · Near Here</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
