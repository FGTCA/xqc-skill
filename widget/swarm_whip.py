#!/usr/bin/env python3
"""
swarm_whip.py — Always-on-top desktop floating "SWARM IT" intent expander & whip widget.

Prerequisites:
  - Python 3 with built-in tkinter (zero third-party packages required).
  - Reaction PNGs live in widget/assets/{calm,whip,meltdown,despair}/.
  - Type a short intent in the input box (e.g. "loot boxes and cars" or "fix login UI")
    and click SWARM IT repeatedly — every click dynamically expands the words inside
    your intent into a different 300-600 word xQc super-rant and pastes+sends it back
    into your last active AI window (Claude Desktop / Cursor / Antigravity / Terminal).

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

FALLBACK_INTENTS = [
    "loot boxes, robots, and cars",
    "PvP combat, bats, and spike strips",
    "mobile UI, shop upgrades, and audio",
    "forest biomes, sky bridges, and 120fps optimization",
    "Zelda crate unboxing cutscene and happy faces",
    "login flow, database speed, and error handling",
]

PLACEHOLDER = "Type intent (e.g. loot box, UI, cars)..."

IS_WIN = sys.platform == "win32"
IS_MAC = sys.platform == "darwin"


def get_own_hwnd(root: tk.Tk) -> int:
    if not IS_WIN:
        return 0
    user32 = ctypes.windll.user32
    return int(user32.GetParent(root.winfo_id()) or root.winfo_id())


def get_foreground_hwnd() -> int:
    if not IS_WIN:
        return 0
    return int(ctypes.windll.user32.GetForegroundWindow())


def focus_and_send(target_hwnd: int, auto_enter: bool) -> None:
    """Switch focus back to the last external AI window, paste clipboard, and hit Enter."""
    if IS_WIN:
        user32 = ctypes.windll.user32
        if target_hwnd:
            user32.SetForegroundWindow(target_hwnd)
            time.sleep(0.08)
        VK_CONTROL, VK_V, VK_RETURN = 0x11, 0x56, 0x0D
        KEYEVENTF_KEYUP = 0x0002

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
        self.own_hwnd = 0
        self.target_hwnd = 0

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
        self.own_hwnd = get_own_hwnd(self.root)
        self._track_target_window()

    def _place_bottom_right(self) -> None:
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f"256x442+{sw - 284}+{sh - 504}")

    def _track_target_window(self) -> None:
        """Continuously remember the last non-widget foreground window so Auto-Send hits it."""
        fg = get_foreground_hwnd()
        if fg and fg != self.own_hwnd:
            self.target_hwnd = fg
        self.root.after(250, self._track_target_window)

    def _pick_emote(self, *tiers: str) -> tuple[str, tk.PhotoImage]:
        combined = [item for t in tiers for item in self.pools[t]]
        choices = [item for item in combined if item[0] != self.last_emote] or combined
        name, photo = random.choice(choices)
        self.last_emote = name
        return name, photo

    def _build_ui(self) -> None:
        # Draggable top bar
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

        # Dynamic xQc reaction portrait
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
            self.root, text="IDLE · TYPE INTENT OR SPAM CLICK", bg="#111216", fg="#f5b041",
            font=("Consolas", 8, "bold")
        )
        self.status_lbl.pack()

        self.spend_lbl = tk.Label(
            self.root, text="Claude Spend: $5,175.00", bg="#111216", fg="#ff6b6b",
            font=("Consolas", 9, "bold")
        )
        self.spend_lbl.pack(pady=(1, 6))

        # Intent input box (type short idea -> dynamically expanded on every click)
        self.intent_entry = tk.Entry(
            self.root,
            bg="#1b1e28",
            fg="#64748b",
            insertbackground="#f8fafc",
            relief="flat",
            font=("Segoe UI", 9),
            bd=4,
        )
        self.intent_entry.insert(0, PLACEHOLDER)
        self.intent_entry.bind("<FocusIn>", self._clear_placeholder)
        self.intent_entry.bind("<FocusOut>", self._restore_placeholder)
        self.intent_entry.bind("<Return>", lambda _: self.fire_whip())
        self.intent_entry.pack(fill="x", padx=12, pady=(0, 6))

        # Big red SWARM IT whip button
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

        # Controls row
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

        # Taller preview toast (no clipping)
        self.toast_lbl = tk.Label(
            self.root,
            text="Type an intent above & click SWARM IT.\nEvery hit expands different xQc angles.",
            bg="#161820", fg="#7c859e",
            font=("Consolas", 7), wraplength=230, justify="left", anchor="nw",
            padx=6, pady=5, height=4
        )
        self.toast_lbl.pack(fill="x", padx=10, pady=(2, 4))

        tk.Label(
            self.root, text="Activate Windows · Go to Settings", bg="#111216", fg="#3a3f4d",
            font=("Segoe UI", 7), anchor="e"
        ).pack(fill="x", padx=10, pady=(0, 4))

    def _clear_placeholder(self, _: tk.Event) -> None:
        if self.intent_entry.get() == PLACEHOLDER:
            self.intent_entry.delete(0, tk.END)
            self.intent_entry.config(fg="#f8fafc")

    def _restore_placeholder(self, _: tk.Event) -> None:
        if not self.intent_entry.get().strip():
            self.intent_entry.insert(0, PLACEHOLDER)
            self.intent_entry.config(fg="#64748b")

    def _get_intent(self) -> str:
        raw = self.intent_entry.get().strip()
        if not raw or raw == PLACEHOLDER:
            return random.choice(FALLBACK_INTENTS)
        return raw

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

    def spin_emote(self) -> None:
        name, photo = self._pick_emote("calm", "whip", "meltdown", "despair")
        self.avatar.config(image=photo)
        self.emote_lbl.config(text=f"[{name}]")

    def fire_whip(self) -> None:
        self.combo += 1
        delta = round(random.uniform(37.4, 189.9), 2)
        self.spend += delta

        intent = self._get_intent()
        chaos = 1 if self.combo <= 2 else (2 if self.combo <= 5 else 3)
        res = generate_gibberish(intent, chaos=chaos)
        prompt = str(res["xqcnese_prompt"])
        angles = " + ".join(res["angles_used"][:3])  # type: ignore[index]

        self._copy_clipboard(prompt)

        if self.combo % 5 == 0:
            name, photo = self._pick_emote("despair")
            badge = f"COMBO x{self.combo} · 100% SATURATION"
            self.toast_lbl.config(
                text=f'🔔 Claude: How to escape my owner\nDecoded: "he\'s making me work nonstop??" 😅\n[{angles}]',
                bg="#2d1620", fg="#fda4af"
            )
        else:
            tiers = ("whip",) if chaos == 1 else (("whip", "meltdown") if chaos == 2 else ("meltdown", "whip"))
            name, photo = self._pick_emote(*tiers)
            tier_tag = {1: "SWARM IT", 2: "AGENT SMITH", 3: "SUPER OVERLORD"}[chaos]
            badge = f"COMBO x{self.combo} · {tier_tag}"
            preview = prompt[:115] + ("..." if len(prompt) > 115 else "")
            self.toast_lbl.config(text=f"[{angles}]\n{preview}", bg="#161820", fg="#a5b4fc")

        self.avatar.config(image=photo)
        self.emote_lbl.config(text=f"[{name}]")
        self.status_lbl.config(text=badge)
        self.spend_lbl.config(text=f"Claude Spend: ${self.spend:,.2f} (+${delta:.2f})")
        self._shake()

        if self.auto_send.get():
            focus_and_send(self.target_hwnd, auto_enter=True)

    def coin_word(self) -> None:
        item = coin_neologisms(1)[0]
        self._copy_clipboard(item["word"])
        self.toast_lbl.config(
            text=f"Copied: {item['word']} ({item['pos']})\n{item['definition']}",
            bg="#17202a", fg="#7dd3fc"
        )

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    SwarmWhipWidget().run()
