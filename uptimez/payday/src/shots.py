import payday_paths as PTH
from world import *
def ez(t):t=max(0,min(1,t));return t*t*(3-2*t)
def ramp(t,a,b):return ez((t-a)/(b-a))
DUR=10.0
# lift: t -> floor index (0 top, 2 bottom). Payday comes DOWN and shrinks.
def lift_at(t):
    return ramp(t,2.6,3.6)+ramp(t,5.4,6.4)-2*ramp(t,8.7,9.7)
def lift_dir(t):
    d=lift_at(t+.03)-lift_at(t-.03);return 0 if abs(d)<.004 else (1 if d>0 else -1)
def bundles(t):
    """(on the lift, Father, Don, robot, Pam) with the moving fraction"""
    return ramp(t,1.3,2.1),ramp(t,4.1,4.8),ramp(t,7.2,7.8)
def stackpos(i):return SH0+CW/2-40+(i%3)*40,-(i//3)*0
_static={}
def static(z):
    if z not in _static:
        # one tall image of the set at this scale
        w,h=int(2300*z),int(2600*z)
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h);c=cairo.Context(sf);c.scale(z,z);c.translate(600,500);static_set(Ctx(c,0));_static[z]=sf
    return _static[z]
FORCE=[None]
def actors(c,t,strain=True):
    k=Ctx(c,0);f0,f1,f2=FLOOR
    L=lift_at(t);feet=f0+FH*L
    a,b,e=bundles(t)
    who=0 if t<2.8 else 1 if t<5.6 else 2
    # Father
    c.save();c.rectangle(0,0,SH0,f0-90);c.clip()
    rig(c,'father',PX,f0,S,look=(.6*(1-ramp(t,1.3,2))+0,.4*a));c.restore()
    desk(k,150,250,f0);da_cups.cup_saucer(k,206,f0-98,1.15)
    # Don
    c.save();c.rectangle(0,FH,SH0,f1-FH-90);c.clip()
    rig(c,'don',PX,f1,S,look=(.7*ramp(t,3.0,3.6)*(1-b),.5*b));c.restore()
    desk(k,150,250,f1)
    # Pam and the machine
    st=(math.sin(t*2*math.pi/1.25)+1)/2*(1-ramp(t,5.6,6.2)*(1-ramp(t,9.2,9.6)))
    if FORCE[0] is not None:st=FORCE[0]
    mach_v2(k,f2,t,st)
    hand=lever_hand(st);p2=pam_ik(hand)
    pump_v2(k,f2,hand,st)
    rig(c,'pam',PX-8,f2,S,pose=(-8,0,p2[0],p2[1]),look=(.7*ramp(t,5.9,6.4)*(1-ramp(t,8.6,9)),0))
    rect(k,174,f2-62,46,62,(.74,.57,.38),890,shadow=False,lw=2);da_cups.mug(k,197,f2-60,1.15,handle=-1)
    # the lift
    lift(k,feet,lift_dir(t))
    rig(c,'robot',SH0+CW/2,feet,1.08,dim=.0 if t<1.2 else .16)
    # money: 6 bundles in front of the robot; Father keeps 3, Don 2, the robot 1
    for i in range(6):
        hx=SH0+38+i*24+(0 if i<3 else 0);hy=feet
        if i<3:u=a;tx,ty=252+i*32,f0-94
        elif i<5:u=b;tx,ty=238+(i-3)*36,f1-94
        else:u=0;tx,ty=hx,hy
        u2=max(0,min(1,u*1.5-.25*(i%3)))
        if i==5 and e>0:
            c.save();c.push_group();bundle(k,mixx(hx,SH0+CW/2,e),hy-150*e,.95*(1-.35*e));c.pop_group_to_source();c.paint_with_alpha(1-ramp(e,.75,1));c.restore();continue
        x=mixx(hx,tx,u2);y=mixx(hy,ty,u2)-60*math.sin(math.pi*u2)
        bundle(k,x,y,.95)
    if e>=1:                                             # Pam gets the paper band
        u=ramp(t,7.8,8.4);x=mixx(SH0+40,372,u);y=mixx(feet-40,f2-108,u)-40*math.sin(math.pi*u)
        if t<9.3:band_v2(k,x,y,1.05)
def mixx(a,b,u):return a+(b-a)*u
# ---------------- cameras: (cx, cy, zoom)
WIDE=(520,735,.515)
def cam(name,t):
    L=lift_at(t);cy=FH*L+FH/2+26
    ride=(404,cy,1.17)
    if name=='A':return WIDE
    if name=='B':return ride
    if t<.9:return WIDE
    if t<8.55:return ride
    return WIDE
def frame(name,t,scale=1.):
    cx,cy,z=cam(name,t)
    W,H=int(540*scale),int(960*scale)
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf)
    zz=z*scale;ox=W/2-cx*zz;oy=H/2-cy*zz
    st=static(zz);c.set_source_surface(st,round(ox-600*zz),round(oy-500*zz));c.paint()
    c.translate(round(ox),round(oy));c.scale(zz,zz)
    actors(c,t)
    return sf
if __name__=='__main__':
    from PIL import Image
    ks=[('A',.3),('B',1.0),('B',4.0),('B',7.0),('B',3.1)]
    S_=Image.new('RGB',(len(ks)*550,960))
    for i,(n,t) in enumerate(ks):
        frame(n,t,2).write_to_png(PTH.OUT+f'/s{i}.png');S_.paste(Image.open(PTH.OUT+f'/s{i}.png').convert('RGB').resize((540,960)),(i*550,0))
    S_.save(PTH.OUT+'/shots.png')
