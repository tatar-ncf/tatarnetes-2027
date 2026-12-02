"""November: the matchmaker schedules a wedding, and the cloud sends the bill.

1600 × 1000 stage, ground at 950. Each function is a separate comic beat.
"""
import characters as C
from kit import INK, MILK, GOLD, GOLD_L, GREEN, RED, WOOD, st, line, tulip
from gags import A, bubble, label, burst, speed, drops, flying_sheet, rack, feathers
from gags_jun import towel, pillow_bag, stick
from gags_feb import long_finger
from gags_may import wrap


def _pod(x, y=940, s=1.2, rot=0, expr='shock', arms='up'):
    return A(C.kuzak((expr, 'shout', expr), arms), x, y, s, rot)


def _match(x, y=940, rot=0, pose='push'):
    return A(C.abi('joy', pose), x, y, 1.2, rot)


def _tri(x, y=940, s=1.2, rot=0):
    return A(C.echpochmak(('worried', 'shout', 'joy')), x, y, s, rot)


def _hit(x, y):
    return burst(x, y, 70, MILK) + speed(x-75, y+40, 150, 150)


def _say(text, tr, x=350, tail=(360, 510)):
    return bubble(x, 180, text, tail, 54, tr=tr)


def _seat(x, y=940, tag='node', rot=0):
    b = (f'<path d="M{x-110},{y} v-380 h220 v380 M{x-110},{y-160} h220" fill="none" stroke="{INK}" stroke-width="22"/>'
         + f'<rect x="{x-120}" y="{y-170}" width="240" height="30" rx="8" {st(WOOD)}/>'
         + label(x, y-320, tag, 36, GOLD_L) + tulip(x, y-240, 1.2, RED, GOLD))
    return f'<g transform="rotate({rot} {x} {y-180})">{b}</g>'


def _ribbon(path, color=RED):
    return line(path, 22, INK) + line(path, 13, color)


def _coins(x, y, n=12):
    return ''.join(f'<ellipse cx="{x+(k%6)*66}" cy="{y-(k//6)*95-(k%3)*24}" rx="24" ry="19" {st(GOLD, 4)}/>' for k in range(n))


def _bill(x, y, h=460, rot=0):
    b = f'<path d="M{x-90},{y} h180 v{h} l-30,-16 l-30,16 l-30,-16 l-30,16 l-30,-16 l-30,16Z" {st(MILK)}/>'
    b += label(x, y+62, '₽', 48, GOLD_L)
    b += ''.join(line(f'M{x-60},{y+110+k*40} h120', 5) for k in range(max(1, int((h-130)/40))))
    return f'<g transform="rotate({rot} {x} {y})">{b}</g>'


def _tray(x, y, rot=0):
    b = f'<ellipse cx="{x}" cy="{y}" rx="220" ry="28" {st(MILK)}/>'
    b += C.chakchak(x-85, y-15, 1.5) + C.piala(x+100, y-15, 1.7)
    return f'<g transform="rotate({rot} {x} {y})">{b}</g>'


def g_nov_affinity(v):
    return (_seat(850, tag='A') + _seat(1260, tag='B', rot=17)
            + _match(300, rot=10) + _pod(760, 830, 1.35, 24) + _tri(1240, 900, 1.15, -18)
            + _ribbon('M400,700 Q600,500 840,700 L1140,760')
            + _tray(1210, 430, -22) + _hit(1050, 780) + label(760, 420, 'A', 42)
            + _say('Әйдә!', 'Давай!'))


def g_nov_taint(v):
    return (_seat(790, tag='NoSchedule') + _match(350, pose='pin') + _pod(780, 850, 1.3, -32)
            + A(C.samovar('shock', boiling=True), 1270, 940, 1.25, 14)
            + _ribbon('M560,700 L1010,700') + C.ichigi(920, 480, 3, RED)
            + _hit(1040, 740) + drops(1190, 540, 5, 1.5) + _say('Юк!', 'Нет!'))


