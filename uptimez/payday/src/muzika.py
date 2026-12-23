"""Corporate Paradise for PAYDAY. A: the last chorus as an 11-bar ring, its drop on the press's break; B: the robot's lines and the "Uptime Z" sting. Stems: UVR-MDX-NET-Voc_FT."""
import payday_paths as PTH
import numpy as np,soundfile as sf,subprocess as sp,librosa
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;SONG=PTH.SONG;BAR=.68661647*4 if 0 else 60/86*4;K=None
def stem(n):y,sr=sf.read(PTH.OUT+f'/stems/st_{n}_0.wav');return librosa.resample(y.T,orig_sr=sr,target_sr=SR)
def stretch(x,r):
    sf.write(PTH.OUT+'/_a.wav',x.T,SR,subtype='FLOAT');sp.run(['ffmpeg','-v','error','-y','-i',PTH.OUT+'/_a.wav','-af',f'rubberband=tempo={r:.6f}:pitchq=quality:transients=crisp','-c:a','pcm_f32le',PTH.OUT+'/_b.wav'],check=True);return sf.read(PTH.OUT+'/_b.wav')[0].T
def curve(t,pts,w=.05):
    """pts: (time, dB) steps, smoothed over w"""
    g=np.interp(t,[p[0] for p in pts],[p[1] for p in pts]);return 10**(g/20)
def ring_A(TD,TOTAL,BANG,STOP,CLUNK,SIP,EW,EAT,WASH):
    r=11*BAR/TOTAL;s=125.709-BANG*r;pre=1.;y,_=librosa.load(SONG,sr=SR,mono=False,offset=s-pre,duration=TOTAL*r+2*pre);T=s-pre+np.arange(y.shape[1])/SR;f=(T-s)/r                    # f = film time of every sample
    voc=np.zeros_like(y);has=np.zeros(y.shape[1])
    for n,o in(('b0',119.5),('up',136.5)):
        v=stem(n);i=int(round((o-T[0])*SR));a=max(0,i);b=min(y.shape[1],i+v.shape[1]);voc[:,a:b]=v[:,a-i:b-i];has[a:b]=1
    print('ratio',round(r,4),'song start',round(s,3))
    inst=y-voc;low=lambda x,hz:sosfiltfilt(butter(2,hz,fs=SR,output='sos'),x)
    sm=lambda x,a,b,w=.04:np.clip((x-a)/w+.5,0,1)-np.clip((x-b)/w+.5,0,1)
    # the head: only the band, the cut-off word stays out; the last bar likewise ends on the band
    m0=1-sm(T,0,122.42,.12);out=inst+voc*m0
    wall=low(y,420)
    # (no wall before the break any more)                                    # the dead stop: the song is behind a wall
    a=sm(f,CLUNK-.01,CLUNK+1.55,.05);b=low(inst,500)*10**(-3/20)+voc*10**(3/20);out=out*(1-a)+b*a       # the clunk: the band goes behind the wall, the choir's "Uptime Z" stays
    g=curve(f,[(-9,0),(BANG-1.8,0),(BANG-.9,-2),(BANG-.02,-2),(BANG,-7),(BANG+.55,-4),(BANG+1.,0),(TD-.03,0),(TD,-6),(TD+.22,-6),(TD+.5,0),(CLUNK-.02,0),(CLUNK,-3),(CLUNK+.25,-1),(CLUNK+.6,-1),(CLUNK+.78,-6),(CLUNK+1.3,-6),(CLUNK+1.5,0),(SIP-.08,0),(SIP,-15),(SIP+.60,-15),(SIP+.72,0),(EW-.10,0),(EW,-15),(EW+.48,-15),(EW+.75,0),(EAT-.05,0),(EAT,-8),(WASH+.35,-8),(WASH+.8,0),(99,0)])
    z=stretch(out*g,r);n=round(TOTAL*SR);i=round(pre/r*SR);c=z[:,i:i+n].copy();x=int(.030*SR);u=np.linspace(0,1,x);c[:,:x]=c[:,:x]*np.sqrt(u)+z[:,i+n:i+n+x]*np.sqrt(1-u);return c.T
def speaker(v):
    """the lift's loudspeaker"""
    v=sosfilt(butter(3,[260,4600],'band',fs=SR,output='sos'),v);v=np.tanh(2.2*v/np.abs(v).max());return v/np.abs(v).max()
def say(parts,r,gap=.10):
    """parts: (stem, its start in the song, from, to); each part whole, only the pause between them shortened"""
    o=[]
    for n,s,a,b in parts:
        v=stem(n).mean(0)[int((a-s)*SR):int((b-s)*SR)];e=int(.02*SR);v[:e]*=np.linspace(0,1,e);v[-e:]*=np.linspace(1,0,e);o+=[v,np.zeros(int(gap*r*SR))]
    x=np.concatenate(o[:-1]);return speaker(stretch(np.stack([x,x]),r).mean(0))
def lines():
    return dict(op=say([('r0',152,156.72,157.70),('r0',152,157.90,159.)],1.08),cl=say([('r2',162,163.2,166.65)],1.22),
      em=say([('r1',155,159.9,162.08)],1.22),up=say([('r3',166,167.42,168.56)],1.0),nn=say([('r3',166,168.60,170.34)],1.25),nine=say([('r4',171,172.35,173.62)],1.25))
def sting(d):
    y,_=librosa.load(SONG,sr=SR,mono=False,offset=1.95,duration=d+1.2);n=y.shape[1];t=np.arange(n)/SR;y=y*np.minimum(1,t/.05)
    # the press cuts it: the tape runs down and rings out, never a hard gate
    k=int(d*SR);rate=np.r_[np.ones(k),np.maximum(0,1-np.arange(n-k)/SR/.45)];pos=np.minimum(np.cumsum(rate),n-1);z=np.stack([np.interp(pos,np.arange(n),c) for c in y])
    z*=np.r_[np.ones(k),np.maximum(0,1-np.arange(n-k)/SR/.45)**1.2];return z
