"""PAYDAY x UptimeZ: the Client's floor and Father's floor, key stills (rig hands; Gemini hands come later)."""
import payday_paths as PTH
import motion_test3 as M
from motion_test3 import *
import inspect,world,client_ob,shots
from PIL import Image
# ---- the set: no FIND screen, the owner's tool board behind the Client
def toolboard(k):
    c=k.c;x,y,w,h=176,FH+64,244,150;rect(k,x,y,w,h,(.80,.67,.47),1201,shadow=False,lw=2.4)
    c.set_source_rgba(.35,.25,.15,.45)
    for i in range(15):
        for j in range(9):c.new_path();c.arc(x+12+i*15.7,y+11+j*16,1.7,0,7);c.fill()
    def st(p,w_,col):
        c.set_line_cap(1)
        for cc,lw in((INK,w_+4),(col,w_)):c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.stroke()
        c.set_line_cap(0)
    for i,l in enumerate((74,62,52)):                                      # three spanners, big to small
        X=x+20+i*19;st([(X,y+30),(X,y+22+l)],6,(.72,.74,.78));ellipse(k,X,y+27,9,9,(.72,.74,.78),1210+i,shadow=False,lw=2);ellipse(k,X,y+24,3.6,4.5,(.80,.67,.47),1213+i,shadow=False,lw=1.4)
    st([(x+214,y+26),(x+214,y+92)],7,(.55,.34,.18));cut(k,[(x+194,y+18),(x+232,y+18),(x+232,y+36),(x+194,y+36)],(.62,.64,.68),shadow=False,lw=2)
src=inspect.getsource(world.static_set).replace("find_screen(k,712,FH+92,236,164)","window(k,712,FH+78,250,170);TB(k)").replace("c.save();c.translate(0,0);bag(k,842,FLOOR[0]-104,1.12,'open');c.restore()","pass")
g=dict(world.__dict__,TB=toolboard);exec(src,g);shots.static_set=g['static_set'];shots._static.clear()
# ---- props
def lamp(k,x,y,on,ang=0.):
    """a desk lamp, canon colours; (x, y) = the base on the desk; its joint is at (x, y-62)"""
    c=k.c;R_=(.80,.20,.16)
    rect(k,x-24,y-9,48,10,R_,1301,shadow=False,lw=2.2)
    J=(x,y-62);H=(x+34*math.sin(.35+ang)-0,y-62-46*math.cos(.35+ang))
    for a,b in(((x,y-8),J),(J,H)):
        for cc,lw in((INK,9),((.62,.64,.68),5)):c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(*a);c.line_to(*b);c.stroke()
    if on:
        gg=cairo.RadialGradient(H[0]-20,H[1]+26,4,H[0]-20,H[1]+26,120);gg.add_color_stop_rgba(0,1,.92,.55,.85);gg.add_color_stop_rgba(1,1,.92,.55,0);c.set_source(gg);c.arc(H[0]-20,H[1]+26,120,0,7);c.fill()
    c.save();c.translate(*H);c.rotate(.55+ang)
    ellipse(k,0,25,12,11,(1,.93,.58) if on else (.80,.82,.84),1303,shadow=False,lw=2)
    cut(k,[(-9,-12),(9,-12),(30,22),(-30,22)],R_,shadow=False,lw=2.4);c.restore()
    ellipse(k,*J,7,7,(.62,.64,.68),1304,shadow=False,lw=2);return J,H
def screwdriver(k,tip,hand):
    c=k.c;dx,dy=hand[0]-tip[0],hand[1]-tip[1];L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
    def ln(a,b,w,col):
        for cc,lw in((INK,w+4),(col,w)):c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(tip[0]+ux*a,tip[1]+uy*a);c.line_to(tip[0]+ux*b,tip[1]+uy*b);c.stroke()
    c.set_line_cap(1);ln(0,L-8,3.6,(.78,.80,.84));ln(L-14,L+34,13,(.95,.74,.20));c.set_line_cap(0)
def pen(k,tip,ang,s=1.):
    c=k.c;c.save();c.translate(*tip);c.rotate(ang);c.scale(s,s);c.set_line_cap(1)
    for cc,lw,a,b in((INK,10,-4,-46),((.16,.16,.19),6,-6,-46),((.88,.72,.30),6,-18,-20),((.88,.72,.30),2.4,-30,-44)):c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(0,a);c.line_to(0,b);c.stroke()
    c.set_line_cap(0);c.restore()
