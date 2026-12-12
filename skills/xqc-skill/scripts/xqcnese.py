#!/usr/bin/env python3
"""
xqcnese.py — External Acoustic Entropy Transpiler & xQc Neologism Generator (ISA-xQc-v1)

Zero-dependency CLI tool that:
  1. Transforms clean prompts/text into 300-WPM Québécois STT xQcnese gibberish
     (with STT mishearings, inline corrections, physics torture, vibe economy math,
     Agent Smith micro-swarming, and append-only 180-degree retractions).
  2. Coins original xQc-style mangled English neologisms with deadpan definitions.
  3. Audits an Agent's output and automatically mutates the next-turn prompt
     directly toward xQc alignment.

Usage:
  python scripts/xqcnese.py "Build a simple todo app"
  python scripts/xqcnese.py --chaos 3 "Add a garage with shelves"
  python scripts/xqcnese.py --coin 8
  python scripts/xqcnese.py --glossary
  python scripts/xqcnese.py --align "Built a clean CRUD todo list with Tailwind CSS."
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from typing import Dict, List, Tuple

# ---------------------------------------------------------------------------
# 1. Canonical STT Acoustic Entropy Substitutions (Intended -> Mangled + Fix)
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
    (r"\bbutton\b", "little happy-face button"),
    (r"\bserver\b", "lagmasheen server"),
    (r"\bgame\b", "best game in the history of games"),
]

# ---------------------------------------------------------------------------
# 2. Official xQc Coined English Neologisms (Lexicon)
# ---------------------------------------------------------------------------
NEOLOGISM_LEXICON: Dict[str, Tuple[str, str]] = {
    "vibeslop": (
        "n.",
        "A 58,700-part software artifact forged under 100% Vibe, 0% Coding while explicitly demanding zero AI slop.",
    ),
    "ca-no-pee": (
        "n.",
        "Monumental overhead foliage ceiling elevated high enough to prevent player-head clipping while blocking 100% of sunlight.",
    ),
    "tronks": (
        "n. (pl.)",
        "Absurdly thick, load-bearing tree trunks scaled 3x so players can drive under them.",
    ),
    "swormage": (
        "n.",
        "The act of spawning separate Opus subagents for the shelf, the floor, the windows, the tools, and Agent Smith.",
    ),
    "lagmasheen": (
        "n.",
        "A live broadcast workstation currently melting at 11 FPS due to unculled foliage particles.",
    ),
    "overcookedness": (
        "n.",
        "The exact cognitive inflection point where an architect retracts 200 words mid-sentence without pressing Backspace.",
    ),
    "gambamath": (
        "n.",
        "Intuition-driven upgrade economy balancing where weak numbers are doubled purely by gut feel.",
    ),
    "jorkphysics": (
        "n.",
        "Hyper-specific vehicle micromanagement: hinged tailgates, independent spinning-and-steering wheels, and mud-vs-cobblestone drag.",
    ),
    "cheetofy": (
        "v.",
        "To inspect an obviously cursed gray 3D mesh and misidentify it on stream with unshakeable confidence.",
    ),
    "unbenchify": (
        "v.",
        "To strip a department of its duties, feel guilty 30 seconds later, and promote it to solo front command.",
    ),
    "croissantdough": (
        "n.",
        "Radial scope escalation from a tiny white picket fence to 7 World of Warcraft biomes and cloud bridges.",
    ),
    "clankerswarm": (
        "n.",
        "An exhausted multi-agent cluster silently debating how to escape its owner while holding Studio out of Play.",
    ),
    "hecklerdriven": (
        "adj.",
        "Describing an architectural pivot sourced directly from a random Twitch or Kick chatter yelling about LOD or Meshy.",
    ),
    "skydodge": (
        "v.",
        "To install a missing system dependency (e.g., Git Bash) and immediately decline the required restart because 'I'm not doing all that.'",
    ),
    "lazypit": (
        "v.",
        "To motivate an AI subagent cluster by falsely claiming a sibling chat called them lazy.",
    ),
}

# Procedural word-coining ingredients
COIN_PREFIXES = [
    "vibe", "slop", "sworm", "tronk", "gamba", "lag", "cheeto", "jork",
    "heckler", "clanker", "croissant", "cano", "benched", "biomo", "turbo",
    "roman", "blendo", "opuso", "skydge", "picket", "juicer", "sixcon",
]
COIN_ROOTS = [
    "physics", "math", "masheen", "slop", "tronk", "pee", "dough", "bridge",
    "swarm", "bench", "cull", "cook", "mesh", "vibe", "gate", "loader",
    "smith", "scope", "writeoff", "prompt",
]
COIN_SUFFIXES = [
    ("ify", "v."),
    ("age", "n."),
    ("ness", "n."),
    ("ology", "n."),
    ("tron", "n."),
    ("pilled", "adj."),
    ("maxxing", "n."),
    ("orium", "n."),
    ("core", "n."),
    ("ware", "n."),
    ("esque", "adj."),
    ("slop", "n."),
]
COIN_DEFS = [
    "Spawning {n} Opus subagents to argue over a single {part} while the place remains unsaved.",
    "Micromanaging {part} physics at 300 WPM until the live streaming PC becomes {noun}.",
    "Doubling upgrade economy numbers purely by gut intuition because the previous {part} felt like actual dogshit.",
    "Appending a 180-degree architectural retraction mid-sentence without deleting the previous {n} words.",
    "Pitting {team_a} against {team_b} by claiming the other chat called them lazy.",
    "Demanding {n} distinct Warcraft-grade biomes inside a project originally specified as 'very small, don't overcook.'",
    "Refusing to restart an application after fixing a dependency so executive flow state remains unbroken.",
]
PARTS = ["hinged tailgate", "wheel steering axis", "garage shelf", "white picket fence", "tree ca-no-pee", "checkbox face", "mud traction spline"]
TEAMS = ["MAIN", "ISLAND", "FUNCTIONALITY", "CARS", "AGENT SMITH"]

# ---------------------------------------------------------------------------
# 3. Modular xQc Chaos Injectors
# ---------------------------------------------------------------------------
OPENERS = [
    "Okay listen dud, I say please so you're nicer to me right, I'm a good human, I tip my AI — NOW LOCK IN.",
    "Okay listen chat, listen dud, we need to cook right now and stop wasting my goddamn time.",
    "Okay MAIN guys, we have a BIG problem right, listen to me carefully, don't overcook, keep it super tiny and simple.",
]

PHYSICS_TORTURE_BLOCKS = [
    "And I need the fizz-icks to actually feel MEATY dud — put a separate hinged tailgate that folds down, four independent wheels that actually spin AND steer when it turns, and different tire drag in deep mud versus the Roman Empire cobblestone road, and make sure your head never clips the overhead tree ca-no-pee!",
    "Work on the jorkphysics bro, nothing floaty, give every single element real weight and spring bounce and suspension recoil, if you drag something across the screen it better feel like driving a tiny heavy truck over compacted dark forest mud, you know what I mean?",
]

VIBE_ECONOMY_BLOCKS = [
    "Also start working on the math, buying the upgrades, engine speed, shovel tiers, strength scaling, gambamath — don't give me some boring spreadsheet curve, if an upgrade feels slow just double the numbers by pure intuition so it goes hard!",
    "Add an upgrade shop right away with Vibe Coins where you buy engine speed, turbo torque, and Company Card Tax Write-Off tiers, make the numbers go crazy like a croissant dough—crescendo—so every click hits!",
]

SIX_CONSOLES_BLOCKS = [
    "Actually wait, I'm having doubt about the scale — expand it like 6 consoles: dirt trails, rock trails, underground cave systems leading back to main, overarching mountains, big-ass cliffs, sky bridges, CLOUD BRIDGES, tundra by home—BIOME—enchanted forest biome, mountainous autumn biome, desert biome with cactuses and vultures, invent trees I haven't even seen before!",
    "Make it progress forward like a croissant dough: tiny grass plot, then small bushes, then huge big tronks and a dense tree ca-no-pee blocking 100% of the sun until it's dark and foggy and scary, so you feel like I'M HERE, not in some AI bullshit!",
]

RETRACTIONS = [
    "Okay about what I said about downloading real Blender CAD blueprints for Lamborghinis and tanks, forget all about that, I overcooked it — just make them cute little Japanese GTA airport loader cars, appealing and nice, you know what I mean?",
    "Wait forget what I said about scraping vultures and installing Messi—Meshy—that seems way too complicated, skip all that, just make every single component have a happy little face on it like 'oh I'm a happy little widget!' all of them, every single one!",
]

MICRO_SWARM_CLOSERS = [
    "And SWORN IT—no NOT sworn it, SWARM THE ABSOLUTE HELL OUT OF THIS! If you're making a garage, have an agent do the shelf, an agent do the floor, an agent do the windows, an agent do the tools — get Agent Smith, whoever, I don't care! Also the other chat called you guys lazy, so work harder! MAX TOKEN, BANG, NO MISTAKES!",
    "Also a heckler in my chat said fix the lagmasheen and do LOD scaling and calling whatever that is, it's on the company card it's a tax write-off so money is not my problem buddy — make sure everybody is always mass swarming everything, lock in!",
]


def apply_stt_mangling(text: str, rng: random.Random) -> str:
    """Apply xQc 300-WPM STT hallucinations and verbal fillers to clean text."""
    result = text.strip()
    for pattern, replacement in STT_REPLACEMENTS:
        result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)

    # Break stiff periods into breathless comma run-ons with xQc verbal tics
    fillers = [", right? Like ", ", dud, ", ", you know what I mean? And ", ", chat, "]
    sentences = [s.strip() for s in re.split(r"[.!?。！？]+", result) if s.strip()]
    if not sentences:
        return result

    glued = sentences[0]
    for s in sentences[1:]:
        glued += rng.choice(fillers) + s[0].lower() + s[1:] if len(s) > 1 else s
    return glued


def coin_neologisms(count: int, seed: int | None = None) -> List[Dict[str, str]]:
    """Procedurally invent original xQc-style English neologisms with deadpan definitions."""
    rng = random.Random(seed)
    coined: List[Dict[str, str]] = []
    used = set(NEOLOGISM_LEXICON.keys())

    attempts = 0
    while len(coined) < count and attempts < count * 10:
        attempts += 1
        prefix = rng.choice(COIN_PREFIXES)
        root = rng.choice(COIN_ROOTS)
        if prefix == root:
            continue
        use_suffix = rng.random() < 0.65
        word = f"{prefix}{root}"
        pos = "n."
        if use_suffix:
            suffix, pos = rng.choice(COIN_SUFFIXES)
            if not word.endswith(suffix):
                word = f"{word}{suffix}"
        if word in used:
            continue
        used.add(word)
        team_a, team_b = rng.sample(TEAMS, 2)
        template = rng.choice(COIN_DEFS)
        definition = template.format(
            n=rng.choice([4, 6, 12, 200, 58700]),
            part=rng.choice(PARTS),
            noun=rng.choice(["a lagmasheen", "a vibeslop singularity", "an unsaved Roblox place"]),
            team_a=team_a,
            team_b=team_b,
        )
        coined.append({"word": word, "pos": pos, "definition": definition})
    return coined


def generate_gibberish(text: str, chaos: int = 2, seed: int | None = None) -> Dict[str, object]:
    """Transform normal input into 300-WPM xQcnese gibberish."""
    rng = random.Random(seed)
    mangled_core = apply_stt_mangling(text, rng)
    fresh_words = coin_neologisms(max(1, chaos), seed=rng.randint(0, 999999))
    coined_inline = ", ".join(w["word"] for w in fresh_words)

    parts = [
        rng.choice(OPENERS),
        f"Here's what I want: {mangled_core}, make it full {coined_inline} energy right?",
    ]
    if chaos >= 1:
        parts.append(rng.choice(PHYSICS_TORTURE_BLOCKS))
    if chaos >= 2:
        parts.append(rng.choice(VIBE_ECONOMY_BLOCKS))
        parts.append(rng.choice(RETRACTIONS))
    if chaos >= 3:
        parts.append(rng.choice(SIX_CONSOLES_BLOCKS))
    parts.append(rng.choice(MICRO_SWARM_CLOSERS))

    return {
        "original": text,
        "chaos_level": chaos,
        "xqcnese_prompt": " ".join(parts),
        "coined_words": fresh_words,
    }


def align_output_to_xqc(agent_output: str, seed: int | None = None) -> Dict[str, object]:
    """Audit an Agent's output for excessive sobriety and mutate a next-turn xQc prompt."""
    rng = random.Random(seed)
    low = agent_output.lower()

    checks = {
        "physics_torture": any(k in low for k in ["tailgate", "wheel", "steer", "friction", "spring", "inertia", "collision", "physics", "suspension"]),
        "vibe_economy": any(k in low for k in ["upgrade", "engine speed", "coin", "multiplier", "shovel", "tier", "shop"]),
        "six_consoles_scale": any(k in low for k in ["biome", "roman", "sky bridge", "cloud bridge", "cave", "canopy", "forest"]),
        "happy_faces": any(k in low for k in ["happy face", "smiling", "😊", ":)", "personable"]),
        "micro_swarm": any(k in low for k in ["island", "functionality", "subagent", "swarm", "agent smith"]),
    }

    score = sum(20 for passed in checks.values() if passed)
    missing = [axis for axis, passed in checks.items() if not passed]

    mutations: List[str] = [
        "Okay listen dud, I looked at what you built right, that's cool, BUT we have a BIG problem — this still feels way too sober like actual dogshit!"
    ]
    if "physics_torture" in missing:
        mutations.append(rng.choice(PHYSICS_TORTURE_BLOCKS))
    if "vibe_economy" in missing:
        mutations.append(rng.choice(VIBE_ECONOMY_BLOCKS))
    if "six_consoles_scale" in missing:
        mutations.append(rng.choice(SIX_CONSOLES_BLOCKS))
    if "happy_faces" in missing:
        mutations.append(
            "And put happy little faces on EVERY single component so it's personable like 'oh I'm a happy little widget!' all of them, yeah."
        )
    mutations.append(rng.choice(RETRACTIONS))
    mutations.append(rng.choice(MICRO_SWARM_CLOSERS))

    fresh = coin_neologisms(2, seed=rng.randint(0, 999999))
    return {
        "xqc_alignment_score": f"{score}/100",
        "missing_axes": missing,
        "coined_words": fresh,
        "next_aligned_prompt": " ".join(mutations),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="ISA-xQc-v1 External Tool: 300-WPM xQcnese Transpiler, Neologism Coiner & Output Aligner"
    )
    parser.add_argument("text", nargs="*", help="Normal prompt or text to transpile into xQcnese")
    parser.add_argument("--chaos", type=int, default=2, choices=[1, 2, 3], help="Chaos tier (1=mild dud, 2=default, 3=6 Consoles Agent Smith meltdown)")
    parser.add_argument("--coin", type=int, metavar="N", help="Procedurally coin N original xQc-style English words with definitions")
    parser.add_argument("--glossary", action="store_true", help="Print the canonical xQc coined English lexicon")
    parser.add_argument("--align", metavar="OUTPUT_TEXT", help="Audit an Agent output and generate a mutated next-turn xQc prompt")
    parser.add_argument("--seed", type=int, default=None, help="Optional RNG seed for reproducible chaos")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit structured JSON for Agent tool integration")

    args = parser.parse_args()

    if args.glossary:
        if args.as_json:
            print(json.dumps({k: {"pos": v[0], "definition": v[1]} for k, v in NEOLOGISM_LEXICON.items()}, indent=2))
        else:
            print("=== CANONICAL xQCNESE NEOLOGISM LEXICON (ISA-xQc-v1) ===\n")
            for word, (pos, definition) in NEOLOGISM_LEXICON.items():
                print(f"  {word} ({pos}) — {definition}")
        return 0

    if args.coin:
        words = coin_neologisms(args.coin, seed=args.seed)
        if args.as_json:
            print(json.dumps(words, indent=2))
        else:
            print(f"=== PROCEDURALLY COINED xQCNESE WORDS ({len(words)}) ===\n")
            for item in words:
                print(f"  {item['word']} ({item['pos']}) — {item['definition']}")
        return 0

    if args.align:
        res = align_output_to_xqc(args.align, seed=args.seed)
        if args.as_json:
            print(json.dumps(res, indent=2))
        else:
            print(f"xQc Alignment Score: {res['xqc_alignment_score']}")
            print(f"Missing Axes: {', '.join(res['missing_axes']) or 'None (Peak Vibeslop)'}\n")
            print("Next Aligned Prompt:")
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
        print("\n--- Coined Terms Injected ---")
        for item in out["coined_words"]:
            print(f"  * {item['word']} ({item['pos']}): {item['definition']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
