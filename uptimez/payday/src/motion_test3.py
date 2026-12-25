"""Motion test 3 (hangs within the first second, a dead stop before the break, the note slips down the chute, the robot's one finger) of the press gag: one camera, seven beats, no sound, rig hands. 30 fps, 540x960."""
import payday_paths as PTH
from press4 import *
import subprocess as sp,sys
DUR=12.6;FPS=30
def E(x):x=max(0,min(1,x));return x*x*(3-2*x)
def R(t,a,b):return E((t-a)/(b-a))
def keys(t,K):
    if t<=K[0][0]:return K[0][1]
    for (a,v),(b,w) in zip(K,K[1:]):
        if t<=b:
            u=E((t-a)/(b-a));return tuple(p+(q-p)*u for p,q in zip(v,w)) if isinstance(v,tuple) else v+(w-v)*u
    return K[-1][1]
JAM,CR=4.70,6.35
import robot_ps
OFF,STOP,LEN=.70,CR-.10,.34                                             # the film starts here on the old clock; the dead stop before the break
PRESS,GO=11.02,11.30                                                    # the robot's finger; the lift leaves
WA,WB,WS=1.95,6.10,1.20                                             # the struggle plays faster: 1.2 s less before the break
def warp(t):
    e=WB-WS
    return t if t<WA else WA+(t-WA)*(WB-WA)/(e-WA) if t<e else t+WS
def clock(f):
    """film time -> (action time, how far into the dead stop or None)"""
    x=f+OFF;t=warp(x)                                                       # no dead stop (Tomas 12-23: it looked like a bug): its time goes into the strain, which climbs without a break
    x0=WA+(HANG-WA)*(WB-WS-WA)/(WB-WA);x1=STOP+LEN-WS
    if x<x0:return t,None
    if x<x1:return HANG+(x-x0)*(STOP-HANG)/(x1-x0),None
    return t-LEN,None
HANG=3.05
HITF=.067                                                               # two frames of the blow, no more
def rise(t):u=max(0,t-GO);return 640*min(1,u/1.22)**2.1
def turn(t):
    if t<1.35:return 1.12*(t/1.35)
    if t<1.85:return 1.12
    if t<2.75:return 1.12+.20*R(t,1.85,2.75)
    if t<3.05:return 1.32+.46*R(t,2.70,3.05)
    if t<JAM:return keys(t,[(3.05,1.78),(3.5,1.84),(3.75,1.83),(4.25,1.98),(4.45,2.05),(JAM,2.10)])+.004*math.sin(t*75)
    return 2.10+.012*R(t,JAM,CR)+.004*math.sin(t*80)
def cross(n):
    lo,hi=0,JAM
    for _ in range(40):
        m=(lo+hi)/2
        if turn(m)<n:lo=m
        else:hi=m
    return hi
EV=[(-.12,2),(cross(1),3),(cross(2),4),(CR+.10,5)]                       # when a bundle leaves the table, its place in the pile
def money(k,fl,t):
    fx=[]
    pile(k,fl,2)
    for te,i in EV:
        u=t-te
        if u<0:continue
        q,row=PYR[i];tx,ty=SH0+33+q*30,row*64
        if u>=.62:bundle(k,tx,fl-ty,1.16)
        else:
            x,y,a,s=keys(u,[(0,(404,316,1.2,.66)),(.14,(434,302,.55,.80)),(.32,(450,262,.45,.92))]) if u<.32 else (0,0,0,0)
            if u>=.32:
                v=(u-.32)/.30;x=448+(tx-448)*E((v-.55)/.45);y=262+(ty-262)*v*v;a=.45*(1-v);s=.92+.24*v
            fx.append((x,y,a,s,u))
    return fx
def limb_ik(t,x,lean,up,fl):
    hx,hy=handle(turn(t),fl);hy+=up;dx,dy=hx-x,hy-fl;ca,sa=math.cos(-lean),math.sin(-lean)
    X=(dx*ca-dy*sa)/S-DSH[0];Y=(dx*sa+dy*ca)/S+DSH[1];u,v=48,54;d0=math.hypot(X,Y);d=min(d0,u+v-.5);base=math.atan2(X,Y);q=math.acos(max(-1,min(1,(u*u+d*d-v*v)/(2*u*d))));best=None
    for sg in(-1,1):
        a1=base+sg*q;ey=u*math.cos(a1);w=math.atan2(X-u*math.sin(a1),Y-ey)
        if best is None or ey>best[0]:best=(ey,math.degrees(a1),math.degrees(w-a1))
    return best[1],best[2],d0-(u+v)
