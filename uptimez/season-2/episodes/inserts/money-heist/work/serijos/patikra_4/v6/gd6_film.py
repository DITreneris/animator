"""Going Down, juodraštis v6.   . /tmp/cv/env.sh; python3 gd6_film.py OUT.mkv a-b | LAPAS.png t,t,t
Ant visos pataisymų grandinės (4, 4b, 4c, 4d, 4e, 4f); senesni failai neliečiami. Nepakeisti planai imami iš jos savo senu laiku, pakeisti piešiami čia.
Taisyklė: prieš kiekvieną susilietimą matyti priežastis, po jo – svoris. Kol kas nors krinta, kamera stovi arba velkasi iš paskos."""
import sys; AF7=sys.argv[1:]; sys.argv=["x"]; H_6="/home/claude/ag/heist/serijos/"; sys.path[:0]=[H_6+"patikra_4/v6",H_6+"s3/v6"]
import pataisymai_4f as F4,os6_film as S3,cv2,math,os,subprocess,numpy as np
G,K4,b,P4b,P4,P4e=F4.G,F4.K4,F4.b,F4.P4b,F4.P4,F4.P4e; K2=P4b.K2; M=G.M; Z=G.Z; SL,b_=G.SL,G.b_; es,eo,ei,cl=G.es,G.eo,G.ei,G.cl; FPS=30; INK=G.INK; mix=lambda a,c,u:a+(c-a)*u
# ---------- laikas
N=dict(lauk=.93,ziuri=1.33,krinta=1.60,grab=1.95,krato=2.45,let=4.05,sit=4.40,safe=4.60,obv=5.28,crack=5.98,svyra=6.18,griebia=6.36,snap=6.54,crash=6.92,tv=7.80,wide=8.66,him=9.88,turn=10.56,slip=10.74,drop=11.08,otto=11.44,open=12.30,jump=13.34,hit=13.80,light=14.30,push=15.37,bag=16.22,catch=16.82,perf=17.40,ruby=18.58,end=21.76)
# ---------- kamera ir piešimas
def vaizdas(im,cx,cy,W):
    H=W*16/9; x0=min(max(0,cx-W/2),1080-W); y0=min(max(0,cy-H/2),1920-H); k=1080/W; s=k/Z
    return cv2.warpAffine(im,np.float32([[s,0,-x0*Z*s],[0,s,-y0*Z*s]]),(1080,1920),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32),x0,y0,k
def zodis(q,x0,y0,k,tx,x,y,w,h,size,tip): return M.bub(q,tx,x,y,w,h,size,((tip[0]-x0)*k,(tip[1]-y0)*k))
def kam(L,t): return G.key(L,t)
def kadro(im,c): q,x0,y0,k=vaizdas(im,*c); K=S3.Kadras(k,x0,y0); K.im=q; return K
body,put,lines,st,pt=P4b.body,G.put,G.lines,K4._st,K4._pt
pasaulis=lambda t:(P4b.NOW.__setitem__(0,t+1e-4),G.world(t+1e-4))[1]
# ---------- 1. nukirpta virvė: žiūri į galą viršuje, tada žemyn, tada krinta; laisvas galas velkasi pats
S3.PZ2[("krenta",1)]=(150,108,424,308,None); S3.PZ2[("virve_sonas",5)]=(70,49,440,314,300)
KAM_A=(222,560,450); KAM_C=(226,598,392)
RANKA=[0.,0.]                                                # Caino delno vieta 405 ir 401 poza
def pam_toliau(): return G.BG("A0",lambda:G.bagon(G.H(G.P0,{(0,0)},["vale"])))
def cain_laukia(): return K4.grip(G.BG("A1",lambda:G.H(G.P1,{(0,1)},["vale"])).copy(),405,142)
GR=3800.
def kritimas(u): return 324+90*u+.5*GR*.72*u*u                # kumščio aukštis krentant
def s1(t):
    f=t-N["krinta"]; im=pam_toliau() if t<1.72 else G.BG("A1c",cain_laukia); K=kadro(im,KAM_A)
    if f<0:
        if t<N["ziuri"]: S3.kabo(K,("krenta",2) if t<1.06 else ("krenta",1),(112,324-(2 if t<.97 else 0)),0,below=392,lag=-3)
        else: u=t-N["ziuri"]; S3.kabo(K,("virve",10),(114,326 if u<.07 else 324),0 if u<.16 else 5,below=392,kelmas=22,lag=-3); u<.18 and S3.bruksniai(K,[(a,508+q,a+c,512+q) for a,q,c in ((84,0,-8),(168,-14,8),(162,6,8))],2.)
    else:
        y=kritimas(f); d=N["grab"]-N["krinta"]
        if f<d-.10: S3.kabo(K,("virve",7) if f<.10 else ("virve_sonas",5),(114,y),-4 if f<.10 else 4,below=392,kelmas=22+20*cl(f/.2),lag=-6-40*cl(f/.25))
        else:                                                # paleidžia virvę ir tiesia ranką į Caino delną
            virve_viena(K,f); u=cl((f-d+.10)/.10); siekia(K,mix(118,128,u),mix(y-8,RY_,u))
        if f>.05: S3.bruksniai(K,[(x,y-46-q,x,y-46-q-l*cl(f/.2)) for x,q,l in ((78,0,80),(98,26,120),(134,8,90))],2.4)
    return K.out()
