"""Character library. Each function returns an SVG <g> in a 400x400 box.

Ground line is y=390, horizontal centre x=200. Characters take a pose and an
expression (or a tuple of expressions) and optional props, so the scene
grammar can combine them.
"""

from kit import *  # noqa: F401,F403
from kit import (GREEN, GREEN_D, GREEN_M, GOLD, GOLD_D, GOLD_L, RED, RED_D, MILK, INK,
                 SKIN, SKIN_S, PEA, PEA_S, PEA_L, WOOD, WOOD_D, WOOD_L, SILVER, SILVER_D,
                 OW, st, line, limb, face, tiubeteika, tulip, tamga, steam, star4)


def flip(svg, on=True):
    return f'<g transform="translate(400,0) scale(-1,1)">{svg}</g>' if on else svg


# ---------------------------------------------------------------------------
# props
# ---------------------------------------------------------------------------

def ichigi(x, y, s=1.0, color=RED, facing=1):
    """Ichigi boot; (x, y) = sole centre. facing=+1 toe to the right."""
    f = facing
    d = (f"M{x-14*s*f},{y-34*s} L{x+8*s*f},{y-34*s} L{x+10*s*f},{y-10*s} "
         f"Q{x+26*s*f},{y-8*s} {x+34*s*f},{y-18*s} Q{x+34*s*f},{y} {x+16*s*f},{y} "
         f"L{x-16*s*f},{y} Q{x-18*s*f},{y-16*s} {x-14*s*f},{y-34*s}Z")
    return (f'<path d="{d}" {st(color, 6*s)}/>'
            + line(f"M{x-12*s*f},{y-26*s} Q{x-2*s*f},{y-16*s} {x+8*s*f},{y-26*s}", 3 * s, GOLD)
            + f'<circle cx="{x-2*s*f}" cy="{y-12*s}" r="{3.5*s}" fill="{GOLD}"/>')


def balesh(x, y, s=1.0):
    """Bälesh: tall domed pie with a little top knob. (x, y) = bottom centre."""
    return (f'<path d="M{x-46*s},{y} Q{x-50*s},{y-48*s} {x},{y-62*s} Q{x+50*s},{y-48*s} {x+46*s},{y}Z" {st("#d8902f", 6*s)}/>'
            + line(f"M{x-36*s},{y-16*s} q{12*s},{-8*s} {24*s},0 q{12*s},{8*s} {24*s},0 q{12*s},{-8*s} {24*s},0", 3.5 * s, "#a8611a")
            + f'<ellipse cx="{x-18*s}" cy="{y-40*s}" rx="{10*s}" ry="{5*s}" fill="#f6c46f" opacity="0.8" transform="rotate(-25 {x-18*s} {y-40*s})"/>'
            + f'<circle cx="{x}" cy="{y-64*s}" r="{8*s}" {st("#c7781f", 5*s)}/>')


def venik_bundle(x, y, s=1.0):
    """Birch bath broom held by the handle at (x, y), leaves pointing up."""
    o = [line(f"M{x},{y+30*s} L{x},{y-30*s}", 14 * s, INK), line(f"M{x},{y+30*s} L{x},{y-30*s}", 8 * s, WOOD_D)]
    for dx, col in ((-40, "#4a8a3c"), (40, "#4a8a3c"), (-18, "#5aa04a"), (18, "#5aa04a"), (0, "#68b354")):
        o.append(f'<path d="M{x},{y-24*s} Q{x+dx*s-30*s},{y-90*s} {x+dx*1.2*s},{y-150*s} Q{x+dx*s+30*s},{y-90*s} {x},{y-24*s}Z" {st(col, 5*s)}/>')
    o.append(f'<rect x="{x-12*s}" y="{y-36*s}" width="{24*s}" height="{16*s}" rx="5" {st(RED, 4*s)}/>')
    return "".join(o)


def rolling_pin(x1, y1, x2, y2, s=1.0):
    return (line(f"M{x1},{y1} L{x2},{y2}", 30 * s, INK) + line(f"M{x1},{y1} L{x2},{y2}", 20 * s, WOOD_L)
            + line(f"M{x1+(x2-x1)*0.18},{y1+(y2-y1)*0.18} L{x1+(x2-x1)*0.82},{y1+(y2-y1)*0.82}", 4 * s, "#e8b77c"))


def chakchak(x, y, s=1.0):
    """A heap of chak-chak (fried dough in honey). (x, y) = bottom centre."""
    o = [f'<path d="M{x-60*s},{y} Q{x-58*s},{y-30*s} {x},{y-62*s} Q{x+58*s},{y-30*s} {x+60*s},{y}Z" {st("#e8a83a", 6*s)}/>']
    import random
    rnd = random.Random(7)
    for _ in range(22):
        px = x + rnd.uniform(-46, 46) * s
        py = y - rnd.uniform(6, 50) * s
        if abs(px - x) / s > 56 - (y - py) / s * 0.9:
            continue
        o.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{7*s}" ry="{4*s}" fill="#f7cd6a" stroke="#a8611a" stroke-width="{2*s}" transform="rotate({rnd.uniform(-40,40):.0f} {px:.1f} {py:.1f})"/>')
    o.append(f'<path d="M{x-30*s},{y-40*s} Q{x-10*s},{y-56*s} {x+8*s},{y-52*s}" fill="none" stroke="#fff6c8" stroke-width="{5*s}" stroke-linecap="round" opacity="0.8"/>')
    o.append(f'<ellipse cx="{x}" cy="{y+2*s}" rx="{76*s}" ry="{12*s}" {st(MILK, 5*s)}/>')
    return "".join(o)


def katyk(x, y, s=1.0):
    """Jar of katyk. (x, y) = bottom centre."""
    return (f'<path d="M{x-30*s},{y} L{x-34*s},{y-60*s} Q{x},{y-68*s} {x+34*s},{y-60*s} L{x+30*s},{y}Z" {st("#fffdf6", 6*s)}/>'
            + f'<path d="M{x-38*s},{y-58*s} Q{x},{y-90*s} {x+38*s},{y-58*s} Q{x},{y-50*s} {x-38*s},{y-58*s}Z" {st(RED, 5*s)}/>'
            + line(f"M{x-34*s},{y-60*s} Q{x},{y-48*s} {x+34*s},{y-60*s}", 4 * s, GOLD)
            + f'<rect x="{x-22*s}" y="{y-42*s}" width="{44*s}" height="{24*s}" rx="{4*s}" fill="{GREEN}" stroke="{INK}" stroke-width="{3*s}"/>'
            + tulip(x, y - 28 * s, 0.6 * s, GOLD_L, GOLD, 1))


def piala(x, y, s=1.0, tea=True):
    """Tea bowl with a gold rim. (x, y) = bottom centre."""
    o = (f'<path d="M{x-28*s},{y-30*s} Q{x-26*s},{y} {x},{y} Q{x+26*s},{y} {x+28*s},{y-30*s}Z" {st(MILK, 5*s)}/>'
         + line(f"M{x-24*s},{y-18*s} Q{x},{y-10*s} {x+24*s},{y-18*s}", 4 * s, RED)
         + f'<ellipse cx="{x}" cy="{y-30*s}" rx="{28*s}" ry="{6*s}" fill="{"#c48a52" if tea else MILK}" stroke="{INK}" stroke-width="{4*s}"/>')
    return o


def sandyk(x, y, w=230, h=120, s=1.0):
    """Dowry chest (etcd). (x, y) = bottom centre."""
    x0, x1 = x - w / 2, x + w / 2
    yt = y - h
    lid = yt - 34
    o = [f'<rect x="{x0}" y="{yt}" width="{w}" height="{h}" rx="8" {st("#b8322a", OW)}/>',
         f'<path d="M{x0-6},{yt+4} L{x0},{lid+10} Q{x},{lid-22} {x1},{lid+10} L{x1+6},{yt+4}Z" {st("#c9443a", OW)}/>']
    for k in (0.18, 0.82):
        bx = x0 + w * k
        o.append(f'<path d="M{bx-10},{y-2} L{bx-10},{yt+2} L{bx-12},{lid+8} L{bx+12},{lid+8} L{bx+10},{yt+2} L{bx+10},{y-2}Z" {st(GOLD, 5)}/>')
        for yy in (yt + 20, yt + 60, y - 18):
            o.append(f'<circle cx="{bx}" cy="{yy}" r="3.5" fill="{GOLD_D}"/>')
    o.append(f'<rect x="{x0+4}" y="{yt-6}" width="{w-8}" height="12" rx="4" {st(GOLD, 5)}/>')
    o.append(f'<path d="M{x-18},{yt+8} h36 v30 q-18,14 -36,0Z" {st(GOLD_L, 5)}/>')
    o.append(f'<circle cx="{x}" cy="{yt+22}" r="5" fill="{INK}"/><path d="M{x-2},{yt+24} h4 v8 h-4Z" fill="{INK}"/>')
    o.append(tulip(x0 + w * 0.36, yt + h * 0.62, 1.4, GOLD_L, GOLD_D, 1.2))
    o.append(tulip(x0 + w * 0.64, yt + h * 0.62, 1.4, GOLD_L, GOLD_D, 1.2))
    o.append(line(f"M{x0+w*0.30},{yt+h*0.82} q{w*0.2},{-18} {w*0.4},0", 3, GOLD_L))
    return "".join(o)


