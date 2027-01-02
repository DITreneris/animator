import cv2,numpy as np
r=cv2.imread('g1_raw.jpg'); g=r.copy()
def kill(cond,box,pad,fill,lo=4,hi=900):
    global g
    n,l,s,_=cv2.connectedComponentsWithStats(cond.astype(np.uint8))
    x0,y0,x1,y1=box; out=np.zeros(l.shape,np.uint8)
    for i in np.unique(l[y0:y1,x0:x1]):
        if i and lo<=s[i,4]<=hi: out|=(l==i).astype(np.uint8); print(box,s[i])
    a=cv2.GaussianBlur(cv2.dilate(out,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(pad,pad))).astype(np.float32),(0,0),.8)[...,None]
    g=(g*(1-a)+np.array(fill)*a).astype(np.uint8)
b,gr,rd=[r[...,i].astype(int) for i in range(3)]
skin=lambda y,x:np.median(r[y-3:y+4,x-3:x+4].reshape(-1,3),axis=0)
dark=(rd<215)&(gr<200)
kill(dark,(1312,480,1350,512),7,skin(513,1352)); kill(dark,(1768,376,1808,408),7,skin(408,1806))
red=(rd-gr>70)&(rd>170)&(b<90)&(gr<90)
kill(red,(1335,670,1378,725),7,(251,250,250))
cv2.imwrite('g1_clean.png',g); cv2.imwrite('g1_1920.png',cv2.resize(g,(1920,1080),interpolation=cv2.INTER_AREA))
f=lambda q:np.hstack([cv2.resize(q[430:760,1180:1510],(660,660)),cv2.resize(q[300:520,1670:1890],(660,660))]); cv2.imwrite('chk.png',np.vstack([f(r),f(g)]))
