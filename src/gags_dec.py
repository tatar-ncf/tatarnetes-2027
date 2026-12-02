"""December: Kysh babai delivers releases while Kar kyzy protects quorum.

All action uses the 1600 × 1000 stage, ground at y=950.
"""
import characters as C
from kit import INK, MILK, GOLD, GOLD_L, GREEN, RED, WOOD, st, line, tulip, steam
from gags import A, bubble, label, burst, speed, drops, flying_sheet, rack, firework
from gags_feb import long_finger
from gags_jun import pillow_bag, towel, stick
from gags_may import wrap


def _frost(x, y=940, s=1.3, rot=0):
    return A(C.kysh_babai('shock'), x, y, s, rot)


def _snow(x, y=940, s=1.3, rot=0):
    svg = C.kar_kyzy('worried')
    # Extend the existing arms to catch cargo; retain the original two hands.
    svg = svg.replace('M156,210 Q130,250 150,280', 'M156,210 Q100,235 65,265')
    svg = svg.replace('cx="152" cy="284"', 'cx="65" cy="265"')
    svg = svg.replace('M244,210 Q270,250 250,280', 'M244,210 Q300,235 335,265')
    svg = svg.replace('cx="248" cy="284"', 'cx="335" cy="265"')
    return A(svg, x, y, s, rot)


def _pod(x, y=940, s=1.25, rot=0):
    return A(C.kuzak(('shock', 'shout', 'joy'), 'up'), x, y, s, rot)


def _vote(x, y=940, s=1.25, rot=0):
    return A(C.echpochmak(('joy', 'shout', 'worried'), vote=(('1', GREEN), ('1', GREEN), ('0', RED))), x, y, s, rot)


def _say(text, tr, x=340, tail=(350, 490)):
    return bubble(x, 160, text, tail, 54, tr=tr)


def _hit(x, y):
    return burst(x, y, 75, MILK) + speed(x-80, y+45, 155, 170)


def _rope(path):
    return line(path, 20, INK) + line(path, 11, GOLD)


def _gift(x, y, tag='v2', w=200, rot=0):
    # Large parcels sit below and beside faces, never across the entire pod.
    if w >= 280:
        x, y, w = x + 155, min(y + 100, 940), w * .8
    b = (f'<rect x="{x-w/2}" y="{y-w}" width="{w}" height="{w}" rx="12" {st(GREEN)}/>'
         + f'<rect x="{x-15}" y="{y-w}" width="30" height="{w}" fill="{GOLD}"/>'
         + line(f'M{x-w/2},{y-w*.65} h{w}', 24, GOLD)
         + f'<path d="M{x},{y-w} q-90,-100 -95,-30 q5,25 95,30 q90,-100 95,-30 q-5,25 -95,30" fill="none" stroke="{GOLD}" stroke-width="12"/>'
         + label(x, y-w*.25, tag, 36, MILK))
    return f'<g transform="rotate({rot} {x} {y-w/2})">{b}</g>'


def _sleigh(x=800, y=930, w=650, rot=0, color=RED):
    b = (f'<path d="M{x-w/2},{y-220} Q{x-w/2+40},{y-60} {x+w/2-80},{y-130} L{x+w/2},{y-300} L{x+w/2+40},{y-260} L{x+w/2-20},{y-80} L{x-w/2},{y-80}Z" {st(color)}/>'
         + line(f'M{x-w/2-40},{y} h{w+40} q80,0 80,-80', 18, GOLD)
         + line(f'M{x-w/3},{y-80} v80 M{x+w/3},{y-80} v80', 14, WOOD)
         + tulip(x, y-150, 2.2, GOLD_L, GOLD))
    return f'<g transform="rotate({rot} {x} {y-140})">{b}</g>'


def _ice(x, y, w=330):
    return (f'<path d="M{x-w/2},{y} l20,-210 l{w-40},-20 l20,230Z" fill="#bfe6ff" fill-opacity=".7" stroke="{INK}" stroke-width="7"/>'
            + line(f'M{x-w/3},{y-30} l90,-140 M{x+20},{y-30} l60,-100', 10, MILK))