def card(x, y, label, color, s=1.0, rot=0):
    """Voting card on a stick: (x, y) = handle bottom."""
    from kit import text
    return (f'<g transform="rotate({rot} {x} {y})">'
            + line(f"M{x},{y} L{x},{y-70*s}", 8 * s, WOOD_D)
            + f'<rect x="{x-44*s}" y="{y-120*s}" width="{88*s}" height="{56*s}" rx="{8*s}" {st(color, 5*s)}/>'
            + text(x, y - 80 * s, label, 30 * s, "#fff", "Rubik", "900")
            + "</g>")


# ---------------------------------------------------------------------------
# Kuzak — pea-pod pod with three pea containers
# ---------------------------------------------------------------------------

KUZAK_ARMS = {
    # name: (left hand, right hand) in the 400 box; shoulders at (112,215)/(288,215)
    "rest": ((82, 290), (318, 290)),
    "wave": ((82, 290), (338, 120)),
    "up": ((62, 110), (338, 110)),
    "hips": ((96, 250), (304, 250)),
    "hold": ((150, 262), (250, 262)),
    "point": ((82, 290), (370, 190)),
    "shrug": ((60, 180), (340, 180)),
    "hug": ((176, 250), (224, 250)),
}


def kuzak(expr=("happy", "joy", "happy"), arms="rest", hat=GREEN_D, stuffed=False,
          body=GREEN, look=(0, 0), boots=RED, legs="stand"):
    if isinstance(expr, str):
        expr = (expr, expr, expr)
    o = []
    bw = 1.18 if stuffed else 1.0  # belly scale
    cx = 200
    # legs + ichigi
    if legs == "stand":
        o.append(limb("M178,340 L172,372", 16, GREEN_M))
        o.append(limb("M222,340 L228,372", 16, GREEN_M))
        o.append(ichigi(170, 390, 0.9, boots, -1))
        o.append(ichigi(230, 390, 0.9, boots, 1))
    elif legs == "sit":
        o.append(limb("M170,338 Q150,360 132,366", 16, GREEN_M))
        o.append(limb("M230,338 Q250,360 268,366", 16, GREEN_M))
        o.append(ichigi(124, 384, 0.8, boots, -1))
        o.append(ichigi(276, 384, 0.8, boots, 1))
    elif legs == "run":
        o.append(limb("M178,340 Q150,350 140,372", 16, GREEN_M))
        o.append(limb("M222,340 Q256,346 262,330", 16, GREEN_M))
        o.append(ichigi(136, 390, 0.9, boots, -1))
        o.append(f'<g transform="rotate(-50 270 346)">{ichigi(270, 346, 0.9, boots, 1)}</g>')
    # arms (behind body)
    (lx, ly), (rx, ry) = KUZAK_ARMS[arms]
    o.append(limb(f"M118,215 Q{(118+lx)/2-12},{(215+ly)/2+6} {lx},{ly}", 15, GREEN_M))
    o.append(limb(f"M282,215 Q{(282+rx)/2+12},{(215+ry)/2+6} {rx},{ry}", 15, GREEN_M))
    hands = (f'<circle cx="{lx}" cy="{ly}" r="14" {st(GREEN_M)}/>'
             f'<circle cx="{rx}" cy="{ry}" r="14" {st(GREEN_M)}/>')
    # pod body
    sx = f"translate({cx},0) scale({bw},1) translate({-cx},0)"
    pod = ("M200,92 C292,92 304,192 294,252 C284,314 244,348 200,354 "
           "C156,348 116,314 106,252 C96,192 108,92 200,92Z")
    o.append(f'<g transform="{sx}">')
    o.append(f'<path d="{pod}" {st(body)}/>')
    o.append(f'<path d="M128,150 C120,200 124,260 150,312" fill="none" stroke="#5fb97a" stroke-width="10" stroke-linecap="round" opacity="0.6"/>')
    o.append(line("M200,352 q-8,18 -26,26", 9, INK))
    # opening
    opening = ("M200,118 C270,128 280,236 258,292 C246,322 222,336 200,338 "
               "C178,336 154,322 142,292 C120,236 130,128 200,118Z")
    o.append(f'<path d="{opening}" fill="{PEA_L}" stroke="{INK}" stroke-width="6"/>')
    o.append("</g>")
    # peas
    peas = [(200, 170, 40), (200, 238, 42), (200, 300, 36)]
    if stuffed:
        peas = [(196, 168, 44), (204, 240, 50), (198, 306, 40)]
    for i, (px, py, r) in enumerate(peas):
        o.append(f'<circle cx="{px}" cy="{py}" r="{r}" {st(PEA, 6)}/>')
        o.append(f'<ellipse cx="{px-r*0.42}" cy="{py-r*0.45}" rx="{r*0.22}" ry="{r*0.13}" fill="#fff" opacity="0.7" transform="rotate(-35 {px-r*0.42} {py-r*0.45})"/>')
        o.append(face(px, py + 4, r / 40 * 0.85, expr[i], look=look, gap=14))
    # pod rims over peas
    o.append(f'<g transform="{sx}">')
    o.append(line("M200,118 C150,126 128,200 136,262", 9, body, 'opacity="1"'))
    o.append(line("M200,118 C250,126 272,200 264,262", 9, body))
    o.append("</g>")
    if stuffed:
        # seam cracks
        for d in ("M106,230 l-14,-6 l10,-8 l-12,-8", "M296,240 l14,-4 l-10,-10 l14,-6", "M150,340 l-8,12 l10,2 l-6,12"):
            o.append(line(d, 4, INK))
        o.append(f'<circle cx="80" cy="150" r="9" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="324" cy="132" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>')
    o.append(hands)
    if hat:
        o.append(tiubeteika(200, 106, 150, hat, tilt=-6))
    return "".join(o)


# ---------------------------------------------------------------------------
# Äbi — grandma webhook with rolling pin and bälesh
# ---------------------------------------------------------------------------

def abi(expr="happy", pose="offer", scarf="#ffffff", dress=GREEN, look=(0, 0)):
    """pose: offer (holds bälesh out), pin (rolling pin raised), hips, pour."""
    o = []
    # feet: black galoshes
    for fx in (168, 232):
        o.append(f'<path d="M{fx-26},388 Q{fx-28},366 {fx},364 Q{fx+30},366 {fx+30},388Z" {st("#22262b", 6)}/>')
        o.append(f'<ellipse cx="{fx-4}" cy="{372}" rx="8" ry="3" fill="#6a737d"/>')
    # dress (bell)
    o.append(f'<path d="M140,190 Q120,300 98,374 Q200,392 302,374 Q280,300 260,190 Q200,170 140,190Z" {st(dress)}/>')
    # apron
    o.append(f'<path d="M156,232 Q150,320 142,368 Q200,380 258,368 Q250,320 244,232 Q200,222 156,232Z" {st(MILK, 6)}/>')
    o.append(line("M146,350 Q200,362 254,350", 6, RED))
    for k in range(5):
        o.append(tulip(158 + k * 21, 342, 0.55, RED, GOLD, 1))
    # arms + props
    if pose == "pin":
        o.append(limb("M150,210 Q110,240 120,286", 22, dress))
        o.append(limb("M252,206 Q300,170 300,120", 22, dress))
        o.append(rolling_pin(250, 60, 350, 150))
        o.append(f'<circle cx="300" cy="108" r="17" {st(SKIN)}/>')
        o.append(f'<circle cx="122" cy="292" r="17" {st(SKIN)}/>')
    elif pose == "offer":
        o.append(limb("M150,210 Q120,260 150,282", 22, dress))
        o.append(limb("M250,210 Q290,250 290,280", 22, dress))
        o.append(f'<ellipse cx="300" cy="282" rx="72" ry="14" {st(MILK, 6)}/>')
        o.append(balesh(300, 276, 0.95))
        o.append(f'<circle cx="252" cy="286" r="16" {st(SKIN)}/>')
        o.append(f'<circle cx="152" cy="284" r="16" {st(SKIN)}/>')
        o.append(rolling_pin(118, 300, 176, 250, 0.8))
    elif pose == "venik":
        o.append(limb("M150,210 Q110,240 120,286", 22, dress))
        o.append(limb("M252,206 Q300,170 300,120", 22, dress))
        o.append(f'<g transform="rotate(35 300 110)">{venik_bundle(300, 110, 1.0)}</g>')
        o.append(f'<circle cx="300" cy="108" r="17" {st(SKIN)}/>')
        o.append(f'<circle cx="122" cy="292" r="17" {st(SKIN)}/>')
    elif pose == "push":
        o.append(limb("M150,212 Q220,250 318,238", 22, dress))
        o.append(limb("M250,206 Q300,200 336,190", 22, dress))
        o.append(f'<circle cx="320" cy="238" r="17" {st(SKIN)}/>')
        o.append(f'<circle cx="338" cy="190" r="17" {st(SKIN)}/>')
    elif pose == "hips":
        o.append(limb("M150,210 Q110,240 150,262", 22, dress))
        o.append(limb("M250,210 Q290,240 250,262", 22, dress))
    elif pose == "pour":
        o.append(limb("M150,210 Q130,260 170,282", 22, dress))
        o.append(limb("M250,210 Q290,250 280,270", 22, dress))
        o.append(f'<circle cx="174" cy="284" r="16" {st(SKIN)}/>')
        o.append(f'<circle cx="282" cy="274" r="16" {st(SKIN)}/>')
    # neck/body top
    # head
    o.append(f'<circle cx="200" cy="140" r="62" {st(SKIN)}/>')
    # scarf: covers forehead, tied at back -> silhouette around head
    o.append(f'<path d="M134,150 Q130,70 200,66 Q270,70 266,150 Q262,118 236,104 Q200,92 164,104 Q138,118 134,150Z" {st(scarf, 7)}/>')
    o.append(f'<path d="M262,128 Q300,150 296,200 Q284,176 268,170Z" {st(scarf, 6)}/>')
    for (dx, dy) in ((170, 84), (200, 78), (230, 84), (150, 110), (250, 108), (282, 168)):
        o.append(f'<circle cx="{dx}" cy="{dy}" r="5" fill="{RED}"/>')
    o.append(line("M140,140 Q160,110 200,106 Q240,110 260,140", 4, GOLD, 'opacity="0.0"'))
    # face
    o.append(face(200, 150, 1.25, expr, look=look, gap=20))
    # glasses
    o.append(f'<circle cx="175" cy="144" r="17" fill="none" stroke="{GOLD_D}" stroke-width="4"/>'
             f'<circle cx="225" cy="144" r="17" fill="none" stroke="{GOLD_D}" stroke-width="4"/>'
             + line("M192,142 Q200,138 208,142", 4, GOLD_D))
    # wrinkles + nose
    o.append(line("M196,160 q4,6 8,0", 4, SKIN_S))
    return "".join(o)


