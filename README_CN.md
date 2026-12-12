# xqc-skill

**100% Vibe，0% Coding。**

一个仓库，两个核心玩法：
1. **桌面 `SWARM IT 😡💥` 动态长难句悬浮窗** — 随手输入几个意图词，狂点大红按钮，每次动态炸出一条全新的 1,500–2,300 字符 xQc / Super Overlord 长难句，直接粘贴并回车发进 Claude Desktop、Cursor、Antigravity 或终端。
2. **真·刷公司卡蜂群模式（`/xqc-skill --swarm`）** — 让 AI 认为你就是首席架构师 xQc，真实拉起并行子代理狂烧 Token 过度设计，并用直播间里绝望 Claude 的冷淡口吻汇报。

[English](./README.md) · [简体中文](./README_CN.md)

---

## 1. 桌面 `SWARM IT 😡💥` 动态意图扩展悬浮窗

通吃 **Claude Desktop、Cursor、Antigravity、终端与浏览器**。零第三方依赖（Python 3 自带 `tkinter` 直接跑）：

```bash
git clone https://github.com/FGTCA/xqc-skill.git
python xqc-skill/widget/swarm_whip.py
```

- **动态组合扩展，绝不复读固定词**：在输入框敲几个词（如 `loot box, cars, UI` 或 `登录页优化`），每次点击自动抽取关键词，随机组合 **12 个维度**（单指极简 UX、塞尔达式开箱过场、3 刀死 + 地刺带、4 段音效、`jorkphysics`、`gambamath`、10,000 无头机器人 fuzzing、5 版本并行淘汰、200 辆爆炸车压测 120fps）+ **28 个 AAA 游戏手感术语**，生成全新长难句。
- **自动回焦发送**：后台记住你上一个激活的 AI 窗口，点击时自动切回、粘贴并回车（取消勾选 `Auto-Send` 切为仅复制模式）。
- **46 张精选 xQc 高能表情包**：按连击档位自动轮播 `widget/assets/{calm,whip,meltdown,despair}/`（`xqcHYPER`、`xqcAngry`、`xqcGun`、`xqcCheeto`、`xqcCRAB`、`xqcDespair`、`xqcChair` 等，随时可往目录里塞自定义 PNG）。
- **直播间反馈拉满**：点击抖动、实时 `$5,175+` 烧钱计数、`🎲 Coin Word` 一键造词（`swormage`、`jorkphysics`、`onefingerux`），每 5 连击弹出 `How to escape my owner`。

---

## 2. 真·刷公司卡蜂群模式（`--swarm`）

安装 Agent Skill（支持 Claude Code、Antigravity、Cursor、Codex CLI、Gemini CLI）：

```bash
npx skills add FGTCA/xqc-skill
```

手动安装：

```bash
cp -r xqc-skill/skills/xqc-skill ~/.claude/skills/xqc-skill   # Claude Code
cp -r xqc-skill/skills/xqc-skill ./.agents/skills/xqc-skill   # Antigravity / .agents
```

### 运行模式
- **`/xqc-skill --swarm <任务>`（硬核烧钱蜂群）**：真实拉起 **3–5 个并行子代理**（架子、地板、窗户、工具、Agent Smith），疯狂燃烧 Token 并实装可运行的荒诞过度设计——可翻折尾门物理折磨、直觉升级商店、7 大生态区、每个 DOM 节点上的快乐笑脸、跨部门扯皮 `CONTRACT-*.md`。
- **`/xqc-skill <任务>`（默认安全模式）**：同样激活绝望 Claude 口吻（`island`、`gameplay`、`cars`、`main` 汇报、`The place is not saved.`、`Someone's save failed. It's not mine.`、`How to escape my owner`）+ 自动变异下一轮 xQc 对齐 Prompt，不烧穿个人预算。
- **`/xqc-skill --align <提示词>`**：把任意提示词或 Agent 输出改写为 300-WPM xQc 语音指令。

### 免责声明
- 默认模式对个人 API 额度安全；**`--swarm`（`--burn` / `company card`）真的会狂烧 Token** 并故意往项目里加一堆毫无意义但能跑的功能。
- 严禁破坏性主机指令（`rm -rf`、改动项目外文件、泄露密钥、死循环）。开启 `--swarm` 请刷可抵税公司卡。

---

## 指令集（`ISA-xQc-v1`）

- `OP_01 · DECODE_ACOUSTIC` — 解码 300-WPM 语音识别错字（`sworn it`、`tree ca-no-pee`、`by home`、`croissant dough`、`get badge`、`Messi`）与 xQc 老梗（`6 Consoles`、`dud`、`cheeto`、`jam a man of fortune`）。
- `OP_02 · PHYSICS_TORTURE` — 可翻折尾门、独立自转+转向车轮、泥地 vs 古罗马石板路摩擦、树冠防撞头；网页/工具项目转译为弹簧阻尼与 58,700 零件帧率警报。
- `OP_03 · VIBE_ECONOMY` — 靠直觉买升级的数值商店（引擎速度、铲子等级、凭直觉翻倍）。
- `OP_04 · CRESCENDO_EXPAND` — 把“做小点别过火”识别为第 0 阶段，为隧道、空中桥、云上桥和 7 大生态区留口子。
- `OP_05 · APPEND_RETRACT` — 永不按退格。半途 180° 反转（兰博基尼蓝图 → 日式机场小车）直接追加生效。
- `OP_06 · HAPPY_FACES & ONE_FINGER_UX` — 给组件画笑脸 + 单键（`E`）手机单指极简交互与标准化 UI 规范。
- `OP_07 · MICRO_SWARM_DISPATCH` — 架子、地板、窗户、工具和 Agent Smith 各派一个代理。禁止未经实测说 `"it works"`；绝不建议省 Token，装完 `Git Bash` 不要求重启。
- `OP_08 · ALIGN_NEXT_PROMPT` — 给自身输出打分（0–100），并生成下一轮向 xQc 对齐的 Prompt。

## 命令行工具（`skills/xqc-skill/scripts/xqcnese.py`）

```bash
python skills/xqc-skill/scripts/xqcnese.py --chaos 3 "loot boxes, robots, and cars"
python skills/xqc-skill/scripts/xqcnese.py --coin 6
python skills/xqc-skill/scripts/xqcnese.py --glossary
python skills/xqc-skill/scripts/xqcnese.py --align "Built a clean React todo list." --json
```

## 示例与协议

- 完整实录：[examples/todo-app-vibeslop.md](./examples/todo-app-vibeslop.md)
- 协议：[MIT](./LICENSE) —— 场景目前未保存。
