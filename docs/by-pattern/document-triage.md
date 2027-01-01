# Document triage

<sub>[awesome-jev](../../README.md) · [中文](document-triage.zh-CN.md)</sub>

_Classify and route incoming documents, invoices and forms._

Every catalogued example of this decision — 35 of them. The same rows, with caveats, are in [the index](../../README.md#document-triage); [the site](https://kydlikebtc.github.io/awesome-jev/?p=document-triage&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#document-triage): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 0 · call site 34 · wire shape 0 · example only 0 · independent reports 5 · negative results 0 · no file cited 1. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

The catalogue files nothing TypeSafe AI publishes under this pattern.

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](../benchmarks.md) sets every benchmark's measurement side by side.

- **[docjev](https://github.com/jerryjliu/docjev)** — Classifies and splits PDF, DOCX and PPTX files: LiteParse extracts page text locally, then Jev picks a document's category with a choice over your rules, or for a packet answers per page a category choice and a noul on whether a new document starts there. Its report covers 40 real PDFs. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · jerryjliu · `Py` · call site [`src/jev_docs/engines/jev.py`](https://github.com/jerryjliu/docjev/blob/HEAD/src/jev_docs/engines/jev.py), read 2026-09-22</sub>

- **[formanator](https://github.com/timrogers/formanator)** — Submits Forma benefit claims from the command line or an MCP client. With --category-provider jev, Jev picks the benefit and category with a choice over the pairs Forma allows plus no_match, seeing only merchant and description; under 0.5 confidence or no match it falls back to the configured LLM. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · timrogers · `Rs` · call site [`src/typesafe.rs`](https://github.com/timrogers/formanator/blob/HEAD/src/typesafe.rs), read 2026-09-22</sub>

- **[Jevbox](https://github.com/extend-hq/jevbox)** — Self-hosted, permission-aware document library whose search runs on a decision model: Jev walks categories, documents and sections with choice questions in a beam search, scores each source passage's usefulness, and picks folders for new documents; a chat model then answers with citations. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · extend-hq · `TS` · `choice` · `score` · call site [`server/jev.ts`](https://github.com/extend-hq/jevbox/blob/HEAD/server/jev.ts), read by a model 2026-11-26 · ⚠ `3rd-party key`</sub>

- **[Quicksilver](https://github.com/UditAkhourii/quicksilver)** — Claude Code skill that hands relevance calls to Jev: one noul per file, log line or ticket ('which of these files handle auth?'), asked in parallel and sorted by probability, so Claude gets a shortlist with confidences instead of reading everything. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · uditakhourii · `JS` · `noul` · call site [`skills/quicksilver/scripts/qs.mjs`](https://github.com/UditAkhourii/quicksilver/blob/HEAD/skills/quicksilver/scripts/qs.mjs), read by a model 2026-10-24</sub>

- **[tax-doc-classifier](https://github.com/kyotofin/tax-doc-classifier)** — Classifies tax document pages: one request per page asks Jev two choices, page kind (7 options) and IRS form (230 plus none), and a follow-up choice for five forms' schedules; criteria come from IRS PDFs and code gates at 0.95. Its author measured no strict error on 314 filled pages. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · kyotofin · `TS` · call site [`src/backend.ts`](https://github.com/kyotofin/tax-doc-classifier/blob/HEAD/src/backend.ts), read 2026-09-22</sub>

- **[doc-router](https://github.com/misbahsy/doc-router)** — Rust library that decides page by page whether a PDF needs OCR: Jev, or by default a bundled heuristic, answers one noul per page from text-layer evidence; text pages are extracted locally and only the rest go to an OCR model through LiteLLM. In the author's run, 87 of 155 pages were billed. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · misbahsy · `Rs` · call site [`crates/doc-router-jev/src/wire.rs`](https://github.com/misbahsy/doc-router/blob/HEAD/crates/doc-router-jev/src/wire.rs), read 2026-09-22</sub>

- **[jev-capability-atlas](https://github.com/Zaious/jev-capability-atlas)** — Independent community map, mostly in Chinese, of which tasks suit Jev and why, from test suites with saved API calls, not a leaderboard: accurate when the answer is in the given text, like which DOM element to click, and miscalibrated elsewhere (48% right at 0.819 mean confidence on DAIR Emotion). <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · zaious · `Py` · call site [`scripts/common/jev_client.py`](https://github.com/Zaious/jev-capability-atlas/blob/HEAD/scripts/common/jev_client.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jevmory](https://github.com/romiluz13/jevmory)** — Local memory for coding agents: hooks store what sessions actually said as verbatim quotes, and jevmory audit asks Jev, for each line of a MEMORY.md, whether stored evidence supports or contradicts it, marking it keep, stale, wrong or unsupported. Python standard library, SQLite; grading is opt-in. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · romiluz13 · `Py` · call site [`jevmory/cli.py`](https://github.com/romiluz13/jevmory/blob/HEAD/jevmory/cli.py), read 2026-09-22</sub>

- **[pdf-race](https://github.com/goodrahstar/pdf-race)** — Races three pipelines on 12 arXiv papers: Docling then Jev, Docling then Gemini 3.8 Flash, and Gemini reading the PDF, each answering four questions per paper scored against arXiv's metadata. All got 12 of 12 categories and titles; the Jev lane cost $0.0022 against $0.036 and $0.088. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · goodrahstar · `JS` · call site [`lib/lanes.mjs`](https://github.com/goodrahstar/pdf-race/blob/HEAD/lib/lanes.mjs), read 2026-09-24</sub>

- **[Croma + TypeSafe AI](https://github.com/croma-labs/croma-jev)** — GovTech hackathon template that reads official Colombian records, such as court rulings and contracts, one by one: Jev answers yes/no questions about each with a probability, visible rules decide the action, and unsure cases go to a person. <sub>(written by a model)</sub>
  <sub>`Project` · croma-labs · `TS` · `noul` · call site [`src/lib/jev.ts`](https://github.com/croma-labs/croma-jev/blob/HEAD/src/lib/jev.ts), read by a model 2027-01-01</sub>

- **[decision-first](https://github.com/harrymunro/decision-first)** — Agent skill for Claude Code, Codex, Cursor and more: when a step is a bounded judgment (classify, triage, rank, route, filter, verify, gate), the agent tries Jev first, via a bundled script sending noul, choice or score questions, before a regex or LLM prompt, and logs each attempt, adopted or not. <sub>(written by a model)</sub>
  <sub>`Plugin` · harrymunro · `Py` · call site [`skills/decision-first/scripts/ask.py`](https://github.com/harrymunro/decision-first/blob/HEAD/skills/decision-first/scripts/ask.py), read 2026-09-22</sub>

- **[docfriction](https://github.com/cyruspastelero/docfriction)** — CLI that writes friction logs for documentation pages: it walks a page section by section and asks Jev a fixed set of typed questions about each one, such as missing prerequisites or unclear steps, and reports the findings as leads for a writer. <sub>(written by a model)</sub>
  <sub>`Project` · cyruspastelero · `Py` · `noul` · `choice` · `score` · call site [`src/docfriction/jev.py`](https://github.com/cyruspastelero/docfriction/blob/HEAD/src/docfriction/jev.py), read by a model 2026-12-16</sub>

- **[Docket](https://github.com/glamboyosa/docket)** — Go terminal document classifier: it copies a document into a local library, extracts the text and asks Jev five questions (its category, how sensitive and how urgent it is, whether it asks the reader to act, and whether that action is still open), then files the copy by those answers. <sub>(written by a model)</sub>
  <sub>`Project` · glamboyosa · `Go` · `choice` · `score` · `noul` · call site [`internal/provider/jev.go`](https://github.com/glamboyosa/docket/blob/HEAD/internal/provider/jev.go), read by a model 2026-11-28 · ⚠ `no licence`</sub>

- **[Jev Benchmark](https://github.com/yididev/jev-benchmark)** — Benchmark of rubric-based zero-shot classification, chained decision-tree execution and exam grading. Each document goes to Jev as one choice whose criteria are the rubric's folder descriptions, against two Claude models, OpenJev and open-weight decision models on accuracy, calibration and price. <sub>(written by a model)</sub>
  <sub>`Benchmark` · yididev · `Py` · `choice` · call site [`arms/jev.py`](https://github.com/yididev/jev-benchmark/blob/HEAD/arms/jev.py), read by a model 2026-11-18</sub>

- **[Jev Cleaning and Tagging](https://github.com/ClehmanGit/jev-cleaning-and-tagging)** — Pipeline that turns a folder of unlabeled documents (manuals, drawings, scans, invoices) into a tagged library: it cleans each file to text, asks Jev one yes/no question per tag in your taxonomy, and writes the kept tags into the file's own metadata, then verifies the write. <sub>(written by a model)</sub>
  <sub>`Project` · ClehmanGit · `Py` · `noul` · call site [`jevtag/judge.py`](https://github.com/ClehmanGit/jev-cleaning-and-tagging/blob/HEAD/jevtag/judge.py), read by a model 2026-12-15</sub>

- **[Jev Evaluation Lab](https://github.com/marchexe/jev-evaluation-lab)** — Research workspace for Jev: it analyzes AI-system descriptions, finds evidence in synthetic documents with Jev questions and compares the results with human reviews, including a documentary check demonstrator for regulatory assessments. <sub>(written by a model)</sub>
  <sub>`Project` · marchexe · `JS` · `noul` · `choice` · `score` · call site [`src/system-one.js`](https://github.com/marchexe/jev-evaluation-lab/blob/HEAD/src/system-one.js), read by a model 2026-12-20 · ⚠ `no licence`</sub>

- **[Jev Playwright](https://github.com/arthurfiorette/jev-playwright)** — Playwright reporter that asks Jev which existing end-to-end tests a code change could affect and skips the clearly unrelated ones before any browser starts. Sends changed paths, patches and test bodies by default; its README warns it can miss affected tests. <sub>(written by a model)</sub>
  <sub>`Project` · arthurfiorette · `TS` · call site [`src/config.ts`](https://github.com/arthurfiorette/jev-playwright/blob/HEAD/src/config.ts), read by a model 2026-10-24</sub>

- **[Jev × Cohen abstract triage](https://github.com/PistachioAIHQ/jev-synergy-screening)** — Demo and evaluation that screens MEDLINE titles and abstracts for a systematic review: Jev answers choice and noul questions on whether each abstract should be included, scored against the Cohen ADHD abstract-triage gold labels and compared with a Claude baseline. <sub>(written by a model)</sub>
  <sub>`Benchmark` · PistachioAIHQ · `Py` · `choice` · `noul` · call site [`src/jev_client.py`](https://github.com/PistachioAIHQ/jev-synergy-screening/blob/HEAD/src/jev_client.py), read by a model 2026-12-06 · ⚠ `no licence`</sub>

- **[jev-boe-demo](https://github.com/Tatuck/jev-boe-demo)** — Each morning a pipeline fetches Spain's official gazette (BOE) and asks Jev, in one call per item, a 0–3 score of how much it changes ordinary people's lives (relevant from 2), 13 category nouls (housing, jobs, tax…) kept above 0.6, and a choice of the paragraph a static site quotes as its summary. <sub>(written by a model)</sub>
  <sub>`Project` · tatuck · `TS` · call site [`pipeline/analyze.ts`](https://github.com/Tatuck/jev-boe-demo/blob/HEAD/pipeline/analyze.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-builder](https://github.com/collapseindex/jev-builder)** — A browser form for building requests to TypeSafe's Jev: pick a template, fill in the blanks, copy the request. No JSON, no install, runs locally. <sub>(upstream description)</sub>
  <sub>`Project` · collapseindex · `JS` · call site [`jev-builder-core.js`](https://github.com/collapseindex/jev-builder/blob/HEAD/jev-builder-core.js), read 2026-09-22</sub>

- **[jev-decision-lab](https://github.com/jlov7/jev-decision-lab)** — A local lab for seeing what TypeSafe's Jev judgment model does on realistic business cases: typed answers, probabilities, policy in code, receipts. <sub>(upstream description)</sub>
  <sub>`Project` · jlov7 · `Py` · call site [`jev_lab/adapters.py`](https://github.com/jlov7/jev-decision-lab/blob/HEAD/jev_lab/adapters.py), read 2026-09-22</sub>

- **[jev-document-classification](https://github.com/Charlyhno-eng/jev-document-classification)** — JEV Document Classification enables the rapid and cost-effective classification of text-based documents using AI, leveraging TypeSafe's "System One" model. <sub>(upstream description)</sub>
  <sub>`Project` · charlyhno-eng · `TS` · call site [`server/classification-cache.ts`](https://github.com/Charlyhno-eng/jev-document-classification/blob/HEAD/server/classification-cache.ts), read 2026-09-22</sub>

- **[jev-information-extraction](https://github.com/abhishekmamdapure/jev-information-extraction)** — Parsing the PDF and extracting the relevant information <sub>(upstream description)</sub>
  <sub>`Project` · abhishekmamdapure · `Py` · call site [`backend/main.py`](https://github.com/abhishekmamdapure/jev-information-extraction/blob/HEAD/backend/main.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-layer](https://github.com/typakon4/jev-layer)** — Portable System-1 decision layer for agent harnesses with host-owned routing, receipts, replay, and fail-open integrations. <sub>(upstream description)</sub>
  <sub>`Integration` · typakon4 · `JS` · call site [`src/providers/typesafe.mjs`](https://github.com/typakon4/jev-layer/blob/HEAD/src/providers/typesafe.mjs), read 2026-09-22</sub>

- **[jev-organize](https://github.com/nexibeo/jev-organize)** — Throw in a pile of company files and get them classified and organized by department, type, sensitivity, date, counterparty and PII, with an index for AI agents. Powered by TypeSafe's Jev on OpenRouter (17¢ per 1,000 files). Zero-dependency Node CLI + Claude skill + Codex agent. <sub>(upstream description)</sub>
  <sub>`Plugin` · nexibeo · `JS` · call site [`skills/jev-organize/scripts/src/jev.mjs`](https://github.com/nexibeo/jev-organize/blob/HEAD/skills/jev-organize/scripts/src/jev.mjs), read 2026-09-24</sub>

- **[jev-report](https://github.com/HackSing/jev-report)** — 发明 RLHF 的人，这次做了个不会说话的模型：Jev 独立研究报告。52 页 PDF + 50 条中文实测复现包 + 143 条可回溯数据表 <sub>(upstream description)</sub>
  <sub>`Project` · hacksing · `Py` · call site [`figs.py`](https://github.com/HackSing/jev-report/blob/HEAD/figs.py), read 2026-09-22</sub>

- **[jev-resume-disqualifier](https://github.com/AiPersonacademy/jev-resume-disqualifier)** — Jev Resume Disqualifier: Sub-25ms automated resume knockout engine powered by TypeSafe Jev System One decision intelligence. Eliminates 80% of unqualified applicants with deterministic date math & EEOC-safe rejection notices. <sub>(upstream description)</sub>
  <sub>`Project` · aipersonacademy · `Py` · call site [`engine/decision_gateway.py`](https://github.com/AiPersonacademy/jev-resume-disqualifier/blob/HEAD/engine/decision_gateway.py), read 2026-09-22</sub>

- **[jev-score](https://github.com/a-Fig/jev-score)** — Local-first document evaluation workspaces powered by Jev <sub>(upstream description)</sub>
  <sub>`Project` · a-fig · `JS` · call site [`src/jev.mjs`](https://github.com/a-Fig/jev-score/blob/HEAD/src/jev.mjs), read 2026-09-22</sub>

- **[last-exit](https://github.com/0x963D/last-exit)** — A cyberpunk border encounter powered by TypeSafe Jev. Bluff the guard. Inspect the receipts. <sub>(upstream description)</sub>
  <sub>`Project` · 0x963d · `JS` · call site [`lib/hosted.mjs`](https://github.com/0x963D/last-exit/blob/HEAD/lib/hosted.mjs), read 2026-09-22</sub>

- **[Neutron Email Triage](https://github.com/geneonosis/neutron-email-triage)** — Desktop app and CLI that triages a Proton Mail inbox through Proton Mail Bridge: Jev sorts each email into keep, archive, review, trash or other with one choice question, with review as the safe default when unsure. <sub>(written by a model)</sub>
  <sub>`Project` · geneonosis · `TS` · `choice` · call site [`worker.ts`](https://github.com/geneonosis/neutron-email-triage/blob/HEAD/worker.ts), read by a model 2026-12-20</sub>

- **[paperless-jev](https://github.com/PenDraga/paperless-jev)** — Docker service that classifies new documents in the Paperless-ngx inbox: Jev chooses the document type, correspondent and storage path from your existing Paperless metadata, picks the issue date and tags, and the results wait for review in a web UI. <sub>(written by a model)</sub>
  <sub>`Integration` · PenDraga · `Py` · `choice` · `noul` · call site [`src/paperless_jev/jev.py`](https://github.com/PenDraga/paperless-jev/blob/HEAD/src/paperless_jev/jev.py), read by a model 2026-11-28</sub>

- **[SmartDoc Vision](https://github.com/ImYoyoData/smart-doc-vision)** — Archive and document review platform in Go and Vue: beside general LLMs it sends scanned files, drawings and text to Jev with choice and yes/no questions from each review configuration, and keeps the results traceable for human re-review. <sub>(written by a model)</sub>
  <sub>`Project` · ImYoyoData · `Go` · `choice` · `noul` · call site [`backend/internal/ai/jev.go`](https://github.com/ImYoyoData/smart-doc-vision/blob/HEAD/backend/internal/ai/jev.go), read by a model 2027-01-01</sub>

- **[tiab-review-plugin](https://github.com/youkiti/tiab-review-plugin)** — A Chrome extension that speeds up title-and-abstract screening for systematic reviews, published on the Chrome Web Store.
  <sub>`Plugin` · youkiti · `TS` · call site [`src/lib/providers/typesafe.ts`](https://github.com/youkiti/tiab-review-plugin/blob/HEAD/src/lib/providers/typesafe.ts), read 2026-09-24</sub>

- **[Walking the table of contents with Jev](https://github.com/bakubay/jev-dfs-document-search)** — Experiment in which Jev ranks the children of a PDF's table of contents and Python walks them depth first, checking page windows until Jev judges nothing the question needs is missing; it is compared with an exhaustive Jev scan and an OpenAI agent walking the same tree. <sub>(written by a model)</sub>
  <sub>`Benchmark` · bakubay · `Py` · `choice` · call site [`retrieval/jev.py`](https://github.com/bakubay/jev-dfs-document-search/blob/HEAD/retrieval/jev.py), read by a model 2026-12-30</sub>

- **[jevai.org community showcase cases](https://www.jevai.org/cases)** — Nine worked community scenarios: intent routing, invoice classification, news filtering, product tagging, moderation, claim verification, CSV validation and more.
  <sub>`Project` · ⚠ `unverified claims`</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
