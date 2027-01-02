"""a magenta Gemini sheet (two browser captures) -> cut-outs fk_<first>.. .   python3 iskirpk.py A B NAME FIRST"""
import cv2,glob,sys,numpy as np
g=lambda b:cv2.imread(glob.glob('/tmp/claude-tool-results/*/*%s*.jpg'%b)[0]); a,b,name,F=sys.argv[1:5]; F=int(F)
S=np.zeros((860,1528,3),np.uint8); S[:732]=g(a); S[400:860]=g(b)[:460]; cv2.imwrite("lapas/%s.png"%name,S); f=S.astype(np.float32); B,G,R=f[...,0],f[...,1],f[...,2]
al=1-np.clip((np.minimum(B,R)-G-28)/110,0,1); A=al[...,None]; bg=np.median(f[:20].reshape(-1,3),0); c=np.clip((f-bg*(1-A))/np.maximum(A,.12),0,255); m=np.minimum(c[...,0],c[...,2])>c[...,1]+10; e=cv2.erode((al>.99).astype(np.uint8),np.ones((7,7),np.uint8))==0
for k in (0,2): c[...,k]=np.where(e&m&((k==0)|(c[...,2]-c[...,0]<60)),np.minimum(c[...,k],c[...,1]+(4 if k==0 else 30)),c[...,k])
n,l,s,ce=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8)); i_=sorted([i for i in range(1,n) if s[i,4]>6000],key=lambda i:(ce[i][1]>430,ce[i][0])); print(len(i_))
for t,i in enumerate(i_): mm=cv2.dilate((l==i).astype(np.uint8),np.ones((3,3),np.uint8)); x,y,w,h=cv2.boundingRect(mm); cv2.imwrite("lapas/fk_%d.png"%(F+t),np.dstack([c,al*255*mm])[y:y+h,x:x+w].astype(np.uint8)); print(F+t,w,h)
