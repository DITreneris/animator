#!/usr/bin/env python3
"""Hoodyz • My AI Gave Me One Square | scene animation | 450x800 design space."""
import cairo, math, functools, os, struct, ctypes
from math import sin,cos,pi,sqrt,hypot,atan2
from contextlib import contextmanager
import numpy as np
from pathlib import Path
FONT=Path(__file__).resolve().parent.parent/'fonts'/'LilitaOne-Regular.ttf'
_FONT_READY=False
_FONT_CHECKED=False
FPS=30
LENGTH=510
K='0e0e1c'; NV='182544'; CO='071020'; HX='402216'; SK='fedebf'
PW='fffefd'; W='ffffff'; BL='32bdfc'; Y='ffcf1b'; R='ff5346'
M='9cd6ce'; GL='87a9b5'; DARK='152641'; MINT='62ddad'
C=None
@functools.lru_cache(None)
def rgb(a):
    s=a.lstrip('#')
    if len(s)==6: s+='ff'
    return tuple(int(s[i:i+2],16)/255 for i in range(0,len(s),2))
def paint(f):
    if isinstance(f,str):C.set_source_rgba(*rgb(f))
    else:C.set_source(f)
def grad(x,y,x1,y1,*ff):
    g=cairo.LinearGradient(x,y,x1,y1)
    for i,f in enumerate(ff):g.add_color_stop_rgba(i/(len(ff)-1),*rgb(f))
    return g
def clamp(x): return min(1.,max(0.,x))
def sm(t,a,b):
    v=clamp((t-a)/(b-a));return v*v*(3-2*v)
def easeout(t,a,b):return 1-(1-clamp((t-a)/(b-a)))**3
def mix(a,b,x):return a+(b-a)*x
def key(t,*pts):
    if t<pts[0][0]:return pts[0][1]
    for (a,v),(b,w) in zip(pts,pts[1:]):
        if t<=b:return mix(v,w,sm(t,a,b))
    return pts[-1][1]
def window(t,a,b,c,d):return sm(t,a,b)*(1-sm(t,c,d))
@contextmanager
def tx(x=0,y=0,s=1,r=0,sy=None):
    C.save();C.translate(x,y)
    if r:C.rotate(r)
    C.scale(s,s if sy==None else sy)
    try:yield
    finally:C.restore()
def finish(f,o,w):
    if f:
        paint(f)
        if o and w:C.fill_preserve()
        else:C.fill()
    if o and w:
        paint(o);C.set_line_width(w);C.stroke()
    else:C.new_path()
def rect(x,y,w,h,f,o=None,lw=2):
    C.new_path();C.rectangle(x,y,w,h);finish(f,o,lw)
def rr(x,y,w,h,r,f,o=K,lw=2):
    r=min(r,w*.5,h*.5)
    C.new_path()
    for a,b,i in ((x+w-r,y+r,-1),(x+w-r,y+h-r,0),(x+r,y+h-r,1),(x+r,y+r,2)):
        C.arc(a,b,r,pi/2*i,pi/2*(i+1))
    C.close_path();finish(f,o,lw)
def ell(x,y,rx,ry,f,o=None,lw=2):
    if min(rx,ry)<=0:return
    C.new_path();C.save();C.translate(x,y);C.scale(rx,ry);C.arc(0,0,1,0,2*pi);C.close_path();C.restore();finish(f,o,lw)
def dot(x,y,r,f,o=None,lw=2):ell(x,y,r,r,f,o,lw)
def trace(p):
    C.new_path();C.move_to(*p[0])
    for q in p[1:]:
        if len(q)==2:C.line_to(*q)
        else:C.curve_to(*q)
def shape(p,f=None,o=K,w=3,close=None):
    trace(p)
    if close or (close==None and f): C.close_path()
    finish(f,o,w)
def line(a,b,f=K,w=2):shape([a,b],None,f,w)
def tube(p,f,w,edge=3,o=K):
    if edge:shape(p,None,o,w+edge*2)
    shape(p,None,f,w)
def _u16(d,o):return struct.unpack_from('>H',d,o)[0]
def _u32(d,o):return struct.unpack_from('>I',d,o)[0]
def _i16(d,o):return struct.unpack_from('>h',d,o)[0]
def ttf_advance(path,text,size):
    d=Path(path).read_bytes()
    tables={}
    for i in range(_u16(d,4)):
        o=12+i*16
        tables[d[o:o+4].decode('latin1')]=_u32(d,o+8)
    upem=_u16(d,tables['head']+18)
    nlong=_u16(d,tables['hhea']+34)
    hmtx=tables['hmtx']
    cmap=tables['cmap']
    chosen=None
    for i in range(_u16(d,cmap+2)):
        rec=cmap+4+i*8
        plat,enc,off=_u16(d,rec),_u16(d,rec+2),_u32(d,rec+4)
        start=cmap+off
        if (plat,enc) in ((3,1),(0,3)) and _u16(d,start)==4:
            chosen=start
        if (plat,enc) in ((3,10),(0,4)) and _u16(d,start)==12:
            chosen=('12',start);break
    if chosen is None:raise RuntimeError('Lilita One cmap has no Unicode table')
    if isinstance(chosen,tuple):
        start=chosen[1]
        groups=[]
        p=start+16
        for _ in range(_u32(d,start+12)):
            groups.append((_u32(d,p),_u32(d,p+4),_u32(d,p+8)));p+=12
        def gid(cp):
            for a,b,g in groups:
                if a<=cp<=b:return g+(cp-a)
            return 0
    else:
        start=chosen
        seg=_u16(d,start+6)//2
        endc,startc=start+14,start+16+2*seg
        delta,roff=startc+2*seg,startc+4*seg
        ends=[_u16(d,endc+2*i) for i in range(seg)]
        starts=[_u16(d,startc+2*i) for i in range(seg)]
        deltas=[_i16(d,delta+2*i) for i in range(seg)]
        offsets=[_u16(d,roff+2*i) for i in range(seg)]
        def gid(cp):
            for i,e in enumerate(ends):
                if cp>e:continue
                if cp<starts[i]:return 0
                if offsets[i]==0:return (cp+deltas[i])&0xFFFF
                g=_u16(d,roff+2*i+offsets[i]+2*(cp-starts[i]))
                return 0 if g==0 else (g+deltas[i])&0xFFFF
            return 0
    def adv(g):
        return _u16(d,hmtx+g*4) if g<nlong else _u16(d,hmtx+(nlong-1)*4)
    return sum(adv(gid(ord(ch))) for ch in text)*size/upem
