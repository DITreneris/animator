import sys,glob,cv2,numpy as np
for nm in sys.argv[1:]:
    w=[]
    for p in sorted(glob.glob('/tmp/b15/n_%s/*.png'%nm))[::2]:
        a=cv2.imread(p); b=cv2.imread(p.replace('/n_','/h_'))
        if b is None: w.append((999,p[-8:],'missing')); continue
        assert b.shape[0]==1920,b.shape
        d=cv2.absdiff(cv2.GaussianBlur(a,(0,0),1.6),cv2.GaussianBlur(cv2.resize(b,(540,960),interpolation=cv2.INTER_AREA),(0,0),1.6)).max(2)
        w.append((int((d>40).sum()),p[-8:-4],round(float(d.mean()),2)))
    w.sort(reverse=True); print(nm,len(w),w[:4])
