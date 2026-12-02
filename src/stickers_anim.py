"""Additional sticker scenes; periodic motion uses normalized loop time."""
import math
import characters as C
import slack
from kit import *

DATA = [
('pending-yauchy','ЯУЧЫ КӨТӘМ','Жду сваху','Pending'),('crashloop-sack','ТАГЫН!','Ещё раз!','CrashLoopBackOff'),('evicted-pillows','ӘЙДӘ, ЧЫК!','Давай, выходи!','Evicted'),('imagepullbackoff','ӘБИ РӘСЕМЕ ЙӨКЛӘНМИ','Фото бабушки не грузится','ImagePullBackOff'),('chakchak-deadlock','ЯБЫШТЫК','Слиплись','deadlock'),('shurale-prod','КЫТЫК-КЫТЫК!','Щекотно!','prod'),('ani-shaltyrata','ӘНИ ШАЛТЫРАТА','Мама звонит','47 missed'),('kysh-babai','ЯҢА ЕЛ БЕЛӘН!','С Новым годом!','v2028'),('aybat-lgtm','ӘЙБӘТ','Хорошо','LGTM'),('ayda-ship-it','ӘЙДӘ!','Поехали!','ship it'),('su-anasy-key','АЧКЫЧ МИНДӘ','Ключ у меня','secret'),('kolga-upgrade','МЕНӘМ!','Лезу!','upgrade'),('chulmak-debug','КАЙДА ХАТА?','Где ошибка?','debug'),('balesh-monolith','БҮЛМИБЕЗ!','Не делим!','monolith'),('kystybyi-sidecar','МИН САЙДКАР','Я сайдкар','sidecar'),('dus-klasterlar','ДУС КЛАСТЕРЛАР','Дружные кластеры',''),('samovar-kayny','КАЙНЫЙ!','Закипает!',''),('koresh-kamzol','МИН ӘЗЕР!','Я готов!',''),('chuvash-salam','СӘЛАМ!','Привет!',''),('chay-echabez','ЧӘЙ ЭЧӘБЕЗ','Пьём чай',''),('hush-hush','ХУШ, ХУШ!','Пока, пока!','Terminating…'),('kvorum-yuk','КВОРУМ ЮК','Нет кворума','1/3'),('abi-tikshyrde','ӘБИ ТИКШЕРДЕ','Бабушка проверила','approved'),('sandyk-tima','САНДЫК. ТИМӘ!','Сундук. Не трогай!','')]
ANIMATED = (18,33,34,35,36,37)

def ease(v):
    v=max(0,min(1,v))
    return v*v*(3-2*v)


def keys(t, points):
    for (a,x),(b,y) in zip(points,points[1:]):
        if t <= b: return x+(y-x)*ease((t-a)/(b-a))
    return points[-1][1]


def group(body, transform):
    return f'<g transform="{transform}">{body}</g>'


def drop(x,y,s=1):
    return group(f'<path d="M0,-14 Q-16,5 0,10 Q16,5 0,-14Z" {st("#7fd3ff",3)}/>',f'translate({x},{y}) scale({s})')


def waving_man(expr, angle):
    # Remove only the library's fixed waving arm, hand and motion marks.
    import re
    b=C.chuvash_man(expr,'wave')
    b=re.sub(r'<path[^>]*d="M268,222 Q318,196 322,130"[^>]*/>', '', b)
    b=re.sub(r'<circle cx="322" cy="120"[^>]*/>', '', b)
    b=re.sub(r'<path[^>]*d="M346,92[^>]*/>', '', b)
    arm=limb('M268,222 Q305,184 300,126',22,MILK)+f'<circle cx="300" cy="116" r="22" {st(SKIN,6)}/>'
    arm+=line('M285,105 l-5,-14 M299,99 v-17 M313,104 l7,-13',6,SKIN)
    return b+group(arm,f'rotate({angle} 268 222)')


