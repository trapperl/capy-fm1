#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Draw docs/controls.svg: the FM-1's panel, with a line from every control to what it does in Capy.
Where the controls are: after the panel in Felucca's web/emu/index.html (Leo Kuroshita, GPL-3.0). The picture on the
screen is docs/screen-chord.png. Run it after changing what a control does:  python3 tools/make_controls.py"""
import base64
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
W, H, PX, PY = 1440, 900, 220, 180                    # the picture; where the panel (1000 x 624) sits in it
YUZU, WATER, LEAF, CORAL, INK, SOFT = "#ffaa1e", "#6db8ff", "#7fe08a", "#ff9b85", "#f4f1e6", "#b9ccb4"
out = []


def add(s):
    out.append(s)


def text(x, y, s, size=18, fill=INK, anchor="middle", weight=400):
    add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{escape(s)}</text>')


def rect(x, y, w, h, r, fill, extra=""):
    add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}" {extra}/>')


def line(points, colour):
    """from a control (a dot) through the points to its words"""
    p = " ".join(f"{x:g},{y:g}" for x, y in points)
    add(f'<polyline points="{p}" fill="none" stroke="#0b2411" stroke-width="6" stroke-linejoin="round"/>')
    add(f'<polyline points="{p}" fill="none" stroke="{colour}" stroke-width="2.5" stroke-linejoin="round"/>')
    add(f'<circle cx="{points[0][0]:g}" cy="{points[0][1]:g}" r="5" fill="{colour}" stroke="#0b2411" stroke-width="1.5"/>')


def words(x, y, name, what, colour, anchor="middle"):
    """the control's name, and under it one or two lines"""
    text(x, y, name, 18, colour, anchor, 700)
    for i, s in enumerate(what):
        text(x, y + 21 + 20 * i, s, 16, INK, anchor)


def X(x): return PX + x
def Y(y): return PY + y


# ---- the panel
rect(0, 0, W, H, 0, "#12351b")
rect(X(4), Y(10), 992, 616, 40, "#08190c")
rect(X(4), Y(4), 992, 616, 40, "#5d6066")
for x, y, w, h in ((50, 250, 220, 50), (568, 160, 400, 140)):
    rect(X(x), Y(y), w, h, 14, "#2b2d31")
rect(X(292), Y(44), 256, 256, 18, "#0b0b0c")
png = base64.b64encode((ROOT / "docs/screen-chord.png").read_bytes()).decode()
add(f'<image x="{X(300)}" y="{Y(52)}" width="240" height="240" href="data:image/png;base64,{png}"/>')
KNOB = {"MASTER": (105, 100), "SELECT": (215, 100), "PRESETS": (105, 205), "ALGORITHM": (215, 205),
        "KNOB 1": (610, 100), "KNOB 2": (714, 100), "KNOB 3": (818, 100), "KNOB 4": (922, 100)}
for name, (x, y) in KNOB.items():
    add(f'<circle cx="{X(x)}" cy="{Y(y) + 3}" r="29" fill="#2b2d31"/><circle cx="{X(x)}" cy="{Y(y)}" r="24" fill="#8a8d93"/>'
        f'<circle cx="{X(x)}" cy="{Y(y)}" r="18" fill="#a3a6ab"/>')
    text(X(x), Y(y) - 35, name, 13, INK, weight=600)
ROWS = (("FX", "SEL", "ENV", "LFO", "EDIT", "GLO"), ("HOME", "SAVE", "ARP", "SEQ", "PLAY", "REC"))
BTN = {}
for r, row in enumerate(ROWS):
    for i, name in enumerate(row):
        BTN[name] = (582 + 63 * i + 27, 174 + 62 * r + 24)
        rect(X(582 + 63 * i), Y(174 + 62 * r), 54, 48, 8, "#44474d", 'stroke="#6d7077"')
        text(X(582 + 63 * i + 27), Y(174 + 62 * r + (33 if r == 0 else 24)), name, 13, INK, weight=600)
for x, name in ((60, "OCT-"), (170, "OCT+")):
    rect(X(x), Y(258), 90, 34, 8, "#44474d", 'stroke="#6d7077"')
    text(X(x + 45), Y(280), name, 13, INK, weight=600)
# the keys: two rows of pills, F to G; C, E and G are held, as on the screen
rect(X(36), Y(332), 928, 256, 18, "#2b2d31")
PITCH = (928 - 24) / 16


def key(cx, cy, letter, held=False, lead=False):
    w, h = PITCH * .78, 98
    rect(X(cx - w / 2), Y(cy - h / 2), w, h, w / 2, "#17181b", f'stroke="{YUZU if lead else "#50535a"}" stroke-width="{3 if lead else 1.5}"')
    rect(X(cx - 3), Y(cy - 30), 6, 42, 3, "#ffffff" if held else "#70747c")
    if letter:
        text(X(cx), Y(cy + 34), letter, 16, INK, weight=600)