def contract(k,x,y,ang=0.,s=1.,signed=False):
    c=k.c;c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s)
    rect(k,-37,-46,74,92,(.55,.36,.20),1401,lw=2.4);rect(k,-31,-37,62,78,(.99,.98,.94),1402,shadow=False,lw=1.8);rect(k,-15,-54,30,14,(.70,.72,.76),1403,shadow=False,lw=2)
    c.set_source_rgb(.62,.63,.68);c.set_line_width(3)
    for i,l in enumerate((44,50,38,46)):c.move_to(-24,-24+i*9.5);c.line_to(-24+l,-24+i*9.5);c.stroke()
    c.set_source_rgb(*INK);c.set_line_width(1.8);c.move_to(-22,30);c.line_to(24,30);c.stroke()
    if signed:c.set_source_rgb(.10,.18,.55);c.set_line_width(3);c.set_line_cap(1);c.move_to(-20,27);c.curve_to(-14,6,-8,14,-10,27);c.curve_to(-4,10,2,12,2,25);c.curve_to(8,14,14,18,24,20);c.stroke();c.set_line_cap(0)
    c.restore()
def chest(k,x,fl,full):
    c=k.c;X,Y=x+4,fl-158;rect(k,X-24,Y,48,46,(.55,.58,.63),1501,shadow=False,lw=2.4);fill(c,X-18,Y+6,36,34,(.10,.13,.20))
    if full:c.save();c.rectangle(X-18,Y+6,36,34);c.clip();bundle(k,X,Y+46,.62);c.restore()
    c.set_source_rgba(1,1,1,.35);c.set_line_width(3);c.move_to(X-12,Y+30);c.line_to(X+2,Y+10);c.stroke()
    c.set_source_rgb(*INK);c.set_line_width(2);c.rectangle(X-18,Y+6,36,34);c.stroke()
def reach(k,p,q,claw=True):
    """the robot's telescope from its hand p to q"""
    c=k.c;c.set_line_cap(1);P=lambda a:(p[0]+(q[0]-p[0])*a,p[1]+(q[1]-p[1])*a)
    for i,w in enumerate((14,10.5,7.5)):
        for col,lw in((INK,w+4),(((.66,.70,.76),(.52,.56,.62))[i%2],w)):c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(*P(i/3));c.line_to(*P((i+1)/3));c.stroke()
    c.set_line_cap(0);ellipse(k,*q,9,9,(.30,.33,.39),1601,shadow=False,lw=2.2)
def robot(k,feet,arm=None,full=None,note_=True,rb=24):
    """returns its screen-left hand; the raised arm is drawn with the body"""
    import robot_tg as rt
    x=SH0+CW/2+rb;c=k.c;a=arm or (-8,0);o,rt.tg_badge=rt.tg_badge,lambda*a_,**kw:None
    if note_:c.save();c.translate(562,feet-3);c.scale(1.5,.62);note(k,0,0,1.);c.restore()
    c.push_group();h=robot_ps.robot(k,x,feet,1.08,arms=(a,(8,0)));rt.tg_badge=o
    gg=c.pop_group();c.set_source(gg);c.paint();c.set_source_rgba(.10,.13,.22,.16);c.mask(gg)
    if full is not None:chest(k,x,feet,full)
    return h['hands'][0]
def stack(k,feet,n):
    for i in range(n):q,row=PYR[i];bundle(k,SH0+33+q*30,feet-row*64,1.16)
def pile6(k,feet,n):
    for i in range(min(n,6)):
        q,row=PYR[i];bundle(k,SH0+33+q*30,feet-row*64,1.16)
# ---- the Client: both hands busy, his arms never cross
CS,CX,CF=.93,300,0
def aim(tx,ty,side,fl):
    """angles that bring one hand to a world point (search on the rig itself)"""
    import scipy.optimize as so
    kk=Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,4,4)),0)
    sx=CX+side*client_ob.SH[0]*CS;sy=fl+client_ob.SH[1]*CS;a=client_ob.ik(side*client_ob.SH[0],client_ob.SH[1],(tx-CX)/CS,(ty-fl)/CS,client_ob.LN1,client_ob.LN2,side);best=None
    for _ in range(3):
        for d1 in(-6,-3,0,3,6):
            for d2 in(-6,-3,0,3,6):
                b=(a[0]+d1,a[1]+d2);p=(b+(8,0)) if side<0 else ((-8,0)+b);h=client_ob.client(kk,CX,fl,CS,pose=p,badge=False)['hands'][0 if side<0 else 1];e=math.dist(h,(tx,ty))
                if best is None or e<best[0]:best=(e,b)
        a=best[1]
    return best
_A={}
def client(c,fl,L,Rr,face='confident',look=(0,0),rows=('grab','pinch')):
    k=Ctx(c,0);key=(L,Rr,fl)
    if key not in _A:_A[key]=(aim(L[0],L[1],-1,fl),aim(Rr[0],Rr[1],1,fl));print('client reach error',[round(q[0],1) for q in _A[key]])
    (e1,a),(e2,b)=_A[key];o=[]
    def f():
        client_ob.CANON_HANDS[0]=rows;o.append(client_ob.client(k,CX,fl,CS,pose=tuple(a)+tuple(b),face=face,look=look,badge=False,roll=False))
    ST._canon_draw(f);return o[0]
