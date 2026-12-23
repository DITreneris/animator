# v7 his pencil tug (outside audit): Gemini frames registered to the film's final desk shot (reg.py on frame 500).
# 0 = H2 (robot holds the pencil up, his fingers still pinched), 1 = H1, 3..18 = his 16-frame tug sequence.
# Gemini put the pigeon on the sill; in the film it is not back yet, so the film's window replaces it.
import numpy as np, cv2
from PIL import Image
ref=np.array(Image.open('src_tug_ref500.png').convert('RGB'))
m=np.zeros((1080,1080),np.float32); m[390:720,790:1080]=1; m=cv2.GaussianBlur(m,(0,0),9)[...,None]
r=np.clip(np.arange(1080)/30.,0,1); r=np.minimum(r,r[::-1])
for i in [0,1]+list(range(3,19)):
    a=np.array(Image.open(f'src_tug_reg_{i}.png').convert('RGB')).astype(np.float32)
    A=a.astype(int); box=np.zeros((1080,1080),bool); box[380:740,780:1080]=True
    pig=((A[...,2]>150)&(A[...,2]>A[...,0]+5)&(A.sum(2)>360))|((A[...,0]>200)&(A[...,1]>120)&(A[...,1]<190)&(A[...,2]<90))
    pig&=box; pig=cv2.morphologyEx(pig.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(pig); keep=np.zeros_like(pig)
    for j in range(1,n):
        if st[j,4]>3000: keep[l==j]=1
    mm=cv2.GaussianBlur(cv2.dilate(keep,np.ones((15,15),np.uint8)).astype(np.float32),(0,0),3)[...,None]
    a=a*(1-mm)+ref*mm
    # his safe: the film's yellow padlock over Gemini's keyhole plate (found in each frame, the box moves in the tug)
    A=a.astype(int); kz=np.zeros((1080,1080),bool); kz[820:1010,40:360]=True
    kp=kz&(A[...,0]>185)&(A[...,1]>195)&(A[...,2]>225)
    ys,xs=np.where(kp)
    if len(xs)>200:
        cx,cy=int(np.median(xs)),int(np.median(ys))
        P=ref[860:958,112:218].astype(np.float32); h,w=P.shape[:2]
        pm=np.zeros((h,w),np.uint8); cv2.rectangle(pm,(6,6),(w-7,h-7),1,-1); pm=cv2.GaussianBlur(pm.astype(np.float32),(0,0),2)[...,None]
        y0,x0=cy-h//2-4,cx-w//2
        a[y0:y0+h,x0:x0+w]=a[y0:y0+h,x0:x0+w]*(1-pm)+P*pm
    Image.fromarray(np.dstack([a.astype(np.uint8),(255*r[:,None]*np.ones((1,1080))).astype(np.uint8)])).save(f'tugplate_{i:02d}.png')
