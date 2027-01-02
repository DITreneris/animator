"""One Sip, galutinis perpiešimas (v8) pagal perziura_v5 kadrus.   . /tmp/cv/env.sh; python3 os8_film.py OUT.mkv a-b | LAPAS.png t,t,t | LAPAS.png a-b:žingsnis[:plotis]
Nauja 0–9,5 s; nuo „Basta!“ – s3/v6, v7 planai, pastumti 0,70 s ankstyn. Piešiniai sveiki, kodu tik visos figūros poslinkis ir pasukimas."""
import sys; AF8=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/perziura_v5")
from one_sip_kadrai import *; import os7_film as F7
W=lambda n:("virve_sonas",n); DT=.70; END=17.80
F6.PZ2[W(10)]=(70,54,372,None,None); F6.PZ2[W(11)]=(88,87,480,None,None); F6.PZ2[W(6)]=(89,88.6,450,None,None)
T8=dict(a=0.,b=4.95,c=5.95,d=8.30,d2=9.05,e=9.50,f=10.55,g=11.25,h=12.60,i=13.85); CUTS8=sorted(T8.values()); SPA,DARK=5.53,5.63
mv=lambda L,t:np.interp(t,[q[0] for q in L],[q[1] for q in L])
def sm(L,t):
    """tarp raktų – lygus įsibėgėjimas ir sustojimas; du vienodi raktai – laikoma"""
    i=max([j for j,q in enumerate(L) if t>=q[0]-1e-6] or [0]); a=L[i]; b=L[min(i+1,len(L)-1)]; return a[1]+(b[1]-a[1])*(es((t-a[0])/(b[0]-a[0])) if b is not a else 0)
