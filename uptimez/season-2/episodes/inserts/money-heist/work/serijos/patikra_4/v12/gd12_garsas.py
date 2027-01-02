"""Going Down v12 (pirkti garsai, motyvas, BANG garsiausias, Mustard prieš mašiną) ant v11/v10: virvė, tamsa ir atsispyrimas iš naujo; visa kita – v8 garsas perkeltas į naujus laikus, nusileidimai ir krepšys – pagal naujus piešinius.   python3 gd9_garsas.py OUT.wav burbulai.json"""
import sys,json; import numpy as np
L_=json.load(open("/home/claude/ag/heist/serijos/patikra_4/v11/laikai.json"))
def W11(t):
    """v10 filmo laikas -> v11; kambarys su televizoriumi (7,75–10,30) iškirptas"""
    return t if t<5.50 else t+.24 if t<7.60 else None if t<10.30 else t+L_["land"]-10.37
BUR=json.load(open(sys.argv[2])); HV="/home/claude/ag/heist/serijos/patikra_4/"; h=open(HV+"v8/gd8_garsas.py").read()
CRK=1.97; E0=4.26+CRK; D=E0-6.19; DR=9.87+D; OT=DR+.82-.44; PU=DR+.82+(14.47-10.69); KR=PU+2.29; GALAS=KR+(20.99-16.63)
A=[(0,0),(4.95,4.95),(6.19,E0),(14.47,PU),(14.92,PU+.70),(15.16,PU+.88),(15.76,PU+1.42),(16.63,KR),(20.99,GALAS)]     # senas -> naujas
def V10(t):
    """v9 laikas -> v10: virvės scena .08 trumpesnė, tamsa .16 ilgesnė; 0,93–1,86 iš naujo"""
    return t if t<=.93 else None if t<1.855 else t-.08 if t<9.90 else t+.08
MP=lambda t:V10(float(np.interp(t,[a for a,_ in A],[b for _,b in A])))
def RR(x,*L):
    for a,b in L: assert a in x,a; x=x.replace(a,b)
    return x
i=h.index("sys.argv=[\"x\",sys.argv[1]]"); exec(h[:i])
s=RR(s,("exec(src); T=N_; ","exec(src); T=N_; _y=add\ndef _z(a,t,x,g):\n    q=W11(t)\n    if q is not None: _y(a,q,x,g)\n\ndef add(a,t,x,g):\n    q=V10(-t) if t<0 else MP(t)\n    if q is not None: _z(a,q,x,g)\n\ndef _a(a,t,x,g): _z(a,V10(t),x,g)\n\n"),('(S4_+"safe.wav",T["sit"]+.24,.85),',''),('T["sit"]+.90','-(4.26+.35+1.0)'),("add(fx,t,pop(),.14)","None"),('%N_["end"]','%L_["end"]'),
 ("G_=np.maximum(G_,np.clip((x-a)/.03,0,1)*np.clip((b_-x)/.03,0,1))","G_=np.maximum(G_,np.clip((x-MP(a))/.03,0,1)*np.clip((MP(b_)-x)/.03,0,1))"),('C.lounge(mu,T["grab"],r,.5)','C.lounge(mu,T["grab"],MP(r),.5)'))