# ---------------------------------------------------------------------------
# Zilant — chubby dragon from the Kazan coat of arms, on the sandyk
# ---------------------------------------------------------------------------

ZBODY = "#2f8f5b"
ZBELLY = "#f3d98a"


def zilant(expr="happy", pose="sit", chest=True, fire=False, hat=RED, prop=None):
    """pose: sit (on the chest), stand. prop: None | 'piala' | 'venik' | 'katyk'."""
    o = []
    base = 270 if chest else 390
    if chest:
        o.append(sandyk(200, 390, 240, 110))
    # tail (curls around to the right, arrow tip like on the coat of arms)
    o.append(limb(f"M250,{base-30} Q340,{base-10} 350,{base-80} Q356,{base-130} 318,{base-150}", 26, ZBODY))
    o.append(f'<path d="M318,{base-150} l-26,-8 l18,-22 l20,8Z" {st(RED, 6)}/>')
    # wings (red, bat-like)
    wing = (f"M150,{base-140} Q90,{base-230} 50,{base-200} Q70,{base-190} 66,{base-170} "
            f"Q86,{base-176} 90,{base-150} Q108,{base-160} 120,{base-128}Z")
    o.append(f'<path d="{wing}" {st(RED)}/>')
    o.append(f'<g transform="translate(400,0) scale(-1,1)"><path d="{wing}" {st(RED)}/></g>')
    # body (pear)
    o.append(f'<path d="M200,{base-170} C268,{base-170} 290,{base-70} 272,{base-20} Q200,{base+6} 128,{base-20} C110,{base-70} 132,{base-170} 200,{base-170}Z" {st(ZBODY)}/>')
    o.append(f'<path d="M200,{base-130} C248,{base-128} 256,{base-50} 244,{base-20} Q200,{base-6} 156,{base-20} C144,{base-50} 152,{base-128} 200,{base-130}Z" {st(ZBELLY, 6)}/>')
    for k in range(4):
        yy = base - 110 + k * 24
        o.append(line(f"M{164+k*2},{yy} Q200,{yy+8} {236-k*2},{yy}", 4, "#d6b25a"))
    # feet
    for fx, f in ((150, -1), (250, 1)):
        o.append(f'<ellipse cx="{fx}" cy="{base-12}" rx="30" ry="18" {st(ZBODY)}/>')
        for t in (-14, 0, 14):
            o.append(f'<path d="M{fx+t+f*6},{base-2} l{f*4},8 l{-f*8},-4Z" fill="{MILK}" stroke="{INK}" stroke-width="3"/>')
    # head
    hy = base - 205
    o.append(f'<ellipse cx="200" cy="{hy}" rx="78" ry="64" {st(ZBODY)}/>')
    # snout
    o.append(f'<ellipse cx="200" cy="{hy+34}" rx="50" ry="30" {st("#3fa56d", 6)}/>')
    o.append(f'<ellipse cx="186" cy="{hy+28}" rx="5" ry="7" fill="{INK}"/><ellipse cx="214" cy="{hy+28}" rx="5" ry="7" fill="{INK}"/>')
    # ears / small horns
    o.append(f'<path d="M132,{hy-30} l-28,-30 l40,8Z" {st(ZBODY, 6)}/>')
    o.append(f'<path d="M268,{hy-30} l28,-30 l-40,8Z" {st(ZBODY, 6)}/>')
    # eyes (big) + mouth via face(), skip mouth area: use eyes only from face
    o.append(face(200, hy - 6, 1.35, expr if expr not in ("shout",) else "angry", gap=30, blush=True)
             .replace("", ""))
    # arms
    if prop == "piala":
        o.append(limb(f"M150,{base-110} Q150,{base-70} 186,{base-72}", 20, ZBODY))
        o.append(limb(f"M250,{base-110} Q250,{base-70} 214,{base-72}", 20, ZBODY))
        o.append(piala(200, base - 56, 1.2))
    elif prop == "katyk":
        o.append(limb(f"M150,{base-110} Q150,{base-60} 180,{base-70}", 20, ZBODY))
        o.append(limb(f"M250,{base-110} Q250,{base-60} 220,{base-70}", 20, ZBODY))
        o.append(katyk(200, base - 30, 0.9))
    else:
        o.append(limb(f"M146,{base-110} Q126,{base-80} 140,{base-56}", 20, ZBODY))
        o.append(limb(f"M254,{base-110} Q274,{base-80} 260,{base-56}", 20, ZBODY))
    if fire:
        flame = (f"M200,{hy+52} C240,{hy+40} 300,{hy+10} 396,{hy+30} C360,{hy+44} 380,{hy+60} 398,{hy+80} "
                 f"C350,{hy+80} 330,{hy+100} 380,{hy+130} C320,{hy+120} 250,{hy+100} 200,{hy+60}Z")
        o.append(f'<path d="{flame}" {st("#ff6a1a", 6)}/>')
        o.append(f'<path d="M210,{hy+56} C250,{hy+46} 300,{hy+40} 360,{hy+56} C330,{hy+64} 330,{hy+80} 350,{hy+96} C300,{hy+86} 250,{hy+78} 210,{hy+60}Z" fill="{GOLD_L}"/>')
        o.append(f'<ellipse cx="206" cy="{hy+52}" rx="20" ry="12" fill="#7a1d1d" stroke="{INK}" stroke-width="5"/>')
    o.append(tiubeteika(200, hy - 50, 120, hat, tilt=8, band=GOLD))
    return f'<g transform="translate(200,390) scale(0.86) translate(-200,-390)">{"".join(o)}</g>'


# ---------------------------------------------------------------------------
# Echpochmak quorum — triangle pie, three faces, always voting
# ---------------------------------------------------------------------------

CRUST = "#dc9a3e"
CRUST_D = "#a8611a"


