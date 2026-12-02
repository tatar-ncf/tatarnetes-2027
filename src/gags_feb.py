"""February 2027 gags: Shüräle in the data centre.

Same stage as gags.py: 1600x1000, ground line y=950. Registered into gags.GAGS.
"""

import math
import random

import characters as C
import fonts
from gags import (A, speed, burst, bubble, label, drops, scroll, phone, rack, honey, cobweb, fire,
                  rack_hat, zzz, feathers, tears, gift, kolga, coin_carpet, sun_rays, flying_sheet,
                  magnifier, peas_flying, buttons_flying, log_scroll, scorecard, firework)
from kit import (GREEN, GREEN_D, GOLD, GOLD_D, GOLD_L, RED, RED_D, MILK, INK, SKIN,
                 WOOD, WOOD_D, WOOD_L, ICE, SILVER, PEA, st, line, limb, tulip, puff, star4,
                 steam, tiubeteika, sparkles)

SHU = "#8a7a3a"
CABLE_COLS = ("#2f6fb5", "#e0662a", GOLD, "#7b3fa0", GREEN, RED)


# ---------------------------------------------------------------------------
# props
# ---------------------------------------------------------------------------

def cable(d, col="#2f6fb5", w=12):
    return line(d, w + 6, INK) + line(d, w, col)


def long_finger(x, y, x2, y2, bend=0):
    """A very long knobbly Shüräle finger from (x, y) to (x2, y2)."""
    mx, my = (x + x2) / 2 + bend, (y + y2) / 2 - abs(bend) * 0.3
    d = f"M{x},{y} Q{mx:.0f},{my:.0f} {x2},{y2}"
    return line(d, 16, INK) + line(d, 9, SHU) + f'<circle cx="{x2}" cy="{y2}" r="9" {st("#c9b27a", 4)}/>'


def kalfak(cx, yb, w, col=MILK, tilt=0):
    """Tatar women's cap: soft cone ending in a tassel."""
    h = w * 0.9
    b = (f'<path d="M{-w/2},0 Q{-w*0.3},{-h*0.7} {w*0.45},{-h} Q{w*0.2},{-h*0.4} {w/2},0Z" {st(col, 6)}/>'
         f'<rect x="{-w/2-4}" y="-14" width="{w+8}" height="22" rx="8" {st(GOLD, 5)}/>'
         + line(f"M{w*0.45},{-h} q20,10 14,46", 6, GOLD_D) + f'<circle cx="{w*0.45+14}" cy="{-h+46}" r="10" {st(GOLD, 4)}/>')
    return f'<g transform="translate({cx},{yb}) rotate({tilt})">{b}</g>'


