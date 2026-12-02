"""July: heat, pressure and cooling failures on a 1600 × 1000 stage."""
import characters as C
from kit import INK, GOLD, GOLD_L, RED, MILK, SILVER, WOOD, GREEN, st, line, steam, tulip
from gags import A, bubble, burst, speed, label, drops, flying_sheet, rack
from gags_may import wrap


def _pod(x, y=950, s=1.2, rot=0, arms='up'):
    return A(C.kuzak(('shock', 'shout', 'worried'), arms), x, y, s, rot=rot)


def _abi(x, y=950, s=1.2, rot=0, pose='push'):
    return A(C.abi('shock', pose), x, y, s, rot=rot)


def _sam(x, y=950, s=1.4, rot=0):
    return A(C.samovar('shout', boiling=True), x, y, s, rot=rot)


def _su(x, y=950, s=1.3, rot=0):
    return A(C.su_anasy('shock', False), x, y, s, rot=rot)


def _dragon(x, y=950, s=1.2, rot=0):
    return A(C.zilant('shock', chest=False), x, y, s, rot=rot)


def _tri(x, y=950, s=1.2, rot=0):
    return A(C.echpochmak(('shock', 'shout', 'worried')), x, y, s, rot=rot)


def _jet(x, y, tx, ty, col='#6dcafa'):
    path = f'M{x},{y} Q{(x+tx)/2},{min(y,ty)-160} {tx},{ty}'
    return line(path, 26, INK) + line(path, 16, col) + drops(tx, ty-30, 6, 1.5, col)


def _lid(x, y, rot=0, tag='prod'):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><ellipse rx="150" ry="35" {st(SILVER, 7)}/>'
            + line('M-30,-30 Q0,-80 30,-30', 10) + label(0, 12, tag, 30) + '</g>')


def _hose(path, col='#448ccc'):
    return line(path, 24, INK) + line(path, 14, col)


def _ice(x, y, s=1, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-70" y="-65" width="140" height="130" rx="20" {st("#bceeff", 7)}/>'
            + line('M-45,-35 L-15,-50 M10,40 L45,5', 8, MILK) + '</g>')


def _say(text='Тот!', tr='Лови!', x=420, tail=(360,510)):
    return bubble(x, 170, text, tail, 58, tr=tr)


def _splash(x=850, y=935):
    return (f'<ellipse cx="{x}" cy="{y}" rx="340" ry="36" fill="#6dcafa" stroke="{INK}" stroke-width="5"/>'
            + drops(x-130, y-80, 5, 2) + drops(x+160, y-50, 4, 1.6))


def g_jul_pressure(v):
    return (_pod(750, 590, 1.25) + C.kazan(750, 950, 3.1)
            + _abi(300, 950, 1.25, -14) + _sam(1260, 930, 1.35, 15)
            + _lid(1020, 380, 28) + _jet(850, 570, 1230, 700)
            + burst(1090, 580, 65) + speed(990, 420, 145, 160)
            + label(730, 840, 'CPU 100%', 36, MILK) + _say('Эссе!', 'Горячо!'))


def g_jul_relief(v):
    return (_sam(800, 950, 1.65) + _abi(330, 950, 1.2, -10, 'pin') + _pod(1280, 900, 1.15, 20)
            + _hose('M440,680 L780,370') + _lid(1050, 330, 35, '503')
            + _jet(800, 380, 1210, 600, '#eee8dc') + C.piala(1240, 930, 3)
            + burst(810, 380, 65) + speed(1080, 430, 150) + _say('Сак бул!', 'Осторожно!'))


def g_jul_lake_sink(v):
    return (_splash() + _pod(400, 940, 1.25, -20, 'hold') + _sam(850, 880, 1.5, 25)
            + _su(1300, 940) + _hose('M450,740 Q750,980 1080,780 L1190,690')
            + _ice(690, 390, 1.1, 20) + _jet(1030, 720, 1240, 700)
            + C.piala(550, 925, 2.5) + burst(1080, 780, 60) + label(840, 900, 'LB', 38)
            + _say('Тарт!', 'Тяни!'))


def g_jul_hpa(v):
    return (_abi(300, 940, 1.25, -12, 'pour') + _sam(720, 940, 1.4, -14)
            + _sam(1110, 940, 1.2, 22) + _pod(1350, 600, 1.0, 25)
            + C.katyk(490, 730, 3) + _jet(490, 610, 710, 610, MILK)
            + _jet(820, 650, 1100, 680) + _lid(1090, 300, 20, 'HPA')
            + burst(1000, 790, 70) + speed(1280, 480, 130) + _say('Тагын!', 'Ещё!'))


