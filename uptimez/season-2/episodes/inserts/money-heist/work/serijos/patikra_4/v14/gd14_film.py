"""Going Down v14: visi vartai (animation_check, loop_gate). Ant v13: šviesos per 3 kadrus (žmogus jau stovi tamsoje), burbulai iššoka ir išnyksta per 3, lūpos visoms replikoms, pozų keitimai su užmoju,
kirpimas ir smūgis su atatranka, pabaigoje Mr. Mustard eina palei mašiną (tikri klipo piešiniai). Ilgis ir istorija tie patys.   python3 gd14_film.py laikai | LAPAS.png t,t,t plotis stulpeliai"""
import sys; AR14=sys.argv[1:]; sys.argv=["x"]; sys.path[:0]=["/home/claude/ag/heist/serijos/patikra_4/v13","/home/claude/ag/heist/serijos/patikra_4/v14"]
import gd13_film as F13; from gd13_film import *; import burnos14 as M14
K2=F.K2; SEG=SEG13; FR=1/30.; T_=[0.]                          # T_ – filmo laikas
# ---------- BG: galima trumpam pakeisti viso kambario vaizdą (šviesoms) ir uždėti lūpas
_BG=G.BG; KEI={}
odos={}
def oda(p,cx,cy,W):
    a=p[int(cy-W*.9):int(cy+W*.9),int(cx-W*.9):int(cx+W*.9)]; q=a[...,:3].reshape(-1,3); q=q[q[:,2]>q[:,2].max()*.80]; q=q[(q[:,2]-q[:,0])>18]; return np.median(q,0)
def lupos(p,z,nm,cx,cy,W,H,r,**kw):
    v=M14.forma(z,T_[0])
    if v is None: return p
    if nm not in odos: odos[nm]=oda(p,cx,cy,W)
    return M14.burna(p,cx,cy,W,H,r,v,skin=odos[nm],**kw)
OT=lambda x,w,h,px,py:((G.CX[0]+x+(px-.55*w)*.455)*Z,(b_(4)-5+(py-h)*.455)*Z)
def BG14(k,f):
    if k in KEI: return KEI[k].astype(np.float32).copy()
    im=_BG(k,f)
    if k[0]=="M11": im=otto_tamsus(im,("o",)+k)
    if k[0]=="B6": im=lupos(im,"obv","vale",1007.4,1455,26,15,-5,sm=.02,lw=2.2)
    if k==("F",225): im=lupos(im,"open","225",*OT(70,245,348,70.5,103),39,27,5,sm=.0,lw=1.6)
    if k==("F",226): im=lupos(im,"open","226",*OT(82,254,360,136,95),41,18,0,sm=.30,lw=1.5)
    return im
G.BG=BG14
# ---------- žmogus tamsiame kambaryje: tas pats piešinys, tik beveik be šviesos
def tams_(p,k=.26): m=1. if p[...,3].max()<=1.5 else 255.; return np.dstack([p[...,:3]*k+K4.SHADE*(.42 if k<.3 else .24)*(p[...,3:]/m),p[...,3:]]).astype(np.float32)
_g=K2.g; TON={}
def g14(n): p=_g(n); return tams_(p,TON[n]) if n in TON else p
for m_ in list(sys.modules.values()):
    if getattr(m_,"g",None) is _g and "/heist/" in str(getattr(m_,"__file__","")): m_.g=g14
def su_tonu(n,k,f):
    TON[n]=k
    try: return f()
    finally: TON.pop(n)
_ot={}
def otto_tamsus(im,k):
    """Otto jau stovi savo tamsiame kabinete (221 piešinys, ta pati vieta)"""
    if k not in _ot: _ot[k]=su_tonu(221,.13,lambda:K4.otto(im.astype(np.float32),221,96))
    return _ot[k].copy()
# ---------- 1. Cainas stovi pasilenkęs tamsoje, tada užsidega jo šviesa, o Pam užgęsta
w3=lambda u,t0:min(3,max(0,int((u-t0)*30+1.02)))/3.
def rope14(u):
    w=w3(u,.20)
    if w==0: return rope13(u)                    # tamsoje jo nesimato: abiem žiūrovams atrodė kaip vaiduoklis
    if w<1: a=np.asarray(pam_toliau(),np.float32); return pakeista(rope13,u,{"A1d":a+(_A1d()-a)*w})
    return rope13(u)
def pakeista(f,u,d):
    KEI.update(d)
    try: return f(u)
    finally: [KEI.pop(k) for k in d]
