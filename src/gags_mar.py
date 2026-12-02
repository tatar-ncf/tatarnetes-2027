"""March 2027 gags: spring thaw, Nauruz on the 21st, kalfak-ops on the 8th.

Same stage as gags.py: 1600x1000, ground line y=950. Registered into gags.GAGS.
"""

import math
import random

import characters as C
import fonts
from gags import A, speed, burst, bubble, label, drops, rack, sun_rays, flying_sheet, tears, zzz, cobweb, kolga
from gags_feb import long_finger, kalfak, birch, tape_measure, stool
from kit import (GREEN, GREEN_D, GOLD, GOLD_D, GOLD_L, RED, RED_D, MILK, INK,
                 WOOD, WOOD_D, SILVER, st, line, tulip, puff, steam, tiubeteika, sparkles)

WATER = "#7fc8f0"


# ---------------------------------------------------------------------------
# props
# ---------------------------------------------------------------------------

def starling(x, y, s=1.0, flip=False, beak_open=False):
    sx = -s if flip else s
    b = (f'<path d="M-50,0 Q-20,-40 30,-30 Q60,-30 70,-10 Q50,0 60,10 Q20,30 -30,20 L-80,30 L-70,6Z" {st("#2a2f45", 5)}/>'
         f'<path d="M-20,-10 Q0,-50 30,-40 Q20,-10 10,4Z" {st("#3b4466", 4)}/>'
         f'<circle cx="44" cy="-16" r="6" fill="#ffffff"/><circle cx="46" cy="-16" r="3" fill="{INK}"/>'
         + (f'<path d="M66,-12 l26,-8 l-20,8 l20,6Z" {st(GOLD, 3)}/>' if beak_open else f'<path d="M66,-12 l26,2 l-26,6Z" {st(GOLD, 3)}/>')
         + "".join(f'<circle cx="{-30+k*18}" cy="{4+(k%2)*6}" r="3" fill="#cfd6ff"/>' for k in range(5)))
    return f'<g transform="translate({x},{y}) scale({sx},{s})">{b}</g>'


def icicle(x, y, h, w=46, expr="cry", seed=0):
    rnd = random.Random(seed)
    o = [f'<path d="M{x-w/2},{y} L{x+w/2},{y} L{x+3},{y+h} L{x-3},{y+h}Z" fill="#dff3ff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>',
         line(f"M{x-w*0.2},{y+8} L{x-2},{y+h*0.7}", 4, "#ffffff")]
    fy = y + h * 0.25
    if expr == "cry":
        o.append(f'<path d="M{x-12},{fy} q4,-6 8,0 M{x+4},{fy} q4,-6 8,0" fill="none" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M{x-6},{fy+16} q6,-6 12,0" fill="none" stroke="{INK}" stroke-width="3"/>')
    else:
        o.append(f'<circle cx="{x-7}" cy="{fy}" r="3" fill="{INK}"/><circle cx="{x+7}" cy="{fy}" r="3" fill="{INK}"/>'
                 f'<path d="M{x-6},{fy+10} q6,6 12,0" fill="none" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M{x},{y+h+14+rnd.uniform(0,30):.0f} q-8,14 0,20 q8,-6 0,-20Z" fill="{WATER}" stroke="{INK}" stroke-width="3"/>')
    return "".join(o)


def bucket(x, gy, w=150, txt="", col="#9aa5b1"):
    h = w * 0.85
    o = (f'<path d="M{x-w/2},{gy-h} L{x+w/2},{gy-h} L{x+w*0.38},{gy} L{x-w*0.38},{gy}Z" {st(col)}/>'
         f'<ellipse cx="{x}" cy="{gy-h}" rx="{w/2}" ry="{w*0.12}" fill="{WATER}" stroke="{INK}" stroke-width="7"/>'
         f'<path d="M{x-w/2},{gy-h} Q{x},{gy-h-w*0.8} {x+w/2},{gy-h}" fill="none" stroke="{INK}" stroke-width="6"/>')
    if txt:
        o += f'<text x="{x}" y="{gy-h*0.35}" font-family="{fonts.MONO}" font-weight="bold" font-size="{w*0.26:.0f}" text-anchor="middle" fill="{INK}">{txt}</text>'
    return o


def jar(x, gy, s=1.0, col="#c0392b", txt=""):
    b = (f'<rect x="-40" y="-110" width="80" height="110" rx="14" fill="{col}" stroke="{INK}" stroke-width="6"/>'
         f'<rect x="-34" y="-104" width="16" height="80" rx="8" fill="#ffffff" opacity="0.35"/>'
         f'<rect x="-46" y="-130" width="92" height="26" rx="6" {st(GOLD, 5)}/>'
         f'<path d="M-46,-130 L-30,-150 L-10,-130 L10,-150 L30,-130 L46,-150 L46,-130Z" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
         f'<rect x="-30" y="-74" width="60" height="34" rx="4" {st(MILK, 3)}/>')
    if txt:
        b += f'<text x="0" y="-50" font-family="{fonts.MONO}" font-weight="bold" font-size="18" text-anchor="middle" fill="{INK}">{txt}</text>'
    return f'<g transform="translate({x},{gy}) scale({s})">{b}</g>'