def g6(n): a=K2.g(n); return (a,1.)
RX_,RY_=133.,505.                                            # kur susitinka rankos
def siekia(K,x,y):
    """fk_101: visa figūra, jos ištiesta dešinė ranka ant x,y"""
    p=g6(101); h,w=p[0].shape[:2]; return K.stick(p,.56,w*.955,h*.17,x,y,-4)
def virve_viena(K,f):
    """paleista virvė krinta viena, truputį atsilikdama ir raitydamasi"""
    y=kritimas(f)-30*cl((f-.25)/.2); x=110-30*cl((f-.2)/.5); a=26*cl((f-.15)/.3); P=[(x+a*math.sin(s*6.0+f*5)*(.4+.6*s),y-26+392*.97*s) for s in np.linspace(0,1,40)]; return K.paint(lambda c:(S3.kutas(c,*P[-1],0,8),S3.kutas(c,*P[0],0,-8),S3.virve(c,P)))
# ---------- 2. Cain sugauna: svoris jį patraukia, kojos paslysta, tik tada šypsena
SHK=[(N["krato"]+i*.40+a,n,r,x) for i in range(4) for a,n,r,x in ((0,403,15,-5),(.067,403,8,-3),(.134,402,-1,0),(.20,402,-8,2),(.30,403,6,0),(.334,403,19,-4),(.367,403,16,-6))]
PX={401:82,402:68,403:72,405:142}
def sk(t): return [q for q in SHK if q[0]<=t+1e-6][-1]
def s2(t):
    im=G.BG("A1",lambda:G.H(G.P1,{(0,1)},["vale"])).copy(); u=t-N["grab"]; c=kam([(0,*KAM_A),(N["grab"]+.22,*KAM_A),(N["grab"]+.46,*KAM_C)],t)
    f=t-N["krinta"]
    if u<.55: y=kritimas(f)-30; x=90-26*cl(u/.5); P=[(x+26*math.sin(s*6.0+f*5)*(.4+.6*s),y-26+380*s) for s in np.linspace(0,1,40)]; im=pt(im,lambda c_:P4e.thin(c_,P)) if y<1500 else im
    if t<N["krato"]:
        r=19*math.exp(-u*4.6)*math.sin(min(u*13,math.pi*3)) if u<.5 else 0; sl=-15*eo(u/.16)+13*es((u-.26)/.20); im=K4.grip(im,401,PX[401]+sl,0,r)
        im=lines(im,[]) if u>.2 else pt(im,lambda c_:([(c_.move_to(x_,y_),c_.line_to(x_+dx,y_+dy)) for x_,y_,dx,dy in ((RX_-12,RY_-14,-9,-11),(RX_+2,RY_-18,1,-14),(RX_+16,RY_-12,10,-10))],c_.set_source_rgb(1,1,1),c_.set_line_width(4),c_.stroke())) if u<.10 else im
    else: _,n,r,sl=sk(t); im=K4.grip(im,n,PX[n]+sl,0,r)
    q,x0,y0,k=vaizdas(im,*c)
    if N["krato"]<=t<N["let"]-.06:
        _,n,r,sl=sk(t); px,py=(292,101) if n==402 else (283,97); fo={402:357,403:369}[n]; dx,dy,a=(px-300)*.5,(py-fo)*.5,math.radians(r); X=PX[n]+sl+150; tip=(X+dx*math.cos(a)+dy*math.sin(a),b_(1)-4-dx*math.sin(a)+dy*math.cos(a)); q=zodis(q,x0,y0,k,"Vote Cain!",588,222,452,165,88,tip)
    return q