def waving_pod(t,expr='joy',legs='stand'):
    # Build the raised arm independently, around its shoulder pivot.
    b=C.kuzak(expr,'rest',legs=legs)
    import re
    b=re.sub(r'<path[^>]*d="M282,215[^>]*/>', '', b)
    b=re.sub(r'<circle cx="318" cy="290"[^>]*/>', '', b)
    arm=limb('M282,215 Q330,185 330,120',18,GREEN_M)+f'<circle cx="330" cy="110" r="20" {st(GREEN_M,6)}/>'
    return b+group(arm,f'rotate({40*math.sin(t*math.pi*8)} 282 215)')


def boil(t):
    from stickers import put
    u=(1-math.cos(2*math.pi*t))/2
    shake=8*math.sin(16*math.pi*t)*u
    # The kettle is replaced by a separate, genuinely jumping lid.
    b=C.samovar('shout' if u>.35 else 'tea')
    start=b.index('<path d="M168,84')
    end=b.index('<path d="M286,250')
    b=b[:start]+b[end:]
    b=put(b,50+shake,70,.9,4*math.sin(12*math.pi*t)*u)
    for j in range(3):
        v=(t*2+j/3)%1
        x=230+(j-1)*32+15*math.sin(v*6)
        y=165-100*v
        b+=f'<circle cx="{x}" cy="{y}" r="{12+23*v}" fill="#d6eee9" stroke="#86aaa7" stroke-width="4" opacity="{1-v*.65}"/>'
    lift=85*abs(math.sin(2*math.pi*t))
    lid=f'<ellipse cx="230" cy="150" rx="64" ry="15" {st(GOLD,7)}/><path d="M210,138 Q230,105 250,138" {st(GOLD_L,6)}/>'
    b+=group(lid,f'translate(0,{-lift}) rotate({12*math.sin(8*math.pi*t)} 230 150)')
    for j in range(4):
        v=(t*2+j/4)%1; side=1 if j%2 else -1
        b+=drop(230+side*(95+70*v),180-80*math.sin(math.pi*v)+90*v,.5+.5*math.sin(math.pi*v))
    return b


def wrestler(t):
    from stickers import put
    opening=keys(t,[(0,0),(.22,0),(.38,1),(.72,1),(.87,0),(1,0)])
    flex=math.sin(math.pi*min(t/.38,1)) if t<.38 else 0
    b=C.koreshche('shout' if opening>.3 else 'grin',rip=False)
    # The fixed library arms are replaced by animated gripping arms below.
    start=b.index('<path d="M100,150 Q40')
    end=b.index('<path d="M172,130',start)
    b=b[:start]+b[end:]
    # Real closed vest panels meet at x=200, then expose the chest along a ragged seam.
    for side in (-1,1):
        edge=200+side*88*opening
        outer=110 if side<0 else 290
        b+=f'<path d="M{outer},136 L{edge},142 L{edge+side*8},174 L{edge-side*5},201 L{edge+side*9},231 L{edge-side*5},260 L{edge},292 L{outer+side*18},286Z" {st(GREEN_D,6)}/>'
        b+=line(f'M{edge},145 L{edge+side*8},174 L{edge-side*5},201 L{edge+side*9},231 L{edge-side*5},260 L{edge},290',5,GOLD)
    for j in range(3):
        if opening<.12:
            b+=f'<circle cx="200" cy="{175+j*40}" r="8" {st(GOLD,3)}/>'
        elif .25<t<.82:
            v=min(1,(t-.25)/.5); side=1 if j%2 else -1
            x=200+side*(35+155*v); y=180+j*36-150*math.sin(math.pi*v)+65*v
            b+=line(f'M{x-side*24},{y+15} L{x},{y}',4,GOLD_L)
            b+=f'<circle cx="{x}" cy="{y}" r="10" {st(GOLD,4)}/>'
    # Hands travel outward with the tearing fabric.
    for side in (-1,1):
        x=200+side*(25+110*opening)
        b+=limb(f'M{200+side*95},160 Q{200+side*180},{170-45*flex} {x},236',28,C.MUSCLE)
        b+=f'<circle cx="{x}" cy="236" r="22" {st(C.MUSCLE,6)}/>'
    return put(b,66,35, .94, -3*flex)


