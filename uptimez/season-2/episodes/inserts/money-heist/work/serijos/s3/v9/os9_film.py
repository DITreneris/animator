"""One Sip v9: trys nauji planai ant s3/v8 (Vale, didysis traukimas, Pam paima virvę). Filmui: frame(n), LEN9.   . /tmp/cv/env.sh; python3 juosta.py
Piešiniai sveiki; kodu tik visos figūros vieta ir pasukimas."""
import sys; AR9=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v9"); sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v8")
import os8_film as F8; from os8_film import *; import inspect
def perrasyk(f,name,*L):
    s=inspect.getsource(f)
    for a,b in L: assert a in s,a; s=s.replace(a,b)
    exec(s.replace("def %s("%f.__name__,"def %s("%name),globals())
# ---------- 1. Vale: žvilgsnis, spragt, tamsu (0,67 s)
perrasyk(F8.s2,"s2v",("K.stick(vale_k(n)","K.stick((vale('D',n) if t<5.06 else vale_k(n))"))
VL=.67
def vale9(u): return s2v(float(np.interp(u,[0,.099,.10,.299,.30,.369,.37,.469,.47,.67],[4.98,5.07,5.24,5.40,5.44,5.50,5.54,5.62,5.64,5.90])))
# ---------- 2. traukimas: mažas trūktelėjimas, sustoja, tada didysis; stalas nueina 62 vietoj 37
P0T,J1=5.72,5.93; X9=275.
def stalo_x(t): return float(np.interp(t,[J1,5.965,6.0,6.05,JRK,6.233,6.267,6.30,6.333],[213,222,233,230,230,246,260,270,277]))-2*es((t-6.37)/.1)
def jo_y(t): return 598+1.5*es((t-5.75)/.1) if t<J1 else float(np.interp(t,[J1,5.965,6.0,6.05,6.12],[599.5,585,560,567,565]))
PK9=[(JRK,246,343,-5),(6.233,244,329,-10),(6.267,247,315,-15),(6.333,256,298,-20),(KNOCK,266,284,-24),(6.50,274,252,-26),(6.60,291,237,-20),(6.70,319,234,-10),(6.78,345,242,0),(LAND,359.,255.5,6)]
perrasyk(F8.puodas,"puodas9",("PK","PK9"),("x1,y1=GAL","x1,y1=359.,255.5"))
perrasyk(F8.atsilosia,"atsilosia9",("hx=18","hx=4")) if hasattr(F8,"atsilosia") else None
perrasyk(F8.s3,"s3v",("w=2.6","w=3.3"),("w=4.3","w=3.5"),('X=213 if t<JRK else float(np.interp(t,[JRK,6.233,6.267,6.30,6.333],[215,228,242,249,252]))-2*es((t-6.37)/.1) if s<0 else mix(250,209,ei(s/.16))',"X=stalo_x(t) if s<0 else mix(X9,209,ei(s/.16))"),
 ("kumsciai(K,X,6+3*es((t-5.97)/.1),0,42,None)","kumsciai(K,X,6+3*es((t-5.76)/.1)*(t<J1)-7*cl((X-213)/17)+2*es((t-6.10)/.08),0,42-5*cl((X-213)/17),None)"),("atsilosia(","atsilosia9("),("puodas(t)","puodas9(t)"),("(229,343,-5) if t<JRK","(X+16,343,-5) if t<JRK"),("pliupsnis(K,251-14*z","pliupsnis(K,262-14*z"),
 ("y=598+1.5*es((t-5.97)/.1); kabo(K,V(11) if t<JRK else V(5),(117.2,y)","y=jo_y(t); kabo(K,V(11) if t<J1 else V(5) if t<6.03 else V(10),(117.2,y)"),("st=8 if t<JRK else 0","st=8 if t<J1 else 0"),("h=(117.6,560)","h=(117.6,540)"),
 ("if JRK<=t<KNOCK: bruksniai(K,","if J1<=t<6.04: bangos(K,[(X-3,y_,X-3-d,y_) for y_,d in ((349,9),(355,12),(361,8))],2.)\n    if JRK+.04<=t<KNOCK: bruksniai(K,"),("[(X-3,y,X-3-d,y) for y,d in ((349,20),(355,26),(361,18))]","[(X-3,y,X-3-d,y) for y,d in ((349,32),(355,44),(361,30))]"))
# ---------- 3. Pam paima virvę: atsiremia, trukteli, kilpa; jis lauke pašoka ir nusileidžia
@once
def pam5v():
    """poza 5 (traukia virvę): nupiešta virvė už kumščių nuimta, tarp rankų palikta; ją pratęsia mūsų virvė"""
    p,f=pam(5); p=p.copy(); m=np.zeros(p.shape[:2],np.float32)
    for P_ in ([(0,170),(38,170),(45,178),(44,202),(0,206)],[(128,209),(146,207),(160,276),(128,276)]): cv2.fillPoly(m,[np.int32([(x*f,y*f) for x,y in P_])],1.)
    return p*(1-cv2.GaussianBlur(m,(0,0),.9))[...,None],f
