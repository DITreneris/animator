"""where the middle of the awning's top edge is in every frame of the FPV clip v1 (its own 1280x720 px) and how big it is"""
import cv2,numpy as np,json,os
P=os.path.dirname(os.path.abspath(__file__))+"/klipai/v1.mp4"; c=cv2.VideoCapture(P); F=[]
while 1:
    ok,a=c.read()
    if not ok: break
    F.append(cv2.cvtColor(a,6))
s=cv2.SIFT_create(6000); K=[s.detectAndCompute(f,None) for f in F]
def fit(a,b):
    q=[x for x,y in cv2.BFMatcher().knnMatch(K[a][1],K[b][1],k=2) if x.distance<.72*y.distance]
    if len(q)<12: return None,0
    M,i=cv2.estimateAffinePartial2D(np.float32([K[a][0][x.queryIdx].pt for x in q]),np.float32([K[b][0][x.trainIdx].pt for x in q]),ransacReprojThreshold=3); return M,int(i.sum()) if i is not None else 0
R=79; T={R:np.eye(3)}
for d in (1,-1):
    i=R
    while 0<=i+d<len(F) and 34<=i+d<=175:
        M,n=fit(i,i+d)
        if M is None or n<20: print("stop",i+d,n); break
        T[i+d]=np.vstack([M,[0,0,1]])@T[i]; i+=d
json.dump({str(k):v[:2].tolist() for k,v in T.items()},open(os.path.dirname(P)+"/v1_namas.json","w")); print(min(T),max(T))
for n in (R,48,60,100,130,150):
    if n in T: print(n,T[n][:2].round(2).tolist())
cv2.imwrite("/dev/shm/r79.png",F[R])
