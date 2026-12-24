<!--
  This file is generated from catalog.json. Edit the catalog, then run `python3 scripts/build_readme.py`.
-->

<a name="top"></a>
<a name="awesome-jev"></a>
<a name="-awesome-jev"></a>

<a href="https://kydlikebtc.github.io/awesome-jev/?lang=en">
<picture>
  <source media="(min-width: 768px) and (prefers-color-scheme: light)" srcset="docs/assets/readme-cover-en-light.svg">
  <source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="docs/assets/readme-cover-en-light-mobile.svg">
  <source media="(max-width: 767px)" srcset="docs/assets/readme-cover-en-dark-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme-cover-en-dark.svg">
  <img src="docs/assets/readme-cover-en-light.svg" alt="awesome-jev — Jev Launches: 1,661 products built on Jev by 1,459 makers, with 1,821 call-site citation records. Counts describe saved records, not current link availability or passed runtime and performance tests." width="100%">
</picture>
</a>

<p align="center">
<a href="https://kydlikebtc.github.io/awesome-jev/launches.html"><kbd>&nbsp;<b>▲&nbsp;Launch&nbsp;board&nbsp;↗</b>&nbsp;</kbd></a>
<a href="https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml"><kbd>&nbsp;🚀&nbsp;Launch&nbsp;a&nbsp;product&nbsp;</kbd></a>
<br>
<a href="https://kydlikebtc.github.io/awesome-jev/?lang=en"><kbd>&nbsp;Explore&nbsp;the&nbsp;catalogue&nbsp;↗&nbsp;</kbd></a>
<a href="https://kydlikebtc.github.io/awesome-jev/?collection=first-call&amp;lang=en"><kbd>&nbsp;First&nbsp;call&nbsp;</kbd></a>
<a href="https://kydlikebtc.github.io/awesome-jev/?collection=build&amp;lang=en"><kbd>&nbsp;Adapt&nbsp;a&nbsp;project&nbsp;</kbd></a>
<a href="https://kydlikebtc.github.io/awesome-jev/?collection=measured&amp;lang=en"><kbd>&nbsp;Independent&nbsp;reports&nbsp;</kbd></a>
<a href="README.zh-CN.md"><kbd>&nbsp;中文&nbsp;</kbd></a>
</p>

<p align="center"><sub>Counts describe saved link and evidence records, not current CI passes or runtime tests. <a href="#what-is-verified-and-what-is-not">About these counts</a></sub></p>

<details>
<summary><b>On this page · full reading map</b></summary>

[Patterns](docs/patterns.md) · [Compatibility](docs/compatibility.md) · [Vetting](docs/vetting.md)

