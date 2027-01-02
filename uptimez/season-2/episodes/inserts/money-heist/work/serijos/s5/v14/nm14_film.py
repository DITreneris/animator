"""Not Mine, round 5, picture only, on top of ../v13/nm13_film.py: the wig's own beat, one way down through the house, dark outline of the lifted bag, the spray from Pam's lips, one real move in each of the three still shots.
   . /tmp/cv/env.sh; python3 nm14_film.py SHEET.png t,f120,t | OW=540 python3 nm14_film.py OUT.mkv a-b | python3 nm14_film.py juosta"""
import sys; A14=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v13")
import nm13_film as Z13
# Mr. Mustard's bought voice is slower: the question + .10 s, "Whose is this?" + .30 s; - .10 s at the end of the shot (he only stands in the dark)
_D=dict(me=3,vale=3,son=3,shot=3,suz=9,cain=9,run=9,reach=9,hole=9,lion=9,club=9,end=9)
for _k,_n in _D.items(): Z13.T[_k]+=_n/30.
for _k in ("T0","HIT","SEC","S5_","S6_","S7_"): setattr(Z13,_k,getattr(Z13,_k)+9)
for _m in (Z13,Z13.N1,Z13.R,Z13.F,Z13.M3,Z13.Q): _m.TS=Z13.TS+.1 if _m is Z13 else Z13.TS
for _k,_n in dict(son=3,suzan=9,cain=9,open=9,me=3).items(): Z13.M3.SAY[_k]+=_n/30.
from nm13_film import *; Z12,R,Q,M3,F,N1,K8=Z13.Z12,Z13.R,Z13.Q,Z13.M3,Z13.F,Z13.N1,Z13.K8; _pt=R._pt; import inspect
M3.T=T
M3.W_["son"]=M3.sf.read("/home/claude/ag/heist/garsai/sunus_1.wav"); M3.SAY["son"]=T["son"]+.04; GA="/home/claude/ag/heist/garsai/"; WHO0,WHOSE0=.04,T["lens"]+.06; M3.SAY.update(who=WHO0,whose=WHOSE0)
for _n in ("who","whose"): _a,_r=M3.sf.read(GA+"mustard_%s.wav"%_n); M3.W_[_n]=(_a/abs(_a).max()*.75,_r)
#               # his bought voice
# ---------- 3: the lifted bag has a dark outline like everything else
M3.RIMC=np.float32((26,18,24)); _el=M3.el; M3.el=lambda n:_el(7 if n==15 else n)
LAP=True                                                           # the bag on his lap has the same dark outline
if LAP: sys.modules["nm_v4"].RIMC=np.float32((26,18,24)); sys.modules["nm_v4"].el=lambda n,_e=sys.modules["nm_v4"].el:_e(n*.45)
# ---------- 1: the wig. At the hit he is still bald, the wig above him; it is back on his head with the second hit
S5_,S6_,S7_=SEC+6,SEC+12,SEC+18
@b.once
def wig_split():
    """B2 in its two own pieces: the wig, whole, and the man without it; cut along the ink line of his skull, which both keep"""
    p=cb("B2").astype(np.float32); O=lambda L:np.int32([((90+x/4.)*16,(90+y/4.)*16) for x,y in L]); up=[(60,30),(470,30),(880,330),(880,620),(858,690),(806,752)]
    def m(e): L=up+[(x,y+e) for x,y in ((768,752),(742,736),(702,710),(652,695),(600,688),(550,690),(500,701),(466,714))]+[(452,712),(400,690),(60,700)]; a=np.zeros(p.shape[:2],np.uint8); cv2.fillPoly(a,[O(L)],255,cv2.LINE_AA,4); return (a/255.).astype(np.float32)[...,None]
    w=p*m(2); E=[(90+x/4.,90+y/4.) for x,y in ((466,712),(500,699),(550,689),(600,687),(652,694),(702,709),(742,735),(766,750))]; w=_pt_line(w,E); return w,p*(1-m(-7))
def _pt_line(w,E):
    """the open under edge of the wig closed with the drawing's own ink"""
    a=np.zeros(w.shape[:2],np.uint8); cv2.polylines(a,[np.int32([(x*16,y*16) for x,y in E])],False,255,3,cv2.LINE_AA,4); a=(a/255.).astype(np.float32)[...,None]; return w*(1-a)+np.dstack([np.float32((26,18,24))*a,a])
