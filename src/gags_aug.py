"""August: the bälesh monolith resists becoming chak-chak microservices."""
import characters as C
from kit import INK, GOLD, GOLD_L, RED, MILK, SILVER, WOOD, GREEN, st, line, tulip
from gags import A, bubble, burst, speed, label, flying_sheet, rack
from gags_jul import _pod, _abi, _sam, _su, _dragon, _tri, _hose, _jet, _say
from gags_may import wrap


def _pie(x=800, y=950, s=5.5, tag='v1'):
    return C.balesh(x,y,s) + label(x,y-70,tag,38,MILK)


def _saw(x=800,y=680,rot=0):
    # Walk the toothed lower edge from right to left, without self-intersection.
    teeth = ' '.join(f'L{a-14},62 L{a-28},40' for a in range(280,-280,-28))
    return (f'<g transform="translate({x},{y}) rotate({rot})"><path d="M-300,-20 L300,-20 L300,40 L280,40 {teeth} L-300,40Z" {st(SILVER,6)}/>'
            + line('M-300,10 L-355,10 M300,10 L355,10',12,INK)
            + line('M-355,-20 L-355,65 M355,-20 L355,65',24,WOOD) + '</g>')


def _honey(path):
    return _hose(path,'#eca52a')


def _crumbs(x,y,n=9):
    return ''.join(f'<g transform="translate({x+(k*67)%260},{y+(k*43)%140}) rotate({k*31})"><rect x="-15" y="-9" width="30" height="18" rx="8" {st(GOLD_L,3)}/></g>' for k in range(n))


def _tray(x,y,s=2,tag='v2'):
    return C.chakchak(x,y,s) + label(x,y+42,tag,30)


def _board():
    return f'<rect x="430" y="890" width="740" height="58" rx="22" {st(WOOD,7)}/>'


def g_aug_saw(v):
    return (_pod(800,690,1.15,18,'hold') + _abi(290,950,1.25,-12,'push') + _dragon(1310,950,1.25,15)
            + _board() + _pie(800,890,5.5) + _saw(800,650,-8) + _tray(1110,920,1.6)
            + burst(880,700,70) + _crumbs(920,380) + speed(510,650,180,120)
            + _say('Тарт!', 'Тяни!'))


def g_aug_honey_mesh(v):
    return (_pod(330,950,1.3,-18,'hold') + _abi(1280,950,1.25,18,'push') + _tri(800,700,1.2,10)
            + _tray(520,880,2.7,'svc-a') + _tray(1080,880,2.7,'svc-b')
            + _honey('M430,730 Q800,430 1170,730 M520,810 Q800,980 1080,810 M650,760 L950,760')
            + burst(800,740,80,label='lock') + _crumbs(700,400) + speed(1190,820,180,100)
            + _say('Ярдәм!', 'Помогите!'))


def g_aug_shards(v):
    return (_abi(300,950,1.2,-10,'pin') + _pod(800,700,1.2,15,'hold') + _tri(1300,950,1.3,20)
            + _pie(620,940,4,'0') + _pie(1030,900,3.5,'1') + _saw(800,570,65)
            + _honey('M730,850 Q850,650 930,810') + burst(820,780,75) + _crumbs(1020,450)
            + _say('Бүл!', 'Раздели!'))


def g_aug_conveyor(v):
    return (_abi(300,950,1.25,-12,'push') + _pod(840,690,1.2,15,'hold') + _dragon(1300,950,1.25,15)
            + f'<rect x="420" y="800" width="780" height="110" rx="55" {st(SILVER,8)}/>'
            + ''.join(f'<circle cx="{x}" cy="855" r="30" {st(INK,4)}/>' for x in range(480,1160,110))
            + _pie(590,800,3.2) + _tray(1010,800,2.5) + _saw(800,650,70)
            + burst(1130,800,75) + _crumbs(1090,390) + speed(520,740,180,120) + _say('Әйдә!', 'Вперёд!'))