poza=lambda t,L:[q for q in L if t>=q[0]-1e-6][-1][1]
def s1(t):
    """0,0 ramu; 0,13 jis atsiremia į virvę; 0,40 virvė įsitempia; 0,47 stalas trūkteli; puodelis išslysta iš pirštų; du traukimai sulenktom rankom; slysta trim griebimais"""
    K=A(); q=t-.60; X=mix(226,213,ei((t-.45)/.13)) if t<2.4 else 213+sm([(2.50,0),(2.68,11),(2.90,11),(3.02,0),(3.50,0),(3.68,21),(3.92,21),(4.04,0)],t)
    if t<2.36:
        tl=0 if t<.45 else -9*cl((t-.45)/.06) if t<.53 else -9+24*cl((t-.53)/.07) if q<0 else 15*math.exp(-q*6)*math.cos(q*21)*(q<.75); slip=es((t-.45)/.15); cup=mix(270,229,slip) if t<.60 else 229-1.5*math.exp(-q*8)*math.sin(q*30); ranka(K,X,cup,tl)
        burna(K,(14.5,(305-212)/KP),(281.,305.),4,(146.5,120.8),t,V1)
        if .47<=t<.60: bangos(K,[(cup+21,y,cup+21+l,y) for y,l in ((326,12),(333,19),(340,13))],1.9); bangos(K,[(330,y,330+l,y) for y,l in ((352,30),(358,20))],1.7)
        if .50<=t<1.0: z=t-.50; pliupsnis(K,246-26*z+4,312-40*z+150*z*z,-40-30*cl(z/.1),.5+.45*cl(z/.12)) if z<.40 else None
        if 0<=q<.14: F6.smugis(K)
    else:
        g=es((t-2.36)/.12); d=(X-213)/21; r=6+2.5*(1 if 2.42<=t<2.52 or 3.40<=t<3.52 else 0)-11*d; z1,z2=t-3.02,t-4.04; r+=(-1.6*math.exp(-z1*9)*math.cos(z1*28) if 0<=z1<.35 else 0)+(-2.4*math.exp(-z2*8)*math.cos(z2*28) if 0<=z2<.5 else 0)
        kumsciai(K,X,r,(-6*d if z2<0 else 9*math.exp(-z2*7)*math.cos(z2*25))+(4*math.exp(-z1*8)*math.cos(z1*25) if 0<=z1<.45 else 0),42-6*d)
        if 2.52<=t<2.70: bangos(K,[(221,y,221-l,y) for y,l in ((343,6),(349,7),(355,6))],1.8)
        if 3.52<=t<3.72: bangos(K,[(X-3,y,X-3-l,y) for y,l in ((343,12),(349,16),(355,12))],2.)
        if 0<=z2<.14: F6.smugis(K)
    if t<.13:
        v=virves_taskai(X,(163.2,470)); K.paint(lambda c:virve(c,v)); rysys(K,X); Q=bez((163.2,470),((162.8,520),(166,560),(150,581.5)),((136,583),(121,579),(117.4,592))); g=LT-ilg(v)-ilg(Q); K.paint(lambda c:(virve(c,Q+bez((117.4,592),((115.5,620),(119,660),(117,592+g)))),palange(c,1),kutas(c,117,592+g,0,8))); K.stick(deda(),.50,6,6+335.5,119,586.5); LOG.update(h=(163.2,470),X=float(X),virsus=None,galas=None,ybaig=592+g,st=0.)
        return os(K)
    bag(K); w,st=RW,0.
    if t<2.50:
        po=poza(t,[(.13,V(13)),(.40,V(14)),(.56,V(12)),(.96,V(14)),(1.16,V(16)),(1.27,V(15)),(2.22,V(16))]); R=sm([(.13,80),(.20,84),(.40,112),(.45,112),(.58,125)],t); a=sm([(.13,25),(.20,24),(.40,15),(.52,16),(.66,9),(.90,18),(1.14,11.5),(1.40,16.5),(1.66,13.5),(1.95,15.5),(2.30,15)],t); rot=-.85*a; AA=9*(1-cl((t-.13)/.24)) if t<.37 else 2.2*math.exp(-(t-.40)*8)*math.sin((t-.40)*42) if t>=.40 else 0; w=2.9 if .40<=t<.60 else RW
        st=0 if t<.58 else 5*math.exp(-(t-.58)*7)*math.cos((t-.58)*24)*(t<1.2)
    elif t<4.08:
        po=poza(t,[(2.50,V(5)),(2.68,V(7)),(2.84,V(11)),(3.04,V(10)),(3.30,V(11)),(3.52,V(6)),(3.70,V(7)),(3.84,V(11)),(3.96,V(10))]); R=125-(X-213)*(1.1 if t<3.3 else 1.55); a=sm([(2.50,15),(2.84,23),(2.94,23),(3.22,12.5),(3.34,12.5),(3.52,16),(3.78,23),(3.86,23),(4.08,14)],t); rot=(15.5-a)*.95; AA=0; z1=t-3.02; st=4*math.exp(-z1*9)*math.cos(z1*26) if 0<=z1<.4 else 0
    else:                                                     # trys slystelėjimai, tarp jų įsikimba
        po=poza(t,[(4.08,V(6)),(4.30,V(11)),(4.45,V(7)),(4.68,V(10)),(4.83,V(6))]); R=np.interp(t,[4.08,4.14,4.30,4.45,4.50,4.68,4.83,4.95],[125,131,168,168,173,207,207,222]); a=mix(14,13.5,cl((t-4.08)/.3)); rot=1.5; AA=0; st=sum(5*math.exp(-z*12)*math.cos(z*34) for z in (t-4.30,t-4.68) if 0<=z<.15); w=mix(RW,2.7,cl((t-4.08)/.7))
    h=lankas(R+st,a); h=(mix(h[0],117.2,cl((t-4.55)/.35)),h[1]); kabo(K,po,h,rot,X,w=w,A=AA,lag=(a-15)*-1.6 if t<2.5 else (a-15)*1.1,st=st)
    if .20<=t<.34: bruksniai(K,[(h[0]+58,h[1]-52,h[0]+44,h[1]-60),(h[0]+60,h[1]-36,h[0]+45,h[1]-42),(h[0]+59,h[1]-20,h[0]+46,h[1]-23)],2.)
    if .40<=t<.53: spinduliai(K,166,358,9,20,-3.0,-1.1,5,2.4)
    if 2.52<=t<2.70 or 3.52<=t<3.72: l=9 if t<3 else 18; bruksniai(K,[(h[0]+x,h[1]+150,h[0]+x,h[1]+150+l) for x in (4,14,24)],2.1)
    if 4.12<=t<4.30 or 4.48<=t<4.68 or t>=4.86: bruksniai(K,[(h[0]+x,h[1]-22-g_,h[0]+x+.12*l,h[1]-22-g_-l) for x,g_,l in ((-34,6,28),(-20,14,20),(14,20,26))],2.2)
    if 4.30<=t<4.40 or 4.68<=t<4.78: bruksniai(K,[(h[0]+s*9,h[1]+y,h[0]+s*16,h[1]+y) for s in (-1,1) for y in (-14,0,14)],1.8)
    return os(K) if t<1.14 else burbulas(K,"Perfetto.",520,880,400,150,tsk(K,160,457),80,"l") if 1.27<=t<2.22 else K
