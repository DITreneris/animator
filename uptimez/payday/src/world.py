"""PAYDAY x UptimeZ: one building, three cameras (test). Units: 540x960 frame units. World 1040 x 1500, 3 floors of 500."""
import payday_paths as PTH
import sys;import payday_paths as PTH;sys.path.insert(0,PTH.SRC)
from rigs import *
import math,numpy as np
import bp_set as bs, da_s8 as S8, da_set as ds, da_cups, brand
from kit import Ctx,cut,rect,ellipse,INK,FONT
sys.path.insert(0,PTH.S2+'/props')
src=open(PTH.S2+'/props/bag_sheet_v3.py').read()
ns={'math':math,'cairo':cairo,'np':np}
exec("import math,cairo\nimport kit\nfrom kit import Ctx,cut,rect,ellipse,INK\nfrom dh_cast import VELVET,VELVET_D,GOLD\n"+src[src.index('NOTE, NOTE_DK'):src.index('\ndef ',src.index('def bag('))],ns)
bundle,bag=ns['bundle'],ns['bag']
da_cups.install()
WW,FH=1040,500
SL=24                                  # slab
SH0,SH1=436,632                        # the shaft
PX,S=278,1.22                          # everyone on one mark left of the lift: the same side in every camera
FLOOR=[FH*(i+1)-SL for i in range(3)]
CW=SH1-SH0
def txt(c,t,x,y,size,col=INK,font='Inter',al='c',bold=True):
    c.select_font_face(font,0,1 if bold else 0);c.set_font_size(size);e=c.text_extents(t)
    c.set_source_rgb(*col);c.move_to(x-(e.x_advance/2 if al=='c' else 0),y);c.show_text(t)
def fill(c,x,y,w,h,col,a=1):c.set_source_rgba(*col,a);c.rectangle(x,y,w,h);c.fill()
def pull(k,x,y,w=26):
    """a drawer's pull: one straight brass bar, its middle at (x, y)"""
    c=k.c;c.set_line_cap(1)
    for col,lw in((INK,9.4),((.86,.70,.30),5.6)):c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(x-w/2+3,y);c.line_to(x+w/2-3,y);c.stroke()
    c.set_line_cap(0)
