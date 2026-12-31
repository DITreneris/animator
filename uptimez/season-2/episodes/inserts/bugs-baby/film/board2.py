import paths
import os,sys,importlib.util
exec(open(BB+'board.py').read().split("P=[(p1")[0].replace("import kit,kevin_v3,rush_v3,robot_mf\n","import kit,kevin_v3,rush_v3,robot_mf,pt_room\n"))
def modat(n,p):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
DOOR=modat('props_door',R+'uptimez/season-2/ruby-tv/04-door/props_door.py')
src=open(UPZ+'src/fs_set.py').read(); a=src.index('def plaster('); ns=dict(math=math,INK=kit.INK); exec(src[a:src.index('PSTATE',a)],ns); plaster=ns['plaster']
sh=lambda c,x,y,s,r=0:(c.save(),c.translate(x,y),c.rotate(r),BL.shades_local(c,s),c.restore())
def beam(c,x0,x1,y1,w):
    g=cairo.LinearGradient(0,0,0,y1); g.add_color_stop_rgba(0,1,.95,.7,.62); g.add_color_stop_rgba(1,1,.95,.7,.10); c.move_to(x0-25,0); c.line_to(x0+25,0); c.line_to(x1+w,y1); c.line_to(x1-w,y1); c.close_path(); c.set_source(g); c.fill()
def roll(c,x,y,L,Rr,rot=0):   # a rolled receipt, on its side
    c.save(); c.translate(x,y); c.rotate(rot); SC.rr(c,-L/2,-Rr,L,2*Rr,34); c.set_source_rgb(1,1,.97); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(12); c.stroke()
    ell=lambda r:(c.save(),c.translate(L/2-10,0),c.scale(.42,1),c.new_sub_path(),c.arc(0,0,r,0,6.3),c.restore())
    ell(Rr); c.set_source_rgb(.90,.89,.83); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke()
    for q in (.72,.46,.2): ell(Rr*q); c.set_line_width(6); c.stroke()
    SC.text(c,'BILL',-35,0,Rr*1.05,(.85,.12,.15)); c.restore()
MIC=cell('don_gemini/library_v1/don_library_F_leisure.png',2,2,inset=3)
def p1(c):
    bg(c,1.7,762,760)
    def who(c):
        put(c,MIC,560,1395,1050,rot=.06); [chain(c,548,1000+q*34,2.0+q*.35) for q in range(3)]; loc(c,558,570,2.1,BL.shades_local)
    carcar(c,470,1690,2.5,who); flyb(c,395,668,125,lid=.15,look=(1,-.6))
def p2(c):   # the sign read whole once; a spotlight for "light"
    bg(c,1.7,762,935); beam(c,250,430,1500,430)
    carcar(c,430,1760,2.2,lambda c:(put(c,RAIN,430,1500,900),sh(c,415,913,1.8)))
    for x,y,r,k in((760,1010,-.9,1.0),(830,900,-.7,.85),(865,800,-.5,.7),(880,720,-.3,.55),(120,700,.4,1.1),(300,640,-.2,1.1),(560,680,.3,1.1),(80,1000,.8,1.1)): PR.bill(c,x,y,k,r)
def p4(c):   # one read: car, 2027, three faces apart
    bg(c,1.7,762,565); firework(c,150,230,110,COL[1]); firework(c,950,210,100,COL[2]); confetti(c,34,8); SC.text(c,'2027',540,400,300,COL[0],stroke=26)
    def who(c):
        rig(c,lambda k:(robot_mf.robot(k,488,715,.95,'serve',badge=False,talk=.8),kevin_v3.kevin(k,388,715,.98,'stand')))
        put(c,RAIN,400,1310,800); sh(c,386,787,1.62)
    c.save(); c.translate(470,1540); c.rotate(-.12); c.translate(-470,-1540); carcar(c,470,1600,1.8,who); c.restore()
def p5(c):
    def f(k):
        c=k.c; k.c.save(); pt_room.view(c,790,322,3.7)
        def mx(k): kit.person(k,'MAX',790,pt_room.BACK,.5,pose='type')
        pt_room.room(k,behind=[mx],on_desk=[lambda k:pt_room.laptop_back(k,790,pt_room.LAPTOP[1]+6,46)]); k.c.restore()
    old=dict(sys.modules); sys.modules.update({n:m for n,m in UZ.items() if 'uptimez/src' in str(getattr(m,'__file__',''))}); sys.path.insert(0,R+'uptimez/src')
    try: rig(c,f)
    finally: sys.path.pop(0); sys.modules.update(old)
    c.save(); c.rectangle(0,0,W,H); c.set_operator(cairo.OPERATOR_MULTIPLY); c.set_source_rgb(.68,.70,.90); c.fill(); c.restore()
    g=cairo.RadialGradient(540,900,40,540,900,430); g.add_color_stop_rgba(0,.75,.95,1,.22); g.add_color_stop_rgba(1,.75,.95,1,0); c.set_source(g); c.paint()
    c.save(); c.translate(545,HATY); c.rotate(.12); DOOR.hat(c,125,165); c.restore()
