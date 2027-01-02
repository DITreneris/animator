"""Not Mine (money heist 5), the one redraw of 2 Jan 2027 (doc/perpiesimas.md).   . /tmp/cv/env.sh; OW=540 python3 nm9_film.py OUT.mkv a-b | nm9_film.py SHEET.png t,t,t
   Approved stills: ../v8/nm8_kadrai.py; film code: ../v7/nm3_film.py; the seat: ../../perziura_v5/sedi.py with the car at X0=285."""
import sys; ME11="/home/claude/ag/heist/serijos/s5/v9/"; A9=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v8")
import nm8_kadrai as K8; from nm8_kadrai import *; import nm_film as F, nm3_film as M3, sedi as SD
_st,_pt,_cell=NB._st,NB._pt,K8._cell
CX0,DX=285,-45
for m_ in (NB,K8,M3,F,W4,V,N): m_.X0=CX0
X0=CX0
F.T.clear(); F.T.update(ask=0.,me=1.40,vale=2.40,son=3.98,shot=4.98,pam=6.06,drop=7.62,close=8.46,lens=9.56,suz=10.94,cain=12.18,run=13.42,reach=14.28,hole=15.30,lion=16.16,club=17.70,end=21.76); T=F.T; TS=F.TS=M3.TS=5.24
M3.SAY.update(vale=99.,son=T["son"]+.08,suzan=T["suz"]+.14,cain=T["cain"]+.30,open=T["club"]+2.60); SC=F.SC=[k for k in T if k!="end"]
on2=lambda u:int(u*30+.01)//2                                 # the number of the drawing, on twos
# ---------- the seat: deeper, with a hard dark crease under him
_v=SD.vieta; SINK=4.
def vieta9(n,dy=0): return _v(n,dy+SINK,CX0)
EDGE=lambda x:float(np.interp(x-DX,[q[0] for q in SD.KRASTAS],[q[1] for q in SD.KRASTAS]))
def crease(s):
    a,z=SD.SX+DX-30,SD.SX+DX+47; X=np.linspace(a,z,24); t=s.tint; s.tint=None
    def f(c):
        c.new_path(); [c.line_to(x,EDGE(x)-1.5) for x in X]; [c.line_to(x,EDGE(x)+11.5*math.sin(math.pi*(x-a)/(z-a))**.6) for x in X[::-1]]; c.close_path(); c.set_source_rgba(.16,.02,.06,.72); c.fill()
        for x0,y0,x1,y1 in ((a-2,EDGE(a)+3,a-11,EDGE(a)+12),(z+1,EDGE(z)+4,z+11,EDGE(z)+11)): c.move_to(x0,y0); c.line_to(x1,y1); c.set_source_rgba(.16,.02,.06,.85); c.set_line_width(1.8); c.set_line_cap(1); c.stroke()
    s.pt(f); s.tint=t; return s
def seated(s,n,dy=0,dim=1.,rot=0):
    k,px,py,x,y,_=vieta9(n,dy); t=s.tint
    if n in (15,16): P,z=whole5(n),1; P=P*np.float32((dim,dim,dim,1))
    elif isinstance(n,str): P,z=pic("filipe_"+n),1
    else: z=int(np.clip(np.ceil(k*s.k),2,5)); P=inked(n,z)
    crease(s); s.tint=None; S_=SD.seselis(P,n,z); [s.st(S_,k/z,px*z,py*z,x,y,rot) for _ in (0,1)]; s.tint=t; return s.st(P,k/z,px*z,py*z,x,y,rot)
BAGP={n:(x+DX,y+SINK-1) for n,(x,y) in K8.BAGP_.items()}; BAGP[16]=BAGP[15]
def onknees(s,n,state,dy=0,peel=None,dim=1.,bdy=None): f=lambda s:seated(s,n,dy,dim); f(s); x,y=BAGP[n]; return bagk(s,state,x,y+(dy if bdy is None else bdy),f,peel)
def lifted(s,rot=0,state="lift",peel=None,face=None,dy=0):
    P,_=liftpic(state,peel); P=face(P) if face else P; k,px,py,x,y,_=vieta9("kelia",dy); z=min(1.,k*s.k*1.02); t=s.tint; crease(s); s.tint=None
    if z<.6: P=cv2.resize(P,None,fx=z,fy=z,interpolation=cv2.INTER_AREA)
    else: z=1.
    S_=SD.seselis(P,"kelia",z); [s.st(S_,k/z,px*z,py*z,x,y,rot) for _ in (0,1)]; s.tint=t; return st_rot(s,P,k/z,(px*z,py*z),x,y,rot)
