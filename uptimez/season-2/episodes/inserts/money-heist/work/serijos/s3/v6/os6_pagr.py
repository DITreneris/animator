"""One Sip, juda.   . /tmp/cv/env.sh; python3 os6_film.py OUT.mkv a-b (kadrai, 30 k./s) | python3 os6_film.py LAPAS.png t,t,t | python3 os6_film.py kadrai
Piešiniai sveiki ir nelenkti; nauja padėtis kas antrą kadrą, greitose vietose kas kadrą. Virvė visada viena: mazgas -> Pam palangė -> jo kumštis -> laisvas galas."""
import sys,os,math,json,subprocess; AF=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v6")
from os6_senos import *; import os6_scena as SC
FPS=30; END=18.4
T=dict(a=0.,b=1.5,c=3.1,d=4.2,e=5.5,f=7.5,g=8.9,h=10.3,i=11.7,j=12.9,k=13.7,snip=14.8,m=15.0,n=15.9); CUTS=sorted(T.values())
cl=lambda u:min(max(u,0.),1.); es=lambda u:cl(u)**2*(3-2*cl(u)); eo=lambda u:1-(1-cl(u))**3; ei=lambda u:cl(u)**2; mix=lambda a,b,u:a+(b-a)*u
def at(L,t):
    v=L[0]
    for q in L: v=q if t>=q[0]-1e-6 else v
    return v
_bg={}
def fonas(S,x0,y0,lit=()):
    k=(S,x0,y0,lit); K=Kadras(S,x0,y0)
    if k not in _bg: _bg.clear(); _bg[k]=namas(Kadras(S,x0,y0),lit=lit).out()
    K.im=_bg[k].astype(np.float32); return K
LOG={}                                                       # virvės patikrai: kadras -> mazgas, kumštis, ilgis
def virves_taskai(X,h,A=0.,nuo=None):
    """kelias nuo mazgo iki kumščio h: per Pam palangę, o jei jis žemiau Caino palangės, dar per jos kraštą; A – virpesys skersai"""
    P=nuo or ([KNOT(X)]+([(214.,361.3)] if KNOT(X)[0]>214 else [])); e2=h[1]>583 and h[0]<135; q=CAIN if e2 else h; P=P+luzis(P[-1],EDGE,q)
    if e2: P+=luzis(EDGE,CAIN,h)
    a=np.float64(P[-1]); b=np.float64(h); d=b-a; n=np.float64((-d[1],d[0]))/max(1e-6,np.hypot(*d)); P+=[tuple(a+d*s+n*A*math.sin(math.pi*s)) for s in np.linspace(0,1,17)[1:]]; return P
PZ={("virve",14):(236,81.6,472,None),("virve",16):(236,81.6,472,None),("virve_sonas",10):(70,54,455,None),("virve_sonas",6):(89,88.6,450,None),("virve_sonas",11):(88,87,480,None),("virve_sonas",8):(150,147,448,324),("virve_sonas",9):(180,173,452,329),("krenta",1):(150,134,424,308),("krenta",2):(98,98,470,None)}   # kumščio eilutė, virš kurios nuimta piešta virvė, nuo kurios nuimtas pieštas galas, virvės ašis
@once
def _be(sheet,n):
    """piešinys be savo viršutinės virvės ir be laisvo galo"""
    ry,top,tail,rx=PZ[(sheet,n)]; p,f=fil(sheet,n); p=p.copy(); rx=rx or vx(sheet,n,top-4)
    if sheet=="krenta": p[:int(top*f),int(262*f):]=0
    else: p[:int(top*f),int((rx-8)*f):int((rx+8)*f)]=0
    for r in range(int((tail-7)*f),p.shape[0]): c=vx(sheet,n,r/f); p[r,int((c-9)*f):int((c+9)*f)]*=max(0.,1-(r/f-tail+7)/7)
    return p,f,rx
