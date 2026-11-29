import numpy as np, wave
SR=48000; DUR=7.5; B=0.5
rng=np.random.default_rng(5)
def hz(n):
    names={'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'Ab':8,'A':9,'Bb':10,'B':11}
    p,o=n[:-1],int(n[-1]); return 440*2**((names[p]+12*(o+1)-69)/12)
def env(t,a,tau): return np.minimum(1,t/a)*np.exp(-t/tau)
def box(f,amp,dur=2.0):
    t=np.arange(int(dur*SR))/SR; ph=2*np.pi*f*t
    return amp*(np.sin(ph)*env(t,.002,.8)+.3*np.sin(2*ph)*env(t,.002,.3)+.2*np.sin(2.76*ph)*env(t,.002,.15))
def xylo(f,amp,dur=0.9):
    t=np.arange(int(dur*SR))/SR; ph=2*np.pi*f*t
    return amp*(np.sin(ph)*env(t,.001,.22)+.5*np.sin(3.93*ph)*env(t,.001,.06)+.25*np.sin(9.2*ph)*env(t,.001,.02)+.15*rng.normal(0,1,len(t))*env(t,.0005,.004))
def pizz(f,amp,dur=1.0):
    N=int(SR/f); buf=rng.uniform(-1,1,N); out=np.zeros(int(dur*SR))
    for i in range(len(out)):
        out[i]=buf[i%N]; buf[i%N]=0.497*(buf[i%N]+buf[(i+1)%N])
    t=np.arange(len(out))/SR
    return amp*out*np.exp(-t/0.35)
def bow(fs,amp,dur=1.3):
    t=np.arange(int(dur*SR))/SR; s=0
    for f in fs:
        vib=1+0.006*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/0.3)
        ph=2*np.pi*np.cumsum(f*vib)/SR
        saw=sum(((-1)**(k+1))*np.sin(k*ph)/k for k in range(1,14))
        s=s+saw
    e=np.minimum(1,t/0.05)*np.where(t<dur-0.25,1,np.clip((dur-t)/0.25,0,1))
    s=s*e
    a=np.exp(-2*np.pi*3500/SR); y=np.zeros_like(s)
    for i in range(1,len(s)): y[i]=(1-a)*s[i]+a*y[i-1]
    return amp*y
def bell(f,amp,dur=3.0):
    t=np.arange(int(dur*SR))/SR
    parts=[(0.5,1,2.2),(1,0.8,1.6),(1.19,0.5,1.2),(1.56,0.4,0.9),(2.0,0.35,0.7),(2.74,0.25,0.5)]
    return amp*sum(a*np.sin(2*np.pi*f*r*t)*env(t,.002,tau) for r,a,tau in parts)
def boom(amp,dur=1.8):
    t=np.arange(int(dur*SR))/SR; f=50*np.exp(-t*0.5)
    return amp*np.sin(2*np.pi*np.cumsum(f)/SR)*env(t,.01,.6)
ev=[]
def at(b,s): ev.append((b*B,s))
# bar1: spin, G minor waltz
for b,n in [(0,'D5'),(1,'G5'),(2,'Bb5')]: at(b,xylo(hz(n),.45)); at(b,box(hz(n),.35))
at(2.5,xylo(hz('A5'),.3))
# bar2: spin goes on, the theme climbs (C minor)
for b,n in [(3,'C6'),(4,'Bb5'),(5,'G5'),(5.5,'Eb5')]: at(b,xylo(hz(n),.42)); at(b,box(hz(n),.33))
# bar3: the devil forms, chromatic creep
for b,n in [(6,'A5'),(6.5,'G#5'),(7,'G5'),(7.5,'F#5'),(8,'G5'),(8.5,'Eb5')]: at(b,xylo(hz(n),.4)); at(b,box(hz(n),.22))
# bar4: the bite - tritone, midnight bell, boom; then bones
at(9,bow([hz('A4'),hz('Eb5')],.32,1.4)); at(9,bell(hz('D4'),.55)); at(9,boom(.75))
for b,n in [(10,'D5'),(10.5,'C#5'),(11,'C5'),(11.5,'B4')]: at(b,xylo(hz(n),.5))
# bar5: ballerina returns, resolve to dominant
for b,n in [(12,'Bb4'),(13,'A4'),(14,'F#4'),(14.5,'A4')]: at(b,xylo(hz(n),.35)); at(b,box(hz(n),.35))
for bar,(bn,ch) in enumerate([('G2',['Bb3','D4']),('C3',['Eb4','G4']),('D2',['C4','F#4']),('Eb2',['A3','C4']),('D2',['F#3','C4'])]):
    at(bar*3,pizz(hz(bn),.6))
    for k in (1,2):
        for c in ch: at(bar*3+k,pizz(hz(c),.18,0.6))
L=int(DUR*SR); buf=np.zeros(3*L)
for cyc in range(3):
    for t,s in ev:
        i=int((cyc*DUR+t)*SR); n=min(len(s),len(buf)-i); buf[i:i+n]+=s[:n]
ir_t=np.arange(int(1.4*SR))/SR; ir=rng.normal(0,1,len(ir_t))*np.exp(-ir_t/0.45); ir[0]=0; ir/=np.abs(ir).sum()/7
n2=len(buf)+len(ir); wet=np.fft.irfft(np.fft.rfft(buf,n2)*np.fft.rfft(ir,n2))[:len(buf)]
mix=(buf+0.45*wet)[L:2*L]
dl=int(0.013*SR); st=np.stack([mix,np.roll(mix,dl)*0.9+mix*0.1],1); st/=np.abs(st).max()/0.89
pcm=(st*32767).astype(np.int16)
for name,data in [('macabre_loop.wav',pcm),('macabre_loop_x3.wav',np.concatenate([pcm]*3))]:
    with wave.open(name,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())
print('ok seam',float(np.abs(st[0]-st[-1]).max()))
