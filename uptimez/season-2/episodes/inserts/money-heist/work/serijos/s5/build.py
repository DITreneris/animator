"""Not Mine (money heist 5): rough stills and contact sheet.   . /tmp/cv/env.sh; python3 build.py [nr ...]"""
import sys,os,math; HERE=os.path.dirname(os.path.abspath(__file__))+"/"; WANT=sys.argv[1:]
sys.path.insert(0,"/home/claude/ag/heist/namas/H"); sys.argv=["x"]
from going_up import *
sys.path.insert(0,'/home/claude/ag/heist/serijos'); from bendra import light; LB=light(bag)
HERE="/home/claude/ag/heist/serijos/s5/"; ROOT="/home/claude/ag/heist/"; EP4=ROOT+"ep4/src/"
def flatc(a,hole=800,thr=20): return flat_cut(a,hole,thr)
@once
def don2(r,c): a=cv2.imread(N+"D/don_D_basic.png"); q=a.shape[0]/4; a=a[int(r*q)+5:int((r+1)*q)-4,int(c*q)+5:int((c+1)*q)-4].copy(); return flatc(a,260)
@once
def vale_sw(): a=cv2.imread(EP4+"valeD.jpg"); q=512; return flatc(a[3*q+6:4*q-6,6:q-6])
@once
def det(n): return rgba(H_+"poz/tyrejas_%02d.png"%n)
@once
def otto_head():
    p=rgba(PK+"otto_graztas.png").copy(); p[392:]=0; return p
# ---- the windows
DARKC=np.float32((58,34,24))
def dark(im,i,j,k=.10): s=win(im,i,j,1); g=im[s].mean(2,keepdims=True); im[s]=DARKC*.80+(g*.6+im[s]*.4)*k; return im
def inwin(im,i,j,f):
    o=im.copy(); im=f(im); o[win(im,i,j)]=im[win(im,i,j)]; return o
def mug(c,x,y,s=1.,col=(.87,.67,.26)):
    c.save(); c.translate(x,y); c.scale(s,s); c.arc(-15,0,8,0,7); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.rectangle(-13,-14,26,29); fill(c,col,4); c.restore()
def w_otto(im,hide=False):
    if not hide:
        im=who("otto",im,0,4,1); return inwin(im,1,4,lambda q:pat_room(q,False))
    return inwin(im,1,4,lambda q:pat_room(q,True))
def pat_room(im,two):
    x0,y0,s=110,1130,1270; im=room(im,IN+"otto_kabinetas_su_pacientu.jpg",1,4,x0,y0,s); k=WW/s; X=lambda x,y:(CX[1]+(x-x0)*k,RY[4]+(y-y0)*k)
    hx,hy=X(330,1500)
    if two: im=stick(im,otto_head(),.235,500,330,hx+16,hy+4,62)
    else: im=paint(im,lambda c:(c.arc(hx+3,hy,13,0,7),fill(c,(.86,.68,.55),4),c.arc(hx-2,hy-5,13,2.4,5.6),c.set_source_rgb(.45,.28,.16),c.set_line_width(7),c.stroke()))
    im_=room(np.zeros_like(im),IN+"otto_kabinetas_su_pacientu.jpg",1,4,x0,y0,s); m=np.zeros(im.shape[:2],np.uint8); P=[(366,1560),(440,1505),(530,1490),(640,1510),(760,1570),(890,1580),(1040,1550),(1180,1630),(1262,1740),(1262,1850),(1100,1885),(700,1880),(560,1770),(366,1660)]
    cv2.fillPoly(m,[np.int32([[v*Z for v in X(*p)] for p in P])],1,cv2.LINE_AA); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]; im=im*(1-a)+im_*a
    def shoes(c):
        for n,(dx,dy,col) in enumerate(((0,0,(.45,.28,.20)),(17,2,(.45,.28,.20)))+(((-4,-31,(.93,.95,.97)),(13,-29,(.93,.95,.97))) if two else ())):
            x,y=X(1292,1735); c.save(); c.translate(x+dx-9,y+dy); c.scale(1,1.7); c.arc(0,0,8,0,7); c.restore(); fill(c,col,4)
    return paint(im,shoes)
