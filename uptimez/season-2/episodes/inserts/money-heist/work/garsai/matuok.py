import numpy as np, wave
def rd(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768., w.getframerate()
def env(x,sr,h=.01): n=int(sr*h); return np.sqrt(np.mean(x[:len(x)//n*n].reshape(-1,n)**2,1))
x,sr=rd("filipe_me_safe.wav"); e=env(x,sr); on=e>.012; seg=[]; i=0
while i<len(on):
    if on[i]:
        j=i
        while j<len(on) and on[j:j+22].any(): j+=1
        if j-i>6: seg.append((i/100,j/100,round(float(20*np.log10(e[i:j].max())),1)))
        i=j
    else: i+=1
print("segments",seg)
for k,(a,b,_) in enumerate(seg,1):
    a_=max(0,a-.04); y=x[int(a_*sr):int(min(len(x)/sr,b+.10)*sr)].copy(); n=int(.01*sr); y[:n]*=np.linspace(0,1,n); y[-4*n:]*=np.linspace(1,0,4*n)
    w=wave.open(f"filipe_{k}.wav","w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y*32767).astype(np.int16).tobytes()); w.close()
for f in ("G1_bang.wav","G2_spyruokles.wav"):
    x,sr=rd(f); e=env(x,sr); db=20*np.log10(e+1e-6); print(f,"onset",np.argmax(e>.1*e.max())/100,"peak",e.argmax()/100,"-30dB tail",np.where(db>db.max()-30)[0][-1]/100,"env/0.1s",[round(float(v)) for v in db[::10]])
x,sr=rd("tema_bolero.wav")
import numpy.fft as F
h=480; W=2048; fr=np.lib.stride_tricks.sliding_window_view(x,W)[::h]*np.hanning(W); S=np.log1p(50*np.abs(F.rfft(fr,axis=1))); fl=np.maximum(np.diff(S,axis=0),0).sum(1); fl-=np.convolve(fl,np.ones(50)/50,"same"); fr_=sr/h
best=max(((np.abs(np.sum(fl*np.exp(-2j*np.pi*b/60*np.arange(len(fl))/fr_))),b) for b in np.arange(90,160,.1)),key=lambda q:q[0]); b=best[1]
ph=np.angle(np.sum(fl*np.exp(-2j*np.pi*b/60*np.arange(len(fl))/fr_))); print("BPM",round(b,1),"first beat",round((-ph/(2*np.pi))%1*60/b,3))
e=20*np.log10(env(x,sr,.5)+1e-6); print("theme level/0.5s",[round(float(v)) for v in e]); P=np.abs(F.rfft(x*np.hanning(len(x)))); q=F.rfftfreq(len(x),1/sr); c=np.zeros(12); m=(q>80)&(q<1500); np.add.at(c,(np.round(12*np.log2(q[m]/440)).astype(int))%12,P[m]**2); print("pitch A..G#",np.round(c/c.max(),2))