def bent(c,x,fl,lean,u):
    """the bracing leg on its way from the floor to the step"""
    import don_v4 as dv
    k=Ctx(c,0);h=(x+25-150*math.sin(-lean),fl-134);an=(x+24+(337-x-24)*u,fl-12-58*u-16*math.sin(math.pi*u));T=63;d=min(math.dist(h,an),2*T-.5);q=math.sqrt(T*T-(d/2)**2);D=math.dist(h,an)
    ux,uy=(an[0]-h[0])/D,(an[1]-h[1])/D;kn=(h[0]+ux*d/2+uy*q*(-1 if uy<0 else 1),h[1]+uy*d/2-ux*q)
    c.set_line_join(1);c.set_line_cap(1)
    for a,b,w,col in((kn,(an[0],an[1]-8),33,tuple(v*.86 for v in dv.KHAKI)),(h,kn,42,dv.KHAKI)):
        for cc,lw in((INK,w+5),(col,w)):c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(*a);c.line_to(*b);c.stroke()
    c.set_line_cap(0);c.set_source_rgb(*INK);c.set_line_width(2.2);c.new_path();c.arc(kn[0]-2,kn[1]+1,13,-.3,1.7);c.stroke()
    rect(k,an[0]-20,an[1]-14,40,10,dv.KHAKI,995,shadow=False,lw=2)
    c.new_path();c.move_to(an[0]-19,an[1]-3);c.line_to(an[0]+15,an[1]-3);c.curve_to(an[0]+27,an[1]-2,an[0]+36,an[1]+1,an[0]+36,an[1]+9);c.line_to(an[0]-20,an[1]+9);c.close_path();c.set_source_rgb(.24,.18,.13);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.4);c.stroke()
def face(t):
    if DEAD[0] is not None and DEAD[0]>.10:return 94,'full'
    for a,f,m in((12.42,117,'full'),(12.32,103,'full'),(11.16,95,'full'),(9.98,117,'full'),(9.88,103,'full'),(9.38,117,'full'),(9.12,91,'full'),(8.72,94,'full'),(8.00,119,'full'),(7.30,75,'full'),(CR,119,'full'),(JAM,31,'full'),(3.02,38,'full'),(1.42,100,'full_m')):
        if t>=a:return f,m
    return 75,'full'
