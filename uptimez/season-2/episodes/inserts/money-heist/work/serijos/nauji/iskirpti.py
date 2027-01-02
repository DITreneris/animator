"""Cuts the five Gemini pictures (2 Jan 2027) out of their flat background."""
import cv2,numpy as np
def key(name,thr,flood=False,hole=60):
    i=cv2.imread(f"src/{name}.jpg").astype(np.float32); h,w=i.shape[:2]
    bg=np.median(np.concatenate([i[:40].reshape(-1,3),i[:,:40].reshape(-1,3)]),0)
    d=np.linalg.norm(cv2.GaussianBlur(i,(0,0),1)-bg,axis=2)
    b=(d<thr).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(b)
    edge=set(np.unique(np.concatenate([l[0],l[:,0],l[:,-1],l[-1]])))-{0}
    keep=np.array([k in edge or (not flood and s[k,4]>hole) for k in range(n)]); keep[0]=False
    B=keep[l]; f=(~B).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(f); f=(l==1+s[1:,4].argmax()).astype(np.uint8)
    f=cv2.erode(f,np.ones((3,3)),iterations=1)
    a=cv2.GaussianBlur(f.astype(np.float32),(0,0),.9)
    # edge colour comes from the inside, so no background tint is left
    core=cv2.erode(f,np.ones((3,3)),iterations=1); dist,lab=cv2.distanceTransformWithLabels(1-core,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.where(core); m=np.zeros(lab.max()+1,int); m[lab[ys,xs]]=np.arange(len(ys))
    c=i.copy(); rim=(core==0); c[rim]=i[ys[m[lab[rim]]],xs[m[lab[rim]]]]
    o=np.dstack([c,a*255]).astype(np.uint8); ys,xs=np.where(a>.02)
    o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; cv2.imwrite(name+".png",o); print(name,i.shape,bg,o.shape); return o
if __name__=="__main__": R={n:key(n,t,fl) for n,t,fl in (("pam_traukia",110,False),("filipe_kelia_krepsi",90,False),("suzan_rodo",70,False),("vale_geria",26,True),("filipe_basta",60,False))}
def on(o,h,bg):
    a=o[...,3:]/255.; x=(o[...,:3]*a+np.array(bg)*(1-a)).astype(np.uint8); return cv2.resize(x,(int(x.shape[1]*h/x.shape[0]),h),interpolation=3)
if __name__=="__main__": cv2.imwrite("/tmp/k.png",np.vstack([np.hstack([on(o,950,bg) for o in R.values()]) for bg in ((60,40,30),(235,235,235))]))