def w_vale(im,sw=False):
    if not sw: return who("vale",im,1,2)
    im=inwin(im,1,2,lambda q:stick(q,vale_sw(),.355,256,500,CX[1]+80,b_(2)+22)); return im
def w_don(im,point=False):
    return inwin(im,1,0,lambda q:stick(q,don2(1,1) if point else don(),.55,151,290,CX[1]+(112 if not point else 100),b_(0)+6))
POZ=lambda n: rgba(H_+"poz/%s.png"%n)
def w_pam(im,m=False): im=inwin(im,0,0,lambda q:stick(q,POZ("pam_08" if m else "pam_14"),.60,75 if m else 61,244,CX[0]+84,b_(0)-16)); return inwin(im,0,0,lambda q:front(q,0,0,rm(0,0,DESK)))
def w_son(im): return inwin(im,1,1,lambda q:stick(q,boy(),.235,530,720,CX[1]+74,b_(1)+2))
def w_suzan(im,roll=False): return inwin(im,2,1,lambda q:stick(q,POZ("suzan_06" if roll else "suzan_05"),.74,68 if roll else 51,4,CX[2]+76,RY[1]+14))
def w_cain(im,st=0):
    """0 he looks aside, 1 palms up, 2 the light is off and he leans out for the bag"""
    if st==2: return through(im,lean(im),0,1)
    return inwin(im,0,1,lambda q:stick(q,POZ("cain_13" if st else "cain_16"),.95,82 if st else 38,3,CX[0]+WW/2,RY[1]+12))
def lean(im): q=POZ("cain_05").copy(); q[119:]=0; return stick(im,q,1.05,0,62,74,RY[1]+112)
def hand_out(w): h=lean(w); m=np.zeros((OH,OW,1),np.float32); m[(RY[1]+4)*Z:(b_(1)-6)*Z,:206*Z]=1; return w*(1-m)+h*m
def tvpic(off=False):
    """what his television shows: the street, live, he himself in it"""
    tv=cv2.resize(K.street(1.75,640,1180)[760:1580,0:1054],(540,420),interpolation=cv2.INTER_AREA).astype(np.float32)
    def add(tv,p,k,px,py,x,y): w=cv2.warpAffine(p,np.float32([[k,0,x-k*px],[0,k,y-k*py]]),(540,420),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); return tv*(1-w[...,3:])+w[...,:3]
    q=must(1); x0,y0,x1,y1=box(q); tv=add(tv,q,.44,(x0+x1)/2,y0,390,90); tv=add(tv,ruby(5),.42,463,391,150,190)
    return over(tv,cv(lambda c:(c.rectangle(14,14,150,62),fill(c,(.88,.12,.14),0),c.select_font_face("Lilita One"),c.set_font_size(50),c.move_to(32,62),c.set_source_rgb(1,1,1),c.show_text("LIVE")),540,420,1))
