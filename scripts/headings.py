"""Draws the section headings: small neon cities made of characters. Every building stands for something in its section.

AI security        a padlock, the Turnike gate (one action goes in, one is stopped), a house with a back door, a pipeline
Research           stacked containers, a courthouse for the data protection law, the agents' graph, the paper
Hacking            a terminal, one tower per CTF category with one floor per published writeup, a bug
Agents and models  Reflex as a browser window (54 of 100 lights on: the share of tasks solved), a robot,
                   the three model sizes, and a plain between mountains (ova) with its three-day forecast

    python scripts/headings.py

Writes assets/head-*.svg. Needs numpy and fontTools, plus the font Fira Sans. The SVGs stand still and need nothing.
The colours are middle tones, readable on GitHub's light and dark pages.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONT = Path("/usr/share/fonts/TTF/FiraSans-Regular.ttf")
MONO = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"DejaVu Sans Mono",monospace'
W, H, CW, CH, ROWS = 960, 124, 6, 8, 10
WALL, AMBER, PINK, CYAN = "#8067ab", "#c9862b", "#c94fa8", "#2f9fa8"
TITLES = {"ai-security": "AI SECURITY", "research": "RESEARCH", "hacking": "HACKING", "agents": "AGENTS AND MODELS"}

LOCK = (r"""
   .-----.
  / .---. \
  | |   | |
.===========.
|:::::::::::|
|::::(O)::::|
|:::::#:::::|
|:::::#:::::|
'==========='""", {"(O)": AMBER, "#": AMBER})
GATE = (r"""
.=======================.
|     T U R N I K E     |
|=====.===========.=====|
|:o:o:|           |:o:o:|
|:::::|  > allow  |:::::|
|:o:o:|           |:o:o:|
|:::::|  x block  |:::::|
|:o:o:|           |:o:o:|""", {"T U R N I K E": AMBER, "> allow": CYAN, "x block": PINK, "o": AMBER})
BACKDOOR = (r"""
.===============.
|   BACKDOOR    |
|===============|
|:o:::::::.---. |
|:::::o:::|   | |
|::o::::::|  o| |
|:::::::::|   | |""", {".---.": PINK, "|   |": PINK, "|  o|": PINK, "BACKDOOR": AMBER, "o": AMBER})
PIPELINE = (r"""
.==================.
|  GITHUB ACTIONS  |
|==================|
|  o---o---o---x   |
|      |           |
|      o---o---o   |""", {"GITHUB ACTIONS": CYAN, "x": PINK, "o": CYAN})

CONTAINERS = (r"""
       .=======.
       |  K8S  |
.======|=======|
|######|:::::::|=======.
|======|=======|#######|
|::::::|#######|=======|
|======|=======|:::::::|
|######|:::::::|#######|""", {"K8S": CYAN, "######": AMBER, "#######": CYAN})
COURT = (r"""
          _.^._
      _.-'     '-._
  _.-'   K V K K   '-._
.=======================.
  ||   ||   ||   ||   ||
  ||   ||   ||   ||   ||
  ||   ||   ||   ||   ||
.=======================.""", {"K V K K": AMBER})
GRAPH = (r"""
  o-----o       o
   \   / \     /
    \ /   \   /
     o-----o-o-----o
.=====================.
|      O S I N T      |
|:o::o:::o::o:::o::o::|
|:::o::o:::o::o:::o:::|""", {"O S I N T": PINK, "o": CYAN})
PAPER = (r"""
.------------.
|  I E E E   |
|  ========  |
|            |
|  ~~~~~~~~  |
|  ~~~~~~    |
|  ~~~~~~~~  |
'------------'""", {"I E E E": AMBER, "~": CYAN})

TERMINAL = (r"""
.====================.
| o o o              |
|====================|
| $ ./exploit        |
| + shell            |
| # _                |
|====================|
        |::::|
     .==========.""", {"o o o": PINK, "$ ./exploit": CYAN, "+ shell": AMBER, "# _": CYAN})
WRITEUPS = (("PWN", 7), ("FORENSICS", 6), ("CRYPTO", 4), ("WEB", 4), ("REV", 3), ("MISC", 2), ("OSINT", 1))      # both CTFs together: 27
BUG = (r"""
     \     /
      \___/
  \  /     \  /
   '|   :   |'
 ---|   :   |---
   .|   :   |.
  /  \  :  /  \
      '---'""", {":": PINK})

ROBOT = (r"""
       o
   .---|---.
   | O   O |
   |  ===  |
 .=============.
 |:::o:::::o:::|
 |:::::o:o:::::|
 |:::o:::::o:::|""", {"O": CYAN, "o": AMBER, "===  ": PINK})
OVA = (r"""
      /\                         /\
     /  \         O V A         /  \  /\
/\  /    \                     /    \/  \
  \/      \    ##             /          \
           \   ##            /            \
            \  ##   ##      /
             \ ##   ##   ## /
              \##   ##   ##/""", {"O V A": PINK})


def tower(name, floors, light):
    w = max(len(name) + 2, 7)
    body = ["." + "=" * w + ".", "|" + name.center(w) + "|"]
    lamps = ("o" + ":" * 2) * 6
    body += ["|" + (lamps[i % 3 :] + lamps)[:w] + "|" for i in range(floors)]
    return "\n" + "\n".join(body), {name: light, "o": AMBER}


