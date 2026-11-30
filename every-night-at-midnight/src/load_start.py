import numpy as np
from PIL import Image
SRC='../sources/'
S={k:[f'{k}_{j:02d}' for j in range(1,n+1)] for k,n in (('0001',5),('0002',7),('0003',5))}
def load(i): return np.asarray(Image.open(SRC+f'valsas_{i}.png').convert('RGB').resize((1080,1920),Image.LANCZOS))
out={}
for k,ids in S.items():
    for i in ids: out[i]=load(i)
np.savez('startframes.npz',**out); print(list(out))