def scene(n,t=0):
    from stickers import put, plate, tag, door
    q=math.sin(2*math.pi*t); u=(1-math.cos(2*math.pi*t))/2
    def box(x,y,w,h,c=GOLD_L):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" {st(c,7)}/>'
    def pod(x=70,y=35,s=.95,r=0,arms='rest',expr='joy',**kw):
        return put(C.kuzak(expr,arms,**kw),x,y,s,r)
    rack=box(270,110,155,285,'#769da0')+''.join(box(285,y,125,45,GREEN_D) for y in (130,195,260))
    if n==17:
        b=line('M90,320 V390 M400,320 V390',18,WOOD_D)+box(65,295,355,40)+pod(15,40,.85,-14,'hold','worried',legs='sit')
        b+=f'<circle cx="355" cy="175" r="66" {st(MILK,7)}/>'+line('M355,133 V175 L392,192',8,INK)
        b+=line('M210,305 L277,242 M215,305 L246,222 M210,305 L214,242',10,GREEN)
        b+=''.join(tulip(x,y,1.2,RED,GOLD) for x,y in [(277,242),(246,222),(214,242)])
    elif n==18:
        angle=keys(t,[(0,0),(.22,-12),(.43,80),(.6,80),(.8,0),(1,0)])
        hop=keys(t,[(0,0),(.10,-58),(.2,0),(.3,-30),(.43,50),(.6,50),(.76,-55),(.88,0),(1,0)])
        actor=pod(-120,-260,.7,0,'up','dizzy')
        actor+=f'<path d="M-70,-85 Q0,-60 76,-85 L64,55 Q0,85 -64,55Z" {st("#c5a878",8)}/>'+line('M-68,-72 Q0,-50 70,-72 M-40,-30 L-28,42 M40,-30 L30,42',6,WOOD_D)
        b=group(actor,f'translate(220,{285+hop}) rotate({angle})')
        b+=tag(str(1 if t<.43 else 2 if t<.76 else 3),145,325,30,RED)
        if .4<t<.74:
            v=(t-.4)/.34
            for j in range(5):
                x=320+(j-2)*34*(1+v); y=350-65*math.sin(math.pi*v)-(j%2)*25
                b+=f'<circle cx="{x}" cy="{y}" r="{(16+24*v)*(1-v)}" fill="{GOLD_L}" stroke="{WOOD}" stroke-width="3"/>'
    elif n==19:
        b=put(C.abi('angry'),0,65,.85)+''.join(box(220,y,210,60) for y in (280,325,370))+pod(215,130,.52,70)
    elif n==20:
        b=pod(-10,65,.85,-18,'point','worried')+box(255,110,190,275,'#303b46')+box(275,150,150,195,'#bac2c9')
        b+=line('M315,240 A38,38 0 1 1 365,277',12,MILK)+line('M365,277 l-2,-22 M365,277 l20,-6',8,MILK)
    elif n==23:
        b=box(85,195,195,200,GREEN_D)+pod(-35,100,.85,38,'up','worried')
        b+=box(285,95,150,260,'#303b46')+box(300,130,120,170,'#bac2c9')+tag('Әни',360,220,30,GREEN_D)
        b+=line('M275,120 Q245,155 270,185 M448,120 Q478,155 453,185',8,RED)
    elif n==21:
        b=pod(-10,75,.83,-28,'point','shout')+pod(200,55,.83,26,'shrug','worried')
        b+=line('M175,265 Q256,315 335,260 M190,285 Q255,340 320,285',20,GOLD)+C.chakchak(255,350,1.4)
    elif n==22: b=rack+put(C.shurale('grin'),-15,25,.95)
    elif n==24: b=put(C.kysh_babai(),65,10,1)
    elif n==25:
        b=pod(0,25,1, -8,'hips',('wink','joy','happy'))
        b+=limb('M275,250 Q320,280 350,250',30,GREEN_M)
        b+=f'<path d="M322,273 L322,214 Q314,193 324,174 L341,144 Q354,140 359,154 L355,199 L393,199 Q415,200 411,220 L402,267 Q398,282 375,281Z" {st(GREEN_M,8)}/>'
        b+=line('M365,222 L405,225 M363,242 L402,245',5,GREEN_D)
    elif n==26:
        sleigh=put(C.kysh_babai(),140,30,.65,-8)
        sleigh+=f'<path d="M115,290 Q270,330 385,270 L410,220 Q450,225 425,290 Q400,350 120,330Z" {st(RED,8)}/>'
        sleigh+=line('M130,330 L120,360 M365,300 L385,345 M80,355 Q320,405 450,320',12,GOLD)
        b=group(sleigh,'rotate(-18 256 260)')
        for x,y,r in [(95,180,-25),(140,100,20),(75,270,-15)]:
            gift=box(x,y,65,60,RED)+line(f'M{x+32},{y} v60 M{x},{y+24} h65',9,GOLD)
            b+=group(gift,f'rotate({r} {x+32} {y+30})')
        b+=line('M35,330 L130,300 M60,365 L170,330 M40,225 L100,205',9,GOLD)
    elif n==27: b=put(C.su_anasy(),40,10,1)+C.key_comb(340,285,1.5,-20)
    elif n==28:
        b=line('M325,420 L325,65',30,'#c5a878')+pod(100,100,.8,32,'hug','shout',legs='run')+put(C.atach(),247,-10,.4)
        b+=limb('M265,260 Q310,260 330,208 M250,205 Q295,175 330,170',16,GREEN_M)
    elif n==29: b=put(C.abi('angry','pin'),0,25,.95)+box(125,125,115,26,INK)+put(slack.chulmak(),260,220,.5)
    elif n==30:
        b=C.balesh(285,395,3.8)+pod(-25,230,.45,32,'point','shout',legs='run')
        b+=limb('M118,333 L161,318',10,GREEN_M)+drop(100,287,.8)+drop(82,315,.55)
    elif n==31:
        b=C.ichigi(148,389,1.4,RED,-1)+C.ichigi(350,389,1.4,RED,1)
        b+=f'<path d="M135,160 Q250,100 360,170 L365,340 Q255,405 135,340 Q100,250 135,160Z" {st("#f0c27a",9)}/>'
        b+=f'<ellipse cx="246" cy="164" rx="110" ry="58" {st("#fff6e0",8)}/><circle cx="246" cy="140" r="65" {st(PEA,7)}/>'
        b+=face(246,146,1.5,'joy',gap=23)+tiubeteika(246,95,125,GREEN_D,tilt=-12)
        b+=f'<path d="M135,185 Q225,220 357,177 L360,335 Q250,398 137,335Z" {st("#f0c27a",8)}/>'+line('M145,193 Q235,265 280,369',8,'#c48a3a')
        b+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="6" fill="#c48a3a"/>' for x,y in [(165,240),(197,302),(325,220),(310,320),(260,250),(154,320)])
    elif n==32:
        neighbour=C.chuvash_man('grin','wave',hat=False)
        import re
        neighbour=re.sub(r'<path[^>]*d="M268,222 Q318,196 322,130"[^>]*/>|<circle cx="322" cy="120"[^>]*/>|<path[^>]*d="M346,92[^>]*/>', '', neighbour)
        b=put(neighbour,190,65,.8,-12)+pod(-5,60,.85,14,'hug','joy',hat=None)
        b+=C.felt_hat(182,140,145,14)+tiubeteika(338,125,120,GREEN_D,tilt=-12)
        b+=limb('M130,255 Q240,310 350,245',24,GREEN_M)+limb('M380,260 Q270,340 165,265',23,MILK)
        b+=f'<circle cx="350" cy="245" r="18" {st(GREEN_M,6)}/><circle cx="165" cy="265" r="18" {st(SKIN,6)}/>'
    elif n==33: b=boil(t)
    elif n==34: b=wrestler(t)
    elif n==35:
        slide=keys(t,[(0,-145),(.22,0),(.72,0),(1,-145)])
        b=box(75,45,295,345,'#263b37')
        b+=put(waving_man('wink' if .4<t<.56 else 'grin',40*math.sin(t*math.pi*8)),140+slide,45,.86)
        b+=put(door(),-10,20,.75)
    elif n==36:
        gulp=keys(t,[(0,0),(.32,0),(.5,1),(.65,1),(.83,0),(1,0)])
        b=put(C.abi('joy','pour'),-25,90,.72)+put(C.samovar('tea'),135,65,.65)
        b+=pod(285,120,.53,-15*gulp,'hold','shout' if gulp>.7 else 'joy')
        bx=355+45*gulp; by=340-120*gulp
        # Äbi works the tap; Kuzak's arm follows the bowl all the way to his mouth.
        b+=limb('M165,240 Q245,265 338,228',13,SKIN)
        b+=limb(f'M392,275 Q370,290 {bx},{by-8}',15,GREEN_M)
        if t<.3 or t>.84:
            b+=line(f'M355,246 Q{350+4*math.sin(t*60)},275 {bx},{by-35}',9,'#b76e2b')
        bowl=C.piala(bx,by,1.15,tea=t<.56 or t>.87)
        b+=group(bowl,f'rotate({-65*gulp} {bx} {by-20})')
        b=group(b,'translate(256,355) scale(1.15) translate(-256,-355)')
    elif n==37:
        travel=keys(t,[(0,0),(.23,0),(.48,-155),(.6,-155),(.83,0),(1,0)])
        swing=keys(t,[(0,1),(.22,.25),(.48,.75),(.6,.75),(.73,.25),(.9,1),(1,1)])
        b=box(45,25,255,375,'#263b37')
        b+=put(waving_pod(t,legs='run' if travel else 'stand'),155+travel,45,.88)
        b+=group(put(door(),0,0,.84),f'translate(35,15) scale({swing},1)')
    elif n==38:
        b=''
        for x in (100,256,412):
            b+=line(f'M{x-32},302 L{x-40},397 M{x+32},302 L{x+40},397 M{x-37},357 H{x+37}',13,WOOD_D)
            b+=f'<ellipse cx="{x}" cy="300" rx="54" ry="18" {st(WOOD_L,7)}/>'
        b+=put(C.echpochmak('worried'),178,157,.39)+C.card(305,273,'1',GREEN,.6,8)
        b+=line('M62,313 L137,355 M135,313 L62,357 M100,308 V367 M65,331 Q100,350 135,331 M78,320 Q100,332 122,320',2,MILK)
    elif n==39: b=rack+put(C.abi('smug','pin'),0,25,.95)+f'<circle cx="330" cy="285" r="60" {st(RED,8)}/>'+line('M300,280 L325,305 L365,260',10,MILK)
    else: b=put(C.zilant('angry',fire=True),15,30,1)
    _,caption,tr,tech=DATA[n-17]
    b=box(80,355,350,60,GREEN_D)+b
    if tech: b+=tag(tech,256,383,min(28,390/(len(tech)*.62+1)),GREEN_D)
    if len(caption)>19: caption=caption.replace(' РӘСЕМЕ ',' РӘСЕМЕ|')
    return b+plate(caption,425 if '|' in caption else 450,48,tr=tr,w=480)
