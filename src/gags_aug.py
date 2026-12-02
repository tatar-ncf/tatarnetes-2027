"""August: the bälesh monolith resists becoming chak-chak microservices."""
import characters as C
from kit import INK, GOLD, GOLD_L, RED, MILK, SILVER, WOOD, GREEN, st, line, tulip
from gags import A, bubble, burst, speed, label, flying_sheet, rack
from gags_jul import _pod, _abi, _sam, _su, _dragon, _tri, _hose, _jet, _say
from gags_may import wrap


def _pie(x=800, y=950, s=5.5, tag='v1'):
    return C.balesh(x,y,s) + label(x,y-70,tag,38,MILK)


def _crumbs(x,y,n=9):
    return ''.join(f'<g transform="translate({x+(k*67)%260},{y+(k*43)%140}) rotate({k*31})"><rect x="-15" y="-9" width="30" height="18" rx="8" {st(GOLD_L,3)}/></g>' for k in range(n))


def _tray(x,y,s=2,tag='v2'):
    return C.chakchak(x,y,s) + label(x,y+42,tag,30)


# Small drawing primitives; each day below has its own staging.
from gags import drops
from kit import steam, tiubeteika, face
import math


def _path(d, fill, w=6):
    return f'<path d="{d}" {st(fill,w)}/>'


def _oval(x,y,rx,ry,col):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" {st(col,5)}/>'


def _box(x,y,w,h,col=WOOD):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" {st(col,6)}/>'


def _talk(t,r,x=470,y=245,tail=(620,550)):
    return bubble(x,y,t,tail,48,tr=r)


def _bucket(x,y,s=1,col=SILVER):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            + line('M-65,-110 Q0,-235 65,-110',7)
            + _path('M-80,-120 L80,-120 L60,0 L-60,0Z',col)+'</g>')


def _fruit(x,y,r=24,col=GOLD_L):
    return _oval(x,y,r,r*.82,col)+line(f'M{x},{y-r*.7} l10,-18',4,GREEN)


def _hay(x,y,s=1,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            +_box(-110,-110,220,110,GOLD_L)
            +line('M-65,-110 V0 M65,-110 V0',9,WOOD)
            +line('M-100,-80 H100 M-100,-50 H100 M-100,-20 H100',3,GOLD)+'</g>')


def _roll(x,y,r=125):
    return _oval(x,y,r,r,GOLD_L)+line(f'M{x},{y} c-70,-90 -130,60 -10,65 c130,0 110,-190 -20,-170',7,WOOD)


def _wave(x=800,y=900,s=1):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            +_path('M-350,35 Q-180,0 -100,-170 Q0,-400 180,-260 Q280,-130 100,-110 Q170,-240 50,-190 Q10,-30 330,35Z','#64cafa')+'</g>')


def _slice(x,y,s=1,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            +_path('M-100,0 L0,-145 L135,-15 L110,55 L-100,55Z',GOLD_L)
            +line('M-100,0 L110,12 L135,-15 M110,12 V55',5,WOOD)
            +tulip(0,-15,.8,RED,GOLD)+'</g>')


def _melon(x,y,s=1):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            +_path('M-150,0 A150,150 0 0 0 150,0Z',GREEN)
            +_path('M-130,0 A130,125 0 0 0 130,0Z',RED)
            +''.join(_oval(a,b,5,10,INK) for a,b in [(-75,35),(-30,75),(35,80),(85,35)])+'</g>')


def g_aug_door(v):
    o=_box(675,230,390,720,WOOD)+_box(720,270,300,680,'#453b43')
    o+=_pod(480,940,1.35,-22,'hold')+_dragon(1260,920,1.3,22)
    o+=_pie(820,900,5.7,'413')+_abi(1040,610,1.05,-20,'pin')
    o+=line('M700,480 l-45,45 55,40 -70,70 M1050,420 l45,50 -55,70',9,INK)
    o+=C.rolling_pin(1020,470,890,570,1.5)
    return o+burst(740,590,70)+_crumbs(1040,380,18)+speed(510,800,180)+_talk('Сыймый!','Не влезает!',480)


