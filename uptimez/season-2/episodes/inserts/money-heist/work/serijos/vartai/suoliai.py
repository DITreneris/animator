"""python3 suoliai.py FILM.mp4 kirpimai.json LAPAS.jpg  – F2 šuoliai: sąrašas su dydžiu ir po 4 kadrus"""
import sys,json,cv2,numpy as np
f,c,o=sys.argv[1:4]; V=cv2.VideoCapture(f); F=[]
while 1:
    k,q=V.read()
    if not k: break
    F.append(cv2.resize(q,(270,480),interpolation=cv2.INTER_AREA))
g=np.stack([cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in F]).astype(np.float32); d=np.r_[0,np.abs(np.diff(g,axis=0)).mean((1,2))]; th=max(4*float(np.median(d[1:])),3.); at=[int(round(q[1]*30)) for q in json.load(open(c))]; ic=lambda i:any(abs(i-a)<=1 for a in at); n=len(g); R=[]; 
for i in range(1,n):
    if d[i]<=th or ic(i): continue
    ar=max([d[j] for j in (i-2,i-1,i+1,i+2) if 0<j<n and not ic(j)] or [0])
    if ar<.5*d[i]: print("%3d  %.2f s  d=%.1f  aplink %.1f  th %.1f"%(i,i/30,d[i],ar,th)); R.append(i)
if R:
    L=[np.hstack([cv2.putText(F[min(j,n-1)].copy(),"%.2f"%(j/30),(4,474),0,.7,(0,255,255),2) for j in (i-1,i,i+1)]+[np.zeros((480,12,3),np.uint8)]) for i in R]; L+=[L[0]*0]*(-len(L)%3); cv2.imwrite(o,np.vstack([np.hstack(L[i:i+3]) for i in range(0,len(L),3)]))
