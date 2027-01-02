"""One Sip, juodraštis v3.   . /tmp/cv/env.sh; python3 os6_film.py OUT.mkv a-b | LAPAS.png t,t,t
Penki vaizdai, kiekvienas visada ta pati vieta ir mastelis: A jie abu, B Vale, C mazgas, D Pam pabaiga, E kirpimas. Kamera plane stovi.
Virvė viena, ilgis LT nuo mazgo iki galo: ties kumščiu ji tik pasidalina į įtemptą viršų ir laisvą apačią."""
import sys; AF6=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v6")
import os6_pagr as P0_; from os6_pagr import *
A_,B_,C_,D_=(3.1,56,156),(3.1,56,430),(4.4,158,145),(7.4,236,166); END=17.9
T=dict(a=0.,b=5.05,c=6.95,d=9.1,e=10.2,f=11.25,g=11.95,h=13.3,i=14.55); CUTS=sorted(T.values()); KNOCK,LAND,SLIP=7.11,7.75,8.36
ilg=lambda P:float(sum(math.hypot(x1-x0,y1-y0) for (x0,y0),(x1,y1) in zip(P,P[1:])))
LT=ilg(virves_taskai(213,(117.2,590)))+166.                                # žemiausioje vietoje galas baigiasi ties jo batais: toliau virvės nėra
PZ2={("virve",10):(90,70,452,314,312),("virve",11):(137,117,384,314,301),("virve",7):(120,99,418,309,308),("virve",6):(112,91,420,307,308),("virve",12):(236,81.6,472,303+5,None),("virve",13):(236,81.6,472,308,None),("virve",14):(236,81.6,472,308,None),("virve",15):(236,81.6,472,308,None),("virve",16):(236,81.6,472,308,None),("virve_sonas",8):(150,147,448,324,None),("virve_sonas",9):(180,173,452,329,None),("krenta",2):(112,98,458,None,None)}
@once
def asis2(sheet,n,v0):
    """apatinės pieštos virvės ašis nuo eilutės, kur ji išlenda iš po kojų"""
    a=cell(sheet,n)[...,3]; d={}; v=v0
    for y in range(int(PZ2[(sheet,n)][2])-16,a.shape[0]):
        e=np.diff(np.r_[0,(a[y]>.5).astype(int),0]); L=[(p+q)/2 for p,q in zip(np.where(e==1)[0],np.where(e==-1)[0]) if 8<=q-p<=17 and abs((p+q)/2-v)<16]
        if L: v=min(L,key=lambda q:abs(q-v))
        d[y]=v
    return d
@once
def be2(sheet,n):
    ry,top,tail,rx,tx=PZ2[(sheet,n)]; p,f=fil(sheet,n); p=p.copy(); rx=rx or vx(sheet,n,top+4 if sheet=="krenta" else top-4); ax=asis2(sheet,n,tx or vx(sheet,n,tail))
    if sheet=="krenta": p[:int(top*f),int(262*f):]=0
    else: p[:int(top*f),int((rx-9)*f):int((rx+9)*f)]=0
    for r in range(int((tail-7)*f),p.shape[0]): c=ax[min(int(r/f),max(ax))]; p[r,int((c-9.5)*f):int((c+9.5)*f)]*=max(0.,1-(r/f-tail+7)/7)
    return p,f,rx,ax
