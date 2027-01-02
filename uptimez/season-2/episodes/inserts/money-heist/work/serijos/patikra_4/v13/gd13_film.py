"""Going Down v13: po keturių auditų – virvė, kritimo tęsinys, smūgis, lango ir krepšio kontaktas, purtymas, pauzė, rankos prie burnos, sunkus krepšys. Visa kita – v12.
   flock /tmp/render.lock python3 gd13_film.py OUT.mkv a-b | laikai     Piešiniai sveiki; kodu tik visos figūros vieta ir pasukimas."""
import sys; AR13=sys.argv[1:]; sys.argv=["x"]; sys.path[:0]=["/home/claude/ag/heist/serijos/patikra_4/v12","/home/claude/ag/heist/serijos/bendri"]
import gd12_film as F12; from gd12_film import *; from krasto import tamsus_krastas
F8,G9,F10_=sys.modules["gd8_film"],sys.modules["gd9_film"],sys.modules["gd10_film"]
# ---------- krepšys: tamsus kontūras visur
_kb=tamsus_krastas(b.bagl()); b.bagl=lambda:_kb
for m_ in list(sys.modules.values()):
    if callable(getattr(m_,"krepsys",None)): m_.krepsys=lambda:(_kb,1.)
# ---------- 1. nukirpta virvė iškart persisveria ir nukaba; jį laiko tik kulnai ant palangės, nuslysta, Cainas pagauna
KUL,SLY,KR13=.13,.40,.17                                      # kulnai užkliūva; nuslysta; krinta iki delno
H1=(74.,470.)
def nukaba(f,q,t=0.,lag=0.):
    """virvė virš kumščio: q 0 – dar stovi lanku, 1 – persisvėrusi per kumštį ir laisvai kabo žemyn; ilgis U visada tas pats"""
    q=cl(q); h=mix(27,3.2,q**1.6); w=mix(25,8.5,es(q)); P=bez(f,((f[0]-.5,f[1]-h*1.33),(f[0]+w,f[1]-h*1.33),(f[0]+w,f[1]+2)),n=22); L=R.U-ilg_(P); a=7*(1-q)+lag; x,y=P[-1]
    return P+bez((x,y),((x+.5,y+L*.33),(x+a*.3,y+L*.5),(x+a*.55,y+L*.66)),((x+a*.75,y+L*.8),(x+a,y+L*.9),(x+a,y+L*.995)),n=24)[1:]
from virve10 import bez; ilg_=R.ilg
def kumstis(u):
    if u<KUL: q=u/KUL; return mix(R.H0[0],H1[0],eo(q)),mix(R.H0[1],H1[1],q**1.6),3*q
    if u<SLY: z=u-KUL; return H1[0]-2.5*es(z/.27),H1[1]+2*math.exp(-z*16)*math.sin(z*45)+2.5*es((z-.12)/.15),3+4*es(z/.27)
    w=u-SLY; return mix(H1[0]-2.5,107,es(w/KR13)),H1[1]+2.5+60*w+780*w*w,7-10*cl(w/.14)
def rope13(u):
    im=pam_toliau() if u<.20 else G.BG("A1d",lambda:grip5(bg1(),405,150)); K=kadro(im,KAM_A); x,y,r=kumstis(u); w=u-SLY; n=17 if w<.045 else 18; h=(x,y); f=R.FT(n,h); q=u/.24
    P=nukaba(f,q,u,lag=(5*math.sin(u*17)*math.exp(-max(0,u-.2)*6) if u>.1 else 0)); R.piesk(K,n,h,P,rot=r,lag=-5*math.cos(u*9)-10*cl(w/.12))
    if KUL<=u<KUL+.11: S3.bruksniai(K,[(126+a,584+e,126+a+c,584+e+d) for a,e,c,d in ((-20,3,-8,2),(-16,-7,-7,-5))],2.)
    if 0<=w<.13: S3.bruksniai(K,[(126,577,118,570),(132,574,127,565)],2.)
    return K.out()
def viena13(z):
    """paleista virvė krinta viena: nuo to, kaip ji kabojo, iki tiesios"""
    x,y,r=kumstis(SLY+KR13); h=(x,y); A_=np.float64(nukaba(R.FT(18,h),1.)[::-1]+R.uodega(18,h,r,-15)); s=np.r_[0,np.cumsum(np.hypot(*np.diff(A_,axis=0).T))]; v=np.linspace(0,s[-1],120); A_=np.stack([np.interp(v,s,A_[:,0]),np.interp(v,s,A_[:,1])],1)
    q=es(z/.20); v=np.linspace(0,1,120); B_=np.stack([96-12*cl(z/.3)+10*np.sin(v*9+z*7)*(.5+.5*v),A_[:,1].min()+20+v*VL*.95],1); C=A_*(1-q)+B_*q; L=np.hypot(*np.diff(C,axis=0).T).sum(); m=C[60]; C=m+(C-m)*VL/L; C[:,1]+=330*z+3200*z*z; return [tuple(c) for c in C]
