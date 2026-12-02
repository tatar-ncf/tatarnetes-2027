"""September: Äbi's practical CKA course, on a 1600 × 1000 stage."""
import characters as C
from kit import INK, MILK, GOLD, GOLD_L, GREEN, GREEN_D, RED, WOOD, SILVER, st, line, tulip, tiubeteika
from gags import A, bubble, burst, speed, label, drops, rack, flying_sheet, steam
from gags_may import wrap


def _abi(x, y=950, pose="push", rot=0):
    return A(C.abi("shock" if rot else "joy", pose), x, y, 1.3, rot=rot)


def _pod(x, y=950, pose="up", rot=0):
    return A(C.kuzak(("shock", "shout", "worried"), pose), x, y, 1.25, rot=rot)


def _dragon(x, y=950, rot=0):
    return A(C.zilant("shock", chest=False), x, y, 1.25, rot=rot)


def _tri(x, y=950, rot=0):
    return A(C.echpochmak(("shock", "joy", "worried")), x, y, 1.15, rot=rot)


def _book(x, y, txt="CKA", rot=0, s=1):
    y = min(y, 930 - 100*s)
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M-130,-90 Q-55,-115 0,-70 Q55,-115 130,-90 L130,70 Q55,45 0,90 Q-55,45 -130,70Z" {st(MILK, 7)}/>'
            + line("M0,-70 L0,90", 6, RED) + label(65, 5, txt, 34, GREEN_D, stroke=MILK) + '</g>')


def _tile(x, y, txt="pod", rot=0, col=GREEN):
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x-75}" y="{y-55}" width="150" height="110" rx="14" {st(col, 7)}/>'
            + label(x, y+14, txt, 32) + '</g>')


def _rope(d, col=GOLD):
    return line(d, 16, INK) + line(d, 9, col)


def _bench(x=400, y=820, w=800):
    return (line(f'M{x+40},{y} L{x+25},950 M{x+w-40},{y} L{x+w-25},950', 24, WOOD)
            + f'<rect x="{x}" y="{y-28}" width="{w}" height="45" rx="12" {st(WOOD, 7)}/>')


def _impact(x, y):
    return burst(x, y, 75) + speed(x-65, y-20, 200, 125, 3)


def _say(txt="Тот!", tr="Лови!", x=480, tail=(410, 480)):
    return bubble(x, 200, txt, tail, 54, tr=tr)


def g_sep_first_bell(v):
    o = _bench(490, 825, 660) + _abi(340, pose="pin") + _pod(790, 800, rot=15) + _dragon(1290, rot=-12)
    o += _book(780, 670, s=1.5) + _rope('M470,570 Q680,320 1000,420 L1190,650')
    o += _tile(1000, 425, 'CKA', 18) + C.piala(1180, 540, 2) + drops(1230, 480, 6, 1.5) + _impact(1100, 670)
    return o + _say('Әйдә!', 'Вперёд!')


def g_sep_context(v):
    o = _abi(320) + _pod(830, rot=-18) + _dragon(1290, rot=16)
    o += _rope('M470,720 Q740,610 1110,750') + tiubeteika(740, 450, 230, RED, tilt=18)
    o += _tile(650, 770, 'dev', -20) + _tile(1080, 780, 'prod', 20, RED) + C.chakchak(1290, 940, 2)
    return o + _book(260, 790) + _impact(1120, 665) + _say('Ай-яй!', 'Ай-ай!')


def g_sep_yaml(v):
    o = _bench(350, 840, 950) + _abi(320, pose='pin') + _pod(820, 810, rot=22) + _tri(1270, rot=-14)
    for i in range(5):
        o += _tile(580+i*130, 780-i*80, ':' if i%2 else '-', 12+i*4, MILK)
    o += C.rolling_pin(420, 680, 670, 610, 2) + _impact(1080, 560) + C.piala(1230, 430, 2)
    return o + _book(470, 920, 'yaml', -10) + _say('Тагын!', 'Ещё раз!')


def g_sep_replicas(v):
    o = _abi(300, pose='offer') + _pod(730, 920, rot=-18) + _pod(1030, 760, rot=20) + _tri(1340, rot=12)
    o += C.balesh(700, 900, 3) + _book(430, 700, 'x3', -10) + _rope('M480,740 Q750,500 1090,550')
    return o + _tile(970, 370, 'x3', 20) + _impact(1180, 740) + speed(750, 450, 160) + _say('Тот!', 'Лови!')