def ensure_font():
    global _FONT_READY
    if _FONT_READY:return
    if not FONT.is_file():raise FileNotFoundError(FONT)
    if os.name=='nt':
        added=ctypes.windll.gdi32.AddFontResourceExW(str(FONT),0x10,None)
        if not added:raise RuntimeError('Windows did not register '+str(FONT))
    _FONT_READY=True
def use_font():
    ensure_font()
    C.select_font_face('Lilita One',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL)
def check_font():
    global _FONT_CHECKED
    if _FONT_CHECKED:return
    use_font();C.set_font_size(100)
    got=C.text_extents('HOODYZ').x_advance
    expect=ttf_advance(FONT,'HOODYZ',100)
    if abs(got-expect)/expect>0.02:
        raise RuntimeError(f'Cairo is not using Lilita One ({got:.1f} vs {expect:.1f})')
    _FONT_CHECKED=True
def txt(x,y,s,h,f=NV,width=None,stroke=.55,font=None):
    with tx(x,y):
        use_font()
        C.set_font_size(100)
        e=C.text_extents(s);sx=(width/e.width if width else h/e.height);sy=h/e.height
        C.scale(sx,sy);C.move_to(-e.x_bearing-e.width/2,-e.y_bearing-e.height/2);C.text_path(s)
        finish(f,f,stroke/max(.02,sy))
def word(s,h,width):
    use_font()
    C.set_font_size(100)
    e=C.text_extents(s)
    C.scale(width/e.width,h/e.height)
    C.move_to(-e.x_bearing-e.width/2,-e.y_bearing-e.height/2)
    C.text_path(s)
    C.set_line_width(18)
    paint('fffefa'); C.stroke_preserve()
    paint(NV); C.fill()
def rays(x,y,d=0,n=3,spread=1.6,start=14,end=26,color=NV,w=3):
    for i in range(n):
        a=d+spread*(i/(n-1)-.5)
        line((x+start*cos(a),y+start*sin(a)),(x+end*cos(a),y+end*sin(a)),color,w)
def header(f):
    rr(16.5,92.3,417,58.4,16.3,'fffefe',K,3.3)
    rr(25,106,80,30,15,'1d2645',K,1.8)
    shape([(31,130),(31,122),(31,110,48,110,48,122),(48,130)],W,None)
    dot(41,122,4.7,SK)
    txt(76,121.5,'HOODYZ',9.2,W,48,.28)
    txt(187,121.5,'ME + MY AI',19.4,NV,146,.65)
    rr(288,103,137,37,18.5,Y,K,2.7);txt(356,121.6,rail_label(f),16.2,K,93 if f<100 else 110,.65)
def tiled(end,unit,base='cdf1ec',dim='a3d8d6',offset=0):
    rect(-8,-88,470,end+98,grad(0,0,0,end,base,dim))
    for k in range(-2,12):
        y=k*unit+offset
        if -unit<y<=end:
            rect(0,y,450,2.8,'90c7c4')
            rect(0,y+2.8,450,1.5,'ecfffa')
    for k in range(-1,11):
        x=k*unit+28
        if 0<x<450:
            rect(x,-88,2.3,end+88,'90c7c4');rect(x+2.3,-88,1.3,end+88,'edfff8')
def stall(t):
    tiled(536,88,'dcf6ef','b9e3de',-18)
    # Simple trim and the ceramic tile skirting
    rect(0,510,450,37,'70aaa9');rect(0,511,450,3,'387781')
    rect(0,514,450,2,'caece4')
    for x in range(28,450,88):rect(x,514,2,34,'528e90')
    rect(0,546,450,340,grad(0,544,0,870,'bddbd7','e7f2e7'))
    for i in range(-6,7):
        line((220+101*i,546),(220+271*i+18,880),'92bbba',2.2)
    for y in [548,585,637,708,795]:
        rect(0,y,450,2,'91bcb9');rect(0,y+2,450,1.2,'f2fff9')
    # Recess under the stall partition
    shape([(257,300),(470,300),(470,618),(257,555)],'2e727852',None)
    rect(268,353,182,193,'21556624')
    rr(258,164,18,403,3,'a6babc','42616e',2.4)
    rr(253,551,29,17,3,'7c9aab','416071',2)
    line((262,422),(262,548),'d2e6e5',2.8)
    # Teal stall door, with dark edge, aluminum trim and occupied indicator
    shape([(249,-85),(465,-85),(465,410),(249,392)],'2b626b',K,3.5)
    shape([(254,-85),(465,-85),(465,401),(254,383)],grad(270,0,462,295,'40b8b2','43b5ac','399f9c'),K,2.7)
    line((261,-85),(261,377),'80d3c7',3.3)
    line((261,379),(464,396),'68c5b9',3.2)
    rr(275,273,38,61,9,'87a3b2','263746',2.8)
    rr(275,271,38,59,9,'cfdee4','253343',2.3)
    dot(294,291,11,'293749')
    dot(294,291,7.5,'ff7156')
    line((290,315),(298,315),'536c80',3.8)
    line((318,309),(376,309),'27565f',12)
    line((318,306),(376,306),'c0d8dd',9)
    line((319,304),(375,304),'f9ffff',2.5)
    dot(378,307,7,'bbd6e0','294150',2.2)
    for x in (186,212):
        line((x,366),(x+18,348),'d5f3ed',3.3)
    shape([(288,398),(456,412),(456,422),(302,411)],'33768026',None)


