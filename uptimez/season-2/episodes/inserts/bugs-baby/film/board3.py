import paths
src=open(BB+'board2.py').read(); exec(src.split("\nP=[(p1")[0])
import cv2,json
os.chdir(BB); FL=LIB+'don_gemini/library_v2/faces/cut/'; META=json.load(open(FL+'faces.json'))
def faced(cellim,no,only=None):
    a=np.array(cellim); h,w=a.shape[:2]; wh=((a[...,:3].min(2)>238)&(a[...,3]>200)).astype(np.uint8); wh[int(h*.42):]=0
    n,l,s,ce=cv2.connectedComponentsWithStats(wh); c=[(s[i][4],ce[i]) for i in range(1,n) if .6<s[i][2]/s[i][3]<1.6 and 60<s[i][4]<500]; pr=[(abs((a[1][0]+b[1][0])/2-w*.5)+3*abs(a[1][1]-b[1][1])+.1*abs(a[0]-b[0]),a,b) for i,a in enumerate(c) for b in c[i+1:] if 25<abs(a[1][0]-b[1][0])<60]; c=list(min(pr,key=lambda q:q[0])[1:])
    (x1,y1),(x2,y2)=[q[1] for q in c]; ex,ey=(x1+x2)/2,(y1+y2)/2; d=abs(x1-x2)
    m=np.zeros((h,w),np.uint8); 
    for x,y in((x1,y1),(x2,y2)): cv2.circle(m,(int(x),int(y)),int(d*.36),255,-1)
    cv2.rectangle(m,(int(ex-d*.46),int(ey+d*.66)),(int(ex+d*.46),int(ey+d*.98)),255,-1)
    rgb=cv2.inpaint(a[...,:3].copy(),m,4,cv2.INPAINT_TELEA); b=np.dstack([rgb,a[...,3]]); im=Image.fromarray(b).resize((w*4,h*4),Image.LANCZOS)
    f=Image.open(FL+'%d.png'%no).convert('RGBA'); bx=META[str(no)]['box']; k=d*4*2.62/bx['w']
    f=f.resize((int(f.width*k),int(f.height*k)),Image.LANCZOS); im.alpha_composite(f,(int(ex*4-bx['cx']*k),int((ey+d*.10)*4-bx['cy']*k))); return im
RAIN2=cell('don_gemini/library_v1/don_library_E_ceo.png',2,3,top=42)     # Don only: the loose notes dropped
def road(c,y=1520):
    c.rectangle(0,y,W,H-y); c.set_source_rgb(.20,.22,.36); c.fill(); c.rectangle(0,y-26,W,30); c.set_source_rgb(.47,.49,.66); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(7); c.stroke()
    for i in range(3): c.rectangle(60+i*400,1800,200,22); c.set_source_rgb(.62,.64,.78); c.fill()
def shade(c,x,y,w,a=.45): c.save(); c.translate(x,y); c.scale(w,w*.07); c.arc(0,0,1,0,6.3); c.restore(); c.set_source_rgba(0,0,0,a); c.fill()
def mic(c,x,y,s,rot):   # the library microphone's shape, for the bug's paws
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.set_line_width(7)
    c.move_to(-15,30); c.line_to(15,30); c.line_to(9,150); c.line_to(-9,150); c.close_path(); c.set_source_rgb(.25,.24,.25); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke()
    c.arc(0,0,34,0,6.3); c.set_source_rgb(.42,.40,.41); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke(); c.restore()
def lines(c,L):
    for x0,y0,x1,y1 in L: c.set_source_rgb(1,.85,.25); c.set_line_width(14); c.set_line_cap(1); c.move_to(x0,y0); c.line_to(x1,y1); c.stroke()
def p1(c):
    bg(c,1.7,762,760); road(c); shade(c,470,1700,620)
    carcar(c,470,1690,2.5,lambda c:(put(c,faced(MIC,93),700,1395,1050,rot=.10),[chain(c,680,1010+q*36,2.0+q*.35) for q in range(2)]))
    flyb(c,300,800,560,lid=.1,look=(1,-.1),rot=-.22,wing_a=-.9); lines(c,((90,470,40,420),(300,420,300,350),(500,450,540,390)))