def g_aug_strangler(v):
    return (_dragon(300,950,1.3,-12) + _pod(800,690,1.2,15,'hold') + _abi(1300,950,1.25,15)
            + _pie() + _tray(540,940,2) + _tray(1100,940,2)
            + _honey('M440,740 Q800,540 1160,740 Q1180,1000 610,890 Q490,800 810,760 Q990,760 1120,710')
            + burst(800,720,80,label='route') + _crumbs(950,430) + _say('Тарт!', 'Тяни!'))


def g_aug_canary_slice(v):
    return (_abi(300,950,1.2,-12,'offer') + _pod(1300,950,1.2,15,'hold') + A(C.atach('shout'),800,670,1.25,rot=20)
            + _pie(730,950,5.1,'99%') + _tray(1100,930,2,'1%') + _saw(840,700,15)
            + _honey('M870,840 L1080,770') + burst(970,770,65) + _crumbs(1000,400)
            + _say('Сак бул!', 'Осторожно!'))


def g_aug_rollback(v):
    return (_abi(300,950,1.25,-15,'push') + _pod(800,680,1.2,20,'hold') + _dragon(1300,950,1.3,18)
            + _pie(800,950,5.5,'v1') + _tray(490,780,2) + _tray(1110,750,2)
            + C.rolling_pin(430,650,1170,650,2) + _honey('M490,730 Q800,500 1110,700')
            + burst(800,680,80,label='undo') + _crumbs(900,370) + speed(1100,650,0,100)
            + _say('Тагын!', 'Опять!'))


def g_aug_registry(v):
    return (rack(650,950,300,610,seed=808) + _abi(300,950,1.25,-15,'offer') + _pod(1300,950,1.25,18,'hold')
            + _tri(1050,640,1.05,30) + _pie(810,920,4.4,'v1') + _tray(790,490,2,'v2')
            + _honey('M480,750 L800,650 L1150,730') + burst(960,700,80,label='413')
            + _crumbs(1010,370) + _say('Юк!', 'Нет!'))


def g_aug_timeout(v):
    return (_sam(320,950,1.3,-12) + _pod(800,700,1.2,15,'hold') + _abi(1300,950,1.25,18)
            + _tray(600,920,3,'svc-a') + _tray(1030,920,3,'svc-b')
            + _honey('M480,750 Q600,450 800,770 Q1050,1030 1160,710')
            + _jet(480,700,740,740,'#c48a52') + burst(810,770,75,label='504') + _crumbs(1010,410)
            + _say('Тагын!', 'Ещё!'))


def g_aug_sidecar(v):
    return (_abi(310,950,1.25,-12,'push') + _dragon(800,680,1.1,15) + _pod(1300,950,1.25,20,'hold')
            + wrap(800,950,650,320,_tray(800,900,3.5),810) + _pie(510,860,3,'v1')
            + _honey('M440,730 Q800,550 1160,730') + burst(1050,800,75,label='OOM')
            + _crumbs(930,400) + speed(1120,790,180,100) + _say('Тот!', 'Держи!'))


def g_aug_two_phase(v):
    return (_tri(300,950,1.25,-15) + _pod(800,690,1.2,15,'hold') + _tri(1300,950,1.25,15)
            + _pie(550,940,3.5,'ACK') + _pie(1050,940,3.5,'NACK') + _saw(800,680,-12)
            + _honey('M650,820 L950,820') + burst(800,820,70,label='2PC')
            + _crumbs(920,390) + _say('Юк!', 'Нет!'))


def g_aug_retry(v):
    return (_abi(300,950,1.2,-15,'offer') + _pod(800,950,1.3,15,'hold') + _dragon(1300,950,1.3,18)
            + _tray(530,670,2,'x1') + _tray(880,460,2,'x2') + _tray(1110,780,2.5,'x4')
            + _honey('M530,600 Q800,220 1110,700 Q950,980 600,870')
            + burst(1010,800,75,label='429') + _crumbs(650,400) + speed(1100,570,230,100)
            + _say('Тагын!', 'Опять!'))