def g_aug_potatoes(v):
    o=_path('M350,940 Q600,800 890,940Z',WOOD)+_abi(510,940,1.4,18,'push')
    o+=line('M580,590 L740,900',18,WOOD)+_path('M700,850 L790,850 L760,930Z',SILVER)
    o+=_pod(1090,790,1.3,-18,'hold')+_path('M920,710 Q1070,750 1240,710 L1200,780 Q1280,960 1100,950 L980,950 Q900,900 960,780Z','#c9a46a')+label(1080,875,'queue',34)
    o+=line('M1100,770 l-30,50 60,30 -40,60',9,INK)
    o+=A(C.atach('shock'),1380,940,1,rot=25)
    for k in range(13):
        x=660+k*54;y=880-570*math.sin(k/12*math.pi)
        o+=_fruit(x,y,29,WOOD)
    return o+burst(1130,860,65)+speed(780,580,100)+_talk('Бәрәңге!','Картошка!',470)


def g_aug_sticky(v):
    o=_pod(440,930,1.4,-24,'hold')+_dragon(1090,770,1.2,25)+_tri(1350,940,1.1,-20)
    o+=C.chakchak(900,850,5)+_fruit(600,570,38)
    for y in (470,590,700):o+=_hose(f'M600,570 Q800,{y-180} 1050,{y}',GOLD)
    o+=_hose('M980,650 Q1190,450 1350,750',GOLD)+label(870,350,'deploy 1/1',38)
    return o+_crumbs(770,380)+speed(620,760,0)+_talk('Ябышкан!','Слиплось!',470)


def g_aug_hay_tower(v):
    o=''
    for k in range(5):o+=_hay(860-k*28,950-k*120,1.2,-k*3)
    o+=label(850,880,'stack',32)+_pod(710,520,1.05,-15,'hold')+_dragon(1230,940,1.35,-12)+_abi(500,940,1.2,15)
    o+=line('M1190,780 L1040,380 M1040,380 l-50,-60 M1040,380 l0,-80 M1040,380 l50,-60',11,WOOD)
    return o+_hay(1060,380,1,25)+speed(1100,490,70)+burst(680,800,65)+_talk('Тот!','Лови!',450)


def g_aug_dive(v):
    o=_pod(570,950,.85,0,'up')+_pod(570,690,.85,0,'up')+_box(470,400,470,35)
    o+=_pod(570,420,.8,0,'up')+_pod(940,620,1.35,65)+speed(900,350,270)
    o+=_abi(1310,900,1.2,25,'offer')+_wave(970,920,1.1)+_su(680,930,1.1,-15)
    o+=_path('M1110,860 L1450,800 L1510,940 L1170,950Z',RED)+C.piala(1280,430,2)+C.chakchak(1420,630,1.4)
    return o+label(960,910,'data lake',30)+drops(1100,490,9,2)+_talk('Әйдә суга!','Айда в воду!',1160,240,tail=(1050,420))


def g_aug_vines(v):
    o=_pie(890,940,5.5,'v1')+A(C.shurale('shock','tickle'),1030,710,1.3,rot=15)
    for k in range(5):
        y=850-k*125;o+=_hose(f'M650,{y+80} Q1180,{y+30} 1030,{y-65} Q690,{y-170} 670,{y-20}',GREEN)
        o+=C.chakchak(720+k*50,y,1)
    o+=_pod(440,940,1.3,15,'hold')+_bucket(570,670,.9)+_jet(590,620,740,870)
    o+=_tri(1340,940,1.1,25)+line('M870,740 l-35,60 70,35 -50,65',8)
    return o+burst(1090,800,75)+_talk('Үсә!','Растёт!',440)


def g_aug_seeds(v):
    o=line('M700,950 Q850,600 780,270',26,GREEN)
    for k in range(14):
        a=k*math.tau/14;o+=_oval(780+130*math.cos(a),300+130*math.sin(a),50,26,GOLD)
    o+=_oval(780,300,105,105,WOOD)+rack(1050,950,280,470,seed=807)
    o+=_abi(450,940,1.15,-10,'offer')+_pod(790,880,1.1,12,'hold')+_dragon(1330,870,1.1,-15)
    o+=_path('M850,950 Q1000,730 1190,660 Q1370,730 1490,950Z','#b5a48a')
    for k in range(42):o+=_oval(910+(k*73)%500,940-(k*47)%190,12,5,INK)
    return o+label(1190,600,'disk 100%',34)+speed(1000,560,225)+_talk('Тагын!','Ещё!',470)


