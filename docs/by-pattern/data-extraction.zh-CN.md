# 结构化抽取

<sub>[awesome-jev](../../README.zh-CN.md) · [English](data-extraction.md)</sub>

_从杂乱文本中取出类型化字段 —— 靠在候选中选择，而不是生成。_

这个决策的全部已收录例子 —— 共 57 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#结构化抽取)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=data-extraction&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#data-extraction)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#data-extraction)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 4 · 调用点 53 · 接口形态 0 · 仅示例 0 · 独立报告 4 · 负面结果 0 · 未引用文件 4。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [Cookbook: Date extraction](https://docs.typesafe.ai/cookbooks/date_extraction_cookbook) <sub>`官方文档` · `Py`</sub>
- [Cookbook: Pre-parsed value extraction](https://docs.typesafe.ai/cookbooks/pre_parsed_value_extraction_cookbook) <sub>`官方文档` · `Py` · `choice`</sub>
- [Cookbook: Structure recovery](https://docs.typesafe.ai/cookbooks/autoformat) <sub>`官方文档` · `Py`</sub>
- [Cookbook: Structured data extraction cascade](https://docs.typesafe.ai/cookbooks/sde_cascade) <sub>`官方文档` · `Py`</sub>

## 本仓库的示例

本仓库没有这个模式的示例；已有的示例见 [`examples/`](../../examples/)。 <sub>(机翻)</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

- **[Cookbook: Date extraction](https://docs.typesafe.ai/cookbooks/date_extraction_cookbook)** ⭐ — 抽取绝对与相对日期：先问文档里点明了哪些部分，再在代码里做解析与校验，并按置信度决定是否送审。
  <sub>`官方文档` · `Py`</sub>

- **[Cookbook: Pre-parsed value extraction](https://docs.typesafe.ai/cookbooks/pre_parsed_value_extraction_cookbook)** ⭐ — 先用正则找出候选的邮箱、电话、金额，再让模型挑出被问到的那一段，于是代码拿到的是逐字原值。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[Cookbook: Structure recovery](https://docs.typesafe.ai/cookbooks/autoformat)** ⭐ — 用两次请求把丢了格式的纯文本还原成 Markdown：一次把硬换行的段落重新接起来，一次给每个块分类。
  <sub>`官方文档` · `Py`</sub>

- **[Cookbook: Structured data extraction cascade](https://docs.typesafe.ai/cookbooks/sde_cascade)** ⭐ — 「小模型 → 校验 → 推理模型」的两段级联，用一小部分成本拿到接近大推理模型的质量。
  <sub>`官方文档` · `Py`</sub>

- **[ContextGem](https://github.com/shcherbak-ai/contextgem)** — 用 LLM 和决策模型从文档中抽取结构化数据的 Python 框架。配合 Jev 这类决策模型时，它对每个段落提一个是非题，找出每个方面（aspect）对应的条款，并把布尔、标签和评级概念转成 noul、choice 和 score 问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · shcherbak-ai · `Py` · `noul` · `choice` · `score` · 调用点 [`contextgem/internal/base/decision_models.py`](https://github.com/shcherbak-ai/contextgem/blob/HEAD/contextgem/internal/base/decision_models.py)，2026-11-06 模型阅读</sub>

- **[jev-job-search](https://github.com/qbeka/jev-job-search)** — 在编程智能体里运行的求职申请工具：经 TypeSafe 或 OpenRouter 问 Jev 每个职位是否是带薪的软件岗位、级别和入职时间是否合适、技术栈匹配度如何，以及每个表单字段该填哪条已存答案或哪个选项，然后在 Chrome 里填好表单等你确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · qbeka · `TS` · `noul` · `choice` · `score` · 调用点 [`src/jev/client.ts`](https://github.com/qbeka/jev-job-search/blob/HEAD/src/jev/client.ts)，2026-11-19 模型阅读</sub>

- **[jev-voice](https://github.com/kevinbadi/jev-voice)** — 用语音控制 Mac：whisper.cpp 在本地转写，再由一个约 250 毫秒的 Jev 请求把命令变成一个动作及其参数，参数从代码列出的候选中选出，例如已安装的应用。多步任务会在辅助功能树上跑智能体循环，上限为 40 个动作、80 次 Jev 调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · kevinbadi · `Py` · 调用点 [`jev_voice/config.py`](https://github.com/kevinbadi/jev-voice/blob/HEAD/jev_voice/config.py)，2026-09-22 阅读</sub>

- **[jev4pg](https://github.com/Sheltercosmo/jev4pg)** — 为 PostgreSQL 提供自然语言 SQL 和 41 个语义算子。过滤、抽取、排序、匹配和核验以有上限的批次交给 Jev，答案须先通过校验；choice 选项需达 0.55、noul 需达 0.8 才算成立。作者报告其准确率为 98%，pg-jev 的请求路径为 92%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · Sheltercosmo · `Py` · `choice` · `noul` · 调用点 [`sdd/generic/jev.py`](https://github.com/Sheltercosmo/jev4pg/blob/HEAD/sdd/generic/jev.py)，2026-10-26 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevmem](https://github.com/Avinash-jetwani/jevmem)** — 为 Claude Code、Cursor 和 Codex 提供项目记忆：用 Jev 的 noul 判断聊天中的一个决定值不值得保留，保留的写进 JEVMEM.md，相关时再带回来；文件编辑和命令会先对照这些记录检查。作者的测试中，Claude 在 72 次会话里有 66 次遵循了这些决定，不用它时是 28 次，手动维护 CLAUDE.md 时是 67 次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · avinash-jetwani · `TS` · 调用点 [`src/jev.ts`](https://github.com/Avinash-jetwani/jevmem/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[jev playground (deepdave98)](https://github.com/deepdave98/jev-playground)** — 每周一个的市场销售（GTM）实验，均用 Jev 完成并与 Claude 对比：线索分拣和路由、交易风险、回复分拣、从通话摘要中提取 MEDDPICC 字段、重复账户识别、已流失交易的重新激活，另有一个 MCP 服务器。共享客户端在取整前减去实测的 0.30 分数偏差。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · deepdave98 · `Py` · `noul` · `choice` · `score` · 调用点 [`common/jev.py`](https://github.com/deepdave98/jev-playground/blob/HEAD/common/jev.py)，2026-10-31 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-apply](https://github.com/theadaply/jev-apply)** — 面向命令行智能体的求职申请技能，会记住你的答案：Jev 为 Greenhouse、Ashby 或 Lever 表单的每个字段挑选合适的已存答案，并始终提供“都不合适”的出口；置信度低于阈值时，该字段交回给你，而不是去猜。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · theadaply · `JS` · `choice` · `noul` · 调用点 [`src/jev/client.mjs`](https://github.com/theadaply/jev-apply/blob/HEAD/src/jev/client.mjs)，2026-11-03 模型阅读</sub>

- **[jev-canvas](https://github.com/gaborishka/jev-canvas)** — 用语音加手指指向在 tldraw 画布上作画：由 Jev 决定动作与目标。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · gaborishka · `JS` · 调用点 [`server/decide.js`](https://github.com/gaborishka/jev-canvas/blob/HEAD/server/decide.js)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-design](https://github.com/bilune/jev-design)** — 让 Jev 设计仪表盘的实验：根据一句话的设计要求（例如“一本 18 世纪的印刷书”），分两轮发出 choice、score 和是非题，从人工编写的目录中选出每一个视觉参数（颜色、字体、圆角、图标），再由引擎把它们应用到一个 Next.js 控制台上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bilune · `TS` · `choice` · `score` · `noul` · 调用点 [`src/design/jev/generate.ts`](https://github.com/bilune/jev-design/blob/HEAD/src/design/jev/generate.ts)，2026-10-30 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-macos-loop](https://github.com/jcpsimmons/jev-macos-loop)** — 面向 Apple 芯片上原生 macOS 应用的 computer use 智能体：由 OmniParser CoreML、Apple Vision OCR 和辅助功能标签在本机找出窗口里的控件，再由 Jev 根据观察到的文字（从不看像素）用 choice 选下一步动作。输入前有防护检查，基准测试核对的是实际结果，而不是 Jev 的 DONE 判断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jcpsimmons · `JS` · 调用点 [`src/providers.mjs`](https://github.com/jcpsimmons/jev-macos-loop/blob/HEAD/src/providers.mjs)，2026-09-22 阅读</sub>

- **[jeveryword](https://github.com/jkrup/jeveryword)** — 用 Jev 做文本抽取：字段抽取、PII 检测与逐字引文。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jkrup · `JS` · 调用点 [`src/client.mjs`](https://github.com/jkrup/jeveryword/blob/HEAD/src/client.mjs)，2026-09-22 阅读</sub>

- **[jevfill](https://github.com/imohitmayank/jevfill)** — 一个 Chrome 扩展：用 Jev 根据零散的文字笔记自动填写网页表单。把个人信息以纯文本粘贴一次即可，无需结构化档案，随时按需填表。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · imohitmayank · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/imohitmayank/jevfill/blob/HEAD/src/jev/client.ts)，2026-09-24 阅读</sub>

- **[jevgraph](https://github.com/chenmingtang830/jevgraph)** — 用类型化 Jev 关系决策构建有证据支撑的知识图谱。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · chenmingtang830 · `Py` · 调用点 [`src/jevgraph/benchmark.py`](https://github.com/chenmingtang830/jevgraph/blob/HEAD/src/jevgraph/benchmark.py)，2026-09-22 阅读</sub>

- **[JevNext](https://github.com/bring-ai/jevnext)** — 只用普通的 Choice 调用从 Jev 得到数值：每次调用选出一个子区间或下一位小数，沿多叉树一路走到有限精度的数值，无需训练，也不需要 logits。在算术、token 计费以及 CarRacing、LunarLander 等连续游戏控制上做了演示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bring-ai · `Py` · `choice` · 调用点 [`src/jev_numeric/client.py`](https://github.com/bring-ai/jevnext/blob/HEAD/src/jev_numeric/client.py)，2026-11-04 模型阅读</sub>

- **[JevSpan](https://github.com/lzq-0529/jev-span)** — 中英文零样本命名实体识别：代码按标点列出带精确字符位置的候选片段，由 Jev 的 choice 问题为每种实体类型提名窗口、核验每个候选（该类型、none、mixed 或 partial）并选出准确边界，每个实体都保留概率和决策过程。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · lzq-0529 · `Py` · `choice` · 调用点 [`src/jevspan/jev_client.py`](https://github.com/lzq-0529/jev-span/blob/HEAD/src/jevspan/jev_client.py)，2026-09-30 阅读 · ⚠ `疑似 AI 生成` `作者自荐`</sub>

- **[jot](https://github.com/runta-dev/jot)** — 第一个面向 Jev 的通用 System One 智能体。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · runta-dev · `TS` · 调用点 [`packages/jev-core/src/typesafe.ts`](https://github.com/runta-dev/jot/blob/HEAD/packages/jev-core/src/typesafe.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Natural Language Logic Interpreter](https://github.com/narphorium/nl-logic-interpreter)** — 用自然英语书写事实和规则的单步逻辑解释器：它像 Prolog 一样用 SLD 归结证明目标，但合一由 Jev 完成：用一个 choice 判断两句话是什么关系，用 noul 判断它们是否陈述同一事实，再用 choice 把每个变量绑定到一个短语上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · narphorium · `TS` · `choice` · `noul` · 调用点 [`src/server/aiUnifier.ts`](https://github.com/narphorium/nl-logic-interpreter/blob/HEAD/src/server/aiUnifier.ts)，2026-11-08 模型阅读</sub>

- **[smart-paste](https://github.com/nomanjack/smart-paste)** — 根据粘贴的文本自动填写表单：把表单标题、字段标签和你的文字交给 TypeSafe，插入匹配到的值，提交前由你检查。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · nomanjack · `JS` · 调用点 [`worker.js`](https://github.com/nomanjack/smart-paste/blob/HEAD/worker.js)，2026-09-24 阅读</sub>

- **[ask-jev](https://github.com/logicrw/ask-jev)** — 只用标准库的命令行工具，在 280 毫秒的建议预算内把智能体的小判断交给 Jev：choose（choice）、check（用 noul 判断证据是否支持某个说法）、score、最多 32 题的 batch，以及 purify：对每段文字问一个 noul，只保留相关的原文行。失败即放行，由智能体做决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · logicrw · `Py` · 调用点 [`scripts/jev_context.py`](https://github.com/logicrw/ask-jev/blob/HEAD/scripts/jev_context.py)，2026-09-24 阅读</sub>

- **[ComfyUI-Jev](https://github.com/hndrr/ComfyUI-Jev)** — ComfyUI 自定义节点：Jev Interpret 在候选里做选择、判断条件、给文本打分、从文本中挑出数值（choice、noul、score）；Jev Skill Choice 为请求挑选本地 SKILL.md 技能；结果再传给其他节点。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hndrr · `Py` · `choice` · `noul` · `score` · 调用点 [`api.py`](https://github.com/hndrr/ComfyUI-Jev/blob/HEAD/api.py)，2026-11-13 模型阅读</sub>

- **[DuckDB Dual Cognition](https://github.com/prasanthj/duckdb-dual-cognition)** — 原生 DuckDB 扩展：用 SQL 函数批量对每一行问 Jev choice、score 和 noul，包括从候选里为一行挑出外键，或答 ambiguous、no_match；只有置信度低于阈值的行才交给 OpenAI 模型去推理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · prasanthj · `C++` · `choice` · `score` · `noul` · 调用点 [`src/dc_extension.cpp`](https://github.com/prasanthj/duckdb-dual-cognition/blob/HEAD/src/dc_extension.cpp)，2026-11-11 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[ex-regex](https://github.com/nothans/ex-regex)** — 形似 re 模块的 Python 库，其查找、替换、切分、过滤和提取都按语义判断每个匹配：由 Jev 判断输入里的候选片段，所以每个匹配都是带偏移量的原文切片，绝不会编造文本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nothans · `Py` · `noul` · `choice` · `score` · 调用点 [`src/exregex/backends.py`](https://github.com/nothans/ex-regex/blob/HEAD/src/exregex/backends.py)，2026-11-11 模型阅读</sub>

- **[Factbag](https://github.com/factbag/factbag)** — 一个把文档变成证据的 TypeScript 库：Jev 判断每个段落对你定义的每条主张是支持、反驳还是无关，再由你的规则把这些证据与你自己的事实结合，得出可追溯来源的结论（真、假、冲突或未知）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · factbag · `TS` · `choice` · `noul` · 调用点 [`providers/jev/src/index.ts`](https://github.com/factbag/factbag/blob/HEAD/providers/jev/src/index.ts)，2026-11-25 模型阅读</sub>

- **[fndds-matcher-jev](https://github.com/braydenabo/fndds-matcher-jev)** — 把“花生酱饼干”这类自由文本食物描述对应到美国农业部 FNDDS 食物编码：先由检索步骤挑出 30 个可能的食物，再由 Jev 选出匹配的一项，或判断都不合适。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · braydenabo · `Py` · `choice` · `noul` · 调用点 [`jevmatcher/jev.py`](https://github.com/braydenabo/fndds-matcher-jev/blob/HEAD/jevmatcher/jev.py)，2026-12-13 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jev Evaluation Lab](https://github.com/marchexe/jev-evaluation-lab)** — 一个研究 Jev 的工作区：分析 AI 系统描述，用 Jev 问题在合成文档中查找证据，并把结果与人工审查比较；还包含一个用于法规评估的文档检查演示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · marchexe · `JS` · `noul` · `choice` · `score` · 调用点 [`src/system-one.js`](https://github.com/marchexe/jev-evaluation-lab/blob/HEAD/src/system-one.js)，2026-12-20 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev research paper package](https://github.com/Jev-Engineering/paper-package)** — 一份关于用基于 DSPy 的问题优化器改进 Jev 决策的实证论文的手稿草稿与可复现证据；主要发现是在固定划分上实体匹配有小幅提升，而关系验证未显示确定的提升。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · Jev-Engineering · `Py` · `choice` · 调用点 [`graph_synthesis/dspy_jev_optimizer/providers.py`](https://github.com/Jev-Engineering/paper-package/blob/HEAD/graph_synthesis/dspy_jev_optimizer/providers.py)，2027-01-01 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jev × DimABSA](https://github.com/zhangyiqun018/jev-dimabsa)** — 只用 Jev、不生成文本也不微调的 SemEval-2026 任务 3（DimABSA）参赛系统：用 score 把每个方面词的效价和唤醒度放到 1 到 9 的刻度上，再用 choice 和 noul 抽取方面词、观点词和类别组成的三元组与四元组。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · zhangyiqun018 · `Py` · `score` · `choice` · `noul` · 调用点 [`jev/client.py`](https://github.com/zhangyiqun018/jev-dimabsa/blob/HEAD/jev/client.py)，2026-11-10 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-box-tracking](https://github.com/BenCaunt/jev-box-tracking)** — 实时目标跟踪器：针对摄像头的一帧问 Jev 两个问题，用 noul 判断指定物体是否在画面里，再用 box 问题问它在哪里；在较慢的答案之间由光流和卡尔曼滤波补位，答案到达时回退到它所对应的那一帧再重算。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · BenCaunt · `Py` · `noul` · 调用点 [`src/jev_box_tracking/client.py`](https://github.com/BenCaunt/jev-box-tracking/blob/HEAD/src/jev_box_tracking/client.py)，2026-11-10 模型阅读</sub>

- **[jev-calorie-checker](https://github.com/ParsaBordbar/jev_calorie_checker)** — 一个波斯菜热量查询工具：你用波斯语或英语输入吃了什么，由 Jev 判断每一项是不是食物、对应波斯食物数据库中的哪一条、措辞意味着几份，工具再算出总热量。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ParsaBordbar · `TS` · `noul` · `choice` · `score` · 调用点 [`src/jev.ts`](https://github.com/ParsaBordbar/jev_calorie_checker/blob/HEAD/src/jev.ts)，2026-12-13 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-data-questions](https://github.com/narulaskaran/jev-data-questions)** — 带上数据集，看到合适的图表：界面检查 CSV 的结构并提出洞察，由 Jev 填入具体数值。 <sub>(机翻)</sub>
  <sub>`开源项目` · narulaskaran · `TS` · 调用点 [`src/server/jev.ts`](https://github.com/narulaskaran/jev-data-questions/blob/HEAD/src/server/jev.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-demos](https://github.com/DataGobes/jev-demos)** — 五个演示：Cringe-o-Meter 用八个并行判断给 LinkedIn 草稿打分；semsql 把 jev_noul、jev_choice、jev_score 做成 DuckDB 的 SQL 函数；VISUALIZE 让 Jev 判断哪种图表能回答问题；用英语句子写的 dbt 测试；以及在 Databricks 上的同类做法。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · DataGobes · `Py` · `noul` · `choice` · `score` · 调用点 [`02-semsql/src/semsql/backend.py`](https://github.com/DataGobes/jev-demos/blob/HEAD/02-semsql/src/semsql/backend.py)，2026-11-14 模型阅读</sub>

- **[jev-dom](https://github.com/eralabs-ai/jev-dom)** — 让 Jev 通过 DOM 操作任意网页：读取页面上的控件后，由 Jev 用选择题挑出要用的控件并填好参数；jev-webmcp-extension 做的是同样的事，但只适用于提供 WebMCP 工具的网站。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · eralabs-ai · `JS` · `choice` · `noul` · 调用点 [`src/jev.js`](https://github.com/eralabs-ai/jev-dom/blob/HEAD/src/jev.js)，2026-12-20 模型阅读</sub>

- **[jev-dynamic-ui](https://github.com/felixglush/jev-dynamic-ui)** — 一个银行业务聊天界面，根据客户输入打开对应的预制表单并预先填写：Jev 用选择题从十四种操作中选出一种并填写选项字段，微调模型填写自由文本字段，消息未提及的内容留空。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · felixglush · `TS` · `choice` · `score` · 调用点 [`src/lib/jev/classify.ts`](https://github.com/felixglush/jev-dynamic-ui/blob/HEAD/src/lib/jev/classify.ts)，2026-12-23 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-information-extraction](https://github.com/abhishekmamdapure/jev-information-extraction)** — 解析 PDF 并抽取相关信息。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · abhishekmamdapure · `Py` · 调用点 [`backend/main.py`](https://github.com/abhishekmamdapure/jev-information-extraction/blob/HEAD/backend/main.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-mcp-dispatcher](https://github.com/abhishekashokvkumar/jev-mcp-dispatcher)** — 完全由 Jev 驱动的自然语言 MCP 工具分发器，不用通用 LLM。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · abhishekashokvkumar · `Py` · 调用点 [`jev_mcp_dispatcher.py`](https://github.com/abhishekashokvkumar/jev-mcp-dispatcher/blob/HEAD/jev_mcp_dispatcher.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-table-import-mapper](https://github.com/DuvInc/jev-table-import-mapper)** — 把用户上传的 CSV 列映射到你自己的字段：Jev 用是非题判断哪一列对应哪个字段，库据此填好映射界面，并给出每个匹配的把握程度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · DuvInc · `JS` · `noul` · 调用点 [`lib/jev.mjs`](https://github.com/DuvInc/jev-table-import-mapper/blob/HEAD/lib/jev.mjs)，2026-12-20 模型阅读</sub>

- **[jev-vs-pii](https://github.com/alanviollier/jev-vs-pii)** — 测量 Jev 找出需要遮蔽的个人信息的能力，与 Presidio、GLiNER、正则以及当下的 LLM 对比，数据是法院判决和合成文本。Jev 用 noul 和 choice 问题判断段落里哪些词能识别出某人、属于哪类信息。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · alanviollier · `Py` · `noul` · `choice` · 调用点 [`jev_vs_pii/clients/decisions.py`](https://github.com/alanviollier/jev-vs-pii/blob/HEAD/jev_vs_pii/clients/decisions.py)，2026-11-17 模型阅读</sub>

- **[jevextract](https://github.com/gabazureus/jevextract)** — 一个有依据的信息抽取库：代码按 YAML 模式从文本中提出带精确偏移的候选片段，由 Jev 以 choice 和 noul 问题判断每个片段属于哪一类（或都不是）及其封闭集合属性，因此每条抽取结果都是原文的子串。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gabazureus · `Py` · `choice` · `noul` · 调用点 [`src/jevextract/deciders.py`](https://github.com/gabazureus/jevextract/blob/HEAD/src/jevextract/deciders.py)，2026-11-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[JevNER](https://github.com/vortezwohl/JevNER)** — 基于 TypeSafe Python SDK 的零样本多语言命名实体识别：在滑动窗口上，System One 模型对每个词元回答一个 noul，判断它是否属于某个实体；代码把命中的词元拼成片段，再对每个片段用一个 choice 选出实体类型，最终得到嵌套的实体树。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · vortezwohl · `Py` · `noul` · `choice` · 调用点 [`jevner/ner.py`](https://github.com/vortezwohl/JevNER/blob/HEAD/jevner/ner.py)，2026-12-03 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[JEVsnap](https://github.com/brainstormity/jevsnap)** — 适用于 macOS、Linux 和 Windows 的截图热键：图片进入剪贴板前先涂黑密钥和个人信息；本地规则之后，Jev 用 noul 判断哪些 OCR 文本行和单词要隐藏，可选的视觉检查再用 box 问题找出剩下的部分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · brainstormity · `TS` · `noul` · `choice` · 调用点 [`desktop/src/core/jevClient.ts`](https://github.com/brainstormity/jevsnap/blob/HEAD/desktop/src/core/jevClient.ts)，2026-11-10 模型阅读 · ⚠ `仅一次提交`</sub>

- **[JevSQL](https://github.com/EugeneBoondock/jevsql)** — 为 SQLite 和已授权的数据行集合加入 Jev 判断：SQL 函数会问 Jev 两条记录是否为同一实体、应选取哪段原文、某段文字对问题的回答程度如何、证据是否仍支持某个论断，不确定的结果进入复核队列。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · EugeneBoondock · `JS` · `noul` · `choice` · `score` · 调用点 [`src/client.mjs`](https://github.com/EugeneBoondock/jevsql/blob/HEAD/src/client.mjs)，2026-12-06 模型阅读</sub>

- **[jevsume](https://github.com/unownone/jevsume)** — 由 Jev 驱动的 ATS 友好简历评审。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · unownone · `TS` · 调用点 [`packages/jev/http.ts`](https://github.com/unownone/jevsume/blob/HEAD/packages/jev/http.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Medplum Provider + Jev](https://github.com/vintasoftware/medplum-provider-jev)** — Medplum Provider App 里的引导式演示：一次随访结束时，Medplum Bot 问 Jev 病历里每种药物的剂量是否与外院出院小结一致（choice）、哪一句写了剂量（choice），以及病历是否提到住院（noul）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · vintasoftware · `TS` · `choice` · `noul` · 调用点 [`provider/bots/consistency.ts`](https://github.com/vintasoftware/medplum-provider-jev/blob/HEAD/provider/bots/consistency.ts)，2026-11-15 模型阅读 · ⚠ `无许可证` `厂商自报数据`</sub>

- **[pgdocket](https://github.com/ElyasEbrahim/pgdocket)** — 面向 Postgres 的持久化决策：你只需对数据行声明一次问题（例如某条投诉是否与催债有关），pgdocket 就向 Jev 提问，把每个答案作为带版本的数据保存，在行变化时保持更新，并用你自己的标签做校准。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ElyasEbrahim · `Py` · `noul` · `choice` · 调用点 [`pgdocket/backend.py`](https://github.com/ElyasEbrahim/pgdocket/blob/HEAD/pgdocket/backend.py)，2026-12-19 模型阅读</sub>

- **[question-kit](https://github.com/Engid/question-kit)** — 面向 Jev 的 TypeScript 构件库，Python 移植版在预览中；其中包括一个服务智能体：你把服务描述成数据，由代码执行流程，Jev 读取客户的每一轮发言，判断意图、某一步需要的值以及流程没写明的判断，每个结论都要过置信度关卡。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Engid · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/question-kit/core/typesafe.ts`](https://github.com/Engid/question-kit/blob/HEAD/packages/question-kit/core/typesafe.ts)，2026-11-11 模型阅读</sub>

- **[Resurface](https://github.com/dolevhayut/resurface)** — 在你已有的候选人数据库上做简历筛选：LLM 为每个职位写一次筛选问题，Jev 以选择题和是非题为每份简历作答，每个答案都引用简历中能证明它的那一行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dolevhayut · `TS` · `choice` · `noul` · 调用点 [`src/lib/providers.ts`](https://github.com/dolevhayut/resurface/blob/HEAD/src/lib/providers.ts)，2026-12-08 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Second Judge](https://github.com/xenstar/second-judge)** — 面向编程智能体的 MCP 服务器：12 个类型化工具向 Jev 提出 Choice、Score 和 Noul 问题，用于对照证据核查声明、在不可信内容进入上下文前进行筛查、审查 diff，并对完成声明设门；格式错误或低置信度的回答按失败关闭处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · xenstar · `TS` · `choice` · `score` · `noul` · 调用点 [`src/server.ts`](https://github.com/xenstar/second-judge/blob/HEAD/src/server.ts)，2026-12-16 模型阅读 · ⚠ `作者自荐`</sub>

- **[smoking-extraction-benchmark](https://github.com/vclic/smoking-extraction-benchmark)** — 合成的吸烟史抽取基准：对比 Jev 与 OpenAI 结构化输出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · vclic · `Py` · 调用点 [`smoking_eval/providers.py`](https://github.com/vclic/smoking-extraction-benchmark/blob/HEAD/smoking_eval/providers.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[tf-jev](https://github.com/alexsosn/tf-jev)** — 一个实验性的 Text-Fabric 语料检索自然语言编译器：Jev 针对语料结构和检索到的候选做有限的选择题和是非题决策，类型化结果再被确定性地编译成原生检索语法，而不是让模型直接写查询。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · alexsosn · `Py` · `choice` · `noul` · 调用点 [`src/tf_jev/jev.py`](https://github.com/alexsosn/tf-jev/blob/HEAD/src/tf_jev/jev.py)，2026-12-07 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[tinystruct-typesafe](https://github.com/tinystruct/tinystruct-typesafe-sdk)** — 让自然语言调用现有的 tinystruct @Action 方法，由 Jev 充当分发器：用一个 choice 选出动作，每个参数要么来自对枚举常量的 choice，要么是布尔值或集合成员的 noul，要么是对输入片段的 choice。置信度低时拒绝执行或请求确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · tinystruct · `Java` · `choice` · `noul` · 调用点 [`tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java`](https://github.com/tinystruct/tinystruct-typesafe-sdk/blob/HEAD/tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java)，2026-11-23 模型阅读</sub>

- **[typesafe-ai-jev-example](https://github.com/ItBayMax/typesafe-ai-jev-example)** — Jev 的动手演示：六个可运行示例与四则实战笔记。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · itbaymax · `Py` · 调用点 [`lib/typesafe_client.py`](https://github.com/ItBayMax/typesafe-ai-jev-example/blob/HEAD/lib/typesafe_client.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[typesafe-ai-playground](https://github.com/markjaquith/typesafe-ai-playground)** — 围绕 Jev 做实验的 playground。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · markjaquith · `Rs` · 调用点 [`src/typesafe.rs`](https://github.com/markjaquith/typesafe-ai-playground/blob/HEAD/src/typesafe.rs)，2026-09-22 阅读</sub>

- **[Vellum](https://github.com/sanity-labs/vellum)** — 把 Markdown 映射成 Sanity 文档，全程不生成文字：它问 Jev 每个字段由哪个块提供、每个块属于哪个字段（choice），有争议的配对是否正确（noul），以及页面构建器的区块如何嵌套；被选中的文字由代码复制。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sanity-labs · `TS` · `choice` · `noul` · 调用点 [`src/engine/jev/jev.ts`](https://github.com/sanity-labs/vellum/blob/HEAD/src/engine/jev/jev.ts)，2026-11-16 模型阅读 · ⚠ `厂商自报数据`</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
