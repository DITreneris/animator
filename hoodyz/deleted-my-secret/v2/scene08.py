#!/usr/bin/env python3
"""The second cuddle. Episode frames 366 through 404, seen from Eva's lens."""
from __future__ import annotations

import math
import sys
from pathlib import Path
from functools import lru_cache

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
ART = HERE.parent / "out" / "secret_photo.png"
OUT = HERE / "out"
sys.path[:0] = [str(HERE)]
from cairo_compat import install
cairo = install(HERE / "fonts.conf")
src = REPO / "hoodyz" / "perfect-date"
sys.path[:0] = [str(src), str(src / "characters")]
import kit as K
import chars as Series
import myai as Robot
import eva as Eva

W, H, FPS = 1080, 1920, 30
IN, SMILE, CLICK, END = 366, 375, 381, 404
COUNT = END - IN + 1
# The gallery still is a 68:38 crop of this 9:16 frame, fitted at 1.18.
PHOTO_SX = 1.18
PHOTO_SY = PHOTO_SX * 68 * W / (38 * H)
FAR_UPPER, FAR_FORE = 312, 301
NEAR_UPPER, NEAR_FORE = 339, 340
NAVY, WHITE, INK = K.NAVY, K.WHITE, K.INK
# sheepish is already the open worried face. bliss is the shut grin from faces_lib.
# almost and resisting belong to this shot. Register them only if a film has not.
if "bliss" not in K.FACES:
    K.FACES["bliss"] = ("shut", ("raised", "raised"), "grin")
if "almost" not in K.FACES:
    K.FACES["almost"] = ("shut", ("raised", "raised"), "smirk")
if "resisting" not in K.FACES:
    K.FACES["resisting"] = ("half", ("worried", "worried"), "wobble")
if "sleeve" not in Robot.POSES:
    Robot.POSES["sleeve"] = (10, -139)   # elbow one degree inside the -140 limit

_draw_eyes = Robot.eyes
def _eyes(c, mode, look=(0, 0)):
    if mode == "off":
        return
    return _draw_eyes(c, mode, look)
Robot.eyes = _eyes

# Screen boxes recorded by draw(), for the safe-zone sheet. Not a second scene.
ZONES = []

def ease(f,a,b):
    return K.ss((f-a)/(b-a))

def surf(w=W,h=H):
    return cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h)

def blob(c,x,y,rx,ry,col,wt=0):
    K.ell(c,x,y,rx,ry)
    K.fs(c,col,wt)

def rounded(c,x,y,w,h,r,col,wt=0):
    K.rr(c,x,y,w,h,r)
    K.fs(c,col,wt)

def rot(p,a):
    x,y=p
    return (x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a))

def add(p,q):
    return (p[0]+q[0],p[1]+q[1])

def scale(p,k):
    return (p[0]*k,p[1]*k)

def stroke(c,points,color,w):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*points[0])
    for p in points[1:]: c.line_to(*p)
    c.set_source_rgb(*color)
    c.set_line_width(w)
    c.stroke()

def scarf(c,t):
    # The tail of Eva's scarf is a foreground object, closer than the sofa.
    if t<=0: return
    c.save()
    c.translate(-224*(1-t)-24,65*(1-t))
    c.rotate(-.015*(1-t))
    c.move_to(-40,1417)
    c.curve_to(31,1435,58,1502,158,1505)
    c.curve_to(177,1506,190,1521,185,1543)
    c.line_to(169,1626)
    c.curve_to(164,1653,147,1656,126,1649)
    c.curve_to(52,1634,3,1598,-40,1588)
    c.close_path()
    K.fs(c,Eva.SCARF,14)
    for i in range(6):
        x,y=178-4.1*i,1530+20*i
        stroke(c,[(x,y),(x+25-i,y+i*2+10)],INK,15)
        stroke(c,[(x-7,y),(x+25-i,y+i*2+10)],Eva.SCARF,6)
    for x in (132,111):
        stroke(c,[(x,1509),(x-28,1630)],K.hx("97e6ff"),9)
    c.restore()

@lru_cache(None)
def original():
    # Keep the original file immutable. Only the new foreground clue is added.
    src0=cairo.ImageSurface.create_from_png(str(ART))
    s=surf()
    c=cairo.Context(s)
    c.set_source_surface(src0,0,0)
    c.paint()
    c.translate(540,960)
    c.scale(1/PHOTO_SX, 1/PHOTO_SY)
    c.translate(-540,-960)
    scarf(c,1)
    return s

