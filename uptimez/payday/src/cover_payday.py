"""PAYDAY covers, drawn with the film's own figures through a cover camera, never a film frame (rules-covers 1.6, 1.8, 1.9).
One dressing for all: a plain lit wall behind a gold Lilita One title, Tomas's UPTIMEZ letters once and small.
  teamwork  Father sips over a full bag, Don breaks his back under him     (version A, the whole building)
  working   Don, sooty and proud, with his own mourning portrait           (version B, the cameras)
  ew        Sofia looks at Don                                             (a spare)
python3 cover_payday.py [names]  -> ../covers"""
import sys;WHICH=sys.argv[1:] or ['teamwork','working','ew'];sys.argv=['x']
import film as F,cairo,cv2,numpy as np,math
import payday_paths as PTH,motion_test3 as MT,floors4 as Q,raides as RD
from world import Ctx,rect,fill,INK,FLOOR,SH0,SH1
W,H=1080,1920;OUT=PTH.ROOT+'/covers';FL=FLOOR[2]
none=lambda*a,**k:None
if 'Lilita One' not in __import__('subprocess').run(['fc-list'],capture_output=True,text=True).stdout:sys.exit('install fonts/LilitaOne-Regular.ttf first (cp to ~/.fonts, fc-cache -f)')
WORD=cv2.imread(PTH.UZ+'/bloopers/letters/word_h.png',-1)
def stage(top=(.985,.90,.74),low=(.86,.72,.53),cy=900):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(s);g=cairo.RadialGradient(540,cy,120,540,cy,1250);g.add_color_stop_rgb(0,*top);g.add_color_stop_rgb(1,*low);c.set_source(g);c.paint();return s,c
def floor(c,y,col=(.45,.36,.30)):
    c.set_source_rgb(*col);c.rectangle(0,y,W,H-y);c.fill();c.set_source_rgb(*INK);c.set_line_width(7);c.move_to(0,y);c.line_to(W,y);c.stroke()
class cam:
    """units (ux, uy) land on the pixel (px, py), z px a unit; the lift's car can be left out"""
    def __init__(s,c,z,ux,uy,px,py,car=False,clip=None):s.c=c;s.a=(z,ux,uy,px,py);s.car=car;s.clip=clip
    def __enter__(s):
        z,ux,uy,px,py=s.a;c=s.c;c.save()
        if s.clip:c.rectangle(*s.clip);c.clip()
        c.translate(px,py);c.scale(z,z);c.translate(-ux,-uy);s.k=(F.lift,MT.lift,F.ew_bubble,F.doorway)
        if not s.car:F.lift=MT.lift=none
        F.ew_bubble=none;return c
    def __exit__(s,*a):F.lift,MT.lift,F.ew_bubble,F.doorway=s.k;s.c.restore()
def text(c,t,y,size,col=(.99,.80,.25),lw=24):
    c.select_font_face('Lilita One',0,0);c.set_font_size(size);e=c.text_extents(t);c.new_path();c.move_to(540-e.x_bearing-e.width/2,y);c.text_path(t);c.set_line_join(1);c.set_source_rgb(.13,.07,.07);c.set_line_width(lw);c.stroke_preserve();c.set_source_rgb(*col);c.fill()
def done(s,name,lines,size,y=470,brand=252):
    c=cairo.Context(s)
    for i,l in enumerate(lines):text(c,l,y+i*size*.90,size)
    s.flush();im=np.ndarray((H,W,4),np.uint8,s.get_data())[...,:3].copy();w=280;q=cv2.resize(WORD,(w,round(WORD.shape[0]*w/WORD.shape[1])),interpolation=cv2.INTER_AREA).astype(np.float32);x=540-w//2;a=q[...,3:]/255;R=im[brand:brand+q.shape[0],x:x+w];R[:]=(R*(1-a)+q[...,:3]*a).astype(np.uint8)
    cv2.imwrite(f'{OUT}/cover_payday_{name}.png',im);return im
def working():
    s,c=stage(cy=1150);z=2.45;fy=1965
    with cam(c,z,381,FL,540,fy) as c_:
        t=F.PROUD+.35;F.TNOW[0]=t;F.don5(c_,t);c_.save();c_.translate(-32,0);F.robot5(c_,t);c_.restore();F.held(c_,t)
    return done(s,'working',['STILL','WORKING.'],178)
def ew():
    s,c=stage(cy=1150);z=2.34;fy=1930
    with cam(c,z,366,FL,540,fy) as c_:
        t=F.EW+.45;F.TNOW[0]=t;F.don5(c_,t);F.sof_full(c_,'ew',462,FL,.115)
    return done(s,'ew',['EW.'],330,y=590)
def teamwork():
    s,c=stage(cy=900);z=1.68;ym=1262
    with cam(c,z,392,FLOOR[0],540,ym,clip=(0,0,W,ym)) as c_:                                  # upstairs
        F.WO.S8.chair(Ctx(c_,0),F.WO.PX,FLOOR[0]-400,1.0,'D');t=F.D[1]+.12;F.TNOW[0]=t;F.father5(c_,t);F.robot5(c_,t)
    g=cairo.LinearGradient(0,ym,0,H);g.add_color_stop_rgb(0,.33,.41,.50);g.add_color_stop_rgb(1,.42,.52,.62);c.set_source(g);c.rectangle(0,ym,W,H-ym);c.fill()
    with cam(c,1.9,318,FL,540,2196,clip=(0,ym,W,H-ym)) as c_:                                   # downstairs
        t=3.55;F.TNOW[0]=t;F.don5(c_,t)
    c.set_source_rgb(.33,.29,.27);c.rectangle(-9,ym-4,W+18,40);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    return done(s,'teamwork',['TEAMWORK.'],170,y=470)
def checks(ims):
    n=len(ims);S=np.full((900,n*620+20,3),255,np.uint8)
    for i,(nm,im) in enumerate(ims):
        x=20+i*620;S[20:660,x:x+360]=cv2.resize(im,(360,640),interpolation=cv2.INTER_AREA);S[20:233,x+380:x+500]=cv2.resize(im,(120,213),interpolation=cv2.INTER_AREA);S[260:540,x+380:x+590]=cv2.resize(im[240:1680],(210,280),interpolation=cv2.INTER_AREA)
        b=cv2.resize(im,(360,640),interpolation=cv2.INTER_AREA);b[:60]=b[:60]//2;b[540:]=b[540:]//2;b[300:540,310:]=b[300:540,310:]//2;S[560:880,x+380:x+560]=cv2.resize(b,(180,320),interpolation=cv2.INTER_AREA);cv2.putText(S,nm,(x,700),0,.8,(0,0,0),2)
    cv2.imwrite(OUT+'/cover_payday_checks.png',S)
if __name__=='__main__':checks([(n,globals()[n]()) for n in WHICH])
