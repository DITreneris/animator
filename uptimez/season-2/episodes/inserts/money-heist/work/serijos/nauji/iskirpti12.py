"""Pam prie stalo: 8 pozos iš nauji/src/pam_stalas_8.jpg -> nauji/ps_1..8.png (be stalo; rankos ant priekinio krašto lieka)"""
import cv2,numpy as np
H="/home/claude/ag/heist/serijos/nauji/"; I=cv2.imread(H+"src/pam_stalas_8.jpg")
EIL=((20,472,548,586),(770,1197,1272,1310))        # viršus, stalo galinis, priekinis kraštas, lentos apačia
def poza(n):
    r,c=divmod(n-1,4); t,g,p,a=EIL[r]; x=c*644+12; w=620; im=I[t:a+4,x:x+w]; B,G,R=[im[...,i].astype(int) for i in range(3)]
    mag=cv2.GaussianBlur(np.minimum(R,B).astype(np.float32)-G,(0,0),.7); al=1-np.clip((mag-95)/110,0,1)
    oda=(R>215)&(G>165)&(B>110)&(mag<80); vio=(B>R+15)&(B>110)&(mag<115); y0=g-t-5
    tam=(R<95)&(G<60)&(B<75)
    z=((oda|vio).astype(np.uint8)); z=cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); arti=cv2.dilate(z,cv2.getStructuringElement(2,(13,13)))>0
    k=z>0; uz=cv2.morphologyEx((k|(tam&arti)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    uz[y0:g-t+3]=cv2.morphologyEx(np.pad(uz[y0:g-t+3],((0,0),(30,30))),cv2.MORPH_CLOSE,np.ones((1,21),np.uint8))[:,30:-30]
    m,l,s,_=cv2.connectedComponentsWithStats(uz[y0:]); 
    keep=np.isin(l,[i for i in range(1,m) if s[i,4]>600]); kt,hi=cv2.findContours(keep.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); q=keep.astype(np.uint8).copy(); [cv2.drawContours(q,kt,i,1,-1) for i in range(len(kt)) if hi[0][i][3]>=0 and cv2.contourArea(kt[i])<160]; keep=q>0; f=cv2.GaussianBlur(keep.astype(np.float32),(0,0),.8)
    al[y0:]=np.minimum(al[y0:],np.clip((f-.25)/.5,0,1))
    im=im.astype(np.float32); d=np.clip(np.minimum(im[...,0],im[...,2])-im[...,1]-85,0,255)*(al<.98); im[...,0]-=d; im[...,2]-=d
    kr=cv2.erode((al>.97).astype(np.uint8),np.ones((5,5),np.uint8))==0; sp=kr&(np.minimum(im[...,0],im[...,2])-im[...,1]>18)&(im[...,1]<95); im[sp]=(28,16,42)
    return np.dstack([im.clip(0,255),al*255]).astype(np.uint8),p-t
if __name__=="__main__":
    for n in range(1,9): cv2.imwrite(H+f"ps_{n}.png",poza(n)[0])
    L=[cv2.imread(H+f"ps_{n}.png",-1) for n in range(1,9)]; h=max(q.shape[0] for q in L); o=[]
    for q in L: b=np.full((h,620,3),(150,200,150),np.float32); a=q[...,3:]/255.; b[:q.shape[0]]=b[:q.shape[0]]*(1-a)+q[...,:3]*a; o.append(b)
    cv2.imwrite("/tmp/ps.png",np.vstack([np.hstack(o[:4]),np.hstack(o[4:])]))