def _tree(x, y, s=1):
    b = (line('M0,0 V-490', 24, WOOD)
         + f'<path d="M-190,-40 L-110,-160 H-150 L-70,-280 H-110 L0,-500 L110,-280 H70 L150,-160 H110 L190,-40Z" {st(GREEN)}/>'
         + ''.join(f'<circle cx="{a}" cy="{b}" r="18" {st(c, 4)}/>' for a,b,c in ((-60,-110,RED),(70,-190,GOLD),(-30,-290,GOLD),(25,-380,RED))))
    return f'<g transform="translate({x},{y}) scale({s})">{b}</g>'


def g_dec_arrival(v):
    return (_snow(330, rot=-15) + _frost(800, 760, 1.4, 15) + _pod(1290, rot=18)
            + _sleigh(rot=8) + _rope('M430,740 L650,790 L1160,750')
            + _gift(1090, 450, 'v2', 220, 28) + _hit(1130, 800)
            + speed(580, 860, 180, 240) + _say('Тот!', 'Лови!'))


def g_dec_quorum(v):
    return (C.sandyk(800, 930, 500, 230) + _vote(800, 700, 1.45, -12)
            + _snow(350, rot=12) + _frost(1280, rot=-12)
            + _rope('M440,730 L690,780 L1150,740') + _gift(1050, 470, 'v2', 220, 22)
            + _hit(1080, 700) + label(800, 280, '2/3', 56) + _say('Тарт!', 'Тяни!'))


def g_dec_canary(v):
    return (_frost(330, rot=10) + _snow(1280, rot=-12)
            + A(C.atach(crow=True), 800, 780, 1.35, 18) + _sleigh(820, 940, 510, -8)
            + _gift(660, 600, '1%', 180, -20) + _gift(1030, 430, '99%', 230, 20)
            + _rope('M440,740 L720,690 L1170,750') + _hit(1050, 750)
            + _say('Сак бул!', 'Осторожно!'))


def g_dec_partition(v):
    return (_ice(800, 950, 500) + _snow(370, rot=-15) + _frost(1240, rot=15)
            + _vote(810, 750, 1.4, 15) + _rope('M460,740 L800,820 L1140,730')
            + line('M650,920 L750,830 L710,800 L900,730', 9, INK)
            + _hit(820, 820) + _gift(1100, 460, 'v2', 210, 24)
            + label(800, 310, '2/3', 52) + _say('Тот!', 'Лови!'))


def g_dec_freeze(v):
    return (_frost(790, 940, 1.5, -8) + _ice(790, 940, 430)
            + _snow(340, rot=12) + A(C.zilant('shout', chest=False, fire=True), 1270, 940, 1.25, -10, flip=True)
            + _gift(700, 640, 'v2', 210, -15) + drops(1020, 730, 6, 1.5)
            + _hit(1040, 820) + C.piala(1130, 440, 2.5) + _say('Салкын!', 'Холодно!'))


def g_dec_rollback(v):
    return (_snow(330, rot=-20) + _frost(800, 750, 1.4, -24) + _pod(1280, rot=-20)
            + _sleigh(rot=-12) + _rope('M430,730 L660,790 L1150,730')
            + _gift(620, 450, 'v2', 220, -25) + _gift(1090, 780, 'v1', 210, 12)
            + _hit(1090, 800) + speed(1020, 480, 0, 220)
            + _say('Тарт!', 'Тяни!'))


