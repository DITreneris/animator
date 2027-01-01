"""gives Cain his purple tie back: the magenta key had eaten it. Run once after iskirpk.py on Cain_gaudo_6"""
import sys,cv2,numpy as np; NAME,KS=sys.argv[1],[int(v) for v in sys.argv[2].split(",")]
S=cv2.imread("lapas/%s.png"%NAME); f=S.astype(int); B,G,R=f[...,0],f[...,1],f[...,2]
c=((G>28)&(G<110)&(B<200)&(np.minimum(B,R)-G>26)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(c)
K=[i for i in range(1,n) if s[i,4]>60]; print([tuple(s[i]) for i in K]); m=cv2.dilate(np.isin(l,K).astype(np.uint8),np.ones((3,3),np.uint8))
for k in KS:
    p=cv2.imread("lapas/fk_%d.png"%k,-1); r=cv2.matchTemplate(S,p[...,:3],cv2.TM_SQDIFF,mask=(p[...,3]>250).astype(np.uint8)); _,_,(x,y),_=cv2.minMaxLoc(r); h,w=p.shape[:2]; q=m[y:y+h,x:x+w]>0; p[q]=np.dstack([S[y:y+h,x:x+w],np.full((h,w),255,np.uint8)])[q]; cv2.imwrite("lapas/fk_%d.png"%k,p); print(k,x,y,q.sum())
