"""The run, fast mix: red club alley -> brick street FPV -> blue street FPV -> UPTIMEZ. Dutch angle dies down as the hope grows. Stills."""
import run_board_v1 as R, board_v5 as Y, neon_uptimez as NU, board_v4 as Q, we_closed_stills_v1 as A, cv2, numpy as np
from board_v3 import put,bub,face,sweat
from run_v1 import run
from we_closed_stills_v1 import W,H,OUT
def fpv(v,t,z=1.,cx=.5):
    c=cv2.VideoCapture(OUT+"klipai/v%d.mp4"%v); c.set(1,int(t*24)); a=c.read()[1]; h,w=a.shape[:2]; ch=h/z; cw=ch*9/16; x=min(max(w*cx-cw/2,0),w-cw); y=(h-ch)/2; return cv2.resize(a[int(y):int(y+ch),int(x):int(x+cw)],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
def tilt(im,a,z=None):
    r=abs(np.deg2rad(a)); z=z or np.cos(r)+np.sin(r)*H/W; return cv2.warpAffine(im.astype(np.float32),cv2.getRotationMatrix2D((W/2,H/2),a,z),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def red(im,k):
    """what is left of the club's red light behind him"""
    m=np.clip(1-np.linspace(0,1,W)/.75,0,1)[None,:,None]*k; return im*(1-m)+(im*np.float32((.35,.35,1.0))+np.float32((18,8,95)))*m
def fig(im,n,cx,by,k): p=run(n); return put(im,p,k,cx-p.shape[1]*k/2,by-p.shape[0]*k)
def far(a): return cv2.GaussianBlur(a,(0,0),7)
def word(im,i,s,cx,cy):
    q=NU.N.draw(NU.u(np.roll(im,int(540-cx),1)),i,s,cy); return np.roll(q,-int(540-cx),1).astype(np.float32)
sh=lambda im,x,y,n,sp,seed: Y.shards(im,x,y,n,sp,seed=seed,up=0)
if __name__=="__main__":
    F=[]; B1=lambda t,z=1.: fpv(3,t,z)
    F.append((.25,"klubas DZIN",tilt(sh(R.fil(R.street(300,(1,)),1,470),775,560,24,330,3),-8)))
    F.append((.25,"is raudonos",tilt(R.hit(Y.streak(fig(red(B1(.2),1.),23,560,1500,3.0),1650,-20,480),540,1650,85),10)))
    F.append((.30,"FPV BANG",tilt(Y.streak(Y.streak(B1(1.0),760,-20,620),1130,-20,420),-12)))
    F.append((.30,"kulverstis",tilt(fig(sh(B1(2.0),860,600,18,260,6),37,540,1600,3.0),9)))
    F.append((.35,"RIKSMAS",tilt(sweat(sweat(put(far(B1(2.6)),face(3),1.06,-88,760),820,980,1.3),180,1090,1.1),-10)))
    F.append((.30,"lempa DZIN",tilt(fig(sh(B1(3.6),880,560,20,260,8),50,500,1610,2.9),7)))
    F.append((.45,"FPV uz kampo",tilt(word(fpv(1,2.2,1.35),9,.30,505,870),-4)))
    b8=cv2.warpAffine(word(fpv(1,3.3),60,.40,505,850),np.float32([[1.3,0,-120],[0,1.3,-560]]),(W,H),borderMode=cv2.BORDER_REPLICATE); f1=put(cv2.GaussianBlur(b8,(0,0),4),face(1),1.09,-105,800); F.append((.35,"viltis",f1))
    F.append((.40,"Basta!",bub(tilt(fig(word(fpv(1,4.2),60,.34,528,862),64,300,1700,2.6),2),"Basta!",(30,400),(222,566))))
    F.append((.40,"FPV durys",word(fpv(1,6.2),60,.62,530,612)))
    im=NU.N.draw(NU.u(A.street("r5.png",(385,1010,1.5))),60,.86,452).astype(np.float32); F.append((.45,"atbega",fig(im,32,330,1690,2.6)))
    T=[]; t=0
    for n,(d,l,v) in enumerate(F):
        v=np.clip(v,0,255).astype(np.uint8); g=np.full((622,336,3),255,np.uint8); g[44:613,8:328]=cv2.resize(v,(320,569),interpolation=cv2.INTER_AREA); cv2.putText(g,"%d  %.2f s  %s"%(n+1,d,l),(8,31),0,.6,(30,30,30),2,cv2.LINE_AA); T.append(g); t+=d
    print("viso",round(t,2)); T.append(np.full_like(T[0],255)); cv2.imwrite(OUT+"Were_Closed_begimas_v2.png",np.vstack([np.hstack(T[:6]),np.hstack(T[6:])]))
