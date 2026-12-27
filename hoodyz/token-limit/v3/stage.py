"""Token Limit v3: set, props, cast on their marks. 1080x1920. Hoody, MY AI, faces: the series' own code; hands: Gemini cuts."""
import sys,os,cairo,random
from math import *
import numpy as np
from PIL import Image
sys.dont_write_bytecode=True
S1=os.path.dirname(os.path.abspath(__file__))+'/'; R=os.path.dirname(os.path.dirname(S1[:-1]))+'/'; O=S1+'build/'; os.makedirs(O,exist_ok=True)
for p in ('perfect-date/characters','perfect-date',''): sys.path.insert(0,R+p)
os.chdir(R+'perfect-date')
import render as RD, kit as K, faces_lib, myai as A
sys.path.insert(0,S1); os.chdir(S1); import cartoon as d
from kit import INK,WHITE,NAVY,rr,ell,fs,limb,txt,hx
CUFF=hx('15203a'); SK=K.SKIN
HXX,SEAT,HS=265,1330,1.45; RX,RGY,RS=878,1590,1.55; FLOOR=1470; HOLD=(585,1185); DOOR=(712,470,1100,1545)
# ---- eyelids that never paint over the hair (same fix as v2's canon.py)
_eye=K.eye_open
def eye(c,q,gx,big=False,lid=0,narrow=False):
    if not lid: return _eye(c,q,gx,big,lid,narrow)
    y=8-34+34*lid; c.save(); c.rectangle(-140,y,280,120); c.clip(); _eye(c,q,gx,False,0,narrow); c.restore()
    c.move_to(q*42-26+gx*.3,y); c.line_to(q*42+26+gx*.3,y); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
K.eye_open=eye
# ---- hands
L=R+'assets/hands-gemini-v1/'; G=S1+'gem/'
HD={'palm':(L+'hoody_H6_bold.png',(500,246),pi,.40),'reach':(L+'hoody_H8_bold.png',(420,190),pi,.41),'fist':(L+'hoody_H12_bold.png',(385,205),pi,.37),
    'point':(G+'point_front.png',(1693,1992),atan2(-.67,-.56),.088),'pinchB':(G+'pinch_back.png',(1831,1265),atan2(-.42,-.555),.088),'pinchF':(G+'pinch_front.png',(1831,1265),atan2(-.42,-.555),.088),'cornerB':(G+'corner_back.png',(918,1090),-pi/2-.12,.155),'cornerF':(G+'corner_front.png',(918,1090),-pi/2-.12,.155)}
_c={}
def png(f):
    if f not in _c:
        a=np.array(Image.open(f).convert('RGBA')).astype(float); a[...,:3]*=a[...,3:]/255; b=a[...,[2,1,0,3]].astype(np.uint8).copy(); _c[f]=(cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,b.shape[1],b.shape[0]),b)
    return _c[f][0]
def hand(c,k,at,ang,mir=False,z=1.):
    f,w,b,s=HD[k]; s*=z; c.save(); c.translate(*at); c.rotate(ang-((pi-b) if mir else b)); c.scale(-s if mir else s,s); c.translate(-w[0],-w[1])
    if k=='pinchB': c.rectangle(.240*2220,0,3000,3000); c.rectangle(0,.345*2220,.240*2220,3000); c.clip()      # no loose index tip
    c.set_source_surface(png(f)); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
    if k=='pinchF':                                                              # the index finger's tip, closed: the cut-out left it ragged
        q=lambda x,y:((x-1000)*4.625,y*4.625); c.new_path(); c.move_to(*q(1113,186)); c.curve_to(*q(1103,166),*q(1108,146),*q(1127,143)); c.curve_to(*q(1140,141),*q(1152,148),*q(1163,156)); path=c.copy_path(); c.line_to(*q(1160,172)); c.line_to(*q(1126,182)); c.close_path(); c.set_source_rgb(*SK); c.fill(); c.append_path(path); c.set_source_rgb(*INK); c.set_line_width(36); c.stroke()
    c.restore()