def g_aug_schema(v):
    return (_abi(300,950,1.25,-15,'pin') + _pod(820,700,1.2,10,'hold') + _tri(1300,950,1.25,20)
            + _pie(720,950,5.3,'v1') + f'<rect x="1000" y="690" width="180" height="260" rx="20" {st(SILVER,7)}/>'
            + f'<path d="M1020,730 L1150,730 L1085,840Z" {st(INK,5)}/>' + _tray(1090,700,2,'v2')
            + _saw(800,670,10) + burst(1000,750,65,label='400') + _crumbs(930,400) + _say('Юк!', 'Нет!'))


def g_aug_compaction(v):
    return (_dragon(300,950,1.3,-15) + _abi(1300,950,1.25,15,'push') + _pod(800,650,1.15,20,'hold')
            + _tray(800,950,4.5,'etcd') + C.rolling_pin(450,720,1150,720,3.5)
            + _tray(500,840,1.7) + _tray(1130,870,1.7) + burst(850,780,80)
            + _crumbs(1000,380,13) + speed(1080,750,180,140) + _say('Тарт!', 'Тяни!'))


def g_aug_queue(v):
    return (_abi(300,950,1.2,-12,'push') + _pod(800,680,1.2,15,'hold') + _sam(1300,950,1.3,20)
            + _tray(620,950,3,'q') + _tray(650,790,2.7,'q') + _tray(680,650,2.4,'q')
            + _tray(1060,900,2,'worker') + _honey('M690,570 Q1000,500 1160,750')
            + burst(1050,720,80,label='OOM') + _crumbs(970,380) + _say('Тот!', 'Лови!'))


def g_aug_scale(v):
    return (_abi(300,950,1.2,-12,'offer') + _pod(1300,950,1.25,20,'hold') + _dragon(800,650,1.1,25)
            + _board() + _pie(610,890,3.8,'v1') + _tray(1030,890,2.5,'HPA')
            + _saw(800,650,55) + _honey('M690,760 Q850,950 1020,790')
            + burst(860,720,75) + _crumbs(970,390,14) + _say('Тагын!', 'Ещё!'))


def g_aug_secret(v):
    return (_su(310,950) + _pod(810,700,1.2,15,'hold') + _abi(1300,950,1.25,18,'push')
            + _pie(770,950,5.2) + C.key_comb(1000,680,2.2,-30) + _tray(1100,930,2,'TLS')
            + _honey('M460,740 Q710,490 1000,680 L1140,770') + burst(1000,680,70)
            + _crumbs(940,390) + _say('Минеке!', 'Моё!'))


def g_aug_volume(v):
    return (_dragon(300,950,1.3,-15) + _pod(810,560,1.2,15,'hold') + _abi(1300,950,1.25,18)
            + C.sandyk(800,950,500,240) + _pie(800,710,4,'PVC') + _saw(800,550,-12)
            + _tray(1110,900,2) + _honey('M800,820 L1130,760')
            + burst(990,800,75,label='RWO') + _crumbs(1010,360) + _say('Тарт!', 'Тяни!'))


def g_aug_service_split(v):
    # The cut removes one endpoint; every drop now hits the surviving service.
    return (_sam(800,820,1.45) + _pod(310,950,1.3,-18,'hold')
            + _abi(1300,950,1.25,20,'push')
            + _tray(510,920,2.5,'a') + _tray(1120,850,3.0,'b')
            + _honey('M620,620 Q590,690 580,790 M990,630 L1080,700')
            + _saw(550,810,-12) + burst(580,790,65,label='503')
            + _jet(990,640,1120,740,'#c48a52')
            + _tray(1370,490,1.5,'b') + _crumbs(1100,530)
            + speed(1300,550,120,120) + _say('Сак бул!', 'Осторожно!'))


def g_aug_readonly(v):
    return (rack(650,950,300,600,seed=820) + _abi(300,950,1.25,-15,'pin') + _pod(1300,950,1.25,18,'hold')
            + _tri(1040,650,1.1,25) + _pie(800,940,4.5,'RO') + _saw(800,670,-15)
            + burst(950,670,70,label='403') + _crumbs(1020,390) + C.rolling_pin(410,700,590,630,1.5)
            + _say('Юк!', 'Нет!'))


