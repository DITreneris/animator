"""Tomas's five guests (bar pair, poker trio; 1 calm, 2 flinch, 3 scream, 4 stare) cut off their sets by the difference with the empty plate."""
import cv2,numpy as np
from we_closed_stills_v1 import W,H,OUT
def _r(p): return cv2.resize(cv2.imread(p),(W,H),interpolation=cv2.INTER_AREA)
PL={"bar":_r(OUT+"dekoracijos/gemini/5_zenklas.jpg"),"poker":_r(OUT+"dekoracijos/gemini/4_suvis.jpg")}
FL={"bar":1545,"poker":1300}
_c={}
def cut(n):
    if n in _c: return _c[n]
    k=n.split("_")[0]; a=_r(OUT+"sveciai/"+n+".webp"); d=np.abs(cv2.GaussianBlur(a,(0,0),1.2).astype(int)-cv2.GaussianBlur(PL[k],(0,0),1.2).astype(int)).max(2); m=(d>26).astype(np.uint8); m[FL[k]:]=0; m[:560]=0
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); q,l,st,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[j for j in range(1,q) if st[j,4]>6000]).astype(np.uint8)
    inv=1-m; q,l,st,ce=cv2.connectedComponentsWithStats(inv,connectivity=4); m|=np.isin(l,[j for j in range(1,q) if st[j,4]<900 or (st[j,4]<7000 and ce[j][1]>1180)]).astype(np.uint8)
    m=cv2.erode(m,np.ones((3,3),np.uint8)); _c[n]=np.dstack([a.astype(np.float32),cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)*255]); return _c[n]
if __name__=="__main__":
    T=[]
    for n in ["bar_%d"%i for i in range(1,5)]+["poker_%d"%i for i in range(1,5)]:
        c=cut(n); al=c[...,3:]/255; T.append(cv2.resize((c[...,:3]*al+np.array([90,200,90])*(1-al)).astype(np.uint8)[500:1620],(480,498)))
    cv2.imwrite("chk.png",np.vstack([np.hstack(T[:4]),np.hstack(T[4:])]))
