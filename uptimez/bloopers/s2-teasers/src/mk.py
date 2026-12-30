"""Shared by the four teasers and the covers: reading film frames and sound, the title."""
import sys,json,subprocess,os,glob,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import butter,sosfilt
from paths import *
SR=48000; FPS=30
TITLE=60; W,H=1080,1920
def aud(p,ss=None,t=None):
    c=['ffmpeg','-v','error']+(['-ss',str(ss),'-t',str(t)] if ss is not None else [])+['-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).astype(float).reshape(-1,2).copy()
def frames(p,ss,n):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',p,'-vf',f'fps=30,scale={W}:{H}','-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,H,W,3); assert len(a)==n,(p,ss,n,len(a)); return a
LF=FONT+'LilitaOne-Regular.ttf'
def plate():
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for t,s,y,c in (('SEASON 2',184,792,(255,205,60)),('COMING SOON',92,1030,(255,255,255))):
        f=ImageFont.truetype(LF,s); w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=c,stroke_width=max(8,s//16),stroke_fill=(30,16,14))
    return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA).astype(np.float32)
PL=plate()
def zoom(im,z,cx=W/2,cy=850): return cv2.warpAffine(im,np.float32([[z,0,cx-z*cx],[0,z,cy-z*cy]]),(W,H),flags=cv2.INTER_LINEAR)
def title(last,i):
    z=1.03+.05*i/TITLE; bg=cv2.GaussianBlur(zoom(last,z),(0,0),7).astype(np.float32)*(1-.5*min(1,i/4))
    s=[1.6,1.28,1.08,.97,1.0][min(i,4)]*(1+.03*i/TITLE); p=zoom(PL,s); a=p[...,3:]/255*min(1,(i+1)/3)
    dx=[0,0,0,9,-7,4,-2][i] if i<7 else 0
    import neon; o=np.clip(bg*(1-a)+p[...,:3]*a,0,255).astype(np.uint8); return np.roll(neon.draw(o,i,s,850-160*s,min(1,(i+1)/3)),dx,1)
