"""PAYDAY POV: Sofia's lift seen through her own eyes. Board v2 (picks of 23 Dec): pov_board.py <out.jpg> <look_seated sheet> <faces dir>.   Floors = PAYDAY's own scenes, no new drawing."""
import sys;OUTF=sys.argv[1];SOF_=sys.argv[2];FACES=sys.argv[3];sys.argv=['x']
import film as FM
from film import *
import dh_props as DP
BS[0]=2.8;Q.BIG[0]=static(2.8)
STEEL,STEEL_D,STEEL_L=(.60,.62,.67),(.44,.46,.52),(.74,.76,.80);OX,OY,OW,OH=100,215,410,622
SCL=[2]
def new():s=cairo.ImageSurface(cairo.FORMAT_RGB24,540*SCL[0],960*SCL[0]);c=cairo.Context(s);c.scale(SCL[0],SCL[0]);return s,c,Ctx(c,0)
def floor_(c,i,t,cx,z,cy=None):
    """floor i of the house at film time t, seen in the open door"""
    cy=FLOOR[i]-476/2+4 if cy is None else cy
    c.save();c.rectangle(OX,OY,OW,OH);c.clip();c.translate(OX+OW/2-cx*z,OY+OH/2-cy*z);c.save();c.scale(z/2.8,z/2.8);c.set_source_surface(Q.BIG[0],-600*2.8,-500*2.8);c.get_source().set_filter(cairo.FILTER_GOOD);c.paint();c.restore();c.scale(z,z)
    FM.TNOW[0]=t;{0:father5,1:client5,2:lambda c,t:basement5(c,t)}[i](c,t);c.restore()
NUM=('III','II','I')
def tri(k,x,y,w,h,lit):
    rect(k,x,y,w,h,(.10,.10,.13),42,shadow=False,lw=2.6)
    for i,n in enumerate(NUM):txt(k.c,n,x+w/2+(i-1)*w*.31,y+h*.70,h*.5,(1,.62,.12) if i==lit else (.30,.30,.34))
def leaves(k,o,oh,col):
    w=OW/2*(1-o)
    if w<1:return
    for x in(OX,OX+OW-w):rect(k,x,OY,w,oh,col,41,shadow=False,lw=2.6)
    for x in(OX+w-20,OX+OW-w+14):fill(k.c,x,OY+8,5,oh-16,(1,1,1),.35)
JW=22                                                                       # the door has a thickness: jambs, a lintel and a sill you look past
def jambs(k,light,amt):
    c=k.c;x0,x1,y0,y1=OX,OX+OW,OY,OY+OH;g_=lambda b:tuple(min(1,b*(.42+.36*amt*l)) for l in light)
    for p,b in(([(x0,y0),(x1,y0),(x1-JW,y0+13),(x0+JW,y0+13)],.42),([(x0,y0),(x0+JW,y0+13),(x0+JW,y1-15),(x0,y1)],.84),([(x1,y0),(x1-JW,y0+13),(x1-JW,y1-15),(x1,y1)],.84),([(x0,y1),(x0+JW,y1-15),(x1-JW,y1-15),(x1,y1)],1.05)):
        c.new_path();[c.line_to(*q) for q in p];c.close_path();c.set_source_rgb(*g_(b));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(1.8);c.stroke()
    for y in(y1-10,y1-5):c.set_source_rgba(0,0,0,.45);c.set_line_width(1.6);c.move_to(x0+10,y);c.line_to(x1-10,y);c.stroke()
    for a,b in((x0+JW,1),(x1-JW,-1)):                                         # the corner is darker just behind the jamb
        g=cairo.LinearGradient(a,0,a+b*18,0);g.add_color_stop_rgba(0,0,0,.05,.30);g.add_color_stop_rgba(1,0,0,.05,0);c.set_source(g);c.rectangle(min(a,a+b*18),y0+13,18,OH-28);c.fill()
    g=cairo.LinearGradient(0,y1-60,0,y1-15);g.add_color_stop_rgba(0,0,0,.05,0);g.add_color_stop_rgba(1,0,0,.05,.42);c.set_source(g);c.rectangle(x0+JW,y1-60,OW-2*JW,45);c.fill()
def spill(c,o,light,amt,x0,x1,y1):
    """the cabin is darker than any room; the open door's light lies on our floor, side walls and ceiling"""
    c.set_source_rgba(.045,.055,.13,.56);c.paint()
    w=OW*o/2;m=OX+OW/2
    if amt<=0 or o<=0:return
    c.save();c.set_operator(cairo.OPERATOR_ADD)
    def beam(p,a,b,q):
        g=cairo.LinearGradient(*a,*b);[g.add_color_stop_rgba(t,*[v*q*amt*e for v in light],1) for t,e in((0,1),(.45,.42),(1,0))];c.new_path();[c.line_to(*v) for v in p];c.close_path();c.set_source(g);c.fill()
    beam([(m-w,y1-22),(m+w,y1-22),(m+w*1.75,1000),(m-w*1.75,1000)],(0,y1-22),(0,1000),.51)
    beam([(m-w*.8,y1-22),(m+w*.8,y1-22),(m+w*1.1,1000),(m-w*1.1,1000)],(0,y1-22),(0,980),.16)
    beam([(x0,150),(x0,y1),(-60,1040),(-60,60)],(x0,0),(-30,0),.30*o);beam([(x1,150),(x1,y1),(600,1040),(600,60)],(x1,0),(570,0),.30*o)
    c.restore()