def g_jul_ice_quota(v):
    return (_dragon(330, 950, 1.3, -10) + _pod(820, 920, 1.3, 15, 'hold') + _abi(1300, 950, 1.25, 15)
            + _ice(650, 680, 1.5, -20) + _ice(940, 780, 1.25, 30) + _ice(1100, 900, .8, 10)
            + _hose('M440,730 L1160,730', GOLD) + _splash(840)
            + burst(780, 720, 70, label='OOM') + speed(1030, 820, 190)
            + _say('Минеке!', 'Моё!'))


def g_jul_probe(v):
    return (_pod(800, 590, 1.35) + C.kazan(800, 950, 3.0, False)
            + _abi(300, 950, 1.25, -10, 'offer') + _tri(1300, 950, 1.3, 18)
            + C.rolling_pin(410, 670, 800, 620, 1.4) + _jet(820, 600, 1260, 720)
            + C.piala(1190, 920, 3) + _lid(1080, 380, -20, 'ready') + burst(800, 620, 70)
            + _say('Ашыйк!', 'Поедим!'))


def g_jul_steam_queue(v):
    return (_sam(340, 940, 1.5, -12) + _pod(850, 930, 1.25, 12, 'hold') + _abi(1320, 950, 1.2, 15)
            + _hose('M530,760 Q700,480 990,620 Q1120,640 1150,780')
            + _lid(850, 440, -10, '429') + _jet(980, 620, 1210, 700, MILK)
            + C.piala(1050, 930, 2.5) + burst(990, 620, 80) + speed(700, 590, 190)
            + _say('Яп!', 'Закрой!'))


def g_jul_fan(v):
    fan = ''.join(f'<ellipse cx="0" cy="-100" rx="48" ry="115" {st(GREEN, 6)} transform="rotate({a})"/>' for a in (0,120,240))
    return (rack(660,950,270,590,seed=708) + _pod(350,950,1.2,-15,'hold') + _abi(1250,950,1.2,20)
            + _dragon(1020,650,1.0,30) + f'<g transform="translate(790,600)">{fan}<circle r="40" {st(GOLD,6)}/></g>'
            + C.venik_bundle(420,680,1.3) + _lid(1100,320,30,'CPU')
            + speed(1070,480,180,180) + burst(950,550,65) + _say('Кит!', 'Уходи!'))


def g_jul_boat(v):
    return (_sam(700,770,1.3,12) + _pod(410,800,1.15,-18,'hold') + _su(1320,950)
            + wrap(720,950,850,260,'',709) + C.rolling_pin(430,650,1100,870,1.7)
            + _jet(900,640,1240,720) + _ice(1050,410,.8,30)
            + speed(350,900,180,170) + burst(1130,840,60) + label(750,900,'Node',38)
            + _say('Әйдә!', 'Вперёд!'))


def g_jul_hot_potato(v):
    return (_abi(320,950,1.25,-15,'offer') + _pod(800,950,1.3,10,'hold') + _dragon(1280,950,1.25,15)
            + C.kazan(600,650,2,False) + _jet(610,410,1100,650,'#dd9e4c')
            + C.piala(1070,890,3) + _lid(1050,350,25,'pod') + burst(1070,680,70)
            + speed(650,510,180,170) + _say('Тот!', 'Лови!'))


def g_jul_thermal_wrap(v):
    return (wrap(790,950,520,570,_sam(790,900,1.4),711)
            + _abi(310,950,1.25,-15,'push') + _pod(1310,920,1.25,20,'hold')
            + _hose('M420,770 Q780,940 1180,720', '#e4b665')
            + _lid(1010,350,30,'OOM') + _jet(800,410,1170,600,MILK)
            + burst(1020,620,80) + C.katyk(530,950,2.2) + _say('Ач!', 'Открой!'))


def g_jul_throttle(v):
    return (_sam(470,940,1.5,-8) + _pod(960,940,1.3,-15,'hold') + _abi(1320,880,1.15,20)
            + _hose('M665,760 L970,730 L1090,800') + C.rolling_pin(900,540,950,880,1.5)
            + _jet(970,730,1260,550) + _lid(750,340,-20,'limit')
            + burst(970,730,65) + C.piala(1080,940,3) + _say('Яп!', 'Закрой!'))


def g_jul_siphon(v):
    return (_su(310,950) + _pod(800,940,1.3,-10,'hold') + _sam(1270,940,1.45,18)
            + _hose('M440,790 Q610,300 840,480 Q1040,620 1100,780')
            + _jet(840,480,1190,600) + _splash(800) + _ice(640,380,.85,-25)
            + burst(840,480,70,label='RST') + speed(1050,650,180) + _say('Юк!', 'Нет!'))