def w_tv(im): return inwin(im,2,3,lambda q:screen(q,tvpic()))
ALL={(i,j) for i in range(3) for j in range(5)}-{(2,4)}
# ---- the street
CARX,CARY,CK=118,1500,.40
def thief(im,n,spl=0,peel=0):
    X0=CARX+(958-DENT[0])*CK; im=paint(im,lambda c:(c.save(),c.translate(X0,CARY-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill()))
    im=stick(im,don_car("back"),CK,958,1010,X0,CARY); im=stick(im,dent_car(),CK,958,1010,X0,CARY)
    im=stick(im,whole_man(n),.72,308,338,CARX-14,CARY+(DENT[1]-1010)*CK+4); im=stick(im,LB(),.155,600,800,CARX-12,1412,-3)
    if spl:
        def s(c):
            for x,y,r in ((-46,-88,15),(-20,-98,20),(10,-100,22),(38,-94,16),(60,-84,10)): c.arc(CARX-12+x,1412+y+14,r,0,7)
            c.new_path(); c.move_to(CARX-76,1346); c.curve_to(CARX-60,1322,CARX+40,1318,CARX+54,1346)
            for x,y in ((50,1378),(38,1352),(18,1356),(12,1408),(-2,1358),(-22,1352),(-28,1394),(-44,1354),(-62,1370)): c.line_to(CARX+x,y)
            c.close_path(); fill(c,(.48,.27,.12),4)
            for x,y in ((-104,1300),(-90,1330),(74,1306),(88,1336)): c.arc(CARX+x,y,7,0,7); fill(c,(.55,.32,.15),3)
        im=paint(im,s)
    return im
def street(im,man=15,d=None,rubyn=5,spl=0,remote=False):
    im=thief(im,man,spl)
    if d is not None:
        kind,n,x,y,h=d; p=must(n) if kind=="m" else det(n); x0,y0,x1,y1=box(p); im=paint(im,lambda c:(c.save(),c.translate(x,y-2),c.scale(92,12),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.06,.12,.6),c.fill())); im=stick(im,p,h/(y1-y0),(x0+x1)/2,y1,x,y)
    im=stick(im,ruby(rubyn),.37,463,1780,846,1925)
    cm=camman().copy(); sc=im[1250*Z:1513*Z,664*Z:1023*Z]; cm[272:474,347:623,:3]=cv2.resize(sc.clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA)
    return stick(im,cm,.46,0,1016,-10,2010)
