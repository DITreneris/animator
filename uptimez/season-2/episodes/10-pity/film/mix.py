"""E10: sounds made by code, music bed by code, voices. Loops: nothing is cut at the seam"""
import sys; sys.argv=sys.argv if 'mix_song' in sys.argv[0] else ['x','none']
import numpy as np
exec(open('film.py').read().split("if __name__=='__main__':")[0])
N_=int(T_/30*SR); rng=np.random.RandomState(7); mixb={k:np.zeros(N_) for k in ('v','fx','mu')}
t_=lambda d:np.arange(int(d*SR))/SR
def bp(a,lo,hi,o=2): return sosfilt(butter(o,(lo,hi),'band',fs=SR,output='sos'),a)
def lp(a,f,o=2): return sosfilt(butter(o,f,fs=SR,output='sos'),a)
def add(b,a,at,g=1.):
    i=int(at*SR)%N_; idx=(i+np.arange(len(a)))%N_; np.add.at(mixb[b],idx,a*g)
def ping(fs,d,dec,am=None): t=t_(d); return sum((am[i] if am else 1/(i+1))*np.sin(2*np.pi*f*t)*np.exp(-t*dec*(1+.3*i)) for i,f in enumerate(fs))
def thud(f=90,d=.16,n=.25): t=t_(d); return np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*30))/30))*np.exp(-t*26)+n*lp(rng.randn(len(t)),1400)*np.exp(-t*60)
click=lambda: ping((2100,3350,5200),.16,48)*.6+thud(160,.08,.5)[:int(.08*SR)].tolist().__len__()*0
coin_=lambda: ping((3140,4710,6890),.55,9)*.5
def keys_(n=7,d=.35):
    a=np.zeros(int((d+.3)*SR))
    for _ in range(n): p=ping((rng.uniform(3300,5200),rng.uniform(6000,8200)),.14,34)*rng.uniform(.3,.8); i=int(rng.uniform(0,d)*SR); a[i:i+len(p)]+=p
    return a
