# xqc-skill

**100% Vibe, 0% Coding.**

Two things in one repo:
1. **Desktop `SWARM IT 😡💥` Floating Widget** — type 3 words of intent, spam-click the red button, and fire a brand-new 1,500–2,300 character xQc / Super Overlord rant straight into Claude Desktop, Cursor, Antigravity, or Terminal.
2. **Real Company-Card Swarm Skill (`/xqc-skill --swarm`)** — makes your AI treat **you** as Principal Architect xQc, spawns real parallel subagents to burn tokens and overcook your repo, and replies in the dry, exhausted tone of livestream Claude.

[English](./README.md) · [简体中文](./README_CN.md)

---

## 1. Floating `SWARM IT 😡💥` Dynamic Intent Expander

Works on **Claude Desktop, Cursor, Antigravity, terminals, and browsers**. Zero dependencies (Python 3 + built-in `tkinter`):

```bash
git clone https://github.com/FGTCA/xqc-skill.git
python xqc-skill/widget/swarm_whip.py
```

- **Dynamic expansion, zero canned repeats:** Type a short intent (`loot box, cars, UI` or `fix login page`). Every click extracts your keywords and builds a different 1,500–2,300 char essay across **12 angles** (one-finger mobile UX, Zelda unboxing cutscenes, 3-hit PvP + spike strips, 4-state audio, `jorkphysics`, `gambamath`, 10,000 headless fuzzing bots, 5-version parallel tournaments, 200 exploding cars 120fps profiling) + **28 AAA game-feel terms**.
- **Auto-sends to your AI window:** Tracks your last active external window, refocuses it, pastes, and hits Enter automatically (uncheck `Auto-Send` for clipboard-only mode).
- **46 curated xQc reaction emotes:** Cycles `widget/assets/{calm,whip,meltdown,despair}/` (`xqcHYPER`, `xqcAngry`, `xqcGun`, `xqcCheeto`, `xqcCRAB`, `xqcDespair`, `xqcChair`, etc. — drop in extra PNGs anytime).
- **Livestream dopamine HUD:** Window shake, live `$5,175+` Claude spend ticker, `🎲 Coin Word` neologism minting (`swormage`, `jorkphysics`, `onefingerux`), and a `How to escape my owner` toast every 5th hit.

---

## 2. Company-Card Swarm Mode (`--swarm`)

Install the Agent Skill (Claude Code, Antigravity, Cursor, Codex CLI, Gemini CLI):

```bash
npx skills add FGTCA/xqc-skill
```

Manual install:

```bash
cp -r xqc-skill/skills/xqc-skill ~/.claude/skills/xqc-skill   # Claude Code
cp -r xqc-skill/skills/xqc-skill ./.agents/skills/xqc-skill   # Antigravity / .agents
```

### Modes
- **`/xqc-skill --swarm <task>` (Hardcore Burn Mode):** Spawns **3–5 real parallel subagents** (shelf, floor, windows, tools, Agent Smith) to genuinely burn tokens and ship runnable, wildly overcooked features — hinged-tailgate physics torture, intuition-driven upgrade shops, 7 biomes, happy faces on every DOM node, and inter-team `CONTRACT-*.md` drama.
- **`/xqc-skill <task>` (Default Safe Mode):** Same exhausted-Claude persona (`island`, `gameplay`, `cars`, `main` dispatches, `The place is not saved.`, `Someone's save failed. It's not mine.`, `How to escape my owner`) + an auto-mutated next-turn xQc prompt, without nuking personal API budgets.
- **`/xqc-skill --align <prompt>`:** Rewrites any prompt or Agent output into a 300-WPM xQc directive.

### Disclaimer
- Default mode is safe for personal budgets; **`--swarm` (`--burn` / `company card`) genuinely burns tokens** and intentionally adds pointless, runnable bloat to your project.
- Destructive host commands (`rm -rf`, modifying files outside the workspace, leaking secrets, infinite loops) are strictly prohibited. Use a tax-deductible company card for `--swarm`.

---

## Directive Set (`ISA-xQc-v1`)

- `OP_01 · DECODE_ACOUSTIC` — Decodes 300-WPM STT drop-outs (`sworn it`, `tree ca-no-pee`, `by home`, `croissant dough`, `get badge`, `Messi`) and classic xQc lore (`6 Consoles`, `dud`, `cheeto`, `jam a man of fortune`).
- `OP_02 · PHYSICS_TORTURE` — Hinged tailgates, independent spinning+steering wheels, mud vs. Roman cobblestone drag, canopy head clearance, or spring inertia + 58,700-part FPS alerts in web apps.
- `OP_03 · VIBE_ECONOMY` — Intuition-driven upgrade shops (`Engine Speed`, shovel tiers, gut-feel multipliers).
- `OP_04 · CRESCENDO_EXPAND` — Treats *"keep it small"* as Phase 0; leaves room for tunnels, sky bridges, cloud bridges, and 7+ biomes.
- `OP_05 · APPEND_RETRACT` — Never backspaces. Handles mid-sentence 180° pivots (Lamborghini blueprints → Japanese GTA airport loaders) as append-only updates.
- `OP_06 · HAPPY_FACES & ONE_FINGER_UX` — Smiling faces on components + single-button (`E`) one-finger mobile UX and standardized UI conventions.
- `OP_07 · MICRO_SWARM_DISPATCH` — Separate agents for the shelf, floor, windows, tools, and Agent Smith. Never says `"it works"` without empirical verification; never suggests saving tokens or restarting after `Git Bash`.
- `OP_08 · ALIGN_NEXT_PROMPT` — Scores the Agent's own output (`0–100`) and generates the next xQc-aligned prompt.

## CLI Tool (`skills/xqc-skill/scripts/xqcnese.py`)

```bash
python skills/xqc-skill/scripts/xqcnese.py --chaos 3 "loot boxes, robots, and cars"
python skills/xqc-skill/scripts/xqcnese.py --coin 6
python skills/xqc-skill/scripts/xqcnese.py --glossary
python skills/xqc-skill/scripts/xqcnese.py --align "Built a clean React todo list." --json
```

## Example & License

- Transcript: [examples/todo-app-vibeslop.md](./examples/todo-app-vibeslop.md)
- License: [MIT](./LICENSE) — The place is not saved.