def desk(k,x,w,fl,h=112,col=ds.DESK,front=(.40,.26,.17)):
    cut(k,[(x-4,fl-h),(x+w+4,fl-h),(x+w+10,fl-h+22),(x-10,fl-h+22)],S8.DESK_TOP,shadow=False,lw=2.2)
    rect(k,x,fl-h+22,w,h-22,front,int(5720+x),shadow=False,lw=2.2)
    n=max(1,int(w//100));dw=(w-16*(n+1))/n
    for i in range(n):
        dx=x+16+i*(dw+16);rect(k,dx,fl-h+38,dw,44,ds.DESK,int(5722+dx),shadow=False,lw=1.6);pull(k,dx+dw/2,fl-h+59)
def window(k,x,y,w,h,night=True):
    c=k.c;rect(k,x-8,y-8,w+16,h+16,(.86,.83,.76),801,shadow=False,lw=2)
    fill(c,x,y,w,h,(.20,.24,.36))
    for i in range(7):
        bw=w/7;bh=h*(.35+.12*((i*37)%5));fill(c,x+i*bw,y+h-bh,bw-3,bh,(.13,.16,.26))
        for j in range(4): 
            if (i*3+j)%3: fill(c,x+i*bw+5,y+h-bh+8+j*13,4,5,(.98,.84,.52),.8)
    c.set_source_rgb(*INK);c.set_line_width(2);c.rectangle(x,y,w,h);c.stroke()
    for i in range(4):fill(c,x-4,y-3+i*8,w+8,5,(.90,.88,.82));c.set_line_width(.8);c.set_source_rgb(*INK);c.rectangle(x-4,y-3+i*8,w+8,5);c.stroke()
    rect(k,x-14,y+h+6,w+28,10,(.90,.88,.82),802,shadow=False,lw=1.8)
def pipe(c,pts,w=16,col=(.45,.50,.56)):
    c.set_line_join(1);c.set_line_cap(0)
    for cc,lw in((INK,w+4),(col,w),((.62,.67,.72),w*.22)):
        c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(*pts[0])
        for p in pts[1:]:c.line_to(*p)
        c.stroke()
def find_screen(k,x,y,w,h,glow=0.):
    c=k.c;rect(k,x-8,y-8,w+16,h+16,(.16,.17,.22),811,lw=2.2)
    fill(c,x,y,w,h,(.10,.15,.27));brand.mark(c,x+w/2-26,y+18,52,zzz=False)
    txt(c,'UPTIMEZ FIND',x+w/2,y+98,17,(1,1,1));txt(c,'100 % AI',x+w/2,y+122,14,brand.GREEN)
    fill(c,x+30,y+138,w-60,8,(.25,.31,.45));fill(c,x+30,y+138,(w-60)*(.25+.75*glow),8,brand.GREEN)
def mach(k,fl,t,stroke,lamp=0.):
    """the inside of UPTIMEZ FIND: a cabinet on the wall behind Pam, a hand pump between her and the lift, a slot into the shaft"""
    c=k.c;x0=150;top=fl-438
    rect(k,x0,top,250,438,(.36,.45,.47),821,lw=2.4);rect(k,x0+12,top+6,226,34,(.10,.15,.27),822,shadow=False,lw=1.6)
    brand.mark(c,x0+34,top+9,28,zzz=False);txt(c,'UPTIMEZ FIND',x0+72,top+30,19,(1,1,1),al='l')
    for i in range(6):fill(c,x0+22,top+190+i*13,60,5,(.22,.29,.31))
    ellipse(k,x0+212,top+150,27,27,INK,823,shadow=False,lw=0);ellipse(k,x0+212,top+150,24,24,(.96,.93,.84),823,shadow=False,lw=0)
    a=-2.4+1.6*stroke;c.set_source_rgb(.80,.16,.14);c.set_line_width(3);c.move_to(x0+212,top+150);c.line_to(x0+212+18*math.cos(a),top+150+18*math.sin(a));c.stroke()
    for bx in(x0+8,x0+242):
        for by in(top+54,top+250,fl-14):ellipse(k,bx,by,3,3,(.72,.74,.72),824,shadow=False,lw=1)
def pump(k,fl,hand,stroke):
    c=k.c;x=392
    rect(k,x-13,fl-104,26,104,(.62,.20,.16),831,shadow=False,lw=2.2);rect(k,x-20,fl-14,40,14,(.30,.32,.36),832,shadow=False,lw=2)
    rect(k,x-6,fl-122,12,22,(.70,.72,.74),833,shadow=False,lw=1.6)
    # the outlet chute into the shaft
    cut(k,[(x+10,fl-86),(SH0+16,fl-66),(SH0+16,fl-44),(x+10,fl-56)],(.72,.74,.74),shadow=False,lw=2)
    piv=(x+8,fl-122)
    for col,lw in((INK,12),((.92,.70,.22),7.5)):
        c.set_source_rgb(*col);c.set_line_width(lw);c.set_line_cap(1);c.move_to(*piv);c.line_to(*hand);c.stroke()
    ellipse(k,*piv,6,6,(.72,.74,.74),834,shadow=False,lw=1.8);c.set_line_cap(0)
def static_set(k):
    c=k.c
    fill(c,-600,-500,2300,2600,(.13,.17,.29))
    for i in range(26):
        bx=-600+i*88;bh=60+((i*53)%9)*18;fill(c,bx,-20-bh,80,bh+20,(.17,.21,.34))
    fill(c,-600,1500,2300,900,(.22,.19,.17))
    for i in range(60):ellipse(k,-560+((i*197)%2200),1530+((i*89)%330),7+(i%4)*3,5,(.30,.26,.23),i,shadow=False,lw=0)
    walls=[ds.IN_WALL,kit.WALL,(.50,.53,.55)]
    for i,w in enumerate(walls):
        y=i*FH;fill(c,0,y,WW,FH,w)
        fill(c,0,FLOOR[i]-10,WW,10,(.62,.53,.42) if i<2 else (.36,.38,.40))
        g=cairo.LinearGradient(0,y,0,y+90);g.add_color_stop_rgba(0,0,0,0,.20);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.rectangle(0,y,WW,90);c.fill()
    # top: Father
    window(k,60,70,330,190);window(k,690,70,300,190)
    S8.chair(k,PX,FLOOR[0]-400,1.0,'D')
    desk(k,690,300,FLOOR[0])
    c.save();c.translate(0,0);bag(k,842,FLOOR[0]-104,1.12,'open');c.restore()
    # office: Don; the product as the customers see it
    find_screen(k,712,FH+92,236,164)
    c.save();c.translate(1000-188*1.0,FLOOR[1]-bs.F);bs._ficus(k);c.restore()
    desk(k,690,200,FLOOR[1],h=84)
    rect(k,30,FH+80,120,86,(.98,.97,.93),841,shadow=False,lw=2);brand.mark(c,70,FH+92,40,zzz=False);txt(c,'99.9 % UPTIME',90,FH+154,11)
    # basement: what the product is
    for i in range(9):
        c.set_source_rgba(0,0,0,.10);c.set_line_width(1.6);c.move_to(0,2*FH+55*i+30);c.line_to(WW,2*FH+55*i+30);c.stroke()
    pipe(c,[(150,2*FH+240),(96,2*FH+240),(96,2*FH+18),(900,2*FH+18),(900,FH+268)],18)
    for x in(300,760):rect(k,x-5,2*FH+4,10,28,(.30,.33,.37),850,shadow=False,lw=1.4)
    c.set_source_rgb(*INK);c.set_line_width(2);c.move_to(796,2*FH);c.line_to(796,2*FH+92);c.stroke()
    g=cairo.RadialGradient(796,2*FH+108,4,796,2*FH+108,150);g.add_color_stop_rgba(0,1,.86,.5,.5);g.add_color_stop_rgba(1,1,.86,.5,0);c.set_source(g);c.arc(796,2*FH+108,150,0,7);c.fill()
    ellipse(k,796,2*FH+106,13,16,(1,.90,.60),851,shadow=False,lw=2)
    for i,(x,y) in enumerate([(700,0),(800,0),(900,0),(748,72),(850,72)]):
        rect(k,x,FLOOR[2]-72-y,94,72,(.74,.57,.38),860+i,shadow=False,lw=2);fill(c,x+40,FLOOR[2]-70-y,13,68,(.86,.74,.54))
    # slabs, outer walls, roof
    for y in(0,FH,2*FH,3*FH):
        fill(c,-14,y-SL,WW+28,SL,(.33,.29,.27));c.set_source_rgb(*INK);c.set_line_width(2.4);c.rectangle(-14,y-SL,WW+28,SL);c.stroke()
    for x in(-14,WW):fill(c,x,-SL,14,3*FH+SL,(.33,.29,.27));c.rectangle(x,-SL,14,3*FH+SL);c.set_source_rgb(*INK);c.stroke()
    # the shaft: open through every slab, two rails, floor numbers
    fill(c,SH0,-SL,CW,3*FH,(.21,.22,.27));c.set_source_rgb(*INK);c.set_line_width(3);c.rectangle(SH0,-SL,CW,3*FH);c.stroke()
    for x in(SH0+13,SH1-13):
        fill(c,x-5,-SL,10,3*FH,(.60,.62,.66));c.set_line_width(1.4);c.set_source_rgb(*INK);c.rectangle(x-5,-SL,10,3*FH);c.stroke()
        for y in range(0,3*FH-20,50):fill(c,x-9,y,18,6,(.40,.42,.47))
def lift(k,feet,dirn):
    """the platform on its rails, a cable, the counter over it, an arrow lit while it moves"""
    c=k.c;x0,x1=SH0+4,SH1-4;top=feet-404
    c.set_source_rgb(.10,.10,.12);c.set_line_width(4)
    for x in(SH0+CW/2-16,SH0+CW/2+16):c.move_to(x,-SL);c.line_to(x,top);c.stroke()
    fill(c,x0,top,x1-x0,404,(.80,.76,.66));g=cairo.RadialGradient(SH0+CW/2,top,10,SH0+CW/2,top,300);g.add_color_stop_rgba(0,1,.90,.62,.75);g.add_color_stop_rgba(1,1,.9,.62,0);c.set_source(g);c.rectangle(x0,top,x1-x0,404);c.fill()
    for y in(feet-150,):fill(c,x0+8,y,x1-x0-16,7,(.52,.54,.58))
    rect(k,x0-6,top-16,x1-x0+12,20,(.48,.50,.55),871,shadow=False,lw=2.4)
    rect(k,x0-6,feet,x1-x0+12,16,(.48,.50,.55),872,shadow=False,lw=2.4)
    for i in range(9):
        if i%2:cut(k,[(x0+i*21,feet+3),(x0+i*21+12,feet+3),(x0+i*21+6,feet+13),(x0+i*21-6,feet+13)],(.95,.74,.20),shadow=False,outline=False)
    for x in(x0,x1):
        c.set_source_rgb(*INK);c.set_line_width(4);c.move_to(x,top);c.line_to(x,feet);c.stroke()
        for y in(top+4,feet-14):rect(k,x-9,y,18,16,(.30,.32,.37),873,shadow=False,lw=1.8)
    rect(k,SH0+CW/2-34,top+12,68,26,(.15,.15,.18),874,shadow=False,lw=1.8)
    for q,d in((-1,-1),(1,1)):
        on=dirn==d;xx=SH0+CW/2+q*16;s=7
        c.move_to(xx-s,top+25-d*4);c.line_to(xx+s,top+25-d*4);c.line_to(xx,top+25+d*7);c.close_path();c.set_source_rgb(*((1,.62,.12) if on else (.32,.32,.36)));c.fill()
def rig(c,who,x,feet,s,pose=(-8,0,8,0),look=(0,0),face=None,dim=0.):
    k=Ctx(c,0)
    if who=='father':ST._canon_draw(lambda:dh_cast.father(k,x,feet,s,pose=pose,look=look))
    if who=='don':
        import don_v4 as dv
        o=dv.staff_badge;dv.staff_badge=lambda*a,**kw:None
        try:ST._canon_draw(lambda:don_ps.don(k,x,feet,s,pose=pose,look=look))
        finally:dv.staff_badge=o
    if who=='pam':ST._canon_draw(lambda:pam_mf.pam(k,x,feet,s,pose=pose,look=look,badge=False,**({'face':face} if face else {})))
    if who=='robot':
        import robot_tg as rt
        o=rt.tg_badge;rt.tg_badge=lambda*a,**kw:None
        c.push_group()
        try:robot_ps.robot(k,x,feet,s,arms=((pose[0],pose[1]),(pose[2],pose[3])))
        finally:rt.tg_badge=o
        g=c.pop_group();c.set_source(g);c.paint()
        if dim>0:c.set_source_rgba(.10,.13,.22,dim);c.mask(g)     # second in line when a person acts

def band_v2(k,x,y,s=1.,ang=0.):
    """the paper band after the money is gone: an open loop standing on its edge; its pale inside shows and nothing is in it"""
    c=k.c;V,VD=ns['VELVET'],tuple(v*.55 for v in ns['VELVET']);P=(.93,.88,.78)
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s);c.set_line_join(1)
    def shape(pts,col,lw=1.9):
        c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p) if len(p)==2 else c.curve_to(*p)
        c.close_path();c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(lw);c.stroke()
    shape([(-24,-4),(-20,-15,-9,-19,2,-19),(14,-19,24,-14,27,-6),(27,9),(22,1,13,-3,2,-3),(-9,-3,-20,1,-24,11)],P)          # the far half: the inside of the paper
    c.set_source_rgba(0,0,0,.13);c.move_to(-22,7);c.curve_to(-14,-1,16,-2,25,6);c.line_to(26,1);c.curve_to(16,-7,-14,-6,-23,2);c.close_path();c.fill()
    shape([(-24,-4),(-20,5,-9,9,2,9),(14,9,23,4,27,-6),(27,9),(23,20,14,24,2,24),(-9,24,-20,20,-24,11)],V)                    # the near half
    c.set_source_rgb(.99,.86,.60);c.set_line_width(1);c.move_to(-22,-1);c.curve_to(-16,7,-8,11,2,11);c.curve_to(12,11,20,8,25,0);c.stroke()
    ns['club_mark'](k,1,16.5,.25,micro=True)
    c.restore()
