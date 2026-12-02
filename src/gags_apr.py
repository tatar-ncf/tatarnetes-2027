"""April 2027 gags: Su anasy and the golden comb; 26 April is the Day of the native language.

The 26th is respectful: no drawing of Tukay himself, only the characters of his poems
around a book with the first line of "Туган тел" (1909).
Same stage as gags.py: 1600x1000, ground line y=950.
"""

import math
import random

import characters as C
import fonts
from gags import A, speed, burst, bubble, label, drops, rack, flying_sheet, zzz, phone, umbrella, rocket_flame, bed, puff
from gags_feb import long_finger, birch, cable, CABLE_COLS
from gags_mar import starling, bucket, floe, galosh, sunglasses, WATER
from kit import (GREEN, GREEN_D, GOLD, GOLD_D, GOLD_L, RED, MILK, INK, WOOD, WOOD_D, SILVER,
                 st, line, tulip, steam, tiubeteika, sparkles)

comb = C.key_comb
from gags import feathers, magnifier


def su(expr="smug", combing=True):
    return C.su_anasy(expr, combing)


def water(y, x0=0, x1=1600):
    return (f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{1000-y}" fill="#3d9bd6" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<path d="M{x0+k*160},{y+30+(k%3)*40} q40,-16 80,0" fill="none" stroke="#bfe6ff" stroke-width="6"/>'
                      for k in range(int((x1 - x0) / 160))))


