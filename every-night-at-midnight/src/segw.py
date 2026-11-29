import numpy as np
from PIL import Image
from scipy import ndimage as ndi
SRC='../sources/'
def wbox(a):
    lum=a.mean(2); H,W=lum.shape
    t=next(y for y in range(250,700) if lum[y,int(W*0.35):int(W*0.65)].mean()>120)
    r=lum[:,int(W*0.1):int(W*0.9)].mean(1)
    b=next(y for y in range(int(H*0.65),H) if r[y]<35)
    return t,b
def to_window(a):
    t,b=wbox(a); W=a.shape[1]
    crop=a[t:b-2,8:W-8]
    return np.asarray(Image.fromarray(crop.astype(np.uint8)).resize((1062,1062),Image.LANCZOS)).astype(np.float32)
def seg(c0, RIM=824, T=12.0, Yt=15, Xl=120, Xr=940, HAIRY=400):
    Yb=RIM+75
    c=c0[Yt:Yb,Xl:Xr]; lum=c.mean(2); H,W=lum.shape
    yy=np.arange(H)[:,None]+Yt
    dark=lum<75
    lines=ndi.binary_dilation(dark,iterations=1)
    cut=lines.copy(); cut[RIM-Yt-1:RIM-Yt+1,:]=True
    lab,n=ndi.label(~cut); idx=np.arange(1,n+1)
    sz=ndi.sum(np.ones_like(lum),lab,idx)
    border=np.zeros(n+1,bool)
    for e in [lab[0],lab[-1],lab[:,0],lab[:,-1]]: border[np.unique(e)]=True
    big=idx[np.argmax(sz*border[1:])]
    B=(lab==big).astype(float)
    num=np.stack([ndi.gaussian_filter(c[...,k]*B,30) for k in range(3)],2); den=ndi.gaussian_filter(B,30)[...,None]+1e-6
    D=np.abs(c-num/den).max(2)
    medD=ndi.median(D,lab,idx)
    sl=ndi.find_objects(lab)
    isbg=np.zeros(n+1,bool)
    for i in idx:
        s=sl[i-1]; y0=s[0].start+Yt; w=s[1].stop-s[1].start
        if border[i] or (medD[i-1]<T and sz[i-1]>170) or (y0>=RIM-1 and w>85) or sz[i-1]<40: isbg[i]=True
    m=~isbg[lab]&~lines
    m=ndi.binary_opening(m,iterations=1)
    lab2,n2=ndi.label(ndi.binary_dilation(m,iterations=3)); s2=ndi.sum(m,lab2,range(1,n2+1))
    m&=np.isin(lab2,[i+1 for i,s in enumerate(s2) if s>2200])
    near=ndi.binary_dilation(m,iterations=55)&(yy<RIM-4)
    m=m|(dark&near)|(lines&ndi.binary_dilation(m,iterations=5)&(yy<RIM-3))
    m=ndi.binary_closing(m,iterations=2)
    def fillholes(m):
        holes=ndi.binary_fill_holes(m)&~m
        hl,hn=ndi.label(holes)
        for h in range(1,hn+1):
            r=hl==h
            if r.sum()<170 or np.median(D[r])>=T: m|=r
        return m
    m=fillholes(m)
    hz=ndi.binary_dilation(m,iterations=110)&(yy<HAIRY)
    m=m|ndi.binary_opening((D>16)&hz,iterations=1)
    m=ndi.binary_closing(m,iterations=2); m=fillholes(m)
    lab3,n3=ndi.label(m); s3=ndi.sum(m,lab3,range(1,n3+1)); m=lab3==(np.argmax(s3)+1)
    full=np.zeros(c0.shape[:2],bool); full[Yt:Yb,Xl:Xr]=m
    return full
