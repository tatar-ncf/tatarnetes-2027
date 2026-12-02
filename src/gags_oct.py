"""October: kaz ömäse turns image garbage collection into a feather storm."""
import math
import characters as C
from kit import INK, MILK, GOLD, GOLD_L, GREEN, GREEN_D, RED, WOOD, SILVER, st, line, tulip, tiubeteika
from gags import A, bubble, burst, speed, label, drops, rack, flying_sheet
from gags_sep import _abi, _pod as _ground_pod, _dragon, _tri, _rope, _tile, _bench, _impact


def _pod(x, y=950, pose="up", rot=0):
    # Keep the rider's face above the goose and its loose plumage.
    return _ground_pod(x-45, y-110, pose, rot)


def _goose(x, y, s=1, rot=0, tag='v1'):
    """Indignant cartoon goose; loose feathers, never wounds or exposed flesh."""
    s *= 0.82
    b = (line('M-45,-30 L-55,0 L-20,0 M35,-30 L45,0 L75,0',12,GOLD)
         + f'<ellipse cx="-10" cy="-95" rx="130" ry="85" {st(MILK,7)}/>'
         + f'<path d="M55,-100 Q130,-140 110,-240 Q100,-285 145,-285 Q190,-280 175,-235 L165,-95Z" {st(MILK,7)}/>'
         + f'<path d="M174,-258 L230,-243 L172,-230Z" {st(GOLD,6)}/>'
         + f'<circle cx="151" cy="-263" r="8" fill="{INK}"/>'
         + f'<path d="M-95,-120 Q-15,-200 55,-115 Q-15,-30 -95,-120Z" {st("#e0edf0",5)}/>'
         + line('M-120,-125 L-160,-170 L-145,-100',8,MILK)
         + tiubeteika(142,-285,85,GREEN_D,tilt=12) + label(-15,-85,tag,30,GREEN_D,stroke=MILK))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def _flurry(x=800, y=450, n=24, phase=0):
    b = []
    for k in range(n):
        a = k*2.399 + phase
        r = 90 + (k*47)%280
        px, py = x+math.cos(a)*r*1.65, y+math.sin(a)*r*.65
        b.append(f'<g transform="translate({px:.1f},{py:.1f}) rotate({k*53+phase*20})"><path d="M0,-26 Q28,-12 0,30 Q-20,4 0,-26Z" {st(MILK,3)}/>' + line('M0,-20 L0,38 M0,-2 L12,-10',2,'#72969d') + '</g>')
    return ''.join(b)


def _sack(x,y=950,txt='GC',s=1,rot=0):
    b = (f'<path d="M-90,-240 Q-35,-220 60,-240 L40,-195 Q170,-25 80,0 L-80,0 Q-170,-25 -60,-195Z" {st("#d6b77d",7)}/>'
         + _rope('M-65,-195 L55,-195',RED) + label(0,-85,txt,36) + tulip(0,-42,1.1,RED,GOLD))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{b}</g>'


def _pillow(x,y,s=1,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-150,-65 Q0,-110 150,-65 Q115,0 150,65 Q0,105 -150,65 Q-120,0 -150,-65Z" {st(MILK,7)}/>'
            + tulip(0,20,2,RED,GOLD) + '</g>')


def _bin(x,y=950,txt='GC'):
    return (f'<path d="M{x-120},{y-260} L{x+120},{y-260} L{x+95},{y} L{x-95},{y}Z" {st(SILVER,8)}/>'
            + label(x,y-110,txt,40) + line(f'M{x-145},{y-280} L{x+145},{y-280}',18,GREEN_D))


def _say(txt='Тот!',tr='Лови!',x=420,tail=(350,490)):
    return bubble(x,180,txt,tail,54,tr=tr)


