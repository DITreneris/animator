from bib import I
from gscene import *
r=I['r1']; k=r.shape[1]/2576; c=r[int(905*k):int(1252*k),int(520*k):int(850*k)].copy()
lab=cv2.cvtColor(c,cv2.COLOR_BGR2LAB).astype(int); b=np.median(lab[:12].reshape(-1,3),axis=0); bg=(np.abs(lab-b).max(2)<9).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(bg,connectivity=4); keep=np.zeros_like(bg)
for i in range(1,n):
    if st[i,4]>400 and (st[i,0]==0 or st[i,1]==0 or st[i,0]+st[i,2]==c.shape[1] or st[i,1]+st[i,3]==c.shape[0]): keep[l==i]=1
a=np.clip((cv2.GaussianBlur((1-keep).astype(np.float32),(0,0),1.6)-.55)/.35,0,1)
hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); g=((hsv[...,0]>58)&(hsv[...,0]<95)&(hsv[...,1]>70)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),1)[...,None]
c=c*(1-g)+c*np.float32([.80,.81,.66])*g
H=np.dstack([c,a*255]).clip(0,255).astype(np.uint8); cv2.imwrite('g/ranka_laiko.png',H)
h_=warp(H,.88/k,968,618,ax=.30,ay=.40,rot=-50)[0]; im=macro(hand=h_); cv2.imwrite('g0_ranka_0.png',macro(hand=h_,on=True,start=True)); cv2.imwrite('g0_ranka.png',im)
