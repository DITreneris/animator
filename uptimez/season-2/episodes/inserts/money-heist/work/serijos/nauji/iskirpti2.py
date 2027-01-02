"""Second Gemini order (2 Jan 2027): figures out of flat backgrounds, one file per pose, common scale kept per sheet."""
import cv2,numpy as np
def key(i,thr,hole=60):
    i=i.astype(np.float32); h,w=i.shape[:2]
    bg=np.median(np.concatenate([i[4:24].reshape(-1,3),i[:,4:24].reshape(-1,3)]),0)
    d=np.linalg.norm(cv2.GaussianBlur(i,(0,0),.8)-bg,axis=2); b=(d<thr).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(b); edge=set(np.unique(np.concatenate([l[0],l[:,0],l[:,-1],l[-1]])))-{0}
    k=np.array([j in edge or s[j,4]>hole for j in range(n)]); k[0]=False
    f=(~k[l]).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(f); f=(l==1+s[1:,4].argmax()).astype(np.uint8)
    f=cv2.erode(f,np.ones((3,3))); a=cv2.GaussianBlur(f.astype(np.float32),(0,0),.9)
    core=cv2.erode(f,np.ones((3,3))); _,lab=cv2.distanceTransformWithLabels(1-core,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.where(core); m=np.zeros(lab.max()+1,int); m[lab[ys,xs]]=np.arange(len(ys)); c=i.copy(); r=core==0
    c[r]=i[ys[m[lab[r]]],xs[m[lab[r]]]]; return np.dstack([c,a*255]).astype(np.uint8)
def save(o,n,log):
    ys,xs=np.where(o[...,3]>5); b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); cv2.imwrite(n+".png",o[b[1]:b[3],b[0]:b[2]]); log.append((n,)+tuple(map(int,b))); return o[b[1]:b[3],b[0]:b[2]]
log=[]; R=[]
def halves(f,names,thr):
    i=cv2.imread(f"src/{f}.jpg"); w=i.shape[1]//2
    for k,n in enumerate(names):
        if n: R.append(save(key(i[:,k*w:(k+1)*w],thr),n,log))
halves("pam_puodelis_2",("pam_prie_lupu","pam_tuscias"),75)
halves("filipe_gaudo_2",("filipe_prie_veido","filipe_prie_krutines"),90)
halves("cain_siekia_2",("cain_siekia_A",None),70)
i=cv2.imread("src/cain_siekia_16.jpg"); q=i.shape[0]//4
for k in (1,13,14,15,16):
    r,c=divmod(k-1,4); R.append(save(key(i[r*q:(r+1)*q,c*q:(c+1)*q],70,25),f"cain_s{k:02d}",log))
i=cv2.imread("src/filipe_krepsys_8.jpg"); s=i.shape[1]/2576
for k,(x,y) in enumerate([(4,16),(655,16),(1299,16),(1943,16),(4,735),(655,735),(1299,735),(1943,735)]):
    cell=i[int(y*s)+2:int((y+698)*s),int(x*s)+2:int((x+(626 if k%4<3 else 630))*s)].copy()
    bg=np.median(cell[-30:].reshape(-1,3),0); z=int(112*s); cell[:z,:z]=bg
    R.append(save(key(cell,90),f"filipe_k{k+1}",log))
open("iskirpti2_dezes.txt","w").write("\n".join(map(str,log))); print(*log,sep="\n")
def on(o,h=430,bg=(70,45,35)):
    a=o[...,3:]/255.; x=(o[...,:3]*a+np.array(bg)*(1-a)).astype(np.uint8); return cv2.resize(x,(int(x.shape[1]*h/x.shape[0]),h),interpolation=3)
rows=[np.hstack([on(o) for o in R[:5]]),np.hstack([on(o) for o in R[5:10]]),np.hstack([on(o) for o in R[10:]])]
W=max(r.shape[1] for r in rows); cv2.imwrite("/tmp/k.png",np.vstack([cv2.copyMakeBorder(r,0,0,0,W-r.shape[1],0) for r in rows]))