def sunglasses(x, y, s=1.0, rot=0):
    b = (f'<path d="M-62,-14 L-8,-14 L-12,14 Q-36,26 -58,12Z" fill="{INK}"/>'
         f'<path d="M8,-14 L62,-14 L58,12 Q36,26 12,14Z" fill="{INK}"/>'
         + line("M-8,-8 L8,-8", 6) + line("M-50,-6 l16,0", 4, "#5a6a80") + line("M20,-6 l16,0", 4, "#5a6a80"))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def floe(x, y, w, rot=0, seed=0):
    rnd = random.Random(seed)
    pts = []
    for k in range(9):
        a = math.pi * 2 * k / 9
        r = w / 2 * rnd.uniform(0.82, 1.08)
        pts.append(f"{x + math.cos(a)*r:.0f},{y + math.sin(a)*r*0.26:.0f}")
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x-w/2},{y} L{x-w/2},{y+30} L{x+w/2},{y+30} L{x+w/2},{y}Z" fill="#9cc6e0" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{" L".join(pts)}Z" fill="#f2faff" stroke="{INK}" stroke-width="6"/></g>')


def paper_boat(x, y, s=1.0, col=MILK, txt=""):
    b = (f'<path d="M-70,0 L70,0 L50,30 L-50,30Z" {st(col, 5)}/>'
         f'<path d="M-30,0 L0,-60 L30,0Z" {st(col, 5)}/>')
    if txt:
        b += f'<text x="0" y="22" font-family="{fonts.MONO}" font-weight="bold" font-size="22" text-anchor="middle" fill="{INK}">{txt}</text>'
    return f'<g transform="translate({x},{y}) scale({s})">{b}</g>'


def galosh(x, y, s=1.0, rot=0, col="#22262b"):
    b = f'<path d="M-50,20 Q-54,-20 0,-24 Q56,-20 56,20Z" {st(col, 5)}/><path d="M-30,-14 Q0,-30 30,-14" fill="none" stroke="#c0392b" stroke-width="5"/>'
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def needle(x1, y1, x2, y2):
    return line(f"M{x1},{y1} L{x2},{y2}", 12, INK) + line(f"M{x1},{y1} L{x2},{y2}", 6, SILVER) + f'<circle cx="{x1}" cy="{y1}" r="6" fill="none" stroke="{INK}" stroke-width="3"/>'


def quilt(x, y, w, h, rot=0, seed=3):
    rnd = random.Random(seed)
    cols = [RED, GOLD, GREEN, "#2f6fb5", MILK, "#e0662a", "#7b3fa0"]
    n = 3
    o = []
    for i in range(n):
        for j in range(n):
            o.append(f'<rect x="{x+i*w/n}" y="{y+j*h/n}" width="{w/n}" height="{h/n}" fill="{rnd.choice(cols)}" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="8" stroke-dasharray="18 10"/>')
    return f'<g transform="rotate({rot} {x+w/2} {y+h/2})">{"".join(o)}</g>'


def rug(x, y, w, h, rot=0):
    o = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#9c2a2a" stroke="{INK}" stroke-width="8"/>'
         f'<rect x="{x+20}" y="{y+20}" width="{w-40}" height="{h-40}" fill="none" stroke="{GOLD}" stroke-width="8"/>'
         + tulip(x + w / 2, y + h / 2 + 30, 3, GOLD, GOLD_D))
    return f'<g transform="rotate({rot} {x+w/2} {y})">{o}</g>'


def big_kazan(x, gy, w):
    return (f'<path d="M{x-w/2},{gy-w*0.45} Q{x-w/2},{gy} {x},{gy} Q{x+w/2},{gy} {x+w/2},{gy-w*0.45}Z" {st("#2b2f36", 10)}/>'
            f'<ellipse cx="{x}" cy="{gy-w*0.45}" rx="{w/2}" ry="{w*0.1}" fill="#e8c07a" stroke="{INK}" stroke-width="10"/>'
            + "".join(f'<circle cx="{x-w*0.3+k*w*0.12}" cy="{gy-w*0.45+(k%2)*8-4}" r="7" fill="#c48a3a"/>' for k in range(6)))


def sun_face(x, y, r, tilt=-14):
    return (sun_rays(x, y, r * 1.1, 16, "#ffd84a")
            + f'<circle cx="{x}" cy="{y}" r="{r}" {st("#ffd84a", 8)}/>'
            + f'<circle cx="{x-r*0.35}" cy="{y-r*0.05}" r="{r*0.09}" fill="{INK}"/><circle cx="{x+r*0.35}" cy="{y-r*0.05}" r="{r*0.09}" fill="{INK}"/>'
            + f'<path d="M{x-r*0.4},{y+r*0.3} Q{x},{y+r*0.65} {x+r*0.4},{y+r*0.3}" fill="none" stroke="{INK}" stroke-width="7"/>'
            + f'<ellipse cx="{x-r*0.6}" cy="{y+r*0.25}" rx="{r*0.14}" ry="{r*0.08}" fill="#ff9a7a"/><ellipse cx="{x+r*0.6}" cy="{y+r*0.25}" rx="{r*0.14}" ry="{r*0.08}" fill="#ff9a7a"/>'
            + tiubeteika(x + r * 0.1, y - r * 0.75, r * 1.3, GREEN_D, tilt=tilt))


def roof(x, y, w):
    return (f'<path d="M{x},{y} L{x+w},{y} L{x+w-60},{y-120} L{x+60},{y-120}Z" {st("#3e6f9e")}/>'
            f'<path d="M{x-10},{y} L{x+w+10},{y} L{x+w+10},{y+24} L{x-10},{y+24}Z" {st("#8a5a2b")}/>')


