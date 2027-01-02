"""Going Down v9: keturi nauji planai ant patikra_4/v8. Filmui: frame(n), LEN9.   . /tmp/cv/env.sh; python3 gd9_juostos.py
Kamera stovi, kol kas nors juda: kritimas ir nusileidimas – viename stovinčiame vaizde, tarp vaizdų kirpimas. Figūros sveikos."""
import sys; AR9=sys.argv[1:]; sys.argv=["x"]; sys.path[:0]=["/home/claude/ag/heist/serijos/patikra_4/v8","/home/claude/ag/heist/serijos/s3/v9"]
import gd8_film as F8; from gd8_film import *
KAM_V=F.KAM_V; KAM_F=F.KAM_F
def dulkes(im,x,y,u,k=1.):
    """maži dulkių kamuoliukai prie palangės"""
    e=1-cl(u/.26); return pt(im,lambda c:[(c.arc(x+d*(1+u*2.4),y-16*u+q,r*k*e,0,7),G.fill(c,(.93,.94,.98),3.2*e)) for d,q,r in ((-40,0,10),(-54,5,6),(42,-1,10),(56,4,6),(-30,6,6))]) if e>.12 else im
# ---------- nauji Tomo nusileidimo piešiniai: viena drobė, kojų vidurys visur ties NX,NY
NX,NY,NK=828,1188,.1235
def nus(n):
    k=("nus",n)
    if k not in G7._n: a=nau("nusileidzia_%02d"%n); G7._n[k]=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    return G7._n[k]
def leidziasi(im,n,x,y,rot=0,tone=None): p=nus(n); return st(im,p if tone is None else p*tone,NK*2,NX/2,NY/2,x,y,rot)
NUSX=163                                                     # kojų vidurys ant palangės (palangė 122–208)
# ---------- 1 ir 3. Vale palangė: krinta, trenkiasi, netenka pusiausvyros, nurimsta pritūpęs; „Safe?“ – iškvepia – trakšt
LET,HIT=0.,.35; SAFE,OBV,CR=.42,1.0,1.62; CRK=HIT+CR
def vale_kalba(im,v):
    q,x0,y0,k=vaizdas(im,*KAM_V)
    if SAFE<=v<OBV-.06: q=zodis(q,x0,y0,k,"Safe?",60,330,330,170,92,(160,684))
    if OBV<=v<OBV+1.04: q=zodis(q,x0,y0,k,"Obviously.",500,420,500,175,92,(470,722))
    return q
def palange9(u):
    """u nuo paleidimo; nuo CRK – trakst9"""
    S=SL(2)
    if u<HIT:
        if u<.13: return F8.s3a(N["let"]+u)
        im=grip5(bg1(),405,150,2,0); q=u/HIT; y=560+215*q*q; x=88+54*q**1.3
        if u<.265: im=G.fall_lines(body(im,404,x,y,.52,5-30*q),x,y-92,80)
        else: im=G.fall_lines(leidziasi(im,4,NUSX-4,S+3-58*(1-q)),150,S-190-58*(1-q),70)
        return vaizdas(im,*KAM_V)[0]
    v=u-HIT; act={(0,2),(1,2)} if v<OBV+.05 else {(1,2)}; im=F.PAL(-2.2*math.exp(-v*10)*math.cos(v*30),F.fonasB(act).copy())
    n=7 if v<.05 else 8 if v<.20 else 10 if v<.28 else 11 if v<.36 else 13 if v<.44 else 15 if v<OBV+.22 else 16; im=leidziasi(im,n,NUSX,S+3+(3 if v<.05 else 6 if v<.13 else 0)); im=dulkes(im,NUSX,S+1,v,1.3)
    if v<.10: im=zenk(im,[(112,S-4,-16,-8),(112,S+14,-14,4),(216,S-12,10,-12)],5)
    return vale_kalba(im,v)