def kabo(K,po,h,rot=0.,X=213.,w=RW,A=0.,lag=0.,st=0.,flip=False,drape=False,pries=None,below=None,kelmas=0,k=KF):
    """jis ant virvės: h – viršutinis kumštis. Virvės po juo visada tiek, kiek lieka iš LT; st – kiek viršus tuo metu ištemptas; below – po kirpimo; kelmas – kiek nukirptos virvės styro virš kumščio"""
    ry,top,tail,_,_=PZ2[po]; p,f,rx,ax=be2(*po); s=-1 if flip else 1; Z=lambda px,py:tuple(np.add(h,sukis((px-rx)*s*k,(py-ry)*k,rot))); v=virves_taskai(X,Z(rx,top+6),A) if below is None else None
    g=below if below is not None else LT+st-ilg(virves_taskai(X,h)); b,e,a=Z(ax[int(tail)],tail),Z(ax[int(tail)-14],tail-14),Z(ax[int(tail)-12],tail-12); d=math.hypot(b[0]-e[0],b[1]-e[1]) or 1; u=((b[0]-e[0])/d,(b[1]-e[1])/d); L=max(6.,g-math.hypot(b[0]-h[0],b[1]-h[1]))
    if drape: q=(118.,583.); m=ilg(bez(b,((b[0]+u[0]*16,b[1]+u[1]*16),(132,566),q))); P=[a]+bez(b,((b[0]+u[0]*16,b[1]+u[1]*16),(132,566),q),((115.5,590),(117+lag*.4,600),(117+lag*.6,583+max(20,(L-m)*.6))),((117+lag*.8,583+(L-m)*.75),(118+lag,583+(L-m)*.9),(117+lag,583+L-m)))
    else: P=[a]+bez(b,((b[0]+u[0]*L*.22,b[1]+u[1]*L*.22),(b[0]-3+lag*.4,b[1]+L*.45),(b[0]-2+lag*.6,b[1]+L*.6)),((b[0]-1+lag*.75,b[1]+L*.75),(b[0]+1+lag,b[1]+L*.88),(b[0]-1+lag,b[1]+L)))
    K.paint(lambda c:(kutas(c,*P[-1],0,8),virve(c,P,sukt=s)))
    if pries: pries()
    if v: K.paint(lambda c:virve(c,v,w)); rysys(K,X)
    if kelmas: q=Z(rx+3,ry-kelmas/k); K.paint(lambda c:(kutas(c,*q,1,-8),virve(c,bez(Z(rx,top+6),(Z(rx-1,top-6),Z(rx+5,ry-kelmas*.7/k),q))))) 
    LOG.update(h=tuple(map(float,h)),X=float(X),virsus=ilg(virves_taskai(X,h)) if v else None,galas=float(g),ybaig=float(P[-1][1]),st=float(st)); return K.stick((p,f),k,rx,ry,*h,rot,flip)
V=lambda n:("virve",n)
def sup(t,L):
    """švytuoklė: [(laikas, poza, kampas)] – kiekviena sveikas piešinys, vis mažesnis mostas; kampas tarp jų pereina sklandžiai"""
    i=max(j for j,q in enumerate(L) if t>=q[0]-1e-6); a=L[i]; b=L[min(i+1,len(L)-1)]; u=es((t-a[0])/max(.01,b[0]-a[0])) if b is not a else 0; return a[1],a[2]+(b[2]-a[2])*u
def lankas(R,q): return EDGE[0]-R*math.sin(math.radians(q)),EDGE[1]+R*math.cos(math.radians(q))      # kumštis ant lanko apie Pam palangės kraštą
def pam_ranka(K,X,cup,rot,t,pil=True):
    a=(281.,305.); sp=(14.5,(305-212)/KP); P(K,pam3L(),*a,*sp,rot=4,clip=GLASS); burna(K,sp,a,4,(146.5,120.8),t,V1); stalviete(K,X,cup,rot=rot,pilnas=pil); P(K,pam3L(),*a,*sp,rot=4,clip=(268,300,331,376)); rem(K)