def g_oct_first_pluck(v):
    o = _bench(450,830,720) + _abi(310) + _pod(800,820,rot=18) + _dragon(1290,rot=-18)
    o += _goose(790,730,1.5,-10) + _sack(1100,950) + _rope('M470,720 L650,650 L1110,710') + _impact(1100,690)
    return o + _flurry() + _say('Әйдә!', 'Начнём!')


def g_oct_live_image(v):
    o = _abi(320,pose='pin') + _pod(850,rot=-16) + _dragon(1290,rot=18)
    o += _goose(730,800,1.5,10,'prod') + _sack(1100,950,'v1') + _rope('M470,650 L680,720 L1110,750')
    return o + _tile(940,390,'in-use',-10,RED) + _impact(1100,740) + _flurry(800,440,20,1) + _say('Юк!', 'Нет!')


def g_oct_dangling(v):
    o = _abi(310) + _pod(800,900,rot=20) + _tri(1290,rot=-18)
    o += _goose(790,730,1.45,-15,'none') + _rope('M460,700 Q700,300 1110,650') + _tile(1090,450,'<none>',22)
    return o + _sack(1100,950) + C.piala(1240,500,2) + _impact(1110,750) + _flurry(800,400,22,2) + _say('Кайда?', 'Где?')


def g_oct_owner(v):
    o = _abi(320) + _pod(800,900,rot=25) + _dragon(1290,rot=-15)
    o += _goose(750,750,1.5,12,'owner') + _rope('M470,700 L740,650 L1100,700 L1270,830')
    o += _sack(1060,930,'child',1.1,15) + C.piala(1160,470,2) + _impact(1110,720)
    return o + _flurry(800,420,24,3) + _say('Тарт!', 'Тяни!')


def g_oct_finalizer(v):
    o = _abi(310) + _pod(780,rot=-20) + _dragon(1280,rot=20)
    o += _goose(760,750,1.5,0) + _rope('M470,720 L700,660 L1110,720')
    o += f'<rect x="840" y="710" width="130" height="130" rx="18" {st(GOLD,8)}/>' + line('M860,710 L860,660 Q905,590 950,660 L950,710',12,INK)
    return o + _tile(910,880,'finalizer') + _sack(1120) + _impact(1080,720) + _flurry(800,400,16,4) + _say('Ач!', 'Открой!')


def g_oct_cascade(v):
    o = _abi(300) + _pod(820,850,rot=30) + _tri(1320,rot=20)
    for x,y,r,t in ((580,850,-15,'rs'),(850,670,15,'pod'),(1110,510,30,'job')):
        o += _goose(x,y,.95,r,t)
    o += _rope('M470,720 L580,750 L850,570 L1110,410') + _sack(1100) + _impact(1140,750)
    return o + _flurry(750,400,26,5) + _say('Ай-яй!', 'Ай-ай!')


def g_oct_orphan(v):
    o = _abi(310,pose='pin') + _pod(820,rot=18) + _dragon(1290,rot=-18)
    o += _sack(740,850,'owner',1.5,-15) + _goose(1110,890,1.4,-10,'orphan')
    o += _rope('M470,700 L650,600 M870,600 L1080,730') + _impact(880,600) + C.chakchak(1120,950,2.5)
    return o + _flurry(800,420,24,6) + _say('Кайда?', 'Где?')


def g_oct_disk_pressure(v):
    o = rack(620,950,360,650,seed=1008) + _abi(320) + _pod(820,860,rot=20) + _dragon(1300,rot=-18)
    o += _sack(710,940,'99%',1.3,-12) + _sack(1060,890,'100%',1.2,18) + _goose(780,590,1.2,-15)
    return o + _impact(1110,740) + C.piala(1210,500,2) + _flurry(800,400,30,7) + _say('Ярдәм!', 'Помогите!')


def g_oct_threshold(v):
    o = _abi(300,pose='pin') + _pod(800,rot=-20) + _tri(1310,rot=20)
    o += _bin(780) + _goose(800,700,1.5,18) + _sack(1120,950,'85%')
    o += _rope('M470,630 L730,550 L1130,720') + _tile(780,820,'80%') + _impact(1110,750)
    return o + _flurry(850,420,30,8) + _say('Булды!', 'Хватит!')