def ik(a,b,l1,l2,side):
    dx,dy=b[0]-a[0],b[1]-a[1]; r=hypot(dx,dy); m=min(r,l1+l2-1); u=atan2(dy,dx); g=acos(max(-1,min(1,(l1*l1+m*m-l2*l2)/(2*l1*m)))); e=(a[0]+l1*cos(u+side*g),a[1]+l1*sin(u+side*g)); k=m/r; return e,(a[0]+dx*k,a[1]+dy*k)
def sleeve(c,sh,wr,side,cuff=True,k=1.):
    e,w=ik(sh,wr,124*HS*k,116*HS*k,side); limb(c,[sh,e,w],44*HS,NAVY); a=atan2(w[1]-e[1],w[0]-e[0])
    if cuff: c.save(); c.translate(*w); c.rotate(a); rr(c,-26,-38,34,76,12); fs(c,CUFF,7); c.restore()
    return w,a
STR=.76; BEND=.30                                                    # Hoody's reaching arm is drawn straighter; the hand turns at most 17 degrees off the forearm
def follow(a,ang): d=atan2(sin(ang-a),cos(ang-a)); return a+max(-BEND,min(BEND,d))
BLUSH=[1.]; SQ=[.60]                                               # shame: red cheeks, knees pressed together, the hoodie pulled down
def hoody(c,expr,arms,gaze=0,blink=False,lean=0.,after=None):
    """arms: two functions (c, shoulder), screen left then right; drawn in the rig's own order, under the head"""
    n=[0]; keep=K.arm,RD.JEANS
    def arm(c_,P,s_,*a,**k):
        if n[0]==0: hem(c_)
        f=arms[n[0]]; n[0]+=1; f and f(c_,P[0])
    hd=K.hoodyz_head
    def head(c_,x,y,z,**k): hd(c_,x,y,z,**k); blush(c_,x,y,z)
    K.arm=arm; K.hoodyz_head=head; RD.JEANS=SK; lm,el=RD.limb,RD.ell                      # the body leans, the feet stay on the floor
    def flat(fn):
        def g(c_,*a,**k): c_.save(); c_.translate(HXX,SEAT); c_.rotate(-lean); c_.translate(-HXX,-SEAT); fn(c_,*a,**k); c_.restore()
        return g
    kx=lambda x,y: HXX+(x-HXX)*(SQ[0] if y<SEAT+60 else 1.12)          # knees in, feet out
    RD.limb=flat(lambda c_,P,w,col: lm(c_,[(kx(*p),p[1]) for p in P],w,col)); RD.ell=flat(lambda c_,x,y,a,b: el(c_,kx(x,y),y,a,b))
    try: RD.hoody(c,HXX,SEAT,HS,expr=expr,pose='sit',arms=('rest','rest'),gaze=gaze,blink=blink,rot=lean)
    finally: K.arm,RD.JEANS=keep; K.hoodyz_head=hd; RD.limb,RD.ell=lm,el
    pants(c)
def hem(c):
    x,y=HXX,SEAT; c.new_path(); c.move_to(x-116,y-70); c.line_to(x+116,y-70); c.curve_to(x+128,y,x+104,y+40,x+72,y+58); c.curve_to(x+30,y+74,x-30,y+74,x-72,y+58); c.curve_to(x-104,y+40,x-128,y,x-116,y-70); c.close_path(); c.set_source_rgb(*NAVY); c.fill()
    c.move_to(x-122,y-30); c.curve_to(x-120,y+14,x-104,y+40,x-72,y+58); c.curve_to(x-30,y+74,x+30,y+74,x+72,y+58); c.curve_to(x+104,y+40,x+120,y+14,x+122,y-30); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    for a,b in((-30,26),(6,34),(44,24)): c.move_to(x+a,y+b-44); c.curve_to(x+a-6,y+b-24,x+a-12,y+b-10,x+a-20,y+b); c.set_source_rgb(*hx('10182e')); c.set_line_width(6); c.stroke()
