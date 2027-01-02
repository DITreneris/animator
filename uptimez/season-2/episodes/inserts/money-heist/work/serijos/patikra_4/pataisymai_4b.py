"""Going Down, the second patch: faults found in draft v2 by the check of 1 Jan (rezultatas.md), on top of bendri/pataisymai_4.py. Neither that file nor s4/gd_film.py is touched.
   . /tmp/cv/env.sh; OW=540 python3 pataisymai_4b.py OUT.mkv a-b | python3 pataisymai_4b.py SHEET.png t,t,t        (the same commands)
   OFF=3,7 leaves blocks 3 and 7 out. Only whole library drawings are moved; the car is a prop: its body rocks on its own two wheels."""
import sys,os,math; sys.path.insert(0,"/home/claude/ag/heist/serijos/bendri")
import pataisymai_4 as P4,cv2,numpy as np,gd_v2 as K2,gd_v3 as K3,gd_v4 as K4; G=P4.G; b=G.b; T=G.T; SL,b_=G.SL,G.b_; es,eo,cl=G.es,G.eo,G.cl
OFF={int(x) for x in os.environ.get("OFF","").split(",") if x}; on=lambda n:n not in OFF
GR=3800.                                                     # one gravity for every fall, scene units per s²
_c={}
def cen(n):
    """the middle of a pose's body"""
    if n not in _c: a=K2.g(n)[...,3]; Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; s=a.sum(); _c[n]=float((X*a).sum()/s),float((Y*a).sum()/s)
    return _c[n]
def body(im,n,x,y,k,rot=0):
    """pose n with the middle of his body on x,y: a change of pose no longer moves him"""
    return K4._st(im,K2.g(n),k,*cen(n),x,y,rot)

# 1. the falls: he starts where he is, one gravity, he turns, and the stop comes at full speed   2.24-2.52, 4.63-4.98, 6.96-7.34, 12.05-12.56 s
if on(1):
    T["let"]=4.63                                            # the hand opens at the bottom of the last shake, not 0.13 s later in a dead hold
    A_old=P4.A0
    def A0(t):
        if t<T["drop"]: return A_old(t)
        if t<T["grab"]: u=t-T["drop"]; d=T["grab"]-T["drop"]; y=417+153*(u/d)**2; return G.fall_lines(body(G.BG("A0",lambda:G.bagon(G.H(G.P0,{(0,0)},["vale"]))),501,103+13*(u/d)**2,y,.47,9-30*u/d),98,y-28,90*u/d*.3/.28)
        u=t-T["grab"]; im=G.BG("A1",lambda:G.H(G.P1,{(0,1)},["vale"]))
        if t<T["shake"]: return G.cain(im,401,rot=17*math.exp(-u*5.5)*math.sin(u*15.5))          # his weight goes on down and pulls Cain out with it, then it hangs
        if t<T["let"]: _,n,r=G.at(G.SHK,t); return G.cain(im,n,r)
        u=t-T["let"]; d=T["sit"]-T["let"]; im=G.cain(im,405,rot=15*math.exp(-u*8)*math.cos(u*13)); y=549+226*(u/d)**2; return G.fall_lines(body(im,404,88+50*(u/d)**1.3,y,.50,5-30*u/d),88,y-92,70*cl((u-.10)/.15))
    P4.A0=A0
    B_old=G.B
    def B(t):
        u=t-T["snap"]
        if u<0: return B_old(t)
        im=G.BG("B2",lambda:G.bagon(G.H(G.P2,{(1,2)},G.PV,"broken"))); return fall3(im,t)
    def fall3(im,t):
        u=t-T["snap"]; d=T["crash"]-T["snap"]-.12
        if u<.12: e=eo(u/.12); return body(im,503,164-52*e,795+18*(u/.12)**2,.46,-12+9*e)         # he slides off the tipping sill
        q=(u-.12)/d; y=813+124*q*q; x=112+16*q; im=body(im,503,x,y,.46,-3+20*q) if q<.62 else body(im,301,x,y,.49,10*(1-q)/.38); return G.fall_lines(im,x-4,y-58,95*cl((q-.15)/.5))
    G.B=B; C_old=G.C_
    def C_(t):
        u=t-T["crash"]
        if u<0: return fall3(G.BG("C0",lambda:G.bagon(G.mus(b.ppl("tv",G.H(G.P3,{(0,3),(1,3),(2,3)},G.PV,"broken"),G.TV0()),211))),t)
        if u<.20 or u>.5: return C_old(t)
        im=G.detbg(211,G.TV0,"0"); v=u-.20; im=G.put(im,504,172-24*math.exp(-v*24),SL(3)+4,.47,rot=-13*math.exp(-v*4.2)*math.cos(v*13)); return G.glass(im,176,930,u+.03)
    G.C_=C_; E_old=G.E
    def E(t):
        u=t-T["turn"]; d=.34; s=T["otto"]-d-T["turn"]
        if u<.18: return E_old(t)
        n=215 if u<.10 else 216; im=G.detbg(n,G.TV0 if u>.24 else (lambda:G.tvv(305)),"e%d"%(u>.24))
        if u<s: q=(u-.18)/(s-.18); return body(im,503,161-26*eo(q),948+27*q*q,.45,2-12*q)          # his feet slip off the edge: now it is seen why he falls
        q=(u-s)/d; y=975+209*q*q; x=135+18*q; return G.fall_lines(body(im,115,x,y,.44,8-34*q),x-6,y-62,85*cl((q-.2)/.5))
    G.E=E
    def world(t):
        if t<T["sit"]+.01: return G.A(t)
        if t<T["crash"]-.10: return G.B(t)
        if t<T["wide"]: return G.C_(t)
        for k,f in (("turn",G.D),("otto",G.E),("hit",G.F),("light",G.G_),("push",G.H_),("bag",G.I),("ruby",G.J)):
            if t<T[k]: return f(t)
        return G.Q(t)
    G.world=world