ZY='''IS_=[(.40,.50,\'snip\'),(1.74,1.80,\'slap\'),(6.33,6.43,\'*\'),(6.85,7.02,\'snap\'),(7.25,7.45,\'glassy\'),(14.74,14.86,\'slap thud *\')]
class Zy(np.ndarray):
    def __array_finalize__(s,o): s.v=getattr(o,"v",None)
def _zy(n,f):
    def g(*a,**k): r=np.asarray(f(*a,**k)).view(Zy); r.v=n; return r
    return g
for n_ in "stretch twang creak scrape knock thud clay snip snap glassy slap clank screech spring".split():
    if n_ in globals(): globals()[n_]=_zy(n_,globals()[n_])
ISM=[]
def ismesti(t,x):
    """kodo garsas, kurio vietoje dabar pirktas"""
    v=getattr(x,"v",None); q=any(a<=t<=b and (n=="*" or v in n.split()) for a,b,n in IS_)
    if q: ISM.append((round(t,2),v))
    return q
_y0=_y
def _y(a,t,x,g):
    if not ismesti(t,x): _y0(a,t,np.asarray(x),g)
'''
NAUJI='''
for q_,g_ in ((4.61,.16),(DR+.38,.16)): _a(fx,q_+.0,step(),g_); _a(fx,q_+.03,cloth(),.18)
_a(fx,4.61+.20,step(),.12); _a(fx,4.61+.22,whoosh(.12,300,1400),.14); _a(fx,4.61+.36,step(),.14); _a(fx,DR+.38+.13,scrape(.10),.10)
_a(fx,4.61+1.22,pk(bp(nz(.34),500,2600)*np.sin(np.pi*tt(.34)/.34)**1.5),.10); _a(fx,E0+.07,step(),.14); _a(fx,E0+.20,step(),.14)
_a(fx,PU+.02,scrape(.55),.12)
for _,t_ in BUR: _y(fx,t_,pop(),.16)
_z(fx,.95,cloth(),.12); _z(fx,1.16,creak(.20,140),.07); _z(fx,1.40,light(),.12); _z(fx,1.55,fallw(.24,1700,800),.10); _z(fx,1.55,whoosh(.28,300,2600),.30); _z(fx,1.63,cloth(),.20); _z(fx,1.80,whoosh(.34,700,3000),.14); _z(fx,1.84,pk(bp(nz(.05),1200,6000)*np.exp(-tt(.05)*70)),.08)
J_=12.27; _z(fx,J_-.34,step(),.12); _z(fx,J_-.22,creak(.14,110),.10); _z(hx,J_-.03,thud(110),.24); _z(fx,J_-.02,whoosh(.20,300,2200),.24)

'''
# ---------- v11
h_=s.index("# 7. kapotas"); e_=s.index('l=T["light"]'); blk=s[h_:e_]; blk=RR(blk,("thud(46),1.05","thud(46),.40"),("clank(),.62","clank(),.0"),("spring(.40,92),.16","spring(.40,92),.0")); s=s[:h_]+blk+s[e_:]
NAUJI+='''
from tema import tema,garsas
c_r=L_["crash"]; slip=lambda:pk(bp(nz(.09),250,1500)*np.sin(np.pi*tt(.09)/.09))*.8+.35*thud(150)[:int(.09*S)]
_y(hx,c_r+.495,pk(np.r_[bp(nz(.012),1500,7000),np.zeros(int(.02*S)),bp(nz(.014),700,4500)]),.80); _y(fx,c_r+.50,light(),.16)
_y(fx,c_r+.56,cloth(),.14); _y(fx,c_r+.84,step(),.20); _y(fx,c_r+.93,scrape(.07),.20); _y(fx,c_r+1.01,fallw(.34,1500,560),.10); _y(fx,c_r+1.01,whoosh(.35,300,2200),.33)
for q_ in (1.28,1.48,1.68): _y(fx,c_r+q_,slip(),.13)
_y(vo,L_["safe"],rd("/home/claude/ag/heist/garsai/filipe_4.wav"),.90)
r_=L_["ruby"]; _y(fx,r_+.08,pk(C.take("rec97",1.25,1.85,1.)),.26); _y(fx,r_+.18,pk(C.take("rec97",1.80,2.60,1.)),.20); _y(fx,r_+1.22,thud(92),.14)
for q_,g_ in ((1,.08),(3,.10),(6,.16),(8,.20),(10,.22)): _y(fx,r_+.30+q_*4/30.,slip(),g_)
'''
k=s.index("# muzika iš namo"); s=s[:k]+NAUJI+s[k:]
a_=s.index("C.lounge(mu,"); b__=s.index("mu*=G_;")
s=s[:a_]+'''C.lounge(mu,2.,8.,.5); mu=pk(bp(mu,260,3600)); LY=np.sqrt(np.mean(mu[np.abs(mu)>1e-3]**2)); import misa
PF=rd("/home/claude/ag/heist/ep1/voices/A7_perfetto_2.wav"); V0=int(15.5*S); k_=np.where(np.abs(vo[V0:int(17.2*S)])>.02)[0]; print("Perfetto.",round(15.5+k_[0]/S,2),round(15.5+k_[-1]/S,2)); M12=round(15.5+k_[-1]/S,2)-.03; M3=L_["ruby"]+.30+11*4/30.-.05
mu=tema(S,len(fx),[(1.90,L_["let"],1,0),(4.56,L_["crack"],1,0),(L_["land"]+.10,L_["jump"],1,0),(L_["light"],L_["bag"],.9,0),(L_["catch"]+.55,M12,.8,0),(M12+.58,M3,.7,0)],LY*1.25)
P=misa.Pirkti(S,len(fx)); d=P.deti; h_t=L_["hit"]
d("G4_cikst",.475,.95,.10,.30); d("G6_delnai",1.785,.95,drive=4.); d("G7_palange",6.385,.70,drive=1.5); d("G7_palange",6.94,.95,drive=2.); _y(hx,6.95,np.asarray(thud(130)),.30)
d("G5_stiklas",7.335,.90,.46,1.75); P.bang(h_t); d("G2_spyruokles",h_t+1.0,.42); d("G18_krepsys",L_["catch"]+.01,1.0,drive=5.); _y(hx,L_["catch"]+.0,np.asarray(whoosh(.05,300,1200)),.05)
P.motyvas("motyvas_12",M12,PF*.95); P.motyvas("motyvas_3",M3,PF*.95); print("išmesta",ISM,"motyvas",M12,M3); misa.baigti(OUT,S,N,fx,hx,mu*.15,vo,P,rng,-15.2)
'''
k=s.index("# 1. čikšt"); s=s[:k]+ZY+s[k:]
sys.path[:0]=["/home/claude/ag/heist/serijos/s3/v11","/home/claude/ag/heist/serijos/bendri"]; sys.argv=["x",sys.argv[1]]
exec(s)
