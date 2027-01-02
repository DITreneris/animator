"""Virvės dėsnis 3 ir 4 serijai: viena virvė, pastovus ilgis. Po kirpimo visas gabalas nuo žirklių per Pam palangę iki jo kumščio (U) lieka jo.
Ji atsileidžia, persirita per palangę, nukrinta pro jį ir krinta kartu. Kodas piešia virvę virš kumščio ir po kojomis; figūra – sveikas piešinys.
Pozos: 1–8 – nauji/virve8_* (pirmas lapas), 11–18 – nauji/suolis8_1..8 (antras lapas: 11 stovi, 12 atsispiria, 13 trūktelėjimas, 14 kabo, 15 žiūri į galą, 16 šypsosi, 17 krinta, 18 paleidžia ranką)."""
import sys; sys.path.insert(0,"/home/claude/ag/heist/serijos/s3/v9")
from os9_film import *
K8=.262; D8="/home/claude/ag/heist/serijos/nauji/virve8_%d.png"; J8=json.load(open("/home/claude/ag/heist/serijos/nauji/virve8.json"))
POZ8={1:((353,158),(351,128)),2:((341,160),(342,130)),3:((339,158),(336,127)),5:((353,158),(351,128)),6:((322,176),(321,148)),8:((440,183),None)}      # kumštis (8: atviras delnas), virvės ašis kumščio viršuje
POZ8.update({11:((440,232),(441,207)),12:((430,140),(428,112)),13:((386,110),(384,85)),14:((332,158),(330,131)),15:((314,145),(313,116)),16:((305,145),(304,116)),17:((286,190),(287,161)),18:((246,188),(235,166))})
_ja=json.load(open("/home/claude/ag/heist/serijos/nauji/suolis8.json")); UOD={int(k):(v["uodega"][0],v["uodega"][1],v["uodega"][2],v["uodega"][1]-20) for k,v in J8.items() if v}; UOD.update({int(k)+10:tuple(v) for k,v in _ja.items()})
@once
def p8(n): a=cv2.imread(D8%n if n<10 else D8.replace("virve8_","suolis8_")%(n-10),-1).astype(np.float32); al=a[...,3:]/255; return np.dstack([a[...,:3]*al,al]).astype(np.float32),1.
def ilgio(P,L):
    """kelias P, nupjautas ties ilgiu L"""
    O=[P[0]]; s=0.
    for a,b in zip(P,P[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1])
        if s+d>=L: u=(L-s)/max(d,1e-9); return O+[(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)]
        O.append(b); s+=d
    return O
def ieskok(f,L,a,b):
    """f(A) ilgis auga su A: randa A, kai ilgis L"""
    for _ in range(26):
        m=(a+b)/2
        if ilg(f(m))<L: a=m
        else: b=m
    return f(b)
H0=(118.,440.); U=168.                                       # gabalas nuo jo kumščio iki žirklių
FT=lambda n,h:(h[0]+(POZ8[n][1][0]-POZ8[n][0][0])*K8,h[1]+(POZ8[n][1][1]-POZ8[n][0][1])*K8)
def nusvyra(f,e,L,g=1.,ban=0.):
    """atsileidusi virvė nuo kumščio f iki galo e: lanku per kumštį, nusvyra savo svoriu, kiek leidžia ilgis L; g 0 – dar tiesi, 1 – visai laisva; ban – banga"""
    S=np.linspace(0,1,61)
    def q(B): return [(f[0]+(e[0]-f[0])*(s*(1-g)+(1-(1-s)**2.4)*g)+ban*math.sin(s*9)*math.sin(math.pi*s),f[1]+(e[1]-f[1])*s**(1+.6*g)+B*4*s*(1-s)-23*g*math.sin(math.pi*min(s/.30,1))) for s in S]
    return ieskok(q,L,0,200.)
def ant_palanges(f,lauke,k=0.):
    """virvė dar eina per palangę; lauke – kiek jos jau išslydę (nuo f iki krašto), likusi dalis guli ant palangės ir stalo krašto"""
    d=math.hypot(EDGE[0]-f[0],EDGE[1]-f[1]); P=nusvyra(f,EDGE,max(lauke,d),cl((lauke-d)/40),6*math.sin(math.pi*cl((lauke-d)/(U-d)))); v=U-max(lauke,d); return P+ilgio([EDGE,(171,360.2),(208,360.2),(214,352),(236,338.5),(300,338.5)],max(v,.1))[1:]