def p2(c):
    bg(c,1.7,762,935); road(c,1610); shade(c,430,1770,560)
    carcar(c,400,1760,2.2,lambda c:(put(c,faced(RAIN2,77),380,1500,900),sh(c,365,913,1.8)))
    for i,(x,y,k,r) in enumerate(((800,1330,1.25,-.4),(900,1215,1.1,.5),(800,1110,.95,-.5),(850,1010,.8,.4),(770,925,.65,-.5),(775,850,.5,.3),(735,790,.38,-.2))): PR.bill(c,x,y,k,r)
def trio3(c,s,by):
    rig(c,lambda k:(robot_mf.robot(k,98,by+6,s*.98,'serve',badge=False,talk=.8,side=-1),rush_v3.rush(k,408,by-6,s*.96,'shock','smug'),kevin_v3.kevin(k,252,by+22,s,'stand')))
def p3(c):
    bg(c,1.7,762,800); road(c,1440); [shade(c,x,1585,120) for x in(196,810)]; shade(c,504,1625,130); trio3(c,1.36,790)
def p4(c):
    bg(c,1.7,762,565); road(c,1560); shade(c,470,1720,520,.35); firework(c,150,230,110,COL[1]); firework(c,950,210,100,COL[2]); confetti(c,24,8); SC.text(c,'2027',540,400,300,COL[0],stroke=26)
    def who(c):
        rig(c,lambda k:(robot_mf.robot(k,494,715,.95,'serve',badge=False,talk=.8),kevin_v3.kevin(k,392,715,.98,'stand'))); put(c,faced(RAIN2,77),400,1310,800); sh(c,386,787,1.62)
    c.save(); c.translate(470,1470); c.rotate(-.12); c.translate(-470,-1540); carcar(c,470,1600,1.8,who); c.restore(); lines(c,((120,1620,90,1680),(800,1520,850,1580),(500,1600,500,1670)))
def p5(c):
    def f(k):
        k.c.save(); pt_room.view(c,790,306,4.7)
        pt_room.room(k,behind=[lambda k:kit.person(k,'MAX',790,pt_room.BACK,.5,pose='type')],on_desk=[lambda k:pt_room.laptop_back(k,790,pt_room.LAPTOP[1]+8,44)]); k.c.restore()
    old=dict(sys.modules); sys.modules.update({n:m for n,m in UZ.items() if 'uptimez/src' in str(getattr(m,'__file__',''))}); sys.path.insert(0,R+'uptimez/src')
    try: rig(c,f)
    finally: sys.path.pop(0); sys.modules.update(old)
    c.save(); c.rectangle(0,0,W,H); c.set_operator(cairo.OPERATOR_MULTIPLY); c.set_source_rgb(.70,.72,.92); c.fill(); c.restore()
    g=cairo.RadialGradient(540,1060,40,540,1060,520); g.add_color_stop_rgba(0,.75,.95,1,.2); g.add_color_stop_rgba(1,.75,.95,1,0); c.set_source(g); c.paint()
    c.save(); c.translate(552,HAT5); c.rotate(.12); DOOR.hat(c,160,210); c.restore()
HAT5=560
def p6(c):   # the bass shakes Kevin's skull off; the hands never let go of FINAL (3)
    bg(c,2.0,800,760); s=2.2; by=1010; old=kevin_v3.skull; kevin_v3.skull=lambda *a,**k:None
    try: rig(c,lambda k:kevin_v3.kevin(k,250,by,s,'stand',final_size=17))
    finally: kevin_v3.skull=old
    fy=by+(-108-122+68)*s
    rig(c,lambda k:(k.c.save(),k.c.translate(338,fy-160),k.c.rotate(.42),old(k,0,0,s*.92,70),k.c.restore()))
    lines(c,((400,900,380,820),(310,940,250,870),(950,760,1010,710),(700,720,700,640)))
def p7(c):   # his kind of fixing: a banknote on the bug
    bg(c,2.3,790,820); CAR.car3(c,300,1960,3.6,with_driver=False)
    put(c,faced(CASH,97),610,1400,1300); flyb(c,300,1300,470,lid=.1,look=(.5,-1)); PR.bill(c,300,1245,2.5,-.10); lines(c,((90,1080,50,1020),(300,1040,300,970),(490,1080,530,1030)))