def g_jul_pdb(v):
    return (_tri(310,950,1.25,-15) + _pod(800,650,1.3,0,'hold') + _tri(1300,950,1.25,15)
            + C.kazan(800,950,3,False) + C.rolling_pin(410,690,1190,690,1.7)
            + _lid(800,360,10,'PDB 1') + _jet(790,560,1150,820)
            + burst(1090,690,65) + C.piala(1130,950,2) + _say('Тот!', 'Держи!'))


def g_jul_dry_run(v):
    return (_abi(330,950,1.25,-10,'pour') + _sam(810,950,1.6) + _dragon(1280,950,1.3,20)
            + C.katyk(510,660,3) + _jet(510,460,800,450,MILK)
            + _jet(1010,740,1210,780,MILK) + _lid(1030,320,25,'dry-run')
            + C.piala(1130,940,3) + burst(1060,740,60) + _say('Ай-яй!', 'Ай-ай!'))


def g_jul_cooling_rack(v):
    return (rack(650,950,300,620,seed=716) + _abi(300,950,1.2,-12,'venik')
            + _pod(1260,950,1.3,18,'hold') + _sam(1050,640,1.0,25)
            + _ice(800,550,1.8,-10) + _splash(800) + _jet(800,650,1180,750)
            + burst(960,720,75,label='502') + speed(1090,480,170) + _say('Салкын!', 'Холодно!'))


def g_jul_leader_lid(v):
    return (_sam(320,950,1.3,-15) + _sam(800,950,1.5) + _tri(1300,950,1.25,15)
            + _lid(540,510,-20,'1') + _lid(1040,450,25,'2')
            + _jet(370,560,760,440,MILK) + _jet(820,460,1200,690,MILK)
            + burst(1010,500,80) + C.piala(1080,940,2.5) + _say('Кайда?', 'Где?'))


def g_jul_comb_valve(v):
    return (_su(320,950) + _sam(830,950,1.6) + _pod(1300,900,1.2,25,'hold')
            + C.key_comb(630,730,2.2,-65) + _hose('M450,800 L650,730 L1020,720')
            + _jet(1020,720,1250,600) + burst(640,730,60) + _lid(1040,330,20,'TLS')
            + speed(1270,730,130) + _say('Ач!', 'Открой!'))


def g_jul_tea_mesh(v):
    return (_sam(300,950,1.3,-10) + _pod(810,930,1.3,10,'hold') + _abi(1310,950,1.2,12)
            + _hose('M470,760 Q1000,400 1150,850 Q850,990 520,800 Q700,590 1080,780')
            + _jet(1080,780,1240,700) + C.piala(650,930,2.8) + C.piala(1040,940,2.8)
            + burst(850,740,75,label='loop') + _lid(980,360,15,'TTL 0') + _say('Тагын!', 'Опять!'))


def g_jul_shadow(v):
    # One hard quota: the shade cannot grow with its competing tenants.
    o = '<path d="M620,340 L1130,340 L1380,950 L360,950Z" fill="#364953" opacity=".16"/>'
    o += line('M900,940 L850,300',22,WOOD)
    o += '<g transform="translate(850,320) scale(2.15)">' + _lid(0,0,-8,'') + '</g>'
    o += _dragon(650,930,1.5,22) + _abi(1160,950,1.4,-20,'pin')
    o += _pod(860,690,1.2,-12,'hug') + C.rolling_pin(740,690,1090,590,1.7)
    o += label(650,310,'quota 1',32)
    o += _ice(1040,300,1,25)+_ice(1260,480,.9,35)+_ice(1330,790,.8,50)
    o += line('M840,610 l-35,45 50,40 -30,45',9) + burst(860,650,70)
    return o + _splash(1210) + speed(1230,570,255,150) + _say('Минеке!','Моё!',470,(620,560))


def g_jul_eviction(v):
    return (_pod(800,590,1.2,30) + C.kazan(750,950,3.2) + _abi(300,950,1.2,-15,'offer')
            + _dragon(1320,950,1.3,15) + C.katyk(530,710,2.4) + _jet(780,570,1150,810,MILK)
            + _lid(1150,380,30,'Evicted') + burst(800,620,75) + speed(640,570,120,150)
            + _say('Ярдәм!', 'Помогите!'))


def g_jul_waterhammer(v):
    return (_su(320,950) + _pod(820,930,1.3,-12,'hold') + _sam(1280,900,1.4,20)
            + _hose('M430,800 L720,850 L720,620 L1100,620 L1100,780')
            + C.rolling_pin(810,590,750,850,1.5) + _jet(1100,620,1260,520)
            + burst(1100,620,80,label='RST') + C.piala(1030,950,2.5) + _say('Сак бул!', 'Осторожно!'))


