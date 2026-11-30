import sys
import numpy as np
import comp
comp.plate=np.load('cleanplate.npy').astype(np.float32)
Z=np.load('frames.npz'); N={}; S=np.load('startframes.npz')
Y0,Y1,X0,X1=429,1491,9,1071
def raw(k):
    src=N if k.startswith('n') else (S if '_' in k and k[:4] in ('0001','0002','0003') and k[5:7].isdigit() and k[:4]+'_'+k[5:] in S.files else Z)
    return src[k][Y0:Y1,X0:X1].astype(np.float32)
def composite(k):
    fr=raw(k); a=comp.alpha_for(fr)[...,None]
    return comp.plate*(1-a)+fr*a, a[...,0]
