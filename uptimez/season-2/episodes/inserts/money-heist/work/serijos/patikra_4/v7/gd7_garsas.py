"""Going Down v6: garsas perdėliotas pagal gd6_film.py laikus (N), ne suspaustas. 0 kreditų.   . /tmp/cv/env.sh; python3 gd6_garsas.py OUT.wav"""
import sys,re,ast,subprocess; OUT=sys.argv[1]; HR="/home/claude/ag/heist/serijos/"; sys.argv=["x",OUT]
N_=eval(re.search(r"^N=(dict\(.*\))$",open(HR+"patikra_4/v6/gd6_film.py").read(),re.M).group(1)); src=open(HR+"s4/gd_garsas.py").read().split("# Pam\n")[0].replace("int(23.1*S)","int(%.2f*S)"%N_["end"]); exec(src); T=N_; hx=np.zeros_like(fx)
def stretch(d,f0,f1): q=tt(d); f=f0*(f1/f0)**(q/d); return pk(bp(sg.sawtooth(2*np.pi*np.cumsum(f)/S)*(.5+.5*np.sin(2*np.pi*np.cumsum(14+30*q/d)/S))**2,260,3000))*np.minimum(1,q/.03)*np.minimum(1,(d-q)/.02)
slap=lambda:pk(bp(nz(.09),300,2200)*np.exp(-tt(.09)*40)); scrape=lambda d:pk(bp(nz(d),180,1300)*(.6+.4*np.sin(2*np.pi*31*tt(d)))*np.sin(np.pi*tt(d)/d)**.7); spring=lambda d,f:(lambda q:pk(np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*6*q)*np.exp(-q*5)))/S)*np.exp(-q*7)))(tt(d)); cloth=lambda:pk(bp(nz(.16),500,2600)*np.sin(np.pi*tt(.16)/.16)**2)
# 1. čikšt, tyla, kritimas
add(fx,.02,creak(.26,150),.12); add(fx,.30,pk(ring(((2900,.5),(4100,.3)),.10,40)),.10); add(hx,.43,snip(),.80); add(fx,.50,whoosh(.28,500,3600),.28)
add(fx,T["ziuri"],whoosh(.10,300,1400),.12); add(fx,T["ziuri"]+.12,whoosh(.10,300,1400),.10); add(fx,T["krinta"],fallw(.33,1600,620),.11); add(fx,T["krinta"],whoosh(.36,300,2600),.34); add(fx,1.72,light(),.12)
# 2. Cain
g=T["grab"]; add(hx,g,slap(),.62); add(hx,g+.01,thud(76),.40); add(fx,g+.03,creak(.40,88),.22); add(fx,g+.02,scrape(.16),.26); add(fx,g+.28,scrape(.16),.12); add(fx,g+.06,whoosh(.40,250,1500),.12)
for i in range(4): a=T["krato"]+i*.40; add(fx,a+.05,whoosh(.15,400,2000),.20); add(fx,a+.24,whoosh(.14,250,1500),.24); add(hx,a+.33,slap()+.7*thud(88)[:int(.09*S)],.28)
add(fx,T["let"],pop(),.12); add(fx,T["let"]+.05,whoosh(.31,300,2200),.34); add(fx,T["let"]+.03,fallw(.30),.08)
# 3, 4. Vale palangė
s_=T["sit"]; add(hx,s_,thud(84),.62); add(fx,s_+.01,creak(.16,120),.20); add(fx,s_+.10,cloth(),.10); add(hx,s_+.32,thud(120),.24); add(fx,s_+.16,light(),.08)
c_=T["crack"]; add(hx,c_,pk(bp(nz(.09),900,6000)*np.exp(-tt(.09)*45)),1.0); add(hx,c_,thud(140),.30); add(fx,c_+.06,creak(.16,95),.14); add(hx,T["svyra"],creak(.18,70),.40); add(hx,T["svyra"]+.11,thud(105),.40); add(fx,T["svyra"]+.02,scrape(.17),.36); add(fx,T["griebia"],scrape(.14),.30); add(fx,T["griebia"]+.04,step(),.12); add(fx,T["griebia"]+.10,step(),.12)
n_=T["snap"]; add(hx,n_,snap(),.72); add(fx,n_+.06,fallw(.28,1300,500),.09); add(fx,n_+.04,whoosh(.32,300,2400),.36); add(hx,T["crash"],thud(70),.62); add(hx,T["crash"],glassy(),.62); add(fx,T["crash"]+.22,creak(.45,130),.10)
# 5. televizorius
v=T["tv"]; W_=T["wide"]-v; add(fx,v+.10,pk(bp(nz(.10),300,1600)*np.exp(-tt(.10)*35)),.14); q=tt(2.0); tv=pk(bp(nz(2.0),350,2400)*(.55+.45*np.sin(2*np.pi*3.7*q))*(.6+.4*np.sin(2*np.pi*1.3*q))); e_=np.interp(q,[0,.34,.80,W_,W_+.15,2.0],[.3,.3,1,1,.4,.2]); add(fx,v,tv*e_,.075)
for i in range(10): add(fx,v+(.46+i*.06)*W_/1.16,beep(880+40*i,.03),.10)
w=T["wide"]; add(fx,w+.03,step(),.12); add(fx,w+.27,ring(((2637,.5),(3520,.4)),.3,11),.06); add(fx,w+.36,whoosh(.14),.12); add(fx,w+.76,whoosh(.14),.12); add(fx,T["him"]+.02,pop(),.10); add(fx,T["him"]+.13,pk(np.r_[beep(620,.09),beep(930,.16)]),.13)
# 6. paslysta
u=T["turn"]; add(fx,u+.03,whoosh(.16),.20); add(fx,u+.07,step(),.16); add(fx,u+.15,step(),.18); add(hx,T["slip"]-.01,scrape(.14),.44); add(fx,T["slip"]+.08,whoosh(.12,300,1500),.18); add(fx,T["slip"]+.20,whoosh(.12,300,1500),.20); add(fx,T["drop"],fallw(.35,1400,460),.10); add(fx,T["drop"]+.01,whoosh(.35,300,2200),.33); add(hx,T["otto"],thud(100),.46); add(fx,T["otto"]+.02,light(),.14)
o=T["otto"]-12.56
add(fx,12.90+o,pop(),.10); add(fx,13.18+o,step(),.10); add(fx,13.30+o,step(),.10)
for t in (13.90,14.20): add(fx,t+o,drill(.17),.20)
add(fx,14.40+o,drill(.28),.24); add(fx,14.27+o,creak(.18,140),.10); add(fx,14.46+o,pk(np.sin(2*np.pi*(260+900*tt(.16)/.16)*tt(.16))*np.exp(-tt(.16)*9)),.14); add(fx,14.48+o,fallw(.42,900,360),.10)
# 7. kapotas
h=T["hit"]; add(hx,h,thud(46),1.05); add(hx,h,clank(),.62); add(fx,h+.02,thud(75),.5); add(fx,h+.05,creak(.30,70),.26); add(fx,h+.06,spring(.40,92),.16); add(fx,h+.08,cloth(),.14); add(hx,h+.367,thud(72),.50); add(fx,h+.375,clank(),.22); add(fx,h+.40,spring(.34,110),.10)
l=T["light"]; n=int((T["bag"]-l)/.24)+1
for i in range(n): add(fx,l+i*.24,beep(1180 if i%2 else 940,.15),.085)
for i in range(5): add(fx,l+i*.055,light(),.20)
# 8. langas, krepšys
p_=T["push"]; B_=T["bag"]; add(fx,p_+.18,creak(.44,170),.20); add(fx,p_+.48,pk(bp(nz(.16),200,1200)),.14); q_=15.98; add(fx,q_,pop(),.10); add(fx,q_+.02,creak(.12,210),.18); add(hx,q_+.08,thud(92),.30); add(fx,q_+.09,cloth(),.22); add(fx,B_+.15,cloth(),.22); add(hx,B_+.17,thud(98),.36); add(fx,B_+.19,scrape(.12),.18); add(fx,B_+.28,whoosh(.16,300,1600),.12); D=T["catch"]-B_; add(fx,B_+.06,fallw(D-.06,1600,420),.10); add(fx,B_+.08,whoosh(D-.06,250,2600),.34)
# 9. pagauna
k=T["catch"]; add(hx,k,slap(),.50); add(hx,k,thud(60),.80); add(fx,k+.01,pk(bp(nz(.18),1500,6000))*np.exp(-tt(.18)*24),.16); add(fx,k+.03,creak(.14,82),.20); add(hx,k+.133,thud(70),.40); add(fx,k+.135,cloth(),.20); add(fx,k+.15,creak(.14,74),.18); add(hx,k+.267,thud(62),.46); add(fx,k+.27,creak(.14,66),.20); add(fx,k+.27,cloth(),.18); add(fx,k+.40,cloth(),.26); add(fx,k+.40,spring(.44,98),.18)
r=T["ruby"]; add(fx,r-.06,whoosh(.66,200,1500),.24)
for q_ in (.38,.78,1.18,1.58,2.94): add(fx,r+q_,step(),.05)
S4_=HR+"s4/balsai/"; VO=((HR+"patikra_4/v6/balsai/vote.wav",T["krato"]+.07,.95),(S4_+"safe.wav",T["sit"]+.24,.85),(S4_+"obviously.wav",T["sit"]+.90,.85),(S4_+"open.wav",13.44+o,.92),("/home/claude/ag/heist/ep1/voices/A7_perfetto_2.wav",T["perf"]+.04,.95),(S4_+"ruby.wav",r+.80,.92))
for f_,t,g_ in VO: add(vo,t,rd(f_),g_)
for t in (T["krato"]+.02,T["safe"]-.02,T["obv"]-.02,13.40+o,T["perf"]-.02,r+.72): add(fx,t,pop(),.14)
# muzika iš namo: nutyla kiekvieną kartą, kai jis krinta
C.lounge(mu,T["grab"],r,.5); mu=pk(bp(mu,260,3600)); x=np.arange(len(mu))/S; G_=np.zeros_like(mu)
for a,b_ in ((g+.12,T["let"]),(s_+.05,c_),(w,T["slip"]-.02),(T["otto"]+.05,T["jump"]-.02),(k+.45,r)): G_=np.maximum(G_,np.clip((x-a)/.03,0,1)*np.clip((b_-x)/.03,0,1))
mu*=G_; env=sg.sosfiltfilt(sg.butter(1,10,fs=S,output="sos"),np.abs(vo)).clip(0); duck=1-.6*np.clip(env/.08,0,1); room=bp(rng.normal(size=len(fx)),90,420)*.010; m=(fx*duck+hx*(1-.2*np.clip(env/.08,0,1))+mu*.15*duck+vo+room)[:N]; z=int(.05*S); m[-z:]*=np.linspace(1,0,z)
j=open(HR+"s3/v6/os6_garsas.py").read(); exec(j[j.index("def lufs(a):"):])
