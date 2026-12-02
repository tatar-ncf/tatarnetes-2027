"""May 2027 gags: kystybyi month, everything wrapped in sidecars.

Same stage as gags.py: 1600x1000, ground line y=950.
"""

import math
import random

import characters as C
import fonts
from kit import (GREEN, GREEN_D, GOLD, GOLD_D, GOLD_L, RED, MILK, INK, WOOD, WOOD_D, SILVER,
                 st, line, limb, tulip, steam, tiubeteika, face, puff)
from gags import A, speed, burst, bubble, label, drops, rack, flying_sheet, zzz, scroll, hammock, catapult, sun_rays
from gags_feb import cable, kalfak, birch, long_finger, CABLE_COLS
from gags_mar import bucket, WATER, sunglasses, paper_boat
from gags_apr import letter_tile, fork, scales

DOUGH = "#f0c27a"
DOUGH_D = "#c48a3a"
from gags import feathers


def _spots(x, y, w, h, seed=0, n=6):
    rnd = random.Random(seed)
    return "".join(f'<circle cx="{x + rnd.uniform(-w/2.6, w/2.6):.0f}" cy="{y + rnd.uniform(h*0.15, h*0.85):.0f}" r="{w*0.02+3:.0f}" fill="{DOUGH_D}"/>' for _ in range(n))


def wrap(x, gy, w, h, inner="", seed=0):
    """A kystybyi rolled around whatever `inner` draws, like a blanket: the head of `inner` (about h tall) peeks out."""
    back = f'<path d="M{x-w*0.5},{gy} Q{x-w*0.62},{gy-h*0.72} {x},{gy-h*0.7} Q{x+w*0.62},{gy-h*0.72} {x+w*0.5},{gy}Z" {st(DOUGH, 8)}/>'
    edge = f'<path d="M{x-w*0.55},{gy-h*0.3} Q{x},{gy-h*0.48} {x+w*0.55},{gy-h*0.36} L{x+w*0.55},{gy-h*0.28} Q{x},{gy-h*0.4} {x-w*0.55},{gy-h*0.22}Z" fill="#fff6e0" stroke="{INK}" stroke-width="6"/>'
    front = (f'<path d="M{x-w*0.56},{gy-h*0.26} Q{x},{gy-h*0.44} {x+w*0.56},{gy-h*0.32} Q{x+w*0.62},{gy-h*0.06} {x+w*0.45},{gy} '
             f'Q{x},{gy+h*0.06} {x-w*0.45},{gy} Q{x-w*0.62},{gy-h*0.06} {x-w*0.56},{gy-h*0.26}Z" {st(DOUGH, 8)}/>'
             + line(f"M{x-w*0.4},{gy-h*0.24} Q{x-w*0.15},{gy-h*0.12} {x},{gy}", 6, DOUGH_D) + _spots(x, gy - h * 0.3, w, h * 0.3, seed))
    return back + inner + edge + front


def kys(x, gy, s=1.0, expr="happy", rot=0, legs=True, hat=None):
    """A standalone kystybyi character: a folded half-moon flatbread with a face and ichigi."""
    b = []
    if legs:
        b.append(C.ichigi(-40, 0, 0.8, RED, -1) + C.ichigi(40, 0, 0.8, RED, 1))
    b.append(f'<path d="M-120,-20 Q-130,-190 0,-200 Q130,-190 120,-20 Q0,10 -120,-20Z" {st(DOUGH, 8)}/>')
    b.append(f'<path d="M-118,-30 Q0,-4 118,-30" fill="none" stroke="#fff6e0" stroke-width="12"/>' + line("M-118,-30 Q0,-4 118,-30", 4, INK))
    b.append(line("M-90,-150 Q-60,-110 -70,-60", 5, DOUGH_D))
    b.append(face(10, -110, 1.3, expr))
    if hat:
        b.append(hat)
    return f'<g transform="translate({x},{gy}) rotate({rot}) scale({s})">{"".join(b)}</g>'


