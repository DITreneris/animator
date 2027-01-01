import cv2,glob,numpy as np
for p in ("15b1","15b2"):
    w=[]
    for f in sorted(glob.glob('/tmp/b15/F_%s/*.png'%p)):
        a=cv2.imread(f.replace('/F_','/f_')); b=cv2.resize(cv2.imread(f),(540,960),interpolation=cv2.INTER_AREA)
        d=cv2.absdiff(cv2.GaussianBlur(a,(0,0),1.6),cv2.GaussianBlur(b,(0,0),1.6)).max(2); e=((a.astype(float)-b)**2).mean(); w.append((int((d>40).sum()),f[-9:-4],round(10*np.log10(65025/max(e,1e-9)),1)))
    w.sort(reverse=True); print(p,len(w),w[:12],'min psnr',min(x[2] for x in w))