def vagis(K,poza,h,rot=0.,X=None,w=RW,A=0.,galas=None,lag=0.,flip=False,pries=None,nuo=None,k=KF):
    """jis ant virvės: h – viršutinio kumščio vieta; galas – virvės ilgis po tuo kumščiu (None: už kadro); lag – kiek galas atsilieka į šoną"""
    sheet,n=poza; ry,top,tail,_=PZ[poza]; p,f,rx=_be(sheet,n); s=-1 if flip else 1
    Z=lambda px,py:tuple(np.add(h,sukis((px-rx)*s*k,(py-ry)*k,rot))); b,e=Z(vx(sheet,n,tail),tail),Z(vx(sheet,n,tail-16),tail-16); a=Z(vx(sheet,n,tail-14),tail-14); d=math.hypot(b[0]-e[0],b[1]-e[1]); L=max(20,(galas or 500)-(tail-ry)*k); g=(b[0]-2+lag,b[1]+L)
    P=[a]+bez(b,((b[0]+(b[0]-e[0])/d*18,b[1]+(b[1]-e[1])/d*18),(b[0]-5+lag*.35,b[1]+L*.38),(b[0]-3+lag*.6,b[1]+L*.58)),((b[0]-1+lag*.8,b[1]+L*.76),(b[0]+1+lag,b[1]+L*.90),g)); K.paint(lambda c:(virve(c,P,sukt=s),kutas(c,*g,0,8)))
    if pries: pries()
    if X is not None: v=virves_taskai(X,Z(rx,top+5),A,nuo); K.paint(lambda c:virve(c,v,w)); rysys(K,X); LOG["h"]=h; LOG["X"]=X; LOG["v"]=float(sum(math.hypot(x1-x0,y1-y0) for (x0,y0),(x1,y1) in zip(v,v[1:]))); LOG["g"]=float((tail-ry)*k+L) if galas else None
    return K.stick((p,f),k,rx,ry,*h,rot,flip)
def burna(K,sp,a,rot,px,t,W,k=KP,col=(.995,.855,.645)):
    """jos burna per repliką: brūkšnys virsta ovalu ir atgal (jos lape burna yra brūkšnys). W – garsumas laike"""
    v=W(t)
    if v<.16: return K
    u,w=sukis((px[0]-sp[0])*k,(px[1]-sp[1])*k,rot); x,y=a[0]+u,a[1]+w
    def f(c): c.translate(x,y); c.rotate(-math.radians(rot)); c.rectangle(-11.5*k/.552,-2.8*k/.552,23*k/.552,5.6*k/.552); c.set_source_rgb(*col); c.fill(); c.scale(k/.552,k/.552); c.save(); c.scale(4.2+1.6*(1-v),1.3+2.7*v); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.10,.05,.06); c.fill(); (c.save(),c.translate(0,1.1*v+.5),c.scale(2.4,1.1*v),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(.72,.30,.30),c.fill()) if v>.5 else None
    return K.paint(f)
def garsumas(path,t0):
    import soundfile as sf; a,sr=sf.read(path); w=int(sr*.066); e=np.array([np.sqrt((a[i:i+w]**2).mean()) for i in range(0,len(a),w)]); e/=e.max()
    return lambda t:float(e[int((t-t0)/.066)]) if 0<=t-t0<len(e)*.066 else 0.
V1,V2=garsumas(ME3+"balsai/one_sip.wav",.08),garsumas(ME3+"balsai/okay.wav",13.85)
GALVA=(344.5,257.5)                                            # jos plaukų viršus 7 kadre: čia puodelis nutupia
def puod_ore(K,t):
    """nuo smūgio (7,66) pro jos veido kairę aukštyn, žemyn ant galvos (8,24, trinkt), stovi, o su kitu stalo trūktelėjimu (8,96) nuslysta ant stalo (9,20)"""
    if t<7.66: return None
    x1,y1=GALVA
    if t<8.24:
        u=t-7.66; up=.386; y=343-109*(1-(1-u/up)**2) if u<up else 234+(y1-234)*((u-up)/.194)**2; x=281-5*cl(u/.2)+(x1-276)*es((u-.20)/.36); r=-14*math.sin(math.pi*cl(u/.58))+3*cl(u/.58)
    elif t<8.96: n=int(round((t-8.24)*30)); x,y,r=x1,y1+(2.2 if n==0 else -1.6 if n==1 else 0),(7 if n==0 else 0 if n==1 else 3)
    elif t<9.20: u=(t-8.96)/.24; x,y,r=mix(x1,CUP1,cl(u/.55)),mix(y1,331,u**1.8),3+20*math.sin(math.pi*u)
    else: u=(t-9.20)/.18; x,y,r=CUP1,331-(5*4*u*(1-u) if u<1 else 0),0
    return x,y,r
