"""Krepšio kraštas – vienas tamsus kontūras visur (kaip Not Mine), vietoj šviesiai žalio."""
import numpy as np,cv2,sys
TAMS=np.float32((26,18,24))
def tamsus_krastas(p,r=41):
    """p – krepšys su šviesiu žiedu (float, alfa 0–1): žiedas perdažomas tamsiai ir suplonėja"""
    q=p.copy(); c=p[...,:3]/np.maximum(p[...,3:],1e-3); ring=np.abs(c-np.float32((196,214,190))).max(2)
    m=(p[...,3]>.02)&(ring>26); n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); k=1+int(np.argmax(s[1:,4])); m=(l==k).astype(np.uint8)
    H=np.pad(m,1); f=H.copy(); cv2.floodFill(f,None,(0,0),2); m=((f!=2)[1:-1,1:-1]).astype(np.float32)          # skylės (rankenos) lieka užpildytos žiedu: žr. toliau
    m0=(l==k).astype(np.float32); m0=cv2.GaussianBlur(m0,(0,0),.9); e=cv2.GaussianBlur(cv2.dilate((l==k).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))),(0,0),1.5)
    body=np.dstack([p[...,:3]*m0[...,None],p[...,3]*m0]); return (body+np.dstack([np.repeat(e[...,None],3,2)*TAMS,e])*(1-body[...,3:])).astype(np.float32)
