"""Going Down (money heist 4), the moving draft.   . /tmp/cv/env.sh; OW=540 python3 gd_film.py OUT.mkv a-b | python3 gd_film.py SHEET.png t,t,t"""
import sys,os; AF=sys.argv[1:]; sys.argv=["x"]
from gd_v4 import *; import gd_v4 as K4, math, subprocess, soundfile as sf
_st,_pt=K4._st,K4._pt; FPS=30; OWD=int(os.environ.get("OW","540"))
cl=lambda u:min(max(u,0.),1.); es=lambda u:(lambda u:u*u*(3-2*u))(cl(u)); eo=lambda u:1-(1-cl(u))**3; ei=lambda u:cl(u)**2
def at(L,t):
    v=L[0]
    for q in L:
        if t>=q[0]-1e-6: v=q
    return v
def key(L,t,e=es):
    """(time, value...) keyframes, eased"""
    for a,c in zip(L,L[1:]):
        if t<c[0]: u=e((t-a[0])/(c[0]-a[0])) if t>a[0] else 0; return [x+(y-x)*u for x,y in zip(a[1:],c[1:])]
    return list(L[-1][1:])
# ---------- times
T=dict(cut=.46,out=1.06,drop=2.24,grab=2.52,shake=3.06,let=4.72,sit=4.98,crack=6.56,snap=6.96,crash=7.34,tv=8.36,wide=9.52,him=11.02,turn=11.86,otto=12.56,open=13.42,jump=14.46,hit=14.92,light=15.36,push=16.50,bag=17.52,catch=18.22,ruby=19.92,end=23.10)
BGC={}
def BG(k,f):
    if k not in BGC:
        if len(BGC)>26: BGC.pop(next(iter(BGC)))
        BGC[k]=f().clip(0,255).astype(np.uint8)
    return BGC[k].astype(np.float32)
# ---------- things that fly
GL=[(a,120+190*r,.6+.8*s,q) for a,r,s,q in np.random.default_rng(5).random((20,4))*np.array([6.28,1,1,6.28])]
def glass(im,x,y,u):
    def f(c):
        for a,v,s,q in GL:
            X=x+math.cos(a)*v*u*.9+30*u; Y=y+math.sin(a)*v*u*.7+560*u*u; r=q+u*9*(1 if q>3 else -1); z=9*s; c.new_path(); [c.line_to(X+z*math.cos(r+t),Y+z*math.sin(r+t)*(1.5 if t==0 else .8)) for t in (0,2.3,4.2)]; c.close_path(); c.set_source_rgb(.72,.88,1.); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke()
    return _pt(im,f)
def fall_lines(im,x,y,v): return lines(im,[(x-42,y-96,v*.7),(x,y-112,v),(x+40,y-98,v*.6)]) if v>12 else im
# ---------- 1. Pam
ROPEOUT=[(0,[(-30,1296),(120,1290),(300,1300),(470,1270)]),(.07,[(-30,1296),(60,1180),(200,1210),(300,1120)]),(.14,[(-30,1300),(20,1230),(90,1190),(170,1250)]),(.21,[(-30,1320),(0,1290),(40,1290),(76,1390)]),(.28,[(-40,1360),(-20,1350),(0,1380),(20,1470)])]
def pam_shot(t):
    u=t-T["cut"]
    if u<0: im=BG("pam1",lambda:pamshot(1).astype(np.float32)); j=3*math.sin(t*2*math.pi*9)*(1-t) ; return im.clip(0,255).astype(np.uint8)
    im=BG("pam2",lambda:pamshot(2,0).astype(np.float32))
    if u<.34:
        P=at(ROPEOUT,u)[1]
        def f(c):
            c.set_line_cap(0)
            for w,col in ((52,INK),(38,(.72,.58,.38))): c.move_to(*P[0]); c.curve_to(*P[1],*P[2],*P[3]); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
            for q in np.linspace(.04,.96,9):
                z=1-q; X=z**3*P[0][0]+3*z*z*q*P[1][0]+3*z*q*q*P[2][0]+q**3*P[3][0]; Y=z**3*P[0][1]+3*z*z*q*P[1][1]+3*z*q*q*P[2][1]+q**3*P[3][1]; c.move_to(X-9,Y+15); c.line_to(X+11,Y-15); c.set_source_rgb(.42,.30,.18); c.set_line_width(5); c.stroke()
            dx,dy=P[3][0]-P[2][0],P[3][1]-P[2][1]; d=math.hypot(dx,dy); c.set_line_cap(1); fray(c,*P[3],dx/d*46,dy/d*46,13)
        im=_pt(im,f,1); im=im if u>.10 else _pt(im,lambda c:([(c.move_to(530+a*40,1290+b_y*40),c.line_to(530+a*78,1290+b_y*78)) for a,b_y in ((0,-1),(.7,-.7),(-.7,-.7),(0,1),(.7,.7),(-.7,.7))],c.set_source_rgb(1,1,1),c.set_line_width(9),c.stroke()),1)
    return im.clip(0,255).astype(np.uint8)