# Close views of the holder and Hoody.
def holder(t):
    # All parts of the holder belong to the same wall plate.
    ph=6.8*easeout(t,2,15)+5.42*easeout(t,20,33) if t<36 else 12.22
    rr(-41,-39,99,69,8,'52848c37',None)
    rr(-46,-44,93,66,8,'94a9bb',K,2.4)
    rr(-43,-40,87,56,5,'cfdee6','768698',1.25)
    for x in [-35,35]:
        dot(x,-33,2.25,'6c7f94')
        line((x-1.6,-33),(x+1.6,-33),'374359',.75)
    shape([(-51,-12),(-47,-33),(-44,-36),(-36,-36),(-36,8),(-48,8)],'d2e0e8',K,2.35)
    rr(-52,-5,104,10,5,'798598',K,2)
    # A spiral seam and the ragged residue of the last sheet rotate together.
    rr(-34,-15,69,30,3,grad(0,-15,0,15,'e6bb86','d6a36c','b88250'),K,2.25)
    ell(-33.5,0,5,14.7,'b68350',K,1.9)
    ell(-34,0,2.6,10.5,'714e39')
    rr(-46,-4.2,15,8.4,3,'8296a3',K,1.55)
    for i in range(-2,4):
        pts=[]
        for j in range(60):
            q=-1.52+j*3.04/59
            x=-21+i*35+7.5*(q+(ph%(2*pi)))*35/(7.5*2*pi)
            if -29<x<32:pts.append((x,14.8*sin(q)))
        if len(pts)>1:shape(pts,None,'86592f',.78)
    v=cos(ph)
    if v>-.13:
        yy=14*sin(ph); hh=max(1.0,6.6*(v+.1))
        shape([(-15,yy-hh*.23),(-9,yy-hh*.58),(-6,yy-hh*.15),(6,yy-hh*.44),(4,yy+.37*hh),(1,yy+.2*hh),(-2,yy+1.65*hh),(-5,yy+.85*hh),(-9,yy+1.1*hh),(-10,yy+.3*hh),(-14,yy+.55*hh)],'fffaf1','8e6540',.55)
        shape([(-9,yy),(-7,yy+hh*.44),(-6,yy)],'d3cabb',None)
    # Front cheek of the chrome holder and sprung spindle
    shape([(49,-32),(52,0),(52,10,39,12,38,2),(36,-34),(37,-43,48,-42,49,-32)],'c6d9e2',K,2)
    dot(45,0,4.4,'76869a',K,1.3)
    line((41,-32),(42,-12),W,1.8)
    if 5<t<14 or 23<t<30:
        shape([(16,-22),(39,-21,39,22,10,20)],None,'3d676d',1.6)
        shape([(31,-22),(45,-9,45,11,34,20)],None,'3d676d',1.2)
def first(t):
    tiled(900,158,'d3f0ef','9bd7d1',6)
    for x,y in [(68,236),(82,238),(378,641),(391,640)]:
        line((x,y),(x+16,y-16),'eefffa',4)
    with tx(218,385,3.54):holder(t)
    # The pad of the index follows the cylindrical tangent on both swipes.
    px=key(t,(0,281),(3,241),(8,231),(13,306),(16,360))
    py=key(t,(0,322),(3,336),(8,424),(13,525),(16,558))
    with tx(px,py,1.72,.05):
        pointing()


def human_body(t):
    shape([(152,571),(160,545,179,535,212,532),(254,530),(279,533,302,548,306,593),(329,890),(117,890),(135,634)],NV,K,6)
    tube([(311,604),(335,701),(320,846)],NV,35,5)
    shape([(144,559),(144,533,180,513,225,513),(271,513,306,534,306,558),(308,582,266,597,227,597),(183,597,144,584,144,559)],CO,K,4)
    swing=key(t,(15,-2),(24,3),(30,0),(345,0),(350,3),(355,-2),(361,0))
    line((207,579),(205+swing,636),W,7.3)
    line((242,579),(244+swing,636),W,7.3)

def human_head(t):
    for x in [121,329]:ell(x,445,18,23,SK,K,6)
    shape([(124,403),(124,347,163,286,225,286),(291,286,327,339,327,406),(333,476,296,530,229,531),(151,533,117,483,124,403)],SK,K,6.7)
    # Continuous hair silhouette. The perimeter gets ink, the fringe stays flat.
    hair=[(124,448),(95,453,67,431,88,397),(71,368,84,334,111,322),(112,286,138,264,172,264),(199,239,237,235,266,253),(278,252,290,258,295,270),(324,272,342,295,342,326),(373,344,379,376,365,398),(384,434,353,460,324,448)]
    fringe=[(307,441,308,423,307,414),(295,412,286,400,282,387),(272,384,262,377,258,369),(247,373,233,373,221,362),(215,371,198,378,181,374),(177,391,166,396,151,404),(150,435,135,445,124,448)]
    shape(hair+fringe,HX,None)
    shape(hair,None,K,7)
    need=t<36
    shock=345<=t<354
    look=354<=t<=363
    blink=264<=t<267 or 364<=t<=366 or 28<=t<30
    if need:
        dx=key(t,(15,-11),(27,-11),(30,7),(35,9))
        dy=key(t,(15,0),(26,-1),(30,7),(35,8))
    elif t<345:
        dx=key(t,(234,-3),(241,-6),(249,-6),(261,-4));dy=key(t,(234,10),(246,5),(256,3),(265,6))
    else:
        dx=key(t,(345,0),(353,0),(355,-12),(361,-12),(364,-1),(367,-1))
        dy=key(t,(345,8),(353,8),(355,-2),(361,-2),(365,6))
    for j in [-1,1]:
        x=225+j*42
        if blink:line((x-22,438),(x+22,438),K,5)
        elif shock or look:
            scale=key(t,(345,.91),(347,1.10),(350,1.),(353,1.),(355,.94))
            ell(x,434,30*scale,34*scale,W,K,5.6)
            ell(x+dx,434+dy,10.2,12.4,K)
        elif need:
            ell(x+dx,432+dy,17.4,21,K)
            dot(x+dx+5,424+dy,5.6,W)
        else:
            ell(x+dx*.7,433+dy*.5,22.7,26,K)
            dot(x-j*7+dx*.7,422+dy,6.3,W)
            rect(x-30,405,60,11,SK)
            line((x-23,416),(x+23,416),K,6.8)
        if shock or look:
            shape([(x-30,389),(x-10,370,x+9,369,x+26,384)],None,K,7.8)
        elif need:
            h=key(t,(15,0),(23,1),(32,2))
            shape([(x-22,397-j*4-h*1.5),(x-13,387-j*3-h*2,x+9,388+j*1-h*1.5,x+19,394+j*5)],None,K,6.9)
        else:
            line((x-23,397),(x+23,397),K,4.6)
    if shock:ell(225,495,17,11,'74223a',K,5.6)
    elif need:
        if t<28: shape([(203,495),(207,486,221,484,232,491)],None,K,5.4)
        else:ell(228,492,9.3,6.2,'7e2035',K,4.6)
    else:line((209,494),(242,494),K,5.6)