def smugis(K): spinduliai(K,211,340,9,21,2.4,4.4,6,2.6)
def s1(t):
    """viename vaizde: jis pastato krepšį, pakimba -> virvė įsitempia -> stalas pabėga; du traukimai; slysta iki virvės galo"""
    K=fonas(*A_); X=mix(226,213,ei((t-.56)/.16)); v=t-.72; R0=112.
    if t<2.30:
        tl=0 if t<.56 else -7*cl((t-.56)/.16) if v<0 else 10*math.exp(-v*6)*math.cos(v*22)*(v<.7); pam_ranka(K,X,X+44,tl,t)
        if .0<v<.50: pliupsnis(K,X+50-6*v,313-26*v+120*v*v,-48+60*v,.5+.45*cl(v/.1)) if v<.42 else None
        if .58<t<.86: bangos(K,[(X+70,y,X+70+l,y) for y,l in ((338,11),(343,18))])
    else:
        p1,r1=es((t-2.52)/.18),ei((t-2.94)/.12); p2,r2=es((t-3.52)/.20),ei((t-3.86)/.14); X=213+11*(p1-r1)+23*(p2-r2); q=t-4.00; rot=17-4*(p1-r1)-13*p2+(-2*math.exp(-q*9)*math.cos(q*30) if q>0 else 0)+9*(1-es((t-2.30)/.10))
        traukia(K,X,rot,puod=None); puodelis(K,X+44,343,-5*(p1-r1)-7*(p2-r2)+(8*math.exp(-q*7)*math.cos(q*25) if q>0 else 0)); rem(K)
        if 2.54<=t<2.74 or 3.54<=t<3.80: bangos(K,[(X-3,y,X-3-l,y) for y,l in ((343,7),(349,12),(355,7))],1.8)
        if 0<=q<.16: smugis(K)
    if 0<=v<.15: smugis(K)
    if t<.40:
        K.paint(lambda c:virve(c,virves_taskai(X,(163.2,470)))); rysys(K,X); Q=bez((163.2,470),((162.8,520),(166,560),(150,581.5)),((136,583),(121,579),(117.4,592))); g=LT-ilg(virves_taskai(X,(163.2,470)))-ilg(Q); K.paint(lambda c:virve(c,Q+bez((117.4,592),((115.5,620),(119,660),(117,592+g))))); K.paint(lambda c:(palange(c,1),kutas(c,117,592+g,0,8))); K.stick(deda(),.50,6,6+335.5,119,586.5); LOG.update(h=(163.2,470),X=float(X),virsus=None,galas=None,ybaig=592+g,st=0.)
    else:
        bag(K)
        if t<2.50:
            po,q=sup(t,[(.40,V(13),22),(.56,V(14),17),(.74,V(12),11),(.92,V(16),19),(1.12,V(16),14),(1.30,V(15),17),(1.52,V(15),15.5),(1.80,V(15),16),(2.06,V(16),16),(2.3,V(16),16)]); R=R0-(X-213)-26*(1-ei((t-.40)/.16))
        elif t<3.60:
            po,q=sup(t,[(2.50,V(16),16),(2.62,V(14),15),(2.94,V(14),16),(3.06,V(10),21),(3.22,V(11),13),(3.38,V(14),17),(3.60,V(14),16)]); R=R0-(X-213)
        elif t<4.0: po,q=sup(t,[(3.60,V(6),13),(3.78,V(7),20),(3.92,V(10),17),(4.0,V(6),16)]); R=R0-(X-213)
        else:
            u=(t-4.0)/.80; po,q=sup(t,[(4.0,V(6),16),(4.14,V(7),15),(4.28,V(6),14),(4.42,V(7),13),(4.56,V(6),12.6),(4.70,V(7),12.3),(4.80,V(10),12.3)]); R=mix(R0,234,cl(u)**1.7)
        h=lankas(R,q); st=0
        if t>=4.0: h=(mix(h[0],117.2,cl((t-4.5)/.3)),h[1]); z=t-4.80; st=0 if z<0 else 9*(1-math.exp(-z*9)*math.cos(z*22)); h=(h[0],(h[1] if z<0 else 590)+st)
        w=mix(RW,2.6,cl((t-4.0)/.7)) if t>4 else RW
        front=po[1]>=12; kabo(K,po,h,-q*.8 if front else (15-q)*1.3,X,w=w,A=5*(1-cl((t-.40)/.16)) if t<.56 else 1.6*math.exp(-max(0,t-.56)*6)*math.cos(t*40) if t<1 else 0,lag=(q-15)*-1.6,st=st)
        if 4.12<t<4.80: bruksniai(K,[(h[0]+x,h[1]-22-g_,h[0]+x+.12*l,h[1]-22-g_-l) for x,g_,l in ((-34,6,28),(-20,14,20),(14,20,26))],2.2)
        if 2.66<=t<2.92: bruksniai(K,[(a,590,a,597) for a in (100,108,116)],1.7)
        if 4.80<=t<4.95: bruksniai(K,[(117.2+s*9,y,117.2+s*16,y) for s in (-1,1) for y in (540,554,568)],1.8)
    return burbulas(K,"One sip.",498,226,272,122,(872,352),64,"b") if t<1.14 else burbulas(K,"Perfetto.",590,880,400,150,tsk(K,147,438),80,"l") if 1.30<=t<2.24 else K