# ---------- 2. the long way down: one camera
def cain(im,n,rot=0,dy=0,pxx=None): return grip(im,n,{401:82,402:68,403:72,405:142}[n],dy,rot)
SHK=[]                                                       # the handshake: up, through the middle, down; each drawing leans the whole pair about Cain's feet
for i in range(4):
    a=T["shake"]+i*.40; SHK+=[(a,403,2),(a+.07,402,-4),(a+.13,402,-9),(a+.20,403,3),(a+.27,403,13),(a+.33,403,18)]
def A(t):
    """from the cut rope to Cain's open hand"""
    if t<T["grab"]:
        im=BG("A0",lambda:bagon(H(P0,{(0,0)},["vale"])))
        if t<1.54: return hang(im,"krenta",2,98,112,318)
        if t<T["drop"]: return hang(im,"virve",13 if 1.86<t<1.96 else 14,36,104,308,.45)
        u=(t-T["drop"])/(T["grab"]-T["drop"]); y=472+190*ei(u); return fall_lines(put(im,501,98,y+40,.47,rot=-6+10*u),96,y-40,90*u)
    im=BG("A1",lambda:H(P1,{(0,1)},["vale"])); u=t-T["grab"]
    if t<T["shake"]: return cain(im,401,rot=9*math.exp(-u*7)*math.cos(u*17))
    if t<T["let"]: _,n,r=at(SHK,t); return cain(im,n,r)
    u=(t-T["let"]); im=cain(im,405,rot=3*math.exp(-u*9)); y=735+70*(u/.1 if u<.1 else 1)+1500*max(0,u-.08)**2
    return fall_lines(put(im,404,86,min(y,980),.50,rot=-40*max(0,u-.08)),86,y-170,60 if u>.12 else 0) if u<.30 else im
def B(t):
    """Vale's sill"""
    u=t-T["sit"]
    if t<T["snap"]:
        cr=t>=T["crack"]; act={(1,2)} if t>5.9 else {(0,2),(1,2)}; im=BG(("B",cr,len(act)),lambda:bagon(H(P2,act,PV,"crack" if cr else "ok")))
        d=10*math.exp(-u*12)*math.cos(u*30); v=t-T["crack"]
        if u<.16: return put(im,505,150,SL(2)+54+d,.45)
        return sit(im,502,158 if cr else 160,SL(2)+(9+3*math.exp(-v*9)*math.cos(v*40) if cr else 2)+d,rot=-5 if cr else 0)
    im=BG("B2",lambda:bagon(H(P2,{(1,2)},PV,"broken"))); u=t-T["snap"]
    y=900 if u<.12 else 900+2600*(u-.12)**2; return fall_lines(put(im,503,106,y,.46,rot=(-3 if u<.12 else 26*(u-.12)/.26)),104,y-170,0 if u<.14 else 90)
def detbg(n,tv,tk,act=frozenset({(0,3),(1,3),(2,3)}),k=.345,lit=None): return BG(("D",n,tk,act,k),lambda:det(n,tv(),set(act),k,lit or P3))
TV0=lambda:b.tv_pic(None)
def C_(t):
    """through the detective's window"""
    u=t-T["crash"]
    if u<0: im=BG("C0",lambda:bagon(mus(b.ppl("tv",H(P3,{(0,3),(1,3),(2,3)},PV,"broken"),TV0()),211))); v=(u+.10)/.10; return fall_lines(put(im,301,104+20*v,870+110*v,.49),110,800,90)
    im=detbg(211,TV0,"0")
    if u<.20: im=put(im,301,136+10*eo(u/.1),1016+6*eo(u/.1),.49); return glass(im,176,930,u+.03)
    v=u-.20; im=put(im,504,172,SL(3)+4,.47,rot=-13*math.exp(-v*4.2)*math.cos(v*13)); return glass(im,176,930,u+.03) if u<.8 else im
