"""E10 cover B, final: clear keys, no stain (cover only; in the film the stain stays, it is Don's own)"""
import sys; src=open('cover_e10.py').read().split("if __name__=='__main__' or True:")[0]; exec(src)
def clean(q,ox=0,lo=150):
    """the red spots on the shirt become shirt; ox: how far this drawing's head stands to the right of the palm Don's"""
    q=q.copy(); z=q[...,:3].astype(int); m=(z[...,2]-z[...,1]>70)&(z[...,2]-z[...,0]>60)&(z[...,1]<150)&(z[...,2]>120); m[:570]=False; m[570:586,:243+ox]=False; m[720:]=False; m[:,:lo]=False; m[:,263+ox:]=False
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=cv2.dilate(m,np.ones((7,7),np.uint8))>0; ink=z.max(2)<95; m&=~ink; m&=~((z[...,2]-z[...,0]>90)&(z[...,1]>=120)); s0=m.copy(); q[m,:3]=(250,250,250); n=(cv2.dilate(s0.astype(np.uint8),np.ones((25,25),np.uint8))>0)&(z[...,1]>95)&(z[...,2]-z[...,1]>6)&~((z[...,1]>165)&(z[...,2]-z[...,0]>45)&(z[...,1]-z[...,0]>12)); n[:585]=False; n[:,264+ox:]=False; n[:,:lo]=False; q[n&~ink,:3]=(250,250,250); return q
def nocoin():
    """the Don who holds something up between two fingers, without the coin: behind it his own cheek, from the palm Don"""
    q=clean(CO_S,29,213).astype(np.float32); yy,xx=np.mgrid[:q.shape[0],:q.shape[1]]; m=((xx-377)**2+(yy-296)**2<37**2)&(yy>272)&(yy<331); u=np.zeros_like(q); u[:,29:29+PM.shape[1]]=PM[:,:q.shape[1]-29]; q[m]=u[m]; return q
def whole():
    """Dad in one piece, his pity brows on his own head (no joint at the jaw), and no pale hairline left round his coat"""
    q=face8(DN,(5,11),(5,-11)).copy(); a=(q[...,3]>90).astype(np.uint8); e_=(q[...,3]>0)&(cv2.erode(a,np.ones((13,13),np.uint8))==0); z=q[...,:3]; m=e_&(z.max(2)>46)&(np.ptp(z,axis=2)<60); q[m,:3]=(22,26,38); return q
K_=1.22
def draw(x=272,y=1335,kk=.86):
    d=whole(); yd=np.where(d[...,3].max(1)>128)[0][0]; im=rays(660,960,VIO,LVIO); im=lay(im,d,1.16,650,645,0,np.mean(span(d,yd+60)),yd,ring=3); im=lay(im,nocoin(),K_,x,y,0,251,300,ring=4)
    P=lambda a,b:(x+(a-251)*K_,y+(b-300)*K_); cx,cy=P(379,301); S=16; r=27*K_
    for w,c in ((15,(14,8,30)),(7,(205,210,215))): cv2.ellipse(im,(int(cx*S),int(cy*S)),(int(r*.92*S),int(r*1.06*S)),0,0,360,c,w,cv2.LINE_AA,4)      # the ring, drawn a little long by the weight
    return lay(im,KEY,kk,cx,cy+r*1.06-7,0,76,14,ring=4)                   # the keys hang straight down from it
def final(words=True):
    im=draw(); return title(im,[("I EARNED",540,400,184),("THIS.",540,584,184)]) if words else im
if __name__=='__main__':
    r=final(); cv2.imwrite('../covers/cover_e10_B.png',r); f=lambda i,w,h:cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA)
    S=np.full((1067,1560,3),245,np.uint8); S[:,:600]=f(r,600,1067); S[10:223,620:740]=f(r,120,213); S[240:400,620:740]=f(r[240:1680],120,160); S[420:633,620:740]=f(final(False),120,213); S[:1000,760:1560]=cv2.resize(r[1130:1730,300:780],(800,1000),interpolation=cv2.INTER_AREA); cv2.imwrite('../covers/cover_e10_B_checks.jpg',S)
