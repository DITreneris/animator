"""PAYDAY: Tomas's own UPTIMEZ letters (animator uptimez/bloopers/letters/word_h.png) down the lift shaft.
A neon sign behind the lift: the press's break blows it out; on the way down with Sofia each letter lights up over the roof of the car, and the word burns to the end and over the seam."""
import payday_paths as PTH
import cv2,numpy as np,cairo
W=cv2.imread(PTH.UZ+'/bloopers/letters/word_h.png',-1);_,l,s,_=cv2.connectedComponentsWithStats((W[...,3]>60).astype(np.uint8))
ids=sorted([i for i in range(1,len(s)) if s[i][4]>400],key=lambda i:s[i][0]);assert len(ids)==7
KEEP=[];SP=[]
for i in ids:
    x,y,w,h,_=s[i];m=cv2.dilate((l==i).astype(np.uint8),np.ones((5,5),np.uint8));q=(W*m[...,None])[max(0,y-3):y+h+3,max(0,x-3):x+w+3].astype(np.float32);q[...,:3]*=q[...,3:]/255
    q=np.ascontiguousarray(q.astype(np.uint8));KEEP.append(q);SP.append(cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,q.shape[1],q.shape[0]))
STEP=143;Y=[24+STEP*(i+.5) for i in range(7)];SC=[.455]*4+[.415]+[.455]*2;CAR=420      # the roof's height over the car's feet
back=lambda u:0 if u<=0 else 1 if u>=1 else 1+2.9*(u-1)**3+1.9*(u-1)**2
def born(feet,a,b):
    """the moment each letter is clear of the roof on the way down"""
    out=[]
    for y in Y:
        t=a
        while feet(t)-CAR<y+STEP*.44 and t<b:t+=1/240
        out.append(t)
    return out
# ---------------- neon (Tomas 12-23): the sign hangs in the shaft all the time; the break blows it, Sofia's ride lights it letter by letter
CY,GR=(1.,.93,.55),(.45,1.,.35)                                      # halo colours, BGR
def _srf(bgr,a):
    q=np.dstack([np.clip(bgr*a[...,None],0,1),a]);q=np.ascontiguousarray((q*255).astype(np.uint8));KEEP.append(q);return cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,q.shape[1],q.shape[0])
PAD=150;LIT=[];DARK=[];HALO=[]
for i in range(7):
    q=KEEP[i].astype(np.float32)/255;a=q[...,3];col=q[...,:3]/np.maximum(a,1e-3)[...,None];lum=col.mean(2)
    tube=np.clip((col.min(2)-.45)/.3,0,1);tube=cv2.GaussianBlur(tube,(0,0),.8);z=i==6;h=np.float32(GR if z else CY)
    ink=np.clip((.13-lum)/.05,0,1)*(1-tube)*(1 if z else 0)
    fill=(np.float32((.30,.80,.22)) if z else np.float32((.42,.27,.13)))*np.ones_like(col)
    core=np.float32((.97,1.,.97))
    lit=fill*(1-tube[...,None])+core*tube[...,None]
    inner=cv2.GaussianBlur(tube,(0,0),9)[...,None];lit=np.clip(lit+h*inner*(.55)*(1-tube[...,None]),0,1)
    LIT.append(_srf(lit,a))
    off=(np.float32((.20,.30,.17)) if z else np.float32((.21,.17,.15)))*(1-tube[...,None])+np.float32((.50,.47,.45))*tube[...,None];DARK.append(_srf(off,a))
    m=cv2.copyMakeBorder(tube*a,PAD,PAD,PAD,PAD,cv2.BORDER_CONSTANT);g=np.clip(.95*cv2.GaussianBlur(m,(0,0),12)+1.25*cv2.GaussianBlur(m,(0,0),42),0,1)
    HALO.append(_srf(np.ones(g.shape+(3,),np.float32)*h,g))
def level(i,t,B,blow):
    """0 dark .. 1 lit; the blow: a surge, out, one last weak blink; the light-up: a flash, a gap, then on"""
    if blow<=t<B[i]:
        u=t-blow-.035*(6-i)
        return 1.25 if u<.05 else .10 if u<.13 else .55 if u<.18 else .55*np.exp(-(u-.18)/.07) if u<.6 else 0
    if t>=B[i]:
        u=t-B[i]
        if u<.30:return .85 if u<.045 else .12 if u<.115 else .7 if u<.16 else .35 if u<.20 else min(1.18,.35+(u-.20)/.10*.83)
        if u<.6:return 1+.18*np.exp(-(u-.30)/.09)
    return 1.
def draw(c,t,B,blow,roof,x=534):
    c.save();c.rectangle(436,-400,196,2200);c.clip()
    for i in range(7):
        L=level(i,t,B,blow);W_,H_=DARK[i].get_width(),DARK[i].get_height()
        c.save();c.translate(x,Y[i]);c.scale(SC[i],SC[i])
        def lay(S,p,al,op=None):
            if al<=.004:return
            c.save();c.set_source_surface(S,-W_/2-p,-H_/2-p);c.get_source().set_filter(cairo.FILTER_BEST)
            if op is not None:c.set_operator(op)
            c.paint_with_alpha(min(1,al));c.restore()
        lay(HALO[i],PAD,.62*L,cairo.OPERATOR_SCREEN);lay(DARK[i],0,1);lay(LIT[i],0,L);lay(HALO[i],PAD,.16*L,cairo.OPERATOR_SCREEN)
        c.restore()
    c.restore()