# 2. the shake has his weight in it: slow up, a strain at the top, a quick drop with a jolt at the bottom (on the thud of the sound)   3.06-4.63 s
if on(2):
    G.SHK[:]=[(T["shake"]+i*.40+a,n,r) for i in range(4) for a,n,r in ((0,403,16 if i==0 else 12),(.067,403,7),(.134,402,-2),(.20,402,-9),(.30,403,7),(.334,403,21),(.367,403,17))]

# 3. the car: its nose goes DOWN at the hit (the sign was turned round), on its springs: the wheels stay on the road, nothing else in the street changes   14.92-15.4, 18.22-18.6 s
if on(3):
    WH=((471.75,882.75),(1371.75,882.75)); _p={}
    def parts():
        """the dented car in three: the body (dark arches where the wheels were), the wheels, and what of the dented bonnet lies over the tyre"""
        if not _p:
            d=b.dent_car(); Y,X=np.mgrid[:d.shape[0],:d.shape[1]].astype(np.float32); w=np.zeros(d.shape[:2],np.float32)
            for x,y in WH: w=np.maximum(w,np.clip(135.5-np.hypot(X-x,Y-y),0,1))
            red=np.clip((d[...,2]-np.maximum(d[...,0],d[...,1])-26)/40,0,1)*(Y<800)*(w>0); red=cv2.GaussianBlur(cv2.dilate(red.astype(np.float32),np.ones((5,5),np.uint8)),(0,0),.8)*w; ty=np.float32((18,13,16))
            arch=np.dstack([np.repeat((w*(Y<947))[...,None],3,2)*np.float32((20,15,20)),w*(Y<947)]); _p["body"]=(d*(1-w[...,None])+arch).astype(np.float32); _p["over"]=(d*red[...,None]).astype(np.float32)
            k=(w*red)[...,None]; wl=d*w[...,None]; wl[...,:3]=wl[...,:3]*(1-red[...,None])+ty*k; _p["wheels"]=wl.astype(np.float32)
        return _p
    def tilt(im,a):
        """a > 0: the nose is down; the body turns about the back wheel's hub"""
        if abs(a)<.05: return im
        R=(slice(int(1268*G.Z),int(1560*G.Z)),slice(0,int(700*G.Z))); im[R]=G.BG("street",lambda:K4._pt(b.PL.copy(),lambda c:(c.save(),c.translate(G.X0,G.Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill())))[R]
        hx,hy=WH[1]; X,Y=G.X0+(hx-958)*.40,G.Y0+(hy-1010)*.40; p=parts()
        im=K4._st(im,b.don_car("back"),.40,hx,hy,X,Y,a); im=K4._st(im,p["body"],.40,hx,hy,X,Y,a); im=K4._st(im,p["wheels"],.40,hx,hy,X,Y,0); return K4._st(im,p["over"],.40,hx,hy,X,Y,a)
    dip=lambda u,A:0 if u<0 else A*math.exp(-u*7)*math.sin(u*20+.45); DY=6.6                       # the bonnet under him goes DY units down per degree
    def G_(t):
        u=t-T["hit"]; a=dip(u,3.2)+dip(u-.34,1.); im=tilt(G.BG("G0",lambda:G.hitbase()),a); dy=DY*a
        if u<.14: im=G.put(im,508,G.HX+6,G.HY+32+dy,.52)
        elif u<.34: v=(u-.14)/.20; w=(v+.13)/1.13; im=body(im,308,121+14*math.sin(w*math.pi),1352-4*72*w*(1-w)+26*w*w,.50,-6+10*v)     # the springs throw him up; he comes down to where he sits
        else: im=G.seat_(im,505,dy)
        im=puffs(im,u); return b.burst(im,G.HX,1372,120+220*u,185+260*u,11) if u<.12 else im
    def puffs(im,u):
        e=1-cl(u/.34); return K4._pt(im,lambda c:[(c.arc(G.HX+d*(1+u*2.2),G.HY+y-30*u,r*e,0,7),G.fill(c,(.93,.94,.98),4*e)) for d,y,r in ((-92,20,19),(-112,2,13),(104,10,20),(128,-8,13),(-70,34,12),(84,30,13))]) if e>.1 else im
    G.G_=G_; J_old=G.J
    def J(t):
        v=t-T["catch"]
        if not 0<=v<.6: return J_old(t)
        im=G.BG("J0",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)); im=G.inwh(G.lamp(im,t),12); a=dip(v,1.7); im=G.seat_(tilt(im,a),507 if v<.34 else 118,DY*a)
        return K4._pt(im,lambda c:([(c.move_to(x,y),c.line_to(x+dx,y+dy)) for x,y,dx,dy in ((52,1372,-20,-14),(60,1340,-16,-22),(196,1346,18,-18),(204,1376,22,-8))],c.set_source_rgb(1,1,1),c.set_line_width(6),c.stroke())) if v<.12 else im
    G.J=J