# ---------------------------------------------------------------------------
# the gags
# ---------------------------------------------------------------------------

def g_snow_evict(v):
    o = [sun_face(1320, 230, 120)]
    o.append(A(C.kar_kyzy("cry"), 620, 950, 1.35))
    o.append(C.sandyk(900, 950, 300, 150) + "".join(f'<g transform="translate({830+k*50},{790-k%2*20})">{C.snowflake_(0, 0, 26)}</g>' for k in range(4)))
    o.append(A(C.kuzak(("smug", "worried", "smug"), "hold"), 1260, 950, 0.95)
             + f'<rect x="1205" y="660" width="120" height="150" rx="6" {st(MILK)}/>'
             + f'<text x="1265" y="700" font-family="{fonts.MONO}" font-weight="bold" font-size="22" text-anchor="middle" fill="{RED}">EVICT</text>'
             + line("M1225,730 l80,0 M1225,758 l80,0 M1225,786 l50,0", 5))
    o.append(bubble(330, 220, "Мин китәм!", (520, 520), 64, tr="Я ухожу!"))
    return "".join(o)


def g_icicle_pods(v):
    o = [roof(80, 330, 1440)]
    for k in range(9):
        x = 170 + k * 150
        o.append(icicle(x, 354, 140 + (k * 53) % 120, 54, "cry" if k % 3 else "smile", k))
    o.append(A(C.kuzak(("worried", "shock", "worried"), "up"), 760, 950, 1.0) + bucket(760, 690, 170, "PVC"))
    o.append(A(C.kitten("joy"), 1300, 950, 0.7) + drops(1300, 700, 3, 1.2, WATER))
    o.append(bubble(1250, 120, "Эрим!", (1020, 470), 60, tr="Таю!"))
    return "".join(o)


def g_dc_flood(v):
    o = [rack(80, 950, 260, 760, seed=31) + rack(1260, 950, 260, 760, seed=32)]
    o.append(f'<rect x="0" y="720" width="1600" height="280" fill="{WATER}" opacity="0.75"/>')
    for k in range(9):
        o.append(f'<path d="M{k*190},{730+k%2*12} q40,-20 90,0 t90,0" fill="none" stroke="#ffffff" stroke-width="6"/>')
    o.append(f'<g transform="rotate(-6 800 760)"><rect x="520" y="740" width="560" height="44" rx="8" {st("#3b4655")}/>'
             + "".join(f'<circle cx="{560+k*26}" cy="762" r="6" fill="#4cff8a"/>' for k in range(6)) + "</g>")
    for k, x in enumerate((640, 790, 940)):
        o.append(A(C.echpochmak(("shock", "joy", "worried")[k:k + 1] * 3), x, 750, 0.55, rot=-6))
    o.append(A(C.zilant("joy", chest=False), 1130, 800, 0.8))
    o.append(line("M1090,560 L1010,860", 14, WOOD_D) + f'<ellipse cx="1004" cy="870" rx="34" ry="22" {st(SILVER)}/>')
    o.append(bubble(330, 180, "Су басты!", (560, 600), 64, shout=True, tr="Затопило!"))
    return "".join(o)


def g_jam_backup(v):
    o = []
    cols = ["#c0392b", "#e0662a", "#7b3fa0", "#c0392b", GOLD]
    for r in range(4):
        y = 950 - r * 200
        o.append(f'<rect x="760" y="{y}" width="760" height="20" {st(WOOD)}/>')
        for k in range(6):
            o.append(jar(820 + k * 120, y, 1.0, cols[(k + r) % 5], f"0{3-r if r<3 else 1}.0{k+1}"[-5:]))
    o.append(A(C.abi("joy", "offer"), 460, 950, 1.35))
    o.append(jar(560, 640, 1.2, "#e0662a", "NEW"))
    o.append(bubble(300, 180, "Киләсе кышка!", (420, 470), 56, tr="На следующую зиму!"))
    return "".join(o)


def g_puddle_jump(v):
    o = [f'<ellipse cx="760" cy="930" rx="380" ry="50" fill="{WATER}" stroke="#5aa8d8" stroke-width="8"/>']
    rnd = random.Random(5)
    for k in range(24):
        a = math.radians(rnd.uniform(200, 340))
        r = rnd.uniform(160, 520)
        o.append(f'<path d="M{760+math.cos(a)*r:.0f},{880+math.sin(a)*r*0.9:.0f} q-10,20 0,28 q10,-8 0,-28Z" fill="{WATER}" stroke="{INK}" stroke-width="4"/>')
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up", legs="stand"), 760, 820, 1.0))
    o.append(speed(760, 520, 270, 120, 3, 40, "#ffffff", 8))
    o.append(A(C.abi("shock", "hips"), 230, 950, 1.0) + drops(200, 520, 4, 1.4, WATER))
    o.append(A(C.zilant("shock", chest=False), 1300, 950, 0.85) + A(C.kitten("shock"), 1500, 950, 0.55))
    o.append(label(760, 140, "ШАП!", 110, GOLD_L, rot=-6))
    o.append(bubble(250, 170, "Ай-һай!", (240, 470), 56, tr="Ой-ой!"))
    return "".join(o)