def LHAND(fl):return(219,fl-172)
LOOK=(-.55,1.5)
def client_floor(c,ph):
    k=Ctx(c,0);fl=FLOOR[1];top=fl-112
    c.save();c.rectangle(0,FH,SH0,fl-FH-90);c.clip()
    LH,RH={'arrive':(LHAND(fl),(374,fl-150)),'sign':(LHAND(fl),(410,fl-168)),'lit':((212,fl-152),(376,fl-150))}[ph]
    if ph=='lit':pass
    client(c,fl,LH,RH,face={'arrive':'suspicious','sign':'suspicious','lit':'warm'}[ph],look=LOOK if ph!='lit' else (-.4,1.2),rows=('fist' if 0 else 'grab','pinch' if ph=='sign' else 'quiet'));c.restore()
    desk(k,150,250,fl)
    J,H=lamp(k,262,top+10,ph=='lit',.12)
    if ph!='lit':screwdriver(k,(J[0]-5,J[1]-1),(LH[0]+8,LH[1]+4));c.save();c.new_path();c.arc(LH[0]+2,LH[1]+6,22,0,7);c.clip();client(c,fl,LH,RH,face='suspicious',look=LOOK,rows=('grab','quiet'));c.restore()
    return top
def lift_scene(c,floor,arm,n,full=None,dirn=0):
    k=Ctx(c,0);feet=FLOOR[floor];lift(k,feet,dirn);h=robot(k,feet,arm,full);pile6(k,feet,n);return k,h
def client_still(c,ph):
    fl=FLOOR[1];top=client_floor(c,ph)
    if ph=='arrive':
        k,h=lift_scene(c,1,(-62,-40),6);reach(k,h,(418,fl-206));contract(k,398,fl-206,-.10)
    if ph=='sign':
        k,h=lift_scene(c,1,(-62,-40),6);reach(k,h,(434,fl-146));contract(k,406,fl-150,-.10,signed=True);pen(k,(399,fl-129),-.22,1.1)
        c.save();(e1,a),(e2,b)=_A[(LHAND(fl),(410,fl-168),fl)];c.set_line_width(50);c.set_line_cap(1);HX,HY=410,fl-168;w=math.radians(b[0]+b[1]) if 0 else None
        ex,ey=CX+client_ob.SH[0]*CS+client_ob.LN1*CS*math.sin(math.radians(b[0])),fl+client_ob.SH[1]*CS+client_ob.LN1*CS*math.cos(math.radians(b[0]))
        ux,uy=ex-HX,ey-HY;L_=math.hypot(ux,uy);ux/=L_;uy/=L_;q=25
        c.new_path();c.arc(HX,HY+6,25,0,7);c.new_sub_path();c.move_to(HX+uy*q,HY-ux*q);c.line_to(ex+uy*q,ey-ux*q);c.line_to(ex-uy*q,ey+ux*q);c.line_to(HX-uy*q,HY+ux*q);c.close_path();c.clip();client(c,fl,LHAND(fl),(410,fl-168),face='suspicious',look=LOOK,rows=('grab','pinch'));c.restore()
    if ph=='lit':
        k,h=lift_scene(c,1,(-62,-40),3,True)
        for i in(0,1):bundle(k,322+i*36,top+10,1.1)
        reach(k,h,(436,fl-226));band_v2(k,430,fl-216,1.05);screwdriver(k,(186,top+14),(212,top+14))
# ---- Father: seated; only one hand works
import da_props as dpr
FX,FS,DOWN=282,1.22,46
_F={}
def fgrid(side):
    if side in _F:return _F[side]
    kk=Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,4,4)),0);G=[]
    for a in range(0,150,6):
        for b in range(-20,176,7):
            p=(-a,b,8,0) if side<0 else (-8,0,a,-b);G.append((dh_cast.father(kk,0,0,FS,pose=p)['hands'][0 if side<0 else 1],p[:2] if side<0 else p[2:]))
    _F[side]=G;return G
def freach(side,x,y,fl,elbow_low=True):
    q=(x-FX,y-fl-DOWN);G=sorted((math.dist(h,q),p) for h,p in fgrid(side));print('father reach error',round(G[0][0],1),G[0][1]);return G[0][1]