def jungiklis(K):
    """sieninis jungiklis stovi nuo pradžios, toje pačioje vietoje kaip 13 piešinyje"""
    def f(c): c.rectangle(CX[0]+4,RY[2]+4,WW-9,WH-8); c.clip(); x,y=CX[0]+85+(JU[0]-249)*.34,655+JU[1]*.34; x-=3.6; y-=1.; c.rectangle(x-11.5,y-14.5,23,29); fill(c,(.62,.62,.62),1.4); c.arc(x,y,5.4,0,7); fill(c,(.95,.95,.95),1.1)
    return K.paint(f)
JU=(462.,261.)
def s2(t):
    """atslysta prie Vale lango; susižiūri; vagis prašo; Vale ramiai: ranka prie jungiklio, spragt, tamsu"""
    dark=t>=DARK; K=fonas(*V_,lit=() if dark else (2,)); bag(K)
    if not dark:
        n=1 if t<5.43 else 3 if t<SPA else 13; n!=13 and jungiklis(K); K.stick(vale_k(n),.34,249,0,CX[0]+85,655,clip=(CX[0]+4,RY[2]+4,CX[0]+WW-5,b_(2)-4))
    z=t-5.07; y=mix(566,594,ei((t-4.95)/.12)) if z<0 else 590+6*math.exp(-z*8)*math.cos(z*24)-2.5*es((t-5.34)/.08)*(1-es((t-5.50)/.1)); po=poza(t,[(4.95,W(5)),(5.07,V(6)),(5.15,V(10)),(5.24,V(11)),(5.36,V(10)),(DARK+.10,V(11))]); rot=1.5 if z<0 else 3+1.5*es((t-5.34)/.08)
    kabo(K,po,(117.2,y),rot,213,w=2.6,st=y-590+4,lag=-5*math.exp(-max(z,0)*4)*math.cos(max(z,0)*12))
    if z<0: bruksniai(K,[(x,y-40-g,x,y-40-g-l) for x,g,l in ((84,-8,34),(97,4,26),(72,-18,30))],2.4)
    return K
JRK,KNOCK,LAND,SLIP=6.20,6.40,6.84,7.45; GAL=(348.,255.5)
PK=[(JRK,229,343,-8),(6.233,227,328,-10),(6.267,231,315,-15),(6.333,243,298,-20),(KNOCK,255,284,-24),(6.50,263,252,-26),(6.60,280,236,-20),(6.70,308,233,-10),(6.78,334,241,0),(LAND,GAL[0],GAL[1],6)]
def puodas(t):
    if t<LAND: return tuple(float(np.interp(t,[q[0] for q in PK],[q[i] for q in PK])) for i in (1,2,3))
    n=int(round((t-LAND)*30)); x1,y1=GAL
    if t<SLIP+.05: return x1,y1+(2.2 if n==0 else -1.6 if n==1 else 0),(7 if n==0 else 0 if n==1 else 3)
    u=(t-SLIP-.05)/.36
    if u<.30: w=u/.30; return x1+12*w,y1+2.5*w*w,3+20*w
    if u<1: w=(u-.30)/.70; return x1+12+(CUP1-x1-12)*w,y1+2.5+(331-y1-2.5)*(w*.35+.65*w*w),23*(1-w)
    w=(t-SLIP-.41)/.20; return CUP1,331-(6*4*w*(1-w) if w<1 else 0),0