def g_seedlings(v):
    o = [f'<rect x="200" y="760" width="1200" height="30" {st(WOOD)}/>']
    cols = [GREEN_D, RED, "#1d5fa8", GOLD_D, "#7b3fa0", "#e0662a", GREEN_D]
    for k in range(7):
        x = 280 + k * 150
        o.append(line(f"M{x},{740} q-10,-80 4,-150", 10, "#3fa34d") + f'<path d="M{x},{690} q-50,-10 -60,-50 q40,0 60,40Z" {st("#3fa34d", 4)}/>')
        o.append(tulip(x + 4, 600, 1.6, RED if k % 2 else GOLD_L, GOLD_D) + tiubeteika(x + 4, 548, 70, cols[k], tilt=-12 + k * 4))
        o.append(C.piala(x, 760, 1.4, tea=False))
    o.append(A(C.samovar("joy", pour=True), 1380, 740, 0.9, flip=False))
    o.append(A(C.abi("joy", "pour"), 1480, 950, 0.95))
    o.append(bubble(330, 170, "Үсегез!", (380, 520), 64, tr="Растите!"))
    return "".join(o)


def g_kalfak_sewing(v):
    o = [stool(800, 950, 220) + kalfak(800, 840, 420, MILK, -6)]
    o.append(A(C.kuzak(("worried", "joy", "worried"), "hold"), 360, 950, 0.95) + needle(420, 640, 520, 560))
    o.append(line("M520,560 Q680,520 720,700", 5, RED))
    o.append(A(C.zilant("joy", chest=False), 1260, 950, 0.9) + needle(1150, 640, 1050, 700))
    o.append(A(C.shurale("smug", "sneak"), 1460, 950, 0.95) + long_finger(1490, 690, 1180, 360, -80))
    o.append(f'<circle cx="1170" cy="350" r="14" fill="none" stroke="{INK}" stroke-width="5"/>' + line("M1170,350 Q1000,330 900,560", 4, RED))
    o.append(bubble(300, 170, "Әниләргә!", (380, 480), 60, tr="Для мам!"))
    return "".join(o)


def g_kalfak_ops(v):
    o = [f'<rect x="440" y="110" width="720" height="110" rx="20" {st(RED, 10)}/>'
         f'<text x="800" y="196" font-family="{fonts.CAPS}" font-weight="900" font-size="80" text-anchor="middle" fill="{GOLD_L}">КАЛФАК-OPS</text>']
    for k, (x, ch) in enumerate(((180, C.abi("joy", "hips")), (420, C.su_anasy("smug", combing=False)), (660, C.kar_kyzy("happy")))):
        o.append(f'<path d="M{x-110},950 L{x-110},560 Q{x},470 {x+110},560 L{x+110},950Z" {st(GOLD, 8)}/>'
                 f'<rect x="{x-130}" y="800" width="260" height="60" rx="14" {st(RED_D, 8)}/>')
        o.append(A(ch, x, 870, 0.85))
        o.append(kalfak(x + 8, 870 - 0.85 * 290, 120, [MILK, "#7fd3c0", "#e8b8d0"][k], -10))
    o.append(rack(900, 950, 220, 600, seed=8) + A(C.kuzak(("worried", "joy", "worried"), "point"), 1080, 950, 0.75))
    o.append(A(C.zilant("joy", chest=False, prop="piala"), 1260, 950, 0.7))
    o.append(A(C.koreshche("grin", "kamzol", rip=False), 1450, 950, 0.8)
             + "".join(tulip(1400 + k * 26, 590 - k % 2 * 20, 1.4, RED, GOLD) for k in range(5)))
    o.append(bubble(380, 340, "Бүген без ял итәбез!", (220, 560), 40, tr="Сегодня мы отдыхаем!"))
    return "".join(o)


def g_dishes(v):
    o = []
    rnd = random.Random(9)
    y = 940
    for k in range(18):
        w = rnd.uniform(200, 280)
        x = 640 + rnd.uniform(-24, 24) + k * 3
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w/2:.0f}" ry="18" {st(MILK, 5)}/>'
                 f'<ellipse cx="{x:.0f}" cy="{y-4:.0f}" rx="{w/2-30:.0f}" ry="8" fill="none" stroke="{RED}" stroke-width="4"/>')
        y -= 44
    o.append(C.piala(660, y + 10, 1.4))
    o.append(f'<rect x="960" y="760" width="360" height="190" rx="10" {st(SILVER)}/><rect x="990" y="780" width="300" height="80" rx="20" fill="{WATER}" stroke="{INK}" stroke-width="6"/>')
    o.append(A(C.kuzak(("sleepy", "sleepy", "sleepy"), "rest"), 1140, 860, 0.55, rot=70) + zzz(1220, 640, 1.2))
    o.append(A(C.abi("smug", "hips"), 300, 950, 1.1))
    o.append(bubble(300, 160, "Ә савытлар?", (300, 450), 60, tr="А посуда?"))
    return "".join(o)


