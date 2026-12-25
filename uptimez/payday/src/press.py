"""The money press (v1): Hoodyz Payday's hand wheel, belt, eccentric and gauge, stood upright between Don and the lift.
turn: wheel turns (1 turn = 1 stroke of the die). strain 0..1: the gauge."""
import payday_paths as PTH
from shots import *
WH=(384,212);RW=50;CR=36                       # the wheel's hub (x, height over the floor), its rim, the crank's radius
CAM=(392,404);RC=22;ECC=13;ROD=52
X0,X1=350,432
STEEL=(.36,.45,.47);DARK=(.24,.31,.33);BRASS=(.92,.70,.22);RED=(.72,.21,.16);LITE=(.72,.74,.74)
def crank(turn):
    a=2*math.pi*turn-math.pi/2;return a
def handle(turn,fl):
    a=crank(turn);return WH[0]+CR*math.cos(a),fl-WH[1]+CR*math.sin(a)
def ram(turn):
    a=crank(turn);px=CAM[0]+ECC*math.cos(a);py=ECC*math.sin(a);return px,py,py+math.sqrt(ROD**2-(px-CAM[0])**2)
def stroke(c,pts,col,w,edge=3.6):
    c.set_line_cap(1);c.set_line_join(1)
    for cc,lw in((INK,w+edge),(col,w)):
        c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(*pts[0])
        for p in pts[1:]:c.line_to(*p)
        c.stroke()
    c.set_line_cap(0)
def disc(k,x,y,r,col,lw=2.2):
    c=k.c;c.new_path();c.arc(x,y,r,0,7);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(lw);c.stroke()
def spoked(k,x,y,r,a,col,hub,n=5,rim=9):
    c=k.c;disc(k,x,y,r,col);disc(k,x,y,r-rim,DARK,1.8)
    for i in range(n):
        b=a+i*2*math.pi/n;stroke(c,[(x,y),(x+(r-rim+1)*math.cos(b),y+(r-rim+1)*math.sin(b))],col,5.5,3)
    disc(k,x,y,hub,LITE,1.8)
def back(k,fl,turn,strain=0.,load=None):
    """behind Don: the paper roll and its strip, the frame, the belt, the die, the gauge"""
    c=k.c
    # the paper: a roll on the wall, the strip to the table
    stroke(c,[(204,fl-396),(204,fl-318),(360,fl-318)],(.84,.88,.80),20,3)
    rect(k,194,fl-450,20,12,DARK,951,shadow=False,lw=1.6)
    disc(k,204,fl-408,31,(.84,.88,.80));disc(k,204,fl-408,19,(.76,.82,.72),1.2);disc(k,204,fl-408,7,LITE,1.8)
    for i in range(6):fill(c,216+i*24,fl-323,16,10,(.66,.74,.62))
    # frame: base, two columns, crown, table
    rect(k,X0-2,fl-150,X1-X0+4,150,STEEL,952,lw=2.4);rect(k,X0-8,fl-16,X1-X0+12,16,DARK,953,shadow=False,lw=2)
    rect(k,X0,fl-440,14,292,STEEL,954,shadow=False,lw=2.2);rect(k,X1-14,fl-440,14,292,STEEL,955,shadow=False,lw=2.2)
    fill(c,X0+14,fl-430,X1-X0-28,150,(.17,.21,.24))
    # belt from the wheel's pulley to the cam's
    hx,hy=WH[0],fl-WH[1];cx,cy=CAM[0],fl-CAM[1]
    for q in(-1,1):stroke(c,[(hx+q*17,hy),(cx+q*17,cy)],(.50,.31,.19),6,3)
    rect(k,X0-6,fl-450,X1-X0+12,24,RED,956,shadow=False,lw=2.4)
    # the die
    px,py,ry=ram(turn);yy=cy+ry
    rect(k,X0+12,yy,X1-X0-24,17,RED,957,shadow=False,lw=2.2);rect(k,X0+20,yy+17,X1-X0-40,8,LITE,958,shadow=False,lw=1.8)
    spoked(k,cx,cy,RC,crank(turn),BRASS,5,3,6)
    stroke(c,[(px,cy+py),(cx,yy+4)],LITE,6);disc(k,px,cy+py,5,BRASS,1.6);disc(k,cx,yy+6,5,BRASS,1.6)
    # what lies on the table: a pressed bundle, or the note that jams the die
    if load=='bundle':
        c.save();c.rectangle(X0+8,yy+24,X1-X0+30,200);c.clip();bundle(k,CAM[0]-19,fl-319,.66,math.pi/2);c.restore()
    if load=='jam':
        cut(k,[(CAM[0]-24,fl-312),(CAM[0]-20,fl-330),(CAM[0]-9,fl-322),(CAM[0]-2,fl-336),(CAM[0]+8,fl-323),(CAM[0]+17,fl-333),(CAM[0]+24,fl-312)],ns['NOTE'],shadow=False,lw=1.8)
        for q in(-1,1):
            for j in range(2):stroke(c,[(CAM[0]+q*(30+4*j),fl-338-9*j),(CAM[0]+q*(38+5*j),fl-343-13*j)],(1,.80,.25),2.2,2)
    # table and the chute into the shaft
    rect(k,X0-6,fl-312,X1-X0+8,13,LITE,959,shadow=False,lw=2.2)
    # gauge
    gx,gy=X0-1,fl-438;disc(k,gx,gy,24,BRASS);disc(k,gx,gy,18.5,(.97,.94,.85),1.4)
    c.set_line_width(4);c.set_source_rgb(.80,.16,.14);c.arc(gx,gy,14,-.9,.35);c.stroke()
    a=-math.pi*1.18+(math.pi*1.30)*strain;stroke(c,[(gx,gy),(gx+13.5*math.cos(a),gy+13.5*math.sin(a))],INK,2.6,0);disc(k,gx,gy,2.6,INK,0)
