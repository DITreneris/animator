"""Pam traukia stalą: lapai pam_stalas_b8.jpg (B) ir pam_stalas_c8.jpg (C) -> nauji/pB_n.png, pC_n.png; kairė plaštaka visur tame pačiame taške, 0 eilutė = lapo eilutė"""
import cv2,numpy as np,json
H="/home/claude/ag/heist/serijos/nauji/"
L={"B":("pam_stalas_b8.jpg",50,630,((100,513,586,622),(790,1202,1275,1311))),"C":("pam_stalas_c8.jpg",22,642,((50,476,550,587),(810,1208,1282,1320)))}
def poza(k,n):
    f,x0,st,E=L[k]; r,c=divmod(n-1,4); t,g,p,a=E[r]
    if k=="C" and n==1: g,p,a=488,560,600
    x=x0+c*st-12; im=cv2.imread(H+"src/"+f)[t:a+4,x:x+st-4]; B,G,R=[im[...,i].astype(int) for i in range(3)]
    mag=cv2.GaussianBlur(np.minimum(R,B).astype(np.float32)-G,(0,0),.7); al=1-np.clip((mag-95)/110,0,1); al[:,:3]=0; al[:,-3:]=0
    oda=(R>215)&(G>165)&(B>110)&(mag<80); vio=(B>R+15)&(B>110)&(mag<115); y0=g-t-5; tam=(R<95)&(G<60)&(B<75)
    z=cv2.morphologyEx((oda|vio).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); arti=cv2.dilate(z,cv2.getStructuringElement(2,(11,11)))>0
    uz=cv2.morphologyEx(((z>0)|(tam&arti)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    uz[y0:g-t+3]=cv2.morphologyEx(np.pad(uz[y0:g-t+3],((0,0),(30,30))),cv2.MORPH_CLOSE,np.ones((1,21),np.uint8))[:,30:-30]
    m,l,s,_=cv2.connectedComponentsWithStats(uz[y0:]); q=np.isin(l,[i for i in range(1,m) if s[i,4]>600]).astype(np.uint8)
    kt,hi=cv2.findContours(q.copy(),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    for i in range(len(kt)):
        if hi[0][i][3]>=0 and cv2.contourArea(kt[i])<160: cv2.drawContours(q,kt,i,1,-1)
    al[y0:]=np.minimum(al[y0:],np.clip((cv2.GaussianBlur(q.astype(np.float32),(0,0),.8)-.25)/.5,0,1))
    m,l,st_,_=cv2.connectedComponentsWithStats((cv2.morphologyEx((al>.5).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)))); al*=cv2.dilate((l==1+st_[1:,4].argmax()).astype(np.uint8),np.ones((7,7),np.uint8))
    im=im.astype(np.float32); d=np.clip(np.minimum(im[...,0],im[...,2])-im[...,1]-85,0,255)*(al<.98); im[...,0]-=d; im[...,2]-=d
    kr=cv2.erode((al>.97).astype(np.uint8),np.ones((5,5),np.uint8))==0; sp=kr&(np.minimum(im[...,0],im[...,2])-im[...,1]>18)&(im[...,1]<95); im[sp]=(28,16,42)
    od=oda[y0+20:]; X=np.where(od.sum(0)>3)[0]                                  # kairės plaštakos kairys kraštas
    return np.dstack([im.clip(0,255),al*255]).astype(np.uint8),dict(g=g-t,p=p-t,r=int(X[0]) if len(X) else 150)
if __name__=="__main__":
    J={}; o=[]
    for k in "BC":
        for n in range(1,9):
            q,j=poza(k,n); cv2.imwrite(H+f"p{k}_{n}.png",q); J[f"{k}{n}"]=j; b=np.full((560,640,3),(150,200,150),np.float32); a=q[...,3:]/255.; h,w=q.shape[:2]; h=min(h,560); b[:h,:w]=b[:h,:w]*(1-a[:h])+q[:h,:,:3]*a[:h]; b=b.astype(np.uint8); cv2.putText(b,f"{k}{n}",(10,40),0,1.2,(0,0,0),3); o.append(b)
    json.dump(J,open(H+"pam_stalas.json","w")); print(J); cv2.imwrite("/tmp/bc.jpg",cv2.resize(np.vstack([np.hstack(o[i:i+4]) for i in (0,4,8,12)]),None,fx=.6,fy=.6))