def cabin(k,lit,o,glow=None,light=None,amt=1.):
    """inside the car: side walls, floor and ceiling run to us, a handrail on both; glow 0..1 = a floor's light passing in the gap while it rides"""
    c=k.c;x0,x1,y0,y1=62,OX+OW+14,118,OY+OH+18
    def wall(p,col):c.new_path();[c.line_to(*q) for q in p];c.close_path();c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.4);c.stroke()
    c.save();c.rectangle(0,0,540,960);c.rectangle(OX,OY,OW,OH);c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.clip();c.set_fill_rule(cairo.FILL_RULE_WINDING)
    wall([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],STEEL);wall([(-60,-60),(600,-60),(x1,y0),(x0,y0)],(.72,.70,.66));wall([(-60,1040),(600,1040),(x1,y1),(x0,y1)],(.34,.32,.33))
    wall([(-60,-60),(x0,y0),(x0,y1),(-60,1040)],(.50,.52,.58));wall([(600,-60),(x1,y0),(x1,y1),(600,1040)],(.50,.52,.58))
    for i in range(1,5):u=i/5;c.set_source_rgba(0,0,0,.18);c.set_line_width(2);yy=y1+(1040-y1)*u*u;xx=122*u*u;c.move_to(x0-xx,yy);c.line_to(x1+xx,yy);c.stroke()
    wall([(150,-20),(450,-20),(404,66),(196,66)],(1,.91,.64))
    g=cairo.RadialGradient(300,50,10,300,50,560);g.add_color_stop_rgba(0,1,.92,.66,.42);g.add_color_stop_rgba(1,1,.9,.6,0);c.set_source(g);c.paint()
    for p in(((-10,752),(54,690)),((550,752),(x1+4,690))):
        for col,w in((INK,17),((.80,.82,.86),12)):c.set_source_rgb(*col);c.set_line_width(w);c.set_line_cap(1);c.move_to(*p[0]);c.line_to(*p[1]);c.stroke()
    c.set_line_cap(0);wall([(10,412),(50,424),(50,600),(10,622)],STEEL_L)
    for i in range(3):
        c.save();c.translate(30,462+i*54);c.scale(.72,1);ellipse(k,0,0,17,17,(1,.80,.30) if i==lit else (.90,.91,.93),44+i,shadow=False,lw=2.2);c.restore()
    if light:
        spill(c,o,light,amt,x0,x1,y1)                                         # the lit button is a lamp of its own: a hard core and a wide soft ring
        bx,by=30,462+lit*54;c.save();c.set_operator(cairo.OPERATOR_ADD)
        for R_,q in((74,.34),(30,.30)):g=cairo.RadialGradient(bx,by,3,bx,by,R_);g.add_color_stop_rgb(0,q,.72*q,.24*q);g.add_color_stop_rgb(1,0,0,0);c.set_source(g);c.arc(bx,by,R_,0,7);c.fill()
        c.restore();c.save();c.translate(bx,by);c.scale(.72,1);ellipse(k,0,0,17,17,(1,.80,.30),44+lit,shadow=False,lw=2.2);c.restore()
    c.restore();leaves(k,o,OH,(.50,.52,.60) if light else STEEL_L)
    if light and 0<o<1:
        for x,b in((OX+OW/2*(1-o),1),(OX+OW-OW/2*(1-o),-1)):fill(c,min(x,x+b*9),OY+4,9,OH-8,(.36,.38,.44));c.set_source_rgb(*INK);c.set_line_width(1.8);c.rectangle(min(x,x+b*9),OY+4,9,OH-8);c.stroke()
    if glow is not None:
        y=OY+OH*glow;g=cairo.LinearGradient(0,y-120,0,y+120);[g.add_color_stop_rgba(p,1,.90,.55,q) for p,q in((0,0),(.5,1),(1,0))];c.set_source(g);c.rectangle(OX+OW/2-4,max(OY,y-120),8,240);c.fill()
    c.set_source_rgb(*STEEL_D);c.set_line_width(12);c.rectangle(OX-6,OY-6,OW+12,OH+12);c.stroke();c.set_source_rgb(*INK);c.set_line_width(2.4);c.rectangle(OX-12,OY-12,OW+24,OH+24);c.stroke();c.rectangle(OX,OY,OW,OH);c.stroke();tri(k,OX+OW/2-78,146,156,46,lit)
    if light and o>.5 and amt>.3:fill(c,OX+OW/2-80,144,160,50,(.04,.05,.10),.34)
_K=[]
def surf(im,er=0):
    a=im.astype(np.float32);a[...,:3]*=a[...,3:]/255;a=np.ascontiguousarray(a.astype(np.uint8));s=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,a.shape[1],a.shape[0]);_K.append(a);return s