TR=.56                                                       # trakšt – iki „lūžta“ (toliau senas nuo N[snap])
def trakst9(w):
    S=SL(2); im=F.fonasB({(1,2)}).copy(); a1=4*eo(w/.06)+1.2*math.exp(-w*12)*math.cos(w*45); s=w-.20; g=w-.38
    ang=a1 if s<0 else mix(4,14,ei(s/.12))+(1.8*math.exp(-(s-.12)*12)*math.cos((s-.12)*40) if s>.12 else 0); im=F.PAL(ang,im); A=math.radians(ang); sl=0 if s<0 else 20*ei(s/.18) if g<0 else 20+5*cl(g/.18); d=44+sl; X=207-d*math.cos(A); Y=S+3+d*math.sin(A)
    if g<0: im=leidziasi(im,16 if w<.067 else 5 if s<0 else 10,X,Y,rot=0 if s<0 else ang*.5)
    else: im=F.griebia(im,X+2,Y-2,g)
    if w<.10: im=zenk(im,[(176,S+28,-6,12),(188,S+30,0,14),(200,S+28,6,12)],4)
    return vale_kalba(im,CR+w)
# ---------- 2. dantisto palangė: krinta, 05, trenkiasi 08, 09, 12, tada pažiūri į Otto
LAND2=.38
def dantistas9(u):
    """u nuo N[drop]"""
    S4=SL(4)
    if u<.15: return F8.s5(N["drop"]+u)
    if u<LAND2:
        im=G.BG("DVt",lambda:K4.det(213,tv0(),{(1,3),(2,3)},k=.345)).copy(); q=u/LAND2; y=940+236*q*q
        if u<.28: p=K2.g(115); h,w=p.shape[:2]; im=st(im,p*TAMSU,.44,w/2,h/2,138+20*q,y,4-16*q)
        else: im=leidziasi(im,5,NUSX-3,S4+3-62*(1-q)/(1-.28/LAND2)*.9,tone=TAMSU)
        return vaizdas(G.fall_lines(im,140,y-60,80),*KAM_O)[0]
    v=u-LAND2; im=G.BG(("F",221),lambda:G.o4(221,96)).copy() if v<.34 else G.BG(("F",222),lambda:G.o4(222,92)).copy()
    if v<.33: im=leidziasi(im,8 if v<.13 else 9 if v<.23 else 12,NUSX,S4+3+(3 if v<.033 else 6 if v<.10 else 0))
    else: im=put(im,302,163,S4+2,.45)
    im=dulkes(im,NUSX,S4+1,v,1.5); im=zenk(im,[(112,S4-4,-15,-8),(112,S4+12,-14,4),(216,S4-10,11,-10)],4.5) if v<.10 else im
    return vaizdas(im,*KAM_O)[0]
DL=LAND2+.48                                                 # toliau senas s7 nuo N[otto]+.44
# ---------- 4. krepšys: slenka lėtai, persveria, virsta, krinta greitėdamas; rankos ir kūnas sugeria, tada pakyla
TIP,FALL,CATCH=.60,.88,1.42; KIRP=1.06; T9=CATCH-FALL
def kris(w): return 590+(1262-590)*(w/T9)**2
def krep9(u):
    """krepšio dugno vidurys, posūkis, mastelis"""
    S=SL(1)+2
    if u<TIP: q=(u/TIP); return 176-64*(.45*q+.55*q*q),S,3*q*q,.076
    if u<FALL: q=(u-TIP)/(FALL-TIP); a=3+37*q**2.1; return 112-9*q*q,S+11*math.sin(math.radians(a))+4*q*q,a,.076
    w=u-FALL; z=w/T9; return 103+17*z,kris(w)+3,40-40*es((z-.25)/.75),mix(.076,.068,z)