def g_starlings(v):
    o = []
    for k, x in enumerate((280, 620, 960)):
        o.append(rack(x, 950, 280, 760, seed=40 + k))
        for j in range(3):
            yy = 320 + j * 200 + (k % 2) * 60
            o.append(f'<path d="M{x+30},{yy+40} Q{x+140},{yy+80} {x+250},{yy+40} L{x+240},{yy+60} Q{x+140},{yy+100} {x+40},{yy+60}Z" fill="#a07a4a" stroke="{INK}" stroke-width="5"/>')
            o.append(starling(x + 140, yy + 20, 0.9, flip=(j + k) % 2 == 1, beak_open=(j == 1)))
    o.append(A(C.kuzak(("smug", "smug", "smug"), "hold"), 1420, 950, 0.95)
             + f'<rect x="1360" y="640" width="130" height="90" rx="8" {st(GOLD_L)}/>'
             + f'<text x="1425" y="700" font-family="{fonts.MONO}" font-weight="bold" font-size="32" text-anchor="middle" fill="{INK}">3/3</text>')
    o.append(starling(1300, 200, 1.3, True, True) + starling(1460, 280, 1.0, True))
    o.append(bubble(1240, 90, "Без кайттык!", (1300, 180), 48, tr="Мы вернулись!"))
    return "".join(o)


def g_ice_split(v):
    o = [floe(420, 900, 640, -5, 1), floe(1180, 900, 640, 6, 2)]
    o.append(f'<path d="M760,860 L790,900 L770,930 L810,960 L790,1000 L840,1000 L820,960 L850,930 L830,900 L850,860Z" fill="#3d7fae" stroke="{INK}" stroke-width="6"/>')
    o.append(A(C.kuzak(("shout", "angry", "shout"), "point"), 420, 900, 1.0, rot=-5))
    o.append(A(C.echpochmak(("angry", "shout", "angry")), 1180, 900, 1.0, rot=6, flip=True))
    o.append(bubble(330, 150, "Мин лидер!", (420, 450), 60, shout=True, tr="Я лидер!"))
    o.append(bubble(1270, 150, "Юк, мин!", (1180, 480), 60, shout=True, tr="Нет, я!"))
    return "".join(o)


def g_birch_sap(v):
    o = []
    xs = (200, 420, 1180, 1380, 1520)
    for x in xs:
        o.append(birch(x, 950, 820))
    o.append(A(C.shurale("joy", "tickle"), 800, 950, 1.3))
    o.append(big_kazan(800, 950, 360))
    for k, x in enumerate(xs):
        y = 520 + (k % 3) * 60
        o.append(long_finger(800 + (-1 if x < 800 else 1) * 60, 640, x, y, bend=(-1) ** k * 40))
        o.append(line(f"M{x},{y} Q{(x+800)/2},{y+260} {800 + (x-800)*0.15:.0f},{780}", 7, "#e8f6ff") )
    o.append(bubble(300, 150, "Каен суы!", (560, 420), 60, tr="Берёзовый сок!"))
    return "".join(o)


def g_zilant_molt(v):
    o = []
    rnd = random.Random(13)
    for k in range(5):
        x = 260 + k * 60
        y = 950 - k * 18
        o.append(f'<path d="M{x-90},{y} Q{x},{y-60-k*6} {x+90},{y} Z" fill="#7aa86a" stroke="{INK}" stroke-width="6" opacity="{0.6 + k*0.08:.2f}"/>')
        o.append(f'<text x="{x}" y="{y-12}" font-family="{fonts.MONO}" font-weight="bold" font-size="22" text-anchor="middle" fill="{INK}">L{k+1}</text>')
    o.append(A(C.zilant("smug", "stand", chest=False), 900, 950, 1.5) + sparkles(14, (640, 260, 1160, 760), 4, rmin=14, rmax=34))
    o.append(A(C.atach(crow=True), 1400, 950, 0.8))
    o.append(bubble(1150, 160, "Яңардым!", (980, 400), 60, tr="Обновился!"))
    return "".join(o)


def g_pi_balesh(v):
    o = []
    cx, cy, r = 800, 800, 330
    o.append(f'<ellipse cx="{cx}" cy="{cy+40}" rx="{r+30}" ry="{r*0.32+10}" {st(MILK, 8)}/>')
    o.append(f'<path d="M{cx-r},{cy} Q{cx-r},{cy-r*0.9} {cx},{cy-r*0.95} Q{cx+r},{cy-r*0.9} {cx+r},{cy} Q{cx},{cy+r*0.3} {cx-r},{cy}Z" {st("#e8a83a", 9)}/>')
    for k in range(3):
        a = -math.pi / 2 + k * 2 * math.pi / 3.14
        o.append(line(f"M{cx},{cy-r*0.5} L{cx + math.cos(a)*r*0.95:.0f},{cy-r*0.5 + math.sin(a)*r*0.5:.0f}", 6, "#a0602a"))
    o.append(f'<circle cx="{cx}" cy="{cy-r*0.95}" r="24" {st("#c48a3a", 6)}/>')
    o.append(tape_measure(cx - r, cy + 110, cx + r))
    o.append(A(C.kuzak(("smug", "joy", "smug"), "hold"), 300, 950, 0.95))
    o.append(A(C.abi("joy", "offer"), 1340, 950, 1.0) + label(1340, 420, "π", 120, GOLD_L))
    o.append(bubble(320, 160, "3,14 бәлеш!", (330, 480), 56, tr="3,14 пирога!"))
    return "".join(o)