def key(im,seeds,tol=13,up=3):
    im=cv2.resize(im,None,fx=up,fy=up,interpolation=cv2.INTER_CUBIC);h,w=im.shape[:2];m=np.zeros((h+2,w+2),np.uint8);b=cv2.GaussianBlur(im,(0,0),1.2)
    for x,y in seeds:cv2.floodFill(b,m,(int(x*up),int(y*up)),0,(tol,)*3,(tol,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    a=255-m[1:-1,1:-1];a=cv2.erode(a,np.ones((5,5),np.uint8));return np.dstack([im,cv2.GaussianBlur(a,(0,0),1.1)])
cell=cv2.imread(SOF_)[4:508,4:508];SO=key(cell,[(20,20),(480,300),(480,20),(130,300),(357,150),(250,4),(20,480),(480,440),(354,128),(148,480),(372,480),(145,310),(374,300)]);u=SO.shape[0]/504
for p in ([(0,443),(166,443),(166,484),(204,490),(204,504),(0,504)],[(504,443),(347,443),(347,484),(304,490),(304,504),(504,504)]):cv2.fillPoly(SO[...,3:].copy(),[np.int32(np.array(p)*u)],0);A_=SO[...,3].copy();cv2.fillPoly(A_,[np.int32(np.array(p)*u)],0);SO[...,3]=A_
_f=np.ones(SO.shape[0],np.float32);_f[:8]=0;_f[8:44]=np.linspace(0,1,36);_c0,_c1=int(341*u),int(388*u);SO[:8,:,3]=0;SO[:,_c0:_c1,3]=(SO[:,_c0:_c1,3]*_f[:,None]).astype(np.uint8)          # the ponytail melts into the cap drawn behind it
def defringe(q):
    """what is left of the sheet's lilac: a speck goes, a rim turns to ink"""
    i=q[...,:3].astype(int);lum=i@np.array([.114,.587,.299]);lil=(i[...,0]>=i[...,2]+3)&(lum>92);o=(q[...,3]<128).astype(np.uint8);near=cv2.dilate(o,cv2.getStructuringElement(2,(19,19)))>0
    big=cv2.morphologyEx(lil.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))>0;big=cv2.dilate(big.astype(np.uint8),np.ones((5,5),np.uint8))>0;q=q.copy();gone=lil&near&big;pz=np.zeros(o.shape,np.uint8);cv2.fillPoly(pz,[np.int32(np.array([(306,40),(345,44),(386,96),(386,200),(312,218),(330,185),(346,150),(349,120)])*u)],1);w=(lum>85)&(i[...,0]>=i[...,2]-4)&(pz>0);gone|=cv2.dilate(cv2.morphologyEx(w.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((5,5),np.uint8))>0;q[...,3][gone]=0;q[lil&near&~big,:3]=(24,28,36)
    a=(q[...,3]>100).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(a)
    for j in range(1,n):
        if st[j,4]<900:q[...,3][l==j]=0
    return q
# her face: 315 (the calm boss), 316-317 its mouths, 319 the blink, laid on the seated body's own head
def with_face(n):
    f=cv2.imread(f'{FACES}/{n}.png')[...,:3];b=cell.copy()                                   # head widths: 352 px in the seated cell (at 2x 384), the face cell measured below
    zz=190/ (.505*358);f=cv2.resize(f,None,fx=zz,fy=zz,interpolation=cv2.INTER_CUBIC);fx,fy=int(round(.505*358*zz)),int(round(.277*358*zz));bx,by=254,92
    ox,oy=bx-fx,by-fy;m=np.zeros(b.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32([(174,95),(338,95),(344,132),(332,168),(306,199),(254,212),(202,199),(176,168),(164,132)])],255)
    lay=np.zeros_like(b);H,W=b.shape[:2];x0,y0=max(0,ox),max(0,oy);x1,y1=min(W,ox+f.shape[1]),min(H,oy+f.shape[0]);lay[y0:y1,x0:x1]=f[y0-oy:y1-oy,x0-ox:x1-ox]
    a=cv2.GaussianBlur(m,(0,0),1.)[...,None]/255.;return (b*(1-a)+lay*a).astype(np.uint8)
SEEDS=[(20,20),(480,300),(480,20),(130,300),(357,150),(250,4),(20,480),(480,440),(354,128),(148,480),(372,480),(145,310),(374,300)]
def sofia(n):
    q=key(with_face(n),SEEDS);q[...,3]=np.minimum(q[...,3],SO[...,3]);return surf(defringe(q))
CAP=tuple(np.median(cell[12:24,332:352].reshape(-1,3),0)[::-1]/255.)
FC={n:sofia(n) for n in(315,316,317,319)}
sh=cv2.imread(PTH.UZ+'/coming-to-the-meeting/gemini/press_1_5_sheet_gemini.png')
PL=[(624,220),(636,224),(643,236),(641,252),(630,274),(602,302),(573,318),(570,331),(580,343),(585,358),(586,370),(594,384),(593,397),(590,406),(595,420),(592,435),(583,450),(566,462),(549,467),(540,482),(520,499),(494,511),(486,545),(472,600),(457,660),(441,712),(414,736),(322,668),(338,622),(369,545),(395,492),(412,460),(418,430),(428,392),(444,362),(461,338),(482,321),(520,292),(560,268),(600,234)]
HX0,HY0,HX1,HY1=310,214,602,742
HX1=650
_u=2;H_=cv2.resize(sh[HY0:HY1,HX0:HX1],None,fx=_u,fy=_u,interpolation=cv2.INTER_CUBIC)
_h=H_.astype(int);_y=(_h[...,2]>90)&(_h[...,1]>62)&(_h[...,0]<.62*_h[...,1]);_y[(_h[...,2]-_h[...,1])>62]=False;_y=cv2.dilate(_y.astype(np.uint8),np.ones((3,3)))>0;_y[:,:int(230*_u)]=False;_y[int(100*_u):]=False;H_[_y]=(18,24,33)          # the old button's yellow on her outline -> ink
_r=cv2.dilate(((_h[...,2]>120)&(_h[...,1]<75)).astype(np.uint8),np.ones((5,5)))>0;H_[_r]=np.median(H_[int(250*_u):int(300*_u),int(100*_u):int(130*_u)].reshape(-1,3),0)          # the old nails off: every manicure is a layer of its own
_f=np.zeros(H_.shape[:2],np.uint8);cv2.fillPoly(_f,[np.int32([((x-HX0)*_u,(y-HY0)*_u) for x,y in PL])],255);HS=surf(np.dstack([H_,cv2.GaussianBlur(_f,(0,0),1.3)]))
# her manicure (Tomas's Gemini paints over our own press still, 23 Dec): only the two nails are lifted off, so they ride on the hand in any state
def nails(n):
    b=cv2.imread(PTH.ART+'/nagai/base.png');i=cv2.resize(cv2.imread(PTH.ART+f'/nagai/{n}.jpg'),(1080,1920),interpolation=cv2.INTER_AREA);a=np.zeros((1920,1080),np.uint8)
    if n=='red':q=i.astype(int);m=((q[...,2]>150)&(q[...,1]<70)|(q.min(-1)>170)).astype(np.uint8)
    else:m=(cv2.GaussianBlur(cv2.absdiff(i,b).max(-1),(0,0),1.5)>32).astype(np.uint8)
    for x0,y0,x1,y1 in((584,955,722,1108),(418,1150,542,1312)):
        w=np.zeros_like(m);w[y0:y1,x0:x1]=m[y0:y1,x0:x1]
        if n=='red':w[...]=0;w[y0:y1,x0:x1]=((i[y0:y1,x0:x1,2].astype(int)>150)&(i[y0:y1,x0:x1,1]<70))
        nn,l,st,ce=cv2.connectedComponentsWithStats(w);keep=[j for j in range(1,nn) if st[j,4]>250 and not(n=='black' and st[j,4]<1500 and st[j,0]>=636 and st[j,1]>1040)]
        p=np.concatenate([np.argwhere(l==j)[:,::-1] for j in keep]).astype(np.int32);h=np.zeros_like(m);cv2.fillPoly(h,[cv2.convexHull(p)],255);a|=cv2.dilate(h,cv2.getStructuringElement(2,(13,13))) if n=='red' else h
    return surf(np.dstack([i,cv2.GaussianBlur(a,(0,0),1.)]))
NAIL={n:nails(n) for n in('nude','wine','french','black','red')}
GO,GOL,GOD,RUB=(.93,.70,.18),(1,.90,.52),(.70,.47,.10),(.80,.03,.10)
def gem(c,x,y,rx,ry,a=0.,col=RUB,lw=3.2,claw=True):
    """a cut stone in a gold setting"""
    c.save();c.translate(x,y);c.rotate(a)
    def poly(q,n=8):c.new_path();[c.line_to(rx*q*math.cos((i+.5)*2*math.pi/n),ry*q*math.sin((i+.5)*2*math.pi/n)) for i in range(n)];c.close_path()
    poly(1.30);c.set_source_rgb(*GO);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(lw);c.stroke()
    poly(.98);c.set_source_rgb(*col);c.fill_preserve();c.set_line_width(lw*.55);c.set_source_rgb(*INK);c.stroke();poly(.52);c.set_source_rgb(*[min(1,v*1.0+.18) for v in col]);c.fill()
    c.new_path();c.move_to(-.55*rx,-.18*ry);c.line_to(-.18*rx,-.62*ry);c.line_to(.10*rx,-.55*ry);c.line_to(-.36*rx,-.02*ry);c.close_path();c.set_source_rgba(1,1,1,.9);c.fill();c.restore()
def jewels(c):
    """gold and rubies in the paint's own units: a wide cuff and a thin bangle on the wrist, a big ruby on the folded ring finger"""
    def cuff(p,q,h,b,col=GO):                                                  # p, q = its top corners at the wrist's two edges; h = its height along the arm; b = how far it bows
        dx,dy=-.36*h,.93*h;m=lambda t,u:(p[0]+(q[0]-p[0])*t+dx*u-.36*b*4*t*(1-t),p[1]+(q[1]-p[1])*t+dy*u+.93*b*4*t*(1-t))
        T=[i/14 for i in range(15)];c.new_path();[c.line_to(*m(t,0)) for t in T];[c.line_to(*m(t,1)) for t in T[::-1]];c.close_path();c.set_line_join(1);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5.5);c.stroke()
        for u,co,w in((.24,GOL,.13),(.84,GOD,.12)):c.new_path();[c.line_to(*m(t,u)) for t in T[1:-1]];c.set_source_rgb(*co);c.set_line_width(h*w);c.stroke()
        return m
    cuff((372,532),(477,563),8,9);m=cuff((385,493),(490,522),27,9)
    for t,q in((.22,7.5),(.5,11),(.78,7.5)):gem(c,*m(t,.52),q,q*.95,.25)
    cut_=[(553,384),(566,378),(573,404),(561,412)];c.new_path();[c.line_to(*p) for p in cut_];c.close_path();c.set_source_rgb(*GO);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
    gem(c,578,391,14,12.5,-.25)
