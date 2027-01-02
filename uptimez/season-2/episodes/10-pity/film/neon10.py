"""E10: HOUSE Always WINS (the club kit's sign) inside the open door"""
from motion3 import *
import place,motion
q=cv2.imread('nn/neon_all.jpg').astype(np.float32)[515:1245,275:880]; off=cv2.imread('nn/neon_off.jpg').astype(np.float32)[515:1245,275:880]
mx=q.max(2); core=np.clip((mx-178)/42,0,1)*(np.abs(q-off).max(2)>18); top=np.clip((mx-178)/42,0,1)*(np.mgrid[:q.shape[0],:q.shape[1]][0]<125); core=np.maximum(core,top); core=cv2.GaussianBlur(core,(0,0),.9)
SIGN=np.dstack([q,core*255]); SH_,SW_=SIGN.shape[:2]; print('sign',SIGN.shape)
def sign_on(im,cx,y,h,on=1.):
    """the tubes and their light on the wall"""
    k=h/SH_; M=np.float32([[k,0,cx-SW_*k/2],[0,k,y]]); p=SIGN.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.warpAffine(p,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA); a=f[...,3:]/255
    g=cv2.GaussianBlur(f[...,:3],(0,0),h*.045); im[:]=im*(1-a)+np.clip(f[...,:3],0,255)*(.22+.78*on); im+=g*.55*on; return im
FAC=rd('d_00_facade.png')[...,:3].copy(); u=np.linspace(0,1,80)[:,None,None]; FAC[594:674,172:908]=FAC[590:591,172:908]*(1-u)+FAC[676:677,172:908]*u      # its two plain lines give way to the sign
def dr(op,sig=True):
    im=np.zeros((H,W,3),np.float32); im[:]=FAC
    if sig and op>0: sign_on(im,540,503,250)
    for l in (0,1):
        h_=LV[:,:540].copy() if l==0 else LV[:,540:].copy(); k=1-.80*op; jx=179 if l==0 else 901; M=[[k,0,jx*(1-k)],[0,1,0]] if l==0 else [[k,0,jx*(1-k)+540*k],[0,1,0]]; h_[...,:3]*=1-.35*op; warp(im,h_,M)
    put(im,rd('d_02_canopy.png'),0,0); im[:470]=sign; return im
place.dr=dr
def doorbg():
    place.dr=lambda op:dr(op,False); c=base(1.); place.dr=dr; v=view(c); s=1.9; f=cv2.resize(v,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); x=int(540*s-540); y=int(950*s-960); return cv2.GaussianBlur(f[y:y+H,x:x+W],(0,0),6)*1.12
D0=doorbg(); DSGN={o:sign_on(D0.copy(),540,196,430,o) for o in (1.,.18)}