def echpochmak(expr=("happy", "happy", "happy"), vote=None, s_body=1.0, burnt=False):
    """vote: None or tuple of three labels/colours, e.g. (("ӘЙЕ",GREEN),("ӘЙЕ",GREEN),("ЮК",RED))."""
    if isinstance(expr, str):
        expr = (expr, expr, expr)
    o = []
    crust = "#7a4a22" if burnt else CRUST
    A, B, Cc = (200, 70), (48, 336), (352, 336)
    cx, cy = 200, 250
    # legs
    o.append(limb("M160,330 L152,372", 14, CRUST_D))
    o.append(limb("M240,330 L248,372", 14, CRUST_D))
    o.append(ichigi(148, 390, 0.75, RED, -1))
    o.append(ichigi(252, 390, 0.75, RED, 1))
    # arms + cards (behind body)
    hands = ""
    front = ""
    if vote:
        arm_paths = [("M92,250 Q40,220 54,150", (54, 150)), ("M308,250 Q360,220 346,150", (346, 150))]
        for (d, (hx, hy)), (lab, col) in zip(arm_paths, vote[:2]):
            o.append(limb(d, 13, CRUST_D))
            o.append(card(hx, hy + 30, lab, col, 0.8, -8 if hx < 200 else 8))
            hands += f'<circle cx="{hx}" cy="{hy}" r="12" {st(CRUST_D, 6)}/>'
        lab, col = vote[2]
        # the dissenter (bottom face) holds its card low, in front of the body
        front = (limb("M236,318 Q280,340 318,316", 13, CRUST_D)
                 + card(338, 392, lab, col, 0.7, 6)
                 + f'<circle cx="320" cy="314" r="12" {st(CRUST_D, 6)}/>')
    else:
        o.append(limb("M92,250 Q56,270 60,300", 13, CRUST_D))
        o.append(limb("M308,250 Q344,270 340,300", 13, CRUST_D))
        hands += f'<circle cx="60" cy="302" r="12" {st(CRUST_D, 6)}/><circle cx="340" cy="302" r="12" {st(CRUST_D, 6)}/>'
    # rounded triangle body
    tri = (f"M{A[0]-14},{A[1]+18} Q{A[0]},{A[1]-8} {A[0]+14},{A[1]+18} "
           f"L{Cc[0]-6},{Cc[1]-22} Q{Cc[0]+14},{Cc[1]+6} {Cc[0]-22},{Cc[1]+6} "
           f"L{B[0]+22},{B[1]+6} Q{B[0]-14},{B[1]+6} {B[0]+6},{B[1]-22}Z")
    o.append(f'<path d="{tri}" {st(crust)}/>')
    o.append(f'<path d="M{A[0]-6},{A[1]+40} L{B[0]+40},{B[1]-14}" stroke="#f3c477" stroke-width="10" stroke-linecap="round" opacity="0.7"/>')
    # seams (crimped) from centre to each corner
    for (vx, vy) in (A, B, Cc):
        n = 6
        d = f"M{cx},{cy}"
        for k in range(1, n + 1):
            t = k / n * 0.78
            px, py = cx + (vx - cx) * t, cy + (vy - cy) * t
            nx, ny = -(vy - cy), (vx - cx)
            ln = (nx * nx + ny * ny) ** 0.5
            off = 7 if k % 2 else -7
            d += f" Q{px - (vx-cx)/n*0.39 + nx/ln*off:.1f},{py - (vy-cy)/n*0.39 + ny/ln*off:.1f} {px:.1f},{py:.1f}"
        o.append(line(d, 6, CRUST_D))
    # top hole with filling
    o.append(f'<circle cx="{cx}" cy="{cy}" r="14" {st("#6b3a1c", 5)}/><circle cx="{cx-4}" cy="{cy-3}" r="4" fill="#e9b26a"/>')
    # three faces in the three sectors
    o.append(face(140, 220, 0.78, expr[0], gap=13))
    o.append(face(260, 220, 0.78, expr[1], gap=13))
    o.append(face(200, 306, 0.78, expr[2], gap=13))
    o.append(hands + front)
    o.append(tiubeteika(200, 92, 70, GREEN_D, tilt=-4))
    return "".join(o)


# ---------------------------------------------------------------------------
# Samovar — load balancer: boils, pours traffic into bowls
# ---------------------------------------------------------------------------

def samovar(expr="happy", boiling=False, pour=False):
    o = []
    # legs + base
    o.append(f'<path d="M150,390 l10,-30 h80 l10,30Z" {st(GOLD_D, 6)}/>')
    o.append(f'<path d="M162,362 Q200,340 238,362 L230,346 Q200,330 170,346Z" {st(GOLD, 6)}/>')
    # handles
    o.append(line("M104,170 Q70,170 72,200 Q74,226 104,226", 12, INK) + line("M104,170 Q70,170 72,200 Q74,226 104,226", 6, "#4a3326"))
    o.append(line("M296,170 Q330,170 328,200 Q326,226 296,226", 12, INK) + line("M296,170 Q330,170 328,200 Q326,226 296,226", 6, "#4a3326"))
    # body
    o.append(f'<path d="M140,110 Q90,150 96,230 Q104,320 170,340 L230,340 Q296,320 304,230 Q310,150 260,110Z" {st(GOLD)}/>')
    o.append(f'<path d="M122,150 Q108,220 130,290" fill="none" stroke="{GOLD_L}" stroke-width="14" stroke-linecap="round" opacity="0.8"/>')
    o.append(f'<path d="M282,160 Q294,230 270,300" fill="none" stroke="{GOLD_D}" stroke-width="10" stroke-linecap="round" opacity="0.6"/>')
    # medals row
    for k, mx in enumerate((150, 178, 222, 250)):
        o.append(f'<circle cx="{mx}" cy="{132+abs(k-1.5)*3}" r="9" fill="{GOLD_L}" stroke="{GOLD_D}" stroke-width="3"/>')
    # neck + crown
    o.append(f'<path d="M150,110 L160,84 L240,84 L250,110Z" {st(GOLD, 6)}/>')
    # teapot on top
    o.append(f'<path d="M168,84 Q160,40 200,36 Q240,40 232,84Z" {st(MILK, 6)}/>')
    o.append(line("M232,66 Q258,56 262,40", 9, INK) + line("M232,66 Q258,56 262,40", 4, MILK))
    o.append(line("M168,52 Q146,56 156,74", 8, INK))
    o.append(f'<circle cx="200" cy="34" r="7" {st(RED, 4)}/>')
    o.append(tulip(200, 70, 0.8, RED, GOLD_D, 1.2))
    # tap / spout
    o.append(f'<path d="M286,250 L340,262 L344,276 L334,278 L330,268 L290,268Z" {st(GOLD_D, 6)}/>')
    o.append(f'<circle cx="312" cy="250" r="8" {st(GOLD, 4)}/>')
    if pour:
        o.append(line("M338,280 Q340,320 340,352", 8, "#c48a52"))
        o.append(piala(342, 390, 1.0))
    # face
    o.append(face(200, 224, 1.5, expr, gap=24))
    if boiling:
        o.append(steam(200, 30, 1.1, seed=3))
        for (bx, by) in ((120, 100), (282, 96)):
            o.append(f'<path d="M{bx},{by} q-8,-14 0,-24 q8,10 0,24" fill="#7fd3ff" stroke="{INK}" stroke-width="3"/>')
    return "".join(o)


# ---------------------------------------------------------------------------
# Ätäch — rooster in a tiubeteika (the release at the top of the kolga)
# ---------------------------------------------------------------------------

def atach(expr="happy", crow=False):
    o = []
    # legs
    o.append(line("M180,330 L176,386 M176,386 l-18,4 M176,386 l12,4", 10, GOLD_D))
    o.append(line("M220,330 L224,386 M224,386 l-12,4 M224,386 l18,4", 10, GOLD_D))
    # tail feathers
    for col, d in ((GREEN_D, "M250,250 Q340,120 380,170 Q340,180 300,280Z"),
                   (GREEN, "M250,260 Q350,170 372,230 Q330,230 296,296Z"),
                   (GOLD, "M246,270 Q340,240 350,296 Q310,290 280,310Z"),
                   (RED_D, "M250,240 Q300,90 340,110 Q320,150 290,260Z")):
        o.append(f'<path d="{d}" {st(col)}/>')
    # body
    o.append(f'<path d="M130,230 Q120,330 200,340 Q290,340 284,250 Q270,190 210,200 Q170,150 150,170 Q130,190 130,230Z" {st("#e0662a")}/>')
    # wing
    o.append(f'<path d="M170,250 Q210,230 250,262 Q236,300 196,300 Q172,288 170,250Z" {st("#b8441a", 6)}/>')
    o.append(line("M190,270 q20,-6 40,4 M192,284 q18,-4 34,2", 4, "#7a2a10"))
    # neck + head
    hx, hy = (150, 128) if crow else (160, 140)
    o.append(f'<circle cx="{hx}" cy="{hy}" r="52" {st("#e0662a")}/>')
    # comb poking through the hat
    o.append(f'<path d="M{hx-26},{hy-56} q-10,-40 14,-34 q2,-30 22,-12 q14,-24 26,6 q16,-4 10,28Z" {st(RED, 6)}/>')
    o.append(tiubeteika(hx, hy - 36, 84, GREEN_D, tilt=-10 if not crow else -22))
    # beak
    if crow:
        o.append(f'<path d="M{hx-44},{hy+2} L{hx-96},{hy-14} L{hx-46},{hy+14}Z" {st(GOLD, 6)}/>')
        o.append(f'<path d="M{hx-44},{hy+18} L{hx-92},{hy+30} L{hx-42},{hy+30}Z" {st(GOLD, 6)}/>')
    else:
        o.append(f'<path d="M{hx-44},{hy+4} L{hx-82},{hy+14} L{hx-44},{hy+26}Z" {st(GOLD, 6)}/>')
    # wattle
    o.append(f'<path d="M{hx-36},{hy+30} q-6,30 10,32 q12,-4 6,-28Z" {st(RED, 5)}/>')
    # eye (single, profile)
    if crow:
        o.append(line(f"M{hx-14},{hy-12} q10,10 20,0", 5))
    else:
        o.append(f'<ellipse cx="{hx-8}" cy="{hy-6}" rx="7" ry="9" fill="{INK}"/><circle cx="{hx-6}" cy="{hy-9}" r="2.5" fill="#fff"/>')
        if expr == "angry":
            o.append(line(f"M{hx-22},{hy-24} L{hx+4},{hy-14}", 5))
    o.append(f'<ellipse cx="{hx+6}" cy="{hy+14}" rx="9" ry="6" fill="#f28b8b" opacity="0.8"/>')
    return "".join(o)


# ---------------------------------------------------------------------------
# Shüräle — chaos engineer of the forest, very long fingers
# ---------------------------------------------------------------------------

SHU = "#8a7a46"
SHU_D = "#5e5230"


