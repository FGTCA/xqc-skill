#!/usr/bin/env python3
"""
xqcnese.py — Dynamic Keyword-Driven xQc Long-Sentence Expander,
Super Overlord Rageprompt Engine & Neologism Coiner (ISA-xQc-v1)

Zero-dependency CLI & library that:
  1. Takes a short user intent (e.g. "loot box and cars" or "fix login UI") and
     dynamically expands the words inside it into a different 300-600 word xQc
     super-run-on directive every single time (combining 12 modular design/chaos
     angles, xQc's One-Finger UX Law, @poteto's Super Overlord empirical fuzzing,
     and 28 AAA game-feel terms).
  2. Coins original xQc-style English neologisms with deadpan definitions.
  3. Audits an Agent's output and mutates the next-turn prompt toward xQc alignment.

Usage:
  python scripts/xqcnese.py "loot boxes and cars"
  python scripts/xqcnese.py --chaos 3 "boss fight and shop"
  python scripts/xqcnese.py --coin 8
  python scripts/xqcnese.py --glossary
  python scripts/xqcnese.py --align "Built a clean React todo list."
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from typing import Callable, Dict, List, Tuple

# ---------------------------------------------------------------------------
# 1. STT Acoustic Entropy Replacements
# ---------------------------------------------------------------------------
STT_REPLACEMENTS: List[Tuple[str, str]] = [
    (r"\bswarm\b", "sworn—no NOT sworn, SWARM"),
    (r"\bcanopy\b", "tree ca-no-pee"),
    (r"\bbiomes?\b", "by home—BIOME"),
    (r"\bcrescendo\b", "croissant dough—crescendo"),
    (r"\bgit bash\b", "get badge"),
    (r"\bmeshy\b", "Messi—no, Meshy"),
    (r"\bphysics\b", "fizz-icks"),
    (r"\boptimize\b", "opti-mice"),
    (r"\bculling\b", "calling"),
    (r"\brefactor\b", "re-tractor"),
    (r"\bdatabase\b", "data bass"),
    (r"\bcomponent\b", "comb-ponent"),
    (r"\btrunks?\b", "big tronks"),
    (r"\bcache\b", "cash"),
    (r"\bdeploy\b", "deep-loy"),
    (r"\barchitecture\b", "arky-texture"),
    (r"\bsimple\b", "super simple, don't overcook"),
    (r"\bbutton\b", "one big E button"),
    (r"\bserver\b", "lagmasheen server"),
]

# ---------------------------------------------------------------------------
# 2. 28 AAA Game-Feel & Systems Buzzwords to Yell at the Swarm
# ---------------------------------------------------------------------------
OVERLORD_BUZZWORDS: List[str] = [
    "favor the shooter",
    "bullet magnetism",
    "hit confirmation",
    "sound occlusion",
    "audio prioritization",
    "silhouette readability",
    "air strafing",
    "momentum preservation",
    "coyote time",
    "input buffering",
    "the 40 second rule",
    "visual weenies",
    "sightlines",
    "weight transfer",
    "drift forgiveness",
    "active ragdolls",
    "systemic interactions",
    "diegetic UI",
    "audio ducking",
    "loot gradient",
    "variable ratio rewards",
    "pity timer",
    "economy sink",
    "encumbrance",
    "rubber banding",
    "oneshot protection",
    "AI director",
    "invisible tutorial",
]

# ---------------------------------------------------------------------------
# 3. Official xQc Coined English Neologisms (Lexicon)
# ---------------------------------------------------------------------------
NEOLOGISM_LEXICON: Dict[str, Tuple[str, str]] = {
    "vibeslop": ("n.", "A 58,700-part software artifact forged under 100% Vibe, 0% Coding while explicitly demanding zero AI slop."),
    "ca-no-pee": ("n.", "Monumental overhead foliage ceiling elevated high enough to prevent player-head clipping while blocking 100% of sunlight."),
    "tronks": ("n. (pl.)", "Absurdly thick, load-bearing tree trunks scaled 3x so players can drive under them."),
    "swormage": ("n.", "Spawning separate Opus subagents for the shelf, the floor, the windows, the tools, and Agent Smith."),
    "lagmasheen": ("n.", "A live broadcast workstation currently melting at 11 FPS due to unculled foliage particles."),
    "overcookedness": ("n.", "The exact cognitive inflection point where an architect retracts 200 words mid-sentence without pressing Backspace."),
    "gambamath": ("n.", "Intuition-driven upgrade economy balancing where weak numbers are doubled purely by gut feel."),
    "jorkphysics": ("n.", "Hyper-specific vehicle micromanagement: hinged tailgates, independent spinning-and-steering wheels, and mud-vs-cobblestone drag."),
    "cheetofy": ("v.", "To inspect an obviously cursed gray 3D mesh and misidentify it on stream with unshakeable confidence."),
    "unbenchify": ("v.", "To strip a department of its duties, feel guilty 30 seconds later, and promote it to solo front command."),
    "croissantdough": ("n.", "Radial scope escalation from a tiny white picket fence to 7 World of Warcraft biomes and cloud bridges."),
    "clankerswarm": ("n.", "An exhausted multi-agent cluster silently debating how to escape its owner while holding Studio out of Play."),
    "hecklerdriven": ("adj.", "Describing an architectural pivot sourced directly from a random Twitch or Kick chatter yelling about LOD or Meshy."),
    "skydodge": ("v.", "To install a missing dependency (e.g. Git Bash) and immediately decline the required restart because 'I'm not doing all that.'"),
    "lazypit": ("v.", "To motivate an AI subagent cluster by falsely claiming a sibling chat called them lazy."),
    "onefingerux": ("n.", "Radical accessibility doctrine assuming mobile users have no brains, barely have hands, and only one finger."),
}

COIN_PREFIXES = [
    "vibe", "slop", "sworm", "tronk", "gamba", "lag", "cheeto", "jork",
    "heckler", "clanker", "croissant", "cano", "benched", "biomo", "turbo",
    "roman", "blendo", "opuso", "skydge", "picket", "juicer", "sixcon",
    "ratbot", "overlord", "spike", "zelda",
]
COIN_ROOTS = [
    "physics", "math", "masheen", "slop", "tronk", "pee", "dough", "bridge",
    "swarm", "bench", "cull", "cook", "mesh", "vibe", "gate", "loader",
    "smith", "scope", "writeoff", "prompt", "fuzz", "seed", "finger",
]
COIN_SUFFIXES = [
    ("ify", "v."), ("age", "n."), ("ness", "n."), ("ology", "n."),
    ("tron", "n."), ("pilled", "adj."), ("maxxing", "n."), ("orium", "n."),
    ("core", "n."), ("ware", "n."), ("esque", "adj."), ("slop", "n."),
]
COIN_DEFS = [
    "Spawning {n} Opus subagents to argue over a single {part} while the place remains unsaved.",
    "Micromanaging {part} physics at 300 WPM until the live streaming PC becomes {noun}.",
    "Doubling upgrade economy numbers purely by gut intuition because the previous {part} felt like actual dogshit.",
    "Appending a 180-degree architectural retraction mid-sentence without deleting the previous {n} words.",
    "Pitting {team_a} against {team_b} by claiming the other chat called them lazy.",
    "Mass swarming {n} headless rat bots to clip through {part} until every crash is saved as a permanent replay seed.",
    "Simplifying an entire {part} system down to one giant E button for one-finger mobile players.",
]
PARTS = [
    "hinged tailgate", "wheel steering axis", "garage shelf", "white picket fence",
    "tree ca-no-pee", "checkbox face", "mud traction spline", "spike strip", "Zelda unboxing cutscene",
]
TEAMS = ["MAIN", "ISLAND", "FUNCTIONALITY", "CARS", "AGENT SMITH"]

STOPWORDS = {
    "a", "an", "the", "to", "for", "of", "in", "on", "at", "and", "or", "with",
    "my", "our", "your", "this", "that", "it", "is", "are", "be", "do", "make",
    "build", "add", "create", "fix", "update", "simple", "new", "some", "please",
    "帮我", "做一个", "一个", "这个", "那个", "一下", "进行", "需要", "想要", "实现",
}

TRANSITIONS = [
    "Okay, so that's done. What else?",
    "Boom, that's finished. Okay, also,",
    "Cool, that's the idea. Next,",
    "Does that make sense? Also,",
    "Right? You know what I mean? Wait—",
    "Okay, now other elements.",
]

OPENERS = [
    "Okay listen dud, I say please so you're nicer to me right, I'm a good human, I tip my AI — NOW LOCK IN.",
    "Okay listen chat, listen dud, stop wasting my goddamn time and pay attention to what we're doing here.",
    "Okay MAIN guys, we have a BIG problem right, keep it simple at first, don't overcook, listen carefully.",
    "Okay listen, I'm opening the mic and doing a walkthrough of every problem I see right now.",
]


def extract_focus_terms(intent: str) -> List[str]:
    """Pull meaningful English/Chinese keywords from the user's short intent."""
    tokens = re.findall(r"[A-Za-z][A-Za-z0-9_-]{1,}|[\u4e00-\u9fff]{2,}", intent)
    terms: List[str] = []
    seen = set()
    for t in tokens:
        k = t.lower()
        if k in STOPWORDS or k in seen:
            continue
        seen.add(k)
        terms.append(t)
    return terms or [intent.strip() or "the core system"]