_A1d=lambda:_BG("A1d",lambda:grip5(bg1(),405,150))
@G.b.once
def tamsus_cain(): F11.TAMSUS[0]=True; return su_tonu(405,.34,lambda:grip5(pam_toliau(),405,150))
F11=sys.modules["gd11_film"]
# ---------- 2. Vale šviesa užsidega, Caino – užgęsta; Cainas dar 5 kadrus pasilenkęs, tada vėl viduje
ACT0={(0,2),(1,2)}; KEY0=("B6",tuple(sorted(ACT0))); CR_=lambda:(slice(int((G.RY[1]-40)*Z),int((b_(1)+22)*Z)),slice(0,int(410*Z)))
@G.b.once
def pries_(): return grip5(bg1(),405,150,2,0)
@G.b.once
def pries_t(dx):
    """Cainas pasilenkęs, jo kambarys jau tamsus"""
    return su_tonu(405,.50,lambda:grip5(po_be_caino(),405,150+dx,2,0))
@G.b.once
def po_be_caino():
    im=F.fonasB(ACT0).copy(); a=_BG("A1",lambda:G.H(G.P1,{(0,1)},["vale"])); s=CR_(); w=a[s]; q=w*.5+K4.SHADE*.16; x=K4.win(im,0,1); o=a.copy(); o[x]=a[x]*.5+K4.SHADE*.16; im[s]=o[s]; return im
def palange14(u):
    k=int((u-G9.HIT)*30+.02) if u>=G9.HIT-1e-6 else -1
    if not 0<=k<5: return palange9(u)
    post=F.fonasB(ACT0).astype(np.float32); w=min(3,k+1)/3.; s=CR_(); im=pries_()+(post-pries_())*w; c=pries_t(0 if k<3 else 10 if k==3 else 24); im[s]=pries_()[s]+(c[s]-pries_()[s])*w; return pakeista(palange9,u,{KEY0:im})
# ---------- 3. Mustard jau stovi tamsoje prie jungiklio; šviesa per 3 kadrus
DIM=[1.]; _nau=F11.nau; _jg=F11.jungiklis
F11.nau=lambda n,*a:_nau(n,*a) if DIM[0]==1 else tams_(_nau(n,*a),DIM[0]); F11.jungiklis=lambda:_jg() if DIM[0]==1 else tams_(_jg(),DIM[0]); ONF=[None]; F11.ONF=ONF
_m2=F13._m.replace(F13._q,"w=u-KRT; y=KY(w); im=fig(503,KX(w),y,.46,6+10*w); im=G.fall_lines(im,KX(w)-4,y-62,80*cl(w/.2))").replace("def mustard1(","def mustard14_(")
for a_,c_ in (("on=u>=ON;","on=(u>=ON) if ONF[0] is None else ONF[0];"),("if on: im=lange(im,lambda q:kambaryje(jung(q),u))","im=lange(im,lambda q:kambaryje(jung(q),u))")): assert a_ in _m2,a_; _m2=_m2.replace(a_,c_)
exec(_m2,vars(F11)); _mu=F11.mustard14_
def must_(u,on):
    ONF[0]=on; DIM[0]=1. if on else .20
    try: return _mu(u)
    finally: ONF[0]=None; DIM[0]=1.
def mustard14(u):
    w=w3(u,ON)
    if w==0: return must_(u,False)
    if w==1: return must_(u,True)
    a=np.asarray(must_(u,False),np.float32); return a+(np.asarray(must_(u,True),np.float32)-a)*w
# ---------- 4. Otto šviesa per 3 kadrus nuo nusileidimo
def krinta14(u):
    k=int((u-NL)*30+.02) if u>=NL-1e-6 else -1
    if not 0<=k<2: return krinta13(u)
    a=spindulys(F11.kambarys11(True).copy()); p=_BG(("F",221),lambda:G.o4(221,96)).astype(np.float32); return pakeista(krinta13,u,{("F",221):a+(p-a)*(k+1)/3.})
# ---------- 5. pozų keitimai: užmojis prieš, nusėdimas po (visa figūra)
JUD={}                                                       # kadras -> (dx,dy,pasukimas) Caino ir jo porai
_sk=F.sk
def sk14(t): _,n,r,sl=_sk(t); d=JUD.get(int(round((t-N["krato"])*30)),(0,0)); return 0,n,r+d[0],sl+d[1]
F.sk=sk14; F8_=F8
def suolis14(u):
    """306 -> 13: prieš atsispirdamas dar giliau susigūžia, tada nusėda"""
    if u>=RB-.07 and u<RB+.10:
        S4=SL(4); k=int(round((u-RB)*30)); o=(225 if int((JP-.34+u-N["open"])/.16)%4<3 else 226); im=G.BG(("F",o),lambda:K4.o4(o,{224:70,225:70,226:82}[o])).copy()
        if k<0: p=K2.g(306); im=st(im,p,.46,88,298,NUSX-4+(2 if k==-2 else 5),S4+4+(3 if k==-2 else 8),(-3 if k==-2 else -7))
        else: im=leidziasi(im,13,NUSX-4+(5,1,-1)[min(k,2)],S4+3+(12,8,6)[min(k,2)],(-5,0,3)[min(k,2)])
        return vaizdas(im,*KAM_O)[0]
    return suolis13(u)
