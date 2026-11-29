import sys
import numpy as np, cv2
from scipy import ndimage as ndi
from comp2 import composite, raw, comp
from meas import measure
plate=comp.plate
TARGET_H=841.0; TOE=(898.0,546.0)
def cut(k, mirror=False):
    fr=raw(k); c,a=composite(k); M=measure(k)
    s=TARGET_H/(M['bot']-M['top'])
    A=np.array([[s,0,TOE[1]-s*M['toex']],[0,s,TOE[0]-s*M['bot']]],np.float64)
    if mirror:
        F=np.array([[-1,0,2*TOE[1]],[0,1,0],[0,0,1]]); A=(F@np.vstack([A,[0,0,1]]))[:2]
    A=A.astype(np.float32)
    fw=cv2.warpAffine(fr,A,(1062,1062),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    aw=np.clip(cv2.warpAffine(a.astype(np.float32),A,(1062,1062),flags=cv2.INTER_LINEAR),0,1)
    return fw,aw
def smoke_layer(k):
    ymin=590 if (k.startswith('0001_') or k in ('0002_01','0002_02')) else (300 if k.startswith('0002_') else 0)
    fr=raw(k); c,a=composite(k)
    R,G,B=fr[...,0],fr[...,1],fr[...,2]; lum=fr.mean(2)
    sm=(R-B>45)&(G<115)&(lum<135)&(lum>62)&(a>0.15)
    sm[:ymin]=False
    sm=ndi.binary_opening(sm,iterations=1)
    lab,n=ndi.label(sm); s=ndi.sum(sm,lab,range(1,n+1)); sm=np.isin(lab,[i+1 for i,v in enumerate(s) if v>2500])
    old=ndi.binary_dilation((a>0.3)&~ndi.binary_dilation(sm,iterations=1),iterations=4)
    sm=sm&~old
    smf=ndi.binary_fill_holes(ndi.binary_closing(np.pad(sm,40),iterations=10)[40:-40,40:-40])
    rows=sm.sum(1)>90; L=np.argmax(sm,1); R=sm.shape[1]-1-np.argmax(sm[:,::-1],1)
    xx=np.arange(sm.shape[1])[None,:]
    rowfill=rows[:,None]&(xx>=L[:,None])&(xx<=R[:,None])
    smf=smf|(old&rowfill&(a>0.3))
    w=sm.astype(np.float32)
    num=np.stack([ndi.gaussian_filter(fr[...,j]*w,25) for j in range(3)],2); den=ndi.gaussian_filter(w,25)[...,None]+1e-4
    col=np.where(sm[...,None],fr,num/den)
    col=ndi.gaussian_filter(col,(0.8,0.8,0))*0.93
    sa=ndi.gaussian_filter(smf.astype(np.float32),1.6)*0.96
    return col,sa
def spin_frame(dk,mirror,smk):
    fw,aw=cut(dk,mirror)
    out=plate.copy()
    if smk:
        col,sa=smoke_layer(smk); out=out*(1-sa[...,None])+col*sa[...,None]
    out=out*(1-aw[...,None])+fw*aw[...,None]
    return np.clip(out,0,255)