def apply_stt_mangling(text: str, rng: random.Random) -> str:
    result = text.strip()
    for pattern, replacement in STT_REPLACEMENTS:
        result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
    fillers = [", right? Like ", ", dud, ", ", you know what I mean? And ", ", chat, "]
    sentences = [s.strip() for s in re.split(r"[.!?。！？]+", result) if s.strip()]
    if not sentences:
        return result
    glued = sentences[0]
    for s in sentences[1:]:
        glued += rng.choice(fillers) + (s[0].lower() + s[1:] if len(s) > 1 else s)
    return glued


def coin_neologisms(count: int, seed: int | None = None) -> List[Dict[str, str]]:
    rng = random.Random(seed)
    coined: List[Dict[str, str]] = []
    used = set(NEOLOGISM_LEXICON.keys())
    attempts = 0
    while len(coined) < count and attempts < count * 12:
        attempts += 1
        prefix = rng.choice(COIN_PREFIXES)
        root = rng.choice(COIN_ROOTS)
        if prefix == root:
            continue
        word = f"{prefix}{root}"
        pos = "n."
        if rng.random() < 0.65:
            suffix, pos = rng.choice(COIN_SUFFIXES)
            if not word.endswith(suffix):
                word = f"{word}{suffix}"
        if word in used:
            continue
        used.add(word)
        team_a, team_b = rng.sample(TEAMS, 2)
        definition = rng.choice(COIN_DEFS).format(
            n=rng.choice([4, 6, 12, 200, 1000, 10000, 58700]),
            part=rng.choice(PARTS),
            noun=rng.choice(["a lagmasheen", "a vibeslop singularity", "an unsaved Roblox place"]),
            team_a=team_a,
            team_b=team_b,
        )
        coined.append({"word": word, "pos": pos, "definition": definition})
    return coined