- 01 [This week's launches](#this-weeks-launches)
- 02 [Launch your product](#launch-your-product)
- 03 [What this is](#what-this-is)
- 04 [What Jev returns](#what-jev-returns)
- 05 [Start here](#start-here)
- 06 [Coverage](#coverage)
- 07 [Measured, not claimed](#measured-not-claimed)
- 08 [By decision pattern](#by-decision-pattern)
- 09 [By resource kind](#by-resource-kind)
- 10 [Also in this repo](#also-in-this-repo)
- 11 [What is verified, and what is not](#what-is-verified-and-what-is-not)
- 12 [Machine-readable data](#machine-readable-data)
- 13 [Contributing and licence](#contributing-and-licence)

</details>

---

## This week's launches

No launch is on the board this week. A launch submitted by Thursday 23:59 UTC is filed on Friday and opens the next Monday: [launch a product](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml), yours or one you found, such as those rising below.

### ★ Rising: 2026-12-17 to 2026-12-24

<table>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/jev-interaction.html"><img src="https://github.com/native-bond-lab.png?size=96" width="48" height="48" alt="Jev-Interaction"></a></td>
<td>

**[Jev-Interaction](https://kydlikebtc.github.io/awesome-jev/products/jev-interaction.html)** — Full-duplex voice framework that writes turn-taking as questions for Jev: from the live transcript it asks whether the user has finished, what their words over the agent's line mean, which pace the call is in and whether to wait, yield, cut in or say "mm-hm"; any language model writes the words. <sub>(written by a model)</sub><br>
<sub>240 → 262 stars (+9%) · 🤖 a model read the call site, no person yet · [Launch it ↗](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml&product=jev-interaction&title=Launch%3A%20Jev-Interaction)</sub>

</td>
<td align="center" width="80"><b>★&nbsp;+22</b><br><sub>stars</sub></td>
</tr>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/jcode-memory-recall.html"><img src="https://github.com/1jehuang.png?size=96" width="48" height="48" alt="jcode: memory recall without embeddings"></a></td>
<td>

**[jcode: memory recall without embeddings](https://kydlikebtc.github.io/awesome-jev/products/jcode-memory-recall.html)** — Replaces the whole retrieval stack for memory recall — no embeddings, no BM25, no reranker — with one batched Noul per candidate memory.<br>
<sub>22,661 → 23,982 stars (+6%) · 👤 a person read the call site · [Launch it ↗](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml&product=jcode-memory-recall&title=Launch%3A%20jcode%3A%20memory%20recall%20without%20embeddings)</sub>

</td>
<td align="center" width="80"><b>★&nbsp;+1,321</b><br><sub>stars</sub></td>
</tr>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/rikkahub-sillytavern-android.html"><img src="https://github.com/MiaoWuNYA.png?size=96" width="48" height="48" alt="RikkaHub Plus · Lantern"></a></td>
<td>

**[RikkaHub Plus · Lantern](https://kydlikebtc.github.io/awesome-jev/products/rikkahub-sillytavern-android.html)** — Android chat client for SillyTavern-style character roleplay, a Kotlin fork of RikkaHub. Optional Jev decisioning asks a `noul` per stored memory (is it relevant to this conversation?) in place of embedding search, and gives the main model a `judge` tool for yes/no, choice and score questions. <sub>(written by a model)</sub><br>
<sub>297 → 312 stars (+5%) · 🤖 a model read the call site, no person yet · [Launch it ↗](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml&product=rikkahub-sillytavern-android&title=Launch%3A%20RikkaHub%20Plus%20%C2%B7%20Lantern)</sub>

</td>
<td align="center" width="80"><b>★&nbsp;+15</b><br><sub>stars</sub></td>
</tr>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/goutoujunshi-jev-chat.html"><img src="https://github.com/shengjidaguai-china.png?size=96" width="48" height="48" alt="狗头军师 Jev Chat"></a></td>
<td>

**[狗头军师 Jev Chat](https://kydlikebtc.github.io/awesome-jev/products/goutoujunshi-jev-chat.html)** — Chat-reply assistant (desktop overlay, Android floating assistant, iOS keyboard) built on Jev Android. From the visible chat or a screenshot it asks Jev the literal question, the other person's intent, a danger level, whether to reply now and the best action, then has Jev pick among drafted replies. <sub>(written by a model)</sub><br>
<sub>777 → 810 stars (+4%) · 🤖 a model read the call site, no person yet · [Launch it ↗](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml&product=goutoujunshi-jev-chat&title=Launch%3A%20%E7%8B%97%E5%A4%B4%E5%86%9B%E5%B8%88%20Jev%20Chat)</sub>

</td>
<td align="center" width="80"><b>★&nbsp;+33</b><br><sub>stars</sub></td>
</tr>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/kody.html"><img src="https://github.com/kody-hq.png?size=96" width="48" height="48" alt="kody"></a></td>
<td>

**[kody](https://kydlikebtc.github.io/awesome-jev/products/kody.html)** — Cloud home for an AI agent's memory, keys, code and automations, served over MCP from Cloudflare Workers. On paid plans, when hybrid search returns an unclear pool, Jev scores each candidate on a four-level relevance rubric and weak ones are dropped; failure or low confidence keeps the hybrid order. <sub>(written by a model)</sub><br>
<sub>1,079 → 1,116 stars (+3%) · 👤 a person read the call site · [Launch it ↗](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml&product=kody&title=Launch%3A%20kody)</sub>

</td>
<td align="center" width="80"><b>★&nbsp;+37</b><br><sub>stars</sub></td>
</tr>
</table>

<sub>The 10 products whose GitHub stars grew fastest between the two dates above (every product's stars are read each day, and the newest reading is compared with the one closest to a week before it), at least 10 stars gained, by the gain as a share of the stars before; the first 5 here. Stars are GitHub's count, a popularity signal, not a verdict, and nothing is awarded for rising. [All 10 on the board](https://kydlikebtc.github.io/awesome-jev/launches.html).</sub>

### New in the catalogue: 2026-W52

<table>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/agentmailguard.html"><img src="https://github.com/ivanrvpereira.png?size=96" width="48" height="48" alt="agentmailguard"></a></td>
<td>

**[agentmailguard](https://kydlikebtc.github.io/awesome-jev/products/agentmailguard.html)** — Daemon between an AI agent and Microsoft 365 or Gmail mail and calendars: Jev screens every message for prompt injection and account-security mail with yes/no questions before the agent sees it, can pick a folder with a choice question, and a policy runs, holds or refuses each write. <sub>(written by a model)</sub><br>
<sub>🤖 a model read the call site, no person yet · [Launch it ↗](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml&product=agentmailguard&title=Launch%3A%20agentmailguard)</sub>

</td>
<td align="center" width="80"><b>12-23</b><br><sub>added</sub></td>
</tr>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/antigravity-jev-skills.html"><img src="https://github.com/ajackti.png?size=96" width="48" height="48" alt="Antigravity + Jev Skills"></a></td>
<td>

**[Antigravity + Jev Skills](https://kydlikebtc.github.io/awesome-jev/products/antigravity-jev-skills.html)** — Agent skills where external Antigravity workers implement and fix code, Jev triages the evidence with typed questions, and independent reviewers plus a read-only Codex review check the result. Includes runners for bounded engineering tasks and for quant and risk review. <sub>(written by a model)</sub><br>
<sub>🤖 a model read the call site, no person yet · [Launch it ↗](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml&product=antigravity-jev-skills&title=Launch%3A%20Antigravity%20%2B%20Jev%20Skills)</sub>

</td>
<td align="center" width="80"><b>12-21</b><br><sub>added</sub></td>
</tr>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/baton.html"><img src="https://github.com/Gane2506.png?size=96" width="48" height="48" alt="Baton"></a></td>
<td>

**[Baton](https://kydlikebtc.github.io/awesome-jev/products/baton.html)** — Agent orchestrator that takes an idea to reviewed, tested code with Claude Code and Codex CLI agents: Jev answers each decision point in the workflow with a choice question whose options are exactly the allowed answers, and a rules dispatcher takes over when Jev fails or is unsure. <sub>(written by a model)</sub><br>
<sub>🤖 a model read the call site, no person yet · [Launch it ↗](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml&product=baton&title=Launch%3A%20Baton)</sub>

</td>
<td align="center" width="80"><b>12-22</b><br><sub>added</sub></td>
</tr>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/cap-decisions.html"><img src="https://github.com/hendrik77.png?size=96" width="48" height="48" alt="cap-decisions"></a></td>
<td>

**[cap-decisions](https://kydlikebtc.github.io/awesome-jev/products/cap-decisions.html)** — Plugin that adds an internal decision service to SAP CAP Node.js applications: it evaluates choice, score and yes/no questions against one text or JSON state through any endpoint that speaks Jev's protocol, with TypeSafe's Jev as a preset. <sub>(written by a model)</sub><br>
<sub>🤖 a model read the call site, no person yet · [Launch it ↗](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml&product=cap-decisions&title=Launch%3A%20cap-decisions)</sub>

</td>
<td align="center" width="80"><b>12-23</b><br><sub>added</sub></td>
</tr>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/claude-jev-advisor.html"><img src="https://github.com/delt96.png?size=96" width="48" height="48" alt="claude-jev-advisor"></a></td>
<td>

**[claude-jev-advisor](https://kydlikebtc.github.io/awesome-jev/products/claude-jev-advisor.html)** — Claude Code hooks that ask Jev yes/no questions: one suggests /compact or /clear at the end of a turn when the conversation is large and the work has reached a stopping point, the other asks before a command deletes real files that cannot be restored. <sub>(written by a model)</sub><br>
<sub>🤖 a model read the call site, no person yet · [Launch it ↗](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml&product=claude-jev-advisor&title=Launch%3A%20claude-jev-advisor)</sub>

</td>
<td align="center" width="80"><b>12-23</b><br><sub>added</sub></td>
</tr>
</table>

<sub>38 products entered the catalogue in 2026-W52 so far; the first 5 here, those whose call site a person read first, then a model, then by star band and title. An order, not a ranking, and each can launch. [All of them on the board](https://kydlikebtc.github.io/awesome-jev/launches.html).</sub>

### 🏆 Last week: 2026-W51

<table>
<tr>
<td align="center" width="56"><a href="https://kydlikebtc.github.io/awesome-jev/products/jev-resilience.html"><img src="https://github.com/Vicente-MD.png?size=96" width="48" height="48" alt="jev-resilience"></a></td>
<td>

**[jev-resilience](https://kydlikebtc.github.io/awesome-jev/products/jev-resilience.html)** — Detect silent HTTP 200 failures in Spring WebFlux with decision models.<br>
<sub>▲ 0 votes, 0.0 counted · launched by its maker [Vicente-MD](https://github.com/Vicente-MD) · 🤖 a model read the call site, no person yet</sub>

</td>
<td align="center" width="80"><b>▲&nbsp;0.0</b><br><sub>votes</sub></td>
</tr>
</table>

Every launch of 2026-W51, with the votes discounted and why: [the week's page](https://kydlikebtc.github.io/awesome-jev/weeks/2026-W51.html) · [results feed](https://kydlikebtc.github.io/awesome-jev/launches.xml)

Products built on Jev, launched by their makers once a week, or hunted by anyone who found one. People vote with a thumbs-up on each launch's post in [Discussions](https://github.com/kydlikebtc/awesome-jev/discussions/categories/launches); the week closes on Sunday 23:59 UTC with a rank. Votes say how many people cared; the evidence beside each launch says who read the code that calls Jev. The two are never added together, and a rank is not this catalogue's recommendation. [The board](https://kydlikebtc.github.io/awesome-jev/launches.html) has every week, a page per product and per maker, and the rising list.

## Launch your product

Anything built on Jev with public code can launch: a project, plugin, SDK or integration whose row is in the catalogue ([add the row](https://github.com/kydlikebtc/awesome-jev/issues/new?template=new-entry.yml) first if it is not). Makers launch their own; anyone can hunt one they found. Nobody waits for a maintainer: every case has a rule, and the check on your issue says what it settled.

<picture>
  <source media="(min-width: 768px) and (prefers-color-scheme: light)" srcset="docs/assets/launch-week-en-light.svg">
  <source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="docs/assets/launch-week-en-light-mobile.svg">
  <source media="(max-width: 767px)" srcset="docs/assets/launch-week-en-dark-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/launch-week-en-dark.svg">
  <img src="docs/assets/launch-week-en-light.svg" alt="How a launch week runs: launch by Thursday 23:59 UTC, filed on Friday, vote from Monday to Sunday, results the next Monday. Now: TAKING LAUNCHES FOR NEXT WEEK." width="100%">
</picture>

| Step | When | What happens |
| --- | --- | --- |
| **🚀 Launch** | by Thursday 23:59 UTC | Open the [launch form](https://github.com/kydlikebtc/awesome-jev/issues/new?template=launch.yml), or *Launch it* on the product's page, which fills it in. A check answers the issue at once: ready for next week, or what to change. |
| **▲ Vote** | Monday to Sunday | The week opens on Monday with a post per launch in [Discussions](https://github.com/kydlikebtc/awesome-jev/discussions/categories/launches). A vote is a thumbs-up on the post: one per account, a maker's own count for nothing, and an account under 30 days old counts half. |
| **🏆 Results** | the next Monday | The votes are counted, the week is ranked, the top three get their place on their badge, and each launch's issue hears its result. A product can launch again after 60 days. |

Every product has a badge that keeps itself up to date: *listed*, then *launching*, then *vote this week*, then its place in a top three. One line in your README, never changed again:

[![awesome-jev](https://kydlikebtc.github.io/awesome-jev/badges/jev-interaction.svg)](https://kydlikebtc.github.io/awesome-jev/products/jev-interaction.html) <sub>← as it reads today for `jev-interaction`</sub>

```markdown
[![awesome-jev](https://kydlikebtc.github.io/awesome-jev/badges/your-slug.svg)](https://kydlikebtc.github.io/awesome-jev/products/your-slug.html)
```

The rules in full: [how votes count](docs/launches.md#how-votes-count-rules-v2) · [the board](https://kydlikebtc.github.io/awesome-jev/launches.html) · [each week's results as a feed](https://kydlikebtc.github.io/awesome-jev/launches.xml) · [JSON for agents](https://kydlikebtc.github.io/awesome-jev/api/v1/launches.json) and the MCP server's `launch_board` and `top_launches` tools · [run the same board in your own repository](docs/launch-engine.md).

## What this is

- **Jev** is a decision model from TypeSafe AI. It does not write text — you hand it state plus typed questions and it returns typed answers with calibrated confidence, fast and cheap enough to sit in an agent's inner loop.
- **This repo** is a launch board over a catalogue. The board above: products built on Jev, launched by their makers once a week and voted on. Under it, the Jev Decision Atlas: every public example of using Jev this index can find, organised by the *decision* being made, which outlives any one resource. A launch needs its row; a row never needs a launch.
- **How to assess it:** every row names its source, and call-site citations, primitive claims and caveats are recorded where available. On the board the same record sits beside the votes, so you can see what was read before you trust a rank.

> [!NOTE]
> Not the product, not an SDK, not affiliated with TypeSafe AI, and not a recommendation. Inclusion is a source record and a rank is a count of votes; neither is a runtime or performance endorsement. See [what is verified](#what-is-verified-and-what-is-not).

## What Jev returns

Three core primitives: Choice, Score and Noul. The patterns below use these; Noul returns a probability without a separate confidence field. Jev 1.14 also adds experimental [Box](https://docs.typesafe.ai/primitives/box): one bounding box and confidence per question, with no 'not found' answer. Box requires an image and the images opt-in described below.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/primitives-en-dark.svg">
  <img src="docs/assets/primitives-en-light.svg" alt="Three panels describing the choice, score and noul primitives and what each returns" width="660">
</picture>

Under each primitive, two counts that are never added together: rows whose `question_types` records a person reading the code call it, and rows where only a text signal shows it — the weekly refresh found its request or answer shape in the one file the row cites (`primitives_seen`), which does not show that the code calls it. See [what is verified](#what-is-verified-and-what-is-not).

Input is text or structured JSON by default. On the native API, Jev 1.13, 1.14 and 1.16 also accept experimental [PNG/JPEG images](https://docs.typesafe.ai/images) with `TypeSafe-Danger-Zone-Images: true`; audio and video are unsupported. Default context is **64k** tokens per request, **32k** for the state plus the longest question. The experimental `TypeSafe-Danger-Zone-Long-Context: true` header raises both limits to **262k**, with lower speed and accuracy ([models](https://docs.typesafe.ai/models)). Output tokens are free. As checked on 2026-12-17, native `jev-latest` points to `jev-1.14.0` and `jev-preview` to `jev-1.16.0`, launched on 2026-12-16 as the first long-term-support (LTSafe) version; all three pinned IDs (`jev-1.16.0`, `jev-1.14.0`, `jev-1.13.0`) are accepted. There are no published weights, so it cannot be run locally. Full cross-platform differences: [`docs/compatibility.md`](docs/compatibility.md).

Which primitive fits a decision? The figure below arranges TypeSafe's own guidance as a decision list: read down and stop at the first yes. The order and the wording are this repository's; every step cites the page it follows, listed under the figure. It is the vendor's design guidance with its sources, not a recommendation of any row here.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/primitive-picker-en-dark.svg">
  <img src="docs/assets/primitive-picker-en-light.svg" alt="Which primitive? A decision list drawn from TypeSafe's documentation. Each yes ends at, in order: a generative model, not Jev; code, not Jev; one question per thing; one noul per item; score; noul; choice. If every answer is no: not yet one snap judgment." width="720">
</picture>

Beside each primitive, the rows filed under the pattern named there, counted as the figure above counts them: read by a person, or text signal only. The steps live in [`picker.json`](picker.json), which the site's primitives view reads too. Sources, numbered as in the figure: [1] [docs.typesafe.ai/model-jaggedness/jev-1.13#generation](https://docs.typesafe.ai/model-jaggedness/jev-1.13#generation) · [2] [docs.typesafe.ai/concepts/how-to-build-with-system-one#use-code-when-you-can](https://docs.typesafe.ai/concepts/how-to-build-with-system-one#use-code-when-you-can) · [3] [docs.typesafe.ai/primitives#split-a-complex-judgment-into-several-questions](https://docs.typesafe.ai/primitives#split-a-complex-judgment-into-several-questions) · [4] [docs.typesafe.ai/primitives/noul#good-practice-ask-more-than-one-question-per-call](https://docs.typesafe.ai/primitives/noul#good-practice-ask-more-than-one-question-per-call) · [5] [docs.typesafe.ai/model-jaggedness/jev-1.13#common-sense-structural-invariants](https://docs.typesafe.ai/model-jaggedness/jev-1.13#common-sense-structural-invariants) · [6] [docs.typesafe.ai/primitives#choose-a-question-type](https://docs.typesafe.ai/primitives#choose-a-question-type) · [7] [docs.typesafe.ai/primitives/score#writing-good-levels](https://docs.typesafe.ai/primitives/score#writing-good-levels) · [8] [docs.typesafe.ai/primitives/noul#writing-a-noul-question](https://docs.typesafe.ai/primitives/noul#writing-a-noul-question) · [9] [docs.typesafe.ai/primitives#ask-for-one-snap-judgment-per-question](https://docs.typesafe.ai/primitives#ask-for-one-snap-judgment-per-question).

## Start here

Six things in reading order. Hand-picked, because "most starred" is not the same as "read this first".

1. **[Quickstart](https://docs.typesafe.ai/introduction/quickstart)**

   The canonical first call: one support ticket, one Choice, one Score and one Noul in a single request, in Python, JS and cURL.

2. **[Jev 1.13 known limitations](https://docs.typesafe.ai/model-jaggedness/jev-1.13)**

   This page is explicitly scoped to Jev 1.13; it does not establish which limitations remain in Jev 1.14. It explains why a Choice over options and one Noul per option answer different questions.

3. **[Example: three primitives in one request](https://github.com/kydlikebtc/awesome-jev/blob/main/examples/01-three-primitives/main.py)**

   Written from the official API reference and checked field by field against it, but not executed against the live API.

4. **[fast-jev-compaction](https://github.com/tamaratran/fast-jev-compaction)**

   Exactly two nouls per tool call: does knowing this call happened still matter, and is the full output still needed verbatim. Despite the word "scored" in its own description, no score primitive is used.

5. **[ai-cookbook: Jev track](https://github.com/daveebbelaar/ai-cookbook)**

   The best structured tutorial found. It states plainly that typed output does not guarantee a correct decision, lists the documented weaknesses, and qualifies its own cost illustration rather than selling it.

6. **[Hermes Agent: Jev compaction evaluation](https://github.com/NousResearch/hermes-agent)**

   The single most credible row in this catalog. Recall came out below their existing summariser, and at a matched context budget it tied plain recency ordering. Cost was genuinely far lower. Publishing a negative result on a hyped model is rare.

## Coverage

Every decision pattern, sized by how many entries this catalogue contains. Use the pattern index below the chart to jump to a section. A zero is a research gap, not a rendering bug.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/coverage-en-dark.svg">
  <img src="docs/assets/coverage-en-light.svg" alt="Horizontal bar chart of how many catalog examples exist for each of the eighteen decision patterns" width="100%">
</picture>

All 18 patterns have at least one catalogue entry. Coverage does not imply runtime testing or equal maturity. See [`docs/status.md`](docs/status.md).

<a name="pattern-index"></a>

**Pattern index · jump to the examples**

| Decision pattern | Decision pattern |
| :--- | :--- |
| [Tool selection](#tool-selection) · **373** | [Intent routing](#intent-routing) · **88** |
| [Context compaction](#context-compaction) · **79** | [Safety gating](#safety-gating) · **261** |
| [Output validation](#output-validation) · **248** | [Retry control](#retry-control) · **16** |
| [Human escalation](#human-escalation) · **148** | [Model routing](#model-routing) · **160** |
| [Speculative fan-out](#speculative-fan-out) · **67** | [Search & ranking](#search--ranking) · **153** |
| [Structured extraction](#structured-extraction) · **55** | [Classification](#classification) · **356** |
| [ML feature extraction](#ml-feature-extraction) · **11** | [Document triage](#document-triage) · **32** |
| [Support triage](#support-triage) · **35** | [Content scoring](#content-scoring) · **265** |
| [Recommendation](#recommendation) · **12** | [Overview](#overview) · **607** |

## Measured, not claimed

Independent measurement reports in the catalogue, including **negative results** that help explain where an approach fails. These are the original authors' measurements; this repository has not independently reproduced them. Check each report's dataset, method and model version before comparing results.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](docs/benchmarks.md) sets every benchmark's measurement side by side.

### Negative results first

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

### Other independent reports

- **[An early-access test of TypeSafe's Jev: calibrated judgments for half a cent](https://lindfors.no/blog/a-first-look-at-typesafes-jev/)**<br>
  The best independent test found: 24 Norwegian documents on one pinned model version, opening with a case the model got wrong while correctly reporting low confidence.<br>
  <sub>`Benchmark` · Lindfors</sub>

  > Methodology is stated cleanly and scoped honestly as a single-day snapshot. Leading with a failure case is what makes it a real calibration test rather than a testimonial.

- **[Testing TypeSafe Jev, Mistral and Gemini for local event validation](https://nearhere.events/blog/typesafe-jev-mistral-gemini-event-validation)**<br>
  The only three-way head-to-head found, with each model's prompt tuned separately and the scope limited to one task rather than a general ranking.<br>
  <sub>`Benchmark` · Near Here</sub>

  > Self-limits correctly: a use-case study, not a model leaderboard. That restraint is rarer than the numbers.

- **[deep-searcher](https://github.com/zilliztech/deep-searcher)**<br>
  Deep-research tool that searches private data in a vector database such as Milvus and reasons over it with an LLM. Its evaluation compares the LLM's own decision to stop searching with a Jev noul on whether the gathered context is enough to answer, over 100 questions. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★1k+ · zilliztech · `Py` · [call site](https://github.com/zilliztech/deep-searcher/blob/HEAD/evaluation/jev_stopping/run_full100.py), read 2026-09-22</sub>

  > Calls Jev only in an evaluation: on 100 2WikiMultiHopQA queries a Jev Noul replaces the LLM's own decision to stop searching, and evaluation/jev_stopping/README.md publishes the comparison (recall, rounds, latency, cost). Kind changed from alternative to benchmark on 2026-11-05 by an AI assistant; a maintainer has not yet read the report.

- **[Convex Coding Evals](https://github.com/convex/convex-evals)**<br>
  Convex's coding benchmark adds a decision-model track: 108 multiple-choice questions on Convex knowledge, four options each, covering 90 of its 112 coding evals. Jev answers each as one `choice` through OpenRouter's decisions endpoint; language models answer them through chat completions. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★100+ · convex · `TS` · `choice` · [call site](https://github.com/convex/convex-evals/blob/HEAD/runner/decisions/providers.ts), read by a model 2026-10-29</sub>

  > The decision track has its own score and leaderboard, and the README says a correct choice does not show a model can write working Convex code. Hosted runs pin typesafe/jev-1.13 and use three option orderings. Row drafted from the discovery queue (issue #14) by an AI assistant that read the README and the cited file on 2026-10-29; a maintainer has not yet read the call site.

**10 of 129** shown: the negative results first, then the picks of the curated [independent reports](https://kydlikebtc.github.io/awesome-jev/?collection=measured&lang=en) path, in its order, then the first of the others in list order · [all 129 on one page, with every note →](docs/measured.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?indep=1&lang=en)

## By decision pattern

The primary index. Each heading is a decision an agent has to make; the rows are examples of making it. Caveats appear as short tags — the full note for each row is in [`catalog.json`](catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/).

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

### Tool selection

_Which tool or action the agent should call next._

- **[Cookbook: Function calling](https://docs.typesafe.ai/cookbooks/function_calling)** ⭐<br>
  Maps natural-language trading requests onto ordinary typed functions by turning function names and closed-set arguments into confidence-aware questions.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Skill suggestion](https://docs.typesafe.ai/cookbooks/skill_suggestion)** ⭐<br>
  Picks at most one skill out of 182 for an agent turn: one request ranks every skill and asks whether the turn needs one at all, a second reads the top three.<br>
  <sub>`Official docs` · `Py` · `choice` · `noul`</sub>

- **[Demo: Smart home assistant](https://docs.typesafe.ai/demos/smart-home)** ⭐<br>
  Runnable demo code for a smart home assistant that evaluates user requests with typed decisions.<br>
  <sub>`Official docs` · `Py`</sub>

<details>
<summary>7 more examples</summary>

- **[agent-desktop](https://github.com/vercel-labs/agent-desktop)**<br>
  Desktop automation that reads the system accessibility tree and decides which button, menu or field to act on next.<br>
  <sub>`Project` · ★10k+ · `Rs` · `choice` · `noul`</sub>

- **[ai-hedge-fund](https://github.com/virattt/ai-hedge-fund)**<br>
  Educational paper-trading and backtesting app whose investor-persona agents turn a financial snapshot into a bullish, bearish or neutral signal. With TypeSafe as provider, one Jev request per agent asks a choice of direction and a five-level score of each case's strength, mapped to the agents' JSON. <sub>(written by a model)</sub><br>
  <sub>`Integration` · ★10k+ · virattt · `Py` · [call site](https://github.com/virattt/ai-hedge-fund/blob/HEAD/hedge_fund/llm/client.py), read 2026-09-24</sub>

- **[claude-code-templates: three Jev plugins](https://github.com/davila7/claude-code-templates)**<br>
  Three independently installable Claude Code plugins — guardrails, model router and skill suggestion — each with its own hooks and tests.<br>
  <sub>`Plugin` · ★10k+ · `Py` · `TS` · `choice` · `score` · `noul` · [call site](https://github.com/davila7/claude-code-templates/blob/HEAD/scripts/jev-spike.mjs), read 2026-09-22</sub>

- **[Composio TypeSafe provider](https://github.com/ComposioHQ/composio/tree/next/python/providers/typesafe)**<br>
  Compiles a tool catalogue into questions and reconstructs tool calls from the answers, with typed errors for abstention and confirmation-required cases.<br>
  <sub>`Project` · ★10k+ · `Py` · `choice` · [call site](https://github.com/ComposioHQ/composio/blob/HEAD/python/providers/typesafe/composio_typesafe/provider.py), read 2026-09-22</sub>

- **[Cua driver: jev-use example](https://github.com/trycua/cua/tree/main/libs/cua-driver/examples/jev-use)**<br>
  Computer-use action selection in Python and TypeScript: Jev picks the next browser action from an immutable candidate set, with reobserve and abstain as reserved options.<br>
  <sub>`Project` · ★10k+ · `Py` · `TS` · `choice` · [call site](https://github.com/trycua/cua/blob/HEAD/libs/cua-driver/examples/jev-use/python/jev_adapter.py), read 2026-09-22</sub>

- **[FastMCP jev_search transform](https://github.com/PrefectHQ/fastmcp/blob/main/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py)**<br>
  Two-stage MCP tool search: a wide Choice coarse-ranks the whole catalogue, then a shortlist gets full descriptions plus one Noul each to decide whether it does the job at all.<br>
  <sub>`Project` · ★10k+ · `Py` · `choice` · `noul` · [call site](https://github.com/PrefectHQ/fastmcp/blob/HEAD/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py), read 2026-09-22</sub>

- **[jev-ultrafast](https://github.com/browser-use/jev-ultrafast)**<br>
  A high-speed browser agent from Browser Use: Jev decides the operation and which element to act on, and a small LLM is called only when text must be typed.<br>
  <sub>`Project` · ★10k+ · Browser Use · `Py` · `choice` · [call site](https://github.com/browser-use/jev-ultrafast/blob/HEAD/jev_ultrafast/model.py), read 2026-09-22</sub>

  **Caveats:** `vendor numbers`

</details>

**10 of 373** shown · [all 373 on one page →](docs/by-pattern/tool-selection.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=tool-selection&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Intent routing

_Classify what the user wants and send the request down the right branch._

- **[TypeSafe AI n8n node](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai)** ⭐<br>
  TypeSafe's own n8n community node. Evaluate asks Jev typed questions about each item and adds the answers; Route sends each item to an output by one answer, with a fallback output for low-confidence choices and an uncertain one between two noul thresholds. AI Agents can use it as a tool. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★10+ · typesafe-ai · `TS` · `choice` · `noul` · `score` · [call site](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai/blob/HEAD/nodes/TypeSafeAi/api.ts), read by a model 2026-11-04</sub>

- **[Demo: Smart home assistant](https://docs.typesafe.ai/demos/smart-home)** ⭐<br>
  Runnable demo code for a smart home assistant that evaluates user requests with typed decisions.<br>
  <sub>`Official docs` · `Py`</sub>

- **[Pattern: Confidence-gated routing](https://docs.typesafe.ai/patterns/confidence-routing)** ⭐<br>
  Treat confidence as a second axis: the answer tells you what, the confidence tells you whether to act on it.<br>
  <sub>`Official docs` · `Py`</sub>

<details>
<summary>7 more examples</summary>

- **[Pattern: Intent routing](https://docs.typesafe.ai/patterns/intent-routing)** ⭐<br>
  Classify an incoming request and route it to the cheapest adequate handler: deterministic code, a specialist LLM, or a person.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[AutoGPT TypeSafe blocks](https://github.com/Significant-Gravitas/AutoGPT/tree/master/autogpt_platform/backend/backend/blocks/typesafe)**<br>
  Seven production blocks — choice, score, yes/no, ask-many, route, pick-best, filter — with a UTF-8 byte budget, verbatim wire capture and eleven test files.<br>
  <sub>`Project` · ★100k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/Significant-Gravitas/AutoGPT/blob/HEAD/autogpt_platform/backend/backend/blocks/typesafe/_client.py), read 2026-09-22</sub>

- **[Airflow LLMBranchOperator with Jev](https://airflow.apache.org/docs/apache-airflow-providers-common-ai/stable/index.html)**<br>
  Turns downstream task ids into a choice option set, with a minimum-confidence gate that routes uncertain runs to a human.<br>
  <sub>`Integration` · ★10k+ · `Py` · `choice`</sub>

- **[Inbox Zero: seven email decisions](https://github.com/elie222/inbox-zero)**<br>
  Seven distinct email decisions, each with its own separately chosen threshold, falling back to the normal LLM on any error.<br>
  <sub>`Project` · ★10k+ · `TS` · `choice` · `noul` · [call site](https://github.com/elie222/inbox-zero/blob/HEAD/apps/web/utils/decision-model/decision-model.ts), read by a model 2026-11-05</sub>

- **[ai-cookbook: Jev track](https://github.com/daveebbelaar/ai-cookbook)**<br>
  A graded course from a first call through each primitive, state shapes and criteria, to ticket triage and a multi-step workflow, mirroring all four official patterns.<br>
  <sub>`Tutorial` · ★1k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/daveebbelaar/ai-cookbook/blob/HEAD/models/jev/06-criteria.py), read 2026-09-22</sub>

- **[Harness](https://github.com/autonomous-ai/openharness)**<br>
  Command center that runs coding agents such as Claude Code and Codex side by side across machines. Its ⌘B router asks Jev 1.13 through OpenRouter's Decisions API, in one request of Choice questions, which session, project and agent a new task goes to. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · autonomous-ai · `TS` · `choice` · [call site](https://github.com/autonomous-ai/openharness/blob/HEAD/cli/src/lib/jev/jevClient.ts), read by a model 2026-11-05</sub>

- **[jev-chat-jarvis](https://github.com/jev-chat/jev-chat-jarvis)**<br>
  An Android reply co-pilot that judges intent, timing and risk from on-screen text, while separate models handle OCR and drafting.<br>
  <sub>`Project` · ★1k+ · `Java` · `choice` · `score` · `noul` · [call site](https://github.com/jev-chat/jev-chat-jarvis/blob/HEAD/cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt), read 2026-09-22</sub>

</details>

**10 of 88** shown · [all 88 on one page →](docs/by-pattern/intent-routing.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=intent-routing&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Context compaction

_Decide which tool calls and results still matter so stale context can be dropped._

- **[Hermes Agent: Jev compaction evaluation](https://github.com/NousResearch/hermes-agent)**<br>
  Ported the Jev compaction approach, measured it against their shipping summariser, and published the conclusion not to adopt it.<br>
  <sub>`Benchmark` · ★100k+ · `Py` · `noul` · [call site](https://github.com/NousResearch/hermes-agent/blob/HEAD/evals/compaction/jev_arm.py), read 2026-09-22 · author's conclusion: unfavourable (author-stated, not reproduced here)</sub>

- **[jcode: memory recall without embeddings](https://github.com/1jehuang/jcode)**<br>
  Replaces the whole retrieval stack for memory recall — no embeddings, no BM25, no reranker — with one batched Noul per candidate memory.<br>
  <sub>`Project` · ★10k+ · `Rs` · `noul` · [call site](https://github.com/1jehuang/jcode/blob/HEAD/crates/jcode-base/src/jev.rs), read 2026-09-22</sub>

- **[fast-jev-compaction](https://github.com/tamaratran/fast-jev-compaction)**<br>
  A Claude Code plugin that replaces the compaction summary with per-item decisions: stale tool calls are dropped or truncated, everything kept stays verbatim.<br>
  <sub>`Plugin` · ★1k+ · tamaratran · `TS` · `noul` · [call site](https://github.com/tamaratran/fast-jev-compaction/blob/HEAD/src/request.ts), read 2026-09-22</sub>

<details>
<summary>7 more examples</summary>

- **[hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills)**<br>
  Nine agent skills plus a CLI covering model routing, memory filtering, turn retention, one-of-many skill selection and next-action choice.<br>
  <sub>`Plugin` · ★1k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py), read 2026-09-22</sub>

  **Caveats:** `measured, not adopted`

- **[jevgrep (dzhng)](https://github.com/dzhng/jevgrep)**<br>
  CLI and agent skill that finds code by asking what it does: `jg "How are telemetry events recorded?" ./repo` has Jev judge relevance across folders, files and declarations and returns files and verbatim excerpts. The author reports the same 8 of 10 SWE-bench tasks solved at ~30% lower cost. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · dzhng · `TS` · `noul` · [call site](https://github.com/dzhng/jevgrep/blob/HEAD/packages/core/test-node/provider-protocol.mjs), read by a model 2026-10-24</sub>

  **Caveats:** `vendor numbers`

- **[compact-adviser](https://github.com/kunchenguid/compact-adviser)**<br>
  Plugin answering one question, should I /compact now: one Jev request asks two choices (is the latest unit of work finished; hands-on or coordination), combined in code into a score whose floor relaxes from 0.90 to 0.50 as the context fills. It hints, or compacts on Pi and Claude Code if you opt in. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · kunchenguid · `TS` · [call site](https://github.com/kunchenguid/compact-adviser/blob/HEAD/packages/claude-mod/lib/judge.ts), read 2026-09-22</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)**<br>
  DeepSeek Harness plugin with twelve opt-in features using Jev as the judgment model: skill selection and glob-result ranking (one `noul` per candidate), completion and goal checks, drift reminders, interjection routing, tool-output and test-log filtering, and approval of single workspace operations. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★100+ · luobosibing2 · `TS` · `noul` · [call site](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts), read by a model 2026-10-28</sub>

- **[jev-pruner](https://github.com/tamaratran/jev-pruner)**<br>
  Trims long shell output before the model sees it, asking one Noul per chunk.<br>
  <sub>`Plugin` · ★100+ · tamaratran · `TS` · `noul` · [call site](https://github.com/tamaratran/jev-pruner/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[mu](https://github.com/qybaihe/mu)**<br>
  Coding agent and desktop app built on pi that asks Jev at 40 decision points which tool-output chunks enter the context, which stale tool results to drop, whether a rule-flagged command was asked for and whether fetched pages or MCP output carry injected instructions.<br>
  <sub>`Project` · ★100+ · qybaihe · `TS` · `choice` · `noul` · `score` · [call site](https://github.com/qybaihe/mu/blob/HEAD/packages/kyrn-judge/src/providers/typesafe.ts)</sub>

  **Caveats:** `self-submitted`

- **[Quicksilver](https://github.com/UditAkhourii/quicksilver)**<br>
  Claude Code skill that hands relevance calls to Jev: one noul per file, log line or ticket ('which of these files handle auth?'), asked in parallel and sorted by probability, so Claude gets a shortlist with confidences instead of reading everything. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★100+ · uditakhourii · `JS` · `noul` · [call site](https://github.com/UditAkhourii/quicksilver/blob/HEAD/skills/quicksilver/scripts/qs.mjs), read by a model 2026-10-24</sub>

</details>

**10 of 79** shown · [all 79 on one page →](docs/by-pattern/context-compaction.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=context-compaction&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Safety gating

_Decide whether an action is safe to run. Defence in depth, never a security boundary._

- **[Cookbook: Classifying RAG passages](https://docs.typesafe.ai/cookbooks/classifying_rag_passages)** ⭐<br>
  Scores each retrieved passage, then decides in code which reach the answering model — keeping contradictory ones flagged and dropping ones carrying prompt injection.<br>
  <sub>`Official docs` · `Py`</sub>

- **[Cookbook: Guardrails for LLMs](https://docs.typesafe.ai/cookbooks/llm_guardrails)** ⭐<br>
  Screens every message in and out of an LLM app in one request, naming hazards and scoring how much harm complying would do.<br>
  <sub>`Official docs` · `Py` · `noul` · `score`</sub>

- **[@langchain/typesafe](https://github.com/langchain-ai/langchainjs)**<br>
  The JavaScript counterpart of the LangChain integration, with the same classifier and middleware shapes.<br>
  <sub>`Integration` · ★10k+ · `TS` · `choice` · `score` · `noul` · [call site](https://github.com/langchain-ai/langchainjs/blob/HEAD/libs/providers/langchain-typesafe/src/classifier.ts), read by a model 2026-11-19</sub>

<details>
<summary>7 more examples</summary>

- **[claude-code-templates: three Jev plugins](https://github.com/davila7/claude-code-templates)**<br>
  Three independently installable Claude Code plugins — guardrails, model router and skill suggestion — each with its own hooks and tests.<br>
  <sub>`Plugin` · ★10k+ · `Py` · `TS` · `choice` · `score` · `noul` · [call site](https://github.com/davila7/claude-code-templates/blob/HEAD/scripts/jev-spike.mjs), read 2026-09-22</sub>

- **[sub2api: Jev as a moderation endpoint](https://github.com/Wei-Shaw/sub2api)**<br>
  Drops in as a moderation API by asking many parallel Noul questions in one request, one per hazard category, with an anti-injection prefix on every instruction.<br>
  <sub>`Project` · ★10k+ · `Go` · `noul` · [call site](https://github.com/Wei-Shaw/sub2api/blob/HEAD/backend/internal/pkg/typesafe/client.go), read 2026-09-22</sub>

- **[agentgateway: Jev and OpenAI guardrail](https://github.com/agentgateway/agentgateway)**<br>
  Three yes-or-no questions (jailbreak, harmful content, secret disclosure) on each request and each response, rejected with HTTP 403 at a probability of 0.5 or more and blocked on any evaluation error; the gateway sends half the evaluations to Jev as Nouls and half to OpenAI. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · `Rs` · `noul` · [call site](https://github.com/agentgateway/agentgateway/blob/HEAD/examples/llm-guardrail-jev-openai/guardrail.ts), read by a model 2026-11-05</sub>

- **[DeepChat: agent tool-permission review](https://github.com/ThinkInAIXYZ/deepchat)**<br>
  Reviews each tool call on three axes — risk level, whether the user authorised it, and an explicit prompt-injection pressure check.<br>
  <sub>`Project` · ★1k+ · `TS` · `choice` · `noul` · [call site](https://github.com/ThinkInAIXYZ/deepchat/blob/HEAD/src/main/agent/dim/review/jevPermissionQuestions.ts), read by a model 2026-12-10</sub>

- **[atomic](https://github.com/bastani-inc/atomic)**<br>
  Coding-agent runtime in which workflows are versioned TypeScript stages with executable checks, review gates and human approvals. Its AI package lists Jev from models.dev as a System One decision model on five providers, apart from the chat models; the README does not say where a workflow calls it. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · bastani-inc · `TS` · [call site](https://github.com/bastani-inc/atomic/blob/HEAD/packages/ai/src/decision-models.generated.ts), read 2026-09-24</sub>

- **[Claude x Jev](https://github.com/charlesdove977/claude-x-jev)**<br>
  Claude Code skill and commands in which Jev, through OpenRouter, sorts and Claude writes: classify, check or score batches, send only unsure items to Claude, verify Claude's drafts, and gate tool calls with a PreToolUse hook that asks whether a call can be undone and whether it serves the task. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★100+ · charlesdove977 · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/charlesdove977/claude-x-jev/blob/HEAD/skill/scripts/jev.py), read by a model 2026-10-30</sub>

  **Caveats:** `marketing`

- **[Coding Agent Toolkit](https://github.com/GaganSD/coding-agent-toolkit)**<br>
  Extensions for the Pi coding agent. In pi-web-search, Jev judges each search result: whether its excerpt answers the query, is off-topic or is self-contained, which safety category it falls in such as prompt injection, and whether the results together answer without another search. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★100+ · GaganSD · `TS` · `noul` · `choice` · [call site](https://github.com/GaganSD/coding-agent-toolkit/blob/HEAD/pi-web-search/src/classifier/judge.ts), read by a model 2026-11-27</sub>

</details>

**10 of 261** shown · [all 261 on one page →](docs/by-pattern/safety-gating.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=safety-gating&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Output validation

_Check a model's output against a rubric before it reaches a user._

- **[Cookbook: Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check)** ⭐<br>
  Catches wrong or invented citations against the source document with one Choice, using its confidence to flag borderline cases for review.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Guardrails for LLMs](https://docs.typesafe.ai/cookbooks/llm_guardrails)** ⭐<br>
  Screens every message in and out of an LLM app in one request, naming hazards and scoring how much harm complying would do.<br>
  <sub>`Official docs` · `Py` · `noul` · `score`</sub>

- **[AgentRun](https://github.com/parcha-ai/agentrun)**<br>
  Open-source platform that runs Claude Code, Codex, OpenCode or pi agents with learning, durable runs and a control plane; its typed workflows add Jev judge steps (choice, noul, score, box) whose answers and confidence decide whether a case goes on, back to an agent, or to review. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · parcha-ai · `TS` · `choice` · `noul` · `score` · [call site](https://github.com/parcha-ai/agentrun/blob/HEAD/packages/jev/src/index.ts), read by a model 2026-11-26</sub>

<details>
<summary>7 more examples</summary>

- **[celesto](https://github.com/CelestoAI/celesto)**<br>
  Secure and persistent computer for AI agents -- build your own Grokbot, and Muse.<br>
  <sub>`Project` · ★1k+ · celestoai · `Py` · [call site](https://github.com/CelestoAI/celesto/blob/HEAD/examples/pr-review-jev/models.py), read 2026-09-22</sub>

- **[latitude-llm](https://github.com/latitude-dev/latitude-llm)**<br>
  Open-source observability for AI agents that flags where agents fail in their traces. An off-by-default pre-classifier asks Jev one noul per flagger dimension, at most 11 per call; when a probability reaches the threshold, a session sampling would skip goes to that flagger's LLM classification. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · latitude-dev · `TS` · [call site](https://github.com/latitude-dev/latitude-llm/blob/HEAD/packages/platform/ai-jev/src/jev-shadow-decision-provider.ts), read 2026-09-22</sub>

- **[reticle](https://github.com/reticlehq/reticle)**<br>
  Checks an agent's "done" by driving the running app and returning pass, fail or cannot tell. Its benchmark harness asks Jev, in one call on captured evidence, five nouls (did the intended consequence happen, is the capture clean, did the app error), a pass/fail/unknown choice and a severity score. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · reticlehq · `TS` · [call site](https://github.com/reticlehq/reticle/blob/HEAD/bench/harness/jev.mjs), read 2026-09-24</sub>

- **[abide](https://github.com/coldteadotai/abide)**<br>
  Hooks into Claude Code, Codex, OpenCode and Pi and, on every edit or turn, asks Jev one yes-or-no question per rule in AGENTS.md or CLAUDE.md, showing only the rule and the diff; a broken rule goes back to the agent to fix. On 93 replayed sessions Jev flagged 39 edits; a reviewer confirmed 10. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★100+ · coldteadotai · `TS` · [call site](https://github.com/coldteadotai/abide/blob/HEAD/packages/cli/src/lib/jev.ts), read 2026-09-24</sub>

- **[arc-cua](https://github.com/shhivv/arc-cua)**<br>
  macOS action loop for computer-use agents: a planner hands off a bounded desktop subtask, and Jev picks each next UI operation and target from what the window exposes, as `choice` questions, with one more `choice` per success criterion; literal text only ever comes from the planner. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · shhivv · `Py` · `choice` · [call site](https://github.com/shhivv/arc-cua/blob/HEAD/src/arc_cua/policies/typesafe.py), read by a model 2026-10-29</sub>

- **[atomic](https://github.com/bastani-inc/atomic)**<br>
  Coding-agent runtime in which workflows are versioned TypeScript stages with executable checks, review gates and human approvals. Its AI package lists Jev from models.dev as a System One decision model on five providers, apart from the chat models; the README does not say where a workflow calls it. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · bastani-inc · `TS` · [call site](https://github.com/bastani-inc/atomic/blob/HEAD/packages/ai/src/decision-models.generated.ts), read 2026-09-24</sub>

- **[Canny](https://github.com/qkal/Canny)**<br>
  Guards against a coding agent claiming it finished: reads tool output, the diff and test results, then judges whether the completion claim holds.<br>
  <sub>`Project` · ★100+ · `TS` · `noul` · `score` · [call site](https://github.com/qkal/Canny/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

</details>

**10 of 248** shown · [all 248 on one page →](docs/by-pattern/output-validation.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=output-validation&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Retry control

_Decide whether a failed step is worth retrying._

- **[deepdoc](https://github.com/oqura-ai/deepdoc)**<br>
  Local deep-research tool that turns your own files into a Markdown report: Jev answers four nouls on each passage Qdrant returns (relevant, usable evidence, contradicts the query, prompt injection) to filter and rerank it, then one noul per required subsection decides whether to research again. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · oqura-ai · `Py` · `noul` · [call site](https://github.com/oqura-ai/deepdoc/blob/HEAD/deepresearch/jev_integration.py), read by a model 2026-12-10</sub>

  **Caveats:** `3rd-party key`

- **[jev-harness](https://github.com/ismaelsoilet/jev-harness)**<br>
  Decision gates for AI coding agents (CLI, MCP server, CI hook; Python, TypeScript and Rust SDKs): offline heuristics first, then optional Jev judgments on whether a failing test log needs the LLM, whether to abort a fix loop, which model tier and reasoning effort to use, and if a step is done. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★10+ · ismaelsoilet · `Py` · [call site](https://github.com/ismaelsoilet/jev-harness/blob/HEAD/src/jev_harness/client.py), read 2026-09-24</sub>

- **[jev-mcp](https://github.com/burnigtm/jev-mcp)**<br>
  MCP server that puts TypeSafe Jev on the coding loop in Cursor, Codex, and any MCP client <sub>(upstream description)</sub><br>
  <sub>`Plugin` · ★10+ · burnigtm · `TS` · [call site](https://github.com/burnigtm/jev-mcp/blob/HEAD/src/typesafe.ts), read 2026-09-24</sub>

<details>
<summary>7 more examples</summary>

- **[jev-resilience](https://github.com/Vicente-MD/jev-resilience)**<br>
  Spring Boot starter for WebFlux: @SemanticCircuitBreaker methods send each emitted body to Jev by default (other decision models or a heuristic are opt-in) as a noul on whether an HTTP 200 hides an error; above the 0.85 default threshold it raises an exception circuit breakers count. Fails open. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★10+ · vicente-md · `Java` · `noul` · [call site](https://github.com/Vicente-MD/jev-resilience/blob/HEAD/src/main/java/ai/jev/resilience/client/JevEvaluationService.java), read by a model 2026-12-09</sub>

- **[pi-quiet-ask](https://github.com/HyunjunJeon/pi-quiet-ask)**<br>
  TypeSafe Jev as the pi coding agent's quiet decision layer <sub>(upstream description)</sub><br>
  <sub>`Project` · ★10+ · hyunjunjeon · `TS` · [call site](https://github.com/HyunjunJeon/pi-quiet-ask/blob/HEAD/bench/src/jev_bench/providers/jev.py), read 2026-09-22</sub>

- **[Reflex](https://github.com/datadog-labs/reflex)**<br>
  Rust library for control loops on observability data: Datadog metrics and Toto forecasts become typed state, Jev recommends an action as a choice, such as Open, Probe or NoChange for a circuit, and the executor applies it only when legality checks, guards and invariants allow. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10+ · datadog-labs · `Rs` · `choice` · [call site](https://github.com/datadog-labs/reflex/blob/HEAD/crates/reflex-typesafe/src/lib.rs), read by a model 2026-11-12</sub>

- **[agent-reflex](https://github.com/psygreg/cardinal)**<br>
  OpenCode plugin using a System One decision model for two checks: a shell guardrail asks a noul on blocking a command and, when unsure, a choice of its risk (safe, risky, destructive or exfiltration); a confidence tool asks whether the agent's plan is circular. An embeddings model runs the rest. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · psygreg · `TS` · `noul` · `choice` · [call site](https://github.com/psygreg/cardinal/blob/HEAD/plugins/opencode/decision.ts), read by a model 2026-12-03</sub>

- **[dsh-jev-goal-judge](https://github.com/kittimzhe/dsh-jev-goal-judge)**<br>
  Progress check between DeepSeek Harness goal rounds: Jev judges whether the goal is achieved, how much progress the round made, whether the agent hit the same obstacle again and which action fits next, so the harness stops or steers instead of burning rounds on a counter. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · kittimzhe · `TS` · `noul` · `score` · `choice` · [call site](https://github.com/kittimzhe/dsh-jev-goal-judge/blob/HEAD/src/config.ts), read by a model 2026-12-20</sub>

- **[DuoMind](https://github.com/j1s4nn/duomind)**<br>
  OpenAI-compatible local server that pairs a small llama.cpp model with Jev: 18 decision points before, during and after generation (needs reasoning, safety, format, should stop, needs retry) steer the local model. Prompts go to TypeSafe; generation stays local. <sub>(written by a model)</sub><br>
  <sub>`Project` · j1s4nn · `Py` · `noul` · `choice` · [call site](https://github.com/j1s4nn/duomind/blob/HEAD/src/duomind/jev_client.py), read by a model 2026-10-24</sub>

  **Caveats:** `vendor numbers`

- **[hermes-loopguard](https://github.com/DECRUX9812/hermes-loopguard)**<br>
  Hermes Agent plugin that keeps cron and kanban automations from waking a frontier model for nothing: one Jev call per item decides whether it changed, how to triage it and whether a failed task should retry, and the agent wakes only for admitted items. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · DECRUX9812 · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/DECRUX9812/hermes-loopguard/blob/HEAD/src/hermes_loopguard/backends/typesafe.py), read by a model 2026-12-18</sub>

</details>

**10 of 16** shown · [all 16 on one page →](docs/by-pattern/retry-control.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=retry-control&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Human escalation

_Use calibrated confidence to decide what a person must see._

- **[TypeSafe AI n8n node](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai)** ⭐<br>
  TypeSafe's own n8n community node. Evaluate asks Jev typed questions about each item and adds the answers; Route sends each item to an output by one answer, with a fallback output for low-confidence choices and an uncertain one between two noul thresholds. AI Agents can use it as a tool. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★10+ · typesafe-ai · `TS` · `choice` · `noul` · `score` · [call site](https://github.com/typesafe-ai/n8n-nodes-typesafe-ai/blob/HEAD/nodes/TypeSafeAi/api.ts), read by a model 2026-11-04</sub>

- **[Cookbook: Classification using confidence](https://docs.typesafe.ai/cookbooks/classification_using_confidence)** ⭐<br>
  Classifies annual reports into 75 industry groups, then reads the answer's own confidence to decide whether to report that group or the broader division above it.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Double-checking citations](https://docs.typesafe.ai/cookbooks/citation_check)** ⭐<br>
  Catches wrong or invented citations against the source document with one Choice, using its confidence to flag borderline cases for review.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

<details>
<summary>7 more examples</summary>

- **[Cookbook: Knowledge graph entity alignment](https://docs.typesafe.ai/cookbooks/entity_alignment)** ⭐<br>
  Decides which of 450 candidate pairs from two product catalogues describe the same thing, with one Score whose three levels are the three available actions.<br>
  <sub>`Official docs` · `Py` · `score`</sub>

- **[Cookbook: Self-consistency with choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook)** ⭐<br>
  Adds an explicit "uncertain" outcome to moderation decisions and measures label agreement against the share of actions taken automatically.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Self-consistency with nouls](https://docs.typesafe.ai/cookbooks/consistency_noul_cookbook)** ⭐<br>
  Routes uncertain probabilities to human review while keeping the underlying noul values visible rather than collapsing them to a label.<br>
  <sub>`Official docs` · `Py` · `noul`</sub>

- **[Pattern: Confidence-gated routing](https://docs.typesafe.ai/patterns/confidence-routing)** ⭐<br>
  Treat confidence as a second axis: the answer tells you what, the confidence tells you whether to act on it.<br>
  <sub>`Official docs` · `Py`</sub>

- **[Confidence](https://docs.typesafe.ai/confidence)** ⭐<br>
  How Choice and Score confidence is derived from probabilities, how Noul differs, and how to tune thresholds for the question and application.<br>
  <sub>`Official docs`</sub>

- **[Airflow LLMBranchOperator with Jev](https://airflow.apache.org/docs/apache-airflow-providers-common-ai/stable/index.html)**<br>
  Turns downstream task ids into a choice option set, with a minimum-confidence gate that routes uncertain runs to a human.<br>
  <sub>`Integration` · ★10k+ · `Py` · `choice`</sub>

- **[Composio TypeSafe provider](https://github.com/ComposioHQ/composio/tree/next/python/providers/typesafe)**<br>
  Compiles a tool catalogue into questions and reconstructs tool calls from the answers, with typed errors for abstention and confirmation-required cases.<br>
  <sub>`Project` · ★10k+ · `Py` · `choice` · [call site](https://github.com/ComposioHQ/composio/blob/HEAD/python/providers/typesafe/composio_typesafe/provider.py), read 2026-09-22</sub>

</details>

**10 of 148** shown · [all 148 on one page →](docs/by-pattern/human-escalation.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=human-escalation&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Model routing

_Pick which downstream model or tier should handle a request._

- **[Cookbook: Structured data extraction cascade](https://docs.typesafe.ai/cookbooks/sde_cascade)** ⭐<br>
  A two-stage mini-then-verify-then-reasoning cascade that reaches most of a big reasoning model's quality at a fraction of the cost.<br>
  <sub>`Official docs` · `Py`</sub>

- **[Pattern: Intent routing](https://docs.typesafe.ai/patterns/intent-routing)** ⭐<br>
  Classify an incoming request and route it to the cheapest adequate handler: deterministic code, a specialist LLM, or a person.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[@langchain/typesafe](https://github.com/langchain-ai/langchainjs)**<br>
  The JavaScript counterpart of the LangChain integration, with the same classifier and middleware shapes.<br>
  <sub>`Integration` · ★10k+ · `TS` · `choice` · `score` · `noul` · [call site](https://github.com/langchain-ai/langchainjs/blob/HEAD/libs/providers/langchain-typesafe/src/classifier.ts), read by a model 2026-11-19</sub>

<details>
<summary>7 more examples</summary>

- **[AgentScope](https://github.com/agentscope-ai/agentscope)**<br>
  Multi-agent framework whose classifier models include Jev: JevClassifierModel sends binary, choice and score questions to System One through TypeSafe's Python SDK, and the ModelRouter middleware asks a classifier one choice per reply to pick the chat model that answers. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10k+ · agentscope-ai · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/agentscope-ai/agentscope/blob/HEAD/src/agentscope/classifier/_jev/_model.py), read by a model 2026-11-12</sub>

- **[claude-code-templates: three Jev plugins](https://github.com/davila7/claude-code-templates)**<br>
  Three independently installable Claude Code plugins — guardrails, model router and skill suggestion — each with its own hooks and tests.<br>
  <sub>`Plugin` · ★10k+ · `Py` · `TS` · `choice` · `score` · `noul` · [call site](https://github.com/davila7/claude-code-templates/blob/HEAD/scripts/jev-spike.mjs), read 2026-09-22</sub>

- **[Hindsight](https://github.com/hindsightai/hindsight)**<br>
  Agent memory server that can hand two jobs to a decision model: re-ranking a recall pool with one Noul per candidate, optionally dropping unhelpful and duplicate memories, and settling easy consolidation cases with Choice questions before the LLM sees them. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10k+ · vectorize-io · `Py` · `noul` · `choice` · [call site](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-api-slim/hindsight_api/engine/decision_model.py), read by a model 2026-11-05</sub>

- **[oh-my-pi](https://github.com/can1357/oh-my-pi)**<br>
  ⌥ Coding agent with the IDE wired in<br>
  <sub>`Project` · ★10k+ · can1357 · `TS` · [call site](https://github.com/can1357/oh-my-pi/blob/HEAD/packages/ai/src/judgment/native.ts), read by a model 2026-11-05</sub>

- **[openwork](https://github.com/different-ai/openwork)**<br>
  Open-source alternative to Claude Cowork, built on opencode. Its gateway's Auto route asks Jev one Score per Smart Router task and one for the thinking level, then routes the prompt by the answers; without a TypeSafe key it takes the fallback route. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10k+ · different-ai · `TS` · `score` · [call site](https://github.com/different-ai/openwork/blob/HEAD/ee/apps/gateway/src/auto-router/jev.ts), read by a model 2026-11-05</sub>

- **[Harness](https://github.com/autonomous-ai/openharness)**<br>
  Command center that runs coding agents such as Claude Code and Codex side by side across machines. Its ⌘B router asks Jev 1.13 through OpenRouter's Decisions API, in one request of Choice questions, which session, project and agent a new task goes to. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · autonomous-ai · `TS` · `choice` · [call site](https://github.com/autonomous-ai/openharness/blob/HEAD/cli/src/lib/jev/jevClient.ts), read by a model 2026-11-05</sub>

- **[hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills)**<br>
  Nine agent skills plus a CLI covering model routing, memory filtering, turn retention, one-of-many skill selection and next-action choice.<br>
  <sub>`Plugin` · ★1k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py), read 2026-09-22</sub>

  **Caveats:** `measured, not adopted`

</details>

**10 of 160** shown · [all 160 on one page →](docs/by-pattern/model-routing.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=model-routing&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Speculative fan-out

_Pack many questions — including speculative ones — into one request and let code pick what mattered._

- **[Cookbook: Parallel questions](https://docs.typesafe.ai/cookbooks/parallel_questions)** ⭐<br>
  A 13-question regulatory briefing over one long article, showing that batching every question into one call is far cheaper and faster with no change in answers.<br>
  <sub>`Official docs` · `Py`</sub>

- **[Pattern: Speculative fan-out](https://docs.typesafe.ai/patterns/fan-out)** ⭐<br>
  Pack many questions, including ones you may not need, into a single request and let your code decide afterwards what was relevant.<br>
  <sub>`Official docs` · `Py`</sub>

- **[Quickstart](https://docs.typesafe.ai/introduction/quickstart)** ⭐<br>
  The canonical first call: one support ticket, one Choice, one Score and one Noul in a single request, in Python, JS and cURL.<br>
  <sub>`Official docs` · `Py` · `TS` · `sh` · `choice` · `score` · `noul`</sub>

<details>
<summary>7 more examples</summary>

- **[AutoGPT TypeSafe blocks](https://github.com/Significant-Gravitas/AutoGPT/tree/master/autogpt_platform/backend/backend/blocks/typesafe)**<br>
  Seven production blocks — choice, score, yes/no, ask-many, route, pick-best, filter — with a UTF-8 byte budget, verbatim wire capture and eleven test files.<br>
  <sub>`Project` · ★100k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/Significant-Gravitas/AutoGPT/blob/HEAD/autogpt_platform/backend/backend/blocks/typesafe/_client.py), read 2026-09-22</sub>

- **[jev-ultrafast](https://github.com/browser-use/jev-ultrafast)**<br>
  A high-speed browser agent from Browser Use: Jev decides the operation and which element to act on, and a small LLM is called only when text must be typed.<br>
  <sub>`Project` · ★10k+ · Browser Use · `Py` · `choice` · [call site](https://github.com/browser-use/jev-ultrafast/blob/HEAD/jev_ultrafast/model.py), read 2026-09-22</sub>

  **Caveats:** `vendor numbers`

- **[sub2api: Jev as a moderation endpoint](https://github.com/Wei-Shaw/sub2api)**<br>
  Drops in as a moderation API by asking many parallel Noul questions in one request, one per hazard category, with an anti-injection prefix on every instruction.<br>
  <sub>`Project` · ★10k+ · `Go` · `noul` · [call site](https://github.com/Wei-Shaw/sub2api/blob/HEAD/backend/internal/pkg/typesafe/client.go), read 2026-09-22</sub>

- **[ai-cookbook: Jev track](https://github.com/daveebbelaar/ai-cookbook)**<br>
  A graded course from a first call through each primitive, state shapes and criteria, to ticket triage and a multi-step workflow, mirroring all four official patterns.<br>
  <sub>`Tutorial` · ★1k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/daveebbelaar/ai-cookbook/blob/HEAD/models/jev/06-criteria.py), read 2026-09-22</sub>

- **[AI Stock](https://github.com/EthanAlgoX/AIStock)**<br>
  Stock research workspace with simulated trading: its optional JEV strategy asks Jev, in one request, a buy, sell or hold choice for each stock from recent price bars and the strategy's own conditions, and code moves each position by a fixed allocation step within account limits. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · EthanAlgoX · `Py` · `TS` · `choice` · [call site](https://github.com/EthanAlgoX/AIStock/blob/HEAD/src/services/jev_decision_service.py), read by a model 2026-12-17</sub>

- **[dasheng](https://github.com/wquguru/dasheng)**<br>
  Read-aloud trainer for English: a streaming ASR model transcribes, alignment picks the words that differ, and Jev judges only those, a noul on whether it is the same word, a choice of error type, and a 1–5 score of whether the sentence kept its meaning. Pronunciation is not scored. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · wquguru · `JS` · [call site](https://github.com/wquguru/dasheng/blob/HEAD/lib/jev.js), read 2026-09-22</sub>

  **Caveats:** `no licence`

- **[Hey Jev](https://github.com/henryklunaris/hey-jev)**<br>
  macOS voice assistant: local Whisper transcribes a command, then one Jev request asks every question at once (category, compound or not, target, app, action, volume level) as `choice`, `noul` and `score` questions; code runs the action through AppleScript, and only general questions reach an LLM. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · henryklunaris · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/henryklunaris/hey-jev/blob/HEAD/siri.py), read by a model 2026-10-29</sub>

  **Caveats:** `no licence` · `3rd-party key`

</details>

**10 of 67** shown · [all 67 on one page →](docs/by-pattern/fan-out.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=fan-out&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Search & ranking

_Score or re-rank candidates from a cheaper retrieval step._

- **[Cookbook: Classifying RAG passages](https://docs.typesafe.ai/cookbooks/classifying_rag_passages)** ⭐<br>
  Scores each retrieved passage, then decides in code which reach the answering model — keeping contradictory ones flagged and dropping ones carrying prompt injection.<br>
  <sub>`Official docs` · `Py`</sub>

- **[Cookbook: Line-by-line search](https://docs.typesafe.ai/cookbooks/semantic_find)** ⭐<br>
  Semantic search over a terms-of-service document: one request scores 218 line ids with a Choice, and a Noul checks whether the document answers at all.<br>
  <sub>`Official docs` · `Py` · `choice` · `noul`</sub>

- **[Cookbook: Re-ranking](https://docs.typesafe.ai/cookbooks/rerank_typesafe)** ⭐<br>
  Re-ranks 30-passage BM25 shortlists for 40 legal queries with one question per query-candidate pair, reporting large top-1 and top-10 gains.<br>
  <sub>`Official docs` · `Py`</sub>

<details>
<summary>7 more examples</summary>

- **[AutoGPT TypeSafe blocks](https://github.com/Significant-Gravitas/AutoGPT/tree/master/autogpt_platform/backend/backend/blocks/typesafe)**<br>
  Seven production blocks — choice, score, yes/no, ask-many, route, pick-best, filter — with a UTF-8 byte budget, verbatim wire capture and eleven test files.<br>
  <sub>`Project` · ★100k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/Significant-Gravitas/AutoGPT/blob/HEAD/autogpt_platform/backend/backend/blocks/typesafe/_client.py), read 2026-09-22</sub>

- **[FastMCP jev_search transform](https://github.com/PrefectHQ/fastmcp/blob/main/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py)**<br>
  Two-stage MCP tool search: a wide Choice coarse-ranks the whole catalogue, then a shortlist gets full descriptions plus one Noul each to decide whether it does the job at all.<br>
  <sub>`Project` · ★10k+ · `Py` · `choice` · `noul` · [call site](https://github.com/PrefectHQ/fastmcp/blob/HEAD/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py), read 2026-09-22</sub>

- **[Hindsight](https://github.com/hindsightai/hindsight)**<br>
  Agent memory server that can hand two jobs to a decision model: re-ranking a recall pool with one Noul per candidate, optionally dropping unhelpful and duplicate memories, and settling easy consolidation cases with Choice questions before the LLM sees them. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10k+ · vectorize-io · `Py` · `noul` · `choice` · [call site](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-api-slim/hindsight_api/engine/decision_model.py), read by a model 2026-11-05</sub>

- **[jcode: memory recall without embeddings](https://github.com/1jehuang/jcode)**<br>
  Replaces the whole retrieval stack for memory recall — no embeddings, no BM25, no reranker — with one batched Noul per candidate memory.<br>
  <sub>`Project` · ★10k+ · `Rs` · `noul` · [call site](https://github.com/1jehuang/jcode/blob/HEAD/crates/jcode-base/src/jev.rs), read 2026-09-22</sub>

- **[LanceDB TypeSafeReranker](https://github.com/lancedb/lancedb/blob/main/python/python/lancedb/rerankers/typesafe.py)**<br>
  A vector-database reranker that asks one Noul per result and uses the yes-probability as an absolute relevance score, comparable across queries.<br>
  <sub>`Project` · ★10k+ · `Py` · `noul` · [call site](https://github.com/lancedb/lancedb/blob/HEAD/python/python/lancedb/rerankers/typesafe.py), read 2026-09-22</sub>

- **[oh-my-pi](https://github.com/can1357/oh-my-pi)**<br>
  ⌥ Coding agent with the IDE wired in<br>
  <sub>`Project` · ★10k+ · can1357 · `TS` · [call site](https://github.com/can1357/oh-my-pi/blob/HEAD/packages/ai/src/judgment/native.ts), read by a model 2026-11-05</sub>

- **[OpenViking: retrieval reranking](https://github.com/volcengine/OpenViking)**<br>
  One Noul per candidate document in a single batched request, with the yes-probability used directly as the relevance score.<br>
  <sub>`Project` · ★10k+ · `Py` · `noul` · [call site](https://github.com/volcengine/OpenViking/blob/HEAD/openviking/models/rerank/jev_rerank.py), read 2026-09-22</sub>

</details>

**10 of 153** shown · [all 153 on one page →](docs/by-pattern/search-ranking.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=search-ranking&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Structured extraction

_Pull typed fields out of messy text by choosing among candidates rather than generating them._

- **[Cookbook: Date extraction](https://docs.typesafe.ai/cookbooks/date_extraction_cookbook)** ⭐<br>
  Extracts absolute and relative dates by asking for the parts a document names, then resolving and validating them in code with confidence-based review.<br>
  <sub>`Official docs` · `Py`</sub>

- **[Cookbook: Pre-parsed value extraction](https://docs.typesafe.ai/cookbooks/pre_parsed_value_extraction_cookbook)** ⭐<br>
  Regexes find candidate emails, phone numbers and amounts; the model selects the requested span so code can normalise a verbatim value.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Structure recovery](https://docs.typesafe.ai/cookbooks/autoformat)** ⭐<br>
  Reconstructs Markdown from plain text that lost its formatting, in two requests: one restitches hard-wrapped lines, one classifies every block.<br>
  <sub>`Official docs` · `Py`</sub>

<details>
<summary>7 more examples</summary>

- **[Cookbook: Structured data extraction cascade](https://docs.typesafe.ai/cookbooks/sde_cascade)** ⭐<br>
  A two-stage mini-then-verify-then-reasoning cascade that reaches most of a big reasoning model's quality at a fraction of the cost.<br>
  <sub>`Official docs` · `Py`</sub>

- **[ContextGem](https://github.com/shcherbak-ai/contextgem)**<br>
  Python framework that extracts structured data from documents with LLMs and decision models. Given a decision model such as Jev, it asks a yes/no question per paragraph to find each aspect's clauses and turns Boolean, label and rating concepts into noul, choice and score questions. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · shcherbak-ai · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/shcherbak-ai/contextgem/blob/HEAD/contextgem/internal/base/decision_models.py), read by a model 2026-11-06</sub>

- **[jev-job-search](https://github.com/qbeka/jev-job-search)**<br>
  Job application tool run from a coding agent that asks Jev, through TypeSafe or OpenRouter, whether each posting is a paid software role at the right level and term, how well the stack matches, and which saved answer or option fits each form field, then fills the forms in Chrome for you to approve. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · qbeka · `TS` · `noul` · `choice` · `score` · [call site](https://github.com/qbeka/jev-job-search/blob/HEAD/src/jev/client.ts), read by a model 2026-11-19</sub>

- **[jev-voice](https://github.com/kevinbadi/jev-voice)**<br>
  Voice control for the Mac: whisper.cpp transcribes locally, then one ~250 ms Jev request turns the command into an action and arguments picked from candidates code built, such as installed apps. Multi-step tasks run an agent loop on the Accessibility tree, capped at 40 actions and 80 Jev calls. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · kevinbadi · `Py` · [call site](https://github.com/kevinbadi/jev-voice/blob/HEAD/jev_voice/config.py), read 2026-09-22</sub>

- **[jev4pg](https://github.com/Sheltercosmo/jev4pg)**<br>
  Natural-language SQL and 41 semantic operators for PostgreSQL. Filtering, extraction, ranking, matching and verification go to Jev in bounded batches with validated answers; a choice option needs 0.55 and a noul 0.8 to count. The authors report 98% accuracy against 92% for pg-jev's request path. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · Sheltercosmo · `Py` · `choice` · `noul` · [call site](https://github.com/Sheltercosmo/jev4pg/blob/HEAD/sdd/generic/jev.py), read by a model 2026-10-26</sub>

  **Caveats:** `vendor numbers`

- **[jevmem](https://github.com/Avinash-jetwani/jevmem)**<br>
  Project memory for Claude Code, Cursor and Codex: a Jev noul asks if a decision is worth keeping, kept ones go to JEVMEM.md and return when relevant, and edits and commands are checked against them. Author's runs: Claude followed them in 66 of 72 sessions, 28 without, 67 with a hand-kept CLAUDE.md. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★100+ · avinash-jetwani · `TS` · [call site](https://github.com/Avinash-jetwani/jevmem/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[jev playground (deepdave98)](https://github.com/deepdave98/jev-playground)**<br>
  Weekly go-to-market experiments with Jev, each tested against Claude: lead triage and routing, deal risk, reply triage, MEDDPICC fields from call summaries, duplicate accounts and closed-lost reactivation, plus an MCP server. A shared client subtracts a measured score bias of 0.30 before rounding. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · deepdave98 · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/deepdave98/jev-playground/blob/HEAD/common/jev.py), read by a model 2026-10-31</sub>

  **Caveats:** `no licence`

</details>

**10 of 55** shown · [all 55 on one page →](docs/by-pattern/data-extraction.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=data-extraction&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Classification

_Put an item into a taxonomy, including deep hierarchies walked with probabilities._

- **[WorkflowEvals](https://github.com/typesafe-ai/workflowevals)** ⭐<br>
  TypeSafe's code for reproducing its WorkflowEvals site: four business workflows (invoice approval and fraud triage, customer-service routing and actions, agent-run action selection, security-alert triage), 705 cases scored against OpenAI, Anthropic and consensus references. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · typesafe-ai · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/typesafe-ai/workflowevals/blob/HEAD/core/clients.py), read by a model 2026-11-02</sub>

  **Caveats:** `one commit` · `vendor numbers`

- **[Cookbook: Classification using confidence](https://docs.typesafe.ai/cookbooks/classification_using_confidence)** ⭐<br>
  Classifies annual reports into 75 industry groups, then reads the answer's own confidence to decide whether to report that group or the broader division above it.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Hierarchical classification](https://docs.typesafe.ai/cookbooks/hierarchical_classification)** ⭐<br>
  Walks deep patent, retail, biomedical and source-code taxonomies with a parallel beam search over Choice probabilities.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

<details>
<summary>7 more examples</summary>

- **[Cookbook: Knowledge graph entity alignment](https://docs.typesafe.ai/cookbooks/entity_alignment)** ⭐<br>
  Decides which of 450 candidate pairs from two product catalogues describe the same thing, with one Score whose three levels are the three available actions.<br>
  <sub>`Official docs` · `Py` · `score`</sub>

- **[Cookbook: Structure recovery](https://docs.typesafe.ai/cookbooks/autoformat)** ⭐<br>
  Reconstructs Markdown from plain text that lost its formatting, in two requests: one restitches hard-wrapped lines, one classifies every block.<br>
  <sub>`Official docs` · `Py`</sub>

- **[Inbox Zero: seven email decisions](https://github.com/elie222/inbox-zero)**<br>
  Seven distinct email decisions, each with its own separately chosen threshold, falling back to the normal LLM on any error.<br>
  <sub>`Project` · ★10k+ · `TS` · `choice` · `noul` · [call site](https://github.com/elie222/inbox-zero/blob/HEAD/apps/web/utils/decision-model/decision-model.ts), read by a model 2026-11-05</sub>

- **[json-render](https://github.com/vercel-labs/json-render)**<br>
  Vercel Labs' generative UI framework. In its Jev experiment the model does not write JSON token by token — it only picks components, props and layout.<br>
  <sub>`Project` · ★10k+ · Vercel Labs · `TS` · `choice` · [call site](https://github.com/vercel-labs/json-render/blob/HEAD/apps/web/lib/jev/compose.ts), read 2026-09-22</sub>

- **[worldmonitor: news threat classification](https://github.com/koala73/worldmonitor)**<br>
  Two Choice questions over threat level and category, held in shadow mode after a blind evaluation found Jev merely tied the incumbent model.<br>
  <sub>`Benchmark` · ★10k+ · `TS` · `choice` · [call site](https://github.com/koala73/worldmonitor/blob/HEAD/shared/jev-classify.js), read 2026-09-22 · author's conclusion: unfavourable (author-stated, not reproduced here)</sub>

  **Caveats:** `shadow mode`

- **[ContextGem](https://github.com/shcherbak-ai/contextgem)**<br>
  Python framework that extracts structured data from documents with LLMs and decision models. Given a decision model such as Jev, it asks a yes/no question per paragraph to find each aspect's clauses and turns Boolean, label and rating concepts into noul, choice and score questions. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · shcherbak-ai · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/shcherbak-ai/contextgem/blob/HEAD/contextgem/internal/base/decision_models.py), read by a model 2026-11-06</sub>

- **[pg-jev](https://github.com/realZachi/pg-jev)**<br>
  A real PostgreSQL extension exposing the primitives as SQL functions, so a semantic decision can appear in a WHERE clause over any row type.<br>
  <sub>`Project` · ★1k+ · `Py` · `sh` · `choice` · `score` · `noul` · [call site](https://github.com/realZachi/pg-jev/blob/HEAD/sql/jev--0.2.0.sql), read 2026-09-22</sub>

</details>

**10 of 356** shown · [all 356 on one page →](docs/by-pattern/classification.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=classification&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### ML feature extraction

_Turn free text into numeric features for a classical downstream model._

- **[Cookbook: Autoresearch feature discovery](https://docs.typesafe.ai/cookbooks/autoresearch_feature_discovery)** ⭐<br>
  An autoresearch loop that proposes questions, turns free text into numeric features, and uses model error to improve a supervised gradient-boosting regressor.<br>
  <sub>`Official docs` · `Py`</sub>

- **[nimble](https://github.com/bespokelabsai/nimble)**<br>
  Data, recipe and serving code for Bespoke-Nimble-9B, an open decision model inspired by Jev: a Qwen3.5-9B LoRA that answers choice and true-or-false questions about a text with probabilities. On 324 held-out examples it matched 90.1% of reference labels; scored alike, Jev 1.13.0 matched 93.2%. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · bespokelabsai · `Py` · [call site](https://github.com/bespokelabsai/nimble/blob/HEAD/nimble/evaluation/evaluate_public_jev.py), read 2026-09-22</sub>

  **Caveats:** `no licence`

- **[jev-align](https://github.com/sutro-sh/jev-align)**<br>
  Builds calibrated decision functions from human feedback.<br>
  <sub>`Project` · ★100+ · sutro-sh · `Py` · [call site](https://github.com/sutro-sh/jev-align/blob/HEAD/src/jev_align/jev.py), read 2026-09-22</sub>

<details>
<summary>7 more examples</summary>

- **[JEV Sees](https://github.com/CharlesFeng0314/JEV_sees)**<br>
  Gives Jev vision: local Florence-2 and CLIP models find the objects in an image, video or RGB-D frame and keep their IDs across frames, then Jev answers a choice, noul or score about each relevant object (bus colour, pedestrian risk, animal motion). <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10+ · charlesfeng0314 · `Py` · `choice` · `noul` · `score` · [call site](https://github.com/CharlesFeng0314/JEV_sees/blob/HEAD/jev_sees/session.py), read by a model 2026-10-24</sub>

- **[Truffler](https://github.com/kieranklaassen/truffler)**<br>
  Intent search for Rails apps: on save, Truffler asks Jev the noul, choice and score questions declared for a record and stores each answer as a number, a named-dimension embedding that search weighs by intent. On request Jev also reranks top results into Strong, Possible and Unlikely. <sub>(written by a model)</sub><br>
  <sub>`Integration` · ★10+ · kieranklaassen · `Rb` · `noul` · `choice` · `score` · [call site](https://github.com/kieranklaassen/truffler/blob/HEAD/lib/truffler/questions.rb), read by a model 2026-10-30</sub>

- **[Wisp](https://github.com/nomanjack/wisp)**<br>
  Video player that softly fades a video's edges into the page: ahead of time Jev looks at frames, asking whether a person, animal or text is visible and where (box questions), so the fade opens around anyone near an edge; a QA tool also has Jev check each frame Wisp drew. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10+ · nomanjack · `JS` · `noul` · [call site](https://github.com/nomanjack/wisp/blob/HEAD/jev.mjs), read by a model 2026-11-28</sub>

- **[Jev Flywheel](https://github.com/AnthusAI/Jev-Flywheel)**<br>
  Research demo for scoring text against a rubric: Jev answers a list of plain questions about each item in one request, a small readable model turns the answers into a verdict, and when a person disagrees the loop reweights the answers or proposes a new question to ask. <sub>(written by a model)</sub><br>
  <sub>`Project` · AnthusAI · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/AnthusAI/Jev-Flywheel/blob/HEAD/jev_flywheel/jev.py), read by a model 2026-12-19</sub>

  **Caveats:** `vendor numbers`

- **[jev-board-lab](https://github.com/WebGrga/jev-board-lab)**<br>
  Password-protected browser workbench that turns CSV rows into Jev judgments: you write at most 20 noul, choice or score questions and run them on at most 25 selected rows, each row sent as one state through a Cloudflare Worker that holds the key. The CSV stays in the browser. <sub>(written by a model)</sub><br>
  <sub>`Project` · webgrga · `JS` · [call site](https://github.com/WebGrga/jev-board-lab/blob/HEAD/worker/src/index.js), read 2026-09-22</sub>

  **Caveats:** `no licence`

- **[jev-calibrated-narrative-coding](https://github.com/pozapas/jev-calibrated-narrative-coding)**<br>
  Code, question schema and aggregated results of a paper that sent 5,018,080 Texas police crash narratives (2017–2025) to Jev as noul, choice and score questions, checked their calibration against coded fields and a human gold set, and turned it into how many flagged records people must review. <sub>(written by a model)</sub><br>
  <sub>`Project` · pozapas · `Py` · [call site](https://github.com/pozapas/jev-calibrated-narrative-coding/blob/HEAD/src/jev_runner.py), read 2026-09-24</sub>

- **[Photo Ferret](https://github.com/jonessteven/photo-ferret)**<br>
  Photo gallery whose filters come from Jev: for each uploaded photo it asks Jev in one request how much sky, water or snow it shows, how dramatic or wild it is (scores), whether it shows people, wildlife or birds (nouls) and its primary subject (choice), plus a quality score. <sub>(written by a model)</sub><br>
  <sub>`Project` · jonessteven · `TS` · `score` · `noul` · `choice` · [call site](https://github.com/jonessteven/photo-ferret/blob/HEAD/server/jev.ts), read by a model 2026-11-16</sub>

</details>

**10 of 11** shown · [all 11 on one page →](docs/by-pattern/feature-extraction.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=feature-extraction&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Document triage

_Classify and route incoming documents, invoices and forms._

- **[docjev](https://github.com/jerryjliu/docjev)**<br>
  Classifies and splits PDF, DOCX and PPTX files: LiteParse extracts page text locally, then Jev picks a document's category with a choice over your rules, or for a packet answers per page a category choice and a noul on whether a new document starts there. Its report covers 40 real PDFs. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · jerryjliu · `Py` · [call site](https://github.com/jerryjliu/docjev/blob/HEAD/src/jev_docs/engines/jev.py), read 2026-09-22</sub>

- **[formanator](https://github.com/timrogers/formanator)**<br>
  Submits Forma benefit claims from the command line or an MCP client. With --category-provider jev, Jev picks the benefit and category with a choice over the pairs Forma allows plus no_match, seeing only merchant and description; under 0.5 confidence or no match it falls back to the configured LLM. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★100+ · timrogers · `Rs` · [call site](https://github.com/timrogers/formanator/blob/HEAD/src/typesafe.rs), read 2026-09-22</sub>

- **[Jevbox](https://github.com/extend-hq/jevbox)**<br>
  Self-hosted, permission-aware document library whose search runs on a decision model: Jev walks categories, documents and sections with choice questions in a beam search, scores each source passage's usefulness, and picks folders for new documents; a chat model then answers with citations. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · extend-hq · `TS` · `choice` · `score` · [call site](https://github.com/extend-hq/jevbox/blob/HEAD/server/jev.ts), read by a model 2026-11-26</sub>

  **Caveats:** `3rd-party key`

<details>
<summary>7 more examples</summary>

- **[Quicksilver](https://github.com/UditAkhourii/quicksilver)**<br>
  Claude Code skill that hands relevance calls to Jev: one noul per file, log line or ticket ('which of these files handle auth?'), asked in parallel and sorted by probability, so Claude gets a shortlist with confidences instead of reading everything. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★100+ · uditakhourii · `JS` · `noul` · [call site](https://github.com/UditAkhourii/quicksilver/blob/HEAD/skills/quicksilver/scripts/qs.mjs), read by a model 2026-10-24</sub>

- **[tax-doc-classifier](https://github.com/kyotofin/tax-doc-classifier)**<br>
  Classifies tax document pages: one request per page asks Jev two choices, page kind (7 options) and IRS form (230 plus none), and a follow-up choice for five forms' schedules; criteria come from IRS PDFs and code gates at 0.95. Its author measured no strict error on 314 filled pages. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · kyotofin · `TS` · [call site](https://github.com/kyotofin/tax-doc-classifier/blob/HEAD/src/backend.ts), read 2026-09-22</sub>

- **[doc-router](https://github.com/misbahsy/doc-router)**<br>
  Rust library that decides page by page whether a PDF needs OCR: Jev, or by default a bundled heuristic, answers one noul per page from text-layer evidence; text pages are extracted locally and only the rest go to an OCR model through LiteLLM. In the author's run, 87 of 155 pages were billed. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10+ · misbahsy · `Rs` · [call site](https://github.com/misbahsy/doc-router/blob/HEAD/crates/doc-router-jev/src/wire.rs), read 2026-09-22</sub>

- **[jev-capability-atlas](https://github.com/Zaious/jev-capability-atlas)**<br>
  Independent community map, mostly in Chinese, of which tasks suit Jev and why, from test suites with saved API calls, not a leaderboard: accurate when the answer is in the given text, like which DOM element to click, and miscalibrated elsewhere (48% right at 0.819 mean confidence on DAIR Emotion). <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · zaious · `Py` · [call site](https://github.com/Zaious/jev-capability-atlas/blob/HEAD/scripts/common/jev_client.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[jevmory](https://github.com/romiluz13/jevmory)**<br>
  Local memory for coding agents: hooks store what sessions actually said as verbatim quotes, and jevmory audit asks Jev, for each line of a MEMORY.md, whether stored evidence supports or contradicts it, marking it keep, stale, wrong or unsupported. Python standard library, SQLite; grading is opt-in. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10+ · romiluz13 · `Py` · [call site](https://github.com/romiluz13/jevmory/blob/HEAD/jevmory/cli.py), read 2026-09-22</sub>

- **[pdf-race](https://github.com/goodrahstar/pdf-race)**<br>
  Races three pipelines on 12 arXiv papers: Docling then Jev, Docling then Gemini 3.8 Flash, and Gemini reading the PDF, each answering four questions per paper scored against arXiv's metadata. All got 12 of 12 categories and titles; the Jev lane cost $0.0022 against $0.036 and $0.088. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · goodrahstar · `JS` · [call site](https://github.com/goodrahstar/pdf-race/blob/HEAD/lib/lanes.mjs), read 2026-09-24</sub>

- **[decision-first](https://github.com/harrymunro/decision-first)**<br>
  Agent skill for Claude Code, Codex, Cursor and more: when a step is a bounded judgment (classify, triage, rank, route, filter, verify, gate), the agent tries Jev first, via a bundled script sending noul, choice or score questions, before a regex or LLM prompt, and logs each attempt, adopted or not. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · harrymunro · `Py` · [call site](https://github.com/harrymunro/decision-first/blob/HEAD/skills/decision-first/scripts/ask.py), read 2026-09-22</sub>

</details>

**10 of 32** shown · [all 32 on one page →](docs/by-pattern/document-triage.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=document-triage&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Support triage

_Route support tickets and conversations by intent and urgency._

- **[WorkflowEvals](https://github.com/typesafe-ai/workflowevals)** ⭐<br>
  TypeSafe's code for reproducing its WorkflowEvals site: four business workflows (invoice approval and fraud triage, customer-service routing and actions, agent-run action selection, security-alert triage), 705 cases scored against OpenAI, Anthropic and consensus references. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★10+ · typesafe-ai · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/typesafe-ai/workflowevals/blob/HEAD/core/clients.py), read by a model 2026-11-02</sub>

  **Caveats:** `one commit` · `vendor numbers`

- **[Quickstart](https://docs.typesafe.ai/introduction/quickstart)** ⭐<br>
  The canonical first call: one support ticket, one Choice, one Score and one Noul in a single request, in Python, JS and cURL.<br>
  <sub>`Official docs` · `Py` · `TS` · `sh` · `choice` · `score` · `noul`</sub>

- **[ai-cookbook: Jev track](https://github.com/daveebbelaar/ai-cookbook)**<br>
  A graded course from a first call through each primitive, state shapes and criteria, to ticket triage and a multi-step workflow, mirroring all four official patterns.<br>
  <sub>`Tutorial` · ★1k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/daveebbelaar/ai-cookbook/blob/HEAD/models/jev/06-criteria.py), read 2026-09-22</sub>

<details>
<summary>7 more examples</summary>

- **[tev1-4B-experimental](https://github.com/togethercomputer/tev1)**<br>
  Together AI fine-tuned Qwen3.5-4B to answer decisions with one option letter. In a paired rerun of three public Jev benchmarks it scored 50.6% on phishing against Jev 1.13's 62.9%, 93.3% on tool risk for both, and 96.3% against 100% on ticket routing. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · ★100+ · togethercomputer · `Py` · `choice` · [call site](https://github.com/togethercomputer/tev1/blob/HEAD/evaluation/public-third-party/run.py), read by a model 2026-11-05</sub>

- **[dspy-typesafeify](https://github.com/typesafeainate/dspy-typesafeify)**<br>
  Add a decorator for dspy Signatures that automatically uses TypeSafe where relevant <sub>(upstream description)</sub><br>
  <sub>`Project` · ★10+ · typesafeainate · `Py` · [call site](https://github.com/typesafeainate/dspy-typesafeify/blob/HEAD/examples/typesafe_dspy_ticket_triage/run_demo.py), read 2026-09-22</sub>

- **[Jev + BigQuery + Cloud Run](https://github.com/jeffonelson/jev-bigquery-cloudrun)**<br>
  Example that classifies support tickets from SQL: a BigQuery remote function sends ticket batches to a private Cloud Run adapter, which asks Jev which team owns each ticket, whether it is urgent or blocked, and whether its resolution is supported, then returns one JSON result per ticket. <sub>(written by a model)</sub><br>
  <sub>`Tutorial` · ★10+ · jeffonelson · `Py` · `choice` · `noul` · [call site](https://github.com/jeffonelson/jev-bigquery-cloudrun/blob/HEAD/support.py), read by a model 2026-12-11</sub>

  **Caveats:** `no licence`

- **[jev-demo](https://github.com/soyjorgepilo/jev-demo)**<br>
  Three Spanish-language demos of one pattern, Jev decides and code acts: Jira ticket triage that applies, marks for review or escalates; a pre-flight pass that flags functions before Claude explains only those; and a PR router sending each pull request to rules, Haiku or Sonnet. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10+ · soyjorgepilo · `TS` · `choice` · `noul` · `score` · [call site](https://github.com/soyjorgepilo/jev-demo/blob/HEAD/shared/jev.ts), read by a model 2026-11-04</sub>

  **Caveats:** `one commit` · `no licence` · `3rd-party key`

- **[jevelry](https://github.com/backant-io/jevelry)**<br>
  CLI, TUI and library keeping questions for Jev in small files called jevels; seventeen ship, for tickets, issues, pull requests, logs, alerts and failing tests. Each answer's certainty becomes act, mark for a person, or fall back, and every decision is logged so thresholds can be tuned on outcomes. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10+ · backant-io · `TS` · `choice` · `noul` · `score` · [call site](https://github.com/backant-io/jevelry/blob/HEAD/src/ask.ts), read by a model 2026-11-04</sub>

- **[spring-ai-typesafe](https://spring.io/blog/2026/09/21/spring-ai-typesafe-structured-judgment)**<br>
  A community Spring AI starter bringing typed decisions to Java, with a builder API over the three question types.<br>
  <sub>`Integration` · ★10+ · `Java` · `choice` · `score` · `noul` · [call site](https://github.com/spring-ai-community/spring-ai-typesafe/blob/HEAD/examples/src/main/java/org/springaicommunity/typesafe/demo/JevQuickstart.java), read 2026-09-22</sub>

  **Caveats:** `archived`

- **[typesafe-playground](https://github.com/kavehmz/typesafe-playground)**<br>
  Interactive experiments with TypeSafe Jev, from support routing to 3D driving simulations with real AI decisions and visible sensor inputs. <sub>(upstream description)</sub><br>
  <sub>`Project` · ★10+ · kavehmz · `JS` · [call site](https://github.com/kavehmz/typesafe-playground/blob/HEAD/demo01/server.mjs), read 2026-09-22</sub>

  **Caveats:** `no licence`

</details>

**10 of 35** shown · [all 35 on one page →](docs/by-pattern/support-triage.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=support-triage&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Content scoring

_Score quality, risk or relevance on an ordered scale._

- **[Cookbook: Self-consistency with choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook)** ⭐<br>
  Adds an explicit "uncertain" outcome to moderation decisions and measures label agreement against the share of actions taken automatically.<br>
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Pattern: Composite scoring](https://docs.typesafe.ai/patterns/composite-scoring)** ⭐<br>
  Break one broad judgement into atomic scores and combine them with weights that live in your code, not in the prompt.<br>
  <sub>`Official docs` · `Py` · `score`</sub>

- **[AutoGPT TypeSafe blocks](https://github.com/Significant-Gravitas/AutoGPT/tree/master/autogpt_platform/backend/backend/blocks/typesafe)**<br>
  Seven production blocks — choice, score, yes/no, ask-many, route, pick-best, filter — with a UTF-8 byte budget, verbatim wire capture and eleven test files.<br>
  <sub>`Project` · ★100k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/Significant-Gravitas/AutoGPT/blob/HEAD/autogpt_platform/backend/backend/blocks/typesafe/_client.py), read 2026-09-22</sub>

<details>
<summary>7 more examples</summary>

- **[worldmonitor: news threat classification](https://github.com/koala73/worldmonitor)**<br>
  Two Choice questions over threat level and category, held in shadow mode after a blind evaluation found Jev merely tied the incumbent model.<br>
  <sub>`Benchmark` · ★10k+ · `TS` · `choice` · [call site](https://github.com/koala73/worldmonitor/blob/HEAD/shared/jev-classify.js), read 2026-09-22 · author's conclusion: unfavourable (author-stated, not reproduced here)</sub>

  **Caveats:** `shadow mode`

- **[ai-cookbook: Jev track](https://github.com/daveebbelaar/ai-cookbook)**<br>
  A graded course from a first call through each primitive, state shapes and criteria, to ticket triage and a multi-step workflow, mirroring all four official patterns.<br>
  <sub>`Tutorial` · ★1k+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/daveebbelaar/ai-cookbook/blob/HEAD/models/jev/06-criteria.py), read 2026-09-22</sub>

- **[gptcache](https://github.com/zilliztech/GPTCache)**<br>
  Semantic cache for LLM calls. Its Jev evaluator asks, for a cached answer and a new request, nouls on whether the task and context match, the format fits, nothing is missing and the answer is still fresh, and reuses it only if the lowest clears the threshold (0.70 in its example). <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · zilliztech · `Py` · [call site](https://github.com/zilliztech/GPTCache/blob/HEAD/gptcache/similarity_evaluation/jev.py), read 2026-09-22</sub>

- **[jev-chat-jarvis](https://github.com/jev-chat/jev-chat-jarvis)**<br>
  An Android reply co-pilot that judges intent, timing and risk from on-screen text, while separate models handle OCR and drafting.<br>
  <sub>`Project` · ★1k+ · `Java` · `choice` · `score` · `noul` · [call site](https://github.com/jev-chat/jev-chat-jarvis/blob/HEAD/cn/app/src/main/java/com/jev/probe/jev/JevQuestions.kt), read 2026-09-22</sub>

- **[jev-seo](https://github.com/AgriciDaniel/jev-seo)**<br>
  SEO audit from one homepage URL: it crawls the site, checks 52 rules and Core Web Vitals, and asks Jev choice, score and noul questions about each page (type, search intent, helpfulness, trust, whether it opens with the point). Code acts only on decisive answers (0.80 confidence) and ranks fixes. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★1k+ · agricidaniel · `Py` · [call site](https://github.com/AgriciDaniel/jev-seo/blob/HEAD/jevseo/jev.py), read 2026-09-24</sub>

- **[pg-jev](https://github.com/realZachi/pg-jev)**<br>
  A real PostgreSQL extension exposing the primitives as SQL functions, so a semantic decision can appear in a WHERE clause over any row type.<br>
  <sub>`Project` · ★1k+ · `Py` · `sh` · `choice` · `score` · `noul` · [call site](https://github.com/realZachi/pg-jev/blob/HEAD/sql/jev--0.2.0.sql), read 2026-09-22</sub>

- **[beebots](https://github.com/imikerussell/beebots)**<br>
  Three trading bots race on OKX perpetual futures, paper trading by default: Jev (or Gemini) picks each move as a choice from the legal actions plus a score for conviction, with a deterministic fallback, a plain-code risk layer and a live dashboard. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★100+ · imikerussell · `TS` · `choice` · `score` · [call site](https://github.com/imikerussell/beebots/blob/HEAD/src/jev.ts), read by a model 2026-10-24</sub>

</details>

**10 of 265** shown · [all 265 on one page →](docs/by-pattern/content-scoring.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=content-scoring&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Recommendation

_Choose what to surface next, fast enough for a live conversation._

- **[call-coach-ai](https://github.com/ZeroGold/call-coach-ai)**<br>
  Jev powered call coach <sub>(upstream description)</sub><br>
  <sub>`Project` · ★10+ · zerogold · `TS` · [call site](https://github.com/ZeroGold/call-coach-ai/blob/HEAD/lib/coach.mjs), read by a model 2026-11-05</sub>

- **[Jev Internal Links](https://github.com/NicoSKOOL/jev-internal-links)**<br>
  Claude Code skill that finds missing internal links: it crawls a sitemap, shortlists four related pages per paragraph with a local model, then asks Jev which page is the reader's most useful next step or none, whether the paragraph needs a link, which phrase can carry it and where the reader is. <sub>(written by a model)</sub><br>
  <sub>`Plugin` · ★10+ · NicoSKOOL · `Py` · `choice` · `noul` · [call site](https://github.com/NicoSKOOL/jev-internal-links/blob/HEAD/scripts/score.py), read by a model 2026-11-27</sub>

- **[jev-linkmap](https://github.com/stas4000/jev-linkmap)**<br>
  Rebuilds a website's internal links: code crawls the site and shortlists 15 similar pages per page with anchor phrases already in its copy, then one Jev request per page asks, for each target, whether to link (yes/no) and which phrase is the anchor (choice). <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10+ · stas4000 · `Py` · `noul` · `choice` · [call site](https://github.com/stas4000/jev-linkmap/blob/HEAD/jev_linkmap/jev.py), read by a model 2026-11-01</sub>

<details>
<summary>7 more examples</summary>

- **[jev-trip](https://github.com/liaoyuhua/jev-trip)**<br>
  Two Minds, One Trip. https://jev-trip.vercel.app/ <sub>(earlier upstream description)</sub><br>
  <sub>`Project` · ★10+ · liaoyuhua · `TS` · [call site](https://github.com/liaoyuhua/jev-trip/blob/HEAD/lib/providers/jev.ts), read 2026-09-24</sub>

- **[Sales Copilot](https://github.com/felipenunes07/playbook-sales-copilot)**<br>
  Copilot for sales calls: on every utterance it asks Jev about 37 questions in one request and updates the live probability of closing, the stage of the call and the next best play from a 15-move playbook with a suggested line. <sub>(written by a model)</sub><br>
  <sub>`Project` · ★10+ · felipenunes07 · `Py` · `noul` · `choice` · `score` · [call site](https://github.com/felipenunes07/playbook-sales-copilot/blob/HEAD/copilot/jev_client.py), read by a model 2026-12-18</sub>

  **Caveats:** `no licence`

- **[1 Million Emojis](https://github.com/cwdx/1-million-emojis)**<br>
  A shared 1,000 × 1,000 emoji canvas where Jev paints next to people: after each stroke one request asks a choice of emoji-and-placement options and a noul on whether the stroke looks unfinished, through Vercel AI Gateway with TypeSafe direct as fallback. <sub>(written by a model)</sub><br>
  <sub>`Project` · cwdx · `TS` · `choice` · `noul` · [call site](https://github.com/cwdx/1-million-emojis/blob/HEAD/packages/jev/src/index.ts), read by a model 2026-10-24</sub>

  **Caveats:** `self-submitted`

- **[emoji-jev](https://github.com/colinmcdermott/emoji-jev)**<br>
  Emoji autocomplete at the speed of typing. TypeSafe AI Jev on a Whop-hosted TanStack Start app. <sub>(upstream description)</sub><br>
  <sub>`Project` · colinmcdermott · `TS` · [call site](https://github.com/colinmcdermott/emoji-jev/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

  **Caveats:** `no licence`

- **[Jev job-matching experiment](https://github.com/kaucap08/jev-job-matching)**<br>
  Experiment that matches 400 real job postings to 30 fictional résumés with Jev: each posting is one request with a score question per candidate on how well they fit and noul questions on job facts such as full-time, remote or location, checked against a hand-made answer key. <sub>(written by a model)</sub><br>
  <sub>`Benchmark` · kaucap08 · `Py` · `score` · `noul` · [call site](https://github.com/kaucap08/jev-job-matching/blob/HEAD/rodar_jev.py), read by a model 2026-12-05</sub>

  **Caveats:** `one commit`

- **[Jev X Sentiment Analysis](https://github.com/aikeluargalee-archive/jev-v8)**<br>
  Crypto market terminal: for a coin you pick it gathers price, volume, RSI, funding and open interest plus 50 to 1,000 tweets, and Jev returns a buy, sell, hold or take-profit decision and a data-quality grade as choice questions, shown as a card with entry, stop and target levels. <sub>(written by a model)</sub><br>
  <sub>`Project` · aikeluargalee-archive · `Py` · `choice` · [call site](https://github.com/aikeluargalee-archive/jev-v8/blob/HEAD/app/services/typesafe_service.py), read by a model 2026-12-23</sub>

  **Caveats:** `archived`

- **[Jevflix](https://github.com/ArielBubis/Jevflix)**<br>
  Movie recommender: FAISS and BM25 search narrow 4,800 films to a shortlist, Jev reads the request's constraints (runtime, no graphic content) for code to filter on, and one Jev choice over at most 250 candidates picks a film. If unsure, an LLM weighs the top five or asks one question. <sub>(written by a model)</sub><br>
  <sub>`Project` · arielbubis · `Py` · [call site](https://github.com/ArielBubis/Jevflix/blob/HEAD/movie_rec/jev_client.py), read 2026-09-24</sub>

</details>

**10 of 12** shown · [all 12 on one page →](docs/by-pattern/recommendation.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=recommendation&lang=en)

<sub>[↑ Pattern index](#pattern-index)</sub>

### Overview

_Surveys the model or the space rather than one pattern._

- **[Official agent skill for Claude Code](https://docs.typesafe.ai/agent-skill)** ⭐<br>
  Installs a TypeSafe skill into Claude Code so an agent can write correct Jev calls without you pasting the API shape each time.<br>
  <sub>`Official docs` · ★1k+ · `sh`</sub>

- **[typesafe-ai/skills](https://github.com/typesafe-ai/skills)** ⭐<br>
  The official agent-skills repository behind the Claude Code plugin, holding the SKILL.md that teaches an agent the System One API.<br>
  <sub>`Plugin` · ★1k+ · `sh`</sub>

- **[@typesafe-ai/sdk (TypeScript / JavaScript)](https://github.com/typesafe-ai/typesafe-sdk-js)** ⭐<br>
  The official TypeScript client. Ships ESM, CJS and type declarations, with lowercase choice()/score()/noul() helper factories.<br>
  <sub>`SDK` · ★100+ · `TS` · `JS` · `choice` · `score` · `noul` · [call site](https://github.com/typesafe-ai/typesafe-sdk-js/blob/HEAD/src/types.ts), read 2026-09-22</sub>

<details>
<summary>7 more examples</summary>

- **[system-one-adapter-python](https://github.com/typesafe-ai/system-one-adapter-python)** ⭐<br>
  A drop-in TypeSafeClient replacement backed by ordinary LLM APIs, so you can run Jev-shaped code without Jev access.<br>
  <sub>`SDK` · ★100+ · `Py` · [cited file](https://github.com/typesafe-ai/system-one-adapter-python/blob/HEAD/src/system_one_adapter/_client.py)</sub>

- **[typesafe-sdk (Python)](https://github.com/typesafe-ai/typesafe-sdk-python)** ⭐<br>
  The official Python client. Sync and async clients, retry policy with retry-after support, and Choice/Score/Noul helper classes.<br>
  <sub>`SDK` · ★100+ · `Py` · `choice` · `score` · `noul` · [call site](https://github.com/typesafe-ai/typesafe-sdk-python/blob/HEAD/src/typesafe_sdk/_core/client/aio/client.py), read 2026-09-22</sub>

- **[API reference](https://docs.typesafe.ai/api)** ⭐<br>
  POST /v1/systemone request and response shapes for the core Choice, Score and Noul questions, plus request validation and HTTP error handling.<br>
  <sub>`Official docs` · `sh` · `Py` · `TS`</sub>

- **[Models, pricing and limits](https://docs.typesafe.ai/models)** ⭐<br>
  Native Jev 1.16/1.14/1.13 IDs, aliases, pricing and limits: $0.042/Mtok input, free output, 64k tokens per request and 32k per question by default. Text is the default; images and 262k long context require experimental opt-ins.<br>
  <sub>`Official docs` · `sh` · `Py` · `TS`</sub>

- **[Primitives: Choice, Score, Noul](https://docs.typesafe.ai/primitives)** ⭐<br>
  How to choose and combine the core Choice, Score and Noul question types and define their criteria. Choice supports up to 255 options and Score 2-10 levels.<br>
  <sub>`Official docs` · `Py` · `TS` · `choice` · `score` · `noul`</sub>

- **[Introducing System One models and Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev)** ⭐<br>
  The launch post: what a System One model is, why decisions were split from generation, and the vendor's latency and cost claims.<br>
  <sub>`Article` · Diogo Almeida</sub>

  **Caveats:** `vendor numbers`

- **[Jev 1.13 known limitations](https://docs.typesafe.ai/model-jaggedness/jev-1.13)** ⭐<br>
  The vendor's Jev 1.13 limitations: literal reading, arithmetic and counting, date comparison, indirection, large noisy states and adversarial content.<br>
  <sub>`Official docs`</sub>

</details>

**10 of 607** shown · [all 607 on one page →](docs/by-pattern/overview.md) · [filter on the site](https://kydlikebtc.github.io/awesome-jev/?p=overview&lang=en)

#### Not yet indexed by pattern

**133** of these rows are projects or plugins with code. `overview` is also where the keyword rules put a description they could not place, and nobody has recorded reading these rows against the patterns (`patterns_reviewed`), so they are listed apart: [at the end of the Overview page](docs/by-pattern/overview.md#unindexed), [on the site](https://kydlikebtc.github.io/awesome-jev/?p=overview&lang=en), and in the [review queue](docs/review-queue.md#unsorted-overview) with the rules' suggestion.

<sub>[↑ Pattern index](#pattern-index)</sub>

## By resource kind

The same rows grouped by what you will find when you open the link.

| Kind | Examples | What you will find |
| --- | ---: | --- |
| **Official docs** | **31** | Vendor documentation, cookbooks and pattern pages. |
| **SDK** | **176** | Client libraries, official and community. |
| **Integration** | **69** | A gateway, framework or platform route to the model. |
| **Snippet** | **4** | Small runnable examples in this repository. |
| **Project** | **980** | An application or library that calls Jev in anger. |
| **Plugin** | **445** | Editor, agent and MCP integrations you can install. |
| **Tutorial** | **39** | Step-by-step material with code. |
| **Case study** | **3** | An account of running it in production. |
| **Benchmark** | **136** | Measurement. Check whether it is independent or vendor-reported. |
| **Article** | **17** | Explainers, analysis and launch coverage. |
| **Video** | **3** | Walkthroughs and reviews. |
| **Discussion** | **2** | Threads worth reading, including the sceptical ones. |
| **Jev-like alternative** | **157** | Independent reimplementations. These do NOT call Jev. |

## Also in this repo

The parts that are not the catalog.

<details>
<summary><b>Preview the searchable catalogue</b></summary>

<a href="https://kydlikebtc.github.io/awesome-jev/?lang=en"><img src="https://kydlikebtc.github.io/awesome-jev/img/site-en.png?v=a435882ca65b14c3" alt="Searchable Jev catalogue with curated paths, filters, dated source evidence and entry cards" width="760"></a>

<sub>Filter by clicking a bar. Two more views: <a href="https://kydlikebtc.github.io/awesome-jev/?view=prims">primitives</a> · <a href="https://kydlikebtc.github.io/awesome-jev/?view=compat">compatibility</a>. Every filter and entry is a shareable URL. Also as plain pages: <a href="https://kydlikebtc.github.io/awesome-jev/patterns/">one per pattern</a> · <a href="https://kydlikebtc.github.io/awesome-jev/new.html">what's new each week</a> (<a href="https://kydlikebtc.github.io/awesome-jev/feed.xml">Atom feed</a>). Products with code also launch on <a href="https://kydlikebtc.github.io/awesome-jev/launches.html">the weekly launch board</a> (<a href="docs/launches.md">how it works</a>).</sub>

</details>

| File | What it is |
| --- | --- |
| [`docs/patterns.md`](docs/patterns.md) | Every pattern defined, each with an explicit *when NOT to use this*. |
| [`docs/compatibility.md`](docs/compatibility.md) | Model string, field names, request shape, endpoint and env var differ per platform. This is that table. |
| [`docs/vetting.md`](docs/vetting.md) | What to check before trusting a row, and the one mistake most people make. |
| [`docs/status.md`](docs/status.md) | What week one of this ecosystem actually looked like, gaps included. |
| [`docs/shape.md`](docs/shape.md) | The catalogue as a dataset: languages, how rows reach Jev, star bands by kind, languages by pattern. |
| [`docs/method.md`](docs/method.md) | How the catalog was built, what was excluded, and where it is weakest. |
| [`docs/sources.md`](docs/sources.md) | Where every row came from, and the licence position. |
| [`examples/`](examples/) | Four runnable examples. One deliberately leaves the threshold policy to you. |
| [`schema/entry.schema.json`](schema/entry.schema.json) | What a catalog entry may contain. |
| [`.claude-plugin/`](.claude-plugin/) | Install the skill and the MCP server together in Claude Code: `/plugin marketplace add kydlikebtc/awesome-jev`, then `/plugin install awesome-jev@awesome-jev`. |
| [`src/awesome_jev_mcp/`](src/awesome_jev_mcp/) | An MCP server, so an agent can query the catalogue instead of reading it. Caveats travel with every result, and so does how current the data is. |
| [`skills/awesome-jev/`](skills/awesome-jev/) | An agent skill: the facts that generated Jev code most often gets wrong, and the design rules worth following. |
| [`scripts/verify_claims.py`](scripts/verify_claims.py) | Re-reads every cited call site weekly, so a primitive claim is checkable rather than asserted. |
| [`scripts/refresh_metadata.py`](scripts/refresh_metadata.py) | Re-reads stars, licences and archive status from the GitHub API and opens a PR. |

`skills/awesome-jev/` complements TypeSafe's own agent skill, [typesafe-ai/skills](https://github.com/typesafe-ai/skills) ([its row](https://kydlikebtc.github.io/awesome-jev/?lang=en#typesafe-skills-repo)), rather than replacing it: for the API contract and for designing questions, that skill and the live docs it reads are the reference; this one adds what the public ecosystem shows — worked examples and their caveats, platform differences, and independent and negative results.

## What is verified, and what is not

- **Link checks** — 2046 rows carry an HTTP 2xx response and a `checked` date; 16 carry no dated success record. Dates vary by row and a past success does not guarantee availability today. Stars and licences are repository metadata snapshots.

- **Source and code review** — `evidence.path` cites the file read, `evidence.read_on` records the reported review date, `evidence.model_read_on` a model's reading, shown apart, and `evidence_none` explains missing file evidence. Reading a call site is separate from running it. Summaries include source descriptions and machine translations; see the [method and its limits](docs/method.md).

- **Whose words the summaries are** — 720 summaries are the linked project's own GitHub description, word for word, and are marked *(upstream description)*; 32 are marked *(earlier upstream description)*: taken from one that no longer reads the same. Those words are their authors'. 11 summaries are marked as written for this catalogue by a person, 989 were written for it by a model and are marked *(written by a model)*, and 310 carry no record either way. The weekly refresh compares each summary with its repository's description and labels a match; only a person marks a summary as a person's.

- **Who wrote the Chinese** — 190 of 2062 rows have a Chinese summary a person wrote; a model translated the other 1872, and each of those carries `zh_machine` and is marked *(机翻)* in the Chinese README, on the Chinese pattern pages and in the site's Chinese view. The [translation queue](docs/zh-queue.md) lists machine translations for a person to replace: every one on the most-starred rows, then, most-starred first, others flagged by at least one of three text signals a script computes (much shorter than the English, a number from the English missing, mostly ASCII). A signal is a comparison, not a verdict on a translation, and no row in the READMEs, the pattern pages or the site shows one. To take some, see [Claim a translation](CONTRIBUTING.md#claim-a-translation); only a translation of your own takes `zh_machine` off.

- **Call-site text checks** — 1821 rows record in `evidence` a file where the project calls Jev, and strings matched in it. Another 152 record a file that shows a project speaking Jev's request shape rather than building on Jev (every `alternative`, whether it serves that shape or sends Jev the same request to compare, and adapters backed by other models), and 2 only an example the project ships; `evidence.kind` says which. The weekly [claims job](https://github.com/kydlikebtc/awesome-jev/actions/workflows/claims.yml) checks that those strings remain on the default branch and reports missing text or files. These counts measure recorded evidence, **not latest CI passes**. A text match does not prove that a call executes, the API is compatible, or the result is correct. Citations a script marks for a person to re-read are listed in the [review queue](docs/review-queue.md).

- **Which primitives** — 106 rows name in `question_types` the primitives a person read the code calling, and 738 more the primitives a model read there, on rows whose call site only a model has read (`evidence.model_read_on`). Apart from those, 1185 rows carry `primitives_seen`, a machine text signal: the weekly refresh found a primitive's request or answer shape (`"type": "choice"`, `Noul(`, `.noul`) in the one file the row cites. A shape in a file is not a call, and 658 of those rows carry no `question_types`, so the signal is all that is recorded about their primitives. No filter, count or rule here reads the signal as a primitive claim.

- **Runtime and performance not independently tested here** — treat every catalogue entry as untested by this repository, including entries without `code-untested`. Linked benchmarks describe their authors' measurements; this catalogue has not reproduced them. Repository build checks and package smoke tests do not exercise those integrations or the live Jev API, and inclusion is not a security review.


### What the tags mean

| Tag | Means |
| --- | --- |
| `not Jev itself` | Does not call Jev at all. A compatible API does not imply compatible calibration, so thresholds do not transfer. |
| `shadow mode` | Wired in but deliberately inert — nothing it returns reaches a user-visible decision. |
| `early access` | Needs waitlist access to run. |
| `code untested` | The code was read, not executed. |
| `one commit` | The default branch had one commit when the weekly refresh last asked GitHub; the refresh adds and removes this flag. |
| `no licence` | No LICENSE file, whatever a README badge claims. A blocker for reuse. |
| `3rd-party key` | Needs a key for a service other than TypeSafe. |
| `vendor numbers` | Repeats the vendor's own benchmarks rather than an independent measurement. |
| `unverified claims` | Makes measurement claims that could not be checked. |
| `AI-written` | Reads as machine-generated content. |
| `marketing` | Published to sell something as much as to explain. |
| `paywall` | Behind a paywall or a metered reader. |
| `archived` | Development has visibly stopped. |
| `self-submitted` | Proposed by the project's own author or maintainer. Discloses a relationship; it is not a judgement of quality. |
| `measured, not adopted` | The project's own author measured Jev for this use and concluded against it: they did not adopt it, or removed it. The author's conclusion, not reproduced here; read it before the positive examples. A benchmark row records the same in measurement.direction (unfavourable) instead. |

### Retired links

Links that stopped resolving, kept so a dead reference stays searchable instead of vanishing.

| Example | Why |
| --- | --- |
| a3m-router | Retired 2026-12-10: the file the row cited (dist/routing/jev/remote.d.ts) went with its dist build; the remote backend in src/routing/jev/remote.ts now posts to a /v1/decide route that is not Jev's and, by its own router's comment, has no production call sites, routing runs on its own small local model, and no code file calls Jev (searched 2026-12-10). Kept here so the reference stays searchable. |
| Ardana | Retired 2026-12-03: the repository has not resolved in any weekly check since 2026-11-23 (last on 2026-12-03) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| bluenoise | Retired 2026-12-17: the AI detector no longer has a TypeSafe provider; it now sends replies to an OpenAI-compatible endpoint and model that the user enters, neither set by default, and in its code only a legacy-storage test still names TypeSafe (searched 2026-12-17). Kept here so the reference stays searchable. |
| browserclaw | Retired 2026-11-26: the Jev client the row cited (app/native-server/src/jev/jev-client.ts) is gone, Jev now appears only in its research notes and archived reviews, and no code file on its default branch calls Jev any more (searched 2026-11-26). Kept here so the reference stays searchable. |
| cartshield | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| Cheshi | Retired 2026-11-19: the TypeSafe connection the row cited is gone, its tests now check that Settings and the history tools no longer mention TypeSafe or Jev, and no code file on its default branch calls Jev any more (searched 2026-11-19). Kept here so the reference stays searchable. |
| Claude Code Trace | Retired 2026-12-17: the repository has not resolved in any weekly check since 2026-12-07 (last on 2026-12-16) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| datajev | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-09-29 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| decisions-judge-mcp | Retired 2026-12-17: its 2.0.0 release on 2026-12-12 removed the TypeSafe provider the row cited (providers/typesafe-api.mjs); the judge now asks only Cloudflare's Clef model, which is not Jev, rejects any other model name, and no code file calls Jev any more (searched 2026-12-17). Kept here so the reference stays searchable. |
| eliza | Retired 2026-11-05: the TypeSafe service the row cited is gone, and no file on the default branch (develop) calls Jev or names TypeSafe any more (searched 2026-11-05); its claim had failed in every weekly check since 2026-10-06. Kept here so the reference stays searchable. |
| grok-bot-jev | Retired 2026-12-03: the repository has not resolved in any weekly check since 2026-11-23 (last on 2026-12-03) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| harnessjudge | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| hiresignal | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| Jev Advisor Gateway | Retired 2026-12-17: the repository has not resolved in any weekly check since 2026-12-07 (last on 2026-12-16) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| JEV AgentNetwork | Retired 2026-12-10: the repository has not resolved in any weekly check since 2026-11-30 (last on 2026-12-09) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| JEV Shield | Retired 2026-12-17: the repository's address now leads to JamesANZ/learn-solidity-with-examples, a set of Solidity examples last changed in 2022; the Jev client the row cited (src/jev/client.ts) is gone and no file there names Jev or TypeSafe (searched 2026-12-17). Kept here so the reference stays searchable. |
| jev-atlas | Retired 2026-09-24: the repository returns 404 on both the API and the web while its owner's account still exists — deleted or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-block-android-ad | Retired 2026-11-05: the app now classifies messages with a Laya model on the device; its README (2026-10-16) says the TypeSafe backend, the Jev API settings and the API key were removed, and no file on its default branch calls Jev (searched 2026-11-05). Kept here so the reference stays searchable. |
| jev-browse | Retired 2026-11-05: the repository has not resolved in any weekly check since 2026-10-26 (last on 2026-11-04) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-curate | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-10-13 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-flash-router | Retired 2026-12-24: the repository has not resolved in any weekly check since 2026-12-14 (last on 2026-12-23) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-git | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-10-13 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-issue-radar | Retired 2026-11-19: the repository has not resolved in any weekly check since 2026-11-09 (last on 2026-11-16) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| Jev-LCT | Retired 2026-11-19: the repository has not resolved in any weekly check since 2026-11-09 (last on 2026-11-16) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-mac-voice | Retired 2026-09-24: the repository returns 404 on both the API and the web while its owner's account still exists — deleted or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-reviewer | Retired 2026-10-29: the repository has not resolved in any weekly check since 2026-10-19 (last on 2026-10-28) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-runtime-security | Retired 2026-11-05: the repository has not resolved in any weekly check since 2026-10-26 (last on 2026-11-04) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-scout | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-10-13 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-screen-mcp | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-09-29 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-seo | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-10-13 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-skills | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-10-06 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-superpowers | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-10-13 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-system-one | Retired 2026-11-26: the repository has not resolved in any weekly check since 2026-11-16 (last on 2026-11-25) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jev-usecases | Retired 2026-11-26: the repository has not resolved in any weekly check since 2026-11-16 (last on 2026-11-25) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jevchess | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| jevplay | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| JevRev | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-10-13 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| lanebreak | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| Lichen | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| mcpmatch | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| muse-jev-playbook | Retired 2026-12-03: the repository has not resolved in any weekly check since 2026-11-23 (last on 2026-12-03) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| omg.dev | Retired 2026-11-12: the Jev decision layer of its mobile end-to-end tests went with the mobile/ folder, and no code file on its default branch names Jev, TypeSafe or /v1/systemone any more (searched 2026-11-12). Kept here so the reference stays searchable. |
| pi-fast-jev-compaction | Retired 2026-12-10: the repository has not resolved in any weekly check since 2026-11-30 (last on 2026-12-09) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| Prism | Retired 2026-12-17: the decision service the row cited (engine/jev-service.ts) is now engine/systemone-service.ts, which asks Cloudflare's Clef-2 model, not Jev; the Jev address, model and TypeSafe keys were deleted from its configuration, and no code file calls Jev any more (searched 2026-12-17). Kept here so the reference stays searchable. |
| pulselane | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| rh-guard | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-10-13 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| Roboglot | Retired 2026-12-24: Roboglot 0.37.0 (2026-12-17) removed its decision models, Jev among them, with the stepper and the decision extras; the file the row cited (roboglot/agent/decision/systemone.py) is gone and no code file calls Jev any more (searched 2026-12-24). Kept here so the reference stays searchable. |
| spendbrake | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| swarmrouter | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| third-hand | Retired 2026-12-10: the repository is now shhivv/hench, a concierge that thinks with Claude; the Jev client the row cited (Sources/ThirdHand/JevClient.swift) is gone, and no file on its default branch names Jev or TypeSafe any more (searched 2026-12-10). Kept here so the reference stays searchable. |
| toolgate | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| TradingAgents | Retired 2026-11-26: the Sentiment Analyst's post screen the row cited (tradingagents/agents/post_screen.py) is gone, no file on its default branch names Jev or TypeSafe any more, and no code file calls Jev (searched 2026-11-26). Kept here so the reference stays searchable. |
| transcript-lens | Retired 2026-11-26: the repository has not resolved in any weekly check since 2026-11-16 (last on 2026-11-25) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| trustgate | Retired 2026-11-12: the repository has not resolved in any weekly check since 2026-11-02 (last on 2026-11-11) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| typesafe-oracles | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-09-29 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |
| zerosweep | Retired 2026-10-24: the repository has not resolved in any weekly refresh since 2026-09-29 (last on 2026-10-21) — deleted, renamed without a redirect, or made private. Kept here so the reference stays searchable. `HTTP 404` |

## Machine-readable data

One entry per example, validated against a JSON Schema on every push.

| File | What it is |
| --- | --- |
| [`catalog.json`](https://raw.githubusercontent.com/kydlikebtc/awesome-jev/main/catalog.json) | 2062 entries |
| [`retired.json`](https://raw.githubusercontent.com/kydlikebtc/awesome-jev/main/retired.json) | 56 retired |
| [`compat.json`](https://raw.githubusercontent.com/kydlikebtc/awesome-jev/main/compat.json) | The platform matrix behind `docs/compatibility.md` |
| [`patterns.json`](https://raw.githubusercontent.com/kydlikebtc/awesome-jev/main/patterns.json) | The decision taxonomy both generators and the MCP server read |
| [`collections.json`](https://raw.githubusercontent.com/kydlikebtc/awesome-jev/main/collections.json) | Bilingual editorial paths, selection reasons and limitations |
| [`schema/entry.schema.json`](https://raw.githubusercontent.com/kydlikebtc/awesome-jev/main/schema/entry.schema.json) | One entry's shape |
| [`llms.txt`](https://raw.githubusercontent.com/kydlikebtc/awesome-jev/main/llms.txt) | For agents, with the caveats spelled out |

## Contributing and licence

Corrections take priority over additions — a wrong row costs more than a missing one. See [CONTRIBUTING.md](CONTRIBUTING.md); the bar is *could a reader act on this row without opening the link?*

Code in `scripts/`, `site/` and `examples/` is [MIT](LICENSE-MIT). Catalog metadata is [CC0-1.0](LICENSE-CC0), with a per-row `license` field. Linked works keep their own licences — `repo_license` records what each declares. Summaries marked *(upstream description)* or *(earlier upstream description)* are the linked projects' own words, which that dedication does not cover ([sources and licences](docs/sources.md#licences)).

**Maintenance checks:** [![lint](https://github.com/kydlikebtc/awesome-jev/actions/workflows/lint.yml/badge.svg?branch=main)](https://github.com/kydlikebtc/awesome-jev/actions/workflows/lint.yml) · [Scheduled link checks](https://github.com/kydlikebtc/awesome-jev/actions/workflows/links.yml) · [Call-site text checks](https://github.com/kydlikebtc/awesome-jev/actions/workflows/claims.yml)

---

**awesome-jev Launches** · over the Jev Decision Atlas · [↑ Back to top](#top) · [中文](README.zh-CN.md)