def g_sep_scheduler(v):
    o = _bench(420, 880, 380) + _bench(900, 880, 380) + _abi(320) + _pod(750, 790, rot=30) + _dragon(1230, 870, rot=-15)
    o += _tile(610, 890, 'cpu') + _tile(1080, 890, 'gpu') + C.chakchak(1080, 610, 2.3)
    return o + _rope('M470,740 L680,650 L1120,650') + _impact(1040, 700) + _book(360, 920) + _say('Кайда?', 'Куда?')


def g_sep_taint(v):
    o = _abi(340, pose='pin') + _pod(820, 880, rot=-28) + _tri(1290, rot=18)
    o += _bench(570, 880, 590) + _tile(840, 850, 'NoSchedule', -8, RED)
    o += C.katyk(630, 650, 3) + drops(850, 570, 7, 2, MILK) + _impact(1100, 760) + _book(310, 830)
    return o + _say('Юк!', 'Нет!')


def g_sep_affinity(v):
    o = _abi(320) + _pod(780, rot=15) + _dragon(1190, rot=-20)
    o += C.chakchak(970, 850, 3) + _rope('M470,730 Q660,900 830,750 Q980,550 1210,780')
    o += _tile(980, 430, 'app=a', 12) + _book(320, 820, 'a=a') + _impact(1010, 700) + drops(1020, 590, 5, 1.5, GOLD)
    return o + _say('Тарт!', 'Тяни!')


def g_sep_drain(v):
    o = _bench(440, 850, 740) + _abi(320) + _pod(760, 800, rot=35) + _dragon(1270, rot=-20)
    o += _rope('M470,700 L660,760 L1090,890') + _tile(800, 890, 'drain', 8)
    o += C.piala(1120, 490, 2.5) + C.chakchak(1190, 890, 2.5) + drops(1200, 550, 5, 1.6) + _impact(1120, 730)
    return o + _book(300, 820) + _say('Кит!', 'Уходи!')


def g_sep_cordon(v):
    o = _abi(340) + _pod(860, 880, rot=-22) + _tri(1290, rot=20)
    o += line('M590,940 L590,500 M1110,940 L1110,500', 24, WOOD) + _rope('M590,650 Q840,720 1110,650', RED)
    o += _tile(820, 660, 'cordon', -8) + C.balesh(1110, 490, 2.2) + _impact(1100, 770) + _book(320, 820)
    return o + _say('Сак бул!', 'Осторожно!')


def g_sep_service(v):
    o = _abi(300, pose='pour') + A(C.samovar('shock', pour=True), 790, 930, 1.5) + _pod(1280, rot=18)
    for x,y in ((530,850),(1080,850),(1160,650)):
        o += _rope(f'M850,650 Q{x},560 {x},{y-30}', '#c48a52') + C.piala(x,y,2)
    return o + _tile(800, 420, 'svc') + _book(300, 840) + drops(1140, 550, 7, 2) + _impact(1100,750) + _say('Эссе!', 'Горячо!')


def g_sep_dns(v):
    o = _abi(340) + _pod(800, rot=16) + A(C.shurale('grin','tickle'),1280,950,1.3)
    o += _rope('M470,710 C1100,250 450,1100 1160,730') + _tile(740,380,'DNS',-15) + _tile(990,820,'NXDOMAIN',12,RED)
    return o + C.piala(1200,490,2) + _book(330,820) + _impact(1060,690) + _say('Кайда?', 'Где?')


def g_sep_ingress(v):
    o = line('M620,950 L620,360 L1080,360 L1080,950', 38, WOOD) + tulip(850,355,2.8,RED,GOLD)
    o += _abi(340) + _pod(840,900,rot=25) + _dragon(1270,rot=-18)
    o += C.balesh(840,820,4) + _tile(850,470,'443') + _impact(1100,700) + C.piala(1180,490,2)
    return o + _book(310,820) + _say('Ач!', 'Открой!')


def g_sep_policy(v):
    o = _abi(320,pose='pin') + _pod(820,rot=20) + _dragon(1270,rot=-12)
    o += _rope('M460,650 L1150,650',RED) + _tile(780,650,'deny',0,RED) + _tile(1100,420,'80',20)
    o += C.chakchak(1130,900,3) + _impact(1100,700) + _book(320,820,'net') + speed(1000,500,180)
    return o + _say('Яп!', 'Закрой!')