def g_aug_berries(v):
    o=_bucket(590,940,1.7)+_bucket(1080,940,1.5)+_bucket(1250,520,1.1)
    o+=A(C.kuzak(('stuffed','joy','shock'),'hold',body='#8852a1'),700,890,1.4,rot=-10).replace('#9fd043','#b48ac5').replace('#d8f09a','#e0b7ef')
    o+=A(C.shurale('grin','sneak'),1080,720,1.4,rot=-15)+_tri(1350,920,1.2,30)
    from gags_feb import long_finger
    o+=long_finger(1050,520,550,850)+_path('M450,910 Q420,530 550,420 Q650,500 600,920Z',GREEN)
    for k in range(28):o+=_fruit(520+(k*73)%850,350+(k*43)%560,14,'#8741a4')
    return o+label(580,900,'cache',30)+burst(1230,710,70)+speed(1250,590,270)+_talk('Җиләк!','Ягода!',460)


def g_aug_ship(v):
    o=_wave(950,940,1.2)
    o+='<g transform="rotate(12 850 800)">'+_path('M400,720 H1240 L1140,930 H530Z',WOOD)
    o+=_box(500,420,190,290,SILVER)+_box(730,560,230,160,GREEN)+_box(960,560,220,160,RED)
    o+=_pie(880,690,5.2,'oversize')+_pod(540,570,.95,0,'point')+'</g>'
    o+=_dragon(1370,850,1.2,-25)+_hose('M1120,790 L1350,670',WOOD)+_tri(700,970,1,35)
    return o+drops(1050,800,7,2)+speed(1300,900,160)+_talk('Батабыз!','Тонем!',490)


def g_aug_heat(v):
    from gags import bathtub
    o=rack(700,950,300,660,seed=810)+_sam(1160,910,1.3,18)
    o+=_oval(1160,935,210,32,GOLD)+_pod(510,760,1.2,0,'up')+bathtub(300,950,470)
    o+=_abi(1360,940,1.15,-15,'push')+_tri(990,520,1,20)
    o+=_path('M1320,600 L1120,410 L1400,350Z',MILK)+_path('M940,410 L1100,230 L1200,450Z',MILK)
    o+=_box(610,260,55,260,MILK)+line('M638,490 V310',17,RED)+label(638,230,'40°',42)
    return o+speed(1120,540,170)+_jet(1160,720,950,940,GOLD)+_talk('Эссе!','Жарко!',440)


def g_aug_procession(v):
    o=''
    for k in range(12):
        x=430+k*78;y=950-(k%2)*35
        o+=_pod(x,y,.9,(-35 if k>8 else -5), 'up')
    o+=line('M390,620 L1370,550',22,WOOD)+_pie(850,610,5.8,'replicas 12')
    o+=_tri(1380,920,1.1,50)+burst(1300,860,70)+speed(1250,740,200)
    return o+_crumbs(1000,260,17)+_talk('Акрын!','Медленнее!',500,240)


def g_aug_race(v):
    o=_tri(450,910,1.1,-20)+_tri(1360,930,1.15,20)
    o+=line('M470,660 Q800,160 1110,350 M1350,650 Q1200,260 1020,300',7,WOOD)
    o+=_pod(810,640,1.2,-15,'point')+C.kazan(850,950,2.8,False)+_dragon(1100,800,1.05,25)
    o+=_wave(550,930,.8)+_wave(1320,930,.7)+speed(650,740,180,220)
    return o+drops(1200,450,10,2)+label(850,880,'QPS',40)+_talk('Тизрәк!','Быстрее!',510)


def g_aug_teams(v):
    o=_abi(480,930,1.3,-12,'pin')+_pod(990,910,1.35,15,'shrug')+_tri(1340,940,1.1,-10)
    for k,(x,y) in enumerate([(660,520),(980,450),(1250,570),(720,890)]):
        o+=_slice(x,y,1.2,k*8-10)+line(f'M{x},{y-100} v-180',7,WOOD)+_box(x,y-280,100,65,(GREEN,RED,GOLD,SILVER)[k])+label(x+50,y-238,f'team {k+1}',21)
    o+=_box(1460,700,100,230,MILK)+line('M1470,750 h70 M1470,790 h70 M1470,830 h70',5)
    return o+_crumbs(780,620)+burst(1130,850,60)+_talk('Безгә команда!','Нам команду!',490,240)


