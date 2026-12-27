"""Don's Gemini faces (uptimez library v2) on his own painted heads: his drawn features are taken off, a library face goes on, whatever stands in front of the head stays in front."""
import cv2,json,os,numpy as np
UZ=os.environ.get("UPTIMEZ_CANON","/home/claude/uptimez")
L=UZ+"/the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut/"; META=json.load(open(L+"faces.json")); _p={}
def prep(key,im,seed,box,ylim,blush=False,rects=()):
    if key in _p: return _p[key]
    x0,y0,x1,y1=box; c=im[y0:y1,x0:x1,:3].copy(); h,w=c.shape[:2]; ink=(c.max(2)<118).astype(np.uint8); n,l,_,_=cv2.connectedComponentsWithStats(1-ink,connectivity=4); S=(l==l[seed[1]-y0,seed[0]-x0]).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(1-S,connectivity=8); f=np.zeros_like(S)
    for i in range(1,n):
        x,y,a,b,ar=s[i]
        if x>1 and y>1 and x+a<w-1 and y+b<h-1 and y+y0>ylim and ar<.12*w*h: f[l==i]=1
    for r in rects: q=np.zeros_like(S); q[r[1]-y0:r[3]-y0,r[0]-x0:r[2]-x0]=1; f|=q&(1-S)
    k=max(3,int(w/110)|1); ok=S|f; near=cv2.dilate(f,cv2.getStructuringElement(2,(2*k+1,2*k+1)))&ok; clean=S&(1-cv2.dilate(1-S,np.ones((k+2,k+2),np.uint8)))
    sm=cv2.GaussianBlur(cv2.merge([c.astype(np.float32)*clean[...,None],]),(0,0),w/22.); wt=cv2.GaussianBlur(clean.astype(np.float32),(0,0),w/22.)[...,None]; fill=sm/np.maximum(wt,1e-3)
    if blush:
        md=np.median(c[clean>0],0); dv=((c.astype(np.float32)-md)[...,1]<-14).astype(np.uint8); dv[:ylim-y0]=0; dv=cv2.dilate(dv&S,np.ones((9,9),np.uint8))&ok; near|=dv; clean=clean&(1-dv); sm=cv2.GaussianBlur(c.astype(np.float32)*clean[...,None],(0,0),w/22.); wt=cv2.GaussianBlur(clean.astype(np.float32),(0,0),w/22.)[...,None]; fill=sm/np.maximum(wt,1e-3)
    m=cv2.GaussianBlur(near.astype(np.float32),(0,0),1.)[...,None]*ok[...,None]; c=(c*(1-m)+fill*m).astype(np.uint8); _p[key]=(c,ok,box); return _p[key]
def put(key,im,no,cx,cy,hw,sx=1.,sy=1.,**kw):
    """im with face no; (cx,cy) the head's middle, hw its skin's width"""
    c,ok,(x0,y0,x1,y1)=prep(key,im,**kw); g=cv2.imread(L+"%d.png"%no,-1); b=META[str(no)]["box"]; s=hw/b["w"]
    a=g[...,3:].astype(np.uint16); p=np.dstack([(g[...,:3]*a//255).astype(np.uint8),g[...,3]]); k=1
    if s<.7: p=cv2.GaussianBlur(p,(0,0),.35/s)
    q=cv2.warpAffine(p,np.float32([[s*sx,0,cx-x0-b["cx"]*s*sx],[0,s*sy,cy-y0-b["cy"]*s*sy]]),(x1-x0,y1-y0),flags=cv2.INTER_CUBIC); q=q*ok[...,None]
    o=im.copy(); al=q[...,3:]/255.; o[y0:y1,x0:x1,:3]=(c*(1-al)+q[...,:3]).clip(0,255).astype(np.uint8); return o
