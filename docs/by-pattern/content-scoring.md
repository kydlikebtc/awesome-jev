# Content scoring

<sub>[awesome-jev](../../README.md) · [中文](content-scoring.zh-CN.md)</sub>

_Score quality, risk or relevance on an ordered scale._

Every catalogued example of this decision — 279 of them. The same rows, with caveats, are in [the index](../../README.md#content-scoring); [the site](https://kydlikebtc.github.io/awesome-jev/?p=content-scoring&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#content-scoring): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 2 · call site 270 · wire shape 5 · example only 0 · independent reports 15 · negative results 1 · no file cited 4. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [Cookbook: Self-consistency with choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook) <sub>`Official docs` · `Py` · `choice`</sub>
- [Pattern: Composite scoring](https://docs.typesafe.ai/patterns/composite-scoring) <sub>`Official docs` · `Py` · `score`</sub>

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](../benchmarks.md) sets every benchmark's measurement side by side.

- **[Cookbook: Self-consistency with choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook)** ⭐ — Adds an explicit "uncertain" outcome to moderation decisions and measures label agreement against the share of actions taken automatically.
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Pattern: Composite scoring](https://docs.typesafe.ai/patterns/composite-scoring)** ⭐ — Break one broad judgement into atomic scores and combine them with weights that live in your code, not in the prompt.
  <sub>`Official docs` · `Py` · `score`</sub>

- **[AutoGPT TypeSafe blocks](https://github.com/Significant-Gravitas/AutoGPT/tree/master/autogpt_platform/backend/backend/blocks/typesafe)** — Seven production blocks — choice, score, yes/no, ask-many, route, pick-best, filter — with a UTF-8 byte budget, verbatim wire capture and eleven test files.
  <sub>`Project` · ★100k+ · `Py` · `choice` · `score` · `noul` · call site [`autogpt_platform/backend/backend/blocks/typesafe/_client.py`](https://github.com/Significant-Gravitas/AutoGPT/blob/HEAD/autogpt_platform/backend/backend/blocks/typesafe/_client.py), read 2026-09-22</sub>

- **[DeepEval](https://github.com/confident-ai/deepeval)** — LLM evaluation framework that can use Jev as the judge in its existing metrics and in JevEval, a custom metric scored by Jev: you write the questions, and Jev answers them about each test case with calibrated probabilities instead of generated text. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10k+ · confident-ai · `Py` · call site [`deepeval/models/system_one/typesafe_model.py`](https://github.com/confident-ai/deepeval/blob/HEAD/deepeval/models/system_one/typesafe_model.py), read by a model 2026-12-25</sub>

- **[worldmonitor: news threat classification](https://github.com/koala73/worldmonitor)** — Two Choice questions over threat level and category, held in shadow mode after a blind evaluation found Jev merely tied the incumbent model.
  <sub>`Benchmark` · ★10k+ · `TS` · `choice` · call site [`shared/jev-classify.js`](https://github.com/koala73/worldmonitor/blob/HEAD/shared/jev-classify.js), read 2026-09-22 · author's conclusion: unfavourable (author-stated, not reproduced here) · ⚠ `shadow mode`</sub>

- **[ai-cookbook: Jev track](https://github.com/daveebbelaar/ai-cookbook)** — A graded course from a first call through each primitive, state shapes and criteria, to ticket triage and a multi-step workflow, mirroring all four official patterns.
  <sub>`Tutorial` · ★1k+ · `Py` · `choice` · `score` · `noul` · call site [`models/jev/06-criteria.py`](https://github.com/daveebbelaar/ai-cookbook/blob/HEAD/models/jev/06-criteria.py), read 2026-09-22</sub>

- **[gptcache](https://github.com/zilliztech/GPTCache)** — Semantic cache for LLM calls. Its Jev evaluator asks, for a cached answer and a new request, nouls on whether the task and context match, the format fits, nothing is missing and the answer is still fresh, and reuses it only if the lowest clears the threshold (0.70 in its example). <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · zilliztech · `Py` · call site [`gptcache/similarity_evaluation/jev.py`](https://github.com/zilliztech/GPTCache/blob/HEAD/gptcache/similarity_evaluation/jev.py), read 2026-09-22</sub>

- **[jev-chat-jarvis](https://github.com/jev-chat/jev-chat-jarvis)** — An Android reply co-pilot that judges intent, timing and risk from on-screen text, while separate models handle OCR and drafting.
  <sub>`Project` · ★1k+ · `Java` · `choice` · `score` · `noul` · call site [`cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt`](https://github.com/jev-chat/jev-chat-jarvis/blob/HEAD/cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt), read 2026-09-22</sub>

- **[jev-seo](https://github.com/AgriciDaniel/jev-seo)** — SEO audit from one homepage URL: it crawls the site, checks 52 rules and Core Web Vitals, and asks Jev choice, score and noul questions about each page (type, search intent, helpfulness, trust, whether it opens with the point). Code acts only on decisive answers (0.80 confidence) and ranks fixes. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · agricidaniel · `Py` · call site [`jevseo/jev.py`](https://github.com/AgriciDaniel/jev-seo/blob/HEAD/jevseo/jev.py), read 2026-09-24</sub>

- **[pg-jev](https://github.com/realZachi/pg-jev)** — A real PostgreSQL extension exposing the primitives as SQL functions, so a semantic decision can appear in a WHERE clause over any row type.
  <sub>`Project` · ★1k+ · `Py` · `sh` · `choice` · `score` · `noul` · call site [`sql/jev--0.2.0.sql`](https://github.com/realZachi/pg-jev/blob/HEAD/sql/jev--0.2.0.sql), read 2026-09-22</sub>

- **[beebots](https://github.com/imikerussell/beebots)** — Three trading bots race on OKX perpetual futures, paper trading by default: Jev (or Gemini) picks each move as a choice from the legal actions plus a score for conviction, with a deterministic fallback, a plain-code risk layer and a live dashboard. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · imikerussell · `TS` · `choice` · `score` · call site [`src/jev.ts`](https://github.com/imikerussell/beebots/blob/HEAD/src/jev.ts), read by a model 2026-10-24</sub>

- **[crush-monitor](https://github.com/FerryCorleone/crush-monitor)** — Local web tool that analyses a pasted WeChat chat with a crush. For each message Jev weighs 12 emotions and 35 intents, showing the top three of each, and it scores the affection signals and your own replies, graded SSS to D. Text LLMs can stand in for Jev. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · ferrycorleone · `TS` · call site [`server/provider-config.ts`](https://github.com/FerryCorleone/crush-monitor/blob/HEAD/server/provider-config.ts), read 2026-09-24</sub>

- **[dasheng](https://github.com/wquguru/dasheng)** — Read-aloud trainer for English: a streaming ASR model transcribes, alignment picks the words that differ, and Jev judges only those, a noul on whether it is the same word, a choice of error type, and a 1–5 score of whether the sentence kept its meaning. Pronunciation is not scored. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · wquguru · `JS` · call site [`lib/jev.js`](https://github.com/wquguru/dasheng/blob/HEAD/lib/jev.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-as-a-judge](https://github.com/danielgshea/jev-as-a-judge)** — Tests Jev as an agent-eval judge against GPT-5.6 Luna, GPT-5.6 Terra and Claude Sonnet 4.6: five frozen runs of a weather agent, each judged 100 times for a quality score and a pass-or-fail call. Jev matched the human label on all 500 calls, against 99.8%, 96.4% and 80.0%; one reviewer, five runs. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · danielgshea · `Py` · call site [`src/evals/judges/__init__.py`](https://github.com/danielgshea/jev-as-a-judge/blob/HEAD/src/evals/judges/__init__.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-chat-jarvis-mac](https://github.com/jev-chat/jev-chat-jarvis-mac)** — 微信消息意图识别悬浮窗（macOS）：看屏 + 本地小模型判断意图和风险，再按话术生成回复候选。纯只读、不注入微信。
  <sub>`Project` · ★100+ · jev-chat · `Py` · call site [`src/judge_jev.py`](https://github.com/jev-chat/jev-chat-jarvis-mac/blob/HEAD/src/judge_jev.py), read 2026-09-22</sub>

- **[jev-chat-windows](https://github.com/jev-chat/jev-chat-windows)** — 微信（Windows 4.x）旁挂的回复辅助：窗口截图 + 本地离线 OCR 读对方消息 → Jev 判断意图 → 3 条候选一键填入，发送永远手动
  <sub>`Project` · ★100+ · jev-chat · `Py` · call site [`core/jev_client.py`](https://github.com/jev-chat/jev-chat-windows/blob/HEAD/core/jev_client.py), read 2026-09-22</sub>

- **[jev-forge](https://github.com/zwliJay/jev-forge)** — Not Jev: a toolkit that synthesizes decision data, trains and calibrates small candidate scorers (JevForge-0.8B) and serves them behind a Jev-compatible API, first for picking the next click or form control on a web page. Its benchmark sends the same held-out choice, noul and score questions to Jev. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★100+ · zwlijay · `Py` · cited file [`jevforge/bench_jev.py`](https://github.com/zwliJay/jev-forge/blob/HEAD/jevforge/bench_jev.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[jev-job-search](https://github.com/qbeka/jev-job-search)** — Job application tool run from a coding agent that asks Jev, through TypeSafe or OpenRouter, whether each posting is a paid software role at the right level and term, how well the stack matches, and which saved answer or option fits each form field, then fills the forms in Chrome for you to approve. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · qbeka · `TS` · `noul` · `choice` · `score` · call site [`src/jev/client.ts`](https://github.com/qbeka/jev-job-search/blob/HEAD/src/jev/client.ts), read by a model 2026-11-19</sub>

- **[jev-lint](https://github.com/mizchi/jev-lint)** — Linter for what parsers miss: ast-grep picks the code, Jev is asked each rule's one-sentence question about every match, such as whether the comment above claims something untrue of the code, and matches over the cutoff are flagged. 99 rules ship, from 48 questions; judged code goes to the API. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · mizchi · `TS` · call site [`src/jev.ts`](https://github.com/mizchi/jev-lint/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[jev-review](https://github.com/NiazMorshed2007/jev-review)** — A local-first MCP plugin for continuous code-quality review by coding agents.
  <sub>`Plugin` · ★100+ · niazmorshed2007 · `TS` · call site [`src/jev/client.ts`](https://github.com/NiazMorshed2007/jev-review/blob/HEAD/src/jev/client.ts), read 2026-09-22</sub>

- **[jev-review](https://github.com/devagrawal09/jev-review)** — Pre-screens code review with Jev to surface high-risk changes for a more expensive model or a person, with a local dashboard.
  <sub>`Project` · ★100+ · `TS` · `choice` · `score` · `noul` · call site [`src/review/codebase-judgments.ts`](https://github.com/devagrawal09/jev-review/blob/HEAD/src/review/codebase-judgments.ts), read 2026-09-22</sub>

- **[jevlint](https://github.com/INDXDev/jevlint)** — Model-based linter that ranks what to refactor first: Jev scores each file of a repository against principles from presets such as clean code or SOLID (levels and yes/no questions), and choice questions check code against a spec; the worst, most-changed files come first, with a fix prompt. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · INDXDev · `TS` · `score` · `noul` · `choice` · call site [`src/decision/providers.ts`](https://github.com/INDXDev/jevlint/blob/HEAD/src/decision/providers.ts), read by a model 2026-11-27</sub>

- **[jevmeter](https://github.com/ChetasLua/jevmeter)** — Scores every sentence of a video and renders the result as a live meter.
  <sub>`Project` · ★100+ · chetaslua · `Py` · call site [`jevmeter/score.py`](https://github.com/ChetasLua/jevmeter/blob/HEAD/jevmeter/score.py), read 2026-09-22</sub>

- **[killmyidea](https://github.com/monteduro/killmyidea)** — Scores a startup idea across several dimensions and returns a verdict of kill, fix or ship.
  <sub>`Project` · ★100+ · `TS` · `score` · `choice` · call site [`src/lib/typesafe.ts`](https://github.com/monteduro/killmyidea/blob/HEAD/src/lib/typesafe.ts), read 2026-09-22</sub>

- **[llm2jev](https://github.com/Yinsongxu/LLM2Jev)** — Adapt local language models into Jev-compatible structured decision engines with Choice, Score, and Noul outputs powered by prefill-only binary inference.
  <sub>`Project` · ★100+ · yinsongxu · `Py` · call site [`src/llm2jev/server/sglang_server.py`](https://github.com/Yinsongxu/LLM2Jev/blob/HEAD/src/llm2jev/server/sglang_server.py), read 2026-09-24</sub>

- **[neurolink](https://github.com/juspay/neurolink)** — The pipe layer of an AI nervous system: one interface connecting provider neurons to an application, across three inference types — generate, stream, and decide. Decide returns typed, calibrated judgments (boolean/choice/score) via TypeSafe Jev or the open-weights Laya, not text.
  <sub>`Plugin` · ★100+ · juspay · `TS` · call site [`src/lib/providers/typesafe.ts`](https://github.com/juspay/neurolink/blob/HEAD/src/lib/providers/typesafe.ts), read 2026-09-22</sub>

- **[OS1](https://github.com/nickvasilescu/os1-her)** — Realtime voice assistant with a calm on-screen presence: its director asks Jev whether a visual surface would help and which one to show, scores the warmth, pace and overwhelm of the user's latest words, and asks whether they request an irreversible action or are worth remembering. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · nickvasilescu · `Py` · `noul` · `choice` · `score` · call site [`services/orchestrator/os1_orchestrator/director.py`](https://github.com/nickvasilescu/os1-her/blob/HEAD/services/orchestrator/os1_orchestrator/director.py), read by a model 2026-12-04 · ⚠ `one commit`</sub>

- **[perch: semantic code linting](https://github.com/lakeday-org/perch)** — Tree-sitter finds and ranks methods, then user-authored YAML rules compile into nouls, with severity read as the rubric's expected value rather than the top band.
  <sub>`Project` · ★100+ · `JS` · `choice` · `score` · `noul` · call site [`src/cli.js`](https://github.com/lakeday-org/perch/blob/HEAD/src/cli.js), read 2026-09-22</sub>

- **[Pi Durable News Agent](https://github.com/disler/pi-durable-news-agent)** — Proactive news agent on pi-durable that checks 28 sources every few minutes: Jev drops off-topic items with a relevance score and topic choice, folds repeat coverage with nouls, scores importance, and rates each kept story on Hype, Facts and Signal. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · disler · `TS` · `score` · `choice` · `noul` · call site [`apps/shared/packages/jev/src/client.ts`](https://github.com/disler/pi-durable-news-agent/blob/HEAD/apps/shared/packages/jev/src/client.ts), read by a model 2026-12-17 · ⚠ `one commit` `3rd-party key`</sub>

- **[supercov](https://github.com/supercorp-ai/supercov)** — Code quality and coverage judgements for coding agents, in Rust.
  <sub>`Project` · ★100+ · supercorp-ai · `Rs` · call site [`crates/supercov-cli/src/quality.rs`](https://github.com/supercorp-ai/supercov/blob/HEAD/crates/supercov-cli/src/quality.rs), read 2026-09-22</sub>

- **[sys1grep](https://github.com/uehaj/sys1grep)** — grep by meaning, now named sys1grep: for every line Jev answers a noul on whether the line matches a meaning, such as network failure, and a threshold decides. Meanings combine with AND, OR and NOT, a regex can prefilter lines, and the meaning and the text can be in different languages. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · uehaj · `JS` · call site [`sys1grep.mjs`](https://github.com/uehaj/sys1grep/blob/HEAD/sys1grep.mjs), read by a model 2026-11-05</sub>

- **[VideoAdGuard](https://github.com/VideoAIGuard/plugin)** — Browser extension that finds sponsored segments in Bilibili videos from their subtitles and skips them; its System One option asks Jev one noul per caption and per linked product in one request, joins high-probability captions into ad ranges, and scores how AI-written a video's copy reads. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · zerotang05 · `TS` · `noul` · `score` · call site [`src/services/llm/system-one.ts`](https://github.com/VideoAIGuard/plugin/blob/HEAD/src/services/llm/system-one.ts), read by a model 2026-11-26</sub>

- **[狗头军师 Jev Chat](https://github.com/shengjidaguai-china/goutoujunshi-chat)** — Chat-reply assistant (desktop overlay, Android floating assistant, iOS keyboard) built on Jev Android. From the visible chat or a screenshot it asks Jev the literal question, the other person's intent, a danger level, whether to reply now and the best action, then has Jev pick among drafted replies. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · shengjidaguai-china · `Kt` · `choice` · `score` · `noul` · call site [`integrations/jev_android/app/src/main/java/com/jev/probe/jev/JevQuestions.kt`](https://github.com/shengjidaguai-china/goutoujunshi-chat/blob/HEAD/integrations/jev_android/app/src/main/java/com/jev/probe/jev/JevQuestions.kt), read by a model 2026-10-26 · ⚠ `3rd-party key`</sub>

- **[anydecisionmodel](https://github.com/mattt/AnyDecisionModel)** — A Swift package for typed decisions from language models (probabilities, choices, and scores), with support for local MLX models and the TypeSafe Jev API. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · mattt · `Swift` · call site [`Sources/AnyDecisionModel/Models/SystemOneDecisionModel.swift`](https://github.com/mattt/AnyDecisionModel/blob/HEAD/Sources/AnyDecisionModel/Models/SystemOneDecisionModel.swift), read by a model 2026-12-24</sub>

- **[aside-jev](https://github.com/himomohi/aside-jev)** — Aside agents decide with TypeSafe Jev (System One: Choice/Score/Noul). Not a Cua binding — Jev is the model, Aside is the browser runtime. <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · himomohi · `Py` · call site [`src/aside_jev/jev.py`](https://github.com/himomohi/aside-jev/blob/HEAD/src/aside_jev/jev.py), read 2026-09-22</sub>

- **[call-coach-ai](https://github.com/ZeroGold/call-coach-ai)** — Jev powered call coach <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · zerogold · `TS` · call site [`lib/coach.mjs`](https://github.com/ZeroGold/call-coach-ai/blob/HEAD/lib/coach.mjs), read by a model 2026-11-05</sub>

- **[citation-verifier](https://github.com/MarissaFamularo/citation-verifier)** — Check whether each cited paper supports the sentence citing it. Claude proves the quote, TypeSafe's Jev scores it, a human decides. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · marissafamularo · `JS` · call site [`src/lib/typesafe.js`](https://github.com/MarissaFamularo/citation-verifier/blob/HEAD/src/lib/typesafe.js), read 2026-09-22</sub>

- **[Clean Code Review](https://github.com/frostney/clean-code-review)** — Reviewer for a public GitHub pull request, a diff or a file: for every code file it asks Jev, through Vercel AI Gateway, a question set drawn from Robert C. Martin's Clean Code (score and noul questions on naming, functions, comments and smells), and a writing model drafts the review. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · frostney · `TS` · `noul` · `score` · call site [`agent/lib/judging/judge.ts`](https://github.com/frostney/clean-code-review/blob/HEAD/agent/lib/judging/judge.ts), read by a model 2026-12-05</sub>

- **[CodeOtter](https://github.com/dharmeshgurnani/CodeOtter)** — Self-hosted AI code review that scores every pull request: when a System One model is set up it owns the six 0-100 scores and the nine yes/no merge gates, and a language model writes the review text. Jev is the default System One provider when TYPESAFE_API_KEY is set. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · dharmeshgurnani · `TS` · call site [`core/models.ts`](https://github.com/dharmeshgurnani/CodeOtter/blob/HEAD/core/models.ts), read by a model 2026-12-11</sub>

- **[dbt_decisions](https://github.com/dbt-labs/dbt-decisions)** — dbt package from dbt Labs that puts Jev-class decision models inside SQL: macros ask a yes/no, choice or ordered-scale question about a column, such as whether a support ticket's customer is likely to churn or which kind of problem it is, and return the probability, choice or level. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10+ · dbt-labs · `Py` · `noul` · `choice` · `score` · call site [`functions/snowflake/decisions_ask_json.py`](https://github.com/dbt-labs/dbt-decisions/blob/HEAD/functions/snowflake/decisions_ask_json.py), read by a model 2026-11-28</sub>

- **[ErisLint](https://github.com/Eriskii/ErisLint)** — Rust linter for code-quality rules you write in JSON: it asks Jev whether a function is needlessly complicated, a name is misleading or a comment adds anything, and maps the answers to warnings or errors by your thresholds. CLI with an optional VS Code extension. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Eriskii · `Rs` · `choice` · call site [`src/jev.rs`](https://github.com/Eriskii/ErisLint/blob/HEAD/src/jev.rs), read by a model 2026-12-18</sub>

- **[Evaluating and Benchmarking the System One Model Jev](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking)** — Code for an arXiv paper that runs Jev zero-shot on 37 public datasets as choices, nouls and scores, against two open-weight LLMs scored on the same requests, plus a sequential track where Jev picks one action per step in five environments such as ALFWorld, TextWorld and FrozenLake. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · AppliedMachineLearning-Lab · `Py` · `choice` · `noul` · `score` · call site [`jev_benchmarking/runner.py`](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking/blob/HEAD/jev_benchmarking/runner.py), read by a model 2026-11-10</sub>

- **[ha-jev](https://github.com/AboveColin/HA-Jev)** — A Home Assistant integration: typed answers about the house as sensors, noul, choice and score actions for automations, and a conversation agent.
  <sub>`Integration` · ★10+ · abovecolin · `Py` · `noul` · `choice` · `score` · call site [`custom_components/jev/services.py`](https://github.com/AboveColin/HA-Jev/blob/HEAD/custom_components/jev/services.py), read 2026-09-30 · ⚠ `AI-written` `self-submitted`</sub>

- **[HelpMe JEV](https://github.com/GuSheng107/helpme-jev)** — Self-hosted helper for tricky conversations and everyday decisions: Jev analyzes a chat's intent, risk, emotion and needs, answers your own yes/no, choice and score questions, and ranks candidate replies that an LLM drafts. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · GuSheng107 · `Py` · `noul` · `choice` · `score` · call site [`app/clients/jev_client.py`](https://github.com/GuSheng107/helpme-jev/blob/HEAD/app/clients/jev_client.py), read by a model 2026-12-18</sub>

- **[hookmeter-jev](https://github.com/ehui1226/hookmeter-jev)** — ⚡ Millisecond-level Viral Hook Telemetry & Co-pilot for Social Media (Chrome Extension + JEV System 1) <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · ehui1226 · `Py` · call site [`jev_mcp_server.py`](https://github.com/ehui1226/hookmeter-jev/blob/HEAD/jev_mcp_server.py), read 2026-09-24 · ⚠ `one commit`</sub>

- **[IntelliPrompter](https://github.com/finetuningsingh/intelliprompter)** — Teleprompter of talking points rather than a script: while you speak in your own words and any order, Jev scores how fully the latest speech covers each open point, and the page ticks a point off once its score is high enough, so nothing on a long list is forgotten. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · finetuningsingh · `JS` · `score` · call site [`prompter.js`](https://github.com/finetuningsingh/intelliprompter/blob/HEAD/prompter.js), read by a model 2026-11-28</sub>

- **[Jev Chat Jarvis (iOS keyboard)](https://github.com/jev-chat/jev-chat-jarvis-ios)** — iOS keyboard version of Jev Chat Jarvis: copy a message in any chat app and the custom keyboard shows Jev's read of its intent (a `choice`) and risk (a `score`), plus drafted replies that Jev ranks with another `choice`; one tap inserts a reply. An optional extension reads the screen by local OCR. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · jev-chat · `Swift` · `choice` · `score` · call site [`Shared/JevJudge.swift`](https://github.com/jev-chat/jev-chat-jarvis-ios/blob/HEAD/Shared/JevJudge.swift), read by a model 2026-10-30 · ⚠ `3rd-party key`</sub>

- **[Jev Highlight Cutter](https://github.com/gnipbao/jev-highlight-cutter)** — Agent skill and Python CLI that cuts long interviews, podcasts and streams into a highlight reel of a target length: Jev scores each transcript window on information value, hook, completeness, emotion and taste fit, plus yes/no gates, and FFmpeg cuts the chosen clips locally. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · gnipbao · `Py` · `score` · `noul` · call site [`scripts/jev.py`](https://github.com/gnipbao/jev-highlight-cutter/blob/HEAD/scripts/jev.py), read by a model 2026-11-02 · ⚠ `one commit`</sub>

- **[jev playground (deepdave98)](https://github.com/deepdave98/jev-playground)** — Weekly go-to-market experiments with Jev, each tested against Claude: lead triage and routing, deal risk, reply triage, MEDDPICC fields from call summaries, duplicate accounts and closed-lost reactivation, plus an MCP server. A shared client subtracts a measured score bias of 0.30 before rounding. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · deepdave98 · `Py` · `noul` · `choice` · `score` · call site [`common/jev.py`](https://github.com/deepdave98/jev-playground/blob/HEAD/common/jev.py), read by a model 2026-10-31 · ⚠ `no licence`</sub>

- **[JEV Trading Command Center](https://github.com/mars-tw/jev-trading-command-center)** — Paper-trading research app with a 3D command center. For a USDT futures symbol it asks Jev the direction for the next 1 to 4 bars (long, short or no trade), a `score` for entry quality and three `noul`s (valid setup, trap risk, acceptable risk); code gates every simulated entry on the answers. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · mars-tw · `Py` · `choice` · `score` · `noul` · call site [`scanner/jev_client.py`](https://github.com/mars-tw/jev-trading-command-center/blob/HEAD/scanner/jev_client.py), read by a model 2026-10-28</sub>

- **[jev-blindspot](https://github.com/jsk4581/jev-blindspot)** — A side-panel assistant that finds the blind spots in your prompts. For Claude Code and Codex CLI. <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · ★10+ · jsk4581 · `TS` · call site [`scripts/gate-tune.mjs`](https://github.com/jsk4581/jev-blindspot/blob/HEAD/scripts/gate-tune.mjs), read 2026-09-24</sub>

- **[jev-calibrate](https://github.com/smkrv/jev-calibrate)** — Calibrate Jev questions against your own labels: tune criteria on labelled examples, confirm on a held-out set, get a verdict per question. Unofficial. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · smkrv · `TS` · call site [`src/client.ts`](https://github.com/smkrv/jev-calibrate/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[jev-chat-windows-deepseek-jev](https://github.com/Aimark-dai/jev-chat-windows-deepseek-jev)** — Windows 微信回复助手：DeepSeek 官方生成话术，TypeSafe JEV 官方判断排序，支持可取消的 3 秒自动发送。
  <sub>`Project` · ★10+ · aimark-dai · `Py` · call site [`core/typesafe_client.py`](https://github.com/Aimark-dai/jev-chat-windows-deepseek-jev/blob/HEAD/core/typesafe_client.py), read 2026-09-22 · ⚠ `archived`</sub>

- **[jev-code](https://github.com/FrancoisChastel/jev-code)** — Jev, TypeSafe's System One classifier, as a tool inside Claude Code, Codex, Pi, and OpenCode: typed classify, check, score, rank, and ask, plus one-command setup. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · francoischastel · `TS` · call site [`integrations/opencode/jev.ts`](https://github.com/FrancoisChastel/jev-code/blob/HEAD/integrations/opencode/jev.ts), read 2026-09-22</sub>

- **[jev-datafusion](https://github.com/parable-work/jev-datafusion)** — Rust crate that registers Jev as SQL functions in Apache DataFusion: noul, choice, score and a multi-question ask run per row, so one query can score every ticket or route a year of email at warehouse scale. Works with TypeSafe, OpenRouter or any /v1/systemone endpoint. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10+ · parable-work · `Rs` · `noul` · `choice` · `score` · call site [`src/provider.rs`](https://github.com/parable-work/jev-datafusion/blob/HEAD/src/provider.rs), read by a model 2026-11-03</sub>

- **[jev-dataops](https://github.com/RenaGao/jev-dataops)** — An open-source JEV-powered workbench for streaming data selection, quality evaluation, automatic LoRA training and held-out model evaluation. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · renagao · `Py` · call site [`jev_dataops/jev.py`](https://github.com/RenaGao/jev-dataops/blob/HEAD/jev_dataops/jev.py), read 2026-09-24</sub>

- **[jev-feels](https://github.com/Qew7/jev-feels)** — Semantic decisions as ordinary Ruby — feels?, decide, score, Rails validations and pattern matching powered by Jev
  <sub>`Project` · ★10+ · qew7 · `Rb` · call site [`lib/jev/client.rb`](https://github.com/Qew7/jev-feels/blob/HEAD/lib/jev/client.rb), read 2026-09-22</sub>

- **[jev-local](https://github.com/us/jev-local)** — Local Jev-compatible evaluation server: POST /v1/systemone with typed noul/choice/score, open weights, no waitlist <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · us · `Py` · cited file [`src/jevlocal/app.py`](https://github.com/us/jev-local/blob/HEAD/src/jevlocal/app.py), read 2026-09-22 · ⚠ `not Jev itself` `no licence`</sub>

- **[jev-mcp](https://github.com/blakestone-x/jev-mcp)** — An MCP server exposing classify, score, check, match and screen to any agent.
  <sub>`Plugin` · ★10+ · blakestone-x · `Py` · call site [`jev_mcp/client.py`](https://github.com/blakestone-x/jev-mcp/blob/HEAD/jev_mcp/client.py), read 2026-09-22</sub>

- **[Jev-Moderation-Bot](https://github.com/brainstormity/S1-Discord-Moderator)** — A Discord moderation bot: a Choice tiers each message while a Noul carries ban urgency, and an admin pardon is fed back as a safe precedent in later requests.
  <sub>`Project` · ★10+ · brainstormity · `Py` · `choice` · `noul` · call site [`typesafe/__init__.py`](https://github.com/brainstormity/S1-Discord-Moderator/blob/HEAD/typesafe/__init__.py), read 2026-09-22</sub>

- **[JEV-Paper-Radar](https://github.com/Eliot5566/paper-radar)** — Let Jev read every new arXiv paper each morning and surface the few you should read. Plain-English interests, calibrated probabilities, ~$0.06/day, fork and go. <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · eliot5566 · `Py` · call site [`paper_radar/backends/__init__.py`](https://github.com/Eliot5566/paper-radar/blob/HEAD/paper_radar/backends/__init__.py), read 2026-09-24</sub>

- **[jev-remix-cutter](https://github.com/gnipbao/jev-remix-cutter)** — Agent skill and Python CLI that cuts a licensed remix from video: shot detection, beat or narration slots, Jev judging how well each shot fits each slot, constrained casting, local rendering and a review page, with originality and footage-licence reports. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · gnipbao · `Py` · call site [`_vendor/jevkit/jev.py`](https://github.com/gnipbao/jev-remix-cutter/blob/HEAD/_vendor/jevkit/jev.py), read by a model 2026-11-02 · ⚠ `one commit`</sub>

- **[jev-rs](https://github.com/yijunyu/jev-rs)** — System One judgments (noul/choice/score) from any LLM in one prefill — a Rust, Jev-compatible /v1/systemone engine <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · yijunyu · `Rs` · call site [`src/backend/typesafe.rs`](https://github.com/yijunyu/jev-rs/blob/HEAD/src/backend/typesafe.rs), read 2026-09-22</sub>

- **[jev-test-filter](https://github.com/mizchi/jev-test-filter)** — Score every test against a git diff with Jev, and emit the filter arguments vitest, node:test, Playwright, cargo test and go test already understand <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · mizchi · `TS` · call site [`src/jev.ts`](https://github.com/mizchi/jev-test-filter/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[jev-trader](https://github.com/buberlo/jev-trader)** — Paper-trading market-making system that asks Jev six judgments in one call per 300 ms block: market regime and direction (choice), whether flow is toxic and liquidity thin (yes/no), how good quoting conditions are and how urgent cutting inventory is (score). Code applies policy and risk vetoes. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · buberlo · `Py` · `choice` · `noul` · `score` · call site [`src/jev_trader/judgment/client.py`](https://github.com/buberlo/jev-trader/blob/HEAD/src/jev_trader/judgment/client.py), read by a model 2026-10-31 · ⚠ `one commit`</sub>

- **[jev-trades](https://github.com/zadescoxp/Jev-Trades)** — Trading bot with the all new TypeSafe AI's first system one model named as Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · zadescoxp · `Py` · call site [`pipeline/paper_trader.py`](https://github.com/zadescoxp/Jev-Trades/blob/HEAD/pipeline/paper_trader.py), read 2026-09-22</sub>

- **[jev-yaba-wechat](https://github.com/wuxie888/jev-yaba-wechat)** — A macOS floating assistant for replying in WeChat: it reads a message's intent and communication risk, GPT drafts several replies, Jev rates the candidates, and one click fills the chosen one in. You still decide what to send.
  <sub>`Project` · ★10+ · wuxie888 · `Py` · call site [`src/judge_jev.py`](https://github.com/wuxie888/jev-yaba-wechat/blob/HEAD/src/judge_jev.py), read 2026-09-24</sub>

- **[jevalyn](https://github.com/Ray-Hughes/jevalyn)** — The decision layer for your Rails app. A Rails-native wrapper around TypeSafe's Jev System One API: typed, calibrated decisions in your control flow. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · ray-hughes · `Rb` · call site [`lib/jevalyn/configuration.rb`](https://github.com/Ray-Hughes/jevalyn/blob/HEAD/lib/jevalyn/configuration.rb), read 2026-09-22</sub>

- **[jevclip](https://github.com/cclank/jevclip)** — Cuts video from its subtitles: Jev reads each ~20-second segment and answers five questions (which of eight kinds of talk it is, information density 0–3, unfounded claims, whether it stands alone, whether it fits your focus); code keeps, ranks and cuts a 3-minute highlight and a trimmed full cut. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · cclank · `Py` · `choice` · `score` · `noul` · call site [`jevclip/jev.py`](https://github.com/cclank/jevclip/blob/HEAD/jevclip/jev.py), read by a model 2026-10-31</sub>

- **[jevcut](https://github.com/VBS2004/jevcut)** — Turns a long video into ranked short clips: code lists every place a clip could start or end, and Jev only judges the clip each candidate edge would make, with nouls on whether it starts or ends mid-thought, stands alone or is an ad, choices among candidates and scores for how it holds attention. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · VBS2004 · `Py` · `noul` · `choice` · `score` · call site [`src/jevcut/backends.py`](https://github.com/VBS2004/jevcut/blob/HEAD/src/jevcut/backends.py), read by a model 2026-11-09</sub>

- **[Jevflake](https://github.com/KranzL/Jevflake)** — dbt package (with a Terraform module) that lets Snowflake ask Jev about table rows: it sets up external access to api.typesafe.ai and creates SQL functions jev_noul, jev_choice, jev_score and jev_ask, plus dbt macros and tests so answers are stored once, reused and checked. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10+ · KranzL · `Py` · `noul` · `choice` · `score` · call site [`macros/setup/handler.sql`](https://github.com/KranzL/Jevflake/blob/HEAD/macros/setup/handler.sql), read by a model 2026-11-02</sub>

- **[jevflow](https://github.com/Mawfyy/jevflow)** — Probabilistic AI decisions as composable backend primitives — typed judgments (noul/score/choice), deterministic thresholds, and explainable workflows. Powered by TypeSafe's Jev, provider-agnostic. <sub>(upstream description)</sub>
  <sub>`Integration` · ★10+ · mawfyy · `TS` · call site [`packages/provider-jev/src/index.ts`](https://github.com/Mawfyy/jevflow/blob/HEAD/packages/provider-jev/src/index.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jevframe](https://github.com/ktaletsk/jevframe)** — Semantic AI for pandas and Polars: classify text, analyze sentiment, and score DataFrame rows with natural-language questions and full probabilities using TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · ktaletsk · `Py` · call site [`src/jevframe/_engine.py`](https://github.com/ktaletsk/jevframe/blob/HEAD/src/jevframe/_engine.py), read 2026-09-22</sub>

- **[jevgpt](https://github.com/Bewinxed/jevgpt)** — A chatbot built on a model that cannot generate text (TypeSafe AI's Jev, driven autoregressively) <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · bewinxed · `TS` · call site [`src/jevgpt/sampler.py`](https://github.com/Bewinxed/jevgpt/blob/HEAD/src/jevgpt/sampler.py), read 2026-09-22</sub>

- **[jevlint](https://github.com/iamtoomas/JevLint)** — Configurable semantic linting powered by Jev, with file-level NOUL judgments and a magic-strings plugin. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · huntedman · `TS` · call site [`src/jev-client.ts`](https://github.com/iamtoomas/JevLint/blob/HEAD/src/jev-client.ts), read 2026-09-22</sub>

- **[jevlogs](https://github.com/reachjalil/jevlogs)** — Open-source Jev log triage for OpenTelemetry. Score the signal before expensive LLM analysis. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · reachjalil · `JS` · call site [`benchmarks/pager/run-jev-v2.mjs`](https://github.com/reachjalil/jevlogs/blob/HEAD/benchmarks/pager/run-jev-v2.mjs), read 2026-09-22</sub>

- **[jevmory](https://github.com/romiluz13/jevmory)** — Local memory for coding agents: hooks store what sessions actually said as verbatim quotes, and jevmory audit asks Jev, for each line of a MEMORY.md, whether stored evidence supports or contradicts it, marking it keep, stale, wrong or unsupported. Python standard library, SQLite; grading is opt-in. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · romiluz13 · `Py` · call site [`jevmory/cli.py`](https://github.com/romiluz13/jevmory/blob/HEAD/jevmory/cli.py), read 2026-09-22</sub>

- **[jevocks](https://github.com/unicodeveloper/jevocks)** — Everyday Stocks Status with Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · unicodeveloper · `TS` · call site [`src/lib/classify.ts`](https://github.com/unicodeveloper/jevocks/blob/HEAD/src/lib/classify.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[JevScout](https://github.com/hqman/JevScout)** — A coding-agent skill that hunts jobs on real company sites: Chrome sees and acts, Jev scores every link and posting, and the host LLM never picks what to click.
  <sub>`Plugin` · ★10+ · hqman · `Py` · call site [`jev_job_hunter/jev.py`](https://github.com/hqman/JevScout/blob/HEAD/jev_job_hunter/jev.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jevseo](https://github.com/epergaboni/jevseo)** — Typed SEO, AEO and GEO judgments powered by Jev, a System One decision model. Code owns the rules, the model owns the meaning. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · epergaboni · `TS` · call site [`src/lib/typesafe/client.ts`](https://github.com/epergaboni/jevseo/blob/HEAD/src/lib/typesafe/client.ts), read 2026-09-22</sub>

- **[jevtown](https://github.com/gaborishka/jevtown)** — Jevtown: a social network where people write and 10,000 AI personas react <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · gaborishka · `JS` · call site [`public/shared/jev.js`](https://github.com/gaborishka/jevtown/blob/HEAD/public/shared/jev.js), read 2026-09-22</sub>

- **[jsort](https://github.com/keltokhy/jsort)** — sort by meaning: order lines along a plain-English dimension, from pairwise comparisons judged by TypeSafe's Jev model <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · keltokhy · `Py` · call site [`bench/local_models.py`](https://github.com/keltokhy/jsort/blob/HEAD/bench/local_models.py), read 2026-09-24</sub>

- **[local-jev](https://github.com/amithgc/local-jev)** — A local, offline System One server compatible with TypeSafe's Jev API. It answers typed yes/no, category and score questions with small open models. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · amithgc · `Py` · call site [`src/local_jev/ui/app.js`](https://github.com/amithgc/local-jev/blob/HEAD/src/local_jev/ui/app.js), read 2026-09-22</sub>

- **[MetaCog](https://github.com/ItIsCuthNotCup/MetaCog)** — Inference-time metacognition: a small, fast judge scores a bigger model's answers and steers its reasoning; Jev is one of the judges it can use.
  <sub>`Project` · ★10+ · itiscuthnotcup · `Py` · call site [`examples/jev_best_of_n.py`](https://github.com/ItIsCuthNotCup/MetaCog/blob/HEAD/examples/jev_best_of_n.py), read 2026-09-24</sub>

- **[Netizen](https://github.com/seheta/netizen)** — Simulates how Indonesian netizens react to a post before it goes live. In one request Jev answers, per persona such as ojol drivers or buzzers, whether they stop scrolling, what they do, where they stand and what their comment does, plus whether the post is sensitive and how far it spreads. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · seheta · `Py` · `noul` · `choice` · `score` · call site [`spike/spike.py`](https://github.com/seheta/netizen/blob/HEAD/spike/spike.py), read by a model 2026-11-12</sub>

- **[omp-jev-compaction](https://github.com/jerryfane/omp-jev-compaction)** — Verbatim Jev-scored context reduction for omp, over TypeSafe or OpenRouter <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · jerryfane · `TS` · call site [`src/vendor/fast-jev/request.ts`](https://github.com/jerryfane/omp-jev-compaction/blob/HEAD/src/vendor/fast-jev/request.ts), read 2026-09-22</sub>

- **[plugins](https://github.com/cline/plugins)** — Official curated plugins for Cline CLI and extensions <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · cline · `TS` · call site [`plugins/jev-browser/src/jev-model.ts`](https://github.com/cline/plugins/blob/HEAD/plugins/jev-browser/src/jev-model.ts), read 2026-09-22</sub>

- **[poorjev](https://github.com/rupeshpoojary9/poorjev)** — Open-source, local Jev alternative: a System One decision layer with provably calibrated confidence (ECE 0.170→0.071). Typed decisions, runs offline, no API key, no waitlist. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · rupeshpoojary9 · `Py` · cited file [`crossbench/jev_client.py`](https://github.com/rupeshpoojary9/poorjev/blob/HEAD/crossbench/jev_client.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[prompt2jev](https://github.com/sumleo/prompt2jev)** — Agent skill and CLI that turn natural language, an LLM prompt, or the code that runs one into a TypeSafe Jev decision: typed state, Choice/Score/Noul questions, and a runnable script <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · sumleo · `Py` · call site [`skills/prompt2jev/scripts/prompt2jev.py`](https://github.com/sumleo/prompt2jev/blob/HEAD/skills/prompt2jev/scripts/prompt2jev.py), read 2026-09-22</sub>

- **[Sales Copilot](https://github.com/felipearian/playbook-sales-copilot)** — Copilot for sales calls: on every utterance it asks Jev about 37 questions in one request and updates the live probability of closing, the stage of the call and the next best play from a 15-move playbook with a suggested line. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · felipenunes07 · `Py` · `noul` · `choice` · `score` · call site [`copilot/jev_client.py`](https://github.com/felipearian/playbook-sales-copilot/blob/HEAD/copilot/jev_client.py), read by a model 2026-12-18 · ⚠ `no licence`</sub>

- **[SemDecide](https://github.com/sharziki/semdecide)** — Jev as a command-line tool: classify, score and filter straight from a shell, for crawlers, CI and data pipelines.
  <sub>`Plugin` · ★10+ · `Py` · `sh` · `choice` · `score` · `noul` · call site [`src/reflex_guard/providers/typesafe.py`](https://github.com/sharziki/semdecide/blob/HEAD/src/reflex_guard/providers/typesafe.py), read 2026-09-22</sub>

- **[Slop Filter](https://github.com/adamnroman/slop-filter)** — Chrome and Firefox extension that hides AI-written posts and comments on X, LinkedIn, Reddit and YouTube: Jev answers 30 narrow yes/no questions about how each text is written, code counts punctuation and stock words, and weights fitted to your own labels combine them into one score. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · adamnroman · `JS` · `noul` · call site [`src/jev-client.js`](https://github.com/adamnroman/slop-filter/blob/HEAD/src/jev-client.js), read by a model 2026-11-01</sub>

- **[slop-grader](https://github.com/lukstei/slop-grader)** — Jev-powered, rule-based grader for text files. Runs every rule against every line in parallel. No skimming, no missed lines. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · lukstei · `TS` · call site [`src/providers/jev.ts`](https://github.com/lukstei/slop-grader/blob/HEAD/src/providers/jev.ts), read 2026-09-22</sub>

- **[smartmoney-cub](https://github.com/myc0576/SmartMoney-Cub)** — Read-only trading journal and review harness: Jev typed judgments, agent integration, and a reproducible finance benchmark. No orders, no advice. <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · myc0576 · `Py` · call site [`src/smartmoney_cub_harness/jev/direct.py`](https://github.com/myc0576/SmartMoney-Cub/blob/HEAD/src/smartmoney_cub_harness/jev/direct.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[snifftest](https://github.com/DanRWilloughby/snifftest)** — A prose linter that sniffs out AI writing tells. Zero dependencies, countable rules plus one judgment model. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · danrwilloughby · `TS` · call site [`src/jev.ts`](https://github.com/DanRWilloughby/snifftest/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[st-jeved](https://github.com/mossyfield/ST-jeved)** — SillyTavern extension that measures each reply and instructs the narrator only when a rule matches. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · mossyfield · `JS` · call site [`src/classifier.js`](https://github.com/mossyfield/ST-jeved/blob/HEAD/src/classifier.js), read 2026-09-22</sub>

- **[toolgate](https://github.com/RiskAverseTech/toolgate)** — Open auto mode for AI agents — a calibrated tool-call firewall powered by TypeSafe Jev. Ships as a Claude Code hook <sub>(earlier upstream description)</sub>
  <sub>`Plugin` · ★10+ · riskaversetech · `TS` · call site [`src/backends/typesafe.ts`](https://github.com/RiskAverseTech/toolgate/blob/HEAD/src/backends/typesafe.ts), read 2026-09-22</sub>

- **[typed-decision-bert](https://github.com/hawkymisc/typed-decision-bert)** — Unofficial PoC: a BERT-style encoder decision engine behind a typed-decision (noul / choice / score) HTTP API. Not affiliated with TypeSafe. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · hawkymisc · `Py` · call site [`src/jevbert/api/routes.py`](https://github.com/hawkymisc/typed-decision-bert/blob/HEAD/src/jevbert/api/routes.py), read 2026-09-22</sub>

- **[typesafe-jev](https://github.com/gtaras7/typesafe-jev)** — Screen a folder of CVs with the TypeSafe Jev decision model: typed judgments, an editable policy, free re-scoring. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · gtaras7 · `TS` · call site [`cv-screen/src/cli.ts`](https://github.com/gtaras7/typesafe-jev/blob/HEAD/cv-screen/src/cli.ts), read 2026-09-22</sub>

- **[vibecheck](https://github.com/jlowin/vibecheck)** — Python library that turns System One calls into plain values: check (yes/no), classify (one option), label (every option that applies) and score, with thresholds, an unsure answer and batching of several questions about the same data. Works against TypeSafe or any compatible server. <sub>(written by a model)</sub>
  <sub>`SDK` · ★10+ · jlowin · `Py` · `noul` · call site [`src/vibecheck/backends.py`](https://github.com/jlowin/vibecheck/blob/HEAD/src/vibecheck/backends.py), read by a model 2026-10-24 · ⚠ `no licence`</sub>

- **[Working-Memory-Jev](https://github.com/AustinAWay/Working-Memory-Jev)** — Passage: helps educators see where instructional text may ask a learner to hold too many ideas at once, using the real Jev API to trace active groups and changes in demand.
  <sub>`Project` · ★10+ · austinaway · `Py` · call site [`backend/jev.py`](https://github.com/AustinAWay/Working-Memory-Jev/blob/HEAD/backend/jev.py), read 2026-09-24</sub>

- **[x-filter](https://github.com/dfolloni82/x-filter)** — Chrome extension that cleans up your X timeline: you write what you want to see and what you don't, Jev answers yes/no questions about each post against those rules, and posts that fail collapse into one discreet line you can click to open. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · dfolloni82 · `JS` · `noul` · call site [`src/background.js`](https://github.com/dfolloni82/x-filter/blob/HEAD/src/background.js), read by a model 2026-12-25</sub>

- **[x-scanner](https://github.com/oso95/x-scanner)** — Chrome extension that labels every post you scroll past on X with typed Jev judgments and a live cost counter <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · oso95 · `TS` · call site [`src/shared/jev.ts`](https://github.com/oso95/x-scanner/blob/HEAD/src/shared/jev.ts), read 2026-09-22</sub>

- **[xscout](https://github.com/ethan-ab/xscout-jev)** — Watches X for the updates that matter to one profile: Jev classifies each post's topic and speaker, checks exclusions, scores significance and relevance and picks the actions that apply, then deterministic rules add momentum and send big, trending or notable alerts to Slack with a drafting prompt. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · ethan-ab · `TS` · `choice` · `noul` · `score` · call site [`src/jev.ts`](https://github.com/ethan-ab/xscout-jev/blob/HEAD/src/jev.ts), read by a model 2026-11-04 · ⚠ `3rd-party key`</sub>

- **[yoshi](https://github.com/compozy/yoshi)** — Context-pruning proxy for Claude Code and Codex: Jev judges which history is still needed, measured not claimed. POC here now, heading soon into https://github.com/compozy/compozy <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · compozy · `TS` · call site [`benchmarks/jev-calibrate.ts`](https://github.com/compozy/yoshi/blob/HEAD/benchmarks/jev-calibrate.ts), read 2026-09-22</sub>

- **[弦外之音 JevGuide](https://github.com/nisaka520/jevguide)** — Android accessibility app that reads a WeChat chat on screen and asks Jev eight questions in one request: the other person's intent, emotion and urgency, whether a reply is needed or risky, what to do, which reply style fits, and a relationship-progress score. A chat model drafts three replies. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · nisaka520 · `Kt` · `choice` · `score` · `noul` · call site [`app/src/main/java/io/github/nisaka520/jevguide/Prompt.kt`](https://github.com/nisaka520/jevguide/blob/HEAD/app/src/main/java/io/github/nisaka520/jevguide/Prompt.kt), read by a model 2026-10-31 · ⚠ `3rd-party key`</sub>

- **[A deep dive into Jev, TypeSafe's System One model](https://flaviocopes.com/jev/)** — The densest independent explainer: code in JS, Python and the AI SDK, all three answer shapes, the advanced patterns, and an honest list of where the model fails.
  <sub>`Tutorial` · Flavio Copes · `JS` · `Py` · `TS` · `choice` · `score` · `noul`</sub>

- **[a0-typesafe-ai](https://github.com/3clyp50/a0-typesafe-ai)** — TypeSafe AI Jev judgments for Agent Zero, with typed tools and probability cards. <sub>(upstream description)</sub>
  <sub>`Project` · 3clyp50 · `Py` · call site [`tools/typesafe_query.py`](https://github.com/3clyp50/a0-typesafe-ai/blob/HEAD/tools/typesafe_query.py), read 2026-09-22</sub>

- **[Abstract Sift](https://github.com/ValiusSciences/abstract-sift)** — Local CLI that screens conference abstracts against a research-interest text: Jev, OpenAI's decisions API or both answer one yes/no question per abstract and criterion, concurrently and resumably, with cost accounting, exports and agreement metrics when both run. <sub>(written by a model)</sub>
  <sub>`Project` · ValiusSciences · `Py` · `noul` · call site [`src/abstract_sift/core.py`](https://github.com/ValiusSciences/abstract-sift/blob/HEAD/src/abstract_sift/core.py), read by a model 2026-12-01</sub>

- **[ai-provider-for-jev](https://github.com/soderlind/ai-provider-for-jev)** — Connect WordPress to TypeSafe's Jev System One model for structured decisions (choice, score, noul). <sub>(upstream description)</sub>
  <sub>`Integration` · soderlind · `PHP` · call site [`src/js/client.js`](https://github.com/soderlind/ai-provider-for-jev/blob/HEAD/src/js/client.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[anofox-decide](https://github.com/DataZooDE/anofox-decide)** — DuckDB extension that asks decision models from SQL: noul, choice and score functions run over table rows concurrently, and decide_answers sends several questions about one text in a single request. Jev on TypeSafe is one of its remote providers. <sub>(written by a model)</sub>
  <sub>`Plugin` · DataZooDE · `C++` · `noul` · `choice` · `score` · call site [`src/decide_remote.cpp`](https://github.com/DataZooDE/anofox-decide/blob/HEAD/src/decide_remote.cpp), read by a model 2026-11-17</sub>

- **[Antibait](https://github.com/mormonnegro/antibait)** — Chrome and Brave extension that hides ragebait and clickbait on X, Reddit, YouTube and other sites: Jev answers four to six yes/no questions about each post's tone plus a topic choice, and a small personal filter on local embeddings learns from what you mark. <sub>(written by a model)</sub>
  <sub>`Project` · mormonnegro · `JS` · `noul` · `choice` · call site [`src/lib/jev.js`](https://github.com/mormonnegro/antibait/blob/HEAD/src/lib/jev.js), read by a model 2026-12-25 · ⚠ `no licence`</sub>

- **[Apartment Hunter](https://github.com/itsmartinwho/apartment-hunter)** — Apartment search across StreetEasy and Zillow that ranks listings for the user: Jev scores photo qualities such as views, light, windows, renovation and space, and answers yes/no checks, feeding a ranking the user tunes with sliders. <sub>(written by a model)</sub>
  <sub>`Project` · itsmartinwho · `Py` · `score` · `noul` · call site [`apartment_hunter/jev.py`](https://github.com/itsmartinwho/apartment-hunter/blob/HEAD/apartment_hunter/jev.py), read by a model 2027-01-01</sub>

- **[arxiv-jev-digest](https://github.com/monkeypox966/arxiv-jev-digest)** — Daily arXiv digest that asks Jev one noul per configured interest and one per exclusion about each new paper, keeps the papers that clear the thresholds and then has another model summarise them. It runs on a schedule in GitHub Actions. <sub>(written by a model)</sub>
  <sub>`Project` · monkeypox966 · `Py` · `noul` · call site [`src/arxiv_digest/clients.py`](https://github.com/monkeypox966/arxiv-jev-digest/blob/HEAD/src/arxiv_digest/clients.py), read by a model 2026-11-22</sub>

- **[ask-jev-ai](https://github.com/waynesutton/ask-jev-ai)** — A public wall where anyone asks a question in three to fifteen words and Jev, TypeSafe's judgment model, answers yes, no, or it depends in about 100 milliseconds. Every judged ask lands on the wall in realtime, with a running count toward one million, showing cost. <sub>(upstream description)</sub>
  <sub>`Project` · waynesutton · `JS` · call site [`convex/lib/typesafe.ts`](https://github.com/waynesutton/ask-jev-ai/blob/HEAD/convex/lib/typesafe.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[AskAway Model](https://github.com/KeepGlide/askaway-model)** — Local MCP service that hands the explicit choices of Claude Code, Claude Desktop and Codex to Jev: one choice between approaches the agent has raised, or batches to classify, verify, score or rank, with a confidence bar set by each query's risk, and logs every query and answer. <sub>(written by a model)</sub>
  <sub>`Plugin` · KeepGlide · `TS` · `choice` · `score` · `noul` · call site [`gateway/src/providers.json`](https://github.com/KeepGlide/askaway-model/blob/HEAD/gateway/src/providers.json), read by a model 2026-12-27</sub>

- **[astrbot_plugin_jev](https://github.com/czyczy23/astrbot_plugin_jev)** — Fork of an AstrBot group-chat plugin that asks a System One decision model, before the bot joins a conversation, whether it is worth speaking (noul), how relevant the topic is (score) and how to join in (choice). Jev answers when the provider is OpenRouter. <sub>(written by a model)</sub>
  <sub>`Plugin` · czyczy23 · `Py` · `noul` · `score` · `choice` · call site [`utils/systemone_judge.py`](https://github.com/czyczy23/astrbot_plugin_jev/blob/HEAD/utils/systemone_judge.py), read by a model 2026-11-20</sub>

- **[book-aurora](https://github.com/dani1005/book-aurora)** — Jev reads a whole novel in seconds. Every passage becomes a row of colour. <sub>(upstream description)</sub>
  <sub>`Project` · dani1005 · `TS` · call site [`server/jev.ts`](https://github.com/dani1005/book-aurora/blob/HEAD/server/jev.ts), read 2026-09-24</sub>

- **[buildornot](https://github.com/blakestone-x/buildornot)** — One command that tells you whether to build a side project: it searches GitHub and Hacker News for prior art, asks Jev whether each find does the same job and scores feasibility, pain and reach, then combines them into BUILD, MAYBE or DON'T BUILD with the reasons. <sub>(written by a model)</sub>
  <sub>`Project` · blakestone-x · `Py` · `score` · `noul` · call site [`buildornot.py`](https://github.com/blakestone-x/buildornot/blob/HEAD/buildornot.py), read by a model 2026-12-29</sub>

- **[Call Coach](https://github.com/byrondarlison/call-coach)** — Live checklist for interviews and discovery calls on a Mac. After each transcribed turn Jev chooses which listed question was asked, asks nouls for whether each question is answered and whether an answer is worth a follow-up, and notices when the call is wrapping up. <sub>(written by a model)</sub>
  <sub>`Project` · byrondarlison · `Py` · `Swift` · `noul` · `choice` · call site [`callcoach/jev.py`](https://github.com/byrondarlison/call-coach/blob/HEAD/callcoach/jev.py), read by a model 2026-11-22</sub>

- **[Callpoint](https://github.com/rcmeadow/callpoint)** — Incident decision-support demo where the model judges and code decides: Jev rates every response option against every weighted goal and checks the hard rules, plain code ranks the options, and each new fact re-asks the questions until the call is clear or too close to make. <sub>(written by a model)</sub>
  <sub>`Project` · rcmeadow · `TS` · `score` · `noul` · call site [`src/server/jev.ts`](https://github.com/rcmeadow/callpoint/blob/HEAD/src/server/jev.ts), read by a model 2026-12-08</sub>

- **[clarity-judge](https://github.com/TypeSafeAI/clarity-judge)** — Multi-axis writing quality checker powered by TypeSafe AI's Jev model. Separate named checks, each with its own verdict and confidence. <sub>(upstream description)</sub>
  <sub>`Project` · bunsdev · `TS` · call site [`lib/jevClient.ts`](https://github.com/TypeSafeAI/clarity-judge/blob/HEAD/lib/jevClient.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[claude-jev](https://github.com/buchmark/claude-jev)** — Claude Code plugin that scores review findings, debug hypotheses and design options with TypeSafe's Jev — calibrated probabilities instead of one more opinion. <sub>(upstream description)</sub>
  <sub>`Plugin` · buchmark · `TS` · call site [`src/infrastructure/typesafe-jev.ts`](https://github.com/buchmark/claude-jev/blob/HEAD/src/infrastructure/typesafe-jev.ts), read 2026-09-24</sub>

- **[clear-head](https://github.com/VladyslavHontar/clear-head)** — Claude Code Stop hook that checks an AI assistant's claims against what it actually read this session, using TypeSafe's Jev as the judge <sub>(upstream description)</sub>
  <sub>`Plugin` · vladyslavhontar · `Py` · call site [`stop_verify.py`](https://github.com/VladyslavHontar/clear-head/blob/HEAD/stop_verify.py), read 2026-09-22</sub>

- **[ComfyUI-Jev](https://github.com/hndrr/ComfyUI-Jev)** — ComfyUI custom nodes: Jev Interpret selects among candidates, judges conditions, scores text and picks numbers out of it (choice, noul, score), and Jev Skill Choice picks local SKILL.md skills for a request; the results feed other nodes. <sub>(written by a model)</sub>
  <sub>`Plugin` · hndrr · `Py` · `choice` · `noul` · `score` · call site [`api.py`](https://github.com/hndrr/ComfyUI-Jev/blob/HEAD/api.py), read by a model 2026-11-13</sub>

- **[CourtVision](https://github.com/aiden-guan/courtvision)** — Turns single-camera basketball video into plays, possessions and box scores on a Mac from the pixels alone; optional Jev play context asks the play type (choice), whether a possession summary is clear and a play a highlight (nouls) and how much was at stake (score) to steer the commentary. <sub>(written by a model)</sub>
  <sub>`Project` · aiden-guan · `Py` · `choice` · `noul` · `score` · call site [`courtvision/decision/client.py`](https://github.com/aiden-guan/courtvision/blob/HEAD/courtvision/decision/client.py), read by a model 2026-11-25 · ⚠ `vendor numbers`</sub>

- **[datafusion-jev](https://github.com/hotdata-dev/datafusion-jev)** — Rust crate that adds a prompt_jev function to DataFusion 56 SQL: each text row goes to Jev with a question written in the query and comes back as a probability, a choice from a list, or a score on a scale. The crate handles batching, retries and result types. <sub>(written by a model)</sub>
  <sub>`SDK` · hotdata-dev · `Rs` · call site [`src/udf.rs`](https://github.com/hotdata-dev/datafusion-jev/blob/HEAD/src/udf.rs), read by a model 2026-12-11</sub>

- **[decide-mcp](https://github.com/dakdevs/decide-mcp)** — Configurable decision MCP server with AI SDK, Jev, percentage scores, and bias profile routing <sub>(upstream description)</sub>
  <sub>`SDK` · dakdevs · `TS` · call site [`src/config.ts`](https://github.com/dakdevs/decide-mcp/blob/HEAD/src/config.ts), read 2026-09-22 · ⚠ `one commit`</sub>

- **[DeciFlow](https://github.com/call518/deciflow-ai-decision)** — Web app that turns text logs and conversation records from local, SSH or HDFS sources into typed decisions: each profile asks a choice for the category, a score and a noul about every event, keeps the evidence for human review and can then run a Python action. Jev is the paid engine beside Laya. <sub>(written by a model)</sub>
  <sub>`Project` · call518 · `Py` · `choice` · `score` · `noul` · call site [`deciflow/classifier.py`](https://github.com/call518/deciflow-ai-decision/blob/HEAD/deciflow/classifier.py), read by a model 2026-11-21</sub>

- **[Decision Lab](https://github.com/IslamBaraka90/jev-typesafe-real-financial-use-cases)** — Site with fifty financial demos that put the same typed choices, scores and nouls about ledgers, orders, fraud, wallets, trades and filings to Jev, grade the answers against known data, and backtest Jev's trade decisions on daily candles; recorded answers replay without a key. <sub>(written by a model)</sub>
  <sub>`Project` · IslamBaraka90 · `JS` · `choice` · `noul` · `score` · call site [`src/services/demo-runner.js`](https://github.com/IslamBaraka90/jev-typesafe-real-financial-use-cases/blob/HEAD/src/services/demo-runner.js), read by a model 2026-11-10</sub>

- **[decision-first](https://github.com/harrymunro/decision-first)** — Agent skill for Claude Code, Codex, Cursor and more: when a step is a bounded judgment (classify, triage, rank, route, filter, verify, gate), the agent tries Jev first, via a bundled script sending noul, choice or score questions, before a regex or LLM prompt, and logs each attempt, adopted or not. <sub>(written by a model)</sub>
  <sub>`Plugin` · harrymunro · `Py` · call site [`skills/decision-first/scripts/ask.py`](https://github.com/harrymunro/decision-first/blob/HEAD/skills/decision-first/scripts/ask.py), read 2026-09-22</sub>

- **[deslop](https://github.com/yoichiojima-2/deslop)** — Score web pages for ads, slop, SEO and second-hand content. An agent skill built on TypeSafe Jev: four probabilities per page, no verdict, the caller sets the thresholds. <sub>(upstream description)</sub>
  <sub>`Plugin` · yoichiojima-2 · `Py` · call site [`skills/deslop/jev.py`](https://github.com/yoichiojima-2/deslop/blob/HEAD/skills/deslop/jev.py), read 2026-09-24</sub>

- **[DGUI-HyperMem](https://github.com/ctaxnagomi/dgui-hypermem)** — Self-hosted long-term memory MCP server on Cloudflare Workers. Jev labels each new memory's type (choice), judges whether it is durable (noul) and scores its salience; on recall it reranks vector and full-text candidates with one noul each, and it asks whether a new memory supersedes an old one. <sub>(written by a model)</sub>
  <sub>`Project` · ctaxnagomi · `TS` · `choice` · `noul` · `score` · call site [`src/jev.ts`](https://github.com/ctaxnagomi/dgui-hypermem/blob/HEAD/src/jev.ts), read by a model 2026-11-21</sub>

- **[docfriction](https://github.com/cyruspastelero/docfriction)** — CLI that writes friction logs for documentation pages: it walks a page section by section and asks Jev a fixed set of typed questions about each one, such as missing prerequisites or unclear steps, and reports the findings as leads for a writer. <sub>(written by a model)</sub>
  <sub>`Project` · cyruspastelero · `Py` · `noul` · `choice` · `score` · call site [`src/docfriction/jev.py`](https://github.com/cyruspastelero/docfriction/blob/HEAD/src/docfriction/jev.py), read by a model 2026-12-16</sub>

- **[draftpulse](https://github.com/pbember/draftpulse)** — Experimental: live X draft viral scorer powered by TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · pekth · `TS` · call site [`server/analyze.ts`](https://github.com/pbember/draftpulse/blob/HEAD/server/analyze.ts), read 2026-09-22 · ⚠ `no licence` `archived`</sub>

- **[dsh-jev](https://github.com/noetion/dsh-jev)** — DSH bundle that registers jev_ask for TypeSafe Jev noul, choice, and score answers. <sub>(upstream description)</sub>
  <sub>`Project` · noetion · `TS` · call site [`src/client.ts`](https://github.com/noetion/dsh-jev/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[dsh-jev-decide](https://github.com/nanami-0713/dsh-jev-decide)** — DSH plugin: register TypeSafe Jev (System One decision model) as an agent tool — jev_decide returns calibrated probabilities (noul/choice/score) for routing/triage/guardrail judgments, no text generation. 把 TypeSafe Jev 决策模型注册为 DSH agent 工具 <sub>(upstream description)</sub>
  <sub>`Plugin` · nanami-0713 · `JS` · call site [`lib/index.js`](https://github.com/nanami-0713/dsh-jev-decide/blob/HEAD/lib/index.js), read 2026-09-22</sub>

- **[dsh-jev-prune](https://github.com/yangyu666/dsh-jev-prune)** — Jev-judged context compaction for DeepSeek Harness: semantic tool-result pruning + deterministic receipt compaction <sub>(upstream description)</sub>
  <sub>`Project` · yangyu666 · `JS` · call site [`src/jev.js`](https://github.com/yangyu666/dsh-jev-prune/blob/HEAD/src/jev.js), read 2026-09-22</sub>

- **[dsh-jev-verify](https://github.com/xienda/dsh-jev-verify)** — Jev (TypeSafe System One) decision tools + live verification benchmark for DeepSeek Harness: jev_decision (choice/score/noul) and jev_verify, honest by design. <sub>(earlier upstream description)</sub>
  <sub>`Benchmark` · xienda · `JS` · call site [`lib/index.js`](https://github.com/xienda/dsh-jev-verify/blob/HEAD/lib/index.js), read 2026-09-22</sub>

- **[Elo Jev 4 Investment Ideas](https://github.com/didierrlopes/elo-jev-4-investment-ideas)** — Local round-robin tournament for deciding which investment ideas deserve more research: every idea meets every other on each of your weighted criteria, Jev chooses the stronger of the two on that criterion, and the results become Elo standings with a match matrix you can open. <sub>(written by a model)</sub>
  <sub>`Project` · didierrlopes · `JS` · `choice` · call site [`judge.mjs`](https://github.com/didierrlopes/elo-jev-4-investment-ideas/blob/HEAD/judge.mjs), read by a model 2026-11-29</sub>

- **[fast-resume-scoring](https://github.com/dphbfs/fast-resume-scoring)** — Scores a resume against a job posting in one Jev request: it asks how well the resume's evidence meets each requirement of the posting and turns the answers into a match score with an explanation, as a CLI, an MCP server for coding agents, or in Docker. <sub>(written by a model)</sub>
  <sub>`Project` · dphbfs · `Go` · `choice` · `score` · call site [`internal/adapter/jev/client.go`](https://github.com/dphbfs/fast-resume-scoring/blob/HEAD/internal/adapter/jev/client.go), read by a model 2026-12-27 · ⚠ `vendor numbers`</sub>

- **[FeedGate](https://github.com/zsoxi/feedgate)** — Chrome extension that filters social feed noise: for each post it asks Jev yes/no estimates for unwanted advertising, feed spam, engagement bait, low-signal filler and scam-like content, and hides a post reversibly only past explicit thresholds; a post being promotional is not itself a reason. <sub>(written by a model)</sub>
  <sub>`Project` · zsoxi · `JS` · `noul` · call site [`src/typesafe.js`](https://github.com/zsoxi/feedgate/blob/HEAD/src/typesafe.js), read by a model 2026-12-16</sub>

- **[github-issue-classification-using-jev](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev)** — This repository contains a GitHub issue classifier built on Jev, TypeSafe AI's System One model. It labels every new issue with typed values and calibrated confidence in milliseconds, labelling what it is sure about and escalating what it is not. Three guardrail layers guard every write, and a
  <sub>`Project` · kalyanm45 · `Py` · call site [`src/ghtriage/adapters/typesafe.py`](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev/blob/HEAD/src/ghtriage/adapters/typesafe.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[goFate!](https://github.com/cp-yu/gofate-)** — Fast life-simulation web game in which a person lives from birth to death in about ten minutes: outcomes are settled by rules, probabilities that Jev gives for each event, and dice, while an LLM only writes the text. <sub>(written by a model)</sub>
  <sub>`Project` · cp-yu · `TS` · `choice` · `score` · `noul` · call site [`src/foundation/judge.ts`](https://github.com/cp-yu/gofate-/blob/HEAD/src/foundation/judge.ts), read by a model 2027-01-02</sub>

- **[gpt-vs-jev](https://github.com/TanayPadar/gpt-vs-jev)** — Compare GPT generated language with JEV structured Noul decisions on the same input. <sub>(upstream description)</sub>
  <sub>`Project` · tanaypadar · `TS` · call site [`lib/jev.ts`](https://github.com/TanayPadar/gpt-vs-jev/blob/HEAD/lib/jev.ts), read 2026-09-22 · ⚠ `one commit`</sub>

- **[GraphPaper](https://github.com/AronAxe/GraphPaper)** — Local-first writing studio for nonfiction, fiction and scientific manuscripts that turns sources into a knowledge graph, an angle, an outline and a draft; optional Jev questions guide source selection, graph exploration, edit checks and research triage, shown with their distributions. <sub>(written by a model)</sub>
  <sub>`Project` · AronAxe · `Py` · `noul` · `score` · `choice` · call site [`graphpaper/jev_budget.py`](https://github.com/AronAxe/GraphPaper/blob/HEAD/graphpaper/jev_budget.py), read by a model 2026-11-29</sub>

- **[grokbot-jev-jobs](https://github.com/mcgalleg/grokbot-jev-jobs)** — Job search pipeline that scores public postings against a resume with Jev: a title-only triage, then fourteen questions over the full posting (choices, scores and yes/no blockers) that code combines into one score. Pre-sales roles are ignored; an Apply button hands a posting to a form-filling bot. <sub>(written by a model)</sub>
  <sub>`Project` · mcgalleg · `TS` · `choice` · `score` · `noul` · call site [`lib/jev/model.ts`](https://github.com/mcgalleg/grokbot-jev-jobs/blob/HEAD/lib/jev/model.ts), read by a model 2026-11-22 · ⚠ `no licence`</sub>

- **[heist-one](https://github.com/AbdelStark/heist-one)** — Observable browser stealth game: Jev makes typed guard judgments while deterministic code owns the world. <sub>(upstream description)</sub>
  <sub>`Project` · abdelstark · `TS` · call site [`apps/server/src/jev.ts`](https://github.com/AbdelStark/heist-one/blob/HEAD/apps/server/src/jev.ts), read 2026-09-22</sub>

- **[Heliotrope](https://github.com/StellarieX/Heliotrope)** — Household and EV charging scheduler that compares charging plans on a shared feeder: when configured, Jev classifies each saved household load (how it can be scheduled, what kind it is) and scores how essential each appliance is, and the scheduler uses the answers. <sub>(written by a model)</sub>
  <sub>`Project` · StellarieX · `Py` · `choice` · `score` · call site [`backend/app/services/jev_client.py`](https://github.com/StellarieX/Heliotrope/blob/HEAD/backend/app/services/jev_client.py), read by a model 2026-12-12</sub>

- **[heyreach-jev-bot](https://github.com/matthew004-web/heyreach-jev-bot)** — Outreach helper for HeyReach that asks Jev to score each LinkedIn lead's fit, score first-message variants and the chance of a reply, and choose the best message; it then writes lead lists and DRAFT campaigns back to HeyReach and never sends anything itself. <sub>(written by a model)</sub>
  <sub>`Project` · matthew004-web · `Py` · `score` · `noul` · `choice` · call site [`gtm_bot/jev.py`](https://github.com/matthew004-web/heyreach-jev-bot/blob/HEAD/gtm_bot/jev.py), read by a model 2026-11-14 · ⚠ `no licence` `3rd-party key`</sub>

- **[hush](https://github.com/emreozyoruk/hush)** — Issue triage that stays quiet when it isn't sure. Calibrated labels, spam and duplicate detection — with abstention. <sub>(upstream description)</sub>
  <sub>`Project` · emreozyoruk · `JS` · call site [`src/jev.js`](https://github.com/emreozyoruk/hush/blob/HEAD/src/jev.js), read 2026-09-22</sub>

- **[instruct-jev](https://github.com/ctaxnagomi/instruct-jev)** — INSTRUCT_JEV - TypeSafe AI Jev / System One instruction corpus (choice/noul/score), compiled by DeckerGUI. 119 rows. Mirrored on HuggingFace. <sub>(upstream description)</sub>
  <sub>`Project` · ctaxnagomi · `Py` · call site [`DeckerGUI_JEV-CorpusDGUI/build_instruct_jev.py`](https://github.com/ctaxnagomi/instruct-jev/blob/HEAD/DeckerGUI_JEV-CorpusDGUI/build_instruct_jev.py), read 2026-09-22</sub>

- **[Jeff](https://github.com/saembit/jeff-bot)** — Discord bot in which every feature is a Jev question: /settle picks the better of two answers, /rank scores items on each criterion, forum posts get the fitting tag or none, help channels check whether a message is a question a FAQ entry answers, and tabletop oracle and odds games use nouls. <sub>(written by a model)</sub>
  <sub>`Project` · saembit · `Py` · `choice` · `noul` · `score` · call site [`src/utils/jev.py`](https://github.com/saembit/jeff-bot/blob/HEAD/src/utils/jev.py), read by a model 2026-11-24</sub>

- **[JEV Attack Surface Analysis](https://github.com/franciscocarloserra/jev-attack-surface-analysis)** — Maps a Python or JavaScript backend's attack surface within a dollar budget: Jev decides which directories hold production code, scores how exposed each file is, picks each function's role and then the line where untrusted input reaches a dangerous call, for an agent to validate. <sub>(written by a model)</sub>
  <sub>`Project` · franciscocarloserra · `Py` · `noul` · `score` · `choice` · call site [`attack_surface_scan.py`](https://github.com/franciscocarloserra/jev-attack-surface-analysis/blob/HEAD/attack_surface_scan.py), read by a model 2026-11-30</sub>

- **[Jev Benchmark](https://github.com/yididev/jev-benchmark)** — Benchmark of rubric-based zero-shot classification, chained decision-tree execution and exam grading. Each document goes to Jev as one choice whose criteria are the rubric's folder descriptions, against two Claude models, OpenJev and open-weight decision models on accuracy, calibration and price. <sub>(written by a model)</sub>
  <sub>`Benchmark` · yididev · `Py` · `choice` · call site [`arms/jev.py`](https://github.com/yididev/jev-benchmark/blob/HEAD/arms/jev.py), read by a model 2026-11-18</sub>

- **[Jev Bookmarks](https://github.com/kitepon/jev-bookmarks)** — CLI that keeps a small project-scoped address book: Jev picks a starting page from your Chrome history with a choice question, a browser agent opens it, and Jev judges with a yes/no question whether the page it reached is useful enough to keep. <sub>(written by a model)</sub>
  <sub>`Project` · kitepon · `Py` · `choice` · `noul` · call site [`src/jev_bookmarks/typesafe.py`](https://github.com/kitepon/jev-bookmarks/blob/HEAD/src/jev_bookmarks/typesafe.py), read by a model 2026-12-20</sub>

- **[Jev eSketcher](https://github.com/faizullah9181/jev-esketcher)** — Generative painting instrument: you select part of a line-art sketch and Jev decides, with choice questions, which palette, paint material and treatment it gets, drawing the probabilities on screen before the material flies onto the canvas. <sub>(written by a model)</sub>
  <sub>`Project` · faizullah9181 · `Py` · `choice` · call site [`backend/app/services/jev.py`](https://github.com/faizullah9181/jev-esketcher/blob/HEAD/backend/app/services/jev.py), read by a model 2026-12-07</sub>

- **[Jev Flywheel](https://github.com/AnthusAI/Jev-Flywheel)** — Research demo for scoring text against a rubric: Jev answers a list of plain questions about each item in one request, a small readable model turns the answers into a verdict, and when a person disagrees the loop reweights the answers or proposes a new question to ask. <sub>(written by a model)</sub>
  <sub>`Project` · AnthusAI · `Py` · `noul` · `choice` · `score` · call site [`jev_flywheel/jev.py`](https://github.com/AnthusAI/Jev-Flywheel/blob/HEAD/jev_flywheel/jev.py), read by a model 2026-12-19 · ⚠ `vendor numbers`</sub>

- **[Jev for Google Sheets](https://github.com/Cab14bacc/jev-sheets)** — Google Sheets add-on whose formulas ask Jev about the text in a cell: JEV_IF and JEV_PROB ask a yes/no question, JEV_CHOICE picks one of your categories and JEV_SCORE places the text on your scale, returning UNSURE below a confidence you set. <sub>(written by a model)</sub>
  <sub>`Integration` · Cab14bacc · `TS` · call site [`src/core/protocol.ts`](https://github.com/Cab14bacc/jev-sheets/blob/HEAD/src/core/protocol.ts), read by a model 2026-12-15</sub>

- **[Jev for Marketers](https://github.com/brent-phillips/jev-for-marketers)** — Hands-on guide to Jev for marketing-ops decisions, with a Claude skill and four editable recipes: lead routing, asset tagging, reply triage and an on-message check, run over a CSV by a batch script that asks Jev each recipe's choice, score and yes/no questions per row. <sub>(written by a model)</sub>
  <sub>`Tutorial` · brent-phillips · `Py` · call site [`jev-marketing-decisions/scripts/jev_batch.py`](https://github.com/brent-phillips/jev-for-marketers/blob/HEAD/jev-marketing-decisions/scripts/jev_batch.py), read by a model 2026-12-01</sub>

- **[Jev for QA / SDET demos](https://github.com/gauravkhuraana/jev-qa-demos)** — Demo code for a video on Jev for testers, through Vercel AI Gateway and the AI SDK: it triages failed CI tests by root cause (choice), release impact (score) and whether a retry will pass (noul), and uses nouls to screen an agent's commands and to check that a RAG answer is grounded. <sub>(written by a model)</sub>
  <sub>`Tutorial` · gauravkhuraana · `TS` · `choice` · `score` · `noul` · call site [`src/lib/triage.ts`](https://github.com/gauravkhuraana/jev-qa-demos/blob/HEAD/src/lib/triage.ts), read by a model 2026-11-20 · ⚠ `no licence`</sub>

- **[Jev Humanize Writing](https://github.com/win4r/jev-humanize-writing)** — Agent writing skill plus a Python review tool for light editing of Chinese and English prose: the host agent writes revisions, and Jev diagnoses editorial problems, checks whether a revision lost a caveat or fact, and compares versions for clarity, while code protects key terms. <sub>(written by a model)</sub>
  <sub>`Plugin` · win4r · `Py` · `choice` · `noul` · `score` · call site [`scripts/jev_client.py`](https://github.com/win4r/jev-humanize-writing/blob/HEAD/scripts/jev_client.py), read by a model 2026-12-12</sub>

- **[Jev Mail (KirtanUgreja)](https://github.com/KirtanUgreja/jev-mail)** — Chrome and Brave extension that triages Gmail with one Jev request per email: choices for category and priority and nouls such as important, needs a reply, unsolicited and junk. It applies Jev labels, can archive, and cleans up junk by sender with a preview, Trash only and an undo. <sub>(written by a model)</sub>
  <sub>`Project` · KirtanUgreja · `JS` · `choice` · `noul` · call site [`src/common/jev.js`](https://github.com/KirtanUgreja/jev-mail/blob/HEAD/src/common/jev.js), read by a model 2026-11-23</sub>

- **[Jev Paper Trader](https://github.com/MojoAI-King/jev-paper-trader)** — Paper-trades real Polymarket and Kalshi markets with a fake $100,000: Jev answers five yes/no questions per market (YES, NO, are the rules clear, is the information enough, is it already decided), and a fake bet is placed only if every gate in policy.json passes. <sub>(written by a model)</sub>
  <sub>`Project` · MojoAI-King · `Py` · `noul` · call site [`papertrade/judge.py`](https://github.com/MojoAI-King/jev-paper-trader/blob/HEAD/papertrade/judge.py), read by a model 2026-11-30 · ⚠ `no licence` `vendor numbers`</sub>

- **[Jev Persian Benchmark](https://github.com/armanjr/jev-persian-benchmark)** — Benchmark of Jev against open decision models on 480 authored general Persian questions, 560 literary questions and a classical poetry pilot, asked as choices, nouls and scores with raw responses saved and scored locally; Jev leads on choice and noul accuracy. <sub>(written by a model)</sub>
  <sub>`Benchmark` · armanjr · `Py` · `choice` · `noul` · `score` · call site [`jev_benchmark/runner.py`](https://github.com/armanjr/jev-persian-benchmark/blob/HEAD/jev_benchmark/runner.py), read by a model 2026-11-11 · ⚠ `no licence`</sub>

- **[Jev PR Quality](https://github.com/rawtreedb/jev-pr-quality)** — GitHub Action that reviews each pull request's diff with Jev across 19 software-quality dimensions: per dimension a noul on whether it applies, a score from 1 to 10 and a choice of its worst weakness; it comments on the PR and fails the check below your threshold. <sub>(written by a model)</sub>
  <sub>`Project` · rawtreedb · `JS` · `noul` · `score` · `choice` · call site [`scripts/jev-review/review.mjs`](https://github.com/rawtreedb/jev-pr-quality/blob/HEAD/scripts/jev-review/review.mjs), read by a model 2026-11-10</sub>

- **[Jev Tweet Radar](https://github.com/ddnim/jev-tweet-radar)** — Chrome extension that asks Jev once per post on the X timeline a set of nouls, such as worth engaging against your goal, likely to go viral, spam or AI-written, and shows the probabilities beside the avatar; it can fade posts that match a filter and also scores your own drafts and replies. <sub>(written by a model)</sub>
  <sub>`Project` · ddnim · `JS` · `noul` · call site [`background.js`](https://github.com/ddnim/jev-tweet-radar/blob/HEAD/background.js), read by a model 2026-11-22</sub>

- **[Jev × DimABSA](https://github.com/zhangyiqun018/jev-dimabsa)** — SemEval-2026 Task 3 (DimABSA) system built on Jev alone, without generation or fine-tuning: scores place each aspect's valence and arousal on a 1 to 9 scale, and choices and nouls pull out aspect, opinion and category triplets and quadruplets. <sub>(written by a model)</sub>
  <sub>`Benchmark` · zhangyiqun018 · `Py` · `score` · `choice` · `noul` · call site [`jev/client.py`](https://github.com/zhangyiqun018/jev-dimabsa/blob/HEAD/jev/client.py), read by a model 2026-11-10 · ⚠ `no licence`</sub>

- **[Jev × FHIR Decision Layer](https://github.com/budityw23/fhir_jev)** — Proof-of-concept decision layer for FHIR R4 clinical workflows: Jev scores the quality of Patient and Observation records, routes FHIR Bundles by type and detects Indonesian notifiable diseases, returning typed decisions with probabilities; all data is synthetic. <sub>(written by a model)</sub>
  <sub>`Project` · budityw23 · `Py` · `choice` · `score` · `noul` · call site [`src/jev_fhir/jev_client/client.py`](https://github.com/budityw23/fhir_jev/blob/HEAD/src/jev_fhir/jev_client/client.py), read by a model 2026-12-30</sub>

- **[jev-as-quant](https://github.com/jiayylu/jev-as-quant)** — Typed System-1 decisions (Laya/Jev) as the judgment layer of a quant research stack, with Claude as System 2. Requirements → design → code → experiments. <sub>(upstream description)</sub>
  <sub>`Project` · jiayylu · `Py` · call site [`src/jevquant/engines/jev.py`](https://github.com/jiayylu/jev-as-quant/blob/HEAD/src/jevquant/engines/jev.py), read 2026-09-22</sub>

- **[jev-asks-until-sure](https://github.com/mintannn/jev-asks-until-sure)** — A twenty-questions guesser that keeps asking until Jev's calibrated confidence crosses a threshold — or gives up and says so <sub>(upstream description)</sub>
  <sub>`Project` · mintannn · `TS` · call site [`lib/jev.ts`](https://github.com/mintannn/jev-asks-until-sure/blob/HEAD/lib/jev.ts), read 2026-09-22</sub>

- **[jev-builder-loop](https://github.com/rainbowpuffpuff/jev-builder-loop)** — Grok skill: Jev as a judgment sensor in a builder-agent loop (priors × probabilities → next act) <sub>(upstream description)</sub>
  <sub>`Plugin` · rainbowpuffpuff · `Py` · call site [`scripts/loop.py`](https://github.com/rainbowpuffpuff/jev-builder-loop/blob/HEAD/scripts/loop.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-carryforward](https://github.com/dharun-cohere/jev-carryforward)** — What your last session knew, scored against what this one is doing. MCP server: a per-project ledger written as things happen, recalled per task with TypeSafe's Jev evaluation model via Vercel AI Gateway. <sub>(upstream description)</sub>
  <sub>`Plugin` · dharundp6 · `TS` · call site [`src/gateway.ts`](https://github.com/dharun-cohere/jev-carryforward/blob/HEAD/src/gateway.ts), read 2026-09-22</sub>

- **[jev-certify](https://github.com/nikkoxgonzales/jev-certify)** — Finite-sample guarantees for Jev (TypeSafe's System One). Conformal risk control turns calibrated probabilities into certified routing thresholds; prediction-powered inference audits them. 2,412 decisions on CLINC150 for $0.23 — including the shift and prevalence cases where the guarantee break
  <sub>`Benchmark` · nikkoxgonzales · `Py` · call site [`jev_certify/analysis.py`](https://github.com/nikkoxgonzales/jev-certify/blob/HEAD/jev_certify/analysis.py), read 2026-09-22</sub>

- **[jev-compaction](https://github.com/picaye/jev-compaction)** — Context compaction for Hermes sessions that never summarises: every tool call is scored by TypeSafe's Jev model, stale calls are dropped, everything kept stays verbatim. <sub>(upstream description)</sub>
  <sub>`Project` · picaye · `JS` · call site [`hermes-compact.mjs`](https://github.com/picaye/jev-compaction/blob/HEAD/hermes-compact.mjs), read 2026-09-22</sub>

- **[jev-compare](https://github.com/sixdjango/jev-compare)** — npm package for AI image comparison with Jev: given a candidate and a reference image it returns a 1-10 similarity score, the differing regions as boxes in both images, and each difference's type, element and a fix suggestion in English or Chinese. <sub>(written by a model)</sub>
  <sub>`SDK` · sixdjango · `TS` · `score` · `choice` · `noul` · call site [`src/compare.ts`](https://github.com/sixdjango/jev-compare/blob/HEAD/src/compare.ts), read by a model 2026-12-14</sub>

- **[jev-decision-lab](https://github.com/jlov7/jev-decision-lab)** — A local lab for seeing what TypeSafe's Jev judgment model does on realistic business cases: typed answers, probabilities, policy in code, receipts. <sub>(upstream description)</sub>
  <sub>`Project` · jlov7 · `Py` · call site [`jev_lab/adapters.py`](https://github.com/jlov7/jev-decision-lab/blob/HEAD/jev_lab/adapters.py), read 2026-09-22</sub>

- **[jev-demos](https://github.com/DataGobes/jev-demos)** — Five demos: a Cringe-o-Meter that scores a LinkedIn draft with eight parallel judgments, semsql (jev_noul, jev_choice and jev_score as DuckDB SQL functions), VISUALIZE (Jev picks which chart answers the question), dbt tests written as English sentences, and the same on Databricks. <sub>(written by a model)</sub>
  <sub>`Project` · DataGobes · `Py` · `noul` · `choice` · `score` · call site [`02-semsql/src/semsql/backend.py`](https://github.com/DataGobes/jev-demos/blob/HEAD/02-semsql/src/semsql/backend.py), read by a model 2026-11-14</sub>

- **[jev-dsl](https://github.com/inanna-malick/jev-dsl)** — Agent-first Haskell DSL for TypeSafe's Jev judgment model: typed packets, inferred types, answers under the same labels <sub>(upstream description)</sub>
  <sub>`Project` · inanna-malick · `Hs` · call site [`scripts/curate-fixtures.py`](https://github.com/inanna-malick/jev-dsl/blob/HEAD/scripts/curate-fixtures.py), read 2026-09-22</sub>

- **[jev-enhanced-plugin](https://github.com/JiaWeiXie/decision-enhanced-plugin)** — Agent plugin for Codex, Claude Code and Oh My Pi with seven skills, each an existing skill such as code review or a humanizer plus one typed judgment from Jev. The judgment is advisory: it never approves a change or removes a finding. <sub>(written by a model)</sub>
  <sub>`Plugin` · JiaWeiXie · `JS` · `noul` · `choice` · `score` · call site [`src/jev.mjs`](https://github.com/JiaWeiXie/decision-enhanced-plugin/blob/HEAD/src/jev.mjs), read by a model 2026-12-14</sub>

- **[jev-gates](https://github.com/rashedInt32/jev-gates)** — Six calibrated gates for Claude Code, judged by TypeSafe Jev: rules, scope, intent, done, claims, and commit honesty. Each one escalates, none ever approves. <sub>(upstream description)</sub>
  <sub>`Plugin` · rashedint32 · `JS` · call site [`lib/jev.mjs`](https://github.com/rashedInt32/jev-gates/blob/HEAD/lib/jev.mjs), read 2026-09-22</sub>

- **[jev-hooks](https://github.com/microchipgnu/jev-hooks)** — Compose typed Jev judgments as reactive semantic state in React and backend programs <sub>(upstream description)</sub>
  <sub>`Project` · microchipgnu · `TS` · call site [`src/adapters/typesafe.ts`](https://github.com/microchipgnu/jev-hooks/blob/HEAD/src/adapters/typesafe.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-humanizer](https://github.com/snjrusmn/jev-humanizer)** — Anti-slop skill for AI agents such as Claude Code and Codex: instead of the model hunting for clichés itself, the audit script asks Jev yes/no questions about each passage, such as whether it holds bureaucratese, stock phrases or false emphasis, and the agent rewrites what Jev flags. <sub>(written by a model)</sub>
  <sub>`Plugin` · snjrusmn · `Py` · `noul` · call site [`jev_humanizer/audit.py`](https://github.com/snjrusmn/jev-humanizer/blob/HEAD/jev_humanizer/audit.py), read by a model 2026-12-12</sub>

- **[jev-imdb-benchmark](https://github.com/rahulbansalc6414/jev-imdb-benchmark)** — Runs Jev on 5,000 IMDB movie reviews with three questions in one call: the review's sentiment, whether it contains spoilers and how well it is written, and reports accuracy, calibration, latency and cost. <sub>(written by a model)</sub>
  <sub>`Benchmark` · rahulbansalc6414 · `Py` · `choice` · `noul` · `score` · call site [`jev_analyzer.py`](https://github.com/rahulbansalc6414/jev-imdb-benchmark/blob/HEAD/jev_analyzer.py), read by a model 2026-12-20</sub>

- **[jev-judgment](https://github.com/HyunjunJeon/jev-judgment)** — Agent Skill: send closed coding-agent judgments to TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · hyunjunjeon · `Py` · call site [`skills/jev-judgment/scripts/jev.py`](https://github.com/HyunjunJeon/jev-judgment/blob/HEAD/skills/jev-judgment/scripts/jev.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-llm-router-benchmark](https://github.com/erendikmenn/jev-llm-router-benchmark)** — Benchmark-driven Jev router and judge for cost-aware, reliable LLM coding workflows <sub>(upstream description)</sub>
  <sub>`Benchmark` · erendikmenn · `Py` · call site [`src/jev_router/providers/review.py`](https://github.com/erendikmenn/jev-llm-router-benchmark/blob/HEAD/src/jev_router/providers/review.py), read 2026-09-22</sub>

- **[jev-mcp](https://github.com/codaaiteam/jev-mcp)** — MCP server that gives Claude Code, Codex, Cursor and Pi agents Jev tools: classify (choice), score on a scale the agent defines, check a yes/no (noul), and gate a shell command or file edit before it runs with a risk score, a noul on touching production or data and an allow, confirm or block choice. <sub>(written by a model)</sub>
  <sub>`Plugin` · codaaiteam · `JS` · `choice` · `score` · `noul` · call site [`src/index.js`](https://github.com/codaaiteam/jev-mcp/blob/HEAD/src/index.js), read by a model 2026-11-20</sub>

- **[jev-mcp-server](https://github.com/wangkuangkuang/jev-mcp-server)** — MCP server for Jev (TypeSafe System One): the three official question types — choice, score, noul — plus batch classify. Calibrated probabilities, ~0.5s, <$0.001/call. <sub>(upstream description)</sub>
  <sub>`Plugin` · wangkuangkuang · `Py` · call site [`src/jev_mcp_server/config.py`](https://github.com/wangkuangkuang/jev-mcp-server/blob/HEAD/src/jev_mcp_server/config.py), read 2026-09-22</sub>

- **[jev-mode](https://github.com/ddfeyes/jev-mode)** — I kept watching coding agents burn context on decisions that aren't hard - triage 400 tickets, tag 600 files, route to one of six teams. jev-mode moves those verdicts to a typed-judgment model. I A/B'd it: 78% fewer tokens, 16x less work-attributable input, accuracy 96.1% vs 93.7%. Python, no d
  <sub>`Project` · ddfeyes · `Py` · call site [`src/jev_mode/client.py`](https://github.com/ddfeyes/jev-mode/blob/HEAD/src/jev_mode/client.py), read 2026-09-22</sub>

- **[jev-model-router](https://github.com/lucianfialho/jev-model-router)** — Cost-optimized OpenRouter model router using TypeSafe's Jev, with a live full-catalog scorer instead of a hardcoded model list <sub>(upstream description)</sub>
  <sub>`Project` · lucianfialho · `Py` · call site [`src/model_router/classifier.py`](https://github.com/lucianfialho/jev-model-router/blob/HEAD/src/model_router/classifier.py), read 2026-09-22</sub>

- **[jev-ood-calibration](https://github.com/scienthoon/jev-ood-calibration)** — Independent calibration test of TypeSafe's Jev on a task it cannot have seen: 900 rule-generated support tickets (choice / score / boolean) plus 3 public benchmarks via Vercel AI Gateway. Raw responses, ECE with noise floor, temperature refit, per-type sign of miscalibration. Reproducible for ~
  <sub>`Benchmark` · scienthoon · `Py` · call site [`scripts/jev_eval.mjs`](https://github.com/scienthoon/jev-ood-calibration/blob/HEAD/scripts/jev_eval.mjs), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jev-orderby-bench](https://github.com/yodablocks/jev-orderby-bench)** — Does ORDER BY over a Jev probability put rows in a defensible order? Independent ranking, calibration and invariant measurements of TypeSafe AI's Jev: passes six pre-registered gates on 360 labeled rows, fails four of six on graded product relevance. <sub>(upstream description)</sub>
  <sub>`Benchmark` · yodablocks · `Py` · call site [`harness/client.py`](https://github.com/yodablocks/jev-orderby-bench/blob/HEAD/harness/client.py), read 2026-09-22</sub>

- **[jev-packs](https://github.com/dtduc-git/jev-packs)** — Evidence-gated registry of Jev question packs — curated questions, golden cases and measured evidence for Jev-compatible decision endpoints <sub>(upstream description)</sub>
  <sub>`Project` · dtduc-git · `Py` · call site [`scripts/refresh.py`](https://github.com/dtduc-git/jev-packs/blob/HEAD/scripts/refresh.py), read 2026-09-22</sub>

- **[jev-paper-judge](https://github.com/JacobLinCool/jev-paper-judge)** — Feedback on your paper in seconds. <sub>(upstream description)</sub>
  <sub>`Project` · jacoblincool · `TS` · call site [`scripts/lib/typesafe.mjs`](https://github.com/JacobLinCool/jev-paper-judge/blob/HEAD/scripts/lib/typesafe.mjs), read 2026-09-22</sub>

- **[jev-riffs](https://github.com/hazlema/jev-riffs)** — Music pattern ripper: code turns a MIDI melody into semitone intervals and mines repeating units, then one batched request asks Jev to score each candidate's significance as a motif (a score per candidate). A web UI draws the piano roll and plays each motif. <sub>(written by a model)</sub>
  <sub>`Project` · hazlema · `TS` · `score` · call site [`src/rip.ts`](https://github.com/hazlema/jev-riffs/blob/HEAD/src/rip.ts), read by a model 2026-11-16</sub>

- **[jev-rl](https://github.com/Bring-AI/jev-rl)** — JEV Reinforcement Learning: four classic games trained with JEV-powered rewards, reproducible experiments and checkpoint replays. <sub>(upstream description)</sub>
  <sub>`Project` · bring-ai · `Py` · call site [`src/jev_reward/judges.py`](https://github.com/Bring-AI/jev-rl/blob/HEAD/src/jev_reward/judges.py), read 2026-09-24</sub>

- **[jev-score](https://github.com/a-Fig/jev-score)** — Local-first document evaluation workspaces powered by Jev <sub>(upstream description)</sub>
  <sub>`Project` · a-fig · `JS` · call site [`src/jev.mjs`](https://github.com/a-Fig/jev-score/blob/HEAD/src/jev.mjs), read 2026-09-22</sub>

- **[jev-seo](https://github.com/DeployMates/jev-seo)** — Audits a business website for SEO and AI-answer-engine visibility. A deterministic crawler measures each page, then one request sends Jev a batch of narrow typed questions about it, and the answers are surfaced as probabilities in a dashboard.
  <sub>`Project` · vakandi · `TS` · `choice` · `score` · `noul` · call site [`server/src/jevClient.ts`](https://github.com/DeployMates/jev-seo/blob/HEAD/server/src/jevClient.ts), read 2026-09-30 · ⚠ `code untested` `no licence` `AI-written` `self-submitted`</sub>

- **[jev-shadcn-lint-eval](https://github.com/blas0/jev-shadcn-lint-eval)** — A small second eval for shadcn-ui/lint that uses TypeSafe's Jev to judge the linter's own output. <sub>(upstream description)</sub>
  <sub>`Project` · blas0 · `JS` · call site [`run-rule-cases.mjs`](https://github.com/blas0/jev-shadcn-lint-eval/blob/HEAD/run-rule-cases.mjs), read 2026-09-22</sub>

- **[jev-skill-gate](https://github.com/ShivamPansuriya/jev-skill-gate)** — Cut Claude Code's skill manifest by ~75% with TypeSafe Jev. Scores every installed skill for relevance and hides the rest via skillOverrides — 12,750 → 3,185 tokens on a 217-skill install, for $0.0009 a session. <sub>(upstream description)</sub>
  <sub>`Plugin` · shivampansuriya · `JS` · call site [`src/providers/typesafe.mjs`](https://github.com/ShivamPansuriya/jev-skill-gate/blob/HEAD/src/providers/typesafe.mjs), read 2026-09-24</sub>

- **[jev-songwriter](https://github.com/beingcognitive/jev-songwriter)** — A decision model that cannot write a single note writes songs. Code computes, Jev judges, and every call is replayable. <sub>(upstream description)</sub>
  <sub>`Project` · beingcognitive · `JS` · call site [`lib/jev.js`](https://github.com/beingcognitive/jev-songwriter/blob/HEAD/lib/jev.js), read 2026-09-22</sub>

- **[Jev-test](https://github.com/WeSecureYou/Jev-test)** — A CLI and REST API that asks Jev how exposed an occupation is to AI-driven layoffs, where it is heading, how much human accountability it needs, and how resilient it is.
  <sub>`Project` · wesecureyou · `TS` · call site [`src/services/jevClient.ts`](https://github.com/WeSecureYou/Jev-test/blob/HEAD/src/services/jevClient.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-trace-classifier](https://github.com/sypherin/jev-trace-classifier)** — Application of TypeSafe Jev (noul judgment primitive) on the collusion.wiki corpus: agent vs human page authorship, head-to-head vs local Qwen3.8-Flash-Next <sub>(upstream description)</sub>
  <sub>`Benchmark` · sypherin · `Py` · call site [`jev_client.py`](https://github.com/sypherin/jev-trace-classifier/blob/HEAD/jev_client.py), read 2026-09-22</sub>

- **[jev-ui](https://github.com/etweisberg/jev-ui)** — React components that resolve which component to render, how to order a list, and whether to show an affordance — from calibrated judgments returned by TypeSafe's Jev. <sub>(upstream description)</sub>
  <sub>`Project` · etweisberg · `TS` · call site [`packages/jev-ui/src/transport/live.ts`](https://github.com/etweisberg/jev-ui/blob/HEAD/packages/jev-ui/src/transport/live.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-wingman](https://github.com/1104480426-hash/jev-wingman)** — 基于 Jev 的聊天决策辅助，不挑 App（QQ / 微信 / 飞书皆可）· An on-device chat co-pilot that returns typed verdicts instead of prose, built on Jev
  <sub>`Project` · 1104480426-hash · `Java` · call site [`app/src/ai/jev/assist/Prefs.java`](https://github.com/1104480426-hash/jev-wingman/blob/HEAD/app/src/ai/jev/assist/Prefs.java), read 2026-09-22</sub>

- **[jev-workbench](https://github.com/molis-ai/jev-workbench)** — Build versioned judgment functions on TypeSafe's Jev once, then call the same published version from your backend over HTTP and from coding agents over MCP. The vendor key stays on your machine. <sub>(upstream description)</sub>
  <sub>`Plugin` · molis-ai · `TS` · call site [`apps/server/src/provider.ts`](https://github.com/molis-ai/jev-workbench/blob/HEAD/apps/server/src/provider.ts), read 2026-09-22</sub>

- **[jev-wrapped](https://github.com/gaborishka/jev-wrapped)** — Telegram channel X-ray: Jev judges a year of posts, you get a card. One Cloudflare Worker. <sub>(upstream description)</sub>
  <sub>`Project` · gaborishka · `JS` · call site [`shared/jev.js`](https://github.com/gaborishka/jev-wrapped/blob/HEAD/shared/jev.js), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-yt-time-saver](https://github.com/jaibhasin/jev-yt-time-saver)** — A Chrome extension that covers distracting YouTube videos with Jev. Show anyway whenever you want. <sub>(upstream description)</sub>
  <sub>`Plugin` · jaibhasin · `JS` · call site [`background/background.js`](https://github.com/jaibhasin/jev-yt-time-saver/blob/HEAD/background/background.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jevaluate](https://github.com/ElshinQ/jevaluate)** — Jevaluate: evaluate before you trust. Field notes, runnable scripts and an agent skill for TypeSafe Jev: gated evals, a browser loop, a product walk with DeepSeek vision, a UI text judge and a first-click tree test. Co-authored with Claude Fable 5.1. <sub>(upstream description)</sub>
  <sub>`Plugin` · elshinq · `JS` · call site [`scripts/jev.mjs`](https://github.com/ElshinQ/jevaluate/blob/HEAD/scripts/jev.mjs), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jevalyzer](https://github.com/killerz3/jevalyzer)** — Grades the coding-agent sessions already on your disk (Claude Code, Codex CLI, opencode, Gemini CLI, Antigravity). Each exchange goes to Jev with 7 or 21 questions (scores, choices and yes-or-no) and the answers become a report of failures and the model you actually prefer. <sub>(written by a model)</sub>
  <sub>`Project` · killerz3 · `TS` · `choice` · `score` · `noul` · call site [`src/core/evaluate.ts`](https://github.com/killerz3/jevalyzer/blob/HEAD/src/core/evaluate.ts), read by a model 2026-11-17</sub>

- **[jevbus](https://github.com/zkjoie/jevbus)** — A streaming event bus whose routing, subscription and consumption are decided by a probabilistic judge. The reference judge is TypeSafe AI's Jev (System One) model: send it a payload and a set of typed questions, get back calibrated probabilities instead of prose. <sub>(upstream description)</sub>
  <sub>`Project` · zkjoie · `Rs` · call site [`src/jev/http.rs`](https://github.com/zkjoie/jevbus/blob/HEAD/src/jev/http.rs), read 2026-09-22</sub>

- **[jevchik](https://github.com/smixs/jevchik)** — Telegram group bot that asks Jev about each message: a usefulness score from 0 to 4 feeds members' karma, four spam nouls and a profile-promo noul screen newcomers, and a rude noul, a tone choice and nouls for answer, question, thanks and flood shape its replies and moderation. <sub>(written by a model)</sub>
  <sub>`Project` · smixs · `TS` · `noul` · `score` · `choice` · call site [`src/adapters/jev.ts`](https://github.com/smixs/jevchik/blob/HEAD/src/adapters/jev.ts), read by a model 2026-11-14</sub>

- **[jevmetrics](https://github.com/ishantanu/jevmetrics)** — An experimental OpenTelemetry Collector processor that asks Jev how operationally valuable each metric instrument is, from its metadata, then applies deterministic policy to decide what to keep.
  <sub>`Project` · ishantanu · `Go` · call site [`internal/evaluator/jev.go`](https://github.com/ishantanu/jevmetrics/blob/HEAD/internal/evaluator/jev.go), read 2026-09-24</sub>

- **[jevmoji](https://github.com/cheeaun/jevmoji)** — Type anything. Get related emojis scored 0–3 with Jev. <sub>(upstream description)</sub>
  <sub>`Project` · cheeaun · `JS` · call site [`js/jev-chunked.js`](https://github.com/cheeaun/jevmoji/blob/HEAD/js/jev-chunked.js), read 2026-09-24</sub>

- **[JevPromptCoach](https://github.com/CrowdLinker/JevPromptCoach)** — Claude Code plugin that scores how well you prompt a coding agent, and shows whether your habits are improving. Runs on TypeSafe's Jev model. Zero added latency. <sub>(upstream description)</sub>
  <sub>`Plugin` · crowdlinker · `TS` · call site [`src/jev.ts`](https://github.com/CrowdLinker/JevPromptCoach/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[jevriel](https://github.com/thehan-co/jevriel)** — Give your AI JEV wings. A skill and plugin to build with TypeSafe Jev, upgrade LLM-only workflows and measure the result. <sub>(upstream description)</sub>
  <sub>`Plugin` · thehan-co · `JS` · call site [`vendor/typesafe-as-a-judge/judge.mjs`](https://github.com/thehan-co/jevriel/blob/HEAD/vendor/typesafe-as-a-judge/judge.mjs), read 2026-09-22 · ⚠ `archived`</sub>

- **[jevseek](https://github.com/morcoan/JMP)** — JMP — Joint Model Participation. A local coding workspace where Jev routes actions and OpenAI, DeepSeek, or local models generate arguments. <sub>(upstream description)</sub>
  <sub>`Project` · morcoan · `Py` · call site [`benchmarks/compare_deliberation.py`](https://github.com/morcoan/JMP/blob/HEAD/benchmarks/compare_deliberation.py), read 2026-09-22 · ⚠ `archived`</sub>

- **[jevshield](https://github.com/lgy1027/jevshield)** — Sub-100ms security gate for AI agent tool calls, powered by TypeSafe's Jev (System-1) decision model. Single-request Choice/Noul/Score evaluation, dual-factor blocking matrix, calibrated-confidence routing, fail-closed parsing, zero-config local fallback. LangChain-ready. <sub>(upstream description)</sub>
  <sub>`Project` · lgy1027 · `Py` · call site [`jevshield/client.py`](https://github.com/lgy1027/jevshield/blob/HEAD/jevshield/client.py), read 2026-09-22</sub>

- **[jevslop](https://github.com/TKY-27/JevSlop)** — Jevによるnote記事のAI Slop判定サイト <sub>(upstream description)</sub>
  <sub>`Project` · tky-27 · `TS` · call site [`lib/jev.ts`](https://github.com/TKY-27/JevSlop/blob/HEAD/lib/jev.ts), read 2026-09-22</sub>

- **[jevtest](https://github.com/joshhu/jevtest)** — 情緒測謊器：嘴上說「好」，心裡真的好嗎？用 TypeSafe Jev（System One 模型）透過 OpenRouter 即時判斷，並與一般 LLM 對照 <sub>(upstream description)</sub>
  <sub>`Project` · joshhu · `TS` · call site [`main.py`](https://github.com/joshhu/jevtest/blob/HEAD/main.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[JevTools](https://github.com/RileyCarney/JevTools)** — A local dashboard and CLI demo for Jev: it scores a product review with a six-question fan-out (scores, nouls and a choice) into a composite, classifies topics (choice) and runs custom decisions, logging every request and answer to a local SQLite file. <sub>(written by a model)</sub>
  <sub>`Project` · RileyCarney · `Py` · `choice` · `noul` · `score` · call site [`jev_demo.py`](https://github.com/RileyCarney/JevTools/blob/HEAD/jev_demo.py), read by a model 2026-11-13</sub>

- **[judge_rails](https://github.com/just-the-v/judge_rails)** — Ruby gem that turns a judgment model's answer about text into an ordinary ActiveRecord attribute: you declare typed questions on a model, it asks Jev and stores the probability as a column that can be indexed, sorted and paginated and is kept up to date. <sub>(written by a model)</sub>
  <sub>`SDK` · just-the-v · `Rb` · call site [`lib/judge/configuration.rb`](https://github.com/just-the-v/judge_rails/blob/HEAD/lib/judge/configuration.rb), read by a model 2026-12-14</sub>

- **[judgekit](https://github.com/lexingtonhibiki/judgekit)** — Python library and CLI that runs one YAML task (classify, route, score or verify) with free local keyword rules first, then a model. Its TypeSafe provider asks Jev one question per input: a choice over the task's labels, a score on its levels, or a noul for verify. <sub>(written by a model)</sub>
  <sub>`Project` · lexingtonhibiki · `Py` · `choice` · `score` · `noul` · call site [`judgekit/providers/typesafe.py`](https://github.com/lexingtonhibiki/judgekit/blob/HEAD/judgekit/providers/typesafe.py), read by a model 2026-11-15</sub>

- **[judging-with-typesafe](https://github.com/carlsonchik/judging-with-typesafe)** — Скилл для агентов Letta: суждения по критериям через TypeSafe System One (Jev) <sub>(upstream description)</sub>
  <sub>`Project` · carlsonchik · `Py` · call site [`skills/judging-with-typesafe/scripts/typesafe.py`](https://github.com/carlsonchik/judging-with-typesafe/blob/HEAD/skills/judging-with-typesafe/scripts/typesafe.py), read 2026-09-22</sub>

- **[leanest](https://github.com/baronunread/leanest)** — Local-first test selector using Jev judgments to determine which tests are affected by a code change <sub>(upstream description)</sub>
  <sub>`Project` · baronunread · `TS` · call site [`packages/judge/src/providers/jev.ts`](https://github.com/baronunread/leanest/blob/HEAD/packages/judge/src/providers/jev.ts), read 2026-09-22</sub>

- **[LGTM](https://github.com/Temikus/lgtm)** — CLI and GitHub Action that scores pull requests with Jev: it asks typed questions about a PR, such as whether the diff matches its description, stays in scope, is free of malice and security mistakes, and is tested, and turns the answers into a verdict without writing comments or merging. <sub>(written by a model)</sub>
  <sub>`Integration` · Temikus · `Go` · `noul` · `score` · `choice` · call site [`internal/jev/client.go`](https://github.com/Temikus/lgtm/blob/HEAD/internal/jev/client.go), read by a model 2026-12-12</sub>

- **[limpet](https://github.com/noplan-inc/limpet)** — A Stop hook that stops your coding agent from stopping too early. Plain-language rules, judged by jev. <sub>(upstream description)</sub>
  <sub>`Plugin` · noplan-inc · `Py` · call site [`limpet.py`](https://github.com/noplan-inc/limpet/blob/HEAD/limpet.py), read 2026-09-22</sub>

- **[LinkScout](https://github.com/ianTPE/linkscout)** — Browser extension and Cloudflare Worker that score the links on a search results page before you click: Jev rates each page's relevance and depth, flags SEO spam, picks its category and finds the key passage, shown as a badge. <sub>(written by a model)</sub>
  <sub>`Project` · ianTPE · `TS` · `choice` · `score` · `noul` · call site [`worker/src/judge.ts`](https://github.com/ianTPE/linkscout/blob/HEAD/worker/src/judge.ts), read by a model 2027-01-02</sub>

- **[llama-index-jev](https://github.com/WiktorB2004/llama-index-jev)** — LlamaIndex reranker + router powered by TypeSafe Jev — typed scores/choices, cheaper than LLM-as-judge.
  <sub>`Project` · wiktorb2004 · `Py` · call site [`packages/llama-index-postprocessor-jev/llama_index/postprocessor/jev/openrouter.py`](https://github.com/WiktorB2004/llama-index-jev/blob/HEAD/packages/llama-index-postprocessor-jev/llama_index/postprocessor/jev/openrouter.py), read 2026-09-22</sub>

- **[luce](https://github.com/scienthoon/luce)** — Luce: a recipe for calibrated decision models — a sentence about your task in, a small model that answers typed questions with honest probabilities out (init → synth → train → eval → serve) <sub>(upstream description)</sub>
  <sub>`Project` · scienthoon · `Py` · call site [`scripts/jev_eval.mjs`](https://github.com/scienthoon/luce/blob/HEAD/scripts/jev_eval.mjs), read 2026-09-22</sub>

- **[mcts-agent](https://github.com/lhemerly/mcts-agent)** — Discriminative Monte Carlo Tree Search using TypeSafe Jev System One Primitives and Gemini
  <sub>`Project` · lhemerly · `Py` · call site [`agent/system_one.py`](https://github.com/lhemerly/mcts-agent/blob/HEAD/agent/system_one.py), read 2026-09-22</sub>

- **[Morning AI Brief (You.com and Jev for n8n)](https://github.com/youdotcom-oss/n8n-ai-brief-workflow)** — n8n workflow that posts a weekday AI news brief to Slack: You.com finds fresh coverage and writes cited briefs, and Jev judges every article, whether it reports a new development, whether it is about the topic and how much the team should care, to decide what is posted. <sub>(written by a model)</sub>
  <sub>`Integration` · youdotcom-oss · `Py` · `noul` · `score` · call site [`workflow.json`](https://github.com/youdotcom-oss/n8n-ai-brief-workflow/blob/HEAD/workflow.json), read by a model 2026-12-16</sub>

- **[n8n-nodes-jev-classification](https://github.com/khmuhtadin/n8n-nodes-jev-classification)** — n8n community node for Jev by TypeSafe AI: classify, score and check text with calibrated probabilities. Parallel requests and multi-item batching. <sub>(upstream description)</sub>
  <sub>`Project` · khmuhtadin · `TS` · call site [`nodes/JevClassification/JevClassification.node.ts`](https://github.com/khmuhtadin/n8n-nodes-jev-classification/blob/HEAD/nodes/JevClassification/JevClassification.node.ts), read 2026-09-22</sub>

- **[n8n-nodes-typesafe-ai](https://github.com/DomMonte/n8n-nodes-typesafe-ai)** — n8n community node for the TypeSafe AI System One API — typed yes/no, choice and score questions with calibrated probabilities <sub>(upstream description)</sub>
  <sub>`Project` · dommonte · `TS` · call site [`nodes/TypeSafeAi/constants.ts`](https://github.com/DomMonte/n8n-nodes-typesafe-ai/blob/HEAD/nodes/TypeSafeAi/constants.ts), read 2026-09-22</sub>

- **[NYC 311 JEV Heatmaps](https://github.com/Jev-Engineering/jev-311-heatmap)** — Research demo that asks Jev about NYC 311 complaint descriptions: the potential impact of the condition if it exists as described (score), whether it is a plausible safety hazard (noul) and its issue category (choice), then maps the cached answers on a 500-metre grid. <sub>(written by a model)</sub>
  <sub>`Project` · CompleteTech-LLC-AI-Research · `Py` · `score` · `noul` · `choice` · call site [`generate_heatmap.py`](https://github.com/Jev-Engineering/jev-311-heatmap/blob/HEAD/generate_heatmap.py), read by a model 2026-11-20</sub>

- **[omp-jevens-classifier](https://github.com/STRML/omp-jevens-classifier)** — Jev-powered model-judged permission gate for OMP (TypeSafe System One) <sub>(upstream description)</sub>
  <sub>`Project` · strml · `TS` · call site [`jev.ts`](https://github.com/STRML/omp-jevens-classifier/blob/HEAD/jev.ts), read 2026-09-22 · ⚠ `archived`</sub>

- **[OneClip](https://github.com/janmm97/oneclip)** — Open-source video clipper that turns long videos, podcasts and streams into short captioned clips: Jev scores the hooks of candidate clips from the transcript to rank the highlights worth cutting. <sub>(written by a model)</sub>
  <sub>`Project` · janmm97 · `TS` · `choice` · `score` · `noul` · call site [`packages/core/src/one/client.ts`](https://github.com/janmm97/oneclip/blob/HEAD/packages/core/src/one/client.ts), read by a model 2027-01-01</sub>

- **[openevals](https://github.com/memovai/openevals)** — Online evaluation for agents: it grades every trace and every tool call or LLM step of production traffic with Jev questions, such as whether a step made progress or stayed on task, and writes the scores back into Langfuse. Unsure answers can go to Claude for a second opinion. <sub>(written by a model)</sub>
  <sub>`Project` · memovai · `TS` · `noul` · `score` · `choice` · call site [`src/eval/jev.ts`](https://github.com/memovai/openevals/blob/HEAD/src/eval/jev.ts), read by a model 2026-12-19</sub>

- **[padflow-jev-evals](https://github.com/zsavage8/padflow-jev-evals)** — Typed-decision benchmark from PadFlow (land development SaaS): schemas, anonymized labeled rows, and a runner for confidence-calibrated models like TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Benchmark` · zsavage8 · `Py` · call site [`scripts/run_baseline.py`](https://github.com/zsavage8/padflow-jev-evals/blob/HEAD/scripts/run_baseline.py), read 2026-09-22</sub>

- **[pagegrade](https://github.com/kitze/pagegrade)** — Grade page sections for clarity, writing and on-page SEO. WXT + TypeSafe AI Jev. <sub>(upstream description)</sub>
  <sub>`Project` · kitze · `TS` · call site [`lib/jev.ts`](https://github.com/kitze/pagegrade/blob/HEAD/lib/jev.ts), read 2026-09-22</sub>

- **[Photo Ferret](https://github.com/jonessteven/photo-ferret)** — Photo gallery whose filters come from Jev: for each uploaded photo it asks Jev in one request how much sky, water or snow it shows, how dramatic or wild it is (scores), whether it shows people, wildlife or birds (nouls) and its primary subject (choice), plus a quality score. <sub>(written by a model)</sub>
  <sub>`Project` · jonessteven · `TS` · `score` · `noul` · `choice` · call site [`server/jev.ts`](https://github.com/jonessteven/photo-ferret/blob/HEAD/server/jev.ts), read by a model 2026-11-16</sub>

- **[pi-jev-permit](https://github.com/kurihada/pi-jev-permit)** — A Jev (TypeSafe System One) permission gate for the Pi coding agent: judges every bash / write / edit call before it runs <sub>(upstream description)</sub>
  <sub>`Project` · kurihada · `TS` · call site [`src/jev.ts`](https://github.com/kurihada/pi-jev-permit/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[pi-typesafe-jev](https://github.com/legacybridge-tech/pi-typesafe-jev)** — A pi extension that exposes TypeSafe (Jev, System One) judgments as five pi tools, so a model can make narrow semantic judgments while your code and your users keep control of thresholds, weights, and actions. <sub>(upstream description)</sub>
  <sub>`Plugin` · legacybridge-tech · `TS` · call site [`src/client.ts`](https://github.com/legacybridge-tech/pi-typesafe-jev/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[pytest-jev](https://github.com/allebee/pytest-jev)** — Semantic assertions for pytest: test what your LLM app's output means, judged by TypeSafe's Jev.
  <sub>`Plugin` · allebee · `Py` · call site [`src/pytest_jev/judge.py`](https://github.com/allebee/pytest-jev/blob/HEAD/src/pytest_jev/judge.py), read 2026-09-22</sub>

- **[qwen-rlcd](https://github.com/shamazharikh/qwen-rlcd)** — Jev-style calibrated decision model (Choice/Score/Noul) on Qwen3.5-0.8B <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · shamazharikh · `Py` · cited file [`scripts/bench_fork.py`](https://github.com/shamazharikh/qwen-rlcd/blob/HEAD/scripts/bench_fork.py), read 2026-09-22 · ⚠ `not Jev itself` `no licence`</sub>

- **[rubikjev](https://github.com/0xtrou/rubikjev)** — Challenge the Jev's intelligence in Rubik Cube puzzles <sub>(upstream description)</sub>
  <sub>`Project` · 0xtrou · `TS` · call site [`src/server/jev-engine.ts`](https://github.com/0xtrou/rubikjev/blob/HEAD/src/server/jev-engine.ts), read 2026-09-22 · ⚠ `no licence` `archived`</sub>

- **[s1-rs](https://github.com/AbdelStark/s1-rs)** — Typed System One layer for Rust (Choice/Score/Noul). <sub>(upstream description)</sub>
  <sub>`Project` · abdelstark · `Rs` · call site [`crates/s1/src/typesafe_rs.rs`](https://github.com/AbdelStark/s1-rs/blob/HEAD/crates/s1/src/typesafe_rs.rs), read 2026-09-22</sub>

- **[s1s](https://github.com/cpaczek/s1s)** — System One Search: navigate and trace code with TypeSafe judgments and repository evidence <sub>(upstream description)</sub>
  <sub>`Project` · cpaczek · `TS` · call site [`src/client.ts`](https://github.com/cpaczek/s1s/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[Sael](https://github.com/cipherTing/sael)** — Text-review gateway in front of OpenAI- and Anthropic-format AI services: Jev answers a set of nouls and scores about each turn's user input, the gateway blocks or logs by the rules and thresholds you set in its console, and forwards the rest unchanged. <sub>(written by a model)</sub>
  <sub>`Project` · cipherTing · `Go` · `noul` · `score` · call site [`cli/internal/questions/moderation.go`](https://github.com/cipherTing/sael/blob/HEAD/cli/internal/questions/moderation.go), read by a model 2026-11-11</sub>

- **[shady-town](https://github.com/tpaulshippy/shady-town)** — Shady Town: social-deduction party game for the living room TV, moderated by TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · tpaulshippy · `Rb` · call site [`lib/shady_town/evaluator.rb`](https://github.com/tpaulshippy/shady-town/blob/HEAD/lib/shady_town/evaluator.rb), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[SignalLens](https://github.com/xinian5216/chat-signal-analyzer)** — Local-first analyzer of emotional and relationship signals in chat exports: after redaction, it asks Jev each message window's emotion and intent and scores warmth, engagement, special attention and evidence strength, then builds a relationship profile with fixed formulas. <sub>(written by a model)</sub>
  <sub>`Project` · xinian5216 · `Py` · `choice` · `score` · call site [`analyzer.py`](https://github.com/xinian5216/chat-signal-analyzer/blob/HEAD/analyzer.py), read by a model 2026-12-27</sub>

- **[Skillfeed](https://github.com/iikareem/skillfeed)** — Tech reading feed ranked to your skills: it pulls the day's writing from Hacker News, Dev.to, Hashnode and Lobsters and asks Jev one score question per article, from poor to excellent, on how well it matches a short summary of what you know, then sorts the feed by those scores. <sub>(written by a model)</sub>
  <sub>`Project` · iikareem · `TS` · `score` · call site [`src/evaluation/providers/vercel-gateway.ts`](https://github.com/iikareem/skillfeed/blob/HEAD/src/evaluation/providers/vercel-gateway.ts), read by a model 2026-11-23</sub>

- **[Slop Mop](https://github.com/tomfrazier/slopmop)** — Browser extension for LinkedIn whose server asks Jev twelve questions about each post: nine signs of slop and two counter-signs (personal voice, usefulness) as scores, plus how likely a model drafted it. The answers and engagement become a score that folds or outlines the post. <sub>(written by a model)</sub>
  <sub>`Project` · tomfrazier · `TS` · `score` · `noul` · call site [`slopmop-server/src/jevRequest.ts`](https://github.com/tomfrazier/slopmop/blob/HEAD/slopmop-server/src/jevRequest.ts), read by a model 2026-11-15</sub>

- **[sloppy-jevs-extension](https://github.com/neddes/sloppy-jevs-extension)** — Open-source Chrome extension that filters AI-generated prose and ads with Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · neddes · `JS` · call site [`background.js`](https://github.com/neddes/sloppy-jevs-extension/blob/HEAD/background.js), read 2026-09-22</sub>

- **[Smart Actions for Eidos](https://github.com/eidos-space/eidos-smart-actions-plugin)** — Eidos plugin for reusable actions on table rows: you pick input fields, define rules and choose output fields, and Jev classifies requests, flags urgency and scores feedback, writing the answers back into your .eidos file. A chat model can draft an action for you to review. <sub>(written by a model)</sub>
  <sub>`Plugin` · eidos-space · `TS` · `choice` · `noul` · `score` · call site [`src/core.ts`](https://github.com/eidos-space/eidos-smart-actions-plugin/blob/HEAD/src/core.ts), read by a model 2026-12-20</sub>

- **[system-one-gemma](https://github.com/akash-kamat/system-one-gemma)** — Open-source Jev-style System One decision model. Gemma 3 270M with a scoring head — fast, calibrated decisions in a single forward pass. No text generation. Inspired by TypeSafe.ai's Jev. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · akash-kamat · `Py` · cited file [`system_one.py`](https://github.com/akash-kamat/system-one-gemma/blob/HEAD/system_one.py), read 2026-09-22 · ⚠ `not Jev itself` `no licence`</sub>

- **[tenbin](https://github.com/simota/tenbin)** — MCP server and agent skill for the TypeSafe AI System One API (Jev): decompose a judgment into Choice / Score / Noul questions, lint them, measure on labelled data, and put calibrated thresholds in code <sub>(upstream description)</sub>
  <sub>`Plugin` · simota · `TS` · call site [`skills/tenbin/scripts/evaluate.py`](https://github.com/simota/tenbin/blob/HEAD/skills/tenbin/scripts/evaluate.py), read 2026-09-22</sub>

- **[trading-bot-jev](https://github.com/Spykoninho/trading-bot-jev)** — Crypto trend-following bot, paper trading by default, that has Jev read each news item: which asset it concerns (choice), its expected price impact (score), whether it is material or a hostile regulatory action (nouls), plus questions per source. Code turns these into a small bias and a buy veto. <sub>(written by a model)</sub>
  <sub>`Project` · Spykoninho · `TS` · `choice` · `score` · `noul` · call site [`src/brain.ts`](https://github.com/Spykoninho/trading-bot-jev/blob/HEAD/src/brain.ts), read by a model 2026-11-18 · ⚠ `vendor numbers`</sub>

- **[transcript-scorecard](https://github.com/brandonbryant12/transcript-scorecard)** — ACME live support-call scoring demo with TypeSafe AI, Effect, SQLite, React, Vite, and Turborepo <sub>(upstream description)</sub>
  <sub>`Project` · brandonbryant12 · `TS` · call site [`apps/api/src/decisions/adapters/jev.adapter.ts`](https://github.com/brandonbryant12/transcript-scorecard/blob/HEAD/apps/api/src/decisions/adapters/jev.adapter.ts), read by a model 2026-11-19 · ⚠ `no licence`</sub>

- **[tripwire](https://github.com/noelzappy/tripwire)** — Judge every LLM response before the user sees it. AI SDK middleware and OpenAI-compatible proxy. <sub>(upstream description)</sub>
  <sub>`Integration` · noelzappy · `TS` · call site [`src/judge/jev.ts`](https://github.com/noelzappy/tripwire/blob/HEAD/src/judge/jev.ts), read 2026-09-22</sub>

- **[typed-decisions](https://github.com/mithril-lang/typed-decisions)** — Jev-shaped typed-decision model (state + Choice/Score/Noul questions -> calibrated probabilities, one pass) on ModernBERT / DeBERTa / LLaDA-MoE, with measured latency, accuracy, calibration and training cost <sub>(upstream description)</sub>
  <sub>`Project` · kotoba-lang · `Py` · call site [`src/typed_decisions/jev_holes.py`](https://github.com/mithril-lang/typed-decisions/blob/HEAD/src/typed_decisions/jev_holes.py), read 2026-09-22 · ⚠ `archived`</sub>

- **[typesafe-as-a-judge](https://github.com/E-FL/typesafe-as-a-judge)** — Unofficial community MCP plugin for Codex and Claude Code using TypeSafe Jev for bounded routing, ranking, extraction, verification, and escalation <sub>(upstream description)</sub>
  <sub>`Plugin` · e-fl · `JS` · call site [`server/judge.mjs`](https://github.com/E-FL/typesafe-as-a-judge/blob/HEAD/server/judge.mjs), read 2026-09-22</sub>

- **[typesafe-cli](https://github.com/y0usaf/typesafe-cli)** — Ask Jev typed questions from the shell: noul, choice, and score answers as numbers, not prose <sub>(upstream description)</sub>
  <sub>`Project` · y0usaf · `TS` · call site [`src/cli.ts`](https://github.com/y0usaf/typesafe-cli/blob/HEAD/src/cli.ts), read 2026-09-22</sub>

- **[typesafe-demo-mcp](https://github.com/bestagentkits/typesafe-demo-mcp)** — MCP server exposing TypeSafe System One judgments (noul, choice, score) as agent tools <sub>(upstream description)</sub>
  <sub>`Plugin` · bestagentkits · `TS` · call site [`src/typesafe.ts`](https://github.com/bestagentkits/typesafe-demo-mcp/blob/HEAD/src/typesafe.ts), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[typesafe-jev-bridge](https://github.com/RevocGG/typesafe-jev-bridge)** — Use the TypeSafe Jev decision model (System One) anywhere: zero-dependency OpenAI-compatible bridge for 9Router, Claude Code, Cursor, Cline & any OpenAI SDK. Typed yes/no, choice & score judgments via CLI or HTTP. <sub>(upstream description)</sub>
  <sub>`SDK` · revocgg · `JS` · call site [`typesafe-bridge/demo.py`](https://github.com/RevocGG/typesafe-jev-bridge/blob/HEAD/typesafe-bridge/demo.py), read 2026-09-22</sub>

- **[typesafe-local](https://github.com/aabolfazl/typesafe-local)** — Inspired by TypeSafe Ai, Ask a local LLM typed questions, get calibrated probabilities instead of text. Structured output without generation or parsing. MLX / Apple Silicon. <sub>(upstream description)</sub>
  <sub>`Project` · aabolfazl · `Py` · call site [`ots/server.py`](https://github.com/aabolfazl/typesafe-local/blob/HEAD/ots/server.py), read 2026-09-22</sub>

- **[typesafe-showcase](https://github.com/Ashadeepa/typesafe-showcase)** — Next.js UI showing off TypeSafe's System One model (Jev) — parallel Noul judgments and a Choice-based citation checker, deployable to Vercel <sub>(upstream description)</sub>
  <sub>`Project` · ashadeepa · `TS` · call site [`lib/typesafe-client.ts`](https://github.com/Ashadeepa/typesafe-showcase/blob/HEAD/lib/typesafe-client.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[typesafe-triage-guard](https://github.com/shivam2003-dev/typesafe-triage-guard)** — Three composable judgment pipelines on TypeSafe's Jev: support-ticket triage, observability alert triage, and a deploy-risk gate. <sub>(upstream description)</sub>
  <sub>`Project` · shivam2003-dev · `Py` · call site [`src/triage/mock.py`](https://github.com/shivam2003-dev/typesafe-triage-guard/blob/HEAD/src/triage/mock.py), read 2026-09-22</sub>

- **[typesafeai-review](https://github.com/rbalch/typesafeai-review)** — Using Typesafe.AI to generate diff reviews. <sub>(upstream description)</sub>
  <sub>`Project` · rbalch · `Py` · call site [`src/typesafe_review/ask.py`](https://github.com/rbalch/typesafeai-review/blob/HEAD/src/typesafe_review/ask.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[undertone](https://github.com/nuu-maan/undertone)** — Text box that reads a message's tone as you type: one Jev request asks a choice for the overall tone, nouls for passive aggression, sarcasm, over-apologising, pushiness and whether it is safe to send a manager, and scores for urgency and formality; code turns them into a verdict and tips. <sub>(written by a model)</sub>
  <sub>`Project` · nuu-maan · `TS` · `choice` · `noul` · `score` · call site [`src/lib/jev/questions.ts`](https://github.com/nuu-maan/undertone/blob/HEAD/src/lib/jev/questions.ts), read by a model 2026-11-09 · ⚠ `no licence`</sub>

- **[vgi-typesafe](https://github.com/Query-farm/vgi-typesafe)** — A VGI worker exposing TypeSafe System One questions (choice, noul, score) to DuckDB/SQL as LATERAL-joinable table functions <sub>(upstream description)</sub>
  <sub>`Project` · query-farm · `Py` · call site [`vgi_typesafe/typesafe_api.py`](https://github.com/Query-farm/vgi-typesafe/blob/HEAD/vgi_typesafe/typesafe_api.py), read 2026-09-22</sub>

- **[Viva Recall](https://github.com/jacquescogal/viva-recall)** — Desktop flashcard app where you answer in your own words: an LLM turns the expected answer into small yes/no checks, Jev answers each check with a calibrated probability, code turns them into a verdict, and FSRS schedules the next review. An appeal agent can revise the checks. <sub>(written by a model)</sub>
  <sub>`Project` · jacquescogal · `TS` · `noul` · call site [`src/main/marker/jev.ts`](https://github.com/jacquescogal/viva-recall/blob/HEAD/src/main/marker/jev.ts), read by a model 2026-12-22 · ⚠ `3rd-party key`</sub>

- **[wagtail-jev](https://github.com/rinti/wagtail-jev)** — Wagtail CMS add-on with two editor buttons: one asks Jev, tag by tag, whether each of the site's tags applies to the page and adds those that do, and one rates the page or a field on a quality the editor defines, such as readability or mood. <sub>(written by a model)</sub>
  <sub>`Integration` · rinti · `Py` · `noul` · `score` · call site [`src/wagtail_jev/client.py`](https://github.com/rinti/wagtail-jev/blob/HEAD/src/wagtail_jev/client.py), read by a model 2026-12-09</sub>

- **[watfile](https://github.com/jexp/watfile)** — Text/PDF - File categorization and sorting with Typesafe AI Jev or local calibrated decision model <sub>(upstream description)</sub>
  <sub>`Project` · jexp · `Py` · call site [`src/watfile/classifier/jev.py`](https://github.com/jexp/watfile/blob/HEAD/src/watfile/classifier/jev.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[X Reply Judge (Clef / Jev)](https://github.com/liaocaoxuezhe/x-reply-judge-jev)** — Chrome extension that puts one badge on each post or reply on X with an experimental estimate that the text was AI-written: it sends only the text to Jev with one noul and colours the badge by the probability. Mute and Block buttons act only when clicked. <sub>(written by a model)</sub>
  <sub>`Project` · liaocaoxuezhe · `JS` · `noul` · call site [`api.js`](https://github.com/liaocaoxuezhe/x-reply-judge-jev/blob/HEAD/api.js), read by a model 2026-11-23</sub>

- **[your-signal](https://github.com/MithrilMan/your-signal)** — Open-source BYOK Chrome extension for personal, reversible X timeline filters. <sub>(upstream description)</sub>
  <sub>`Plugin` · mithrilman · `JS` · call site [`eval/run.py`](https://github.com/MithrilMan/your-signal/blob/HEAD/eval/run.py), read 2026-09-22</sub>

- **[YouTube Shorts automation](https://github.com/bigmo6286/youtube-shorts-automation)** — Pipeline that finds trending YouTube Shorts and has Jev judge each video's format, topic, hook and how strong, replicable and evergreen it is, ranks them, works out which formats a faceless creator can copy, then writes, voices, renders and optionally uploads a new Short with Claude and other tools. <sub>(written by a model)</sub>
  <sub>`Project` · bigmo6286 · `Py` · `choice` · `score` · `noul` · call site [`shorts_pipeline/judge.py`](https://github.com/bigmo6286/youtube-shorts-automation/blob/HEAD/shorts_pipeline/judge.py), read by a model 2026-12-27 · ⚠ `no licence`</sub>

- **[zcode-jev](https://github.com/Zahrannnn/zcode-jev)** — Typed judgment layer for coding agents — gates from PRD to ship. Jev-ready, provider-agnostic. <sub>(upstream description)</sub>
  <sub>`Integration` · zahrannnn · `TS` · call site [`src/backends/jev.ts`](https://github.com/Zahrannnn/zcode-jev/blob/HEAD/src/backends/jev.ts), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[jevai.org community showcase cases](https://www.jevai.org/cases)** — Nine worked community scenarios: intent routing, invoice classification, news filtering, product tagging, moderation, claim verification, CSV validation and more.
  <sub>`Project` · ⚠ `unverified claims`</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
