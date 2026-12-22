<!-- Written by scripts/build_shape.py from catalog.json, compat.json, patterns.json, the entry schema and history/. Edit those, not this file. -->

# The catalogue's shape

<sub>[awesome-jev](../README.md) · [中文](shape.zh-CN.md)</sub>

Counts that describe this catalogue as a dataset, regenerated from `catalog.json` whenever it changes; the newest link check behind them is dated **2026-12-16**. They describe what the catalogue holds, which is what reached it through the sibling directories, this repository's discovery and its contributors, not the ecosystem at large. A star band is a popularity signal, not a quality verdict, and nothing here was run or reproduced by this repository. `python3 scripts/counts.py` prints the same numbers as text; the headline figures are on [the status page](status.md).

## Evidence by decision pattern

What the catalogue records about the rows filed under each pattern: reports counted, not a verdict. A row counts in every column that applies and under every pattern it is filed under. **Official documentation** is TypeSafe AI's own documentation pages (`kind: official-docs`). **Call site**, **wire shape** and **example only** count rows citing a file, by what `evidence.kind` records it shows: where the project calls Jev; a file speaking Jev's request shape rather than building on Jev; only an example the project ships. **Independent reports** are benchmark rows not flagged `vendor-reported`: their authors' measurements, not reproduced by this repository. **Negative results** are rows whose own author measured Jev for the use and concluded against it (author-stated; [listed on the status page](status.md#negative-results)). **No file cited** counts rows with no `evidence` (`evidence_none` may say why). The MCP server's `list_patterns` and each pattern's page give the same numbers.

| Pattern | Rows | Official documentation | Call site | Wire shape | Example only | Independent reports | Negative results | No file cited |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Tool selection](by-pattern/tool-selection.md) | 368 | 3 | 356 | 7 | 0 | 16 | 2 | 5 |
| [Intent routing](by-pattern/intent-routing.md) | 87 | 3 | 75 | 0 | 1 | 5 | 0 | 11 |
| [Context compaction](by-pattern/context-compaction.md) | 76 | 0 | 76 | 0 | 0 | 2 | 2 | 0 |
| [Safety gating](by-pattern/safety-gating.md) | 257 | 2 | 248 | 5 | 0 | 18 | 0 | 4 |
| [Output validation](by-pattern/output-validation.md) | 246 | 2 | 241 | 1 | 0 | 16 | 1 | 4 |
| [Retry control](by-pattern/retry-control.md) | 16 | 0 | 15 | 1 | 0 | 0 | 0 | 0 |
| [Human escalation](by-pattern/human-escalation.md) | 147 | 7 | 132 | 5 | 0 | 11 | 1 | 10 |
| [Model routing](by-pattern/model-routing.md) | 153 | 2 | 142 | 3 | 2 | 0 | 1 | 6 |
| [Speculative fan-out](by-pattern/fan-out.md) | 67 | 3 | 58 | 1 | 1 | 2 | 0 | 7 |
| [Search & ranking](by-pattern/search-ranking.md) | 149 | 3 | 145 | 0 | 0 | 8 | 3 | 4 |
| [Structured extraction](by-pattern/data-extraction.md) | 54 | 4 | 50 | 0 | 0 | 4 | 0 | 4 |
| [Classification](by-pattern/classification.md) | 345 | 4 | 333 | 3 | 0 | 36 | 2 | 9 |
| [ML feature extraction](by-pattern/feature-extraction.md) | 11 | 1 | 10 | 0 | 0 | 0 | 0 | 1 |
| [Document triage](by-pattern/document-triage.md) | 31 | 0 | 30 | 0 | 0 | 4 | 0 | 1 |
| [Support triage](by-pattern/support-triage.md) | 33 | 1 | 28 | 0 | 0 | 3 | 0 | 5 |
| [Content scoring](by-pattern/content-scoring.md) | 264 | 2 | 255 | 5 | 0 | 15 | 1 | 4 |
| [Recommendation](by-pattern/recommendation.md) | 10 | 0 | 10 | 0 | 0 | 1 | 0 | 0 |
| [Overview](by-pattern/overview.md) | 612 | 6 | 446 | 126 | 0 | 37 | 0 | 40 |

37 independent reports are filed under `overview` and no other pattern, so this table cannot count them for the decision they measured until a person files them under it.

## Languages

Rows recording each language (`languages`; a row may record several). 34 rows record none.

| Language | Rows |
| --- | --- |
| `python` | 842 |
| `typescript` | 638 |
| `javascript` | 235 |
| `rust` | 89 |
| `go` | 82 |
| `swift` | 23 |
| `java` | 21 |
| `csharp` | 18 |
| `php` | 16 |
| `ruby` | 15 |
| `kotlin` | 13 |
| `shell` | 12 |
| `cpp` | 10 |
| `elixir` | 10 |
| `c` | 6 |
| `scala` | 5 |
| `lua` | 2 |
| `pascal` | 2 |
| `haskell` | 1 |

## How rows reach Jev

