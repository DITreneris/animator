import cairo,shutil
import da_canon_arms as _c
if not hasattr(_c,"_l0"): _c._l0=_c.lay
_c.lay=_c._l0
exec(open("/tmp/b15/cx.py").read())
import time
CA.PHI[0]=50; CA.BEND[0]=38; CA.DESK[0]=(60,60,10,44,-53,20); AC.client_rest(); XG.HELD["don"]=14; XG.HID.add(("7.3",("pam",-1)))
D.LOW81[0]=True; _s=open('da_split.py').read(); _i=_s.index('def s81_cam'); exec(_s[_i:_s.index('\n\nPAM81',_i)],D.__dict__); _i=_s.index('def s81_hold'); exec(_s[_i:_s.index('\n\n_S81 = ',_i)],D.__dict__); D._S81.clear(); FR.REF.update(T15.REF)
BAD={}
def sh(lab,off=0):
    def f(j):
        L_=seg[lab]; j2=j+off; sid,i,dr,fn=L_[min(j2,len(L_)-1)]; i=j2 if j2>=len(L_) else i; dl.ELBOW_OUT[0]=sid[:2] in("2.","3."); cu_.LABEL[0]="PAM" if sid in D.LABELLED else None
        try:
            with ds.no_badges(),dl.don_legs(),dl.sofia_lib_hands(),dl.face_guard(),C15.shot(D.GATE_AS.get(sid,sid)),AC.on(lab,i/30.0):
                g.reset(); C15.cut(sid,i); GH.frame(sid); FR.AGAIN[0]=None; del C15.FUNC[:]; AG.reset(); XG.reset()
                if lab=="7.3" and j2<64: S7._S73.clear()
                su=FR.draw(lab,j2,lambda: D._draw_new(fn,i/30.0))
                if not(lab=="7.2" and 33<=j2<50) and not(lab=="7.3" and 64<=j2<98) and lab[:3]!="8.1":
                    for x in XG.check(lab)+AG.check()+GH.check(): BAD.setdefault((lab,x[:70]),[]).append(j2)
        finally: del C15.FUNC[:]; cu_.LABEL[0]=None
        return su
    return f
def t01(j): T15.at(T15.C01,j); return guard("0.1",lambda: T15.s01(D,j/30.0))
LG=[]
def t74(j):
    T15.at(T15.C74,j); del T15.LOG74[:]; su=guard("7.4",lambda: T15.s74(D,j/30.0)[0]); LG.append(list(T15.LOG74)); return su
def ins(j):
    with ds.no_badges(): g.reset(); return AC.star_insert(j)
import da_15b_parts as BP; importlib.reload(BP)
import da_canon_arms as CA2
def png(p):
    s=_HR.create_from_png(p); s.set_device_scale(2,2); o=cairo.ImageSurface(cairo.FORMAT_RGB24,540,960); c=cairo.Context(o); c.set_source_surface(s,0,0); c.paint(); return o
def png0(p):
    s=cairo.ImageSurface.create_from_png(p); o=cairo.ImageSurface(cairo.FORMAT_RGB24,540,960); c=cairo.Context(o); c.set_source_surface(s,0,0); c.paint(); return o
F0_=[None]
def thr(j):
    F0_[0]=F0_[0] or png("/tmp/b15/h_01/0000.png"); return AC.through(D,j,F0_[0])
def view(j):
    if j<14: return AC.star_wipe(j)
    z=AC.ZOOM[min((j-14)//2,4)]; S=AC.STAR0; bx,by=S["at"][0]+S["look"][0]*S["s"],S["at"][1]+S["look"][1]*S["s"]; u=min(1.0,(z-1)/3.2)**.5
    X,Y=270+(bx-270)*u,480+(by-480)*u; l=min(max(X/540-.5/z,0),1-1/z); t_=min(max(Y/960-.5/z,0),1-1/z); keep=FR.REF["7.2"]; FR.REF["7.2"]=[(0,z,l,t_)]
    try: return sh("7.2",33)(0)
    finally: FR.REF["7.2"]=keep
def mp(nm,lab):
    f=sh(lab); S=BP.SRC[nm]
    def q(j):
        su=f(S[j//2]); return AC.discs(su,j//2) if nm=="68" else su
    return q

import da_hd15; importlib.reload(da_hd15); _HR=cairo.ImageSurface
def _hdpng(p):
    x=_HR.create_from_png(p); assert x.get_width()==1080,(p,x.get_width()); x.set_device_scale(2,2); return x
_ed="/tmp/da_15b_end_canon_desk_gem_low_seat"
def _ep(name,t): return _hdpng(os.path.join(_ed,"hd_%s_%02d.png"%(name,min(53,int(round(t*30))))))
D._end_png=_ep; D.s81_hold=lambda u: _hdpng(os.path.join(_ed,"hd_"+D.s81_name(u)))
_q=open("da_split.py").read(); _i=_q.index("def s81_name"); exec(_q[_i:_q.index("\ndef s81_hold",_i)],D.__dict__)
for _m in (XG,AG,GH): _m.__dict__.setdefault("_chk",_m.check); _m.check=lambda *a,**k: []
WORK=[("01",189,t01),("54",134,sh("5.4",8)),("61",42,sh("6.1")),("62",57,sh("6.2")),("63",18,sh("6.3")),("64",67,sh("6.4")),("64i",18,ins),("64m",14,sh("6.4m")),("65",22,sh("6.5",8)),("67",30,mp("67","6.7")),("68",40,mp("68","6.8")),("68b",20,sh("6.8",68)),
      ("72",51,lambda j,f=sh("7.2",33): f(20 if j==18 else j)),("73",141,sh("7.3",2)),("74",177,t74),("81",28,sh("8.1",26)),("81h",81,sh("8.1h",9)),("mask",45,thr),("star",24,view)]
if ONLY: WORK=[w for w in WORK if w[0] in ONLY]
with da_hd15.on():
    POSE={}
    for nm,n,fn in WORK:
        t_=time.time(); d="/tmp/b15/h_"+nm; shutil.rmtree(d,ignore_errors=True); os.makedirs(d); last=None
        try:
            for j in range(n):
                if j%2==0:
                    del CA2.LAID[:]; del T15.ARM74[:]; last=fn(j); L_={s_:p_ for w_,p_,s_ in CA2.LAID if w_=="don"}; POSE.setdefault(nm,[]).append((j/30.0,(tuple(sorted(L_.items())),T15.ARM74[-1][0] if T15.ARM74 and T15.ARM74[-1] else None,tuple(round(v_["a"][1]/60) for v_ in CA2.ACT.values() if "a" in v_))))
                last.write_to_png(d+"/%04d.png"%j)
            print("seq",nm,n,round(time.time()-t_))
        except Exception: traceback.print_exc(file=sys.stdout)
        T15.CROP[0]=None

for _m in (XG,AG,GH): _m.check=_m._chk
WORK=[]
