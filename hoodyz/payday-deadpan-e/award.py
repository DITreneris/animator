"""r4: the Employee of the Month frame. MY AI is a vending machine.

The coin goes into MY AI's chest (the post, POST). During the reaction beat the frame
slides out of the side of its chest, like a card out of a machine, and MY AI puts it in
Hoody's empty palm. Thumb up, his look to us. Then Hoody hangs it on a nail beside him
(ta-dam) and goes back to the crank, and while the building resets the frame slowly melts
away. Nothing of it shows before the post, nothing is left at the wrap.

Clocks: the dispense runs in the first DISPENSE steps k of the react block
(loopback.react_frame); the take-back runs on the basement cue 589..606.
"""
from motion import *
import rig as R
from draw import box,dot,col,I

FW,FH=164,204
SLOT_X=522                      # the slit on the left of MY AI's chest the frame comes out of
OUT=(SLOT_X-FW/2-4,1452)        # frame centre once it is all the way out
GRIP=(FW/2-4,43)                # MY AI's hand on the frame's right edge, lower third
PALM_OFF=(34,-110)              # frame centre relative to Hoody's open hand
DISPENSE=30                     # steps of the react block used for the frame
SLIDE=(0,9); GRAB=(7,10); GIVE=(10,22); LET=(22,25); BACK=(25,30)
HANG=(589,593,596)              # lift to the nail, hooked, let go (basement cue)
HUNG=(374,1270)                 # centre of the hung frame
MELT=(8,70)                     # reset steps over which it melts away

def palm_centre(f):
    h=working_hand(f)
    return h[0]+PALM_OFF[0],h[1]+PALM_OFF[1]
def grip_of(c):return c[0]+GRIP[0],c[1]+GRIP[1]
def rest_hand():return (510,1476)          # MY AI's left hand after the post (motion.claw keys)
def inside():return (SLOT_X+FW/2+4,OUT[1])

def dispense(k):
    """(frame centre, clipped at the slit?, MY AI's left hand) at react step k."""
    u=ramp(k,*SLIDE)
    centre=xy(inside(),OUT,u*u*(3-2*u))
    hand=xy(rest_hand(),grip_of(OUT),ramp(k,*GRAB))
    if k>=GIVE[0]:
        g=ramp(k,*GIVE);g=g*g*(3-2*g)
        centre=xy(OUT,palm_centre(589),g)
        centre=(centre[0],centre[1]-26*sin(pi*g))      # a small lift over his crank
        hand=grip_of(centre)
    if k>=LET[0]:
        hand=xy(grip_of(palm_centre(589)),(grip_of(palm_centre(589))[0]+30,1460),ramp(k,*LET))
    if k>=BACK[0]:
        hand=xy((grip_of(palm_centre(589))[0]+30,1460),rest_hand(),ramp(k,*BACK))
    return centre,u<1,hand

def hung(f):
    """(frame centre or None, swing angle, held in his hand?) on basement cue f (589..606)."""
    if not HANG[0]<=f<606:return None,0.,False
    if f<HANG[2]:return palm_centre(f),0.,True
    k=f-HANG[2]
    return HUNG,.07*sin(k*1.2)*max(0,1-k/8),False

def nail(c):
    x,y=HUNG[0],HUNG[1]-FH/2
    c.save();c.set_source_rgb(*col(I)[:3]);c.set_line_width(2.5)
    c.move_to(x-34,y+6);c.line_to(x,y-16);c.line_to(x+34,y+6);c.stroke();c.restore()
    dot(c,x,y-16,5,'6B7280',2.5)

PAD_X,PAD_T=FW/2+30,10
_FLAT={}
def _flat(ang):
    """The frame drawn once into a small image (top of the frame at row PAD_T)."""
    import cairo,numpy as np
    key=round(ang,3)
    if key not in _FLAT:
        w,h=int(2*PAD_X),int(FH+PAD_T+20)
        sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);cc=cairo.Context(sf)
        draw(cc,(PAD_X,PAD_T+FH/2),ang);sf.flush()
        _FLAT.clear();_FLAT[key]=np.ndarray((h,w,4),np.uint8,sf.get_data(),0,(sf.get_stride(),4,1)).copy()
    return _FLAT[key]
def _melt_image(u,ang):
    """Smooth wax sag: each row of the flat frame moves down more the lower it is, narrows and
    waves sideways; resampled per row, so there are no seams."""
    import cairo,numpy as np
    src=_flat(ang);h,w,_=src.shape
    sag=.55*u*u
    H=int(h+sag*FH+4)
    out=np.zeros((H,w,4),np.uint8)
    # source row for each output row: y_out = y + sag*FH*k^2 with k=(y-PAD_T)/FH  -> invert numerically
    ys=np.arange(h,dtype=np.float64);k=np.clip((ys-PAD_T)/FH,0,1)
    yo=ys+sag*FH*k*k
    rows=np.interp(np.arange(H),yo,ys,right=-1)
    for r in range(H):
        sr=rows[r]
        if sr<0:continue
        kk=min(1,max(0,(sr-PAD_T)/FH))
        sx=1-.18*u*kk;dx=6*u*np.sin(kk*7+3*u)*kk
        xs=(np.arange(w)-w/2-dx)/sx+w/2
        ok=(xs>=0)&(xs<w-1)
        line=src[int(sr)]
        out[r,ok]=line[xs[ok].astype(int)]
    sf=cairo.ImageSurface.create_for_data(out.data,cairo.FORMAT_ARGB32,w,H,w*4)
    return sf
