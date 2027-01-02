"""One Sip viršelis: Pam laiko stalą, puodelis jai ant galvos, šalia kabo vagis.   python3 one_sip.py"""
import sys,os; sys.argv=["x"]; E="/home/claude/ag/heist/ep1/"; S="/home/claude/ag/heist/serijos/"; sys.path.insert(0,E); os.chdir(E)
from cover_v1 import *
I=cv2.imread(S+"nauji/src/pam_stalas_b8.jpg")
def pam(k):
    """visa figūra su savo stalu iš lapo (8 poza)"""
    x0,y0=1940-12,815; q=I[y0:1369,x0:x0+612].astype(np.float32); m=np.minimum(q[...,0],q[...,2])-q[...,1]; m=cv2.GaussianBlur(m,(0,0),.7); al=1-np.clip((m-95)/110,0,1)
    d=np.clip(m-70,0,255)*(al<.98); q[...,0]-=d; q[...,2]-=d; q[:,-14:]=0; al[:,-14:]=0
    kr=cv2.erode((al>.97).astype(np.uint8),np.ones((5,5),np.uint8))==0; sp=kr&(np.minimum(q[...,0],q[...,2])-q[...,1]>18)&(q[...,1]<95); q[sp]=(28,16,42)
    return up(np.dstack([q*al[...,None],al]),k)
def mug(c,x,y,rot,z):
    import math; CUP=(.86,.66,.25); c.save(); c.translate(x,y); c.rotate(math.radians(rot)); c.scale(z,z)
    c.arc(14.5,-13.5,7.6,0,7); c.set_source_rgb(*INK); c.set_line_width(7.4); c.stroke(); c.arc(14.5,-13.5,7.6,0,7); c.set_source_rgb(*CUP); c.set_line_width(3.6); c.stroke()
    def st(col,w): c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(w); c.stroke()
    c.move_to(-13,-27); c.line_to(-13,-3); c.curve_to(-13,.6,-11,1,-8,1); c.line_to(8,1); c.curve_to(11,1,13,.6,13,-3); c.line_to(13,-27); c.close_path(); st(CUP,2.4)
    c.rectangle(-9.5,-20,3.4,16); c.set_source_rgb(.95,.80,.42); c.fill(); c.rectangle(8,-21,3.2,20); c.set_source_rgb(.76,.55,.18); c.fill()
    c.save(); c.translate(0,-26.6); c.scale(1,.27); c.arc(0,0,13,0,7); c.restore(); st((.74,.55,.20),2.2); c.restore()
def lasai(c,x,y):
    c.set_source_rgb(.36,.19,.10)
def virsus(poza,kf,fx,fy,k=2.02,px=-95,py=690,wall_=((34,26,120),(64,60,205))):
    im=wall(wall_[0],wall_[1],950); im=vagis(im,poza,kf,fx,fy); p=pam(k); im=put(im,p,px,py)
    # stalas iki apačios ir dešinės
    h,w=p.shape[:2]; yb=py+h-16; r=np.median(p[-70:-24],0); al=r[:,3]>.9; x=np.arange(w)+px; ok=al&(x>=0)&(x<W); im[yb:,x[ok]]=r[ok][:,:3]; xr=px+int((612-18)*k)
    im[py+int(386*k):,min(xr,W)-1:]=im[py+int(386*k):,min(xr,W)-4:min(xr,W)-3]
    return ink(im,lambda c:mug(c,px+int(440*k),py+int(33*k),6,7.0))
def vagis(im,n,k,fx,fy):
    q=up(cell("virve",n),k); a=q[...,3]>.5; top=int(np.where(a.sum(1)>60*k/3.5*1.6)[0][0]); r=q[8:top-14].copy(); m=len(r); x_=int(np.median(np.where(a[20])[0])); r[:,:x_-34]=0; r[:,x_+34:]=0; X,Y=fx-x_,fy-top
    for i in range(1,9): im=put(im,r,X,Y+8-i*m)
    return put(im,q,X,Y)
if __name__=="__main__":
    O=S+"virseliai/"; sm=[]
    for nm,poza_,KF,FX,FY in (("A",7,2.35,265,690),("B",11,2.35,225,690)):
        i=title(virsus(poza_,KF,FX,FY),("ONE SIP.",262,500)); i=np.clip(i,0,255).astype(np.uint8); cv2.imwrite(O+f"One_Sip_{nm}.png",i); t=cv2.resize(i,(120,213),interpolation=cv2.INTER_AREA)
        ov=i.copy(); cv2.rectangle(ov,(0,0),(W,240),(255,0,255),-1); cv2.rectangle(ov,(0,1670),(W,H),(0,0,255),-1); cv2.rectangle(ov,(940,760),(W,1720),(0,140,255),-1); ov=cv2.addWeighted(ov,.3,i,.7,0)
        c=np.full((980,950,3),245,np.uint8); c[10:970,10:550]=cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA); c[10:490,570:840]=cv2.resize(ov,(270,480),interpolation=cv2.INTER_AREA); c[510:970,570:915]=cv2.resize(i[240:1680],(345,460),interpolation=cv2.INTER_AREA); c[10:181,850:946]=cv2.resize(i,(96,171),interpolation=cv2.INTER_AREA); sm.append(c)
    cv2.imwrite(O+"One_Sip_lapas.png",np.hstack(sm))