def g_oct_ttl(v):
    o = _bench(460,850,720) + _abi(320,pose='pin') + A(C.atach('shout'),810,800,1.35) + _pod(1290,rot=20)
    o += _goose(810,760,1.3,-15,'TTL=0') + _sack(1090) + _rope('M470,630 Q800,300 1100,700')
    return o + _tile(1030,380,'00:00',20) + _impact(1110,740) + _flurry(750,430,22,9) + _say('Тор!', 'Вставай!')


def g_oct_layers(v):
    o = _abi(320) + _pod(800,850,rot=25) + _dragon(1280,rot=-16)
    o += _goose(790,760,1.45,-10) + _pillow(730,840,1.2,-12) + _pillow(970,680,1.1,18) + _pillow(1120,470,.9,28)
    o += _sack(1100) + _impact(1100,730) + _rope('M470,710 L650,760 L1070,620')
    return o + _flurry(780,380,24,10) + _say('Тагын!', 'Ещё!')


def g_oct_shared_layer(v):
    o = _abi(320) + _pod(800,rot=-15) + _dragon(1290,rot=18)
    o += _goose(630,800,1.25,-12,'v1') + _goose(1060,800,1.25,12,'v2')
    o += _pillow(850,780,1.5) + _rope('M470,710 L720,730 L1130,710') + _tile(850,400,'sha256') + _impact(1100,700)
    return o + _flurry(800,450,20,11) + _say('Минеке!', 'Моё!')


def g_oct_cache_miss(v):
    o = _abi(320,pose='venik') + _pod(810,rot=20) + _dragon(1300,rot=-18)
    o += _bin(770,950,'MISS') + _goose(1060,650,1.5,-25,'pull')
    o += _rope('M470,630 Q800,300 1100,560') + _sack(1110) + _impact(1100,750) + C.piala(1210,430,2)
    return o + _flurry(760,420,26,12) + _say('Тагын!', 'Снова!')


def g_oct_pull_backoff(v):
    o = _abi(310) + _pod(820,rot=-25) + _dragon(1290,rot=20)
    o += _goose(780,780,1.6,-15,'pull') + _rope('M470,710 C1100,1000 550,300 1130,730')
    o += _tile(820,410,'BackOff',-12,RED) + _sack(1100) + C.chakchak(1190,920,2.4) + _impact(1100,720)
    return o + _flurry(800,450,22,13) + _say('Тарт!', 'Тяни!')


def g_oct_registry(v):
    o = rack(600,950,380,650,seed=1015) + _abi(310) + _pod(810,850,rot=20) + _tri(1300,rot=-15)
    o += _goose(780,660,1.5,20,'v3') + _sack(1080,950,'push',1.2) + _rope('M470,700 L700,560 L1100,710')
    return o + C.piala(1200,460,2) + _impact(1110,740) + _flurry(800,400,28,14) + _say('Тот!', 'Лови!')


def g_oct_digest(v):
    o = _abi(320,pose='pin') + _pod(820,rot=20) + _dragon(1290,rot=-14)
    o += _goose(770,780,1.45,10,'sha:7a') + _tile(1070,430,'latest',25,RED)
    o += _rope('M470,650 L720,700 L1110,730') + _sack(1110,950,'sha:7a') + _impact(1100,710)
    return o + _flurry(800,430,22,15) + _say('Минеке!', 'Моё!')