def blush(c,x,y,z):
    k=BLUSH[0]
    if not k: return
    for q in(-1,1):
        ell(c,x+q*66*z,y+47*z,25*z*(.8+.2*k),14*z*(.8+.2*k)); c.set_source_rgba(1,.36,.38,.62*k); c.fill()
        for i in(-1,0,1): c.move_to(x+q*66*z+i*11*z+4*z,y+41*z); c.line_to(x+q*66*z+i*11*z-4*z,y+53*z); c.set_source_rgba(.80,.16,.22,.8*k); c.set_line_width(3.4*z); c.stroke()
def cover(q):
    """one hand keeps the hoodie pulled down over his lap"""
    def f(c,sh): w,a=sleeve(c,sh,(HXX+q*126,SEAT-34),-q,False,.72); hand(c,'fist',(w[0],w[1]-2),follow(a,pi/2+q*.16),q>0,.84)
    return f
def pants(c):
    x,y=HXX,SEAT+222; c.new_path(); c.move_to(x-128,y+18); c.curve_to(x-150,y-24,x-118,y-44,x-96,y-36); c.curve_to(x-70,y-58,x-34,y-44,x-24,y-22); c.curve_to(x-8,y-12,x+10,y-12,x+24,y-22); c.curve_to(x+36,y-46,x+74,y-56,x+98,y-36); c.curve_to(x+122,y-44,x+150,y-20,x+128,y+18); c.curve_to(x+90,y+34,x+40,y+18,x,y+26); c.curve_to(x-40,y+18,x-90,y+34,x-128,y+18); c.close_path(); fs(c,hx('3b5b8c'),8)
    for q in(-1,1):
        for a,b in(((40,-24),(92,-8)),((58,4),(112,0)),((34,2),(56,10))): c.move_to(x+q*a[0],y+a[1]); c.curve_to(x+q*(a[0]+15),y+a[1]+10,x+q*(b[0]-15),y+b[1]+8,x+q*b[0],y+b[1]); c.set_source_rgb(*hx('243c63')); c.set_line_width(5); c.stroke()
def knee(q):
    def f(c,sh): w,_=sleeve(c,sh,(HXX+q*122,SEAT+4),-q,False,.86); hand(c,'fist',(w[0],w[1]-4),pi/2+.1*q,q>0,.9)      # elbow always outward, never across the body
    return f
# ---- set
def poly(c,P,f,w=7): c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); fs(c,hx(f) if isinstance(f,str) else f,w)
def wall(c):
    g=cairo.LinearGradient(0,0,0,FLOOR); g.add_color_stop_rgb(0,*hx('def7f2')); g.add_color_stop_rgb(1,*hx('b2dfda')); c.set_source(g); c.paint()
    c.set_line_width(5)
    for y in range(-30,FLOOR,170): c.move_to(-900,y); c.line_to(2000,y); c.set_source_rgb(*hx('97cdc8')); c.stroke()
    for x in range(-820,2000,170): c.move_to(x,-900); c.line_to(x,FLOOR); c.set_source_rgb(*hx('97cdc8')); c.stroke()
    c.rectangle(-900,FLOOR-34,3000,34); c.set_source_rgb(*hx('6ba8a7')); c.fill()
    c.rectangle(-900,FLOOR,3000,1500); c.set_source_rgb(*hx('cfe6df')); c.fill()
    c.move_to(-900,FLOOR); c.line_to(2000,FLOOR); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.set_line_width(4)
    for i in range(-6,13): c.move_to(540+(i*180-540)*1.,FLOOR+3); c.line_to(540+(i*180-540)*1.9,2300); c.set_source_rgb(*hx('a9cfc9')); c.stroke()
    for y in(1540,1650,1800): c.move_to(-900,y); c.line_to(2000,y); c.stroke()
def ball(c,x,y,r,seed):
    q=random.Random(seed); P=[(x+cos(a*2*pi/9)*r*q.uniform(.84,1.1),y+sin(a*2*pi/9)*r*q.uniform(.78,1.0)) for a in range(9)]; poly(c,P,'fffefb',4)
    for i in range(2): a=q.uniform(0,6.28); c.move_to(x+cos(a)*r*.1,y+sin(a)*r*.1); c.line_to(x+cos(a)*r*.62,y+sin(a)*r*.55); c.set_source_rgb(*hx('b9c6d2')); c.set_line_width(4); c.stroke()
