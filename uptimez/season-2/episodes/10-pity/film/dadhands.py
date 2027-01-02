"""E10: every hand of Dad by the canon (uptimez docs/rules-hands-and-phones.md, 29 Dec): his arms at rest are canon_arms_v1 father_hangL / hangR, laid whole;
one ring, always the ring finger of his LEFT hand (the right side of the picture), none on the hand with the cup, the keys, over the page"""
import cv2,numpy as np
SKIN_=(.933,.769,.667); INK_=(.16,.11,.09)
def pic(name,sleeve):
    m=cv2.imread('dh/father_%s.png'%name,-1).astype(np.float32)/255; g=cv2.imread('dh/father_%s_red.png'%name,0).astype(np.float32)[...,None]/255; w=[m[...,:1],m[...,1:2],m[...,2:3],g]
    rgb=np.array(INK_)*(1-np.clip(sum(w),0,1))+sum(q*np.array(c) for q,c in zip(w,(sleeve,SKIN_,(.93,.72,.20),(.74,.10,.10)))); return np.dstack([rgb[...,::-1]*255,m[...,3]*255]).astype(np.float32)
S_=4.48; OX,OY=-352,53; PAD=80
def arms(d):
    """d: the front Dad without his own arms' ends; the two canon arms laid over, in the very place they have on sheet D, cell 1"""
    h,w=d.shape[:2]; o=np.zeros((h,w+2*PAD,4),np.float32); o[:,PAD:-PAD]=d; yy,xx=np.mgrid[:h,:w+2*PAD]; c=(w+2*PAD)/2
    sl=np.median(d[700:900,105:130,:3].reshape(-1,3),0)[::-1]/255
    hem=(yy>1000)&(np.abs(xx-c)>272); o[hem&(yy<1330)]=0
    for n,x in (('hangL',67),('hangR',187)):
        p=pic(n,sl); k=S_/8; q=p.copy(); q[...,:3]*=q[...,3:]/255; f=cv2.warpAffine(q,np.float32([[k,0,x*S_+OX+PAD],[0,k,112*S_+OY]]),(w+2*PAD,h),flags=cv2.INTER_AREA); a=f[...,3:]/255
        o[...,:3]=o[...,:3]*(1-a)+f[...,:3]; o[...,3:]=np.maximum(o[...,3:],a*255)
    return o
def crisp(q,z=2,n=14):
    """a soft painted cell made sharp: shock filter, edges stay where they are"""
    p=q.copy(); al=p[...,3:]/255; p[...,:3]*=al; p=cv2.resize(p,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); p=cv2.GaussianBlur(p,(0,0),1.6); K=np.ones((3,3),np.uint8)
    for _ in range(n):
        g=cv2.GaussianBlur(p,(0,0),2.0); lum=g[...,:3].mean(2); L=cv2.Laplacian(lum,cv2.CV_32F,ksize=3); s=np.clip(-L/1.2,-1,1)[...,None]; d=cv2.dilate(p,K); e=cv2.erode(p,K); p=p+.45*(np.maximum(s,0)*(d-p)+np.minimum(s,0)*(p-e))
    a=np.clip(p[...,3:],0,255); p[...,:3]=np.where(a>1,p[...,:3]*255/np.maximum(a,1),0).clip(0,255); p[...,3:]=a; return p
def flat(q,y0,y1):
    """the canon's skin is one flat colour: no rims of light, no blotches"""
    o=q.copy(); s=o[y0:y1]; B,G,R=s[...,0],s[...,1],s[...,2]; m=((R>205)&(G>150)&(R-B>22)&(R-B<112)&(G-B<58)&(B<200)&(s[...,3]>200)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))); n,l,st,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[i for i in range(1,n) if st[i,4]>900]).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1)[...,None]; s[...,:3]=s[...,:3]*(1-m)+np.float32((170,196,238))*m; return o
def noring(q,box,lines,th,skin_at):
    o=q.copy(); x0,y0,x1,y1=box; x,y=skin_at; sk=np.median(o[y-6:y+6,x-10:x+10,:3].reshape(-1,3),0); m=np.zeros(o.shape[:2],np.float32); cv2.rectangle(m,(x0,y0),(x1,y1),1,-1); m=cv2.GaussianBlur(m,(0,0),2)[...,None]; o[...,:3]=o[...,:3]*(1-m)+sk*m
    for l in lines: cv2.polylines(o,[np.int32(l)],False,(10,6,16,255),th,cv2.LINE_AA)
    return o