TVN=8
@b.once
def tvv(n): return b.tv_pic(g(n))
def D(t):
    """he poses; the television copies him"""
    n=303 if t<10.22 else 304; m=211 if t<9.7 else 214 if t>10.2 else 213; im=BG(("D2",n,m),lambda:det(m,tvv(n),k=.345)); return put(im,n,166,SL(3)+2,.45)
def E(t):
    u=t-T["turn"]; n=215 if u<.10 else 216; im=detbg(n,TV0 if u>.24 else (lambda:tvv(305)),"e%d"%(u>.24))
    if u<.22: return put(im,305,160,SL(3)+2,.45)
    if u<.32: return put(im,503,140,SL(3)+20,.45,rot=-8)
    v=u-.32; y=1160+1900*v*v; return fall_lines(put(im,115,108,min(y,1250),.44,rot=-60*v),104,y-150,0 if v<.06 else 80)
def F(t):
    """Otto; the jump"""
    u=t-T["otto"]; ht=T["hit"]-T["jump"]
    o=221 if u<.34 else 222 if u<.62 else 223 if t<T["open"] else (225 if int((t-T["open"])/.16)%4<3 else 226) if t<T["jump"]-.06 else 224 if t<T["jump"]+.10 else 227
    x={221:96,222:92,223:80,225:70,226:82,224:70,227:84}[o]; im=BG(("F",o),lambda:o4(o,x))
    if t<T["jump"]:
        if u<.14: return put(im,302,162,SL(4)+2+9*math.exp(-u*16)*math.cos(u*34),.45)
        if t<T["open"]+.12: return put(im,302,164,SL(4)+2,.45)
        if t<T["jump"]-.20: return put(im,305,160-4*es((t-T["open"]-.12)/.3),SL(4)+2,.45)
        return put(im,302,150,SL(4)+2+5*es((t-T["jump"]+.20)/.12),.45)             # he crouches: now he really pushes off
    v=(t-T["jump"])/ht; X=150+(HX+2-150)*v; Y=1236+(HY+40-1236)*v-4*150*v*(1-v)*.95; return put(im,306,X,Y,.46,rot=14-40*v)
# ---------- the car gives way
def carimg(im0,a,dent=True):
    """the whole car turned about its back wheel by a degrees: the front goes down"""
    px,py=X0+300*.40*1.0,Y0; return im0
@b.once
def nocar(k): return None
def hitbg(o,a,act,name,ppl=PV,lit=None):
    def f():
        keep=(b.don_car,b.dent_car); return o4(o,84) if name=="hit" else full4(act,cain="c:109,200",ot=o)
    return BG((name,o),f)
CARX0,CARX1=0,660
def tilt(im,a):
    """the car's own pixels, front sunk by a: cut out of the picture along its drawing, turned about the back wheel's foot"""
    if abs(a)<.05: return im
    for p in (b.don_car("back"),b.dent_car()):
        M=cv2.getRotationMatrix2D((1440.,1010.),0,.40)
    base=BG("road",lambda:roadonly()); y0=int(1262*Z); R=(slice(y0,int(1560*Z)),slice(0,int(700*Z))); im[R]=base[R]
    cx=X0+(1440-958)*.40
    for p in (b.don_car("back"),b.dent_car()): im=_st(im,p,.40,1440,1010,cx,Y0,a)
    return im
def roadonly():
    """the street with no car: taken from the same picture, the car's place painted with its own rows"""
    im=o4(227,84); src=im[int(1262*Z):int(1560*Z),int(690*Z):int(700*Z)].mean(1,keepdims=True); im[int(1290*Z):int(1560*Z),0:int(700*Z)]=src[int(28*Z):]
    return _pt(im,lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill()))
def puffs(im,u):
    e=1-cl(u/.34); return _pt(im,lambda c:[(c.arc(HX+d*(1+u*2.2),HY+y-30*u,r*e,0,7),fill(c,(.93,.94,.98),4)) for d,y,r in ((-92,20,19),(-112,2,13),(104,10,20),(128,-8,13),(-70,34,12),(84,30,13))]) if e>.1 else im
