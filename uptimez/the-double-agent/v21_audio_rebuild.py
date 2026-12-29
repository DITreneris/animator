"""v21's sound rebuilt from the scenes' own mix() (the film file itself is not in the repo): -> /tmp/v21.f32"""
import sys,os,subprocess,importlib; sys.path.insert(0,"/home/claude/src/animator/uptimez/src")
import numpy as np
B=[0,273,536,904,1156,1396,1764,2244]; T="/tmp/v21a"; os.makedirs(T,exist_ok=True); L=[]
def ff(i,o,af): subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i",i,"-af",af,"-ar","48000","-ac","1","-f","f32le",o],check=True)
for s in range(1,8):
    n=B[s]-B[s-1]; m=importlib.import_module("da_anim_s%d"%s); assert "s%d_v%d"%(s,m.VER) in " ".join(["s1_v28","s2_v12","s3_v15","s4_v11","s5_v15","s6_v16","s7_v20"])
    p=T+"/s%d.f32"%s; m.mix(n/30,p); ff(p,p+"n","loudnorm=I=-15:TP=-1.5:LRA=11"); a=np.fromfile(p+"n",np.float32); k=n*1600; a=np.pad(a,(0,max(0,k-len(a))))[:k]; L.append(a); print(s,n,round(float(np.abs(a).max()),2),flush=True)
import da_roughcut as R
n81=int(round(R.LEN81*30)); n=n81+int(round(R.LEN91*30)); R.audio_89(n,n81,T+"/e.f32"); e=np.fromfile(T+"/e.f32",np.float32); L.append(np.pad(e,(0,max(0,n*1600-len(e))))[:n*1600])
np.concatenate(L).tofile(T+"/all.f32"); ff(T+"/all.f32","/tmp/v21.f32","loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,volume=3.6dB,alimiter=limit=0.6:level=false")
print("all",len(np.fromfile("/tmp/v21.f32",np.float32))/48000,(2244+n)/30)