def front(k,fl,turn):
    """in front of Don's side: the hand wheel, its crank and the grip"""
    c=k.c;x,y=WH[0],fl-WH[1];a=crank(turn);hx,hy=handle(turn,fl)
    rect(k,x-9,y,18,WH[1]-140,DARK,961,shadow=False,lw=2)
    spoked(k,x,y,RW,a+.6,RED,9,5,10)
    stroke(c,[(x,y),(hx,hy)],BRASS,10,4);disc(k,x,y,6,LITE,1.8)
def grip(k,fl,turn):
    hx,hy=handle(turn,fl);disc(k,hx,hy,9.5,(.95,.93,.88),2.4);disc(k,hx,hy,3.6,DARK,1.2)
DSH=(43,241)
def don(c,fl,turn,x=264,lean=0.,knee=0.,look=(.4,.3),left=(-8,0),face='neutral'):
    """rig arms and hands only as the guide for the Gemini paint; his far hand never crosses his body"""
    hx,hy=handle(turn,fl);dx,dy=hx-x,hy-fl;ca,sa=math.cos(-lean),math.sin(-lean)
    X=(dx*ca-dy*sa)/S-DSH[0];Y=(dx*sa+dy*ca)/S+DSH[1]
    u,v=48,54;d=math.hypot(X,Y);over=d-(u+v)
    d=min(d,u+v-.5);base=math.atan2(X,Y);q=math.acos(max(-1,min(1,(u*u+d*d-v*v)/(2*u*d))));best=None
    for sg in(-1,1):
        a1=base+sg*q;ey=u*math.cos(a1);t=math.atan2(X-u*math.sin(a1),Y-ey)
        if best is None or ey>best[0]:best=(ey,math.degrees(a1),math.degrees(t-a1))
    import don_v4 as dv
    k=Ctx(c,0);o=dv.staff_badge;dv.staff_badge=lambda*a,**kw:None
    try:ST._canon_draw(lambda:don_ps.don(k,x,fl,S,pose=(left[0],left[1],best[1],best[2]),look=look,lean=lean,knee=knee,face=face))
    finally:dv.staff_badge=o
    return dict(over=round(over,1),a=(round(best[1]),round(best[2])))