LINE=[INK]
def sheet(c,x,y,s,rot=0,bend=.0,curl=0.,lw=6):
    """one soft square: every edge is a curve, one corner may hang; never see-through"""
    h=s/2; b=bend*s; k=curl*s; c.save(); c.translate(x,y); c.rotate(rot); c.new_path(); c.move_to(-h,-h); c.curve_to(-h*.4,-h-b,h*.3,-h+b,h,-h); c.curve_to(h+b*.7,-h*.3,h-b*.6,h*.3,h-k*.2,h-k*.2); c.curve_to(h*.3,h-b,-h*.3,h+b,-h,h); c.curve_to(-h-b*.6,h*.3,-h+b*.7,-h*.3,-h,-h); c.close_path(); path=c.copy_path(); fs(c,hx('fffefb'),lw)
    c.save(); c.new_path(); c.append_path(path); c.clip()
    for i in range(6):
        for j in range(6): ell(c,-h+s*(i+.5)/6+(s*.06 if j%2 else -s*.02),-h+s*(j+.5)/6+b*.6*sin(i),s*.017,s*.017); c.set_source_rgb(*hx('c3d1db')); c.fill()
    c.move_to(-h,h*.25); c.curve_to(-h*.3,h*.25-b*1.4,h*.4,h*.35+b*1.4,h,h*.1); c.line_to(h,h*.42); c.curve_to(h*.4,h*.6+b,-h*.3,h*.45-b,-h,h*.42); c.close_path(); c.set_source_rgba(.6,.72,.8,.22 if bend else 0); c.fill(); c.restore()
    if curl: c.new_path(); c.move_to(h-k*1.5,h-k*.1); c.curve_to(h-k*.9,h-k*1.2,h-k*.6,h-k*1.2,h-k*.1,h-k*1.5); c.curve_to(h-k*.9,h-k*1.7,h-k*1.7,h-k*1.0,h-k*1.5,h-k*.1); c.close_path(); fs(c,hx('dbe5ec'),lw*.8)
    c.restore()
SCR=[False]
def roll(c,x,y,rad,w=112,tail=True,rot=0,core=25,ph=0.):
    """axis across; rad = core means a bare tube"""
    c.save(); c.translate(x,y); c.rotate(rot); e=.42; bare=rad<=core+1; col=hx('d39a5f') if bare else hx('fffefb'); r=rad
    if tail and not bare: c.new_path(); c.move_to(-w*.5,r*.35); c.line_to(w*.5,r*.35); c.curve_to(w*.54,r*1.1,w*.44,r+26,w*.5,r+62); c.curve_to(w*.2,r+54,-w*.2,r+72,-w*.5,r+62); c.curve_to(-w*.56,r+30,-w*.44,r+10,-w*.5,r*.35); c.close_path(); fs(c,hx('f4f8fa'),6)
    c.new_path(); c.save(); c.translate(w/2,0); c.scale(e,1); c.arc(0,0,r,-pi/2,pi/2); c.restore(); c.line_to(-w/2,r); c.line_to(-w/2,-r); c.close_path(); fs(c,col,7)
    if bare:
        for i in [((q/3.+ph)%1.)*1.05-.45 for q in range(3)]: c.move_to(i*w,-r+2); c.curve_to(i*w+20,-r*.3,i*w+4,r*.4,i*w+20,r-3); c.set_source_rgb(*hx('a87440')); c.set_line_width(4); c.stroke()
        if SCR[0]: poly(c,[(w*.05,-r*.2),(w*.32,-r*.45),(w*.30,r*.05),(w*.2,r*.02),(w*.16,r*.35),(w*.08,r*.1)],'fffefb',3)
    ell(c,-w/2,0,r*e,r); fs(c,hx('c98f55') if bare else hx('fffefb'),7)
    if not bare:
        for k in(.8,.62): 
            if r*k>core+6: ell(c,-w/2,0,r*k*e,r*k); c.set_source_rgb(*hx('ccd8e0')); c.set_line_width(4); c.stroke()
        ell(c,-w/2,0,core*e,core); fs(c,hx('c98f55'),6)
    ell(c,-w/2,0,core*e*.55,core*.6); c.set_source_rgb(*hx('6b4528')); c.fill(); c.restore()
