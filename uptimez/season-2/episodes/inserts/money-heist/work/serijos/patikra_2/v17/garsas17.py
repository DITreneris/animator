"""Going Up v14: be Vale (liftas pasiduoda po trijų mygtuko smūgių), pirkti garsai, gago motyvas, tema. Kita kaip garsas13/12. The sound for film12.py: garsas11 laid again on the new clock, the five new places with their own sounds.   . /tmp/cv/env.sh; python3 garsas12.py OUT.wav"""
import json; _J=json.load(open("/home/claude/ag/heist/serijos/patikra_2/v17/laikai.json")); P1,P2,P3,P4,P5=(_J["start"][k] for k in "12345"); P7=_J["start"]["6"]; PE,RL,LG,LL=(_J[k] for k in ("PE","RL","LG","LL"))
def _new(t):
    d=0.
    for a,b,n in _J["segs"]:
        if t<a: break
        if t<b: return a+d+(t-a)*n/(b-a)
        d+=n-(b-a)
    return t+d
import sys,types,math; M=types.ModuleType("laikas"); M.LEN=_J['N']/30.; M.OUT_=0.; M.film=_new; sys.modules["laikas"]=M
F="/home/claude/ag/heist/serijos/s2/garsas.py"; _t=open(F).read(); __file__=F; exec(compile(_t[:_t.index("# the bag\n")],F,"exec")); i=_t.index("servo=lambda d,a_,b_:"); exec(_t[_t.index("def creak("):_t.index("\n",_t.index("beep=lambda"))]); exec(_t[i:_t.index("(tt(d))",i)+7]); import os; sys.modules["laikas"]=M
sys.path[:0]=["/home/claude/ag/heist/serijos/s3/v11","/home/claude/ag/heist/serijos/bendri"]; import misa; P=misa.Pirkti(S,len(fx)); LF=dict(a=.14,b=.60,drive=1.5)
L=lambda t,d,g,a=500,b=3200: add(fx,t,whoosh(d,a,b),g); sn=lambda t,d,g,a,b,k: add(fx,t,pk(bp(nz(d),a,b))*np.exp(-tt(d)*k),g); ST=lambda *T: [add(fx,t,step(),.18) for t in T]
def lift(a,b,f0,f1,hit=True,g=.16): add(fx,a,motor(b-a,f0,f1),g); L(a,b-a+.06,.26); hit and P.deti("G11_liftas",FT(b),hit if hit is not True else .42,**LF)
def at(t,a,g_): i=int(t*S); fx[i:i+len(a)]+=a*g_
def doors(t): add(fx,t,pk(bp(nz(.14),400,2400)*np.sin(np.pi*tt(.14)/.14)**2),.09); add(fx,t+.12,thud(150),.08)
# 1 the bag: thrown, caught, put down
WH_=whoosh(.37,400,2600)*.34; k_=int(.15*S); fx[:len(WH_)-k_]+=WH_[k_:]; at(M.LEN-.15,WH_,1.); P.deti("G18_krepsys",FT(.21),1.0,drive=4.); sn(.21,.16,.18,1500,6000,24); sn(.44,.14,.10,500,2400,20); P.deti("G18_krepsys",FT(.59),.42,drive=3.)
doors(1.34); lift(1.44,1.74,110,70); doors(1.74); ST(1.86,1.94,2.02,2.10); add(fx,2.12,thud(110),.12); doors(2.03); lift(2.16,2.66,150,60,False,.13); P.deti("G11_liftas",FT(2.60)+.02,.26,**LF)
# 2 the street door
E0=FT(2.60)
def en(u,a,g_): i=int((E0+u)*S); fx[i:i+len(a)]+=a*g_
en(.02,pk(C.take("rec97",1.25,1.85,1.)),.40); en(.16,pk(C.take("rec97",1.80,2.60,1.)),.30); [en(u,step(),.20) for u in (.28,.47,.66)]; en(.82,thud(92),.26); ST(3.72,3.82,3.92,4.0)
# 3 the dentist
add(fx,4.18,light(),.16); add(fx,4.24,ding,.14); add(fx,4.64,drill(.34),.34); add(fx,4.98,drill(.26),.16); L(5.04,.14,.20,700,3600); add(fx,5.18,thud(105),.20)
for t in (5.33,5.47,5.60): add(fx,t,thud(170),.34); add(fx,t,light(),.22)
lift(5.62,5.82,90,230,False,.20)
q=tt(.34); add(fx,5.99,pk(np.sin(2*np.pi*np.cumsum(330-150*q/.34)/S))*np.exp(-q*6)*np.minimum(1,q/.02),.16)                                                          # he sinks
# 4 the television, Shh!; it creeps; Vale
lift(6.34,6.48,80,190); doors(6.48); add(fx,6.72,thud(95),.28); q=pk(bp(nz(1.5),350,2400))*(.55+.45*np.sin(2*np.pi*3.7*tt(1.5)))*(.6+.4*np.sin(2*np.pi*1.3*tt(1.5))); add(fx,6.48,q*np.minimum(1,(1.5-tt(1.5))/.3),.035)
d=.62; q=tt(d); add(vo,6.76,pk(bp(nz(d),2000,7000)*np.minimum(1,q/.05)*np.exp(-np.maximum(0,q-.32)*11)),.42); pass
# po „Shh!“: liftas šliaužia, jis tris kartus trenkia mygtuką, variklis springsta
at(P2,motor(.55,58,64),.12)
for x in (.05,.19,.32,.45): q=tt(.12); at(P2+x,pk(bp(sg.sawtooth(2*np.pi*(310+60*q/.12+rng.integers(-30,30))*q)*(.5+.5*np.sin(2*np.pi*31*q)),300,2400))*np.sin(np.pi*q/.12),.10)
for x in (.333,.467,.60): at(P2+x,thud(170),.40); at(P2+x,light(),.26)
at(P2+.655,pk(motor(.17,70,40)),.14); at(P2+.75,pk(ring(((1900,.5),(2900,.3)),.05,80)),.30)
# 5 it drops, it flies; the handshake
add(fx,10.90,motor(.16,150,80),.16); P.deti("G11_liftas",FT(11.06),.78,**LF); q=tt(.18); add(fx,10.90,pk(np.sin(2*np.pi*(900-500*q/.18)*q)*np.sin(np.pi*q/.18)),.09); lift(11.14,11.42,80,210,.62); add(fx,11.66,thud(95),.24); doors(11.44)
ST(11.68,11.75); P.deti("G6_delnai",P5+.005,.95,drive=4.); at(P5+.20,pk(bp(nz(.27),700,2600)*np.sin(np.pi*tt(.27)/.27)**.5),.10); [at(P5+u,step(),.18) for u in (.20,.27,.33,.40)]; at(P5+.47,thud(100),.18)
for k in range(5): add(fx,12.62+k*.20,pk(bp(nz(.08),600,2600))*np.exp(-tt(.08)*40),.30)
ST(13.62,13.69,13.76); add(fx,13.82,thud(110),.16); doors(13.80); lift(13.90,14.16,90,180); add(fx,14.18,ding,.24); doors(14.18); add(fx,14.40,thud(95),.20)
# 6 the scan, Zero results., the fright
for k in range(6): q=tt(.07); add(fx,14.46+k*.148,np.sin(2*np.pi*(900+140*k)*q)*np.hanning(len(q)),.11)
q=tt(.90); add(fx,14.44,np.sin(2*np.pi*(240+120*np.sin(2*np.pi*1.3*q))*q)*np.sin(np.pi*q/.90),.05); L(15.50,.14,.16,700,3600); add(fx,15.66,thud(105),.22); sn(15.80,.22,.08,500,2600,14)
# 7 the theft
ST(16.34,16.43,16.52,16.61,16.70); add(fx,16.84,pk(bp(nz(.14),600,3200)*np.sin(np.pi*tt(.14)/.14)**2),.10); add(fx,17.10,servo(.14,420,760),.14); add(fx,17.46,servo(.11,760,300),.14); add(fx,17.54,pk(ring(((1900,.5),(2900,.3)),.05,80)),.22); pass
at(P3,pk(bp(nz(.06),900,4000))*np.exp(-tt(.06)*55),.24); at(P3+.13,creak(.28,122),.24); at(P3+.28,creak(.14,150),.14); at(P3+.40,pk(bp(nz(.16),500,2600)*np.sin(np.pi*tt(.16)/.16)**2),.30); at(P3+.40,thud(150),.20)
at(P3+.53,whoosh(.16,500,2600),.10); sn(18.40,.12,.16,400,2200,26); at(P7+.01,thud(120),.14); at(P7+.20,servo(.08,300,620),.13); at(P7+.80,servo(.08,620,300),.10)          # the camera goes left, he hugs the bag; its eye: nothing else sounds from .20 to .88
for u in (1.07,1.14,1.20): at(P7+u,step(),.18)
at(P4+.02,thud(110),.12)
# 8 the mirror
at(PE,pk(bp(nz(.22),400,2400)*np.sin(np.pi*tt(.22)/.22)**2)[int(.05*S):],.14); at(PE+.20,thud(150),.18); at(PE+LG,motor(LL-LG,110,56),.07); at(PE+.20,whoosh(1.20,220,1500),.18)          # the door, the lift, the camera
for u in (1.05,1.17): at(PE+u,pk(bp(nz(.05),900,3800))*np.exp(-tt(.05)*50),.08)
P.deti("G11_liftas",PE+LL,.09,**LF)
for n,t,g in (("guard",.52,.80),("vote",12.48,.95),("zero",15.42,.75)): a=rd("/home/claude/ag/heist/serijos/patikra_2/v9/balsai/vote.wav" if n=="vote" else "/home/claude/ag/heist/serijos/patikra_2/v12/balsai/%s.wav"%n if n in ("guard","vale") else H+n+".wav"); t=FT(t); i=int(t*S); vo[i:i+len(a)]+=a*g
a=rd(H+"ruby.wav"); i=int((PE+RL)*S); a=a[:len(vo)-i]; vo[i:i+len(a)]+=a*.88; print("Perfect.",PE+RL,len(a)/S)
a=rd("/home/claude/ag/heist/ep1/voices/A1_perfetto.wav"); e=np.where(np.abs(a)>.03)[0]; a=a[max(0,e[0]-480):e[-1]+1200]; i=int((P4+.21)*S); vo[i:i+len(a)]+=a*.90
for t in (FT(.50),FT(6.72),FT(12.46),FT(15.40),P4+.20,PE+RL-.03): at(math.ceil(t*30-.02)/30,pop(),.15)          # every bubble's first picture

