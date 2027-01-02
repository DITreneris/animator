"""The house as a 5 x 5 matrix: rope | three windows | lift, five floors. up: Filipe rides up; down: he falls past the same people.   python3 namas5x5_v3.py"""
import sys; sys.path.insert(0,"/home/claude/ag/heist/ep4"); sys.argv=["x"]
import kadrai_v2 as K; from lib4 import *; import lib4
N="/home/claude/ag/heist/namas/"; Z=2; OW,OH=1080*Z,1920*Z; IN=N+"B/interjerai/"; PK=N+"B/picks/"
CX=[228,412,596]; RY=[195,415,635,855,1075]; WW,WH=170,185; RX=112; LX,LW=784,150
def cv(fn,w=OW,h=OH,s=Z):
    f=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(f); c.scale(s,s); c.set_line_join(1); c.set_line_cap(1); fn(c); f.flush(); return np.ndarray((h,w,4),np.uint8,f.get_data()).astype(np.float32).copy()
def over(im,a): return im*(1-a[...,3:]/255)+a[...,:3]
def paint(im,fn,s=Z): return over(im,cv(fn,im.shape[1],im.shape[0],s))
def stick(im,p,k,px,py,x,y,rot=0,flip=False):
    """cut-out p: its point px,py lands on x,y (all in the picture's own 1080 units times Z)"""
    if flip: p=p[:,::-1]; px=p.shape[1]-px
    k*=Z; f=1.
    if k>1.3: p=up(p.copy(),k); f,k=k,1.
    M=cv2.getRotationMatrix2D((px*f,py*f),rot,k); M[0,2]+=x*Z-px*f; M[1,2]+=y*Z-py*f; w=cv2.warpAffine(p,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR); return im*(1-w[...,3:])+w[...,:3]
@once
def rgba(f): a=cv2.imread(f,-1).astype(np.float32); return prem(a[...,:3],a[...,3]/255)
@once
def flat(f,hole=900,thr=20): return flat_cut(cv2.imread(f)[...,:3],hole,thr)
@once
def don():
    im=cv2.imread(N+"D/don_D_basic.png"); q=im.shape[0]/4; a=im[int(3*q)+5:int(4*q)-4,int(q)+5:int(2*q)-4].copy(); g=(a.min(2)>185)&(np.abs(a.max(2).astype(int)-a.min(2))<22); k,l,s,c=cv2.connectedComponentsWithStats(g.astype(np.uint8))
    return flat_cut(a,260,20)
@once
def boy():
    """the son with his pad, off the sofa: what is yellow, skin, hair, teal or black in one piece"""
    a=cv2.imread(PK+"sunus_zaidzia.png")[...,:3]; h,w=a.shape[:2]; m=np.full((h,w),cv2.GC_BGD,np.uint8); cv2.fillPoly(m,[np.int32([(330,690),(318,600),(345,540),(400,505),(345,440),(338,330),(345,250),(400,170),(450,110),(560,85),(640,110),(700,200),(718,330),(710,440),(640,505),(700,540),(719,640),(719,725),(330,725)])],cv2.GC_PR_FGD); cv2.ellipse(m,(530,340),(120,140),0,0,360,cv2.GC_FGD,-1); cv2.rectangle(m,(430,560),(640,700),cv2.GC_FGD,-1)
    b,f=np.zeros((1,65)),np.zeros((1,65)); cv2.grabCut(a,m,None,b,f,6,cv2.GC_INIT_WITH_MASK); g=((m==1)|(m==3)).astype(np.uint8); g[722:]=0; n,l,s,c=cv2.connectedComponentsWithStats(g); g=(l==1+s[1:,4].argmax()).astype(np.uint8); return prem(a,cv2.GaussianBlur(cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),1.))
def room(im,src,i,j,x,y,s,tone=(1,1,1)):
    """a square of a painted room behind window i,j"""
    a=cv2.imread(src) if isinstance(src,str) else src; h=int(s*WH/WW); a=a[y:y+h,x:x+s]; X,Y=CX[i]*Z,RY[j]*Z; im[Y:Y+WH*Z,X:X+WW*Z]=cv2.resize(a,(WW*Z,WH*Z),interpolation=cv2.INTER_AREA if s>WW*Z else cv2.INTER_CUBIC).astype(np.float32)*np.float32(tone); return im
