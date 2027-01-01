"""Going Up (money heist 2), the moving draft.   . /tmp/cv/env.sh; OW=540 python3 film.py OUT.mp4 | python3 film.py SHEET.png t,t,t"""
import sys,os; AR=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s2")
from kadrai_v3 import *; import kadrai_v3 as KV, build as S, going_up as GU, namas5x5_v3 as NE, subprocess, math
FPS=30; OWD=int(os.environ.get("OW","540")); CW,CH_=1080,1920
# ---------- the same drawing helpers, working only where there is ink (same pixels, much faster)
def _paint(im,fn,s=Z):
    h,w=im.shape[:2]; f=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(f); c.scale(s,s); c.set_line_join(1); c.set_line_cap(1); fn(c); f.flush(); a=np.ndarray((h,w,4),np.uint8,f.get_data()); x,y,ww,hh=cv2.boundingRect(a[...,3])
    if not ww: return im
    a=a[y:y+hh,x:x+ww].astype(np.float32); r=im[y:y+hh,x:x+ww]; im=im if im.flags.writeable else im.copy(); im[y:y+hh,x:x+ww]=r*(1-a[...,3:]/255)+a[...,:3]; return im
def _stick(im,p,k,px,py,x,y,rot=0,flip=False,z=Z):
    if flip: p=p[:,::-1]; px=p.shape[1]-px
    k*=z; f=1.
    if k>1.3: p=up(p.copy(),k); f,k=k,1.
    M=cv2.getRotationMatrix2D((px*f,py*f),rot,k); M[0,2]+=x*z-px*f; M[1,2]+=y*z-py*f; h,w=p.shape[:2]; q=M@np.float64([[0,w,0,w],[0,0,h,h],[1,1,1,1]]); H_i,W_i=im.shape[:2]
    x0,y0=max(0,int(q[0].min())-2),max(0,int(q[1].min())-2); x1,y1=min(W_i,int(q[0].max())+3),min(H_i,int(q[1].max())+3)
    if x1<=x0 or y1<=y0: return im
    M[0,2]-=x0; M[1,2]-=y0; a=cv2.warpAffine(p,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR); im=im if im.flags.writeable else im.copy(); im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-a[...,3:])+a[...,:3]; return im
# callers that keep the picture they gave (o=im.copy() patterns) hand over copies themselves, but who()/room_robot() compare old and new: give them a fresh copy
def paint(im,fn,s=Z): return _paint(im,fn,s)
def stick(im,*a,**k): return _stick(im,*a,**k)
for m in (S,KV): m.stick=stick; m.paint=paint
GU.stick=lambda im,*a,**k:_stick(im.copy(),*a,**k); GU.paint=lambda im,fn,s=Z:_paint(im.copy(),fn,s)
TVR=[0]; GU.ruby=lambda n: lips(TVR[0])
# ---------- time helpers
cl=lambda u:min(max(u,0.),1.); es=lambda u:(lambda u:u*u*(3-2*u))(cl(u)); eo=lambda u:1-(1-cl(u))**3; ei=lambda u:cl(u)**2.2
def at_time(L,t):
    """(start, value) list: the last one begun"""
    v=L[0][1]
    for a,b in L:
        if t>=a-1e-6: v=b
    return v
# ---------- the lift: start, end, floor to, kind
LIFT=[(1.62,1.88,RY[1],"hit"),(2.52,2.92,RY[4],"slam"),(5.50,5.84,RY[3],"hit"),(7.55,8.62,RY[2],"creep"),(11.02,11.22,RY[2]+118,"drop"),(11.34,11.76,RY[1],"hit"),(13.90,14.10,RY[1]-16,"creep"),(14.42,14.74,RY[0],"hit")]
def liftY(t):
    y=RY[0]
    for a,b,to,k in LIFT:
        if t>=b:
            y=to
            if k in("hit","slam"): u=t-b; A=9 if k=="slam" else 6; y+=(1 if k=="slam" else -1)*A*math.exp(-u*13)*math.cos(u*46)*(u<.5)
        elif t>=a: u=(t-a)/(b-a); y=y+(to-y)*(u+.035*math.sin(u*2*math.pi*5) if k=="creep" else ei(u)*.55+es(u)*.45 if k!="drop" else ei(u)); break
    return y
