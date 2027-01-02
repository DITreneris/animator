"""Going Down v14 garsas (iš v13; pabaigoje tema grįžta į pradžią): v12 garsas perkeltas į naujus laikus (W13), kur judesys naujas – nauji garsai.   python3 gd13_garsas.py OUT.wav"""
import sys,json,numpy as np
H13="/home/claude/ag/heist/serijos/patikra_4/"; K=json.load(open(H13+"v13/laikai.json")); N13=588
_A=[(1.78,K["grab"]),(6.56,K["luzta"]-.01),(6.57,K["luzta"]),(8.32,K["fall"]+.01),(9.16,K["land"]),(10.72,K["burna"]),(10.84,K["burna"]+.24),(11.06,K["jump"]),(13.38,K["slide"]),(13.98,K["tip"]),(14.26,K["bag"]),(14.80,K["catch"]),(15.67,K["perf"]),(20.03,K["end"]),(22.,K["end"]+1.97)]
def W13(t,balsas=False):
    """v12 laikas -> v13; None – toje vietoje garsai nauji"""
    if t<.93: return t
    if t<1.765: return None
    if 2.56<=t<4.17 and not balsas: return None                # purtymas
    if 6.50<t<6.57: t=6.57
    if 8.50<=t<9.15: return None                              # Mustard žingsniai
    return float(np.interp(t,[a for a,_ in _A],[b for _,b in _A]))
s=open(H13+"v12/gd12_garsas.py").read()
def RR_(x,*L):
    for a,b in L: assert x.count(a)==1,(x.count(a),a); x=x.replace(a,b)
    return x
i=s.index("M12=round(15.5+"); 
s=RR_(s,('    if not ismesti(t,x): _y0(a,t,np.asarray(x),g)\n','    q=None if ismesti(t,x) else W13(t,a is vo)\n    if q is not None: _y0(a,q,np.asarray(x),g)\n'),
 ('for _,t_ in BUR: _y(fx,t_,pop(),.16)','for _,t_ in BUR: _y0(fx,W13(t_,True),pop(),.16)'),
 ("V0=int(15.5*S); k_=np.where(np.abs(vo[V0:int(17.2*S)])>.02)[0]",'V0=int((K["perf"]-.1)*S); k_=np.where(np.abs(vo[V0:int((K["ruby"]+.05)*S)])>.02)[0]'),
 ('print("Perfetto.",round(15.5+k_[0]/S,2),round(15.5+k_[-1]/S,2)); M12=round(15.5+k_[-1]/S,2)-.03; M3=L_["ruby"]+.30+11*4/30.-.05','q0=K["perf"]-.1; print("Perfetto.",round(q0+k_[0]/S,2),round(q0+k_[-1]/S,2)); M12=round(q0+k_[-1]/S,2)-.03; M3=K["ruby"]+.30+11*4/30.-.05'),
 ('[(1.90,L_["let"],1,0),(4.56,L_["crack"],1,0),(L_["land"]+.10,L_["jump"],1,0),(L_["light"],L_["bag"],.9,0),(L_["catch"]+.55,M12,.8,0),(M12+.58,M3,.7,0)]','[(K["grab"]+.12,K["let"],1,0),(K["let"]+.38,K["crack"],1,0),(K["land"]+.10,K["jump"],1,0),(K["light"],K["bag"],.9,0),(K["catch"]+.62,M12,.8,0),(M12+.58,M3,.7,0),(M3+.90,N13/30.,1.15,0)]'),
 ('h_t=L_["hit"]','h_t=K["hit"]+.01'))
a=s.index('d("G4_cikst",.475'); b=s.index('P.motyvas("motyvas_12"')
s=s[:a]+'''d("G4_cikst",.475,.95,.10,.30); d("G6_delnai",K["grab"]+.005,.95,drive=4.); d("G7_palange",K["crack"]+.015,.70,drive=1.5); d("G7_palange",K["snap"]+.01,.95,drive=2.); _y0(hx,K["snap"]+.02,np.asarray(thud(130)),.30)
d("G5_stiklas",K["crash"]+.025,.90,.46,1.75); P.bang(h_t); d("G2_spyruokles",h_t+1.0,.42); c_=K["catch"]; d("G18_krepsys",c_+.01,1.0,drive=5.); _y0(hx,c_,np.asarray(whoosh(.05,300,1200)),.05); _y0(hx,c_+.40,np.asarray(thud(62)),.42); _y0(fx,c_+.36,np.asarray(creak(.22,84)),.20); _y0(fx,c_+.56,np.asarray(cloth()),.22)
n_=lambda a,t,x,g:_y0(a,t,np.asarray(x),g); r=K["rope"]
n_(fx,r+.02,whoosh(.18,500,2600),.14); n_(fx,r+.05,cloth(),.14); n_(hx,K["kulnai"],step(),.30); n_(fx,K["kulnai"]+.01,scrape(.08),.20); n_(fx,r+.24,cloth(),.10); n_(fx,K["slysta"]-.03,scrape(.10),.30); n_(fx,K["slysta"]+.02,whoosh(.17,300,2600),.30); n_(fx,K["grab"]+.10,whoosh(.34,700,3000),.14)
k=K["krato"]
for a_,g_ in ((.08,.12),(.53,.26),(1.04,.46)): n_(fx,k+a_,cloth(),g_); n_(fx,k+a_-.06,whoosh(.12,300,1500),g_*.9)
n_(fx,k+.36,cloth(),.10); n_(fx,k+.84,whoosh(.16,400,2400),.26); n_(hx,k+.555,thud(120),.16); n_(hx,k+1.065,thud(84),.40); n_(fx,k+1.08,creak(.20,120),.22); n_(fx,k+1.33,cloth(),.14)
n_(fx,K["crack"]+.20,creak(.22,96),.16)
for q_ in (.10,.30,.48): n_(fx,K["crash"]+.72+q_,slip(),.13)
n_(fx,K["ruby"]+2.69,slip(),.16); n_(fx,K["ruby"]+2.35,cloth(),.08); n_(fx,K["burna"],cloth(),.16); n_(fx,K["burna"]+.02,step(),.12); n_(fx,K["slide"]+.05,creak(.50,118),.16); n_(fx,K["tip"]-.06,cloth(),.12)
'''+s[b:]
s=RR_(s,('print("išmesta"','L_["end"]; print("išmesta"'))
s=s.replace("L_=json.load(open(","L_=json.load(open(",1); j=s.index("\n",s.index("L_=json.load(")); s=s[:j]+'\nL_["end"]=N13/30.'+s[j:]
sys.argv=["x",sys.argv[1],H13+"v13/bur12.json"]; exec(s)
