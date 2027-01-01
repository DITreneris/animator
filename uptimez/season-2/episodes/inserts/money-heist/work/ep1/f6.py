"""Filipe at the door: Tomas's 16 Gemini poses of 1 Jan (lapai/f6/sheet.jpg, 4 x 4), one size, premultiplied BGRA 0..255, alpha 0..1.
get(n) -> picture, contact x (the flat of the palm), foot y, middle x of the hips. Unit: a standing man is 1000 high. "squash": the one pressed flat, from its own picture."""
import os,cv2,numpy as np
D=os.path.dirname(os.path.abspath(__file__))+"/lapai/f6/"; _c={}; _s=[]
FIX={5:.86,6:.97,7:.93,8:.93,3:1.,4:1.}                                            # drawn a little bigger on the sheet: same head as the others
def key(a):
    bg=np.median(a[:12].reshape(-1,3),0); ex=a[...,1]-np.maximum(a[...,0],a[...,2]); al=np.clip((44-ex)/34,0,1); al[ex>40]=0; m=(al>.5).astype(np.uint8); k,l,st,ce=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((3,3),np.uint8)))
    c=a-(1-al[...,None])*bg; c[...,1]=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])+2); return np.dstack([np.clip(c,0,255)*(al[...,None]>0),al]),l,st,ce
def fin(q,s):
    q=cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); q[...,3]=np.clip(q[...,3],0,1); q[...,:3]=np.clip(q[...,:3],0,255); b=q[...,3]>.5; ys=np.where(b.any(1))[0]; xs=np.where(b.any(0))[0]; fy=int(ys[-1]); leg=np.where(b[int(fy*.48):int(fy*.58)].any(0))[0]; return q,int(xs[-1]),fy,(leg[0]+leg[-1])/2
def get(n):
    if n in _c: return _c[n]
    p=D+'cut_%s.npz'%n
    if os.path.exists(p): z=np.load(p); q=z['q'].astype(np.float32); q[...,3]/=255; _c[n]=(q,int(z['cx']),int(z['fy']),float(z['mx'])); return _c[n]
    if n=="squash":
        q,l,st,ce=key(cv2.imread(D+"squash.png").astype(np.float32)); j=1+int(np.argmax(st[1:,4])); x,y,w,h=st[j,:4]; q=(q*(l==j)[...,None])[max(0,y-4):y+h+4,x-4:x+w+4]; _c[n]=fin(q,.93*.745); return _c[n]
    if not _s: _s.append(key(cv2.imread(D+"sheet.jpg").astype(np.float32)))
    q,l,st,ce=_s[0]; H,W=q.shape[:2]; big=[j for j in range(1,len(st)) if st[j,4]>.15*np.sort(st[1:,4])[-8]]; r,c=(n-1)//4,(n-1)%4; big=[j for j in big if int(ce[j][1]/(H/4))==r]; big.sort(key=lambda j:st[j,0]+st[j,2]/2); j=big[c]; x,y,w,h=st[j,:4]; q=(q*(l==j)[...,None])[max(0,y-4):y+h+4,max(0,x-4):x+w+4]
    f=1000/(st[[i for i in big],3].max() if r in (0,2) else 347*H/1764)*FIX.get(n,1); _c[n]=fin(q.astype(np.float32),f); return _c[n]
if __name__=="__main__":
    for n in list(range(1,17))+["squash"]:
        q,cx,fy,mx=get(n); u=q.copy(); u[...,3]*=255; np.savez_compressed(D+"cut_%s.npz"%n,q=np.clip(u+.5,0,255).astype(np.uint8),cx=cx,fy=fy,mx=mx)
    o=[]
    for n in list(range(1,17))+["squash"]:
        q,cx,fy,mx=get(n); c=np.zeros((1120,1500,3),np.float32)+np.float32((60,30,150)); y=max(0,1080-fy); x=40; h=min(q.shape[0],1120-y); w=min(q.shape[1],1460); q=q[:h,:w]; c[y:y+h,x:x+w]=c[y:y+h,x:x+w]*(1-q[...,3:])+q[...,:3]; c=np.clip(c,0,255).astype(np.uint8).copy(); cv2.line(c,(x+cx,0),(x+cx,1120),(0,255,255),3); cv2.line(c,(0,80),(1500,80),(0,255,255),2); cv2.putText(c,str(n),(20,90),0,3,(255,255,255),6); o.append(cv2.resize(c,(375,280),interpolation=cv2.INTER_AREA))
    o.append(o[0]*0); cv2.imwrite("/dev/shm/a.png",np.vstack([np.hstack(o[i:i+6]) for i in (0,6,12)]))
