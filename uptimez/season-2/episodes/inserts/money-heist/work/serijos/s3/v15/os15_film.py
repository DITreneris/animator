"""One Sip v15: v14 + visi vartai: tarpiniai piešiniai ten, kur poza šoko (9,87; 6,10; 6,47; 7,10; 15,67), pabaigoje ji vėl pakelia tuščią puodelį.
v14: Pam traukia stalą nauju Tomo piešiniu (lapai pam_stalas_b8, c8): pirštai už priekinio krašto, kūnas virsta į dešinę, virvė nutempia į kairę. Visa kita – v13.
   flock /tmp/render.lock python3 os14_film.py OUT.mkv a-b | LAPAS.png t,t,t plotis stulpeliai"""
import sys; AR14=sys.argv[1:]; sys.argv=["x"]; sys.path[:0]=["/home/claude/ag/heist/serijos/s3/v15","/home/claude/ag/heist/serijos/s3/v13"]
import os13_film as M; from os13_film import *; import json as _js
NJ="/home/claude/ag/heist/serijos/nauji/"; JP=_js.load(open(NJ+"pam_stalas.json")); _ps={}
KB_,KC_=.285,.2756; T14=[0.]
def sp(n):
    if n not in _ps: q=cv2.imread(f"{NJ}p{n[0]}_{n[1:]}.png",-1).astype(np.float32); a=q[...,3:]/255; _ps[n]=(np.dstack([q[...,:3]*a,a]),1.)
    return _ps[n]
def ryte(n): return 1 if n!="C1" else 0
def pam14(K,X,n,dx,dy=0.,cup=None,tilt=0.):
    """kairės plaštakos kraštas – X+dx; kūnas už stalo, rankos ant jo"""
    j=JP[n]; k=(KB_ if n[0]=="B" else KC_)*(1-.05*cl((33-dx)/33) if n!="C1" else 1); f=sp(n); a=(X+dx,325.6+dy)
    if n=="C1": a=(X+dx,325.6+dy)
    P(K,f,*a,j["r"],j["g"],k=k,clip=(213,203,393,326)); stalviete(K,X,None); cup is not None and puodelis(K,X+cup,343,tilt); P(K,f,*a,j["r"],j["g"],k=k,clip=(213,321,393,376)); rem(K)
# t (v8 laikas), piešinys, rankos vieta nuo stalo kampo
EIGA=[(2.36,"C1",54),(2.43,"C2",33),(2.50,"C3",33),(2.57,"B2",33),(2.64,"B3",33),(2.92,"B2",33),(2.97,"C3",33),(3.02,"C6",33),(3.22,"B1",33),(3.36,"B2",33),(3.57,"B3",33),(3.64,"B7",33),(3.92,"B2",33),(3.97,"C3",33),(4.02,"C6",33),(4.32,"C3",33),(4.50,"B1",33),(4.72,"B2",33),(4.95,"B1",33),
      (5.72,"B1",33),(5.83,"B2",33),(5.97,"B3",33),(6.20,"B7",26),(6.24,"B7",14),(6.27,"B7",4),(6.30,"B7",0),(ZIURI,"B8",0),(SLIP,"B2",0),(SLIP+.034,"C3",4),(SLIP+.067,"C6",10)]
def dabar(t): r=EIGA[0]; [r:=e for e in EIGA if t+1e-3>=e[0]]; return r
def kumsciai(K,X,rot,tilt=0,dx=42,cup=16): _,n,d=dabar(T14[0]); pam14(K,X,n,d,0,cup,tilt)
def atsilosia13(K,X,rot=0,t=0.):
    _,n,d=dabar(t)
    if n=="F1": griuva(K,X,-5.); return lambda:None
    pam14(K,X,n,d,spaudzia(t)*.6); return lambda:None
def spaudzia(t): n=int(round((t-LAND)*30)); return 3.2 if n in (0,1) else 0.
M.HO0,M.HO1=2.11,2.36                                   # iškirptas .25 s pradedamas anksčiau: matosi, kaip ji perkelia ranką
def griuva(K,X,R):
    a=(X+28,337); _P(K,M.pam3L(),*a,31,200,rot=R,clip=(213,203,393,326)); stalviete(K,X,None); _P(K,M.pam8(),*a,31,200,rot=R,clip=(213,203,393,376)); rem(K)