# ---------- 3. ant Vale palangės: keliai sulinksta, atšoka, nusėda
KAM_V=(325,812,520)
PAL=lambda ang,im:pt(im,lambda c:palange2(c,ang))
def palange2(c,ang,ply=True):
    y=SL(2); c.save(); c.translate(207,y+4); c.rotate(-math.radians(ang)); c.translate(-207,-y-4); c.rectangle(122,y,86,17); G.fill(c,(.55,.63,.78),5); c.rectangle(126,y+11,78,4); c.set_source_rgb(.38,.45,.60); c.fill()
    if ang>1.5: c.move_to(186,y-2); c.line_to(179,y+5); c.line_to(189,y+9); c.line_to(181,y+19); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()
sill0=K4.sill; K4.sill=lambda im,j,state="ok":im if state is None else sill0(im,j,state)
def fonasB(act): return G.BG(("B6",tuple(sorted(act))),lambda:G.bagon(G.H(G.P2,act,G.PV,None)))
def sed(im,n,x,y,rot=0,k=.45,frac=.62): return K4.sit(im,n,x,y,frac,k,rot)
def s3a(t):
    """krinta nuo Caino ranka"""
    u=t-N["let"]; d=N["sit"]-N["let"]; im=G.BG("A1",lambda:G.H(G.P1,{(0,1)},["vale"])).copy(); im=K4.grip(im,405,142,0,15*math.exp(-u*8)*math.cos(u*13)); y=549+226*(u/d)**2
    im=G.fall_lines(body(im,404,88+54*(u/d)**1.3,y,.50,5-30*u/d),88,y-92,70*cl((u-.10)/.15)); return vaizdas(im,*KAM_C)[0]