@once
def robot():
    a=cv2.imread(PK+"robotas_lange.png")[...,:3]; z=1449/480; m=np.zeros(a.shape[:2],np.uint8); pl=lambda P: cv2.fillPoly(m,[np.int32([(x*z,y*z) for x,y in P])],1)
    cv2.circle(m,(int(208*z),int(41*z)),int(21*z),1,-1); pl([(202,58),(214,58),(214,98),(202,98)]); cv2.ellipse(m,(int(209*z),int(231*z)),(int(161*z),int(139*z)),0,0,360,1,-1); pl([(176,362),(242,362),(242,450),(176,450)]); pl([(88,485),(140,434),(272,429),(342,485),(364,590),(347,699),(73,699),(55,600)]); pl([(20,699),(38,492),(62,478),(93,500),(72,699)]); pl([(326,495),(350,480),(380,500),(420,605),(479,638),(479,682),(385,642),(330,520)])
    return prem(a,cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5))
WALL_=(.376,.455,.588); WOOD=(.33,.19,.13)
DESK=[(0,803),(950,803),(997,860),(997,997),(0,997)]; TABLE=[(300,755),(750,755),(775,822),(290,822)]; VDESK=[(0,815),(997,815),(997,997),(0,997)]
ARM=[(168,760),(300,800),(560,760),(620,820),(620,997),(168,997)]; SCR=(366,588,584,774)
def screen(im,tv):
    x0,y0=at(2,3,SCR[0],SCR[1]); x1,y1=at(2,3,SCR[2],SCR[3]); X,Y,W,H=[int(round(v*Z)) for v in (x0,y0,x1-x0,y1-y0)]; t=cv2.resize(tv,(W,H),interpolation=cv2.INTER_AREA)
    m=cv(lambda c:(c.move_to(8,2),c.curve_to(W*.3,-2,W*.7,-2,W-8,2),c.curve_to(W+1,2,W,8,W,14),c.line_to(W,H-12),c.curve_to(W,H,W-4,H,W-10,H),c.line_to(10,H),c.curve_to(0,H,0,H-4,0,H-12),c.line_to(0,12),c.curve_to(0,4,2,2,8,2),c.set_source_rgb(1,1,1),c.fill()),W,H,1)[...,3:]/255
    im[Y:Y+H,X:X+W]=im[Y:Y+H,X:X+W]*(1-m)+t*m; return im
def table(c,i,y,d=26): c.rectangle(CX[i]-6,y-d,WW+12,d+14); fill(c,WOOD,4); c.rectangle(CX[i]-6,y-d-6,WW+12,10); fill(c,(.55,.32,.19),4)
G=N+"G/kambariai/"
ROOMS={(0,0):("5B",150,322,620),(1,0):("5C",0,322,620),(2,0):("5D",250,215,560),
       (0,1):("4B",150,235,700),(1,1):("4D",0,400,500),(2,1):("4C",357,235,640),
       (0,2):("3C",190,200,620),(1,2):("3B",120,75,760),(2,2):("3D",297,235,700),
       (0,3):("2D",0,322,620),(1,3):("2B",60,420,530),(2,3):("2C",310,450,380),(0,4):("1C",360,235,637)}
def new(im,i,j): n,x,y,q=ROOMS[i,j]; return room(im,G+n+".png",i,j,x,y,q)
def at(i,j,px,py): n,x,y,q=ROOMS[i,j]; k=WW/q; return CX[i]+(px-x)*k,RY[j]+(py-y)*k
def near(im,i,j,poly):
    """what stands in front of the person: a piece of the room (its own picture's points) laid over him again"""
    f=new(np.zeros_like(im),i,j); m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([[v*Z for v in at(i,j,*p)] for p in poly])],1,cv2.LINE_AA); w=np.zeros_like(m); w[RY[j]*Z:(RY[j]+WH)*Z,CX[i]*Z:(CX[i]+WW)*Z]=1; a=cv2.GaussianBlur((m*w).astype(np.float32),(0,0),.8)[...,None]; return im*(1-a)+f*a