def lamp(im,t):
    """the alarm: her headlights blink"""
    if int(t/.24)%2: return im
    return _pt(im,lambda c:[(c.move_to(62,1386),c.line_to(-60,1352),c.line_to(-60,1432),c.line_to(62,1397),c.close_path(),c.set_source_rgba(1,.93,.55,.38),c.fill()),(c.save(),c.translate(68,1391),c.rotate(-.22),c.scale(17,5.5),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(1,.95,.62),c.fill())])
def hitA(u): return -2.3*math.exp(-u*7.5)*math.cos(u*21)                  # the nose goes down, comes up, settles
def G_(t):
    """on the bonnet"""
    u=t-T["hit"]; im=BG("G0",lambda:hitbase()); a=hitA(u); im=tilt(im,a); dy=-a*6.
    if u<.14: im=put(im,508,HX+6,HY+32+dy,.52)
    elif u<.34: v=(u-.14)/.20; im=put(im,308,HX+8,HY+34-4*46*v*(1-v)+dy,.50,rot=-6+10*v)
    else: im=seat_(im,505,dy+5*math.exp(-(u-.34)*14)*math.cos((u-.34)*36))
    im=puffs(im,u); return b.burst(im,HX,1372,120+220*u,185+260*u,11) if u<.12 else im
def hitbase(): im=o4(227,84); im2=house(P4,{(0,4)},PV,car="dent"); y=int(1290*Z); im[y:]=im2[y:]; return im
def seat_(im,n,dy=0): return sit(im,n,HX+4,HY+8+dy,.64,.50)
def full_shut(act,suz,x0=None): return full4(act,cain=None,top="shut",suz=suz,bagp=False)
def H_(t):
    """the house wakes up: floor by floor"""
    u=t-T["light"]; k=min(4,int(u/.07)); rows=[4,3,2,1,0][:k+1]; act={(i,j) for i in range(3) for j in rows if (i,j)!=(2,4)}
    im=BG(("H",k),lambda:full4(act)); d=t-T["hit"]; im=lamp(im,t); return seat_(im,505)
def I(t):
    """Cain shuts his window on the noise"""
    u=t-T["push"]; im=BG("I0",lambda:full_shut({(0,1)},False)); im=lamp(im,t); im=seat_(im,505)
    p=es((u-.18)/.46); q=ei((u-.66)/.30); x0=152+38*p+10*q; bx=BAGX-44*p-8*q; rot=-4*p-16*es((u-.50)/.24) if u<.86 else -20
    if u<T["bag"]-T["push"]: im=bagon(im,bx,rot+2*math.sin(u*40)*(.5<u<.86),SL(1)+2+5*es((u-.50)/.24))
    o=im.copy() if 0 else None
    if u<.86: im=leaf(im,x0 if u>.0 else 152); s=(slice((b_(1)-1)*Z,(b_(1)+60)*Z),slice(0,420*Z)); sv=im[s].copy(); im=_st(im,g(406),.50,0,368,176+14*p,b_(1)-4); im[s]=sv; return im
    return inwh(im,407 if t<T["bag"]+.34 else 12)
def inwh(im,n):
    o=im.copy()
    if n==407: q=_st(im.copy(),g(407),.465,0,359,196,b_(1)-4)
    else: q=_st(im.copy(),b.poz("cain_12"),1.02,62,0,CX[0]+86,RY[1]+14)
    o[win(im,0,1)]=q[win(im,0,1)]; return o
def bagy(t): u=t-T["bag"]; return 604+60*u+1290*u*u
def J(t):
    u=t-T["bag"]; im=BG("J0",lambda:full_shut({(0,1),(2,1),(0,4)},True)); im=lamp(im,t); im=inwh(im,407 if u<.26 else 12)
    if t<T["catch"]:
        y=bagy(t); im=seat_(im,505 if u<.22 else 506); im=_st(im,b.bagl(),.082,630,600,96+18*cl(u/.6),y,-26+70*u); return lines(im,[(70,y-50,min(200,190*u)),(100,y-62,min(240,230*u)),(130,y-48,min(180,170*u))]) if u>.1 else im
    v=t-T["catch"]; a=.5*hitA(v); im=tilt(im,a) if v<.6 else im; im=seat_(im,507 if v<.34 else 118,-a*6)
    return _pt(im,lambda c:([(c.move_to(x,y),c.line_to(x+dx,y+dy)) for x,y,dx,dy in ((52,1372,-20,-14),(60,1340,-16,-22),(196,1346,18,-18),(204,1376,22,-8))],c.set_source_rgb(1,1,1),c.set_line_width(6),c.stroke())) if v<.12 else im
