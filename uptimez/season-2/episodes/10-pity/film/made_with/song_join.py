import numpy as np,soundfile as sf
SR=44100;L=20*SR;O=SR;n=sf.info('bugs44.wav').frames
y=np.zeros((2,2,n),np.float32);w=np.zeros(n,np.float32)
for k in range(8):
    p=np.load(f'p{k}.npy');a=max(0,k*L-O);m=min(p.shape[2],n-a);e=np.ones(m,np.float32)
    if k: e[:2*O]=np.linspace(0,1,2*O)
    if k<7: e[-2*O:]*=np.linspace(1,0,2*O)
    y[:,:,a:a+m]+=p[:,:,:m]*e;w[a:a+m]+=e
y/=np.maximum(w,1e-3);sf.write('voc.wav',y[0].T,SR);sf.write('inst.wav',y[1].T,SR)
