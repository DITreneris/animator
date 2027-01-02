"""Our bag (bendri/v2) in his raised hands: his own fingers stay, only the painted bag is taken out."""
import cv2,numpy as np
o=cv2.imread("filipe_kelia_krepsi.png",-1).astype(np.float32); H,W=o.shape[:2]
a=o[...,3]/255; b,g,r=[o[...,k] for k in range(3)]
top=470   # bag ends above the cuffs / hair
hsv=cv2.cvtColor(o[...,:3].astype(np.uint8),cv2.COLOR_BGR2HSV)
skin=((hsv[...,0]<20)&(hsv[...,1]>70)&(r>150)).astype(np.uint8); skin[top:]=0
skin=cv2.morphologyEx(skin,cv2.MORPH_CLOSE,np.ones((15,15)))
n,l,s,_=cv2.connectedComponentsWithStats(skin)
big=[k for k in range(1,n) if s[k,4]>3000]; print([tuple(s[k]) for k in big])
hands=np.isin(l,big).astype(np.uint8)
line=cv2.dilate(hands,np.ones((3,3)),iterations=4)
dark=(o[...,:3].max(2)<95)
green=(g>r+12)&(g>60)
keep=hands.astype(bool)|(line.astype(bool)&dark&~green)
keep[:225]=False
ysplit=np.zeros((H,W),bool)
rows=np.arange(H)[:,None]
body=np.ones((H,W),bool); body[:top]=False
# cuffs and hair above the line stay: anything not connected to the green bag
m=(a>.5)&~keep; bag=(green|dark|((hsv[...,1]<40)&(hsv[...,2]>200)))&m; bag[430:]=False
body[:top]=(a[:top]>.02)&~keep[:top]&~cv2.dilate(bag.astype(np.uint8),np.ones((5,5)))[:top].astype(bool)
cv2.imwrite("/tmp/keep.png",np.dstack([keep*255,body*255,bag*255]).astype(np.uint8))
yy,xx=np.mgrid[:H,:W]
body&=~((yy<452)&(xx>215)&(xx<585))            # the old bag's bottom line
fig=o.copy(); fig[...,3]*=(keep|body)
left=o.copy(); lm=cv2.GaussianBlur((keep&(xx<300)).astype(np.float32),(0,0),.8); left[...,3]*=lm
def over(A,B):
    a=B[...,3:]/255; c=A[...,3:]/255; oa=a+c*(1-a); rgb=(B[...,:3]*a+A[...,:3]*c*(1-a))/np.maximum(oa,1e-6); return np.dstack([rgb,oa*255])
def make(state,width=680,cx=415,bottom=444,tilt=2.0):
    k=cv2.imread(f"../bendri/v2/krepsys_{state}_didelis.png",-1).astype(np.float32)
    ys,xs=np.where(k[...,3]>20); k=k[ys.min():ys.max()+1,xs.min():xs.max()+1]
    k[...,:3]*=k[...,3:]/255; s=width/k.shape[1]; k=cv2.resize(k,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    h,w=k.shape[:2]; P=60; L=np.zeros((H+P,W,4),np.float32)     # room above for the handles
    M=cv2.getRotationMatrix2D((w/2,h),-tilt,1); M[:,2]+=(cx-w/2,bottom+P-h)
    L=cv2.warpAffine(k,M,(W,H+P),flags=cv2.INTER_CUBIC); L=np.clip(L,0,255)
    L[...,:3]=np.clip(L[...,:3]/np.maximum(L[...,3:]/255,1e-3),0,255)
    pad=lambda q:np.vstack([np.zeros((P,W,4),np.float32),q])
    R=over(over(pad(fig),L),pad(left)).astype(np.uint8)
    n,l,t,_=cv2.connectedComponentsWithStats((R[...,3]>8).astype(np.uint8)); R[l!=1+t[1:,4].argmax()]=0
    return R
if __name__=="__main__":
    for st in ("1_sausas","2_slapias"): cv2.imwrite(f"filipe_kelia_{st}.png",make(st))
    T=[]
    for p in ("filipe_kelia_krepsi.png","filipe_kelia_1_sausas.png","filipe_kelia_2_slapias.png"):
        q=cv2.imread(p,-1)[:1150]; q=cv2.copyMakeBorder(q,1150-q.shape[0]+(0 if "krepsi" not in p else 0),0,20,20,0); al=q[...,3:]/255.
        T.append((q[...,:3]*al+np.array((90,50,40))*(1-al)).astype(np.uint8))
    s=cv2.resize(np.hstack(T),None,fx=.25,fy=.25,interpolation=3); big=np.hstack(T)
    cv2.imwrite("/tmp/k3.png",big)