for a in (0, 1, 2, 4, 5, 7, 8, 9, 11, 12, 14):
    key(48 + (a + 1) * PITCH, 405, "")
for i in range(16):
    key(48 + (i + .5) * PITCH, 515, "FGABCDE"[i % 7], i in (4, 6, 8), i < 7)

# ---- the lines and the words
k, b = (lambda n: (X(KNOB[n][0]), Y(KNOB[n][1]))), (lambda n: (X(BTN[n][0]), Y(BTN[n][1])))
for n, what in (("MASTER", ["Volume"]), ("PRESETS", ["Picks the", "instrument"])):
    x, y = k(n)
    line([(x, y), (PX - 24, y)], YUZU)
    words(PX - 36, y - 2, n, what, YUZU, "end")
line([(X(72), Y(275)), (PX - 24, Y(290))], CORAL)
words(PX - 36, Y(290), "OCT- and OCT+", ["Lower or", "higher notes"], CORAL, "end")
x, y = k("SELECT")
line([(x, y), (X(168), Y(60)), (X(168), Y(0)), (X(140), PY - 38)], YUZU)
words(X(132), PY - 88, "SELECT", ["Picks the band,", "or the game"], YUZU)
x, y = k("ALGORITHM")
line([(x, y), (X(274), y - 16), (X(274), PY - 38)], YUZU)
words(X(278), PY - 68, "ALGORITHM", ["Speed"], YUZU)
line([(X(420), Y(47)), (X(420), PY - 38)], LEAF)
words(X(420), PY - 88, "The screen", ["Names every note", "and chord"], LEAF)
line([(X(525), Y(44)), (X(525), PY - 14)], YUZU)        # the most important one
text(X(525), PY - 22, "YUZU", 16, YUZU, weight=700)
for n, name in (("KNOB 1", "ECHO"), ("KNOB 2", "LENGTH"), ("KNOB 3", "WOBBLE"), ("KNOB 4", "TONE")):   # close above the panel
    x, y = k(n)
    line([(x, y - 58), (x, PY - 14)], YUZU)
    text(x, PY - 22, name, 16, YUZU, weight=700)
TOP = {"FX": (560, 556, ["Echo", "on or off"]), "SEL": (662, 676, ["Opens", "the games"]), "ENV": (757, 796, ["Length", "on or off"]),
       "LFO": (775, 916, ["Wobble", "on or off"]), "EDIT": (870, 1040, ["Undo a layer,", "hold to erase"]),
       "GLO": (970, 1160, ["Note letters,", "or the wave"])}
for n, (lane, tx, what) in TOP.items():                # up between the knobs, then apart
    x, y = b(n)
    line([(x, y - 20), (x, Y(166)), (X(lane), Y(140)), (X(lane), PY - 38), (X(tx), PY - 78)], WATER)
    words(X(tx), PY - 128, n, what, WATER)
RIGHT = {"REC": (260, 236, ["Record. Again:", "it goes round"]), "PLAY": (294, 316, ["Starts and stops", "the recording"]),
         "SEQ": (302, 396, ["The click, then", "four bands"]), "ARP": (310, 476, ["Held keys play", "one by one"]),
         "SAVE": (318, 556, ["A treat for", "the capybara"]), "HOME": (326, 636, ["Back to", "the pond"])}
for n, (lane, ty, what) in RIGHT.items():              # down, along under the buttons, then apart
    x, y = b(n)
    pts = [(x, y + (20 if n != "REC" else 14)), (X(976 - (lane - 260) / 6), Y(lane)), (PX + 1024, Y(ty) - 6)]
    if n != "REC":
        pts.insert(1, (x, Y(lane)))
    line(pts, CORAL if n in ("REC", "PLAY") else WATER)
    words(PX + 1036, Y(ty), n, what, CORAL if n in ("REC", "PLAY") else WATER, "start")
left, right, y = X(50), X(48 + 7 * PITCH - 3), Y(574)
add(f'<polyline points="{left},{y} {left},{y + 8} {right:g},{y + 8} {right:g},{y}" fill="none" stroke="{YUZU}" stroke-width="2.5"/>')
line([((left + right) / 2, y + 8), ((left + right) / 2, H - 62)], YUZU)
words((left + right) / 2, H - 42, "The seven low keys", ["With a band on, they pick its chord"], YUZU)
line([(X(48 + 11.5 * PITCH), Y(566)), (X(48 + 11.5 * PITCH), H - 62)], LEAF)
words(X(48 + 11.5 * PITCH), H - 42, "The keys", ["Play! Up to twelve notes at once"], LEAF)

(ROOT / "docs/controls.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="ui-rounded, \'Segoe UI\', system-ui, Helvetica, Arial, sans-serif">\n'
    "<!-- SPDX-License-Identifier: GPL-3.0-only. Made by tools/make_controls.py -->\n"
    "<title>The FM-1's controls and what they do in Capy</title>\n" + "\n".join(out) + "\n</svg>\n")