def s3(t):
    u=t-N["sit"]; act={(0,2),(1,2)} if t<N["obv"]+.05 else {(1,2)}; im=fonasB(act).copy(); S=SL(2); c=kam([(0,*KAM_C),(N["sit"]+.08,*KAM_C),(N["sit"]+.40,*KAM_V)],t); ang=0.
    if t<N["crack"]:
        ang=-1.2*math.exp(-u*9)*math.cos(u*30)*(u>0); im=PAL(ang,im)
        if u<.10: im=st(im,K2.g(508),.47,K2.g(508).shape[1]*.50,K2.g(508).shape[0]*.84,158,S+4+[0,7,10][min(2,int(u*30))],0)   # smūgis: keliai sulinkę
        else:
            v=u-.10; y=10-22*(4*(v/.22)*(1-v/.22)) -10*(v/.22) if v<.22 else -5*4*((v-.22)/.14)*(1-(v-.22)/.14) if v<.36 else 0; im=sed(im,505 if v<.20 else 502,158,S+2+y,rot=6*math.exp(-v*9)*math.cos(v*16) if v<.5 else 0)
        if u<.14: im=pt(im,lambda c_:([(c_.move_to(x,y),c_.line_to(x+dx,y+dy)) for x,y,dx,dy in ((112,S-4,-16,-8),(116,S+14,-14,4),(212,S-12,10,-12))],c_.set_source_rgb(1,1,1),c_.set_line_width(5),c_.stroke()))
    else:
        v=t-N["crack"]; a1=4*eo(v/.06)+1.2*math.exp(-v*12)*math.cos(v*45); w=t-N["svyra"]; g=t-N["griebia"]
        ang=a1 if w<0 else mix(4,14,ei(w/.12))+(1.8*math.exp(-(w-.12)*12)*math.cos((w-.12)*40) if w>.12 else 0); im=PAL(ang,im); sl=0 if w<0 else 24*ei(w/.18) if g<0 else 24+5*cl(g/.18); A=math.radians(ang); X=207-(49+sl)*math.cos(A); Y=S+4+(49+sl)*math.sin(A)-2
        if w<0: im=sed(im,502,X,Y,rot=-3)
        elif g<0: im=sed(im,505 if w<.08 else 502,X,Y,rot=ang*.9)
        else: im=griebia(im,X,Y,g)
        if v<.10: im=pt(im,lambda c_:([(c_.move_to(x,y),c_.line_to(x+dx,y+dy)) for x,y,dx,dy in ((176,S+28,-6,12),(188,S+30,0,14),(200,S+28,6,12))],c_.set_source_rgb(1,1,1),c_.set_line_width(4),c_.stroke()))
    q,x0,y0,k=vaizdas(im,*c)
    if N["safe"]<=t<N["safe"]+.66: q=zodis(q,x0,y0,k,"Safe?",60,360,330,170,92,(150,mix(694,728,es((t-N["safe"]-.06)/.08))))
    if N["obv"]<=t<N["obv"]+1.04: q=zodis(q,x0,y0,k,"Obviously.",500,420,500,175,92,(470,722))
    return q
def griebia(im,X,Y,g):
    """ranka graibo lango rėmo: 404, dubuo dar ant palangės, delnas pasiekia rėmą ir nuslysta"""
    p=K2.g(404); h,w=p.shape[:2]; im=st(im,p,.54,w*.44,h*.66,X+4,Y,6+10*cl(g/.18)); z=.18-g
    return pt(im,lambda c:([(c.move_to(198+a,Y-104+20*g/.18+e),c.line_to(206+a,Y-112+20*g/.18+e)) for a,e in ((0,0),(5,9))],c.set_source_rgb(1,1,1),c.set_line_width(3.5),c.stroke()))
def s4a(t):
    """palangė nusvyra, jis krinta; kamera stovi"""
    u=t-N["snap"]; d=N["crash"]-N["snap"]; im=G.BG("B7",lambda:G.bagon(G.H(G.P2,{(1,2)},G.PV,None))).copy(); im=PAL(mix(14,62,ei(u/.13)) if u<.13 else 62+13*math.exp(-(u-.13)*8)*math.sin((u-.13)*26),im); e=cl(u/d); y=780+157*(.25*e+.75*e*e); x=136-10*e
    n,k,r=(503,.46,10+14*e) if e<.66 else (301,.49,8*(1-e)/.34); im=body(im,n,x,y,k,r); im=G.fall_lines(im,x-4,y-58,95*cl((e-.15)/.5)); return vaizdas(im,*KAM_V)[0]
def s4(t):
    u=t-N["crash"]; im=pasaulis(7.34+u*1.02/.88 if u>.3 else 7.34+u); return vaizdas(im,*kam([(0,*KAM_V),(N["crash"]+.10,*KAM_V),(N["crash"]+.42,250,950,480)],t))[0]