@lru_cache(None)
def rail():
    s=surf()
    c=cairo.Context(s)
    Series.topbar(c,"HIS SECRET")
    return s

@lru_cache(None)
def _pill(label="HIS SECRET"):
    # Same placement as chars.topbar: the pill's right edge stays at x=1020.
    c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 8, 8))
    c.select_font_face("Lilita One")
    c.set_font_size(58)
    w = max(200, c.text_extents(label).width + 96)
    iy = 291
    return (1020 - w, iy - 44, 1020, iy + 44)

def title(c):
    # Series rail at the size chars.topbar draws. Scaling it shrinks the badge with the pill.
    c.set_source_surface(rail(), 0, 0)
    c.paint()
    ZONES.append(("series-bar", 40, 222, 1040, 360))
    ZONES.append(("pill", *_pill()))

def first_photo(c):
    c.save()
    c.translate(540,960)
    c.scale(PHOTO_SX, PHOTO_SY)
    c.set_source_surface(original(),-540,-960)
    c.paint()
    c.restore()
    ZONES.clear()
    title(c)

def room(c):
    # Close angle on the sofa from the existing set. Keep the shot steady.
    g=cairo.LinearGradient(0,0,0,1260)
    g.add_color_stop_rgb(0,*K.hx("d8e8f0"))
    g.add_color_stop_rgb(1,*K.hx("edf3f4"))
    c.set_source(g)
    c.paint()
    rounded(c,-214,943,1550,940,138,K.hx("35495d"),18)
    rounded(c,-153,1013,1428,780,116,K.hx("4b6178"),15)
    rounded(c,-130,1066,580,403,75,K.hx("71859a"),13)
    rounded(c,-80,1496,1230,330,92,K.hx("657f96"),15)
    rounded(c,-123,1705,1350,370,76,K.hx("35495d"),17)

def heart(c,x,y,z):
    c.save()
    c.translate(x,y)
    c.scale(z,z)
    c.move_to(0,11)
    c.curve_to(-3,8,-14,2,-14,-5)
    c.curve_to(-14,-14,-4,-15,0,-9)
    c.curve_to(4,-15,14,-14,14,-5)
    c.curve_to(14,2,3,8,0,11)
    c.close_path()
    K.fs(c,K.hx("f53753"),2.4,WHITE)
    c.restore()

def display(c,mode):
    # All photos are drawn from the single gallery asset. No eyes behind it.
    if mode=="A": ww,hh,r=154,82,33
    else: ww,hh,r=178,112,29
    y=-7.0
    rounded(c,-ww/2-5,y-hh/2-5,ww+10,hh+10,r+5,Robot.VISOR,2)
    c.save()
    K.rr(c,-ww/2,y-hh/2,ww,hh,r)
    c.clip()
    c.translate(0,y)
    k=ww/(885 if mode=="A" else 871)
    c.scale(k,k)
    c.translate(-491,-949)
    c.set_source_surface(original(),0,0)
    c.get_source().set_filter(cairo.FILTER_BEST)
    c.paint()
    c.restore()
    K.rr(c,-ww/2,y-hh/2,ww,hh,r)
    c.set_line_width(2)
    c.set_source_rgb(*K.hx("99e6ff"))
    c.stroke()
    heart(c,ww/2-20,y-hh/2+17,.99)

def sleeve(c,points,diam):
    stroke(c,points,INK,diam+24)
    stroke(c,points,NAVY,diam)

def hand(c,p,r=51):
    blob(c,*p,r,r*.94,K.SKIN,14)

def bend(a,b,l,r,side):
    vx,vy=b[0]-a[0],b[1]-a[1]
    d=math.hypot(vx,vy)
    assert abs(l-r)<d<l+r,(a,b,d)
    proj=(d*d+l*l-r*r)/(2*d)
    alt=side*math.sqrt(l*l-proj*proj)
    return (a[0]+(vx*proj-vy*alt)/d,a[1]+(vy*proj+vx*alt)/d)