def g_nov_kalym(v):
    return (_bill(800, 280, 640) + _match(350, pose='offer')
            + A(C.zilant('cry', chest=False), 820, 950, 1.4, -12) + _pod(1280, 940, 1.15, 14)
            + C.sandyk(650, 940, 360, 170) + _coins(610, 690, 17)
            + _ribbon('M900,760 Q1120,700 1160,870') + _hit(1160, 880)
            + _say('Ай-яй!', 'Ай-ай!'))


def g_nov_quorum(v):
    return (C.sandyk(800, 930, 600, 230) + _tri(800, 700, 1.4, -8)
            + _match(330, pose='offer') + _pod(1270, 940, 1.2, 12)
            + _ribbon('M430,700 Q790,450 1170,700') + label(800, 290, '2/3', 56)
            + _tray(980, 490, 28) + _hit(1110, 640) + drops(1180, 590, 4, 1.2)
            + _say('Тот!', 'Лови!'))


def g_nov_capacity(v):
    return (_seat(820, tag='CPU', rot=12) + _pod(730, 780, 1.3, -20)
            + _tri(1000, 820, 1.25, 28) + _match(350, rot=12)
            + pillow_bag(870, 780, 2.1, 10) + _hit(920, 860) + feathers(900, 710, 22, 5)
            + _bill(1280, 470, 400, 16) + _say('Тагын!', 'Ещё!'))


def g_nov_pvc(v):
    return (C.sandyk(820, 940, 510, 260) + _pod(760, 750, 1.25, -15)
            + _match(340, pose='push') + A(C.zilant('angry', chest=False), 1280, 940, 1.25, 10)
            + _ribbon('M450,740 L680,790 L1130,760') + label(820, 850, 'RWO', 44)
            + _tray(960, 450, -28) + _hit(1110, 780) + _say('Минеке!', 'Моё!'))


def g_nov_readiness(v):
    return (_match(320, pose='pour') + _pod(790, 940, 1.35, -12)
            + A(C.samovar('shout', boiling=True, pour=True), 1270, 940, 1.25, -12)
            + C.piala(680, 680, 4) + _ribbon('M1160,660 Q1000,400 750,640', '#c48a52')
            + drops(820, 640, 7, 1.6, '#c48a52') + _tray(490, 840, -25)
            + _hit(520, 850) + label(790, 350, '503', 52) + _say('Эссе!', 'Горячо!'))


def g_nov_spread(v):
    return (_seat(500, tag='A', rot=-20) + _seat(1100, tag='B', rot=20)
            + _pod(530, 820, 1.2, -20) + _tri(1090, 820, 1.2, 20) + _match(800, 920, pose='pin')
            + stick(570, 720, 1040, 720) + _hit(790, 720)
            + C.piala(300, 500, 2) + C.chakchak(1280, 500, 2) + speed(1250, 560, 130)
            + _say('Сак бул!', 'Осторожно!', 350, (600, 500)))


def g_nov_webhook(v):
    return (_match(380, pose='pin') + _pod(800, 910, 1.35, -18) + _tri(1250, 940, 1.2, -15)
            + towel(800, 600, 240, '403', RED) + _ribbon('M450,720 L1320,720')
            + C.balesh(1030, 450, 2.8) + _hit(1060, 760) + speed(1000, 510, 160)
            + _say('Яп!', 'Закрой!'))


def g_nov_service(v):
    return (A(C.samovar('dizzy', boiling=True, pour=True), 790, 940, 1.55, 10)
            + _match(320, pose='offer') + _pod(1270, 940, 1.2, -15)
            + _ribbon('M680,650 Q500,530 430,770', '#c48a52')
            + _ribbon('M920,650 Q1120,500 1180,750', '#c48a52')
            + C.piala(470, 800, 2.8) + C.piala(1160, 790, 2.8)
            + drops(1030, 540, 5, 1.5) + _hit(1070, 830) + label(790, 350, '80', 48)
            + _say('Тот!', 'Лови!'))