def hop(t):
    """how high the rider is off the floor: thrown up when the lift stops dead, hanging when it drops away"""
    for a,b,to,k in LIFT:
        if k=="hit" and b<=t<b+.30: u=(t-b)/.30; return 30*4*u*(1-u)
        if k=="hit" and b+.30<=t<b+.44: u=(t-b-.30)/.14; return 6*4*u*(1-u)
        if k=="drop":
            if a<=t<b: return 26*eo((t-a)/.10)
            if b<=t<b+.10: return 26*(1-(t-b)/.10)
    if 8.64<=t<8.84: u=(t-8.64)/.20; return 14*4*u*(1-u)
    if 3.84<=t<4.04: u=(t-3.84)/.20; return 18*4*u*(1-u)
    return 0.
# ---------- who stands how, when
FIL=[(2.96,"walk"),(3.34,"rope"),(3.84,("reakcijos",5,158)),(4.62,("tarp",6,160)),(5.02,("reakcijos",5,158)),(5.28,("reakcijos",4,158)),(5.50,("tarp",12,150)),(5.84,("tarp",4,158)),(6.14,("reakcijos",5,158)),(6.44,("reakcijos",5,158)),(6.62,("reakcijos",12,142)),(7.02,("tarp",12,150)),(7.36,("reakcijos",12,142)),
 (8.64,("tarp",4,158)),(8.90,("tarp",1,160)),(9.16,("tarp",3,160)),(10.20,("tarp",4,158)),(10.56,("reakcijos",14,156)),(11.02,("tarp",10,166)),(11.34,("tarp",12,150)),(11.76,("tarp",4,158)),(12.04,("tarp",5,158)),(12.30,"shake"),(14.10,("reakcijos",14,156)),(14.42,("tarp",12,150)),(14.74,("tarp",4,158)),(15.02,("reakcijos",1,160)),(16.90,("reakcijos",13,156)),(17.38,"bag")]
CAINW=[(2.40,16),(3.5,16)]
DET=[(5.84,4),(6.20,3),(7.50,8),(8.30,2)]
RUBS=[0,1,2,1]
# ---------- windows as patches
DARK=S.scene(RY[0],None,(),rub=False,lamp=None); BASE=PL.copy(); WC={}
for i in range(3):
    for j in range(5):
        if not(i==2 and j==4): s_=win(BASE,i,j,1); g_=BASE[s_].mean(2,keepdims=True); BASE[s_]=np.float32((58,34,24))*.80+(g_*.6+BASE[s_]*.4)*.10
def patch(i,j,key,f,act):
    k=(i,j,key,act)
    if k not in WC:
        im=f(PL.copy(),key); q=im[win(im,i,j,1)]; WC[k]=(q if act else q*.50+np.float32((58,34,24))*.16).copy()
    return WC[k]
@S.once
def valep(n):
    """Mr. Vale's other drawings, brought to the size and place of the one in the window (his hand up)"""
    b=NE.vale_wave(); x0,y0,x1,y1=box(b); p=flat(PK+n+".png").copy()
    if n!="vale_zemyn_telefonas": p[:75,:110]=0
    return p
VK=.25
def vale(im,n):
    if n=="vale_moja": return GU.who("vale",im,1,2)
    o=im.copy(); p=valep(n); x0,y0,x1,y1=box(p); r0=box(NE.vale_wave()); top=b_(2)-14+(r0[1]-395)*.34
    if n=="vale_zemyn_telefonas": p=p.copy(); p[int(y0+(y1-y0)*.845):]=0; k=VK*616/305*.97; im=_stick(im,p,k,(x0+x1)/2-8,y0,CX[1]+84,top+3)
    else: im=_stick(im,p,VK,(x0+x1)/2,y0,CX[1]+92,top)
    im=GU.front(im,1,2,rm(1,2,VDESK)); o[win(im,1,2)]=im[win(im,1,2)]; return o
