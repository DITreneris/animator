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

def melt(c,u,ang=0.):
    """The hung frame melting away, u 0..1: it sags from the nail, runs in drips, fades."""
    if u>=1:return
    a=(1-u)**1.4
    c.save()
    c.push_group()
    x,y=HUNG;top=y-FH/2
    c.translate(x,top);c.scale(1-.06*u,1+.32*u*u);c.translate(-x,-top)
    draw(c,HUNG,ang)
    c.pop_group_to_source();c.paint_with_alpha(a)
    # drips run off the bottom edge
    bottom=top+FH*(1+.32*u*u)
    for i,(dx,t0) in enumerate(((-52,.10),(8,.22),(46,.35),(-18,.5))):
        v=(u-t0)/.45
        if 0<v<1:
            c.save();c.set_source_rgba(.95,.94,.90,a*(1-v))
            c.arc(x+dx,bottom-4+90*v*v,6-3*v,0,2*pi);c.fill()
            c.restore()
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
    h=150*open_
    box(c,SLOT_X-5,OUT[1]-h/2,10,h,'18293A',5,3)

def fingers(c,f):
    # Hoody's fingertips curl up over the front of the frame's bottom edge (TUCK rule).
    h=working_hand(f)
    y0=h[1]+PALM_OFF[1]+FH/2
    c.save();c.translate(h[0],y0)
    box(c,-20,-15,44,22,R.K.SKIN,9,3.8)
    c.set_source_rgb(*col(I)[:3]);c.set_line_width(2.6)
    for x in (-9,2,13):c.move_to(x,-15);c.line_to(x,-6);c.stroke()
    c.restore()
