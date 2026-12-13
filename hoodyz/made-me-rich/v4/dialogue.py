"""Generate three short lines using the existing Photo Booth voice pair."""
import numpy as np,subprocess as sp, json
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=48000
voice=np.zeros(sr*20)
def line(frame,v,text,curve,amp,vol):
    data=sp.check_output(['ffmpeg','-loglevel','error','-f','lavfi','-i','flite=voice='+v+':text='+text,'-af','aresample=48000,highpass=f=105,acompressor=threshold=0.075:ratio=4:attack=4:release=90','-f','f32le','-'])
    y=np.frombuffer(data,'<f4').astype(float)
    ids=np.flatnonzero(abs(y)>.006);y=y[ids[0]-400:ids[-1]+500]
    times=np.linspace(0,1,len(y))
    y*=np.interp(times,*zip(*amp))
    pos=np.cumsum(1/np.interp(times,*zip(*curve)))
    y=np.interp(np.arange(int(pos[-1])),pos,y)
    y+=sosfilt(butter(2,[1100,4100],fs=sr,btype='bandpass',output='sos'),y)*.27
    if v=='slt':
        # A light doubled edge for the robot, still intelligible on small speakers.
        y=y*(.92+.08*np.sin(2*np.pi*58*np.arange(len(y))/sr))
        y+=.15*np.r_[np.zeros(498),y[:-498]]+.065*np.r_[np.zeros(864),y[:-864]]
    y[:100]*=np.linspace(0,1,100);y[-250:]*=np.linspace(1,0,250)
    y=np.tanh(y*.24/np.sqrt(np.mean(y*y)))*vol
    k=int(frame*1600);voice[k:k+len(y)]=y
    print(text,frame,frame+len(y)/1600)
line(5,'rms','Make me rich!',[(0,1.19),(.17,1.32),(.34,1.06),(.47,1.17),(.57,1.50),(.72,1.30),(.85,1.13),(1,1.05)],[(0,1.04),(.38,.86),(.59,1.29),(.9,1.12)],.84)
line(58,'slt','Trust me.',[(0,1.12),(.30,1.01),(.69,1.10),(1,1.24)],[(0,1.06),(.45,1.1),(1,.89)],.74)
line(396.25,'slt','Reinvesting.',[(0,1.18),(.30,1.23),(.5,1.11),(.65,1.30),(1,1.16)],[(0,1),(.41,1.31),(.65,.94),(1,.92)],.75)
wavfile.write('voice.wav',sr,(voice*32767).astype('<i2'))
# Frame envelopes drive jaw opening and the antenna glow.
env=np.sqrt((voice.reshape(600,1600)**2).mean(axis=1))
open('levels.json','w').write(json.dumps(np.round(np.clip(env/.22,0,1),2).tolist()))