WIGA=(240,262)                                                     # where the wig sits on the skull, in B2
def bald(s,x,y,rot,lift_,tilt=0.):
    """the man of B2 and his wig, lift_ units above its place"""
    w,m=wig_split(); k0=KNOT["B2"]; s.tint=(.93,.90,.90); M3.st_rot(s,m,BK,k0,x,y,rot); a=math.radians(rot); dx,dy=(WIGA[0]-k0[0])*BK,(WIGA[1]-k0[1])*BK; X,Y=x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a)
    M3.st_rot(s,w,BK,WIGA,X+.10*lift_,Y-lift_,rot+tilt); s.tint=None
LB=(262,DOOR-10.)
def reach(t):
    f=int(round((t-1e-4)*30))
    if f<HIT or f>=S7_: return Z13.reach(t)
    d=dip13(f); s=still("R4/c13",street13,*CAM); car(s,d,-.16*d); lines(s,f); v=f-HIT
    if f<SEC:
        h=at([(0,0),(5,0),(6,4),(7,8),(9,11),(11,7),(12,3)],v)[1]; r=at([(0,-14),(2,-20),(4,-17),(7,-10),(10,-6),(12,-9)],v)[1]; L=at([(0,7),(1,13),(2,19),(3,24),(4,28),(6,31),(8,30),(9,27),(10,22),(11,15),(12,7)],v)[1]
        if h<4: under(s,278,DOOR+d)
        bald(s,LB[0],LB[1]+d-h,r,L,-.5*L)
    elif f<S5_: lie(s,"B4",d)
    else: lie(s,"B5" if f<S6_ else "B6",d)
    thief(s,f,d); return s
# ---------- 2: he runs out of his room to the right; one lit window; the ground window
RUNCUT=10; V3=sys.modules["nm_v3"]
@b.once
def smooth(n):
    """a cell of the sixteen poses, three times larger, its ink line smooth as on the other near figures"""
    g0=V3.gg; V3.gg=lambda _:b.rgba(b.H_+"poz/%s.png"%n).astype(np.float32)
    try: return V3.inked(n,3,1.,1.1)
    finally: V3.gg=g0
def run(t):
    f=int(round((t-T["run"])*30)); j=min(f,RUNCUT-1)//2
    if f<RUNCUT:
        def g(s):
            F.yes_things(s); p=smooth("cain_11" if j==0 else "cain_07"); X=CX[0]+(92,112,140,168,0)[j]
            if j<4: s.st(p,.73/3,p.shape[1]/2,p.shape[0],X,b_(1)-9-(5 if j==2 else 0))
            frontz(s,0,1,CHAIR)
        return F.room("G9/r14%d"%j,0,1,g,None)
    i=(f-RUNCUT)//2; s=still("R3/r14",lambda s:street0(s),58,846,340)
    if i<6:
        keep=s.q.copy(); m=glassmask(s,0,3); s.tint=(.94,.94,.94); p=inked(407,3); s.st(p,.235*2/3,410*1.5,710*1.5,CX[0]+(158,130,101,72,42,10)[i],b_(3)-8-(5 if i%2 else 0),(5,0,5,0,5,0)[i]); s.tint=None; s.q=keep*(1-m)+s.q*m
    else: s=still("R4/r14",lambda s:street0(s),58,846,340)
    s.tint=MOON; lifted(s,0,"lift",CURL); s.tint=None; return s
# ---------- 4: the coffee comes out of her mouth
def pam(t):
    """the cup is torn from her lips; what was in her mouth goes out in one thin stream, from the lips, which shut again; the same flat face"""
    u=t-T["pam"]; j=u-R.PBANG
    if j<R.JF: return _pam(t)
    i,dx,dy=next(q for q in R.PDN if j<q[0])[1:]; look_=i==95 and .47<=j<.58; o=at([(0,1.),(R.JF+.14,.5),(R.JF+.27,0.)],j)[1]; mx,my=PM(i); X,Y=PXL+dx+mx*Q.M3.KP_*2,PYT+dy+my*Q.M3.KP_*2
    def mk(s):
        def f(s): R.pamz(s,i,dx,dy,look_); M3.lips(s,X,Y,11.5,o,M3.skinof(M3.pamf(86),170,250,180,256),0,(.95,.30),False)
        return inroom(s,0,0,f)
    s=still("E/p14%d,%d,%d,%d,%.1f"%(i,dx,dy,look_,o),mk,K8.PX0,K8.PY0,K8.PW)
    if j<.66: keep=s.q.copy(); R.thread(s,j-R.JF+.03,X-3.2,Y+1.); g1=glassmask(s,0,0); s.q=keep*(1-g1)+s.q*g1
    return s