_P=M.P
def P14(K,sp_,x,y,px=0,py=0,k=KP,**kw):
    if px==31 and py==200 and kw.get("rot")==-25 and 0<=T14[0]-SLIP<.17: kw["rot"]=float(np.interp(T14[0]-SLIP,[.10,.133,.165],[-13,-20,-25]))       # krinta per tris kadrus, ne vienu šuoliu
    return _P(K,sp_,x,y,px,py,k=k,**kw)
M.P=P14
# ---------- „One sip.“: atskira burnos forma kiekvienam garsui (W, A, N, S, I, P), 30 kartų per sekundę
LUPOS=[(2.3,1.5,0),(2.0,2.2,0),(2.7,2.4,0),(4.5,3.3,0),(5.4,4.6,0),(5.7,4.2,0),(5.3,3.1,0),(4.9,2.0,0),(4.6,1.4,0),(6.0,1.7,1),(6.8,2.2,1),(6.3,1.8,1),(6.8,2.2,1),(5.9,2.3,0),(5.5,3.2,0),(5.3,2.6,0),(4.8,1.6,0)]; TR=[0.]
_bu=M.burna
def burna14(K,sp_,a,rot,px,t,W,k=KP,col=(.995,.855,.645)):
    if W is not M.V1: return _bu(K,sp_,a,rot,px,t,W,k,col)
    n=int(math.floor((TR[0]-.08)*30+.5))
    if not 0<=n<len(LUPOS): return K
    rx,ry,d=LUPOS[n]; u,w=sukis((px[0]-sp_[0])*k,(px[1]-sp_[1])*k,rot); z=k/.552
    def f(c):
        c.translate(a[0]+u,a[1]+w); c.rotate(-math.radians(rot)); c.scale(z,z); c.rectangle(-11.5,-2.8,23,5.6); c.set_source_rgb(*col); c.fill()
        c.save(); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.10,.05,.06); c.fill()
        if d: c.rectangle(-rx*.72,-ry*.42,rx*1.44,ry*.84); c.set_source_rgb(.97,.95,.90); c.fill()
        elif ry>2.8: c.translate(0,ry*.45); c.scale(rx*.55,ry*.36); c.arc(0,0,1,0,7); c.set_source_rgb(.72,.30,.30); c.fill()
    return K.paint(f)
M.burna=burna14
def s1f14(u): TR[0]=u; return M.s1f(u)
# ---------- v15: pataisos šaltiniuose
def lop(v,*L):
    q=[z for z in M.SRC if "def %s("%v in z][-1]
    for a,b in L: assert a in q,a; q=q.replace(a,b)
    exec(q,vars(M))
lop("pradzia13",("if .40<=t<.53: spinduliai","if .43<=t<.56: spinduliai"))
lop("s1w",("X=mix(240,213,ei((t-.45)/.13))","X=mix(240,213,ei((t-.41)/.17))"))
lop("s3w",("elif s<.10: rr=","elif s<9.: rr="),("(W(8),397) if n<14 else (W(10),","(W(8),397) if n<16 else (W(11),405) if n==16 or 7.20<=t<7.23 or 7.84<=t<7.87 else (W(10),"))
_s1,_s3,_j=M.s1w,M.s3w,M.jungtis13
def s1w(t): T14[0]=t; return _s1(t)
def s3w(t): T14[0]=t; return _s3(t)
def jungtis14(u): T14[0]=4.95+u; return _j(u)
M.kumsciai,M.atsilosia13,M.s1w,M.s3w=kumsciai,atsilosia13,s1w,s3w
# puodelis nusileidžia ant naujos galvos (ji aukščiau ir kairiau)
DG=float(__import__("os").environ.get("DG","-23")); M.GX,M.GY=GX+1,GY+DG
M.P13[:]=[(a,b,c_,d) if a<=KNOCK else (a,b,c_-(0 if a<6.5 else -DG*min(1,(a-6.4)/.3)),d) for a,b,c_,d in M.P13[:-1]]+[(LAND,M.GX,M.GY,6)]
_pu=M.puodelis
def puodelis(K,*a,**k):
    y=max(0,int(round((203.6-K.y0)*K.S))); o=K.im[:y].copy(); _pu(K,*a,**k); K.im[:y]=o; return K          # už lango rėmo
M.puodelis=puodelis
L_=M.F10.SEG10
for i,(q,d) in enumerate(L_):
    if q is M.jungtis13: L_[i]=(jungtis14,d)
    if q is M.s1f: L_[i]=(s1f14,d)