def g_nov_drain(v):
    return (_seat(770, tag='drain', rot=26) + _pod(790, 760, 1.3, 42)
            + _match(340, rot=14) + A(C.zilant('shock', chest=False), 1290, 940, 1.25, 12)
            + pillow_bag(1050, 670, 1.8, 38) + feathers(1080, 610, 20, 11)
            + _tray(1230, 450, 20) + _hit(1110, 810) + _say('Кит!', 'Уходи!'))


def g_nov_hpa(v):
    return (_seat(700, tag='×3', rot=-12) + _seat(1080, tag='×6', rot=18)
            + _match(310, pose='offer') + _pod(720, 780, 1.3, -18) + _tri(1170, 860, 1.3, 24)
            + C.chakchak(910, 930, 3.4) + C.chakchak(930, 740, 2.8) + C.chakchak(960, 570, 2.2)
            + _hit(1050, 580) + _coins(1080, 410, 8) + _say('Тагын!', 'Ещё!'))


def g_nov_secret(v):
    return (C.sandyk(820, 930, 440, 230) + A(C.zilant('shock', chest=False), 820, 720, 1.25, 16)
            + A(C.su_anasy('angry', False), 330, 940, 1.2) + _pod(1290, 940, 1.2, -16)
            + C.key_comb(1000, 500, 2.4, -25) + _ribbon('M410,720 L1000,510 L1180,740')
            + _hit(1010, 520) + _coins(600, 370, 8) + _say('Минеке!', 'Моё!'))


def g_nov_budget(v):
    # A FinOps receipt becomes the wedding carpet and trips the procession.
    return (_match(290, pose='hips') + _pod(830, 850, 1.4, -38)
            + A(C.zilant('cry', chest=False), 1260, 900, 1.3, 22)
            + f'<path d="M400,930 Q660,800 860,910 L1320,910 L1320,790 Q1120,690 1100,400 L940,400 Q930,780 1100,830 L850,830 Q650,720 400,850Z" {st(MILK)}/>'
            + label(1020, 460, 'quota', 40) + label(1010, 540, '₽₽₽', 44, GOLD)
            + line('M980,590 l75,0 M990,630 l75,0 M1000,670 l75,0', 5)
            + C.sandyk(510, 930, 270, 150) + _coins(650, 540, 15)
            + C.piala(1170, 350, 2.5) + _hit(890, 850) + speed(870, 530, 160)
            + _say('Ай-яй!', 'Ай-ай!'))

def g_nov_deadlock(v):
    return (_match(320, pose='offer') + _pod(670, 930, 1.35, 20) + _tri(1130, 930, 1.4, -20)
            + C.chakchak(900, 720, 3.4) + _ribbon('M580,700 Q900,900 1220,680', GOLD)
            + _tray(790, 400, -14) + drops(880, 490, 6, 1.3, GOLD)
            + _hit(900, 760) + label(900, 310, 'lock', 44) + _say('Тарт!', 'Тяни!'))


def g_nov_dns(v):
    # Swapped place cards send the procession through a loop of wedding ribbon.
    return (_seat(630, tag='B', rot=-24) + _seat(1180, tag='A', rot=20)
            + _match(320, pose='push')
            + _pod(690, 830, 1.4, 32) + _tri(1200, 880, 1.3, -25)
            + _ribbon('M440,730 Q450,430 750,400 Q1080,370 1110,660 Q1100,850 850,810 L720,690')
            + label(700, 470, 'A', 46) + label(1180, 410, 'B', 46)
            + f'<g transform="rotate(-25 960 330)">{towel(960, 330, 150, "DNS", GREEN)}</g>'
            + C.piala(1050, 510, 2.8) + drops(1080, 570, 5, 1.4)
            + _hit(970, 790) + speed(880, 600, 170)
            + _say('Кайда?', 'Где?'))

def g_nov_priority(v):
    return (_seat(830, tag='100', rot=16) + _pod(790, 790, 1.3, 35)
            + _match(340, rot=16) + A(C.koreshche('grin', 'kamzol', rip=False), 1200, 940, 1.4, -12)
            + pillow_bag(1020, 530, 1.6, 32) + feathers(1040, 450, 18, 17)
            + _hit(1050, 740) + label(710, 360, '0', 48) + _say('Әйдә!', 'Давай!'))


