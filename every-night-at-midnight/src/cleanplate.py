import sys
import numpy as np, cv2; from PIL import Image
from scipy import ndimage as ndi
import comp
Z=np.load('frames.npz')
f0=Z['0001'][429:1491,9:1071].astype(np.float32)
H=1062; yy,xx=np.mgrid[:H,:H]
a=comp.alpha_for(f0)>0.04
red=(f0[...,0]-f0[...,2]>95)&(f0[...,1]<120)&(xx>330)&(xx<800)&(yy<880)
m=ndi.binary_fill_holes(ndi.binary_closing(a|red,iterations=8))
m=ndi.binary_dilation(m,iterations=14)
top=m&(yy<834); toe=m&(yy>=826)&(yy<900)&(xx>455)&(xx<640)
# smooth backdrop model from known pixels
known=(~m)&(xx>150)&(xx<915)&(yy<842)
low=f0-0
num=np.stack([ndi.gaussian_filter(f0[...,k]*known,40) for k in range(3)],2); den=ndi.gaussian_filter(known.astype(np.float32),40)[...,None]
s1=num/np.maximum(den,1e-4)
num2=np.stack([ndi.gaussian_filter(f0[...,k]*known,130) for k in range(3)],2); den2=ndi.gaussian_filter(known.astype(np.float32),130)[...,None]
s2=num2/np.maximum(den2,1e-4)
wt=np.clip(den/0.15,0,1)
smooth=s1*wt+s2*(1-wt)
# grain tile from clean backdrop patch
patch=f0[200:430,235:345]; pg=patch-cv2.GaussianBlur(patch,(0,0),8)
tile=np.concatenate([pg,pg[:,::-1]],1); tile=np.concatenate([tile,tile[::-1]],0)
g=np.tile(tile,(H//tile.shape[0]+1,H//tile.shape[1]+1,1))[:H,:H]
fill=smooth+g
w=ndi.gaussian_filter(top.astype(np.float32),5)[...,None]
out=f0*(1-w)+fill*w
xl,xr=452,642
for y in range(826,900):
    L=out[y,xl-6:xl].mean(0); R=out[y,xr:xr+6].mean(0)
    t=np.linspace(0,1,xr-xl)[:,None]
    out[y,xl:xr]=L*(1-t)+R*t
out[826:900,xl-3:xr+3]=cv2.GaussianBlur(out[820:906,xl-9:xr+9],(0,0),1.2)[6:-6,6:-6]
np.save('cleanplate.npy',out); Image.fromarray(np.clip(out,0,255).astype('uint8')).save('cleanplate.png')
