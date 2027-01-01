# 实时推荐

<sub>[awesome-jev](../../README.zh-CN.md) · [English](recommendation.md)</sub>

_选择下一步呈现什么，快到能用在实时会话里。_

这个决策的全部已收录例子 —— 共 15 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#实时推荐)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=recommendation&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#recommendation)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#recommendation)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 0 · 调用点 15 · 接口形态 0 · 仅示例 0 · 独立报告 1 · 负面结果 0 · 未引用文件 0。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

目录里没有归在这个模式下的 TypeSafe AI 官方材料。 <sub>(机翻)</sub>

## 本仓库的示例

本仓库没有这个模式的示例；已有的示例见 [`examples/`](../../examples/)。 <sub>(机翻)</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

- **[call-coach-ai](https://github.com/ZeroGold/call-coach-ai)** — 由 Jev 驱动的通话教练。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zerogold · `TS` · 调用点 [`lib/coach.mjs`](https://github.com/ZeroGold/call-coach-ai/blob/HEAD/lib/coach.mjs)，2026-11-05 模型阅读</sub>

- **[Jev Internal Links](https://github.com/NicoSKOOL/jev-internal-links)** — 一个查找缺失内链的 Claude Code 技能：它抓取站点地图，用本地模型为每段挑出四个相关页面，再问 Jev 哪个页面是读者最有用的下一步（或都不是）、这段是否需要链接、有没有自然的短语可作锚文本，以及读者处于哪个阶段。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · NicoSKOOL · `Py` · `choice` · `noul` · 调用点 [`scripts/score.py`](https://github.com/NicoSKOOL/jev-internal-links/blob/HEAD/scripts/score.py)，2026-11-27 模型阅读</sub>

- **[jev-linkmap](https://github.com/stas4000/jev-linkmap)** — 重建网站的内部链接：代码抓取整站，为每个页面挑出 15 个相似页面以及正文中现成可用作锚文本的短语，然后每个页面向 Jev 发一次请求，针对每个目标询问是否应该链接（是非题）以及用哪个短语作锚文本（choice）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · stas4000 · `Py` · `noul` · `choice` · 调用点 [`jev_linkmap/jev.py`](https://github.com/stas4000/jev-linkmap/blob/HEAD/jev_linkmap/jev.py)，2026-11-01 模型阅读</sub>

- **[jev-trip](https://github.com/liaoyuhua/jev-trip)** — 两个大脑，一次旅行。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · liaoyuhua · `TS` · 调用点 [`lib/providers/jev.ts`](https://github.com/liaoyuhua/jev-trip/blob/HEAD/lib/providers/jev.ts)，2026-09-24 阅读</sub>

- **[Sales Copilot](https://github.com/felipearian/playbook-sales-copilot)** — 一个销售通话副驾：每句发言都用一次请求向 Jev 提出约 37 个问题，实时更新成交概率、通话所处阶段，以及从 15 步话术手册中选出的下一步最佳动作和建议话术。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · felipenunes07 · `Py` · `noul` · `choice` · `score` · 调用点 [`copilot/jev_client.py`](https://github.com/felipearian/playbook-sales-copilot/blob/HEAD/copilot/jev_client.py)，2026-12-18 模型阅读 · ⚠ `无许可证`</sub>

- **[1 Million Emojis](https://github.com/cwdx/1-million-emojis)** — 一块 1,000 × 1,000 的共享表情画布，Jev 和人一起作画：每一笔之后发一次请求，用 choice 从“表情加位置”的选项里挑一个，再用 noul 判断这一笔是否还没画完；先走 Vercel AI Gateway，TypeSafe 直连作为后备。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cwdx · `TS` · `choice` · `noul` · 调用点 [`packages/jev/src/index.ts`](https://github.com/cwdx/1-million-emojis/blob/HEAD/packages/jev/src/index.ts)，2026-10-24 模型阅读 · ⚠ `作者自荐`</sub>

- **[Apartment Hunter](https://github.com/itsmartinwho/apartment-hunter)** — 一个跨 StreetEasy 和 Zillow 的找房工具，为用户给房源排序：Jev 为景观、采光、窗户、装修和空间等照片特征打分并回答是非检查，结果进入用户可用滑块调整的排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · itsmartinwho · `Py` · `score` · `noul` · 调用点 [`apartment_hunter/jev.py`](https://github.com/itsmartinwho/apartment-hunter/blob/HEAD/apartment_hunter/jev.py)，2027-01-01 模型阅读</sub>

- **[arJev](https://github.com/harmoniqs/arJev)** — 每天读取你关注的 arXiv 分类中的新论文，对照你的 Obsidian 笔记库排名，只把值得一读的几篇连同理由发给你；Jev 作为建议性的中间层评判候选论文，没有密钥、服务中断或置信度低时退回词法排名。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · harmoniqs · `Py` · `choice` · `noul` · 调用点 [`src/arjev/jev.py`](https://github.com/harmoniqs/arJev/blob/HEAD/src/arjev/jev.py)，2026-12-27 模型阅读</sub>

- **[emoji-jev](https://github.com/colinmcdermott/emoji-jev)** — 跟得上打字速度的 emoji 自动补全。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · colinmcdermott · `TS` · 调用点 [`src/jev.ts`](https://github.com/colinmcdermott/emoji-jev/blob/HEAD/src/jev.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Jev job-matching experiment](https://github.com/kaucap08/jev-job-matching)** — 一项用 Jev 把 400 条真实招聘信息与 30 份虚构简历匹配的实验：每条招聘信息一次请求，为每位候选人提一道评估匹配度的评分题，另有关于全职、远程、工作地点等岗位事实的是非题，结果与手工整理的标准答案对照。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · kaucap08 · `Py` · `score` · `noul` · 调用点 [`rodar_jev.py`](https://github.com/kaucap08/jev-job-matching/blob/HEAD/rodar_jev.py)，2026-12-05 模型阅读 · ⚠ `仅一次提交`</sub>

- **[Jev X Sentiment Analysis](https://github.com/aikeluargalee-archive/jev-v8)** — 一个加密市场终端：针对你选的币种，汇总价格、成交量、RSI、资金费率、持仓量以及 50 到 1000 条推文，由 Jev 用选择题给出买入、卖出、持有或止盈的决定和数据质量评级，并以卡片显示入场、止损和目标价位。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aikeluargalee-archive · `Py` · `choice` · 调用点 [`app/services/typesafe_service.py`](https://github.com/aikeluargalee-archive/jev-v8/blob/HEAD/app/services/typesafe_service.py)，2026-12-23 模型阅读 · ⚠ `已归档`</sub>

- **[Jevflix](https://github.com/ArielBubis/Jevflix)** — 电影推荐器：FAISS 与 BM25 检索把 4,800 部电影缩成短名单，Jev 读出请求里的约束（片长、不要血腥画面）供代码过滤，再由一次覆盖最多 250 个候选的 Jev choice 选出一部影片。没有把握时，由 LLM 权衡前五名或追问一个问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · arielbubis · `Py` · 调用点 [`movie_rec/jev_client.py`](https://github.com/ArielBubis/Jevflix/blob/HEAD/movie_rec/jev_client.py)，2026-09-24 阅读</sub>

- **[Mood Pixels](https://github.com/mahshid/mood-pixels)** — 一个小型心情记录应用：你可以自己从五种心情中选一种，或让 Jev 根据你的记录用选择题推荐一种，并判断是否显示自我关怀提示，保存前由你确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mahshid · `TS` · `choice` · `noul` · 调用点 [`src/app/api/jev/route.ts`](https://github.com/mahshid/mood-pixels/blob/HEAD/src/app/api/jev/route.ts)，2026-12-21 模型阅读</sub>

- **[Skillfeed](https://github.com/iikareem/skillfeed)** — 按你的技能排序的技术阅读信息流：它从 Hacker News、Dev.to、Hashnode 和 Lobsters 拉取当天的文章，对每篇文章向 Jev 提一个 score 问题（从差到优），看它与你对自己所知领域的简短描述有多匹配，再按分数排序。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · iikareem · `TS` · `score` · 调用点 [`src/evaluation/providers/vercel-gateway.ts`](https://github.com/iikareem/skillfeed/blob/HEAD/src/evaluation/providers/vercel-gateway.ts)，2026-11-23 模型阅读</sub>

- **[Wingman](https://github.com/chyiiiiiiiiiiii/jev-wingman)** — 一个 macOS 菜单栏助手，读取你面前的聊天并给出三条回复建议：由 Jev 判断消息想要什么、是否需要回复、多快回复以及哪种回复方式合适，再由 LLM 撰写回复；你选一条并自己按回车发送。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · chyiiiiiiiiiiii · `Swift` · `choice` · `noul` · 调用点 [`Sources/Wingman/Brain.swift`](https://github.com/chyiiiiiiiiiiii/jev-wingman/blob/HEAD/Sources/Wingman/Brain.swift)，2026-12-27 模型阅读</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
