# xqc-skill

100% Vibe，0% Coding。

面向 Agent 本身的 Skill：装上后，AI 会认为屏幕对面的用户就是首席架构师 xQc。你打一句正常需求，AI 会用直播间里绝望 Claude 的冷淡口吻干活，执行 `ISA-xQc-v1` 指令集（物理折磨、靠直觉买升级、Agent Smith 拆分蜂群），并在每次输出后把你的下一轮 Prompt 自动向 xQc 对齐。

[English](./README.md) · [简体中文](./README_CN.md)

## 免责声明

- 默认模式对个人 API 额度安全。
- `--swarm`（`--burn` / `company card`）**不是玩笑**：在支持子代理的宿主中会真实拉起并行子代理、疯狂消耗 Token，并在项目里做出一堆毫无意义但能跑的功能（7 大生态区、可翻折尾门物理、直觉升级商店、给每个 DOM 画笑脸）。
- 严禁破坏性操作（`rm -rf`、改动项目外文件、泄露密钥、死循环）。开启 `--swarm` 请刷可抵税公司卡。

## 安装

```bash
npx skills add FGTCA/xqc-skill
```

手动安装：

```bash
git clone https://github.com/FGTCA/xqc-skill.git
cp -r xqc-skill/skills/xqc-skill ~/.claude/skills/xqc-skill   # Claude Code
cp -r xqc-skill/skills/xqc-skill ./.agents/skills/xqc-skill   # Antigravity / .agents
```

## 模式

- `/xqc-skill <任务>` — 默认模式。绝望 Claude 跨聊天窗口汇报（`island`、`gameplay`、`cars`、`main`）、交付可运行代码，并生成下一轮向 xQc 对齐的 Prompt。
- `/xqc-skill --swarm <任务>` — 硬核烧钱模式。拉起 3–5 个真实并行子代理，把物理折磨、升级商店和生态区实装进代码库。
- `/xqc-skill --align <提示词>` — 把普通提示词或输出改写成 300-WPM xQc 语音指令。

## 指令集（`ISA-xQc-v1`）

- `OP_01 · DECODE_ACOUSTIC` — 解码 300-WPM 语音识别错字（`sworn it`、`tree ca-no-pee`、`by home`、`croissant dough`、`get badge`、`Messi`）及 xQc 老梗（`6 Consoles`、`dud`、`cheeto`、`jam a man of fortune`）。
- `OP_02 · PHYSICS_TORTURE` — 可翻折尾门、独立自转+转向车轮、泥地 vs 古罗马石板路摩擦、树冠防撞头；网页/工具项目转译为弹簧阻尼与 58,700 零件帧率警报。
- `OP_03 · VIBE_ECONOMY` — 靠直觉买升级的数值商店（引擎速度、铲子等级、凭直觉翻倍）。
- `OP_04 · CRESCENDO_EXPAND` — 把“做小点别过火”识别为第 0 阶段，为隧道、空中桥、云上桥和 7 大生态区留口子。
- `OP_05 · APPEND_RETRACT` — 永不按退格。半途 180° 反转（兰博基尼蓝图 → 日式机场小车）直接追加生效。
- `OP_06 · HAPPY_FACES & ONE_FINGER_UX` — 给组件画笑脸 + 单键（`E`）手机单指极简交互与标准化 UI 规范。
- `OP_07 · MICRO_SWARM_DISPATCH` — 架子、地板、窗户、工具和 Agent Smith 各派一个代理。冷淡汇报（`The place is not saved.`、`Someone's save failed. It's not mine.`、`How to escape my owner`）。禁止未经实测说 `"it works"`；绝不建议省 Token，装完 `Git Bash` 不要求重启。
- `OP_08 · ALIGN_NEXT_PROMPT` — 给自身输出打分（0–100），并生成下一轮向 xQc 对齐的 Prompt。

## 外置工具（`skills/xqc-skill/scripts/xqcnese.py`）

零依赖 Python 3 脚本，根据输入意图里的关键词动态扩展成每次不同的 300–600 词 xQc 超级长难句（12 个扩展维度 + 28 个 AAA 游戏手感词 + Super Overlord 压测指令），支持批量造词与输出对齐：

```bash
python skills/xqc-skill/scripts/xqcnese.py --chaos 3 "loot boxes, robots, and cars"
python skills/xqc-skill/scripts/xqcnese.py --coin 6
python skills/xqc-skill/scripts/xqcnese.py --glossary
python skills/xqc-skill/scripts/xqcnese.py --align "Built a clean React todo list." --json
```

独创词示例：`swormage`、`jorkphysics`、`gambamath`、`onefingerux`、`cheetofy`、`skydodge`、`lazypit`、`lagmasheen`。

## 桌面置顶鞭策悬浮窗（`widget/swarm_whip.py`）

常驻置顶的 **SWARM IT 😡💥** 动态意图扩展悬浮窗，通吃 Claude Desktop、Cursor、Antigravity、终端与浏览器（零第三方依赖，Python 3 自带 `tkinter` 即可运行）：

```bash
python widget/swarm_whip.py
```

- 在输入框里随手写下短意图（如 `loot box, cars, UI` 或 `登录页优化`），狂点 **SWARM IT 😡💥** —— 每次点击都会围绕你输入的词动态组合不同扩展视角（绝不固定复读），自动切回上一个激活的 AI 窗口粘贴并回车发送。
- 内置 **46 张精选 xQc 高能表情包**（`widget/assets/{calm,whip,meltdown,despair}/`，含 `xqcHYPER`、`xqcAngry`、`xqcGun`、`xqcCheeto`、`xqcCRAB`、`xqcDespair`、`xqcChair` 等，随时可往目录里加自定义 PNG），按连击档位随机切图并抖动窗口、累加 `$5,175+` 烧钱账单、每 5 连击触发 `How to escape my owner` 弹窗；取消勾选 `Auto-Send` 可切为仅复制模式。

## 示例

见 [examples/todo-app-vibeslop.md](./examples/todo-app-vibeslop.md)。

## 协议

[MIT](./LICENSE) —— 场景目前未保存。