# ================================================================ planai
def s1(t):
    """kabliukas: virvė įsitempia, stalas pabėga"""
    u=(t-.42)/.20; X=mix(226,213,ei(u)); v=t-.62; K=fonas(4.4,154,104); a=(281.,305.); sp=(14.5,(305-212)/KP); tilt=0 if u<0 else 7*cl(u) if v<0 else 7+10*math.exp(-v*7)*math.cos(v*22)*(1 if v<.5 else .0)+2
    P(K,pam3L(),*a,*sp,rot=4,clip=GLASS); burna(K,sp,a,4,(146.5,120.8),t,V1); stalviete(K,X,X+CUP0,rot=-tilt if v<0 else tilt*.8); P(K,pam3L(),*a,*sp,rot=4,clip=(270,300,331,376)); rem(K)
    P0=virves_taskai(X,(163.2,560),A=7*(1-cl((t-.30)/.10))+(2.2*math.cos((t-.40)*40)*math.exp(-(t-.40)*9) if t>.40 else 0)); K.paint(lambda c:virve(c,P0)); rysys(K,X); LOG.update(h=(163.2,560),X=X,v=None,g=None)
    if 0<=v<.56: pliupsnis(K,X+46-5*v,313-16*v+150*v*v*.6,-42+60*v,.45+.35*cl(v/.10)) if v<.40 else None
    if 0<u<1.6: bruksniai(K,[(X+64,y,X+64+l,y) for y,l in ((338,11),(343,18))],1.5,(1,.90,.70))
    if 0<=v<.14: spinduliai(K,212,338,8,17,2.5,4.3,5,2.)
    return burbulas(K,"One sip.",352,462,338,150,(700,735),80) if t<1.22 else K
@once
def fk2():
    p,f=fkp(S2+"fk_2.png"); p=p[:,::-1].copy(); q=p[...,:3]; a=p[...,3]; m=np.minimum(q[...,0],q[...,2])-q[...,1]; near=cv2.dilate((a<.1).astype(np.uint8),np.ones((11,11),np.uint8))>0; ex=np.where(near&(m>3*a),m-3*a,0); q[...,0]-=ex; q[...,2]-=ex; return p,f
def s2(t):
    """krepšys ant palangės; jis pasidžiaugia; paima virvę ir pakimba visu svoriu: stalas trinkteli į langą"""
    K=fonas(*K2); u=t-1.5; hang=t>=2.56; v=t-2.70; tilt=0 if v<0 else 8*math.exp(-v*6)*math.cos(v*24); stalviete(K,213,213+CUP0,rot=tilt); rem(K)
    if not hang:
        y=-9*(1-ei(u/.14)) if u<.14 else 0; nz=[(163.2,468)]; Z=virves_taskai(213,(163.2,470)); K.paint(lambda c:virve(c,Z)); rysys(K,213); K.paint(lambda c:virve(c,bez((163.2,468),((162.8,520),(166,560),(150,581.5)),((136,583),(121,579),(117.4,592)),((115.5,640),(119,760),(117,930))))); K.paint(lambda c:palange(c,1)); LOG.update(h=(163.2,470),X=213,v=None,g=None)
        if t<1.98: K.stick(deda(),.50,6,6+335.5,119,586.5+y)
        else: bag(K); K.stick(fk2(),.47,6+95,6+386,131,587.5-(2.5 if 1.98<=t<2.06 else 0))
        if .14<=u<.30: bruksniai(K,[(214,577,222,573),(215,584,224,584),(108,577,100,573)],2.2)
    else:
        w=t-2.56; y=447+30*ei(w/.14) if w<.14 else 477+6*math.exp(-v*6)*math.sin(v*22); bag(K); vagis(K,("virve",16),(132+(3 if w<.14 else 0),y),-13,213,A=6*(1-cl(w/.14)),lag=-5*math.sin(v*9)*math.exp(-v*3) if v>0 else 0)
        if 0<=v<.16: bangos(K,[(213+x,yy,213+x+l,yy) for x,yy,l in ((62,339,12),(62,344.5,19))]); spinduliai(K,166,358,7,14,-3.0,-1.2,4,1.8)
    return burbulas(K,"Perfetto.",590,322,420,155,(440,540) if t<1.98 else (264,492),84,"l") if 1.62<=t<2.56 else K
def traukimas(K,X,rot,t=None,tilt=0):
    traukia(K,X,rot,puod=None); puodelis(K,X+60,343,tilt); return rem(K)
def s3(t):
    """pirmas traukimas: 11 taškų stalo, 11 taškų jo; batai nukrinta atgal"""
    K=fonas(3.25,62,150); bag(K); p=es((t-3.42)/.20); r=ei((t-3.86)/.12); X=213+11*(p-r); q=t-3.98; rot=20-4*p+3*r; traukimas(K,X,rot,tilt=-4*math.sin(math.pi*cl((t-3.42)/.24)))
    h=(mix(131.5,135,(X-213)/11),478-11*(X-213)/11+(3*math.exp(-q*8)*math.cos(q*24) if q>0 else 0)); po=("virve",16) if t<3.48 else ("virve",14); vagis(K,po,h,-13,X,A=0 if t<3.98 else 1.5*math.exp(-q*8),lag=3*p-5*r)
    if 3.44<=t<3.68: bangos(K,[(X-3,y,X-3-l,y) for y,l in ((343,5),(349,8),(355,5))],1.7)
    if 3.56<=t<3.86: bruksniai(K,[(a,588,a,595) for a in (97,105,113)],1.7)
    if 0<=q<.14: bruksniai(K,[(92,592,84,596),(128,592,136,590),(110,597,110,604)],1.7)
    return K