def g_dec_checksum(v):
    # The expected digest and the parcel's digest differ: admission rebounds.
    return (_frost(350, 940, 1.4, 20) + _snow(1210, 940, 1.4, -16)
            + _pod(790, 790, 1.4, -28) + _gift(900, 940, 'b2', 250, 18)
            + towel(1140, 740, 140, 'a1', GREEN)
            + line('M1060,710 L920,630', 32, WOOD)
            + f'<rect x="860" y="560" width="100" height="130" rx="10" {st(RED)}/>'
            + label(910, 650, '403', 36) + label(800, 340, 'sha256', 44)
            + _hit(990, 770) + C.chakchak(610, 440, 2.6)
            + C.piala(980, 400, 2.6) + speed(690, 580, 160, 160)
            + _rope('M440,740 L700,810') + _say('Юк!', 'Нет!', 1250, (1230, 490)))

def g_dec_leader(v):
    # The new term's baton knocks the previous leader out of the sleigh.
    return (_sleigh(820, 940, 700) + _snow(360, 940, 1.35, 12)
            + _vote(870, 750, 1.45, -12) + _frost(1260, 880, 1.3, 32)
            + stick(450, 730, 930, 540) + label(690, 500, 'term 8', 46)
            + _gift(1230, 460, 'term 7', 230, 40)
            + _hit(1110, 660) + C.piala(1090, 350, 2.5) + drops(1140, 410, 5, 1.4)
            + _rope('M440,760 L730,810') + speed(1130, 560, 150)
            + label(860, 280, '2/3', 52) + _say('Булды!', 'Готово!'))

def g_dec_hpa(v):
    return (_frost(330, rot=12) + _pod(710, 930, 1.4, -12)
            + _gift(1040, 920, '×2', 220, -8) + _gift(1080, 700, '×4', 210, 12)
            + _gift(1060, 490, '×8', 200, -16) + _gift(1320, 480, '×16', 180, 28)
            + _snow(1300, 940, 1.25, -16) + _hit(1150, 790)
            + _rope('M440,770 L590,780 L1000,850') + speed(1200, 510, 150)
            + _say('Тагын!', 'Ещё!'))


def g_dec_mesh(v):
    return (_tree(800, 940, 1.45) + _frost(330, rot=-15) + _snow(1270, rot=15)
            + _pod(800, 940, 1.25, 15) + _rope('M430,740 Q550,340 840,460 Q1100,580 1160,740 Q800,980 690,760')
            + _gift(1080, 460, '443', 190, 28) + _hit(1040, 790)
            + C.piala(620, 420, 2.3) + _say('Ярдәм!', 'Помогите!'))


def g_dec_pdb(v):
    # Three node-gifts; two remain tied to quorum while drain pulls the third.
    return (_snow(430, 910, 1.4, -18) + _frost(1230, 930, 1.4, 22)
            + _vote(760, 650, 1.3, -8)
            + _gift(550, 940, 'A', 240) + _gift(820, 940, 'B', 240)
            + _gift(1110, 790, 'C', 240, 32)
            + _rope('M380,740 L550,790 L820,790 L890,620')
            + _rope('M1160,720 L1110,650 L1000,620')
            + towel(1000, 360, 240, 'min=2', GREEN)
            + _hit(1010, 740) + C.chakchak(1300, 430, 2.4)
            + speed(1080, 500, 150) + _say('Юк!', 'Нет!', 350, (440, 450)))

def g_dec_readiness(v):
    return (_frost(330, rot=10) + _snow(1260, rot=-10)
            + A(C.samovar('shock', boiling=True, pour=True), 790, 930, 1.5, 14)
            + _gift(1040, 760, '503', 230, 12) + C.piala(1120, 500, 3)
            + drops(1060, 600, 8, 1.6, '#c48a52') + steam(800, 360, 1.5)
            + _hit(1080, 780) + _say('Эссе!', 'Горячо!'))


def g_dec_pull(v):
    return (_frost(330, rot=-18) + _snow(1250, rot=18) + _pod(790, 920, 1.4, 12)
            + _gift(790, 790, 'v2', 350, -10) + _ice(790, 940, 420)
            + _rope('M430,740 L670,680 L1150,740') + _hit(1050, 810)
            + C.ichigi(1080, 450, 3.4, RED) + speed(1020, 510, 150)
            + _say('Тарт!', 'Тяни!'))