def g_chuvash_potato(v):
    o = [rack(560, 950, 300, 700, seed=51)]
    for j in range(6):
        y = 320 + j * 100
        if j % 2:
            o.append(f'<rect x="580" y="{y}" width="260" height="60" rx="6" fill="#6a4a2a" stroke="{INK}" stroke-width="5"/>'
                     + "".join(line(f"M{620+k*60},{y} q-10,-40 6,-60 M{620+k*60},{y} q16,-30 2,-56", 5, "#3fa34d") for k in range(4)))
    o.append(A(C.chuvash_man("derp", "wave"), 1060, 950, 1.2))
    o.append(f'<ellipse cx="1210" cy="510" rx="40" ry="30" fill="#c8a06a" stroke="{INK}" stroke-width="6"/>')
    o.append(A(C.kuzak(("shock", "worried", "shock"), "point"), 300, 950, 0.95))
    o.append(bubble(300, 150, "Ул нишли?", (320, 470), 60, tr="Что он делает?"))
    return "".join(o)


def g_snowman_drain(v):
    o = [A(C.kysh_babai("joy", bag=False), 520, 900, 1.3)]
    o.append(f'<path d="M260,900 Q520,850 780,900 L800,950 L240,950Z" fill="#dff3ff" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M760,920 L900,920 L850,980 L810,980Z" {st(SILVER)}/>' + line("M830,980 Q900,990 980,940", 14, INK) + line("M830,980 Q900,990 980,940", 7, WATER))
    o.append(big_kazan(1100, 950, 300))
    o.append(A(C.kuzak(("worried", "joy", "worried"), "hold"), 1400, 950, 0.95) + f'<text x="1400" y="560" font-family="{fonts.MONO}" font-weight="bold" font-size="40" text-anchor="middle" fill="{INK}">drain</text>')
    o.append(drops(520, 700, 4, 1.4, WATER))
    o.append(bubble(300, 150, "Хуш, яз җитте!", (440, 420), 52, tr="Прощайте, пришла весна!"))
    return "".join(o)


def g_sun_racks(v):
    o = [f'<path d="M0,0 L520,0 L1300,950 L300,950Z" fill="#fff3b0" opacity="0.5"/>']
    for k, x in enumerate((560, 820, 1080)):
        o.append(rack(x, 950, 230, 680, faces="laugh" if k == 1 else None, seed=60 + k) + drops(x + 40, 300, 3, 1.0, WATER) + drops(x + 190, 360, 2, 1.0, WATER))
    o.append(A(C.samovar("smug"), 280, 950, 1.0) + sunglasses(280, 760, 1.1))
    o.append(A(C.kuzak(("worried", "shout", "worried"), "up"), 1420, 950, 0.95) + tiubeteika(1480, 560, 120, RED, tilt=30))
    o.append(speed(1380, 600, 180, 120, 3, 30, INK, 6))
    o.append(bubble(1280, 150, "Эссе!", (1380, 450), 70, tr="Жарко!"))
    return "".join(o)


def g_icy_kolga(v):
    o = [kolga(800, 950, 150)]
    o.append(line("M800,150 L800,950", 30, "#dff3ff") + line("M790,200 L790,900", 6, "#ffffff"))
    o.append(A(C.atach(crow=True), 800, 150, 0.5))
    for k in range(3):
        o.append(A(C.kuzak(("shock", "shout", "shock"), "up"), 800, 400 + k * 260, 0.6) if k == 0 else
                 f'<g opacity="{0.45 - k*0.12:.2f}">{A(C.kuzak(("shock", "shout", "shock"), "up"), 800, 400 + k * 260, 0.6)}</g>')
    o.append(speed(860, 520, 90, 160, 3, 30, INK, 6))
    o.append(label(1200, 300, "×7", 90, GOLD_L, rot=8))
    o.append(A(C.abi("joy", "offer"), 1300, 950, 0.8))
    o.append(bubble(380, 180, "Тагын бер тапкыр!", (700, 420), 50, tr="Ещё раз!"))
    return "".join(o)


def g_roof_avalanche(v):
    o = [roof(500, 360, 760)]
    o.append(f'<path d="M520,360 Q820,300 1240,360 Q1320,600 1100,860 Q820,980 600,900 Q520,700 520,360Z" fill="#ffffff" stroke="#9cc6e0" stroke-width="8"/>')
    o.append(f'<g transform="translate(760,780) rotate(10)">' + tiubeteika(0, 0, 130, GREEN_D) + '</g>')
    o.append(C.ichigi(700, 950, 1.3, RED, -1) + C.ichigi(900, 950, 1.3, RED, 1))
    o.append(A(C.zilant("worried", chest=False), 1380, 950, 0.9)
             + f'<rect x="1210" y="420" width="220" height="160" rx="10" {st(GOLD_L)}/>' + line("M1320,580 L1320,950", 12, WOOD_D)
             + f'<text x="1320" y="530" font-family="{fonts.CAPS}" font-weight="900" font-size="80" text-anchor="middle" fill="{RED}">!</text>')
    o.append(bubble(1320, 160, "Сак бул!", (1320, 400), 60, tr="Осторожно!"))
    return "".join(o)


def g_equinox(v):
    o = [A(C.samovar("shock"), 800, 950, 1.1)]
    o.append(A(C.echpochmak(("worried", "smug", "worried")), 830, 560, 0.62, rot=34) + speed(700, 360, 200, 90, 3, 26, INK, 6) + speed(980, 380, -20, 90, 3, 26, INK, 6))
    o.append(sparkles(10, (600, 200, 1000, 520), 5, rmin=14, rmax=34))
    o.append(A(C.kuzak(("joy", "joy", "joy"), "up"), 340, 950, 0.95))
    o.append(A(C.zilant("shock", chest=False), 1260, 950, 0.9))
    o.append(bubble(330, 160, "Тигезлек!", (380, 460), 60, tr="Равновесие!"))
    return "".join(o)