def s4(t):
    """antras: patraukia stipriau, jis netenka atramos; jo svoris grąžina stalą, tas atsitrenkia į lango šoną ir sustoja kaip įbestas; jis slysta žemyn"""
    K=fonas(2.88,20,148); bag(K); p=es((t-4.24)/.22); r=ei((t-4.56)/.16); v=t-4.72; X=213+23*(p-r); rot=17-13*p+(-2*math.exp(-v*9)*math.cos(v*30) if v>0 else 0); traukimas(K,X,rot,tilt=(-7*p*(1-r) if v<0 else 9*math.exp(-v*7)*math.cos(v*25)))
    if v<0: y=477-23*(p-r)
    else: y=477+125*(v/.52)**1.5
    if y<546: vagis(K,("virve",14) ,(132+4*(p-r)-17*cl((y-477)/70),y),-13,X,w=mix(RW,3.2,cl((y-477)/100)),lag=5*(p-r)-5*cl(v/.1))
    else: y-=68; x=mix(121,118,cl((y-478)/103)); vagis(K,("virve_sonas",10),(x,y),-4,X,w=3.,lag=-6,galas=mix(400,248,cl((y-478)/120)))
    if v>.10: hd=(477+125*(v/.52)**1.5)-(74 if (v/.52)**1.5*125<69 else 84); bruksniai(K,[(a,hd-g,a+.15*l,hd-g-l) for a,g,l in ((98,0,34),(112,12,24),(84,-12,30))],2.2)
    if 4.26<=t<4.50: bangos(K,[(X-3,y_,X-3-l,y_) for y_,l in ((343,11),(349,18),(355,12))],1.9)
    if 0<=v<.16: spinduliai(K,211,340,9,21,2.4,4.4,6,2.6)
    return K
K5_=(3.1,37,490)
def s5(t):
    """žemiausias taškas: virvė plona, tiesi, suvirpa du kartus; jis pakelia akis. Vale neša puodelį prie lūpų, GURKŠT – ir virvė atšoka"""
    K=fonas(*K5_,lit=(2,)); bag(K); g=t-6.86; z=vale("D",14) if t<6.46 or t>=7.30 else vale("E",12) if t<6.62 or t>=7.20 else None
    if z: vale_langas(K,z)
    else: K.stick(naujas("vale_geria"),KG,623,0,CX[0]+85,655-(1.2 if 0<=g<.10 else 0),clip=(CX[0]+4,RY[2]+4,CX[0]+WW-5,b_(2)-4))
    v=t-5.68
    if g<0:
        y=600+62*(1-(1-cl((t-5.5)/.18))**2) if v<0 else 655+9*math.exp(-v*5)*math.cos(v*16); A=0 if v<0 else 5.5*math.cos(v*31)*math.exp(-v*6); po=("virve_sonas",10) if v<0 else ("virve_sonas",8) if t<6.06 else ("krenta",1); y+=0 if v<0 else 35 if po[1]==8 else 17
        vagis(K,po,(117.2,y),0,213,w=mix(3.0,2.3,cl((t-5.5)/.2)),A=A,galas=248,lag=-4*math.exp(-max(v,0)*3)*math.cos(max(v,0)*9))
        if 0<=v<.22: bruksniai(K,[(117.2+s*d,y_,117.2+s*(d+7),y_) for s in (-1,1) for y_,d in ((604,9),(618,11),(632,9))],1.8)
    elif g<.20:
        y=690-1900*g-9000*g*g; h=(117.2,y); vagis(K,("virve_sonas",8),h,0,213,w=4.6,galas=248,lag=6)
        bruksniai(K,[(x,y+150+d,x,y+150+d+l) for x,d,l in ((92,40,90),(106,70,120),(132,55,100))],2.4)
    elif g<.34: bruksniai(K,[(x,a,x,a+l*(1-(g-.2)/.14)) for x,a,l in ((92,520,80),(106,560,110),(132,540,90))],2.2)
    if 0<=g<.22: bruksniai(K,[(318+15*math.cos(a),560+12*math.sin(a),318+24*math.cos(a),560+19*math.sin(a)) for a in (-.5,0,.5)],1.8,(1,.95,.8)) if 0 else None
    LOG.setdefault("h",None); return K