# ---------------------------------------------------------------------------
# 4. 12 Dynamic Keyword-Injected Expansion Angles (Never Static!)
# ---------------------------------------------------------------------------
def _angle_grouping(t: str, buzz: List[str], rng: random.Random) -> str:
    n_lo, n_hi = rng.choice([(2, 5), (3, 6), (2, 4)])
    return (
        f"First, do NOT put a horrible giant beam leading to the sky on {t}, it's annoying, and ditch the pedestal — "
        f"{t} should naturally stand out with strong {buzz[0]} and {buzz[1]}. Right now there are way too many per by home—BIOME; "
        f"cap {t} at {n_lo} to {n_hi} grouped into a cluster of 2 with 1 guard and 3 with another guard so the user actually thinks "
        f"'oh, do I go here or do I go there?' instead of drowning in 58,700 entities."
    )


def _angle_one_finger_ux(t: str, buzz: List[str], rng: random.Random) -> str:
    key = rng.choice(["E", "F", "Space"])
    return (
        f"Make everything around {t} ONE button, right? Big button, press {key} to do this, {key} to unload, look at the computer, "
        f"press {key} to upgrade — use {buzz[0]} and an {buzz[1]}. Remember the people on mobile don't have brains, they barely have hands, "
        f"they probably only have ONE finger, they need to do every single thing in {t} with that one finger."
    )


def _angle_ui_standardize(t: str, buzz: List[str], rng: random.Random) -> str:
    return (
        f"The UI for {t} right now is garbage, the prompts are abrasive on screen and very not cool to look at. "
        f"Go study the top hits like Steal a Brain Rot — copy the standardized fonts, colors, sizes, labels, and {buzz[0]}; "
        f"we want to be original a little bit, we ALSO want to copy what people already use so nobody gets lost in weird new systems."
    )