def g_nauruz(v):
    o = [sun_face(1380, 210, 120, -20)]
    o.append(f'<rect x="1040" y="380" width="260" height="570" rx="12" {st("#7a4a22", 10)}/><circle cx="1080" cy="680" r="14" {st(GOLD, 6)}/>')
    o.append(A(C.abi("joy", "offer"), 1180, 950, 0.95) + C.chakchak(1110, 640, 1.2))
    kids = [C.kuzak(("joy", "shout", "joy"), "wave"), C.zilant("joy", chest=False), C.echpochmak(("joy", "joy", "joy"))]
    for k, (x, ch) in enumerate(zip((300, 560, 820), kids)):
        o.append(A(ch, x, 950, 0.75))
    o.append(f'<path d="M820,880 Q900,780 960,880 L950,950 L830,950Z" {st(MILK)}/>' + tulip(890, 900, 1.6, RED, GOLD))
    o.append(bubble(420, 200, "Ишекне ачыгыз!", (420, 520), 56, tr="Открывайте дверь!"))
    return "".join(o)


def g_nauruz_porridge(v):
    o = [big_kazan(800, 950, 560) + steam(800, 560, 1.6, seed=21)]
    o.append(line("M700,700 L560,320", 16, WOOD_D))
    o.append(A(C.abi("joy", "hips"), 470, 950, 1.0))
    for k, (x, ch) in enumerate(((1180, C.kuzak(("joy", "joy", "joy"), "hold")), (1360, C.zilant("joy", chest=False)),
                                  (1520, C.echpochmak(("joy", "joy", "joy"))))):
        o.append(A(ch, x, 950, 0.6))
    rnd = random.Random(22)
    for k in range(30):
        x, y = rnd.uniform(940, 1120), rnd.uniform(560, 700)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{rnd.choice(["#c48a3a", "#e8c07a", "#7a4a22", MILK])}" stroke="{INK}" stroke-width="2"/>')
    o.append(A(C.shurale("smug", "tickle"), 160, 950, 0.75))
    o.append(bubble(1200, 170, "Һәркемнән бер уч!", (1180, 520), 46, tr="От каждого по горсти!"))
    return "".join(o)


def g_rack_patch(v):
    o = [rack(560, 950, 360, 780, seed=70)]
    o.append(f'<path d="M640,420 l40,-30 l30,40 l50,-20 l20,50 l-40,30 l20,40 l-60,10 l-30,-40 l-40,20Z" fill="#0c1a28" stroke="{INK}" stroke-width="5"/>')
    o.append(quilt(600, 380, 220, 200, 8))
    o.append(A(C.abi("smug", "pin"), 1200, 950, 1.2) + needle(1000, 560, 820, 480) + line("M820,480 Q760,420 720,470", 5, RED))
    o.append(label(320, 200, "PATCH", 70, GOLD_L, family=fonts.MONO, rot=-6))
    o.append(bubble(330, 380, "Ямау!", (560, 560), 64, tr="Заплатка!"))
    return "".join(o)


def g_shurale_wakes(v):
    o = [f'<path d="M400,950 L420,300 Q500,240 620,260 Q680,280 700,330 L740,950Z" fill="#6a4a2a" stroke="{INK}" stroke-width="10"/>',
         f'<ellipse cx="560" cy="620" rx="110" ry="150" fill="#1a120a" stroke="{INK}" stroke-width="8"/>']
    o.append(A(C.shurale("sleepy", "sneak"), 620, 900, 1.05, rot=12) + cobweb(500, 520, 110) + cobweb(700, 360, 80))
    o.append(C.piala(820, 800, 1.6) + steam(820, 720, 0.9, seed=4))
    o.append(zzz(780, 380, 1.4))
    o.append(A(C.atach(crow=True), 1300, 950, 0.9) + birch(1500, 950, 760))
    o.append(bubble(1050, 170, "Яз кайчан килде?", (760, 400), 52, tr="Когда пришла весна?"))
    return "".join(o)


def g_ice_drift(v):
    o = []
    for k, (x, y, rot) in enumerate(((300, 900, -4), (800, 820, 5), (1300, 900, -6))):
        o.append(floe(x, y, 420, rot, 10 + k))
        o.append(rack(x - 70, y, 140, 360, seed=80 + k) if k != 1 else "")
        o.append(A(C.echpochmak(("joy", "wink", "joy")), x + (90 if k != 1 else 0), y, 0.55, rot=rot))
    o.append(speed(1500, 820, 180, 120, 3, 30, "#ffffff", 7))
    o.append(label(800, 140, "zone-b →", 70, GOLD_L, family=fonts.MONO, rot=-4))
    o.append(bubble(340, 260, "Без башка зонага!", (320, 600), 46, tr="Мы в другую зону!"))
    return "".join(o)


def g_galoshes(v):
    o = []
    rnd = random.Random(26)
    for k in range(60):
        o.append(galosh(rnd.uniform(80, 1520), rnd.uniform(800, 960), rnd.uniform(0.7, 1.0), rnd.uniform(-30, 30),
                        rnd.choice(["#22262b", "#22262b", "#2f3a4a", "#3a2222"])))
    o.append(A(C.kuzak(("worried", "shock", "worried"), "shrug"), 560, 860, 1.0) + galosh(500, 860, 1.1, -10, "#22262b"))
    o.append(A(C.zilant("smug", chest=False), 1180, 860, 0.85) + galosh(1120, 860, 1.4, 0) + galosh(1260, 860, 0.7, 8))
    o.append(bubble(330, 180, "Минем калош кайда?", (520, 460), 48, tr="Где моя калоша?"))
    return "".join(o)