def s2(t):
    """virvės galas: jis išsisupa, kojos mataruoja; GURKŠT -> virvė atšoka. Kai jo nebėra, virvė tebekabo"""
    K=fonas(*B_,lit=(2,)); bag(K); g=t-6.20; z=vale("D",14) if t<5.72 or t>=6.78 else vale("E",12) if t<5.88 or t>=6.66 else None
    if z: vale_langas(K,z)
    else: K.stick(naujas("vale_geria"),KG,623,0,CX[0]+85,655-(1.2 if 0<=g<.10 else 0),clip=(CX[0]+4,RY[2]+4,CX[0]+WW-5,b_(2)-4))
    if g<0:
        po,q=sup(t,[(5.05,V(10),-3),(5.15,V(7),11),(5.33,V(10),-10),(5.52,V(11),9),(5.72,V(10),-6),(5.92,V(11),3),(6.10,V(10),0),(6.2,V(10),0)]); z=t-5.05; st=9+5*math.exp(-z*4)*math.cos(z*20); kabo(K,po,(117.2-q*.55,590+st),-q,213,w=2.5,A=3.5*math.cos(z*30)*math.exp(-z*5),lag=q*.9,st=st)
    else:
        X=mix(213,262,eo(g/.14)); y=599-1700*g-9000*g*g
        if y>380: kabo(K,V(6) if g<.07 else V(7),(117.2,y),-4,X,w=4.3,lag=5)
        else:
            e=117+4*math.exp(-g*4)*math.sin(g*22); yb=752-(X-213)+3*math.exp(-g*5)*math.cos(g*26); v=virves_taskai(X,(117.2,600)); K.paint(lambda c:(kutas(c,e,yb,0,8),virve(c,v+bez((117.2,600),((117,650),(119,700),(e,yb)))))); LOG.update(h=None,X=float(X),ybaig=yb,st=0.,virsus=None,galas=None)
        if g<.30: bruksniai(K,[(x,max(440,y+150+d),x,max(440,y+150+d)+l*(1-cl((g-.15)/.15))) for x,d,l in ((92,40,90),(132,55,100))],2.4)
    return K
def puod3(t):
    """vienas lankas: nuo stalo krašto aukštyn į kairę nuo jos veido, per viršų ir ant galvos"""
    x1,y1=GALVA
    if t<LAND: u=(t-KNOCK)/(LAND-KNOCK); y=343+(y1-343)*u-4*52*u*(1-u); x=276+(x1-276)*u**1.9-9*math.sin(math.pi*u); return x,y,-22*math.sin(math.pi*u)+3*u
    n=int(round((t-LAND)*30))
    if t<SLIP+.05: return x1,y1+(2.2 if n==0 else -1.6 if n==1 else 0),(7 if n==0 else 0 if n==1 else 3)
    u=(t-SLIP-.05)/.36
    if u<.30: w=u/.30; return x1+15*w,y1+2.5*w*w,3+20*w                        # parvirsta per viršugalvio kraštą
    if u<1: w=(u-.30)/.70; return x1+15+(CUP1-x1-15)*w,y1+2.5+(331-y1-2.5)*(w*.35+.65*w*w),23*(1-w)
    w=(t-SLIP-.41)/.20; return CUP1,331-(6*4*w*(1-w) if w<1 else 0),0
