import payday_paths as PTH,os
import sys,sherpa_onnx as so,numpy as np,librosa,soundfile as sf
M=PTH.SONG
y,sr=librosa.load(M,sr=44100,mono=False,offset=float(sys.argv[2]),duration=float(sys.argv[3])-float(sys.argv[2]));
c=so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(uvr=so.OfflineSourceSeparationUvrModelConfig(model=os.environ['UVR_MODEL']),num_threads=1))
s=so.OfflineSourceSeparation(c)
for n,a,b in((sys.argv[1],float(sys.argv[2]),float(sys.argv[3])),):
    x=np.ascontiguousarray(y,dtype=np.float32);o=s.process(sample_rate=sr,samples=x)
    for i,q in enumerate(o.stems):
        d=np.array(q.data);d=d if d.shape[0]==2 else d.T;sf.write(PTH.OUT+f'/stems/st_{n}_{i}.wav',d.T,o.sample_rate);print(n,i,d.shape,o.sample_rate,round(float(20*np.log10(np.sqrt((d**2).mean())+1e-9)),1))