def g_dec_secret(v):
    return (_frost(330, rot=15) + A(C.su_anasy('angry', False), 1270, 940, 1.25, -12)
            + _snow(790, 940, 1.4, -10) + C.sandyk(790, 940, 420, 220)
            + C.key_comb(1010, 480, 3, 24) + _rope('M430,740 L1010,490 L1160,740')
            + _gift(630, 480, 'TLS', 190, -20) + _hit(1020, 510)
            + _say('Минеке!', 'Моё!'))


def g_dec_oom(v):
    return (_frost(330, rot=12) + _snow(1260, rot=-15)
            + A(C.kuzak(('stuffed', 'shock', 'stuffed'), 'up', stuffed=True), 790, 880, 1.45, 10)
            + _sleigh(800, 940, 630, 12) + C.balesh(920, 890, 3.8)
            + _gift(1070, 450, 'OOM', 230, 28) + _hit(1080, 830)
            + C.chakchak(590, 450, 2.3) + _say('Тәмле!', 'Вкусно!'))


def g_dec_drift(v):
    return (rack(610, 930, 400, 550, seed=16) + _snow(330, rot=-12) + _frost(1270, rot=14)
            + A(C.shurale('grin', 'tickle'), 820, 920, 1.25, 12)
            + long_finger(900, 680, 1010, 400, -30) + _gift(1030, 470, 'v3', 220, 25)
            + _rope('M430,730 L690,820 L1160,730') + _hit(1020, 550)
            + label(800, 340, 'v2', 48) + _say('Сак бул!', 'Осторожно!'))


def g_dec_backup(v):
    o = C.sandyk(870,940,670,310)
    o += f'<path d="M530,630 L660,320 L1230,370 L1200,630Z" {st(GREEN)}/>'
    o += tulip(890,470,3.2,GOLD_L,GOLD)
    o += _snow(470,940,1.35,18) + _frost(1310,940,1.4,-18)
    o += _vote(850,570,1.15,-25) + _gift(1120,370,'snap',210,25)
    o += _rope('M570,720 Q860,530 1210,640')
    o += pillow_bag(1070,720,1.7,30) + pillow_bag(660,790,1.2,-20)
    o += _hit(1120,660) + speed(1040,470,110,160) + label(820,250,'2/3',40)
    return o + _say('Тот!','Лови!',440,(490,540))


def g_dec_limits(v):
    return (_sleigh(800, 940, 680, 8) + _frost(330, rot=-15) + _snow(1260, rot=15)
            + _pod(790, 780, 1.4, 18) + _gift(1060, 490, 'CPU', 250, 25)
            + _rope('M430,740 L700,820 L1150,740') + label(800, 810, '100m', 46)
            + _hit(1100, 810) + speed(540, 850, 180, 220)
            + _say('Тарт!', 'Тяни!'))


def g_dec_cron(v):
    return (_frost(330, rot=12) + _snow(1260, rot=-15)
            + A(C.atach(crow=True), 790, 910, 1.4, 16)
            + _gift(760, 770, '00:00', 320, 8) + _gift(1090, 460, 'v2', 210, 28)
            + _hit(1060, 770) + C.piala(570, 480, 2.5) + drops(600, 560, 5, 1.3)
            + _say('Тор!', 'Вставай!'))


def g_dec_queue(v):
    return (_snow(350, rot=12) + _pod(750, 920, 1.35, -18)
            + _gift(1000, 920, '1', 230, -12) + _gift(1120, 700, '2', 220, 14)
            + _frost(1260, 690, 1.3, 22) + _gift(1110, 470, '3', 210, 28)
            + _gift(650, 430, '4', 190, -35) + _hit(940, 800)
            + _rope('M470,730 L650,800 L1090,800') + speed(810, 430, 0, 180)
            + _say('Ярдәм!', 'Помогите!'))