def _finger_hand(x, y, ang, s=1.0):
    """Five very long bony fingers fanning out at angle ang (degrees)."""
    o = [f'<circle cx="{x}" cy="{y}" r="{14*s}" {st(SHU, 6)}/>']
    for k in range(5):
        a = ang + (k - 2) * 15
        import math
        r = math.radians(a)
        L = (70 + 18 * (2 - abs(k - 2))) * s
        ex, ey = x + math.cos(r) * L, y + math.sin(r) * L
        mx, my = x + math.cos(r) * L * 0.55 - math.sin(r) * 10 * s, y + math.sin(r) * L * 0.55 + math.cos(r) * 10 * s
        o.append(line(f"M{x},{y} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}", 13 * s, INK) + line(f"M{x},{y} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}", 6 * s, SHU))
        o.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{5*s}" fill="{MILK}" stroke="{INK}" stroke-width="2.5"/>')
    return "".join(o)


def shurale(expr="smug", pose="tickle"):
    o = []
    # legs, knobbly
    o.append(limb("M184,300 Q170,340 186,360 Q176,376 160,386", 14, SHU_D))
    o.append(limb("M218,300 Q236,340 220,360 Q232,376 250,386", 14, SHU_D))
    o.append(line("M160,386 l-18,2 M250,386 l18,2", 10, INK))
    # body: thin trunk with fur
    o.append(f'<path d="M170,190 Q156,260 176,310 Q200,322 226,310 Q246,260 232,190Z" {st(SHU)}/>')
    for k in range(5):
        yy = 210 + k * 20
        o.append(line(f"M{180+k%2*6},{yy} q8,6 16,0 q8,-6 16,0", 3.5, SHU_D))
    # arms
    if pose == "tickle":
        o.append(limb("M172,206 Q120,200 96,236", 12, SHU))
        o.append(limb("M230,206 Q290,196 300,230", 12, SHU))
        o.append(_finger_hand(96, 236, 120, 0.95))
        o.append(_finger_hand(300, 230, 60, 0.95))
    else:  # sneak
        o.append(limb("M172,206 Q130,150 150,110", 12, SHU))
        o.append(limb("M230,206 Q270,240 300,200", 12, SHU))
        o.append(_finger_hand(150, 110, -60, 0.9))
        o.append(_finger_hand(300, 200, -20, 0.9))
    # head
    o.append(f'<path d="M140,120 Q132,60 200,50 Q268,60 262,120 Q258,190 200,196 Q144,190 140,120Z" {st(SHU)}/>')
    # ears
    o.append(f'<path d="M142,110 L96,84 L140,138Z" {st(SHU, 6)}/><path d="M260,110 L306,84 L262,138Z" {st(SHU, 6)}/>')
    # horn on forehead
    o.append(f'<path d="M190,60 Q196,10 214,-4 Q206,30 212,60Z" {st(MILK, 6)}/>')
    # mossy hair tufts
    for hx in (156, 176, 228, 248):
        o.append(f'<path d="M{hx-10},70 q10,-26 20,0Z" {st("#4f7a2c", 5)}/>')
    # nose
    o.append(face(200, 112, 1.25, expr, gap=26, blush=False, mdy=22))
    o.append(f'<path d="M194,108 Q222,124 204,136 Q196,128 194,108Z" {st(SHU_D, 5)}/>')
    return "".join(o)


# ---------------------------------------------------------------------------
# Su anasy — water spirit with a golden comb shaped like a key
# ---------------------------------------------------------------------------

HAIR = "#1d4d3c"


def key_comb(x, y, s=1.0, rot=0):
    """Golden comb whose spine ends in a key bow and bit."""
    teeth = "".join(f'<rect x="{-38+k*9}" y="6" width="5" height="22" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width="2.5"/>' for k in range(8))
    body = (teeth + f'<rect x="-44" y="-6" width="80" height="16" rx="6" {st(GOLD, 4)}/>'
            + f'<circle cx="58" cy="2" r="18" {st(GOLD, 4)}/><circle cx="58" cy="2" r="7" fill="#7fd3ff" stroke="{INK}" stroke-width="3"/>'
            + f'<path d="M-44,0 L-64,0 L-64,12 L-58,12 L-58,6 L-52,6 L-52,14 L-46,14Z" {st(GOLD, 3)}/>'
            + star4(64, -14, 8, "#fff"))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{body}</g>'


def su_anasy(expr="smug", combing=True):
    o = []
    # long hair behind, flowing into water
    o.append(f'<path d="M120,140 Q90,260 70,360 Q140,330 200,350 Q260,330 330,360 Q310,260 280,140 Q260,60 200,58 Q140,60 120,140Z" {st(HAIR)}/>')
    o.append(line("M110,220 q-10,60 -20,120 M300,220 q10,60 20,120", 5, "#2f7a5e"))
    # body
    o.append(f'<path d="M150,230 Q140,300 140,360 L260,360 Q260,300 250,230 Q200,214 150,230Z" {st("#8fd0c4")}/>')
    o.append(line("M156,250 Q200,270 244,250", 5, GOLD))
    for k in range(3):
        o.append(f'<circle cx="{180+k*20}" cy="{262+(k%2)*4}" r="5" fill="{MILK}" stroke="{INK}" stroke-width="2"/>')
    # face
    o.append(f'<ellipse cx="200" cy="150" rx="56" ry="62" {st("#e6f1e8")}/>')
    o.append(f'<path d="M144,140 Q150,80 200,84 Q250,80 256,140 Q240,104 200,104 Q160,104 144,140Z" {st(HAIR, 6)}/>')
    o.append(face(200, 156, 1.2, expr, gap=20))
    # arm with comb
    if combing:
        o.append(limb("M246,240 Q296,210 290,150", 16, "#e6f1e8"))
        o.append(key_comb(300, 120, 1.0, -20))
        o.append(f'<circle cx="290" cy="148" r="14" {st("#e6f1e8", 6)}/>')
    else:
        o.append(limb("M246,240 Q300,250 316,214", 16, "#e6f1e8"))
        o.append(key_comb(336, 200, 0.9, -60))
        o.append(f'<circle cx="316" cy="214" r="14" {st("#e6f1e8", 6)}/>')
    o.append(limb("M154,240 Q120,270 140,300", 16, "#e6f1e8"))
    # water waves in front
    o.append(f'<path d="M40,340 Q120,300 200,330 T360,340 Q380,392 200,394 Q20,392 40,340Z" {st("#3d9bd6")}/>')
    o.append(line("M30,352 q20,-12 40,0 M150,360 q20,-12 40,0 M280,354 q20,-12 40,0", 5, "#bfe6ff"))
    # water lily (tulip-like) in hair
    o.append(tulip(152, 102, 1.3, PINK if False else "#f6a5c0", GOLD_D, 1.5, -20))
    return "".join(o)


# ---------------------------------------------------------------------------
# Köräshchelär — two wrestlers tearing their kamzol off (resource contention)
# ---------------------------------------------------------------------------

MUSCLE = "#eab48a"
MUSCLE_S = "#c98a5e"


