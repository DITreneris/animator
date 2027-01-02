"""E10 mix with Don's song "Bugs" (bars of the song laid on the film's 14 bars; 48 kHz stereo). Voices and effects come from mix.py"""
src=open('mix.py').read(); exec(src.split('# a slow club groove')[0])
from scipy.signal import resample_poly
ve=lp(np.r_[np.abs(mixb['v'])]*3,4,1); ve=np.clip(ve/ve.max()*2.2,0,1)
S='local/'; H=48000; N=int(round(T_/30*H)); BARS=14; FB=N/BARS; SB=60/94.02*4; P0=.09; OFF=A['4']-5*FB/H      # the club cut is a downbeat
inst,sr=sf.read(S+'inst.wav'); voc,_=sf.read(S+'voc.wav')
MAP=[40,41,42,43,43,54,55,56,42,43,54,55,56,39]      # film bar -> song bar
def lay(a):
    o=np.zeros((N,2)); x=int(.012*H)
    for k,b in enumerate(MAP):
        m=int(round(FB)); p=(P0+b*SB-.010+(np.arange(-x,m+x)/FB)*SB)*sr; g=np.stack([np.interp(p,np.arange(len(a)),a[:,c]) for c in (0,1)],1)
        w=np.ones(len(p)); r=np.sin(np.linspace(0,np.pi/2,2*x)); w[:2*x]=r; w[-2*x:]=r[::-1]; i=(int(round(OFF*H+k*FB))-int(.010*H)+np.arange(-x,m+x))%N; np.add.at(o,i,g*w[:,None])
    return o
I,V=lay(inst),lay(voc); tt=np.arange(N)/H; env=lambda p: np.interp(tt,[q[0] for q in p],[q[1] for q in p])[:,None]
up=lambda a: np.resize(resample_poly(a,H,SR),N) if SR!=H else a[:N]
def f3(a,f): return sosfilt(butter(2,f,fs=H,output='sos'),np.concatenate([a]*3),axis=0)[N:2*N]
# voice of the song: the car's arrival, and one "Bugs, bugs, baby" on the party shot
e=.06; vg=env([(0,1),(4.72,1),(4.90,0),(A['5b']-.50,0),(A['5b']-.45,1),(A['5c']-.20,1),(A['5c']+.05,0),(A['8b']+.3,0),(A['8b']+.6,1),(99,1)])
full=env([(0,1),(4.80,1),(5.0,0),(A['4']-.02,0),(A['4'],1),(A['4b']-.01,1),(A['4b'],.0),(A['4c']-.01,0),(A['4c'],1),(A['7a'],1),(A['7b']-.02,.5),(A['7b'],0),(A['8b'],0),(A['8b']+.55,1),(99,1)])
lev=env([(0,1.2),(4.7,1.2),(5.0,.7),(A['4']-.35,.7),(A['4']-.02,.25),(A['4'],.95),(A['4b']-.01,.8),(A['4b'],.12),(A['4c']-.01,.12),(A['4c'],.7),(A['5a'],.7),(A['5a']+.3,.62),(A['5b']-.4,.95),(A['5c']-.2,.95),(A['5c']+.1,.62),(A['6'],.72),(A['6']+.4,.62),(A['7c']-.05,.6),(A['7c'],.28),(A['7c']+D7C,.28),(A['8a']+.1,.6),(A['8a']+3.5,.6),(A['8a']+3.7,.16),(A['8b'],.3),(A['8b']+.5,1.2),(99,1.2)])
song=I+V*vg*1.12; mut=f3(I,750)*1.25; vv=np.resize(np.interp(tt,np.arange(N_)/SR,ve),N)[:,None]; vv=np.maximum(np.roll(vv,-int(.14*H),0),vv)      # ducks before the first word
mu=(song*full+mut*(1-full))*lev*(1-.80*vv)
pw=sf.read('pp/party.wav')[0].astype(float); pw=pw if pw.ndim==1 else pw.mean(1); x_=int(.35*SR); w_=np.linspace(0,1,x_); q=pw.copy(); q[:x_]=q[:x_]*w_+q[-x_:]*(1-w_); q=q[:-x_]; q/=np.sqrt((q**2).mean()); q=lp(np.resize(q,N_),2400)
ing=env([(0,0),(A['4']-.01,0),(A['4'],1),(A['4b'],1),(A['4b']+.02,.15),(A['4c'],1),(A['7a'],1),(A['7b'],0),(99,0)]); mur=up(q)[:,None]*ing*.0075*(1-.5*vv)
fx=mixb['fx']; fx=np.tanh(fx*.55)*.62; v=mixb['v']*1.55; G=float(sys.argv[1]) if sys.argv[1:] and sys.argv[1]!='none' else .62
v2,fx2=up(v)[:,None],up(fx)[:,None]; bed=mu*G+mur; y=v2+fx2+bed; y=np.tanh(y*.95)/np.tanh(.95); y*=.93/np.abs(y).max(); sf.write('film_s0.wav',np.concatenate([y]*3).astype(np.float32),H,subtype='FLOAT')
import subprocess
def run(db): subprocess.run(['ffmpeg','-y','-v','error','-i','film_s0.wav','-af',f'volume={db}dB,alimiter=limit=0.80:attack=3:release=70:level=false:latency=true','-c:a','pcm_f32le','film_s1.wav'],check=True); return sf.read('film_s1.wav')[0][N:2*N]
import re
def lufs(a): sf.write('t.wav',a.astype(np.float32),H,subtype='FLOAT'); r=subprocess.run(['ffmpeg','-i','t.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+)',r)[-1])
db=3.
for _ in range(4): z=run(db); l=lufs(z); db+=(-15.0-l)*.9
sf.write('film_a.wav',z.astype(np.float32),H,subtype='PCM_24'); print('LUFS',l,'seam step',np.abs(z[0]-z[-1]).max())
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9)
LN=[('im_don',4.993,5.829),('inside',6.029,7.813),('fan',10.133,10.892),('ruleis',11.072,12.368),('like',12.94,14.992),('finish',15.112,16.505),('dad',16.573,17.206),('sentence',17.567,18.493),('earned',27.253,28.272),('owner',30.04,31.546),('rules',31.826,33.197)]
for n,a,b in LN: s=slice(int(a*H),int(b*H)); print('%-9s voice over bed %.1f dB, over bed+fx %.1f'%(n,r(v2[s])-r(bed[s].mean(1)),r(v2[s])-r((bed+fx2)[s].mean(1))))
for k in range(36): print(k,'%.0f'%r(z[k*H:(k+1)*H]),end=' | ')