def hand(k,x,y,z=1.42,ang=0.,nail='red'):
    """her finger tip at (x, y)"""
    c=k.c;c.save();c.translate(x,y);c.rotate(ang);c.scale(z/_u,z/_u);c.set_source_surface(HS,-(622-HX0)*_u,-(232-HY0)*_u);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
    c.save();c.translate(x,y);c.rotate(ang);c.scale(z,z);c.translate(-622,-232);jewels(c);c.restore()
    c.save();c.translate(x,y);c.rotate(ang);c.scale(z/2.4,z/2.4);c.set_source_surface(NAIL[nail],-644,-1028);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
# hand v2 (Tomas's Gemini pass over the whole strip, 23 Dec 17:05): nails on every finger, shading, the jewels painted in. His cells sit on one another
# to a pixel; the press cell (the longest arm) carries the arm, the others lend their hand
G2=cv2.imread(PTH.ART+'/nagai/ranka_v2.jpg');GS=G2.shape[1]/2576;GU=2.4;SH=np.float32([[1,0,-7.6],[0,1,-43.5]])
def gcell(i):return G2[int(300*GS):int(742*GS),int((16+426.7*i)*GS):int((16+426.7*i+410)*GS)][:,:560]
def gmask(q,tip):
    q=q.astype(int);b,g,r_=q[...,0],q[...,1],q[...,2];w=(r_-b>28)&~((r_>225)&(g>185)&(b<150)&(np.indices(b.shape)[0]<tip));w=w.astype(np.uint8);w[:,420:]=0
    w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(11,11)));n_,l,st,_=cv2.connectedComponentsWithStats(w);w=(l==1+int(np.argmax(st[1:,4]))).astype(np.uint8);ct,_=cv2.findContours(w,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);f=np.zeros_like(w);cv2.drawContours(f,ct,-1,1,-1);return f
def hand2():
    """nude, wine, black = red: the four hover cells where they were painted; the arm runs on along its own slant below the frame; the rim keeps only ink, never the wall"""
    H=[gcell(i) for i in range(5)];out={};ii=np.ones((5,5),np.uint8)
    for n,i in(('nude',0),('wine',1),('black',2),('red',3)):
        q=H[i];m=gmask(q,0)
        if n in('wine','black'):m=m|gmask(H[3],0)
        q,m=q[:-6],m[:-6];pad=24;q=cv2.copyMakeBorder(q,0,70,pad,0,cv2.BORDER_REPLICATE);m=cv2.copyMakeBorder(m,0,70,pad,0,cv2.BORDER_REPLICATE);h0=len(m)-71
        for v in range(1,71):T_=np.float32([[1,0,-.30*v],[0,1,0]]);q[h0+v]=cv2.warpAffine(q[h0:h0+1],T_,(q.shape[1],1),borderMode=cv2.BORDER_REPLICATE)[0];m[h0+v]=cv2.warpAffine(m[h0:h0+1],T_,(m.shape[1],1),flags=0,borderMode=cv2.BORDER_REPLICATE)[0]
        im=cv2.resize(q,None,fx=GU,fy=GU,interpolation=cv2.INTER_CUBIC);bl=cv2.GaussianBlur(im,(0,0),2.2);im=cv2.addWeighted(im,1.6,bl,-.6,0);S_=(im.shape[1],im.shape[0])
        near=cv2.GaussianBlur(cv2.resize(cv2.dilate(m,cv2.getStructuringElement(2,(17,17)))*255,S_,interpolation=cv2.INTER_CUBIC),(0,0),1.5)/255.;core=cv2.GaussianBlur(cv2.resize(m*255,S_,interpolation=cv2.INTER_CUBIC),(0,0),2.4)/255.
        lum=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),.8),cv2.COLOR_BGR2GRAY).astype(np.float32);ink=np.clip((118-lum)/50,0,1)*near;ink=np.where(near>.5,ink,0)
        kk=(ink>.5).astype(np.uint8);nn,l,st,_=cv2.connectedComponentsWithStats(((core>.5)|(kk>0)).astype(np.uint8));big=l==1+int(np.argmax(st[1:,4]))          # loose bits of panel line go
        al=np.maximum(np.clip((core-.35)*4,0,1),ink)*cv2.dilate(big.astype(np.uint8),ii);op_=cv2.morphologyEx((al>.5).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(25,25)));al=al*cv2.GaussianBlur(cv2.dilate(op_,ii).astype(np.float32),(0,0),1.);im=np.where((ink>core)[...,None],np.minimum(im,(40,46,58)),im).astype(np.uint8)
        out[n]=surf(np.dstack([im,(al*255).astype(np.uint8)]))
    return out