def g_solar_zilant(v):
    o = [A(C.zilant("smug", chest=True), 800, 950, 1.1) + sunglasses(800, 586, 1.15)]
    o.append(f'<rect x="740" y="400" width="120" height="60" rx="8" {st(MILK)}/><rect x="860" y="416" width="14" height="28" fill="{INK}"/>'
             + "".join(f'<rect x="{750+k*22}" y="410" width="16" height="40" fill="#4cff8a"/>' for k in range(4))
             + line("M800,330 l-20,40 l30,0 l-20,40", 8, GOLD_D))
    o.append(A(C.atach(crow=True), 1360, 950, 0.95))
    o.append(A(C.kitten("sleepy"), 300, 950, 0.75) + sunglasses(300, 790, 0.6))
    o.append(bubble(1230, 160, "Кояш!", (1200, 380), 64, tr="Солнце!"))
    return "".join(o)


def g_spring_banya(v):
    o = [A(C.shurale("joy", "tickle"), 700, 950, 1.3)]
    o.append(C.venik_bundle(980, 520, 1.6))
    for k in range(5):
        o.append(f'<circle cx="{940+k*30}" cy="{470-(k%2)*30}" r="10" fill="#7ad36a" stroke="{INK}" stroke-width="3"/>')
    o.append(A(C.kuzak(("joy", "shout", "joy"), "hold"), 1300, 950, 0.95) + f'<path d="M1240,720 Q1180,640 1120,700" fill="none" stroke="{INK}" stroke-width="8"/>'
             + f'<ellipse cx="1100" cy="710" rx="30" ry="18" fill="{WATER}" stroke="{INK}" stroke-width="5"/>')
    o.append(steam(500, 500, 1.6, seed=28) + steam(900, 400, 1.4, seed=29))
    o.append(bubble(330, 170, "Ах, рәхәт!", (560, 420), 64, tr="Ах, хорошо!"))
    return "".join(o)


def g_rug_beat(v):
    o = [line("M200,320 L1100,320", 12, INK), line("M220,320 L220,950 M1080,320 L1080,950", 14, WOOD_D)]
    o.append(rug(320, 320, 660, 420, 0))
    rnd = random.Random(29)
    words = ["ERROR", "WARN", "INFO", "DEBUG", "404", "OOM", "panic", "retry"]
    for k in range(14):
        x, y = rnd.uniform(500, 1500), rnd.uniform(140, 700)
        o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-family="{fonts.MONO}" font-weight="bold" font-size="{rnd.uniform(28,52):.0f}" '
                 f'fill="#9aa5b1" opacity="{rnd.uniform(0.5,0.9):.2f}" transform="rotate({rnd.uniform(-20,20):.0f} {x:.0f} {y:.0f})">{rnd.choice(words)}</text>')
    o.append(puff(1100, 400, 160, "#d8d2c4", 0.6) + puff(1260, 300, 120, "#d8d2c4", 0.5))
    o.append(A(C.abi("angry", "pin"), 1300, 950, 1.2))
    o.append(burst(980, 560, 70, "#ffffff", 10))
    o.append(bubble(1360, 130, "Тузан!", (1340, 330), 56, tr="Пыль!"))
    return "".join(o)


def g_paper_boats(v):
    o = [f'<path d="M0,820 Q400,760 800,850 T1600,800 L1600,920 Q1200,960 800,930 T0,920Z" fill="{WATER}" stroke="#5aa8d8" stroke-width="8"/>']
    for k in range(6):
        o.append(f'<path d="M{k*280},{860+k%2*20} q60,-16 120,0" fill="none" stroke="#ffffff" stroke-width="6"/>')
    for k, x in enumerate((360, 620, 880, 1140, 1400)):
        o.append(paper_boat(x, 840 + (k % 2) * 30, 1.0, [MILK, GOLD_L, "#ffd9d9", "#d8f5df", MILK][k], f"m{k+1}"))
    o.append(A(C.kuzak(("joy", "joy", "joy"), "point"), 160, 950, 0.9))
    o.append(speed(1500, 820, 180, 140, 3, 30, "#ffffff", 7))
    o.append(A(C.kitten("joy"), 1500, 760, 0.5))
    o.append(bubble(600, 220, "Агым!", (300, 520), 64, tr="Поток!"))
    return "".join(o)


def g_bye_march(v):
    o = [roof(200, 700, 760)]
    o.append(flying_sheet(1100, 380, 2.2, 10, "МАРТ", "31"))
    for k, (x, y) in enumerate(((960, 250), (1230, 230), (1100, 560))):
        o.append(starling(x, y, 1.0, flip=k == 1))
        o.append(line(f"M{x},{y+10} L1100,380", 3, INK))
    o.append(A(C.shurale("joy", "tickle"), 420, 600, 0.9) + A(C.kuzak(("joy", "joy", "wink"), "wave"), 700, 600, 0.8))
    o.append(bubble(1350, 750, "Сау бул, март!", (1150, 560), 52, tr="Прощай, март!"))
    return "".join(o)


MAR = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith("g_")}
