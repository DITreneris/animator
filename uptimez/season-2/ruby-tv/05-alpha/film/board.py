"""Ruby TV: How to Raise an Alpha. the frame the film is drawn on: screen, LIVE, studio, Mom, Ruby."""
import sys, os, math, subprocess, cv2, numpy as np, cairo
P_=os.path.dirname(os.path.abspath(__file__))+"/"; S2=os.path.abspath(P_+"../../..")+"/"; A=os.path.abspath(S2+"..")+"/"
sys.path.insert(0,S2+"characters"); os.environ.setdefault("UPTIMEZ_CANON","/home/claude/uptimez")
import mom_s2 as M
W,H=1080,1920; INK=(.14,.09,.08); GOLD=(.93,.76,.40)
HEAD=cv2.imread(S2+"runway/e01_wipe_key_gemini_v1.png")[:241]
WALL=cv2.imread(S2+"characters/ruby_library/ruby_R11.png")
def ink(im,fn):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); fn(c); q=np.ndarray((H,W,4),np.uint8,s.get_data()).astype(np.float32); a=q[...,3:]/255; return (im*(1-a)+q[...,:3]).clip(0,255).astype(np.uint8)
def text(c,s,x,y,z,col=(1,1,1),line=0,face="Lilita One"):
    c.select_font_face(face,0,1 if face=="Inter" else 0); c.set_font_size(z); e=c.text_extents(s); c.move_to(x-e.width/2-e.x_bearing,y); c.text_path(s)
    if line: c.set_source_rgb(*INK); c.set_line_width(line); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
def studio():
    s=WALL[:1920,780:1078]; r=np.hstack([s[:,::-1],s,s[:,::-1],s])[:,:W].copy(); y=1080                    # wall and city; the table is below y 1080
    r[y:]=np.repeat(r[y-4:y-3],H-y,0); r[1700:]=(24,9,118); r=cv2.warpAffine(r,np.float32([[1,0,0],[0,1,150]]),(W,H),borderMode=cv2.BORDER_REPLICATE); r[:241]=HEAD; return r
def put(im,r,k,cx,top):
    r=cv2.resize(r,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); x,y=int(cx-r.shape[1]/2),int(top); o=im.copy(); x0,y0,x1,y1=max(x,0),max(y,0),min(x+r.shape[1],W),min(y+r.shape[0],H); q=r[y0-y:y1-y,x0-x:x1-x]; a=q[...,3:]/255.; o[y0:y1,x0:x1]=(o[y0:y1,x0:x1]*(1-a)+q[...,:3]*a).astype(np.uint8); return o
SX,SY,SW,SH=66,276,948,592
def screen(im,pic,box):
    x,y,w=box; h=int(w*SH/SW); p=pic[y:y+h,x:x+w]; assert p.shape[:2]==(h,w),(p.shape,h,w); im=im.copy(); im[SY:SY+SH,SX:SX+SW]=cv2.resize(p,(SW,SH),interpolation=cv2.INTER_AREA)
    def f(c):
        for lw,col in ((24,INK),(14,GOLD)): c.rectangle(SX-3,SY-3,SW+6,SH+6); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    return ink(im,f)
def live(im,x=40,y=914):
    def f(c): c.rectangle(x,y,150,62); c.set_source_rgb(.83,.10,.14); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); text(c,"LIVE",x+75,y+46,42)
    return ink(im,f)
def cap(im,who,s,y=1345):
    def f(c):
        c.select_font_face("Lilita One",0,0); z=58
        while True:
            c.set_font_size(z); w=c.text_extents(s).width+64
            if w<960: break
            z-=2
        c.rectangle(540-w/2,y,w,94); c.set_source_rgba(.07,.05,.08,.86); c.fill(); text(c,s,540,y+67,z,(1.,.86,.45) if who=="mom" else (1,1,1))
    return ink(im,f)
_c={}
def mom(pose,b,e,m):
    k=(pose,b,e,m)
    if k not in _c: _c[k]=M.build(*k)
    return _c[k]
def headbox(pose):                                         # the face's centre and the size of a library cell on this sheet
    a,b,x,y=M.POSES[pose][1]; q=M.turn(pose)@np.float32([384,430,1]); return q[0],q[1],math.hypot(a,b)
def momcu(im,pose,b,e,m,cy=1130,size=.70,cx=540):
    fx,fy,s=headbox(pose); r=mom(pose,b,e,m); k=size/s; return put(im,r,k,cx+(r.shape[1]/2-fx)*k,cy-fy*k)
DON=cv2.imread(S2+"runway/e02-gags/29-3_kept.png"); st=studio()
def tags(c):
    for i,(s,col) in enumerate((("EX-CEO",(.24,.34,.55)),("DECEASED",(.78,.10,.16)),("RISEN",(.86,.62,.12)),("LADIES' MAN",(.75,.20,.42)))):
        y=330+i*132; c.rectangle(590,y,400,108); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); text(c,s,790,y+76,62)
sys.path.insert(0,S2+"runway/reusable/ruby-mic")
from ruby_mic import Rig
R=Rig()
def strap(im,name,job,y=1740):
    def f(c):
        c.rectangle(-10,y,1100,400); c.set_source_rgb(.55,.05,.11); c.fill(); c.rectangle(-10,y,1100,12); c.set_source_rgb(*GOLD); c.fill()
        if name: text(c,name,540,y+86,74,line=9); text(c,job,540,y+146,40,(.98,.85,.5))
    return ink(im,f)
def ruby(im,t,k,at,**kw): return R.frame(t,im,k=k,at=at,**kw)
