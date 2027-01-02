"""One Sip v10: rope_1 (virvė po kirpimo) ir rope_2 (jokių priekinių pozų).   python3 os10_juostos.py"""
import sys; AR10=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v10")
from virve10 import *; import inspect
# ---------- rope_1: u nuo vaizdo po kirpimo pradžios (v9: 12,62 s); R1 – trukmė
R1=1.52; KR1=1.02
def pam_po(K):
    """Pam su žirklėmis ir jos pusės virve (ji lieka prie stalo mazgo)"""
    s=inspect.getsource(F6.s8); i=s.index("P(K,pam2b()"); j=s.index("    u=t-13.70"); exec(s[i:j].strip(),dict(vars(F6),K=K)); return K
def kritimas10(w): return 260*w+1500*w*w
EY=lambda s:361.4+70*s+1450*s*s                              # laisvas galas nuo palangės krašto
def rope1(u):
    K=A(); bag(K); pam_po(K); h=H0
    if u<.20: n=1; f=FT(1,h); P=ant_palanges(f,0.)
    elif u<.46: n=2; f=FT(2,h); d=math.hypot(EDGE[0]-f[0],EDGE[1]-f[1]); P=ant_palanges(f,d+(U-d)*min(.97,((u-.18)/.28)**1.5))
    elif u<KR1:
        n=15 if u<.76 else 16; f=FT(n,h); s=u-.46; y=EY(s); x=EDGE[0]-20*es(s/.28); z=s-.32; x+=4*math.exp(-z*5)*math.sin(z*17) if z>0 else 0; P=kilpa(f,(x,y),U)
    else:
        w=u-KR1; n=17; h=(H0[0]+2*w,H0[1]+kritimas10(w)); f=FT(17,h); (x0_,y0)=kilpa(FT(16,H0),(147,999),U)[-1]; P=laisva(f,(x0_-14*es(w/.3),y0+60*w+240*w*w),5*cl(w/.15),w)
    piesk(K,n,h,P,rot=0 if u<KR1 else -4*cl((u-KR1)/.3),lag=-4*math.sin(u*5) if u<KR1 else -14*cl((u-KR1)/.3),per=u<.46)
    K.paint(lambda c:palange(c,0)) if u<.46 else None
    if u<.46: K.paint(lambda c:(c.rectangle(150,336,86,31),c.clip(),virve(c,P),kutas(c,*P[-1],7,-2)))
    return K
# ---------- rope_2: pradžia ir „Perfetto.“ tik šoninėmis pozomis
for n_ in (2,3): F6.PZ2[W(n_)]=(70,49,440,None,300)
F6.PZ2[V(4)]=(64,42,440,None,300); F6.PZ2[W(4)]=(108,84,440,None,300)
perrasyk(F8.s1,"s1v",("[(.13,V(13)),(.40,V(14)),(.56,V(12)),(.96,V(14)),(1.16,V(16)),(1.27,V(15)),(2.22,V(16))]","[(.13,W(11)),(.40,V(5)),(.56,V(10)),(.80,V(11)),(1.10,W(2)),(1.27,W(3)),(2.22,W(2))]"),("rot=-.85*a; AA","rot=(15.5-a)*.95; AA"),
 ("lag=(a-15)*-1.6 if t<2.5 else (a-15)*1.1","lag=(a-15)*1.1"),('burbulas(K,"Perfetto.",520,880,400,150,tsk(K,160,457),80,"l")','burbulas(K,"Perfetto.",24,676,262,112,tsk(K,100,474),58,"b")'),("    bag(K); w,st=RW,0.\n","    bag(K); w,st=RW,0.\n    if t<1.10: return pradzia(K,t,X)\n"),("if t<.13:","if 0:"))
import os9_film as F9; s1v=F9.s1v
STO=(195.,SL(1)+2-(698-232)*K8)                              # stovi ant Caino palangės, krepšys jau padėtas: kumštis
def pradzia(K,t,X):
    """11 stovi ir laikosi -> 12 atsispiria -> 13 trūktelėjimas (virvė įsitempė, stalas pajuda) -> 14 kabo ir dairosi"""
    if t<.14: n,h,rot,AA,lag=11,STO,0,0,0; v_=8.
    elif t<.40: n=12; u=(t-.14)/.26; h1=lankas(108,15); h=(mix(STO[0]-12,h1[0],eo(u)),mix(STO[1]-5,h1[1],u**1.7)); rot,AA,lag=mix(6,0,u),9*(1-u)**.8,-6
    else:
        R_=sm([(.40,112),(.46,118),(.60,125)],t); a=sm([(.40,15),(.52,16),(.66,9),(.90,18),(1.10,12.6)],t); n=13 if t<.62 else 14; h=lankas(R_,a); rot=(15.5-a)*.95; lag=(a-15)*1.1; AA=2.4*math.exp(-(t-.40)*8)*math.sin((t-.40)*42)
    if t<.14: AA=v_
    kabo10(K,n,h,X,rot,AA,lag,w=2.9 if .40<=t<.60 else RW)
    if .14<=t<.27: z=t-.14; bruksniai(K,[(x,SL(1)+y,x+d,SL(1)+y+e) for x,y,d,e in ((118,-2,-9,-4),(117,8,-9,2),(122,17,-6,8))],2.)
    if .40<=t<.53: spinduliai(K,166,358,9,20,-3.0,-1.1,5,2.4)
    return os(K)