CURL=K8.CURL=.20
def bag_(k=1,state="dry",peel=None):
    """while only a corner is up the lion cannot be read yet: wet cloth under it"""
    if peel is None or peel>.25: return K8._bag(k,state,peel)
    g0=D2.G["lion_mark"]; D2.G["lion_mark"]=lambda *a,**q:None
    try: return K8._bag(k,state,peel)
    finally: D2.G["lion_mark"]=g0
D2.bag=bag_
def night(s): carin(s); s.q=dusk(s.q,NIGHT); return s
def eyes(s): return s.pt(lambda c:(c.translate(DX,0),c.move_to(62,1386),c.line_to(-60,1352),c.line_to(-60,1432),c.line_to(62,1397),c.close_path(),c.set_source_rgba(1,.93,.55,.38),c.fill(),c.save(),c.translate(68,1391),c.rotate(-.22),c.scale(17,5.5),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(1,.95,.62),c.fill()))
def shift_eyes(p,E,dx,dy):
    """a drawing's own pupils moved inside its own whites; E: (pupil x, y, radius, where the lid ends, whites' box)"""
    P=p.copy(); c=P[...,:3]
    for x,y,r,lid,(x0,y0,x1,y1) in E:
        h,w=P.shape[:2]; W_=np.zeros((h,w),np.float32); W_[y0:y1,x0:x1]=((c[y0:y1,x0:x1].min(2)>195)&(np.ptp(c[y0:y1,x0:x1],axis=2)<22)); d=cv2.circle(np.zeros((h,w),np.float32),(int(x*8),int(y*8)),int((r+1.2)*8),1,-1,cv2.LINE_AA,3); d[:lid]=0; m=cv2.morphologyEx(np.maximum(W_,(d>.3).astype(np.float32)),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); m=cv2.GaussianBlur(m,(0,0),.5)[...,None]
        q=cv2.circle(np.zeros((h,w),np.float32),(int((x+dx)*8),int((y+dy)*8)),int(r*8),1,-1,cv2.LINE_AA,3)[...,None]; n_=np.float32((252,252,252))*(1-q)+np.float32((22,16,24))*q; c[:]=c*(1-m)+n_*m
    return P