cup_=lambda: ping((1480,2620,4100),.3,26)*.5+np.pad(thud(190,.1,.4),(0,int(.3*SR)-int(.1*SR)))
def whoosh(d=.25,lo=400,hi=2600): t=t_(d); return bp(rng.randn(len(t)),lo,hi)*np.sin(np.pi*t/d)**2
def engine(d): t=t_(d); f=np.linspace(120,62,len(t)); ph=2*np.pi*np.cumsum(f)/SR; return lp(np.sign(np.sin(ph))*.5+np.sin(ph*.5)+.3*rng.randn(len(t)),420)
def squeal(d): t=t_(d); f=1900-500*(t/d)**2+40*np.sin(2*np.pi*31*t); ph=2*np.pi*np.cumsum(f)/SR; return (np.sin(ph)+.5*np.sin(2.01*ph))*np.minimum(t/.03,1)*(1-t/d)**.7*.5+.35*bp(rng.randn(len(t)),1500,4200)*(1-t/d)
step_=lambda: thud(110,.12,.55)
A=AT
# car: over the seam
d=1.05+.38; t=t_(d); add('fx',engine(d)*np.r_[np.linspace(0,1,int(.75*SR)),np.linspace(1,0,len(t)-int(.75*SR))],A['8b']+.05,.34); add('fx',squeal(.62),A['8b']+D8B-.22,.13); add('fx',thud(70,.2,.3),.36,.5)
add('fx',whoosh(.3),.60,.25); add('fx',whoosh(.2,300,1500),1.49,.18)
add('fx',lp(rng.randn(int(.35*SR)),500)*np.hanning(int(.35*SR)),1.50,.35)                         # the door
for i in range(3): add('fx',step_(),1.22+.1*i,.30)
add('fx',thud(170,.1,.6),1.62,.4)
for i in range(6): add('fx',step_(),1.2+1.0+.17*i,.24)
add('fx',thud(150,.1,.6),1.2+1.41,.35); add('fx',whoosh(.34),1.2+1.72,.42)
add('fx',thud(62,.26,.35),A['1c']+.20,1.15); add('fx',step_(),A['1c']+.21,.8); add('fx',step_(),A['1c']+.27,.5); add('fx',keys_(3,.12),A['1c']+.27,.10)
add('fx',whoosh(.28,500,3000),A['1c']+.62,.35); add('fx',ping((2100,3350,5200),.2,40),A['1c']+.94,.55); add('fx',thud(150,.1,.5),A['1c']+.94,.5)
add('fx',whoosh(.2,300,1500),A['2']+.03,.15)
add('fx',whoosh(.25,400,2000),A['3a']+.02,.25)
for i in range(6): add('fx',step_(),A['3a']+.10+.145*i,.42)
add('fx',ping((3900,5800),.18,22),A['3a']+.50,.26); add('fx',coin_(),A['3a']+1.05,.42); add('fx',thud(190,.08,.7),A['3a']+1.05,.30)
add('fx',ping((2100,3350,5200),.2,40),A['3b']+.02,.5); add('fx',whoosh(.2),A['3b']+.42,.2)
for i in range(3): add('fx',step_(),A['4b']+.28*i+.28,.16)
add('fx',whoosh(.3,300,1100),A['5c']+1.60,.10)
add('fx',whoosh(.25,300,1600),A['6']+.10,.2); add('fx',keys_(6,.25),A['6']+.38,.30); add('fx',keys_(5,.3),A['6']+.55,.18); add('fx',cup_(),A['6']+1.02+.40,.62)
[add('fx',keys_(4,.10),A['7a']+x,g) for x,g in ((.08,.30),(.34,.24),(.64,.15))]; add('fx',keys_(9,.18),A['7b']+.26,.42); add('fx',coin_(),A['7b']+.28,.20)
add('fx',ping((2100,3350,5200),.2,40),A['8a']+.02,.55); add('fx',thud(150,.1,.5),A['8a']+.02,.5)
add('fx',keys_(5,.10),A['8a']+.34+LEN['owner']+.28+LEN['rules']+.14,.16); add('fx',keys_(8,.15),A['8a']+.34+LEN['owner']+.28+LEN['rules']+.52,.34)
for o_ in (.60,.73): t=t_(.07); add('fx',bp(np.sign(np.sin(2*np.pi*120*t))+.5*rng.randn(len(t)),900,5200),A['7c']+o_,.16)      # the sign buzzes
# the ten ideas (2 Jan, 13:02)
add('fx',lp(rng.randn(int(.5*SR)),900)*np.linspace(0,1,int(.5*SR))**2*np.exp(-t_(.5)*.5),A['4']+.78,.10); add('fx',thud(210,.14,.9),A['4']+1.30,.75); add('fx',ping((1480,2620),.2,30),A['4']+1.36,.16)      # the cardboard falls on his shoulder, the cup rattles
add('fx',whoosh(.22,300,1400),A['4']+.34+LEN['like']+.12+.50,.16)
add('fx',thud(120,.12,.5),A['7b']+.27,.55); add('fx',coin_(),A['7b']+.66,.30)
add('fx',ping((1480,2620,4100),.25,20),A['4c']+.92,.12)
# voices
for n,at,g in (('im_don',A['2']+.16,1),('inside',A['2']+.16+LEN['im_don']+.20,1.05),('fan',A['3b']+.50,1),('ruleis',A['3b']+.50+LEN['fan']+.18,1.05),('like',A['4']+.34,1.05),('finish',A['4']+.34+LEN['like']+.12,1.05),('dad',A['4b']+.04,1.25),('sentence',A['4c']+.10,1.05),('earned',A['7b']+.72,1),('owner',A['8a']+.34,1.05),('rules',A['8a']+.34+LEN['owner']+.28,1)): add('v',VO[n],at,g)
# a slow club groove, a whole number of bars in the film
bars=16; beat=N_/SR/(bars*4); print('bpm',60/beat)
mu=np.zeros(N_+SR); bass=[43.65,43.65,51.91,38.89]; ch=[(174.6,207.7,261.6),(174.6,207.7,261.6),(207.7,261.6,311.1),(155.6,196.,233.1)]
def put_(a,at,g): i=int(at*SR); a=a[:len(mu)-i]; mu[i:i+len(a)]+=a*g
for b in range(bars*4):
    x=b*beat; br=(b//4)%4; put_(thud(58,.22,.1),x,.9); 
    hh=bp(rng.randn(int(.05*SR)),7000,12000)*np.exp(-t_(.05)*80); put_(hh,x+beat/2,.35)
    if b%2: put_(bp(rng.randn(int(.14*SR)),900,4200)*np.exp(-t_(.14)*26),x,.30)
    for q,l in ((.5,.32),(.75,.18)): t=t_(beat*l*1.4); put_(np.tanh(2*np.sin(2*np.pi*bass[br]*2*t))*np.exp(-t*7),x+beat*q,.34)
    if b%4 in (1,3): t=t_(.5); put_(sum(np.sin(2*np.pi*f*2*t)+.4*np.sin(4*np.pi*f*2*t) for f in ch[br])*np.exp(-t*8),x+beat/2,.09)
mu[:SR]+=mu[N_:N_+SR]; mu=mu[:N_]; r3=np.r_[mu,mu,mu]; out=lp(r3,260,2)[N_:2*N_]*1.3; inn=lp(r3,5200,2)[N_:2*N_]
def env(pts): x=np.arange(N_)/SR; return np.interp(x,[p[0] for p in pts],[p[1] for p in pts])
i0,i1=A['4'],A['7a']; ins=env([(0,0),(1.5,0),(1.7,.55),(A['1c']-.02,.55),(A['1c'],0),(i0-.01,0),(i0+.02,1),(A['4b']-.01,1),(A['4b'],.10),(A['4c']-.01,.10),(A['4c'],1),(A['5a']-.01,1),(A['5a'],.3),(A['5b']-.01,.3),(A['5b'],.9),(i1,.9),(i1+.1,.35),(A['7b']-.01,.35),(A['7b'],0),(99,0)])
duck=env([(0,1),(A['5a'],1),(A['5a']+.3,.55),(A['6'],.6),(A['7c']-.05,.6),(A['7c'],.26),(A['7c']+D7C,.26),(A['8a']+.1,.8),(A['8a']+3.5,.8),(A['8a']+3.7,.15),(A['8b'],.2),(A['8b']+.5,1),(99,1)])
ve=lp(np.r_[np.abs(mixb['v'])]*3,(4),1); ve=np.clip(ve/ve.max()*2.2,0,1)
pw=sf.read('pp/party.wav')[0].astype(float); pw=pw if pw.ndim==1 else pw.mean(1); x_=int(.35*SR); w_=np.linspace(0,1,x_); lp_=pw.copy(); lp_[:x_]=lp_[:x_]*w_+lp_[-x_:]*(1-w_); lp_=lp_[:-x_]; lp_/=np.sqrt((lp_**2).mean())
L1=np.resize(lp_,N_); L2=np.resize(np.roll(lp_,int(.71*SR)),N_); k_=int(.3*SR); mur=lp((L1+L2)*.5,2400); mur[-k_:]=mur[-k_:]*np.linspace(1,0,k_)+mur[:k_][::-1]*np.linspace(0,1,k_)*.5      # the room's murmur
inn=inn/np.sqrt((inn**2).mean())*.9+mur*.55; out=out/np.sqrt((out**2).mean())*.55+lp(mur,700)*.22
mus=(out*(1-ins)*.9+inn*ins)*duck*(1-.55*ve); mus*=.055/np.sqrt((mus**2).mean()); fx=mixb['fx']; fx=np.tanh(fx*.55)*.62
y=mixb['v']*1.55+fx+mus; y=np.tanh(y*.95)/np.tanh(.95); y*=.93/np.abs(y).max(); sf.write('film_a0.wav',np.r_[y,y,y].astype(np.float32),SR)
import subprocess; subprocess.run(['ffmpeg','-y','-v','error','-i','film_a0.wav','-af','volume=5.2dB,alimiter=limit=0.80:attack=3:release=70:level=false:latency=true','-c:a','pcm_f32le','film_a1.wav'],check=True)
y=sf.read('film_a1.wav')[0][N_:2*N_]; sf.write('film_a.wav',y.astype(np.float32),SR)
v=mixb['v']*1.55; on=ve>.3; print('voice over the rest dB',20*np.log10(np.sqrt((v[on]**2).mean())/np.sqrt(((fx+mus)[on]**2).mean())),'seam step',abs(y[0]-y[-1]))
