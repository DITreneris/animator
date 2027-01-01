"""Going Down: dry lines. Kokoro, local, free. "Safe?" is a stand-in until Filipe's own take.   KOKORO_DIR=/home/claude/models/kokoro python3 balsai.py"""
import os,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
O=os.path.dirname(os.path.abspath(__file__))+"/balsai/"; M="/home/claude/models/kokoro/"; K=Kokoro(M+"kokoro-v1.0.int8.onnx",M+"voices-v1.0.bin")
def tight(a,sr): w=sr//100; e=np.array([np.sqrt((a[i:i+w]**2).mean()) for i in range(0,len(a)-w,w)]); q=np.nonzero(e>e.max()*.04)[0]; return a[max(0,(q[0]-2)*w):min(len(a),(q[-1]+6)*w)].copy()
for n,t,v,s,l in (("safe","Safe?","im_nicola",.85,"en-us"),("obviously","Obviously.","bm_george",.92,"en-gb"),("open","Open wide!",sys.argv[1],.95,"en-us"),("ruby","Nothing ever happens here.","af_sarah",1.0,"en-us"),("vote","Vote Cain!","am_michael",.95,"en-us")):
    a,sr=K.create(t,voice=v,speed=s,lang=l); a=tight(a,sr); sf.write(O+n+".wav",a/np.abs(a).max()*.9,sr); print(n,v,round(len(a)/sr,2))
