"""Going Down: the sound, our own synths and takes.   python3 gd_garsas.py OUT.wav"""
import sys,re; OUT0=sys.argv[1]; src=open("/home/claude/ag/heist/serijos/s2/garsas.py").read().split("# the bag")[0]; src=src.replace("import laikas as LK; FT=LK.film;","FT=lambda t:t;").replace("int((LK.LEN+LK.OUT_)*S)","int(23.1*S)"); exec(src.split('"""',2)[2].replace("os.path.abspath(__file__)","'/home/claude/ag/heist/serijos/s4/gd_garsas.py'"))
H="/home/claude/ag/heist/serijos/s4/balsai/"
def fallw(d,f0=1500,f1=420): q=tt(d); f=f0*(f1/f0)**(q/d); return np.sin(2*np.pi*np.cumsum(f)/S)*np.sin(np.pi*np.minimum(1,q/d))**.4*(1+.15*np.sin(2*np.pi*7*q))
def crashg(): a=pk(bp(nz(.9),2400,12000)*np.exp(-tt(.9)*9)); q=np.zeros_like(a)
def glassy():
    d=1.1; a=bp(nz(d),2200,11000)*np.exp(-tt(d)*13)*1.2
    for k in range(34):
        t0=rng.random()**1.6*.8; f=rng.uniform(2600,7800); i=int(t0*S); p=np.sin(2*np.pi*f*tt(.14))*np.exp(-tt(.14)*rng.uniform(25,60))*rng.uniform(.1,.5); a[i:i+len(p)]+=p[:len(a)-i]
    return pk(a)