def interior(t):
    tiled(820,102,'dcf7f1','a9dad9',9)
    for x,y in [(60,257),(74,257),(386,570),(399,569)]:
        line((x,y),(x+17,y-18),'f3fffb',3.3)
    with tx(64,395,1.07):holder(t)
    hhop=key(t,(15,0),(22,4),(30,-3),(35,0),(344,0),(347,-10),(351,2),(355,0),(366,3))
    with tx(280,451,1.00):
        C.translate(-225,-434)
        human_body(t)
        rollang=key(t,(15,-.045),(27,-.071),(31,.045),(35,.02),(234,-.025),(253,-.025),(261,-.088),(272,-.09),(344,-.09),(347,0),(354,0),(358,-.061),(363,-.061),(368,0))
        with tx(225,519+hhop*.8,1,rollang):
            C.translate(-225,-519)
            human_head(t)
        if t<36:
            # One last flick of the core. Reuse the same wall plate and spin.
            fx=key(t,(15,49),(19,23),(21,19),(25,23),(31,51),(35,90))
            fy=key(t,(15,345),(19,361),(21,378),(25,409),(29,456),(35,716))
            wx,wy=fx+35,fy+13
            w=sm(t,26,32)
            tube([(143,601),(84-35*w,536+94*w),(wx,wy)],NV,34,5)
            with tx(wx,wy,1,.1-w*.83):
                shape([(13,-12),(4,-22,-9,-22,-17,-15),(-34+17*w,-14+5*w),(-41+22*w,-10,-39+18*w,0,-30+12*w,-1),(-19,-1),(-22,8,-17,16,-7,19),(8,24,24,7,13,-12)],SK,K,4.3)

            return
        xa=key(t,(234,119),(246,81),(253,81),(265,88),(345,88),(358,98),(376,143))
        ya=key(t,(234,645),(246,511),(253,511),(265,522),(345,522),(359,518),(376,869))
        an=key(t,(234,-.1),(248,-.04),(249,-.04),(261,1.61),(266,pi/2),(348,pi/2),(376,2))
        xx=xa+43*cos(an)-43*sin(an); yy=ya+43*sin(an)+43*cos(an)
        elbowx=mix(156,116,sm(t,248,263));elbowy=key(t,(234,723),(245,671),(359,682),(376,744))
        tube([(143,601),(elbowx,elbowy),(xx,yy)],NV,33,5)
        # Index and curled fingers behind the tissue, thumb on the near face.
        # Rotate both around the same point as the square.
        with tx(xa,ya,1,an):
            shape([(33,56),(28,43),(30,29,44,21,56,27),(65,30,68,37,64,43),(68,47,66,54,62,56),(62,62,56,65,51,65),(44,66,36,63,33,56)],SK,K,4.1)
            shape([(63,43),(57,41,52,40,47,45)],None,K,2.4)
            shape([(62,56),(57,53,53,53,50,54)],None,K,2.3)
            rr(-52,-52,104,104,1.3,'fffefa',K,3.6)
            for x in range(-46,47,10):line((x,-45),(x+3.4,-45),'9eabbc',1.55)
            for x in range(-46,47,10):line((x,45),(x+3.4,45),'9eabbc',1.55)
            shape([(55,54),(53,44,48,36,39,32),(30,27,22,32,23,40),(24,49,34,49,36,56),(38,61,44,65,51,65),(56,65,59,63,61,59)],SK,K,4.1,False)


# Human hand library. Local origin is the fingertip / point of contact.
def cuff(x,y,a=0,w=48):
    with tx(x,y,1,a):
        rr(-5,-w/2,360,w,w*.45,NV,K,4)
        rr(-10,-w/2,23,w,7,'202e52',K,3.8)
        line((0,-w/2+6),(0,w/2-6),'374463',1.8)
def pointing():
    # Extended index with 3 curled fingers.
    cuff(101,35,.18,50)
    shape([(98,17),(80,13),(65,5,50,-7,34,-8),(9,-8),(0,-8,-2,-3,0,3),(2,9,10,10,17,10),(36,12),(30,14,30,20,34,25),(29,27,30,36,37,39),(34,45,38,51,45,53),(64,59,80,54,93,52),(98,52)],SK,K,3.7)
    line((35,25),(48,26),K,2.1)
    line((36,39),(47,40),K,2.1)
def waiting(x,y,a=0,s=1):
    with tx(x,y,s,a):
        cuff(96,17,.01,48)
        shape([(87,-2),(78,-4),(59,-23),(52,-30,42,-30,40,-23),(38,-17,48,-10,50,-3),(52,5,37,5,28,2),(11,-6),(0,-12,-4,-1,3,7),(8,13,16,19,24,24),(36,36,47,38,63,38),(77,38,81,35,87,35)],SK,K,3.7)
        shape([(4,8),(13,9,21,19,30,18)],None,K,1.9)
def pinch_back(x,y,a=0):
    with tx(x,y,1,a):
        cuff(80,10,0,46)
        shape([(71,-7),(58,-11),(36,-26,20,-21,6,-17),(-6,-14,-9,-6,-2,-1),(7,5,15,-9,24,1),(31,12,16,14,12,20),(10,26,22,32,31,34),(42,39,55,33,71,29)],SK,K,3.7)
def pinch_front(x,y,a=0):
    with tx(x,y,1,a):
        shape([(40,14),(33,11,30,-4,20,-5),(11,-6,5,-4,-1,-5),(-13,-6,-14,8,-4,12),(1,14,11,15,16,18),(14,26,19,31,27,32),(36,34,48,31,51,29)],SK,K,3.3,False)
        shape([(16,18),(22,18,24,21,25,24)],None,K,1.7)
def one_hand(x,y):
    with tx(x,y):
        cuff(67,63,.065,49)
        # The thumb crosses the three curled fingers. One long index stays up.
        shape([(59,43),(48,42),(39,34,25,28,12,30),(8,-12),(7,-23,-9,-22,-9,-12),(-8,32),(-21,39,-24,67,-10,79),(-3,87,16,89,29,87),(48,82),(59,82)],SK,K,3.9)
        shape([(-9,33),(-3,29,11,30,17,34),(23,39,19,49,11,49)],None,K,2.7)
        shape([(-16,49),(-12,45,-3,46,6,49),(15,52,15,62,7,64)],None,K,2.6)
        shape([(-17,63),(-12,60,-2,61,6,64),(17,70,10,81,2,79),(-2,78,-6,77,-9,76)],None,K,2.6)
        shape([(48,42),(38,34,30,32,24,33),(15,34,4,43,3,48),(1,55,7,60,14,57),(21,54,23,49,28,51),(30,57,37,61,42,61)],SK,K,3.1,False)
