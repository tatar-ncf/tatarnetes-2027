"""Gag compositions: one drawn joke per day.

Every gag draws into a 1600x1000 stage (ground line y=950) and returns SVG.
The day's TSV row names the gag and the setting: scene = "gag_key|setting".
Characters come from characters.py (400 box, ground point (200, 390)).
"""

import math
import random
from xml.sax.saxutils import escape

import characters as C
import fonts
from kit import (GREEN, GREEN_D, GREEN_M, GOLD, GOLD_D, GOLD_L, RED, RED_D, MILK, INK, SKIN,
                 WOOD, WOOD_D, WOOD_L, ICE, SNOW, SILVER, PEA, st, line, limb, tulip, tamga,
                 puff, star4, steam, tiubeteika, sparkles, snowflake)

SW, SH, GY = 1600, 1000, 950


# ---------------------------------------------------------------------------
# staging helpers
# ---------------------------------------------------------------------------

def A(svg, cx, gy, s=1.0, rot=0, flip=False):
    """Place a 400-box drawing with its ground point at (cx, gy); rotate about its middle."""
    inner = f'<g transform="translate(400,0) scale(-1,1)">{svg}</g>' if flip else svg
    t = f"translate({cx - 200*s:.1f},{gy - 390*s:.1f}) scale({s:.3f})"
    if rot:
        t = f"rotate({rot} {cx:.1f} {gy - 195*s:.1f}) " + t
    return f'<g transform="{t}">{inner}</g>'


def speed(x, y, ang, length=160, n=4, gap=26, color=INK, w=7):
    """Motion lines trailing behind (x, y) in direction ang (degrees, pointing backwards)."""
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    nx, ny = -dy, dx
    o = []
    for k in range(n):
        off = (k - (n - 1) / 2) * gap
        sx_, sy_ = x + nx * off, y + ny * off
        L = length * (0.6 + 0.4 * ((k * 7) % 3) / 2)
        o.append(line(f"M{sx_:.1f},{sy_:.1f} l{dx*L:.1f},{dy*L:.1f}", w, color))
    return "".join(o)


def burst(x, y, r, fill=GOLD_L, n=14, label="", size=None, rot=0, label_fill=RED):
    pts = []
    for k in range(n * 2):
        rr = r if k % 2 == 0 else r * 0.62
        a = math.pi * k / n + math.radians(rot)
        pts.append(f"{x + math.cos(a)*rr:.1f},{y + math.sin(a)*rr:.1f}")
    o = f'<polygon points="{" ".join(pts)}" {st(fill, 7)}/>'
    if label:
        size = size or r * 0.42
        o += (f'<text x="{x}" y="{y + size*0.35}" font-family="{fonts.MONO}" font-weight="bold" font-size="{size:.0f}" '
              f'text-anchor="middle" fill="{label_fill}">{escape(label)}</text>')
    return o


