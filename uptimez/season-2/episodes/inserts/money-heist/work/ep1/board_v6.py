"""We're Closed, the whole film, board v6 with Tomas's takes (31 Dec 16:48). bash fetch.sh; python3 board_v6.py"""
import scene_v2 as X, board_v5 as Y, cv2, numpy as np
from board_v3 import put,face,bub
from we_closed_stills_v1 import W,H,OUT
import we_closed_stills_v1 as A
def take(i): c=cv2.VideoCapture(OUT+"klipai/v11_dad_casino.mp4"); c.set(1,i); return c.read()[1].astype(np.float32)
lob=cv2.imread(A.K+"lob.png"); h,w0=lob.shape[:2]; cw=int(h*9/16*.62); ch=int(h*.62); x0=(w0-cw)//2; bg=cv2.resize(lob[int(h*.2):int(h*.2)+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
L=[(1.0,Y.S[1],""),(.9,None,""),(1.5,Y.S[3],""),(.8,X.S["4"],""),(1.0,Y.S[5],""),(1.0,X.S["6"],""),(.6,take(4),"klipas"),(1.2,Y.S[8],""),(.4,take(13),"mirkteli"),(.15,take(15),"BANG"),(.75,take(24),"klipas"),(.6,X.S["10b"],""),(.4,X.S["10d"],""),(1.2,X.S["10e"],""),(1.1,Y.S[11],"suviai, stiklai"),(.8,Y.S[12],""),(1.8,X.V.S["13_0"],"klipas"),(1.8,bub(put(bg,face(1),1.06,-88,809),"...Perfetto.",(20,270),(180,470)),"")]
im=X.S["4"].copy(); d2=X.V.shade(X.V.plate("1_durys"),540,900,620,1150,.30)
import board_v3 as V3
_b=X.bub; X.bub=lambda im,*a,**k:im
src=open(OUT+"scene_v2.py").read(); a=src.index("Pf="); b=src.index("# 6:"); env=dict(vars(X)); env["bub"]=lambda im,*a,**k:im; exec(src[a:b],env); L[1]=(L[1][0],env["S"]["4"],"")
t=0; T=[]
for i,(d,v,n) in enumerate(L):
    v=np.clip(v,0,255).astype(np.uint8); q=np.full((622,336,3),255,np.uint8); q[44:613,8:328]=cv2.resize(v,(320,569),interpolation=cv2.INTER_AREA); cv2.putText(q,"%d  %.1f-%.1f %s"%(i+1,t,t+d,n),(8,31),0,.62,(30,30,30),2,cv2.LINE_AA); T.append(q); t+=d
print("trukme",round(t,2)); cv2.imwrite(OUT+"Were_Closed_lenta_v6.png",np.vstack([np.hstack(T[:9]),np.hstack(T[9:])]))