def garmun(x, y, s=1.0, rot=0):
    b = [f'<rect x="-40" y="-60" width="34" height="120" rx="6" {st(RED)}/>', f'<rect x="6" y="-60" width="34" height="120" rx="6" {st(RED)}/>']
    for k in range(6):
        b.append(f'<rect x="{-6 + 0}" y="{-58 + k*20}" width="12" height="18" fill="{MILK}" stroke="{INK}" stroke-width="3"/>')
    for k in range(5):
        b.append(f'<circle cx="-23" cy="{-44 + k*22}" r="5" fill="{GOLD_L}"/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{"".join(b)}</g>'


def pillow(x, y, s=1.0, rot=0, col=MILK):
    b = (f'<path d="M-60,-36 Q0,-50 60,-36 Q70,0 60,36 Q0,50 -60,36 Q-70,0 -60,-36Z" {st(col, 6)}/>'
         + tulip(0, 6, 1.4, RED, GOLD))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def red_button(x, gy, s=1.0):
    b = (f'<rect x="-90" y="-180" width="180" height="180" rx="14" {st("#3b4655")}/>'
         f'<ellipse cx="0" cy="-180" rx="80" ry="24" {st("#9aa5b1")}/>'
         f'<path d="M-62,-186 Q-62,-250 0,-250 Q62,-250 62,-186Z" {st(RED)}/>'
         f'<text x="0" y="-90" font-family="{fonts.MONO}" font-weight="bold" font-size="34" text-anchor="middle" fill="{GOLD_L}">DEPLOY</text>')
    return f'<g transform="translate({x},{gy}) scale({s})">{b}</g>'


def blackboard(x, y, w, h, text):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#1f3b2c" stroke="{WOOD_D}" stroke-width="18"/>']
    o.append(f'<text x="{x+w/2}" y="{y+h*0.62}" font-family="{fonts.HEAD}" font-weight="bold" font-size="{h*0.42:.0f}" text-anchor="middle" fill="#f4f1e6" letter-spacing="12">{text}</text>')
    return "".join(o)


def stool(x, gy, w=160):
    return (f'<rect x="{x-w/2}" y="{gy-150}" width="{w}" height="26" rx="8" {st(WOOD)}/>'
            + line(f"M{x-w/2+16},{gy-124} L{x-w/2+4},{gy} M{x+w/2-16},{gy-124} L{x+w/2-4},{gy}", 14, WOOD_D)
            + line(f"M{x-20},{gy-140} l14,30 l-10,20 l16,24", 4, INK))


def binoculars(x, y, s=1.0, rot=0):
    b = (f'<rect x="-46" y="-24" width="40" height="56" rx="12" {st("#2b2f36")}/>'
         f'<rect x="6" y="-24" width="40" height="56" rx="12" {st("#2b2f36")}/>'
         f'<circle cx="-26" cy="32" r="16" {st("#7fd3ff", 5)}/><circle cx="26" cy="32" r="16" {st("#7fd3ff", 5)}/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def towel(x, gy, w):
    return f'<path d="M{x},{gy} L{x+w},{gy} L{x+w-20},{gy-30} L{x+20},{gy-30}Z" {st(MILK, 5)}/>' + line(f"M{x+30},{gy-15} L{x+w-30},{gy-15}", 6, RED)


def birch(x, gy, h):
    o = [f'<rect x="{x-14}" y="{gy-h}" width="28" height="{h}" {st("#f4f1e6", 6)}/>']
    for k in range(int(h / 50)):
        o.append(line(f"M{x-12},{gy-h+20+k*50} l14,4", 6, INK))
    for k, (dx, dy) in enumerate(((-90, 0.2), (80, 0.35), (-70, 0.55))):
        y = gy - h * (1 - dy)
        o.append(line(f"M{x},{y} q{dx*0.5},-30 {dx},-10", 6, INK))
        o.append(f'<ellipse cx="{x+dx}" cy="{y-14}" rx="46" ry="26" fill="#7cc06a" stroke="{INK}" stroke-width="5"/>')
    return "".join(o)


def kazan_holed(x, gy, s=1.0, leak=False):
    o = C.kazan(x, gy, s)
    if leak:
        o += (f'<path d="M{x+40*s},{gy-30*s} q30,40 10,{30+60*s}" fill="none" stroke="#e8b04a" stroke-width="{18*s}" stroke-linecap="round"/>'
              + f'<ellipse cx="{x+60*s}" cy="{gy+6}" rx="{90*s}" ry="14" fill="#e8b04a" stroke="{INK}" stroke-width="4"/>')
    return o


def scissors(x, y, s=1.0, rot=0):
    b = (line("M0,0 L120,-20", 14, SILVER) + line("M0,0 L120,20", 14, SILVER)
         + f'<circle cx="-24" cy="-18" r="18" fill="none" stroke="{RED}" stroke-width="10"/><circle cx="-24" cy="18" r="18" fill="none" stroke="{RED}" stroke-width="10"/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def tape_measure(x1, y, x2):
    o = [f'<rect x="{x1-30}" y="{y-30}" width="60" height="60" rx="14" {st(GOLD)}/>',
         f'<rect x="{x1+30}" y="{y-8}" width="{x2-x1-30}" height="16" fill="{GOLD_L}" stroke="{INK}" stroke-width="3"/>']
    for k in range(int((x2 - x1 - 30) / 20)):
        o.append(line(f"M{x1+40+k*20},{y-8} l0,{8 if k % 5 else 14}", 2, INK))
    return "".join(o)


def chuvash(svg_pose="wave", expr="derp"):
    return C.chuvash_man(expr, svg_pose)


# ---------------------------------------------------------------------------
# the gags
# ---------------------------------------------------------------------------

def g_shurale_arrives(v):
    rnd = random.Random(1)
    o = [rack(120, 950, 300, 760, seed=3), rack(1180, 950, 300, 760, seed=4)]
    # cable thicket
    for k in range(16):
        x0 = rnd.uniform(420, 1180)
        o.append(cable(f"M{x0:.0f},0 Q{x0+rnd.uniform(-200,200):.0f},{rnd.uniform(300,600):.0f} {x0+rnd.uniform(-150,150):.0f},{rnd.uniform(700,950):.0f}",
                       rnd.choice(CABLE_COLS), 9))
    o.append(A(C.shurale("grin", "sneak"), 800, 990, 1.75))
    for (ex, ey) in ((190, 300), (330, 420), (1250, 260), (1400, 520), (210, 640)):
        o.append(f'<ellipse cx="{ex}" cy="{ey}" rx="26" ry="32" fill="#ffffff" stroke="{INK}" stroke-width="5"/><circle cx="{ex+6}" cy="{ey+6}" r="10" fill="{INK}"/>')
    o.append(A(C.kuzak(("shock", "shock", "shock"), "up"), 1400, 950, 0.75) + C.piala(1290, 930, 1.0) + drops(1290, 860, 3, 1.0, "#c48a52"))
    o.append(bubble(470, 160, "Сәлам!", (650, 300), 70, tr="Привет!"))
    return "".join(o)


def g_groundhog(v):
    o = [f'<path d="M560,950 L1040,950 L1000,900 L600,900Z" fill="#3b4655" stroke="{INK}" stroke-width="7"/>',
         f'<g transform="rotate(-30 1100 880)"><rect x="1000" y="860" width="220" height="30" {st("#9aa5b1")}/></g>']
    o.append(A(C.shurale("shock", "sneak"), 800, 1180, 1.6))
    o.append(f'<path d="M560,950 L1040,950 L1040,1000 L560,1000Z" fill="#232a33"/>')
    o.append(f'<ellipse cx="560" cy="955" rx="300" ry="28" fill="#000" opacity="0.35"/>')
    o.append(rack(1180, 950, 260, 700, seed=8) + sun_rays(1310, 330, 90, 14, "#4cff8a"))
    o.append(A(C.kuzak(("worried", "worried", "worried"), "hold"), 280, 950, 0.85)
             + f'<rect x="300" y="560" width="120" height="160" rx="8" {st(MILK)}/>' + line("M320,600 l80,0 M320,630 l80,0 M320,660 l50,0", 5))
    o.append(label(300, 220, "6 атна", 64, GOLD_L, rot=-6))
    o.append(bubble(820, 170, "Тагын алты атна!", (800, 430), 54, shout=True, tr="Ещё шесть недель!"))
    return "".join(o)


def g_tickle_row(v):
    o = []
    for k, x in enumerate((420, 700, 980, 1260)):
        o.append(rack(x, 950, 240, 700, faces="laugh", seed=k, shake=(-1) ** k * 5))
    o.append(A(C.shurale("grin", "tickle"), 250, 950, 1.5))
    for k, x in enumerate((420, 700, 980, 1260)):
        o.append(long_finger(320, 620 - k * 20, x + 30, 480 + k * 40, bend=-60 + k * 30))
    for k in range(6):
        o.append(f'<g transform="translate({500 + k*170},{260 - (k%2)*60}) rotate({k*35})"><rect x="-50" y="-16" width="100" height="32" rx="6" {st("#3b4655", 5)}/></g>')
    o.append(A(C.abi("worried", "offer"), 1480, 950, 0.8))
    o.append(label(820, 120, "ха-ха-ха", 60, GOLD_L, rot=-4))
    o.append(bubble(230, 200, "Кытык-кытык!", (260, 420), 50, tr="Щекотка!"))
    return "".join(o)


def g_finger_cables(v):
    o = [rack(1160, 950, 300, 760, seed=12)]
    o.append(A(C.shurale("shock", "sneak"), 300, 950, 1.3))
    for k in range(7):
        col = CABLE_COLS[k % len(CABLE_COLS)]
        y = 300 + k * 60
        d = f"M380,{560 - k*20} C700,{y-200} 900,{y+200} 1180,{220 + k*80}"
        o.append(cable(d, col, 10) if k % 2 else line(d, 18, INK) + line(d, 11, SHU))
    o.append(A(C.kuzak(("angry", "shout", "angry"), "hold"), 820, 950, 0.95, rot=-12))
    o.append(line("M880,600 L800,560", 18, INK))
    o.append(burst(300, 230, 110, "#ffffff", 14))
    o.append(bubble(310, 140, "Ай! Бу минем бармак!", (330, 330), 46, shout=True, tr="Ай! Это мой палец!"))
    return "".join(o)


def g_log_trap(v):
    o = [f'<g transform="rotate(-8 900 800)"><rect x="700" y="760" width="460" height="110" rx="10" {st("#3b4655")}/>'
         f'<path d="M700,760 L1160,760 L1120,650 L740,700Z" {st("#2b3440")}/></g>']
    o.append(A(C.shurale("cry", "tickle"), 520, 950, 1.35))
    o.append(long_finger(600, 720, 860, 760, 20) + long_finger(610, 700, 900, 740, -10))
    o.append(burst(880, 760, 70, "#ffffff", 10))
    o.append(A(C.kuzak(("smug", "wink", "smug"), "point"), 1330, 950, 0.9))
    o.append(bubble(330, 180, "Кем кысты?", (470, 380), 56, shout=True, tr="Кто защемил?"))
    o.append(bubble(1300, 230, "Былтыр!", (1320, 470), 64, tr="«Прошлогодний»!"))
    return "".join(o)


def g_manicure(v):
    o = [A(C.shurale("worried", "tickle"), 520, 950, 1.4)]
    o.append(A(C.abi("smug", "hips"), 1060, 950, 1.3) + scissors(880, 560, 1.6, 200))
    rnd = random.Random(6)
    for k in range(9):
        x, y = rnd.uniform(700, 1500), rnd.uniform(150, 600)
        o.append(cable(f"M{x:.0f},{y:.0f} q40,{rnd.uniform(-60,60):.0f} 90,{rnd.uniform(-40,40):.0f}", rnd.choice(CABLE_COLS), 7))
    o.append(A(C.kitten("joy"), 1400, 950, 0.6) + cable("M1400,700 q40,-60 90,-40", "#e0662a", 7))
    o.append(bubble(1250, 150, "Тырнакларыңны кис!", (1100, 360), 46, tr="Подстриги ногти!"))
    return "".join(o)


def g_sled_rack(v):
    o = [f'<path d="M0,420 Q500,520 900,860 L1600,900 L1600,1000 L0,1000Z" fill="#ffffff" stroke="#c7d9ea" stroke-width="8"/>']
    o.append(f'<g transform="rotate(26 500 640)"><rect x="300" y="620" width="420" height="50" rx="10" {st("#3b4655")}/>'
             + "".join(f'<circle cx="{330+k*22}" cy="645" r="6" fill="#4cff8a"/>' for k in range(5)) + "</g>")
    o.append(A(C.shurale("joy", "sneak"), 600, 630, 0.9, rot=26))
    o.append(A(C.zilant("joy", chest=False), 450, 540, 0.65, rot=26) + A(C.kuzak(("joy", "shout", "joy"), "up"), 330, 470, 0.55, rot=26))
    o.append(speed(240, 420, 206, 200, 4, 28, "#c7d9ea", 9))
    for k in range(5):
        x = 1000 + k * 120
        o.append(f'<g transform="rotate({70 - k*14} {x} 900)">' + rack(x - 60, 900, 120, 360, seed=k) + "</g>")
    o.append(bubble(950, 170, "Әйдә!", (760, 420), 70, shout=True, tr="Поехали!"))
    return "".join(o)


def g_cold_aisle(v):
    o = [f'<rect x="420" y="120" width="420" height="830" fill="#cfeaff" opacity="0.6"/>']
    o.append(rack(140, 950, 260, 780, seed=21) + rack(860, 950, 260, 780, seed=22))
    o.append(A(C.shurale("sleepy", "sneak"), 630, 950, 1.3))
    o.append(f'<path d="M500,330 L760,330 L740,950 L520,950Z" fill="#bfe6ff" opacity="0.55" stroke="#7fb8e0" stroke-width="6"/>')
    for k in range(6):
        o.append(f'<path d="M{510+k*45},330 l12,{60+k%3*30} l12,-{60+k%3*30}Z" fill="#e8f6ff" stroke="#7fb8e0" stroke-width="3"/>')
    o.append(A(C.samovar("joy", pour=True), 1300, 950, 1.1, flip=True))
    o.append(f'<path d="M1180,620 Q960,560 780,640" fill="none" stroke="#c48a52" stroke-width="14" stroke-linecap="round"/>' + steam(800, 560, 1.0, seed=3))
    o.append(A(C.kuzak(("worried", "joy", "worried"), "hold"), 1450, 950, 0.7))
    o.append(bubble(1250, 180, "Чәй эч, җылын!", (1300, 420), 52, tr="Пей чай, грейся!"))
    return "".join(o)


def g_dns_mixup(v):
    def tag(x, y, t, rot=0):
        return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x-80}" y="{y-26}" width="160" height="46" rx="8" {st(MILK, 5)}/>'
                f'<text x="{x}" y="{y+8}" font-family="{fonts.CAPS}" font-weight="900" font-size="30" text-anchor="middle" fill="{INK}">{t}</text></g>')
    o = [A(C.abi("angry", "hips"), 230, 950, 1.15)]
    o.append(A(C.samovar("joy"), 620, 950, 0.8) + tag(620, 560, "кузак", -8))
    o.append(A(C.atach(crow=True), 860, 950, 0.75) + tag(860, 610, "кузак", 10))
    o.append(A(C.chuvash_man("derp", "wave"), 1100, 950, 0.85) + tag(1100, 540, "кузак", -6))
    o.append(line("M1400,0 L1400,180", 6) + A(C.kuzak(("worried", "worried", "worried"), "up"), 1400, 560, 0.75, rot=180)
             + tag(1400, 380, "самовар", 0))
    o.append(A(C.shurale("wink", "sneak"), 1480, 950, 0.7) + tag(1520, 660, "Әби", 14))
    o.append(bubble(300, 160, "Кузак кайда?", (280, 440), 52, tr="Где Кузак?"))
    o.append(bubble(800, 220, "Монда!", (850, 520), 54, shout=True, tr="Здесь!"))
    return "".join(o)


def g_forest_dc(v):
    o = []
    for k, x in enumerate((180, 520, 860, 1200)):
        o.append(rack(x, 950, 220, 640, seed=30 + k) + birch(x + 110, 330, 300))
    o.append(cable("M290,90 Q600,420 970,80", "#2f6fb5", 10))
    o.append(A(C.shurale("joy", "sneak"), 640, 640, 1.0, rot=-10))
    o.append(A(C.kuzak(("angry", "joy", "angry"), "hold"), 1450, 950, 0.8)
             + line("M1380,620 L1280,900", 10, WOOD_D) + f'<path d="M1280,900 q-120,10 -160,-60 q90,30 160,40Z" {st(SILVER)}/>')
    o.append(f'<path d="M0,950 Q200,880 400,950 Q600,890 800,950 Q1000,880 1200,950 Q1400,890 1600,950Z" fill="#7cc06a" stroke="{INK}" stroke-width="6"/>')
    o.append(bubble(330, 150, "Урман минеке!", (560, 420), 56, shout=True, tr="Лес мой!"))
    return "".join(o)


def g_one_stool(v):
    o = [stool(800, 950, 220)]
    k = 0
    for row, n in enumerate((4, 3, 3, 2)):
        for j in range(n):
            x = 800 + (j - (n - 1) / 2) * 120 + (row % 2) * 10
            y = 800 - row * 150
            o.append(A(C.kuzak(("worried", "shock", "worried") if row < 3 else ("joy", "joy", "joy"), "up"), x, y, 0.42, rot=(k % 3 - 1) * 6))
            k += 1
    o.append(line("M570,560 q-30,40 0,80 M1030,560 q30,40 0,80", 8))
    o.append(A(C.shurale("wink", "sneak"), 1330, 950, 1.1))
    for k in range(3):
        o.append(rack(80 + k * 120, 950, 100, 600 - k * 40, seed=40 + k))
    o.append(label(220, 260, "0 / 12", 54, "#ffffff", family=fonts.MONO))
    o.append(bubble(1250, 170, "Урын юк!", (900, 260), 58, shout=True, tr="Места нет!"))
    return "".join(o)


def g_friday_deploy(v):
    o = [red_button(1150, 950, 1.3)]
    o.append(label(1150, 420, "Җомга 17:59", 54, GOLD_L, family=fonts.MONO))
    o.append(A(C.shurale("smug", "sneak"), 1400, 950, 1.1, flip=True) + long_finger(1300, 620, 1160, 640, -40))
    o.append(A(C.abi("angry", "pin"), 600, 640, 1.1, rot=-50) + speed(300, 640, 200, 220, 4, 30))
    o.append(burst(1080, 560, 70, "#ffffff", 10))
    o.append(bubble(380, 170, "Җомгада юк!", (560, 380), 62, shout=True, tr="Не в пятницу!"))
    return "".join(o)


def g_samovar_cooling(v):
    o = []
    for k, x in enumerate((240, 760, 1280)):
        o.append(rack(x, 950, 220, 620, seed=50 + k))
    for k, x in enumerate((120, 640, 1160)):
        o.append(A(C.samovar("joy", boiling=True), x, 950, 0.55))
        o.append(f'<path d="M{x+40},780 Q{x+80},200 {x+180},300" fill="none" stroke="{SILVER}" stroke-width="18"/>'
                 + f'<path d="M{x+40},780 Q{x+80},200 {x+180},300" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="2 40"/>')
    o.append(A(C.shurale("worried", "tickle"), 1000, 950, 1.15))
    for k, (px, py) in enumerate(((870, 330), (900, 420), (1150, 360), (1180, 300), (1130, 470))):
        o.append(long_finger(1000, 700, px, py, (-1) ** k * 60) + drops(px, py - 30, 2, 0.8))
    o.append(bubble(500, 150, "Тамчы!", (900, 300), 60, shout=True, tr="Капает!"))
    return "".join(o)


def g_valentine(v):
    o = []
    hx, hy, hs = 860, 300, 12
    heart = []
    for k in range(60):
        a = math.pi * 2 * k / 60
        heart.append((hx + 16 * math.sin(a) ** 3 * hs, hy - (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * hs))
    o.append(f'<path d="M{" L".join(f"{x:.0f},{y:.0f}" for x, y in heart)}Z" fill="#ff7eb6" fill-opacity="0.55" stroke="{RED}" stroke-width="10"/>')
    for k in range(0, 60, 3):
        x, y = heart[k]
        o.append(f'<g transform="translate({x:.0f},{y:.0f}) scale(0.15) translate(-200,-250)">{C.echpochmak("love")}</g>')
    o.append(rack(1080, 950, 260, 600, seed=14) + "".join(f'<circle cx="{1110+j*30}" cy="{400+i*52}" r="9" fill="#ff7eb6"/>' for i in range(10) for j in range(2)))
    o.append(kalfak(1210, 356, 230, MILK, 8))
    o.append(f'<ellipse cx="1160" cy="460" rx="30" ry="18" fill="#ff7eb6" opacity="0.8"/><ellipse cx="1280" cy="460" rx="30" ry="18" fill="#ff7eb6" opacity="0.8"/>')
    o.append(A(C.shurale("love", "tickle"), 520, 950, 1.35) + garmun(520, 690, 1.6, -10))
    for k in range(4):
        o.append(f'<text x="{640 + k*40}" y="{620 - k*50}" font-family="{fonts.BODY}" font-weight="bold" font-size="60" fill="{RED}">♪</text>')
    o.append(bubble(250, 170, "Син минем төенем!", (420, 420), 46, tr="Ты мой узел!"))
    return "".join(o)


def g_leader_fight(v):
    o = []
    for k, (x, r, ex) in enumerate(((420, -20, ("angry", "shout", "angry")), (800, 8, ("joy", "angry", "shout")), (1180, 24, ("shout", "angry", "joy")))):
        o.append(A(C.echpochmak(ex), x, 950, 0.95, rot=r))
        o.append(pillow(x + (130 if k != 2 else -130), 770, 1.15, r * 2 + (20 if k != 2 else -20)))
    o.append(feathers(800, 300, 30, 5))
    for k in range(6):
        o.append(f'<g transform="translate({200 + k*240},{180 + (k%2)*60}) rotate({k*25-40})"><rect x="-40" y="-26" width="80" height="52" {st(MILK, 4)}/>'
                 f'<text x="0" y="10" font-family="{fonts.CAPS}" font-weight="900" font-size="24" text-anchor="middle" fill="{GREEN}">ӘЙЕ</text></g>')
    o.append(A(C.shurale("grin", "tickle"), 1480, 950, 0.75))
    o.append(bubble(800, 110, "Лидер кем?!", (800, 300), 56, shout=True, tr="Кто лидер?!"))
    return "".join(o)


def g_shurale_oncall(v):
    o = [A(C.shurale("cry", "tickle"), 800, 950, 1.6)]
    for k in range(10):
        a = math.radians(-170 + k * 18)
        x, y = 800 + math.cos(a) * 560, 520 + math.sin(a) * 420
        o.append(long_finger(800 + math.cos(a) * 120, 520, x, y, 30) + phone(x, y - 50, 1.0, math.degrees(a) + 90))
    o.append(A(C.zilant("sleepy", chest=False), 980, 640, 0.5) + zzz(1050, 360, 0.8))
    o.append(bubble(250, 820, "Мин дежурный!", (560, 760), 50, tr="Я дежурный!"))
    return "".join(o)


def g_neighbour_cluster(v):
    o = [f'<rect x="0" y="760" width="1600" height="30" {st(WOOD)}/>']
    for k in range(17):
        o.append(f'<path d="M{k*100},950 L{k*100},700 L{k*100+40},670 L{k*100+80},700 L{k*100+80},950Z" {st(WOOD_L, 6)}/>')
    for k in range(4):
        o.append(pillow(1320, 900 - k * 80, 1.4, (k % 2) * 6 - 3, ("#ffffff", "#ffe3f1", "#ffffff", "#ffe3f1")[k]))
    o.append(A(C.chuvash_man("derp", "wave"), 1150, 950, 1.0))
    o.append(rack(240, 950, 240, 560, seed=17))
    o.append(cable("M1320,560 Q900,200 700,640 Q600,800 470,620", "#e0662a", 12))
    o.append(A(C.shurale("joy", "sneak"), 720, 760, 0.95))
    o.append(bubble(1340, 170, "Күршеләр, чәй бармы?", (1210, 420), 44, tr="Соседи, чай есть?"))
    return "".join(o)


def g_kazan_raid(v):
    o = []
    for k in range(5):
        o.append(kazan_holed(380 + k * 200, 950 - (k % 2) * 0, 0.95, leak=(k == 3)))
        o.append(f'<rect x="{330 + k*200}" y="520" width="100" height="40" rx="8" {st("#3b4655", 4)}/>'
                 f'<text x="{380 + k*200}" y="548" font-family="{fonts.MONO}" font-weight="bold" font-size="24" text-anchor="middle" fill="#4cff8a">disk{k}</text>')
    o.append(cable("M380,560 Q780,380 1180,560", "#2f6fb5", 8))
    o.append(A(C.abi("worried", "hips"), 1450, 950, 1.0) + tears(1430, 500, 1, 0.8))
    o.append(A(C.shurale("smug", "sneak"), 160, 950, 1.0))
    o.append(bubble(1150, 160, "Казан тишек!", (1100, 420), 56, shout=True, tr="Казан дырявый!"))
    return "".join(o)


def g_backup_tickle(v):
    o = [C.sandyk(900, 950, 420, 180) + label(900, 870, "backup", 40, GOLD_L, family=fonts.MONO)]
    o.append(A(C.zilant("joy", chest=False), 900, 790, 1.2))
    o.append(A(C.shurale("grin", "tickle"), 420, 950, 1.2) + long_finger(500, 720, 760, 780, 20))
    o.append(f'<path d="M820,450 C660,420 560,360 470,320 C520,380 470,400 420,380 C500,450 620,470 760,500Z" {st("#ff6a1a", 7)}/>')
    o.append(fire(440, 320, 0.6))
    o.append(label(1250, 300, "ха-ха-ха!", 58, GOLD_L, rot=8))
    o.append(bubble(250, 170, "Ай!", (380, 320), 70, shout=True))
    return "".join(o)


def g_tea_fingers(v):
    o = [A(C.shurale("joy", "tickle"), 800, 950, 1.3)]
    for k in range(10):
        a = math.radians(-160 + k * 15.5)
        x, y = 800 + math.cos(a) * 520, 560 + math.sin(a) * 300
        o.append(long_finger(800 + math.cos(a) * 100, 600, x, y, 20) + C.piala(x, y - 6, 0.9))
    o.append(A(C.samovar("joy", pour=True), 1320, 360, 0.7, rot=150))
    o.append(f'<path d="M1250,280 Q1150,200 1010,330" fill="none" stroke="#c48a52" stroke-width="10" stroke-linecap="round"/>')
    o.append(A(C.abi("joy", "offer"), 1420, 950, 1.0) + C.chakchak(300, 950, 2.4))
    o.append(bubble(1380, 520, "Кунак бул!", (1410, 660), 48, tr="Будь гостем!"))
    return "".join(o)


def g_mother_tongue(v):
    o = [blackboard(330, 110, 940, 260, "Ә Ө Ү Җ Ң Һ")]
    for k, x in enumerate((180, 460, 1000, 1280)):
        o.append(rack(x, 950, 200, 480, seed=60 + k))
        o.append(f'<ellipse cx="{x+100}" cy="600" rx="44" ry="30" fill="#4cff8a" stroke="{INK}" stroke-width="5"/>')
    o.append(A(C.shurale("happy", "sneak"), 800, 950, 1.0))
    o.append(A(C.kuzak(("joy", "shout", "joy"), "point"), 640, 950, 0.6) + line("M690,640 L850,330", 6, WOOD_D))
    o.append(bubble(1460, 470, "Ә! Ө! Ү!", (1380, 560), 46, shout=True))
    return "".join(o)


def g_shurale_scale(v):
    o = []
    for k in range(9):
        x = 120 + k * 170
        s = 0.55 + (k % 3) * 0.08
        o.append(A(C.shurale(("grin", "joy", "smug")[k % 3], "tickle"), x, 950, s, rot=(-1) ** k * 6))
    o.append(rack(1370, 950, 200, 420, seed=70) + puff(1470, 470, 80, "#9aa5b1", 0.9) + puff(1420, 400, 60, "#9aa5b1", 0.8))
    o.append(label(1460, 640, "HPA", 50, RED, family=fonts.MONO, stroke=INK))
    o.append(label(700, 300, "×9", 110, GOLD_L))
    o.append(bubble(300, 160, "Без күп!", (300, 520), 60, shout=True, tr="Нас много!"))
    return "".join(o)


def g_gate_guard(v):
    o = [f'<rect x="560" y="300" width="40" height="650" {st(WOOD_D)}/><rect x="1000" y="300" width="40" height="650" {st(WOOD_D)}/>',
         f'<path d="M520,300 Q800,160 1080,300 L1080,340 L520,340Z" {st(GREEN_D)}/>' + tulip(800, 290, 2.4, RED, GOLD)]
    for k, x in enumerate((420, 1180)):
        o.append(A(C.kuzak(("angry", "angry", "angry"), "hold"), x, 950, 0.85) + C.rolling_pin(x - 20, 700, x + 90, 520))
    # Shüräle in a pea-pod costume: a big green pod with the horn sticking out
    o.append(A(C.shurale("smug", "sneak"), 800, 950, 1.15))
    o.append(f'<path d="M670,945 Q630,700 800,680 Q970,700 930,945Z" {st(GREEN)}/>' + "".join(f'<circle cx="800" cy="{760 + k*70}" r="34" {st(PEA, 6)}/>' for k in range(3))
             + tiubeteika(800, 560, 150, GREEN_D, tilt=-10) + C.ichigi(740, 950, 1.0, RED, -1) + C.ichigi(860, 950, 1.0, RED, 1))
    o.append(bubble(250, 170, "Тукта! Кем бар?", (400, 440), 50, shout=True, tr="Стой! Кто идёт?"))
    return "".join(o)


def g_long_fork(v):
    o = []
    for k, x in enumerate((420, 700, 980)):
        o.append(rack(x, 950, 220, 640, seed=80 + k))
    o.append(A(C.shurale("smug", "tickle"), 190, 950, 1.0))
    o.append(long_finger(250, 700, 1380, 560, -30) + line("M1380,560 l60,-30 M1380,560 l66,-6 M1380,560 l60,18", 7, SILVER))
    o.append(f'<g transform="translate(1420,560) scale(0.3) translate(-200,-250)">{C.echpochmak("shock")}</g>')
    o.append(tape_measure(320, 900, 1300) + label(810, 860, "999 ms", 48, GOLD_L, family=fonts.MONO))
    o.append(A(C.kuzak(("shock", "shock", "shock"), "up"), 1450, 950, 0.7))
    o.append(bubble(1250, 160, "Озын бармак!", (1360, 360), 52, tr="Длинный палец!"))
    return "".join(o)


def g_kuresh_shurale(v):
    o = [towel(380, 950, 840)]
    o.append(A(C.shurale("angry", "tickle"), 640, 940, 1.35, rot=14))
    o.append(A(C.zilant("angry", chest=False), 960, 940, 1.35, rot=-14, flip=True))
    o.append(A(C.koreshche("shout", "kamzol"), 1380, 950, 0.9) + line("M1420,560 L1500,420", 10) + f'<rect x="1470" y="380" width="90" height="56" rx="8" {st(GREEN)}/>')
    o.append(rack(80, 950, 200, 500, seed=90) + coin_carpet(40, 320, 950, 80, 4))
    o.append(bubble(1300, 160, "Хәләл!", (1380, 400), 70, shout=True, tr="Чистая победа!"))
    return "".join(o)


def g_ticket_scroll(v):
    o = [C.sandyk(300, 950, 300, 160)]
    o.append(f'<path d="M380,800 Q700,760 900,820 Q1200,900 1600,780 L1600,840 Q1200,960 900,880 Q700,820 380,860Z" {st(MILK, 6)}/>')
    for k in range(18):
        x = 420 + k * 66
        o.append(line(f"M{x},{820 + 30*math.sin(k/3)} l30,0", 4, "#6b4a2a"))
    o.append(A(C.kuzak(("shock", "worried", "shock"), "hold"), 640, 760, 0.7) + binoculars(690, 520, 1.0, -20))
    o.append(A(C.shurale("smug", "sneak"), 1460, 820, 0.6))
    o.append(label(300, 680, "∞", 90, GOLD_L))
    o.append(bubble(820, 170, "Ахыры юк!", (680, 400), 62, shout=True, tr="Конца нет!"))
    return "".join(o)


def g_honey_flood(v):
    o = [A(C.shurale("joy", "tickle"), 400, 760, 1.2) + C.chakchak(400, 760, 3.2)]
    o.append(honey("M0,1000 L0,700 Q200,640 400,720 Q600,780 800,700 Q1000,640 1200,720 Q1400,780 1600,700 L1600,1000Z"))
    o.append(f'<g transform="rotate(-8 900 690)"><rect x="780" y="680" width="240" height="24" rx="6" {st(SILVER)}/></g>' + A(C.kuzak(("joy", "shout", "joy"), "up"), 900, 690, 0.6, rot=-8))
    o.append(A(C.abi("worried", "hips"), 1350, 780, 1.0) + A(C.samovar("shock"), 1350, 380, 0.5))
    o.append(bubble(800, 170, "Бал агып чыкты!", (900, 470), 52, shout=True, tr="Мёд потёк!"))
    return "".join(o)


def g_bye_february(v):
    o = [flying_sheet(800, 470, 2.4, -10, "ФЕВРАЛЬ", "28")]
    o.append(A(C.shurale("joy", "tickle"), 800, 470, 0.9, rot=-10))
    o.append(speed(560, 470, 170, 240, 4, 30, "#ffffff", 9))
    o.append(A(C.atach(crow=True), 300, 900, 0.8, flip=True) + line("M330,800 L520,860", 6, WOOD_D))
    o.append(f'<path d="M520,860 L860,860 L840,920 L540,920Z" {st(RED)}/>' + line("M500,930 L880,930", 8, GOLD_D))
    o.append(A(C.kuzak(("joy", "joy", "wink"), "wave"), 600, 870, 0.4) + A(C.abi("joy", "offer"), 700, 870, 0.4) + A(C.zilant("joy", chest=False), 800, 870, 0.4))
    o.append(bubble(1250, 170, "Сау бул, февраль!", (1000, 330), 50, tr="Прощай, февраль!"))
    return "".join(o)


FEB = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith("g_")}