def bubble(x, y, text, tail, size=46, fill="#ffffff", color=INK, shout=False, font=None):
    """Speech bubble centred at (x, y), tail pointing to tail=(tx, ty)."""
    font = font or fonts.BUBBLE
    lines = text.split("\n")
    w = max(len(s) for s in lines) * size * 0.6 + size * 1.1
    h = len(lines) * size * 1.15 + size * 0.7
    tx, ty = tail
    o = []
    if shout:
        pts = []
        n = 18
        for k in range(n * 2):
            a = math.pi * k / n
            rx, ry = (w * 0.62, h * 0.75) if k % 2 == 0 else (w * 0.52, h * 0.6)
            pts.append(f"{x + math.cos(a)*rx:.1f},{y + math.sin(a)*ry:.1f}")
        o.append(f'<path d="M{x-w*0.12},{y} L{tx},{ty} L{x+w*0.12},{y}Z" {st(fill, 7)}/>')
        o.append(f'<polygon points="{" ".join(pts)}" {st(fill, 7)}/>')
    else:
        o.append(f'<path d="M{x-w*0.14},{y+h*0.2} L{tx},{ty} L{x+w*0.06},{y+h*0.2}Z" {st(fill, 7)}/>')
        o.append(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{h*0.45}" {st(fill, 7)}/>')
        o.append(f'<path d="M{x-w*0.12},{y+h*0.2} L{x+w*0.04},{y+h*0.2}" stroke="{fill}" stroke-width="12"/>')
    for i, s in enumerate(lines):
        yy = y - (len(lines) - 1) * size * 0.575 + i * size * 1.15 + size * 0.36
        o.append(f'<text x="{x}" y="{yy:.1f}" font-family="{font}" font-weight="900" font-size="{size}" '
                 f'text-anchor="middle" fill="{color}">{escape(s)}</text>')
    return "".join(o)


def label(x, y, text, size=40, fill="#ffffff", rot=0, family=None, stroke=INK):
    family = family or fonts.CAPS
    t = f' transform="rotate({rot} {x} {y})"' if rot else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-weight="900" font-size="{size}" text-anchor="middle" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{size*0.2:.1f}" stroke-linejoin="round" paint-order="stroke fill"{t}>{escape(text)}</text>')


def drops(x, y, n=3, s=1.0, color="#7fd3ff"):
    o = []
    for k in range(n):
        dx = (k - (n - 1) / 2) * 30 * s
        o.append(f'<path d="M{x+dx},{y-abs(dx)*0.3} q-10,-18 0,-30 q10,12 0,30Z" fill="{color}" stroke="{INK}" stroke-width="3"/>')
    return "".join(o)


def gift(x, y, s=1.0, col=RED, rot=0):
    b = (f'<rect x="-30" y="-50" width="60" height="50" rx="4" {st(col, 5)}/>'
         f'<rect x="-36" y="-62" width="72" height="16" rx="4" {st(col, 5)}/>'
         f'<rect x="-7" y="-62" width="14" height="62" fill="{GOLD}"/>'
         f'<path d="M0,-62 q-24,-26 -28,-6 q8,10 28,6 q24,-26 28,-6 q-8,10 -28,6" {st(GOLD, 4)}/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def scroll(x, y, s=1.0, txt="сер", rot=0):
    b = (f'<rect x="-40" y="-24" width="80" height="48" rx="6" {st(MILK, 4)}/>'
         f'<rect x="-48" y="-28" width="14" height="56" rx="7" {st(WOOD_L, 4)}/><rect x="34" y="-28" width="14" height="56" rx="7" {st(WOOD_L, 4)}/>'
         f'<text x="0" y="9" font-family="{fonts.BUBBLE}" font-weight="900" font-size="24" text-anchor="middle" fill="{RED_D}">{escape(txt)}</text>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def phone(x, y, s=1.0, rot=0, txt="Әни"):
    b = (f'<rect x="-30" y="-56" width="60" height="112" rx="12" {st("#2b2f36", 5)}/>'
         f'<rect x="-22" y="-44" width="44" height="80" rx="4" fill="#7fd3ff"/>'
         f'<text x="0" y="4" font-family="{fonts.BUBBLE}" font-weight="900" font-size="20" text-anchor="middle" fill="{INK}">{escape(txt)}</text>'
         + line("M-44,-40 q-10,10 0,20 M44,-40 q10,10 0,20 M-56,-48 q-14,18 0,36 M56,-48 q14,18 0,36", 4, RED))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def rack(x, gy, w, h, faces=None, seed=0, shake=0):
    """Server rack; faces='laugh' draws LED smileys."""
    rnd = random.Random(seed)
    o = [f'<rect x="{x}" y="{gy-h}" width="{w}" height="{h}" rx="12" {st("#2b3440")}/>']
    n = int((h - 30) / 52)
    for k in range(n):
        y = gy - h + 18 + k * 52
        o.append(f'<rect x="{x+14}" y="{y}" width="{w-28}" height="40" rx="6" fill="#3b4655" stroke="#151a20" stroke-width="3"/>')
        if faces == "laugh":
            for j in range(3):
                cx = x + 40 + j * (w - 80) / 2
                cy = y + 20
                col = rnd.choice(["#4cff8a", GOLD_L, "#ff7eb6"])
                o.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="{col}"/>'
                         + line(f"M{cx-8},{cy-3} q4,-5 8,0 M{cx},{cy-3} q4,-5 8,0", 2.5, INK)
                         + f'<path d="M{cx-7},{cy+3} q7,9 14,0Z" fill="{INK}"/>')
        else:
            for j in range(4):
                c = rnd.choice(["#4cff8a", "#4cff8a", GOLD_L, "#ff5a5a"])
                o.append(f'<circle cx="{x+30+j*18}" cy="{y+20}" r="5" fill="{c}"/>')
    g = "".join(o)
    if shake:
        g = f'<g transform="rotate({shake} {x+w/2} {gy})">{g}</g>' + line(f"M{x-30},{gy-h*0.7} q-20,30 0,60 M{x+w+30},{gy-h*0.7} q20,30 0,60 M{x-50},{gy-h*0.5} q-20,30 0,60 M{x+w+50},{gy-h*0.5} q20,30 0,60", 7)
    return g


def honey(d):
    return (f'<path d="{d}" fill="#f2b632" stroke="{INK}" stroke-width="7" stroke-linejoin="round" opacity="0.92"/>')


def sun_rays(x, y, r, n=16, col="#ffd36b"):
    o = []
    for k in range(n):
        a1 = math.pi * 2 * k / n
        a2 = a1 + math.pi / n
        o.append(f'<path d="M{x},{y} L{x+math.cos(a1)*r*3:.0f},{y+math.sin(a1)*r*3:.0f} L{x+math.cos(a2)*r*3:.0f},{y+math.sin(a2)*r*3:.0f}Z" fill="{col}" opacity="0.35"/>')
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" {st("#ffcf3a", 7)}/>')
    return "".join(o)


def kolga(x, gy, top):
    o = [line(f"M{x},{gy} L{x},{top}", 34, INK), line(f"M{x},{gy} L{x},{top}", 22, "#e0c08f")]
    for y in range(int(top) + 40, int(gy), 70):
        o.append(f'<ellipse cx="{x+5}" cy="{y}" rx="5" ry="14" fill="#fff" opacity="0.85"/>')
    o.append(f'<rect x="{x-40}" y="{top-10}" width="80" height="18" rx="6" {st(WOOD, 5)}/>')
    return "".join(o)


def soap_bubbles(x, y, n, seed=1, spread=120):
    rnd = random.Random(seed)
    o = []
    for _ in range(n):
        bx, by, r = x + rnd.uniform(-spread, spread), y + rnd.uniform(-spread, spread), rnd.uniform(8, 22)
        o.append(f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{r:.0f}" fill="#e6f7ff" fill-opacity="0.5" stroke="#5aa7d6" stroke-width="3"/>'
                 f'<circle cx="{bx-r*0.35:.0f}" cy="{by-r*0.35:.0f}" r="{r*0.22:.0f}" fill="#fff"/>')
    return "".join(o)


def clock(x, y, r, hand_a=40):
    o = [f'<circle cx="{x}" cy="{y}" r="{r}" {st(MILK, 8)}/>', f'<circle cx="{x}" cy="{y}" r="{r*0.86}" fill="none" stroke="{GOLD}" stroke-width="5"/>']
    for k in range(12):
        a = math.pi * 2 * k / 12
        o.append(line(f"M{x+math.cos(a)*r*0.72:.0f},{y+math.sin(a)*r*0.72:.0f} L{x+math.cos(a)*r*0.82:.0f},{y+math.sin(a)*r*0.82:.0f}", 5))
    for a, L, w in ((hand_a, 0.6, 9), (hand_a * 7, 0.42, 12)):
        rr = math.radians(a - 90)
        o.append(line(f"M{x},{y} L{x+math.cos(rr)*r*L:.0f},{y+math.sin(rr)*r*L:.0f}", w))
    # spin arcs: time flies
    o.append(line(f"M{x+r*1.15},{y-r*0.5} A{r*1.25},{r*1.25} 0 0,1 {x+r*0.6},{y+r*1.1}", 7))
    o.append(line(f"M{x-r*1.15},{y+r*0.5} A{r*1.25},{r*1.25} 0 0,1 {x-r*0.6},{y-r*1.1}", 7))
    return "".join(o)


def podium(x, gy, w, heights=(180, 120, 80)):
    o = []
    order = [(0, heights[1], "2"), (1, heights[0], "1"), (2, heights[2], "3")]
    for i, h, n in order:
        px = x + i * w
        o.append(f'<rect x="{px}" y="{gy-h}" width="{w}" height="{h}" {st([GOLD, GOLD_L, "#e8c9a0"][int(n)-1] if False else MILK)}/>')
        o.append(f'<text x="{px+w/2}" y="{gy-h/2+30}" font-family="{fonts.HEAD}" font-weight="bold" font-size="80" text-anchor="middle" fill="{GREEN_D}">{n}</text>')
        o.append(tulip(px + w / 2, gy - h + 26, 1.4, RED, GOLD_D))
    return "".join(o)


def medal(x, y, s=1.0):
    return (line(f"M{x-20*s},{y-60*s} L{x},{y} L{x+20*s},{y-60*s}", 10 * s, RED)
            + f'<circle cx="{x}" cy="{y+16*s}" r="{24*s}" {st(GOLD, 5*s)}/>' + star4(x, y + 16 * s, 14 * s, GOLD_L))


def bed(x, gy, w):
    return (f'<rect x="{x}" y="{gy-110}" width="{w}" height="80" rx="10" {st(WOOD)}/>'
            f'<rect x="{x}" y="{gy-260}" width="40" height="260" rx="8" {st(WOOD_D)}/>'
            f'<rect x="{x+w-30}" y="{gy-170}" width="30" height="170" rx="8" {st(WOOD_D)}/>'
            f'<rect x="{x+44}" y="{gy-150}" width="110" height="60" rx="24" {st(MILK, 6)}/>')


def blanket(x, gy, w):
    o = [f'<path d="M{x+120},{gy-110} Q{x+w*0.5},{gy-230} {x+w-30},{gy-120} L{x+w-20},{gy-60} L{x+110},{gy-60}Z" {st(RED_D)}/>']
    for k in range(4):
        o.append(tulip(x + 200 + k * (w - 260) / 3, gy - 110, 1.6, GOLD_L, GOLD))
    return "".join(o)


def banya_hut(x, gy, w):
    h = w * 0.7
    o = [f'<rect x="{x}" y="{gy-h}" width="{w}" height="{h}" {st("#8a5a2b")}/>']
    for k in range(int(h / 30)):
        o.append(line(f"M{x+4},{gy-h+18+k*30} L{x+w-4},{gy-h+18+k*30}", 4, "#6a4220"))
    o.append(f'<path d="M{x-24},{gy-h+4} L{x+w/2},{gy-h-w*0.35} L{x+w+24},{gy-h+4}Z" {st("#5a3a20")}/>')
    o.append(f'<path d="M{x-28},{gy-h+6} Q{x+w/2},{gy-h-w*0.45} {x+w+28},{gy-h+6} L{x+w+14},{gy-h-8} L{x+w/2},{gy-h-w*0.37} L{x-14},{gy-h-8}Z" fill="#fff"/>')
    o.append(f'<rect x="{x+w*0.55}" y="{gy-h*0.7}" width="{w*0.3}" height="{h*0.7}" {st("#2a1a10")}/>')
    o.append(f'<rect x="{x+w*0.7}" y="{gy-h-w*0.28}" width="{w*0.1}" height="{w*0.2}" {st("#7a3a2a", 5)}/>')
    o.append(puff(x + w * 0.75, gy - h - w * 0.4, 50, "#ffffff", 0.9) + puff(x + w * 0.9, gy - h - w * 0.6, 40, "#ffffff", 0.8))
    return "".join(o)


def tower(x, gy, s=1.0, lean=6):
    """Söyembikä tower, foreground version (tiered, red brick, green spire)."""
    tiers = [(170, 150), (140, 120), (112, 110), (86, 96), (64, 90), (46, 80)]
    y = gy
    parts = []
    for i, (w, h) in enumerate(tiers):
        w *= s
        h *= s
        parts.append(f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" {st("#c8553d", 7)}/>')
        parts.append(f'<rect x="{x-w*0.15}" y="{y-h*0.75}" width="{w*0.3}" height="{h*0.45}" rx="{w*0.15}" {st("#f3e7cf", 5)}/>')
        parts.append(f'<rect x="{x-w/2-8}" y="{y-h-10}" width="{w+16}" height="16" rx="4" {st(MILK, 5)}/>')
        y -= h
    parts.append(f'<path d="M{x-30*s},{y} L{x},{y-200*s} L{x+30*s},{y}Z" {st(GREEN, 7)}/>')
    parts.append(f'<circle cx="{x}" cy="{y-210*s}" r="{14*s}" {st(GOLD, 5)}/>')
    return f'<g transform="rotate({lean} {x} {gy})">{"".join(parts)}</g>'


def net(x1, y1, x2, y2, r=60):
    return (line(f"M{x1},{y1} L{x2},{y2}", 14, INK) + line(f"M{x1},{y1} L{x2},{y2}", 8, WOOD_L)
            + f'<ellipse cx="{x2}" cy="{y2-r*0.6}" rx="{r}" ry="{r*0.7}" fill="#ffffff" fill-opacity="0.35" stroke="{INK}" stroke-width="6"/>'
            + line(f"M{x2-r*0.6},{y2-r} L{x2+r*0.4},{y2-r*0.1} M{x2-r*0.2},{y2-r*1.2} L{x2+r*0.8},{y2-r*0.4} M{x2+r*0.5},{y2-r*1.1} L{x2-r*0.7},{y2-r*0.2}", 3, INK))


def magnifier(x, y, s=1.0, rot=0):
    b = (line("M30,30 L90,90", 20, INK) + line("M30,30 L90,90", 12, WOOD_D)
         + f'<circle cx="0" cy="0" r="46" fill="#d9f2ff" fill-opacity="0.6" stroke="{INK}" stroke-width="9"/>'
         + f'<circle cx="0" cy="0" r="38" fill="none" stroke="{GOLD}" stroke-width="5"/>'
         + f'<path d="M-24,-16 q10,-14 26,-14" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def log_scroll(x, y, s=1.0, rot=0):
    """A wooden log whose cut end is a paper roll with log lines: logs, both kinds."""
    b = (f'<rect x="-70" y="-26" width="140" height="52" rx="10" {st(WOOD)}/>'
         + line("M-56,-10 L50,-10 M-60,10 L40,10", 4, WOOD_D)
         + f'<ellipse cx="70" cy="0" rx="18" ry="26" {st(MILK, 5)}/>'
         + line("M62,-12 l14,0 M60,-2 l18,0 M62,8 l12,0", 3, "#6b5a48"))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def axe(x, y, s=1.0, rot=0):
    b = (line("M0,0 L0,-120", 14, INK) + line("M0,0 L0,-120", 8, WOOD_L)
         + f'<path d="M-4,-120 L-50,-136 Q-60,-104 -50,-80 L-4,-96Z" {st(SILVER, 5)}/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def hammock(x1, x2, y, sag=120):
    return (f'<path d="M{x1},{y} Q{(x1+x2)/2},{y+sag*2} {x2},{y} L{x2-30},{y+20} Q{(x1+x2)/2},{y+sag*1.6} {x1+30},{y+20}Z" {st("#e8c86a")}/>'
            + line(f"M{x1+40},{y+40} Q{(x1+x2)/2},{y+sag*1.7} {x2-40},{y+40}", 4, RED))


def zzz(x, y, s=1.0):
    return "".join(label(x + k * 40 * s, y - k * 50 * s, "z", 50 * s * (1 + k * 0.3), "#ffffff") for k in range(3))


def scorecard(x, y, txt, col=MILK):
    return (line(f"M{x},{y} L{x},{y-70}", 8, WOOD_D)
            + f'<rect x="{x-46}" y="{y-150}" width="92" height="84" rx="8" {st(col, 6)}/>'
            + f'<text x="{x}" y="{y-86}" font-family="{fonts.HEAD}" font-weight="bold" font-size="64" text-anchor="middle" fill="{INK}">{escape(txt)}</text>')


def flying_sheet(x, y, s=1.0, rot=-12):
    b = (f'<path d="M-60,-40 Q-140,-120 -170,-60 Q-120,-60 -110,-20 Z" {st("#ffffff", 5)}/>'
         f'<path d="M60,-40 Q140,-120 170,-60 Q120,-60 110,-20 Z" {st("#ffffff", 5)}/>'
         f'<rect x="-70" y="-80" width="140" height="170" rx="6" {st(MILK, 6)}/>'
         f'<rect x="-60" y="-70" width="120" height="30" rx="4" fill="{GREEN_D}"/>'
         f'<text x="0" y="-48" font-family="{fonts.HEAD}" font-weight="bold" font-size="22" text-anchor="middle" fill="{GOLD_L}">ГЫЙНВАР</text>'
         f'<text x="0" y="50" font-family="{fonts.HEAD}" font-weight="bold" font-size="90" text-anchor="middle" fill="{RED}">31</text>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def feathers(x, y, n=8, seed=3):
    rnd = random.Random(seed)
    o = []
    for _ in range(n):
        fx, fy, a = x + rnd.uniform(-140, 140), y + rnd.uniform(-120, 80), rnd.uniform(0, 360)
        c = rnd.choice(["#e0662a", GREEN, GOLD, RED_D])
        o.append(f'<path d="M0,-26 Q16,0 0,26 Q-16,0 0,-26Z" transform="translate({fx:.0f},{fy:.0f}) rotate({a:.0f})" {st(c, 3)}/>')
    return "".join(o)


def peas_flying(x, y, n=6, seed=2):
    rnd = random.Random(seed)
    o = []
    for _ in range(n):
        a = rnd.uniform(-160, -20)
        r = rnd.uniform(120, 260)
        px, py = x + math.cos(math.radians(a)) * r, y + math.sin(math.radians(a)) * r
        o.append(speed(px, py, a + 180, 60, 2, 14, INK, 4))
        o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="22" {st(PEA, 5)}/>')
        o.append(f'<circle cx="{px-6:.0f}" cy="{py-4:.0f}" r="3" fill="{INK}"/><circle cx="{px+6:.0f}" cy="{py-4:.0f}" r="3" fill="{INK}"/>'
                 f'<ellipse cx="{px:.0f}" cy="{py+7:.0f}" rx="4" ry="5" fill="#7a1d1d"/>')
    return "".join(o)


def buttons_flying(x, y, n=8, seed=4, spread=260):
    rnd = random.Random(seed)
    o = []
    for _ in range(n):
        bx, by, r = x + rnd.uniform(-spread, spread), y + rnd.uniform(-spread * 0.7, spread * 0.3), rnd.uniform(10, 18)
        o.append(f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{r:.0f}" {st(GOLD, 4)}/><circle cx="{bx:.0f}" cy="{by:.0f}" r="{r*0.4:.0f}" fill="{GOLD_D}"/>')
        o.append(line(f"M{bx+r*1.4:.0f},{by+r*0.4:.0f} l{r*1.5:.0f},{r*0.5:.0f}", 4))
    return "".join(o)


def tears(x, y, side=1, s=1.0):
    return (f'<path d="M{x},{y} Q{x+side*120*s},{y-80*s} {x+side*220*s},{y+120*s}" fill="none" stroke="#7fd3ff" stroke-width="{22*s}" stroke-linecap="round"/>'
            f'<path d="M{x},{y} Q{x+side*120*s},{y-80*s} {x+side*220*s},{y+120*s}" fill="none" stroke="#ffffff" stroke-width="{6*s}" stroke-linecap="round" opacity="0.7"/>')


# ---------------------------------------------------------------------------
# the gags
# ---------------------------------------------------------------------------

def g_newyear_sled(v):
    o = [speed(470, 640, 165, 300, 5, 30, "#ffffff", 9)]
    o.append(line("M720,600 Q900,470 1080,450", 6, GOLD_L))
    o.append(A(C.zilant("joy", chest=False), 1220, 560, 1.25, rot=-18))
    o.append(f'<g transform="rotate(-14 620 650)">' + A(C.kysh_babai("joy", bag=False), 620, 640, 0.95)
             + f'<path d="M430,590 L810,590 L790,660 L450,660Z" {st(RED)}/>'
             + line("M400,690 Q380,660 430,664 L830,690 Q860,690 856,660", 10, GOLD_D)
             + tulip(620, 640, 2.2, GOLD, GOLD_D) + '</g>')
    o.append(A(C.kuzak(("shock", "joy", "dizzy"), "up"), 300, 900, 0.75, rot=150))
    o.append(speed(300, 700, -60, 120, 3, 24))
    for i, (gx, gy_, c) in enumerate(((430, 760, RED), (520, 840, GREEN), (360, 600, GOLD), (250, 780, "#1d5fa8"))):
        o.append(gift(gx, gy_, 1.2, c, rot=i * 25 - 20))
    o.append(bubble(880, 230, "Яңа ел белән!", (700, 430), 54))
    return "".join(o)


def g_hangover(v):
    o = [A(C.zilant_head("dizzy", "open"), 560, 980, 2.15, rot=-12)]
    o.append(f'<path d="M380,150 Q560,80 740,180 Q720,240 560,220 Q420,230 380,150Z" {st("#7fd3ff")}/>' + line("M430,170 l14,14 M520,150 l14,14 M620,170 l14,14", 5, "#fff"))
    # stool + Äbi pouring katyk into the mouth
    o.append(f'<rect x="1040" y="760" width="260" height="40" rx="8" {st(WOOD)}/>' + line("M1070,800 L1060,950 M1270,800 L1280,950", 18, WOOD_D))
    o.append(A(C.abi("joy", "pour"), 1170, 770, 1.15))
    o.append(f'<g transform="rotate(-70 1010 520)">{C.katyk(1010, 560, 1.4)}</g>')
    o.append(f'<path d="M960,540 Q880,600 820,700 Q800,760 790,800" fill="none" stroke="#fffdf6" stroke-width="34" stroke-linecap="round"/>'
             + f'<path d="M960,540 Q880,600 820,700 Q800,760 790,800" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="2 30"/>')
    o.append(A(C.kuzak(("worried", "shock", "worried"), "up"), 1420, 950, 0.55))
    o.append(bubble(1250, 300, "Катык эч!", (1170, 470), 60))
    return "".join(o)


def g_katyk_podium(v):
    o = [podium(450, 950, 240)]
    o.append(C.katyk(810, 770, 3.2).replace("", "") + tiubeteika(810, 560, 160, GREEN_D, tilt=-8) + medal(810, 640, 1.6))
    o.append(A(C.samovar("worried"), 570, 830, 0.8))
    o.append(A(C.echpochmak(("cry", "cry", "worried")), 1050, 870, 0.72))
    o.append(A(C.kuzak(("joy", "joy", "joy"), "up"), 220, 950, 0.95))
    o.append(A(C.kuzak(("love", "joy", "love"), "up", hat=RED), 1380, 950, 0.95))
    o.append(sparkles(40, (300, 80, 1300, 600), 3, (RED, GOLD, GREEN, "#1d5fa8"), 10, 24))
    o.append(bubble(1350, 200, "Катык — чемпион!", (1380, 520), 52))
    return "".join(o)


def g_banya_venik(v):
    o = [f'<rect x="300" y="700" width="900" height="60" rx="12" {st(WOOD_L)}/>' + line("M360,760 L360,950 M1140,760 L1140,950", 26, WOOD_D)]
    o.append(A(C.zilant("joy", chest=False, hat=MILK), 700, 830, 1.3, rot=-90))
    o.append(A(C.abi("angry", "venik", scarf="#ffffff"), 1210, 950, 1.35))
    for (lx, ly, a) in ((1000, 420, 20), (930, 360, -40), (1080, 330, 60), (880, 480, 10), (980, 540, -70)):
        o.append(f'<path d="M0,-18 Q14,0 0,18 Q-14,0 0,-18Z" transform="translate({lx},{ly}) rotate({a})" {st("#5aa04a", 4)}/>')
    o.append(line("M1020,250 q-60,60 -40,160 M1080,260 q-40,80 -10,170", 8))
    o.append(A(C.kuzak(("shout", "joy", "shout"), "hold", hat=MILK), 180, 950, 0.75))
    o.append(puff(420, 560, 140, "#ffffff", 0.85) + puff(260, 420, 120, "#ffffff", 0.75) + puff(600, 380, 110, "#ffffff", 0.7))
    o.append(bubble(560, 150, "Эссе!", (640, 560), 70, shout=True))
    o.append(bubble(1350, 170, "Тагын!", (1270, 430), 64))
    return "".join(o)


def g_chakchak_everest(v):
    o = [C.chakchak(800, 950, 9.5)]
    o.append(line("M800,330 L800,140", 10, WOOD_D) + f'<path d="M800,140 L940,170 L800,210Z" {st(GREEN)}/>' + tulip(850, 186, 1.2, RED, GOLD))
    o.append(A(C.kuzak(("joy", "joy", "wink"), "up"), 720, 350, 0.7))
    o.append(line("M800,340 Q640,560 480,700", 6, "#c48a3a"))
    o.append(A(C.kuzak(("worried", "angry", "worried"), "hold", hat=RED), 560, 700, 0.6, rot=35))
    o.append(A(C.zilant("love", chest=False), 1330, 950, 1.1))
    o.append(f'<path d="M1300,640 Q1220,700 1150,820 Q1140,850 1170,850 Q1220,760 1310,680Z" fill="#f06b6b" stroke="{INK}" stroke-width="6"/>')
    o.append(honey("M560,860 q20,40 0,70 q-20,-30 0,-70Z") + honey("M1010,880 q16,30 0,56 q-16,-26 0,-56Z"))
    o.append(bubble(560, 160, "Әйдә!", (690, 260), 64))
    return "".join(o)


def g_oom(v):
    o = [A(C.abi("angry", "push"), 440, 950, 1.45)]
    o.append(C.balesh(960, 520, 1.6))
    for k in range(4):
        o.append(f'<ellipse cx="180" cy="{940-k*34}" rx="120" ry="18" {st(MILK, 6)}/>')
    o.append(C.balesh(180, 820, 1.2))
    o.append(A(C.kuzak(("stuffed", "dizzy", "stuffed"), "shrug", stuffed=True), 1180, 950, 1.55, rot=8))
    o.append(burst(1200, 330, 170, GOLD_L, 16, "OOMKilled", 46))
    o.append(peas_flying(1200, 420, 7))
    o.append(speed(1000, 420, 180, 160, 3, 30))
    o.append(bubble(470, 180, "Тагын бер кисәк!", (520, 380), 54))
    o.append(bubble(1460, 690, "Җитте!", (1340, 640), 50, shout=True))
    return "".join(o)


def g_samovar_lb(v):
    o = [A(C.samovar("joy", boiling=True), 430, 950, 2.0)]
    pts = [(780, 690), (980, 760), (1180, 820), (1380, 880)]
    for i, (px, py) in enumerate(pts):
        o.append(f'<path d="M620,{560+i*30} Q{(620+px)/2},{430+i*40} {px},{py-90}" fill="none" stroke="#c48a52" stroke-width="16" stroke-linecap="round"/>')
        o.append(A(C.kuzak(("tea", "joy", "happy") if i < 3 else ("shock", "shock", "cry"), "hold"), px, 950, 0.62))
        o.append(C.piala(px, py - 50, 1.1))
    o.append(drops(1400, 770, 3) + f'<ellipse cx="1420" cy="944" rx="90" ry="14" fill="#c48a52" stroke="{INK}" stroke-width="5"/>')
    if v.get("photobomb") == "samovar":
        o.append(f'<g transform="translate(330,-30) scale(0.75)">{C.chuvash_man("derp", "peek")}</g>')
        o.append(f'<path d="M330,300 Q430,280 520,300 L520,330 L330,330Z" {st(GOLD)}/>')
    o.append(bubble(820, 160, "Чәй җитәрлек!", (620, 330), 56))
    return "".join(o)


def g_wakeup(v):
    o = [bed(520, 950, 900), blanket(520, 950, 900)]
    o.append(A(C.kuzak(("shock", "shock", "shock"), "up", hat=RED), 900, 760, 1.05, rot=-6))
    o.append(tiubeteika(1020, 300, 120, RED, tilt=40) + speed(1050, 300, 140, 120, 3, 22))
    o.append(A(C.atach(crow=True), 470, 700, 1.0, flip=True))
    for r in (80, 140, 200):
        o.append(line(f"M{640+r*0.3},{420-r} A{r},{r} 0 0,1 {640+r*0.3},{420+r}", 8))
    o.append(sun_rays(1430, 160, 70))
    o.append(bubble(380, 160, "Дежурный, тор!", (470, 360), 56, shout=True))
    return "".join(o)


def g_quorum(v):
    o = [C.sandyk(1220, 950, 300, 130)]
    o.append(A(C.echpochmak(("joy", "smug", "angry"), vote=(("ӘЙЕ", GREEN), ("ӘЙЕ", GREEN), ("ЮК", RED))), 620, 950, 2.0))
    o.append(A(C.zilant("smug", chest=False), 1220, 820, 0.9))
    o.append(f'<g transform="rotate(-30 1350 560)"><rect x="1300" y="520" width="110" height="60" rx="10" {st(WOOD)}/>' + line("M1355,580 L1355,700", 16, WOOD_D) + "</g>")
    o.append(burst(1080, 230, 120, GOLD_L, 14, "2:1", 80))
    o.append(bubble(250, 560, "Юк!", (430, 820), 60, shout=True))
    return "".join(o)


def g_sandyk_guard(v):
    o = [A(C.zilant_head("angry", "roar"), 900, 760, 2.3)]
    flame = "M900,620 C980,700 1100,720 1250,780 C1180,800 1220,840 1290,880 C1150,880 1040,850 950,760Z"
    o.append(f'<path d="{flame}" {st("#ff6a1a", 7)}/>')
    o.append(C.sandyk(930, 950, 520, 190))
    o.append(A(C.kuzak(("shock", "shock", "shock"), "up"), 1330, 930, 0.85, rot=18))
    o.append(speed(1420, 700, -10, 140, 4, 26))
    o.append(drops(1300, 470, 3, 1.3))
    o.append(bubble(380, 200, "Юк!", (600, 420), 90, shout=True))
    return "".join(o)


def g_alert_storm(v):
    rnd = random.Random(11)
    o = []
    for k in range(26):
        px, py = 720 + rnd.uniform(-260, 260), 950 - rnd.uniform(0, 320) * (1 - abs(rnd.uniform(-1, 1)) * 0.3)
        o.append(phone(px, py, rnd.uniform(1.0, 1.4), rnd.uniform(-70, 70)))
    o.append(tiubeteika(720, 600, 160, GREEN_D, tilt=12))
    o.append(f'<circle cx="880" cy="620" r="22" {st(GREEN_M)}/>' + line("M880,640 L860,700", 18, GREEN_M))
    o.append(A(C.abi("happy", "push"), 1270, 950, 1.3, flip=True))
    o.append(phone(1020, 670, 1.6, -20))
    o.append(burst(400, 260, 120, RED, 14, "47", 90, label_fill="#ffffff"))
    o.append(bubble(1300, 200, "Әниеңә җавап бир!", (1260, 420), 50))
    return "".join(o)


def g_kystybyi(v):
    o = [A(C.abi("happy", "push"), 340, 950, 1.35)]
    wrap = "M620,950 Q560,620 760,430 Q980,380 1080,560 Q1150,760 1100,950Z"
    o.append(f'<path d="{wrap}" {st("#f0c27a")}/>' + line("M650,700 Q850,620 1090,720 M640,820 Q850,760 1100,840", 7, "#c48a3a"))
    for i, (px, py) in enumerate(((800, 560), (900, 545), (1000, 575))):
        o.append(f'<circle cx="{px}" cy="{py}" r="44" {st(PEA, 6)}/>' + C.face(px, py + 4, 0.9, ("tea", "joy", "tea")[i], gap=14))
    o.append(tiubeteika(900, 500, 170, GREEN_D, tilt=-6))
    o.append(A(C.kuzak(("smug", "happy", "smug"), "rest"), 1350, 950, 0.7))
    o.append(f'<path d="M1270,950 Q1250,760 1350,700 Q1450,720 1440,950Z" {st("#f0c27a")}/>')
    o.append(line("M1100,800 Q1180,760 1270,800", 10, INK) + line("M1100,800 Q1180,760 1270,800", 5, GOLD_L))
    o.append(bubble(380, 200, "Җылы булсын!", (420, 430), 58))
    return "".join(o)


def g_old_newyear(v):
    o = [A(C.kysh_babai("joy", bag=False), 520, 950, 1.35, rot=-10)]
    o.append(f'<g transform="rotate(160 720 420)"><path d="M640,330 Q720,300 800,330 Q840,450 720,470 Q600,450 640,330Z" {st("#b8322a")}/></g>')
    for i, (gx, gy_) in enumerate(((760, 560), (820, 690), (700, 760), (880, 840))):
        o.append(gift(gx, gy_, 1.3, (RED, GREEN, GOLD, "#1d5fa8")[i], rot=i * 30))
    o.append(A(C.kar_kyzy("joy"), 1250, 950, 1.2, rot=8))
    o.append(A(C.kuzak(("worried", "shock", "worried"), "shrug"), 1000, 950, 0.75))
    o.append(bubble(330, 200, "Тагын бер тапкыр!", (470, 360), 50))
    o.append(bubble(1050, 470, "Тагын?", (1010, 620), 54))
    return "".join(o)


def g_hallway(v):
    o = [clock(1180, 230, 110, 200)]
    o.append(A(C.kuzak(("sleepy", "worried", "sleepy"), "point", hat="#7a4a22"), 1220, 950, 1.1))
    o.append(f'<path d="M1180,640 Q1170,800 1190,950 L1250,950 Q1240,800 1240,640Z" {st("#ffffff")}/>' + line("M1200,700 q8,100 -4,220 M1222,700 q6,100 0,230", 4, "#cfd8e0"))
    o.append(A(C.abi("happy", "offer"), 640, 950, 1.35))
    o.append(A(C.zilant("sleepy", chest=False), 200, 950, 0.95, rot=-8))
    o.append(zzz(280, 380, 1.0))
    for k, (px, py) in enumerate(((900, 120), (960, 200), (1010, 90))):
        o.append(f'<g transform="translate({px},{py}) rotate({k*25-20})"><rect x="-30" y="-36" width="60" height="72" rx="4" {st(MILK, 4)}/>'
                 f'<text x="0" y="14" font-family="{fonts.HEAD}" font-weight="bold" font-size="36" text-anchor="middle" fill="{RED}">{14+k}</text></g>')
    o.append(bubble(1420, 520, "Ну всё,\nпошли!", (1290, 600), 46))
    o.append(bubble(560, 230, "Чәй эчеп кит!", (620, 400), 52))
    return "".join(o)


def g_liveness(v):
    o = [rack(640, 950, 320, 720)]
    o.append(f'<circle cx="800" cy="560" r="44" {st(PEA, 6)}/>' + C.face(800, 564, 0.9, "worried", gap=14) + drops(800, 500, 2))
    pos = [(470, 470, -20, 0.35), (1120, 380, 15, 0.5), (500, 860, -10, 0.65), (1150, 820, 10, 1.0)]
    for (px, py, rot, op) in pos:
        o.append(f'<g opacity="{op}">' + A(C.abi("happy", "hips"), px, py + 300, 0.9, rot=rot) + "</g>")
    o.append(bubble(1350, 330, "Ашадыңмы?", (1220, 540), 52))
    o.append(bubble(300, 260, "Ашадыңмы?", (420, 420), 40, fill="#f3f3f3"))
    o.append(label(800, 160, "10 s", 60, GOLD_L, family=fonts.MONO))
    return "".join(o)


def g_banya_jump(v):
    o = [banya_hut(80, 950, 440)]
    o.append(f'<path d="M980,950 Q1150,760 1400,800 Q1560,830 1600,950Z" fill="#ffffff" stroke="#c7d9ea" stroke-width="8"/>')
    o.append(A(C.zilant("joy", chest=False, hat=MILK), 820, 620, 1.15, rot=30))
    o.append(speed(640, 560, 200, 260, 5, 34, "#ffffff", 10))
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up", hat=MILK), 520, 760, 0.8, rot=25))
    o.append(speed(400, 740, 200, 200, 4, 28, "#ffffff", 9))
    o.append(A(C.kuzak(("dizzy", "dizzy", "dizzy"), "up", hat=RED), 1240, 760, 0.75, rot=180))
    o.append(puff(1240, 860, 80, "#ffffff", 0.95) + puff(1330, 870, 60, "#ffffff", 0.95))
    o.append(bubble(1150, 200, "Әйдә!", (930, 420), 70, shout=True))
    return "".join(o)


def g_shurale_tickle(v):
    o = [rack(700, 950, 360, 760, faces="laugh", seed=5, shake=4)]
    o.append(A(C.shurale("smug", "tickle"), 470, 950, 1.5, flip=True))
    o.append(A(C.zilant("shock", chest=True), 1340, 950, 0.9))
    for k, (hx, hy) in enumerate(((1120, 300), (1180, 420), (1100, 520), (640, 250))):
        o.append(label(hx, hy, "ха-ха", 44, GOLD_L, rot=k * 12 - 12))
    o.append(bubble(330, 160, "Кытык-кытык!", (430, 380), 50))
    return "".join(o)


def g_deadlock(v):
    o = [honey("M560,950 Q480,640 800,560 Q1120,640 1040,950Z")]
    o.append(A(C.kuzak(("worried", "angry", "worried"), "hug"), 690, 950, 1.0, rot=-12))
    o.append(A(C.kuzak(("angry", "worried", "shock"), "hug", hat=RED), 910, 950, 1.0, rot=12, flip=True))
    o.append(honey("M700,620 Q800,520 900,620 Q880,700 800,690 Q720,700 700,620Z"))
    for x in (640, 760, 860, 980):
        o.append(line(f"M{x},640 q10,60 -6,130", 7, "#f2b632"))
    o.append(line("M1100,760 L1290,700", 10, "#c48a3a"))
    o.append(A(C.echpochmak(("angry", "shout", "angry")), 1370, 950, 0.95, rot=-18))
    o.append(speed(1500, 700, 0, 100, 3, 24))
    o.append(bubble(800, 220, "Җибәр!", (760, 470), 64, shout=True))
    return "".join(o)


def g_snowball(v):
    o = [A(C.kuzak(("smug", "angry", "smug"), "wave"), 320, 950, 1.1)]
    o.append(line("M440,420 Q760,160 1040,360", 7, INK, 'stroke-dasharray="20 18"'))
    o.append(f'<circle cx="1050" cy="380" r="50" {st("#ffffff", 7)}/>' + burst(1080, 400, 110, "#ffffff", 12))
    o.append(A(C.atach(), 1150, 950, 1.3, rot=-14))
    o.append(feathers(1150, 470, 10))
    o.append(f'<path d="M1300,950 L1310,780 L1560,780 L1570,950Z" fill="#ffffff" stroke="#c7d9ea" stroke-width="8"/>')
    o.append(A(C.echpochmak(("smug", "joy", "smug")), 1440, 860, 0.55))
    o.append(bubble(1350, 180, "Кикрикүк?!", (1230, 430), 54, shout=True))
    return "".join(o)


def g_tower(v):
    o = [tower(1100, 950, 1.0, lean=8)]
    for i, x in enumerate((730, 860, 980)):
        o.append(A(C.kuzak(("angry", "shout", "angry"), "point", hat=(GREEN_D, RED, "#1d5fa8")[i]), x, 950, 0.75, rot=25))
    o.append(speed(600, 760, 180, 120, 3, 26))
    o.append(A(C.shurale("wink", "sneak"), 1440, 950, 1.0, rot=-15, flip=True))
    o.append(bubble(500, 220, "Әйдә!", (760, 520), 66, shout=True))
    return "".join(o)


def g_secrets(v):
    o = [A(C.su_anasy("smug", combing=True), 520, 980, 1.6)]
    rnd = random.Random(21)
    for k in range(7):
        sx_, sy_ = 760 + k * 90 + rnd.uniform(-20, 20), 520 - k * 55 + rnd.uniform(-30, 30)
        o.append(scroll(sx_, sy_, 1.0 + k * 0.05, rot=rnd.uniform(-30, 30)))
        o.append(line(f"M{sx_-60},{sy_+40} q-30,20 -60,10", 4, "#ffffff"))
    o.append(A(C.kuzak(("shock", "shout", "shock"), "up"), 1350, 880, 0.9, rot=20))
    o.append(net(1300, 600, 1420, 330))
    o.append(bubble(1290, 160, "Тот!", (1330, 360), 64, shout=True))
    return "".join(o)


def g_kolga(v):
    o = [sun_rays(1360, 220, 110, 20)]
    o.append(kolga(820, 950, 220))
    o.append(A(C.atach(crow=True), 830, 230, 0.8))
    o.append(A(C.kuzak(("shock", "shout", "dizzy"), "up"), 870, 690, 0.75, rot=-30))
    o.append(speed(860, 540, -90, 140, 3, 24))
    o.append(soap_bubbles(860, 620, 9))
    o.append(A(C.kuzak(("dizzy", "dizzy", "dizzy"), "shrug", hat=RED), 1100, 950, 0.65, rot=80))
    o.append(A(C.kuzak(("joy", "joy", "joy"), "up", hat="#1d5fa8"), 420, 950, 0.75))
    o.append(bubble(470, 200, "Кикрикүк!", (700, 210), 60, shout=True))
    return "".join(o)


def g_kysh_hammock(v):
    o = [hammock(300, 1100, 480)]
    o.append(A(C.kysh_babai("sleepy", bag=False), 700, 760, 1.05, rot=-80))
    o.append(zzz(860, 330, 1.2))
    o.append(f'<path d="M1100,640 Q1100,560 1180,560 Q1260,560 1260,640Z" {st("#b8322a")}/>')
    for i, x in enumerate((1240, 1420)):
        o.append(A(C.kuzak(("smug", "wink", "smug"), "hold", hat=(GREEN_D, RED)[i]), x, 950, 0.65, rot=-8))
        o.append(gift(x, 790, 1.1, (GREEN, GOLD)[i]))
    o.append(bubble(1350, 300, "Ш-ш-ш!", (1290, 560), 56))
    return "".join(o)


def g_skating(v):
    o = [A(C.kar_kyzy("joy"), 560, 900, 1.35, rot=-10)]
    o.append(line("M300,940 Q560,860 820,930", 6, "#ffffff"))
    o.append(sparkles(16, (360, 250, 800, 900), 24, ("#ffffff", "#bfe6ff", GOLD_L), 10, 26))
    o.append(A(C.kuzak(("dizzy", "dizzy", "dizzy"), "up"), 1050, 1010, 0.85, rot=-95))
    for k in range(4):
        o.append(star4(940 + k * 50, 720 - (k % 2) * 30, 18, GOLD_L, 0))
    o.append(A(C.atach(), 1420, 950, 0.75, flip=True))
    o.append(scorecard(1280, 700, "10") + scorecard(1500, 690, "0", "#ffb3b3"))
    return "".join(o)


def g_meatless(v):
    o = [A(C.echpochmak(("cry", "cry", "cry")), 720, 900, 1.7)]
    o.append(tears(600, 480, -1, 1.2) + tears(840, 480, 1, 1.2))
    o.append(f'<ellipse cx="720" cy="950" rx="560" ry="40" fill="#7fd3ff" stroke="{INK}" stroke-width="6"/>')
    o.append(C.piala(1180, 960, 1.6) + A(C.kuzak(("worried", "cry", "worried"), "hold"), 1180, 910, 0.42))
    o.append(A(C.abi("worried", "hips"), 300, 950, 1.2))
    o.append(magnifier(560, 420, 1.3, -20))
    o.append(bubble(330, 220, "Ит кайда?", (360, 430), 60))
    return "".join(o)


def g_koresh(v):
    o = [rack(690, 950, 220, 360, seed=26)]
    o.append(A(C.koreshche("shout", "kamzol", GREEN_D, RED), 560, 950, 1.55, rot=14))
    o.append(A(C.koreshche("grin", "shirt", RED, GOLD), 1040, 950, 1.55, rot=-14, flip=True))
    o.append(line("M700,600 Q800,640 900,600", 18, INK) + line("M700,600 Q800,640 900,600", 10, MILK))
    o.append(buttons_flying(800, 300, 10, 4, 420))
    o.append(burst(800, 690, 90, GOLD_L, 12))
    o.append(bubble(330, 140, "Ресурс минеке!", (460, 300), 50, shout=True))
    o.append(bubble(1290, 140, "Юк, минеке!", (1140, 300), 50, shout=True))
    return "".join(o)


def g_neighbour_pod(v):
    o = [rack(560, 950, 520, 760)]
    o.append(f'<rect x="590" y="300" width="460" height="400" rx="10" fill="#1a2028" stroke="{INK}" stroke-width="7"/>')
    o.append(f'<g transform="translate(620,300) scale(0.95)">{C.chuvash_man("derp", "sit")}</g>')
    o.append(f'<g transform="rotate(-70 1050 300)"><rect x="1050" y="300" width="400" height="60" rx="8" {st("#3b4655")}/></g>')
    o.append(A(C.kuzak(("shock", "shock", "shock"), "shrug"), 1330, 950, 1.0))
    o.append(bubble(1060, 160, "Мин дә кузак!", (920, 330), 52))
    o.append(bubble(1440, 420, "Кем бу?!", (1360, 560), 50, shout=True))
    return "".join(o)


def g_logs(v):
    o = [A(C.samovar("joy", boiling=True), 1240, 950, 1.6)]
    for k in range(5):
        o.append(log_scroll(330 + (k % 3) * 40, 930 - k * 50, 1.2, rot=(k % 2) * 6 - 3))
    o.append(A(C.kuzak(("angry", "shout", "angry"), "up"), 640, 950, 0.95))
    o.append(axe(700, 470, 1.6, -30))
    o.append(log_scroll(560, 900, 1.1, 30) + log_scroll(760, 900, 1.1, -30))
    o.append(burst(660, 880, 70, "#ffffff", 10))
    o.append(A(C.shurale("joy", "sneak"), 980, 950, 0.9))
    o.append(line("M1030,500 Q1130,380 1190,420", 7, INK, 'stroke-dasharray="16 14"'))
    o.append(log_scroll(1060, 450, 0.8, -40))
    o.append(bubble(1400, 180, "Рәхмәт!", (1300, 330), 56))
    return "".join(o)


def g_kystau(v):
    o = [f'<rect x="260" y="760" width="360" height="30" rx="10" {st(WOOD)}/>' + line("M300,790 L300,950 M580,790 L580,950", 16, WOOD_D)]
    o.append(line("M330,760 L520,520", 26, INK) + line("M330,760 L520,520", 16, WOOD_L) + f'<path d="M490,520 Q520,470 570,500 L540,540Z" {st(WOOD_D)}/>')
    o.append(A(C.abi("angry", "hips"), 160, 950, 1.15))
    for i, (px, py, r) in enumerate(((680, 430, 20), (870, 360, 40), (1050, 380, 60))):
        o.append(f'<g transform="translate({px},{py}) rotate({r}) scale(0.32) translate(-200,-250)">{C.echpochmak("joy")}</g>')
    o.append(line("M560,480 Q820,220 1150,420", 7, INK, 'stroke-dasharray="20 16"'))
    o.append(A(C.kuzak(("stuffed", "shock", "stuffed"), "shrug", stuffed=True), 1280, 950, 1.3))
    for k in range(6):
        o.append(f'<ellipse cx="1500" cy="{940-k*30}" rx="80" ry="14" {st(MILK, 5)}/>')
    o.append(bubble(380, 240, "Тагын аша!", (260, 470), 58))
    return "".join(o)


def g_kitten_throne(v):
    o = [C.sandyk(800, 950, 420, 180)]
    o.append(A(C.kitten("smug"), 800, 690, 1.25))
    o.append(sparkles(14, (600, 150, 1000, 400), 30, (GOLD, GOLD_L, "#ffffff"), 10, 24))
    o.append(A(C.kuzak(("joy", "love", "joy"), "up"), 380, 950, 0.85))
    o.append(f'<g transform="rotate(-30 470 420)">{C.venik_bundle(470, 420, 1.1)}</g>')
    o.append(A(C.puppy("angry"), 1260, 950, 0.95))
    o.append(bubble(1350, 330, "Ә мин?", (1300, 520), 56))
    o.append(bubble(330, 250, "Мияу!", (420, 420), 50, fill="#ffe3f1"))
    return "".join(o)


def g_bye_january(v):
    o = [flying_sheet(1300, 260, 1.5, -14)]
    o.append(speed(1150, 320, 170, 220, 4, 26, "#ffffff", 9))
    o.append(f'<g transform="rotate(-10 700 700)">' + C.chakchak(700, 840, 4.2) + "</g>")
    o.append(A(C.zilant("joy", chest=False), 410, 760, 0.95, rot=-10))
    o.append(A(C.kuzak(("joy", "joy", "wink"), "wave"), 690, 620, 0.75, rot=-10))
    o.append(A(C.echpochmak(("joy", "happy", "joy")), 920, 640, 0.65, rot=-10))
    o.append(bubble(600, 160, "Сау бул, гыйнвар!", (720, 330), 54))
    return "".join(o)


GAGS = {name[2:]: fn for name, fn in globals().items() if name.startswith("g_")}


def stage(key, v=None):
    return GAGS[key](v or {})
