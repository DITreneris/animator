"""E10 shot 6 from Tomas's three Gemini pictures (2 Jan, 10:17): a = keys, b = the page, c = the cup"""
import cv2,numpy as np
from motion import e,so,sm
W,H=1080,1920; INK=(6,2,38)
def key_(im):
    q=im.astype(np.float32); g=q[...,1]-np.maximum(q[...,0],q[...,2]); a=np.clip((88-g)/46,0,1); a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),.7); q[...,1]=np.minimum(q[...,1],np.maximum(q[...,0],q[...,2])); return np.dstack([q,a*255])
A,B_,C=[cv2.imread('g567/%s.jpg'%n) for n in 'abc']; SK=np.median(A[300:360,1700:1740].reshape(-1,3),0).tolist()
def extend(s,lx,rx,kl,kr,n=900):
    h,w=s.shape[:2]; o=np.zeros((h+n,w,4),np.float32); o[:h]=s; col=np.median(s[h-60:h-20,(lx+rx)//2-60:(lx+rx)//2+60,:3].reshape(-1,3),0).tolist(); y0=h-8; f=lambda x,k:(int(x+k*(n+8)),h+n)
    z=np.zeros_like(o); P=np.int32([(lx,y0),(rx,y0),f(rx,kr),f(lx,kl)]); cv2.fillPoly(z,[P],(*col,255)); cv2.line(z,(lx,y0),f(lx,kl),(*INK,255),26,cv2.LINE_AA); cv2.line(z,(rx,y0),f(rx,kr),(*INK,255),26,cv2.LINE_AA); o[h-4:]=z[h-4:]; return o
def poly(q,p,c=None): cv2.fillPoly(q,[np.int32(p)],tuple((c or SK)),cv2.LINE_AA)
# the keys alone; the hand with the keys; the same hand before it has them
KA=key_(A); ALONE=KA.copy(); ALONE[:,1000:]=0
q=KA.copy(); q[:,:1000]=0; HOLD=extend(q,1068,1541,-.413,-.444)
a=A.copy(); poly(a,[(2096,340),(2180,358),(2206,395),(2207,425),(2188,462),(2150,478),(2132,420)]); cv2.polylines(a,[np.int32([(2222,392),(2221,425),(2205,462),(2175,487),(2138,492)])],False,INK,25,cv2.LINE_AA)
poly(a,[(1988,486),(2016,520),(2036,556),(2038,590),(2012,622),(1975,630),(1955,560)]); cv2.polylines(a,[np.int32([(2026,520),(2046,556),(2049,588),(2030,620),(1998,640),(1958,638),(1938,628)])],False,INK,25,cv2.LINE_AA)
g=key_(a); g[:,:1000]=0; z=np.zeros(g.shape[:2],np.uint8); cv2.fillPoly(z,[np.int32([(2063,540),(2140,507),(2186,500),(2236,446),(2300,446),(2300,1180),(1936,1180),(1936,652),(1998,655),(2040,630),(2063,590)])],1); g[z>0]=0; BARE=extend(g,1068,1541,-.413,-.444)
# the cup: Dad's hands have no nails or knuckle lines anywhere else in the film
c=C.copy()
for p in ([(1795,592),(1822,592),(1846,625),(1852,645),(1840,670),(1818,690),(1800,690),(1775,674),(1760,640),(1772,612)],[(1728,729),(1748,737),(1760,765),(1755,792),(1738,811),(1716,817),(1692,805),(1683,782),(1706,750)],[(1626,816),(1650,822),(1655,842),(1645,864),(1622,877),(1600,876),(1595,862),(1616,835)],[(1556,899),(1585,906),(1591,920),(1580,944),(1560,951),(1540,953),(1533,945),(1546,915)]): poly(c,p)
for p in ([(1660,506),(1676,478),(1704,456)],[(1589,661),(1602,634),(1629,607)],[(1517,801),(1540,775),(1552,748)],[(1455,910),(1470,892),(1479,872)]): cv2.polylines(c,[np.int32(p)],False,SK,20,cv2.LINE_AA)
q=key_(c); q[:,:870]=0; q[:960,:1000]=0; CUPH=extend(q,881,1352,-.41,-.45)
PAGE=np.dstack([cv2.resize(B_[54:1395,802:1776],(900,1240),interpolation=cv2.INTER_AREA).astype(np.float32),np.full((1240,900),255,np.float32)])
KEYB=ALONE[478:1085,335:875].copy(); KEYB=cv2.resize(KEYB,None,fx=.30,fy=.30,interpolation=cv2.INTER_AREA)
def lay(im,s,M,al=1.):
    p=s.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.warpAffine(p,np.float32(M),(W,H),flags=cv2.INTER_AREA); k=f[...,3:]/255; im[:]=im*(1-k)+np.clip(f[...,:3],0,255)
def shade(im,s,M,dx,dy,bl,k):
    m=cv2.warpAffine(s[...,3],np.float32(M)+np.float32([[0,0,dx],[0,0,dy]]),(W,H))/255; m=cv2.GaussianBlur(m,(0,0),bl)[...,None]*k; im[:]=im*(1-m)+np.float32((26,18,16))*m
def at(px,py,x,y,s,ang=0,sy=1.):                                 # the drawing's point px,py lands on x,y
    c_,s_=np.cos(np.deg2rad(ang))*s,np.sin(np.deg2rad(ang))*s; return np.float32([[c_,-s_*sy,x-c_*px+s_*sy*py],[s_,c_*sy,y-s_*px-c_*sy*py]])
RX,RY=700,1196; SH=.60                                           # the ring on the page
def take(T6,t):
    im=T6.copy(); u=so(e(.10,.36,t)); v=sm(e(.48,.84,t)); up=sm(e(.38,.50,t)); M=at(2108,533,RX-900*(1-u)-980*v,RY+110*(1-u)-26*up-170*v,SH)
    if t<.38:
        K=at(594,405,RX,RY,SH*.91,-9,.90); shade(im,ALONE,K,7,10,5,.42); lay(im,ALONE,K); shade(im,BARE,M,20,30,13,.30); lay(im,BARE,M)
    else: shade(im,HOLD,M,16+22*up,24+40*up,10+8*up,.34); lay(im,HOLD,M)
    return im
CX,CY=664,902
def put_cup(T6,t,dur=.40):
    im=T6.copy(); u=e(0,dur,t); a=1-so(min(u*1.2,1)); b=(1-u**2.4) if u<1 else 0; dx,dy=-880*a,-175*b+110*a
    if t>=dur: dy=-9*np.exp(-15*(t-dur))*abs(np.cos(30*(t-dur)))
    gap=max(-dy,0); m=np.zeros((H,W),np.float32); cv2.ellipse(m,(int(CX+14+dx+gap*.35),CY-10),(int(120+gap*.12),int(30+gap*.05)),0,0,360,1,-1,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),7+gap*.07)[...,None]*.55*(1-min(gap/420,.7)); im=im*(1-m)+np.float32((26,18,16))*m
    M=at(2110,880,CX+dx,CY+dy,SH); shade(im,CUPH,M,26,34,14,.30); lay(im,CUPH,M); return im