def basement(turn,strain,bundles=(),scale=2,load=None,**dk):
    """camera B on the basement; bundles: [(x,height)] """
    fl=FLOOR[2];cx,cy,z=404,2*FH+FH/2+26,1.17
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,540*scale,960*scale);c=cairo.Context(sf);zz=z*scale;ox,oy=270*scale-cx*zz,480*scale-cy*zz
    c.set_source_surface(static(zz),round(ox-600*zz),round(oy-500*zz));c.paint();c.translate(round(ox),round(oy));c.scale(zz,zz);k=Ctx(c,0)
    desk(k,150,250,FLOOR[1])
    back(k,fl,turn,strain,load)
    lift(k,fl,0);rig(c,'robot',SH0+CW/2,fl,1.08,dim=.16)
    # the chute's lip and the money over the car
    cut(k,[(SH0-12,fl-311),(SH0+26,fl-296),(SH0+26,fl-288),(SH0-12,fl-300)],LITE,shadow=False,lw=2)
    for bx,by,an in bundles:bundle(k,bx,fl-by,.95,an)
    front(k,fl,turn)
    info=don(c,fl,turn,**dk);return sf,info

from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',s)
def tile(draw,cx,cy,span,w,h):
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);c=cairo.Context(sf);z=h/span;c.translate(w/2,h/2);c.scale(z,z);c.translate(-cx,-cy);draw(Ctx(c,0));sf.flush()
    a=np.ndarray((h,w,4),np.uint8,sf.get_data()).copy();al=Image.fromarray(a[:,:,3]);bg=Image.new('RGB',(w,h),'#EDE6DA');bg.paste(Image.fromarray(a[:,:,2::-1].copy()),(0,0),al)
    s=Image.new('RGB',(w,h),'#EDE6DA');s.paste('black',(0,0,w,h),al.point(lambda v:255 if v>200 else 0));return bg,s
def whole(turn,strain,load):
    def d(k):
        fl=FLOOR[2];back(k,fl,turn,strain,load);front(k,fl,turn);grip(k,fl,turn)
    return d
if __name__=='__main__':
    B=[(SH0+40+j*26,0,0) for j in range(6)]
    P=[('1  Lengva: viena ranka',dict(turn=0.,strain=.12,lean=-.03,load='bundle',bundles=[B[0],(455,205,.12)])),
       ('2  Sunkiau: spaudžia svoriu',dict(turn=.5,strain=.55,lean=.08,bundles=B[:3])),
       ('3  Traukia atgal',dict(turn=.75,strain=.5,lean=-.04,x=262,bundles=B[:4],load=None)),
       ('4  Stringa: koja į presą',dict(turn=.10,strain=.98,lean=-.10,knee=.8,x=277,load='jam',bundles=B[:5],look=(.5,-.2)))]
    W=20+4*560;S_=Image.new('RGB',(W,2150),'#F6F3EC');d=ImageDraw.Draw(S_)
    d.text((20,16),'Pinigų presas v1',font=F(32),fill='#1F2A44')
    for i,(t,tr,st,ld) in enumerate([('Presas pakilęs, pluoštas paruoštas',0.,.12,'bundle'),('Presas spaudžia',.5,.5,None),('Stringa: suglamžytas banknotas',.40,.98,'jam')]):
        a,s=tile(whole(tr,st,ld),318,FLOOR[2]-226,490,540,760);x=20+i*560;S_.paste(a,(x,70));d.text((x,842),t,font=F(21,0),fill='#333')
        if i==0:S_.paste(s.resize((540,760)),(20+3*560,70))
    d.text((20+3*560,842),'Siluetas',font=F(21,0),fill='#333')
    y=900
    for i,(t,p) in enumerate(P):
        sf,n=basement(**p);print(t,n);sf.write_to_png(PTH.OUT+f'/pr{i}.png');im=Image.open(PTH.OUT+f'/pr{i}.png').convert('RGB');x=20+i*560
        d.text((x,y),t,font=F(24),fill='#1F2A44');S_.paste(im.resize((540,960)),(x,y+42));S_.paste(im.resize((135,240)),(x,y+1000+2))
    S_.save(PTH.OUT+'/payday_uptimez_presas_v1.png')
