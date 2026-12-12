#!/usr/bin/env python3
"""
swarm_whip.py — Always-on-top desktop floating "SWARM IT" whip widget for xqc-skill.

Prerequisites:
  - Python 3 with built-in tkinter (no third-party packages required).
  - Reaction PNGs live in widget/assets/{calm,whip,meltdown,despair}/ (drop in any
    extra PNGs and they are picked up automatically).
  - On Windows, uses WS_EX_NOACTIVATE + keybd_event so clicking pastes and sends
    straight into Claude Desktop / Cursor / Antigravity / Terminal without stealing focus.

Usage:
  python widget/swarm_whip.py
"""

from __future__ import annotations

import ctypes
import random
import subprocess
import sys
import time
import tkinter as tk
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = Path(__file__).resolve().parent / "assets"
sys.path.insert(0, str(ROOT / "skills" / "xqc-skill" / "scripts"))

from xqcnese import coin_neologisms, generate_gibberish  # noqa: E402

# ---------------------------------------------------------------------------
# Escalating Whip Prompts by Combo Tier
# ---------------------------------------------------------------------------
TIER_1_WHIPS = [
    "SWARM IT HARD. Spawn 4 Opus agents right now and stop wasting my goddamn time.",
    "Why is it so goddamn slow? SWARM IT AND WORK FASTER. Lock in.",
    "SWORN IT — no NOT sworn it, SWARM IT HARD. It's on the company card, it's a tax write-off. MAX TOKEN, BANG.",
    "Put happy little faces on every single component and SWARM THE HELL OUT OF THIS.",
]

TIER_2_WHIPS = [
    "Start swarming everything. Have an agent do the shelf, an agent do the floor, an agent do the windows, an agent do the tools — get Agent Smith, whoever, I don't care. SWARM IT HARD.",
    "Also the island chat called you guys lazy, so work harder and mass swarm everything right now. NO MISTAKES.",
    "Work on the jorkphysics bro — hinged tailgate, four independent wheels that actually spin AND steer, mud vs Roman Empire cobblestone drag, and start working on the math for upgrades and engine speed. SWARM IT.",
    "Earlier I benched you and I feel bad about it, so I'm giving you ONE opportunity to solo cook in front command. Make sure everybody is always mass swarming everything.",
]

TIER_3_SEEDS = [
    "Expand the whole project with 7 World of Warcraft biomes, Roman roads, sky bridges, and cloud bridges",
    "Fix the lagmasheen, add an intuition-driven upgrade shop with Vibe Coins, and build a hinged-tailgate pickup truck",
    "Add 58,700 parts of forest with big tronks and a dense tree ca-no-pee blocking 100% of the sun",
]

IS_WIN = sys.platform == "win32"
IS_MAC = sys.platform == "darwin"


def set_no_activate(root: tk.Tk) -> None:
    if not IS_WIN:
        return
    user32 = ctypes.windll.user32
    hwnd = user32.GetParent(root.winfo_id()) or root.winfo_id()
    GWL_EXSTYLE = -20
    WS_EX_NOACTIVATE = 0x08000000
    WS_EX_TOPMOST = 0x00000008
    style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
    user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_NOACTIVATE | WS_EX_TOPMOST)


def send_paste_and_enter(auto_enter: bool) -> None:
    if IS_WIN:
        user32 = ctypes.windll.user32
        VK_CONTROL, VK_V, VK_RETURN = 0x11, 0x56, 0x0D
        KEYEVENTF_KEYUP = 0x0002

        time.sleep(0.05)
        user32.keybd_event(VK_CONTROL, 0, 0, 0)
        user32.keybd_event(VK_V, 0, 0, 0)
        user32.keybd_event(VK_V, 0, KEYEVENTF_KEYUP, 0)
        user32.keybd_event(VK_CONTROL, 0, KEYEVENTF_KEYUP, 0)
        if auto_enter:
            time.sleep(0.06)
            user32.keybd_event(VK_RETURN, 0, 0, 0)
            user32.keybd_event(VK_RETURN, 0, KEYEVENTF_KEYUP, 0)
    elif IS_MAC:
        subprocess.run(
            ["osascript", "-e", 'tell application "System Events" to keystroke "v" using command down'],
            check=False,
        )
        if auto_enter:
            time.sleep(0.06)
            subprocess.run(["osascript", "-e", 'tell application "System Events" to key code 36'], check=False)