def fork(x, y, s=1.0, rot=0):
    b = (line("M0,0 L0,120", 12, INK) + line("M0,0 L0,120", 6, SILVER)
         + f'<path d="M-24,0 L-24,-50 M-8,0 L-8,-50 M8,0 L8,-50 M24,0 L24,-50 M-24,0 L24,0" fill="none" stroke="{INK}" stroke-width="8"/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def book(x, y, w, text="", tr="", rot=0):
    h = w * 0.62
    o = (f'<path d="M{-w/2},0 Q{-w/4},-30 0,0 Q{w/4},-30 {w/2},0 L{w/2},{h} Q{w/4},{h-30} 0,{h} Q{-w/4},{h-30} {-w/2},{h}Z" {st(MILK, 8)}/>'
         + line(f"M0,0 L0,{h}", 6)
         + f'<path d="M{-w/2-10},{h} Q0,{h+40} {w/2+10},{h}" fill="none" stroke="{RED}" stroke-width="14"/>')
    if text:
        lines = text.split("\n")
        fs = w * 0.052
        for k, ln in enumerate(lines):
            side = -1 if k < (len(lines) + 1) // 2 else 1
            row = k if side < 0 else k - (len(lines) + 1) // 2
            o += (f'<text x="{side*w/4}" y="{h*0.28 + row*fs*1.5}" font-family="{fonts.BODY}" font-weight="bold" '
                  f'font-size="{fs:.0f}" text-anchor="middle" fill="{GREEN_D}">{ln}</text>')
        if tr:
            o += (f'<text x="0" y="-50" font-family="{fonts.RU}" font-style="italic" font-size="{w*0.045:.0f}" '
                  f'text-anchor="middle" fill="#4a3a2a">{tr}</text>')
    return f'<g transform="translate({x},{y}) rotate({rot})">{o}</g>'


def scales(x, gy, tilt=-8):
    return (line(f"M{x},{gy} L{x},{gy-360}", 16, INK) + f'<rect x="{x-80}" y="{gy-20}" width="160" height="20" {st(WOOD_D)}/>'
            + f'<g transform="rotate({tilt} {x} {gy-360})">' + line(f"M{x-260},{gy-360} L{x+260},{gy-360}", 14, GOLD_D)
            + line(f"M{x-250},{gy-360} L{x-300},{gy-220} M{x-250},{gy-360} L{x-200},{gy-220} M{x+250},{gy-360} L{x+200},{gy-220} M{x+250},{gy-360} L{x+300},{gy-220}", 4)
            + f'<path d="M{x-320},{gy-220} Q{x-250},{gy-170} {x-180},{gy-220}Z" {st(GOLD)}/>'
            + f'<path d="M{x+180},{gy-220} Q{x+250},{gy-170} {x+320},{gy-220}Z" {st(GOLD)}/></g>')


def well(x, gy, w=320):
    return (f'<rect x="{x-w/2}" y="{gy-200}" width="{w}" height="200" {st(WOOD)}/>'
            + "".join(line(f"M{x-w/2},{gy-200+k*50} L{x+w/2},{gy-200+k*50}", 5, WOOD_D) for k in range(1, 4))
            + f'<ellipse cx="{x}" cy="{gy-200}" rx="{w/2}" ry="30" fill="#1a2a3a" stroke="{INK}" stroke-width="8"/>'
            + line(f"M{x-w/2+10},{gy-200} L{x-w/2+10},{gy-480} M{x+w/2-10},{gy-200} L{x+w/2-10},{gy-480}", 16, WOOD_D)
            + f'<path d="M{x-w/2-40},{gy-470} L{x},{gy-560} L{x+w/2+40},{gy-470}Z" {st("#3e6f9e")}/>')


def padlock(x, y, s=1.0):
    b = (f'<path d="M-30,0 L-30,-36 Q-30,-66 0,-66 Q30,-66 30,-36 L30,0" fill="none" stroke="{INK}" stroke-width="12"/>'
         f'<rect x="-46" y="-6" width="92" height="72" rx="12" {st(GOLD, 6)}/><circle cx="0" cy="28" r="10" fill="{INK}"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{b}</g>'


def towel_kv(x, y, w, k, v, col):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{w*1.3}" {st(MILK, 6)}/>'
            f'<rect x="{x}" y="{y+w*1.1}" width="{w}" height="{w*0.2}" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<text x="{x+w/2}" y="{y+w*0.45}" font-family="{fonts.MONO}" font-weight="bold" font-size="{w*0.2:.0f}" text-anchor="middle" fill="{INK}">{k}</text>'
            f'<text x="{x+w/2}" y="{y+w*0.8}" font-family="{fonts.MONO}" font-weight="bold" font-size="{w*0.2:.0f}" text-anchor="middle" fill="{RED}">{v}</text>')


def birdhouse(x, y, s=1.0):
    b = (f'<rect x="-60" y="-80" width="120" height="160" rx="8" {st("#2b3440")}/>'
         + "".join(f'<circle cx="{-36+k*18}" cy="50" r="5" fill="#4cff8a"/>' for k in range(5))
         + f'<circle cx="0" cy="-10" r="28" fill="{INK}"/>'
         + f'<path d="M-80,-76 L0,-140 L80,-76Z" {st(RED)}/>')
    return f'<g transform="translate({x},{y}) scale({s})">{b}</g>'


def letter_tile(x, y, ch, rot=0, s=1.0):
    b = (f'<rect x="-60" y="-60" width="120" height="120" rx="16" {st(MILK, 8)}/>'
         f'<text x="0" y="34" font-family="{fonts.CAPS}" font-weight="900" font-size="96" text-anchor="middle" fill="{GREEN_D}">{ch}</text>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def veil(x, y, rx, ry):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#3d9bd6" opacity="0.35"/>'


# ---------------------------------------------------------------------------

def g_fools_comb(v):
    o = [water(800)]
    o.append(A(su("joy", False), 980, 960, 1.4))
    o.append(A(C.kuzak(("wink", "joy", "wink"), "hold"), 560, 800, 1.0) + fork(700, 520, 1.6, 30))
    o.append(comb(500, 690, 1.3, -60))
    o.append(label(800, 160, "ха-ха!", 70, GOLD_L, rot=-6))
    o.append(bubble(330, 220, "Шаярттым!", (480, 500), 60, tr="Пошутил!"))
    return "".join(o)


def g_spring_flood(v):
    o = [water(700)]
    rnd = random.Random(2)
    for k, (x, y, r) in enumerate(((260, 760, -10), (760, 700, 8), (1240, 760, -6))):
        o.append(f'<g transform="rotate({r} {x} {y})">' + rack(x - 90, y + 20, 180, 420, seed=k) + "</g>")
    o.append(A(C.zilant("smug", chest=False), 760, 290, 0.6) + line("M820,180 Q980,100 1060,320", 5) + line("M1060,320 L1060,600", 3))
    o.append(A(C.kuzak(("worried", "shout", "worried"), "hold"), 1240, 330, 0.6) + tiubeteika(1140, 400, 120, GREEN_D, tilt=60))
    o.append(speed(1500, 840, 180, 160, 3, 30, "#ffffff", 8))
    o.append(bubble(380, 180, "Ташу!", (300, 480), 70, shout=True, tr="Половодье!"))
    return "".join(o)


def g_comb_heist(v):
    o = [water(780, 900, 1600)]
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up", legs="stand"), 480, 950, 1.0, rot=-12) + comb(560, 470, 1.8, -20))
    o.append(speed(260, 700, 180, 200, 4, 30, INK, 7))
    o.append(A(su("angry", False), 1180, 820, 1.4, rot=-14))
    o.append(f'<path d="M900,780 Q1000,520 1300,600 Q1500,640 1600,560 L1600,800Z" fill="#3d9bd6" stroke="{INK}" stroke-width="8"/>')
    o.append(drops(1000, 420, 4, 1.4, WATER))
    o.append(bubble(1250, 160, "Тарагымны бир!", (1150, 430), 52, shout=True, tr="Отдай мой гребень!"))
    return "".join(o)


def g_comb_pillow(v):
    o = [bed(260, 950, 620), A(C.kuzak(("sleepy", "sleepy", "sleepy"), "rest"), 520, 820, 0.7, rot=-80)]
    o.append(f'<rect x="304" y="770" width="140" height="70" rx="26" {st(MILK, 6)}/>' + comb(374, 840, 1.0, 0)
             + f'<circle cx="374" cy="840" r="80" fill="#fff3b0" opacity="0.35"/>')
    for k in range(6):
        o.append(f'<ellipse cx="{1500 - k*110}" cy="{930 - (k%2)*20}" rx="28" ry="14" fill="{WATER}" stroke="{INK}" stroke-width="4"/>')
    o.append(A(su("smug", False), 1000, 950, 1.3))
    o.append(zzz(600, 600, 1.2))
    o.append(bubble(1250, 180, "Тарагым кайда?", (1060, 470), 52, tr="Где мой гребень?"))
    return "".join(o)


def g_comb_carousel(v):
    o = [water(820)]
    cx, cy, r = 800, 440, 260
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GOLD_D}" stroke-width="10" stroke-dasharray="20 14"/>')
    for k in range(12):
        a = 2 * math.pi * k / 12
        o.append(comb(cx + math.cos(a) * r, cy + math.sin(a) * r, 0.9, math.degrees(a) + 90))
    o.append(A(su("joy", False), cx, 990, 1.3))
    o.append(speed(1100, 300, 90, 100, 3, 26, INK, 6) + speed(500, 560, 270, 100, 3, 26, INK, 6))
    o.append(A(C.kuzak(("dizzy", "dizzy", "dizzy"), "shrug"), 1400, 950, 0.8))
    o.append(bubble(330, 170, "Һәр атна яңа тарак!", (560, 400), 46, tr="Каждую неделю новый гребень!"))
    return "".join(o)


def g_cable_comb(v):
    o = [rack(560, 950, 360, 780, seed=6)]
    rnd = random.Random(6)
    for k in range(14):
        x0 = 600 + rnd.uniform(0, 280)
        tangled = k < 7
        d = (f"M{x0:.0f},400 Q{x0+rnd.uniform(-200,200):.0f},{rnd.uniform(500,700):.0f} {x0+rnd.uniform(-260,260):.0f},950" if tangled
             else f"M{x0:.0f},400 Q{1000+k*20:.0f},600 {1060+k*30:.0f},950")
        o.append(cable(d, CABLE_COLS[k % 6], 8))
    o.append(A(su("smug", True), 380, 950, 1.2))
    o.append(comb(1000, 600, 2.0, 70))
    o.append(A(C.abi("joy", "hips"), 1400, 950, 0.9))
    o.append(bubble(1200, 170, "Чәчләрең буталган!", (980, 420), 48, tr="Волосы спутались!"))
    return "".join(o)


def g_bridge_gate(v):
    o = [water(820), f'<rect x="60" y="760" width="1480" height="50" {st(WOOD)}/>']
    for k in range(8):
        o.append(line(f"M{100+k*200},810 L{100+k*200},1000", 14, WOOD_D))
    o.append(f'<rect x="760" y="500" width="60" height="260" {st(SILVER)}/>' + line("M820,580 L960,560 M820,630 L960,640", 14))
    o.append(comb(790, 480, 1.3, 0))
    o.append(A(C.zilant("cry", chest=False), 900, 760, 1.05) + speed(1000, 600, 0, 80, 3, 22, INK, 6))
    for k in range(4):
        o.append(A(C.echpochmak(("angry", "shout", "angry")), 1120 + k * 120, 760, 0.7, rot=-10 - k * 4))
    o.append(A(C.echpochmak(("shock", "shock", "shock")), 1480, 960, 0.6, rot=120) + drops(1480, 820, 4, 1.4, "#ffffff"))
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up"), 560, 500, 0.8, rot=-30) + comb(470, 300, 1.1, -30) + speed(700, 560, 30, 120, 3, 26, INK, 6))
    o.append(A(su("smug", False), 260, 960, 1.15))
    o.append(bubble(300, 170, "Тараксыз — юк!", (300, 520), 50, tr="Без гребня — нельзя!"))
    return "".join(o)


def g_chuvash_comb(v):
    o = [rack(380, 950, 320, 780, seed=8)]
    o.append(A(C.chuvash_man("derp", "peek"), 780, 560, 1.0) + comb(800, 470, 1.4, -10))
    o.append(rack(1000, 950, 320, 780, seed=9))
    o.append(A(su("shock", False), 1460, 950, 0.9))
    o.append(A(C.kuzak(("shock", "shock", "shock"), "point"), 220, 950, 0.9))
    o.append(bubble(300, 170, "Ул кайдан алды?", (230, 500), 52, tr="Где он взял?"))
    return "".join(o)


def g_mud_stuck(v):
    o = [f'<ellipse cx="800" cy="930" rx="700" ry="80" fill="#6a4a2a" stroke="{INK}" stroke-width="8"/>']
    o.append(f'<g transform="rotate(-8 470 600)"><rect x="380" y="480" width="200" height="280" rx="10" {st("#2b3440")}/></g>')
    o.append(A(C.kuzak(("worried", "shout", "worried"), "up"), 480, 1080, 1.0))
    o.append(line("M560,720 Q700,700 820,700", 12, GREEN_D))
    o.append(A(C.zilant("angry", chest=False), 900, 990, 1.0, rot=14))
    o.append(line("M1000,800 Q1080,780 1150,760", 22, "#2f8f5a"))
    o.append(A(C.abi("angry", "push"), 1240, 990, 1.0, rot=16, flip=True))
    o.append(A(C.echpochmak(("shock", "shout", "shock")), 1480, 980, 0.7, rot=20) + line("M1340,760 L1420,740", 10, MILK))
    o.append(f'<path d="M0,960 Q800,900 1600,960 L1600,1000 L0,1000Z" fill="#6a4a2a"/>')
    rnd = random.Random(9)
    for k in range(16):
        o.append(f'<circle cx="{rnd.uniform(200, 1500):.0f}" cy="{rnd.uniform(560, 880):.0f}" r="{rnd.uniform(8, 20):.0f}" fill="#8a6a46" stroke="{INK}" stroke-width="3"/>')
    o.append(A(C.kitten("shock"), 120, 960, 0.6))
    o.append(bubble(330, 170, "Батам!", (470, 560), 70, shout=True, tr="Тону!"))
    return "".join(o)


def g_chest_airing(v):
    o = [line("M100,260 L1500,300", 6), line("M120,260 L120,950 M1480,300 L1480,950", 14, WOOD_D)]
    for k, (kk, vv) in enumerate((("hat", "green"), ("tea", "hot"), ("abi", "yes"), ("kazan", "full"), ("guests", "∞"))):
        o.append(towel_kv(220 + k * 240, 270 + k * 8, 150, kk, vv, [RED, GREEN, GOLD, "#2f6fb5", RED][k]))
    o.append(C.sandyk(500, 950, 300, 150) + f'<path d="M350,800 L330,700 L670,700 L650,800Z" {st("#8a5a2b")}/>')
    o.append(A(C.abi("joy", "hips"), 960, 950, 1.1))
    o.append(A(C.kitten("joy"), 1300, 950, 0.6))
    o.append(bubble(1250, 560, "Сандыкны җилләт!", (1000, 700), 44, tr="Проветри сундук!"))
    return "".join(o)


def g_birdhouse(v):
    o = [birch(1000, 950, 900), birdhouse(1000, 420, 1.3)]
    o.append(starling(1160, 300, 1.0, True, True) + starling(1260, 220, 0.9, True) + starling(860, 380, 0.6, False))
    o.append(f'<g transform="rotate(20 700 700)"><rect x="620" y="680" width="200" height="20" {st(WOOD)}/></g>')
    o.append(A(C.kuzak(("joy", "joy", "joy"), "up"), 640, 950, 0.95))
    o.append(line("M600,520 L560,400", 12, WOOD_D) + f'<rect x="530" y="370" width="60" height="40" {st(SILVER)}/>')
    o.append(bubble(320, 200, "Яңа йорт!", (520, 520), 60, tr="Новый дом!"))
    return "".join(o)


def g_echpochmak_rocket(v):
    o = [rocket_flame(800, 760, 1.6)]
    o.append(A(C.echpochmak(("joy", "shout", "joy")), 800, 800, 1.4))
    o.append(f'<circle cx="800" cy="560" r="54" fill="#bfe6ff" stroke="{INK}" stroke-width="8"/>'
             + f'<g transform="translate(800,560) scale(0.22) translate(-200,-200)">{C.zilant("joy", chest=False)}</g>')
    for k in range(6):
        o.append(puff(560 + k * 90, 950, 90, "#ffffff", 0.8))
    o.append(A(C.kuzak(("shock", "joy", "shock"), "up"), 1350, 950, 0.85))
    o.append(bubble(330, 170, "Йолдызларга!", (620, 420), 56, tr="К звёздам!"))
    return "".join(o)


def g_well_secret(v):
    o = [well(380, 950)]
    o.append(A(su("smug", False), 380, 820, 0.8))
    o.append(line("M440,640 Q800,560 1500,600", 10, "#c9a46a") + padlock(560, 600, 0.8) + label(720, 560, "secret", 36, GOLD_L, family=fonts.MONO))
    for k, (x, ch, rot) in enumerate(((820, C.kuzak(("angry", "shout", "angry"), "hold"), 16), (1060, C.zilant("angry", chest=False), 18),
                                      (1280, C.abi("angry", "push"), 20), (1480, C.echpochmak(("shock", "shout", "shock")), 24))):
        o.append(A(ch, x, 950, 0.95 if k < 3 else 0.7, rot=rot))
    o.append(speed(300, 400, 270, 120, 3, 30, INK, 6) + drops(560, 760, 4, 1.4, WATER))
    o.append(bubble(330, 170, "Тимә!", (380, 520), 70, tr="Не трогай!"))
    return "".join(o)


def g_mirror_lake(v):
    o = [water(620)]
    o.append(A(su("joy", True), 800, 640, 1.2))
    for k, x in enumerate((400, 800, 1200)):
        o.append(f'<g transform="translate(0,{1260}) scale(1,-1)" opacity="0.55">{A(su(("wink", "smug", "joy")[k], True), x, 630, 1.0)}</g>')
    o.append(A(C.kuzak(("shock", "shock", "shock"), "point"), 160, 620, 0.7))
    o.append(bubble(1250, 160, "Бу мин түгел!", (920, 330), 52, tr="Это не я!"))
    return "".join(o)


def g_comb_lb(v):
    o = [A(C.samovar("joy", pour=True), 360, 950, 1.4)]
    o.append(line("M530,450 Q660,440 740,480", 18, "#c48a52") + comb(780, 500, 2.4, 0))
    for k in range(5):
        x = 660 + k * 50
        o.append(line(f"M{x},{570} Q{x+(k-2)*90},{730} {560+k*200},{800}", 10, "#c48a52"))
        o.append(A(C.echpochmak(("joy", "tea", "joy") if k != 2 else ("shock", "shout", "shock")), 560 + k * 200, 950, 0.55) + C.piala(560 + k * 200, 820, 1.3))
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up"), 900, 700, 0.6, rot=20) + speed(980, 500, 0, 80, 3, 22, INK, 6))
    o.append(A(C.abi("angry", "pin"), 1480, 950, 0.85))
    o.append(bubble(1250, 170, "Тигез бүл!", (1440, 560), 60, tr="Дели поровну!"))
    return "".join(o)


def g_gold_audit(v):
    o = [scales(800, 950, -16)]
    o.append(comb(560, 700, 1.6, 0) + A(C.kuzak(("smug", "wink", "smug"), "hug"), 560, 690, 0.55))
    o.append(C.chakchak(1050, 650, 1.6))
    for k in range(8):
        o.append(f'<circle cx="{1050 + (k % 4) * 50 - 60}" cy="{560 - (k // 4) * 60 - k * 8}" r="12" fill="#e8b04a" stroke="{INK}" stroke-width="3"/>')
    o.append(A(C.abi("angry", "pin"), 280, 950, 1.1) + burst(450, 560, 60, "#ffffff", 10))
    o.append(A(C.zilant("smug", chest=False), 1380, 950, 1.0) + magnifier(1260, 620, 1.6, -20))
    o.append(A(C.kitten("joy"), 1100, 950, 0.55))
    o.append(bubble(330, 170, "Алтынмы бу?", (330, 520), 56, tr="Это золото?"))
    return "".join(o)


def g_subbotnik(v):
    o = []
    rnd = random.Random(17)
    for k in range(24):
        x, y = rnd.uniform(620, 1000), rnd.uniform(780, 940)
        o.append(f'<path d="M{x:.0f},{y:.0f} q20,-24 40,0 q-20,14 -40,0Z" fill="{rnd.choice(["#c48a3a", "#e0662a", GOLD])}" stroke="{INK}" stroke-width="3"/>')
    o.append(A(C.zilant("joy", chest=False, fire=True), 420, 950, 1.0))
    o.append(A(C.kuzak(("worried", "shout", "worried"), "hold"), 1250, 950, 0.9) + line("M1180,660 L1030,860", 12, WOOD_D))
    o.append(A(C.samovar("shock", pour=True), 1420, 950, 0.7, flip=True))
    o.append(A(C.abi("joy", "pin"), 160, 950, 0.8))
    o.append(bubble(1250, 160, "Чисталык!", (1250, 460), 60, tr="Чистота!"))
    return "".join(o)


def g_finger_braid(v):
    o = [water(820)]
    o.append(A(C.shurale("love", "tickle"), 560, 950, 1.3))
    pts = [(640, 600), (760, 640), (880, 600), (1000, 640), (1120, 600)]
    for k in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[k], pts[k + 1]
        o.append(line(f"M{x1},{y1} Q{(x1+x2)/2},{y1-60 if k%2 else y1+60} {x2},{y2}", 18, INK) + line(f"M{x1},{y1} Q{(x1+x2)/2},{y1-60 if k%2 else y1+60} {x2},{y2}", 10, "#8a7a3a"))
    o.append(f'<path d="M1120,600 l30,-20 l10,30Z" {st(RED, 4)}/>')
    o.append(A(su("joy", True), 1250, 960, 1.2))
    o.append(bubble(330, 170, "Матур!", (520, 470), 64, tr="Красиво!"))
    return "".join(o)


def g_comb_password(v):
    o = [f'<rect x="1100" y="300" width="300" height="650" {st("#7a4a22", 10)}/>']
    o.append(A(su("smug", False), 1250, 960, 1.2))
    o.append(A(C.shurale("cry", "sneak"), 960, 950, 1.0, rot=-10) + line("M1180,520 Q1080,440 980,480", 20, WATER) + drops(960, 520, 5, 1.6, WATER))
    o.append(A(C.kuzak(("worried", "smug", "worried"), "hold"), 700, 950, 0.95) + comb(760, 700, 1.1, 0))
    o.append(A(C.zilant("worried", chest=False), 460, 950, 0.85) + A(C.echpochmak(("worried", "worried", "worried")), 220, 950, 0.75))
    o.append(label(760, 470, "чәкчәк", 40, MILK))
    o.append(bubble(1350, 160, "Серсүз?", (1250, 420), 64, tr="Пароль?"))
    return "".join(o)


def g_three_phones(v):
    o = [water(760)]
    o.append(A(su("smug", False), 900, 960, 1.3))
    for k, (col, txt) in enumerate((("#e3a81a", "v3"), (SILVER, "v2"), ("#3b4655", "v1"))):
        o.append(f'<g transform="translate({760+k*170},{430-k*20})">' + phone(0, 0, 1.4, -10 + k * 10, txt) + "</g>")
    o.append(A(C.kuzak(("shock", "worried", "shock"), "shrug"), 330, 760, 0.95))
    o.append(bubble(330, 170, "Кайсысы синеке?", (800, 330), 50, tr="Который твой?"))
    return "".join(o)


def g_muddy_ichigi(v):
    o = [f'<rect x="1150" y="320" width="320" height="630" {st("#7a4a22", 10)}/>']
    for k in range(7):
        x = 120 + k * 120
        o.append(C.ichigi(x, 950 - (k % 2) * 20, 2.2, RED, 1) + f'<path d="M{x-50},{940} q20,-40 80,-14 q14,24 -14,30Z" fill="#6a4a2a"/>')
    o.append(A(C.abi("angry", "hips"), 1300, 950, 1.1))
    o.append(line("M1220,700 Q1060,600 960,700", 14, GREEN) + drops(920, 740, 5, 1.6, WATER))
    o.append(A(C.kuzak(("shock", "shout", "shock"), "up"), 900, 950, 0.95, rot=-40) + speed(1040, 860, 0, 100, 3, 24, INK, 6))
    o.append(A(C.zilant("shock", chest=False), 640, 950, 0.85, rot=20) + burst(760, 820, 60, "#ffffff", 10))
    o.append(A(C.kitten("joy"), 420, 950, 0.55) + "".join(f'<ellipse cx="{300+k*60}" cy="{960}" rx="14" ry="8" fill="#6a4a2a"/>' for k in range(5)))
    o.append(bubble(330, 170, "Аягыңны сөрт!", (500, 620), 54, tr="Вытирай ноги!"))
    return "".join(o)


def g_rack_mermaid(v):
    o = [rack(560, 950, 420, 800, seed=22)]
    o.append(f'<rect x="590" y="420" width="360" height="300" fill="#3d9bd6" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<g transform="translate(600,330) scale(0.85)">{su("joy", True)}</g>')
    o.append(f'<path d="M900,950 Q1100,900 1400,960 L1400,1000 L700,1000Z" fill="{WATER}" opacity="0.8"/>' + drops(980, 760, 4, 1.4, WATER))
    o.append(A(C.kuzak(("shock", "shock", "shock"), "up"), 1300, 950, 0.9) + bucket(220, 950, 140))
    o.append(bubble(330, 170, "Мин монда яшим!", (640, 420), 52, tr="Я тут живу!"))
    return "".join(o)


def g_fishing_logs(v):
    o = [water(740)]
    o.append(A(C.kuzak(("joy", "shout", "joy"), "hold"), 300, 740, 1.0))
    o.append(line("M360,520 Q700,200 1000,300", 10, WOOD_D) + line("M1000,300 L1000,600", 4))
    o.append(comb(1000, 640, 1.8, 10) + f'<circle cx="1000" cy="640" r="110" fill="#fff3b0" opacity="0.35"/>')
    o.append(C.ichigi(700, 720, 1.2, RED, -1) + f'<rect x="1150" y="700" width="260" height="50" rx="20" {st("#8a5a2b")}/>'
             + f'<text x="1280" y="736" font-family="{fonts.MONO}" font-weight="bold" font-size="28" text-anchor="middle" fill="{MILK}">log</text>')
    o.append(A(C.kitten("joy"), 140, 740, 0.5))
    o.append(bubble(700, 160, "Каптым!", (930, 320), 64, tr="Поймал!"))
    return "".join(o)


def g_neighbour_banya(v):
    o = [A(C.kuzak(("shock", "shock", "shock"), "point"), 360, 950, 1.0)]
    o.append(f'<rect x="720" y="420" width="620" height="60" {st(WOOD)}/>' + line("M760,480 L760,950 M1300,480 L1300,950", 18, WOOD_D))
    o.append(A(C.chuvash_man("derp", "sit", hat=True), 1030, 470, 1.0))
    o.append(C.venik_bundle(1200, 360, 1.4))
    o.append(steam(900, 300, 1.4, seed=24) + steam(1200, 260, 1.2, seed=25))
    o.append(bubble(330, 170, "Тагын син?", (460, 480), 64, tr="Опять ты?"))
    return "".join(o)


def g_poem_rehearsal(v):
    o = [book(760, 640, 260, "", "", -6)]
    o.append(A(C.zilant("worried", chest=False), 460, 950, 1.1))
    o.append(A(C.shurale("smug", "sneak"), 1000, 980, 1.05) + long_finger(1040, 680, 820, 620, -30))
    o.append(A(C.kuzak(("joy", "joy", "joy"), "hold"), 1360, 950, 0.85))
    o.append(bubble(330, 170, "Ятладыңмы?", (420, 470), 60, tr="Выучил?"))
    return "".join(o)


def g_native_language(v):
    o = [book(800, 470, 620, "И туган тел,\nи матур тел,\nәткәм-әнкәмнең\nтеле!", "О родной язык, о прекрасный язык, язык отца и матери!")]
    for k in range(9):
        o.append(tulip(560 + k * 60, 930 - (k % 2) * 20, 2.2, RED if k % 2 else GOLD_L, GOLD_D))
    o.append(A(C.shurale("joy", "sneak"), 300, 950, 1.0, rot=10))
    o.append(A(su("love", False), 1300, 960, 1.0))
    o.append(A(C.kuzak(("joy", "joy", "joy"), "hold"), 1500, 950, 0.6) + A(C.zilant("love", chest=False), 120, 950, 0.6))
    return "".join(o)


def g_letter_nodes(v):
    o = []
    for k, ch in enumerate("ӘӨҮҖҢҺ"):
        x = 560 + k * 130
        y = 870 - (k % 2) * 20
        o.append(letter_tile(x + k * 10, y - k * 40, ch, k * 14, 1.1))
    o.append(A(C.zilant("shock", chest=False), 340, 950, 1.0) + speed(420, 650, 0, 100, 3, 26, INK, 6))
    o.append(A(C.kuzak(("shock", "shout", "shock"), "up"), 1340, 950, 1.0) + letter_tile(1340, 450, "Ә", -20, 0.9))
    o.append(A(C.echpochmak(("worried", "shout", "worried")), 1100, 950, 0.7, rot=30) + burst(1000, 560, 60, "#ffffff", 10))
    o.append(A(C.abi("worried", "hips"), 130, 950, 0.8))
    o.append(bubble(330, 170, "Ә, Ө, Ү!", (420, 520), 64, tr="Ә, Ө, Ү!"))
    return "".join(o)


def g_first_rain(v):
    o = []
    rnd = random.Random(28)
    for k in range(70):
        x, y = rnd.uniform(0, 1600), rnd.uniform(0, 900)
        o.append(line(f"M{x:.0f},{y:.0f} l-10,40", 4, "#5aa8d8"))
    o.append(umbrella(320, 420, 1.3) + A(C.kuzak(("worried", "worried", "worried"), "hold"), 300, 950, 0.85))
    o.append(umbrella(1300, 430, 1.2, 8) + A(C.abi("worried", "hips"), 1300, 950, 0.85))
    o.append(A(su("joy", True), 800, 960, 1.3))
    o.append(bubble(800, 140, "Яңгыр!", (800, 380), 70, tr="Дождь!"))
    return "".join(o)


def g_potato_beds(v):
    o = []
    for k in range(3):
        x = 300 + k * 330
        o.append(f'<rect x="{x}" y="860" width="290" height="90" rx="6" {st("#3b4655")}/>'
                 + f'<rect x="{x+10}" y="850" width="270" height="20" fill="#6a4a2a"/>'
                 + "".join(f'<circle cx="{x+30+j*24}" cy="905" r="5" fill="#4cff8a"/>' for j in range(4)))
    o.append(A(C.zilant("joy", chest=False), 760, 860, 0.95))
    rnd = random.Random(29)
    for k in range(10):
        o.append(f'<ellipse cx="{rnd.uniform(700, 1300):.0f}" cy="{rnd.uniform(300, 620):.0f}" rx="26" ry="20" fill="#c8a06a" stroke="{INK}" stroke-width="4"/>')
    o.append(A(C.echpochmak(("shock", "shout", "shock")), 1180, 950, 0.75, rot=24) + burst(1180, 640, 60, "#ffffff", 10))
    o.append(A(C.abi("angry", "pin"), 160, 950, 1.0))
    o.append(A(C.kuzak(("worried", "joy", "worried"), "hold"), 1440, 950, 0.95) + bucket(1440, 790, 120))
    o.append(bubble(330, 170, "Бәрәңге утыртабыз!", (420, 520), 48, tr="Сажаем картошку!"))
    return "".join(o)


def g_bye_april(v):
    o = [water(700)]
    o.append(f'<g transform="translate(0,0)">{flying_sheet(1000, 640, 1.8, 8, "АПРЕЛЬ", "30")}</g>')
    o.append(speed(1300, 680, 0, 160, 3, 30, "#ffffff", 8))
    o.append(A(su("joy", False), 520, 980, 1.3))
    o.append(A(C.kuzak(("joy", "joy", "wink"), "wave"), 200, 700, 0.7))
    o.append(bubble(1200, 170, "Сау бул, апрель!", (1000, 470), 52, tr="Прощай, апрель!"))
    return "".join(o)


GAGS_MONTH = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith("g_")}