W0=36                                                        # Mr. Mustard's walk: this frame of the clip first
def Q(t):
    """Ruby, and everything behind her"""
    u=t-T["ruby"]; im=BG("Q0",lambda:full4({(0,1),(0,3),(1,4),(0,4)},cain="cain:o",top="shut",suz=True,m=0,bagp=False)); n=W0+int(u*24)%62; p=lupa(n); x=296+96*max(0,u-.2)
    im=_st(im,p,172/p.shape[0],p.shape[1]/2,p.shape[0],x,1392); R=(slice(int(1262*Z),int(1560*Z)),slice(0,int(760*Z)))
    for c_ in (b.don_car("back"),b.dent_car()): im=_st(im,c_,.40,958,1010,X0,Y0)
    return seat_(lamp(im,t),118)
# ---------- Ruby's mouth
RM=M._g["draw_ruby"]; RH={}
def ruby_m(m):
    if m in RH: return RH[m]
    h=RUBY0(5).copy(); mic=h.copy(); cx,cy=463,572; Y,X=np.mgrid[:h.shape[0],:h.shape[1]]; r=np.hypot((X-cx)/86.,(Y-cy)/60.); a=np.clip((1.10-r)/.10,0,1)[...,None]; sk=np.median(h[470:500,520:570,:3].reshape(-1,3),0); h[...,:3]=h[...,:3]*(1-a)+sk*a
    p=np.array(M.MO[m][0],float); kx=M.MO[m][1]*1.12; import cairo
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,h.shape[1]*2,h.shape[0]*2); c=cairo.Context(s); c.scale(2,2); c.translate(cx,cy-8); c.scale(kx,kx); RM(c,p); s.flush(); q=np.ndarray((h.shape[0]*2,h.shape[1]*2,4),np.uint8,s.get_data()).astype(np.float32); q=cv2.resize(q,(h.shape[1],h.shape[0]),interpolation=cv2.INTER_AREA); h[...,:3]=h[...,:3]*(1-q[...,3:]/255)+q[...,:3]
    k=((Y>616)&(np.abs(X-463)<58)).astype(np.float32)[...,None]; h=h*(1-k)+mic*k; RH[m]=h.astype(np.float32); return RH[m]
VT=20.72; VW,VS=sf.read(ME4+"balsai/ruby.wav"); VD=len(VW)/VS
def vis(t):
    """a mouth for the moment: shut in the gaps, open by loudness, the shape by the word"""
    u=t-VT
    if not 0<=u<VD: return "grin"
    i=int(u*VS); e=np.sqrt((VW[max(0,i-600):i+600]**2).mean())/.32
    if e<.16: return "M"
    k=u/VD; lab=("E","F","E","M") if k<.24 else ("E2","F","E") if k<.46 else ("E","P","F","M") if k<.78 else ("E","R","F"); return lab[int(u/.085)%len(lab)] if e>.34 else "F"
# ---------- camera: cx, cy, width over time
CAMK=[(T["out"],230,480,460),(2.30,230,490,460),(2.62,230,630,460),(4.72,230,620,460),(5.10,310,800,600),(6.96,310,805,600),(7.34,250,950,480),(8.36,235,960,460)]
CAM2=[(T["wide"],380,985,720),(T["him"],380,985,720)]
CAM3=[(T["turn"],380,990,720),(12.30,380,1000,720),(12.66,250,1180,500),(T["jump"],250,1185,500),(T["hit"],240,1290,470),(15.36,240,1300,470),(15.86,540,960,1080),(16.44,540,960,1080),(16.80,235,600,460),(T["bag"]+.10,235,610,460),(T["catch"]-.02,210,1300,420),(T["ruby"]-.10,200,1310,400),(T["ruby"]+.62,540,960,1080)]
def world(t):
    for k,f in (("sit",A),("snap2",B)): pass
    if t<T["let"]+.27: return A(t)
    if t<T["crash"]-.10: return B(t)
    if t<T["turn"] and t<T["wide"]: return C_(t)
    if t<T["turn"]: return D(t)
    if t<T["otto"]: return E(t)
    if t<T["hit"]: return F(t)
    if t<T["light"]: return G_(t)
    if t<T["push"]: return H_(t)
    if t<T["bag"]: return I(t)
    if t<T["ruby"]: return J(t)
    return Q(t)
