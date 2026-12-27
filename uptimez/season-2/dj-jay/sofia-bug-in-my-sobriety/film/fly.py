"""The fly (Sofia's clip "Bug in My Sobriety"). Design box ~100 wide, centre (0,0). fly(c,x,y,w,view,lid,look,wing,rub)
views: front (sits, faces us), side (flies left), top (walks up)."""
import math,cairo
INK=(.17,.12,.10); BODY=(.27,.36,.41); BELLY=(.25,.56,.54); BAND=(.14,.19,.22); EYE=(.90,.45,.16); LID=(.20,.27,.31); WING=(.86,.94,.98)
def el(c,x,y,rx,ry,a=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(rx,ry);c.new_sub_path();c.arc(0,0,1,0,2*math.pi);c.restore()
def fs(c,col,lw=4.6,a=1.,line=True):
    c.set_source_rgba(*col,a);c.fill_preserve() if line else c.fill()
    if line:c.set_source_rgb(*INK);c.set_line_width(lw);c.stroke()
GLOW=[False]
def wing(c,x,y,ang,ln=46,wd=17,a=.86):
    c.save();c.translate(x,y);c.rotate(ang);c.move_to(0,0);c.curve_to(ln*.25,-wd,ln*.95,-wd*1.05,ln,-wd*.1);c.curve_to(ln*1.02,wd*.8,ln*.35,wd*.7,0,0);c.close_path();fs(c,(.93,.985,1.) if GLOW[0] else WING,4.2,.97 if GLOW[0] else a)
    c.set_source_rgba(*INK,.45);c.set_line_width(2);c.move_to(6,-1);c.curve_to(ln*.4,-wd*.35,ln*.6,-wd*.35,ln*.8,-wd*.3);c.stroke();c.restore()
def leg(c,*p):
    c.set_source_rgb(*INK);c.set_line_width(5);c.set_line_join(1);c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.stroke()
def eye(c,x,y,rx,ry,lid,look):
    el(c,x,y,rx,ry);fs(c,EYE)
    c.save();el(c,x,y,rx-2,ry-2);c.clip()
    el(c,x+look[0]*5,y+3+look[1]*4,4.6,5.4);fs(c,INK,line=False);el(c,x+look[0]*5+1.6,y+1+look[1]*4,1.5,1.5);fs(c,(1,1,1),line=False)
    if lid>0:
        t=y-ry+2*ry*lid;c.rectangle(x-rx-2,y-ry-2,2*rx+4,t-(y-ry-2));fs(c,LID,line=False)
    c.restore()
    if lid>0:
        t=y-ry+2*ry*lid;h=rx*math.sqrt(max(0,1-((t-y)/ry)**2));c.set_source_rgb(*INK);c.set_line_width(4);c.move_to(x-h,t);c.line_to(x+h,t);c.stroke()
        el(c,x,y,rx,ry);c.set_line_width(4.6);c.stroke()
STATES=dict(bored={},looks=dict(look=(1.35,-.1),lid=.34),surprised=dict(lid=0,wing_a=-1.0),blinks=dict(lid=.86),
 sings=dict(lid=1,mouth=10,wing_a=-.42),dramatic=dict(lid=1,tilt=-.55,mouth=6,arm='wide',wing_a=(-.1,-.75),dy=-3),
 flip=dict(lid=.5,wing_a=(-1.25,-.05),tilt=.24,look=(.6,0)),judges=dict(lid=(.62,.08),look=(-.9,0),tilt=.10),
 high=dict(lid=1,mouth=13,wing_a=-1.0,arm='up',tilt=-.12),conducts=dict(lid=.42,look=(1,-.2),arm='baton',wing_a=-.75),
 encore=dict(lid=.12,look=(0,-.3),arm='wide',wing_a=-.8,dy=-3),offended=dict(back=True,wing_a=-.35,tilt=.16),
 mic=dict(lid=.5,look=(0,.9),arm='tap',wing_a=-1.0,dy=4),flip1=dict(lid=1,wing_a=(.15,-.35),tilt=-.34),flip2=dict(lid=.7,wing_a=(-1.0,-1.45),tilt=.10,look=(.4,0)),flip3=dict(lid=.42,wing_a=(-1.35,.05),tilt=.36,look=(.9,-.2)),
 nose=dict(lid=.46,wing_a=-1.22,arm='lift'),bows=dict(lid=1,dy=19,arm='belly',wing_a=(-1.15,-1.15)),solo=dict(lid=1,mouth=13,wing_a=-1.12,arm='wide',tilt=-.10))
def fly(c,x,y,w,view='front',lid=.46,look=(0,0),wing_a=-.62,rot=0.,mouth=0,tilt=0.,arm=None,dy=0,back=False,glow=False):
    L=lid if isinstance(lid,tuple) else (lid,lid);A=wing_a if isinstance(wing_a,tuple) else (wing_a,wing_a)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(w/100,w/100);c.set_line_cap(1);GLOW[0]=glow
    if view=='front':
        for o,a in((-1,A[0]),(1,A[1])):
            c.save();c.scale(o,1);wing(c,7,0+dy*.4,a);c.restore()
        for o in(-1,1):leg(c,(o*12,16),(o*31,10),(o*38,27));leg(c,(o*10,24),(o*24,24),(o*27,36))
        el(c,0,15,18,19);fs(c,BELLY)
        c.save();el(c,0,15,16,17);c.clip();c.set_source_rgb(*BAND);c.set_line_width(5);c.move_to(-20,24);c.curve_to(-8,29,8,29,20,24);c.stroke();c.restore()
        def head():
            c.save();c.translate(0,4);c.rotate(tilt);c.translate(0,-4+dy)
            el(c,0,-9,19,14);fs(c,BODY)
            for o in(-1,1):c.set_source_rgb(*INK);c.set_line_width(3);c.move_to(o*3,-21);c.line_to(o*7,-32);c.stroke()
            for o,l in((-1,L[0]),(1,L[1])):
                if back:el(c,o*17,-13,12,14);fs(c,EYE);continue
                if l>=1:
                    el(c,o*14,-13,13,14.5);fs(c,LID);c.set_source_rgb(*EYE);c.set_line_width(4);c.move_to(o*14-8.5,-9);c.curve_to(o*14-4,-4,o*14+4,-4,o*14+8.5,-9);c.stroke()
                else:eye(c,o*14,-13,13,14.5,l,look)
            if back:el(c,0,-10,24,17);fs(c,BODY)
            elif mouth:el(c,0,4+mouth*.35,mouth*.8,mouth);fs(c,(.55,.10,.14),4)
            else:c.set_source_rgb(.93,.90,.84);c.set_line_width(3.2);c.move_to(-4.5,1.5);c.line_to(4.5,1.5);c.stroke()
            c.restore()
        if arm=='wide':
            for o in(-1,1):leg(c,(o*13,10),(o*32,2),(o*47,-9))
            head()
        elif arm=='up':
            head();[leg(c,(o*14,10),(o*34,-4),(o*30,-34)) for o in(-1,1)]
        elif arm=='baton':
            leg(c,(-13,8),(-27,-1),(-42,10));head();leg(c,(14,10),(34,0),(44,-24))
        elif arm=='lift':
            leg(c,(-13,8),(-27,-1),(-42,10));head();leg(c,(14,9),(32,2),(43,-8))
        elif arm=='tap':
            leg(c,(-13,8),(-27,-1),(-42,10));head();leg(c,(14,12),(25,20),(9,45))
        elif arm=='brow':
            leg(c,(-13,8),(-27,-1),(-42,10));head();leg(c,(14,10),(35,2),(24,-27))
        elif arm=='belly':
            leg(c,(-13,10),(-33,8),(-46,-4));leg(c,(14,12),(28,24),(2,27));head()
        else:
            for o in(-1,1):leg(c,(o*13,8),(o*27,-1),(o*42,10))
            head()
    elif view=='side':                                       # v2: short round belly, one band, short wings swept back: a fly, not a bee
        leg(c,(-8,13),(-4,24),(-13,33));leg(c,(2,14),(10,24),(4,34));leg(c,(12,12),(24,20),(20,31))
        el(c,18,4,18,15,.12);fs(c,BELLY);c.save();el(c,18,4,16,13,.12);c.clip();c.set_source_rgb(*BAND);pass;c.restore()
        el(c,0,-1,15,15);fs(c,BODY)
        for a,al in((-.95,.40),(-.42,.82)):wing(c,0,-9,a,46,15,al)
        el(c,-21,0,15,14);fs(c,BODY)
        c.set_source_rgb(*INK);c.set_line_width(3);c.move_to(-27,-12);c.line_to(-36,-21);c.stroke()
        eye(c,-23,-4,14.5,15.5,L[0],look);c.set_source_rgb(*INK);c.set_line_width(4);c.move_to(-31,11);c.line_to(-35,18);c.stroke()
    else:
        for o in(-1,1):leg(c,(o*9,-8),(o*24,-18),(o*28,-34));leg(c,(o*10,0),(o*30,1),(o*38,-6));leg(c,(o*9,6),(o*25,18),(o*33,34))
        el(c,0,16,15,19);fs(c,BELLY);c.save();el(c,0,16,13,17);c.clip();c.set_source_rgb(*BAND);c.set_line_width(5);c.move_to(-18,26);c.curve_to(-6,30,6,30,18,26);c.stroke();c.restore()
        el(c,0,-4,15,14);fs(c,BODY)
        for o in(-1,1):c.save();c.scale(o,1);wing(c,5,-3,1.05,46,14,.80);c.restore()
        el(c,0,-23,14,10);fs(c,BODY)
        for o in(-1,1):el(c,o*11,-25,9.5,11,o*.35);fs(c,EYE)
    c.restore()
