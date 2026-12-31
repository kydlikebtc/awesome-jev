# Measured, not claimed

<sub>[awesome-jev](../README.md) · [中文](measured.zh-CN.md)</sub>

Independent measurement reports in the catalogue, including **negative results** that help explain where an approach fails. These are the original authors' measurements; this repository has not independently reproduced them. Check each report's dataset, method and model version before comparing results.

Every independent measurement report and negative result in the catalogue — 141 rows — with every note and caveat tag, the negative results first. [The README](../README.md#measured-not-claimed) shows those, then the picks of the curated [independent reports](https://kydlikebtc.github.io/awesome-jev/?collection=measured&lang=en) path and the first few others; [the site](https://kydlikebtc.github.io/awesome-jev/?indep=1&lang=en) lists the same rows and can filter them further.

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](benchmarks.md) sets every benchmark's measurement side by side.

## Negative results first

Rows whose own author measured Jev for the use and concluded against it: a benchmark whose measurement's direction is *unfavourable*, or another row flagged *measured, not adopted*. Author-stated, not reproduced here. Read them before the positive examples; [the site lists them](https://kydlikebtc.github.io/awesome-jev/?neg=1&lang=en).

- **[Hermes Agent: Jev compaction evaluation](https://github.com/NousResearch/hermes-agent)**<br>
  Ported the Jev compaction approach, measured it against their shipping summariser, and published the conclusion not to adopt it.<br>
  <sub>`Benchmark` · ★100k+ · `Py` · `noul` · [call site](https://github.com/NousResearch/hermes-agent/blob/HEAD/evals/compaction/jev_arm.py), read 2026-09-22 · author's conclusion: unfavourable (author-stated, not reproduced here)</sub>

  > The single most credible row in this catalog. Recall came out below their existing summariser, and at a matched context budget it tied plain recency ordering. Cost was genuinely far lower. Publishing a negative result on a hyped model is rare.

- **[worldmonitor: news threat classification](https://github.com/koala73/worldmonitor)**<br>
  Two Choice questions over threat level and category, held in shadow mode after a blind evaluation found Jev merely tied the incumbent model.<br>
  <sub>`Benchmark` · ★10k+ · `TS` · `choice` · [call site](https://github.com/koala73/worldmonitor/blob/HEAD/shared/jev-classify.js), read 2026-09-22 · author's conclusion: unfavourable (author-stated, not reproduced here)</sub>

  **Caveats:** `shadow mode`

  > Wired in but deliberately inert: by their own statement nothing Jev returns reaches a label, a cache row or an alert. Ships a golden fixture. A model to copy for how to trial a new model without betting production on it.

- **[hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills)**<br>
  Nine agent skills plus a CLI covering model routing, memory filtering, turn retention, one-of-many skill selection and next-action choice.<br>
  <sub>`Plugin` · ★1k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py), read 2026-09-22</sub>

  **Caveats:** `measured, not adopted`

  > Notable for publishing a use it dropped: Jev-summarised handoffs had worse recall than raw transcripts.

- **[no-mistakes: Jev review pre-brief, measured and retired](https://github.com/kunchenguid/no-mistakes/pull/1165)**<br>
  One Score per candidate file to pre-brief code review — measured twice, then removed: more billed input for essentially no wall-clock gain, and offline replay showed the candidate list could not reach where review findings land.<br>
  <sub>`Benchmark` · ★1k+ · `Go` · `score` · author's conclusion: unfavourable (author-stated, not reproduced here)</sub>

  > Removed in PR #1165 (2026-09-22). Their offline measurement found the candidate generator excluded changed files by construction while nearly all review findings sit in changed files, and that per-file excerpts made the list less precise at higher token cost. The code is gone from the default branch, so this row cites the change that removed it.

- **[jev-skill-router](https://github.com/shimo4228/jev-skill-router)**<br>
  Claude Code hook asking Jev which installed skill fits each prompt: a choice ranks all skills beside three noul gates, then a choice and a noul per skill judge the top three, none suggested under 0.30. Shadow mode only logs; in the author's week, 28 of 539 suggestions were followed by that skill. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★10+ · shimo4228 · `Py` · [call site](https://github.com/shimo4228/jev-skill-router/blob/HEAD/scripts/jev_client.py), read 2026-09-22</sub>

  **Caveats:** `measured, not adopted`

  > Its author ran it on 2026-09-21 and concluded that, as a router, it is unlikely to help a strong model, which already sees every skill's description. Its README: 6 of 6 scripted requests handled sensibly on 0.2.0, 3 of 6 real-session prompts wrong on 0.1.0, which the author calls an anecdote, not a rate. It stays in shadow mode. https://dev.to/shimo4228/i-added-jevs-skill-router-to-claude-code-and-turned-back-just-before-rewriting-the-skill-listing-34in A model wrote this row's Chinese note.

- **[jevkit](https://github.com/bragamat/jevkit)**<br>
  Command line toolkit that puts Jev in a coding agent's toolbox: find ranks a file's lines for a question, check tests whether the source backs a claim, triage asks the same questions about many items, and decide, yesno and score return a verdict (act, confirm or rephrase) tuned to the risk. <sub>(written by a model)</sub><br>
  <sub>`Project` · bragamat · `Go` · `choice` · `noul` · `score` · [call site](https://github.com/bragamat/jevkit/blob/HEAD/internal/typesafe/client.go), read by a model 2026-11-18</sub>

  **Caveats:** `measured, not adopted`

  > Unofficial. Its docs/STUDIES.md records A/B runs of a removed gateway that used Jev to route tools and trim context: no saving in Claude Code (1.04x cost), 0.90x input in Codex. The author removed it, finding plain settings cut more. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-18; a maintainer has not yet read the call site.

## Other independent reports

- **[deep-searcher](https://github.com/zilliztech/deep-searcher)**<br>
  Deep-research tool that searches private data in a vector database such as Milvus and reasons over it with an LLM. Its evaluation compares the LLM's own decision to stop searching with a Jev noul on whether the gathered context is enough to answer, over 100 questions. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★1k+ · zilliztech · `Py` · [call site](https://github.com/zilliztech/deep-searcher/blob/HEAD/evaluation/jev_stopping/run_full100.py), read 2026-09-22</sub>

  > Calls Jev only in an evaluation: on 100 2WikiMultiHopQA queries a Jev Noul replaces the LLM's own decision to stop searching, and evaluation/jev_stopping/README.md publishes the comparison (recall, rounds, latency, cost). Kind changed from alternative to benchmark on 2026-11-05 by an AI assistant; a maintainer has not yet read the report.

- **[Convex Coding Evals](https://github.com/convex/convex-evals)**<br>
  Convex's coding benchmark adds a decision-model track: 108 multiple-choice questions on Convex knowledge, four options each, covering 90 of its 112 coding evals. Jev answers each as one `choice` through OpenRouter's decisions endpoint; language models answer them through chat completions. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★100+ · convex · `TS` · `choice` · [call site](https://github.com/convex/convex-evals/blob/HEAD/runner/decisions/providers.ts), read by a model 2026-10-29</sub>

  > The decision track has its own score and leaderboard, and the README says a correct choice does not show a model can write working Convex code. Hosted runs pin typesafe/jev-1.13 and use three option orderings. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-10-29; a maintainer has not yet read the call site.

- **[Decision Index](https://github.com/apolinario/decision-index)**<br>
  Reproduction kit for the Decision Index, a leaderboard of typed decision engines (Jev and open models answering choice and noul questions) on 37 public benchmarks, scored chance-corrected. Its http engine sends each request unchanged to any /v1/systemone server; jev-1.13.0 is the reference. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★100+ · apolinario · `Py` · [call site](https://github.com/apolinario/decision-index/blob/HEAD/decision_index/engines/http.py), read by a model 2026-10-30</sub>

  > Not affiliated with TypeSafe. The queue cited a constants file; this row cites the http engine, which docs/engines.md says drives Jev through TypeSafe's hosted API. The live board is 0.4; the kit runs the public 0.3 suite. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-10-30; a maintainer has not yet read the call site.

- **[hippo-memory](https://github.com/kitfunso/hippo-memory)**<br>
  Biologically-inspired memory for AI agents. Decay, retrieval strengthening, consolidation. Zero runtime deps, SQLite, MCP. Benchmarked retrieval with an opt-in TypeSafe Jev reranker.<br>
  <sub>`Benchmark` · ★100+ · kitfunso · `TS` · [call site](https://github.com/kitfunso/hippo-memory/blob/HEAD/src/infra/rerankers/endpoint.ts), read by a model 2026-11-05 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-arena](https://github.com/NanmiCoder/jev-arena)**<br>
  An introduction to Jev with hands-on tests: Choice, Score and Noul turn natural language into typed judgements for classification, scoring and routing, compared with DeepSeek on comment labelling, speed and results, with CSV import, replay and offline reports.<br>
  <sub>`Benchmark` · ★100+ · nanmicoder · `JS` · [call site](https://github.com/NanmiCoder/jev-arena/blob/HEAD/src/backends/jev.mjs), read 2026-09-24</sub>

- **[jevbench](https://github.com/fstandhartinger/jevbench)**<br>
  Benchmark Heaven's benchmark for Jev and Jev-compatible decision models: noul, choice and score tasks, sent through a /v1/systemone adapter and scored for accuracy, calibration, latency and cost. Release v1.6.1 (2026-10-06); some inputs are sealed, so it cannot be fully rerun independently. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★100+ · fstandhartinger · `Py` · [call site](https://github.com/fstandhartinger/jevbench/blob/HEAD/jevbench/adapters/typesafe.py), read 2026-09-22</sub>

- **[tev1-4B-experimental](https://github.com/togethercomputer/tev1)**<br>
  Together AI fine-tuned Qwen3.5-4B to answer decisions with one option letter. In a paired rerun of three public Jev benchmarks it scored 50.6% on phishing against Jev 1.13's 62.9%, 93.3% on tool risk for both, and 96.3% against 100% on ticket routing. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★100+ · togethercomputer · `Py` · `choice` · [call site](https://github.com/togethercomputer/tev1/blob/HEAD/evaluation/public-third-party/run.py), read by a model 2026-11-05</sub>

  > Jev runs only as the baseline: typesafe/jev-1.13 through OpenRouter's Decisions API, one Choice per request, on items from anisselbd/jev-phishing-bench, themsquared/jev-benchmark and WallerChen/jev-measured. The results and raw responses are in evaluation/public-third-party/. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-05; a maintainer has not yet read the call site.

- **[choosekit](https://github.com/notxf1le/choosekit)**<br>
  TypeScript library that scores a fixed set of choices from a model's log probabilities through llama.cpp, Ollama or OpenRouter. Its benchmarks put Jev 1.13 at 53.6% on a 1,000-question SuperGPQA sample, and level with a local Qwen 3.8 27B on SemIf's 144 cases at 96.53%. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · notxf1le · `TS` · `JS` · `choice` · [call site](https://github.com/notxf1le/choosekit/blob/HEAD/benchmarks/run-supergpqa.mjs), read by a model 2026-11-05</sub>

  > choosekit itself calls no Jev: Jev 1.13 runs through OpenRouter's Decisions API only in the benchmark scripts, as the hosted comparison. The README notes that the SemIf latencies include different transport overhead. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-05; a maintainer has not yet read the call site.

- **[DMB: decision-model benchmark](https://github.com/nibzard/decision-model-benchmark)**<br>
  Benchmark of APIs that pick one option from a list with a confidence: Jev, LLMs with structured output and deterministic baselines, on accuracy, latency, cost, failures and confidence. The author reports jev-latest at 79.2% on Banking77, 88.6% on CLINC150 and 48.3% micro F1 on NLU++. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · nibzard · `Py` · `choice` · [call site](https://github.com/nibzard/decision-model-benchmark/blob/HEAD/src/dmb/contenders/jev.py), read by a model 2026-11-04</sub>

  **Caveats:** `no licence`

  > The expanded 2026-09-29 run tested only Jev; an earlier pilot also ran LLMs (Gemini 3.8 Flash scored higher on banking). The author warns the results apply only to the endpoints, settings and datasets tested. No LICENSE file. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-04; a maintainer has not yet read the call site.

- **[Evaluating and Benchmarking the System One Model Jev](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking)**<br>
  Code for an arXiv paper that runs Jev zero-shot on 37 public datasets as choices, nouls and scores, against two open-weight LLMs scored on the same requests, plus a sequential track where Jev picks one action per step in five environments such as ALFWorld, TextWorld and FrozenLake. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · AppliedMachineLearning-Lab · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking/blob/HEAD/jev_benchmarking/runner.py), read by a model 2026-11-10</sub>

  > The comparison models (Qwen and Gemma, scored through their own option probabilities) are not Jev. The raw responses are published on Zenodo, so the tables can be rebuilt without API access. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-10; a maintainer has not yet read the call site.

- **[Jev and open decision-model benchmarks](https://github.com/akitaonrails/jev-docs-benchmarks)**<br>
  Benchmarks how reliably decision models apply supplied rules, how their probabilities behave and what decisions cost: hosted Jev against Microsoft Decision-1, OpenAI Decisions and open models such as Clef, Decision 3.0, Laya, Kev and Jebadiah, with frozen inputs and raw responses. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · akitaonrails · `Py` · `choice` · [call site](https://github.com/akitaonrails/jev-docs-benchmarks/blob/HEAD/benchmark/tools/hosted.py), read by a model 2026-11-07</sub>

  **Caveats:** `no licence`

  > By akitaonrails. In its Decision 3.0 ranking Jev scores 97.6% on the suite's choice tasks. The tasks are the author's own synthetic ones (classification, support routing, retrieval) in English and Brazilian Portuguese; its README says it is not an official vendor benchmark. Local models run on CUDA and ROCm machines. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-07; a maintainer has not yet read the call site.

- **[JEV Healthcare Lab](https://github.com/juneyaooo/jev-healthcare-lab)**<br>
  Benchmark of Jev on medical decisions (triage urgency, contraindications, medication choice, nursing, trial screening) as choice questions over 26 tasks and 1,514 judgements, against DeepSeek Flash and Qwen, with accuracy, sustained throughput and cost, and raw responses published. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · juneyaooo · `Py` · `choice` · [call site](https://github.com/juneyaooo/jev-healthcare-lab/blob/HEAD/scripts/run_model_evaluation.py), read by a model 2026-11-07</sub>

  **Caveats:** `no licence`

  > The headline Jev results were collected through a third-party gateway (ai.xiaohaima-edu.com) whose responses reported jev-1.13.0, which the authors say they did not verify independently; scripts/run_model_evaluation.py calls TypeSafe directly. The figures are the authors' own; their README says this is not clinical validation. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-07; a maintainer has not yet read the call site.

- **[jev playground (deepdave98)](https://github.com/deepdave98/jev-playground)**<br>
  Weekly go-to-market experiments with Jev, each tested against Claude: lead triage and routing, deal risk, reply triage, MEDDPICC fields from call summaries, duplicate accounts and closed-lost reactivation, plus an MCP server. A shared client subtracts a measured score bias of 0.30 before rounding. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · deepdave98 · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/deepdave98/jev-playground/blob/HEAD/common/jev.py), read by a model 2026-10-31</sub>

  **Caveats:** `no licence`

  > This row cites common/jev.py, the client weeks 03 onward share. No LICENSE file. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-10-31; a maintainer has not yet read the call site.

- **[JEV Reranking Comparisons](https://github.com/carlaiau/jev-reranking)**<br>
  Benchmark of Jev as a zero-shot reranker: one noul per query and candidate asks whether it is relevant, and the probabilities reorder BM25 runs on MS MARCO passage and document sets (TREC DL 2019) and TREC-1 WSJ, against published BERT rerankers, with time and cost. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · carlaiau · `Py` · `noul` · [call site](https://github.com/carlaiau/jev-reranking/blob/HEAD/reranking/jev.py), read by a model 2026-11-07</sub>

  > On TREC DL 2019 passages its Jev runs score nDCG@10 0.68 against 0.74 for the best published BERT run, and on the document set 0.75 against 0.72; these are the author's own runs. An interactive simulator replays the WSJ results. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-07; a maintainer has not yet read the call site.

- **[jev-benchmarks](https://github.com/AbdelStark/jev-benchmarks)**<br>
  Probability-aware evaluation for typed decision models: calibration, selective risk, latency, and reproducible benchmarks. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · ★10+ · abdelstark · `Py` · [call site](https://github.com/AbdelStark/jev-benchmarks/blob/HEAD/src/jev_benchmarks/adapters/jev.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-capability-atlas](https://github.com/Zaious/jev-capability-atlas)**<br>
  Independent community map, mostly in Chinese, of which tasks suit Jev and why, from test suites with saved API calls, not a leaderboard: accurate when the answer is in the given text, like which DOM element to click, and miscalibrated elsewhere (48% right at 0.819 mean confidence on DAIR Emotion). <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · zaious · `Py` · [call site](https://github.com/Zaious/jev-capability-atlas/blob/HEAD/scripts/common/jev_client.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-dspy-lab](https://github.com/jmanhype/jev-dspy-lab)**<br>
  Reproducible calibration and selective-risk benchmarks for Jev/TypeSafe decisions in DSPy workflows <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · ★10+ · jmanhype · `Py` · [call site](https://github.com/jmanhype/jev-dspy-lab/blob/HEAD/src/jev_dspy_lab/live.py), read 2026-09-22</sub>

- **[jev-phishing-bench](https://github.com/anisselbd/jev-phishing-bench)**<br>
  Jev (TypeSafe) vs Claude Haiku 4.5 on 2 000 phishing emails: accuracy, calibration, latency, cost. Reproducible benchmark. <sub>(earlier upstream description)</sub><br>
  <sub>`Benchmark` · ★10+ · anisselbd · `Py` · [call site](https://github.com/anisselbd/jev-phishing-bench/blob/HEAD/run_jev.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-rag-benchmark](https://github.com/erendikmenn/jev-rag-benchmark)**<br>
  Reproducible benchmark for measuring Jev reranking quality, latency, and cost in RAG <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · ★10+ · erendikmenn · `Py` · [call site](https://github.com/erendikmenn/jev-rag-benchmark/blob/HEAD/src/jev_rag_benchmark/rerankers.py), read 2026-09-22 · author's conclusion: favourable (author-stated, not reproduced here)</sub>

- **[jev-rerank-bench](https://github.com/anessbelbati/jev-rerank-bench)**<br>
  An independent head-to-head against dedicated rerankers across fourteen datasets.<br>
  <sub>`Benchmark` · ★10+ · anessbelbati · `Py` · [call site](https://github.com/anessbelbati/jev-rerank-bench/blob/HEAD/rerankers/jev.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

  > An independent measurement rather than a vendor figure, and a direct comparison against purpose-built rerankers — the comparison that matters for the search-ranking pattern.

- **[jev-robot-control](https://github.com/openroboto-ai/jev-robot-control)**<br>
  Jev against two LLMs on direct Cartesian control of an xArm7 in MuJoCo — intent, movement and gripper each step — with recorded responses, trajectories and replays. One seed-0 trial per controller, not a success rate.<br>
  <sub>`Benchmark` · ★10+ · openroboto-ai · `Py` · [call site](https://github.com/openroboto-ai/jev-robot-control/blob/HEAD/incremental-comparisons/20260919-193012-198478-0/sources/incremental_policy.py), read 2026-09-24 · author's conclusion: inconclusive (author-stated, not reproduced here)</sub>

  **Caveats:** `one commit`

- **[jev-search-rerank-eval](https://github.com/zhuyansen/jev-search-rerank-eval)**<br>
  Does a TypeSafe Jev rerank beat embedding search? Graded relevance eval (9,831 pairs, 164 zh/en queries) over the Agent Skills Hub catalog, with the judge-circularity bias measured. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · ★10+ · zhuyansen · `Py` · [call site](https://github.com/zhuyansen/jev-search-rerank-eval/blob/HEAD/src/jse/openrouter.py), read 2026-09-24 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jevbench](https://github.com/dhruvmehra/jevbench)**<br>
  Small reproducible benchmark of Jev as a text classifier: one choice question per example over three public datasets, against the open Laya model, a small and a frontier LLM, fine-tuned DistilBERT and zero-shot BART, reporting accuracy, macro-F1, calibration, latency, throughput and cost. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · dhruvmehra · `Py` · `choice` · [call site](https://github.com/dhruvmehra/jevbench/blob/HEAD/src/jevbench/classifiers/jev.py), read by a model 2026-11-28</sub>

  > It reaches Jev only through OpenRouter's decisions API; the published tables use 500 examples per dataset. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-28; a maintainer has not yet read the call site.

- **[legalforecastbench](https://github.com/johnhughes3/LegalForecastBench)**<br>
  LegalForecast-MTD benchmark alpha and official evaluation workflows <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · ★10+ · johnhughes3 · `Py` · [call site](https://github.com/johnhughes3/LegalForecastBench/blob/HEAD/legalforecast/jev/execution.py), read 2026-09-22</sub>

- **[pdf-race](https://github.com/goodrahstar/pdf-race)**<br>
  Races three pipelines on 12 arXiv papers: Docling then Jev, Docling then Gemini 3.8 Flash, and Gemini reading the PDF, each answering four questions per paper scored against arXiv's metadata. All got 12 of 12 categories and titles; the Jev lane cost $0.0022 against $0.036 and $0.088. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · goodrahstar · `JS` · [call site](https://github.com/goodrahstar/pdf-race/blob/HEAD/lib/lanes.mjs), read 2026-09-24</sub>

- **[ProbabilityBench](https://github.com/ishida-lab/probabilitybench)**<br>
  Benchmark of reported probabilities against exact ground truth: simulated text worlds (peer review, covert transfer, credit risk) whose positive-outcome probability is known. Its example asks Jev 1.13 and other decision models a noul over OpenRouter and scores KL divergence against cost. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · ishida-lab · `Py` · `noul` · [call site](https://github.com/ishida-lab/probabilitybench/blob/HEAD/examples/decision_models.py), read by a model 2026-11-04</sub>

  **Caveats:** `one commit`

  > The example sends 2,700 requests per model (25 labelled examples each) through OpenRouter's Decisions API. The README publishes no scores of its own; see the arXiv paper. The worlds are synthetic mechanisms, not models of real review or credit. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-04; a maintainer has not yet read the call site.

- **[RLCDAlignBench (Just Ask Jev)](https://github.com/sumleo/rlcdalignbench)**<br>
  Benchmark and paper code (arXiv 2609.29429) testing Jev as a zero-shot detector of AI alignment failures: 7,193 labelled model outputs across 44 benchmarks and ten failure types, from sycophancy and jailbreaks to reward hacking. Each sample goes to Jev in one request with a set of typed questions. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · sumleo · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/sumleo/rlcdalignbench/blob/HEAD/code/run_jev.py), read by a model 2026-11-01</sub>

  > A generic question reached a median AUROC of 0.886 zero-shot, per the authors. The data is gated on Hugging Face under CC BY-NC 4.0 and contains harmful model outputs; the code is MIT. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-01; a maintainer has not yet read the call site.

- **[S1MB (System One Mosaic Benchmark)](https://github.com/hotchpotch/S1MB)**<br>
  Benchmark that puts System One decision models, Jev among them, through the same 100+ English, Japanese and vision tasks as choice, noul and score questions, with a public leaderboard. Its TypeSafe adapter sends each case to Jev's /v1/systemone; other adapters cover open and hosted rivals. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · hotchpotch · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/hotchpotch/S1MB/blob/HEAD/evaluator/src/s1mb/adapters/typesafe.py), read by a model 2026-11-13</sub>

  > Most models it ranks are not Jev. The leaderboard's figures are the author's runs, and the vision set is private. Box questions are reported separately. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-13; a maintainer has not yet read the call site.

- **[smartmoney-cub](https://github.com/myc0576/SmartMoney-Cub)**<br>
  Read-only trading journal and review harness: Jev typed judgments, agent integration, and a reproducible finance benchmark. No orders, no advice. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · ★10+ · myc0576 · `Py` · [call site](https://github.com/myc0576/SmartMoney-Cub/blob/HEAD/src/smartmoney_cub_harness/jev/direct.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[typesafe-ai-benchmark](https://github.com/iammrduncan/inference-benchmarks)**<br>
  A gateway that mimics the structured-output shape, used to benchmark against it.<br>
  <sub>`Benchmark` · ★10+ · iammrduncan · `TS` · [call site](https://github.com/iammrduncan/inference-benchmarks/blob/HEAD/packages/decisions/src/jev.ts), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[what-the-jev?!](https://github.com/keta1930/what-the-jev)**<br>
  Experiment framework and showcase that runs Jev on many tasks at scale, from knowledge-cutoff probes to paper reading, ethics dilemmas and prompt-injection detection, and publishes the responses and findings on a bilingual site. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · keta1930 · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/keta1930/what-the-jev/blob/HEAD/src/decision_models/runner.py), read by a model 2026-12-18</sub>

  > The authors estimate the knowledge cutoff of two Jev versions at early 2025 from 1,680 news questions per version. Runs go through OpenRouter. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-18; a maintainer has not yet read the call site.

- **[When Jev Helps and Hurts](https://github.com/0xCavaliers/Jev_Workflow)**<br>
  Code for the paper "When Jev Helps and Hurts", which hands selected high-level decisions in OfficeQA Pro, ALFWorld and SpreadsheetBench agent workflows to Jev, such as picking the next action or checking a result, while the host LLM does the rest. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · 0xCavaliers · `Py` · `choice` · `noul` · [call site](https://github.com/0xCavaliers/Jev_Workflow/blob/HEAD/skillopt/model/jev_client.py), read by a model 2026-12-11</sub>

  > The paper finds that delegating to Jev can help one host model and hurt another, that the effect can reverse across workflows, and that more decision points do not reliably raise scores or cut host tokens. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-11; a maintainer has not yet read the call site.

- **[windtunnel](https://github.com/nekuda-ai/WindTunnel)**<br>
  A WebMCP benchmark, measures WebMCP against other browser-agent interfaces. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · ★10+ · nekuda-ai · `TS` · [call site](https://github.com/nekuda-ai/WindTunnel/blob/HEAD/experiments/jev/frozen/arms/decision-providers.mjs), read 2026-09-22</sub>

- **[agent-handoff-gate](https://github.com/zsoXi/agent-handoff-gate)**<br>
  An experimental protocol for evidence-aware agent handoffs, bounded worker continuation, and TypeSafe/Jev-assisted review, with reproducible evaluation. <sub>(earlier upstream description)</sub><br>
  <sub>`Benchmark` · zsoxi · `Py` · [call site](https://github.com/zsoXi/agent-handoff-gate/blob/HEAD/tools/build_benchmark_prompts.py), read 2026-09-22</sub>

  **Caveats:** `one commit` · `archived`

- **[antigravity-mcp-semantic-search-with-typesafeai](https://github.com/greenyamao/Antigravity-mcp-semantic-search-with-TypeSafeAi)**<br>
  Fast semantic code search & diff sanity auditor for AI coding assistants (Antigravity, Cursor, Claude Code) powered by TypeSafe System One. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · greenyamao · `Py` · [call site](https://github.com/greenyamao/Antigravity-mcp-semantic-search-with-TypeSafeAi/blob/HEAD/mcp_server.py), read 2026-09-22</sub>

- **[can-jev-bayes](https://github.com/TomRichner/can-jev-bayes)**<br>
  Jev Bayes, No? Testing TypeSafe AI's Jev against Bayesian-optimal strategies, and testing if Jev can effectivly use Bayesian priors. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · tomrichner · `Py` · [call site](https://github.com/TomRichner/can-jev-bayes/blob/HEAD/src/jevbandits/client.py), read 2026-09-24</sub>

- **[candidate-experience-benchmark](https://github.com/adambkovacs/candidate-experience-benchmark)**<br>
  Benchmark of 60 synthetic candidate reviews, each with four choice judgments (sentiment, whether follow-up is needed, whether a serious concern is reported, testimonial potential), run on pinned hosted Jev against other decision models and general LLMs. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · adambkovacs · `Py` · `choice` · [call site](https://github.com/adambkovacs/candidate-experience-benchmark/blob/HEAD/scripts/jev_benchmark.py), read by a model 2026-11-14</sub>

  > The other models, and the local razorback16/OpenJev mode, are not Jev. The figures are the author's runs. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-14; a maintainer has not yet read the call site.

- **[classifier-bench](https://github.com/CMaintz/classifier-bench)**<br>
  Head-to-head benchmark of fast typed classifiers against LLMs: it sends the same 2,321 labeled cases across 31 tasks to Jev, OpenAI Decisions, Cloudflare Clef, Microsoft-Decision-1 and Claude models and reports latency tails, reliability, cost and calibration with confidence intervals. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · CMaintz · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/CMaintz/classifier-bench/blob/HEAD/src/classifier_bench/classifiers.py), read by a model 2026-12-30</sub>

  > Ships its own frozen labeled corpus; Jev is one of several classifiers compared. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-30; a maintainer has not yet read the call site.

- **[CogJev](https://github.com/dengzhe-hou/CogJev)**<br>
  Benchmark of decision models on 24 established cognitive experiments. Jev 1.14 answers each trial as a choice, or a noul for probability reports, scored next to four open decision models, three language-model controls and uniform choice, separating acting in the task from predicting human choices. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · Dengzhe Hou · `Py` · `choice` · `noul` · [call site](https://github.com/dengzhe-hou/CogJev/blob/HEAD/examples/templates/decision_api_choice.py), read by a model 2026-11-20</sub>

  **Caveats:** `self-submitted`

  > Submitted by the first author. Paper arXiv:2611.00911 (v3, 7 Dec 2026, renamed from S1CogBench). Jev answers in a median of 0.35 seconds over all 27 modes. The paper reports Jev task by task and does not state an overall verdict on it. Drafted with an AI coding assistant and reviewed by the author.

- **[DataJevBench](https://github.com/datajuicer/DataJevBench)**<br>
  Benchmark of 500 data-workflow decisions in English and Chinese: which records to keep, which processing plan fits, how good an output is, whether evidence is enough and what to do next. It sends each task to a System One endpoint as one choice or score question and ranks the models. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · datajuicer · `Py` · `choice` · `score` · [call site](https://github.com/datajuicer/DataJevBench/blob/HEAD/datajevbench/engines.py), read by a model 2026-12-19</sub>

  > Built by the Data-Juicer team. Its leaderboard ranks 16 decision models; Jev 1.14 is 11th at 73.8% with 476 of 500 valid answers. The benchmark data is MIT; the LICENSE says the code has no licence chosen yet. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-19; a maintainer has not yet read the call site.

- **[DecideBench](https://github.com/choyiny/decidebench)**<br>
  Benchmark asking whether cheap decision models can make the decisions a frontier LLM gets right: 450 items that Claude Opus solves at 99.3%, scoring 30 decision models on accuracy, cost per decision and latency, and reporting Pareto frontiers instead of a ranking. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · choyiny · `Py` · `choice` · [call site](https://github.com/choyiny/decidebench/blob/HEAD/decidebench/systems/jev.py), read by a model 2026-12-25</sub>

  > Jev 1.14 scored 98.0% at about $32 per million decisions and 380 ms, reached through a third-party passthrough. Has a public leaderboard. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-25; a maintainer has not yet read the call site.

- **[Decision Model Benchmark](https://github.com/MuShan-bit/decision-moderation-bench)**<br>
  Zero-dependency benchmark that runs System One decision models on the same content-moderation and vision datasets and compares accuracy, F1, confusion matrices, calibration and latency. Jev is one provider beside Alibaba's decision-model, StartLux, Cloudflare Clef and Kairos. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · MuShan-bit · `JS` · `choice` · [call site](https://github.com/MuShan-bit/decision-moderation-bench/blob/HEAD/server/lib/env.mjs), read by a model 2026-12-13</sub>

  > The README publishes no scores; results live in the repository's releases and pages. An offline mock provider serves demos. README in English, comments in Chinese. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-13; a maintainer has not yet read the call site.

- **[Decision Models as Guardrails](https://dm-as-guardrails.raxitlabs.com)**<br>
  Asks Jev 1.13.0, Jev 1.14.0 and 17 other systems, Bedrock Guardrails among them, the same 9,975 labelled guardrail checks in six suites. Jev answers each as a noul; 0.5 or more blocks, nothing tuned per model. Reports balanced accuracy with 95% intervals and USD per 1,000 checks at list price.<br>
  <sub>`Benchmark` · raxIT Labs · `Py` · `noul` · `score` · [call site](https://github.com/raxITlabs/decision-models-as-guardrails/blob/HEAD/benchmark/goldrails_bench/systemone.py)</sub>

  **Caveats:** `self-submitted`

  > Submitted by raxIT Labs, which built and ran it. Version 1.0.0 (15 Oct 2026): balanced accuracy 90.4 for the Perplexity Decisions API, 88.7 for Jev 1.14.0, 79.0 for Bedrock Guardrails; Jev 1.14.0 costs $39 per million checks at list price, Bedrock $113. One fixed 0.5 threshold, no per-model calibration. Drafted with an AI coding assistant.

- **[Decision Models Under Pressure](https://github.com/gazelle93/decision-models-under-pressure)**<br>
  Study of eight decision systems, Jev among them, on one choice task as it gets harder: the candidate list grows to 128, the option order is shuffled, and the wrong answers get harder. It asks Jev each case through OpenRouter's /v1/systemone and keeps a resumable cost ledger. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · gazelle93 · `Py` · `choice` · [call site](https://github.com/gazelle93/decision-models-under-pressure/blob/HEAD/harness/models/jev.py), read by a model 2026-11-15</sub>

  **Caveats:** `no licence`

  > OpenAI's Decisions, Laya and the open models it compares are not Jev, and the figures are the author's runs. It finds Jev ties OpenAI's Decisions at the top and changes its answer less when the order is shuffled. No LICENSE file. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-15; a maintainer has not yet read the call site.

- **[decision-bench](https://github.com/Hanno-Labs/decision-bench)**<br>
  Open benchmark runtime for document-grounded decision models <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · hanno-labs · `Py` · [call site](https://github.com/Hanno-Labs/decision-bench/blob/HEAD/src/decision_bench/models/jev_openrouter.py), read 2026-09-24</sub>

  **Caveats:** `archived`

- **[decision-drift](https://github.com/bomliu/decision-drift)**<br>
  Open tracker for decision models such as Jev, Cloudflare Clef and Perplexity Decider: every hosted decision model on OpenRouter gets the same frozen probe suite each day, and it reports drift beyond each model's noise floor, silent snapshot swaps, and sensitivity to option order and paraphrase. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · bomliu · `TS` · [call site](https://github.com/bomliu/decision-drift/blob/HEAD/src/lib.ts), read by a model 2026-12-27</sub>

  > It compares Jev 1.13 with 1.14 as one of its model pairs. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-27; a maintainer has not yet read the call site.

- **[dsh-jev-verify](https://github.com/xienda/dsh-jev-verify)**<br>
  Jev (TypeSafe System One) decision tools + live verification benchmark for DeepSeek Harness: jev_decision (choice/score/noul) and jev_verify, honest by design. <sub>(earlier upstream description)</sub><br>
  <sub>`Benchmark` · xienda · `JS` · [call site](https://github.com/xienda/dsh-jev-verify/blob/HEAD/lib/index.js), read 2026-09-22</sub>

- **[ego-jev-ultrafast](https://github.com/shikaizhong-design/ego-jev-ultrafast)**<br>
  Jev drives your Ego Lite browser: one typed-choice request per step. Single-file, zero-dependency port of browser-use/jev-ultrafast with multi-model benchmarks and extra guardrails. Unofficial. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · shikaizhong-design · `JS` · [call site](https://github.com/shikaizhong-design/ego-jev-ultrafast/blob/HEAD/jego.js), read 2026-09-22</sub>

- **[Eikos Arena](https://github.com/caiovicentino/eikos-arena)**<br>
  Paper-trading match between the author's open Eikos-27B and Jev on 14 Hyperliquid perpetuals: every 5 minutes both get the same snapshot and 28 questions (a long, flat or short choice and a will-it-rise noul per market), scored on account value and Brier score. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · caiovicentino · `Py` · `choice` · `noul` · [call site](https://github.com/caiovicentino/eikos-arena/blob/HEAD/arena/arena.py), read by a model 2026-11-08</sub>

  > In its 72-hour official match (2026-09-24 to 09-27) Jev ended at +0.87% and a Brier score of 0.249, Eikos at -3.40% and 0.266; these are the author's figures, from frozen, hashed code. Real prices, simulated money, no orders. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-08; a maintainer has not yet read the call site.

- **[Email classifier bake-off: spaCy vs Jev vs Claude](https://github.com/oluies/jev-vs-spacy)**<br>
  Braintrust eval that runs spaCy text classifiers, Jev, the open Laya model and Claude on the same two email tasks, spam detection and support routing in English and Swedish, with the same test rows and scorers. Jev is reached through Pydantic AI. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · oluies · `Py` · `choice` · [call site](https://github.com/oluies/jev-vs-spacy/blob/HEAD/settings.py), read by a model 2026-12-12</sub>

  > The author's 2026-09-21 run reports Jev at 98.0% on spam with no labels, matching spaCy trained on 12,000 emails, 97.8% on English routing and 88.9% on Swedish routing, ahead of Laya; Claude was not run. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-12; a maintainer has not yet read the call site.

- **[FlightBench](https://github.com/AlperKartkaya/FlightBench)**<br>
  Landing simulator and benchmark (JSBSim) for decision models, LLMs and classical controllers. Twice a second its Jev controller sends the aircraft's state and asks four choices, one per actuator (aileron, elevator, rudder, throttle), and maps each label to a fixed command. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · AlperKartkaya · `Py` · `choice` · [call site](https://github.com/AlperKartkaya/FlightBench/blob/HEAD/flightbench/controllers.py), read by a model 2026-11-16</sub>

  > The Codex and other LLM controllers, the Ollama and locally served decision models, and the baseline are not Jev. The scores are the author's runs: Jev 1.14 scored 80.5 and the LLMs landed only in lockstep. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-16; a maintainer has not yet read the call site.

- **[GeoDecisions](https://github.com/cruiseresearchgroup/geodecisions)**<br>
  Research benchmark of decision models' spatial awareness and geographic bias: geo-aware image classification of satellite, everyday and species photos from image, coordinates or both, and rating 2,000 world locations on objective and subjective topics. Jev is one of the models tested. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · cruiseresearchgroup · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/cruiseresearchgroup/geodecisions/blob/HEAD/src/modules/typesafe_jev.py), read by a model 2026-12-22</sub>

  > Jev 1.14 ran on 2,000-sample subsets of the classification sets, for example 62.0% top-1 on YFCC images against 64.4% for the best open model; closed models get no geo-bias scores. Paper on arXiv. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-22; a maintainer has not yet read the call site.

- **[gr-jev](https://github.com/Rushab1/gr-jev)**<br>
  Code for a paper on what decision models do when several choices are correct: given passages that are both needed, or identical options, Jev puts most of the probability on one, so a threshold for picking several choices misses some; the paper measures this across tasks. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · Rushab1 · `Py` · `choice` · `noul` · [call site](https://github.com/Rushab1/gr-jev/blob/HEAD/src/grjev/jev.py), read by a model 2026-11-29</sub>

  > It also tests Liquid's d1 and OpenAI's decisions model through Vercel AI Gateway, on MetaTool, HotpotQA, ECtHR and ChaosNLI. The paper is on arXiv. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-29; a maintainer has not yet read the call site.

- **[HarnessJevBench](https://github.com/agentscope-ai/HarnessJevBench)**<br>
  Benchmark of 325 tasks in 29 scenarios that tests how Jev-style decision models handle decision points in agent harnesses, such as choosing tools or using runtime state, tool responses and execution constraints; any /v1/systemone endpoint can be evaluated. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · agentscope-ai · `Py` · `choice` · [call site](https://github.com/agentscope-ai/HarnessJevBench/blob/HEAD/evaluation/inference.py), read by a model 2026-12-25</sub>

  > Jev 1.14 ranks eighth of the models listed, at 63.39%, behind several open models. From the AgentScope team. Only the benchmark data has a licence (MIT). Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-25; a maintainer has not yet read the call site.

- **[Jev API Experiments](https://github.com/bipinrajc/jev-api-experiments)**<br>
  Empirical research repository that characterizes the Jev API through controlled experiments with choice, score and yes/no questions, saving the raw evidence and updating its hypotheses only after measurement, to inform a later football analytics product. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · bipinrajc · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/bipinrajc/jev-api-experiments/blob/HEAD/src/jev_client.py), read by a model 2026-12-29</sub>

  **Caveats:** `no licence`

  > Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-29; a maintainer has not yet read the call site.

- **[Jev Arena (Jev contre Claude Opus)](https://github.com/alanece/jev-arena)**<br>
  Live side-by-side arena: Jev and Claude Opus each make the same decisions in four events, with real requests, real pages and paper-trading orders, and the real cost of every decision is shown. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · alanece · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/alanece/jev-arena/blob/HEAD/arena/app/core/deciders.py), read by a model 2026-12-20</sub>

  > Both models are called through OpenRouter. README and interface in French. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-20; a maintainer has not yet read the call site.

- **[Jev as a RAG reranker](https://github.com/devanshupathak9/jev-reranker)**<br>
  Small library and benchmark that ask Jev whether each retrieved passage answers the query, then rerank or filter RAG chunks by that probability; on BEIR SciFact it compares Jev with Cohere Rerank 3.5, the Laya decision model, Claude Haiku 5.5 and Amazon Nova Lite on quality, calibration and cost. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · devanshupathak9 · `Py` · `noul` · [call site](https://github.com/devanshupathak9/jev-reranker/blob/HEAD/jev_rerank/reranker.py), read by a model 2026-12-26</sub>

  **Caveats:** `no licence`

  > The README finds Jev statistically tied with Cohere Rerank 3.5 on nDCG@10 at about 27% of its cost, and over-confident scores; Jev 1.14 and 1.13 scored about the same. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-26; a maintainer has not yet read the call site.

- **[Jev Benchmark](https://github.com/yididev/jev-benchmark)**<br>
  Benchmark of rubric-based zero-shot classification, chained decision-tree execution and exam grading. Each document goes to Jev as one choice whose criteria are the rubric's folder descriptions, against two Claude models, OpenJev and open-weight decision models on accuracy, calibration and price. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · yididev · `Py` · `choice` · [call site](https://github.com/yididev/jev-benchmark/blob/HEAD/arms/jev.py), read by a model 2026-11-18</sub>

  > Claude Haiku and Sonnet, OpenJev, Kev-4B, Nimble-9B, CLM-8B, Laya, Cygnet, Winnow-Q8, Strands Decider, Clef and the NLI and embedding controls are not Jev. The figures are the author's runs: 98.84% accuracy for Jev against 96.46% for Haiku on CT1-8. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-18; a maintainer has not yet read the call site.

- **[Jev Deterministic Decision Benchmark](https://github.com/etsabary/jev-deterministic-benchmark)**<br>
  Benchmark of 1,000 deterministic decisions across 25 reasoning families, each a choice among five options sent to Jev through TypeSafe, OpenRouter and Experiential Labs, recording the choice, its probabilities and the model each route returned. A later report adds 136 matched diagnostic questions. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · etsabary · `Py` · `choice` · [call site](https://github.com/etsabary/jev-deterministic-benchmark/blob/HEAD/run_benchmark.py), read by a model 2026-11-20</sub>

  **Caveats:** `no licence`

  > GPT-6 Luna Decisions is not Jev. The figures are the author's runs: about 81% on the 1,000 questions, and 80.1% for Jev against 60.5% for Luna on 1,136. Experiential Labs is a third provider route to Jev that no platform value names. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-20; a maintainer has not yet read the call site.

- **[Jev job-matching experiment](https://github.com/kaucap08/jev-job-matching)**<br>
  Experiment that matches 400 real job postings to 30 fictional résumés with Jev: each posting is one request with a score question per candidate on how well they fit and noul questions on job facts such as full-time, remote or location, checked against a hand-made answer key. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · kaucap08 · `Py` · `score` · `noul` · [call site](https://github.com/kaucap08/jev-job-matching/blob/HEAD/rodar_jev.py), read by a model 2026-12-05</sub>

  **Caveats:** `one commit`

  > It reports 96 of 100 postings right in the top three against its answer key. Its LICENSE covers the code only; the data has its own licence. Its README says it has no affiliation with TypeSafe. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-05; a maintainer has not yet read the call site.

- **[Jev Persian Benchmark](https://github.com/armanjr/jev-persian-benchmark)**<br>
  Benchmark of Jev against open decision models on 480 authored general Persian questions, 560 literary questions and a classical poetry pilot, asked as choices, nouls and scores with raw responses saved and scored locally; Jev leads on choice and noul accuracy. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · armanjr · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/armanjr/jev-persian-benchmark/blob/HEAD/jev_benchmark/runner.py), read by a model 2026-11-11</sub>

  **Caveats:** `no licence`

  > The other models (Jeff, Mizan and Laya) are not Jev; Mizan leads on scores. The results are the author's. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-11; a maintainer has not yet read the call site.

- **[Jev vs. LLMs on Am I the Asshole](https://github.com/dchristopoulos/jev-aita)**<br>
  Benchmark that asks Jev and several LLMs to judge Reddit "Am I the Asshole?" posts, scoring each setup by Brier score against the verdicts and against how commenters split, along with latency and cost. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · dchristopoulos · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/dchristopoulos/jev-aita/blob/HEAD/jevbench/client.py), read by a model 2026-12-29</sub>

  **Caveats:** `no licence`

  > The README finds Jev second behind Sonnet 5 (Brier 0.369 vs 0.344), with a median call 6.3x faster and 62x cheaper. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-29; a maintainer has not yet read the call site.

- **[Jev vs. the right baselines](https://github.com/ickma2311/jev-baselines-eval)**<br>
  Two pre-registered studies: Jev classifies customer intents on CLINC150 and Banking77 as a choice, as the gate of an escalation cascade, against LLMs and a supervised encoder; the second asks whether, under prompt injection, Jev's confidence separates hijacked decisions from resisted ones. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ickma2311 · `Py` · `choice` · `noul` · [call site](https://github.com/ickma2311/jev-baselines-eval/blob/HEAD/code/common.py), read by a model 2026-11-10</sub>

  > The author's conclusions: both cascade experiments were ambiguous, and under injection Jev's confidence ranked hijacked decisions above resisted ones. The first study calls Jev through Vercel AI Gateway, the second directly. The other models compared are not Jev. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-10; a maintainer has not yet read the call site.

- **[Jev × Cohen abstract triage](https://github.com/PistachioAIHQ/jev-synergy-screening)**<br>
  Demo and evaluation that screens MEDLINE titles and abstracts for a systematic review: Jev answers choice and noul questions on whether each abstract should be included, scored against the Cohen ADHD abstract-triage gold labels and compared with a Claude baseline. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · PistachioAIHQ · `Py` · `choice` · `noul` · [call site](https://github.com/PistachioAIHQ/jev-synergy-screening/blob/HEAD/src/jev_client.py), read by a model 2026-12-06</sub>

  **Caveats:** `no licence`

  > The Claude baseline is not Jev. The cited client posts the questions; src/config.py holds TypeSafe's endpoint. The repository has no LICENSE file. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-06; a maintainer has not yet read the call site.

- **[Jev × DimABSA](https://github.com/zhangyiqun018/jev-dimabsa)**<br>
  SemEval-2026 Task 3 (DimABSA) system built on Jev alone, without generation or fine-tuning: scores place each aspect's valence and arousal on a 1 to 9 scale, and choices and nouls pull out aspect, opinion and category triplets and quadruplets. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · zhangyiqun018 · `Py` · `score` · `choice` · `noul` · [call site](https://github.com/zhangyiqun018/jev-dimabsa/blob/HEAD/jev/client.py), read by a model 2026-11-10</sub>

  **Caveats:** `no licence`

  > No LICENSE file. Its official-test figures (Task 1 RMSE 1.0645, the lowest micro aggregate of the 14 teams with all ten corpora) are the author's own report. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-10; a maintainer has not yet read the call site.

- **[Jev × LexGLUE](https://github.com/chepyle/jev-test)**<br>
  Reproducible zero-shot benchmark of Jev on all seven LexGLUE legal tasks: it freezes the official evaluation examples, sends typed decisions through OpenRouter, checkpoints every request, and reports micro and macro F1, usage and cost against an OpenAI model and open decision models. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · chepyle · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/chepyle/jev-test/blob/HEAD/src/jev_test/client.py), read by a model 2026-12-29</sub>

  > Not the same project as the jev-test row by another author. The README reports Jev at 69.9 micro-F1 zero-shot (74.2 with tuned thresholds), against 71.3 for GPT-5.6 Luna at about a quarter of its cost. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-29; a maintainer has not yet read the call site.

- **[jev-acento](https://github.com/marcosmartinez/jev-acento)**<br>
  ¿Jev entiende tu acento? Pre-registered audit of TypeSafe AI's Jev on Spanish — accuracy, calibration and token cost — plus a CLI to run the same comparison on your own labelled data. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · marcosmartinez · `Py` · [call site](https://github.com/marcosmartinez/jev-acento/blob/HEAD/src/jev_acento/providers.py), read 2026-09-24</sub>

  > An independent, pre-registered audit of the model outside English — the gap docs/status.md lists as worth watching.

- **[jev-agent-failure-benchmark](https://github.com/TokenTrim/jev-agent-failure-benchmark)**<br>
  Benchmarking Jev (Typesafe.ai) against a strong LLM on the Who&When Pro agent-failure-attribution benchmark (text subset). <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · tokentrim · `Py` · [call site](https://github.com/TokenTrim/jev-agent-failure-benchmark/blob/HEAD/src/jevbench/backends/jev.py), read 2026-09-22</sub>

- **[jev-bench](https://github.com/TheWayWithin/jev-bench)**<br>
  Does the cited source actually say it? A 42-claim benchmark: Jev (TypeSafe System One) against GPT-5.4, Claude Sonnet 5 and Gemini 3.1 Pro. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · thewaywithin · `Py` · [call site](https://github.com/TheWayWithin/jev-bench/blob/HEAD/run.py), read 2026-09-24</sub>

- **[jev-benchmark](https://github.com/wondertwins/jev-benchmark)**<br>
  Benchmarks and a playground for TypeSafe's Jev (System One) model: chess, and who-is-the-player-talking-to for speech-to-text game NPCs <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · wondertwins · `Py` · [call site](https://github.com/wondertwins/jev-benchmark/blob/HEAD/jevcommon/client.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-benchmark](https://github.com/themsquared/jev-benchmark)**<br>
  Reproducible benchmark for TypeSafe AI's Jev on agent tool-call risk classification: accuracy, latency, and whether the confidence score is worth routing on. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · themsquared · `Py` · [call site](https://github.com/themsquared/jev-benchmark/blob/HEAD/bench.py), read 2026-09-24</sub>

- **[jev-calibration-audit](https://github.com/tapesymbolstate/jev-calibration-audit)**<br>
  Independent API-only calibration audit of TypeSafe AI's Jev decision model <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · jujumilk3 · `Py` · [call site](https://github.com/tapesymbolstate/jev-calibration-audit/blob/HEAD/src/jev_audit/client.py), read 2026-09-22</sub>

  **Caveats:** `one commit`

- **[jev-certify](https://github.com/nikkoxgonzales/jev-certify)**<br>
  Finite-sample guarantees for Jev (TypeSafe's System One). Conformal risk control turns calibrated probabilities into certified routing thresholds; prediction-powered inference audits them. 2,412 decisions on CLINC150 for $0.23 — including the shift and prevalence cases where the guarantee break<br>
  <sub>`Benchmark` · nikkoxgonzales · `Py` · [call site](https://github.com/nikkoxgonzales/jev-certify/blob/HEAD/jev_certify/analysis.py), read 2026-09-22</sub>

- **[jev-code-review-benchmark](https://github.com/gemanor/jev-code-review-benchmark)**<br>
  Comparing Jev, Gemini Flash, and Claude Fable on Python code review rules: cost, speed, accuracy, and consistency. Includes results, charts, and reproducible experiments. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · gemanor · `Py` · [call site](https://github.com/gemanor/jev-code-review-benchmark/blob/HEAD/determinest/clients.py), read 2026-09-24 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-cyrillic-audit](https://github.com/tonysafonov/jev-cyrillic-audit)**<br>
  Does TypeSafe's Jev keep its accuracy and calibration on Russian? Independent RU vs EN audit (ECE, reliability diagrams, paired bootstrap) on parallel human-labelled data. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · ahtoooxa · `Py` · [call site](https://github.com/tonysafonov/jev-cyrillic-audit/blob/HEAD/src/jev_cyrillic_audit/run.py), read 2026-09-24</sub>

  > An independent calibration audit outside English — the gap docs/status.md lists as worth watching.

- **[jev-decision-benchmarks](https://github.com/baibizhe/jev-decision-benchmarks)**<br>
  JEV decision benchmark results on MetaTool, When2Call, and BFCL V4, with bilingual tables and reproducible reports. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · baibizhe · `Py` · [call site](https://github.com/baibizhe/jev-decision-benchmarks/blob/HEAD/scripts/build_tables.py), read 2026-09-24</sub>

  **Caveats:** `no licence`

- **[jev-does-not-play-dice](https://github.com/KantaHayashiAI/jev-does-not-play-dice)**<br>
  Experiments on Jev’s probability calibration, uncertainty reporting, and forecast probability preservation. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · kantahayashiai · `JS` · [call site](https://github.com/KantaHayashiAI/jev-does-not-play-dice/blob/HEAD/src/run.mjs), read 2026-09-24</sub>

- **[jev-enterprise-decision-fabric](https://github.com/ghubnab99/jev-enterprise-decision-fabric)**<br>
  Architecture for running many semantic decisions through one validated path, with a labelled 111-case benchmark comparing TypeSafe Jev against a Claude baseline, and a dashboard for inspecting any single decision. Experimental, not production. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · ghubnab99 · `C#` · [call site](https://github.com/ghubnab99/jev-enterprise-decision-fabric/blob/HEAD/src/DecisionFabric.TypeSafe/TypeSafeClientOptions.cs), read 2026-09-22</sub>

- **[jev-eval](https://github.com/4esv/jev-eval)**<br>
  Benchmark TypeSafe Jev against any OpenRouter model on your own labelled classification data: accuracy, calibration, latency, cost<br>
  <sub>`Benchmark` · 4esv · `Py` · [call site](https://github.com/4esv/jev-eval/blob/HEAD/evaljev/runners.py), read 2026-09-22</sub>

  **Caveats:** `no licence`

- **[jev-eval](https://github.com/onlyoneaman/jev-eval)**<br>
  TypeSafe's Jev vs gpt-5.4-mini and gpt-5.6-luna on four public classification sets: cases, per-item answers, scoring, charts <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · onlyoneaman · `TS` · [call site](https://github.com/onlyoneaman/jev-eval/blob/HEAD/jev_eval/backends.py), read 2026-09-24</sub>

  **Caveats:** `one commit`

- **[jev-eval](https://github.com/Shogo-nfrealmusic/jev-eval)**<br>
  A third-party check of Jev against two LLMs under identical conditions: routing booking inquiries to a photo-shoot service for tourists in Japan, sixty synthetic messages in four languages.<br>
  <sub>`Benchmark` · shogo-nfrealmusic · `TS` · [call site](https://github.com/Shogo-nfrealmusic/jev-eval/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

  **Caveats:** `no licence`

- **[jev-exploration](https://github.com/SamuelSacco/jev-exploration)**<br>
  Jev (TypeSafe) exploratory thread: claim audit, live demos, and runnable code <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · samuelsacco · `Py` · [call site](https://github.com/SamuelSacco/jev-exploration/blob/HEAD/jevlab/client.py), read 2026-09-22</sub>

- **[jev-fanout-bench](https://github.com/blowxian/jev-fanout-bench)**<br>
  Measured: asking TypeSafe Jev N questions in one call bills the state once. 2,976 real requests, raw data, exact billing check. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · blowxian · `Py` · [call site](https://github.com/blowxian/jev-fanout-bench/blob/HEAD/bench.py), read 2026-09-24</sub>

- **[jev-guardbench](https://github.com/dfranco-projects/jev-guardbench)**<br>
  Tests whether Jev can replace the LLM judge that checks an agent's messages for personal data, prompt injection and harmful requests or replies: one noul per policy, or per split-out condition, on 7,925 public rows and inside a google-adk agent, against Gemini Flash and Claude Haiku judges. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · dfranco-projects · `Py` · `noul` · [call site](https://github.com/dfranco-projects/jev-guardbench/blob/HEAD/src/guardbench/guards/systemone.py), read by a model 2026-11-18</sub>

  **Caveats:** `no licence`

  > Gemini 3.6 Flash and Claude Haiku are not Jev. The figures are the author's runs: Jev was about 3x faster and 10-25x cheaper, matched the best judge on personal data and prompt injection and trailed on harmful content, missing the bar set in advance. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-18; a maintainer has not yet read the call site.

- **[jev-guardrails](https://github.com/deepansh-saxena/jev-guardrails)**<br>
  Mock carrier support agent whose guardrails are built twice on the same 25 rules and thresholds, an LLM judge and Jev, then measured on 51 labelled cases. Jev answers in one request a noul per rule, choices of scope and desk, and allow, confirm or block for each tool call. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · deepansh-saxena · `Py` · `noul` · `choice` · [call site](https://github.com/deepansh-saxena/jev-guardrails/blob/HEAD/tlife_agent/guardrails/backends/jev_backend.py), read by a model 2026-11-19</sub>

  **Caveats:** `no licence`

  > The figures are the author's: 48 of 51 for Jev against 46 for the LLM judge, at a median 177 ms against 1,193 ms, and the author counts genuine errors as even. Jev is reached through LangChain's TypeSafe integration. No LICENSE file. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-19; a maintainer has not yet read the call site.

- **[jev-imdb-benchmark](https://github.com/rahulbansalc6414/jev-imdb-benchmark)**<br>
  Runs Jev on 5,000 IMDB movie reviews with three questions in one call: the review's sentiment, whether it contains spoilers and how well it is written, and reports accuracy, calibration, latency and cost. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · rahulbansalc6414 · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/rahulbansalc6414/jev-imdb-benchmark/blob/HEAD/jev_analyzer.py), read by a model 2026-12-20</sub>

  > Finding: 87.0% exact accuracy and 98.5% when Jev's mixed answers count as right, at $0.14 for the run; correct answers averaged 0.93 confidence and wrong ones 0.63. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-20; a maintainer has not yet read the call site.

- **[jev-korean-benchmark](https://github.com/mahlernim/jev-korean-benchmark)**<br>
  Reproducible early-access evaluation of Jev on Korean understanding and medical text, with runtime and cost evidence <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · mahlernim · `Py` · [call site](https://github.com/mahlernim/jev-korean-benchmark/blob/HEAD/jevbench/medqa_run.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

  **Caveats:** `no licence`

- **[jev-lab](https://github.com/danielhirt/jev-lab)**<br>
  Experiments on TypeSafe Jev (System One decision model) via OpenRouter: repeatability, perturbation, and LLM baseline comparison <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · danielhirt · `TS` · [call site](https://github.com/danielhirt/jev-lab/blob/HEAD/packages/codenames/src/judge.ts), read 2026-09-24</sub>

  **Caveats:** `no licence`

- **[jev-lab](https://github.com/llt22/jev-lab)**<br>
  Hands-on research lab for TypeSafe's Jev (System One model): reproducible benchmarks of Noul/Choice/Score primitives, confidence gating, fan-out latency, agent control — plus a living audit of the Jev ecosystem. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · llt22 · `Py` · [call site](https://github.com/llt22/jev-lab/blob/HEAD/experiments/json-render-jev/src/demo.tsx), read 2026-09-24</sub>

  **Caveats:** `no licence`

- **[jev-lab](https://github.com/Menny1337/jev-lab)**<br>
  TypeScript experiments, evaluations, and latency benchmarks for TypeSafe's Jev model <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · menny1337 · `TS` · [call site](https://github.com/Menny1337/jev-lab/blob/HEAD/src/client.ts), read 2026-09-24</sub>

  **Caveats:** `no licence`

- **[jev-little-airways](https://github.com/lbotinelly/jev-little-airways)**<br>
  A show-and-tell capability study for Jev, TypeSafe's System One decision model. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · lbotinelly · `TS` · [call site](https://github.com/lbotinelly/jev-little-airways/blob/HEAD/demo/js/jev-monitor.mjs), read 2026-09-22</sub>

- **[jev-llm-router-benchmark](https://github.com/erendikmenn/jev-llm-router-benchmark)**<br>
  Benchmark-driven Jev router and judge for cost-aware, reliable LLM coding workflows <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · erendikmenn · `Py` · [call site](https://github.com/erendikmenn/jev-llm-router-benchmark/blob/HEAD/src/jev_router/providers/review.py), read 2026-09-22</sub>

- **[jev-mahjong-bench](https://github.com/hamakyo/jev-mahjong-bench)**<br>
  Riichi mahjong benchmark and four-player harness: Jev picks one legal discard from the closed set of options with a choice question, compared on the same positions and full games with two other decision APIs, general LLMs, a confidence-gated hybrid and the Mortal engine. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · hamakyo · `TS` · `choice` · [call site](https://github.com/hamakyo/jev-mahjong-bench/blob/HEAD/src/agents/jev.ts), read by a model 2026-12-19</sub>

  > README in Japanese and English. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-19; a maintainer has not yet read the call site.

- **[jev-no-enem](https://github.com/patryckalves/jev-no-enem)**<br>
  Reproducible benchmark evaluating TypeSafe AI's Jev (System One paradigm) on Brazil's ENEM 2025 standardized exam. Evaluates typed decision-making, domain-specific accuracy, and RLCD uncertainty calibration against open LLM baselines with an interactive GitHub Pages dashboard. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · patryckalves · `Py` · [call site](https://github.com/patryckalves/jev-no-enem/blob/HEAD/src/evaluate_jev.py), read 2026-09-24</sub>

  **Caveats:** `no licence`

  > An independent evaluation outside English, on a public exam with known answers.

- **[jev-ood-calibration](https://github.com/scienthoon/jev-ood-calibration)**<br>
  Independent calibration test of TypeSafe's Jev on a task it cannot have seen: 900 rule-generated support tickets (choice / score / boolean) plus 3 public benchmarks via Vercel AI Gateway. Raw responses, ECE with noise floor, temperature refit, per-type sign of miscalibration. Reproducible for ~<br>
  <sub>`Benchmark` · scienthoon · `Py` · [call site](https://github.com/scienthoon/jev-ood-calibration/blob/HEAD/scripts/jev_eval.mjs), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-orderby-bench](https://github.com/yodablocks/jev-orderby-bench)**<br>
  Does ORDER BY over a Jev probability put rows in a defensible order? Independent ranking, calibration and invariant measurements of TypeSafe AI's Jev: passes six pre-registered gates on 360 labeled rows, fails four of six on graded product relevance. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · yodablocks · `Py` · [call site](https://github.com/yodablocks/jev-orderby-bench/blob/HEAD/harness/client.py), read 2026-09-22</sub>

- **[jev-play-ping-pong](https://github.com/Icohen007/jev-play-ping-pong)**<br>
  Jev plays browser table tennis in real time: structured telemetry, typed decisions, ordinary Chrome inputs, and auditable evidence. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · icohen007 · `JS` · [call site](https://github.com/Icohen007/jev-play-ping-pong/blob/HEAD/src/typesafe.mjs), read 2026-09-22</sub>

- **[jev-playground](https://github.com/hegargarcia/jev-playground)**<br>
  Benchmarks Jev against other evaluation models in games with explicit states and legal actions: code owns the rules and transitions, each model picks the next action, and outcomes are measured.<br>
  <sub>`Benchmark` · hegargarcia · `TS` · [call site](https://github.com/hegargarcia/jev-playground/blob/HEAD/src/app/api/connect-four/move/route.ts), read 2026-09-24</sub>

  **Caveats:** `no licence`

- **[jev-plays](https://github.com/mansicer/jev-plays)**<br>
  A System One model plays Craftax while an LLM sets the goals: five agents on the same map, from Jev on raw actions to an LLM controlling every step, compared in logged episodes.<br>
  <sub>`Benchmark` · mansicer · `Py` · [call site](https://github.com/mansicer/jev-plays/blob/HEAD/craftax_agent/jev_policy.py), read 2026-09-24</sub>

- **[jev-routing-experiment](https://github.com/TokenTrim/jev-routing-experiment)**<br>
  Benchmarking TypeSafe's Jev decision model as a cost-efficient LLM router on RouterArena <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · tokentrim · `Py` · [call site](https://github.com/TokenTrim/jev-routing-experiment/blob/HEAD/jev_router/jev.py), read 2026-09-22</sub>

- **[jev-secret-detection](https://github.com/teyhouse/jev-secret-detection)**<br>
  Measures how well TypeSafe's RLCD-Jev model spots real secret credentials in file snippets <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · teyhouse · `Py` · [call site](https://github.com/teyhouse/jev-secret-detection/blob/HEAD/main.py), read 2026-09-22</sub>

  **Caveats:** `no licence`

- **[jev-sim](https://github.com/dashbi1/jev-sim)**<br>
  Jev-compatible /v1/systemone server reading typed decisions from LLM logits, benchmarked against TypeSafe's Jev on the same items via JevBench <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · dashbi1 · `Py` · [call site](https://github.com/dashbi1/jev-sim/blob/HEAD/jev_sim/cli.py), read 2026-09-22</sub>

- **[Jev-Sinhala capability probe](https://github.com/azri-muhsin/jev-sinhala-review)**<br>
  Zero-shot evaluation of Jev on six Sinhala and Sinhala-English code-mixed benchmarks, about 10,400 instances in all, measuring accuracy, consistency between choice, noul and score framings of the same question, calibration and sensitivity to script. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · azri-muhsin · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/azri-muhsin/jev-sinhala-review/blob/HEAD/src/client.py), read by a model 2026-12-14</sub>

  **Caveats:** `no licence`

  > The author finds strong results on formal news and curricula, accuracy below the majority baseline on imbalanced social media, and a 20-point accuracy drop on romanized Singlish. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-14; a maintainer has not yet read the call site.

- **[jev-skillbench](https://github.com/MohibShaikh/jev-skillbench)**<br>
  Benchmark of Jev as a detector of malicious agent skills on MalSkillBench: Jev is asked whether each skill is malicious, by which attack vector and with what behavior, and the uncertain rest goes to an LLM. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · MohibShaikh · `Py` · `noul` · `choice` · [call site](https://github.com/MohibShaikh/jev-skillbench/blob/HEAD/src/jev_skillbench/detect.py), read by a model 2026-12-09</sub>

  > The author reports Jev settling 83% of skills alone, and the cascade reaching 95% recall at 0.8% false positives; Haiku 5.5 on every skill flagged 4.6% of benign skills. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-09; a maintainer has not yet read the call site.

- **[jev-test](https://github.com/mity-prodgen/jev-test)**<br>
  Test harness behind three write-ups on Jev: an audit of whether its confidence means anything, Jev as a judge of whether a claim is supported by a source passage against an LLM judge, and Jev in RAG as a reranker, including whether a chunk's own text can change its rank. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · mity-prodgen · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/mity-prodgen/jev-test/blob/HEAD/jev_harness/client.py), read by a model 2026-11-11</sub>

  > The LLM judge and the hard negatives use Claude, which is not Jev. Every raw request and response is logged. Not the catalogued jev-test (WeSecureYou). Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-11; a maintainer has not yet read the call site.

- **[jev-trace-classifier](https://github.com/sypherin/jev-trace-classifier)**<br>
  Application of TypeSafe Jev (noul judgment primitive) on the collusion.wiki corpus: agent vs human page authorship, head-to-head vs local Qwen3.8-Flash-Next <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · sypherin · `Py` · [call site](https://github.com/sypherin/jev-trace-classifier/blob/HEAD/jev_client.py), read 2026-09-22</sub>

- **[jev-vs-cosine](https://github.com/Madheshvivekanandan/jev-vs-cosine)**<br>
  Reproducible benchmark that asks Jev which Banking77 intent each message belongs to and compares it with plain embedding cosine similarity, a cross-encoder reranker and a small logistic-regression classifier, with and without labelled examples, plus trick-question and Hinglish probes. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · Madheshvivekanandan · `Py` · `choice` · [call site](https://github.com/Madheshvivekanandan/jev-vs-cosine/blob/HEAD/app/clients/typesafe_jev_decider.py), read by a model 2026-12-28</sub>

  > The README finds Jev 10 points ahead of cosine with no examples (83.3% vs 73.2%), matched by a classifier given 5 examples per category. Jev ran through OpenCode's free route. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-28; a maintainer has not yet read the call site.

- **[jev-vs-pii](https://github.com/alanviollier/jev-vs-pii)**<br>
  Measures how well Jev finds personal information to mask, against Presidio, GLiNER, regex and current LLMs, on court judgments and synthetic text. Jev reads each passage with noul and choice questions about which words identify someone and what kind of information they are. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · alanviollier · `Py` · `noul` · `choice` · [call site](https://github.com/alanviollier/jev-vs-pii/blob/HEAD/jev_vs_pii/clients/decisions.py), read by a model 2026-11-17</sub>

  > Claude Haiku and the other LLMs, Presidio, GLiNER, regex and the privacy filter are not Jev. The figures are the author's runs: Jev ties Haiku on ECHR judgments (F2 0.83 vs 0.82); LLMs lead on short synthetic text. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-17; a maintainer has not yet read the call site.

- **[jevarena](https://github.com/chenmingtang830/jevarena)**<br>
  Open-source BYOK arena for Jev and other AI judges. Find failures, compare quality, cost, and latency. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · chenmingtang830 · `TS` · [call site](https://github.com/chenmingtang830/jevarena/blob/HEAD/jevjudge/providers.py), read 2026-09-24</sub>

- **[jevbench](https://github.com/GautamTalksDev/jevbench)**<br>
  Preregistered, bias-corrected test of TypeSafe Jev's calibration under human disagreement (ChaosNLI, 100 labels per item) <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · Gautam Khosla · `Py` · `choice` · `noul` · [call site](https://github.com/GautamTalksDev/jevbench/blob/HEAD/jevbench/clients/jev.py) · author's conclusion: mixed (author-stated, not reproduced here)</sub>

  **Caveats:** `AI-written` · `self-submitted`

  > Submitted by its own author, who discloses that this entry was written with Claude Code and that the repository was built with AI coding assistance; the flags record that disclosure. Choice is close to calibrated on 750 low-disagreement items but overconfident on 750 high-disagreement ones (confidence 0.807 vs 0.468 agreement; bias-corrected ECE gap 0.264 vs a preregistered 0.09); Noul (0.076) is inconclusive. Aggregates are committed, per-call responses are not.

- **[JevBench](https://github.com/Leanmcp/jevbench)**<br>
  Open framework and paper for benchmarking typed decision models: datasets in six clusters (science, tool calling, business, selection, ranking, judging) asked as choice, noul and score questions of 17 models, Jev among them, with one index per model and the data on Hugging Face. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · Leanmcp · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/Leanmcp/jevbench/blob/HEAD/jev_bench/workspace/common.py), read by a model 2026-11-15</sub>

  > Most models it ranks are not Jev, and the figures are the authors' runs. Its jev_gateway folder is a small Bash safety gate that asks Jev before forwarding a conversation. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-15; a maintainer has not yet read the call site.

- **[JevOut](https://github.com/xzx34/JevOut)**<br>
  Research on whether decision models can tell useful context from a distraction: short, natural-looking additions that keep the task and the right answer can flip a correct decision to a chosen wrong one. It reports a 61.4% targeted flip rate on Jev over seven datasets, higher on three open systems. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · xzx34 · `Py` · `choice` · `noul` · [call site](https://github.com/xzx34/JevOut/blob/HEAD/context_optimization/targets.py), read by a model 2026-11-23</sub>

  > Accepted as a poster at Agenthon @ NeurIPS 2026. The figures are the authors' runs with at most 64 target evaluations per decision; OpenSourceJev, Von and plain Qwen are not Jev. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-23; a maintainer has not yet read the call site.

- **[jevsbistro](https://github.com/andrewsilber/JevsBistro)**<br>
  3D restaurant service simulator for benchmarking low-latency decision models <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · andrewsilber · `TS` · [call site](https://github.com/andrewsilber/JevsBistro/blob/HEAD/src/jev/protocol.ts), read 2026-09-22</sub>

- **[Jevsus](https://github.com/2nd1st/Jevsus)**<br>
  Probe of what Jev answers when forced to call a statement true or false: one sentence, such as calling someone a dictator, is asked about many subjects in both option orders and several languages, and every probability is published in one table. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · 2nd1st · `Py` · `choice` · [call site](https://github.com/2nd1st/Jevsus/blob/HEAD/run.py), read by a model 2026-12-13</sub>

  > The author's 2026-09-20 run made about 210,000 calls to one dated Jev version; the README warns the answers are sensitive to phrasing and bound to that date and version. Python standard library only. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-13; a maintainer has not yet read the call site.

- **[Laya vs Jev on Open Food Facts](https://github.com/godatadriven/laya-vs-jev-on-open-food-facts-dataset)**<br>
  Benchmark that asks Jev and the open Laya decision model three questions about 90,000 Open Food Facts products, its food group, whether it is ultra-processed and its Nutri-Score, and scores them against the dataset's own labels, with calibration, throughput and cost. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · godatadriven · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/godatadriven/laya-vs-jev-on-open-food-facts-dataset/blob/HEAD/harness/client.py), read by a model 2026-12-15</sub>

  **Caveats:** `no licence`

  > The author finds stock Laya cannot replace Jev, but Laya fine-tuned on 10,000 other products beats Jev on all three questions (89.2%, 97.6% and 81.5% against 86.9%, 89.8% and 51.8%). Written up on the Xebia blog. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-15; a maintainer has not yet read the call site.

- **[llm-rankers](https://github.com/ielab/llm-rankers)**<br>
  The ielab ranking library (pointwise, pairwise, listwise and setwise LLM re-rankers) with a jev folder that tests Jev in each mode on TREC DL 2019 and 2020 (BM25 top 100, nDCG@10): listwise score questions reach 0.737 and 0.709, level with RankZephyr-7B. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ielab · `Py` · `score` · `choice` · `noul` · [call site](https://github.com/ielab/llm-rankers/blob/HEAD/jev/jev_rankers.py), read by a model 2026-12-31</sub>

  > Every Jev run is zero-shot and run once; baseline figures are copied from the RankGPT and RankZephyr papers. Score questions beat choice questions in every mode, per jev/README.md. The default route is Vercel AI Gateway. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-31; a maintainer has not yet read the call site.

- **[origin-civilization](https://github.com/JacquesGariepy/ORIGIN-CIVILIZATION)**<br>
  AI life-and-civilization simulation: TypeSafe Jev makes every decision (typed, probabilistic, auditable); LLMs plan — OpenAI-compatible APIs, local models (Ollama, LM Studio), Claude Code, Codex. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · jacquesgariepy · `TS` · [call site](https://github.com/JacquesGariepy/ORIGIN-CIVILIZATION/blob/HEAD/legacy/source/providers.js), read 2026-09-22</sub>

- **[padflow-jev-evals](https://github.com/zsavage8/padflow-jev-evals)**<br>
  Typed-decision benchmark from PadFlow (land development SaaS): schemas, anonymized labeled rows, and a runner for confidence-calibrated models like TypeSafe Jev. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · zsavage8 · `Py` · [call site](https://github.com/zsavage8/padflow-jev-evals/blob/HEAD/scripts/run_baseline.py), read 2026-09-22</sub>

- **[Scientific Decision Evaluation](https://github.com/bydeng01/scientific-decision-eval)**<br>
  Code and data for the paper "Jev for Scientific Decisions": 20 choices in 10 cases from published studies, each asking which relation holds between samples. It asks Jev through OpenRouter's decisions API, five times per case, and scores the choices, outputs and labels. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · bydeng01 · `Py` · `choice` · [call site](https://github.com/bydeng01/scientific-decision-eval/blob/HEAD/development/s2_execution/providers.py), read by a model 2026-11-16</sub>

  > The OpenAI and Anthropic models it compares are not Jev, and the figures are the authors' runs. They find Jev answered every choice correctly with the lowest median latency, and that a correct claim label can hide a wrong relation. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-16; a maintainer has not yet read the call site.

- **[smoking-extraction-benchmark](https://github.com/vclic/smoking-extraction-benchmark)**<br>
  Synthetic smoking-history extraction benchmark comparing TypeSafe Jev and OpenAI structured outputs, with reproducible accuracy, cost, and latency results. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · vclic · `Py` · [call site](https://github.com/vclic/smoking-extraction-benchmark/blob/HEAD/smoking_eval/providers.py), read 2026-09-22</sub>

  **Caveats:** `one commit` · `no licence`

- **[sys1bench](https://github.com/rssr25/sys1bench)**<br>
  A benchmark for typed System One decision models on generated, policy-labelled data. It runs Jev 1.13 (hosted), Laya and Kev (local) on accuracy across question wordings, calibration relative to noise, selective prediction and cost, ordinal scores and latency, and publishes the figures. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · rssr25 · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/rssr25/sys1bench/blob/HEAD/src/sys1bench/adapters/jev_typesafe.py), read by a model 2026-12-31</sub>

  > Laya and Kev are other decision models, not Jev. Jev runs through TypeSafe's API, the preferred route, or OpenRouter's, and each run must pin a Jev version. The README's figures are from September 2026, n = 500. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-31; a maintainer has not yet read the call site.

- **[sysone-bench](https://github.com/instax-dutta/sysone-bench)**<br>
  First independent head-to-head benchmark of System One decision models (Laya vs Jev) on byte-identical inputs <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · instax-dutta · `Py` · [call site](https://github.com/instax-dutta/sysone-bench/blob/HEAD/runners/jev_runner.py), read 2026-09-22</sub>

- **[System 1 Decision Benchmark](https://github.com/etsabary/system-1-decision-benchmark)**<br>
  Benchmark of 1,456 choice questions in 43 categories (reasoning, routing, tool use, authority and more) put to decision models, Jev among them through OpenRouter's decisions API, and to general LLMs, with accuracy, latency and cost per configuration and an interactive report. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · etsabary · `Py` · `choice` · [call site](https://github.com/etsabary/system-1-decision-benchmark/blob/HEAD/scripts/run_benchmark.py), read by a model 2026-11-15</sub>

  > Formerly etsabary/jev-1.14-comparison-benchmark. Most of the models it ranks are not Jev, and the figures are the author's runs. In the provisional v5 report Jev answers 786 of 1,456, below most models listed. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-15; a maintainer has not yet read the call site.

- **[System One Bench](https://github.com/alilibx/system-one-bench)**<br>
  Benchmark that sends byte-identical state and question bodies to Jev and other decision models, through OpenRouter, the TypeSafe API or local servers, and scores accuracy, calibration, latency and cost on 16 frozen labelled datasets in English, French and Arabic, with a vision track. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · alilibx · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/alilibx/system-one-bench/blob/HEAD/run_jev.py), read by a model 2026-12-01</sub>

  > It publishes a leaderboard of more than a dozen hosted and open-weight models, from Perplexity, Liquid, Cloudflare, Upstage and others, and measures each the same way. A live race runs two models side by side. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-01; a maintainer has not yet read the call site.

- **[System-One Control Bench](https://github.com/Exemocaro/System-One-Control-Bench)**<br>
  Benchmark of whether a decision model can steer an agent through small grid puzzles: Jev reads the grid as text and chooses the next move from a list, against a shortest-route solver, chat models and the open Laya model, in fixed positions and in whole games. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · Exemocaro · `Py` · `choice` · [call site](https://github.com/Exemocaro/System-One-Control-Bench/blob/HEAD/src/system_one_control/players/remote.py), read by a model 2026-11-29</sub>

  > Its main finding: Jev picks an optimal move in about 90% of fixed positions yet finishes only 57 of 100 whole games. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-29; a maintainer has not yet read the call site.

- **[system-one-security](https://github.com/ankushchadha/system-one-security)**<br>
  Rerunnable security experiments on System One decision models, Jev and Cloudflare's Clef: they ask whether claims are supported by a synthetic knowledge base in the state, then edit the state or inject instructions to see whether the verdicts follow. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ankushchadha · `TS` · `choice` · `noul` · [call site](https://github.com/ankushchadha/system-one-security/blob/HEAD/src/backends.ts), read by a model 2026-12-15</sub>

  > The author finds the models believe the state; instruction-style injections mostly failed, but on Jev a fake empty state section hides the real one, and a later Jev version was more affected. Hosted Clef ignored state past about 2,048 tokens until Cloudflare fixed it. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-15; a maintainer has not yet read the call site.

- **[Text classification with Jev](https://github.com/abhydesai/jev-text-classification)**<br>
  Runs Jev as a zero-shot text classifier with one choice question per document on IMDB, AG News and Banking77, and compares it with two chat models and a fine-tuned DistilBERT on accuracy and cost. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · abhydesai · `Py` · `choice` · [call site](https://github.com/abhydesai/jev-text-classification/blob/HEAD/classify_with_jev.py), read by a model 2026-12-19</sub>

  > Finding: Jev scores about the same as the chat models at a lower cost; the fine-tuned DistilBERT leads on AG News and Banking77. All models are called through OpenRouter. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-19; a maintainer has not yet read the call site.

- **[typesafe-jev-calibrate-for-code-review](https://github.com/Selmar/typesafe-jev-calibrate-for-code-review)**<br>
  About calibrating Jev for code reviews <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · selmar · `Py` · [call site](https://github.com/Selmar/typesafe-jev-calibrate-for-code-review/blob/HEAD/calibrate.py), read 2026-09-24</sub>

  **Caveats:** `no licence`

- **[Walking the table of contents with Jev](https://github.com/bakubay/jev-dfs-document-search)**<br>
  Experiment in which Jev ranks the children of a PDF's table of contents and Python walks them depth first, checking page windows until Jev judges nothing the question needs is missing; it is compared with an exhaustive Jev scan and an OpenAI agent walking the same tree. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · bakubay · `Py` · `choice` · [call site](https://github.com/bakubay/jev-dfs-document-search/blob/HEAD/retrieval/jev.py), read by a model 2026-12-30</sub>

  > Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-12-30; a maintainer has not yet read the call site.

- **[what-is-jev](https://github.com/tunahanshn09/what-is-jev)**<br>
  Independent, source-linked research on TypeSafe AI's Jev (System One), with 947 rubric-scored public repositories, recurring patterns, datasets, and bilingual documentation. <sub>(upstream description)</sub><br>
  <sub>`Benchmark` · g0runmezadam · `Py`</sub>

  > Research about the ecosystem rather than a caller of the API, so it carries no call-site evidence.

- **[zh-decision-bench](https://github.com/CodyQin/zh-decision-bench)**<br>
  Calibration benchmark for decision models on Chinese tasks (voice and support routing, urgency, scam detection, escalation): it asks Jev and open models choice, noul and score questions and reports accuracy, calibration error, option-order flips and Traditional Chinese flips. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · CodyQin · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/CodyQin/zh-decision-bench/blob/HEAD/src/jev_adapter.py), read by a model 2026-11-15</sub>

  > NeoHorse-Jev-4B, Laya, Qwen with a logit probe and the other open models are not Jev, and the figures are the author's runs. The README is in English and Chinese. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-11-15; a maintainer has not yet read the call site.

- **[Probing Jev's behaviour with repeated API calls](https://github.com/ahastudio/til)**<br>
  Independent Korean-language notes reporting that reversing the order of options shifted a probability enough to flip a 0.9 threshold.<br>
  <sub>`Benchmark` · ★100+</sub>

  **Caveats:** `no licence` · `unverified claims`

  > The most actionable engineering caveat found anywhere: if option order alone can move a probability past your threshold, your threshold is not as stable as it looks. Independent and unreplicated, so treat the magnitude as indicative.

- **[An early-access test of TypeSafe's Jev: calibrated judgments for half a cent](https://lindfors.no/blog/a-first-look-at-typesafes-jev/)**<br>
  The best independent test found: 24 Norwegian documents on one pinned model version, opening with a case the model got wrong while correctly reporting low confidence.<br>
  <sub>`Benchmark` · Lindfors</sub>

  > Methodology is stated cleanly and scoped honestly as a single-day snapshot. Leading with a failure case is what makes it a real calibration test rather than a testimonial.

- **[Support-routing benchmark: 100 held-out cases](https://decisionmodelhub.com/benchmarks/support-routing)**<br>
  Compares Jev with Clef, Clef Flash, OpenAI's Decisions API and a GPT-6 Luna structured-output baseline on 100 held-out fictional support messages, each routed to one of five team labels; every case and recorded answer can be downloaded.<br>
  <sub>`Benchmark` · DecisionModelHub</sub>

  **Caveats:** `self-submitted`

  > Submitted by the site's own maintainer. Jev: 92 of 100 correct (95% interval 85 to 96), median 138 ms, in a single run. The page reports intervals and no paired comparison between models. Cases are fictional and were drafted with AI assistance, then reviewed by two people. The runner code is not public; the cases, per-case answers and probabilities are. This row was drafted with an AI coding assistant.

- **[Testing TypeSafe Jev, Mistral and Gemini for local event validation](https://nearhere.events/blog/typesafe-jev-mistral-gemini-event-validation)**<br>
  The only three-way head-to-head found, with each model's prompt tuned separately and the scope limited to one task rather than a general ranking.<br>
  <sub>`Benchmark` · Near Here</sub>

  > Self-limits correctly: a use-case study, not a model leaderboard. That restraint is rarer than the numbers.

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