# 4. the tail of "Vote Cain!" stays at his jaw while he leans (it pointed at the wallpaper), its card is out of the right edge; "Safe?" and "Open wide!" reach the ear, not the air over the hair, and follow Otto when he stands up straight   3.12-4.62, 5.18-5.84, 13.42-14.34 s
NOW=[0.]; F_old=G.frame
def frame(f): NOW[0]=f/G.FPS+1e-4; return F_old(f)
G.frame=frame
class Tip:
    def __init__(s,f): s.f=f
    def __getitem__(s,i): return s.f(NOW[0])[i]
if on(4):
    def cheek(t):
        _,n,r=G.at(G.SHK,t); px,py=(292,101) if n==402 else (283,97); x0=({402:68,403:72}[n])+150; fo={402:357,403:369}[n]; dx,dy,q=(px-300)*.5,(py-fo)*.5,math.radians(r); return x0+dx*math.cos(q)+dy*math.sin(q),b_(1)-4-dx*math.sin(q)+dy*math.cos(q)
    lamp226=lambda t:(333,1122) if int((t-T["open"])/.16)%4==3 else (304,1126)
    G.LINES[:]=[(l[:3]+(570,)+l[4:8]+(Tip(cheek),)) if l[0]=="Vote Cain!" else (l[:8]+(Tip(lamp226),)) if l[0]=="Open wide!" else l[:8]+((162,738),) if l[0]=="Safe?" else l for l in G.LINES]

# 5. Cain's shoe stands behind the sill, it does not go down through its front   3.07-4.98 s
if on(5):
    grip0=K4.grip
    def grip(im,n,x0,dy=0,rot=0):
        o=im.copy(); im=grip0(im,n,x0,dy,rot); s=(slice((SL(1)+1)*G.Z,(SL(1)+40)*G.Z),slice(182*G.Z,228*G.Z)); im[s]=K4.bagon(o)[s]; return im          # only where the shoe is: he himself hangs left of 182
    G.grip=grip