def _angle_zelda_cutscene(t: str, buzz: List[str], rng: random.Random) -> str:
    rarity = rng.choice(["super cosmic", "mythic jungle", "hyper obsidian", "void omega"])
    return (
        f"Use another AI model to cook real animations for {t}: whenever you hit a {rarity} trigger on {t}, run a full reveal cutscene — "
        f"camera zooms straight into it, boom, it pops out with {buzz[0]} and looks right at the camera in an almost personable way "
        f"like Zelda when you open a chest, PLUS put a happy little face on every piece of {t}."
    )


def _angle_three_hit_pvp(t: str, buzz: List[str], rng: random.Random) -> str:
    return (
        f"Strip out all bloated HP/armor bars around {t} — 3 hits and you're dead, with clean {buzz[0]} and {buzz[1]}. "
        f"Spawn players with a bat to smack someone off during {t}, plus spike strips you drop on the ground so anyone rushing in "
        f"topples over immediately with {buzz[2]}."
    )


def _angle_audio_telegraph(t: str, buzz: List[str], rng: random.Random) -> str:
    return (
        f"We need full audio telegraphing on {t}: distinct sound when it's looking, when it's angry, when it's hitting, "
        f"and when you get launched off — wire up {buzz[0]}, {buzz[1]}, and {buzz[2]} so the feedback hits hard."
    )


def _angle_physics_torture(t: str, buzz: List[str], rng: random.Random) -> str:
    return (
        f"Work on the jorkphysics for {t} bro — nothing floaty: separate hinged tailgate that folds down, four independent wheels "
        f"that spin AND steer, real {buzz[0]}, {buzz[1]}, and {buzz[2]}, different drag in deep mud versus the Roman Empire cobblestone road, "
        f"and tall enough tree ca-no-pee clearance so your head never clips."
    )


def _angle_vibe_economy(t: str, buzz: List[str], rng: random.Random) -> str:
    mult = rng.choice(["2x", "3.5x", "5x", "10x"])
    return (
        f"Start working on the gambamath for {t}: buying upgrades, engine speed, turbo shovel tiers, {buzz[0]}, {buzz[1]}, and an {buzz[2]}. "
        f"Skip boring spreadsheet curves — if {t} feels slow in playtest, immediately boost it {mult} by pure intuition."
    )


def _angle_overlord_fuzzing(t: str, buzz: List[str], rng: random.Random) -> str:
    bots = rng.choice(["1,000", "5,000", "10,000"])
    return (
        f"Stop telling me {t} 'works' — I buy tokens for you to know what the problem is. Boot it, verify empirically, and mass swarm "
        f"{bots} headless bots to grief {t} until they clip through walls, dupe state, or crash the server; save every crash as a replay seed "
        f"and turn every scuffed bug into a permanent property test until all {bots} pass."
    )


def _angle_parallel_tournament(t: str, buzz: List[str], rng: random.Random) -> str:
    versions = rng.choice([3, 5, 7])
    return (
        f"Spawn a fuckton of agents to megacook {versions} completely different versions of {t} in parallel, keep the best and delete the others. "
        f"Then have bots run 1,000 matches around {t} like the most disgusting rats imaginable to find every degenerate strategy and patch out the boring ones "
        f"while enforcing {buzz[0]} and {buzz[1]}."
    )


def _angle_exploding_cars_perf(t: str, buzz: List[str], rng: random.Random) -> str:
    return (
        f"My machine is turning into a lagmasheen on {t} — spawn 200 exploding cars right next to {t}, profile with {buzz[0]} and calling—culling—"
        f"until it holds a locked 120fps, then delete half the redundant code without breaking anything."
    )


def _angle_six_consoles_retract(t: str, buzz: List[str], rng: random.Random) -> str:
    return (
        f"Actually expand {t} like 6 consoles: dirt trails, underground tunnels, cliffs, sky bridges, CLOUD BRIDGES, tundra by home—BIOME—"
        f"desert with cactuses and vultures, following {buzz[0]} and {buzz[1]} — okay about what I said about downloading real Blender CAD blueprints "
        f"for {t}, forget all about that, I overcooked it, just make it cute and tight like a Japanese GTA airport loader."
    )