def acting(t,f):
    # One pose for the torso and the head. Overrides are resolved before either is drawn.
    lean=key(t,(36,4),(65,9),(80,9),(96,0),(144,2),(176,2),(192,4),(211,5),(234,3),(273,1),(378,1),(388,10),(392,10),(402,-5),(408,-4),(416,3),(425,0),(428,0),(441,4),(470,4),(480,6))
    turn=key(t,(36,.76),(72,.93),(107,.93),(119,-1.63),(149,-1.63),(177,-.65),(189,1),(214,1),(282,.80),(295,.93),(331,.94),(412,1),(422,1.22),(430,.6),(442,.89),(474,.89),(481,.97))
    tilt=key(t,(36,-.09),(57,.06),(79,.06),(96,0),(110,0),(126,-.118),(176,-.118),(192,.085),(211,.07),(222,-.025),(272,.02),(278,.06),(296,.06),(328,.088),(378,.088),(388,.07),(391,.07),(402,-.067),(405,-.067),(416,.103),(428,-.042),(435,-.042),(445,-.165),(474,-.165),(482,.12),(492,.07))
    down=key(t,(36,0),(90,0),(117,-6),(176,-6),(195,2),(212,5),(222,0),(294,4),(340,7),(378,7),(388,0),(392,0),(399,-5),(405,-5),(411,-3),(418,-3),(428,0),(477,0),(483,6))
    # He keeps the full roll to himself and nods when asked for the translations.
    if 112 <= f < 164:
        lean = key(f,(112,4),(125,5),(132,-7),(138,-4),(155,-4),(163,1))
        tilt = key(f,(112,0),(122,.06),(135,-.105),(143,-.06),(162,0))
        down = key(f,(112,1),(125,3),(133,-2),(151,0))
        turn = .88
    if 365 <= f < 410:
        tilt = key(f,(365,.082),(377,-.112),(385,.092),(398,.13),(409,-.035))
        turn = key(f,(365,.96),(377,.71),(388,1.3),(397,1.25),(410,.91))
    if f >= 410:
        turn = key(f,(410,.91),(437,.93),(450,.91),(458,.28),(466,.41))
        tilt = key(f,(410,-.035),(420,-.13),(445,-.13),(454,.065),(462,0))
        down = key(f,(410,0),(445,0),(452,8),(457,3),(468,4))
    return lean,tilt,down,turn
def robot(t,f):
    lean,tilt,down,turn=acting(t,f)
    # Legs and torso with a visible chest disk. Same lean as the head.
    ell(102,620,85,11,'36577140')
    for s in (-1,1):
        rr(101+s*29-17,520,34,94,16.9,PW,K,5.6)
    rr(47+lean*.7,419,111,131,43,PW,K,6.1)
    dot(105+lean,491,24,'d6dfea',K,4)
    with tx(109+lean,361+down,1,tilt):
        # Head is 180 units wide. The antenna and ears move with the shell.
        tube([(0,-69),(-1,-101)],'94a2b3',5,2)
        dot(-1,-106,13,BL,K,5.2)
        for side in (-1,1):rr(side*87-14,-26,28,57,14,'9daabd',K,5)
        rr(-89,-74,178,150,63,PW,K,6.2)
        with tx(11*turn,down*.55):
            rr(-68,-41,136,82,38,'060b19',K,2.1)
            blink=0
            for b in (60,115,208,289,423,474):blink=max(blink,window(t,b-2,b,b+1,b+3))
            gaze=key(t,(36,2),(73,4),(102,2),(119,-12),(174,-12),(177,-6),(188,6),(294,6),(378,9),(387,12),(391,12),(400,1),(405,1),(409,12),(416,12),(426,3),(469,3),(482,-12))
            smiles=key(t,(36,1),(85,1),(97,1),(110,0),(172,0),(192,1),(224,1),(235,0),(272,0),(417,0),(431,0),(449,1),(469,1),(475,0))
            if 112<=f<164:
                smiles = 1
                blink = window(f,132,134,135,137)
                gaze = key(f,(112,8),(125,10),(134,5),(148,7),(163,4))
            if 365<=f<410:
                gaze=key(f,(365,9),(376,11),(385,14),(396,13),(406,6))
            if f>=410:
                gaze=key(f,(410,6),(441,6),(453,1),(468,2))
                smiles = sm(f,439,447)
                blink=window(f,444,446,447,449)
            for s in [-1,1]:
                xx=s*28+gaze
                yy=2+down*.78+key(t,(272,0),(279,4),(286,1),(293,1),(302,5),(339,6),(378,6),(389,1),(399,6),(405,5),(411,6),(418,6),(428,0))
                if blink>.3:line((xx-10,yy),(xx+10,yy),BL,6)
                elif smiles>.5:
                    shape([(xx-13,yy+3),(xx-11,yy-11,xx+9,yy-12,xx+13,yy+3)],None,BL,8.4)
                else:ell(xx,yy,8.9,11 if t<395 else (13.5 if t<406 else 14),BL)
def terminal(f):
    ell(211,635,85,12,'2c485b42')
    rr(116,573,172,62,13,'546781',K,4)
    rr(116,571,172,56,10,'243651',K,3.8)
    rr(162,589,93,15,7,'081524',K,2)
    rr(166,593,85,4,2,'78889e',None)
    rr(124,584,31,31,6,Y if f<454 or f>459 else '8ebf99',K,2.8)
    # Copy symbol on the reprint key
    rr(132,591,10,13,1,NV,NV,1.8)
    rr(136,595,10,13,1,W,K,1.7)
    line((139,599),(143,599),NV,1.4);line((139,603),(143,603),NV,1.4)
    dot(269,597,3.1,MINT)
    # The display and the paper feeder share the same base.
    rr(184,538,44,41,7,'59748a',K,3.5)

    panel(f,209,532,112,False)
def detach(t):
    return key(t,(216,0),(219,.125),(224,.163),(226,.179),(233,1))
