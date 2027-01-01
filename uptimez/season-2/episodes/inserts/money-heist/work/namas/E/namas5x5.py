"""The house as a 5 x 5 matrix: rope | three windows | lift, five floors. up: Filipe rides up; down: he falls past the same people.   python3 namas5x5.py"""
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
    cv2.circle(m,(int(208*z),int(41*z)),int(21*z),1,-1); pl([(202,58),(214,58),(214,98),(202,98)]); pl([(46,232),(62,165),(100,125),(150,100),(210,91),(270,100),(338,140),(366,190),(372,240),(357,300),(312,345),(250,370),(175,372),(120,350),(72,310)]); pl([(176,362),(242,362),(242,450),(176,450)]); pl([(88,485),(140,434),(272,429),(342,485),(364,590),(347,699),(73,699),(55,600)]); pl([(20,699),(38,492),(62,478),(93,500),(72,699)]); pl([(326,495),(350,480),(380,500),(420,605),(479,638),(479,682),(385,642),(330,520)])
    return prem(a,cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5))
WALL_=(.376,.455,.588); WOOD=(.33,.19,.13)
def table(c,i,y,d=26): c.rectangle(CX[i]-6,y-d,WW+12,d+14); fill(c,WOOD,4); c.rectangle(CX[i]-6,y-d-6,WW+12,10); fill(c,(.55,.32,.19),4)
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
    of=cv2.imread("/home/claude/ag/heist/filipe/fpv/FPV_11.png"); of2=of[:,:470][:,::-1]
    for i,(q,x) in enumerate(((of,250),(of2,10),(of,10))): im=room(im,q,i,0,x,120,215)
    im=stick(im,pam("mug" if up_ else "cut"),.53,151,274,CX[0]+84,b(0)-22); im=stick(im,don(),.55,151,290,CX[1]+84,b(0)+2); im=stick(im,robot(),.094,625,2100,CX[2]+74,b(0)+6)
    im=paint(im,lambda c:[table(c,i,b(0)) for i in (0,2)])
    if up_: im=stick(im,bag(),.085,600,690,CX[2]+120,b(0)-28)
    # IV the Cains
    for i,(x,y,q) in enumerate(((420,1180,620),(760,1180,680),(330,1180,620)) if up_ else ((760,1180,680),(420,1180,620),(0,1180,620))): im=room(im,IN+"cain_butas.jpg",i,1,x,y,q)
    im=stick(im,flat(PK+"suzan_chalatas.png"),.345,130,520,CX[1]+84,b(1)+4); im=stick(im,boy(),.235,530,720,CX[0 if up_ else 2]+84,b(1)+2)
    # III Vale
    for i,(x,y,q) in enumerate(((0,440,420),(400,900,620),(1029,800,420))): im=room(im,IN+"vale_studija.jpg",i,2,x,y,q)
    im=stick(im,vale_wave(),.34,256,395,CX[1]+92,b(2)-14); im=paint(im,lambda c:([(c.rectangle(CX[0]-6,b(2)-18,600,34),fill(c,WOOD,4))],c.move_to(CX[1]+164,b(2)-18),c.line_to(CX[1]+162,b(2)-52),c.line_to(CX[1]+142,b(2)-66),c.set_source_rgb(*INK),c.set_line_width(6),c.stroke(),c.save(),c.translate(CX[1]+138,b(2)-70),c.rotate(-.85),c.rectangle(-9,-18,18,32),fill(c,(.16,.16,.20),3),c.restore()))
    # II the detective and his television
    def det(c):
        y=RY[3]
        for i in range(3): c.rectangle(CX[i],y,WW,WH); fill(c,(.42,.45,.33),0); [(c.rectangle(CX[i]+10+k*36,y,7,WH),fill(c,(.38,.41,.30),0)) for k in range(5)]; c.rectangle(CX[i],y+150,WW,40); fill(c,(.34,.24,.18),0)
        x=CX[0]; c.move_to(x+62,y+50); c.line_to(x+108,y+50); c.line_to(x+126,y+90); c.line_to(x+44,y+90); c.close_path(); fill(c,(.96,.80,.45),5); c.rectangle(x+81,y+90,8,100); fill(c,(.25,.16,.12),3)
        x=CX[1]; c.move_to(x+10,y+190); c.line_to(x+10,y+80); c.curve_to(x+14,y+50,x+84,y+50,x+88,y+80); c.line_to(x+88,y+190); c.close_path(); fill(c,(.50,.22,.18),6)
        x=CX[2]; c.rectangle(x+10,y+160,150,40); fill(c,(.40,.26,.17),5); c.rectangle(x+8,y+30,154,126); fill(c,(.20,.15,.15),6); c.move_to(x+64,y+30); c.line_to(x+40,y+6); c.move_to(x+100,y+30); c.line_to(x+124,y+6); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    im=paint(im,det); im=stick(im,must(3),.30,150,480,CX[1]+78,b(3)+6,flip=True); im=paint(im,lambda c:(c.rectangle(CX[1]+28,b(3)-30,92,40),fill(c,(.56,.25,.20),6)))
    tv=np.zeros((420,540,3),np.float32); q=K.street(1.75,640,1180)[760:1580,0:1054]; tv[:]=cv2.resize(q,(540,420),interpolation=cv2.INTER_AREA); rr=ruby(5); k=.40; w=cv2.warpAffine(rr,np.float32([[k,0,(270 if up_ else 150)-463*k],[0,k,190-391*k]]),(540,420),flags=cv2.INTER_AREA); tv=tv*(1-w[...,3:])+w[...,:3]
    if not up_: f=cell("krenta",4); k=.55; M=cv2.getRotationMatrix2D((300,250),-14,k); M[0,2]+=400-300; M[1,2]+=170-250; w=cv2.warpAffine(f,M,(540,420),flags=cv2.INTER_AREA); tv=tv*(1-w[...,3:])+w[...,:3]
    tv=over(tv,cv(lambda c:(c.rectangle(14,14,150,62),fill(c,(.88,.12,.14),0),c.select_font_face("Lilita One"),c.set_font_size(50),c.move_to(32,62),c.set_source_rgb(1,1,1),c.show_text("LIVE")),540,420,1)); X,Y=(CX[2]+17)*Z,(RY[3]+39)*Z; im[Y:Y+108*Z,X:X+136*Z]=cv2.resize(tv,(136*Z,108*Z),interpolation=cv2.INTER_AREA)
    # I Dr. Otto and his patient, the entrance
    im=room(im,IN+"otto_kabinetas.jpg",0,4,0,1000,720); im=room(im,IN+"otto_kabinetas_su_pacientu.jpg",1,4,400,1180,860)
    im=stick(im,rgba(PK+"otto_graztas.png"),.19,500,990,CX[0]+78,b(4)+2)
    def pat(c):
        x,y=CX[1],RY[4]; c.rectangle(x,y,WW,WH); c.clip()
        for k in (0,1): c.save(); c.translate(x+133+k*25,y+110); c.scale(1,1.6); c.arc(0,0,11,0,7); c.restore(); fill(c,(.45,.28,.20),4)
    im=paint(im,pat); im=im*glass+wall_*(1-glass)
    def door(c):
        x=CX[2]; c.rectangle(x-6,RY[4]+30,WW+12,WH); fill(c,(.16,.15,.20),5); [(c.rectangle(x+3+k*84,RY[4]+44,78,WH-15),fill(c,(.95,.72,.35),5)) for k in (0,1)]; c.rectangle(x+74,RY[4]+118,7,46); fill(c,(.90,.80,.60),3); c.rectangle(x+89,RY[4]+118,7,46); fill(c,(.90,.80,.60),3)
        c.rectangle(x-4,RY[4]+2,WW+8,40); fill(c,(.97,.80,.36),5); c.select_font_face("Lilita One"); c.set_font_size(34); e=c.text_extents("UPTIMEZ"); c.set_source_rgb(*INK); c.move_to(x+WW/2-e.width/2,RY[4]+34); c.show_text("UPTIMEZ")
    im=paint(im,door); im=paint(im,lambda c:[(c.rectangle(CX[i],RY[j],WW,WH),c.set_source_rgb(*K.DARK),c.set_line_width(9),c.stroke(),c.rectangle(CX[i]-9,RY[j]+WH+3,WW+18,11),fill(c,(.50,.58,.72),4)) for i in range(3) for j in range(5) if not(j==4 and i>1)])
    # Cain shakes every hand there is: at the lift on the way up, out of the window on the way down
    if up_: im=stick(im,cain_right(),.42,330,492,CX[2]+122,b(1)+2)
    else: im=stick(im,cain_hand(),.42,330,492,CX[0]+46,b(1)+2)
    im=paint(im,lambda c:(c.rectangle(CX[2 if up_ else 0]-9,b(1)+3,WW+18,11),fill(c,(.50,.58,.72),4)))
    # the lift: a glass shaft, its cables, a lamp at every floor, one lit cabin
    at2=at_ if up_ else 0; cy=RY[at2]
    def shaft(c):
        c.rectangle(LX,RY[0]-20,LW,b(4)-RY[0]+42); fill(c,(.10,.13,.24),9)
        for x in (LX+14,LX+LW-20): c.rectangle(x,RY[0]-16,6,b(4)-RY[0]+34); fill(c,(.30,.36,.50),0)
        c.set_source_rgb(.62,.66,.76); c.set_line_width(4); [(c.move_to(LX+LW/2+d,RY[0]-16),c.line_to(LX+LW/2+d,cy),c.stroke()) for d in (-7,7)]
        for j in range(5): c.rectangle(LX,b(j)+6,LW,8); fill(c,(.30,.37,.50),3)
        c.rectangle(LX+8,cy-4,LW-16,WH+10); fill(c,(.98,.80,.44),8); c.rectangle(LX+8,cy-4,LW-16,20); fill(c,(.93,.93,.96),5); c.rectangle(LX+20,cy+112,LW-40,8); fill(c,(.60,.42,.22),3)
    im=paint(im,shaft)
    if up_: f=rgba("/home/claude/ag/heist/filipe/pozos/"+RIDER); x0,y0,x1,y1=box(f); im=stick(im,f,160/(y1-y0),(x0+x1)/2,y1,LX+LW/2,cy+WH+3)
    def front(c):
        for x in ((LX+8,LX+LW-22) if up_ else (LX+8,LX+LW-22)): c.rectangle(x,cy+16,14,WH-10); fill(c,(.66,.71,.80),4)
        for j in range(5): c.arc(LX-14,RY[j]+WH/2,9,0,7); fill(c,(1,.83,.25) if j==at2 else (.20,.24,.36),4)
        if up_: c.move_to(LX+LW/2,58); c.line_to(LX+LW/2+20,84); c.line_to(LX+LW/2-20,84); c.close_path(); fill(c,(1,.83,.25),5)
    im=paint(im,front)
    # the rope's column
    if not up_:
        im=paint(im,lambda c:rope(c,[(CX[0]+30,b(0)-30),(CX[0]-14,b(0)-26),(RX+40,b(0)-10),(RX+32,b(0)+30),(RX+38,b(0)+56)],8)); f=cell("krenta",4); x0,y0,x1,y1=box(f); im=stick(im,f,.50,(x0+x1)/2,(y0+y1)/2,RX-6,fy,-10); im=stick(im,bag(),.14,600,520,RX-2,bag_y,8)
    # the street
    P=(958,1010); k=.40; X0,Y0=118+(P[0]-DENT[0])*k,1500; im=paint(im,lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(800*k,42*k),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill()))
    for part in ("back","front"): im=stick(im,don_car(part),k,P[0],P[1],X0,Y0)
    if up_: return stick(im,ruby(16),.37,463,1780,842,1925).clip(0,255)
    im=stick(im,ruby(5),.37,463,1780,842,1925); cm=camman().copy(); sc=im[1250*Z:1513*Z,660*Z:1019*Z]; cm[272:474,347:623,:3]=cv2.resize(sc.clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA)
    return stick(im,cm,.50,0,1016,-4,2000).clip(0,255)
RIDER="05_Virves_ritinys.png"
@once
def cain_right(): p=rgba(PK+"cain_begte.png").copy(); p[492:]=0; return p
@once
def cain_hand():
    """he leans left, his hand out: the walking profile, waist up"""
    p=rgba(N+"D/smile_L_01.png").copy(); p[492:]=0; return p
if __name__=="__main__":
    for n,i in (("aukstyn",house("up",2)),("zemyn",house("down",fy=520,bag_y=735))): cv2.imwrite("big_%s.png"%n,i.astype(np.uint8)); cv2.imwrite("Namas_5x5_%s.png"%n,cv2.resize(i.astype(np.uint8),(1080,1920),interpolation=cv2.INTER_AREA))