SASH=[(.20,.17,.22),(.55,.36,.22),(.78,.55,.24),(.50,.32,.20),(.93,.95,.96)]; GLOW=[(.96,.62,.24),(.62,.42,.72),(.62,.36,.18),(.60,.64,.42),(.80,.92,.88)]
def side(c):
    """the side windows, seen from the street: one open sash, a lit edge and a sill sticking out of the left wall on every floor"""
    for j in range(5):
        y,y2=RY[j]+14,b_(j)-14; c.rectangle(203,y,11,y2-y); fill(c,GLOW[j],4)
        c.move_to(204,y+2); c.line_to(150,y+12); c.line_to(150,y2-4); c.line_to(204,y2-8); c.close_path(); c.move_to(194,y+14); c.line_to(194,y2-18); c.line_to(160,y2-15); c.line_to(160,y+21); c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fill(c,SASH[j],4); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        c.move_to(194,y+14); c.line_to(194,y2-18); c.line_to(160,y2-15); c.line_to(160,y+21); c.close_path(); c.set_source_rgba(.62,.78,.92,.38); c.fill()
        c.move_to(188,y+40); c.line_to(166,y+72); c.move_to(188,y+54); c.line_to(174,y+75); c.set_source_rgba(1,1,1,.45); c.set_line_width(4); c.stroke()
        if j==1: c.move_to(212,y+2); c.curve_to(196,y+30,186,y+70,178,y2-22); c.curve_to(190,y2-16,202,y2-18,212,y2-12); c.close_path(); fill(c,(.74,.24,.24),4); c.move_to(208,y+30); c.curve_to(202,y+70,198,y2-50,196,y2-22); c.set_source_rgb(.50,.13,.15); c.set_line_width(3); c.stroke()
        c.rectangle(168,y2-2,48,11); fill(c,(.50,.58,.72),4)
b_=lambda j:RY[j]+WH
def through(im,im2,i,j):
    """im2 is im with something reaching out: keep it inside window i,j and outside the left wall, hidden behind the wall between them"""
    m=np.zeros(im.shape[:2]+(1,),np.float32); m[(RY[j]+4)*Z:(b_(j)-4)*Z,(CX[i]+4)*Z:(CX[i]+WW-4)*Z]=1; m[(RY[j]+80)*Z:(b_(j)+70)*Z,:208*Z]=1; return im*(1-m)+im2*m
