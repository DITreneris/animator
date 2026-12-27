"""Music-video look on a finished frame (float RGB 0..1, 1080x1920). A soft film, C strong vintage."""
import paths as PT
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
YY,XX=np.mgrid[0:1920,0:1080].astype(np.float32);RV=np.clip(np.hypot((XX-540)/760,(YY-900)/1180)-.45,0,1)**1.5
RV=RV[...,None];V=lambda *a:np.array(a,np.float32)
def blur(x,s):q=cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(q,(0,0),s/4),(1080,1920),interpolation=cv2.INTER_LINEAR)
def grain(seed,sz):
    r=np.random.default_rng(seed);n=r.normal(size=(int(1920/sz),int(1080/sz))).astype(np.float32);n=cv2.resize(n,(1080,1920),interpolation=cv2.INTER_CUBIC);n=cv2.GaussianBlur(n,(0,0),.6);return (n/n.std())[...,None]
def look(im,k,seed=0,gr=None,clean=0):
    im=im.astype(np.float32);P=dict(A=dict(bl=.85,ha=.60,sat=1.04,con=.55,vg=.62,gr=.028,sz=1.6,lift=0.),C=dict(bl=.85,ha=.75,sat=.74,con=.40,vg=.75,gr=.040,sz=2.2,lift=.06))[k]
    y=(im@V(.3,.59,.11))[...,None];hi=im*np.clip((y-.74)/.16,0,1)
    b=blur(hi,26);b=b*np.clip(1-1.1*b.max(2,keepdims=True),.12,1);h=blur(hi.mean(2),70)[...,None];h=h*np.clip(1-1.6*h,.15,1)*V(1.,.36,.16);im=1-(1-im)*(1-np.clip(b*P['bl'],0,1))*(1-np.clip(h*P['ha'],0,1))          # glow round light, warm halation
    s=im*im*(3-2*im);im=im+(s-im)*P['con'];l=im.mean(2,keepdims=True);im=l+(im-l)*P['sat']
    if k=='A':im=im+(1-l)**2*V(-.012,.004,.030)+l*(1-l)*V(.045,.012,-.045)                                                              # cool shadows, warm lights
    else:im=im*V(1.05,.97,.80)+V(.035,.015,.0)
    im=im*(1-RV*P['vg']);im=P['lift']*V(1.1,.85,.75)+im*(1-P['lift']*1.3)
    if k=='C':                                                                                                                          # a light leak at the edge
        d=np.clip(1-np.hypot((XX-1130)/420,(YY-420)/900),0,1)[...,None]**1.6;im=1-(1-np.clip(im,0,1))*(1-d*V(.75,.30,.08))
    l=im.mean(2,keepdims=True);return np.clip(im+grain(seed,P['sz'])*(P['gr'] if gr is None else gr)*(1-clean)*(1-.6*np.clip((l-.5)/.2,0,1))*(.45+1.1*np.clip(l*(1-l)*4,0,1)),0,1)
FT=PT.FONTS
def title(im):                                          # music-channel credit, inside the safe zone
    L=Image.new('RGBA',(1080,1920),(0,0,0,0));S=Image.new('L',(1080,1920),0);d=ImageDraw.Draw(L);e=ImageDraw.Draw(S)
    def T(y,t,sz,w,it=0):
        f=ImageFont.truetype(FT+('Montserrat-Italic-wght.ttf' if it else 'Montserrat-wght.ttf'),sz);f.set_variation_by_axes([w]);d.text((62,y),t,font=f,fill=(255,250,240,255));e.text((62,y),t,font=f,fill=255,stroke_width=5)
    T(1262,'Sofía',88,800);T(1362,'“Bug in My Sobriety”',56,650,1)
    s=cv2.GaussianBlur(np.array(S),(0,0),9).astype(np.float32)[...,None]/255;im=im*(1-np.clip(s*1.25,0,.85));a=np.array(L).astype(np.float32)/255;return im*(1-a[...,3:])+a[...,:3]*a[...,3:]