@b.once
def PM(i):
    """the middle of her own mouth line in a frame of the clip"""
    p=M3.pamf(i); return M3.linemouth(p,170,222,250,252)
_pam=R.pam
# ---------- 6a: he stops wiping, lifts the cloth up before his eyes, and wipes on
WIPE=((0,1),(.07,3),(.13,5),(.20,8),(.27,11),(.33,14),(.40,16),(.47,18),(.53,20),(.60,22),(.67,23),(.73,24),(.80,25),(1.07,24),(1.13,22),(1.20,20),(1.27,18),(1.33,16),(1.40,14))
_mus=F.mus
@b.once
def _sk(): a=N1.N.clip_frame("valo_pistoleta",1); return np.dstack([a,np.ones(a.shape[:2],np.float32)])
@b.once
def mouth(n):
    """where his own shut mouth is in this frame of the clip: under the moustache, which is followed"""
    a=N1.N.clip_frame("valo_pistoleta",1); c=N1.N.clip_frame("valo_pistoleta",n); q=cv2.matchTemplate(c[150:520,760:1180],a[285:400,865:1020],cv2.TM_SQDIFF); x,y=cv2.minMaxLoc(q)[2]; k=232/955.; return MUX+(950+760+x-865-907.5)*k,1590+(403+150+y-285-1036.)*k
def ask(t):
    n=at(WIPE,t)[1]
    def m(s,name,k,*a,**q):
        _mus(s,name,n if name=="valo_pistoleta" else k,*a,**q); o=M3.lev("who",t)
        if o>0: x,y=mouth(n); M3.lips(s,x,y,13.4,o,M3.skinof(_sk(),948,408,972,414),0,(.62,.30))
        return s
    def bu(s,t_,a,z,text,x,y,w,h,size,tip,bx): return _bub(s,t_,a,z,text,x,y,w,h,size,s.X(262,1390) if text[0]=="W" else tip,700 if text[0]=="W" else bx)
    _bub=R.bub; F.mus=m; R.bub=bu
    try: return R.street(t)
    finally: F.mus=_mus; R.bub=_bub
# ---------- 6b: the son shuts both eyes for the lie; one opens; he sees us and shuts it
BE=((455.,346.,40.5,41.5),(583.,347.,40.5,41.5))                   # his eyes in the drawing: middle, half axes with the ink rim
@b.once
def boy14(l,r):
    """his own drawing; no drawing of him has shut eyes, so the lid is his own skin and one ink line, as his shut mouth is"""
    p=b.boy().copy()
    for shut,(x,y,a,c_) in zip((l,r),BE):
        if not shut: continue
        sk=p[int(y+c_+8):int(y+c_+13),int(x-10):int(x+10)].reshape(-1,4).mean(0); h,w=p.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); m=(((xx-x)/a)**2+((yy-y)/c_)**2<1.22).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]; p=p*(1-m)+sk*m
        q=np.linspace(math.radians(158),math.radians(22),25); e=np.zeros((h,w),np.uint8); P_=[(x+.90*a*math.cos(v),y+4+.62*c_*math.sin(v)) for v in q]
        for g,(A,B) in enumerate(zip(P_,P_[1:])): cv2.line(e,tuple(int(v*16) for v in A),tuple(int(v*16) for v in B),255,int(round(4+4*math.sin(math.pi*(g+.5)/24))),cv2.LINE_AA,4)
        e=(e/255.).astype(np.float32)[...,None]; p=p*(1-e)+np.float32((26,18,24,1))*e
    return p.astype(np.float32)
def son(t):
    u=t-T["son"]; l,r=at([(0,0,0),(.13,1,1),(.57,0,1),(.83,1,1)],u)[1:]; g0=b.boy; P=boy14(l,r); b.boy=lambda:P; rm=F.room; M3.room,k0=(lambda key,*a:rm("%s/e%d%d%s"%(key.split("/")[0],l,r,key.split("/")[1]),*a)),M3.room
    try: return _son(t)
    finally: b.boy=g0; M3.room=k0
