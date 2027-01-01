"""Going Up (money heist 2), the moving draft.   . /tmp/cv/env.sh; OW=540 python3 film.py OUT.mp4 | python3 film.py SHEET.png t,t,t"""
import sys,os; AR=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s2")
from kadrai_v3 import *; import kadrai_v3 as KV, build as S, going_up as GU, namas5x5_v3 as NE, subprocess, math, laikas as LK; sys.path.insert(0,'/home/claude/ag/heist/serijos'); import bendra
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
# ---------- the lift: the painted cabin cut along its own outline; whoever rides it stands inside, behind its posts and beam
GC_=(789,1069,929,1268); IN_=(808,22,909,197)              # cabin's outer edge in the painting; its opening: x0, from the cabin's top, x1, to
CAB2=GU.P0[GC_[1]*Z:GC_[3]*Z,GC_[0]*Z:GC_[2]*Z].copy()
_q=(slice((RY[4]+76)*Z,(RY[4]+110)*Z),slice((LM-14)*Z,(LM+14)*Z)); PL[_q]=GU.P0[_q]
def cabin2(im,y): Y=int(round((y-6)*Z)); im[Y:Y+CAB2.shape[0],GC_[0]*Z:GC_[2]*Z]=CAB2; return im
def inside(im,y,f):
    """f draws on the picture; only what falls into the cabin's opening stays"""
    zy=slice(max(0,int((y-130)*Z)),int((y+330)*Z)); zx=slice(540*Z,1080*Z); old=im[zy,zx].copy(); im=f(im); Y=int(round((y-6)*Z)); a,b,c_,d=IN_; q=im[Y+b*Z:Y+d*Z,a*Z:c_*Z].copy(); im[zy,zx]=old; im[Y+b*Z:Y+d*Z,a*Z:c_*Z]=q; return im
def inwin(im,i,j,f):
    old=im.copy(); im=f(im); s=win(im,i,j,5); q=im[s].copy(); im=old; im[s]=q; return im
LIT=S.once(lambda: bendra.light(bag)())
_d=cv2.imread(ME+"ieina/001.png")[150:1100,922:1182]; _w,_h=int((764-598)/2*Z),int((1282-1116)*Z); _d=cv2.resize(_d,(_w,_h),interpolation=cv2.INTER_AREA).astype(np.float32); PL[1116*Z:1116*Z+_h,598*Z:598*Z+2*_w]=np.hstack([_d[:,::-1],_d])
# ---------- time helpers
cl=lambda u:min(max(u,0.),1.); es=lambda u:(lambda u:u*u*(3-2*u))(cl(u)); eo=lambda u:1-(1-cl(u))**3; ei=lambda u:cl(u)**2.2
def at_time(L,t):
    """(start, value) list: the last one begun"""
    v=L[0][1]
    for a,b in L:
        if t>=a-1e-6: v=b
    return v
# ---------- the lift: start, end, floor to, kind
LIFT=[(1.62,1.88,RY[1],"hit"),(2.52,2.92,RY[4],"slam"),(5.50,5.84,RY[3],"hit"),(7.55,8.62,RY[2],"creep"),(11.02,11.22,RY[2]+118,"drop"),(11.34,11.76,RY[1],"hit"),(14.42,14.74,RY[0],"hit")]
def liftY(t):
    y=RY[0]
    for a,b,to,k in LIFT:
        if t>=b:
            y=to
            if k in("hit","slam"): u=t-b; A=(9 if t<2.955 else 0) if k=="slam" else 6; y+=(1 if k=="slam" else -1)*A*math.exp(-u*13)*math.cos(u*46)*(u<.5)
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
FIL=[(2.96,"walk"),(3.34,("tarp",1,158)),(3.84,("reakcijos",5,158)),(4.62,("tarp",6,160)),(5.02,("reakcijos",5,158)),(5.28,("reakcijos",4,158)),(5.50,("tarp",12,150)),(5.84,("tarp",4,158)),(6.14,("reakcijos",5,158)),(6.44,("reakcijos",5,158)),(6.62,("reakcijos",12,142)),(7.02,("tarp",12,150)),(7.36,("reakcijos",12,142)),
 (8.64,("tarp",4,158)),(8.90,("tarp",1,160)),(9.16,("tarp",3,160)),(10.20,("tarp",4,158)),(10.56,("reakcijos",14,156)),(11.02,("tarp",10,166)),(11.34,("tarp",12,150)),(11.76,("tarp",4,158)),(12.04,("tarp",5,158)),(12.18,"pull"),(12.46,"away"),(14.06,"back"),(14.20,("reakcijos",14,156)),(14.42,("tarp",12,150)),(14.74,("tarp",4,158)),(15.02,("reakcijos",1,160)),(16.66,("reakcijos",13,156)),(17.02,"away"),(17.74,"bag")]
