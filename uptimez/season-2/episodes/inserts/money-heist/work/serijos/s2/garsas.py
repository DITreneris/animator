"""Going Up: the sound, all from our own synths and takes, no credits.   KOKORO_DIR=/home/claude/models/kokoro python3 garsas.py OUT.wav"""
import os,sys; OUT=sys.argv[1]; sys.argv=["x"]; os.environ.setdefault("KOKORO_DIR","/home/claude/models/kokoro"); sys.path.insert(0,"/home/claude/animator/uptimez/src")
import numpy as np,soundfile as sf,scipy.signal as sg, ctm_sound as C
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import laikas as LK; FT=LK.film; S=48000; N=int((LK.LEN+LK.OUT_)*S); fx=np.zeros(N+2*S); vo=np.zeros_like(fx); mu=np.zeros_like(fx); rng=np.random.default_rng(3); H=os.path.dirname(os.path.abspath(__file__))+"/balsai/"
tt=lambda d:np.arange(int(d*S))/S; bp=lambda x,a,b:sg.sosfilt(sg.butter(2,(a,b),"band",fs=S,output="sos"),x); nz=lambda d:rng.normal(size=int(d*S)); pk=lambda a:a/(np.abs(a).max()+1e-9)
def add(b,t,a,g): i=int(FT(t)*S); a=a[:max(0,len(b)-i)]; b[i:i+len(a)]+=a*g
def rd(p): a,r=sf.read(p); a=a if a.ndim==1 else a.mean(1); return pk(sg.resample_poly(a,S,r) if r!=S else a)
ring=lambda F,d,k: sum(g*np.sin(2*np.pi*f*tt(d)) for f,g in F)*np.exp(-tt(d)*k)
thud=lambda f=70:pk(ring(((f,1.),(f*1.6,.6),(f*2.7,.3)),.32,14)+pk(bp(nz(.32),80,900))*np.exp(-tt(.32)*40)*.6)
clank=lambda:pk(ring(((410,.7),(1130,.5),(1870,.3)),.25,22)+pk(bp(nz(.25),900,4000))*np.exp(-tt(.25)*60)*.5)
whoosh=lambda d,a=500,b=3200:pk(bp(nz(d),a,b)*np.sin(np.pi*tt(d)/d)**2)
pop=lambda:(lambda q:np.sin(2*np.pi*(300+900*q/.09)*q)*np.exp(-q*38))(tt(.09)); light=lambda:pk(ring(((1500,.6),(2700,.4)),.05,90)); ding=pk(C.ding())
def motor(d,f0,f1):
    q=tt(d); ph=2*np.pi*np.cumsum(f0+(f1-f0)*q/d)/S; return pk(bp(sg.sawtooth(ph)+.5*sg.sawtooth(ph*1.5)+.25*nz(d)[:len(q)],70,1500))*np.minimum(1,q/.03)*np.minimum(1,(d-q)/.03)
def screech(d=.16): q=tt(d); return pk(np.sin(2*np.pi*(2100-900*q/d)*q+3*np.sin(2*np.pi*70*q))*np.exp(-q*14)+.3*pk(bp(nz(d),1500,5000))*np.exp(-q*20))
def drill(d): q=tt(d); f=620+260*np.minimum(1,q/.12)+14*np.sin(2*np.pi*23*q); ph=2*np.pi*np.cumsum(f)/S; return pk(bp(sg.sawtooth(ph)+.4*np.sin(ph*4.02)+.25*nz(d)[:len(q)],500,7500))*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.07)
step=lambda:pk(bp(nz(.07),150,1400)*np.exp(-tt(.07)*60))
# the bag
add(fx,0,whoosh(.44,400,2600),.34); add(fx,.44,thud(62),.95); add(fx,.45,pk(bp(nz(.18),1500,6000))*np.exp(-tt(.18)*24),.20); add(fx,1.62-.10,light(),.18)
# the lift: (start, end, motor from, to, stop)
for a,b,f0,f1,k in ((1.62,1.88,110,70,"h"),(2.52,2.92,150,60,"s"),(5.50,5.84,80,190,"h"),(7.55,8.62,58,66,"c"),(11.02,11.22,150,80,"d"),(11.34,11.76,80,210,"h"),(14.42,14.74,90,180,"h")):
    D_=FT(b)-FT(a); add(fx,a,motor(D_,f0,f1),.16 if k!="c" else .10); k in"hsd" and add(fx,a,whoosh(b-a+.06),.30)
    if k=="h": add(fx,b-.02,screech(),.20); add(fx,b,clank(),.34); add(fx,b+.30,thud(95),.42); add(fx,b+.44,thud(120),.14)
    if k=="s": add(fx,b,thud(48),1.0); add(fx,b,clank(),.50); add(fx,b+.1,C.norm(clank(),1),.16)
    if k=="d": add(fx,b,clank(),.40); q=tt(.26); add(fx,a,pk(np.sin(2*np.pi*(900-500*q/.26)*q)*np.sin(np.pi*q/.26)),.10)
