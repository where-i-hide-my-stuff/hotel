import random, math, os
OUT=os.path.join(os.path.dirname(__file__),'..','public','images')
C=dict(cream='#FBF3E4',sand='#F0DDB8',dsand='#E3C48C',ocean='#1F6F9C',lo='#7FC4D8',deep='#134E73',teal='#2A9D8F',coral='#F26B4F',sun='#FFB43B',olive='#6B8F3A',dolive='#4B6B28',ink='#1E2A3A',terra='#D9774C',wall='#FFF8EC',shade='#EBD9B8',sky1='#FFE9C7',sky2='#BDE3EF',pink='#F7B79A',stone='#C9B28A')
def wrap(w,h,title,body,defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title><defs>{defs}</defs>{body}</svg>'
def grad(i,a,b,x2=0,y2=1):
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def rect(x,y,w,h,f,r=0,extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def circ(x,y,r,f,extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {extra}/>'
def poly(pts,f,extra=''): return f'<polygon points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="{f}" {extra}/>'
def path(d,f='none',extra=''): return f'<path d="{d}" fill="{f}" {extra}/>'
def wave(w,y,amp,f,ph=0,per=240):
    d=f'M0,{y}'
    x=0
    while x<=w+per:
        d+=f' q{per/4},{-amp} {per/2},0 t{per/2},0'; x+=per
    d+=f' V{y+2000} H0 Z'
    return path(d,f,f'transform="translate({-ph},0)"')
def sun(x,y,r,rings=3):
    s=''.join(f'<circle cx="{x}" cy="{y}" r="{r+i*r*0.35}" fill="none" stroke="{C["sun"]}" stroke-opacity="{0.35-i*0.09}" stroke-width="4"/>' for i in range(1,rings+1))
    return s+circ(x,y,r,C['sun'])+circ(x,y,r*0.78,'#FFC95E')
def cloud(x,y,s=1,f='#FFFFFF',o=0.85):
    return f'<g transform="translate({x},{y}) scale({s})" opacity="{o}">'+rect(0,20,170,36,f,18)+circ(50,22,30,f)+circ(100,14,38,f)+'</g>'
def palm(x,y,h,lean=0.2,col=None):
    col=col or C['olive']
    tx=x+h*lean
    g=path(f'M{x},{y} Q{x+h*lean*0.2},{y-h*0.5} {tx},{y-h}',"none",f'stroke="{C["terra"]}" stroke-width="{max(6,h*0.05)}" stroke-linecap="round"')
    for a in (-160,-125,-90,-55,-20,15):
        r=math.radians(a); L=h*0.45
        ex,ey=tx+math.cos(r)*L,y-h+math.sin(r)*L*0.7+L*0.25
        g+=path(f'M{tx},{y-h} Q{tx+math.cos(r)*L*0.6},{y-h+math.sin(r)*L*0.6-14} {ex},{ey} Q{tx+math.cos(r)*L*0.5},{y-h+math.sin(r)*L*0.5+8} {tx},{y-h}',col)
    return g
def cedar(x,y,h,col=None):
    col=col or C['dolive']
    g=rect(x-4,y-h*0.15,8,h*0.15,C['terra'])
    for i in range(4):
        w=h*0.22*(1+i*0.4); yy=y-h*0.15-i*h*0.22
        g+=poly([(x-w,yy),(x+w,yy),(x,yy-h*0.34)],col)
    return g
def olive(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})">'+path('M0,0 Q-6,-40 4,-60',"none",f'stroke="{C["terra"]}" stroke-width="10" stroke-linecap="round"')+circ(0,-70,38,'#8FAE6A')+circ(-26,-56,26,C['olive'])+circ(28,-58,26,'#7FA05A')+'</g>'
def boat(x,y,s=1,hull=C['coral'],sail='#FFFFFF'):
    return f'<g transform="translate({x},{y}) scale({s})">'+poly([(0,-150),(0,-10),(70,-10)],sail)+poly([(-8,-120),(-8,-10),(-55,-10)],'#FFE9C7')+path('M-70,0 H90 L70,26 H-48 Z',hull)+rect(-2,-160,4,160,C['ink'])+'</g>'
def houses(x,y,n,seed,w=70,roof=True):
    rnd=random.Random(seed); g=''
    for i in range(n):
        h=rnd.randint(50,110); xx=x+i*(w+8)+rnd.randint(-6,6); yy=y-h-rnd.randint(0,40)*(i%2)
        g+=rect(xx,yy,w,h+60,C['wall'])+rect(xx+w-12,yy,12,h+60,C['shade'])
        if rnd.random()<0.5: g+=path(f'M{xx+8},{yy} a{w/2-8},{w/2-8} 0 0 1 {w-16},0 Z',C['ocean'])
        g+=path(f'M{xx+w/2-9},{yy+h+10} v-26 a9,9 0 0 1 18,0 v26 Z',C['ocean'])+rect(xx+10,yy+16,14,18,C['lo'],4)
    return g
def sky(i='sk',a=C['sky2'],b=C['sky1']): return grad(i,a,b)
def full(w,h,i,extra=''): return rect(0,0,w,h,f'url(#{i})',0,extra)
def gulls(pts):
    return ''.join(path(f'M{x},{y} q{s*0.5},{-s*0.5} {s},0 q{s*0.5},{-s*0.5} {s},0',"none",f'stroke="{C["ink"]}" stroke-width="3" stroke-linecap="round"') for x,y,s in pts)

files={}
# 1 HERO 16:9
def hero():
    W,H=1600,900
    b=full(W,H,'sk')+sun(1180,330,130,3)+cloud(200,140,1.2)+cloud(760,90,0.8)+cloud(1380,520,0.9,'#FFF')
    b+=rect(0,520,W,380,f'url(#sea)')
    for i,(y,a,col) in enumerate([(560,8,'#6FB9D3'),(620,12,'#3F95BC'),(700,16,C['ocean']),(790,20,C['deep'])]):
        b+=wave(W,y,a,col,i*60)
    for i in range(7): b+=rect(1180-90+i*10,540+i*34,180-i*20,6,C['sun'],3,'opacity="0.55"')
    b+=path('M1000,520 Q1250,430 1600,380 V620 H980 Z',C['dsand'])+path('M1100,520 Q1300,470 1600,450 V640 H1060 Z','#D9B879')
    b+=houses(1180,570,5,3)+palm(1500,640,260,-0.25)+palm(1420,660,200,0.15)
    b+=boat(780,640,1.2)+gulls([(900,230,34),(980,200,26),(840,180,22)])
    return wrap(W,H,'Illustration: sunlit coast with white terraced village and a sailboat',b,sky()+grad('sea','#8FD0E2',C['ocean']))
files['solstice-hero-main']=hero()
# destination cards 4:5
def card(name,title,draw,defs=''):
    W,H=800,1000
    files[name]=wrap(W,H,title,draw(W,H),defs)
def d_amber(W,H):
    b=full(W,H,'sk')+sun(560,260,90)+cloud(80,150)+rect(0,520,W,480,'url(#sea)')+wave(W,560,10,'#6FB9D3')+wave(W,640,14,C['ocean'],40)
    b+=path('M0,700 Q300,640 800,720 V1000 H0 Z',C['sand'])+path('M0,780 Q400,730 800,800 V1000 H0 Z',C['dsand'])
    b+=path('M0,300 Q150,380 260,560 L0,700 Z','#C9985A')+palm(640,860,300,-0.2)
    b+=f'<g transform="translate(220,820)">{path("M-80,0 A80,80 0 0 1 80,0 Z",C["coral"])}{rect(-3,0,6,90,C["ink"])}</g>'
    return b
card('solstice-dest-amber-cove','Illustration: Amber Cove beach with parasol and cliffs',d_amber,sky()+grad('sea','#8FD0E2',C['ocean']))
def d_cedar(W,H):
    b=full(W,H,'sk')+sun(150,200,70)+poly([(0,700),(300,260),(520,520),(640,380),(800,640),(800,1000),(0,1000)],'#9BB5C9')
    b+=poly([(300,260),(240,380),(300,350),(340,400),(380,350)],'#FFFFFF')+poly([(640,380),(600,450),(650,430),(690,460)],'#FFFFFF')
    b+=poly([(0,760),(260,560),(560,760),(800,640),(800,1000),(0,1000)],'#6E9A74')
    b+=path('M0,900 Q400,800 800,880 V1000 H0 Z','#4B6B28')
    for x,y,h in [(90,900,260),(190,930,200),(620,900,300),(720,940,220),(500,960,160),(330,980,140)]: b+=cedar(x,y,h)
    b+=path('M360,1000 Q420,800 400,720',"none",f'stroke="{C["sand"]}" stroke-width="40" stroke-linecap="round"')
    return b
card('solstice-dest-cedar-ridge','Illustration: Cedar Ridge mountains with snow caps and cedar trees',d_cedar,sky('sk','#A9D4EA','#FFEFD2'))
def d_salt(W,H):
    b=full(W,H,'sk')+sun(400,330,100)+poly([(0,520),(160,440),(300,520),(520,420),(800,520)],'#C9B28A')
    b+=rect(0,520,W,480,'#F5F9FA')+rect(0,520,W,480,'url(#refl)')
    b+=sun(400,710,100,0).replace(C['sun'],'#FFD08A').replace('#FFC95E','#FFE0B2').replace('<circle','<circle opacity="0.6"',1)
    for i in range(9): b+=path(f'M{-40+i*110},1000 L{300+i*25},560',"none",'stroke="#DCE8EC" stroke-width="3"')
    for x,y in [(190,760),(250,790),(560,820)]: b+=path(f'M{x},{y} v-60 q10,-30 24,-24 M{x},{y-60} q-10,-26 -22,-18',"none",f'stroke="{C["coral"]}" stroke-width="5" stroke-linecap="round"')
    return b
card('solstice-dest-salt-mirror','Illustration: Salt Mirror flat reflecting the sunset sky',d_salt,sky('sk','#F7B79A','#FFE9C7')+grad('refl','#FFE9C7','#BDE3EF'))
def d_olive(W,H):
    b=full(W,H,'sk')+sun(620,200,80)+cloud(60,120)
    for i,(y,c) in enumerate([(520,'#B6CF8E'),(620,'#9FBE72'),(730,C['olive']),(850,C['dolive'])]):
        b+=path(f'M0,{y} Q300,{y-70} 800,{y-20} V1000 H0 Z',c)
    b+=houses(120,560,4,9,60)+olive(160,760,1.1)+olive(520,830,1.3)+olive(700,900,0.9)
    return b
card('solstice-dest-olive-terrace','Illustration: Olive Terrace hillside with village and olive trees',d_olive,sky())
def d_dune(W,H):
    b=full(W,H,'sk')
    rnd=random.Random(5)
    for i in range(30): b+=circ(rnd.randint(0,800),rnd.randint(0,380),rnd.choice([2,3,4]),'#FFF','opacity="0.9"')
    b+=circ(600,200,70,'#FFE9C7')+circ(630,185,62,'#2B2A5C')
    b+=path('M0,560 Q250,440 520,580 T800,520 V1000 H0 Z',C['terra'])+path('M0,720 Q300,600 800,740 V1000 H0 Z',C['dsand'])+path('M0,860 Q400,760 800,880 V1000 H0 Z',C['sand'])
    for x,y in [(240,740),(400,780),(540,720)]:
        b+=poly([(x-60,y),(x,y-80),(x+60,y)],C['wall'])+poly([(x-14,y),(x,y-36),(x+14,y)],C['ink'])
    b+=circ(400,810,10,C['sun'])
    return b
card('solstice-dest-dune-camp','Illustration: Dune Camp tents under a night sky',d_dune,grad('sk','#2B2A5C','#F7B79A'))
def d_harbor(W,H):
    b=full(W,H,'sk')+sun(160,220,70)+rect(0,600,W,400,'url(#sea)')+wave(W,640,8,'#4F9FC6')+wave(W,740,12,C['ocean'],30)
    for i,x in enumerate((60,300,540)):
        b+=rect(x,360,200,300,C['wall'])+rect(x+170,360,30,300,C['shade'])+path(f'M{x+30},660 v-120 a30,30 0 0 1 60,0 v120 Z',C['ocean'])+path(f'M{x+120},560 v-60 a22,22 0 0 1 44,0 v60 Z',C['lo'])
        b+=path(f'M{x},360 h200 l-20,-30 h-160 Z',C['coral'])
    b+=boat(180,860,0.9,C['teal'])+boat(600,900,0.7,C['coral'])
    for i in range(7):
        x=60+i*115; b+=path(f'M{x},320 v-40',"none",f'stroke="{C["ink"]}" stroke-width="3"')+f'<ellipse cx="{x}" cy="{300}" rx="20" ry="26" fill="{[C["coral"],C["sun"],C["teal"]][i%3]}"/>'
    return b
card('solstice-dest-lantern-harbor','Illustration: Lantern Harbor with arched buildings and fishing boats',d_harbor,sky('sk','#F7B79A','#FFE9C7')+grad('sea','#8FD0E2',C['ocean']))
# hotel exterior 16:9
def hotel():
    W,H=1600,900
    b=full(W,H,'sk')+sun(1300,200,90)+cloud(150,130)+cloud(850,80,0.7)
    b+=path('M0,520 Q500,440 1600,500 V900 H0 Z','#D9B879')
    b+=rect(300,300,1000,360,C['wall'])+rect(300,300,1000,16,C['coral'])+rect(1260,300,40,360,C['shade'])
    for r in range(2):
        for i in range(8):
            x=340+i*120; y=340+r*150
            b+=path(f'M{x},{y+110} v-70 a40,40 0 0 1 80,0 v70 Z',C['ocean'])+path(f'M{x+8},{y+110} v-60 a32,32 0 0 1 64,0 v60 Z',C['lo'])+rect(x-6,y+104,92,10,C['coral'] if r else C['terra'])
    b+=path('M700,660 v-130 a100,100 0 0 1 200,0 v130 Z',C['deep'])+path('M722,660 v-110 a78,78 0 0 1 156,0 v110 Z',C['lo'])+rect(796,470,8,190,C['wall'])
    b+=rect(0,660,W,240,C['sand'])+rect(160,720,640,110,C['lo'],40)+rect(176,734,608,82,'#9FDDEB',32)
    for i in range(4): b+=path(f'M{220+i*140},{775} q35,-14 70,0',"none",'stroke="#FFF" stroke-width="4" stroke-linecap="round" opacity="0.8"')
    for x in (880,980,1080): b+=f'<g>{poly([(x,760),(x+50,730),(x+100,760)],C["coral"])}{rect(x+48,760,4,50,C["ink"])}</g>'
    b+=palm(120,700,380,0.15)+palm(1450,700,420,-0.18)+palm(1340,720,280,0.1)
    return b
files['solstice-hotel-exterior']=wrap(1600,900,'Illustration: arched boutique hotel with pool and palms',hotel(),sky())
# rooms 3:2 consistent camera
def room(name,title,view):
    W,H=1200,800
    b=rect(0,0,W,H,C['wall'])+rect(0,560,W,240,C['dsand'])+rect(0,540,W,22,C['shade'])
    b+=rect(560,120,440,330,C['ink'],12)+f'<clipPath id="v"><rect x="574" y="134" width="412" height="302" rx="6"/></clipPath><g clip-path="url(#v)">{view}</g>'+rect(774,134,6,302,C['wall'])+rect(574,276,412,6,C['wall'])
    b+=rect(110,380,360,170,C['terra'],10)+rect(110,430,360,200,C['wall'],14)+rect(110,430,360,40,C['lo'])+rect(130,380,150,56,C['wall'],24)+rect(300,390,150,50,C['wall'],24)
    b+=rect(90,300,400,100,C['coral'],16)
    b+=rect(520,560,220,18,C['teal'],9,'opacity="0.0"')+f'<ellipse cx="560" cy="700" rx="360" ry="60" fill="{C["sun"]}" opacity="0.35"/><ellipse cx="560" cy="700" rx="300" ry="44" fill="{C["teal"]}" opacity="0.45"/>'
    b+=rect(1040,460,90,100,C['terra'],8)+path('M1085,460 v-70',"none",f'stroke="{C["ink"]}" stroke-width="6"')+poly([(1050,400),(1120,400),(1100,350),(1070,350)],C['sun'])
    b+=rect(1060,330,50,8,C['sun'],4,'opacity="0.0"')
    files[name]=wrap(W,H,title,b)
def v_sea(): return rect(0,0,1200,800,'#BDE3EF')+circ(700,200,40,C['sun'])+rect(560,300,500,200,C['ocean'])+wave(1200,330,6,'#4F9FC6',0,160)+boat(900,390,0.35)
def v_garden(): return rect(0,0,1200,800,'#CFE8EA')+path('M560,400 Q700,260 900,360 T1100,330 V600 H560Z',C['olive'])+olive(660,430,0.7)+olive(900,440,0.6)+circ(960,200,34,C['sun'])
def v_terrace(): return rect(0,0,1200,800,C['sky1'])+circ(760,230,46,C['sun'])+rect(560,360,500,200,C['sand'])+houses(580,420,6,2,50)+rect(560,400,500,14,C['coral'])
room('solstice-room-sea-view','Illustration: sea view room with bed and large window',v_sea())
room('solstice-room-garden','Illustration: garden room with bed and olive trees outside',v_garden())
room('solstice-room-terrace-suite','Illustration: terrace suite with bed and village view',v_terrace())
# amenity pool 3:2 and dining 3:2
def pool():
    W,H=1200,800
    b=full(W,H,'sk')+rect(0,380,W,420,C['sand'])+rect(120,470,960,230,C['lo'],36)+rect(140,490,920,190,'#9FDDEB',26)
    for i in range(5): b+=path(f'M{200+i*170},{560+(i%2)*40} q40,-16 80,0',"none",'stroke="#FFF" stroke-width="5" stroke-linecap="round" opacity="0.8"')
    b+=palm(80,420,300,0.2)+palm(1130,430,340,-0.2)
    for x in (260,520,800): b+=rect(x,720,170,26,C['coral'],10)
    return wrap(W,H,'Illustration: sunlit hotel pool with loungers',b,sky())
files['solstice-amenity-pool']=pool()
def dining():
    W,H=1200,800
    b=rect(0,0,W,H,C['sand'])+rect(0,0,W,300,C['wall'])+path('M0,300 H1200',"none",f'stroke="{C["shade"]}" stroke-width="10"')
    b+=rect(120,330,960,320,C['terra'],24)+rect(140,350,920,280,'#F2C9A0',18)
    b+=circ(330,490,120,C['wall'])+circ(330,490,88,C['coral'])+circ(300,470,26,C['sun'])+circ(360,500,22,C['olive'])+circ(320,520,20,'#FFF')
    b+=circ(640,480,100,C['wall'])+circ(640,480,70,C['teal'])+circ(620,470,24,C['sun'])+circ(666,498,20,C['coral'])
    b+=circ(940,500,90,C['wall'])+circ(940,500,62,C['sun'])+circ(930,490,22,C['coral'])
    b+=rect(520,560,20,70,C['ink'],6)+rect(1020,360,36,120,C['lo'],10)
    b+=palm(1100,300,220,-0.3)
    return wrap(W,H,'Illustration: breakfast table with colourful dishes',b)
files['solstice-amenity-dining']=dining()
# travel moments 3:2
def moment_boat():
    W,H=1200,800
    b=full(W,H,'sk')+sun(900,230,80)+rect(0,380,W,420,'url(#sea)')+wave(W,430,10,'#4F9FC6')+wave(W,560,14,C['ocean'],50)+boat(520,640,1.6)+gulls([(200,160,30),(280,120,24)])
    return wrap(W,H,'Illustration: sailing excursion on open water',b,sky()+grad('sea','#8FD0E2',C['ocean']))
files['solstice-moment-sailing']=moment_boat()
def moment_trail():
    W,H=1200,800
    b=full(W,H,'sk')+sun(200,200,70)+poly([(0,560),(380,220),(700,520),(900,340),(1200,600),(1200,800),(0,800)],'#9BB5C9')+path('M0,640 Q600,520 1200,660 V800 H0Z',C['olive'])+path('M300,800 Q520,640 900,560',"none",f'stroke="{C["sand"]}" stroke-width="46" stroke-linecap="round"')
    for x,y,h in [(120,700,200),(1050,700,230),(980,740,150)]: b+=cedar(x,y,h)
    b+=circ(700,600,14,C['ink'])+rect(692,610,16,40,C['coral'],6)+rect(682,616,8,28,C['ink'],4)
    return wrap(W,H,'Illustration: hiker on a mountain trail',b,sky('sk','#A9D4EA','#FFEFD2'))
files['solstice-moment-trail']=moment_trail()
def moment_market():
    W,H=1200,800
    b=rect(0,0,W,H,C['sky1'])+rect(0,560,W,240,C['dsand'])
    for i,(x,c) in enumerate([(80,C['coral']),(440,C['teal']),(800,C['sun'])]):
        b+=path(f'M{x},260 h320 l30,90 h-380 Z',c)+''.join(rect(x+j*60,260,30,90,'#FFF',0,'opacity="0.35"') for j in range(0,5))+rect(x+10,350,12,230,C['ink'])+rect(x+338,350,12,230,C['ink'])+rect(x,500,360,80,C['terra'],8)
        for k in range(5): b+=circ(x+50+k*62,490,28,[C['coral'],C['sun'],C['olive'],C['teal'],C['pink']][(k+i)%5])
    return wrap(W,H,'Illustration: colourful market stalls with awnings and produce',b)
files['solstice-moment-market']=moment_market()
# map graphic 16:9 shapes only
def mapg():
    W,H=1600,900
    b=rect(0,0,W,H,'#CDE9F0')
    b+=path('M-20,-20 H1000 Q1100,200 900,380 Q760,520 820,700 Q860,860 700,940 H-20 Z',C['sand'])+path('M900,380 Q1100,300 1300,420 Q1500,520 1620,460 V940 H700 Q860,860 820,700 Q760,520 900,380 Z','#E9E3C8')
    b+=path('M120,820 Q500,520 760,400 T1180,380',"none",f'stroke="#FFF" stroke-width="22" stroke-linecap="round"')+path('M200,120 Q420,360 760,400',"none",f'stroke="#FFF" stroke-width="16" stroke-linecap="round"')
    b+=rect(260,200,260,160,'#BFD99A',30)+rect(1180,600,260,200,'#BFD99A',40)+circ(1300,200,90,C['lo'])
    for x,y,c in [(760,400,C['coral']),(420,300,C['teal']),(1180,380,C['sun']),(300,700,C['ocean']),(1260,690,C['olive'])]:
        b+=f'<g transform="translate({x},{y})">'+path('M0,0 q-34,-46 -34,-70 a34,34 0 1 1 68,0 q0,24 -34,70 Z',c)+circ(0,-70,12,'#FFF')+'</g>'
    return wrap(W,H,'Illustration: designed coastal map with five location pins and no text',b)
files['solstice-map-graphic']=mapg()
# confirmation 1:1
def conf():
    W=H=600
    b=full(W,H,'sk')+sun(430,200,70)+rect(0,360,W,240,'url(#sea)')+wave(W,400,8,'#4F9FC6')+wave(W,480,12,C['ocean'],20)+boat(250,470,0.8)+circ(120,520,44,C['teal'])+path('M98,520 l16,18 l32,-38',"none",'stroke="#FFF" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"')
    return wrap(W,H,'Illustration: calm sea with sailboat and check mark for a booking confirmation',b,sky()+grad('sea','#8FD0E2',C['ocean']))
files['solstice-confirmation-thumb']=conf()
for k,v in files.items():
    open(os.path.join(OUT,k+'.svg'),'w').write(v)
print(len(files))