def g_aug_gc(v):
    return (_abi(300,950,1.25,-12,'venik') + _pod(800,930,1.3,15,'hold') + _dragon(1300,950,1.25,18)
            + _tray(600,910,3,'v2') + C.kazan(1060,950,2,False) + C.venik_bundle(520,790,1.7)
            + _crumbs(620,480,20) + _honey('M590,800 Q900,600 1110,800')
            + burst(1070,800,80,label='GC') + speed(740,720,180,150) + _say('Кит!', 'Уходи!'))


def g_aug_deadlock(v):
    return (_pod(330,950,1.3,-20,'hold') + _dragon(1280,950,1.3,20) + _abi(800,700,1.2,10,'pin')
            + _tray(530,920,2.8,'a') + _tray(1070,920,2.8,'b')
            + _honey('M420,730 Q820,480 1160,760 Q800,960 430,770 M570,810 L1050,800')
            + _saw(960,680,65) + burst(800,800,75,label='lock') + _crumbs(940,390)
            + _say('Ярдәм!', 'Помогите!'))


def g_aug_bluegreen(v):
    return (_abi(300,950,1.25,-15,'push') + _pod(800,690,1.2,15,'hold') + _tri(1300,950,1.3,20)
            + f'<ellipse cx="570" cy="930" rx="210" ry="40" {st("#448ccc",6)}/>'
            + f'<ellipse cx="1050" cy="930" rx="210" ry="40" {st(GREEN,6)}/>'
            + _pie(570,900,3.7,'v1') + _tray(1050,900,3,'v2')
            + C.rolling_pin(450,710,1150,710,1.8) + _honey('M650,820 L940,820')
            + burst(800,820,75,label='LB') + _crumbs(1000,380) + _say('Әйдә!', 'Вперёд!'))


def g_aug_network_policy(v):
    fence = ''.join(line(f'M{x},640 L{x},950',12,WOOD) for x in range(640,1000,70))
    return (_pod(310,950,1.2,-15,'hold') + _abi(1300,950,1.25,15,'push') + _dragon(810,650,1.1,25)
            + _tray(520,930,2.8,'a') + _tray(1100,930,2.8,'b') + fence
            + _honey('M460,750 Q780,430 1160,750') + burst(800,580,70,label='deny')
            + _crumbs(970,400) + C.rolling_pin(450,710,640,790,1.3) + _say('Юк!', 'Нет!'))


def g_aug_observability(v):
    return (_abi(300,950,1.2,-15,'pour') + _pod(800,690,1.2,15,'hold') + _sam(1300,950,1.3,20)
            + _pie(720,950,4.8) + _tray(1060,930,2.3,'trace') + C.katyk(510,690,2.7)
            + _jet(510,510,800,700,MILK) + _honey('M800,750 L1150,740')
            + burst(990,740,75,label='500') + _crumbs(970,400) + _say('Кайда?', 'Где?'))


def g_aug_reassemble(v):
    # Pressing services back together squeezes the pod out through the pie lid.
    return (_pod(810,510,1.2,24,'up')
            + _abi(300,950,1.25,-15,'push') + _dragon(1300,950,1.3,18)
            + _tray(800,950,4,'v2') + _pie(800,780,4.6,'v1')
            + C.rolling_pin(450,790,1150,790,2)
            + _honey('M530,780 Q800,980 1100,780')
            + _tray(1120,640,1.6,'v2') + burst(800,570,75,label='OOM')
            + _crumbs(1000,350) + speed(760,400,90,120)
            + _say('Ай-яй!', 'Ай-ай!'))


def g_aug_batch(v):
    return (_abi(300,950,1.25,-12,'offer') + _pod(820,690,1.2,15,'hold') + _tri(1300,950,1.3,20)
            + _board() + _pie(600,890,3.6,'Job') + _saw(800,650,40)
            + _tray(1020,890,2.5,'x32') + _tray(1130,690,1.6,'x64')
            + burst(1090,790,75) + _crumbs(970,380,16) + speed(1130,600,120,110) + _say('Тот!', 'Лови!'))


