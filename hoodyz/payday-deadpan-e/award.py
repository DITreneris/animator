"""r4: the Employee of the Month frame (replaces the payday coin gag).

The frame hangs on the basement wall. MY AI plucks it off the hook on its way down,
puts it in Hoody's waiting palm, then takes the payday coin off the tray for itself.
After Hoody's look to us MY AI takes the frame back and hangs it up again on the way
up: the same frame every month.

All positions are in the film's scene plane. FW x FH is the frame; GRIP is where
MY AI's hand holds it (the middle of its right edge).
"""
from motion import *
import rig as R
from draw import box,dot,col,I

FW,FH=164,204
GRIP=(FW/2-4,0)                 # MY AI's hand on the right edge
HOOK=(342,1255)                 # centre of the hung frame (wall left of the shaft)
PICK=503                        # cue at which MY AI's hand meets the hung frame
HANDOVER=(426,1342)             # MY AI's hand as the frame settles in Hoody's palm
GIVE=(529,536)                  # settle, let go
COIN=(545,549,557)              # hand at the tray, grip and lift, coin at the chest
TAKE=(590,596,606)              # back to the frame, grip, carried to the robot's side
CARRY=(-128,-118)               # carried frame: MY AI's hand relative to its feet
PALM_OFF=(34,-110)              # frame centre relative to Hoody's working hand

def palm_centre(fb):
    h=working_hand(fb)
    return h[0]+PALM_OFF[0],h[1]+PALM_OFF[1]
def grip_of(centre):return centre[0]+GRIP[0],centre[1]+GRIP[1]
HOOK_GRIP=grip_of(HOOK)

def hand(fa,fb=None):
    """MY AI's left hand while it handles the frame or the coin, else None."""
    fb=fa if fb is None else fb
    x,y=bot(fa)
    if PICK-6<=fa<PICK:
        rest=(x-86,y-44)
        return xy(rest,HOOK_GRIP,ramp(fa,PICK-6,PICK))
    if PICK<=fa<GIVE[1]:
        rel=(HOOK_GRIP[0]-bot(PICK)[0],HOOK_GRIP[1]-bot(PICK)[1])
        ride=(x+rel[0],y+rel[1])
        return xy(ride,HANDOVER,ramp(fa,PICK+2,GIVE[0]))
    if GIVE[1]<=fa<=COIN[2]:
        # the hand closes round the coin from below-left, the grip the post (POST) starts from
        tray=(497-40,1489+20)
        if fa<COIN[0]:return xy(HANDOVER,tray,ramp(fa,GIVE[1],COIN[0]))
        if fa<COIN[1]:return tray
        cx,cy=last_coin(fa)
        return cx-40,cy+20
    if TAKE[0]-4<=fa<TAKE[2]+1:
        g=grip_of(palm_centre(TAKE[1]))
        if fa<TAKE[1]:return xy((510,1476),g,ramp(fa,TAKE[0]-4,TAKE[1]))
        return xy(g,(x+CARRY[0],y+CARRY[1]),ramp(fa,TAKE[1]+1,TAKE[2]))
    if fa>=TAKE[2]:return x+CARRY[0],y+CARRY[1]
    return None

def where(fa,fb=None):
    """(centre, angle, state): state 'wall', 'robot' or 'palm'."""
    fb=fa if fb is None else fb
    if fa<PICK:return HOOK,0.,'wall'
    if fa<GIVE[1]:
        h=hand(fa,fb);swing=.10*sin((fa-PICK)*.9)*(1-ramp(fa,PICK,PICK+9))
        settle=ramp(fa,GIVE[0],GIVE[1])
        c=(h[0]-GRIP[0],h[1]-GRIP[1])
        return xy(c,palm_centre(fb),settle),swing-.06*settle,'robot' if settle<1 else 'palm'
    if fa<=TAKE[1]:return palm_centre(min(fb,TAKE[1])),-.06,'palm'
    h=hand(fa,fb)
    return (h[0]-GRIP[0],h[1]-GRIP[1]),-.06*(1-ramp(fa,TAKE[1],TAKE[2])),'robot'

def portrait(c):
    # A headshot: the same Hoody, office-photo smile, plain blue backdrop.
    box(c,-58,40,116,60,R.K.NAVY,28,3)
    R.K.hoodyz_head(c,0,-14,.47,era='young',expr='payday',gaze=0)
    c.save();c.translate(0,-14);c.scale(.47,.47)
    for q in (-1,1):R.K.eye_open(c,q,0)
    c.move_to(-22,60);c.curve_to(-10,76,10,76,22,60)
    c.set_source_rgb(*col(I)[:3]);c.set_line_width(6.5);c.set_line_cap(1);c.stroke()
    c.restore()

def draw(c,centre,ang=0.):
    x,y=centre
    c.save();c.translate(x,y);c.rotate(ang)
    box(c,-FW/2,-FH/2,FW,FH,'F4F1E6',5,4)                 # thin dark edge, white card
    box(c,-FW/2+6,-FH/2+6,FW-12,40,'1E5AA8',3,0)          # corporate blue band
    c.select_font_face('DejaVu Sans',0,1);c.set_font_size(24)
    t='EMPLOYEE';e=c.text_extents(t)
    c.set_source_rgb(1,1,1);c.move_to(-e.width/2-e.x_bearing,-FH/2+37);c.show_text(t)
    px,py,ps=-62,-FH/2+52,124
    box(c,px,py,ps,ps,'BFD3E6',3,3)
    c.save();c.rectangle(px+2,py+2,ps-4,ps-4);c.clip();c.translate(0,py+ps/2+6);portrait(c);c.restore()
    c.rectangle(px,py,ps,ps);c.set_source_rgb(*col(I)[:3]);c.set_line_width(3);c.stroke()
    # "#1" rosette over the photo's corner
    rx,ry=px+ps-6,py+ps-8
    for a in (-.5,.5):
        c.save();c.translate(rx,ry);c.rotate(a);box(c,-7,0,14,30,'C8362E',2,3);c.restore()
    dot(c,rx,ry,22,'F2B51E',3.5)
    c.select_font_face('DejaVu Sans',0,1);c.set_font_size(19)
    e=c.text_extents('#1');c.set_source_rgb(*col('3A2A06')[:3])
    c.move_to(rx-e.width/2-e.x_bearing,ry+e.height/2);c.show_text('#1')
    c.restore()

def nail(c):
    dot(c,HOOK[0],HOOK[1]-FH/2-16,5,'6B7280',2.5)
    c.save();c.set_source_rgb(*col(I)[:3]);c.set_line_width(2.5)
    c.move_to(HOOK[0]-36,HOOK[1]-FH/2+4);c.line_to(HOOK[0],HOOK[1]-FH/2-16);c.line_to(HOOK[0]+36,HOOK[1]-FH/2+4);c.stroke();c.restore()

def thumb(c,fb):
    # Hoody's thumb over the front of the frame's bottom edge (TUCK rule: thumb in front).
    h=working_hand(fb)
    # Palm up under the frame; the four fingertips curl up over the front of its bottom edge.
    y0=h[1]+PALM_OFF[1]+FH/2
    c.save();c.translate(h[0],y0)
    box(c,-20,-15,44,22,R.K.SKIN,9,3.8)
    c.set_source_rgb(*col(I)[:3]);c.set_line_width(2.6)
    for x in (-9,2,13):c.move_to(x,-15);c.line_to(x,-6);c.stroke()
    c.restore()
