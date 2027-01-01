"""can code draw the frame between two of Tomas's poses? optical flow both ways, half and half. python3 tween_test.py"""
import cv2,numpy as np
from sheets import cell
def flow(a,b):
    g=lambda q:np.clip(cv2.cvtColor((q[...,:3]+90*(1-q[...,3:])).astype(np.uint8),6),0,255); d=cv2.DISOpticalFlow_create(2); d.setFinestScale(0); d.setPatchSize(12); d.setPatchStride(3); d.setVariationalRefinementIterations(8); return d.calc(g(a),g(b),None)
def mid(a,b,t=.5):
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32); f,r=flow(a,b),flow(b,a); w=lambda q,v,k:cv2.remap(q,xx-v[...,0]*k,yy-v[...,1]*k,cv2.INTER_LINEAR); return w(a,f,t)*(1-t)+w(b,r,1-t)*t
if __name__=="__main__":
    P=[("durys",1,2),("durys",5,6),("durys",6,7),("durys",11,12),("durys",13,14),("langas",2,3),("langas",10,11),("langas",14,15),("virve",2,3),("virve",6,7),("virve",9,10),("dad16",8,10)]; T=[]
    for s,i,j in P:
        a,b=cell(s,i),cell(s,j); m=mid(a,b); r=[]
        for q in (a,m,b): r.append(cv2.resize((q[...,:3]+np.float32((80,60,70))*(1-q[...,3:])).clip(0,255).astype(np.uint8),(230,192),interpolation=cv2.INTER_AREA))
        f=np.abs(a-b).max(2)[...]>40; u=((a[...,3]>.5)|(b[...,3]>.5)).sum(); t=np.hstack(r); cv2.putText(t,"%s %d-%d  skiriasi %d%%"%(s,i,j,100*f.sum()/u),(6,18),0,.5,(255,255,255),1,cv2.LINE_AA); T.append(t)
    cv2.imwrite("tween.png",np.vstack([np.hstack(T[k:k+3]) for k in range(0,12,3)]))