`platforms` records how a row reaches Jev. Discovery does not tag it: `scripts/discover_candidates.py` and the drafts it writes leave the field to the person adding a row, and `typesafe-api` is what a row records when nobody named another route. So the first group below counts that default at least as much as a finding: a row that reaches Jev through a pass-through may record `typesafe-api` alone ([compatibility](compatibility.md)). Each row counts in exactly one group.

| Group | Rows |
| --- | --- |
| `typesafe-api` and nothing else | 1437 |
| At least one value another surface in [the compatibility table](compatibility.md) stands for (a gateway, SDK or framework), and not `self-hosted` | 267 |
| Besides `typesafe-api`, only values no compatibility surface stands for (a host, tool or framework the example runs in, or a route that table does not describe), and not `self-hosted` | 166 |
| `self-hosted`, whatever else is recorded | 136 |
| No value recorded | 30 |

Every value rows record, with the compatibility surfaces that stand for it:

| Value | Compatibility surface | Rows |
| --- | --- | --- |
| `typesafe-api` | `typesafe-native` | 1764 |
| `openrouter` | `openrouter` | 184 |
| `self-hosted` | — | 136 |
| `claude-code` | — | 124 |
| `vercel-ai-gateway` | `vercel-eval`, `vercel-compat` | 87 |
| `mcp` | — | 85 |
| `cloudflare-workers-ai` | `cloudflare` | 20 |
| `opencode-zen` | — | 13 |
| `vercel-ai-sdk` | `vercel-eval`, `ai-sdk-direct` | 13 |
| `github` | — | 11 |
| `langchain` | `langchain` | 8 |
| `jevai-org` | — | 4 |
| `postgresql` | — | 4 |
| `pydantic-ai` | `pydantic-ai` | 4 |
| `discord` | — | 3 |
| `litellm` | `litellm` | 3 |
| `aimlapi` | `aimlapi` | 2 |
| `effect` | — | 2 |
| `ruby-llm` | — | 2 |
| `spring-ai` | — | 2 |
| `airflow` | — | 1 |
| `autogpt` | — | 1 |
| `bifrost` | `bifrost` | 1 |
| `composio` | — | 1 |
| `kiln` | — | 1 |
| `lancedb` | — | 1 |
| `langfuse` | — | 1 |
| `netlify` | `netlify` | 1 |
| `opik` | — | 1 |
| `rig` | `rig` | 1 |

## Licences

The licences the linked repositories declare are counted on [the sources page](sources.md#licences), beside what this repository's own licence covers.

## Stars by kind

Rows of each kind per star band, from GitHub's count at the last weekly refresh; a row without a repository has no count. The median is the band of the middle row (the lower of two). A band is a popularity signal, not a quality verdict, and says nothing about upkeep.

| Kind | Rows | With a star count | under 10 | ★10+ | ★100+ | ★1k+ | ★10k+ | ★100k+ | Median band |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Official docs (`official-docs`) | 31 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | ★1k+ |
| Integration (`integration`) | 68 | 46 | 25 | 10 | 1 | 4 | 5 | 1 | under 10 |
| Project (`project`) | 974 | 940 | 525 | 264 | 107 | 23 | 19 | 2 | under 10 |
| Plugin (`plugin`) | 438 | 415 | 245 | 128 | 36 | 5 | 1 | 0 | under 10 |
| SDK (`sdk`) | 174 | 169 | 130 | 29 | 7 | 2 | 1 | 0 | under 10 |
| Snippet (`snippet`) | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| Tutorial (`tutorial`) | 37 | 29 | 13 | 12 | 2 | 2 | 0 | 0 | ★10+ |
| Article (`article`) | 17 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | under 10 |
| Video (`video`) | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| Case study (`case-study`) | 3 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | under 10 |
| Benchmark (`benchmark`) | 135 | 125 | 86 | 28 | 7 | 2 | 1 | 1 | under 10 |
| Discussion (`discussion`) | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| Jev-like alternative (`alternative`) | 150 | 146 | 31 | 66 | 35 | 12 | 2 | 0 | ★10+ |

## Languages by decision pattern

Rows per pattern recording each of the 6 most recorded languages; the rest share one column. A row recording two languages counts in both, and a row filed under two patterns counts in both.

| Pattern | `python` | `typescript` | `javascript` | `rust` | `go` | `swift` | Other languages |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Tool selection](by-pattern/tool-selection.md) | 155 | 137 | 59 | 8 | 5 | 7 | 3 |
| [Intent routing](by-pattern/intent-routing.md) | 42 | 29 | 6 | 1 | 2 | 2 | 5 |
| [Context compaction](by-pattern/context-compaction.md) | 20 | 41 | 9 | 3 | 3 | 0 | 0 |
| [Safety gating](by-pattern/safety-gating.md) | 90 | 103 | 39 | 8 | 12 | 1 | 7 |
| [Output validation](by-pattern/output-validation.md) | 93 | 93 | 32 | 12 | 9 | 1 | 5 |
| [Retry control](by-pattern/retry-control.md) | 5 | 7 | 1 | 1 | 0 | 1 | 1 |
| [Human escalation](by-pattern/human-escalation.md) | 71 | 50 | 10 | 5 | 5 | 0 | 5 |
| [Model routing](by-pattern/model-routing.md) | 46 | 75 | 21 | 7 | 4 | 1 | 1 |
| [Speculative fan-out](by-pattern/fan-out.md) | 32 | 23 | 12 | 2 | 1 | 1 | 5 |
| [Search & ranking](by-pattern/search-ranking.md) | 63 | 46 | 15 | 12 | 8 | 1 | 6 |
| [Structured extraction](by-pattern/data-extraction.md) | 27 | 16 | 9 | 0 | 0 | 0 | 2 |
| [Classification](by-pattern/classification.md) | 146 | 102 | 51 | 10 | 6 | 1 | 27 |
| [ML feature extraction](by-pattern/feature-extraction.md) | 6 | 2 | 2 | 0 | 0 | 0 | 1 |
| [Document triage](by-pattern/document-triage.md) | 12 | 7 | 8 | 2 | 1 | 0 | 0 |
| [Support triage](by-pattern/support-triage.md) | 20 | 8 | 2 | 0 | 1 | 0 | 4 |
| [Content scoring](by-pattern/content-scoring.md) | 119 | 86 | 38 | 7 | 3 | 3 | 12 |
| [Recommendation](by-pattern/recommendation.md) | 5 | 5 | 0 | 0 | 0 | 0 | 0 |
| [Overview](by-pattern/overview.md) | 262 | 126 | 42 | 40 | 42 | 10 | 83 |