def s7(t):
    """trečias: visu kūnu. Jis atsitrenkia galva į jos palangės apačią; nuo to paties smūgio pašoka puodelis"""
    K=fonas(3.5,92,166); X=mix(213,262,eo((t-7.5)/.14)); f=pam5(); q=t-7.66; a=(X+11,339); R=-5+(1.5 if 0<=q<.07 else .9 if .57<q<.64 else 0); P(K,f,*a,64,190,rot=R,clip=(213,203,393,326)); stalviete(K,X,None); P(K,pagal(f,RANKOS7),*a,64,190,rot=R,clip=(213,324.5,393,376)); rem(K)
    c=puod_ore(K,t)
    if c is None: puodelis(K,mix(273,281,cl((t-7.5)/.14)),343,-6)                    # stalas ištrauktas iš po jo: puodelis atsilieka, lieka prie krašto
    else:
        z=(q-.04)*1.72                                       # kava viena parabole: iš puodelio aukštyn ir žemyn į tarpą tarp lango ir stalo; iki 8,2 s jos nebėra
        if 0<z<.84: o=K.im.copy(); pliupsnis(K,268-52*z+10*z*z,268-190*z+395*z*z,-130-115*cl((z-.1)/.5),.5+.45*cl(z/.18)); e=int((376-K.y0)*K.S); K.im[e:]=o[e:]
        puodelis(K,*c[:2],c[2],q<.30)
    if 0<=q<.10: bangos(K,[(c[0]+d,c[1]+6,c[0]+d*1.2,c[1]+15) for d in (-9,0,9)],1.6)
    if .57<q<.70: bangos(K,[(c[0]+s*a,c[1]+b,c[0]+s*(a+7),c[1]+b+d) for s,a,b,d in ((-1,20,-2,-1),(-1,18,-9,-5),(1,29,-2,-1),(1,27,-9,-5))],1.7)
    y=640-243*cl((t-7.5)/.16)**.8 if q<0 else 397+(5*math.exp(-q*6)*(1-math.cos(q*20)) if q<.9 else 0); po=("virve_sonas",9) if 0<=q<.16 else ("virve_sonas",8)
    vagis(K,po,(165.,y),0,X,w=mix(3.4,RW,cl(q/.2)),galas=248,lag=5 if q<0 else 5*math.exp(-q*4)*math.cos(q*10),flip=True,pries=lambda:bag(K)); K.paint(lambda c_:palange(c_,0)); v=virves_taskai(X,(165.,min(y,397)) if q>=0 else (165.,y)); K.paint(lambda c_:(c_.rectangle(150,340,70,26),c_.clip(),virve(c_,v)))
    if 0<=q<.30:
        g=7*cl(q/.10); bruksniai(K,[(x_+s*g,y_+g*e,x_+s*(g+l),y_+(g+l)*e) for x_,y_,s,e,l in ((157,379,-1,.12,11),(159,386,-1,.7,10),(218,379,1,.12,11),(217,386,1,.7,10))],2.8,(.99,.95,.80))
    if q<0: bruksniai(K,[(a_,y+96,a_,y+96+l) for a_,l in ((146,60),(166,80),(184,55))],2.4)
    if -.16<=q<.10: bangos(K,[(X-3,y_,X-3-l,y_) for y_,l in ((343,16),(349,27),(355,17))],2.)
    return K
def s8(t):
    """rankos paslysta: stalas lekia atgal ir nusitempia ją; jis krinta; puodelis nutupia tuščias"""
    K=fonas(2.78,7,196); u=(t-8.96)/.16; X=mix(262,209,ei(u)); v=t-9.12; bag(K); W=(205,203,393,376); sm=1.6*math.exp(-v*9)*math.cos(v*30) if v>0 else 0
    if u<.6:                                                 # pirma ją patraukia kartu su stalu, puodelis lieka vietoje ir nuslysta
        f=pam5(); a=(X+11,339); P(K,f,*a,64,190,rot=-5,clip=(213,203,393,326)); stalviete(K,X,None); P(K,pagal(f,RANKOS7),*a,64,190,rot=-5,clip=(213,324.5,393,376))
    else:
        f=pam3L(); a=(X+28,337); R=-25+sm; P(K,f,*a,31,200,rot=R,clip=(213,203,393,326)); K.stick(stalas(),K5,1.5,0,X,RY[0]+(790-322)*K5,clip=W); K.paint(lambda c:(c.rectangle(205,203,188,173.5),c.clip(),mazgas(c,X))); P(K,pam8(),*a,31,200,rot=R,clip=(213,203,393,376))
    c=puod_ore(K,t); puodelis(K,*c,False); rem(K); d=t-9.20
    if 0<=d<.18: bangos(K,[(374+e,299-abs(e)*.1,374+e*1.25,291) for e in (-9,0,9)],1.7)
    if 0<u<1.5: bangos(K,[(300,y,300+l,y) for y,l in ((352,46),(357,30))],1.7)
    if 0<=v<.18: spinduliai(K,206,338,12,24,2.5,4.6,7,2.6)
    w=t-8.96
    if w<=0: vagis(K,("virve_sonas",8),(165.,397),0,X,galas=248,flip=True)
    else: z=w/.26; y=397+103*ei(z) if z<1 else 500+9*math.exp(-(w-.26)*5)*math.sin((w-.26)*17); x=165-63*cl(z)**1.5+(4*math.sin((w-.26)*5)*math.exp(-(w-.26)*1.4) if z>1 else 0); vagis(K,("virve_sonas",6),(x,y),-17*cl(z),X,w=mix(RW,3.2,cl(z)),galas=248,lag=-8*cl(z)*(1 if z<1.6 else math.exp(-(w-.42)*3)))
    if 0<w<.30: bruksniai(K,[(x-54+e,y-16-g,x-54+e,y-16-g-l) for e,g,l in ((0,0,34),(22,12,44))],2.3)
    return K