def uz13(im,u):
    P=viena13(u) if u<.7 else None
    return pt(im,lambda c:(c.rectangle(0,552,1080,1400),c.clip(),R.kutas(c,*P[0],0,-8),R.kutas(c,*P[-1],0,8),R.virve(c,P))) if P else im
F8.UZ=uz13
# ---------- 5. „Vote Cain!“: trys purtymai auga – mažas, stiprus, absurdiškai stiprus; piešinys su kojomis vėluoja 3–4 kadrus
KR_=[(0,0),(.10,3.2),(.22,-1.6),(.32,.5),(.40,-7),(.47,-7.5),(.56,12),(.63,9),(.74,-1),(.86,-13.5),(.97,-15),(1.07,25),(1.14,20),(1.22,22),(1.36,-5),(1.45,2),(1.60,13)]
def kamp(a): return float(np.interp(a,[q[0] for q in KR_],[q[1] for q in KR_]))
def sk13(t):
    a=t-N["krato"]; r=kamp(a); z=kamp(a-.11); v=kamp(a-.10)-kamp(a-.13); n=403 if z>1.5 or a<.12 else 402; return 0,n,r,(0 if n==402 else -2)
F.sk=sk13
# ---------- 6. „Obviously.“: trakšt – 5 kadrai nieko – pažiūri žemyn – lūžta
PZ=.17
@G.b.once
def zemyn5():
    """5 piešinys, akys žemyn (vyzdžiai nuleisti)"""
    k=.5; p=D_n(5).copy(); h,w=p.shape[:2]; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.scale(k,k); c.translate(680,318)
    for (x,y,a,e),(px,py) in (((151,77,20.5,17.),(150,91.5)),((232.5,85,16.5,17.),(228,99.5))):
        c.save(); c.translate(x,y); c.scale(a,e); c.arc(0,0,1,0,7); c.restore(); c.save(); c.clip(); c.paint_with_alpha(0); c.rectangle(x-40,y-40,80,80); c.set_source_rgb(.98,.97,.96); c.fill(); c.arc(px,py,11.5,0,7); c.set_source_rgb(.30,.28,.26); c.fill_preserve(); c.set_source_rgb(.08,.06,.06); c.set_line_width(2.6); c.stroke(); c.arc(px,py,5.,0,7); c.fill(); c.restore()
    s.flush(); b_=np.ndarray((h,w,4),np.uint8,s.get_data()).astype(np.float32); al=b_[...,3:]/255; return np.dstack([p[...,:3]*(1-al)+b_[...,:3]*p[...,3:],p[...,3:]]).astype(np.float32)
D_n=nus
def trakst13(w):
    if w<.20+PZ:
        S=SL(2); im=F.fonasB({(1,2)}).copy(); ang=4*eo(w/.06)+1.2*math.exp(-w*12)*math.cos(w*45); im=F.PAL(ang,im); A=math.radians(ang); X,Y=207-44*math.cos(A),S+3+44*math.sin(A)
        im=leidziasi(im,16,X,Y) if w<.17 else st(im,zemyn5(),NK*2,NX/2,NY/2,X,Y,0)
        if w<.10: im=zenk(im,[(176,S+28,-6,12),(188,S+30,0,14),(200,S+28,6,12)],4)
        return G9.vale_kalba(im,G9.CR+w)
    return trakst9(w-PZ)
