"""v3: flat stage light. The set and the people are drawn once, graded as layers; the fly is lit last."""
import paths as PT
from costume import *
import costume as CO
from fly import fly,STATES
import cv2
from PIL import Image
BH.install();O=PT.W
SPOT,AMB,RIML,SPEC=(np.array(H(h),np.float32) for h in('#FFE5A3','#302044','#9870CE','#FFF8DC'))
def surf():q=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920);c=cairo.Context(q);c.scale(2,2);return q,c,Ctx(c,0)
def arr(q):
    q.flush();a=np.ndarray((1920,1080,4),np.uint8,q.get_data()).astype(np.float32)/255;return a[...,2::-1].copy(),a[...,3:].copy()   # premultiplied rgb, alpha
def soft(draw,b):
    m=np.zeros((1920,1080),np.uint8);draw(m);m=cv2.GaussianBlur(m,(0,0),b) if b else m;return (m.astype(np.float32)/255)[...,None]
def beam(p,r,src,w0=16):
    d=math.hypot(src[0]-p[0],src[1]-p[1]);n=(-(src[1]-p[1])/d,(src[0]-p[0])/d)
    P=np.array([[src[0]+n[0]*w0,src[1]+n[1]*w0],[p[0]+n[0]*r,p[1]+n[1]*r],[p[0]-n[0]*r,p[1]-n[1]*r],[src[0]-n[0]*w0,src[1]-n[1]*w0]])
    m=soft(lambda q:cv2.fillPoly(q,[np.int32(P*8)],255,cv2.LINE_AA,3),5)
    yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);t=((xx-src[0])*(p[0]-src[0])+(yy-src[1])*(p[1]-src[1]))/d**2
    return m*np.clip(1.05-.62*t,0,1)[...,None]                                          # it fades on its way down
def disc(p,r,b=5):return soft(lambda q:cv2.circle(q,(int(p[0]*8),int(p[1]*8)),int(r*8),255,-1,cv2.LINE_AA,3),b)
def rim(al,w):                                                                          # a flat strip on the side away from us
    M=np.float32([[1,0,-w],[0,1,w*.35]]);s=cv2.warpAffine(al[...,0],M,(1080,1920));return cv2.GaussianBlur(np.clip(al[...,0]-s,0,1),(0,0),1.2)[...,None]
def stars(im,P):
    q=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920);c=cairo.Context(q);c.set_source_rgb(*map(float,SPEC))
    for x,y,r in P:
        c.move_to(x,y-r);[c.curve_to(*v) for v in((x+r*.12,y-r*.12,x+r*.12,y-r*.12,x+r,y),(x+r*.12,y+r*.12,x+r*.12,y+r*.12,x,y+r),(x-r*.12,y+r*.12,x-r*.12,y+r*.12,x-r,y),(x-r*.12,y-r*.12,x-r*.12,y-r*.12,x,y-r))];c.fill()
    a,al=arr(q);return im*(1-al)+a
def put_fly(im,x,y,w,shadow=(-5,6),**kw):
    q=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920);fly(cairo.Context(q),x,y,w,**kw);a,al=arr(q)
    s=cv2.warpAffine(al[...,0],np.float32([[1,0,shadow[0]],[0,1,shadow[1]]]),(1080,1920))[...,None]*.26
    im=im*(1-s)+np.array([.25,.08,.10],np.float32)*s;return im*(1-al)+a
def save(im,n):Image.fromarray((np.clip(im,0,1)*255+.5).astype(np.uint8)).save(O+n)
SING={'lids':(.17,.17),'pupil':5.0,'look':(0,0),'closed':None,'brows':((-21,-20,3),(-21,-20,3)),'mouth':('open',7.5,6,0,0,0)}
SIDE={'lids':(.30,.30),'pupil':5.0,'look':(0,0),'closed':None,'brows':((-17,-17,1),(-22,-20,3)),'mouth':('line',8,0,0,.8,0)}
S,X,HY=3.45,199,440
def sof(P,lk,wind,lag):q,c,k=surf();sofia(k,X,HY+272*S,S,P,lk,wind=wind,lag=lag);return arr(q)
def still1():
    q,c,k=surf();c.set_source_rgb(*H('#35142F'));c.paint()
    for r,col in((300,(.36,.10,.28)),(245,(.52,.15,.35)),(198,(.68,.24,.41))):c.arc(224,430,r,0,2*math.pi);c.set_source_rgb(*col);c.fill()
    bg,_=arr(q);a,al=sof(SING,((1.0,.72),(-1.0,.72)),.0,(3,-4))
    im=bg*(1-al)+a;r=rim(al,9)*al;im=im*(1-r*.55)+RIML*r*.55
    im=stars(im,[((X-51*S)*2-6,(HY+37*S)*2-8,17),((X+51*S)*2-6,(HY+37*S)*2-8,17)])
    save(put_fly(im,X*2,(HY+14.8*S)*2,31*.85*S*2,**STATES['nose']),'Bug_still_1_nose.png')