def s3(t):
    """trečias traukimas: galva į palangės apačią -> puodelis lanku ant galvos; paslysta: stalas atgal, jis žemyn, puodelis nukrinta ant stalo"""
    K=fonas(*A_); q=t-KNOCK; s=t-SLIP; X=mix(213,262,eo((t-6.95)/.14)) if s<0 else mix(262,209,ei(s/.16)); bag_=lambda:bag(K)
    if s<.10: f=pam5(); a=(X+11,339); R=-5+(1.5 if 0<=q<.07 else .9 if 0<=t-LAND<.07 else 0); P(K,f,*a,64,190,rot=R,clip=(213,203,393,326)); stalviete(K,X,None); P(K,pagal(f,RANKOS7),*a,64,190,rot=R,clip=(213,324.5,393,376))
    else:
        v=s-.16; f=pam3L(); a=(X+28,337); R=-25+(1.6*math.exp(-v*9)*math.cos(v*30) if v>0 else 0); W=(205,203,393,376); P(K,f,*a,31,200,rot=R,clip=(213,203,393,326)); K.stick(stalas(),K5,1.5,0,X,RY[0]+(790-322)*K5,clip=W); K.paint(lambda c:(c.rectangle(205,203,188,173.5),c.clip(),mazgas(c,X))); P(K,pam8(),*a,31,200,rot=R,clip=(213,203,393,376))
    if q<0: puodelis(K,mix(257,276,cl((t-6.95)/.14)),343,-6)
    else:
        c=puod3(t); z=(q-.04)*1.72
        if 0<z<.84: o=K.im.copy(); pliupsnis(K,262-46*z+8*z*z,272-170*z+370*z*z,-130-115*cl((z-.1)/.5),.45+.4*cl(z/.18)); e=int((376-K.y0)*K.S); K.im[e:]=o[e:]
        if t<LAND-.03:
            H=[puod3(t-d) for d in (.10,.15,.20) if t-d>KNOCK]; [K.paint(lambda c_,a=a,b=b:(c_.move_to(a[0]-2,a[1]-4),c_.line_to(b[0]-2,b[1]-4),c_.set_source_rgba(1,.90,.70,.8),c_.set_line_width(1.8),c_.stroke())) for a,b in zip(H,H[1:])]
        puodelis(K,*c,q<.28)
        if 0<=t-LAND<.14: bangos(K,[(c[0]+e*a,c[1]+b,c[0]+e*(a+7),c[1]+b+d) for e,a,b,d in ((-1,20,-2,-1),(-1,18,-9,-5),(1,29,-2,-1),(1,27,-9,-5))],1.7)
        if 0<=s-.41<.14: bangos(K,[(CUP1+e,301,CUP1+e*1.3,293) for e in (-11,-2,7)],1.7)
    rem(K)
    if s<0:
        y=606-209*cl((t-6.95)/(KNOCK-6.95))**.85 if q<0 else 397+(5*math.exp(-q*6)*(1-math.cos(q*20)) if q<.9 else 0); po=("virve_sonas",9) if 0<=q<.16 else ("virve_sonas",8) if q<.72 or q>1.0 else ("virve_sonas",9)
        kabo(K,po,(165.,y),0,X,lag=6*math.exp(-max(q,0)*3)*math.cos(max(q,0)*10),flip=True,drape=y<425,pries=bag_); K.paint(lambda c_:palange(c_,0)); v=virves_taskai(X,(165.,y)); K.paint(lambda c_:(c_.rectangle(150,340,70,26),c_.clip(),virve(c_,v)))
        if 0<=q<.30: g=7*cl(q/.10); bruksniai(K,[(x_+d*g,y_+g*e,x_+d*(g+l),y_+(g+l)*e) for x_,y_,d,e,l in ((157,379,-1,.12,11),(159,386,-1,.7,10),(218,379,1,.12,11),(217,386,1,.7,10))],2.8,(.99,.95,.80))
        if q<0: bruksniai(K,[(a_,y+96,a_,y+96+l) for a_,l in ((146,60),(166,80),(184,55))],2.4)
        if -.16<=q<.10: bangos(K,[(X-3,y_,X-3-l,y_) for y_,l in ((343,16),(349,27),(355,17))],2.)
    else:
        bag(K); z=s/.24; po,a=sup(t,[(SLIP,V(6),6),(SLIP+.12,V(7),18),(SLIP+.30,V(10),27),(SLIP+.48,V(11),12),(SLIP+.64,V(10),20),(9.1,V(11),16)]); R=mix(38,128,ei(z)) if z<1 else 128+6*math.exp(-(s-.24)*6)*math.sin((s-.24)*18); kabo(K,po,lankas(R,a),(15-a)*1.2,X,w=mix(RW,3.2,cl(z)),lag=(a-16)*1.2)
        if 0<=s-.16<.17: spinduliai(K,206,338,12,24,2.5,4.6,7,2.6)
    return K