K9=(4.4,158,145)
def s9(t,X=216):
    """virvė trūkteli, ji pasilenkia ir pamato mazgą; pažiūri, kur ji eina"""
    K=fonas(*K9); u=t-10.62; A=4.5*math.exp(-u*7)*math.cos(u*34) if u>0 else 0
    e=es((t-10.66)/.24); q=t-10.90; w=es((t-11.38)/.22)
    if t<10.62: z=cl((t-10.3)/.22); po,a,r=4,(318-10*z,324+58*(1-eo(z))),-9*(1-eo(z))          # pakyla nuo stalo
    elif t<11.38: po,a,r=13,(304-42*e,324),9*e+(2.2*math.exp(-q*9)*math.cos(q*26) if q>0 else 0)
    else: po,a,r=15,(291-18*w,324),-2+9*w
    P(K,pam(po),*a,138,236,rot=r,clip=(213,203,393,376)); stalviete(K,X,CUP1,cy=331,pilnas=False); rem(K); P0=virves_taskai(X,(157,600),A); K.paint(lambda c:virve(c,P0)); rysys(K,X); LOG.update(h=(157,600),X=X,v=None,g=None)
    if 0<u<.16 or 10.84<=t<11.20: bangos(K,[(226+14*math.cos(v),370+13*math.sin(v),226+25*math.cos(v),370+21*math.sin(v)) for v in (.75,1.2,1.65,2.1,2.55)],2.)
    return K
def s10(t):
    """Basta! Šis kadras nekeistas; prieš žodį jis dar laikosi abiem rankom ir pakelia akis"""
    if t>=11.94:
        u=t-11.94; r=-13+(5*(1-eo(u/.12)) if u<.12 else 0); K=k10(rot=r,fonas_=lambda:fonas(3.7,24,152),bub=t<12.78); LOG.update(h=(131,438),X=216,v=85.,g=249.); return K
    K=fonas(3.7,24,152); bag(K); P(K,pam(15),273,324,138,236,rot=7,clip=(213,203,393,376)); stalviete(K,216,None); rem(K); w=es((t-11.7)/.24); return vagis(K,("virve",14),(118+6*w,536-36*w),-13,216,lag=-4*w)
@once
def pam10v():
    """poza 10: ramiu veidu abiem rankom kelia virvę. Jos virvė prieš kumščius nuimta, tarp rankų palikta; iki mazgo ir pro langą eina mūsų virvė"""
    p,f=pam(10); p=p.copy(); m=np.zeros(p.shape[:2],np.float32)
    for P_ in ([(20,166),(40,172),(44.5,176),(43.4,184),(46,190),(60,276),(20,276)],[(166,240),(171.5,236.5),(178.5,231.5),(182,234),(188,276),(170,276)]): cv2.fillPoly(m,[np.int32([(x*f,y*f) for x,y in P_])],1.)
    return p*(1-cv2.GaussianBlur(m,(0,0),.9))[...,None],f