PH=[0.]
def holder(c,tube=True):
    x,y=HOLD; rr(c,x-78,y-74,156,104,16); c.set_source_rgba(.2,.4,.42,.25); c.translate(8,10); c.fill(); c.translate(-8,-10)
    rr(c,x-78,y-74,156,92,16); fs(c,hx('c9d8e1'),7)
    if tube: roll(c,x+4,y+20,32,108,False,core=32,ph=PH[0])
    for q in(-1,1): rr(c,x+q*70-13,y-50,26,92,12); fs(c,hx('e6eff4'),7)
def toilet(c):
    x=HXX; ell(c,x+14,1600,190,26); c.set_source_rgba(.15,.35,.36,.22); c.fill()
    rr(c,x-212,985,424,330,34); fs(c,hx('f7fbfc'),9); rr(c,x-226,958,452,54,22); fs(c,hx('ffffff'),9); rr(c,x+120,934,66,28,12); fs(c,hx('b9c9d3'),7)     # cistern, its lid, the button
    c.new_path(); c.move_to(x-196,SEAT+24); c.curve_to(x-190,SEAT+150,x-120,SEAT+170,x-112,1592); c.line_to(x+112,1592); c.curve_to(x+120,SEAT+170,x+190,SEAT+150,x+196,SEAT+24); c.close_path(); fs(c,hx('f7fbfc'),9)
    c.move_to(x+150,SEAT+60); c.curve_to(x+138,SEAT+130,x+96,SEAT+160,x+88,1580); c.set_source_rgb(*hx('c5d6df')); c.set_line_width(14); c.stroke()
    ell(c,x,SEAT+14,216,46); fs(c,hx('ffffff'),9); ell(c,x,SEAT+8,150,26); fs(c,hx('d3e1e8'),6)
def doorway(c,pile=0,fly=(),closed=False,seed=3):
    x0,y0,x1,y1=DOOR; 
    if closed:
        rr(c,x0-26,y0-30,x1-x0+200,FLOOR-y0+100,10); fs(c,hx('8fa9b8'),8); c.rectangle(x0,y0,x1-x0+20,y1-y0-26); fs(c,hx('3db3ad'),8)
        rr(c,x0+40,y0+60,x1-x0-110,380,16); c.set_source_rgb(*hx('2f9a95')); c.set_line_width(8); c.stroke(); rr(c,x0+40,y0+500,x1-x0-110,440,16); c.stroke()
        rr(c,x0+22,y0+440,30,86,12); fs(c,hx('dbe8ee'),6); limb(c,[(x0+38,y0+480),(x0+118,y0+480)],14,hx('dbe8ee')); c.rectangle(x0,y1-24,x1-x0+20,24); c.set_source_rgb(*hx('274a55')); c.fill(); return
    rr(c,x0-26,y0-30,x1-x0+200,FLOOR-y0+100,10); fs(c,hx('8fa9b8'),8); c.save(); c.rectangle(x0,y0,x1-x0+160,y1-y0+4); c.clip()
    c.rectangle(x0,y0,600,1200); c.set_source_rgb(*hx('ffdf9e')); c.fill(); c.rectangle(x0,1440,600,300); c.set_source_rgb(*hx('d9a968')); c.fill(); c.rectangle(x0,1408,600,32); c.set_source_rgb(*hx('f2c47c')); c.fill()
    if pile:
        q=random.Random(seed); top=1545-pile; y=1545.; k=0
        rows=[]; yy=top
        while yy<1600: rows.append(yy); yy+=58
        for yy in rows:
            f=min(1,.45+(yy-top)/max(1,pile)*.9)
            for i in range(8):
                x=890+(i-3.5)*74*f+q.uniform(-14,14)
                if q.random()<.85: sheet(c,x,yy+q.uniform(-8,8),96,q.uniform(-.9,.9),.10,.0,4)
                else: ball(c,x,yy+q.uniform(-8,8),52,q.random())
    c.restore(); c.rectangle(x0,y0,x1-x0+160,y1-y0+4); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for f in fly: sheet(c,*f)