def _lounge_level():
    m_=np.zeros(len(fx)); C.lounge(m_,FT(1.44),M.LEN-.02,.5); m_=pk(bp(m_,260,3600))*.15; return np.sqrt(np.mean(m_[np.abs(m_)>1e-5]**2))
# the theme (Runway, 2 Jan): 120 BPM, bars of 2 s from 0; each piece stops on a bar's first beat, exactly on its joke
_old=_lounge_level(); from tema import tema
E_=M.LEN; PFT=P4+.21; M12,M3=PFT+.66,PE+RL+.74
mu=tema(S,len(fx),[(FT(1.44),FT(2.42),1,0),(FT(5.0),FT(10.90),1,0),(FT(11.14),FT(14.42),1,0),(FT(15.66),FT(16.60),.9,0),(M12+.56,M3,.6,0)],_old*1.25)
PF=rd("/home/claude/ag/heist/ep1/voices/A1_perfetto.wav")*.90; P.motyvas("motyvas_12",M12,PF); P.motyvas("motyvas_3",M3-.05,PF); print("motyvas",round(M12,2),round(M3,2),"pabaiga",round(E_,2))
x_=int(.05*S); P.mx[N-x_:N]*=np.linspace(1,0,x_); P.mx[N:]=0; P.gx[N:]=0; mu[N-x_:]*=0
misa.baigti(OUT,S,N+x_,fx,np.zeros_like(fx),mu,vo,P,rng); w_,_r=sf.read(OUT); sf.write(OUT,w_[:N],S,subtype="PCM_24")          # no fade at the seam: the whoosh runs over it
