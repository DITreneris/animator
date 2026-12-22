"""Payday covers (r5c): drawn with the film's own rigs through a cover camera, never a cropped frame.

  A  PAID IN FULL.  Hoody holds the Employee of the Month frame and looks at us; MY AI, thumb up,
                    has his coin in its chest window. (recommended)
  B  FINALLY!       The hope: his face lights up as the frame slides out of MY AI; the coin is
                    already behind MY AI's glass.
  A2 IT TOOK MY PAY.  A after the outside review (20 Dec): the camera 15 % closer, his eyes on
                    the coin in MY AI's chest instead of on us, the title in two sizes. (his pick)
  C  IT GOT PAID.   MY AI in front, thumb up, the coin in its chest; Hoody behind with the frame.

The series bar (ME + MY AI, PAYDAY) is the one brand; the headline never repeats it.
python3 cover_payday.py  ->  cover_payday_A.png, _B.png, _C.png and cover_payday_checks.png
"""
import os, sys, cairo
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from cast import *
import loopback as LB
from draw import background, rail
from rig import K

YEL=(1,.80,.16);WHITE=(1,1,1)
WALL_TOP=1170                 # the basement wall starts under the ceiling beam
def title(c,lines,x,y,rot=-.05,lead=1.02,lw=.11):
    c.save();c.translate(x,y);c.rotate(rot);yy=0
    for i,(s,size,fill) in enumerate(lines):
        if i:yy+=size*lead*.5+lines[i-1][1]*lead*.5
        K.txt(c,s,0,yy,size,fill,lw=size*lw)
    c.restore()

VERSIONS={
    # w on the film's warped clock, camera zoom, the point that stays put, headline
    'A':dict(w=LB.REACT_AT+40,z=1.5,anchor=(0,1315),lines=[('PAID',220,YEL),('IN FULL.',170,WHITE)],tx=540,ty=640),
    'B':dict(w=LB.REACT_AT+12,z=1.5,anchor=(0,1315),lines=[('FINALLY!',210,YEL)],tx=540,ty=720),
    'A2':dict(w=LB.REACT_AT+40,z=1.6,anchor=(6,1330),thumb=(648,1392),lines=[('IT TOOK',150,WHITE),('MY PAY.',215,YEL)],tx=540,ty=560,
              lead=.9,lw=.127,look=(34,12)),
    'C':dict(w=LB.REACT_AT+40,z=2.2,anchor=(505,1590),lines=[('IT GOT',160,WHITE),('PAID.',200,YEL)],tx=540,ty=470),
}
def cover(v):
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1080,1920);c=cairo.Context(sf)
    a=v['anchor'];z=v['z']
    top=a[1]+z*(WALL_TOP-a[1])               # the basement ceiling through the cover camera
    # a plain lit wall above the basement for the title (rules-covers 1.6): the basement wall's own colour
    g=cairo.LinearGradient(0,0,0,top)
    g.add_color_stop_rgb(0,.70,.78,.82);g.add_color_stop_rgb(1,.60,.68,.73)
    c.set_source(g);c.paint()
    c.save();c.rectangle(0,top,1080,1920);c.clip()
    c.translate(*a);c.scale(z,z);c.translate(-a[0],-a[1])
    background(c,False)
    if 'look' in v:
        # his eyes on the coin in MY AI's chest, not on us (cover only; the film is unchanged)
        import cast, motion
        keep=cast.ov;claw0=motion.claw
        cast.ov=lambda name,value,_l=v['look']:_l if name=='hoody_look' else keep(name,value)
        if 'thumb' in v:   # the thumb raised closer to its body, so it fits the closer camera
            motion.claw=lambda f,q,_t=v['thumb']:_t if q==1 else claw0(f,q)
        try:LB.picture_at(c,v['w'])
        finally:cast.ov=keep;motion.claw=claw0
    else:LB.picture_at(c,v['w'])
    c.restore()
    c.set_source_rgb(*[x/255 for x in (37,52,75)]);c.rectangle(0,top-14,1080,16);c.fill()   # the ceiling beam's edge
    rail(c)
    title(c,v['lines'],v['tx'],v['ty'],lead=v.get('lead',1.02),lw=v.get('lw',.11))
    return sf

if __name__=='__main__':
    from PIL import Image,ImageDraw
    outs={}
    for k,v in VERSIONS.items():
        p=os.path.join(HERE,f'cover_payday_{k}.png');cover(v).write_to_png(p);outs[k]=p
    # checks: full size, the feed (120x213) and the profile-grid crop (y 240-1680)
    W=360;H=640
    S=Image.new('RGB',(len(VERSIONS)*(W+20)+40,H+300),(24,24,32));d=ImageDraw.Draw(S)
    for i,(k,p) in enumerate(outs.items()):
        im=Image.open(p).convert('RGB')
        S.paste(im.resize((W,H)),(i*(W+20),30));d.text((i*(W+20),8),f'{k} full',fill='white')
        S.paste(im.resize((120,213)),(i*(W+20),H+60));d.text((i*(W+20),H+40),'120 px feed',fill='white')
        g=im.crop((0,240,1080,1680)).resize((150,200));S.paste(g,(i*(W+20)+140,H+60));d.text((i*(W+20)+140,H+40),'grid crop',fill='white')
    S.save(os.path.join(HERE,'cover_payday_checks.png'));print('covers ok')