def wheel(k,x,y,r,a):
    c=k.c;ellipse(k,x,y,r,r,INK,901,shadow=False,lw=0);ellipse(k,x,y,r-3,r-3,(.92,.70,.22),902,shadow=False,lw=0);ellipse(k,x,y,r-9,r-9,(.24,.31,.33),903,shadow=False,lw=0)
    for i in range(3):
        b=a+i*2*math.pi/3;c.set_line_cap(1)
        for col,lw in((INK,8),((.92,.70,.22),4.5)):c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(x,y);c.line_to(x+(r-6)*math.cos(b),y+(r-6)*math.sin(b));c.stroke()
    ellipse(k,x,y,6,6,(.72,.74,.74),904,shadow=False,lw=1.6);c.set_line_cap(0)
def mach_v2(k,fl,t,stroke,lamp=0.):
    """v2: no gauge; the pump's rod turns the wheel on its front, and the wheel lights the row of AI lamps under the name"""
    c=k.c;x0=150;top=fl-438
    rect(k,x0,top,250,438,(.36,.45,.47),821,lw=2.4);rect(k,x0+12,top+6,226,34,(.10,.15,.27),822,shadow=False,lw=1.6)
    brand.mark(c,x0+34,top+9,28,zzz=False);txt(c,'UPTIMEZ FIND',x0+72,top+30,19,(1,1,1),al='l')
    for i in range(6):fill(c,x0+22,top+190+i*13,60,5,(.22,.29,.31))
    for bx in(x0+8,x0+242):
        for by in(top+54,top+400,fl-14):ellipse(k,bx,by,3,3,(.72,.74,.72),824,shadow=False,lw=1)
    n=round(4*stroke)
    rect(k,x0+194,top+52,44,82,(.16,.21,.24),905,shadow=False,lw=1.8)
    for i in range(4):
        on=i<n;ellipse(k,x0+216,top+122-i*20,7,7,brand.GREEN if on else (.27,.34,.36),906+i,shadow=False,lw=1.4)
    WX,WY=x0+216,top+172
    wheel(k,WX,WY,29,-2.2+2.6*stroke)