def g_sep_secret(v):
    o = _abi(340) + A(C.su_anasy('shock'),820,950,1.3) + _dragon(1290,rot=16)
    o += C.sandyk(800,930,440,230) + C.key_comb(740,580,1.7) + _rope('M460,720 Q760,350 1120,710')
    o += _tile(1110,450,'secret',20) + _book(300,820) + _impact(1100,700) + drops(1170,580,5,1.5)
    return o + _say('Минеке!', 'Моё!')


def g_sep_configmap(v):
    from gags_jul import _jet
    o = rack(470,950,260,620,seed=915) + _bench(760,840,500)
    o += A(C.samovar('shock',boiling=True),900,840,1.75,rot=-15)
    o += _abi(470,640,pose='pour',rot=14) + _book(660,420,'ConfigMap',-25,1.1)
    o += _rope('M650,440 Q760,400 830,550',MILK)
    o += _pod(1300,660,rot=55) + _tri(1240,950,rot=-25)
    o += _jet(1000,600,1240,430,MILK) + C.katyk(620,830,1.8)
    o += _tile(940,280,'v2',25) + C.piala(1430,780,2)
    o += drops(1150,370,12,2,MILK) + _impact(1190,650) + speed(1240,770,120)
    return o + bubble(380,170,'Тагын!',(480,350),48,tr='Ещё!')


def g_sep_pvc(v):
    o = _abi(320) + _pod(820,870,rot=-18) + _dragon(1270,rot=20)
    o += C.sandyk(830,950,470,230) + _rope('M470,700 L680,850 L1120,720') + _tile(830,880,'PVC')
    o += _book(300,820) + C.chakchak(1190,550,2.4) + _impact(1110,750) + speed(610,850,180)
    return o + _say('Тарт!', 'Тяни!')


def g_sep_snapshot(v):
    o = _abi(330,pose='pin') + _pod(810,850,rot=20) + _dragon(1300,rot=-14)
    o += C.sandyk(780,950,420,200) + C.sandyk(1090,700,300,160) + _rope('M460,650 Q760,330 1090,550')
    o += _tile(1010,400,'snap',15) + _book(300,820) + _impact(1120,760) + C.piala(1270,480,2)
    return o + _say('Тот!', 'Лови!')


def g_sep_quorum(v):
    o = _abi(300) + _tri(700,880,-15) + _tri(1050,720,20) + _dragon(1340,rot=-12)
    o += C.sandyk(830,950,420,180) + _rope('M460,720 L670,800 L1040,630') + _tile(850,400,'2/3')
    return o + _book(300,830,'etcd') + _impact(1170,690) + C.piala(1200,450,2) + _say('Бергә!', 'Вместе!')


def g_sep_rbac(v):
    o = _abi(340,pose='pin') + _pod(830,900,rot=-20) + _dragon(1280,rot=18)
    o += _tile(670,620,'403',-12,RED) + _tile(1010,430,'admin',22) + C.sandyk(1070,950,360,180)
    o += C.key_comb(520,720,1.7) + _rope('M460,730 L740,780 L1130,730') + _book(300,850) + _impact(1100,710)
    return o + _say('Юк!', 'Нет!')


def g_sep_probe(v):
    o = _abi(330,pose='offer') + _pod(830,rot=20) + A(C.samovar('shock',pour=True),1290,950,1.25)
    o += C.rolling_pin(470,700,710,710,1.8) + C.balesh(720,740,2) + _tile(840,420,'live?')
    o += _rope('M1160,750 Q1100,630 1010,800','#c48a52') + C.piala(1030,850,2) + drops(1080,650,6,1.5)
    return o + _book(300,840) + _impact(1030,760) + _say('Ашыйк!', 'Поедим!')


def g_sep_limits(v):
    o = _abi(320,pose='offer') + A(C.kuzak(('stuffed','shock','stuffed'),'up',stuffed=True),830,950,1.4) + _tri(1290,rot=20)
    o += C.balesh(620,760,2.5) + C.chakchak(1070,900,2.5) + _tile(820,420,'OOM',-8,RED)
    return o + _book(300,850) + _impact(1100,700) + speed(1080,500,170) + C.piala(1150,450,2) + _say('Тагын!', 'Ещё!')