def g_nov_rollout(v):
    # A wedding buffet becomes a rolling deployment with a collapsing old tier.
    o = line('M660,930 V440 M1060,930 V440',24,WOOD)
    for y,w in ((850,650),(630,530),(410,400)):
        o += f'<rect x="{860-w/2}" y="{y}" width="{w}" height="35" rx="15" {st(MILK)}/>'
        o += tulip(860,y+20,1.2,RED,GOLD)
    o += _match(440,940,15,'offer') + _pod(790,940,1.35,-25) + _tri(1310,900,1.35,30)
    o += _tray(750,800,-30) + C.balesh(1070,430,3.6)
    o += C.chakchak(1140,610,1.8) + C.piala(1410,490,2)
    o += _hit(1050,650) + speed(1120,470,160,180)
    o += label(670,600,'v1',40) + label(1070,235,'v2',40)
    o += _ribbon('M500,330 Q860,230 1330,350')
    return o + _say('Тот!','Лови!',450,(490,550))


def g_nov_timeout(v):
    return (_match(330, pose='offer') + _pod(780, 940, 1.35, 18) + _tri(1240, 940, 1.2, -16)
            + _ribbon('M430,720 Q760,590 1130,730 Q900,980 720,790')
            + C.balesh(620, 610, 2.5) + _tray(1110, 450, -20)
            + _hit(1050, 810) + label(790, 340, 'TTL=0', 48)
            + _say('Ашыйк!', 'Поедим!'))


def g_nov_sidecar(v):
    return (_match(310, pose='push') + wrap(790, 950, 560, 500, _pod(790, 900, 1.3, 15), 20)
            + A(C.samovar('shock', boiling=True), 1260, 940, 1.3, 15)
            + _ribbon('M450,710 L650,800 L1130,720') + _hit(1080, 780)
            + drops(1150, 510, 5, 1.4) + C.piala(1010, 450, 2.5)
            + label(790, 360, '1+1', 48) + _say('Тарт!', 'Тяни!'))


def g_nov_stateful(v):
    return (C.sandyk(760, 940, 420, 220) + C.sandyk(1180, 940, 340, 180)
            + _pod(740, 720, 1.25, 14) + _tri(1190, 760, 1.15, -18) + _match(320, rot=15)
            + _ribbon('M430,730 L680,820 L1110,820') + label(760, 850, '0', 44)
            + label(1190, 860, '1', 44) + _hit(980, 850) + _tray(1040, 420, -26)
            + _say('Сак бул!', 'Осторожно!'))


def g_nov_probe(v):
    return (_match(330, pose='pin') + A(C.zilant('sleepy', chest=False), 790, 940, 1.5, -12)
            + _pod(1280, 940, 1.15, 14) + stick(420, 640, 720, 690)
            + _hit(710, 680) + C.balesh(1030, 440, 3) + _tray(1140, 770, 25)
            + speed(1000, 510, 150) + label(780, 350, 'probe', 44) + _say('Тор!', 'Вставай!'))


def g_nov_network(v):
    # A wedding towel is a literal network filter: tea cannot reach the guest.
    return (A(C.samovar('shout', boiling=True, pour=True), 360, 930, 1.45, 14)
            + _match(820, 820, pose='pin') + _pod(1260, 930, 1.35, 18)
            + towel(820, 620, 230, 'deny', RED)
            + _ribbon('M460,680 Q620,540 670,690', '#c48a52')
            + _ribbon('M660,690 Q550,760 510,840', '#c48a52')
            + C.piala(1160, 720, 3.2, tea=False) + C.piala(510, 900, 2.7)
            + _hit(650, 690) + drops(590, 750, 9, 1.8, '#c48a52')
            + C.chakchak(1050, 440, 2.7) + speed(1000, 490, 150)
            + _say('Юк!', 'Нет!', 1050, (880, 430)))

