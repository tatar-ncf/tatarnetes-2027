"""Tileable doodle pattern for Telegram chat backgrounds.

Line-art doodles (echpochmaks, tiubeteikas, samovars, servers, roosters and
friends) are scattered on a jittered grid. Every doodle near an edge is drawn
again on the opposite side, so the 2560x2560 tile repeats without seams.
"""

import random

import characters as C
import fonts
import gags
from emoji import kalfak_emoji, tulip_emoji
from kit import GREEN_D, tiubeteika, svg_doc

TILE = 2560
CELL = 320


def _letter(ch):
    return (f'<text x="200" y="300" font-family="{fonts.CAPS}" font-weight="900" font-size="300" '
            f'text-anchor="middle">{ch}</text>')


DOODLES = [
    lambda: C.echpochmak("happy"),
    lambda: tiubeteika(200, 280, 330, GREEN_D, tilt=-6),
    lambda: C.samovar("joy"),
    lambda: gags.rack(110, 390, 180, 380, seed=3),
    lambda: C.atach(),
    lambda: C.piala(200, 330, 3.0),
    lambda: C.kuzak(("joy", "happy", "joy")),
    lambda: C.chakchak(200, 330, 2.8),
    lambda: tulip_emoji(),
    lambda: kalfak_emoji(),
    lambda: C.kazan(200, 360, 1.7),
    lambda: C.katyk(200, 380, 3.0),
    lambda: C.zilant_head("joy", "open"),
    lambda: _letter("Ә"),
    lambda: _letter("Ң"),
    lambda: C.shurale("grin", "sneak"),
]


def doodle_layer(color, width=3.2, seed=2027):
    """All doodles as outlines in one colour, wrapped so the tile is seamless."""
    rnd = random.Random(seed)
    items = []
    n = TILE // CELL
    k = 0
    bag = DOODLES
    for gy in range(n):
        for gx in range(n):
            if k % len(DOODLES) == 0:
                bag = DOODLES[:]
                rnd.shuffle(bag)
            fn = bag[k % len(DOODLES)]
            k += 1
            cx = gx * CELL + CELL / 2 + rnd.uniform(-60, 60) + (CELL / 2 if gy % 2 else 0)
            cy = gy * CELL + CELL / 2 + rnd.uniform(-50, 50)
            s = rnd.uniform(0.6, 0.74)
            rot = rnd.uniform(-35, 35)
            body = fn()
            for dx in (-TILE, 0, TILE):
                for dy in (-TILE, 0, TILE):
                    x, y = cx + dx, cy + dy
                    if -300 < x < TILE + 300 and -300 < y < TILE + 300:
                        items.append(f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({s:.2f}) translate(-200,-200)">{body}</g>')
    style = (f'<style>.doodle * {{ fill: none !important; stroke: {color} !important; '
             f'stroke-width: {width / 0.67:.1f}px !important; stroke-linecap: round; stroke-linejoin: round; }}</style>')
    return style + f'<g class="doodle">{"".join(items)}</g>'


VARIANTS = {
    "light": ("#eef3e2", "#6f9a5a", 0.5),
    "dark": ("#13212b", "#e3a81a", 0.35),
}


def pattern_svg(variant):
    bg, ink, op = VARIANTS[variant]
    body = (f'<rect width="{TILE}" height="{TILE}" fill="{bg}"/>'
            f'<g opacity="{op}">{doodle_layer(ink)}</g>')
    return svg_doc(TILE, TILE, body)


def pattern_alpha_svg():
    """Doodles only, black on transparent: Telegram tints this layer itself."""
    return svg_doc(TILE, TILE, doodle_layer("#000000"))