# ---------- 2. kritimas pro tyrėjo langą: kerpama, kai jis praeina lango apačią; kitas vaizdas – tas pats piešinys, tas pats aukštis, tas pats greitis
F11.EIS=EIS13=.72; WK=.175; MT13=KRT+WK; KX=lambda w:112+60*w; KY=lambda w:955+150*w+2300*w*w
_m=inspect.getsource(F11.mustard1); _q='w=u-KRT; y=955+150*w+2300*w*w; im=fig(503,112-26*w,y,.46,6+30*w) if y<1330 else im; im=G.fall_lines(im,108,y-62,80*cl(w/.2)) if y<1330 else im'; assert _q in _m
exec(_m.replace(_q,"w=u-KRT; y=KY(w); im=fig(503,KX(w),y,.46,6+10*w); im=G.fall_lines(im,KX(w)-4,y-62,80*cl(w/.2))").replace("def mustard1(","def mustard13("),vars(F11).__class__(vars(F11),**{})if 0 else vars(F11)); F11.KX,F11.KY=KX,KY; mustard13=F11.mustard13
NL=.115
def krinta13(u):
    if u>=NL: return dantistas9(LAND2+u-NL)
    w=WK+u; y=KY(w); im=spindulys(kambarys11(True).copy()); k2=F.K2; p=k2.g(503); h,wd=p.shape[:2]
    if u<.07: im=st(im,p,.46,wd/2,h/2,KX(w),y,6+10*w)
    else: im=leidziasi(im,5,NUSX-10+7*(u-.07)/.045,SL(4)+3-46*(1-(u-.07)/.045)*.9)
    return vaizdas(G.fall_lines(im,KX(w)-4,y-62,80),*KAM_O)[0]
# ---------- 7. rankos prie burnos laikomos ant palangės, tik tada šoka;   3. skrydis ir smūgis: dubuo visą laiką ties ta pačia X
RB,SP=.22,.15; SU13=RB+SP+.07; PX3=121.
DUB={306:(136,196,.46),508:(165,196,.52),502:(92,183,.52)}   # dubens vidurys piešinyje ir mastelis
def dub(im,n,x,y,r=0): px,py,k=DUB[n]; return st(im,K2.g(n),k,px,py,x,y,r)
def suolis13(u):
    S4=SL(4); v=u-RB-SP; o=(225 if int((JP-.34+u-N["open"])/.16)%4<3 else 226) if v<-.06 else 224; im=G.BG(("F",o),lambda:K4.o4(o,{224:70,225:70,226:82}[o])).copy()
    if u<RB: p=K2.g(306); im=st(im,p,.46,88,298,NUSX-4,S4+4+3*math.exp(-u*20)*math.cos(u*40),0)
    elif v<-.05: im=leidziasi(im,13,NUSX-4,S4+3+5*es((u-RB)/.08),3)
    elif v<0: im=leidziasi(im,2,NUSX-8,S4+1,8)
    else: im=leidziasi(im,1,NUSX-16-120*v,S4-16-330*v,10)
    if 0<=v: im=dulkes(im,NUSX,S4+1,v,.8)
    t=JP-.34+u; q,x0,y0,k=vaizdas(im,*KAM_O); return zodis(q,x0,y0,k,"Open wide!",470,300,540,180,96,P4b.lamp226(12.56+t-N["otto"])) if t<N["otto"]+1.78 else q
SKR=N["hit"]-N["jump"]-.07; SY3=1372.                         # dubens aukštis ant kapoto
def skrenda(u):
    """susirietęs: dubuo lanku iki kapoto, paskutinės trečdalio X jau ta pati kaip sėdint"""
    q=u/SKR; x0,y0=136.,1168.; A_=86.; y=y0+(SY3-8-y0)*q-4*A_*q*(1-q); x=mix(x0,PX3,eo(q*1.5)); im=G.BG(("F",227),lambda:G.o4(227,84)).copy(); im=dub(im,306,x,y,8-8*cl(q*1.2)); im=G.fall_lines(im,x-4,y-96,70*cl((q-.55)/.3)) if q>.55 else im; return vaizdas(im,*KAM_O)[0]
def smugis13(u):
    """smūgis: visa mašina statmenai žemyn ant spyruoklių, atšoka, nurimsta; jo dubuo nejuda į šoną"""
    d=float(np.interp(u,[0,.033,.067,.11,.18,.25,.32,.40,.48,.56,.64],[11,21,22,17,2,-7,-3,5,3,-1,0])); a=d*.085; im=masina5(G.BG("G0",lambda:G.hitbase()),a,d); y=DY*a*.8+d
    if u<.20: im=dub(dubuo(im,y),508,PX3,SY3+2+y)
    elif u<.46: v=(u-.20)/.26; im=S.sedi(st,dubuo(im.copy(),y),sp(502),502,y-22*4*v*(1-v),CX0+PX3-DX502)
    else: im=S.sedi(st,dubuo(im.copy(),y),sp(505),505,y,CX0)
    im=P4b.puffs(im,u); im=b.burst(im,PX3-4,1376,120+220*u,185+260*u,11) if u<.12 else im; return vaizdas(im,*KAM_O)[0]