def otto(im,key):
    n,b,dx=key; o=im.copy(); im=_stick(im.copy(),rgba(PK+n),.19,500,990,CX[1]+66+dx,b_(4)+2)
    if b: im=_paint(im,lambda c_:([(c_.move_to(CX[1]+x0,RY[4]+y0),c_.line_to(CX[1]+x1,RY[4]+y1)) for x0,y0,x1,y1 in (((140,60,152,48),(146,76,162,74),(140,92,152,102)) if b==1 else ((138,50,146,36),(148,66,164,58),(146,86,162,90)))],c_.set_source_rgb(1,1,1),c_.set_line_width(6),c_.stroke()))
    o[win(im,*OT,1)]=im[win(im,*OT,1)]; return o
def cainw(im,key):
    n,x=key; o=im.copy(); im=man(im.copy(),cainp(n),172,CX[2]+x,b_(1)-4); o[win(im,2,1)]=im[win(im,2,1)]; return o
def robw(im,key):
    bg,dy,say_=key; GU_=S.room_robot
    o=im=S.glow(im,2); im=_stick(im.copy(),robot(),.088,625,2100,CX[2]+58,b_(0)+6-dy); im=GU.front(im,2,0,rm(2,0,TABLE))
    if bg: im=_stick(im,bag(),.094,600,690,CX[2]+110,b_(0)-22)
    o[win(im,2,0)]=im[win(im,2,0)]; return o