def father_floor(c,ph,n_in):
    k=Ctx(c,0);fl=FLOOR[0];top=fl-112;hd=fl+DOWN-300*1.12*FS+34*FS
    S8.chair(k,FX,fl-400+20,1.0,'D')
    sip=ph=='sip';cupx,cupy=(FX-20,hd+54) if sip else (206,top+12)
    lh=(cupx-24,cupy-6) if sip else (196,top-10)
    a=freach(-1,*lh,fl);b=freach(1,352,top-8,fl)
    c.save();c.rectangle(0,0,SH0,top+12);c.clip()
    ST._canon_draw(lambda:dh_cast.father(k,FX,fl+DOWN,FS,pose=tuple(a)+tuple(b),look=(0,0) if sip else (.8,.6)))
    c.restore();desk(k,150,250,fl)
    if sip:
        da_cups.saucer(k,212,top+14,1.15);c.save();c.translate(cupx,cupy);c.rotate(.42);dpr.dh.cup(k,0,8,1.25,-1);c.restore()
    else:da_cups.cup_saucer(k,212,top+14,1.2)
    bag(k,360,top+12,.80,'open')
def father_still(c,ph):
    fl=FLOOR[0];top=fl-112
    if ph=='pay':
        father_floor(c,'pay',0);k,h=lift_scene(c,0,(-62,-40),1,True);bundle(k,386,fl-236,1.05,.10);reach(k,h,(392,fl-284))
    if ph=='sip':father_floor(c,'sip',3);lift_scene(c,0,None,0,True)
def don_below(c):
    """the wide shot: he lifts the bent wheel back onto its axle"""
    fl=FLOOR[2];k=Ctx(c,0);T=turn(CR);keep=M.face
    step(k,fl);back(k,fl,T,0.,None);wisps(k,fl);slide(k,fl);axle(k,fl)
    M.face=lambda t:(38,'full');M.DEAD[0]=None;K0=M.keys;a1,a2,_=M.limb_ik(8.45,262,.034,0,fl)
    M.keys=lambda t,K:(a1,a2) if K[0][1]==(24.,108.) else K0(t,K)
    bent_wheel(k,WH[0],fl-WH[1],RW-5,crank(T),.35,.93,.05)
    try:M.body(c,fl,8.45)
    finally:M.face=keep;M.keys=K0;bolt(k,274,fl-6,1.57,1.25)
    for i,x in enumerate((332,356,402)):ellipse(k,x,fl-7,7,7,(.80,.66,.30),1701+i,shadow=False,lw=2)
def view(cam,draw,scale=2):
    cx,cy,z=cam;zz=z*scale;W,H=540*scale,960*scale;sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);ox=W/2-cx*zz;oy=H/2-cy*zz
    c.set_source_surface(static(zz),round(ox-600*zz),round(oy-500*zz));c.paint();c.translate(round(ox),round(oy));c.scale(zz,zz);draw(c);return sf
def ride(i):return(401,FH*i+FH/2+26,1.17)
def wide(c):
    k=Ctx(c,0);client_floor(c,'lit')
    for i in(0,1):bundle(k,322+i*36,FLOOR[1]-102,1.1)
    don_below(c);father_still(c,'sip')
def others(c,here):
    """the floors above and below the camera keep their own still state: nobody vanishes"""
    k=Ctx(c,0)
    if here==1:father_floor(c,'pay',0);fl=FLOOR[2];step(k,fl);back(k,fl,turn(CR),0.,None);wisps(k,fl);slide(k,fl);axle(k,fl);M.DEAD[0]=None;M.body(c,fl,11.6)
    else:
        client_floor(c,'lit')
        for i in(0,1):bundle(k,322+i*36,FLOOR[1]-102,1.1)
SHOTS=[('c1',ride(1),lambda c:(others(c,1),client_still(c,'arrive'))),('c2',ride(1),lambda c:(others(c,1),client_still(c,'sign'))),('c3',ride(1),lambda c:(others(c,1),client_still(c,'lit'))),
       ('f1',ride(0),lambda c:(others(c,0),father_still(c,'pay'))),('f2',ride(0),lambda c:(others(c,0),father_still(c,'sip'))),('w',(520,735,.515),wide)]
if __name__=='__main__':
    ims=[]
    for n,cam,d in SHOTS:
        if len(sys.argv)>1 and n not in sys.argv[1:]:continue
        sf=view(cam,d);sf.write_to_png(PTH.OUT+f'/fl_{n}.png');ims.append(Image.open(PTH.OUT+f'/fl_{n}.png').convert('RGB').resize((540,960),Image.LANCZOS))
    S_=Image.new('RGB',(550*min(3,len(ims))-10,970*((len(ims)+2)//3)-10),(255,255,255))
    for i,im in enumerate(ims):S_.paste(im,(i%3*550,i//3*970))
    S_.save(PTH.OUT+'/floors.png')