def g_dec_timeout(v):
    return (_frost(800, 760, 1.4, -20) + _snow(330, rot=-15) + _pod(1270, rot=18)
            + _sleigh(rot=-8) + _rope('M430,740 L680,810 L1150,740')
            + _ice(1050, 940, 250) + _gift(1070, 470, '504', 230, 28)
            + _hit(1100, 810) + speed(530, 870, 180, 200)
            + _say('Сак бул!', 'Осторожно!'))


def g_dec_affinity(v):
    # A node label attracts the wrong gift like a giant horseshoe magnet.
    return (_tree(1120, 930, 1.35) + _snow(1280, 940, 1.25, 20)
            + _frost(340, 940, 1.4, 20) + _pod(790, 710, 1.4, 48)
            + _gift(780, 910, 'B', 260, 18) + _gift(1060, 560, 'A', 230, 30)
            + label(1110, 310, 'A', 54) + label(780, 320, 'A', 54)
            + _rope('M440,740 Q650,940 910,650 L1100,560')
            + _hit(1000, 650) + C.chakchak(1210, 430, 2.2)
            + speed(730, 440, 180, 170) + _say('Минеке!', 'Моё!'))

def g_dec_compact(v):
    # etcd revisions become a huge scroll wound around a rolling pin.
    return (C.sandyk(850, 940, 490, 230) + _vote(850, 710, 1.4, 10)
            + _snow(340, 940, 1.35, -15) + _frost(1270, 940, 1.35, 18)
            + f'<path d="M430,720 Q620,580 810,770 Q1040,950 1160,670 L1160,820 Q1030,1030 800,890 Q600,700 430,850Z" {st(MILK)}/>'
            + line('M520,740 l55,0 M610,750 l55,0 M700,800 l55,0 M840,850 l55,0 M940,880 l55,0', 5)
            + C.rolling_pin(370, 700, 540, 880, 3)
            + label(520, 590, 'rev 9', 44) + label(850, 290, '2/3', 52)
            + _gift(1100, 470, 'snap', 230, 30) + _hit(1100, 790)
            + C.chakchak(640, 430, 2.5) + _say('Тарт!', 'Тяни!'))

def g_dec_sidecar(v):
    return (_snow(330, rot=12) + _frost(1260, rot=-12)
            + wrap(800, 950, 570, 500, _pod(790, 880, 1.4, 12), 24)
            + _gift(1050, 470, '1+1', 220, 25) + _rope('M430,740 L690,810 L1150,740')
            + _hit(1080, 790) + C.piala(600, 440, 2.4) + drops(630, 540, 5, 1.3)
            + _say('Тот!', 'Лови!'))


def g_dec_bluegreen(v):
    return (_sleigh(580, 940, 470, -12, '#287bc1') + _sleigh(1080, 940, 470, 12, GREEN)
            + _frost(540, 760, 1.3, 20) + _snow(1090, 760, 1.3, -20)
            + _pod(800, 930, 1.3, -10) + _gift(790, 470, 'v2', 240, 15)
            + _rope('M430,610 Q800,850 1190,610') + _hit(800, 800)
            + label(480, 830, 'v1', 44) + label(1130, 830, 'v2', 44)
            + _say('Әйдә!', 'Давай!', 350, (500, 380)))


def g_dec_cert(v):
    # An expired certificate is an icicle key; warming it collapses the lock.
    return (_frost(340, 940, 1.4, 15) + _snow(1240, 930, 1.35, -16)
            + _pod(810, 820, 1.35, 26) + _gift(810, 940, 'TLS', 330, 10)
            + A(C.samovar('shout', boiling=True, pour=True), 540, 750, .95, 24)
            + C.key_comb(850, 520, 3.2, 20)
            + f'<path d="M710,480 L950,480 L910,650 L870,530 L830,680 L790,540 L750,620Z" fill="#bfe6ff" fill-opacity=".7" stroke="{INK}" stroke-width="6"/>'
            + _rope('M1130,740 L990,720 L900,550')
            + steam(680, 570, 1.7) + drops(970, 660, 8, 1.8)
            + _hit(1010, 790) + C.piala(1120, 430, 2.7) + label(850, 340, 'exp', 48)
            + _say('Ач!', 'Открой!'))