WORST=[-99,0];DEAD=[None]
def body(c,fl,t):
    k=Ctx(c,0);th=2*math.pi*turn(t)
    x=keys(t,[(1.3,273.),(1.6,264.),(1.95,264.),(2.35,274.),(2.62,272.),(2.8,273.),(3.1,270.),(4.6,270.),(4.9,278.),(CR,278.),(CR+.15,286.),(7.05,262.)])
    lean=keys(t,[(1.3,-.02),(1.55,.05),(2.55,.055),(2.8,.10),(3.1,-.055),(3.5,-.08),(3.75,-.05),(4.25,-.085),(JAM,-.05),(5.0,-.10),(5.25,-.085),(5.6,-.108),(5.8,-.09),(6.15,-.112),(CR,-.10),(CR+.13,-.13),(CR+.45,-.02),(7.05,.012),(7.25,0.),(7.42,-.022),(7.85,-.015),(8.05,.03),(8.6,.035),(8.95,0.)])
    if t<1.40:g=1-R(t,1.28,1.40);lean+=.055*math.sin(th-1.)*g;x+=7*math.sin(th-1.)*g
    up=keys(t,[(1.40,0.),(1.52,-5.),(1.68,30.),(1.80,25.),(1.95,28.),(2.2,24.),(2.74,0.)]) if t<2.74 else 0.
    squash=keys(t,[(1.38,1.),(1.52,.955),(1.68,1.02),(1.85,1.),(2.70,1.),(2.80,.965),(2.95,1.),(CR+.13,1.),(CR+.40,.965),(CR+.60,1.)])
    if 1.68<t<2.7:lean+=.028*math.sin((t-1.68)*7.5)*(1-R(t,2.3,2.7))
    if 3.1<t<CR:lean+=.0035*math.sin(t*68)
    up=max(up,0) if t>1.56 else 0
    a1,a2,over=limb_ik(t,x,lean,up,fl)
    if t<CR and over>WORST[0]:WORST[:]=[over,t]
    free=keys(t,[(CR,(24.,108.)),(CR+.09,(62.,96.)),(CR+.20,(74.,84.)),(CR+.48,(26.,112.)),(7.05,(14.,136.)),(7.40,(12.,144.)),(7.90,(13.,138.)),(8.08,(30.,70.)),(8.20,(50.,34.)),(8.32,(34.,74.)),(8.45,(56.,30.)),(8.66,(46.,40.)),(8.90,(20.,84.)),(9.34,(20.,84.)),(9.62,(8.,0.))])
    if t>=CR:
        b=R(t,CR,CR+.08);a1,a2=a1+(free[0]-a1)*b,a2+(free[1]-a2)*b
    la=keys(t,[(CR,(-8.,0.)),(CR+.1,(-12.,-26.)),(CR+.5,(-4.,0.))])
    st=R(t,JAM+.02,JAM+.20)*(1-R(t,CR+.02,CR+.22))
    f,m=face(t);df.SCHEDULE['p']=[(0,99,f,m)];df.CUR[0]=('p',1)
    import don_v4 as dv
    keep,b0=don_ps._legs,dv.staff_badge;dv.staff_badge=lambda*a,**kw:None
    def one_leg(k_,x_,feet,s,u):
        q=k_.c;q.save();q.translate(x_,feet);q.scale(s,s);w=don_ps.WAIST_Y
        cut(k_,[(-45,w),(30,w),(20,w+26),(0,w+40),(-3,-10),(-47,-10)],dv.KHAKI,shadow=False,lw=2);cut(k_,[(-50,-12),(4,-12),(6,2),(-52,2)],(.24,.18,.13),shadow=False,lw=2);q.restore()
    don_ps._legs=one_leg
    if up>2:
        fill(c,x-44,fl-3,92,5,(0,0,0),.28*(1-up/60));shoes_hang(c,x,fl,lean,up)
    c.save();c.translate(x,fl-up);c.scale(1+(1-squash)*.5,squash);c.translate(-x,-fl)
    try:ST._canon_draw(lambda:don_ps.don(k,x,fl,S,pose=(la[0],la[1],a1,a2),lean=lean,knee=.6 if st>.02 else 0))
    finally:don_ps._legs=keep;dv.staff_badge=b0;df.CUR[0]=None
    if st>.02:bent(c,x,fl,lean,st)
    if t>=CR+.05:soot(c,x,fl,lean,1.)
    c.restore()
def wheel_fly(t):
    """it shoots up, hits the ceiling, drops, bounces twice, rolls a little and settles: (x, height, angle, squeeze, wobble, size)"""
    u=t-CR;T=[(0,212),(.15,385)]
    x=keys(u,[(0,384.),(.15,378.),(.50,344.),(.80,352.),(1.02,347.),(1.25,350.)])
    if u<.15:h=212+173*(1-(1-u/.15)**2)
    elif u<.45:v=(u-.15)/.30;h=385-334*v*v
    elif u<.75:v=(u-.45)/.30;h=51+4*62*v*(1-v)
    elif u<.95:v=(u-.75)/.20;h=51+4*17*v*(1-v)
    else:h=51
    a=crank(turn(CR))-17*min(u,.45)-6.5*max(0,min(u,.95)-.45)-.8*R(u,.95,1.3)
    wob=.10*math.sin(u*19)*math.exp(-3.2*max(0,u-.45)) if u>.45 else 0
    return x,h,a,.86+.05*math.sin(u*18)*(u<.9),wob,1+.22*math.sin(math.pi*min(1,u/.45))