def g_oct_dry_run(v):
    o = _bench(510,800,750) + _goose(780,790,2.05,0,'dry-run')
    o += _abi(440,940,pose='pin',rot=15) + _ground_pod(1200,600,'hold',-25)
    o += _tri(1330,940,rot=25) + _pillow(1100,720,1.25,-25)
    o += _rope('M570,660 Q730,400 1000,560') + _sack(1080,950,'0',1.35)
    o += line('M920,510 l55,40 -20,30 65,30',9) + _impact(1080,590)
    o += _flurry(1000,430,42,16) + C.piala(1370,380,2) + speed(1160,600,150)
    return o + _say('Сак бул!','Осторожно!',470,(500,560))


def g_oct_race(v):
    o = _abi(300) + _pod(780,rot=25) + A(C.shurale('grin','tickle'),1290,950,1.3,rot=-15)
    o += _goose(800,750,1.5,15,'v4') + _rope('M470,720 L700,650 L1130,720')
    o += _tile(610,420,'pull',-20) + _tile(1080,420,'rm',20,RED) + _sack(1100) + _impact(1100,710)
    return o + _flurry(800,440,26,17) + _say('Тот!', 'Лови!')


def g_oct_eviction(v):
    o = _bench(420,870,760) + _abi(300) + _pod(790,830,rot=30) + _dragon(1300,rot=-18)
    o += _pillow(800,850,1.7,12) + _goose(800,680,1.35,15,'Evicted') + _sack(1100)
    o += _rope('M470,710 L690,780 L1120,800') + _impact(1120,740) + speed(550,730,180)
    return o + _flurry(800,400,24,18) + _say('Кит!', 'Уходи!')


def g_oct_pdb(v):
    o = _abi(310) + _pod(800,rot=-18) + _dragon(1300,rot=16)
    o += _goose(680,800,1.3,-10,'1/2') + _goose(1080,800,1.3,10,'2/2')
    o += _rope('M470,700 L680,670 L1110,670',RED) + _tile(850,680,'PDB',0,RED) + _impact(1090,720) + _sack(1090)
    return o + _flurry(800,430,22,19) + _say('Юк!', 'Нет!')


def g_oct_cron_cleanup(v):
    o = _abi(320,pose='venik') + A(C.atach('shout'),790,810,1.4) + _pod(1290,rot=20)
    o += _bin(780) + _goose(1040,650,1.4,25,'job') + _tile(760,390,'0 5 * * *')
    o += _rope('M470,630 Q800,380 1130,690') + _impact(1110,750) + C.piala(1220,450,2)
    return o + _flurry(750,420,28,20) + _say('Тор!', 'Вставай!')


def g_oct_retention(v):
    o = _abi(320,pose='pin') + _pod(800,rot=20) + _dragon(1300,rot=-15)
    o += C.sandyk(800,950,430,210) + _goose(790,740,1.5,0,'v1') + _sack(1100,950,'v0')
    o += _rope('M470,630 L710,650 L1120,720') + _tile(840,870,'keep=1') + _impact(1110,710)
    return o + _flurry(800,430,20,21) + _say('Сак бул!', 'Осторожно!')


def g_oct_prune_all(v):
    o = rack(610,950,350,640,seed=1023,shake=8) + _abi(300,pose='venik') + _pod(800,880,rot=25) + _dragon(1300,rot=-20)
    o += _sack(790,940,'--all',1.65,-8) + _goose(1050,670,1.4,30,'prod') + _rope('M470,630 L700,700 L1110,630')
    return o + _impact(1120,750) + C.piala(1230,450,2) + _flurry(800,400,36,22) + _say('Ай-яй!', 'Ай-ай!')


def g_oct_compaction(v):
    o = _abi(310) + _pod(810,840,rot=20) + _tri(1310,rot=-15)
    o += _bench(460,870,740) + _pillow(800,820,1.8) + C.rolling_pin(480,750,1070,700,3)
    o += _goose(1040,580,1.3,25,'etcd') + _tile(810,900,'compact') + _impact(1120,730)
    return o + _flurry(800,400,28,23) + _say('Тарт!', 'Тяни!')