S=sys.modules["sedi"]; DX502=S.SX+CX0-330+(92-70)*.52; dubuo=F8.dubuo; sp=F8.sp
# ---------- 4. langas: Cainas jį stumia į lauką, laisvas kraštas atsiremia į krepšį, abu juda kartu, krepšys persisveria per palangės kraštą
LX0,LX1=202.,146.; BR=36.5; BX0=LX0-BR; TIPX=122.
def namas13(act,**k): im=G.full4(act,cain=None,top="shut",suz=True,bagp=False); return im
_f4=G.full4
def full13(*a,**k):
    if k.get("top","open")=="open" and k.get("bagp",True) and UZD[0]: k.update(top="shut",bagp=False); return G.leaf(G.bagon(_f4(*a,**k),BX0),LX0)
    return _f4(*a,**k)
UZD=[False]; G.full4=full13
def sviesa13(u):
    UZD[0]=True; ISJ[0]=True
    try: return F.s9(N["light"]+u)
    finally: UZD[0]=False
STU=.72                                                       # kiek stumia
def lx13(u): q=cl(u/STU); return mix(LX0,LX1,.30*es(q*3)*.35+(.895)*q*q*(1.6-.6*q)) if u>0 else LX0
TP=next(u for u in np.linspace(0,1,1001) if lx13(u)-BR<TIPX-3)      # svorio centras jau už krašto
FL,CT=TP+.30,TP+.84; KI=FL+.18; TT=CT-FL
def krep13(u):
    Sy=SL(1)+2
    if u<TP: return lx13(u)-BR,Sy,0,.076
    if u<FL: q=(u-TP)/(FL-TP); a=44*q**2.0; return TIPX-3-12*q,Sy+13*math.sin(math.radians(a))+5*q*q,a,.076
    w=u-FL; z=w/TT; return 107+13*z,600+(1257-600)*(.22*z+.78*z*z),44-44*es((z-.25)/.75),mix(.076,.068,z)
J1_=lambda t:G.lamp(G.BG("J1",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)).copy(),t)
def langas(u,t,cam):
    im=J1_(t); x,y,r,k=krep13(u); lx=lx13(u) if u<TP+.06 else mix(lx13(TP+.06),146,eo((u-TP-.06)/.12)); w=u-FL; cl_=TP+.10
    im=G.leaf(im,lx)
    if w>.07: im=lines(im,[(x-26,y-50,60),(x,y-60,80),(x+26,y-50,55)])
    im=st(im,b.bagl(),k,630,840,x,y+(0 if u<FL else 6),r)
    if u<cl_: im=F8.cain406_(im,mix(199,181,cl((LX0-lx)/(LX0-LX1)))) if hasattr(F8,"cain406_") else G9.cain406_(im,mix(199,181,cl((LX0-lx)/(LX0-LX1))))
    elif u<FL+.03: e=eo((u-cl_)/.10); im=cainas5(im,"A",mix(214,199,e),SL(1)+2-5*(1-e),mix(5,0,e))
    elif u<FL+.10: im=cainas5(im,15,192,SL(1)+3,3)
    else: im=cainas5(im,16,190,SL(1)+4,0)
    return vaizdas(G.seat_(im,505),*cam)[0]
def atvaziuoja(u):
    """kamera privažiuoja prie Caino lango (v12 – tas pats kelias); langas beveik uždarytas, jis atsiremia"""
    t=N["push"]+u; ISJ[0]=True; return langas(0.,t,kam([(0,*F.KAM_L),(N["push"]-.16,*F.KAM_L),(N["push"]+.16,*KAM_B)],t))