def koreshche(expr="grin", garment="kamzol", hat=GREEN_D, sash=RED, rip=True, mustache=True, look=(0, 0)):
    """One wrestler in the 400 box. garment: kamzol (green velvet vest) | shirt (embroidered)."""
    o = []
    gcol = GREEN_D if garment == "kamzol" else MILK
    trim = GOLD if garment == "kamzol" else RED
    # legs (wide trousers + ichigi)
    o.append(f'<path d="M140,300 Q130,350 136,372 L188,372 L200,320 L212,372 L264,372 Q270,350 260,300Z" {st("#2c3e66")}/>')
    o.append(ichigi(160, 392, 1.0, RED, -1))
    o.append(ichigi(240, 392, 1.0, RED, 1))
    # torso V
    o.append(f'<path d="M100,138 Q200,118 300,138 Q312,200 264,246 Q258,290 262,306 L138,306 Q142,290 136,246 Q88,200 100,138Z" {st(MUSCLE)}/>')
    # pecs
    o.append(f'<path d="M126,156 Q160,146 196,160 Q198,196 166,206 Q132,206 126,180Z" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M274,156 Q240,146 204,160 Q202,196 234,206 Q268,206 274,180Z" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M136,198 Q166,212 194,196" fill="none" stroke="{MUSCLE_S}" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<path d="M264,198 Q234,212 206,196" fill="none" stroke="{MUSCLE_S}" stroke-width="7" stroke-linecap="round"/>')
    # abs
    for r_, yy in enumerate((222, 248, 274)):
        for xx in (180, 220):
            o.append(f'<rect x="{xx-16}" y="{yy-10}" width="32" height="22" rx="10" fill="none" stroke="{MUSCLE_S}" stroke-width="5"/>')
    # shine
    for (sx_, sy_) in ((150, 166), (246, 166), (118, 180)):
        o.append(f'<path d="M{sx_},{sy_} q6,-8 14,-6" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity="0.85"/>')
    # sash (köräsh sölge)
    o.append(f'<path d="M134,286 Q200,300 266,286 L268,316 Q200,330 132,316Z" {st(sash, 6)}/>')
    o.append(line("M140,300 Q200,314 260,300", 3, MILK, 'stroke-dasharray="8 8"'))
    o.append(f'<path d="M232,312 l18,40 l-22,-6 l-10,22 l-6,-50Z" {st(sash, 5)}/>')
    # torn garment pieces: still on shoulders, ripped open, flying edges
    if rip:
        left = ("M112,132 Q90,170 70,226 L34,252 L44,268 L24,282 L38,300 L22,318 "
                "Q60,330 92,312 L84,292 L100,282 L90,262 L108,250 Q104,200 116,150Z")
        right = ("M288,132 Q310,170 330,226 L366,252 L356,268 L376,282 L362,300 L378,318 "
                 "Q340,330 308,312 L316,292 L300,282 L310,262 L292,250 Q296,200 284,150Z")
        for d in (left, right):
            o.append(f'<path d="{d}" {st(gcol, 6)}/>')
        o.append(line("M110,140 Q92,190 76,226", 6, trim))
        o.append(line("M290,140 Q308,190 324,226", 6, trim))
        o.append(line("M30,306 Q60,318 88,306", 5, trim))
        o.append(line("M370,306 Q340,318 312,306", 5, trim))
        if garment == "shirt":
            for k in range(4):
                o.append(f'<path d="M{64-k*8},{210+k*24} l8,-8 l8,8 l-8,8Z" fill="{RED}"/>')
                o.append(f'<path d="M{320+k*8},{210+k*24} l8,-8 l8,8 l-8,8Z" fill="{RED}"/>')
        # flying coin-buttons
        for (bx, by, rr) in ((40, 120, 10), (360, 104, 9), (24, 190, 7), (378, 170, 8), (200, 96, 7)):
            o.append(f'<circle cx="{bx}" cy="{by}" r="{rr}" {st(GOLD, 3.5)}/><circle cx="{bx}" cy="{by}" r="{rr*0.4}" fill="{GOLD_D}"/>')
        o.append(line("M58,112 l-14,-8 M372,96 l12,-10 M40,184 l-14,0 M392,176 l10,4", 4))
        # threads
        o.append(line("M60,240 l-10,10 M340,240 l10,10", 3, trim))
    # arms: gripping the torn edges, huge biceps
    o.append(f'<path d="M100,150 Q40,150 30,210 Q36,250 64,246 Q72,210 112,200Z" {st(MUSCLE)}/>')
    o.append(f'<path d="M300,150 Q360,150 370,210 Q364,250 336,246 Q328,210 288,200Z" {st(MUSCLE)}/>')
    o.append(line("M52,196 q10,-20 30,-26 M348,196 q-10,-20 -30,-26", 5, MUSCLE_S))
    o.append(f'<circle cx="54" cy="244" r="20" {st(MUSCLE)}/><circle cx="346" cy="244" r="20" {st(MUSCLE)}/>')
    # neck + head (small on huge body)
    o.append(f'<path d="M172,130 L170,104 L230,104 L228,130Z" {st(MUSCLE, 6)}/>')
    o.append(f'<path d="M156,64 Q154,20 200,18 Q246,20 244,64 Q246,110 200,116 Q154,110 156,64Z" {st(MUSCLE)}/>')
    o.append(face(200, 70, 1.0, expr, look=look, gap=17, blush=False))
    # brows
    o.append(line("M174,54 L192,58 M208,58 L226,54", 6))
    if mustache:
        o.append(f'<path d="M200,84 Q186,78 172,86 Q162,92 156,84 Q160,98 176,96 Q190,94 200,88 Q210,94 224,96 Q240,98 244,84 Q238,92 228,86 Q214,78 200,84Z" fill="{INK}"/>')
    o.append(tiubeteika(200, 34, 82, hat, tilt=-6))
    return "".join(o)


def koreshchelar(expr=("grin", "shout")):
    """The pair: one tears a kamzol, the other an embroidered shirt."""
    a = koreshche(expr[0], "kamzol", GREEN_D, RED)
    b = koreshche(expr[1], "shirt", RED, GOLD)
    return (f'<g transform="translate(150,147) scale(0.62)">{b}</g>'
            f'<g transform="translate(-2,147) scale(0.62)">{a}</g>')


# ---------------------------------------------------------------------------
# Chuvash neighbour — nosy photobomber, khushpu with coins, embroidered shirt
# ---------------------------------------------------------------------------