def s3(t):
    """įsiremia 0,2 s; trumpas staigus trūktelėjimas, stalas pajuda; galva į palangę; kojos dar kyla; krinta atgal, virvė vėl įsitempia; paslysta"""
    K=A(); q=t-KNOCK; s=t-SLIP; X=213 if t<JRK else float(np.interp(t,[JRK,6.233,6.267,6.30,6.333],[215,228,242,249,252]))-2*es((t-6.37)/.1) if s<0 else mix(250,209,ei(s/.16)); rr=lambda:0
    if t<JRK+.03: kumsciai(K,X,6+3*es((t-5.97)/.1),0,42,None)
    elif s<.10: rr=atsilosia(K,X,0 if t<6.30 else -3+(1.4*math.exp(-q*9)*math.cos(q*30) if q>0 else 0)+(.9 if 0<=t-LAND<.07 else 0)); rr(); rr=None
    else:
        v=s-.16; f=pam3L(); a=(X+28,337); R=-25+(1.6*math.exp(-v*9)*math.cos(v*30) if v>0 else 0); Wn=(205,203,393,376); P(K,f,*a,31,200,rot=R,clip=(213,203,393,326)); K.stick(stalas(),K5,1.5,0,X,RY[0]+(790-322)*K5,clip=Wn); K.paint(lambda c:(c.rectangle(205,203,188,173.5),c.clip(),mazgas(c,X))); P(K,pam8(),*a,31,200,rot=R,clip=(213,203,393,376))
    c=(229,343,-5) if t<JRK else puodas(t); z=t-6.36
    if 0<z<.34: o=K.im.copy(); pliupsnis(K,251-14*z,c[1]-26 if z<.08 else 262-120*(z-.08)+560*(z-.08)**2,-118-45*cl((z-.1)/.3),.5+.4*cl(z/.15)); e=int((376-K.y0)*K.S); K.im[e:]=o[e:]
    puodelis(K,*c,t<6.50)
    if JRK+.05<=t<6.40: bangos(K,[(X-3,y,X-3-d,y) for y,d in ((349,20),(355,26),(361,18))],2.2)
    if 6.30<=t<6.44: bangos(K,[(247+d,c[1]+12,246+d*1.2,c[1]+22) for d in (-9,0,9)],1.6)
    if 0<=t-LAND<.14: bangos(K,[(c[0]+e*a,c[1]+b,c[0]+e*(a+7),c[1]+b+d) for e,a,b,d in ((-1,20,-2,-1),(-1,18,-9,-5),(1,29,-2,-1),(1,27,-9,-5))],1.7)
    if 0<=s-.41<.14: bangos(K,[(CUP1+e,301,CUP1+e*1.3,293) for e in (-11,-2,7)],1.7)
    rem(K)
    if t<JRK+.03: y=598+1.5*es((t-5.97)/.1); kabo(K,V(11) if t<JRK else V(5),(117.2,y),3,X,w=2.6,st=8 if t<JRK else 0); bag(K) if 0 else None; bag_(K); return K
    if t<6.30: h=(117.6,560) if t<6.267 else (118,505); bag_(K); kabo(K,V(7),h,-4,X,w=4.3,lag=8)
    elif s<0:
        if q<0: po,y=(V(7),452) if t<6.333 else (V(7),412)
        else:
            n=int(round(q*30)); po,y=(V(10),389) if n<2 else (W(8),395) if n<4 else (W(9),397) if n<11 else (W(8),397+14*ei((q-.367)/.10)) if n<14 else (W(10),411+5*math.exp(-(q-.467)*8)*math.cos((q-.467)*26))
        h=(mix(150,165,cl((t-6.30)/.06)),y); kabo(K,po,h,-9+9*cl((t-6.30)/.06) if q<0 else 0,X,lag=6*math.exp(-max(q,0)*3)*math.cos(max(q,0)*10),flip=True,drape=y<425,pries=lambda:bag(K),w=4.3 if q<0 else 3.0 if 14<=int(round(q*30))<18 else RW); K.paint(lambda c_:palange(c_,0)); v=virves_taskai(X,h); K.paint(lambda c_:(c_.rectangle(150,340,70,26),c_.clip(),virve(c_,v)))
        if 0<=q<.30: g=7*cl(q/.10); bruksniai(K,[(x_+d*g,y_+g*e,x_+d*(g+l),y_+(g+l)*e) for x_,y_,d,e,l in ((157,379,-1,.12,11),(159,386,-1,.7,10),(218,379,1,.12,11),(217,386,1,.7,10))],2.8,(.99,.95,.80))
    else:
        bag(K); z=s/.24; po,a=poza(t,[(SLIP,W(8)),(SLIP+.10,V(6)),(SLIP+.18,V(7)),(SLIP+.30,V(10)),(SLIP+.50,V(11)),(SLIP+.68,V(10))]),sm([(SLIP,6),(SLIP+.24,20),(SLIP+.36,25),(SLIP+.42,25),(SLIP+.66,12),(8.30,17)],t); R=mix(50,128,ei(z)) if z<1 else 128+6*math.exp(-(s-.24)*6)*math.sin((s-.24)*18); kabo(K,po,lankas(R,a),(15-a)*.9,X,w=mix(RW,3.,cl(z)),lag=(a-16)*1.2)
        if 0<=s-.16<.17: spinduliai(K,206,338,12,24,2.5,4.6,7,2.6)
        if 0<=s<.22: y=lankas(R,a)[1]; bruksniai(K,[(a_,y-24,a_,y-24-l) for a_,l in ((120,30),(134,44),(150,26))],2.2)
    if JRK<=t<KNOCK: bruksniai(K,[(h[0]+x,h[1]+150+g,h[0]+x,h[1]+150+g+l) for x,g,l in ((-28,0,60),(-4,16,76),(24,4,56))],2.4)
    return K