## Patterns filed together

674 rows are filed under more than one pattern. The 10 pairs most often filed on the same row:

| Patterns | Rows |
| --- | --- |
| [Classification](by-pattern/classification.md) + [Content scoring](by-pattern/content-scoring.md) | 77 |
| [Safety gating](by-pattern/safety-gating.md) + [Output validation](by-pattern/output-validation.md) | 66 |
| [Safety gating](by-pattern/safety-gating.md) + [Classification](by-pattern/classification.md) | 53 |
| [Tool selection](by-pattern/tool-selection.md) + [Safety gating](by-pattern/safety-gating.md) | 48 |
| [Human escalation](by-pattern/human-escalation.md) + [Classification](by-pattern/classification.md) | 43 |
| [Tool selection](by-pattern/tool-selection.md) + [Output validation](by-pattern/output-validation.md) | 39 |
| [Safety gating](by-pattern/safety-gating.md) + [Human escalation](by-pattern/human-escalation.md) | 38 |
| [Output validation](by-pattern/output-validation.md) + [Content scoring](by-pattern/content-scoring.md) | 35 |
| [Safety gating](by-pattern/safety-gating.md) + [Model routing](by-pattern/model-routing.md) | 32 |
| [Safety gating](by-pattern/safety-gating.md) + [Content scoring](by-pattern/content-scoring.md) | 31 |

## Authors

1920 rows name an author; they name 1748 different ones, compared by display name without regard to case. 1616 of them have one row here, 103 two, and 29 three or more; the most any one author has is 6. No author is named on this page: it shows how concentrated the catalogue is, not who contributes to it.

## Over time

The catalogue's counts at each weekly refresh, from the snapshots in `history/` (generated data, never a source): 11 since 2026-09-30, the newest 11 shown. A count is what was catalogued on that day, not how the ecosystem grew; a dash is a count that snapshot did not record. Candidates to read is the discovery queue's "To read" (issue #14), recorded since 2026-10-30: when it grows, drafting is behind discovery.

| Snapshot | Entries | With code | Rows citing a call site | Independent reports | Negative results | Alternatives | No licence declared | Candidates to read |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-09-30 | 1210 | 1182 | 1076 | 71 | 5 | 58 | 198 | — |
| 2026-10-08 | 1214 | 1185 | 1078 | 71 | 5 | 59 | 197 | — |
| 2026-10-14 | 1217 | 1186 | 1079 | 72 | 5 | 59 | 196 | — |
| 2026-10-21 | 1218 | 1187 | 1079 | 72 | 5 | 60 | 194 | — |
| 2026-10-28 | 1265 | 1233 | 1107 | 72 | 5 | 78 | 192 | — |
| 2026-11-04 | 1370 | 1338 | 1192 | 78 | 5 | 97 | 205 | 444 |
| 2026-11-11 | 1483 | 1451 | 1287 | 90 | 5 | 114 | 214 | 443 |
| 2026-11-25 | 1668 | 1636 | 1460 | 105 | 6 | 125 | 226 | 430 |
| 2026-12-03 | 1763 | 1731 | 1548 | 109 | 6 | 132 | 236 | 375 |
| 2026-12-09 | 1860 | 1828 | 1633 | 112 | 6 | 144 | 246 | 352 |
| 2026-12-16 | 1956 | 1924 | 1725 | 119 | 6 | 148 | 260 | 321 |

---

Generated by `scripts/build_shape.py` from `catalog.json`, `compat.json`, `patterns.json`, the entry schema and the snapshots in `history/`; edit those, not this page.