F9.pradzia=pradzia
# ---------- rope_4: Pam suima virvę abiem rankom, trūkteli ir atsilošia visu svoriu; jis lauke pašoka
TL10=.93; PAMV={2:((165,560),(318,590),[[(140,505),(215,505),(290,508),(346,522),(346,566),(326,596),(140,600)]]),3:((130,449),(313,506),[[(105,400),(200,405),(300,420),(352,440),(352,511),(105,511)]]),4:((131,455),(325,518),[[(105,408),(200,412),(300,430),(366,450),(366,523),(105,523)]]),5:((131,455),(325,518),[[(105,408),(200,412),(300,430),(366,450),(366,523),(105,523)]])}
KV=.262
@once
def pamv(n): a=cv2.imread("/home/claude/ag/heist/serijos/nauji/pamv_%d.png"%n,-1).astype(np.float32); al=a[...,3:]/255; return np.dstack([a[...,:3]*al,al]).astype(np.float32),2.
def ima10(u):
    K=A(); bag(K); n=2 if u<.22 else 3 if u<.36 else 4 if u<.56 else 5; L_,R_,HP_=PAMV[n]
    v=u-.22; X0=240 if v<0 else 242+4*eo(v/.06) if n==3 else 248+2*es((u-.36)/.1) if n==4 else 253+1.2*math.exp(-(u-.56)*7)*math.cos((u-.56)*24); l=(X0,328.+(1.2 if n==5 else 0)); f=pamv(n); P(K,f,*l,*L_,k=KV,clip=(213,203,393,326)); stalviete(K,216,CUP1,cy=331,pilnas=False); rem(K); r=(l[0]+(R_[0]-L_[0])*KV,l[1]+(R_[1]-L_[1])*KV)
    y=438 if v<0 else 438-42*eo(v/.10)+10*es((v-.12)/.12)+4*math.exp(-max(0,v-.24)*6)*math.sin(max(0,v-.24)*20); h=(mix(131,126,cl((438-y)/36)),y); po=V(11) if v<0 else V(5) if v<.13 else V(7) if v<.26 else V(10); fh=(h[0],h[1]-5); AA=2.4*math.exp(-v*9)*math.cos(v*55) if v>=0 else 0
    k_=KNOT(216); Q=bez(k_,((k_[0]-9,k_[1]-9),(k_[0]-2,347),(k_[0]+20,346.5)),((r[0]-14,346),(r[0]-1,r[1]+7),(r[0]-.5,r[1]-2))); O=luzis(l,EDGE,fh); a_,b_=np.float64(O[-1]),np.float64(fh); d_=b_-a_; n_=np.float64((-d_[1],d_[0]))/np.hypot(*d_); O=[l]+O+[tuple(a_+d_*s+n_*AA*math.sin(math.pi*s)) for s in np.linspace(0,1,17)[1:]]
    K.paint(lambda c:(virve(c,Q),virve(c,O))); P(K,pagal(f,HP_[:1]),*l,*L_,k=KV,clip=(213,203,393,376)); rysys(K,216); kabo(K,po,h,0,216,below=LT-146,lag=-4*cl((438-y)/36))
    if 0<=v<.14: bruksniai(K,[(h[0]+x,h[1]+150,h[0]+x,h[1]+150+g) for x,g in ((2,14),(14,20),(26,13))],2.1); spinduliai(K,166,358,9,19,-3.0,-1.1,5,2.2)
    return K
# ---------- visas filmas
ant2=lambda f:(lambda u:f(F8.kadras(int(u*30+.01))/30+1e-4))
SEG10=[(ant2(s1v),4.95),(F9.vale9,F9.VL),(lambda u:F9.s3v(F9.P0T+u),8.30-F9.P0T),(8.30,10.50),(ima10,TL10),(11.25,12.60),(rope1,R1),(13.85,F8.END)]
PR10=[sum(b if callable(a) else b-a for a,b in SEG10[:i]) for i in range(len(SEG10)+1)]; LEN10=PR10[-1]
def kadras_t(t):
    for a,b in SEG10:
        d=b if callable(a) else b-a
        if t<d-1e-6: return a(t).out() if callable(a) else F8.frame(F8.kadras(int((a+t)*30+.01)))
        t-=d
    return F8.frame(int(F8.END*30)-1)
frame=lambda n:kadras_t(n/30+1e-4)
if __name__=="__main__" and AR10: a,z=(int(x) for x in AR10[1].split("-")); F9.BU.rasyk(frame,AR10[0],a,min(z,int(round(LEN10*30))))