def g_oct_defrag(v):
    o = _abi(300) + _pod(810,870,rot=20) + _dragon(1300,rot=-18)
    o += C.sandyk(800,950,450,230) + _pillow(720,730,1.2,-15) + _pillow(960,640,1.1,25)
    o += _goose(1040,540,1.15,20,'etcd') + _tile(810,870,'defrag') + _rope('M470,710 L700,650 L1110,700') + _impact(1110,750)
    return o + _flurry(780,380,26,24) + _say('Тот!', 'Лови!')


def g_oct_logrotate(v):
    o = _abi(310) + _pod(810,rot=20) + _tri(1300,rot=-15)
    o += _goose(780,760,1.4,15,'log.1') + _sack(1100,950,'log.2')
    o += f'<path d="M700,570 Q400,600 510,850 Q800,1000 1120,700 L1160,740 Q800,1080 450,900 Q320,530 700,510Z" {st(MILK,6)}/>'
    o += _impact(1110,700) + C.piala(1230,450,2)
    return o + _flurry(800,400,22,25) + _say('Тагын!', 'Ещё!')


def g_oct_namespace(v):
    o = _abi(310,pose='pin') + _pod(810,rot=20) + _dragon(1300,rot=-18)
    o += _goose(780,760,1.5,12,'ns') + tiubeteika(780,480,380,RED,tilt=16) + _sack(1090,950,'prod')
    o += _rope('M470,630 L740,580 L1120,710') + _tile(1080,420,'dev',22) + _impact(1110,730)
    return o + _flurry(760,380,28,26) + _say('Минеке!', 'Моё!')


def g_oct_mark_sweep(v):
    o = rack(690,950,300,680,seed=1028)
    o += _goose(810,540,1.8,-12,'mark') + _tile(1050,290,'GC',15)
    o += _abi(460,940,pose='venik',rot=15) + _ground_pod(690,750,'hold',-28)
    o += _sack(1000,950,'sweep',2.15,-10)
    o += _rope('M570,620 L780,430 L1120,660')
    o += _dragon(1320,680,rot=55) + C.chakchak(1320,940,3.3)
    o += C.venik_bundle(530,560,1.4) + _impact(1190,710)
    o += _flurry(940,450,34,27) + speed(1270,790,100,140)
    return o + _say('Әйдә!','Вперёд!',460,(500,560))


def g_oct_restore(v):
    o = _abi(310) + _pod(800,850,rot=25) + _dragon(1300,rot=-16)
    o += C.sandyk(790,950,450,210) + _goose(800,720,1.5,-15,'v1') + _sack(1090,950,'backup',1.2,-20)
    o += _rope('M470,700 L700,620 L1120,730') + _impact(1110,740) + C.piala(1210,450,2)
    return o + _flurry(800,400,30,28) + _say('Тот!', 'Лови!')


def g_oct_clean_feast(v):
    o = _bench(390,850,850) + _abi(300,pose='offer') + _pod(800,820,rot=18) + _dragon(1310,rot=-18)
    o += _goose(820,730,1.3,0,'0B') + C.chakchak(650,820,2.6) + _pillow(1080,650,1.3,25)
    o += C.piala(1170,440,2) + _impact(1110,720) + _sack(1100,950,'GC') + drops(1210,360,5,1.3)
    return o + _flurry(750,390,26,29) + _say('Ашыйк!', 'Поедим!')


def g_oct_goodbye(v):
    o = _abi(310) + _pod(810,820,rot=20) + _dragon(1300,rot=-16)
    o += _goose(800,760,1.6,-12,'GC') + _sack(1110,950,'0B') + flying_sheet(1080,330,1.2,-18,'ОКТЯБРЬ','31')
    o += _rope('M470,710 L740,650 Q990,900 1080,440') + _impact(1110,740) + speed(860,330,180)
    return o + _flurry(760,400,28,30) + _say('Сау бул, октябрь!', 'Прощай, октябрь!',490)


GAGS_MONTH = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith("g_")}