def g_aug_apples(v):
    o=line('M770,950 L800,370 M800,550 L620,300 M800,450 L1020,290',40,WOOD)
    for x,y in [(650,320),(860,270),(1030,380)]:o+=_oval(x,y,170,120,GREEN)
    o+=_pod(680,940,1.3,-20,'hug')+_dragon(1080,800,1.1,18)+'<g transform="translate(1000,740) rotate(180)">'+tiubeteika(0,0,230,GREEN)+'</g>'
    o+=_abi(1370,940,1.2,-15,'pour')+C.kazan(1280,950,1.7,False)+_jet(1270,820,1050,950,RED)
    for k in range(15):o+=_fruit(620+(k*71)%650,290+(k*83)%540,25,RED)
    return o+label(1280,895,'buffer',27)+speed(850,570,180)+_talk('Алма!','Яблоко!',470)


def g_aug_picnic(v):
    o=_wave(880,950,.8)+_box(550,850,700,70,WOOD)+_sam(780,850,1.4,-12)
    o+=_pod(1130,880,1.3,25,'up')+_abi(470,940,1.2,-15,'offer')
    o+=_path('M1100,510 Q910,300 760,540 L720,470 Q960,190 1180,450Z',MILK)
    o+=C.dove(1050,280,2)+C.dove(1370,420,1.7)+_tri(1050,600,.9,30)+_tri(1380,720,.9,-25)
    return o+speed(1210,500,130)+C.piala(1350,840,2)+label(750,900,'LB',30)+_talk('Кит!','Уходи!',480)


def g_aug_rolling(v):
    o=_path('M320,480 Q700,530 1500,950 H320Z','#a7b86a')+_abi(490,550,.95,-10,'push')
    for x,y,r in [(680,570,150),(900,730,140),(1140,870,120)]:o+=_roll(x,y,r)+speed(x-80,y-100,220,110)
    o+=_pod(1300,750,1.2,45)+_tri(1430,950,.9,35)+_tri(1000,990,.9,65)
    return o+burst(1200,900,70)+label(760,390,'RollingUpdate',32)+_talk('Качыгыз!','Бегите!',470,240)