PIV=(422,160);LEV=50
def lever_hand(st):
    """the hand rides a fixed circle round the pivot, on Pam's side of the shaft"""
    a=math.radians(46-54*st);return PIV[0]-LEV*math.cos(a),FLOOR[2]-PIV[1]-LEV*math.sin(a)
def pam_ik(hand):
    """two-bone arm to the hand; of the two solutions the lower elbow (canon)"""
    X=(hand[0]-(PX-8))/S-PAMSH[0];Y=(hand[1]-FLOOR[2])/S+PAMSH[1];u,v=48,56
    d=min(math.hypot(X,Y),u+v-.5);base=math.atan2(X,Y);q=math.acos((u*u+d*d-v*v)/(2*u*d));best=None
    for sg in(-1,1):
        a1=base+sg*q;ex,ey=u*math.sin(a1),u*math.cos(a1);t=math.atan2(X-ex,Y-ey)
        if best is None or ey>best[0]:best=(ey,math.degrees(a1),math.degrees(t-a1))
    return best[1],best[2]
def pump_v2(k,fl,hand,stroke):
    """v2: a long handle on Pam's side with a red grip past her hand; a rod from it turns the wheel; a fat pipe into the machine"""
    c=k.c;x=PIV[0];piv=(x,fl-PIV[1])
    pipe(c,[(x-10,fl-38),(362,fl-38)],17,(.72,.74,.74));rect(k,352,fl-54,12,32,(.30,.32,.36),911,shadow=False,lw=1.8)
    a=-2.2+2.6*stroke;pin=(366+20*math.cos(a),fl-438+172+20*math.sin(a));dx,dy=hand[0]-piv[0],hand[1]-piv[1];L=math.hypot(dx,dy)
    m=(piv[0]+dx*.42,piv[1]+dy*.42);c.set_line_cap(1)
    for col,lw in((INK,10),((.72,.74,.74),6)):c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(*pin);c.line_to(*m);c.stroke()
    ellipse(k,*pin,5.5,5.5,(.92,.70,.22),912,shadow=False,lw=1.6)
    rect(k,x-12,fl-140,24,140,(.62,.20,.16),831,shadow=False,lw=2.2);rect(k,x-20,fl-14,40,14,(.30,.32,.36),832,shadow=False,lw=2)
    rect(k,x-6,fl-162,12,26,(.70,.72,.74),833,shadow=False,lw=1.6)
    cut(k,[(x+10,fl-86),(SH0+16,fl-74),(SH0+16,fl-50),(x+10,fl-56)],(.72,.74,.74),shadow=False,lw=2)
    e=(piv[0]+dx*(1+30/L),piv[1]+dy*(1+30/L));g=(hand[0]-dx*10/L,hand[1]-dy*10/L);c.set_line_cap(1)
    for col,lw in((INK,12),((.92,.70,.22),7.5)):c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(*piv);c.line_to(*e);c.stroke()
    for col,lw in((INK,16),((.80,.20,.15),11)):c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(*g);c.line_to(*e);c.stroke()
    ellipse(k,*m,4.5,4.5,(.72,.74,.74),835,shadow=False,lw=1.6);ellipse(k,*piv,7,7,(.72,.74,.74),834,shadow=False,lw=1.8);c.set_line_cap(0)
PAMSH=(42.5,217.5)
def pam_hand(a1,a2):
    d=lambda a:(math.sin(math.radians(a)),math.cos(math.radians(a)))
    x=PAMSH[0]+48*d(a1)[0]+56*d(a1+a2)[0];y=-PAMSH[1]+48*d(a1)[1]+56*d(a1+a2)[1]
    return PX-8+S*x,FLOOR[2]+S*y
if __name__=='__main__':print('ok')