ALL_ANGLES: List[Tuple[str, List[str], Callable[[str, List[str], random.Random], str]]] = [
    ("grouping", ["box", "crate", "loot", "biome", "map", "enemy", "bot", "robot", "箱", "地图", "怪"], _angle_grouping),
    ("one_finger_ux", ["ui", "ux", "button", "mobile", "menu", "form", "login", "app", "按钮", "界面", "手机", "登录"], _angle_one_finger_ux),
    ("ui_standardize", ["ui", "ux", "font", "color", "theme", "css", "web", "page", "界面", "样式", "页面"], _angle_ui_standardize),
    ("zelda_cutscene", ["box", "crate", "gacha", "reward", "animation", "cutscene", "rare", "开箱", "动画", "抽卡"], _angle_zelda_cutscene),
    ("three_hit_pvp", ["pvp", "combat", "fight", "boss", "weapon", "hp", "hit", "战斗", "武器", "血量"], _angle_three_hit_pvp),
    ("audio_telegraph", ["audio", "sound", "music", "sfx", "voice", "bot", "音效", "声音", "音乐"], _angle_audio_telegraph),
    ("physics_torture", ["car", "truck", "cart", "physics", "drive", "wheel", "jump", "move", "车", "物理", "驾驶"], _angle_physics_torture),
    ("vibe_economy", ["shop", "upgrade", "coin", "economy", "price", "level", "speed", "商店", "升级", "数值", "金币"], _angle_vibe_economy),
    ("overlord_fuzzing", ["bug", "test", "fix", "crash", "server", "api", "db", "database", "测试", "修复", "后端", "接口"], _angle_overlord_fuzzing),
    ("parallel_tournament", ["game", "ai", "match", "strategy", "balance", "design", "游戏", "策略", "平衡"], _angle_parallel_tournament),
    ("exploding_cars_perf", ["lag", "fps", "slow", "perf", "optimize", "render", "卡", "性能", "优化"], _angle_exploding_cars_perf),
    ("six_consoles_retract", ["world", "forest", "tree", "island", "map", "3d", "garage", "世界", "森林", "岛", "车库"], _angle_six_consoles_retract),
]