ARM=(150.,26.)
def _hand():
    import robot_tg as rt
    o,rt.tg_badge=rt.tg_badge,lambda*a,**kw:None
    h=robot_ps.robot(Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,9,9)),0),0,0,1.08,arms=((-8,0),(8+ARM[0],ARM[1])))['hands'][1];rt.tg_badge=o;return h
HAND=_hand()
def robot_at(k,x,fl,t):
    """nothing moves on it but one arm: up, one press on the lift button, down"""
    p=R(t,PRESS-.55,PRESS-.28)*(1-R(t,PRESS+.55,PRESS+.80));z=R(t,PRESS-.26,PRESS-.02)*(1-R(t,PRESS+.22,PRESS+.50))
    if z>.01:finger(k,x+HAND[0],fl+HAND[1],SH0+CW/2-14,fl-374,z)          # behind its head: nothing crosses the face
    rig(k.c,'robot',x,fl,1.08,dim=.16,pose=(-8,0,8+ARM[0]*p,ARM[1]*p))
def finger(k,x,y,tx,ty,z):
    """its telescope, out of the raised hand to the button"""
    ex,ey=x+(tx-x)*z,y+(ty-y)*z;c=k.c;c.set_line_cap(1)
    for i,w in enumerate((11,8,5.5)):
        a,b=i/3,(i+1)/3;p=[(x+(ex-x)*q,y+(ey-y)*q) for q in(a,b)]
        for col,lw in((INK,w+4),((.66,.70,.76),w)):c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(*p[0]);c.line_to(*p[1]);c.stroke()
    c.set_line_cap(0);
    c.new_path();c.arc(ex,ey,7.5,0,7);c.set_source_rgb(.45,.85,.95);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.4);c.stroke()
PARTS=((-150,150,9,.0),(-95,240,7,1.),(40,205,8,2.),(-30,290,6,3.))
def debris(k,fl,u):
    """four small nuts out of the hub; they stay where they stop"""
    c=k.c
    for vx,vy,rr,p in PARTS:
        tl=(vy+math.sqrt(vy*vy+4*620*(212-rr)))/(2*620);v=min(u,tl);x=WH[0]+vx*v;h=212+vy*v-620*v*v
        if u>tl:w=min(1,(u-tl)/.22);x+=vx*.10*w;h=rr+22*4*w*(1-w)*.8
        c.save();c.translate(x,fl-h);c.rotate(p+min(u,tl+.22)*14);c.new_path()
        for i in range(6):c.line_to(rr*math.cos(i*math.pi/3),rr*math.sin(i*math.pi/3))
        c.close_path();c.set_source_rgb(.80,.66,.30);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.2);c.stroke();c.new_path();c.arc(0,0,rr*.36,0,7);c.fill();c.restore()
def bang(k,x,y,u):
    """the instant it lets go: a drawn burst behind the wheel, held with the picture (no flash frame)"""
    c=k.c
    for r0,r1,col in((90,54,(1,.80,.20)),(66,38,(1,.95,.62))):
        n=13;pts=[]
        for i in range(2*n):
            q=(r0*(1+.16*math.sin(i*2.7)) if i%2==0 else r1)*u;pts.append((x+q*math.cos(i*math.pi/n+.2),y+q*math.sin(i*math.pi/n+.2)))
        cut(k,pts,col,shadow=False,lw=3)
