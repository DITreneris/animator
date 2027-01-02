"""Going Down v11: Mr. Mustard viduje tik uždega šviesą ir išeina; iš UPTIMEZ durų ateina prie mašinos. Ant v10.   python3 gd11_juosta.py
Fotelio, televizoriaus ir pultelio scenų nebėra. Piešiniai sveiki; iš durų jis eina veidrodiniu piešiniu (sveikas apverstas)."""
import sys; AR11=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/patikra_4/v10")
from gd10_film import *
# ---------- iki jungiklio jo butas visur tamsus
TAMSUS=[False]; _hs=K4.house
def house11(lit,act,*a,**k): return _hs(set(lit)-BUT,set(act)-BUT,*a,**k) if TAMSUS[0] else _hs(lit,act,*a,**k)
K4.house=house11; BUT={(0,3),(1,3),(2,3)}
# ---------- „Safe?“: tikro įrašo ilgis (0,8 s); sako 16 piešinys (burna praverta)
G9.OBV,G9.CR=1.24,1.84; G9.CRK=CRK=G9.HIT+G9.CR; _p=inspect.getsource(G9.palange9); _q="15 if v<OBV+.22 else 16"; assert _q in _p; exec(_p.replace(_q,"15 if v<SAFE+.07 else 16 if v<SAFE+.42 else 15 if v<OBV+.25 else 16"),vars(G9)); palange9,trakst9=G9.palange9,G9.trakst9
K4.mus=G.mus=lambda im,n,*a,**k:im                           # fotelis visur tuščias
ISJ[0]=True; KAM_M=(232,920,360); GR=b_(3)-6
ON,STEP,KRT,EIS,MT=.50,.84,1.00,1.18,1.75                     # šviesa; žengia atgal; krinta; Mustard eina; scenos trukmė
def kambarys11(on): return G.BG(("M11",on),lambda:_kamb(on))
def _kamb(on):
    im=K4.det(211,tv0(),{(0,3)} if on else set(),lit=set(K4.P3)-(BUT-{(0,3)} if on else BUT)).copy()
    return im
def spindulys(im):
    """šviesa pro išdaužtą langą: skylė šviečia, spindulys krinta ant palangės"""
    D=(((158,892),(182,888),(160,922)),((195,885),(195,925),(184,889)),((158,1013),(158,978),(172,1011)),((195,1009),(195,975),(180,1010)),((158,940),(167,950),(158,962)),((195,938),(187,950),(195,960)))
    def f(c):
        c.move_to(158,892); [c.line_to(*q) for q in ((195,885),(195,1009),(158,1013))]; c.close_path(); c.set_source_rgb(.86,.82,.52); c.fill()
        for t in D: c.move_to(*t[0]); c.line_to(*t[1]); c.line_to(*t[2]); c.close_path(); G.fill(c,(.62,.80,.95),2.5)
        c.move_to(158,894); [c.line_to(*q) for q in ((158,1012),(124,1030),(40,1030),(40,905))]; c.close_path(); g=cairo.LinearGradient(160,0,48,0); g.add_color_stop_rgba(0,1,.86,.42,.55); g.add_color_stop_rgba(1,1,.86,.42,0); c.set_source(g); c.fill()
    return pt(im,f)
# ---------- Mustard: du nauji lapai (mj, mr), vienas mastelis; jungiklis – iškirptas iš mj_1, pritvirtintas prie sienos
KM=.2385; MX=285.; MY=GR-633*KM
@G.b.once
def jungiklis():
    """plokštelė iš mj_1; pirštų uždengta apatinė kairė dalis – tos pačios plokštelės viršaus atspindys"""
    a=nau("mj_1")[140:290,360:447].copy(); v=np.arange(150); a[64:79,:63]=a[62:63,:63]; a[79:118,:63]=a[142-v[79:118],:63]; a[118:]=0; a[:23]=0; a[:,:27]=0; return a