def kilpa(f,e,L):
    """galas jau laisvas: lankas per kumštį, tiesiai žemyn, apačioje kilpa ir aukštyn iki krintančio galo; kai galas pasiveja kilpos dugną, lieka tik persvertas lankas"""
    w=24.; r=max((e[0]-f[0]-w)/2,.5); n=np.linspace(0,math.pi,17); A_=[(f[0]+w/2-w/2*math.cos(a),f[1]-12*math.sin(a)) for a in n]
    def q(y):
        if y<=e[1]+1: return A_+[(f[0]+w,y)]
        return A_+[(f[0]+w,y-r)]+[(f[0]+w+r-r*math.cos(a),y-r+r*math.sin(a)) for a in n[1:]]+[e]
    la=ilg(A_); y=f[1]+L-la
    if y<=e[1]+1: P=q(y)
    else: P=ieskok(q,L,max(f[1],e[1])+1,f[1]+L)
    o=[P[0]]
    for a,b in zip(P,P[1:]): m=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/4)); o+=[(a[0]+(b[0]-a[0])*k/m,a[1]+(b[1]-a[1])*k/m) for k in range(1,m+1)]
    return ilgio(o,L) if ilg(o)>L else o
def laisva(f,e,ban=0.,t=0.):
    """virvė laisva: nuo kumščio lanku iki galo e; ban – raitymasis"""
    def g(A):
        P=bez(f,((f[0]+1,f[1]-A),(e[0]-2*(e[1]>f[1]),e[1]-A),e),n=44); m=len(P)
        return [(x+ban*math.sin(i/m*7.5-t*16)*math.sin(math.pi*i/m),y) for i,(x,y) in enumerate(P)]
    return ieskok(g,U,-60. if e[1]<f[1]-U*.8 else 0.,260.)
def uodega(n,h,rot=0.,lag=0.,viso=None):
    """laisvas galas po ranka; viso – kiek virvės nuo kumščio viršaus žemyn (ilgis pastovus)"""
    ax,ay,ux,uy=UOD[n]; (hx,hy),tp=POZ8[n]; Z=lambda x,y:tuple(np.add(h,sukis((x-hx)*K8,(y-hy)*K8,rot))); d=math.hypot(ax-ux,ay-uy); u=((ax-ux)/d,(ay-uy)/d); b=Z(ax-u[0]*4,ay-u[1]*4); u=sukis(*u,rot); L=(LT-151. if viso is None else viso)-math.hypot(ax-tp[0],ay-tp[1])*K8; g=.2 if n<18 else .06; x0=b[0]-4 if n<18 else b[0]-20; y0=b[1]
    return ilgio(bez(b,((b[0]+u[0]*L*g,b[1]+u[1]*L*g),(x0+lag*.4,y0+L*(.4 if n<18 else .1)),(x0+1+lag*.6,y0+L*.6)),((x0+2+lag*.75,y0+L*.75),(x0+4+lag,y0+L*.88),(x0+3+lag,y0+L*1.15))),L)
def piesk(K,n,h,P,rot=0.,lag=0.,per=False):
    """P – virvė nuo kumščio iki nukirpto galo; per – jos dalis ant palangės, prieš sieną"""
    T_=uodega(n,h,rot,lag) if n in UOD else None; e,e0=P[-1],P[-3]; d=math.hypot(e[0]-e0[0],e[1]-e0[1]) or 1
    K.paint(lambda c:(T_ and (kutas(c,*T_[-1],0,8),virve(c,T_)),kutas(c,*e,(e[0]-e0[0])/d*8,(e[1]-e0[1])/d*8),virve(c,P))); K.stick(p8(n),K8,*POZ8[n][0],*h,rot); f=P[0]; i=next((i for i,q in enumerate(P) if q[0]>f[0]+14),None)
    if i is not None and not per: Q=P[max(0,i-1):]; K.paint(lambda c:(kutas(c,*e,(e[0]-e0[0])/d*8,(e[1]-e0[1])/d*8),virve(c,Q)))       # laisva dalis nukrinta priešais jį, dešiniau rankos
    return K
def kabo10(K,n,h,X,rot=0.,A=0.,lag=0.,st=0.,w=RW,sukasi=True):
    """nenukirpta virvė: mazgas – palangė – kumštis, žemiau tiek, kiek lieka iš LT"""
    (hx,hy),(tx,ty)=POZ8[n]; f=tuple(np.add(h,sukis((tx-hx)*K8,(ty-hy)*K8,rot))); v=virves_taskai(X,f,A); T_=uodega(n,h,rot,lag,LT+st-ilg(virves_taskai(X,f)))
    K.paint(lambda c:(kutas(c,*T_[-1],0,8),virve(c,T_),virve(c,v,w))); rysys(K,X); LOG.update(h=f,X=float(X),virsus=ilg(v),galas=None,ybaig=T_[-1][1],st=st); return K.stick(p8(n),K8,hx,hy,*h,rot)