# 6. the glass falls outside: what flies at the wall comes back from it, nothing goes through the rooms and their floors   7.34-8.2 s
if on(6):
    def glass(im,x,y,u):
        def f(c):
            for a,v,s,q in G.GL:
                X=x+math.cos(a)*v*u*.9+30*u; X=X if X<202 else 404-X; Y=y+math.sin(a)*v*u*.7+560*u*u; r=q+u*9*(1 if q>3 else -1); z=9*s; c.new_path(); [c.line_to(X+z*math.cos(r+p),Y+z*math.sin(r+p)*(1.5 if p==0 else .8)) for p in (0,2.3,4.2)]; c.close_path(); c.set_source_rgb(.72,.88,1.); c.fill_preserve(); c.set_source_rgb(*G.INK); c.set_line_width(2.5); c.stroke()
        return K4._pt(im,f)
    G.glass=glass

# 7. the detective: across the cut at 9.52 he stays awake with his remote (he slept again for five pictures). At the end he gets up from behind the car (he was there from one picture to the next), walks, stops while
#    he shows his empty palm, walks on; his clip runs on and no longer jumps back (picture 97 to 36)   9.53-9.70, 19.93-23.1 s
if on(7):
    D_old=G.D
    def D(t):
        if t>=9.7: return D_old(t)
        im=G.BG(("D2",303,213),lambda:K4.det(213,G.tvv(303),k=.345)); return G.put(im,303,166,SL(3)+2,.45)
    G.D=D
    def Q(t):
        u=t-T["ruby"]; im=G.BG("Q0",lambda:G.full4({(0,1),(0,3),(1,4),(0,4)},cain="cain:o",top="shut",suz=True,m=0,bagp=False)); w=u-.06; c=max(0,w-.24)*24; n=G.W0+int(c); p=G.lupa(n)
        x=300+5.*(min(c,38)+max(0,c-62))                     # clip pictures 36-74 he walks, 74-98 he stands, then he walks on: 5 units a picture
        if w>0:
            up=150*(1-eo(w/.32)); o=im.copy() if up>1 else None; im=K4._st(im,p,172/p.shape[0],p.shape[1]/2,p.shape[0],x,1392+up)
            if o is not None: q=slice(int(1420*G.Z),int(1600*G.Z)); im[q]=o[q]
        for c_ in (b.don_car("back"),b.dent_car()): im=K4._st(im,c_,.40,958,1010,G.X0,G.Y0)
        return G.seat_(G.lamp(im,t),118)
    G.Q=Q

# 8. "Safe?" and "Obviously." come a quarter of a second sooner, so the crack and the break fall after the word and are heard (they were 19 and 9 dB under his voice)   5.2-7.0 s; the sound: pataisymai_4b_garsas.py
if on(8):
    G.LINES[:]=[(l[0],5.18,5.84)+tuple(l[3:]) if l[0]=="Safe?" else (l[0],5.86,6.90)+tuple(l[3:]) if l[0]=="Obviously." else l for l in G.LINES]
    B_8=G.B; G.B=lambda t:B_8(5.91 if 5.84<=t<5.91 else t)                 # the light goes over to Mr. Vale with his word

# 9. before the jump he holds his nose first, feet on the sill, and only then goes (he sat down again with his head in his hand)   14.26-14.46 s
LEAN=lambda t:12*cl((t-T["jump"]+.10)/.10)**2
if on(9):
    F_o=G.F
    def F(t):
        if not T["jump"]-.20<=t<T["jump"]: return F_o(t)
        o=225 if t<T["jump"]-.06 else 224; im=G.BG(("F",o),lambda:K4.o4(o,{224:70,225:70}[o])); return G.put(im,306,150,SL(4)+4+6*es((t-T["jump"]+.20)/.12),.46,rot=LEAN(t))
    G.F=F