CAINW=[(2.40,16),(3.5,16)]
DET=[(5.84,214),(6.40,212),(7.50,213),(8.30,211)]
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
@S.once
def S4(n): return rgba("/home/claude/ag/heist/serijos/s4/lapas/fk_%d.png"%n)
def mus(im,n,k=.345):
    """Mr. Mustard, the television detective, in his armchair (sheets of 1 Jan 20:40)"""
    o=im.copy(); X,Y=GU.ch(748,492); p=S4(n); h,w=p.shape[:2]; im=_stick(im.copy(),p,k,w*{211:.34,212:.42,213:.36,214:.42}[n],h*(.62 if n==211 else .70),X-4,Y+4); im=GU.front(im,1,3,[GU.ch(*q) for q in ((594,452),(700,452),(728,470),(737,500),(737,612),(600,612))]); o[win(im,1,3)]=im[win(im,1,3)]; return o
def otto(im,key):
    n,b,dx=key; o=im.copy(); p=S4(228 if "mirk" in n else 226 if b==1 else 221); im=_stick(im.copy(),p,.455,p.shape[1]*.5,p.shape[0],CX[1]+70+dx,b_(4)-5); b=0
    if b: im=_paint(im,lambda c_:([(c_.move_to(CX[1]+x0,RY[4]+y0),c_.line_to(CX[1]+x1,RY[4]+y1)) for x0,y0,x1,y1 in (((140,60,152,48),(146,76,162,74),(140,92,152,102)) if b==1 else ((138,50,146,36),(148,66,164,58),(146,86,162,90)))],c_.set_source_rgb(1,1,1),c_.set_line_width(6),c_.stroke()))
    o[win(im,*OT,1)]=im[win(im,*OT,1)]; return o
def cainw(im,key):
    n,x=key; o=im.copy(); im=man(im.copy(),cainp(n),172,CX[2]+x,b_(1)-4); o[win(im,2,1)]=im[win(im,2,1)]; return o