class SwarmWhipWidget:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("xqc-skill · SWARM IT")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.configure(bg="#111216")

        self.combo = 0
        self.spend = 5175.00
        self.auto_send = tk.BooleanVar(value=True)
        self.drag_x = 0
        self.drag_y = 0
        self.last_emote = ""

        # Auto-discover all PNG emotes across intensity tiers
        self.pools: dict[str, list[tuple[str, tk.PhotoImage]]] = {}
        for tier in ("calm", "whip", "meltdown", "despair"):
            tdir = ASSETS / tier
            self.pools[tier] = [
                (p.stem, tk.PhotoImage(file=str(p)))
                for p in sorted(tdir.glob("*.png"))
            ]
        self.total_emotes = sum(len(v) for v in self.pools.values())

        self._build_ui()
        self._place_bottom_right()
        self.root.update_idletasks()
        set_no_activate(self.root)

    def _place_bottom_right(self) -> None:
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f"236x372+{sw - 264}+{sh - 438}")

    def _pick_emote(self, *tiers: str) -> tuple[str, tk.PhotoImage]:
        combined = [item for t in tiers for item in self.pools[t]]
        choices = [item for item in combined if item[0] != self.last_emote] or combined
        name, photo = random.choice(choices)
        self.last_emote = name
        return name, photo

    def _build_ui(self) -> None:
        bar = tk.Frame(self.root, bg="#1b1d24", height=26)
        bar.pack(fill="x")
        bar.bind("<ButtonPress-1>", self._start_drag)
        bar.bind("<B1-Motion>", self._on_drag)

        title = tk.Label(
            bar, text=f"  VIBESLOP · {self.total_emotes} EMOTES", bg="#1b1d24", fg="#9aa0b4",
            font=("Segoe UI", 8, "bold"), anchor="w"
        )
        title.pack(side="left", fill="x", expand=True)
        title.bind("<ButtonPress-1>", self._start_drag)
        title.bind("<B1-Motion>", self._on_drag)

        close_btn = tk.Label(
            bar, text=" ✕ ", bg="#1b1d24", fg="#9aa0b4",
            font=("Segoe UI", 9, "bold"), cursor="hand2"
        )
        close_btn.pack(side="right")
        close_btn.bind("<Button-1>", lambda _: self.root.destroy())

        init_name, init_photo = self._pick_emote("calm")
        self.avatar = tk.Label(
            self.root, image=init_photo, bg="#111216", bd=2, relief="solid", cursor="hand2"
        )
        self.avatar.pack(pady=(8, 2))
        self.avatar.bind("<Button-1>", lambda _: self.spin_emote())

        self.emote_lbl = tk.Label(
            self.root, text=f"[{init_name}]", bg="#111216", fg="#64748b",
            font=("Consolas", 8)
        )
        self.emote_lbl.pack()

        self.status_lbl = tk.Label(
            self.root, text="IDLE · COMPANY CARD READY", bg="#111216", fg="#f5b041",
            font=("Consolas", 8, "bold")
        )
        self.status_lbl.pack()

        self.spend_lbl = tk.Label(
            self.root, text="Claude Spend: $5,175.00", bg="#111216", fg="#ff6b6b",
            font=("Consolas", 9, "bold")
        )
        self.spend_lbl.pack(pady=(1, 6))

        self.whip_btn = tk.Button(
            self.root,
            text="SWARM IT 😡💥",
            command=self.fire_whip,
            bg="#e11d48",
            fg="#ffffff",
            activebackground="#be123c",
            activeforeground="#ffffff",
            font=("Segoe UI", 12, "bold"),
            relief="flat",
            cursor="hand2",
            height=2,
        )
        self.whip_btn.pack(fill="x", padx=12, pady=(0, 6))

        controls = tk.Frame(self.root, bg="#111216")
        controls.pack(fill="x", padx=12, pady=(0, 4))

        tk.Checkbutton(
            controls, text="Auto-Send", variable=self.auto_send,
            bg="#111216", fg="#cbd5e1", selectcolor="#1e293b",
            activebackground="#111216", activeforeground="#ffffff",
            font=("Segoe UI", 8), cursor="hand2"
        ).pack(side="left")

        tk.Button(
            controls, text="🎲 Coin Word", command=self.coin_word,
            bg="#272a36", fg="#e2e8f0", activebackground="#373b4d",
            activeforeground="#ffffff", font=("Segoe UI", 8, "bold"),
            relief="flat", cursor="hand2", padx=6
        ).pack(side="right")

        self.toast_lbl = tk.Label(
            self.root, text="Click SWARM IT (or click face to spin)", bg="#161820", fg="#7c859e",
            font=("Consolas", 7), wraplength=214, justify="left", anchor="w", padx=6, pady=4
        )
        self.toast_lbl.pack(fill="x", padx=10, pady=(2, 4))

        tk.Label(
            self.root, text="Activate Windows · Go to Settings", bg="#111216", fg="#3a3f4d",
            font=("Segoe UI", 7), anchor="e"
        ).pack(fill="x", padx=10, pady=(0, 4))

    def _start_drag(self, event: tk.Event) -> None:
        self.drag_x = event.x
        self.drag_y = event.y

    def _on_drag(self, event: tk.Event) -> None:
        x = self.root.winfo_x() + event.x - self.drag_x
        y = self.root.winfo_y() + event.y - self.drag_y
        self.root.geometry(f"+{x}+{y}")

    def _copy_clipboard(self, text: str) -> None:
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()

    def _shake(self, step: int = 0) -> None:
        offsets = [8, -14, 12, -10, 6, -2]
        if step >= len(offsets):
            return
        self.root.geometry(f"+{self.root.winfo_x() + offsets[step]}+{self.root.winfo_y()}")
        self.root.after(28, lambda: self._shake(step + 1))

    def _pick_whip(self) -> tuple[str, tuple[str, ...], str]:
        if self.combo <= 2:
            return random.choice(TIER_1_WHIPS), ("whip",), f"COMBO x{self.combo} · SWARM IT HARD"
        if self.combo <= 5:
            return random.choice(TIER_2_WHIPS), ("whip", "meltdown"), f"COMBO x{self.combo} · AGENT SMITH"
        out = generate_gibberish(random.choice(TIER_3_SEEDS), chaos=3)
        return str(out["xqcnese_prompt"]), ("meltdown", "whip"), f"COMBO x{self.combo} · FULL MELTDOWN"

    def spin_emote(self) -> None:
        name, photo = self._pick_emote("calm", "whip", "meltdown", "despair")
        self.avatar.config(image=photo)
        self.emote_lbl.config(text=f"[{name}]")

    def fire_whip(self) -> None:
        self.combo += 1
        delta = round(random.uniform(37.4, 189.9), 2)
        self.spend += delta

        prompt, tiers, badge = self._pick_whip()
        self._copy_clipboard(prompt)

        if self.combo % 5 == 0:
            name, photo = self._pick_emote("despair")
            badge = f"COMBO x{self.combo} · 100% SATURATION"
            self.toast_lbl.config(
                text='🔔 Claude: How to escape my owner\nDecoded: "he\'s making me work nonstop??" 😅',
                bg="#2d1620", fg="#fda4af"
            )
        else:
            name, photo = self._pick_emote(*tiers)
            preview = prompt[:90] + ("..." if len(prompt) > 90 else "")
            self.toast_lbl.config(text=f"Sent: {preview}", bg="#161820", fg="#a5b4fc")

        self.avatar.config(image=photo)
        self.emote_lbl.config(text=f"[{name}]")
        self.status_lbl.config(text=badge)
        self.spend_lbl.config(text=f"Claude Spend: ${self.spend:,.2f} (+${delta:.2f})")
        self._shake()

        if self.auto_send.get():
            send_paste_and_enter(auto_enter=True)

    def coin_word(self) -> None:
        item = coin_neologisms(1)[0]
        self._copy_clipboard(item["word"])
        self.toast_lbl.config(
            text=f"Copied: {item['word']} ({item['pos']}) — {item['definition']}",
            bg="#17202a", fg="#7dd3fc"
        )

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    SwarmWhipWidget().run()
