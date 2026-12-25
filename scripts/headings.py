"""Draws the section headings: a small neon skyline made of characters, with the title under it.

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
W, H, CW, CH, ROWS = 960, 92, 6, 8, 6
WALL, LIGHTS = "#8067ab", ("#c9862b", "#c9862b", "#c94fa8", "#2f9fa8")
TITLES = {"ai-security": "AI SECURITY", "research": "RESEARCH", "hacking": "HACKING", "agents": "AGENTS AND MODELS"}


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


def skyline(seed):
    """Cells of the city: {(colour, opacity): [(column, row, character)]}; low at the ends, tall in the middle."""
    rng, cols, out, c = np.random.default_rng(seed), W // CW, {}, 1
    put = lambda col, row, ch, colour, o: out.setdefault((colour, o), []).append((col, row, ch))
    while c < cols - 3:
        w = int(rng.integers(4, 10))
        reach = np.sin(np.pi * min(c + w / 2, cols - 1) / cols) ** 0.8
        h = max(1, int(round(reach * rng.uniform(1.0, ROWS - 0.6))))
        far = rng.random() < 0.35
        for x in range(c, min(c + w, cols - 1)):
            fade = round(min(1.0, 5 * min(x, cols - x) / cols) * 5) / 5
            for y in range(ROWS - h, ROWS):
                if y == ROWS - h:
                    put(x, y, "=", WALL, round(0.9 * fade, 2))
                elif x in (c, c + w - 1):
                    put(x, y, "|", WALL, round((0.5 if far else 0.8) * fade, 2))
                elif rng.random() < (0.16 if far else 0.36):
                    put(x, y, rng.choice(["o", "#", "="]), rng.choice(LIGHTS), round(fade, 2))
                else:
                    put(x, y, ":", WALL, round((0.3 if far else 0.45) * fade, 2))
        if h >= 4 and h < ROWS and rng.random() < 0.6:
            put(c + w // 2, ROWS - h - 1, "|", WALL, 0.8)
        c += w + int(rng.random() < 0.45)
    return out


def heading(title, seed):
    body = ""
    for (colour, o), cs in sorted(skyline(seed).items()):
        for row in sorted({q[1] for q in cs}):
            line = [q for q in cs if q[1] == row]
            body += f'<text fill="{colour}" fill-opacity="{o:g}" y="{row * CH + 9}" x="{" ".join(str(q[0] * CW) for q in line)}">{"".join(q[2] for q in line)}</text>'
    path, tw = outline(title, 19, 6.5)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title.capitalize()}">'
        f"<style>text{{font:10px {MONO}}}</style>{body}"
        f'<path transform="translate({(W - tw) / 2:.1f} 78)" fill="#b0559f" d="{path}"/></svg>\n'
    )


if __name__ == "__main__":
    for i, (key, title) in enumerate(TITLES.items()):
        (ROOT / "assets" / f"head-{key}.svg").write_text(heading(title, 40 + 3 * i), encoding="utf-8")