# ---------- 6. nuo tyrėjo palangės: atsitraukia, kulnas nebeturi kur, griebia orą, krinta
KAM_D=(452,985,720)
def s6(t):
    u=t-N["turn"]; n=215 if u<.10 else 216; im=G.detbg(n,G.TV0 if u>.24 else (lambda:G.tvv(305)),"e%d"%(u>.24)).copy(); S=SL(3); v=t-N["slip"]; f=t-N["drop"]
    if v<0: im=put(im,305,160-14*es((u-.06)/.10),S+2,.45)
    elif f<0:
        if v<.08: im=put(im,305,140-4*cl(v/.08),S+8+6*cl(v/.08),.45,rot=7*cl(v/.08))
        elif v<.20: q=(v-.08)/.12; im=body(im,503,140-4*q,954+6*q,.45,4+10*q)
        else: q=(v-.20)/.14; im=body(im,404,138-3*q,962+9*q,.52,8+8*q)
        if v<.10: im=pt(im,lambda c:([(c.move_to(x,y),c.line_to(x+dx,y+dy)) for x,y,dx,dy in ((118,S+8,-12,4),(116,S-4,-13,-5),(126,S+22,-7,11))],c.set_source_rgb(1,1,1),c.set_line_width(4.5),c.stroke()))
        if .22<v<.34: im=pt(im,lambda c:([(c.move_to(196+a,S-128+e),c.line_to(206+a,S-136+e)) for a,e in ((0,0),(4,10),(-4,-9))],c.set_source_rgb(1,1,1),c.set_line_width(3.5),c.stroke()))
    else: q=f/(N["otto"]-N["drop"]); y=971+213*(.12*q+.88*q*q); x=134+19*q; im=G.fall_lines(body(im,115,x,y,.44,10-36*q),x-6,y-62,85*cl((q-.2)/.5))
    return vaizdas(im,*KAM_D)[0]
KAM_O=(250,1185,500)
def s7(t):
    u=t-N["otto"]; q,x0,y0,k=vaizdas(pasaulis(12.56+u),*kam([(0,*KAM_D),(N["otto"]+.08,*KAM_D),(N["otto"]+.42,*KAM_O)],t))
    return zodis(q,x0,y0,k,"Open wide!",470,300,540,180,96,P4b.lamp226(12.56+u)) if N["open"]<=t<14.34-1.12 else q