_son=M3.son
# ---------- 6c: bent over the sticker he asks; then he straightens up, his palm open
LUP=((.60,75),(.667,77),(.733,80),(.90,84),(1.10,88),(1.35,92))
@b.once
def lupa(i):
    a=cv2.imread("/home/claude/ag/heist/serijos/s4/mustard/w_%03d.png"%i).astype(np.float32); B,G,R_=a[...,0],a[...,1],a[...,2]; d=G-np.maximum(R_,B); al=1-np.clip((d-18)/40,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3),np.uint8)),(0,0),.7); n,l,s_,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8)); k=1+int(np.argmax(s_[1:,4])); al*=cv2.dilate((l==k).astype(np.uint8),np.ones((3,3),np.uint8)); c=a.copy(); c[...,1]=np.minimum(G,np.maximum(R_,B)+6); return np.dstack([c*al[...,None],al]).astype(np.float32)
_l205=F.lens205
def lens(t):
    u=t-T["lens"]
    bu=lambda s,t_,a,z,*q:_b0(s,t_,a,9 if z==1.36 else z,*q); _b0=R.bub
    if u<LUP[0][0]:
        def bent(s,lx,ly,k,*a):
            _l205(s,lx,ly,k,*a); o=M3.lev("whose",t)
            if o>0: tt_=np.float32(s.tint if s.tint is not None else (1,1,1))[::-1]; M3.lips(s,lx+(169-K8.LENS[0])*k,ly+(133.5-K8.LENS[1])*k,27*k,o,tuple(np.float32(M3.skinof(K8.gg(205),160,138,178,142))*tt_),.03,(.60,.25),False)
            return s
        F.lens205=bent; R.bub=bu
        try: return R.lens(t)
        finally: F.lens205=_l205; R.bub=_b0
    n=at(LUP,u)[1]
    def up(s,lx,ly,k,*a):
        x,y=lx-150*k,ly+232*k; z=.325; s.pt(lambda c:(c.save(),c.translate(x,y),c.scale(92*k,9*k),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.06,.12,.55),c.fill())); return s.st(lupa(n),z,500,655,x,y)
    F.lens205=up; R.bub=bu
    try: return R.lens(t)
    finally: F.lens205=_l205; R.bub=_b0
FN.update(reach=reach,run=run,pam=pam,ask=ask,son=son,lens=lens); frame=F.frame
def shown(f): R.NOW.update(q=f,f=10**6); return frame(f)
if __name__=="__main__" and A14 and A14[0].endswith(".png"):
    w=int(os.environ.get("SW","300")); nc=int(os.environ.get("NC","8")); L=[]
    for x in A14[1].split(","): f=int(x[1:]) if x[0]=="f" else int(round(float(x)*30)); a=cv2.resize(shown(f),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
    L+=[L[0]*0]*(-len(L)%nc); cv2.imwrite(A14[0],np.vstack([np.hstack(L[i:i+nc]) for i in range(0,len(L),nc)]))
if __name__=="__main__" and A14 and A14[0].endswith(".mkv"):
    import resource,time,json
    a,z=(int(x) for x in A14[1].split("-")); t0=time.time(); C_=R.CUTS(); last=None; NOW=R.NOW; ONES=lambda f:Z13.ONES(f) or HIT<=f<S7_
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",A14[0]],stdin=subprocess.PIPE)
    for f in range(a,z):
        c0=max(c for c in C_ if c<=f); q=f if ONES(f) else c0+(f-c0)//2*2; NOW.update(q=q,f=f)
        if last is None or last[0]!=q or 0<=f-NOW["last"]<5: last=(q,cv2.resize(frame(q),(540,960),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.write(last[1])
    p.stdin.close(); p.wait(); json.dump(NOW["log"],open(A14[0][:-3]+"json","w")); print(a,z,"%.0f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
if __name__=="__main__" and A14 and A14[0]=="laikai":
    import json; json.dump(dict(T=dict(T),TS=TS,hit=HIT/30.,second=SEC/30.,lean=T0/30.,fall=(T0+8)/30.,cuts=[[a,round(c/30.,4),round(z/30.,4)] for a,c,z in zip(T,R.CUTS(),R.CUTS()[1:])]),open(A14[1],"w")); print(R.CUTS(),TS,T0,HIT,SEC,S5_,S6_,S7_)
