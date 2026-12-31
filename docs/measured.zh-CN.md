# 实测，而非宣称

<sub>[awesome-jev](../README.zh-CN.md) · [English](measured.md)</sub>

本目录收录的独立测量报告，包括有助于理解适用边界的**负面结果**。这些是原作者的测量，本仓库没有独立复现。比较结果前，请分别查看数据集、测试方法和模型版本。

本目录收录的全部独立测量报告和负面结果 —— 共 141 条，附全部备注和警示标记，负面结果排在最前。[README](../README.zh-CN.md#实测而非宣称) 先显示负面结果，再显示精选路径[独立测量报告](https://kydlikebtc.github.io/awesome-jev/?collection=measured&lang=zh)选出的条目和其余条目中靠前的几条；[站点](https://kydlikebtc.github.io/awesome-jev/?indep=1&lang=zh)列出同样这些条目，并可进一步筛选。 <sub>(机翻)</sub>

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

## 负面结果优先

作者本人针对这一用途测量过 Jev 并得出不采用结论的行：基准测试的测量结论为*不利*，或其他行带有*实测后未采用*标记。作者自述，未经本仓库复现。请先读它们，再看正面例子；[站点也列出了它们](https://kydlikebtc.github.io/awesome-jev/?neg=1&lang=zh)。 <sub>(机翻)</sub>

- **[Hermes Agent: Jev compaction evaluation](https://github.com/NousResearch/hermes-agent)**<br>
  把 Jev 压缩方案移植过来，与自家在用的摘要器对比实测，最后公开结论：不采用。<br>
  <sub>`基准测试` · ★100k+ · `Py` · `noul` · [调用点](https://github.com/NousResearch/hermes-agent/blob/HEAD/evals/compaction/jev_arm.py)，2026-09-22 阅读 · 作者结论：不利（作者自述，未经本仓库复现）</sub>

  > 本目录可信度最高的一条。召回率低于他们现有的摘要器，在相同上下文预算下与「按时间倒序」打平。成本确实低得多。在一个被热炒的模型上公开负面结果，非常少见。

- **[worldmonitor: news threat classification](https://github.com/koala73/worldmonitor)**<br>
  用两个 Choice 判断威胁等级与类别；盲测发现 Jev 只是与原有模型打平，于是一直保持影子运行。<br>
  <sub>`基准测试` · ★10k+ · `TS` · `choice` · [调用点](https://github.com/koala73/worldmonitor/blob/HEAD/shared/jev-classify.js)，2026-09-22 阅读 · 作者结论：不利（作者自述，未经本仓库复现）</sub>

  **注意:** `仅影子运行`

  > 接进去了但故意不生效：按他们自己的说法，Jev 返回的任何东西都不会进入标签、缓存行或告警。带黄金测试集。想在不拿生产环境下注的前提下试新模型，这是值得照抄的做法。

- **[hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills)**<br>
  九个 agent 技能加一个 CLI，覆盖模型路由、记忆过滤、对话轮保留、多选一技能选择和下一步动作决策。<br>
  <sub>`插件` · ★1k+ · `Py` · `choice` · `score` · `noul` · [调用点](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py)，2026-09-22 阅读</sub>

  **注意:** `实测后未采用`

  > 值得一提的是它公开了一个被放弃的用法：用 Jev 做交接摘要的召回率，反而不如原始对话记录。

- **[no-mistakes: Jev review pre-brief, measured and retired](https://github.com/kunchenguid/no-mistakes/pull/1165)**<br>
  为代码审查预选上下文：每个候选文件问一个 Score —— 测了两次后被移除：计费输入明显增加、耗时几乎没有收益；离线回放还表明，候选列表根本够不到审查发现实际所在的位置。<br>
  <sub>`基准测试` · ★1k+ · `Go` · `score` · 作者结论：不利（作者自述，未经本仓库复现）</sub>

  > 已在 PR #1165（2026-09-22）中移除。他们的离线测量发现：候选生成器从构造上就排除了被改动的文件，而几乎所有审查发现都落在被改动的文件上；按文件附带摘录反而让列表更不精确、token 成本更高。代码已不在默认分支上，所以这一行引用的是移除它的那次改动。

- **[jev-skill-router](https://github.com/shimo4228/jev-skill-router)**<br>
  Claude Code 钩子：每条提示都问 Jev 哪个已安装的技能合适。先用一个 choice 给全部技能排序，同时用三个 noul 判断提示本身；再用 choice 和逐个技能的 noul 评判前三名，低于 0.30 就不推荐。影子模式只记日志；作者用了一周，539 次推荐中只有 28 次随后调用了该技能。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`插件` · ★10+ · shimo4228 · `Py` · [调用点](https://github.com/shimo4228/jev-skill-router/blob/HEAD/scripts/jev_client.py)，2026-09-22 阅读</sub>

  **注意:** `实测后未采用`

  > 作者于 2026-09-21 运行后得出结论：作为路由器，它不太可能帮到本来就能看到全部技能描述的强模型。其 README 记录：0.2.0 版上 6 条脚本化请求全部处理得当，0.1.0 版在一次真实会话的 6 条提示中有 3 条出错，作者称这只是个例，不是比率。它一直停留在影子模式。https://dev.to/shimo4228/i-added-jevs-skill-router-to-claude-code-and-turned-back-just-before-rewriting-the-skill-listing-34in 本条中文备注由模型撰写。

- **[jevkit](https://github.com/bragamat/jevkit)**<br>
  把 Jev 放进编码智能体工具箱的命令行工具：find 按问题给文件各行排序，check 检验源码是否支持某个说法，triage 对大量条目提相同问题，decide、yesno 和 score 则根据风险返回裁决（执行、确认或换个问法）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`开源项目` · bragamat · `Go` · `choice` · `noul` · `score` · [调用点](https://github.com/bragamat/jevkit/blob/HEAD/internal/typesafe/client.go)，2026-11-18 模型阅读</sub>

  **注意:** `实测后未采用`

  > 非官方项目。docs/STUDIES.md 记录了一个已移除网关的 A/B 运行，该网关用 Jev 选择工具和裁剪上下文：在 Claude Code 中没有节省（成本 1.04 倍），在 Codex 中输入为 0.90 倍。作者发现普通设置节省更多，于是将其移除。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-18 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

## 其他独立测量报告

- **[deep-searcher](https://github.com/zilliztech/deep-searcher)**<br>
  深度研究工具：在 Milvus 等向量数据库中检索私有数据，再用 LLM 推理作答。它的评测把 LLM 自己做出的停止检索决定，与 Jev 就已收集的上下文是否足以作答给出的 noul 相比较，共 100 道题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★1k+ · zilliztech · `Py` · [调用点](https://github.com/zilliztech/deep-searcher/blob/HEAD/evaluation/jev_stopping/run_full100.py)，2026-09-22 阅读</sub>

  > 只在评测中调用 Jev：在 100 道 2WikiMultiHopQA 题上，用 Jev 的一个 Noul 代替 LLM 自己做出的停止检索决定，并在 evaluation/jev_stopping/README.md 中公布对比结果（召回率、轮数、延迟、成本）。2026-11-05 由 AI 助手把类别从替代品改为基准；维护者尚未亲自阅读该报告。

- **[Convex Coding Evals](https://github.com/convex/convex-evals)**<br>
  Convex 的编程基准新增了决策模型赛道：108 道关于 Convex 知识的选择题，每题四个选项，覆盖其 112 个编程评测中的 90 个。Jev 通过 OpenRouter 的决策端点，以一个 `choice` 回答每道题；语言模型则通过聊天补全接口回答同样的问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★100+ · convex · `TS` · `choice` · [调用点](https://github.com/convex/convex-evals/blob/HEAD/runner/decisions/providers.ts)，2026-10-29 模型阅读</sub>

  > 决策赛道有独立的分数和排行榜；README 说明，选对答案并不代表模型能写出可用的 Convex 代码。托管运行固定使用 typesafe/jev-1.13，并采用三种选项排列。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-10-29 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Decision Index](https://github.com/apolinario/decision-index)**<br>
  Decision Index 的复现工具包。Decision Index 是类型化决策引擎（Jev 以及回答 choice 和 noul 问题的开源模型）的排行榜，涵盖 37 个公开基准，按扣除随机水平的方式计分。其 http 引擎把每个请求原样发给任何 /v1/systemone 服务器；参考模型为 jev-1.13.0。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★100+ · apolinario · `Py` · [调用点](https://github.com/apolinario/decision-index/blob/HEAD/decision_index/engines/http.py)，2026-10-30 模型阅读</sub>

  > 与 TypeSafe 无关联。发现队列引用的是常量文件；本条目改引 http 引擎，docs/engines.md 说明它通过 TypeSafe 的托管 API 运行 Jev。线上排行榜为 0.4 版；本工具包运行公开的 0.3 套件。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-10-30 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[hippo-memory](https://github.com/kitfunso/hippo-memory)**<br>
  受生物启发的智能体记忆：衰减、检索强化与巩固。零运行时依赖，基于 SQLite。 <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★100+ · kitfunso · `TS` · [调用点](https://github.com/kitfunso/hippo-memory/blob/HEAD/src/infra/rerankers/endpoint.ts)，2026-11-05 模型阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-arena](https://github.com/NanmiCoder/jev-arena)**<br>
  Jev 模型介绍与实测：通过 Choice / Score / Noul 将自然语言转为带类型的判断与概率，用于分类、评分和路由；支持与 DeepSeek 等模型对比评论打标、速度与结果，含 CSV/Excel 导入、原速回放与离线报告。<br>
  <sub>`基准测试` · ★100+ · nanmicoder · `JS` · [调用点](https://github.com/NanmiCoder/jev-arena/blob/HEAD/src/backends/jev.mjs)，2026-09-24 阅读</sub>

- **[jevbench](https://github.com/fstandhartinger/jevbench)**<br>
  Benchmark Heaven 维护的基准，评测 Jev 及兼容 Jev 的决策模型：通过 /v1/systemone 适配器把 noul、choice 和 score 任务发给各个系统，按准确率、校准、延迟和成本打分。当前版本 v1.6.1（2026-10-06）；部分输入是封存的，因此无法完全独立重跑。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★100+ · fstandhartinger · `Py` · [调用点](https://github.com/fstandhartinger/jevbench/blob/HEAD/jevbench/adapters/typesafe.py)，2026-09-22 阅读</sub>

- **[tev1-4B-experimental](https://github.com/togethercomputer/tev1)**<br>
  Together AI 微调 Qwen3.5-4B，用一个选项字母回答决策问题。在对三个公开 Jev 基准的配对重跑中，它在钓鱼邮件上得 50.6%，Jev 1.13 为 62.9%；工具风险上两者都是 93.3%；工单路由上为 96.3%，Jev 为 100%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★100+ · togethercomputer · `Py` · `choice` · [调用点](https://github.com/togethercomputer/tev1/blob/HEAD/evaluation/public-third-party/run.py)，2026-11-05 模型阅读</sub>

  > Jev 只作为基线：通过 OpenRouter 的 Decisions API 调用 typesafe/jev-1.13，每次请求一个 Choice 问题，题目来自 anisselbd/jev-phishing-bench、themsquared/jev-benchmark 和 WallerChen/jev-measured。结果和原始响应在 evaluation/public-third-party/。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-05 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[choosekit](https://github.com/notxf1le/choosekit)**<br>
  一个 TypeScript 库，通过 llama.cpp、Ollama 或 OpenRouter，用模型的对数概率给一组固定选项打分。它的基准测试中，Jev 1.13 在 1,000 题的 SuperGPQA 样本上得 53.6%，在 SemIf 的 144 个用例上与本地 Qwen 3.8 27B 同为 96.53%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · notxf1le · `TS` · `JS` · `choice` · [调用点](https://github.com/notxf1le/choosekit/blob/HEAD/benchmarks/run-supergpqa.mjs)，2026-11-05 模型阅读</sub>

  > choosekit 本身不调用 Jev：只有基准脚本通过 OpenRouter 的 Decisions API 运行 Jev 1.13，作为托管对照。README 说明 SemIf 的延迟数据包含不同的传输开销。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-05 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[DMB: decision-model benchmark](https://github.com/nibzard/decision-model-benchmark)**<br>
  针对“从列表中选一项并给出置信度”这类 API 的基准测试：比较 Jev、带结构化输出的 LLM 和确定性基线的准确率、延迟、成本、失败率和置信度。作者报告 jev-latest 在 Banking77 上为 79.2%，CLINC150 上为 88.6%，NLU++ 上微平均 F1 为 48.3%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · nibzard · `Py` · `choice` · [调用点](https://github.com/nibzard/decision-model-benchmark/blob/HEAD/src/dmb/contenders/jev.py)，2026-11-04 模型阅读</sub>

  **注意:** `无许可证`

  > 2026-09-29 的扩展测试只测了 Jev；更早的试点还测了 LLM（Gemini 3.8 Flash 在银行意图上得分更高）。作者提醒，结果只适用于所测的端点、设置和数据集。仓库没有 LICENSE 文件。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-04 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Evaluating and Benchmarking the System One Model Jev](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking)**<br>
  一篇 arXiv 论文的代码：在 37 个公开数据集上以 choice、noul 和 score 零样本测试 Jev，并用同样的请求给两个开源权重大模型打分作对比；另有一个序列决策部分，让 Jev 在 ALFWorld、TextWorld、FrozenLake 等五个环境里每步选一个动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · AppliedMachineLearning-Lab · `Py` · `choice` · `noul` · `score` · [调用点](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking/blob/HEAD/jev_benchmarking/runner.py)，2026-11-10 模型阅读</sub>

  > 作为对比的模型（Qwen 和 Gemma，用它们自己的选项概率打分）不是 Jev。原始响应已发布在 Zenodo 上，不调用 API 也能重建论文里的表格。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-10 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev and open decision-model benchmarks](https://github.com/akitaonrails/jev-docs-benchmarks)**<br>
  评测决策模型执行给定规则的可靠性、其概率的表现以及决策成本：把托管的 Jev 与 Microsoft Decision-1、OpenAI Decisions 以及 Clef、Decision 3.0、Laya、Kev、Jebadiah 等开源模型对比，使用冻结的输入并公开原始响应。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · akitaonrails · `Py` · `choice` · [调用点](https://github.com/akitaonrails/jev-docs-benchmarks/blob/HEAD/benchmark/tools/hosted.py)，2026-11-07 模型阅读</sub>

  **注意:** `无许可证`

  > 作者为 akitaonrails。在其 Decision 3.0 排名中，Jev 在该套件的 choice 任务上得分 97.6%。任务是作者自建的合成任务（分类、客服路由、检索），有英语和巴西葡萄牙语；README 说明这不是厂商官方基准。本地模型运行在 CUDA 和 ROCm 机器上。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-07 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[JEV Healthcare Lab](https://github.com/juneyaooo/jev-healthcare-lab)**<br>
  Jev 医疗决策基准：以 choice 问题覆盖 26 项任务、1,514 项判断（分诊紧急程度、禁忌判断、用药选择、护理、临床试验筛选），与 DeepSeek Flash 和 Qwen 对比准确率、持续吞吐和成本，并公开原始响应。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · juneyaooo · `Py` · `choice` · [调用点](https://github.com/juneyaooo/jev-healthcare-lab/blob/HEAD/scripts/run_model_evaluation.py)，2026-11-07 模型阅读</sub>

  **注意:** `无许可证`

  > Jev 的主要结果是经第三方网关（ai.xiaohaima-edu.com）收集的，其响应自称为 jev-1.13.0，作者表示未独立核实；scripts/run_model_evaluation.py 则直接调用 TypeSafe。数据由作者自报；README 说明这不是临床有效性验证。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-07 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev playground (deepdave98)](https://github.com/deepdave98/jev-playground)**<br>
  每周一个的市场销售（GTM）实验，均用 Jev 完成并与 Claude 对比：线索分拣和路由、交易风险、回复分拣、从通话摘要中提取 MEDDPICC 字段、重复账户识别、已流失交易的重新激活，另有一个 MCP 服务器。共享客户端在取整前减去实测的 0.30 分数偏差。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · deepdave98 · `Py` · `noul` · `choice` · `score` · [调用点](https://github.com/deepdave98/jev-playground/blob/HEAD/common/jev.py)，2026-10-31 模型阅读</sub>

  **注意:** `无许可证`

  > 本条目引用 common/jev.py，即第 03 周起各实验共用的客户端。仓库中没有 LICENSE 文件。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-10-31 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[JEV Reranking Comparisons](https://github.com/carlaiau/jev-reranking)**<br>
  把 Jev 当作零样本重排器的基准：对每个查询与候选各问一个是否相关的 noul，用概率对 MS MARCO 段落和文档集（TREC DL 2019）以及 TREC-1 WSJ 上的 BM25 结果重新排序，与已发表的 BERT 重排器对比，并记录耗时和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · carlaiau · `Py` · `noul` · [调用点](https://github.com/carlaiau/jev-reranking/blob/HEAD/reranking/jev.py)，2026-11-07 模型阅读</sub>

  > 在 TREC DL 2019 段落集上，作者的 Jev 运行 nDCG@10 为 0.68，已发表的最佳 BERT 运行为 0.74；在文档集上为 0.75 对 0.72；这些都是作者自己的运行结果。另有交互式模拟器可重放 WSJ 结果。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-07 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev-benchmarks](https://github.com/AbdelStark/jev-benchmarks)**<br>
  面向类型化决策模型的概率感知评测：校准度、选择性风险、延迟，以及可复现的基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · abdelstark · `Py` · [调用点](https://github.com/AbdelStark/jev-benchmarks/blob/HEAD/src/jev_benchmarks/adapters/jev.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-capability-atlas](https://github.com/Zaious/jev-capability-atlas)**<br>
  独立的社区地图，以中文为主，说明哪些任务适合交给 Jev 以及原因，依据是附带真实 API 调用记录的测试集，而不是排行榜：答案就在给定文字里时很准，比如该点击哪个 DOM 元素；别处则可能失准（DAIR Emotion 上平均置信度 0.819，实际只对 48%）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · zaious · `Py` · [调用点](https://github.com/Zaious/jev-capability-atlas/blob/HEAD/scripts/common/jev_client.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-dspy-lab](https://github.com/jmanhype/jev-dspy-lab)**<br>
  在 DSPy 工作流中对 Jev 决策做可复现的校准与选择性风险基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · jmanhype · `Py` · [调用点](https://github.com/jmanhype/jev-dspy-lab/blob/HEAD/src/jev_dspy_lab/live.py)，2026-09-22 阅读</sub>

- **[jev-phishing-bench](https://github.com/anisselbd/jev-phishing-bench)**<br>
  在 2000 封钓鱼邮件上对比 Jev 与一个轻量 LLM：准确率、校准度、延迟、成本。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · anisselbd · `Py` · [调用点](https://github.com/anisselbd/jev-phishing-bench/blob/HEAD/run_jev.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-rag-benchmark](https://github.com/erendikmenn/jev-rag-benchmark)**<br>
  可复现的基准：衡量 Jev 在 RAG 里的重排质量、延迟与成本。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · erendikmenn · `Py` · [调用点](https://github.com/erendikmenn/jev-rag-benchmark/blob/HEAD/src/jev_rag_benchmark/rerankers.py)，2026-09-22 阅读 · 作者结论：有利（作者自述，未经本仓库复现）</sub>

- **[jev-rerank-bench](https://github.com/anessbelbati/jev-rerank-bench)**<br>
  与专用重排模型在 14 个数据集上的独立横评。<br>
  <sub>`基准测试` · ★10+ · anessbelbati · `Py` · [调用点](https://github.com/anessbelbati/jev-rerank-bench/blob/HEAD/rerankers/jev.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

  > 这是独立实测而非厂商数字，而且直接对比了专门做重排的模型 —— 这正是 search-ranking 模式该看的对比。

- **[jev-robot-control](https://github.com/openroboto-ai/jev-robot-control)**<br>
  在 MuJoCo 中直接对 xArm7 做笛卡尔控制，对比 Jev 与两个 LLM：每一步选择意图、移动方向和夹爪动作，附原始响应、轨迹与回放。每个控制器只跑了一次（seed 0），不是成功率估计。 <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · openroboto-ai · `Py` · [调用点](https://github.com/openroboto-ai/jev-robot-control/blob/HEAD/incremental-comparisons/20260919-193012-198478-0/sources/incremental_policy.py)，2026-09-24 阅读 · 作者结论：无定论（作者自述，未经本仓库复现）</sub>

  **注意:** `仅一次提交`

- **[jev-search-rerank-eval](https://github.com/zhuyansen/jev-search-rerank-eval)**<br>
  TypeSafe Jev 重排能否胜过向量检索？在 Agent Skills Hub 目录上做分级相关性评测（9,831 对、164 条中英文查询），并测量了“裁判循环”偏差。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · zhuyansen · `Py` · [调用点](https://github.com/zhuyansen/jev-search-rerank-eval/blob/HEAD/src/jse/openrouter.py)，2026-09-24 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jevbench](https://github.com/dhruvmehra/jevbench)**<br>
  一个把 Jev 当作文本分类器的小型可复现基准：在三个公开数据集上每个样本问一道选择题，与开源 Laya 模型、一个小型和一个前沿 LLM、微调的 DistilBERT 及零样本 BART 对比，报告准确率、macro-F1、校准、延迟、吞吐和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · dhruvmehra · `Py` · `choice` · [调用点](https://github.com/dhruvmehra/jevbench/blob/HEAD/src/jevbench/classifiers/jev.py)，2026-11-28 模型阅读</sub>

  > 它只经 OpenRouter 的决策 API 调用 Jev；已发布的结果表每个数据集用 500 个样本。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-28 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[legalforecastbench](https://github.com/johnhughes3/LegalForecastBench)**<br>
  LegalForecast-MTD 基准 alpha 版与官方评测流程。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · johnhughes3 · `Py` · [调用点](https://github.com/johnhughes3/LegalForecastBench/blob/HEAD/legalforecast/jev/execution.py)，2026-09-22 阅读</sub>

- **[pdf-race](https://github.com/goodrahstar/pdf-race)**<br>
  让三条流水线在 12 篇 arXiv 论文上比赛：Docling 加 Jev、Docling 加 Gemini 3.8 Flash，以及 Gemini 直接读 PDF，每篇回答四个问题，按 arXiv 自己的元数据评分。三条都答对了 12 篇中全部的类别和标题；Jev 这条的成本是 $0.0022，另两条为 $0.036 和 $0.088。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · goodrahstar · `JS` · [调用点](https://github.com/goodrahstar/pdf-race/blob/HEAD/lib/lanes.mjs)，2026-09-24 阅读</sub>

- **[ProbabilityBench](https://github.com/ishida-lab/probabilitybench)**<br>
  把模型报告的概率与精确真值对比的基准测试：在模拟的文本世界（同行评审、隐蔽传输、信用风险）中，正面结果的概率是已知的。其示例通过 OpenRouter 向 Jev 1.13 和其他决策模型提出是非题，并按 KL 散度与成本评分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · ishida-lab · `Py` · `noul` · [调用点](https://github.com/ishida-lab/probabilitybench/blob/HEAD/examples/decision_models.py)，2026-11-04 模型阅读</sub>

  **注意:** `仅一次提交`

  > 示例通过 OpenRouter 的 Decisions API 为每个模型发送 2,700 个请求，每个请求附 25 个带标签的样例。README 本身不公布分数，请看 arXiv 论文。这些世界是合成机制，并非真实评审或信贷的模型。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-04 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[RLCDAlignBench (Just Ask Jev)](https://github.com/sumleo/rlcdalignbench)**<br>
  基准数据集和论文代码（arXiv 2609.29429），检验 Jev 作为零样本检测器识别 AI 对齐失败的能力：涵盖 44 个基准、十类失败（从谄媚、越狱到奖励投机）的 7,193 条已标注模型输出。每个样本以一次请求发给 Jev，附带一组类型化问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · sumleo · `Py` · `noul` · `choice` · `score` · [调用点](https://github.com/sumleo/rlcdalignbench/blob/HEAD/code/run_jev.py)，2026-11-01 模型阅读</sub>

  > 据作者报告，一个通用问题在零样本下的 AUROC 中位数为 0.886。数据在 Hugging Face 上需申请访问，采用 CC BY-NC 4.0 许可，含有有害的模型输出；代码采用 MIT 许可。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-01 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[S1MB (System One Mosaic Benchmark)](https://github.com/hotchpotch/S1MB)**<br>
  基准测试：让各家 System One 决策模型（包括 Jev）用 choice、noul、score 问题跑同样的 100 多项英文、日文和视觉任务，并有公开排行榜。它的 TypeSafe 适配器把每条用例发到 Jev 的 /v1/systemone；其他适配器覆盖开源和托管的竞品。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · hotchpotch · `Py` · `choice` · `noul` · `score` · [调用点](https://github.com/hotchpotch/S1MB/blob/HEAD/evaluator/src/s1mb/adapters/typesafe.py)，2026-11-13 模型阅读</sub>

  > 它排名的大多数模型都不是 Jev。排行榜上的数字是作者自己跑的，视觉评测集不公开。Box 问题单独报告。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-13 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[smartmoney-cub](https://github.com/myc0576/SmartMoney-Cub)**<br>
  只读的交易日志与复盘 harness：Jev 类型化判断、智能体集成，以及一个可复现的金融基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · myc0576 · `Py` · [调用点](https://github.com/myc0576/SmartMoney-Cub/blob/HEAD/src/smartmoney_cub_harness/jev/direct.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[typesafe-ai-benchmark](https://github.com/iammrduncan/inference-benchmarks)**<br>
  一个模仿其结构化输出形状的网关，用于与之对比测试。<br>
  <sub>`基准测试` · ★10+ · iammrduncan · `TS` · [调用点](https://github.com/iammrduncan/inference-benchmarks/blob/HEAD/packages/decisions/src/jev.ts)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[what-the-jev?!](https://github.com/keta1930/what-the-jev)**<br>
  一个实验框架和展示站点：大规模地用 Jev 跑各种任务，从知识截止时间探测到论文阅读、伦理困境和提示注入检测，并在中英双语网站上公布回答和结论。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · keta1930 · `Py` · `choice` · `noul` · `score` · [调用点](https://github.com/keta1930/what-the-jev/blob/HEAD/src/decision_models/runner.py)，2026-12-18 模型阅读</sub>

  > 作者根据每个版本 1,680 道新闻题，估计两个 Jev 版本的知识截止时间在 2025 年初。实验通过 OpenRouter 运行。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-18 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[When Jev Helps and Hurts](https://github.com/0xCavaliers/Jev_Workflow)**<br>
  论文《When Jev Helps and Hurts》的配套代码：在 OfficeQA Pro、ALFWorld 和 SpreadsheetBench 的智能体工作流中，把部分高层决策（如选择下一步动作、检查结果）交给 Jev，其余由主 LLM 完成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · 0xCavaliers · `Py` · `choice` · `noul` · [调用点](https://github.com/0xCavaliers/Jev_Workflow/blob/HEAD/skillopt/model/jev_client.py)，2026-12-11 模型阅读</sub>

  > 论文发现，把决策交给 Jev 可能帮助某个主模型、却损害另一个，效果在不同工作流之间可能反转，增加决策点也不一定提高分数或减少主模型 token。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-11 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[windtunnel](https://github.com/nekuda-ai/WindTunnel)**<br>
  一个 WebMCP 基准，衡量 WebMCP 与其他浏览器智能体接口的差距。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ★10+ · nekuda-ai · `TS` · [调用点](https://github.com/nekuda-ai/WindTunnel/blob/HEAD/experiments/jev/frozen/arms/decision-providers.mjs)，2026-09-22 阅读</sub>

- **[agent-handoff-gate](https://github.com/zsoXi/agent-handoff-gate)**<br>
  面向证据感知的智能体交接与有界工作续跑的实验性协议。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · zsoxi · `Py` · [调用点](https://github.com/zsoXi/agent-handoff-gate/blob/HEAD/tools/build_benchmark_prompts.py)，2026-09-22 阅读</sub>

  **注意:** `仅一次提交` · `已归档`

- **[antigravity-mcp-semantic-search-with-typesafeai](https://github.com/greenyamao/Antigravity-mcp-semantic-search-with-TypeSafeAi)**<br>
  给 AI 编程助手的快速语义代码搜索与 diff 合理性审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · greenyamao · `Py` · [调用点](https://github.com/greenyamao/Antigravity-mcp-semantic-search-with-TypeSafeAi/blob/HEAD/mcp_server.py)，2026-09-22 阅读</sub>

- **[can-jev-bayes](https://github.com/TomRichner/can-jev-bayes)**<br>
  Jev 会贝叶斯吗？把 TypeSafe AI 的 Jev 与贝叶斯最优策略对比，并测试它能否有效使用贝叶斯推理。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · tomrichner · `Py` · [调用点](https://github.com/TomRichner/can-jev-bayes/blob/HEAD/src/jevbandits/client.py)，2026-09-24 阅读</sub>

- **[candidate-experience-benchmark](https://github.com/adambkovacs/candidate-experience-benchmark)**<br>
  基准测试：60 条合成的求职者评价，每条四项 choice 判断（情绪、是否需要跟进、是否报告了严重问题、能否作为推荐语），在固定版本的托管 Jev 上运行，并与其他决策模型和通用 LLM 对比。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · adambkovacs · `Py` · `choice` · [调用点](https://github.com/adambkovacs/candidate-experience-benchmark/blob/HEAD/scripts/jev_benchmark.py)，2026-11-14 模型阅读</sub>

  > 其他模型以及本地 razorback16/OpenJev 模式都不是 Jev。成绩是作者自己跑的。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-14 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[classifier-bench](https://github.com/CMaintz/classifier-bench)**<br>
  一个快速类型化分类器与 LLM 的正面对比基准：把 31 个任务中的 2,321 个带标签用例同样发给 Jev、OpenAI Decisions、Cloudflare Clef、Microsoft-Decision-1 和 Claude 模型，并报告延迟尾部、可靠性、成本和校准情况及其置信区间。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · CMaintz · `Py` · `choice` · `score` · `noul` · [调用点](https://github.com/CMaintz/classifier-bench/blob/HEAD/src/classifier_bench/classifiers.py)，2026-12-30 模型阅读</sub>

  > 自带冻结的带标签语料；Jev 是参与比较的多个分类器之一。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-30 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[CogJev](https://github.com/dengzhe-hou/CogJev)**<br>
  在 24 个经典认知实验上评测决策模型。Jev 1.14 逐试次作答，选择题用 choice，概率报告用 noul，与四个开源决策模型、三个语言模型对照和均匀随机选择一起计分，把在任务中行动和预测人类选择分开评估。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · Dengzhe Hou · `Py` · `choice` · `noul` · [调用点](https://github.com/dengzhe-hou/CogJev/blob/HEAD/examples/templates/decision_api_choice.py)，2026-11-20 模型阅读</sub>

  **注意:** `作者自荐`

- **[DataJevBench](https://github.com/datajuicer/DataJevBench)**<br>
  一个包含 500 道数据工作流决策题的中英文基准：保留哪些记录、选哪种处理方案、输出质量如何、证据是否充分以及下一步该做什么。它把每道题作为一个选择题或打分题发送到 System One 端点，并对各模型排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · datajuicer · `Py` · `choice` · `score` · [调用点](https://github.com/datajuicer/DataJevBench/blob/HEAD/datajevbench/engines.py)，2026-12-19 模型阅读</sub>

  > 由 Data-Juicer 团队构建。排行榜列出 16 个决策模型，Jev 1.14 以 73.8% 排第 11，500 题中 476 题有效作答。基准数据为 MIT 许可；LICENSE 说明代码尚未选定许可。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-19 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[DecideBench](https://github.com/choyiny/decidebench)**<br>
  一个基准，检验廉价决策模型能否做出前沿 LLM 能做对的决定：共 450 道题，Claude Opus 正确率 99.3%，从准确率、每次决策成本和延迟三方面评测 30 个决策模型，给出帕累托前沿而非排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · choyiny · `Py` · `choice` · [调用点](https://github.com/choyiny/decidebench/blob/HEAD/decidebench/systems/jev.py)，2026-12-25 模型阅读</sub>

  > Jev 1.14 得分 98.0%，每百万次决策约 32 美元，延迟 380 毫秒，经第三方转发调用。附公开排行榜。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-25 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Decision Model Benchmark](https://github.com/MuShan-bit/decision-moderation-bench)**<br>
  一个零依赖的跑分台，让多个 System One 决策模型在同样的内容审核和视觉数据集上作答，比较准确率、F1、混淆矩阵、校准和延迟。经 TypeSafe 网关调用的 Jev 是其中一个提供方，其余还有阿里云 decision-model、StartLux、Cloudflare Clef 和 Kairos。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · MuShan-bit · `JS` · `choice` · [调用点](https://github.com/MuShan-bit/decision-moderation-bench/blob/HEAD/server/lib/env.mjs)，2026-12-13 模型阅读</sub>

  > README 不列分数，结果发布在仓库的 Release 和网页中。离线 mock 提供方用于演示。README 为英文，代码注释为中文。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-13 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Decision Models as Guardrails](https://dm-as-guardrails.raxitlabs.com)**<br>
  让 Jev 1.13.0、Jev 1.14.0 及其他 17 个系统（包括 Bedrock Guardrails）回答同样的 9,975 条带标注的护栏检查，分为六个套件。Jev 以 noul 回答每条检查，概率达到 0.5 或以上即拦截，不对任何模型单独调参。报告平衡准确率（含 95% 区间）以及按公开价格计算的每 1,000 次检查的美元成本。 <sub>(机翻)</sub><br>
  <sub>`基准测试` · raxIT Labs · `Py` · `noul` · `score` · [调用点](https://github.com/raxITlabs/decision-models-as-guardrails/blob/HEAD/benchmark/goldrails_bench/systemone.py)</sub>

  **注意:** `作者自荐`

- **[Decision Models Under Pressure](https://github.com/gazelle93/decision-models-under-pressure)**<br>
  研究八个决策系统（包括 Jev）在同一个 choice 任务变难时的表现：候选列表增加到 128 个、选项顺序被打乱、错误答案越来越难分辨。它通过 OpenRouter 的 /v1/systemone 向 Jev 提交每条用例，并保留可续跑的成本账本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · gazelle93 · `Py` · `choice` · [调用点](https://github.com/gazelle93/decision-models-under-pressure/blob/HEAD/harness/models/jev.py)，2026-11-15 模型阅读</sub>

  **注意:** `无许可证`

  > 它对比的 OpenAI Decisions、Laya 和开源模型都不是 Jev，成绩是作者自己跑的。结论是 Jev 与 OpenAI Decisions 并列第一，选项顺序打乱时改答案的次数更少。仓库没有 LICENSE 文件。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-15 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[decision-bench](https://github.com/Hanno-Labs/decision-bench)**<br>
  面向基于文档的决策模型的开放基准运行框架。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · hanno-labs · `Py` · [调用点](https://github.com/Hanno-Labs/decision-bench/blob/HEAD/src/decision_bench/models/jev_openrouter.py)，2026-09-24 阅读</sub>

  **注意:** `已归档`

- **[decision-drift](https://github.com/bomliu/decision-drift)**<br>
  一个开放、可复现的决策模型追踪器，覆盖 Jev、Cloudflare Clef、Perplexity Decider 等：OpenRouter 上的每个托管决策模型每天都跑同一套固定探针，报告超出各模型噪声底线的漂移、静默的快照替换，以及对选项顺序和改写措辞的敏感度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · bomliu · `TS` · [调用点](https://github.com/bomliu/decision-drift/blob/HEAD/src/lib.ts)，2026-12-27 模型阅读</sub>

  > 它把 Jev 1.13 与 1.14 作为其中一组模型对进行比较。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-27 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[dsh-jev-verify](https://github.com/xienda/dsh-jev-verify)**<br>
  给 DeepSeek Harness 的 Jev 决策工具与实时验证基准。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · xienda · `JS` · [调用点](https://github.com/xienda/dsh-jev-verify/blob/HEAD/lib/index.js)，2026-09-22 阅读</sub>

- **[ego-jev-ultrafast](https://github.com/shikaizhong-design/ego-jev-ultrafast)**<br>
  Jev 驱动你的轻量浏览器：每步一次类型化选择请求，单文件零依赖。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · shikaizhong-design · `JS` · [调用点](https://github.com/shikaizhong-design/ego-jev-ultrafast/blob/HEAD/jego.js)，2026-09-22 阅读</sub>

- **[Eikos Arena](https://github.com/caiovicentino/eikos-arena)**<br>
  作者的开源模型 Eikos-27B 与 Jev 在 14 个 Hyperliquid 永续合约上的模拟交易对局：每 5 分钟两者拿到同一份行情快照和 28 个问题（每个市场一个做多、观望或做空的 choice，以及一个是否会上涨的 noul），按账户价值和 Brier 分数计分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · caiovicentino · `Py` · `choice` · `noul` · [调用点](https://github.com/caiovicentino/eikos-arena/blob/HEAD/arena/arena.py)，2026-11-08 模型阅读</sub>

  > 在 72 小时的正式对局（2026-09-24 至 09-27）中，Jev 收益 +0.87%、Brier 分数 0.249，Eikos 为 -3.40% 和 0.266；这些是作者公布的数字，来自冻结并做了哈希的代码。使用真实价格、模拟资金，不下真实订单。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-08 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Email classifier bake-off: spaCy vs Jev vs Claude](https://github.com/oluies/jev-vs-spacy)**<br>
  一个 Braintrust 评测，在同样的两类邮件任务（垃圾邮件识别，以及英语和瑞典语的客服路由）上，用相同的测试行和评分器比较 spaCy 文本分类器、Jev、开源 Laya 模型和 Claude。Jev 通过 Pydantic AI 调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · oluies · `Py` · `choice` · [调用点](https://github.com/oluies/jev-vs-spacy/blob/HEAD/settings.py)，2026-12-12 模型阅读</sub>

  > 作者 2026-09-21 的运行显示：Jev 在零标注下识别垃圾邮件达 98.0%，与用 12,000 封邮件训练的 spaCy 相当；英语路由 97.8%，瑞典语路由 88.9%，均高于 Laya；Claude 未参与这次运行。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-12 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[FlightBench](https://github.com/AlperKartkaya/FlightBench)**<br>
  基于 JSBSim 的降落模拟器和基准测试，面向决策模型、LLM 和传统控制器。它的 Jev 控制器每秒两次发送飞机状态，提出四个 choice（副翼、升降舵、方向舵、油门各一个），再把每个标签映射为固定指令。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · AlperKartkaya · `Py` · `choice` · [调用点](https://github.com/AlperKartkaya/FlightBench/blob/HEAD/flightbench/controllers.py)，2026-11-16 模型阅读</sub>

  > Codex 等 LLM 控制器、Ollama 和本地部署的决策模型以及基线控制器都不是 Jev。分数来自作者自己的运行：Jev 1.14 得 80.5 分，LLM 只在逐步暂停模式下着陆。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-16 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[GeoDecisions](https://github.com/cruiseresearchgroup/geodecisions)**<br>
  一个研究型基准，评估决策模型的空间意识和地理偏差：根据图像、坐标或两者对卫星、日常和物种照片做地理感知分类，并就客观与主观主题为 2000 个世界地点打分。Jev 是受测模型之一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · cruiseresearchgroup · `Py` · `choice` · `score` · `noul` · [调用点](https://github.com/cruiseresearchgroup/geodecisions/blob/HEAD/src/modules/typesafe_jev.py)，2026-12-22 模型阅读</sub>

  > Jev 1.14 在分类数据集的 2000 样本子集上评测，例如在 YFCC 图像上 top-1 为 62.0%，最好的开源模型为 64.4%；闭源模型没有地理偏差分数。论文发表于 arXiv。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-22 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[gr-jev](https://github.com/Rushab1/gr-jev)**<br>
  一篇论文的代码，研究当多个选项都正确时决策模型会怎样：面对同样必要的段落或完全相同的选项，Jev 把大部分概率压在其中一个上，因此用阈值挑选多个选项时会漏选；论文在多个任务上测量了这一现象。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · Rushab1 · `Py` · `choice` · `noul` · [调用点](https://github.com/Rushab1/gr-jev/blob/HEAD/src/grjev/jev.py)，2026-11-29 模型阅读</sub>

  > 它还通过 Vercel AI Gateway 测试了 Liquid 的 d1 和 OpenAI 的决策模型，数据集为 MetaTool、HotpotQA、ECtHR 和 ChaosNLI。论文已发布在 arXiv 上。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-29 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[HarnessJevBench](https://github.com/agentscope-ai/HarnessJevBench)**<br>
  一个包含 29 个场景、325 项任务的基准，测试 Jev 类决策模型如何处理智能体框架中的决策点，例如选择工具，或利用运行时状态、工具返回和执行约束；任何 /v1/systemone 端点都可参评。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · agentscope-ai · `Py` · `choice` · [调用点](https://github.com/agentscope-ai/HarnessJevBench/blob/HEAD/evaluation/inference.py)，2026-12-25 模型阅读</sub>

  > 在所列模型中，Jev 1.14 以 63.39% 排第八，落后于几个开源模型。由 AgentScope 团队开发。只有基准数据有许可（MIT）。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-25 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev API Experiments](https://github.com/bipinrajc/jev-api-experiments)**<br>
  一个实证研究仓库，通过使用选择、打分和是非题的对照实验来刻画 Jev API 的特性，保存原始证据，只在测量后才更新假设，为日后的一款足球分析产品提供参考。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · bipinrajc · `Py` · `choice` · `score` · `noul` · [调用点](https://github.com/bipinrajc/jev-api-experiments/blob/HEAD/src/jev_client.py)，2026-12-29 模型阅读</sub>

  **注意:** `无许可证`

  > 本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-29 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev Arena (Jev contre Claude Opus)](https://github.com/alanece/jev-arena)**<br>
  一个实时并排对比的竞技场：Jev 和 Claude Opus 在四个项目中做相同的决策，使用真实请求、真实网页和模拟账户的交易订单，并显示每次决策的真实成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · alanece · `Py` · `choice` · `noul` · `score` · [调用点](https://github.com/alanece/jev-arena/blob/HEAD/arena/app/core/deciders.py)，2026-12-20 模型阅读</sub>

  > 两个模型都通过 OpenRouter 调用。README 和界面为法文。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-20 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev as a RAG reranker](https://github.com/devanshupathak9/jev-reranker)**<br>
  一个小型库和基准测试：询问 Jev 每段检索到的文本是否回答了查询，再按该概率对 RAG 文本块重排或过滤；在 BEIR SciFact 上从质量、校准、延迟和成本方面比较 Jev 与 Cohere Rerank 3.5、Laya 决策模型、Claude Haiku 5.5 和 Amazon Nova Lite。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · devanshupathak9 · `Py` · `noul` · [调用点](https://github.com/devanshupathak9/jev-reranker/blob/HEAD/jev_rerank/reranker.py)，2026-12-26 模型阅读</sub>

  **注意:** `无许可证`

  > README 的结论是：Jev 在 nDCG@10 上与 Cohere Rerank 3.5 统计上持平，成本约为其 27%，但分数偏于过度自信；Jev 1.14 与 1.13 得分大致相同。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-26 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev Benchmark](https://github.com/yididev/jev-benchmark)**<br>
  基于评分细则的零样本分类、链式决策树执行和考试评分基准。每份文档以一个 choice 发给 Jev，criteria 是细则中各文件夹的完整描述，并与两个 Claude 模型、OpenJev 和其他开源权重决策模型比较准确率、校准和价格。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · yididev · `Py` · `choice` · [调用点](https://github.com/yididev/jev-benchmark/blob/HEAD/arms/jev.py)，2026-11-18 模型阅读</sub>

  > Claude Haiku 和 Sonnet、OpenJev、Kev-4B、Nimble-9B、CLM-8B、Laya、Cygnet、Winnow-Q8、Strands Decider、Clef 以及 NLI 和嵌入对照都不是 Jev。数字来自作者自己的运行：在 CT1-8 上 Jev 的准确率为 98.84%，Haiku 为 96.46%。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-18 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev Deterministic Decision Benchmark](https://github.com/etsabary/jev-deterministic-benchmark)**<br>
  包含 1,000 道确定性决策题的基准，涵盖 25 类推理，每题是一个五选一的 choice，经 TypeSafe、OpenRouter 和 Experiential Labs 发给 Jev，记录所选答案、各选项概率以及每条路由返回的模型。后续报告又加入 136 道配对的诊断题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · etsabary · `Py` · `choice` · [调用点](https://github.com/etsabary/jev-deterministic-benchmark/blob/HEAD/run_benchmark.py)，2026-11-20 模型阅读</sub>

  **注意:** `无许可证`

  > GPT-6 Luna Decisions 不是 Jev。数字来自作者自己的运行：1,000 道题约 81%，在 1,136 道题上 Jev 为 80.1%，Luna 为 60.5%。Experiential Labs 是通往 Jev 的第三条提供方路由，没有对应的平台值。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-20 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev job-matching experiment](https://github.com/kaucap08/jev-job-matching)**<br>
  一项用 Jev 把 400 条真实招聘信息与 30 份虚构简历匹配的实验：每条招聘信息一次请求，为每位候选人提一道评估匹配度的评分题，另有关于全职、远程、工作地点等岗位事实的是非题，结果与手工整理的标准答案对照。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · kaucap08 · `Py` · `score` · `noul` · [调用点](https://github.com/kaucap08/jev-job-matching/blob/HEAD/rodar_jev.py)，2026-12-05 模型阅读</sub>

  **注意:** `仅一次提交`

  > 它报告在标准答案下 100 条招聘中有 96 条的正确人选进入前三。LICENSE 只覆盖代码，数据另有许可。README 说明作者与 TypeSafe 无关联。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-05 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev Persian Benchmark](https://github.com/armanjr/jev-persian-benchmark)**<br>
  在 480 道自编通用波斯语题、560 道文学题和一个古典诗歌试点上，把 Jev 与开源决策模型对比的基准：以 choice、noul 和 score 提问，保存原始响应并在本地评分；Jev 在 choice 和 noul 准确率上领先。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · armanjr · `Py` · `choice` · `noul` · `score` · [调用点](https://github.com/armanjr/jev-persian-benchmark/blob/HEAD/jev_benchmark/runner.py)，2026-11-11 模型阅读</sub>

  **注意:** `无许可证`

  > 其他模型（Jeff、Mizan 和 Laya）不是 Jev；在 score 上 Mizan 领先。结果是作者自己的。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-11 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev vs. LLMs on Am I the Asshole](https://github.com/dchristopoulos/jev-aita)**<br>
  一个基准测试：让 Jev 和若干 LLM 评判 Reddit「Am I the Asshole?」帖子，按 Brier 分数将各配置与最终裁决以及评论者的分歧比例进行比较，并记录延迟和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · dchristopoulos · `Py` · `choice` · `score` · `noul` · [调用点](https://github.com/dchristopoulos/jev-aita/blob/HEAD/jevbench/client.py)，2026-12-29 模型阅读</sub>

  **注意:** `无许可证`

  > README 的结论是：Jev 位列第二，仅次于 Sonnet 5（Brier 0.369 对 0.344），中位调用快 6.3 倍、便宜 62 倍。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-29 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev vs. the right baselines](https://github.com/ickma2311/jev-baselines-eval)**<br>
  两项预注册的独立研究：Jev 以 choice 在 CLINC150 和 Banking77 上分类客户意图，作为升级级联的关卡，与小型和前沿大模型以及有监督编码器对比；第二项研究检验在提示注入下，Jev 的置信度能否区分被劫持的决策和抵抗住的决策。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ickma2311 · `Py` · `choice` · `noul` · [调用点](https://github.com/ickma2311/jev-baselines-eval/blob/HEAD/code/common.py)，2026-11-10 模型阅读</sub>

  > 作者的结论：两个级联实验结果都不明确；在注入条件下，Jev 的置信度把被劫持的决策排在抵抗住的决策之上。第一项研究经 Vercel AI Gateway 调用 Jev，第二项直接调用。参与对比的其他模型不是 Jev。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-10 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev × Cohen abstract triage](https://github.com/PistachioAIHQ/jev-synergy-screening)**<br>
  一个为系统综述筛选 MEDLINE 标题和摘要的演示与评测：Jev 用选择题和是非题判断每篇摘要是否应纳入，结果与 Cohen ADHD 摘要筛选的标准标签对照，并与 Claude 基线比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · PistachioAIHQ · `Py` · `choice` · `noul` · [调用点](https://github.com/PistachioAIHQ/jev-synergy-screening/blob/HEAD/src/jev_client.py)，2026-12-06 模型阅读</sub>

  **注意:** `无许可证`

  > Claude 基线不是 Jev。所引客户端发送问题，src/config.py 保存 TypeSafe 的端点。仓库没有 LICENSE 文件。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-06 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev × DimABSA](https://github.com/zhangyiqun018/jev-dimabsa)**<br>
  只用 Jev、不生成文本也不微调的 SemEval-2026 任务 3（DimABSA）参赛系统：用 score 把每个方面词的效价和唤醒度放到 1 到 9 的刻度上，再用 choice 和 noul 抽取方面词、观点词和类别组成的三元组与四元组。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · zhangyiqun018 · `Py` · `score` · `choice` · `noul` · [调用点](https://github.com/zhangyiqun018/jev-dimabsa/blob/HEAD/jev/client.py)，2026-11-10 模型阅读</sub>

  **注意:** `无许可证`

  > 仓库没有 LICENSE 文件。它在官方测试集上的数据（任务 1 的 RMSE 为 1.0645，在提交全部十个语料的 14 支队伍里微平均最低）是作者自己报告的。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-10 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Jev × LexGLUE](https://github.com/chepyle/jev-test)**<br>
  一个在全部七项 LexGLUE 法律任务上对 Jev 做零样本评测的可复现基准：冻结官方评测样例，经 OpenRouter 发送类型化决策，为每个请求设置检查点，并报告与 OpenAI 模型及开放决策模型相比的 micro 和 macro F1、用量和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · chepyle · `Py` · `choice` · `score` · `noul` · [调用点](https://github.com/chepyle/jev-test/blob/HEAD/src/jev_test/client.py)，2026-12-29 模型阅读</sub>

  > 与另一位作者的 jev-test 条目不是同一个项目。README 报告 Jev 零样本 micro-F1 为 69.9（调整阈值后为 74.2），GPT-5.6 Luna 为 71.3，而 Jev 成本约为其四分之一。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-29 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev-acento](https://github.com/marcosmartinez/jev-acento)**<br>
  Jev 听得懂你的口音吗？一项预先注册的、针对 TypeSafe AI Jev 西班牙语表现的审计——准确率、校准与 token 成本。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · marcosmartinez · `Py` · [调用点](https://github.com/marcosmartinez/jev-acento/blob/HEAD/src/jev_acento/providers.py)，2026-09-24 阅读</sub>

  > 一项独立、预先注册的非英语审计——正是 docs/status.md 中列为值得关注的空白。

- **[jev-agent-failure-benchmark](https://github.com/TokenTrim/jev-agent-failure-benchmark)**<br>
  在一个智能体失败归因基准上，把 Jev 与一个强 LLM 做对比测试。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · tokentrim · `Py` · [调用点](https://github.com/TokenTrim/jev-agent-failure-benchmark/blob/HEAD/src/jevbench/backends/jev.py)，2026-09-22 阅读</sub>

- **[jev-bench](https://github.com/TheWayWithin/jev-bench)**<br>
  引用的来源真的这么说了吗？一个包含 42 条论断的基准：Jev（TypeSafe System One）对比 GPT 与 Claude 等模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · thewaywithin · `Py` · [调用点](https://github.com/TheWayWithin/jev-bench/blob/HEAD/run.py)，2026-09-24 阅读</sub>

- **[jev-benchmark](https://github.com/wondertwins/jev-benchmark)**<br>
  Jev 的基准与 playground：国际象棋，以及语音转写中的说话对象判定。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · wondertwins · `Py` · [调用点](https://github.com/wondertwins/jev-benchmark/blob/HEAD/jevcommon/client.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-benchmark](https://github.com/themsquared/jev-benchmark)**<br>
  TypeSafe AI Jev 在智能体工具调用风险分类上的可复现基准：准确率、延迟，以及其置信度是否可信。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · themsquared · `Py` · [调用点](https://github.com/themsquared/jev-benchmark/blob/HEAD/bench.py)，2026-09-24 阅读</sub>

- **[jev-calibration-audit](https://github.com/tapesymbolstate/jev-calibration-audit)**<br>
  仅通过 API 对 Jev 做的独立校准审计。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · jujumilk3 · `Py` · [调用点](https://github.com/tapesymbolstate/jev-calibration-audit/blob/HEAD/src/jev_audit/client.py)，2026-09-22 阅读</sub>

  **注意:** `仅一次提交`

- **[jev-certify](https://github.com/nikkoxgonzales/jev-certify)**<br>
  给 Jev 的有限样本保证：用保形风险控制把校准概率转成可证的约束。 <sub>(机翻)</sub><br>
  <sub>`基准测试` · nikkoxgonzales · `Py` · [调用点](https://github.com/nikkoxgonzales/jev-certify/blob/HEAD/jev_certify/analysis.py)，2026-09-22 阅读</sub>

- **[jev-code-review-benchmark](https://github.com/gemanor/jev-code-review-benchmark)**<br>
  在 Python 代码审查规则上比较 Jev、Gemini Flash 与 Claude Fable：成本、速度、准确率与一致性。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · gemanor · `Py` · [调用点](https://github.com/gemanor/jev-code-review-benchmark/blob/HEAD/determinest/clients.py)，2026-09-24 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-cyrillic-audit](https://github.com/tonysafonov/jev-cyrillic-audit)**<br>
  TypeSafe 的 Jev 在俄语上能保持准确率与校准吗？一项独立的俄英对照审计（ECE、可靠性图）。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ahtoooxa · `Py` · [调用点](https://github.com/tonysafonov/jev-cyrillic-audit/blob/HEAD/src/jev_cyrillic_audit/run.py)，2026-09-24 阅读</sub>

  > 一项独立的非英语校准审计——正是 docs/status.md 中列为值得关注的空白。

- **[jev-decision-benchmarks](https://github.com/baibizhe/jev-decision-benchmarks)**<br>
  JEV 在 MetaTool、When2Call 与 BFCL V4 上的决策基准结果，附双语表格和可复现报告。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · baibizhe · `Py` · [调用点](https://github.com/baibizhe/jev-decision-benchmarks/blob/HEAD/scripts/build_tables.py)，2026-09-24 阅读</sub>

  **注意:** `无许可证`

- **[jev-does-not-play-dice](https://github.com/KantaHayashiAI/jev-does-not-play-dice)**<br>
  关于 Jev 概率校准、不确定性表达以及预测概率保真度的实验。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · kantahayashiai · `JS` · [调用点](https://github.com/KantaHayashiAI/jev-does-not-play-dice/blob/HEAD/src/run.mjs)，2026-09-24 阅读</sub>

- **[jev-enterprise-decision-fabric](https://github.com/ghubnab99/jev-enterprise-decision-fabric)**<br>
  让大量语义决策走同一条经过验证的路径的架构，附带标注数据集。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ghubnab99 · `C#` · [调用点](https://github.com/ghubnab99/jev-enterprise-decision-fabric/blob/HEAD/src/DecisionFabric.TypeSafe/TypeSafeClientOptions.cs)，2026-09-22 阅读</sub>

- **[jev-eval](https://github.com/4esv/jev-eval)**<br>
  在你自己的标注分类数据上，把 Jev 与任意 OpenRouter 模型做基准对比：准确率与校准度。 <sub>(机翻)</sub><br>
  <sub>`基准测试` · 4esv · `Py` · [调用点](https://github.com/4esv/jev-eval/blob/HEAD/evaljev/runners.py)，2026-09-22 阅读</sub>

  **注意:** `无许可证`

- **[jev-eval](https://github.com/onlyoneaman/jev-eval)**<br>
  在四个公开分类数据集上比较 TypeSafe 的 Jev 与两款 GPT 模型：案例、逐条答案、评分全部公开。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · onlyoneaman · `TS` · [调用点](https://github.com/onlyoneaman/jev-eval/blob/HEAD/jev_eval/backends.py)，2026-09-24 阅读</sub>

  **注意:** `仅一次提交`

- **[jev-eval](https://github.com/Shogo-nfrealmusic/jev-eval)**<br>
  第三方在相同条件下对比 Jev 与两款 LLM：为面向日本游客的摄影服务路由预订咨询，共六十条四种语言的合成消息。 <sub>(机翻)</sub><br>
  <sub>`基准测试` · shogo-nfrealmusic · `TS` · [调用点](https://github.com/Shogo-nfrealmusic/jev-eval/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

  **注意:** `无许可证`

- **[jev-exploration](https://github.com/SamuelSacco/jev-exploration)**<br>
  Jev 探索性合集：宣称核查、实时演示与可运行代码。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · samuelsacco · `Py` · [调用点](https://github.com/SamuelSacco/jev-exploration/blob/HEAD/jevlab/client.py)，2026-09-22 阅读</sub>

- **[jev-fanout-bench](https://github.com/blowxian/jev-fanout-bench)**<br>
  实测：在一次调用里向 TypeSafe Jev 提 N 个问题，state 只计费一次。基于 2,976 次真实请求，附原始数据和精确的计费核对。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · blowxian · `Py` · [调用点](https://github.com/blowxian/jev-fanout-bench/blob/HEAD/bench.py)，2026-09-24 阅读</sub>

- **[jev-guardbench](https://github.com/dfranco-projects/jev-guardbench)**<br>
  测试 Jev 能否取代检查智能体消息的 LLM 评审，检查个人信息、提示注入以及有害的请求或回复：每条策略一个 noul，或按拆分出的条件各一个，在 7,925 条公开数据上以及 google-adk 智能体内运行，对比 Gemini Flash 和 Claude Haiku 评审。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · dfranco-projects · `Py` · `noul` · [调用点](https://github.com/dfranco-projects/jev-guardbench/blob/HEAD/src/guardbench/guards/systemone.py)，2026-11-18 模型阅读</sub>

  **注意:** `无许可证`

  > Gemini 3.6 Flash 和 Claude Haiku 不是 Jev。数字来自作者自己的运行：Jev 快约 3 倍、便宜 10-25 倍，在个人信息和提示注入上与最好的评审持平，在有害内容上落后，未达到事先设定的标准。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-18 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev-guardrails](https://github.com/deepansh-saxena/jev-guardrails)**<br>
  一个模拟运营商客服智能体，用同样的 25 条规则和阈值把护栏做了两遍（LLM 评判和 Jev），再在 51 个带标注的案例上对比。Jev 在一次请求中为每条规则回答一个 noul，用 choice 判断范围和受理部门，并对每次工具调用给出允许、确认或拦截。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · deepansh-saxena · `Py` · `noul` · `choice` · [调用点](https://github.com/deepansh-saxena/jev-guardrails/blob/HEAD/tlife_agent/guardrails/backends/jev_backend.py)，2026-11-19 模型阅读</sub>

  **注意:** `无许可证`

  > 数据由作者自测：Jev 51 例中对 48 例，LLM 评判对 46 例；中位延迟分别为 177 毫秒和 1,193 毫秒，作者认为真正的错误数量持平。Jev 经由 LangChain 的 TypeSafe 集成调用。没有 LICENSE 文件。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-19 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev-imdb-benchmark](https://github.com/rahulbansalc6414/jev-imdb-benchmark)**<br>
  让 Jev 处理 5,000 条 IMDB 影评，在一次调用中提三个问题：影评的情感倾向、是否含剧透以及写得好不好，并报告准确率、校准度、延迟和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · rahulbansalc6414 · `Py` · `choice` · `noul` · `score` · [调用点](https://github.com/rahulbansalc6414/jev-imdb-benchmark/blob/HEAD/jev_analyzer.py)，2026-12-20 模型阅读</sub>

  > 结论：精确准确率 87.0%，把 Jev 的“褒贬参半”答案算作正确时为 98.5%，整次运行花费 $0.14；正确答案平均置信度 0.93，错误答案 0.63。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-20 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev-korean-benchmark](https://github.com/mahlernim/jev-korean-benchmark)**<br>
  可复现的早期访问评测：Jev 在韩语理解与医学文本上的表现，附运行时与成本证据。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · mahlernim · `Py` · [调用点](https://github.com/mahlernim/jev-korean-benchmark/blob/HEAD/jevbench/medqa_run.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

  **注意:** `无许可证`

- **[jev-lab](https://github.com/danielhirt/jev-lab)**<br>
  通过 OpenRouter 对 TypeSafe Jev（System One 决策模型）做的实验：可重复性、扰动敏感性与 LLM 基线对比。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · danielhirt · `TS` · [调用点](https://github.com/danielhirt/jev-lab/blob/HEAD/packages/codenames/src/judge.ts)，2026-09-24 阅读</sub>

  **注意:** `无许可证`

- **[jev-lab](https://github.com/llt22/jev-lab)**<br>
  TypeSafe Jev（System One 模型）的动手研究实验室：对 Noul/Choice/Score 原语的可复现基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · llt22 · `Py` · [调用点](https://github.com/llt22/jev-lab/blob/HEAD/experiments/json-render-jev/src/demo.tsx)，2026-09-24 阅读</sub>

  **注意:** `无许可证`

- **[jev-lab](https://github.com/Menny1337/jev-lab)**<br>
  针对 TypeSafe Jev 模型的 TypeScript 实验、评测与延迟基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · menny1337 · `TS` · [调用点](https://github.com/Menny1337/jev-lab/blob/HEAD/src/client.ts)，2026-09-24 阅读</sub>

  **注意:** `无许可证`

- **[jev-little-airways](https://github.com/lbotinelly/jev-little-airways)**<br>
  Jev 的能力展示与研究：一次 show-and-tell 式的考察。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · lbotinelly · `TS` · [调用点](https://github.com/lbotinelly/jev-little-airways/blob/HEAD/demo/js/jev-monitor.mjs)，2026-09-22 阅读</sub>

- **[jev-llm-router-benchmark](https://github.com/erendikmenn/jev-llm-router-benchmark)**<br>
  以基准驱动的 Jev 路由器与评判者，服务于成本可控的 LLM 编程流程。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · erendikmenn · `Py` · [调用点](https://github.com/erendikmenn/jev-llm-router-benchmark/blob/HEAD/src/jev_router/providers/review.py)，2026-09-22 阅读</sub>

- **[jev-mahjong-bench](https://github.com/hamakyo/jev-mahjong-bench)**<br>
  立直麻将基准与四人对局框架：Jev 用选择题从封闭的合法打牌集合中挑出一张，在相同局面和完整对局中，与另外两家决策 API、通用 LLM、带置信度门控的混合方案以及 Mortal 引擎比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · hamakyo · `TS` · `choice` · [调用点](https://github.com/hamakyo/jev-mahjong-bench/blob/HEAD/src/agents/jev.ts)，2026-12-19 模型阅读</sub>

  > README 有日文和英文版。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-19 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev-no-enem](https://github.com/patryckalves/jev-no-enem)**<br>
  在巴西 2025 年 ENEM 标准化考试上评测 TypeSafe AI Jev（System One 范式）的可复现基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · patryckalves · `Py` · [调用点](https://github.com/patryckalves/jev-no-enem/blob/HEAD/src/evaluate_jev.py)，2026-09-24 阅读</sub>

  **注意:** `无许可证`

  > 一项非英语的独立评测，使用的是有标准答案的公开考试。

- **[jev-ood-calibration](https://github.com/scienthoon/jev-ood-calibration)**<br>
  在一个它不可能见过的任务上做独立校准测试：900 条规则生成的支持工单。 <sub>(机翻)</sub><br>
  <sub>`基准测试` · scienthoon · `Py` · [调用点](https://github.com/scienthoon/jev-ood-calibration/blob/HEAD/scripts/jev_eval.mjs)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[jev-orderby-bench](https://github.com/yodablocks/jev-orderby-bench)**<br>
  按 Jev 概率做 ORDER BY 能否给出站得住脚的排序？独立的排序、校准与不变量实测。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · yodablocks · `Py` · [调用点](https://github.com/yodablocks/jev-orderby-bench/blob/HEAD/harness/client.py)，2026-09-22 阅读</sub>

- **[jev-play-ping-pong](https://github.com/Icohen007/jev-play-ping-pong)**<br>
  让 Jev 实时玩浏览器乒乓球：结构化遥测与类型化决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · icohen007 · `JS` · [调用点](https://github.com/Icohen007/jev-play-ping-pong/blob/HEAD/src/typesafe.mjs)，2026-09-22 阅读</sub>

- **[jev-playground](https://github.com/hegargarcia/jev-playground)**<br>
  在状态明确、合法动作清晰的游戏里，把 Jev 与其他评估模型做对比：规则和状态转移由代码掌控，每个模型选择下一步动作，结果可测量。 <sub>(机翻)</sub><br>
  <sub>`基准测试` · hegargarcia · `TS` · [调用点](https://github.com/hegargarcia/jev-playground/blob/HEAD/src/app/api/connect-four/move/route.ts)，2026-09-24 阅读</sub>

  **注意:** `无许可证`

- **[jev-plays](https://github.com/mansicer/jev-plays)**<br>
  由 System One 模型玩 Craftax，LLM 负责设定目标：同一张地图上的五种智能体，从 Jev 直接操作原始动作到 LLM 控制每一步，用记录下来的对局进行比较。 <sub>(机翻)</sub><br>
  <sub>`基准测试` · mansicer · `Py` · [调用点](https://github.com/mansicer/jev-plays/blob/HEAD/craftax_agent/jev_policy.py)，2026-09-24 阅读</sub>

- **[jev-routing-experiment](https://github.com/TokenTrim/jev-routing-experiment)**<br>
  在 RouterArena 上把 Jev 当作低成本 LLM 路由器做基准测试。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · tokentrim · `Py` · [调用点](https://github.com/TokenTrim/jev-routing-experiment/blob/HEAD/jev_router/jev.py)，2026-09-22 阅读</sub>

- **[jev-secret-detection](https://github.com/teyhouse/jev-secret-detection)**<br>
  衡量 Jev 在文件片段中识别真实密钥凭据的能力。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · teyhouse · `Py` · [调用点](https://github.com/teyhouse/jev-secret-detection/blob/HEAD/main.py)，2026-09-22 阅读</sub>

  **注意:** `无许可证`

- **[jev-sim](https://github.com/dashbi1/jev-sim)**<br>
  从 LLM logits 读出类型化决策的 Jev 兼容 /v1/systemone 服务，带基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · dashbi1 · `Py` · [调用点](https://github.com/dashbi1/jev-sim/blob/HEAD/jev_sim/cli.py)，2026-09-22 阅读</sub>

- **[Jev-Sinhala capability probe](https://github.com/azri-muhsin/jev-sinhala-review)**<br>
  对 Jev 在六个僧伽罗语及僧伽罗语—英语混合语料基准上的零样本评测，共约 10,400 个样本，衡量准确率、同一问题用 choice、noul、score 三种问法时的一致性、校准程度以及对书写系统的敏感度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · azri-muhsin · `Py` · `choice` · `noul` · `score` · [调用点](https://github.com/azri-muhsin/jev-sinhala-review/blob/HEAD/src/client.py)，2026-12-14 模型阅读</sub>

  **注意:** `无许可证`

  > 作者发现：Jev 在正式新闻和课程类数据上表现很好，在不平衡的社交媒体数据上准确率低于多数类基线，而在拉丁字母转写的 Singlish 上准确率下降 20 个百分点。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-14 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev-skillbench](https://github.com/MohibShaikh/jev-skillbench)**<br>
  一个在 MalSkillBench 上把 Jev 当作恶意代理技能检测器的基准测试：问 Jev 每项技能是否恶意、通过哪种攻击途径、有何种行为，不确定的部分再交给 LLM。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · MohibShaikh · `Py` · `noul` · `choice` · [调用点](https://github.com/MohibShaikh/jev-skillbench/blob/HEAD/src/jev_skillbench/detect.py)，2026-12-09 模型阅读</sub>

  > 作者报告 Jev 独自判定了 83% 的技能，级联方案在 0.8% 误报率下召回率达 95%；对每项技能都用 Haiku 5.5 则会误报 4.6% 的正常技能。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-09 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev-test](https://github.com/mity-prodgen/jev-test)**<br>
  三篇 Jev 测评文章背后的测试工具：检验 Jev 的置信度是否有意义；让 Jev 判断某个论断是否有来源段落支持，并与大模型评判对比；以及把 Jev 用在 RAG 里做重排序，包括某个片段自身的文字能否改变它的排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · mity-prodgen · `Py` · `choice` · `score` · `noul` · [调用点](https://github.com/mity-prodgen/jev-test/blob/HEAD/jev_harness/client.py)，2026-11-11 模型阅读</sub>

  > 大模型评判和困难负例用的是 Claude，它不是 Jev。每个原始请求和响应都有记录。它不是已收录的 jev-test（WeSecureYou）。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-11 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev-trace-classifier](https://github.com/sypherin/jev-trace-classifier)**<br>
  把 Jev 的 noul 原语应用到一个共谋语料库上。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · sypherin · `Py` · [调用点](https://github.com/sypherin/jev-trace-classifier/blob/HEAD/jev_client.py)，2026-09-22 阅读</sub>

- **[jev-vs-cosine](https://github.com/Madheshvivekanandan/jev-vs-cosine)**<br>
  一个可复现的基准测试：询问 Jev 每条消息属于 Banking77 中的哪个意图，并与普通嵌入余弦相似度、交叉编码器重排器以及小型逻辑回归分类器比较，分有无标注样例两种情况，另含刁钻问题和印式英语探针。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · Madheshvivekanandan · `Py` · `choice` · [调用点](https://github.com/Madheshvivekanandan/jev-vs-cosine/blob/HEAD/app/clients/typesafe_jev_decider.py)，2026-12-28 模型阅读</sub>

  > README 的结论是：无样例时 Jev 比余弦方法高 10 个百分点（83.3% 对 73.2%），而每类给 5 个样例的分类器即可追平。Jev 经 OpenCode 的免费线路运行。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-28 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jev-vs-pii](https://github.com/alanviollier/jev-vs-pii)**<br>
  测量 Jev 找出需要遮蔽的个人信息的能力，与 Presidio、GLiNER、正则以及当下的 LLM 对比，数据是法院判决和合成文本。Jev 用 noul 和 choice 问题判断段落里哪些词能识别出某人、属于哪类信息。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · alanviollier · `Py` · `noul` · `choice` · [调用点](https://github.com/alanviollier/jev-vs-pii/blob/HEAD/jev_vs_pii/clients/decisions.py)，2026-11-17 模型阅读</sub>

  > Claude Haiku 等 LLM、Presidio、GLiNER、正则和隐私过滤器都不是 Jev。数字来自作者自己的运行：在欧洲人权法院判决上 Jev 与 Haiku 持平（F2 0.83 对 0.82）；在短的合成文本上 LLM 领先。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-17 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jevarena](https://github.com/chenmingtang830/jevarena)**<br>
  开源的自带 key 竞技场，用来评测 Jev 与其他 AI 裁判：找出失败案例，比较质量、成本与延迟。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · chenmingtang830 · `TS` · [调用点](https://github.com/chenmingtang830/jevarena/blob/HEAD/jevjudge/providers.py)，2026-09-24 阅读</sub>

- **[jevbench](https://github.com/GautamTalksDev/jevbench)**<br>
  对 TypeSafe Jev 在人类意见分歧下的校准进行预注册、经偏差校正的测试（ChaosNLI，每条 100 个人工标注） <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · Gautam Khosla · `Py` · `choice` · `noul` · [调用点](https://github.com/GautamTalksDev/jevbench/blob/HEAD/jevbench/clients/jev.py) · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

  **注意:** `疑似 AI 生成` · `作者自荐`

- **[JevBench](https://github.com/Leanmcp/jevbench)**<br>
  评测类型化决策模型的开放框架和论文：六组数据集（科学、工具调用、商业、选择、排序、评判）以 choice、noul、score 问题交给 17 个模型（包括 Jev），每个模型给出一个综合指数，数据发布在 Hugging Face。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · Leanmcp · `Py` · `choice` · `noul` · `score` · [调用点](https://github.com/Leanmcp/jevbench/blob/HEAD/jev_bench/workspace/common.py)，2026-11-15 模型阅读</sub>

  > 它排名的大多数模型不是 Jev，成绩是作者自己跑的。jev_gateway 目录是一个小型 Bash 安全关卡，转发对话前先问 Jev。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-15 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[JevOut](https://github.com/xzx34/JevOut)**<br>
  研究决策模型能否分清有用的上下文和干扰：一些简短、看似自然、不改变任务和正确答案的补充内容，就能把正确的判定翻转成预先指定的错误答案。它报告在七个数据集上对 Jev 的定向翻转率为 61.4%，在三个开源系统上更高。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · xzx34 · `Py` · `choice` · `noul` · [调用点](https://github.com/xzx34/JevOut/blob/HEAD/context_optimization/targets.py)，2026-11-23 模型阅读</sub>

  > 已作为海报被 NeurIPS 2026 的 Agenthon 接收。这些数字是作者在每个判定至多 64 次目标评估下跑出的结果；OpenSourceJev、Von 和原版 Qwen 都不是 Jev。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-23 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[jevsbistro](https://github.com/andrewsilber/JevsBistro)**<br>
  用于低延迟决策模型基准测试的 3D 餐厅服务模拟器。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · andrewsilber · `TS` · [调用点](https://github.com/andrewsilber/JevsBistro/blob/HEAD/src/jev/protocol.ts)，2026-09-22 阅读</sub>

- **[Jevsus](https://github.com/2nd1st/Jevsus)**<br>
  一个探测 Jev 在被迫判断真假时如何作答的项目：同一句话（例如称某人为独裁者）套用到许多对象上，以两种选项顺序和多种语言提问，并把每个概率都发布在一张表里。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · 2nd1st · `Py` · `choice` · [调用点](https://github.com/2nd1st/Jevsus/blob/HEAD/run.py)，2026-12-13 模型阅读</sub>

  > 作者 2026-09-20 的运行对一个带日期的 Jev 版本发出约 210,000 次调用；README 提醒答案对措辞敏感，且只对应那个日期和版本。只依赖 Python 标准库。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-13 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Laya vs Jev on Open Food Facts](https://github.com/godatadriven/laya-vs-jev-on-open-food-facts-dataset)**<br>
  一项基准测试：就 90,000 个 Open Food Facts 产品向 Jev 和开源决策模型 Laya 提三个问题（食品类别、是否超加工、Nutri-Score），以数据集自带标签评分，并比较校准、吞吐量和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · godatadriven · `Py` · `choice` · `noul` · `score` · [调用点](https://github.com/godatadriven/laya-vs-jev-on-open-food-facts-dataset/blob/HEAD/harness/client.py)，2026-12-15 模型阅读</sub>

  **注意:** `无许可证`

  > 作者发现原版 Laya 无法取代 Jev，但在另外 10,000 个产品上微调后的 Laya 三个问题都胜过 Jev（89.2%、97.6%、81.5% 对 86.9%、89.8%、51.8%）。文章发表于 Xebia 博客。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-15 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[llm-rankers](https://github.com/ielab/llm-rankers)**<br>
  ielab 的排序库（逐点、成对、列表式和集合式的大模型重排序器），其 jev 目录在 TREC DL 2019 和 2020（BM25 前 100，nDCG@10）上逐一测试 Jev 的各种方式：列表式 score 问题达到 0.737 和 0.709，与 RankZephyr-7B 持平。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ielab · `Py` · `score` · `choice` · `noul` · [调用点](https://github.com/ielab/llm-rankers/blob/HEAD/jev/jev_rankers.py)，2026-12-31 模型阅读</sub>

  > 每次 Jev 运行都是零样本、只跑一次；基线数字抄自 RankGPT 和 RankZephyr 的论文。据 jev/README.md，score 问题在每种方式下都优于 choice 问题。默认路线是 Vercel AI Gateway。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-31 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[origin-civilization](https://github.com/JacquesGariepy/ORIGIN-CIVILIZATION)**<br>
  AI 生命与文明模拟：每个决策都由 Jev 做出。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · jacquesgariepy · `TS` · [调用点](https://github.com/JacquesGariepy/ORIGIN-CIVILIZATION/blob/HEAD/legacy/source/providers.js)，2026-09-22 阅读</sub>

- **[padflow-jev-evals](https://github.com/zsavage8/padflow-jev-evals)**<br>
  来自某土地开发 SaaS 的类型化决策基准：schema、匿名标注数据与运行器。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · zsavage8 · `Py` · [调用点](https://github.com/zsavage8/padflow-jev-evals/blob/HEAD/scripts/run_baseline.py)，2026-09-22 阅读</sub>

- **[Scientific Decision Evaluation](https://github.com/bydeng01/scientific-decision-eval)**<br>
  论文《Jev for Scientific Decisions》的代码和数据：来自已发表研究的 10 个案例共 20 个 choice，每个问样本之间是哪种关系。它通过 OpenRouter 的 decisions API 向 Jev 提问，每个案例五次，并分别评估选项、计算结果和最终标签。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · bydeng01 · `Py` · `choice` · [调用点](https://github.com/bydeng01/scientific-decision-eval/blob/HEAD/development/s2_execution/providers.py)，2026-11-16 模型阅读</sub>

  > 它对比的 OpenAI 和 Anthropic 模型都不是 Jev，成绩是作者自己跑的。结论是 Jev 每个 choice 都答对且中位延迟最低，并指出正确的结论标签可能掩盖错误的关系判断。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-16 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[smoking-extraction-benchmark](https://github.com/vclic/smoking-extraction-benchmark)**<br>
  合成的吸烟史抽取基准：对比 Jev 与 OpenAI 结构化输出。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · vclic · `Py` · [调用点](https://github.com/vclic/smoking-extraction-benchmark/blob/HEAD/smoking_eval/providers.py)，2026-09-22 阅读</sub>

  **注意:** `仅一次提交` · `无许可证`

- **[sys1bench](https://github.com/rssr25/sys1bench)**<br>
  一个面向类型化 System One 决策模型的基准，使用按规则标注的生成数据。它从问题措辞变化下的准确率、相对噪声的校准、选择性预测与成本、序数评分和延迟等方面测试 Jev 1.13（托管）、Laya 和 Kev（本地），并公布图表。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · rssr25 · `Py` · `choice` · `score` · `noul` · [调用点](https://github.com/rssr25/sys1bench/blob/HEAD/src/sys1bench/adapters/jev_typesafe.py)，2026-12-31 模型阅读</sub>

  > Laya 和 Kev 是其他决策模型，不是 Jev。Jev 经 TypeSafe API（首选路线）或 OpenRouter 调用，每次运行都必须固定 Jev 版本。README 中的图表来自 2026 年 9 月，n = 500。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-31 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[sysone-bench](https://github.com/instax-dutta/sysone-bench)**<br>
  首个独立的 System One 决策模型横评（Laya 对比 Jev）。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · instax-dutta · `Py` · [调用点](https://github.com/instax-dutta/sysone-bench/blob/HEAD/runners/jev_runner.py)，2026-09-22 阅读</sub>

- **[System 1 Decision Benchmark](https://github.com/etsabary/system-1-decision-benchmark)**<br>
  基准测试：1,456 道 choice 题，分 43 类（推理、路由、工具使用、权限等），交给各家决策模型（Jev 通过 OpenRouter 的 decisions API 参与）和通用 LLM，按配置报告准确率、延迟和成本，并有交互式报告。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · etsabary · `Py` · `choice` · [调用点](https://github.com/etsabary/system-1-decision-benchmark/blob/HEAD/scripts/run_benchmark.py)，2026-11-15 模型阅读</sub>

  > 原名 etsabary/jev-1.14-comparison-benchmark。它排名的大多数模型不是 Jev，成绩是作者自己跑的。在暂定的 v5 报告里，Jev 答对 1,456 题中的 786 题，低于榜上多数模型。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-15 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[System One Bench](https://github.com/alilibx/system-one-bench)**<br>
  一个基准测试：把逐字节相同的 state 和问题请求体，经 OpenRouter、TypeSafe API 或本地服务器发给 Jev 和其他决策模型，在 16 个冻结的英语、法语、阿拉伯语标注数据集上评估准确率、校准、延迟和成本，另有视觉赛道。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · alilibx · `Py` · `noul` · `choice` · `score` · [调用点](https://github.com/alilibx/system-one-bench/blob/HEAD/run_jev.py)，2026-12-01 模型阅读</sub>

  > 它公布了一个排行榜，涵盖 Perplexity、Liquid、Cloudflare、Upstage 等十多个托管模型和开放权重模型，用同一种方法逐一测量。实时对赛功能让两个模型并排作答同样的样例。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-01 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[System-One Control Bench](https://github.com/Exemocaro/System-One-Control-Bench)**<br>
  一个基准，检验决策模型能否引导智能体走完小型网格谜题：Jev 以文本形式读取网格，从列表中选出下一步，与最短路径求解器、对话模型和开源 Laya 模型对比，既测固定局面，也测完整对局。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · Exemocaro · `Py` · `choice` · [调用点](https://github.com/Exemocaro/System-One-Control-Bench/blob/HEAD/src/system_one_control/players/remote.py)，2026-11-29 模型阅读</sub>

  > 主要发现：Jev 在约 90% 的固定局面中选出最优走法，但完整对局 100 局只完成了 57 局。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-29 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[system-one-security](https://github.com/ankushchadha/system-one-security)**<br>
  针对 System One 决策模型（Jev 和 Cloudflare 的 Clef）的可复现安全实验：先询问 state 中的合成知识库是否支持某些说法，再修改 state 或注入指令，看判定是否随之改变。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · ankushchadha · `TS` · `choice` · `noul` · [调用点](https://github.com/ankushchadha/system-one-security/blob/HEAD/src/backends.ts)，2026-12-15 模型阅读</sub>

  > 作者发现模型会相信 state；指令式注入大多失败，但在 Jev 上伪造一个空的 state 段落能遮住真实内容，且较新的 Jev 版本受影响更大。托管的 Clef 曾忽略约 2,048 个 token 之后的 state，后经 Cloudflare 修复。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-15 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Text classification with Jev](https://github.com/abhydesai/jev-text-classification)**<br>
  把 Jev 作为零样本文本分类器，对 IMDB、AG News 和 Banking77 的每篇文本提一个选择题，并在准确率和成本上与两个对话模型及一个微调的 DistilBERT 比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · abhydesai · `Py` · `choice` · [调用点](https://github.com/abhydesai/jev-text-classification/blob/HEAD/classify_with_jev.py)，2026-12-19 模型阅读</sub>

  > 结论：Jev 得分与对话模型相当且成本更低；微调的 DistilBERT 在 AG News 和 Banking77 上领先。所有模型都通过 OpenRouter 调用。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-19 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[typesafe-jev-calibrate-for-code-review](https://github.com/Selmar/typesafe-jev-calibrate-for-code-review)**<br>
  关于为代码审查校准 Jev 的研究。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · selmar · `Py` · [调用点](https://github.com/Selmar/typesafe-jev-calibrate-for-code-review/blob/HEAD/calibrate.py)，2026-09-24 阅读</sub>

  **注意:** `无许可证`

- **[Walking the table of contents with Jev](https://github.com/bakubay/jev-dfs-document-search)**<br>
  一项实验：Jev 对 PDF 目录的子节点排序，Python 按深度优先遍历并检查页面窗口，直到 Jev 判断问题所需内容已无缺失；并与穷举式 Jev 扫描和遍历同一棵树的 OpenAI 智能体进行比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · bakubay · `Py` · `choice` · [调用点](https://github.com/bakubay/jev-dfs-document-search/blob/HEAD/retrieval/jev.py)，2026-12-30 模型阅读</sub>

  > 本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-12-30 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[what-is-jev](https://github.com/tunahanshn09/what-is-jev)**<br>
  关于 TypeSafe AI Jev（System One）的独立、有来源的研究，包含对 947 个公开仓库的评分。 <sub>(项目自述)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · g0runmezadam · `Py`</sub>

  > 这是对生态的研究，而不是 API 的调用者，因此没有调用点证据。

- **[zh-decision-bench](https://github.com/CodyQin/zh-decision-bench)**<br>
  面向中文任务的决策模型校准基准（语音和客服路由、紧急程度、诈骗识别、上报）：向 Jev 和开源模型提出 choice、noul、score 问题，报告准确率、校准误差、选项顺序翻转率和繁体中文翻转率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub><br>
  <sub>`基准测试` · CodyQin · `Py` · `choice` · `noul` · `score` · [调用点](https://github.com/CodyQin/zh-decision-bench/blob/HEAD/src/jev_adapter.py)，2026-11-15 模型阅读</sub>

  > NeoHorse-Jev-4B、Laya、用 logit 探针的 Qwen 以及其他开源模型都不是 Jev，成绩是作者自己跑的。README 有英文和中文。本条目由 AI 助手根据发现队列（issue #14）起草，于 2026-11-15 阅读了 README 和所引文件；维护者尚未亲自阅读调用点。

- **[Probing Jev's behaviour with repeated API calls](https://github.com/ahastudio/til)**<br>
  独立的韩语实测笔记，报告仅仅把选项顺序倒过来，就能让概率移动到足以翻转 0.9 阈值的程度。<br>
  <sub>`基准测试` · ★100+</sub>

  **注意:** `无许可证` · `宣称未核实`

  > 在所有资料里找到的最具操作价值的工程警示：如果仅仅选项顺序就能把概率推过你的阈值，那你的阈值没有看上去那么稳。这是独立且未被复现的结果，具体幅度请当作指示性数据。

- **[An early-access test of TypeSafe's Jev: calibrated judgments for half a cent](https://lindfors.no/blog/a-first-look-at-typesafes-jev/)**<br>
  找到的最好的独立实测：固定单一模型版本、24 份挪威语文档，开篇就展示了一个模型答错、但同时正确报出低置信度的案例。<br>
  <sub>`基准测试` · Lindfors</sub>

  > 方法论交代干净，并诚实限定为「单日快照」。开篇就摆失败案例，这才让它成为真正的校准检验，而不是一篇软文。

- **[Support-routing benchmark: 100 held-out cases](https://decisionmodelhub.com/benchmarks/support-routing)**<br>
  在 100 条留出的虚构客服消息上，将 Jev 与 Clef、Clef Flash、OpenAI 的 Decisions API 以及 GPT-6 Luna 结构化输出基线进行对比：每条消息路由到五个团队标签之一；所有用例和各模型的作答记录均可下载。 <sub>(机翻)</sub><br>
  <sub>`基准测试` · DecisionModelHub</sub>

  **注意:** `作者自荐`

- **[Testing TypeSafe Jev, Mistral and Gemini for local event validation](https://nearhere.events/blog/typesafe-jev-mistral-gemini-event-validation)**<br>
  找到的唯一三方横评，每个模型分别调过提示词，且明确把范围限定在单一任务上、不做通用排名。<br>
  <sub>`基准测试` · Near Here</sub>

  > 自我限定很规范：这是用例研究，不是模型排行榜。这种克制比数字本身更少见。

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
