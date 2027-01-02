"""Clip pam_geria.mp4 (Gemini, 2 Jan 2027): frames 0-107 (0-4.5 s, 24 fps) out of green, all in one box. Later frames double her: never use."""
import cv2,numpy as np
c=cv2.VideoCapture("src/pam_geria.mp4"); F=[]
while len(F)<108:
    ok,i=c.read()
    if not ok: break
    i=cv2.resize(i,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC).astype(np.float32); bg=np.median(i[:60].reshape(-1,3),0)
    g=cv2.GaussianBlur(i,(0,0),1.6); d=np.linalg.norm(g-bg,axis=2); b=(d<62).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(b); k=s[:,4]>150; k[0]=False; f=(~k[l]).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(f); f=(l==1+s[1:,4].argmax()).astype(np.uint8); f=cv2.erode(f,np.ones((3,3)))
    a=cv2.GaussianBlur(f.astype(np.float32),(0,0),1); m=(i[...,1]>np.maximum(i[...,0],i[...,2])+8); i[...,1]=np.where(m,np.maximum(i[...,0],i[...,2]),i[...,1])
    F.append(np.dstack([i,a*255]).astype(np.uint8))
A=np.max([f[...,3] for f in F],0); ys,xs=np.where(A>5); x0,y0,x1,y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1; print(len(F),x0,y0,x1,y1)
for n,f in enumerate(F): cv2.imwrite(f"pam_geria_kadrai/{n:03d}.png",f[y0:y1,x0:x1])
def on(f,bg=(90,55,40)):
    o=f[y0:y1,x0:x1]; q=o[...,3:]/255.; return cv2.resize((o[...,:3]*q+np.array(bg)*(1-q)).astype(np.uint8),None,fx=.62,fy=.62)
P=[0,24,28,30,32,34,36,38,44,60,70,72,76,80,82,84,86,90]; L=[on(F[p]) for p in P]
cv2.imwrite("/tmp/p.png",np.vstack([np.hstack(L[:9]),np.hstack(L[9:])]))