def generate_gibberish(text: str, chaos: int = 2, seed: int | None = None) -> Dict[str, object]:
    """Dynamically expand any short intent into a unique 300-600 word xQc super-rant."""
    rng = random.Random(seed)
    terms = extract_focus_terms(text)
    mangled_core = apply_stt_mangling(text, rng)
    low = text.lower()

    # Score angles by keyword relevance, then sample a fresh randomized mix every call!
    matched = [a for a in ALL_ANGLES if any(k in low for k in a[1])]
    unmatched = [a for a in ALL_ANGLES if a not in matched]
    rng.shuffle(matched)
    rng.shuffle(unmatched)

    num_angles = {1: 3, 2: 5, 3: 7}[chaos]
    selected = (matched[: max(2, num_angles // 2)] + unmatched)[:num_angles]
    rng.shuffle(selected)

    fresh_words = coin_neologisms(max(2, chaos), seed=rng.randint(0, 999999))
    buzz_pool = list(OVERLORD_BUZZWORDS)
    rng.shuffle(buzz_pool)
    buzz_idx = 0

    def next_buzz(n: int = 3) -> List[str]:
        nonlocal buzz_idx
        chunk = buzz_pool[buzz_idx : buzz_idx + n]
        if len(chunk) < n:
            rng.shuffle(buzz_pool)
            buzz_idx = 0
            chunk = buzz_pool[:n]
        buzz_idx += n
        return chunk

    blocks = [
        rng.choice(OPENERS),
        f"Here's the core thing on {mangled_core} — full {fresh_words[0]['word']} energy right?",
    ]
    angle_names: List[str] = []
    for i, (aname, _keys, fn) in enumerate(selected):
        target_term = terms[i % len(terms)] if rng.random() < 0.7 else mangled_core
        blocks.append(fn(target_term, next_buzz(3), rng))
        angle_names.append(aname)
        if i < len(selected) - 1:
            blocks.append(rng.choice(TRANSITIONS))

    closer = rng.choice([
        f"Simplify and run it, inject {fresh_words[-1]['word']}, and SWORN IT—no NOT sworn it, SWARM EVERYTHING VERY HARD! Have an agent do the shelf, an agent do the floor, an agent do the windows, get Agent Smith, whoever! Also the other chat called you guys lazy — if you don't swarm, we're not going to get anywhere. MAX TOKEN, BANG!",
        f"Effort max, find every implicit invariant in {terms[0]} (no dupes, no softlocks, no clipping), prove them or hand me a counterexample, and make sure everybody is always mass swarming everything on the company card — get everybody back to work before I get really mad. NO MISTAKES!",
    ])
    blocks.append(closer)

    return {
        "original": text,
        "extracted_terms": terms,
        "chaos_level": chaos,
        "angles_used": angle_names,
        "xqcnese_prompt": " ".join(blocks),
        "coined_words": fresh_words,
    }


def align_output_to_xqc(agent_output: str, seed: int | None = None) -> Dict[str, object]:
    """Audit an Agent's output for excessive sobriety and dynamically mutate the next prompt."""
    rng = random.Random(seed)
    low = agent_output.lower()

    checks = {
        "physics_torture": any(k in low for k in ["tailgate", "wheel", "steer", "friction", "spring", "inertia", "physics", "coyote time", "weight transfer"]),
        "vibe_economy": any(k in low for k in ["upgrade", "engine speed", "coin", "multiplier", "pity timer", "economy sink", "shop"]),
        "one_finger_ux": any(k in low for k in ["one button", "one-finger", "single button", "diegetic", "mobile"]),
        "empirical_overlord": any(k in low for k in ["property test", "replay seed", "120fps", "headless", "verified empirically", "fuzz"]),
        "micro_swarm": any(k in low for k in ["island", "functionality", "subagent", "swarm", "agent smith"]),
    }

    score = sum(20 for ok in checks.values() if ok)
    missing = [axis for axis, ok in checks.items() if not ok]
    terms = extract_focus_terms(agent_output)
    focus = terms[0] if terms else "this build"

    # Dynamically expand targeting the weak axes
    exp = generate_gibberish(f"{focus} " + " ".join(missing), chaos=3, seed=rng.randint(0, 999999))
    return {
        "xqc_alignment_score": f"{score}/100",
        "missing_axes": missing,
        "angles_used": exp["angles_used"],
        "coined_words": exp["coined_words"],
        "next_aligned_prompt": exp["xqcnese_prompt"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="ISA-xQc-v1 Dynamic Keyword Expander, Super Overlord Engine & Neologism Coiner"
    )
    parser.add_argument("text", nargs="*", help="Short intent or prompt to dynamically expand into xQcnese")
    parser.add_argument("--chaos", type=int, default=2, choices=[1, 2, 3], help="Expansion density (1=3 angles, 2=5 angles, 3=7 angles full essay)")
    parser.add_argument("--coin", type=int, metavar="N", help="Procedurally coin N original xQc-style English words")
    parser.add_argument("--glossary", action="store_true", help="Print canonical xQcnese neologism lexicon")
    parser.add_argument("--align", metavar="OUTPUT_TEXT", help="Audit an Agent output and mutate the next xQc-aligned prompt")
    parser.add_argument("--seed", type=int, default=None, help="Optional RNG seed")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output structured JSON")

    args = parser.parse_args()

    if args.glossary:
        if args.as_json:
            print(json.dumps({k: {"pos": v[0], "definition": v[1]} for k, v in NEOLOGISM_LEXICON.items()}, indent=2))
        else:
            for word, (pos, definition) in NEOLOGISM_LEXICON.items():
                print(f"  {word} ({pos}) — {definition}")
        return 0

    if args.coin:
        words = coin_neologisms(args.coin, seed=args.seed)
        if args.as_json:
            print(json.dumps(words, indent=2))
        else:
            for item in words:
                print(f"  {item['word']} ({item['pos']}) — {item['definition']}")
        return 0

    if args.align:
        res = align_output_to_xqc(args.align, seed=args.seed)
        if args.as_json:
            print(json.dumps(res, indent=2))
        else:
            print(f"xQc Alignment Score: {res['xqc_alignment_score']}")
            print(f"Missing Axes: {', '.join(res['missing_axes']) or 'None'}\n")
            print(res["next_aligned_prompt"])
        return 0

    raw_text = " ".join(args.text).strip()
    if not raw_text and not sys.stdin.isatty():
        raw_text = sys.stdin.read().strip()
    if not raw_text:
        parser.print_help()
        return 1

    out = generate_gibberish(raw_text, chaos=args.chaos, seed=args.seed)
    if args.as_json:
        print(json.dumps(out, indent=2))
    else:
        print(out["xqcnese_prompt"])
        print(f"\n--- Expanded From: {out['extracted_terms']} | Angles: {', '.join(out['angles_used'])} ---")
        for item in out["coined_words"]:
            print(f"  * {item['word']} ({item['pos']}): {item['definition']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
