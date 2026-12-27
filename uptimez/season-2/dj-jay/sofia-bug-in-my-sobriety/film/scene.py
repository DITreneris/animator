"""Tomas's Gemini set (SC1, variant 1): 9:16 cuts, lamps on or off, graded for each shot"""
import paths as PT
import cv2,numpy as np
from costume import H
S0=cv2.imread(PT.GEM+'04d4e13a-image.jpg')[...,::-1].astype(np.float32)/255
K=S0.shape[1]/2576.
def off(im):                                           # both studio lamps switched off
    o=im.copy();m=(im.min(2)>.62)&(im[...,0]>.9);k=np.zeros(m.shape,np.uint8)
    for x0,y0,x1,y1 in((620,390,710,535),(1185,390,1275,535)):x0,y0,x1,y1=[int(v*K) for v in(x0,y0,x1,y1)];k[y0:y1,x0:x1]=m[y0:y1,x0:x1]
    k=cv2.GaussianBlur(cv2.dilate(k,np.ones((3,3),np.uint8))*255,(0,0),1).astype(np.float32)[...,None]/255;return o*(1-k)+np.array(H('#4A4456'),np.float32)*k
OFF=off(S0)
def cut(x0,y0=0,h=1449,lamps=True,w=540,hh=960):       # x0,y0,h in the 2576x1449 picture
    s=hh/(h*K);M=np.float32([[s,0,-x0*K*s],[0,s,-y0*K*s]]);src=CLEAN if lamps=='clean' else S0 if lamps else OFF
    if s<1:src=cv2.GaussianBlur(src,(0,0),.35/s)
    return np.clip(cv2.warpAffine(src,M,(w,hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,1)
def grade(im,mul=(1,1,1),sat=1.,add=(0,0,0)):g=im.mean(2,keepdims=True);return np.clip((g+(im-g)*sat)*np.array(mul,np.float32)+np.array(add,np.float32),0,1)
def clean():                                           # the paper alone: the lamps painted out with the ring's own colour
    o=S0.copy();cx,cy=937*K,530*K;yy,xx=np.mgrid[0:o.shape[0],0:o.shape[1]].astype(np.float32);r=np.hypot(xx-cx,yy-cy);col=cv2.GaussianBlur(S0,(0,0),1.2)
    prof=np.array([col[min(o.shape[0]-1,int(cy+q)),int(cx)-6:int(cx)+6].mean(0) for q in range(int(330*K))],np.float32);m=np.zeros(r.shape,np.uint8)
    for x0,x1 in((640,775),(1118,1240)):m[int(365*K):int(600*K),int(x0*K):int(x1*K)]=1
    m[:int(130*K),int(640*K):int(1240*K)]=0;f=prof[np.clip(r,0,len(prof)-1).astype(int)];a=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None];return o*(1-a)+f*a
CLEAN=clean()