def roll(t,x,y):
    # Core points toward camera. A tab unwraps into a square on the right.
    feed=sm(t,193,211)
    tear=t>=216 and t<234
    dist=17+feed*50 if not tear and t<234 else 13
    with tx(x,y):
        shape([(-18,-45),(16,-49),(56,-51,65,21,34,36),(29,41,5,45,-15,46)],'fffefa',K,3.8)
        shape([(-13,45),(8,43,20,43,31,36),(38,31,40,27,42,19),(11,19)],'dbe4eb',None)
        shape([(7,-42),(21,-46,36,-42,39,-30)],None,'becbd6',2)
        tx0=34+dist
        if not tear:
            shape([(13,-34),(18,-34,24,-33,34,-32),(tx0,-31),(tx0,32),(20,32),(12,32,12,43,1,43)],'fffefd',K,3.4,False)
            mark=tx0-66
            if mark>16:
                for py in range(-27,31,10):line((mark,py),(mark,py+4),'6c8c9f',2.2)
        else:
            shape([(22,-34),(34,-30),(43,-20),(45,-4),(44,12),(37,26),(30,32),(18,35)],'d8e2eb',None)
            shape([(10,-34),(31,-32),(35,-25),(31,-18),(35,-11),(32,-4),(35,3),(32,11),(35,16),(31,25),(35,32),(12,33)],PW,K,2.8,False)
        ell(-14,0,33,45.5,W,K,3.8)
        ell(-14,0,27,39,'fffefd','dce5eb',1.85)
        ell(-14,0,14.7,21.5,'bf8754',K,2.7)
        ell(-18,1,9.5,15.4,'664332',K,1.8)
        # One visible joint curled around the core.
        dot(-22,5,10,W,K,2.8)
    if 216<=t<234:
        d=detach(t)
        hx,hy=x+104+207*d,y-3+26*d
        with tx(hx,hy,1,-.12*d):
            shape([(-64,-30),(-64,-25),(-68,-18),(-64,-11),(-67,-4),(-64,3),(-67,11),(-64,16),(-67,25),(-64,33),(3,33),(3,-30)],W,K,3.4)
            for py in range(-24,29,9):line((-58,py),(-58,py+3),'bacbd6',1.4)
        if t<222:
            a=sm(t,216,222)
            rays(x+40,y-24,-1.14,3,1.14,12+12*a,22+7*a,K,2.6)


def service_arm(t,x,y):
    # The AI's free arm. Poses are keyed by destination, including finger contact.
    hinge=window(t,80,97,117,131)
    brake=window(t,193,210,225,236)
    copy=window(t,471,481,483,491)
    a=key(t,(36,0),(65,5),(100,0),(180,0),(197,4),(227,0),(278,3),(414,3),(438,4))
    ax=55+a
    ox=27+a;oy=553
    ex=42+a;ey=511
    if hinge>0:
        q=sm(t,91,117)
        ox=mix(ox,209-55*(.88*abs(cos(q*pi))+.09),hinge);oy=mix(oy,532-6*sin(pi*q),hinge)
        ex=mix(ex,75,hinge);ey=mix(ey,549,hinge)
    if brake>0:
        ox=mix(ox,x+28,brake);oy=mix(oy,y-47,brake)+25*sin(brake*pi)
        ex=mix(ex,144,brake);ey=mix(ey,455,brake)+9*sin(brake*pi)
    if copy>0:
        ox=mix(ox,140,copy);oy=mix(oy,596,copy)-5*sin(copy*pi)
        ex=mix(ex,64,copy);ey=mix(ey,565,copy)
    tube([(ax,465),(ex,ey),(ox,oy)],W,27,5.1)
    dot(ox,oy,17,W,K,4.6)
    if brake>.2:
        with tx(ox,oy,1,0.12):
            rr(-1,0,13,22,6.4,W,K,3)
    else:
        dot(ox-10,oy-11,6.4,W,K,3)
from scipy.interpolate import CubicSpline

