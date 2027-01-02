"""One Sip v13 garsas: v12 garsas perkeltas į naujus laikus (W13), naujas „Okay.“, puodelis du kartus, sausas gurkšnis, lašas vienas tyloje.   python3 os13_garsas.py OUT.wav"""
import sys,json,numpy as np,soundfile as sf
H13="/home/claude/ag/heist/serijos/s3/"; N13=515
def W13(t):
    """v12 laikas -> v13; None – garsai nauji arba nebėra"""
    if t<2.24: return t
    if t<2.46: return None
    if t<4.06: return t-.25
    if t<5.30: return None                                    # slysta ir lipa: iš naujo
    if t<6.84: return t-.25
    if t<7.80: return t+.25
    if t<8.55: return t
    if t<9.0: return 8.55+(t-8.55)*.66
    if t>14.15: return None                                   # gurkšnis ir lašas: iš naujo
    return t-.15
# naujas „Okay.“ tokio pat garsumo kaip senas
o,r=sf.read(H13+"v6/balsai/okay.wav"); a,r2=sf.read(H13+"v13/balsai/okay_02.wav"); assert r==r2
f_=lambda x:max(np.sqrt((x[i:i+r//5]**2).mean()) for i in range(0,len(x)-r//5,r//50)); a=a*f_(o)/f_(a); sf.write(H13+"v13/balsai/okay_13.wav",a*min(1,.98/np.abs(a).max()),r); print("okay",round(len(a)/r,2),"piko",round(float(np.abs(a).max()),2))
s=open(H13+"v12/os12_garsas.py").read()
def RR_(x,*L):
    for a,b in L: assert x.count(a)>=1,a; x=x.replace(a,b)
    return x
s=RR_(s,("if not ismesti(t,x): _b(a,t,np.asarray(x),g)","q=None if ismesti(t,x) else W13(t)\n    if q is not None: _b(a,q,np.asarray(x),g)"),("for _,t_ in BUR: _a(fx,t_,pop(),.16)","for _,t_ in BUR: _b(fx,t_,pop(),.16)"),('int(520/30*S)','int(N13/30*S)'),('B_=dict(BUR);','B_=dict(BUR);'))
i=s.index("GALAS_='''"); s=s[:i]+"""GALAS_='''C.lounge(mu,1.,8.,.5); mu=pk(bp(mu,260,3600)); B_=dict(BUR); LY=np.sqrt(np.mean(mu[np.abs(mu)>1e-3]**2))*1.25
M12,M3=2.10,2.50
mu=tema(S,len(fx),[(0.,M12,1,0),(3.31,5.65,1,0),(7.42,B_["Basta!"],1,0),(9.87,B_["Okay."],1,0)],LY)
n_=lambda a,t,x,g:_b(a,t,np.asarray(x),g)
n_(fx,3.83,slide(.15),.26); n_(H_,3.97,thud(120),.20)
for t_ in (4.20,4.46,4.74): n_(fx,t_-.05,cloth9(),.16); n_(fx,t_+.02,creak(.14,150),.08)
n_(fx,6.60,light(),.10); n_(fx,7.07,clay(),.07); n_(fx,7.13,clay(),.05)
def gurksnis(d):
    "sausas gurkšnis iš beveik tuščio puodelio: oras ir burbuliukai"
    q=tt(d); h=pk(bp(nz(d),1500,5200))*.55+pk(bp(nz(d),420,1100))*.45; e=np.minimum(1,q/.05)*np.minimum(1,(d-q)/.05)*(.55+.45*q/d); y=h*e*(.62+.38*np.sin(2*np.pi*np.cumsum(20+22*q/d)/S)); rg=np.random.default_rng(7); t=.03
    while t<d-.07:
        L=int(.045*S); z=tt(.045); k=int(t*S); f=rg.uniform(420,1500)*(1+.5*t/d); y[k:k+L]+=np.sin(2*np.pi*np.cumsum(f*(1+.9*z/.045))/S)*np.exp(-z*75)*np.minimum(1,z/.003)*rg.uniform(.35,.85); t+=rg.uniform(.022,.048)
    return pk(y)
n_(fx,14.02,whoosh(.16,250,900),.05); n_(H_,14.16,gurksnis(.62),.62); n_(H_,16.20,drop(),.62)
P=misa.Pirkti(S,len(fx)); d=P.deti; VR=dict(a=1.0,b=1.3,drive=3.); TY=dict(a=.30,b=.65,drive=2.)
d("G3_virve",.40,.50,**VR); d("G8_stalas",.50,.34,.14,.60); d("G3_virve",2.31,.26,**TY); d("G8_stalas",2.34,.42,.14,.60); d("G8_stalas",2.70,.30,.50,.70)
d("G3_virve",3.33,.45,**VR); d("G8_stalas",3.36,.52,.14,.62); d("G8_stalas",3.72,.36,.50,.70); d("G3_virve",3.97,.46,**VR); d("G3_virve",4.46,.40,**TY)
d("G8_stalas",5.21,.44,.14,.50); d("G3_virve",5.20,.30,**TY); d("G8_stalas",5.48,.85,.10,.75,drive=1.6); d("G3_virve",5.47,.60,**VR); d("G9_puodelis",6.10,.62,drive=1.5)
d("G9_puodelis",6.895,.60,drive=1.5); d("G9_puodelis",7.025,.40,0.,.16); d("G8_stalas",7.28,.55,.14,.62); d("G3_virve",7.42,.36,**VR); d("G3_virve",8.0,.52,**VR); d("G3_virve",8.56,.52,.90,1.35,3.)
d("G3_virve",10.08,.55,**VR); d("G3_virve",10.40,.52,**TY); d("G3_virve",10.89,.22,**TY); d("G3_virve",11.31,.34,**VR); d("G4_cikst",11.87,.95,.10,.30)
PF=rd(EP+"A7_perfetto_2.wav"); P.motyvas("motyvas_12",M12,PF); P.motyvas("motyvas_3",M3,PF)
print("išmesta",ISM); a=misa.baigti(OUT0,S,N,fx,H_,mu*.15,vo,P,rng,-14.9); a=misa.riba(a,S,10**(-2.7/20)); print(misa.lufs(a,S,OUT0))
'''
"""+s[s.index("k=h.rindex("):]
s=RR_(s,("k=h.rindex(","h=h.replace('okay.wav\\\\\",12.0','okay.wav\\\\\",12.0'); k=h.rindex("))
s=s.replace("sys.argv=[\"x\",sys.argv[1]]; exec(h)","exec_=rd_ok; sys.argv=[\"x\",sys.argv[1]]; exec(h)")
OKF=H13+"v13/balsai/okay_13.wav"; _r=sf.read
def skaito(p,*a,**k): return _r(OKF if str(p).endswith("okay.wav") else p,*a,**k)
sf.read=skaito; rd_ok=1
exec(s)
