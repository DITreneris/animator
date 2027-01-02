import paths
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sr=44100; F=376/15; a,s0=sf.read('local/film_audio.wav',always_2d=True); assert s0==sr,s0
if a.shape[1]==1: a=np.repeat(a,2,1)
R=np.random.RandomState(3); T=lambda d:np.arange(int(d*sr))/sr
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
nz=lambda t:R.randn(len(t)); ex=lambda t,k:np.exp(-t*k); sw=lambda f:np.sin(2*np.pi*np.cumsum(f)/sr)
def fit(x): x=x/np.abs(x).max(); n=min(len(x),200); x[-n:]*=np.linspace(1,0,n); return x
def jerk():          # cable pulled tight, then a thud on the microphone
    t=T(.34); z=sw(260+900*(t/.34)**2)*np.minimum(1,t*30)*.5*(t<.12)+bp(nz(t),900,4000)*.25*(t<.12); u=t-.11; return fit(z+(u>0)*(np.sin(2*np.pi*95*u)*ex(np.maximum(u,0),16)*1.2+bp(nz(t),300,1600)*ex(np.maximum(u,0),50)*.8))
def key(): t=T(.16); return fit(bp(nz(t),1800,6500)*ex(t,90)+np.sin(2*np.pi*190*t)*ex(t,45)*.8+np.where(t>.07,bp(nz(t),2500,8000)*ex(np.maximum(t-.07,0),110)*.45,0))
def hop(): t=T(.30); return fit(sw(280+620*(t/.3)**.7)*np.sin(np.pi*t/.3)**.6)
def tock(f=760): t=T(.2); return fit(np.sin(2*np.pi*f*t)*ex(t,38)+.6*np.sin(2*np.pi*f*2.41*t)*ex(t,60)+bp(nz(t),1500,5000)*ex(t,200)*.7)
def stop(): t=T(.22); return fit(np.sin(2*np.pi*125*t)*ex(t,24)+bp(nz(t),700,3500)*ex(t,55)+.4*np.sin(2*np.pi*1650*t)*ex(t,30))
def ratch(): 
    x=np.zeros(int(.34*sr)); 
    for k in range(6): c=key()[:int(.05*sr)]; o=int(k*.05*sr); x[o:o+len(c)]+=c
    return fit(x)
def lose():          # a cash drawer that sinks
    t=T(.62); f=np.where(t<.2,392,np.where(t<.4,330,247-60*np.maximum(t-.4,0)/.22)); p=np.cumsum(f)/sr; q=(np.mod(p,1)-.5); return fit(bp(q,150,2600)*np.minimum(1,t*60)*(1-.6*(t/.62)**3))
def flies(d=.72,f0=175,n=9):
    t=T(d); x=0
    for k in range(n): f=f0*(1+R.uniform(-.18,.3))*(1+.05*np.sin(2*np.pi*R.uniform(3,8)*t+k)); st=k/n*d*.6; x=x+(np.mod(np.cumsum(f)/sr,1)-.5)*np.clip((t-st)*12,0,1)
    return fit(bp(x,250,3800)*np.minimum(1,(d-t)*8))
def alarm(d=.92): t=T(d); g=(np.mod(t*17,1)<.6)*ex(np.mod(t*17,1)/17,40); return fit((np.sin(2*np.pi*2090*t)+.7*np.sin(2*np.pi*2760*t)+.4*np.sin(2*np.pi*4180*t))*g*np.minimum(1,(d-t)*10))
E_=[('jerk',jerk,16,.34),('jerk2',jerk,32,.22),('key',key,272,.42),('hop',hop,288,.085),('tock',tock,312,.34),('hat',lambda:tock(430),318,.20),('ratchet',ratch,423,.22),('stop1',stop,432,.30),('stop2',stop,448,.30),('stop3',stop,464,.34),('stop4',stop,480,.36),('lose',lose,484,.17),('flies',flies,496,.18),('fly',lambda:flies(.9,165,4),524,.09),('alarm',alarm,608,.16)]
b=a.copy(); fx=np.zeros_like(a)
for n,f,g,v in E_:
    x=f()*v; o=int(g/F*sr)-int(.004*sr); m=min(len(x),len(b)-o); fx[o:o+m]+=x[:m,None]; r=np.sqrt((a[o:o+m]**2).mean()); print(n,round(g/F,2),'song rms %.3f fx rms %.3f'%(r,np.sqrt((x**2).mean())))
b=a+fx; p=np.abs(b).max(); print('peak',p); np.set_printoptions(precision=3)
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
e=maximum_filter1d(np.abs(b).max(1),int(.006*sr)); g=np.minimum(1,.80/np.maximum(e,1e-6)); g=gaussian_filter1d(-maximum_filter1d(-g,int(.008*sr)),.0015*sr); b=np.clip(b*g[:,None],-.84,.84)
n_=int(842/30*sr); b=b[:n_]; m_=int(.012*sr); b[-m_:]*=np.linspace(1,0,m_)[:,None]; b[:int(.003*sr)]*=np.linspace(0,1,int(.003*sr))[:,None]
sf.write('final_audio.wav',b,sr); sf.write('fx.wav',fx,sr)