stock=np.array([
    [0,193,596,36,0],
    [33,194,629,36,0],
    [76,188,669,36,0],
    [91,176,678,36,0],
    [129,139,661,35,3],
    [175,88,622,33,1],
    [190,78,620,33,-1],
    [229,63,654,32,-4],
    [268,60,705,32,-2],
    [284,64,717,32,1],
    [340,116,686,32,6],
    [394,147,648,33,2],
    [423,156,665,33,1],
    [476,166,732,34,-1],
    [499,175,750,34,-1],
    [559,214,708,34,2],
    [610,241,655,34,3],
    [636,258,646,34,1],
    [665,268,668,34,0],
    [712,280,719,34,-3],
    [732,293,733,34,-5],
    [788,319,688,34,-4],
    [876,339,590,34,2],
    [904,338,555,34,2],
    [930,333,545,33,2],
    [957,326,564,33,1],
    [1014,332,629,34,-1],
    [1038,340,642,34,-2],
],float)
stock[:4,1]+=16
stock[4,1]+=10
curve=CubicSpline(stock[:,0],stock[:,1:])
LEN=1038
def ticket(t):
    if not (273<=t<345 or 378<=t<=424 or 484<=t):return
    if t<345:
        end=72*sm(t,273,286)
        u=clamp((t-294)/46)
        end+=(LEN-72)*(u+.09*u*(1-u))
        start=0
    elif t>=484:
        end=307*clamp((t-483.6)/11.4)**1.20;start=0
    else:
        start=850*((clamp((t-413)/11))**1.36)
        end=LEN+start
    if end<=.2:return
    # Dynamic longitudinal knots as the free end travels
    S=np.arange(float(start),end,2.)
    if len(S)<1:return
    S=np.r_[S,end]
    p=curve(S.clip(0,LEN))
    # The creases flex under the feed. Keep the end at the mouth fixed.
    if 294<t<345 or t>=484:
        travel=np.maximum(0,(end-S)/22.)
        damp=np.exp(-.205*travel)*np.clip((S-55)/105,0,1)
        if t<345: damp*=1-sm(t,340,344)
        p[:,1]+=4.2*damp*np.sin(.76*travel+.84*t)
        p[:,0]+=2.8*damp*np.cos(1.04*travel+.52*t)
    for k,cx,cy in ((284,66,719),(499,175,751),(732,295,736)):
        contact=sm(end,k-45,k+5)*(1-sm(start,k-46,k+15))*(1-sm(start,360,635))
        if contact:
            ell(cx,cy,45*contact,7*contact,'33546830')
    if start>0:
        pull=sm(t,413,424)
        cut=828
        back=S-start
        shift=np.array([175*pull,-37*pull,0,0])
        lock=back>=cut
        p[lock]=curve(back[lock])+shift
        free=(~lock)&(S>=cut)
        u=((S[free]-cut)/start)
        p[free]=curve(cut)+u[:,None]*shift
        p[free,1]+=np.sin(u*math.pi)*28*pull
        q=np.clip((S-355)/450,0,1)*np.clip((start-360)/400,0,1)
        p[:,0]+=q*np.clip((cut-back)/380,0,1)*120
        p[:,0]+=np.clip((t-421)/3,0,1)*105*np.clip((cut-back)/330,0,1)
        p[:,1]-=q*np.clip((cut-back)/380,0,1)*48
    # Find the tangent flips and draw faces in stacking order.
    neg=np.diff(p[:,1])<0
    splits=[0]+list(np.where(neg[1:]!=neg[:-1])[0]+1)+[len(p)-1]
    for i,j in zip(splits,splits[1:]):
        front=not neg[i]
        pts=p[i:j+1]
        l=pts[:,:2]-pts[:,2:]
        r=pts[:,:2]+pts[:,2:]
        outline=list(map(tuple,np.r_[l,r[::-1]]))
        col='fff6df' if front else 'd7c6a9'
        shape(outline,col,K,2.7)
        if not front: continue
        def at(z):
            return np.array([np.interp(z,S,p[:,k]) for k in range(4)])
        def mark(z,d,a,b,color):
            if z<S[i] or (z+d)>S[j]:return
            m=at(z);n=at(z+d)
            A=m[:2];U=m[2:];B=n[:2];V=n[2:]
            shape([A+U*a,A+U*b,B+V*b,B+V*a],color,None)
        for k in range(int((end-S[j])//127),int((end-S[i])//127)+1):
            z=end-k*127

            if k==0:
                c = z-50
                if c-5.8>=S[i] and c+5.8<=S[j] and at(c+5.8)[1]-at(c-5.8)[1]>7.5:
                    m=at(c)
                    with tx(m[0],m[1],1,atan2(m[3],m[2])):
                        txt(0,0,'TERMS',11.4,'14364a',54,.34)
                mark(z-41,1.7,-.76,.76,'19636d')
                for m,w in enumerate([.70,.31,.72,.57,.46]):
                    mark(z-35+6*m,2.7,-.73,w,'455668')
                continue
            # Clause headers and ragged, double-indented legal paragraphs.
            mark(z-116,6,-.75,.24,'254259')
            for m,w in enumerate((.66,.47,.77,.62,.34,.69,.76,.38,.72,.56)):
                mark(z-104+6*m,2.8,-.72 if m!=0 else -.54,w,'47536a')
            mark(z-42,1.4,-.74,.72,'799999')
            mark(z-35,3.8,-.76,-.22,'155861')
            mark(z-28,2.6,-.75,.66,'485b6d')
            mark(z-22,2.6,-.75,.46,'485b6d')
            mark(z-15,2.6,-.75,.75,'485b6d')
            mark(z-9,2.6,-.75,.35,'485b6d')

def dialogue(f):
    ai=f<200
    if ai:
        x,y,w,h=136,169,282,84
        tail=[(189,250),(162,282),(225,250)]
        words=[("YOU’VE REACHED",224),("YOUR TOKEN LIMIT.",249)]
        age=f-113
    else:
        x,y,w,h=163,170,253,86
        tail=[(334,253),(361,349),(370,253)]
        words=[("ALL LANGUAGES,",218),("PLEASE.",106)]
        age=f-409
    s=key(age,(0,.958),(3,1.008),(6,1))
    with tx(x+w*.5,y+h,s):
        C.translate(-x-w*.5,-y-h)
        shape(tail,W,K,3.3)
        rr(x,y,w,h,16,W,K,3.4)
        shape([(tail[0][0]+2,y+h-5),(tail[0][0]+.5,y+h+2),
               (tail[2][0]-2,y+h+2),(tail[2][0]-1,y+h-5)],W,None)
        for j,(s,ww) in enumerate(words):
            txt(x+w*.5,y+h/2+(j-.5)*30,s,18.3,NV,ww,.71)

def doc_icon(x=0,y=0):
    with tx(x,y):
        rr(-65,-10,131,75,15,'a5bacd',NV,7)
        rr(-44,-77,88,84,5,W,NV,7)
        for j in range(3): line((-26,-59+j*16),(24,-59+j*16),NV,6)
        rr(-65,-10,131,40,9,'7095aa',NV,6)
        rr(-43,31,86,47,3,'fff6df',NV,5)
        line((-24,49),(21,49),NV,5)
        dot(47,8,6,MINT)
def world(x,y,r):
    dot(x,y,r,'baf1eb',NV,7)
    ell(x,y,r*.44,r,None,NV,6)
    line((x-r+1,y),(x+r-1,y),NV,5.6)
    for k in (-1,1):
        m=y+k*r*.59
        shape([(x-r*.79,m),(x-r*.3,m-k*12,x+r*.3,m-k*12,x+r*.79,m)],None,NV,5)
def panel(f,x,y,w,close=False):
    with tx(x,y,w/360):
        rr(-181,-148,363,306,30,'536783',K,7)
        rr(-181,-153,363,303,29,'223452',K,7)
        rr(-161,-130,324,258,14,('f7fcfa' if f<94 or f>=201 else 'ffe7d9'),K,4)
        if f<201:
            spent=f>=94
            ct='0' if spent else '1'
            fill='ba3430' if spent else '056953'
            q=key(f,(94,1.02),(96,1.14),(101,1)) if spent else 1
            with tx(0,-29,q):
                txt(0,0,ct,116,fill,92,3.1)
            txt(0,77,'LEFT',42,NV,157,.9)
        elif f<258:
            txt(0,-93,'TRY AGAIN IN',23,NV,208,.72)
            for i,h in enumerate(('23','59','59' if f<231 else '58')):
                with tx((i-1)*99,-29):
                    txt(0,0,h,54,'b92f2d',76,1.2)
            for dx in [-49,50]:
                for dy in [-11,12]: dot(dx,dy-29,5.3,'b92f2d')
            col=Y if f<245 else MINT
            by=67+key(f,(244,0),(245,6),(248,6),(252,0))
            rr(-140,37,280,76,15,'9ab8c5',NV,3.5)
            rr(-140,by-36,280,72,15,col,NV,4)
            txt(-1,by,'PRINT TERMS',25,NV,217,.7)
        elif f<453:doc_icon()
        else:
            world(-12,-7,84)
            dot(68,46,46,'50dfa9',NV,7)
            shape([(46,45),(62,61),(92,31)],None,NV,11)
def countdown(f):
    rect(0,0,450,800,grad(0,40,0,760,'95cfca','e1efda'))
    for i in range(-1,4):line((40+i*173,0),(-75+i*173,800),'79afaf',3)
    for i in range(4):line((0,160*i+8),(450,160*i+36),'79afaf',3)
    ell(226,644,192,37,'30597140')
    rr(84,483,286,159,38,'758da5',K,6)
    rr(84,464,286,130,38,'a6bace',K,6)
    rr(162,437,131,137,19,'556b83',K,5)
    panel(f,220,376,380,True)
    if 232<=f<257:
        a=window(f,232,245,248,257)
        with tx(475-184*a,607-153*a,1.55,.27):
            pointing()

def pose(f):
    # Return the original rig's motion time and the point where it holds the roll.
    # Frames 61-66 stay on the meet pose. The rig clock jumps at the zoom cut, frame 67.
    tear_x=((61,219),(69,210),(73,210),(91,192),(98,186),(106,192))
    tear_y=((61,440),(70,446),(91,440),(98,437),(106,442))
    if f<61:
        return 36+(f-32)*42/28, key(f,(32,175),(52,219)),key(f,(32,449),(52,440))
    if f<67:
        return 78, key(f,*tear_x),key(f,*tear_y)
    if f<112:
        return f+122, key(f,*tear_x),key(f,*tear_y)
    if f<164:
        return 234+(f-112)*.76,key(f,(112,192),(124,218),(128,216),(134,130),(138,144),(151,144),(163,149)),key(f,(112,442),(125,439),(134,450),(139,445),(163,446))
    if f<332:
        t=273+min(13,f-258) if f<287 else min(344,294+(f-287)*46/39)
        return t,149,446
    if f<401:
        t=key(f,(365,378),(378,398),(387,411),(400,425))
        return t,key(f,(365,149),(370,149),(376,118),(381,124),(393,125),(400,146)),key(f,(365,446),(376,452),(386,449),(400,445))
    return key(f,(401,426),(409,435),(446,467),(454,481),(467,494)),key(f,(401,146),(418,160),(453,160),(467,154)),445

def hands(f,t,x,y):
    # The torn square leaves the zoom by frame 111 (the pinch is past the frame).
    # 112-163 is the reach for another sheet. 164-200 is a different shot, square in hand.
    if f<61:
        u=key(f,(32,0),(49,.83),(57,1),(60,1))
        return 'wait',mix(481,282,u),mix(497,439,u),-.02
    if f<112:
        if t<216: return 'pinch',x+51+50*sm(t,193,211)+11*(1-sm(f,61,68)),y,0
        d=detach(t)
        return 'pinch',x+104+207*d,y-3+26*d,-.12*d
    if 118<=f<=160:
        # A second reach stops in mid-air as the AI snatches the full roll away.
        h=key(f,(118,0),(130,.94),(136,1),(149,1),(160,0))
        return 'wait',mix(480,269,h),mix(484,441,h)+11*window(f,137,144,149,157),.13*window(f,136,142,149,158)
    if 365<=f<400:
        # The robot protects the roll again. The human hand is aiming lower.
        g=sm(f,365,376)
        u=sm(f,373,379)
        v=sm(f,387,399)
        return 'pinch',mix(482,314,g)+30*u+175*v,mix(462,448,g)+129*u-37*v,.02+.24*sin(pi*u)+.21*sin(pi*v)
    if 401<=f:
        return 'one',mix(498,340,sm(f,401,409)),mix(515,437,sm(f,401,409)),0
    return 'none',0,0,0

def scene(f):
    t,x,y=pose(f)
    stall(t)
    robot(t,f)
    elbow=sm(f,127,136)
    tube([(156,462),(177-15*elbow,475+12*elbow),(x-25,y+3)],W,26,4.4)
    terminal(f)
    act,px,py,a=hands(f,t,x,y)
    if act=='pinch':pinch_back(px,py,a)
    roll(t,x,y)
    service_arm(t,x,y)
    if 258<=f<332:ticket(t)
    if 365<=f<=399:ticket(413+11*clamp((f-387)/12))
    if f>=457:ticket(484+(f-457))
    if act=='pinch':pinch_front(px,py,a)
    if act=='wait':waiting(px,py,a)
    if act=='one':one_hand(px,py)

def frame(f,Wpx=1080,overlays=True):
    global C
    H=round(Wpx*16/9)
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,Wpx,H)
    C=cairo.Context(surf)
    check_font()
    C.scale(Wpx/450,H/800)
    C.set_line_join(cairo.LINE_JOIN_ROUND);C.set_line_cap(cairo.LINE_CAP_ROUND)
    opt=cairo.FontOptions();opt.set_hint_metrics(cairo.HINT_METRICS_OFF);opt.set_hint_style(cairo.HINT_STYLE_NONE);C.set_font_options(opt)
    if f<15:first(f)
    elif f<32:interior(15+(f-15)*20/16)
    elif 164<=f<201:interior(234+(f-164)*38/36)
    elif 201<=f<258:countdown(f)
    elif 332<=f<365:
        with tx(-4,-20,1.019):interior(342+(f-332) if f<335 else 345+(f-335)*32/29)
    elif f>=468:
        from endshot import last_shot
        last_shot(f-468)
    elif 67<=f<112:
        with tx(224,409,1.90):
            C.translate(-244,-439)
            scene(f)
    elif 258<=f<287:
        with tx(225,448,2.32):
            C.translate(-206,-596)
            scene(f)
    else:
        with tx(0,-69 if f>=287 else -50):
            scene(f)
        if overlays and (113<=f<=161 or 409<=f<=457):dialogue(f)
    if overlays:header(f)
    surf.flush();return surf
def rail_label(f):
    return '1 TOKEN' if f<100 else '0 TOKENS'
def audit_rig():
    prev=None
    for f in range(32,67):
        t=pose(f)[0]
        if prev is not None and abs(t-prev)>1.5:
            raise AssertionError(f'rig time jumped inside the meet shot at frame {f}: {prev} -> {t}')
        prev=t
    if pose(60)[0]!=pose(61)[0] or pose(66)[0]!=78 or pose(67)[0]!=189:
        raise AssertionError((pose(60)[0],pose(61)[0],pose(66)[0],pose(67)[0]))
    if pose(94)[0]!=216:raise AssertionError(pose(94)[0])
    if rail_label(94)!='1 TOKEN' or rail_label(100)!='0 TOKENS':
        raise AssertionError((rail_label(94),rail_label(100)))
    lean=acting(pose(132)[0],132)[0]
    if abs(lean-(-7))>0.05:raise AssertionError(lean)
    print('rig ok')
if __name__=='__main__':audit_rig()
