"""Tomas's Gemini props in place of the drawn ones: import this before club_v3 / neon_v1. It swaps club_v1.card and sets_v1.sign."""
import club_v1 as K, sets_v1 as Z, cairo, cv2, numpy as np
from we_closed_stills_v1 import OUT,surf,over
from board_v3 import put
_c={}
def png(n):
    if n not in _c:
        a=cv2.imread(OUT+"props/gemini/"+n+".png",-1).astype(np.float32); al=a[...,3:]/255; p=np.dstack([a[...,:3]*al,a[...,3]]).astype(np.uint8).copy(); x,y,w,h=cv2.boundingRect((a[...,3]>20).astype(np.uint8)); _c[n]=(cairo.ImageSurface.create_for_data(p,cairo.FORMAT_ARGB32,512,512,2048),x+w/2,y+h/2,w,h,p)
    return _c[n]
def prop(c,n,x,y,w,a=0):
    s,cx,cy,pw,ph,_=png(n); k=w/pw; c.save(); c.translate(x,y); c.rotate(a); c.scale(k,k); c.set_source_surface(s,-cx,-cy); c.paint(); c.restore()
def card(c,x,y,a,s=1.,face=None): prop(c,{None:"Card_back","r":"Card_diamond","b":"Card_spade"}[face],x,y,60*s,a)
def sign(im,x,y,s,t,hole=False):
    v=cv2.VideoCapture(OUT+"klipai/v9_zenklas.mp4"); v.set(1,int(round(17+t*9))); f=v.read()[1].astype(np.float32); bg=np.median(f[:60,:60].reshape(-1,3),0); d=np.abs(f-bg).max(2); near=(d<22).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(near,connectivity=4); m=np.isin(l,[j for j in range(1,n) if st[j,4]>300]).astype(np.uint8); m=cv2.dilate(m,np.ones((3,3),np.uint8)); al=1-cv2.GaussianBlur(m.astype(np.float32),(0,0),.8); k=380*s/855
    im=put(im,cv2.resize(np.dstack([f,al*255]),None,fx=k,fy=k,interpolation=cv2.INTER_AREA),1.,x-640*k,y-357*k)
    if hole: g,c=surf(); c.arc(x+150*s,y-46*s,11*s,0,6.3); c.set_source_rgb(.10,.05,.06); c.fill(); im=over(im,g)
    return im
K.card=card; Z.card=card; Z.sign=sign
import club_v3 as V