RANKOS10=([(40,158),(58,156),(78,172),(150,206),(190,204),(194,218),(181,229),(173,239),(160,240),(148,232),(143,222.5),(118,221),(100,213),(72,198),(44,186)],)
def s10b(t,X=216):
    """suima virvę prie mazgo ir ramiai pakelia"""
    K=fonas(*K9)
    if t<13.06:
        P(K,pam(13),262,324,138,236,rot=9,clip=(213,203,393,376)); stalviete(K,X,CUP1,cy=331,pilnas=False); rem(K); P0=virves_taskai(X,(132,478)); K.paint(lambda c:virve(c,P0)); rysys(K,X); LOG.update(h=(132,478),X=X,v=None,g=None); return K
    up=es((t-13.14)/.26); dy=17*(1-up); a=(276.,324+dy); sp=(138,232); Z=lambda u,v:(a[0]+(u-sp[0])*KP,a[1]+(v-sp[1])*KP); f=pam10v(); P(K,f,*a,*sp,clip=(213,203,393,326)); stalviete(K,X,CUP1,cy=331,pilnas=False); P(K,pagal(f,RANKOS10),*a,*sp,clip=(213,203,393,376)); rem(K)
    r=Z(172,234); l=Z(45,182); k_=KNOT(X); Q=bez(k_,((k_[0]-12,k_[1]-10),(k_[0]-8,344),(k_[0]+16,340)),((r[0]-26,341),(r[0]-2,r[1]+16),(r[0]-1,r[1]-1))); O=[l]+luzis(l,EDGE,(132,478))+[(132,478)]; K.paint(lambda c:(virve(c,Q),virve(c,O))); P(K,pagal(f,([(42,160),(60,158),(76,178),(74,196),(50,190),(43.6,178)],[(146,208),(190,204),(193,218),(181,229),(173,238.5),(160,240),(148,231)])),*a,*sp); rysys(K,X); LOG.update(h=l,X=X,v=None,g=None); return K
_gd={}
def gdk(t):
    n=int(round(t*30))
    if n not in _gd: _gd[n]=gd(n/30).im
    K=Kadras(1,0,0); K.im=_gd[n].copy(); return K
def s11(t):
    if t>=T["snip"]: return gdk(.46+1/30+t-T["snip"])
    K=gdk(0.); v=V2(t)
    if v>=.16:
        def f(c): c.translate(567,886); c.rectangle(-66,-17,132,34); c.set_source_rgb(.996,.855,.655); c.fill(); c.save(); c.scale(34+12*(1-v),9+21*v); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.10,.05,.06); c.fill(); v>.5 and (c.translate(0,7*v+4),c.scale(19,8*v),c.arc(0,0,1,0,7),c.set_source_rgb(.72,.30,.30),c.fill())
        K.paint(f,False)
    LOG.update(h=(0,0),X=216,v=None,g=None); return burbulas(K,"Okay.",40,470,262,140,(318,868),80) if 13.85<=t<14.72 else K
@once
def pam2b():
    """Pam_kerpa_2b su suvertomis žirklėmis, be laisvo galo"""
    s=cv2.imread(S4+"Pam_kerpa_2b.png").astype(np.float32)[:,870:1400]; m=np.minimum(s[...,0],s[...,2])-s[...,1]; al=1-np.clip((m-105)/110,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((5,5),np.uint8)),(0,0),.7); w=np.zeros(al.shape,np.float32); cv2.fillPoly(w,[np.int32([(1308-870,672),(1318-870,669),(1324.6-870,661),(1328.6-870,652),(1331-870,643),(530,643),(530,760),(438,760)])],1.); al*=1-w; return np.dstack([s*al[...,None],al]).astype(np.float32),1.
def s13(t):
    """sustingęs ore žiūri į nukirptą galą; tada krinta"""
    K=fonas(3.25,57,144); bag(K); P(K,pam2b(),310,218,275,160,k=.215,clip=(213,203,393,326)); stalviete(K,216,CUP1,cy=331,pilnas=False,scis=False); rem(K); fx,fy=310+(452-275)*.215,218+(664-160)*.215; k_=KNOT(216); K.paint(lambda c:virve(c,bez((fx,fy-2),((fx+5,fy+9),(fx-10,343),(fx-40,344)),((270,345),(k_[0]-14,340),(k_[0]-7,356)),((k_[0]-5,362),(k_[0]-2,366),k_)))); P(K,pagal(pam2b(),([(392,590),(452,590),(464,612),(462.6,640),(459,652),(455,661.5),(448,670),(436,674),(392,674)],)),310,218,275,160,k=.215); rysys(K,216)
    u=t-15.6; y=318 if u<0 else 318+4600*u*u+300*u; r=0 if u<0 else -26*cl(u/.28); p,f=fil("krenta",2); p=p.copy(); p[:int(98*f)]=0; c0=np.where(cell("krenta",2)[100:112,:,3].mean(0)>.4)[0].mean(); K.stick((p,f),.43,c0,98,112,y-(3 if 0<=t-15.0<.06 else 0),r); LOG.update(h=(112,y),X=216,v=None,g=None)
    if u>.03: bruksniai(K,[(x,y-10-d,x,y-10-d-l) for x,d,l in ((78,0,90),(100,40,130),(126,16,100))],2.4)
    return K
