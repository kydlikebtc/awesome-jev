# 分类

<sub>[awesome-jev](../../README.zh-CN.md) · [English](classification.md)</sub>

_把条目归入分类体系，包括用概率遍历的深层层级。_

这个决策的全部已收录例子 —— 共 387 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#分类)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=classification&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#classification)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#classification)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 4 · 调用点 372 · 接口形态 6 · 仅示例 0 · 独立报告 42 · 负面结果 2 · 未引用文件 9。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [WorkflowEvals](https://github.com/typesafe-ai/workflowevals) <sub>`基准测试` · `Py` · `noul` · `choice` · `score` · ⚠ `仅一次提交` `厂商自报数据`</sub>
- [Cookbook: Classification using confidence](https://docs.typesafe.ai/cookbooks/classification_using_confidence) <sub>`官方文档` · `Py` · `choice`</sub>
- [Cookbook: Hierarchical classification](https://docs.typesafe.ai/cookbooks/hierarchical_classification) <sub>`官方文档` · `Py` · `choice`</sub>
- [Cookbook: Knowledge graph entity alignment](https://docs.typesafe.ai/cookbooks/entity_alignment) <sub>`官方文档` · `Py` · `score`</sub>
- [Cookbook: Structure recovery](https://docs.typesafe.ai/cookbooks/autoformat) <sub>`官方文档` · `Py`</sub>

## 本仓库的示例

本仓库没有这个模式的示例；已有的示例见 [`examples/`](../../examples/)。 <sub>(机翻)</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](../benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

- **[WorkflowEvals](https://github.com/typesafe-ai/workflowevals)** ⭐ — TypeSafe 用于复现其 WorkflowEvals 评测网站的代码：四个业务流程（发票审批与欺诈分拣、客服路由与处置、智能体运行中的动作选择、安全告警分拣），共 705 个案例，以 OpenAI、Anthropic 及共识结果为参考来评分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · typesafe-ai · `Py` · `noul` · `choice` · `score` · 调用点 [`core/clients.py`](https://github.com/typesafe-ai/workflowevals/blob/HEAD/core/clients.py)，2026-11-02 模型阅读 · ⚠ `仅一次提交` `厂商自报数据`</sub>

- **[Cookbook: Classification using confidence](https://docs.typesafe.ai/cookbooks/classification_using_confidence)** ⭐ — 把年报分入 75 个行业组，再根据答案自身的置信度决定：报这个细分组，还是退回上一层的大类。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[Cookbook: Hierarchical classification](https://docs.typesafe.ai/cookbooks/hierarchical_classification)** ⭐ — 用对 Choice 概率做并行 beam search 的方式，遍历专利、零售、生物医学、源码这几套很深的分类体系。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[Cookbook: Knowledge graph entity alignment](https://docs.typesafe.ai/cookbooks/entity_alignment)** ⭐ — 判断两份商品目录间 450 个候选配对里哪些指的是同一个东西 —— 一个 Score 就够，它的三级正好对应三种可执行动作。
  <sub>`官方文档` · `Py` · `score`</sub>

- **[Cookbook: Structure recovery](https://docs.typesafe.ai/cookbooks/autoformat)** ⭐ — 用两次请求把丢了格式的纯文本还原成 Markdown：一次把硬换行的段落重新接起来，一次给每个块分类。
  <sub>`官方文档` · `Py`</sub>

- **[Inbox Zero: seven email decisions](https://github.com/elie222/inbox-zero)** — 七个互不相同的邮件决策，每个都有自己单独设定的阈值，任何出错都回落到普通 LLM。
  <sub>`开源项目` · ★10k+ · `TS` · `choice` · `noul` · 调用点 [`apps/web/utils/decision-model/decision-model.ts`](https://github.com/elie222/inbox-zero/blob/HEAD/apps/web/utils/decision-model/decision-model.ts)，2026-11-05 模型阅读</sub>

- **[json-render](https://github.com/vercel-labs/json-render)** — Vercel Labs 的生成式 UI 框架。实验里 Jev 不逐 token 写 JSON，只负责选组件、属性和布局。
  <sub>`开源项目` · ★10k+ · Vercel Labs · `TS` · `choice` · 调用点 [`apps/web/lib/jev/compose.ts`](https://github.com/vercel-labs/json-render/blob/HEAD/apps/web/lib/jev/compose.ts)，2026-09-22 阅读</sub>

- **[worldmonitor: news threat classification](https://github.com/koala73/worldmonitor)** — 用两个 Choice 判断威胁等级与类别；盲测发现 Jev 只是与原有模型打平，于是一直保持影子运行。
  <sub>`基准测试` · ★10k+ · `TS` · `choice` · 调用点 [`shared/jev-classify.js`](https://github.com/koala73/worldmonitor/blob/HEAD/shared/jev-classify.js)，2026-09-22 阅读 · 作者结论：不利（作者自述，未经本仓库复现） · ⚠ `仅影子运行`</sub>

- **[ContextGem](https://github.com/shcherbak-ai/contextgem)** — 用 LLM 和决策模型从文档中抽取结构化数据的 Python 框架。配合 Jev 这类决策模型时，它对每个段落提一个是非题，找出每个方面（aspect）对应的条款，并把布尔、标签和评级概念转成 noul、choice 和 score 问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · shcherbak-ai · `Py` · `noul` · `choice` · `score` · 调用点 [`contextgem/internal/base/decision_models.py`](https://github.com/shcherbak-ai/contextgem/blob/HEAD/contextgem/internal/base/decision_models.py)，2026-11-06 模型阅读</sub>

- **[pg-jev](https://github.com/realZachi/pg-jev)** — 一个真正的 PostgreSQL 扩展，把三个原语暴露成 SQL 函数 —— 语义判断可以直接写进任意行类型的 WHERE 子句。
  <sub>`开源项目` · ★1k+ · `Py` · `sh` · `choice` · `score` · `noul` · 调用点 [`sql/jev--0.2.0.sql`](https://github.com/realZachi/pg-jev/blob/HEAD/sql/jev--0.2.0.sql)，2026-09-22 阅读</sub>

- **[332_lab-jev-chat](https://github.com/Liyucheng1997/332_lab-jev-chat)** — 电脑版微信助手：由 Jev 判断每条消息的意图，DeepSeek 给出建议回复。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · liyucheng1997 · `Kt` · 调用点 [`windows/jev_windows/jev_api.py`](https://github.com/Liyucheng1997/332_lab-jev-chat/blob/HEAD/windows/jev_windows/jev_api.py)，2026-09-24 阅读</sub>

- **[Blink](https://github.com/ellipsis-dev/blink)** — 把 Jev 当代码库导航器。每走到一层目录，就判断哪些文件和当前问题最相关，再继续往下找。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · 调用点 [`src/search.ts`](https://github.com/ellipsis-dev/blink/blob/HEAD/src/search.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[classifier-dev](https://github.com/mrmps/classifier-dev)** — 基于纯 HTTP 的零样本文本分类，无需密钥或注册：传入标签和文本，返回一个标签和校准过的置信度，一次请求可含一千条文本。两个档位都由 Jev 作答：每条文本一个 choice，多标签时每个标签一个 noul；smart 档会把置信度低于 0.7 的答案交给推理模型重答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · mrmps · `TS` · 调用点 [`src/jev.ts`](https://github.com/mrmps/classifier-dev/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[Claude x Jev](https://github.com/charlesdove977/claude-x-jev)** — Claude Code 技能及配套命令：由 Jev（经 OpenRouter）负责分拣，Claude 负责写作。可以批量分类、核查或打分，只把不确定的条目交给 Claude，核对 Claude 的草稿，并用 PreToolUse 钩子把关工具调用，询问该调用能否撤销、是否服务于当前任务。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · charlesdove977 · `Py` · `choice` · `noul` · `score` · 调用点 [`skill/scripts/jev.py`](https://github.com/charlesdove977/claude-x-jev/blob/HEAD/skill/scripts/jev.py)，2026-10-30 模型阅读 · ⚠ `营销内容`</sub>

- **[crush-monitor](https://github.com/FerryCorleone/crush-monitor)** — 在本机运行的网页工具，分析你粘贴的与心仪对象的微信聊天记录。对每条消息，Jev 在 12 类情绪和 35 类意图中给出概率，各展示最高的三项，并为好感信号和你自己的回复打分（回复按 SSS 到 D 分档）。也可以改用文本 LLM 代替 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · ferrycorleone · `TS` · 调用点 [`server/provider-config.ts`](https://github.com/FerryCorleone/crush-monitor/blob/HEAD/server/provider-config.ts)，2026-09-24 阅读</sub>

- **[dasheng](https://github.com/wquguru/dasheng)** — 英文朗读练习：流式 ASR 模型负责转写，对齐找出念得不一样的词，只把这些词交给 Jev 判：用 noul 判断是不是同一个词，用 choice 判断错误类型，再用 1 到 5 分的 score 判断整句意思是否走样。发音不打分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · wquguru · `JS` · 调用点 [`lib/jev.js`](https://github.com/wquguru/dasheng/blob/HEAD/lib/jev.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[docjev](https://github.com/jerryjliu/docjev)** — 对 PDF、DOCX 和 PPTX 文件做分类和切分：LiteParse 在本地提取每页文字，然后 Jev 用一个 choice 按你的规则选出文档类别；对多文档合订本则逐页回答一个类别 choice 和一个“新文档是否从这里开始”的 noul。其报告涵盖 40 份真实 PDF。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · jerryjliu · `Py` · 调用点 [`src/jev_docs/engines/jev.py`](https://github.com/jerryjliu/docjev/blob/HEAD/src/jev_docs/engines/jev.py)，2026-09-22 阅读</sub>

- **[jev-arena](https://github.com/NanmiCoder/jev-arena)** — Jev 模型介绍与实测：通过 Choice / Score / Noul 将自然语言转为带类型的判断与概率，用于分类、评分和路由；支持与 DeepSeek 等模型对比评论打标、速度与结果，含 CSV/Excel 导入、原速回放与离线报告。
  <sub>`基准测试` · ★100+ · nanmicoder · `JS` · 调用点 [`src/backends/jev.mjs`](https://github.com/NanmiCoder/jev-arena/blob/HEAD/src/backends/jev.mjs)，2026-09-24 阅读</sub>

- **[Jev-Code-Reviewer](https://github.com/egma-ai/jev-code-reviewer)** — 用于审阅编程 Agent 所提 PR 的本地工具：按书面的优先级规则，用 Jev 的 choice 把每处改动分为 P0、P1 或 P2，默认只显示 P0。不会向 GitHub 发布任何内容。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · egma-ai · `JS` · `choice` · 调用点 [`src/providers.mjs`](https://github.com/egma-ai/jev-code-reviewer/blob/HEAD/src/providers.mjs)，2026-10-24 模型阅读</sub>

- **[Jev-Interaction](https://github.com/native-bond-lab/Jev-Interaction)** — 一个全双工语音框架，把话轮交替写成交给 Jev 的问题：根据实时转写，它询问用户是否说完、用户在智能体说话时插进来的话意味着什么、通话处于哪种节奏，以及该等待、让出、插话还是回一声“嗯”，而措辞由任意语言模型来写。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · native-bond-lab · `Py` · `choice` · 调用点 [`jev_interaction/judge/client.py`](https://github.com/native-bond-lab/Jev-Interaction/blob/HEAD/jev_interaction/judge/client.py)，2026-11-27 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-job-search](https://github.com/qbeka/jev-job-search)** — 在编程智能体里运行的求职申请工具：经 TypeSafe 或 OpenRouter 问 Jev 每个职位是否是带薪的软件岗位、级别和入职时间是否合适、技术栈匹配度如何，以及每个表单字段该填哪条已存答案或哪个选项，然后在 Chrome 里填好表单等你确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · qbeka · `TS` · `noul` · `choice` · `score` · 调用点 [`src/jev/client.ts`](https://github.com/qbeka/jev-job-search/blob/HEAD/src/jev/client.ts)，2026-11-19 模型阅读</sub>

- **[jev-mcp](https://github.com/jkudish/jev-mcp)** — 现成的 Agent 判断工具箱：事实核验、内容筛查、语义排序、分类和信息提取，各自独立成工具。
  <sub>`插件` · ★100+ · `JS` · `choice` · `score` · `noul` · 调用点 [`src/provider.ts`](https://github.com/jkudish/jev-mcp/blob/HEAD/src/provider.ts)，2026-09-22 阅读</sub>

- **[Jev-X-Sentiment-Analysis](https://github.com/brainstormity/Jev-X-Sentiment-Analysis)** — 按需使用的加密市场情报终端：选定币种和推文样本数量，Jev 结合行情、资金费率与社交情绪给出买入、卖出、持有或止盈的决策卡片，不会自动下单。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · brainstormity · `Py` · 调用点 [`app/services/typesafe_service.py`](https://github.com/brainstormity/Jev-X-Sentiment-Analysis/blob/HEAD/app/services/typesafe_service.py)，2026-09-24 阅读</sub>

- **[jev4pg](https://github.com/Sheltercosmo/jev4pg)** — 为 PostgreSQL 提供自然语言 SQL 和 41 个语义算子。过滤、抽取、排序、匹配和核验以有上限的批次交给 Jev，答案须先通过校验；choice 选项需达 0.55、noul 需达 0.8 才算成立。作者报告其准确率为 98%，pg-jev 的请求路径为 92%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · Sheltercosmo · `Py` · `choice` · `noul` · 调用点 [`sdd/generic/jev.py`](https://github.com/Sheltercosmo/jev4pg/blob/HEAD/sdd/generic/jev.py)，2026-10-26 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jevbox](https://github.com/extend-hq/jevbox)** — 自托管、带权限控制的文档库，搜索由决策模型完成：Jev 用 choice 问题在类别、文档和章节之间做束搜索，为每段来源文字的有用程度打分，并为新文档选文件夹；随后由聊天模型给出带引用的回答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · extend-hq · `TS` · `choice` · `score` · 调用点 [`server/jev.ts`](https://github.com/extend-hq/jevbox/blob/HEAD/server/jev.ts)，2026-11-26 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[Jevmail](https://github.com/fazlerocks/jevmail)** — 一个只读访问的开源 Gmail 分拣工具：对每封邮件，它经 Vercel AI Gateway 问 Jev 应放进五个分类中的哪一个（需回复、通知、促销、销售、垃圾邮件），紧急程度在 1 到 5 之间是多少，以及是否由真人写给你。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · fazlerocks · `TS` · `choice` · `score` · `noul` · 调用点 [`src/lib/classify.ts`](https://github.com/fazlerocks/jevmail/blob/HEAD/src/lib/classify.ts)，2026-12-04 模型阅读</sub>

- **[jevmem](https://github.com/Avinash-jetwani/jevmem)** — 为 Claude Code、Cursor 和 Codex 提供项目记忆：用 Jev 的 noul 判断聊天中的一个决定值不值得保留，保留的写进 JEVMEM.md，相关时再带回来；文件编辑和命令会先对照这些记录检查。作者的测试中，Claude 在 72 次会话里有 66 次遵循了这些决定，不用它时是 28 次，手动维护 CLAUDE.md 时是 67 次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · avinash-jetwani · `TS` · 调用点 [`src/jev.ts`](https://github.com/Avinash-jetwani/jevmem/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[MinusPod](https://github.com/ttlequals0/MinusPod)** — 自托管服务器，可去除播客和 YouTube 节目中的广告：检测选用 System One 时，每个转录窗口作为一次请求发给 Jev，对每一行问一个 noul，判断它是否为广告；代码把概率转换成广告片段，再用一个 choice 判断每段广告的类别。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · ttlequals0 · `Py` · `TS` · `noul` · `choice` · 调用点 [`src/systemone/protocol.py`](https://github.com/ttlequals0/MinusPod/blob/HEAD/src/systemone/protocol.py)，2026-12-17 模型阅读</sub>

- **[OnlyRead](https://github.com/onlyreadai/onlyread)** — 让浏览器里的 AI 智能体在你选定的网站上只能读不能写的 Chrome 扩展：规则、按站点的解码器和判定缓存先处理大部分请求，其余的由 Jev 回答一个 noul（这个请求会不会创建、修改或删除服务器上存储的数据？）；代码据此放行、拦截，或把中间地带交给复核模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · onlyreadai · `TS` · `noul` · 调用点 [`extension/src/background/judge/jev.ts`](https://github.com/onlyreadai/onlyread/blob/HEAD/extension/src/background/judge/jev.ts)，2026-11-08 模型阅读 · ⚠ `作者自荐`</sub>

- **[OntoSmith](https://github.com/dongbumlee/ontosmith)** — 基于 Neo4j、以本体为先的知识图谱构建工具：廉价模型在人工批准的模式下提出实体和三元组，Jev 用 noul 关卡（是否同一实体、关系是否成立、公理是否接纳）和关系标签上的 choice 逐一判断，只写入经过判断、带证据片段的事实。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · dongbumlee · `Py` · `noul` · `choice` · `score` · 调用点 [`pipeline/decisions.py`](https://github.com/dongbumlee/ontosmith/blob/HEAD/pipeline/decisions.py)，2026-11-26 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[orchestkit](https://github.com/yonatangross/orchestkit)** — 面向 Claude Code 的插件，含 110 个技能、36 个智能体和 163 个钩子，覆盖审查、测试、安全和记忆。可选让 Jev 作为会话工作类别的第二个分类器：根据 git 分支和第一条提示，在 9 个类别中做一次 choice；所引用的脚本在 150 个留出会话上运行它。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · yonatangross · `TS` · 调用点 [`docs/audits/jev-session-category-heldout-2026-09-17/run_jev_b.mjs`](https://github.com/yonatangross/orchestkit/blob/HEAD/docs/audits/jev-session-category-heldout-2026-09-17/run_jev_b.mjs)，2026-09-22 阅读</sub>

- **[perch: semantic code linting](https://github.com/lakeday-org/perch)** — 先用 tree-sitter 找出并排序方法，再把用户自写的 YAML 规则编译成 noul；严重度取评分量表的期望值，而不是概率最高的那一档。
  <sub>`开源项目` · ★100+ · `JS` · `choice` · `score` · `noul` · 调用点 [`src/cli.js`](https://github.com/lakeday-org/perch/blob/HEAD/src/cli.js)，2026-09-22 阅读</sub>

- **[Pi Durable News Agent](https://github.com/disler/pi-durable-news-agent)** — 基于 pi-durable 的主动式新闻智能体，每隔几分钟检查 28 个信息源：Jev 用相关性 score 和主题 choice 剔除偏题内容，用 noul 合并重复报道，为重要性打分，并对每条保留的新闻在 Hype、Facts 和 Signal 三个维度上评分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · disler · `TS` · `score` · `choice` · `noul` · 调用点 [`apps/shared/packages/jev/src/client.ts`](https://github.com/disler/pi-durable-news-agent/blob/HEAD/apps/shared/packages/jev/src/client.ts)，2026-12-17 模型阅读 · ⚠ `仅一次提交` `需第三方密钥`</sub>

- **[Practical Data](https://github.com/philrenaud/practical-data)** — 一个为网页 HTML 表格中可比较的列着色的 Chrome 扩展：对视口附近的每张表，Jev 判断某列是哪类数字、对一般读者来说数值越高越好还是越差、是否适合对数色阶，以及首尾几行是否为合计；解析和配色由代码完成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · philrenaud · `TS` · `choice` · `noul` · 调用点 [`src/decide/model.ts`](https://github.com/philrenaud/practical-data/blob/HEAD/src/decide/model.ts)，2026-11-27 模型阅读</sub>

- **[taskuary](https://github.com/ldbumble/taskuary)** — 本地优先的工作助手：把邮件、聊天和工单变成任务，交给你的编程智能体去做，未经你批准什么都不会发出。配置 TypeSafe 密钥后由 Jev 分诊：状态里带上你的资料和过往判断，用 noul 按你会怎么判断来提问，例如这一项要不要建成任务。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · ldbumble · `Py` · `noul` · 调用点 [`taskuary/decide.py`](https://github.com/ldbumble/taskuary/blob/HEAD/taskuary/decide.py)，2026-12-10 模型阅读</sub>

- **[tax-doc-classifier](https://github.com/kyotofin/tax-doc-classifier)** — 税务文档分页分类器：每页一次请求，问 Jev 两个 choice：页面类型（7 个选项）和 IRS 表单（230 个另加“不在列表中”），五种表单的附表再用一个后续 choice 细分；选项描述由 IRS 官方 PDF 生成，代码以 0.95 为门槛。作者在 314 页已填写表单上测得严格错误为零。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · kyotofin · `TS` · 调用点 [`src/backend.ts`](https://github.com/kyotofin/tax-doc-classifier/blob/HEAD/src/backend.ts)，2026-09-22 阅读</sub>

- **[tev1-4B-experimental](https://github.com/togethercomputer/tev1)** — Together AI 微调 Qwen3.5-4B，用一个选项字母回答决策问题。在对三个公开 Jev 基准的配对重跑中，它在钓鱼邮件上得 50.6%，Jev 1.13 为 62.9%；工具风险上两者都是 93.3%；工单路由上为 96.3%，Jev 为 100%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★100+ · togethercomputer · `Py` · `choice` · 调用点 [`evaluation/public-third-party/run.py`](https://github.com/togethercomputer/tev1/blob/HEAD/evaluation/public-third-party/run.py)，2026-11-05 模型阅读</sub>

- **[unclutter](https://github.com/kitze/unclutter)** — 一个浏览器扩展，用可复用的模板规则清除页面杂物。
  <sub>`开源项目` · ★100+ · kitze · `TS` · 调用点 [`lib/jev.ts`](https://github.com/kitze/unclutter/blob/HEAD/lib/jev.ts)，2026-09-22 阅读</sub>

- **[VideoAdGuard](https://github.com/VideoAIGuard/plugin)** — 浏览器扩展，根据 B 站视频的字幕找出植入广告片段并跳过；它的 System One 选项在一次请求里为每条字幕和每个关联商品各问 Jev 一个 noul，把高概率字幕连成广告区间，并为视频文案的“AI 感”打分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · zerotang05 · `TS` · `noul` · `score` · 调用点 [`src/services/llm/system-one.ts`](https://github.com/VideoAIGuard/plugin/blob/HEAD/src/services/llm/system-one.ts)，2026-11-26 模型阅读</sub>

- **[youtube-sponsor-detection](https://github.com/trungdq88/youtube-sponsor-detection)** — 跳过 YouTube 赞助口播的 Chrome 扩展：字幕按每 80 行分窗，用 Jev 的 noul 判断口播是否从这里开始，用 choice 指出是哪一行，再对短语逐个用 noul 定下切点；由代码把行号换算成秒数。音频模式每隔几秒问 Jev 口播是否正在播放。默认把握达到 70% 才跳过。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · trungdq88 · `JS` · 调用点 [`extension/lib/jev.js`](https://github.com/trungdq88/youtube-sponsor-detection/blob/HEAD/extension/lib/jev.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Ad Lab](https://github.com/artemnovitckii/ad-pattern-lab)** — 把竞争对手的广告整理成可检索的研究库：Jev 直接读取每张广告创意图片，用选择题和打分题从七个维度对其分类，方便你在制作下一条广告前筛选、找到值得研究的样例。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · artemnovitckii · `JS` · `choice` · `score` · 调用点 [`lib/providers.mjs`](https://github.com/artemnovitckii/ad-pattern-lab/blob/HEAD/lib/providers.mjs)，2026-12-18 模型阅读</sub>

- **[AI 海龟汤 (AI Turtle Soup)](https://github.com/zerotang05/situation-puzzle)** — 由 Jev 主持的海龟汤推理游戏：玩家的每个提问由 choice 回答“是、否或无关”，写下的还原被判为“还原成功、接近或尚未”，投稿的题目先经审核再进入公开题库。置信度低于阈值的判定交给 MiniMax 模型重判。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zerotang05 · `TS` · `choice` · 调用点 [`packages/jev/src/config.ts`](https://github.com/zerotang05/situation-puzzle/blob/HEAD/packages/jev/src/config.ts)，2026-11-12 模型阅读</sub>

- **[Apparite](https://github.com/dglazkov/jev2ui)** — 把文字描述变成可点击应用样稿、并按 DESIGN.md 上色的设计工具：Jev 在一次 choice 和 noul 请求里决定一个界面有哪些区块、用什么布局和图标，以及后续每条消息要求改什么；文字由一个小型 Gemini 模型撰写，界面由代码拼装。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dglazkov · `TS` · `choice` · `noul` · `score` · 调用点 [`src/server/plan.ts`](https://github.com/dglazkov/jev2ui/blob/HEAD/src/server/plan.ts)，2026-11-09 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[augustus](https://github.com/24601/Augustus)** — 面向决策模型这一类别的 agent 技能：分类器、编解码器、专用 AR 头、System One。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · 24601 · `Py` · 调用点 [`.agents/skills/augustus/SKILL.md`](https://github.com/24601/Augustus/blob/HEAD/.agents/skills/augustus/SKILL.md)，2026-09-24 阅读</sub>

- **[awesome-jev](https://github.com/daftAI2026/awesome-jev)** — System One / Jev 社区目录：围绕类型化决策的 GitHub 项目与文章。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · daftai2026 · `TS` · 调用点 [`scripts/jev-client.ts`](https://github.com/daftAI2026/awesome-jev/blob/HEAD/scripts/jev-client.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[captaincore](https://github.com/CaptainCore/captaincore)** — 自动化 WordPress 运维的命令行应用。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · captaincore · `Go` · 调用点 [`typesafe/client.go`](https://github.com/CaptainCore/captaincore/blob/HEAD/typesafe/client.go)，2026-09-22 阅读</sub>

- **[commit-miner](https://github.com/devanshbatham/commit-miner)** — 用 Jev 对 Git 提交的 diff 与信息做分类：缺陷修复、安全修复、变更类型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · devanshbatham · `Rs` · 调用点 [`src/jev.rs`](https://github.com/devanshbatham/commit-miner/blob/HEAD/src/jev.rs)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Connect Tycoon](https://github.com/wonseokjung/connect-tycoon)** — 一个韩语公司模拟器，用强化学习训练决策模型：每个部门的决定（退款、库存、客服、欺诈）都是 Jev 请求格式的选择题，OpenRouterJev 还可以让真正的 Jev 坐上老板的位置，用来对比或记录训练数据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · wonseokjung · `Py` · `choice` · 调用点 [`connect_tycoon/jev.py`](https://github.com/wonseokjung/connect-tycoon/blob/HEAD/connect_tycoon/jev.py)，2026-12-11 模型阅读</sub>

- **[cultivar](https://github.com/pinecone-io/cultivar)** — 在沙盒里跨环境测试你的 Agent 技能与文档。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · pinecone-io · `Py` · 调用点 [`evals/framework/typesafe_grader.py`](https://github.com/pinecone-io/cultivar/blob/HEAD/evals/framework/typesafe_grader.py)，2026-09-22 阅读</sub>

- **[dbt_decisions](https://github.com/dbt-labs/dbt-decisions)** — dbt Labs 推出的 dbt 包，把 Jev 这类决策模型放进 SQL：宏针对某一列提出是非题、选择题或有序等级题，例如支持工单的客户是否可能流失、属于哪类问题，并返回概率、所选项或等级。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · dbt-labs · `Py` · `noul` · `choice` · `score` · 调用点 [`functions/snowflake/decisions_ask_json.py`](https://github.com/dbt-labs/dbt-decisions/blob/HEAD/functions/snowflake/decisions_ask_json.py)，2026-11-28 模型阅读</sub>

- **[DMB: decision-model benchmark](https://github.com/nibzard/decision-model-benchmark)** — 针对“从列表中选一项并给出置信度”这类 API 的基准测试：比较 Jev、带结构化输出的 LLM 和确定性基线的准确率、延迟、成本、失败率和置信度。作者报告 jev-latest 在 Banking77 上为 79.2%，CLINC150 上为 88.6%，NLU++ 上微平均 F1 为 48.3%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · nibzard · `Py` · `choice` · 调用点 [`src/dmb/contenders/jev.py`](https://github.com/nibzard/decision-model-benchmark/blob/HEAD/src/dmb/contenders/jev.py)，2026-11-04 模型阅读 · ⚠ `无许可证`</sub>

- **[DriveSceneMiner](https://github.com/bskkimm/drivesceneminer)** — 从车辆记录数据中挖掘驾驶动作：把运动、车道几何和与其他物体的交互转换成可读的证据，由 Jev 用 choice 问题对每个时刻的横向和纵向动作分类，再把这些时刻合并成带时间戳、可供审阅的场景。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bskkimm · `Py` · `choice` · 调用点 [`src/jevsceneminer/inference/jev.py`](https://github.com/bskkimm/drivesceneminer/blob/HEAD/src/jevsceneminer/inference/jev.py)，2026-11-07 模型阅读</sub>

- **[dsh-jev-interceptor](https://github.com/AskTheWay/dsh-jev-interceptor)** — 为 DeepSeek Harness 中的每一次工具调用提供毫秒级 System-1 判断——由 Jev 驱动的风险分类与证据检查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · asktheway · `TS` · 调用点 [`src/config.ts`](https://github.com/AskTheWay/dsh-jev-interceptor/blob/HEAD/src/config.ts)，2026-09-24 阅读</sub>

- **[duckdb-jev](https://github.com/prasanthj/duckdb-jev)** — 高吞吐的原生 DuckDB 扩展，支持批量与流式的分类、打分与筛选。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · prasanthj · `C++` · 调用点 [`benchmarks/live.py`](https://github.com/prasanthj/duckdb-jev/blob/HEAD/benchmarks/live.py)，2026-09-22 阅读</sub>

- **[Evaluating and Benchmarking the System One Model Jev](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking)** — 一篇 arXiv 论文的代码：在 37 个公开数据集上以 choice、noul 和 score 零样本测试 Jev，并用同样的请求给两个开源权重大模型打分作对比；另有一个序列决策部分，让 Jev 在 ALFWorld、TextWorld、FrozenLake 等五个环境里每步选一个动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · AppliedMachineLearning-Lab · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_benchmarking/runner.py`](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking/blob/HEAD/jev_benchmarking/runner.py)，2026-11-10 模型阅读</sub>

- **[evoke](https://github.com/evoke-build/evoke)** — 反射式软件：一句话变成对一个小程序的调用，由 Jev 选择。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · evoke-build · `Rs` · 调用点 [`crates/evoke-adapters/src/systemone.rs`](https://github.com/evoke-build/evoke/blob/HEAD/crates/evoke-adapters/src/systemone.rs)，2026-09-24 阅读</sub>

- **[grev](https://github.com/aurorainfra/grev)** — 用提问代替模式匹配的 Unix 过滤工具：`grev 'is a vegan meal' menu.txt` 只保留 Jev 回答“是”的行；配套工具还会用到 choice 的置信度或路径分数。默认固定 jev-1.13.0，因为阈值是按模型版本调的。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · aurorainfra · `Go` · 调用点 [`internal/jev/price.go`](https://github.com/aurorainfra/grev/blob/HEAD/internal/jev/price.go)，2026-10-24 模型阅读</sub>

- **[Gut](https://github.com/vinibrsl/gut)** — 用于 LLM 决策的 Elixir DSL：Gut.feel(subject, question, choices) 返回你给定的某个 Elixir 值，例如应处理某张工单的团队。其 Jev 适配器通过 ReqLLM 以一个 Choice 问题提问；其他适配器可用任意 ReqLLM 模型、Ollama 或你自己的代码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · vinibrsl · `Ex` · `choice` · 调用点 [`lib/gut/req_llm/jev.ex`](https://github.com/vinibrsl/gut/blob/HEAD/lib/gut/req_llm/jev.ex)，2026-11-02 模型阅读</sub>

- **[ha-jev](https://github.com/AboveColin/HA-Jev)** — 一个 Home Assistant 集成：把关于家的类型化答案变成传感器，提供可用于自动化的 noul、choice 和 score 动作，以及一个对话代理。 <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · abovecolin · `Py` · `noul` · `choice` · `score` · 调用点 [`custom_components/jev/services.py`](https://github.com/AboveColin/HA-Jev/blob/HEAD/custom_components/jev/services.py)，2026-09-30 阅读 · ⚠ `疑似 AI 生成` `作者自荐`</sub>

- **[hunch](https://github.com/steven-shoemaker/hunch)** — 对数据列向 Jev 提问：封闭集合的问题，带缓存，并把结果连接回原表。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · steven-shoemaker · `Py` · 调用点 [`src/hunch/client.py`](https://github.com/steven-shoemaker/hunch/blob/HEAD/src/hunch/client.py)，2026-09-24 阅读</sub>

- **[Jev + BigQuery + Cloud Run](https://github.com/jeffonelson/jev-bigquery-cloudrun)** — 一个从 SQL 里给客服工单分类的示例：BigQuery 远程函数把工单批量发给私有的 Cloud Run 适配器，适配器询问 Jev 每张工单归哪个团队、是否紧急或受阻、处理结果是否有依据，再为每张工单返回一条 JSON 结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · jeffonelson · `Py` · `choice` · `noul` · 调用点 [`support.py`](https://github.com/jeffonelson/jev-bigquery-cloudrun/blob/HEAD/support.py)，2026-12-11 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Account Filter](https://github.com/caiweihan/jev-account-filter)** — 把视频平台账号（抖音、快手、YouTube、哔哩哔哩）作为数据集来源进行筛选：根据账号的视频标题、封面缩略图、名称和简介，用一次 Jev 请求判断其类别、相关概率、每个视频的相关度以及最佳视频。手语创作者是已验证的场景。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · caiweihan · `Py` · `choice` · `noul` · 调用点 [`account_filter/screening/classifier.py`](https://github.com/caiweihan/jev-account-filter/blob/HEAD/account_filter/screening/classifier.py)，2026-10-31 模型阅读</sub>

- **[Jev Ad Blocker](https://github.com/fazlerocks/jev-adblock)** — 不用过滤规则列表的 Chrome 广告拦截扩展：它用几个结构字段描述页面上每个像广告的元素，在一个批量请求里为每个元素问 Jev 一个 choice（展示广告、赞助内容、同意弹窗或弹出层、网站自家推广、正文内容、界面元素）；超过各类别阈值的元素由代码隐藏。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · fazlerocks · `TS` · `choice` · 调用点 [`src/shared/jev/questions.ts`](https://github.com/fazlerocks/jev-adblock/blob/HEAD/src/shared/jev/questions.ts)，2026-11-08 模型阅读</sub>

- **[Jev and open decision-model benchmarks](https://github.com/akitaonrails/jev-docs-benchmarks)** — 评测决策模型执行给定规则的可靠性、其概率的表现以及决策成本：把托管的 Jev 与 Microsoft Decision-1、OpenAI Decisions 以及 Clef、Decision 3.0、Laya、Kev、Jebadiah 等开源模型对比，使用冻结的输入并公开原始响应。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · akitaonrails · `Py` · `choice` · 调用点 [`benchmark/tools/hosted.py`](https://github.com/akitaonrails/jev-docs-benchmarks/blob/HEAD/benchmark/tools/hosted.py)，2026-11-07 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Guard](https://github.com/gulbaki/jev-llm-guard)** — 面向 LLM 应用所处理文本的护栏，涵盖用户输入、检索内容、工具输出或模型输出：Jev 针对 OWASP LLM Top 10 的十类风险各回答一个是非题，另给出攻击类型和严重度评分，再由带版本号的本地策略将其转为放行、复核或拦截。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · gulbaki · `JS` · `noul` · `choice` · `score` · 调用点 [`src/guard.js`](https://github.com/gulbaki/jev-llm-guard/blob/HEAD/src/guard.js)，2026-11-03 模型阅读</sub>

- **[JEV Healthcare Lab](https://github.com/juneyaooo/jev-healthcare-lab)** — Jev 医疗决策基准：以 choice 问题覆盖 26 项任务、1,514 项判断（分诊紧急程度、禁忌判断、用药选择、护理、临床试验筛选），与 DeepSeek Flash 和 Qwen 对比准确率、持续吞吐和成本，并公开原始响应。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · juneyaooo · `Py` · `choice` · 调用点 [`scripts/run_model_evaluation.py`](https://github.com/juneyaooo/jev-healthcare-lab/blob/HEAD/scripts/run_model_evaluation.py)，2026-11-07 模型阅读 · ⚠ `无许可证`</sub>

- **[JEV Sees](https://github.com/CharlesFeng0314/JEV_sees)** — 让 Jev“看见”：本地的 Florence-2 和 CLIP 模型在图像、视频或 RGB-D 画面中找出物体，并在帧之间保持物体 ID 一致，然后由 Jev 针对每个相关物体回答 choice、noul 或 score 问题（如公交车颜色、行人风险、动物运动状态）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · charlesfeng0314 · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_sees/session.py`](https://github.com/CharlesFeng0314/JEV_sees/blob/HEAD/jev_sees/session.py)，2026-10-24 模型阅读</sub>

- **[jev-agent-browser](https://github.com/forvela/jev-agent-browser)** — 由 Jev 驱动的快速有界浏览器智能体：类型化动作、调研、分类与安全编排。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · forvela · `JS` · 调用点 [`src/decision.js`](https://github.com/forvela/jev-agent-browser/blob/HEAD/src/decision.js)，2026-09-22 阅读</sub>

- **[jev-blindspot](https://github.com/jsk4581/jev-blindspot)** — 一个侧边栏助手，帮你找出提示词中的盲点。适用于 Claude Code 与 Codex CLI。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jsk4581 · `TS` · 调用点 [`scripts/gate-tune.mjs`](https://github.com/jsk4581/jev-blindspot/blob/HEAD/scripts/gate-tune.mjs)，2026-09-24 阅读</sub>

- **[jev-calibrate](https://github.com/smkrv/jev-calibrate)** — 用你自己的标注数据校准 Jev 的问题：在标注样本上调 criteria，在留出集上确认。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · smkrv · `TS` · 调用点 [`src/client.ts`](https://github.com/smkrv/jev-calibrate/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[jev-chat-for-twitch](https://github.com/ethanplusai/jev-chat-for-twitch)** — 用 Jev 过滤任意 Twitch 直播聊天的自带密钥 Chrome 扩展。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · ethanplusai · `JS` · 调用点 [`extension/jev.mjs`](https://github.com/ethanplusai/jev-chat-for-twitch/blob/HEAD/extension/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-cli (jevctl)](https://github.com/Nasrallah-AL/jev-cli)** — 一个用于类型化判断的命令行工具（npm 包 jevctl）：verify 命令问 Jev 证据是支持、反驳还是未涉及每条论断，以及论断依据哪条证据；其他命令可检测注入、分类、抽取、查找、重排序、匹配、路由、把关工具调用和压缩对话记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Nasrallah-AL · `TS` · `choice` · 调用点 [`src/core/verify.ts`](https://github.com/Nasrallah-AL/jev-cli/blob/HEAD/src/core/verify.ts)，2026-12-04 模型阅读</sub>

- **[jev-code](https://github.com/FrancoisChastel/jev-code)** — 把 Jev 作为工具接入多个编程智能体。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · francoischastel · `TS` · 调用点 [`integrations/opencode/jev.ts`](https://github.com/FrancoisChastel/jev-code/blob/HEAD/integrations/opencode/jev.ts)，2026-09-22 阅读</sub>

- **[jev-column-race](https://github.com/goodrahstar/jev-column-race)** — Jev 对比一个轻量 LLM：标注 1000 条应用评论，快 4.1 倍、便宜 7 倍。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · goodrahstar · `JS` · 调用点 [`lib/racers.mjs`](https://github.com/goodrahstar/jev-column-race/blob/HEAD/lib/racers.mjs)，2026-09-22 阅读</sub>

- **[jev-datafusion](https://github.com/parable-work/jev-datafusion)** — 一个 Rust crate，把 Jev 注册为 Apache DataFusion 中的 SQL 函数：noul、choice、score 以及多问题的 ask 按行执行，一条查询就能给所有工单打分，或在数仓规模上为一整年的邮件分流。支持 TypeSafe、OpenRouter 或任何 /v1/systemone 端点。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · parable-work · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/provider.rs`](https://github.com/parable-work/jev-datafusion/blob/HEAD/src/provider.rs)，2026-11-03 模型阅读</sub>

- **[jev-gmail-ai-spam-filter-and-labeling](https://github.com/ilyamk/jev-gmail-ai-spam-filter-and-labeling)** — 自托管的 Gmail AI 邮件分类器，由 Jev 驱动：创建自定义标签、整理收件箱、过滤垃圾邮件。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ilyamk · `JS` · 调用点 [`CODE.gs`](https://github.com/ilyamk/jev-gmail-ai-spam-filter-and-labeling/blob/HEAD/CODE.gs)，2026-09-24 阅读</sub>

- **[jev-ids](https://github.com/jev-sec/jev-ids)** — 基于 Jev 的高速、省 token 的入侵检测系统。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jev-ids · `Py` · 调用点 [`jev_ids/detectors/jev.py`](https://github.com/jev-sec/jev-ids/blob/HEAD/jev_ids/detectors/jev.py)，2026-09-24 阅读</sub>

- **[jev-judge-mcp](https://github.com/PyModel/jev-judge-mcp)** — 面向 MCP 智能体的带类型判断工具：把 TypeSafe Jev 模型包装成 verify、screen、find、classify、rerank、decide、compare 等工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · pymodel · `Py` · 调用点 [`src/jev_judge_mcp/domain/questions.py`](https://github.com/PyModel/jev-judge-mcp/blob/HEAD/src/jev_judge_mcp/domain/questions.py)，2026-09-24 阅读</sub>

- **[jev-linkmap](https://github.com/stas4000/jev-linkmap)** — 重建网站的内部链接：代码抓取整站，为每个页面挑出 15 个相似页面以及正文中现成可用作锚文本的短语，然后每个页面向 Jev 发一次请求，针对每个目标询问是否应该链接（是非题）以及用哪个短语作锚文本（choice）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · stas4000 · `Py` · `noul` · `choice` · 调用点 [`jev_linkmap/jev.py`](https://github.com/stas4000/jev-linkmap/blob/HEAD/jev_linkmap/jev.py)，2026-11-01 模型阅读</sub>

- **[Jev-Mail](https://github.com/vynnlee/jev-mail)** — 运行在 Google Apps Script 上、由命令行管理的 Gmail 收件箱分类器：对每个会话，Jev 判断它是否需要处理、是否值得加星，以及属于哪个已配置的类别，然后由后台任务打标签、加星或归档。答案模糊的邮件留在收件箱中。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · vynnlee · `TS` · `noul` · `choice` · 调用点 [`src/gas/worker.ts`](https://github.com/vynnlee/jev-mail/blob/HEAD/src/gas/worker.ts)，2026-11-03 模型阅读</sub>

- **[jev-mail-classifier](https://github.com/parth-kp/jev-mail-classifier)** — 用 Jev 给收件箱分类：打标、移动、标记、通知，全部配置驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · parth-kp · `Py` · 调用点 [`jev_mail/providers/typesafe_direct.py`](https://github.com/parth-kp/jev-mail-classifier/blob/HEAD/jev_mail/providers/typesafe_direct.py)，2026-09-22 阅读</sub>

- **[jev-mcp](https://github.com/blakestone-x/jev-mcp)** — 一个 MCP server，把分类、打分、检查、匹配、筛选暴露给任意智能体。
  <sub>`插件` · ★10+ · blakestone-x · `Py` · 调用点 [`jev_mcp/client.py`](https://github.com/blakestone-x/jev-mcp/blob/HEAD/jev_mcp/client.py)，2026-09-22 阅读</sub>

- **[jev-poly-crypto-demo](https://github.com/frankda/jev-poly-crypto-demo)** — 面向 Polymarket 五分钟 BTC 涨跌市场的研究工具：实时行情变成 Jev 的类别分数，由独立逻辑做决定，并在看板上展示。仅做模拟交易，从不连接钱包。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · frankda · `TS` · 调用点 [`scripts/check-jev.ts`](https://github.com/frankda/jev-poly-crypto-demo/blob/HEAD/scripts/check-jev.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-resilience](https://github.com/Vicente-MD/jev-resilience)** — 面向 WebFlux 的 Spring Boot Starter：标注了 @SemanticCircuitBreaker 的方法默认把每个发出的响应体发给 Jev（也可改用其他决策模型或启发式规则），用一个 noul 判断这个 HTTP 200 是否掩盖了错误；超过默认阈值 0.85 就抛出熔断器可以计数的异常。失败即放行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · vicente-md · `Java` · `noul` · 调用点 [`src/main/java/ai/jev/resilience/client/JevEvaluationService.java`](https://github.com/Vicente-MD/jev-resilience/blob/HEAD/src/main/java/ai/jev/resilience/client/JevEvaluationService.java)，2026-12-09 模型阅读</sub>

- **[jev-sift](https://github.com/kbhuw/jev-sift)** — 先分类，再选择性阅读：可移植的批量文本分类插件与 MCP 工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · kbhuw · `JS` · 调用点 [`dist/server.mjs`](https://github.com/kbhuw/jev-sift/blob/HEAD/dist/server.mjs)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-skip](https://github.com/valentynkit/jev-skip)** — 读字幕、在观看时判断，从而跳过视频里的赞助段落。
  <sub>`开源项目` · ★10+ · valentynkit · `TS` · 调用点 [`lib/jev.ts`](https://github.com/valentynkit/jev-skip/blob/HEAD/lib/jev.ts)，2026-09-22 阅读</sub>

- **[jev-trader](https://github.com/buberlo/jev-trader)** — 模拟盘做市系统：每个 300 毫秒的区块用一次调用向 Jev 提出六个判断——市场状态和方向（choice）、成交流是否有毒、流动性是否偏薄（是非题）、报价环境好坏以及减仓的紧迫程度（score）。由代码执行策略和硬性风控否决。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · buberlo · `Py` · `choice` · `noul` · `score` · 调用点 [`src/jev_trader/judgment/client.py`](https://github.com/buberlo/jev-trader/blob/HEAD/src/jev_trader/judgment/client.py)，2026-10-31 模型阅读 · ⚠ `仅一次提交`</sub>

- **[jev-tree](https://github.com/reachjalil/jev-tree)** — 在分类体系上做递归 Jev choice —— 在不突破 255 选项上限的前提下，从更多选项中做选择。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · reachjalil · `TS` · 调用点 [`benchmarks/run.mjs`](https://github.com/reachjalil/jev-tree/blob/HEAD/benchmarks/run.mjs)，2026-09-22 阅读</sub>

- **[jev-ultralightspeed](https://github.com/collapseindex/jev-ultralightspeed)** — 对一大堆文本（工单、评论、日志）批量回答同一个问题：把多个条目打包进每次请求，并称吞吐量是逐条请求的 32 倍、成本低 41%。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · collapseindex · `Py` · 调用点 [`src/jev_ultralightspeed/_settings.py`](https://github.com/collapseindex/jev-ultralightspeed/blob/HEAD/src/jev_ultralightspeed/_settings.py)，2026-09-24 阅读 · ⚠ `宣称未核实`</sub>

- **[Jev_Ontology](https://github.com/dagfinndybvig/Jev_Ontology)** — 尝试把 Jev 与本体论结合起来。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dagfinndybvig · `Py` · 调用点 [`mvp_jev_ontology.py`](https://github.com/dagfinndybvig/Jev_Ontology/blob/HEAD/mvp_jev_ontology.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev_stock](https://github.com/sosopop/jev_stock)** — 实验性框架：从结构化市场数据预测短期股价方向。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · sosopop · `Py` · 调用点 [`jev_hk_predict.py`](https://github.com/sosopop/jev_stock/blob/HEAD/jev_hk_predict.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jevbench](https://github.com/dhruvmehra/jevbench)** — 一个把 Jev 当作文本分类器的小型可复现基准：在三个公开数据集上每个样本问一道选择题，与开源 Laya 模型、一个小型和一个前沿 LLM、微调的 DistilBERT 及零样本 BART 对比，报告准确率、macro-F1、校准、延迟、吞吐和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · dhruvmehra · `Py` · `choice` · 调用点 [`src/jevbench/classifiers/jev.py`](https://github.com/dhruvmehra/jevbench/blob/HEAD/src/jevbench/classifiers/jev.py)，2026-11-28 模型阅读</sub>

- **[JevBystander](https://github.com/Nisaka520/JevBystander)** — 安卓无障碍版微信判读：只读屏、只弹 3 条 Toast（意图 / 情绪 / 着急 / 建议），不生成回复文案、不发送 · 零第三方依赖，APK 861 KB
  <sub>`开源项目` · ★10+ · nisaka520 · `Kt` · 调用点 [`app/src/main/java/io/github/nisaka520/jevbystander/JevHttp.kt`](https://github.com/Nisaka520/JevBystander/blob/HEAD/app/src/main/java/io/github/nisaka520/jevbystander/JevHttp.kt)，2026-09-24 阅读</sub>

- **[jevclip](https://github.com/cclank/jevclip)** — 根据字幕剪辑视频：Jev 逐段阅读约 20 秒的片段并回答五个问题（属于八类内容中的哪一类、信息密度 0–3 分、有无缺乏依据的说法、脱离前文能否看懂、是否切合你的关注点）；由代码取舍、排序，剪出 3 分钟高亮版和去水完整版。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · cclank · `Py` · `choice` · `score` · `noul` · 调用点 [`jevclip/jev.py`](https://github.com/cclank/jevclip/blob/HEAD/jevclip/jev.py)，2026-10-31 模型阅读</sub>

- **[jevcut](https://github.com/VBS2004/jevcut)** — 把长视频剪成排好序的短片：代码列出片段所有可能的起止位置，Jev 只评判每个候选边界会剪出的片段，用 noul 判断它是否从半句话开始或结束、能否独立成立、是不是广告，用 choice 在候选之间挑选，用 score 评估开头抓不抓人。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · VBS2004 · `Py` · `noul` · `choice` · `score` · 调用点 [`src/jevcut/backends.py`](https://github.com/VBS2004/jevcut/blob/HEAD/src/jevcut/backends.py)，2026-11-09 模型阅读</sub>

- **[jevernetes](https://github.com/sunil-sadasivan/jevernetes)** — 由 Jev 驱动的 Kubernetes 实时日志分析、上下文调查与智能体交接。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · sunil-sadasivan · `Go` · 调用点 [`internal/provider/provider.go`](https://github.com/sunil-sadasivan/jevernetes/blob/HEAD/internal/provider/provider.go)，2026-11-05 模型阅读</sub>

- **[jeveryword](https://github.com/jkrup/jeveryword)** — 用 Jev 做文本抽取：字段抽取、PII 检测与逐字引文。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jkrup · `JS` · 调用点 [`src/client.mjs`](https://github.com/jkrup/jeveryword/blob/HEAD/src/client.mjs)，2026-09-22 阅读</sub>

- **[Jevflake](https://github.com/KranzL/Jevflake)** — dbt 包（附 Terraform 模块），让 Snowflake 就表中的行向 Jev 提问：它配置对 api.typesafe.ai 的外部访问，创建 SQL 函数 jev_noul、jev_choice、jev_score 和 jev_ask，并提供 dbt 宏和测试，使答案只存一次、可复用、可校验。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10+ · KranzL · `Py` · `noul` · `choice` · `score` · 调用点 [`macros/setup/handler.sql`](https://github.com/KranzL/Jevflake/blob/HEAD/macros/setup/handler.sql)，2026-11-02 模型阅读</sub>

- **[jevframe](https://github.com/ktaletsk/jevframe)** — 给 pandas 和 Polars 的语义 AI：用自然语言问题对 DataFrame 的行做分类、情感分析与打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ktaletsk · `Py` · 调用点 [`src/jevframe/_engine.py`](https://github.com/ktaletsk/jevframe/blob/HEAD/src/jevframe/_engine.py)，2026-09-22 阅读</sub>

- **[jevgraph](https://github.com/chenmingtang830/jevgraph)** — 用类型化 Jev 关系决策构建有证据支撑的知识图谱。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · chenmingtang830 · `Py` · 调用点 [`src/jevgraph/benchmark.py`](https://github.com/chenmingtang830/jevgraph/blob/HEAD/src/jevgraph/benchmark.py)，2026-09-22 阅读</sub>

- **[jevintegration for SAP Commerce](https://github.com/emenowicz/jev-sap-commerce)** — SAP Commerce 扩展：Jev 为每条商品评论回答四个 noul（是否辱骂、是否垃圾内容、是否含个人数据、是否与商品相关），只有越过你设定的阈值时代码才批准或拒绝；另用 choice 沿类目树逐层建议类目，并建议分类属性值；拿不准的都留给人处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · emenowicz · `Java` · `noul` · `choice` · 调用点 [`jevintegration/src/org/jevintegration/JevClient.java`](https://github.com/emenowicz/jev-sap-commerce/blob/HEAD/jevintegration/src/org/jevintegration/JevClient.java)，2026-11-08 模型阅读</sub>

- **[JevIntent](https://github.com/Nisaka520/JevIntent)** — 微信（FkWeChat 插件）：长按消息分析意图 / 情绪 / 回复姿态，只在本机弹提示，对方无感知
  <sub>`开源项目` · ★10+ · nisaka520 · `Java` · 调用点 [`main.java`](https://github.com/Nisaka520/JevIntent/blob/HEAD/main.java)，2026-09-24 阅读</sub>

- **[Jevline](https://github.com/tsale/jevline)** — 基于安全遥测数据划定事件范围：从一个已确认恶意的进程出发，针对日志所关联的每个进程、账户、主机、地址或域名，询问 Jev 它是否属于同一事件，并逐轮追踪新加入的部分。接近阈值的答案会标记出来交由分析师复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · tsale · `TS` · `noul` · 调用点 [`engine/src/jev.ts`](https://github.com/tsale/jevline/blob/HEAD/engine/src/jev.ts)，2026-10-31 模型阅读</sub>

- **[jevlogs](https://github.com/reachjalil/jevlogs)** — 面向 OpenTelemetry 的开源 Jev 日志分拣：在昂贵的 LLM 分析之前先给信号打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · reachjalil · `JS` · 调用点 [`benchmarks/pager/run-jev-v2.mjs`](https://github.com/reachjalil/jevlogs/blob/HEAD/benchmarks/pager/run-jev-v2.mjs)，2026-09-22 阅读</sub>

- **[jevotron](https://github.com/ai4curation/jevotron)** — 命令行字段级异常检测工具，支持 CSV、JSON、文本、SQLite 和 DuckDB：Jev 结合可选的指导说明和示例，为每条记录的每个字段标注 NORMAL 或 ANOMALY，或你自定义的类别，输出按置信度排序的复核队列。SQLite 缓存会复用以往的判断结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ai4curation · `Py` · `choice` · 调用点 [`src/jevotron/client.py`](https://github.com/ai4curation/jevotron/blob/HEAD/src/jevotron/client.py)，2026-11-03 模型阅读</sub>

- **[Jevstiller](https://github.com/tomerglick57/Jevstiller)** — 放在重复性 Jev 分类调用前面的代理：起初全部转发给 Jev，用 Jev 自己的答案和概率训练一个本地小模型，等它在留出流量上与 Jev 足够一致后改为本地作答。作者报告 Banking77 上有 61.7% 的消息由本地回答，与 Jev 的一致率为 99.4%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · tomerglick57 · `Py` · `choice` · `noul` · 调用点 [`jevstiller/teachers/jev.py`](https://github.com/tomerglick57/Jevstiller/blob/HEAD/jevstiller/teachers/jev.py)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jgrep (npm: jevgrep)](https://github.com/kyu1204/jgrep)** — 按代码的作用来 grep：对每个代码块、diff 块或 CSV 行问一个 Noul，输出带概率的 file:line 命中。--diff 用一条英文规则在 CI 里为 PR 把关（退出码 0 命中 / 1 干净 / 2 出错）；--tests 列出一次 diff 可能影响的测试文件。
  <sub>`开源项目` · ★10+ · kyu1204 · `TS` · `noul` · `choice` · `score` · 调用点 [`src/providers.ts`](https://github.com/kyu1204/jgrep/blob/HEAD/src/providers.ts)，2026-09-23 阅读 · ⚠ `宣称未核实` `作者自荐`</sub>

- **[krasivo-jev](https://github.com/SergeyBazhmin/krasivo-jev)** — 开源 System One 模型的数据集和训练代码（Qwen3.5-2B 加 LoRA 和指针头，在 100 个 Hugging Face 数据集上训练），另有一套评测：把同样的测试样本交给托管的 Jev，每条一个 choice 或 noul 问题，作为准确率、NLL 和校准的参照。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · SergeyBazhmin · `Py` · `choice` · `noul` · 调用点 [`src/jev_model/typesafe/client.py`](https://github.com/SergeyBazhmin/krasivo-jev/blob/HEAD/src/jev_model/typesafe/client.py)，2026-11-13 模型阅读 · ⚠ `无许可证` `厂商自报数据`</sub>

- **[Laser](https://github.com/iyassr/omarchy-laser)** — 面向 Linux 上 Omarchy 和 Hyprland 的专注模式插件：针对每个屏幕，它询问 Jev 屏幕上的内容是否服务于你声明的任务（一个 noul），以及属于哪类活动（一个 choice）；你走神时，它会从红点、提醒、红色屏幕边缘、遮罩逐步升级到关闭标签页。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · iyassr · `Py` · `noul` · `choice` · 调用点 [`laser/jev.py`](https://github.com/iyassr/omarchy-laser/blob/HEAD/laser/jev.py)，2026-11-07 模型阅读</sub>

- **[laya-opencv](https://github.com/uu889/laya-opencv)** — 面向决策模型的本地工作台和安装包（Windows、Linux）。检测方案把 OpenCV 测量值变成规则检查，再向本地 Laya、TypeSafe 的 Jev 或 aiask.me 提出 Choice、Noul 和 Score 问题；规则与模型不一致或置信度低的结果会标记为待人工复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · uu889 · `Py` · `choice` · `noul` · `score` · 调用点 [`app/launcher.py`](https://github.com/uu889/laya-opencv/blob/HEAD/app/launcher.py)，2026-11-05 模型阅读</sub>

- **[lkclean](https://github.com/stefw/lkclean)** — 清理 LinkedIn 信息流的 Chrome 扩展：用 TypeSafe 的 Jev 隐藏流量诱饵、自我推销和跑题的帖子。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · stefw · `TS` · 调用点 [`src/jev.ts`](https://github.com/stefw/lkclean/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[local-jev](https://github.com/amithgc/local-jev)** — 本地离线的 System One 服务，兼容 Jev API，回答类型化的是非问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · amithgc · `Py` · 调用点 [`src/local_jev/ui/app.js`](https://github.com/amithgc/local-jev/blob/HEAD/src/local_jev/ui/app.js)，2026-09-22 阅读</sub>

- **[Natural Language Logic Interpreter](https://github.com/narphorium/nl-logic-interpreter)** — 用自然英语书写事实和规则的单步逻辑解释器：它像 Prolog 一样用 SLD 归结证明目标，但合一由 Jev 完成：用一个 choice 判断两句话是什么关系，用 noul 判断它们是否陈述同一事实，再用 choice 把每个变量绑定到一个短语上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · narphorium · `TS` · `choice` · `noul` · 调用点 [`src/server/aiUnifier.ts`](https://github.com/narphorium/nl-logic-interpreter/blob/HEAD/src/server/aiUnifier.ts)，2026-11-08 模型阅读</sub>

- **[Onion or Not?](https://github.com/andrisgauracs/onion-or-not)** — 一个网页演示，判断一条标题是 The Onion 的讽刺新闻还是真实新闻，并并排展示三个答案及其置信度：通过官方 Python SDK 调用的 Jev、经 AnyJev 读出的 Qwen3-8B，以及未经校正的同一个 Qwen3-8B。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · andrisgauracs · `Py` · `choice` · 调用点 [`onion_or_not/models.py`](https://github.com/andrisgauracs/onion-or-not/blob/HEAD/onion_or_not/models.py)，2026-12-11 模型阅读 · ⚠ `仅一次提交`</sub>

- **[OpenJev for opencode](https://github.com/darwintechlab/openjev)** — opencode 插件，把 Jev 作为工具（jev_choice、jev_noul、jev_score、jev_ask）交给智能体，用来做原本要问 LLM 的小决定，比如某条命令是否安全、工单该派给哪个团队。每个答案都附带一道关卡：有把握时直接执行，没把握时上报。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · darwintechlab · `TS` · `choice` · `noul` · `score` · 调用点 [`src/client.ts`](https://github.com/darwintechlab/openjev/blob/HEAD/src/client.ts)，2026-11-13 模型阅读</sub>

- **[Parallax](https://github.com/zilize/parallax-dsh)** — DeepSeek Harness 插件，用于在本地 SQLite 语料库中查找某个主题的 arXiv 论文：智能体按关键词召回并组合集合，然后由 Jev 用一个 noul 按纳入标准筛选每篇论文（p ≥ 0.5 保留），再用多个 noul 或一个 choice 把论文分到各主题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · zilize · `TS` · `noul` · `choice` · 调用点 [`src/sets/jev.ts`](https://github.com/zilize/parallax-dsh/blob/HEAD/src/sets/jev.ts)，2026-11-06 模型阅读</sub>

- **[patrol-jev](https://github.com/patrol-jev/patrol-jev)** — 面向韩国区政府街道巡查的网页应用：上传照片，生成巡查日志文本或 .hwpx 文件。由 Claude 或 OpenAI 把照片转成文字；Jev 判断它属于日志四个栏目中的哪一个、照片里是否有门牌，以及两张照片是否拍的是同一地点。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · patrol-jev · `TS` · `choice` · `noul` · 调用点 [`src/core/jev.ts`](https://github.com/patrol-jev/patrol-jev/blob/HEAD/src/core/jev.ts)，2026-11-02 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[pg_typesafe](https://github.com/giuliosmall/pg_typesafe)** — 用于 Jev 分类决策的 PostgreSQL 扩展（预 alpha）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · giuliosmall · `C` · 调用点 [`sql/typesafe.sql`](https://github.com/giuliosmall/pg_typesafe/blob/HEAD/sql/typesafe.sql)，2026-09-22 阅读</sub>

- **[Sales Copilot](https://github.com/felipearian/playbook-sales-copilot)** — 一个销售通话副驾：每句发言都用一次请求向 Jev 提出约 37 个问题，实时更新成交概率、通话所处阶段，以及从 15 步话术手册中选出的下一步最佳动作和建议话术。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · felipenunes07 · `Py` · `noul` · `choice` · `score` · 调用点 [`copilot/jev_client.py`](https://github.com/felipearian/playbook-sales-copilot/blob/HEAD/copilot/jev_client.py)，2026-12-18 模型阅读 · ⚠ `无许可证`</sub>

- **[SemDecide](https://github.com/sharziki/semdecide)** — 把 Jev 做成命令行。Shell 里直接分类、打分、过滤，适合接爬虫、CI 和数据流水线。
  <sub>`插件` · ★10+ · `Py` · `sh` · `choice` · `score` · `noul` · 调用点 [`src/reflex_guard/providers/typesafe.py`](https://github.com/sharziki/semdecide/blob/HEAD/src/reflex_guard/providers/typesafe.py)，2026-09-22 阅读</sub>

- **[sharp](https://github.com/tshmieldev/sharp)** — 用 Jev 或任意 LLM 过滤你的 X.com 信息流。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · tshmieldev · `TS` · 调用点 [`src/common/settings.ts`](https://github.com/tshmieldev/sharp/blob/HEAD/src/common/settings.ts)，2026-09-24 阅读</sub>

- **[sift](https://github.com/bohutang/sift)** — Chrome 扩展：给 X 上的每条帖子打标（干货／幽默／闲聊／推广／垃圾／AI 生成）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · bohutang · `JS` · 调用点 [`background.js`](https://github.com/bohutang/sift/blob/HEAD/background.js)，2026-09-22 阅读</sub>

- **[Slop Filter](https://github.com/adamnroman/slop-filter)** — Chrome 和 Firefox 扩展，隐藏 X、LinkedIn、Reddit 和 YouTube 上由 AI 写成的帖子和评论：Jev 针对每段文字的写法回答 30 个细分的是非题，代码统计标点和套话词汇，再用根据你自己的标注拟合的权重合成一个分数。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · adamnroman · `JS` · `noul` · 调用点 [`src/jev-client.js`](https://github.com/adamnroman/slop-filter/blob/HEAD/src/jev-client.js)，2026-11-01 模型阅读</sub>

- **[TRA](https://github.com/bijectivelabs/bitra)** — 执行完全确定的加密货币交易台。规则开新仓之前，其事件守卫会就近期新闻标题询问 Jev：用 choice 判断事件类型（正反两种选项顺序各问一次），用 noul 判断是否涉及该资产和整个市场，再用一个 noul 筛查写给机器的指令。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bijectivelabs · `Py` · `choice` · `noul` · 调用点 [`src/trading_research_agents/llm/providers/typesafe.py`](https://github.com/bijectivelabs/bitra/blob/HEAD/src/trading_research_agents/llm/providers/typesafe.py)，2026-11-12 模型阅读</sub>

- **[typesafe-adblock](https://github.com/realZachi/typesafe-adblock)** — 一个 Chrome 扩展，逐个询问 DOM 元素是不是广告。
  <sub>`开源项目` · ★10+ · realzachi · `JS` · 调用点 [`src/typesafe.js`](https://github.com/realZachi/typesafe-adblock/blob/HEAD/src/typesafe.js)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[VerdictAD](https://github.com/sgstq0811/VerdictAD-Jev-AD)** — 免训练的少样本工业异常检测：开源的 Jev 风格模型 Clef-Flash 9B 以 noul 问题判断查询图及其局部窗口相对少量正常参考图是否有缺陷，再用这些概率重新加权现有检测器的图像分数和异常图，在 MVTec AD、VisA 和 MVTec LOCO AD 上评测。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · sgstq0811 · `Py` · `noul` · 引用文件 [`verdictad/decider.py`](https://github.com/sgstq0811/VerdictAD-Jev-AD/blob/HEAD/verdictad/decider.py)，2026-11-05 模型阅读 · ⚠ `并非 Jev 本身` `疑似 AI 生成` `作者自荐`</sub>

- **[vibecheck](https://github.com/jlowin/vibecheck)** — 把 System One 调用变成普通 Python 值的库：check（是/否）、classify（选一个）、label（选出所有适用项）和 score，支持阈值、“不确定”回答，以及把针对同一数据的多个问题合并成一批。可对接 TypeSafe 或任何兼容服务器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · jlowin · `Py` · `noul` · 调用点 [`src/vibecheck/backends.py`](https://github.com/jlowin/vibecheck/blob/HEAD/src/vibecheck/backends.py)，2026-10-24 模型阅读 · ⚠ `无许可证`</sub>

- **[wechat-jev-assistant](https://github.com/yushen100/wechat-jev-assistant)** — Windows 微信对话分析助手：本地读取、脱敏、TypeSafe Jev 判断与加密历史
  <sub>`开源项目` · ★10+ · yushen100 · `Py` · 调用点 [`src/wechat_jev/typesafe_client.py`](https://github.com/yushen100/wechat-jev-assistant/blob/HEAD/src/wechat_jev/typesafe_client.py)，2026-09-24 阅读</sub>

- **[x-filter](https://github.com/dfolloni82/x-filter)** — 一个清理 X 时间线的 Chrome 扩展：你写下想看和不想看的内容，Jev 针对每条帖子就这些规则回答是非题，不通过的帖子折叠成一行低调的提示，点击即可展开。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dfolloni82 · `JS` · `noul` · 调用点 [`src/background.js`](https://github.com/dfolloni82/x-filter/blob/HEAD/src/background.js)，2026-12-25 模型阅读</sub>

- **[x-scanner](https://github.com/oso95/x-scanner)** — Chrome 扩展：给你在 X 上滑过的每条帖子打上类型化 Jev 判断与实时评分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · oso95 · `TS` · 调用点 [`src/shared/jev.ts`](https://github.com/oso95/x-scanner/blob/HEAD/src/shared/jev.ts)，2026-09-22 阅读</sub>

- **[xscout](https://github.com/ethan-ab/xscout-jev)** — 按一份个人配置监视 X 上重要的动态：Jev 对每条帖子判断话题和发帖人、检查排除条件、为重要性和相关性打分并选出适用的行动，再由确定性规则结合热度，把“重大”“趋势”或“值得注意”的提醒连同起草提示词发到 Slack。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ethan-ab · `TS` · `choice` · `noul` · `score` · 调用点 [`src/jev.ts`](https://github.com/ethan-ab/xscout-jev/blob/HEAD/src/jev.ts)，2026-11-04 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[xtags](https://github.com/manifoldor/xtags)** — 在 X 的时间线上，给每条帖子标出它想让你干什么 —— 判断来自只返回概率、不生成文本的 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · manifoldor · `JS` · 调用点 [`extension/service.js`](https://github.com/manifoldor/xtags/blob/HEAD/extension/service.js)，2026-09-22 阅读</sub>

- **[弦外之音 JevGuide](https://github.com/nisaka520/jevguide)** — 面向微信的 Android 无障碍应用：读取屏幕上的聊天内容，在一次请求中向 Jev 提出八个问题——对方的意图、情绪和着急程度，是否需要回复、回复是否有风险，该怎么做，适合哪种回复风格，以及关系进展（攻略度）评分。随后由聊天模型起草三条回复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · nisaka520 · `Kt` · `choice` · `score` · `noul` · 调用点 [`app/src/main/java/io/github/nisaka520/jevguide/Prompt.kt`](https://github.com/nisaka520/jevguide/blob/HEAD/app/src/main/java/io/github/nisaka520/jevguide/Prompt.kt)，2026-10-31 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[言外 Yanwai](https://github.com/yirc99/yanwai)** — Android 上的微信 LSPosed/Xposed 模块：针对一条聊天消息及其前文，分两轮用 `choice` 问题向 Jev 询问发送者的情绪（十个选项）、聊天场景以及对话在等待怎样的回应；随后由 LLM 起草回复或新话题。它从不自动发送消息。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · yirc99 · `Kt` · `choice` · 调用点 [`app/src/main/java/dev/jev/wechatmood/analysis/JevProtocol.kt`](https://github.com/yirc99/yanwai/blob/HEAD/app/src/main/java/dev/jev/wechatmood/analysis/JevProtocol.kt)，2026-10-30 模型阅读 · ⚠ `无许可证` `需第三方密钥`</sub>

- **[actual-jev](https://github.com/acifani/actual-jev)** — 一个为 Actual Budget 中未分类交易自动归类的命令行工具：对每笔交易，它以已分类的历史交易为例，询问 Jev 该归入预算中的哪个类别，并只采用置信度高于阈值的答案。可以先试运行预览建议。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · acifani · `TS` · `choice` · 调用点 [`src/classifier.ts`](https://github.com/acifani/actual-jev/blob/HEAD/src/classifier.ts)，2026-12-14 模型阅读</sub>

- **[agent-fastpath](https://github.com/abhishekswe/agent-fastpath)** — Jev MCP server：给编程智能体的决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · abhishekswe · `TS` · 调用点 [`packages/provider-typesafe/src/client.ts`](https://github.com/abhishekswe/agent-fastpath/blob/HEAD/packages/provider-typesafe/src/client.ts)，2026-09-22 阅读</sub>

- **[agentmailguard](https://github.com/ivanrvpereira/agentmailguard)** — 一个位于 AI 智能体与 Microsoft 365 或 Gmail 邮件和日历之间的守护进程：在智能体看到邮件之前，Jev 用是非题筛查每封邮件是否含提示注入或涉及账户安全，可用选择题挑选文件夹，并由策略决定每次写操作是执行、暂缓还是拒绝。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ivanrvpereira · `Go` · `noul` · `choice` · 调用点 [`internal/screening/screening.go`](https://github.com/ivanrvpereira/agentmailguard/blob/HEAD/internal/screening/screening.go)，2026-12-23 模型阅读</sub>

- **[agi-jev-containment](https://github.com/carlosedm10/agi-jev-containment)** — 本地 AI 智能体监控：链路级恶意智能体检测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · carlosedm10 · `Py` · 调用点 [`backend/app/classification/jev.py`](https://github.com/carlosedm10/agi-jev-containment/blob/HEAD/backend/app/classification/jev.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[ai-playlist-bucketer](https://github.com/gdsmith1/ai-playlist-bucketer)** — 把导出的播放列表按流派分桶：先依据 Last.fm 标签把专辑归成建议的桶，再询问 Jev 每张专辑与你保留或自写的每个桶的契合程度，每个桶一个打分问题，最后为每个桶输出一个 CSV 并生成看板页面。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gdsmith1 · `Py` · `score` · 调用点 [`bucketer/jev.py`](https://github.com/gdsmith1/ai-playlist-bucketer/blob/HEAD/bucketer/jev.py)，2026-12-26 模型阅读 · ⚠ `无许可证`</sub>

- **[anofox-decide](https://github.com/DataZooDE/anofox-decide)** — DuckDB 扩展，可在 SQL 里调用决策模型：noul、choice、score 函数并发作用于表中各行，decide_answers 则把关于同一段文本的多个问题放进一个请求。TypeSafe 上的 Jev 是它的远程提供方之一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · DataZooDE · `C++` · `noul` · `choice` · `score` · 调用点 [`src/decide_remote.cpp`](https://github.com/DataZooDE/anofox-decide/blob/HEAD/src/decide_remote.cpp)，2026-11-17 模型阅读</sub>

- **[Antibait](https://github.com/mormonnegro/antibait)** — 一个 Chrome 和 Brave 扩展，在 X、Reddit、YouTube 等网站上隐藏愤怒诱饵和标题党：Jev 针对每条帖子的语气回答四到六个是非题外加一个主题选择题，基于本地嵌入的小型个人过滤器则从你的标记中学习。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mormonnegro · `JS` · `noul` · `choice` · 调用点 [`src/lib/jev.js`](https://github.com/mormonnegro/antibait/blob/HEAD/src/lib/jev.js)，2026-12-25 模型阅读 · ⚠ `无许可证`</sub>

- **[astrbot_plugin_jev](https://github.com/czyczy23/astrbot_plugin_jev)** — AstrBot 群聊插件的分支，在机器人插话之前询问 System One 决策模型：是否值得开口（noul）、话题相关度（score）以及以何种方式加入（choice）。提供方设为 OpenRouter 时由 Jev 作答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · czyczy23 · `Py` · `noul` · `score` · `choice` · 调用点 [`utils/systemone_judge.py`](https://github.com/czyczy23/astrbot_plugin_jev/blob/HEAD/utils/systemone_judge.py)，2026-11-20 模型阅读</sub>

- **[AutoLaya](https://github.com/DreamBlooms/Jev-AutoLaya)** — 一个用于构建领域决策模型的本地网页工作台：由 LLM 生成领域文本，Jev 作为教师按你定义的选择题、是非题、评分题给文本打标，人工审核标签，冻结后的数据集用来训练 Laya 或 GLiNER 模型，再由你自行评估和部署。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · DreamBlooms · `Py` · `choice` · `score` · `noul` · 调用点 [`backend/app/services/teachers/jev.py`](https://github.com/DreamBlooms/Jev-AutoLaya/blob/HEAD/backend/app/services/teachers/jev.py)，2026-12-01 模型阅读</sub>

- **[Awesome Jev — Verified](https://github.com/punk2898/awesome-jev-verified)** — 一份精选的 Jev 开源项目列表，每一项都链接到调用 Jev 的那行代码；其分类脚本经 Vercel AI Gateway 把每个收录的仓库发给 Jev，用 choice 判断类别，用 noul 判断它是否真的使用 Jev、是否可复用，并用 score 评估成熟度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · punk2898 · `JS` · `choice` · `noul` · `score` · 调用点 [`scripts/classify.mjs`](https://github.com/punk2898/awesome-jev-verified/blob/HEAD/scripts/classify.mjs)，2026-12-17 模型阅读</sub>

- **[Basura Vision](https://github.com/sipelepis/basura-vision)** — 一个 Windows 应用和处理流程，在视频里找出垃圾，并把每件分到菲律宾法律规定的四类垃圾桶：由本地检测器或 Jev 自带的框选搜索给出候选区域，再由 Jev 判断每个裁剪图是否为独立的实体物件，并选出其材质，选项按两种顺序各问一次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sipelepis · `JS` · `choice` · `noul` · 调用点 [`src/questions.js`](https://github.com/sipelepis/basura-vision/blob/HEAD/src/questions.js)，2026-11-30 模型阅读 · ⚠ `无许可证` `厂商自报数据`</sub>

- **[BotStory](https://github.com/Incluwin/BotStory)** — 一个 MapleStory v83 服务器，其中自主行动的同伴、居民和市民可以向 Jev 请求可选的类型化判断：没有分类器匹配的聊天意图、对交易报价和组队任务提问的回复、Director 的下一步行动和练级地图、新角色名以及玩家举报。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Incluwin · `Java` · `choice` · `noul` · `score` · 调用点 [`src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java`](https://github.com/Incluwin/BotStory/blob/HEAD/src/main/java/server/agents/integration/typesafe/TypeSafeSettings.java)，2026-12-31 模型阅读</sub>

- **[btc-jev-signal](https://github.com/WebGrga/btc-jev-signal)** — 实验性的多周期 BTC 信号生成器，使用 Jev 概率与交易所数据。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · webgrga · `TS` · 调用点 [`src/experiment-jev.ts`](https://github.com/WebGrga/btc-jev-signal/blob/HEAD/src/experiment-jev.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[btx-skill-jev-judge](https://github.com/bitranox/btx-skill-jev-judge)** — 一个只含一个技能 jev-judge 的 Claude Code 插件：当同一个判断要对大量条目重复进行（例如给 600 张客服工单打标签）时，Claude 通过一个经过测试的命令行工具把它交给 Jev，为每个条目问一个 noul、choice 或 score，而不必把每个条目都读进自己的上下文。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bitranox · `Py` · `noul` · `choice` · `score` · 调用点 [`src/btx_skill_jev_judge/adapters/jev/client.py`](https://github.com/bitranox/btx-skill-jev-judge/blob/HEAD/src/btx_skill_jev_judge/adapters/jev/client.py)，2026-11-25 模型阅读</sub>

- **[c9r plugins (browser-check, soft-lint)](https://github.com/c9r-dev/plugins)** — 供 Claude Code 和 Codex 使用、以 Jev 为分类器的插件：browser-check 在真实浏览器里执行用平实英语写的检查清单，问每一步指的是哪个元素（choice）、每项检查是否成立（noul）；soft-lint 针对 diff 新增的代码行提出是非规则问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · c9r-dev · `TS` · `choice` · `noul` · 调用点 [`shared/classifier.ts`](https://github.com/c9r-dev/plugins/blob/HEAD/shared/classifier.ts)，2026-11-13 模型阅读</sub>

- **[Call Coach](https://github.com/byrondarlison/call-coach)** — Mac 上用于面试和需求访谈的实时清单。每段转写完成后，Jev 选出问的是清单上的哪个问题，用 noul 判断每个问题是否已被回答、某个回答是否值得追问，并察觉通话是否要结束。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · byrondarlison · `Py` · `Swift` · `noul` · `choice` · 调用点 [`callcoach/jev.py`](https://github.com/byrondarlison/call-coach/blob/HEAD/callcoach/jev.py)，2026-11-22 模型阅读</sub>

- **[candidate-experience-benchmark](https://github.com/adambkovacs/candidate-experience-benchmark)** — 基准测试：60 条合成的求职者评价，每条四项 choice 判断（情绪、是否需要跟进、是否报告了严重问题、能否作为推荐语），在固定版本的托管 Jev 上运行，并与其他决策模型和通用 LLM 对比。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · adambkovacs · `Py` · `choice` · 调用点 [`scripts/jev_benchmark.py`](https://github.com/adambkovacs/candidate-experience-benchmark/blob/HEAD/scripts/jev_benchmark.py)，2026-11-14 模型阅读</sub>

- **[classifier-bench](https://github.com/CMaintz/classifier-bench)** — 一个快速类型化分类器与 LLM 的正面对比基准：把 31 个任务中的 2,321 个带标签用例同样发给 Jev、OpenAI Decisions、Cloudflare Clef、Microsoft-Decision-1 和 Claude 模型，并报告延迟尾部、可靠性、成本和校准情况及其置信区间。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · CMaintz · `Py` · `choice` · `score` · `noul` · 调用点 [`src/classifier_bench/classifiers.py`](https://github.com/CMaintz/classifier-bench/blob/HEAD/src/classifier_bench/classifiers.py)，2026-12-30 模型阅读</sub>

- **[Clefmail for Google Cloud](https://github.com/dctanner/clefmail-gcloud)** — 一个部署在 Google Cloud 上的 Gmail 自动分拣工具：每来一封新邮件，就就你设定的去向向决策模型提一个选择题，比如归档标签、留在收件箱、疑似钓鱼或核验发件人，然后归档、存档或暂扣邮件；Jev 是三种可选模型之一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dctanner · `TS` · `choice` · 调用点 [`src/classifier.ts`](https://github.com/dctanner/clefmail-gcloud/blob/HEAD/src/classifier.ts)，2026-12-08 模型阅读 · ⚠ `无许可证`</sub>

- **[Codex Decision](https://github.com/elhaus-tools/Codex-Decision)** — 面向 Codex 的 VS Code 扩展：对长工具输出的每一行用一个 noul 问决策模型，这一行是否包含任务需要的发现，然后缩短输出并链接到原文。它的 MCP 工具还会给上下文候选打分、给测试失败分类、核对完成声明。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · philippelhaus · `Rs` · `noul` · `score` · `choice` · 调用点 [`rust/decision/src/provider.rs`](https://github.com/elhaus-tools/Codex-Decision/blob/HEAD/rust/decision/src/provider.rs)，2026-11-21 模型阅读</sub>

- **[ComfyUI System One](https://github.com/dante01yoon/ComfyUI-SystemOne)** — ComfyUI 自定义节点：根据类型化判断为工作流分支，比如提示词想要哪种风格、是否对儿童过于血腥、是否提到了真实人物；用一个下拉框就能在 Jev、Laya 和 Cloudflare 的 Clef 之间切换后端。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · dante01yoon · `Py` · `choice` · `noul` · `score` · 调用点 [`systemone/backends.py`](https://github.com/dante01yoon/ComfyUI-SystemOne/blob/HEAD/systemone/backends.py)，2026-11-11 模型阅读</sub>

- **[Component Charades](https://github.com/southleft/component-charades)** — 一个面向设计系统的「禁词猜谜」游戏：你在不说禁用词的前提下描述一个 UI 组件，边输入边由 Jev 用一道选择题给全部 135 个组件排序，用是非题判断描述是否含糊、讲到了哪些方面，置信度超过 0.85 就抢答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · southleft · `TS` · `choice` · `noul` · `score` · 调用点 [`src/lib/jev/questions.ts`](https://github.com/southleft/component-charades/blob/HEAD/src/lib/jev/questions.ts)，2026-12-01 模型阅读 · ⚠ `无许可证`</sub>

- **[Conjevture](https://github.com/nibzard/conjevture)** — 一个 TypeScript 和 Python 库，根据不确定的判断和声明的依赖关系计算某条布尔规则成立的概率。它附带的浏览器游戏就杂乱的维修报告向 Jev 提出是非题或一道状态选择题，再组合答案决定何时派出无人机。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nibzard · `JS` · `noul` · `choice` · 调用点 [`examples/signal-workshop/provider.mjs`](https://github.com/nibzard/conjevture/blob/HEAD/examples/signal-workshop/provider.mjs)，2026-12-02 模型阅读</sub>

- **[CourtVision](https://github.com/aiden-guan/courtvision)** — 仅凭画面，在 Mac 上把单机位篮球视频转成回合、球权和技术统计；可选的 Jev 比赛语境会问打法类型（choice）、球权摘要是否清楚、某次进攻是否算精彩（noul）以及当时局面有多关键（score），用来引导解说。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aiden-guan · `Py` · `choice` · `noul` · `score` · 调用点 [`courtvision/decision/client.py`](https://github.com/aiden-guan/courtvision/blob/HEAD/courtvision/decision/client.py)，2026-11-25 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[datafusion-jev](https://github.com/hotdata-dev/datafusion-jev)** — 一个 Rust crate，为 DataFusion 56 的 SQL 增加 prompt_jev 函数：每行文本连同查询里写的问题发给 Jev，返回一个概率、列表中的一个选项或量表上的分数。批处理、重试和结果类型都由 crate 处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · hotdata-dev · `Rs` · 调用点 [`src/udf.rs`](https://github.com/hotdata-dev/datafusion-jev/blob/HEAD/src/udf.rs)，2026-12-11 模型阅读</sub>

- **[DataJevBench](https://github.com/datajuicer/DataJevBench)** — 一个包含 500 道数据工作流决策题的中英文基准：保留哪些记录、选哪种处理方案、输出质量如何、证据是否充分以及下一步该做什么。它把每道题作为一个选择题或打分题发送到 System One 端点，并对各模型排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · datajuicer · `Py` · `choice` · `score` · 调用点 [`datajevbench/engines.py`](https://github.com/datajuicer/DataJevBench/blob/HEAD/datajevbench/engines.py)，2026-12-19 模型阅读</sub>

- **[DecideBench](https://github.com/choyiny/decidebench)** — 一个基准，检验廉价决策模型能否做出前沿 LLM 能做对的决定：共 450 道题，Claude Opus 正确率 99.3%，从准确率、每次决策成本和延迟三方面评测 30 个决策模型，给出帕累托前沿而非排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · choyiny · `Py` · `choice` · 调用点 [`decidebench/systems/jev.py`](https://github.com/choyiny/decidebench/blob/HEAD/decidebench/systems/jev.py)，2026-12-25 模型阅读</sub>

- **[decidekit](https://github.com/debuffjp/decidekit)** — 可在浏览器或 Node 中运行的决策模型：为一段文本从你给的标签里选一个并给出置信度，没把握时向 LLM 学习；它还为 choice 问题提供 TypeSafe SDK 的调用形式（client.systemOne({ state, questions })），让为 Jev 写的代码能在本地运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · debuffjp · `TS` · 引用文件 [`src/typesafe.ts`](https://github.com/debuffjp/decidekit/blob/HEAD/src/typesafe.ts)，2026-11-13 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[DeciFlow](https://github.com/call518/deciflow-ai-decision)** — 把来自本地、SSH 或 HDFS 的文本日志和对话记录变成带类型判定的 Web 应用：每个配置对每个事件提出一个分类 choice、一个 score 和一个 noul，保留证据供人复核，之后还可以运行 Python 动作。Jev 是 Laya 之外的付费引擎。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · call518 · `Py` · `choice` · `score` · `noul` · 调用点 [`deciflow/classifier.py`](https://github.com/call518/deciflow-ai-decision/blob/HEAD/deciflow/classifier.py)，2026-11-21 模型阅读</sub>

- **[DeciLabel](https://github.com/EvanProgramming/decilabel)** — 一个 GitHub Action，为新建和更新的 issue 与拉取请求打标签：由决策 API（默认经 OpenRouter 调用 Jev）判断仓库现有标签中哪些有证据支持，Action 只添加超过阈值的标签，从不删除或新建标签。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · EvanProgramming · `TS` · `choice` · `noul` · 调用点 [`src/decisions.ts`](https://github.com/EvanProgramming/decilabel/blob/HEAD/src/decisions.ts)，2026-12-01 模型阅读</sub>

- **[Decision Lab](https://github.com/IslamBaraka90/jev-typesafe-real-financial-use-cases)** — 一个包含五十个金融演示的网站：就账本、订单、欺诈、钱包、交易和申报文件，把同样的类型化 choice、score 和 noul 发给 Jev，用已知数据给答案打分，并在日 K 线上回测 Jev 的交易决策；录制好的答案无需密钥即可重放。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · IslamBaraka90 · `JS` · `choice` · `noul` · `score` · 调用点 [`src/services/demo-runner.js`](https://github.com/IslamBaraka90/jev-typesafe-real-financial-use-cases/blob/HEAD/src/services/demo-runner.js)，2026-11-10 模型阅读</sub>

- **[Decision Model Benchmark](https://github.com/MuShan-bit/decision-moderation-bench)** — 一个零依赖的跑分台，让多个 System One 决策模型在同样的内容审核和视觉数据集上作答，比较准确率、F1、混淆矩阵、校准和延迟。经 TypeSafe 网关调用的 Jev 是其中一个提供方，其余还有阿里云 decision-model、StartLux、Cloudflare Clef 和 Kairos。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · MuShan-bit · `JS` · `choice` · 调用点 [`server/lib/env.mjs`](https://github.com/MuShan-bit/decision-moderation-bench/blob/HEAD/server/lib/env.mjs)，2026-12-13 模型阅读</sub>

- **[Decision Model Workbench](https://github.com/BatuhanYilmaz26/decision-model-workbench)** — 一个本地优先的决策模型工作台：先定义任务允许的结果并提供样例，然后直接或经 OpenRouter 调用 TypeSafe 的 Jev 等托管决策 API，或者训练并评估自己的模型，可在浏览器应用或 API 中使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · BatuhanYilmaz26 · `Py` · 调用点 [`decision_workbench/platform/hosted_transport.py`](https://github.com/BatuhanYilmaz26/decision-model-workbench/blob/HEAD/decision_workbench/platform/hosted_transport.py)，2026-12-07 模型阅读</sub>

- **[decision-models-lab](https://github.com/shashikantdev3/decision-models-lab)** — 通过 OpenRouter 的 decisions API 学习决策模型的实验室，把 Jev 和 Microsoft Decision-1 并排对比。hello-world 用一次调用分拣工单：是否紧急（noul）、派给哪个团队（choice）、严重程度（score）；后面的步骤把没把握的情况上报给 Claude。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · shashikantdev3 · `JS` · `noul` · `choice` · `score` · 调用点 [`examples/hello-world/hello.mjs`](https://github.com/shashikantdev3/decision-models-lab/blob/HEAD/examples/hello-world/hello.mjs)，2026-11-14 模型阅读</sub>

- **[DecisionForge](https://github.com/Blackteaxx/DecisionForge)** — 一个把决策场景变成已训练、已评估的决策模型的工具包：它从你的材料生成 Jev 格式的选择题、是非题和评分题数据，训练原生模型，并在同一评估集上与 Jev、免训练方法和对话模型对比，覆盖七个领域。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · Blackteaxx · `Py` · `choice` · `noul` · `score` · 调用点 [`src/decisionforge/eval/adapters/jev.py`](https://github.com/Blackteaxx/DecisionForge/blob/HEAD/src/decisionforge/eval/adapters/jev.py)，2026-11-28 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[DESIGN:OS Generative UI](https://github.com/jangtrinh/design-os-generative-ui)** — 面向 AI 智能体的流式 UI 运行时，可渲染实时 HTML、图表和 WebGL 组件。它的编排器先问本地 Laya 模型哪个组件和布局适合请求（choice）以及请求是否关于仪表盘、落地页或告警（noul），Laya 没有把握时再把同样的问题发给 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jangtrinh · `TS` · `choice` · `noul` · 调用点 [`src/engine/jev-adapter.ts`](https://github.com/jangtrinh/design-os-generative-ui/blob/HEAD/src/engine/jev-adapter.ts)，2026-11-18 模型阅读</sub>

- **[DGUI-HyperMem](https://github.com/ctaxnagomi/dgui-hypermem)** — 运行在 Cloudflare Workers 上的自托管长期记忆 MCP 服务器。Jev 给每条新记忆标注类型（choice）、判断它是否值得长期保留（noul）并给重要性打分；召回时用每个候选一个 noul 对向量和全文检索的候选重新排序，还会判断新记忆是否取代旧记忆。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ctaxnagomi · `TS` · `choice` · `noul` · `score` · 调用点 [`src/jev.ts`](https://github.com/ctaxnagomi/dgui-hypermem/blob/HEAD/src/jev.ts)，2026-11-21 模型阅读</sub>

- **[discoprint](https://github.com/lirantal/discoprint)** — 用 Jev 按主题、情绪与歌词复杂度给一位艺人的全部作品分类，并可视化呈现。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lirantal · `JS` · 调用点 [`src/jev.ts`](https://github.com/lirantal/discoprint/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[Donjon](https://github.com/game-design-projects/donjon)** — 一款手绘风格的 Godot 地牢探索游戏，采用 Undertale 式战斗，可以与怪物对话：Jev 读取每次遭遇，用选择题回答怪物的感受，判断它是否接受饶恕，以及下一次攻击的强度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · game-design-projects · `choice` · `score` · `noul` · 调用点 [`src/mind/jev_mind.gd`](https://github.com/game-design-projects/donjon/blob/HEAD/src/mind/jev_mind.gd)，2026-12-22 模型阅读 · ⚠ `无许可证`</sub>

- **[Doorman (jev-bouncer)](https://github.com/farahabuhmaidan/jev-bouncer)** — 一个针对工作消息的注意力过滤器：每条 Slack 私信、邮件、日历变更或失败的 CI 运行都成为一个事件，Jev 对其作出几项小判断，再由普通代码决定是打断、合并、委派还是丢弃；LLM 只负责撰写回复和摘要。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · farahabuhmaidan · `Py` · `choice` · `score` · `noul` · 调用点 [`pipeline/jev.py`](https://github.com/farahabuhmaidan/jev-bouncer/blob/HEAD/pipeline/jev.py)，2026-12-30 模型阅读</sub>

- **[dsh-fact-check](https://github.com/7starsseeker/dsh-fact-check)** — DeepSeek Harness 的事实核查技能，其中可选的 Jev 层提出事实性 noul，比如证据是否支持某条论断、是否已足够停止搜索、来源是否为一手来源；Jev 只能下调论断的可信等级，不能上调。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · 7starsseeker · `JS` · `noul` · 调用点 [`tools/jev-verdict.mjs`](https://github.com/7starsseeker/dsh-fact-check/blob/HEAD/tools/jev-verdict.mjs)，2026-11-11 模型阅读</sub>

- **[dsh-jev-decide](https://github.com/nanami-0713/dsh-jev-decide)** — DSH 插件：把 Jev 注册成一个智能体工具。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · nanami-0713 · `JS` · 调用点 [`lib/index.js`](https://github.com/nanami-0713/dsh-jev-decide/blob/HEAD/lib/index.js)，2026-09-22 阅读</sub>

- **[dsh-memory-hybrid](https://github.com/dolou12388/dsh-memory-hybrid)** — 一个为 DeepSeek Harness 提供长期记忆的插件，记忆有轻重、会遗忘、可复活：开启后，它会问 Jev 每条候选记忆属于哪一类、值不值得长期保留，再据此决定是否以及如何存储。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · dolou12388 · `JS` · `choice` · 调用点 [`plugin/src/pipeline/extract.js`](https://github.com/dolou12388/dsh-memory-hybrid/blob/HEAD/plugin/src/pipeline/extract.js)，2026-12-09 模型阅读</sub>

- **[dsh-session-prefix](https://github.com/john-walks-slow/dsh-session-prefix)** — 一个 DeepSeek Harness 插件，判断每个会话所处的状态并在会话标题前加上表情前缀：它默认经 OpenRouter 的决策 API 向 Jev 提一道选择题，从配置好的状态中选一个。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · john-walks-slow · `TS` · `choice` · 调用点 [`src/jev.ts`](https://github.com/john-walks-slow/dsh-session-prefix/blob/HEAD/src/jev.ts)，2026-12-05 模型阅读</sub>

- **[DuckDB Dual Cognition](https://github.com/prasanthj/duckdb-dual-cognition)** — 原生 DuckDB 扩展：用 SQL 函数批量对每一行问 Jev choice、score 和 noul，包括从候选里为一行挑出外键，或答 ambiguous、no_match；只有置信度低于阈值的行才交给 OpenAI 模型去推理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · prasanthj · `C++` · `choice` · `score` · `noul` · 调用点 [`src/dc_extension.cpp`](https://github.com/prasanthj/duckdb-dual-cognition/blob/HEAD/src/dc_extension.cpp)，2026-11-11 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[DuoMind](https://github.com/j1s4nn/duomind)** — 一个 OpenAI 兼容的本地服务器，把 llama.cpp 上的小模型与 Jev 搭配：在生成之前、之中和之后共 18 个决策点（是否需要推理、是否安全、输出格式、是否该停、是否重试）引导本地模型。提示词会发送给 TypeSafe，生成过程留在本地。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · j1s4nn · `Py` · `noul` · `choice` · 调用点 [`src/duomind/jev_client.py`](https://github.com/j1s4nn/duomind/blob/HEAD/src/duomind/jev_client.py)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Eikos Arena](https://github.com/caiovicentino/eikos-arena)** — 作者的开源模型 Eikos-27B 与 Jev 在 14 个 Hyperliquid 永续合约上的模拟交易对局：每 5 分钟两者拿到同一份行情快照和 28 个问题（每个市场一个做多、观望或做空的 choice，以及一个是否会上涨的 noul），按账户价值和 Brier 分数计分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · caiovicentino · `Py` · `choice` · `noul` · 调用点 [`arena/arena.py`](https://github.com/caiovicentino/eikos-arena/blob/HEAD/arena/arena.py)，2026-11-08 模型阅读</sub>

- **[ElBruno.AI.Decisions](https://github.com/elbruno/ElBruno.AI.Decisions)** — NuGet 上的统一 .NET API，用于分类、路由、按评分标准打分和命题判断，返回概率分布；其中一个包原生调用 Jev 的 POST /v1/systemone，另有调用微软 Foundry 决策模型和通过 Ollama 调用本地模型的包。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · elbruno · `C#` · `choice` · `score` · `noul` · 调用点 [`src/ElBruno.AI.Decisions.Jev/JevClient.cs`](https://github.com/elbruno/ElBruno.AI.Decisions/blob/HEAD/src/ElBruno.AI.Decisions.Jev/JevClient.cs)，2026-11-11 模型阅读</sub>

- **[Email classifier bake-off: spaCy vs Jev vs Claude](https://github.com/oluies/jev-vs-spacy)** — 一个 Braintrust 评测，在同样的两类邮件任务（垃圾邮件识别，以及英语和瑞典语的客服路由）上，用相同的测试行和评分器比较 spaCy 文本分类器、Jev、开源 Laya 模型和 Claude。Jev 通过 Pydantic AI 调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · oluies · `Py` · `choice` · 调用点 [`settings.py`](https://github.com/oluies/jev-vs-spacy/blob/HEAD/settings.py)，2026-12-12 模型阅读</sub>

- **[emoji-jev](https://github.com/colinmcdermott/emoji-jev)** — 跟得上打字速度的 emoji 自动补全。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · colinmcdermott · `TS` · 调用点 [`src/jev.ts`](https://github.com/colinmcdermott/emoji-jev/blob/HEAD/src/jev.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[ex-regex](https://github.com/nothans/ex-regex)** — 形似 re 模块的 Python 库，其查找、替换、切分、过滤和提取都按语义判断每个匹配：由 Jev 判断输入里的候选片段，所以每个匹配都是带偏移量的原文切片，绝不会编造文本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nothans · `Py` · `noul` · `choice` · `score` · 调用点 [`src/exregex/backends.py`](https://github.com/nothans/ex-regex/blob/HEAD/src/exregex/backends.py)，2026-11-11 模型阅读</sub>

- **[Fault Diagnosis PoC](https://github.com/meddle-connect/jev-fault-diagnosis-poc)** — 一个概念验证项目，通过模拟的 Modbus 设备回放压缩机遥测数据：由代码发现可疑行为，再由 Jev 回答这是机器手册里的哪种故障（或都不是）、有多严重、有多确定，答案再对照复核和开工单的阈值处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · meddle-connect · `TS` · `choice` · `noul` · `score` · 调用点 [`apps/backend/src/decision/jev/index.ts`](https://github.com/meddle-connect/jev-fault-diagnosis-poc/blob/HEAD/apps/backend/src/decision/jev/index.ts)，2026-12-12 模型阅读</sub>

- **[gavel (jif)](https://github.com/copyleftdev/gavel)** — 一个 Unix 管道工具，其命令 jif 用法类似 grep，但对每条记录向 Jev 提问而不是匹配模式，据此保留或丢弃记录、选择选项或给出分数，保持字节进字节出和 grep 的退出码。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · copyleftdev · `Rs` · 调用点 [`crates/gavel-cli/src/live.rs`](https://github.com/copyleftdev/gavel/blob/HEAD/crates/gavel-cli/src/live.rs)，2027-01-02 模型阅读</sub>

- **[GeoDecisions](https://github.com/cruiseresearchgroup/geodecisions)** — 一个研究型基准，评估决策模型的空间意识和地理偏差：根据图像、坐标或两者对卫星、日常和物种照片做地理感知分类，并就客观与主观主题为 2000 个世界地点打分。Jev 是受测模型之一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · cruiseresearchgroup · `Py` · `choice` · `score` · `noul` · 调用点 [`src/modules/typesafe_jev.py`](https://github.com/cruiseresearchgroup/geodecisions/blob/HEAD/src/modules/typesafe_jev.py)，2026-12-22 模型阅读</sub>

- **[github-issue-classification-using-jev](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev)** — 基于 Jev 的 GitHub issue 分类器。 <sub>(机翻)</sub>
  <sub>`开源项目` · kalyanm45 · `Py` · 调用点 [`src/ghtriage/adapters/typesafe.py`](https://github.com/KalyanM45/GitHub-Issue-Classification-Using-Jev/blob/HEAD/src/ghtriage/adapters/typesafe.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[gr-jev](https://github.com/Rushab1/gr-jev)** — 一篇论文的代码，研究当多个选项都正确时决策模型会怎样：面对同样必要的段落或完全相同的选项，Jev 把大部分概率压在其中一个上，因此用阈值挑选多个选项时会漏选；论文在多个任务上测量了这一现象。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · Rushab1 · `Py` · `choice` · `noul` · 调用点 [`src/grjev/jev.py`](https://github.com/Rushab1/gr-jev/blob/HEAD/src/grjev/jev.py)，2026-11-29 模型阅读</sub>

- **[grokbot-jev-jobs](https://github.com/mcgalleg/grokbot-jev-jobs)** — 求职流水线，用 Jev 按简历给公开职位打分：先只看标题做一次初筛，再对完整职位描述提出十四个问题（choice、score 和是否有硬性障碍的是非题），由代码合成一个分数。售前岗位会被忽略，点 Apply 按钮会把职位交给一个填表机器人。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mcgalleg · `TS` · `choice` · `score` · `noul` · 调用点 [`lib/jev/model.ts`](https://github.com/mcgalleg/grokbot-jev-jobs/blob/HEAD/lib/jev/model.ts)，2026-11-22 模型阅读 · ⚠ `无许可证`</sub>

- **[guard-jev](https://github.com/NorbertBodziony/guard-jev)** — 一个文本审核演示：一次 systemOne 调用并行检查七个 Noul 风险项和一个严重程度 Score，最终结论由代码按策略阈值计算。 <sub>(机翻)</sub>
  <sub>`开源项目` · norbertbodziony · `TS` · 调用点 [`app/api/moderate/route.ts`](https://github.com/NorbertBodziony/guard-jev/blob/HEAD/app/api/moderate/route.ts)，2026-09-24 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[Gut Check for Home Assistant](https://github.com/funkadelic/ha-gutcheck)** — Home Assistant 集成，每周用 Jev 做一次体检：给待装的更新打分（score），并为区域、设备类别、标签和记录器设置挑选建议（choice）。Jev 没把握时不碰该项，所有发现都放在 Repairs（修复）里等主人处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · funkadelic · `Py` · `choice` · `score` · 调用点 [`custom_components/gutcheck/client.py`](https://github.com/funkadelic/ha-gutcheck/blob/HEAD/custom_components/gutcheck/client.py)，2026-11-14 模型阅读</sub>

- **[HekaJev](https://github.com/zurk/hekajev)** — 回答关于 Git 历史的问题：对每个提交，把 YAML 里写的筛选条件作为 noul、把每组类别作为一个 choice（或每个标签一个 noul）去问 Jev；会拆分大型提交，并把每个结果背后的证据、答案和成本保存为 JSONL、日志和 HTML 报告。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zurk · `Py` · `noul` · `choice` · 调用点 [`src/hekajev/jev.py`](https://github.com/zurk/hekajev/blob/HEAD/src/hekajev/jev.py)，2026-11-13 模型阅读</sub>

- **[Heliotrope](https://github.com/StellarieX/Heliotrope)** — 一个家庭用电与电动车充电调度器，在共用馈线上比较多种充电方案：配置后，Jev 会给每个保存的家庭负载分类（能否以及如何错峰、属于哪类），并为每个电器的重要程度打分，调度器据此安排。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · StellarieX · `Py` · `choice` · `score` · 调用点 [`backend/app/services/jev_client.py`](https://github.com/StellarieX/Heliotrope/blob/HEAD/backend/app/services/jev_client.py)，2026-12-12 模型阅读</sub>

- **[hermes-jev-curator](https://github.com/anpicasso/hermes-jev-curator)** — 为 Hermes Curator 提供带类型的 Jev 关系治理与安全的归档计划。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · anpicasso · `Py` · 调用点 [`plugin/transport.py`](https://github.com/anpicasso/hermes-jev-curator/blob/HEAD/plugin/transport.py)，2026-09-24 阅读</sub>

- **[himalaya-jev-mail-classify](https://github.com/initrd/himalaya-jev-mail-classify)** — 用语言模型给 Gmail 打标签、排优先级：通过 himalaya 读取邮件，用 Jev（TypeSafe）为每个会话分类。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · initrd · `Py` · 调用点 [`mail_classify.py`](https://github.com/initrd/himalaya-jev-mail-classify/blob/HEAD/mail_classify.py)，2026-09-24 阅读</sub>

- **[hush](https://github.com/emreozyoruk/hush)** — 不确定时保持沉默的 issue 分拣：校准过的标签，含垃圾与重复检测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · emreozyoruk · `JS` · 调用点 [`src/jev.js`](https://github.com/emreozyoruk/hush/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[inbox-jev](https://github.com/hellolitebox/litebox-inbox-jev)** — Gmail 分拣工具：每隔几分钟对每封新邮件向 Jev 询问类别（choice），并用 noul 判断是否需要回复以及各个已配置的标签，然后打标签、归档、退订或把诈骗邮件移入垃圾箱；没把握的留待复核，并从用户的更正中学习发件人规则。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hellolitebox · `Py` · `choice` · `noul` · 调用点 [`src/inbox_jev/classifier.py`](https://github.com/hellolitebox/litebox-inbox-jev/blob/HEAD/src/inbox_jev/classifier.py)，2026-11-21 模型阅读</sub>

- **[IronBee Express](https://github.com/ironbee-ai/ironbee-express)** — 一个由目标驱动、并会复查运行结果的浏览器智能体：每一步都是 Jev 在页面提供的控件、选项和值之间做一次 choice，模型输出不会变成选择器；运行结束后，Jev 根据最终页面、API 响应和后端日志判断目标是否达成以及失败原因。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ironbee-ai · `TS` · `choice` · 调用点 [`src/engine/jev.ts`](https://github.com/ironbee-ai/ironbee-express/blob/HEAD/src/engine/jev.ts)，2026-12-31 模型阅读</sub>

- **[Jeff](https://github.com/saembit/jeff-bot)** — 一个 Discord 机器人，每项功能都是一个 Jev 问题：/settle 从两个答案中选出更好的，/rank 按每条标准给条目打分，论坛帖子会被打上合适的标签或不打，帮助频道会判断一条消息是不是某条 FAQ 能回答的问题，桌游的神谕和赔率游戏则用 noul。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · saembit · `Py` · `choice` · `noul` · `score` · 调用点 [`src/utils/jev.py`](https://github.com/saembit/jeff-bot/blob/HEAD/src/utils/jev.py)，2026-11-24 模型阅读</sub>

- **[jev (Claude Code plugin, zachshallbetter)](https://github.com/zachshallbetter/claude-jev)** — 一个 Claude Code 插件：用预设或你自己的问题，借助 Jev 对大批文本进行分类、分诊、标记或打分；用标注样本校准阈值；还可选择为每条提示估计规模以推荐模型，并自动批准 Jev 确信属于常规操作的 Bash 命令。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · zachshallbetter · `Py` · `choice` · `noul` · `score` · 调用点 [`skills/jev/scripts/jev.py`](https://github.com/zachshallbetter/claude-jev/blob/HEAD/skills/jev/scripts/jev.py)，2026-12-16 模型阅读</sub>

- **[Jev Active Reply (AstrBot plugin)](https://github.com/muyouzhi6/astrbot_plugin_jev_active_reply)** — 一个 AstrBot 插件，决定机器人何时加入群聊：由 Jev 回答一组是非题，判断最新消息是否在对机器人说话、是否延续了它参与的对话、是否欢迎一句简短回复、插话是否会打扰别人；之后才由机器人的主模型写回复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · muyouzhi6 · `Py` · `noul` · 调用点 [`policy.py`](https://github.com/muyouzhi6/astrbot_plugin_jev_active_reply/blob/HEAD/policy.py)，2026-11-30 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Atlas](https://github.com/gorock007/jev-atlas)** — 一个关于 Jev 的独立实用指南（构建蓝图、说法核查表、只读 MCP 服务器）。作者的智能体交接脚本向 Jev 提十几个 noul 来检查每份任务简报，提一个工作量 score 并作为影子路由结论记录，再用一个 choice 判断每个工作终端在做什么。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gorock007 · `sh` · `TS` · `noul` · `score` · `choice` · 调用点 [`handoffs/bin/jev.sh`](https://github.com/gorock007/jev-atlas/blob/HEAD/handoffs/bin/jev.sh)，2026-12-31 模型阅读</sub>

- **[JEV Attack Surface Analysis](https://github.com/franciscocarloserra/jev-attack-surface-analysis)** — 在给定美元预算内绘制 Python 或 JavaScript 后端的攻击面：由 Jev 判断哪些目录是生产代码、给每个文件的暴露程度打分、判断每个函数的角色，再挑出不可信输入到达危险调用的那一行，交给智能体去核实。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · franciscocarloserra · `Py` · `noul` · `score` · `choice` · 调用点 [`attack_surface_scan.py`](https://github.com/franciscocarloserra/jev-attack-surface-analysis/blob/HEAD/attack_surface_scan.py)，2026-11-30 模型阅读</sub>

- **[Jev Benchmark](https://github.com/yididev/jev-benchmark)** — 基于评分细则的零样本分类、链式决策树执行和考试评分基准。每份文档以一个 choice 发给 Jev，criteria 是细则中各文件夹的完整描述，并与两个 Claude 模型、OpenJev 和其他开源权重决策模型比较准确率、校准和价格。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · yididev · `Py` · `choice` · 调用点 [`arms/jev.py`](https://github.com/yididev/jev-benchmark/blob/HEAD/arms/jev.py)，2026-11-18 模型阅读</sub>

- **[JEV Book Tags](https://github.com/iamjonatha/jev-book-tags)** — 一个 calibre 插件，为书籍建议主题和体裁标签：它为每个启用的类别问 Jev 一道是非题，另问一道描述或 EPUB 摘录是否足以判断，超过阈值的标签先交给用户审阅再应用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · iamjonatha · `Py` · `noul` · 调用点 [`plugin/core.py`](https://github.com/iamjonatha/jev-book-tags/blob/HEAD/plugin/core.py)，2026-12-02 模型阅读</sub>

- **[Jev by Example](https://github.com/ReallyArtificial/jev-by-example)** — 十个可运行的 JavaScript 智能体决策，一个文件一个：新记忆与旧记忆冲突时该改还是该留、工具返回 200 是否真的完成了任务、写入超时后该重试还是该对账、上下文分块在预算内如何取舍、压缩后的交接是否丢掉了某条禁令。Jev 只回答带类型的问题，阈值和最终提案由普通代码决定。
  <sub>`开源项目` · Really Artificial · `JS` · `choice` · `score` · `noul` · 调用点 [`src/client.mjs`](https://github.com/ReallyArtificial/jev-by-example/blob/HEAD/src/client.mjs)，2026-09-22 阅读 · ⚠ `疑似 AI 生成`</sub>

- **[Jev Cards](https://github.com/Jose-Sabater/jevcards)** — 与 Jev 在同一组图片卡上对战的视觉问答游戏：服务器把每张卡的图片和一个问题发给 Jev，点选和按钮卡是一个 choice，选项只描述各物体所在的位置，点位置的卡则是一个 box，再把 Jev 的答案和用时与玩家的并排判分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Jose-Sabater · `TS` · `choice` · 调用点 [`server/jev.ts`](https://github.com/Jose-Sabater/jevcards/blob/HEAD/server/jev.ts)，2026-11-20 模型阅读</sub>

- **[Jev Chat Gate](https://github.com/pandore/jev-chat-gate)** — 让群聊智能体在有用时无需被 @ 也能加入对话。对每条未 @ 的消息，Jev 回答四个 noul（是否是开放的请求、是否针对他人或情绪激烈、是否已有人回答、智能体能否补充具体内容），再由阈值决定主模型是否可以回复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · pandore · `JS` · `noul` · 调用点 [`src/jev.js`](https://github.com/pandore/jev-chat-gate/blob/HEAD/src/jev.js)，2026-11-18 模型阅读</sub>

- **[Jev Cleaning and Tagging](https://github.com/ClehmanGit/jev-cleaning-and-tagging)** — 一条把未标注文档文件夹（手册、图纸、扫描件、发票）变成带标签文库的流水线：先把每个文件清洗成文本，再按你的分类体系为每个标签向 Jev 提一个是非题，把保留的标签写入文件自身的元数据并回读校验。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ClehmanGit · `Py` · `noul` · 调用点 [`jevtag/judge.py`](https://github.com/ClehmanGit/jev-cleaning-and-tagging/blob/HEAD/jevtag/judge.py)，2026-12-15 模型阅读</sub>

- **[Jev Content Filter](https://github.com/Aladincz/Jev-Content-Filter)** — 一个隐藏你不关心的分类广告和拍卖商品的浏览器扩展：你用平实的语言写下筛选条件，它就页面上的每条广告向 Jev 提一个是非题，不符合的广告会被折叠隐藏。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Aladincz · `JS` · `noul` · 调用点 [`src/api.js`](https://github.com/Aladincz/Jev-Content-Filter/blob/HEAD/src/api.js)，2026-12-09 模型阅读</sub>

- **[Jev Deterministic Decision Benchmark](https://github.com/etsabary/jev-deterministic-benchmark)** — 包含 1,000 道确定性决策题的基准，涵盖 25 类推理，每题是一个五选一的 choice，经 TypeSafe、OpenRouter 和 Experiential Labs 发给 Jev，记录所选答案、各选项概率以及每条路由返回的模型。后续报告又加入 136 道配对的诊断题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · etsabary · `Py` · `choice` · 调用点 [`run_benchmark.py`](https://github.com/etsabary/jev-deterministic-benchmark/blob/HEAD/run_benchmark.py)，2026-11-20 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Driver](https://github.com/reinhard-z/vision-jev)** — 浏览器驾驶游戏：Florence-2 为你拖到路上的图片生成描述，Cloudflare Worker 再问 Jev 该采取的驾驶动作、物体类别和限速，每项都是 choice。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · reinhard-z · `TS` · `choice` · 调用点 [`worker/src/jev.ts`](https://github.com/reinhard-z/vision-jev/blob/HEAD/worker/src/jev.ts)，2026-11-14 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jev Feedback Triage](https://github.com/danvega/jev-feedback-triage)** — 一个 Spring Boot 示例，演示 Spring AI 2.1 新增的 Decision API：对每条客户消息，Jev 回答是否紧急、该由哪个团队（账务、技术或销售）处理，以及客户的情绪如何。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · danvega · `Java` · `noul` · `choice` · `score` · 调用点 [`src/main/java/dev/danvega/triage/FeedbackTriageApplication.java`](https://github.com/danvega/jev-feedback-triage/blob/HEAD/src/main/java/dev/danvega/triage/FeedbackTriageApplication.java)，2026-12-13 模型阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[Jev for Google Sheets](https://github.com/Cab14bacc/jev-sheets)** — 一个 Google Sheets 插件，用公式就单元格中的文本询问 Jev：JEV_IF 和 JEV_PROB 提是非题，JEV_CHOICE 从你的类别中选一个，JEV_SCORE 把文本放到你的量表上，置信度低于你设定的值时返回 UNSURE。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · Cab14bacc · `TS` · 调用点 [`src/core/protocol.ts`](https://github.com/Cab14bacc/jev-sheets/blob/HEAD/src/core/protocol.ts)，2026-12-15 模型阅读</sub>

- **[Jev for Marketers](https://github.com/brent-phillips/jev-for-marketers)** — 一份面向营销运营决策的 Jev 实操指南，附带一个 Claude 技能和四个可修改的配方：线索分配、素材打标、回复分拣和口径检查；批处理脚本逐行读取 CSV，按每个配方向 Jev 提出选择题、评分题和是非题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · brent-phillips · `Py` · 调用点 [`jev-marketing-decisions/scripts/jev_batch.py`](https://github.com/brent-phillips/jev-for-marketers/blob/HEAD/jev-marketing-decisions/scripts/jev_batch.py)，2026-12-01 模型阅读</sub>

- **[Jev for QA / SDET demos](https://github.com/gauravkhuraana/jev-qa-demos)** — 面向测试人员的 Jev 视频演示代码，经 Vercel AI Gateway 和 AI SDK 调用：按根因（choice）、对发布的影响（score）以及重试能否通过（noul）分诊失败的 CI 测试，并用 noul 审查智能体要执行的命令、检查 RAG 回答是否有依据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · gauravkhuraana · `TS` · `choice` · `score` · `noul` · 调用点 [`src/lib/triage.ts`](https://github.com/gauravkhuraana/jev-qa-demos/blob/HEAD/src/lib/triage.ts)，2026-11-20 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Mail (KirtanUgreja)](https://github.com/KirtanUgreja/jev-mail)** — Chrome 和 Brave 扩展，用每封邮件一次 Jev 请求来整理 Gmail：用 choice 判断类别和优先级，用 noul 判断是否重要、是否需要回复、是否未经请求、是否垃圾邮件等。它会打上 Jev 标签、可以自动归档，并按发件人清理垃圾邮件，先预览、只移到回收站、可一键撤销。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · KirtanUgreja · `JS` · `choice` · `noul` · 调用点 [`src/common/jev.js`](https://github.com/KirtanUgreja/jev-mail/blob/HEAD/src/common/jev.js)，2026-11-23 模型阅读</sub>

- **[Jev Mail Triage for Proton Mail](https://github.com/soderlind/jev-mail-triage)** — 一个 Mac 工具，通过 Proton Mail Bridge 读取 Proton Mail 新邮件，并就每封邮件询问 Jev 两个问题：是否为不请自来的垃圾邮件，是否为诈骗或钓鱼；默认只记录答案，只有开启后才把邮件移到复核文件夹。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · soderlind · `Py` · `noul` · 调用点 [`src/jev_mail_triage/classifier.py`](https://github.com/soderlind/jev-mail-triage/blob/HEAD/src/jev_mail_triage/classifier.py)，2026-12-29 模型阅读</sub>

- **[Jev MCP Server](https://github.com/MattiooFR/mcp-server-jev)** — 一个 MCP 服务器，为 Codex、Claude 等客户端提供两个工具：jev_evaluate 针对所给内容提出混合的 noul、choice 和 score 问题；jev_classify 按共用的类别定义（必须含一个 none 类）为每个条目问一个 choice，并返回各类别及其概率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · MattiooFR · `JS` · `choice` · `noul` · `score` · 调用点 [`src/client.mjs`](https://github.com/MattiooFR/mcp-server-jev/blob/HEAD/src/client.mjs)，2026-11-24 模型阅读</sub>

- **[Jev Moderation for Laravel](https://github.com/phoenix1331/laravel-jev-moderation)** — 一个在保存时审核 Eloquent 模型内容的 Laravel 扩展包：它就一组风险内容类别向 Jev 提一个选择题，按各类别的概率决定内容放行、等待人工审核还是拦截，并以只追加的方式记录每次检查和复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · phoenix1331 · `PHP` · `choice` · 调用点 [`src/Drivers/JevDriver.php`](https://github.com/phoenix1331/laravel-jev-moderation/blob/HEAD/src/Drivers/JevDriver.php)，2026-12-07 模型阅读</sub>

- **[Jev Onco Statistical Hierarchy (JOSH)](https://github.com/SampleBias/Jev_Onco_Statistical_Hierarchy)** — 一个用于原发灶不明癌症研究的 Rust 工作台：根据分子、表达和临床证据，向 Jev 询问可能的原发部位（在 22 个类别及无法判定的结果中选择），并用是非题判断证据是否充分、是否冲突，然后对结果进行把关、排序和绘图。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · SampleBias · `Rs` · `choice` · `noul` · 调用点 [`crates/josh-jev/src/lib.rs`](https://github.com/SampleBias/Jev_Onco_Statistical_Hierarchy/blob/HEAD/crates/josh-jev/src/lib.rs)，2026-11-29 模型阅读</sub>

- **[Jev Persian Benchmark](https://github.com/armanjr/jev-persian-benchmark)** — 在 480 道自编通用波斯语题、560 道文学题和一个古典诗歌试点上，把 Jev 与开源决策模型对比的基准：以 choice、noul 和 score 提问，保存原始响应并在本地评分；Jev 在 choice 和 noul 准确率上领先。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · armanjr · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_benchmark/runner.py`](https://github.com/armanjr/jev-persian-benchmark/blob/HEAD/jev_benchmark/runner.py)，2026-11-11 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Playground](https://github.com/haibt163/jev)** — 一个演练场，把杂乱的真实输入交给 Jev，变成供应用代码使用的类型化判断：例如在支持路由中，Jev 选出意图和处理方、为紧急程度打分并判断是否需要人工，再由应用作决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · haibt163 · `TS` · `choice` · `score` · `noul` · 调用点 [`src/lib/jev/core/typesafe.server.ts`](https://github.com/haibt163/jev/blob/HEAD/src/lib/jev/core/typesafe.server.ts)，2027-01-02 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev plays Factorio](https://github.com/kgaspard/jev-factorio)** — 只看截图玩 Factorio，目标是做出 10 个红色科技包。每一步它把截图或特写发给 Jev，问资源或信息面板是否可见（noul）、在哪里（Box）、在哪个方向以及绕哪条路或从哪一侧下手（choice），再由代码按键。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kgaspard · `Py` · `noul` · `choice` · 调用点 [`jev_factorio/brain.py`](https://github.com/kgaspard/jev-factorio/blob/HEAD/jev_factorio/brain.py)，2026-11-16 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Playwright](https://github.com/arthurfiorette/jev-playwright)** — 一个 Playwright 报告器：在启动任何浏览器之前，询问 Jev 某次代码改动可能影响哪些现有端到端测试，并跳过明显无关的测试。默认会发送改动路径、补丁和测试代码；README 提醒它可能漏掉受影响的测试。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · arthurfiorette · `TS` · 调用点 [`src/config.ts`](https://github.com/arthurfiorette/jev-playwright/blob/HEAD/src/config.ts)，2026-10-24 模型阅读</sub>

- **[Jev Unpack](https://github.com/lucaminudel/jev-unpack-hook)** — 面向 Codex 和 Claude Code 的 Stop 钩子：把智能体每条较长的消息发给 Jev，用两个 choice 问其中有几个请求、几个要点；一条消息里捆了好几个时，钩子会拦下结束，让智能体带着上下文一次只提一个请求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · lucaminudel · `Py` · `choice` · 调用点 [`src/jev_unpack/interaction_protocol_review_with_jev.py`](https://github.com/lucaminudel/jev-unpack-hook/blob/HEAD/src/jev_unpack/interaction_protocol_review_with_jev.py)，2026-11-23 模型阅读</sub>

- **[Jev vs. LLMs on Am I the Asshole](https://github.com/dchristopoulos/jev-aita)** — 一个基准测试：让 Jev 和若干 LLM 评判 Reddit「Am I the Asshole?」帖子，按 Brier 分数将各配置与最终裁决以及评论者的分歧比例进行比较，并记录延迟和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · dchristopoulos · `Py` · `choice` · `score` · `noul` · 调用点 [`jevbench/client.py`](https://github.com/dchristopoulos/jev-aita/blob/HEAD/jevbench/client.py)，2026-12-29 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev vs. the right baselines](https://github.com/ickma2311/jev-baselines-eval)** — 两项预注册的独立研究：Jev 以 choice 在 CLINC150 和 Banking77 上分类客户意图，作为升级级联的关卡，与小型和前沿大模型以及有监督编码器对比；第二项研究检验在提示注入下，Jev 的置信度能否区分被劫持的决策和抵抗住的决策。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ickma2311 · `Py` · `choice` · `noul` · 调用点 [`code/common.py`](https://github.com/ickma2311/jev-baselines-eval/blob/HEAD/code/common.py)，2026-11-10 模型阅读</sub>

- **[Jev workshop exercises](https://github.com/jaimebuelta/jev-workshop)** — 为 2026 年 10 月 24 日一场 Jev 工作坊准备的练习：脚本让 Jev 用选择、打分和是非问题筛选恐怖电影、检查一张图片，并在一个简单智能体中核实电影。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · jaimebuelta · `Py` · `choice` · `score` · `noul` · 调用点 [`horror_movies/one/filter_movies_1984.py`](https://github.com/jaimebuelta/jev-workshop/blob/HEAD/horror_movies/one/filter_movies_1984.py)，2027-01-01 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev World Map](https://github.com/TheHazeEffect/jev-world-map)** — 输入一个是非陈述，例如"靠左行驶"，Cloudflare Worker 就在一次请求中为每个国家各提一个问题，让 Jev 根据该国数据判断这一陈述对 193 个联合国会员国是否成立；地图按回答为各国着色，并按置信度调整深浅。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · TheHazeEffect · `JS` · `noul` · 调用点 [`worker/jev.js`](https://github.com/TheHazeEffect/jev-world-map/blob/HEAD/worker/jev.js)，2026-12-22 模型阅读 · ⚠ `仅一次提交`</sub>

- **[Jev X Blocker](https://github.com/bit-cook/Jev-X-Blocker)** — 一个过滤 X 回复区噪音和骚扰的 Chrome 扩展：对每条回复，按你设定的每条规则（如垃圾信息、钓鱼引流或辱骂）向 Jev 提一个是非题，隐藏符合的内容，按语义而不是关键词判断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bit-cook · `JS` · `noul` · 调用点 [`src/shared/core.js`](https://github.com/bit-cook/Jev-X-Blocker/blob/HEAD/src/shared/core.js)，2026-12-08 模型阅读</sub>

- **[Jev X Sentiment Analysis](https://github.com/aikeluargalee-archive/jev-v8)** — 一个加密市场终端：针对你选的币种，汇总价格、成交量、RSI、资金费率、持仓量以及 50 到 1000 条推文，由 Jev 用选择题给出买入、卖出、持有或止盈的决定和数据质量评级，并以卡片显示入场、止损和目标价位。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aikeluargalee-archive · `Py` · `choice` · 调用点 [`app/services/typesafe_service.py`](https://github.com/aikeluargalee-archive/jev-v8/blob/HEAD/app/services/typesafe_service.py)，2026-12-23 模型阅读 · ⚠ `已归档`</sub>

- **[Jev × FHIR Decision Layer](https://github.com/budityw23/fhir_jev)** — 一个面向 FHIR R4 临床工作流的概念验证决策层：Jev 为 Patient 和 Observation 记录的质量打分、按类型路由 FHIR Bundle，并检测印度尼西亚的法定报告传染病，返回带概率的类型化决策；所有数据均为合成数据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · budityw23 · `Py` · `choice` · `score` · `noul` · 调用点 [`src/jev_fhir/jev_client/client.py`](https://github.com/budityw23/fhir_jev/blob/HEAD/src/jev_fhir/jev_client/client.py)，2026-12-30 模型阅读</sub>

- **[Jev × LexGLUE](https://github.com/chepyle/jev-test)** — 一个在全部七项 LexGLUE 法律任务上对 Jev 做零样本评测的可复现基准：冻结官方评测样例，经 OpenRouter 发送类型化决策，为每个请求设置检查点，并报告与 OpenAI 模型及开放决策模型相比的 micro 和 macro F1、用量和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · chepyle · `Py` · `choice` · `score` · `noul` · 调用点 [`src/jev_test/client.py`](https://github.com/chepyle/jev-test/blob/HEAD/src/jev_test/client.py)，2026-12-29 模型阅读</sub>

- **[jev-agent-skill](https://github.com/yuyang2230/jev-agent-skill)** — 给 AI 智能体的免费类型化判断：把分类／筛查／打分／校验卸载给 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · yuyang2230 · `Py` · 调用点 [`jev.py`](https://github.com/yuyang2230/jev-agent-skill/blob/HEAD/jev.py)，2026-09-22 阅读</sub>

- **[Jev-AutoYOLO](https://github.com/DreamBlooms/Jev-AutoYOLO)** — 一个把图片或视频变成已训练 YOLO 模型的网页应用：Jev 自动标注每张图片，询问每个类别是否出现、位置在哪（框选题）以及有几个，再由 SAM 掩码细化标注、人工修正，一键开始训练。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · DreamBlooms · `Py` · `noul` · `choice` · 调用点 [`backend/app/services/jev_service.py`](https://github.com/DreamBlooms/Jev-AutoYOLO/blob/HEAD/backend/app/services/jev_service.py)，2026-11-29 模型阅读</sub>

- **[jev-benchmark](https://github.com/themsquared/jev-benchmark)** — TypeSafe AI Jev 在智能体工具调用风险分类上的可复现基准：准确率、延迟，以及其置信度是否可信。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · themsquared · `Py` · 调用点 [`bench.py`](https://github.com/themsquared/jev-benchmark/blob/HEAD/bench.py)，2026-09-24 阅读</sub>

- **[jev-chess](https://github.com/hemanth/jev-chess)** — 用 Jev 做国际象棋的着法、局面评估、人格对手与棋局分类。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hemanth · `TS` · 调用点 [`src/typeSafeClient.ts`](https://github.com/hemanth/jev-chess/blob/HEAD/src/typeSafeClient.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-clean](https://github.com/Kunyanli230/jev-clean)** — 以决策为先的数据清洗系统，由 Jev 驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kunyanli230 · `Py` · 调用点 [`src/idac/typesafe_client.py`](https://github.com/Kunyanli230/jev-clean/blob/HEAD/src/idac/typesafe_client.py)，2026-09-24 阅读</sub>

- **[jev-codebook](https://github.com/gbesse/jev-codebook)** — 把定性编码手册应用到开放式问卷回答、评论或访谈片段：每个编码变成一个向 Jev 提出的是非题，附上你的定义和示例；输出每个编码的概率、不确定条目的复核队列、频次表以及与人工编码者的一致性。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gbesse · `Py` · `noul` · `choice` · 调用点 [`src/jev_codebook/client.py`](https://github.com/gbesse/jev-codebook/blob/HEAD/src/jev_codebook/client.py)，2026-12-15 模型阅读</sub>

- **[jev-document-classification](https://github.com/Charlyhno-eng/jev-document-classification)** — 对文本文档做快速且低成本的分类。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · charlyhno-eng · `TS` · 调用点 [`server/classification-cache.ts`](https://github.com/Charlyhno-eng/jev-document-classification/blob/HEAD/server/classification-cache.ts)，2026-09-22 阅读</sub>

- **[jev-dsl](https://github.com/inanna-malick/jev-dsl)** — 面向智能体的 Haskell DSL：类型化数据包、类型推断，答案与问题同构。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · inanna-malick · `Hs` · 调用点 [`scripts/curate-fixtures.py`](https://github.com/inanna-malick/jev-dsl/blob/HEAD/scripts/curate-fixtures.py)，2026-09-22 阅读</sub>

- **[jev-eval](https://github.com/4esv/jev-eval)** — 在你自己的标注分类数据上，把 Jev 与任意 OpenRouter 模型做基准对比：准确率与校准度。 <sub>(机翻)</sub>
  <sub>`基准测试` · 4esv · `Py` · 调用点 [`evaljev/runners.py`](https://github.com/4esv/jev-eval/blob/HEAD/evaljev/runners.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-eval](https://github.com/onlyoneaman/jev-eval)** — 在四个公开分类数据集上比较 TypeSafe 的 Jev 与两款 GPT 模型：案例、逐条答案、评分全部公开。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · onlyoneaman · `TS` · 调用点 [`jev_eval/backends.py`](https://github.com/onlyoneaman/jev-eval/blob/HEAD/jev_eval/backends.py)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-for-engineers](https://github.com/Foadsf/jev-for-engineers)** — 八个最小可运行示例：把 Jev 用在机械与电气工程场景。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · foadsf · `Py` · 调用点 [`jev.py`](https://github.com/Foadsf/jev-for-engineers/blob/HEAD/jev.py)，2026-09-22 阅读</sub>

- **[jev-guard](https://github.com/klauswg/jev-guard)** — 面向交易所充值与提现的实时风险分诊网关——Jev（TypeSafe System One）只负责分诊，裁决另有机制。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · klauswg · `Java` · 调用点 [`src/main/java/com/jevguard/eval/EvalRunner.java`](https://github.com/klauswg/jev-guard/blob/HEAD/src/main/java/com/jevguard/eval/EvalRunner.java)，2026-09-24 阅读</sub>

- **[jev-humanizer](https://github.com/snjrusmn/jev-humanizer)** — 一个给 Claude Code、Codex 等 AI 智能体用的去“AI 腔”技能：不让模型自己找套话，而是由审查脚本就每段文字向 Jev 提是非题，例如是否有官腔、陈词滥调或虚假强调，再由智能体改写 Jev 标出的部分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · snjrusmn · `Py` · `noul` · 调用点 [`jev_humanizer/audit.py`](https://github.com/snjrusmn/jev-humanizer/blob/HEAD/jev_humanizer/audit.py)，2026-12-12 模型阅读</sub>

- **[jev-imdb-benchmark](https://github.com/rahulbansalc6414/jev-imdb-benchmark)** — 让 Jev 处理 5,000 条 IMDB 影评，在一次调用中提三个问题：影评的情感倾向、是否含剧透以及写得好不好，并报告准确率、校准度、延迟和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · rahulbansalc6414 · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_analyzer.py`](https://github.com/rahulbansalc6414/jev-imdb-benchmark/blob/HEAD/jev_analyzer.py)，2026-12-20 模型阅读</sub>

- **[Jev-It](https://github.com/ElMehdiBen/Jev-It)** — 一个把对话变成已部署 Jev 分类器的工作室：AI 构建器起草可编辑的选择题、评分题和是非题，你可以用样例测试，再部署为不可变版本，通过一个分类接口发送到 TypeSafe API。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ElMehdiBen · `JS` · 调用点 [`server.js`](https://github.com/ElMehdiBen/Jev-It/blob/HEAD/server.js)，2026-12-07 模型阅读</sub>

- **[jev-labeler-action](https://github.com/yamadashy/jev-labeler-action)** — 零配置的 AI 议题打标签工具，基于 TypeSafe 的 Jev。不生成文本，非官方。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · yamadashy · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/yamadashy/jev-labeler-action/blob/HEAD/src/jev/client.ts)，2026-09-24 阅读</sub>

- **[jev-labels (CompozyOS extension)](https://github.com/compozy/compozy-ext-jev-labels)** — 一个 CompozyOS 扩展：每轮智能体回合后，Jev 阅读每个根会话并设置五组标签，例如工作类型、所属业务和状态；人工修改过的标签会被保留。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · compozy · `Go` · `choice` · `noul` · 调用点 [`jev.go`](https://github.com/compozy/compozy-ext-jev-labels/blob/HEAD/jev.go)，2027-01-02 模型阅读</sub>

- **[jev-linkedin-slop-filter](https://github.com/Arpit-Khandelwal/jev-linkedin-slop-filter)** — 给 LinkedIn 上的流量诱饵贴上 BAIT、CORP 或 BRAG 的标签，由 Jev（TypeSafe System One）实时判定。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · arpit-khandelwal · `JS` · 调用点 [`server/jev.js`](https://github.com/Arpit-Khandelwal/jev-linkedin-slop-filter/blob/HEAD/server/jev.js)，2026-09-24 阅读</sub>

- **[jev-logtriage](https://github.com/jyatesdotdev/jev-logtriage)** — 由 Jev 判断一批日志是否值得处理：类型化问题、置信闸门，不执行任何动作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jyatesdotdev · `Py` · 调用点 [`logtriage/cli.py`](https://github.com/jyatesdotdev/jev-logtriage/blob/HEAD/logtriage/cli.py)，2026-09-22 阅读</sub>

- **[jev-mail](https://github.com/muhammedilyasy/jev-mail)** — 用 TypeSafe Jev 模型为 Gmail 做分诊的 Chrome 扩展：为每封邮件给出类别、优先级、垃圾邮件概率和需回复概率。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · muhammedilyasy · `JS` · 调用点 [`src/common/jev.js`](https://github.com/muhammedilyasy/jev-mail/blob/HEAD/src/common/jev.js)，2026-09-24 阅读</sub>

- **[jev-mcp](https://github.com/codaaiteam/jev-mcp)** — 为 Claude Code、Codex、Cursor 和 Pi 智能体提供 Jev 工具的 MCP 服务器：分类（choice）、按智能体定义的刻度打分、判断是或否（noul），并在执行 shell 命令或编辑文件之前把关，给出风险分数、是否触及生产或数据的 noul，以及允许、确认或阻止的 choice。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · codaaiteam · `JS` · `choice` · `score` · `noul` · 调用点 [`src/index.js`](https://github.com/codaaiteam/jev-mcp/blob/HEAD/src/index.js)，2026-11-20 模型阅读</sub>

- **[jev-mcp-server](https://github.com/wangkuangkuang/jev-mcp-server)** — Jev 的 MCP server：提供官方三种问题类型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · wangkuangkuang · `Py` · 调用点 [`src/jev_mcp_server/config.py`](https://github.com/wangkuangkuang/jev-mcp-server/blob/HEAD/src/jev_mcp_server/config.py)，2026-09-22 阅读</sub>

- **[jev-mode](https://github.com/ddfeyes/jev-mode)** — 编程智能体总在不难的决策上烧上下文 —— 分拣 400 条工单之类的活儿不该这么贵。 <sub>(机翻)</sub>
  <sub>`开源项目` · ddfeyes · `Py` · 调用点 [`src/jev_mode/client.py`](https://github.com/ddfeyes/jev-mode/blob/HEAD/src/jev_mode/client.py)，2026-09-22 阅读</sub>

- **[jev-oncall](https://github.com/mingleiw/jev-oncall)** — 值班工具：Jev 分诊每条生产告警（用 noul 判断是否需要处理，给出严重度 score，用 choice 选团队和重复项）；在根因分析基准里，由 Jev 选择下一项诊断检查和证据支持的假设，由代码控制预算。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mingleiw · `Py` · `noul` · `score` · `choice` · 调用点 [`triage.py`](https://github.com/mingleiw/jev-oncall/blob/HEAD/triage.py)，2026-11-10 模型阅读</sub>

- **[jev-organize](https://github.com/nexibeo/jev-organize)** — 把一堆公司文件扔进去，就能按部门、类型、敏感度、日期、交易方等分类整理好。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · nexibeo · `JS` · 调用点 [`skills/jev-organize/scripts/src/jev.mjs`](https://github.com/nexibeo/jev-organize/blob/HEAD/skills/jev-organize/scripts/src/jev.mjs)，2026-09-24 阅读</sub>

- **[jev-playwright-mcp](https://github.com/krw82/jev-playwright-mcp)** — Jev 增强的 Playwright MCP 代理：页面状态分拣与提示注入防护。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · krw82 · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/krw82/jev-playwright-mcp/blob/HEAD/src/jev/client.ts)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-pr-labeler](https://github.com/1jehuang/jev-pr-labeler)** — 用 Jev 的类型化决策给 GitHub PR 打语义标签，依据概念范围而不是改动行数。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 1jehuang · `Py` · 调用点 [`jev_labeler/classifier.py`](https://github.com/1jehuang/jev-pr-labeler/blob/HEAD/jev_labeler/classifier.py)，2026-09-24 阅读</sub>

- **[jev-research-pipeline](https://github.com/shimo4228/jev-research-pipeline)** — 针对长期问题的每日研究监控：确定性的 Python 掌控流程，TypeSafe Jev 按问题筛选信息源，Qwen 撰写笔记（试点）。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · shimo4228 · `Py` · 调用点 [`src/jev_research_pipeline/jev/core.py`](https://github.com/shimo4228/jev-research-pipeline/blob/HEAD/src/jev_research_pipeline/jev/core.py)，2026-09-24 阅读</sub>

- **[jev-review-action](https://github.com/fatwang2/jev-review-action)** — 可配置的 GitHub 提交审查与 PR 分类，不使用任何文本生成模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fatwang2 · `JS` · 调用点 [`src/jev.mjs`](https://github.com/fatwang2/jev-review-action/blob/HEAD/src/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-secret-detection](https://github.com/teyhouse/jev-secret-detection)** — 衡量 Jev 在文件片段中识别真实密钥凭据的能力。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · teyhouse · `Py` · 调用点 [`main.py`](https://github.com/teyhouse/jev-secret-detection/blob/HEAD/main.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Jev-Sinhala capability probe](https://github.com/azri-muhsin/jev-sinhala-review)** — 对 Jev 在六个僧伽罗语及僧伽罗语—英语混合语料基准上的零样本评测，共约 10,400 个样本，衡量准确率、同一问题用 choice、noul、score 三种问法时的一致性、校准程度以及对书写系统的敏感度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · azri-muhsin · `Py` · `choice` · `noul` · `score` · 调用点 [`src/client.py`](https://github.com/azri-muhsin/jev-sinhala-review/blob/HEAD/src/client.py)，2026-12-14 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-slop-guard](https://github.com/davertor/jev-slop-guard)** — Jev Slop Guard：一个 Chrome 扩展，在你浏览 X 和 LinkedIn 时为 AI 生成的垃圾内容打分并盖章。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · davertor · `JS` · 调用点 [`lib/jev.ts`](https://github.com/davertor/jev-slop-guard/blob/HEAD/lib/jev.ts)，2026-09-24 阅读</sub>

- **[jev-table-import-mapper](https://github.com/DuvInc/jev-table-import-mapper)** — 把用户上传的 CSV 列映射到你自己的字段：Jev 用是非题判断哪一列对应哪个字段，库据此填好映射界面，并给出每个匹配的把握程度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · DuvInc · `JS` · `noul` · 调用点 [`lib/jev.mjs`](https://github.com/DuvInc/jev-table-import-mapper/blob/HEAD/lib/jev.mjs)，2026-12-20 模型阅读</sub>

- **[jev-testing](https://github.com/mdmintz/jev-testing)** — 用 SeleniumBase 测试 Jev 识别验证码的能力：根据精简后的页面 HTML，Jev 回答是否存在验证码（noul）、以 0-100 表示的把握程度（score），以及验证码类型，例如 Turnstile、reCAPTCHA 或 hCaptcha（choice）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mdmintz · `Py` · `noul` · `score` · `choice` · 调用点 [`seleniumbase_jev.py`](https://github.com/mdmintz/jev-testing/blob/HEAD/seleniumbase_jev.py)，2026-11-18 模型阅读</sub>

- **[jev-tools](https://github.com/CMaintz/jev-tools)** — 三个共用同一客户端的 Jev 工具组成的单体仓库：一个在智能体调用工具前审查（允许、拦截或挂起）的守卫，一个给 issue 打标签、定优先级、分派和去重的 GitHub Action，以及一个给 JSONL 或 CSV 行追加类型化列的 CLI。Jev 不确定的回答交给人或大模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · CMaintz · `TS` · 调用点 [`packages/triage/src/triage.ts`](https://github.com/CMaintz/jev-tools/blob/HEAD/packages/triage/src/triage.ts)，2026-12-31 模型阅读</sub>

- **[jev-trace-classifier](https://github.com/sypherin/jev-trace-classifier)** — 把 Jev 的 noul 原语应用到一个共谋语料库上。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · sypherin · `Py` · 调用点 [`jev_client.py`](https://github.com/sypherin/jev-trace-classifier/blob/HEAD/jev_client.py)，2026-09-22 阅读</sub>

- **[jev-triage](https://github.com/cephalization/jev-triage)** — 拉取并同步大型仓库以做 issue 分拣。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cephalization · `TS` · 调用点 [`apps/api/src/worker/typesafe.ts`](https://github.com/cephalization/jev-triage/blob/HEAD/apps/api/src/worker/typesafe.ts)，2026-09-22 阅读</sub>

- **[jev-triage (danfry1)](https://github.com/danfry1/jev-triage)** — 一个 GitHub Action，用一次 Jev 请求为每个新 issue 分诊：对仓库已有的每个标签各提一个是非题，从近期未关闭的 issue 中选出它可能重复的那个，并判断是否为垃圾内容；只在超过你设定的置信度时才执行，垃圾 issue 可自动关闭。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · danfry1 · `TS` · `noul` · `choice` · 调用点 [`src/main.ts`](https://github.com/danfry1/jev-triage/blob/HEAD/src/main.ts)，2026-12-16 模型阅读</sub>

- **[jev-vs-cosine](https://github.com/Madheshvivekanandan/jev-vs-cosine)** — 一个可复现的基准测试：询问 Jev 每条消息属于 Banking77 中的哪个意图，并与普通嵌入余弦相似度、交叉编码器重排器以及小型逻辑回归分类器比较，分有无标注样例两种情况，另含刁钻问题和印式英语探针。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · Madheshvivekanandan · `Py` · `choice` · 调用点 [`app/clients/typesafe_jev_decider.py`](https://github.com/Madheshvivekanandan/jev-vs-cosine/blob/HEAD/app/clients/typesafe_jev_decider.py)，2026-12-28 模型阅读</sub>

- **[jev-vs-pii](https://github.com/alanviollier/jev-vs-pii)** — 测量 Jev 找出需要遮蔽的个人信息的能力，与 Presidio、GLiNER、正则以及当下的 LLM 对比，数据是法院判决和合成文本。Jev 用 noul 和 choice 问题判断段落里哪些词能识别出某人、属于哪类信息。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · alanviollier · `Py` · `noul` · `choice` · 调用点 [`jev_vs_pii/clients/decisions.py`](https://github.com/alanviollier/jev-vs-pii/blob/HEAD/jev_vs_pii/clients/decisions.py)，2026-11-17 模型阅读</sub>

- **[jev-wingman](https://github.com/1104480426-hash/jev-wingman)** — 基于 Jev 的聊天决策辅助，不挑 App（QQ／微信／飞书皆可），端上返回类型化判断。 <sub>(机翻)</sub>
  <sub>`开源项目` · 1104480426-hash · `Java` · 调用点 [`app/src/ai/jev/assist/Prefs.java`](https://github.com/1104480426-hash/jev-wingman/blob/HEAD/app/src/ai/jev/assist/Prefs.java)，2026-09-22 阅读</sub>

- **[jev-yt-time-saver](https://github.com/jaibhasin/jev-yt-time-saver)** — Chrome 扩展：用 Jev 遮住让人分心的 YouTube 视频，想看随时可展开。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · jaibhasin · `JS` · 调用点 [`background/background.js`](https://github.com/jaibhasin/jev-yt-time-saver/blob/HEAD/background/background.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jevalyzer](https://github.com/killerz3/jevalyzer)** — 给你磁盘上已有的编码智能体会话打分（Claude Code、Codex CLI、opencode、Gemini CLI、Antigravity）。每轮对话连同 7 个或 21 个问题（score、choice 和是非题）发给 Jev，答案汇总成报告，列出出错之处和你实际更偏好的模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · killerz3 · `TS` · `choice` · `score` · `noul` · 调用点 [`src/core/evaluate.ts`](https://github.com/killerz3/jevalyzer/blob/HEAD/src/core/evaluate.ts)，2026-11-17 模型阅读</sub>

- **[Jevatar](https://github.com/AppChainAI/Jevatar)** — 一个只用面部表情回复的 AI 伙伴：Jev（TypeSafe System One）判断你的消息，并挑选一个表情。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · appchainai · `TS` · 调用点 [`server.ts`](https://github.com/AppChainAI/Jevatar/blob/HEAD/server.ts)，2026-09-24 阅读</sub>

- **[jevban](https://github.com/FMXExpress/JevBan)** — 一个类似 fail2ban 的 Web 服务器守护进程：跟踪访问日志，标出试探漏洞的客户端，一次批量询问决策模型每个客户端是否真在攻击、在做什么，并在防火墙里封禁攻击者；模型出错时退回到特征规则。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · FMXExpress · `Pas` · `noul` · `choice` · 调用点 [`Ban.Jev.pas`](https://github.com/FMXExpress/JevBan/blob/HEAD/Ban.Jev.pas)，2026-11-30 模型阅读</sub>

- **[jevbench](https://github.com/GautamTalksDev/jevbench)** — 对 TypeSafe Jev 在人类意见分歧下的校准进行预注册、经偏差校正的测试（ChaosNLI，每条 100 个人工标注） <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · Gautam Khosla · `Py` · `choice` · `noul` · 调用点 [`jevbench/clients/jev.py`](https://github.com/GautamTalksDev/jevbench/blob/HEAD/jevbench/clients/jev.py) · 作者结论：好坏参半（作者自述，未经本仓库复现） · ⚠ `疑似 AI 生成` `作者自荐`</sub>

- **[jevchik](https://github.com/smixs/jevchik)** — Telegram 群机器人，针对每条消息询问 Jev：0 到 4 的有用度评分（score）计入成员的 karma；四个垃圾信息 noul 和一个资料推广 noul 用来筛查新成员；粗鲁与否的 noul、语气 choice，以及是否回答、提问、致谢、刷屏的 noul 决定它的回复和管理动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · smixs · `TS` · `noul` · `score` · `choice` · 调用点 [`src/adapters/jev.ts`](https://github.com/smixs/jevchik/blob/HEAD/src/adapters/jev.ts)，2026-11-14 模型阅读</sub>

- **[Jevest](https://github.com/t7ncke/Jevest)** — 用于审查 pull request 的 GitHub Action：claude -p 智能体找问题，验证器尝试反驳；Jev 负责分拣 pull request，决定每条发现是直接发布还是改成向作者提问，并挑选标签。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · t7ncke · `TS` · `choice` · `noul` · `score` · 调用点 [`src/adapters/typesafe-decision-adapter.ts`](https://github.com/t7ncke/Jevest/blob/HEAD/src/adapters/typesafe-decision-adapter.ts)，2026-11-14 模型阅读 · ⚠ `需第三方密钥` `厂商自报数据`</sub>

- **[JevEye](https://github.com/Adityakhalkar/JevEye)** — 向 Jev 询问一张图片：CNN 报告它看到了什么（带校准置信度或选择弃权），再由 Jev 判断这意味着什么。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · adityakhalkar · `TS` · 调用点 [`src/lib/jev.ts`](https://github.com/Adityakhalkar/JevEye/blob/HEAD/src/lib/jev.ts)，2026-09-24 阅读</sub>

- **[jevgate](https://github.com/gordonbrander/jevgate)** — 用于 shell 管道的命令行关卡：它从标准输入读取文本，就文本问 Jev 一个 noul，比如它是否在报告故障；P(yes) 超过阈值时，文本像 grep 匹配一样原样输出，或者运行 -- 之后的命令，否则什么也不输出。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gordonbrander · `Rs` · `noul` · 调用点 [`src/provider.rs`](https://github.com/gordonbrander/jevgate/blob/HEAD/src/provider.rs)，2026-11-08 模型阅读</sub>

- **[jevkit](https://github.com/walidboulanouar/jev-agent-kit)** — 一组命令行和 MCP 工具，为代理提供来自 Jev 的快速类型化决策：guard 对某个操作给出第二意见（允许、询问或拒绝），rank 按标准为条目排序，triage、grep 和 compact 挑选行或条目，均以是非题、选择题或评分题实现。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · walidboulanouar · `JS` · `noul` · `choice` · `score` · 调用点 [`src/client.js`](https://github.com/walidboulanouar/jev-agent-kit/blob/HEAD/src/client.js)，2026-12-06 模型阅读</sub>

- **[jevkit](https://github.com/bragamat/jevkit)** — 把 Jev 放进编码智能体工具箱的命令行工具：find 按问题给文件各行排序，check 检验源码是否支持某个说法，triage 对大量条目提相同问题，decide、yesno 和 score 则根据风险返回裁决（执行、确认或换个问法）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bragamat · `Go` · `choice` · `noul` · `score` · 调用点 [`internal/typesafe/client.go`](https://github.com/bragamat/jevkit/blob/HEAD/internal/typesafe/client.go)，2026-11-18 模型阅读 · ⚠ `实测后未采用`</sub>

- **[Jevmail](https://github.com/hwong103/jevmail)** — 部署在 Cloudflare Workers 上的私人 Gmail 分拣：Workers AI 上的 Jev 为每封邮件选出类别和发件人类型，用 noul 回答是否需要回复或处理，并为紧急程度和重要程度打分，再归入相应分组；不确定的答案进入 Review，人工更正会一直保留。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hwong103 · `TS` · `choice` · `noul` · `score` · 调用点 [`src/server/classification/jev.ts`](https://github.com/hwong103/jevmail/blob/HEAD/src/server/classification/jev.ts)，2026-12-10 模型阅读</sub>

- **[jevmem](https://github.com/illescasDaniel/jev-mem)** — AI 智能体的长期记忆（基于一个 SQLite 文件的 MCP 服务器、命令行、库和钩子），从不调用 LLM：由 Jev 判断一条笔记是否安全、属于哪类、是否与旧笔记矛盾、哪些笔记与问题相关，以及是否已经够用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · illescasDaniel · `Py` · `noul` · `choice` · `score` · 调用点 [`src/jevmem/decider.py`](https://github.com/illescasDaniel/jev-mem/blob/HEAD/src/jevmem/decider.py)，2026-11-15 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevmod](https://github.com/ohernandezdev/jevmod)** — 面向社区和应用的内容审核，由 Jev（TypeSafe）驱动：按类别给出概率，阈值由你掌控。支持 Discord。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ohernandezdev · `Py` · 调用点 [`jevmod/judge.py`](https://github.com/ohernandezdev/jevmod/blob/HEAD/jevmod/judge.py)，2026-09-24 阅读</sub>

- **[jevopt](https://github.com/Ramneet-Singh/jevopt)** — 用 Jev 做智能的编译器优化决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ramneet-singh · `Py` · 调用点 [`src/jevopt/cli.py`](https://github.com/Ramneet-Singh/jevopt/blob/HEAD/src/jevopt/cli.py)，2026-09-22 阅读</sub>

- **[jevskill](https://github.com/lazniak/jevskill)** — 供 Claude Code、Codex 等 20 多种智能体使用的技能，把大段工具输出交给 Jev 而不是主模型：先把日志切成块，问 Jev 哪些块要紧，只把少数相关的行传下去。它的脚本也能在命令行里提任意 noul、choice 或 score 问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · lazniak · `Py` · `noul` · `choice` · `score` · 调用点 [`skills/jev/scripts/jev_query.py`](https://github.com/lazniak/jevskill/blob/HEAD/skills/jev/scripts/jev_query.py)，2026-11-15 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevslop](https://github.com/TKY-27/JevSlop)** — 用 Jev 判定 note 文章是否为 AI 水文的站点。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tky-27 · `TS` · 调用点 [`lib/jev.ts`](https://github.com/TKY-27/JevSlop/blob/HEAD/lib/jev.ts)，2026-09-22 阅读</sub>

- **[JEVsnap](https://github.com/brainstormity/jevsnap)** — 适用于 macOS、Linux 和 Windows 的截图热键：图片进入剪贴板前先涂黑密钥和个人信息；本地规则之后，Jev 用 noul 判断哪些 OCR 文本行和单词要隐藏，可选的视觉检查再用 box 问题找出剩下的部分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · brainstormity · `TS` · `noul` · `choice` · 调用点 [`desktop/src/core/jevClient.ts`](https://github.com/brainstormity/jevsnap/blob/HEAD/desktop/src/core/jevClient.ts)，2026-11-10 模型阅读 · ⚠ `仅一次提交`</sub>

- **[Jevsome Projects](https://github.com/ozers/jevsome-projects)** — 收录确实调用 Jev 的开源项目的目录，每一条都链接到调用代码；它的流水线可以对每个仓库发一次请求，问 Jev 用 choice 选出所属分区、用 noul 判断是否真实项目（低于 0.5 就不收录），并用 score 评估项目的分量。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ozers · `JS` · `choice` · `noul` · `score` · 调用点 [`pipeline/lib/jev.mjs`](https://github.com/ozers/jevsome-projects/blob/HEAD/pipeline/lib/jev.mjs)，2026-11-26 模型阅读</sub>

- **[Jevsus](https://github.com/2nd1st/Jevsus)** — 一个探测 Jev 在被迫判断真假时如何作答的项目：同一句话（例如称某人为独裁者）套用到许多对象上，以两种选项顺序和多种语言提问，并把每个概率都发布在一张表里。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · 2nd1st · `Py` · `choice` · 调用点 [`run.py`](https://github.com/2nd1st/Jevsus/blob/HEAD/run.py)，2026-12-13 模型阅读</sub>

- **[JevT++](https://github.com/wiatrM/jevtpp)** — 一个 C++20 库，通过编译期模式把运行时的文本、JSON 或对象转换为枚举、布尔值和分数，提供完整概率分布并支持显式弃权。可在进程内运行本地 Laya 模型（ONNX Runtime 或 ggml），也可通过可选的远程后端调用 Jev；附带延迟指标和马里奥游戏演示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · wiatrm · `C++` · 调用点 [`include/jevt/remote.hpp`](https://github.com/wiatrM/jevtpp/blob/HEAD/include/jevt/remote.hpp)，2026-10-24 模型阅读</sub>

- **[jevtest](https://github.com/joshhu/jevtest)** — 情绪测谎器：嘴上说「好」，心里真的好吗？用 Jev 实时判断并与普通 LLM 对照。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · joshhu · `TS` · 调用点 [`main.py`](https://github.com/joshhu/jevtest/blob/HEAD/main.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jevticktrouter](https://github.com/GhrezaKh74/JevTicktRouter)** — 用 .NET 10 与 React 19 做的快速结构化工单分拣。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ghrezakh74 · `C#` · 调用点 [`backend/JevTicketRouter.Application/Jev/Contracts/JevSystemOneRequest.cs`](https://github.com/GhrezaKh74/JevTicktRouter/blob/HEAD/backend/JevTicketRouter.Application/Jev/Contracts/JevSystemOneRequest.cs)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[JevTools](https://github.com/RileyCarney/JevTools)** — Jev 的本地仪表盘和命令行演示：用六个问题（score、noul 和一个 choice）并行评估一条商品评论并汇总成综合分，对话题分类（choice），还能运行自定义决定；每个请求和答案都记录到本地 SQLite 文件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · RileyCarney · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_demo.py`](https://github.com/RileyCarney/JevTools/blob/HEAD/jev_demo.py)，2026-11-13 模型阅读</sub>

- **[jevtriage](https://github.com/sathariels/jevtriage)** — GitHub Action 与 CLI：用 TypeSafe Jev 为 PR 分诊（可以合并 / 需要审查 / 有风险），并带置信度关卡。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sathariels · `Py` · 调用点 [`src/jevtriage/client.py`](https://github.com/sathariels/jevtriage/blob/HEAD/src/jevtriage/client.py)，2026-09-24 阅读</sub>

- **[JevX](https://github.com/vij-sameerb5/JevX)** — CLI 加 MCP 服务器：在代码库里找出其实是判断题的硬编码规则，并对每个候选问 Jev：用 noul 判断它是否需要判断力、结果是否有限、是否仍应保留为精确代码，再用 choice 选出原语和类别；把匹配度高的改写掉，旧规则保留作后备。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · vij-sameerb5 · `TS` · `noul` · `choice` · 调用点 [`packages/typesafe/src/decision.ts`](https://github.com/vij-sameerb5/JevX/blob/HEAD/packages/typesafe/src/decision.ts)，2026-11-10 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[jlink](https://github.com/keltokhy/jlink)** — 给经济学家用的记录链接：用自然语言写匹配规则，对每一对记录得到一个概率，可审计、可引用。支持 Python、CLI、Stata 和 R。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · keltokhy · `Py` · 调用点 [`bench/local_models.py`](https://github.com/keltokhy/jlink/blob/HEAD/bench/local_models.py)，2026-09-24 阅读</sub>

- **[judge_rails](https://github.com/just-the-v/judge_rails)** — 一个 Ruby gem，把判断模型对文本的回答变成普通的 ActiveRecord 属性：你在模型上声明类型化问题，它去问 Jev，并把概率存成一列，可建索引、排序、分页，并会自动保持更新。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · just-the-v · `Rb` · 调用点 [`lib/judge/configuration.rb`](https://github.com/just-the-v/judge_rails/blob/HEAD/lib/judge/configuration.rb)，2026-12-14 模型阅读</sub>

- **[judgekit](https://github.com/lexingtonhibiki/judgekit)** — Python 库和命令行工具：用一个 YAML 任务（classify、route、score 或 verify）先跑免费的本地关键词规则，再交给模型。它的 TypeSafe 提供方对每条输入只问 Jev 一个问题：在任务标签里做 choice、按刻度给 score，或者为 verify 问一个 noul。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lexingtonhibiki · `Py` · `choice` · `score` · `noul` · 调用点 [`judgekit/providers/typesafe.py`](https://github.com/lexingtonhibiki/judgekit/blob/HEAD/judgekit/providers/typesafe.py)，2026-11-15 模型阅读</sub>

- **[kblam](https://github.com/hungryboygeorge/kblam)** — 并非 Jev：一个扁平文件知识库，防止大模型智能体存入与已有发现重复或相互覆盖的发现。每条新发现都以 Jev 的请求格式与最相似的几条比较（一个关系 choice 和一个修订 noul），默认发给 OpenRouter 上 Liquid 的决策模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · hungryboygeorge · `Py` · `choice` · `noul` · 引用文件 [`src/kblam/decider.py`](https://github.com/hungryboygeorge/kblam/blob/HEAD/src/kblam/decider.py)，2026-12-31 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[lark-mbti-jev](https://github.com/akiiwa-games/lark-mbti-jev)** — 一个用于飞书 / Lark 群聊的 Windows 悬浮层工具：用 lark-cli 同步聊天记录，按发言人分别问 Jev 每个 MBTI 维度（E/I、S/N、T/F、J/P）的 choice 以及 16 型中的一个，均带 unknown 选项；只有概率超过阈值时，名字旁才显示标签。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · akiiwa-games · `Py` · `choice` · 调用点 [`feishu_mbti/classifier.py`](https://github.com/akiiwa-games/lark-mbti-jev/blob/HEAD/feishu_mbti/classifier.py)，2026-11-24 模型阅读</sub>

- **[Laya vs Jev on Open Food Facts](https://github.com/godatadriven/laya-vs-jev-on-open-food-facts-dataset)** — 一项基准测试：就 90,000 个 Open Food Facts 产品向 Jev 和开源决策模型 Laya 提三个问题（食品类别、是否超加工、Nutri-Score），以数据集自带标签评分，并比较校准、吞吐量和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · godatadriven · `Py` · `choice` · `noul` · `score` · 调用点 [`harness/client.py`](https://github.com/godatadriven/laya-vs-jev-on-open-food-facts-dataset/blob/HEAD/harness/client.py)，2026-12-15 模型阅读 · ⚠ `无许可证`</sub>

- **[legends-jev](https://github.com/avalonreset/legends-jev)** — 为操作者挑选下一步应用、浏览器、文档或本地 SEO 审查操作的决策顾问：Jev 从候选操作中选一个（或选 unknown），用一个 noul 标出证据不足，用一个 score 评估支持程度。提供截图或照片时，还会核对文字、定位目标并核验店面招牌。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · avalonreset · `Py` · `choice` · `noul` · `score` · 调用点 [`legends_jev/core.py`](https://github.com/avalonreset/legends-jev/blob/HEAD/legends_jev/core.py)，2026-11-19 模型阅读</sub>

- **[Liuyao · 六爻](https://github.com/masonweb3/liuyao)** — 一个六爻占卜网站，Jev 只读用户的问题：用 choice 把问题归入某个主题，由此确定用神；再用 noul 筛掉自伤、紧急情况和赌博，并判断问题是否诚心；排盘和吉凶都由确定性规则得出。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · masonweb3 · `TS` · `choice` · `noul` · 调用点 [`src/pages/api/judge.ts`](https://github.com/masonweb3/liuyao/blob/HEAD/src/pages/api/judge.ts)，2026-11-25 模型阅读</sub>

- **[Mailhub](https://github.com/IshanVats-6/mailhub)** — 一个会生成公司专属标签的 Gmail 分拣工具：Jev 根据公司描述为每封邮件选出最合适的现有标签，并判断它是否在等用户处理，Claude 只处理需要真正判断的邮件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · IshanVats-6 · `Py` · `choice` · `noul` · 调用点 [`mailhub/classifier.py`](https://github.com/IshanVats-6/mailhub/blob/HEAD/mailhub/classifier.py)，2027-01-02 模型阅读</sub>

- **[Mastering TypeSafe Jev (companion code)](https://github.com/udooz/mastering-jev-and-kev-book)** — 一本书的配套代码，讲如何把软件中的小判断交给 Jev：每章都附可运行的 Python 代码和小项目，在同一个向 Jev 提类型化问题的共享决策客户端上，搭建两个综合项目，其中包括一个分诊系统。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · udooz · `Py` · `noul` · `choice` · `score` · 调用点 [`capstone-project/src/triage/jev_client.py`](https://github.com/udooz/mastering-jev-and-kev-book/blob/HEAD/capstone-project/src/triage/jev_client.py)，2026-12-16 模型阅读</sub>

- **[mbc2 (AI video censor and auto-cutter)](https://github.com/Khalil-Alturk/mbc2)** — 一款自托管的 Rust 桌面应用，让本地视频适合全家观看：Jev 按照裸露、接吻等通俗英文标准对抽样帧回答是非问题，再由 FFmpeg 在镜头边界剪掉被标记的镜头。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Khalil-Alturk · `Rs` · `noul` · 调用点 [`src/provider.rs`](https://github.com/Khalil-Alturk/mbc2/blob/HEAD/src/provider.rs)，2027-01-01 模型阅读</sub>

- **[Mechanical Jev](https://github.com/Lasimeri/Mechanical-Jev)** — 面向 System One 问题的 Rust 客户端、命令行和终端界面。除单次查询外，gate 按每个回答决定执行、送审或上报，label 和 rank 对大量输入批量提问，还有一个 Claude Code 钩子会在它判断为危险的 shell 命令执行前先问你。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Lasimeri · `Rs` · `noul` · `choice` · `score` · 调用点 [`src/client.rs`](https://github.com/Lasimeri/Mechanical-Jev/blob/HEAD/src/client.rs)，2026-11-17 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[MedDecide](https://github.com/abhinand5/MedDecide)** — 不是 Jev：Osler-9B 和 Osler-4B 是开放的医学决策模型，对关于临床状态的 noul、choice 和 score 问题返回校准后的概率，通过 system_one 方法以 Jev 的请求结构提问；另附 MedDecide-Bench，一个 14 个模型参与的基准，作者的 Osler-9B 位列第一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · abhinand5 · `Py` · `noul` · `choice` · `score` · 引用文件 [`scripts/bench/eval_public_bench.py`](https://github.com/abhinand5/MedDecide/blob/HEAD/scripts/bench/eval_public_bench.py)，2026-12-24 模型阅读 · ⚠ `并非 Jev 本身` `无许可证` `厂商自报数据`</sub>

- **[Medplum Provider + Jev](https://github.com/vintasoftware/medplum-provider-jev)** — Medplum Provider App 里的引导式演示：一次随访结束时，Medplum Bot 问 Jev 病历里每种药物的剂量是否与外院出院小结一致（choice）、哪一句写了剂量（choice），以及病历是否提到住院（noul）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · vintasoftware · `TS` · `choice` · `noul` · 调用点 [`provider/bots/consistency.ts`](https://github.com/vintasoftware/medplum-provider-jev/blob/HEAD/provider/bots/consistency.ts)，2026-11-15 模型阅读 · ⚠ `无许可证` `厂商自报数据`</sub>

- **[Memworthy](https://github.com/AfnanHussain10/Memworthy)** — 一个决定智能体该记住什么的 Python 库：对每条候选记忆，它向决策模型提类型化问题，例如这是长期事实还是一时状态、是谁的事实、是否更正了旧记忆、是否含有密钥，再由策略把答案变成保存、更新或忽略。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · AfnanHussain10 · `Py` · `noul` · `choice` · `score` · 调用点 [`src/memworthy/judges/jev.py`](https://github.com/AfnanHussain10/Memworthy/blob/HEAD/src/memworthy/judges/jev.py)，2026-12-13 模型阅读</sub>

- **[metis](https://github.com/Ayush0054/metis)** — Metis：由 Jev 驱动的 GitHub issue 自动分拣，可复用的 GitHub Action。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ayush0054 · `Py` · 调用点 [`src/metis_workflow/integrations/jev.py`](https://github.com/Ayush0054/metis/blob/HEAD/src/metis_workflow/integrations/jev.py)，2026-11-05 模型阅读</sub>

- **[Mood Pixels](https://github.com/mahshid/mood-pixels)** — 一个小型心情记录应用：你可以自己从五种心情中选一种，或让 Jev 根据你的记录用选择题推荐一种，并判断是否显示自我关怀提示，保存前由你确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mahshid · `TS` · `choice` · `noul` · 调用点 [`src/app/api/jev/route.ts`](https://github.com/mahshid/mood-pixels/blob/HEAD/src/app/api/jev/route.ts)，2026-12-21 模型阅读</sub>

- **[Multi-Decision (KiraAI plugin)](https://github.com/2skr1996-cloud/kira-ai-plugin-multi-decision)** — 一个 KiraAI 聊天插件，决定机器人在群聊里何时开口、每次带多少历史记录。它的 JEV 步骤让决策模型判断此刻是否回复：通过宿主发一道「回复 / 不回复」选择题，或向 System One 端点发一道是非题；之后由聊天模型写回复。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · 2skr1996-cloud · `Py` · `choice` · `noul` · 调用点 [`state/jev_phase.py`](https://github.com/2skr1996-cloud/kira-ai-plugin-multi-decision/blob/HEAD/state/jev_phase.py)，2026-11-30 模型阅读</sub>

- **[mysql-ailike](https://github.com/maayanlevy/mysql-ailike)** — MySQL 的自然语言行过滤，由 TypeSafe Jev 驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · maayanlevy · `C++` · 调用点 [`src/typesafe.h`](https://github.com/maayanlevy/mysql-ailike/blob/HEAD/src/typesafe.h)，2026-09-24 阅读</sub>

- **[n8n-nodes-jev-classification](https://github.com/khmuhtadin/n8n-nodes-jev-classification)** — Jev 的 n8n 社区节点：带校准概率的文本分类、打分与检查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · khmuhtadin · `TS` · 调用点 [`nodes/JevClassification/JevClassification.node.ts`](https://github.com/khmuhtadin/n8n-nodes-jev-classification/blob/HEAD/nodes/JevClassification/JevClassification.node.ts)，2026-09-22 阅读</sub>

- **[Neutron Email Triage](https://github.com/geneonosis/neutron-email-triage)** — 一个通过 Proton Mail Bridge 整理 Proton Mail 收件箱的桌面应用和命令行工具：Jev 用一道选择题把每封邮件归为保留、归档、待复核、删除或其他，不确定时默认归为待复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · geneonosis · `TS` · `choice` · 调用点 [`worker.ts`](https://github.com/geneonosis/neutron-email-triage/blob/HEAD/worker.ts)，2026-12-20 模型阅读</sub>

- **[notiq](https://github.com/chengyongru/notiq)** — 原生 Android 通知过滤，用自然语言写规则，由 Jev 或自托管的 FastJev 驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · chengyongru · `Kt` · 调用点 [`app/src/main/java/dev/notiq/data/Settings.kt`](https://github.com/chengyongru/notiq/blob/HEAD/app/src/main/java/dev/notiq/data/Settings.kt)，2026-09-24 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[NYC 311 JEV Heatmaps](https://github.com/Jev-Engineering/jev-311-heatmap)** — 研究演示：让 Jev 判断纽约 311 投诉描述——若情况属实，其潜在影响有多大（score）、是否构成可信的安全隐患（noul）以及属于哪类问题（choice），再把缓存的答案画到 500 米网格的地图上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · CompleteTech-LLC-AI-Research · `Py` · `score` · `noul` · `choice` · 调用点 [`generate_heatmap.py`](https://github.com/Jev-Engineering/jev-311-heatmap/blob/HEAD/generate_heatmap.py)，2026-11-20 模型阅读</sub>

- **[omp-jevens-classifier](https://github.com/STRML/omp-jevens-classifier)** — 给 OMP 的模型裁决式权限闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · strml · `TS` · 调用点 [`jev.ts`](https://github.com/STRML/omp-jevens-classifier/blob/HEAD/jev.ts)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[omp-jevify](https://github.com/ericjuta/omp-jevify)** — Oh My Pi 插件，提供 jevify 技能和一个提取工具：先准备有出处的证据，再通过宿主的 judge_batch 让 Jev 判断反复出现的评分标准问题，例如改动的代码块是否符合声明的约定、审查发现是否与所引代码相符。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ericjuta · `Py` · 调用点 [`skills/jevify/jevify.py`](https://github.com/ericjuta/omp-jevify/blob/HEAD/skills/jevify/jevify.py)，2026-12-24 模型阅读</sub>

- **[one-system](https://github.com/rawwerks/one-system)** — 通过统一接口使用本地与托管的分类器（即决策模型）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · rawwerks · `TS` · 引用文件 [`examples/public_release_review.py`](https://github.com/rawwerks/one-system/blob/HEAD/examples/public_release_review.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[onesie](https://github.com/frodi-karlsson/onesie)** — 用 Jev 给脚本和 CI 把关的命令行工具：--pick 提 choice，--rate 提 score，普通问题提 noul，再由阈值把每个回答变成退出码（0 通过，1 拦下，7 不确定、交给人处理）。附带 shell 安全闸门、GitHub Action 和 Claude Code 插件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · frodi-karlsson · `Go` · `choice` · `score` · `noul` · 调用点 [`internal/plan/wire.go`](https://github.com/frodi-karlsson/onesie/blob/HEAD/internal/plan/wire.go)，2026-11-17 模型阅读</sub>

- **[Optio-Audio-Jev](https://github.com/idiap/optio-audio-jev)** — Idiap 发布的两个开源音频决策模型：针对一段音频提出选择、是非或 1 到 5 分的问题，一次前向推理即可得到每个答案的校准概率；由 optio-serve 以 Jev 的 /v1/systemone 请求格式提供服务，音频内嵌在请求中。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · idiap · `Py` · `choice` · `noul` · `score` · 引用文件 [`examples/api_client.py`](https://github.com/idiap/optio-audio-jev/blob/HEAD/examples/api_client.py)，2026-12-25 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[pgdocket](https://github.com/ElyasEbrahim/pgdocket)** — 面向 Postgres 的持久化决策：你只需对数据行声明一次问题（例如某条投诉是否与催债有关），pgdocket 就向 Jev 提问，把每个答案作为带版本的数据保存，在行变化时保持更新，并用你自己的标签做校准。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ElyasEbrahim · `Py` · `noul` · `choice` · 调用点 [`pgdocket/backend.py`](https://github.com/ElyasEbrahim/pgdocket/blob/HEAD/pgdocket/backend.py)，2026-12-19 模型阅读</sub>

- **[Photo Ferret](https://github.com/jonessteven/photo-ferret)** — 照片图库，筛选条件来自 Jev：每上传一张照片，它在一次请求里问 Jev 画面中天空、水或雪占多少、有多壮观或多荒野（score），是否有人、野生动物或鸟（noul），主体是什么（choice），另外还有一个质量分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jonessteven · `TS` · `score` · `noul` · `choice` · 调用点 [`server/jev.ts`](https://github.com/jonessteven/photo-ferret/blob/HEAD/server/jev.ts)，2026-11-16 模型阅读</sub>

- **[pi-jev-todo-audit](https://github.com/xz-dev/pi-jev-todo-audit)** — Pi 扩展，检查 rpiv-todo 看板是否与编码会话中可见的工作一致。它对每个任务提出 choice 问题，例如证据支持哪种状态变化、由哪条来源支撑，然后给出建议；它从不自己改动看板。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · xz-dev · `TS` · `choice` · 调用点 [`questions.ts`](https://github.com/xz-dev/pi-jev-todo-audit/blob/HEAD/questions.ts)，2026-11-17 模型阅读</sub>

- **[pi-jfiles](https://github.com/fr0ziii/pi-jfiles)** — 一个 Pi 扩展，通过 Pi 的 codemode 就整个项目文件提出你自定义的类型化问题：每个选中的文件连同是非题、选择题和评分题发给 Jev，例如它是否检查权限、属于哪一层，返回文件路径、答案和覆盖情况。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · fr0ziii · `TS` · `noul` · `choice` · `score` · 调用点 [`src/file-classification.ts`](https://github.com/fr0ziii/pi-jfiles/blob/HEAD/src/file-classification.ts)，2026-11-28 模型阅读</sub>

- **[playwright-jev](https://github.com/AdriaanVE/playwright-jev)** — @playwright/test 的附加组件：在测试套件原本要全部重跑或花一轮 LLM 的地方，向 Jev 提小的类型化问题：用 choice 判断失败的根因并据此重试和修复，用 score 裁剪快照、排列测试顺序，用 noul 核验步骤和断言，再用 choice 修复定位器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · AdriaanVE · `TS` · `choice` · `noul` · `score` · 调用点 [`src/providers/openrouter.ts`](https://github.com/AdriaanVE/playwright-jev/blob/HEAD/src/providers/openrouter.ts)，2026-11-23 模型阅读</sub>

- **[pm-decisions](https://github.com/geektuhin123/pm-decisions)** — 一个 Claude Code 插件兼 MCP 服务器，把九种产品管理决策作为工具交给 Claude：每种决策（如分拣反馈、查找重复的待办项、检查用户故事是否就绪）都拆成给 Jev 的选择题、评分题和是非题，低置信度的答案交还给产品经理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · geektuhin123 · `Py` · `choice` · `score` · `noul` · 调用点 [`src/pm_jev/engine.py`](https://github.com/geektuhin123/pm-decisions/blob/HEAD/src/pm_jev/engine.py)，2026-12-02 模型阅读</sub>

- **[pm-jev](https://github.com/unbraind/pm-jev)** — 一个 pm-cli 扩展：针对项目管理条目提出类型化的选择、打分和是非题，只写入概率超过设定阈值的字段，并为每项附上回执注释；候选排序、优先级映射和历史仍由代码处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · unbraind · `TS` · `choice` · `noul` · `score` · 调用点 [`index.ts`](https://github.com/unbraind/pm-jev/blob/HEAD/index.ts)，2026-12-23 模型阅读</sub>

- **[Press O'Clock](https://github.com/alvillalta/press-oclock)** — 一个面向记者的智能体式 RAG 助手，收集邮件中的新闻稿并回答相关问题。Jev 通过 LangChain 的 TypeSafe 分类器对来信做分拣：正文内容是否足够、是否为垃圾邮件或有害内容。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · alvillalta · `Py` · `noul` · 调用点 [`backend/app/integrations/typesafe_client.py`](https://github.com/alvillalta/press-oclock/blob/HEAD/backend/app/integrations/typesafe_client.py)，2026-12-13 模型阅读</sub>

- **[Privatemode Decisions vs. TypeSafe Jev vs. Laya](https://github.com/edgelesssys/privatemode-decisions-benchmark)** — 在带标注的公开数据上比较三个决策模型的速度、准确率、校准和成本。每道题以一个 choice 问题发给 Jev，状态、选项和指令与 Edgeless 的 Privatemode Decisions 以及本地 Laya 模型完全相同。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · edgelesssys · `Py` · `choice` · 调用点 [`bench/adapters.py`](https://github.com/edgelesssys/privatemode-decisions-benchmark/blob/HEAD/bench/adapters.py)，2026-11-17 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[progressgate](https://github.com/AshutoshVJTI/progressgate)** — 检测 AI 智能体循环中的语义停滞。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ashutoshvjti · `TS` · 调用点 [`experiments/jev-client.ts`](https://github.com/AshutoshVJTI/progressgate/blob/HEAD/experiments/jev-client.ts)，2026-09-22 阅读</sub>

- **[Pálpito para 30X](https://github.com/blockstars-labs/30x-JEV)** — 一个西班牙语原型，为 30X 逐个报名者决定发什么、发给谁、何时发：一次 Jev 调用问出此人的角色、痛点和目标（choice）、意向（score）以及资料是否真实（noul）；由代码规则选定项目和动作或转交人工，每条拟好的消息还要过 Jev 的 noul 检查。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · blockstars-labs · `Py` · `choice` · `score` · `noul` · 调用点 [`app/jev.py`](https://github.com/blockstars-labs/30x-JEV/blob/HEAD/app/jev.py)，2026-11-23 模型阅读 · ⚠ `无许可证`</sub>

- **[Qualixar Jev Decision Layer](https://github.com/qualixar/decision-layer)** — 插件加本地 MCP 服务器：让智能体每次把一个封闭问题交给 Jev，比如该用哪个工具、技能或格式，草稿是否符合要求，请求该归哪个团队，共 55 个配方；本地策略关卡检查每个类型化答案并记录凭据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · qualixar · `Py` · `choice` · `score` · `noul` · 调用点 [`plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py`](https://github.com/qualixar/decision-layer/blob/HEAD/plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py)，2026-11-10 模型阅读</sub>

- **[Quiet Feed](https://github.com/briwilcox/quiet-feed)** — 一个 Chrome 扩展，从 X 首页时间线隐藏引战内容、LLM 水文、AI 视频水文和你选定的话题：默认判断模型 Jev 针对每条帖子的文字和媒体标签，为每个过滤项回答一道是非题；被隐藏的帖子折叠成一行，可以撤销。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · briwilcox · `TS` · `noul` · 调用点 [`src/background/jev.ts`](https://github.com/briwilcox/quiet-feed/blob/HEAD/src/background/jev.ts)，2026-11-30 模型阅读</sub>

- **[reflex](https://github.com/starttoaster/reflex)** — Alertmanager 的 webhook 接收器，把每组告警发到紧急或普通的 Discord 频道。Jev 在“立即呼叫”和“仅供参考”之间选择（choice），并给出只记录不使用的 0-4 紧急度分数；Jev 慢、没把握或不可用时改用标签规则，告警组只升级不降级。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · starttoaster · `Go` · `choice` · `score` · 调用点 [`internal/jev/client.go`](https://github.com/starttoaster/reflex/blob/HEAD/internal/jev/client.go)，2026-11-18 模型阅读</sub>

- **[Resurface](https://github.com/dolevhayut/resurface)** — 在你已有的候选人数据库上做简历筛选：LLM 为每个职位写一次筛选问题，Jev 以选择题和是非题为每份简历作答，每个答案都引用简历中能证明它的那一行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dolevhayut · `TS` · `choice` · `noul` · 调用点 [`src/lib/providers.ts`](https://github.com/dolevhayut/resurface/blob/HEAD/src/lib/providers.ts)，2026-12-08 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[RouteWithJev for Apache NiFi](https://github.com/gbesse/nifi-jev)** — 一个 Apache NiFi 处理器：针对每个文本 FlowFile，向 Jev 提出你设定的是非题（例如这条消息是否描述了需要人工处理的故障），据此分流。明确的答案进入 yes 或 no，概率接近 0.5 或输入过大的进入 review，API 出错的进入 failure。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · gbesse · `Java` · `noul` · 调用点 [`processor/src/main/java/io/github/gbesse/nifi/jev/RouteWithJev.java`](https://github.com/gbesse/nifi-jev/blob/HEAD/processor/src/main/java/io/github/gbesse/nifi/jev/RouteWithJev.java)，2026-12-15 模型阅读</sub>

- **[rubikjev](https://github.com/0xtrou/rubikjev)** — 用魔方谜题挑战 Jev 的智力。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0xtrou · `TS` · 调用点 [`src/server/jev-engine.ts`](https://github.com/0xtrou/rubikjev/blob/HEAD/src/server/jev-engine.ts)，2026-09-22 阅读 · ⚠ `无许可证` `已归档`</sub>

- **[Scientific Decision Evaluation](https://github.com/bydeng01/scientific-decision-eval)** — 论文《Jev for Scientific Decisions》的代码和数据：来自已发表研究的 10 个案例共 20 个 choice，每个问样本之间是哪种关系。它通过 OpenRouter 的 decisions API 向 Jev 提问，每个案例五次，并分别评估选项、计算结果和最终标签。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · bydeng01 · `Py` · `choice` · 调用点 [`development/s2_execution/providers.py`](https://github.com/bydeng01/scientific-decision-eval/blob/HEAD/development/s2_execution/providers.py)，2026-11-16 模型阅读</sub>

- **[Second Judge](https://github.com/xenstar/second-judge)** — 面向编程智能体的 MCP 服务器：12 个类型化工具向 Jev 提出 Choice、Score 和 Noul 问题，用于对照证据核查声明、在不可信内容进入上下文前进行筛查、审查 diff，并对完成声明设门；格式错误或低置信度的回答按失败关闭处理。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · xenstar · `TS` · `choice` · `score` · `noul` · 调用点 [`src/server.ts`](https://github.com/xenstar/second-judge/blob/HEAD/src/server.ts)，2026-12-16 模型阅读 · ⚠ `作者自荐`</sub>

- **[secondlayer](https://github.com/ryanwaits/secondlayer)** — 把解码后的链上数据放进你自己的数据库，可自托管。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ryanwaits · `TS` · 调用点 [`scripts/ops/jev-fault-triage.ts`](https://github.com/ryanwaits/secondlayer/blob/HEAD/scripts/ops/jev-fault-triage.ts)，2026-09-22 阅读</sub>

- **[semantic-lint](https://github.com/schalkneethling/semantic-lint)** — 一个针对 HTML 和代码的语义检查器原型：每条规则就候选位置向 Jev 提原子化的是非题和选择题，例如字段标签要求填自由文本、输入框却是数字类型，或链接文字是否说明了去向，并附概率报告问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · schalkneethling · `TS` · `noul` · `choice` · 调用点 [`src/engine/client.ts`](https://github.com/schalkneethling/semantic-lint/blob/HEAD/src/engine/client.ts)，2026-12-13 模型阅读</sub>

- **[SignalLens](https://github.com/xinian5216/chat-signal-analyzer)** — 一个本地优先的工具，分析聊天记录中可观察的情绪、对话和关系信号：脱敏后询问 Jev 每个消息窗口的情绪和意图，并为热情、投入、特殊关注和证据强度打分，再用固定公式汇总成关系画像。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · xinian5216 · `Py` · `choice` · `score` · 调用点 [`analyzer.py`](https://github.com/xinian5216/chat-signal-analyzer/blob/HEAD/analyzer.py)，2026-12-27 模型阅读</sub>

- **[slop-block](https://github.com/alexzomai/slop-block)** — 一个 Chrome 扩展，按你用自然语言写的标签过滤 YouTube 推荐流：对每张视频卡片，由 Jev 判断它是否符合每个已启用的标签，扩展据此只保留匹配的视频或把它们隐藏；每个判断最多缓存 30 天。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · alexzomai · `TS` · `noul` · 调用点 [`src/background/jev.ts`](https://github.com/alexzomai/slop-block/blob/HEAD/src/background/jev.ts)，2026-11-30 模型阅读</sub>

- **[Smart Actions for Eidos](https://github.com/eidos-space/eidos-smart-actions-plugin)** — 一个 Eidos 插件，用于对表格行执行可复用的操作：你选择输入字段、定义规则并指定输出字段，Jev 对请求分类、标记紧急程度并给反馈打分，把答案写回 .eidos 文件。也可让对话模型起草操作供你审阅。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · eidos-space · `TS` · `choice` · `noul` · `score` · 调用点 [`src/core.ts`](https://github.com/eidos-space/eidos-smart-actions-plugin/blob/HEAD/src/core.ts)，2026-12-20 模型阅读</sub>

- **[SmartDoc Vision](https://github.com/ImYoyoData/smart-doc-vision)** — 一个用 Go 和 Vue 构建的档案与图档审核平台：除通用大模型外，它把扫描件、图纸和文本连同各审核配置中的选择题和是非题发给 Jev，并让结果可追溯、可供人工复核。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ImYoyoData · `Go` · `choice` · `noul` · 调用点 [`backend/internal/ai/jev.go`](https://github.com/ImYoyoData/smart-doc-vision/blob/HEAD/backend/internal/ai/jev.go)，2027-01-01 模型阅读</sub>

- **[Social Risk · Qwen3-VL + Jev](https://github.com/TianJinWeiBoss520/social-risk-qwen-jev)** — 关于中文图文表情包中厌女内容的研究项目：经过 LoRA 微调的 Qwen3-VL 把每条内容转成结构化证据，Jev 按固定政策回答一个 noul，判断内容是否攻击或贬低女性；代码再把概率分成风险等级。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · TianJinWeiBoss520 · `Py` · `noul` · 调用点 [`experiments/v1/src/run_ltedi_jev_cloud20.py`](https://github.com/TianJinWeiBoss520/social-risk-qwen-jev/blob/HEAD/experiments/v1/src/run_ltedi_jev_cloud20.py)，2026-11-10 模型阅读</sub>

- **[StopSpam](https://github.com/htearih/stopspam-jev-bot)** — 一个从群聊中删除垃圾和诈骗消息的 Telegram 机器人：针对每条消息向 Jev 提出若干具体问题，例如是否为不请自来的推广、虚假收益或加密货币骗局、钓鱼或索要凭证，并跳过一段时间内发言正常的成员。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · htearih · `JS` · `choice` · `score` · `noul` · 调用点 [`tgcloud/lib/core/jev.js`](https://github.com/htearih/stopspam-jev-bot/blob/HEAD/tgcloud/lib/core/jev.js)，2026-12-27 模型阅读 · ⚠ `无许可证`</sub>

- **[Strayguard](https://github.com/Eve2512/Strayguard)** — 一个 Git 提交前钩子，询问 Jev 每个新文件是否属于你的仓库，在提交前拦下临时脚本、调试转储、构建产物和本地配置，耗时不到一秒且无需配置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Eve2512 · `Py` · `choice` · 调用点 [`src/strayguard/jev.py`](https://github.com/Eve2512/Strayguard/blob/HEAD/src/strayguard/jev.py)，2026-12-28 模型阅读</sub>

- **[sys1bench](https://github.com/rssr25/sys1bench)** — 一个面向类型化 System One 决策模型的基准，使用按规则标注的生成数据。它从问题措辞变化下的准确率、相对噪声的校准、选择性预测与成本、序数评分和延迟等方面测试 Jev 1.13（托管）、Laya 和 Kev（本地），并公布图表。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · rssr25 · `Py` · `choice` · `score` · `noul` · 调用点 [`src/sys1bench/adapters/jev_typesafe.py`](https://github.com/rssr25/sys1bench/blob/HEAD/src/sys1bench/adapters/jev_typesafe.py)，2026-12-31 模型阅读</sub>

- **[System One Bench](https://github.com/alilibx/system-one-bench)** — 一个基准测试：把逐字节相同的 state 和问题请求体，经 OpenRouter、TypeSafe API 或本地服务器发给 Jev 和其他决策模型，在 16 个冻结的英语、法语、阿拉伯语标注数据集上评估准确率、校准、延迟和成本，另有视觉赛道。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · alilibx · `Py` · `noul` · `choice` · `score` · 调用点 [`run_jev.py`](https://github.com/alilibx/system-one-bench/blob/HEAD/run_jev.py)，2026-12-01 模型阅读</sub>

- **[Tab Sorter](https://github.com/AstonyCat/jev-tab-grouper)** — Chrome 扩展：把窗口里的每个标签页归入命名、带颜色的分组。它的规则引擎在一次请求里对每个标签页问 Jev 一个 choice，选项是你定义的分组；置信度低于 0.6 的标签页放进待复核分组。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · AstonyCat · `JS` · `choice` · 调用点 [`grouper.js`](https://github.com/AstonyCat/jev-tab-grouper/blob/HEAD/grouper.js)，2026-11-16 模型阅读</sub>

- **[tab-bouncer](https://github.com/MANISH007700/tab-bouncer)** — 一个关闭多余标签页的 Chrome 扩展，由 TypeSafe Jev 一次调用完成判断。告诉它你在做什么即可。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · manish007700 · `JS` · 调用点 [`judge.js`](https://github.com/MANISH007700/tab-bouncer/blob/HEAD/judge.js)，2026-09-24 阅读</sub>

- **[TetraJev](https://github.com/feiliuem/tetrajev)** — TetraJev 的基准测试：这个决策层以四种方式读取两个冻结的开放权重 Qwen3.5 模型，不做微调或蒸馏；它在决策、分类和重排序测试集上与 Jev 1.13 对比，其脚本通过 /v1/systemone 把相同的题目发给 Jev 进行比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · feiliuem · `Py` · `choice` · 调用点 [`scripts/run_jev_api.py`](https://github.com/feiliuem/tetrajev/blob/HEAD/scripts/run_jev_api.py)，2026-12-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Text classification with Jev](https://github.com/abhydesai/jev-text-classification)** — 把 Jev 作为零样本文本分类器，对 IMDB、AG News 和 Banking77 的每篇文本提一个选择题，并在准确率和成本上与两个对话模型及一个微调的 DistilBERT 比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · abhydesai · `Py` · `choice` · 调用点 [`classify_with_jev.py`](https://github.com/abhydesai/jev-text-classification/blob/HEAD/classify_with_jev.py)，2026-12-19 模型阅读</sub>

- **[trading-bot-jev](https://github.com/Spykoninho/trading-bot-jev)** — 加密货币趋势跟随交易机器人，默认纸面交易，让 Jev 阅读每条新闻：主要涉及哪个资产（choice）、预期价格影响（score）、是否重要、是否为不利的监管行动（noul），外加针对各新闻源的问题。代码再把这些答案变成一个小幅偏置和买入否决。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Spykoninho · `TS` · `choice` · `score` · `noul` · 调用点 [`src/brain.ts`](https://github.com/Spykoninho/trading-bot-jev/blob/HEAD/src/brain.ts)，2026-11-18 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[triagedy](https://github.com/m0rphtail/triagedy)** — 把告警分拣做成 UNIX 过滤器：JSONL 安全告警进，类型化决策出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · m0rphtail · `Rs` · 调用点 [`src/backends/jev.rs`](https://github.com/m0rphtail/triagedy/blob/HEAD/src/backends/jev.rs)，2026-09-22 阅读</sub>

- **[twitter-jev-guard](https://github.com/qs-lll/twitter-jev-guard)** — 使用 TypeSafe Jev 在 X/Twitter 时间线上识别低质量、垃圾和广告帖子，并在文字区域显示醒目的半透明水印。
  <sub>`插件` · qs-lll · `JS` · 调用点 [`extension/background.js`](https://github.com/qs-lll/twitter-jev-guard/blob/HEAD/extension/background.js)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[TypeCheck](https://github.com/jev-engineering/typecheck)** — Discord 审核机器人，前身是 Jev Image Guard。对每条文本或图片规则，它向 Jev 提出若干 noul，例如帖子是否符合该政策、上下文是否充分、是否在宣扬该行为，再用一个 choice 判断作者在做什么；参考图规则则问图片是否与存档的图片相符。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jev-engineering · `TS` · `noul` · `choice` · 调用点 [`server/jev.ts`](https://github.com/jev-engineering/typecheck/blob/HEAD/server/jev.ts)，2026-11-21 模型阅读</sub>

- **[typesafe-ai-playground](https://github.com/markjaquith/typesafe-ai-playground)** — 围绕 Jev 做实验的 playground。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · markjaquith · `Rs` · 调用点 [`src/typesafe.rs`](https://github.com/markjaquith/typesafe-ai-playground/blob/HEAD/src/typesafe.rs)，2026-09-22 阅读</sub>

- **[typesafe-cascade](https://github.com/monumei/typesafe-cascade)** — 一个 TypeScript 分类器：先向 Jev 提一个类型化选择题，置信度达到你的阈值就采用其标签；低于阈值、出错或超时，则把请求交给你的 System 2，例如大模型或规则引擎。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · monumei · `TS` · `choice` · 调用点 [`src/cascade.ts`](https://github.com/monumei/typesafe-cascade/blob/HEAD/src/cascade.ts)，2026-12-15 模型阅读</sub>

- **[typesafe-image-diffusion](https://github.com/Wizhill05/typesafe-image-diffusion)** — 用通用分类器做扩散风格像素画：256 个并行像素问题。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · wizhill05 · `TS` · 调用点 [`fix_synthesizer.py`](https://github.com/Wizhill05/typesafe-image-diffusion/blob/HEAD/fix_synthesizer.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-triage-guard](https://github.com/shivam2003-dev/typesafe-triage-guard)** — 基于 Jev 的三条可组合判断流水线：工单分拣、可观测性等。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · shivam2003-dev · `Py` · 调用点 [`src/triage/mock.py`](https://github.com/shivam2003-dev/typesafe-triage-guard/blob/HEAD/src/triage/mock.py)，2026-09-22 阅读</sub>

- **[undertone](https://github.com/nuu-maan/undertone)** — 在你打字时读出消息语气的文本框：一次 Jev 请求用 choice 判断整体语气，用 noul 判断是否阴阳怪气、讽刺、过度道歉、咄咄逼人，以及能否发给上司，再用 score 评估紧迫程度和正式程度；代码把这些答案变成结论和修改提示。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nuu-maan · `TS` · `choice` · `noul` · `score` · 调用点 [`src/lib/jev/questions.ts`](https://github.com/nuu-maan/undertone/blob/HEAD/src/lib/jev/questions.ts)，2026-11-09 模型阅读 · ⚠ `无许可证`</sub>

- **[Vellum](https://github.com/sanity-labs/vellum)** — 把 Markdown 映射成 Sanity 文档，全程不生成文字：它问 Jev 每个字段由哪个块提供、每个块属于哪个字段（choice），有争议的配对是否正确（noul），以及页面构建器的区块如何嵌套；被选中的文字由代码复制。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sanity-labs · `TS` · `choice` · `noul` · 调用点 [`src/engine/jev/jev.ts`](https://github.com/sanity-labs/vellum/blob/HEAD/src/engine/jev/jev.ts)，2026-11-16 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Vibefilter for Filament](https://github.com/vibefilter/filament)** — Laravel Filament 的表格筛选器，把一句话（如“客户很生气。”）变成零样本分类器：把剩余各行的文本按 100 条一批发给 Jev，得到每行“这句话成立”的概率（noul），只保留超过阈值的行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · vibefilter · `PHP` · `noul` · 调用点 [`src/Drivers/TypeSafeDriver.php`](https://github.com/vibefilter/filament/blob/HEAD/src/Drivers/TypeSafeDriver.php)，2026-11-15 模型阅读</sub>

- **[vigilant-heron](https://github.com/coo-quack/vigilant-heron)** — 一个反向代理路由器，在 Web 请求到达站点前进行筛查：明显的攻击由固定规则拦截，其余请求交给决策模型（默认是 Jev），问它经过清理的请求是不是攻击、是否在对 AI 下指令，以及属于哪类攻击。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · coo-quack · `Rs` · `noul` · `choice` · 调用点 [`src/backend/system_one.rs`](https://github.com/coo-quack/vigilant-heron/blob/HEAD/src/backend/system_one.rs)，2026-12-02 模型阅读</sub>

- **[Vulnder](https://github.com/fullymiddleaged/vulnder)** — 一个 Cloudflare Worker，按优先修复顺序对与你技术栈匹配的 CVE 排序；Jev 读取你提供的技术栈描述，判断这段文字是否针对 AI 而非描述技术栈、描述的规模和托管方式，以及每个模糊名称对应目录中哪个相近产品。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fullymiddleaged · `TS` · `choice` · `noul` · 调用点 [`src/resolve/jev.ts`](https://github.com/fullymiddleaged/vulnder/blob/HEAD/src/resolve/jev.ts)，2026-12-27 模型阅读</sub>

- **[wagtail-jev](https://github.com/rinti/wagtail-jev)** — 一个为 Wagtail CMS 编辑页添加两个按钮的扩展：一个逐个问 Jev 站点的每个标签是否适用于该页面并添加适用的标签，另一个按编辑自定义的品质（如可读性或情绪）为页面或某个字段打分。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · rinti · `Py` · `noul` · `score` · 调用点 [`src/wagtail_jev/client.py`](https://github.com/rinti/wagtail-jev/blob/HEAD/src/wagtail_jev/client.py)，2026-12-09 模型阅读</sub>

- **[watfile](https://github.com/jexp/watfile)** — 用 Jev 或本地校准决策模型给文本与 PDF 分类归档。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jexp · `Py` · 调用点 [`src/watfile/classifier/jev.py`](https://github.com/jexp/watfile/blob/HEAD/src/watfile/classifier/jev.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[YouTube Shorts automation](https://github.com/bigmo6286/youtube-shorts-automation)** — 一个处理流程：查找热门 YouTube Shorts，让 Jev 判断每个视频的形式、主题、开头钩子，以及其吸引力、可复制性和长青程度，据此排名并找出无露脸创作者可以模仿的形式，再借助 Claude 等工具撰写、配音、渲染并可选上传一条新的 Short。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bigmo6286 · `Py` · `choice` · `score` · `noul` · 调用点 [`shorts_pipeline/judge.py`](https://github.com/bigmo6286/youtube-shorts-automation/blob/HEAD/shorts_pipeline/judge.py)，2026-12-27 模型阅读 · ⚠ `无许可证`</sub>

- **[YouTube Video Classifier with Jev](https://github.com/hosamn/JEV-Youtube-URL-Classification)** — 一个处理流程：读取一组 YouTube 链接，用 yt-dlp 获取每个视频的标题、频道、简介和标签，并询问 Jev 视频的主题、形式以及是否以教学为主，同时保留每个答案的概率。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hosamn · `Py` · `choice` · `noul` · 调用点 [`jev_classify.py`](https://github.com/hosamn/JEV-Youtube-URL-Classification/blob/HEAD/jev_classify.py)，2026-12-26 模型阅读 · ⚠ `无许可证`</sub>

- **[Probing Jev's behaviour with repeated API calls](https://github.com/ahastudio/til)** — 独立的韩语实测笔记，报告仅仅把选项顺序倒过来，就能让概率移动到足以翻转 0.9 阈值的程度。
  <sub>`基准测试` · ★100+ · ⚠ `无许可证` `宣称未核实`</sub>

- **[An early-access test of TypeSafe's Jev: calibrated judgments for half a cent](https://lindfors.no/blog/a-first-look-at-typesafes-jev/)** — 找到的最好的独立实测：固定单一模型版本、24 份挪威语文档，开篇就展示了一个模型答错、但同时正确报出低置信度的案例。
  <sub>`基准测试` · Lindfors</sub>

- **[Jev - The Ultimate Classification Model?](https://youtube.com/watch?v=X117w2Rark8)** — 一位 ML 工程师从分类任务角度做的讲解 —— 这个切入角度最贴近模型的实际能力。
  <sub>`视频` · Sam Witteveen</sub>

- **[jevai.org community showcase cases](https://www.jevai.org/cases)** — 九个社区演练场景：意图路由、发票分类、新闻过滤、商品打标、内容审核、主张核验、CSV 校验等。
  <sub>`开源项目` · ⚠ `宣称未核实`</sub>

- **[Testing TypeSafe Jev, Mistral and Gemini for local event validation](https://nearhere.events/blog/typesafe-jev-mistral-gemini-event-validation)** — 找到的唯一三方横评，每个模型分别调过提示词，且明确把范围限定在单一任务上、不做通用排名。
  <sub>`基准测试` · Near Here</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
