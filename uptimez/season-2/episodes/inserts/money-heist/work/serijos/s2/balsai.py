"""Going Up: the dry lines (Kokoro, local, free). Filipe is ep 1's own take.   KOKORO_DIR=/home/claude/models/kokoro python3 balsai.py"""
import os,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
os.environ.setdefault("KOKORO_DIR","/home/claude/models/kokoro"); sys.path.insert(0,"/home/claude/animator/uptimez/src")
O=os.path.dirname(os.path.abspath(__file__))+"/balsai/"; M=os.environ["KOKORO_DIR"]+"/"; K=Kokoro(M+"kokoro-v1.0.int8.onnx",M+"voices-v1.0.bin")
def tight(a,sr): w=sr//100; e=np.array([np.sqrt((a[i:i+w]**2).mean()) for i in range(0,len(a)-w,w)]); q=np.nonzero(e>e.max()*.04)[0]; return a[max(0,(q[0]-2)*w):min(len(a),(q[-1]+6)*w)].copy()
for n,t,v,s,l in (("guard","Guard this.","am_michael",.88,"en-us"),("vote","Vote Cain!","am_michael",.90,"en-us"),("shh","Shh!","bm_lewis",.88,"en-gb"),("vale","Not impressed.","bm_george",.90,"en-gb"),("ruby","Perfect.","af_sarah",.88,"en-us")):
    a,sr=K.create(t,voice=v,speed=s,lang=l); a=tight(a,sr); sf.write(O+n+".wav",a/np.abs(a).max()*.9,sr); print(n,round(len(a)/sr,2))
import sound_iwry as si; a=si.robotize(si.say("Zero results.","am_echo",1.12),2,.20,.45); sf.write(O+"zero.wav",a/np.abs(a).max()*.9,48000); print("zero",round(len(a)/48000,2))
