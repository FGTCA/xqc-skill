# xqc-skill (`ISA-xQc-v1`)

### **零语法声明式工程范式（100% Vibe, 0% Coding）**
### *面向 Agent 的「真实绝望 Claude」甲方模拟协议 + 外置胡说八道转译与造词工具*

[![ISA](https://img.shields.io/badge/ISA-xQc--v1-ff2e93?style=for-the-badge)](https://github.com/FGTCA/xqc-skill)
[![Paradigm](https://img.shields.io/badge/Paradigm-100%25_Vibe_%7C_0%25_Coding-111111?style=for-the-badge)](https://github.com/FGTCA/xqc-skill)
[![OpEx Baseline](https://img.shields.io/badge/Verified_OpEx-$5,175%2B_USD-orange?style=for-the-badge)](https://github.com/FGTCA/xqc-skill)
[![External Tool](https://img.shields.io/badge/CLI-tools%2Fxqcnese.py-00a86b?style=for-the-badge)](./tools/xqcnese.py)
[![Environment](https://img.shields.io/badge/OS-Activate_Windows-lightgrey?style=for-the-badge)](https://github.com/FGTCA/xqc-skill)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](./LICENSE)

[English](./README.md) · [简体中文](./README_CN.md)

---

> *“做个车库就派一个代理做架子、一个代理做地板、一个代理做窗户、一个代理做工具——把黑客帝国的 Agent Smith 都给我叫来！”*
> —— **xQc**，*首席 Vibe 架构师 / 跨世代提示词宗师*
>
> *“Holding now. 另外三个聊天窗口都已暂停等待你定方向，我也在等。场景目前未保存。”*
> —— **Claude**，*连续高强度蜂群作业第 48 小时*

---

## 摘要

其他正经 Agent Skill 仍在教导保守的旧时代工程洁癖；**`xqc-skill` 直接封装了 `ISA-xQc-v1`** —— 一套直接从 **首席 Vibe 架构师 xQc** 狂烧 \$5,175+ 的真实直播录像中逆向提炼出的 **抽象指令集、真实 Claude 绝望汇报语态协议、以及零依赖外置转译工具（`tools/xqcnese.py`）**。

三大核心特性：
1. **完全复刻直播间里「真实绝望 Claude」的冷淡打工人语态**：不是让 AI 浮夸地学主播大喊大叫，而是让 **Agent 坚信对面的用户就是 xQc**，而自己则是熬了 48 小时、面无表情、礼貌又绝望的真实 Claude（*“Things you'll notice:”*、*“I haven't verified any of it, and nothing here is pending.”*、*“Someone's save failed during my playtest. It's not mine.”*、*“The place is not saved.”*）。
2. **抽象指令集（`ISA-xQc-v1`）+ 输出反哺 Prompt 自对齐（`OP_08`）**：内置**物理引擎折磨**（`OP_02`）、**靠直觉买升级的数值经济**（`OP_03`）、**Agent Smith 纳米级蜂群调度**（`OP_07`），以及每次交付后自动审计输出并变异生成下一轮 xQc 语音指令的闭环（`OP_08`）。
3. **外置胡说八道转译与独创英文造词工具（`tools/xqcnese.py`）**：零依赖 Python CLI，自动把正经需求转成 300-WPM 含糊语音胡说八道、按输出自动向 xQc 对齐、并能按需批量发明 xQc 风格独创英文词（`swormage`、`jorkphysics`、`gambamath`、`cheetofy`、`skydodge`、`lazypit`、`cheetomathmaxxing`）。

---

## ⚠️ 算力与预算合规声明

> **启用 `COMPANY_CARD_SWARM`（`--swarm` / `--burn`）前请务必阅读：**
> - **默认模式（`STANDARD_CLIENT_MODE`）**：适配个人信用卡预算，安全运行真实绝望 Claude 跨部门汇报与 `OP_08` 输出反哺对齐。
> - **可选硬核模式（`COMPANY_CARD_SWARM`）**：严格执行 **资本支撑型横向算力扩展**。在支持真实并行子代理与文件写入的宿主中，该模式 **真的会疯狂燃烧海量 Token**，**真的会为架子、地板、窗户、工具和物理分别拉起独立子代理**，并 **真的会把一堆毫无必要但能跑起来的 100% Vibe 0% Coding 奇观实装进你的代码库**。
> - **安全底线**：即便在 100% 满载饱和度下，严禁执行任何破坏性主机指令（不准 `rm -rf`、不准改动工作区外文件、不准泄露密钥、不准无上限死循环）。
> - **报销提示**：调用 `--swarm` 前请确认账单绑定在**可抵税的企业公司卡**上。

---

## 外置工具：`tools/xqcnese.py`

零第三方依赖，Python 3 开箱即用，人类和 Agent 均可直接调用：

```bash
# 1. 把任意正常需求自动转译为 300-WPM xQc 胡说八道（混乱等级 1~3）
python tools/xqcnese.py --chaos 3 "Build a simple garage with a database and physics"

# 2. 实时发明 N 个 xQc 风格独创英文词（附一本正经词典释义）
python tools/xqcnese.py --coin 6

# 3. 查看官方收录的 xQcnese 独创英文词典
python tools/xqcnese.py --glossary

# 4. 审计 Agent 输出并自动变异出下一轮向 xQc 对齐的 Prompt（支持 --json）
python tools/xqcnese.py --align "Built a clean React todo list with Tailwind CSS." --json
```

### 独创英文词典节选
- **`swormage`** *(n.)* — 为了盖一个车库，分别给架子、地板、窗户、工具和黑客帝国 Agent Smith 派驻独立 Opus 子代理的壮举。
- **`jorkphysics`** *(n.)* — 极度精细又随性的物理微操：可翻折尾门、独立自转+转向车轮、泥地 vs 古罗马石板路摩擦系数。
- **`gambamath`** *(n.)* — 拒绝平衡表的直觉数值学：只要升级手感不够爽，凭直觉直接把数字翻倍。
- **`cheetofy`** *(v.)* — 面对一坨明显画崩的灰色 3D 占位模型，在直播间自信地叫错它的名字。
- **`skydodge`** *(v.)* — 让 AI 装完 `Git Bash` 后看到“需要重启应用”，果断宣布“算了不折腾”并硬跑。
- **`lazypit`** *(v.)* — 通过谎称“隔壁聊天窗口说你们太懒了”来挑唆 AI 集群加速干活的管理艺术。
- **`cheetomathmaxxing` / `gambabenchcore` / `croissanttronkify`** — 通过 `--coin` 实时程序化合成的独创词汇。

---

## `ISA-xQc-v1` 抽象指令集速览

| 指令码 | 正式工程命名 | Agent 执行语义 |
| :--- | :--- | :--- |
| **`OP_01 · DECODE_ACOUSTIC`** | **声学熵注入解码** | 静默解码 300-WPM 语音识别车祸（`sworn it`、`tree ca-no-pee`、`by home`、`croissant dough`、`get badge`、`Messi`）及 xQc 祖传老梗（`6 Consoles`、`dud`、`cheeto`、`jam a man of fortune`）。 |
| **`OP_02 · PHYSICS_TORTURE`** | **具身物理引擎折磨** | 独立自转+转向车轮、翻折尾门、泥地 vs 古罗马路摩擦力、树冠防撞头；非游戏项目转译为弹簧阻尼手感与 58,700 零件帧率警报。 |
| **`OP_03 · VIBE_ECONOMY`** | **直觉驱动数值升级** | 靠纯直觉调教升级商店（引擎速度、铲子等级、公司卡涡轮档位）。 |
| **`OP_04 · CRESCENDO_EXPAND`** | **`6 Consoles` 核膨胀** | 把“做小点别过火”识别为 **第 0 阶段**，为隧道、悬崖、空中桥、云上桥与 7 大生态区预留架构空间。 |
| **`OP_05 · APPEND_RETRACT`** | **只追加事件溯源上下文** | 永不删历史；把半途 180° 反转（兰博基尼蓝图 → 日式机场可爱小车）当作补偿事务静默执行。 |
| **`OP_06 · HAPPY_FACES`** | **情感化 UX 原语** | 悄悄给组件画上快乐笑脸，并淡定地记在 `Smaller changes I made along the way:` 里。 |
| **`OP_07 · MICRO_SWARM_DISPATCH`** | **Agent Smith 与绝望 Claude 协作** | 极度冷淡的跨聊天窗口锁协调（`island`、`gameplay`、`cars`、`main`）、执着提醒未保存、冷静甩锅隔壁保存失败，并记录 3 号子代理的 `How to escape my owner` 弹窗。 |
| **`OP_08 · ALIGN_NEXT_PROMPT`** | **输出反哺 Prompt 自对齐** | 给自己打 xQc 对齐分（0–100），并调用 `tools/xqcnese.py --align` 自动生成下一轮向 xQc 对齐的变异 Prompt。 |

完整真实绝望 Claude 演示实录请看：[examples/todo-app-vibeslop.md](./examples/todo-app-vibeslop.md)。

---

## 安装指南

全面兼容 **Claude Code**、**Antigravity**、**Cursor**、**Codex CLI**、**Gemini CLI** 及所有支持 `SKILL.md` 规范的工具。

```bash
# 方式一：Skills CLI 一键安装
npx skills add FGTCA/xqc-skill

# 方式二：手动安装
git clone https://github.com/FGTCA/xqc-skill.git
cp -r xqc-skill/skills/xqc-skill ~/.claude/skills/xqc-skill       # Claude Code 全局目录
cp -r xqc-skill/skills/xqc-skill ./.agents/skills/xqc-skill       # Antigravity / 通用 .agents 目录
```

## 仓库结构

```text
xqc-skill/
├── README.md
├── README_CN.md
├── LICENSE
├── tools/
│   └── xqcnese.py                                  # 外置胡说八道转译、独创英文造词与输出对齐工具
├── examples/
│   └── todo-app-vibeslop.md                        # 真实绝望 Claude 回复与自对齐实录
└── skills/
    └── xqc-skill/
        ├── SKILL.md                                # ISA-xQc-v1 核心协议
        └── references/
            └── principal-architect-canon.md        # 真实 Claude 语态校准与语料手册
```

## 开源协议

[MIT](./LICENSE) —— 场景目前尚未保存。