def mirksnis(K,t,a,sp=(138,232)):
    """vienas lėtas mirksnis: voko kraštas nusileidžia ir pakyla; visa kita nejuda"""
    v=at([(0,0),(17.73,.45),(17.80,1),(17.96,.5),(18.06,0)],t)[1]
    if not v: return K
    def f(c):
        c.translate(a[0]-sp[0]*KP,a[1]-sp[1]*KP); c.scale(KP,KP)
        for ex in (120.1,156.3): c.save(); c.rectangle(ex-13,80.0,26,14.); c.clip(); c.new_path(); c.arc(ex,85.1,10.3,0,7); c.clip(); y=80.5+10.6*v; c.rectangle(ex-13,76,26,y-76); c.set_source_rgb(.985,.845,.635); c.fill(); c.move_to(ex-13,y); c.line_to(ex+13,y); c.set_source_rgb(.10,.055,.07); c.set_line_width(2.6); c.stroke(); c.restore()
    return K.paint(f)
K14=(5.85,211,146)
def s14(t):
    """ramiai apverčia puodelį; 17,3 nukrinta vienas lašas; žiūri į mus"""
    K=fonas(*K14); n=8 if t<16.44 else 16; lift=-46*(1-eo((t-15.9)/.24)) if t<16.3 else 3*es((t-16.36)/.06) if t<16.44 else -13+16*es((t-16.44)/.12)-3*es((t-16.58)/.10); P(K,pam(n),312,324-lift,138,232,clip=(213,203,393,376)); stalviete(K,216,None); mirksnis(K,t,(312,324-lift)); R=bez((225,366),((216,362),(216,350),(224,345)),((229,342),(236,345),(245,342))); K.paint(lambda c:(kutas(c,*R[-1],8,-1.5),virve(c,R))); rysys(K,216); rem(K); LOG.update(h=(245,342),X=216,v=None,g=None); x=312+(86-138)*KP; y0=324+(226-232)*KP
    if 16.9<=t<17.3: lasai(K,[(x,y0+1.5,.6+2.6*es((t-16.9)/.4),0)])
    elif 17.3<=t<17.48: u=t-17.3; y=y0+2+780*u*u; lasai(K,[(x,min(y,338),3.2,0)]) if y<338 else None
    if t>=17.3+math.sqrt(16/780.): K.paint(lambda c:(c.save(),c.translate(x,339),c.scale(5.2,1.7),c.arc(0,0,1,0,7),c.restore(),fill(c,(.33,.18,.10),1.1)))
    if 0<=t-17.3-math.sqrt(16/780.)<.10: bangos(K,[(x+s*7,336,x+s*11,332) for s in (-1,1)],1.2,(.50,.30,.18))
    return K
PL=[(0,s1),(T["b"],s2),(T["c"],s3),(T["d"],s4),(T["e"],s5),(T["f"],s7),(T["g"],s8),(T["h"],s9),(T["i"],s10),(T["j"],s10b),(T["k"],s11),(T["m"],s13),(T["n"],s14)]
GREITA=[(.40,.72),(1.5,1.66),(2.54,2.84),(3.40,3.62),(3.84,4.06),(4.24,4.50),(4.54,5.02),(5.5,6.0),(6.84,7.22),(7.5,8.34),(8.90,9.40),(10.3,10.54),(10.60,11.10),(11.36,11.62),(11.7,12.6),(13.06,13.10),(14.8,15.0),(15.58,16.16),(16.36,16.70),(17.28,17.52),(17.70,18.10)]   # čia kas kadrą, kitur kas antrą
def kadras(n):
    t=n/FPS
    if not any(a<=t<b for a,b in GREITA):
        m=n-n%2; c=max([int(round(x*FPS)) for x in CUTS if x<=t+1e-6]); n=max(m,c)
    return n
def frame(n): LOG.clear(); t=n/FPS+1e-4; return at(PL,t)[1](t).out()
if __name__=="__main__" and AF:
    if AF[0].endswith(".png"):
        L=[]
        for x in AF[1].split(","): a=cv2.resize(frame(kadras(int(round(float(x)*FPS)))),(324,576),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,568),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%8 if len(L)>8 else 0); q=8 if len(L)>8 else len(L); cv2.imwrite(AF[0],np.vstack([np.hstack(L[i:i+q]) for i in range(0,len(L),q)]))
    else:
        a,z=(int(x) for x in AF[1].split("-")); R=[]; last=None
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",AF[0]],stdin=subprocess.PIPE)
        for n in range(a,z):
            q=kadras(n)
            if last is None or last[0]!=q: last=(q,cv2.resize(frame(q),(540,960),interpolation=cv2.INTER_AREA).tobytes())
            R.append([n,dict(LOG)]); p.stdin.write(last[1])
        p.stdin.close(); p.wait(); json.dump(R,open(AF[0]+".json","w"))