def g_aug_tea_pipes(v):
    o=''
    for k in range(30):
        x=400+(k%10)*113;y=370+(k//10)*120
        o+=_hose(f'M820,770 Q{x},{700-k*8} {x},{y}',GOLD)
        o+=C.chakchak(x,y,.55)
    o+=_sam(800,940,1.7,-10)+_dragon(1260,940,1.3,-20)+_pod(470,930,1.15,15,'hold')
    o+=line('M1150,740 L1140,620 M1300,730 L1330,580',16,GREEN)
    o+=_jet(1140,620,1360,450,'#c28a4c')+_jet(620,680,400,500,'#c28a4c')+burst(1140,630,60)
    return o+label(830,250,'429',42)+_talk('Чәй җитми!','Чая не хватает!',470,240)


def g_aug_mushrooms(v):
    o=rack(750,950,300,670,seed=818)
    for k in range(13):
        x=700+(k*97)%470;y=350+(k*83)%500
        o+=_pod(x,y,.42,0,'up')+_path(f'M{x-70},{y-130} Q{x},{y-240} {x+70},{y-130}Z',RED)
    o+=_pod(520,930,1.3,20,'hold')+A(C.shurale('joy','tickle'),1170,920,1.3,rot=-15)+_abi(1410,940,1.1,-10,'offer')
    o+=_bucket(620,950,1.7,WOOD)+_bucket(1180,950,1.5,WOOD)+_oval(1350,650,80,35,INK)+line('M1350,650 l100,-70',12)
    return o+burst(1000,580,70,label='fork')+_crumbs(450,650)+_talk('Күп!','Много!',460)


def g_aug_neighbour(v):
    o=''.join(_box(x,560,65,390,WOOD) for x in range(780,1420,75))
    o+=A(C.chuvash_man('grin','wave'),1150,650,1.25,rot=12)+_pod(600,940,1.4,-25,'hold')
    o+=_abi(460,660,1.05,-15,'pin')+A(C.zilant('joy',chest=False),1400,940,.95,rot=15)
    o+=line('M600,700 L1190,400 M1190,400 l-30,-70 M1190,400 l30,-70',14,SILVER)+_slice(940,520,1.6,20)
    return o+speed(760,640,0)+burst(850,620,65)+label(1150,790,'namespace',30)+_talk('Безнеке!','Наше!',480,240)


def g_aug_watermelon(v):
    o=rack(1100,950,310,660,seed=820)+_dragon(690,900,1.5,-18)+_pod(1040,940,1.25,15,'hold')+_tri(440,940,1.1,-25)
    o+=_melon(750,790,1.6)+_melon(480,450,1)+speed(790,470,215,220)
    o+=_oval(1090,740,45,160,SILVER)
    for k in range(18):o+=_oval(910+(k*67)%460,350+(k*49)%350,12,6,INK)
    return o+burst(1260,510,85,label='IOPS')+_talk('Тәмле!','Вкусно!',470,240)


def g_aug_sand(v):
    o=_wave(1240,950,1.55)+_su(1310,590,1.1,-20)
    for x,h in [(600,330),(810,590),(1010,380)]:
        o+=_box(x-70,950-h,140,h,'#dfbd7c')
        for dx in (-65,-10,45):o+=_box(x+dx,930-h,40,45,'#dfbd7c')
    o+=_pod(1100,920,1.45,25,'hug')+_pod(470,940,1.1,-15,'hold')+_tri(760,950,1,15)
    return o+_bucket(400,940)+drops(1060,480,10,2)+label(810,550,'HA',36)+_talk('Тот!','Держи!',470)


def g_aug_bath(v):
    o=_box(730,250,400,700,WOOD)+_box(770,290,310,650,INK)
    for x,y,r in [(950,520,160),(730,700,160),(1110,800,150)]:o+=steam(x,y,1.8)
    o+=_path('M1090,280 L1420,430 L1340,950 L1090,930Z',WOOD)
    o+=_pod(560,680,1.2,-55)+_abi(920,610,1.15,35,'venik')+_dragon(1240,890,1.2,45)
    o+=_bucket(500,940,1.3)+_bucket(1340,430,.9)+C.venik_bundle(700,350,1.5)
    return o+burst(1090,730,75,label='Evicted')+speed(610,720,330)+_talk('Ах, эссе!','Ах, жарко!',480,240)


def g_aug_rewrite(v):
    o=_box(1010,370,420,32)+C.balesh(1200,370,2.3)+face(1200,310,.9,'cry',gap=18)+label(1300,345,'v1',25)+drops(1220,340,4,.9)
    o+=_oval(910,260,65,65,MILK)+label(910,275,'03:00',27,INK,stroke=MILK)
    o+=line('M710,800 L710,430 L850,370',14,WOOD)+_path('M790,350 L900,350 L940,440 L750,440Z',GOLD)
    o+=_pod(800,920,1.4,12,'hold')+_abi(470,940,1.2,10,'offer')+_tri(1370,930,1.1,-20)
    o+=_box(570,810,600,50)+C.chakchak(1010,800,2.7)+C.piala(570,680,1.4)
    for k in range(36):o+=_fruit(610+(k*47)%560,840+(k*29)%100,11)
    o+=_hose('M800,690 Q870,550 1000,720',GOLD)
    return o+burst(1100,830,55,label='WIP')+_talk('Бетмәде!','Не закончили!',470)


def g_aug_bees(v):
    o=line('M650,230 H1180 M980,230 V360',25,WOOD)
    for k in range(5):o+=_oval(980,380+k*45,100+k*12,35,GOLD_L)
    o+=_oval(1000,540,35,40,INK)+_pod(620,920,1.4,-30)+A(C.zilant('shout',chest=False,fire=True),1150,940,1.3,rot=-18)+_abi(1400,900,1.1,25,'offer')
    o+=_bucket(1300,900,1.1,GOLD)
    for k in range(24):
        x=500+(k*67)%700;y=350+(k*51)%390
        o+=_oval(x-7,y-12,12,9,MILK)+_oval(x+9,y-12,12,9,MILK)+_oval(x,y,16,9,GOLD)+line(f'M{x},{y-8} v16',4)
    return o+speed(550,770,0)+label(990,310,'cluster',32)+_talk('Ай-яй!','Ай-ай!',470)


def g_aug_pickles(v):
    o=_box(450,810,1000,120,SILVER)
    for x in range(490,1420,110):o+=_oval(x,880,32,32,INK)
    for x in (670,950,1200):
        o+=_pod(x,790,.65,10,'up')+f'<rect x="{x-85}" y="570" width="170" height="240" rx="35" fill="#a2d9d0" fill-opacity=".35" stroke="{INK}" stroke-width="7"/>'
    o+=_pod(490,850,1.25,20,'hold')+_abi(1370,820,1.15,-25,'push')
    for x,y,r in [(700,350,-20),(1000,280,20),(1240,450,35)]:o+=f'<g transform="rotate({r} {x} {y})">'+_oval(x,y,95,18,GOLD)+'</g>'+speed(x,y+80,90,90)
    return o+burst(1210,550,65)+label(930,905,'containers',35)+_talk('Яп!','Закрой!',470)


def g_aug_bridge(v):
    o=_wave(850,960,1)+line('M380,800 L790,830 M850,840 L1470,800',30,WOOD)
    for x in range(430,1450,80):o+=line(f'M{x},790 l-15,70',15,WOOD)
    o+=_dragon(870,990,1.3,0)+_box(650,650,580,70)+_oval(740,760,65,65,INK)+_oval(1150,760,65,65,INK)
    for k in range(4):o+=_hay(930-k*24,650-k*115,1.7,k*3)
    o+=_pod(580,760,1.1,-20,'hold')+_abi(1330,800,1.1,20,'push')
    return o+burst(810,815,75)+label(1100,870,'capacity',36)+speed(1040,370,0)+_talk('Тот!','Держи!',470)


def g_aug_fishing(v):
    o=_abi(660,840,1.2,-20,'push')+_pod(890,800,1.3,-25,'hold')+_tri(1140,900,1,25)
    o+=_path('M420,780 L1260,810 L1140,950 L540,950Z',WOOD)+_bucket(1330,900,.8)+_jet(1330,810,1460,920)
    o+=line('M810,610 Q790,200 1130,240 Q1460,260 1450,420',9,WOOD)
    o+='<g transform="translate(0,-160)">'+_oval(1310,570,180,90,'#688e91')+_path('M1170,550 L1060,460 L1080,650Z','#688e91')+_oval(1410,545,14,17,MILK)
    o+=line('M1450,580 q-40,90 -110,80 M1450,580 q20,100 -40,120',5)+'</g>'+_wave(1330,950,.7)
    return o+speed(1120,670,180)+label(740,900,'pull',36)+_talk('Тарт!','Тяни!',480)


def g_aug_kite(v):
    o=_slice(1040,360,1.6,-20)+_hose('M1030,410 Q1250,530 950,670',WOOD)
    o+=_pod(900,740,1.25,-30,'hold')+_dragon(1050,920,1.2,15)+_abi(1320,950,1.15,25,'push')
    o+=line('M840,360 q-90,80 -160,20 q-90,-70 -180,30',9,RED)+speed(900,820,90)+speed(1140,360,0)
    o+=_bucket(480,950,1.3)+label(1060,310,'LoadBalancer',27)
    return o+burst(1080,790,55)+_talk('Оча!','Летит!',470)


def g_aug_flags(v):
    o=''.join(_box(x,730,60,220,WOOD) for x in range(400,1480,70))
    o+=line('M800,950 L900,300 M1020,950 L1000,300',18,WOOD)
    for y in range(390,940,90):o+=line(f'M{900-(y-300)*.15},{y} H{1000+(y-300)*.03}',12,WOOD)
    o+=_pod(920,590,1.15,18,'up')+_dragon(1190,940,1.25,-20)+_tri(520,940,1.1,15)+_tri(1430,940,.95,-15)
    o+=_hose('M1260,880 Q1060,960 1010,800 Q990,760 1020,740',GREEN)
    o+=line('M400,180 Q900,270 1460,180',6)
    for k in range(7):o+=_flag(480+k*140,190+(3-abs(3-k))*10,10,.32)
    o+=_bucket(610,950,1,GREEN)+_jet(1400,700,1240,880,RED)
    return o+burst(900,800,65)+speed(1040,480,0)+_talk('Тотып тор!','Держи!',480)


def g_aug_goodbye(v):
    o=_abi(450,940,1.2,15,'push')+_dragon(1280,940,1.2,-20)
    o+=C.sandyk(860,950,650,300)+_path('M550,650 L680,400 L1220,420 L1180,650Z',GREEN)
    o+=_pod(780,650,1.25,15,'hold')+_wave(970,740,.7)+_melon(560,710,.9)+burst(1170,320,95,fill=GOLD)+_oval(1170,320,50,50,GOLD_L)
    o+=flying_sheet(1070,270,.9,-20,'АВГУСТ','31')+speed(1150,600,90)+burst(1150,700,65)
    return o+_talk('Сау бул, август!','Прощай, август!',440,200,tail=(720,410))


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



GAGS_MONTH = {name[2:]: fn for name, fn in list(globals().items()) if name.startswith("g_")}