# ---------- 8. krepšys sunkus: jis susmunka, mašina nusėda dar kartą, tik tada apkabina
D8_=[(0,4),(.04,11),(.10,17),(.17,15),(.25,7),(.33,9),(.42,16),(.50,15),(.62,1),(.72,-3),(.82,1),(.95,0)]; E8_=[(0,0),(.05,5),(.12,8),(.25,6),(.42,10),(.52,9),(.64,0)]
I=lambda L,v:float(np.interp(v,[q[0] for q in L],[q[1] for q in L]))
def krepsys13(u):
    t=N["push"]+.16+u; x,y,r,k=krep13(u); ISJ[0]=True
    if u<KI: return langas(u,t,KAM_B)
    if u<CT: im=G.leaf(J1_(t),146); im=lines(im,[(x-26,y-60,150),(x,y-70,190),(x+26,y-60,140)]); im=st(im,b.bagl(),k,630,840,x,y+14,r); return vaizdas(G.seat_(im,505 if u<KI+.10 else 506),*KAM_F)[0]
    v=u-CT; im=G.inwh(G.lamp(G.BG("J0",lambda:G.leaf(G.full_shut({(0,1),(2,1),(0,4)},True),146)),t),12); d=I(D8_,v); a=d*.16; im=masina5(im,a,d) if v<1. else im; y_=DY*a*.8+d+I(E8_,v)
    n="kelia" if v<.11 else "veido" if v<.25 else "krutines" if v<.52 else 507 if v<.72 else 118; im=sedi5(im,n,y_)
    if v<.10: X,Y=122,1262+y_; im=zenk(im,[(X+s*q,Y+e_,s*14,f) for s,q,e_,f in ((-1,44,-6,-5),(-1,42,10,5),(1,44,-6,-5),(1,42,10,5))])
    return vaizdas(im,*KAM_F)[0]
BL13=CT+1.02
# ---------- paskutinis vaizdas: Caino langas lieka atidarytas
def ruby_(u): return F10_.nuo(N["perf"],True)(u)
_q12=inspect.getsource(F12.Q12); _q='top="shut",suz=True,m=0,bagp=False)).copy()'; assert _q in _q12; exec(_q12.replace('G.BG("Q11",lambda:G.full4(','G.BG("Q13",lambda:G.leaf(G.full4(').replace(_q,'top="shut",suz=True,m=0,bagp=False),146)).copy()').replace("def Q12(","def Q13("),vars(F12)); G.Q=F12.Q13
# ---------- visas filmas
TR13=TR+PZ; f11=lambda i:SEG11[i]
SEG13=[f11(0),(tams(nauj(rope13,False),True),SLY+KR13),f11(2),f11(3),(tams(nauj(trakst13,True),True),TR13),f11(5),(tams(mustard13,False),MT13),(tams(krinta13,False),NL+.48),f11(8),(tams(nauj(suolis13,True),False),SU13),
 (tams(nauj(skrenda,True),False),SKR),(tams(nauj(smugis13,True),False),N["light"]-N["hit"]),(tams(sviesa13,False),N["push"]-N["light"]),(tams(atvaziuoja,False),.16),(tams(krepsys13,False),BL13),f11(12)]
PR13=[sum(d for _,d in SEG13[:i]) for i in range(len(SEG13)+1)]; LEN13=PR13[-1]; N13=int(LEN13*30+.5)
def kadras_t(t): i=max(j for j in range(len(SEG13)) if t>=PR13[j]-1e-6); return np.asarray(SEG13[i][0](t-PR13[i])).clip(0,255).astype(np.uint8)
frame=lambda n:kadras_t(n/30+1e-4)
P_=PR13; LAIKAI=dict(rope=P_[1],kulnai=P_[1]+KUL,slysta=P_[1]+SLY,grab=P_[2],krato=P_[2]+N["krato"]-N["grab"],let=P_[3],safe=P_[3]+G9.HIT+G9.SAFE,obv=P_[3]+G9.HIT+G9.OBV,crack=P_[4],luzta=P_[4]+.20+PZ,snap=P_[5],crash=P_[6],on=P_[6]+ON,fall=P_[6]+KRT,land=P_[7]+NL,burna=P_[9],jump=P_[9]+RB+SP,hit=P_[11],light=P_[12],push=P_[13],slide=P_[14],tip=P_[14]+TP,bag=P_[14]+FL,catch=P_[14]+CT,perf=P_[15],ruby=P_[15]+N["ruby"]-N["perf"],end=LEN13)
if __name__=="__main__" and AR13:
    if AR13[0]=="laikai": import json; json.dump({k:round(v,3) for k,v in LAIKAI.items()},open("/home/claude/ag/heist/serijos/patikra_4/v13/laikai.json","w")); print({k:round(v,2) for k,v in LAIKAI.items()},[round(x,2) for x in PR13],N13)
    elif AR13[0].endswith(".png"):
        w=int(AR13[2]); c=int(AR13[3]); L=[]
        for x in AR13[1].split(","): i=cv2.resize(kadras_t(float(x)+1e-4),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(i,x,(4,w*16//9-6),0,.55,(0,255,255),2); L.append(i)
        L+=[L[0]*0]*(-len(L)%c); cv2.imwrite(AR13[0],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]))
    else: a,z=(int(x) for x in AR13[1].split("-")); BU.rasyk(frame,AR13[0],a,min(z,N13))