def g_jul_backup(v):
    # A frozen etcd snapshot is already melting on the way to its chest.
    snapshot = (_ice(750, 620, 1.65, -12)
                + label(750, 600, 'etcd', 34, MILK)
                + line('M675,620 l48,30 30,-45 42,35', 8, MILK))
    return (_splash(900) + _pod(770,700,1.25,-15,'hold')
            + _abi(310,950,1.25,-15,'push') + _tri(1300,950,1.3,22)
            + C.sandyk(800,950,470,230) + snapshot
            + C.rolling_pin(420,730,730,740,1.3)
            + _ice(1080,650,1.0,32) + _jet(800,760,1190,820)
            + burst(1050,760,65,label='CRC') + speed(1050,610,150,120)
            + _say('Тот!', 'Лови!'))


def g_jul_canary(v):
    return (rack(630,950,300,570,seed=724) + _abi(300,950,1.2,-12,'offer') + _pod(1300,950,1.2,20)
            + A(C.atach('shout'),800,670,1.2,rot=20) + _sam(1070,930,1.1,15)
            + _jet(1080,530,810,530,MILK) + C.piala(530,900,2.5)
            + burst(930,550,65,label='v2') + speed(800,380,90,100) + _say('Тор!', 'Вставай!'))


def g_jul_semaphore(v):
    return (_sam(300,950,1.35,-12) + _pod(800,950,1.3,12,'hold') + _tri(1300,950,1.25,18)
            + C.piala(650,750,4) + _jet(480,740,650,630,'#c48a52')
            + _jet(650,640,1180,750,'#c48a52') + _lid(1040,380,20,'max=1')
            + burst(920,700,75) + _splash(960) + _say('Тукта!', 'Стой!'))


def g_jul_steam_sail(v):
    return (_pod(420,650,1.2,-15,'hold') + _sam(1150,650,1.3,18) + _su(1330,950)
            + C.kazan(720,950,3.2,False) + line('M740,800 L740,320',16,WOOD)
            + f'<path d="M750,330 Q1100,420 1080,590 L750,590Z" {st(MILK,7)}/>' + tulip(870,490,2.5,RED,GOLD)
            + _jet(1310,520,1020,460,MILK) + label(730,850,'egress',36,MILK) + burst(1070,570,60) + speed(320,880,180,170)
            + _say('Әйдә!', 'Вперёд!',300,(260,500)))


def g_jul_grace(v):
    return (_abi(300,950,1.25,-12,'offer') + _sam(800,950,1.5,10) + _pod(1300,920,1.2,20,'hold')
            + _hose('M450,740 Q800,990 1180,730',GOLD) + C.piala(1080,690,2.8)
            + _jet(1000,740,1180,600,'#c48a52') + _lid(950,350,25,'30s')
            + burst(1120,760,65) + speed(1320,820,180,100) + _say('Тагын!', 'Ещё!'))


def g_jul_vent(v):
    return (_sam(800,950,1.6) + _abi(320,950,1.25,-10,'pin') + _dragon(1300,950,1.25,18)
            + C.venik_bundle(540,700,1.7) + _hose('M800,400 L800,300 L1080,300')
            + _jet(1080,300,1240,680,MILK) + _lid(970,470,20,'PID 1')
            + burst(1080,300,65) + C.piala(1100,940,2.5) + _say('Эссе!', 'Горячо!'))


def g_jul_drain(v):
    return (rack(650,950,300,620,seed=729) + _pod(320,950,1.2,-15,'hold') + _abi(1300,950,1.2,20,'push')
            + _sam(1030,640,1.05,25) + _hose('M450,750 L780,850 L1160,740')
            + _splash(800) + _ice(800,790,1.5,-20) + burst(980,800,65,label='drain')
            + speed(1080,480,170) + _say('Тарт!', 'Тяни!'))


def g_jul_quorum(v):
    return (_tri(320,950,1.25,-15) + _tri(1280,950,1.25,15) + _sam(800,950,1.5)
            + _lid(800,470,0,'2/3') + C.rolling_pin(440,700,700,470,1.3)
            + C.rolling_pin(1160,700,900,470,1.3) + _jet(800,400,1120,700,MILK)
            + burst(1000,570,75) + C.piala(1050,940,2.5) + _say('Булды!', 'Готово!'))


def g_jul_goodbye(v):
    return (_sam(750,950,1.5,10) + _pod(330,950,1.2,-15,'wave') + _su(1300,950)
            + flying_sheet(950,430,1.4,20,'ИЮЛЬ','31') + _jet(760,400,1070,480,MILK)
            + _lid(1170,650,35,'v8') + burst(1080,550,65) + C.piala(1080,930,2.6)
            + speed(970,380,150,120) + _say('Сау бул, июль!', 'Прощай, июль!',460))


GAGS_MONTH = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith('g_')}