def windows(im,t):
    n=int(round(t*FPS))//2; L=[]
    bag_here=.44<=t<17.38; dy=0
    if .44<=t<.58: dy=(7,3)[int((t-.44)/.07)]
    L.append((2,0,(bag_here,dy,0),robw,t<2.4 or t>=14.42))
    if t>=2.06:
        home=2.44<=t<12.04 or t>=14.44
        if home: key=(16,88) if t<11.78 else (11,88) if t<12.04 else (4,88); L.append((2,1,key,cainw,t<3.3 or 11.76<=t<14.74))
        else: L.append((2,1,"empty",lambda im,k:im,True))
    if t>=3.80:
        bz=3.80<=t<4.58 or 5.0<=t<5.48; key=("otto_graztas.png",1+n%2 if bz else 0,(n%2)*3 if bz else 0) if bz or t<4.0 else ("otto_mirkteli.png",0,0) if 4.66<=t<4.98 else ("otto_graztas.png",0,0); L.append((1,4,key,otto,t<5.55))
    if t>=5.84:
        a=t<7.9; L.append((1,3,at_time(DET,t),lambda im,k:GU.who("must",im,1,3,k),a)); v=RUBS[(n//5)%4] if a else 0
        def tvf(im,k): TVR[0]=k; return GU.who("tv",im,2,3)
        L.append((2,3,v,tvf,a))
    if t>=8.64:
        L.append((1,2,at_time([(8.64,"vale_puodelis"),(9.62,"vale_moja"),(10.80,"vale_zemyn_telefonas")],t),vale,t<11.30))
    for i,j,k,f,a in L: im[win(im,i,j,1)]=patch(i,j,k,f,a)
    return im
# ---------- lift and the people in it
def shaft_clip(im,keep,y):
    """nothing of the rider outside the cabin's own glass"""
    x0,x1=int((LX+6)*Z),int((LX+LW-6)*Z); return x0,x1
def house_at(t):
    """the house in its own 2160x3840 picture at time t"""
    im=windows(BASE.copy(),t); y=liftY(t); h=hop(t); door=None; n=int(round(t*FPS))//2
    if t<1.50: door=0
    elif 1.94<=t<2.44 or 12.0<=t<14.36: door=1
    elif t>=14.90: door=0
    im=GU.cabin(im,y) ; im=S.doorway(im,door) if door is not None else im
    fl=y+WH+1
    # Cain: throws it, points, rides one floor, goes in
    if t<2.44:
        if t<1.60:
            p=5 if t<.60 else 10 if t<1.20 else 16; im=man(im,cainp(p),172 if p!=5 else 160,XC+(-6 if p==5 else 2),fl)
        elif t<1.94: p=8 if 0 else 11; im=man(im,cainp(16 if t<1.88 else 11),172,XC,fl-hop(t))
        else: u=(t-1.94)/.5; im=man(im,cainp(6),170,XC-(XC-CX[2]-90)*es(u),fl-abs(math.sin(u*math.pi*3))*5)
    if t<.44:
        u=t/.44; u0=.14+.86*u; x=CX[2]+196+(CX[2]+110-CX[2]-196)*u0; yb=b_(0)-22-62*4*u0*(1-u0)*.9-58*(1-u0); k=.118+(.094-.118)*u0
        r=-16-344*u0; im=_stick(im,bag(),k,600,600,x,yb-12,r)
        im=_paint(im,lambda c_:([(c_.move_to(x+46+d,yb-24+e),c_.line_to(min(x+84+d,LX+120),yb-30+e-4)) for d,e in ((0,-22),(6,0),(0,22))],c_.set_source_rgba(1,1,1,.95*(1-u*.5)),c_.set_line_width(6),c_.stroke()))
    if .44<=t<.62:
        q=(t-.44)/.18; im=_paint(im,lambda c_:([(c_.move_to(CX[2]+110+s*(58+20*q),b_(0)-26-a),c_.line_to(CX[2]+110+s*(74+26*q),b_(0)-32-a*1.6)) for s in(-1,1) for a in (0,18)],c_.set_source_rgba(1,1,1,1-q),c_.set_line_width(6),c_.stroke()))
    # the fall: speed lines over the empty cabin
    for a,b,to,k in LIFT:
        if a+.06<t<b and k!="creep":
            s=1 if to>y else -1; yy=y-26 if s>0 else y+WH+26; im=_paint(im,lambda c_:([(c_.move_to(x,yy-s*d),c_.line_to(x,yy-s*(d+l))) for x,d,l in ((LX+36,0,80),(LX+74,20,110),(LX+112,6,70))],c_.set_source_rgba(1,1,1,.85),c_.set_line_width(6),c_.stroke()))
    if 2.92<=t<3.2:
        q=(t-2.92)/.28; im=_paint(im,lambda c_:([(c_.save(),c_.translate(LX+LW/2+s*(70+34*q),b_(4)+2-8*q),c_.scale(1,.55),c_.arc(0,0,(16-d)*(1-q*.4),0,7),c_.restore(),c_.set_source_rgba(.86,.88,.95,.85*(1-q)),c_.fill()) for s in (-1,1) for d in (0,5)]))
    # Filipe
    if t>=2.96: im=filipe(im,t,y,fl,n)
    act=at_lamp(t); im=_paint(im,lambda c_:(lamps(c_,t,door,act)))
    return car(im)
def at_lamp(t): y=liftY(t); return int(np.argmin([abs(y-r) for r in RY]))
def lamps(c_,t,door,lamp):
    for j in range(5):
        if j!=door: c_.arc(LM,RY[j]+WH/2,9,0,7); fill(c_,(1,.83,.25) if j==lamp else (.20,.24,.36),4)
    x=LX+LW/2; s=1 if t>=3.2 and not 11.0<t<11.3 else -1; c_.move_to(x,76-s*14); c_.line_to(x+20,76+s*12); c_.line_to(x-20,76+s*12); c_.close_path(); fill(c_,(1,.83,.25),5)
def filipe(im,t,y,fl,n):
    k=at_time(FIL,t); h=hop(t)
    def clipped(f):
        x0=int((LX+9)*Z); o=im[:, :x0].copy(); q=f(im); q[:,:x0]=o; return q
    if k=="walk": u=(t-2.96)/.38; p=F("reakcijos",16) if n%4<2 else F("tarp",12); return clipped(lambda q: man(q,p,158 if n%4<2 else 156,XC-120*(1-eo(u)),fl,False))
    if k=="rope": return man(im,fil(RIDER),160,XC,fl)
    if k=="shake":
        a=(0,-7,0,7)[n%4] if 12.34<=t<13.90 else 0; lift_c=-(y-RY[1]) if t>=13.90 else 0
        im=man(S.coil(im,LX+LW-30,fl-7,18),F("reakcijos",3),158,XC-3,fl+1+a,True)
        if t<12.34: u=(t-12.04)/.3; return im
        return stick(im,cainp(2),172/231,97,120,XC-29,fl-4-172*(231-120)/231+a*.9)
    ropeon=t>=3.84; rh=max(0,h-8) if ropeon else 0
    if k=="bag":
        im=man(im,F("reakcijos",16),164,XC-34,fl,True); im=S.coil(im,LX+LW-36,fl-7,20); sw=(0,5,0,-5)[(n//3)%4] if t<18.4 else 0; r=-22*(1-eo((t-17.38)/.18)); return stick(im,bag(),.100,600,520,XC-S.BX,b_(0)-S.BY-abs(r)*.9,-4+sw+r)
    s,p,hh=k; x=XC
    if s=="reakcijos" and p==12 and 7.55<t<8.62: x=XC+(2 if n%4<2 else -2)
    jit=0
    if (s,p)==("reakcijos",5) and (3.84<=t<4.6 or 5.0<=t<5.3): jit=(n%2)*3
    if (s,p)==("reakcijos",1) and t<16.4: jit=(n//2%2)*2
    im=S.coil(im,LX+LW-42,fl-7-rh,20)
    return man(im,F(s,p),hh,x+jit,fl-h,True)
def cain_step(im,t,y):
    """he runs out to shake the hand; afterwards he drops back to his own floor"""
    if 12.04<=t<12.34: u=(t-12.04)/.30; return man(im,cainp(7),170,CX[2]+88+(XC-62-CX[2]-88)*es(u),b_(1)-4)
    if 14.10<=t<14.44: u=(t-14.10)/.10; return man(im,cainp(3 if t<14.2 else 4),172,CX[2]+110,b_(1)-4-14*(1-cl(u)))
    return im
# ---------- camera
def cam_goal(t):
    y=liftY(t); H=640*16/9; off=WH/2-(160 if y>RY[3]+110 else 30*0); g=y+off-.52*H
    if t<1.5: g=0
    return min(max(0,g),1920-H)
N=int(round(24.4*FPS)); CY=[0.]
for n_ in range(1,N): g_=cam_goal(n_/FPS); CY.append(CY[-1]+(g_-CY[-1])*.30)
def zoomf(t): return es((t-.10)/.50) if t<5 else 1-es((t-18.55)/.55)
def shake(t):
    for t0,a in ((.44,7),(2.92,13),(5.84,7),(11.76,8),(14.74,5),(1.88,5)):
        if t0<=t<t0+.32: u=t-t0; return a*math.exp(-u*11)*math.cos(u*60)
    return 0.
# ---------- bubbles, in the picture's own 1080 units
def bub(im,t,x,y,w,h,size,tip):
    bx=min(max(tip[0],x+60),x+w-60); B=(bx,y+h) if tip[1]>y+h else (bx,y) if tip[1]<y else ((x+w if tip[0]>x+w else x),y+h/2); old=S.paint; S.paint=lambda i,f,s=1:_paint(i,f,1); im=S.say(im,t,x,y,w,h,tip,size,B); S.paint=old; return im
LINES=[("Guard this.",.66,1.56,330,700,570,175,96,lambda t:(XC-6,RY[0]+WH-14)),("Shh!",6.46,7.40,60,560,360,200,120,lambda t:(506,866)),("Not impressed.",9.66,10.90,30,560,600,180,84,lambda t:(492,652)),("Vote Cain!",12.50,13.84,330,1090,540,190,96,lambda t:(798,604)),("Zero results.",16.16,17.30,30,760,560,180,88,lambda t:(CX[2]+30,b_(0)-64)),("Perfetto.",17.56,18.56,560,760,440,190,100,lambda t:(858,388))]
# ---------- the mirror
LP="/home/claude/animator/uptimez/season-2/ruby-tv/01-otto/film/lips.py"; src=open(LP).read(); _g=dict(math=math,np=np,cairo=cairo); import re
i0=src.index("POSE = {"); i1=src.index("SND ="); exec(src[i0:i1],_g); i0=src.index("LINE_, LIPC"); i1=src.index("\ndef ",src.index("def draw_ruby")+5); exec(src[i0:i1],_g); POSE,draw_ruby=_g["POSE"],_g["draw_ruby"]
_c=S.head()[556:572,440:506,:3].reshape(-1,3); _c=np.median(_c[(_c[:,2]>120)&(_c[:,1]<70)],0)/255; _g["LIPC"]=(_c[2],_c[1],_c[0])        # her lipstick, off the drawing itself
HEADS={}
def headm(m):
    """her head with another mouth: '' her own shut lips, 'kiss' R21's, else a talking shape in her canon lips"""
    if m in HEADS: return HEADS[m]
    h=S.head().copy()
    if m:
        cx,cy=473,563
        Y,X=np.mgrid[:h.shape[0],:h.shape[1]]; r=np.hypot((X-cx)/84.,(Y-cy)/37.); a=np.clip((1.12-r)/.12,0,1)[...,None]; sk=np.median(h[600:612,440:500,:3].reshape(-1,3),0); h[...,:3]=h[...,:3]*(1-a)+sk*a
        p=np.array(MO[m][0],float); kx=MO[m][1]
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,(h.shape[1])*3,(h.shape[0])*3); c=cairo.Context(s); c.scale(3,3); c.translate(cx,cy-6); c.scale(kx,kx); draw_ruby(c,p); s.flush(); q=np.ndarray((h.shape[0]*3,h.shape[1]*3,4),np.uint8,s.get_data()).astype(np.float32); q=cv2.resize(q,(h.shape[1],h.shape[0]),interpolation=cv2.INTER_AREA); al=q[...,3:]/255; h[...,:3]=h[...,:3]*(1-al)+q[...,:3]
    HEADS[m]=h; return h
MO={"M":(POSE["M"],.52),"P":((62,20,8,0,24,0,0,0,2),.52),"R":(POSE["R"],.60),"F":(POSE["F"],.56),"E":(POSE["E"],.56),"C":(POSE["C"],.56),"grin":(POSE[""],.58),"E2":((98,19,13,22,24,20,0,8,0),.56)}
MB={}
def mirror_bg(k):
    """what stands behind her in the glass: the lit top floor, he has the bag and is pleased"""
    if k not in MB: MB[k]=house_at(18.9+k*.2)[:,::-1].copy()
    return MB[k]
def refl(hk,hx,hy,rk,rx,ry,m,k):
    M=np.float32([[hk/Z,0,hx-(1080-778)*hk],[0,hk/Z,hy-(RY[0]+WH/2)*hk]]); im=cv2.warpAffine(mirror_bg(k),M,(1080,1920),flags=cv2.INTER_AREA,borderValue=(104,52,24))*.90
    im[:]=at_(im,headm(m)[:,::-1],rk,(1080-473,563),rx,ry); return im
MT=20.10; CU=22.10; RL=22.72                                   # mirror, close-up, "Perfect."
MOUTH=[(0,""),(20.72,"P"),(21.00,"M"),(21.16,"P"),(21.44,""),(21.70,"grin"),(CU,"M"),(CU+.20,"P"),(CU+.42,"M"),(RL-.03,"M"),(RL+.07,"R"),(RL+.20,"F"),(RL+.30,"E"),(RL+.40,"C"),(RL+.52,"E2"),(RL+.62,"grin")]
def mirror(t):
    n=int(round(t*FPS))//2; m=at_time(MOUTH,t); u=t-MT
    if t<CU:
        r=6+34*(1-eo(u/.24))*1.0-7*es((t-21.40)/.20); dy=620*(1-eo(u/.24)); x,y=540,760+dy; lean=10*es((t-20.62)/.16)*(1-es((t-21.44)/.2))
        return S.mirror(refl(1.55,500+lean,500+dy,.74+.03*es((t-20.62)/.16),560+lean,1010+dy-lean*1.5,m,(n//5)%2),r,x,y)
    v=t-CU; nod=8*math.exp(-abs(t-RL-.12)*9); im=S.mirror(refl(1.55,420,-250,3.3,540,735+nod,m,0),-10+1.5*eo(v/.3),540,760)
    if 23.50<=t<24.0:                                        # the smile is approved
        q=(t-23.5)/.5; R=70*math.sin(math.pi*q); X,Y=640,742
        im=_paint(im,lambda c_:(c_.translate(X,Y),c_.rotate(.5*q),[(c_.line_to(a*math.cos(k*math.pi/4),a*math.sin(k*math.pi/4))) for k in range(8) for a in (R if k%2==0 else R*.22,)],c_.close_path(),c_.set_source_rgb(1,1,1),c_.fill_preserve(),c_.set_source_rgb(*INK),c_.set_line_width(5),c_.stroke()),1)
    if t>=RL-.03: im=bub(im,"Perfect.",60,1235,420,140,84,(430,905))
    return im
# ---------- one picture
def frame(f):
    t=f/FPS
    if t>=MT: return np.clip(mirror(t),0,255).astype(np.uint8)
    im=cain_step(house_at(t),t,0); z=zoomf(t); W_=1080*(640/1080)**z; f_=(1080-W_)/(1080-640); H_=W_*16/9; x0=395*f_; y0=CY[f]*f_+shake(t)*(.4+.6*z); y0=min(max(0,y0),1920-H_); s=1080/W_/Z
    q=cv2.warpAffine(im,np.float32([[s,0,-x0*Z*s],[0,s,-y0*Z*s]]),(CW,CH_),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if 14.95<=t<16.12: q=scan(q,t,x0,y0,s*Z)
    k=1080/W_; sr=k**3.4
    if sr<6:                                                # Ruby is near us: the camera goes past her
        p=lips(RUBS[(f//2//4)%4]); X=(842-x0-W_/2)*sr+540; Y=(1925-y0-H_/2)*sr+960; q=_stick(q,p,.37*sr,463,1780,X,Y,z=1) if Y-700*sr<1920 and X-160*sr<1080 else q
    for tx,a,b,x,y,w,h,size,tip in LINES:
        if a<=t<b: px,py=tip(t); q=bub(q,tx,x,y,w,h,size,((px-x0)*k,(py-y0)*k))
    return np.clip(q,0,255).astype(np.uint8)
def scan(q,t,x0,y0,k):
    u=(t-14.95)/1.17; v=.5-.5*math.cos(u*2*math.pi*1.5); yb=RY[0]+22+v*(WH-50); P=lambda x,y:((x-x0)*k,(y-y0)*k)
    def f(c): c.move_to(*P(CX[2]+88,RY[0]+62)); c.line_to(*P(LX+LW-20,yb-26)); c.line_to(*P(LX+LW-20,yb+26)); c.close_path(); c.set_source_rgba(.35,.95,1,.40); c.fill(); c.move_to(*P(LX+14,yb)); c.line_to(*P(LX+LW-20,yb)); c.set_source_rgba(.80,1,1,.95); c.set_line_width(9); c.stroke()
    return _paint(q,f,1)
if __name__=="__main__":
    if AR[0].endswith(".png"):
        T=[]
        for x in AR[1].split(","):
            a=cv2.resize(frame(int(round(float(x)*FPS))),(300,533),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,526),0,.6,(0,255,255),2); T.append(a)
        T+=[T[0]*0]*(-len(T)%8); cv2.imwrite(AR[0],np.vstack([np.hstack(T[i:i+8]) for i in range(0,len(T),8)])); sys.exit()
    a,b=(int(x) for x in AR[1].split("-")) if len(AR)>1 else (0,N); oh=OWD*16//9
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","ffv1",AR[0]],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(cv2.resize(frame(f),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close(); p.wait()