def jung(im): return st(im,jungiklis(),KM,0,0,MX+360*KM,MY+140*KM)
def lange(im,f): s=K4.win(im,0,3); q=f(im.copy()); im=im.copy(); im[s]=q[s]; return im
def must(im,n,x,k=.40,flip=False,y=GR): p=K2.g(n); p=p[:,::-1].copy() if flip else p; h,w=p.shape[:2]; return st(im,p,k,w/2,h,x,y)
PD={"mj_6":(123,123,636),"mj_7":(269,86,633),"mj_8":(244,108,633),"mr_3":(96,244,636)}       # užpakalinė pėda, priekinė pėda, apačia
def zingsnis(im,n,pl,y,k,flip=False):
    """visa figūra, pastatyta taip, kad stovinti (užpakalinė) pėda liktų ties pl"""
    p=nau(n); r,f,b_y=PD[n]; w=p.shape[1]
    if flip: p=p[:,::-1].copy(); r=w-r
    return st(im,p,k,r,b_y,pl,y)
def eina(L,F0,i,ks,dr):
    """kur stovi pėda i-tame piešinyje: kiekvienas žingsnis – tiek, kiek nupiešta"""
    F=F0
    for q in range(i):
        r,f,_=PD[L[q]]; F+=dr*abs(f-r)*ks(q)
    return F
def kambaryje(q,u):
    if u<EIS: p=nau("mj_1" if u<ON+.17 else "mj_2"); return st(q,p,KM,0 if u<ON+.17 else 5,p.shape[0],MX,GR)
    L=["mj_6","mr_3"]*3; i=min(5,int((u-EIS)*10+1e-3))
    if i>4: return q                                         # jau išėjo: kambarys tuščias
    return zingsnis(q,L[i],eina(L,338.,i,lambda _:KM,1),GR,KM,L[i]=="mj_6")
def mustard1(u):
    on=u>=ON; im=kambarys11(on).copy(); S=SL(3); T_=1 if on else TAMSU
    im=spindulys(im) if on else im
    if on: im=lange(im,lambda q:kambaryje(jung(q),u))
    def fig(n,x,y,k,r=0): p=K2.g(n); h,w=p.shape[:2]; return st(im,p*T_,k,w/2,h/2,x,y,r)
    if u<.12: im=fig(301,136+10*eo(u/.1),937+6*eo(u/.1),.49)
    elif u<ON+.07: v=u-.12; p=K2.g(504); im=st(im,p*T_,.47,p.shape[1]*.5,p.shape[0],164-10*math.exp(-v*18),S+5,-9*math.exp(-v*6)*math.cos(v*16))
    elif u<STEP: im=rankos(im,u)
    elif u<KRT: q=(u-STEP)/(KRT-STEP); p=K2.g(305); im=st(im,p,.44,p.shape[1]*.62,p.shape[0],144-14*q,S+5+3*q,5*q)
    else: w=u-KRT; y=955+150*w+2300*w*w; im=fig(503,112-26*w,y,.46,6+30*w) if y<1330 else im; im=G.fall_lines(im,108,y-62,80*cl(w/.2)) if y<1330 else im
    if u<.8: im=G.glass(im,176,930,u+.03)
    return vaizdas(im,*KAM_M)[0]
def rankos(im,u): return leidziasi(im,1,150,SL(3)+4)
def nusil11(u):
    """paskutiniai kritimo kadrai prie dantisto palangės (u nuo .28), toliau kaip v9"""
    if u>=LAND2: return dantistas9(u)
    q=u/LAND2; im=leidziasi(kambarys11(True).copy(),5,NUSX-3,SL(4)+3-62*(1-q)/(1-.28/LAND2)*.9); return vaizdas(G.fall_lines(im,140,940+236*q*q-60,80),*KAM_O)[0]