def cuddle(c,f,mode):
    f=min(CLICK,f)
    t=ease(f,366,376)
    relax=ease(f,369,375)
    settle=math.sin(math.pi*ease(f,371,381))
    # Describe the pose from the cheek contact. The feet follow the rigid
    # torso about its neck. Both mitts and the LCD are parented to the rig.
    hx,hy=327+5*t,814+48*t+5*settle
    lean=.035+.16*t
    head=(737-31*t,1079-30*t+6*settle)
    angle=-.04+.087*t
    body=angle-math.radians(14.5)
    zs=2.17
    neck=add(head,rot((0,85*zs),angle))
    def point(x,y):
        return add(neck,rot((x*zs,(y-85)*zs),body))
    # Live sitter. Two knees ground the body in the lower crop.
    rounded(c,192,1326,607,400,183,K.hx("273550"),18)
    for x,y,a in [(274,1612,.10),(674,1618,-.13)]:
        c.save()
        c.translate(x,y)
        c.rotate(a)
        rounded(c,-124,-32,259,542,119,K.hx("2b3a55"),17)
        c.restore()
    c.save()
    c.translate(378,1130+6*settle)
    c.rotate(-.08)
    ls,rs=K.hoodie(c,0,0,2.38)
    sh_l,sh_r=c.user_to_device(*ls),c.user_to_device(*rs)
    c.restore()
    far=point(62,202)
    far_elbow=bend(sh_r,far,FAR_UPPER,FAR_FORE,-1)
    sleeve(c,[sh_r,far_elbow,far],102)
    # Protected smile match. sheepish, resisting, almost, then bliss (the photo).
    # Ease the lids in a motion test if it flickers. Do not restage the pose.
    exp=("sheepish" if f<370 else "resisting" if f<372 else
         "almost" if f<375 else "bliss")
    K.hoodyz_head(c,hx,hy,2.13,era="young",expr=exp,rot=lean,gaze=19,
                  blink=False)
    if relax:
        c.save()
        c.translate(hx,hy)
        c.rotate(lean)
        for q in (-1,1):
            K.ell(c,q*137,96,39,20)
            c.set_source_rgba(*K.ROSE,.46*relax)
            c.fill()
        c.restore()
    # MY AI, with the canon shoulder/elbow rig. Forearm on top of the hug.
    foot=point(0,280)
    Robot.myai(c,*foot,zs,eye="off",arms=(None,None),rot=body,tilt=14.5)
    c.save()
    c.translate(*head)
    c.rotate(angle)
    c.scale(zs,zs)
    display(c,mode)
    c.restore()
    # Far hand curves back over the right side, near sleeve supports the body.
    far_cuff=point(86,192)
    sleeve(c,[point(79,142),far_cuff,far],93)
    near=point(-65,187)
    elbow=bend(sh_l,near,NEAR_UPPER,NEAR_FORE,1)
    sleeve(c,[sh_l,elbow,near],108)
    hand(c,near,57)
    c.save()
    c.translate(*neck)
    c.rotate(body)
    c.scale(zs,zs)
    c.translate(0,-85)
    # Solve the two rigid links to the same patch of Hoody's supporting sleeve.
    anchor=add(elbow,(.18*(near[0]-elbow[0]),.18*(near[1]-elbow[1])-48))
    lx,ly=c.device_to_user(*anchor)
    dx,dy=lx+Robot.SHOULDER[0],ly-Robot.SHOULDER[1]
    bendhalf=math.degrees(math.acos(math.hypot(dx,dy)/(2*Robot.L1)))
    pose=(math.degrees(math.atan2(-dx,dy))-bendhalf,2*bendhalf)
    wrist=Robot.arm(c,-1,pose)
    assert math.dist(c.user_to_device(*wrist),anchor)<.01
    Robot.arm(c,1,"sleeve")
    c.restore()
    hand(c,far,52)
    return head,angle

def focus(c,f):
    if f>=CLICK:return
    t=ease(f,366,371)
    col=K.YEL if f>=370 else WHITE
    for q in (-1,1):
        for v in (-1,1):
            x=540+q*(484+11*(1-t))
            y=1106+v*(691+15*(1-t))
            pts=[(x-q*55,y),(x,y),(x,y-v*55)]
            stroke(c,pts,INK,16)
            stroke(c,pts,col,9)
            xs,ys=zip(*pts)
            ZONES.append(("viewfinder", min(xs)-8, min(ys)-8, max(xs)+8, max(ys)+8))

def draw(f,mode="B",graphics=True):
    ZONES.clear()
    s=surf()
    c=cairo.Context(s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    room(c)
    cuddle(c,f,mode)
    scarf(c,ease(f,369,380))
    if graphics:
        focus(c,f)
        title(c)
    return s

if __name__=="__main__":
    import render_test
    render_test.main()