# ---------- 7,80: po trūktelėjimo ji jau stovi, nebelenda iš po stalo (Tomas, 01-02 15:51)
def stovi(u): return M.F8.frame(M.F8.kadras(int((8.30+max(u,.134))*30+.01)))
for i,(q,d) in enumerate(L_):
    if q==8.30 and not callable(q): L_[i]=(type("S",(),{"__call__":lambda self,u:type("O",(),{"out":lambda s_:stovi(u)})()})(),d-q)
# ---------- 9,87: pirma ji (stovi, žiūri į virvę), tada jis, tada ji suima virvę
@M.F10.once
def pamv1(): a=cv2.imread(NJ+"pamv_1.png",-1).astype(np.float32); al=a[...,3:]/255; return np.dstack([a[...,:3]*al,al]).astype(np.float32),2.
def ima15(u):
    n=int(u*30+.01)
    if n>=3: return M.F10.ima10(u)
    K=A(); bag(K); P(K,pamv1(),240,328.,165,560,k=M.F10.KV,clip=(213,203,393,326)); stalviete(K,216,M.CUP1,cy=331,pilnas=False); rem(K); rysys(K,216); kabo(K,V(4) if n==1 else V(11),(131,438),0,216)
    if n==0: y=int((380-K.y0)*K.S); K.im[y:]=np.asarray(F10.kadras_t(PR15[IM]-1/30.+1e-4)).astype(np.float32)[y:]
    return K
# ---------- pabaiga: apverčia per tarpinę pozą; po lašo vėl pakelia tuščią puodelį prie lūpų („One sip.“ iš naujo)
import os7_film as F7
def s9_15(t):
    V_=F7.VERST; n=1 if V_<=t<V_+.065 else 8 if 18.0-1e-3<=t<18.065 else 1 if t>=18.065 else 16
    if t<V_-1e-6: return F7.s9(t)
    K=F7.F.fonas_d(); a=(310,324-12); P(K,M.pam(n),*a,138,232); (F7.F.mirks3(K,t-.55,a) if n==16 else None); K.stick(F7.F.stalas_d(),K5,1.5,0,216,RY[0]+(790-322)*K5); zirkles(K,216+SCIS+22); x,y0=310+(84.5-138)*KP,324-12+(226-232)*KP; yd=336.; f=t-F7.F.KRIST; tf=math.sqrt((yd-y0-6)/430.); LOG.update(h=None,X=216.,ybaig=None)
    if F7.AUGA<=t<F7.F.KRIST: g=es((t-F7.AUGA)/.26); K.paint(lambda c:F7.F.lasas(c,x,y0+1+5.2*g,.8+3.0*g,1.0))
    elif 0<=f<tf: K.paint(lambda c:F7.F.lasas(c,x,y0+6.2+430*f*f,3.8,1.25))
    elif f>=tf: K.paint(lambda c:F7.F.tiskalas(c,x,yd,f-tf))
    return K
M.F8.PL8[-1]=(M.F8.PL8[-1][0],lambda t:s9_15(t+M.F8.DT))
for i,(q,d) in enumerate(L_):
    if getattr(q,"__name__","")=="ima10": L_[i]=(ima15,d); IM=i
PR15=[sum(d if callable(f) else d-f for f,d in L_[:i]) for i in range(len(L_)+1)]
if __name__=="__main__" and AR14:
    if AR14[0].endswith(".png"):
        w=int(AR14[2]); c=int(AR14[3]); L=[]; kr=len(AR14)>4
        for x in AR14[1].split(","):
            im=F10.kadras_t(float(x)+1e-4); im=im[110:760,440:1080] if kr else im; h=w*im.shape[0]//im.shape[1]; i=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA).copy(); cv2.putText(i,x,(4,h-6),0,.55,(0,255,255),2); L.append(i)
        L+=[L[0]*0]*(-len(L)%c); cv2.imwrite(AR14[0],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]))
    elif len(AR14)>2 and AR14[2]=="1080":
        a,z=(int(x) for x in AR14[1].split("-")); z=min(z,N13); BU=F9.BU
        for n in range(max(0,a-4),a): BU.B.n=n; M.frame(n)
        p=BU.subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-qp","6","-preset","veryfast","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv444p",AR14[0]],stdin=BU.subprocess.PIPE)
        for n in range(a,z): BU.B.n=n; p.stdin.write(M.frame(n).tobytes())
        p.stdin.close(); p.wait()
    else: a,z=(int(x) for x in AR14[1].split("-")); F9.BU.rasyk(M.frame,AR14[0],a,min(z,N13))
