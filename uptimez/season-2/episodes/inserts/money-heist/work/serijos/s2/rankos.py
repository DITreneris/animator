"""Tomo klipas UptimeZ_Handshake.mp4 (balta) -> rankos/k_001..096.png su permatomu fonu"""
import cv2,numpy as np
def key(i):
    a=cv2.imread("rankos/%03d.png"%i).astype(np.float32); mn,mx=a.min(2),a.max(2); Y=np.mgrid[0:a.shape[0],0:a.shape[1]][0]
    w=((mn>236)&(mx-mn<9))|((Y>488)&(mn>150)&(mx-mn<13))|((Y>524)&(mn>105)&(mx-mn<24)); n,l,s,c=cv2.connectedComponentsWithStats(w.astype(np.uint8),connectivity=4); e=set(np.unique(np.r_[l[0],l[:,0],l[:,-1],l[-1]]))-{0}
    bg=np.isin(l,[k for k in range(1,n) if k in e or (s[k,4]>60 and c[k][1]>330)]); al=1-bg.astype(np.float32); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3),np.uint8)),(0,0),.7)
    n,l,s,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8)); al*=cv2.dilate(np.isin(l,[k for k in range(1,n) if s[k,4]>1500]).astype(np.uint8),np.ones((3,3),np.uint8)); return np.dstack([a,al*255]).astype(np.uint8)
if __name__=="__main__":
    L=[]
    for i in range(1,97):
        q=key(i); cv2.imwrite("rankos/k_%03d.png"%i,q)
        if i in (18,27,30,36,42,51,54,60): A=q[...,3:]/255.; L.append((q[...,:3]*A+np.array([110,60,90])*(1-A)).astype(np.uint8))
    cv2.imwrite("/tmp/k.png",np.vstack([np.hstack(L[:4]),np.hstack(L[4:])])[:, :, :])