def g_dec_split(v):
    return (_frost(540, 890, 1.35, -15) + _vote(1100, 890, 1.4, 15)
            + _snow(810, 930, 1.3, -8) + pillow_bag(720, 550, 1.9, -30)
            + pillow_bag(920, 550, 1.9, 30) + _hit(810, 550)
            + _rope('M440,720 L790,800 L1200,720') + _gift(1240, 440, 'v2', 210, 30)
            + label(800, 290, '2/3', 52) + _say('Юк!', 'Нет!', 350, (530, 460)))


def g_dec_drain(v):
    return (_frost(330, rot=12) + _snow(1260, rot=-12) + _pod(800, 770, 1.4, 30)
            + _sleigh(800, 940, 630, 14) + _gift(1080, 480, 'drain', 220, 28)
            + _rope('M430,740 L690,800 L1150,740') + _hit(1070, 800)
            + pillow_bag(590, 470, 1.8, -24) + speed(1040, 530, 150)
            + _say('Кит!', 'Уходи!'))


def g_dec_gate(v):
    # Kar kyzy holds the release barrier; two yes votes lift it into the cargo.
    return (_frost(330, 940, 1.4, 18) + _snow(840, 940, 1.4, -12)
            + _vote(1280, 940, 1.25, -12) + _gift(570, 870, 'v2', 290, 18)
            + line('M850,730 V950', 26, WOOD)
            + line('M490,490 L1130,890', 28, INK) + line('M490,490 L1130,890', 17, RED)
            + _rope('M930,740 L1140,700 L1220,620')
            + label(1020, 410, '2/3', 52) + _hit(620, 590)
            + C.chakchak(600, 410, 2.6) + C.piala(1080, 520, 2.8)
            + speed(680, 480, 120) + _say('Булды!', 'Готово!'))

def g_dec_final_test(v):
    return (_frost(330, rot=12) + _snow(1260, rot=-12) + _pod(790, 920, 1.4, 15)
            + _gift(790, 790, 'prod', 330, 10) + C.balesh(1040, 440, 3.3)
            + _rope('M430,740 L690,690 L1150,740') + _hit(1060, 760)
            + C.piala(1070, 470, 2.6) + drops(1080, 560, 6, 1.5)
            + _say('Тот!', 'Лови!'))


def g_dec_goodbye(v):
    return (firework(300, 330, 130, GOLD, 31) + firework(1290, 310, 140, RED, 32)
            + _frost(480, 820, 1.35, 12) + _snow(1110, 820, 1.3, -12)
            + _vote(800, 710, 1.25, -8) + _pod(1350, 940, 1.0, 18)
            + _sleigh(800, 940, 940, 4) + _gift(790, 820, 'v2028', 240, 8)
            + _rope('M580,660 L800,740 L1020,660')
            + flying_sheet(800, 210, 1.1, -18, 'ДЕКАБРЬ', '31')
            + _hit(1250, 820) + C.chakchak(1400, 570, 1.7)
            + A(C.abi('joy', 'offer'), 150, 950, 1.1, rot=-6) + C.chakchak(260, 700, 1.6)
            + A(C.zilant('joy', chest=False), 1530, 760, 1.0, rot=-24) + firework(1530, 470, 90, GREEN, 33)
            + A(C.samovar('joy', boiling=True), 360, 950, 0.9, rot=8) + firework(360, 560, 80, GOLD_L, 34)
            + bubble(400, 120, 'Сау бул, декабрь!', (480, 400), 44, tr='Прощай, декабрь!')
            + bubble(1250, 130, 'Яңа ел белән!', (1100, 420), 48, tr='С Новым годом!'))


GAGS_MONTH = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith("g_")}