for x in np.arange(7.66,8.55,.28): q=tt(.12); add(fx,x,pk(bp(sg.sawtooth(2*np.pi*(310+60*q/.12+rng.integers(-30,30))*q)*(.5+.5*np.sin(2*np.pi*31*q)),300,2400))*np.sin(np.pi*q/.12),.09)   # it creeps, and squeaks
add(fx,3.32,ding,.16); add(fx,8.63,ding,.50); add(fx,14.88,ding,.20); add(fx,8.84,thud(110),.22)
for t in (2.0,2.12,2.24,2.36,3.0,3.12,3.24,12.06,12.16,12.26,17.76): add(fx,t,step(),.20)
add(fx,3.84,pk(bp(nz(.16),250,1500)*np.exp(-tt(.16)*22)),.30); add(fx,4.04,thud(110),.2)
# the windows light up
for t in (2.06,3.80,5.84,8.64,11.76): add(fx,t,light(),.16)
add(fx,3.80,drill(.78),.25); add(fx,5.29,drill(.20),.25); add(fx,4.70,ring(((2637,.5),(3520,.4)),.3,11),.07)
q=pk(bp(nz(2.0),350,2400))*(.55+.45*np.sin(2*np.pi*3.7*tt(2.0)))*(.6+.4*np.sin(2*np.pi*1.3*tt(2.0))); add(fx,5.88,q*np.minimum(1,(2.0-tt(2.0))/.3),.035)   # his television
for i in range(6): add(fx,12.62+i*.267,pk(bp(nz(.08),600,2600))*np.exp(-tt(.08)*40),.14)
add(fx,14.20,thud(95),.20); add(fx,9.16,whoosh(.16),.16); add(fx,10.80,light(),.12); add(fx,11.0,light(),.22)
for i in range(6): q=tt(.07); add(fx,14.97+i*.195,np.sin(2*np.pi*(900+140*i)*q)*np.hanning(len(q)),.11)
q=tt(1.15); add(fx,14.95,np.sin(2*np.pi*(240+120*np.sin(2*np.pi*1.3*q))*q)*np.sin(np.pi*q/1.15),.05)
add(fx,17.80,pk(ring(((1900,.4),(2900,.3)),.2,22)),.07); add(fx,18.82,whoosh(.50,250,1600),.18)
add(fx,20.10,whoosh(.24),.26); q=tt(.06)
for t in (22.06,22.24,22.56): add(fx,t,pk(bp(nz(.05),900,3800))*np.exp(-tt(.05)*50),.10)
add(fx,21.42,whoosh(.36,300,1800),.22)
for i in range(6): add(fx,20.16+i*.155,step(),.13)                     # he runs, small, behind her
add(fx,24.36,whoosh(.28,300,2200),.26)                                  # the mirror goes down, the bag is in the air again
# the theft, in its own seconds: his foot scrapes, the leather creaks, the robot hums nothing
T0=FT(17.02)
def at(u,a,g_): i=int((T0+u)*S); fx[i:i+len(a)]+=a*g_
def creak(d,f): z_=tt(d); return pk(bp(sg.sawtooth(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*2.3*z_)))/S)*(.5+.5*np.sin(2*np.pi*19*z_))**3,250,2600)*np.sin(np.pi*z_/d))
beep=lambda f:np.sin(2*np.pi*f*tt(.09))*np.hanning(len(tt(.09)))
for x in (.06,.16,.32,.44,.56): at(x,step(),.13)
at(.64,pk(bp(nz(.14),600,3200)*np.sin(np.pi*tt(.14)/.14)**2),.10); at(.90,pk(bp(nz(.22),900,4200)*np.sin(np.pi*tt(.22)/.22)**2),.10)
for x in (1.22,1.38): at(x,beep(1560),.28)                      # it beeps; he freezes
servo=lambda d,a_,b_:(lambda q:np.sin(2*np.pi*np.cumsum(a_+(b_-a_)*q/d)/S)*np.sin(np.pi*q/d)**.5+.3*np.sign(np.sin(2*np.pi*np.cumsum(2*a_+2*(b_-a_)*q/d)/S))*np.sin(np.pi*q/d))(tt(d))
at(1.54,servo(.14,420,760),.13); at(2.10,servo(.11,760,300),.13); at(2.20,pk(ring(((1900,.5),(2900,.3)),.05,80)),.20)      # its eyes turn to him; its lids shut, click
at(2.46,step(),.10); at(2.62,pk(bp(nz(.06),900,4000)*np.exp(-tt(.06)*55)),.18); at(2.64,creak(.30,122),.15); at(3.00,pk(bp(nz(.16),500,2600)*np.sin(np.pi*tt(.16)/.16)**2),.20)
at(3.34,servo(.08,300,620),.10)
for x in (3.46,3.58,3.70,3.82): at(x,step(),.15)
# the street door (Tomas's own recordings)
E0=2.955
def en(u,a,g_): i=int((E0+u)*S); fx[i:i+len(a)]+=a*g_
en(.02,pk(C.take("rec97",1.25,1.85,1.)),.40); en(.28,pk(C.take("rec97",1.80,2.60,1.)),.30); en(.62,step(),.20); en(.84,step(),.20); en(1.06,step(),.16); en(1.22,thud(92),.30)
add(fx,23.52,pk(C.ding()),.13)
# the lines
for n,t,g in (("guard",.68,.80),("vale",9.68,.80),("vote",12.66,.90),("zero",16.18,.75),("ruby",22.72,.88)): a=rd(H+n+".wav"); add(vo,t,a,g); add(fx,t-.03,pop(),.16)
d=.62; q=tt(d); add(vo,6.48,pk(bp(nz(d),2000,7000)*np.minimum(1,q/.05)*np.exp(-np.maximum(0,q-.32)*11)),.42); add(fx,6.44,pop(),.16)       # Shh! is only air
p=rd("/home/claude/ag/heist/ep1/voices/A1_perfetto.wav"); add(vo,17.94,p,.90); add(fx,17.90,pop(),.16)
# the lift's own music: small, from a speaker in its ceiling; it stops dead with the lift
C.lounge(mu,FT(3.34),FT(18.9),.5); mu=pk(bp(mu,260,3600)); x=np.arange(len(mu))/S
for a,b in ((3.78,4.62),(4.98,5.50),(11.02,11.36),(14.93,16.18),(17.03,17.76)): a,b=FT(a),FT(b); mu*=1-.97*np.clip((x-a)/.02,0,1)*np.clip((b-x)/.05,0,1)
mu*=np.clip((FT(19.2)-x)/.5,0,1)
env=sg.sosfiltfilt(sg.butter(1,10,fs=S,output="sos"),np.abs(vo)).clip(0); duck=1-.6*np.clip(env/.08,0,1); room=bp(rng.normal(size=len(fx)),90,420)*.010
m=(fx*duck+mu*.15*duck+vo+room)[:N]; z=int(.05*S); m[-z:]*=np.linspace(1,0,z); m=np.tanh(m*1.1)/1.05; sf.write(OUT,m,S); sf.write(OUT[:-4]+"_vo.wav",vo[:N],S); sf.write(OUT[:-4]+"_fx.wav",(fx*duck+mu*.15*duck)[:N],S); print(round(20*np.log10(np.sqrt((m**2).mean())),1),round(np.abs(m).max(),2))
