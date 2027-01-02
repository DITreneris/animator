import sherpa_onnx as s, soundfile as sf, numpy as np, sys
k=int(sys.argv[1]); SR=44100; L=20*SR; O=SR
x,sr=sf.read('bugs44.wav',dtype='float32',start=max(0,k*L-O),stop=(k+1)*L+O)
c=s.OfflineSourceSeparationConfig(model=s.OfflineSourceSeparationModelConfig(uvr=s.OfflineSourceSeparationUvrModelConfig(model='voc.onnx'),num_threads=2))
o=s.OfflineSourceSeparation(c).process(sample_rate=sr,samples=np.ascontiguousarray(x.T))
np.save(f'p{k}.npy',np.stack([np.array(z.data)[:,:len(x)] for z in o.stems[:2]]).astype(np.float32)); print(k,o.sample_rate,len(x))