def still3():
    q,c,k=surf();c.set_source_rgb(*H('#35142F'));c.paint();c.arc(224,430,300,0,2*math.pi);c.set_source_rgb(.30,.13,.33);c.fill()
    bg,_=arr(q);a,al=sof(SIDE,((.80,.95),(-.80,.95)),0,(0,0))
    fx,fy=X*2,(HY+13.5*S)*2;D=disc((fx,fy-22),132,4);B=beam((fx,fy-22),132,(900,-90))
    sc=bg*(1-al)+a
    g=sc.mean(2,keepdims=True);dark=(sc*.80+g*.20)*(np.array([.46,.40,.62],np.float32))+AMB*.10                     # she stays in the shade, but readable
    lit=sc*np.array([1.05,1.0,.88],np.float32)+SPOT*.05
    im=dark*(1-D)+lit*D
    r=rim(al,13)*al*(1-D);im=im*(1-r*.95)+RIML*r*.95
    o=B*(1-D)*.30;im=im+(SPOT-im)*o
    im=stars(im,[((X-51*S)*2-8,(HY+36*S)*2,24),((X+51*S)*2-8,(HY+36*S)*2,24),(X*2-6,(HY+62*S)*2,16),((X+24*S)*2-14,(HY-62*S)*2,18)])
    save(put_fly(im,fx,fy,31*S*2,shadow=(-9,9),glow=True,**STATES['solo']),'Bug_still_3_solo.png')
def still2():
    x0,y0,z=298.5,331,2.58;CX,SX=262,349;DO.CAMS['two']=((x0,y0,z),'two');R={}
    q,c,k=surf();DO.room(k,'two',machine='ok',throne=False);bg,_=arr(q)
    q,c,k=surf();DO.R.view(c,x0,y0,z)
    R['c']=client(k,CX,478,.52,'ivory')
    P={'lids':(0,0),'pupil':5.4,'look':(0,0),'closed':None,'brows':((-25,-21,5),(-25,-21,5)),'mouth':('grin',13,0,0,0,0)}
    R['s']=sofia(k,SX,478,.56,P,((-1.15,-.35),(-1.15,-.35)),'W1_rest');a,al=arr(q)
    T=lambda p:((270+(p[0]-x0)*z)*2,(480+(p[1]-y0)*z)*2)
    h=T(R['c']['head']);sh=T(R['s']['head']);u=.52*z*2;v=.56*z*2;n=(h[0]+u,h[1]+10*u)
    fl=T((0,398))[1]
    g=np.ones((1920,1080,1),np.float32)*.56;g[int(T((0,405))[1]):]=.64
    ro=bg*g*np.array([.90,.80,1.10],np.float32)+AMB*.10
    for (gx,gw) in((T((CX+5,0))[0],62*u),(T((SX,0))[0],70*v)):                                     # they stand on the floor
        e=soft(lambda m:cv2.ellipse(m,(int(gx),int(T((0,479))[1])),(int(gw),int(9*u)),0,0,360,255,-1,cv2.LINE_AA),2);ro=ro*(1-e*.42)
    ppl=a*np.array([.74,.68,.84],np.float32)+AMB*.07*al
    dark=ro*(1-al)+ppl
    r=rim(al,8)*al;dark=dark*(1-r*.85)+RIML*r*.85
    rad=214*.55*1.03;D=disc((n[0],n[1]-6),rad,4);B=beam((n[0],n[1]-6),rad,(960,-90),20)
    lit=(bg*(1-al)+a)*np.array([1.06,1.01,.90],np.float32)+SPOT*.05
    im=dark*(1-D)+lit*D;o=B*(1-D)*.42;im=im+(SPOT-im)*o
    w=T(R['c']['hands'][1]);im=stars(im,[(w[0]+8*u,w[1]-20*u,14),(sh[0]-52*v,sh[1]+36*v,13),(sh[0]+50*v,sh[1]+36*v,13)])
    save(put_fly(im,n[0],n[1],29*1.35*u,shadow=(-4,5),glow=True,**STATES['looks']),'Bug_still_2_client.png')
if __name__=='__main__':
    still1();still2();still3()
    o=Image.new('RGB',(1860,1140),'white')
    for i,n in enumerate(('1_nose','2_client','3_solo')):
        x=Image.open(O+f'Bug_still_{n}.png');o.paste(x.resize((520,924),3),(i*530,0));o.paste(x.resize((270,480),3).crop((0,60,270,430)),(1590,i*380))
    o.save(O+'chk.png')
