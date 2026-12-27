"""Mom and Ruby cut out of the takes: areas closed by ink that differ from the empty studio, plus their own ink."""
import os
SET_=os.path.dirname(os.path.abspath(__file__))+"/"+"set/"
import cv2,numpy as np,sys
P=cv2.imread(SET_+"plate_empty.webp"); PD=cv2.dilate((P.max(2)<105).astype(np.uint8),np.ones((5,5),np.uint8))
SEED={3:[(800,1290)],2:[(800,1290)],6:[(170,1305)],8:[(175,1350)],17:[(200,1300),(505,1320)],18:[(184,1307),(497,1300)],9:[(184,1307)],10:[(184,1307)],11:[(184,1320),(345,1310)]}   # n: extra points inside the figure (cream blouse, shirt front)
OUT={11:[(983,1071)],12:[(983,1071)],2:[(486,1628)],15:[(1307,1296),(1112,1739)],16:[(1356,1391)]}    # n: points that are not the figure
def cut(n,dbg=False):
    im=cv2.imread(SET_+"%02d.webp"%n); d=np.abs(cv2.GaussianBlur(im,(5,5),0).astype(np.int16)-cv2.GaussianBlur(P,(5,5),0)).max(2)
    ink=(im.max(2)<105).astype(np.uint8)
    if n==11:
        for p in([(372,1120),(400,1150),(428,1215),(447,1318),(440,1352)],[(440,1352),(388,1366),(366,1405),(386,1470)]): cv2.polylines(ink,[np.int32(p)],False,1,5)   # her blouse's edge under the glow
    K,l,st,CT=cv2.connectedComponentsWithStats(1-ink,connectivity=4)
    big=np.bincount(l.ravel(),weights=(d>30).ravel().astype(float),minlength=K)/np.maximum(1,st[:,4]); fg=np.zeros(K,bool)
    for i in range(1,K):
        x,y,w,h,a=st[i]; fg[i]=big[i]>.55 and a>25 and y>690 and not(a>200000)
        cx,cy=CT[i]
        if 190<cx<455 and 1120<cy<1480 and im[l==i].min(1).mean()>150: fg[i]=True          # her blouse, cream on a cream chair
        if (1180<cx<1300 and 1560<cy<1700) or (1660<cy<1740 and im[l==i].min(1).mean()>140 and w<130 and h<70 and cx>900): fg[i]=False   # the seat and the board behind the legs
    for x,y in SEED.get(n,[]): fg[l[y,x]]=True
    for x,y in OUT.get(n,[]): fg[l[y,x]]=False
    fg[0]=False; m=fg[l].astype(np.uint8); mass=cv2.morphologyEx(ink,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(19,19))); mass=cv2.dilate(mass,np.ones((5,5),np.uint8))&ink; mass[:690]=0; m|=mass
    near=cv2.dilate(m,cv2.getStructuringElement(2,(25,25))); own=ink&near&((d>30)|(PD==0)).astype(np.uint8); m|=own
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    low=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(17,17))); m[1330:]=low[1330:]      # chair lines that touch her
    H,hl,hs,_=cv2.connectedComponentsWithStats(1-m,connectivity=4)
    for i in range(1,H):
        if hs[i,4]<700 or (hs[i,4]<16000 and hs[i,0]>950 and 1100<hs[i,1]<1330 and hs[i,1]+hs[i,3]<1420): m[hl==i]=1     # pinholes, shirt front
    H,hl,hs,_=cv2.connectedComponentsWithStats(m,connectivity=8)
    for i in range(1,H):
        if hs[i,4]<140: m[hl==i]=0
    return im,m
if __name__=="__main__":
    ns=[int(a) for a in sys.argv[1:]]; r=[]
    for n in ns:
        im,m=cut(n); o=np.where(m[...,None]>0,im,np.uint8([0,255,0])); r.append(cv2.resize(o[700:1940],(700,574),interpolation=cv2.INTER_AREA))
    cv2.imwrite("x/ct.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)])); cv2.imwrite("x/pl2.jpg",cv2.resize(P[560:2000],(1000,952)))