def krepsys9(u):
    t=N["push"]+.16+u; x,y,r,k=krep9(u)
    if u<KIRP:
        im=G.lamp(G.BG("J1",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)).copy(),t); lx=mix(152,190,es(u/TIP)) if u<TIP+.10 else mix(190,148,eo((u-TIP-.10)/.12)); im=G.leaf(im,lx) if u>=TIP+.10 else im; w=u-FALL
        if w>.07: im=lines(im,[(x-26,y-50,60),(x,y-60,80),(x+26,y-50,55)])
        im=st(im,b.bagl(),k,630,840 if u<FALL else 840,x,y+(0 if u<FALL else 6),r)
        if u<TIP+.10: im=G.leaf(im,lx)
        if u<TIP+.12: im=cain406_(im,mix(176,190,es(u/TIP)))
        elif u<FALL+.03: e=eo((u-TIP-.12)/.10); im=cainas5(im,"A",mix(214,199,e),SL(1)+2-5*(1-e),mix(5,0,e))
        elif u<FALL+.10: im=cainas5(im,15,192,SL(1)+3,3)
        else: im=cainas5(im,16,190,SL(1)+4,0)
        return vaizdas(G.seat_(im,505),*KAM_B)[0]
    if u<CATCH:
        im=G.lamp(G.BG("J1",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)).copy(),t); im=G.leaf(im,148); im=lines(im,[(x-26,y-60,150),(x,y-70,190),(x+26,y-60,140)]); im=st(im,b.bagl(),k,630,840,x,y+14,r); return vaizdas(G.seat_(im,505 if u<KIRP+.10 else 506),*KAM_F)[0]
    v=u-CATCH; im=G.inwh(G.lamp(G.BG("J0",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)),t),12); d=float(np.interp(v,[0,.033,.10,.20,.27,.40,.52,.64],[2,4,6,7,6.2,-2.,.8,0])); a=d*.32; im=masina5(im,a,d) if v<.7 else im; y_=DY*a*.8+d
    n="kelia" if v<.10 else "veido" if v<.17 else "krutines" if v<.33 else 507 if v<.50 else 118; im=sedi5(im,n,y_)
    if v<.10: X,Y=122,1262+y_; im=zenk(im,[(X+s*q,Y+e_,s*14,f) for s,q,e_,f in ((-1,44,-6,-5),(-1,42,10,5),(1,44,-6,-5),(1,42,10,5))])
    return vaizdas(im,*KAM_F)[0]
def cain406_(im,x): s=(slice((b_(1)-1)*Z,(b_(1)+60)*Z),slice(0,420*Z)); sv=im[s].copy(); im=st(im,K2.g(406),.50,0,368,x,b_(1)-4); im[s]=sv; return im
BL=CATCH+.87                                                 # toliau senas nuo N[perf]
SEG9=[(0.,N["let"]),(palange9,CRK),(trakst9,TR),(N["snap"],N["drop"]),(dantistas9,DL),(N["otto"]+.48,N["push"]+.16),(krepsys9,BL),(N["perf"],N["end"])]
LEN9=sum(d if callable(a) else d-a for a,d in SEG9); PR=[sum(d if callable(a) else d-a for a,d in SEG9[:i]) for i in range(len(SEG9))]
def kadras_t(t):
    for a,d in SEG9:
        L=d if callable(a) else d-a
        if t<L-1e-6: return np.asarray(a(t)).clip(0,255).astype(np.uint8) if callable(a) else F8.frame(int((a+t)*30+.01))
        t-=L
frame=lambda n:kadras_t(n/30+1e-4)
# ---------- burbulai iššoka
import burbulai as BU; _mb=M.bub; _bb=b.bub
def bub9(q,tx,x,y,w,h,size,tip): a=BU.amzius(tx); return _mb(q,tx,x,y,w,h,size,tip) if a>=3 else BU.on(np.asarray(q,np.float32),BU.pop(BU.layer_of(lambda im:_mb(im,tx,x,y,w,h,size,tip),*q.shape[:2]),tip,a))
def bbub9(lines,x,y,w,h,tip,base,size=43): a=BU.amzius(" ".join(lines)); f=_bb(lines,x,y,w,h,tip,base,size); return f if a>=3 else BU.didinta(f,tip,BU.SCALES[a])
M.bub=bub9; b.bub=bbub9; N9=int(round(LEN9*30))
if __name__=="__main__" and AR9: a,z=(int(x) for x in AR9[1].split("-")); BU.rasyk(frame,AR9[0],a,min(z,N9))