def g_aug_affinity(v):
    return (rack(650,950,300,610,seed=828) + _pod(300,950,1.25,-15,'hold') + _abi(1300,950,1.25,18,'push')
            + _dragon(1040,640,1.1,25) + _tray(800,920,3.3,'node-a') + _tray(530,760,1.8,'pod')
            + _honey('M440,740 Q800,480 1160,740 M810,800 L1050,650')
            + burst(950,760,75,label='Pending') + _crumbs(1000,380) + _say('Тарт!', 'Тяни!'))


def g_aug_quorum(v):
    return (_tri(300,950,1.25,-12) + _tri(1300,950,1.25,15) + _pod(810,680,1.2,15,'hold')
            + _pie(800,950,5.5,'2/3') + _saw(800,650,0) + _tray(1110,900,1.7)
            + _honey('M450,730 L1150,730') + burst(800,740,80,label='ACK')
            + _crumbs(950,380) + _say('Булды!', 'Готово!'))


def _flag(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' + line('M0,0 L0,430', 11, WOOD)
            + f'<path d="M0,0 C80,-25 160,25 250,0 L250,72 C160,97 80,47 0,72Z" {st(GREEN,4)}/>'
            + f'<path d="M0,72 C80,97 160,47 250,72 L250,86 C160,111 80,61 0,86Z" {st(MILK,3)}/>'
            + f'<path d="M0,86 C80,111 160,61 250,86 L250,158 C160,183 80,133 0,158Z" {st(RED,4)}/></g>')


def g_aug_republic(v):
    from gags import firework
    from kit import tulip_sprig
    o = ''.join(firework(x, y, r, c, k) for k, (x, y, r, c) in enumerate(
        [(760, 300, 95, RED), (1010, 230, 120, GOLD), (1250, 330, 90, GREEN), (1450, 220, 80, RED)]))
    o += line('M1180,720 Q1100,520 1010,250', 8, GOLD) + line('M1200,700 Q1300,520 1250,330', 8, GOLD)
    o += C.dove(560, 330, 1.4) + C.dove(1480, 470, 1.2, True)
    # towel toss: Äbi and Su anasy fling Kuzak skyward with a flag
    o += _abi(250, 950, 1.25, -8, 'push') + _su(680, 950, 1.15, 10)
    o += A(C.kuzak(('joy','joy','wink'),'up'), 470, 560, 1.15, rot=-14) + _flag(520, 160, 12, 0.8)
    o += speed(470, 640, 90, 140)
    # bälesh podium with samovar firing the salute
    o += _pie(1000, 950, 4.6, '30.08') + _sam(1190, 760, 1.05, -8)
    o += A(C.zilant('joy', chest=False), 1400, 950, 1.3, rot=12) + _flag(1330, 470, -18, 0.95)
    o += A(C.echpochmak(('joy','joy','wink')), 820, 640, 0.9, rot=-20)
    o += _tray(840, 930, 1.6, 'чәкчәк') + _crumbs(640, 380, 12) + _crumbs(1060, 400, 10)
    o += tulip_sprig(160, 940, 2.2, -8) + tulip_sprig(1560, 940, 2.2, 8)
    return o + bubble(250, 240, 'Бәйрәм белән!', (260, 540), 50, tr='С праздником!')


def g_aug_goodbye(v):
    return (_abi(300,950,1.25,-12,'push') + _pod(800,710,1.2,15,'wave') + _dragon(1300,950,1.3,20)
            + _pie(770,950,5.4) + _saw(800,680,-10) + _tray(1110,930,2,'v9')
            + flying_sheet(1050,430,1.3,25,'АВГУСТ','31') + _honey('M850,760 L1070,550')
            + burst(1000,650,65) + _crumbs(1000,330) + speed(1050,440,140,100)
            + _say('Сау бул, август!', 'Прощай, август!',480))


GAGS_MONTH = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith('g_')}