def g_nov_image(v):
    return (_match(320, pose='push') + _pod(780, 940, 1.3, 16) + A(C.shurale('grin', 'tickle'), 1280, 940, 1.2)
            + C.balesh(910, 920, 4.2) + long_finger(1160, 700, 830, 510, -30)
            + _ribbon('M430,710 L670,700') + label(790, 380, 'sha256', 40)
            + _hit(820, 520) + C.piala(1090, 420, 2.5) + speed(1040, 480, 150)
            + _say('Тарт!', 'Тяни!'))


def g_nov_oom(v):
    return (_seat(820, tag='RAM', rot=22) + _match(330, pose='offer')
            + A(C.kuzak(('stuffed', 'shock', 'stuffed'), 'up', stuffed=True), 790, 880, 1.4, 15)
            + _tri(1260, 940, 1.2, 18) + C.balesh(660, 660, 3.3)
            + _hit(970, 860) + _tray(1120, 460, 28) + label(800, 330, 'OOM', 60)
            + _say('Тәмле!', 'Вкусно!'))


def g_nov_backup(v):
    return (C.sandyk(780, 940, 480, 220) + _match(320, pose='offer')
            + _pod(750, 720, 1.25, -15) + _tri(1250, 940, 1.25, 18)
            + towel(510, 330, 170, 'snap', GREEN) + pillow_bag(1070, 550, 2, 25)
            + feathers(1040, 470, 22, 26) + _hit(1080, 780)
            + _ribbon('M430,730 L680,810 L1140,740') + _say('Тот!', 'Лови!'))


def g_nov_preemption(v):
    # PDB is a best-effort constraint during scheduler preemption, not a lock.
    return (_seat(850, tag='prod', rot=22) + _match(300, rot=15)
            + A(C.koreshche('grin', 'kamzol', rip=False), 870, 920, 1.45, 12)
            + _pod(1200, 660, 1.3, 54) + _tri(1280, 950, 1.1, -16)
            + _ribbon('M420,720 L680,770 L1040,690')
            + pillow_bag(1110, 820, 1.7, 30) + feathers(1060, 680, 20, 27)
            + _tray(640, 410, -26) + _hit(1070, 740)
            + label(830, 330, '1000', 48) + label(1240, 300, 'PDB=1', 40)
            + _say('Сак бул!', 'Осторожно!'))

def g_nov_egress(v):
    return (A(C.samovar('shock', pour=True), 790, 940, 1.5, -14)
            + _match(320, pose='pour') + _pod(1280, 940, 1.25, 16)
            + _ribbon('M920,650 Q1100,400 1180,700', '#c48a52')
            + _bill(1090, 320, 540, 14) + C.piala(1180, 760, 3)
            + _coins(570, 450, 13) + drops(1040, 600, 5, 1.5) + _hit(1120, 810)
            + _say('Ай-яй!', 'Ай-ай!'))


def g_nov_pending(v):
    return (_seat(820, tag='Pending', rot=15) + _match(330, pose='pin')
            + _pod(780, 790, 1.35, -20) + _tri(1240, 940, 1.3, 18)
            + C.balesh(900, 920, 3.4) + _ribbon('M430,720 Q780,520 1160,740')
            + _hit(1030, 780) + C.piala(1050, 440, 2.6) + speed(1010, 500, 150)
            + _say('Кайда?', 'Где?'))


def g_nov_goodbye(v):
    return (_match(330, pose='push') + _pod(740, 900, 1.3, 24) + _tri(1260, 930, 1.25, -15)
            + C.sandyk(800, 950, 500, 220) + _ribbon('M430,720 L680,800 L1160,760')
            + flying_sheet(950, 360, 1.4, -16, 'НОЯБРЬ', '30')
            + _bill(1200, 450, 360, 24) + _coins(600, 480, 10) + _hit(1080, 820)
            + _say('Сау бул, ноябрь!', 'Прощай, ноябрь!', 410, (360, 510)))


GAGS_MONTH = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith("g_")}