TL=.87
def ima9(u):
    """0 atsiremia; 0,20 trukteli; 0,47 kilpa"""
    K=A(); bag(K); base=(131.,438.)
    if u<.20:
        e=es((u-.08)/.10); P(K,pam(13),262+5*e,324+5*e,138,236,rot=9-3*e,clip=(213,203,393,376)); stalviete(K,216,CUP1,cy=331,pilnas=False); rem(K); return kabo(K,V(11),base,(0),216)
    if u<.47:
        v=u-.20; e=eo(v/.07); dx=14*e-3*es((v-.10)/.08); rot=-3*e; a=(266.+dx,330.); sp_=(138,232); f=pam5v(); L_,R_=(49,188),(133,204); y=438-36*eo(v/.09)+9*es((v-.10)/.10); po=V(5) if v<.13 else V(10)
    else:
        v=u-.47; f=pam10v(); dy=6*(1-es(v/.12)); a=(276.,324+dy); rot=0; sp_=(138,232); L_,R_=(45,182),(172,234); y=mix(411,438,es(v/.16))+2.5*math.exp(-max(0,v-.16)*9)*math.sin(max(0,v-.16)*24); po=V(7) if v<.10 else V(11)
    Z=lambda x,y_:tuple(np.add(a,sukis((x-sp_[0])*KP,(y_-sp_[1])*KP,rot))); l,r=Z(*L_),Z(*R_); P(K,f,*a,*sp_,rot=rot,clip=(213,203,393,326)); stalviete(K,216,CUP1,cy=331,pilnas=False); u>=.47 and P(K,pagal(f,RANKOS10),*a,*sp_,clip=(213,203,393,376)); rem(K)
    k_=KNOT(216); h=(mix(131,127,cl((438-y)/36)),y); end=(h[0],h[1]-5)
    Q=bez(k_,((k_[0]-12,k_[1]-10),(k_[0]-8,344),(k_[0]+16,340)),((r[0]-26,341),(r[0]-2,r[1]+16),(r[0]-1,r[1]-1))) if u>=.47 else bez(k_,((k_[0]-6,k_[1]-10),(k_[0]+4,345),(k_[0]+22,338)),((r[0]-10,330),(r[0]+2,r[1]+14),r)); O=[l]+luzis(l,EDGE,end)+[end]
    if u<.47 and v<.13: w_=2.2*math.cos(v*60)*(1-v/.13); i=len(O)//2; O=O[:-1]+[((O[-2][0]+end[0])/2+w_,(O[-2][1]+end[1])/2),end]
    K.paint(lambda c:(virve(c,Q),virve(c,O)))
    if u>=.47: P(K,pagal(f,([(42,160),(60,158),(76,178),(74,196),(50,190),(43.6,178)],[(146,208),(190,204),(193,218),(181,229),(173,238.5),(160,240),(148,231)])),*a,*sp_)
    else: P(K,pagal(f,([(44,172),(86,172),(86,204),(44,204)],[(110,180),(158,180),(158,212),(110,212)])),*a,*sp_,rot=rot)
    rysys(K,216); kabo(K,po,h,0,216,below=LT-146+(438-y)*0,lag=-4*cl((438-y)/36))
    if u<.34: bruksniai(K,[(h[0]+x,h[1]+150,h[0]+x,h[1]+150+g) for x,g in ((2,14),(14,20),(26,13))],2.1); bangos(K,[(l[0]-4-g,l[1]-8+d,l[0]-14-g,l[1]-11+d*1.5) for g,d in ((0,0),(3,-7))],1.8)
    return K
# ---------- filmas: (senas nuo, iki) arba (naujas planas, trukmė)
SEG9=[(0.,4.95),(vale9,VL),(lambda u:s3v(P0T+u),8.30-P0T),(8.30,10.50),(ima9,TL),(11.25,F8.END)]
LEN9=sum(b if callable(a) else b-a for a,b in SEG9)
def kadras_t(t):
    for a,b in SEG9:
        d=b if callable(a) else b-a
        if t<d-1e-6: return a(t).out() if callable(a) else F8.frame(F8.kadras(int((a+t)*30+.01)))
        t-=d
frame=lambda n:kadras_t(n/30+1e-4)
# ---------- burbulai iššoka
import burbulai as BU; _b0=SC.burbulas
class _K:
    def __init__(s,K,tip,m): s.K,s.tip,s.m=K,tip,m
    def paint(s,f,unit=True): return s.K.paint(BU.didinta(f,s.tip,s.m),unit)
def burbulas9(K,t,x,y,w,h,tip,size=92,side=None): a=BU.amzius(t); return _b0(K if a>=3 else _K(K,tip,BU.SCALES[a]),t,x,y,w,h,tip,size,side)
BU.iskart("burbulas",_b0,burbulas9); burbulas=burbulas9; N9=int(round(LEN9*30))
if __name__=="__main__" and AR9: a,z=(int(x) for x in AR9[1].split("-")); BU.rasyk(frame,AR9[0],a,min(z,N9))
