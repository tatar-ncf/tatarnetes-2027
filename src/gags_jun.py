"""June 2027 gags: Sabantuy, every contest a Kubernetes failure mode.

kolga menü = upgrade, chülmäk vatu = blindfolded prod debugging, sack race = CrashLoopBackOff,
egg in a spoon = zero-downtime, bag fight on a log = split brain. The big day is Saturday 26 June.
Same stage as gags.py: 1600x1000, ground line y=950.
"""

import random

import characters as C
import fonts
from kit import (GREEN, GREEN_D, GOLD, GOLD_D, GOLD_L, RED, MILK, INK, WOOD, WOOD_D, SILVER,
                 st, line, tulip, steam, tiubeteika, puff)
from gags import (A, speed, burst, bubble, label, drops, rack, flying_sheet, zzz, kolga, scorecard, medal,
                  feathers, sun_rays)
from gags_feb import cable, long_finger, birch
from gags_mar import bucket, WATER
from gags_apr import fork, su
from gags_may import kys

SACK = "#c9a46a"


def sack_runner(x, gy, s=1.0, expr=("joy", "shout", "joy"), rot=0, col=SACK, motif=False):
    """Kuzak (or anyone in a 400 box) standing in a sack up to the chest."""
    b = (A(C.kuzak(expr, "up"), 0, 0, 1.0)
         + f'<path d="M-120,-200 Q-140,-60 -110,0 L110,0 Q140,-60 120,-200 Q0,-230 -120,-200Z" {st(col, 8)}/>'
         + line("M-120,-200 Q0,-230 120,-200", 10, WOOD_D))
    if motif:
        b += "".join(C._chuvash_motif(-60 + k * 40, -80, 1.0) for k in range(4))
    return f'<g transform="translate({x},{gy}) rotate({rot}) scale({s})">{b}</g>'


def pot(x, gy, s=1.0, col="#c8693a", broken=False):
    b = (f'<path d="M-50,-170 L50,-170 L44,-140 Q110,-110 104,-50 Q96,0 0,2 Q-96,0 -104,-50 Q-110,-110 -44,-140Z" {st(col, 7)}/>'
         + line("M-80,-70 Q0,-40 80,-70", 6, MILK))
    if broken:
        b += line("M-20,-160 L10,-110 L-10,-80 L20,-30", 6)
    return f'<g transform="translate({x},{gy}) scale({s})">{b}</g>'


def blindfold(x, y, w=120):
    return (f'<rect x="{x-w/2}" y="{y-14}" width="{w}" height="28" rx="10" {st(RED, 5)}/>'
            + f'<path d="M{x+w/2},{y} l40,-10 l-6,24 Z" {st(RED, 4)}/>')


def stick(x1, y1, x2, y2):
    return line(f"M{x1},{y1} L{x2},{y2}", 20, INK) + line(f"M{x1},{y1} L{x2},{y2}", 12, WOOD)


def spoon(x, y, s=1.0, rot=0, egg=True):
    b = (line("M0,0 L0,140", 12, INK) + line("M0,0 L0,140", 6, SILVER)
         + f'<ellipse cx="0" cy="-20" rx="34" ry="24" {st(SILVER, 5)}/>'
         + (f'<ellipse cx="0" cy="-44" rx="22" ry="30" {st("#fffdf6", 5)}/>' if egg else ""))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def sheep(x, gy, s=1.0, expr="happy"):
    rnd = random.Random(7)
    b = [line("M-50,-10 L-50,-70 M50,-10 L50,-70 M-20,-10 L-20,-70 M20,-10 L20,-70", 14, INK)]
    for k in range(12):
        b.append(f'<circle cx="{rnd.uniform(-80, 80):.0f}" cy="{rnd.uniform(-170, -80):.0f}" r="{rnd.uniform(34, 48):.0f}" fill="#ffffff" stroke="{INK}" stroke-width="6"/>')
    b.append(f'<circle cx="0" cy="-125" r="80" fill="#ffffff"/>')
    b.append(f'<ellipse cx="110" cy="-150" rx="46" ry="56" {st("#3b3330", 6)}/>')
    b.append(f'<circle cx="96" cy="-160" r="8" fill="#ffffff"/><circle cx="124" cy="-160" r="8" fill="#ffffff"/>'
             f'<circle cx="98" cy="-158" r="4" fill="{INK}"/><circle cx="126" cy="-158" r="4" fill="{INK}"/>')
    b.append(f'<ellipse cx="70" cy="-176" rx="24" ry="12" {st("#3b3330", 5)}/>')
    if expr == "chew":
        b.append(line("M100,-120 q10,8 20,0", 4, "#ffffff") + line("M120,-122 l30,-6 M120,-118 l32,4", 4, "#5fae4a"))
    return f'<g transform="translate({x},{gy}) scale({s})">{"".join(b)}</g>'


