import cv2,numpy as np
from mk import W,H,SR
ON=7
def pic(first,i):
    """the TV comes on: a dot, a line, then the film's own first picture opens; the next picture is frame 0 at full height"""
    o=np.full((H,W,3),(14,10,10),np.uint8)
    if i<3: cv2.ellipse(o,(540,960),([30,200,480][i],7),0,0,360,(255,250,240),-1,cv2.LINE_AA); return cv2.add(o,cv2.GaussianBlur(o,(0,0),22))
    h=[60,360,960,1620][i-3]; k=[1.1,.6,.3,.1][i-3]; s=cv2.resize(first,(W,h),interpolation=cv2.INTER_AREA); s=np.clip(s.astype(float)*(1+k)+70*k,0,255).astype(np.uint8); y=960-h//2; o[y:y+h]=s; return o
def sound(F,mu,n,r,lp):
    """click, a rising tone, and the first music run backwards into the seam"""
    t0=n-int(ON/30*SR); m=int(.03*SR); u=np.arange(m)/SR; F[t0:t0+m]+=(lp(1500,7000,m)*np.exp(-u*220)*.24)[:,None]
    m=n-t0; u=np.arange(m)/m; F[t0:n]+=(.06*np.sin(2*np.pi*np.cumsum(300+2300*u**2)/SR)*u**1.5+lp(800,8000,m)*.05*u**2)[:,None]
    m=int(.9*SR); import theme; w=theme.M[16*SR:16*SR+m][::-1]*(np.linspace(0,1,m)**2)[:,None]; w=w*min(3.,.09/(np.sqrt((w[-SR//4:]**2).mean())+1e-6)); w[-240:]*=np.linspace(1,.5,240)[:,None]; mu[n-m:n]+=w