# ---------- 1, 2, 5: the street
TALK9,WIDE9=(8,992,366),(6,904,440)
SHOT=(1,22,23,24,24,24,24,25,26,27); HOP=(0,-6,-10,-8,-3,1,0)
def street(t):
    f=int(round((t-TS)*30)); hit=f>=0; lit=f<2; talk=t<T["vale"]
    def mk(s):
        if lit: glow(s)
        carin(s)
        if not lit: s.q=dusk(s.q,NIGHT)
        return s
    k=("A2" if hit else "A") if lit else "D"; s=still(k+("/tk" if talk else "/st"),mk,*(TALK9 if talk else WIDE9)); u=t-T["me"]
    if not hit and int(t/.24)%2==0: eyes(s)
    if not lit: s.tint=FIG
    if t<T["me"]: seated(s,118,-1.6*(int(t/.20)%2))
    elif talk: onknees(s,16 if u<.10 else 15,"dry",0,bdy=-5 if u<.065 else 1.5 if u<.13 else 0)
    elif f<2: seated(s,118)
    elif f<14: seated(s,507,HOP[min(f//2,6)])
    else: seated(s,"k8",-2 if f<16 else 0)
    if not lit: s.tint=(.97,.95,.94)
    if not hit: i=int(t*12)%62 if talk else int((TS-t)*12+.01); F.mus(s,"valo_pistoleta",1+(i if i<32 else 62-i))
    elif f<2: F.mus(s,"valo_pistoleta",1)
    else: F.mus(s,"issauna",SHOT[f//2] if f//2<len(SHOT) else 28,keep=20000)               # 28: he looks at the lamp, and stays so
    s.tint=None; x,y,k_=LAMP; lampin(s,x,y,k_,"ON" if not hit else "ON_HIT" if lit else "OFF",(y-HOLE)/k_)
    if 0<=f<2: s.st(flash(),.20,14,F.flash_mid(),MUX+89,1459)
    if f>=2: v=cl((f/30.-.05)/.38); s.pt(lambda c:(c.save(),c.translate(312+26*v,1458+154*v*v),c.scale(1,1-.5*(v>=1)),cloth(c,0,0,.35-1.6*(1-v),1.05),c.restore()))
    bub(s,t,.12,T["me"],"Who stole the bag?",170,520,690,156,78,s.X(287,1412),790); return bub(s,t,T["me"]+.14,T["vale"],"Me.",52,560,250,160,96,s.X(93,1309),160)
# ---------- 3: Vale: the street, the switch, click, dark, the line
VE=((219.5,114.5,8.6,112,(198,108,238,132)),(280.5,112.5,8.6,110,(260,106,300,130)))
@b.once
def vale_calm(): return key_cream(cv2.imread("/home/claude/ag/heist/ep4/src/valeE.jpg").astype(np.float32)[518:1018,1030:1530],low=10.,hole=700)
def vale(t):
    u=t-T["vale"]; m=at([(0,0),(.12,1),(.38,2),(.60,3),(.72,4)],u)[1]; VX_=CX[1]+74; VW_=206
    def room_(s):
        if m<3: p=vale_calm(); p=p if m==0 else shift_eyes(p,VE,-6.5,5.5) if m==1 else shift_eyes(p,VE,8.5,2.5)
        else: p=vale_sw()
        s.st(p,.40,256,395,VX_-4,b_(2)-14); frontz(s,1,2,b.VDESK)
        if m<3: K8.lightsw(s)
    def mk(s): inroom(s,1,2,room_,tone=off if m==4 else None); return s
    s=still("B/v9%d"%m,mk,CX[1]+WW/2-VW_/2,RY[2]-20,VW_)
    if m==3: sx,sy=CX[1]+156,b_(2)-69; s.pt(lambda c:([(c.move_to(sx+r0*np.cos(a),sy+r0*np.sin(a)),c.line_to(sx+r1*np.cos(a),sy+r1*np.sin(a))) for a,r0,r1 in ((-1.57,20,29),(-1.1,22,30),(-2.05,22,30))],c.set_source_rgb(1,1,1),c.set_line_width(3.4),c.stroke()))
    if m<4: cellz(s,206,.80,62,70,CX[1]+34,b_(2)+(75 if m<2 else 73),22)
    return bub(s,u,.72,9,"No comment.",250,190,580,176,92,s.X(VX_,b_(2)-92),540)
# ---------- 6: Pam
rg_=np.random.default_rng(11); TAU=np.linspace(0,.115,90); _n=np.interp(TAU,np.linspace(0,.115,9),[6.4,5.6,4.4,4.9,3.6,3.0,3.5,2.4,2.0]); BIG=[(-.012,-36,-20,4.6),(-.02,-70,40,3.6),(.01,-20,75,3.9),(.02,30,-65,3.1),(.045,-10,-30,3.3),(.06,10,70,2.5),(.085,40,-10,2.6)]
def stream(s,j,X,Y):
    """coffee thrown from the rim at X,Y; j seconds since the jerk. Thrown over .115 s, so it is a thread that thins and breaks; every bit flies its own parabola"""
    P=lambda a,dvx=0,dvy=0,q_=0:(X+(-335+dvx)*a+(18*math.sin(q_*62))*a*4,Y+(-118+dvy)*a+470*a*a); L=[]
    for q,r in zip(TAU,_n):
        a=j-q
        if a<0: continue
        L.append((*P(a,40*math.sin(q*95)*(q/.115),0,q),max(0,r*(1-1.6*max(0,a-.08))-(3.4*max(0,math.sin(q*74+.4))**3*cl((a-.07)*9)))))
    D_=[(*P(j-q,vx,vy),r) for q,vx,vy,r in BIG if j-q>.02]
    def f(c):
        for w in (2.1,0):
            for x,y,r in L+D_:
                if r>.7: c.new_path(); c.arc(x,y,r+w,0,7); c.set_source_rgb(*(INK if w else N.COFF)); c.fill()
        for x,y,r in D_+L[:1]:
            if r>2.4: c.new_path(); c.arc(x,y,r*.55,math.radians(195),math.radians(285)); c.set_source_rgb(*K8.SHINE); c.set_line_width(1.5); c.set_line_cap(1); c.stroke()
    return s.pt(f)
PUP=(32,35,38,42,46); PBANG=.90; PDN=((.07,46,4,-4),(.20,38,4,-2),(.27,82,1,0),(.33,86,0,0),(.40,89,0,0),(.46,92,0,0),(9,95,0,0))
def pam(t):
    u=t-T["pam"]; j=u-PBANG
    if u<.30: i,dx,dy=24,0,0
    elif u<PBANG: i,dx,dy=PUP[min(on2(u-.30),4)],0,0
    else: i,dx,dy=next(q for q in PDN if j<q[0])[1:]
    def mk(s):
        def f(s):
            herself(s,i,dx,dy)
            if i==24: K8.coffee_in(s); K8.steam(s)
        return inroom(s,0,0,f)
    s=still(("P0" if j<0 else "E")+"/p9%d,%d"%(i,dx),mk,K8.PX0,K8.PY0,K8.PW)
    if .066<=j<.62: keep=s.q.copy(); X,Y=K8.cupxy(362,502); stream(s,j-.05,X+4,Y-2); g1=glassmask(s,0,0); s.q=keep*(1-g1)+s.q*g1
    return s
# ---------- the drop
RUNS0,DROPS0=list(D2.RUNS),list(D2.DROPS)
def runs_to(g1):
    """how far down the coffee has run, 0..1; None: the prop as it was"""
    D2.RUNS[:]=RUNS0 if g1 is None else [(r[0],r[1],r[2],max(440,400+(r[3]-400)*g1),*r[4:]) for r in RUNS0]; D2.DROPS[:]=DROPS0 if g1 is None else [d for d in DROPS0 if d[1]<440+380*g1 and g1>.5]
HIT9=(108,1389)
def dropf(t):
    u=t-T["drop"]
    if u<.30:
        s=still("E/w9",lambda s:inroom(s,0,0,lambda s:herself(s,95)),84,160,322); y=322+430*u+1500*u*u; K8.onedrop(s,112,y); return K8.smalld(s,[(122,y-34,11,.1),(103,y-52,9,0),(117,y-84,10,.1)])
    v=u-.30; fall=v<.20; s=still("E/a9",night,-1,1168,218); s.tint=FIG
    if fall: onknees(s,113,"dry"); s.tint=None; y=1196+(HIT9[1]-1196)*(v/.20)**1.15; K8.onedrop(s,108,y); return K8.smalld(s,[(98,y-60,10,0),(114,y-100,9,0)])
    l=v-.20; dy=at([(0,2.),(.066,4.5),(.13,2.),(.20,-1.),(.27,0.)],l)[1]; n=113 if l<.10 else 502; runs_to(.18); onknees(s,n,"wet",dy*.4,bdy=dy); runs_to(None); s.tint=None; x,y=HIT9
    def f(c):
        if l<.10:                                             # it bursts: one wet star, the ink first
            G_=[(0,0,6.)]+[(math.cos(a)*d*m,math.sin(a)*d*m*.8,r) for a,m in ((-2.9,1.1),(-2.35,.9),(-1.8,1.15),(-1.2,.85),(-.7,1.1),(-.2,.95),(.9,.6),(2.2,.6)) for d,r in ((7,3.6),(11,2.6),(15,1.7))]
            for w in (1.9,0):
                for dx,dy_,r in G_: c.new_path(); c.arc(x+dx,y-3+dy_,r+w,0,7); c.set_source_rgb(*(INK if w else N.COFF)); c.fill()
        if .066<=l<.34:
            for a,e,r in ((-1.,-1.5,3.),(-.55,-2.,2.4),(.6,-2.,2.5),(1.,-1.4,3.),(-1.6,-.8,2.1),(1.6,-.85,2.1)): vx,vy=a*105,e*80; X,Y=x+vx*(l+.11),y-4+vy*(l+.08)+520*l*l; c.new_path(); c.arc(X,Y,r,0,7); c.set_source_rgb(*N.COFF); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.8); c.stroke()
    return s.pt(f)
# ---------- the cause, close: the runs reach the sticker, its corner lets go
def close(t):
    u=t-T["close"]; i=on2(u); g1=min(1.,.18+.82*(i*2/30.)/.44) if u<.46 else 1.; peel=None if u<.50 else at([(.50,.05),(.57,.09),(.64,.14),(.72,.19),(.80,.23),(.88,CURL)],u)[1]
    def mk(s):
        s.q=cv2.GaussianBlur(s.q,(0,0),9); [s.st(N.sub(carp(n),300,440,700,1030),.40,958-300,1010-440,X0,Y0) for n in ("back","dent")]; s.q=dusk(s.q,(.74,.68,.66)); s.tint=(.97,.95,.94); f=lambda s:seated(s,113); f(s)
        runs_to(g1)
        try: bagk(s,"lift" if peel else "wet",*BAGP[113],f,peel)
        finally: runs_to(None)
        s.tint=None; return s
    return still("H/c9%.2f,%s"%(g1,peel),mk,108-41,1321,82)
# ---------- 7
def lens(t):
    u=t-T["lens"]; n=113 if u<.52 else 16 if u<.59 else 15; s=still("F/l9",night,-107,1090,336); rag(s); s.tint=FIG; hop=-2.5 if .59<=u<.66 else 0
    onknees(s,n,"lift",hop,CURL,K8.DIM15 if n in (15,16) else 1.,bdy=0); x,y=BAGP[n]; a=eo((u-.10)/.26); nod=-1.5*math.sin(math.pi*cl((u-.86)/.3)); F.lens205(s,x-.5-22*(1-a),y-13.4-6*(1-a)+nod,.54); s.tint=None
    return bub(s,u,.14,1.36,"Whose is this?",44,250,520,166,76,s.X(23,1376),170)
# ---------- 10: down the stairs, tap, tap, TAP
RUN=(("R0",0,0),("R2",2,10),("R0",10,12),("R3",12,20),("R0",20,22),("R4",22,99))
def run(t):
    f=int(round((t-T["run"])*30)); k=[q for q in RUN if f>=q[1]][-1]; s=still(k[0]+"/r9",lambda s:street0(s),-28,626,440)
    if k[0] in ("R2","R3"):
        j=int(k[0][1]); i=(f-k[1])//2; keep=s.q.copy(); m=glassmask(s,0,j); s.tint=(.94,.94,.94); p=inked(407,2); s.st(p,.235,410,710,CX[0]+(178,122,66,10)[i],b_(j)-8-(5 if i%2 else 0),(5,0,5,0)[i]); s.tint=None; s.q=keep*(1-m)+s.q*m
    s.tint=MOON; lifted(s,0,"lift",CURL); s.tint=None; return s
# ---------- he peeks, he reaches, he sees the detective and is gone
def peek(s,dx):
    """his head out of the dentist's side window, the rest behind the corner of the house"""
    z0=s.q.copy(); p=clean("cain_12"); s.tint=(.98,.95,.93); s.st(p,.86,62,0,213+dx,RY[4]+30); s.tint=None; A=s.q; X=lambda v:int(np.clip(s.X(v,0)[0],0,1080)); Y=lambda v:int(np.clip(s.X(0,v)[1],0,1920)); A[:,X(213):]=z0[:,X(213):]; A[Y(SL(4)+1):,:]=z0[Y(SL(4)+1):,:]; s.q=A; return s
REACH=[(0.,"A",226,-53,0),(.07,"A",210,-51,0),(.13,"A",201,-49,4),(.20,"A",199,-48.5,9),(.34,"s14",197,-48,12),(.44,"s14",195,-46.5,13),(.56,"s14",197,-49,13),(.64,"s14",196,-47,13),(.72,"s14",197,-48,13)]
def key2(L,u):
    for a,c in zip(L,L[1:]):
        if u<c[0]: e=es((u-a[0])/(c[0]-a[0])); g1=e if a[1]==c[1] else 0; return a[1],a[2]+(c[2]-a[2])*g1,a[3]+(c[3]-a[3])*g1,a[4]+(c[4]-a[4])*e
    return L[-1][1:]
def reach(t):
    u=t-T["reach"]; s=still("R4/c9",street0,-42,1028,318); r=0 if u<.32 else key2(REACH,u-.32)[3]; s.tint=MOON; lifted(s,r,"lift",CURL); s.tint=None
    if u<.32: peek(s,at([(0,30),(.066,8),(.13,-6),(.26,4)],u)[1])
    else: n,fx,th,_=key2(REACH,u-.32); K8.out8(s,n,fx,th)
    return s
def hole(t):
    u=t-T["hole"]; s=still("R4d/h9",street0,8,962,408); rag(s); s.tint=MOON; lifted(s,13 if u<.34 else 5 if u<.40 else 0,"lift",CURL); s.tint=None
    if u<.26: K8.out8(s,"s14",197,-48)
    elif u<.33: K8.out8(s,"A",216,-52)
    elif u<.40: K8.out8(s,"A",234,-53)
    x,y,k=LAMP; s.tint=(.95,.92,.90); lampin(s,x,y,k,"OFF",(y-HOLE)/k); s.tint=MOON; F.lens205(s,x-1+1.6*math.sin(math.pi*cl((u-.45)/.3)),HOLE,.60,1.9); s.tint=None; return s
# ---------- 11: peels .2, falls .3, his eyes go with it, the lion stands
LV9=(110-54,1200.,110.)
def live(t=None,state="gone",peel=None,ey=None,at_=LV9,key_="tv"):
    def mk(s): s.q=cv2.GaussianBlur(s.q,(0,0),11); [s.st(N.sub(carp(n),300,440,700,1030),.40,958-300,1010-440,X0,Y0) for n in ("back","dent")]; s.q=dusk(s.q,(.74,.68,.66)); s.tint=(.99,.97,.96); lifted(s,0,state,peel,K8.look(*ey) if ey else None); s.tint=None; return s
    return still("R0/%s%s%s%s"%(key_,state,peel,ey),mk,*at_)
def lion(t):
    u=t-T["lion"]; st,pl=at([(0,"lift",CURL),(.10,"half",.34),(.167,"half",.50),(.233,"half",.70),(.30,"gone",None)],u)[1:]; ey=at([(0,None),(.167,(-2,-5)),(.30,(-3,4)),(.43,(-6,9)),(.66,(-4,6)),(.73,None)],u)[1]; s=live(t,st,pl,ey,LV9,"v")
    v=u-.30
    if 0<=v<.40: _,(bx,by,z)=liftpic("gone",None); k,px,py,x,y,_=vieta9("kelia"); P=D2.sticker(z*k*s.k,wet=True); s.st(P,1/s.k,P.shape[1]/2,P.shape[0]/2,x+(bx-px)*k+3+36*v,y+(by-py)*k+5+70*v+560*v*v,-25-330*v)
    N.live(s)
    if int(u*30)%30>=18: s.q=_pt(s.q,lambda c:(c.arc(139,292,15.5,0,7),c.set_source_rgb(.88,.12,.14),c.fill()),1)
    return s
# ---------- 12: cards, eyes to the television, hands stop, cards down, and only then the head
DE=((273,171,9.6,172,(250,170,298,192)),(340,171,9.6,172,(318,170,366,192)))
@b.once
def tvp():
    TW,TH=540,566; W,H=TW-52,TH-78; z=1080/W; q=live(at_=(110-39,1221.,84.)).q; pc=q[:int(1080*H/W)].copy(); return _pt(pc,lambda c:(c.rectangle(20*z,18*z,104*z,40*z),fill(c,(.88,.12,.14)),c.arc(39*z,38*z,6.5*z,0,7),fill(c,(1,1,1)),c.select_font_face("Lilita One"),c.set_font_size(27*z),c.move_to(53*z,47.5*z),c.set_source_rgb(1,1,1),c.show_text("LIVE")),1)
RAISE=K8.RAISE
def room12(card,look_,cards,deg):
    sys.path.insert(0,"/home/claude/ag/heist/club"); import club_kit as K_
    D=470; im=K_.room("sign_wall",.66,at=(560,1130)); im=np.vstack([im[D:],np.repeat(im[-1:],D,0)]); im=K_.sign(im,540,407,1.42,deg); im=plaque(im,300,650,102)
    if card=="side": p=K8.side_nochair(); ys=np.where(p[...,3].max(1)>.5)[0][0]; im=_st(im,p,1.,p.shape[1]/2,ys,800,812-RAISE,z=1)
    else: p=_cell("dad16",card); x0,y0,x1,y1=b.box(p); p=shift_eyes(p,DE,-7.5,1.) if look_ else p; im=_st(im,p,1.50,(x0+x1)/2,y1,752,1496-RAISE,z=1)
    im=K_.table(im,"front",.86); g_,c_=K_.surf(); K_.card(c_,912,1560,.42,1.42,"b"); im=K_.over(im,g_); im=_pt(im,lambda c:[K8.cardb(c,x,y,a) for x,y,a in cards],1); return N.tvset(im,tvp(),30,840,540,566)
CL=[(0,2,0,()),(.20,1,0,()),(.48,1,1,()),(.86,2,1,()),(.96,3,1,()),(1.08,3,1,K8.RIMC),(1.20,4,1,K8.KEEPC),(1.40,"side",0,K8.KEEPC),(2.00,4,0,K8.KEEPC)]
def club(t):
    u=t-T["club"]; card,lk,cards=at(CL,u)[1:]; fl=2.06; deg=180-30*int(cl((u-fl)/.36)*6.001) if u<fl+.40 else 30 if u<fl+.465 else 0
    s=on(BG(("club",card,lk,len(cards),cards and cards[0][0],deg),lambda:room12(card,lk,cards,deg)),0,0,1080)
    if int(round(u*30))%30>=18: s.q=_pt(s.q,lambda c:(c.arc(30+26+39,840+26+38,7.6,0,7),c.set_source_rgb(.88,.12,.14),c.fill()),1)
    if card==4:
        p=_cell("dad16",4); x0,y0,x1,y1=b.box(p); mx,my=F.DM; lips(s,752+(mx-(x0+x1)/2)*1.5,1496-RAISE+(my-y1)*1.5,52*1.5,lev("open",t),skinof(p,290,246,320,252),0,(.60,.13))
    return bub(s,u,2.56,9,"We're open.",486,530,450,140,80,(611,904),545)
FN=F.FN; FN.clear(); FN.update(ask=street,me=street,vale=vale,son=son,shot=street,pam=pam,drop=dropf,close=close,lens=lens,suz=suzan,cain=cain,run=run,reach=reach,hole=hole,lion=lion,club=club)
frame=F.frame; NF=int(round(T["end"]*FPS)); CUT=[int(math.ceil(v*FPS-.01)) for v in T.values()]; O1=(int(T["drop"]*30),int((T["drop"]+.52)*30))
if __name__=="__main__":
    if A9[0].endswith(".png"):
        L=[]; w=int(os.environ.get("SW","300")); nc=int(os.environ.get("NC","8"))
        for x in A9[1].split(","): a=cv2.resize(frame(int(round(float(x)*FPS))),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%nc); cv2.imwrite(A9[0],np.vstack([np.hstack(L[i:i+nc]) for i in range(0,len(L),nc)])); sys.exit()
    a,z=(int(x) for x in A9[1].split("-")); oh=OWD*16//9; t0=time.time(); import resource
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","ffv1",A9[0]],stdin=subprocess.PIPE); last=None
    for f in range(a,z):
        c0=max([q for q in CUT if q<=f]); q=f if O1[0]<=f<O1[1] else c0+(f-c0)//2*2                # the falling drop on ones
        if last is None or last[0]!=q: last=(q,cv2.resize(frame(q),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.write(last[1])
    p.stdin.close(); p.wait(); print(a,z,"%.0f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
