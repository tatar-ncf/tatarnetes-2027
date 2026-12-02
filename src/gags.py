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


def bubble(x, y, text, tail, size=46, fill="#ffffff", color=INK, shout=False, font=None, tr=""):
    """Speech bubble centred at (x, y), tail pointing to tail=(tx, ty).

    tr: small Russian translation printed under the Tatar line, so nobody is lost.
    """
    font = font or fonts.BUBBLE
    lines = text.split("\n")
    trs = size * 0.46
    w = max(max(len(s) for s in lines) * size * 0.6, len(tr) * trs * 0.5) + size * 1.1
    h = len(lines) * size * 1.15 + size * 0.7 + (trs * 1.3 if tr else 0)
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
        o.append(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{min(h*0.45, 60)}" {st(fill, 7)}/>')
        o.append(f'<path d="M{x-w*0.12},{y+h*0.2} L{x+w*0.04},{y+h*0.2}" stroke="{fill}" stroke-width="12"/>')
    top = y - h / 2 + size * 0.35 + size * 0.9
    for i, s in enumerate(lines):
        o.append(f'<text x="{x}" y="{top + i*size*1.15:.1f}" font-family="{font}" font-weight="900" font-size="{size}" '
                 f'text-anchor="middle" fill="{color}">{escape(s)}</text>')
    if tr:
        o.append(f'<text x="{x}" y="{top + (len(lines)-1)*size*1.15 + trs*1.45:.1f}" font-family="{fonts.RU}" font-style="italic" '
                 f'font-size="{trs:.1f}" text-anchor="middle" fill="#5a4a3a">{escape(tr)}</text>')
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


def flying_sheet(x, y, s=1.0, rot=-12, month="ГЫЙНВАР", num="31"):
    b = (f'<path d="M-60,-40 Q-140,-120 -170,-60 Q-120,-60 -110,-20 Z" {st("#ffffff", 5)}/>'
         f'<path d="M60,-40 Q140,-120 170,-60 Q120,-60 110,-20 Z" {st("#ffffff", 5)}/>'
         f'<rect x="-70" y="-80" width="140" height="170" rx="6" {st(MILK, 6)}/>'
         f'<rect x="-60" y="-70" width="120" height="30" rx="4" fill="{GREEN_D}"/>'
         f'<text x="0" y="-48" font-family="{fonts.HEAD}" font-weight="bold" font-size="22" text-anchor="middle" fill="{GOLD_L}">{month}</text>'
         f'<text x="0" y="50" font-family="{fonts.HEAD}" font-weight="bold" font-size="90" text-anchor="middle" fill="{RED}">{num}</text>')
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




def cobweb(x, y, r):
    o = []
    for k in range(7):
        a = math.radians(-90 + k * 30)
        o.append(line(f"M{x},{y} L{x+math.cos(a)*r:.0f},{y+math.sin(a)*r:.0f}", 3, "#ffffff"))
    for rr in (0.35, 0.65, 0.95):
        pts = [f"{x+math.cos(math.radians(-90+k*30))*r*rr:.0f},{y+math.sin(math.radians(-90+k*30))*r*rr:.0f}" for k in range(7)]
        o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#ffffff" stroke-width="3"/>')
    return f'<g opacity="0.9">{"".join(o)}</g>'


def fire(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-50,0 Q-70,-60 -30,-90 Q-30,-50 -10,-60 Q-20,-110 20,-140 Q20,-90 40,-80 Q70,-60 50,0Z" {st("#ff6a1a", 6)}/>'
            f'<path d="M-26,0 Q-36,-34 -12,-50 Q-6,-30 6,-36 Q2,-70 24,-84 Q26,-50 34,-40 Q44,-20 26,0Z" fill="{GOLD_L}"/></g>')


def rack_hat(x, gy, w, h, faces=None, seed=0, shake=0, hat=GREEN_D, face_expr=None):
    """Server rack wearing a tiubeteika; optionally with a big face."""
    o = rack(x, gy, w, h, faces, seed, shake)
    o += tiubeteika(x + w / 2, gy - h + 6, w * 0.95, hat, tilt=-8)
    if face_expr:
        o += f'<rect x="{x+w*0.12}" y="{gy-h*0.75}" width="{w*0.76}" height="{w*0.6}" rx="20" {st("#4a5566", 6)}/>' + C.face(x + w / 2, gy - h * 0.75 + w * 0.3, w / 150, face_expr, gap=22)
    return o


def bathtub(x, gy, w, fill="#fffdf6"):
    h = w * 0.42
    return (f'<path d="M{x},{gy-h} L{x+w},{gy-h} Q{x+w-10},{gy-10} {x+w-60},{gy-10} L{x+60},{gy-10} Q{x+10},{gy-10} {x},{gy-h}Z" {st("#e9eef2")}/>'
            + f'<rect x="{x-14}" y="{gy-h-16}" width="{w+28}" height="26" rx="12" {st("#ffffff")}/>'
            + f'<path d="M{x+40},{gy-10} l-14,22 M{x+w-40},{gy-10} l14,22" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
            + f'<path d="M{x+20},{gy-h+6} Q{x+w*0.3},{gy-h-30} {x+w*0.5},{gy-h+4} T{x+w-20},{gy-h+6}" fill="{fill}" stroke="{INK}" stroke-width="6"/>')


def duck_pie(x, y, s=1.0):
    """Echpochmak as a bath duck."""
    b = (f'<path d="M-70,10 Q-60,-40 0,-30 Q20,-80 60,-60 Q80,-40 66,-20 L96,-14 L66,0 Q70,40 0,40 Q-60,40 -70,10Z" {st("#dc9a3e", 6)}/>'
         + f'<circle cx="46" cy="-50" r="6" fill="{INK}"/>' + tiubeteika(40, -76, 50, GREEN_D, tilt=-10))
    return f'<g transform="translate({x},{y}) scale({s})">{b}</g>'


def firework(x, y, r, col, seed=0):
    o = []
    for k in range(16):
        a = math.pi * 2 * k / 16
        o.append(line(f"M{x+math.cos(a)*r*0.3:.0f},{y+math.sin(a)*r*0.3:.0f} L{x+math.cos(a)*r:.0f},{y+math.sin(a)*r:.0f}", 7, col))
        o.append(f'<circle cx="{x+math.cos(a)*r*1.1:.0f}" cy="{y+math.sin(a)*r*1.1:.0f}" r="7" fill="{col}"/>')
    return "".join(o)


def roof_flying(x, y, w, rot=-20):
    b = (f'<path d="M{-w/2},0 L0,{-w*0.4} L{w/2},0Z" {st("#5a3a20")}/>'
         f'<path d="M{-w/2-6},2 Q0,{-w*0.5} {w/2+6},2 L{w/2-8},-10 L0,{-w*0.42} L{-w/2+8},-10Z" fill="#fff"/>')
    return f'<g transform="translate({x},{y}) rotate({rot})">{b}</g>'


def cloud_tiubeteika(x, y, w):
    return (puff(x - w * 0.25, y, w * 0.28, "#ffffff", 0.95) + puff(x + w * 0.25, y, w * 0.28, "#ffffff", 0.95)
            + puff(x, y - w * 0.12, w * 0.32, "#ffffff", 0.95)
            + f'<path d="M{x-w*0.5},{y+w*0.12} Q{x},{y+w*0.3} {x+w*0.5},{y+w*0.12}" fill="none" stroke="#ffffff" stroke-width="{w*0.08}" stroke-linecap="round"/>')


def ice_axe(x, y, s=1.0, rot=0):
    b = (line("M0,0 L0,-110", 12, INK) + line("M0,0 L0,-110", 6, "#9aa5b1")
         + f'<path d="M-40,-110 L40,-118 L40,-106 L-30,-100Z" {st(SILVER, 4)}/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def court_bench(x, gy, w):
    return (f'<rect x="{x}" y="{gy-260}" width="{w}" height="260" {st(WOOD)}/>'
            + f'<rect x="{x-20}" y="{gy-280}" width="{w+40}" height="30" rx="8" {st(WOOD_D)}/>'
            + "".join(tulip(x + w * (k + 0.5) / 5, gy - 140, 2.2, GOLD, GOLD_D) for k in range(5)))


def dock(x, gy, w):
    return (f'<rect x="{x}" y="{gy-170}" width="{w}" height="170" {st(WOOD_L)}/>'
            + "".join(line(f"M{x+w*k/6},{gy-170} L{x+w*k/6},{gy-330}", 10, INK) for k in range(1, 6))
            + f'<rect x="{x}" y="{gy-340}" width="{w}" height="20" rx="6" {st(WOOD_D)}/>')


def gavel(x, y, s=1.0, rot=-30):
    b = (f'<rect x="-50" y="-30" width="100" height="60" rx="12" {st(WOOD_D)}/>' + line("M0,30 L0,150", 16, INK) + line("M0,30 L0,150", 9, WOOD_L))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def coin_carpet(x0, x1, y, depth, seed=9):
    rnd = random.Random(seed)
    o = [f'<path d="M{x0},{y} Q{(x0+x1)/2},{y-depth*0.4} {x1},{y} L{x1},{y+60} L{x0},{y+60}Z" fill="{GOLD}" stroke="{INK}" stroke-width="7"/>']
    for _ in range(int((x1 - x0) / 7)):
        cx = rnd.uniform(x0, x1)
        top = y - depth * 0.4 * (1 - ((cx - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2)
        cy = rnd.uniform(top + 5, y + 50)
        r = rnd.uniform(10, 18)
        o.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{r:.0f}" ry="{r*0.6:.0f}" fill="{GOLD_L}" stroke="{GOLD_D}" stroke-width="3"/>')
    return "".join(o)


def rocket_flame(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,0 Q-40,120 0,220 Q40,120 60,0Z" {st("#ff6a1a", 7)}/>'
            f'<path d="M-30,0 Q-20,80 0,150 Q20,80 30,0Z" fill="{GOLD_L}"/></g>')


def catapult(x, gy):
    return (f'<rect x="{x}" y="{gy-110}" width="360" height="30" rx="10" {st(WOOD)}/>' + line(f"M{x+40},{gy-80} L{x+40},{gy} M{x+320},{gy-80} L{x+320},{gy}", 16, WOOD_D)
            + f'<circle cx="{x+40}" cy="{gy-20}" r="34" {st(WOOD_D)}/><circle cx="{x+320}" cy="{gy-20}" r="34" {st(WOOD_D)}/>'
            + line(f"M{x+70},{gy-110} L{x+260},{gy-350}", 26, INK) + line(f"M{x+70},{gy-110} L{x+260},{gy-350}", 16, WOOD_L)
            + f'<path d="M{x+230},{gy-350} Q{x+260},{gy-400} {x+310},{gy-370} L{x+280},{gy-330}Z" {st(WOOD_D)}/>')


def umbrella(x, y, s=1.0, rot=0):
    b = (f'<path d="M-140,0 Q0,-160 140,0 Q105,-24 70,0 Q35,-24 0,0 Q-35,-24 -70,0 Q-105,-24 -140,0Z" {st(RED)}/>'
         + "".join(tulip(k, -50, 1.2, GOLD_L, GOLD) for k in (-80, 0, 80))
         + line("M0,0 L0,200 q0,30 -30,30", 10))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def walking_sack(x, gy, s=1.0):
    b = (C.ichigi(-40, 0, 1.1, RED, -1) + C.ichigi(40, 0, 1.1, RED, 1)
         + limb("M-30,-60 L-38,-30", 16, "#b8322a") + limb("M30,-60 L38,-30", 16, "#b8322a")
         + f'<path d="M-90,-50 Q-110,-230 0,-250 Q110,-230 90,-50 Q0,-20 -90,-50Z" {st("#b8322a")}/>'
         + line("M-30,-238 Q0,-260 30,-238", 8, GOLD) + gift(-10, -250, 0.9, GREEN, -10) + gift(40, -240, 0.8, GOLD, 15))
    return f'<g transform="translate({x},{gy}) scale({s})">{b}</g>'


# ---------------------------------------------------------------------------
# the gags
# ---------------------------------------------------------------------------

def g_newyear_sled(v):
    o = [speed(470, 640, 165, 300, 5, 30, "#ffffff", 9)]
    o.append(line("M760,560 Q920,470 1060,470", 6, GOLD_L))
    o.append(A(C.zilant("joy", chest=False), 1250, 600, 1.55, rot=-18))
    o.append(f'<g transform="rotate(-14 620 650)">' + A(C.kysh_babai("joy", bag=False), 600, 640, 1.05)
             + f'<path d="M400,590 L820,590 L800,670 L420,670Z" {st(RED)}/>'
             + line("M370,700 Q350,670 400,674 L840,700 Q870,700 866,670", 10, GOLD_D)
             + tulip(610, 645, 2.2, GOLD, GOLD_D)
             + f'<path d="M700,560 Q760,470 820,560Z" {st("#b8322a")}/>' + "</g>")
    # kuzak hanging from the runner with one hand
    o.append(line("M430,700 L410,760", 14, GREEN_M))
    o.append(A(C.kuzak(("shout", "shock", "joy"), "up"), 400, 1060, 0.85, rot=10))
    for i, (gx, gy_, c) in enumerate(((560, 760, RED), (650, 860, GREEN), (760, 780, GOLD), (880, 900, "#1d5fa8"), (500, 900, GOLD))):
        o.append(gift(gx, gy_, 1.3, c, rot=i * 25 - 20) + speed(gx, gy_ - 80, -90, 80, 2, 20, "#ffffff", 5))
    o.append(bubble(880, 210, "Яңа ел белән!", (700, 420), 54, tr="С Новым годом!"))
    return "".join(o)


def g_katyk_bath(v):
    o = [A(C.zilant("dizzy", chest=False), 760, 680, 1.6, rot=-14)]
    o.append(bathtub(260, 950, 980))
    o.append(f'<path d="M300,548 Q420,520 520,548 T760,548 T1000,548 T1200,548 L1200,580 L300,580Z" fill="#fffdf6"/>')
    o.append(f'<path d="M660,330 Q770,280 880,340 Q860,390 770,380 Q680,390 660,330Z" {st("#7fd3ff")}/>' + line("M700,340 l14,14 M770,330 l14,14 M830,340 l14,14", 5, "#fff"))
    o.append(duck_pie(420, 540, 1.2))
    o.append(A(C.kuzak(("joy", "joy", "wink"), "up"), 420, 520, 0.4))
    o.append(A(C.abi("joy", "pour"), 1400, 950, 1.25))
    o.append(f'<g transform="rotate(-60 1280 520)">{C.katyk(1280, 560, 1.5)}</g>')
    o.append(f'<path d="M1220,520 Q1170,560 1150,600" fill="none" stroke="#fffdf6" stroke-width="30" stroke-linecap="round"/>')
    o.append(bubble(1350, 200, "Катык эч!", (1330, 420), 60, tr="Пей катык!"))
    o.append(bubble(500, 230, "Ох...", (680, 330), 50))
    return "".join(o)


def g_katyk_podium(v):
    o = [firework(260, 220, 120, RED), firework(1350, 180, 140, GOLD), firework(800, 120, 90, GREEN)]
    o.append(podium(450, 950, 240))
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up"), 700, 770, 0.6) + A(C.kuzak(("joy", "joy", "joy"), "up", hat=RED), 900, 770, 0.6))
    o.append(C.katyk(800, 560, 2.6) + tiubeteika(800, 400, 140, GREEN_D, tilt=-8) + medal(800, 470, 1.4))
    o.append(A(C.samovar("cry"), 570, 830, 0.85) + tears(540, 640, -1, 0.7) + tears(610, 640, 1, 0.5))
    o.append(A(C.echpochmak(("worried", "smug", "worried")), 1050, 870, 0.72))
    o.append(sparkles(50, (200, 60, 1400, 700), 3, (RED, GOLD, GREEN, "#1d5fa8", "#ffffff"), 10, 24))
    o.append(bubble(1350, 470, "Катык — җиңүче!", (1100, 560), 48, tr="Катык — победитель!"))
    return "".join(o)


def g_banya_venik(v):
    o = [roof_flying(1250, 120, 380, 25), cloud_tiubeteika(500, 150, 420)]
    o.append(f'<rect x="300" y="700" width="900" height="60" rx="12" {st(WOOD_L)}/>' + line("M360,760 L360,950 M1140,760 L1140,950", 26, WOOD_D))
    o.append(A(C.zilant("joy", chest=False, hat=MILK), 720, 870, 1.65, rot=-90))
    o.append(A(C.abi("angry", "venik"), 1260, 950, 1.4))
    for (lx, ly, a) in ((1000, 420, 20), (930, 360, -40), (1080, 330, 60), (880, 480, 10), (980, 540, -70), (820, 300, 30)):
        o.append(f'<path d="M0,-18 Q14,0 0,18 Q-14,0 0,-18Z" transform="translate({lx},{ly}) rotate({a})" {st("#5aa04a", 4)}/>')
    o.append(line("M1060,230 q-60,60 -40,160 M1120,240 q-40,80 -10,170", 8))
    o.append(f'<rect x="80" y="760" width="200" height="190" rx="14" {st("#7a3a2a")}/>' + "".join(f'<circle cx="{110+k*45}" cy="760" r="26" {st("#ff5a2a", 5)}/>' for k in range(4)))
    o.append(A(C.kuzak(("shout", "joy", "shout"), "hold", hat=MILK), 260, 760, 0.55))
    o.append(puff(250, 560, 150, "#ffffff", 0.9) + puff(420, 420, 130, "#ffffff", 0.85))
    o.append(bubble(560, 330, "Эссе!", (650, 560), 70, shout=True, tr="Жарко!"))
    o.append(bubble(1420, 300, "Тагын!", (1330, 460), 60, tr="Ещё!"))
    return "".join(o)


def g_chakchak_everest(v):
    o = [C.chakchak(800, 950, 9.5)]
    o.append(line("M800,330 L800,140", 10, WOOD_D) + f'<path d="M800,140 L940,170 L800,210Z" {st(GREEN)}/>' + tulip(850, 186, 1.2, RED, GOLD))
    o.append(A(C.kuzak(("joy", "joy", "wink"), "up"), 720, 350, 0.7))
    o.append(line("M800,340 Q640,560 480,700", 6, "#c48a3a"))
    o.append(A(C.kuzak(("worried", "angry", "worried"), "hold", hat=RED), 560, 700, 0.6, rot=35) + ice_axe(600, 600, 1.0, 30))
    o.append(A(C.kuzak(("shock", "shock", "shock"), "up", hat="#1d5fa8"), 380, 920, 0.6, rot=-30))
    o.append(honey("M300,950 Q330,780 480,760 Q560,800 600,950Z"))
    o.append(A(C.zilant("love", chest=False), 1330, 950, 1.1))
    o.append(f'<path d="M1300,640 Q1220,700 1150,820 Q1140,850 1170,850 Q1220,760 1310,680Z" fill="#f06b6b" stroke="{INK}" stroke-width="6"/>')
    o.append(bubble(500, 160, "Әйдә!", (690, 260), 64, tr="Вперёд!"))
    return "".join(o)


def g_oom(v):
    o = [A(C.abi("angry", "push"), 380, 950, 1.45)]
    for k in range(5):
        o.append(f'<ellipse cx="120" cy="{940-k*34}" rx="110" ry="18" {st(MILK, 6)}/>')
    o.append(C.balesh(120, 790, 1.2))
    o.append(line("M1100,950 L1100,700", 6, INK))
    o.append(A(C.kuzak(("stuffed", "dizzy", "stuffed"), "shrug", stuffed=True), 1100, 760, 2.0, rot=8))
    o.append(C.balesh(860, 520, 1.5))
    o.append(peas_flying(1150, 300, 8))
    o.append(burst(1300, 170, 170, GOLD_L, 16, "OOMKilled", 52))
    o.append(bubble(420, 160, "Тагын бер кисәк!", (470, 360), 50, tr="Ещё кусочек!"))
    o.append(bubble(1460, 520, "Җитте!", (1340, 560), 48, shout=True, tr="Хватит!"))
    return "".join(o)


def g_samovar_lb(v):
    o = [A(C.samovar("joy", boiling=True), 430, 950, 2.0)]
    rnd = random.Random(7)
    taps = 12
    for i in range(taps):
        a = -150 + i * 22
        sx_, sy_ = 430 + math.cos(math.radians(a)) * 300, 560 + math.sin(math.radians(a)) * 260
        if i in (2, 3, 4, 5):
            px = 780 + (i - 2) * 200
            o.append(f'<path d="M{sx_:.0f},{sy_:.0f} Q{(sx_+px)/2:.0f},{sy_-200:.0f} {px},{850}" fill="none" stroke="#c48a52" stroke-width="14" stroke-linecap="round"/>')
        else:
            ex, ey = sx_ + math.cos(math.radians(a)) * 260, sy_ + math.sin(math.radians(a)) * 260
            o.append(f'<path d="M{sx_:.0f},{sy_:.0f} Q{(sx_+ex)/2+rnd.uniform(-40,40):.0f},{(sy_+ey)/2-80:.0f} {ex:.0f},{ey:.0f}" fill="none" stroke="#c48a52" stroke-width="12" stroke-linecap="round"/>')
        o.append(f'<circle cx="{sx_:.0f}" cy="{sy_:.0f}" r="14" {st(GOLD_D, 5)}/>')
    o.append(line("M430,300 L430,0", 16, "#c48a52") + drops(430, 60, 5, 1.2, "#c48a52"))
    for i in range(4):
        px = 780 + i * 200
        o.append(A(C.kuzak(("tea", "joy", "happy") if i < 3 else ("shock", "shock", "cry"), "hold"), px, 950, 0.62))
        o.append(C.piala(px, 900, 1.1))
    o.append(drops(1400, 770, 3) + f'<ellipse cx="1420" cy="944" rx="90" ry="14" fill="#c48a52" stroke="{INK}" stroke-width="5"/>')
    if v.get("photobomb") == "samovar":
        o.append(f'<g transform="translate(300,-60) scale(0.7)">{C.chuvash_man("derp", "peek")}</g>')
        o.append(f'<path d="M300,250 Q430,226 560,250 L560,280 L300,280Z" {st(MILK)}/>')
    o.append(bubble(1200, 160, "Чәй җитәрлек!", (1000, 330), 52, tr="Чая хватит всем!"))
    return "".join(o)


def g_wakeup(v):
    o = [bed(620, 950, 900), blanket(620, 950, 900)]
    # window smashed, kuzak flying out
    o.append(f'<rect x="1180" y="120" width="300" height="340" {st("#8fc8ee", 10)}/>' + line("M1180,120 L1330,300 L1480,140 M1330,300 L1250,460 M1330,300 L1480,380", 6, "#ffffff"))
    o.append(A(C.kuzak(("shock", "shock", "shock"), "up", hat=RED), 1180, 640, 1.0, rot=50))
    o.append(speed(1000, 560, 200, 260, 5, 30))
    o.append(f'<g transform="rotate(-25 1000 400)"><path d="M900,330 L1120,300 L1140,420 L920,450Z" {st(RED_D)}/></g>')
    o.append(tiubeteika(1450, 80, 110, RED, tilt=60))
    o.append(A(C.atach(crow=True), 470, 760, 1.25, flip=True))
    for r in (90, 160, 230, 300):
        o.append(line(f"M{640+r*0.3},{430-r} A{r},{r} 0 0,1 {640+r*0.3},{430+r}", 8))
    o.append(bubble(330, 150, "Дежурный, тор!", (440, 330), 56, shout=True, tr="Дежурный, вставай!"))
    return "".join(o)


def g_quorum_court(v):
    o = [court_bench(80, 950, 820)]
    o.append(A(C.echpochmak(("angry", "smug", "worried"), vote=(("ӘЙЕ", GREEN), ("ӘЙЕ", GREEN), ("ЮК", RED))), 490, 700, 1.35))
    o.append(tiubeteika(490, 330, 110, INK, tilt=0))
    o.append(dock(1050, 950, 380))
    o.append(A(C.kuzak(("worried", "cry", "worried"), "rest"), 1240, 900, 0.85))
    o.append(A(C.zilant("smug", chest=False), 1500, 950, 0.8))
    o.append(gavel(950, 560, 1.4, -40) + burst(890, 640, 60, "#ffffff", 10))
    o.append(burst(790, 190, 190, GOLD_L, 16, "2:1", 150, label_fill=INK))
    o.append(bubble(1250, 260, "Гаепле!", (1080, 470), 56, shout=True, tr="Виновен!"))
    return "".join(o)


def g_sandyk_guard(v):
    o = [A(C.zilant_head("angry", "roar"), 900, 760, 2.4)]
    flame = "M900,620 C980,700 1100,720 1250,780 C1180,800 1220,840 1290,880 C1150,880 1040,850 950,760Z"
    o.append(f'<path d="{flame}" {st("#ff6a1a", 7)}/>')
    o.append(C.sandyk(930, 950, 540, 200))
    o.append(A(C.kuzak(("shock", "shock", "shock"), "up"), 1340, 930, 0.85, rot=18) + fire(1340, 560, 0.6))
    o.append(speed(1440, 700, -10, 140, 4, 26))
    o.append(bubble(330, 200, "Юк!", (560, 400), 90, shout=True, tr="Нет!"))
    return "".join(o)


def g_alert_storm(v):
    rnd = random.Random(11)
    o = []
    for k in range(18):
        px, py = rnd.uniform(80, 1500), rnd.uniform(40, 600)
        o.append(phone(px, py, rnd.uniform(0.8, 1.2), rnd.uniform(-60, 60)) + speed(px, py - 70, -90 + rnd.uniform(-10, 10), 80, 2, 16, INK, 4))
    for k in range(12):
        px, py = 480 + rnd.uniform(-260, 260), 950 - rnd.uniform(0, 160)
        o.append(phone(px, py, 1.1, rnd.uniform(-80, 80)))
    o.append(C.kazan(520, 950, 1.7, fire=False) + f'<g transform="rotate(180 520 790)"></g>')
    o.append(A(C.kuzak(("worried", "shock", "worried"), "rest"), 540, 980, 0.5))
    o.append(A(C.abi("happy", "push"), 1270, 950, 1.3, flip=True) + phone(1020, 690, 1.6, -20))
    o.append(burst(1450, 160, 100, RED, 14, "47", 80, label_fill="#ffffff"))
    o.append(bubble(1250, 380, "Әниеңә җавап бир!", (1240, 520), 46, tr="Ответь маме!"))
    return "".join(o)


def g_kystybyi(v):
    o = [A(C.abi("happy", "push"), 330, 950, 1.35)]
    o.append(rack(700, 950, 300, 680))
    o.append(f'<path d="M660,950 Q600,560 850,300 Q1080,560 1040,950Z" {st("#f0c27a")}/>' + line("M690,700 Q850,620 1020,720 M680,830 Q850,760 1030,850", 7, "#c48a3a"))
    o.append(f'<rect x="760" y="420" width="180" height="120" rx="14" fill="#2b3440" stroke="{INK}" stroke-width="6"/>' + C.face(850, 480, 1.3, "tea", gap=26))
    o.append(tiubeteika(850, 330, 190, GREEN_D, tilt=-6))
    o.append(A(C.kuzak(("smug", "happy", "smug"), "rest"), 1320, 950, 0.75))
    o.append(f'<path d="M1240,950 Q1220,740 1320,680 Q1420,700 1410,950Z" {st("#f0c27a")}/>')
    o.append(line("M1040,800 Q1140,760 1240,800", 10, INK) + line("M1040,800 Q1140,760 1240,800", 5, GOLD_L))
    o.append(bubble(380, 200, "Җылы булсын!", (420, 420), 54, tr="Чтобы было тепло!"))
    return "".join(o)


def g_old_newyear(v):
    o = [A(C.kysh_babai("joy", bag=False), 520, 950, 1.35, rot=-10)]
    o.append(f'<g transform="rotate(160 720 420)"><path d="M640,330 Q720,300 800,330 Q840,450 720,470 Q600,450 640,330Z" {st("#b8322a")}/></g>')
    for i, (gx, gy_) in enumerate(((760, 560), (820, 690), (700, 760), (880, 840), (960, 600))):
        o.append(gift(gx, gy_, 1.3, (RED, GREEN, GOLD, "#1d5fa8", RED)[i], rot=i * 30))
        o.append(f'<g transform="translate({gx+20},{gy_-40}) rotate({i*30})"><rect x="-30" y="-14" width="60" height="26" rx="6" {st("#ffffff", 3)}/>'
                 f'<text x="0" y="6" font-family="{fonts.MONO}" font-weight="bold" font-size="16" text-anchor="middle" fill="{RED}">патч</text></g>')
    o.append(A(C.kar_kyzy("worried"), 1300, 950, 1.25, rot=8))
    o.append(limb("M1320,640 Q1290,560 1290,520", 18, "#9fd3ef"))
    o.append(A(C.kuzak(("worried", "shock", "worried"), "shrug"), 1060, 950, 0.75))
    o.append(bubble(330, 180, "Тагын бер тапкыр!", (470, 360), 46, tr="Ещё разок!"))
    o.append(bubble(1080, 440, "Тагын?", (1060, 610), 50, tr="Опять?"))
    return "".join(o)


def g_hallway(v):
    o = [clock(1180, 230, 110, 200)]
    o.append(A(C.kuzak(("sleepy", "worried", "sleepy"), "point", hat="#7a4a22"), 1260, 950, 1.1))
    for (cx_, cy_, r_) in ((1340, 560, 130), (760, 420, 90), (330, 640, 100), (1080, 820, 80)):
        o.append(cobweb(cx_, cy_, r_))
    o.append(A(C.abi("happy", "offer"), 680, 950, 1.35))
    o.append(A(C.zilant("sleepy", chest=False), 220, 950, 0.95, rot=-8) + zzz(300, 380, 1.0))
    for k, (px, py, n) in enumerate(((880, 120, "фев"), (960, 210, "мар"), (1020, 90, "апр"), (820, 230, "май"))):
        o.append(f'<g transform="translate({px},{py}) rotate({k*25-20})"><rect x="-34" y="-38" width="68" height="76" rx="4" {st(MILK, 4)}/>'
                 f'<text x="0" y="12" font-family="{fonts.HEAD}" font-weight="bold" font-size="28" text-anchor="middle" fill="{RED}">{n}</text></g>')
    o.append(bubble(1450, 430, "Ну всё,\nпошли!", (1330, 560), 44))
    o.append(bubble(560, 220, "Чәй эчеп кит!", (640, 390), 50, tr="Попей чаю на дорожку!"))
    return "".join(o)


def g_liveness(v):
    o = [rack(640, 950, 320, 720)]
    o.append(f'<circle cx="800" cy="560" r="44" {st(PEA, 6)}/>' + C.face(800, 564, 0.9, "worried", gap=14) + drops(800, 500, 2))
    # Äbi from everywhere: vent, floor hatch, rack slot, ceiling
    o.append(f'<rect x="120" y="120" width="260" height="120" rx="8" {st("#4a5566")}/>' + A(C.abi("happy", "hips"), 250, 420, 0.75, rot=180))
    o.append(f'<rect x="1100" y="900" width="320" height="50" rx="8" {st("#1a2028")}/>' + A(C.abi("joy", "hips"), 1260, 1150, 0.9))
    o.append(A(C.abi("smug", "hips"), 1420, 700, 0.7, rot=-70))
    o.append(f'<circle cx="800" cy="300" r="70" {st(SKIN)}/>' + C.face(800, 300, 1.1, "happy", gap=18))
    o.append(bubble(500, 420, "Ашадыңмы?", (690, 330), 40, tr="Ты поел?"))
    o.append(bubble(1250, 420, "Ашадыңмы?", (1330, 600), 44, tr="Ты поел?"))
    o.append(bubble(1000, 720, "Ашадыңмы?", (1180, 880), 36))
    o.append(label(1460, 130, "10 s", 70, GOLD_L, family=fonts.MONO))
    return "".join(o)


def g_banya_jump(v):
    o = [banya_hut(40, 950, 520)]
    o.append(f'<path d="M1180,0 Q1120,300 1160,600 Q1240,700 1320,600 Q1360,300 1300,0Z" fill="#ffffff" opacity="0.85"/>')
    o.append(f'<path d="M980,950 Q1060,760 1240,700 Q1420,760 1600,950Z" fill="#ffffff" stroke="#c7d9ea" stroke-width="8"/>')
    o.append(f'<ellipse cx="1250" cy="930" rx="220" ry="50" fill="#5a3a20" stroke="{INK}" stroke-width="7"/>')
    o.append(A(C.zilant("joy", chest=False, hat=MILK), 1250, 960, 1.25))
    for k in range(4):
        o.append(line(f"M{1110+k*90},680 q-20,-40 0,-80 q20,-40 0,-80", 10, "#ffffff"))
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up", hat=MILK), 620, 620, 0.85, rot=25) + speed(500, 600, 200, 200, 4, 28, "#ffffff", 9))
    o.append(A(C.kuzak(("dizzy", "dizzy", "dizzy"), "up", hat=RED), 900, 980, 0.8, rot=180))
    o.append(f'<path d="M760,950 Q840,830 920,840 Q1000,830 1060,950Z" fill="#ffffff" stroke="#c7d9ea" stroke-width="8"/>')
    o.append(bubble(700, 180, "Әйдә!", (660, 420), 66, shout=True, tr="Давай!"))
    return "".join(o)


def g_shurale_tickle(v):
    o = [rack_hat(700, 950, 380, 700, faces="laugh", seed=5, shake=4, face_expr="joy")]
    o.append(A(C.shurale("smug", "tickle"), 460, 950, 1.5, flip=True))
    for k, (dx, dy, a) in enumerate(((1200, 300, 20), (1320, 420, -30), (1150, 560, 50))):
        o.append(f'<g transform="translate({dx},{dy}) rotate({a})"><rect x="-50" y="-16" width="100" height="32" rx="6" {st("#3b4655", 5)}/><circle cx="34" cy="0" r="5" fill="#4cff8a"/></g>'
                 + speed(dx - 60, dy, 200, 80, 2, 16, INK, 4))
    o.append(A(C.zilant("shock", chest=True), 1430, 950, 0.8))
    for k, (hx, hy) in enumerate(((1080, 220), (640, 250), (1120, 680))):
        o.append(label(hx, hy, "ха-ха", 44, GOLD_L, rot=k * 12 - 12))
    o.append(bubble(320, 160, "Кытык-кытык!", (430, 380), 50, tr="Щекотка!"))
    return "".join(o)


def g_deadlock(v):
    o = [honey("M260,950 Q200,640 460,560 Q720,640 660,950Z")]
    o.append(A(C.kuzak(("worried", "angry", "worried"), "hug"), 380, 950, 0.95, rot=-12))
    o.append(A(C.kuzak(("angry", "worried", "shock"), "hug", hat=RED), 560, 950, 0.95, rot=12, flip=True))
    for x in (320, 440, 540, 620):
        o.append(line(f"M{x},640 q10,60 -6,130", 7, "#f2b632"))
    o.append(line("M640,700 L1600,620", 10, "#c48a3a"))
    o.append(A(C.echpochmak(("angry", "shout", "angry")), 880, 950, 0.85, rot=-18))
    o.append(A(C.zilant("angry", chest=False), 1130, 950, 0.9, rot=-18))
    o.append(A(C.abi("angry", "push"), 1400, 950, 1.0, rot=-18, flip=True))
    o.append(speed(1560, 700, 0, 80, 3, 24))
    o.append(bubble(470, 230, "Җибәр!", (460, 470), 64, shout=True, tr="Отпусти!"))
    return "".join(o)


def g_abi_cavalry(v):
    o = [A(C.atach(crow=True), 560, 980, 2.2, flip=True)]
    o.append(A(C.abi("angry", "pin"), 450, 650, 0.95, rot=-8))
    o.append(speed(260, 600, 180, 220, 5, 34) + "".join(puff(220 + k * 90, 900, 50 + k * 10, "#ffffff", 0.9) for k in range(3)))
    o.append(A(C.kuzak(("shock", "shock", "shock"), "up", hat="none" if False else GREEN), 1330, 950, 0.95, rot=10))
    o.append(f'<path d="M1240,520 q40,-40 90,-10" stroke="{INK}" stroke-width="5" fill="none"/>')
    o.append(speed(1460, 700, 0, 140, 4, 26))
    o.append(bubble(1000, 180, "Түбәтәең кайда?!", (800, 340), 50, shout=True, tr="Где твоя тюбетейка?!"))
    return "".join(o)


def g_tower(v):
    o = [tower(1100, 950, 1.0, lean=8)]
    for i, x in enumerate((730, 860, 980)):
        o.append(A(C.kuzak(("angry", "shout", "angry"), "point", hat=(GREEN_D, RED, "#1d5fa8")[i]), x, 950, 0.75, rot=25))
    o.append(speed(600, 760, 180, 120, 3, 26))
    o.append(A(C.shurale("wink", "sneak"), 1440, 950, 1.0, rot=-15, flip=True))
    if v.get("photobomb") == "spire":
        o.append(A(C.chuvash_man("derp", "wave"), 1210, 180, 0.42, rot=8))
    o.append(bubble(450, 220, "Әйдә!", (740, 520), 66, shout=True, tr="Давай!"))
    return "".join(o)


def g_secrets(v):
    o = [A(C.su_anasy("smug", combing=True), 520, 980, 1.6)]
    rnd = random.Random(21)
    for k in range(8):
        sx_, sy_ = 760 + k * 90 + rnd.uniform(-20, 20), 520 - k * 55 + rnd.uniform(-30, 30)
        o.append(scroll(sx_, sy_, 1.0 + k * 0.05, rot=rnd.uniform(-30, 30)) + line(f"M{sx_-60},{sy_+40} q-30,20 -60,10", 4, "#ffffff"))
    o.append(A(C.zilant_head("joy", "open"), 1150, 300, 0.7, rot=-10))
    o.append(A(C.kuzak(("shock", "shout", "shock"), "up"), 1400, 900, 0.85, rot=20) + net(1360, 640, 1470, 390))
    o.append(bubble(1350, 170, "Тот!", (1420, 330), 60, shout=True, tr="Лови!"))
    return "".join(o)


def g_kolga(v):
    o = [sun_rays(1360, 220, 110, 20)]
    o.append(kolga(820, 950, 220))
    o.append(A(C.atach(crow=True), 830, 230, 0.8))
    o.append(A(C.kuzak(("shock", "shout", "dizzy"), "up"), 870, 690, 0.75, rot=-30) + speed(860, 540, -90, 140, 3, 24) + soap_bubbles(860, 620, 12))
    for i, (x, y) in enumerate(((420, 950), (560, 950), (490, 760))):
        o.append(A(C.kuzak(("worried", "joy", "worried"), "up", hat=(GREEN_D, RED, "#1d5fa8")[i]), x, y, 0.62))
    o.append(A(C.kuzak(("dizzy", "dizzy", "dizzy"), "shrug", hat=RED), 1100, 950, 0.65, rot=80))
    o.append(bubble(380, 180, "Кикрикүк!", (700, 210), 56, shout=True, tr="Кукареку!"))
    return "".join(o)


def g_kysh_hammock(v):
    o = [line("M300,480 L300,950 M1100,480 L1100,950", 40, INK) + line("M300,480 L300,950 M1100,480 L1100,950", 28, WOOD_D), hammock(300, 1100, 480)]
    o.append(A(C.kysh_babai("sleepy", bag=False), 700, 800, 1.35, rot=-80) + zzz(860, 330, 1.2))
    o.append(walking_sack(1350, 950, 1.3))
    o.append(speed(1500, 820, 0, 100, 3, 24))
    o.append(bubble(1350, 230, "Ш-ш-ш!", (1340, 420), 56, tr="Тсс!"))
    return "".join(o)


def g_skating(v):
    o = [A(C.kar_kyzy("joy"), 460, 930, 1.7, rot=-10)]
    o.append(line("M200,940 Q460,860 720,930", 6, "#ffffff") + sparkles(16, (260, 250, 700, 900), 24, ("#ffffff", "#bfe6ff", GOLD_L), 10, 26))
    o.append(f'<ellipse cx="1000" cy="940" rx="170" ry="34" fill="#2a6fa8" stroke="{INK}" stroke-width="7"/>')
    o.append(line("M830,930 L780,880 M1170,930 L1230,890 M900,960 L860,990", 6, "#ffffff"))
    o.append(A(C.kuzak(("dizzy", "dizzy", "dizzy"), "up"), 980, 1150, 0.9, rot=180))
    o.append(f'<path d="M840,950 Q1000,900 1160,950 L1160,1000 L840,1000Z" fill="#cfe6f5"/>')
    o.append(f'<g transform="translate(1060,760) scale(0.55)">{C.su_anasy("smug", combing=False)}</g>')
    o.append(A(C.atach(), 1460, 950, 0.75, flip=True) + scorecard(1330, 720, "0", "#ffb3b3"))
    return "".join(o)


def g_meatless(v):
    o = [A(C.echpochmak(("cry", "cry", "cry")), 720, 900, 1.7)]
    o.append(tears(600, 480, -1, 1.2) + tears(840, 480, 1, 1.2))
    o.append(f'<ellipse cx="760" cy="950" rx="680" ry="46" fill="#7fd3ff" stroke="{INK}" stroke-width="6"/>')
    o.append(C.piala(1250, 965, 1.6) + A(C.kuzak(("worried", "cry", "worried"), "hold"), 1250, 915, 0.42))
    o.append(A(C.abi("worried", "hips"), 260, 950, 1.2) + magnifier(580, 420, 1.3, -20))
    o.append(bubble(300, 220, "Ит кайда?", (330, 430), 58, tr="Где мясо?"))
    return "".join(o)


def g_koresh(v):
    o = [rack_hat(80, 950, 200, 360, seed=26, hat=GREEN_D, face_expr="shock")]
    o.append(A(C.koreshche("shout", "kamzol", GREEN_D, RED), 600, 900, 1.6, rot=14))
    o.append(A(C.koreshche("grin", "shirt", RED, GOLD), 1080, 900, 1.6, rot=-14, flip=True))
    o.append(buttons_flying(840, 300, 26, 4, 700))
    o.append(coin_carpet(0, 1600, 950, 260))
    o.append(A(C.samovar("shock"), 1460, 960, 0.85))
    o.append(bubble(330, 120, "Ресурс минеке!", (460, 280), 46, shout=True, tr="Ресурс мой!"))
    o.append(bubble(1300, 120, "Юк, минеке!", (1160, 280), 46, shout=True, tr="Нет, мой!"))
    return "".join(o)


def g_neighbour_pod(v):
    o = [rack(500, 950, 620, 860)]
    for k in range(4):
        y = 120 + k * 200
        o.append(f'<rect x="530" y="{y}" width="560" height="180" rx="8" fill="#1a2028" stroke="{INK}" stroke-width="6"/>')
        o.append(f'<g transform="translate({560 + (k % 2) * 200},{y - 20}) scale(0.5)">{C.chuvash_man(("derp", "grin", "derp", "grin")[k], "sit")}</g>')
        o.append(f'<g transform="translate({860 - (k % 2) * 200},{y - 20}) scale(0.5)">{C.chuvash_man(("grin", "derp", "grin", "derp")[k], "sit")}</g>')
    o.append(f'<path d="M1120,100 L1260,160 L1260,890 L1120,950Z" {st("#3b4655")}/>')
    o.append(A(C.kuzak(("shock", "shock", "shock"), "shrug"), 1440, 950, 0.95))
    o.append(bubble(290, 200, "Мин дә кузак!", (560, 260), 48, tr="Я тоже под!"))
    o.append(bubble(1430, 360, "Кем бу?!", (1420, 520), 50, shout=True, tr="Кто это?!"))
    return "".join(o)


def g_logs(v):
    o = [A(C.samovar("joy", boiling=True), 1240, 640, 1.5, rot=-10) + rocket_flame(1220, 650, 1.4)]
    o.append(speed(1230, 900, 90, 120, 4, 30) + puff(1150, 930, 80, "#ffffff", 0.9) + puff(1330, 930, 70, "#ffffff", 0.9))
    for k in range(6):
        o.append(log_scroll(260 + (k % 3) * 40, 930 - k * 48, 1.2, rot=(k % 2) * 6 - 3))
    o.append(A(C.kuzak(("angry", "shout", "angry"), "up"), 640, 950, 0.95) + axe(700, 470, 1.6, -30))
    o.append(log_scroll(560, 900, 1.1, 30) + log_scroll(760, 900, 1.1, -30) + burst(660, 880, 70, "#ffffff", 10))
    o.append(A(C.shurale("joy", "sneak"), 960, 950, 0.9))
    o.append(bubble(1440, 150, "Рәхмәт!", (1320, 300), 56, tr="Спасибо!"))
    return "".join(o)


def g_kystau(v):
    o = [catapult(260, 950)]
    o.append(A(C.abi("angry", "hips"), 160, 950, 1.15))
    for i, (px, py, r) in enumerate(((680, 430, 20), (870, 360, 40), (1050, 380, 60))):
        o.append(f'<g transform="translate({px},{py}) rotate({r}) scale(0.32) translate(-200,-250)">{C.echpochmak("joy")}</g>')
    o.append(line("M560,560 Q820,220 1150,420", 7, INK, 'stroke-dasharray="20 16"'))
    o.append(A(C.kuzak(("stuffed", "shock", "stuffed"), "shrug", stuffed=True), 1260, 950, 1.3))
    for k in range(14):
        o.append(f'<ellipse cx="1500" cy="{940-k*30}" rx="80" ry="14" {st(MILK, 5)}/>')
    o.append(bubble(380, 230, "Тагын аша!", (260, 460), 56, tr="Ешь ещё!"))
    return "".join(o)


def g_kitten_throne(v):
    o = [C.sandyk(800, 950, 420, 180)]
    o.append(A(C.kitten("smug"), 800, 690, 1.25) + umbrella(1010, 210, 1.3, -18))
    o.append(A(C.zilant("happy", chest=False), 1080, 950, 0.85))
    o.append(sparkles(14, (600, 150, 1000, 400), 30, (GOLD, GOLD_L, "#ffffff"), 10, 24))
    o.append(A(C.kuzak(("joy", "love", "joy"), "up"), 380, 950, 0.85) + f'<g transform="rotate(-30 470 420)">{C.venik_bundle(470, 420, 1.1)}</g>')
    o.append(A(C.puppy("angry"), 1400, 950, 0.85))
    o.append(bubble(1400, 360, "Ә мин?", (1390, 560), 52, tr="А я?"))
    o.append(bubble(380, 200, "Мияу!", (470, 400), 48, fill="#ffe3f1", tr="Мяу!"))
    return "".join(o)


def g_bye_january(v):
    o = [flying_sheet(1320, 260, 1.5, -14)]
    o.append(speed(1160, 320, 170, 220, 4, 26, "#ffffff", 9))
    o.append(f'<g transform="rotate(-10 700 700)">' + C.chakchak(700, 840, 4.2) + "</g>")
    o.append(A(C.zilant("joy", chest=False), 400, 760, 0.95, rot=-10))
    o.append(A(C.kuzak(("joy", "joy", "wink"), "wave"), 690, 620, 0.75, rot=-10))
    o.append(A(C.echpochmak(("joy", "happy", "joy")), 920, 640, 0.65, rot=-10))
    o.append(A(C.abi("joy", "offer"), 560, 680, 0.6, rot=-10))
    o.append(bubble(560, 150, "Сау бул, гыйнвар!", (700, 330), 50, tr="Прощай, январь!"))
    return "".join(o)


GAGS = {name[2:]: fn for name, fn in globals().items() if name.startswith("g_")}

from gags_feb import FEB  # noqa: E402  (February gags reuse the helpers above)
GAGS.update(FEB)


def stage(key, v=None):
    return GAGS[key](v or {})
from gags_mar import MAR  # noqa: E402
GAGS.update(MAR)
for _m in ("gags_apr", "gags_may", "gags_jun", "gags_jul", "gags_aug", "gags_sep", "gags_oct", "gags_nov", "gags_dec"):
    try:
        GAGS.update(__import__(_m).GAGS_MONTH)
    except ModuleNotFoundError as _e:
        if _e.name != _m:
            raise