def melt(c,u,ang=0.):
    """The hung frame melting away, u 0..1: it sags from the nail, runs in drips, fades."""
    if u>=1:return
    # r5: a clear melt, like wax: the lower part sags and narrows, drips run down to the floor,
    # and only in the last third does what is left fade.
    a=1-ramp(u,.62,1)
    x,y=HUNG;top=y-FH/2
    sag=.55*u*u
    img=_melt_image(u,ang)
    c.save();c.set_source_surface(img,x-PAD_X,top-PAD_T);c.paint_with_alpha(a);c.restore()
    c.save()
    bottom=top+FH+sag*FH
    floor=1590
    for dx,t0,r in ((-50,.08,9),(14,.18,8),(48,.30,7),(-16,.42,9),(30,.55,6)):
        v=(u-t0)/.4
        if 0<v<1:
            yy=bottom-6+(floor-bottom)*v*v
            c.set_source_rgba(.96,.94,.89,max(0,1-ramp(u,.7,1)))
            c.save();c.translate(x+dx,yy);c.scale(1,1+1.2*v);c.arc(0,0,r*(1-.4*v),0,2*pi);c.restore();c.fill()
            c.set_source_rgba(.12,.36,.66,.8*max(0,1-ramp(u,.7,1)))     # a blue streak from the band
            c.save();c.translate(x+dx,yy-r);c.arc(0,0,r*.35,0,2*pi);c.restore();c.fill()
    c.restore()

def portrait(c):
    box(c,-58,40,116,60,R.K.NAVY,28,3)
    R.K.hoodyz_head(c,0,-14,.47,era='young',expr='payday',gaze=0)
    c.save();c.translate(0,-14);c.scale(.47,.47)
    for q in (-1,1):R.K.eye_open(c,q,0)
    c.move_to(-22,60);c.curve_to(-10,76,10,76,22,60)
    c.set_source_rgb(*col(I)[:3]);c.set_line_width(6.5);c.set_line_cap(1);c.stroke()
    c.restore()

def draw(c,centre,ang=0.,clip=False):
    x,y=centre
    c.save()
    if clip:
        c.rectangle(-50,0,SLOT_X+50,1920);c.clip()          # the part still inside MY AI
    c.translate(x,y);c.rotate(ang)
    box(c,-FW/2,-FH/2,FW,FH,'F4F1E6',5,4)
    box(c,-FW/2+6,-FH/2+6,FW-12,40,'1E5AA8',3,0)
    c.select_font_face('DejaVu Sans',0,1);c.set_font_size(24)
    t='EMPLOYEE';e=c.text_extents(t)
    c.set_source_rgb(1,1,1);c.move_to(-e.width/2-e.x_bearing,-FH/2+37);c.show_text(t)
    px,py,ps=-62,-FH/2+52,124
    box(c,px,py,ps,ps,'BFD3E6',3,3)
    c.save();c.rectangle(px+2,py+2,ps-4,ps-4);c.clip();c.translate(0,py+ps/2+6);portrait(c);c.restore()
    c.rectangle(px,py,ps,ps);c.set_source_rgb(*col(I)[:3]);c.set_line_width(3);c.stroke()
    rx,ry=px+ps-6,py+ps-8
    for a in (-.5,.5):
        c.save();c.translate(rx,ry);c.rotate(a);box(c,-7,0,14,30,'C8362E',2,3);c.restore()
    dot(c,rx,ry,22,'F2B51E',3.5)
    c.select_font_face('DejaVu Sans',0,1);c.set_font_size(19)
    e=c.text_extents('#1');c.set_source_rgb(*col('3A2A06')[:3])
    c.move_to(rx-e.width/2-e.x_bearing,ry+e.height/2);c.show_text('#1')
    c.restore()

def slit(c,open_):
    # the dispenser slit on the left of the chest, only while the frame passes through it
    if open_<=0:return
    h=96*open_                                  # r5: chest height only
    box(c,SLOT_X-5,OUT[1]-12-h/2,10,h,'18293A',5,3)

def fingers(c,f):
    # Hoody's fingertips curl up over the front of the frame's bottom edge (TUCK rule).
    h=working_hand(f)
    y0=h[1]+PALM_OFF[1]+FH/2
    c.save();c.translate(h[0],y0)
    box(c,-20,-15,44,22,R.K.SKIN,9,3.8)
    c.set_source_rgb(*col(I)[:3]);c.set_line_width(2.6)
    for x in (-9,2,13):c.move_to(x,-15);c.line_to(x,-6);c.stroke()
    c.restore()

# r5c: MY AI's chest disc is a window, like a piggy bank's: after the post the coin shows in it
# (a short gold glint as it lands), all through Hoody's frame, and is gone by the time MY AI is
# back at the top.
def coin_window(c,x,y,alpha=1.,glint=0.):
    if alpha<=0:return
    from draw import coin as _coin
    c.save();c.push_group()
    if glint>0:
        c.set_source_rgba(1,.82,.25,.55*glint);c.arc(x,y,24+14*glint,0,2*pi);c.fill()
    dot(c,x,y,23,'BFD3E6',4)                 # the glass
    c.save();c.arc(x,y,21,0,2*pi);c.clip()
    _coin(c,x,y+5,17)                        # the coin lies at the bottom of the window
    c.set_source_rgba(1,1,1,.35);c.move_to(x-14,y-8);c.line_to(x-4,y-17);c.set_line_width(4);c.stroke()   # glass shine
    c.restore()
    c.pop_group_to_source();c.paint_with_alpha(alpha);c.restore()