def p8(c):   # 1, 2, 4, 8, 20 on the beat: the last frame of the burst
    bg(c,2.6,850,371); r=random.Random(11); L=[]
    for i in range(20): a=i*2.4; d=40+118*math.sqrt(i); L.append((540+d*math.cos(a)*.86,720+d*math.sin(a)*.92,150+i*9.5,i))
    for x,y,w,i in sorted(L,key=lambda q:q[2]): flyb(c,min(max(x,110),965),y,w,lid=1,mouth=11,arm='up',wing_a=-1.0,rot=r.uniform(-.35,.35))
def p9(c):
    SC.CASINO_STATE[0]='777'; SC.CASINO_COUNTER[0]=' '; SC.casino_insert(c); M=SC.MACH; cx=(M['x0']+M['x1'])/2
    SC.text(c,'-$1,000,000',cx,978,80,(1,.32,.30))
    for i in range(3): x=cx+(i-1)*230; c.rectangle(x-85,610,170,225); c.set_source_rgb(*SC.CREAM); c.fill(); flyb(c,x,715,165,lid=.3)
    for x,y,w,ro in((430,1430,200,.3),(620,1420,210,-.3),(270,1630,330,-.25),(760,1620,340,.25),(515,1700,390,0)): flyb(c,x,y,w,lid=.1,rot=ro)
def p10(c):  # one button, one endless receipt; the total is readable
    bg(c,2.0,800,760); road(c,1560)
    rig(c,lambda k:robot_mf.robot(k,395,800,1.55,'stand',badge=False)); put(c,CALC,245,1560,960)
    pts=[(700,1190),(880,1190),(900,1420),(840,1600),(1000,1920),(470,1920),(650,1600),(720,1420)]
    c.move_to(*pts[0]); c.line_to(*pts[1]); c.curve_to(920,1450,860,1560,1010,1920); c.line_to(480,1920); c.curve_to(560,1640,700,1520,700,1190); c.close_path(); c.set_source_rgb(1,1,.97); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(9); c.stroke()
    SC.rr(c,680,1165,220,34,14); c.set_source_rgb(.2,.2,.25); c.fill()
    SC.text(c,'TOTAL',760,1650,74,kit.INK); SC.text(c,'$1,000,000',748,1745,66,(.85,.12,.15))
def p11(c):
    bg(c,1.7,762,760); road(c); shade(c,470,1700,680,.6)
    sq=lambda c,f:(c.save(),c.translate(470,1690),c.scale(1.12,.50),c.translate(-470,-1690),f(c,470,1690,2.5),c.restore())
    sq(c,CAR.back)
    c.save(); c.translate(590,1500); c.scale(1.16,.60); put(c,faced(RAIN2,57),0,40,1000); [chain(c,-8,-330+q*36,2+q*.35) for q in range(2)]; c.restore()
    sq(c,CAR.front); roll(c,560,860,860,225,-.05); sh(c,900,430,1.7,.6)
    lines(c,((80,1120,20,1080),(80,1210,10,1220),(1020,1110,1070,1070),(1020,1210,1075,1220)))
    flyb(c,230,1500,430,lid=1,mouth=13,rot=-.08,wing_a=-1.0,arm='wide'); mic(c,300,1590,1.9,.35)
P=[(globals()['p%d'%i],str(i),t,w) for i,t,w in((1,'0:00','"Fighting bugs till the sunrise"'),(2,'0:02','"with your money and a light"'),(3,'0:04','"Put your hands up high"'),(4,'0:07','DROP: "Bugs, bugs, baby"'),(5,'0:10','"Developers know how to party"'),(6,'0:13','"Bugs, bugs, baby"'),(7,'0:15','"Fix one…"'),(8,'0:16','"…now there\'s twenty"'),(9,'0:20','"Developers know how to party"'),(10,'0:23','"Patch it, ship it, keep it moving"'),(11,'0:25','"Don\'t let that bill get heavy"'))]
exec("if True:\n"+open('board.py').read().split("os.chdir(BB)\n")[1].replace("'board.png'","'Bugs_Baby_storyboard_v3.png'").replace("panels","panels3"))