# ---------- durys ir kelias prie mašinos: u nuo N[ruby]
DUR,EINA,ZT=.16,.34,4/30.; LK=.258*635*.94/G.lupa(98).shape[0]
def durys(im,a):
    """kairė durų pusė atsidaro į lauką; a 0–1"""
    w=72*(1-.78*a)
    def f(c):
        c.rectangle(609,1118,72,163); g=cairo.LinearGradient(0,1118,0,1281); g.add_color_stop_rgb(0,1,.86,.50); g.add_color_stop_rgb(1,.93,.66,.30); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        P=[(609,1118),(609-w*.9*a-(1-a)*-w,1118+10*a),(609-w*.9*a-(1-a)*-w,1281+14*a),(609,1281)]; c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); G.fill(c,(.27,.29,.36),4)
        m=(P[0][0]+P[1][0])/2; d=abs(P[1][0]-P[0][0])*.28; c.rectangle(m-d,1132+5*a,2*d,134+6*a); c.set_source_rgb(.96,.80,.46); c.fill()
    return pt(im,f)
def Q11(t):
    u=t-G.T["ruby"]; im=G.BG("Q11",lambda:G.full4({(0,1),(0,3),(1,4),(0,4)},cain="cain:o",top="shut",suz=True,m=0,bagp=False)).copy()
    a=es((u-DUR)/.20)*(1-es((u-1.15)/.25)); im=durys(im,a) if a>.02 else im
    if DUR+.12<=u:
        L=["mj_6","mj_7","mj_6","mj_8","mj_6","mj_7","mj_6","mj_8","mj_6"]; n=int((u-EINA)/ZT+1e-3) if u>=EINA else 0; kk=lambda q:.225+.0042*q
        if n<9: im=zingsnis(im,L[n],eina(L,648.,n,kk,-1),1288+4.8*n,kk(n))
        else: m=int((u-EINA-9*ZT)*9)%12; p=G.lupa(98+(m if m<7 else 12-m))[:,::-1]; im=st(im,p,LK,p.shape[1]*.62,p.shape[0],eina(L,648.,8,kk,-1)+6,1328)
    for c_ in (b.don_car("back"),b.dent_car()): im=st(im,c_,.40,958,1010,CX0,G.Y0)
    return G.seat_(G.lamp(im,t),118)
G.Q=Q11
# ---------- visas filmas
def tams(f,v): return lambda u:(TAMSUS.__setitem__(0,v),f(u))[1]
SEG11=[(tams(f,True),d) for f,d in SEG10[:3]]+[(tams(nauj(palange9,True),True),CRK),(tams(nauj(trakst9,True),True),TR),(tams(nuo(N["snap"],True),True),N["crash"]-N["snap"]),(tams(mustard1,False),MT),(tams(lambda u:nusil11(.28+u),False),DL-.28)]+[(tams(f,False),d) for f,d in SEG10[8:]]
PR11=[sum(d for _,d in SEG11[:i]) for i in range(len(SEG11)+1)]; LEN11=PR11[-1]; N11=int(LEN11*30+.5)
def kadras_t(t): i=max(j for j in range(len(SEG11)) if t>=PR11[j]-1e-6); return np.asarray(SEG11[i][0](t-PR11[i])).clip(0,255).astype(np.uint8)
frame=lambda n:kadras_t(n/30+1e-4)
LAIKAI=dict(let=PR11[3],safe=PR11[3]+G9.HIT+G9.SAFE,obv=PR11[3]+G9.HIT+G9.OBV,crack=PR11[4],crash=PR11[6],land=PR11[7]+.10,jump=PR11[9]+.34,hit=PR11[10]+N["hit"]-JP-.07,light=PR11[10]+N["light"]-JP-.07,slide=PR11[11],bag=PR11[11]+FALL,catch=PR11[11]+CATCH,perf=PR11[12],ruby=PR11[12]+N["ruby"]-N["perf"],end=LEN11)
if __name__=="__main__" and AR11:
    if AR11[0]=="laikai": import json; json.dump({k:round(v,3) for k,v in LAIKAI.items()},open("/home/claude/ag/heist/serijos/patikra_4/v11/laikai.json","w")); print(LAIKAI,[round(x,2) for x in PR11])
    else: a,z=(int(x) for x in AR11[1].split("-")); BU.rasyk(frame,AR11[0],a,min(z,N11))