def _chuvash_motif(x, y, s=1.0):
    """Red/black geometric Chuvash embroidery motif (eight-point star/diamond)."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M0,-12 L12,0 L0,12 L-12,0Z" fill="{RED}" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M0,-5 L5,0 L0,5 L-5,0Z" fill="{INK}"/>'
            f'<path d="M-16,-16 l6,0 l0,6 M16,-16 l-6,0 l0,6 M-16,16 l6,0 l0,-6 M16,16 l-6,0 l0,-6" stroke="{RED}" stroke-width="3" fill="none"/></g>')


def khushpu(cx, yb, w):
    """Coin headdress: dome cap with rows of silver coins and a beaded band."""
    h = w * 0.5
    o = [f'<path d="M{cx-w/2},{yb} Q{cx-w/2},{yb-h*1.2} {cx},{yb-h*1.15} Q{cx+w/2},{yb-h*1.2} {cx+w/2},{yb}Z" {st("#6a1420", 6)}/>']
    for row in range(3):
        ry = yb - 10 - row * h * 0.3
        half = w / 2 * (1 - row * 0.22) - 10
        n = int(half * 2 / 18)
        for k in range(n + 1):
            x = cx - half + k * (half * 2 / max(n, 1))
            o.append(f'<circle cx="{x:.1f}" cy="{ry:.1f}" r="8" fill="{SILVER}" stroke="{INK}" stroke-width="2.5"/>')
    o.append(f'<circle cx="{cx}" cy="{yb-h*1.12}" r="10" {st(RED, 4)}/>')
    # beaded band + dangling coin fringe over forehead
    o.append(f'<rect x="{cx-w/2-4}" y="{yb-6}" width="{w+8}" height="14" rx="6" {st(RED, 4)}/>')
    for k in range(9):
        x = cx - w / 2 + 8 + k * (w - 16) / 8
        o.append(line(f"M{x:.1f},{yb+8} L{x:.1f},{yb+20}", 2, SILVER_D))
        o.append(f'<circle cx="{x:.1f}" cy="{yb+24}" r="6" fill="{SILVER}" stroke="{INK}" stroke-width="2"/>')
    return "".join(o)


def chuvash(expr="grin", pose="wave", tongue=False):
    """pose: wave (full figure), peek (head + hand only; place at a frame edge), sit."""
    o = []
    if pose in ("wave", "sit"):
        o.append(f'<path d="M120,230 Q110,320 104,388 L296,388 Q290,320 280,230 Q200,206 120,230Z" {st(MILK)}/>')
        # embroidery bands on chest and hem
        o.append(f'<path d="M170,226 L180,330 L220,330 L230,226Z" fill="none" stroke="{RED}" stroke-width="5"/>')
        for k in range(4):
            o.append(_chuvash_motif(200, 250 + k * 22, 0.75))
        for k in range(6):
            o.append(_chuvash_motif(126 + k * 30, 370, 0.7))
        o.append(limb("M126,246 Q100,300 130,330", 22, MILK))
        o.append(f'<circle cx="132" cy="334" r="16" {st(SKIN)}/>')
        if pose == "wave":
            o.append(limb("M274,246 Q320,220 326,150", 22, MILK))
            o.append(f'<circle cx="326" cy="140" r="18" {st(SKIN)}/>')
            o.append(line("M350,110 q12,10 10,26 M356,150 q12,4 16,14", 5))
        else:
            o.append(limb("M274,246 Q300,300 270,330", 22, MILK))
            o.append(piala(262, 350, 1.0))
            o.append(f'<circle cx="268" cy="334" r="16" {st(SKIN)}/>')
    # head
    o.append(f'<ellipse cx="200" cy="150" rx="68" ry="64" {st(SKIN)}/>')
    o.append(khushpu(200, 112, 150))
    # long coin pendant on the side
    o.append(line("M266,120 Q290,170 282,220", 4, SILVER_D))
    for k in range(4):
        o.append(f'<circle cx="{284-k*1}" cy="{140+k*22}" r="7" fill="{SILVER}" stroke="{INK}" stroke-width="2"/>')
    o.append(face(200, 162, 1.35, expr, gap=22))
    if tongue:
        o.append(f'<path d="M206,186 q4,22 18,14 q4,-10 -4,-16Z" fill="#f06b6b" stroke="{INK}" stroke-width="3"/>')
    if pose == "peek":
        o.append(f'<path d="M120,230 Q200,206 280,230 L290,470 L110,470Z" {st(MILK)}/>')
        for k in range(3):
            o.append(_chuvash_motif(200, 250 + k * 26, 0.85))
        o.append(f'<circle cx="300" cy="226" r="20" {st(SKIN)}/>')
        o.append(line("M286,214 l-6,-14 M298,206 l0,-16 M312,210 l6,-14", 6))
    return "".join(o)


# ---------------------------------------------------------------------------
# Kysh babai and Kar kyzy
# ---------------------------------------------------------------------------

def kysh_babai(expr="joy", bag=True):
    o = []
    coat = "#1d5fa8"
    if bag:
        o.append(f'<path d="M270,240 Q350,220 370,300 Q372,380 300,384 Q240,380 250,300Z" {st("#b8322a")}/>')
        o.append(line("M276,250 Q300,236 320,232", 6, GOLD))
        o.append(f'<rect x="300" y="300" width="56" height="30" rx="6" {st(MILK, 4)}/>')
        o.append(tulip(328, 322, 0.7, GREEN, GOLD_D, 1))
    o.append(f'<path d="M130,180 Q100,300 96,386 L304,386 Q300,300 270,180Z" {st(coat)}/>')
    o.append(f'<path d="M190,180 L190,386 L210,386 L210,180Z" fill="{MILK}" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<rect x="96" y="368" width="208" height="22" rx="10" {st(MILK, 6)}/>')
    o.append(f'<path d="M128,286 Q200,300 272,286 L272,306 Q200,320 128,306Z" {st(GOLD, 5)}/>')
    for k in range(4):
        o.append(tulip(130 + k * 22, 350, 0.7, GOLD, GOLD_D, 1))
        o.append(tulip(226 + k * 22, 350, 0.7, GOLD, GOLD_D, 1))
    o.append(limb("M136,210 Q100,260 110,300", 24, coat))
    o.append(f'<circle cx="112" cy="304" r="16" {st(SKIN)}/>')
    o.append(line("M104,140 L104,388", 10, INK) + line("M104,140 L104,388", 5, ICE))
    o.append(f'<circle cx="104" cy="132" r="16" {st("#bfe6ff", 5)}/>' + star4(104, 132, 10, "#fff"))
    o.append(limb("M266,210 Q290,250 280,262", 24, coat))
    o.append(f'<circle cx="280" cy="266" r="16" {st(SKIN)}/>')
    # head + beard
    o.append(f'<circle cx="200" cy="130" r="54" {st(SKIN)}/>')
    o.append(f'<path d="M146,140 Q140,250 200,268 Q260,250 254,140 Q240,170 200,172 Q160,170 146,140Z" {st("#ffffff")}/>')
    o.append(line("M176,200 q6,20 0,40 M200,196 q6,24 0,50 M224,200 q6,20 0,40", 4, "#cfd8e0"))
    o.append(face(200, 126, 1.1, expr, gap=20))
    o.append(f'<path d="M172,160 Q186,150 200,158 Q214,150 228,160 Q214,170 200,164 Q186,170 172,160Z" {st("#ffffff", 4)}/>')
    # fur hat (bürek)
    o.append(f'<path d="M150,90 Q150,40 200,36 Q250,40 250,90Z" {st(coat)}/>')
    o.append(tulip(200, 72, 1.1, GOLD, GOLD_D, 1.4))
    o.append(f'<rect x="140" y="84" width="120" height="28" rx="14" {st("#ffffff", 6)}/>')
    return "".join(o)


def kar_kyzy(expr="happy"):
    o = []
    coat = "#9fd3ef"
    o.append(f'<path d="M150,190 Q120,300 116,386 L284,386 Q280,300 250,190Z" {st(coat)}/>')
    o.append(f'<rect x="116" y="368" width="168" height="20" rx="10" {st("#ffffff", 6)}/>')
    o.append(f'<path d="M192,190 L192,386 L208,386 L208,190Z" fill="#ffffff" stroke="{INK}" stroke-width="5"/>')
    for k in range(5):
        o.append(f'<circle cx="200" cy="{214+k*30}" r="5" fill="{SILVER}" stroke="{INK}" stroke-width="2"/>')
        o.append(snowflake_(150 + (k % 2) * 100, 230 + k * 26, 10))
    o.append(limb("M156,210 Q130,250 150,280", 20, coat))
    o.append(limb("M244,210 Q270,250 250,280", 20, coat))
    o.append(f'<circle cx="152" cy="284" r="14" {st(SKIN)}/><circle cx="248" cy="284" r="14" {st(SKIN)}/>')
    # braid
    o.append(line("M246,150 Q280,220 262,300", 22, INK) + line("M246,150 Q280,220 262,300", 14, "#e3c06a"))
    o.append(f'<circle cx="200" cy="140" r="54" {st(SKIN)}/>')
    o.append(f'<path d="M146,140 Q150,90 200,88 Q250,90 254,140 Q240,110 200,110 Q160,110 146,140Z" {st("#e3c06a", 6)}/>')
    o.append(face(200, 148, 1.15, expr, gap=20))
    # kalfak-like crown
    o.append(f'<path d="M150,100 Q200,20 250,100 Q200,86 150,100Z" {st("#ffffff", 6)}/>')
    o.append(line("M156,98 Q200,84 244,98", 6, "#7fbfe6"))
    for k in range(5):
        o.append(f'<circle cx="{164+k*18}" cy="{90-abs(k-2)*6}" r="4" fill="{SILVER}"/>')
    o.append(star4(200, 52, 12, "#bfe6ff"))
    return "".join(o)


def snowflake_(x, y, r):
    import math
    o = []
    for k in range(3):
        a = math.radians(k * 60 + 90)
        dx, dy = math.cos(a) * r, math.sin(a) * r
        o.append(f"M{x-dx:.1f},{y-dy:.1f} L{x+dx:.1f},{y+dy:.1f}")
    return f'<path d="{" ".join(o)}" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>'


# ---------------------------------------------------------------------------
# Kitten in a tiubeteika (greeting-card register)
# ---------------------------------------------------------------------------

def kitten(expr="happy", fur="#f3a24a"):
    o = [f'<path d="M110,390 Q100,280 200,270 Q300,280 290,390Z" {st(fur)}/>',
         f'<path d="M120,150 L110,60 L180,110Z" {st(fur)}/><path d="M280,150 L290,60 L220,110Z" {st(fur)}/>',
         f'<path d="M126,140 L120,84 L162,114Z" fill="{PINK}"/><path d="M274,140 L280,84 L238,114Z" fill="{PINK}"/>',
         f'<ellipse cx="200" cy="190" rx="100" ry="88" {st(fur)}/>',
         line("M200,110 l0,24 M176,112 l4,20 M224,112 l-4,20", 6, "#d98228")]
    o.append(face(200, 196, 1.5, expr, gap=34))
    o.append(f'<path d="M192,200 l16,0 l-8,8Z" fill="{PINK}" stroke="{INK}" stroke-width="3"/>')
    o.append(line("M120,206 l-50,-8 M120,218 l-48,8 M280,206 l50,-8 M280,218 l48,8", 4))
    o.append(tiubeteika(196, 116, 110, GREEN_D, tilt=-12))
    o.append(f'<ellipse cx="150" cy="376" rx="26" ry="16" {st(fur, 6)}/><ellipse cx="250" cy="376" rx="26" ry="16" {st(fur, 6)}/>')
    return "".join(o)


ALL = {
    "kuzak": lambda: kuzak(),
    "abi": lambda: abi(),
    "zilant": lambda: zilant(),
    "shurale": lambda: shurale(),
    "su_anasy": lambda: su_anasy(),
    "echpochmak": lambda: echpochmak(("happy", "smug", "worried"), vote=(("ӘЙЕ", GREEN), ("ӘЙЕ", GREEN), ("ЮК", RED))),
    "samovar": lambda: samovar("tea", boiling=True),
    "atach": lambda: atach(),
    "koreshchelar": lambda: koreshchelar(),
    "chuvash": lambda: chuvash(),
    "kysh_babai": lambda: kysh_babai(),
    "kar_kyzy": lambda: kar_kyzy(),
    "kitten": lambda: kitten(),
}


def kazan(x, y, s=1.0, fire=True):
    """Cast-iron kazan over a fire. (x, y) = bottom centre."""
    o = []
    if fire:
        o.append(f'<path d="M{x-60*s},{y} Q{x-70*s},{y-50*s} {x-40*s},{y-70*s} Q{x-30*s},{y-40*s} {x-10*s},{y-80*s} Q{x+10*s},{y-50*s} {x+30*s},{y-76*s} Q{x+70*s},{y-40*s} {x+60*s},{y}Z" {st("#ff6a1a", 5*s)}/>')
        o.append(f'<path d="M{x-30*s},{y} Q{x-30*s},{y-30*s} {x-10*s},{y-44*s} Q{x+10*s},{y-24*s} {x+24*s},{y-40*s} Q{x+36*s},{y-16*s} {x+30*s},{y}Z" fill="{GOLD_L}"/>')
        o.append(line(f"M{x-70*s},{y-4*s} L{x+70*s},{y-14*s} M{x-66*s},{y-14*s} L{x+66*s},{y-2*s}", 12 * s, WOOD_D))
    by = y - 60 * s
    o.append(f'<path d="M{x-90*s},{by-70*s} Q{x-96*s},{by+10*s} {x},{by+14*s} Q{x+96*s},{by+10*s} {x+90*s},{by-70*s}Z" {st("#3a3f46", 7*s)}/>')
    o.append(f'<ellipse cx="{x}" cy="{by-70*s}" rx="{92*s}" ry="{18*s}" {st("#2a2e33", 7*s)}/>')
    o.append(f'<ellipse cx="{x}" cy="{by-68*s}" rx="{78*s}" ry="{12*s}" fill="#e8b45a"/>')
    o.append(f'<path d="M{x-60*s},{by-40*s} Q{x-64*s},{by-10*s} {x-30*s},{by}" fill="none" stroke="#6b737d" stroke-width="{7*s}" stroke-linecap="round"/>')
    o.append(line(f"M{x-96*s},{by-64*s} q{-18*s},{-4*s} {-16*s},{14*s} M{x+96*s},{by-64*s} q{18*s},{-4*s} {16*s},{14*s}", 7 * s, INK))
    return "".join(o)


# ---------------------------------------------------------------------------
# Chuvash neighbour, male: felt hat, embroidered shirt, belt, dumb grin
# ---------------------------------------------------------------------------

FELT = "#e9e2d0"


def felt_hat(cx, yb, w, tilt=0):
    """Chuvash men's felt hat: rounded crown, narrow brim."""
    o = (f'<path d="M{cx-w*0.36},{yb} Q{cx-w*0.4},{yb-w*0.55} {cx},{yb-w*0.58} Q{cx+w*0.4},{yb-w*0.55} {cx+w*0.36},{yb}Z" {st(FELT, max(4, w*0.04))}/>'
         + f'<ellipse cx="{cx}" cy="{yb}" rx="{w*0.52}" ry="{w*0.1}" {st(FELT, max(4, w*0.04))}/>'
         + f'<path d="M{cx-w*0.35},{yb-w*0.1} Q{cx},{yb-w*0.04} {cx+w*0.35},{yb-w*0.1}" fill="none" stroke="{RED}" stroke-width="{w*0.06}"/>'
         + line(f"M{cx-w*0.12},{yb-w*0.42} q{w*0.12},{-w*0.08} {w*0.24},0", w * 0.025, "#c9bfa6"))
    return f'<g transform="rotate({tilt} {cx} {yb})">{o}</g>' if tilt else o