def hand3():
    """his third paint (24 Dec, ranka_v3.jpg): the same hand alone at full size, red nails; the other three colours are laid over the same nails, so the hand never jumps. Same surface geometry as hand2"""
    im=cv2.imread(PTH.ART+'/nagai/ranka_v3.jpg');H,W=im.shape[:2];Z=W/1080*1.1185682;f=im.astype(np.float32);b,g,r=f[...,0],f[...,1],f[...,2]
    bg=np.float32([234,227,214]);ink=np.float32([24,24,46]);d=np.abs(cv2.GaussianBlur(f,(0,0),.8)-bg).max(-1);out=(d<26).astype(np.uint8);mm=np.zeros((H+2,W+2),np.uint8);out=cv2.copyMakeBorder(out,0,0,0,0,0);cv2.floodFill(out,mm,(5,5),2)
    cv2.floodFill(out,mm,(W-5,H-5),2);ext=(out==2).astype(np.uint8);rim=cv2.dilate(ext,cv2.getStructuringElement(2,(9,9)))>0
    lum=f@np.float32([.114,.587,.299]);lb,li=float(bg@np.float32([.114,.587,.299])),float(ink@np.float32([.114,.587,.299]));al=np.where(rim,np.clip((lb-8-lum)/(lb-8-li-14),0,1),1.);al[ext>0]=np.minimum(al[ext>0],np.clip((lb-14-lum[ext>0])/150,0,1))
    al[(ext>0)&~(cv2.dilate(1-ext,np.ones((5,5),np.uint8))>0)]=0
    col=f.copy();col[rim]=np.where((al[rim]<.98)[:,None],ink,col[rim]);sk=np.clip((lum-90)/60,0,1)[...,None];col=np.where(((r-b)>60)[...,None]&(g>105)[...,None],col*(1-sk)+np.clip(col*np.float32([1.05,1.035,1.03]),0,255)*sk,col)
    m=((r>120)&(g<95)&(b<100)&(r-g>80)).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(m);N_=np.zeros((H,W),np.uint8)
    for j in range(1,n):
        x,y=st[j,0]/W*1449,st[j,1]/W*1449
        if st[j,4]>2000*(W/1449)**2 and not(1000<x<1130 and 1280<y<1310) and not(y>1850):
            cv2.fillPoly(N_,[cv2.convexHull(np.argwhere(l==j)[:,::-1].astype(np.int32))],1)
    N_=cv2.dilate(N_,np.ones((5,5),np.uint8))>0;hi=np.clip((np.minimum(g,b)-38)/190,0,1)[...,None];sh=np.clip((r-46)/(231-46),0,1.02)[...,None];res={}
    for nm,t,hs in(('red',None,1),('nude',(160,193,226),1.),('wine',(34,12,104),.75),('black',(34,31,32),.62)):
        c=col.copy()
        if t is not None:v=ink*(1-sh)+np.float32(t)*sh;v=v*(1-hi*hs)+255*hi*hs;c[N_]=v[N_]
        a=np.dstack([c.clip(0,255),al*255]).astype(np.uint8);w,h=int(round(W/Z)),int(round(H/Z));y0=264-419/1.1185682;hh=1606
        M=np.float32([[2/Z,0,0],[0,2/Z,2*y0]]);pm=a.astype(np.float32);pm[...,:3]*=pm[...,3:]/255;pm=cv2.warpAffine(cv2.GaussianBlur(pm,(0,0),.35),M,(1402*2,hh*2),flags=cv2.INTER_AREA if Z>2 else cv2.INTER_LINEAR);pm=np.ascontiguousarray(pm.clip(0,255).astype(np.uint8))
        s=cairo.ImageSurface.create_for_data(pm,cairo.FORMAT_ARGB32,pm.shape[1],pm.shape[0]);_K.append(pm);res[nm]=s
    return res
HAND2=hand3()
def hand_v2(k,dx,dy,ang=0.,nail='red'):
    """the press cell where it was painted, moved by (dx, dy)"""
    c=k.c;q=540/(410*GS);c.save();c.translate(330+dx,440+dy);c.rotate(ang);c.translate(-330,-440);c.translate(0,288*GS*q);c.scale(q/GU/2,q/GU/2);c.set_source_surface(HAND2[nail],-24*GU*2,0);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
def insert(target,phase,was,nail='red',at=None,down=None,num=None):
    """our eyes go to the buttons: 'near' (still the old floor), 'press' (the button in, just lit), 'off' (it stays lit)"""
    s,c,k=new();fill(c,0,0,540,960,STEEL);g=cairo.LinearGradient(0,0,540,0);g.add_color_stop_rgba(0,0,0,0,.16);g.add_color_stop_rgba(.5,0,0,0,0);c.set_source(g);c.paint()
    fill(c,486,0,60,960,STEEL_D);fill(c,498,0,60,960,STEEL_L);c.set_source_rgb(*INK);c.set_line_width(3)
    for x in(486,498):c.move_to(x,0);c.line_to(x,960);c.stroke()
    c.translate(0,-54);lit=was if phase in('near','hover') else target
    rect(k,196,150,236,640,STEEL_L,43,lw=4);[ellipse(k,x,y,6,6,(.5,.52,.57),60,shadow=False,lw=2) for x in(214,414) for y in(170,770)]
    tri(k,232,180,164,54,lit if num is None else num)
    for i in range(3):
        y=336+i*158;on=i==lit;p=(phase=='press' if down is None else down) and i==target
        if on:g=cairo.RadialGradient(314,y,40,314,y,120);g.add_color_stop_rgba(0,1,.80,.30,.75);g.add_color_stop_rgba(1,1,.80,.30,0);c.set_source(g);c.arc(314,y,120,0,7);c.fill()
        ellipse(k,314,y,62,62,(.42,.44,.50),70+i,shadow=False,lw=4);r=51 if p else 55;ellipse(k,314,y,r,r,(1,.80,.30) if on else (.93,.94,.96),74+i,shadow=not p,lw=3.4);txt(c,NUM[i],314 if i!=target else 294,y+16-(20 if i==target else 0),44)
    if num is not None:                                                      # the same dim cabin: only the lit button lights the panel
        ly=336+lit*158;g=cairo.RadialGradient(314,ly,60,314,ly,640);[g.add_color_stop_rgba(p,.045,.055,.13,q) for p,q in((0,.0),(.28,.26),(1,.56))];c.set_source(g);c.rectangle(-5,0,560,1100);c.fill()
    d={'near':(-26,22,-.02),'press':(-7,-42,0),'hover':(0,0,0),'off':(-76,108,-.06)}[phase] if at is None else at;hand_v2(k,d[0],54+(target-1)*158+d[1],d[2],nail);return s
def pov(i,o,cx,z,t=None,draw=None,over=None,lit=None,glow=None,light=None,amt=1.):
    s,c,k=new();fill(c,OX,OY,OW,OH,(.07,.08,.11))
    if o>0:
        keep={q:globals()[q] for q in('father5','client5','basement5')}
        if draw:globals()[('father5','client5','basement5')[i]]=draw
        try:floor_(c,i,t,cx,z)
        finally:globals().update(keep)
        if over:c.save();c.rectangle(OX,OY,OW,OH);c.clip();over(k);c.restore()
    if light and o>0:jambs(k,light,amt)
    cabin(k,i if lit is None else lit,o,glow,light,amt);return s
# ---- the three reactions: each sees us and lets go of the thing in his hand
def eyes_us(c):
    c.save();c.translate(FX2-148*FS2,FLOOR[0]-108-304*FS2);c.scale(FS2,FS2)
    for x in(127.5,175.5):
        c.save();c.rectangle(x-20,87.5,40,30);c.clip();c.save();c.translate(x,94);c.scale(14,12);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(1,1,1);c.fill();c.new_path();c.arc(x,95.5,5.4,0,7);c.set_source_rgb(.10,.06,.06);c.fill();c.restore()
    c.restore()
