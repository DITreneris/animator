"""Bug in My Sobriety: cover A v2, NEW DIVA. The film's own light: the spot is on the fly, not on her."""
from cover_bug_v1 import *
import lips2;LK=A.LK
def cA2():
    s,x,y=4.5,248,580
    im=rays('#8E1F50','#B02C66',(500,1190));im=halo(im,(496,1180),820,(1.,.50,.45),.42);im=shade_top(im)
    P=dict(S3.SING,lids=(0,0),pupil=5.6,brows=((-31,-25,3),(-31,-25,3)),mouth=('line',7,0,0,0,0))
    l=sof(P,((1.12,.05),(-1.12,.05)),s,x,y);cx,ny=2*x,(y+14.8*s)*2;my=(y+32.6*s)*2
    e=np.zeros((1920,1080),np.uint8);cv2.ellipse(e,(cx,int(my)),(118,44),0,0,360,255,-1,cv2.LINE_AA);e=cv2.GaussianBlur(e,(0,0),2).astype(np.float32)[...,None]/255;sk=np.median(l[int(my)+60:int(my)+80,cx-30:cx+30].reshape(-1,4),0);l=l*(1-e)+sk*e       # the rig's flat bar goes
    l[...,:3]=M.cdraw(l[...,:3],lambda c:lips2.draw(c,cx,my+42,1.30,lips2.SH['-'],True))
    im=M.over(im,l);p=(cx,ny+22);D=M.ell((p[0]/2,p[1]/2-8),128,7);a=l[...,3:]
    hm=A.soft(A.hairm(l),1.);dk=im*(V(.92,.84,.91)*(1-hm)+V(1.03,1.0,.93)*hm);im=dk*(1-D)+np.clip(im*1.03+M.SPOT*.10,0,1)*D;b=M.film.beam((p[0],p[1]-16),250,(1010,-160),w0=24)*(1-D)*.20;im=im+(M.SPOT-im)*b
    im=np.clip(im,0,1).astype(np.float32);im=im+(im*im*(3-2*im)-im)*.40;m_=im.mean(2,keepdims=True);im=np.clip((m_+(im-m_)*1.06)*(1-LK.RV*.55),0,1)
    q=M.cdraw(np.zeros((1920,1080,3),np.float32),lambda c:0) if 0 else None
    S=np.zeros((1920,1080),np.uint8);cv2.ellipse(S,(int(p[0]-14),int(p[1]+66)),(92,40),0,0,360,255,-1,cv2.LINE_AA);S=cv2.GaussianBlur(S,(0,0),9).astype(np.float32)[...,None]/255*.34;im=im*(1-S)+np.array([.35,.12,.14],np.float32)*S
    im=fly(im,p[0],p[1]+14,350,lid=(.36,.36),wing_a=-.22,arm='lift',look=(0,.15),tilt=.07)
    return text(im,[('NEW DIVA.',192,425,GOLD)])
if __name__=='__main__':
    im=np.clip(cA2(),0,1);Image.fromarray((im*255+.5).astype(np.uint8)).save(OUT+'Bug_virselis_A_v2.png')
