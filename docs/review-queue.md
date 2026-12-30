<!-- Written by scripts/build_review_queue.py from catalog.json and docs/held.txt. Edit those, not this file. -->

# Review queue · 复核队列

<sub>The Chinese on this page is model-written and has not been reviewed by a person. · 本页中文由模型撰写（机翻），未经人工审校。</sub>

Rows a script has singled out for a person to read. Each entry is a machine signal (a path, a string or a combination of fields matched a rule), not a finding about the row, and nothing on this page is written into `catalog.json`. Whoever reads a row records the decision in it, as each section says, and the row leaves this page when it is next regenerated. [status.md](status.md) publishes the counts.

脚本挑出、需要人来读的行。每一项都是机器信号（某个路径、字符串或字段组合命中了规则），不是对该行的结论，本页内容也不会写回 `catalog.json`。读过某一行的人按各节所说把判断记进该行，下次重新生成时它就会离开本页。数量见 [status.md](status.md)。

| Signal · 信号 | Rows · 行数 |
| --- | --- |
| [Held for the weekly upkeep: read, not settled yet · 等每周维护：读过、未定](#needs-person) | 6 |
| [Rows the README shows, still lacking a person's summary, Chinese or reading · README 展示、仍缺人写摘要、人写中文或人读所引文件的行](#front-page) | 91 |
| [Evidence read from an examples directory · 证据取自 examples 目录](#examples-dir) | 30 |
| [Evidence resting on one model name or the API host · 证据只靠一个模型名或 API 主机](#single-model-name) | 72 |
| [Tool selection resting on words the keyword rules no longer count · 工具选择只靠关键词规则已不再计入的词](#tool-selection-broad-words) | 79 |
| [Overview rows with code, not yet indexed by pattern · 带代码、尚未按模式索引的 overview 行](#unsorted-overview) | 140 |
| [Rows with code whose summary names nothing about Jev · 带代码、摘要没有提到 Jev 的行](#generic-summary) | 68 |
| [Benchmark measurements nobody has read against the report · 人和模型都还没有对照报告读过的基准测试测量](#measurement-unread) | 27 |
| [Interfaces of alternatives nobody has read in the cited files · 人和模型都还没有在所引文件中读过的替代实现接口](#wire-unread) | 14 |
| [Thresholds nobody has read in the cited file · 人和模型都还没有在所引文件中读过的阈值](#thresholds-unread) | 29 |
| [Cited file shows an experimental Jev feature · 所引文件出现 Jev 的实验性功能](#experimental) | 84 |
| [Read or written by a model, not yet checked by a person · 模型读过或撰写、尚无人核对](#model-read) | 1221 |

<a id="needs-person"></a>

## Held for the weekly upkeep: read, not settled yet · 等每周维护：读过、未定

Unlike every other section, these are not a rule's matches: someone (often a scheduled AI run) read a row or a discovery candidate, could not settle it, and wrote it into [`docs/held.txt`](held.txt) with the reason, rows first, then candidates. The next weekly upkeep settles each line by the rules in [MAINTAINING.md](../MAINTAINING.md#candidates-a-run-cannot-settle-docsheldtxt), so nothing here waits for a person. A held candidate waits under its own heading in the discovery issue instead of at the top of those to read. The bots' own lists are in their issues: links that died (`links`), cited files and strings that moved (`claims`, #28) and the weekly refresh's changes (`metadata`, #32).

和其他各节不同，这些不是规则的命中：有人（通常是定时运行的 AI）读过某一行或某个发现候选，拿不准，把它连同原因写进了 [`docs/held.txt`](held.txt)，先列目录行，再列候选。下一次每周维护按 [MAINTAINING.md](../MAINTAINING.md#candidates-a-run-cannot-settle-docsheldtxt) 里的规则逐行处理，这里没有哪一项要等人。被搁置的候选在发现 issue 里单列一节，不再排在待读的最前面。机器人自己的清单在各自的 issue 里：失效的链接（`links`）、移动了的引用文件和字符串（`claims`，#28）、每周刷新的变化（`metadata`，#32）。

The weekly upkeep takes one off by deciding it: change or retire the row, add the candidate's row or decline it in `docs/declined.txt`, or conclude nothing needs doing. Then delete its line in `docs/held.txt` in the same pull request.

每周维护做出决定后移出：修改或退役该行，为候选添加一行或在 `docs/declined.txt` 中拒收它，或者认定什么都不用做。然后在同一个 pull request 里删去 `docs/held.txt` 中的对应行。

| Held · 搁置项 | What · 类型 | Reason given · 原因 |
| --- | --- | --- |
| [gm2211/jev-polls](https://github.com/gm2211/jev-polls) | candidate · 候选 | the repository returned 404 on 2026-12-26 (deleted or made private), so its code could not be read |
| [cmaintz/jev-tools](https://github.com/cmaintz/jev-tools) | candidate · 候选 | monorepo that the catalogued jev-guard-cmaintz moved into (that repository is archived and points to packages/guard here), with two more Jev tools; decide whether to move that row here or add a row |
| [hungryboygeorge/kblam](https://github.com/hungryboygeorge/kblam) | candidate · 候选 | its decider speaks Jev's request shape but defaults to a Liquid decision model on OpenRouter; the old [jev] config table was renamed to [decider], and no Jev preset is shipped |
| [netcode001/jev](https://github.com/netcode001/jev) | candidate · 候选 | unofficial information hub site about Jev; its only Jev call is a worker that proxies the site's own demo requests to TypeSafe |
| [gorock007/jev-atlas](https://github.com/gorock007/jev-atlas) | candidate · 候选 | mainly an independent field-guide website about Jev; its one Jev caller, handoffs/bin/jev.sh, is an optional advisory helper that routes and triages the author's own agent handoffs, so it is unclear whether the repository is a project row or a reference site |
| [ayushchauhan9389/fast-jev-compaction](https://github.com/ayushchauhan9389/fast-jev-compaction) | candidate · 候选 | its README says it is a fork of the catalogued tamaratran/fast-jev-compaction; unclear whether it adds enough of its own to be a separate row |

<a id="front-page"></a>

## Rows the README shows, still lacking a person's summary, Chinese or reading · README 展示、仍缺人写摘要、人写中文或人读所引文件的行

Most readers see only the README, and of the catalogue only the rows it prints by name: the *Start here* list, the first 10 reports under *Measured, not claimed* and the first 10 rows of each decision pattern, 148 rows in all. A row is listed here, in the order the README first prints it, while it lacks any of three things a person gives it: a summary written for this catalogue, Chinese a person wrote, and a person's reading of the file it cites. A summary lacks it when `summary_source` says it is the project's own GitHub description or a model's that no person has checked, or when any other summary names nothing about Jev (the [`generic-summary`](#generic-summary) rule); the Chinese, while `zh_machine` is set; the cited file, while `evidence` records no `read_on`. Each is a fact about who wrote or read the text, not a verdict on it: a project's own description can be clear and a machine translation right. Whether a row is filed under the right pattern is for the pattern sections below. The README orders each pattern's rows by star band, so the weekly refresh can move a row on or off this list when it crosses a band floor.

大多数读者只看 README，而目录里他们看得到的只有 README 点名列出的行：“从这里开始”列表、“实测，而非宣称”下的前 10 份报告，以及每个决策模式的前 10 行，共 148 行。这里按 README 首次列出的顺序，列出其中仍缺以下任何一项的行，三项都要由人来补：为本目录撰写的摘要、人写的中文、人对所引文件的阅读。`summary_source` 表明摘要是项目自己的 GitHub 描述，或是尚无人核对的模型撰写时，摘要算缺；其他摘要没有提到 Jev 的（[`generic-summary`](#generic-summary) 规则），也算缺。设置了 `zh_machine` 的中文算缺；`evidence` 没有 `read_on` 的，所引文件算缺。每一项说的都是谁写了、谁读了这些文字，不是对文字的评判：项目自己的描述可能很清楚，机翻也可能是对的。某行是否归在正确的模式下，由下面的模式各节负责。README 按星标档位排列每个模式的行，所以每周刷新让某行跨过档位下限时，它可能进入或离开这个列表。

To take a row off, give it what it lacks. Write a summary that says what the project asks Jev to decide and set `summary_source` to `curated` (see the `summary` field rules in [CONTRIBUTING](../CONTRIBUTING.md#field-rules)); a model's summary takes `curated` once you have checked or rewritten it. Write the Chinese yourself and delete `zh_machine` ([Claim a translation](../CONTRIBUTING.md#claim-a-translation): a model's draft keeps the flag, however carefully you corrected it). Read the cited file, check `question_types` against it and set `evidence.read_on`. A model can draft any of these, recorded as a model's work (`model-written`, `zh_machine`, `evidence.model_read_on`), and the row stays here until a person has checked it.

移出方法：补上它缺的。写一条说明该项目让 Jev 决定什么的摘要，并把 `summary_source` 设为 `curated`（见 [CONTRIBUTING](../CONTRIBUTING.md#field-rules) 中关于 `summary` 的字段规则）；模型写的摘要，经你核对或改写后再设为 `curated`。中文由你亲自撰写，并删去 `zh_machine`（见[认领翻译](../CONTRIBUTING.md#claim-a-translation)：模型起草的译文无论你改得多仔细，都保留这个标记）。读所引文件，对照它核对 `question_types`，再设置 `evidence.read_on`。模型可以起草其中任何一项，但要记为模型的工作（`model-written`、`zh_machine`、`evidence.model_read_on`），该行会留在这里，直到有人核对。

| Row · 行 | Where the README prints it · README 中的位置 | Summary · 摘要 | Chinese · 中文 | Cited file · 引用的文件 |
| --- | --- | --- | --- | --- |
| [typesafe-jaggedness](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-jaggedness) | [Start here](../README.md#start-here) 2 · [Overview](../README.md#overview) 10 | — | `zh_machine` | — |
| [jev-skill-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill-router) | [Measured, not claimed](../README.md#measured-not-claimed) 5 | `model-written` | `zh_machine` | — |
| [jevkit-bragamat](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevkit-bragamat) | [Measured, not claimed](../README.md#measured-not-claimed) 6 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-18 |
| [deep-searcher](https://kydlikebtc.github.io/awesome-jev/?lang=en#deep-searcher) | [Measured, not claimed](../README.md#measured-not-claimed) 9 | `model-written` | `zh_machine` | — |
| [convex-evals](https://kydlikebtc.github.io/awesome-jev/?lang=en#convex-evals) | [Measured, not claimed](../README.md#measured-not-claimed) 10 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-29 |
| [ai-hedge-fund](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai-hedge-fund) | [Tool selection](../README.md#tool-selection) 5 | `model-written` | `zh_machine` | — |
| [typesafe-n8n-node](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-n8n-node) | [Intent routing](../README.md#intent-routing) 1 · [Human escalation](../README.md#human-escalation) 1 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-04 |
| [inbox-zero-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#inbox-zero-jev) | [Intent routing](../README.md#intent-routing) 7 · [Classification](../README.md#classification) 6 | — | — | [`model_read_on`](#model-read) 2026-11-05 |
| [openharness](https://kydlikebtc.github.io/awesome-jev/?lang=en#openharness) | [Intent routing](../README.md#intent-routing) 9 · [Model routing](../README.md#model-routing) 9 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-05 |
| [jevgrep-dzhng](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgrep-dzhng) | [Context compaction](../README.md#context-compaction) 5 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-24 |
| [compact-adviser](https://kydlikebtc.github.io/awesome-jev/?lang=en#compact-adviser) | [Context compaction](../README.md#context-compaction) 6 | `model-written` | `zh_machine` | — |
| [dsh-jev-luobosibing2](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-luobosibing2) | [Context compaction](../README.md#context-compaction) 7 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-28 |
| [mu](https://kydlikebtc.github.io/awesome-jev/?lang=en#mu) | [Context compaction](../README.md#context-compaction) 9 | — | `zh_machine` | unread |
| [quicksilver](https://kydlikebtc.github.io/awesome-jev/?lang=en#quicksilver) | [Context compaction](../README.md#context-compaction) 10 · [Document triage](../README.md#document-triage) 4 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-24 |
| [langchainjs-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#langchainjs-typesafe) | [Safety gating](../README.md#safety-gating) 3 · [Model routing](../README.md#model-routing) 3 | [`generic-summary`](#generic-summary) | — | [`model_read_on`](#model-read) 2026-11-19 |
| [agentgateway-guardrail](https://kydlikebtc.github.io/awesome-jev/?lang=en#agentgateway-guardrail) | [Safety gating](../README.md#safety-gating) 6 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-05 |
| [deepchat-tool-permission](https://kydlikebtc.github.io/awesome-jev/?lang=en#deepchat-tool-permission) | [Safety gating](../README.md#safety-gating) 7 | — | — | [`model_read_on`](#model-read) 2026-12-10 |
| [atomic](https://kydlikebtc.github.io/awesome-jev/?lang=en#atomic) | [Safety gating](../README.md#safety-gating) 8 · [Output validation](../README.md#output-validation) 9 | `model-written` | `zh_machine` | — |
| [claude-x-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-x-jev) | [Safety gating](../README.md#safety-gating) 9 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-30 |
| [coding-agent-toolkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#coding-agent-toolkit) | [Safety gating](../README.md#safety-gating) 10 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-27 |
| [agentrun](https://kydlikebtc.github.io/awesome-jev/?lang=en#agentrun) | [Output validation](../README.md#output-validation) 3 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-26 |
| [celesto](https://kydlikebtc.github.io/awesome-jev/?lang=en#celesto) | [Output validation](../README.md#output-validation) 4 | [`generic-summary`](#generic-summary) | `zh_machine` | — |
| [latitude-llm](https://kydlikebtc.github.io/awesome-jev/?lang=en#latitude-llm) | [Output validation](../README.md#output-validation) 5 | `model-written` | `zh_machine` | — |
| [reticle](https://kydlikebtc.github.io/awesome-jev/?lang=en#reticle) | [Output validation](../README.md#output-validation) 6 | `model-written` | `zh_machine` | — |
| [abide](https://kydlikebtc.github.io/awesome-jev/?lang=en#abide) | [Output validation](../README.md#output-validation) 7 | `model-written` | `zh_machine` | — |
| [arc-cua](https://kydlikebtc.github.io/awesome-jev/?lang=en#arc-cua) | [Output validation](../README.md#output-validation) 8 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-29 |
| [deepdoc](https://kydlikebtc.github.io/awesome-jev/?lang=en#deepdoc) | [Retry control](../README.md#retry-control) 1 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-10 |
| [jev-harness-ismaelsoilet](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness-ismaelsoilet) | [Retry control](../README.md#retry-control) 2 | `model-written` | `zh_machine` | — |
| [jev-mcp-burnigtm](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-burnigtm) | [Retry control](../README.md#retry-control) 3 | `upstream-description` | `zh_machine` | — |
| [jev-resilience](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-resilience) | [Retry control](../README.md#retry-control) 4 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-09 |
| [pi-quiet-ask](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-quiet-ask) | [Retry control](../README.md#retry-control) 5 | `upstream-description` | `zh_machine` | — |
| [reflex-datadog-labs](https://kydlikebtc.github.io/awesome-jev/?lang=en#reflex-datadog-labs) | [Retry control](../README.md#retry-control) 6 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-12 |
| [agent-reflex](https://kydlikebtc.github.io/awesome-jev/?lang=en#agent-reflex) | [Retry control](../README.md#retry-control) 7 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-03 |
| [dsh-jev-goal-judge](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-goal-judge) | [Retry control](../README.md#retry-control) 8 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-20 |
| [duomind](https://kydlikebtc.github.io/awesome-jev/?lang=en#duomind) | [Retry control](../README.md#retry-control) 9 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-24 |
| [hermes-loopguard](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-loopguard) | [Retry control](../README.md#retry-control) 10 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-18 |
| [typesafe-confidence](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-confidence) | [Human escalation](../README.md#human-escalation) 8 | — | `zh_machine` | — |
| [agentscope](https://kydlikebtc.github.io/awesome-jev/?lang=en#agentscope) | [Model routing](../README.md#model-routing) 4 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-12 |
| [hindsight](https://kydlikebtc.github.io/awesome-jev/?lang=en#hindsight) | [Model routing](../README.md#model-routing) 6 · [Search & ranking](../README.md#search--ranking) 6 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-05 |
| [oh-my-pi](https://kydlikebtc.github.io/awesome-jev/?lang=en#oh-my-pi) | [Model routing](../README.md#model-routing) 7 · [Search & ranking](../README.md#search--ranking) 9 | [`generic-summary`](#generic-summary) | `zh_machine` | [`model_read_on`](#model-read) 2026-11-05 |
| [openwork](https://kydlikebtc.github.io/awesome-jev/?lang=en#openwork) | [Model routing](../README.md#model-routing) 8 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-05 |
| [aistock](https://kydlikebtc.github.io/awesome-jev/?lang=en#aistock) | [Speculative fan-out](../README.md#speculative-fan-out) 8 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-17 |
| [dasheng](https://kydlikebtc.github.io/awesome-jev/?lang=en#dasheng) | [Speculative fan-out](../README.md#speculative-fan-out) 9 | `model-written` | `zh_machine` | — |
| [hey-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#hey-jev) | [Speculative fan-out](../README.md#speculative-fan-out) 10 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-29 |
| [contextgem](https://kydlikebtc.github.io/awesome-jev/?lang=en#contextgem) | [Structured extraction](../README.md#structured-extraction) 5 · [Classification](../README.md#classification) 9 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-06 |
| [jev-job-search](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-job-search) | [Structured extraction](../README.md#structured-extraction) 6 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-19 |
| [jev-voice](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-voice) | [Structured extraction](../README.md#structured-extraction) 7 | `model-written` | `zh_machine` | — |
| [jev4pg](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev4pg) | [Structured extraction](../README.md#structured-extraction) 8 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-26 |
| [jevmem](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmem) | [Structured extraction](../README.md#structured-extraction) 9 | `model-written` | `zh_machine` | — |
| [jev-playground-deepdave98](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-playground-deepdave98) | [Structured extraction](../README.md#structured-extraction) 10 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-31 |
| [typesafe-workflowevals](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-workflowevals) | [Classification](../README.md#classification) 1 · [Support triage](../README.md#support-triage) 1 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-02 |
| [nimble](https://kydlikebtc.github.io/awesome-jev/?lang=en#nimble) | [ML feature extraction](../README.md#ml-feature-extraction) 2 | `model-written` | `zh_machine` | — |
| [jev-sees](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-sees) | [ML feature extraction](../README.md#ml-feature-extraction) 4 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-24 |
| [truffler](https://kydlikebtc.github.io/awesome-jev/?lang=en#truffler) | [ML feature extraction](../README.md#ml-feature-extraction) 5 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-30 |
| [wisp](https://kydlikebtc.github.io/awesome-jev/?lang=en#wisp) | [ML feature extraction](../README.md#ml-feature-extraction) 6 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-28 |
| [jev-flywheel](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-flywheel) | [ML feature extraction](../README.md#ml-feature-extraction) 7 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-19 |
| [jev-board-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-board-lab) | [ML feature extraction](../README.md#ml-feature-extraction) 8 | `model-written` | `zh_machine` | — |
| [jev-calibrated-narrative-coding](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-calibrated-narrative-coding) | [ML feature extraction](../README.md#ml-feature-extraction) 9 | `model-written` | `zh_machine` | — |
| [photo-ferret](https://kydlikebtc.github.io/awesome-jev/?lang=en#photo-ferret) | [ML feature extraction](../README.md#ml-feature-extraction) 10 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-16 |
| [docjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#docjev) | [Document triage](../README.md#document-triage) 1 | `model-written` | `zh_machine` | — |
| [formanator](https://kydlikebtc.github.io/awesome-jev/?lang=en#formanator) | [Document triage](../README.md#document-triage) 2 | `model-written` | `zh_machine` | — |
| [jevbox](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevbox) | [Document triage](../README.md#document-triage) 3 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-26 |
| [tax-doc-classifier](https://kydlikebtc.github.io/awesome-jev/?lang=en#tax-doc-classifier) | [Document triage](../README.md#document-triage) 5 | `model-written` | `zh_machine` | — |
| [doc-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#doc-router) | [Document triage](../README.md#document-triage) 6 | `model-written` | `zh_machine` | — |
| [jev-capability-atlas](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-capability-atlas) | [Document triage](../README.md#document-triage) 7 | `model-written` | `zh_machine` | — |
| [jevmory](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmory) | [Document triage](../README.md#document-triage) 8 | `model-written` | `zh_machine` | — |
| [pdf-race](https://kydlikebtc.github.io/awesome-jev/?lang=en#pdf-race) | [Document triage](../README.md#document-triage) 9 | `model-written` | `zh_machine` | — |
| [decision-first](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-first) | [Document triage](../README.md#document-triage) 10 | `model-written` | `zh_machine` | — |
| [tev1](https://kydlikebtc.github.io/awesome-jev/?lang=en#tev1) | [Support triage](../README.md#support-triage) 4 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-05 |
| [dspy-typesafeify](https://kydlikebtc.github.io/awesome-jev/?lang=en#dspy-typesafeify) | [Support triage](../README.md#support-triage) 5 | `upstream-description` | `zh_machine` | — |
| [jev-bigquery-cloudrun](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-bigquery-cloudrun) | [Support triage](../README.md#support-triage) 6 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-11 |
| [jev-demo-soyjorgepilo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-demo-soyjorgepilo) | [Support triage](../README.md#support-triage) 7 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-04 |
| [jevelry](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevelry) | [Support triage](../README.md#support-triage) 8 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-04 |
| [typesafe-playground](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-playground) | [Support triage](../README.md#support-triage) 10 | `upstream-description` | `zh_machine` | — |
| [gptcache](https://kydlikebtc.github.io/awesome-jev/?lang=en#gptcache) | [Content scoring](../README.md#content-scoring) 6 | `model-written` | `zh_machine` | — |
| [jev-seo-agricidaniel](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-seo-agricidaniel) | [Content scoring](../README.md#content-scoring) 8 | `model-written` | `zh_machine` | — |
| [beebots](https://kydlikebtc.github.io/awesome-jev/?lang=en#beebots) | [Content scoring](../README.md#content-scoring) 10 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-24 |
| [call-coach-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#call-coach-ai) | [Recommendation](../README.md#recommendation) 1 | `upstream-description` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-05 |
| [jev-internal-links](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-internal-links) | [Recommendation](../README.md#recommendation) 2 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-27 |
| [jev-linkmap](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-linkmap) | [Recommendation](../README.md#recommendation) 3 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-11-01 |
| [jev-trip](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-trip) | [Recommendation](../README.md#recommendation) 4 | `upstream-description-stale` | `zh_machine` | — |
| [playbook-sales-copilot](https://kydlikebtc.github.io/awesome-jev/?lang=en#playbook-sales-copilot) | [Recommendation](../README.md#recommendation) 5 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-18 |
| [1-million-emojis](https://kydlikebtc.github.io/awesome-jev/?lang=en#1-million-emojis) | [Recommendation](../README.md#recommendation) 6 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-10-24 |
| [arjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#arjev) | [Recommendation](../README.md#recommendation) 7 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-27 |
| [emoji-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#emoji-jev) | [Recommendation](../README.md#recommendation) 8 | `upstream-description` | `zh_machine` | — |
| [jev-job-matching](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-job-matching) | [Recommendation](../README.md#recommendation) 9 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-05 |
| [jev-v8](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-v8) | [Recommendation](../README.md#recommendation) 10 | `model-written` | `zh_machine` | [`model_read_on`](#model-read) 2026-12-23 |
| [system-one-adapter-python](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-adapter-python) | [Overview](../README.md#overview) 4 | — | — | unread |
| [typesafe-api-reference](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-api-reference) | [Overview](../README.md#overview) 6 | — | `zh_machine` | — |
| [typesafe-models](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-models) | [Overview](../README.md#overview) 7 | — | `zh_machine` | — |
| [typesafe-primitives](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-primitives) | [Overview](../README.md#overview) 8 | — | `zh_machine` | — |

<a id="examples-dir"></a>

## Evidence read from an examples directory · 证据取自 examples 目录

The cited file sits under an `examples/` or `example/` directory and the row does not record `evidence.kind`. An SDK's examples are often its clearest call site; a project's examples can also be all it has, and say little about how it uses Jev itself. The path cannot tell which.

引用的文件位于 `examples/` 或 `example/` 目录下，而该行没有记录 `evidence.kind`。SDK 的示例往往就是最清楚的调用点；但一个项目的示例也可能是它仅有的调用，说明不了它自己如何使用 Jev。单凭路径无法判断是哪一种。

To take a row off, read the file and set `evidence.kind`: `call-site` when it is the project's own use of Jev, `example-only` when it is only an example. Citing a better file from the project's own code instead also takes it off. A model that does either records its reading in `evidence.model_read_on`, never in `evidence.read_on`.

移出方法：读这个文件，然后设置 `evidence.kind`——它就是项目自身对 Jev 的使用时设为 `call-site`，只是示例时设为 `example-only`。改为引用项目自身代码中更合适的文件，也会让它移出。由模型来做时，把阅读记在 `evidence.model_read_on`，不要记在 `evidence.read_on`。

| Row · 行 | Kind · 类型 | Cited file · 引用的文件 | Matched · 匹配文本 |
| --- | --- | --- | --- |
| [agentgateway-guardrail](https://kydlikebtc.github.io/awesome-jev/?lang=en#agentgateway-guardrail) | `project` | [`examples/llm-guardrail-jev-openai/guardrail.ts`](https://github.com/agentgateway/agentgateway/blob/HEAD/examples/llm-guardrail-jev-openai/guardrail.ts) | `client.decisions.create` `type: "predicate"` `const threshold = 0.5` |
| [ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai) | `sdk` | [`examples/ai-functions/src/decide/typesafe-ai/basic.ts`](https://github.com/vercel/ai/blob/HEAD/examples/ai-functions/src/decide/typesafe-ai/basic.ts) | `typeSafeAi.decisionModel('jev-1.16.0')` |
| [celesto](https://kydlikebtc.github.io/awesome-jev/?lang=en#celesto) | `project` | [`examples/pr-review-jev/models.py`](https://github.com/CelestoAI/celesto/blob/HEAD/examples/pr-review-jev/models.py) | `api.typesafe.ai` `jev-latest` `/v1/systemone` |
| [conjevture](https://kydlikebtc.github.io/awesome-jev/?lang=en#conjevture) | `project` | [`examples/signal-workshop/provider.mjs`](https://github.com/nibzard/conjevture/blob/HEAD/examples/signal-workshop/provider.mjs) | `const response = await fetch("https://api.typesafe.ai/v1/systemone", {` `questions: buildQuestions(shift, questions),` |
| [cua-jev-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#cua-jev-use) | `project` | [`libs/cua-driver/examples/jev-use/python/jev_adapter.py`](https://github.com/trycua/cua/blob/HEAD/libs/cua-driver/examples/jev-use/python/jev_adapter.py) | `typesafe_sdk` `system_one` `choice` `Choice` |
| [decision-circuits](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-circuits) | `sdk` | [`examples/02_jev_backend.py`](https://github.com/Barneyjm/decision-circuits/blob/HEAD/examples/02_jev_backend.py) | `jev-latest` |
| [decision-models-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-models-lab) | `tutorial` | [`examples/hello-world/hello.mjs`](https://github.com/shashikantdev3/decision-models-lab/blob/HEAD/examples/hello-world/hello.mjs) | `const res = await fetch("https://openrouter.ai/api/alpha/decisions", {` `?? "typesafe/jev-1.14";` |
| [discern](https://kydlikebtc.github.io/awesome-jev/?lang=en#discern) | `project` | [`examples/headline.ts`](https://github.com/doeixd/discern/blob/HEAD/examples/headline.ts) | `jev-latest` `TypeSafeClient` |
| [dspy-typesafeify](https://kydlikebtc.github.io/awesome-jev/?lang=en#dspy-typesafeify) | `project` | [`examples/typesafe_dspy_ticket_triage/run_demo.py`](https://github.com/typesafeainate/dspy-typesafeify/blob/HEAD/examples/typesafe_dspy_ticket_triage/run_demo.py) | `typesafe_sdk` `system_one` `TypeSafeClient` |
| [example-confidence-gate](https://kydlikebtc.github.io/awesome-jev/?lang=en#example-confidence-gate) | `snippet` | [`examples/02-confidence-gate/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/02-confidence-gate/main.py) | `typesafe_sdk` `system_one` `Choice` |
| [example-fan-out](https://kydlikebtc.github.io/awesome-jev/?lang=en#example-fan-out) | `snippet` | [`examples/03-fan-out/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/03-fan-out/main.py) | `typesafe_sdk` `system_one` `Choice` `Noul` |
| [example-three-primitives](https://kydlikebtc.github.io/awesome-jev/?lang=en#example-three-primitives) | `snippet` | [`examples/01-three-primitives/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/01-three-primitives/main.py) | `typesafe_sdk` `system_one` `Choice` `Noul` |
| [example-tool-selection](https://kydlikebtc.github.io/awesome-jev/?lang=en#example-tool-selection) | `snippet` | [`examples/04-tool-selection/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/04-tool-selection/main.py) | `typesafe_sdk` `system_one` `Choice` `Noul` |
| [hunch-ts](https://kydlikebtc.github.io/awesome-jev/?lang=en#hunch-ts) | `sdk` | [`example/lib/hunch.ts`](https://github.com/carldaws/hunch-ts/blob/HEAD/example/lib/hunch.ts) | `url: "https://openrouter.ai/api/alpha/decisions",` `model: "typesafe/jev-1.13",` |
| [jev-cookbook](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cookbook) | `tutorial` | [`examples/01-customer-support-triage/triage.py`](https://github.com/paramjeetn/jev-cookbook/blob/HEAD/examples/01-customer-support-triage/triage.py) | `api.typesafe.ai` `typesafe/jev` `jev-latest` |
| [jev-expert](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-expert) | `plugin` | [`examples/JevClient.java`](https://github.com/slashdaemon/jev-expert/blob/HEAD/examples/JevClient.java) | `private static final String DEFAULT_BASE_URL = "https://api.typesafe.ai";` `HttpRequest.newBuilder(URI.create(baseUrl + "/v1/systemone"))` |
| [jev-guide](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-guide) | `tutorial` | [`examples/router/router.ts`](https://github.com/thenetworkchuck/jev-guide/blob/HEAD/examples/router/router.ts) | `const res = await fetch("https://api.typesafe.ai/v1/systemone", {` `body: JSON.stringify({ model: "jev-latest", state: prompt, questions: QUESTION }),` `type: "choice",` |
| [jev-harness-typesafeai](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness-typesafeai) | `project` | [`examples/host/jev-choice.ts`](https://github.com/TypeSafeAI/jev-harness/blob/HEAD/examples/host/jev-choice.ts) | `api.typesafe.ai` `/v1/systemone` |
| [jev-recipes](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-recipes) | `project` | [`examples/checkers/ai.mjs`](https://github.com/agencyenterprise/jev-recipes/blob/HEAD/examples/checkers/ai.mjs) | `@typesafe-ai/sdk` `TypeSafeClient` |
| [jev-skills-laguagu](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skills-laguagu) | `plugin` | [`examples/decisions/run.mjs`](https://github.com/laguagu/jev-skills/blob/HEAD/examples/decisions/run.mjs) | `@typesafe-ai/sdk` `systemOne` `TypeSafeClient` |
| [jevlang-timmikeladze](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlang-timmikeladze) | `sdk` | [`examples/entity-alignment.js`](https://github.com/TimMikeladze/JevLang/blob/HEAD/examples/entity-alignment.js) | `jev-1.14` |
| [metacog](https://kydlikebtc.github.io/awesome-jev/?lang=en#metacog) | `project` | [`examples/jev_best_of_n.py`](https://github.com/ItIsCuthNotCup/MetaCog/blob/HEAD/examples/jev_best_of_n.py) | `api.typesafe.ai` |
| [openrouter-jev-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#openrouter-jev-mcp) | `plugin` | [`examples/demo_typesafe_sdk.py`](https://github.com/ctmx/openrouter-jev-mcp/blob/HEAD/examples/demo_typesafe_sdk.py) | `typesafe_sdk` `system_one` `TypeSafeClient` |
| [probabilitybench](https://kydlikebtc.github.io/awesome-jev/?lang=en#probabilitybench) | `benchmark` | [`examples/decision_models.py`](https://github.com/ishida-lab/probabilitybench/blob/HEAD/examples/decision_models.py) | `DEFAULT_MODELS = ("typesafe/jev-1.13", "perplexity/pplx-decider-v1.1-27b", "openai/gpt-6-luna-decisions")` `futures = {pool.submit(openrouter.create_decision, job[3], key): job for job in rest}` |
| [public-browser](https://kydlikebtc.github.io/awesome-jev/?lang=en#public-browser) | `plugin` | [`examples/jev-loop.mjs`](https://github.com/Silbercue/public-browser/blob/HEAD/examples/jev-loop.mjs) | `typesafe-ai/jev` |
| [s1cogbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1cogbench) | `benchmark` | [`examples/templates/decision_api_choice.py`](https://github.com/dengzhe-hou/CogJev/blob/HEAD/examples/templates/decision_api_choice.py) | `typesafe/jev-1.14` `https://openrouter.ai/api/alpha/decisions` `answer.get('type') != 'choice'` |
| [spring-ai-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#spring-ai-typesafe) | `integration` | [`examples/src/main/java/org/springaicommunity/typesafe/demo/JevQuickstart.java`](https://github.com/spring-ai-community/spring-ai-typesafe/blob/HEAD/examples/src/main/java/org/springaicommunity/typesafe/demo/JevQuickstart.java) | `systemOne` `TypeSafeClient` `Noul` `choice` |
| [typesafe-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ai) | `sdk` | [`examples/tsg/main.rs`](https://github.com/Twister915/typesafe-ai/blob/HEAD/examples/tsg/main.rs) | `api.typesafe.ai` `jev-latest` |
| [typesafeai-dotnet-sdk](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafeai-dotnet-sdk) | `sdk` | [`examples/TypeSafe.BureauOfBadIdeas/Program.cs`](https://github.com/saibimajdi/typesafeai-dotnet-sdk/blob/HEAD/examples/TypeSafe.BureauOfBadIdeas/Program.cs) | `TypeSafeClient` |
| [using-typesafe-and-pinecone](https://kydlikebtc.github.io/awesome-jev/?lang=en#using-typesafe-and-pinecone) | `project` | [`examples/nli-reranking/src/lib/rerank-typesafe.ts`](https://github.com/pinecone-io/using-typesafe-and-pinecone/blob/HEAD/examples/nli-reranking/src/lib/rerank-typesafe.ts) | `import { TypeSafeClient, noul } from "@typesafe-ai/sdk";` `const res = await typesafe().systemOne({` |

<a id="single-model-name"></a>

## Evidence resting on one model name or the API host · 证据只靠一个模型名或 API 主机

The only string in `evidence.matched` is one of `jev-latest`, `typesafe-ai/jev`, `typesafe/jev`, `api.typesafe.ai`, or a pinned model version (`jev-` and a version number). Any file that configures Jev contains one of them (a settings file, a pricing table, a model list) whether or not it calls the API, so the weekly text check can keep passing after the call itself is gone.

`evidence.matched` 里唯一的字符串是 `jev-latest`, `typesafe-ai/jev`, `typesafe/jev`, `api.typesafe.ai` 之一，或一个固定的模型版本号（`jev-` 加版本号）。任何配置 Jev 的文件都会包含它们（设置文件、价格表、模型列表），不论是否真的调用 API；所以即使调用本身已经删除，每周的文本检查也可能继续通过。

To take a row off, add a second string from the call itself (an import, the method called, a question type) to `evidence.matched`, then run `python3 scripts/verify_claims.py --only <slug>` to confirm the file holds every string. A model that does this records its reading in `evidence.model_read_on`, never in `evidence.read_on`.

移出方法：从调用本身再取一个字符串（import、被调用的方法、问题类型）加入 `evidence.matched`，然后运行 `python3 scripts/verify_claims.py --only <slug>`，确认文件含有每一个字符串。由模型来做时，把阅读记在 `evidence.model_read_on`，不要记在 `evidence.read_on`。

| Row · 行 | Kind · 类型 | Cited file · 引用的文件 | Matched · 匹配文本 |
| --- | --- | --- | --- |
| [bes-kelime-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#bes-kelime-jev) | `project` | [`src/jev.ts`](https://github.com/mahmut-gundogdu/bes-kelime-jev/blob/HEAD/src/jev.ts) | `typesafe-ai/jev` |
| [cua-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#cua-jev) | `project` | [`src/cua_jev/cost.py`](https://github.com/ZJU-REAL/CUA-JEV/blob/HEAD/src/cua_jev/cost.py) | `jev-1.13` |
| [decide-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#decide-mcp) | `sdk` | [`src/config.ts`](https://github.com/dakdevs/decide-mcp/blob/HEAD/src/config.ts) | `typesafe-ai/jev` |
| [decision-circuits](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-circuits) | `sdk` | [`examples/02_jev_backend.py`](https://github.com/Barneyjm/decision-circuits/blob/HEAD/examples/02_jev_backend.py) | `jev-latest` |
| [dinostomp](https://kydlikebtc.github.io/awesome-jev/?lang=en#dinostomp) | `project` | [`audits/xstest-refusal-guards/compare.py`](https://github.com/collapseindex/dinostomp/blob/HEAD/audits/xstest-refusal-guards/compare.py) | `jev-latest` |
| [dsh-jev-buberlo](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-buberlo) | `plugin` | [`packages/dsh-jev/src/config.ts`](https://github.com/buberlo/dsh-jev/blob/HEAD/packages/dsh-jev/src/config.ts) | `jev-latest` |
| [dsh-plugin-jev-effort-selector](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-plugin-jev-effort-selector) | `plugin` | [`lib/client.js`](https://github.com/justhalfbit/dsh-plugin-jev-effort-selector/blob/HEAD/lib/client.js) | `jev-latest` |
| [eutrya](https://kydlikebtc.github.io/awesome-jev/?lang=en#eutrya) | `project` | [`bin/eutrya.mjs`](https://github.com/hellozenstrategist-lab/eutrya/blob/HEAD/bin/eutrya.mjs) | `typesafe-ai/jev` |
| [flue-jev-demo](https://kydlikebtc.github.io/awesome-jev/?lang=en#flue-jev-demo) | `project` | [`src/flue-jev.ts`](https://github.com/matthewp/flue-jev-demo/blob/HEAD/src/flue-jev.ts) | `typesafe/jev` |
| [go-system-one](https://kydlikebtc.github.io/awesome-jev/?lang=en#go-system-one) | `sdk` | [`docs/benchmarks/data/jevbench-public-20260923/protocol/aggregate.py`](https://github.com/rcarmo/go-system-one/blob/HEAD/docs/benchmarks/data/jevbench-public-20260923/protocol/aggregate.py) | `jev-1.13` |
| [instruct-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#instruct-jev) | `project` | [`DeckerGUI_JEV-CorpusDGUI/build_instruct_jev.py`](https://github.com/ctaxnagomi/instruct-jev/blob/HEAD/DeckerGUI_JEV-CorpusDGUI/build_instruct_jev.py) | `jev-latest` |
| [jev-ai-sdk-form-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ai-sdk-form-router) | `project` | [`components/routing-result.tsx`](https://github.com/vercel-labs/jev-ai-sdk-form-router/blob/HEAD/components/routing-result.tsx) | `typesafe-ai/jev` |
| [jev-align-caiovicentino](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-align-caiovicentino) | `project` | [`src/jev.mjs`](https://github.com/caiovicentino/jev-align/blob/HEAD/src/jev.mjs) | `typesafe-ai/jev` |
| [jev-autopilot](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-autopilot) | `project` | [`server/pilot.ts`](https://github.com/arielweinberger/jev-autopilot/blob/HEAD/server/pilot.ts) | `jev-latest` |
| [jev-bot-bl888m](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-bot-bl888m) | `project` | [`jev_bot/jev.py`](https://github.com/bl888m/jev-bot/blob/HEAD/jev_bot/jev.py) | `api.typesafe.ai` |
| [jev-browser](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-browser) | `project` | [`src/index.ts`](https://github.com/jkudish/jev-browser/blob/HEAD/src/index.ts) | `jev-latest` |
| [jev-browser-openqa-cn](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-browser-openqa-cn) | `plugin` | [`src/jev.ts`](https://github.com/openqa-cn/jev-browser/blob/HEAD/src/jev.ts) | `jev-latest` |
| [jev-calculator](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-calculator) | `project` | [`shared/protocol.ts`](https://github.com/pc418/jev-calculator/blob/HEAD/shared/protocol.ts) | `jev-1.13` |
| [jev-carryforward](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-carryforward) | `plugin` | [`src/gateway.ts`](https://github.com/dharun-cohere/jev-carryforward/blob/HEAD/src/gateway.ts) | `typesafe-ai/jev` |
| [jev-code](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-code) | `plugin` | [`integrations/opencode/jev.ts`](https://github.com/FrancoisChastel/jev-code/blob/HEAD/integrations/opencode/jev.ts) | `jev-latest` |
| [jev-compaction](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-compaction) | `project` | [`hermes-compact.mjs`](https://github.com/picaye/jev-compaction/blob/HEAD/hermes-compact.mjs) | `jev-latest` |
| [jev-dev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dev) | `project` | [`scripts/probe-jev.ts`](https://github.com/n-yokomachi/jev-dev/blob/HEAD/scripts/probe-jev.ts) | `typesafe-ai/jev` |
| [jev-document-classification](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-document-classification) | `project` | [`server/classification-cache.ts`](https://github.com/Charlyhno-eng/jev-document-classification/blob/HEAD/server/classification-cache.ts) | `typesafe-ai/jev` |
| [jev-does-not-play-dice](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-does-not-play-dice) | `benchmark` | [`src/run.mjs`](https://github.com/KantaHayashiAI/jev-does-not-play-dice/blob/HEAD/src/run.mjs) | `typesafe-ai/jev` |
| [jev-eval-shogo-nfrealmusic](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-eval-shogo-nfrealmusic) | `benchmark` | [`src/jev.ts`](https://github.com/Shogo-nfrealmusic/jev-eval/blob/HEAD/src/jev.ts) | `typesafe-ai/jev` |
| [jev-feels](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-feels) | `project` | [`lib/jev/client.rb`](https://github.com/Qew7/jev-feels/blob/HEAD/lib/jev/client.rb) | `jev-latest` |
| [jev-grug](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-grug) | `project` | [`lib/jev.ts`](https://github.com/mkotlikov/jev-grug/blob/HEAD/lib/jev.ts) | `jev-latest` |
| [jev-harness](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness) | `project` | [`demos/proof/row-filter/run.ts`](https://github.com/AntonioCoppe/jev-harness/blob/HEAD/demos/proof/row-filter/run.ts) | `jev-latest` |
| [jev-java-gudcks0305](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-java-gudcks0305) | `sdk` | [`jev-cloudflare/src/main/java/io/github/gudcks0305/jev/cloudflare/CloudflareJevClient.java`](https://github.com/gudcks/jev-java/blob/HEAD/jev-cloudflare/src/main/java/io/github/gudcks0305/jev/cloudflare/CloudflareJevClient.java) | `typesafe/jev` |
| [jev-jp-address](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-jp-address) | `sdk` | [`src/jev.ts`](https://github.com/smasato/jev-jp-address/blob/HEAD/src/jev.ts) | `jev-latest` |
| [jev-mail](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mail) | `plugin` | [`src/common/jev.js`](https://github.com/muhammedilyasy/jev-mail/blob/HEAD/src/common/jev.js) | `jev-1.13` |
| [jev-model-router-az9713](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-model-router-az9713) | `project` | [`probe.mjs`](https://github.com/az9713/jev-model-router/blob/HEAD/probe.mjs) | `typesafe-ai/jev` |
| [jev-ood-calibration](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ood-calibration) | `benchmark` | [`scripts/jev_eval.mjs`](https://github.com/scienthoon/jev-ood-calibration/blob/HEAD/scripts/jev_eval.mjs) | `typesafe-ai/jev` |
| [jev-paint](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-paint) | `project` | [`web/jev.mjs`](https://github.com/achimala/jev-paint/blob/HEAD/web/jev.mjs) | `jev-latest` |
| [jev-playground-hegargarcia](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-playground-hegargarcia) | `benchmark` | [`src/app/api/connect-four/move/route.ts`](https://github.com/hegargarcia/jev-playground/blob/HEAD/src/app/api/connect-four/move/route.ts) | `typesafe-ai/jev` |
| [jev-pong](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-pong) | `project` | [`lib/compare/compare-models.ts`](https://github.com/ably-labs/jev-pong/blob/HEAD/lib/compare/compare-models.ts) | `typesafe-ai/jev` |
| [jev-report](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-report) | `project` | [`figs.py`](https://github.com/HackSing/jev-report/blob/HEAD/figs.py) | `jev-1.13` |
| [jev-subtitle-translator](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-subtitle-translator) | `project` | [`src/jev_subtitle_translator/cli.py`](https://github.com/GeekLinkDev/jev-subtitle-translator/blob/HEAD/src/jev_subtitle_translator/cli.py) | `typesafe/jev` |
| [jev-tool-permissions](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-tool-permissions) | `sdk` | [`src/types.ts`](https://github.com/NicolasMontone/jev-tool-permissions/blob/HEAD/src/types.ts) | `typesafe-ai/jev` |
| [jev-tool-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-tool-router) | `plugin` | [`scripts/setup-codex.mjs`](https://github.com/jackbarunz/jev-tool-router/blob/HEAD/scripts/setup-codex.mjs) | `typesafe-ai/jev` |
| [jev-trader](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-trader) | `project` | [`src/config.ts`](https://github.com/jarrodwatts/jev-trader/blob/HEAD/src/config.ts) | `jev-latest` |
| [jev-tree](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-tree) | `project` | [`benchmarks/run.mjs`](https://github.com/reachjalil/jev-tree/blob/HEAD/benchmarks/run.mjs) | `typesafe-ai/jev` |
| [jevgate](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgate) | `project` | [`src/provider.rs`](https://github.com/Tech-Byte-Frontier/jevgate/blob/HEAD/src/provider.rs) | `api.typesafe.ai` |
| [jevgraph](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgraph) | `project` | [`src/jevgraph/benchmark.py`](https://github.com/chenmingtang830/jevgraph/blob/HEAD/src/jevgraph/benchmark.py) | `typesafe-ai/jev` |
| [jevlang-timmikeladze](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlang-timmikeladze) | `sdk` | [`examples/entity-alignment.js`](https://github.com/TimMikeladze/JevLang/blob/HEAD/examples/entity-alignment.js) | `jev-1.14` |
| [jevlogs](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlogs) | `project` | [`benchmarks/pager/run-jev-v2.mjs`](https://github.com/reachjalil/jevlogs/blob/HEAD/benchmarks/pager/run-jev-v2.mjs) | `typesafe-ai/jev` |
| [jevloop](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevloop) | `project` | [`bench/compare.ts`](https://github.com/zjunlp/JevLoop/blob/HEAD/bench/compare.ts) | `api.typesafe.ai` |
| [jevmory](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmory) | `project` | [`jevmory/cli.py`](https://github.com/romiluz13/jevmory/blob/HEAD/jevmory/cli.py) | `api.typesafe.ai` |
| [jevocks](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevocks) | `project` | [`src/lib/classify.ts`](https://github.com/unicodeveloper/jevocks/blob/HEAD/src/lib/classify.ts) | `typesafe-ai/jev` |
| [jevtape](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevtape) | `project` | [`src/main/java/io/jevtape/cassette/RecordedRequest.java`](https://github.com/Hugo-DDT/JevTape/blob/HEAD/src/main/java/io/jevtape/cassette/RecordedRequest.java) | `jev-latest` |
| [json-render](https://kydlikebtc.github.io/awesome-jev/?lang=en#json-render) | `project` | [`apps/web/lib/jev/compose.ts`](https://github.com/vercel-labs/json-render/blob/HEAD/apps/web/lib/jev/compose.ts) | `typesafe-ai/jev` |
| [kody](https://kydlikebtc.github.io/awesome-jev/?lang=en#kody) | `plugin` | [`packages/worker/src/mcp/tools/search-jev-rerank.ts`](https://github.com/kody-hq/kody/blob/HEAD/packages/worker/src/mcp/tools/search-jev-rerank.ts) | `typesafe/jev` |
| [metacog](https://kydlikebtc.github.io/awesome-jev/?lang=en#metacog) | `project` | [`examples/jev_best_of_n.py`](https://github.com/ItIsCuthNotCup/MetaCog/blob/HEAD/examples/jev_best_of_n.py) | `api.typesafe.ai` |
| [oko](https://kydlikebtc.github.io/awesome-jev/?lang=en#oko) | `plugin` | [`scripts/benchmark-public/replay/replay.py`](https://github.com/bartlomein/oko/blob/HEAD/scripts/benchmark-public/replay/replay.py) | `jev-1.13` |
| [open-spark-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#open-spark-jev) | `project` | [`open_spark_jev/eval/speed_vs_generation.py`](https://github.com/abhishek085/open-spark-jev/blob/HEAD/open_spark_jev/eval/speed_vs_generation.py) | `jev-latest` |
| [padflow-jev-evals](https://kydlikebtc.github.io/awesome-jev/?lang=en#padflow-jev-evals) | `benchmark` | [`scripts/run_baseline.py`](https://github.com/zsavage8/padflow-jev-evals/blob/HEAD/scripts/run_baseline.py) | `api.typesafe.ai` |
| [pagegrade](https://kydlikebtc.github.io/awesome-jev/?lang=en#pagegrade) | `project` | [`lib/jev.ts`](https://github.com/kitze/pagegrade/blob/HEAD/lib/jev.ts) | `typesafe-ai/jev` |
| [pg-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#pg-typesafe) | `plugin` | [`sql/typesafe.sql`](https://github.com/giuliosmall/pg_typesafe/blob/HEAD/sql/typesafe.sql) | `jev-latest` |
| [pi-jev-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-jev-router) | `project` | [`index.ts`](https://github.com/mejiasd3v/pi-jev-router/blob/HEAD/index.ts) | `typesafe-ai/jev` |
| [plugins](https://kydlikebtc.github.io/awesome-jev/?lang=en#plugins) | `plugin` | [`plugins/jev-browser/src/jev-model.ts`](https://github.com/cline/plugins/blob/HEAD/plugins/jev-browser/src/jev-model.ts) | `typesafe-ai/jev` |
| [profanity-checker](https://kydlikebtc.github.io/awesome-jev/?lang=en#profanity-checker) | `project` | [`src/endpoints/profanityCheck.ts`](https://github.com/4rays/profanity-checker/blob/HEAD/src/endpoints/profanityCheck.ts) | `typesafe/jev` |
| [public-browser](https://kydlikebtc.github.io/awesome-jev/?lang=en#public-browser) | `plugin` | [`examples/jev-loop.mjs`](https://github.com/Silbercue/public-browser/blob/HEAD/examples/jev-loop.mjs) | `typesafe-ai/jev` |
| [robo-harness](https://kydlikebtc.github.io/awesome-jev/?lang=en#robo-harness) | `project` | [`apps/server/src/decision/jev.ts`](https://github.com/grmkris/robo-harness/blob/HEAD/apps/server/src/decision/jev.ts) | `typesafe-ai/jev` |
| [search-function-test](https://kydlikebtc.github.io/awesome-jev/?lang=en#search-function-test) | `project` | [`htr-hero/src/lib/typesafeSearch.js`](https://github.com/Shifros/Search-Function-Test/blob/HEAD/htr-hero/src/lib/typesafeSearch.js) | `jev-latest` |
| [secondlayer](https://kydlikebtc.github.io/awesome-jev/?lang=en#secondlayer) | `project` | [`scripts/ops/jev-fault-triage.ts`](https://github.com/ryanwaits/secondlayer/blob/HEAD/scripts/ops/jev-fault-triage.ts) | `typesafe-ai/jev` |
| [shady-town](https://kydlikebtc.github.io/awesome-jev/?lang=en#shady-town) | `project` | [`lib/shady_town/evaluator.rb`](https://github.com/tpaulshippy/shady-town/blob/HEAD/lib/shady_town/evaluator.rb) | `jev-latest` |
| [super-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#super-jev) | `project` | [`skills/super-jev/superjev.py`](https://github.com/Kevthetech143/super-jev/blob/HEAD/skills/super-jev/superjev.py) | `jev-1.13` |
| [tripwire](https://kydlikebtc.github.io/awesome-jev/?lang=en#tripwire) | `integration` | [`src/judge/jev.ts`](https://github.com/noelzappy/tripwire/blob/HEAD/src/judge/jev.ts) | `jev-latest` |
| [typesafe-playground-typesafeai](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-playground-typesafeai) | `project` | [`lib/callJev.ts`](https://github.com/TypeSafeAI/typesafe-playground/blob/HEAD/lib/callJev.ts) | `jev-latest` |
| [typesafe-ui](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ui) | `project` | [`apps/web/components/demos.tsx`](https://github.com/TypeSafeAI/typesafe-ui/blob/HEAD/apps/web/components/demos.tsx) | `jev-latest` |
| [wakegate](https://kydlikebtc.github.io/awesome-jev/?lang=en#wakegate) | `project` | [`src/index.ts`](https://github.com/shitianfang/wakegate/blob/HEAD/src/index.ts) | `typesafe-ai/jev` |
| [yoshi](https://kydlikebtc.github.io/awesome-jev/?lang=en#yoshi) | `plugin` | [`benchmarks/jev-calibrate.ts`](https://github.com/compozy/yoshi/blob/HEAD/benchmarks/jev-calibrate.ts) | `typesafe-ai/jev` |

<a id="tool-selection-broad-words"></a>

## Tool selection resting on words the keyword rules no longer count · 工具选择只靠关键词规则已不再计入的词

The row carries `tool-selection`, and the keyword rules suggest it for the row's summary and title only as they stood until 2026-09-27. They then counted "control", "harness" and "screen" on their own, and "robot", "autonomous" and "drive" with no word for deciding or acting beside them; the rules in `scripts/classify.py` no longer do. The bulk passes took the rules' patterns, so a row here may never have been read against tool-selection, or a person may have agreed with it without recording so. The rules read a project's GitHub description at discovery; the summary stands in for it here.

该行带有 `tool-selection`，而关键词规则只有按 2026-09-27 之前的写法才会从它的摘要和标题建议这个模式。当时的规则单凭 "control"、"harness"、"screen" 就算数，"robot"、"autonomous"、"drive" 旁边没有表示决定或动作的词也算数；`scripts/classify.py` 里现在的规则不再这样。批量收录时直接采用了规则给出的模式，所以这里的行可能从未有人对照 tool-selection 读过，也可能有人读过并同意，只是没有记录。规则在发现阶段读的是项目的 GitHub 描述；这里以摘要代替。

To take a row off, read the project against [`tool-selection`](patterns.md#tool-selection). If nothing in it decides which tool or action comes next, replace `tool-selection` in `patterns` with the pattern it does show, or with `overview`. Either way, set `patterns_reviewed` to the date you read it; that alone takes off a row whose `tool-selection` was right. A model that reads it sets `patterns_model_read_on` instead, which moves the row to [Read or written by a model](#model-read).

移出方法：对照 [`tool-selection`](patterns.md#tool-selection) 阅读该项目。如果其中没有任何东西在决定下一步调用哪个工具或采取哪个动作，就把 `patterns` 里的 `tool-selection` 换成它实际体现的模式，或换成 `overview`。无论哪种情况，都把阅读日期写入 `patterns_reviewed`；`tool-selection` 本来就对的行，只写这个日期也会移出。由模型阅读时改写 `patterns_model_read_on`，该行会移到[模型读过或撰写](#model-read)一节。

| Row · 行 | Stars · 星标 | Patterns in the row · 该行的模式 | Suggested until 2026-09-27 · 2026-09-27 之前的建议 | Suggested now · 现在的建议 |
| --- | --- | --- | --- | --- |
| [reticle](https://kydlikebtc.github.io/awesome-jev/?lang=en#reticle) | ★1k+ | `output-validation` `tool-selection` | `tool-selection` `output-validation` `content-scoring` | `output-validation` `content-scoring` |
| [agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#agent) | ★100+ | `tool-selection` | `tool-selection` | `overview` |
| [dsh-jev-luobosibing2](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-luobosibing2) | ★100+ | `tool-selection` `search-ranking` `context-compaction` `output-validation` `safety-gating` | `search-ranking` `tool-selection` `output-validation` | `search-ranking` `output-validation` `content-scoring` |
| [herdr-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#herdr-jev) | ★100+ | `model-routing` `tool-selection` `output-validation` | `tool-selection` `safety-gating` `output-validation` | `safety-gating` `output-validation` `content-scoring` |
| [jev-plays-pokemon-red-christianmat](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-plays-pokemon-red-christianmat) | ★100+ | `tool-selection` | `tool-selection` `safety-gating` | `safety-gating` |
| [jev-dsh-decision](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dsh-decision) | ★100+ | `tool-selection` | `tool-selection` | `overview` |
| [jevharness](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevharness) | ★100+ | `tool-selection` | `tool-selection` `content-scoring` | `content-scoring` |
| [macbrow](https://kydlikebtc.github.io/awesome-jev/?lang=en#macbrow) | ★100+ | `tool-selection` | `tool-selection` `output-validation` `human-escalation` | `output-validation` `human-escalation` |
| [systemoneharness](https://kydlikebtc.github.io/awesome-jev/?lang=en#systemoneharness) | ★100+ | `tool-selection` | `tool-selection` | `overview` |
| [azdaja](https://kydlikebtc.github.io/awesome-jev/?lang=en#azdaja) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [discern](https://kydlikebtc.github.io/awesome-jev/?lang=en#discern) | ★10+ | `tool-selection` `human-escalation` | `tool-selection` `human-escalation` | `human-escalation` |
| [dsh-jev-buberlo](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-buberlo) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [dsh-jev-zhangxaochen](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-zhangxaochen) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [eutrya](https://kydlikebtc.github.io/awesome-jev/?lang=en#eutrya) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [harness-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#harness-router) | ★10+ | `tool-selection` | `tool-selection` `human-escalation` | `human-escalation` |
| [hearth-jev-rental-search](https://kydlikebtc.github.io/awesome-jev/?lang=en#hearth-jev-rental-search) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [jcr](https://kydlikebtc.github.io/awesome-jev/?lang=en#jcr) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [jev-autopilot](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-autopilot) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [jev-cua](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cua) | ★10+ | `tool-selection` `output-validation` | `tool-selection` `output-validation` | `output-validation` |
| [jev-harness](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness) | ★10+ | `tool-selection` `safety-gating` `human-escalation` | `tool-selection` `safety-gating` `human-escalation` | `safety-gating` `human-escalation` |
| [jev-harness-typesafeai](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness-typesafeai) | ★10+ | `tool-selection` | `tool-selection` `document-triage` | `document-triage` |
| [jev-libero](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-libero) | ★10+ | `tool-selection` `output-validation` | `tool-selection` `output-validation` | `output-validation` |
| [jev-mobile](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mobile) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [jevagentharness](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevagentharness) | ★10+ | `model-routing` `tool-selection` `safety-gating` | `tool-selection` `safety-gating` | `safety-gating` |
| [jevalyn](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevalyn) | ★10+ | `tool-selection` `content-scoring` `human-escalation` | `tool-selection` `content-scoring` `human-escalation` | `content-scoring` `human-escalation` |
| [jevdo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevdo) | ★10+ | `tool-selection` `model-routing` | `tool-selection` `output-validation` | `output-validation` |
| [jevgpt](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgpt) | ★10+ | `tool-selection` `content-scoring` | `tool-selection` `content-scoring` | `content-scoring` |
| [jevlight](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlight) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [jevloop-parkavenue9639](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevloop-parkavenue9639) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [jevscape](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevscape) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [live-jev-okinaaudio](https://kydlikebtc.github.io/awesome-jev/?lang=en#live-jev-okinaaudio) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [mario-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#mario-jev) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [robojev](https://kydlikebtc.github.io/awesome-jev/?lang=en#robojev) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [smartmoney-cub](https://kydlikebtc.github.io/awesome-jev/?lang=en#smartmoney-cub) | ★10+ | `tool-selection` `output-validation` `content-scoring` | `tool-selection` `output-validation` `content-scoring` | `output-validation` `content-scoring` |
| [super-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#super-jev) | ★10+ | `tool-selection` | `tool-selection` | `overview` |
| [agi-jev-containment](https://kydlikebtc.github.io/awesome-jev/?lang=en#agi-jev-containment) |  | `classification` `tool-selection` `safety-gating` | `classification` `tool-selection` `safety-gating` | `classification` `safety-gating` `human-escalation` |
| [astra-jev-new-vegas](https://kydlikebtc.github.io/awesome-jev/?lang=en#astra-jev-new-vegas) |  | `tool-selection` | `tool-selection` | `overview` |
| [casse-brique-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#casse-brique-typesafe) |  | `tool-selection` | `tool-selection` | `overview` |
| [convoy](https://kydlikebtc.github.io/awesome-jev/?lang=en#convoy) |  | `tool-selection` `output-validation` | `tool-selection` `output-validation` `intent-routing` | `output-validation` `intent-routing` |
| [deepseek-harness-jev-pre-compaction](https://kydlikebtc.github.io/awesome-jev/?lang=en#deepseek-harness-jev-pre-compaction) |  | `tool-selection` `context-compaction` | `tool-selection` `context-compaction` | `context-compaction` |
| [dsh-jev-prune](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-prune) |  | `tool-selection` `content-scoring` `context-compaction` | `tool-selection` `content-scoring` `context-compaction` | `content-scoring` `context-compaction` `document-triage` |
| [dsh-jev-verify](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-verify) |  | `tool-selection` `output-validation` `content-scoring` | `tool-selection` `output-validation` `content-scoring` | `output-validation` `content-scoring` |
| [fast-compaction-dsh](https://kydlikebtc.github.io/awesome-jev/?lang=en#fast-compaction-dsh) |  | `tool-selection` `context-compaction` | `tool-selection` `context-compaction` | `context-compaction` |
| [flightbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#flightbench) |  | `tool-selection` | `classification` `tool-selection` | `classification` |
| [gg-friggin-ez](https://kydlikebtc.github.io/awesome-jev/?lang=en#gg-friggin-ez) |  | `tool-selection` | `tool-selection` | `overview` |
| [harnessjevbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#harnessjevbench) |  | `tool-selection` | `tool-selection` | `overview` |
| [home-assistant-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#home-assistant-typesafe) |  | `intent-routing` `tool-selection` | `classification` `tool-selection` `content-scoring` | `classification` `content-scoring` `intent-routing` |
| [hsom](https://kydlikebtc.github.io/awesome-jev/?lang=en#hsom) |  | `tool-selection` `safety-gating` | `tool-selection` | `overview` |
| [jev-harness-apixly-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness-apixly-ai) |  | `tool-selection` | `tool-selection` `output-validation` `content-scoring` | `output-validation` `content-scoring` `context-compaction` |
| [jev-voice-computer-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-voice-computer-use) |  | `tool-selection` | `tool-selection` | `overview` |
| [jev-agent-design-with-topk-logits-choices](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-design-with-topk-logits-choices) |  | `tool-selection` | `tool-selection` `content-scoring` | `content-scoring` |
| [jev-agent-skill](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-skill) |  | `classification` `tool-selection` `output-validation` | `classification` `tool-selection` `output-validation` | `classification` `output-validation` `content-scoring` |
| [jev-behavior-study](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-behavior-study) |  | `tool-selection` `output-validation` | `tool-selection` `output-validation` | `output-validation` |
| [jev-certify](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-certify) |  | `tool-selection` `safety-gating` `content-scoring` | `tool-selection` `safety-gating` `content-scoring` | `safety-gating` `content-scoring` `human-escalation` |
| [jev-codex-pilot](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-codex-pilot) |  | `model-routing` `tool-selection` | `model-routing` `tool-selection` | `model-routing` |
| [jev-for-engineers](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-for-engineers) |  | `classification` `tool-selection` `output-validation` | `classification` `tool-selection` `output-validation` | `classification` `output-validation` `data-extraction` |
| [jev-harness-talya1412](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness-talya1412) |  | `safety-gating` `tool-selection` `model-routing` | `search-ranking` `tool-selection` `safety-gating` | `search-ranking` `safety-gating` `output-validation` |
| [jev-harness-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness-router) |  | `model-routing` `tool-selection` | `model-routing` `tool-selection` | `model-routing` |
| [jev-layer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-layer) |  | `tool-selection` `document-triage` | `tool-selection` `document-triage` | `document-triage` |
| [jev-llm-router-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-llm-router-benchmark) |  | `tool-selection` `content-scoring` | `tool-selection` `content-scoring` | `content-scoring` |
| [jev-mahjong-bench](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mahjong-bench) |  | `tool-selection` | `tool-selection` `safety-gating` `human-escalation` | `safety-gating` `human-escalation` |
| [jev-model-tokengate](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-model-tokengate) |  | `tool-selection` `safety-gating` | `tool-selection` `safety-gating` | `safety-gating` |
| [jev-physical-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-physical-ai) |  | `tool-selection` | `tool-selection` | `overview` |
| [jev-plays](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-plays) |  | `tool-selection` | `tool-selection` | `overview` |
| [jev-robotics-demo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-robotics-demo) |  | `tool-selection` | `tool-selection` | `overview` |
| [jev-routing](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-routing) |  | `tool-selection` | `tool-selection` | `overview` |
| [jev-voice-control](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-voice-control) |  | `tool-selection` | `tool-selection` | `overview` |
| [jev-windows-voice](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-windows-voice) |  | `tool-selection` | `tool-selection` | `overview` |
| [jevdroid](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevdroid) |  | `tool-selection` | `tool-selection` | `overview` |
| [jevonly](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevonly) |  | `tool-selection` | `tool-selection` | `overview` |
| [jevris](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevris) |  | `tool-selection` `output-validation` | `tool-selection` `safety-gating` `output-validation` | `safety-gating` `output-validation` |
| [mobile-jev-ultrafast](https://kydlikebtc.github.io/awesome-jev/?lang=en#mobile-jev-ultrafast) |  | `tool-selection` | `tool-selection` | `overview` |
| [pi-typesafe-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-typesafe-jev) |  | `tool-selection` `content-scoring` `human-escalation` | `tool-selection` `content-scoring` `human-escalation` | `content-scoring` `human-escalation` |
| [ps2-ai-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#ps2-ai-agent) |  | `tool-selection` | `tool-selection` | `overview` |
| [robo-harness](https://kydlikebtc.github.io/awesome-jev/?lang=en#robo-harness) |  | `tool-selection` | `tool-selection` | `overview` |
| [snake-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#snake-jev) |  | `tool-selection` `fan-out` | `tool-selection` `fan-out` | `fan-out` |
| [system-one-control-bench](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-control-bench) |  | `tool-selection` | `model-routing` `tool-selection` | `model-routing` |
| [terrarium](https://kydlikebtc.github.io/awesome-jev/?lang=en#terrarium) |  | `tool-selection` | `tool-selection` | `overview` |
| [typesafe-minecraft-demo](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-minecraft-demo) |  | `tool-selection` | `tool-selection` | `overview` |

<a id="unsorted-overview"></a>

## Overview rows with code, not yet indexed by pattern · 带代码、尚未按模式索引的 overview 行

The row is a project or a plugin with code, its only pattern is `overview`, and it records no reading against the patterns, neither a person's (`patterns_reviewed`) nor a model's (`patterns_model_read_on`). `overview` is for a row that surveys the model or the space ([patterns.md](patterns.md#overview)); it is also what the keyword rules suggest when nothing matches, and the bulk passes took the rules' patterns. The READMEs, the Overview page and the site list these rows apart, as not yet indexed by pattern. The last column is only a suggestion: what the keyword rules (`scripts/classify.py`) make of the row's summary and title, and a dash when none of them matches.

该行是带代码的项目或插件，唯一的模式是 `overview`，且没有任何对照决策模式阅读的记录：既没有人的（`patterns_reviewed`），也没有模型的（`patterns_model_read_on`）。`overview` 本是给介绍模型或整个领域的行用的（[patterns.md](patterns.md#overview)）；它也是关键词规则什么都没匹配到时给出的建议，而批量收录时直接采用了规则给出的模式。README、Overview 页面和站点把这些行单独列为“尚未按模式索引”。最后一列只是建议：关键词规则（`scripts/classify.py`）根据该行摘要和标题给出的结果，没有任何规则匹配时显示为破折号。

To take a row off, read the project against [the patterns](patterns.md). Put the patterns it shows in `patterns`, or keep `overview` if it surveys the space, and set `patterns_reviewed` to the date you read it. A model that reads it sets `patterns_model_read_on` instead, which moves the row to [Read or written by a model](#model-read).

移出方法：对照[决策模式](patterns.md)阅读该项目。把它体现的模式写进 `patterns`；如果它确实是在介绍整个领域，就保留 `overview`。然后把阅读日期写入 `patterns_reviewed`。由模型阅读时改写 `patterns_model_read_on`，该行会移到[模型读过或撰写](#model-read)一节。

| Row · 行 | Kind · 类型 | Stars · 星标 | Keyword rules suggest (a suggestion) · 关键词规则的建议（仅供参考） |
| --- | --- | --- | --- |
| [aiavatarkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#aiavatarkit) | `project` | ★100+ | `safety-gating` |
| [aegis-typesafe-provider](https://kydlikebtc.github.io/awesome-jev/?lang=en#aegis-typesafe-provider) | `project` |  | `safety-gating` `data-extraction` |
| [agent-jev-tetris](https://kydlikebtc.github.io/awesome-jev/?lang=en#agent-jev-tetris) | `project` |  | — |
| [ailerix](https://kydlikebtc.github.io/awesome-jev/?lang=en#ailerix) | `project` |  | — |
| [aiwg](https://kydlikebtc.github.io/awesome-jev/?lang=en#aiwg) | `plugin` |  | `content-scoring` `human-escalation` |
| [askjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#askjev) | `plugin` |  | — |
| [askjev-brian-w-zhang](https://kydlikebtc.github.io/awesome-jev/?lang=en#askjev-brian-w-zhang) | `project` |  | `content-scoring` |
| [askjev-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#askjev-mcp) | `plugin` |  | `content-scoring` `human-escalation` |
| [awesome-jev-apps](https://kydlikebtc.github.io/awesome-jev/?lang=en#awesome-jev-apps) | `project` |  | `search-ranking` `classification` `safety-gating` |
| [awesome-jev-use-cases](https://kydlikebtc.github.io/awesome-jev/?lang=en#awesome-jev-use-cases) | `project` |  | `search-ranking` `model-routing` `safety-gating` |
| [barrunto](https://kydlikebtc.github.io/awesome-jev/?lang=en#barrunto) | `plugin` |  | — |
| [beatjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#beatjev) | `project` |  | — |
| [bes-kelime-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#bes-kelime-jev) | `project` |  | — |
| [claude-jev-mod](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-jev-mod) | `plugin` |  | `content-scoring` `human-escalation` |
| [clef-airy](https://kydlikebtc.github.io/awesome-jev/?lang=en#clef-airy) | `project` |  | — |
| [codex-jev-preflight](https://kydlikebtc.github.io/awesome-jev/?lang=en#codex-jev-preflight) | `plugin` |  | — |
| [commentcop](https://kydlikebtc.github.io/awesome-jev/?lang=en#commentcop) | `project` |  | — |
| [cyber-breach-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#cyber-breach-jev) | `project` |  | — |
| [dbt-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#dbt-jev) | `plugin` |  | — |
| [decision-gate](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-gate) | `project` |  | `safety-gating` `content-scoring` |
| [dgp](https://kydlikebtc.github.io/awesome-jev/?lang=en#dgp) | `project` |  | `safety-gating` `fan-out` |
| [dsh-decide](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-decide) | `plugin` |  | `classification` `content-scoring` |
| [dsh-jev-kit](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-kit) | `plugin` |  | `classification` `content-scoring` |
| [dsh-system1](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-system1) | `plugin` |  | `classification` `content-scoring` `data-extraction` |
| [everything-about-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#everything-about-jev) | `project` |  | — |
| [extremely-specific-council](https://kydlikebtc.github.io/awesome-jev/?lang=en#extremely-specific-council) | `project` |  | — |
| [financialpredictionjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#financialpredictionjev) | `project` |  | — |
| [frost](https://kydlikebtc.github.io/awesome-jev/?lang=en#frost) | `project` |  | — |
| [functions](https://kydlikebtc.github.io/awesome-jev/?lang=en#functions) | `project` |  | — |
| [git-jev-stage](https://kydlikebtc.github.io/awesome-jev/?lang=en#git-jev-stage) | `project` |  | — |
| [golla-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#golla-jev) | `plugin` |  | `intent-routing` `document-triage` |
| [got-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#got-jev) | `project` |  | — |
| [ha-conversation-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#ha-conversation-jev) | `project` |  | — |
| [harden-jev-decides](https://kydlikebtc.github.io/awesome-jev/?lang=en#harden-jev-decides) | `project` |  | — |
| [here-we-go-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#here-we-go-jev) | `project` |  | — |
| [jev-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ai) | `project` |  | `tool-selection` `content-scoring` `context-compaction` |
| [jev-broker](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-broker) | `plugin` |  | `output-validation` `content-scoring` |
| [jev-laya-toolkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-laya-toolkit) | `project` |  | `content-scoring` |
| [jev-dronecam](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dronecam) | `project` |  | — |
| [jev-inspector](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-inspector) | `project` |  | `context-compaction` |
| [jev-lab-brendanh18](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-lab-brendanh18) | `project` |  | `classification` `tool-selection` `safety-gating` |
| [jev-observer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-observer) | `project` |  | — |
| [jev-skill-marcodicesare-dev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill-marcodicesare-dev) | `plugin` |  | — |
| [jev-starter-yanflizi56](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-starter-yanflizi56) | `project` |  | `tool-selection` `content-scoring` |
| [jev-workflow](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-workflow) | `plugin` |  | — |
| [jev-acp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-acp) | `project` |  | — |
| [jev-agent-skill-frederico-kluser](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-skill-frederico-kluser) | `plugin` |  | `classification` `safety-gating` `content-scoring` |
| [jev-anotacao-sentencas](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-anotacao-sentencas) | `project` |  | — |
| [jev-broadcast-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-broadcast-lab) | `project` |  | — |
| [jev-calculator](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-calculator) | `project` |  | — |
| [jev-chat](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-chat) | `project` |  | — |
| [jev-ci-selector](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ci-selector) | `project` |  | — |
| [jev-cli-jtsang4](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cli-jtsang4) | `project` |  | — |
| [jev-cli-portlandhodl](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cli-portlandhodl) | `project` |  | `safety-gating` `content-scoring` `human-escalation` |
| [jev-cloud-quiz](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cloud-quiz) | `project` |  | `content-scoring` |
| [jev-codex-router-skill](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-codex-router-skill) | `plugin` |  | — |
| [jev-connector](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-connector) | `plugin` |  | `content-scoring` `human-escalation` |
| [jev-cvss](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cvss) | `project` |  | — |
| [jev-demo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-demo) | `project` |  | — |
| [jev-demo-penglonghuang](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-demo-penglonghuang) | `project` |  | `tool-selection` `content-scoring` `human-escalation` |
| [jev-eval-cmaintz](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-eval-cmaintz) | `project` |  | `safety-gating` `content-scoring` `human-escalation` |
| [jev-evaluation](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-evaluation) | `project` |  | — |
| [jev-expert](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-expert) | `plugin` |  | `safety-gating` `human-escalation` |
| [jev-eyes](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-eyes) | `plugin` |  | — |
| [jev-fabric](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-fabric) | `project` |  | `content-scoring` |
| [jev-freeform](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-freeform) | `project` |  | — |
| [jev-games](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-games) | `project` |  | — |
| [jev-gomoku](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-gomoku) | `project` |  | — |
| [jev-grug](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-grug) | `project` |  | — |
| [jev-mcp-byk](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-byk) | `plugin` |  | `content-scoring` |
| [jev-mcp-codeia-academy](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-codeia-academy) | `plugin` |  | `output-validation` `content-scoring` `human-escalation` |
| [jev-mcp-freepik-company](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-freepik-company) | `plugin` |  | — |
| [jev-mcp-rajasekharponakala](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-rajasekharponakala) | `plugin` |  | `content-scoring` |
| [jev-mcp-spring](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-spring) | `plugin` |  | — |
| [jev-measured](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-measured) | `project` |  | — |
| [jev-pick-and-place-study](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-pick-and-place-study) | `project` |  | — |
| [jev-pii-checker](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-pii-checker) | `project` |  | — |
| [jev-playground](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-playground) | `project` |  | — |
| [jev-playground-little-planet-labs](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-playground-little-planet-labs) | `project` |  | — |
| [jev-practice-speed](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-practice-speed) | `project` |  | — |
| [jev-ts-repl](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ts-repl) | `project` |  | `content-scoring` |
| [jev-skill](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill) | `plugin` |  | `model-routing` `output-validation` `human-escalation` |
| [jev-skills-laguagu](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skills-laguagu) | `plugin` |  | `search-ranking` `output-validation` |
| [jev-snake](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-snake) | `project` |  | — |
| [jev-swap](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-swap) | `project` |  | `safety-gating` `human-escalation` |
| [jev-torneo-animales](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-torneo-animales) | `project` |  | — |
| [jev2048](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev2048) | `project` |  | — |
| [jevals-dayhaysoos](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevals-dayhaysoos) | `project` |  | — |
| [jevals-duberblock](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevals-duberblock) | `project` |  | `content-scoring` |
| [jevcode](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevcode) | `project` |  | — |
| [jevi](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevi) | `project` |  | `human-escalation` |
| [jevlens](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlens) | `project` |  | — |
| [jevlint-fox-islam](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlint-fox-islam) | `project` |  | `output-validation` `document-triage` |
| [jevometry](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevometry) | `project` |  | — |
| [jevpad](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevpad) | `project` |  | `safety-gating` |
| [jevscope](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevscope) | `project` |  | — |
| [jevseek-blingdivinity](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevseek-blingdivinity) | `project` |  | — |
| [jevslop](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevslop) | `project` |  | — |
| [jevtape](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevtape) | `project` |  | — |
| [jevtok-ts](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevtok-ts) | `project` |  | — |
| [kite-population-simulator](https://kydlikebtc.github.io/awesome-jev/?lang=en#kite-population-simulator) | `project` |  | `safety-gating` `data-extraction` |
| [labs](https://kydlikebtc.github.io/awesome-jev/?lang=en#labs) | `project` |  | — |
| [magic-jev-ball](https://kydlikebtc.github.io/awesome-jev/?lang=en#magic-jev-ball) | `project` |  | `safety-gating` |
| [mimicry](https://kydlikebtc.github.io/awesome-jev/?lang=en#mimicry) | `project` |  | — |
| [n8n-nodes-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#n8n-nodes-typesafe) | `plugin` |  | — |
| [n8n-nodes-typesafe-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#n8n-nodes-typesafe-jev) | `project` |  | — |
| [open-jev-bridge](https://kydlikebtc.github.io/awesome-jev/?lang=en#open-jev-bridge) | `plugin` |  | `output-validation` `content-scoring` `context-compaction` |
| [openpave-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#openpave-jev) | `plugin` |  | `classification` `safety-gating` `content-scoring` |
| [openpoke-meets-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#openpoke-meets-jev) | `project` |  | — |
| [pi-agent-foreman](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-agent-foreman) | `project` |  | — |
| [pi-typesafe-twilwa](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-typesafe-twilwa) | `plugin` |  | — |
| [pong-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#pong-jev) | `project` |  | — |
| [pydantic-jev-examples](https://kydlikebtc.github.io/awesome-jev/?lang=en#pydantic-jev-examples) | `project` |  | — |
| [r2r-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#r2r-jev) | `project` |  | `content-scoring` |
| [research-desk](https://kydlikebtc.github.io/awesome-jev/?lang=en#research-desk) | `project` |  | — |
| [risc-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#risc-jev) | `project` |  | — |
| [river-run-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#river-run-typesafe) | `project` |  | — |
| [rlcd-gateway](https://kydlikebtc.github.io/awesome-jev/?lang=en#rlcd-gateway) | `project` |  | `safety-gating` `content-scoring` |
| [s1-tui](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1-tui) | `project` |  | `content-scoring` `human-escalation` |
| [scam-shield](https://kydlikebtc.github.io/awesome-jev/?lang=en#scam-shield) | `project` |  | — |
| [search-function-test](https://kydlikebtc.github.io/awesome-jev/?lang=en#search-function-test) | `project` |  | — |
| [second-thought](https://kydlikebtc.github.io/awesome-jev/?lang=en#second-thought) | `project` |  | — |
| [should-ai-kill-us-all](https://kydlikebtc.github.io/awesome-jev/?lang=en#should-ai-kill-us-all) | `project` |  | — |
| [sqlite3-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#sqlite3-jev) | `plugin` |  | — |
| [systemone-playground](https://kydlikebtc.github.io/awesome-jev/?lang=en#systemone-playground) | `project` |  | `content-scoring` `human-escalation` |
| [system-one-chess](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-chess) | `project` |  | — |
| [systemone-lite](https://kydlikebtc.github.io/awesome-jev/?lang=en#systemone-lite) | `project` |  | — |
| [tempo-jev-demo](https://kydlikebtc.github.io/awesome-jev/?lang=en#tempo-jev-demo) | `project` |  | — |
| [typesafe-cli-geilt](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-cli-geilt) | `project` |  | `content-scoring` |
| [typesafe-ai-playground](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ai-playground) | `project` |  | — |
| [typesafe-assist](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-assist) | `project` |  | — |
| [typesafe-comment](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-comment) | `project` |  | — |
| [typesafe-jev-examples](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-jev-examples) | `project` |  | — |
| [typesafe-jev-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-jev-mcp) | `plugin` |  | — |
| [typesafe-jev-tools](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-jev-tools) | `plugin` |  | — |
| [typesafe-chess-eval](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-chess-eval) | `project` |  | — |
| [typesafeai-cli](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafeai-cli) | `project` |  | — |
| [vd-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#vd-jev) | `plugin` |  | `classification` `content-scoring` `human-escalation` |
| [warped-sys1-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#warped-sys1-lab) | `project` |  | `content-scoring` |
| [wellposed](https://kydlikebtc.github.io/awesome-jev/?lang=en#wellposed) | `project` |  | `output-validation` |

<a id="generic-summary"></a>

## Rows with code whose summary names nothing about Jev · 带代码、摘要没有提到 Jev 的行

The row has code, is not TypeSafe AI's own (`official`), has no `notes`, and its English summary contains none of `jev`, `typesafe`, `System One`, `choice`, `score`, `noul`, `decision`, `confidence` (in any case, also inside a longer word). Most are the project's own GitHub description (`summary_source`), which has no reason to mention Jev, so a reader of the list cannot tell what the project asks Jev to decide. The words are a floor, not a test: a summary without them may still say it, and one with them may say little. The last column links the file the row cites, as the READMEs and the pattern pages do.

该行带代码，不是 TypeSafe AI 自己发布的（`official`），没有 `notes`，而且英文摘要里没有 `jev`、`typesafe`、`System One`、`choice`、`score`、`noul`、`decision`、`confidence` 中的任何一个（不分大小写，出现在更长的词里也算）。其中多数是项目自己在 GitHub 上的描述（`summary_source`），它没有理由提到 Jev，于是读列表的人看不出这个项目让 Jev 做什么决策。这些词只是底线，不是检验：没有这些词的摘要也可能说清楚了，有这些词的也可能什么都没说。最后一列链接到该行引用的文件，与 README 和模式页面一样。

To take a row off, read the cited file and write a summary that says what the project asks Jev to decide, in words that include one of those above (naming Jev is enough; the rule reads only the words), with `summary_source` set to `curated` and `summary_zh` to match (see the `summary` field rules in [CONTRIBUTING](../CONTRIBUTING.md#field-rules)); or keep the summary and add a `notes` line that says it. A summary a model writes is labelled `model-written` instead, and the row moves to [Read or written by a model](#model-read).

移出方法：读引用的文件，写一条说明该项目让 Jev 决定什么的摘要，其中要含有上面列出的某个词（写出 Jev 即可；规则只看这些词），把 `summary_source` 设为 `curated`，并相应更新 `summary_zh`（见 [CONTRIBUTING](../CONTRIBUTING.md#field-rules) 中关于 `summary` 的字段规则）；或者保留摘要，加一行 `notes` 说明这一点。由模型撰写的摘要改标为 `model-written`，该行会移到[模型读过或撰写](#model-read)一节。

| Row · 行 | Kind · 类型 | Stars · 星标 | Summary · 摘要 | Summary source · 摘要来源 | Cited file · 引用的文件 |
| --- | --- | --- | --- | --- | --- |
| [langchainjs-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#langchainjs-typesafe) | `integration` | ★10k+ | The JavaScript counterpart of the LangChain integration, with the same classifier and middleware shapes. | — | [`libs/providers/langchain-typesafe/src/classifier.ts`](https://github.com/langchain-ai/langchainjs/blob/HEAD/libs/providers/langchain-typesafe/src/classifier.ts) |
| [ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai) | `sdk` | ★10k+ | The AI Toolkit for TypeScript. From the creators of Next.js, the AI SDK is a free open-source library for building AI-powered applications and agents | `upstream-description` | [`examples/ai-functions/src/decide/typesafe-ai/basic.ts`](https://github.com/vercel/ai/blob/HEAD/examples/ai-functions/src/decide/typesafe-ai/basic.ts) |
| [bifrost-typesafe-gateway](https://kydlikebtc.github.io/awesome-jev/?lang=en#bifrost-typesafe-gateway) | `project` | ★10k+ | A Go gateway provider that passes the native API through one-to-one, so the official SDKs work by changing only the base URL. | — | [`core/providers/typesafe/typesafe.go`](https://github.com/maximhq/bifrost/blob/HEAD/core/providers/typesafe/typesafe.go) |
| [oh-my-pi](https://kydlikebtc.github.io/awesome-jev/?lang=en#oh-my-pi) | `project` | ★10k+ | ⌥ Coding agent with the IDE wired in | — | [`packages/ai/src/judgment/native.ts`](https://github.com/can1357/oh-my-pi/blob/HEAD/packages/ai/src/judgment/native.ts) |
| [celesto](https://kydlikebtc.github.io/awesome-jev/?lang=en#celesto) | `project` | ★1k+ | Secure and persistent computer for AI agents -- build your own Grokbot, and Muse. | — | [`examples/pr-review-jev/models.py`](https://github.com/CelestoAI/celesto/blob/HEAD/examples/pr-review-jev/models.py) |
| [typesafe-computer-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-computer-use) | `project` | ★1k+ | Computer use on macOS: OCR the screen, classify the next action, click. Costs a fraction of a cent per step. | — | [`typesafe_computer_use/decide.py`](https://github.com/awlevin/typesafe-computer-use/blob/HEAD/typesafe_computer_use/decide.py) |
| [advocaat](https://kydlikebtc.github.io/awesome-jev/?lang=en#advocaat) | `sdk` | ★100+ | A small typed client for asking questions about your own data. | — | [`src/api.ts`](https://github.com/pithings/advocaat/blob/HEAD/src/api.ts) |
| [jev-chat-jarvis-mac](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-chat-jarvis-mac) | `project` | ★100+ | 微信消息意图识别悬浮窗（macOS）：看屏 + 本地小模型判断意图和风险，再按话术生成回复候选。纯只读、不注入微信。 | — | [`src/judge_jev.py`](https://github.com/jev-chat/jev-chat-jarvis-mac/blob/HEAD/src/judge_jev.py) |
| [jev-review](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-review) | `plugin` | ★100+ | A local-first MCP plugin for continuous code-quality review by coding agents. | — | [`src/jev/client.ts`](https://github.com/NiazMorshed2007/jev-review/blob/HEAD/src/jev/client.ts) |
| [jevrouter](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevrouter) | `project` | ★100+ | A router for models, tools and subagents. | — | [`functions/api/jev.js`](https://github.com/BillionsBobby/JevRouter/blob/HEAD/functions/api/jev.js) |
| [openwhisper](https://kydlikebtc.github.io/awesome-jev/?lang=en#openwhisper) | `project` | ★100+ | Local speech-to-text, dictation, and meetings with Whisper and OpenAI API. Optional Windows x64 engines: Parakeet, Qwen3-ASR, Nemotron Streaming, and Moonshine. | — | [`benchmarks/typesafe_experiments.py`](https://github.com/Knuckles92/OpenWhisper/blob/HEAD/benchmarks/typesafe_experiments.py) |
| [skillranker](https://kydlikebtc.github.io/awesome-jev/?lang=en#skillranker) | `plugin` | ★100+ | Ranks an agent's skills for the next step using live session context, with Claude Code hooks. | — | [`src/jev/endpoint.rs`](https://github.com/Dicklesworthstone/skillranker/blob/HEAD/src/jev/endpoint.rs) |
| [supercov](https://kydlikebtc.github.io/awesome-jev/?lang=en#supercov) | `project` | ★100+ | Code quality and coverage judgements for coding agents, in Rust. | — | [`crates/supercov-cli/src/quality.rs`](https://github.com/supercorp-ai/supercov/blob/HEAD/crates/supercov-cli/src/quality.rs) |
| [unclutter](https://kydlikebtc.github.io/awesome-jev/?lang=en#unclutter) | `project` | ★100+ | A browser extension that removes page clutter, with reusable template rules. | — | [`lib/jev.ts`](https://github.com/kitze/unclutter/blob/HEAD/lib/jev.ts) |
| [agent-chaperone](https://kydlikebtc.github.io/awesome-jev/?lang=en#agent-chaperone) | `plugin` | ★10+ | Screens an AI agent's tool calls before they run and tool results before the agent reads them. An MCP proxy plus a hooks adapter for a client's built-in tools. | `upstream-description` | [`src/backends/typesafe.ts`](https://github.com/agent-chaperone/agent-chaperone/blob/HEAD/src/backends/typesafe.ts) |
| [azdaja](https://kydlikebtc.github.io/awesome-jev/?lang=en#azdaja) | `project` | ★10+ | Minimal harness-agnostic recursive language model layer — one binary, Python + llm() | `upstream-description` | [`bench/jev/adapter.py`](https://github.com/kubet/azdaja/blob/HEAD/bench/jev/adapter.py) |
| [captaincore](https://kydlikebtc.github.io/awesome-jev/?lang=en#captaincore) | `project` | ★10+ | 👨🏽‍💻 CaptainCore is a command line application for automating WordPress maintenance. | `upstream-description` | [`typesafe/client.go`](https://github.com/CaptainCore/captaincore/blob/HEAD/typesafe/client.go) |
| [cultivar](https://kydlikebtc.github.io/awesome-jev/?lang=en#cultivar) | `project` | ★10+ | Use cultivar to test your Agent Skills and Docs by running them in sandboxes, and across different agents. | `upstream-description` | [`evals/framework/typesafe_grader.py`](https://github.com/pinecone-io/cultivar/blob/HEAD/evals/framework/typesafe_grader.py) |
| [hono-jev-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#hono-jev-router) | `project` | ★10+ | Routes HTTP requests by meaning — a semantic router for a web framework. | — | [`src/index.ts`](https://github.com/yusukebe/hono-jev-router/blob/HEAD/src/index.ts) |
| [is-malicious](https://kydlikebtc.github.io/awesome-jev/?lang=en#is-malicious) | `project` | ★10+ | A codebase scanner that helps you not run malicous code | `upstream-description` | [`src/jev.ts`](https://github.com/luantak/is-malicious/blob/HEAD/src/jev.ts) |
| [james-library](https://kydlikebtc.github.io/awesome-jev/?lang=en#james-library) | `project` | ★10+ | R.A.I.N. Lab is an experimental scientific-agent architecture that separates fast local judgment, independent probabilistic evaluation, multi-agent deliberation, evidence, and authorization into distinct computational layers.🐙(Predates Karpathy's AutoResearch) | `upstream-description-stale` | [`james_library/judgment/typesafe.py`](https://github.com/topherchris420/james_library/blob/HEAD/james_library/judgment/typesafe.py) |
| [jev-blindspot](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-blindspot) | `plugin` | ★10+ | A side-panel assistant that finds the blind spots in your prompts. For Claude Code and Codex CLI. | `upstream-description-stale` | [`scripts/gate-tune.mjs`](https://github.com/jsk4581/jev-blindspot/blob/HEAD/scripts/gate-tune.mjs) |
| [jev-commit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-commit) | `project` | ★10+ | A pre-commit hook: one call judges whether the commit message matches the diff. | — | [`jev_commit/jev.py`](https://github.com/valentynkit/jev-commit/blob/HEAD/jev_commit/jev.py) |
| [jev-sift](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-sift) | `plugin` | ★10+ | Classify first. Read selectively. A portable agent plugin and MCP tool for batch text classification. | `upstream-description` | [`dist/server.mjs`](https://github.com/kbhuw/jev-sift/blob/HEAD/dist/server.mjs) |
| [jevbystander](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevbystander) | `project` | ★10+ | An Android accessibility reader for WeChat: it only reads the screen and pops three toasts — intent, emotion, urgency, a suggestion — and never writes or sends a reply. No third-party dependencies; an 861 KB APK. | — | [`app/src/main/java/io/github/nisaka520/jevbystander/JevHttp.kt`](https://github.com/Nisaka520/JevBystander/blob/HEAD/app/src/main/java/io/github/nisaka520/jevbystander/JevHttp.kt) |
| [jevintent](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevintent) | `project` | ★10+ | A WeChat plugin (FkWeChat): long-press a message to analyse its intent, emotion and a suggested reply stance, shown only as a local hint the sender never sees. | — | [`main.java`](https://github.com/Nisaka520/JevIntent/blob/HEAD/main.java) |
| [jpp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jpp) | `project` | ★10+ | J++: an experimental language with standalone source and a Rust runtime. Compose questions and methods. 独立源码，组合问题与方法。 | `upstream-description` | [`src/foundation/clients/eye_client.py`](https://github.com/Towow-ai/jpp/blob/HEAD/src/foundation/clients/eye_client.py) |
| [legalforecastbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#legalforecastbench) | `benchmark` | ★10+ | LegalForecast-MTD benchmark alpha and official evaluation workflows | `upstream-description` | [`legalforecast/jev/execution.py`](https://github.com/johnhughes3/LegalForecastBench/blob/HEAD/legalforecast/jev/execution.py) |
| [lintus](https://kydlikebtc.github.io/awesome-jev/?lang=en#lintus) | `project` | ★10+ | A linter whose rules are written in plain language. | `upstream-description` | [`crates/jev/src/client.rs`](https://github.com/virolea/lintus/blob/HEAD/crates/jev/src/client.rs) |
| [live-jev-okinaaudio](https://kydlikebtc.github.io/awesome-jev/?lang=en#live-jev-okinaaudio) | `project` | ★10+ | Control Ableton Live with one short sentence (Japanese / English). Summon with ⌘⇧Space, type or dictate, done. | `upstream-description` | [`daemon.py`](https://github.com/okinaaudio/live-jev/blob/HEAD/daemon.py) |
| [loki](https://kydlikebtc.github.io/awesome-jev/?lang=en#loki) | `project` | ★10+ | The agent that evolves with you 𖤍 | `upstream-description` | [`agent/typesafe_client.py`](https://github.com/wundercorp/loki/blob/HEAD/agent/typesafe_client.py) |
| [milvus-model](https://kydlikebtc.github.io/awesome-jev/?lang=en#milvus-model) | `integration` | ★10+ | A library integrating embedding and reranker models from OpenAI, SentenceTransformers etc for semantic search in vector database. | `upstream-description` | [`src/pymilvus/model/reranker/jev.py`](https://github.com/milvus-io/milvus-model/blob/HEAD/src/pymilvus/model/reranker/jev.py) |
| [nachalnik](https://kydlikebtc.github.io/awesome-jev/?lang=en#nachalnik) | `plugin` | ★10+ | A transparent agent runtime in Rust: context, tools, permissions and requests as explicit state. Plus an MCP bridge and a terminal agent. | `upstream-description` | [`nachalnik-providers/src/system1.rs`](https://github.com/ljedrz/nachalnik/blob/HEAD/nachalnik-providers/src/system1.rs) |
| [pi-verdict](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-verdict) | `plugin` | ★10+ | A minimal permission gate for Pi in the style of Claude Code's auto mode | `upstream-description` | [`extensions/pi-verdict.ts`](https://github.com/jesset/pi-verdict/blob/HEAD/extensions/pi-verdict.ts) |
| [plugins](https://kydlikebtc.github.io/awesome-jev/?lang=en#plugins) | `plugin` | ★10+ | Official curated plugins for Cline CLI and extensions | `upstream-description` | [`plugins/jev-browser/src/jev-model.ts`](https://github.com/cline/plugins/blob/HEAD/plugins/jev-browser/src/jev-model.ts) |
| [ruby-llm-typesafe-provider](https://kydlikebtc.github.io/awesome-jev/?lang=en#ruby-llm-typesafe-provider) | `integration` | ★10+ | A structured-output provider for a Ruby LLM library. | — | [`lib/ruby_llm/providers/typesafe.rb`](https://github.com/kieranklaassen/ruby_llm-typesafe/blob/HEAD/lib/ruby_llm/providers/typesafe.rb) |
| [snifftest](https://kydlikebtc.github.io/awesome-jev/?lang=en#snifftest) | `project` | ★10+ | A prose linter that sniffs out AI writing tells. Zero dependencies, countable rules plus one judgment model. | `upstream-description` | [`src/jev.ts`](https://github.com/DanRWilloughby/snifftest/blob/HEAD/src/jev.ts) |
| [st-jeved](https://kydlikebtc.github.io/awesome-jev/?lang=en#st-jeved) | `plugin` | ★10+ | SillyTavern extension that measures each reply and instructs the narrator only when a rule matches. | `upstream-description` | [`src/classifier.js`](https://github.com/mossyfield/ST-jeved/blob/HEAD/src/classifier.js) |
| [taste-lint](https://kydlikebtc.github.io/awesome-jev/?lang=en#taste-lint) | `project` | ★10+ | Catch AI slop before you ship. | `upstream-description` | [`src/map/jev.ts`](https://github.com/mblode/taste-lint/blob/HEAD/src/map/jev.ts) |
| [tsai-sc](https://kydlikebtc.github.io/awesome-jev/?lang=en#tsai-sc) | `project` | ★10+ | Drives a 1990s real-time strategy game through keyboard and mouse, recording the action probabilities. | — | [`tsai_sc/typesafe.py`](https://github.com/phyous/tsai-sc/blob/HEAD/tsai_sc/typesafe.py) |
| [typesafe-adblock](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-adblock) | `project` | ★10+ | A Chrome extension that asks whether a DOM element is an advert. | — | [`src/typesafe.js`](https://github.com/realZachi/typesafe-adblock/blob/HEAD/src/typesafe.js) |
| [typesafe-ai-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ai-benchmark) | `benchmark` | ★10+ | A gateway that mimics the structured-output shape, used to benchmark against it. | — | [`packages/decisions/src/jev.ts`](https://github.com/iammrduncan/inference-benchmarks/blob/HEAD/packages/decisions/src/jev.ts) |
| [windtunnel](https://kydlikebtc.github.io/awesome-jev/?lang=en#windtunnel) | `benchmark` | ★10+ | A WebMCP benchmark, measures WebMCP against other browser-agent interfaces. | `upstream-description` | [`experiments/jev/frozen/arms/decision-providers.mjs`](https://github.com/nekuda-ai/WindTunnel/blob/HEAD/experiments/jev/frozen/arms/decision-providers.mjs) |
| [functions](https://kydlikebtc.github.io/awesome-jev/?lang=en#functions) | `project` |  | 👷 Cloudflare Workers for the TrainLCD mobile app. | `upstream-description` | [`src/cli/typesafe-triage-spike.ts`](https://github.com/TrainLCD/Functions/blob/HEAD/src/cli/typesafe-triage-spike.ts) |
| [git-jev-stage](https://kydlikebtc.github.io/awesome-jev/?lang=en#git-jev-stage) | `project` |  | Select Git changes for staging with a plain-language description. | `upstream-description` | [`src/core/jevClient.ts`](https://github.com/ibrahemid/git-jev-stage/blob/HEAD/src/core/jevClient.ts) |
| [hush](https://kydlikebtc.github.io/awesome-jev/?lang=en#hush) | `project` |  | Issue triage that stays quiet when it isn't sure. Calibrated labels, spam and duplicate detection — with abstention. | `upstream-description` | [`src/jev.js`](https://github.com/emreozyoruk/hush/blob/HEAD/src/jev.js) |
| [jackalope](https://kydlikebtc.github.io/awesome-jev/?lang=en#jackalope) | `project` |  | A desktop workspace for coding agents, parallel Git worktrees, and code review. | `upstream-description-stale` | [`apps/desktop/src-tauri/src/commands/jev.rs`](https://github.com/Jackalope-Dev/jackalope/blob/HEAD/apps/desktop/src-tauri/src/commands/jev.rs) |
| [jev-codex-bridge](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-codex-bridge) | `plugin` |  | Model and reasoning routing for Codex Desktop and CLI, with a Windows service and validated updates | `upstream-description-stale` | [`src/router.mjs`](https://github.com/ansidium/jev-codex-bridge/blob/HEAD/src/router.mjs) |
| [jev-information-extraction](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-information-extraction) | `project` |  | Parsing the PDF and extracting the relevant information | `upstream-description` | [`backend/main.py`](https://github.com/abhishekmamdapure/jev-information-extraction/blob/HEAD/backend/main.py) |
| [jev-model-tokengate](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-model-tokengate) | `project` |  | An OpenAI-compatible proxy that sits between your LLM and your users. It evaluates each sliding window of tokens while the response is still streaming and cuts the stream before a violating token can reach the screen. | `upstream-description` | [`evaluator.js`](https://github.com/Thanh-Mathieu95/jev-model-tokengate/blob/HEAD/evaluator.js) |
| [jev-paper-judge](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-paper-judge) | `project` |  | Feedback on your paper in seconds. | `upstream-description` | [`scripts/lib/typesafe.mjs`](https://github.com/JacobLinCool/jev-paper-judge/blob/HEAD/scripts/lib/typesafe.mjs) |
| [jev-skip](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skip) | `project` |  | Skips video sponsor segments by reading the captions and deciding at watch time. | — | [`lib/jev.ts`](https://github.com/valentynkit/jev-skip/blob/HEAD/lib/jev.ts) |
| [jevprune](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevprune) | `project` |  | Filter command output for coding agents using a task description. | `upstream-description` | [`src/typesafe-client.ts`](https://github.com/ibrahemid/jevprune/blob/HEAD/src/typesafe-client.ts) |
| [jlink](https://kydlikebtc.github.io/awesome-jev/?lang=en#jlink) | `project` |  | Record linkage for economists: write the match rule in plain English, get a probability per pair, audit it, cite it. Python, CLI, Stata and R. | `upstream-description` | [`bench/local_models.py`](https://github.com/keltokhy/jlink/blob/HEAD/bench/local_models.py) |
| [jselect](https://kydlikebtc.github.io/awesome-jev/?lang=en#jselect) | `project` |  | Useful evidence for your AI, within a token budget. A fast, source-linked context selector for files, records, and agents. | `upstream-description` | [`src/jselect/judge.py`](https://github.com/keltokhy/jselect/blob/HEAD/src/jselect/judge.py) |
| [labs](https://kydlikebtc.github.io/awesome-jev/?lang=en#labs) | `project` |  | Small, independent projects for experiments, research, and investigations. | `upstream-description` | [`2026/09/17/typesafe-jev-evaluation/client.py`](https://github.com/kiarina/labs/blob/HEAD/2026/09/17/typesafe-jev-evaluation/client.py) |
| [langchain-skill-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#langchain-skill-router) | `plugin` |  | Per-turn skill selection for LangChain and deepagents agents: a fast judge picks the few skills a turn needs, so a catalog of hundreds stays out of the prompt. | `upstream-description` | [`src/langchain_skill_router/providers/jev.py`](https://github.com/deyna256/langchain-skill-router/blob/HEAD/src/langchain_skill_router/providers/jev.py) |
| [openpoke-meets-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#openpoke-meets-jev) | `project` |  | Open source implementation of Poke | `upstream-description` | [`server/jev/client.py`](https://github.com/0xShin0221/openpoke-meets-jev/blob/HEAD/server/jev/client.py) |
| [pi-agent-foreman](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-agent-foreman) | `project` |  | Send Pi agents back to work when they stop before the job is done. | `upstream-description` | [`src/classifier.ts`](https://github.com/alexshpunt/pi-agent-foreman/blob/HEAD/src/classifier.ts) |
| [progressgate](https://kydlikebtc.github.io/awesome-jev/?lang=en#progressgate) | `project` |  | Detect semantic stagnation in AI agent loops | `upstream-description` | [`experiments/jev-client.ts`](https://github.com/AshutoshVJTI/progressgate/blob/HEAD/experiments/jev-client.ts) |
| [robo-harness](https://kydlikebtc.github.io/awesome-jev/?lang=en#robo-harness) | `project` |  | SO-101 robot-arm agent workbench: Bun/Effect coordinator, React workbench, Python LeRobot motor owner | `upstream-description` | [`apps/server/src/decision/jev.ts`](https://github.com/grmkris/robo-harness/blob/HEAD/apps/server/src/decision/jev.ts) |
| [s1-ruby](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1-ruby) | `sdk` |  | Makes S1-model 'measurement' (and the collapse that follows it) a Ruby primitive. | `upstream-description` | [`lib/s1/providers/typesafe.rb`](https://github.com/innocentdiaz/s1_ruby/blob/HEAD/lib/s1/providers/typesafe.rb) |
| [secondlayer](https://kydlikebtc.github.io/awesome-jev/?lang=en#secondlayer) | `project` |  | Decoded Stacks data in your own database. Self-hosted. | `upstream-description-stale` | [`scripts/ops/jev-fault-triage.ts`](https://github.com/ryanwaits/secondlayer/blob/HEAD/scripts/ops/jev-fault-triage.ts) |
| [semantic-assert](https://kydlikebtc.github.io/awesome-jev/?lang=en#semantic-assert) | `sdk` |  | Testing lib for asserting the real requirement. | `upstream-description` | [`packages/semantic-assert-typesafe/src/client.ts`](https://github.com/mondaychen/semantic-assert/blob/HEAD/packages/semantic-assert-typesafe/src/client.ts) |
| [tiab-review-plugin](https://kydlikebtc.github.io/awesome-jev/?lang=en#tiab-review-plugin) | `plugin` |  | A Chrome extension that speeds up title-and-abstract screening for systematic reviews, published on the Chrome Web Store. | — | [`src/lib/providers/typesafe.ts`](https://github.com/youkiti/tiab-review-plugin/blob/HEAD/src/lib/providers/typesafe.ts) |
| [tripwire](https://kydlikebtc.github.io/awesome-jev/?lang=en#tripwire) | `integration` |  | Judge every LLM response before the user sees it. AI SDK middleware and OpenAI-compatible proxy. | `upstream-description` | [`src/judge/jev.ts`](https://github.com/noelzappy/tripwire/blob/HEAD/src/judge/jev.ts) |
| [typesafe-sdk-elixir](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-sdk-elixir) | `sdk` |  | An Elixir port of the official SDK. | — | [`codegen/typesafe_sdk/codegen/source/openapi.ex`](https://github.com/nshkrdotcom/typesafe_sdk/blob/HEAD/codegen/typesafe_sdk/codegen/source/openapi.ex) |
| [your-signal](https://kydlikebtc.github.io/awesome-jev/?lang=en#your-signal) | `plugin` |  | Open-source BYOK Chrome extension for personal, reversible X timeline filters. | `upstream-description` | [`eval/run.py`](https://github.com/MithrilMan/your-signal/blob/HEAD/eval/run.py) |

<a id="measurement-unread"></a>

## Benchmark measurements nobody has read against the report · 人和模型都还没有对照报告读过的基准测试测量

The row's `measurement` has neither `read_on` nor `model_read_on`: a script or a model filled in its fields from the author's README or results, and nobody has recorded reading them since. The fields index what the author reports; the direction is the author's own conclusion (author-stated, not reproduced here). The fields first filled in on 2026-09-28 were read by a model; [method.md](method.md) says how. [benchmarks.md](benchmarks.md) shows every field.

该行的 `measurement` 既没有 `read_on` 也没有 `model_read_on`：字段由脚本或模型根据作者的 README 或结果填写，此后没有人或模型记录过核读。这些字段索引的是作者报告的内容；结论方向是作者本人的结论（作者自述，未经本仓库复现）。2026-09-28 首次填写的字段由模型阅读得出，做法见 [method.md](method.md)。全部字段见 [benchmarks.zh-CN.md](benchmarks.zh-CN.md)。

To take a row off, read the author's report (the row's link, or `measurement.report`) against every field, correct or remove any the report does not state, and set `measurement.read_on` to the day you read it (see the `measurement` field rules in [CONTRIBUTING](../CONTRIBUTING.md#field-rules)). A model that reads it sets `measurement.model_read_on` instead, which moves the row to [Read or written by a model](#model-read).

移出方法：对照作者的报告（该行的链接，或 `measurement.report`）逐项核读，改正或删去报告里没有说的字段，再把 `measurement.read_on` 设为核读当天（见 [CONTRIBUTING](../CONTRIBUTING.md#field-rules) 中关于 `measurement` 的字段规则）。由模型核读时改写 `measurement.model_read_on`，该行会移到[模型读过或撰写](#model-read)一节。

| Row · 行 | Stars · 星标 | Direction (author-stated, not reproduced here) · 结论方向（作者自述，未经本仓库复现） | Report · 报告 |
| --- | --- | --- | --- |
| [hermes-agent-jev-evaluation](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-agent-jev-evaluation) | ★100k+ | `unfavourable` | [`https://github.com/NousResearch/hermes-agent/blob/HEAD/evals/compaction/results/SCORECARD-2026-09-19-jev.md`](https://github.com/NousResearch/hermes-agent/blob/HEAD/evals/compaction/results/SCORECARD-2026-09-19-jev.md) |
| [worldmonitor-shadow-mode](https://kydlikebtc.github.io/awesome-jev/?lang=en#worldmonitor-shadow-mode) | ★10k+ | `unfavourable` | [`https://github.com/koala73/worldmonitor/pull/8326`](https://github.com/koala73/worldmonitor/pull/8326) |
| [no-mistakes-review-context](https://kydlikebtc.github.io/awesome-jev/?lang=en#no-mistakes-review-context) | ★1k+ | `unfavourable` | [`https://github.com/kunchenguid/no-mistakes/blob/HEAD/benchmarks/issue-1055/results.md`](https://github.com/kunchenguid/no-mistakes/blob/HEAD/benchmarks/issue-1055/results.md) |
| [hippo-memory](https://kydlikebtc.github.io/awesome-jev/?lang=en#hippo-memory) | ★100+ | `mixed` | [`https://github.com/kitfunso/hippo-memory/blob/HEAD/docs/evals/2026-09-19-jev-reranker.md`](https://github.com/kitfunso/hippo-memory/blob/HEAD/docs/evals/2026-09-19-jev-reranker.md) |
| [jev-arena](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-arena) | ★100+ | — | [`https://github.com/NanmiCoder/jev-arena/blob/HEAD/audit/accuracy-0919-124001/report.md`](https://github.com/NanmiCoder/jev-arena/blob/HEAD/audit/accuracy-0919-124001/report.md) |
| [jevbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevbench) | ★100+ | — | [`https://github.com/fstandhartinger/jevbench`](https://github.com/fstandhartinger/jevbench) |
| [ahastudio-til-jev-probing](https://kydlikebtc.github.io/awesome-jev/?lang=en#ahastudio-til-jev-probing) | ★100+ | — | [`https://github.com/ahastudio/til/blob/HEAD/jev/architecture-unmasked.md`](https://github.com/ahastudio/til/blob/HEAD/jev/architecture-unmasked.md) |
| [jev-benchmarks](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-benchmarks) | ★10+ | `mixed` | [`https://github.com/AbdelStark/jev-benchmarks/blob/HEAD/results/reports/btzsc-pilot-v1.md`](https://github.com/AbdelStark/jev-benchmarks/blob/HEAD/results/reports/btzsc-pilot-v1.md) |
| [jev-capability-atlas](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-capability-atlas) | ★10+ | `mixed` | [`https://github.com/Zaious/jev-capability-atlas`](https://github.com/Zaious/jev-capability-atlas) |
| [jev-dspy-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dspy-lab) | ★10+ | — | [`https://github.com/jmanhype/jev-dspy-lab/blob/HEAD/evidence/live/jev-latest/benchmark.md`](https://github.com/jmanhype/jev-dspy-lab/blob/HEAD/evidence/live/jev-latest/benchmark.md) |
| [jev-phishing-bench](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-phishing-bench) | ★10+ | `mixed` | [`https://github.com/anisselbd/jev-phishing-bench/blob/HEAD/results/report.md`](https://github.com/anisselbd/jev-phishing-bench/blob/HEAD/results/report.md) |
| [jev-rag-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-rag-benchmark) | ★10+ | `favourable` | [`https://github.com/erendikmenn/jev-rag-benchmark`](https://github.com/erendikmenn/jev-rag-benchmark) |
| [jev-rerank-bench](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-rerank-bench) | ★10+ | `mixed` | [`https://github.com/anessbelbati/jev-rerank-bench`](https://github.com/anessbelbati/jev-rerank-bench) |
| [jev-robot-control](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-robot-control) | ★10+ | `inconclusive` | [`https://github.com/openroboto-ai/jev-robot-control/blob/HEAD/docs/RESULTS.md`](https://github.com/openroboto-ai/jev-robot-control/blob/HEAD/docs/RESULTS.md) |
| [jev-search-rerank-eval](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-search-rerank-eval) | ★10+ | `mixed` | [`https://github.com/zhuyansen/jev-search-rerank-eval`](https://github.com/zhuyansen/jev-search-rerank-eval) |
| [pdf-race](https://kydlikebtc.github.io/awesome-jev/?lang=en#pdf-race) | ★10+ | — | [`https://github.com/goodrahstar/pdf-race`](https://github.com/goodrahstar/pdf-race) |
| [smartmoney-cub](https://kydlikebtc.github.io/awesome-jev/?lang=en#smartmoney-cub) | ★10+ | `mixed` | [`https://github.com/myc0576/SmartMoney-Cub/blob/HEAD/assets/benchmark/run.json`](https://github.com/myc0576/SmartMoney-Cub/blob/HEAD/assets/benchmark/run.json) |
| [typesafe-ai-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ai-benchmark) | ★10+ | `mixed` | [`https://github.com/iammrduncan/typesafe-ai-benchmark/blob/HEAD/docs/benchmarks/README.md`](https://github.com/iammrduncan/typesafe-ai-benchmark/blob/HEAD/docs/benchmarks/README.md) |
| [windtunnel](https://kydlikebtc.github.io/awesome-jev/?lang=en#windtunnel) | ★10+ | — | [`https://github.com/nekuda-ai/WindTunnel/blob/HEAD/results/2026-09-18-jev-mercury/PROVENANCE.md`](https://github.com/nekuda-ai/WindTunnel/blob/HEAD/results/2026-09-18-jev-mercury/PROVENANCE.md) |
| [decision-models-as-guardrails](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-models-as-guardrails) |  | — | [`https://dm-as-guardrails.raxitlabs.com`](https://dm-as-guardrails.raxitlabs.com) |
| [jev-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-benchmark) |  | `mixed` | [`https://github.com/wondertwins/jev-benchmark`](https://github.com/wondertwins/jev-benchmark) |
| [jev-code-review-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-code-review-benchmark) |  | `mixed` | [`https://github.com/gemanor/jev-code-review-benchmark/blob/HEAD/docs/results/README.md`](https://github.com/gemanor/jev-code-review-benchmark/blob/HEAD/docs/results/README.md) |
| [jev-korean-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-korean-benchmark) |  | `mixed` | [`https://github.com/mahlernim/jev-korean-benchmark`](https://github.com/mahlernim/jev-korean-benchmark) |
| [jev-little-airways](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-little-airways) |  | — | [`https://github.com/lbotinelly/jev-little-airways`](https://github.com/lbotinelly/jev-little-airways) |
| [jev-ood-calibration](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ood-calibration) |  | `mixed` | [`https://github.com/scienthoon/jev-ood-calibration`](https://github.com/scienthoon/jev-ood-calibration) |
| [jevbench-human-disagreement](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevbench-human-disagreement) |  | `mixed` | [`https://doi.org/10.5281/zenodo.22971491`](https://doi.org/10.5281/zenodo.22971491) |
| [decisionmodelhub-support-routing](https://kydlikebtc.github.io/awesome-jev/?lang=en#decisionmodelhub-support-routing) |  | — | [`https://decisionmodelhub.com/benchmarks/support-routing`](https://decisionmodelhub.com/benchmarks/support-routing) |

<a id="wire-unread"></a>

## Interfaces of alternatives nobody has read in the cited files · 人和模型都还没有在所引文件中读过的替代实现接口

The row's `wire` record cites a file with neither `read_on` nor `model_read_on`: a script or a model read the project's code for its route, its yes/no spelling, where its answers come from and whether it calls Jev to compare, and no person has checked since. Every value is backed by a string in a cited file, which the weekly `claims` run re-reads; whether the strings mean what the fields say is the reading. The records first filled in on 2026-09-28 were read by a model; [method.md](method.md) says how. [compatibility.md](compatibility.md#7-compatible-interfaces-that-are-not-jev) shows every field.

该行的 `wire` 记录所引文件中有的既没有 `read_on` 也没有 `model_read_on`：由脚本或模型阅读项目代码，得出其路由、是/否题型的写法、答案来自哪里、是否调用 Jev 做对比，此后没有人核对过。每个值都有所引文件中的一段字符串作依据，每周的 `claims` 任务会重读这些字符串；这些字符串是否真如字段所说，则要靠人读。2026-09-28 首次填写的记录由模型阅读得出，做法见 [method.md](method.md)。全部字段见 [compatibility.md](compatibility.md#7-compatible-interfaces-that-are-not-jev)。

To take a row off, read each file in `wire.source` against every field, correct or remove any field the files do not show, and set `read_on` on each source to the day you read it (see the `wire` field rules in [CONTRIBUTING](../CONTRIBUTING.md#field-rules)). A model that reads them sets `model_read_on` instead, which moves the row to [Read or written by a model](#model-read).

移出方法：对照 `wire.source` 中的每个文件逐项核读，改正或删去文件里看不出的字段，再把每个来源的 `read_on` 设为核读当天（见 [CONTRIBUTING](../CONTRIBUTING.md#field-rules) 中关于 `wire` 的字段规则）。由模型核读时改写 `model_read_on`，该行会移到[模型读过或撰写](#model-read)一节。

| Row · 行 | Stars · 星标 | Weights · 权重 | Cited files · 引用的文件 |
| --- | --- | --- | --- |
| [jaredpalmer-kev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jaredpalmer-kev) | ★10k+ | `open` | `kev/serve.py` `kev/api.py` `playground/scripts/jev-evaluate.mjs` |
| [laya-nandhakishorm](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-nandhakishorm) | ★10k+ | `open` | `laya/serve.py` `laya/agent.py` `laya/router.py` `research/benchmarks/feishu_zh/run.py` |
| [decider](https://kydlikebtc.github.io/awesome-jev/?lang=en#decider) | ★1k+ | `open` | `decider/serve.py` `decider/systemone.py` `README.md` |
| [nanojev](https://kydlikebtc.github.io/awesome-jev/?lang=en#nanojev) | ★1k+ | `open` | `scripts/serve_decisions.py` `scripts/predict_toy_decisions.py` `scripts/jev_probe.mjs` |
| [jeff](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeff) | ★100+ | `open` | `src/jeff/server/app.py` `src/jeff/core/schemas.py` `src/jeff/server/config.py` `bench/jevbench.py` |
| [localjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#localjev) | ★100+ | `open` | `src/server.ts` `src/types.ts` `src/config.ts` |
| [open-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#open-jev) | ★100+ | `open` | `openjev/server.py` `openjev/systemone.py` `openjev/scorer.py` |
| [open-jev-zefan-cai](https://kydlikebtc.github.io/awesome-jev/?lang=en#open-jev-zefan-cai) | ★100+ | `open` | `jev/server.py` `jev/api.py` `README.md` |
| [openjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#openjev) | ★100+ | `open` | `openjev/api.py` `openjev/engine.py` `openjev/config.py` |
| [openjev-siliconlabai](https://kydlikebtc.github.io/awesome-jev/?lang=en#openjev-siliconlabai) | ★100+ | `proxy` | `server/index.ts` `src/lib/evaluate.ts` |
| [openjev-sglang](https://kydlikebtc.github.io/awesome-jev/?lang=en#openjev-sglang) | ★100+ | `open` | `src/openjev/api.py` `src/openjev/models.py` `src/openjev/defaults.py` `evals/boolq.py` |
| [rizzo-flow](https://kydlikebtc.github.io/awesome-jev/?lang=en#rizzo-flow) | ★100+ | `open` | `src/rizzo_flow/api.py` `src/rizzo_flow/compat.py` `src/rizzo_flow/config.py` |
| [simple-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#simple-jev) | ★100+ | `open` | `hf-server/hf_server.py` `eval/benchmarks/jev-1.13/2026-09-20/RUN.md` |
| [von](https://kydlikebtc.github.io/awesome-jev/?lang=en#von) | ★100+ | `open` | `src/von/server.py` `src/von/types.py` `src/von/backends/option_marker_backend.py` |

<a id="thresholds-unread"></a>

## Thresholds nobody has read in the cited file · 人和模型都还没有在所引文件中读过的阈值

The row's `observed_thresholds` has an item with neither `read_on` nor `model_read_on`: a script or a model read the cited file for the constants it compares a Jev answer with, and no person has checked since. Each item's `source` is a string in `evidence.matched`, which the weekly `claims` run re-reads, and its `value` is written in it; which answer the constant is compared with, and what the code does on each side, is the reading. They are what the project chose, not recommendations. The thresholds first recorded on 2026-09-28 were read by a model; [method.md](method.md) says how.

该行的 `observed_thresholds` 中有条目既没有 `read_on` 也没有 `model_read_on`：由脚本或模型阅读所引文件，找出其中与 Jev 答案比较的常量，此后没有人核对过。每个条目的 `source` 是 `evidence.matched` 中的一段字符串，每周的 `claims` 任务会重读它，`value` 就写在其中；常量与哪个答案比较、两侧代码各做什么，则要靠人读。这些是该项目自己的选择，不是推荐值。2026-09-28 首次记录的阈值由模型阅读得出，做法见 [method.md](method.md)。

To take a row off, read the cited file against every item: correct `question_type`, `compares` and `decision`, remove any item that is not a decision on a Jev answer, and set each item's `read_on` to the day you read it (see the `observed_thresholds` field rules in [CONTRIBUTING](../CONTRIBUTING.md#field-rules)). A model that reads them sets `model_read_on` instead, which moves the row to [Read or written by a model](#model-read).

移出方法：对照所引文件逐条核读，改正 `question_type`、`compares` 和 `decision`，删去不是基于 Jev 答案做决定的条目，再把每个条目的 `read_on` 设为核读当天（见 [CONTRIBUTING](../CONTRIBUTING.md#field-rules) 中关于 `observed_thresholds` 的字段规则）。由模型核读时改写 `model_read_on`，该行会移到[模型读过或撰写](#model-read)一节。

| Row · 行 | Stars · 星标 | Thresholds · 阈值 | Cited file · 引用的文件 |
| --- | --- | --- | --- |
| [classifier-dev](https://kydlikebtc.github.io/awesome-jev/?lang=en#classifier-dev) | ★100+ | `noul probability 0.7` | [`src/jev.ts`](https://github.com/mrmps/classifier-dev/blob/HEAD/src/jev.ts) |
| [jev-social](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-social) | ★100+ | `choice confidence 0.35` | [`src/actions.js`](https://github.com/socai-io/jev-social/blob/HEAD/src/actions.js) |
| [macbrow](https://kydlikebtc.github.io/awesome-jev/?lang=en#macbrow) | ★100+ | `choice confidence 0.6` | [`macbrow/generator.py`](https://github.com/timpratim/macbrow/blob/HEAD/macbrow/generator.py) |
| [neo4jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#neo4jev) | ★100+ | `choice probability 0.05` `noul probability 0.5` | [`src/neo4jev/navigator.py`](https://github.com/jexp/neo4jev/blob/HEAD/src/neo4jev/navigator.py) |
| [unclutter](https://kydlikebtc.github.io/awesome-jev/?lang=en#unclutter) | ★100+ | `choice confidence 0.9` | [`lib/jev.ts`](https://github.com/kitze/unclutter/blob/HEAD/lib/jev.ts) |
| [vexjoy-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#vexjoy-agent) | ★100+ | `noul probability 0.5` `noul probability 0.35` | [`plugins/jev-auto-compact/hooks/jev-auto-compact.mjs`](https://github.com/notque/vexjoy-agent/blob/HEAD/plugins/jev-auto-compact/hooks/jev-auto-compact.mjs) |
| [ask-jev-skill](https://kydlikebtc.github.io/awesome-jev/?lang=en#ask-jev-skill) | ★10+ | `noul probability 0.7` `noul probability 0.3` `choice confidence 0.6` | [`scripts/askjev.py`](https://github.com/shantanugoel/ask-jev-skill/blob/HEAD/scripts/askjev.py) |
| [cmd-mod-jev-nudge](https://kydlikebtc.github.io/awesome-jev/?lang=en#cmd-mod-jev-nudge) | ★10+ | `noul probability 0.5` | [`src/protocol.ts`](https://github.com/CommandCodeAI/cmd-mod-jev-nudge/blob/HEAD/src/protocol.ts) |
| [codex-jev-router-suenot](https://kydlikebtc.github.io/awesome-jev/?lang=en#codex-jev-router-suenot) | ★10+ | `noul probability 0.8` `choice confidence 0.75` | [`src/router.mjs`](https://github.com/suenot/codex-jev-router/blob/HEAD/src/router.mjs) |
| [hono-jev-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#hono-jev-router) | ★10+ | `noul probability 0.5` | [`src/index.ts`](https://github.com/yusukebe/hono-jev-router/blob/HEAD/src/index.ts) |
| [jev-belay](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-belay) | ★10+ | `noul probability 0.7` `noul probability 0.5` `choice confidence 0.4` | [`belay.mjs`](https://github.com/valentynkit/jev-belay/blob/HEAD/belay.mjs) |
| [jev-mobile-xinwang-nwpu](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mobile-xinwang-nwpu) | ★10+ | `noul probability 0.5` | [`jev_mobile/model.py`](https://github.com/xinwang-nwpu/jev-mobile/blob/HEAD/jev_mobile/model.py) |
| [jevgpt](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgpt) | ★10+ | `noul probability 0.9` | [`src/jevgpt/sampler.py`](https://github.com/Bewinxed/jevgpt/blob/HEAD/src/jevgpt/sampler.py) |
| [jevpdf](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevpdf) | ★10+ | `noul probability 0.55` `noul probability 0.3` | [`src/lib/jev-config.ts`](https://github.com/kylemclaren/jevpdf/blob/HEAD/src/lib/jev-config.ts) |
| [alphaoptimizer](https://kydlikebtc.github.io/awesome-jev/?lang=en#alphaoptimizer) |  | `noul probability 0.8` `noul probability 0.2` | [`dist/src/providers/jev.js`](https://github.com/alpha-tales/alphaoptimizer/blob/HEAD/dist/src/providers/jev.js) |
| [ask-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#ask-jev) |  | `choice confidence 0.85` | [`scripts/jev_context.py`](https://github.com/logicrw/ask-jev/blob/HEAD/scripts/jev_context.py) |
| [browser-use-olympics](https://kydlikebtc.github.io/awesome-jev/?lang=en#browser-use-olympics) |  | `noul probability 0.85` `noul probability 0.7` | [`almond-fastloop.mjs`](https://github.com/eriestra/browser-use-olympics/blob/HEAD/almond-fastloop.mjs) |
| [construct-auto-classifier](https://kydlikebtc.github.io/awesome-jev/?lang=en#construct-auto-classifier) |  | `noul probability 0.7` `choice confidence 0.6` `choice probability 0.6` | [`src/classifier/jev-client.ts`](https://github.com/godspede/construct-auto-classifier/blob/HEAD/src/classifier/jev-client.ts) |
| [jev-boe-demo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-boe-demo) |  | `noul probability 0.6` `score score 2` | [`pipeline/analyze.ts`](https://github.com/Tatuck/jev-boe-demo/blob/HEAD/pipeline/analyze.ts) |
| [jev-in-codex](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-in-codex) |  | `choice confidence 0.8` | [`src/labelling.ts`](https://github.com/teempai/jev-in-codex/blob/HEAD/src/labelling.ts) |
| [jev-mcp-spring](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-spring) |  | `noul probability 0.7` `noul probability 0.3` | [`src/main/java/dev/ashfaqbs/jevmcp/tools/JevTools.java`](https://github.com/Ashfaqbs/jev-mcp-spring/blob/HEAD/src/main/java/dev/ashfaqbs/jevmcp/tools/JevTools.java) |
| [jev-robotics-demo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-robotics-demo) |  | `noul probability 0.9` | [`jev_agent.py`](https://github.com/FazalAAli/jev-robotics-demo/blob/HEAD/jev_agent.py) |
| [jev-skill-scout](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill-scout) |  | `noul probability 0.3` | [`lib/scout.js`](https://github.com/karanb192/jev-skill-scout/blob/HEAD/lib/scout.js) |
| [jev-tetris-machinelearning-nerd](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-tetris-machinelearning-nerd) |  | `noul probability 0.75` `score score 2` `score confidence 0.55` | [`courtroom.py`](https://github.com/MachineLearning-Nerd/jev-tetris/blob/HEAD/courtroom.py) |
| [jev-voice-control](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-voice-control) |  | `noul probability 0.7` `choice confidence 0.3` | [`Sources/JevVoice/Agent/JevStepPlanner.swift`](https://github.com/chris-wozniczek/jev-voice-control/blob/HEAD/Sources/JevVoice/Agent/JevStepPlanner.swift) |
| [jevatar](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevatar) |  | `choice confidence 0.4` | [`server.ts`](https://github.com/AppChainAI/Jevatar/blob/HEAD/server.ts) |
| [jevcumber](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevcumber) |  | `choice confidence 0.75` | [`src/resolver.ts`](https://github.com/RubyBrewsday/jevcumber/blob/HEAD/src/resolver.ts) |
| [omp-jevens-classifier](https://kydlikebtc.github.io/awesome-jev/?lang=en#omp-jevens-classifier) |  | `choice probability 0.8` `noul probability 0.9` `noul probability 0.55` | [`jev.ts`](https://github.com/STRML/omp-jevens-classifier/blob/HEAD/jev.ts) |
| [river-run-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#river-run-typesafe) |  | `noul probability 0.5` | [`typesafe_pilot/pilot.py`](https://github.com/ashaazami/river-run-typesafe/blob/HEAD/typesafe_pilot/pilot.py) |

<a id="experimental"></a>

## Cited file shows an experimental Jev feature · 所引文件出现 Jev 的实验性功能

The weekly refresh found the request shape of one of Jev's experimental features in the file the row cites (`experimental_seen`, scripts/verify_claims.py): a Box question (Jev 1.14), or the images or long-context opt-in header. A text signal about that file, not a reading: it does not say the code uses the feature. Box is not one of the three primitives the catalogue counts, filters and picks between, so nothing else shows these rows apart.

每周刷新在该行引用的文件里发现了 Jev 某项实验性功能的请求结构（`experimental_seen`，scripts/verify_claims.py）：Box 问题（Jev 1.14），或图像、长上下文的启用请求头。这是关于该文件的文本信号，不是阅读结论，不说明代码确实使用了该功能。Box 不在目录统计、筛选和选择器所覆盖的三个原语之内，因此其他地方都不会单独列出这些行。

Nothing takes a row off but the file: the signal goes when the file no longer shows the shape. Read it to say in `notes` what the project does with the feature; when Box leaves the experimental tier, this list is where its rows are.

只有文件本身能让行移出：文件里不再出现该结构时，信号就会消失。读过之后，可以在 `notes` 里写明项目如何使用该功能；Box 结束实验阶段时，它的行就在这张表里。

| Row · 行 | Kind · 类型 | Cited file · 引用的文件 | Shows · 出现 |
| --- | --- | --- | --- |
| [1-million-emojis](https://kydlikebtc.github.io/awesome-jev/?lang=en#1-million-emojis) | `project` | [`packages/jev/src/index.ts`](https://github.com/cwdx/1-million-emojis/blob/HEAD/packages/jev/src/index.ts) | `images` |
| [ad-pattern-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#ad-pattern-lab) | `project` | [`lib/providers.mjs`](https://github.com/artemnovitckii/ad-pattern-lab/blob/HEAD/lib/providers.mjs) | `images` |
| [advocaat](https://kydlikebtc.github.io/awesome-jev/?lang=en#advocaat) | `sdk` | [`src/api.ts`](https://github.com/pithings/advocaat/blob/HEAD/src/api.ts) | `box` `images` `long-context` |
| [ai-laravel](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai-laravel) | `sdk` | [`src/Gateway/TypeSafeGateway.php`](https://github.com/laravel/ai/blob/HEAD/src/Gateway/TypeSafeGateway.php) | `images` |
| [ai-python](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai-python) | `sdk` | [`src/ai/providers/typesafe/protocol.py`](https://github.com/vercel-labs/ai-python/blob/HEAD/src/ai/providers/typesafe/protocol.py) | `images` |
| [android-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#android-use) | `plugin` | [`src/android_use/jev.py`](https://github.com/arcships/android-use/blob/HEAD/src/android_use/jev.py) | `images` |
| [antigravity-jev-skills](https://kydlikebtc.github.io/awesome-jev/?lang=en#antigravity-jev-skills) | `plugin` | [`jev-calibrated-decisions/scripts/jev.py`](https://github.com/ajackti/antigravity-jev-skills/blob/HEAD/jev-calibrated-decisions/scripts/jev.py) | `box` `images` `long-context` |
| [basura-vision](https://kydlikebtc.github.io/awesome-jev/?lang=en#basura-vision) | `project` | [`src/questions.js`](https://github.com/sipelepis/basura-vision/blob/HEAD/src/questions.js) | `box` |
| [brojev](https://kydlikebtc.github.io/awesome-jev/?lang=en#brojev) | `plugin` | [`internal/jev/jev.go`](https://github.com/barockok/brojev/blob/HEAD/internal/jev/jev.go) | `images` |
| [claude-referee](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-referee) | `plugin` | [`src/engine/client.ts`](https://github.com/ismaildasci/claude-referee/blob/HEAD/src/engine/client.ts) | `images` |
| [courtvision](https://kydlikebtc.github.io/awesome-jev/?lang=en#courtvision) | `project` | [`courtvision/decision/client.py`](https://github.com/aiden-guan/courtvision/blob/HEAD/courtvision/decision/client.py) | `images` |
| [decision-gate](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-gate) | `project` | [`lib/providers/typesafe.mjs`](https://github.com/zachlandes/decision-gate/blob/HEAD/lib/providers/typesafe.mjs) | `images` |
| [distill](https://kydlikebtc.github.io/awesome-jev/?lang=en#distill) | `project` | [`crates/codegen/distill-workspace/src/jev/client.rs`](https://github.com/samuelfaj/distill/blob/HEAD/crates/codegen/distill-workspace/src/jev/client.rs) | `long-context` |
| [doom-in-claude-code](https://kydlikebtc.github.io/awesome-jev/?lang=en#doom-in-claude-code) | `project` | [`bridge/jev_pilot.py`](https://github.com/abelardodiaz/doom-in-claude-code/blob/HEAD/bridge/jev_pilot.py) | `images` |
| [effect-ai-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#effect-ai-typesafe) | `integration` | [`packages/ai/typesafe/src/TypeSafeDecisionModel.ts`](https://github.com/Effect-TS/effect/blob/HEAD/packages/ai/typesafe/src/TypeSafeDecisionModel.ts) | `box` |
| [ex-regex](https://kydlikebtc.github.io/awesome-jev/?lang=en#ex-regex) | `project` | [`src/exregex/backends.py`](https://github.com/nothans/ex-regex/blob/HEAD/src/exregex/backends.py) | `images` `long-context` |
| [example-fan-out](https://kydlikebtc.github.io/awesome-jev/?lang=en#example-fan-out) | `snippet` | [`examples/03-fan-out/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/03-fan-out/main.py) | `long-context` |
| [fastbrowse](https://kydlikebtc.github.io/awesome-jev/?lang=en#fastbrowse) | `project` | [`crates/fastbrowse-clients/src/system_one.rs`](https://github.com/agent-labs-dev/fastbrowse/blob/HEAD/crates/fastbrowse-clients/src/system_one.rs) | `images` `long-context` |
| [geodecisions](https://kydlikebtc.github.io/awesome-jev/?lang=en#geodecisions) | `benchmark` | [`src/modules/typesafe_jev.py`](https://github.com/cruiseresearchgroup/geodecisions/blob/HEAD/src/modules/typesafe_jev.py) | `images` |
| [hermes-jev-skills](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-jev-skills) | `plugin` | [`jevkit/client.py`](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py) | `box` |
| [hermes-loopguard](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-loopguard) | `plugin` | [`src/hermes_loopguard/backends/typesafe.py`](https://github.com/DECRUX9812/hermes-loopguard/blob/HEAD/src/hermes_loopguard/backends/typesafe.py) | `images` |
| [hindsight](https://kydlikebtc.github.io/awesome-jev/?lang=en#hindsight) | `project` | [`hindsight-api-slim/hindsight_api/engine/decision_model.py`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-api-slim/hindsight_api/engine/decision_model.py) | `images` |
| [jev-autoyolo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-autoyolo) | `project` | [`backend/app/services/jev_service.py`](https://github.com/DreamBlooms/Jev-AutoYOLO/blob/HEAD/backend/app/services/jev_service.py) | `box` `images` |
| [jev-box-study](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-box-study) | `case-study` | [`app/api/check.js`](https://github.com/RINNECODER/jev-box-study/blob/HEAD/app/api/check.js) | `box` `images` |
| [jev-box-tracking](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-box-tracking) | `project` | [`src/jev_box_tracking/client.py`](https://github.com/BenCaunt/jev-box-tracking/blob/HEAD/src/jev_box_tracking/client.py) | `box` `images` |
| [jev-cli](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cli) | `sdk` | [`src/jev_cli/__init__.py`](https://github.com/tumf/jev-cli/blob/HEAD/src/jev_cli/__init__.py) | `images` |
| [jev-codex-plugin](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-codex-plugin) | `plugin` | [`source/jev-workflows/src/contracts.ts`](https://github.com/integrate-your-mind/jev-codex-plugin/blob/HEAD/source/jev-workflows/src/contracts.ts) | `box` |
| [jev-compare](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-compare) | `sdk` | [`src/compare.ts`](https://github.com/sixdjango/jev-compare/blob/HEAD/src/compare.ts) | `images` |
| [jev-connector](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-connector) | `plugin` | [`includes/class-client.php`](https://github.com/juanlentino/tribar-connector-for-typesafe-jev/blob/HEAD/includes/class-client.php) | `long-context` |
| [jev-docs-zh](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-docs-zh) | `project` | [`dist/assets/search-index.js`](https://github.com/datawhalechina/jev-cookbook/blob/HEAD/dist/assets/search-index.js) | `images` `long-context` |
| [jev-dotnet](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dotnet) | `sdk` | [`src/Jev.Client/JevClient.cs`](https://github.com/CMaintz/jev-dotnet/blob/HEAD/src/Jev.Client/JevClient.cs) | `images` `long-context` |
| [jev-engineering-cookbook](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-engineering-cookbook) | `tutorial` | [`src/jev_cookbook/live.py`](https://github.com/Jev-Engineering/cookbook/blob/HEAD/src/jev_cookbook/live.py) | `images` `long-context` |
| [jev-factorio](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-factorio) | `project` | [`jev_factorio/brain.py`](https://github.com/kgaspard/jev-factorio/blob/HEAD/jev_factorio/brain.py) | `box` |
| [jev-job-by-job](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-job-by-job) | `article` | [`tests/jev.py`](https://github.com/WeBuildDatabases/jev-job-by-job/blob/HEAD/tests/jev.py) | `box` `images` |
| [jev-kataras](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-kataras) | `sdk` | [`client.go`](https://github.com/kataras/jev/blob/HEAD/client.go) | `images` `long-context` |
| [jev-lab-brendanh18](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-lab-brendanh18) | `project` | [`jev/client.py`](https://github.com/BrendanH18/jev-lab/blob/HEAD/jev/client.py) | `box` |
| [jev-layer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-layer) | `integration` | [`src/providers/typesafe.mjs`](https://github.com/typakon4/jev-layer/blob/HEAD/src/providers/typesafe.mjs) | `images` |
| [jev-review-cntryl](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-review-cntryl) | `project` | [`src/jev.ts`](https://github.com/cntryl/jev-review/blob/HEAD/src/jev.ts) | `long-context` |
| [jev-skills](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skills) | `plugin` | [`src/jev_skills/core.py`](https://github.com/n23eos/jev-skills/blob/HEAD/src/jev_skills/core.py) | `long-context` |
| [jev-style](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-style) | `alternative` | [`jev_style/client.py`](https://github.com/lawrence3699/jev-style/blob/HEAD/jev_style/client.py) | `images` |
| [jev-ts-repl](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ts-repl) | `project` | [`src/typesafe/client.ts`](https://github.com/aoprisan/jev-ts-repl/blob/HEAD/src/typesafe/client.ts) | `images` `long-context` |
| [jev-workflow](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-workflow) | `plugin` | [`plugins/jev/skills/jev-decisions/scripts/jev_workflow/capabilities.py`](https://github.com/westjean/jev-workflow/blob/HEAD/plugins/jev/skills/jev-decisions/scripts/jev_workflow/capabilities.py) | `images` |
| [jev4mellea](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev4mellea) | `integration` | [`src/mellea_jev/providers/typesafe.py`](https://github.com/SoundBlaster/Jev4Mellea/blob/HEAD/src/mellea_jev/providers/typesafe.py) | `images` |
| [jevalkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevalkit) | `benchmark` | [`jevalkit/models/jev.py`](https://github.com/valen-team/jevalkit/blob/HEAD/jevalkit/models/jev.py) | `images` `long-context` |
| [jevcards](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevcards) | `project` | [`server/jev.ts`](https://github.com/Jose-Sabater/jevcards/blob/HEAD/server/jev.ts) | `box` `images` |
| [jevclient](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevclient) | `sdk` | [`jevclient/const.py`](https://github.com/AboveColin/jevclient/blob/HEAD/jevclient/const.py) | `images` |
| [jevgag](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgag) | `project` | [`ddag/experiments/10_jev_critic/jcd.py`](https://github.com/j1s4nn/JevGAG/blob/HEAD/ddag/experiments/10_jev_critic/jcd.py) | `images` |
| [jevi](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevi) | `project` | [`src/provider.rs`](https://github.com/bitomule/jevi/blob/HEAD/src/provider.rs) | `images` |
| [jevmoji](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmoji) | `project` | [`js/jev-chunked.js`](https://github.com/cheeaun/jevmoji/blob/HEAD/js/jev-chunked.js) | `long-context` |
| [jevner](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevner) | `project` | [`jevner/ner.py`](https://github.com/vortezwohl/JevNER/blob/HEAD/jevner/ner.py) | `long-context` |
| [jevreel](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevreel) | `plugin` | [`src/jevreel/judge.py`](https://github.com/DeepAleph/jevreel/blob/HEAD/src/jevreel/judge.py) | `images` `long-context` |
| [jevsnap](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevsnap) | `project` | [`desktop/src/core/jevClient.ts`](https://github.com/brainstormity/jevsnap/blob/HEAD/desktop/src/core/jevClient.ts) | `box` `images` |
| [jevvium](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevvium) | `project` | [`src/providers/jev.ts`](https://github.com/AndresCarreonDiaz/jevvium/blob/HEAD/src/providers/jev.ts) | `box` `images` |
| [jevway](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevway) | `integration` | [`src/jev/model.ts`](https://github.com/AbdallahAHO/jevway/blob/HEAD/src/jev/model.ts) | `images` |
| [judgment](https://kydlikebtc.github.io/awesome-jev/?lang=en#judgment) | `sdk` | [`src/client.rs`](https://github.com/chussenot/judgment/blob/HEAD/src/client.rs) | `images` `long-context` |
| [judgy](https://kydlikebtc.github.io/awesome-jev/?lang=en#judgy) | `sdk` | [`src/providers/systemone/index.ts`](https://github.com/feuersteiner/judgy/blob/HEAD/src/providers/systemone/index.ts) | `images` |
| [legends-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#legends-jev) | `plugin` | [`legends_jev/core.py`](https://github.com/avalonreset/legends-jev/blob/HEAD/legends_jev/core.py) | `box` `images` `long-context` |
| [mobile-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#mobile-jev) | `project` | [`src/mobilerun_agents/agent/action_selector/decision_model/typesafe.py`](https://github.com/droidrun/mobilerun-agents/blob/HEAD/src/mobilerun_agents/agent/action_selector/decision_model/typesafe.py) | `box` `images` |
| [nouli](https://kydlikebtc.github.io/awesome-jev/?lang=en#nouli) | `project` | [`nouli-cli/src/connect/recipes.rs`](https://github.com/nouli-ai/nouli/blob/HEAD/nouli-cli/src/connect/recipes.rs) | `images` |
| [opencode-decisions](https://kydlikebtc.github.io/awesome-jev/?lang=en#opencode-decisions) | `plugin` | [`src/index.ts`](https://github.com/atvari-eu/opencode-decisions/blob/HEAD/src/index.ts) | `long-context` |
| [opencode-zen-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#opencode-zen-jev) | `integration` | [`packages/ai/src/providers/opencode.ts`](https://github.com/anomalyco/opencode/blob/HEAD/packages/ai/src/providers/opencode.ts) | `images` |
| [photo-ferret](https://kydlikebtc.github.io/awesome-jev/?lang=en#photo-ferret) | `project` | [`server/jev.ts`](https://github.com/jonessteven/photo-ferret/blob/HEAD/server/jev.ts) | `images` |
| [playjev-moeclubm](https://kydlikebtc.github.io/awesome-jev/?lang=en#playjev-moeclubm) | `project` | [`server/proxy.mjs`](https://github.com/MoeclubM/PlayJev/blob/HEAD/server/proxy.mjs) | `images` |
| [pydantic-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#pydantic-ai) | `project` | [`pydantic_ai_slim/pydantic_ai/models/typesafe.py`](https://github.com/pydantic/pydantic-ai/blob/HEAD/pydantic_ai_slim/pydantic_ai/models/typesafe.py) | `images` |
| [reflex-computer-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#reflex-computer-use) | `plugin` | [`reflexcu/core.py`](https://github.com/8itlab/reflex-computer-use/blob/HEAD/reflexcu/core.py) | `box` `images` |
| [s1flow](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1flow) | `sdk` | [`src/s1flow/client/providers/typesafe.py`](https://github.com/gotalab/s1flow/blob/HEAD/src/s1flow/client/providers/typesafe.py) | `images` |
| [s1mb](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1mb) | `benchmark` | [`evaluator/src/s1mb/adapters/typesafe.py`](https://github.com/hotchpotch/S1MB/blob/HEAD/evaluator/src/s1mb/adapters/typesafe.py) | `images` |
| [scala-jev-sdk](https://kydlikebtc.github.io/awesome-jev/?lang=en#scala-jev-sdk) | `sdk` | [`core/src/main/scala/io/github/ticofab/jev/JevClient.scala`](https://github.com/ticofab/scala-jev-sdk/blob/HEAD/core/src/main/scala/io/github/ticofab/jev/JevClient.scala) | `images` `long-context` |
| [system-one-computer-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-computer-use) | `project` | [`jev_agent.py`](https://github.com/brainstormity/system-one-computer-use/blob/HEAD/jev_agent.py) | `box` `images` |
| [system-one-desplega-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-desplega-ai) | `sdk` | [`packages/ai/src/providers.ts`](https://github.com/desplega-ai/system-one/blob/HEAD/packages/ai/src/providers.ts) | `images` |
| [system2](https://kydlikebtc.github.io/awesome-jev/?lang=en#system2) | `sdk` | [`system2/src/client.rs`](https://github.com/jhartquist/system2/blob/HEAD/system2/src/client.rs) | `images` `long-context` |
| [tenbin](https://kydlikebtc.github.io/awesome-jev/?lang=en#tenbin) | `plugin` | [`skills/tenbin/scripts/evaluate.py`](https://github.com/simota/tenbin/blob/HEAD/skills/tenbin/scripts/evaluate.py) | `images` |
| [thinkthen](https://kydlikebtc.github.io/awesome-jev/?lang=en#thinkthen) | `sdk` | [`crates/thinkthen/src/core/adapter/systemone.rs`](https://github.com/botassembly/thinkthen/blob/HEAD/crates/thinkthen/src/core/adapter/systemone.rs) | `images` |
| [typed-evals](https://kydlikebtc.github.io/awesome-jev/?lang=en#typed-evals) | `project` | [`typed_evals/backends/jev.py`](https://github.com/TrustifAI/typed_evals/blob/HEAD/typed_evals/backends/jev.py) | `images` |
| [typesafe-ai-ruby](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ai-ruby) | `sdk` | [`lib/typesafe/constants.rb`](https://github.com/hnegishi/typesafe-ai-ruby/blob/HEAD/lib/typesafe/constants.rb) | `images` `long-context` |
| [typesafe-ai-rust-sdk](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ai-rust-sdk) | `sdk` | [`src/client.rs`](https://github.com/aoprisan/typesafe-ai-rust-sdk/blob/HEAD/src/client.rs) | `images` `long-context` |
| [typesafe-as-a-judge](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-as-a-judge) | `plugin` | [`server/judge.mjs`](https://github.com/E-FL/typesafe-as-a-judge/blob/HEAD/server/judge.mjs) | `long-context` |
| [typesafe-jev-workflows](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-jev-workflows) | `tutorial` | [`engine.mjs`](https://github.com/chaitanya-y/typesafe-jev-workflows/blob/HEAD/engine.mjs) | `images` |
| [typesafe-n8n-node](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-n8n-node) | `plugin` | [`nodes/TypeSafeAi/api.ts`](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai/blob/HEAD/nodes/TypeSafeAi/api.ts) | `images` |
| [typesafe-rust-sdk](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-rust-sdk) | `sdk` | [`src/request.rs`](https://github.com/phiat/typesafe-rust-sdk/blob/HEAD/src/request.rs) | `images` `long-context` |
| [typesafe-sdk-js](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-sdk-js) | `sdk` | [`src/types.ts`](https://github.com/typesafe-ai/typesafe-sdk-js/blob/HEAD/src/types.ts) | `box` |
| [typesafe-sdk-php-fox-islam](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-sdk-php-fox-islam) | `sdk` | [`src/TypeSafe.php`](https://github.com/Fox-Islam/typesafe-sdk-php/blob/HEAD/src/TypeSafe.php) | `images` |
| [unified-brain](https://kydlikebtc.github.io/awesome-jev/?lang=en#unified-brain) | `project` | [`codebase_qa_service.py`](https://github.com/DevLoops-ai/unified-brain/blob/HEAD/codebase_qa_service.py) | `long-context` |
| [wisp](https://kydlikebtc.github.io/awesome-jev/?lang=en#wisp) | `project` | [`jev.mjs`](https://github.com/nomanjack/wisp/blob/HEAD/jev.mjs) | `box` `images` |

<a id="model-read"></a>

## Read or written by a model, not yet checked by a person · 模型读过或撰写、尚无人核对

Since 2026-10-24 a model's reading is recorded apart from a person's: `patterns_model_read_on`, and `model_read_on` on the call site (`evidence`), a benchmark's `measurement`, each file of an alternative's `wire` and each threshold; a summary a model wrote is labelled `model-written`, and `question_types` on a row whose call site only a model has read is that model's reading too. Every surface shows these as a model's work, never as a person's. A row here left the lists above because a model read it, not because a person agreed: a model can misread a file in ways a person would not, so these rows are for a person to check, all of them or a sample.

自 2026-10-24 起，模型的阅读与人的阅读分开记录：`patterns_model_read_on`，以及调用点（`evidence`）、基准测试的 `measurement`、替代实现 `wire` 的每个文件和每个阈值上的 `model_read_on`；模型撰写的摘要标为 `model-written`；调用点只有模型读过的行，其 `question_types` 也是模型的阅读。所有页面都把这些显示为模型的工作，从不当作人的。这里的行离开上面各节，是因为模型读过，而不是因为有人认可：模型可能以人不会的方式读错文件，所以这些行留给人核对，全部或抽查。

To take a row off, check what the model read or wrote, correct anything it got wrong, and record your own reading: `patterns_reviewed`, `evidence.read_on` (after checking `question_types` against the call site), `measurement.read_on`, or `read_on` on each file or threshold; keep or rewrite a summary and set `summary_source` to `curated`. The model's date may stay beside yours: a person's reading supersedes it everywhere it is shown.

移出方法：核对模型读过或写下的内容，改正它弄错的地方，再记下你自己的阅读：`patterns_reviewed`、`evidence.read_on`（先对照调用点核对 `question_types`）、`measurement.read_on`，或每个文件、每个阈值上的 `read_on`；摘要则保留或改写，并把 `summary_source` 设为 `curated`。模型的日期可以留在你的旁边：凡是显示日期的地方，人的阅读都优先。

| Row · 行 | Stars · 星标 | A model's work, unchecked · 模型的工作（未经核对） |
| --- | --- | --- |
| [langchain](https://kydlikebtc.github.io/awesome-jev/?lang=en#langchain) | ★100k+ | `patterns` 2026-11-05 · `summary` |
| [opencode-zen-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#opencode-zen-jev) | ★100k+ | `call site` 2026-11-12 |
| [langchainjs-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#langchainjs-typesafe) | ★10k+ | `call site` 2026-11-19 · `question_types` |
| [adk-python](https://kydlikebtc.github.io/awesome-jev/?lang=en#adk-python) | ★10k+ | `patterns` 2026-12-17 · `call site` 2026-12-17 · `question_types` · `summary` |
| [agentscope](https://kydlikebtc.github.io/awesome-jev/?lang=en#agentscope) | ★10k+ | `patterns` 2026-11-12 · `call site` 2026-11-12 · `question_types` · `summary` |
| [ai-hedge-fund](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai-hedge-fund) | ★10k+ | `summary` |
| [bifrost-typesafe-gateway](https://kydlikebtc.github.io/awesome-jev/?lang=en#bifrost-typesafe-gateway) | ★10k+ | `patterns` 2026-11-05 |
| [hindsight](https://kydlikebtc.github.io/awesome-jev/?lang=en#hindsight) | ★10k+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [inbox-zero-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#inbox-zero-jev) | ★10k+ | `call site` 2026-11-05 · `question_types` |
| [laya-nandhakishorm](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-nandhakishorm) | ★10k+ | `summary` |
| [litellm](https://kydlikebtc.github.io/awesome-jev/?lang=en#litellm) | ★10k+ | `summary` |
| [oh-my-pi](https://kydlikebtc.github.io/awesome-jev/?lang=en#oh-my-pi) | ★10k+ | `patterns` 2026-11-05 · `call site` 2026-11-05 |
| [openwork](https://kydlikebtc.github.io/awesome-jev/?lang=en#openwork) | ★10k+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [opik-typesafe-tracker](https://kydlikebtc.github.io/awesome-jev/?lang=en#opik-typesafe-tracker) | ★10k+ | `patterns` 2026-11-05 |
| [pydantic-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#pydantic-ai) | ★10k+ | `patterns` 2026-11-05 · `summary` |
| [xerj](https://kydlikebtc.github.io/awesome-jev/?lang=en#xerj) | ★10k+ | `call site` 2026-10-26 · `question_types` · `summary` |
| [agentgateway-guardrail](https://kydlikebtc.github.io/awesome-jev/?lang=en#agentgateway-guardrail) | ★1k+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [agentrun](https://kydlikebtc.github.io/awesome-jev/?lang=en#agentrun) | ★1k+ | `patterns` 2026-11-26 · `call site` 2026-11-26 · `question_types` · `summary` |
| [ax](https://kydlikebtc.github.io/awesome-jev/?lang=en#ax) | ★1k+ | `patterns` 2026-11-05 · `summary` |
| [celesto](https://kydlikebtc.github.io/awesome-jev/?lang=en#celesto) | ★1k+ | `patterns` 2026-11-05 |
| [clm](https://kydlikebtc.github.io/awesome-jev/?lang=en#clm) | ★1k+ | `patterns` 2026-10-29 · `call site` 2026-10-29 · `summary` |
| [contextgem](https://kydlikebtc.github.io/awesome-jev/?lang=en#contextgem) | ★1k+ | `call site` 2026-11-06 · `question_types` · `summary` |
| [deep-searcher](https://kydlikebtc.github.io/awesome-jev/?lang=en#deep-searcher) | ★1k+ | `summary` |
| [deepchat-tool-permission](https://kydlikebtc.github.io/awesome-jev/?lang=en#deepchat-tool-permission) | ★1k+ | `call site` 2026-12-10 · `question_types` |
| [deepopen](https://kydlikebtc.github.io/awesome-jev/?lang=en#deepopen) | ★1k+ | `patterns` 2026-10-29 · `call site` 2026-10-29 · `summary` |
| [gptcache](https://kydlikebtc.github.io/awesome-jev/?lang=en#gptcache) | ★1k+ | `summary` |
| [openharness](https://kydlikebtc.github.io/awesome-jev/?lang=en#openharness) | ★1k+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [http4k-connect-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#http4k-connect-typesafe) | ★1k+ | `call site` 2026-11-05 · `summary` |
| [jeff-firelex](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeff-firelex) | ★1k+ | `call site` 2026-11-12 · `summary` |
| [jev-seo-agricidaniel](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-seo-agricidaniel) | ★1k+ | `summary` |
| [jevgrep-dzhng](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgrep-dzhng) | ★1k+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [kody](https://kydlikebtc.github.io/awesome-jev/?lang=en#kody) | ★1k+ | `patterns` 2026-11-05 · `summary` |
| [ai-laravel](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai-laravel) | ★1k+ | `patterns` 2026-12-03 · `call site` 2026-12-03 · `question_types` · `summary` |
| [latitude-llm](https://kydlikebtc.github.io/awesome-jev/?lang=en#latitude-llm) | ★1k+ | `summary` |
| [laya](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya) | ★1k+ | `patterns` 2026-11-05 · `summary` |
| [laya-mlx](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-mlx) | ★1k+ | `call site` 2026-11-05 · `summary` |
| [memsearch](https://kydlikebtc.github.io/awesome-jev/?lang=en#memsearch) | ★1k+ | `patterns` 2026-11-05 · `summary` |
| [neohorse](https://kydlikebtc.github.io/awesome-jev/?lang=en#neohorse) | ★1k+ | `call site` 2026-10-26 · `summary` |
| [nimble](https://kydlikebtc.github.io/awesome-jev/?lang=en#nimble) | ★1k+ | `summary` |
| [ollaya](https://kydlikebtc.github.io/awesome-jev/?lang=en#ollaya) | ★1k+ | `call site` 2026-10-24 · `summary` |
| [reticle](https://kydlikebtc.github.io/awesome-jev/?lang=en#reticle) | ★1k+ | `summary` |
| [shapeshift](https://kydlikebtc.github.io/awesome-jev/?lang=en#shapeshift) | ★1k+ | `summary` |
| [startlux-decision](https://kydlikebtc.github.io/awesome-jev/?lang=en#startlux-decision) | ★1k+ | `call site` 2026-10-28 · `summary` |
| [strands-decider](https://kydlikebtc.github.io/awesome-jev/?lang=en#strands-decider) | ★1k+ | `call site` 2026-10-26 · `summary` |
| [typesafe-skills-repo](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-skills-repo) | ★1k+ | `patterns` 2026-11-05 |
| [vellum-assistant](https://kydlikebtc.github.io/awesome-jev/?lang=en#vellum-assistant) | ★1k+ | `patterns` 2026-11-05 · `summary` |
| [yao-agents](https://kydlikebtc.github.io/awesome-jev/?lang=en#yao-agents) | ★1k+ | `call site` 2026-11-12 · `summary` |
| [ten-levels-of-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#ten-levels-of-jev) | ★100+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [abide](https://kydlikebtc.github.io/awesome-jev/?lang=en#abide) | ★100+ | `summary` |
| [agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#agent) | ★100+ | `call site` 2026-11-19 |
| [agent-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#agent-router) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [ai-backends](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai-backends) | ★100+ | `patterns` 2026-12-17 · `call site` 2026-12-17 · `summary` |
| [ai-python](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai-python) | ★100+ | `patterns` 2026-12-10 · `call site` 2026-12-10 · `question_types` · `summary` |
| [aistock](https://kydlikebtc.github.io/awesome-jev/?lang=en#aistock) | ★100+ | `patterns` 2026-12-17 · `call site` 2026-12-17 · `question_types` · `summary` |
| [ai-cli](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai-cli) | ★100+ | `patterns` 2026-12-03 · `call site` 2026-12-03 · `question_types` · `summary` |
| [aiavatarkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#aiavatarkit) | ★100+ | `summary` |
| [apple-rag-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#apple-rag-mcp) | ★100+ | `call site` 2026-11-27 · `question_types` · `summary` |
| [arc-cua](https://kydlikebtc.github.io/awesome-jev/?lang=en#arc-cua) | ★100+ | `patterns` 2026-10-29 · `call site` 2026-10-29 · `question_types` · `summary` |
| [minecraft-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#minecraft-agent) | ★100+ | `patterns` 2026-12-03 · `call site` 2026-12-03 · `question_types` · `summary` |
| [astra-ares](https://kydlikebtc.github.io/awesome-jev/?lang=en#astra-ares) | ★100+ | `summary` |
| [atomic](https://kydlikebtc.github.io/awesome-jev/?lang=en#atomic) | ★100+ | `summary` |
| [awesome-jev-fatwang2](https://kydlikebtc.github.io/awesome-jev/?lang=en#awesome-jev-fatwang2) | ★100+ | `patterns` 2026-11-12 |
| [beebots](https://kydlikebtc.github.io/awesome-jev/?lang=en#beebots) | ★100+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [building-with-typesafe-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#building-with-typesafe-jev) | ★100+ | `patterns` 2026-11-12 · `call site` 2026-10-24 · `question_types` · `summary` |
| [classifier-dev](https://kydlikebtc.github.io/awesome-jev/?lang=en#classifier-dev) | ★100+ | `summary` |
| [claude-x-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-x-jev) | ★100+ | `call site` 2026-10-30 · `question_types` · `summary` |
| [runline](https://kydlikebtc.github.io/awesome-jev/?lang=en#runline) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [coding-agent-toolkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#coding-agent-toolkit) | ★100+ | `call site` 2026-11-27 · `question_types` · `summary` |
| [compact-adviser](https://kydlikebtc.github.io/awesome-jev/?lang=en#compact-adviser) | ★100+ | `summary` |
| [convex-evals](https://kydlikebtc.github.io/awesome-jev/?lang=en#convex-evals) | ★100+ | `patterns` 2026-10-29 · `call site` 2026-10-29 · `question_types` · `summary` |
| [crush-monitor](https://kydlikebtc.github.io/awesome-jev/?lang=en#crush-monitor) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [dasheng](https://kydlikebtc.github.io/awesome-jev/?lang=en#dasheng) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [decision-index](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-index) | ★100+ | `call site` 2026-10-30 · `summary` |
| [decision-cascade](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-cascade) | ★100+ | `call site` 2026-11-12 · `question_types` · `summary` |
| [deepdoc](https://kydlikebtc.github.io/awesome-jev/?lang=en#deepdoc) | ★100+ | `patterns` 2026-12-10 · `call site` 2026-12-10 · `question_types` · `summary` |
| [dsh-jev-luobosibing2](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-luobosibing2) | ★100+ | `call site` 2026-10-28 · `question_types` · `summary` |
| [distill](https://kydlikebtc.github.io/awesome-jev/?lang=en#distill) | ★100+ | `patterns` 2026-11-05 · `summary` |
| [djev](https://kydlikebtc.github.io/awesome-jev/?lang=en#djev) | ★100+ | `summary` |
| [djev-spark](https://kydlikebtc.github.io/awesome-jev/?lang=en#djev-spark) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [docjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#docjev) | ★100+ | `summary` |
| [nace-ai-drex](https://kydlikebtc.github.io/awesome-jev/?lang=en#nace-ai-drex) | ★100+ | `call site` 2026-10-25 · `question_types` |
| [embodied-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#embodied-jev) | ★100+ | `summary` |
| [fastbrowse](https://kydlikebtc.github.io/awesome-jev/?lang=en#fastbrowse) | ★100+ | `call site` 2026-11-05 · `summary` |
| [flide](https://kydlikebtc.github.io/awesome-jev/?lang=en#flide) | ★100+ | `call site` 2026-11-06 · `summary` |
| [foreman](https://kydlikebtc.github.io/awesome-jev/?lang=en#foreman) | ★100+ | `call site` 2026-11-05 |
| [formanator](https://kydlikebtc.github.io/awesome-jev/?lang=en#formanator) | ★100+ | `summary` |
| [herdr-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#herdr-jev) | ★100+ | `call site` 2026-11-28 · `question_types` · `summary` |
| [hey-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#hey-jev) | ★100+ | `patterns` 2026-10-29 · `call site` 2026-10-29 · `question_types` · `thresholds` 2026-10-29 · `summary` |
| [hippo-memory](https://kydlikebtc.github.io/awesome-jev/?lang=en#hippo-memory) | ★100+ | `call site` 2026-11-05 |
| [imajev](https://kydlikebtc.github.io/awesome-jev/?lang=en#imajev) | ★100+ | `call site` 2026-10-24 · `summary` |
| [instructor-php](https://kydlikebtc.github.io/awesome-jev/?lang=en#instructor-php) | ★100+ | `patterns` 2026-10-29 · `call site` 2026-10-29 · `question_types` · `summary` |
| [interlinked-cli](https://kydlikebtc.github.io/awesome-jev/?lang=en#interlinked-cli) | ★100+ | `summary` |
| [ippon](https://kydlikebtc.github.io/awesome-jev/?lang=en#ippon) | ★100+ | `call site` 2026-12-10 · `summary` |
| [jeeves-posthog](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeeves-posthog) | ★100+ | `call site` 2026-10-24 · `summary` |
| [jeff](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeff) | ★100+ | `summary` |
| [jegrep](https://kydlikebtc.github.io/awesome-jev/?lang=en#jegrep) | ★100+ | `summary` |
| [jev-cobusgreyling](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cobusgreyling) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [jevos-feder-cr](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevos-feder-cr) | ★100+ | `call site` 2026-10-24 · `summary` |
| [jev-gui-delegate](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-gui-delegate) | ★100+ | `patterns` 2026-10-29 · `call site` 2026-10-29 · `question_types` · `summary` |
| [jev-plays-pokemon-red-christianmat](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-plays-pokemon-red-christianmat) | ★100+ | `call site` 2026-10-24 · `summary` |
| [jev-workflow-builder](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-workflow-builder) | ★100+ | `patterns` 2026-12-10 · `call site` 2026-12-10 · `summary` |
| [jev-as-a-judge](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-as-a-judge) | ★100+ | `summary` |
| [jev-browser-ying-kai-liao](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-browser-ying-kai-liao) | ★100+ | `summary` |
| [jev-chat-jarvis-mac](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-chat-jarvis-mac) | ★100+ | `patterns` 2026-11-05 |
| [jev-chat-windows](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-chat-windows) | ★100+ | `patterns` 2026-11-05 |
| [jev-code-reviewer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-code-reviewer) | ★100+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [jev-doc-search](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-doc-search) | ★100+ | `call site` 2026-10-26 · `question_types` · `summary` |
| [jev-docs-zh](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-docs-zh) | ★100+ | `patterns` 2026-11-05 |
| [jev-dsh-decision](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dsh-decision) | ★100+ | `summary` |
| [jev-experiments](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-experiments) | ★100+ | `patterns` 2026-11-12 |
| [jev-forge](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-forge) | ★100+ | `summary` |
| [jev-foundation-models](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-foundation-models) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [jev-gateway](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-gateway) | ★100+ | `summary` |
| [jev-guard](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-guard) | ★100+ | `summary` |
| [jev-interaction](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-interaction) | ★100+ | `call site` 2026-11-27 · `question_types` · `summary` |
| [jev-job-search](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-job-search) | ★100+ | `call site` 2026-11-19 · `question_types` · `summary` |
| [jev-lint](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-lint) | ★100+ | `summary` |
| [jev-mem](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mem) | ★100+ | `summary` |
| [jev-router-gargpratyush](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-gargpratyush) | ★100+ | `patterns` 2026-12-03 · `call site` 2026-12-03 · `question_types` · `summary` |
| [jev-skill-wuyoscar](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill-wuyoscar) | ★100+ | `patterns` 2026-11-05 |
| [jev-style](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-style) | ★100+ | `call site` 2026-10-24 · `summary` |
| [jev-trade](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-trade) | ★100+ | `summary` |
| [jev-use-savka777](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-use-savka777) | ★100+ | `summary` |
| [jev-voice](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-voice) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [jev-webmcp-extension](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-webmcp-extension) | ★100+ | `summary` |
| [jev4pg](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev4pg) | ★100+ | `call site` 2026-10-26 · `question_types` · `summary` |
| [jeva](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeva) | ★100+ | `call site` 2026-10-28 · `summary` |
| [jevals](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevals) | ★100+ | `summary` |
| [jevbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevbench) | ★100+ | `summary` |
| [jevbox](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevbox) | ★100+ | `patterns` 2026-11-26 · `call site` 2026-11-26 · `question_types` · `summary` |
| [jevchat](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevchat) | ★100+ | `patterns` 2026-11-19 |
| [jevgrep-nassim-arifette](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgrep-nassim-arifette) | ★100+ | `summary` |
| [jevharness](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevharness) | ★100+ | `summary` |
| [jevk5](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevk5) | ★100+ | `summary` |
| [jevlint-indxdev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlint-indxdev) | ★100+ | `call site` 2026-11-27 · `question_types` · `summary` |
| [jevlint-codegirl-007](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlint-codegirl-007) | ★100+ | `call site` 2026-10-26 · `question_types` · `summary` |
| [jevmail](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmail) | ★100+ | `call site` 2026-12-04 · `question_types` · `summary` |
| [jevmem](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmem) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [jevmind](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmind) | ★100+ | `patterns` 2026-11-12 |
| [jgrep](https://kydlikebtc.github.io/awesome-jev/?lang=en#jgrep) | ★100+ | `summary` |
| [jiwo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jiwo) | ★100+ | `call site` 2026-10-26 · `summary` |
| [keel](https://kydlikebtc.github.io/awesome-jev/?lang=en#keel) | ★100+ | `patterns` 2026-10-29 · `call site` 2026-10-29 · `question_types` · `thresholds` 2026-10-29 · `summary` |
| [laya-php](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-php) | ★100+ | `call site` 2026-10-28 · `summary` |
| [laya-server](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-server) | ★100+ | `summary` |
| [laya-ultrafast](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-ultrafast) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [laya-vs-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-vs-jev) | ★100+ | `patterns` 2026-11-19 · `summary` |
| [llm-debugger-vscode](https://kydlikebtc.github.io/awesome-jev/?lang=en#llm-debugger-vscode) | ★100+ | `call site` 2026-10-28 · `question_types` · `thresholds` 2026-10-28 · `summary` |
| [macbrow](https://kydlikebtc.github.io/awesome-jev/?lang=en#macbrow) | ★100+ | `summary` |
| [micdrop](https://kydlikebtc.github.io/awesome-jev/?lang=en#micdrop) | ★100+ | `patterns` 2026-12-17 · `call site` 2026-12-17 · `question_types` · `summary` |
| [minuspod](https://kydlikebtc.github.io/awesome-jev/?lang=en#minuspod) | ★100+ | `patterns` 2026-12-17 · `call site` 2026-12-17 · `question_types` · `summary` |
| [mobile-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#mobile-jev) | ★100+ | `call site` 2026-12-17 |
| [onejev](https://kydlikebtc.github.io/awesome-jev/?lang=en#onejev) | ★100+ | `call site` 2026-10-24 · `summary` |
| [onlyread](https://kydlikebtc.github.io/awesome-jev/?lang=en#onlyread) | ★100+ | `call site` 2026-11-08 · `question_types` · `summary` |
| [ontosmith](https://kydlikebtc.github.io/awesome-jev/?lang=en#ontosmith) | ★100+ | `patterns` 2026-11-26 · `call site` 2026-11-26 · `question_types` · `summary` |
| [open-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#open-jev) | ★100+ | `summary` |
| [openai-scala-client](https://kydlikebtc.github.io/awesome-jev/?lang=en#openai-scala-client) | ★100+ | `call site` 2026-12-04 · `question_types` · `summary` |
| [openjev-siliconlabai](https://kydlikebtc.github.io/awesome-jev/?lang=en#openjev-siliconlabai) | ★100+ | `summary` |
| [openwhisper](https://kydlikebtc.github.io/awesome-jev/?lang=en#openwhisper) | ★100+ | `patterns` 2026-11-12 |
| [orchestkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#orchestkit) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [os1-her](https://kydlikebtc.github.io/awesome-jev/?lang=en#os1-her) | ★100+ | `call site` 2026-12-04 · `question_types` · `summary` |
| [phocinae-largha](https://kydlikebtc.github.io/awesome-jev/?lang=en#phocinae-largha) | ★100+ | `call site` 2026-10-26 · `summary` |
| [pi-durable-news-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-durable-news-agent) | ★100+ | `patterns` 2026-12-17 · `call site` 2026-12-17 · `question_types` · `summary` |
| [pi-fabric](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-fabric) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [practical-data](https://kydlikebtc.github.io/awesome-jev/?lang=en#practical-data) | ★100+ | `call site` 2026-11-27 · `question_types` · `summary` |
| [quicksilver](https://kydlikebtc.github.io/awesome-jev/?lang=en#quicksilver) | ★100+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [reflex-kshetrajna12](https://kydlikebtc.github.io/awesome-jev/?lang=en#reflex-kshetrajna12) | ★100+ | `call site` 2026-12-04 · `summary` |
| [req-llm](https://kydlikebtc.github.io/awesome-jev/?lang=en#req-llm) | ★100+ | `patterns` 2026-11-05 · `summary` |
| [rikkahub-sillytavern-android](https://kydlikebtc.github.io/awesome-jev/?lang=en#rikkahub-sillytavern-android) | ★100+ | `patterns` 2026-10-29 · `call site` 2026-10-29 · `question_types` · `summary` |
| [rizzo-flow](https://kydlikebtc.github.io/awesome-jev/?lang=en#rizzo-flow) | ★100+ | `summary` |
| [rsi-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#rsi-jev) | ★100+ | `call site` 2026-10-24 · `summary` |
| [siftrank](https://kydlikebtc.github.io/awesome-jev/?lang=en#siftrank) | ★100+ | `patterns` 2026-10-29 · `call site` 2026-10-29 · `question_types` · `summary` |
| [skillbox](https://kydlikebtc.github.io/awesome-jev/?lang=en#skillbox) | ★100+ | `call site` 2026-12-04 · `question_types` · `summary` |
| [smithers](https://kydlikebtc.github.io/awesome-jev/?lang=en#smithers) | ★100+ | `patterns` 2026-12-03 · `call site` 2026-11-05 · `question_types` · `summary` |
| [stanley-code](https://kydlikebtc.github.io/awesome-jev/?lang=en#stanley-code) | ★100+ | `patterns` 2026-11-19 · `summary` |
| [jev-semgrep](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-semgrep) | ★100+ | `call site` 2026-11-05 · `summary` |
| [system1-agents](https://kydlikebtc.github.io/awesome-jev/?lang=en#system1-agents) | ★100+ | `summary` |
| [taskuary](https://kydlikebtc.github.io/awesome-jev/?lang=en#taskuary) | ★100+ | `call site` 2026-12-10 · `question_types` · `summary` |
| [tax-doc-classifier](https://kydlikebtc.github.io/awesome-jev/?lang=en#tax-doc-classifier) | ★100+ | `summary` |
| [tev1](https://kydlikebtc.github.io/awesome-jev/?lang=en#tev1) | ★100+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [tiptour-macos](https://kydlikebtc.github.io/awesome-jev/?lang=en#tiptour-macos) | ★100+ | `call site` 2026-12-17 · `question_types` · `summary` |
| [typesafe-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-mcp) | ★100+ | `patterns` 2026-11-12 |
| [valen](https://kydlikebtc.github.io/awesome-jev/?lang=en#valen) | ★100+ | `call site` 2026-11-13 |
| [vector-graph-rag](https://kydlikebtc.github.io/awesome-jev/?lang=en#vector-graph-rag) | ★100+ | `summary` |
| [vexjoy-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#vexjoy-agent) | ★100+ | `summary` |
| [videoadguard](https://kydlikebtc.github.io/awesome-jev/?lang=en#videoadguard) | ★100+ | `patterns` 2026-11-26 · `call site` 2026-11-26 · `question_types` · `summary` |
| [vllm-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#vllm-jev) | ★100+ | `call site` 2026-10-24 · `summary` |
| [von](https://kydlikebtc.github.io/awesome-jev/?lang=en#von) | ★100+ | `summary` |
| [warrenduffer](https://kydlikebtc.github.io/awesome-jev/?lang=en#warrenduffer) | ★100+ | `summary` |
| [webctl](https://kydlikebtc.github.io/awesome-jev/?lang=en#webctl) | ★100+ | `patterns` 2026-11-12 · `summary` |
| [wrongstack](https://kydlikebtc.github.io/awesome-jev/?lang=en#wrongstack) | ★100+ | `summary` |
| [yielded-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#yielded-agent) | ★100+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [youtube-sponsor-detection](https://kydlikebtc.github.io/awesome-jev/?lang=en#youtube-sponsor-detection) | ★100+ | `summary` |
| [goutoujunshi-jev-chat](https://kydlikebtc.github.io/awesome-jev/?lang=en#goutoujunshi-jev-chat) | ★100+ | `call site` 2026-10-26 · `question_types` · `summary` |
| [slopgap](https://kydlikebtc.github.io/awesome-jev/?lang=en#slopgap) | ★10+ | `call site` 2026-12-18 · `question_types` · `summary` |
| [ad-pattern-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#ad-pattern-lab) | ★10+ | `call site` 2026-12-18 · `question_types` · `summary` |
| [adhere](https://kydlikebtc.github.io/awesome-jev/?lang=en#adhere) | ★10+ | `call site` 2026-11-06 · `question_types` · `summary` |
| [situation-puzzle](https://kydlikebtc.github.io/awesome-jev/?lang=en#situation-puzzle) | ★10+ | `patterns` 2026-11-12 · `call site` 2026-11-12 · `question_types` · `summary` |
| [android-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#android-use) | ★10+ | `call site` 2026-11-28 · `question_types` · `summary` |
| [anydecisionmodel](https://kydlikebtc.github.io/awesome-jev/?lang=en#anydecisionmodel) | ★10+ | `call site` 2026-12-24 |
| [archies-appstore-lookup](https://kydlikebtc.github.io/awesome-jev/?lang=en#archies-appstore-lookup) | ★10+ | `patterns` 2026-12-10 · `call site` 2026-12-10 · `question_types` · `summary` |
| [jev2ui](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev2ui) | ★10+ | `call site` 2026-11-09 · `question_types` · `summary` |
| [arbiter](https://kydlikebtc.github.io/awesome-jev/?lang=en#arbiter) | ★10+ | `call site` 2026-10-31 · `summary` |
| [ask-jev-kuhung](https://kydlikebtc.github.io/awesome-jev/?lang=en#ask-jev-kuhung) | ★10+ | `patterns` 2026-12-10 · `call site` 2026-12-05 · `question_types` · `summary` |
| [ask-jev-skill](https://kydlikebtc.github.io/awesome-jev/?lang=en#ask-jev-skill) | ★10+ | `patterns` 2026-11-26 |
| [atoma](https://kydlikebtc.github.io/awesome-jev/?lang=en#atoma) | ★10+ | `call site` 2026-11-06 · `question_types` · `summary` |
| [awesome-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#awesome-jev) | ★10+ | `patterns` 2026-12-10 |
| [brighto-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#brighto-router) | ★10+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [bud-decision-studio](https://kydlikebtc.github.io/awesome-jev/?lang=en#bud-decision-studio) | ★10+ | `call site` 2026-10-28 · `summary` |
| [call-coach-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#call-coach-ai) | ★10+ | `patterns` 2026-11-19 · `call site` 2026-11-05 |
| [captaincore](https://kydlikebtc.github.io/awesome-jev/?lang=en#captaincore) | ★10+ | `patterns` 2026-11-19 |
| [carve-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#carve-jev) | ★10+ | `call site` 2026-11-04 · `summary` |
| [choosekit](https://kydlikebtc.github.io/awesome-jev/?lang=en#choosekit) | ★10+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [clash-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#clash-jev) | ★10+ | `patterns` 2026-11-26 |
| [claude-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-router) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [claude-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-jev) | ★10+ | `summary` |
| [claude-referee](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-referee) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [clean-code-review](https://kydlikebtc.github.io/awesome-jev/?lang=en#clean-code-review) | ★10+ | `call site` 2026-12-05 · `question_types` · `summary` |
| [codeotter](https://kydlikebtc.github.io/awesome-jev/?lang=en#codeotter) | ★10+ | `call site` 2026-12-11 · `summary` |
| [codex-sift](https://kydlikebtc.github.io/awesome-jev/?lang=en#codex-sift) | ★10+ | `call site` 2026-11-28 · `question_types` · `summary` |
| [connect-tycoon](https://kydlikebtc.github.io/awesome-jev/?lang=en#connect-tycoon) | ★10+ | `call site` 2026-12-11 · `question_types` · `summary` |
| [cultivar](https://kydlikebtc.github.io/awesome-jev/?lang=en#cultivar) | ★10+ | `patterns` 2026-11-26 |
| [dbt-decisions](https://kydlikebtc.github.io/awesome-jev/?lang=en#dbt-decisions) | ★10+ | `call site` 2026-11-28 · `question_types` · `summary` |
| [decis](https://kydlikebtc.github.io/awesome-jev/?lang=en#decis) | ★10+ | `call site` 2026-10-24 · `summary` |
| [decision-cli](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-cli) | ★10+ | `call site` 2026-11-13 · `summary` |
| [decision-model-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-model-benchmark) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [doc-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#doc-router) | ★10+ | `summary` |
| [doom-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#doom-jev) | ★10+ | `call site` 2026-12-11 · `question_types` · `summary` |
| [drivesceneminer](https://kydlikebtc.github.io/awesome-jev/?lang=en#drivesceneminer) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [dsh-jev-plugin](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-plugin) | ★10+ | `call site` 2026-11-08 · `question_types` · `summary` |
| [dsh-jev-tools](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-tools) | ★10+ | `summary` |
| [dsh-plugin-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-plugin-jev) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [dspy-system-one-agent-patterns](https://kydlikebtc.github.io/awesome-jev/?lang=en#dspy-system-one-agent-patterns) | ★10+ | `call site` 2026-12-11 · `question_types` · `summary` |
| [dspy-typesafeify](https://kydlikebtc.github.io/awesome-jev/?lang=en#dspy-typesafeify) | ★10+ | `patterns` 2026-11-19 |
| [duckdb-jev-colliber](https://kydlikebtc.github.io/awesome-jev/?lang=en#duckdb-jev-colliber) | ★10+ | `patterns` 2026-11-26 |
| [edgejev](https://kydlikebtc.github.io/awesome-jev/?lang=en#edgejev) | ★10+ | `patterns` 2026-11-26 |
| [erislint](https://kydlikebtc.github.io/awesome-jev/?lang=en#erislint) | ★10+ | `call site` 2026-12-18 · `question_types` · `summary` |
| [eullm](https://kydlikebtc.github.io/awesome-jev/?lang=en#eullm) | ★10+ | `call site` 2026-11-27 · `summary` |
| [jev-benchmarking](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-benchmarking) | ★10+ | `call site` 2026-11-10 · `question_types` · `summary` |
| [fast-compact](https://kydlikebtc.github.io/awesome-jev/?lang=en#fast-compact) | ★10+ | `call site` 2026-11-09 · `question_types` · `summary` |
| [fast-jev-compaction-opencode](https://kydlikebtc.github.io/awesome-jev/?lang=en#fast-jev-compaction-opencode) | ★10+ | `call site` 2026-11-06 · `question_types` · `summary` |
| [flick-computer-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#flick-computer-use) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [forma](https://kydlikebtc.github.io/awesome-jev/?lang=en#forma) | ★10+ | `call site` 2026-12-18 · `question_types` · `summary` |
| [fovea](https://kydlikebtc.github.io/awesome-jev/?lang=en#fovea) | ★10+ | `call site` 2026-11-12 · `summary` |
| [gallant](https://kydlikebtc.github.io/awesome-jev/?lang=en#gallant) | ★10+ | `call site` 2026-11-06 · `question_types` · `summary` |
| [gatekeeper](https://kydlikebtc.github.io/awesome-jev/?lang=en#gatekeeper) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [git-ontology-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#git-ontology-agent) | ★10+ | `call site` 2026-12-04 · `question_types` · `summary` |
| [goeventbus](https://kydlikebtc.github.io/awesome-jev/?lang=en#goeventbus) | ★10+ | `call site` 2026-11-06 · `question_types` · `summary` |
| [gpui-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#gpui-agent) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [grev](https://kydlikebtc.github.io/awesome-jev/?lang=en#grev) | ★10+ | `call site` 2026-10-24 · `summary` |
| [groot](https://kydlikebtc.github.io/awesome-jev/?lang=en#groot) | ★10+ | `call site` 2026-11-06 · `summary` |
| [gs1](https://kydlikebtc.github.io/awesome-jev/?lang=en#gs1) | ★10+ | `call site` 2026-12-11 · `summary` |
| [guardrails-md](https://kydlikebtc.github.io/awesome-jev/?lang=en#guardrails-md) | ★10+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [gut](https://kydlikebtc.github.io/awesome-jev/?lang=en#gut) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [gutsy](https://kydlikebtc.github.io/awesome-jev/?lang=en#gutsy) | ★10+ | `call site` 2026-10-30 · `summary` |
| [harness-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#harness-router) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [helpme-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#helpme-jev) | ★10+ | `call site` 2026-12-18 · `question_types` · `summary` |
| [hermes-switchyard](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-switchyard) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [hermes-jev-approvals](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-jev-approvals) | ★10+ | `call site` 2026-12-04 · `question_types` · `summary` |
| [reranker](https://kydlikebtc.github.io/awesome-jev/?lang=en#reranker) | ★10+ | `call site` 2026-12-04 · `question_types` · `summary` |
| [hunch-carldaws](https://kydlikebtc.github.io/awesome-jev/?lang=en#hunch-carldaws) | ★10+ | `call site` 2026-11-05 |
| [intelliprompter](https://kydlikebtc.github.io/awesome-jev/?lang=en#intelliprompter) | ★10+ | `call site` 2026-11-28 · `question_types` · `summary` |
| [is-jeven](https://kydlikebtc.github.io/awesome-jev/?lang=en#is-jeven) | ★10+ | `patterns` 2026-11-26 |
| [james-library](https://kydlikebtc.github.io/awesome-jev/?lang=en#james-library) | ★10+ | `patterns` 2026-11-19 |
| [jebadiah](https://kydlikebtc.github.io/awesome-jev/?lang=en#jebadiah) | ★10+ | `call site` 2026-11-07 · `summary` |
| [jeff-alurith](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeff-alurith) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [jeq](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeq) | ★10+ | `patterns` 2026-12-10 |
| [jes](https://kydlikebtc.github.io/awesome-jev/?lang=en#jes) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev) | ★10+ | `patterns` 2026-11-19 |
| [jev-mayank953](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mayank953) | ★10+ | `patterns` 2026-12-03 |
| [jev-okooo5km](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-okooo5km) | ★10+ | `patterns` 2026-12-10 |
| [jev-bigquery-cloudrun](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-bigquery-cloudrun) | ★10+ | `call site` 2026-12-11 · `question_types` · `summary` |
| [jev-account-filter](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-account-filter) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [jev-adblock](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-adblock) | ★10+ | `call site` 2026-11-08 · `question_types` · `summary` |
| [jev-agent-auto-orchestration](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-auto-orchestration) | ★10+ | `call site` 2026-12-18 · `question_types` · `summary` |
| [jev-docs-benchmarks](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-docs-benchmarks) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [jev-browser-bridge](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-browser-bridge) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [jev-chat-jarvis-ios](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-chat-jarvis-ios) | ★10+ | `call site` 2026-10-30 · `question_types` · `summary` |
| [jev-engineering-cookbook](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-engineering-cookbook) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [jev-crash-course](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-crash-course) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [jev-desktop-jacks3tr](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-desktop-jacks3tr) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [jev-graph-search](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-graph-search) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [jev-llm-guard](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-llm-guard) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [jev-healthcare-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-healthcare-lab) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [jev-highlight-cutter](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-highlight-cutter) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [jev-internal-links](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-internal-links) | ★10+ | `call site` 2026-11-27 · `question_types` · `summary` |
| [jev-jornada](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-jornada) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [jev-mode-tiffygk](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mode-tiffygk) | ★10+ | `patterns` 2026-12-03 · `call site` 2026-11-03 · `question_types` · `summary` |
| [jev-playground-deepdave98](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-playground-deepdave98) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [typesafe-snake](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-snake) | ★10+ | `call site` 2026-12-04 · `question_types` · `summary` |
| [jev-reranking](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-reranking) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [jev-safety-gateway](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-safety-gateway) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [jev-sees](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-sees) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [jev-steer-or-queue](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-steer-or-queue) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [jev-trading-command-center](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-trading-command-center) | ★10+ | `call site` 2026-10-28 · `question_types` · `thresholds` 2026-10-28 · `summary` |
| [fastcampus-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#fastcampus-jev) | ★10+ | `call site` 2026-12-11 · `question_types` · `summary` |
| [jev-demo-gopinav](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-demo-gopinav) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [jev-codex-plugin](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-codex-plugin) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [jev-anything](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-anything) | ★10+ | `patterns` 2026-11-26 · `call site` 2026-10-31 · `question_types` · `summary` |
| [jev-apply](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-apply) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [jev-auto-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-auto-router) | ★10+ | `call site` 2026-11-05 |
| [jev-axi](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-axi) | ★10+ | `call site` 2026-12-04 · `question_types` · `summary` |
| [jev-blindspot](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-blindspot) | ★10+ | `patterns` 2026-12-10 |
| [jev-browse](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-browse) | ★10+ | `call site` 2026-10-24 · `summary` |
| [jev-call-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-call-router) | ★10+ | `call site` 2026-12-11 · `question_types` · `summary` |
| [jev-canvas](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-canvas) | ★10+ | `patterns` 2026-12-03 |
| [jev-capability-atlas](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-capability-atlas) | ★10+ | `summary` |
| [jev-chat-for-twitch](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-chat-for-twitch) | ★10+ | `patterns` 2026-12-10 |
| [jev-chat-windows-deepseek-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-chat-windows-deepseek-jev) | ★10+ | `patterns` 2026-12-03 |
| [jev-cli-shaharia-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cli-shaharia-lab) | ★10+ | `patterns` 2026-11-26 |
| [jev-cli-nasrallah-al](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cli-nasrallah-al) | ★10+ | `call site` 2026-12-04 · `question_types` · `summary` |
| [jev-code-rhighs](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-code-rhighs) | ★10+ | `call site` 2026-12-17 · `summary` |
| [jev-compaction-plus](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-compaction-plus) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [jev-datafusion](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-datafusion) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [jev-demo-soyjorgepilo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-demo-soyjorgepilo) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [jev-design](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-design) | ★10+ | `call site` 2026-10-30 · `question_types` · `summary` |
| [jev-edge](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-edge) | ★10+ | `call site` 2026-12-05 · `question_types` · `summary` |
| [jev-ego](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ego) | ★10+ | `call site` 2026-12-05 · `question_types` · `summary` |
| [jev-enforce](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-enforce) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [jev-for-all](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-for-all) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [jev-handson](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-handson) | ★10+ | `patterns` 2026-11-12 · `call site` 2026-11-12 · `question_types` · `summary` |
| [jev-harness-ismaelsoilet](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness-ismaelsoilet) | ★10+ | `summary` |
| [jev-judge-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-judge-mcp) | ★10+ | `patterns` 2026-11-19 |
| [jev-kit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-kit) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [jev-leftpad](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-leftpad) | ★10+ | `patterns` 2026-11-19 |
| [jev-linkmap](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-linkmap) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [jev-lint-ckorhonen](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-lint-ckorhonen) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [jev-macos-loop](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-macos-loop) | ★10+ | `summary` |
| [jev-mail-vynnlee](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mail-vynnlee) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [jev-mcp-burnigtm](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-burnigtm) | ★10+ | `patterns` 2026-11-19 |
| [jev-mcp-legostin](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-legostin) | ★10+ | `call site` 2026-11-09 · `question_types` · `summary` |
| [jev-opus](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-opus) | ★10+ | `call site` 2026-10-24 · `summary` |
| [jev-paint](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-paint) | ★10+ | `patterns` 2026-11-19 |
| [jev-permission-gate](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-permission-gate) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [jev-php](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-php) | ★10+ | `call site` 2026-11-08 · `question_types` · `summary` |
| [jev-pilot](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-pilot) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [jev-playground-mizchi](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-playground-mizchi) | ★10+ | `patterns` 2026-11-19 |
| [jev-realtime-trading](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-realtime-trading) | ★10+ | `patterns` 2026-12-10 |
| [jev-recipes](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-recipes) | ★10+ | `patterns` 2026-11-26 |
| [jev-register-tool](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-register-tool) | ★10+ | `patterns` 2026-11-26 |
| [jev-remix-cutter](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-remix-cutter) | ★10+ | `call site` 2026-11-02 · `summary` |
| [jev-resilience](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-resilience) | ★10+ | `call site` 2026-12-09 · `question_types` · `summary` |
| [jev-router-hyspacex](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-hyspacex) | ★10+ | `call site` 2026-11-13 · `question_types` · `summary` |
| [jev-router-dirien](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-dirien) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [jev-router-dominicrico](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-dominicrico) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [jev-router-effort](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-effort) | ★10+ | `call site` 2026-11-27 · `question_types` · `summary` |
| [jev-rules](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-rules) | ★10+ | `patterns` 2026-11-19 |
| [jev-search](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-search) | ★10+ | `patterns` 2026-12-10 |
| [jev-sim-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-sim-use) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [jev-skill-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill-router) | ★10+ | `patterns` 2026-12-03 · `summary` |
| [jev-skill-suggester](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill-suggester) | ★10+ | `patterns` 2026-11-26 |
| [jev-spring-boot-starter](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-spring-boot-starter) | ★10+ | `patterns` 2026-11-26 |
| [jev-studio](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-studio) | ★10+ | `patterns` 2026-12-03 |
| [jev-tetris](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-tetris) | ★10+ | `patterns` 2026-12-03 |
| [jev-to-answer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-to-answer) | ★10+ | `patterns` 2026-12-03 |
| [jev-trader-buberlo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-trader-buberlo) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [jev-trades](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-trades) | ★10+ | `patterns` 2026-11-19 |
| [jev-tree-chuf-h](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-tree-chuf-h) | ★10+ | `patterns` 2026-11-26 |
| [jev-trip](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-trip) | ★10+ | `patterns` 2026-12-03 |
| [jev-ui-test](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ui-test) | ★10+ | `call site` 2026-10-28 · `question_types` · `summary` |
| [jev-vs-ml](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-vs-ml) | ★10+ | `patterns` 2026-12-03 |
| [jev-ontology](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ontology) | ★10+ | `patterns` 2026-12-10 |
| [jev-project-context](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-project-context) | ★10+ | `patterns` 2026-12-10 |
| [jev-stock](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-stock) | ★10+ | `patterns` 2026-12-03 |
| [jevagentharness](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevagentharness) | ★10+ | `call site` 2026-11-27 · `question_types` · `summary` |
| [jevalkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevalkit) | ★10+ | `call site` 2026-11-08 · `question_types` · `summary` |
| [jevalt](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevalt) | ★10+ | `call site` 2026-11-10 · `summary` |
| [jevaro](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevaro) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [jevbench-dhruvmehra](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevbench-dhruvmehra) | ★10+ | `call site` 2026-11-28 · `question_types` · `summary` |
| [jevbench-jevbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevbench-jevbench) | ★10+ | `call site` 2026-12-03 · `summary` |
| [jevboard](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevboard) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [jevclip](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevclip) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [jevcore](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevcore) | ★10+ | `summary` |
| [jevcraft](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevcraft) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [jevcrawl](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevcrawl) | ★10+ | `call site` 2026-10-28 · `question_types` · `summary` |
| [jevcut](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevcut) | ★10+ | `call site` 2026-11-09 · `question_types` · `summary` |
| [jevdo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevdo) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [jevelry](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevelry) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [jevembed](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevembed) | ★10+ | `call site` 2026-10-24 · `summary` |
| [jevernetes](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevernetes) | ★10+ | `patterns` 2026-12-03 · `call site` 2026-11-05 |
| [jevflake](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevflake) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [jevflow-parth1811](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevflow-parth1811) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [jevgraph](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgraph) | ★10+ | `patterns` 2026-11-19 |
| [jevia](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevia) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [jeview](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeview) | ★10+ | `patterns` 2026-11-19 |
| [jevify](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevify) | ★10+ | `patterns` 2026-11-19 |
| [jev-sap-commerce](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-sap-commerce) | ★10+ | `call site` 2026-11-08 · `question_types` · `summary` |
| [jevlight](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlight) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [jevline](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevline) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [jevlint-ice-hazymoon](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlint-ice-hazymoon) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [jevloop](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevloop) | ★10+ | `patterns` 2026-12-03 |
| [jevloop-parkavenue9639](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevloop-parkavenue9639) | ★10+ | `call site` 2026-11-05 |
| [jevmlx](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmlx) | ★10+ | `call site` 2026-12-04 · `summary` |
| [jevmory](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmory) | ★10+ | `summary` |
| [jevnext](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevnext) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [jevocks](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevocks) | ★10+ | `patterns` 2026-11-19 |
| [jevonian](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevonian) | ★10+ | `call site` 2026-11-05 |
| [jevotron](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevotron) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [jevplayspokemon](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevplayspokemon) | ★10+ | `patterns` 2026-12-10 |
| [jevreel](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevreel) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [jevry](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevry) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [jevspresso](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevspresso) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [jevstiller](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevstiller) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [jevthoven](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevthoven) | ★10+ | `patterns` 2026-12-03 |
| [jevtown](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevtown) | ★10+ | `patterns` 2026-12-03 |
| [jevvy](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevvy) | ★10+ | `patterns` 2026-11-26 |
| [jevwright](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevwright) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [jeyzma](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeyzma) | ★10+ | `call site` 2026-11-06 · `summary` |
| [jot](https://kydlikebtc.github.io/awesome-jev/?lang=en#jot) | ★10+ | `patterns` 2026-12-03 |
| [jpp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jpp) | ★10+ | `patterns` 2026-11-26 |
| [judgelint](https://kydlikebtc.github.io/awesome-jev/?lang=en#judgelint) | ★10+ | `call site` 2026-11-28 · `question_types` · `summary` |
| [judgy](https://kydlikebtc.github.io/awesome-jev/?lang=en#judgy) | ★10+ | `call site` 2026-12-18 · `summary` |
| [krasivo-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#krasivo-jev) | ★10+ | `call site` 2026-11-13 · `question_types` · `summary` |
| [omarchy-laser](https://kydlikebtc.github.io/awesome-jev/?lang=en#omarchy-laser) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [laya-on-bun](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-on-bun) | ★10+ | `call site` 2026-11-03 · `summary` |
| [laya-jev-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-jev-lab) | ★10+ | `patterns` 2026-12-03 |
| [laya-opencv](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-opencv) | ★10+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [laya-vs-jev-arena](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-vs-jev-arena) | ★10+ | `patterns` 2026-11-26 |
| [lev](https://kydlikebtc.github.io/awesome-jev/?lang=en#lev) | ★10+ | `call site` 2026-10-30 · `summary` |
| [lev-franckverrot](https://kydlikebtc.github.io/awesome-jev/?lang=en#lev-franckverrot) | ★10+ | `call site` 2026-12-03 · `summary` |
| [lev-openlair](https://kydlikebtc.github.io/awesome-jev/?lang=en#lev-openlair) | ★10+ | `call site` 2026-11-27 · `summary` |
| [llm-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#llm-typesafe) | ★10+ | `patterns` 2026-11-26 |
| [loki](https://kydlikebtc.github.io/awesome-jev/?lang=en#loki) | ★10+ | `patterns` 2026-11-26 |
| [mica](https://kydlikebtc.github.io/awesome-jev/?lang=en#mica) | ★10+ | `call site` 2026-10-30 · `summary` |
| [microllm](https://kydlikebtc.github.io/awesome-jev/?lang=en#microllm) | ★10+ | `call site` 2026-12-05 · `summary` |
| [multi-uav-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#multi-uav-jev) | ★10+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [nachalnik](https://kydlikebtc.github.io/awesome-jev/?lang=en#nachalnik) | ★10+ | `call site` 2026-11-05 |
| [nl-logic-interpreter](https://kydlikebtc.github.io/awesome-jev/?lang=en#nl-logic-interpreter) | ★10+ | `call site` 2026-11-08 · `question_types` · `summary` |
| [netizen](https://kydlikebtc.github.io/awesome-jev/?lang=en#netizen) | ★10+ | `patterns` 2026-11-12 · `call site` 2026-11-12 · `question_types` · `summary` |
| [jev-guide](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-guide) | ★10+ | `call site` 2026-11-06 · `question_types` · `summary` |
| [notjev-kev](https://kydlikebtc.github.io/awesome-jev/?lang=en#notjev-kev) | ★10+ | `call site` 2026-11-01 · `summary` |
| [nouli](https://kydlikebtc.github.io/awesome-jev/?lang=en#nouli) | ★10+ | `patterns` 2026-11-12 · `call site` 2026-11-12 · `question_types` · `summary` |
| [nucleisniper](https://kydlikebtc.github.io/awesome-jev/?lang=en#nucleisniper) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [ollajev](https://kydlikebtc.github.io/awesome-jev/?lang=en#ollajev) | ★10+ | `call site` 2026-11-02 · `summary` |
| [omo-jev-plugin](https://kydlikebtc.github.io/awesome-jev/?lang=en#omo-jev-plugin) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [onion-or-not](https://kydlikebtc.github.io/awesome-jev/?lang=en#onion-or-not) | ★10+ | `call site` 2026-12-11 · `question_types` · `summary` |
| [open-spark-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#open-spark-jev) | ★10+ | `patterns` 2026-12-03 |
| [opencode-decisions](https://kydlikebtc.github.io/awesome-jev/?lang=en#opencode-decisions) | ★10+ | `call site` 2026-11-20 · `question_types` · `summary` |
| [opendecider](https://kydlikebtc.github.io/awesome-jev/?lang=en#opendecider) | ★10+ | `call site` 2026-10-31 · `summary` |
| [openjev-alanhuangyoo](https://kydlikebtc.github.io/awesome-jev/?lang=en#openjev-alanhuangyoo) | ★10+ | `call site` 2026-10-28 · `summary` |
| [openjev-darwintechlab](https://kydlikebtc.github.io/awesome-jev/?lang=en#openjev-darwintechlab) | ★10+ | `call site` 2026-11-13 · `question_types` · `summary` |
| [openjev-ejhshen](https://kydlikebtc.github.io/awesome-jev/?lang=en#openjev-ejhshen) | ★10+ | `call site` 2026-11-27 · `summary` |
| [openjevswift](https://kydlikebtc.github.io/awesome-jev/?lang=en#openjevswift) | ★10+ | `call site` 2026-11-04 · `summary` |
| [jev-fsd](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-fsd) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [openthai-systemone](https://kydlikebtc.github.io/awesome-jev/?lang=en#openthai-systemone) | ★10+ | `patterns` 2026-11-19 |
| [openvons](https://kydlikebtc.github.io/awesome-jev/?lang=en#openvons) | ★10+ | `call site` 2026-12-05 · `summary` |
| [optim-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#optim-jev) | ★10+ | `call site` 2026-10-30 · `question_types` · `summary` |
| [orchvia](https://kydlikebtc.github.io/awesome-jev/?lang=en#orchvia) | ★10+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [parallax-dsh](https://kydlikebtc.github.io/awesome-jev/?lang=en#parallax-dsh) | ★10+ | `call site` 2026-11-06 · `question_types` · `summary` |
| [patrol-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#patrol-jev) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [pdf-race](https://kydlikebtc.github.io/awesome-jev/?lang=en#pdf-race) | ★10+ | `summary` |
| [pi-jev-guard](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-jev-guard) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [pi-jev-router-win4r](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-jev-router-win4r) | ★10+ | `call site` 2026-11-27 · `question_types` · `summary` |
| [pi-fast-jev-compaction-joelhooks](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-fast-jev-compaction-joelhooks) | ★10+ | `call site` 2026-12-05 · `question_types` · `summary` |
| [pi-jev-model-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-jev-model-router) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [pi-jewter](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-jewter) | ★10+ | `call site` 2026-12-11 · `question_types` · `summary` |
| [pi-model-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-model-router) | ★10+ | `patterns` 2026-11-19 · `call site` 2026-11-19 · `question_types` · `summary` |
| [pi-quiet-ask](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-quiet-ask) | ★10+ | `patterns` 2026-12-10 |
| [pi-shift-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-shift-router) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [pi-verdict](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-verdict) | ★10+ | `call site` 2026-11-05 |
| [playjev-omnijev](https://kydlikebtc.github.io/awesome-jev/?lang=en#playjev-omnijev) | ★10+ | `call site` 2026-12-04 · `summary` |
| [probabilitybench](https://kydlikebtc.github.io/awesome-jev/?lang=en#probabilitybench) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [reflex-datadog-labs](https://kydlikebtc.github.io/awesome-jev/?lang=en#reflex-datadog-labs) | ★10+ | `patterns` 2026-11-12 · `call site` 2026-11-12 · `question_types` · `summary` |
| [riff](https://kydlikebtc.github.io/awesome-jev/?lang=en#riff) | ★10+ | `call site` 2026-11-05 |
| [rlcdalignbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#rlcdalignbench) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [robodiag-harness](https://kydlikebtc.github.io/awesome-jev/?lang=en#robodiag-harness) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [s1mb](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1mb) | ★10+ | `call site` 2026-11-13 · `question_types` · `summary` |
| [playbook-sales-copilot](https://kydlikebtc.github.io/awesome-jev/?lang=en#playbook-sales-copilot) | ★10+ | `call site` 2026-12-18 · `question_types` · `summary` |
| [scala-jev-sdk](https://kydlikebtc.github.io/awesome-jev/?lang=en#scala-jev-sdk) | ★10+ | `call site` 2026-12-05 · `question_types` · `summary` |
| [selfjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#selfjev) | ★10+ | `call site` 2026-11-06 · `summary` |
| [skimmer](https://kydlikebtc.github.io/awesome-jev/?lang=en#skimmer) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [slop-filter](https://kydlikebtc.github.io/awesome-jev/?lang=en#slop-filter) | ★10+ | `call site` 2026-11-01 · `question_types` · `summary` |
| [sokudan](https://kydlikebtc.github.io/awesome-jev/?lang=en#sokudan) | ★10+ | `call site` 2026-12-11 · `summary` |
| [soupbase](https://kydlikebtc.github.io/awesome-jev/?lang=en#soupbase) | ★10+ | `patterns` 2026-12-10 |
| [sparkscore](https://kydlikebtc.github.io/awesome-jev/?lang=en#sparkscore) | ★10+ | `call site` 2026-11-27 · `summary` |
| [spotask](https://kydlikebtc.github.io/awesome-jev/?lang=en#spotask) | ★10+ | `call site` 2026-11-06 · `question_types` · `summary` |
| [st-jeved](https://kydlikebtc.github.io/awesome-jev/?lang=en#st-jeved) | ★10+ | `patterns` 2026-11-26 |
| [jev-stefafafan](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-stefafafan) | ★10+ | `call site` 2026-11-03 · `question_types` · `summary` |
| [stingray](https://kydlikebtc.github.io/awesome-jev/?lang=en#stingray) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [super-decider](https://kydlikebtc.github.io/awesome-jev/?lang=en#super-decider) | ★10+ | `call site` 2026-11-27 · `summary` |
| [swiftjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#swiftjev) | ★10+ | `call site` 2026-11-08 · `question_types` · `summary` |
| [switchboard](https://kydlikebtc.github.io/awesome-jev/?lang=en#switchboard) | ★10+ | `patterns` 2026-12-03 |
| [system-one-computer-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-computer-use) | ★10+ | `call site` 2026-11-06 · `question_types` · `summary` |
| [system-one-client](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-client) | ★10+ | `call site` 2026-11-08 · `question_types` · `summary` |
| [this-that-model](https://kydlikebtc.github.io/awesome-jev/?lang=en#this-that-model) | ★10+ | `call site` 2026-12-04 · `summary` |
| [bitra](https://kydlikebtc.github.io/awesome-jev/?lang=en#bitra) | ★10+ | `patterns` 2026-11-12 · `call site` 2026-11-12 · `question_types` · `summary` |
| [trade-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#trade-jev) | ★10+ | `patterns` 2026-12-10 |
| [train-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#train-jev) | ★10+ | `call site` 2026-11-03 · `summary` |
| [truffler](https://kydlikebtc.github.io/awesome-jev/?lang=en#truffler) | ★10+ | `call site` 2026-10-30 · `question_types` · `summary` |
| [typesafe-n8n-node](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-n8n-node) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [home-assistant-typesafe-conversation-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#home-assistant-typesafe-conversation-agent) | ★10+ | `call site` 2026-11-07 · `question_types` · `summary` |
| [typesafe-chess](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-chess) | ★10+ | `patterns` 2026-12-10 |
| [typesafe-playground](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-playground) | ★10+ | `patterns` 2026-12-10 |
| [typesafe-playground-typesafeai](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-playground-typesafeai) | ★10+ | `patterns` 2026-11-26 |
| [typesafe-skill-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-skill-router) | ★10+ | `patterns` 2026-12-03 |
| [understudy](https://kydlikebtc.github.io/awesome-jev/?lang=en#understudy) | ★10+ | `call site` 2026-11-13 · `question_types` · `summary` |
| [unified-brain](https://kydlikebtc.github.io/awesome-jev/?lang=en#unified-brain) | ★10+ | `call site` 2026-11-27 · `question_types` · `summary` |
| [verdictad](https://kydlikebtc.github.io/awesome-jev/?lang=en#verdictad) | ★10+ | `call site` 2026-11-05 · `question_types` · `summary` |
| [vev](https://kydlikebtc.github.io/awesome-jev/?lang=en#vev) | ★10+ | `call site` 2026-11-01 · `summary` |
| [vibecheck-jlowin](https://kydlikebtc.github.io/awesome-jev/?lang=en#vibecheck-jlowin) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [visual-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#visual-jev) | ★10+ | `call site` 2026-12-04 · `summary` |
| [what-the-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#what-the-jev) | ★10+ | `call site` 2026-12-18 · `question_types` · `summary` |
| [jev-workflow-0xcavaliers](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-workflow-0xcavaliers) | ★10+ | `call site` 2026-12-11 · `question_types` · `summary` |
| [wisp](https://kydlikebtc.github.io/awesome-jev/?lang=en#wisp) | ★10+ | `call site` 2026-11-28 · `question_types` · `summary` |
| [typesafe-workflowevals](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-workflowevals) | ★10+ | `call site` 2026-11-02 · `question_types` · `summary` |
| [x402check](https://kydlikebtc.github.io/awesome-jev/?lang=en#x402check) | ★10+ | `call site` 2026-10-24 · `question_types` · `summary` |
| [xscout-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#xscout-jev) | ★10+ | `call site` 2026-11-04 · `question_types` · `summary` |
| [xtags](https://kydlikebtc.github.io/awesome-jev/?lang=en#xtags) | ★10+ | `patterns` 2026-12-10 |
| [jevguide](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevguide) | ★10+ | `call site` 2026-10-31 · `question_types` · `summary` |
| [yanwai](https://kydlikebtc.github.io/awesome-jev/?lang=en#yanwai) | ★10+ | `call site` 2026-10-30 · `question_types` · `summary` |
| [litellm-typesafe-passthrough](https://kydlikebtc.github.io/awesome-jev/?lang=en#litellm-typesafe-passthrough) |  | `summary` |
| [1-million-emojis](https://kydlikebtc.github.io/awesome-jev/?lang=en#1-million-emojis) |  | `call site` 2026-10-24 · `question_types` · `summary` |
| [jev-david1gp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-david1gp) |  | `call site` 2026-12-30 · `summary` |
| [abstract-sift](https://kydlikebtc.github.io/awesome-jev/?lang=en#abstract-sift) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [actual-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#actual-jev) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [adk-go-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#adk-go-typesafe) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [agent-browser](https://kydlikebtc.github.io/awesome-jev/?lang=en#agent-browser) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [agent-decision-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#agent-decision-lab) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [agent-reflex](https://kydlikebtc.github.io/awesome-jev/?lang=en#agent-reflex) |  | `patterns` 2026-12-03 · `call site` 2026-12-03 · `question_types` · `summary` |
| [agentmailguard](https://kydlikebtc.github.io/awesome-jev/?lang=en#agentmailguard) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [ai-elo-ranker](https://kydlikebtc.github.io/awesome-jev/?lang=en#ai-elo-ranker) |  | `patterns` 2026-12-17 |
| [jev-playlist-bucketer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-playlist-bucketer) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [aiwg](https://kydlikebtc.github.io/awesome-jev/?lang=en#aiwg) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [aiwrangler](https://kydlikebtc.github.io/awesome-jev/?lang=en#aiwrangler) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [alphaoptimizer](https://kydlikebtc.github.io/awesome-jev/?lang=en#alphaoptimizer) |  | `patterns` 2026-12-24 |
| [android-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#android-jev) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [anofox-decide](https://kydlikebtc.github.io/awesome-jev/?lang=en#anofox-decide) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [antibait](https://kydlikebtc.github.io/awesome-jev/?lang=en#antibait) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [antigravity-jev-skills](https://kydlikebtc.github.io/awesome-jev/?lang=en#antigravity-jev-skills) |  | `call site` 2026-12-21 · `question_types` · `summary` |
| [arjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#arjev) |  | `call site` 2026-12-27 · `question_types` · `summary` |
| [arxiv-jev-digest](https://kydlikebtc.github.io/awesome-jev/?lang=en#arxiv-jev-digest) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [ask-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#ask-jev) |  | `summary` |
| [askaway-model](https://kydlikebtc.github.io/awesome-jev/?lang=en#askaway-model) |  | `call site` 2026-12-27 · `question_types` · `summary` |
| [askif](https://kydlikebtc.github.io/awesome-jev/?lang=en#askif) |  | `call site` 2026-12-28 · `summary` |
| [askjev-brian-w-zhang](https://kydlikebtc.github.io/awesome-jev/?lang=en#askjev-brian-w-zhang) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [astra-jev-harness](https://kydlikebtc.github.io/awesome-jev/?lang=en#astra-jev-harness) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [astra-jev-new-vegas](https://kydlikebtc.github.io/awesome-jev/?lang=en#astra-jev-new-vegas) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [astrbot-plugin-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#astrbot-plugin-jev) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [auto-mode-for-paseo](https://kydlikebtc.github.io/awesome-jev/?lang=en#auto-mode-for-paseo) |  | `patterns` 2026-12-24 |
| [jev-autolaya](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-autolaya) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [awesome-jev-apps](https://kydlikebtc.github.io/awesome-jev/?lang=en#awesome-jev-apps) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [awesome-jev-verified](https://kydlikebtc.github.io/awesome-jev/?lang=en#awesome-jev-verified) |  | `patterns` 2026-12-17 · `call site` 2026-12-17 · `question_types` · `summary` |
| [basura-vision](https://kydlikebtc.github.io/awesome-jev/?lang=en#basura-vision) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [baton](https://kydlikebtc.github.io/awesome-jev/?lang=en#baton) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [beat-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#beat-jev) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [bizzjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#bizzjev) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [blackrose](https://kydlikebtc.github.io/awesome-jev/?lang=en#blackrose) |  | `call site` 2026-11-28 · `question_types` · `summary` |
| [bongard](https://kydlikebtc.github.io/awesome-jev/?lang=en#bongard) |  | `call site` 2026-11-19 · `summary` |
| [bouncer](https://kydlikebtc.github.io/awesome-jev/?lang=en#bouncer) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [bouncer-faycall1l](https://kydlikebtc.github.io/awesome-jev/?lang=en#bouncer-faycall1l) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [brojev](https://kydlikebtc.github.io/awesome-jev/?lang=en#brojev) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [browser-use-with-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#browser-use-with-jev) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [btc-jev-signal](https://kydlikebtc.github.io/awesome-jev/?lang=en#btc-jev-signal) |  | `patterns` 2026-12-24 |
| [btx-skill-jev-judge](https://kydlikebtc.github.io/awesome-jev/?lang=en#btx-skill-jev-judge) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [system-one-model-course](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-model-course) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `question_types` · `summary` |
| [buildornot](https://kydlikebtc.github.io/awesome-jev/?lang=en#buildornot) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [c9r-plugins](https://kydlikebtc.github.io/awesome-jev/?lang=en#c9r-plugins) |  | `call site` 2026-11-13 · `question_types` · `summary` |
| [cairn-jev-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#cairn-jev-lab) |  | `patterns` 2026-12-17 |
| [call-coach](https://kydlikebtc.github.io/awesome-jev/?lang=en#call-coach) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [callpoint](https://kydlikebtc.github.io/awesome-jev/?lang=en#callpoint) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [jev-box-study](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-box-study) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [candidate-experience-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#candidate-experience-benchmark) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [cap-decisions](https://kydlikebtc.github.io/awesome-jev/?lang=en#cap-decisions) |  | `call site` 2026-12-23 · `summary` |
| [chess-with-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#chess-with-jev) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [classifier-bench](https://kydlikebtc.github.io/awesome-jev/?lang=en#classifier-bench) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [claude-jev-advisor](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-jev-advisor) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [claude-jev-mod](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-jev-mod) |  | `call site` 2026-12-16 · `summary` |
| [claude-jev-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-jev-router) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [claujev](https://kydlikebtc.github.io/awesome-jev/?lang=en#claujev) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [clef-airy](https://kydlikebtc.github.io/awesome-jev/?lang=en#clef-airy) |  | `call site` 2026-12-30 · `summary` |
| [clefmail-gcloud](https://kydlikebtc.github.io/awesome-jev/?lang=en#clefmail-gcloud) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [cloakbrowser-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#cloakbrowser-agent) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [jev-dotnet](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dotnet) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [codex-decision](https://kydlikebtc.github.io/awesome-jev/?lang=en#codex-decision) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [codex-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#codex-jev) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [codex-jev-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#codex-jev-router) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [codex-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#codex-router) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [coding-router-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#coding-router-jev) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [s1cogbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1cogbench) |  | `call site` 2026-11-20 · `question_types` · `measurement` 2026-11-20 · `summary` |
| [comfyui-systemone](https://kydlikebtc.github.io/awesome-jev/?lang=en#comfyui-systemone) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [comfyui-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#comfyui-jev) |  | `call site` 2026-11-13 · `question_types` · `summary` |
| [component-charades](https://kydlikebtc.github.io/awesome-jev/?lang=en#component-charades) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [conjevture](https://kydlikebtc.github.io/awesome-jev/?lang=en#conjevture) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [convoy](https://kydlikebtc.github.io/awesome-jev/?lang=en#convoy) |  | `call site` 2026-12-18 · `question_types` · `summary` |
| [courtvision](https://kydlikebtc.github.io/awesome-jev/?lang=en#courtvision) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [cribrix](https://kydlikebtc.github.io/awesome-jev/?lang=en#cribrix) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [datafusion-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#datafusion-jev) |  | `call site` 2026-12-11 · `summary` |
| [datajevbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#datajevbench) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [decidebench](https://kydlikebtc.github.io/awesome-jev/?lang=en#decidebench) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [decidekit](https://kydlikebtc.github.io/awesome-jev/?lang=en#decidekit) |  | `call site` 2026-11-13 · `summary` |
| [deciflow-ai-decision](https://kydlikebtc.github.io/awesome-jev/?lang=en#deciflow-ai-decision) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [decilabel](https://kydlikebtc.github.io/awesome-jev/?lang=en#decilabel) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [decima](https://kydlikebtc.github.io/awesome-jev/?lang=en#decima) |  | `call site` 2026-11-22 · `summary` |
| [decisionengine](https://kydlikebtc.github.io/awesome-jev/?lang=en#decisionengine) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [jev-typesafe-real-financial-use-cases](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-typesafe-real-financial-use-cases) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [decision-moderation-bench](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-moderation-bench) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [decision-model-cookbook](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-model-cookbook) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [decision-model-workbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-model-workbench) |  | `call site` 2026-12-07 · `summary` |
| [decision-models-under-pressure](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-models-under-pressure) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [claude-decision-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-decision-router) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [decision-drift](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-drift) |  | `call site` 2026-12-27 · `summary` |
| [decision-first](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-first) |  | `summary` |
| [decision-gate](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-gate) |  | `call site` 2026-11-23 · `summary` |
| [decision-model-sdk-rust](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-model-sdk-rust) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [decision-models-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-models-lab) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [decision-toolkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-toolkit) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [decisionforge](https://kydlikebtc.github.io/awesome-jev/?lang=en#decisionforge) |  | `call site` 2026-11-28 · `question_types` · `summary` |
| [decisionkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#decisionkit) |  | `patterns` 2026-12-10 · `call site` 2026-11-09 · `question_types` · `summary` |
| [decisionkit-dotnet](https://kydlikebtc.github.io/awesome-jev/?lang=en#decisionkit-dotnet) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [decisionops](https://kydlikebtc.github.io/awesome-jev/?lang=en#decisionops) |  | `call site` 2026-12-29 · `summary` |
| [decisionsdotnet](https://kydlikebtc.github.io/awesome-jev/?lang=en#decisionsdotnet) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [decisium](https://kydlikebtc.github.io/awesome-jev/?lang=en#decisium) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [deepeval](https://kydlikebtc.github.io/awesome-jev/?lang=en#deepeval) |  | `call site` 2026-12-25 · `summary` |
| [design-os-generative-ui](https://kydlikebtc.github.io/awesome-jev/?lang=en#design-os-generative-ui) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [voice-ivr](https://kydlikebtc.github.io/awesome-jev/?lang=en#voice-ivr) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [jev-orchestrator](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-orchestrator) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [dgui-hypermem](https://kydlikebtc.github.io/awesome-jev/?lang=en#dgui-hypermem) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [docfriction](https://kydlikebtc.github.io/awesome-jev/?lang=en#docfriction) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [docket](https://kydlikebtc.github.io/awesome-jev/?lang=en#docket) |  | `call site` 2026-11-28 · `question_types` · `summary` |
| [donjon](https://kydlikebtc.github.io/awesome-jev/?lang=en#donjon) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [doom-in-claude-code](https://kydlikebtc.github.io/awesome-jev/?lang=en#doom-in-claude-code) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [doomsat](https://kydlikebtc.github.io/awesome-jev/?lang=en#doomsat) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [jev-bouncer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-bouncer) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [doxa](https://kydlikebtc.github.io/awesome-jev/?lang=en#doxa) |  | `call site` 2026-11-28 · `question_types` · `summary` |
| [dsh-agent-dispatch](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-agent-dispatch) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [dsh-auto-review-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-auto-review-jev) |  | `call site` 2026-12-21 · `question_types` · `summary` |
| [dsh-decide](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-decide) |  | `call site` 2026-12-20 · `summary` |
| [dsh-fact-check](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-fact-check) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [dsh-jev-advisor](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-advisor) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [dsh-jev-goal-judge](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-goal-judge) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [dsh-jev-guard](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-guard) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [dsh-jev-kit](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-kit) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [dsh-jev-thinking](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-jev-thinking) |  | `call site` 2026-12-21 · `question_types` · `summary` |
| [dsh-memory-hybrid](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-memory-hybrid) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [dsh-plugin-jev-compaction](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-plugin-jev-compaction) |  | `call site` 2026-12-21 · `question_types` · `summary` |
| [dsh-session-prefix](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-session-prefix) |  | `call site` 2026-12-05 · `question_types` · `summary` |
| [dsh-system1](https://kydlikebtc.github.io/awesome-jev/?lang=en#dsh-system1) |  | `call site` 2026-12-27 · `summary` |
| [duckdb-dual-cognition](https://kydlikebtc.github.io/awesome-jev/?lang=en#duckdb-dual-cognition) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [duomind](https://kydlikebtc.github.io/awesome-jev/?lang=en#duomind) |  | `call site` 2026-10-24 · `question_types` · `summary` |
| [e-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#e-jev) |  | `call site` 2026-12-06 · `summary` |
| [edward](https://kydlikebtc.github.io/awesome-jev/?lang=en#edward) |  | `call site` 2026-11-09 · `question_types` · `summary` |
| [eikos-arena](https://kydlikebtc.github.io/awesome-jev/?lang=en#eikos-arena) |  | `call site` 2026-11-08 · `question_types` · `summary` |
| [el-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#el-jev) |  | `call site` 2026-12-10 · `summary` |
| [elbruno-ai-decisions](https://kydlikebtc.github.io/awesome-jev/?lang=en#elbruno-ai-decisions) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [elo-jev-4-investment-ideas](https://kydlikebtc.github.io/awesome-jev/?lang=en#elo-jev-4-investment-ideas) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [jev-vs-spacy](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-vs-spacy) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [emoji-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#emoji-jev) |  | `patterns` 2026-12-24 |
| [evalr](https://kydlikebtc.github.io/awesome-jev/?lang=en#evalr) |  | `patterns` 2026-12-03 · `call site` 2026-12-03 · `question_types` · `summary` |
| [ex-regex](https://kydlikebtc.github.io/awesome-jev/?lang=en#ex-regex) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [ex-typesafe-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#ex-typesafe-ai) |  | `patterns` 2026-11-19 · `call site` 2026-11-19 · `question_types` · `summary` |
| [factbag](https://kydlikebtc.github.io/awesome-jev/?lang=en#factbag) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [falcon](https://kydlikebtc.github.io/awesome-jev/?lang=en#falcon) |  | `patterns` 2026-12-10 · `call site` 2026-12-10 · `summary` |
| [jev-py-integration](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-py-integration) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [fast-jev-opencode](https://kydlikebtc.github.io/awesome-jev/?lang=en#fast-jev-opencode) |  | `call site` 2026-11-09 · `question_types` · `summary` |
| [fast-resume-scoring](https://kydlikebtc.github.io/awesome-jev/?lang=en#fast-resume-scoring) |  | `call site` 2026-12-27 · `question_types` · `summary` |
| [jev-fault-diagnosis-poc](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-fault-diagnosis-poc) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [feedgate](https://kydlikebtc.github.io/awesome-jev/?lang=en#feedgate) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [flightbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#flightbench) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [flutter-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#flutter-jev) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [fndds-matcher-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#fndds-matcher-jev) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [fr](https://kydlikebtc.github.io/awesome-jev/?lang=en#fr) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [frontier-orchestration](https://kydlikebtc.github.io/awesome-jev/?lang=en#frontier-orchestration) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [fuzzy-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#fuzzy-jev) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [games-productowner-ro](https://kydlikebtc.github.io/awesome-jev/?lang=en#games-productowner-ro) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [codex-gemini-jev-bridge](https://kydlikebtc.github.io/awesome-jev/?lang=en#codex-gemini-jev-bridge) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [genigrep](https://kydlikebtc.github.io/awesome-jev/?lang=en#genigrep) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [geodecisions](https://kydlikebtc.github.io/awesome-jev/?lang=en#geodecisions) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [go-discern](https://kydlikebtc.github.io/awesome-jev/?lang=en#go-discern) |  | `call site` 2026-12-08 · `summary` |
| [gojev](https://kydlikebtc.github.io/awesome-jev/?lang=en#gojev) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [golla-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#golla-jev) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [gomoku-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#gomoku-jev) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [goodhunch](https://kydlikebtc.github.io/awesome-jev/?lang=en#goodhunch) |  | `call site` 2026-12-28 · `question_types` · `summary` |
| [gr-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#gr-jev) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [graphpaper](https://kydlikebtc.github.io/awesome-jev/?lang=en#graphpaper) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [grokbot-jev-jobs](https://kydlikebtc.github.io/awesome-jev/?lang=en#grokbot-jev-jobs) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [grokbot-jev-skills](https://kydlikebtc.github.io/awesome-jev/?lang=en#grokbot-jev-skills) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `summary` |
| [guardrail-chatbot-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#guardrail-chatbot-jev) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [gut-kungie](https://kydlikebtc.github.io/awesome-jev/?lang=en#gut-kungie) |  | `call site` 2026-11-09 · `question_types` · `summary` |
| [ha-gutcheck](https://kydlikebtc.github.io/awesome-jev/?lang=en#ha-gutcheck) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [handoff-graph](https://kydlikebtc.github.io/awesome-jev/?lang=en#handoff-graph) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [harnessjevbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#harnessjevbench) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [hekajev](https://kydlikebtc.github.io/awesome-jev/?lang=en#hekajev) |  | `call site` 2026-11-13 · `question_types` · `summary` |
| [heliotrope](https://kydlikebtc.github.io/awesome-jev/?lang=en#heliotrope) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [here-we-go-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#here-we-go-jev) |  | `call site` 2026-12-16 · `summary` |
| [hermes-adaptive-effort](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-adaptive-effort) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [hermes-jev-dogmatiic](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-jev-dogmatiic) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [hermes-jev-curator](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-jev-curator) |  | `patterns` 2026-12-24 |
| [hermes-loopguard](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-loopguard) |  | `call site` 2026-12-18 · `question_types` · `summary` |
| [herrscher-jev-compactor](https://kydlikebtc.github.io/awesome-jev/?lang=en#herrscher-jev-compactor) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [heyreach-jev-bot](https://kydlikebtc.github.io/awesome-jev/?lang=en#heyreach-jev-bot) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [hf-second-opinion-triage](https://kydlikebtc.github.io/awesome-jev/?lang=en#hf-second-opinion-triage) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [hiep-paseo-plugin](https://kydlikebtc.github.io/awesome-jev/?lang=en#hiep-paseo-plugin) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [hiroute](https://kydlikebtc.github.io/awesome-jev/?lang=en#hiroute) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [home-assistant-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#home-assistant-typesafe) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [honest-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#honest-jev) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [hookgate](https://kydlikebtc.github.io/awesome-jev/?lang=en#hookgate) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [hsom](https://kydlikebtc.github.io/awesome-jev/?lang=en#hsom) |  | `call site` 2026-11-28 · `question_types` · `summary` |
| [hunch-ts](https://kydlikebtc.github.io/awesome-jev/?lang=en#hunch-ts) |  | `call site` 2026-12-14 · `summary` |
| [litebox-inbox-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#litebox-inbox-jev) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [jev-intent-classification](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-intent-classification) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [intentsql](https://kydlikebtc.github.io/awesome-jev/?lang=en#intentsql) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [jauvex](https://kydlikebtc.github.io/awesome-jev/?lang=en#jauvex) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [jcm-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jcm-router) |  | `patterns` 2026-12-10 |
| [jeff-bot](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeff-bot) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [jeff-cli](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeff-cli) |  | `patterns` 2026-12-24 |
| [jeffort](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeffort) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [jeffort-vntrungld](https://kydlikebtc.github.io/awesome-jev/?lang=en#jeffort-vntrungld) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [jetriever](https://kydlikebtc.github.io/awesome-jev/?lang=en#jetriever) |  | `call site` 2026-12-05 · `question_types` · `summary` |
| [claude-jev-zachshallbetter](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-jev-zachshallbetter) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [jev-drpaneas](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-drpaneas) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [jev-graphify](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-graphify) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [lus222-jev-challenge](https://kydlikebtc.github.io/awesome-jev/?lang=en#lus222-jev-challenge) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [jev-2048-selenium](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-2048-selenium) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [astrbot-plugin-jev-active-reply](https://kydlikebtc.github.io/awesome-jev/?lang=en#astrbot-plugin-jev-active-reply) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [orca-jev-advisor](https://kydlikebtc.github.io/awesome-jev/?lang=en#orca-jev-advisor) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [jev-agent-control](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-control) |  | `patterns` 2026-11-19 · `call site` 2026-11-19 · `question_types` · `summary` |
| [jev-agent-tools](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-tools) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jev-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ai) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [jev-ai-skill](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ai-skill) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [python-streamlit-jev-ant](https://kydlikebtc.github.io/awesome-jev/?lang=en#python-streamlit-jev-ant) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [jev-api-experiments](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-api-experiments) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [jev-arena-eliot5566](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-arena-eliot5566) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [jev-arena-alanece](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-arena-alanece) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [jev-reranker-devanshupathak9](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-reranker-devanshupathak9) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [llm-safe-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#llm-safe-jev) |  | `call site` 2026-12-21 · `question_types` · `summary` |
| [jev-attack-surface-analysis](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-attack-surface-analysis) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [jev-benchmark-yididev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-benchmark-yididev) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [jev-book-tags](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-book-tags) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [jev-bookmarks](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-bookmarks) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [jev-broker](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-broker) |  | `call site` 2026-12-09 · `summary` |
| [jev-bush](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-bush) |  | `call site` 2026-12-18 · `summary` |
| [jevcards](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevcards) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [jev-chat-gate](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-chat-gate) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [jev-civilizations](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-civilizations) |  | `call site` 2026-10-24 · `question_types` · `summary` |
| [jev-claude-router-darkisusu](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-claude-router-darkisusu) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [jev-cleaning-and-tagging](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cleaning-and-tagging) |  | `call site` 2026-12-15 · `question_types` · `summary` |
| [jev-codex-token-saver](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-codex-token-saver) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jev-content-filter](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-content-filter) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [jev-laya-toolkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-laya-toolkit) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [jev-decision](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-decision) |  | `call site` 2026-12-15 · `summary` |
| [jev-decision-gate-f-tiger](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-decision-gate-f-tiger) |  | `call site` 2026-12-15 · `question_types` · `summary` |
| [jev-decision-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-decision-mcp) |  | `patterns` 2026-12-17 · `call site` 2026-12-17 · `summary` |
| [typo3-webcon-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#typo3-webcon-jev) |  | `call site` 2026-12-28 · `summary` |
| [jev-deterministic-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-deterministic-benchmark) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [jev-devtools](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-devtools) |  | `patterns` 2026-12-17 · `call site` 2026-11-09 · `summary` |
| [jev-doom](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-doom) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [vision-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#vision-jev) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [jev-dronecam](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dronecam) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [jev-esketcher](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-esketcher) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [jev-evaluation-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-evaluation-lab) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [pi-jev-eye](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-jev-eye) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [jev-feedback-triage](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-feedback-triage) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [jev-filter](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-filter) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [jev-flow](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-flow) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [jev-flywheel](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-flywheel) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [jev-sheets](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-sheets) |  | `call site` 2026-12-15 · `summary` |
| [jev-for-marketers](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-for-marketers) |  | `call site` 2026-12-01 · `summary` |
| [jev-qa-demos](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-qa-demos) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [jev-foundry-judge](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-foundry-judge) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [jev-fuse](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-fuse) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [jev-gate-lymagics](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-gate-lymagics) |  | `call site` 2026-12-28 · `question_types` · `summary` |
| [jev-harness-apixly-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness-apixly-ai) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [jev-heuristic-adapter](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-heuristic-adapter) |  | `call site` 2026-12-08 · `summary` |
| [jev-hub](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-hub) |  | `patterns` 2026-12-17 · `call site` 2026-12-17 · `question_types` · `summary` |
| [jev-humanize-writing](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-humanize-writing) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [jev-inference-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-inference-router) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [jev-inspector](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-inspector) |  | `call site` 2026-11-29 · `summary` |
| [jev-job-matching](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-job-matching) |  | `call site` 2026-12-05 · `question_types` · `summary` |
| [jev-lab-brendanh18](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-lab-brendanh18) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [jev-linter-action](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-linter-action) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [jev-mail-kirtanugreja](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mail-kirtanugreja) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [jev-mail-triage](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mail-triage) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [mcp-server-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#mcp-server-jev) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [jev-model-router-zerone-agents](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-model-router-zerone-agents) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [laravel-jev-moderation](https://kydlikebtc.github.io/awesome-jev/?lang=en#laravel-jev-moderation) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [jev-observer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-observer) |  | `call site` 2026-11-25 · `summary` |
| [jev-onco-statistical-hierarchy](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-onco-statistical-hierarchy) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [jev-orc](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-orc) |  | `call site` 2026-11-13 · `question_types` · `summary` |
| [jev-paper-trader](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-paper-trader) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [jev-persian-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-persian-benchmark) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [jev-play-games](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-play-games) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [jev-factorio](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-factorio) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [jev-vampire-survivors](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-vampire-survivors) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [jev-playwright](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-playwright) |  | `call site` 2026-10-24 · `summary` |
| [jev-pr-quality](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-pr-quality) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jev-projects](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-projects) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [jev-research-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-research-mcp) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [jev-router-aianytime](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-aianytime) |  | `call site` 2026-11-13 · `question_types` · `summary` |
| [jev-router-playground](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-playground) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [jev-routing-createrw](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-routing-createrw) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [jev-skill-marcodicesare-dev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill-marcodicesare-dev) |  | `call site` 2026-12-15 · `summary` |
| [jev-skill-router-kelasdev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill-router-kelasdev) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [jev-skills](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skills) |  | `call site` 2026-11-13 · `question_types` · `summary` |
| [jev-awesome-skills](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-awesome-skills) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [jev-skills-market](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skills-market) |  | `call site` 2026-12-28 · `question_types` · `summary` |
| [jev-starter-yanflizi56](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-starter-yanflizi56) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [jev-switch](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-switch) |  | `call site` 2026-10-24 · `summary` |
| [jev-talks](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-talks) |  | `patterns` 2026-12-17 · `call site` 2026-11-10 · `question_types` · `summary` |
| [jev-tweet-radar](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-tweet-radar) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [jev-unpack-hook](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-unpack-hook) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [jev-voice-computer-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-voice-computer-use) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [jev-aita](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-aita) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [jev-baselines-eval](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-baselines-eval) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jev-workflow](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-workflow) |  | `call site` 2026-12-08 · `summary` |
| [jev-workshop](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-workshop) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [jev-world-map](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-world-map) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [jev-x-blocker](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-x-blocker) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [jev-v8](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-v8) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [jev-synergy-screening](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-synergy-screening) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [jev-dimabsa](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dimabsa) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [fhir-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#fhir-jev) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [jev-test-chepyle](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-test-chepyle) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [board-games](https://kydlikebtc.github.io/awesome-jev/?lang=en#board-games) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [jev-chorylee7](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-chorylee7) |  | `patterns` 2026-11-19 · `call site` 2026-11-19 · `summary` |
| [jev-playground-ahmar004](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-playground-ahmar004) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [jev-job-by-job](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-job-by-job) |  | `call site` 2026-12-01 · `summary` |
| [jev-2048](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-2048) |  | `patterns` 2026-12-24 |
| [jev-agent-hooks](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-hooks) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [jev-agent-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-router) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [jev-agent-skill-frederico-kluser](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-skill-frederico-kluser) |  | `call site` 2026-12-21 · `summary` |
| [jev-agent-toolkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-toolkit) |  | `patterns` 2026-12-24 · `call site` 2026-12-12 · `summary` |
| [jev-answers](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-answers) |  | `call site` 2026-12-21 · `summary` |
| [jev-arena-nanojev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-arena-nanojev) |  | `patterns` 2026-12-24 |
| [jev-autoyolo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-autoyolo) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [jev-board-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-board-lab) |  | `summary` |
| [jev-boe-demo](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-boe-demo) |  | `summary` |
| [jev-bot](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-bot) |  | `patterns` 2026-12-24 |
| [jev-box-tracking](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-box-tracking) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jev-browser-dennisonbertram](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-browser-dennisonbertram) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [jev-browser-anandrajaram21](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-browser-anandrajaram21) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [jev-browser-qa](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-browser-qa) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [jev-browser-use-imanshu03](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-browser-use-imanshu03) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [jev-browser-wingman](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-browser-wingman) |  | `call site` 2026-11-09 · `question_types` · `summary` |
| [jev-bua](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-bua) |  | `call site` 2026-12-27 · `question_types` · `summary` |
| [jev-calibrated-narrative-coding](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-calibrated-narrative-coding) |  | `summary` |
| [jev-calorie-checker](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-calorie-checker) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [jev-cascade](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cascade) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `question_types` · `summary` |
| [jev-claud](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-claud) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [jev-claude-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-claude-router) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [jev-claw](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-claw) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [jev-cli-portlandhodl](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cli-portlandhodl) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [jev-cli-fiale-plus](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cli-fiale-plus) |  | `call site` 2026-12-26 · `summary` |
| [jev-cli-gmaxxxie](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cli-gmaxxxie) |  | `call site` 2026-12-07 · `summary` |
| [jev-client](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-client) |  | `patterns` 2026-11-26 · `call site` 2026-11-26 · `question_types` · `summary` |
| [jev-codebook](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-codebook) |  | `call site` 2026-12-15 · `question_types` · `summary` |
| [jev-cognitive-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-cognitive-mcp) |  | `patterns` 2026-12-10 · `call site` 2026-12-10 · `question_types` · `summary` |
| [jev-compactor](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-compactor) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [jev-compare](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-compare) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [jev-decision-gate](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-decision-gate) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [jev-decision-models-xai](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-decision-models-xai) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `question_types` · `summary` |
| [jev-demofast](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-demofast) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [jev-demos](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-demos) |  | `call site` 2026-11-08 · `question_types` · `summary` |
| [jev-demos-datagobes](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-demos-datagobes) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [jev-dev-harness](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dev-harness) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [jev-dom](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dom) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [jev-driver](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-driver) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [jev-dynamic-ui](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dynamic-ui) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [jev-effort-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-effort-router) |  | `call site` 2026-11-13 · `question_types` · `summary` |
| [jev-effort-router-hasanzaman22](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-effort-router-hasanzaman22) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [decision-enhanced-plugin](https://kydlikebtc.github.io/awesome-jev/?lang=en#decision-enhanced-plugin) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [jev-eval-cmaintz](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-eval-cmaintz) |  | `call site` 2026-12-19 · `summary` |
| [jev-expert](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-expert) |  | `call site` 2026-12-22 · `summary` |
| [jev-fabric](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-fabric) |  | `call site` 2026-12-24 · `question_types` · `summary` |
| [jev-frame](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-frame) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [jev-go-stumble](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-go-stumble) |  | `call site` 2026-12-05 · `question_types` · `summary` |
| [jev-grand-prix](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-grand-prix) |  | `patterns` 2026-12-17 |
| [jev-guardbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-guardbench) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [jev-guardrails](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-guardrails) |  | `patterns` 2026-11-19 · `call site` 2026-11-19 · `question_types` · `summary` |
| [jev-harness-talya1412](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-harness-talya1412) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [jev-helper](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-helper) |  | `call site` 2026-11-09 · `question_types` · `summary` |
| [jev-hooks-7hemas7er](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-hooks-7hemas7er) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [jev-hooks-austpryb](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-hooks-austpryb) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [jev-humanizer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-humanizer) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [jev-imdb-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-imdb-benchmark) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [jev-ios-bridge](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ios-bridge) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [jev-it](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-it) |  | `call site` 2026-12-07 · `summary` |
| [jev-java-cmaintz](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-java-cmaintz) |  | `call site` 2026-12-29 · `summary` |
| [jev-judge](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-judge) |  | `call site` 2026-12-14 · `summary` |
| [jev-kit-keiffff](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-kit-keiffff) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [jev-laya-dsh](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-laya-dsh) |  | `patterns` 2026-11-19 · `call site` 2026-11-19 · `summary` |
| [jev-mahjong-bench](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mahjong-bench) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [jev-map](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-map) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [jev-max](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-max) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [jev-mcp-afloat16](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-afloat16) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [jev-mcp-arunav25](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-arunav25) |  | `patterns` 2026-12-17 |
| [jev-mcp-codaaiteam](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-codaaiteam) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [jev-mcp-codeia-academy](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-codeia-academy) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [jev-mcp-rashedint32](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-rashedint32) |  | `patterns` 2026-12-17 |
| [jev-mcp-songokou1983](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-songokou1983) |  | `patterns` 2026-11-19 · `call site` 2026-11-19 · `question_types` · `summary` |
| [jev-mcp-rgryta](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-rgryta) |  | `call site` 2026-12-22 · `summary` |
| [jev-mcp-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mcp-router) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [jev-minesweeper](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-minesweeper) |  | `patterns` 2026-12-10 |
| [jev-msw](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-msw) |  | `call site` 2026-11-23 · `summary` |
| [jev-navigator](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-navigator) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [jev-no-bullshit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-no-bullshit) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [jev-oncall](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-oncall) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jev-playground-exponen-agi](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-playground-exponen-agi) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [jev-plays-pokemon](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-plays-pokemon) |  | `patterns` 2026-12-24 |
| [let-jev-play-pokemon](https://kydlikebtc.github.io/awesome-jev/?lang=en#let-jev-play-pokemon) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [jev-quant](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-quant) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [jev-reach](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-reach) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [jev-ts-repl](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-ts-repl) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [jev-resume-disqualifier](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-resume-disqualifier) |  | `patterns` 2026-12-24 |
| [jev-review-cntryl](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-review-cntryl) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [jev-riffs](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-riffs) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [jev-omp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-omp) |  | `call site` 2026-12-28 · `summary` |
| [jev-adaptive-granularity-wm](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-adaptive-granularity-wm) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [jev-router-pyxl-dev](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-pyxl-dev) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [jev-router-covre81](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-covre81) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [jev-router-bender-88](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-bender-88) |  | `call site` 2026-12-21 · `question_types` · `summary` |
| [jev-router-hectorj2f](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-hectorj2f) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [jev-router-hoppin-sorter](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-hoppin-sorter) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [jev-samples](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-samples) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [jev-sdk-go](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-sdk-go) |  | `call site` 2026-12-26 · `summary` |
| [jev-shield-caiovicentino](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-shield-caiovicentino) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [jev-sinhala-review](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-sinhala-review) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [jev-skill](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill) |  | `call site` 2026-12-01 · `summary` |
| [jev-skill-suggestion](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skill-suggestion) |  | `patterns` 2026-12-17 · `call site` 2026-12-17 · `question_types` · `summary` |
| [jev-skillbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-skillbench) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [jev-snake-lalitsonawane](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-snake-lalitsonawane) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [jev-state](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-state) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [jev-swap](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-swap) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [jev-t-rex-runner](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-t-rex-runner) |  | `patterns` 2026-12-17 |
| [jev-table-import-mapper](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-table-import-mapper) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [jev-test-mity-prodgen](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-test-mity-prodgen) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [jev-testing](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-testing) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [jev-tool-search](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-tool-search) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [jev-toolkit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-toolkit) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [jev-toolkit-wrenik](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-toolkit-wrenik) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [jev-triage-boldbug1](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-triage-boldbug1) |  | `summary` |
| [jev-triage-danfry1](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-triage-danfry1) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [jev-vs-cosine](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-vs-cosine) |  | `call site` 2026-12-28 · `question_types` · `summary` |
| [jev-vs-pii](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-vs-pii) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [jev-wingman](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-wingman) |  | `patterns` 2026-12-24 |
| [jev-x-kit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-x-kit) |  | `patterns` 2026-12-17 |
| [jev-xray](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-xray) |  | `call site` 2026-12-30 · `summary` |
| [jev-yt-time-saver](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-yt-time-saver) |  | `patterns` 2026-12-17 |
| [jev-net](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-net) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [jev4s](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev4s) |  | `patterns` 2026-11-26 · `call site` 2026-11-26 · `question_types` · `summary` |
| [jev-jsonschema](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-jsonschema) |  | `patterns` 2026-12-17 |
| [jev-router-twilso24](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-router-twilso24) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [jevals-duberblock](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevals-duberblock) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [jevalyzer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevalyzer) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [jevapi](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevapi) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [jevban](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevban) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [jevbench-leanmcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevbench-leanmcp) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [jevbrief](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevbrief) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jevcheck](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevcheck) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [jevchik](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevchik) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [jevcompat](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevcompat) |  | `call site` 2026-11-14 · `summary` |
| [jevemon](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevemon) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [jevest](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevest) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [jevextract](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevextract) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [jevflix](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevflix) |  | `summary` |
| [jevgag](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgag) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [jevgate-gordonbrander](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevgate-gordonbrander) |  | `call site` 2026-11-08 · `question_types` · `summary` |
| [jevguard-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevguard-mcp) |  | `call site` 2026-12-26 · `summary` |
| [jevi](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevi) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [jevify-uspraveen](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevify-uspraveen) |  | `call site` 2026-11-10 · `summary` |
| [jev-agent-kit](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-agent-kit) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [jevkit-bragamat](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevkit-bragamat) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [jevlens](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlens) |  | `call site` 2026-12-15 · `summary` |
| [jevlin](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlin) |  | `call site` 2026-12-15 · `summary` |
| [jevlint-fox-islam](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevlint-fox-islam) |  | `call site` 2026-12-26 · `summary` |
| [jevmail-hwong103](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmail-hwong103) |  | `patterns` 2026-12-10 · `call site` 2026-12-10 · `question_types` · `summary` |
| [jevman](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevman) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jevmate](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmate) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [jevmcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevmcp) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [jev-mem-illescasdaniel](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-mem-illescasdaniel) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [jevner](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevner) |  | `patterns` 2026-12-03 · `call site` 2026-12-03 · `question_types` · `summary` |
| [jevopt](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevopt) |  | `patterns` 2026-12-24 |
| [jevoss](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevoss) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [jevout](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevout) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [jevpad](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevpad) |  | `call site` 2026-12-21 · `summary` |
| [jevpilot-bloudhood](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevpilot-bloudhood) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [jevpolicy](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevpolicy) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [jevrag](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevrag) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jevrail](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevrail) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [jevris](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevris) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [jevrouter-hangchi](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevrouter-hangchi) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [jevskill](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevskill) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [jevsnap](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevsnap) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jevsome-projects](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevsome-projects) |  | `patterns` 2026-11-26 · `call site` 2026-11-26 · `question_types` · `summary` |
| [jevsql](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevsql) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [jevsus](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevsus) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [jevswiftsdk](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevswiftsdk) |  | `summary` |
| [jevtpp](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevtpp) |  | `call site` 2026-10-24 · `summary` |
| [jevtest](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevtest) |  | `patterns` 2026-12-17 |
| [jevtok](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevtok) |  | `patterns` 2026-12-24 |
| [jevtok-ts](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevtok-ts) |  | `call site` 2026-11-20 · `summary` |
| [jevtools](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevtools) |  | `call site` 2026-11-13 · `question_types` · `summary` |
| [jevtrace](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevtrace) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [jevvium](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevvium) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [jevway](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevway) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [jevx](https://kydlikebtc.github.io/awesome-jev/?lang=en#jevx) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [jev-runner](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-runner) |  | `call site` 2026-12-27 · `summary` |
| [juardrails](https://kydlikebtc.github.io/awesome-jev/?lang=en#juardrails) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [judge-rails](https://kydlikebtc.github.io/awesome-jev/?lang=en#judge-rails) |  | `call site` 2026-12-14 · `summary` |
| [judgekit](https://kydlikebtc.github.io/awesome-jev/?lang=en#judgekit) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [judgment](https://kydlikebtc.github.io/awesome-jev/?lang=en#judgment) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [juger-vite-bloquer-juste](https://kydlikebtc.github.io/awesome-jev/?lang=en#juger-vite-bloquer-juste) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [kite-population-simulator](https://kydlikebtc.github.io/awesome-jev/?lang=en#kite-population-simulator) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [jev-dotnet-kkdev92](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dotnet-kkdev92) |  | `call site` 2026-12-27 · `summary` |
| [klibjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#klibjev) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [kneejerk](https://kydlikebtc.github.io/awesome-jev/?lang=en#kneejerk) |  | `call site` 2026-11-30 · `summary` |
| [langgraph-jev-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#langgraph-jev-router) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [laravel-typesafe-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#laravel-typesafe-jev) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [lark-mbti-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#lark-mbti-jev) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [laya-vs-jev-on-open-food-facts-dataset](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-vs-jev-on-open-food-facts-dataset) |  | `call site` 2026-12-15 · `question_types` · `summary` |
| [laya-java](https://kydlikebtc.github.io/awesome-jev/?lang=en#laya-java) |  | `call site` 2026-11-19 · `summary` |
| [ldraw-nova](https://kydlikebtc.github.io/awesome-jev/?lang=en#ldraw-nova) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [leash](https://kydlikebtc.github.io/awesome-jev/?lang=en#leash) |  | `call site` 2026-12-27 · `question_types` · `summary` |
| [legends-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#legends-jev) |  | `patterns` 2026-11-19 · `call site` 2026-11-19 · `question_types` · `summary` |
| [lgtm](https://kydlikebtc.github.io/awesome-jev/?lang=en#lgtm) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [light-decision-mcp](https://kydlikebtc.github.io/awesome-jev/?lang=en#light-decision-mcp) |  | `call site` 2026-12-21 · `summary` |
| [lisa](https://kydlikebtc.github.io/awesome-jev/?lang=en#lisa) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [liuyao](https://kydlikebtc.github.io/awesome-jev/?lang=en#liuyao) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [bosco](https://kydlikebtc.github.io/awesome-jev/?lang=en#bosco) |  | `call site` 2026-12-03 · `summary` |
| [loadout](https://kydlikebtc.github.io/awesome-jev/?lang=en#loadout) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [mappity](https://kydlikebtc.github.io/awesome-jev/?lang=en#mappity) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [mastering-jev-and-kev-book](https://kydlikebtc.github.io/awesome-jev/?lang=en#mastering-jev-and-kev-book) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [mcps-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#mcps-typesafe) |  | `call site` 2026-12-18 · `summary` |
| [mcts-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#mcts-agent) |  | `patterns` 2026-12-17 |
| [mechanical-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#mechanical-jev) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [meddecide](https://kydlikebtc.github.io/awesome-jev/?lang=en#meddecide) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `question_types` · `summary` |
| [medplum-provider-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#medplum-provider-jev) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [memworthy](https://kydlikebtc.github.io/awesome-jev/?lang=en#memworthy) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [mercury-agent-featuring-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#mercury-agent-featuring-jev) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [metajev](https://kydlikebtc.github.io/awesome-jev/?lang=en#metajev) |  | `call site` 2026-12-21 · `summary` |
| [metis](https://kydlikebtc.github.io/awesome-jev/?lang=en#metis) |  | `call site` 2026-11-05 |
| [minos-net](https://kydlikebtc.github.io/awesome-jev/?lang=en#minos-net) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [mnemon-memory-agent](https://kydlikebtc.github.io/awesome-jev/?lang=en#mnemon-memory-agent) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [mobile-jev-ultrafast](https://kydlikebtc.github.io/awesome-jev/?lang=en#mobile-jev-ultrafast) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [model-router-techpreacher](https://kydlikebtc.github.io/awesome-jev/?lang=en#model-router-techpreacher) |  | `call site` 2026-12-21 · `question_types` · `summary` |
| [model-effort-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#model-effort-router) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [model-picker](https://kydlikebtc.github.io/awesome-jev/?lang=en#model-picker) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [model-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#model-router) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [model-router-python](https://kydlikebtc.github.io/awesome-jev/?lang=en#model-router-python) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [modelrudder](https://kydlikebtc.github.io/awesome-jev/?lang=en#modelrudder) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [monsterjevactionalizer](https://kydlikebtc.github.io/awesome-jev/?lang=en#monsterjevactionalizer) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [mood-pixels](https://kydlikebtc.github.io/awesome-jev/?lang=en#mood-pixels) |  | `call site` 2026-12-21 · `question_types` · `summary` |
| [moongate](https://kydlikebtc.github.io/awesome-jev/?lang=en#moongate) |  | `call site` 2026-12-28 · `summary` |
| [n8n-ai-brief-workflow](https://kydlikebtc.github.io/awesome-jev/?lang=en#n8n-ai-brief-workflow) |  | `call site` 2026-12-16 · `question_types` · `summary` |
| [kira-ai-plugin-multi-decision](https://kydlikebtc.github.io/awesome-jev/?lang=en#kira-ai-plugin-multi-decision) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [n8n-nodes-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#n8n-nodes-jev) |  | `patterns` 2026-12-17 |
| [jev-nethack](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-nethack) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [neutron-email-triage](https://kydlikebtc.github.io/awesome-jev/?lang=en#neutron-email-triage) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [new-api-plugin-typesafe](https://kydlikebtc.github.io/awesome-jev/?lang=en#new-api-plugin-typesafe) |  | `patterns` 2026-12-17 |
| [node-decision-model](https://kydlikebtc.github.io/awesome-jev/?lang=en#node-decision-model) |  | `call site` 2026-12-09 · `summary` |
| [nu-plugin-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#nu-plugin-jev) |  | `call site` 2026-11-22 · `question_types` · `summary` |
| [jev-311-heatmap](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-311-heatmap) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [omp-jevify](https://kydlikebtc.github.io/awesome-jev/?lang=en#omp-jevify) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `summary` |
| [omp-maestro](https://kydlikebtc.github.io/awesome-jev/?lang=en#omp-maestro) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [omp-statify](https://kydlikebtc.github.io/awesome-jev/?lang=en#omp-statify) |  | `call site` 2026-12-21 · `question_types` · `summary` |
| [sqwish-onehot](https://kydlikebtc.github.io/awesome-jev/?lang=en#sqwish-onehot) |  | `summary` |
| [onesie](https://kydlikebtc.github.io/awesome-jev/?lang=en#onesie) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [open-model-gateway](https://kydlikebtc.github.io/awesome-jev/?lang=en#open-model-gateway) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `question_types` · `summary` |
| [opencode-jev-compactor](https://kydlikebtc.github.io/awesome-jev/?lang=en#opencode-jev-compactor) |  | `call site` 2026-12-11 · `question_types` · `summary` |
| [opencode-context-pruner](https://kydlikebtc.github.io/awesome-jev/?lang=en#opencode-context-pruner) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [opencode-jev-guard](https://kydlikebtc.github.io/awesome-jev/?lang=en#opencode-jev-guard) |  | `call site` 2026-11-05 |
| [opencode-jev-pre-llm](https://kydlikebtc.github.io/awesome-jev/?lang=en#opencode-jev-pre-llm) |  | `call site` 2026-12-15 · `question_types` · `summary` |
| [opencode-jev-safe-compact](https://kydlikebtc.github.io/awesome-jev/?lang=en#opencode-jev-safe-compact) |  | `call site` 2026-12-15 · `question_types` · `summary` |
| [openevals](https://kydlikebtc.github.io/awesome-jev/?lang=en#openevals) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [openjev-lookski](https://kydlikebtc.github.io/awesome-jev/?lang=en#openjev-lookski) |  | `call site` 2026-11-10 · `summary` |
| [claude-jev-darwintechlab](https://kydlikebtc.github.io/awesome-jev/?lang=en#claude-jev-darwintechlab) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [openpave-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#openpave-jev) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [optio-audio-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#optio-audio-jev) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [paperless-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#paperless-jev) |  | `call site` 2026-11-28 · `question_types` · `summary` |
| [pasteguard](https://kydlikebtc.github.io/awesome-jev/?lang=en#pasteguard) |  | `call site` 2026-12-14 · `question_types` · `summary` |
| [pgdocket](https://kydlikebtc.github.io/awesome-jev/?lang=en#pgdocket) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [photo-ferret](https://kydlikebtc.github.io/awesome-jev/?lang=en#photo-ferret) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [pi-agent-foreman](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-agent-foreman) |  | `call site` 2026-11-05 |
| [pi-auto](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-auto) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [pi-classifier](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-classifier) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `summary` |
| [pi-jev-pilot](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-jev-pilot) |  | `call site` 2026-12-27 · `summary` |
| [pi-jev-router-caph-dev](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-jev-router-caph-dev) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [pi-jev-todo-audit](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-jev-todo-audit) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [pi-jfiles](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-jfiles) |  | `call site` 2026-11-28 · `question_types` · `summary` |
| [pi-sieve](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-sieve) |  | `call site` 2026-12-21 · `question_types` · `summary` |
| [pi-skimmer](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-skimmer) |  | `call site` 2026-11-24 · `question_types` · `summary` |
| [pi-typesafe-approve](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-typesafe-approve) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [plan-anchor](https://kydlikebtc.github.io/awesome-jev/?lang=en#plan-anchor) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [playjev-moeclubm](https://kydlikebtc.github.io/awesome-jev/?lang=en#playjev-moeclubm) |  | `patterns` 2026-12-17 · `call site` 2026-12-11 · `summary` |
| [playwright-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#playwright-jev) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [pm-decisions](https://kydlikebtc.github.io/awesome-jev/?lang=en#pm-decisions) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [pm-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#pm-jev) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [press-oclock](https://kydlikebtc.github.io/awesome-jev/?lang=en#press-oclock) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [privatemode-decisions-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#privatemode-decisions-benchmark) |  | `call site` 2026-11-17 · `question_types` · `summary` |
| [protoc-gen-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#protoc-gen-jev) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [decide](https://kydlikebtc.github.io/awesome-jev/?lang=en#decide) |  | `call site` 2026-11-25 · `question_types` · `summary` |
| [30x-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#30x-jev) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [jev-decision-layer](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-decision-layer) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [question-kit](https://kydlikebtc.github.io/awesome-jev/?lang=en#question-kit) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [quiet-feed](https://kydlikebtc.github.io/awesome-jev/?lang=en#quiet-feed) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [understanding-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#understanding-jev) |  | `call site` 2026-12-05 · `question_types` · `summary` |
| [readycode-reader](https://kydlikebtc.github.io/awesome-jev/?lang=en#readycode-reader) |  | `call site` 2026-12-15 · `question_types` · `summary` |
| [reasoning-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#reasoning-router) |  | `call site` 2026-11-07 · `question_types` · `summary` |
| [reflex-starttoaster](https://kydlikebtc.github.io/awesome-jev/?lang=en#reflex-starttoaster) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [reflex-ursuciprian](https://kydlikebtc.github.io/awesome-jev/?lang=en#reflex-ursuciprian) |  | `call site` 2026-11-14 · `question_types` · `summary` |
| [reflex-computer-use](https://kydlikebtc.github.io/awesome-jev/?lang=en#reflex-computer-use) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [reflexbench](https://kydlikebtc.github.io/awesome-jev/?lang=en#reflexbench) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [resolveiq-by-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#resolveiq-by-jev) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [resurface](https://kydlikebtc.github.io/awesome-jev/?lang=en#resurface) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [ripwire-broker](https://kydlikebtc.github.io/awesome-jev/?lang=en#ripwire-broker) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [river-oaks](https://kydlikebtc.github.io/awesome-jev/?lang=en#river-oaks) |  | `call site` 2026-12-05 · `question_types` · `summary` |
| [rlcd-gateway](https://kydlikebtc.github.io/awesome-jev/?lang=en#rlcd-gateway) |  | `call site` 2026-11-14 · `summary` |
| [rone](https://kydlikebtc.github.io/awesome-jev/?lang=en#rone) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `summary` |
| [router-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#router-jev) |  | `call site` 2026-12-28 · `question_types` · `summary` |
| [nifi-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#nifi-jev) |  | `call site` 2026-12-15 · `question_types` · `summary` |
| [ru-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#ru-jev) |  | `call site` 2026-12-02 · `summary` |
| [rubikjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#rubikjev) |  | `patterns` 2026-12-17 |
| [rust-sysone](https://kydlikebtc.github.io/awesome-jev/?lang=en#rust-sysone) |  | `patterns` 2026-12-24 · `call site` 2026-11-05 |
| [rwxlite](https://kydlikebtc.github.io/awesome-jev/?lang=en#rwxlite) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [s1-tui](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1-tui) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [s1-core](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1-core) |  | `call site` 2026-12-14 · `summary` |
| [s1flow](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1flow) |  | `call site` 2026-12-23 · `summary` |
| [s1kit](https://kydlikebtc.github.io/awesome-jev/?lang=en#s1kit) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `summary` |
| [sael](https://kydlikebtc.github.io/awesome-jev/?lang=en#sael) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [safer-with-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#safer-with-jev) |  | `call site` 2026-12-05 · `question_types` · `summary` |
| [sapho](https://kydlikebtc.github.io/awesome-jev/?lang=en#sapho) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [scientific-decision-eval](https://kydlikebtc.github.io/awesome-jev/?lang=en#scientific-decision-eval) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [second-judge](https://kydlikebtc.github.io/awesome-jev/?lang=en#second-judge) |  | `patterns` 2026-12-16 · `call site` 2026-12-16 · `question_types` · `summary` |
| [secondlayer](https://kydlikebtc.github.io/awesome-jev/?lang=en#secondlayer) |  | `patterns` 2026-12-17 |
| [semantic-lint](https://kydlikebtc.github.io/awesome-jev/?lang=en#semantic-lint) |  | `call site` 2026-12-13 · `question_types` · `summary` |
| [semble-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#semble-jev) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [chat-signal-analyzer](https://kydlikebtc.github.io/awesome-jev/?lang=en#chat-signal-analyzer) |  | `call site` 2026-12-27 · `question_types` · `summary` |
| [skarva](https://kydlikebtc.github.io/awesome-jev/?lang=en#skarva) |  | `call site` 2026-12-12 · `question_types` · `summary` |
| [skill-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#skill-router) |  | `patterns` 2026-12-24 |
| [skillfeed](https://kydlikebtc.github.io/awesome-jev/?lang=en#skillfeed) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [slidepilot](https://kydlikebtc.github.io/awesome-jev/?lang=en#slidepilot) |  | `call site` 2026-11-05 · `summary` |
| [slopmop](https://kydlikebtc.github.io/awesome-jev/?lang=en#slopmop) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [slop-block](https://kydlikebtc.github.io/awesome-jev/?lang=en#slop-block) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [eidos-smart-actions-plugin](https://kydlikebtc.github.io/awesome-jev/?lang=en#eidos-smart-actions-plugin) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [snapif](https://kydlikebtc.github.io/awesome-jev/?lang=en#snapif) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [social-risk-qwen-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#social-risk-qwen-jev) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [sommelier](https://kydlikebtc.github.io/awesome-jev/?lang=en#sommelier) |  | `call site` 2026-11-09 · `question_types` · `summary` |
| [spending-effort-with-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#spending-effort-with-jev) |  | `call site` 2026-11-10 · `question_types` · `summary` |
| [stopspam-jev-bot](https://kydlikebtc.github.io/awesome-jev/?lang=en#stopspam-jev-bot) |  | `call site` 2026-12-27 · `question_types` · `summary` |
| [strayguard](https://kydlikebtc.github.io/awesome-jev/?lang=en#strayguard) |  | `call site` 2026-12-28 · `question_types` · `summary` |
| [pi-subagent-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#pi-subagent-jev) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [switchboard-gauravlahoti](https://kydlikebtc.github.io/awesome-jev/?lang=en#switchboard-gauravlahoti) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [system-1-decision-benchmark](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-1-decision-benchmark) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [system-one-bench](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-bench) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [systemone-delphi](https://kydlikebtc.github.io/awesome-jev/?lang=en#systemone-delphi) |  | `patterns` 2026-11-26 · `call site` 2026-11-26 · `question_types` · `summary` |
| [systemone-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#systemone-lab) |  | `call site` 2026-11-24 · `summary` |
| [systemone-playground](https://kydlikebtc.github.io/awesome-jev/?lang=en#systemone-playground) |  | `call site` 2026-12-13 · `summary` |
| [system-one-asynq-io](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-asynq-io) |  | `call site` 2026-12-13 · `summary` |
| [system-one-desplega-ai](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-desplega-ai) |  | `call site` 2026-12-01 · `question_types` · `summary` |
| [system-one-control-bench](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-control-bench) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [hermes-system-one](https://kydlikebtc.github.io/awesome-jev/?lang=en#hermes-system-one) |  | `patterns` 2026-12-24 · `call site` 2026-12-19 · `summary` |
| [system-one-reviewer](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-reviewer) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [system-one-router](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-router) |  | `call site` 2026-12-18 · `question_types` · `summary` |
| [system-one-security](https://kydlikebtc.github.io/awesome-jev/?lang=en#system-one-security) |  | `call site` 2026-12-15 · `question_types` · `summary` |
| [system2](https://kydlikebtc.github.io/awesome-jev/?lang=en#system2) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [systemonedecisionsconsole](https://kydlikebtc.github.io/awesome-jev/?lang=en#systemonedecisionsconsole) |  | `call site` 2026-12-03 · `summary` |
| [jev-dsl-boxxxie](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dsl-boxxxie) |  | `call site` 2026-12-30 · `summary` |
| [jev-tab-grouper](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-tab-grouper) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [jev-taifoon-io](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-taifoon-io) |  | `call site` 2026-12-29 · `question_types` · `summary` |
| [taurus-jev-sdk-go](https://kydlikebtc.github.io/awesome-jev/?lang=en#taurus-jev-sdk-go) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [tetrajev](https://kydlikebtc.github.io/awesome-jev/?lang=en#tetrajev) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `question_types` · `summary` |
| [jev-text-classification](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-text-classification) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [tf-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#tf-jev) |  | `call site` 2026-12-07 · `question_types` · `summary` |
| [thinkdial](https://kydlikebtc.github.io/awesome-jev/?lang=en#thinkdial) |  | `patterns` 2026-12-24 · `call site` 2026-12-24 · `question_types` · `summary` |
| [thinkthen](https://kydlikebtc.github.io/awesome-jev/?lang=en#thinkthen) |  | `call site` 2026-11-09 · `question_types` · `summary` |
| [jev-tic-tac-toe](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-tic-tac-toe) |  | `call site` 2026-12-28 · `question_types` · `summary` |
| [tiershift](https://kydlikebtc.github.io/awesome-jev/?lang=en#tiershift) |  | `summary` |
| [tinystruct-typesafe-sdk](https://kydlikebtc.github.io/awesome-jev/?lang=en#tinystruct-typesafe-sdk) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [todo-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#todo-jev) |  | `call site` 2026-12-06 · `question_types` · `summary` |
| [tokencrunch](https://kydlikebtc.github.io/awesome-jev/?lang=en#tokencrunch) |  | `call site` 2026-12-18 · `question_types` · `summary` |
| [toolhunch](https://kydlikebtc.github.io/awesome-jev/?lang=en#toolhunch) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [toolscout](https://kydlikebtc.github.io/awesome-jev/?lang=en#toolscout) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [trading-bot-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#trading-bot-jev) |  | `call site` 2026-11-18 · `question_types` · `summary` |
| [transcript-scorecard](https://kydlikebtc.github.io/awesome-jev/?lang=en#transcript-scorecard) |  | `call site` 2026-11-19 |
| [trio-spark](https://kydlikebtc.github.io/awesome-jev/?lang=en#trio-spark) |  | `call site` 2026-11-11 · `summary` |
| [tryjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#tryjev) |  | `patterns` 2026-12-17 · `call site` 2026-11-10 · `question_types` · `summary` |
| [typecheck](https://kydlikebtc.github.io/awesome-jev/?lang=en#typecheck) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [jev-sudoku-analytics](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-sudoku-analytics) |  | `call site` 2026-12-28 · `question_types` · `summary` |
| [typesafe-sdk-go-captain-corgi](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-sdk-go-captain-corgi) |  | `call site` 2026-11-08 · `question_types` · `summary` |
| [typesafe-sdk-cpp](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-sdk-cpp) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [typesafe-cli-geilt](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-cli-geilt) |  | `call site` 2026-11-20 · `question_types` · `summary` |
| [typesafe-rust-sdk](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-rust-sdk) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [typesafe-cli-gajaguar](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-cli-gajaguar) |  | `call site` 2026-12-28 · `summary` |
| [typesafe-jev-workflows](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-jev-workflows) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [typesafe-ai-php](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ai-php) |  | `call site` 2026-10-24 · `summary` |
| [typesafe-ai-php-client](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ai-php-client) |  | `call site` 2026-12-28 · `summary` |
| [typesafe-ai-rust-sdk](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ai-rust-sdk) |  | `call site` 2026-11-29 · `question_types` · `summary` |
| [typesafe-cascade](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-cascade) |  | `call site` 2026-12-15 · `question_types` · `summary` |
| [typesafe-client-haileyok](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-client-haileyok) |  | `call site` 2026-10-24 · `question_types` · `summary` |
| [typesafe-java](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-java) |  | `call site` 2026-12-23 · `summary` |
| [typesafe-jev-ruby](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-jev-ruby) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [typesafe-ui](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-ui) |  | `patterns` 2026-12-17 |
| [typesafe4s](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe4s) |  | `call site` 2026-12-12 · `summary` |
| [typesafe-dotnet](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-dotnet) |  | `call site` 2026-11-11 · `question_types` · `summary` |
| [typewright](https://kydlikebtc.github.io/awesome-jev/?lang=en#typewright) |  | `patterns` 2026-12-24 · `call site` 2026-11-09 · `question_types` · `summary` |
| [umby-jev-stack](https://kydlikebtc.github.io/awesome-jev/?lang=en#umby-jev-stack) |  | `call site` 2026-12-08 · `question_types` · `summary` |
| [undertone](https://kydlikebtc.github.io/awesome-jev/?lang=en#undertone) |  | `call site` 2026-11-09 · `question_types` · `summary` |
| [typesafejevplayground](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafejevplayground) |  | `call site` 2026-11-08 · `question_types` · `summary` |
| [using-typesafe-and-pinecone](https://kydlikebtc.github.io/awesome-jev/?lang=en#using-typesafe-and-pinecone) |  | `call site` 2026-11-30 · `question_types` · `summary` |
| [utsuwa](https://kydlikebtc.github.io/awesome-jev/?lang=en#utsuwa) |  | `call site` 2026-12-28 · `question_types` · `summary` |
| [vd-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#vd-jev) |  | `call site` 2026-11-21 · `question_types` · `summary` |
| [veilgate](https://kydlikebtc.github.io/awesome-jev/?lang=en#veilgate) |  | `call site` 2026-12-19 · `question_types` · `summary` |
| [vellum](https://kydlikebtc.github.io/awesome-jev/?lang=en#vellum) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [verdict](https://kydlikebtc.github.io/awesome-jev/?lang=en#verdict) |  | `call site` 2026-11-11 · `summary` |
| [filament](https://kydlikebtc.github.io/awesome-jev/?lang=en#filament) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [vigilant-heron](https://kydlikebtc.github.io/awesome-jev/?lang=en#vigilant-heron) |  | `call site` 2026-12-02 · `question_types` · `summary` |
| [viva-recall](https://kydlikebtc.github.io/awesome-jev/?lang=en#viva-recall) |  | `call site` 2026-12-22 · `question_types` · `summary` |
| [demo-video-javascript-jev-starter](https://kydlikebtc.github.io/awesome-jev/?lang=en#demo-video-javascript-jev-starter) |  | `call site` 2026-12-20 · `question_types` · `summary` |
| [vulnder](https://kydlikebtc.github.io/awesome-jev/?lang=en#vulnder) |  | `call site` 2026-12-27 · `question_types` · `summary` |
| [wagtail-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#wagtail-jev) |  | `call site` 2026-12-09 · `question_types` · `summary` |
| [wald-4b](https://kydlikebtc.github.io/awesome-jev/?lang=en#wald-4b) |  | `call site` 2026-11-10 · `summary` |
| [jev-dfs-document-search](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-dfs-document-search) |  | `call site` 2026-12-30 · `question_types` · `summary` |
| [warped-sys1-lab](https://kydlikebtc.github.io/awesome-jev/?lang=en#warped-sys1-lab) |  | `call site` 2026-11-16 · `question_types` · `summary` |
| [webjev](https://kydlikebtc.github.io/awesome-jev/?lang=en#webjev) |  | `call site` 2026-11-10 · `summary` |
| [jev-wingman-chyiiiiiiiiiiii](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-wingman-chyiiiiiiiiiiii) |  | `call site` 2026-12-27 · `question_types` · `summary` |
| [x-reply-judge-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#x-reply-judge-jev) |  | `call site` 2026-11-23 · `question_types` · `summary` |
| [x-filter](https://kydlikebtc.github.io/awesome-jev/?lang=en#x-filter) |  | `call site` 2026-12-25 · `question_types` · `summary` |
| [your-cto-jev](https://kydlikebtc.github.io/awesome-jev/?lang=en#your-cto-jev) |  | `call site` 2026-12-23 · `question_types` · `summary` |
| [your-signal](https://kydlikebtc.github.io/awesome-jev/?lang=en#your-signal) |  | `patterns` 2026-12-24 |
| [youtube-shorts-automation](https://kydlikebtc.github.io/awesome-jev/?lang=en#youtube-shorts-automation) |  | `call site` 2026-12-27 · `question_types` · `summary` |
| [jev-youtube-url-classification](https://kydlikebtc.github.io/awesome-jev/?lang=en#jev-youtube-url-classification) |  | `call site` 2026-12-26 · `question_types` · `summary` |
| [zh-decision-bench](https://kydlikebtc.github.io/awesome-jev/?lang=en#zh-decision-bench) |  | `call site` 2026-11-15 · `question_types` · `summary` |
| [zio-decisions](https://kydlikebtc.github.io/awesome-jev/?lang=en#zio-decisions) |  | `patterns` 2026-12-10 · `call site` 2026-12-10 · `question_types` · `summary` |