def say(im,t,x,y,w,h,tx,ty,base,size=46,hw=15):
    """bubble x,y,w,h with its tail from the point base (on its edge) to tx,ty"""
    def f(c):
        r=24; bx,by=base; a=math.atan2(ty-by,tx-bx); px,py=-math.sin(a)*hw,math.cos(a)*hw
        def body(): c.new_path(); [c.arc(*q) for q in ((x+w-r,y+r,r,-np.pi/2,0),(x+w-r,y+h-r,r,0,np.pi/2),(x+r,y+h-r,r,np.pi/2,np.pi),(x+r,y+r,r,np.pi,1.5*np.pi))]; c.close_path()
        ix,iy=bx-math.cos(a)*16,by-math.sin(a)*16
        def tail(): c.new_path(); c.move_to(ix+px,iy+py); c.line_to(tx,ty); c.line_to(ix-px,iy-py); c.close_path()
        for g in (body,tail): g(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
        for g in (body,tail): g(); c.set_source_rgb(1,.99,.95); c.fill()
        c.select_font_face("Lilita One"); c.set_font_size(size); e=c.text_extents(t); c.set_source_rgb(*INK); c.move_to(x+w/2-e.width/2-e.x_bearing,y+h/2-e.height/2-e.y_bearing); c.show_text(t)
    return paint(im,f)
def house5(draws,lit,door=True,cabin_lit=False,rope_=True,glow=False,hand=False):
    im=PL.copy()
    for f in draws: im=f(im)
    if glow: g=im.copy()
    for i,j in ALL-set(lit): im=dark(im,i,j)
    if glow:                                          # the light is off, his game is not
        s=win(im,1,1); lum=g[s].mean(2,keepdims=True); yy,xx=np.mgrid[0:1,0:1]; h,w=im[s].shape[:2]; Y,X=np.mgrid[:h,:w].astype(np.float32); r=np.exp(-(((X/w-.45)/.42)**2+((Y/h-.72)/.62)**2))[...,None]; im[s]=im[s]*(1-r)+(lum*np.float32((1.05,.78,.30))*.80+np.float32((40,16,0)))*r
    if not door: q=slice((RY[4])*Z,(b_(4)+26)*Z),slice((CX[2]-8)*Z,(CX[2]+WW+8)*Z); g=im[q].mean(2,keepdims=True); im[q]=DARKC*.6+(g*.5+im[q]*.5)*.22
    im=cabin(im,RY[0]) if cabin_lit else im
    im=paint(im,lambda c:[(c.arc(LM,RY[j]+WH/2,9,0,7),fill(c,(1,.83,.25) if cabin_lit and j==0 else (.20,.24,.36),4)) for j in range(5)])
    if rope_: im=through(im,paint(im,lambda c:rope(c,[(182,b_(0)-20),(164,b_(0)+4),(170,b_(0)+44)],8)),0,0)
    return hand_out(im) if hand else im
# ---- the ten pictures
def B(**k):
    d=dict(otto=0,vale=0,don=0,pam=0,cain=0,suzan=0); d.update(k)
    return [lambda q:w_otto(q,bool(d["otto"])),lambda q:w_vale(q,bool(d["vale"])),lambda q:w_don(q,bool(d["don"])),lambda q:w_pam(q,bool(d["pam"])),lambda q:who("robot",q,2,0,0),w_son,lambda q:w_suzan(q,bool(d["suzan"])),lambda q:w_cain(q,d["cain"]),w_tv]
TOP={(0,0),(1,0),(2,0)}; F4={(0,1),(1,1),(2,1)}; TV={(2,3)}
ASK=("m",1,480,1668,392); BACK=("m",4,480,1668,392)
def s1(): return say(street(house5(B(),ALL,True,True),15,ASK),"Who saw this?",600,1108,344,104,545,1322,(660,1206))
def s2(): im=street(house5(B(otto=1),TOP|F4|TV|{(1,2),(1,4)}),15,BACK); return say(im,"Patient.",CX[0]-16,RY[4]+78,190,84,CX[1]+42,RY[4]+86,(CX[0]+170,RY[4]+112))
def s3(): im=street(house5(B(otto=1,vale=1),TOP|F4|TV|{(1,2)}),15,BACK); return say(im,"No comment.",CX[0]-20,RY[3]+46,330,92,CX[1]+76,RY[2]+140,(CX[1]+50,RY[3]+50),46)
def s4(): return street(house5(B(otto=1,vale=1,don=1,pam=1),TOP|F4|TV),15,BACK)
def coffee(im,full=True):
    COF=(.60,.35,.17)
    def f(c):
        d=66                                                         # the stream falls on the bag's left half, his face stays clear
        c.move_to(158,344); c.curve_to(110,348,112-d,400,112-d,470); c.curve_to(106-d,640,114-d,800,110-d,980); c.curve_to(104-d,1120,114-d,1240,108-d,1372); c.line_to(140-d,1372); c.curve_to(144-d,1240,134-d,1120,140-d,980); c.curve_to(146-d,800,134-d,640,138-d,470); c.curve_to(140-d,420,130,390,168,378); c.close_path(); fill(c,COF,5)
        for y in (480,760,1060): c.move_to(122-d,y); c.curve_to(118-d,y+50,126-d,y+90,121-d,y+140); c.set_source_rgb(.84,.58,.34); c.set_line_width(6); c.stroke()
        c.move_to(14,1396)
        for x,y in ((6,1346),(30,1368),(34,1322),(58,1362),(80,1330),(90,1366),(122,1346),(112,1396)): c.line_to(x,y)
        c.close_path(); fill(c,COF,5)
        c.save(); c.translate(168,322); c.rotate(-1.95); mug(c,0,0,2.7); c.restore()
    return paint(im,f)
def s5(): im=coffee(street(house5(B(otto=1,vale=1,don=1),{(2,0)}|F4|TV),16,BACK)); return say(im,"Zero witnesses.",226,236,350,96,620,282,(570,280),46)
def s6(): im=street(house5(B(otto=1,vale=1,don=1),F4-{(1,1)}|TV,glow=True),16,BACK,spl=1); return say(im,"I'm asleep.",CX[1]-40,RY[2]+40,300,96,CX[1]+80,RY[1]+150,(CX[1]+90,RY[2]+44),46)
def s6b(): im=street(house5(B(otto=1,vale=1,don=1,suzan=1),{(0,1),(2,1)}|TV),16,BACK,spl=1); return say(im,"Ask him.",CX[1]-14,RY[1]+50,204,88,CX[2]+38,RY[1]+92,(CX[1]+186,RY[1]+94),45)
def s7(): im=street(house5(B(otto=1,vale=1,don=1,suzan=1,cain=1),{(0,1)}|TV),16,BACK,spl=1); return say(im,"Not mine!",CX[1]+10,RY[1]+34,330,116,CX[0]+120,RY[1]+62,(CX[1]+14,RY[1]+92),64,18)
def s8():
    im=street(house5(B(otto=1,vale=1,don=1,suzan=1,cain=2),TV,door=False,hand=True),16,("d",14,452,1668,392),spl=1)
    x,y=584,1400
    def rem(c): c.save(); c.translate(X8[0],X8[1]); c.rotate(.62); c.rectangle(-11,-46,22,62); fill(c,(.14,.14,.17),4); c.arc(0,-34,5,0,7); c.set_source_rgb(.9,.15,.15); c.fill(); [(c.arc(a,b,3,0,7),c.set_source_rgb(.8,.8,.85),c.fill()) for a in (-4,4) for b in (-20,-10)]; c.restore()
    im=paint(im,rem)
    return paint(im,lambda c:[(c.arc(X8[0]+30,X8[1]-42,r,-1.35,-.35),c.set_source_rgb(1,.90,.55),c.set_line_width(7),c.stroke()) for r in (26,48,70)])
X8=(573,1377)
g_=dict(math=math,GOLD=(.91,.72,.25),INK=INK); import re; exec(re.search(r"def lion_mark.*?(?=\ndef lion_micro)",open("/home/claude/animator/uptimez/season-2/props/bag_sheet_v3.py").read(),re.S).group(0),g_); lion=g_["lion_mark"]
SC,SR=(597,630),124
def bag5(fold=None,wet=True):
    """the bag with its lion; fold: the sticker still holds below this height (own px from its middle), its top is folded down"""
    p=bag().copy(); a=p[...,3].copy(); Y,X=np.mgrid[:900,:1200]; stk=((X-SC[0])**2+(Y-SC[1])**2)<(SR+6)**2; full=p.copy(); col=p[640,420,:3].copy(); p[stk]=np.r_[col,1.]
    f=cairo.ImageSurface(cairo.FORMAT_ARGB32,1200,900); c=cairo.Context(f); c.save(); c.translate(*SC); c.scale(4.5,4.5); lion(c); c.restore()
    if wet:
        c.move_to(470,350); c.curve_to(520,330,690,330,740,350)
        for x,y in ((748,520),(725,400),(700,396),(692,470),(670,400),(560,392),(548,500),(524,400),(500,392),(484,440)): c.line_to(x,y)
        c.close_path(); fill(c,(.48,.27,.12),9)
    f.flush(); q=np.ndarray((900,1200,4),np.uint8,f.get_data()).astype(np.float32); p[...,:3]=p[...,:3]*(1-q[...,3:]/255)+q[...,:3]; p[...,3]=np.maximum(p[...,3],q[...,3]/255)
    if fold is not None:
        t=-.28; n=np.array([math.sin(t),-math.cos(t)]); d=(X-SC[0])*n[0]+(Y-SC[1])*n[1]; keep=stk&(d<fold); p[keep]=full[keep]
        f=cairo.ImageSurface(cairo.FORMAT_ARGB32,1200,900); c=cairo.Context(f); h=math.sqrt(SR**2-fold**2); c.save(); c.translate(*SC); c.rotate(t); c.translate(0,-fold*1); ang=math.asin(-(-fold)/SR) 
        c.new_path(); yy=np.linspace(-h,h,40); c.move_to(-h,0); [c.line_to(x,(math.sqrt(max(SR**2-x*x,0))-fold)*.62) for x in yy]; c.close_path(); fill(c,(.90,.88,.82),9); c.restore(); f.flush(); q=np.ndarray((900,1200,4),np.uint8,f.get_data()).astype(np.float32); p[...,:3]=p[...,:3]*(1-q[...,3:]/255)+q[...,:3]; p[...,3]=np.maximum(p[...,3],q[...,3]/255)
    return p
def small(im,f,*a):
    """a picture made by the 1080 helpers"""
    return f(im,*a)
def s9(fold=-62):
    """the one cut-in, the camera's picture: his lap, the wet bag, the sticker peels, the lion"""
    im=K.street(2.6,830,1262)*.42; im=K.hit_car(im,1.5,560,1660,16,2.55); p=bag5(fold); M=np.float32([[.92,0,530-600*.92],[0,.92,1440-800*.92]]); w=cv2.warpAffine(p,M,(1080,1920),flags=cv2.INTER_AREA); im=im*(1-w[...,3:])+w[...,:3]; return K.ui(im).clip(0,255)
def s10():
    sys.path.insert(0,ROOT+"club"); import club_kit as C; from sheets import cell
    im=C.room("sign_wall",.72,at=(600,1150)); D=398; im=np.vstack([im[D:],np.repeat(im[-1:],D,0)]); im=C.sign(im,540,505,1.75,0)
    im=put(im,cell("dad8",1),1.16,640,1500); t=C.room("front",.85); y0=1383; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); m=np.clip(yy-(1383+26*((xx-540)/540)**2)+.5,0,1)[...,None]; im=im*(1-m)+t*m
    tv=cv2.resize(s9(None)[640:1440,60:1020].astype(np.uint8),(300,250),interpolation=cv2.INTER_AREA).astype(np.float32)
    def box_(c): c.move_to(150,1118); c.line_to(90,1030); c.move_to(210,1118); c.line_to(276,1030); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.rectangle(44,1110,352,300); fill(c,(.34,.20,.12),11); c.rectangle(64,1130,312,262); fill(c,(.05,.05,.08),8); c.rectangle(90,1410,40,18); fill(c,INK); c.rectangle(310,1410,40,18); fill(c,INK)
    im=draw(im,box_); im[1136:1386,70:370]=tv
    im=draw(im,lambda c:(c.rectangle(84,1150,112,46),fill(c,(.88,.12,.14),0),c.select_font_face("Lilita One"),c.set_font_size(38),c.move_to(98,1186),c.set_source_rgb(1,1,1),c.show_text("LIVE")))
    b=np.repeat(np.repeat(im,1,0),1,1); b=cv2.resize(b.clip(0,255),(OW,OH),interpolation=cv2.INTER_CUBIC); return say(b,"We're open.",70,820,330,112,560,1016,(390,895),54,18)
SH=[("01",s1),("02",s2),("03",s3),("04",s4),("05",s5),("06",s6),("06b",s6b),("07",s7),("08",s8),("09",s9),("10",s10)]
def sheet():
    T=[]
    for n,_f in SH:
        if n=="06b": continue
        a=cv2.resize(cv2.imread(HERE+"st/%s.png"%n),(432,768),interpolation=cv2.INTER_AREA); a=cv2.copyMakeBorder(a,52,10,8,8,cv2.BORDER_CONSTANT,value=(28,24,30)); cv2.putText(a,str(int(n)),(12,40),0,1.2,(240,240,240),3,cv2.LINE_AA); T.append(a)
    cv2.imwrite(HERE+"kadrai.png",np.vstack([np.hstack(T[:5]),np.hstack(T[5:])]))
if __name__=="__main__":
    for n,f in SH:
        if WANT and n not in WANT: continue
        i=f().clip(0,255).astype(np.uint8); cv2.imwrite(HERE+"st/%s.png"%n,i if i.shape[1]==1080 else cv2.resize(i,(1080,1920),interpolation=cv2.INTER_AREA)); print(n,flush=True)
    sheet()