bag_=lambda K:bag(K)
def s4(t):
    """ji pakyla, virvė trūkteli, ji pamato mazgą; mazgas iš arti"""
    if t>=T8["d2"]:
        u=t-T8["d2"]; K=fonas(*m_); P(K,pam(13),262,324,138,236,rot=9,clip=(213,203,393,376)); stalviete(K,216,CUP1,cy=331,pilnas=False); rem(K); v=virves_taskai(216,(132,478),3.4*math.exp(-u*7)*math.cos(u*40)); K.paint(lambda c:virve(c,v)); rysys(K,216); LOG.update(h=None,X=216.,ybaig=None); g=10*cl(u/.1)
        return bangos(K,[(226+(5+g)*math.cos(a),370+(4+g)*math.sin(a),226+(17+g)*math.cos(a),370+(13+g)*math.sin(a)) for a in (.75,1.2,1.65,2.1,2.55)],2.2) if u<.30 else K
    K=fonas(*M_); u=t-8.50; AA=4.5*math.exp(-u*7)*math.cos(u*34) if u>0 else 0; e=es((t-8.54)/.24); q=t-8.78
    if t<8.52: z=cl((t-8.3)/.2); po,a,r=4,(318-10*z,324+58*(1-eo(z))),-9*(1-eo(z))
    else: po,a,r=13,(304-42*e,324),9*e+(2.2*math.exp(-q*9)*math.cos(q*26) if q>0 else 0)
    P(K,pam(po),*a,138,236,rot=r,clip=(213,203,393,376)); stalviete(K,216,CUP1,cy=331,pilnas=False); rem(K); P0=virves_taskai(216,(132,478),AA); K.paint(lambda c:virve(c,P0)); rysys(K,216); LOG.update(h=None,X=216.,ybaig=None)
    if 0<u<.16 or .28<=u<.50: bangos(K,[(226+15*math.cos(v),370+14*math.sin(v),226+27*math.cos(v),370+23*math.sin(v)) for v in (.75,1.2,1.65,2.1,2.55)],2.)
    return K