def s4(t,X=216):
    K=fonas(*C_); u=t-9.32; A=4.5*math.exp(-u*7)*math.cos(u*34) if u>0 else 0; e=es((t-9.36)/.24); q=t-9.60; w=es((t-9.96)/.2)
    if t<9.32: z=cl((t-9.1)/.2); po,a,r=4,(318-10*z,324+58*(1-eo(z))),-9*(1-eo(z))
    elif t<9.96: po,a,r=13,(304-42*e,324),9*e+(2.2*math.exp(-q*9)*math.cos(q*26) if q>0 else 0)
    else: po,a,r=15,(291-18*w,324),-2+9*w
    P(K,pam(po),*a,138,236,rot=r,clip=(213,203,393,376)); stalviete(K,X,CUP1,cy=331,pilnas=False); rem(K); P0=virves_taskai(X,(132,478),A); K.paint(lambda c:virve(c,P0)); rysys(K,X); LOG.update(h=None,X=216.,ybaig=None)
    if 0<u<.16 or 9.54<=t<9.84: bangos(K,[(226+14*math.cos(v),370+13*math.sin(v),226+25*math.cos(v),370+21*math.sin(v)) for v in (.75,1.2,1.65,2.1,2.55)],2.)
    return K
def s5(t):
    u=t-10.46
    if u>=0: LOG.update(h=(131.,438.),X=216.,virsus=ilg(virves_taskai(216,(131,438))),galas=LT-ilg(virves_taskai(216,(131,438))),ybaig=749.,st=0.); return k10(rot=-13+(5*(1-eo(u/.12)) if u<.12 else 0),fonas_=lambda:fonas(*A_),bub=(520,812,268,142) if t<11.2 else None,galas=749.)
    K=fonas(*A_); bag(K); P(K,pam(15),273,324,138,236,rot=7,clip=(213,203,393,376)); stalviete(K,216,CUP1,cy=331,pilnas=False); rem(K); po,q=sup(t,[(10.2,V(11),20),(10.33,V(10),15),(10.46,V(11),21)]); return kabo(K,po,lankas(mix(100,84,es((t-10.2)/.26)),q),(15-q)*1.2,216)
def s6(t): 
    K=s10b(13.0 if t<11.38 else 13.14+min(.45,t-11.38)); LOG.update(h=None,X=216.,ybaig=None); return K
KL=12.87                                                     # nuo čia geležtės susiveria; kadrai – „Going Down“ 0,30 s ir toliau
def s7(t):
    if t>=KL: K=gdk(.30+t-KL); LOG.update(h=None,X=216.,ybaig=None); return K
    K=gdk(0.); v=P0_.V2(t+1.85)
    if v>=.16:
        def f(c): c.translate(567,886); c.rectangle(-66,-17,132,34); c.set_source_rgb(.996,.855,.655); c.fill(); c.save(); c.scale(34+12*(1-v),9+21*v); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.10,.05,.06); c.fill(); v>.5 and (c.translate(0,7*v+4),c.scale(19,8*v),c.arc(0,0,1,0,7),c.set_source_rgb(.72,.30,.30),c.fill())
        K.paint(f,False)
    LOG.update(h=None,X=216.,ybaig=None); return burbulas(K,"Okay.",40,470,262,140,(318,868),80) if 12.0<=t<12.80 else K
def s8(t):
    """sustingęs žiūri į nukirptą galą; kojos ima mataruoti; krinta vis greičiau"""
    K=fonas(*A_); bag(K); P(K,pam2b(),310,218,275,160,k=.215,clip=(213,203,393,326)); stalviete(K,216,CUP1,cy=331,pilnas=False,scis=False); rem(K); fx,fy=310+(452-275)*.215,218+(664-160)*.215; k_=KNOT(216); K.paint(lambda c:virve(c,bez((fx,fy-2),((fx+5,fy+9),(fx-10,343),(fx-40,344)),((270,345),(k_[0]-14,340),(k_[0]-7,356)),((k_[0]-5,362),(k_[0]-2,366),k_)))); P(K,pagal(pam2b(),([(392,590),(452,590),(464,612),(462.6,640),(459,652),(455,661.5),(448,670),(436,674),(392,674)],)),310,218,275,160,k=.215); rysys(K,216)
    u=t-13.70; f=t-13.90
    if u<0: kabo(K,("krenta",2),(112,324),0,below=392,lag=-3); return K
    y=324 if f<0 else 324+260*f+1500*f*f; po=V(10) if u<.10 else V(7) if u<.22 else V(6) if f<.16 else V(7); kabo(K,po,(112+5*cl(u/.15),y+(3 if u<.10 else 0)),0 if u<.10 else 6 if u<.22 else -4 if f<.16 else -9,below=392,kelmas=22,lag=-3-10*cl(max(f,0)/.3))
    if 0<=u<.20: bruksniai(K,[(a,508+b,a+c,512+b) for a,b,c in ((84,0,-8),(168,-14,8),(162,6,8))],2.)
    if f>.05: bruksniai(K,[(x,y-30-d,x,y-30-d-l*cl(f/.2)) for x,d,l in ((78,0,90),(100,30,140),(128,10,100))],2.4)
    return K
