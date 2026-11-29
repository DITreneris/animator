import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from load import ORDER
Z=np.load('frames.npz')
Y0,Y1,X0,X1=429,1491,9,1071
plate=np.load('plate.npy')
def alpha_for(fr):
    d=np.abs(fr-plate).max(2)
    core=d>55
    lab,n=ndi.label(ndi.binary_dilation(core,iterations=4))
    if n:
        sz=ndi.sum(core,lab,range(1,n+1)); keep=[i+1 for i,s in enumerate(sz) if s>1500]
        coreK=np.isin(lab,keep)
    else: coreK=core
    soft=np.clip((ndi.gaussian_filter(d,1.2)-14)/22,0,1)
    near=ndi.binary_dilation(coreK,iterations=28)
    a=soft*near
    a=np.maximum(a,ndi.gaussian_filter(ndi.binary_fill_holes(ndi.binary_closing(coreK,iterations=3)).astype(float),1.0))
    return np.clip(a,0,1)
def comp(k):
    fr=Z[k][Y0:Y1,X0:X1].astype(np.float32); a=alpha_for(fr)[...,None]
    return plate*(1-a)+fr*a, a[...,0]
if __name__=='__main__':
    ks=['0002','0004','0018_06','0019_03','0019_05','0045']
    t=Image.new('RGB',(len(ks)*354,2*354))
    for j,k in enumerate(ks):
        c,a=comp(k)
        t.paste(Image.fromarray(c.astype(np.uint8)).resize((354,354)),(j*354,0))
        t.paste(Image.fromarray((a*255).astype(np.uint8)).resize((354,354)).convert('RGB'),(j*354,354))
    t.save('compcheck.png')