def frame_at(f,scale=1):
    t,DEAD[0]=clock(f);hold=CR-HITF<=t<CR;t0=t;live=f+OFF
    if hold:t=CR-HITF
    fl=FLOOR[2];cx,cy,z=401,2*FH+FH/2+26,1.17
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,540*scale,960*scale);c=cairo.Context(sf);zz=z*scale;ox,oy=270*scale-cx*zz,480*scale-cy*zz
    c.set_source_surface(static(zz),round(ox-600*zz),round(oy-500*zz));c.paint();c.translate(round(ox),round(oy));c.scale(zz,zz);k=Ctx(c,0)
    desk(k,150,250,FLOOR[1])
    sh=1.3*R(t,3.1,3.6)+1.3*R(t,JAM,5.2)+1.2*R(t,5.6,6.2)
    if t>=CR:sh=11*math.exp(-6.5*(t-CR))
    j=sh*math.sin(t*95);tilt=.016*R(t,JAM,5.0)*(1-R(t,CR,CR+.1))+(.05*math.sin((t-CR)*21)*math.exp(-6*(t-CR)) if t>=CR else 0)+.0012*sh*math.sin(t*83)*(t<CR)
    st=keys(t,[(0,.08),(.72,.08),(.95,.34),(1.12,.22),(1.4,.38),(1.8,.55),(2.6,.50),(3.0,.40),(4.4,.82),(JAM,.92),(5.2,1.02),(CR,1.06),(CR+.10,1.14),(CR+.28,-.03),(CR+.40,.06),(CR+.55,0.)])
    if 3.2<t<CR:st+=.024*math.sin(t*61)*(1+1.8*R(t,JAM,5.3))
    T=turn(t) if t<CR else turn(CR)+.52*R(t,CR,CR+.12)
    bend=.25*R(t,3.1,4.4)+.75*R(t,JAM+.2,6.1)
    hopp=15*math.sin(math.pi*min(1,(t-CR)/.20))+5*math.sin(math.pi*max(0,min(1,(t-CR-.20)/.13))) if t>=CR else 0
    c.save();c.translate(j,-hopp);step(k,fl);c.translate(X0+40,fl);c.rotate(tilt);c.translate(-X0-40,-fl);back(k,fl,T,st,'jam' if JAM<=t<CR else None);c.restore()
    am=.35*R(t,3.3,4.2)+.45*R(t,JAM,5.4) if t<CR else .8+.5*(1-R(t,CR+.2,CR+1.))-1.3*R(t,CR+.5,CR+1.4)
    if t<7.75:smoke(k,fl,max(0,am)*(1-.75*R(DEAD[0] or 0,0,.12)),live*.75,.3*R(t,JAM,5.5)+.35*R(t,CR,CR+.1))
    else:wisps(k,fl)
    if CR<=t<CR+.62:
        u=(t-CR)/.62
        for i,(bx,by,br,dx) in enumerate(((410,418,19,26),(368,404,17,-30),(392,440,24,0),(418,340,15,34),(362,330,14,-26),(390,372,20,6))):puff(k,bx+dx*u,fl-by-30*u,br*(.75+1.15*E(u*1.6)),1-R(u,.40,1),.55,6+i)
    up=rise(t);LF=fl-up
    lift(k,LF,-1 if t>=PRESS else 0);rb=24*R(t,8.72,9.02)-2.5*math.sin(math.pi*R(t,9.02,9.16))
    robot_at(k,SH0+CW/2+rb,LF,t)
    fly=money(k,LF,t) if up else money(k,fl,t);slide(k,fl)
    for x,y,a,s,u in fly:
        if u>.36:whoosh(k,x,fl-y-92,fl-y-72)
        bundle(k,x,fl-y,s,a)
    c.save();c.translate(j,0)
    if t<CR:
        x,y=HUBXY(fl);rect(k,x-9,y,18,WH[1]-140,DARK,961,shadow=False,lw=2);bent_wheel(k,x,y,RW-5,crank(T),bend+.05*math.sin(t*70)*R(t,JAM,5))
    else:axle(k,fl)
    c.restore()
    if hold:bang(k,*HUBXY(fl),.72+.28*min(1,(t0-CR+HITF)/.05));rect(k,WH[0]-9,fl-WH[1],18,30,DARK,961,shadow=False,lw=2);bent_wheel(k,WH[0]+3*math.sin(t0*190),fl-WH[1],RW-5,crank(T),1.25)
    body(c,fl,t)
    if t>=CR:
        x,h,a,sx,wob,sz=wheel_fly(t);u=t-CR;debris(k,fl,u)
        if .14<u<.27:sparks(k,x,fl-430,5,3,.8)
        for tb,q in((.45,1.),(.75,.6)):
            if tb<=u<tb+.14:
                for g in(-1,1):puff(k,x+g*(34+90*(u-tb)),fl-7,(7+38*(u-tb))*q,1-R(u-tb,.07,.14),0,4)
        if u<.45:
            for r0 in(57,64):c.set_line_cap(1);c.set_source_rgb(*INK);c.set_line_width(2.4);c.new_path();c.arc(x,fl-h,r0,.8,1.9);c.stroke();c.new_path();c.arc(x,fl-h,r0,3.9,5.0);c.stroke()
        bent_wheel(k,x,fl-h,(RW-5)*sz,a,.35-.1*R(u,.0,.5),sx,wob)
    for ts,n,w in((4.78,4,0),(5.30,5,0),(5.62,4,0),(6.02,6,0),(CR,11,1),(CR+.13,7,1)):
        u=t-ts
        if 0<=u<.15:sparks(k,*( (CAM[0],fl-330) if not w else HUBXY(fl)),n,int(ts*10)+int(u*15),.85+2.6*u)
    if t>=CR+.45:                                                    # one thin wisp off his scorched head
        q=R(t,CR+.45,CR+.9);hx=keys(t,[(CR+.4,272.),(7.05,262.)])-6
        for col,lw in((INK,5.),((.80,.81,.82),2.8)):
            c.set_line_cap(1);c.set_source_rgba(*col,q);c.set_line_width(lw);y0=fl-440;m=4*math.sin(t*3);c.move_to(hx-26,y0+10);c.curve_to(hx-34+m,y0,hx-17-m,y0-9,hx-26,y0-19);c.curve_to(hx-33-m,y0-28,hx-20+m,y0-34,hx-25,y0-42);c.stroke()
        c.set_line_cap(0)
    # the bolt works loose, then flies
    if t>JAM+.3:
        if t<CR:b=R(t,JAM+.3,CR);bolt(k,346-7*b,fl-350-1.5*math.sin(t*50)*b,-1.2-.5*math.sin(t*9)*b,1.25)
        else:
            u=min(t-CR,.62);h=max(6,350+170*u-1180*u*u);bolt(k,340-66*u,fl-h,-1.2+(2.77 if u>=.62 else 13*u),1.25)
    # his one note
    if t>=6.95:
        if t<7.25:v=(t-6.95)/.30;note(k,396-30*v,fl-330-26*math.sin(math.pi*v)+12*v,.7+.75*v,1.6*(1-v)-.12)
        elif t<8.00:note(k,366,fl-318-3*math.sin(math.pi*R(t,7.35,7.8)),1.45,-.12+.05*math.sin((t-7.3)*11)*(7.3<t<7.9))
        elif t<8.70:
            u=t-8.00
            if u<.34:x,y,an=keys(u,[(0,(366,318,-.12)),(.12,(402,322,.10)),(.22,(436,306,.55)),(.34,(456,268,.95))])
            else:v=(u-.34)/.36;x=456+106*E((v-.22)/.70)+5*math.sin(v*6.5);y=268-262*v**.95;an=.95+.9*math.sin(v*7)
            note(k,x,fl-y,1.4-.1*u,an)
        else:
            c.save();c.translate(562,LF-3);c.scale(1.5,.62);note(k,0,0,1.);c.restore()
            if rb>1:
                x=SH0+CW/2+rb;hop=5*R(t,8.86,8.95);c.save();c.rectangle(x-28,LF-52,56,47+5-hop);c.clip();rig(c,'robot',x,LF-hop,1.08,dim=.16);c.restore()
    return sf
if __name__=='__main__':
    if len(sys.argv)>1:
        ts=[float(v) for v in sys.argv[1:]];W=270;I=Image.new('RGB',(W*min(8,len(ts)),480*((len(ts)+7)//8)))
        for i,t in enumerate(ts):
            s=frame_at(t);a=np.ndarray((960,540,4),np.uint8,s.get_data())[:,:,2::-1].copy();I.paste(Image.fromarray(a).resize((270,480)),((i%8)*W,(i//8)*480))
        I.save(PTH.OUT+'/mt.png');print(WORST);sys.exit()
    p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','540x960','-r','30','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',PTH.OUT+'/payday_uptimez_judesio_testas_v3.mp4'],stdin=sp.PIPE)
    for f in range(int(DUR*FPS)):s=frame_at(f/FPS);s.flush();p.stdin.write(bytes(s.get_data()))
    p.stdin.close();p.wait();print(WORST)
