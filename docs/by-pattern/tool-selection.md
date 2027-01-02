# Tool selection

<sub>[awesome-jev](../../README.md) · [中文](tool-selection.zh-CN.md)</sub>

_Which tool or action the agent should call next._

Every catalogued example of this decision — 398 of them. The same rows, with caveats, are in [the index](../../README.md#tool-selection); [the site](https://kydlikebtc.github.io/awesome-jev/?p=tool-selection&lang=en) can filter them further by language, primitive and kind.

Design notes for this decision are in [docs/patterns.md](../patterns.md#tool-selection): what it decides and which primitive shapes it, and, where one is written, when not to use a decision model for it.

Evidence recorded for this pattern's rows (reports counted, not a verdict; a row may count more than once): official documentation 3 · call site 386 · wire shape 7 · example only 0 · independent reports 17 · negative results 2 · no file cited 5. “Independent” = a benchmark not flagged vendor-reported, not reproduced by this repository. [Every pattern side by side](../shape.md#evidence-by-decision-pattern).

## Official material

What TypeSafe AI publishes itself (rows marked `official`), filed under this pattern. Each is also listed below, with its summary.

- [Cookbook: Function calling](https://docs.typesafe.ai/cookbooks/function_calling) <sub>`Official docs` · `Py` · `choice`</sub>
- [Cookbook: Skill suggestion](https://docs.typesafe.ai/cookbooks/skill_suggestion) <sub>`Official docs` · `Py` · `choice` · `noul`</sub>
- [Demo: Smart home assistant](https://docs.typesafe.ai/demos/smart-home) <sub>`Official docs` · `Py`</sub>

## Examples in this repository

Code under this repository's [`examples/`](../../examples/) filed under this pattern. Each is also listed below, with its summary; [the examples' README](../../examples/README.md) says how far they have been checked.

- [Example: speculative fan-out](../../examples/03-fan-out/main.py) <sub>`Snippet` · `Py` · `choice` · `noul` · ⚠ `code untested`</sub>
- [Example: tool selection with a none option](../../examples/04-tool-selection/main.py) <sub>`Snippet` · `Py` · `choice` · `noul` · ⚠ `code untested`</sub>

## The full list

★ gives a repository's GitHub stars as a band — ★10+, ★100+, ★1k+, ★10k+ and ★100k+; rows with no repository or under 10 stars show no band. Rows run official first, then with code, then by band, then by title. A band is a popularity signal, not a quality verdict; the exact count, as last read from GitHub, is in [`catalog.json`](../../catalog.json) and on [the site](https://kydlikebtc.github.io/awesome-jev/?lang=en).

A *call site* link opens the one file a row cites (`evidence.path`) at `HEAD` of the repository's default branch; the date after it is the day a person last read that file (`evidence.read_on`) or, where it says *read by a model*, the day a model did (`evidence.model_read_on`): a reading, not a run of the code. A *cited file* link is the same for a file that shows the project speaking Jev's request shape rather than building on Jev, or only an example it ships (`evidence.kind`). Neither is pinned to a commit, so it opens the file as it is now, which may differ from what was read, and stops resolving once the file moves; the weekly claims check reports that.

*Author's conclusion* is the direction a benchmark's own author states for Jev on the task they measured (`measurement.direction`: favourable, mixed, unfavourable or inconclusive), indexed from the author's report: author-stated, not reproduced here, and absent where the author states none in words. [docs/benchmarks.md](../benchmarks.md) sets every benchmark's measurement side by side.

- **[Cookbook: Function calling](https://docs.typesafe.ai/cookbooks/function_calling)** ⭐ — Maps natural-language trading requests onto ordinary typed functions by turning function names and closed-set arguments into confidence-aware questions.
  <sub>`Official docs` · `Py` · `choice`</sub>

- **[Cookbook: Skill suggestion](https://docs.typesafe.ai/cookbooks/skill_suggestion)** ⭐ — Picks at most one skill out of 182 for an agent turn: one request ranks every skill and asks whether the turn needs one at all, a second reads the top three.
  <sub>`Official docs` · `Py` · `choice` · `noul`</sub>

- **[Demo: Smart home assistant](https://docs.typesafe.ai/demos/smart-home)** ⭐ — Runnable demo code for a smart home assistant that evaluates user requests with typed decisions.
  <sub>`Official docs` · `Py`</sub>

- **[agent-desktop](https://github.com/vercel-labs/agent-desktop)** — Desktop automation that reads the system accessibility tree and decides which button, menu or field to act on next.
  <sub>`Project` · ★10k+ · `Rs` · `choice` · `noul`</sub>

- **[ai-hedge-fund](https://github.com/virattt/ai-hedge-fund)** — Educational paper-trading and backtesting app whose investor-persona agents turn a financial snapshot into a bullish, bearish or neutral signal. With TypeSafe as provider, one Jev request per agent asks a choice of direction and a five-level score of each case's strength, mapped to the agents' JSON. <sub>(written by a model)</sub>
  <sub>`Integration` · ★10k+ · virattt · `Py` · call site [`hedge_fund/llm/client.py`](https://github.com/virattt/ai-hedge-fund/blob/HEAD/hedge_fund/llm/client.py), read 2026-09-24</sub>

- **[claude-code-templates: three Jev plugins](https://github.com/davila7/claude-code-templates)** — Three independently installable Claude Code plugins — guardrails, model router and skill suggestion — each with its own hooks and tests.
  <sub>`Plugin` · ★10k+ · `Py` · `TS` · `choice` · `score` · `noul` · call site [`scripts/jev-spike.mjs`](https://github.com/davila7/claude-code-templates/blob/HEAD/scripts/jev-spike.mjs), read 2026-09-22</sub>

- **[Composio TypeSafe provider](https://github.com/ComposioHQ/composio/tree/next/python/providers/typesafe)** — Compiles a tool catalogue into questions and reconstructs tool calls from the answers, with typed errors for abstention and confirmation-required cases.
  <sub>`Project` · ★10k+ · `Py` · `choice` · call site [`python/providers/typesafe/composio_typesafe/provider.py`](https://github.com/ComposioHQ/composio/blob/HEAD/python/providers/typesafe/composio_typesafe/provider.py), read 2026-09-22</sub>

- **[Cua driver: jev-use example](https://github.com/trycua/cua/tree/main/libs/cua-driver/examples/jev-use)** — Computer-use action selection in Python and TypeScript: Jev picks the next browser action from an immutable candidate set, with reobserve and abstain as reserved options.
  <sub>`Project` · ★10k+ · `Py` · `TS` · `choice` · call site [`libs/cua-driver/examples/jev-use/python/jev_adapter.py`](https://github.com/trycua/cua/blob/HEAD/libs/cua-driver/examples/jev-use/python/jev_adapter.py), read 2026-09-22</sub>

- **[FastMCP jev_search transform](https://github.com/PrefectHQ/fastmcp/blob/main/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py)** — Two-stage MCP tool search: a wide Choice coarse-ranks the whole catalogue, then a shortlist gets full descriptions plus one Noul each to decide whether it does the job at all.
  <sub>`Project` · ★10k+ · `Py` · `choice` · `noul` · call site [`fastmcp_slim/fastmcp/experimental/transforms/jev_search.py`](https://github.com/PrefectHQ/fastmcp/blob/HEAD/fastmcp_slim/fastmcp/experimental/transforms/jev_search.py), read 2026-09-22</sub>

- **[jev-ultrafast](https://github.com/browser-use/jev-ultrafast)** — A high-speed browser agent from Browser Use: Jev decides the operation and which element to act on, and a small LLM is called only when text must be typed.
  <sub>`Project` · ★10k+ · Browser Use · `Py` · `choice` · call site [`jev_ultrafast/model.py`](https://github.com/browser-use/jev-ultrafast/blob/HEAD/jev_ultrafast/model.py), read 2026-09-22 · ⚠ `vendor numbers`</sub>

- **[json-render](https://github.com/vercel-labs/json-render)** — Vercel Labs' generative UI framework. In its Jev experiment the model does not write JSON token by token — it only picks components, props and layout.
  <sub>`Project` · ★10k+ · Vercel Labs · `TS` · `choice` · call site [`apps/web/lib/jev/compose.ts`](https://github.com/vercel-labs/json-render/blob/HEAD/apps/web/lib/jev/compose.ts), read 2026-09-22</sub>

- **[DeepChat: agent tool-permission review](https://github.com/ThinkInAIXYZ/deepchat)** — Reviews each tool call on three axes — risk level, whether the user authorised it, and an explicit prompt-injection pressure check.
  <sub>`Project` · ★1k+ · `Rs` · `TS` · `choice` · call site [`native/deepchat-core/src/chat/dim/jev.rs`](https://github.com/ThinkInAIXYZ/deepchat/blob/HEAD/native/deepchat-core/src/chat/dim/jev.rs), read by a model 2026-12-31</sub>

- **[hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills)** — Nine agent skills plus a CLI covering model routing, memory filtering, turn retention, one-of-many skill selection and next-action choice.
  <sub>`Plugin` · ★1k+ · `Py` · `choice` · `score` · `noul` · call site [`jevkit/client.py`](https://github.com/kerpopule/hermes-jev-skills/blob/HEAD/jevkit/client.py), read 2026-09-22 · ⚠ `measured, not adopted`</sub>

- **[jev-browser-use](https://github.com/wy-coliney/jev-browser-use)** — Splits the loop: Jev clicks, a reasoning model thinks and verifies.
  <sub>`Project` · ★1k+ · wy-coliney · `JS` · call site [`skills/jev-browser-use/bridge.mjs`](https://github.com/wy-coliney/jev-browser-use/blob/HEAD/skills/jev-browser-use/bridge.mjs), read 2026-09-22</sub>

- **[jev-trader](https://github.com/jarrodwatts/jev-trader)** — High-frequency market making on a test network, deciding buy or sell from spread and trade direction.
  <sub>`Project` · ★1k+ · `TS` · `choice` · call site [`src/config.ts`](https://github.com/jarrodwatts/jev-trader/blob/HEAD/src/config.ts), read 2026-09-22 · ⚠ `unverified claims`</sub>

- **[reticle](https://github.com/reticlehq/reticle)** — Checks an agent's "done" by driving the running app and returning pass, fail or cannot tell. Its benchmark harness asks Jev, in one call on captured evidence, five nouls (did the intended consequence happen, is the capture clean, did the app error), a pass/fail/unknown choice and a severity score. <sub>(written by a model)</sub>
  <sub>`Project` · ★1k+ · reticlehq · `TS` · call site [`bench/harness/jev.mjs`](https://github.com/reticlehq/reticle/blob/HEAD/bench/harness/jev.mjs), read 2026-09-24</sub>

- **[typesafe-computer-use](https://github.com/awlevin/typesafe-computer-use)** — Computer use on macOS: OCR the screen, classify the next action, click. Costs a fraction of a cent per step.
  <sub>`Project` · ★1k+ · awlevin · `Py` · call site [`typesafe_computer_use/decide.py`](https://github.com/awlevin/typesafe-computer-use/blob/HEAD/typesafe_computer_use/decide.py), read 2026-09-22</sub>

- **[agent](https://github.com/AgentiLoop/Agent)** — AgentiLoop Agent! An Autonomous Agentic Agent for Mac, and exclusive Apple only harnesss. Supports automation, scripting, coding, build anything and more. Powered by 21 LLM providers across local and cloud platforms. Dark or Light Mode UI.
  <sub>`Integration` · ★100+ · agentiloop · `Swift` · call site [`Agent/Services/JevAdvisor.swift`](https://github.com/AgentiLoop/Agent/blob/HEAD/Agent/Services/JevAdvisor.swift), read by a model 2026-11-19</sub>

- **[AI Stock](https://github.com/EthanAlgoX/AIStock)** — Stock research workspace with simulated trading: its optional JEV strategy asks Jev, in one request, a buy, sell or hold choice for each stock from recent price bars and the strategy's own conditions, and code moves each position by a fixed allocation step within account limits. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · EthanAlgoX · `Py` · `TS` · `choice` · call site [`src/services/jev_decision_service.py`](https://github.com/EthanAlgoX/AIStock/blob/HEAD/src/services/jev_decision_service.py), read by a model 2026-12-17</sub>

- **[arc-cua](https://github.com/shhivv/arc-cua)** — macOS action loop for computer-use agents: a planner hands off a bounded desktop subtask, and Jev picks each next UI operation and target from what the window exposes, as `choice` questions, with one more `choice` per success criterion; literal text only ever comes from the planner. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · shhivv · `Py` · `choice` · call site [`src/arc_cua/policies/typesafe.py`](https://github.com/shhivv/arc-cua/blob/HEAD/src/arc_cua/policies/typesafe.py), read by a model 2026-10-29</sub>

- **[Astra and JEV Minecraft agent](https://github.com/rmalde/minecraft-agent)** — Minecraft Java agent that beat the game from an empty inventory: GPT-6 Astra plans the objective and Jev, through OpenRouter, picks each player action with one choice over the offered options, escape actions first when a dragon's breath threatens. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · rmalde · `JS` · `choice` · call site [`models.mjs`](https://github.com/rmalde/minecraft-agent/blob/HEAD/models.mjs), read by a model 2026-12-03 · ⚠ `one commit` `no licence` `unverified claims`</sub>

- **[beebots](https://github.com/imikerussell/beebots)** — Three trading bots race on OKX perpetual futures, paper trading by default: Jev (or Gemini) picks each move as a choice from the legal actions plus a score for conviction, with a deterministic fallback, a plain-code risk layer and a live dashboard. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · imikerussell · `TS` · `choice` · `score` · call site [`src/jev.ts`](https://github.com/imikerussell/beebots/blob/HEAD/src/jev.ts), read by a model 2026-10-24</sub>

- **[deepseek-harness-jev (luobosibing2)](https://github.com/luobosibing2/dsh-jev-plugin)** — DeepSeek Harness plugin with twelve opt-in features using Jev as the judgment model: skill selection and glob-result ranking (one `noul` per candidate), completion and goal checks, drift reminders, interjection routing, tool-output and test-log filtering, and approval of single workspace operations. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · luobosibing2 · `TS` · `noul` · call site [`packages/jev/src/selection.ts`](https://github.com/luobosibing2/dsh-jev-plugin/blob/HEAD/packages/jev/src/selection.ts), read by a model 2026-10-28</sub>

- **[embodied-jev](https://github.com/FBddcz/embodied-jev)** — MuJoCo workbench where a model drives a Franka arm through carry, stack and obstacle tasks. With Jev, each step is a choice among the controller's actions, given text state and detected coordinates; physics judges success. Two Jev carry runs ended in 89 and 88 steps, both dropping the block. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · fbddcz · `Py` · call site [`src/embodied_jev/policies.py`](https://github.com/FBddcz/embodied-jev/blob/HEAD/src/embodied_jev/policies.py), read 2026-09-22</sub>

- **[fastbrowse](https://github.com/agent-labs-dev/fastbrowse)** — Browser agent: each page is indexed into candidate controls and Jev chooses the next one, so it cannot click what is not there; a Gemini Flash LLM plans and reads, and answers cite the page. Its maintainer recorded 99.2% on 46 tasks against 97.8% for hosted Browser Use, at under a tenth of the cost. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · agent-labs-dev · `Rs` · `Py` · call site [`crates/fastbrowse-clients/src/system_one.rs`](https://github.com/agent-labs-dev/fastbrowse/blob/HEAD/crates/fastbrowse-clients/src/system_one.rs), read by a model 2026-11-05</sub>

- **[foreman](https://github.com/thruwire/foreman)** — A software-factory foreman that uses Jev to decide what an agent pipeline should do next.
  <sub>`Project` · ★100+ · thruwire · `Py` · call site [`src/foreman/decision_models/jev.py`](https://github.com/thruwire/foreman/blob/HEAD/src/foreman/decision_models/jev.py), read by a model 2026-11-05</sub>

- **[Herdr-Jev](https://github.com/flaviomartil/herdr-jev)** — Plugin for Herdr and AI-Harness that routes coding-agent turns: Jev scores each task's difficulty and scope, picks its intent and the tool or skill to use, and other questions gate diffs and read agent panes, before work goes to a worker model with independent review. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · flaviomartil · `TS` · `score` · `choice` · `noul` · call site [`src/routing/questions.ts`](https://github.com/flaviomartil/herdr-jev/blob/HEAD/src/routing/questions.ts), read by a model 2026-11-28</sub>

- **[hyperedit](https://github.com/kevinbadi/hyperedit)** — An AI video editor routing an editing instruction to an operation, a target clip and a track, with a keyword router as fallback.
  <sub>`Project` · ★100+ · `TS` · `choice` · `noul` · call site [`scripts/jev.js`](https://github.com/kevinbadi/hyperedit/blob/HEAD/scripts/jev.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[interlinked-cli](https://github.com/QuentinCody/interlinked-cli)** — Local guard for AI coding agents (Claude Code, Codex) that checks each tool hook against deterministic rules and blocks dangerous ones. Jev is an optional scoring signal: its answers can only tighten a verdict, never gate alone, and any failure or the $0.25 spend ceiling counts as not measured. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · quentincody · `TS` · call site [`src/harness/jev/client.ts`](https://github.com/QuentinCody/interlinked-cli/blob/HEAD/src/harness/jev/client.ts), read 2026-09-22</sub>

- **[Jev GUI Delegate](https://github.com/YUTA-fywoo/jev-gui-delegate)** — Windows and Chrome GUI delegation prototype for Codex: a local controller runs a task contract step by step, and when a control must be picked by meaning it asks Jev one `choice` over the observed controls plus no_match, wait, reobserve and ask_astra exits, then checks the result. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · YUTA-fywoo · `Py` · `choice` · call site [`gui_delegate/controller.py`](https://github.com/YUTA-fywoo/jev-gui-delegate/blob/HEAD/gui_delegate/controller.py), read by a model 2026-10-29 · ⚠ `no licence` `vendor numbers`</sub>

- **[Jev Plays Pokémon Red](https://github.com/christianmat/jev-pokemon)** — Harness in which Jev beat Pokémon Red: it reads the emulator's memory, lists the legal options with facts (type matchups, damage estimates, distance to the objective) and Jev picks one. 16,150 decisions over 37 h 40 m for about $1.65, via the AI SDK on Vercel AI Gateway. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · christianmat · `TS` · call site [`src/jev/gateway.ts`](https://github.com/christianmat/jev-pokemon/blob/HEAD/src/jev/gateway.ts), read by a model 2026-10-24 · ⚠ `unverified claims`</sub>

- **[jev-browser](https://github.com/jkudish/jev-browser)** — Browser automation where Jev chooses the next action.
  <sub>`Project` · ★100+ · jkudish · `TS` · call site [`src/index.ts`](https://github.com/jkudish/jev-browser/blob/HEAD/src/index.ts), read 2026-09-24</sub>

- **[jev-browser](https://github.com/Ying-Kai-Liao/jev-browser)** — Browser automation where an LLM plans and Jev decides: one ~300 ms request per round asks which element, action and value, and if the step is done, blocked, showing an error or about to do something irreversible; Playwright acts. Author's run: 40 of 42 live-site tasks right, 0 false done claims. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · ying-kai-liao · `JS` · call site [`src/jev.mjs`](https://github.com/Ying-Kai-Liao/jev-browser/blob/HEAD/src/jev.mjs), read 2026-09-24</sub>

- **[jev-chat: a tool-calling chatbot with no LLM](https://github.com/w3cj/jev-chat)** — A chat bot that does tool calling with no language model anywhere: one request asks the request kind, the tool, and every tool's arguments at once.
  <sub>`Project` · ★100+ · `TS` · `choice` · `noul` · call site [`apps/server/src/jev/client.ts`](https://github.com/w3cj/jev-chat/blob/HEAD/apps/server/src/jev/client.ts), read 2026-09-22</sub>

- **[Jev-cu](https://github.com/Sac-Y/Jev-cu)** — A computer-use agent that asks which accessibility-tree element to act on, plus a separate noul for whether the action needs explicit user confirmation.
  <sub>`Project` · ★100+ · `JS` · `choice` · `noul` · call site [`scripts/jev-decide.mjs`](https://github.com/Sac-Y/Jev-cu/blob/HEAD/scripts/jev-decide.mjs), read 2026-09-22</sub>

- **[jev-drone](https://github.com/RomanSlack/jev-drone)** — Camera-only simulated drone where Jev makes tactical judgements at a low rate while stabilisation and safety reflexes stay in ordinary fast code.
  <sub>`Project` · ★100+ · `Py` · `choice` · `score` · `noul` · call site [`tactics.py`](https://github.com/RomanSlack/jev-drone/blob/HEAD/tactics.py), read 2026-09-22 · ⚠ `unverified claims`</sub>

- **[jev-dsh-decision](https://github.com/Devin-AXIS/jev-dsh-decision)** — Plugin for DeepSeek Harness, and through iPolloWork for OpenCode and Codex Harness, that lets the agent ask Jev which available tool, skill or agent fits a task, whether a capability is needed and how well a result meets stated criteria. It returns choices and probabilities and acts on none. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · devin-axis · `JS` · call site [`service/jev.mjs`](https://github.com/Devin-AXIS/jev-dsh-decision/blob/HEAD/service/jev.mjs), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-gateway](https://github.com/vinilana/jev-gateway)** — Local gateway for coding agents such as Codex, Claude Code and OpenCode. Each turn it asks Jev which offered tool fits; when Jev is confident it steers the LLM to that tool, otherwise the request passes through unchanged. If Jev is down, slow or misconfigured, requests go straight to the LLM. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · vinilana · `TS` · call site [`src/jev.ts`](https://github.com/vinilana/jev-gateway/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[jev-guard](https://github.com/leepokai/jev-guard)** — Security hook for coding agents: before each tool call Jev judges how much harm it could do, whether the user asked for it and whether it follows untrusted text, and code denies, asks or allows; afterwards Jev scans the result for prompt injection. For Claude Code, Codex, Cursor and more. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · leepokai · `JS` · call site [`src/jev.js`](https://github.com/leepokai/jev-guard/blob/HEAD/src/jev.js), read 2026-09-22</sub>

- **[jev-mem](https://github.com/libingzheren/Jev-Mem)** — Agent memory where Jev, or a local Laya, makes the frequent decisions as nouls and choices: which relations to draw between memories, which graph view to search, when enough evidence is found; an LLM writes the answer. On LoCoMo the paper reports 11.0% better answers and 36.7% lower latency. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · libingzheren · `Py` · call site [`memory/jev_client.py`](https://github.com/libingzheren/Jev-Mem/blob/HEAD/memory/jev_client.py), read 2026-09-22</sub>

- **[jev-social](https://github.com/socai-io/jev-social)** — Read-only Instagram, TikTok and LinkedIn research: Jev routes the platform and selects each bounded socai CLI action from fresh browser evidence; code validates targets and preserves source links.
  <sub>`Project` · ★100+ · socai-io · `JS` · `choice` · call site [`src/actions.js`](https://github.com/socai-io/jev-social/blob/HEAD/src/actions.js), read 2026-09-23 · ⚠ `3rd-party key`</sub>

- **[jev-trade](https://github.com/aowang-ai/jev-trade)** — Trading bot on Hyperliquid running five coins from five wallets. Every tick Jev reads the order book and position and answers choices: long or short; open, close or hold; and the cross leverage. The bot places the order, and hold sends none. Without a wallet key it is a dry run with simulated fills. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · aowang-ai · `TS` · call site [`src/model.ts`](https://github.com/aowang-ai/jev-trade/blob/HEAD/src/model.ts), read 2026-09-24</sub>

- **[jev-use](https://github.com/savka777/jev-use)** — Voice and typed computer use for macOS: the app reads the front window's Accessibility tree instead of screenshots, and each step one Jev request chooses an operation and a numbered target, typed text being a span of your sentence, with nouls on whether more steps remain or the effect already shows. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · savka777 · `Swift` · call site [`Sources/JevCore/Decision.swift`](https://github.com/savka777/jev-use/blob/HEAD/Sources/JevCore/Decision.swift), read 2026-09-24</sub>

- **[jev-voice](https://github.com/kevinbadi/jev-voice)** — Voice control for the Mac: whisper.cpp transcribes locally, then one ~250 ms Jev request turns the command into an action and arguments picked from candidates code built, such as installed apps. Multi-step tasks run an agent loop on the Accessibility tree, capped at 40 actions and 80 Jev calls. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · kevinbadi · `Py` · call site [`jev_voice/config.py`](https://github.com/kevinbadi/jev-voice/blob/HEAD/jev_voice/config.py), read 2026-09-22</sub>

- **[jev-voice-browser](https://github.com/moritzkremb/jev-voice-browser)** — Voice-driven browser control where target criteria are rebuilt per request from the live element list, always including a none option.
  <sub>`Project` · ★100+ · `JS` · `choice` · `score` · `noul` · call site [`src/jev.js`](https://github.com/moritzkremb/jev-voice-browser/blob/HEAD/src/jev.js), read 2026-09-22</sub>

- **[jev-webmcp-extension](https://github.com/sdras/jev-webmcp-extension)** — Chrome side panel turning a page's WebMCP tools into Jev questions as you type: a choice over the tools plus "none of these", enums as choices, booleans as nouls, free text as a choice over spans of your words, an "is it stated?" noul per optional field. Only confident read-only calls run unasked. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · sdras · `JS` · call site [`src/jev.js`](https://github.com/sdras/jev-webmcp-extension/blob/HEAD/src/jev.js), read 2026-09-24</sub>

- **[jevharness](https://github.com/TianyuCodings/JevHarness)** — An LLM writes a task-specific harness in which code computes features, asks Jev questions and turns the answers into actions; rewards and full traces can then revise it. In the author's Pokémon run, five rounds of reflection lifted the eval win rate from 3 of 12 games to 9 of 12. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · tianyucodings · `Py` · call site [`auto_jev/providers.py`](https://github.com/TianyuCodings/JevHarness/blob/HEAD/auto_jev/providers.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jevpilot](https://github.com/standardagents/jevpilot)** — A driving simulator autopilot asking two choices per tick, which short-circuits single-option questions locally instead of paying to send them.
  <sub>`Project` · ★100+ · `JS` · `choice` · call site [`server/jev.js`](https://github.com/standardagents/jevpilot/blob/HEAD/server/jev.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jevrouter](https://github.com/BillionsBobby/JevRouter)** — A router for models, tools and subagents.
  <sub>`Project` · ★100+ · billionsbobby · `TS` · call site [`functions/api/jev.js`](https://github.com/BillionsBobby/JevRouter/blob/HEAD/functions/api/jev.js), read 2026-09-22</sub>

- **[laya-ultrafast](https://github.com/ipenywis/laya-ultrafast)** — Port of jev-ultrafast, a browser agent, that makes its decisions on a Mac with Laya, an open-weight model, instead of Jev: about 33 ms per decision on an M1 Max. With DECISION_MODEL=typesafe it keeps the original Jev policy: in one request, a choice of operation and a choice of its target. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · ipenywis · `Py` · call site [`laya_ultrafast/model.py`](https://github.com/ipenywis/laya-ultrafast/blob/HEAD/laya_ultrafast/model.py), read 2026-09-22</sub>

- **[laya-vs-jev](https://github.com/virajbhartiya/laya-vs-jev)** — Side-by-side T-Rex runner where Laya, a local model on Apple Silicon via MLX, and Jev over TypeSafe's API each choose the next move from those a physics planner labels; safety checks can override a stale or unsafe pick unless --unassisted is set. Latency, streaks and crash replays are shown live. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · virajbhartiya · `Py` · call site [`laya_mlx/agent.py`](https://github.com/virajbhartiya/laya-vs-jev/blob/HEAD/laya_mlx/agent.py), read 2026-09-22</sub>

- **[LLM Debugger](https://github.com/mohsen1/llm-debugger-vscode-extension)** — VS Code extension that debugs by running the code. At each pause Jev picks the next action as a `choice` (step, continue, breakpoint, evaluate, finish) and answers two `noul`s: is the faulty line found, and is it this one. A generation model supplies only locations, expressions and the fix. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★100+ · mohsen1 · `TS` · `choice` · `noul` · call site [`src/agent/strategies/jev.ts`](https://github.com/mohsen1/llm-debugger-vscode-extension/blob/HEAD/src/agent/strategies/jev.ts), read by a model 2026-10-28 · ⚠ `3rd-party key` `vendor numbers`</sub>

- **[macbrow](https://github.com/timpratim/macbrow)** — Voice control for a Mac and Chrome. One Jev request, about 300 ms, routes each utterance: a choice among the tools for the open apps, plus chat or new action, with argument choices alongside; high confidence runs, middling asks. A noul checks each script an LLM writes for a new tool. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · timpratim · `Py` · call site [`macbrow/generator.py`](https://github.com/timpratim/macbrow/blob/HEAD/macbrow/generator.py), read 2026-09-22</sub>

- **[mobile-jev](https://github.com/droidrun/mobilerun-agents)** — Mobile computer use: Jev picks the next on-screen action on a phone.
  <sub>`Project` · ★100+ · droidrun · `Py` · call site [`src/mobilerun_agents/agent/action_selector/decision_model/typesafe.py`](https://github.com/droidrun/mobilerun-agents/blob/HEAD/src/mobilerun_agents/agent/action_selector/decision_model/typesafe.py), read by a model 2026-12-17</sub>

- **[neo4jev](https://github.com/jexp/neo4jev)** — Puts Jev inside a knowledge graph traversal: at each node it decides which edge is most worth following.
  <sub>`Project` · ★100+ · `Py` · `choice` · call site [`src/neo4jev/navigator.py`](https://github.com/jexp/neo4jev/blob/HEAD/src/neo4jev/navigator.py), read 2026-09-22</sub>

- **[pi-jev](https://github.com/y0usaf/pi-jev)** — A decision layer for a coding agent: a measured tool-call gate plus a typed ask for calibrated answers.
  <sub>`Plugin` · ★100+ · y0usaf · `TS` · call site [`src/client.ts`](https://github.com/y0usaf/pi-jev/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[skillbox](https://github.com/kitze/skillbox)** — Self-hosted, versioned skills library for AI agents with MCP and scoped clients: its optional recommendations ask Jev one score question per candidate skill, rating from 0 to 4 how useful it is for the task, and fall back to deterministic search without a key or on failure. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · kitze · `TS` · `score` · call site [`src/server/recommendations.ts`](https://github.com/kitze/skillbox/blob/HEAD/src/server/recommendations.ts), read by a model 2026-12-04</sub>

- **[skillranker](https://github.com/Dicklesworthstone/skillranker)** — Ranks an agent's skills for the next step using live session context, with Claude Code hooks.
  <sub>`Plugin` · ★100+ · dicklesworthstone · `Rs` · call site [`src/jev/endpoint.rs`](https://github.com/Dicklesworthstone/skillranker/blob/HEAD/src/jev/endpoint.rs), read 2026-09-22</sub>

- **[system1-agents](https://github.com/ThinkFlowLab/system1-agents)** — Prebuilt agents for browser use, computer use, games and robotics whose decisions go to a System 1 model, Jev, Laya or Cua-S1, as typed choices. In the author's runs Jev matched a chat model's score while being 1.41 to 6.39 times faster and 5.3 to 25.3 times cheaper per scenario. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · thinkflowlab · `Py` · call site [`s1a/decision_models/wire.py`](https://github.com/ThinkFlowLab/system1-agents/blob/HEAD/s1a/decision_models/wire.py), read 2026-09-24</sub>

- **[systemoneharness](https://github.com/HarnessRouter/SystemOneHarness)** — The system one Harness for system one models
  <sub>`Project` · ★100+ · harnessrouter · `Py` · call site [`systemone_harness/provider.py`](https://github.com/HarnessRouter/SystemOneHarness/blob/HEAD/systemone_harness/provider.py), read 2026-09-22</sub>

- **[tiptour-macos](https://github.com/milind-soni/tiptour-macos)** — macOS menu-bar assistant driven by voice. With its JEV provider, two Jev choices pick, from your spoken command, one of at most 160 controls detected on screen and an action (click, double-click, right-click or point), and TipTour performs it. Only the transcript and control labels are sent. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · milind-soni · `Swift` · `choice` · call site [`TipTour/Voice/VoiceDecision.swift`](https://github.com/milind-soni/tiptour-macos/blob/HEAD/TipTour/Voice/VoiceDecision.swift), read by a model 2026-12-17</sub>

- **[typesafe-mario](https://github.com/fhshaik/typesafe-mario)** — Plays Super Mario Bros. from structured emulator RAM rather than screenshots, deciding run, jump and dodge.
  <sub>`Project` · ★100+ · `Py` · `choice` · `score` · `noul` · call site [`src/typesafe_mario/policy.py`](https://github.com/fhshaik/typesafe-mario/blob/HEAD/src/typesafe_mario/policy.py), read 2026-09-22 · ⚠ `code untested` `one commit` `no licence`</sub>

- **[wrongstack](https://github.com/WrongStack/WrongStack)** — Open-source coding agent with its own kernel, memory, multi-agent fleet and permission policy, run from a terminal, TUI or browser. An opt-in TypeSafe service asks Jev typed choice, noul and score questions to suggest skills and classify dispatch, and the agent can call Jev as a tool. <sub>(written by a model)</sub>
  <sub>`Project` · ★100+ · wrongstack · `TS` · call site [`packages/core/src/typesafe/client.ts`](https://github.com/WrongStack/WrongStack/blob/HEAD/packages/core/src/typesafe/client.ts), read 2026-09-22</sub>

- **[agent-chaperone](https://github.com/agent-chaperone/agent-chaperone)** — Screens an AI agent's tool calls before they run and tool results before the agent reads them. An MCP proxy plus a hooks adapter for a client's built-in tools. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · agent-chaperone · `TS` · call site [`src/backends/typesafe.ts`](https://github.com/agent-chaperone/agent-chaperone/blob/HEAD/src/backends/typesafe.ts), read 2026-09-22</sub>

- **[Android Use](https://github.com/arcships/android-use)** — Brings an Android phone or emulator into the Dim Agent app and other MCP clients: the agent plans and verifies, and for repeated UI steps Jev picks the next action from the candidate controls read off the screen (a choice question), which Android Use validates and then taps, types or scrolls. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · arcships · `Py` · `choice` · `noul` · call site [`src/android_use/jev.py`](https://github.com/arcships/android-use/blob/HEAD/src/android_use/jev.py), read by a model 2026-11-28</sub>

- **[aside-jev](https://github.com/himomohi/aside-jev)** — Aside agents decide with TypeSafe Jev (System One: Choice/Score/Noul). Not a Cua binding — Jev is the model, Aside is the browser runtime. <sub>(upstream description)</sub>
  <sub>`SDK` · ★10+ · himomohi · `Py` · call site [`src/aside_jev/jev.py`](https://github.com/himomohi/aside-jev/blob/HEAD/src/aside_jev/jev.py), read 2026-09-22</sub>

- **[atoma](https://github.com/atoma-run/atoma)** — Platform that coordinates AI agents to turn a request into finished work. Jev takes its bounded decisions: which agent or stored recipe takes a task, with a noul on whether each candidate fits, and whether a plan or result can be approved; unsure answers go back to the run's models. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · atoma-run · `TS` · `choice` · `noul` · call site [`src/core/jev.ts`](https://github.com/atoma-run/atoma/blob/HEAD/src/core/jev.ts), read by a model 2026-11-06</sub>

- **[azdaja](https://github.com/kubet/azdaja)** — Minimal harness-agnostic recursive language model layer — one binary, Python + llm() <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · kubet · `Py` · call site [`bench/jev/adapter.py`](https://github.com/kubet/azdaja/blob/HEAD/bench/jev/adapter.py), read 2026-09-22</sub>

- **[clash-jev](https://github.com/bytelabs-oss/clash-jev)** — A Clash Royale bot with no trained policy: Jev (TypeSafe System One) makes every decision from the live game state <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · bytelabs-oss · `Py` · call site [`clash_jev/policy.py`](https://github.com/bytelabs-oss/clash-jev/blob/HEAD/clash_jev/policy.py), read 2026-09-22</sub>

- **[CUA-JEV](https://github.com/ZJU-REAL/CUA-JEV)** — Jev for Computer Use <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · zju-real · `Py` · call site [`src/cua_jev/cost.py`](https://github.com/ZJU-REAL/CUA-JEV/blob/HEAD/src/cua_jev/cost.py), read 2026-09-24</sub>

- **[dejevu](https://github.com/idovmamane/dejevu)** — Jev? Déjà vu. Browser agents that run on instinct, no Jev needed. One look at the page, one call to any open model, one action. Faster than the Jev demo on Google Flights. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · idovmamane · `Py` · cited file [`dejevu/policy.py`](https://github.com/idovmamane/dejevu/blob/HEAD/dejevu/policy.py), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[discern](https://github.com/doeixd/discern)** — Craft Type-Safe Uncertainty-aware semantic pattern matching, control flow, and smart procedures for Effect DecisionModel and Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · doeixd · `TS` · call site [`examples/headline.ts`](https://github.com/doeixd/discern/blob/HEAD/examples/headline.ts), read 2026-09-22</sub>

- **[DOOM-JEV](https://github.com/AmoghCreator/doom-jev)** — Autonomous ViZDoom agent: the game runs at 35 ticks a second while a separate loop asks Jev about 10 times a second for the goal, target, movement and rotation (choice) and whether to jump or fire (noul), and the agent replays the last answer between calls. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · AmoghCreator · `Py` · `choice` · `noul` · call site [`agent/jev_client.py`](https://github.com/AmoghCreator/doom-jev/blob/HEAD/agent/jev_client.py), read by a model 2026-12-11 · ⚠ `no licence`</sub>

- **[dsh-jev](https://github.com/buberlo/dsh-jev)** — Jev-powered decision layer for DeepSeek Harness <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · buberlo · `TS` · call site [`packages/dsh-jev/src/config.ts`](https://github.com/buberlo/dsh-jev/blob/HEAD/packages/dsh-jev/src/config.ts), read 2026-09-24 · ⚠ `archived`</sub>

- **[dsh-jev](https://github.com/zhangxaochen/dsh-jev)** — Jev (System One decision model) plugin suite for DeepSeek Harness (dsh) <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · zhangxaochen · `TS` · call site [`lib/typesafe-client.d.ts`](https://github.com/zhangxaochen/dsh-jev/blob/HEAD/lib/typesafe-client.d.ts), read 2026-09-24</sub>

- **[dsh-plugin-jev](https://github.com/cyberofficial/dsh-plugin-jev)** — Plugin for the DSH Web GUI that gives its agent a jev_ask tool for judgement calls and guards shell commands: before one runs, Jev scores how dangerous it is and whether its effects can be undone, on top of user-written blocked-command rules. Monitor mode by default; enforce blocks. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · cyberofficial · `JS` · `choice` · `noul` · `score` · call site [`lib/index.js`](https://github.com/cyberofficial/dsh-plugin-jev/blob/HEAD/lib/index.js), read by a model 2026-11-04 · ⚠ `no licence`</sub>

- **[DSPy System One agent patterns](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns)** — Six-step DSPy tutorial that builds one coding agent: a frontier model writes code in a dspy.RLM sandbox while Jev, through DSPy's TypeSafe LM, answers the agent's closed questions: is a command safe to run, which tool fits, how much of a past turn matters, and can a step be delegated. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · cmpnd-ai · `Py` · `noul` · `choice` · `score` · call site [`config.py`](https://github.com/cmpnd-ai/dspy-system-one-agent-patterns/blob/HEAD/config.py), read by a model 2026-12-11 · ⚠ `no licence`</sub>

- **[ego-jev](https://github.com/jiangkoumo/ego-decision-layer)** — Drive the ego lite browser with Jev (TypeSafe System One): one indexed element table in, one operation + target out, single process. ~2x faster than a per-step LLM loop in our measurements.
  <sub>`Project` · ★10+ · jiangkoumo · `JS` · call site [`scripts/decider-loop.mjs`](https://github.com/jiangkoumo/ego-decision-layer/blob/HEAD/scripts/decider-loop.mjs), read 2026-09-22</sub>

- **[ego-jev](https://github.com/ZephyrDeng/ego-jev)** — Jev (TypeSafe System One) inner loop for ego-browser — one ~0.4s typed decision per DOM step instead of an LLM turn. Agent skill for ego lite.
  <sub>`Plugin` · ★10+ · zephyrdeng · `JS` · call site [`skills/ego-jev/scripts/jev-loop.ts`](https://github.com/ZephyrDeng/ego-jev/blob/HEAD/skills/ego-jev/scripts/jev-loop.ts), read 2026-09-24</sub>

- **[eutrya](https://github.com/hellozenstrategist-lab/eutrya)** — Jev-native AI security harness for autonomous research, multi-agent swarms, persistent hunt boards, and long-running agent workflows. CLI-first, open source, and built for authorized security research. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · hellozenstrategist-lab · `JS` · call site [`bin/eutrya.mjs`](https://github.com/hellozenstrategist-lab/eutrya/blob/HEAD/bin/eutrya.mjs), read 2026-09-24</sub>

- **[Evaluating and Benchmarking the System One Model Jev](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking)** — Code for an arXiv paper that runs Jev zero-shot on 37 public datasets as choices, nouls and scores, against two open-weight LLMs scored on the same requests, plus a sequential track where Jev picks one action per step in five environments such as ALFWorld, TextWorld and FrozenLake. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · AppliedMachineLearning-Lab · `Py` · `choice` · `noul` · `score` · call site [`jev_benchmarking/runner.py`](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking/blob/HEAD/jev_benchmarking/runner.py), read by a model 2026-11-10</sub>

- **[evoke](https://github.com/evoke-build/evoke)** — Software, by reflex. A sentence becomes a call of a small program, chosen by Jev, TypeSafe AI's classifier, and run only when it is sure enough. Reflexes are recipes anyone can write, share and improve. A CLI you talk to, a package manager for reflexes from git, and a TypeScript SDK.
  <sub>`Project` · ★10+ · evoke-build · `Rs` · call site [`crates/evoke-adapters/src/systemone.rs`](https://github.com/evoke-build/evoke/blob/HEAD/crates/evoke-adapters/src/systemone.rs), read 2026-09-24</sub>

- **[Flick](https://github.com/bgivenb/flick-computer-use)** — Local stdio MCP server that runs whole browser and macOS goals: each observe-decide-act step asks Jev a choice over actions keyed by observed element IDs, plus choices for which field and value to fill. Playwright browser driver and a Swift Accessibility driver. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · bgivenb · `TS` · `Swift` · `choice` · `noul` · call site [`src/providers/typesafe.ts`](https://github.com/bgivenb/flick-computer-use/blob/HEAD/src/providers/typesafe.ts), read by a model 2026-10-24</sub>

- **[Forma](https://github.com/GPTchatly/Forma)** — Local-first website and app UI builder: you describe a site, and Jev picks its design settings, component variants, typed fields, panels and section order with choice questions; you edit the result and export standalone HTML. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · GPTchatly · `JS` · `choice` · call site [`server/jev.mjs`](https://github.com/GPTchatly/Forma/blob/HEAD/server/jev.mjs), read by a model 2026-12-18</sub>

- **[gpui-agent](https://github.com/stolinski/gpui-agent)** — Lets Jev drive a native GPUI app toward a goal: the runner reads GPUI's accessibility tree, asks Jev one Choice over the actions the snapshot supports (click, type a supplied value, scroll), sends real native input and stops on a check, a limit or low confidence. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · stolinski · `Rs` · `Py` · `TS` · `choice` · call site [`python/gpui_agent/jev.py`](https://github.com/stolinski/gpui-agent/blob/HEAD/python/gpui_agent/jev.py), read by a model 2026-11-01 · ⚠ `one commit`</sub>

- **[Harness Router](https://github.com/Protocol-Lattice/harness-router)** — Picks the next tool inside an existing agent loop: given a goal, observation and tool list, Jev returns a tool choice with confidence or a fallback to the host planner. Caches reusable choices, offers optional MCTS, and hooks into Codex and other harnesses or runs as an MCP server. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · protocol-lattice · `Py` · `choice` · call site [`src/harness_router/config.py`](https://github.com/Protocol-Lattice/harness-router/blob/HEAD/src/harness_router/config.py), read by a model 2026-10-24</sub>

- **[hearth-jev-rental-search](https://github.com/Nancy-Chauhan/hearth-jev-rental-search)** — Autonomous multi-source rental search powered by TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · nancy-chauhan · `JS` · call site [`jev_ultrafast/model.py`](https://github.com/Nancy-Chauhan/hearth-jev-rental-search/blob/HEAD/jev_ultrafast/model.py), read 2026-09-22</sub>

- **[Hermes Switchyard](https://github.com/bgrablin/hermes-switchyard)** — Hermes Agent plugin that hands a session's small decisions to Jev and acts on the answers within limits you set: the reasoning effort each turn needs, which skill to load, which control to click in computer use, and re-ranking past-session search, with a local receipt of each. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · bgrablin · `Py` · `choice` · `noul` · `score` · call site [`hermes_switchyard/client.py`](https://github.com/bgrablin/hermes-switchyard/blob/HEAD/hermes_switchyard/client.py), read by a model 2026-11-07</sub>

- **[jcr](https://github.com/NiazMorshed2007/jcr)** — A Jev-powered resolver for agent harnesses to find deterministic commands and their context in a nested capability tree. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · niazmorshed2007 · `JS` · call site [`src/jcr/jev.ts`](https://github.com/NiazMorshed2007/jcr/blob/HEAD/src/jcr/jev.ts), read 2026-09-22</sub>

- **[Jev Browser Bridge](https://github.com/lexmount/jev-browser-bridge)** — Runs a Jev browser agent on any CDP browser, even ones that never draw a page: it reads the DOM rather than positions and asks Jev one choice for the operation and one for its target. The author reports 59–65% on 172 MiniWoB++ episodes across six browsers, against 24–31% for a position reader. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · lexmount · `Py` · `choice` · call site [`jev_browser_bridge/model.py`](https://github.com/lexmount/jev-browser-bridge/blob/HEAD/jev_browser_bridge/model.py), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[Jev Desktop](https://github.com/jacks3tr/jev-desktop)** — Lets AI agents hand off Windows desktop tasks through MCP or a command line: it observes the windows, and Jev chooses which control to click, type into or navigate to next from the candidates on screen, with a NONE option, so the agent gets a result or a request for help instead of every click. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · jacks3tr · `Py` · `choice` · call site [`src/jev_desktop/policy.py`](https://github.com/jacks3tr/jev-desktop/blob/HEAD/src/jev_desktop/policy.py), read by a model 2026-11-07</sub>

- **[JEV Jornada](https://github.com/caio-moliveira/workshop-jev)** — Workshop sales agent in LangGraph, in Portuguese, whose decisions (three guardrail nouls, a choice of which of seven queries answers the question, three nouls checking the reply is faithful) go to Jev, to an OpenAI or Anthropic LLM, or both, comparing accuracy, latency, tokens and cost. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · caio-moliveira · `Py` · `noul` · `choice` · call site [`backend/app/providers/jev.py`](https://github.com/caio-moliveira/workshop-jev/blob/HEAD/backend/app/providers/jev.py), read by a model 2026-11-03 · ⚠ `no licence` `3rd-party key`</sub>

- **[jev plays snake](https://github.com/sorrycc/typesafe-snake)** — Snake played in real time by Jev: code works out the legal moves and exact facts about each (food distance, reachable cells by flood fill, dead ends), and Jev picks one with a single choice question per tick; a late answer keeps the snake going straight. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · sorrycc · `TS` · `choice` · call site [`server/index.ts`](https://github.com/sorrycc/typesafe-snake/blob/HEAD/server/index.ts), read by a model 2026-12-04 · ⚠ `one commit` `no licence`</sub>

- **[Jev tutorial (FastCampus)](https://github.com/teddylee777/fastcampus-jev)** — Korean course that attaches Jev to a DeepAgents (LangGraph) agent through OpenRouter, with 13 notebooks and a sample app: Jev picks tools, acts as a guardrail and gates risky actions, while the LLM does the talking. <sub>(written by a model)</sub>
  <sub>`Tutorial` · ★10+ · teddylee777 · `Py` · `choice` · `noul` · `score` · call site [`jev_agent/jev.py`](https://github.com/teddylee777/fastcampus-jev/blob/HEAD/jev_agent/jev.py), read by a model 2026-12-11</sub>

- **[Jev Voice Control](https://github.com/Ayushmaniar/jev-voice-computer-use)** — Windows push-to-talk app: hold Right Ctrl and speak, and it acts in the foreground window, asking Jev with choice questions which action and target match what you said. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Ayushmaniar · `Py` · `choice` · call site [`voice_control/core.py`](https://github.com/Ayushmaniar/jev-voice-computer-use/blob/HEAD/voice_control/core.py), read by a model 2026-12-25</sub>

- **[Jev Workflows](https://github.com/integrate-your-mind/jev-codex-plugin)** — Codex and Claude Code plugin whose MCP tools put an agent's small judgements to Jev: classify a decision among the candidates it has, diagnose a failed command from its evidence, check whether evidence supports a completion claim and each acceptance criterion, or ask typed questions about one state. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · integrate-your-mind · `TS` · `choice` · `noul` · `score` · call site [`source/jev-workflows/src/contracts.ts`](https://github.com/integrate-your-mind/jev-codex-plugin/blob/HEAD/source/jev-workflows/src/contracts.ts), read by a model 2026-11-04</sub>

- **[jev-agent-browser](https://github.com/forvela/jev-agent-browser)** — Fast, bounded browser agents powered by Jev and agent-browser — typed actions, research, classification, and safe orchestration. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · forvela · `JS` · call site [`src/decision.js`](https://github.com/forvela/jev-agent-browser/blob/HEAD/src/decision.js), read 2026-09-22</sub>

- **[Jev-as-Policy](https://github.com/YuanKJing/Jev-as-Policy)** — The highly anticipated open-source repository for JEV as Policy enables one-click setup of the simulation environment. Evaluations of Astra + JEV on benchmarks such as RoboTwin will also be released soon. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · yuankjing · `Py` · call site [`jev_policy.py`](https://github.com/YuanKJing/Jev-as-Policy/blob/HEAD/jev_policy.py), read 2026-09-24</sub>

- **[jev-askable-arm](https://github.com/TarunTomar122/jev-askable-arm)** — Zero-shot English goals on a sim Franka. Jev chains hardcoded primitives. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · taruntomar122 · `Py` · call site [`jev_robotics/common.py`](https://github.com/TarunTomar122/jev-askable-arm/blob/HEAD/jev_robotics/common.py), read 2026-09-22</sub>

- **[jev-autopilot](https://github.com/arielweinberger/jev-autopilot)** — This demo uses Jev from TypeSafe AI to autonomously fly a drone in a random city from point A to point B, avoiding obstacles along the way. A trip costs $0.01. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · arielweinberger · `TS` · call site [`server/pilot.ts`](https://github.com/arielweinberger/jev-autopilot/blob/HEAD/server/pilot.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-bot](https://github.com/bl888m/jev-bot)** — JEV-powered market decision bot for stocks, crypto and memes. State in, BUY/SELL/HOLD/AVOID out, paper by default <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · bl888m · `Py` · call site [`jev_bot/jev.py`](https://github.com/bl888m/jev-bot/blob/HEAD/jev_bot/jev.py), read 2026-09-24</sub>

- **[jev-browse](https://github.com/danielnc/jev-browse)** — Helpers for browser-harness that let Claude Code or Codex hand off a whole website sub-task in one fast_run call, with each step decided by Jev and a typed reason returned when it must stop. A port of browser-use/jev-ultrafast; the author reports 1.6–3.0x faster and 2.1–5.3x cheaper runs. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · danielnc · `Py` · call site [`jev_browse/config.py`](https://github.com/danielnc/jev-browse/blob/HEAD/jev_browse/config.py), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[jev-browser](https://github.com/openqa-cn/jev-browser)** — Jev Browser — indexed browser automation. Jev chooses the control, Playwright acts. A CodexQA skill. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · openqa-cn · `TS` · call site [`src/jev.ts`](https://github.com/openqa-cn/jev-browser/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[jev-browser](https://github.com/polku-learning/jev-browser)** — One grounded Jev/Playwright core: typed SDK, persistent CLI, and MCP server with native browser operations and deterministic assertions. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · tontoko · `JS` · call site [`src/decision.ts`](https://github.com/polku-learning/jev-browser/blob/HEAD/src/decision.ts), read 2026-09-24</sub>

- **[jev-browser-skill](https://github.com/hqman/jev-browser-skill)** — An isolated Playwright Chromium driven by Jev: a coding agent runs a narrowly scoped browser goal and Jev chooses the in-page actions, through the Vercel AI Gateway by default or TypeSafe's API directly.
  <sub>`Plugin` · ★10+ · hqman · `TS` · call site [`src/jev-model.ts`](https://github.com/hqman/jev-browser-skill/blob/HEAD/src/jev-model.ts), read 2026-09-24</sub>

- **[jev-code](https://github.com/rhighs/jev-code)** — A Rust coding agent and AST synthesizer: at each step a decision model, Jev by default, picks one of the options its code defines, and the code it generates is checked before it is written to disk. It also classifies piped diffs or logs from the shell and serves its decisions over HTTP and MCP. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · rhighs · `Rs` · call site [`crates/jev-core/src/client.rs`](https://github.com/rhighs/jev-code/blob/HEAD/crates/jev-core/src/client.rs), read by a model 2026-12-17</sub>

- **[jev-cua](https://github.com/ronadin2002/jev-cua)** — Voice and text control for macOS. One floating bar, live UI action selection with Jev, and a continuous observe–act–verify loop. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · ronadin2002 · `Swift` · call site [`Sources/Core.swift`](https://github.com/ronadin2002/jev-cua/blob/HEAD/Sources/Core.swift), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-desktop](https://github.com/yikangy873-gif/jev-desktop)** — TypeSafe Jev action selection inside Codex Computer Use <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · yikangy873-gif · `JS` · call site [`plugins/jev-desktop/scripts/bridge-server.mjs`](https://github.com/yikangy873-gif/jev-desktop/blob/HEAD/plugins/jev-desktop/scripts/bridge-server.mjs), read 2026-09-22</sub>

- **[jev-doom-agent](https://github.com/lukaske/jev-doom-agent)** — A browser-native Doom agent experiment with structured spatial state, composable AI controls, live decision telemetry, and a Chocolate Doom WebAssembly runtime. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · lukaske · `TS` · call site [`server/typesafe.ts`](https://github.com/lukaske/jev-doom-agent/blob/HEAD/server/typesafe.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-ego](https://github.com/romaluev/jev-ego)** — TypeScript browser agent for the ego lite browser with Jev Ultrafast's indexed action space: given a goal and a numbered table of page elements, it asks Jev with choice questions which operation to take (click, type or select) and on which element. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · romaluev · `TS` · `choice` · call site [`src/model.ts`](https://github.com/romaluev/jev-ego/blob/HEAD/src/model.ts), read by a model 2026-12-05</sub>

- **[jev-for-all](https://github.com/emirbartu/jev-for-all)** — Connects Jev to OpenCode, Claude Code, Hermes and pi through one shared decision contract: Jev picks the model tier from the first prompt, which skill to load and which tools a step needs, and can start a lean session without skills or MCP servers. It does nothing when Jev is slow or unsure. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · emirbartu · `TS` · `choice` · `noul` · call site [`src/jev.ts`](https://github.com/emirbartu/jev-for-all/blob/HEAD/src/jev.ts), read by a model 2026-11-02</sub>

- **[jev-for-chrome](https://github.com/chy4pro/jev-for-chrome)** — Jev for Chrome: drives the tab you are looking at with TypeSafe Jev, a sub-second decision model. Community port of browser-use/jev-ultrafast, not affiliated with TypeSafe. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · chy4pro · `TS` · call site [`src/shared/providers/typesafe.ts`](https://github.com/chy4pro/jev-for-chrome/blob/HEAD/src/shared/providers/typesafe.ts), read 2026-09-22</sub>

- **[jev-harness](https://github.com/AntonioCoppe/jev-harness)** — Decision harness for TypeSafe Jev — confidence gates, shadow mode, recipes, and evals. Claude CLI 48.9s → Jev 1.3s on the same row-filter job. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · antoniocoppe · `TS` · call site [`demos/proof/row-filter/run.ts`](https://github.com/AntonioCoppe/jev-harness/blob/HEAD/demos/proof/row-filter/run.ts), read 2026-09-22</sub>

- **[jev-harness](https://github.com/TypeSafeAI/jev-harness)** — A custom coding harness for TypeSafe AI's Jev: an LLM proposes, Jev answers narrow questions, code decides, every step leaves a receipt. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · typesafeai · `TS` · call site [`examples/host/jev-choice.ts`](https://github.com/TypeSafeAI/jev-harness/blob/HEAD/examples/host/jev-choice.ts), read 2026-09-24</sub>

- **[jev-kit](https://github.com/jonathanavis96/jev-kit)** — Claude Code kit: a PreToolUse guard where a free pre-filter passes about 93% of tool calls and Jev judges the rest (allow, warn, rewrite or block; fails open), sub-agent sizing, and Jev wired into file search, browsing and review. The author reports 9/9 browser runs at 0.0008 USD of Claude spend. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · jonathanavis96 · `Py` · `choice` · `noul` · call site [`vendor/jev-ultrafast/jev_ultrafast/model.py`](https://github.com/jonathanavis96/jev-kit/blob/HEAD/vendor/jev-ultrafast/jev_ultrafast/model.py), read by a model 2026-10-24 · ⚠ `vendor numbers`</sub>

- **[jev-libero](https://github.com/Dimweaker/jev-libero)** — Fine-grained robot control with Jev, physics previews, and configurable LIBERO tasks. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · dimweaker · `Py` · call site [`src/jev_libero/client.py`](https://github.com/Dimweaker/jev-libero/blob/HEAD/src/jev_libero/client.py), read 2026-09-22</sub>

- **[jev-macos-loop](https://github.com/jcpsimmons/jev-macos-loop)** — Computer-use agent for native macOS apps on Apple silicon: OmniParser CoreML, Apple Vision OCR and accessibility labels find a window's controls locally, and Jev picks the next action with a choice from the observed text, never pixels. Input is guarded, and benchmarks check results, not Jev's DONE. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · jcpsimmons · `JS` · call site [`src/providers.mjs`](https://github.com/jcpsimmons/jev-macos-loop/blob/HEAD/src/providers.mjs), read 2026-09-22</sub>

- **[jev-mail-classifier](https://github.com/parth-kp/jev-mail-classifier)** — Classify your inbox with Jev (TypeSafe's System One model) — tag, move, flag, and notify, all config-driven. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · parth-kp · `Py` · call site [`jev_mail/providers/typesafe_direct.py`](https://github.com/parth-kp/jev-mail-classifier/blob/HEAD/jev_mail/providers/typesafe_direct.py), read 2026-09-22</sub>

- **[jev-mcp](https://github.com/burnigtm/jev-mcp)** — MCP server that puts TypeSafe Jev on the coding loop in Cursor, Codex, and any MCP client <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · burnigtm · `TS` · call site [`src/typesafe.ts`](https://github.com/burnigtm/jev-mcp/blob/HEAD/src/typesafe.ts), read 2026-09-24</sub>

- **[jev-mcp](https://github.com/legostin/jev-mcp)** — MCP server that lets Claude Code, Codex and other agents drive a real Chrome browser: Jev answers choices, nouls and scores, such as which element is the departure-city input or whether a click worked; it acts when sure, retries reversible steps and asks the agent before anything irreversible. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · legostin · `TS` · `choice` · `noul` · `score` · call site [`src/core/jev/client.ts`](https://github.com/legostin/jev-mcp/blob/HEAD/src/core/jev/client.ts), read by a model 2026-11-09</sub>

- **[jev-mobile](https://github.com/Friedjof/jev-mobile)** — Fast structured Android control loops with TypeSafe Jev and Mobile MCP <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · friedjof · `Py` · call site [`src/jev_mobile/cli.py`](https://github.com/Friedjof/jev-mobile/blob/HEAD/src/jev_mobile/cli.py), read 2026-09-22</sub>

- **[jev-mobile](https://github.com/xinwang-nwpu/jev-mobile)** — One TypeSafe Jev decision per step over the A11Y tree, executed via ADB. No screenshots and ultra fast! <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · xinwang-nwpu · `Py` · call site [`jev_mobile/model.py`](https://github.com/xinwang-nwpu/jev-mobile/blob/HEAD/jev_mobile/model.py), read 2026-09-24</sub>

- **[jev-pilot](https://github.com/akramovic1/jev-pilot)** — Claude Code plugin that asks Jev about each prompt before the turn: which reasoning effort it needs, which model and effort a subagent should get, whether to work directly, delegate or run in parallel, and which one skill applies. It raises effort once when tool calls keep failing. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · akramovic1 · `TS` · `choice` · `noul` · call site [`hooks/model-router.policy.ts`](https://github.com/akramovic1/jev-pilot/blob/HEAD/hooks/model-router.policy.ts), read by a model 2026-11-04</sub>

- **[jev-realtime-trading](https://github.com/rthomas24/jev-realtime-trading)** — Paper trading agents on a live tape, decided every second by TypeSafe's Jev (System One). Electron desktop app. <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · rthomas24 · `TS` · call site [`src/core/realtime/jev.ts`](https://github.com/rthomas24/jev-realtime-trading/blob/HEAD/src/core/realtime/jev.ts), read 2026-09-22</sub>

- **[jev-reflex-autonomy-lab](https://github.com/khordoo/jev-reflex-autonomy-lab)** — Multi-drone autonomy lab demonstrating TypeSafe Jev reflex decisions with optional System 2 strategy guidance.
  <sub>`Project` · ★10+ · khordoo · `TS` · call site [`lib/reflex/jev-server.ts`](https://github.com/khordoo/jev-reflex-autonomy-lab/blob/HEAD/lib/reflex/jev-server.ts), read 2026-09-22</sub>

- **[jev-robot-control](https://github.com/openroboto-ai/jev-robot-control)** — Jev against two LLMs on direct Cartesian control of an xArm7 in MuJoCo — intent, movement and gripper each step — with recorded responses, trajectories and replays. One seed-0 trial per controller, not a success rate.
  <sub>`Benchmark` · ★10+ · openroboto-ai · `Py` · call site [`incremental-comparisons/20260919-193012-198478-0/sources/incremental_policy.py`](https://github.com/openroboto-ai/jev-robot-control/blob/HEAD/incremental-comparisons/20260919-193012-198478-0/sources/incremental_policy.py), read 2026-09-24 · author's conclusion: inconclusive (author-stated, not reproduced here) · ⚠ `one commit`</sub>

- **[jev-sim-use](https://github.com/Ryu0118/jev-sim-use)** — Navigator for the iOS Simulator and Android devices built on sim-use: given a goal, each step is one Jev request asking which on-screen operation and target come next, whether that step finishes the goal and whether a tap is irreversible. When unsure it stops and leaves a session for your agent. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Ryu0118 · `Swift` · `choice` · `noul` · call site [`Sources/JevSimUseKit/Agent/JevStepPlanner.swift`](https://github.com/Ryu0118/jev-sim-use/blob/HEAD/Sources/JevSimUseKit/Agent/JevStepPlanner.swift), read by a model 2026-11-03</sub>

- **[jev-skill-router](https://github.com/shimo4228/jev-skill-router)** — Claude Code hook asking Jev which installed skill fits each prompt: a choice ranks all skills beside three noul gates, then a choice and a noul per skill judge the top three, none suggested under 0.30. Shadow mode only logs; in the author's week, 28 of 539 suggestions were followed by that skill. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · shimo4228 · `Py` · call site [`scripts/jev_client.py`](https://github.com/shimo4228/jev-skill-router/blob/HEAD/scripts/jev_client.py), read 2026-09-22 · ⚠ `measured, not adopted`</sub>

- **[jev-skill-suggester](https://github.com/win4r/jev-skill-suggester)** — 用 TypeSafe Jev 推荐已安装 Skill / Bounded installed-skill recommendations with TypeSafe Jev. Python CLI, Codex skill, bilingual docs and live examples. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · win4r · `Py` · call site [`scripts/jev_client.py`](https://github.com/win4r/jev-skill-suggester/blob/HEAD/scripts/jev_client.py), read 2026-09-22</sub>

- **[jev-tetris](https://github.com/trungdq88/jev-tetris)** — Jev play Tetris in real-time against other AI models <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · trungdq88 · `JS` · call site [`lib/typesafe.mjs`](https://github.com/trungdq88/jev-tetris/blob/HEAD/lib/typesafe.mjs), read 2026-09-22 · ⚠ `no licence`</sub>

- **[jev-tool-router](https://github.com/jackbarunz/jev-tool-router)** — Jev-powered MCP tool routing for Codex <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · jackbarunz · `JS` · call site [`scripts/setup-codex.mjs`](https://github.com/jackbarunz/jev-tool-router/blob/HEAD/scripts/setup-codex.mjs), read 2026-09-22</sub>

- **[jev-ui-test](https://github.com/buer2233/jev-ui-test)** — UI test framework, a fork of jev-ultrafast: natural-language YAML cases run by pytest, Jev picks each step's action and target, and semantic assertions ask one `noul` per atomic claim about the page, with thresholds left in test code. The author reports a 458 ms median per action decision. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · buer2233 · `Py` · `noul` · call site [`jev_ultrafast/framework/judge.py`](https://github.com/buer2233/jev-ui-test/blob/HEAD/jev_ultrafast/framework/judge.py), read by a model 2026-10-28 · ⚠ `vendor numbers`</sub>

- **[jev-ultrafast-mcp](https://github.com/jiawei686/jev-ultrafast-mcp)** — Hand a whole browser task off in one call: a decision model drives the page server-side, so a flow costs one call, not a turn per click. Ref-based element tables, code-checked assertions, zero-model macro replay, over the Chrome DevTools Protocol. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · jiawei686 · `Py` · call site [`jev_ultrafast_mcp/config.py`](https://github.com/jiawei686/jev-ultrafast-mcp/blob/HEAD/jev_ultrafast_mcp/config.py), read 2026-09-24</sub>

- **[jev-use](https://github.com/shitianfang/jev-use)** — An agent plugin that hands steps needing no text output to Jev instead of the main model.
  <sub>`Plugin` · ★10+ · shitianfang · `JS` · call site [`src/backends/typesafe.ts`](https://github.com/shitianfang/jev-use/blob/HEAD/src/backends/typesafe.ts), read 2026-09-22</sub>

- **[Jev_Star](https://github.com/sc2musa/Jev_Star)** — StarCraft II macro and micro with Jev selecting actions and optional LLM planning, with a paper and full recorded winning games.
  <sub>`Project` · ★10+ · sc2musa · `Py` · call site [`macro/sc2_rl_agent/starcraftenv_test/agent/jev_agent.py`](https://github.com/sc2musa/Jev_Star/blob/HEAD/macro/sc2_rl_agent/starcraftenv_test/agent/jev_agent.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[JevAgentHarness](https://github.com/JevAgentHarness/JevAgentHarness)** — Local OpenAI-compatible proxy for coding agents: before each step it asks Jev whether the agent's next step is routine or hard and sends it to a cheap or strong model, and optional decision points predict the tool, accept a finish, flag a stuck agent or give risky commands a second look. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · JevAgentHarness · `Py` · `choice` · call site [`src/jevagentharness/decision.py`](https://github.com/JevAgentHarness/JevAgentHarness/blob/HEAD/src/jevagentharness/decision.py), read by a model 2026-11-27 · ⚠ `vendor numbers`</sub>

- **[jevalyn](https://github.com/Ray-Hughes/jevalyn)** — The decision layer for your Rails app. A Rails-native wrapper around TypeSafe's Jev System One API: typed, calibrated decisions in your control flow. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · ray-hughes · `Rb` · call site [`lib/jevalyn/configuration.rb`](https://github.com/Ray-Hughes/jevalyn/blob/HEAD/lib/jevalyn/configuration.rb), read 2026-09-22</sub>

- **[Jevbridge](https://github.com/tacticodotsi/Jevbridge)** — ACP and MCP adapter that bridges TypeSafe Jev with any LLM — computer use and typed decisions alongside Codex, Claude, Grok, and OpenCode. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · gamesonrblx · `TS` · call site [`src/types.ts`](https://github.com/tacticodotsi/Jevbridge/blob/HEAD/src/types.ts), read 2026-09-24</sub>

- **[jevcraft](https://github.com/mrubens/jevcraft)** — Minecraft bot that beat the game from a fresh Survival world: at each step code lists up to fifteen priced options the bot can really take (cost in health and time, gain toward the goal, what was tried) and Jev picks one, with nouls and scores for checks such as whether a build fits a request. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · mrubens · `JS` · `choice` · `noul` · `score` · call site [`src/typesafe.js`](https://github.com/mrubens/jevcraft/blob/HEAD/src/typesafe.js), read by a model 2026-11-07</sub>

- **[JevDo](https://github.com/yinhong-zhou/jevdo)** — Loop for DeepSeek Harness (DSH) in which Jev decides each step: run a saved, validated Action (a command or script bound to a project), call the main model, ask for clarification or finish. The main model handles new problems and saves reusable Actions for later sessions. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · yinhong-zhou · `TS` · `choice` · call site [`src/decision.ts`](https://github.com/yinhong-zhou/jevdo/blob/HEAD/src/decision.ts), read by a model 2026-11-01</sub>

- **[jevgpt](https://github.com/Bewinxed/jevgpt)** — A chatbot built on a model that cannot generate text (TypeSafe AI's Jev, driven autoregressively) <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · bewinxed · `TS` · call site [`src/jevgpt/sampler.py`](https://github.com/Bewinxed/jevgpt/blob/HEAD/src/jevgpt/sampler.py), read 2026-09-22</sub>

- **[JevLight](https://github.com/usail-hkust/jevlight)** — Traffic signal control in SUMO simulation with Jev, on LLMLight and CoLLMLight's conventions: each junction's queues and waiting times are the state and one choice question picks the next phase; CoJevLight adds the neighbouring junctions, and a noul on congestion can be logged. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · usail-hkust · `Py` · `choice` · `noul` · call site [`jevlight/jev_client.py`](https://github.com/usail-hkust/jevlight/blob/HEAD/jevlight/jev_client.py), read by a model 2026-11-07 · ⚠ `no licence`</sub>

- **[jevloop](https://github.com/zjunlp/JevLoop)** — The agent loop where decisions don't cost a large language model call. Zero deps, runs offline, no API key needed. <sub>(earlier upstream description)</sub>
  <sub>`Project` · ★10+ · zjunlp · `TS` · call site [`bench/compare.ts`](https://github.com/zjunlp/JevLoop/blob/HEAD/bench/compare.ts), read 2026-09-22</sub>

- **[jevloop](https://github.com/parkavenue9639/jevloop)** — A Jev-driven general-purpose agent harness for faster, lower-cost execution, with built-in side-by-side experiments against LLM-only agents. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · parkavenue9639 · `Py` · call site [`backend/jevloop/decision/laya.py`](https://github.com/parkavenue9639/jevloop/blob/HEAD/backend/jevloop/decision/laya.py), read by a model 2026-11-05</sub>

- **[jevplayspokemon](https://github.com/anxkhn/JevPlaysPokemon)** — Jev plays Generation 3 Pokémon via Showdown and a real FireRed ROM. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · anxkhn · `TS` · call site [`jev.js`](https://github.com/anxkhn/JevPlaysPokemon/blob/HEAD/jev.js), read 2026-09-22</sub>

- **[Jevry](https://github.com/michaelswissa/jevry)** — Open-source desktop browser that works through websites from a plain-language task: a text model plans, Jev picks each action as a choice among what the browser can actually execute (never generated JavaScript or selectors), and Chromium acts with visible steps and stop controls. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · michaelswissa · `TS` · `choice` · call site [`desktop/jev-direct-plan.ts`](https://github.com/michaelswissa/jevry/blob/HEAD/desktop/jev-direct-plan.ts), read by a model 2026-10-24</sub>

- **[jevscape](https://github.com/Skyvern-AI/jevscape)** — RuneBench harness for TypeSafe's Jev: bounded action catalog, tick-mode controller and a live dashboard <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · skyvern-ai · `TS` · call site [`agents/jev/jev-client.ts`](https://github.com/Skyvern-AI/jevscape/blob/HEAD/agents/jev/jev-client.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[JevScout](https://github.com/hqman/JevScout)** — A coding-agent skill that hunts jobs on real company sites: Chrome sees and acts, Jev scores every link and posting, and the host LLM never picks what to click.
  <sub>`Plugin` · ★10+ · hqman · `Py` · call site [`jev_job_hunter/jev.py`](https://github.com/hqman/JevScout/blob/HEAD/jev_job_hunter/jev.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[Jevspresso](https://github.com/statelyai/jevspresso)** — Simulated espresso bar where an XState machine models what the bar can physically do and Jev picks the next barista action from the events the machine accepts right now, through @xstate/jev. Orders are typed in plain English, and you can break the equipment and watch Jev cope. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · statelyai · `TS` · `choice` · call site [`src/lib/jev.ts`](https://github.com/statelyai/jevspresso/blob/HEAD/src/lib/jev.ts), read by a model 2026-11-01 · ⚠ `no licence`</sub>

- **[jevwright](https://github.com/Ice-Hazymoon/jevwright)** — Browser tests for business flows written as the steps a user takes: Jev picks the control each step means on the live page, the path is recorded, and later runs replay it without a model. Your code, not the model, decides pass or fail, through declared requests, verify callbacks and invariants. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · Ice-Hazymoon · `TS` · `choice` · call site [`src/models.ts`](https://github.com/Ice-Hazymoon/jevwright/blob/HEAD/src/models.ts), read by a model 2026-11-03</sub>

- **[jot](https://github.com/runta-dev/jot)** — The first general-purpose System One agent for Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · runta-dev · `TS` · call site [`packages/jev-core/src/typesafe.ts`](https://github.com/runta-dev/jot/blob/HEAD/packages/jev-core/src/typesafe.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[laya-browser-agent](https://github.com/ChenneyZhuang/laya-browser-agent)** — Local, open-source Jev alternative: browser agent decisions with Laya (System One model) on your own machine. No cloud, no API key. Playwright/CDP, MCP-friendly. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · ★10+ · chenneyzhuang · `Py` · cited file [`examples/diagnostics/jev_flow_h2h.py`](https://github.com/ChenneyZhuang/laya-browser-agent/blob/HEAD/examples/diagnostics/jev_flow_h2h.py), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[laya-jev-GraphRAG](https://github.com/bodepudimuneendra-netizen/ConsciousDB)** — Agentic GraphRAG engine using swappable System One decision models (local Laya / cloud Jev). Features a complete 4-phase pipeline (Ingestion, Pre-Retrieval, Traversal, Post-Retrieval) and evaluation across Neo4j, Memgraph, Apache AGE, and Kùzu driven by a custom A* traversal algorithm.
  <sub>`Project` · ★10+ · bodepudimuneendra-netizen · `Py` · call site [`graphrag_neo4j_laya/graphrag/models/jev.py`](https://github.com/bodepudimuneendra-netizen/ConsciousDB/blob/HEAD/graphrag_neo4j_laya/graphrag/models/jev.py), read 2026-09-24</sub>

- **[live-jev](https://github.com/vinilana/live-jev)** — 2D autonomous car simulation in the browser, driven by TypeSafe's Jev decision model <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · vinilana · `JS` · call site [`server.js`](https://github.com/vinilana/live-jev/blob/HEAD/server.js), read 2026-09-22 · ⚠ `no licence`</sub>

- **[live-jev](https://github.com/okinaaudio/live-jev)** — Control Ableton Live with one short sentence (Japanese / English). Summon with ⌘⇧Space, type or dictate, done. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · okinaaudio · `Py` · call site [`daemon.py`](https://github.com/okinaaudio/live-jev/blob/HEAD/daemon.py), read 2026-09-24</sub>

- **[macos-computer-use-kit](https://github.com/Sur-Cai/macos-computer-use-kit)** — AX-first computer use for AI agents on macOS with optional Jev (TypeSafe System One) semantic guards: calibrated target/input judgments before an irreversible action, decisions kept in code. Accessibility-tree targeting, window-scoped input, clipboard-safe paste, read-back verification…
  <sub>`Plugin` · ★10+ · sur-cai · `Py` · call site [`src/macos_computer_use/jev.py`](https://github.com/Sur-Cai/macos-computer-use-kit/blob/HEAD/src/macos_computer_use/jev.py), read 2026-09-24</sub>

- **[mario-jev](https://github.com/shantanugoel/mario-jev)** — A prototype that plays Super Mario Bros.: Jev reads structured RAM observations and answers focused questions about moving and jumping, and code turns the answers into controller buttons.
  <sub>`Project` · ★10+ · shantanugoel · `Py` · call site [`src/mario_jev/policy.py`](https://github.com/shantanugoel/mario-jev/blob/HEAD/src/mario_jev/policy.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[multi-uav-jev](https://github.com/yongld/multi-uav-jev)** — Not Jev: a MuJoCo simulation of a drone fleet in which each aircraft's worker sends Jev-shaped Choice questions about its next manoeuvre, worded for its role (track, block, intercept, support), to a local NeoHorse-Jev-4B endpoint; deterministic code keeps navigation, braking and separation. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · ★10+ · yongld · `Py` · `choice` · cited file [`sim/duel_tactics.py`](https://github.com/yongld/multi-uav-jev/blob/HEAD/sim/duel_tactics.py), read by a model 2026-11-05 · ⚠ `not Jev itself`</sub>

- **[OmniJev](https://github.com/shapsider/OmniJev)** — OmniJev — multimodal finite-choice decision interface and MuJoCo embodied workbench: trajectory replays, decision probes, benchmark panels, 60s walkthrough. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · shapsider · `Py` · call site [`embodied/src/embodied_jev/policies.py`](https://github.com/shapsider/OmniJev/blob/HEAD/embodied/src/embodied_jev/policies.py), read 2026-09-24</sub>

- **[omo-jev-plugin](https://github.com/brianhong-dev/omo-jev-plugin)** — Plugin for the OmO and senpi coding agents that asks Jev which loaded skill and next tool fit the task, whether recent results repeat a failure and whether the work looks complete; in act mode also which model and thinking level to use and whether to block a tool call. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · brianhong-dev · `TS` · `noul` · `choice` · `score` · call site [`src/decision.ts`](https://github.com/brianhong-dev/omo-jev-plugin/blob/HEAD/src/decision.ts), read by a model 2026-11-01</sub>

- **[OneVOneJev](https://github.com/emrickgarrett/OneVOneJev)** — A browser 1v1 FPS where every decision tick judges movement, view angle, aim, fire and jump.
  <sub>`Project` · ★10+ · `TS` · `choice` · call site [`server/src/jev.ts`](https://github.com/emrickgarrett/OneVOneJev/blob/HEAD/server/src/jev.ts), read 2026-09-22 · ⚠ `code untested` `no licence`</sub>

- **[OpenStreetDrive](https://github.com/BrendanH18/OpenStreetDrive)** — Driving simulator on real Canadian streets built from OpenStreetMap, with traffic, transit and pedestrians. Jev can drive: for each moment it gets the scene as state and chooses the next manoeuvre from choice questions, and every drive is recorded so you can rewind and see why it chose. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · brendanh18 · `Py` · `choice` · call site [`jev/client.py`](https://github.com/BrendanH18/OpenStreetDrive/blob/HEAD/jev/client.py), read by a model 2026-11-07</sub>

- **[optim-jev](https://github.com/Oqura-ai/optim-jev)** — Claude Code plugin (Codex too) with three Jev tools: jev-compacter asks which stale tool calls and outputs can be dropped when context is compacted, jev-router picks a model and effort for each subagent, and jev-skills sends a short relevant skill list per prompt instead of the whole catalog. <sub>(written by a model)</sub>
  <sub>`Plugin` · ★10+ · Oqura-ai · `Py` · `noul` · call site [`src/optim_jev/tools/jev_compacter/jev.py`](https://github.com/Oqura-ai/optim-jev/blob/HEAD/src/optim_jev/tools/jev_compacter/jev.py), read by a model 2026-10-30</sub>

- **[pi-heed](https://github.com/Nyarlathoteppppp/pi-heed)** — Runtime constraints for the pi coding agent: checks every side-effecting tool call against what you said, before it runs. Powered by TypeSafe Jev. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · nyarlathoteppppp · `TS` · call site [`bench/jev-lab.ts`](https://github.com/Nyarlathoteppppp/pi-heed/blob/HEAD/bench/jev-lab.ts), read 2026-09-22</sub>

- **[pi-jev](https://github.com/TheoOliveira/pi-jev)** — Semantic tool routing and typed System One decisions for the Pi coding agent using TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · theooliveira · `TS` · call site [`src/jev.ts`](https://github.com/TheoOliveira/pi-jev/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[pi-jev-auto-mode](https://github.com/jomatsu/pi-jev-auto-mode)** — Jev (TypeSafe System One) backed auto mode for the Pi coding agent: semantically auto-approves bash, write, and edit tool calls and fails closed when a decision cannot be made. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · jomatsu · `TS` · call site [`src/jev/transport.ts`](https://github.com/jomatsu/pi-jev-auto-mode/blob/HEAD/src/jev/transport.ts), read 2026-09-22</sub>

- **[playjev](https://github.com/filedcom/playjev)** — Fast, typed browser automation powered by Jev and Playwright <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · filedcom · `TS` · call site [`src/jev/client.ts`](https://github.com/filedcom/playjev/blob/HEAD/src/jev/client.ts), read 2026-09-24</sub>

- **[public-browser](https://github.com/Silbercue/public-browser)** — Lets Claude Code and Cursor drive Chrome. Browse your real profile: -30% tokens, -25% cost, -41% tool calls, -34% tool defs, +40% faster. Direct CDP, a11y-tree refs, server-side plan executor. MIT, no paid tier.
  <sub>`Plugin` · ★10+ · silbercue · `TS` · call site [`examples/jev-loop.mjs`](https://github.com/Silbercue/public-browser/blob/HEAD/examples/jev-loop.mjs), read 2026-09-24 · ⚠ `unverified claims`</sub>

- **[Reflex](https://github.com/datadog-labs/reflex)** — Rust library for control loops on observability data: Datadog metrics and Toto forecasts become typed state, Jev recommends an action as a choice, such as Open, Probe or NoChange for a circuit, and the executor applies it only when legality checks, guards and invariants allow. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · datadog-labs · `Rs` · `choice` · call site [`crates/reflex-typesafe/src/lib.rs`](https://github.com/datadog-labs/reflex/blob/HEAD/crates/reflex-typesafe/src/lib.rs), read by a model 2026-11-12</sub>

- **[RoboDiag Harness](https://github.com/yuebit/robodiag-harness)** — Diagnostic harness for ROS 2 robots in which Jev sorts each request into query, diagnosis, action or chat and, for a diagnosis, picks the next read-only evidence tool. Code requires a health test and a live measurement before a diagnosis ends, and a chat model explains the evidence. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · yuebit · `Py` · `choice` · call site [`src/robodiag_jev.py`](https://github.com/yuebit/robodiag-harness/blob/HEAD/src/robodiag_jev.py), read by a model 2026-11-01</sub>

- **[robojev](https://github.com/lykycy123/RoboJEV)** — Two-stage JEV control of a Franka Panda in MuJoCo <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · lykycy123 · `Py` · call site [`src/jev_vla_sim/config.py`](https://github.com/lykycy123/RoboJEV/blob/HEAD/src/jev_vla_sim/config.py), read 2026-09-22</sub>

- **[Sedum (npm: sedum-cli)](https://github.com/sedum-dev/sedum)** — Plain-English browser end-to-end tests next to Playwright code. In goal mode a Jev Choice picks each next operation (click, type, done or blocked) and its target; authored steps use a Choice per sentence; each verify claim is two Nouls (holds, contradicted). Playwright acts; code applies thresholds.
  <sub>`Project` · ★10+ · sedum-dev · `TS` · `choice` · `noul` · call site [`packages/provider-typesafe/src/index.ts`](https://github.com/sedum-dev/sedum/blob/HEAD/packages/provider-typesafe/src/index.ts), read 2026-09-30 · ⚠ `unverified claims` `self-submitted`</sub>

- **[smartmoney-cub](https://github.com/myc0576/SmartMoney-Cub)** — Read-only trading journal and review harness: Jev typed judgments, agent integration, and a reproducible finance benchmark. No orders, no advice. <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · myc0576 · `Py` · call site [`src/smartmoney_cub_harness/jev/direct.py`](https://github.com/myc0576/SmartMoney-Cub/blob/HEAD/src/smartmoney_cub_harness/jev/direct.py), read 2026-09-22 · author's conclusion: mixed (author-stated, not reproduced here)</sub>

- **[super-jev](https://github.com/Kevthetech143/super-jev)** — A small, extensible decision-to-action harness for TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · kevthetech143 · `Py` · call site [`skills/super-jev/superjev.py`](https://github.com/Kevthetech143/super-jev/blob/HEAD/skills/super-jev/superjev.py), read 2026-09-22</sub>

- **[System One Computer Use](https://github.com/brainstormity/system-one-computer-use)** — Prototype agent that drives a computer or an Android phone from screenshots: each step sends Jev the screen, the task and the history, Jev picks the next action (click, type, scroll, open a site or stop) and the text or site to use, and a Box question marks the element to click. <sub>(written by a model)</sub>
  <sub>`Project` · ★10+ · brainstormity · `Py` · `choice` · call site [`jev_agent.py`](https://github.com/brainstormity/system-one-computer-use/blob/HEAD/jev_agent.py), read by a model 2026-11-06</sub>

- **[trade-jev](https://github.com/justinhe16/trade-jev)** — Backtest Jev (TypeSafe) as a BUY/SELL/HOLD trader on NQ L10 order-book data <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · justinhe16 · `Py` · call site [`src/trade_jev/policies.py`](https://github.com/justinhe16/trade-jev/blob/HEAD/src/trade_jev/policies.py), read 2026-09-22</sub>

- **[tsai-sc](https://github.com/phyous/tsai-sc)** — Drives a 1990s real-time strategy game through keyboard and mouse, recording the action probabilities.
  <sub>`Project` · ★10+ · phyous · `Py` · call site [`tsai_sc/typesafe.py`](https://github.com/phyous/tsai-sc/blob/HEAD/tsai_sc/typesafe.py), read 2026-09-22</sub>

- **[typesafe-chess](https://github.com/TholeG/typesafe-chess)** — Chess where both players are TypeSafe's Jev model: every move is a typed Choice decision <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · tholeg · `JS` · call site [`jev-player.js`](https://github.com/TholeG/typesafe-chess/blob/HEAD/jev-player.js), read 2026-09-22</sub>

- **[typesafe-jev](https://github.com/gtaras7/typesafe-jev)** — Screen a folder of CVs with the TypeSafe Jev decision model: typed judgments, an editable policy, free re-scoring. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · gtaras7 · `TS` · call site [`cv-screen/src/cli.ts`](https://github.com/gtaras7/typesafe-jev/blob/HEAD/cv-screen/src/cli.ts), read 2026-09-22</sub>

- **[typesafe-playground](https://github.com/kavehmz/typesafe-playground)** — Interactive experiments with TypeSafe Jev, from support routing to 3D driving simulations with real AI decisions and visible sensor inputs. <sub>(upstream description)</sub>
  <sub>`Project` · ★10+ · kavehmz · `JS` · call site [`demo01/server.mjs`](https://github.com/kavehmz/typesafe-playground/blob/HEAD/demo01/server.mjs), read 2026-09-22 · ⚠ `no licence`</sub>

- **[typesafe-skill-router](https://github.com/DECRUX9812/typesafe-skill-router)** — TypeSafe (Jev) skill routing for Hermes Agent: names the one skill worth loading, before the model call. Opt-in, stdlib only, ~$0.001 per routed turn. <sub>(upstream description)</sub>
  <sub>`Plugin` · ★10+ · decrux9812 · `Py` · call site [`typesafe_router/client.py`](https://github.com/DECRUX9812/typesafe-skill-router/blob/HEAD/typesafe_router/client.py), read 2026-09-22</sub>

- **[When Jev Helps and Hurts](https://github.com/0xCavaliers/Jev_Workflow)** — Code for the paper "When Jev Helps and Hurts", which hands selected high-level decisions in OfficeQA Pro, ALFWorld and SpreadsheetBench agent workflows to Jev, such as picking the next action or checking a result, while the host LLM does the rest. <sub>(written by a model)</sub>
  <sub>`Benchmark` · ★10+ · 0xCavaliers · `Py` · `choice` · `noul` · call site [`skillopt/model/jev_client.py`](https://github.com/0xCavaliers/Jev_Workflow/blob/HEAD/skillopt/model/jev_client.py), read by a model 2026-12-11</sub>

- **[windtunnel](https://github.com/nekuda-ai/WindTunnel)** — A WebMCP benchmark, measures WebMCP against other browser-agent interfaces. <sub>(upstream description)</sub>
  <sub>`Benchmark` · ★10+ · nekuda-ai · `TS` · call site [`experiments/jev/frozen/arms/decision-providers.mjs`](https://github.com/nekuda-ai/WindTunnel/blob/HEAD/experiments/jev/frozen/arms/decision-providers.mjs), read 2026-09-22</sub>

- **[Agent Browser](https://github.com/caglarkc/agent-browser)** — Experimental browser execution layer for AI agents: it observes the page through its DOM controls, asks Jev to choose the next action from the candidate elements plus wait, scroll, done and blocked, executes it with Lightpanda and verifies the actual outcome, leaving high-level planning to an LLM. <sub>(written by a model)</sub>
  <sub>`Project` · caglarkc · `JS` · `choice` · call site [`lab/src/policy.mjs`](https://github.com/caglarkc/agent-browser/blob/HEAD/lab/src/policy.mjs), read by a model 2026-12-26 · ⚠ `vendor numbers`</sub>

- **[agent-fastpath](https://github.com/abhishekswe/agent-fastpath)** — Jev MCP server: a decision layer for coding agents, built on TypeSafe Jev (System One model). Ship gates, risk checks, file triage that keeps files out of context, and a safe headless browser, with calibrated confidence. For Claude Code, Codex, Cursor. <sub>(upstream description)</sub>
  <sub>`Plugin` · abhishekswe · `TS` · call site [`packages/provider-typesafe/src/client.ts`](https://github.com/abhishekswe/agent-fastpath/blob/HEAD/packages/provider-typesafe/src/client.ts), read 2026-09-22</sub>

- **[agi-jev-containment](https://github.com/carlosedm10/agi-jev-containment)** — AGI JEV Detection — local AI agent monitor: chain-level malicious-agent detection (TypeSafe Jev + Sentinel), escalate-only L1–L5 containment, Neo4j forensics, AngryRobot dashboard. HackSpain 2026. <sub>(upstream description)</sub>
  <sub>`Project` · carlosedm10 · `Py` · call site [`backend/app/classification/jev.py`](https://github.com/carlosedm10/agi-jev-containment/blob/HEAD/backend/app/classification/jev.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[android-jev](https://github.com/FZ2000/android-jev)** — MCP tool that controls an Android phone over adb: at each step it reads the screen and asks Jev which operation, target and app come next (choices), whether the goal is done, and whether the step is consequential and authorised (nouls), then checks the result before saying whether it worked. <sub>(written by a model)</sub>
  <sub>`Project` · FZ2000 · `Py` · `choice` · `noul` · call site [`src/phone_control/jev.py`](https://github.com/FZ2000/android-jev/blob/HEAD/src/phone_control/jev.py), read by a model 2026-11-24</sub>

- **[AskAway Model](https://github.com/KeepGlide/askaway-model)** — Local MCP service that hands the explicit choices of Claude Code, Claude Desktop and Codex to Jev: one choice between approaches the agent has raised, or batches to classify, verify, score or rank, with a confidence bar set by each query's risk, and logs every query and answer. <sub>(written by a model)</sub>
  <sub>`Plugin` · KeepGlide · `TS` · `choice` · `score` · `noul` · call site [`gateway/src/providers.json`](https://github.com/KeepGlide/askaway-model/blob/HEAD/gateway/src/providers.json), read by a model 2026-12-27</sub>

- **[AskJev](https://github.com/ranjan2829/AskJev)** — AskJev — Jev autopilot for any website + guard on irreversible clicks (TypeSafe System One, not Claude) <sub>(upstream description)</sub>
  <sub>`Project` · ranjan2829 · `TS` · call site [`mcp/src/jev-client.ts`](https://github.com/ranjan2829/AskJev/blob/HEAD/mcp/src/jev-client.ts), read 2026-09-24</sub>

- **[Astra + Jev: Fallout: New Vegas](https://github.com/0mis/astra-jev-new-vegas)** — Supervised agent controller that played Fallout: New Vegas's main story to its ending with keyboard and mouse input: Jev made the frequent bounded gameplay choices (routes, dialogue, VATS, equipment, Pip-Boy) as choice questions, while Astra built the controller, planned routes and fixed loops. <sub>(written by a model)</sub>
  <sub>`Project` · 0mis · `Py` · `choice` · call site [`jev_bridge.py`](https://github.com/0mis/astra-jev-new-vegas/blob/HEAD/jev_bridge.py), read by a model 2026-11-23</sub>

- **[Baton](https://github.com/Gane2506/baton)** — Agent orchestrator that takes an idea to reviewed, tested code with Claude Code and Codex CLI agents: Jev answers each decision point in the workflow with a choice question whose options are exactly the allowed answers, and a rules dispatcher takes over when Jev fails or is unsure. <sub>(written by a model)</sub>
  <sub>`Project` · Gane2506 · `Py` · `choice` · call site [`src/jev_agent/dispatch/jev.py`](https://github.com/Gane2506/baton/blob/HEAD/src/jev_agent/dispatch/jev.py), read by a model 2026-12-22 · ⚠ `vendor numbers`</sub>

- **[Beat Jev](https://github.com/ojusave/beat-jev)** — Penalty shootout game against Jev with TypeScript and Python versions: you take turns shooting and keeping goal, and Jev picks where to dive or shoot from the ball's flight, while a Render Workflows task runs the match and Render Postgres keeps the scores. <sub>(written by a model)</sub>
  <sub>`Project` · ojusave · `TS` · `choice` · call site [`typescript/src/keeper.ts`](https://github.com/ojusave/beat-jev/blob/HEAD/typescript/src/keeper.ts), read by a model 2026-12-14</sub>

- **[bicameral](https://github.com/AbdelStark/bicameral)** — Hybrid coding harness: System 2 writes, System 1 (Jev) runs reflexes. <sub>(upstream description)</sub>
  <sub>`Project` · abdelstark · `TS` · call site [`packages/s1-runtime/src/backends/typesafe.ts`](https://github.com/AbdelStark/bicameral/blob/HEAD/packages/s1-runtime/src/backends/typesafe.ts), read 2026-09-22</sub>

- **[brojev](https://github.com/barockok/brojev)** — Fast browser agent for Claude Code in one Go binary with its own Chrome DevTools Protocol engine: its run command hands a browser sub-task to a loop in which Jev picks each next action and its target in one request, and brojev carries it out. <sub>(written by a model)</sub>
  <sub>`Plugin` · barockok · `Go` · `choice` · call site [`internal/jev/jev.go`](https://github.com/barockok/brojev/blob/HEAD/internal/jev/jev.go), read by a model 2026-12-12</sub>

- **[Browser Use with Jev](https://github.com/garry-schuette/browser-use-with-jev)** — Lets Jev choose the next concrete browser action with a choice question while a host agent handles generation, recovery and final checks: in the Codex sidebar's in-app browser by default, or with the Browser Use engine through its Python SDK. <sub>(written by a model)</sub>
  <sub>`Plugin` · garry-schuette · `JS` · `choice` · call site [`skills/browser-use-with-jev/sidebar-client.mjs`](https://github.com/garry-schuette/browser-use-with-jev/blob/HEAD/skills/browser-use-with-jev/sidebar-client.mjs), read by a model 2026-12-19</sub>

- **[browser-use-olympics](https://github.com/eriestra/browser-use-olympics)** — Browser Use Olympics by Almond: one prompt, five events, one clock. Plus fast loop, a ~200-line browser computer-use agent (Chrome DevTools + TypeSafe Jev). <sub>(upstream description)</sub>
  <sub>`Project` · eriestra · `TS` · call site [`almond-fastloop.mjs`](https://github.com/eriestra/browser-use-olympics/blob/HEAD/almond-fastloop.mjs), read 2026-09-22</sub>

- **[casse-brique-typesafe](https://github.com/Para-FR/casse-brique-typesafe)** — A Next.js brick breaker whose paddle is controlled in real time by TypeSafe AI's Jev model. Built with Claude Code. <sub>(upstream description)</sub>
  <sub>`Plugin` · para-fr · `TS` · call site [`src/app/api/paddle/route.ts`](https://github.com/Para-FR/casse-brique-typesafe/blob/HEAD/src/app/api/paddle/route.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Chess with Jev](https://github.com/cwdx/chess-with-jev)** — Browser chess and Chess960 where code works out every legal move's facts and Jev picks one move per turn as a single choice over the legal moves, also naming its plan, through Vercel AI Gateway with TypeSafe's API as the fallback. <sub>(written by a model)</sub>
  <sub>`Project` · cwdx · `TS` · `choice` · call site [`packages/chess/src/jev-move.ts`](https://github.com/cwdx/chess-with-jev/blob/HEAD/packages/chess/src/jev-move.ts), read by a model 2026-12-09</sub>

- **[ChessWithJev](https://github.com/iamvineeth23/ChessWithJev)** — Desktop chess app for reviewing how good Jev is at chess decisions: Jev chooses its move from the legal moves, and games against a human, Stockfish, random moves or another Jev can be compared with Stockfish analysis and exported as PGN. <sub>(written by a model)</sub>
  <sub>`Project` · iamvineeth23 · `Py` · `choice` · call site [`src/game/controller.py`](https://github.com/iamvineeth23/ChessWithJev/blob/HEAD/src/game/controller.py), read by a model 2027-01-02</sub>

- **[CloakBrowser Agent](https://github.com/CloakHQ/CloakBrowser-Agent)** — Browser agent in which Jev decides every step in one request: a choice of operation plus a choice of target element for each possible operation, while the CloakBrowser stealth Chromium carries it out with human-like input; it runs as an MCP server, a CLI or a library. <sub>(written by a model)</sub>
  <sub>`Project` · CloakHQ · `Py` · `choice` · call site [`cloak_agent/model.py`](https://github.com/CloakHQ/CloakBrowser-Agent/blob/HEAD/cloak_agent/model.py), read by a model 2026-11-11</sub>

- **[ComfyUI-Jev](https://github.com/hndrr/ComfyUI-Jev)** — ComfyUI custom nodes: Jev Interpret selects among candidates, judges conditions, scores text and picks numbers out of it (choice, noul, score), and Jev Skill Choice picks local SKILL.md skills for a request; the results feed other nodes. <sub>(written by a model)</sub>
  <sub>`Plugin` · hndrr · `Py` · `choice` · `noul` · `score` · call site [`api.py`](https://github.com/hndrr/ComfyUI-Jev/blob/HEAD/api.py), read by a model 2026-11-13</sub>

- **[computer-use-jev](https://github.com/paulsmith/computer-use-jev)** — macOS computer use driven by Jev (TypeSafe System One) as the decision maker <sub>(upstream description)</sub>
  <sub>`Project` · paulsmith · `Go` · call site [`typesafe/client.go`](https://github.com/paulsmith/computer-use-jev/blob/HEAD/typesafe/client.go), read 2026-09-22</sub>

- **[Convoy](https://github.com/gokulnair2001/Convoy)** — Semantic end-to-end testing for iOS, Android and web: you describe each step in plain language, it dumps the live accessibility tree into an element table, asks Jev which control matches the intent and taps it, and checks the expected outcome the same way. <sub>(written by a model)</sub>
  <sub>`Project` · gokulnair2001 · `TS` · `choice` · `noul` · `score` · call site [`src/jev/client.ts`](https://github.com/gokulnair2001/Convoy/blob/HEAD/src/jev/client.ts), read by a model 2026-12-18</sub>

- **[Decisium](https://github.com/andletenkov/decisium)** — Runs Gherkin test steps in a real browser with Playwright. Each turn it asks Jev in one request which element to act on and how (two choices) and whether the step is done (noul); code decides pass or fail, and CI replays the recordings with no model calls. <sub>(written by a model)</sub>
  <sub>`Project` · andletenkov · `TS` · `choice` · `noul` · call site [`src/model-decider.ts`](https://github.com/andletenkov/decisium/blob/HEAD/src/model-decider.ts), read by a model 2026-11-17</sub>

- **[deepseek-harness-jev-pre-compaction](https://github.com/wjw66/deepseek-harness-jev-pre-compaction)** — A pre-compaction advisor for DeepSeek Harness. Runs before the standard `compaction-basic` backend, using TypeSafe JEV to safely prune low-value tool results from model context. Original session events stay in the append-only log; only the model-visible view is replaced with compact markers or
  <sub>`Project` · wjw66 · `TS` · call site [`src/jev/protocol.ts`](https://github.com/wjw66/deepseek-harness-jev-pre-compaction/blob/HEAD/src/jev/protocol.ts), read 2026-09-22</sub>

- **[Dev Orchestrator](https://github.com/petercr/jev-orchestrator)** — Small Node and TypeScript experiment in whether decision models can choose a coding agent's next step: it inspects a repository, sends a compact state to Jev with yes/no questions and an action choice, applies fixed thresholds, prints the result and records a JSONL trace. <sub>(written by a model)</sub>
  <sub>`Project` · petercr · `TS` · `noul` · `choice` · call site [`src/ai/native.ts`](https://github.com/petercr/jev-orchestrator/blob/HEAD/src/ai/native.ts), read by a model 2026-12-23</sub>

- **[Doom in Claude Code](https://github.com/abelardodiaz/doom-in-claude-code)** — Bot that plays Doom (ViZDoom with Freedoom) in a Claude Code pane. About 2.5 times a second Jev sees the screen, picks which goal to chase and a tactic as choices, and answers nouls on immediate danger and whether to fight; code walks, aims and fights, and Claude plans the level and narrates. <sub>(written by a model)</sub>
  <sub>`Project` · abelardodiaz · `Py` · `choice` · `noul` · call site [`bridge/jev_pilot.py`](https://github.com/abelardodiaz/doom-in-claude-code/blob/HEAD/bridge/jev_pilot.py), read by a model 2026-11-21</sub>

- **[DoomSat](https://github.com/doom-satellite/doomsat)** — Doom runs as a spacecraft payload behind a flight-software stack, and Jev is the pilot on the ground: every half second it scores each direction and the danger ahead and chooses a goal, and the ground uplinks that intent; Claude reviews each attempt. <sub>(written by a model)</sub>
  <sub>`Project` · doom-satellite · `Py` · `score` · `choice` · call site [`ground/providers.py`](https://github.com/doom-satellite/doomsat/blob/HEAD/ground/providers.py), read by a model 2026-11-25 · ⚠ `no licence`</sub>

- **[Doppio](https://github.com/bigai-nlco/doppio)** — Full-duplex voice agent for macOS that listens while it speaks and works in your apps. Jev, with screenshots, picks each next desktop step from the candidates on screen or none, classifies what the request asks for, and allows or denies risky input; a reasoning LLM resolves what Jev is unsure of. <sub>(written by a model)</sub>
  <sub>`Project` · bigai-nlco · `Py` · `choice` · call site [`doppio/providers/choices.py`](https://github.com/bigai-nlco/doppio/blob/HEAD/doppio/providers/choices.py), read by a model 2026-12-31 · ⚠ `3rd-party key`</sub>

- **[dsh-agent-dispatch](https://github.com/fan56/dsh-agent-dispatch)** — Plugin for the DeepSeek dsh agent host: before a turn reaches the model it asks Jev once whether the work should be delegated and to which registered agent, and appends a short recommendation only when the verdict clears its thresholds. <sub>(written by a model)</sub>
  <sub>`Plugin` · fan56 · `TS` · `choice` · `noul` · call site [`src/index.ts`](https://github.com/fan56/dsh-agent-dispatch/blob/HEAD/src/index.ts), read by a model 2026-12-30</sub>

- **[dsh-jev-prune](https://github.com/yangyu666/dsh-jev-prune)** — Jev-judged context compaction for DeepSeek Harness: semantic tool-result pruning + deterministic receipt compaction <sub>(upstream description)</sub>
  <sub>`Project` · yangyu666 · `JS` · call site [`src/jev.js`](https://github.com/yangyu666/dsh-jev-prune/blob/HEAD/src/jev.js), read 2026-09-22</sub>

- **[dsh-jev-verify](https://github.com/xienda/dsh-jev-verify)** — Jev (TypeSafe System One) decision tools + live verification benchmark for DeepSeek Harness: jev_decision (choice/score/noul) and jev_verify, honest by design. <sub>(earlier upstream description)</sub>
  <sub>`Benchmark` · xienda · `JS` · call site [`lib/index.js`](https://github.com/xienda/dsh-jev-verify/blob/HEAD/lib/index.js), read 2026-09-22</sub>

- **[ego-jev-ultrafast](https://github.com/shikaizhong-design/ego-jev-ultrafast)** — Jev drives your Ego Lite browser: one typed-choice request per step. Single-file, zero-dependency port of browser-use/jev-ultrafast with multi-model benchmarks and extra guardrails. Unofficial. <sub>(upstream description)</sub>
  <sub>`Benchmark` · shikaizhong-design · `JS` · call site [`jego.js`](https://github.com/shikaizhong-design/ego-jev-ultrafast/blob/HEAD/jego.js), read 2026-09-22</sub>

- **[Example: speculative fan-out](https://github.com/kydlikebtc/awesome-jev/blob/main/examples/03-fan-out/main.py)** — Asks for an operation plus a target for each operation it might have picked, so a browser step never needs a second round trip.
  <sub>`Snippet` · `Py` · `choice` · `noul` · call site [`examples/03-fan-out/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/03-fan-out/main.py), read 2026-09-22 · ⚠ `code untested`</sub>

- **[Example: tool selection with a none option](https://github.com/kydlikebtc/awesome-jev/blob/main/examples/04-tool-selection/main.py)** — Pairs a choice over tools with a separate noul on whether a tool is needed at all, because those are different questions.
  <sub>`Snippet` · `Py` · `choice` · `noul` · call site [`examples/04-tool-selection/main.py`](https://github.com/kydlikebtc/awesome-jev/blob/HEAD/examples/04-tool-selection/main.py), read 2026-09-22 · ⚠ `code untested`</sub>

- **[fast-compaction-dsh](https://github.com/kolawong/fast-compaction-dsh)** — Verdict-based context compaction for DeepSeek Harness — replaces lossy LLM summaries with fast keep/truncate/drop decisions from jev-latest; everything kept stays verbatim. Port of tamaratran/fast-jev-compaction. <sub>(upstream description)</sub>
  <sub>`Project` · kolawong · `TS` · call site [`src/jev.ts`](https://github.com/kolawong/fast-compaction-dsh/blob/HEAD/src/jev.ts), read 2026-09-22</sub>

- **[FlightBench](https://github.com/AlperKartkaya/FlightBench)** — Landing simulator and benchmark (JSBSim) for decision models, LLMs and classical controllers. Twice a second its Jev controller sends the aircraft's state and asks four choices, one per actuator (aileron, elevator, rudder, throttle), and maps each label to a fixed command. <sub>(written by a model)</sub>
  <sub>`Benchmark` · AlperKartkaya · `Py` · `choice` · call site [`flightbench/controllers.py`](https://github.com/AlperKartkaya/FlightBench/blob/HEAD/flightbench/controllers.py), read by a model 2026-11-16</sub>

- **[Flutter × Jev](https://github.com/chyiiiiiiiiiiii/flutter-jev)** — Measured experiments in driving a Flutter app with Jev: an agent loop reads the screen, asks Jev which action to take next and performs it, while an LLM writes any text, and runs compare this against LLM-only agents on speed, cost and robustness to UI renames. <sub>(written by a model)</sub>
  <sub>`Benchmark` · chyiiiiiiiiiiii · `Py` · `choice` · call site [`runner/jev.py`](https://github.com/chyiiiiiiiiiiii/flutter-jev/blob/HEAD/runner/jev.py), read by a model 2026-12-14 · ⚠ `vendor numbers`</sub>

- **[Games (productowner.ro)](https://github.com/productowner-ro/games)** — Browser games built with Claude in which Jev makes the players' decisions, in Tetris, chess and a Monopoly-like game. A Cloudflare Worker passes each game's calls to Jev under a daily cap and logs the games. <sub>(written by a model)</sub>
  <sub>`Project` · productowner-ro · `JS` · `choice` · `noul` · call site [`worker/src/index.js`](https://github.com/productowner-ro/games/blob/HEAD/worker/src/index.js), read by a model 2026-12-13</sub>

- **[gg-friggin-ez](https://github.com/ItisShikhar/gg-friggin-ez)** — Fast, drop-in multilingual profanity and toxicity screener for Node.js, powered by System 1 models like TypeSafe AI Jev and Laya. Catches leetspeak, character spacing, and romanized profanity across languages including Kannada, Telugu, Tamil, Hindi, and Bengali. ~50-500ms latency. <sub>(upstream description)</sub>
  <sub>`Project` · itisshikhar · `TS` · call site [`demo/js/models.js`](https://github.com/ItisShikhar/gg-friggin-ez/blob/HEAD/demo/js/models.js), read 2026-09-22</sub>

- **[Gomoku × Jev AI](https://github.com/fanweiya/gomoku-jev)** — Five-in-a-row game on a 3D board in which Jev can choose White's moves: code handles forced blocks and wins, and Jev picks the next move from the candidate points it is given. <sub>(written by a model)</sub>
  <sub>`Project` · fanweiya · `TS` · `choice` · call site [`functions/api/jev.ts`](https://github.com/fanweiya/gomoku-jev/blob/HEAD/functions/api/jev.ts), read by a model 2026-12-30</sub>

- **[HarnessJevBench](https://github.com/agentscope-ai/HarnessJevBench)** — Benchmark of 325 tasks in 29 scenarios that tests how Jev-style decision models handle decision points in agent harnesses, such as choosing tools or using runtime state, tool responses and execution constraints; any /v1/systemone endpoint can be evaluated. <sub>(written by a model)</sub>
  <sub>`Benchmark` · agentscope-ai · `Py` · `choice` · call site [`evaluation/inference.py`](https://github.com/agentscope-ai/HarnessJevBench/blob/HEAD/evaluation/inference.py), read by a model 2026-12-25</sub>

- **[heist-one](https://github.com/AbdelStark/heist-one)** — Observable browser stealth game: Jev makes typed guard judgments while deterministic code owns the world. <sub>(upstream description)</sub>
  <sub>`Project` · abdelstark · `TS` · call site [`apps/server/src/jev.ts`](https://github.com/AbdelStark/heist-one/blob/HEAD/apps/server/src/jev.ts), read 2026-09-22</sub>

- **[hermes-jev](https://github.com/DoGMaTiiC/hermes-jev)** — Two Hermes Agent plugins: jev-judge gates terminal, write_file and patch calls by asking Jev whether a call is destructive or exfiltrates data (nouls) and how big its impact is (score), and jev-skill-router asks Jev which one skill is worth loading before the model call (choice). <sub>(written by a model)</sub>
  <sub>`Plugin` · DoGMaTiiC · `Py` · `noul` · `score` · `choice` · call site [`plugins/jev-judge/jev.py`](https://github.com/DoGMaTiiC/hermes-jev/blob/HEAD/plugins/jev-judge/jev.py), read by a model 2026-11-15 · ⚠ `no licence`</sub>

- **[Home Assistant TypeSafe Integration](https://github.com/allenporter/home-assistant-typesafe)** — Home Assistant conversation integration that uses Jev for voice and text commands: it classifies each utterance's intent, resolves the target entities and controls devices from typed answers instead of generated text. <sub>(written by a model)</sub>
  <sub>`Integration` · allenporter · `Py` · `choice` · `noul` · `score` · call site [`custom_components/typesafe/client.py`](https://github.com/allenporter/home-assistant-typesafe/blob/HEAD/custom_components/typesafe/client.py), read by a model 2026-12-25</sub>

- **[hsom](https://github.com/gi-dellav/hsom)** — Strict-allowlist harness that runs shell commands chosen by Jev: walking a decision tree from environment.toml, Jev picks the command, subcommand, flags and path slots (choice and yes/no questions); read actions run at once, and write or destructive ones ask for confirmation. <sub>(written by a model)</sub>
  <sub>`Project` · gi-dellav · `Py` · `choice` · `noul` · call site [`src/hsom/questions.py`](https://github.com/gi-dellav/hsom/blob/HEAD/src/hsom/questions.py), read by a model 2026-11-28 · ⚠ `vendor numbers`</sub>

- **[IronBee Express](https://github.com/ironbee-ai/ironbee-express)** — Goal-driven browser agent that also reviews the run: each step is one Jev choice over the page's offered controls, options and values, so model output never becomes a selector, and after the run Jev judges from the final page, API responses and backend logs whether the goal was met and why not. <sub>(written by a model)</sub>
  <sub>`Project` · ironbee-ai · `TS` · `choice` · call site [`src/engine/jev.ts`](https://github.com/ironbee-ai/ironbee-express/blob/HEAD/src/engine/jev.ts), read by a model 2026-12-31</sub>

- **[jet](https://github.com/arczhi/jet)** — A TypeSafe-native (Jev) coding agent built on Recursive LLM Context Decomposition (RLCD), with a native macOS client <sub>(upstream description)</sub>
  <sub>`Project` · arczhi · `Py` · call site [`src/jet/providers/typesafe_judge.py`](https://github.com/arczhi/jet/blob/HEAD/src/jet/providers/typesafe_judge.py), read 2026-09-24</sub>

- **[Jev + Graphify](https://github.com/gupolicarpo/jev-graphify)** — MCP server for coding agents: Graphify clusters your code locally, and Jev picks the module, file, memory or skill the agent needs for the request, so the agent reads only that instead of the whole project. <sub>(written by a model)</sub>
  <sub>`Integration` · gupolicarpo · `JS` · `choice` · `noul` · call site [`src/jev.mjs`](https://github.com/gupolicarpo/jev-graphify/blob/HEAD/src/jev.mjs), read by a model 2026-12-20 · ⚠ `vendor numbers`</sub>

- **[JEV / Mesa de missão LUS-222](https://github.com/igrejaborabora/lus222-jev-challenge)** — Portuguese flight demo over Porto: a visitor can hand the plane to Jev, which reads categorised text computed in code (route, altitude, threats by clock position), picks the mission action and flight intent, scores urgency and weather risk, and answers nouls on runway, fuel and going on. <sub>(written by a model)</sub>
  <sub>`Project` · igrejaborabora · `JS` · `choice` · `noul` · `score` · call site [`api/jev.js`](https://github.com/igrejaborabora/lus222-jev-challenge/blob/HEAD/api/jev.js), read by a model 2026-11-25</sub>

- **[Jev 2048 Selenium Player](https://github.com/ammirosoh/jev-2048-selenium)** — Plays 2048 in a browser with Selenium: an expectimax search scores the legal moves, then Jev picks the next move in one choice given the board and the search's evidence, and the two distributions are blended by Jev's confidence. Another mode lets Jev decide alone. <sub>(written by a model)</sub>
  <sub>`Project` · ammirosoh · `Py` · `choice` · call site [`src/jev2048/jev.py`](https://github.com/ammirosoh/jev-2048-selenium/blob/HEAD/src/jev2048/jev.py), read by a model 2026-11-20 · ⚠ `no licence`</sub>

- **[Jev AI Skill](https://github.com/King4s/Jev-AI-Skill)** — One skill plus an MCP server for Claude Code, Codex and Hermes. Its Gate tools ask Jev whether an event needs an agent at all, which review findings the evidence closes, which route to take (choice), whether work is done and whether to ask the owner (nouls). <sub>(written by a model)</sub>
  <sub>`Plugin` · King4s · `Py` · `choice` · `noul` · call site [`jev_mcp.py`](https://github.com/King4s/Jev-AI-Skill/blob/HEAD/jev_mcp.py), read by a model 2026-11-14</sub>

- **[Jev Ants (Streamlit)](https://github.com/gkvoelkl/python-streamlit-jev-ant)** — Ant colony simulation in Streamlit where every ant asks Jev what to do next, choosing among its moves, and you, the queen, can only intervene by typing orders in natural language; it comes with an eight-step tutorial. <sub>(written by a model)</sub>
  <sub>`Tutorial` · gkvoelkl · `Py` · `choice` · call site [`anhang/app_mit_planke.py`](https://github.com/gkvoelkl/python-streamlit-jev-ant/blob/HEAD/anhang/app_mit_planke.py), read by a model 2026-12-29</sub>

- **[Jev Arena](https://github.com/Eliot5566/jev-arena)** — Real-time bot battle game where you write a fighter's strategy in plain English and a System One model pilots it several times a second: each tick it asks Jev which move and target to pick and whether to react, with a ladder you join by pull request. <sub>(written by a model)</sub>
  <sub>`Project` · Eliot5566 · `JS` · `choice` · `noul` · call site [`src/brains/systemone.js`](https://github.com/Eliot5566/jev-arena/blob/HEAD/src/brains/systemone.js), read by a model 2026-12-16</sub>

- **[Jev Civilizations](https://github.com/JonesSteven/jev_civilization)** — Small strategy game with a live demo: four tribes run their own lives while you only change the environment. Each turn Jev picks one action per tribe as a choice over the moves that are actually legal, a plain game engine works out the results, and an inspector shows what Jev was told. <sub>(written by a model)</sub>
  <sub>`Project` · jonessteven · `TS` · `choice` · call site [`scripts/probe-jev.ts`](https://github.com/JonesSteven/jev_civilization/blob/HEAD/scripts/probe-jev.ts), read by a model 2026-10-24</sub>

- **[Jev Claude Router (DarkisuSu)](https://github.com/DarkisuSu/Jev-Claude-Router)** — Claude Code plugin that asks Jev on each new prompt which local skills fit and which Claude model and effort to use. Model routing starts as a dry run that only reports its pick until the user turns it on. <sub>(written by a model)</sub>
  <sub>`Plugin` · DarkisuSu · `TS` · `noul` · `choice` · `score` · call site [`plugins/jev-router/hooks/questions.ts`](https://github.com/DarkisuSu/Jev-Claude-Router/blob/HEAD/plugins/jev-router/hooks/questions.ts), read by a model 2026-12-13 · ⚠ `no licence`</sub>

- **[Jev Doom](https://github.com/olivier-motium/jev-doom)** — Freedoom player driven by Jev: each decision asks choice questions over a menu of complete tactics (which makes progress, which avoids lethal exposure, which the evidence supports and which to take), plus a dodge when a projectile closes in, and a dashboard shows probabilities, latency and cost. <sub>(written by a model)</sub>
  <sub>`Project` · olivier-motium · `Py` · `choice` · call site [`jevdoom/core/tactics.py`](https://github.com/olivier-motium/jev-doom/blob/HEAD/jevdoom/core/tactics.py), read by a model 2026-12-02</sub>

- **[Jev Filter](https://github.com/apixly-ai/jev-filter)** — Semantic filter for agent tool results: it asks Jev which search results, code symbols and log lines matter to the task so only compact, typed evidence enters the agent's context, and for short browser or desktop goals which observed control to use next. <sub>(written by a model)</sub>
  <sub>`Plugin` · apixly-ai · `Py` · `choice` · `noul` · call site [`src/jev_context/provider.py`](https://github.com/apixly-ai/jev-filter/blob/HEAD/src/jev_context/provider.py), read by a model 2026-12-07 · ⚠ `vendor numbers`</sub>

- **[Jev Harness (Apixly)](https://github.com/apixly-ai/jev-harness)** — Runs task scripts another AI writes for open goals: the script defines tools, parameter providers and completion checks, and at each step Jev reads the goal, new state and history and chooses the next tool and its arguments, or review when unsure. Code runs the step and checks completion. <sub>(written by a model)</sub>
  <sub>`Project` · apixly-ai · `Py` · `choice` · call site [`src/apixly_jev_harness/backend.py`](https://github.com/apixly-ai/jev-harness/blob/HEAD/src/apixly_jev_harness/backend.py), read by a model 2026-11-22</sub>

- **[Jev Orchestration](https://github.com/gkrtjd99/Jev_Orchestration)** — Claude Code and Codex hooks that fire when the main agent delegates to a subagent: Jev picks which confirmed model profile and effort level the subagent should run with and which skills it should get, so each subagent gets only the skills it needs. <sub>(written by a model)</sub>
  <sub>`Plugin` · gkrtjd99 · `JS` · `choice` · `noul` · call site [`orchestration/src/jev.mjs`](https://github.com/gkrtjd99/Jev_Orchestration/blob/HEAD/orchestration/src/jev.mjs), read by a model 2027-01-02</sub>

- **[JEV Orchestrator](https://github.com/hiyoku/jev-orc)** — Claude Code plugin that sends every Agent spawn through Jev: two scores (how hard the task is, how much reasoning it needs) and nouls (does it edit files, run shell commands, need the web, library docs or a browser) pick the subagent's model, effort and tool profile. <sub>(written by a model)</sub>
  <sub>`Plugin` · hiyoku · `TS` · `score` · `noul` · call site [`src/jev/client.ts`](https://github.com/hiyoku/jev-orc/blob/HEAD/src/jev/client.ts), read by a model 2026-11-13</sub>

- **[Jev Play Games](https://github.com/Ege-BULUT/jev-play-games)** — Web page where Jev plays browser games live: each turn the server lists the legal moves and what each leads to, asks Jev one choice through the AI SDK on Vercel AI Gateway, and shows the odds of every move beside the game, calling Jev only while someone watches. <sub>(written by a model)</sub>
  <sub>`Project` · Ege-BULUT · `TS` · `choice` · call site [`src/lib/jev.ts`](https://github.com/Ege-BULUT/jev-play-games/blob/HEAD/src/lib/jev.ts), read by a model 2026-12-01 · ⚠ `no licence`</sub>

- **[Jev plays Factorio](https://github.com/kgaspard/jev-factorio)** — Plays Factorio from screenshots to craft 10 red science packs. Each tick it sends Jev a screenshot or close-up and asks whether a resource or panel is visible (nouls), where it is (Box), which way it lies and which detour or side to take (choices); code then presses the keys. <sub>(written by a model)</sub>
  <sub>`Project` · kgaspard · `Py` · `noul` · `choice` · call site [`jev_factorio/brain.py`](https://github.com/kgaspard/jev-factorio/blob/HEAD/jev_factorio/brain.py), read by a model 2026-11-16 · ⚠ `no licence`</sub>

- **[Jev plays Vampire Survivors](https://github.com/oldmoldycake/jev_vampire_survivors)** — A BepInEx mod and a Python brain that let Jev play the real Steam game: each decision is a choice asked in plain English, for the character, the stage, every level-up and the walking direction four times a second, with a live dashboard of every answer. <sub>(written by a model)</sub>
  <sub>`Project` · oldmoldycake · `Py` · `choice` · call site [`brain/jev_vs/jev_client.py`](https://github.com/oldmoldycake/jev_vampire_survivors/blob/HEAD/brain/jev_vs/jev_client.py), read by a model 2026-11-11</sub>

- **[Jev Router](https://github.com/AIAnytime/Jev-Router)** — OpenAI-compatible router that asks Jev, in one call, which eligible model fits a request (choice), how demanding it is (score), whether it needs a frontier model (noul) and the task kind (choice), optionally with guardrail nouls and which tools are relevant; a policy engine then picks the model. <sub>(written by a model)</sub>
  <sub>`Project` · AIAnytime · `Py` · `choice` · `score` · `noul` · call site [`jev_router/engine/jev_client.py`](https://github.com/AIAnytime/Jev-Router/blob/HEAD/jev_router/engine/jev_client.py), read by a model 2026-11-13</sub>

- **[Jev Skill Router](https://github.com/kelasdev/jev-skill-router)** — OpenCode plugin that lets Jev pick at most one SKILL.md to inject into the main model's system prompt, with two gated decision calls: yes/no relevance gates and a choice among the indexed skills. When nothing fits or anything fails, nothing is injected. <sub>(written by a model)</sub>
  <sub>`Plugin` · kelasdev · `TS` · `choice` · `noul` · call site [`src/jev.ts`](https://github.com/kelasdev/jev-skill-router/blob/HEAD/src/jev.ts), read by a model 2026-12-16</sub>

- **[Jev Skills](https://github.com/n23eos/jev-skills)** — Fourteen skills for Claude Code and Codex in which Jev makes one bounded choice: which installed skill to read, which configured model to use, which file, test or component to look at first, or which plan, tool or review action comes next. The coding agent does the work. <sub>(written by a model)</sub>
  <sub>`Plugin` · n23eos · `Py` · `choice` · call site [`src/jev_skills/core.py`](https://github.com/n23eos/jev-skills/blob/HEAD/src/jev_skills/core.py), read by a model 2026-11-13</sub>

- **[Jev skills for Claude Code, Codex, Cursor and Grok](https://github.com/aitofy-dev/jev-awesome-skills)** — npm package of Jev skills for coding agents, built on one client: Jev decides whether to proceed, ask the user or stop, and the same judgment routes a skill, guards a command, verifies a claim, triages a record or reviews a diff. <sub>(written by a model)</sub>
  <sub>`Plugin` · aitofy-dev · `TS` · `choice` · `noul` · `score` · call site [`src/defaults.ts`](https://github.com/aitofy-dev/jev-awesome-skills/blob/HEAD/src/defaults.ts), read by a model 2026-12-12</sub>

- **[Jev Skills Market](https://github.com/kangshifu1/jev-skills-market)** — Skill marketplace for automation, software testing, financial research and voice assistants, packaged as installable skills; its assistant entry asks Jev which listed skill directly serves a task, or none for ordinary chat. <sub>(written by a model)</sub>
  <sub>`Plugin` · kangshifu1 · `JS` · `choice` · call site [`plugins/jev-assistant/skills/jev-assistant/scripts/router.mjs`](https://github.com/kangshifu1/jev-skills-market/blob/HEAD/plugins/jev-assistant/skills/jev-assistant/scripts/router.mjs), read by a model 2026-12-28</sub>

- **[Jev 棋馆 (gomoku)](https://github.com/tripodxu/board-games)** — Gomoku site where Jev plays the moves, under free-style or renju rules, with a local Rapfi WASM engine as another opponent; a Cloudflare Worker with D1 keeps game records, experiment archives, cross-game stats and a leaderboard. <sub>(written by a model)</sub>
  <sub>`Project` · tripodxu · `TS` · `choice` · `score` · `noul` · call site [`src/core/jev/client.ts`](https://github.com/tripodxu/board-games/blob/HEAD/src/core/jev/client.ts), read by a model 2026-12-22</sub>

- **[jev-2048](https://github.com/ARCJ137442/jev-2048)** — An instrumented 2048 web lab where every move is a Jev (TypeSafe AI System One) Choice, with no heuristic fallback \| 用 Jev 决策模型驱动每一步的 2048 网页实验台，概率、置信度、延迟与成本全部摊开可见，且刻意不做启发式兜底 <sub>(upstream description)</sub>
  <sub>`Project` · arcj137442 · `TS` · call site [`src/client/api.ts`](https://github.com/ARCJ137442/jev-2048/blob/HEAD/src/client/api.ts), read 2026-09-22</sub>

- **[jev-A-share-trader](https://github.com/Eric-Zhou-0302/jev-A-share-trader)** — A Jev-powered technical analysis workspace for China A-shares, supporting AKShare/Tushare, market scans, and Buy/Hold/Sell assessments with time horizons and traceable evidence. <sub>(upstream description)</sub>
  <sub>`Project` · eric-zhou-0302 · `Py` · call site [`src/jev_trader/jev.py`](https://github.com/Eric-Zhou-0302/jev-A-share-trader/blob/HEAD/src/jev_trader/jev.py), read 2026-09-24</sub>

- **[jev-agent-design-with-topk-logits-choices](https://github.com/6Mikao9/jev-native-agent-with-extended-options)** — Research design for a Jev-native agent system: tool integration, speculative parameter proposals, external helper logits Top-k proposals with Jev-controlled fallback ,decision-aware hierarchical memory…
  <sub>`Project` · 6mikao9 · `Py` · call site [`benchmarks/benchmark_jev_latency_breakdown.py`](https://github.com/6Mikao9/jev-native-agent-with-extended-options/blob/HEAD/benchmarks/benchmark_jev_latency_breakdown.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-agent-hooks](https://github.com/onlyjq04/jev-agent-hooks)** — Hooks that suggest a skill for each prompt in Claude Code, Codex and pi. Jev first picks from the whole skill roster (choice), with nouls on whether the turn wants an action, then picks from the top three using their SKILL.md text, with a fit noul each; above 0.7 the hook names the skill. <sub>(written by a model)</sub>
  <sub>`Plugin` · onlyjq04 · `JS` · `choice` · `noul` · call site [`hooks/jev-skill-suggest.mjs`](https://github.com/onlyjq04/jev-agent-hooks/blob/HEAD/hooks/jev-skill-suggest.mjs), read by a model 2026-11-18</sub>

- **[jev-agent-skill](https://github.com/yuyang2230/jev-agent-skill)** — Free typed judgments for AI agents: offload classify/screen/score/verify to Jev (TypeSafe System One) via OpenCode Zen. Claude Code / ZCode skill. 给AI代理省token的免费决策分流技能 <sub>(upstream description)</sub>
  <sub>`Plugin` · yuyang2230 · `Py` · call site [`jev.py`](https://github.com/yuyang2230/jev-agent-skill/blob/HEAD/jev.py), read 2026-09-22</sub>

- **[jev-arena-nanojev](https://github.com/liao96312/jev-arena-nanojev)** — 完全本地的 NanoJev 网格决策游戏实验场，支持中文 Pygame、多关卡与 GTX 1660S 训练 <sub>(upstream description)</sub>
  <sub>`Project` · liao96312 · `Py` · call site [`nanojev_adapter/typesafe_client.py`](https://github.com/liao96312/jev-arena-nanojev/blob/HEAD/nanojev_adapter/typesafe_client.py), read 2026-09-22</sub>

- **[jev-behavior-study](https://github.com/RINNECODER/jev-behavior-study)** — Independent Jev 1.13.0 behavior study: report, controlled prompt experiments, raw results, and offline verification. <sub>(upstream description)</sub>
  <sub>`Project` · rinnecoder · `Py` · call site [`behavior_study.py`](https://github.com/RINNECODER/jev-behavior-study/blob/HEAD/behavior_study.py), read 2026-09-22</sub>

- **[jev-browse](https://github.com/0x7067/jev-browse)** — Browser automation with Jev (TypeSafe) as decision model <sub>(upstream description)</sub>
  <sub>`Project` · 0x7067 · `JS` · call site [`bundled/cli.mjs`](https://github.com/0x7067/jev-browse/blob/HEAD/bundled/cli.mjs), read 2026-09-24</sub>

- **[jev-browser](https://github.com/dennisonbertram/jev-browser)** — TypeScript library that operates a web browser: it reads a page into a numbered table of controls and asks Jev, in one request, which operation to perform and which control to act on for each operation, while a small chat model writes field text and plans the task's steps. <sub>(written by a model)</sub>
  <sub>`Project` · dennisonbertram · `TS` · `choice` · call site [`src/decide.ts`](https://github.com/dennisonbertram/jev-browser/blob/HEAD/src/decide.ts), read by a model 2026-12-02 · ⚠ `vendor numbers`</sub>

- **[jev-browser](https://github.com/KesavanKing/jev-browser)** — Local browser automation UI that uses TypeSafe Jev to choose bounded page actions and a text model only for field values. <sub>(upstream description)</sub>
  <sub>`Project` · kesavanking · `Py` · call site [`jev_browser/model.py`](https://github.com/KesavanKing/jev-browser/blob/HEAD/jev_browser/model.py), read 2026-09-24 · ⚠ `one commit` `no licence`</sub>

- **[jev-browser](https://github.com/MahmoudAdelbghany/jev-browser)** — Jev-powered browser MCP for LLM agents — ~300ms decisions, no LLM tokens in the loop. Benchmark vs Playwright MCP included. <sub>(upstream description)</sub>
  <sub>`Plugin` · mahmoudadelbghany · `JS` · call site [`src/jev.mjs`](https://github.com/MahmoudAdelbghany/jev-browser/blob/HEAD/src/jev.mjs), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-browser](https://github.com/vinilana/jev-browser)** — A hybrid browser harness: an OpenRouter LLM turns goals into verifiable subgoals, Jev chooses each action and form field, the LLM writes text only when a field needs it, and Playwright acts.
  <sub>`Project` · vinilana · `TS` · call site [`src/infrastructure/models/jev.ts`](https://github.com/vinilana/jev-browser/blob/HEAD/src/infrastructure/models/jev.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-browser (anandrajaram21)](https://github.com/anandrajaram21/jev-browser)** — Browser agent for reproducing bug reports: agent-browser clicks and types while Jev makes every decision, such as the next action and whether the bug was reproduced, and a text model through OpenRouter turns the report into a goal, start URL and checks. <sub>(written by a model)</sub>
  <sub>`Project` · anandrajaram21 · `TS` · `choice` · `noul` · `score` · call site [`src/cli.ts`](https://github.com/anandrajaram21/jev-browser/blob/HEAD/src/cli.ts), read by a model 2026-12-14 · ⚠ `no licence`</sub>

- **[jev-browser-control](https://github.com/nexibeo/jev-browser-control)** — Let Claude code, chatgpt codex or control your own Chrome. Chrome extension + MCP server: Jev, TypeSafe's decision model, picks each click in ~0.5 s for a fraction of a cent. MIT, bring your own OpenRouter key. <sub>(upstream description)</sub>
  <sub>`Plugin` · nexibeo · `JS` · call site [`extension/lib/provider.js`](https://github.com/nexibeo/jev-browser-control/blob/HEAD/extension/lib/provider.js), read 2026-09-22</sub>

- **[jev-browser-local](https://github.com/rorshopping/jev-browser-local)** — Run jev-browser on a fully local JEV-style decision engine (no cloud API). Warm-browser fork, VRAM guard, measured benchmarks, run traces. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · rorshopping · `Py` · cited file [`jev-browser-fork/dist/provider.js`](https://github.com/rorshopping/jev-browser-local/blob/HEAD/jev-browser-fork/dist/provider.js), read 2026-09-24 · ⚠ `not Jev itself`</sub>

- **[jev-browser-pilot](https://github.com/aidil2105/jev-browser-pilot)** — A bounded decision layer for browser and desktop automation: a decision-only model picks one next step; the code owns perception, content, actuation and verification. <sub>(upstream description)</sub>
  <sub>`Project` · aidil2105 · `Py` · call site [`src/jev_pilot/providers/jev.py`](https://github.com/aidil2105/jev-browser-pilot/blob/HEAD/src/jev_pilot/providers/jev.py), read 2026-09-22</sub>

- **[jev-browser-qa](https://github.com/jonymusky/jev-browser-qa)** — Browser QA where Playwright drives and Jev judges: natural-language assertions ask Jev whether the page shows the expected result, self-healing locators ask which control matches a description, and goal-driven loops ask which control to click next. <sub>(written by a model)</sub>
  <sub>`Project` · jonymusky · `TS` · `noul` · `choice` · call site [`src/jev/client.ts`](https://github.com/jonymusky/jev-browser-qa/blob/HEAD/src/jev/client.ts), read by a model 2026-12-06</sub>

- **[jev-browser-skill](https://github.com/zurfyx/jev-browser-skill)** — Let Jev, TypeSafe's ~100ms decision model, drive your browser. A plug-and-play skill for Claude Code and Codex. <sub>(upstream description)</sub>
  <sub>`Plugin` · zurfyx · `JS` · call site [`scripts/jev.mjs`](https://github.com/zurfyx/jev-browser-skill/blob/HEAD/scripts/jev.mjs), read 2026-09-22</sub>

- **[jev-browser-skill](https://github.com/ChenYCL/jev-browser-skill)** — Browser use & computer use for coding agents, powered by TypeSafe Jev: calibrated judgments from a System One model, control loop in code. ego lite / Chrome / Safari · CLI + MCP <sub>(upstream description)</sub>
  <sub>`Plugin` · chenycl · `JS` · call site [`skills/jev-browser/lib/typesafe.mjs`](https://github.com/ChenYCL/jev-browser-skill/blob/HEAD/skills/jev-browser/lib/typesafe.mjs), read 2026-09-24</sub>

- **[jev-browser-use (imanshu03)](https://github.com/imanshu03/jev-browser-use)** — Browser automation from plain-language instructions: Jev chooses each click, field and answer, and code checks confidence, risk and page freshness before acting. It ships as CLIs, a Claude Code and Codex plugin, self-repairing scrapers and YAML web tests that Jev records once and code replays. <sub>(written by a model)</sub>
  <sub>`Project` · imanshu03 · `TS` · `choice` · `noul` · `score` · call site [`packages/core/src/jev.ts`](https://github.com/imanshu03/jev-browser-use/blob/HEAD/packages/core/src/jev.ts), read by a model 2026-12-13 · ⚠ `no licence`</sub>

- **[jev-browser-wingman](https://github.com/coderexpert123/jev-browser-wingman)** — MCP server that takes an agent's browser steps in a real, logged-in Chromium: Jev picks by choice the action kind, element, value or key for each step and answers nouls on whether the goal is done or blocked, needs a login or would commit something irreversible; when unsure it hands the step back. <sub>(written by a model)</sub>
  <sub>`Plugin` · coderexpert123 · `TS` · `choice` · `noul` · call site [`src/core/questions.ts`](https://github.com/coderexpert123/jev-browser-wingman/blob/HEAD/src/core/questions.ts), read by a model 2026-11-09</sub>

- **[Jev-BUA](https://github.com/AkshayReddyGujjula/Jev-BUA)** — Browser agent with an indexed action space: given one goal, it asks Jev to pick the next operation and the page element to act on, and calls a small LLM only to write text when the operation is typing; it also runs plain-English tests of web apps. <sub>(written by a model)</sub>
  <sub>`Project` · AkshayReddyGujjula · `Py` · `choice` · `noul` · call site [`AgentJevUltraFast/model.py`](https://github.com/AkshayReddyGujjula/Jev-BUA/blob/HEAD/AgentJevUltraFast/model.py), read by a model 2026-12-27</sub>

- **[jev-builder](https://github.com/collapseindex/jev-builder)** — A browser form for building requests to TypeSafe's Jev: pick a template, fill in the blanks, copy the request. No JSON, no install, runs locally. <sub>(upstream description)</sub>
  <sub>`Project` · collapseindex · `JS` · call site [`jev-builder-core.js`](https://github.com/collapseindex/jev-builder/blob/HEAD/jev-builder-core.js), read 2026-09-22</sub>

- **[jev-certify](https://github.com/nikkoxgonzales/jev-certify)** — Finite-sample guarantees for Jev (TypeSafe's System One). Conformal risk control turns calibrated probabilities into certified routing thresholds; prediction-powered inference audits them. 2,412 decisions on CLINC150 for $0.23 — including the shift and prevalence cases where the guarantee break
  <sub>`Benchmark` · nikkoxgonzales · `Py` · call site [`jev_certify/analysis.py`](https://github.com/nikkoxgonzales/jev-certify/blob/HEAD/jev_certify/analysis.py), read 2026-09-22</sub>

- **[jev-codex-pilot](https://github.com/Charlyhno-eng/jev-codex-pilot)** — Smart Codex overlay with JEV model routing, context optimization & Kanban automation. Reduce tokens, keep control
  <sub>`Plugin` · charlyhno-eng · `TS` · `choice` · `score` · `noul` · call site [`src/core/hooks/jev-client.ts`](https://github.com/Charlyhno-eng/jev-codex-pilot/blob/HEAD/src/core/hooks/jev-client.ts), read 2026-09-24</sub>

- **[jev-compaction](https://github.com/picaye/jev-compaction)** — Context compaction for Hermes sessions that never summarises: every tool call is scored by TypeSafe's Jev model, stale calls are dropped, everything kept stays verbatim. <sub>(upstream description)</sub>
  <sub>`Project` · picaye · `JS` · call site [`hermes-compact.mjs`](https://github.com/picaye/jev-compaction/blob/HEAD/hermes-compact.mjs), read 2026-09-22</sub>

- **[jev-connect4](https://github.com/hazlema/jev-connect4)** — Connect 4, Jev vs. Human or Jev vs. Jev <sub>(upstream description)</sub>
  <sub>`Project` · hazlema · `TS` · call site [`src/jev-client.ts`](https://github.com/hazlema/jev-connect4/blob/HEAD/src/jev-client.ts), read 2026-09-24</sub>

- **[jev-decision-benchmarks](https://github.com/baibizhe/jev-decision-benchmarks)** — JEV decision benchmark results on MetaTool, When2Call, and BFCL V4, with bilingual tables and reproducible reports. <sub>(upstream description)</sub>
  <sub>`Benchmark` · baibizhe · `Py` · call site [`scripts/build_tables.py`](https://github.com/baibizhe/jev-decision-benchmarks/blob/HEAD/scripts/build_tables.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-demofast](https://github.com/q3learners/jev-demofast)** — Turns one sentence into a narrated product demo video. An LLM writes the script and plans the route; while it drives a real browser, Jev on Cloudflare Workers AI picks each element to click (choice) and answers yes-or-no checks (noul) in about a quarter of a second. <sub>(written by a model)</sub>
  <sub>`Project` · q3learners · `Py` · `choice` · `noul` · call site [`src/jev_demofast/cloudflare.py`](https://github.com/q3learners/jev-demofast/blob/HEAD/src/jev_demofast/cloudflare.py), read by a model 2026-11-17 · ⚠ `3rd-party key`</sub>

- **[jev-demos](https://github.com/mani-aiml/jev-demos)** — Demos behind the author's videos: in the cited one Jev decides, with a noul per candidate lookup, which records a support agent fetches, and Claude then writes the answer once; others grade 500 AI-written answers against Laya and test prompt injection on Jev as a review gate. <sub>(written by a model)</sub>
  <sub>`Tutorial` · mani-aiml · `Py` · `noul` · call site [`jev-fetches-claude-writes/agent_jev_first.py`](https://github.com/mani-aiml/jev-demos/blob/HEAD/jev-fetches-claude-writes/agent_jev_first.py), read by a model 2026-11-08</sub>

- **[jev-dom](https://github.com/eralabs-ai/jev-dom)** — Lets Jev drive any web page through its DOM: it reads the page's controls, and Jev picks which one to use and fills its arguments with choice questions, the same job jev-webmcp-extension does only on sites that ship WebMCP tools. <sub>(written by a model)</sub>
  <sub>`Project` · eralabs-ai · `JS` · `choice` · `noul` · call site [`src/jev.js`](https://github.com/eralabs-ai/jev-dom/blob/HEAD/src/jev.js), read by a model 2026-12-20</sub>

- **[jev-flappy-bird](https://github.com/hosseintoussi/jev-flappy-bird)** — A live demo of TypeSafe's Jev model playing Flappy Bird, one flap-or-wait decision at a time. <sub>(upstream description)</sub>
  <sub>`Project` · hosseintoussi · `TS` · call site [`server/jev.ts`](https://github.com/hosseintoussi/jev-flappy-bird/blob/HEAD/server/jev.ts), read 2026-09-24</sub>

- **[jev-for-engineers](https://github.com/Foadsf/jev-for-engineers)** — Eight minimal working examples of TypeSafe's Jev (a System One model) applied to mechanical and electrical engineering: CAD/CAE/CAM routing, FEM result triage, DFM screening, BOM alignment, hallucination-proof extraction. Zero dependencies. <sub>(upstream description)</sub>
  <sub>`Project` · foadsf · `Py` · call site [`jev.py`](https://github.com/Foadsf/jev-for-engineers/blob/HEAD/jev.py), read 2026-09-22</sub>

- **[jev-frontend-qa](https://github.com/Nainish-Rai/jev-frontend-qa)** — Evidence-driven frontend QA built on Jev Ultrafast and Browser Harness, with a synthetic todo demo. <sub>(upstream description)</sub>
  <sub>`Project` · nainish-rai · `Py` · call site [`src/jev_frontend_qa/core/model_client.py`](https://github.com/Nainish-Rai/jev-frontend-qa/blob/HEAD/src/jev_frontend_qa/core/model_client.py), read 2026-09-22</sub>

- **[jev-grand-prix](https://github.com/enoyola/jev-grand-prix)** — An F1 racing game where TypeSafe's Jev picks the racing line and the pedals, and learns each corner's limit between laps <sub>(upstream description)</sub>
  <sub>`Project` · enoyola · `JS` · call site [`server.py`](https://github.com/enoyola/jev-grand-prix/blob/HEAD/server.py), read 2026-09-22</sub>

- **[jev-harness](https://github.com/Talya1412/jev-harness)** — Fourteen packages that put Jev into agent harnesses (Oh My Pi, Pi, Claude Code, any MCP client), GitHub Actions, CLIs and a VS Code extension, on a core of 23 patterns: a destructive-command gate, skill and effort routing, tool picks, ranking, injection checks and step verification. <sub>(written by a model)</sub>
  <sub>`Plugin` · Talya1412 · `TS` · `choice` · `noul` · `score` · call site [`packages/core/src/patterns.ts`](https://github.com/Talya1412/jev-harness/blob/HEAD/packages/core/src/patterns.ts), read by a model 2026-12-02 · ⚠ `vendor numbers` `archived`</sub>

- **[jev-harness-router](https://github.com/JoacoMarc/jev-harness-router)** — Per-turn router for agent harnesses: one 350ms Jev call picks the model tier, effort, tools and skill, behind a hard deadline with a regex fallback. Claude Agent SDK adapter included. <sub>(upstream description)</sub>
  <sub>`SDK` · joacomarc · `TS` · call site [`src/jev.ts`](https://github.com/JoacoMarc/jev-harness-router/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[jev-helper](https://github.com/ra2web/jev-helper)** — Chrome and Edge extension that takes over a running match of the browser strategy game WannaFire: each request sends the battle state with at most eight decision groups, such as what to build, defend or attack with, and Jev picks one legal option per group by choice for the extension to carry out. <sub>(written by a model)</sub>
  <sub>`Plugin` · ra2web · `JS` · `choice` · call site [`src/shared.mjs`](https://github.com/ra2web/jev-helper/blob/HEAD/src/shared.mjs), read by a model 2026-11-09 · ⚠ `no licence`</sub>

- **[jev-in-codex](https://github.com/teempai/jev-in-codex)** — Jev-powered tool and skill selection, context search, and output triage for Codex via MCP <sub>(upstream description)</sub>
  <sub>`Plugin` · teempai · `TS` · call site [`src/labelling.ts`](https://github.com/teempai/jev-in-codex/blob/HEAD/src/labelling.ts), read 2026-09-24</sub>

- **[jev-lab](https://github.com/jammaru/jev-lab)** — 100 AI NPCs live in a tiny town. Jev chooses the next action; the world writes the story. <sub>(upstream description)</sub>
  <sub>`Project` · jammaru · `TS` · call site [`apps/shogi-server/src/jev.ts`](https://github.com/jammaru/jev-lab/blob/HEAD/apps/shogi-server/src/jev.ts), read 2026-09-22</sub>

- **[jev-layer](https://github.com/typakon4/jev-layer)** — Portable System-1 decision layer for agent harnesses with host-owned routing, receipts, replay, and fail-open integrations. <sub>(upstream description)</sub>
  <sub>`Integration` · typakon4 · `JS` · call site [`src/providers/typesafe.mjs`](https://github.com/typakon4/jev-layer/blob/HEAD/src/providers/typesafe.mjs), read 2026-09-22</sub>

- **[jev-life](https://github.com/ARCJ137442/jev-life)** — The Chess of Life × Jev — an experimental game: write a new ruleset, then watch a decision model play it. \| 生命棋 × Jev：实验性游戏设计——写一套新规则，然后看 Jev 怎么玩 <sub>(upstream description)</sub>
  <sub>`Project` · arcj137442 · `TS` · call site [`src/client/api.ts`](https://github.com/ARCJ137442/jev-life/blob/HEAD/src/client/api.ts), read 2026-09-24</sub>

- **[jev-llm-router-benchmark](https://github.com/erendikmenn/jev-llm-router-benchmark)** — Benchmark-driven Jev router and judge for cost-aware, reliable LLM coding workflows <sub>(upstream description)</sub>
  <sub>`Benchmark` · erendikmenn · `Py` · call site [`src/jev_router/providers/review.py`](https://github.com/erendikmenn/jev-llm-router-benchmark/blob/HEAD/src/jev_router/providers/review.py), read 2026-09-22</sub>

- **[jev-mahjong-bench](https://github.com/hamakyo/jev-mahjong-bench)** — Riichi mahjong benchmark and four-player harness: Jev picks one legal discard from the closed set of options with a choice question, compared on the same positions and full games with two other decision APIs, general LLMs, a confidence-gated hybrid and the Mortal engine. <sub>(written by a model)</sub>
  <sub>`Benchmark` · hamakyo · `TS` · `choice` · call site [`src/agents/jev.ts`](https://github.com/hamakyo/jev-mahjong-bench/blob/HEAD/src/agents/jev.ts), read by a model 2026-12-19</sub>

- **[jev-market-reflex](https://github.com/zzsong1023/jev-market-reflex)** — Fast typed AI decisions on live crypto markets using TypeSafe AI Jev. <sub>(upstream description)</sub>
  <sub>`Project` · zzsong1023 · `TS` · call site [`src/jev.ts`](https://github.com/zzsong1023/jev-market-reflex/blob/HEAD/src/jev.ts), read 2026-09-24 · ⚠ `one commit`</sub>

- **[jev-max](https://github.com/saloni-garg/jev-max)** — Browser agent where one Jev request per step picks the operation (choice) and, in the same call, the target element for each possible operation from a table that reaches into shadow roots and iframes. A separate Jev noul checks that the goal is met before the agent stops. <sub>(written by a model)</sub>
  <sub>`Project` · saloni-garg · `Py` · `choice` · `noul` · call site [`jev_max/model.py`](https://github.com/saloni-garg/jev-max/blob/HEAD/jev_max/model.py), read by a model 2026-11-20</sub>

- **[jev-mcp](https://github.com/Afloat16/jev-mcp)** — MCP server that gives coding agents Jev as a read-only second opinion: four tools ask Jev to pick among predefined alternatives, route to a tool or subsystem, rate change risk from low to critical and answer a yes/no gate against a threshold, while the host model keeps the final say. <sub>(written by a model)</sub>
  <sub>`Plugin` · Afloat16 · `TS` · `choice` · `score` · `noul` · call site [`src/index.ts`](https://github.com/Afloat16/jev-mcp/blob/HEAD/src/index.ts), read by a model 2026-12-07</sub>

- **[jev-mcp-router](https://github.com/ini8labs/jev-mcp-router)** — MCP gateway between an agent and its MCP servers: for each request it asks Jev one noul per server and per tool, in one request, and the LLM sees only the handful of tools Jev said yes to, instead of every tool schema. <sub>(written by a model)</sub>
  <sub>`Project` · ini8labs · `Py` · `noul` · call site [`jevmcp/jev.py`](https://github.com/ini8labs/jev-mcp-router/blob/HEAD/jevmcp/jev.py), read by a model 2026-11-16 · ⚠ `one commit` `vendor numbers`</sub>

- **[jev-model-tokengate](https://github.com/Thanh-Mathieu95/jev-model-tokengate)** — An OpenAI-compatible proxy that sits between your LLM and your users. It evaluates each sliding window of tokens while the response is still streaming and cuts the stream before a violating token can reach the screen. <sub>(upstream description)</sub>
  <sub>`Project` · thanh-mathieu95 · `JS` · call site [`evaluator.js`](https://github.com/Thanh-Mathieu95/jev-model-tokengate/blob/HEAD/evaluator.js), read 2026-09-22</sub>

- **[jev-oncall](https://github.com/mingleiw/jev-oncall)** — On-call tooling in which Jev triages each production alert (a noul on whether it is actionable, a severity score, a choice of team and of a duplicate) and, in a root-cause benchmark, picks the next diagnostic check and the supported hypothesis while code enforces budgets. <sub>(written by a model)</sub>
  <sub>`Project` · mingleiw · `Py` · `noul` · `score` · `choice` · call site [`triage.py`](https://github.com/mingleiw/jev-oncall/blob/HEAD/triage.py), read by a model 2026-11-10</sub>

- **[jev-physical-ai](https://github.com/robokrunch/jev-physical-ai)** — Putting TypeSafe's Jev to work on robots, fleets, and edge hardware — real measured numbers, honestly caveated. <sub>(upstream description)</sub>
  <sub>`Project` · robokrunch · `Py` · call site [`code/demo-a.py`](https://github.com/robokrunch/jev-physical-ai/blob/HEAD/code/demo-a.py), read 2026-09-22</sub>

- **[jev-play-ping-pong](https://github.com/Icohen007/jev-play-ping-pong)** — Jev plays browser table tennis in real time: structured telemetry, typed decisions, ordinary Chrome inputs, and auditable evidence. <sub>(upstream description)</sub>
  <sub>`Benchmark` · icohen007 · `JS` · call site [`src/typesafe.mjs`](https://github.com/Icohen007/jev-play-ping-pong/blob/HEAD/src/typesafe.mjs), read 2026-09-22</sub>

- **[jev-playground](https://github.com/hegargarcia/jev-playground)** — Benchmarks Jev against other evaluation models in games with explicit states and legal actions: code owns the rules and transitions, each model picks the next action, and outcomes are measured.
  <sub>`Benchmark` · hegargarcia · `TS` · call site [`src/app/api/connect-four/move/route.ts`](https://github.com/hegargarcia/jev-playground/blob/HEAD/src/app/api/connect-four/move/route.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-plays](https://github.com/mansicer/jev-plays)** — A System One model plays Craftax while an LLM sets the goals: five agents on the same map, from Jev on raw actions to an LLM controlling every step, compared in logged episodes.
  <sub>`Benchmark` · mansicer · `Py` · call site [`craftax_agent/jev_policy.py`](https://github.com/mansicer/jev-plays/blob/HEAD/craftax_agent/jev_policy.py), read 2026-09-24</sub>

- **[jev-plays-pokemon](https://github.com/milanboers/jev-plays-pokemon)** — Playing Pokemon Red using TypeSafe Jev <sub>(upstream description)</sub>
  <sub>`Project` · milanboers · `Py` · call site [`jev_plays_pokemon/agent.py`](https://github.com/milanboers/jev-plays-pokemon/blob/HEAD/jev_plays_pokemon/agent.py), read 2026-09-22</sub>

- **[jev-plays-pokemon-red](https://github.com/valentynkit/jev-plays-pokemon-red)** — Pokemon Red on PyBoy: code owns the route and the arithmetic, Jev picks at branches in about 100 ms, calibration measured instead of assumed <sub>(upstream description)</sub>
  <sub>`Project` · valentynkit · `Py` · call site [`src/jpp/policy.py`](https://github.com/valentynkit/jev-plays-pokemon-red/blob/HEAD/src/jpp/policy.py), read 2026-09-24</sub>

- **[jev-poke (Let Jev Play Pokemon)](https://github.com/fangzipei/let-jev-play-pokemon)** — Bot that plays Pokemon Showdown doubles: at team preview, each turn and each forced switch it asks Jev, through OpenRouter's decisions API, one choice per slot over the legal actions, with the battle so far and tactical notes in the state, and falls back to local rules when Jev fails. <sub>(written by a model)</sub>
  <sub>`Project` · fangzipei · `TS` · `choice` · call site [`src/decide/turn.ts`](https://github.com/fangzipei/let-jev-play-pokemon/blob/HEAD/src/decide/turn.ts), read by a model 2026-12-01</sub>

- **[jev-pong](https://github.com/ably-labs/jev-pong)** — Pong where the ball moves one step per model decision. Jev vs LLMs via Vercel AI Gateway, every player and agent on an Ably channel. <sub>(upstream description)</sub>
  <sub>`Project` · ably-labs · `TS` · call site [`lib/compare/compare-models.ts`](https://github.com/ably-labs/jev-pong/blob/HEAD/lib/compare/compare-models.ts), read 2026-09-24</sub>

- **[jev-quant](https://github.com/itsadrianxv/jev-quant)** — C++ futures-trading pet project that sends Jev the order book, position, account and risk limits and asks two choices: a long or short bias, and whether to open, close or hold over a 1–5 minute horizon. It trades simulated SHFE futures through SimNow and the CTP SDK. <sub>(written by a model)</sub>
  <sub>`Project` · itsadrianxv · `C++` · `choice` · call site [`src/trading/strategy/jev_http_client.cpp`](https://github.com/itsadrianxv/jev-quant/blob/HEAD/src/trading/strategy/jev_http_client.cpp), read by a model 2026-11-21</sub>

- **[jev-ra](https://github.com/brnyxx/jev-ra)** — Browser use for coding agents, 3-5x faster than browser-use. MCP server + CLI; TypeSafe Jev decides every step in ~300 ms. <sub>(upstream description)</sub>
  <sub>`Plugin` · brnyxx · `Py` · call site [`jev_ra/config.py`](https://github.com/brnyxx/jev-ra/blob/HEAD/jev_ra/config.py), read 2026-09-22</sub>

- **[jev-reach](https://github.com/rashedInt32/jev-reach)** — chrome-devtools-mcp plus one tool: reach walks the browser to the spot you want to inspect, with Jev picking each element and action by choice questions and checking for the goal, a login wall or an irreversible step, so the agent makes one devtools call there instead of one per click. <sub>(written by a model)</sub>
  <sub>`Integration` · rashedInt32 · `TS` · `choice` · `noul` · call site [`src/jev.ts`](https://github.com/rashedInt32/jev-reach/blob/HEAD/src/jev.ts), read by a model 2026-12-20</sub>

- **[jev-robotics-demo](https://github.com/FazalAAli/jev-robotics-demo)** — Jev (TypeSafe System One) vs Claude Opus 5 driving a simulated robot arm in MuJoCo <sub>(upstream description)</sub>
  <sub>`Project` · fazalaali · `Py` · call site [`jev_agent.py`](https://github.com/FazalAAli/jev-robotics-demo/blob/HEAD/jev_agent.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jev-router (Hoppin-Sorter)](https://github.com/Hoppin-Sorter/jev-router)** — Prompt hook that asks Jev, before each prompt, how hard the task is, what subject and output it involves and which of your skills fits, then lets code pick the model, a subject specialist where evidence supports one, and optionally the reasoning effort. <sub>(written by a model)</sub>
  <sub>`Plugin` · Hoppin-Sorter · `TS` · `choice` · `noul` · call site [`lib/jev-router.ts`](https://github.com/Hoppin-Sorter/jev-router/blob/HEAD/lib/jev-router.ts), read by a model 2026-12-09</sub>

- **[jev-routing](https://github.com/nekowasabi/jev-routing)** — Go Jev harness for Claude Code, Codex, and Grok Build. No npx. Not an MCP server. <sub>(upstream description)</sub>
  <sub>`Plugin` · nekowasabi · `Go` · call site [`internal/jev/jev.go`](https://github.com/nekowasabi/jev-routing/blob/HEAD/internal/jev/jev.go), read 2026-09-22 · ⚠ `archived`</sub>

- **[jev-skill-router](https://github.com/himomohi/jev-skill-router)** — Keep skill catalogs outside the main LLM context. Jev selects relevant skills through one read-only MCP tool. <sub>(upstream description)</sub>
  <sub>`Plugin` · himomohi · `Py` · call site [`src/jev_skill_router/jev.py`](https://github.com/himomohi/jev-skill-router/blob/HEAD/src/jev_skill_router/jev.py), read 2026-09-24</sub>

- **[jev-skill-scout](https://github.com/karanb192/jev-skill-scout)** — Finds the turns where Claude Code should have loaded one of your skills and did not, judged by TypeSafe's Jev. Audit CLI plus the mod that fixes it live. <sub>(upstream description)</sub>
  <sub>`Project` · karanb192 · `JS` · call site [`lib/scout.js`](https://github.com/karanb192/jev-skill-scout/blob/HEAD/lib/scout.js), read 2026-09-24</sub>

- **[jev-skill-suggestion](https://github.com/audichuang/jev-skill-suggestion)** — Claude Code mod in which Jev picks at most one skill for each prompt and attaches its SKILL.md: gate nouls decide whether the prompt carries a task a skill could serve, a choice ranks the skills with a none option, and a rerank checks the shortlist's fit; every other skill stays loadable. <sub>(written by a model)</sub>
  <sub>`Plugin` · audichuang · `TS` · `noul` · `choice` · call site [`hooks/policy.ts`](https://github.com/audichuang/jev-skill-suggestion/blob/HEAD/hooks/policy.ts), read by a model 2026-12-17</sub>

- **[jev-skills](https://github.com/eran-broder/jev-skills)** — Skills without the context tax. Claude Code and Codex plugin: TypeSafe's Jev decides on every turn which skills the model sees. Always-on context cost: 0 tokens. <sub>(upstream description)</sub>
  <sub>`Plugin` · eran-broder · `TS` · call site [`src/jev/client.ts`](https://github.com/eran-broder/jev-skills/blob/HEAD/src/jev/client.ts), read 2026-09-24</sub>

- **[jev-snake](https://github.com/lalitsonawane/jev-snake)** — Snake autoplay where every move is a live System One choice: Jev picks the next direction from the legal moves, can score each move and pick a two-step foresight direction, and a Compare mode runs another System One provider side by side. <sub>(written by a model)</sub>
  <sub>`Project` · lalitsonawane · `TS` · `choice` · `score` · call site [`src/lib/systemone.ts`](https://github.com/lalitsonawane/jev-snake/blob/HEAD/src/lib/systemone.ts), read by a model 2026-12-06 · ⚠ `no licence`</sub>

- **[jev-starter](https://github.com/hamakyo/jev-starter)** — Typed, policy-driven decision workflows on top of TypeSafe AI Jev: confidence routing, fallbacks, evaluation, and RAG patterns for TypeScript apps. <sub>(upstream description)</sub>
  <sub>`Plugin` · hamakyo · `TS` · call site [`src/providers/jev-provider.ts`](https://github.com/hamakyo/jev-starter/blob/HEAD/src/providers/jev-provider.ts), read 2026-09-22</sub>

- **[jev-t-rex-runner](https://github.com/joshlarsen/jev-t-rex-runner)** — Chrome dino game played by Typesafe AI Jev model <sub>(upstream description)</sub>
  <sub>`Project` · joshlarsen · `JS` · call site [`server/decision-service.mjs`](https://github.com/joshlarsen/jev-t-rex-runner/blob/HEAD/server/decision-service.mjs), read 2026-09-22</sub>

- **[jev-table-tennis](https://github.com/LiuHao-1443/jev-table-tennis)** — Table tennis vs. TypeSafe's Jev (System One). Every paddle move on the right is a live model decision — no local prediction, just a lookup table and a servo. <sub>(upstream description)</sub>
  <sub>`Project` · liuhao-1443 · `Py` · call site [`jev_eval_compare.py`](https://github.com/LiuHao-1443/jev-table-tennis/blob/HEAD/jev_eval_compare.py), read 2026-09-24</sub>

- **[jev-tetris](https://github.com/MachineLearning-Nerd/jev-tetris)** — A visual TypeSafe demo where Jev chooses verified Tetris placements. <sub>(upstream description)</sub>
  <sub>`Project` · machinelearning-nerd · `Py` · call site [`courtroom.py`](https://github.com/MachineLearning-Nerd/jev-tetris/blob/HEAD/courtroom.py), read 2026-09-24 · ⚠ `no licence`</sub>

- **[jev-tetris](https://github.com/thelau/jev-tetris)** — A Tetris that a judgment model plays. The code finds every way the piece can land and writes each one as a sentence; JEV reads them and points at one. The board glows with its whole distribution before the piece falls. <sub>(upstream description)</sub>
  <sub>`Project` · thelau · `JS` · call site [`src/jev.js`](https://github.com/thelau/jev-tetris/blob/HEAD/src/jev.js), read 2026-09-24</sub>

- **[jev-tool-search](https://github.com/kachar/jev-tool-search)** — Benchmark of picking the right tool for an LLM agent: Jev gets one choice whose options are the candidate tools, against BM25, Voyage embeddings and rerankers on 525 real MCP tools from LiveMCPBench, plus an experimental search engine that shortlists with embeddings and lets Jev decide. <sub>(written by a model)</sub>
  <sub>`Benchmark` · kachar · `TS` · `choice` · call site [`src/jev.ts`](https://github.com/kachar/jev-tool-search/blob/HEAD/src/jev.ts), read by a model 2026-11-20 · ⚠ `vendor numbers`</sub>

- **[jev-turbo](https://github.com/sightmap/jev-turbo)** — Jev-powered semantic browser use <sub>(upstream description)</sub>
  <sub>`Project` · sightmap · `Go` · call site [`explore/jev.go`](https://github.com/sightmap/jev-turbo/blob/HEAD/explore/jev.go), read 2026-09-22</sub>

- **[jev-voice-control](https://github.com/chris-wozniczek/jev-voice-control)** — Control your Mac by voice. Speech → Jev (TypeSafe AI System One model) typed decisions → macOS actions. Menu-bar Swift app. <sub>(upstream description)</sub>
  <sub>`Project` · chris-wozniczek · `Swift` · call site [`Sources/JevVoice/Agent/JevStepPlanner.swift`](https://github.com/chris-wozniczek/jev-voice-control/blob/HEAD/Sources/JevVoice/Agent/JevStepPlanner.swift), read 2026-09-22</sub>

- **[jev-windows-voice](https://github.com/mstf-svndk/jev-windows-voice)** — Control a Windows 10/11 PC by talking in Turkish or English: OpenAI Realtime, local Whisper, Jev and UI Automation together.
  <sub>`Project` · mstf-svndk · `JS` · call site [`src/jev.js`](https://github.com/mstf-svndk/jev-windows-voice/blob/HEAD/src/jev.js), read 2026-09-24</sub>

- **[jev-zork](https://github.com/Resadan-dev/jev-zork)** — Jev (TypeSafe System One) plays Zork I: one Choice per move over Jericho's valid actions, with its confidence on display. French dashboard. <sub>(upstream description)</sub>
  <sub>`Project` · resadan-dev · `Py` · call site [`src/jev_zork/judges.py`](https://github.com/Resadan-dev/jev-zork/blob/HEAD/src/jev_zork/judges.py), read 2026-09-24</sub>

- **[jev2048](https://github.com/erhanmeydan/jev2048)** — TypeSafe's Jev decision model plays a real online 2048 site: one API call per move, one key.
  <sub>`Project` · erhanmeydan · `Py` · call site [`jev2048/model.py`](https://github.com/erhanmeydan/jev2048/blob/HEAD/jev2048/model.py), read 2026-09-24</sub>

- **[jevaluate](https://github.com/ElshinQ/jevaluate)** — Jevaluate: evaluate before you trust. Field notes, runnable scripts and an agent skill for TypeSafe Jev: gated evals, a browser loop, a product walk with DeepSeek vision, a UI text judge and a first-click tree test. Co-authored with Claude Fable 5.1. <sub>(upstream description)</sub>
  <sub>`Plugin` · elshinq · `JS` · call site [`scripts/jev.mjs`](https://github.com/ElshinQ/jevaluate/blob/HEAD/scripts/jev.mjs), read 2026-09-22 · ⚠ `one commit`</sub>

- **[jevarena](https://github.com/raihankhan-rk/jevarena)** — JevArena — two Jev agents duel in click-only browser games (Browser Use + TypeSafe Jev) <sub>(upstream description)</sub>
  <sub>`Project` · raihankhan-rk · `TS` · call site [`lib/server/jev.ts`](https://github.com/raihankhan-rk/jevarena/blob/HEAD/lib/server/jev.ts), read 2026-09-22</sub>

- **[jevball](https://github.com/atarikcaliskan/jevball)** — 22 Jev models, one ball: a 3D football match where every player is its own Jev (TypeSafe AI System One) decision. Watch, or take over the number 9. <sub>(upstream description)</sub>
  <sub>`Project` · atarikcaliskan · `JS` · call site [`server/jev.js`](https://github.com/atarikcaliskan/jevball/blob/HEAD/server/jev.js), read 2026-09-24</sub>

- **[jevcumber](https://github.com/RubyBrewsday/jevcumber)** — Write Cucumber tests with just the .feature file. No step definitions — Jev (TypeSafe AI) resolves each Gherkin step and Playwright runs it. <sub>(upstream description)</sub>
  <sub>`Project` · rubybrewsday · `TS` · call site [`src/resolver.ts`](https://github.com/RubyBrewsday/jevcumber/blob/HEAD/src/resolver.ts), read 2026-09-24</sub>

- **[JevDive](https://github.com/DrGekoz/JevDive)** — Windows desktop agent driven by a decision model through CUA Driver: it reads the screen and the decision model chooses the next click, keystroke or other action toward what the user said, with an LLM as a vision planner. <sub>(written by a model)</sub>
  <sub>`Project` · DrGekoz · `Py` · `choice` · call site [`src/jevdive/decision/typesafe.py`](https://github.com/DrGekoz/JevDive/blob/HEAD/src/jevdive/decision/typesafe.py), read by a model 2027-01-02</sub>

- **[jevdrive](https://github.com/awesamarth/jevdrive)** — Computer use for agents on macOS, as a CLI and MCP server: the agent gives a goal and Jev picks each GUI step from at most 250 accessibility-tree candidates per question or hands back, with speculative follow-up choices in the same request and a final choice on whether the goal is reached. <sub>(written by a model)</sub>
  <sub>`Plugin` · awesamarth · `TS` · `choice` · call site [`src/decide/jev.ts`](https://github.com/awesamarth/jevdrive/blob/HEAD/src/decide/jev.ts), read by a model 2026-12-31 · ⚠ `vendor numbers`</sub>

- **[jevdroid](https://github.com/antiyro/jevdroid)** — A typed Python framework for controlling Android over ADB with Jev. <sub>(upstream description)</sub>
  <sub>`Project` · antiyro · `Py` · call site [`src/jevdroid/providers/http.py`](https://github.com/antiyro/jevdroid/blob/HEAD/src/jevdroid/providers/http.py), read 2026-09-22</sub>

- **[JevEmon](https://github.com/daniel4x/jevemon)** — Jev walks a Pokémon FireRed ROM: each leg, code reads the overworld from RAM and lists every place you could go next (a door, the next route, a Pokémon Center), and in battles the moves, and asks Jev one choice of action; code then drives the emulator. <sub>(written by a model)</sub>
  <sub>`Project` · daniel4x · `Py` · `choice` · call site [`jevemon/decisions.py`](https://github.com/daniel4x/jevemon/blob/HEAD/jevemon/decisions.py), read by a model 2026-11-16</sub>

- **[jevex](https://github.com/jvsteiner/jevex)** — A minimal agent in which Jev directs the loop and a LangChain chat model writes only argument values and the final reply, over three local MCP servers with twelve working tools.
  <sub>`Project` · jvsteiner · `Py` · call site [`src/jevex/benchmark.py`](https://github.com/jvsteiner/jevex/blob/HEAD/src/jevex/benchmark.py), read 2026-09-24</sub>

- **[jevman](https://github.com/joch/jevman)** — Pac-Man driven by decision models: at each junction Jev picks Pac-Man's (or the ghosts') next direction by choice, its odds drawn on the board, with modes to watch it play, play against it, or set models against each other, and a leaderboard of which model plays best. <sub>(written by a model)</sub>
  <sub>`Project` · joch · `TS` · `choice` · call site [`server/jev.ts`](https://github.com/joch/jevman/blob/HEAD/server/jev.ts), read by a model 2026-11-10</sub>

- **[jevnav](https://github.com/dtduc-git/jevnav)** — Page truth for browser agents — and decisions that replay, test and audit. Jev picks the element, risky actions are gated, every run replays offline in CI. <sub>(upstream description)</sub>
  <sub>`Project` · dtduc-git · `Py` · call site [`src/jevnav/decide.py`](https://github.com/dtduc-git/jevnav/blob/HEAD/src/jevnav/decide.py), read 2026-09-24</sub>

- **[jevonly](https://github.com/buluoray/JevOnly)** — Pure Jev that can "type" and drive towards task completion. <sub>(upstream description)</sub>
  <sub>`Project` · buluoray · `Py` · call site [`src/jevonly/core/jev.py`](https://github.com/buluoray/JevOnly/blob/HEAD/src/jevonly/core/jev.py), read 2026-09-22</sub>

- **[jevpilot](https://github.com/bloudhood/jevpilot)** — MCP server that gives an agent a browser that finishes a goal on its own: it drives a real Chrome step by step with Jev choosing each action, stops with a question when unsure or a value is missing, and holds buy, pay and delete buttons for approval. <sub>(written by a model)</sub>
  <sub>`Plugin` · bloudhood · `TS` · `choice` · `noul` · `score` · call site [`src/decision/adapters.ts`](https://github.com/bloudhood/jevpilot/blob/HEAD/src/decision/adapters.ts), read by a model 2026-11-23</sub>

- **[Jevris](https://github.com/CryptVenture/Jevris)** — Local decision control plane beside Claude Code, Codex, Kilo, OpenCode or Antigravity: rules, budgets, permissions and verification stay in its own code, and Jev is asked only bounded questions, such as picking one of a set, scoring something or saying none of the above. <sub>(written by a model)</sub>
  <sub>`Plugin` · CryptVenture · `TS` · `choice` · `score` · `noul` · call site [`packages/provider-typesafe/src/native-transport.ts`](https://github.com/CryptVenture/Jevris/blob/HEAD/packages/provider-typesafe/src/native-transport.ts), read by a model 2026-12-23</sub>

- **[JevRouter (agent action router)](https://github.com/HangChi/JevRouter)** — Agent loop that splits roles: an LLM understands the goal and fills tool arguments, Jev picks the next action from registered candidates, scores its risk and says whether it needs confirmation or deeper reasoning, and a local policy engine decides what may run. <sub>(written by a model)</sub>
  <sub>`Project` · HangChi · `Py` · `choice` · `score` · `noul` · call site [`jev_router/clients/jev.py`](https://github.com/HangChi/JevRouter/blob/HEAD/jev_router/clients/jev.py), read by a model 2026-12-30 · ⚠ `vendor numbers`</sub>

- **[jevshield](https://github.com/lgy1027/jevshield)** — Sub-100ms security gate for AI agent tool calls, powered by TypeSafe's Jev (System-1) decision model. Single-request Choice/Noul/Score evaluation, dual-factor blocking matrix, calibrated-confidence routing, fail-closed parsing, zero-config local fallback. LangChain-ready. <sub>(upstream description)</sub>
  <sub>`Project` · lgy1027 · `Py` · call site [`jevshield/client.py`](https://github.com/lgy1027/jevshield/blob/HEAD/jevshield/client.py), read 2026-09-22</sub>

- **[JevTest](https://github.com/CorieW/JevTest)** — Bounded exploratory browser testing with Jev, deterministic assertions, and replayable evidence. <sub>(upstream description)</sub>
  <sub>`Project` · coriew · `TS` · call site [`src/jev.ts`](https://github.com/CorieW/JevTest/blob/HEAD/src/jev.ts), read 2026-09-24 · ⚠ `one commit` `no licence`</sub>

- **[jevvium](https://github.com/AndresCarreonDiaz/jevvium)** — Turns a plain-language test plan into an Appium test: at each step Jev picks the next tap, keystroke or scroll from the screen's controls and what to type into each field, and judges whether the goal is reached, and the explored path becomes a test. <sub>(written by a model)</sub>
  <sub>`Project` · AndresCarreonDiaz · `TS` · `choice` · `noul` · call site [`src/providers/jev.ts`](https://github.com/AndresCarreonDiaz/jevvium/blob/HEAD/src/providers/jev.ts), read by a model 2026-12-08 · ⚠ `vendor numbers`</sub>

- **[jevway](https://github.com/AbdallahAHO/jevway)** — MCP server and CLI that takes a browser goal from a coding agent and returns one short, checked summary: on each step it reads the page, asks Jev with choice questions which click, type or select to do next, and acts in Chrome. <sub>(written by a model)</sub>
  <sub>`Integration` · AbdallahAHO · `TS` · `choice` · call site [`src/jev/model.ts`](https://github.com/AbdallahAHO/jevway/blob/HEAD/src/jev/model.ts), read by a model 2026-12-22</sub>

- **[langchain-skill-router](https://github.com/deyna256/langchain-skill-router)** — Per-turn skill selection for LangChain and deepagents agents: a fast judge picks the few skills a turn needs, so a catalog of hundreds stays out of the prompt. <sub>(upstream description)</sub>
  <sub>`Plugin` · deyna256 · `Py` · call site [`src/langchain_skill_router/providers/jev.py`](https://github.com/deyna256/langchain-skill-router/blob/HEAD/src/langchain_skill_router/providers/jev.py), read 2026-09-24</sub>

- **[legends-jev](https://github.com/avalonreset/legends-jev)** — Decision adviser for an operator choosing the next app, browser, document or local SEO review action: Jev picks one candidate action or unknown, a noul flags thin evidence and a score rates support. With screenshots or photos it also checks text, locates targets and verifies storefront signs. <sub>(written by a model)</sub>
  <sub>`Plugin` · avalonreset · `Py` · `choice` · `noul` · `score` · call site [`legends_jev/core.py`](https://github.com/avalonreset/legends-jev/blob/HEAD/legends_jev/core.py), read by a model 2026-11-19</sub>

- **[loadout](https://github.com/erik-hedstrom/loadout)** — Skill loader for Claude Code and Codex that keeps skills out of every request: a prompt hook asks Jev whether a skill is needed, how well each shortlisted skill fits and which one to load, and adds only that one; a launcher also asks for the cheapest model tier that can do the work. <sub>(written by a model)</sub>
  <sub>`Plugin` · erik-hedstrom · `TS` · `choice` · `noul` · `score` · call site [`src/route.ts`](https://github.com/erik-hedstrom/loadout/blob/HEAD/src/route.ts), read by a model 2026-12-02 · ⚠ `vendor numbers`</sub>

- **[mcts-agent](https://github.com/lhemerly/mcts-agent)** — Discriminative Monte Carlo Tree Search using TypeSafe Jev System One Primitives and Gemini
  <sub>`Project` · lhemerly · `Py` · call site [`agent/system_one.py`](https://github.com/lhemerly/mcts-agent/blob/HEAD/agent/system_one.py), read 2026-09-22</sub>

- **[mobile-jev-ultrafast](https://github.com/cnhuye/mobile-jev-ultrafast)** — Android phone agent: give it a sentence and it drives the phone through AutoX.js's MCP server, with Jev picking one operation and one element from an indexed table of what is on screen, and code turning that choice into a tap. <sub>(written by a model)</sub>
  <sub>`Project` · cnhuye · `Py` · `choice` · call site [`src/mobile_jev_ultrafast/model.py`](https://github.com/cnhuye/mobile-jev-ultrafast/blob/HEAD/src/mobile_jev_ultrafast/model.py), read by a model 2026-12-25</sub>

- **[MonsterJevActionalizer](https://github.com/coredweller/monsterjevactionalizer)** — Dungeons and Dragons helper: upload a monster stat block and track an encounter, the app builds the monster's legal options, Jev picks among them for the monster's turn, and the user applies or overrides the result. <sub>(written by a model)</sub>
  <sub>`Project` · coredweller · `TS` · `choice` · `score` · `noul` · call site [`lib/jev/client.ts`](https://github.com/coredweller/monsterjevactionalizer/blob/HEAD/lib/jev/client.ts), read by a model 2026-12-30</sub>

- **[nethack-jev](https://github.com/statico/jev-nethack)** — Jev plays NetHack with no LLM in the loop: code reads the screen and lists the legal options, and each turn Jev answers a choice of best action, a noul on whether the Valkyrie is in serious danger, and a choice of safest action, which wins when danger is high. <sub>(written by a model)</sub>
  <sub>`Project` · statico · `Py` · `choice` · `noul` · call site [`jev/bot.py`](https://github.com/statico/jev-nethack/blob/HEAD/jev/bot.py), read by a model 2026-11-16 · ⚠ `vendor numbers` `archived`</sub>

- **[open-jev-approvals](https://github.com/alexj11324/open-jev-approvals)** — Binary approval gate for Codex and Claude Code — every intercepted tool call is reviewed by TypeSafe JEV and composed through a versioned local policy, with scoped authorization. <sub>(upstream description)</sub>
  <sub>`Jev-like alternative` · alexj11324 · `Go` · cited file [`internal/jev/client.go`](https://github.com/alexj11324/open-jev-approvals/blob/HEAD/internal/jev/client.go), read 2026-09-22 · ⚠ `not Jev itself`</sub>

- **[otto](https://github.com/NobleSpartan6/otto)** — Open-source native computer use for macOS and Windows: TypeSafe Jev, local OCR, and selective planning. <sub>(upstream description)</sub>
  <sub>`Project` · noblespartan6 · `TS` · call site [`core/typesafe.ts`](https://github.com/NobleSpartan6/otto/blob/HEAD/core/typesafe.ts), read 2026-09-22</sub>

- **[PermitMCP](https://github.com/qinpei-dev/permit-mcp)** — MCP server that lets an agent ask Jev to pick one of several skills or judge whether a local file operation should go ahead, while hard rules decide whether a tool may run; the model cannot override a denial or an approval requirement. <sub>(written by a model)</sub>
  <sub>`Plugin` · qinpei-dev · `Py` · `choice` · call site [`src/jev/typesafe.py`](https://github.com/qinpei-dev/permit-mcp/blob/HEAD/src/jev/typesafe.py), read by a model 2027-01-01</sub>

- **[pi-Jev-browser](https://github.com/laihenyi/pi-Jev-browser)** — Browser and macOS desktop agent for pi: Jev (TypeSafe System One) chooses each action from a structured observation in a bounded, surface-agnostic loop. Isolated Playwright tools, an allow-listed accessibility-tree tool, deterministic selectors, four-tier benchmarks. <sub>(upstream description)</sub>
  <sub>`Plugin` · laihenyi · `TS` · call site [`src/policy.ts`](https://github.com/laihenyi/pi-Jev-browser/blob/HEAD/src/policy.ts), read 2026-09-24</sub>

- **[pi-jev-pilot](https://github.com/ttdua/pi-jev-pilot)** — Extension for the Pi coding agent that lets Jev decide how Pi works on each prompt and each subagent: the main session's effort, each worker's model and effort, the one skill a prompt needs, and advice on how to split the work, using model tiers you configure. <sub>(written by a model)</sub>
  <sub>`Plugin` · ttdua · `TS` · call site [`src/jev/client.ts`](https://github.com/ttdua/pi-jev-pilot/blob/HEAD/src/jev/client.ts), read by a model 2026-12-27</sub>

- **[pi-typesafe-jev](https://github.com/legacybridge-tech/pi-typesafe-jev)** — A pi extension that exposes TypeSafe (Jev, System One) judgments as five pi tools, so a model can make narrow semantic judgments while your code and your users keep control of thresholds, weights, and actions. <sub>(upstream description)</sub>
  <sub>`Plugin` · legacybridge-tech · `TS` · call site [`src/client.ts`](https://github.com/legacybridge-tech/pi-typesafe-jev/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[pijev](https://github.com/tonyzdev/pijev)** — PiJev: a terminal coding agent with Jev in the loop — Jev ranks the repository's files before the first call, picks skills and triages failures; your coding model writes the code. Built on Pi. <sub>(upstream description)</sub>
  <sub>`Project` · tonyzdev · `TS` · call site [`src/jev.ts`](https://github.com/tonyzdev/pijev/blob/HEAD/src/jev.ts), read 2026-09-24</sub>

- **[ps2-ai-agent](https://github.com/opaielsheikh/ps2-ai-agent)** — Autonomous PlayStation 2 AI Agent with real-time visual telemetry HUD powered by TypeSafe Jev System One <sub>(upstream description)</sub>
  <sub>`Project` · opaielsheikh · `Py` · call site [`agent_bridge.py`](https://github.com/opaielsheikh/ps2-ai-agent/blob/HEAD/agent_bridge.py), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[pydantic-jev-examples](https://github.com/adtyavrdhn/pydantic-jev-examples)** — Pydantic AI capabilities made stronger with Jev: small runnable demos, one file each <sub>(upstream description)</sub>
  <sub>`Project` · adtyavrdhn · `Py` · call site [`flappy_bird/jev_player.py`](https://github.com/adtyavrdhn/pydantic-jev-examples/blob/HEAD/flappy_bird/jev_player.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[Qualixar Jev Decision Layer](https://github.com/qualixar/decision-layer)** — Plugin and local MCP server that lets an agent hand Jev one closed question at a time, such as which tool, skill or format fits, whether a draft meets its brief, or which team a request belongs to, from 55 recipes; local policy gates check each typed answer and record a receipt. <sub>(written by a model)</sub>
  <sub>`Plugin` · qualixar · `Py` · `choice` · `score` · `noul` · call site [`plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py`](https://github.com/qualixar/decision-layer/blob/HEAD/plugins/qualixar-jev-decision-layer/runtime/jev_auto/providers.py), read by a model 2026-11-10</sub>

- **[question-kit](https://github.com/Engid/question-kit)** — TypeScript library of building blocks for Jev, with a Python port in preview, including a service agent: you describe a service as data, code runs the procedure, and Jev reads each customer turn for the intent, the values a step needs and the judgement calls, each behind a confidence gate. <sub>(written by a model)</sub>
  <sub>`SDK` · Engid · `TS` · `choice` · `noul` · `score` · call site [`packages/question-kit/core/typesafe.ts`](https://github.com/Engid/question-kit/blob/HEAD/packages/question-kit/core/typesafe.ts), read by a model 2026-11-11</sub>

- **[reflex](https://github.com/kaustav1996/reflex)** — A coding agent and personal assistant with System One reflexes (TypeSafe Jev) on top of the Pi coding agent <sub>(upstream description)</sub>
  <sub>`Plugin` · kaustav1996 · `TS` · call site [`src/extensions/typesafe/provider.ts`](https://github.com/kaustav1996/reflex/blob/HEAD/src/extensions/typesafe/provider.ts), read 2026-09-24</sub>

- **[reflex-computer-use](https://github.com/8itlab/reflex-computer-use)** — Computer-use MCP server for coding agents on macOS, Windows or a remote Windows machine that reads the accessibility tree and hands the small decisions to Jev: which element a goal means (choice), and whether something is on screen, worked or finished loading (noul), optionally from a screenshot. <sub>(written by a model)</sub>
  <sub>`Plugin` · 8itlab · `Py` · `choice` · `noul` · call site [`reflexcu/core.py`](https://github.com/8itlab/reflex-computer-use/blob/HEAD/reflexcu/core.py), read by a model 2026-11-15</sub>

- **[River Oaks District](https://github.com/BunsDev/river-oaks)** — Browser world modelled on Houston's River Oaks District with residents, a companion and a chauffeur: Jev picks each resident's immediate micro-action with one choice question per resident, batched in a single request, and picks the chauffeur's and companion's next actions the same way. <sub>(written by a model)</sub>
  <sub>`Project` · BunsDev · `Py` · `choice` · call site [`src/river_oaks/agents.py`](https://github.com/BunsDev/river-oaks/blob/HEAD/src/river_oaks/agents.py), read by a model 2026-12-05 · ⚠ `no licence`</sub>

- **[robo-harness](https://github.com/grmkris/robo-harness)** — SO-101 robot-arm agent workbench: Bun/Effect coordinator, React workbench, Python LeRobot motor owner <sub>(upstream description)</sub>
  <sub>`Project` · grmkris · `TS` · call site [`apps/server/src/decision/jev.ts`](https://github.com/grmkris/robo-harness/blob/HEAD/apps/server/src/decision/jev.ts), read 2026-09-22 · ⚠ `no licence`</sub>

- **[roverlab](https://github.com/juancamiloqhz/roverlab)** — A 3D planetary rover sandbox for experimenting with autonomous decisions using TypeSafe AI. <sub>(upstream description)</sub>
  <sub>`Project` · juancamiloqhz · `TS` · call site [`server/decisions.ts`](https://github.com/juancamiloqhz/roverlab/blob/HEAD/server/decisions.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[rpg-jev](https://github.com/lmvdz/rpg-jev)** — A living-world RPG whose NPCs are decided by TypeSafe's Jev judge model; code owns rules, numbers and state. <sub>(upstream description)</sub>
  <sub>`Project` · lmvdz · `TS` · call site [`spikes/m0-jev/src/run.ts`](https://github.com/lmvdz/rpg-jev/blob/HEAD/spikes/m0-jev/src/run.ts), read 2026-09-24 · ⚠ `no licence` `archived`</sub>

- **[s1s](https://github.com/cpaczek/s1s)** — System One Search: navigate and trace code with TypeSafe judgments and repository evidence <sub>(upstream description)</sub>
  <sub>`Project` · cpaczek · `TS` · call site [`src/client.ts`](https://github.com/cpaczek/s1s/blob/HEAD/src/client.ts), read 2026-09-22</sub>

- **[Skarva](https://github.com/david-lockley/Skarva)** — Figma-like canvas for building AI agent workflows: you connect blocks, and at each branch the app builds a choice question from the connected blocks and asks Jev which path to take, such as researching the web or creating a Word or Excel file. <sub>(written by a model)</sub>
  <sub>`Project` · david-lockley · `Rs` · `choice` · call site [`src/jev.rs`](https://github.com/david-lockley/Skarva/blob/HEAD/src/jev.rs), read by a model 2026-12-12</sub>

- **[skill-router](https://github.com/lomeshdutta/skill-router)** — Tell Claude Code which installed skill a session needs, using Jev (TypeSafe AI) for the decision and skills.sh for discovery. <sub>(upstream description)</sub>
  <sub>`Plugin` · lomeshdutta · `Py` · call site [`src/skill_router/router.py`](https://github.com/lomeshdutta/skill-router/blob/HEAD/src/skill_router/router.py), read 2026-09-22</sub>

- **[slidepilot](https://github.com/harshil1712/slidepilot)** — Voice-driven auto-advance for Slidev: at each pause a Cloudflare worker asks Cloudflare's own Clef models on Workers AI one Choice and three Nouls in Jev's request shape, and its own code decides whether to reveal the next click or slide. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · harshil1712 · `TS` · cited file [`apps/worker/src/decision.ts`](https://github.com/harshil1712/slidepilot/blob/HEAD/apps/worker/src/decision.ts), read by a model 2026-11-05 · ⚠ `not Jev itself`</sub>

- **[snake-jev](https://github.com/siroccomask/snake-jev)** — Snake controlled by parallel Jev assessments, with one API call per game tick. <sub>(upstream description)</sub>
  <sub>`Project` · siroccomask · `Py` · call site [`jev_controller.py`](https://github.com/siroccomask/snake-jev/blob/HEAD/jev_controller.py), read 2026-09-22 · ⚠ `one commit`</sub>

- **[sommelier](https://github.com/wide3751/sommelier)** — Claude Code mod that picks the model and effort for each request: Jev scores how much reasoning it needs and answers nouls on whether it starts a new task and whether it is high-risk, and code maps that onto a Haiku, Sonnet, Opus ladder; an optional choice suggests a skill. <sub>(written by a model)</sub>
  <sub>`Plugin` · wide3751 · `TS` · `score` · `noul` · `choice` · call site [`hooks/register.ts`](https://github.com/wide3751/sommelier/blob/HEAD/hooks/register.ts), read by a model 2026-11-09</sub>

- **[stepwarden](https://github.com/getexcited/stepwarden)** — Every tool call your agent makes, checked before it runs. A Claude Code plugin that uses TypeSafe AI's Jev to verify each pending tool call against the session plan, then allows it, asks you, or blocks it. Proof of concept <sub>(upstream description)</sub>
  <sub>`Plugin` · getexcited · `TS` · call site [`lib/jev.ts`](https://github.com/getexcited/stepwarden/blob/HEAD/lib/jev.ts), read 2026-09-22 · ⚠ `one commit`</sub>

- **[System-One Control Bench](https://github.com/Exemocaro/System-One-Control-Bench)** — Benchmark of whether a decision model can steer an agent through small grid puzzles: Jev reads the grid as text and chooses the next move from a list, against a shortest-route solver, chat models and the open Laya model, in fixed positions and in whole games. <sub>(written by a model)</sub>
  <sub>`Benchmark` · Exemocaro · `Py` · `choice` · call site [`src/system_one_control/players/remote.py`](https://github.com/Exemocaro/System-One-Control-Bench/blob/HEAD/src/system_one_control/players/remote.py), read by a model 2026-11-29</sub>

- **[system-one-chess](https://github.com/dperezcabrera/ai-chess-lab)** — Chess against Jev, TypeSafe AI's System One model, through OpenRouter. Built with the pico framework. <sub>(upstream description)</sub>
  <sub>`Project` · dperezcabrera · `Py` · call site [`ai_chess_lab/jev.py`](https://github.com/dperezcabrera/ai-chess-lab/blob/HEAD/ai_chess_lab/jev.py), read 2026-09-22</sub>

- **[terrarium](https://github.com/TheGali/terrarium)** — A sandbox where a TypeSafe System One model presses the controls of a small creature. Code runs the world. <sub>(upstream description)</sub>
  <sub>`Project` · thegali · `JS` · call site [`bench/run-jev.mjs`](https://github.com/TheGali/terrarium/blob/HEAD/bench/run-jev.mjs), read 2026-09-22</sub>

- **[Tic-Tac-Typed](https://github.com/jevplay-games/jev-tic-tac-toe)** — Tic-tac-toe in one page against Jev, where each Jev move is the answer to a typed question about the board and is kept on the record, with an authoritative backend, Discord sign-in, verified leaderboards, replays and rules-space analytics. <sub>(written by a model)</sub>
  <sub>`Project` · jevplay-games · `JS` · `choice` · call site [`server/jev.js`](https://github.com/jevplay-games/jev-tic-tac-toe/blob/HEAD/server/jev.js), read by a model 2026-12-28</sub>

- **[tictacjev](https://github.com/darthblanc/tictacjev)** — A tic-tac-toe app where one player is Jev, TypeSafe AI's System One Model with live confidence scores and probabilities. <sub>(upstream description)</sub>
  <sub>`Project` · darthblanc · `TS` · call site [`backend/app/jev_client.py`](https://github.com/darthblanc/tictacjev/blob/HEAD/backend/app/jev_client.py), read 2026-09-24 · ⚠ `one commit` `no licence`</sub>

- **[tinystruct-typesafe](https://github.com/tinystruct/tinystruct-typesafe-sdk)** — Lets natural language call existing tinystruct @Action methods with Jev as the dispatcher: a choice picks the action, and each argument comes from a choice over the enum's constants, a noul for a boolean or set member, or a choice over input spans. Low confidence is refused or asks for confirmation. <sub>(written by a model)</sub>
  <sub>`Integration` · tinystruct · `Java` · `choice` · `noul` · call site [`tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java`](https://github.com/tinystruct/tinystruct-typesafe-sdk/blob/HEAD/tinystruct-typesafe-client/src/main/java/org/tinystruct/typesafe/client/HttpTypesafeClient.java), read by a model 2026-11-23</sub>

- **[toolhunch](https://github.com/dfm88/toolhunch)** — Tool search for agents with large catalogs: instead of sending every tool definition on every call, toolhunch searches the catalog, then lets a fast decision model such as Jev choose the tool for the request from the candidates, or answer none. <sub>(written by a model)</sub>
  <sub>`Project` · dfm88 · `Py` · `choice` · call site [`src/toolhunch/decision/jev_wire.py`](https://github.com/dfm88/toolhunch/blob/HEAD/src/toolhunch/decision/jev_wire.py), read by a model 2026-11-29 · ⚠ `vendor numbers`</sub>

- **[toolscout (Claude Code mod)](https://github.com/adapt-to-it/toolscout)** — Claude Code mod for sessions with many MCP servers: it compacts the deferred tool list to one line per server, asks Jev with one yes/no question per tool group which groups each message needs, and adds a short hint to the prompt. Group definitions and the threshold are tuned against Jev. <sub>(written by a model)</sub>
  <sub>`Plugin` · adapt-to-it · `TS` · `noul` · call site [`hooks/routing/jev.ts`](https://github.com/adapt-to-it/toolscout/blob/HEAD/hooks/routing/jev.ts), read by a model 2026-12-22</sub>

- **[tsai-civ2](https://github.com/phyous/tsai-civ2)** — TypeSafe Jev plays original Civilization II in a browser, with live action probabilities. Experimental full-game harness. <sub>(upstream description)</sub>
  <sub>`Project` · phyous · `Py` · call site [`civ2/typesafe.py`](https://github.com/phyous/tsai-civ2/blob/HEAD/civ2/typesafe.py), read 2026-09-22</sub>

- **[Typedoku](https://github.com/jevplay-games/jev-sudoku-analytics)** — Sudoku race in which you and Jev solve the same puzzle on separate boards and the first correct completion wins; Jev answers each move as a typed choice question, so every digit it places comes with evidence you can inspect, on a Cloudflare Worker with D1. <sub>(written by a model)</sub>
  <sub>`Project` · jevplay-games · `JS` · `choice` · call site [`server/jev.js`](https://github.com/jevplay-games/jev-sudoku-analytics/blob/HEAD/server/jev.js), read by a model 2026-12-28</sub>

- **[typesafe-ai-firewall](https://github.com/AnshChoudhary/typesafe-ai-firewall)** — Shadow-mode validation harness for a pre-execution firewall on AI agent tool calls (TypeSafe/Jev). Real run, findings in report.md. <sub>(upstream description)</sub>
  <sub>`Project` · anshchoudhary · `Py` · call site [`firewall/judge.py`](https://github.com/AnshChoudhary/typesafe-ai-firewall/blob/HEAD/firewall/judge.py), read 2026-09-22 · ⚠ `no licence`</sub>

- **[typesafe-ai-trading-showcase](https://github.com/JordiParraCrespo/typesafe-ai-trading-showcase)** — Live BTC, ETH and XRP prices with a shared TypeSafe buy-or-wait demonstration over the last minute of real trades. No trades are placed.
  <sub>`Project` · jordiparracrespo · `TS` · call site [`lib/market.ts`](https://github.com/JordiParraCrespo/typesafe-ai-trading-showcase/blob/HEAD/lib/market.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[typesafe-chess](https://github.com/Dimesio/typesafe-chess)** — FUn little experiment with Typesafe AI Jev Model playing chess against stockfish :) <sub>(upstream description)</sub>
  <sub>`Project` · dimesio · `JS` · call site [`server/jev.js`](https://github.com/Dimesio/typesafe-chess/blob/HEAD/server/jev.js), read 2026-09-24 · ⚠ `no licence`</sub>

- **[typesafe-jev-drone-demo](https://github.com/kxzk/typesafe-jev-drone-demo)** — Three.js drone simulator with a Python backend and live TypeSafe Jev navigation <sub>(upstream description)</sub>
  <sub>`Project` · kxzk · `Py` · call site [`backend/jev.py`](https://github.com/kxzk/typesafe-jev-drone-demo/blob/HEAD/backend/jev.py), read 2026-09-22 · ⚠ `one commit` `no licence`</sub>

- **[typesafe-minecraft-demo](https://github.com/ellistev/typesafe-minecraft-demo)** — A Minecraft Java player controlled by TypeSafe AI, with live decisions, Canadian flag building, and a side-by-side dashboard. <sub>(upstream description)</sub>
  <sub>`Project` · ellistev · `JS` · call site [`src/decisions.cjs`](https://github.com/ellistev/typesafe-minecraft-demo/blob/HEAD/src/decisions.cjs), read 2026-09-24 · ⚠ `no licence`</sub>

- **[ui-generator-instinct-jev](https://github.com/joevidev/ui-generator-instinct-jev)** — Jev as a UI generator: describe a case in free text and Jev answers only typed questions over real option sets, picking and configuring an actual shadcn/ui component or page block. It never writes code or copy.
  <sub>`Project` · joevidev · `TS` · call site [`lib/typesafe-client.ts`](https://github.com/joevidev/ui-generator-instinct-jev/blob/HEAD/lib/typesafe-client.ts), read 2026-09-24 · ⚠ `no licence`</sub>

- **[WebJev](https://github.com/lexmount/webjev)** — Jev-like decision model tuned for browser use that picks the next action on a live page in one forward pass, served behind Jev's POST /v1/systemone shape and OpenRouter's decisions route, in front of vLLM, so a Jev browser agent can swap it in. <sub>(written by a model)</sub>
  <sub>`Jev-like alternative` · lexmount · `Py` · cited file [`evaluation/serving/adapter.py`](https://github.com/lexmount/webjev/blob/HEAD/evaluation/serving/adapter.py), read by a model 2026-11-10 · ⚠ `not Jev itself` `vendor numbers`</sub>

- **[Jev (Fully Tested) + Browser Use: FASTEST AI Agent I'VE TRIED YET!](https://www.youtube.com/watch?v=SNJ3yuJ_QwY)** — Wires Jev into Browser Use to drive a browser automation agent.
  <sub>`Video` · AICodeKing · ⚠ `unverified claims`</sub>

---

<sub>Generated from `catalog.json` by `scripts/build_readme.py`. Edit the catalogue, not this file.</sub>
