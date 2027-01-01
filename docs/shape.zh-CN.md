<!-- Written by scripts/build_shape.py from catalog.json, compat.json, patterns.json, the entry schema and history/. Edit those, not this file. -->

# 目录的形状

<sub>[awesome-jev](../README.zh-CN.md) · [English](shape.md)</sub>

> 本页中文说明由模型撰写（机翻），未经人工审校。

把本目录当作一个数据集来描述的计数，每当 `catalog.json` 变化就重新生成；其背后最新一次链接检查的日期是 **2026-12-30**。这些数字描述的是目录收录了什么——即经由兄弟目录、本仓库的发现流程和贡献者进入目录的内容——而不是整个生态。star 区间是热度信号，不是质量结论；这里的一切都没有被本仓库运行或复现。`python3 scripts/counts.py` 以文本形式打印同样的数字；主要数字见[状态页](status.md)。

## 按决策模式看证据

目录对归入每个模式的行记录了什么：只是计数，不是结论。一行在所有适用的列里都计数，归入几个模式就在几个模式下计数。**官方文档**是 TypeSafe AI 自己的文档页（`kind: official-docs`）。**调用点**、**接口形态**和**仅示例**按 `evidence.kind` 记录的文件内容，统计引用了文件的行：项目调用 Jev 的位置；只采用了 Jev 的请求结构、并非基于 Jev 构建的文件；项目附带的示例。**独立报告**是没有标 `vendor-reported` 的基准测试行：测量是其作者的，未经本仓库复现。**负面结果**是作者本人为该用途测过 Jev、并得出不利于它的结论的行（作者自述；[在状态页列出](status.md#negative-results)）。**未引用文件**统计没有 `evidence` 的行（`evidence_none` 可能说明了原因）。MCP server 的 `list_patterns` 和每个模式的页面给出同样的数字。

| 模式 | 行数 | 官方文档 | 调用点 | 接口形态 | 仅示例 | 独立报告 | 负面结果 | 未引用文件 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [工具选择](by-pattern/tool-selection.zh-CN.md) | 395 | 3 | 383 | 7 | 0 | 17 | 2 | 5 |
| [意图路由](by-pattern/intent-routing.zh-CN.md) | 96 | 3 | 84 | 0 | 1 | 6 | 0 | 11 |
| [上下文压缩](by-pattern/context-compaction.zh-CN.md) | 83 | 0 | 83 | 0 | 0 | 2 | 2 | 0 |
| [安全闸门](by-pattern/safety-gating.zh-CN.md) | 275 | 2 | 265 | 6 | 0 | 18 | 0 | 4 |
| [输出校验](by-pattern/output-validation.zh-CN.md) | 262 | 2 | 256 | 2 | 0 | 16 | 1 | 4 |
| [重试控制](by-pattern/retry-control.zh-CN.md) | 16 | 0 | 15 | 1 | 0 | 0 | 0 | 0 |
| [人工升级](by-pattern/human-escalation.zh-CN.md) | 158 | 7 | 143 | 5 | 0 | 11 | 1 | 10 |
| [模型路由](by-pattern/model-routing.zh-CN.md) | 170 | 2 | 157 | 5 | 2 | 0 | 1 | 6 |
| [并行扇出](by-pattern/fan-out.zh-CN.md) | 68 | 3 | 59 | 1 | 1 | 2 | 0 | 7 |
| [检索与排序](by-pattern/search-ranking.zh-CN.md) | 159 | 3 | 155 | 0 | 0 | 11 | 3 | 4 |
| [结构化抽取](by-pattern/data-extraction.zh-CN.md) | 57 | 4 | 53 | 0 | 0 | 4 | 0 | 4 |
| [分类](by-pattern/classification.zh-CN.md) | 383 | 4 | 368 | 6 | 0 | 42 | 2 | 9 |
| [机器学习特征抽取](by-pattern/feature-extraction.zh-CN.md) | 12 | 1 | 11 | 0 | 0 | 0 | 0 | 1 |
| [文档分拣](by-pattern/document-triage.zh-CN.md) | 35 | 0 | 34 | 0 | 0 | 5 | 0 | 1 |
| [工单分拣](by-pattern/support-triage.zh-CN.md) | 41 | 1 | 36 | 0 | 0 | 3 | 0 | 5 |
| [内容评分](by-pattern/content-scoring.zh-CN.md) | 277 | 2 | 268 | 5 | 0 | 15 | 1 | 4 |
| [实时推荐](by-pattern/recommendation.zh-CN.md) | 15 | 0 | 15 | 0 | 0 | 1 | 0 | 0 |
| [总览](by-pattern/overview.zh-CN.md) | 631 | 6 | 461 | 129 | 0 | 39 | 0 | 41 |

有 39 份独立报告只归入了 `overview`、没有归入任何其他模式，所以在有人把它们归入所测的决策之前，这张表无法把它们计入那个决策。

## 语言

记录了每种语言的行数（`languages`；一行可以记录多种语言）。有 36 行没有记录语言。

| 语言 | 行数 |
| --- | --- |
| `python` | 908 |
| `typescript` | 676 |
| `javascript` | 249 |
| `rust` | 94 |
| `go` | 88 |
| `java` | 25 |
| `swift` | 24 |
| `csharp` | 22 |
| `php` | 19 |
| `ruby` | 15 |
| `shell` | 14 |
| `kotlin` | 13 |
| `elixir` | 11 |
| `cpp` | 10 |
| `c` | 6 |
| `scala` | 6 |
| `lua` | 2 |
| `pascal` | 2 |
| `haskell` | 1 |

## 各行如何接入 Jev

`platforms` 记录一行如何接入 Jev。发现流程不会标注它：`scripts/discover_candidates.py` 及其生成的草稿都把这个字段留给添加该行的人，而没有人写明其他路径时，一行记录的就是 `typesafe-api`。所以下面第一组的数字至少同样反映了这个默认值，而不只是发现：经由透传接入 Jev 的行也可能只记录 `typesafe-api`（见[兼容性](compatibility.md)）。每行恰好计入一组。

| 分组 | 行数 |
| --- | --- |
| 只有 `typesafe-api` | 1515 |
| 至少有一个值对应[兼容性表](compatibility.md)中的其他接入面（网关、SDK 或框架），且不含 `self-hosted` | 301 |
| 除 `typesafe-api` 外只记录没有任何兼容性接入面对应的值（示例运行所在的主机、工具或框架，或该表未描述的路径），且不含 `self-hosted` | 179 |
| 含 `self-hosted`，无论还记录了什么 | 144 |
| 未记录任何值 | 36 |

各行记录的每个值，以及对应它的兼容性接入面：

| 值 | 兼容性接入面 | 行数 |
| --- | --- | --- |
| `typesafe-api` | `typesafe-native` | 1880 |
| `openrouter` | `openrouter` | 212 |
| `self-hosted` | — | 144 |
| `claude-code` | — | 139 |
| `vercel-ai-gateway` | `vercel-eval`, `vercel-compat` | 92 |
| `mcp` | — | 91 |
| `cloudflare-workers-ai` | `cloudflare` | 24 |
| `opencode-zen` | — | 15 |
| `vercel-ai-sdk` | `vercel-eval`, `ai-sdk-direct` | 14 |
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

## 许可证

被链接仓库声明的许可证统计在[来源页](sources.md#licences)，旁边说明了本仓库自身许可覆盖的范围。

## 按类型看 star

每种类型在各 star 区间的行数，取自最近一次每周刷新时 GitHub 的计数；没有仓库的行没有计数。中位数是居中那一行所在的区间（两行居中时取较低者）。区间是热度信号，不是质量结论，也不说明是否有人维护。

| 类型 | 行数 | 有 star 计数 | 不足 10 | ★10+ | ★100+ | ★1k+ | ★10k+ | ★100k+ | 中位区间 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 官方文档 (`official-docs`) | 31 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | ★1k+ |
| 平台集成 (`integration`) | 74 | 64 | 39 | 10 | 3 | 4 | 7 | 1 | 不足 10 |
| 开源项目 (`project`) | 1034 | 1017 | 585 | 276 | 112 | 23 | 19 | 2 | 不足 10 |
| 插件 (`plugin`) | 465 | 462 | 286 | 133 | 37 | 5 | 1 | 0 | 不足 10 |
| SDK (`sdk`) | 189 | 187 | 147 | 30 | 7 | 2 | 1 | 0 | 不足 10 |
| 代码片段 (`snippet`) | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| 教程 (`tutorial`) | 44 | 38 | 22 | 12 | 2 | 2 | 0 | 0 | 不足 10 |
| 文章 (`article`) | 17 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 不足 10 |
| 视频 (`video`) | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| 落地案例 (`case-study`) | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 不足 10 |
| 基准测试 (`benchmark`) | 149 | 143 | 103 | 29 | 7 | 2 | 1 | 1 | 不足 10 |
| 讨论 (`discussion`) | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| Jev 替代实现 (`alternative`) | 160 | 156 | 41 | 67 | 34 | 12 | 2 | 0 | ★10+ |

## 按决策模式看语言

每个模式下记录了最常见的 6 种语言各自的行数；其余语言合为一列。记录两种语言的行在两列都计数，归入两个模式的行在两个模式下都计数。

| 模式 | `python` | `typescript` | `javascript` | `rust` | `go` | `java` | 其他语言 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [工具选择](by-pattern/tool-selection.zh-CN.md) | 168 | 147 | 63 | 9 | 5 | 1 | 9 |
| [意图路由](by-pattern/intent-routing.zh-CN.md) | 48 | 29 | 6 | 1 | 3 | 2 | 7 |
| [上下文压缩](by-pattern/context-compaction.zh-CN.md) | 23 | 44 | 9 | 3 | 4 | 0 | 1 |
| [安全闸门](by-pattern/safety-gating.zh-CN.md) | 97 | 109 | 42 | 10 | 13 | 2 | 6 |
| [输出校验](by-pattern/output-validation.zh-CN.md) | 103 | 97 | 33 | 12 | 9 | 1 | 6 |
| [重试控制](by-pattern/retry-control.zh-CN.md) | 5 | 7 | 1 | 1 | 0 | 1 | 1 |
| [人工升级](by-pattern/human-escalation.zh-CN.md) | 79 | 52 | 10 | 5 | 5 | 3 | 4 |
| [模型路由](by-pattern/model-routing.zh-CN.md) | 52 | 85 | 22 | 8 | 5 | 0 | 3 |
| [并行扇出](by-pattern/fan-out.zh-CN.md) | 32 | 24 | 12 | 2 | 1 | 0 | 6 |
| [检索与排序](by-pattern/search-ranking.zh-CN.md) | 71 | 47 | 15 | 12 | 8 | 2 | 7 |
| [结构化抽取](by-pattern/data-extraction.zh-CN.md) | 28 | 17 | 9 | 1 | 0 | 1 | 1 |
| [分类](by-pattern/classification.zh-CN.md) | 168 | 109 | 54 | 12 | 8 | 8 | 23 |
| [机器学习特征抽取](by-pattern/feature-extraction.zh-CN.md) | 6 | 2 | 3 | 0 | 0 | 0 | 1 |
| [文档分拣](by-pattern/document-triage.zh-CN.md) | 14 | 8 | 8 | 2 | 2 | 0 | 0 |
| [工单分拣](by-pattern/support-triage.zh-CN.md) | 24 | 10 | 2 | 0 | 1 | 3 | 4 |
| [内容评分](by-pattern/content-scoring.zh-CN.md) | 125 | 88 | 41 | 7 | 4 | 2 | 14 |
| [实时推荐](by-pattern/recommendation.zh-CN.md) | 8 | 6 | 0 | 0 | 0 | 0 | 1 |
| [总览](by-pattern/overview.zh-CN.md) | 264 | 131 | 44 | 41 | 43 | 13 | 90 |

## 一起归档的模式

有 732 行归入了不止一个模式。最常出现在同一行上的 10 对模式：

| 模式 | 行数 |
| --- | --- |
| [分类](by-pattern/classification.zh-CN.md) + [内容评分](by-pattern/content-scoring.zh-CN.md) | 84 |
| [安全闸门](by-pattern/safety-gating.zh-CN.md) + [输出校验](by-pattern/output-validation.zh-CN.md) | 69 |
| [安全闸门](by-pattern/safety-gating.zh-CN.md) + [分类](by-pattern/classification.zh-CN.md) | 60 |
| [工具选择](by-pattern/tool-selection.zh-CN.md) + [安全闸门](by-pattern/safety-gating.zh-CN.md) | 50 |
| [人工升级](by-pattern/human-escalation.zh-CN.md) + [分类](by-pattern/classification.zh-CN.md) | 45 |
| [工具选择](by-pattern/tool-selection.zh-CN.md) + [输出校验](by-pattern/output-validation.zh-CN.md) | 41 |
| [安全闸门](by-pattern/safety-gating.zh-CN.md) + [人工升级](by-pattern/human-escalation.zh-CN.md) | 41 |
| [输出校验](by-pattern/output-validation.zh-CN.md) + [内容评分](by-pattern/content-scoring.zh-CN.md) | 35 |
| [安全闸门](by-pattern/safety-gating.zh-CN.md) + [模型路由](by-pattern/model-routing.zh-CN.md) | 33 |
| [输出校验](by-pattern/output-validation.zh-CN.md) + [分类](by-pattern/classification.zh-CN.md) | 33 |

## 作者

有 2059 行写明了作者，共 1872 位不同的作者（按显示名比较，不区分大小写）。其中 1731 位在本目录只有一行，111 位有两行，30 位有三行或更多；单个作者最多有 7 行。本页不列出任何作者的名字：它显示的是目录的集中程度，而不是谁在贡献。

## 随时间的变化

每次每周刷新时目录的计数，取自 `history/` 中的快照（生成的数据，从不作为数据源）：自 2026-09-30 起共 13 份，显示最新的 12 份。计数反映的是当天目录收录了什么，而不是生态增长了多少；短横表示该快照没有记录这项计数。待读候选是发现队列（issue #14）的「待读」数，自 2026-10-30 起记录：它增长说明起草跟不上发现。

| 快照 | 条目 | 含代码 | 引用调用点的行 | 独立报告 | 负面结果 | 替代实现 | 未声明许可证 | 待读候选 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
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
| 2026-12-23 | 2051 | 2019 | 1816 | 126 | 6 | 151 | 266 | 276 |
| 2026-12-30 | 2152 | 2119 | 1909 | 136 | 6 | 159 | 278 | 225 |

---

由 `scripts/build_shape.py` 根据 `catalog.json`、`compat.json`、`patterns.json`、条目 schema 与 `history/` 中的快照生成；请修改这些文件，不要改本页。