RK=.066; RX_=42; DT=46; BK=.060                                # the robot at three quarters of its old size; where it stands; the desk's height; the bag on it
BGX,BGY=CX[2]+84,b_(0)-5-DT+1                                 # where the bag stands (its foot)
def eyes(look=0.,l=1.,r=1.,red=False):
    """the robot with its face drawn again: look -1..1 to the side, l and r how far each eye is open; the smile never leaves"""
    k=("eyes",round(look,2),round(l,2),round(r,2),red)
    if k not in WC:
        p=robot().copy(); h,w=p.shape[:2]
        def f(c):
            c.save(); c.translate(625,690); c.scale(395,340); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.097,.129,.255); c.fill(); C_=(.71,.97,1.)
            for x0,o in ((425,l),(748,r)):
                x=x0+115*look; R_=102
                if o>.12: c.save(); c.rectangle(x-R_-9,640-R_*(2*o-1),2*R_+18,2*R_+40); c.clip(); c.arc(x,640,R_,0,7); c.set_source_rgb(*C_); c.fill(); c.restore()
                if o<.95:
                    c.set_source_rgb(*C_); c.set_line_width(34); y=640-R_*(2*o-1)
                    if o<=.12: c.new_path(); c.save(); c.translate(x,604); c.scale(R_,58); c.arc(0,0,1,.12,3.02); c.restore(); c.stroke()
                    else: c.move_to(x-R_,y); c.line_to(x+R_,y); c.stroke()
            c.set_source_rgb(*C_); c.set_line_width(44); c.new_path(); c.save(); c.translate(625+30*look,858); c.scale(124,70); c.arc(0,0,1,.10,3.04); c.restore(); c.stroke()
            if red: c.arc(625,122,150,0,7); c.set_source_rgba(1,.25,.2,.45); c.fill()
            c.arc(625,122,72,0,7); c.set_source_rgb(*((1,.28,.22) if red else (1,.82,.25))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke()
        sf_=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(sf_); c.set_line_cap(1); f(c); sf_.flush(); a=np.ndarray((h,w,4),np.uint8,sf_.get_data()).astype(np.float32); al=a[...,3:]/255; WC[k]=(p*(1-al)+np.dstack([a[...,:3],al])).astype(np.float32)
    return WC[k]
def desk(c):
    """his desk, up to a man's thigh: top, front, two legs of shade"""
    x0,x1,y=CX[2]-4,CX[2]+122,b_(0)-5-DT
    c.rectangle(x0,y+9,x1-7-x0,DT+8); fill(c,(.50,.27,.13),4); c.rectangle(x0+14,y+18,x1-44-x0,DT); c.set_source_rgb(.43,.22,.10); c.fill(); c.rectangle(x0-4,y,x1+4-x0,10); fill(c,(.82,.50,.24),4)
def floor_(c): c.rectangle(CX[2],b_(0)-34,WW,40); fill(c,(.30,.17,.12),0); c.move_to(CX[2],b_(0)-34); c.line_to(CX[2]+WW,b_(0)-34); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
def robw(im,key):
    bg,dy,e,lean=key; o=im=S.glow(im,2); im=_paint(im.copy(),floor_); im=_stick(im,eyes(*e),RK,625,2110,CX[2]+RX_-lean,b_(0)-27-dy); im=_paint(im,desk)
    if bg: im=_stick(im,bag(),BK,600,812,BGX,BGY)
    o[win(im,2,0)]=im[win(im,2,0)]; return o
def robot_eyes(t):
    """what the robot does: nothing, until the beep; then it looks, and looks away for good"""
    if 17.02<=t<17.74:
        u=(t-17.02)/.72*4.10
        if u<1.22: return (0,1,1)
        if u<1.54: return (0,1,1,int((u-1.22)/.08)%2==0)
        if u<1.64: return (.5,1,1)
        if u<2.10: return (1,1,1)                           # the two of them look at each other
        if u<2.18: return (1,.55,.55)
        if u<3.34: return (.6,.05,.05)                       # it has seen nothing
        if u<3.42: return (.9,.05,.45)
        if u<3.86: return (1,.05,1)                          # one eye, to check
        return (.6,.05,.05)
    if 17.74<=t<18.30: return (.6,.05,.05)
    if 18.30<=t: return (0,1,1)
    if 14.95<=t<16.16: return (.8,1,1)
    return (0,.05,.05) if 2<t<14 and (t%3.3)<.10 else (0,1,1)
def windows(im,t):
    n=int(round(t*FPS))//2; L=[]
    bag_here=.44<=t<17.02+2.62*.72/4.10; dy=0; lean=round(20*(1-es((t-.30)/.16))) if t<.46 else 0
    if .44<=t<.58: dy=(7,3)[int((t-.44)/.07)]
    L.append((2,0,(bag_here,dy,robot_eyes(t),lean),robw,t<2.4 or t>=14.42))
    if t>=2.06:
        home=2.44<=t<12.04 or t>=14.44
        if home: key=(16,88) if t<11.78 else (11,88) if t<12.04 else (4,88); L.append((2,1,key,cainw,t<2.955 or 11.76<=t<14.74))
        else: L.append((2,1,"empty",lambda im,k:im,True))
    if t>=3.80:
        bz=3.80<=t<4.58 or 5.0<=t<5.48; key=("otto_graztas.png",1+n%2 if bz else 0,(n%2)*3 if bz else 0) if bz or t<4.0 else ("otto_mirkteli.png",0,0) if 4.66<=t<4.98 else ("otto_graztas.png",0,0); L.append((1,4,key,otto,t<5.55))
    if t>=5.84:
        a=t<7.9; L.append((1,3,at_time(DET,t),mus,a)); v=RUBS[(n//5)%4] if a else 0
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
    im=windows(BASE.copy(),t); y=liftY(t); n=int(round(t*FPS))//2; fl=y+WH-2; im=cabin2(im,y)
    # Cain: throws it, points, rides one floor, runs home (behind the wall between the lift and his window)
    if t<2.14:
        def f(q):
            if t<1.60: p=5 if t<.60 else 10 if t<1.20 else 16; return man(q,cainp(p),158 if p!=5 else 150,XC+(4 if p==5 else 0),fl)
            if t<1.94: return man(q,cainp(16 if t<1.88 else 11),158,XC,fl-hop(t))
            return man(q,cainp(6),158,XC-130*((t-1.94)/.2)**1.2,fl)
        im=inside(im,y,f)
    if 2.10<=t<2.44: u=(t-2.10)/.34; im=inwin(im,2,1,lambda q: man(q,cainp(6),168,CX[2]+WW+62-(WW+62-88)*eo(u),b_(1)-4-abs(math.sin(u*math.pi*2))*5))
    if t<.44:
        u=t/.44; u0=.10+.90*u; x=CX[2]+116+(84-116)*u0; yb=BGY-22*4*u0*(1-u0)-36*(1-u0); k=.118+(BK-.118)*u0; rr=-14-346*u0
        def f(q):
            q=_paint(q,lambda c_:[(c_.arc(x,yb-12,R*(1.05-.5*u),0,7),c_.set_source_rgba(1,.95,.66,a_*(1-u)),c_.fill()) for R,a_ in ((92,.30),(74,.45),(58,.75))]); q=_stick(q,LIT(),k,600,600,x,yb-12,rr); return _paint(q,lambda c_:([(c_.move_to(x+40+d,yb-30+e),c_.line_to(x+78+d,yb-40+e)) for d,e in ((0,-16),(6,4),(0,24))],c_.set_source_rgba(1,1,1,.95*(1-u*.5)),c_.set_line_width(6),c_.stroke()))
        im=inwin(im,2,0,f); im=GU.front(im,2,0,rm(2,0,TABLE)) if 0 else im
    if .44<=t<.62:
        q_=(t-.44)/.18; im=inwin(im,2,0,lambda q:_paint(q,lambda c_:([(c_.move_to(BGX+s*(38+10*q_),BGY-12-a),c_.line_to(BGX+s*(48+14*q_),BGY-18-a*1.6)) for s in(-1,1) for a in (0,18)],c_.set_source_rgba(1,1,1,1-q_),c_.set_line_width(6),c_.stroke())))
    # the fall: speed lines in the shaft behind it, never over a wall
    for a,b,to,k in LIFT:
        if a+.06<t<b and k!="creep":
            s_=1 if to>y else -1; yy=y-22 if s_>0 else y+WH+34; zc=im[:RY[0]*Z-20].copy(); gy=(b_(4)+8)*Z; zd=im[gy:gy+200*Z].copy()
            im=_paint(im,lambda c_:([(c_.move_to(x,yy-s_*d),c_.line_to(x,yy-s_*(d+l))) for x,d,l in ((LX+32,0,80),(LX+96,20,110),(LX+122,6,70))],c_.set_source_rgba(1,1,1,.85),c_.set_line_width(6),c_.stroke())); im[:RY[0]*Z-20]=zc; im[gy:gy+200*Z]=zd
    if t>=2.96: im=inside(im,y,lambda q: filipe(q,t,y,fl,n))
    if 14.95<=t<16.12:
        v=.5-.5*math.cos((t-14.95)/1.17*2*math.pi*1.5); yb=RY[0]+30+v*(WH-56)
        def beam(c): c.move_to(CX[2]+62,b_(0)-125); c.line_to(LX+LW-26,yb-24); c.line_to(LX+LW-26,yb+24); c.close_path(); c.set_source_rgba(.35,.95,1,.42); c.fill()
        def line(c): beam(c); c.move_to(LX+20,yb); c.line_to(LX+LW-20,yb); c.set_source_rgba(.85,1,1,.95); c.set_line_width(6); c.stroke()
        im=inwin(im,2,0,lambda q:_paint(q,beam)); im=inside(im,y,lambda q:_paint(q,line))
    im=cain_step(im,t,y); act=at_lamp(t); im=_paint(im,lambda c_:(lamps(c_,t,None,act)))
    if 17.02<=t<17.74: im=theft(im,(t-17.02)/.72*4.10)
    return car(im)
def at_lamp(t): y=liftY(t); return int(np.argmin([abs(y-r) for r in RY]))
def lamps(c_,t,door,lamp):
    for j in range(5):
        if j!=door: c_.arc(LM,RY[j]+WH/2,9,0,7); fill(c_,(1,.83,.25) if j==lamp else (.20,.24,.36),4)
    x=LX+LW/2; s=1 if t>=3.2 and not 11.0<t<11.3 else -1; c_.move_to(x,76-s*14); c_.line_to(x+20,76+s*12); c_.line_to(x-20,76+s*12); c_.close_path(); fill(c_,(1,.83,.25),5)
ROPE=lambda q,fl,rh=0: q                                # no rope in this episode: it belongs to Going Down
def filipe(im,t,y,fl,n):
    """drawn whole; house_at keeps only what the cabin's opening shows"""
    k=at_time(FIL,t); h=hop(t)
    if k=="walk": u=(t-2.96)/.38; p=F("reakcijos",16); return man(im,p,150,XC-104*(1-eo(u)),fl-(0,3)[n%4<2],False)
    if k=="rope": return man(im,fil(RIDER),150,XC,fl)
    if k=="away": return ROPE(im,fl)
    if k=="bag": u=eo((t-17.74)/.16); return putk(im,6,XC-36-84*(1-u),fl-((0,2)[(n//3)%2] if t<18.7 else 0),.965)
    if k=="pull":                                           # Cain runs in, grabs him and is gone with him
        u=(t-12.18)/.28; im=ROPE(im,fl)
        if u<.5: im=man(im,F("tarp",5),152,XC+6*u,fl,True); return man(im,cainp(7),156,XC-104+150*u,fl)
        v=(u-.5)*2; im=man(im,F("reakcijos",8),118,XC-10-110*v,fl,True); return im
    if k=="back": u=(t-14.06)/.12; return man(ROPE(im,fl),F("reakcijos",6),146,XC-100*(1-eo(u)),fl)
    s_,p,hh=k; rh=max(0,h-8); x=XC; jit=(n%2)*3 if (s_,p)==("reakcijos",5) and (3.84<=t<4.6 or 5.0<=t<5.3) else (n//2%2)*2 if (s_,p)==("reakcijos",1) and t<16.4 else 0
    if 7.55<t<8.62: x=XC+(2 if n%4<2 else -2)
    return man(ROPE(im,fl,rh),F(s_,p),hh*.95,x+jit,fl-h,True)
DIN=1.50
@S.once
def front_bg():
    """the street front round his clip: wall, the UPTIMEZ board, the lamp's light, the pavement"""
    im=np.zeros((1920,1080,3),np.float32); im[:]=(149,112,91); G0=1492
    def f(c):
        c.rectangle(0,0,1080,250); fill(c,(.10,.14,.28),0); c.rectangle(-20,232,1120,34); fill(c,(.47,.57,.74),10)
        for x in (70,1010): c.rectangle(x-9,266,18,G0-266); c.set_source_rgba(.06,.07,.14,.22); c.fill()
        c.rectangle(0,G0,1080,150); fill(c,(.53,.53,.63),0); c.rectangle(0,G0+150,1080,26); fill(c,(.36,.36,.47),0); c.rectangle(0,G0+176,1080,300); fill(c,(.20,.20,.33),0)
        for y in (G0,G0+150): c.move_to(0,y); c.line_to(1080,y); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        for x in (120,420,720,1020): c.move_to(x,G0+4); c.line_to(x-50,G0+148); c.set_source_rgba(.09,.05,.06,.5); c.set_line_width(5); c.stroke()
        c.rectangle(452,392,590,176); fill(c,(.99,.78,.33),12); c.select_font_face("Lilita One"); c.set_font_size(128); e=c.text_extents("UPTIMEZ"); c.set_source_rgb(*INK); c.move_to(747-e.width/2-e.x_bearing,480-e.height/2-e.y_bearing); c.show_text("UPTIMEZ")
    im=_paint(im,f,1); Y,X=np.mgrid[0:1920,0:1080].astype(np.float32); g=np.exp(-(((X-747)/420)**2+((Y-1000)/560)**2)); d=.70+.34*g; d[1492:]=np.maximum(d[1492:],(.72+.5*np.exp(-(((X-747)/330)**2+((Y-1492)/120)**2)))[1492:]); return np.clip(im*d[...,None],0,255)
def front(u):
    """his clip, 48 pictures, a little faster"""
    i=min(46,1+int(u/DIN*46)); i=i//1; a=cv2.imread(ME+"ieina/%03d.png"%i).astype(np.float32); k=.862; d=np.abs(a-np.float32((149,112,91))).max(2); f=(d<16).astype(np.uint8); n,l,st_,_c=cv2.connectedComponentsWithStats(f,connectivity=4); e=set(np.unique(np.r_[l[0],l[:,0],l[:,-1],l[-1]]))-{0}; big={j for j in range(1,n) if st_[j,4]>900 and np.abs(a[l==j].mean(0)-np.float32((149,112,91))).max()<5}
    al=1-np.isin(l,list(e|big)).astype(np.float32); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3),np.uint8)),(0,0),.8); p=np.dstack([a*al[...,None],al]); return _stick(front_bg().copy(),p,k,627,1130,530,1492,z=1)
@S.once
def fk(n):
    """Gemini, 1 Jan 19:03: Filipe with the bag really in his hands; 1 sneaks 2 waves 3 grips 4 lifts 5 tiptoes off 6 stands 7 runs 8 hugs it"""
    return rgba(ME+"lapas/fk_%d.png"%n)
FKK=156/388.
def putk(im,n,x0,fl,k=1.,rot=0): p=fk(n); h,w=p.shape[:2]; return _stick(im,p,FKK*k,w/2,h,x0+w/2*FKK*k,fl,rot)
def theft(im,u):
    """he creeps in; the robot beeps, looks at him, and shuts its eyes; he takes the bag off the desk"""
    n=int(u*FPS+.01)//2; fl=b_(0)-5; X=CX[2]; y=RY[0]
    if u<.24: return inside(im,y,lambda q: putk(q,11,XC-34-118*u/.24,fl-(n%2)*3,.97))
    def f(q):
        if u<.64: k=(n//3)%2; return putk(q,11 if k==0 else 1,X+184-82*eo((u-.22)/.42),fl-k*3)
        if u<.88: return putk(q,12,X+106,fl)
        if u<1.22: return putk(q,13,X+58-(0,2)[n//3%2],fl)
        if u<2.18: return putk(q,14,X+98+((n%2)*1.5 if u<1.6 else 0),fl)
        if u<2.44: return putk(q,2,X+96,fl,.97)               # he cannot believe it: a small thank-you
        if u<2.62: return putk(q,1,X+90,fl)
        if u<3.00: return putk(q,4,X+87,fl-(0,2)[n//2%2])
        if u<3.40: return putk(q,17,X+98,fl-(0,2)[n//3%2])
        v=(u-3.40)/.50; return putk(q,18,X+98+92*v**1.2,fl-(n//2%2)*4)
    return inwin(im,2,0,f)
def cutbox(p): x0,y0,x1,y1=box(p); return p[y0:y1,x0:x1].copy()
def _clasp():
    f=cutbox(F("reakcijos",3))[:,::-1].copy(); h,w=f.shape[:2]; c=cutbox(cainp(2)); k=h/900
    m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32([(x*k,y*k) for x,y in ((-10,360),(70,360),(112,398),(122,430),(118,462),(104,500),(-10,520))])],1); f*=(1-cv2.GaussianBlur(m.astype(np.float32),(0,0),.8))[...,None]; return (f,h),(c,c.shape[0],c.shape[1])
FS,CC=_clasp()
@S.once
def hs(n): return rgba(ME+"rankos/k_%03d.png"%n)
def clip(im,n,x,fl,half=False):
    """frame n of the handshake clip; the middle between the two men (x=511 of 1024) stands on x; half: Cain alone"""
    p=hs(n); q=p
    if half: q=p.copy(); q[:,511:]=0
    return _stick(im,q,170/490.,511,536,x-2,fl)
def cain_step(im,t,y):
    """his window: he runs out for the thief, shakes his hand in the kitchen, lets him go"""
    n=int(round(t*FPS))//2; fl=b_(1)-4; X=CX[2]+84
    if 12.04<=t<12.20: u=(t-12.04)/.16; return inwin(im,2,1,lambda q: man(q,cainp(7),168,CX[2]+88+150*u**1.3,fl))
    if 12.40<=t<14.0:                                       # Tomas' own clip: the real handshake, drawn by 24 pictures a second
        d=150*(1-eo((t-12.40)/.20)); u=t-12.40; c_=24+u/.20*5 if u<.20 else 29+(u-.20)*24 if u<1.20 else 29+(u-.20)*24-16*int(((u-.20)*24-8)//16)
        return inwin(im,2,1,lambda q: clip(q,int(min(52,c_)),X+d,fl))
    if 14.0<=t<14.44:
        u=(t-14.0)/.12; return inwin(im,2,1,lambda q: clip(man(q,F("reakcijos",6),156,X+40+130*u,fl) if u<1 else q,int(min(60,54+(t-14.0)*24)),X,fl,half=True))
    return im
# ---------- camera
def cam_goal(t):
    y=liftY(t); H=640*16/9; off=WH/2-(160 if y>RY[3]+110 else 30*0); g=y+off-.52*H
    if t<1.5: g=0
    return min(max(0,g),1920-H)
N=int(round((LK.LEN+LK.OUT_)*FPS)); CY=[0.]
for n_ in range(1,N): g_=cam_goal(LK.story(n_/FPS)); CY.append(CY[-1]+(g_-CY[-1])*.30)
def zoomf(t): return es((t-.05)/.50) if t<5 else 1-es((t-18.82)/.50)
def shake(t):
    for t0,a in ((.44,7),(2.92,13),(5.84,7),(11.76,8),(14.74,5),(1.88,5)):
        if t0<=t<t0+.32: u=t-t0; return a*math.exp(-u*11)*math.cos(u*60)
    return 0.
# ---------- bubbles, in the picture's own 1080 units
def bub(im,t,x,y,w,h,size,tip):
    bx=min(max(tip[0],x+60),x+w-60); B=(bx,y+h) if tip[1]>y+h else (bx,y) if tip[1]<y else ((x+w if tip[0]>x+w else x),y+h/2); old=S.paint; S.paint=lambda i,f,s=1:_paint(i,f,1); im=S.say(im,t,x,y,w,h,tip,size,B); S.paint=old; return im
LINES=[("Guard this.",.66,1.56,330,700,570,175,96,lambda t:(XC-6,RY[0]+WH-14)),("Shh!",6.46,7.13,60,560,360,200,120,lambda t:(506,866)),("Not impressed.",9.66,10.90,30,560,600,180,84,lambda t:(492,652)),("Vote Cain!",12.62,13.92,250,1090,540,190,96,lambda t:(CX[2]+46,b_(1)-6)),("Zero results.",16.16,17.03,30,760,560,180,88,lambda t:(CX[2]+46,b_(0)-8)),("Perfetto.",17.92,18.80,500,500,430,185,96,lambda t:(858,214))]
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
def mirror_bg(u):
    """what stands behind her in the glass: the lit top floor, and the thief running off with the bag"""
    if "b" not in MB:
        MB["b"]=cabin2(windows(BASE.copy(),18.72),RY[0]); MB["b"]=inside(MB["b"],RY[0],lambda q:ROPE(q,b_(0)-2))
    n=int(u*FPS+.01)//2; x=LX+40-max(0,u-.34)*330; im=MB["b"].copy(); fl=b_(0)-2-(0,5)[n//2%2]
    def run(q): p=fk(7)[:,::-1]; h,w=p.shape[:2]; return _stick(q,p,FKK*.97,w/2,h,x+w/2*FKK,fl,(0,-3)[n//2%2])
    im=inside(im,RY[0],run); o=inwin(im,2,0,run); return o
def refl(hk,hx,hy,rk,rx,ry,m,u):
    M=np.float32([[-hk/Z,0,hx-(1080-778)*hk+1080*hk],[0,hk/Z,hy-(RY[0]+WH/2)*hk]]); im=cv2.warpAffine(mirror_bg(u),M,(1080,1920),flags=cv2.INTER_AREA,borderValue=(104,52,24))*.95
    im[:]=at_(im,headm(m)[:,::-1],rk,(1080-473,563),rx,ry); return im
MT=20.10; RL=22.72; TILT=21.42                              # mirror up, "Perfect.", the small turn of the mirror
MOUTH=[(0,""),(22.06,"P"),(22.24,"M"),(22.42,"P"),(22.56,"M"),(RL+.07,"R"),(RL+.20,"F"),(RL+.30,"E"),(RL+.40,"C"),(RL+.52,"E2"),(RL+.62,"grin")]
def glass(bg,R,rot,x,y,k=4.6):
    """S.mirror over any picture"""
    if bg is None: return S.mirror(R,rot,x,y,k)
    im=bg.astype(np.float32); p=S.handmirror(k); M=cv2.getRotationMatrix2D(((GC[0]-120)*k,(GC[1]-380)*k),rot,1); M[0,2]+=x-(GC[0]-120)*k; M[1,2]+=y-(GC[1]-380)*k; w=cv2.warpAffine(p,M,(1080,1920)); im=im*(1-w[...,3:])+w[...,:3]
    m=np.zeros((1920,1080),np.uint8); cv2.ellipse(m,(int(x),int(y)),(int(GA*k),int(GB*k)),GT-rot,0,360,1,-1); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)[...,None]; return im*(1-a)+R*a
def mirror(t):
    m=at_time(MOUTH,t); u=t-MT; up_=1-eo(u/.24); z=es((t-TILT)/.42); h=es((t-TILT+.04)/.26); nod=8*math.exp(-abs(t-RL-.12)*9)*z; E=LK.SEG[-1][2]; dn=ei((t-E)/LK.OUT_)
    rk=.74*(3.3/.74)**z; rot=6+34*up_-16*z-18*dn; x,y=540+120*dn,760+620*up_+1500*dn
    R=refl(1.55,500-80*z,500+620*up_-760*h+1500*dn,rk,560-20*z,1010+620*up_-275*z+nod+1500*dn,m,u)
    im=glass(frame(0) if t>=E else None,R,rot,x,y)
    if 23.50<=t<24.0:                                        # the smile is approved
        q=(t-23.5)/.5; Rr=70*math.sin(math.pi*q)
        im=_paint(im,lambda c_:(c_.translate(640,742),c_.rotate(.5*q),[(c_.line_to(a*math.cos(k*math.pi/4),a*math.sin(k*math.pi/4))) for k in range(8) for a in (Rr if k%2==0 else Rr*.22,)],c_.close_path(),c_.set_source_rgb(1,1,1),c_.fill_preserve(),c_.set_source_rgb(*INK),c_.set_line_width(5),c_.stroke()),1)
    if RL-.03<=t<E: im=bub(im,"Perfect.",60,1235,420,140,84,(430,905))
    return im
# ---------- one picture
def frame(f):
    t=LK.story(f/FPS+1e-4)
    if t>=MT: return np.clip(mirror(t),0,255).astype(np.uint8)
    if 2.955<=t<2.96: return np.clip(front((t-2.955)/.005*DIN),0,255).astype(np.uint8)
    im=cain_step(house_at(t),t,0); z=zoomf(t); v=es((f/FPS-LK.film(17.02)+.06)/.45) if t>16.9 else 0.       # the theft is small work: the camera goes up to it and stays until he has the bag
    wn=640*(380/640)**v; xn=395+(575-395)*v; yn=CY[f]*(1-v)-92*v; W_=1080*(wn/1080)**z; f_=(1080-W_)/(1080-wn); H_=W_*16/9; x0=xn*f_; y0=yn*f_+shake(t)*(.4+.6*z); y0=min(max(-92*v,y0),1920-H_); s=1080/W_/Z
    q=cv2.warpAffine(im,np.float32([[s,0,-x0*Z*s],[0,s,-y0*Z*s]]),(CW,CH_),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    k=1080/W_; sr=k**3.4
    if sr<6:                                                # Ruby is near us: the camera goes past her
        p=lips(RUBS[(f//2//4)%4])
        if t<5: p=p*np.float32((.86,.74,.70,1))
        X=(842-x0-W_/2)*sr+540; Y=(1925-y0-H_/2)*sr+960; q=_stick(q,p,.37*sr,463,1780,X,Y,z=1) if Y-700*sr<1920 and X-160*sr<1080 else q
    for tx,a,b,x,y,w,h,size,tip in LINES:
        if a<=t<b: px,py=tip(t); q=bub(q,tx,x,y,w,h,size,((px-x0)*k,(py-y0)*k))
    return np.clip(q,0,255).astype(np.uint8)
if __name__=="__main__":
    if AR[0].endswith(".png"):
        T=[]
        for x in AR[1].split(","):
            a=cv2.resize(frame(int(round(LK.film(float(x))*FPS))),(300,533),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,526),0,.6,(0,255,255),2); T.append(a)
        T+=[T[0]*0]*(-len(T)%8); cv2.imwrite(AR[0],np.vstack([np.hstack(T[i:i+8]) for i in range(0,len(T),8)])); sys.exit()
    a,b=(int(x) for x in AR[1].split("-")) if len(AR)>1 else (0,N); oh=OWD*16//9
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","ffv1",AR[0]],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(cv2.resize(frame(f),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close(); p.wait()