RUDA,RUDA2,BLIZG=(.43,.235,.115),(.20,.09,.05),(.93,.74,.52)
def lasas(c,x,y,r,ilgis=1.):
    """kavos lašas: rudas, su blizgesiu"""
    c.save(); c.translate(x,y); c.new_path(); c.move_to(0,-r*2.3*ilgis); c.curve_to(r*.35,-r*1.2,r,-r*.5,r,r*.1); c.arc(0,r*.1,r,0,math.pi); c.curve_to(-r,-r*.5,-r*.35,-r*1.2,0,-r*2.3*ilgis); c.close_path(); fill(c,RUDA,1.15,RUDA2); c.save(); c.translate(-r*.34,-r*.05); c.rotate(.25); c.scale(r*.20,r*.46); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*BLIZG); c.fill(); c.restore()
def tiskalas(c,x,y,u):
    """purslas ir balutė: karūna pakyla ir nukrinta, lieka šviesiai ruda balutė su blizgesiu"""
    w=5+6*eo(u/.14); c.save(); c.translate(x,y); c.new_path(); N=[(1.45,.10),(.62,.45),(.70,1.25),(.10,.62),(-.45,1.45),(-.60,.50),(-1.55,.35),(-.70,-.20),(-1.0,-1.15),(-.20,-.62),(.35,-1.35),(.55,-.50)]; M=[(a*w,b*w*.30) for a,b in N]; m=[((p[0]+q[0])/2,(p[1]+q[1])/2) for p,q in zip(M,M[1:]+M[:1])]; c.move_to(*m[-1]); [c.curve_to(p[0]*1.0,p[1],p[0],p[1],*q) for p,q in zip(M,m)]; c.close_path(); fill(c,(.60,.345,.17),.9,(.36,.17,.08)); c.save(); c.translate(-w*.22,-w*.05); c.scale(w*.42,w*.08); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.98,.86,.68); c.fill(); c.restore()
    if u>.16: [(c.new_path(),c.save(),c.translate(x+a,y+b),c.scale(q,q*.5),c.arc(0,0,1,0,7),c.restore(),fill(c,(.60,.345,.17),.7,(.36,.17,.08))) for a,b,q in ((-19,1.6,1.5),(17.5,-1.8,1.2),(20.5,1.4,.9))]
    if u<.30:
        for vx_,vy,r in ((-95,-62,.9),(-52,-92,1.2),(14,-104,1.0),(66,-84,1.25),(104,-54,.8)): X_,Y_=x+vx_*u,y+vy*u+360*u*u; (lasas(c,X_,Y_,r,.5) if Y_<y+1 else None)
KRIST=16.10
def s9(t):
    """iš arti: puodelis prie krūtinės, sustoja, apverčia; vienas lašas pakimba, nukrinta, tiška; ji žiūri į mus ir mirkteli"""
    K=fonas_d(); up=12; n=8 if t<15.26 else 16; lift=up+(-44*(1-eo((t-14.55)/.22)) if t<14.9 else 3*es((t-15.18)/.06) if t<15.26 else -13+16*es((t-15.26)/.12)-3*es((t-15.40)/.10)); a=(310,324-lift); P(K,pam(n),*a,138,232); K.stick(stalas_d(),K5,1.5,0,216,RY[0]+(790-322)*K5); zirkles(K,216+SCIS+22); mirks3(K,t,a); x,y0=310+(84.5-138)*KP,324-up+(226-232)*KP; yd=336.; LOG.update(h=None,X=216.,ybaig=None)
    f=t-KRIST; tf=math.sqrt((yd-y0-6)/430.)
    if 15.62<=t<KRIST: g=es((t-15.62)/.40); K.paint(lambda c:lasas(c,x,y0+1+5.2*g,.8+3.0*g,1.0))
    elif 0<=f<tf: K.paint(lambda c:lasas(c,x,y0+6.2+430*f*f,3.8,1.25))
    elif f>=tf: K.paint(lambda c:tiskalas(c,x,yd,f-tf))
    return K