def reflex():
    """100 windows, 54 lit: Reflex finished 54% of the 300 benchmark tasks."""
    lit = np.zeros(100, bool)
    lit[np.random.default_rng(5).choice(100, 54, replace=False)] = True
    grid = ["|" + "".join("#" if q else ":" for q in lit[25 * i : 25 * i + 25]) + "|" for i in range(4)]
    top = [".=========================.", "| o o o      REFLEX       |", "|=========================|"]
    return "\n" + "\n".join(top + grid), {"o o o": PINK, "REFLEX": CYAN, "#": AMBER}


CITY = {
    "ai-security": [LOCK, GATE, BACKDOOR, PIPELINE],
    "research": [CONTAINERS, COURT, GRAPH, PAPER],
    "hacking": [TERMINAL] + [tower(n, f, c) for (n, f), c in zip(WRITEUPS, (PINK, CYAN, AMBER, PINK, CYAN, AMBER, PINK))] + [BUG],
    "agents": [reflex(), ROBOT, tower("0.8B", 1, CYAN), tower("4B", 3, PINK), tower("9B", 6, AMBER), OVA],
}


def outline(text, size, track):
    """Text as one path starting at 0,0 on the baseline; returns the path and its width."""
    f = TTFont(FONT)
    glyphs, cmap, k, x, d = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm, 0.0, []
    for ch in text:
        pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        glyphs[cmap[ord(ch)]].draw(TransformPen(pen, (k, 0, 0, -k, x, 0)))
        d.append(pen.getCommands())
        x += glyphs[cmap[ord(ch)]].width * k + track
    return "".join(d), x - track


def houses(rng, grid, start, stop, rising):
    """Dim houses that lead up to the landmarks, lower towards the edge of the picture."""
    c = start
    while c < stop - 3:
        w = min(int(rng.integers(5, 9)), stop - c)
        near = (c - start) / max(stop - start, 1) if rising else (stop - c) / max(stop - start, 1)
        h = 1 + int(round(3.4 * near * rng.uniform(0.5, 1.0)))
        o = round(0.25 + 0.45 * near, 2)
        for x in range(c, c + w):
            for y in range(ROWS - h, ROWS):
                edge = x in (c, c + w - 1)
                lamp = not edge and y > ROWS - h and rng.random() < 0.22
                grid[y][x] = ("=" if y == ROWS - h else "|" if edge else "o" if lamp else ":", AMBER if lamp else WALL, o)
        c += w + int(rng.random() < 0.4)


def city(key, seed):
    """A grid of (character, colour, opacity): the landmarks side by side in the middle, houses at both ends."""
    rng, cols = np.random.default_rng(seed), W // CW
    grid = [[None] * cols for _ in range(ROWS)]
    art = [(t.strip("\n").split("\n"), marks) for t, marks in CITY[key]]
    wide = [max(map(len, rows)) for rows, _ in art]
    gap = 1 if len(art) > 6 else 3
    x = first = (cols - sum(wide) - gap * (len(art) - 1)) // 2
    assert first > 6, (key, first)
    for (rows, marks), w in zip(art, wide):
        for r, row in enumerate(rows):
            paint = [None] * len(row)
            for word in sorted(marks, key=len, reverse=True):
                at = row.find(word)
                while at >= 0:
                    if all(q is None for q in paint[at : at + len(word)]):
                        paint[at : at + len(word)] = [marks[word]] * len(word)
                    at = row.find(word, at + 1)
            for i, ch in enumerate(row):
                if ch != " ":
                    grid[ROWS - len(rows) + r][x + i] = (ch, paint[i] or WALL, 1 if paint[i] else 0.5 if ch == ":" else 0.95)
        x += w + gap
    if key == "agents":                                                       # the three days of the forecast: worst, middling, cleanest
        left = x - gap - wide[-1]
        for r in range(ROWS):
            for off, colour in ((15, PINK), (20, AMBER), (25, CYAN)):
                for c in (left + off, left + off + 1):
                    if grid[r][c] and grid[r][c][0] == "#":
                        grid[r][c] = ("#", colour, 1)
    houses(rng, grid, 1, first - 1, True)
    houses(rng, grid, x - gap + 1, cols - 1, False)
    return grid


def heading(key, title, seed):
    cells = {}
    for y, row in enumerate(city(key, seed)):
        for x, q in enumerate(row):
            if q:
                cells.setdefault((q[1], q[2], y), []).append((x, q[0]))
    body = "".join(
        f'<text fill="{colour}" fill-opacity="{o:g}" y="{y * CH + 9}" x="{" ".join(str(x * CW) for x, _ in cs)}">{esc("".join(ch for _, ch in cs))}</text>'
        for (colour, o, y), cs in sorted(cells.items())
    )
    path, tw = outline(title, 19, 6.5)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title.capitalize()}">'
        f"<style>text{{font:10px {MONO}}}</style>{body}"
        f'<path transform="translate({(W - tw) / 2:.1f} 110)" fill="#b0559f" d="{path}"/></svg>\n'
    )


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


if __name__ == "__main__":
    for i, (key, title) in enumerate(TITLES.items()):
        (ROOT / "assets" / f"head-{key}.svg").write_text(heading(key, title, 40 + 3 * i), encoding="utf-8")