LINES=[("Vote Cain!",3.12,4.62,590,250,470,175,92,(258,440)),("Safe?",5.42,6.02,60,360,330,170,92,(152,706)),("Obviously.",6.12,7.06,500,420,500,175,92,(470,722)),("Open wide!",T["open"],14.34,470,300,540,180,96,(262,1092)),("Perfetto.",18.62,19.62,440,540,500,190,104,(131,1342)),("Nothing ever|happens here.",VT-.06,VT+VD+.25,470,850,0,0,66,None)]
def frame(f):
    t=f/FPS+1e-4
    if t<T["out"]: return pam_shot(t)
    if T["tv"]<=t<T["wide"]:                                  # the television room, close: he wakes, turns it up, sleeps on
        u=t-T["tv"]; n=211 if u<.14 else 212 if u<.46 else 213; bars=0 if n!=213 else min(9,int((u-.46)/.06)); im=BG(("V",n,bars),lambda:det(n,volb(bars) if n==213 else TV0())); return cam(im,590,960,390)
    if T["him"]<=t<T["turn"]:
        u=t-T["him"]; n=303 if int(u/.3)%2 else 304; m=214 if u<.16 else 215; im=BG(("X",n,m),lambda:det(m,tvv(n),k=.36 if m==215 else .345)); return cam(im,590,960,390-14*es(u/.2))
    im=world(t); cx,cy,W=key(CAMK if t<T["wide"] else CAM2 if t<T["him"] else CAM3,t); say=[]
    H__=W*16/9; x0=min(max(0,cx-W/2),1080-W); y0=min(max(0,cy-H__/2),1920-H__); k=1080/W; s=k/Z
    q=cv2.warpAffine(im,np.float32([[s,0,-x0*Z*s],[0,s,-y0*Z*s]]),(1080,1920),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if t>=T["ruby"]:
        sr=k**2.6
        for p,kk,px,py,X,Y in ((ruby_m(vis(t)),.37,463,1780,842,1925),(camm(),.50,0,1016,-4,2000)):
            X=(X-540)*sr+540; Y=(Y-960)*sr+960; q=_st(q,p,kk*sr,px,py,X,Y,z=1) if sr<5 else q
    for tx,a,c_,x,y,w,h,size,tip in LINES:
        if not a<=t<c_: continue
        if tip is None: q=_pt(q,b.bub(tx.split("|"),470,850,470,170,(842,1322),((800,1017),(862,1017)),66),1) if W>1060 else q
        else: q=M.bub(q,tx,x,y,w,h,size,((tip[0]-x0)*k,(tip[1]-y0)*k))
    return q.clip(0,255).astype(np.uint8)
def volb(n): return _pt(b.tv_pic(None).copy(),lambda c:([(c.rectangle(190+i*30,330-i*9,20,40+i*9),c.set_source_rgb(*((.35,.95,.45) if i<=n else (.45,.45,.5))),c.fill()) for i in range(10)]),1)
@b.once
def camm():
    cm=b.camman().copy(); r=np.zeros((263,359,3),np.float32); r[:]=(92,54,44); w=_st(r,RUBY0(5),.27,463,480,175,110,z=1); cm[272:474,347:623,:3]=cv2.resize(w.clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA); return cm
N=int(round(T["end"]*FPS))
if __name__=="__main__":
    if AF[0].endswith(".png"):
        L=[]
        for x in AF[1].split(","): a=cv2.resize(frame(int(round(float(x)*FPS))),(300,533),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,526),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%8); cv2.imwrite(AF[0],np.vstack([np.hstack(L[i:i+8]) for i in range(0,len(L),8)])); sys.exit()
    a,z=(int(x) for x in AF[1].split("-")); oh=OWD*16//9
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","ffv1",AF[0]],stdin=subprocess.PIPE); last=None
    for f in range(a,z):
        q=f-(f%2) if f/FPS<T["ruby"] and not any(abs(f/FPS-v)<.04 for v in T.values()) else f
        if last is None or last[0]!=f: last=(f,cv2.resize(frame(f),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.write(last[1])
    p.stdin.close(); p.wait()