def mirks3(K,t,a):
    v=at([(0,0),(17.10,.45),(17.17,1),(17.36,.5),(17.46,0)],t)[1]
    if not v: return K
    def f(c):
        c.translate(a[0]-138*KP,a[1]-232*KP); c.scale(KP,KP)
        for ex in (120.1,156.3): c.save(); c.rectangle(ex-13,80.0,26,14.); c.clip(); c.new_path(); c.arc(ex,85.1,10.3,0,7); c.clip(); y=80.5+10.6*v; c.rectangle(ex-13,76,26,y-76); c.set_source_rgb(.985,.845,.635); c.fill(); c.move_to(ex-13,y); c.line_to(ex+13,y); c.set_source_rgb(.10,.055,.07); c.set_line_width(2.6); c.stroke(); c.restore()
    return K.paint(f)
@once
def stalas_ilgas():
    """stambiam kadrui: to paties stalo priekis pratęstas žemyn (koja, plyšys, skydas), be dryžių"""
    s,f=stalas(); w=s.shape[1]//2; e=s[-26:-6].mean(0,keepdims=True); m=e.copy(); m[:,146:w*2-146]=np.median(s[-26:-6,160:w*2-160].reshape(-1,4),0); m[:,40:72]=np.median(s[-26:-6,42:70].reshape(-1,4),0); g=np.random.default_rng(3).normal(0,1.6,(150,w*2,1)).astype(np.float32); z=np.repeat(m,150,0); z[...,:3]+=cv2.GaussianBlur(g,(0,0),.7)[...,None]*z[...,3:]; return np.vstack([s[:-6],z]).astype(np.float32),f
@once
def stalas_d(): s,f=stalas_ilgas(); return np.vstack([s,np.repeat(s[-40:-39],260,0)]).astype(np.float32),f
_d={}
def fonas_d():
    K=Kadras(*D_)
    if "d" not in _d: K.plate(kambarys(),K5,CX[0]-150*K5,RY[0]-322*K5,(213,100,470,470)); _d["d"]=K.out()
    K.im=_d["d"].astype(np.float32); return K
PL=[(T["a"],s1),(T["b"],s2),(T["c"],s3),(T["d"],s4),(T["e"],s5),(T["f"],s6),(T["g"],s7),(T["h"],s8),(T["i"],s9)]
LETA=[(.0,.40),(1.30,2.28),(11.25,11.38),(11.95,12.86),(13.34,13.68),(15.5,15.62),(16.5,17.08),(17.5,17.9)]      # čia kas antrą kadrą, kitur kas kadrą
def kadras(n):
    t=n/FPS
    if any(a<=t<b for a,b in LETA): n=max(n-n%2,max(int(round(x*FPS)) for x in CUTS if x<=t+1e-6))
    return n
def frame(n): LOG.clear(); t=n/FPS+1e-4; return at(PL,t)[1](t).out()
P0_.frame=frame; P0_.kadras=kadras
if __name__=="__main__" and AF6:
    if AF6[0].endswith(".png"):
        L=[]
        for x in AF6[1].split(","): a=cv2.resize(frame(kadras(int(round(float(x)*FPS)))),(300,533),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,526),0,.6,(0,255,255),2); L.append(a)
        q=8; L+=[L[0]*0]*(-len(L)%q); cv2.imwrite(AF6[0],np.vstack([np.hstack(L[i:i+q]) for i in range(0,len(L),q)]))
    else:
        a,z=(int(x) for x in AF6[1].split("-")); R=[]; last=None
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",AF6[0]],stdin=subprocess.PIPE)
        for n in range(a,z):
            q=kadras(n)
            if last is None or last[0]!=q: last=(q,cv2.resize(frame(q),(540,960),interpolation=cv2.INTER_AREA).tobytes())
            R.append([n,dict(LOG)]); p.stdin.write(last[1])
        p.stdin.close(); p.wait(); json.dump(R,open(AF6[0]+".json","w"))
