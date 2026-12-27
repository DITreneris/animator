"""Bug in My Sobriety: covers v1, three concepts (rules-covers 0-2). Drawn with the film's rigs, season 2 title (gold Lilita, ink edge)."""
import paths as PT
import sys;ARG=sys.argv[1:];sys.argv=['x']
import math,random,cairo,cv2,numpy as np
import filmhd4 as A,stills3 as S3,kit3
from kit3 import don,pam,lay
from PIL import Image
M=A.M;PR=M.PR;H=M.H;V=A.V;OUT=PT.W
GOLD=(.99,.80,.25);INK=(.13,.07,.07)
FF=cairo.ToyFontFace('Lilita One')
def text(im,rows):                                      # (text,size,baseline y,colour)
    def f(c):
        c.set_font_face(FF);c.set_line_join(1)
        for t,sz,y,col in rows:
            c.set_font_size(sz);e=c.text_extents(t);c.move_to(540-e.x_advance/2,y);c.text_path(t);c.set_source_rgb(*INK);c.set_line_width(26);c.stroke_preserve();c.set_source_rgb(*col);c.fill()
    return M.cdraw(im,f)
def rays(c0,c1,at,n=18,rot=.05):
    im=np.ones((1920,1080,3),np.float32)*np.array(H(c0),np.float32)
    def f(c):
        c.translate(*at)
        for i in range(n):a=rot+i*2*math.pi/n;w=math.pi/n/1.0*.5;c.move_to(0,0);c.line_to(2600*math.cos(a-w),2600*math.sin(a-w));c.line_to(2600*math.cos(a+w),2600*math.sin(a+w));c.close_path();c.set_source_rgb(*H(c1));c.fill()
    return M.cdraw(im,f)
def sof(P,lk,s,x,y):
    S3.S,S3.X,S3.HY=s,x,y;a,al=S3.sof(P,lk,0,(3,-4));return A.glam(np.dstack([a,al]).astype(np.float32),s/3.45)
def halo(im,at,r,col,k):
    g=np.clip(1-np.hypot(M.film.XX-at[0],M.film.YY-at[1])/r,0,1)[...,None]**1.4*k;return im*(1-g)+np.array(col,np.float32)*g
def fly(im,x,y,w,**k):return M.cdraw(im,lambda c:A._fly(c,x,y,w,glow=True,**k))
def shade_top(im):                                      # calmer wall behind the title
    g=np.clip((640-M.film.YY)/420,0,1)[...,None]*.42;return im*(1-g)
COLD=dict(S3.SIDE)
def cA():
    im=rays('#8E1F50','#A52A60',(500,1130));im=halo(im,(470,1130),760,(1.,.55,.45),.35);im=shade_top(im)
    P=dict(S3.SING,lids=(0,0),pupil=5.4,brows=((-27,-25,2),(-27,-25,2)),mouth=('line',7,0,0,0,0))
    l=sof(P,((1.1,.30),(-1.1,.30)),4.35,244,562);im=M.over(im,l);y=(562+14.8*4.35)*2
    im=fly(im,488,y+16,285,lid=.40,wing_a=-1.0,arm='lift',look=(0,.1));return text(im,[('NEW DIVA.',192,425,GOLD)])
def cB():
    bg=rays('#2A1238','#341847',(560,1200));P=dict(COLD,lids=(.26,.26),pupil=5.2,brows=((-15,-23,1),(-23,-15,1)),mouth=('line',9,0,0,-1.6,0))
    l=sof(P,((.95,.95),(.95,.95)),3.35,196,528);a=l[...,3:];sc=M.over(bg,l);dk=sc*V(.70,.58,.86)+M.AMB*.10;r=np.clip(a[...,0]-A.sh(a[...,0],-11,5),0,1)[...,None]*a;hm=A.soft(cv2.dilate(A.hairm(l),np.ones((31,31))),3);dk=dk*(1-r)+(A.GOLD*hm+A.COOL*(1-hm))*r
    p=(790,1425);D=M.ell((p[0]/2,p[1]/2),146,3);lit=np.ones_like(bg)*V(.98,.86,.58);im=dk*(1-D)+lit*D;b=M.film.beam(p,290,(1040,-120),w0=22)*(1-D)*.55;im=im+(M.SPOT-im)*b
    im=halo(im,p,620,(1.,.85,.5),.0) if 0 else im
    im=fly(im,p[0],p[1]+10,450,**dict(M.STATES['high'],mouth=14,arm='wide',wing_a=-1.0,tilt=-.08));return text(im,[('SCENE',146,372,(1,1,1)),('STEALER.',182,540,GOLD)])
def cC():
    im=rays('#A3264F','#BC3A60',(560,1000));im=shade_top(im)
    d,k=don('angry');im=M.over(im,M.lift(cv2.warpAffine(d[:2566],np.float32([[.68,0,395-720*.68],[0,.68,2040-2576*.68]]),(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE),1))
    kit3.TURN=.3;p,_=pam('up');im=M.over(im,M.lift(lay(p,.60,725,2576,795,2190),110));im=fly(im,400,850,330,**M.STATES['judges']);return text(im,[('HOLD STILL.',178,415,GOLD)])
if __name__=='__main__':
    for n in ARG or 'ABC':
        im=np.clip({'A':cA,'B':cB,'C':cC}[n](),0,1);Image.fromarray((im*255+.5).astype(np.uint8)).save(OUT+f'Bug_virselis_{n}_v1.png')