def log_beam(x1, x2, y):
    return (f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="56" rx="28" {st("#8a5a2b", 8)}/>'
            + "".join(f'<circle cx="{x1+60+k*160}" cy="{y+28}" r="10" fill="none" stroke="#5a3214" stroke-width="4"/>' for k in range(int((x2-x1)/160))))


def pillow_bag(x, y, s=1.0, rot=0):
    b = f'<path d="M-70,-40 Q0,-56 70,-40 Q80,0 70,40 Q0,56 -70,40 Q-80,0 -70,-40Z" {st(SACK, 6)}/>' + line("M-70,0 L-110,0", 12, WOOD_D)
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def hobby_horse(x, y, s=1.0, rot=0):
    b = (line("M0,0 L-160,160", 14, WOOD_D)
         + f'<path d="M-10,-10 Q30,-90 100,-70 Q120,-40 90,-20 Q60,-10 30,10Z" {st("#8a5a2b", 6)}/>'
         + f'<circle cx="80" cy="-56" r="6" fill="{INK}"/>' + line("M20,-60 Q0,-80 -10,-40", 10, INK))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def broom(x, y, s=1.0, rot=0):
    b = line("M0,0 L-160,160", 12, WOOD_D) + f'<path d="M-160,160 L-200,240 L-110,210Z" {st(GOLD_L, 5)}/>'
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def finish_line(x, y0, y1):
    return "".join(f'<rect x="{x-12}" y="{y}" width="24" height="24" fill="{INK if (y//24)%2 else MILK}"/>' for y in range(int(y0), int(y1), 24))


def yoke(x, y, w):
    return (f'<path d="M{x-w/2},{y} Q{x},{y-60} {x+w/2},{y}" fill="none" stroke="{INK}" stroke-width="20"/>'
            + f'<path d="M{x-w/2},{y} Q{x},{y-60} {x+w/2},{y}" fill="none" stroke="{WOOD}" stroke-width="12"/>'
            + line(f"M{x-w/2},{y} L{x-w/2},{y+140} M{x+w/2},{y} L{x+w/2},{y+140}", 4)
            + bucket(x - w / 2, y + 260, 130, "A") + bucket(x + w / 2, y + 260, 130, "B"))


def hay_cube(x, gy, w):
    return (f'<rect x="{x}" y="{gy-w}" width="{w}" height="{w}" rx="10" {st("#e8c86a", 7)}/>'
            + "".join(line(f"M{x+10},{gy-w+20+k*w/5:.0f} q{w/2},-10 {w-20},0", 4, "#c9a44a") for k in range(4)))


def swing(x, top, length, ang):
    import math
    a = math.radians(ang)
    sx, sy = x + math.sin(a) * length, top + math.cos(a) * length
    return (line(f"M{x},{top} L{sx-60:.0f},{sy:.0f} M{x},{top} L{sx+60:.0f},{sy:.0f}", 6)
            + f'<rect x="{sx-90:.0f}" y="{sy:.0f}" width="180" height="22" rx="6" {st(WOOD)}/>'), (sx, sy)


