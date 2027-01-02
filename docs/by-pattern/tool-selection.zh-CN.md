# 工具选择

<sub>[awesome-jev](../../README.zh-CN.md) · [English](tool-selection.md)</sub>

_智能体下一步该调用哪个工具或动作。_

这个决策的全部已收录例子 —— 共 398 条。同样这些行及其警示也在[索引](../../README.zh-CN.md#工具选择)里；[站点](https://kydlikebtc.github.io/awesome-jev/?p=tool-selection&lang=zh)还能按语言、原语和形态进一步筛选。

这个决策的设计说明见 [docs/patterns.zh-CN.md](../patterns.zh-CN.md#tool-selection)：它决定什么、用哪种原语来建模，以及（凡写了的）什么时候不该用决策模型。那一页由模型从[英文版](../patterns.md#tool-selection)译写，以英文版为准。 <sub>(机翻)</sub>

本模式各行记录的证据（只是计数，不是结论；一行可能计入多项）：官方文档 3 · 调用点 386 · 接口形态 7 · 仅示例 0 · 独立报告 17 · 负面结果 2 · 未引用文件 5。“独立”指未标 vendor-reported 的基准测试，未经本仓库复现。[各模式并排对照](../shape.zh-CN.md#按决策模式看证据)。 <sub>(机翻)</sub>

## 官方材料

TypeSafe AI 自己发布、归在这个模式下的材料（标为 `official` 的行）。每一条在下文也都列出，附有摘要。 <sub>(机翻)</sub>

- [Cookbook: Function calling](https://docs.typesafe.ai/cookbooks/function_calling) <sub>`官方文档` · `Py` · `choice`</sub>
- [Cookbook: Skill suggestion](https://docs.typesafe.ai/cookbooks/skill_suggestion) <sub>`官方文档` · `Py` · `choice` · `noul`</sub>
- [Demo: Smart home assistant](https://docs.typesafe.ai/demos/smart-home) <sub>`官方文档` · `Py`</sub>

## 本仓库的示例

本仓库 [`examples/`](../../examples/) 里归在这个模式下的代码。每一条在下文也都列出，附有摘要；[示例的 README](../../examples/README.md) 说明了它们核验到了哪一步。 <sub>(机翻)</sub>

- [Example: speculative fan-out](../../examples/03-fan-out/main.py) <sub>`代码片段` · `Py` · `choice` · `noul` · ⚠ `代码未实测`</sub>
- [Example: tool selection with a none option](../../examples/04-tool-selection/main.py) <sub>`代码片段` · `Py` · `choice` · `noul` · ⚠ `代码未实测`</sub>

## 完整列表

★ 以区间给出仓库的 GitHub star 数 —— ★10+、★100+、★1k+、★10k+、★100k+；没有仓库或不足 10 星的行不标区间。排序：官方优先，其次是含代码的，再按区间，最后按标题。区间只反映热度，不代表质量；最近一次从 GitHub 读到的精确数字在 [`catalog.json`](../../catalog.json) 和[站点](https://kydlikebtc.github.io/awesome-jev/?lang=zh)上。 <sub>(机翻)</sub>

*调用点*链接打开该行引用的那一个文件（`evidence.path`）在仓库默认分支 `HEAD` 上的版本；其后的日期是有人最近一次阅读该文件的日期（`evidence.read_on`）；注明“模型阅读”的，则是模型阅读该文件的日期（`evidence.model_read_on`）：这是阅读记录，不是运行过代码。*引用文件*链接同理，只是该文件表明项目采用了 Jev 的请求结构、并非基于 Jev 构建，或只是项目附带的示例（`evidence.kind`）。两种链接都没有固定到某个提交，打开的是文件的当前版本，可能与当时读到的不同；文件移动后链接就会失效，每周的 claims 检查会报告这种情况。 <sub>(机翻)</sub>

*作者结论*是基准测试作者本人对 Jev 在其所测任务上给出的结论方向（`measurement.direction`：有利、好坏参半、不利或无定论），按作者的报告索引：属作者自述，未经本仓库复现；作者没有用文字说明结论的则不标。[docs/benchmarks.zh-CN.md](../benchmarks.zh-CN.md) 把每条基准测试的测量字段并列展示。 <sub>(机翻)</sub>

- **[Cookbook: Function calling](https://docs.typesafe.ai/cookbooks/function_calling)** ⭐ — 把自然语言的交易请求映射到普通的类型化函数：函数名和有限取值的参数各自变成一个带置信度的问题。
  <sub>`官方文档` · `Py` · `choice`</sub>

- **[Cookbook: Skill suggestion](https://docs.typesafe.ai/cookbooks/skill_suggestion)** ⭐ — 为智能体的一轮对话从 182 个技能里最多挑一个：第一次请求给所有技能排序并顺便问「这轮到底需不需要技能」，第二次细读前三名。
  <sub>`官方文档` · `Py` · `choice` · `noul`</sub>

- **[Demo: Smart home assistant](https://docs.typesafe.ai/demos/smart-home)** ⭐ — 一个可运行的智能家居助手示例，用类型化决策来解析用户请求。
  <sub>`官方文档` · `Py`</sub>

- **[agent-desktop](https://github.com/vercel-labs/agent-desktop)** — 桌面自动化。读系统无障碍树，判断下一步该点哪个按钮、菜单或输入框。
  <sub>`开源项目` · ★10k+ · `Rs` · `choice` · `noul`</sub>

- **[ai-hedge-fund](https://github.com/virattt/ai-hedge-fund)** — 教学用的模拟交易与回测应用：每个“投资者人格”智能体把一份财务快照变成看涨、看跌或中性信号。选 TypeSafe 作为模型提供方时，每个智能体发一次 Jev 请求：用 choice 选方向，再用五级 score 分别评估看涨和看跌理由的强度，换算成与 LLM 智能体相同的 JSON。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · ★10k+ · virattt · `Py` · 调用点 [`hedge_fund/llm/client.py`](https://github.com/virattt/ai-hedge-fund/blob/HEAD/hedge_fund/llm/client.py)，2026-09-24 阅读</sub>

- **[claude-code-templates: three Jev plugins](https://github.com/davila7/claude-code-templates)** — 三个可独立安装的 Claude Code 插件 —— 护栏、模型路由、技能推荐 —— 各自带 hook 和测试。
  <sub>`插件` · ★10k+ · `Py` · `TS` · `choice` · `score` · `noul` · 调用点 [`scripts/jev-spike.mjs`](https://github.com/davila7/claude-code-templates/blob/HEAD/scripts/jev-spike.mjs)，2026-09-22 阅读</sub>

- **[Composio TypeSafe provider](https://github.com/ComposioHQ/composio/tree/next/python/providers/typesafe)** — 把工具目录编译成问题，再从答案还原出 tool call，并为「弃权」和「需确认」两种情况定义了专门的错误类型。
  <sub>`开源项目` · ★10k+ · `Py` · `choice` · 调用点 [`python/providers/typesafe/composio_typesafe/provider.py`](https://github.com/ComposioHQ/composio/blob/HEAD/python/providers/typesafe/composio_typesafe/provider.py)，2026-09-22 阅读</sub>

- **[Cua driver: jev-use example](https://github.com/trycua/cua/tree/main/libs/cua-driver/examples/jev-use)** — Python 与 TypeScript 双实现的 computer-use 动作选择：Jev 从不可变候选集里挑下一个浏览器动作，保留 reobserve 和 abstain 两个特殊选项。
  <sub>`开源项目` · ★10k+ · `Py` · `TS` · `choice` · 调用点 [`libs/cua-driver/examples/jev-use/python/jev_adapter.py`](https://github.com/trycua/cua/blob/HEAD/libs/cua-driver/examples/jev-use/python/jev_adapter.py)，2026-09-22 阅读</sub>

- **[FastMCP jev_search transform](https://github.com/PrefectHQ/fastmcp/blob/main/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py)** — 两段式 MCP 工具检索：先用一个宽 Choice 对整个目录粗排，再给候选短名单配完整描述，每个候选各配一个 Noul 判断它到底是否胜任。
  <sub>`开源项目` · ★10k+ · `Py` · `choice` · `noul` · 调用点 [`fastmcp_slim/fastmcp/experimental/transforms/jev_search.py`](https://github.com/PrefectHQ/fastmcp/blob/HEAD/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py)，2026-09-22 阅读</sub>

- **[jev-ultrafast](https://github.com/browser-use/jev-ultrafast)** — Browser Use 做的高速浏览器 Agent。Jev 每一步只判断「做什么、点哪个元素」，要打字才叫小模型。
  <sub>`开源项目` · ★10k+ · Browser Use · `Py` · `choice` · 调用点 [`jev_ultrafast/model.py`](https://github.com/browser-use/jev-ultrafast/blob/HEAD/jev_ultrafast/model.py)，2026-09-22 阅读 · ⚠ `厂商自报数据`</sub>

- **[json-render](https://github.com/vercel-labs/json-render)** — Vercel Labs 的生成式 UI 框架。实验里 Jev 不逐 token 写 JSON，只负责选组件、属性和布局。
  <sub>`开源项目` · ★10k+ · Vercel Labs · `TS` · `choice` · 调用点 [`apps/web/lib/jev/compose.ts`](https://github.com/vercel-labs/json-render/blob/HEAD/apps/web/lib/jev/compose.ts)，2026-09-22 阅读</sub>

- **[DeepChat: agent tool-permission review](https://github.com/ThinkInAIXYZ/deepchat)** — 从三个维度审查每次工具调用：风险等级、用户是否授权、以及一个显式的提示注入压力检查。
  <sub>`开源项目` · ★1k+ · `Rs` · `TS` · `choice` · 调用点 [`native/deepchat-core/src/chat/dim/jev.rs`](https://github.com/ThinkInAIXYZ/deepchat/blob/HEAD/native/deepchat-core/src/chat/dim/jev.rs)，2026-12-31 模型阅读</sub>

- **[hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills)** — 九个 agent 技能加一个 CLI，覆盖模型路由、记忆过滤、对话轮保留、多选一技能选择和下一步动作决策。
  <sub>`插件` · ★1k+ · `Py` · `choice` · `score` · `noul` · 调用点 [`jevkit/client.py`](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py)，2026-09-22 阅读 · ⚠ `实测后未采用`</sub>

- **[jev-browser-use](https://github.com/wy-coliney/jev-browser-use)** — 把循环拆开：Jev 负责点击，推理模型负责思考与验证。
  <sub>`开源项目` · ★1k+ · wy-coliney · `JS` · 调用点 [`skills/jev-browser-use/bridge.mjs`](https://github.com/wy-coliney/jev-browser-use/blob/HEAD/skills/jev-browser-use/bridge.mjs)，2026-09-22 阅读</sub>

- **[jev-trader](https://github.com/jarrodwatts/jev-trader)** — 在 Monad 测试网上做高频做市。Jev 根据价差和成交方向判断下一步买还是卖。
  <sub>`开源项目` · ★1k+ · `TS` · `choice` · 调用点 [`src/config.ts`](https://github.com/jarrodwatts/jev-trader/blob/HEAD/src/config.ts)，2026-09-22 阅读 · ⚠ `宣称未核实`</sub>

- **[reticle](https://github.com/reticlehq/reticle)** — 通过实际操作正在运行的应用来核实 AI 智能体说的“完成”，给出通过、失败或无法判断。其基准测试框架就采集到的证据用一次调用问 Jev：五个 noul（预期结果是否发生、采集是否干净、应用是否报错等）、一个通过／失败／未知的 choice，以及一个严重程度 score。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★1k+ · reticlehq · `TS` · 调用点 [`bench/harness/jev.mjs`](https://github.com/reticlehq/reticle/blob/HEAD/bench/harness/jev.mjs)，2026-09-24 阅读</sub>

- **[typesafe-computer-use](https://github.com/awlevin/typesafe-computer-use)** — macOS 上的 computer use：OCR 屏幕、分类下一步动作、点击。每步成本不到一分钱的零头。
  <sub>`开源项目` · ★1k+ · awlevin · `Py` · 调用点 [`typesafe_computer_use/decide.py`](https://github.com/awlevin/typesafe-computer-use/blob/HEAD/typesafe_computer_use/decide.py)，2026-09-22 阅读</sub>

- **[agent](https://github.com/AgentiLoop/Agent)** — 面向 Mac 的自主智能体 harness。 <sub>(机翻)</sub>
  <sub>`平台集成` · ★100+ · agentiloop · `Swift` · 调用点 [`Agent/Services/JevAdvisor.swift`](https://github.com/AgentiLoop/Agent/blob/HEAD/Agent/Services/JevAdvisor.swift)，2026-11-19 模型阅读</sub>

- **[AI Stock](https://github.com/EthanAlgoX/AIStock)** — 带模拟交易的股票研究工作台：其可选的 JEV 策略在一次请求中，依据近期行情 K 线和策略自定的条件，为每只股票向 Jev 提一个 choice（买入、卖出或持有），再由代码在账户限额内按固定调仓比例调整每个仓位。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · EthanAlgoX · `Py` · `TS` · `choice` · 调用点 [`src/services/jev_decision_service.py`](https://github.com/EthanAlgoX/AIStock/blob/HEAD/src/services/jev_decision_service.py)，2026-12-17 模型阅读</sub>

- **[arc-cua](https://github.com/shhivv/arc-cua)** — 面向计算机操作智能体的 macOS 动作循环：规划方交出一个有边界的桌面子任务，Jev 以 `choice` 问题从窗口实际提供的元素中选出下一步界面操作及其目标，并对每条成功标准再问一个 `choice`；字面文本只来自规划方。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · shhivv · `Py` · `choice` · 调用点 [`src/arc_cua/policies/typesafe.py`](https://github.com/shhivv/arc-cua/blob/HEAD/src/arc_cua/policies/typesafe.py)，2026-10-29 模型阅读</sub>

- **[Astra and JEV Minecraft agent](https://github.com/rmalde/minecraft-agent)** — 一个从空背包开始打通原版 Minecraft Java 版的智能体：GPT-6 Astra 规划目标，Jev 经 OpenRouter 用一个 choice 从给出的选项中挑选每一步玩家动作，龙息逼近时优先选逃生动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · rmalde · `JS` · `choice` · 调用点 [`models.mjs`](https://github.com/rmalde/minecraft-agent/blob/HEAD/models.mjs)，2026-12-03 模型阅读 · ⚠ `仅一次提交` `无许可证` `宣称未核实`</sub>

- **[beebots](https://github.com/imikerussell/beebots)** — 三个交易机器人在 OKX 永续合约上比赛，默认是模拟盘：每一步由 Jev（或 Gemini）用 choice 从合法动作中选出，再用 score 给出信心；另有确定性的备用选择器、纯代码写的风控层，以及显示每个决策由谁做出的实时面板。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · imikerussell · `TS` · `choice` · `score` · 调用点 [`src/jev.ts`](https://github.com/imikerussell/beebots/blob/HEAD/src/jev.ts)，2026-10-24 模型阅读</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)** — DeepSeek Harness 插件，提供 12 项需手动开启的功能，用 Jev 作为判断模型：技能选择和 glob 结果排序（每个候选一个 `noul`）、完成度与目标检查、偏离提醒、插话路由、工具输出和测试日志过滤，以及对单个工作区操作的审批。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · luobosibing2 · `TS` · `noul` · 调用点 [`packages/jev/src/selection.ts`](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts)，2026-10-28 模型阅读</sub>

- **[embodied-jev](https://github.com/FBddcz/embodied-jev)** — 基于 MuJoCo 的工作台：由模型驱动仿真的 Franka 机械臂完成搬运、堆叠和越障任务。接 Jev 时，每一步都是在控制器给出的候选动作中做一次 choice，输入是文本状态和检测到的坐标，成功与否由物理判定。Jev 两局搬运试跑分别用 89 和 88 步到达终态，但两局都在下放时失抓。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · fbddcz · `Py` · 调用点 [`src/embodied_jev/policies.py`](https://github.com/FBddcz/embodied-jev/blob/HEAD/src/embodied_jev/policies.py)，2026-09-22 阅读</sub>

- **[fastbrowse](https://github.com/agent-labs-dev/fastbrowse)** — 浏览器智能体：每个页面被索引成候选控件，由 Jev 选出下一步，因此不会点击页面上没有的东西；规划和阅读由 Gemini Flash 负责，答案引用页面原文。维护者记录的 46 个任务中成功率为 99.2%，托管版 Browser Use 为 97.8%，而成本不到其十分之一。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · agent-labs-dev · `Rs` · `Py` · 调用点 [`crates/fastbrowse-clients/src/system_one.rs`](https://github.com/agent-labs-dev/fastbrowse/blob/HEAD/crates/fastbrowse-clients/src/system_one.rs)，2026-11-05 模型阅读</sub>

- **[foreman](https://github.com/thruwire/foreman)** — 一个「软件工厂工头」，用 Jev 决定智能体流水线下一步该做什么。
  <sub>`开源项目` · ★100+ · thruwire · `Py` · 调用点 [`src/foreman/decision_models/jev.py`](https://github.com/thruwire/foreman/blob/HEAD/src/foreman/decision_models/jev.py)，2026-11-05 模型阅读</sub>

- **[Herdr-Jev](https://github.com/flaviomartil/herdr-jev)** — 一个面向 Herdr 和 AI-Harness 的插件，为编程智能体的回合做路由：Jev 给每个任务的难度和范围打分，选出意图以及要用的工具或技能，其他问题则把关代码差异、读取智能体窗格状态，然后再把工作交给带独立评审的执行模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · flaviomartil · `TS` · `score` · `choice` · `noul` · 调用点 [`src/routing/questions.ts`](https://github.com/flaviomartil/herdr-jev/blob/HEAD/src/routing/questions.ts)，2026-11-28 模型阅读</sub>

- **[hyperedit](https://github.com/kevinbadi/hyperedit)** — 一个 AI 视频编辑器：把编辑指令路由到具体操作、目标片段和轨道，并以关键词路由作为兜底。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · `noul` · 调用点 [`scripts/jev.js`](https://github.com/kevinbadi/hyperedit/blob/HEAD/scripts/jev.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[interlinked-cli](https://github.com/QuentinCody/interlinked-cli)** — 面向 Claude Code、Codex 等 AI 编程智能体的本地防护层：按确定性规则检查每个工具钩子，拦下危险操作。Jev 是可选的评分信号：它的答案只能让判定更严，不能单独决定放行或拦截；任何失败或达到 0.25 美元的花费上限，都记为未测量。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · quentincody · `TS` · 调用点 [`src/harness/jev/client.ts`](https://github.com/QuentinCody/interlinked-cli/blob/HEAD/src/harness/jev/client.ts)，2026-09-22 阅读</sub>

- **[Jev GUI Delegate](https://github.com/YUTA-fywoo/jev-gui-delegate)** — 面向 Codex 的 Windows 与 Chrome 图形界面委派原型：本地控制器按任务契约逐步执行；需要按语义挑选控件时，向 Jev 发一个 `choice`，选项是观察到的控件，外加 no_match、wait、reobserve 和 ask_astra 等出口，随后核对结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · YUTA-fywoo · `Py` · `choice` · 调用点 [`gui_delegate/controller.py`](https://github.com/YUTA-fywoo/jev-gui-delegate/blob/HEAD/gui_delegate/controller.py)，2026-10-29 模型阅读 · ⚠ `无许可证` `厂商自报数据`</sub>

- **[Jev Plays Pokémon Red](https://github.com/christianmat/jev-pokemon)** — 让 Jev 通关《宝可梦 红》的框架：读取模拟器内存，列出合法选项及相关事实（属性克制、伤害估计、离目标还有多远），由 Jev 选一个。37 小时 40 分钟内共做出 16,150 次决策，花费约 1.65 美元，通过 Vercel AI Gateway 上的 AI SDK 调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · christianmat · `TS` · 调用点 [`src/jev/gateway.ts`](https://github.com/christianmat/jev-pokemon/blob/HEAD/src/jev/gateway.ts)，2026-10-24 模型阅读 · ⚠ `宣称未核实`</sub>

- **[jev-browser](https://github.com/jkudish/jev-browser)** — 浏览器自动化，下一步动作由 Jev 选择。
  <sub>`开源项目` · ★100+ · jkudish · `TS` · 调用点 [`src/index.ts`](https://github.com/jkudish/jev-browser/blob/HEAD/src/index.ts)，2026-09-24 阅读</sub>

- **[jev-browser](https://github.com/Ying-Kai-Liao/jev-browser)** — 浏览器自动化：LLM 负责规划，Jev 负责决策。每一轮发一个约 300 毫秒的请求，同时问选哪个元素、做什么动作、填什么值，以及这一步是否已完成、受阻、出错或即将做不可逆的操作；再由 Playwright 执行。作者最近一次运行在真实网站的 42 个任务中做对 40 个，误报完成 0 次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · ying-kai-liao · `JS` · 调用点 [`src/jev.mjs`](https://github.com/Ying-Kai-Liao/jev-browser/blob/HEAD/src/jev.mjs)，2026-09-24 阅读</sub>

- **[jev-chat: a tool-calling chatbot with no LLM](https://github.com/w3cj/jev-chat)** — 一个完全不含语言模型的 tool calling 聊天机器人：一次请求同时问清请求类型、该调哪个工具、以及每个工具的参数。
  <sub>`开源项目` · ★100+ · `TS` · `choice` · `noul` · 调用点 [`apps/server/src/jev/client.ts`](https://github.com/w3cj/jev-chat/blob/HEAD/apps/server/src/jev/client.ts)，2026-09-22 阅读</sub>

- **[Jev-cu](https://github.com/Sac-Y/Jev-cu)** — 一个 computer-use 智能体：判断该对无障碍树里哪个元素操作，并单独用一个 noul 判断这个动作是否需要用户显式确认。
  <sub>`开源项目` · ★100+ · `JS` · `choice` · `noul` · 调用点 [`scripts/jev-decide.mjs`](https://github.com/Sac-Y/Jev-cu/blob/HEAD/scripts/jev-decide.mjs)，2026-09-22 阅读</sub>

- **[jev-drone](https://github.com/RomanSlack/jev-drone)** — 拿 Jev 控无人机。底层飞控继续负责稳定和安全，Jev 只做爬升、刹车、穿越障碍这类上层判断。
  <sub>`开源项目` · ★100+ · `Py` · `choice` · `score` · `noul` · 调用点 [`tactics.py`](https://github.com/RomanSlack/jev-drone/blob/HEAD/tactics.py)，2026-09-22 阅读 · ⚠ `宣称未核实`</sub>

- **[jev-dsh-decision](https://github.com/Devin-AXIS/jev-dsh-decision)** — DeepSeek Harness 插件，也可经 iPolloWork 供 OpenCode 和 Codex Harness 使用：让智能体问 Jev 当前可用的哪个工具、技能或智能体适合任务，是否需要某项能力，以及结果按给定标准得分如何。它只返回选择和概率，不执行任何动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · devin-axis · `JS` · 调用点 [`service/jev.mjs`](https://github.com/Devin-AXIS/jev-dsh-decision/blob/HEAD/service/jev.mjs)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-gateway](https://github.com/vinilana/jev-gateway)** — 面向 Codex、Claude Code、OpenCode 等编程智能体的本地网关。每一轮它都问 Jev 现有工具里哪个合适；Jev 有把握时就引导 LLM 调用该工具，否则请求原样放行。Jev 宕机、变慢或配置有误时，请求直接发给 LLM。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · vinilana · `TS` · 调用点 [`src/jev.ts`](https://github.com/vinilana/jev-gateway/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[jev-guard](https://github.com/leepokai/jev-guard)** — 给编程智能体用的安全钩子：每次工具调用前，Jev 判断这次调用可能造成多大危害、是不是用户要求的、是否在执行不可信的文字，再由代码决定拒绝、询问还是放行；调用返回后，Jev 扫描结果中的提示注入。支持 Claude Code、Codex、Cursor 等。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · leepokai · `JS` · 调用点 [`src/jev.js`](https://github.com/leepokai/jev-guard/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[jev-mem](https://github.com/libingzheren/Jev-Mem)** — 智能体记忆系统：频繁的记忆决策由 Jev（或本地的 Laya）用 noul 和 choice 来做，包括记忆之间该建立哪些关系、在哪个图视图中检索、何时证据已经足够；答案由 LLM 撰写。论文报告在 LoCoMo 上答案质量高出 11.0%，查询延迟低 36.7%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · libingzheren · `Py` · 调用点 [`memory/jev_client.py`](https://github.com/libingzheren/Jev-Mem/blob/HEAD/memory/jev_client.py)，2026-09-22 阅读</sub>

- **[jev-social](https://github.com/socai-io/jev-social)** — 只读的 Instagram、TikTok 与 LinkedIn 调研：Jev 先路由平台，再从最新浏览器证据中选择受限的 socai CLI 动作；代码校验目标并保留来源链接。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · socai-io · `JS` · `choice` · 调用点 [`src/actions.js`](https://github.com/socai-io/jev-social/blob/HEAD/src/actions.js)，2026-09-23 阅读 · ⚠ `需第三方密钥`</sub>

- **[jev-trade](https://github.com/aowang-ai/jev-trade)** — 在 Hyperliquid 上交易的机器人，用五个钱包运行五个币种。每个 tick，Jev 读取订单簿和持仓并回答几个 choice：做多还是做空；开仓、平仓还是持有；以及全仓杠杆倍数。下单由机器人完成，持有则不下单。没有钱包私钥时是模拟成交的演练。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · aowang-ai · `TS` · 调用点 [`src/model.ts`](https://github.com/aowang-ai/jev-trade/blob/HEAD/src/model.ts)，2026-09-24 阅读</sub>

- **[jev-use](https://github.com/savka777/jev-use)** — macOS 上用语音或打字操作电脑：读取前台窗口的辅助功能树而不截图；每一步发一个 Jev 请求，选出一个操作和一个带编号的目标，要输入的文字取自你原话中的片段，再用 noul 判断是否还需要后续步骤、效果是否已经出现。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · savka777 · `Swift` · 调用点 [`Sources/JevCore/Decision.swift`](https://github.com/savka777/jev-use/blob/HEAD/Sources/JevCore/Decision.swift)，2026-09-24 阅读</sub>

- **[jev-voice](https://github.com/kevinbadi/jev-voice)** — 用语音控制 Mac：whisper.cpp 在本地转写，再由一个约 250 毫秒的 Jev 请求把命令变成一个动作及其参数，参数从代码列出的候选中选出，例如已安装的应用。多步任务会在辅助功能树上跑智能体循环，上限为 40 个动作、80 次 Jev 调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · kevinbadi · `Py` · 调用点 [`jev_voice/config.py`](https://github.com/kevinbadi/jev-voice/blob/HEAD/jev_voice/config.py)，2026-09-22 阅读</sub>

- **[jev-voice-browser](https://github.com/moritzkremb/jev-voice-browser)** — 语音驱动的浏览器控制：目标选项每次请求都按当前实时元素列表重建，并且总是包含一个 none 选项。
  <sub>`开源项目` · ★100+ · `JS` · `choice` · `score` · `noul` · 调用点 [`src/jev.js`](https://github.com/moritzkremb/jev-voice-browser/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[jev-webmcp-extension](https://github.com/sdras/jev-webmcp-extension)** — Chrome 侧边栏扩展：边输入边把页面的 WebMCP 工具变成 Jev 问题：在所有工具加“都不是”之间做一次 choice，枚举字段用 choice，布尔字段用 noul，自由文本变成在你自己话语片段之间的 choice，每个可选字段再加一个“是否提到了”的 noul。只有有把握的只读调用才会自动执行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · sdras · `JS` · 调用点 [`src/jev.js`](https://github.com/sdras/jev-webmcp-extension/blob/HEAD/src/jev.js)，2026-09-24 阅读</sub>

- **[jevharness](https://github.com/TianyuCodings/JevHarness)** — 由 LLM 编写针对具体任务的 harness：代码计算特征、向 Jev 提问，再把答案组合成动作；之后可以用奖励和完整执行轨迹来修改它。在作者的 Pokémon 实验中，经过五轮反思，评测胜率从 12 局赢 3 局升到 12 局赢 9 局。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · tianyucodings · `Py` · 调用点 [`auto_jev/providers.py`](https://github.com/TianyuCodings/JevHarness/blob/HEAD/auto_jev/providers.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jevpilot](https://github.com/standardagents/jevpilot)** — 驾驶模拟器的自动驾驶，每个 tick 问两个 choice；只剩单一选项的问题直接在本地短路，不花钱发出去。
  <sub>`开源项目` · ★100+ · `JS` · `choice` · 调用点 [`server/jev.js`](https://github.com/standardagents/jevpilot/blob/HEAD/server/jev.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jevrouter](https://github.com/BillionsBobby/JevRouter)** — 面向模型、工具和子智能体的路由器。
  <sub>`开源项目` · ★100+ · billionsbobby · `TS` · 调用点 [`functions/api/jev.js`](https://github.com/BillionsBobby/JevRouter/blob/HEAD/functions/api/jev.js)，2026-09-22 阅读</sub>

- **[laya-ultrafast](https://github.com/ipenywis/laya-ultrafast)** — jev-ultrafast（一个浏览器智能体）的移植版：在 Mac 上用开放权重模型 Laya 代替 Jev 做决策，在 M1 Max 上每次决策约 33 毫秒。设置 DECISION_MODEL=typesafe 时沿用原来的 Jev 策略：在一次请求里用一个 choice 选操作，再用一个 choice 选该操作的目标。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · ipenywis · `Py` · 调用点 [`laya_ultrafast/model.py`](https://github.com/ipenywis/laya-ultrafast/blob/HEAD/laya_ultrafast/model.py)，2026-09-22 阅读</sub>

- **[laya-vs-jev](https://github.com/virajbhartiya/laya-vs-jev)** — 并排对战的 T-Rex 跑酷：Laya（通过 MLX 在 Apple Silicon 本地运行的模型）和经 TypeSafe API 调用的 Jev，各自从物理规划器标出的动作中选择下一步；除非加上 --unassisted，安全检查可以推翻过时或不安全的选择。实时显示延迟、连续存活和撞车回放。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · virajbhartiya · `Py` · 调用点 [`laya_mlx/agent.py`](https://github.com/virajbhartiya/laya-vs-jev/blob/HEAD/laya_mlx/agent.py)，2026-09-22 阅读</sub>

- **[LLM Debugger](https://github.com/mohsen1/llm-debugger-vscode-extension)** — 通过实际运行代码来调试的 VS Code 扩展。每次暂停时，Jev 用一个 `choice` 选出下一步动作（单步、继续、设断点、求值、结束），并回答两个 `noul`：是否已找到出错的行，当前这一行是否就是出错处。只有需要断点位置、表达式和最终修复时才调用生成模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★100+ · mohsen1 · `TS` · `choice` · `noul` · 调用点 [`src/agent/strategies/jev.ts`](https://github.com/mohsen1/llm-debugger-vscode-extension/blob/HEAD/src/agent/strategies/jev.ts)，2026-10-28 模型阅读 · ⚠ `需第三方密钥` `厂商自报数据`</sub>

- **[macbrow](https://github.com/timpratim/macbrow)** — 用语音控制 Mac 和 Chrome。每句话由一次约 300 毫秒的 Jev 请求来路由：在当前打开的应用可用的工具以及“闲聊”“新动作”之间做一次 choice，同时用 choice 回答参数；置信度高就执行，中等就先确认。LLM 为新动作写出的脚本，会再用一个 noul 检查它是否真能完成请求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · timpratim · `Py` · 调用点 [`macbrow/generator.py`](https://github.com/timpratim/macbrow/blob/HEAD/macbrow/generator.py)，2026-09-22 阅读</sub>

- **[mobile-jev](https://github.com/droidrun/mobilerun-agents)** — 移动端 computer use：由 Jev 决定手机屏幕上的下一个动作。
  <sub>`开源项目` · ★100+ · droidrun · `Py` · 调用点 [`src/mobilerun_agents/agent/action_selector/decision_model/typesafe.py`](https://github.com/droidrun/mobilerun-agents/blob/HEAD/src/mobilerun_agents/agent/action_selector/decision_model/typesafe.py)，2026-12-17 模型阅读</sub>

- **[neo4jev](https://github.com/jexp/neo4jev)** — 把 Jev 塞进知识图谱。每走到一个节点，判断下一条最值得走的边，再一路找下去。
  <sub>`开源项目` · ★100+ · `Py` · `choice` · 调用点 [`src/neo4jev/navigator.py`](https://github.com/jexp/neo4jev/blob/HEAD/src/neo4jev/navigator.py)，2026-09-22 阅读</sub>

- **[pi-jev](https://github.com/y0usaf/pi-jev)** — 给编程智能体做的决策层：一个可度量的工具调用闸门，外加一个返回校准答案的类型化提问。
  <sub>`插件` · ★100+ · y0usaf · `TS` · 调用点 [`src/client.ts`](https://github.com/y0usaf/pi-jev/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[skillbox](https://github.com/kitze/skillbox)** — 一个自托管、带版本管理的 AI 代理技能库，支持 MCP 和按范围授权的客户端：可选的推荐功能为每个候选技能向 Jev 提一道评分题，按 0 到 4 评估它对当前任务有多大用处；没有密钥或调用失败时退回确定性搜索。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · kitze · `TS` · `score` · 调用点 [`src/server/recommendations.ts`](https://github.com/kitze/skillbox/blob/HEAD/src/server/recommendations.ts)，2026-12-04 模型阅读</sub>

- **[skillranker](https://github.com/Dicklesworthstone/skillranker)** — 用当前会话上下文给智能体的技能排序以决定下一步，带 Claude Code hook。
  <sub>`插件` · ★100+ · dicklesworthstone · `Rs` · 调用点 [`src/jev/endpoint.rs`](https://github.com/Dicklesworthstone/skillranker/blob/HEAD/src/jev/endpoint.rs)，2026-09-22 阅读</sub>

- **[system1-agents](https://github.com/ThinkFlowLab/system1-agents)** — 预置的浏览器操作、电脑操作、游戏和机器人智能体，决策以类型化 choice 的形式交给 System 1 模型（Jev、Laya 或 Cua-S1）。在作者的测试中，Jev 与聊天模型得分相同，而各场景下快 1.41 到 6.39 倍、便宜 5.3 到 25.3 倍。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · thinkflowlab · `Py` · 调用点 [`s1a/decision_models/wire.py`](https://github.com/ThinkFlowLab/system1-agents/blob/HEAD/s1a/decision_models/wire.py)，2026-09-24 阅读</sub>

- **[systemoneharness](https://github.com/HarnessRouter/SystemOneHarness)** — 面向 System One 模型的 harness。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · harnessrouter · `Py` · 调用点 [`systemone_harness/provider.py`](https://github.com/HarnessRouter/SystemOneHarness/blob/HEAD/systemone_harness/provider.py)，2026-09-22 阅读</sub>

- **[tiptour-macos](https://github.com/milind-soni/tiptour-macos)** — 用语音操控的 macOS 菜单栏助手。使用 JEV 提供方时，两个 Jev choice 根据你说出的指令，从屏幕上检测到的最多 160 个控件中选一个，并选定动作（单击、双击、右键或指向），由 TipTour 执行。只发送语音转写文本和控件标签。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · milind-soni · `Swift` · `choice` · 调用点 [`TipTour/Voice/VoiceDecision.swift`](https://github.com/milind-soni/tiptour-macos/blob/HEAD/TipTour/Voice/VoiceDecision.swift)，2026-12-17 模型阅读</sub>

- **[typesafe-mario](https://github.com/fhshaik/typesafe-mario)** — 让 Jev 玩《超级马里奥》。不看截图，直接读模拟器 RAM 里的结构化状态，再决定跑、跳、躲。
  <sub>`开源项目` · ★100+ · `Py` · `choice` · `score` · `noul` · 调用点 [`src/typesafe_mario/policy.py`](https://github.com/fhshaik/typesafe-mario/blob/HEAD/src/typesafe_mario/policy.py)，2026-09-22 阅读 · ⚠ `代码未实测` `仅一次提交` `无许可证`</sub>

- **[wrongstack](https://github.com/WrongStack/WrongStack)** — 开源编程智能体，自带内核、记忆、多智能体编队和权限策略，可在终端、TUI 或浏览器中使用。可选开启的 TypeSafe 服务会向 Jev 提出类型化的 choice、noul 和 score 问题，用于推荐技能和给派发分类，智能体也可以把 Jev 当作工具调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★100+ · wrongstack · `TS` · 调用点 [`packages/core/src/typesafe/client.ts`](https://github.com/WrongStack/WrongStack/blob/HEAD/packages/core/src/typesafe/client.ts)，2026-09-22 阅读</sub>

- **[agent-chaperone](https://github.com/agent-chaperone/agent-chaperone)** — 在智能体工具调用执行前、以及工具结果被读取前做筛查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · agent-chaperone · `TS` · 调用点 [`src/backends/typesafe.ts`](https://github.com/agent-chaperone/agent-chaperone/blob/HEAD/src/backends/typesafe.ts)，2026-09-22 阅读</sub>

- **[Android Use](https://github.com/arcships/android-use)** — 把安卓手机或模拟器接入 Dim Agent 应用和其他 MCP 客户端：智能体负责规划和最终核对；对重复的界面操作，由 Jev 从屏幕上读出的候选控件中选出下一步动作（选择题），Android Use 校验后再点按、输入或滚动。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · arcships · `Py` · `choice` · `noul` · 调用点 [`src/android_use/jev.py`](https://github.com/arcships/android-use/blob/HEAD/src/android_use/jev.py)，2026-11-28 模型阅读</sub>

- **[aside-jev](https://github.com/himomohi/aside-jev)** — 让 Aside 智能体用 Jev 做决策（Choice／Score／Noul）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · ★10+ · himomohi · `Py` · 调用点 [`src/aside_jev/jev.py`](https://github.com/himomohi/aside-jev/blob/HEAD/src/aside_jev/jev.py)，2026-09-22 阅读</sub>

- **[atoma](https://github.com/atoma-run/atoma)** — 协调多个 AI 智能体、把一个请求变成成品的平台。其中有边界的决策由 Jev 来做：哪个智能体或已存的配方接手某项任务（并对每个候选是否合适提一个 noul），以及某个计划或结果能否获批；Jev 拿不准的答案会交回给本次运行的模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · atoma-run · `TS` · `choice` · `noul` · 调用点 [`src/core/jev.ts`](https://github.com/atoma-run/atoma/blob/HEAD/src/core/jev.ts)，2026-11-06 模型阅读</sub>

- **[azdaja](https://github.com/kubet/azdaja)** — 与 harness 无关的极简递归语言模型层：单个二进制。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · kubet · `Py` · 调用点 [`bench/jev/adapter.py`](https://github.com/kubet/azdaja/blob/HEAD/bench/jev/adapter.py)，2026-09-22 阅读</sub>

- **[clash-jev](https://github.com/bytelabs-oss/clash-jev)** — 没有训练策略的皇室战争机器人：每个决策都由 Jev 现场做出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bytelabs-oss · `Py` · 调用点 [`clash_jev/policy.py`](https://github.com/bytelabs-oss/clash-jev/blob/HEAD/clash_jev/policy.py)，2026-09-22 阅读</sub>

- **[CUA-JEV](https://github.com/ZJU-REAL/CUA-JEV)** — 用 Jev 做电脑操作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zju-real · `Py` · 调用点 [`src/cua_jev/cost.py`](https://github.com/ZJU-REAL/CUA-JEV/blob/HEAD/src/cua_jev/cost.py)，2026-09-24 阅读</sub>

- **[dejevu](https://github.com/idovmamane/dejevu)** — Jev？似曾相识。靠直觉运行的浏览器智能体，不需要 Jev：看一眼页面，调用一次任意开源模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · idovmamane · `Py` · 引用文件 [`dejevu/policy.py`](https://github.com/idovmamane/dejevu/blob/HEAD/dejevu/policy.py)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[discern](https://github.com/doeixd/discern)** — 类型安全、感知不确定性的语义模式匹配与控制流。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · doeixd · `TS` · 调用点 [`examples/headline.ts`](https://github.com/doeixd/discern/blob/HEAD/examples/headline.ts)，2026-09-22 阅读</sub>

- **[DOOM-JEV](https://github.com/AmoghCreator/doom-jev)** — 一个自动玩 ViZDoom 的智能体：游戏以每秒 35 帧运行，另一个循环每秒约 10 次向 Jev 询问目标、攻击对象、移动和转向（choice）以及是否跳跃或开火（noul），两次调用之间智能体沿用上一次的答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · AmoghCreator · `Py` · `choice` · `noul` · 调用点 [`agent/jev_client.py`](https://github.com/AmoghCreator/doom-jev/blob/HEAD/agent/jev_client.py)，2026-12-11 模型阅读 · ⚠ `无许可证`</sub>

- **[dsh-jev](https://github.com/buberlo/dsh-jev)** — 为 DeepSeek Harness 提供的、由 Jev 驱动的决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · buberlo · `TS` · 调用点 [`packages/dsh-jev/src/config.ts`](https://github.com/buberlo/dsh-jev/blob/HEAD/packages/dsh-jev/src/config.ts)，2026-09-24 阅读 · ⚠ `已归档`</sub>

- **[dsh-jev](https://github.com/zhangxaochen/dsh-jev)** — 面向 DeepSeek Harness（dsh）的 Jev（System One 决策模型）插件套件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · zhangxaochen · `TS` · 调用点 [`lib/typesafe-client.d.ts`](https://github.com/zhangxaochen/dsh-jev/blob/HEAD/lib/typesafe-client.d.ts)，2026-09-24 阅读</sub>

- **[dsh-plugin-jev](https://github.com/cyberofficial/dsh-plugin-jev)** — DSH Web GUI 的插件：为其智能体提供 jev_ask 工具，用于需要判断的场合，并守护 shell 命令：命令运行前，在用户编写的禁止命令规则之外，由 Jev 评估其危险程度以及后果能否撤销。默认只监控，开启 enforce 才会拦截。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · cyberofficial · `JS` · `choice` · `noul` · `score` · 调用点 [`lib/index.js`](https://github.com/cyberofficial/dsh-plugin-jev/blob/HEAD/lib/index.js)，2026-11-04 模型阅读 · ⚠ `无许可证`</sub>

- **[DSPy System One agent patterns](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns)** — 一个分六步的 DSPy 教程，逐步搭出一个编程智能体：前沿模型在 dspy.RLM 沙箱里写代码，Jev 则通过 DSPy 的 TypeSafe LM 回答智能体的封闭式问题：命令能否直接运行、哪个工具合适、某段历史有多重要、某一步能否委托出去。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · cmpnd-ai · `Py` · `noul` · `choice` · `score` · 调用点 [`config.py`](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns/blob/HEAD/config.py)，2026-12-11 模型阅读 · ⚠ `无许可证`</sub>

- **[ego-jev](https://github.com/jiangkoumo/ego-decision-layer)** — 用 Jev 驱动轻量浏览器：输入一张带索引的元素表，输出一个动作。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jiangkoumo · `JS` · 调用点 [`scripts/decider-loop.mjs`](https://github.com/jiangkoumo/ego-decision-layer/blob/HEAD/scripts/decider-loop.mjs)，2026-09-22 阅读</sub>

- **[ego-jev](https://github.com/ZephyrDeng/ego-jev)** — 为 ego-browser 提供的 Jev（TypeSafe System One）内循环：每个 DOM 步骤一次约 0.4 秒的类型化决策，而不是一轮 LLM 对话。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · zephyrdeng · `JS` · 调用点 [`skills/ego-jev/scripts/jev-loop.ts`](https://github.com/ZephyrDeng/ego-jev/blob/HEAD/skills/ego-jev/scripts/jev-loop.ts)，2026-09-24 阅读</sub>

- **[eutrya](https://github.com/hellozenstrategist-lab/eutrya)** — 原生面向 Jev 的 AI 安全研究框架，用于自主研究、多智能体集群、持久的狩猎看板和长时间运行的任务。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · hellozenstrategist-lab · `JS` · 调用点 [`bin/eutrya.mjs`](https://github.com/hellozenstrategist-lab/eutrya/blob/HEAD/bin/eutrya.mjs)，2026-09-24 阅读</sub>

- **[Evaluating and Benchmarking the System One Model Jev](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking)** — 一篇 arXiv 论文的代码：在 37 个公开数据集上以 choice、noul 和 score 零样本测试 Jev，并用同样的请求给两个开源权重大模型打分作对比；另有一个序列决策部分，让 Jev 在 ALFWorld、TextWorld、FrozenLake 等五个环境里每步选一个动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · AppliedMachineLearning-Lab · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_benchmarking/runner.py`](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking/blob/HEAD/jev_benchmarking/runner.py)，2026-11-10 模型阅读</sub>

- **[evoke](https://github.com/evoke-build/evoke)** — 反射式软件：一句话变成对一个小程序的调用，由 Jev 选择。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · evoke-build · `Rs` · 调用点 [`crates/evoke-adapters/src/systemone.rs`](https://github.com/evoke-build/evoke/blob/HEAD/crates/evoke-adapters/src/systemone.rs)，2026-09-24 阅读</sub>

- **[Flick](https://github.com/bgivenb/flick-computer-use)** — 本地 stdio MCP 服务器，可执行完整的浏览器和 macOS 任务：每一步“观察—决定—行动”都向 Jev 问一个 choice，选项是以观测到的元素 ID 为键的动作；另有几个 choice 决定填哪个字段、填什么值。浏览器用 Playwright 驱动，macOS 用 Swift 辅助功能驱动。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · bgivenb · `TS` · `Swift` · `choice` · `noul` · 调用点 [`src/providers/typesafe.ts`](https://github.com/bgivenb/flick-computer-use/blob/HEAD/src/providers/typesafe.ts)，2026-10-24 模型阅读</sub>

- **[Forma](https://github.com/GPTchatly/Forma)** — 一个本地优先的网站和应用界面生成器：你描述想要的网站，Jev 用选择题挑选设计参数、组件变体、字段类型、面板和版块顺序；你再编辑结果并导出独立的 HTML。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · GPTchatly · `JS` · `choice` · 调用点 [`server/jev.mjs`](https://github.com/GPTchatly/Forma/blob/HEAD/server/jev.mjs)，2026-12-18 模型阅读</sub>

- **[gpui-agent](https://github.com/stolinski/gpui-agent)** — 让 Jev 朝着一个目标操作原生 GPUI 应用：运行器读取 GPUI 的无障碍树，就当前快照支持的动作（点击、输入预先给定的值、滚动）向 Jev 提一个 Choice 问题，发送真实的原生输入，并在检查通过、达到限制或置信度过低时停止。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · stolinski · `Rs` · `Py` · `TS` · `choice` · 调用点 [`python/gpui_agent/jev.py`](https://github.com/stolinski/gpui-agent/blob/HEAD/python/gpui_agent/jev.py)，2026-11-01 模型阅读 · ⚠ `仅一次提交`</sub>

- **[Harness Router](https://github.com/Protocol-Lattice/harness-router)** — 在现有 Agent 循环中挑选下一个工具：给定目标、当前观测和工具列表，由 Jev 返回带置信度的工具选择，或交回宿主规划器处理。会缓存可复用的选择，可选 MCTS 搜索，能挂接到 Codex 等框架，也可作为 MCP 服务器运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · protocol-lattice · `Py` · `choice` · 调用点 [`src/harness_router/config.py`](https://github.com/Protocol-Lattice/harness-router/blob/HEAD/src/harness_router/config.py)，2026-10-24 模型阅读</sub>

- **[hearth-jev-rental-search](https://github.com/Nancy-Chauhan/hearth-jev-rental-search)** — 由 Jev 驱动的自主多源租房搜索。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · nancy-chauhan · `JS` · 调用点 [`jev_ultrafast/model.py`](https://github.com/Nancy-Chauhan/hearth-jev-rental-search/blob/HEAD/jev_ultrafast/model.py)，2026-09-22 阅读</sub>

- **[Hermes Switchyard](https://github.com/bgrablin/hermes-switchyard)** — Hermes Agent 插件，把会话中的小决策交给 Jev，并在你设定的范围内依据答案行动：每一轮需要多少推理力度、加载哪个技能、计算机操作中点击哪个控件，以及对历史会话搜索结果重新排序；每次决策都会留下本地记录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · bgrablin · `Py` · `choice` · `noul` · `score` · 调用点 [`hermes_switchyard/client.py`](https://github.com/bgrablin/hermes-switchyard/blob/HEAD/hermes_switchyard/client.py)，2026-11-07 模型阅读</sub>

- **[jcr](https://github.com/NiazMorshed2007/jcr)** — 由 Jev 驱动的解析器，帮智能体 harness 在仓库里找到确定性命令及其上下文。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · niazmorshed2007 · `JS` · 调用点 [`src/jcr/jev.ts`](https://github.com/NiazMorshed2007/jcr/blob/HEAD/src/jcr/jev.ts)，2026-09-22 阅读</sub>

- **[Jev Browser Bridge](https://github.com/lexmount/jev-browser-bridge)** — 让 Jev 浏览器 Agent 运行在任何支持 CDP 的浏览器上，包括从不渲染页面的浏览器：它读取 DOM 而不是坐标，向 Jev 问一个 choice 选操作、再问一个 choice 选目标。作者报告在六种浏览器上的 172 个 MiniWoB++ 回合中成功率为 59–65%，基于坐标的读取方式为 24–31%。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · lexmount · `Py` · `choice` · 调用点 [`jev_browser_bridge/model.py`](https://github.com/lexmount/jev-browser-bridge/blob/HEAD/jev_browser_bridge/model.py)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jev Desktop](https://github.com/jacks3tr/jev-desktop)** — 让 AI 智能体通过 MCP 或命令行把 Windows 桌面任务交出去：它观察窗口，由 Jev 从屏幕上的候选控件中选出下一步要点击、输入或导航的控件（另有 NONE 选项），智能体最终拿到结果或求助请求，而不必处理每一次点击。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jacks3tr · `Py` · `choice` · 调用点 [`src/jev_desktop/policy.py`](https://github.com/jacks3tr/jev-desktop/blob/HEAD/src/jev_desktop/policy.py)，2026-11-07 模型阅读</sub>

- **[JEV Jornada](https://github.com/caio-moliveira/workshop-jev)** — 工作坊用的 LangGraph 销售智能体（葡萄牙语）：其中的决策（三个护栏是非题、一个从七个查询中选出能回答问题者的选择题、三个检查回复是否忠实的是非题）交给 Jev、OpenAI 或 Anthropic 的 LLM，或两者同时处理，并对比准确率、延迟、token 和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · caio-moliveira · `Py` · `noul` · `choice` · 调用点 [`backend/app/providers/jev.py`](https://github.com/caio-moliveira/workshop-jev/blob/HEAD/backend/app/providers/jev.py)，2026-11-03 模型阅读 · ⚠ `无许可证` `需第三方密钥`</sub>

- **[jev plays snake](https://github.com/sorrycc/typesafe-snake)** — 由 Jev 实时操控的贪吃蛇：代码先算出合法走法及每一步的确切信息（与食物的距离、泛洪填充得到的可达格数、死路），Jev 每个节拍用一道选择题挑一步；答案超时则蛇继续直行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · sorrycc · `TS` · `choice` · 调用点 [`server/index.ts`](https://github.com/sorrycc/typesafe-snake/blob/HEAD/server/index.ts)，2026-12-04 模型阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[Jev tutorial (FastCampus)](https://github.com/teddylee777/fastcampus-jev)** — 一套韩语课程，通过 OpenRouter 把 Jev 接到 DeepAgents（LangGraph）智能体上，含 13 个 notebook 和一个示例应用：Jev 负责选工具、充当护栏、拦截高风险操作，说话则交给 LLM。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · ★10+ · teddylee777 · `Py` · `choice` · `noul` · `score` · 调用点 [`jev_agent/jev.py`](https://github.com/teddylee777/fastcampus-jev/blob/HEAD/jev_agent/jev.py)，2026-12-11 模型阅读</sub>

- **[Jev Voice Control](https://github.com/Ayushmaniar/jev-voice-computer-use)** — 一款 Windows 按键通话应用：按住右 Ctrl 说话，它就在前台窗口中执行操作，并用选择题询问 Jev 哪个动作和目标与你的话相符。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Ayushmaniar · `Py` · `choice` · 调用点 [`voice_control/core.py`](https://github.com/Ayushmaniar/jev-voice-computer-use/blob/HEAD/voice_control/core.py)，2026-12-25 模型阅读</sub>

- **[Jev Workflows](https://github.com/integrate-your-mind/jev-codex-plugin)** — 面向 Codex 和 Claude Code 的插件，通过 MCP 工具把智能体的小判断交给 Jev：在现有候选中对决策分类，根据证据诊断失败的命令，检查证据是否支持“已完成”的说法及每条验收标准，或就同一状态提出类型化问题。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · integrate-your-mind · `TS` · `choice` · `noul` · `score` · 调用点 [`source/jev-workflows/src/contracts.ts`](https://github.com/integrate-your-mind/jev-codex-plugin/blob/HEAD/source/jev-workflows/src/contracts.ts)，2026-11-04 模型阅读</sub>

- **[jev-agent-browser](https://github.com/forvela/jev-agent-browser)** — 由 Jev 驱动的快速有界浏览器智能体：类型化动作、调研、分类与安全编排。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · forvela · `JS` · 调用点 [`src/decision.js`](https://github.com/forvela/jev-agent-browser/blob/HEAD/src/decision.js)，2026-09-22 阅读</sub>

- **[Jev-as-Policy](https://github.com/YuanKJing/Jev-as-Policy)** — “JEV 作为策略”的开源仓库：一键搭建仿真环境，用 Jev 选择动作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · yuankjing · `Py` · 调用点 [`jev_policy.py`](https://github.com/YuanKJing/Jev-as-Policy/blob/HEAD/jev_policy.py)，2026-09-24 阅读</sub>

- **[jev-askable-arm](https://github.com/TarunTomar122/jev-askable-arm)** — 在仿真机械臂上执行零样本英文目标：Jev 串联写死的原语动作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · taruntomar122 · `Py` · 调用点 [`jev_robotics/common.py`](https://github.com/TarunTomar122/jev-askable-arm/blob/HEAD/jev_robotics/common.py)，2026-09-22 阅读</sub>

- **[jev-autopilot](https://github.com/arielweinberger/jev-autopilot)** — 这个演示用 Jev 自主驾驶无人机在随机城市里从 A 点飞到 B 点。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · arielweinberger · `TS` · 调用点 [`server/pilot.ts`](https://github.com/arielweinberger/jev-autopilot/blob/HEAD/server/pilot.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-bot](https://github.com/bl888m/jev-bot)** — 由 JEV 驱动的股票、加密货币与迷因币市场决策机器人：输入状态，输出 BUY/SELL/HOLD/AVOID，默认模拟交易。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bl888m · `Py` · 调用点 [`jev_bot/jev.py`](https://github.com/bl888m/jev-bot/blob/HEAD/jev_bot/jev.py)，2026-09-24 阅读</sub>

- **[jev-browse](https://github.com/danielnc/jev-browse)** — 为 browser-harness 提供的辅助函数，让 Claude Code 或 Codex 用一次 fast_run 调用交出整个网站子任务：每一步都由 Jev 决定，必须停下时返回带类型的原因。它移植自 browser-use/jev-ultrafast；作者报告速度快 1.6–3.0 倍、成本低 2.1–5.3 倍。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · danielnc · `Py` · 调用点 [`jev_browse/config.py`](https://github.com/danielnc/jev-browse/blob/HEAD/jev_browse/config.py)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-browser](https://github.com/openqa-cn/jev-browser)** — Jev Browser：带索引的浏览器自动化。Jev 选择要操作的控件，Playwright 负责执行。一个 CodexQA 技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · openqa-cn · `TS` · 调用点 [`src/jev.ts`](https://github.com/openqa-cn/jev-browser/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[jev-browser](https://github.com/polku-learning/jev-browser)** — 一个基于 Jev 与 Playwright 的统一内核：带类型的 SDK、常驻 CLI，以及带原生浏览器操作和确定性断言的 MCP 服务器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · tontoko · `JS` · 调用点 [`src/decision.ts`](https://github.com/polku-learning/jev-browser/blob/HEAD/src/decision.ts)，2026-09-24 阅读</sub>

- **[jev-browser-skill](https://github.com/hqman/jev-browser-skill)** — 由 Jev 驱动的隔离 Playwright Chromium：编码智能体执行一个范围很窄的浏览器目标，由 Jev 选择页面内的操作；默认经 Vercel AI Gateway，也可直接调用 TypeSafe API。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · hqman · `TS` · 调用点 [`src/jev-model.ts`](https://github.com/hqman/jev-browser-skill/blob/HEAD/src/jev-model.ts)，2026-09-24 阅读</sub>

- **[jev-code](https://github.com/rhighs/jev-code)** — 用 Rust 编写的编码代理和 AST 合成器：每一步由决策模型（默认是 Jev）从代码定义的选项中选一个，生成的代码在写入磁盘前经过检查。它还能在 shell 中对管道传入的 diff 或日志分类，并通过 HTTP 和 MCP 提供决策。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · rhighs · `Rs` · 调用点 [`crates/jev-core/src/client.rs`](https://github.com/rhighs/jev-code/blob/HEAD/crates/jev-core/src/client.rs)，2026-12-17 模型阅读</sub>

- **[jev-cua](https://github.com/ronadin2002/jev-cua)** — 用语音和文字控制 macOS：一个悬浮栏，由 Jev 实时选择界面操作，并持续执行“观察—行动—验证”循环。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ronadin2002 · `Swift` · 调用点 [`Sources/Core.swift`](https://github.com/ronadin2002/jev-cua/blob/HEAD/Sources/Core.swift)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-desktop](https://github.com/yikangy873-gif/jev-desktop)** — 在 Codex Computer Use 内部做动作选择。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · yikangy873-gif · `JS` · 调用点 [`plugins/jev-desktop/scripts/bridge-server.mjs`](https://github.com/yikangy873-gif/jev-desktop/blob/HEAD/plugins/jev-desktop/scripts/bridge-server.mjs)，2026-09-22 阅读</sub>

- **[jev-doom-agent](https://github.com/lukaske/jev-doom-agent)** — 浏览器原生的 Doom 智能体实验，带结构化空间状态与实时决策遥测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · lukaske · `TS` · 调用点 [`server/typesafe.ts`](https://github.com/lukaske/jev-doom-agent/blob/HEAD/server/typesafe.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-ego](https://github.com/romaluev/jev-ego)** — 一个面向 ego lite 浏览器的 TypeScript 浏览器代理，沿用 Jev Ultrafast 的编号动作空间：给定目标和一张编号的页面元素表，它用选择题问 Jev 该执行哪种操作（点击、输入或选择）以及作用于哪个元素。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · romaluev · `TS` · `choice` · 调用点 [`src/model.ts`](https://github.com/romaluev/jev-ego/blob/HEAD/src/model.ts)，2026-12-05 模型阅读</sub>

- **[jev-for-all](https://github.com/emirbartu/jev-for-all)** — 通过一套共享的决策约定把 Jev 接入 OpenCode、Claude Code、Hermes 和 pi：Jev 根据首条提示选择模型档位，判断该加载哪个技能、某一步需要哪些工具，并可启动不带技能和 MCP 服务器的精简会话。Jev 响应慢或拿不准时，它什么也不做。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · emirbartu · `TS` · `choice` · `noul` · 调用点 [`src/jev.ts`](https://github.com/emirbartu/jev-for-all/blob/HEAD/src/jev.ts)，2026-11-02 模型阅读</sub>

- **[jev-for-chrome](https://github.com/chy4pro/jev-for-chrome)** — Jev for Chrome：用亚秒级决策模型驱动你正在看的那个标签页。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · chy4pro · `TS` · 调用点 [`src/shared/providers/typesafe.ts`](https://github.com/chy4pro/jev-for-chrome/blob/HEAD/src/shared/providers/typesafe.ts)，2026-09-22 阅读</sub>

- **[jev-harness](https://github.com/AntonioCoppe/jev-harness)** — Jev 决策 harness：置信闸门、影子模式、配方与评测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · antoniocoppe · `TS` · 调用点 [`demos/proof/row-filter/run.ts`](https://github.com/AntonioCoppe/jev-harness/blob/HEAD/demos/proof/row-filter/run.ts)，2026-09-22 阅读</sub>

- **[jev-harness](https://github.com/TypeSafeAI/jev-harness)** — 为 TypeSafe AI Jev 打造的编码框架：LLM 提出方案，Jev 回答窄问题，代码做决定，每一步都有记录。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · typesafeai · `TS` · 调用点 [`examples/host/jev-choice.ts`](https://github.com/TypeSafeAI/jev-harness/blob/HEAD/examples/host/jev-choice.ts)，2026-09-24 阅读</sub>

- **[jev-kit](https://github.com/jonathanavis96/jev-kit)** — 一套 Claude Code 工具包：PreToolUse 守卫先用免费的代码预筛放行约 93% 的工具调用，其余交给 Jev 判断（放行、警告、改写或拦截，出错时默认放行）；还能为子 Agent 选择合适的规格，并把 Jev 接入文件搜索、浏览和代码审阅。作者报告浏览器任务 9/9 成功，Claude 花费仅 0.0008 美元。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jonathanavis96 · `Py` · `choice` · `noul` · 调用点 [`vendor/jev-ultrafast/jev_ultrafast/model.py`](https://github.com/jonathanavis96/jev-kit/blob/HEAD/vendor/jev-ultrafast/jev_ultrafast/model.py)，2026-10-24 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-libero](https://github.com/Dimweaker/jev-libero)** — 精细的机器人控制，带物理预览与可配置的 LIBERO 任务。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · dimweaker · `Py` · 调用点 [`src/jev_libero/client.py`](https://github.com/Dimweaker/jev-libero/blob/HEAD/src/jev_libero/client.py)，2026-09-22 阅读</sub>

- **[jev-macos-loop](https://github.com/jcpsimmons/jev-macos-loop)** — 面向 Apple 芯片上原生 macOS 应用的 computer use 智能体：由 OmniParser CoreML、Apple Vision OCR 和辅助功能标签在本机找出窗口里的控件，再由 Jev 根据观察到的文字（从不看像素）用 choice 选下一步动作。输入前有防护检查，基准测试核对的是实际结果，而不是 Jev 的 DONE 判断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jcpsimmons · `JS` · 调用点 [`src/providers.mjs`](https://github.com/jcpsimmons/jev-macos-loop/blob/HEAD/src/providers.mjs)，2026-09-22 阅读</sub>

- **[jev-mail-classifier](https://github.com/parth-kp/jev-mail-classifier)** — 用 Jev 给收件箱分类：打标、移动、标记、通知，全部配置驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · parth-kp · `Py` · 调用点 [`jev_mail/providers/typesafe_direct.py`](https://github.com/parth-kp/jev-mail-classifier/blob/HEAD/jev_mail/providers/typesafe_direct.py)，2026-09-22 阅读</sub>

- **[jev-mcp](https://github.com/burnigtm/jev-mcp)** — 把 TypeSafe Jev 接入 Cursor、Codex 等任意 MCP 客户端编码流程的 MCP 服务器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · burnigtm · `TS` · 调用点 [`src/typesafe.ts`](https://github.com/burnigtm/jev-mcp/blob/HEAD/src/typesafe.ts)，2026-09-24 阅读</sub>

- **[jev-mcp](https://github.com/legostin/jev-mcp)** — 让 Claude Code、Codex 等智能体操作真实 Chrome 浏览器的 MCP 服务器：Jev 回答 choice、noul 和 score，例如哪个元素是出发城市输入框、一次点击是否生效；有把握时工具直接执行，可撤销的步骤会换个候选再试，任何不可撤销的操作之前都先问智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · legostin · `TS` · `choice` · `noul` · `score` · 调用点 [`src/core/jev/client.ts`](https://github.com/legostin/jev-mcp/blob/HEAD/src/core/jev/client.ts)，2026-11-09 模型阅读</sub>

- **[jev-mobile](https://github.com/Friedjof/jev-mobile)** — 结合 Mobile MCP 的快速 Android 结构化控制循环。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · friedjof · `Py` · 调用点 [`src/jev_mobile/cli.py`](https://github.com/Friedjof/jev-mobile/blob/HEAD/src/jev_mobile/cli.py)，2026-09-22 阅读</sub>

- **[jev-mobile](https://github.com/xinwang-nwpu/jev-mobile)** — 在无障碍树上每一步做一次 TypeSafe Jev 决策，通过 ADB 执行。不需要截图，速度极快。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · xinwang-nwpu · `Py` · 调用点 [`jev_mobile/model.py`](https://github.com/xinwang-nwpu/jev-mobile/blob/HEAD/jev_mobile/model.py)，2026-09-24 阅读</sub>

- **[jev-pilot](https://github.com/akramovic1/jev-pilot)** — Claude Code 插件，在每一轮开始前就提示词询问 Jev：需要多大的推理力度、子智能体该用哪个模型和力度、应直接做、委派还是并行，以及适用哪一个技能。工具调用屡次失败时，它会把力度上调一次。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · akramovic1 · `TS` · `choice` · `noul` · 调用点 [`hooks/model-router.policy.ts`](https://github.com/akramovic1/jev-pilot/blob/HEAD/hooks/model-router.policy.ts)，2026-11-04 模型阅读</sub>

- **[jev-realtime-trading](https://github.com/rthomas24/jev-realtime-trading)** — 在实时行情上跑的模拟交易智能体，每秒由 Jev 决策。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · rthomas24 · `TS` · 调用点 [`src/core/realtime/jev.ts`](https://github.com/rthomas24/jev-realtime-trading/blob/HEAD/src/core/realtime/jev.ts)，2026-09-22 阅读</sub>

- **[jev-reflex-autonomy-lab](https://github.com/khordoo/jev-reflex-autonomy-lab)** — 多无人机自主实验室：展示 Jev 的反射式决策，可选叠加 System 2 战略指导。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · khordoo · `TS` · 调用点 [`lib/reflex/jev-server.ts`](https://github.com/khordoo/jev-reflex-autonomy-lab/blob/HEAD/lib/reflex/jev-server.ts)，2026-09-22 阅读</sub>

- **[jev-robot-control](https://github.com/openroboto-ai/jev-robot-control)** — 在 MuJoCo 中直接对 xArm7 做笛卡尔控制，对比 Jev 与两个 LLM：每一步选择意图、移动方向和夹爪动作，附原始响应、轨迹与回放。每个控制器只跑了一次（seed 0），不是成功率估计。 <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · openroboto-ai · `Py` · 调用点 [`incremental-comparisons/20260919-193012-198478-0/sources/incremental_policy.py`](https://github.com/openroboto-ai/jev-robot-control/blob/HEAD/incremental-comparisons/20260919-193012-198478-0/sources/incremental_policy.py)，2026-09-24 阅读 · 作者结论：无定论（作者自述，未经本仓库复现） · ⚠ `仅一次提交`</sub>

- **[jev-sim-use](https://github.com/Ryu0118/jev-sim-use)** — 基于 sim-use 的 iOS 模拟器和 Android 设备导航工具：给定目标后，每一步都是一次 Jev 请求，询问接下来执行哪个屏幕操作、作用于哪个目标、这一步是否完成目标，以及点击是否不可撤销。拿不准时它会停下，并留下会话供你的智能体接手。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Ryu0118 · `Swift` · `choice` · `noul` · 调用点 [`Sources/JevSimUseKit/Agent/JevStepPlanner.swift`](https://github.com/Ryu0118/jev-sim-use/blob/HEAD/Sources/JevSimUseKit/Agent/JevStepPlanner.swift)，2026-11-03 模型阅读</sub>

- **[jev-skill-router](https://github.com/shimo4228/jev-skill-router)** — Claude Code 钩子：每条提示都问 Jev 哪个已安装的技能合适。先用一个 choice 给全部技能排序，同时用三个 noul 判断提示本身；再用 choice 和逐个技能的 noul 评判前三名，低于 0.30 就不推荐。影子模式只记日志；作者用了一周，539 次推荐中只有 28 次随后调用了该技能。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · shimo4228 · `Py` · 调用点 [`scripts/jev_client.py`](https://github.com/shimo4228/jev-skill-router/blob/HEAD/scripts/jev_client.py)，2026-09-22 阅读 · ⚠ `实测后未采用`</sub>

- **[jev-skill-suggester](https://github.com/win4r/jev-skill-suggester)** — 用 Jev 做有界的已安装技能推荐，含 Python CLI。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · win4r · `Py` · 调用点 [`scripts/jev_client.py`](https://github.com/win4r/jev-skill-suggester/blob/HEAD/scripts/jev_client.py)，2026-09-22 阅读</sub>

- **[jev-tetris](https://github.com/trungdq88/jev-tetris)** — 让 Jev 实时与其他 AI 模型对战俄罗斯方块。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · trungdq88 · `JS` · 调用点 [`lib/typesafe.mjs`](https://github.com/trungdq88/jev-tetris/blob/HEAD/lib/typesafe.mjs)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[jev-tool-router](https://github.com/jackbarunz/jev-tool-router)** — 给 Codex 的 Jev 驱动 MCP 工具路由。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jackbarunz · `JS` · 调用点 [`scripts/setup-codex.mjs`](https://github.com/jackbarunz/jev-tool-router/blob/HEAD/scripts/setup-codex.mjs)，2026-09-22 阅读</sub>

- **[jev-ui-test](https://github.com/buer2233/jev-ui-test)** — 基于 jev-ultrafast 分支改造的 UI 自动化测试框架：用例以自然语言 YAML 编写并由 pytest 执行，Jev 为每一步选出操作和目标；语义断言对页面上的每条原子陈述问一个 `noul`，通过阈值留在测试代码里。作者报告每次操作决策的中位耗时为 458 毫秒。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · buer2233 · `Py` · `noul` · 调用点 [`jev_ultrafast/framework/judge.py`](https://github.com/buer2233/jev-ui-test/blob/HEAD/jev_ultrafast/framework/judge.py)，2026-10-28 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-ultrafast-mcp](https://github.com/jiawei686/jev-ultrafast-mcp)** — 把整个浏览器任务一次性交出去：决策模型在服务端驱动页面，一个流程只需一次调用，而不是每次点击一轮。基于 Chrome DevTools 协议，提供基于引用的元素表、代码检查的断言和零模型的宏回放。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · jiawei686 · `Py` · 调用点 [`jev_ultrafast_mcp/config.py`](https://github.com/jiawei686/jev-ultrafast-mcp/blob/HEAD/jev_ultrafast_mcp/config.py)，2026-09-24 阅读</sub>

- **[jev-use](https://github.com/shitianfang/jev-use)** — 一个智能体插件：把不需要文本输出的步骤交给 Jev，而不是主模型。
  <sub>`插件` · ★10+ · shitianfang · `JS` · 调用点 [`src/backends/typesafe.ts`](https://github.com/shitianfang/jev-use/blob/HEAD/src/backends/typesafe.ts)，2026-09-22 阅读</sub>

- **[Jev_Star](https://github.com/sc2musa/Jev_Star)** — 星际争霸 II 的宏观运营与微操：由 JEV 选择动作，可选配 LLM 做规划；附论文和完整的获胜对局录像。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · sc2musa · `Py` · 调用点 [`macro/sc2_rl_agent/starcraftenv_test/agent/jev_agent.py`](https://github.com/sc2musa/Jev_Star/blob/HEAD/macro/sc2_rl_agent/starcraftenv_test/agent/jev_agent.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[JevAgentHarness](https://github.com/JevAgentHarness/JevAgentHarness)** — 一个给编程智能体用的本地 OpenAI 兼容代理：每一步之前问 Jev，智能体的下一步是例行还是困难，再把它交给便宜或强的模型；可选的决策点还能预测工具、接受完成、标出卡住的智能体，或让高风险命令再过一遍。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · JevAgentHarness · `Py` · `choice` · 调用点 [`src/jevagentharness/decision.py`](https://github.com/JevAgentHarness/JevAgentHarness/blob/HEAD/src/jevagentharness/decision.py)，2026-11-27 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevalyn](https://github.com/Ray-Hughes/jevalyn)** — 给 Rails 应用的决策层：对 Jev System One API 的 Rails 原生封装。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · ray-hughes · `Rb` · 调用点 [`lib/jevalyn/configuration.rb`](https://github.com/Ray-Hughes/jevalyn/blob/HEAD/lib/jevalyn/configuration.rb)，2026-09-22 阅读</sub>

- **[Jevbridge](https://github.com/tacticodotsi/Jevbridge)** — 把 TypeSafe Jev 与任意 LLM 连起来的 ACP 与 MCP 适配器：在 Codex、Claude 等旁边提供电脑操作和带类型的决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · gamesonrblx · `TS` · 调用点 [`src/types.ts`](https://github.com/tacticodotsi/Jevbridge/blob/HEAD/src/types.ts)，2026-09-24 阅读</sub>

- **[jevcraft](https://github.com/mrubens/jevcraft)** — 从全新生存世界开始通关 Minecraft 的机器人：每一步由代码列出机器人当下真能执行的至多十五个带价格的选项（生命值和时间成本、对目标的收益、已尝试过什么），由 Jev 选出一个；另用 noul 和 score 做检查，比如建筑是否符合玩家的要求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · mrubens · `JS` · `choice` · `noul` · `score` · 调用点 [`src/typesafe.js`](https://github.com/mrubens/jevcraft/blob/HEAD/src/typesafe.js)，2026-11-07 模型阅读</sub>

- **[JevDo](https://github.com/yinhong-zhou/jevdo)** — DeepSeek Harness（DSH）的一个 Loop，由 Jev 决定每一步：运行已保存并验证过的 Action（绑定到项目的命令或脚本）、调用主模型、请求澄清或结束。主模型处理新问题，并把可复用的做法保存为 Action，留给之后的会话。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · yinhong-zhou · `TS` · `choice` · 调用点 [`src/decision.ts`](https://github.com/yinhong-zhou/jevdo/blob/HEAD/src/decision.ts)，2026-11-01 模型阅读</sub>

- **[jevgpt](https://github.com/Bewinxed/jevgpt)** — 用一个不会生成文本的模型搭的聊天机器人（自回归驱动）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bewinxed · `TS` · 调用点 [`src/jevgpt/sampler.py`](https://github.com/Bewinxed/jevgpt/blob/HEAD/src/jevgpt/sampler.py)，2026-09-22 阅读</sub>

- **[JevLight](https://github.com/usail-hkust/jevlight)** — 在 SUMO 仿真中用 Jev 控制交通信号，沿用 LLMLight 和 CoLLMLight 的约定：每个路口的排队和等待时间作为状态，用一个 choice 问题选出下一个相位；CoJevLight 还会加入相邻路口，另可记录一个关于是否拥堵的 noul。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · usail-hkust · `Py` · `choice` · `noul` · 调用点 [`jevlight/jev_client.py`](https://github.com/usail-hkust/jevlight/blob/HEAD/jevlight/jev_client.py)，2026-11-07 模型阅读 · ⚠ `无许可证`</sub>

- **[jevloop](https://github.com/zjunlp/JevLoop)** — 决策不再消耗大模型调用的智能体循环：零依赖、可离线运行。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · zjunlp · `TS` · 调用点 [`bench/compare.ts`](https://github.com/zjunlp/JevLoop/blob/HEAD/bench/compare.ts)，2026-09-22 阅读</sub>

- **[jevloop](https://github.com/parkavenue9639/jevloop)** — 由 Jev 驱动的通用智能体框架，追求更快、更低成本的执行，并内置与纯 LLM 智能体的并排对比实验。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · parkavenue9639 · `Py` · 调用点 [`backend/jevloop/decision/laya.py`](https://github.com/parkavenue9639/jevloop/blob/HEAD/backend/jevloop/decision/laya.py)，2026-11-05 模型阅读</sub>

- **[jevplayspokemon](https://github.com/anxkhn/JevPlaysPokemon)** — 让 Jev 通过 Showdown 和真实 ROM 玩第三世代宝可梦。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · anxkhn · `TS` · 调用点 [`jev.js`](https://github.com/anxkhn/JevPlaysPokemon/blob/HEAD/jev.js)，2026-09-22 阅读</sub>

- **[Jevry](https://github.com/michaelswissa/jevry)** — 一款开源桌面浏览器，可根据自然语言任务操作网站：文本模型负责规划，Jev 用 choice 从浏览器真正能执行的动作中挑选每一步（绝不生成 JavaScript 或选择器），Chromium 执行，步骤可见并可随时停止。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · michaelswissa · `TS` · `choice` · 调用点 [`desktop/jev-direct-plan.ts`](https://github.com/michaelswissa/jevry/blob/HEAD/desktop/jev-direct-plan.ts)，2026-10-24 模型阅读</sub>

- **[jevscape](https://github.com/Skyvern-AI/jevscape)** — 给 Jev 的 RuneBench harness：有界动作目录、tick 模式控制器与实时看板。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · skyvern-ai · `TS` · 调用点 [`agents/jev/jev-client.ts`](https://github.com/Skyvern-AI/jevscape/blob/HEAD/agents/jev/jev-client.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[JevScout](https://github.com/hqman/JevScout)** — 在真实公司官网上找工作的编码智能体技能：Chrome 负责看和操作，Jev 为每个链接和职位打分，宿主 LLM 从不决定点哪里。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · hqman · `Py` · 调用点 [`jev_job_hunter/jev.py`](https://github.com/hqman/JevScout/blob/HEAD/jev_job_hunter/jev.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[Jevspresso](https://github.com/statelyai/jevspresso)** — 模拟咖啡吧：由 XState 状态机描述吧台在物理上能做什么，Jev 通过 @xstate/jev 从状态机此刻接受的事件中挑选咖啡师的下一个动作。顾客用自然语言下单，你也可以弄坏设备，看 Jev 如何应对。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · statelyai · `TS` · `choice` · 调用点 [`src/lib/jev.ts`](https://github.com/statelyai/jevspresso/blob/HEAD/src/lib/jev.ts)，2026-11-01 模型阅读 · ⚠ `无许可证`</sub>

- **[jevwright](https://github.com/Ice-Hazymoon/jevwright)** — 按用户操作步骤编写的业务流程浏览器测试：Jev 在实时页面上选出每一步所指的控件，路径被记录下来，之后的运行直接回放、不再调用模型。测试是否通过由你的代码而非模型决定，依据是声明的请求、verify 回调和不变量。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · Ice-Hazymoon · `TS` · `choice` · 调用点 [`src/models.ts`](https://github.com/Ice-Hazymoon/jevwright/blob/HEAD/src/models.ts)，2026-11-03 模型阅读</sub>

- **[jot](https://github.com/runta-dev/jot)** — 第一个面向 Jev 的通用 System One 智能体。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · runta-dev · `TS` · 调用点 [`packages/jev-core/src/typesafe.ts`](https://github.com/runta-dev/jot/blob/HEAD/packages/jev-core/src/typesafe.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[laya-browser-agent](https://github.com/ChenneyZhuang/laya-browser-agent)** — 本地开源的 Jev 替代：用 Laya 做浏览器智能体决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · chenneyzhuang · `Py` · 引用文件 [`examples/diagnostics/jev_flow_h2h.py`](https://github.com/ChenneyZhuang/laya-browser-agent/blob/HEAD/examples/diagnostics/jev_flow_h2h.py)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[laya-jev-GraphRAG](https://github.com/bodepudimuneendra-netizen/ConsciousDB)** — 一个智能体式 GraphRAG 引擎，可切换 System One 决策模型（本地 Laya 或云端 Jev）。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · bodepudimuneendra-netizen · `Py` · 调用点 [`graphrag_neo4j_laya/graphrag/models/jev.py`](https://github.com/bodepudimuneendra-netizen/ConsciousDB/blob/HEAD/graphrag_neo4j_laya/graphrag/models/jev.py)，2026-09-24 阅读</sub>

- **[live-jev](https://github.com/vinilana/live-jev)** — 浏览器里的 2D 自动驾驶仿真，由 Jev 决策模型驱动。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · vinilana · `JS` · 调用点 [`server.js`](https://github.com/vinilana/live-jev/blob/HEAD/server.js)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[live-jev](https://github.com/okinaaudio/live-jev)** — 用一句简短的话（日语或英语）控制 Ableton Live。⌘⇧Space 呼出，打字或口述，完成。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · okinaaudio · `Py` · 调用点 [`daemon.py`](https://github.com/okinaaudio/live-jev/blob/HEAD/daemon.py)，2026-09-24 阅读</sub>

- **[macos-computer-use-kit](https://github.com/Sur-Cai/macos-computer-use-kit)** — 面向 macOS AI 智能体的、以辅助功能为先的电脑操作工具包，可选配 Jev（TypeSafe System One）语义护栏。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · sur-cai · `Py` · 调用点 [`src/macos_computer_use/jev.py`](https://github.com/Sur-Cai/macos-computer-use-kit/blob/HEAD/src/macos_computer_use/jev.py)，2026-09-24 阅读</sub>

- **[mario-jev](https://github.com/shantanugoel/mario-jev)** — 一个玩《超级马力欧兄弟》的原型：Jev 读取结构化的内存观测，回答关于移动与跳跃的具体问题，再由代码把答案组合成手柄按键。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · shantanugoel · `Py` · 调用点 [`src/mario_jev/policy.py`](https://github.com/shantanugoel/mario-jev/blob/HEAD/src/mario_jev/policy.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[multi-uav-jev](https://github.com/yongld/multi-uav-jev)** — 不是 Jev：一个 MuJoCo 无人机编队仿真，每架飞机的工作线程按自身角色（跟踪、拦阻、截击、支援）措辞，把关于下一个机动动作的 Jev 格式 Choice 问题发给本地 NeoHorse-Jev-4B 端点；导航、制动和间隔保持仍由确定性代码负责。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · ★10+ · yongld · `Py` · `choice` · 引用文件 [`sim/duel_tactics.py`](https://github.com/yongld/multi-uav-jev/blob/HEAD/sim/duel_tactics.py)，2026-11-05 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[OmniJev](https://github.com/shapsider/OmniJev)** — OmniJev：多模态的有限选项决策接口与 MuJoCo 具身工作台，提供轨迹回放与决策概率。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · shapsider · `Py` · 调用点 [`embodied/src/embodied_jev/policies.py`](https://github.com/shapsider/OmniJev/blob/HEAD/embodied/src/embodied_jev/policies.py)，2026-09-24 阅读</sub>

- **[omo-jev-plugin](https://github.com/brianhong-dev/omo-jev-plugin)** — 面向 OmO 和 senpi 编程智能体的插件：询问 Jev 哪个已加载的技能和下一个工具适合当前任务、最近的结果是否在重复失败、工作是否看起来已完成；在 act 模式下还会决定使用哪个模型和思考级别，以及是否拦截某个工具调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · brianhong-dev · `TS` · `noul` · `choice` · `score` · 调用点 [`src/decision.ts`](https://github.com/brianhong-dev/omo-jev-plugin/blob/HEAD/src/decision.ts)，2026-11-01 模型阅读</sub>

- **[OneVOneJev](https://github.com/emrickgarrett/OneVOneJev)** — 浏览器里的 1v1 FPS。每个决策 tick 都要判断走位、视角、瞄准、开火和跳跃。
  <sub>`开源项目` · ★10+ · `TS` · `choice` · 调用点 [`server/src/jev.ts`](https://github.com/emrickgarrett/OneVOneJev/blob/HEAD/server/src/jev.ts)，2026-09-22 阅读 · ⚠ `代码未实测` `无许可证`</sub>

- **[OpenStreetDrive](https://github.com/BrendanH18/OpenStreetDrive)** — 基于 OpenStreetMap 在真实加拿大街道上构建的驾驶模拟器，有车流、公交和行人。Jev 可以驾驶：每个时刻它以场景为状态，从 choice 问题中选出下一步动作；每次驾驶都会录下来，可以倒回去查看它为何这样选。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · brendanh18 · `Py` · `choice` · 调用点 [`jev/client.py`](https://github.com/BrendanH18/OpenStreetDrive/blob/HEAD/jev/client.py)，2026-11-07 模型阅读</sub>

- **[optim-jev](https://github.com/Oqura-ai/optim-jev)** — Claude Code 插件（也支持 Codex），包含三个向 Jev 提问的工具：jev-compacter 在压缩上下文时判断哪些过期的工具调用和输出可以丢弃，jev-router 为每个子智能体选择模型和推理强度，jev-skills 为每条提示只发送一份简短且相关的技能列表，而不是整个目录。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · Oqura-ai · `Py` · `noul` · 调用点 [`src/optim_jev/tools/jev_compacter/jev.py`](https://github.com/Oqura-ai/optim-jev/blob/HEAD/src/optim_jev/tools/jev_compacter/jev.py)，2026-10-30 模型阅读</sub>

- **[pi-heed](https://github.com/Nyarlathoteppppp/pi-heed)** — 给 pi 编程智能体的运行时约束：每个有副作用的工具调用执行前，先对照你说过的话检查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · nyarlathoteppppp · `TS` · 调用点 [`bench/jev-lab.ts`](https://github.com/Nyarlathoteppppp/pi-heed/blob/HEAD/bench/jev-lab.ts)，2026-09-22 阅读</sub>

- **[pi-jev](https://github.com/TheoOliveira/pi-jev)** — 为 Pi 编码智能体提供语义化的工具路由和带类型的 System One 决策，基于 TypeSafe Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · theooliveira · `TS` · 调用点 [`src/jev.ts`](https://github.com/TheoOliveira/pi-jev/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[pi-jev-auto-mode](https://github.com/jomatsu/pi-jev-auto-mode)** — 给 Pi 编程智能体做的自动模式：在语义层面自动批准 bash、写入和编辑类工具调用。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · jomatsu · `TS` · 调用点 [`src/jev/transport.ts`](https://github.com/jomatsu/pi-jev-auto-mode/blob/HEAD/src/jev/transport.ts)，2026-09-22 阅读</sub>

- **[playjev](https://github.com/filedcom/playjev)** — 由 Jev 与 Playwright 驱动的快速、带类型的浏览器自动化。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · filedcom · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/filedcom/playjev/blob/HEAD/src/jev/client.ts)，2026-09-24 阅读</sub>

- **[public-browser](https://github.com/Silbercue/public-browser)** — 让 Claude Code 和 Cursor 驱动 Chrome，使用你真实的浏览器配置，并称能减少 token、成本与工具调用。 <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · silbercue · `TS` · 调用点 [`examples/jev-loop.mjs`](https://github.com/Silbercue/public-browser/blob/HEAD/examples/jev-loop.mjs)，2026-09-24 阅读 · ⚠ `宣称未核实`</sub>

- **[Reflex](https://github.com/datadog-labs/reflex)** — 用于可观测性数据控制回路的 Rust 库：Datadog 指标和 Toto 预测变成类型化状态，由 Jev 以 choice 推荐一个动作（例如熔断器的 Open、Probe 或 NoChange），执行器只有在合法性检查、守卫条件和不变量都允许时才执行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · datadog-labs · `Rs` · `choice` · 调用点 [`crates/reflex-typesafe/src/lib.rs`](https://github.com/datadog-labs/reflex/blob/HEAD/crates/reflex-typesafe/src/lib.rs)，2026-11-12 模型阅读</sub>

- **[RoboDiag Harness](https://github.com/yuebit/robodiag-harness)** — 面向 ROS 2 机器人的诊断工具：由 Jev 把每个请求分为查询、诊断、操作或闲聊，并在诊断时挑选下一个只读的取证工具。代码要求诊断结束前至少有一项健康测试和一次实时测量，再由聊天模型解释证据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · yuebit · `Py` · `choice` · 调用点 [`src/robodiag_jev.py`](https://github.com/yuebit/robodiag-harness/blob/HEAD/src/robodiag_jev.py)，2026-11-01 模型阅读</sub>

- **[robojev](https://github.com/lykycy123/RoboJEV)** — 在 MuJoCo 里对 Franka Panda 做两阶段 JEV 控制。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · lykycy123 · `Py` · 调用点 [`src/jev_vla_sim/config.py`](https://github.com/lykycy123/RoboJEV/blob/HEAD/src/jev_vla_sim/config.py)，2026-09-22 阅读</sub>

- **[Sedum (npm: sedum-cli)](https://github.com/sedum-dev/sedum)** — 在 Playwright 代码旁用纯英文句子编写浏览器端到端测试。目标模式下，由 Jev 的 Choice 选出每一步操作（点击、输入、完成或受阻）及其目标；逐句步骤每句用一个 Choice；每条验证断言是两个 Noul（holds、contradicted）。动作由 Playwright 执行，阈值由代码判定。 <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · sedum-dev · `TS` · `choice` · `noul` · 调用点 [`packages/provider-typesafe/src/index.ts`](https://github.com/sedum-dev/sedum/blob/HEAD/packages/provider-typesafe/src/index.ts)，2026-09-30 阅读 · ⚠ `宣称未核实` `作者自荐`</sub>

- **[smartmoney-cub](https://github.com/myc0576/SmartMoney-Cub)** — 只读的交易日志与复盘 harness：Jev 类型化判断、智能体集成，以及一个可复现的金融基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · myc0576 · `Py` · 调用点 [`src/smartmoney_cub_harness/jev/direct.py`](https://github.com/myc0576/SmartMoney-Cub/blob/HEAD/src/smartmoney_cub_harness/jev/direct.py)，2026-09-22 阅读 · 作者结论：好坏参半（作者自述，未经本仓库复现）</sub>

- **[super-jev](https://github.com/Kevthetech143/super-jev)** — 小而可扩展的「决策到动作」harness。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · kevthetech143 · `Py` · 调用点 [`skills/super-jev/superjev.py`](https://github.com/Kevthetech143/super-jev/blob/HEAD/skills/super-jev/superjev.py)，2026-09-22 阅读</sub>

- **[System One Computer Use](https://github.com/brainstormity/system-one-computer-use)** — 根据截图操作电脑或 Android 手机的原型智能体：每一步把屏幕截图、任务和历史发给 Jev，由 Jev 选出下一步动作（点击、输入、滚动、打开网站或停止）以及要用的文本或网站，再用一个 Box 问题标出要点击的元素。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · brainstormity · `Py` · `choice` · 调用点 [`jev_agent.py`](https://github.com/brainstormity/system-one-computer-use/blob/HEAD/jev_agent.py)，2026-11-06 模型阅读</sub>

- **[trade-jev](https://github.com/justinhe16/trade-jev)** — 在 NQ 十档盘口数据上回测 Jev 作为买／卖／持有交易者的表现。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · justinhe16 · `Py` · 调用点 [`src/trade_jev/policies.py`](https://github.com/justinhe16/trade-jev/blob/HEAD/src/trade_jev/policies.py)，2026-09-22 阅读</sub>

- **[tsai-sc](https://github.com/phyous/tsai-sc)** — 通过键鼠操作一款 90 年代即时战略游戏，并记录每次动作的概率。
  <sub>`开源项目` · ★10+ · phyous · `Py` · 调用点 [`tsai_sc/typesafe.py`](https://github.com/phyous/tsai-sc/blob/HEAD/tsai_sc/typesafe.py)，2026-09-22 阅读</sub>

- **[typesafe-chess](https://github.com/TholeG/typesafe-chess)** — 双方都是 Jev 的国际象棋：每一步都是一次类型化 Choice。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · tholeg · `JS` · 调用点 [`jev-player.js`](https://github.com/TholeG/typesafe-chess/blob/HEAD/jev-player.js)，2026-09-22 阅读</sub>

- **[typesafe-jev](https://github.com/gtaras7/typesafe-jev)** — 用 Jev 筛选一整个文件夹的简历：类型化判断、可编辑的策略、免费重新打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · gtaras7 · `TS` · 调用点 [`cv-screen/src/cli.ts`](https://github.com/gtaras7/typesafe-jev/blob/HEAD/cv-screen/src/cli.ts)，2026-09-22 阅读</sub>

- **[typesafe-playground](https://github.com/kavehmz/typesafe-playground)** — 围绕 Jev 的交互式实验，从工单路由到带真实 AI 决策的 3D 驾驶仿真。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ★10+ · kavehmz · `JS` · 调用点 [`demo01/server.mjs`](https://github.com/kavehmz/typesafe-playground/blob/HEAD/demo01/server.mjs)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-skill-router](https://github.com/DECRUX9812/typesafe-skill-router)** — 给 Hermes Agent 的技能路由：在模型调用之前，指出唯一值得加载的那个技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ★10+ · decrux9812 · `Py` · 调用点 [`typesafe_router/client.py`](https://github.com/DECRUX9812/typesafe-skill-router/blob/HEAD/typesafe_router/client.py)，2026-09-22 阅读</sub>

- **[When Jev Helps and Hurts](https://github.com/0xCavaliers/Jev_Workflow)** — 论文《When Jev Helps and Hurts》的配套代码：在 OfficeQA Pro、ALFWorld 和 SpreadsheetBench 的智能体工作流中，把部分高层决策（如选择下一步动作、检查结果）交给 Jev，其余由主 LLM 完成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · 0xCavaliers · `Py` · `choice` · `noul` · 调用点 [`skillopt/model/jev_client.py`](https://github.com/0xCavaliers/Jev_Workflow/blob/HEAD/skillopt/model/jev_client.py)，2026-12-11 模型阅读</sub>

- **[windtunnel](https://github.com/nekuda-ai/WindTunnel)** — 一个 WebMCP 基准，衡量 WebMCP 与其他浏览器智能体接口的差距。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · ★10+ · nekuda-ai · `TS` · 调用点 [`experiments/jev/frozen/arms/decision-providers.mjs`](https://github.com/nekuda-ai/WindTunnel/blob/HEAD/experiments/jev/frozen/arms/decision-providers.mjs)，2026-09-22 阅读</sub>

- **[Agent Browser](https://github.com/caglarkc/agent-browser)** — 一个面向 AI 智能体的实验性浏览器执行层：通过 DOM 控件观察页面，请 Jev 从候选元素以及等待、滚动、完成和受阻中选择下一步操作，用 Lightpanda 执行并核验实际结果，高层规划则交给 LLM。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · caglarkc · `JS` · `choice` · 调用点 [`lab/src/policy.mjs`](https://github.com/caglarkc/agent-browser/blob/HEAD/lab/src/policy.mjs)，2026-12-26 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[agent-fastpath](https://github.com/abhishekswe/agent-fastpath)** — Jev MCP server：给编程智能体的决策层。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · abhishekswe · `TS` · 调用点 [`packages/provider-typesafe/src/client.ts`](https://github.com/abhishekswe/agent-fastpath/blob/HEAD/packages/provider-typesafe/src/client.ts)，2026-09-22 阅读</sub>

- **[agi-jev-containment](https://github.com/carlosedm10/agi-jev-containment)** — 本地 AI 智能体监控：链路级恶意智能体检测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · carlosedm10 · `Py` · 调用点 [`backend/app/classification/jev.py`](https://github.com/carlosedm10/agi-jev-containment/blob/HEAD/backend/app/classification/jev.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[android-jev](https://github.com/FZ2000/android-jev)** — 一个通过 adb 控制安卓手机的 MCP 工具：每一步先读取屏幕，再问 Jev 下一步的操作、目标和应用（choice），目标是否已完成，以及这一步是否后果重大、是否已获授权（noul），最后核对结果，再如实报告是否成功。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · FZ2000 · `Py` · `choice` · `noul` · 调用点 [`src/phone_control/jev.py`](https://github.com/FZ2000/android-jev/blob/HEAD/src/phone_control/jev.py)，2026-11-24 模型阅读</sub>

- **[AskAway Model](https://github.com/KeepGlide/askaway-model)** — 一个本地 MCP 服务，把 Claude Code、Claude Desktop 和 Codex 的明确选择交给 Jev：在智能体提出的方案中做一次选择，或对一批项目分类、核验、打分或排序，置信度门槛由每次查询的风险决定，并记录每次查询和回答。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · KeepGlide · `TS` · `choice` · `score` · `noul` · 调用点 [`gateway/src/providers.json`](https://github.com/KeepGlide/askaway-model/blob/HEAD/gateway/src/providers.json)，2026-12-27 模型阅读</sub>

- **[AskJev](https://github.com/ranjan2829/AskJev)** — AskJev：适用于任意网站的 Jev 自动驾驶，并对不可逆的点击加一道防护（使用 TypeSafe System One，而不是 Claude）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ranjan2829 · `TS` · 调用点 [`mcp/src/jev-client.ts`](https://github.com/ranjan2829/AskJev/blob/HEAD/mcp/src/jev-client.ts)，2026-09-24 阅读</sub>

- **[Astra + Jev: Fallout: New Vegas](https://github.com/0mis/astra-jev-new-vegas)** — 一个受监督的智能体控制器，用普通键鼠输入把《辐射：新维加斯》主线打到了结局：频繁而有边界的游戏内选择（路线、对话、VATS、装备、Pip-Boy）由 Jev 以 choice 问题做出，Astra 则搭建控制器、规划路线并修复循环。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0mis · `Py` · `choice` · 调用点 [`jev_bridge.py`](https://github.com/0mis/astra-jev-new-vegas/blob/HEAD/jev_bridge.py)，2026-11-23 模型阅读</sub>

- **[Baton](https://github.com/Gane2506/baton)** — 一个智能体编排器，借助 Claude Code 和 Codex CLI 智能体把想法变成经过审查和测试的代码：Jev 用选择题回答工作流中的每个决策点，选项恰好是允许的答案；当 Jev 失败或不确定时由规则调度器接管。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Gane2506 · `Py` · `choice` · 调用点 [`src/jev_agent/dispatch/jev.py`](https://github.com/Gane2506/baton/blob/HEAD/src/jev_agent/dispatch/jev.py)，2026-12-22 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Beat Jev](https://github.com/ojusave/beat-jev)** — 一个与 Jev 对战的点球大战游戏，有 TypeScript 和 Python 两个版本：双方轮流射门和守门，Jev 根据球的飞行轨迹决定扑向哪边或射向哪里，比赛由 Render Workflows 任务驱动，比分保存在 Render Postgres 中。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ojusave · `TS` · `choice` · 调用点 [`typescript/src/keeper.ts`](https://github.com/ojusave/beat-jev/blob/HEAD/typescript/src/keeper.ts)，2026-12-14 模型阅读</sub>

- **[bicameral](https://github.com/AbdelStark/bicameral)** — 混合式编程 harness：System 2 负责写，System 1（Jev）负责反射式动作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · abdelstark · `TS` · 调用点 [`packages/s1-runtime/src/backends/typesafe.ts`](https://github.com/AbdelStark/bicameral/blob/HEAD/packages/s1-runtime/src/backends/typesafe.ts)，2026-09-22 阅读</sub>

- **[brojev](https://github.com/barockok/brojev)** — 一个面向 Claude Code 的快速浏览器智能体，只有一个 Go 二进制文件，自带 Chrome DevTools Protocol 引擎：它的 run 命令把浏览器子任务交给一个循环，由 Jev 在一次请求里选出下一步操作及其目标，再由 brojev 执行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · barockok · `Go` · `choice` · 调用点 [`internal/jev/jev.go`](https://github.com/barockok/brojev/blob/HEAD/internal/jev/jev.go)，2026-12-12 模型阅读</sub>

- **[Browser Use with Jev](https://github.com/garry-schuette/browser-use-with-jev)** — 让 Jev 用选择题挑选下一个具体的浏览器操作，由宿主智能体负责生成、恢复和最终核验：默认在 Codex 侧边栏的内置浏览器中运行，也可通过 Python SDK 配合 Browser Use 引擎使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · garry-schuette · `JS` · `choice` · 调用点 [`skills/browser-use-with-jev/sidebar-client.mjs`](https://github.com/garry-schuette/browser-use-with-jev/blob/HEAD/skills/browser-use-with-jev/sidebar-client.mjs)，2026-12-19 模型阅读</sub>

- **[browser-use-olympics](https://github.com/eriestra/browser-use-olympics)** — 浏览器操作奥运会：一个提示、五个项目、一块秒表。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · eriestra · `TS` · 调用点 [`almond-fastloop.mjs`](https://github.com/eriestra/browser-use-olympics/blob/HEAD/almond-fastloop.mjs)，2026-09-22 阅读</sub>

- **[casse-brique-typesafe](https://github.com/Para-FR/casse-brique-typesafe)** — 一个 Next.js 打砖块游戏，球拍由 Jev 实时控制。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · para-fr · `TS` · 调用点 [`src/app/api/paddle/route.ts`](https://github.com/Para-FR/casse-brique-typesafe/blob/HEAD/src/app/api/paddle/route.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Chess with Jev](https://github.com/cwdx/chess-with-jev)** — 一个浏览器象棋和 Chess960 游戏：由代码算出每步合法走法的相关事实，Jev 每回合在所有合法走法中用一个选择题挑出一步，并说明其计划，请求经 Vercel AI Gateway 发送，TypeSafe API 为备用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cwdx · `TS` · `choice` · 调用点 [`packages/chess/src/jev-move.ts`](https://github.com/cwdx/chess-with-jev/blob/HEAD/packages/chess/src/jev-move.ts)，2026-12-09 模型阅读</sub>

- **[ChessWithJev](https://github.com/iamvineeth23/ChessWithJev)** — 一款桌面国际象棋应用，用来检验 Jev 在国际象棋决策上的水平：Jev 从合法着法中选出自己的一步，与人类、Stockfish、随机走子或另一个 Jev 的对局可与 Stockfish 分析对比，并导出为 PGN。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · iamvineeth23 · `Py` · `choice` · 调用点 [`src/game/controller.py`](https://github.com/iamvineeth23/ChessWithJev/blob/HEAD/src/game/controller.py)，2027-01-02 模型阅读</sub>

- **[CloakBrowser Agent](https://github.com/CloakHQ/CloakBrowser-Agent)** — 浏览器智能体：每一步都由 Jev 在一次请求里决定，用 choice 选择操作，并为每种可能的操作再用 choice 选出目标元素，由 CloakBrowser 隐身 Chromium 以类人的方式执行；可作为 MCP 服务器、CLI 或库使用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · CloakHQ · `Py` · `choice` · 调用点 [`cloak_agent/model.py`](https://github.com/CloakHQ/CloakBrowser-Agent/blob/HEAD/cloak_agent/model.py)，2026-11-11 模型阅读</sub>

- **[ComfyUI-Jev](https://github.com/hndrr/ComfyUI-Jev)** — ComfyUI 自定义节点：Jev Interpret 在候选里做选择、判断条件、给文本打分、从文本中挑出数值（choice、noul、score）；Jev Skill Choice 为请求挑选本地 SKILL.md 技能；结果再传给其他节点。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hndrr · `Py` · `choice` · `noul` · `score` · 调用点 [`api.py`](https://github.com/hndrr/ComfyUI-Jev/blob/HEAD/api.py)，2026-11-13 模型阅读</sub>

- **[computer-use-jev](https://github.com/paulsmith/computer-use-jev)** — 以 Jev 为决策者的 macOS computer use。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · paulsmith · `Go` · 调用点 [`typesafe/client.go`](https://github.com/paulsmith/computer-use-jev/blob/HEAD/typesafe/client.go)，2026-09-22 阅读</sub>

- **[Convoy](https://github.com/gokulnair2001/Convoy)** — 一个面向 iOS、Android 和 Web 的语义化端到端测试工具：你用自然语言描述每一步，它把实时无障碍树整理成元素表，询问 Jev 哪个控件符合意图并点击，再用同样方式检查预期结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gokulnair2001 · `TS` · `choice` · `noul` · `score` · 调用点 [`src/jev/client.ts`](https://github.com/gokulnair2001/Convoy/blob/HEAD/src/jev/client.ts)，2026-12-18 模型阅读</sub>

- **[Decisium](https://github.com/andletenkov/decisium)** — 用 Playwright 在真实浏览器里执行 Gherkin 测试步骤。每一轮它在一次请求里问 Jev 下一步操作哪个元素、怎么操作（两个 choice），以及这一步是否已完成（noul）；通过与否由代码判定，CI 回放录制结果，不再调用模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · andletenkov · `TS` · `choice` · `noul` · 调用点 [`src/model-decider.ts`](https://github.com/andletenkov/decisium/blob/HEAD/src/model-decider.ts)，2026-11-17 模型阅读</sub>

- **[deepseek-harness-jev-pre-compaction](https://github.com/wjw66/deepseek-harness-jev-pre-compaction)** — 给 DeepSeek Harness 的压缩前顾问，在标准压缩流程之前运行。 <sub>(机翻)</sub>
  <sub>`开源项目` · wjw66 · `TS` · 调用点 [`src/jev/protocol.ts`](https://github.com/wjw66/deepseek-harness-jev-pre-compaction/blob/HEAD/src/jev/protocol.ts)，2026-09-22 阅读</sub>

- **[Dev Orchestrator](https://github.com/petercr/jev-orchestrator)** — 一个小型 Node 和 TypeScript 实验，检验决策模型能否为编程智能体选择下一步：它检查仓库，把精简状态连同是非题和一个行动选择题发给 Jev，套用固定阈值，打印结果并记录 JSONL 轨迹。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · petercr · `TS` · `noul` · `choice` · 调用点 [`src/ai/native.ts`](https://github.com/petercr/jev-orchestrator/blob/HEAD/src/ai/native.ts)，2026-12-23 模型阅读</sub>

- **[Doom in Claude Code](https://github.com/abelardodiaz/doom-in-claude-code)** — 在 Claude Code 面板里玩 Doom（ViZDoom 加 Freedoom）的机器人。Jev 每秒约 2.5 次看屏幕，用 choice 选择去追哪个目标和采用什么战术，并用 noul 回答是否有立即危险、要不要开战；行走、瞄准和战斗由代码完成，Claude 负责规划关卡并解说。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · abelardodiaz · `Py` · `choice` · `noul` · 调用点 [`bridge/jev_pilot.py`](https://github.com/abelardodiaz/doom-in-claude-code/blob/HEAD/bridge/jev_pilot.py)，2026-11-21 模型阅读</sub>

- **[DoomSat](https://github.com/doom-satellite/doomsat)** — Doom 作为航天器载荷运行在一套飞行软件栈之后，Jev 是地面上的驾驶员：每半秒它给每个方向和前方危险打分，并选择一个目标，地面再把这个意图上传；Claude 复盘每一次尝试。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · doom-satellite · `Py` · `score` · `choice` · 调用点 [`ground/providers.py`](https://github.com/doom-satellite/doomsat/blob/HEAD/ground/providers.py)，2026-11-25 模型阅读 · ⚠ `无许可证`</sub>

- **[Doppio](https://github.com/bigai-nlco/doppio)** — 一个 macOS 全双工语音智能体，边说边听，并在你的应用里操作。Jev 结合截图，从屏幕上的候选项（或「无」）中选出下一步桌面操作，判断请求要达成什么，并放行或拒绝有风险的输入；Jev 不确定时由推理大模型裁决。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · bigai-nlco · `Py` · `choice` · 调用点 [`doppio/providers/choices.py`](https://github.com/bigai-nlco/doppio/blob/HEAD/doppio/providers/choices.py)，2026-12-31 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[dsh-agent-dispatch](https://github.com/fan56/dsh-agent-dispatch)** — 一个 DeepSeek dsh 智能体宿主插件：在某轮对话到达模型之前，先向 Jev 询问一次这项工作是否应委派、委派给哪个已注册智能体，只有判断超过阈值时才附加一段简短建议。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · fan56 · `TS` · `choice` · `noul` · 调用点 [`src/index.ts`](https://github.com/fan56/dsh-agent-dispatch/blob/HEAD/src/index.ts)，2026-12-30 模型阅读</sub>

- **[dsh-jev-prune](https://github.com/yangyu666/dsh-jev-prune)** — 给 DeepSeek Harness 的 Jev 判定式上下文压缩：语义化的工具结果裁剪。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · yangyu666 · `JS` · 调用点 [`src/jev.js`](https://github.com/yangyu666/dsh-jev-prune/blob/HEAD/src/jev.js)，2026-09-22 阅读</sub>

- **[dsh-jev-verify](https://github.com/xienda/dsh-jev-verify)** — 给 DeepSeek Harness 的 Jev 决策工具与实时验证基准。 <sub>(项目旧自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · xienda · `JS` · 调用点 [`lib/index.js`](https://github.com/xienda/dsh-jev-verify/blob/HEAD/lib/index.js)，2026-09-22 阅读</sub>

- **[ego-jev-ultrafast](https://github.com/shikaizhong-design/ego-jev-ultrafast)** — Jev 驱动你的轻量浏览器：每步一次类型化选择请求，单文件零依赖。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · shikaizhong-design · `JS` · 调用点 [`jego.js`](https://github.com/shikaizhong-design/ego-jev-ultrafast/blob/HEAD/jego.js)，2026-09-22 阅读</sub>

- **[Example: speculative fan-out](https://github.com/kydlikebtc/awesome-jev/blob/main/examples/03-fan-out/main.py)** — 一次问清操作本身、以及每个可能操作各自的目标 —— 于是浏览器的一步永远不需要第二次往返。
  <sub>`代码片段` · `Py` · `choice` · `noul` · 调用点 [`examples/03-fan-out/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/03-fan-out/main.py)，2026-09-22 阅读 · ⚠ `代码未实测`</sub>

- **[Example: tool selection with a none option](https://github.com/kydlikebtc/awesome-jev/blob/main/examples/04-tool-selection/main.py)** — 把「选哪个工具」的 choice 和「到底需不需要工具」的 noul 配对使用 —— 因为这是两个不同的问题。
  <sub>`代码片段` · `Py` · `choice` · `noul` · 调用点 [`examples/04-tool-selection/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/04-tool-selection/main.py)，2026-09-22 阅读 · ⚠ `代码未实测`</sub>

- **[fast-compaction-dsh](https://github.com/kolawong/fast-compaction-dsh)** — 给 DeepSeek Harness 的判定式上下文压缩，取代有损的 LLM 摘要。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kolawong · `TS` · 调用点 [`src/jev.ts`](https://github.com/kolawong/fast-compaction-dsh/blob/HEAD/src/jev.ts)，2026-09-22 阅读</sub>

- **[FlightBench](https://github.com/AlperKartkaya/FlightBench)** — 基于 JSBSim 的降落模拟器和基准测试，面向决策模型、LLM 和传统控制器。它的 Jev 控制器每秒两次发送飞机状态，提出四个 choice（副翼、升降舵、方向舵、油门各一个），再把每个标签映射为固定指令。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · AlperKartkaya · `Py` · `choice` · 调用点 [`flightbench/controllers.py`](https://github.com/AlperKartkaya/FlightBench/blob/HEAD/flightbench/controllers.py)，2026-11-16 模型阅读</sub>

- **[Flutter × Jev](https://github.com/chyiiiiiiiiiiii/flutter-jev)** — 用 Jev 驱动 Flutter 应用的实测实验：智能体循环读取屏幕，问 Jev 下一步该做什么并执行，需要输入的文字由 LLM 撰写，并在速度、成本和界面改名后的稳健性上与纯 LLM 智能体对比。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · chyiiiiiiiiiiii · `Py` · `choice` · 调用点 [`runner/jev.py`](https://github.com/chyiiiiiiiiiiii/flutter-jev/blob/HEAD/runner/jev.py)，2026-12-14 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Games (productowner.ro)](https://github.com/productowner-ro/games)** — 一组用 Claude 构建的浏览器游戏，由 Jev 替玩家做决定，包括俄罗斯方块、国际象棋和一款类大富翁游戏。Cloudflare Worker 在每日调用上限内把各游戏的请求转发给 Jev，并记录对局。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · productowner-ro · `JS` · `choice` · `noul` · 调用点 [`worker/src/index.js`](https://github.com/productowner-ro/games/blob/HEAD/worker/src/index.js)，2026-12-13 模型阅读</sub>

- **[gg-friggin-ez](https://github.com/ItisShikhar/gg-friggin-ez)** — 给 Node.js 的快速多语言脏话与毒性筛查器。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · itisshikhar · `TS` · 调用点 [`demo/js/models.js`](https://github.com/ItisShikhar/gg-friggin-ez/blob/HEAD/demo/js/models.js)，2026-09-22 阅读</sub>

- **[Gomoku × Jev AI](https://github.com/fanweiya/gomoku-jev)** — 一款 3D 棋盘上的五子棋游戏，可由 Jev 选择白方的落子：代码处理必须的封堵和必胜着，Jev 从给定的候选点中选出下一步。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fanweiya · `TS` · `choice` · 调用点 [`functions/api/jev.ts`](https://github.com/fanweiya/gomoku-jev/blob/HEAD/functions/api/jev.ts)，2026-12-30 模型阅读</sub>

- **[HarnessJevBench](https://github.com/agentscope-ai/HarnessJevBench)** — 一个包含 29 个场景、325 项任务的基准，测试 Jev 类决策模型如何处理智能体框架中的决策点，例如选择工具，或利用运行时状态、工具返回和执行约束；任何 /v1/systemone 端点都可参评。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · agentscope-ai · `Py` · `choice` · 调用点 [`evaluation/inference.py`](https://github.com/agentscope-ai/HarnessJevBench/blob/HEAD/evaluation/inference.py)，2026-12-25 模型阅读</sub>

- **[heist-one](https://github.com/AbdelStark/heist-one)** — 可观测的浏览器潜行游戏：Jev 做类型化的守卫判断，确定性代码掌管世界规则。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · abdelstark · `TS` · 调用点 [`apps/server/src/jev.ts`](https://github.com/AbdelStark/heist-one/blob/HEAD/apps/server/src/jev.ts)，2026-09-22 阅读</sub>

- **[hermes-jev](https://github.com/DoGMaTiiC/hermes-jev)** — 两个 Hermes Agent 插件：jev-judge 在 terminal、write_file 和 patch 调用前把关，问 Jev 这次调用是否具破坏性、是否外泄数据（noul）以及影响多大（score）；jev-skill-router 在模型调用前问 Jev 哪一个技能值得加载（choice）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · DoGMaTiiC · `Py` · `noul` · `score` · `choice` · 调用点 [`plugins/jev-judge/jev.py`](https://github.com/DoGMaTiiC/hermes-jev/blob/HEAD/plugins/jev-judge/jev.py)，2026-11-15 模型阅读 · ⚠ `无许可证`</sub>

- **[Home Assistant TypeSafe Integration](https://github.com/allenporter/home-assistant-typesafe)** — 一个 Home Assistant 对话集成，用 Jev 处理语音和文字指令：根据类型化回答而非生成文本，对每句话的意图分类、解析目标实体并控制设备。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · allenporter · `Py` · `choice` · `noul` · `score` · 调用点 [`custom_components/typesafe/client.py`](https://github.com/allenporter/home-assistant-typesafe/blob/HEAD/custom_components/typesafe/client.py)，2026-12-25 模型阅读</sub>

- **[hsom](https://github.com/gi-dellav/hsom)** — 一个严格白名单的执行框架，运行由 Jev 选出的 shell 命令：沿着 environment.toml 定义的决策树，Jev 依次选出命令、子命令、参数和路径槽（选择题和是非题）；只读操作直接运行，写入或破坏性操作需要确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · gi-dellav · `Py` · `choice` · `noul` · 调用点 [`src/hsom/questions.py`](https://github.com/gi-dellav/hsom/blob/HEAD/src/hsom/questions.py)，2026-11-28 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[IronBee Express](https://github.com/ironbee-ai/ironbee-express)** — 一个由目标驱动、并会复查运行结果的浏览器智能体：每一步都是 Jev 在页面提供的控件、选项和值之间做一次 choice，模型输出不会变成选择器；运行结束后，Jev 根据最终页面、API 响应和后端日志判断目标是否达成以及失败原因。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ironbee-ai · `TS` · `choice` · 调用点 [`src/engine/jev.ts`](https://github.com/ironbee-ai/ironbee-express/blob/HEAD/src/engine/jev.ts)，2026-12-31 模型阅读</sub>

- **[jet](https://github.com/arczhi/jet)** — 原生面向 TypeSafe（Jev）的编码智能体，基于递归式 LLM 上下文分解，配有原生 macOS 客户端。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · arczhi · `Py` · 调用点 [`src/jet/providers/typesafe_judge.py`](https://github.com/arczhi/jet/blob/HEAD/src/jet/providers/typesafe_judge.py)，2026-09-24 阅读</sub>

- **[Jev + Graphify](https://github.com/gupolicarpo/jev-graphify)** — 一个面向编程智能体的 MCP 服务器：Graphify 在本地把代码聚类，Jev 为当前请求挑出智能体需要的模块、文件、记忆或技能，让智能体只读这些内容，而不必通读整个项目。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · gupolicarpo · `JS` · `choice` · `noul` · 调用点 [`src/jev.mjs`](https://github.com/gupolicarpo/jev-graphify/blob/HEAD/src/jev.mjs)，2026-12-20 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[JEV / Mesa de missão LUS-222](https://github.com/igrejaborabora/lus222-jev-challenge)** — 一个葡萄牙语的飞行演示，场景在波尔图上空：访客可以把飞机交给 Jev，它读取代码算好的分类文字（航线、高度、按钟点方位描述的威胁），选择任务动作和飞行意图，以 score 给出紧急程度和天气风险，并以 noul 判断跑道、燃油是否足够以及是否继续飞行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · igrejaborabora · `JS` · `choice` · `noul` · `score` · 调用点 [`api/jev.js`](https://github.com/igrejaborabora/lus222-jev-challenge/blob/HEAD/api/jev.js)，2026-11-25 模型阅读</sub>

- **[Jev 2048 Selenium Player](https://github.com/ammirosoh/jev-2048-selenium)** — 用 Selenium 在浏览器里玩 2048：先由期望最大搜索为合法走法打分，再把棋盘和搜索依据交给 Jev，用一个 choice 选出下一步，两者的概率分布按 Jev 的置信度融合。另有一种模式完全由 Jev 决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ammirosoh · `Py` · `choice` · 调用点 [`src/jev2048/jev.py`](https://github.com/ammirosoh/jev-2048-selenium/blob/HEAD/src/jev2048/jev.py)，2026-11-20 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev AI Skill](https://github.com/King4s/Jev-AI-Skill)** — 一个技能加一个 MCP 服务器，供 Claude Code、Codex 和 Hermes 使用。它的 Gate 工具问 Jev：某个事件是否真的需要智能体，证据能关闭哪些审查发现，走哪条路线（choice），工作是否完成、是否要问主人（noul）。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · King4s · `Py` · `choice` · `noul` · 调用点 [`jev_mcp.py`](https://github.com/King4s/Jev-AI-Skill/blob/HEAD/jev_mcp.py)，2026-11-14 模型阅读</sub>

- **[Jev Ants (Streamlit)](https://github.com/gkvoelkl/python-streamlit-jev-ant)** — 一个用 Streamlit 实现的蚁群模拟：每只蚂蚁都询问 Jev 下一步该做什么，从可选动作中选择；你作为蚁后，只能用自然语言下达命令来干预；附带八个步骤的教程。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · gkvoelkl · `Py` · `choice` · 调用点 [`anhang/app_mit_planke.py`](https://github.com/gkvoelkl/python-streamlit-jev-ant/blob/HEAD/anhang/app_mit_planke.py)，2026-12-29 模型阅读</sub>

- **[Jev Arena](https://github.com/Eliot5566/jev-arena)** — 一款实时机器人对战游戏：你用英文写下战斗者的策略，由 System One 模型每秒多次驾驶它；每一帧都询问 Jev 选择哪个动作和目标、是否需要反应。可通过拉取请求加入天梯。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Eliot5566 · `JS` · `choice` · `noul` · 调用点 [`src/brains/systemone.js`](https://github.com/Eliot5566/jev-arena/blob/HEAD/src/brains/systemone.js)，2026-12-16 模型阅读</sub>

- **[Jev Civilizations](https://github.com/JonesSteven/jev_civilization)** — 一款带在线演示的小型策略游戏：四个部落自主生活，你只能改变环境。每回合 Jev 用 choice 从真正合法的行动中为每个部落选一个，普通的游戏引擎计算结果，检查器会显示 Jev 收到了哪些信息。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jonessteven · `TS` · `choice` · 调用点 [`scripts/probe-jev.ts`](https://github.com/JonesSteven/jev_civilization/blob/HEAD/scripts/probe-jev.ts)，2026-10-24 模型阅读</sub>

- **[Jev Claude Router (DarkisuSu)](https://github.com/DarkisuSu/Jev-Claude-Router)** — 一个 Claude Code 插件，在每条新提示时询问 Jev 哪些本地技能合适、该用哪个 Claude 模型和推理强度。模型路由默认是演练模式，只报告选择，等用户开启后才真正切换。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · DarkisuSu · `TS` · `noul` · `choice` · `score` · 调用点 [`plugins/jev-router/hooks/questions.ts`](https://github.com/DarkisuSu/Jev-Claude-Router/blob/HEAD/plugins/jev-router/hooks/questions.ts)，2026-12-13 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev Doom](https://github.com/olivier-motium/jev-doom)** — 一个由 Jev 驱动的 Freedoom 玩家：每次决策都针对一份完整战术清单提出选择题（哪个能推进、哪个能避开致命危险、哪个有证据支持、最终选哪个），有弹丸逼近时还会问如何闪避；仪表盘显示概率、延迟和成本。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · olivier-motium · `Py` · `choice` · 调用点 [`jevdoom/core/tactics.py`](https://github.com/olivier-motium/jev-doom/blob/HEAD/jevdoom/core/tactics.py)，2026-12-02 模型阅读</sub>

- **[Jev Filter](https://github.com/apixly-ai/jev-filter)** — 一个面向代理工具结果的语义过滤器：它问 Jev 哪些搜索结果、代码符号和日志行与任务相关，只让精简的类型化证据进入代理上下文；对简短的浏览器或桌面目标，还问下一步该用哪个已观察到的控件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · apixly-ai · `Py` · `choice` · `noul` · 调用点 [`src/jev_context/provider.py`](https://github.com/apixly-ai/jev-filter/blob/HEAD/src/jev_context/provider.py)，2026-12-07 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[Jev Harness (Apixly)](https://github.com/apixly-ai/jev-harness)** — 运行由另一个 AI 为开放目标编写的任务脚本：脚本定义工具、参数提供方和完成检查，每一步 Jev 读取目标、新状态和历史，选出下一个工具及参数，拿不准时选择复核。由代码执行这一步并检查是否完成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · apixly-ai · `Py` · `choice` · 调用点 [`src/apixly_jev_harness/backend.py`](https://github.com/apixly-ai/jev-harness/blob/HEAD/src/apixly_jev_harness/backend.py)，2026-11-22 模型阅读</sub>

- **[Jev Orchestration](https://github.com/gkrtjd99/Jev_Orchestration)** — 在主智能体向子智能体委派任务时触发的 Claude Code 和 Codex 钩子：Jev 选出子智能体应使用哪个已确认的模型配置和推理强度，以及应获得哪些技能，让每个子智能体只拿到所需技能。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · gkrtjd99 · `JS` · `choice` · `noul` · 调用点 [`orchestration/src/jev.mjs`](https://github.com/gkrtjd99/Jev_Orchestration/blob/HEAD/orchestration/src/jev.mjs)，2027-01-02 模型阅读</sub>

- **[JEV Orchestrator](https://github.com/hiyoku/jev-orc)** — Claude Code 插件，让每次 Agent 派生都先经过 Jev：两个 score（任务有多难、需要多少推理）和若干 noul（是否要改文件、跑 shell 命令、上网、查库文档或用浏览器）决定子智能体的模型、推理强度和工具配置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hiyoku · `TS` · `score` · `noul` · 调用点 [`src/jev/client.ts`](https://github.com/hiyoku/jev-orc/blob/HEAD/src/jev/client.ts)，2026-11-13 模型阅读</sub>

- **[Jev Play Games](https://github.com/Ege-BULUT/jev-play-games)** — 一个让 Jev 现场玩浏览器游戏的网页：每个回合由服务器列出合法走法及其后果，经 Vercel AI Gateway 用 AI SDK 问 Jev 一道选择题，并在游戏旁显示每种走法的概率；只有有人观看时才调用 Jev。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · Ege-BULUT · `TS` · `choice` · 调用点 [`src/lib/jev.ts`](https://github.com/Ege-BULUT/jev-play-games/blob/HEAD/src/lib/jev.ts)，2026-12-01 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev plays Factorio](https://github.com/kgaspard/jev-factorio)** — 只看截图玩 Factorio，目标是做出 10 个红色科技包。每一步它把截图或特写发给 Jev，问资源或信息面板是否可见（noul）、在哪里（Box）、在哪个方向以及绕哪条路或从哪一侧下手（choice），再由代码按键。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kgaspard · `Py` · `noul` · `choice` · 调用点 [`jev_factorio/brain.py`](https://github.com/kgaspard/jev-factorio/blob/HEAD/jev_factorio/brain.py)，2026-11-16 模型阅读 · ⚠ `无许可证`</sub>

- **[Jev plays Vampire Survivors](https://github.com/oldmoldycake/jev_vampire_survivors)** — 一个 BepInEx mod 加一个 Python「大脑」，让 Jev 玩 Steam 上的正版游戏：每个决定都是用平实英语提出的 choice，包括选角色、选关卡、每次升级选什么，以及每秒四次选择行走方向；另有实时面板显示每个答案。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · oldmoldycake · `Py` · `choice` · 调用点 [`brain/jev_vs/jev_client.py`](https://github.com/oldmoldycake/jev_vampire_survivors/blob/HEAD/brain/jev_vs/jev_client.py)，2026-11-11 模型阅读</sub>

- **[Jev Router](https://github.com/AIAnytime/Jev-Router)** — OpenAI 兼容的路由器：在一次调用里问 Jev 哪个候选模型适合这个请求（choice）、请求有多难（score）、是否需要前沿模型（noul）以及任务类型（choice），可选再问护栏类 noul 和哪些工具相关；然后由策略引擎选定模型。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · AIAnytime · `Py` · `choice` · `score` · `noul` · 调用点 [`jev_router/engine/jev_client.py`](https://github.com/AIAnytime/Jev-Router/blob/HEAD/jev_router/engine/jev_client.py)，2026-11-13 模型阅读</sub>

- **[Jev Skill Router](https://github.com/kelasdev/jev-skill-router)** — 一个 OpenCode 插件，让 Jev 从已索引的技能中至多挑选一个 SKILL.md 注入主模型的系统提示，分两次带闸门的决策调用：是非题判断相关性，再在技能中做选择。没有合适的或出现任何失败时，什么也不注入。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kelasdev · `TS` · `choice` · `noul` · 调用点 [`src/jev.ts`](https://github.com/kelasdev/jev-skill-router/blob/HEAD/src/jev.ts)，2026-12-16 模型阅读</sub>

- **[Jev Skills](https://github.com/n23eos/jev-skills)** — 供 Claude Code 和 Codex 使用的十四个技能，每个技能里 Jev 只做一个有界的 choice：读哪个已装技能、用哪个已配置模型、先看哪个文件、测试或组件，或者下一步用哪个方案、工具或评审动作。具体工作仍由编程智能体完成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · n23eos · `Py` · `choice` · 调用点 [`src/jev_skills/core.py`](https://github.com/n23eos/jev-skills/blob/HEAD/src/jev_skills/core.py)，2026-11-13 模型阅读</sub>

- **[Jev skills for Claude Code, Codex, Cursor and Grok](https://github.com/aitofy-dev/jev-awesome-skills)** — 一个面向编程智能体的 Jev 技能 npm 包，基于同一个客户端：由 Jev 判断是继续、询问用户还是停下，并用同样的判断来选技能、拦截命令、核实说法、分拣记录或审查 diff。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · aitofy-dev · `TS` · `choice` · `noul` · `score` · 调用点 [`src/defaults.ts`](https://github.com/aitofy-dev/jev-awesome-skills/blob/HEAD/src/defaults.ts)，2026-12-12 模型阅读</sub>

- **[Jev Skills Market](https://github.com/kangshifu1/jev-skills-market)** — 一个面向自动化、软件测试、金融研究和语音助手的技能市场，以可安装的技能形式组织；其助手入口询问 Jev 哪项已登记技能能直接服务于某个任务，普通聊天则选择无。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kangshifu1 · `JS` · `choice` · 调用点 [`plugins/jev-assistant/skills/jev-assistant/scripts/router.mjs`](https://github.com/kangshifu1/jev-skills-market/blob/HEAD/plugins/jev-assistant/skills/jev-assistant/scripts/router.mjs)，2026-12-28 模型阅读</sub>

- **[Jev 棋馆 (gomoku)](https://github.com/tripodxu/board-games)** — 一个五子棋对弈网站，由 Jev 走子，支持自由规则和连珠禁手规则，另有本地 Rapfi WASM 引擎作为对手；一个带 D1 的 Cloudflare Worker 保存棋谱、实验归档、跨对局统计和排行榜。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tripodxu · `TS` · `choice` · `score` · `noul` · 调用点 [`src/core/jev/client.ts`](https://github.com/tripodxu/board-games/blob/HEAD/src/core/jev/client.ts)，2026-12-22 模型阅读</sub>

- **[jev-2048](https://github.com/ARCJ137442/jev-2048)** — 带插桩的 2048 网页实验：每一步都是一次 Jev Choice。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · arcj137442 · `TS` · 调用点 [`src/client/api.ts`](https://github.com/ARCJ137442/jev-2048/blob/HEAD/src/client/api.ts)，2026-09-22 阅读</sub>

- **[jev-A-share-trader](https://github.com/Eric-Zhou-0302/jev-A-share-trader)** — 由 Jev 驱动的中国 A 股技术分析工作台，支持 AKShare/Tushare、市场扫描以及买入/持有/卖出建议。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · eric-zhou-0302 · `Py` · 调用点 [`src/jev_trader/jev.py`](https://github.com/Eric-Zhou-0302/jev-A-share-trader/blob/HEAD/src/jev_trader/jev.py)，2026-09-24 阅读</sub>

- **[jev-agent-design-with-topk-logits-choices](https://github.com/6Mikao9/jev-native-agent-with-extended-options)** — 一个原生面向 Jev 的智能体系统研究设计：工具集成、推测性参数提议、外部辅助 logits 等。 <sub>(机翻)</sub>
  <sub>`开源项目` · 6mikao9 · `Py` · 调用点 [`benchmarks/benchmark_jev_latency_breakdown.py`](https://github.com/6Mikao9/jev-native-agent-with-extended-options/blob/HEAD/benchmarks/benchmark_jev_latency_breakdown.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-agent-hooks](https://github.com/onlyjq04/jev-agent-hooks)** — 在 Claude Code、Codex 和 pi 中为每条提示推荐技能的钩子。Jev 先从全部技能中挑选（choice），并用 noul 判断这一轮是否需要执行操作；再结合 SKILL.md 正文从前三名中挑选，每个配一个是否契合的 noul；超过 0.7 时钩子会点名该技能。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · onlyjq04 · `JS` · `choice` · `noul` · 调用点 [`hooks/jev-skill-suggest.mjs`](https://github.com/onlyjq04/jev-agent-hooks/blob/HEAD/hooks/jev-skill-suggest.mjs)，2026-11-18 模型阅读</sub>

- **[jev-agent-skill](https://github.com/yuyang2230/jev-agent-skill)** — 给 AI 智能体的免费类型化判断：把分类／筛查／打分／校验卸载给 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · yuyang2230 · `Py` · 调用点 [`jev.py`](https://github.com/yuyang2230/jev-agent-skill/blob/HEAD/jev.py)，2026-09-22 阅读</sub>

- **[jev-arena-nanojev](https://github.com/liao96312/jev-arena-nanojev)** — 完全本地的 NanoJev 网格决策游戏实验场，支持中文界面与多关卡。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · liao96312 · `Py` · 调用点 [`nanojev_adapter/typesafe_client.py`](https://github.com/liao96312/jev-arena-nanojev/blob/HEAD/nanojev_adapter/typesafe_client.py)，2026-09-22 阅读</sub>

- **[jev-behavior-study](https://github.com/RINNECODER/jev-behavior-study)** — 独立的 Jev 1.13.0 行为研究：报告、受控提示实验、原始结果与离线验证。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rinnecoder · `Py` · 调用点 [`behavior_study.py`](https://github.com/RINNECODER/jev-behavior-study/blob/HEAD/behavior_study.py)，2026-09-22 阅读</sub>

- **[jev-browse](https://github.com/0x7067/jev-browse)** — 以 Jev（TypeSafe）作为决策模型的浏览器自动化。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · 0x7067 · `JS` · 调用点 [`bundled/cli.mjs`](https://github.com/0x7067/jev-browse/blob/HEAD/bundled/cli.mjs)，2026-09-24 阅读</sub>

- **[jev-browser](https://github.com/dennisonbertram/jev-browser)** — 一个操作网页浏览器的 TypeScript 库：它把页面读成带编号的控件表，在一次请求中问 Jev 该执行哪种操作、每种操作该作用于哪个控件；另由一个小型聊天模型撰写字段文本并规划任务步骤。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dennisonbertram · `TS` · `choice` · 调用点 [`src/decide.ts`](https://github.com/dennisonbertram/jev-browser/blob/HEAD/src/decide.ts)，2026-12-02 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-browser](https://github.com/KesavanKing/jev-browser)** — 本地浏览器自动化界面：用 TypeSafe Jev 选择有界的页面操作，只在需要填写字段时才调用文本模型。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kesavanking · `Py` · 调用点 [`jev_browser/model.py`](https://github.com/KesavanKing/jev-browser/blob/HEAD/jev_browser/model.py)，2026-09-24 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jev-browser](https://github.com/MahmoudAdelbghany/jev-browser)** — 由 Jev 驱动、面向 LLM 智能体的浏览器 MCP——约 300 毫秒一次决策，循环中不消耗 LLM token，附与 Playwright MCP 的对比基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · mahmoudadelbghany · `JS` · 调用点 [`src/jev.mjs`](https://github.com/MahmoudAdelbghany/jev-browser/blob/HEAD/src/jev.mjs)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-browser](https://github.com/vinilana/jev-browser)** — 一个混合式浏览器框架：OpenRouter 上的 LLM 把目标拆成可验证的子目标，Jev 选择每一个动作和表单字段，LLM 只在字段需要填写文字时才出场，Playwright 负责执行。 <sub>(机翻)</sub>
  <sub>`开源项目` · vinilana · `TS` · 调用点 [`src/infrastructure/models/jev.ts`](https://github.com/vinilana/jev-browser/blob/HEAD/src/infrastructure/models/jev.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-browser (anandrajaram21)](https://github.com/anandrajaram21/jev-browser)** — 一个用于复现缺陷报告的浏览器智能体：由 agent-browser 负责点击和输入，每个决定都交给 Jev，例如下一步操作和缺陷是否复现，另由经 OpenRouter 调用的文本模型把报告整理成目标、起始网址和检查项。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · anandrajaram21 · `TS` · `choice` · `noul` · `score` · 调用点 [`src/cli.ts`](https://github.com/anandrajaram21/jev-browser/blob/HEAD/src/cli.ts)，2026-12-14 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-browser-control](https://github.com/nexibeo/jev-browser-control)** — 让编程智能体控制你自己的 Chrome：扩展加 MCP server。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · nexibeo · `JS` · 调用点 [`extension/lib/provider.js`](https://github.com/nexibeo/jev-browser-control/blob/HEAD/extension/lib/provider.js)，2026-09-22 阅读</sub>

- **[jev-browser-local](https://github.com/rorshopping/jev-browser-local)** — 在完全本地的 JEV 式决策引擎上运行 jev-browser（不使用云 API），附显存保护和实测基准。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · rorshopping · `Py` · 引用文件 [`jev-browser-fork/dist/provider.js`](https://github.com/rorshopping/jev-browser-local/blob/HEAD/jev-browser-fork/dist/provider.js)，2026-09-24 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[jev-browser-pilot](https://github.com/aidil2105/jev-browser-pilot)** — 给浏览器与桌面自动化的有界决策层：只做决策的模型负责选择。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · aidil2105 · `Py` · 调用点 [`src/jev_pilot/providers/jev.py`](https://github.com/aidil2105/jev-browser-pilot/blob/HEAD/src/jev_pilot/providers/jev.py)，2026-09-22 阅读</sub>

- **[jev-browser-qa](https://github.com/jonymusky/jev-browser-qa)** — 一个由 Playwright 操作浏览器、由 Jev 做判断的浏览器测试工具：自然语言断言问 Jev 页面是否呈现了预期结果，自愈定位器问哪个控件符合描述，目标驱动的循环则问下一步该点哪个控件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jonymusky · `TS` · `noul` · `choice` · 调用点 [`src/jev/client.ts`](https://github.com/jonymusky/jev-browser-qa/blob/HEAD/src/jev/client.ts)，2026-12-06 模型阅读</sub>

- **[jev-browser-skill](https://github.com/zurfyx/jev-browser-skill)** — 让约 100 毫秒的 Jev 决策模型驱动你的浏览器 —— 给 Claude Code 和 Codex 的即插即用技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · zurfyx · `JS` · 调用点 [`scripts/jev.mjs`](https://github.com/zurfyx/jev-browser-skill/blob/HEAD/scripts/jev.mjs)，2026-09-22 阅读</sub>

- **[jev-browser-skill](https://github.com/ChenYCL/jev-browser-skill)** — 为编码智能体提供浏览器与电脑操作，由 TypeSafe Jev 驱动：来自 System One 模型的校准判断。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · chenycl · `JS` · 调用点 [`skills/jev-browser/lib/typesafe.mjs`](https://github.com/ChenYCL/jev-browser-skill/blob/HEAD/skills/jev-browser/lib/typesafe.mjs)，2026-09-24 阅读</sub>

- **[jev-browser-use (imanshu03)](https://github.com/imanshu03/jev-browser-use)** — 根据自然语言指令自动操作浏览器：由 Jev 选择每一次点击、要填的字段和答案，代码在执行前检查置信度、风险和页面是否最新。它提供命令行、Claude Code 与 Codex 插件、可自我修复的抓取器，以及由 Jev 录制一次、之后由代码回放的 YAML 网页测试。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · imanshu03 · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/core/src/jev.ts`](https://github.com/imanshu03/jev-browser-use/blob/HEAD/packages/core/src/jev.ts)，2026-12-13 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-browser-wingman](https://github.com/coderexpert123/jev-browser-wingman)** — 在真实、已登录的 Chromium 里接手智能体浏览器操作的 MCP 服务器：每一步由 Jev 用 choice 选出动作类型、元素、填写的值或按键，并用 noul 判断目标是否已完成、是否受阻、是否要求登录、下一步是否会做出无法撤销的提交；拿不准时把这一步交回给智能体。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · coderexpert123 · `TS` · `choice` · `noul` · 调用点 [`src/core/questions.ts`](https://github.com/coderexpert123/jev-browser-wingman/blob/HEAD/src/core/questions.ts)，2026-11-09 模型阅读</sub>

- **[Jev-BUA](https://github.com/AkshayReddyGujjula/Jev-BUA)** — 一个拥有索引化动作空间的浏览器智能体：给定一个目标后，请 Jev 选出下一步操作以及要操作的页面元素，只有在操作为输入文字时才调用小型 LLM 编写文本；它也能用简单英语描述来测试网页应用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · AkshayReddyGujjula · `Py` · `choice` · `noul` · 调用点 [`AgentJevUltraFast/model.py`](https://github.com/AkshayReddyGujjula/Jev-BUA/blob/HEAD/AgentJevUltraFast/model.py)，2026-12-27 模型阅读</sub>

- **[jev-builder](https://github.com/collapseindex/jev-builder)** — 构建 Jev 请求的网页表单：选模板、填空、复制代码。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · collapseindex · `JS` · 调用点 [`jev-builder-core.js`](https://github.com/collapseindex/jev-builder/blob/HEAD/jev-builder-core.js)，2026-09-22 阅读</sub>

- **[jev-certify](https://github.com/nikkoxgonzales/jev-certify)** — 给 Jev 的有限样本保证：用保形风险控制把校准概率转成可证的约束。 <sub>(机翻)</sub>
  <sub>`基准测试` · nikkoxgonzales · `Py` · 调用点 [`jev_certify/analysis.py`](https://github.com/nikkoxgonzales/jev-certify/blob/HEAD/jev_certify/analysis.py)，2026-09-22 阅读</sub>

- **[jev-codex-pilot](https://github.com/Charlyhno-eng/jev-codex-pilot)** — 带 JEV 模型路由、上下文优化与看板自动化的 Codex 覆盖层。 <sub>(机翻)</sub>
  <sub>`插件` · charlyhno-eng · `TS` · `choice` · `score` · `noul` · 调用点 [`src/core/hooks/jev-client.ts`](https://github.com/Charlyhno-eng/jev-codex-pilot/blob/HEAD/src/core/hooks/jev-client.ts)，2026-09-24 阅读</sub>

- **[jev-compaction](https://github.com/picaye/jev-compaction)** — 从不做摘要的 Hermes 会话上下文压缩：每次工具调用都被打分。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · picaye · `JS` · 调用点 [`hermes-compact.mjs`](https://github.com/picaye/jev-compaction/blob/HEAD/hermes-compact.mjs)，2026-09-22 阅读</sub>

- **[jev-connect4](https://github.com/hazlema/jev-connect4)** — 四子棋：Jev 对人，或 Jev 对 Jev。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hazlema · `TS` · 调用点 [`src/jev-client.ts`](https://github.com/hazlema/jev-connect4/blob/HEAD/src/jev-client.ts)，2026-09-24 阅读</sub>

- **[jev-decision-benchmarks](https://github.com/baibizhe/jev-decision-benchmarks)** — JEV 在 MetaTool、When2Call 与 BFCL V4 上的决策基准结果，附双语表格和可复现报告。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · baibizhe · `Py` · 调用点 [`scripts/build_tables.py`](https://github.com/baibizhe/jev-decision-benchmarks/blob/HEAD/scripts/build_tables.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-demofast](https://github.com/q3learners/jev-demofast)** — 把一句话变成带旁白的产品演示视频。LLM 写脚本、规划路线；驱动真实浏览器时，由 Cloudflare Workers AI 上的 Jev 选出每个要点击的元素（choice）并回答是非检查（noul），每次约四分之一秒。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · q3learners · `Py` · `choice` · `noul` · 调用点 [`src/jev_demofast/cloudflare.py`](https://github.com/q3learners/jev-demofast/blob/HEAD/src/jev_demofast/cloudflare.py)，2026-11-17 模型阅读 · ⚠ `需第三方密钥`</sub>

- **[jev-demos](https://github.com/mani-aiml/jev-demos)** — 作者系列视频背后的演示：在所引的演示里，Jev 为每个候选查询回答一个 noul，决定客服智能体要取哪些记录，然后由 Claude 一次性写出回答；其他演示让 Jev 与 Laya 给 500 条 AI 写的回答打分，并测试把 Jev 用作复核关卡时能否被提示注入攻破。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`教程` · mani-aiml · `Py` · `noul` · 调用点 [`jev-fetches-claude-writes/agent_jev_first.py`](https://github.com/mani-aiml/jev-demos/blob/HEAD/jev-fetches-claude-writes/agent_jev_first.py)，2026-11-08 模型阅读</sub>

- **[jev-dom](https://github.com/eralabs-ai/jev-dom)** — 让 Jev 通过 DOM 操作任意网页：读取页面上的控件后，由 Jev 用选择题挑出要用的控件并填好参数；jev-webmcp-extension 做的是同样的事，但只适用于提供 WebMCP 工具的网站。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · eralabs-ai · `JS` · `choice` · `noul` · 调用点 [`src/jev.js`](https://github.com/eralabs-ai/jev-dom/blob/HEAD/src/jev.js)，2026-12-20 模型阅读</sub>

- **[jev-flappy-bird](https://github.com/hosseintoussi/jev-flappy-bird)** — TypeSafe Jev 模型玩 Flappy Bird 的实时演示，每次只决定一件事：扇翅还是等待。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · hosseintoussi · `TS` · 调用点 [`server/jev.ts`](https://github.com/hosseintoussi/jev-flappy-bird/blob/HEAD/server/jev.ts)，2026-09-24 阅读</sub>

- **[jev-for-engineers](https://github.com/Foadsf/jev-for-engineers)** — 八个最小可运行示例：把 Jev 用在机械与电气工程场景。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · foadsf · `Py` · 调用点 [`jev.py`](https://github.com/Foadsf/jev-for-engineers/blob/HEAD/jev.py)，2026-09-22 阅读</sub>

- **[jev-frontend-qa](https://github.com/Nainish-Rai/jev-frontend-qa)** — 证据驱动的前端 QA，构建在 Jev Ultrafast 与浏览器 harness 之上。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · nainish-rai · `Py` · 调用点 [`src/jev_frontend_qa/core/model_client.py`](https://github.com/Nainish-Rai/jev-frontend-qa/blob/HEAD/src/jev_frontend_qa/core/model_client.py)，2026-09-22 阅读</sub>

- **[jev-grand-prix](https://github.com/enoyola/jev-grand-prix)** — 一个 F1 赛车游戏：Jev 选择赛车线与踏板，并逐条赛道学习。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · enoyola · `JS` · 调用点 [`server.py`](https://github.com/enoyola/jev-grand-prix/blob/HEAD/server.py)，2026-09-22 阅读</sub>

- **[jev-harness](https://github.com/Talya1412/jev-harness)** — 十四个软件包，把 Jev 接入代理框架（Oh My Pi、Pi、Claude Code 和任意 MCP 客户端）、GitHub Actions、命令行工具和 VS Code 扩展，核心是 23 种模式：破坏性命令拦截、技能和思考力度路由、工具挑选、排序、注入检查和步骤校验。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Talya1412 · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/core/src/patterns.ts`](https://github.com/Talya1412/jev-harness/blob/HEAD/packages/core/src/patterns.ts)，2026-12-02 模型阅读 · ⚠ `厂商自报数据` `已归档`</sub>

- **[jev-harness-router](https://github.com/JoacoMarc/jev-harness-router)** — 面向智能体框架的逐轮路由器：一次约 350 毫秒的 Jev 调用选出模型档位、推理力度、工具与技能，并有硬性兜底。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · joacomarc · `TS` · 调用点 [`src/jev.ts`](https://github.com/JoacoMarc/jev-harness-router/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[jev-helper](https://github.com/ra2web/jev-helper)** — 接管浏览器即时战略游戏《王二火大》（WannaFire）正在进行的对局的 Chrome 和 Edge 扩展：每次请求发送战况和最多八个决策组，例如造什么、守哪里、用什么进攻，Jev 用 choice 为每组挑出一个合法选项，由扩展执行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ra2web · `JS` · `choice` · 调用点 [`src/shared.mjs`](https://github.com/ra2web/jev-helper/blob/HEAD/src/shared.mjs)，2026-11-09 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-in-codex](https://github.com/teempai/jev-in-codex)** — 通过 MCP 为 Codex 提供由 Jev 驱动的工具与技能选择、上下文搜索和输出分诊。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · teempai · `TS` · 调用点 [`src/labelling.ts`](https://github.com/teempai/jev-in-codex/blob/HEAD/src/labelling.ts)，2026-09-24 阅读</sub>

- **[jev-lab](https://github.com/jammaru/jev-lab)** — 100 个 AI NPC 住在一个小镇里：Jev 选择下一步动作，世界自己写故事。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jammaru · `TS` · 调用点 [`apps/shogi-server/src/jev.ts`](https://github.com/jammaru/jev-lab/blob/HEAD/apps/shogi-server/src/jev.ts)，2026-09-22 阅读</sub>

- **[jev-layer](https://github.com/typakon4/jev-layer)** — 可移植的 System-1 决策层，面向智能体 harness，含宿主自控路由、凭据与回放。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · typakon4 · `JS` · 调用点 [`src/providers/typesafe.mjs`](https://github.com/typakon4/jev-layer/blob/HEAD/src/providers/typesafe.mjs)，2026-09-22 阅读</sub>

- **[jev-life](https://github.com/ARCJ137442/jev-life)** — 生命棋 × Jev：一款实验性游戏——写一套新规则，然后看决策模型来下。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · arcj137442 · `TS` · 调用点 [`src/client/api.ts`](https://github.com/ARCJ137442/jev-life/blob/HEAD/src/client/api.ts)，2026-09-24 阅读</sub>

- **[jev-llm-router-benchmark](https://github.com/erendikmenn/jev-llm-router-benchmark)** — 以基准驱动的 Jev 路由器与评判者，服务于成本可控的 LLM 编程流程。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · erendikmenn · `Py` · 调用点 [`src/jev_router/providers/review.py`](https://github.com/erendikmenn/jev-llm-router-benchmark/blob/HEAD/src/jev_router/providers/review.py)，2026-09-22 阅读</sub>

- **[jev-mahjong-bench](https://github.com/hamakyo/jev-mahjong-bench)** — 立直麻将基准与四人对局框架：Jev 用选择题从封闭的合法打牌集合中挑出一张，在相同局面和完整对局中，与另外两家决策 API、通用 LLM、带置信度门控的混合方案以及 Mortal 引擎比较。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · hamakyo · `TS` · `choice` · 调用点 [`src/agents/jev.ts`](https://github.com/hamakyo/jev-mahjong-bench/blob/HEAD/src/agents/jev.ts)，2026-12-19 模型阅读</sub>

- **[jev-market-reflex](https://github.com/zzsong1023/jev-market-reflex)** — 用 TypeSafe AI Jev 在实时加密市场上做快速的类型化决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · zzsong1023 · `TS` · 调用点 [`src/jev.ts`](https://github.com/zzsong1023/jev-market-reflex/blob/HEAD/src/jev.ts)，2026-09-24 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-max](https://github.com/saloni-garg/jev-max)** — 浏览器智能体：每一步用一次 Jev 请求选出操作（choice），并在同一次调用中为每种可能的操作从元素表中选出目标，元素表可深入 shadow root 和 iframe。智能体停止前，另用一个 Jev noul 确认目标已经达成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · saloni-garg · `Py` · `choice` · `noul` · 调用点 [`jev_max/model.py`](https://github.com/saloni-garg/jev-max/blob/HEAD/jev_max/model.py)，2026-11-20 模型阅读</sub>

- **[jev-mcp](https://github.com/Afloat16/jev-mcp)** — 一个 MCP 服务，把 Jev 作为只读的第二意见提供给编码代理：四个工具分别让 Jev 在预设方案中挑选、路由到某个工具或子系统、把变更风险从低到严重打分，以及按阈值回答是非题，最终决定仍由宿主模型做出。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Afloat16 · `TS` · `choice` · `score` · `noul` · 调用点 [`src/index.ts`](https://github.com/Afloat16/jev-mcp/blob/HEAD/src/index.ts)，2026-12-07 模型阅读</sub>

- **[jev-mcp-router](https://github.com/ini8labs/jev-mcp-router)** — 位于智能体和 MCP 服务器之间的 MCP 网关：每次请求它在一次调用里对每个服务器、每个工具各问 Jev 一个 noul，LLM 只看到 Jev 说“是”的那几个工具，而不是全部工具 schema。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ini8labs · `Py` · `noul` · 调用点 [`jevmcp/jev.py`](https://github.com/ini8labs/jev-mcp-router/blob/HEAD/jevmcp/jev.py)，2026-11-16 模型阅读 · ⚠ `仅一次提交` `厂商自报数据`</sub>

- **[jev-model-tokengate](https://github.com/Thanh-Mathieu95/jev-model-tokengate)** — OpenAI 兼容代理，夹在你的 LLM 与用户之间，逐窗口评估输出。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · thanh-mathieu95 · `JS` · 调用点 [`evaluator.js`](https://github.com/Thanh-Mathieu95/jev-model-tokengate/blob/HEAD/evaluator.js)，2026-09-22 阅读</sub>

- **[jev-oncall](https://github.com/mingleiw/jev-oncall)** — 值班工具：Jev 分诊每条生产告警（用 noul 判断是否需要处理，给出严重度 score，用 choice 选团队和重复项）；在根因分析基准里，由 Jev 选择下一项诊断检查和证据支持的假设，由代码控制预算。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · mingleiw · `Py` · `noul` · `score` · `choice` · 调用点 [`triage.py`](https://github.com/mingleiw/jev-oncall/blob/HEAD/triage.py)，2026-11-10 模型阅读</sub>

- **[jev-physical-ai](https://github.com/robokrunch/jev-physical-ai)** — 把 Jev 用在机器人、机群与边缘硬件上 —— 附真实实测数字。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · robokrunch · `Py` · 调用点 [`code/demo-a.py`](https://github.com/robokrunch/jev-physical-ai/blob/HEAD/code/demo-a.py)，2026-09-22 阅读</sub>

- **[jev-play-ping-pong](https://github.com/Icohen007/jev-play-ping-pong)** — 让 Jev 实时玩浏览器乒乓球：结构化遥测与类型化决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · icohen007 · `JS` · 调用点 [`src/typesafe.mjs`](https://github.com/Icohen007/jev-play-ping-pong/blob/HEAD/src/typesafe.mjs)，2026-09-22 阅读</sub>

- **[jev-playground](https://github.com/hegargarcia/jev-playground)** — 在状态明确、合法动作清晰的游戏里，把 Jev 与其他评估模型做对比：规则和状态转移由代码掌控，每个模型选择下一步动作，结果可测量。 <sub>(机翻)</sub>
  <sub>`基准测试` · hegargarcia · `TS` · 调用点 [`src/app/api/connect-four/move/route.ts`](https://github.com/hegargarcia/jev-playground/blob/HEAD/src/app/api/connect-four/move/route.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-plays](https://github.com/mansicer/jev-plays)** — 由 System One 模型玩 Craftax，LLM 负责设定目标：同一张地图上的五种智能体，从 Jev 直接操作原始动作到 LLM 控制每一步，用记录下来的对局进行比较。 <sub>(机翻)</sub>
  <sub>`基准测试` · mansicer · `Py` · 调用点 [`craftax_agent/jev_policy.py`](https://github.com/mansicer/jev-plays/blob/HEAD/craftax_agent/jev_policy.py)，2026-09-24 阅读</sub>

- **[jev-plays-pokemon](https://github.com/milanboers/jev-plays-pokemon)** — 用 Jev 玩《宝可梦红》。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · milanboers · `Py` · 调用点 [`jev_plays_pokemon/agent.py`](https://github.com/milanboers/jev-plays-pokemon/blob/HEAD/jev_plays_pokemon/agent.py)，2026-09-22 阅读</sub>

- **[jev-plays-pokemon-red](https://github.com/valentynkit/jev-plays-pokemon-red)** — 在 PyBoy 上玩《宝可梦 红》：路线和算术交给代码，Jev 在分叉点约 100 毫秒做出选择，校准是实测的而不是假设的。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · valentynkit · `Py` · 调用点 [`src/jpp/policy.py`](https://github.com/valentynkit/jev-plays-pokemon-red/blob/HEAD/src/jpp/policy.py)，2026-09-24 阅读</sub>

- **[jev-poke (Let Jev Play Pokemon)](https://github.com/fangzipei/let-jev-play-pokemon)** — 一个打 Pokemon Showdown 双打的机器人：在选队预览、每个回合和每次被迫换人时，它通过 OpenRouter 的决策 API 为每个位置问 Jev 一道选择题，选项是当前合法的行动，state 里带着本局经过和战术注解；Jev 出错时退回本地规则。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fangzipei · `TS` · `choice` · 调用点 [`src/decide/turn.ts`](https://github.com/fangzipei/let-jev-play-pokemon/blob/HEAD/src/decide/turn.ts)，2026-12-01 模型阅读</sub>

- **[jev-pong](https://github.com/ably-labs/jev-pong)** — 一个每次模型决策球才走一步的乒乓游戏：Jev 对阵多个 LLM，经由 Vercel AI Gateway。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ably-labs · `TS` · 调用点 [`lib/compare/compare-models.ts`](https://github.com/ably-labs/jev-pong/blob/HEAD/lib/compare/compare-models.ts)，2026-09-24 阅读</sub>

- **[jev-quant](https://github.com/itsadrianxv/jev-quant)** — 一个 C++ 期货交易练手项目：把订单簿、持仓、账户和风控限额发给 Jev，提出两个 choice：做多还是做空的倾向，以及在 1–5 分钟的持有期内开仓、平仓还是持有。它通过 SimNow 和 CTP SDK 交易模拟的上期所期货。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · itsadrianxv · `C++` · `choice` · 调用点 [`src/trading/strategy/jev_http_client.cpp`](https://github.com/itsadrianxv/jev-quant/blob/HEAD/src/trading/strategy/jev_http_client.cpp)，2026-11-21 模型阅读</sub>

- **[jev-ra](https://github.com/brnyxx/jev-ra)** — 给编程智能体的浏览器操作，号称比 browser-use 快 3–5 倍：每一步由 Jev 决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · brnyxx · `Py` · 调用点 [`jev_ra/config.py`](https://github.com/brnyxx/jev-ra/blob/HEAD/jev_ra/config.py)，2026-09-22 阅读</sub>

- **[jev-reach](https://github.com/rashedInt32/jev-reach)** — 在 chrome-devtools-mcp 之上加一个工具：reach 把浏览器带到你想查看的位置，由 Jev 用选择题挑选每一步的元素和操作，并检查是否已达目标、遇到登录墙或不可逆步骤，让智能体在那里只调用一次 devtools，而不是每次点击都调用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · rashedInt32 · `TS` · `choice` · `noul` · 调用点 [`src/jev.ts`](https://github.com/rashedInt32/jev-reach/blob/HEAD/src/jev.ts)，2026-12-20 模型阅读</sub>

- **[jev-robotics-demo](https://github.com/FazalAAli/jev-robotics-demo)** — Jev 对比某大模型：在 MuJoCo 里驾驶仿真机械臂。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · fazalaali · `Py` · 调用点 [`jev_agent.py`](https://github.com/FazalAAli/jev-robotics-demo/blob/HEAD/jev_agent.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jev-router (Hoppin-Sorter)](https://github.com/Hoppin-Sorter/jev-router)** — 一个提示钩子，在每次提示前问 Jev：任务有多难、涉及什么主题、需要什么输出，以及你的哪项技能适用，然后由代码选择模型（在有依据时选用主题专长模型），并可选地设定推理强度。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · Hoppin-Sorter · `TS` · `choice` · `noul` · 调用点 [`lib/jev-router.ts`](https://github.com/Hoppin-Sorter/jev-router/blob/HEAD/lib/jev-router.ts)，2026-12-09 模型阅读</sub>

- **[jev-routing](https://github.com/nekowasabi/jev-routing)** — 给多个编程智能体的 Go 版 Jev harness，不依赖 npx，也不是 MCP server。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · nekowasabi · `Go` · 调用点 [`internal/jev/jev.go`](https://github.com/nekowasabi/jev-routing/blob/HEAD/internal/jev/jev.go)，2026-09-22 阅读 · ⚠ `已归档`</sub>

- **[jev-skill-router](https://github.com/himomohi/jev-skill-router)** — 把技能目录放在主 LLM 上下文之外：Jev 通过一个只读 MCP 工具挑选相关技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · himomohi · `Py` · 调用点 [`src/jev_skill_router/jev.py`](https://github.com/himomohi/jev-skill-router/blob/HEAD/src/jev_skill_router/jev.py)，2026-09-24 阅读</sub>

- **[jev-skill-scout](https://github.com/karanb192/jev-skill-scout)** — 找出 Claude Code 本该加载你的某个技能却没有加载的那些回合，由 TypeSafe 的 Jev 判断。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · karanb192 · `JS` · 调用点 [`lib/scout.js`](https://github.com/karanb192/jev-skill-scout/blob/HEAD/lib/scout.js)，2026-09-24 阅读</sub>

- **[jev-skill-suggestion](https://github.com/audichuang/jev-skill-suggestion)** — Claude Code mod：由 Jev 为每条提示最多挑选一个技能并附上其 SKILL.md。几个 noul 闸门先判断提示是否带有技能能处理的任务，再用一个带 none 选项的 choice 给技能排序，并复核短名单是否合适；其余技能仍可加载。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · audichuang · `TS` · `noul` · `choice` · 调用点 [`hooks/policy.ts`](https://github.com/audichuang/jev-skill-suggestion/blob/HEAD/hooks/policy.ts)，2026-12-17 模型阅读</sub>

- **[jev-skills](https://github.com/eran-broder/jev-skills)** — 没有“上下文税”的技能：Claude Code 与 Codex 插件，由 TypeSafe 的 Jev 在每一轮决定模型需要哪些技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · eran-broder · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/eran-broder/jev-skills/blob/HEAD/src/jev/client.ts)，2026-09-24 阅读</sub>

- **[jev-snake](https://github.com/lalitsonawane/jev-snake)** — 一个每一步都由 System One 实时选择的贪吃蛇自动游戏：Jev 从合法走法中选出下一个方向，还可为每个走法打分并选出两步预判方向；对比模式会让另一个 System One 提供方并排运行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lalitsonawane · `TS` · `choice` · `score` · 调用点 [`src/lib/systemone.ts`](https://github.com/lalitsonawane/jev-snake/blob/HEAD/src/lib/systemone.ts)，2026-12-06 模型阅读 · ⚠ `无许可证`</sub>

- **[jev-starter](https://github.com/hamakyo/jev-starter)** — 基于 Jev 的类型化、策略驱动决策工作流：置信路由、回退与评测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · hamakyo · `TS` · 调用点 [`src/providers/jev-provider.ts`](https://github.com/hamakyo/jev-starter/blob/HEAD/src/providers/jev-provider.ts)，2026-09-22 阅读</sub>

- **[jev-t-rex-runner](https://github.com/joshlarsen/jev-t-rex-runner)** — 由 Jev 模型来玩 Chrome 恐龙小游戏。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · joshlarsen · `JS` · 调用点 [`server/decision-service.mjs`](https://github.com/joshlarsen/jev-t-rex-runner/blob/HEAD/server/decision-service.mjs)，2026-09-22 阅读</sub>

- **[jev-table-tennis](https://github.com/LiuHao-1443/jev-table-tennis)** — 与 TypeSafe 的 Jev（System One）打乒乓球。右侧球拍的每一次移动都是实时的模型决策，没有本地预测。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · liuhao-1443 · `Py` · 调用点 [`jev_eval_compare.py`](https://github.com/LiuHao-1443/jev-table-tennis/blob/HEAD/jev_eval_compare.py)，2026-09-24 阅读</sub>

- **[jev-tetris](https://github.com/MachineLearning-Nerd/jev-tetris)** — 一个可视化的 TypeSafe 演示：由 Jev 选择经过校验的俄罗斯方块落点。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · machinelearning-nerd · `Py` · 调用点 [`courtroom.py`](https://github.com/MachineLearning-Nerd/jev-tetris/blob/HEAD/courtroom.py)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[jev-tetris](https://github.com/thelau/jev-tetris)** — 由判断模型来玩的俄罗斯方块：代码找出方块所有可能的落点，并把每一种写成一句话，交给 JEV 选择。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · thelau · `JS` · 调用点 [`src/jev.js`](https://github.com/thelau/jev-tetris/blob/HEAD/src/jev.js)，2026-09-24 阅读</sub>

- **[jev-tool-search](https://github.com/kachar/jev-tool-search)** — 为 LLM 智能体挑选正确工具的基准：Jev 收到一个 choice，选项是候选工具，在 LiveMCPBench 的 525 个真实 MCP 工具上与 BM25、Voyage 嵌入和重排模型对比；另有一个实验性搜索引擎，先用嵌入筛出候选再由 Jev 决定。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · kachar · `TS` · `choice` · 调用点 [`src/jev.ts`](https://github.com/kachar/jev-tool-search/blob/HEAD/src/jev.ts)，2026-11-20 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jev-turbo](https://github.com/sightmap/jev-turbo)** — 由 Jev 驱动的语义化浏览器操作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · sightmap · `Go` · 调用点 [`explore/jev.go`](https://github.com/sightmap/jev-turbo/blob/HEAD/explore/jev.go)，2026-09-22 阅读</sub>

- **[jev-voice-control](https://github.com/chris-wozniczek/jev-voice-control)** — 用语音控制 Mac：语音 → Jev 类型化决策 → macOS 自动化。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · chris-wozniczek · `Swift` · 调用点 [`Sources/JevVoice/Agent/JevStepPlanner.swift`](https://github.com/chris-wozniczek/jev-voice-control/blob/HEAD/Sources/JevVoice/Agent/JevStepPlanner.swift)，2026-09-22 阅读</sub>

- **[jev-windows-voice](https://github.com/mstf-svndk/jev-windows-voice)** — 用土耳其语或英语自然对话来控制 Windows 10/11 电脑：结合 OpenAI Realtime、本地 Whisper、Jev 与 UI Automation。 <sub>(机翻)</sub>
  <sub>`开源项目` · mstf-svndk · `JS` · 调用点 [`src/jev.js`](https://github.com/mstf-svndk/jev-windows-voice/blob/HEAD/src/jev.js)，2026-09-24 阅读</sub>

- **[jev-zork](https://github.com/Resadan-dev/jev-zork)** — Jev（TypeSafe System One）玩《魔域》：每一步在 Jericho 给出的合法动作中做一次 Choice，并显示其置信度。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · resadan-dev · `Py` · 调用点 [`src/jev_zork/judges.py`](https://github.com/Resadan-dev/jev-zork/blob/HEAD/src/jev_zork/judges.py)，2026-09-24 阅读</sub>

- **[jev2048](https://github.com/erhanmeydan/jev2048)** — TypeSafe 的 Jev 决策模型在一个真实的在线 2048 网站上玩游戏：每一步一次 API 调用，只需一个 key。 <sub>(机翻)</sub>
  <sub>`开源项目` · erhanmeydan · `Py` · 调用点 [`jev2048/model.py`](https://github.com/erhanmeydan/jev2048/blob/HEAD/jev2048/model.py)，2026-09-24 阅读</sub>

- **[jevaluate](https://github.com/ElshinQ/jevaluate)** — 先评估再信任：实战笔记、可运行脚本与一个 agent 技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · elshinq · `JS` · 调用点 [`scripts/jev.mjs`](https://github.com/ElshinQ/jevaluate/blob/HEAD/scripts/jev.mjs)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[jevarena](https://github.com/raihankhan-rk/jevarena)** — JevArena：两个 Jev 智能体在仅可点击的浏览器游戏里对决。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · raihankhan-rk · `TS` · 调用点 [`lib/server/jev.ts`](https://github.com/raihankhan-rk/jevarena/blob/HEAD/lib/server/jev.ts)，2026-09-22 阅读</sub>

- **[jevball](https://github.com/atarikcaliskan/jevball)** — 22 个 Jev 模型，一颗球：一场 3D 足球赛，每名球员都是一个独立的 Jev（TypeSafe AI System One）决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · atarikcaliskan · `JS` · 调用点 [`server/jev.js`](https://github.com/atarikcaliskan/jevball/blob/HEAD/server/jev.js)，2026-09-24 阅读</sub>

- **[jevcumber](https://github.com/RubyBrewsday/jevcumber)** — 只写 .feature 文件就能写 Cucumber 测试：无需步骤定义，由 Jev（TypeSafe AI）解析每一个 Gherkin 步骤。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · rubybrewsday · `TS` · 调用点 [`src/resolver.ts`](https://github.com/RubyBrewsday/jevcumber/blob/HEAD/src/resolver.ts)，2026-09-24 阅读</sub>

- **[JevDive](https://github.com/DrGekoz/JevDive)** — 一个通过 CUA Driver 由决策模型驱动的 Windows 桌面智能体：它读取屏幕，由决策模型选择朝用户所说目标迈进的下一次点击、按键或其他动作，并以 LLM 作为视觉规划器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · DrGekoz · `Py` · `choice` · 调用点 [`src/jevdive/decision/typesafe.py`](https://github.com/DrGekoz/JevDive/blob/HEAD/src/jevdive/decision/typesafe.py)，2027-01-02 模型阅读</sub>

- **[jevdrive](https://github.com/awesamarth/jevdrive)** — 面向智能体的 macOS 电脑操作工具，提供 CLI 和 MCP 服务器：智能体给出目标，Jev 从每题最多 250 个无障碍树候选项中选出每一步 GUI 操作或交还控制权；推测性的后续选择放在同一请求里，最后再用一个 choice 判断目标是否达成。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · awesamarth · `TS` · `choice` · 调用点 [`src/decide/jev.ts`](https://github.com/awesamarth/jevdrive/blob/HEAD/src/decide/jev.ts)，2026-12-31 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevdroid](https://github.com/antiyro/jevdroid)** — 用 Jev 通过 ADB 控制 Android 的类型化 Python 框架。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · antiyro · `Py` · 调用点 [`src/jevdroid/providers/http.py`](https://github.com/antiyro/jevdroid/blob/HEAD/src/jevdroid/providers/http.py)，2026-09-22 阅读</sub>

- **[JevEmon](https://github.com/daniel4x/jevemon)** — 让 Jev 走完 Pokémon FireRed ROM：每一段路，代码从内存读出地图并列出所有可去的地方（门、下一条道路、宝可梦中心），战斗中则列出招式，然后问 Jev 一个 choice 选择行动，再由代码操作模拟器。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · daniel4x · `Py` · `choice` · 调用点 [`jevemon/decisions.py`](https://github.com/daniel4x/jevemon/blob/HEAD/jevemon/decisions.py)，2026-11-16 模型阅读</sub>

- **[jevex](https://github.com/jvsteiner/jevex)** — 一个最小化的智能体：由 Jev 主导循环，LangChain 聊天模型只负责填写参数和最终回复；背后是三个本地 MCP 服务器、十二个可用工具。 <sub>(机翻)</sub>
  <sub>`开源项目` · jvsteiner · `Py` · 调用点 [`src/jevex/benchmark.py`](https://github.com/jvsteiner/jevex/blob/HEAD/src/jevex/benchmark.py)，2026-09-24 阅读</sub>

- **[jevman](https://github.com/joch/jevman)** — 由决策模型驱动的吃豆人：每到一个路口，Jev 用 choice 选出吃豆人（或幽灵）的下一个方向，概率直接画在棋盘上；可以看它玩、和它对战，或让不同模型互相对抗，还有一个比较哪个模型玩得最好的排行榜。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · joch · `TS` · `choice` · 调用点 [`server/jev.ts`](https://github.com/joch/jevman/blob/HEAD/server/jev.ts)，2026-11-10 模型阅读</sub>

- **[jevnav](https://github.com/dtduc-git/jevnav)** — 为浏览器智能体提供“页面真相”，以及可回放、可测试、可审计的决策。Jev 选择元素，高风险操作需要把关。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dtduc-git · `Py` · 调用点 [`src/jevnav/decide.py`](https://github.com/dtduc-git/jevnav/blob/HEAD/src/jevnav/decide.py)，2026-09-24 阅读</sub>

- **[jevonly](https://github.com/buluoray/JevOnly)** — 纯 Jev 驱动的智能体：能「打字」并推进任务直至完成。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · buluoray · `Py` · 调用点 [`src/jevonly/core/jev.py`](https://github.com/buluoray/JevOnly/blob/HEAD/src/jevonly/core/jev.py)，2026-09-22 阅读</sub>

- **[jevpilot](https://github.com/bloudhood/jevpilot)** — 一个 MCP 服务器，给智能体提供能自己完成目标的浏览器：它一步步驱动真实的 Chrome，由 Jev 选择每个动作；拿不准或缺少某个值时就停下来提问，购买、支付和删除按钮要等批准。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · bloudhood · `TS` · `choice` · `noul` · `score` · 调用点 [`src/decision/adapters.ts`](https://github.com/bloudhood/jevpilot/blob/HEAD/src/decision/adapters.ts)，2026-11-23 模型阅读</sub>

- **[Jevris](https://github.com/CryptVenture/Jevris)** — 一个运行在 Claude Code、Codex、Kilo、OpenCode 或 Antigravity 旁边的本地决策控制面：规则、预算、权限和验证都留在它自己的代码中，只向 Jev 提有界问题，例如从一组中选一个、打分或回答都不是。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · CryptVenture · `TS` · `choice` · `score` · `noul` · 调用点 [`packages/provider-typesafe/src/native-transport.ts`](https://github.com/CryptVenture/Jevris/blob/HEAD/packages/provider-typesafe/src/native-transport.ts)，2026-12-23 模型阅读</sub>

- **[JevRouter (agent action router)](https://github.com/HangChi/JevRouter)** — 一个拆分角色的智能体循环：LLM 理解目标并填写工具参数，Jev 从已注册候选中选出下一步动作、为风险打分，并判断是否需要确认或更深推理，由本地策略引擎决定什么可以执行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · HangChi · `Py` · `choice` · `score` · `noul` · 调用点 [`jev_router/clients/jev.py`](https://github.com/HangChi/JevRouter/blob/HEAD/jev_router/clients/jev.py)，2026-12-30 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevshield](https://github.com/lgy1027/jevshield)** — 亚 100 毫秒的智能体工具调用安全闸门。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lgy1027 · `Py` · 调用点 [`jevshield/client.py`](https://github.com/lgy1027/jevshield/blob/HEAD/jevshield/client.py)，2026-09-22 阅读</sub>

- **[JevTest](https://github.com/CorieW/JevTest)** — 用 Jev 做有边界的探索式浏览器测试，配合确定性断言和可回放的证据。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · coriew · `TS` · 调用点 [`src/jev.ts`](https://github.com/CorieW/JevTest/blob/HEAD/src/jev.ts)，2026-09-24 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[jevvium](https://github.com/AndresCarreonDiaz/jevvium)** — 把用平实语言写的测试计划变成 Appium 测试：每一步由 Jev 从屏幕控件中挑选下一次点击、输入或滚动，决定每个输入框填什么，并判断目标是否已达成，探索出的路径随后生成测试。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · AndresCarreonDiaz · `TS` · `choice` · `noul` · 调用点 [`src/providers/jev.ts`](https://github.com/AndresCarreonDiaz/jevvium/blob/HEAD/src/providers/jev.ts)，2026-12-08 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[jevway](https://github.com/AbdallahAHO/jevway)** — 一个 MCP 服务器兼 CLI：从编程智能体接收浏览器目标，返回一份简短且经过核对的总结；每一步它读取页面，用选择题询问 Jev 下一步该点击、输入还是选择，并在 Chrome 中执行。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · AbdallahAHO · `TS` · `choice` · 调用点 [`src/jev/model.ts`](https://github.com/AbdallahAHO/jevway/blob/HEAD/src/jev/model.ts)，2026-12-22 模型阅读</sub>

- **[langchain-skill-router](https://github.com/deyna256/langchain-skill-router)** — 为 LangChain 与 deepagents 智能体按轮选择技能：由快速的裁判挑出本轮需要的少数技能，让上百个技能的目录不必塞进提示词。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · deyna256 · `Py` · 调用点 [`src/langchain_skill_router/providers/jev.py`](https://github.com/deyna256/langchain-skill-router/blob/HEAD/src/langchain_skill_router/providers/jev.py)，2026-09-24 阅读</sub>

- **[legends-jev](https://github.com/avalonreset/legends-jev)** — 为操作者挑选下一步应用、浏览器、文档或本地 SEO 审查操作的决策顾问：Jev 从候选操作中选一个（或选 unknown），用一个 noul 标出证据不足，用一个 score 评估支持程度。提供截图或照片时，还会核对文字、定位目标并核验店面招牌。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · avalonreset · `Py` · `choice` · `noul` · `score` · 调用点 [`legends_jev/core.py`](https://github.com/avalonreset/legends-jev/blob/HEAD/legends_jev/core.py)，2026-11-19 模型阅读</sub>

- **[loadout](https://github.com/erik-hedstrom/loadout)** — 一个用于 Claude Code 和 Codex 的技能加载器，让技能不必出现在每个请求里：提示钩子问 Jev 是否需要技能、候选技能各自有多契合、该加载哪一个，然后只加入那一个；启动器还会问能完成任务的最便宜模型档位。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · erik-hedstrom · `TS` · `choice` · `noul` · `score` · 调用点 [`src/route.ts`](https://github.com/erik-hedstrom/loadout/blob/HEAD/src/route.ts)，2026-12-02 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[mcts-agent](https://github.com/lhemerly/mcts-agent)** — 用 System One 原语做判别式蒙特卡洛树搜索。 <sub>(机翻)</sub>
  <sub>`开源项目` · lhemerly · `Py` · 调用点 [`agent/system_one.py`](https://github.com/lhemerly/mcts-agent/blob/HEAD/agent/system_one.py)，2026-09-22 阅读</sub>

- **[mobile-jev-ultrafast](https://github.com/cnhuye/mobile-jev-ultrafast)** — 一个安卓手机智能体：给它一句话，它就通过 AutoX.js 的 MCP 服务器操作手机；由 Jev 从屏幕内容的索引表中选出一个操作和一个元素，再由代码把这一选择转为点击。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cnhuye · `Py` · `choice` · 调用点 [`src/mobile_jev_ultrafast/model.py`](https://github.com/cnhuye/mobile-jev-ultrafast/blob/HEAD/src/mobile_jev_ultrafast/model.py)，2026-12-25 模型阅读</sub>

- **[MonsterJevActionalizer](https://github.com/coredweller/monsterjevactionalizer)** — 一个《龙与地下城》辅助工具：上传怪物数据块并跟踪遭遇战，应用列出怪物的合法选项，Jev 为怪物的回合从中选择，用户再采纳或推翻结果。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · coredweller · `TS` · `choice` · `score` · `noul` · 调用点 [`lib/jev/client.ts`](https://github.com/coredweller/monsterjevactionalizer/blob/HEAD/lib/jev/client.ts)，2026-12-30 模型阅读</sub>

- **[nethack-jev](https://github.com/statico/jev-nethack)** — 让 Jev 玩 NetHack，全程没有 LLM：代码读取屏幕并列出合法选项，每回合 Jev 回答一个选最佳行动的 choice、一个判断女武神是否身处致命危险的 noul，以及一个选最安全行动的 choice，危险高时采用后者。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · statico · `Py` · `choice` · `noul` · 调用点 [`jev/bot.py`](https://github.com/statico/jev-nethack/blob/HEAD/jev/bot.py)，2026-11-16 模型阅读 · ⚠ `厂商自报数据` `已归档`</sub>

- **[open-jev-approvals](https://github.com/alexj11324/open-jev-approvals)** — 给 Codex 与 Claude Code 的二值批准闸门：每次被拦截的工具调用都要审查。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · alexj11324 · `Go` · 引用文件 [`internal/jev/client.go`](https://github.com/alexj11324/open-jev-approvals/blob/HEAD/internal/jev/client.go)，2026-09-22 阅读 · ⚠ `并非 Jev 本身`</sub>

- **[otto](https://github.com/NobleSpartan6/otto)** — 面向 macOS 与 Windows 的开源原生 computer use：Jev 加本地 OCR。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · noblespartan6 · `TS` · 调用点 [`core/typesafe.ts`](https://github.com/NobleSpartan6/otto/blob/HEAD/core/typesafe.ts)，2026-09-22 阅读</sub>

- **[PermitMCP](https://github.com/qinpei-dev/permit-mcp)** — 一个 MCP 服务器，让智能体请 Jev 从多个技能中选一个，或判断某个本地文件操作是否应放行，而工具能否执行由硬性规则决定；模型无法推翻拒绝或审批要求。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · qinpei-dev · `Py` · `choice` · 调用点 [`src/jev/typesafe.py`](https://github.com/qinpei-dev/permit-mcp/blob/HEAD/src/jev/typesafe.py)，2027-01-01 模型阅读</sub>

- **[pi-Jev-browser](https://github.com/laihenyi/pi-Jev-browser)** — 面向 pi 的浏览器与 macOS 桌面智能体：Jev（TypeSafe System One）根据结构化观察选择每一个动作。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · laihenyi · `TS` · 调用点 [`src/policy.ts`](https://github.com/laihenyi/pi-Jev-browser/blob/HEAD/src/policy.ts)，2026-09-24 阅读</sub>

- **[pi-jev-pilot](https://github.com/ttdua/pi-jev-pilot)** — 一个 Pi 编程智能体的扩展，让 Jev 决定 Pi 如何处理每条提示和每个子智能体：主会话的思考力度、每个工作者的模型和力度、一条提示所需的那一项技能，以及如何拆分工作的建议，所用模型档位由你配置。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · ttdua · `TS` · 调用点 [`src/jev/client.ts`](https://github.com/ttdua/pi-jev-pilot/blob/HEAD/src/jev/client.ts)，2026-12-27 模型阅读</sub>

- **[pi-typesafe-jev](https://github.com/legacybridge-tech/pi-typesafe-jev)** — 一个 pi 扩展，把 Jev 判断暴露成五个 pi 工具，让模型能做狭义的语义判断。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · legacybridge-tech · `TS` · 调用点 [`src/client.ts`](https://github.com/legacybridge-tech/pi-typesafe-jev/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[pijev](https://github.com/tonyzdev/pijev)** — PiJev：Jev 参与循环的终端编码智能体——在第一次调用前由 Jev 给仓库文件排序，并挑选技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · tonyzdev · `TS` · 调用点 [`src/jev.ts`](https://github.com/tonyzdev/pijev/blob/HEAD/src/jev.ts)，2026-09-24 阅读</sub>

- **[ps2-ai-agent](https://github.com/opaielsheikh/ps2-ai-agent)** — 自主的 PS2 AI 智能体，带实时视觉遥测 HUD。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · opaielsheikh · `Py` · 调用点 [`agent_bridge.py`](https://github.com/opaielsheikh/ps2-ai-agent/blob/HEAD/agent_bridge.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[pydantic-jev-examples](https://github.com/adtyavrdhn/pydantic-jev-examples)** — 用 Jev 增强 Pydantic AI 能力的小型可运行演示，每个一个文件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · adtyavrdhn · `Py` · 调用点 [`flappy_bird/jev_player.py`](https://github.com/adtyavrdhn/pydantic-jev-examples/blob/HEAD/flappy_bird/jev_player.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[Qualixar Jev Decision Layer](https://github.com/qualixar/decision-layer)** — 插件加本地 MCP 服务器：让智能体每次把一个封闭问题交给 Jev，比如该用哪个工具、技能或格式，草稿是否符合要求，请求该归哪个团队，共 55 个配方；本地策略关卡检查每个类型化答案并记录凭据。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · qualixar · `Py` · `choice` · `score` · `noul` · 调用点 [`plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py`](https://github.com/qualixar/decision-layer/blob/HEAD/plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py)，2026-11-10 模型阅读</sub>

- **[question-kit](https://github.com/Engid/question-kit)** — 面向 Jev 的 TypeScript 构件库，Python 移植版在预览中；其中包括一个服务智能体：你把服务描述成数据，由代码执行流程，Jev 读取客户的每一轮发言，判断意图、某一步需要的值以及流程没写明的判断，每个结论都要过置信度关卡。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`SDK` · Engid · `TS` · `choice` · `noul` · `score` · 调用点 [`packages/question-kit/core/typesafe.ts`](https://github.com/Engid/question-kit/blob/HEAD/packages/question-kit/core/typesafe.ts)，2026-11-11 模型阅读</sub>

- **[reflex](https://github.com/kaustav1996/reflex)** — 构建在 Pi 编码智能体之上的编码助手与个人助理，拥有 System One 式的“条件反射”（TypeSafe Jev）。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · kaustav1996 · `TS` · 调用点 [`src/extensions/typesafe/provider.ts`](https://github.com/kaustav1996/reflex/blob/HEAD/src/extensions/typesafe/provider.ts)，2026-09-24 阅读</sub>

- **[reflex-computer-use](https://github.com/8itlab/reflex-computer-use)** — 面向编程智能体的计算机操作 MCP 服务器，支持 macOS、Windows 和远程 Windows：读取无障碍树，把小决定交给 Jev，例如某个目标指的是哪个元素（choice），屏幕上是否有某物、操作是否成功、是否加载完（noul），也可以看截图来判断。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · 8itlab · `Py` · `choice` · `noul` · 调用点 [`reflexcu/core.py`](https://github.com/8itlab/reflex-computer-use/blob/HEAD/reflexcu/core.py)，2026-11-15 模型阅读</sub>

- **[River Oaks District](https://github.com/BunsDev/river-oaks)** — 一个以休斯敦 River Oaks District 为原型的浏览器世界，有居民、同伴和司机：Jev 为每位居民提一道选择题挑选其当下的小动作，所有问题合并在一次请求中，也以同样方式挑选司机和同伴的下一步动作。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · BunsDev · `Py` · `choice` · 调用点 [`src/river_oaks/agents.py`](https://github.com/BunsDev/river-oaks/blob/HEAD/src/river_oaks/agents.py)，2026-12-05 模型阅读 · ⚠ `无许可证`</sub>

- **[robo-harness](https://github.com/grmkris/robo-harness)** — SO-101 机械臂智能体工作台：Bun/Effect 协调器、React 工作台、Python 电机控制。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · grmkris · `TS` · 调用点 [`apps/server/src/decision/jev.ts`](https://github.com/grmkris/robo-harness/blob/HEAD/apps/server/src/decision/jev.ts)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[roverlab](https://github.com/juancamiloqhz/roverlab)** — 一个 3D 行星探测车沙盒，用来试验由 TypeSafe AI 做出的自主决策。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · juancamiloqhz · `TS` · 调用点 [`server/decisions.ts`](https://github.com/juancamiloqhz/roverlab/blob/HEAD/server/decisions.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[rpg-jev](https://github.com/lmvdz/rpg-jev)** — 一款活的世界 RPG，NPC 的行为由 TypeSafe 的 Jev 判断模型决定；规则、数值与状态由代码掌控。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · lmvdz · `TS` · 调用点 [`spikes/m0-jev/src/run.ts`](https://github.com/lmvdz/rpg-jev/blob/HEAD/spikes/m0-jev/src/run.ts)，2026-09-24 阅读 · ⚠ `无许可证` `已归档`</sub>

- **[s1s](https://github.com/cpaczek/s1s)** — System One 搜索：用类型化判断与仓库证据导航与追踪代码。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · cpaczek · `TS` · 调用点 [`src/client.ts`](https://github.com/cpaczek/s1s/blob/HEAD/src/client.ts)，2026-09-22 阅读</sub>

- **[Skarva](https://github.com/david-lockley/Skarva)** — 一个类似 Figma 的画布，用来搭建 AI 智能体工作流：你把积木连起来，在每个分支处，应用根据相连的积木生成一道选择题，问 Jev 该走哪条路，例如上网调研，或生成 Word、Excel 文件。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · david-lockley · `Rs` · `choice` · 调用点 [`src/jev.rs`](https://github.com/david-lockley/Skarva/blob/HEAD/src/jev.rs)，2026-12-12 模型阅读</sub>

- **[skill-router](https://github.com/lomeshdutta/skill-router)** — 用 Jev 告诉 Claude Code 当前会话需要哪个已安装技能。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · lomeshdutta · `Py` · 调用点 [`src/skill_router/router.py`](https://github.com/lomeshdutta/skill-router/blob/HEAD/src/skill_router/router.py)，2026-09-22 阅读</sub>

- **[slidepilot](https://github.com/harshil1712/slidepilot)** — 给 Slidev 做的语音自动翻页：演讲者每次停顿时，Cloudflare worker 以 Jev 的请求格式向 Cloudflare 自家在 Workers AI 上的 Clef 模型提一个 Choice 和三个 Noul，再由它自己的代码决定是否显示下一步或翻到下一页。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · harshil1712 · `TS` · 引用文件 [`apps/worker/src/decision.ts`](https://github.com/harshil1712/slidepilot/blob/HEAD/apps/worker/src/decision.ts)，2026-11-05 模型阅读 · ⚠ `并非 Jev 本身`</sub>

- **[snake-jev](https://github.com/siroccomask/snake-jev)** — 由并行 Jev 判断控制的贪吃蛇，每个游戏 tick 一次 API 调用。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · siroccomask · `Py` · 调用点 [`jev_controller.py`](https://github.com/siroccomask/snake-jev/blob/HEAD/jev_controller.py)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[sommelier](https://github.com/wide3751/sommelier)** — 为每个请求挑选模型和推理强度的 Claude Code mod：Jev 用 score 评估请求需要多少推理，用 noul 判断它是否开启新任务、是否属于高风险操作，代码再把结果映射到 Haiku、Sonnet、Opus 的阶梯上；可选的 choice 会建议一个技能。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · wide3751 · `TS` · `score` · `noul` · `choice` · 调用点 [`hooks/register.ts`](https://github.com/wide3751/sommelier/blob/HEAD/hooks/register.ts)，2026-11-09 模型阅读</sub>

- **[stepwarden](https://github.com/getexcited/stepwarden)** — 智能体的每一次工具调用在执行前都过一遍检查的 Claude Code 插件。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`插件` · getexcited · `TS` · 调用点 [`lib/jev.ts`](https://github.com/getexcited/stepwarden/blob/HEAD/lib/jev.ts)，2026-09-22 阅读 · ⚠ `仅一次提交`</sub>

- **[System-One Control Bench](https://github.com/Exemocaro/System-One-Control-Bench)** — 一个基准，检验决策模型能否引导智能体走完小型网格谜题：Jev 以文本形式读取网格，从列表中选出下一步，与最短路径求解器、对话模型和开源 Laya 模型对比，既测固定局面，也测完整对局。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`基准测试` · Exemocaro · `Py` · `choice` · 调用点 [`src/system_one_control/players/remote.py`](https://github.com/Exemocaro/System-One-Control-Bench/blob/HEAD/src/system_one_control/players/remote.py)，2026-11-29 模型阅读</sub>

- **[system-one-chess](https://github.com/dperezcabrera/ai-chess-lab)** — 通过 OpenRouter 与 Jev 下国际象棋。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dperezcabrera · `Py` · 调用点 [`ai_chess_lab/jev.py`](https://github.com/dperezcabrera/ai-chess-lab/blob/HEAD/ai_chess_lab/jev.py)，2026-09-22 阅读</sub>

- **[terrarium](https://github.com/TheGali/terrarium)** — 一个沙盒：System One 模型按下小生物的操控键，代码负责其余。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · thegali · `JS` · 调用点 [`bench/run-jev.mjs`](https://github.com/TheGali/terrarium/blob/HEAD/bench/run-jev.mjs)，2026-09-22 阅读</sub>

- **[Tic-Tac-Typed](https://github.com/jevplay-games/jev-tic-tac-toe)** — 一个单页井字棋游戏，与 Jev 对弈：Jev 的每一步都是对棋盘类型化问题的回答并被记录在案，配有权威后端、Discord 登录、经验证的排行榜、回放和规则空间分析。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jevplay-games · `JS` · `choice` · 调用点 [`server/jev.js`](https://github.com/jevplay-games/jev-tic-tac-toe/blob/HEAD/server/jev.js)，2026-12-28 模型阅读</sub>

- **[tictacjev](https://github.com/darthblanc/tictacjev)** — 一个井字棋应用，其中一方是 TypeSafe AI 的 System One 模型 Jev，并实时显示置信度与概率。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · darthblanc · `TS` · 调用点 [`backend/app/jev_client.py`](https://github.com/darthblanc/tictacjev/blob/HEAD/backend/app/jev_client.py)，2026-09-24 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[tinystruct-typesafe](https://github.com/tinystruct/tinystruct-typesafe-sdk)** — 让自然语言调用现有的 tinystruct @Action 方法，由 Jev 充当分发器：用一个 choice 选出动作，每个参数要么来自对枚举常量的 choice，要么是布尔值或集合成员的 noul，要么是对输入片段的 choice。置信度低时拒绝执行或请求确认。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`平台集成` · tinystruct · `Java` · `choice` · `noul` · 调用点 [`tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java`](https://github.com/tinystruct/tinystruct-typesafe-sdk/blob/HEAD/tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java)，2026-11-23 模型阅读</sub>

- **[toolhunch](https://github.com/dfm88/toolhunch)** — 面向大型工具目录的智能体工具检索：它不在每次调用时发送全部工具定义，而是先检索目录，再让 Jev 这类快速决策模型从候选中为请求选出工具，或回答“没有合适的”。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dfm88 · `Py` · `choice` · 调用点 [`src/toolhunch/decision/jev_wire.py`](https://github.com/dfm88/toolhunch/blob/HEAD/src/toolhunch/decision/jev_wire.py)，2026-11-29 模型阅读 · ⚠ `厂商自报数据`</sub>

- **[toolscout (Claude Code mod)](https://github.com/adapt-to-it/toolscout)** — 一个面向连接大量 MCP 服务器会话的 Claude Code 模组：把延迟加载的工具列表压缩为每个服务器一行，用每个工具组一个是非题询问 Jev 每条消息需要哪些组，并在提示中加入简短提示。工具组定义和阈值会针对 Jev 调校。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`插件` · adapt-to-it · `TS` · `noul` · 调用点 [`hooks/routing/jev.ts`](https://github.com/adapt-to-it/toolscout/blob/HEAD/hooks/routing/jev.ts)，2026-12-22 模型阅读</sub>

- **[tsai-civ2](https://github.com/phyous/tsai-civ2)** — 让 Jev 在浏览器里玩初代《文明 II》，实时展示动作概率。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · phyous · `Py` · 调用点 [`civ2/typesafe.py`](https://github.com/phyous/tsai-civ2/blob/HEAD/civ2/typesafe.py)，2026-09-22 阅读</sub>

- **[Typedoku](https://github.com/jevplay-games/jev-sudoku-analytics)** — 一个数独竞速游戏：你和 Jev 在各自的棋盘上解同一道题，先正确完成者获胜；Jev 以类型化选择题的形式回答每一步，因此它填入的每个数字都附有可查看的依据；运行在带 D1 的 Cloudflare Worker 上。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · jevplay-games · `JS` · `choice` · 调用点 [`server/jev.js`](https://github.com/jevplay-games/jev-sudoku-analytics/blob/HEAD/server/jev.js)，2026-12-28 模型阅读</sub>

- **[typesafe-ai-firewall](https://github.com/AnshChoudhary/typesafe-ai-firewall)** — 智能体工具调用执行前防火墙的影子模式验证 harness。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · anshchoudhary · `Py` · 调用点 [`firewall/judge.py`](https://github.com/AnshChoudhary/typesafe-ai-firewall/blob/HEAD/firewall/judge.py)，2026-09-22 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-ai-trading-showcase](https://github.com/JordiParraCrespo/typesafe-ai-trading-showcase)** — 实时展示 BTC、ETH 和 XRP 价格，并基于最近一分钟的真实成交，演示由 TypeSafe 做出的“买入或等待”判断。不会真的下单。 <sub>(机翻)</sub>
  <sub>`开源项目` · jordiparracrespo · `TS` · 调用点 [`lib/market.ts`](https://github.com/JordiParraCrespo/typesafe-ai-trading-showcase/blob/HEAD/lib/market.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-chess](https://github.com/Dimesio/typesafe-chess)** — 一个有趣的小实验：让 TypeSafe AI 的 Jev 模型和 Stockfish 下国际象棋。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · dimesio · `JS` · 调用点 [`server/jev.js`](https://github.com/Dimesio/typesafe-chess/blob/HEAD/server/jev.js)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[typesafe-jev-drone-demo](https://github.com/kxzk/typesafe-jev-drone-demo)** — Three.js 无人机模拟器，Python 后端加 Jev 实时导航。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · kxzk · `Py` · 调用点 [`backend/jev.py`](https://github.com/kxzk/typesafe-jev-drone-demo/blob/HEAD/backend/jev.py)，2026-09-22 阅读 · ⚠ `仅一次提交` `无许可证`</sub>

- **[typesafe-minecraft-demo](https://github.com/ellistev/typesafe-minecraft-demo)** — 由 TypeSafe AI 控制的 Minecraft Java 版玩家：实时决策、建造加拿大国旗，并配有并排的数据看板。 <sub>(项目自述)</sub> <sub>(机翻)</sub>
  <sub>`开源项目` · ellistev · `JS` · 调用点 [`src/decisions.cjs`](https://github.com/ellistev/typesafe-minecraft-demo/blob/HEAD/src/decisions.cjs)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[ui-generator-instinct-jev](https://github.com/joevidev/ui-generator-instinct-jev)** — 把 Jev 当作界面生成器：用自由文本描述需求，Jev 只回答基于真实选项集合的类型化问题，挑选并配置真实的 shadcn/ui 组件或页面块，从不生成代码或文案。 <sub>(机翻)</sub>
  <sub>`开源项目` · joevidev · `TS` · 调用点 [`lib/typesafe-client.ts`](https://github.com/joevidev/ui-generator-instinct-jev/blob/HEAD/lib/typesafe-client.ts)，2026-09-24 阅读 · ⚠ `无许可证`</sub>

- **[WebJev](https://github.com/lexmount/webjev)** — 为浏览器操作调优的类 Jev 决策模型：在实时网页上一次前向计算就选出下一步动作，架在 vLLM 前面，提供 Jev 的 POST /v1/systemone 格式和 OpenRouter 的 decisions 路径，让 Jev 浏览器智能体可以直接换用。 <sub>(模型撰写)</sub> <sub>(机翻)</sub>
  <sub>`Jev 替代实现` · lexmount · `Py` · 引用文件 [`evaluation/serving/adapter.py`](https://github.com/lexmount/webjev/blob/HEAD/evaluation/serving/adapter.py)，2026-11-10 模型阅读 · ⚠ `并非 Jev 本身` `厂商自报数据`</sub>

- **[Jev (Fully Tested) + Browser Use: FASTEST AI Agent I'VE TRIED YET!](https://www.youtube.com/watch?v=SNJ3yuJ_QwY)** — 把 Jev 接到 Browser Use 上，驱动一个浏览器自动化智能体。
  <sub>`视频` · AICodeKing · ⚠ `宣称未核实`</sub>

---

<sub>由 `scripts/build_readme.py` 从 `catalog.json` 生成。请修改目录，不要改这个文件。</sub>
