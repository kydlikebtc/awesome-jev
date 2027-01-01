# Recommendation

<sub>[awesome-jev](../../README.md) · [中文](recommendation.zh-CN.md)</sub>

_Choose what to surface next, fast enough for a live conversation._

Every catalogued example of this decision — 15 of them. The same rows, with caveats, are in [the index](../../README.md#recommendation); [the site](https://kydlikebtc.github.io/awesome-jev/?p=recommendation&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#recommendation): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 0 · call site 15 · wire shape 0 · example only 0 · independent reports 1 · negative results 0 · no file cited 0. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

The catalogue files nothing TypeSafe AI publishes under this pattern.

## Examples in this repository

This repository ships no example of this pattern; [`examples/`](../../examples/) has the ones it does.

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

- **[call-coach-ai](https://github.com/ZeroGold/call-coach-ai)** — Jev powered call coach <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · zerogold · `TS` · call site [`lib/coach.mjs`](https://github.com/ZeroGold/call-coach-ai/blob/HEAD/lib/coach.mjs), read by a model 2026-11-05</sub>

- **[Jev Internal Links](https://github.com/NicoSKOOL/jev-internal-links)** — Claude Code skill that finds missing internal links: it crawls a sitemap, shortlists four related pages per paragraph with a local model, then asks Jev which page is the reader's most useful next step or none, whether the paragraph needs a link, which phrase can carry it and where the reader is. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · NicoSKOOL · `Py` · `choice` · `noul` · call site [`scripts/score.py`](https://github.com/NicoSKOOL/jev-internal-links/blob/HEAD/scripts/score.py), read by a model 2026-11-27</sub>

- **[jev-linkmap](https://github.com/stas4000/jev-linkmap)** — Rebuilds a website's internal links: code crawls the site and shortlists 15 similar pages per page with anchor phrases already in its copy, then one Jev request per page asks, for each target, whether to link (yes/no) and which phrase is the anchor (choice). <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · stas4000 · `Py` · `noul` · `choice` · call site [`jev_linkmap/jev.py`](https://github.com/stas4000/jev-linkmap/blob/HEAD/jev_linkmap/jev.py), read by a model 2026-11-01</sub>

- **[jev-trip](https://github.com/liaoyuhua/jev-trip)** — Two Minds, One Trip. https://jev-trip.vercel.app/ <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · liaoyuhua · `TS` · call site [`lib/providers/jev.ts`](https://github.com/liaoyuhua/jev-trip/blob/HEAD/lib/providers/jev.ts), read 2026-09-24</sub>

- **[Sales Copilot](https://github.com/felipearian/playbook-sales-copilot)** — Copilot for sales calls: on every utterance it asks Jev about 37 questions in one request and updates the live probability of closing, the stage of the call and the next best play from a 15-move playbook with a suggested line. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · felipenunes07 · `Py` · `noul` · `choice` · `score` · call site [`copilot/jev_client.py`](https://github.com/felipearian/playbook-sales-copilot/blob/HEAD/copilot/jev_client.py), read by a model 2026-12-18 · ⚠ `no licence`</sub>

- **[1 Million Emojis](https://github.com/cwdx/1-million-emojis)** — A shared 1,000 × 1,000 emoji canvas where Jev paints next to people: after each stroke one request asks a choice of emoji-and-placement options and a noul on whether the stroke looks unfinished, through Vercel AI Gateway with TypeSafe direct as fallback. <sub>(written by a model)</sub>
  <sub>`Project` · cwdx · `TS` · `choice` · `noul` · call site [`packages/jev/src/index.ts`](https://github.com/cwdx/1-million-emojis/blob/HEAD/packages/jev/src/index.ts), read by a model 2026-10-24 · ⚠ `self-submitted`</sub>

- **[Apartment Hunter](https://github.com/itsmartinwho/apartment-hunter)** — Apartment search across StreetEasy and Zillow that ranks listings for the user: Jev scores photo qualities such as views, light, windows, renovation and space, and answers yes/no checks, feeding a ranking the user tunes with sliders. <sub>(written by a model)</sub>
  <sub>`Project` · itsmartinwho · `Py` · `score` · `noul` · call site [`apartment_hunter/jev.py`](https://github.com/itsmartinwho/apartment-hunter/blob/HEAD/apartment_hunter/jev.py), read by a model 2027-01-01</sub>

- **[arJev](https://github.com/harmoniqs/arJev)** — Reads each day's new arXiv papers in the categories you follow, ranks them against your Obsidian vault and sends the few worth reading with a reason; Jev is an advisory layer that judges the candidates, with the lexical ranking as fallback when Jev is missing or unsure. <sub>(written by a model)</sub>
  <sub>`Project` · harmoniqs · `Py` · `choice` · `noul` · call site [`src/arjev/jev.py`](https://github.com/harmoniqs/arJev/blob/HEAD/src/arjev/jev.py), read by a model 2026-12-27</sub>

- **[emoji-jev](https://github.com/colinmcdermott/emoji-jev)** — Emoji autocomplete at the speed of typing. TypeSafe AI Jev on a Whop-hosted TanStack Start app. <sub>(upstream description)</sub>
  <sub>`Project` · colinmcdermott · `TS` · call site [`src/jev.ts`](https://github.com/colinmcdermott/emoji-jev/blob/HEAD/src/jev.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Jev job-matching experiment](https://github.com/kaucap08/jev-job-matching)** — Experiment that matches 400 real job postings to 30 fictional résumés with Jev: each posting is one request with a score question per candidate on how well they fit and noul questions on job facts such as full-time, remote or location, checked against a hand-made answer key. <sub>(written by a model)</sub>
  <sub>`Benchmark` · kaucap08 · `Py` · `score` · `noul` · call site [`rodar_jev.py`](https://github.com/kaucap08/jev-job-matching/blob/HEAD/rodar_jev.py), read by a model 2026-12-05 · ⚠ `one commit`</sub>

- **[Jev X Sentiment Analysis](https://github.com/aikeluargalee-archive/jev-v8)** — Crypto market terminal: for a coin you pick it gathers price, volume, RSI, funding and open interest plus 50 to 1,000 tweets, and Jev returns a buy, sell, hold or take-profit decision and a data-quality grade as choice questions, shown as a card with entry, stop and target levels. <sub>(written by a model)</sub>
  <sub>`Project` · aikeluargalee-archive · `Py` · `choice` · call site [`app/services/typesafe_service.py`](https://github.com/aikeluargalee-archive/jev-v8/blob/HEAD/app/services/typesafe_service.py), read by a model 2026-12-23 · ⚠ `archived`</sub>

- **[Jevflix](https://github.com/ArielBubis/Jevflix)** — Movie recommender: FAISS and BM25 search narrow 4,800 films to a shortlist, Jev reads the request's constraints (runtime, no graphic content) for code to filter on, and one Jev choice over at most 250 candidates picks a film. If unsure, an LLM weighs the top five or asks one question. <sub>(written by a model)</sub>
  <sub>`Project` · arielbubis · `Py` · call site [`movie_rec/jev_client.py`](https://github.com/ArielBubis/Jevflix/blob/HEAD/movie_rec/jev_client.py), read 2026-09-24</sub>

- **[Mood Pixels](https://github.com/mahshid/mood-pixels)** — Small mood tracker: you pick one of five moods yourself or ask Jev to suggest one from your note with a choice question, plus whether to show a self-care nudge, and review the suggestion before saving. <sub>(written by a model)</sub>
  <sub>`Project` · mahshid · `TS` · `choice` · `noul` · call site [`src/app/api/jev/route.ts`](https://github.com/mahshid/mood-pixels/blob/HEAD/src/app/api/jev/route.ts), read by a model 2026-12-21</sub>

- **[Skillfeed](https://github.com/iikareem/skillfeed)** — Tech reading feed ranked to your skills: it pulls the day's writing from Hacker News, Dev.to, Hashnode and Lobsters and asks Jev one score question per article, from poor to excellent, on how well it matches a short summary of what you know, then sorts the feed by those scores. <sub>(written by a model)</sub>
  <sub>`Project` · iikareem · `TS` · `score` · call site [`src/evaluation/providers/vercel-gateway.ts`](https://github.com/iikareem/skillfeed/blob/HEAD/src/evaluation/providers/vercel-gateway.ts), read by a model 2026-11-23</sub>

- **[Wingman](https://github.com/chyiiiiiiiiiiii/jev-wingman)** — macOS menu-bar companion that reads the chat in front of you and suggests three replies: Jev decides what the message wants, whether it needs a reply, how soon, and which way of replying fits, then an LLM writes the replies; you pick one and press Enter yourself. <sub>(written by a model)</sub>
  <sub>`Project` · chyiiiiiiiiiiii · `Swift` · `choice` · `noul` · call site [`Sources/Wingman/Brain.swift`](https://github.com/chyiiiiiiiiiiii/jev-wingman/blob/HEAD/Sources/Wingman/Brain.swift), read by a model 2026-12-27</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