def robot(c,eye,arms,look=(0,0),turn=-.35,tilt=0,rot=0,x=RX,talk=0,front=None):
    ell(c,x,RGY+4,110,16); c.set_source_rgba(.15,.3,.32,.25); c.fill(); A.myai(c,x,RGY,RS,eye=eye,arms=arms,look=look,turn=turn,tilt=tilt,rot=rot,talk=talk)
def rh(q,pose,x=RX): return A.hand_at(x,RGY,RS,q,pose)
def mitt(c,p,q=1): ell(c,p[0],p[1],33,33); fs(c,WHITE,9); ell(c,p[0]+q*-20,p[1]-22,14,14); fs(c,WHITE,7)
BW=[417.,1.]
def bar(c,label):
    n=int(label.split()[0]) if label else 0; keep=d.rr,d.txt
    if not label: d.rr=lambda x,*a,**k: None if x==288 else keep[0](x,a[0],258 if x==16.5 else a[1],*a[2:],**k); d.txt=lambda x,*a,**k: None if x==356 else keep[1](x,*a,**k)
    elif BW[0]<416: d.rr=lambda x,*a,**k: (None if BW[0]<400 else keep[0](x,*a,**k)) if x==288 else keep[0](x,a[0],BW[0] if x==16.5 else a[1],*a[2:],**k); d.txt=lambda x,*a,**k: (None if BW[0]<400 else keep[1](x,*a,**k)) if x==356 else keep[1](x,*a,**k)
    d.Y='ffcf1f' if n>20 or label=='0 TOKENS ' else ('ff9a3c' if n>1 else 'ff5a4a'); d.C=c; d.rail_label=lambda f:label; c.save(); c.identity_matrix(); c.scale(2.4,2.4); d.use_font(); d.header(200); c.restore(); d.rr,d.txt=keep
def bubble(c,lines,x,y,w,h,tip,base,size=54):
    c.new_path(); c.move_to(base[0]-24,y+h-20); c.line_to(*tip); c.line_to(base[0]+30,y+h-20); c.close_path(); fs(c,WHITE,8); rr(c,x,y,w,h,34); fs(c,WHITE,8)
    c.new_path(); c.move_to(base[0]-19,y+h-14); c.line_to(tip[0]+(base[0]-tip[0])*.12,tip[1]-(tip[1]-y-h)*.12); c.line_to(base[0]+25,y+h-14); c.close_path(); c.set_source_rgb(1,1,1); c.fill()
    for i,l in enumerate(lines): txt(c,l,x+w/2,y+h*(i+.5)/len(lines)*.88+h*.06,size,NAVY,lw=0)

def leaned(p,a):
    """screen point -> the leaning figure's own space"""
    x,y=p[0]-HXX,p[1]-SEAT; return (HXX+x*cos(a)+y*sin(a),SEAT-x*sin(a)+y*cos(a))
def sweat(c,x,y,k=1.): c.new_path(); c.move_to(x,y-26*k); c.curve_to(x+6*k,y-8*k,x+17*k,y+2*k,x+15*k,y+13*k); c.curve_to(x+12*k,y+29*k,x-12*k,y+29*k,x-15*k,y+13*k); c.curve_to(x-17*k,y+2*k,x-6*k,y-8*k,x,y-26*k); c.close_path(); fs(c,hx('8fd8ff'),6)
def swish(c,*L):
    for P in L: c.move_to(*P[0]); c.curve_to(*P[1],*P[2],*P[3]); c.set_source_rgb(*hx('3d676d')); c.set_line_width(7); c.stroke()