# 10. the bag tips off the edge and falls in one path (it jumped 82 and 73 points in one picture, then hung)   17.36-18.22 s
if on(10):
    J_b=G.J
    def J10(t):
        u=t-T["bag"]
        if t>=T["catch"]: return J_b(t)
        im=G.BG("J0",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)); im=G.lamp(im,t); im=G.inwh(im,407 if u<.26 else 12); im=G.seat_(im,505 if u<.22 else 506)
        if u<.10: q=u/.10; x,y,r=130-27*q*q,576+12*q*q,-20-6*q
        else: q=(u-.10)/(T["catch"]-T["bag"]-.12); x,y,r=103+12*q,588+120*q+535*q*q,-26+48*q
        im=K4._st(im,b.bagl(),.076+.006*cl(u/.5),630,600,x,y,r); return G.lines(im,[(x-30,y-50,min(200,190*u)),(x,y-62,min(240,230*u)),(x+30,y-48,min(180,170*u))]) if u>.16 else im
    G.J=J10

# 11. no magenta left from the key inside the scissors' rings and under her chin   0.0-1.06 s
if on(11):
    pam2_=K4.pam2
    def pam2(n):
        p=pam2_(n).copy(); c=p[...,:3]; a=np.maximum(p[...,3],.05); B,Gr,R=(c[...,i]/a for i in range(3)); w=np.clip((np.minimum(B,R)-Gr-34)/40,0,1)*np.clip((R/np.maximum(B,1)-.80)/.12,0,1)*(p[...,3]>.02)          # red equal to blue: the key; her blouse is bluer
        q=cv2.GaussianBlur(w.astype(np.float32),(0,0),.7)*np.maximum(np.minimum(c[...,0],c[...,2])-c[...,1],0); c[...,0]-=q; c[...,2]-=q; return p
    K4.pam2=pam2

# 12. Ruby's lips change with every second picture at most, not every third   20.72-22.14 s
if on(12):
    def vis(t):
        u=t-G.VT
        if not 0<=u<G.VD: return "grin"
        i=int(u*G.VS); e=np.sqrt((G.VW[max(0,i-600):i+600]**2).mean())/.32
        if e<.16: return "M"
        k=u/G.VD; lab=("E","F","E","M") if k<.24 else ("E2","F","E") if k<.46 else ("E","P","F","M") if k<.78 else ("E","R","F"); return lab[int(u/.048)%len(lab)] if e>.34 else ("F","E")[int(u/.048)%2]
    G.vis=vis

# 13. Otto goes through his poses once: says ah, shows the drill (it buzzes), grins (the drill came for five pictures between two equal poses)   13.90-14.40 s
if on(13):
    F_13=G.F
    def F13(t):
        if not T["open"]+.48<=t<T["jump"]-.06: return F_13(t)
        im=G.BG(("F",226),lambda:K4.o4(226,82)); return G.put(im,306,150,SL(4)+4+6*es((t-T["jump"]+.20)/.12),.46,rot=LEAN(t)) if t>=T["jump"]-.20 and on(9) else G.put(im,302 if t>=T["jump"]-.20 else 305,156,SL(4)+2,.45)
    G.F=F13; lamp226=lambda t:(333,1122) if t>=T["open"]+.48 else (304,1126)
    G.LINES[:]=[(l[:8]+(Tip(lamp226),)) if l[0]=="Open wide!" else l for l in G.LINES]

# 14. he poses three times, not twice: both hands in his hair (fk_114) between the two; nothing stood still for 23 pictures any more   9.98-10.46 s
if on(14):
    D_14=G.D
    def D14(t):
        n=303 if t<9.98 else 114 if t<10.46 else 304
        if n==(303 if t<10.22 else 304): return D_14(t)
        m=214 if t>10.2 else 213; im=G.BG(("D14",n,m),lambda:K4.det(m,G.tvv(n),k=.345)); return G.put(im,n,166,SL(3)+2,.45)
    G.D=D14

# 15. the television with him in it comes out from under the phone's buttons (x 900-1053, now 792-945); Mr. Vale's face too   9.52-11.02, 5.1-7.0 s
if on(15):
    G.CAM2[:]=[(t,cx+72,cy,W) for t,cx,cy,W in G.CAM2]; G.CAMK[:]=[(t,cx+(20 if cx in (310,) else 0),cy,W) for t,cx,cy,W in G.CAMK]

if os.environ.get("MUTE"): G.LINES[:]=[]
if __name__=="__main__": import textwrap; exec(textwrap.dedent(open(P4._src).read().split('if __name__=="__main__":')[1]),G.__dict__)