TAIL=LT-ilg(virves_taskai(216,(131,438)))
def s5(t):
    o=t+DT; u=o-10.46
    if u>=0: a=-13+(5*(1-eo(u/.12)) if u<.12 else 0); LOG.update(h=(131.,438.),X=216.,virsus=LT-TAIL,galas=TAIL,ybaig=749.,st=0.); return k10p(rot=a,fonas_=A,bub=(520,812,268,142) if o<11.2 else None,galas=749.)
    K=A(); bag(K); P(K,pam(15),273,324,138,236,rot=7,clip=(213,203,393,376)); stalviete(K,216,CUP1,cy=331,pilnas=False); rem(K); return kabo(K,V(11) if o<10.33 else V(10),lankas(mix(100,86,es((o-10.2)/.26)),sm([(10.2,20),(10.33,14),(10.46,21)],o)),0,216)
_s=inspect.getsource(F6.s8)
for a_,b__ in (("fonas(*A_)","A()"),("kabo(K,(\"krenta\",2),(112,324)","kabo(K,(\"krenta\",2),(118,440)"),("y=324 if f<0 else 324+","y=440 if f<0 else 440+"),("(112+5*cl(u/.15)","(118+3*cl(u/.15)"),("(a,508+b,a+c,512+b)","(a+4,624+b,a+4+c,628+b)"),("below=392","below=TAIL"),("u=t-13.70","u=t-13.68")): assert a_ in _s,a_; _s=_s.replace(a_,b__)
exec(_s.replace("def s8(","def s8v("))
sen=lambda f:(lambda t:f(t+DT))
PL8=[(0.,s1),(T8["b"],s2),(T8["c"],s3),(T8["d"],s4),(T8["e"],s5),(T8["f"],sen(F6.s6)),(T8["g"],sen(F6.s7)),(T8["h"],sen(s8v)),(T8["i"],sen(F7.s9))]
GREITA=[(.13,.74),(2.50,2.72),(2.90,3.10),(3.50,3.72),(3.92,5.20),(5.43,5.66),(6.20,7.05),(7.45,7.95),(8.30,8.66),(9.05,9.25),(9.74,9.92),(10.66,10.9),(12.15,12.35),(13.0,13.85),(16.3,16.34),(16.58,17.02),(17.20,17.5)]
def kadras(n):
    t=n/FPS
    if not any(a-1e-6<=t<b for a,b in GREITA): n=max(n-n%2,max(int(round(x*FPS)) for x in CUTS8 if x<=t+1e-6))
    return n
def frame(n): LOG.clear(); t=n/FPS+1e-4; return at(PL8,t)[1](t).out()
def eik(AF,frame,kadras,NF):
    """bendra paleidimo dalis: lapas arba pusė filmo"""
    if AF[0].endswith(".png"):
        w=300
        if ":" in AF[1]: r,z,*q=AF[1].split(":"); a,b=(float(x) for x in r.split("-")); L0=[a+i*float(z) for i in range(int(round((b-a)/float(z))))]; w=int(q[0]) if q else w
        else: L0=[float(x) for x in AF[1].split(",")]
        L=[]
        for x in L0: a=cv2.resize(frame(kadras(int(x*FPS+.5))),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,"%.2f"%x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
        q=max(1,min(len(L),2000//w)); L+=[L[0]*0]*(-len(L)%q); cv2.imwrite(AF[0],np.vstack([np.hstack(L[i:i+q]) for i in range(0,len(L),q)]))
    else:
        a,z=(int(x) for x in AF[1].split("-")); last=None; p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",AF[0]],stdin=subprocess.PIPE)
        for n in range(a,min(z,NF)):
            q=kadras(n)
            if last is None or last[0]!=q: last=(q,cv2.resize(frame(q),(540,960),interpolation=cv2.INTER_AREA).tobytes())
            p.stdin.write(last[1])
        p.stdin.close(); p.wait()
if __name__=="__main__" and AF8: eik(AF8,frame,kadras,int(round(END*FPS)))
