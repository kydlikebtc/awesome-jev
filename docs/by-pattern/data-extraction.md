# Structured extraction

<sub>[awesome-jev](../../README.md) · [中文](data-extraction.zh-CN.md)</sub>

_Pull typed fields out of messy text by choosing among candidates rather than generating them._

Every catalogued example of this decision — 57 of them. The same rows, with caveats, are in [the index](../../README.md#structured-extraction); [the site](https://kydlikebtc.github.io/awesome-jev/?p=data-extraction&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#data-extraction): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 4 · call site 53 · wire shape 0 · example only 0 · independent reports 4 · negative results 0 · no file cited 4. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [Cookbook: Date extraction](https://docs.typesafe.ai/cookbooks/date_extraction_cookbook) <sub>`Official docs` · `Py`</sub>
- [Cookbook: Pre-parsed value extraction](https://docs.typesafe.ai/cookbooks/pre_parsed_value_extraction_cookbook) <sub>`Official docs` · `Py` · `choice`</sub>
- [Cookbook: Structure recovery](https://docs.typesafe.ai/cookbooks/autoformat) <sub>`Official docs` · `Py`</sub>
- [Cookbook: Structured data extraction cascade](https://docs.typesafe.ai/cookbooks/sde_cascade) <sub>`Official docs` · `Py`</sub>

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

- **[Cookbook: Date extraction](https://docs.typesafe.ai/cookbooks/date_extraction_cookbook)** ⭐ — Extracts absolute and relative dates by asking for the parts a document names, then resolving and validating them in code with confidence-based review.
  <sub>`Official docs` · `Py`</sub>

- **[Cookbook: Pre-parsed value extraction](https://docs.typesafe.ai/cookbooks/pre_parsed_value_extraction_cookbook)** ⭐ — Regexes find candidate emails, phone numbers and amounts; the model selects the requested span so code can normalise a verbatim value.
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Structure recovery](https://docs.typesafe.ai/cookbooks/autoformat)** ⭐ — Reconstructs Markdown from plain text that lost its formatting, in two requests: one restitches hard-wrapped lines, one classifies every block.
  <sub>`Official docs` · `Py`</sub>

- **[Cookbook: Structured data extraction cascade](https://docs.typesafe.ai/cookbooks/sde_cascade)** ⭐ — A two-stage mini-then-verify-then-reasoning cascade that reaches most of a big reasoning model's quality at a fraction of the cost.
  <sub>`Official docs` · `Py`</sub>

- **[ContextGem](https://github.com/shcherbak-ai/contextgem)** — Python framework that extracts structured data from documents with LLMs and decision models. Given a decision model such as Jev, it asks a yes/no question per paragraph to find each aspect's clauses and turns Boolean, label and rating concepts into noul, choice and score questions. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · shcherbak-ai · `Py` · `noul` · `choice` · `score` · call site [`contextgem/internal/base/decision_models.py`](https://github.com/shcherbak-ai/contextgem/blob/HEAD/contextgem/internal/base/decision_models.py), read by a model 2026-11-06</sub>

- **[jev-job-search](https://github.com/qbeka/jev-job-search)** — Job application tool run from a coding agent that asks Jev, through TypeSafe or OpenRouter, whether each posting is a paid software role at the right level and term, how well the stack matches, and which saved answer or option fits each form field, then fills the forms in Chrome for you to approve. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · qbeka · `TS` · `noul` · `choice` · `score` · call site [`src/jev/client.ts`](https://github.com/qbeka/jev-job-search/blob/HEAD/src/jev/client.ts), read by a model 2026-11-19</sub>

- **[jev-voice](https://github.com/kevinbadi/jev-voice)** — Voice control for the Mac: whisper.cpp transcribes locally, then one ~250 ms Jev request turns the command into an action and arguments picked from candidates code built, such as installed apps. Multi-step tasks run an agent loop on the Accessibility tree, capped at 40 actions and 80 Jev calls. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · kevinbadi · `Py` · call site [`jev_voice/config.py`](https://github.com/kevinbadi/jev-voice/blob/HEAD/jev_voice/config.py), read 2026-09-22</sub>

- **[jev4pg](https://github.com/Sheltercosmo/jev4pg)** — Natural-language SQL and 41 semantic operators for PostgreSQL. Filtering, extraction, ranking, matching and verification go to Jev in bounded batches with validated answers; a choice option needs 0.55 and a noul 0.8 to count. The authors report 98% accuracy against 92% for pg-jev's request path. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · Sheltercosmo · `Py` · `choice` · `noul` · call site [`sdd/generic/jev.py`](https://github.com/Sheltercosmo/jev4pg/blob/HEAD/sdd/generic/jev.py), read by a model 2026-10-26 · ⚠ `vendor numbers`</sub>

- **[jevmem](https://github.com/Avinash-jetwani/jevmem)** — Project memory for Claude Code, Cursor and Codex: a Jev noul asks if a decision is worth keeping, kept ones go to JEVMEM.md and return when relevant, and edits and commands are checked against them. Author's runs: Claude followed them in 66 of 72 sessions, 28 without, 67 with a hand-kept CLAUDE.md. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · avinash-jetwani · `TS` · call site [`src/jev.ts`](https://github.com/Avinash-jetwani/jevmem/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[jev playground (deepdave98)](https://github.com/deepdave98/jev-playground)** — Weekly go-to-market experiments with Jev, each tested against Claude: lead triage and routing, deal risk, reply triage, MEDDPICC fields from call summaries, duplicate accounts and closed-lost reactivation, plus an MCP server. A shared client subtracts a measured score bias of 0.30 before rounding. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · deepdave98 · `Py` · `noul` · `choice` · `score` · call site [`common/jev.py`](https://github.com/deepdave98/jev-playground/blob/HEAD/common/jev.py), read by a model 2026-10-31 · ⚠ `no licence`</sub>

- **[jev-apply](https://github.com/theadaply/jev-apply)** — Job-application skill for CLI agents with a memory of your answers: Jev picks which saved answer fills each field of a Greenhouse, Ashby or Lever form, with an explicit none-of-these exit, and below a confidence threshold the field goes back to you instead of being guessed. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · theadaply · `JS` · `choice` · `noul` · call site [`src/jev/client.mjs`](https://github.com/theadaply/jev-apply/blob/HEAD/src/jev/client.mjs), read by a model 2026-11-03</sub>

- **[jev-canvas](https://github.com/gaborishka/jev-canvas)** — Draw on a tldraw canvas with your voice and a pointing finger. Jev (TypeSafe System One) decides action, target and place in ~350 ms per spoken word. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · gaborishka · `JS` · call site [`server/decide.js`](https://github.com/gaborishka/jev-canvas/blob/HEAD/server/decide.js), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-design](https://github.com/bilune/jev-design)** — Experiment in having Jev design a dashboard: from a one-sentence brief like "an 18th century printed book", two staged requests of choice, score and yes/no questions pick every visual token (colour, type, radius, icons) from a catalog a person wrote, and an engine applies them to a Next.js console. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · bilune · `TS` · `choice` · `score` · `noul` · call site [`src/design/jev/generate.ts`](https://github.com/bilune/jev-design/blob/HEAD/src/design/jev/generate.ts), read by a model 2026-10-30 · ⚠ `no licence`</sub>

- **[jev-macos-loop](https://github.com/jcpsimmons/jev-macos-loop)** — Computer-use agent for native macOS apps on Apple silicon: OmniParser CoreML, Apple Vision OCR and accessibility labels find a window's controls locally, and Jev picks the next action with a choice from the observed text, never pixels. Input is guarded, and benchmarks check results, not Jev's DONE. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · jcpsimmons · `JS` · call site [`src/providers.mjs`](https://github.com/jcpsimmons/jev-macos-loop/blob/HEAD/src/providers.mjs), read 2026-09-22</sub>

- **[jeveryword](https://github.com/jkrup/jeveryword)** — Text extraction with Jev: field extraction, PII detection and exact quotes, built on TypeSafe's Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · jkrup · `JS` · call site [`src/client.mjs`](https://github.com/jkrup/jeveryword/blob/HEAD/src/client.mjs), read 2026-09-22</sub>

- **[jevfill](https://github.com/imohitmayank/jevfill)** — A Chrome extension that fills web forms from unstructured notes with Jev: paste your details once as plain text, with no structured profile, then fill forms on demand.
  <sub>`Plugin` · ★10+ · imohitmayank · `TS` · call site [`src/jev/client.ts`](https://github.com/imohitmayank/jevfill/blob/HEAD/src/jev/client.ts), read 2026-09-24</sub>

- **[jevgraph](https://github.com/chenmingtang830/jevgraph)** — Evidence-backed knowledge graph construction with typed Jev relation decisions <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · chenmingtang830 · `Py` · call site [`src/jevgraph/benchmark.py`](https://github.com/chenmingtang830/jevgraph/blob/HEAD/src/jevgraph/benchmark.py), read 2026-09-22</sub>

- **[JevNext](https://github.com/bring-ai/jevnext)** — Gets numbers out of Jev with ordinary Choice calls: each call picks a sub-interval or the next decimal digit, walking a multiway tree down to a finite-precision value, with no training or logits. Demonstrated on arithmetic, token billing and continuous game control such as CarRacing and LunarLander. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · bring-ai · `Py` · `choice` · call site [`src/jev_numeric/client.py`](https://github.com/bring-ai/jevnext/blob/HEAD/src/jev_numeric/client.py), read by a model 2026-11-04</sub>

- **[JevSpan](https://github.com/lzq-0529/jev-span)** — Zero-shot named entity recognition for Chinese and English: code enumerates candidate spans at punctuation, and Jev choice questions nominate a window per entity type, verify each nominee (type, none, mixed or partial) and pick its exact boundary, keeping each entity's probability.
  <sub>`Project` · ★10+ · lzq-0529 · `Py` · `choice` · call site [`src/jevspan/jev_client.py`](https://github.com/lzq-0529/jev-span/blob/HEAD/src/jevspan/jev_client.py), read 2026-09-30 · ⚠ `AI-written` `self-submitted`</sub>

- **[jot](https://github.com/runta-dev/jot)** — The first general-purpose System One agent for Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · runta-dev · `TS` · call site [`packages/jev-core/src/typesafe.ts`](https://github.com/runta-dev/jot/blob/HEAD/packages/jev-core/src/typesafe.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Natural Language Logic Interpreter](https://github.com/narphorium/nl-logic-interpreter)** — Step-through logic interpreter for facts and rules in plain English: it proves goals by SLD resolution as Prolog does, but Jev does the unification, with a choice on how two sentences relate, nouls on whether they state the same fact and choices that bind each variable to a phrase. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · narphorium · `TS` · `choice` · `noul` · call site [`src/server/aiUnifier.ts`](https://github.com/narphorium/nl-logic-interpreter/blob/HEAD/src/server/aiUnifier.ts), read by a model 2026-11-08</sub>

- **[smart-paste](https://github.com/nomanjack/smart-paste)** — Fills form fields from pasted text: the form's heading, labels and your text go to TypeSafe, and it inserts the values it matches for you to review before submitting.
  <sub>`Plugin` · ★10+ · nomanjack · `JS` · call site [`worker.js`](https://github.com/nomanjack/smart-paste/blob/HEAD/worker.js), read 2026-09-24</sub>

- **[ask-jev](https://github.com/logicrw/ask-jev)** — Standard-library CLI that hands an agent's small judgments to Jev within a 280 ms advisory budget: choose (a choice), check (a noul on whether evidence shows a claim), score, a batch of at most 32, and purify, a noul per passage keeping only relevant original lines. Fails open; the agent decides. <sub>(written by a model)</sub>
  <sub>`Project` · logicrw · `Py` · call site [`scripts/jev_context.py`](https://github.com/logicrw/ask-jev/blob/HEAD/scripts/jev_context.py), read 2026-09-24</sub>

- **[ComfyUI-Jev](https://github.com/hndrr/ComfyUI-Jev)** — ComfyUI custom nodes: Jev Interpret selects among candidates, judges conditions, scores text and picks numbers out of it (choice, noul, score), and Jev Skill Choice picks local SKILL.md skills for a request; the results feed other nodes. <sub>(written by a model)</sub>
  <sub>`Plugin` · hndrr · `Py` · `choice` · `noul` · `score` · call site [`api.py`](https://github.com/hndrr/ComfyUI-Jev/blob/HEAD/api.py), read by a model 2026-11-13</sub>

- **[DuckDB Dual Cognition](https://github.com/prasanthj/duckdb-dual-cognition)** — Native DuckDB extension whose SQL functions ask Jev choices, scores and nouls over every row in batches, including picking a row's foreign key from candidates or answering ambiguous or no_match, and send only rows below a confidence threshold to an OpenAI model for reasoning. <sub>(written by a model)</sub>
  <sub>`Plugin` · prasanthj · `C++` · `choice` · `score` · `noul` · call site [`src/dc_extension.cpp`](https://github.com/prasanthj/duckdb-dual-cognition/blob/HEAD/src/dc_extension.cpp), read by a model 2026-11-11 · ⚠ `3rd-party key`</sub>

- **[ex-regex](https://github.com/nothans/ex-regex)** — Python library shaped like the re module whose find, replace, split, filter and extract decide each match by meaning: Jev judges candidate spans of the input, so every match is a verbatim slice with its offsets, never invented text. <sub>(written by a model)</sub>
  <sub>`Project` · nothans · `Py` · `noul` · `choice` · `score` · call site [`src/exregex/backends.py`](https://github.com/nothans/ex-regex/blob/HEAD/src/exregex/backends.py), read by a model 2026-11-11</sub>

- **[Factbag](https://github.com/factbag/factbag)** — TypeScript library that turns documents into evidence: Jev assesses whether each passage supports, contradicts or is irrelevant to each claim you define, and your rules combine that evidence with your own facts into conclusions (true, false, conflicted or unknown) that point back to their sources. <sub>(written by a model)</sub>
  <sub>`Project` · factbag · `TS` · `choice` · `noul` · call site [`providers/jev/src/index.ts`](https://github.com/factbag/factbag/blob/HEAD/providers/jev/src/index.ts), read by a model 2026-11-25</sub>

- **[fndds-matcher-jev](https://github.com/braydenabo/fndds-matcher-jev)** — Maps a free-text food description such as "peanut butter crackers" to a USDA FNDDS food code: a search step shortlists 30 likely foods, and Jev picks the matching one or says none fits. <sub>(written by a model)</sub>
  <sub>`Project` · braydenabo · `Py` · `choice` · `noul` · call site [`jevmatcher/jev.py`](https://github.com/braydenabo/fndds-matcher-jev/blob/HEAD/jevmatcher/jev.py), read by a model 2026-12-13 · ⚠ `vendor numbers`</sub>

- **[Jev Evaluation Lab](https://github.com/marchexe/jev-evaluation-lab)** — Research workspace for Jev: it analyzes AI-system descriptions, finds evidence in synthetic documents with Jev questions and compares the results with human reviews, including a documentary check demonstrator for regulatory assessments. <sub>(written by a model)</sub>
  <sub>`Project` · marchexe · `JS` · `noul` · `choice` · `score` · call site [`src/system-one.js`](https://github.com/marchexe/jev-evaluation-lab/blob/HEAD/src/system-one.js), read by a model 2026-12-20 · ⚠ `no licence`</sub>

- **[Jev research paper package](https://github.com/Jev-Engineering/paper-package)** — Manuscript draft and reproducible evidence for an empirical paper on improving Jev decisions with a DSPy-based optimizer of the questions; the main finding is a narrow entity-matching gain on a fixed split, while relation verification showed no resolved gain. <sub>(written by a model)</sub>
  <sub>`Benchmark` · Jev-Engineering · `Py` · `choice` · call site [`graph_synthesis/dspy_jev_optimizer/providers.py`](https://github.com/Jev-Engineering/paper-package/blob/HEAD/graph_synthesis/dspy_jev_optimizer/providers.py), read by a model 2027-01-01 · ⚠ `vendor numbers`</sub>

- **[Jev × DimABSA](https://github.com/zhangyiqun018/jev-dimabsa)** — SemEval-2026 Task 3 (DimABSA) system built on Jev alone, without generation or fine-tuning: scores place each aspect's valence and arousal on a 1 to 9 scale, and choices and nouls pull out aspect, opinion and category triplets and quadruplets. <sub>(written by a model)</sub>
  <sub>`Benchmark` · zhangyiqun018 · `Py` · `score` · `choice` · `noul` · call site [`jev/client.py`](https://github.com/zhangyiqun018/jev-dimabsa/blob/HEAD/jev/client.py), read by a model 2026-11-10 · ⚠ `no licence`</sub>

- **[jev-box-tracking](https://github.com/BenCaunt/jev-box-tracking)** — Realtime object tracker that asks Jev, about a webcam frame, a noul on whether the named object is present and a box question for where it is; optical flow and a Kalman filter fill in between the slower answers, rewinding to the frame each answer was about. <sub>(written by a model)</sub>
  <sub>`Project` · BenCaunt · `Py` · `noul` · call site [`src/jev_box_tracking/client.py`](https://github.com/BenCaunt/jev-box-tracking/blob/HEAD/src/jev_box_tracking/client.py), read by a model 2026-11-10</sub>

- **[jev-calorie-checker](https://github.com/ParsaBordbar/jev_calorie_checker)** — Persian food calorie checker: you type what you ate in Persian or English, and Jev decides whether each item is food, which entry in a Persian food database it refers to, and how many servings the wording implies, before the tool adds up the calories. <sub>(written by a model)</sub>
  <sub>`Project` · ParsaBordbar · `TS` · `noul` · `choice` · `score` · call site [`src/jev.ts`](https://github.com/ParsaBordbar/jev_calorie_checker/blob/HEAD/src/jev.ts), read by a model 2026-12-13 · ⚠ `no licence`</sub>

- **[jev-data-questions](https://github.com/narulaskaran/jev-data-questions)** — Bring a dataset and see the right chart: the UI inspects the CSV's shape and proposes insights, and Jev fills in the values.
  <sub>`Project` · narulaskaran · `TS` · call site [`src/server/jev.ts`](https://github.com/narulaskaran/jev-data-questions/blob/HEAD/src/server/jev.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-demos](https://github.com/DataGobes/jev-demos)** — Five demos: a Cringe-o-Meter that scores a LinkedIn draft with eight parallel judgments, semsql (jev_noul, jev_choice and jev_score as DuckDB SQL functions), VISUALIZE (Jev picks which chart answers the question), dbt tests written as English sentences, and the same on Databricks. <sub>(written by a model)</sub>
  <sub>`Project` · DataGobes · `Py` · `noul` · `choice` · `score` · call site [`02-semsql/src/semsql/backend.py`](https://github.com/DataGobes/jev-demos/blob/HEAD/02-semsql/src/semsql/backend.py), read by a model 2026-11-14</sub>

- **[jev-dom](https://github.com/eralabs-ai/jev-dom)** — Lets Jev drive any web page through its DOM: it reads the page's controls, and Jev picks which one to use and fills its arguments with choice questions, the same job jev-webmcp-extension does only on sites that ship WebMCP tools. <sub>(written by a model)</sub>
  <sub>`Project` · eralabs-ai · `JS` · `choice` · `noul` · call site [`src/jev.js`](https://github.com/eralabs-ai/jev-dom/blob/HEAD/src/jev.js), read by a model 2026-12-20</sub>

- **[jev-dynamic-ui](https://github.com/felixglush/jev-dynamic-ui)** — Banking chat UI that opens the right prebuilt form and fills it in from what the customer typed: Jev picks one of fourteen actions and fills the choice fields with choice questions, a fine-tuned model fills the free-text fields, and anything the message does not say stays blank. <sub>(written by a model)</sub>
  <sub>`Project` · felixglush · `TS` · `choice` · `score` · call site [`src/lib/jev/classify.ts`](https://github.com/felixglush/jev-dynamic-ui/blob/HEAD/src/lib/jev/classify.ts), read by a model 2026-12-23 · ⚠ `no licence`</sub>

- **[jev-information-extraction](https://github.com/abhishekmamdapure/jev-information-extraction)** — Parsing the PDF and extracting the relevant information <sub>(upstream description)</sub>
  <sub>`Project` · abhishekmamdapure · `Py` · call site [`backend/main.py`](https://github.com/abhishekmamdapure/jev-information-extraction/blob/HEAD/backend/main.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-mcp-dispatcher](https://github.com/abhishekashokvkumar/jev-mcp-dispatcher)** — Natural-language MCP tool dispatcher powered entirely by TypeSafe's Jev — no general-purpose LLM. Discovers a simple MCP server's tool signatures at runtime and uses Jev's typed primitives (Choice/Noul) to pick the right tool and extract its arguments straight out of the sentence. <sub>(upstream description)</sub>
  <sub>`Plugin` · abhishekashokvkumar · `Py` · call site [`jev_mcp_dispatcher.py`](https://github.com/abhishekashokvkumar/jev-mcp-dispatcher/blob/HEAD/jev_mcp_dispatcher.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-table-import-mapper](https://github.com/DuvInc/jev-table-import-mapper)** — Maps the columns of a CSV a user uploads to your own fields: Jev answers yes/no questions about which column matches which field, and the library fills in the mapping screen with how sure it is about each match. <sub>(written by a model)</sub>
  <sub>`Project` · DuvInc · `JS` · `noul` · call site [`lib/jev.mjs`](https://github.com/DuvInc/jev-table-import-mapper/blob/HEAD/lib/jev.mjs), read by a model 2026-12-20</sub>

- **[jev-vs-pii](https://github.com/alanviollier/jev-vs-pii)** — Measures how well Jev finds personal information to mask, against Presidio, GLiNER, regex and current LLMs, on court judgments and synthetic text. Jev reads each passage with noul and choice questions about which words identify someone and what kind of information they are. <sub>(written by a model)</sub>
  <sub>`Benchmark` · alanviollier · `Py` · `noul` · `choice` · call site [`jev_vs_pii/clients/decisions.py`](https://github.com/alanviollier/jev-vs-pii/blob/HEAD/jev_vs_pii/clients/decisions.py), read by a model 2026-11-17</sub>

- **[jevextract](https://github.com/gabazureus/jevextract)** — Grounded extraction library: code proposes candidate spans with exact offsets from a YAML schema, and Jev decides, in choice and noul questions, which class each span belongs to (or none) and its closed-set attributes, so every extraction is a substring of the document. <sub>(written by a model)</sub>
  <sub>`Project` · gabazureus · `Py` · `choice` · `noul` · call site [`src/jevextract/deciders.py`](https://github.com/gabazureus/jevextract/blob/HEAD/src/jevextract/deciders.py), read by a model 2026-11-24 · ⚠ `vendor numbers`</sub>

- **[JevNER](https://github.com/vortezwohl/JevNER)** — Zero-shot multilingual named entity recognition on the TypeSafe Python SDK: over a sliding window a System One model answers a noul per token on whether it belongs to an entity, code joins the hits into spans, and a choice per span picks its type, building a nested entity tree. <sub>(written by a model)</sub>
  <sub>`Project` · vortezwohl · `Py` · `noul` · `choice` · call site [`jevner/ner.py`](https://github.com/vortezwohl/JevNER/blob/HEAD/jevner/ner.py), read by a model 2026-12-03 · ⚠ `3rd-party key`</sub>

- **[JEVsnap](https://github.com/brainstormity/jevsnap)** — Screenshot hotkey for macOS, Linux and Windows that blacks out secrets and personal data before the image reaches the clipboard: after local rules, Jev answers nouls on which OCR lines and words to hide, and an optional check finds what is left with box questions. <sub>(written by a model)</sub>
  <sub>`Project` · brainstormity · `TS` · `noul` · `choice` · call site [`desktop/src/core/jevClient.ts`](https://github.com/brainstormity/jevsnap/blob/HEAD/desktop/src/core/jevClient.ts), read by a model 2026-11-10 · ⚠ `one commit`</sub>

- **[JevSQL](https://github.com/EugeneBoondock/jevsql)** — Adds Jev judgments to SQLite and to already-authorized row sets: SQL functions ask Jev whether two records are the same entity, which exact source span to pick, how well a passage answers a question and whether evidence still supports a claim, with review queues for uncertain results. <sub>(written by a model)</sub>
  <sub>`Project` · EugeneBoondock · `JS` · `noul` · `choice` · `score` · call site [`src/client.mjs`](https://github.com/EugeneBoondock/jevsql/blob/HEAD/src/client.mjs), read by a model 2026-12-06</sub>

- **[jevsume](https://github.com/unownone/jevsume)** — ATS-friendly resume review powered by Jev (TypeSafe System One). The frontend extracts resume text the way a parser would, then a Cloudflare Worker runs typed JEV questions and composes a JevScore. <sub>(upstream description)</sub>
  <sub>`Project` · unownone · `TS` · call site [`packages/jev/http.ts`](https://github.com/unownone/jevsume/blob/HEAD/packages/jev/http.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Medplum Provider + Jev](https://github.com/vintasoftware/medplum-provider-jev)** — Guided demo in the Medplum Provider App: when a follow-up visit is finished, a Medplum Bot asks Jev whether the note's dose of each medication agrees with the outside discharge summary (choice), which sentence states it (choice) and whether the note mentions the hospital stay (noul). <sub>(written by a model)</sub>
  <sub>`Project` · vintasoftware · `TS` · `choice` · `noul` · call site [`provider/bots/consistency.ts`](https://github.com/vintasoftware/medplum-provider-jev/blob/HEAD/provider/bots/consistency.ts), read by a model 2026-11-15 · ⚠ `no licence` `vendor numbers`</sub>

- **[pgdocket](https://github.com/ElyasEbrahim/pgdocket)** — Durable decisions for Postgres: you declare a question about your rows once, such as whether a complaint is about debt collection, and pgdocket asks Jev, stores each answer as versioned data, keeps it current as rows change and calibrates it against your own labels. <sub>(written by a model)</sub>
  <sub>`Project` · ElyasEbrahim · `Py` · `noul` · `choice` · call site [`pgdocket/backend.py`](https://github.com/ElyasEbrahim/pgdocket/blob/HEAD/pgdocket/backend.py), read by a model 2026-12-19</sub>

- **[question-kit](https://github.com/Engid/question-kit)** — TypeScript library of building blocks for Jev, with a Python port in preview, including a service agent: you describe a service as data, code runs the procedure, and Jev reads each customer turn for the intent, the values a step needs and the judgement calls, each behind a confidence gate. <sub>(written by a model)</sub>
  <sub>`SDK` · Engid · `TS` · `choice` · `noul` · `score` · call site [`packages/question-kit/core/typesafe.ts`](https://github.com/Engid/question-kit/blob/HEAD/packages/question-kit/core/typesafe.ts), read by a model 2026-11-11</sub>

- **[Resurface](https://github.com/dolevhayut/resurface)** — Resume screening over a candidate database you already have: an LLM writes the screening questions once per job, Jev answers them for every resume as choice and noul questions, and each answer quotes the resume line that proves it. <sub>(written by a model)</sub>
  <sub>`Project` · dolevhayut · `TS` · `choice` · `noul` · call site [`src/lib/providers.ts`](https://github.com/dolevhayut/resurface/blob/HEAD/src/lib/providers.ts), read by a model 2026-12-08 · ⚠ `vendor numbers`</sub>

- **[Second Judge](https://github.com/xenstar/second-judge)** — MCP server for coding agents: 12 typed tools ask Jev Choice, Score, and Noul questions to verify claims against evidence, screen untrusted content before it enters context, review diffs, and gate completion claims; malformed or low-confidence answers fail closed. <sub>(written by a model)</sub>
  <sub>`Plugin` · xenstar · `TS` · `choice` · `score` · `noul` · call site [`src/server.ts`](https://github.com/xenstar/second-judge/blob/HEAD/src/server.ts), read by a model 2026-12-16 · ⚠ `self-submitted`</sub>

- **[smoking-extraction-benchmark](https://github.com/vclic/smoking-extraction-benchmark)** — Synthetic smoking-history extraction benchmark comparing TypeSafe Jev and OpenAI structured outputs, with reproducible accuracy, cost, and latency results. <sub>(upstream description)</sub>
  <sub>`Benchmark` · vclic · `Py` · call site [`smoking_eval/providers.py`](https://github.com/vclic/smoking-extraction-benchmark/blob/HEAD/smoking_eval/providers.py), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[tf-jev](https://github.com/alexsosn/tf-jev)** — Experimental natural-language compiler for Text-Fabric corpus search: Jev makes bounded choice and noul decisions over the corpus schema and retrieved candidates, and the typed result is compiled deterministically into native search syntax instead of letting a model write queries. <sub>(written by a model)</sub>
  <sub>`Project` · alexsosn · `Py` · `choice` · `noul` · call site [`src/tf_jev/jev.py`](https://github.com/alexsosn/tf-jev/blob/HEAD/src/tf_jev/jev.py), read by a model 2026-12-07 · ⚠ `vendor numbers`</sub>

- **[tinystruct-typesafe](https://github.com/tinystruct/tinystruct-typesafe-sdk)** — Lets natural language call existing tinystruct @Action methods with Jev as the dispatcher: a choice picks the action, and each argument comes from a choice over the enum's constants, a noul for a boolean or set member, or a choice over input spans. Low confidence is refused or asks for confirmation. <sub>(written by a model)</sub>
  <sub>`Integration` · tinystruct · `Java` · `choice` · `noul` · call site [`tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java`](https://github.com/tinystruct/tinystruct-typesafe-sdk/blob/HEAD/tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java), read by a model 2026-11-23</sub>

- **[typesafe-ai-jev-example](https://github.com/ItBayMax/typesafe-ai-jev-example)** — Hands-on demos for TypeSafe's Jev (System One) model: six runnable examples and four field notes. Runs offline with no API key; samples/ holds real measured output from jev-1.13.0. <sub>(upstream description)</sub>
  <sub>`Project` · itbaymax · `Py` · call site [`lib/typesafe_client.py`](https://github.com/ItBayMax/typesafe-ai-jev-example/blob/HEAD/lib/typesafe_client.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[typesafe-ai-playground](https://github.com/markjaquith/typesafe-ai-playground)** — A playground for experiments around Jev, TypeSafe's System One model. <sub>(upstream description)</sub>
  <sub>`Project` · markjaquith · `Rs` · call site [`src/typesafe.rs`](https://github.com/markjaquith/typesafe-ai-playground/blob/HEAD/src/typesafe.rs), read 2026-09-22</sub>

- **[Vellum](https://github.com/sanity-labs/vellum)** — Maps Markdown into a Sanity document without generating text: it asks Jev which block supplies each field and which field each block fills (choices), whether a disputed pairing is right (noul), and how page-builder sections nest; code copies the chosen text. <sub>(written by a model)</sub>
  <sub>`Project` · sanity-labs · `TS` · `choice` · `noul` · call site [`src/engine/jev/jev.ts`](https://github.com/sanity-labs/vellum/blob/HEAD/src/engine/jev/jev.ts), read by a model 2026-11-16 · ⚠ `vendor numbers`</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