def dad_stop(c,t):FM.father5(c,21.);eyes_us(c)
def coffee(k):
    c=k.c;B_=(.36,.20,.10)
    def run(p,w):
        for col,q in((INK,w+5),(B_,w)):c.set_source_rgb(*col);c.set_line_width(q);c.set_line_cap(1);c.new_path();c.move_to(*p[0]);c.curve_to(*p[1],*p[2],*p[3]);c.stroke()
        c.set_line_cap(0)
    run([(289,522),(280,548),(286,590),(288,632)],8);c.save();c.translate(311,634);c.scale(34,5.5);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*B_);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.2);c.stroke()
    run([(342,637),(372,648),(398,680),(404,738)],9)
    for x,y,r in((388,728,5),(420,722,4.4),(398,712,3.4),(425,742,3.6)):c.new_path();c.arc(x,y,r,0,7);c.set_source_rgb(*B_);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(1.8);c.stroke()
def client_stop(c,t):
    kh,F2.client_head=F2.client_head,lambda c_,f_,l_:kh(c_,'puzzled',(0,.1));keep=F2.pendant;F2.pendant=lambda k_,on_,s0=0:keep(k_,False,.10);c2=F2.client2;F2.client2=lambda c_,ph:c2(c_,'arrive')
    try:FM.client5(c,14.)
    finally:F2.client_head,F2.pendant,F2.client2=kh,keep,c2
def dark(k):fill(k.c,OX,OY,OW,OH,(.05,.07,.16),.36)
def don_stop(c,t):
    so_=M.soot;M.soot=lambda*a,**k:None
    try:FM.don5(c,24.6)
    finally:M.soot=so_
def whirl(k):
    c=k.c;x,y=427,556
    for r,a in((74,.3),(74,2.4),(74,4.5),(88,1.2),(88,3.5)):
        for col,w in((INK,8),((1,1,1),4)):c.set_source_rgb(*col);c.set_line_width(w);c.set_line_cap(1);c.new_path();c.arc(x,y,r,a,a+.8);c.stroke()
    c.set_line_cap(0)
# ---- Dad (his idea, 23 Dec 17:11): caught counting; the doors snap shut and open again; he has always been drinking coffee
MS=cv2.imread(PTH.UZ+'/bloopers/dad_money/sheet_v1.jpg')
def mcell(i):
    g=MS[i//4*512+3:i//4*512+509,i%4*512+3:i%4*512+509].astype(np.float32);m=np.minimum(g[...,0],g[...,2])-g[...,1];a=1-np.clip((m-45)/130,0,1);f=np.clip(g-(1-a[...,None])*np.array([255,0,255],np.float32),0,255)/np.maximum(a,.05)[...,None]
    im=cv2.resize(np.dstack([np.clip(f,0,255),a*255]).astype(np.uint8),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);return surf(im)
MC={}
def dad_room(c,body,bagk):
    k=Ctx(c,0);fl=FLOOR[0];top=fl-112;c.save();c.rectangle(0,-60,SH0,top+64);c.clip();body(c,top+4);c.restore();desk(k,150,250,fl)
    g=cairo.LinearGradient(0,fl-16,0,fl+3);g.add_color_stop_rgba(0,0,0,.02,0);g.add_color_stop_rgba(1,0,0,.02,.45);c.set_source(g);c.rectangle(140,fl-16,290,20);c.fill();FM.NB[0]=9;bag(k,366,fl+2,.74,bagk)
def lids(c,pts,rx,ry,y0):
    for x,y in pts:c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.93,.75,.64);c.fill();c.set_source_rgb(*INK);c.set_line_width(ry*.24);c.new_path();c.move_to(x-rx*.95,y+ry*.25);c.curve_to(x-rx*.4,y+ry*.6,x+rx*.4,y+ry*.6,x+rx*.95,y+ry*.25);c.stroke()
def dad_counts(i,us=False,blink=False):
    def body(c,y):
        z=.53;MC.setdefault(i,mcell(i));c.save();c.translate(FX2-258*z,y-503*z);c.scale(z,z);c.save();c.scale(.5,.5);c.set_source_surface(MC[i],0,0);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
        if us:
            for x in(218,295):
                c.save();c.rectangle(x-24,161.5,48,32);c.clip();c.save();c.translate(x,167);c.scale(22.5,20.5);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
                c.new_path();c.arc(x,173,8.6,0,7);c.set_source_rgb(.10,.06,.06);c.fill();c.restore()
        c.restore()
    return lambda c,t:dad_room(c,body,'open')
def dad_sips(us,blink=False,sw=.10,dy=0.):
    def body(c,y):
        c.save();c.translate(FX2,y);c.scale(1-.004*dy,1+.011*dy);c.translate(-FX2,-y);put(c,GM.FA['f2'],FX2,y,FS2,(148,304))
        if us:eyes_us(c)
        if blink:c.save();c.translate(FX2-148*FS2,FLOOR[0]-108-304*FS2);c.scale(FS2,FS2);lids(c,((127.5,96),(175.5,96)),15,10,0);c.restore()
        c.restore()
    def draw(c,t):
        dad_room(c,body,'closed');k=Ctx(c,0);x,y=286,FLOOR[0]-222                         # the one thing he forgot: a banknote for a tea bag
        c.set_source_rgb(*INK);c.set_line_width(1.8);c.new_path();c.move_to(x+4,y);c.curve_to(x-10,y+2,x-13,y+12,x-12,y+26);c.stroke();c.save();c.translate(x-12,y+26);c.rotate(sw)
        rect(k,-10,0,20,31,(.56,.74,.52),2101,shadow=False,lw=2);rect(k,-7,4,14,23,(.78,.88,.72),2102,shadow=False,lw=1.2);txt(c,'100',0,18.5,7.4);c.restore()
    return draw
GOLD_L=(1,.80,.42)
def dad5():
    f=lambda o,d,**kw:pov(0,o,275,1.31,21.,d,light=GOLD_L,**kw)
    return f(.5,dad_counts(0)),f(1,dad_counts(4)),f(1,dad_counts(2,True)),f(.16,dad_counts(2,True)),f(1,dad_sips(True))