def house(way="up",at_=2,fy=590,bag_y=800):
    """way up: the cabin is at floor at_ (0 the top, 4 the ground); way down: he is at fy in the rope's column"""
    up_=way=="up"; b=lambda j:RY[j]+WH; im=np.zeros((OH,OW,3),np.float32); im[:]=(104,52,24)
    def sky(c):
        for x,y,w,h in ((-20,760,90,900),(66,900,150,800),(950,300,160,1300)): c.rectangle(x,y,w,h); fill(c,(.10,.16,.30),0)
        c.set_source_rgb(.96,.70,.28)
        for x,y in ((20,820),(20,900),(90,960),(130,1040),(90,1120),(170,980),(24,1060),(985,380),(1030,380),(985,520),(1030,660),(985,860),(1030,1000)): c.rectangle(x,y,16,24); c.fill()
        c.arc(60,120,34,0,7); fill(c,(.97,.90,.62),0); c.rectangle(-10,1290,1100,640); fill(c,(.20,.23,.34),0); c.rectangle(-10,1276,1100,76); fill(c,(.42,.43,.52),5); c.set_source_rgb(.62,.62,.72)
        for x in (40,330,620,910): c.rectangle(x,1560,170,12); c.fill()
        c.rectangle(208,128,748,1157); fill(c,WALL_,8); c.rectangle(194,102,776,34); fill(c,(.44,.52,.66),7); c.rectangle(LX-6,66,LW+12,40); fill(c,(.30,.37,.50),7)
        for y in RY[1:]: c.rectangle(208,y-24,LX-216,9); fill(c,(.30,.37,.50),3)
    im=paint(im,sky); wall_=im.copy(); glass=np.zeros((OH,OW,1),np.float32)
    for i in range(3):
        for j in range(5): glass[RY[j]*Z:(RY[j]+WH)*Z,CX[i]*Z:(CX[i]+WW)*Z]=1
    glass[RY[4]*Z:(RY[4]+WH)*Z,CX[2]*Z:]=0
    # V UPTIMEZ: Pam, Don with her coffee, the robot
    for k in ROOMS: im=new(im,*k)

    im=stick(im,pam("mug" if up_ else "cut"),.53,151,274,CX[0]+84,b(0)-(22 if up_ else 40)); im=stick(im,don(),.55,151,290,CX[1]+112,b(0)+6); im=stick(im,robot(),.094,625,2100,CX[2]+74,b(0)+6)
    im=near(im,0,0,DESK); im=near(im,2,0,TABLE)
    if up_: im=stick(im,bag(),.085,600,690,CX[2]+120,b(0)-28)
    # IV the Cains

    im=stick(im,suzan(),.345,130,520,CX[0]+84 if up_ else CX[2]+66,b(1)+2); im=stick(im,boy(),.235,530,720,CX[1]+74,b(1)+2)
    # III Vale

    im=stick(im,vale_wave(),.34,256,395,CX[1]+92,b(2)-14); im=near(im,1,2,VDESK); im=paint(im,lambda c:(c.move_to(CX[1]+164,b(2)-18),c.line_to(CX[1]+162,b(2)-52),c.line_to(CX[1]+142,b(2)-66),c.set_source_rgb(*INK),c.set_line_width(6),c.stroke(),c.save(),c.translate(CX[1]+138,b(2)-70),c.rotate(-.85),c.rectangle(-9,-18,18,32),fill(c,(.16,.16,.20),3),c.restore()))
    # II the detective and his television
    im=stick(im,must(3),.28,150,480,CX[1]+92,b(3)-34,flip=True); im=near(im,1,3,ARM)
    tv=np.zeros((420,540,3),np.float32); q=K.street(1.75,640,1180)[760:1580,0:1054]; tv[:]=cv2.resize(q,(540,420),interpolation=cv2.INTER_AREA); rr=ruby(5); k=.40; w=cv2.warpAffine(rr,np.float32([[k,0,(270 if up_ else 150)-463*k],[0,k,190-391*k]]),(540,420),flags=cv2.INTER_AREA); tv=tv*(1-w[...,3:])+w[...,:3]
    if not up_: f=cell("krenta",4); k=.55; M=cv2.getRotationMatrix2D((300,250),-14,k); M[0,2]+=400-300; M[1,2]+=170-250; w=cv2.warpAffine(f,M,(540,420),flags=cv2.INTER_AREA); tv=tv*(1-w[...,3:])+w[...,:3]
    tv=over(tv,cv(lambda c:(c.rectangle(14,14,150,62),fill(c,(.88,.12,.14),0),c.select_font_face("Lilita One"),c.set_font_size(50),c.move_to(32,62),c.set_source_rgb(1,1,1),c.show_text("LIVE")),540,420,1)); im=screen(im,tv)
    # I Dr. Otto and his patient, the entrance
    im=room(im,IN+"otto_kabinetas_su_pacientu.jpg",1,4,400,1180,860)
    im=stick(im,rgba(PK+"otto_graztas.png"),.19,500,990,CX[0]+62,b(4)+2)
    def pat(c):
        x,y=CX[1],RY[4]; c.rectangle(x,y,WW,WH); c.clip()
        for k in (0,1): c.save(); c.translate(x+133+k*25,y+110); c.scale(1,1.6); c.arc(0,0,11,0,7); c.restore(); fill(c,(.45,.28,.20),4)
    im=paint(im,pat); im=im*glass+wall_*(1-glass)
    def door(c):
        x=CX[2]; c.rectangle(x-6,RY[4]+30,WW+12,WH); fill(c,(.16,.15,.20),5); [(c.rectangle(x+3+k*84,RY[4]+44,78,WH-15),fill(c,(.95,.72,.35),5)) for k in (0,1)]; c.rectangle(x+74,RY[4]+118,7,46); fill(c,(.90,.80,.60),3); c.rectangle(x+89,RY[4]+118,7,46); fill(c,(.90,.80,.60),3)
        c.rectangle(x-4,RY[4]+2,WW+8,40); fill(c,(.97,.80,.36),5); c.select_font_face("Lilita One"); c.set_font_size(34); e=c.text_extents("UPTIMEZ"); c.set_source_rgb(*INK); c.move_to(x+WW/2-e.width/2,RY[4]+34); c.show_text("UPTIMEZ")
    im=paint(im,door); im=paint(im,lambda c:[(c.rectangle(CX[i],RY[j],WW,WH),c.set_source_rgb(*K.DARK),c.set_line_width(9),c.stroke(),c.rectangle(CX[i]-9,RY[j]+WH+3,WW+18,11),fill(c,(.50,.58,.72),4)) for i in range(3) for j in range(5) if not(j==4 and i>1)])
    im=paint(im,side)
    # Cain shakes every hand there is: at the lift on the way up, out of the window on the way down
    if up_: im=stick(im,cain_right(),.42,330,492,CX[2]+122,b(1)+2)
    else: a=stick(im,cain_hand(),.42,330,492,CX[0]+44,b(1)+2); h=stick(im,cain_hand(),.42,330,492,CX[0]+4,b(1)-22); w=through(im,a,0,1); m=np.zeros((OH,OW,1),np.float32); m[(RY[1]+100)*Z:(b(1)+10)*Z,:208*Z]=1; w[:,:208*Z]=im[:,:208*Z]; im=w*(1-m)+h*m
    im=paint(im,lambda c:(c.rectangle(CX[2 if up_ else 0]-9,b(1)+3,WW+18,11),fill(c,(.50,.58,.72),4)))
    # the lift: a glass shaft, its cables, a lamp at every floor, one lit cabin
    at2=at_ if up_ else 0; cy=RY[at2]
    def shaft(c):
        c.rectangle(LX,RY[0]-20,LW,b(4)-RY[0]+42); fill(c,(.10,.13,.24),9)
        for x in (LX+14,LX+LW-20): c.rectangle(x,RY[0]-16,6,b(4)-RY[0]+34); fill(c,(.30,.36,.50),0)
        c.set_source_rgb(.62,.66,.76); c.set_line_width(4); [(c.move_to(LX+LW/2+d,RY[0]-16),c.line_to(LX+LW/2+d,cy),c.stroke()) for d in (-7,7)]
        for j in range(5): c.rectangle(LX,b(j)+6,LW,8); fill(c,(.30,.37,.50),3)
        c.rectangle(LX+8,cy-4,LW-16,WH+10); fill(c,(.98,.80,.44),8); c.rectangle(LX+8,cy-4,LW-16,20); fill(c,(.93,.93,.96),5); c.rectangle(LX+20,cy+112,LW-40,8); fill(c,(.60,.42,.22),3)
    im=paint(im,shaft); a=cv2.imread(G+"3E.png")[135:800,330:670]; X,Y,W,H=(LX+20)*Z,(cy+14)*Z,(LW-40)*Z,(WH-8)*Z; im[Y:Y+H,X:X+W]=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)*1.25; im=im.clip(0,255)
    if up_: f=rgba("/home/claude/ag/heist/filipe/pozos/"+RIDER); x0,y0,x1,y1=box(f); im=stick(im,f,160/(y1-y0),(x0+x1)/2,y1,LX+LW/2,cy+WH+3)
    def front(c):
        for x in ((LX+8,LX+LW-22) if up_ else (LX+8,LX+LW-22)): c.rectangle(x,cy+16,14,WH-10); fill(c,(.66,.71,.80),4)
        for j in range(5): c.arc(LX-14,RY[j]+WH/2,9,0,7); fill(c,(1,.83,.25) if j==at2 else (.20,.24,.36),4)
        if up_: c.move_to(LX+LW/2,58); c.line_to(LX+LW/2+20,84); c.line_to(LX+LW/2-20,84); c.close_path(); fill(c,(1,.83,.25),5)
    im=paint(im,front)
    # the rope's column
    if not up_:
        im=through(im,paint(im,lambda c:rope(c,[(CX[0]+40,b(0)-44),(CX[0]-14,b(0)-26),(182,b(0)-20),(164,b(0)+4),(170,b(0)+44)],8)),0,0); f=cell("krenta",4); x0,y0,x1,y1=box(f); im=stick(im,f,.50,(x0+x1)/2,(y0+y1)/2,RX-20,fy,-10); im=stick(im,bag(),.14,600,520,RX-24,bag_y,8)
    # the street
    P=(958,1010); k=.40; X0,Y0=118+(P[0]-DENT[0])*k,1500; im=paint(im,lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(800*k,42*k),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill()))
    for part in ("back","front"): im=stick(im,don_car(part),k,P[0],P[1],X0,Y0)
    if up_: return stick(im,ruby(16),.37,463,1780,842,1925).clip(0,255)
    im=stick(im,ruby(5),.37,463,1780,842,1925); cm=camman().copy(); sc=im[1250*Z:1513*Z,660*Z:1019*Z]; cm[272:474,347:623,:3]=cv2.resize(sc.clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA)
    return stick(im,cm,.50,0,1016,-4,2000).clip(0,255)
RIDER="05_Virves_ritinys.png"
@once
def suzan(): p=flat(PK+"suzan_chalatas.png").copy(); p[522:]=0; return p
@once
def cain_right(): p=rgba(PK+"cain_begte.png").copy(); p[492:]=0; return p
@once
def cain_hand():
    """he leans left, his hand out: the walking profile, waist up"""
    p=rgba(N+"D/smile_L_01.png").copy(); p[492:]=0; return p
if __name__=="__main__":
    for n,i in (("aukstyn",house("up",2)),("zemyn",house("down",fy=640,bag_y=860))): cv2.imwrite("big2_%s.png"%n,i.astype(np.uint8)); cv2.imwrite("Namas_5x5_v3_%s.png"%n,cv2.resize(i.astype(np.uint8),(1080,1920),interpolation=cv2.INTER_AREA))