HATY=560
def p8(c):
    bg(c,2.6,850,371); beam(c,540,540,1700,520); r=random.Random(4)
    for i in range(20):
        row=i//4; big=150+row*24; flyb(c,150+(i%4)*250+(row%2)*30,345+row*205,big,lid=1,mouth=11,arm='up',wing_a=-1.0)
def p9(c):
    SC.CASINO_STATE[0]='777'; SC.casino_insert(c); M=SC.MACH; cx=(M['x0']+M['x1'])/2
    for i in range(3):
        x=cx+(i-1)*230; c.rectangle(x-85,610,170,225); c.set_source_rgb(*SC.CREAM); c.fill(); flyb(c,x,715,165,lid=.3)
    for i,(x,y,w,ro) in enumerate(((430,1440,170,.3),(590,1450,170,-.2),(330,1560,200,-.4),(500,1570,210,.1),(680,1560,200,.4),(220,1690,230,.2),(420,1720,240,-.2),(640,1710,240,.2),(840,1690,230,-.3))): flyb(c,x,y,w,lid=.1 if i%2 else .45,rot=ro)
def p10(c):  # every plaster is one more line on the bill
    bg(c,1.7,762,800)
    rig(c,lambda k:robot_mf.robot(k,395,800,1.7,'serve',side=-1,badge=False)); put(c,CALC,270,1400,860)
    flyb(c,560,1080,250,lid=.0,look=(0,.2)); plaster(c,562,1062,3.4,-.45)
    c.move_to(330,1290); c.curve_to(470,1230,560,1330,600,1430); c.line_to(1080,1840); c.line_to(1080,1920); c.line_to(430,1920); c.curve_to(420,1650,300,1500,330,1290); c.close_path(); c.set_source_rgb(1,1,.97); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(8); c.stroke()
    for i in range(7): plaster(c,455+i*28,1390+i*72,1.35,.25); c.set_source_rgb(.55,.55,.6); c.set_line_width(10); c.move_to(505+i*30,1400+i*72); c.line_to(560+i*55,1420+i*72); c.stroke()
def p11(c):
    bg(c,1.7,762,760)
    c.save(); c.translate(470,1690); c.scale(1.06,.66); c.translate(-470,-1690); CAR.back(c,470,1690,2.5); c.restore()
    c.save(); c.translate(560,1480); c.scale(1.12,.70); put(c,MIC,0,60,1000); [chain(c,-12,-330+q*36,2+q*.35) for q in range(3)]; c.restore()
    sh(c,890,400,1.7,.6)
    c.save(); c.translate(470,1690); c.scale(1.06,.66); c.translate(-470,-1690); CAR.front(c,470,1690,2.5); c.restore()
    roll(c,520,720,820,205,-.05)
    for x0,y0,x1,y1 in((90,1010,40,950),(960,1010,1020,960),(70,1120,10,1120),(1000,1120,1060,1120)): c.set_source_rgb(1,.85,.25); c.set_line_width(14); c.set_line_cap(1); c.move_to(x0,y0); c.line_to(x1,y1); c.stroke()
P=[(p1,'1','0:00','"Fighting bugs till the sunrise"'),(p2,'2','0:02','"with your money and a light"'),(p3,'3','0:04','"Put your hands up high"'),(p4,'4','0:07','DROP: "Bugs, bugs, baby"'),(p5,'5','0:10','"Developers know how to party"'),(p6,'6','0:13','"Bugs, bugs, baby"'),(p7,'7','0:15','"Fix one…"'),(p8,'8','0:16','"…now there\'s twenty"'),(p9,'9','0:20','"Developers know how to party"'),(p10,'10','0:23','"Patch it, ship it, keep it moving"'),(p11,'11','0:25','"Don\'t let that bill get heavy"')]
os.chdir(BB)
exec("if True:\n"+open('board.py').read().split("os.chdir(BB)\n")[1].replace("'board.png'","'Bugs_Baby_storyboard_v2.png'").replace("panels","panels2"))