# ---- hero pair (after the outside review of 23 Dec): the lamp lights the room AND us; when it dies, so do both
CLX=296;CDX=(CLX-276)*1.31          # the Client's camera (24 Dec), and how far his room moved left with it
LAMP=(476-CDX,470)
def lamp_on(k):
    c=k.c;fill(c,OX,OY,OW,OH,(.16,.10,.02),.10);c.save();c.set_operator(cairo.OPERATOR_ADD)
    for R_,q in((272,.21),(88,.12),(26,.30)):g=cairo.RadialGradient(*LAMP,2,*LAMP,R_);g.add_color_stop_rgb(0,1*q,.80*q,.42*q);g.add_color_stop_rgb(.5,.30*q,.22*q,.10*q);g.add_color_stop_rgb(1,0,0,0);c.set_source(g);c.arc(*LAMP,R_,0,7);c.fill()
    c.restore();under(k)
def under(k):
    c=k.c;c.save();c.translate(305,822);c.scale(1,.09)
    g=cairo.RadialGradient(0,0,60,0,0,190);g.add_color_stop_rgba(0,0,0,.04,.75);g.add_color_stop_rgba(1,0,0,.04,0);c.set_source(g);c.arc(0,0,190,0,7);c.fill();c.restore()
EYES=((267-CDX,472),(316-CDX,474))
def lamp_off(k,blink=False):
    c=k.c;under(k);c.push_group();fill(c,OX,OY,OW,OH,(.035,.05,.15),.70);c.set_operator(cairo.OPERATOR_DEST_OUT)
    for x,y,rx,ry,q in((291-CDX,484,74,88,.27),(379-CDX,664,62,50,.27)):                  # his face and the money stay readable, softly
        c.save();c.translate(x,y);c.scale(rx,ry);g=cairo.RadialGradient(0,0,.55,0,0,1.15);g.add_color_stop_rgba(0,0,0,0,q);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.arc(0,0,1.15,0,7);c.fill();c.restore()
    for x,y in (() if blink else EYES):c.save();c.translate(x,y);c.scale(1,.92);c.set_source_rgba(0,0,0,.66);c.arc(0,0,14.5,0,7);c.fill();c.restore()
    c.pop_group_to_source();c.paint()
    g=cairo.LinearGradient(0,OY+OH-330,0,OY+OH);g.add_color_stop_rgba(0,.35,.45,.75,0);g.add_color_stop_rgba(1,.35,.45,.75,.10);c.set_source(g);c.rectangle(OX,OY,OW,OH);c.fill()
WHITE=(1,.88,.62)
def hero():return pov(1,1,CLX,1.31,14.,over=lamp_on,light=WHITE,amt=1.),pov(1,1,CLX,1.31,14.,client_stop,lamp_off,light=(.45,.55,1),amt=.10)
# ---- from the basement: its own wall, pipes, a call button
SHIFT,UP=70,92          # 24 Dec: the shot sits in what TikTok and Shorts leave free (x 40-930, y 220-1480): his hand and the button were under the caption and the icons
def outside(o,face=315,don=False,lit=2,call=False,gold=0.):
    global OH
    keep,OH=OH,800;s,c,k=new();c.translate(-SHIFT,0);fill(c,0,0,640,960,(.36,.42,.51))
    for y in range(0,960,58):
        c.set_source_rgba(0,0,0,.16);c.set_line_width(2);c.move_to(0,y);c.line_to(640,y);c.stroke()
        for x in range(-40+(y//58%2)*58,660,116):c.move_to(x,y);c.line_to(x,y+58);c.stroke()
    g=cairo.RadialGradient(305,330,120,305,420,640);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,.02,.04,.10,.55);c.set_source(g);c.paint();pipe(c,[(-20,96),(660,96)],24);pipe(c,[(34,96),(34,980)],20)
    if o>0:
        fill(c,OX,OY,OW,OH,(.93,.85,.66));g=cairo.RadialGradient(305,OY,20,305,OY,620);g.add_color_stop_rgba(0,1,.95,.75,.9);g.add_color_stop_rgba(1,.75,.62,.42,.5);c.set_source(g);c.rectangle(OX,OY,OW,OH);c.fill()
        c.save();c.rectangle(OX,OY,OW,OH);c.clip();fill(c,OX,640,OW,7,(.52,.54,.58));DP.ARMS_ON[0]=();DP.TAG[0]=False;DP.ceo_chair(k,305,1125,1.86);DP.ARMS_ON[0]=(-1,1)
        for x in(-1,1):rect(k,305+x*139-13,866,26,120,(.86,.66,.20),61,shadow=False,lw=2.6)
        z=1.12;X,Y_=305-252*z,960-504*z
        c.new_path();c.move_to(X+316*z,Y_+6);c.curve_to(X+340*z,Y_-14,X+375*z,Y_-14,X+399*z,Y_+6);c.set_source_rgb(*CAP);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
        c.save();c.translate(X,Y_);c.scale(z/u,z/u);c.set_source_surface(FC[face],0,0);c.paint();c.restore()
        gem(c,X+384*z,Y_+407*z,4.8,4.3,.2,lw=1.8);gem(c,X+360.5*z,Y_+385*z,4.2,3.8,.2,lw=1.8);c.restore()
    else:fill(c,OX,OY,OW,OH,(.55,.58,.64))
    if gold:
        c.save();c.rectangle(0,0,640,960);c.rectangle(OX,OY,OW,OH);c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.clip();c.set_fill_rule(cairo.FILL_RULE_WINDING);c.set_source_rgba(.02,.03,.09,.46);c.paint();c.restore()
    leaves(k,o,OH,(.55,.58,.64) if not gold else (.43,.46,.54))
    for i in range(24):
        y=OY-14+i*42
        for x in(OX-20,OX+OW):fill(c,x,y,20,21,(.95,.74,.20));fill(c,x,y+21,20,21,(.12,.12,.14))
    fill(c,OX-20,OY-20,OW+40,20,(.40,.43,.50));c.set_source_rgb(*INK);c.set_line_width(2.6);c.rectangle(OX-20,OY-20,OW+40,OH+60);c.stroke();c.rectangle(OX,OY,OW,OH+60);c.stroke();tri(k,OX+OW/2-78,134,156,50,lit)
    if gold and o>0:                                                         # the lift's gold spills out into the dark basement
        c.save();c.rectangle(0,0,640,960);w=OW*o/2;c.rectangle(OX+OW/2-w,OY,2*w,OH);c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.clip();c.set_fill_rule(cairo.FILL_RULE_WINDING);c.set_operator(cairo.OPERATOR_ADD);q=min(1,.25+o)*gold
        c.save();c.translate(OX+OW/2,560);c.scale(.45+.55*o,1);g=cairo.RadialGradient(0,0,30,0,0,520);[g.add_color_stop_rgb(p,.52*q*e,.38*q*e,.14*q*e) for p,e in((0,1),(.45,.5),(1,0))];c.set_source(g);c.arc(0,0,520,0,7);c.fill();c.restore();c.restore()
    OH=keep
    if gold:rect(k,494,762-UP,44,60,(.62,.64,.69),88,lw=2.4);ellipse(k,516,792-UP,14,14,(1,.80,.30) if call else (.93,.94,.96),89,shadow=False,lw=2.4)
    if don:
        c.save();c.translate(0,(don if don is not True else 0)-UP);DS=DPR2 if gold else DPR
        z=1.62;Y0=962-247*z;hx=498-(272-154)*z
        c.save();c.new_path();c.move_to(hx-44,Y0+5);c.curve_to(hx-22,Y0-7,hx+18,Y0-7,hx+40,Y0+5);c.close_path();c.set_source_rgb(.965,.80,.70);c.fill();c.new_path();c.move_to(hx-44,Y0+5);c.curve_to(hx-22,Y0-7,hx+18,Y0-7,hx+40,Y0+5);c.set_source_rgb(*INK);c.set_line_width(3.4);c.stroke()
        c.new_path();c.move_to(hx,Y0-4);c.curve_to(hx-6,Y0-30,hx+8,Y0-44,hx+16,Y0-34);c.curve_to(hx+20,Y0-24,hx+8,Y0-20,hx+8,Y0-29);c.set_line_width(5);c.set_line_cap(1);c.stroke();c.restore()
        c.save();c.translate(498-272*z,Y0);c.scale(z/3,z/3);c.set_source_surface(DS,0,0);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore();c.restore()
    return s
dd=cv2.imread(PTH.PIC+'don_gemini/library_v1/don_library_D_basic.png');n=1254/4;dd=dd[int(3*n)+4:int(4*n)-3,4:int(n)-3]
_vest=[int(v) for v in np.median(dd[195:215,182:198].reshape(-1,3),0)];_q5=lambda q:[np.int32([((x/5+90)*16,(y/5+110)*16) for x,y in q])]          # the badge off (none in season 2): vest, the zip's grey tape and its line drawn on
cv2.fillPoly(dd,_q5([(403,146),(503,146),(537,372),(552,384),(413,384)]),_vest,cv2.LINE_AA,4);cv2.fillPoly(dd,_q5([(386,190),(404,190),(414,386),(394,386)]),(176,160,156),cv2.LINE_AA,4);cv2.fillPoly(dd,_q5([(380,185),(387,185),(396,386),(388,386)]),(22,26,38),cv2.LINE_AA,4)
_k=key(dd,[(6,6),(290,20),(20,290),(290,290),(232,100),(215,60)],15,3);DPR=surf(_k)
_q=_k.copy();_h2=_q[...,:3].astype(int);_sk=cv2.dilate((((_h2[...,2]-_h2[...,0])>40)&(_h2[...,2]>150)).astype(np.uint8),cv2.getStructuringElement(2,(17,17)));_z=_sk[:,744:];_q[:,744:,3]=np.where(_z>0,_q[:,744:,3],0);DPR2=surf(_q)          # his hand without the painted button
_dv=cairo.Matrix()
F=[] if 'nagai' in OUTF or 'hero' in OUTF or 'dad5' in OUTF or 'film' in OUTF else [pov(0,.45,275,1.31,21.),pov(0,1,275,1.31,21.,dad_stop,coffee),insert(1,'near',0),insert(1,'press',0),pov(1,1,262,1.31,14.),pov(1,1,262,1.31,14.,client_stop,dark),insert(2,'press',1),pov(2,1,276,1.31,3.75),pov(2,1,276,1.31,24.6,don_stop,whirl),outside(0,don=True),outside(.13),outside(1)]
if 'film' in OUTF:pass
elif 'dad5' in OUTF:
    from PIL import ImageDraw,ImageFont
    fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22);I=Image.new('RGB',(5*500+30,920),(245,243,238));D_=ImageDraw.Draw(I)
    for i,(s,t_) in enumerate(zip(dad5(),('1  0:00 durys veriasi','2  Dad skaičiuoja pinigus','3  pamatė mus','4  durys greitai užsidaro','5  vėl atsidaro: geria kavą'))):
        s.flush();a=np.ndarray((1920,1080,4),np.uint8,s.get_data())[...,2::-1].copy();im=Image.fromarray(a);im.save(PTH.OUT+f'/dad_{i+1}.png');I.paste(im.resize((480,853),Image.LANCZOS),(20+i*500,16));D_.text((22+i*500,880),t_,font=fo,fill=(30,25,25))
    I.save(OUTF,quality=94)