# ---------- 7. kapotas: kėbulas sėda ant stovinčių ratų, priekis giliau; antras atšokimas mažesnis; kojos atsilieka du kadrus
dip=lambda u,A:0. if u<0 else A*(u/.05 if u<.05 else math.exp(-(u-.05)*6.5)*math.cos((u-.05)*17))
def masina(im,a,dy):
    im=im.copy(); R=(slice(int(1268*Z),int(1560*Z)),slice(0,int(700*Z))); im[R]=G.BG("street",lambda:pt(b.PL.copy(),lambda c:(c.save(),c.translate(G.X0,G.Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill())))[R]
    hx,hy=P4b.WH[1]; X,Y=G.X0+(hx-958)*.40,G.Y0+(hy-1010)*.40; p=P4b.parts()
    for q,a_,d_ in ((b.don_car("back"),a,dy),(p["body"],a,dy),(p["wheels"],0,0),(p["over"],a,dy)): im=st(im,q,.40,hx,hy,X,Y+d_,a_)
    return im
DY=6.6
def s8(t):
    u=t-N["hit"]; a=dip(u,3.5)+dip(u-.367,1.5); d=dip(u,7.)+dip(u-.367,3.); im=masina(G.BG("G0",lambda:G.hitbase()),a,d); y=DY*a+d; X,Y=G.HX,G.HY
    if u<.067: im=put(im,508,X+6,Y+30+y,.52)
    elif u<.167: im=put(im,307,X+2,Y+24+y-4*cl((u-.067)/.1),.50,rot=-4)             # dubuo jau sustojo, kojos dar lekia
    elif u<.367: v=(u-.167)/.20; im=body(im,308,121+8*math.sin(v*math.pi),1336-4*44*v*(1-v)+24*v*v,.50,-6+10*v)
    else: w=u-.367; im=G.seat_(im,505,y+(7*math.exp(-w*16)*math.cos(w*40)))
    im=P4b.puffs(im,u); im=b.burst(im,X,1372,120+220*u,185+260*u,11) if u<.12 else im; return vaizdas(im,*KAM_O)[0]
KAM_L=(540,960,1080); KAM_B=(222,598,452)
def s9(t): u=(t-N["light"])/(N["push"]-N["light"]); return vaizdas(pasaulis(15.36+1.12*u),*kam([(0,*KAM_O),(N["light"]+.03,*KAM_O),(N["light"]+.42,*KAM_L),(N["push"]-.16,*KAM_L),(N["push"]+.16,*KAM_B)],t))[0]
# ---------- 8. krepšys: virsta nuo palangės, Cain išlenda jo griebti, krepšys nukrinta per kadrą, tik tada kamera iš paskos
def s10(t): return vaizdas(pasaulis(16.50+min(.849,t-N["push"])),*kam([(0,*KAM_L),(N["push"]-.16,*KAM_L),(N["push"]+.16,*KAM_B)],t))[0]
def _kel():
    a=cv2.imread(H_6+"nauji/filipe_kelia_1_sausas.png",-1).astype(np.float32); al=a[...,3:]/255; return np.dstack([a[...,:3]*al,al]).astype(np.float32)
KEL=[]; KR="nauji/filipe_krutine.png"                        # čia įstos užsakytas piešinys: krepšys prie krūtinės (jei failas yra, jis rodomas tarp pakeltų rankų ir apkabinimo)
def kel():
    if not KEL:
        KEL.append(cv2.resize(_kel(),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        if os.path.exists(H_6+KR): a=cv2.imread(H_6+KR,-1).astype(np.float32); al=a[...,3:]/255; KEL.append(cv2.resize(np.dstack([a[...,:3]*al,al]).astype(np.float32),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return KEL
KK=.2225; KP_=(70,762)                                       # mastelis ir taškas (švarko apatinis kampas, pusės dydžio paveikslėlyje), kuris stovi kaip 506 ir 507
def pelke(im,dy,i=0):
    """pakeltos rankos su krepšiu: figūra to paties dydžio ir toje pačioje vietoje kaip 506"""
    return st(im,kel()[i],KK,*KP_,G.HX-23.7,G.HY+7.7+dy)
def delnai():
    return G.HX-23.7+(215-KP_[0])*KK,G.HY+7.7+(175-KP_[1])*KK
def krepsio_kelias(u):
    X,Y=delnai(); T=N["catch"]-N["bag"]; w=u/T; return 133-22*eo(u/.25)+(X-111)*w*w,576+(Y-576)*w*w,-20-14*cl(u/.1)+34*cl((u-.1)/(T-.1)),mix(.076,.068,w)
def kam_b(t):
    D=.09; X,Y=delnai(); T=N["catch"]-N["bag"]; u=t-N["bag"]-D; c1=KAM_B[1]; A=(Y-576)/T**2; up=T-D; cy=c1+A*max(0,min(u,up))**2
    if u>up: v=2*A*up; r=KAM_F[1]-(c1+A*up*up); cy=c1+A*up*up+r*(1-math.exp(-v*(u-up)/r))
    w=es((t-N["bag"]-.2)/.6); return mix(KAM_B[0],KAM_F[0],w),cy,mix(KAM_B[2],KAM_F[2],w)
KAM_F=(212,1236,424)
def s11(t):
    u=t-N["bag"]; c=kam_b(t)
    if t<N["catch"]:
        im=G.BG("J1",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)).copy(); im=G.lamp(im,t); x0=mix(197,150,eo((u-.03)/.10)); im=G.leaf(im,x0)
        p=K2.g(407); z=es((u-.05)/.12); s=(slice((b_(1)-1)*Z,(b_(1)+60)*Z),slice(0,420*Z)); sv=im[s].copy()
        if u<.05: im=st(im,K2.g(406),.50,0,368,190,b_(1)-4)
        else: im=st(im,p,.50,p.shape[1]*.62,p.shape[0],mix(290,243,z)+2*math.sin(u*50)*(u>.17),b_(1)-4,2+9*z)
        im[s]=sv; im=G.seat_(im,505 if u<.20 else 506); x,y,r,k=krepsio_kelias(u); im=st(im,b.bagl(),k,630,600,x,y,r)
        if u>.16: im=lines(im,[(x-28,y-44,min(170,190*u)),(x,y-54,min(200,230*u)),(x+28,y-44,min(150,170*u))])
        return vaizdas(im,*c)[0]
    im=G.BG("J0",lambda:G.full_shut({(0,1),(2,1),(0,4)},True)); im=G.inwh(G.lamp(im,t),12); v=t-N["catch"]; fr=int(v*30+.01); a=dip(v,2.3); d=dip(v,4.); y=DY*a+d; im=masina(im,a,d) if v<.8 else im
    if fr<4: im=pelke(im,y+[0,5,8,8][fr])
    elif fr<8: im=pelke(im,y+[10,13,14,13][fr-4]) if len(kel())<2 or fr<6 else pelke(im,y,1)
    elif fr<13: im=G.seat_(im,507,y+[9,6,3,1,0][fr-8])
    else: im=G.seat_(im,118,y)
    if fr<4: X,Y=delnai(); im=pt(im,lambda c_:([(c_.move_to(X+sx*w,Y+e),c_.line_to(X+sx*(w+14),Y+e+f)) for sx,w,e,f in ((-1,44,-6,-5),(-1,42,10,5),(1,44,-6,-5),(1,42,10,5))],c_.set_source_rgb(1,1,1),c_.set_line_width(4.5),c_.stroke()))
    q,x0,y0,k=vaizdas(im,*c); return zodis(q,x0,y0,k,"Perfetto.",470,560,470,178,98,(131,1342)) if N["perf"]<=t<N["perf"]+.86 else q
# ---------- 10. Mr. Mustard: eidamas truputį kyla ir leidžiasi, visas
lupa0=G.lupa
def lupa(n):
    p=lupa0(n)
    if n>=98 or 74<=n: return p
    z=3.2*abs(math.sin(math.pi*(n-G.W0)/11.))*p.shape[0]/172; return cv2.warpAffine(p,np.float32([[1,0,0],[0,1,-z]]),(p.shape[1],p.shape[0]),flags=cv2.INTER_LINEAR)
G.lupa=lupa
for i,q in enumerate(G.CAM3):
    if abs(q[0]-(G.T["ruby"]-.10))<1e-6: G.CAM3[i]=(q[0],)+KAM_F
sena=lambda t:G.frame(t*30)
def warp(a,c,a0,c0): return lambda t:sena(mix(a0,c0,(t-a)/(c-a)))
PL=[(0.,lambda t:sena(t)),(N["lauk"],s1),(N["grab"],s2),(N["let"],s3a),(N["sit"],s3),(N["snap"],s4a),(N["crash"],s4),(N["tv"],warp(N["tv"],N["wide"],8.36,9.52)),(N["wide"],warp(N["wide"],N["him"],9.52,11.02)),(N["him"],warp(N["him"],N["turn"],11.02,11.86)),(N["turn"],s6),(N["otto"],s7),(N["hit"],s8),(N["light"],s9),(N["push"],s10),(N["bag"],s11),(N["ruby"],lambda t:sena(G.T["ruby"]+t-N["ruby"]))]
def frame(n):
    t=n/FPS+1e-4; f=[q for q in PL if t>=q[0]-1e-6][-1][1]; return np.asarray(f(t)).clip(0,255).astype(np.uint8)
if __name__=="__main__" and AF7:
    if AF7[0].endswith(".png"):
        L=[]
        for x in AF7[1].split(","): a=cv2.resize(frame(int(round(float(x)*FPS))),(300,533),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,526),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%8); cv2.imwrite(AF7[0],np.vstack([np.hstack(L[i:i+8]) for i in range(0,len(L),8)]))
    else:
        a,z=(int(x) for x in AF7[1].split("-")); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-c:v","ffv1",AF7[0]],stdin=subprocess.PIPE)
        for n in range(a,z): p.stdin.write(cv2.resize(frame(n),(540,960),interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); p.wait()