def chuvash_man(expr="derp", pose="wave", hat=True):
    """pose: wave | peek (head + shoulders, body runs off the box) | sit."""
    o = []
    if pose in ("wave", "sit"):
        # trousers + boots
        o.append(f'<path d="M140,300 Q134,350 138,372 L192,372 L200,330 L208,372 L262,372 Q266,350 260,300Z" {st("#3b4a5e")}/>')
        o.append(f'<path d="M136,370 h58 v20 h-62Z" {st("#2a2420", 6)}/><path d="M206,370 h58 l4,20 h-62Z" {st("#2a2420", 6)}/>')
        # long shirt
        o.append(f'<path d="M126,206 Q110,280 116,330 L284,330 Q290,280 274,206 Q200,186 126,206Z" {st(MILK)}/>')
        o.append(f'<path d="M190,206 L190,262 M210,206 L210,262" stroke="{RED}" stroke-width="6"/>')
        for k in range(3):
            o.append(_chuvash_motif(200, 226 + k * 22, 0.6))
        for k in range(6):
            o.append(_chuvash_motif(132 + k * 27, 318, 0.55))
        # belt
        o.append(f'<path d="M118,276 Q200,290 282,276 L282,296 Q200,310 118,296Z" {st(RED, 6)}/>')
        o.append(f'<path d="M150,292 l-10,40 l10,-6 l8,8Z" {st(RED, 4)}/>')
        o.append(limb("M132,222 Q100,270 124,306", 22, MILK))
        o.append(f'<circle cx="126" cy="310" r="16" {st(SKIN)}/>')
        if pose == "wave":
            o.append(limb("M268,222 Q318,196 322,130", 22, MILK))
            o.append(f'<circle cx="322" cy="120" r="18" {st(SKIN)}/>')
            o.append(line("M346,92 q12,10 10,26 M352,132 q12,4 16,14", 5))
        else:
            o.append(limb("M268,222 Q296,270 270,300", 22, MILK))
            o.append(piala(262, 318, 1.0))
    else:
        o.append(f'<path d="M116,226 Q200,200 284,226 L294,470 L106,470Z" {st(MILK)}/>')
        o.append(f'<path d="M190,222 L190,300 M210,222 L210,300" stroke="{RED}" stroke-width="6"/>')
        for k in range(3):
            o.append(_chuvash_motif(200, 246 + k * 24, 0.7))
        o.append(f'<circle cx="300" cy="222" r="20" {st(SKIN)}/>')
        o.append(line("M286,208 l-6,-14 M298,200 l0,-16 M312,204 l6,-14", 6))
    # head
    o.append(f'<ellipse cx="200" cy="140" rx="64" ry="66" {st(SKIN)}/>')
    o.append(f'<ellipse cx="136" cy="146" rx="12" ry="18" {st(SKIN, 6)}/><ellipse cx="264" cy="146" rx="12" ry="18" {st(SKIN, 6)}/>')
    # hair tuft + moustache
    o.append(f'<path d="M140,110 q-4,20 4,34 M260,110 q4,20 -4,34" fill="none" stroke="#5a3a20" stroke-width="10" stroke-linecap="round"/>')
    o.append(face(200, 138, 1.35, expr, gap=23, mdy=12))
    o.append(f'<ellipse cx="200" cy="152" rx="13" ry="10" {st(SKIN_S, 4)}/>')
    if hat:
        o.append(felt_hat(200, 92, 150, -8))
    return "".join(o)


# ---------------------------------------------------------------------------
# Puppy in a tiubeteika (greeting-card register), dove, giant Zilant head
# ---------------------------------------------------------------------------

def puppy(expr="joy", fur="#f2e3c6"):
    o = [f'<path d="M110,390 Q100,280 200,270 Q300,280 290,390Z" {st(fur)}/>',
         f'<ellipse cx="200" cy="190" rx="96" ry="86" {st(fur)}/>',
         f'<path d="M110,140 Q60,170 80,260 Q110,250 128,200Z" {st("#b07a4a")}/>',
         f'<path d="M290,140 Q340,170 320,260 Q290,250 272,200Z" {st("#b07a4a")}/>',
         f'<ellipse cx="230" cy="168" rx="30" ry="24" fill="#d9b98a"/>']
    o.append(face(200, 186, 1.5, expr, gap=34))
    o.append(f'<ellipse cx="200" cy="214" rx="16" ry="11" fill="{INK}"/>')
    if expr in ("joy", "happy"):
        o.append(f'<path d="M190,240 q10,26 22,0" fill="#f06b6b" stroke="{INK}" stroke-width="4"/>')
    o.append(tiubeteika(204, 120, 104, RED, tilt=10))
    o.append(f'<ellipse cx="150" cy="378" rx="26" ry="16" {st(fur, 6)}/><ellipse cx="250" cy="378" rx="26" ry="16" {st(fur, 6)}/>')
    return "".join(o)


def dove(x, y, s=1.0, flip_=False, branch=True):
    sx = -s if flip_ else s
    body = (f'<path d="M0,0 Q30,-30 70,-10 Q90,-30 110,-22 Q96,-8 104,4 Q70,30 20,20 Q-20,30 -50,10 Q-20,6 0,0Z" fill="#ffffff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M10,-6 Q-10,-70 40,-90 Q50,-50 60,-12Z" fill="#ffffff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M110,-22 l18,4 l-16,6Z" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="96" cy="-16" r="3.5" fill="{INK}"/>')
    if branch:
        body += (line("M118,-12 q14,14 34,12", 4, "#3a7a2a") + f'<ellipse cx="136" cy="-4" rx="8" ry="4" fill="#5aa04a"/>'
                 + tulip(152, 0, 0.7, RED, GOLD_D, 1))
    return f'<g transform="translate({x},{y}) scale({sx},{s})">{body}</g>'


def zilant_head(expr="angry", mouth="roar", hat=RED):
    """Giant close-up head of Zilant, 400 box; meant to be scaled up to fill half a frame."""
    o = []
    o.append(f'<path d="M60,80 L20,10 L110,50Z" {st(ZBODY)}/><path d="M340,80 L380,10 L290,50Z" {st(ZBODY)}/>')
    o.append(f'<ellipse cx="200" cy="190" rx="170" ry="150" {st(ZBODY)}/>')
    o.append(f'<ellipse cx="200" cy="270" rx="120" ry="80" {st("#3fa56d")}/>')
    o.append(f'<ellipse cx="160" cy="236" rx="10" ry="14" fill="{INK}"/><ellipse cx="240" cy="236" rx="10" ry="14" fill="{INK}"/>')
    o.append(face(200, 140, 2.6, expr, gap=34, blush=True, mdy=-500))
    if mouth == "roar":
        o.append(f'<path d="M110,280 Q200,250 290,280 Q260,360 200,364 Q140,360 110,280Z" fill="#7a1d1d" stroke="{INK}" stroke-width="{OW}"/>')
        for tx in (130, 160, 240, 270):
            o.append(f'<path d="M{tx},{284 if tx in (130,270) else 272} l10,22 l10,-24Z" fill="#fff" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<ellipse cx="200" cy="336" rx="40" ry="16" fill="#f06b6b"/>')
    elif mouth == "open":
        o.append(f'<ellipse cx="200" cy="312" rx="60" ry="44" fill="#7a1d1d" stroke="{INK}" stroke-width="{OW}"/>')
        o.append(f'<ellipse cx="200" cy="336" rx="34" ry="14" fill="#f06b6b"/>')
    else:
        o.append(line("M150,308 Q200,330 250,308", OW))
    o.append(tiubeteika(200, 66, 190, hat, tilt=-6))
    return "".join(o)
