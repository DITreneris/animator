"""The gag motif from the one bought guitar note (G4, 391 Hz): notes 1-2 up (A4, C5), note 3 low and wrong (B flat 3). Also the cut voices. python3 natos.py"""
import numpy as np, wave
S=48000
rd=lambda f:(lambda w:np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.)(wave.open(f))
def wr(f,x):
    w=wave.open(f,"w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()); w.close()
def cut(x,a,b,i=.005,o=.06):
    y=x[int(a*S):int(b*S)].copy(); n=int(i*S); y[:n]*=np.linspace(0,1,n); n=int(o*S); y[-n:]*=np.linspace(1,0,n); return y
m=cut(rd("motyvas.wav"),0,.55,.001,.25)
note=lambda hz:np.interp(np.arange(int(len(m)*391./hz))*hz/391.,np.arange(len(m)),m)
a,b,c=note(440.),note(523.25),note(233.08); up=np.zeros(int(.16*S)+len(b)); up[:len(a)]+=a*.9; up[int(.16*S):]+=b
wr("motyvas_12.wav",up*.7); wr("motyvas_3.wav",np.r_[c,np.zeros(100)]*.9)
al=np.zeros(int(1.0*S)+len(c)); al[:len(up)]+=up; al[int(.62*S):int(.62*S)+len(c)]+=c; wr("motyvas_visas.wav",al*.7)
s=rd("sunus.wav"); wr("sunus_1.wav",cut(s,.08,1.12)); k=rd("cain_suksnis.wav"); wr("cain_krinta.wav",cut(k,.05,.93)); wr("cain_uf.wav",cut(k,2.22,2.75))
for f in ("motyvas_12","motyvas_3","motyvas_visas","sunus_1","cain_krinta","cain_uf"):
    x=rd(f+".wav"); print(f,round(len(x)/S,2),"s peak",round(20*np.log10(abs(x).max()),1))
