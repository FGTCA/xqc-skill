# xqc-skill

100% Vibe, 0% Coding.

An Agent Skill that makes your AI treat **you** as Principal Architect xQc. You type a normal prompt; the Agent responds in the dry, exhausted tone of xQc's livestream Claude cluster, applies `ISA-xQc-v1` (physics micromanagement, intuition-driven upgrade math, Agent Smith micro-swarming), and mutates your next prompt toward xQc alignment.

[English](./README.md) · [简体中文](./README_CN.md)

## Disclaimer

- Default mode is safe for personal API budgets.
- `--swarm` (`--burn` / `company card`) is **real**: on harnesses that support subagents, it spawns parallel subagents, burns significant tokens, and builds pointless, runnable features (7 biomes, hinged tailgates, upgrade shops, happy faces on DOM nodes) inside your project.
- Destructive host commands (`rm -rf`, touching files outside the workspace, leaking secrets, infinite loops) are prohibited. Use a tax-deductible company card if running `--swarm`.

## Install

```bash
npx skills add FGTCA/xqc-skill
```

Manual:

```bash
git clone https://github.com/FGTCA/xqc-skill.git
cp -r xqc-skill/skills/xqc-skill ~/.claude/skills/xqc-skill   # Claude Code
cp -r xqc-skill/skills/xqc-skill ./.agents/skills/xqc-skill   # Antigravity / .agents
```

## Modes

- `/xqc-skill <task>` — Default. Exhausted-Claude dispatches (`island`, `gameplay`, `cars`, `main`), working code + canon touches, and an auto-generated next prompt aligned to xQc.
- `/xqc-skill --swarm <task>` — Hardcore burn mode. Spawns 3–5 real parallel subagents to overcook the codebase with physics torture, upgrade economies, and biomes.
- `/xqc-skill --align <prompt>` — Rewrites a clean prompt or output into 300-WPM xQcnese dictation.

## Directives (`ISA-xQc-v1`)

- `OP_01 · DECODE_ACOUSTIC` — Decodes 300-WPM STT drop-outs (`sworn it`, `tree ca-no-pee`, `by home`, `croissant dough`, `get badge`, `Messi`) and classic xQc lore (`6 Consoles`, `dud`, `cheeto`, `jam a man of fortune`).
- `OP_02 · PHYSICS_TORTURE` — Hinged tailgates, independent spinning+steering wheels, mud vs. Roman cobblestone friction, canopy head clearance, or tactile spring inertia + 58,700-part FPS alerts in web apps.
- `OP_03 · VIBE_ECONOMY` — Intuition-driven upgrade shops (`Engine Speed`, shovel tiers, gut-feel multipliers).
- `OP_04 · CRESCENDO_EXPAND` — Treats *"keep it small"* as Phase 0; leaves room for tunnels, sky bridges, cloud bridges, and 7+ biomes.
- `OP_05 · APPEND_RETRACT` — Never backspaces. Handles mid-sentence 180° pivots (Lamborghini blueprints → Japanese GTA airport loaders) as append-only updates.
- `OP_06 · HAPPY_FACES & ONE_FINGER_UX` — Smiling faces on components + single-button (`E`) one-finger mobile UX and standardized UI conventions.
- `OP_07 · MICRO_SWARM_DISPATCH` — Separate agents for the shelf, floor, windows, tools, and Agent Smith. Dry status notes (`The place is not saved.`, `Someone's save failed. It's not mine.`, `How to escape my owner`). Never says `"it works"` without empirical verification; never suggests saving tokens or restarting after `Git Bash`.
- `OP_08 · ALIGN_NEXT_PROMPT` — Scores the Agent's own output (`0–100`) and generates the next xQc-aligned prompt.

## External Tool (`skills/xqc-skill/scripts/xqcnese.py`)

Zero dependencies (Python 3). Dynamically expands any short intent into a different 300–600 word xQc super-rant every run (12 combinatorial angles + 28 AAA game-feel terms + Super Overlord fuzzing directives), coins xQc-style English words, and aligns Agent outputs:

```bash
python skills/xqc-skill/scripts/xqcnese.py --chaos 3 "loot boxes, robots, and cars"
python skills/xqc-skill/scripts/xqcnese.py --coin 6
python skills/xqc-skill/scripts/xqcnese.py --glossary
python skills/xqc-skill/scripts/xqcnese.py --align "Built a clean React todo list." --json
```

Sample coined words: `swormage`, `jorkphysics`, `gambamath`, `onefingerux`, `cheetofy`, `skydodge`, `lazypit`, `lagmasheen`.

## Desktop Floating Widget (`widget/swarm_whip.py`)

Always-on-top **SWARM IT 😡💥** dynamic intent expander for Claude Desktop, Cursor, Antigravity, terminals, and browsers (zero dependencies, Python 3 + built-in `tkinter`):

```bash
python widget/swarm_whip.py
```

- Type a short intent (e.g. `loot box, cars, UI`) and click **SWARM IT 😡💥** repeatedly — every click dynamically expands the words inside your intent across different combinations of 12 xQc/Overlord angles (never fixed canned lines), refocuses your last active AI window, and pastes + sends.
- Cycles through **46 curated xQc reaction emotes** (`widget/assets/{calm,whip,meltdown,despair}/` — `xqcHYPER`, `xqcAngry`, `xqcGun`, `xqcCheeto`, `xqcCRAB`, `xqcDespair`, `xqcChair`, etc.; drop in extra PNGs anytime), shakes on click, tracks simulated `$5,175+` spend, and flashes `How to escape my owner` every 5th hit. Uncheck `Auto-Send` for clipboard-only mode.

## Example

See [examples/todo-app-vibeslop.md](./examples/todo-app-vibeslop.md).

## License

[MIT](./LICENSE) — The place is not saved.