# ---------- lūpos ant piešinių
_nus=G9.nus
def nus14(n):
    if n in (15,16) and M14.forma("safe",T_[0]) is not None: return lupos(_nus(16),"safe","16",429,248,40,21,-4,sm=-.05,lw=1.8)
    return _nus(n)
G9.nus=nus14
_sp=F8.sp
def sp14(n): p=_sp(n); return lupos(p,"perf","118",77,79,26,14,20,sm=.25) if n==118 else p
F8.sp=sp14
_g14=g14
def g14v(n):
    p=_g14(n)
    if n==402: return lupos(p,"vote","402",261,100.5,20,9,-20,sm=.20)
    if n==403: return lupos(p,"vote","403",253,98.5,28,14,-4,sm=.30)
    return p
for m_ in list(sys.modules.values()):
    if getattr(m_,"g",None) is _g14 and "/heist/" in str(getattr(m_,"__file__","")): m_.g=g14v
# Ruby: jos pačios burnos formos, tarp jų pereinama; raidės pagal garsus
MO=M.MO; RU=dict(M="M",N="E2",T="E2",S="E",K="E",V="F",B="M",O="P",U="P",EI="E",I="E",A="E",UH="C",L="C",R="R",TH="F",G="grin"); _rm=G.ruby_m; G14=sys.modules["gd_film"]
def vis14(t):
    u=T_[0]; L=M14.ZODIS["ruby"]
    if not L[0][0]<=u<L[-1][0]: return "grin"
    i=max(j for j,q in enumerate(L) if u>=q[0]-1e-3); a,p=RU[L[i][1]],RU[L[i-1][1] if i else "G"]; w=min(1,(u-L[i][0]+.034)/.067); e=float(np.interp(u*30,np.arange(len(M14.VO)),M14.VO))/.24; x=np.float64(MO[p][0])*(1-w)+np.float64(MO[a][0])*w; x[8]=MO[a][0][8]
    if a not in ("M","P"): x[3]*=.62+.55*min(1,e); x[1]*=.9+.2*min(1,e)
    MO["dabar"]=(list(x),MO[p][1]*(1-w)+MO[a][1]*w); return "dabar"
def rm14(m):
    if m!="dabar": return _rm(m)
    G14.RH.pop("dabar",None); r=_rm("dabar"); G14.RH.pop("dabar",None); return r
for m_ in list(sys.modules.values()):
    if getattr(m_,"ruby_m",None) is _rm: m_.ruby_m=rm14
    if callable(getattr(m_,"vis",None)) and "/heist/" in str(getattr(m_,"__file__","")): m_.vis=vis14
# ---------- pabaiga: jis nebestovi – eina palei mašiną toliau (klipo 98–140 piešiniai, kiekvienos pėdos vieta išmatuota: pėda neslysta)
EI0=2.02; PE=[(98,0),(116,0),(118,0),(120,2),(122,14),(124,27),(126,41),(128,54),(130,68),(132,81),(134,95),(136,108),(138,122),(140,132),(142,140),(144,157),(146,170)]
@G.b.once
def klipo_x(i):
    """kur žalio klipo kadre prasideda apkarpyta figūra (kairė, apačia)"""
    a=cv2.imread("/home/claude/ag/heist/serijos/s4/mustard/w_%03d.png"%i).astype(np.float32); B,G_,R_=a[...,0],a[...,1],a[...,2]; d=G_-np.maximum(R_,B); al=1-np.clip((d-18)/40,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3),np.uint8)),(0,0),.7); n,l,s,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8)); k=1+int(np.argmax(s[1:,4])); return [int(q) for q in s[k][:4]]
K12=vars(F12); KEL,XG,YG=F12.KEL,F12.XG,F12.YG; LK2=F12.LK2
def eina14(im,u):
    i=min(146,98+int((u-EI0)*30+.02)); p=G.lupa(i); x,y,w,h=klipo_x(i); x98,y98,w98,h98=klipo_x(98); D=float(np.interp(i,[q[0] for q in PE],[q[1] for q in PE]))
    X0=XG+12+(w98*.62-w98)*0; ax=x98+w98*(1-.62)                                     # piešinys apverstas: taškas w*.62 iš kairės = x98+w98*.38 klipe
    q=p[:,::-1]; px=w-(ax-x); return st(seselis12(im,XG+48-D*LK2,YG,F12.KG_),q,LK2,px,h*1.,XG+12-D*LK2,YG+((y+h)-(y98+h98))*LK2*0)
