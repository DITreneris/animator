"""Mix the alternative soundtracks and retain the dialogue stem for editing."""
import numpy as np
from scipy.io import wavfile
sr,fx=wavfile.read('full.wav')
s2,dialogue=wavfile.read('voice.wav')
assert sr==s2==48000 and fx.shape==(960000,2) and len(dialogue)==960000
fx=fx.astype(float)/32768.
d=dialogue.astype(float)/32768.
f=np.arange(len(d))/1600.
env=np.ones_like(d)
for a,b,duck in [(5,28,.32),(58,75,.36),(396,419,.14)]:
 env*=np.interp(f,[a-3,a,b-.6,b if b==419 else b+3],[1,duck,duck,1])
# Voice centered for phone playback, energy matched to the brighter plucks.
d*=.59
mix=fx*env[:,None]+d[:,None]
for name,x in [('speech',mix),('effects',fx)]:
 assert abs(x).max()<1
 wavfile.write(name+'.wav',sr,(x*32767).astype('<i2'))
 print(name,'peak',round(20*np.log10(abs(x).max()),2))
 for a,b in [(0,36),(55,78),(105,162),(220,229),(396,419),(419,435),(518,548),(569,590)]:
  print(a,round(10*np.log10(np.mean(x[a*1600:b*1600]**2)),2))