elif 'hero' in OUTF:
    for i,s in enumerate(hero()):s.write_to_png(PTH.OUT+f'/hero_{i+1}.png')
elif 'nagai' in OUTF:
    I=Image.new('RGB',(6*400+15,745),(245,243,238));from PIL import ImageDraw,ImageFont
    D_=ImageDraw.Draw(I);fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
    for i,(n,p,t_) in enumerate((('nude','hover','1  smėlio, 0,3 s'),('wine','hover','2  vyšniniai, 0,3 s'),('black','hover','3  juodi, 0,3 s'),('red','hover','4  raudoni, 0,4 s'),('red','press','5  paspaudžia'),(None,None,'6  tas pats žiedas soste'))):
        s=insert(1,p,0,n) if n else outside(1);s.flush();a=np.ndarray((1920,1080,4),np.uint8,s.get_data())[...,2::-1].copy();im=Image.fromarray(a);im.save(PTH.OUT+f'/nagai_{i+1}.png');I.paste(im.resize((385,684),Image.LANCZOS),(15+i*400,12));D_.text((17+i*400,704),t_,font=fo,fill=(30,25,25))
    I.save(OUTF,quality=94)
elif __name__=='__main__':
    T_=['1  0:00 durys jau veriasi','2  Dad mato mus, kava bega','3  pirstas artėja','4  paspaudė, II užsidega','5  Client įjungė lempą','6  mato mus, lempa užgęso','7  paspaudė, I užsidega','8  Don spaudžia ratą','9  mato mus, ratas sukasi','10  is rusio: Don kviečia','11  pirma karūna','12  „Going up.“']
    from PIL import ImageDraw,ImageFont
    fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19);I=Image.new('RGB',(6*400+15,2*745),(245,243,238));D_=ImageDraw.Draw(I)
    for i,s in enumerate(F):
        s.flush();a=np.ndarray((1920,1080,4),np.uint8,s.get_data())[...,2::-1].copy();im=Image.fromarray(a);im.save(PTH.OUT+f'/pov2_{i+1:02d}.png');x,y=15+i%6*400,12+i//6*745;I.paste(im.resize((385,684),Image.LANCZOS),(x,y));D_.text((x+2,y+692),T_[i].replace('bega','bėga').replace('pirstas','pirštas').replace('is rusio','iš rūsio'),font=fo,fill=(30,25,25))
    I.save(OUTF,quality=93)