seselis12=F12.seselis
_st12=F12.Q13
def Q14(t):
    u=t-G.T["ruby"]
    if u<EI0: return _st12(t)
    im=G.BG("Q13",lambda:G.leaf(G.full4({(0,1),(0,3),(1,4),(0,4)},cain="cain:o",top="shut",suz=True,m=0,bagp=False),146)).copy()
    for c_ in (b.don_car("back"),b.dent_car()): im=st(im,c_,.40,958,1010,CX0,G.Y0)
    return eina14(G.seat_(G.lamp(im,t),118),u)
G.Q=Q14
# ---------- burbulai: iššoka per 4 kadrus, išnyksta per 3
POP=(.55,.80,.97,1.03); DIN=(.74,.44,.17); LAST={}; _mb,_bb=G9._mb,G9._bb
def pop_(l,tip,s): x,y=tip; return cv2.warpAffine(l,np.float32([[s,0,x*(1-s)],[0,s,y*(1-s)]]),(l.shape[1],l.shape[0]),flags=cv2.INTER_LINEAR if s>1 else cv2.INTER_AREA)
def bub14(q,tx,x,y,w,h,size,tip):
    if tx=="Perfetto.": tip=(tip[0]+30,tip[1]-22)                # smaigalys prie skruosto krašto, ne ant burnos
    a=BU.amzius(tx); f=lambda im:_mb(im,tx,x,y,w,h,size,tip); LAST[tx]=(BU.B.n,f)
    return f(q) if a>=4 else BU.on(np.asarray(q,np.float32),pop_(BU.layer_of(f,*q.shape[:2]),tip,POP[a]))
def bbub14(lines,x,y,w,h,tip,base,size=43):
    a=BU.amzius(" ".join(lines)); f=_bb(lines,x,y,w,h,tip,base,size); LAST[" ".join(lines)]=(BU.B.n,lambda im:K4._pt(im,f,1)); return f if a>=4 else BU.didinta(f,tip,POP[a])
M.bub=bub14; b.bub=bbub14
# ---------- atatranka: visas kadras (kaip kamera) po kirpimo ir po smūgio
ATA={}; HITN=int(round(LAIKAI["hit"]*30)); ATS={}        # kamera stovi: kirpimas ir smūgis pažymėti kaip smūgiai planai_smugis.json
PR0,PRC=552,(360.,1400.)
# ---------- visas filmas
pk={1:(tams(nauj(rope14,False),True)),3:tams(nauj(palange14,False),True),6:tams(mustard14,False),7:tams(krinta14,False),9:tams(nauj(suolis14,True),False)}
SEG14=[(pk.get(i,f),d) for i,(f,d) in enumerate(SEG13)]; N14=N13
def kadras_t(t): i=max(j for j in range(len(SEG14)) if t>=PR13[j]-1e-6); T_[0]=t; return np.asarray(SEG14[i][0](t-PR13[i]),np.float32).clip(0,255)
def frame(n):
    im=kadras_t(n/30+1e-4); nn=BU.B.n
    if nn is not None:
        for tx,(m,f) in LAST.items():
            if m is not None and 1<=nn-m<=3: l=BU.layer_of(f,1920,1080)*DIN[nn-m-1]; im=BU.on(im,l)
    for A in (ATA,ATS):
        if n in A: dx,dy=A[n]; k=1.022; im=cv2.warpAffine(im,np.float32([[k,0,540*(1-k)+dx],[0,k,960*(1-k)+dy]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if n>PR0:                                                # kamera lėtai artėja prie jo ir vagies, abu viename vaizde
        u=(n-PR0)/float(N14-PR0); k=1+.035*u*u*(1.6-.6*u); im=cv2.warpAffine(im,np.float32([[k,0,PRC[0]*(1-k)],[0,k,PRC[1]*(1-k)]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return im.clip(0,255).astype(np.uint8)
def lapas(out,L,w,c):
    """tie patys kadrai kaip filme (burbulų amžius teisingas): prieš kiekvieną perbėgami 5"""
    O=[]
    for x in L:
        n=int(round(x*30))
        for j in range(max(0,n-5),n+1): BU.B.n=j; i=frame(j) if j==n or j>=n-3 else None
        i=cv2.resize(i,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(i,"%.2f"%(n/30),(4,w*16//9-6),0,.55,(0,255,255),2); O.append(i)
    O+=[O[0]*0]*(-len(O)%c); cv2.imwrite(out,np.vstack([np.hstack(O[i:i+c]) for i in range(0,len(O),c)]))
if __name__=="__main__" and AR14:
    if AR14[0]=="laikai": print(LAIKAI,PR13,N14)
    else: lapas(AR14[0],[float(x) for x in AR14[1].split(",")],int(AR14[2]),int(AR14[3]))