creak=lambda d,f:(lambda z_:pk(bp(sg.sawtooth(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*2.3*z_)))/S)*(.5+.5*np.sin(2*np.pi*19*z_))**3,250,2600)*np.sin(np.pi*z_/d)))(tt(d))
snap=lambda:pk(bp(nz(.16),300,5000)*np.exp(-tt(.16)*45))+.6*thud(130)[:int(.16*S)]
snip=lambda:pk(np.r_[bp(nz(.05),2500,9000)*np.exp(-tt(.05)*60),bp(nz(.10),1800,8000)*np.exp(-tt(.10)*45)])
beep=lambda f,d=.05:np.sin(2*np.pi*f*tt(d))*np.hanning(len(tt(d)))
# Pam
add(fx,.02,creak(.40,150),.14); add(fx,.43,snip(),.60); add(fx,.50,whoosh(.30,500,3600),.30)
add(fx,1.06,light(),.10); add(fx,1.54,pop(),.10); add(fx,1.86,beep(1900,.03),.05); add(fx,1.96,beep(1900,.03),.05)
add(fx,2.24,fallw(.30),.10); add(fx,2.24,whoosh(.32,300,2200),.34); add(fx,2.52,pk(bp(nz(.09),300,2200)*np.exp(-tt(.09)*40)),.50); add(fx,2.54,creak(.34,95),.12); add(fx,2.56,light(),.14)
for i in range(4): a=3.06+i*.40; add(fx,a+.05,whoosh(.15,400,2000),.22); add(fx,a+.24,whoosh(.14,250,1500),.26); add(fx,a+.33,pk(bp(nz(.07),200,1300)*np.exp(-tt(.07)*45)),.24)
add(fx,4.72,pop(),.12); add(fx,4.78,whoosh(.22,300,2200),.34); add(fx,4.98,thud(105),.42); add(fx,5.14,light(),.10)
add(fx,6.52,creak(.42,110),.20); add(fx,6.56,pk(bp(nz(.05),900,6000)*np.exp(-tt(.05)*70)),.42); add(fx,6.96,snap(),.62); add(fx,7.08,fallw(.24,1300,500),.09); add(fx,7.08,whoosh(.28,300,2400),.36)
add(fx,7.34,thud(70),.62); add(fx,7.34,glassy(),.62); add(fx,7.56,creak(.5,130),.10)
add(fx,8.50,pk(bp(nz(.10),300,1600)*np.exp(-tt(.10)*35)),.14)
q=tt(2.2); tv=pk(bp(nz(2.2),350,2400)*(.55+.45*np.sin(2*np.pi*3.7*q))*(.6+.4*np.sin(2*np.pi*1.3*q))); v=np.interp(q,[0,.46,1.0,1.16,1.3,2.2],[.3,.3,1,1,.4,.2]); add(fx,8.36,tv*v,.075)
for i in range(10): add(fx,8.82+i*.06,beep(880+40*i,.04),.10)
add(fx,9.56,step(),.12); add(fx,9.86,ring(((2637,.5),(3520,.4)),.3,11),.06); add(fx,10.22,whoosh(.14),.12)
add(fx,11.04,pop(),.10); add(fx,11.18,pk(np.r_[beep(620,.09),beep(930,.16)]),.13)
add(fx,11.90,whoosh(.18),.22); add(fx,12.08,pk(bp(nz(.10),300,1900)*np.exp(-tt(.10)*30)),.22); add(fx,12.20,fallw(.34,1400,460),.09); add(fx,12.22,whoosh(.34,300,2200),.32); add(fx,12.56,thud(100),.44); add(fx,12.58,light(),.14)
add(fx,12.90,pop(),.10); add(fx,13.18,step(),.10); add(fx,13.30,step(),.10)
for t in (13.90,14.20): add(fx,t,drill(.17),.20)
add(fx,14.40,drill(.28),.24); add(fx,14.27,creak(.18,140),.10); add(fx,14.46,pk(np.sin(2*np.pi*(260+900*tt(.16)/.16)*tt(.16))*np.exp(-tt(.16)*9)),.14); add(fx,14.48,fallw(.42,900,360),.10)
# the car
add(fx,14.92,thud(46),1.05); add(fx,14.92,clank(),.62); add(fx,14.94,thud(75),.5); add(fx,15.02,creak(.34,70),.22); add(fx,15.26,thud(85),.40); add(fx,15.27,clank(),.22)
for i in range(13): add(fx,15.36+i*.24,beep(1180 if i%2 else 940,.15),.085*(1 if i<9 else .6))
for i in range(5): add(fx,15.36+i*.07,light(),.20)
# the window, the bag
add(fx,16.68,creak(.44,170),.20); add(fx,16.98,pk(bp(nz(.16),200,1200)),.14); add(fx,17.34,thud(82),.50); add(fx,17.34,clank(),.16); add(fx,17.52,fallw(.68,1600,380),.10); add(fx,17.56,whoosh(.62,250,2400),.32)
add(fx,17.74,pop(),.12); add(fx,18.22,thud(62),.80); add(fx,18.23,pk(bp(nz(.18),1500,6000))*np.exp(-tt(.18)*24),.16); add(fx,18.24,creak(.22,90),.12)
add(fx,19.84,whoosh(.66,200,1500),.26)
for i in range(7): add(fx,20.1+i*.42,step(),.05)
for n,t,g in (("vote",3.20,.95),("vote",4.02,.72),("safe",5.46,.85),("obviously",6.14,.85),("open",13.44,.92),("ruby",20.72,.92)): a=rd(H+n+".wav"); add(vo,t,a,g)
for t in (3.10,5.40,6.10,13.40,18.60,20.64): add(fx,t,pop(),.14)
p=rd("/home/claude/ag/heist/ep1/voices/A7_perfetto_2.wav"); add(vo,18.66,p,.92)
# small music from the house: it stops dead every time he falls
C.lounge(mu,1.06,19.8,.5); mu=pk(bp(mu,260,3600)); x=np.arange(len(mu))/S; g=np.zeros_like(mu)
for a,b in ((2.64,4.72),(5.00,6.94),(9.52,11.02),(12.60,14.40),(18.9,19.9)): g=np.maximum(g,np.clip((x-a)/.03,0,1)*np.clip((b-x)/.03,0,1))
mu*=g
env=sg.sosfiltfilt(sg.butter(1,10,fs=S,output="sos"),np.abs(vo)).clip(0); duck=1-.6*np.clip(env/.08,0,1); room=bp(rng.normal(size=len(fx)),90,420)*.010
m=(fx*duck+mu*.15*duck+vo+room)[:N]; z=int(.05*S); m[-z:]*=np.linspace(1,0,z); m=np.tanh(m*1.1)/1.05; sf.write(OUT0,m,S); print(round(20*np.log10(np.sqrt((m**2).mean())),1),round(np.abs(m).max(),2))