def mic(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><circle cx="0" cy="0" r="26" {st(SILVER, 5)}/>{line("M0,26 L0,120", 14)}</g>'


def alarm(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="0" r="60" {st(RED)}/><circle cx="0" cy="0" r="44" {st(MILK, 5)}/>'
            + line("M0,0 L0,-30 M0,0 L22,10", 6) + f'<circle cx="-46" cy="-50" r="16" {st(GOLD, 5)}/><circle cx="46" cy="-50" r="16" {st(GOLD, 5)}/></g>')


def foam(x, y, n, seed=0):
    rnd = random.Random(seed)
    return "".join(f'<circle cx="{x+rnd.uniform(-220,220):.0f}" cy="{y+rnd.uniform(-160,40):.0f}" r="{rnd.uniform(20,50):.0f}" fill="#ffffff" stroke="#9cc6e0" stroke-width="4"/>' for _ in range(n))


def towel(x, y, w, txt, col):
    return (f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{w*1.4}" {st(MILK, 5)}/>'
            + f'<rect x="{x-w/2}" y="{y+w*1.15}" width="{w}" height="{w*0.25}" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            + tulip(x, y + w * 0.45, w / 70, col, GOLD_D)
            + (f'<text x="{x}" y="{y+w*0.95}" font-family="{fonts.MONO}" font-weight="bold" font-size="{w*0.22:.0f}" text-anchor="middle" fill="{INK}">{txt}</text>' if txt else ""))


def tag(x, y, txt, size=40, col=GOLD_L, rot=0):
    return label(x, y, txt, size, col, rot=rot, family=fonts.MONO)


# ---------------------------------------------------------------------------

def g_towel_collect(v):
    o = [line("M300,900 L1000,220", 20, INK) + line("M300,900 L1000,220", 12, WOOD)]
    for k, (txt, col) in enumerate((("v1", RED), ("v2", GREEN), ("v3", "#2f6fb5"), ("v4", GOLD))):
        o.append(towel(560 + k * 140, 520 - k * 120, 90, txt, col))
    o.append(A(C.kuzak(("joy", "shout", "joy"), "hold"), 300, 950, 1.0))
    o.append(A(C.abi("joy", "offer"), 1350, 950, 0.95) + towel(1220, 520, 110, "v5", RED))
    o.append(bubble(330, 170, "Сөлге бирегез!", (380, 500), 52, tr="Дайте полотенце!"))
    return "".join(o)


def g_kolga_upgrade(v):
    o = [kolga(800, 950, 160), A(C.atach(crow=True), 800, 170, 0.55) + tag(940, 120, "v2", 50)]
    for k, t in enumerate(("v1", "v1.5")):
        o.append(tag(940, 820 - k * 260, t, 40, MILK))
    o.append(A(C.kuzak(("angry", "shout", "angry"), "up"), 800, 720, 0.7))
    o.append(A(C.abi("joy", "offer"), 300, 950, 0.9) + A(C.zilant("joy", chest=False), 1300, 950, 0.85))
    o.append(bubble(330, 170, "Менәм!", (720, 480), 70, tr="Лезу!"))
    return "".join(o)


def g_chulmak_blind(v):
    o = [pot(1000, 950, 1.0, "#c8693a"), pot(1250, 950, 1.0, "#b8582a"), pot(1450, 950, 0.8, "#c8693a")]
    o.append(rack(260, 950, 220, 600, seed=3) + burst(370, 520, 80, "#ffffff", 10))
    o.append(A(C.kuzak(("worried", "shout", "worried"), "up"), 640, 950, 1.0) + blindfold(640, 690, 150))
    o.append(stick(560, 600, 420, 480))
    o.append(tag(370, 360, "prod", 46, "#ffd9d9"))
    o.append(bubble(800, 170, "Кайда чүлмәк?", (700, 560), 56, tr="Где горшок?"))
    return "".join(o)


def g_sack_crashloop(v):
    o = []
    for k in range(3):
        o.append(f'<g opacity="{0.25 + k*0.3:.2f}">' + sack_runner(330 + k * 300, 950, 1.0, rot=(-70, 0, 70)[k]) + "</g>")
    o.append(sack_runner(1290, 950, 1.05, ("shock", "shout", "shock"), rot=-25))
    o.append(label(1380, 300, "×12", 100, GOLD_L, rot=8))
    o.append(bubble(330, 170, "Тор! Егыл! Тор!", (480, 560), 52, shout=True, tr="Встань! Упади! Встань!"))
    return "".join(o)


def g_egg_spoon(v):
    o = []
    for k, x in enumerate((340, 800, 1260)):
        o.append(A(C.echpochmak(("joy", "shout", "joy")), x, 950, 0.85))
        o.append(spoon(x + 120, 620, 1.2, 10, egg=(k != 1)))
    o.append(f'<ellipse cx="920" cy="470" rx="22" ry="30" {st("#fffdf6", 5)}/>' + speed(880, 490, 180, 80, 3, 20, INK, 5))
    o.append(finish_line(1500, 500, 950))
    o.append(bubble(330, 170, "Йомырка төшмәсен!", (460, 520), 48, tr="Чтобы яйцо не упало!"))
    return "".join(o)


def g_log_bag_fight(v):
    o = [f'<rect x="0" y="780" width="1600" height="220" fill="#3d9bd6"/>', log_beam(240, 1360, 700)]
    o.append(A(C.kuzak(("angry", "shout", "angry"), "up"), 600, 720, 0.85) + pillow_bag(760, 420, 1.3, -30))
    o.append(A(C.echpochmak(("angry", "shout", "angry")), 1000, 720, 0.9, flip=True) + pillow_bag(860, 440, 1.3, 210))
    o.append(feathers(810, 400, 12, 6) + burst(810, 420, 70, "#ffffff", 10))
    o.append(bubble(330, 170, "Мин төп!", (520, 420), 64, shout=True, tr="Я главный!"))
    o.append(bubble(1270, 170, "Юк, мин!", (1050, 420), 64, shout=True, tr="Нет, я!"))
    return "".join(o)


def g_tug_of_war(v):
    o = [line("M200,700 L1500,720", 26, INK) + line("M200,700 L1500,720", 16, "#2f6fb5")]
    o.append(A(C.zilant("angry", chest=False), 240, 950, 1.1, rot=-12))
    for k in range(10):
        o.append(A(C.echpochmak(("angry", "shout", "angry")), 620 + k * 90, 950, 0.45, rot=12))
    o.append(f'<rect x="780" y="680" width="40" height="60" {st(RED, 4)}/>' + tag(800, 640, "CPU", 40))
    o.append(bubble(330, 170, "Тарт!", (300, 480), 70, shout=True, tr="Тяни!"))
    return "".join(o)


def g_katyk_coin(v):
    o = [f'<path d="M560,820 L1040,820 Q1040,950 800,950 Q560,950 560,820Z" {st(MILK, 8)}/>',
         f'<ellipse cx="800" cy="820" rx="240" ry="40" fill="#fffdf6" stroke="{INK}" stroke-width="8"/>']
    o.append(A(C.kuzak(("dizzy", "joy", "dizzy"), "up"), 800, 900, 0.9, rot=170))
    o.append(f'<circle cx="960" cy="840" r="22" {st(GOLD, 5)}/>' + f'<circle cx="960" cy="840" r="40" fill="#fff3b0" opacity="0.4"/>')
    o.append(drops(700, 760, 4, 1.2, "#ffffff"))
    o.append(A(C.abi("joy", "offer"), 1350, 950, 0.95) + A(C.kitten("joy"), 260, 950, 0.6))
    o.append(bubble(330, 170, "Таптым!", (640, 640), 64, tr="Нашёл!"))
    return "".join(o)


def g_chuvash_sack(v):
    o = [sack_runner(420, 950, 0.7, ("worried", "shout", "worried")), sack_runner(700, 950, 0.7, ("cry", "shout", "cry"), rot=-10)]
    o.append(f'<g transform="translate(1100,950) scale(0.9)">{A(C.chuvash_man("derp", "wave"), 0, 0, 1.0)}'
             f'<path d="M-120,-200 Q-140,-60 -110,0 L110,0 Q140,-60 120,-200 Q0,-230 -120,-200Z" {st(MILK, 8)}/>'
             + "".join(C._chuvash_motif(-60 + k * 40, -100, 1.2) for k in range(4)) + "</g>")
    o.append(speed(940, 820, 180, 120, 3, 26, INK, 6) + finish_line(1400, 500, 950))
    o.append(bubble(330, 170, "Ул кайдан килде?", (500, 580), 52, tr="Откуда он взялся?"))
    return "".join(o)


def g_three_legged(v):
    o = [A(C.kuzak(("shock", "shout", "shock"), "up"), 700, 950, 1.0, rot=-30)]
    o.append(A(C.zilant("shock", chest=False), 960, 950, 1.0, rot=30))
    o.append(f'<rect x="790" y="880" width="80" height="40" rx="10" {st(RED, 6)}/>')
    o.append(burst(830, 900, 60, "#ffffff", 10) + birch(200, 950, 800) + birch(1400, 950, 800))
    o.append(bubble(330, 170, "Бергә!", (640, 560), 70, tr="Вместе!"))
    return "".join(o)


def g_horse_race(v):
    o = [finish_line(1200, 300, 950)]
    o.append(A(C.kuzak(("shout", "shout", "shout"), "hold"), 1100, 950, 0.9) + hobby_horse(1180, 620, 1.1))
    o.append(A(C.abi("angry", "push"), 1120, 950, 0.9, flip=True) + broom(1230, 700, 1.0, 10))
    o.append(f'<rect x="1050" y="360" width="300" height="220" fill="none" stroke="{INK}" stroke-width="8" stroke-dasharray="26 14"/>')
    o.append(speed(860, 760, 180, 160, 4, 30, INK, 7))
    o.append(bubble(500, 170, "Беренче кем?", (1000, 420), 56, tr="Кто первый?"))
    return "".join(o)


def g_ram_prize(v):
    o = [A(C.koreshche("grin", "kamzol", rip=False), 800, 950, 1.4)]
    o.append(sheep(800, 420, 1.0, "chew"))
    o.append(tulip(400, 900, 2.6, RED, GOLD) + tulip(1200, 900, 2.6, GOLD_L, GOLD_D))
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up"), 260, 950, 0.75) + A(C.abi("joy", "offer"), 1380, 950, 0.85))
    o.append(bubble(330, 170, "Батыр!", (560, 500), 70, tr="Богатырь!"))
    return "".join(o)


def g_kuresh_final(v):
    o = [f'<ellipse cx="800" cy="940" rx="520" ry="40" fill="#ffffff" stroke="{INK}" stroke-width="6"/>']
    o.append(A(C.koreshche("grin", "kamzol", rip=False), 640, 950, 1.15, rot=-10))
    o.append(A(C.koreshche("shout", "shirt", RED, GOLD, rip=False), 960, 950, 1.15, rot=10))
    o.append(A(C.echpochmak(("smug", "smug", "smug")), 1380, 950, 0.7) + f'<path d="M1440,620 l60,-80 l10,40Z" {st(GREEN, 4)}/>')
    o.append(bubble(330, 170, "Чиста җиңү!", (560, 480), 56, tr="Чистая победа!"))
    return "".join(o)


def g_yoke_buckets(v):
    o = [A(C.abi("smug", "hips"), 800, 950, 1.1), yoke(800, 520, 520)]
    o.append(A(C.kuzak(("shock", "joy", "shock"), "point"), 1380, 950, 0.85))
    o.append(bubble(330, 170, "Чайкалма!", (520, 520), 64, tr="Не расплескай!"))
    return "".join(o)


def g_pot_glue(v):
    o = [f'<rect x="300" y="820" width="1000" height="40" {st(WOOD)}/>', pot(800, 820, 1.6, "#c8693a", broken=True)]
    o.append(line("M760,560 L800,640 L780,700 L820,780", 12, GOLD) + line("M760,560 L800,640 L780,700 L820,780", 4, GOLD_L))
    for k, t in enumerate(("#1", "#2", "#3")):
        o.append(f'<path d="M{1020+k*80},800 l40,-20 l20,30Z" {st("#c8693a", 5)}/>' + tag(1050 + k * 80, 760, t, 24, MILK))
    o.append(A(C.kuzak(("smug", "joy", "smug"), "hold"), 460, 820, 0.9))
    o.append(bubble(330, 170, "Ябыштырам!", (420, 450), 60, tr="Склеиваю!"))
    return "".join(o)


def g_kolga_rollback(v):
    o = [kolga(800, 950, 160)]
    o.append(A(C.kuzak(("shock", "shout", "shock"), "up"), 800, 900, 0.75) + A(C.atach(crow=True), 860, 640, 0.45))
    o.append(speed(860, 400, 270, 200, 3, 30, INK, 7) + tag(1040, 260, "v2", 50, GOLD_L, 30))
    o.append(A(C.abi("worried", "hips"), 300, 950, 0.9))
    o.append(bubble(1250, 170, "Кире!", (900, 600), 70, shout=True, tr="Назад!"))
    return "".join(o)


def g_rack_stage(v):
    o = [rack(400, 700, 800, 140, seed=17)]
    o.append(rack(400, 950, 260, 250, seed=18) + rack(940, 950, 260, 250, seed=19))
    o.append(A(C.zilant("joy", chest=False), 800, 560, 0.9) + mic(900, 400, 1.0, 20))
    for k in range(4):
        o.append(f'<text x="{980+k*60}" y="{360-k*50}" font-family="{fonts.BODY}" font-weight="bold" font-size="64" fill="{RED}">♪</text>')
    for k in range(4):
        o.append(A(C.echpochmak(("joy", "joy", "joy")), 200 + k * 380 if k < 2 else 900 + k * 160, 950, 0.45))
    o.append(bubble(330, 170, "Җырлыйм!", (700, 420), 60, tr="Пою!"))
    return "".join(o)


def g_hay_packing(v):
    o = [f'<rect x="760" y="760" width="600" height="120" {st(WOOD)}/>', f'<circle cx="840" cy="900" r="50" {st(WOOD_D)}/><circle cx="1280" cy="900" r="50" {st(WOOD_D)}/>']
    for k, (x, y, w) in enumerate(((780, 760, 180), (970, 760, 180), (1160, 760, 180), (820, 580, 180), (1010, 580, 180), (930, 400, 180))):
        o.append(hay_cube(x, y, w))
    o.append(A(C.kuzak(("worried", "joy", "worried"), "up"), 520, 950, 0.95) + hay_cube(440, 560, 160))
    o.append(A(C.shurale("grin", "tickle"), 1460, 950, 1.0) + long_finger(1420, 690, 1080, 320, -40))
    o.append(bubble(330, 170, "Печән!", (520, 480), 70, tr="Сено!"))
    return "".join(o)


def g_chakchak_tower(v):
    o = []
    for k in range(9):
        o.append(C.chakchak(800, 950 - k * 80, 2.4 - k * 0.18))
    o.append(A(C.abi("joy", "hips"), 1220, 950, 1.0))
    o.append(A(C.echpochmak(("joy", "joy", "joy")), 380, 950, 0.7) + f'<path d="M440,720 L520,720 L500,800 L460,800Z" {st(GOLD)}/>')
    o.append(bubble(330, 170, "Сабантуйга!", (460, 520), 60, tr="К Сабантую!"))
    return "".join(o)


def g_giant_swing(v):
    o = [line("M800,0 L800,40", 20, WOOD_D)]
    s, (sx, sy) = swing(800, 20, 760, -38)
    o.append(s + A(C.kuzak(("joy", "shout", "joy"), "up"), sx, sy, 0.7))
    o.append(puff(sx - 120, sy - 260, 90, "#ffffff", 0.9) + puff(sx + 80, sy - 300, 70, "#ffffff", 0.9))
    o.append(speed(sx + 160, sy - 40, 30, 140, 3, 30, INK, 7))
    o.append(A(C.abi("shock", "hips"), 1300, 950, 0.9))
    o.append(bubble(1250, 170, "Югарырак!", (sx + 80, sy - 160), 56, tr="Выше!"))
    return "".join(o)


def g_solstice(v):
    o = [f'<circle cx="1200" cy="460" r="130" {st("#ffd84a", 8)}/>' + sun_rays(1200, 460, 140, 16, "#ffd84a")]
    o.append(f'<circle cx="1160" cy="440" r="12" fill="{INK}"/><circle cx="1240" cy="440" r="12" fill="{INK}"/>' + line("M1150,500 Q1200,540 1250,500", 7))
    o.append(f'<rect x="0" y="800" width="1600" height="200" fill="#3d9bd6"/>')
    o.append(A(C.kuzak(("sleepy", "angry", "sleepy"), "hold"), 400, 820, 1.0) + alarm(400, 560, 1.0))
    o.append(tag(1200, 270, "uptime 18h", 40))
    o.append(bubble(330, 170, "Кояш батмый!", (420, 440), 56, tr="Солнце не садится!"))
    return "".join(o)


def g_kazan_wash(v):
    o = []
    for k in range(6):
        o.append(C.kazan(560 + (k % 3) * 220, 950 - (k // 3) * 200, 1.3, fire=False))
    o.append(foam(800, 500, 30, 22))
    o.append(A(C.abi("smug", "hips"), 220, 950, 1.0) + A(C.zilant("worried", chest=False), 1380, 950, 0.9))
    o.append(bubble(1250, 170, "Юабыз!", (1300, 500), 64, tr="Моем!"))
    return "".join(o)


def g_tea_run(v):
    o = [A(C.kuzak(("worried", "smug", "worried"), "hold"), 1100, 950, 1.0) + C.piala(1100, 680, 1.8) + steam(1100, 620, 0.8, seed=23)]
    o.append(speed(880, 760, 180, 160, 4, 30, INK, 7))
    for k in range(3):
        o.append(A(C.echpochmak(("worried", "joy", "worried")), 240 + k * 180, 950, 0.55))
    o.append(tag(1100, 360, "canary", 40))
    o.append(bubble(330, 170, "Түкмә!", (300, 600), 70, tr="Не пролей!"))
    return "".join(o)


def g_blind_team(v):
    o = [rack(600, 950, 400, 760, seed=24)]
    for k, (x, ch) in enumerate(((300, C.kuzak(("worried", "shout", "worried"), "up")), (1220, C.zilant("angry", chest=False)), (1450, C.abi("angry", "pin")))):
        o.append(A(ch, x, 950, 0.85))
    o.append(blindfold(300, 700, 140) + blindfold(1220, 700, 130) + blindfold(1450, 680, 120))
    o.append(stick(380, 600, 560, 420) + stick(1140, 560, 980, 420))
    o.append(burst(770, 410, 70, "#ffffff", 10))
    o.append(bubble(330, 170, "Кем анда?", (300, 500), 64, tr="Кто там?"))
    return "".join(o)


def g_chuvash_ram(v):
    o = [sheep(800, 950, 1.1, "chew")]
    o.append(line("M920,820 L1180,760", 6, WOOD_D) + A(C.chuvash_man("derp", "wave"), 1300, 950, 1.0))
    o.append(A(C.kuzak(("shock", "shout", "shock"), "point"), 360, 950, 0.95))
    o.append(bubble(330, 170, "Бу безнең сарык!", (440, 480), 52, tr="Это наш баран!"))
    return "".join(o)


def g_sabantuy_day(v):
    o = [kolga(260, 950, 180), A(C.atach(crow=True), 260, 190, 0.5), A(C.kuzak(("angry", "shout", "angry"), "up"), 260, 700, 0.5)]
    o.append(sack_runner(560, 950, 0.7) + sack_runner(760, 950, 0.7, ("shock", "shout", "shock"), rot=-20))
    o.append(A(C.koreshche("grin", "kamzol", rip=False), 1040, 950, 0.9) + A(C.koreshche("shout", "shirt", RED, GOLD, rip=False), 1240, 950, 0.9))
    o.append(f'<path d="M1340,900 L1540,900 Q1540,950 1440,950 Q1340,950 1340,900Z" {st(MILK)}/>' + A(C.abi("joy", "offer"), 1480, 900, 0.5))
    o.append(sheep(900, 470, 0.75))
    o.append(bubble(700, 170, "Сабантуй!", (760, 380), 64, tr="Сабантуй!"))
    return "".join(o)


def g_hay_sleep(v):
    o = [f'<path d="M200,950 Q300,700 800,680 Q1300,700 1400,950Z" {st("#e8c86a", 8)}/>']
    for k, (x, ch) in enumerate(((520, C.kuzak(("sleepy", "sleepy", "sleepy"), "rest")), (800, C.zilant("sleepy", chest=False)), (1080, C.echpochmak(("sleepy", "sleepy", "sleepy"))))):
        o.append(A(ch, x, 820, 0.55, rot=(-70, 0, 70)[k]))
    o.append(zzz(860, 520, 1.3))
    o.append(A(C.atach(), 1460, 950, 0.7) + medal(1460, 700, 1.0))
    o.append(bubble(330, 170, "Арыдык!", (520, 620), 64, tr="Устали!"))
    return "".join(o)


def g_prize_count(v):
    o = [towel(420, 380, 120, "", RED), towel(600, 380, 120, "", GREEN), towel(780, 380, 120, "", "#2f6fb5")]
    o.append(A(C.atach(), 1000, 950, 0.7) + sheep(1300, 950, 0.9, "chew"))
    o.append(f'<path d="M1430,780 l50,-20 l10,40 l-50,10Z" {st(MILK, 4)}/>')
    o.append(A(C.kuzak(("smug", "joy", "smug"), "hold"), 300, 950, 0.95)
             + f'<rect x="240" y="660" width="120" height="150" rx="6" {st(MILK)}/>' + line("M260,700 l80,0 M260,730 l80,0 M260,760 l40,0", 5))
    o.append(bubble(330, 170, "Барысы да безнеке!", (300, 560), 48, tr="Всё наше!"))
    return "".join(o)


def g_kaban_swim(v):
    o = [f'<rect x="0" y="760" width="1600" height="240" fill="#3d9bd6"/>', f'<rect x="100" y="620" width="420" height="30" {st(WOOD)}/>'
         + line("M140,650 L140,1000 M480,650 L480,1000", 16, WOOD_D)]
    o.append(A(C.kuzak(("joy", "shout", "joy"), "up"), 700, 640, 0.8, rot=30) + speed(560, 560, 200, 120, 3, 30, INK, 6))
    o.append(A(su("joy", False), 1200, 980, 1.0) + tiubeteika(1320, 600, 110, GREEN_D, tilt=20))
    o.append(drops(760, 760, 5, 1.4, "#ffffff"))
    o.append(bubble(330, 170, "Су җылы!", (520, 520), 64, tr="Вода тёплая!"))
    return "".join(o)


def g_bye_june(v):
    o = [kolga(1100, 950, 220), A(C.atach(crow=True), 1100, 230, 0.6)]
    o.append(flying_sheet(1100, 330, 1.6, -8, "ИЮНЬ", "30"))
    o.append(A(C.kuzak(("joy", "joy", "wink"), "wave"), 500, 950, 0.95) + A(C.abi("joy", "offer"), 760, 950, 0.8))
    o.append(bubble(330, 170, "Сау бул, июнь!", (440, 480), 56, tr="Прощай, июнь!"))
    return "".join(o)


GAGS_MONTH = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith("g_")}