def kys_flag(x, gy, s, col, expr="joy"):
    return kys(x, gy, s, expr) + line(f"M{x+90*s},{gy-60*s} L{x+90*s},{gy-330*s}", 6) + f'<path d="M{x+90*s},{gy-330*s} l{90*s},{25*s} l{-90*s},{25*s}Z" {st(col, 4)}/>'


def leash(x1, y1, x2, y2):
    return line(f"M{x1},{y1} Q{(x1+x2)/2},{max(y1,y2)+60} {x2},{y2}", 5, RED)


def tin_can(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,-50 L40,-50 L50,50 L-50,50Z" {st(DOUGH, 6)}/><ellipse cx="0" cy="-50" rx="40" ry="12" fill="#fff6e0" stroke="{INK}" stroke-width="5"/></g>'


def bee(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="22" ry="16" {st(GOLD_L, 4)}/>'
            + line("M-6,-15 L-6,15 M6,-15 L6,15", 5) + f'<ellipse cx="-4" cy="-20" rx="12" ry="8" fill="#ffffff" stroke="{INK}" stroke-width="3" opacity="0.9"/></g>')


def bell(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,40 Q-40,-40 0,-44 Q40,-40 40,40Z" {st(GOLD)}/><circle cx="0" cy="48" r="12" {st(GOLD_D, 4)}/>{line("M0,-44 L0,-80", 8, RED)}</g>'


def moto(x, gy, s=1.0):
    b = (f'<circle cx="-150" cy="-50" r="50" fill="#2b2f36" stroke="{INK}" stroke-width="8"/><circle cx="150" cy="-50" r="50" fill="#2b2f36" stroke="{INK}" stroke-width="8"/>'
         f'<path d="M-150,-50 L-40,-120 L100,-120 L150,-50" fill="none" stroke="{RED}" stroke-width="22"/>'
         + line("M100,-120 L130,-200 L170,-210", 12))
    return f'<g transform="translate({x},{gy}) scale({s})">{b}</g>'


def apple_tree(x, gy, h):
    o = [line(f"M{x},{gy} L{x},{gy-h*0.5}", 28, WOOD_D)]
    rnd = random.Random(int(x))
    for k in range(6):
        o.append(f'<circle cx="{x + rnd.uniform(-h*0.25, h*0.25):.0f}" cy="{gy - h*0.6 - rnd.uniform(0, h*0.3):.0f}" r="{h*0.18:.0f}" {st("#5fae4a", 6)}/>')
    for k in range(14):
        o.append(f'<circle cx="{x + rnd.uniform(-h*0.36, h*0.36):.0f}" cy="{gy - h*0.5 - rnd.uniform(0, h*0.45):.0f}" r="9" fill="#ffd9e8" stroke="{INK}" stroke-width="2"/>')
    return "".join(o)


# ---------------------------------------------------------------------------

def g_may_parade(v):
    o = []
    cols = [RED, GREEN, GOLD, "#2f6fb5", RED]
    for k in range(5):
        o.append(kys_flag(260 + k * 210, 950, 0.75, cols[k], ("joy", "happy", "wink", "joy", "happy")[k]))
    o.append(A(C.zilant("joy", chest=False), 1330, 950, 0.85) + f'<ellipse cx="1260" cy="760" rx="60" ry="40" {st(RED)}/>')
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up"), 120, 950, 0.75))
    o.append(f'<rect x="20" y="380" width="260" height="110" rx="10" {st(MILK)}/>' + tulip(150, 470, 3, RED, GOLD))
    o.append(bubble(900, 170, "Әйдә!", (800, 560), 70, tr="Вперёд!"))
    return "".join(o)


def g_picnic_wrap(v):
    o = [f'<path d="M200,950 L1400,950 L1300,860 L300,860Z" fill="#ffffff" stroke="{INK}" stroke-width="6"/>']
    o.append(f'<path d="M200,950 L1400,950 L1300,860 L300,860Z" fill="url(#carpet)" opacity="0.5"/>')
    o.append(wrap(480, 900, 300, 360, A(C.samovar("joy"), 480, 860, 0.8), 1))
    o.append(wrap(800, 900, 220, 200, A(C.kitten("joy"), 800, 870, 0.5), 2))
    o.append(wrap(1080, 900, 200, 150, C.piala(1080, 860, 1.4), 3))
    o.append(A(C.abi("joy", "hips"), 1400, 950, 0.95))
    o.append(bubble(300, 170, "Барысын да төр!", (480, 520), 52, tr="Заверни всё!"))
    return "".join(o)


def g_kys_leash(v):
    o = [A(C.kuzak(("shock", "shout", "shock"), "up"), 760, 950, 1.1, rot=-24)]
    pos = [(1120, 950, "joy"), (1320, 900, "shout"), (1480, 950, "wink"), (420, 950, "joy")]
    for k, (x, y, e) in enumerate(pos):
        o.append(kys(x, y, 0.7, e, rot=(-1) ** k * 10) + leash(760, 640, x - 20, y - 100))
    o.append(line("M600,700 Q760,820 900,700 Q760,600 620,760", 6, RED))
    o.append(A(C.abi("shock", "push"), 200, 950, 0.95, rot=-10) + line("M260,640 L420,850", 6, RED))
    o.append(A(C.atach(crow=True), 1000, 950, 0.7, rot=-20) + feathers(1000, 640, 8, 3))
    o.append(speed(1500, 800, 0, 100, 3, 26, INK, 6))
    o.append(bubble(330, 170, "Ул минем белән!", (680, 520), 52, tr="Он со мной!"))
    return "".join(o)


def g_dough_mesh(v):
    xs = (180, 620, 1060)
    o = [rack(x, 950, 300, 760, seed=40 + k) for k, x in enumerate(xs)]
    for a, b in ((0, 1), (1, 2), (0, 2)):
        x1, x2 = xs[a] + 300, xs[b]
        y = 420 + a * 90 + b * 30
        o.append(line(f"M{x1},{y} Q{(x1+x2)/2},{y+120} {x2},{y+40}", 22, INK) + line(f"M{x1},{y} Q{(x1+x2)/2},{y+120} {x2},{y+40}", 14, DOUGH))
    o.append(kys(560, 560, 0.35, "joy", legs=False) + kys(1000, 620, 0.35, "wink", legs=False))
    o.append(A(C.kuzak(("smug", "smug", "smug"), "point"), 1460, 950, 0.8))
    o.append(bubble(800, 150, "Камыр челтәр!", (760, 440), 56, tr="Тестяная сеть!"))
    return "".join(o)


def g_giant_pin(v):
    o = [f'<ellipse cx="800" cy="930" rx="640" ry="40" fill="{DOUGH}" stroke="{INK}" stroke-width="8"/>']
    o.append(f'<path d="M560,930 L1060,930 L1040,900 L580,900Z" fill="#3b4655" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<ellipse cx="800" cy="935" rx="190" ry="30" {st(GREEN, 7)}/>' + "".join(f'<circle cx="{720+k*80}" cy="935" r="20" fill="#8fd16a" stroke="{INK}" stroke-width="4"/>' for k in range(3))
             + f'<g transform="translate(1000,900) rotate(-20)">{tiubeteika(0, 0, 120, GREEN_D)}</g>')
    o.append(f'<rect x="240" y="740" width="1120" height="120" rx="60" {st("#e2b06e", 10)}/>' + line("M180,800 L240,800 M1360,800 L1420,800", 30, WOOD_D))
    o.append(A(C.abi("angry", "push"), 1500, 950, 1.0))
    o.append(A(C.zilant("joy", chest=False), 120, 950, 0.85, rot=-14))
    for k in range(3):
        o.append(A(C.echpochmak(("shock", "shout", "shock")), 440 + k * 200, 700, 0.6, rot=-20 + k * 20) + speed(440 + k * 200, 520, 90, 80, 3, 20, INK, 5))
    o.append(burst(800, 700, 70, "#ffffff", 10))
    o.append(bubble(330, 170, "Юка булсын!", (420, 520), 56, tr="Пусть будет тонким!"))
    return "".join(o)


def g_kys_init(v):
    o = [f'<rect x="760" y="300" width="340" height="650" {st("#7a4a22", 10)}/>',
         f'<g transform="skewY(-8)"><rect x="1100" y="440" width="70" height="650" {st("#5a3214", 8)}/></g>']
    o.append(kys(1200, 950, 0.7, "shout") + line("M1250,830 L1270,700", 12, DOUGH))
    o.append(A(C.echpochmak(("shock", "shout", "shock")), 920, 950, 1.7))
    o.append(A(C.abi("angry", "push"), 900, 520, 0.7, rot=-10))
    o.append(A(C.kuzak(("angry", "shout", "angry"), "hug"), 560, 950, 1.0, rot=20) + speed(420, 700, 180, 100, 3, 26, INK, 6))
    for k in range(3):
        o.append(A(C.echpochmak(("worried", "worried", "worried")), 120 + k * 130, 950, 0.6))
    o.append(burst(800, 640, 60, "#ffffff", 10))
    o.append(bubble(1320, 170, "Мин беренче!", (1200, 740), 56, tr="Я первый!"))
    return "".join(o)


def g_chuvash_kys(v):
    o = [A(C.chuvash_man("derp", "wave", hat=False), 1000, 950, 1.2)]
    o.append(wrap(1000, 520, 260, 150, C.felt_hat(1000, 500, 200), 7))
    o.append(A(C.kuzak(("shock", "worried", "shock"), "shrug"), 400, 950, 1.0))
    o.append(f'<ellipse cx="460" cy="960" rx="140" ry="20" fill="#ffffff" stroke="{INK}" stroke-width="6"/>')
    o.append(bubble(330, 170, "Ә кайда минеке?", (380, 480), 52, tr="А где мой?"))
    return "".join(o)


def g_wrapped_samovar(v):
    o = [wrap(760, 950, 520, 560, A(C.samovar("smug"), 760, 900, 1.2), 8)]
    o.append(line("M1020,720 Q1100,740 1120,780", 26, INK) + line("M1020,720 Q1100,740 1120,780", 16, GOLD))
    o.append(line("M1120,790 L1120,880", 12, "#c48a52") + C.piala(1120, 950, 1.6))
    o.append(A(C.kuzak(("shock", "joy", "shock"), "up"), 1400, 950, 0.85))
    o.append(bubble(330, 170, "Чәй дә төрелгән!", (560, 470), 52, tr="И чай завёрнут!"))
    return "".join(o)


def g_kys_hammock(v):
    o = [apple_tree(220, 950, 700), apple_tree(1380, 950, 700)]
    o.append(hammock(300, 1300, 560, 90))
    o.append(wrap(800, 760, 560, 200, A(C.kuzak(("sleepy", "sleepy", "sleepy"), "rest"), 640, 760, 0.55, rot=-80), 9))
    o.append(zzz(1000, 560, 1.4))
    o.append(bubble(500, 200, "Рәхәт!", (700, 560), 64, tr="Хорошо!"))
    return "".join(o)


def g_wrapped_rack(v):
    o = [rack(600, 950, 400, 760, seed=10)]
    o.append(wrap(800, 950, 560, 640, "", 10))
    rnd = random.Random(10)
    for k in range(10):
        o.append(f'<circle cx="{rnd.uniform(620, 980):.0f}" cy="{rnd.uniform(640, 900):.0f}" r="10" fill="#4cff8a" stroke="{INK}" stroke-width="3"/>')
    o.append(A(C.kuzak(("joy", "joy", "joy"), "hug"), 1300, 950, 0.9))
    o.append(bubble(330, 170, "Җылы!", (600, 480), 70, tr="Тепло!"))
    return "".join(o)


def g_potato_pipeline(v):
    o = [f'<rect x="80" y="640" width="560" height="40" rx="20" {st("#9aa5b1")}/>']
    for k in range(6):
        o.append(f'<ellipse cx="{130+k*90}" cy="620" rx="34" ry="26" fill="#c8a06a" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<rect x="640" y="640" width="300" height="310" {st(SILVER)}/>' + A(C.zilant("angry", chest=False), 790, 640, 0.7))
    o.append(line("M940,860 Q1100,880 1160,800", 30, INK) + line("M940,860 Q1100,880 1160,800", 20, "#fff6e0"))
    o.append(wrap(1260, 950, 280, 260, "", 11))
    o.append(A(C.abi("joy", "hips"), 1480, 950, 0.8))
    o.append(bubble(330, 170, "Тутыр!", (720, 470), 70, tr="Начиняй!"))
    return "".join(o)


def g_beehive_rack(v):
    o = [rack(560, 950, 300, 620, seed=12)]
    for k in range(10):
        o.append(bee(500 + (k * 137) % 600, 260 + (k * 89) % 360, 1.2))
    o.append(A(C.abi("smug", "hips"), 1180, 950, 1.0) + f'<path d="M1100,440 Q1180,380 1260,440 L1240,560 Q1180,590 1120,560Z" fill="#ffffff" opacity="0.5" stroke="{INK}" stroke-width="4"/>')
    o.append(A(C.samovar("smug", boiling=True), 1420, 950, 0.7) + steam(1420, 560, 1.2, seed=12))
    o.append(A(C.kuzak(("shock", "shock", "shock"), "up"), 250, 950, 0.85))
    o.append(bubble(330, 170, "Бал!", (820, 400), 70, tr="Мёд!"))
    return "".join(o)


def g_log_sidecar(v):
    o = [f'<path d="M180,700 Q600,620 900,760 T1500,700 L1500,760 Q1200,820 900,820 T180,760Z" fill="{MILK}" stroke="{INK}" stroke-width="6"/>']
    for k in range(12):
        o.append(line(f"M{240+k*100},{720+(k%3)*12} l60,0", 4, "#9aa5b1"))
    for k in range(3):
        x = 300 + k * 420
        o.append(A(C.echpochmak(("shock", "shout", "shock") if k == 1 else ("joy", "smug", "joy")), x, 950, 0.9, rot=(0, 30, 0)[k]))
        o.append(kys(x + 200, 950, 0.55, "smug") + leash(x + 60, 800, x + 160, 880))
    o.append(A(C.kuzak(("shock", "shout", "shock"), "up"), 1420, 950, 0.9, rot=-30) + burst(1360, 760, 60, "#ffffff", 10))
    o.append(bubble(330, 170, "Язып бар!", (300, 620), 64, tr="Записывай!"))
    return "".join(o)


def g_finger_wraps(v):
    o = [A(C.shurale("shock", "tickle"), 800, 950, 1.6)]
    for (x, y) in ((560, 560), (600, 610), (520, 620), (1060, 540), (1100, 600), (1020, 600)):
        o.append(kys(x, y, 0.18, "joy", legs=False))
    o.append(A(C.echpochmak(("joy", "shout", "joy")), 420, 950, 0.8, rot=-10) + A(C.kitten("joy"), 1200, 950, 0.6))
    o.append(line("M470,700 L540,620", 6) + line("M1200,780 L1080,640", 6))
    o.append(A(C.abi("angry", "pin"), 1430, 950, 1.0) + A(C.kuzak(("joy", "joy", "joy"), "point"), 180, 950, 0.85))
    o.append(birch(60, 950, 800))
    o.append(bubble(330, 170, "Бармакларым җылы!", (680, 460), 48, tr="Пальцам тепло!"))
    return "".join(o)


def g_kys_boat(v):
    o = [f'<rect x="0" y="760" width="1600" height="240" fill="#3d9bd6"/>']
    o.append(wrap(800, 820, 640, 220, A(C.kuzak(("joy", "shout", "joy"), "hold"), 760, 840, 0.6), 15))
    o.append(line("M600,720 L460,900", 12, WOOD_D) + line("M940,720 L1080,900", 12, WOOD_D))
    o.append(A(C.zilant("smug", chest=False), 1000, 760, 0.45))
    o.append(bubble(330, 200, "Йөзәбез!", (640, 560), 64, tr="Плывём!"))
    return "".join(o)


def g_kys_sunbed(v):
    o = [f'<g transform="rotate(-12 800 880)">' + wrap(800, 920, 700, 160, "", 16) + "</g>"]
    o.append(A(C.zilant("sleepy", chest=False), 760, 860, 0.9, rot=-70) + sunglasses(640, 690, 1.0, -70))
    o.append(A(C.kitten("joy"), 1350, 950, 0.6) + sunglasses(1350, 790, 0.5))
    o.append(bubble(1250, 170, "Кояш, җылыт!", (1000, 560), 52, tr="Солнце, грей!"))
    return "".join(o)


def g_tin_phone(v):
    o = [A(C.kuzak(("joy", "shout", "joy"), "hold"), 240, 950, 1.0) + tin_can(270, 660, 1.2)]
    o.append(line("M330,660 Q560,560 780,620 Q960,700 1240,620", 6))
    o.append(A(C.zilant("dizzy", chest=False), 780, 950, 0.95))
    o.append(A(C.atach(), 1000, 690, 0.45) + A(C.kitten("joy"), 560, 760, 0.5, rot=-20))
    o.append(A(C.abi("shock", "hips"), 1330, 950, 1.0) + tin_can(1250, 620, 1.2))
    o.append(A(C.echpochmak(("worried", "worried", "worried")), 1500, 950, 0.6))
    for k in range(3):
        o.append(label(600 + k * 200, 420 - k * 30, "...", 50, MILK))
    o.append(bubble(800, 170, "Ишетәсеңме?", (400, 560), 60, tr="Слышишь?"))
    return "".join(o)


def g_dough_rise(v):
    o = [f'<path d="M0,1000 L0,520 Q200,380 420,460 Q600,300 820,420 Q1040,280 1240,400 Q1440,300 1600,420 L1600,1000Z" {st(DOUGH, 10)}/>']
    o.append(_spots(800, 600, 1400, 400, 18, 18))
    o.append(f'<g transform="translate(560,0)">{A(C.kuzak(("shock", "shout", "shock"), "up"), 300, 760, 0.9)}</g>')
    o.append(f'<path d="M0,1000 L0,620 Q400,560 800,640 Q1200,560 1600,620 L1600,1000Z" {st(DOUGH, 10)}/>')
    o.append(A(C.abi("shock", "pin"), 1380, 640, 0.7))
    o.append(bubble(330, 170, "Камыр күпте!", (700, 420), 56, shout=True, tr="Тесто поднялось!"))
    return "".join(o)


def g_kys_postman(v):
    o = [rack(200, 950, 220, 520, seed=19), rack(1200, 950, 220, 520, seed=20)]
    o.append(kys(760, 950, 0.9, "joy") + f'<path d="M640,820 L880,820 L860,940 L660,940Z" {st("#2f6fb5")}/>' + line("M650,830 L860,700", 8, "#2f6fb5"))
    for k in range(4):
        o.append(f'<g transform="translate({500+k*200},{360+(k%2)*80}) rotate({-20+k*12})"><rect x="-50" y="-34" width="100" height="68" {st(MILK, 5)}/>'
                 + line("M-50,-34 L0,6 L50,-34", 5) + "</g>")
    o.append(speed(560, 880, 180, 100, 3, 24, INK, 6))
    o.append(bubble(800, 160, "Хат!", (780, 300), 70, tr="Письмо!"))
    return "".join(o)


def g_layers(v):
    o = [A(C.kuzak(("worried", "joy", "worried"), "hold"), 360, 950, 1.0)]
    for k in range(3):
        o.append(f'<g transform="translate({760+k*230},{700+k*40}) rotate({-30+k*20})"><path d="M-110,0 Q0,-100 110,0 Q0,40 -110,0Z" {st(DOUGH, 7)}/></g>')
    o.append(wrap(1300, 950, 300, 260, A(C.echpochmak(("shock", "shock", "shock")), 1300, 930, 0.5), 20))
    o.append(bubble(330, 170, "Тагын бер катлау!", (420, 480), 50, tr="Ещё один слой!"))
    return "".join(o)


def g_kys_catapult(v):
    o = [catapult(160, 950), rack(1000, 950, 220, 680, seed=21), rack(1260, 950, 220, 680, seed=22)]
    o.append(kys(700, 400, 0.45, "joy", rot=30, legs=False) + kys(880, 300, 0.45, "shout", rot=60, legs=False) + kys(1080, 260, 0.45, "joy", rot=90, legs=False))
    o.append(speed(600, 470, 210, 140, 3, 30, "#ffffff", 7))
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up"), 640, 950, 0.75))
    o.append(bubble(330, 170, "Очтык!", (450, 520), 70, tr="Полетели!"))
    return "".join(o)


def g_kys_wedding(v):
    o = [f'<rect x="300" y="800" width="1000" height="150" {st(MILK)}/>']
    o.append(kys(680, 800, 0.9, "love", hat=kalfak(10, -190, 140, MILK, -10)))
    o.append(kys(920, 800, 0.9, "love", hat=tiubeteika(10, -170, 150, GREEN_D, tilt=8)))
    for k in range(6):
        o.append(f'<circle cx="{560+k*90}" cy="300" r="20" fill="{RED}" stroke="{INK}" stroke-width="4"/>')
    o.append(A(C.abi("joy", "offer"), 180, 950, 0.9) + A(C.zilant("love", chest=False), 1450, 950, 0.8))
    o.append(label(800, 200, "♥", 120, "#ff7eb6"))
    o.append(bubble(1250, 380, "Котлыйбыз!", (1050, 620), 52, tr="Поздравляем!"))
    return "".join(o)


def g_towel_wrap(v):
    o = []
    for k, (x, ch) in enumerate(((360, C.kuzak(("joy", "joy", "joy"), "rest")), (800, C.zilant("joy", chest=False)), (1240, C.echpochmak(("joy", "joy", "joy"))))):
        o.append(wrap(x, 950, 300, 300, A(ch, x, 950, 0.7), 23 + k))
        o.append(C.piala(x + 150, 950, 1.3) + steam(x + 150, 860, 0.7, seed=k))
    o.append(bubble(800, 170, "Җиңел пар!", (800, 560), 60, tr="С лёгким паром!"))
    return "".join(o)


def g_moto_sidecar(v):
    o = [moto(600, 950, 1.3)]
    o.append(A(C.kuzak(("joy", "shout", "joy"), "hold"), 600, 820, 0.8))
    o.append(wrap(1060, 950, 340, 320, A(C.abi("joy", "hips"), 1060, 920, 0.7), 24))
    o.append(f'<circle cx="1060" cy="930" r="50" fill="#2b2f36" stroke="{INK}" stroke-width="8"/>')
    o.append(speed(220, 820, 180, 160, 4, 30, INK, 7))
    o.append(bubble(330, 170, "Әйдә, әби!", (560, 500), 60, tr="Поехали, бабушка!"))
    return "".join(o)


def g_last_bell(v):
    o = []
    for k, ch in enumerate("ӘӨҮҖҢҺ"):
        x = 300 + k * 170
        o.append(letter_tile(x, 870, ch) + tiubeteika(x, 800, 110, [GREEN_D, RED, "#1d5fa8"][k % 3], tilt=-10 + k * 4))
    o.append(A(C.zilant("joy", chest=False), 1380, 950, 0.9) + bell(1270, 560, 1.4))
    o.append(line("M1240,520 l-30,-30 M1300,520 l30,-30", 5))
    o.append(bubble(330, 170, "Сау бул, мәктәп!", (420, 760), 52, tr="Прощай, школа!"))
    return "".join(o)


def g_dough_quota(v):
    o = [scales(800, 950, 10)]
    o.append(f'<ellipse cx="550" cy="760" rx="40" ry="24" fill="#fff6e0" stroke="{INK}" stroke-width="5"/>'
             + f'<ellipse cx="1050" cy="680" rx="80" ry="40" fill="#fff6e0" stroke="{INK}" stroke-width="5"/>')
    for k in range(5):
        o.append(kys(160 + k * 110, 950, 0.5, ("happy", "worried", "shout", "happy", "joy")[k]))
    o.append(A(C.kuzak(("wink", "smug", "wink"), "hug"), 1050, 660, 0.45))
    o.append(A(C.abi("angry", "pin"), 1350, 950, 1.0) + burst(1150, 560, 60, "#ffffff", 10))
    o.append(A(C.zilant("joy", chest=False), 1520, 950, 0.6))
    o.append(bubble(330, 170, "Һәркемгә бер кисәк!", (560, 560), 46, tr="Каждому по куску!"))
    return "".join(o)


def g_liveness_poke(v):
    o = [kys(900, 700, 1.0, "shock", legs=True, rot=-14) + speed(900, 480, 90, 100, 3, 26, INK, 6)]
    o.append(A(C.kuzak(("shock", "smug", "shock"), "point"), 420, 950, 1.0) + fork(640, 760, 1.2, 70))
    o.append(A(C.zilant("shock", chest=False, fire=True), 1300, 950, 1.0, flip=True) + burst(780, 760, 60, "#ffd36b", 10))
    o.append(A(C.echpochmak(("dizzy", "shout", "dizzy")), 1120, 950, 0.7, rot=40) + A(C.atach(crow=True), 160, 950, 0.7))
    o.append(birch(1500, 950, 800))
    o.append(bubble(330, 170, "Тереме?", (420, 520), 64, tr="Живой?"))
    return "".join(o)


def g_cutting_board(v):
    o = [f'<rect x="240" y="840" width="1000" height="110" rx="20" {st("#e2b06e", 10)}/>']
    for k in range(5):
        x = 360 + k * 190
        o.append(kys(x, 880, 0.5, "shock" if k != 2 else "worried", rot=(-15 if k < 2 else 15 if k > 2 else 0), legs=False))
    o.append(f'<path d="M760,380 L800,380 L800,820 L760,820Z" {st(SILVER)}/>' + f'<rect x="750" y="300" width="60" height="90" rx="10" {st(WOOD_D)}/>')
    o.append(A(C.abi("smug", "hips"), 1420, 950, 0.95))
    o.append(bubble(330, 170, "Бусына тимә!", (700, 760), 52, tr="Этого не трогай!"))
    return "".join(o)


def g_sack_practice(v):
    o = []
    for k in range(3):
        o.append(f'<g opacity="{0.3 + k*0.35:.2f}">' + wrap(400 + k * 300, 950 - k * 80, 260, 260, A(C.kuzak(("joy", "shout", "joy"), "up"), 400 + k * 300, 870 - k * 80, 0.6), 29) + "</g>")
    o.append(speed(1200, 700, 30, 100, 3, 26, INK, 6))
    o.append(A(C.abi("joy", "offer"), 1400, 950, 0.85))
    o.append(bubble(330, 170, "Күнегәбез!", (400, 520), 60, tr="Тренируемся!"))
    return "".join(o)


def g_all_wrapped(v):
    o = [wrap(1150, 950, 500, 500, "", 30)]
    o.append(wrap(400, 950, 300, 300, A(C.zilant("joy", chest=False), 400, 920, 0.6), 31))
    o.append(wrap(780, 950, 180, 220, A(C.atach(), 780, 930, 0.45), 32))
    o.append(wrap(1420, 200, 160, 120, sun_rays(1420, 150, 90, 12, "#ffd84a") + f'<circle cx="1420" cy="150" r="60" {st("#ffd84a", 6)}/>', 33))
    o.append(bubble(330, 170, "Барысы да төрелгән!", (420, 560), 48, tr="Всё завёрнуто!"))
    return "".join(o)


def g_bye_may(v):
    o = [kys(1000, 950, 1.0, "joy")]
    o.append(wrap(1000, 760, 260, 220, flying_sheet(1000, 660, 1.1, 0, "МАЙ", "31"), 34))
    o.append(speed(1200, 880, 0, 100, 3, 26, INK, 6))
    o.append(A(C.kuzak(("joy", "joy", "wink"), "wave"), 400, 950, 0.95))
    o.append(bubble(330, 170, "Сау бул, май!", (420, 480), 56, tr="Прощай, май!"))
    return "".join(o)


GAGS_MONTH = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith("g_")}