def g_sep_hpa(v):
    o = _abi(280,pose='pour') + _pod(690,950,rot=-10) + _pod(1000,770,rot=18) + _tri(1350,rot=15)
    o += _rope('M450,700 Q800,430 1170,680') + _tile(820,370,'HPA') + C.piala(1170,690,2)
    return o + _book(300,850,'x4') + _impact(1170,740) + drops(1160,550,6,2) + speed(800,570,150) + _say('Тагын!', 'Ещё!')


def g_sep_rollout(v):
    o = _bench(450,900,800) + _abi(320) + _pod(760,840,rot=25) + _dragon(1280,rot=-18)
    o += C.rolling_pin(500,850,1090,750,3) + _tile(720,480,'v1',-20) + _tile(1050,430,'v2',20)
    return o + _book(300,820) + C.piala(1180,570,2) + _impact(1110,750) + speed(590,650,180) + _say('Әйдә!', 'Вперёд!')


def g_sep_rollback(v):
    o = _abi(1280,rot=-10) + _pod(800,rot=-25) + _tri(330,rot=18)
    o += C.rolling_pin(450,830,1080,870,3) + _rope('M1140,700 Q800,590 470,750')
    o += _tile(1010,440,'v2',20,RED) + _tile(570,500,'v1',-20) + C.chakchak(450,900,2.5)
    return o + _book(1290,850) + _impact(510,740) + speed(1040,780,0) + _say('Кайт!', 'Вернись!',1100,(1210,490))


def g_sep_logs(v):
    o = rack(610,950,340,620,seed=925) + _abi(330) + _pod(810,860,rot=20) + _dragon(1290,rot=-15)
    o += f'<path d="M760,550 Q480,570 530,750 Q650,950 1110,730 L1140,800 Q650,1020 470,800 Q370,500 760,480Z" {st(MILK,6)}/>'
    o += _tile(1030,780,'logs',15) + _book(300,840) + _impact(1110,670) + C.piala(1210,490,2)
    return o + _say('Тарт!', 'Тяни!')


def g_sep_cron(v):
    o = _abi(330,pose='pin') + A(C.atach('shout'),800,790,1.4) + _pod(1290,rot=22)
    o += _bench(570,850,510) + _tile(800,860,'*/5') + _book(330,820,'cron')
    o += _rope('M470,590 Q790,380 1110,680') + C.piala(1120,580,2) + _impact(1100,750) + drops(1140,470,5,1.6)
    return o + _say('Тор!', 'Вставай!')


def g_sep_debug(v):
    o = rack(620,950,350,650,seed=927,shake=8) + _abi(320,pose='venik') + A(C.shurale('joy','tickle'),820,900,1.3,rot=15) + _pod(1290,rot=-15)
    o += _book(310,850,'exec') + _rope('M450,650 Q700,370 1140,700') + _tile(1080,430,'500',20,RED)
    return o + _impact(1110,730) + C.piala(1190,530,2) + _say('Кит!', 'Уходи!')


def g_sep_mock_exam(v):
    o = _bench(440,850,750) + _abi(330,pose='pin') + _pod(800,820,rot=20) + _dragon(1290,rot=-18)
    o += _book(770,700,'CKA',-12,1.6) + _tile(1050,390,'00:01',18,RED)
    o += C.chakchak(1100,790,2.4) + _rope('M470,600 L700,650 L1120,670') + _impact(1120,720) + C.piala(1240,500,2)
    return o + _say('Ярдәм!', 'Помогите!')


def g_sep_pass(v):
    o = _abi(790,790,pose='pin') + _pod(360,rot=-14) + _dragon(1260,rot=14)
    o += _bench(500,830,600) + _book(810,650,'CKA',0,1.5) + _rope('M470,750 Q800,980 1140,750')
    o += C.chakchak(810,950,3) + _impact(1090,700) + C.piala(1140,460,2) + drops(1170,380,5,1.3)
    return o + _say('Булды!', 'Готово!',500,(720,350))


def g_sep_goodbye(v):
    o = _abi(350,pose='push') + _pod(800,820,rot=20) + _dragon(1280,rot=-14)
    o += _book(800,800,'CKA',-10,2) + flying_sheet(1060,350,1.15,-18,'СЕНТЯБРЬ','30')
    o += _rope('M470,710 Q800,950 1060,440') + _impact(1120,750) + C.chakchak(1220,920,2.5) + speed(840,350,180)
    return o + _say('Сау бул, сентябрь!', 'Прощай, сентябрь!',500,(400,480))


GAGS_MONTH = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith("g_")}
