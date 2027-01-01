"""Tomas's 64 escape poses (31 Dec 16:54): run(n) = pose n cut out, BGRA, without bullets, sparks, shadow and number"""
import cv2,numpy as np,os
D=os.path.dirname(os.path.abspath(__file__))+"/begimas/"; _={}
def _sheet(k):
    if k not in _: _[k]=cv2.imread(D+("lapas_01_32.jpg","lapas_33_64.jpg")[k])
    return _[k]
def run(n):
    im=_sheet((n-1)//32); h,w=im.shape[:2]; j=(n-1)%32; r,c=divmod(j,4); cw,ch=w/4,h/8
    # the drawings lean over the cell's edge: a wider window, then the largest figure whose middle is in the cell
    x0,x1=int(max(0,c*cw-.08*cw)),int(min(w,(c+1)*cw+.08*cw)); y0,y1=int(max(0,r*ch-.03*ch)),int(min(h,(r+1)*ch+.03*ch)); a=im[y0:y1,x0:x1].astype(np.float32)
    bg=np.median(im[::7,::7].reshape(-1,3),0).astype(np.float32); hsv=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2HSV)
    dark=(a.max(2)<110).astype(np.uint8)                      # ink, hair, shoes, shirt
    sm=cv2.bilateralFilter(a,7,18,3); br=sm[...,0]-sm[...,2]; free=((br>1.5)&(sm.max(2)>150)).astype(np.uint8); free=cv2.medianBlur(free,3)   # the ground is violet (blue over red), the suit is cream (red over blue)
    nn,l,st,_c=cv2.connectedComponentsWithStats(free,connectivity=4); e=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0}
    out=np.isin(l,[q for q in range(1,nn) if (q in e and st[q,4]>60) or st[q,4]>110*(w/1659)**2]).astype(np.uint8)
    m=1-out; k=max(3,int(round(w/1659*4))|1); o=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((k,k),np.uint8))
    nn,l,st,ce=cv2.connectedComponentsWithStats(o); b=1+int(np.argmax(st[1:,4])); m=m&cv2.dilate((l==b).astype(np.uint8),np.ones((k+2,k+2),np.uint8))
    m=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); al=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)
    ys,xs=np.where(m); y,Y,x,X=max(0,ys.min()-4),ys.max()+5,max(0,xs.min()-4),xs.max()+5
    return np.dstack([a,al*255])[y:Y,x:X]
if __name__=="__main__":
    print(_sheet(0).shape,_sheet(1).shape); T=[]
    for n in range(1,65):
        p=run(n); g=np.full((300,300,3),(60,120,60),np.float32); s=min(280/p.shape[0],290/p.shape[1]); q=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); A=q[...,3:]/255; y,x=295-q.shape[0],(300-q.shape[1])//2; g[y:y+q.shape[0],x:x+q.shape[1]]=g[y:y+q.shape[0],x:x+q.shape[1]]*(1-A)+q[...,:3]*A; g=g.astype(np.uint8).copy(); cv2.putText(g,str(n),(4,24),0,.8,(255,255,255),2); T.append(g)
    cv2.imwrite("/dev/shm/run.png",np.vstack([np.hstack(T[i:i+8]) for i in range(0,64,8)]))
