"""Token Limit v3: picture, the whole film in motion. 524 frames, 17.5 s."""
from frames import *
import numpy as np, sys
def sm(t,a,b): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def out(t,a,b): u=min(1,max(0,(t-a)/(b-a))); return 1-(1-u)**3
def spr(t,w=.6,z=.45): return 0. if t<=0 else 1-exp(-z*w*t)*(cos(w*sqrt(1-z*z)*t)+z/sqrt(1-z*z)*sin(w*sqrt(1-z*z)*t))
L=lambda a,b,u:a+(b-a)*u
P2=lambda a,b,u:tuple(L(x,y,u) for x,y in zip(a,b))
# ---- layers drawn once per camera
_L={}
def layer(c,key,fn,alpha=False):
    m=c.get_matrix(); k=(key,)+tuple(round(v,3) for v in m)
    if k not in _L:
        if len(_L)>14: _L.clear()
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920); q=cairo.Context(s); q.set_line_join(cairo.LINE_JOIN_ROUND); q.set_line_cap(cairo.LINE_CAP_ROUND); q.set_matrix(m); fn(q); _L[k]=s
    c.save(); c.identity_matrix(); c.set_source_surface(_L[k]); c.paint(); c.restore()
def base(c): wall(c); holder(c); doorway(c)
def base1(c): wall(c); doorway(c)
def pile_l(c):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1,1); x0,y0,x1,y1=DOOR; q=random.Random(3); yy=805
    while yy<2400:
        f=min(1,.45+(yy-805)/740*.9)
        for i in range(8):
            x=890+(i-3.5)*74*f+q.uniform(-14,14)
            if q.random()<.85: sheet(c,x,yy+q.uniform(-8,8),96,q.uniform(-.9,.9),.10,0,4)
            else: ball(c,x,yy+q.uniform(-8,8),52,q.random())
        yy+=58
BIG={}
def pile(c,p):
    """the whole heap rises as one drawing, so nothing in it flickers"""
    if p<=0: return
    m=c.get_matrix(); z=m.xx; k=round(z,3)
    if k not in BIG:
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(560*z),int(1000*z)); q=cairo.Context(s); q.set_line_join(cairo.LINE_JOIN_ROUND); q.set_line_cap(cairo.LINE_CAP_ROUND); q.scale(z,z); q.translate(-640,-700); pile_l(q); BIG[k]=s
    x0,y0,x1,y1=DOOR; c.save(); c.rectangle(x0+4,y0+4,600,y1-y0-4); c.clip(); c.translate(640,700+740-p); c.scale(1/k,1/k); c.set_source_surface(BIG[k]); c.paint(); c.restore()
def leaf(c,o):
    """door leaf, hinged on the right; o 0 closed .. 1 open"""
    if o>=.99: return
    x0,y0,x1,y1=DOOR; H=x1+150; c.save(); c.translate(H,0); c.scale(1-o,1); c.translate(-H,0)
    c.rectangle(x0,y0,H-x0,y1-y0); fs(c,hx('3db3ad'),8); c.set_source_rgb(*hx('2f9a95')); c.set_line_width(8); rr(c,x0+40,y0+60,x1-x0-110,380,16); c.stroke(); rr(c,x0+40,y0+500,x1-x0-110,440,16); c.stroke()
    rr(c,x0+22,y0+440,30,86,12); fs(c,hx('dbe8ee'),6); limb(c,[(x0+38,y0+480),(x0+118,y0+480)],14,hx('dbe8ee')); c.rectangle(x0,y1-24,H-x0,24); c.set_source_rgb(*hx('274a55')); c.fill(); c.restore()
def rm(c,p=0,o=1.,live=False,before=None):
    """room: heap p, door o; `before` is drawn in the corridor"""
    if live: wall(c); holder(c); doorway(c)
    else: layer(c,'base',base)
    pile(c,p); before and before(c)
    if o<.99: x0,y0,x1,y1=DOOR; leaf(c,o); rr(c,x0-26,y0-30,30,y1-y0+30,8); fs(c,hx('8fa9b8'),8)
    layer(c,'toilet',toilet)
def R_(kind,at,ang,k=1.,cuff=False,z=1.):
    return arm(kind,at,ang,1,True,cuff,z,k)
def reachA(u,a=0,kind='palm',A=((474,1290),-.06,.72),B=((548,980),-.62,1.)):
    at=P2(A[0],B[0],u); return arm(kind,leaned(at,a),L(A[1],B[1],u)-a,1,True,k_=L(A[2],B[2],u))
GRIP=lambda dx=0,dy=0,a=0:arm('reach',leaned((437+dx,1213+dy),a),.02-a,1,True,True,.80,.74)   # thumb and finger round the tube's end
PTR=GRIP
THROWN,DIP=(172,6),(42,-120)
WAY=[DIP,(18,-10),(58,96),TAKE]
def lift(u):
    """belly -> down at the side -> up, elbow bent: the arm never sticks straight out"""
    u=min(1.,max(0.,u))*3; k=min(2,int(u)); return P2(WAY[k],WAY[k+1],u-k)
def cyc(j,rel,first=-30):
    """robot's left arm between throws: thrown -> dips to the roll -> lifts the square -> looks -> throws"""
    T=[first]+list(rel); a=max([t for t in T if t<=j],default=T[0]); nx=[t for t in T if t>j]; b=nx[0] if nx else a+24
    u=(j-a)/(b-a); 
    if u<.28: A=lift(1-sm(u,0,.28)) if u>.06 else P2(THROWN,TAKE,u/.06)
    elif u<.52: A=lift(sm(u,.28,.50))
    elif u<.86: A=TAKE
    else: A=P2(TAKE,THROWN,sm(u,.86,1.))
    return A,u
def flights(c,j,rel,p,X=828,T=13):
    q=random.Random(5)
    for n,a in enumerate(rel):
        x1=q.uniform(880,1050); h=q.uniform(230,330); r0=q.uniform(-.4,.4); u=(j-a)/T
        if 0<=u<1:
            y1=1500-p*.9; x,y=L(X-130,x1,u),L(985,y1,u)-4*h*u*(1-u); sheet(c,x,y,102,r0+u*(3.2 if n%2 else -2.6),.13*sin(5*u+n),.2)
def rob(c,j,rel,X,rad,eye=None,turn=0.,tilt=0.,roll_=True,first=-30):
    A,u=cyc(j,rel,first); look='focus' if .45<u<.86 else 'happy'; hop=6*abs(sin(pi*min(1,u/.28))) if u<.28 else 0
    shake=7*sin((u-.55)*40)*(1 if .58<u<.80 else 0)
    ell(c,X,RGY+4,110,16); c.set_source_rgba(.15,.3,.32,.25); c.fill()
    A_.myai(c,X,RGY,RS,eye=eye or look,arms=(A,HOLDP),turn=turn-.12,tilt=tilt+shake+(6 if .45<u<.86 else 0),bob=hop)
    p=rh(-1,A,X); p=(p[0],p[1]-hop)
    if u>.26: k=sm(u,.26,.40); sheet(c,p[0]-22,p[1]-80*k-10,114*L(.55,1,k),-.10+.25*(1-k),.05); mitt(c,p,-1)
    right_roll(c,X,rad); return p,u
A_=A
def sweatdrop(c,x,y,j,t0,k=1.):
    u=(j-t0)/16.
    if 0<=u<1: sweat(c,x-6*u,y+120*u*u,k*min(1,u*5))
W=(540,960,1.)                                                                  # close shots drawn straight on the screen
WIDE=(15+540/.90,400+560/.90,.90)                                                 # the room, 10 % further back and held at its left edge: the robot's face stays clear of the apps' buttons
# ---- shots: (name, frames, function(c,j,n) -> (label, camera))
SK_=2.1                                                                         # the scrap, one size everywhere
def s1(c,j,n):
    """the bare tube is already turning; two flicks from below, the scrap rides round and falls"""
    fl=lambda t0:sin(pi*min(1,max(0,(j-t0)/7.))); f=fl(-3)+fl(9); PH[0]=.16*j+.9*out(j,0,8)+1.1*out(j,11,24); a=.035*sm(j,0,6)
    SCR[0]=False; rm(c,o=0,live=True); g=13
    if 0<j<g:                                                                   # it goes over the top and comes back round the front
        q=j/g*2*pi; y=1200-34*sin(q)
        if cos(q)>-.25: SCRAP(c,622-6*sin(q),y-4,SK_)
    elif j==0: SCRAP(c,622,1200,SK_)
    hoody(c,'nervous' if j<16 else 'confused',(C0,GRIP(0,-13*f,a)),gaze=16,lean=a)
    if j>=g: u=j-g; SCRAP(c,626+9*sin(u*.5),1204+2*u*u,SK_) if 1204+2*u*u<1560 else None
    sweatdrop(c,86,680,j,6,.9); return None,W
def s2(c,j,n):
    k=out(j,0,n); g=L(16,0,sm(j,9,13)); BLUSH[0]=1+.4*sm(j,9,16); PH[0]=0
    rm(c,o=0,live=True); hoody(c,'aghast',(C0,PTR()),gaze=g,blink=j in(9,10)); BLUSH[0]=1.; sweatdrop(c,398,770,j,3); return None,(372,945,L(1.56,1.66,k))
def s3(c,j,n):
    o=out(j,2,8); hop=abs(sin(pi*min(1,max(0,(j-7)/8.))))*26*(j<15); X=L(980,858,out(j,4,11))
    rm(c,o=o); BLUSH[0]=1+.45*exp(-.12*max(0,j-6))*(j>5)
    hoody(c,'shock' if 5<=j<14 else ('nervous' if j<5 else 'embarrassed'),(C0,PTR() if j<6 else C1),gaze=14,lean=-.05*sm(j,5,8)*(1-sm(j,14,20)),blink=j in(14,15)); BLUSH[0]=1.
    if j>3:
        P=(35,-125); q=hop; ell(c,X,RGY+4,110,16); c.set_source_rgba(.15,.3,.32,.25); c.fill(); c.save(); c.translate(0,-q); A.myai(c,X,RGY,RS,eye='happy',arms=(P,P),turn=-.2,tilt=5*sin(.7*j)*exp(-.08*j)); roll(c,X+6,1404,92,150)
        for i in(-1,1): p=rh(i,P,X); mitt(c,(p[0]+i*26,p[1]+10),i)
        c.restore(); leaf(c,o) if o<.8 else None
    sweatdrop(c,86,690,j,7,.9); BW[0]=L(258,417,out(j,8,14)); lab=None if j<8 else f'{max(1,int(round(100*sm(j,13,21))))} TOKENS'; return lab,W
def s4(c,j,n):
    u=spr(j-2,.5,.55); rm(c); hoody(c,'relieved',(C0,arm('palm',(478,L(1230,1140,u)),-.12+.06*sin(.9*max(0,j-10)),1,True,k_=L(.8,1,min(1,u)))),lean=.015*u)
    h=10*abs(sin(.42*j)); c.save(); c.translate(0,-h); hug(c,858,6); c.restore(); return '100 TOKENS',W
FL=(9,28)
def flaw(c,j,n):
    """close on the same scene: its eyes narrow at one bent corner. The robot's own arm, nothing added"""
    X=828; wall(c); doorway(c); sh=0 if j<11 else 9*sin((j-11)*1.1)*(1-sm(j,16,n))
    robot(c,'wide' if j<4 else 'focus',(TAKE,HOLDP),turn=-.45,tilt=4+sh,x=X,look=(-17,-5)); p=rh(-1,TAKE,X); x,y,S=p[0]-34,p[1]-96,150
    sheet(c,x,y,S,pi-.06,.05,.26+.03*sin(1.1*j)*(j>3),6); mitt(c,p,-1)
    if j>=5:                                                                    # look: here
        k=out(j,5,8); cx,cy=x-S*.40,y-S*.36
        for t in(-2.35,-1.75,-1.15): c.move_to(cx+cos(t)*26,cy+sin(t)*26); c.line_to(cx+cos(t)*(26+20*k),cy+sin(t)*(26+20*k)); c.set_source_rgb(*hx('d9483b')); c.set_line_width(5.5); c.stroke()
def s5(c,j,n):
    if FL[0]<=j<FL[1]: flaw(c,j-FL[0],FL[1]-FL[0]); return '100 TOKENS',W
    rel=[33]; rm(c,p=12*sm(j,39,42)); flights(c,j,rel,0,T=9); hoody(c,'confused' if j>14 else 'calm',(C0,reachA(.0,kind='palm') if j>3 else R_('palm',(478,1190),-.1,.9)),gaze=16,blink=j in(35,36))
    rob(c,j,rel,828,88,first=-4); return f'{100 if j<33 else 99} TOKENS',W
def s6(c,j,n):
    X=828; a=.10*sm(j,5,9)-.02*sm(j,16,22); u=out(j,5,10); snap=j>=11; rm(c,p=60)
    A=P2(DIP,(128,30),sm(j,0,5)) if j<10 else P2((128,30),(172,8),out(j,10,13)); 
    hoody(c,'confused' if j<5 else 'determined',(C0,reachA(u,a,'palm' if j<6 else 'reach',B=((528,1088) if snap else (490,1120),-.50,.84))),gaze=16,lean=a)
    ell(c,X,RGY+4,110,16); c.set_source_rgba(.15,.3,.32,.25); c.fill(); A_.myai(c,X,RGY,RS,eye='happy',arms=(A,HOLDP),turn=.05,tilt=L(-4,9,sm(j,10,14)))
    p=rh(-1,A,X); sheet(c,p[0]+(34 if snap else -30),p[1]-88,118,.30 if snap else -.15,.10*cos(.8*j)); mitt(c,p,-1); right_roll(c,X,82)
    if 11<=j<11: swish(c,((716,930),(722,900),(736,858),(756,850)),((690,915),(697,854),(712,856),(734,834)))
    if 12<=j<12:                                                       # his fingers snap shut on air
        for t in(-1.2,-.5,.2): x,y=706+cos(t)*26,950+sin(t)*26; c.move_to(x,y); c.line_to(x+cos(t)*30,y+sin(t)*30); c.set_source_rgb(*hx('3d676d')); c.set_line_width(7); c.stroke()
    sweatdrop(c,120,680,j,12,.9); return '98 TOKENS',W
RL=[7,13,19,24,28,32,35,38]
def s7(c,j,n):
    g=min(1,j/(n-2)); p=60+680*g**1.25; a=.06+.10*sm(j,4,12)+.02*sin(.9*j); rm(c,p=p); flights(c,j,RL,p,T=11)
    for q in(3,6): flights(c,j-q,[r for r in RL if r>18],p,X=846+q*6,T=10)
    k=abs(sin(.36*j)); hoody(c,'desperate' if j<11 else 'panic',(C0,reachA(.55+.45*k,a,'reach',B=((508,1090),-.50,.84))),gaze=14,lean=a)
    for t in(3,13,23): sweatdrop(c,140 if t%2 else 110,650,j,t,.9)
    rob(c,j,RL,838,L(82,30,g),eye=None if j<20 else 'wide',tilt=2); return f'{max(2,int(round(97-95*g**1.35)))} TOKENS',W
def s8(c,j,n):
    X=850; u=spr(j-1,.45,.5); rm(c,p=740); A=lift(sm(j,1,8)) if j<9 else P2(TAKE,(156,20),.6*exp(-.3*(j-8))*sin(1.1*(j-8))); robot(c,'happy',(A,HOLDP),turn=-.1,tilt=5*u,x=X); p=rh(-1,A,X); x,y=p[0]-20,p[1]-84
    if j>5: k=sm(j,5,9)*(1+.10*sin(.9*j)); rays(c,x,y,92,92+34*k)
    sheet(c,x,y,120,-.04,.04); mitt(c,p,-1); right_roll(c,X,25); return '1 TOKEN',(838,1160,L(1.5,1.64,out(j,0,n)))
def show_(c,X,A,j,talk=0,tilt=-4):
    robot(c,'happy',(A,(2,145)),turn=-.35,tilt=tilt,x=X,talk=talk); p=rh(-1,A,X); return p
def s9(c,j,n):
    X=854; rm(c,p=740); u=sm(j,4,n); a=.13*sm(j,2,14)-.02*sm(j,15,20); b=6*abs(sin(.45*j)); hoody(c,'starstruck',(C0,arm('palm',leaned((L(420,486,u),L(1300,1266,u)-b),a),-.10-a,1,True,k_=L(.62,.84,u))),gaze=0,lean=a)
    p=show_(c,X,SHOW,j); sheet(c,p[0]+2,p[1]-72,112,-.05+.02*sin(.5*j),.05); mitt(c,p,-1); tube_r(c,X); return '1 TOKEN',W
def s10(c,j,n):
    layer(c,'wall',wall); k=1+.07*sin(.6*j); rays(c,820,960,330,400*k,13,20,.26); limb(c,[(1240,1420),(1010,1200)],120,WHITE); sheet(c,852,980,440,-.05,.05+.012*sin(.5*j),0,17)
    ell(c,985,1190,110,110); fs(c,WHITE,17); ell(c,905,1120,46,46); fs(c,WHITE,14); x=L(-150,8,out(j,0,n-3))+2.5*sin(1.9*j); hand(c,'point',(x,1010+1.5*sin(2.3*j)),.02,True,3.0); return '1 TOKEN',W
def s11(c,j,n):
    X=L(854,834,out(j,3,7)); u=out(j,3,6); rm(c,p=740); drop=j>=36
    a=.11*(1-sm(j,14,40)); d1,d2,d3=sm(j,15,19),sm(j,27,31),sm(j,39,44); q=(d1+d2+d3)/3; fc='starstruck' if j<5 else ('eager' if j<16 else ('hopeful' if j<28 else ('confused' if j<40 else 'disbelief')))
    hoody(c,fc,(C0,arm('palm',leaned((L(486,466,q),L(1266,1318,q)),a),L(-.10,.55,q)-a,1,True,k_=L(.84,.78,q))),gaze=0 if j<5 else 12,blink=j in(15,27,39),lean=a)
    A=P2(SHOW,TAKE,u) if j>=5 else P2(SHOW,(60,-20),sm(j,2,5)); tk=abs(sin(.95*(j-7)))*.8 if 7<=j<53 else 0
    robot(c,'happy',(A,(2,145)),turn=L(-.35,-.1,u),tilt=L(-4,6,u)+4*tk*(1 if (j//8)%2 else -1),talk=tk,x=X); p=rh(-1,A,X); sheet(c,p[0]+L(2,-22,u),p[1]-L(72,80,u),114,.10*u,.06+.05*exp(-.2*max(0,j-6))*sin(1.2*j)); mitt(c,p,-1); tube_r(c,X)
    if 3<=j<11: swish(c,((716,1300),(700,1270),(688,1240),(680,1200)),((744,1290),(730,1262),(716,1236),(708,1200)))
    if j>=7:
        k=min(1.05,spr(j-6,.8,.55)); c.save(); c.translate(752,1040); c.scale(k,k); c.translate(-752,-1040); bubble(c,("YOU'VE REACHED","YOUR TOKEN LIMIT."),508,556,540,200,(752,1040),(742,0),54); c.restore()
    return ('1 TOKEN' if j<4 else '0 TOKENS'),W
def s12(c,j,n):
    layer(c,'wall',wall); lim=lambda a,b: (limb(c,[(-260+a,1420),(300+a,1142+b)],190,NAVY),c.save(),c.translate(312+a,1136+b),c.rotate(-.43),rr(c,-60,-118,96,236,34),fs(c,CUFF,17),c.restore())
    if j<4: x=L(60,95,j/3.); lim(x-330,-90); hand(c,'point',(x,1010),.02,True,3.0)
    else:
        a=10*exp(-.5*(j-4))*cos(2*(j-4)); lim(a,0); pinch(c,(330+a,1130),-.30,3.1); k=out(j,4,7)
        if j<12:
            for t in(-1.0,-.5,0,.5): x,y=742+cos(t)*(60+20*k),1000+sin(t)*(60+20*k); c.move_to(x,y); c.line_to(x+cos(t)*70*k,y+sin(t)*70*k); c.set_source_rgb(*hx('3d676d')); c.set_line_width(16); c.stroke()
    return '0 TOKENS',W
def s13(c,j,n): w=(505,1140); rm(c,p=740); hoody(c,'deadpan',(C0,grab(w)),blink=j in(13,14)); pinch(c,w,-.8,1.); return '0 TOKENS',(362,972,1.5)
def ev(expr,o,gaze=-14,blink=False): return lambda c: eva(c,expr,o,gaze) if o>.02 else None
def wv(c,j):
    W_=P2((88,56),(108,72),.5+.5*sin(1.05*j)); X=854; robot(c,'happy',(W_,(2,145)),turn=-.2,tilt=7+2*sin(1.05*j),x=X); tube_r(c,X); p=rh(-1,W_,X); sheet(c,p[0]-26,p[1]-74,104,-.25+.16*sin(1.05*j-.8),.10*cos(1.05*j),.2); mitt(c,p,-1)
def s14(c,j,n): o=.84*out(j,8,17); rm(c,p=740,before=ev('notices',o)); hoody(c,'deadpan',(C0,C1),gaze=0,blink=j in(5,)); wv(c,j); return '0 TOKENS',W
def s15(c,j,n):
    o=L(.84,1.,out(j,0,6))*(1-sm(j,24,30)); op=1-sm(j,29,34); X_=j>=3; rm(c,p=740,before=ev('notices' if j<3 else ('impressed' if j<20 else 'amused'),o)); BLUSH[0]=1+.6*sm(j,4,9)
    sh=5*sin(2.6*j)*(5<j<24); c.save(); c.translate(sh,-22*abs(sin(pi*min(1,max(0,(j-4)/6.))))*(j<10)); hoody(c,'deadpan' if j<4 else 'terrified',(C0,C1),gaze=0 if j<4 else 16); c.restore(); BLUSH[0]=1.
    for t,x in((5,86),(9,462),(13,60),(18,480)): sweatdrop(c,x,670,j,t,.95)
    wv(c,j); return '0 TOKENS',W
EVA={}
def eva_hand(c,x,y,z,open_=False):
    """the series' Gemini hands (her_G4 holds, her_G6 lets go) in Eva's own skin and yellow sleeve, coming down from the door; (x,y): the square's top edge under her thumb"""
    if open_ not in EVA:
        a=np.array(Image.open(R+'assets/hands-gemini-v1/'+('her_G6_bold_c' if open_ else 'her_G4_bold_a_nonote')+'.png').convert('RGBA')).astype(float)
        if open_: a[:,251:,3]=0                                                 # without its pencil
        r_,g_,b_=a[...,0],a[...,1],a[...,2]; v=a[...,:3].max(2); skin=(r_>b_+22)&(v>60); robe=(b_>g_+14)&(v>60)&~skin
        for m,base in((skin,EV.SKIN_E),(robe,EV.COAT)): f=np.percentile(v[m&(a[...,3]>200)],60); a[...,:3]=np.where(m[...,None],np.clip(np.array(base)*255*np.clip(v/f,0,1.06)[...,None],0,255),a[...,:3])
        a[...,:3]*=a[...,3:]/255; q=a[...,[2,1,0,3]].astype(np.uint8).copy(); EVA[open_]=(cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,q.shape[1],q.shape[0]),q)
    limb(c,[(x-196,y-600),(x-152,y-292)],104,EV.COAT)
    s,q=EVA[open_]; c.save(); c.translate(x,y); c.rotate(pi/2); c.scale(z,z); c.translate(*((-196,-120) if open_ else (-184,-70))); c.set_source_surface(s); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
Y1=820; IN=12; OUTY=290                                                                   # the door's lower edge, close; frames of s16 before the close shot
def lowfloor(c):
    c.rectangle(0,0,1080,1920); c.set_source_rgb(*hx('cfe6df')); c.fill(); c.set_line_width(9)
    for x in range(-600,1800,330): c.move_to(540+(x-540)*.8,Y1); c.line_to(540+(x-540)*1.7,1920); c.set_source_rgb(*hx('a9cfc9')); c.stroke()
    for y in(1080,1480): c.move_to(0,y); c.line_to(1080,y); c.stroke()
def lowdoor(c): c.rectangle(-20,-20,1120,Y1-90); c.set_source_rgb(*hx('3db3ad')); c.fill(); rr(c,170,-300,740,840,40); c.set_source_rgb(*hx('2f9a95')); c.set_line_width(20); c.stroke(); c.rectangle(-20,Y1-110,1120,120); fs(c,hx('274a55'),16)
def dots(c):
    for i in range(7):
        for jj in range(5): ell(c,560+i*66+(26 if jj%2 else 0),880+jj*68,9,9); c.set_source_rgb(*hx('c3d1db')); c.fill()
def s16(c,j,n):
    if j<IN:                                                                    # shut; a corner of paper comes through and he sees it
        rm(c,p=0,o=0); x0,y0,x1,y1=DOOR; u=out(j,4,9)
        c.save(); c.rectangle(500,y1,600,300); c.clip(); c.save(); c.translate(800,L(1470,1545,u)); c.scale(1,.56); sheet(c,0,0,200,.10,.05,0,9); c.restore(); c.restore(); under(c)
        hoody(c,'embarrassed' if j<7 else 'hopeful',(C0,C1),gaze=16,lean=.05*sm(j,7,11),blink=j in(5,6)); return '0 TOKENS',W
    i=j-IN; layer(c,'floor',lowfloor); u=out(i,0,7); dy=L(-250,OUTY,u)                # Eva pushes it all the way out, lets go, draws back
    c.save(); c.translate(0,dy); poly(c,WHOLE,'fffefb',16); dots(c); c.restore()
    back=sm(i,9,16); eva_hand(c,800,Y1+34+dy-(0 if i<8 else 14+600*back),1.45,True)
    if i>=12: k=out(i,12,19); c.save(); c.translate(-330*(1-k),240*(1-k)+OUTY); lowhand(c); c.restore()
    layer(c,'doorbottom',lowdoor); return '0 TOKENS',W
def claw(c,x,y):
    """MY AI's round hand on the square's edge, its arm coming down from the door"""
    limb(c,[(x+70,y-900),(x+40,y-90)],112,WHITE); ell(c,x+22,y-14,104,104); fs(c,WHITE,17); ell(c,x-62,y+48,45,45); fs(c,WHITE,14)
WHOLE=[(424,790),(384,1000),(350,1204),(560,1238),(1010,1216),(1000,790)]; TORN=[(424,790),(392,960),(446,985),(434,1032),(498,1060),(474,1112),(544,1150),(520,1232),(1010,1216),(1000,790)]
def lowhand(c,held=None): w=(104,1330); limb(c,[(-300,1760),(74,1362)],160,NAVY); c.save(); c.translate(84,1350); c.rotate(-.80); rr(c,-54,-100,84,200,30); fs(c,CUFF,16); c.restore(); pinch(c,w,-.72,2.6,held)
def s17(c,j,n):
    y1=820; rip=11; r=j>=rip; up=0 if not r else 34*(j-rip)**1.5; tug=(10*sin(1.5*j) if 4<=j<rip else 0); f=out(j,1,4); dy=OUTY*(1-sm(j,4,9))
    def floor(c):
        c.rectangle(0,0,1080,1920); c.set_source_rgb(*hx('cfe6df')); c.fill(); c.set_line_width(9)
        for x in range(-600,1800,330): c.move_to(540+(x-540)*.8,y1); c.line_to(540+(x-540)*1.7,1920); c.set_source_rgb(*hx('a9cfc9')); c.stroke()
        for y in(1080,1480): c.move_to(0,y); c.line_to(1080,y); c.stroke()
    layer(c,'floor',floor); c.save(); c.translate(tug,dy-up)
    poly(c,TORN if r else WHOLE,'fffefb',16)
    for i in range(7):
        for jj in range(5): ell(c,560+i*66+(26 if jj%2 else 0),880+jj*68,9,9); c.set_source_rgb(*hx('c3d1db')); c.fill()
    claw(c,770,L(y1-500-dy,y1+34,f))
    c.restore()
    def door_(c): c.rectangle(-20,-20,1120,y1-90); c.set_source_rgb(*hx('3db3ad')); c.fill(); rr(c,170,-300,740,840,40); c.set_source_rgb(*hx('2f9a95')); c.set_line_width(20); c.stroke(); c.rectangle(-20,y1-110,1120,120); fs(c,hx('274a55'),16)
    layer(c,'doorbottom',door_)
    b=(-60*out(j,rip,rip+5),50*out(j,rip,rip+5)) if r else (tug,dy); c.save(); c.translate(*b); w=(104,1330); limb(c,[(-300,1760),(74,1362)],160,NAVY); c.save(); c.translate(84,1350); c.rotate(-.80); rr(c,-54,-100,84,200,30); fs(c,CUFF,16); c.restore()
    tri=[(344,1096),(330,938),(462,1010)]; pinch(c,w,-.72,2.6,(lambda: poly(c,tri,'fffefb',14)) if r else None); c.restore()
    if r and j<rip+6:
        k=out(j,rip-1,rip+3)
        for t in(-2.4,-1.8,-1.2,-.6,0): x,y=440+cos(t)*(30+40*k),1030+sin(t)*(30+40*k); c.move_to(x,y); c.line_to(x+cos(t)*80*k,y+sin(t)*80*k); c.set_source_rgb(*hx('d9483b')); c.set_line_width(14); c.stroke()
    return '0 TOKENS',W
def s18(c,j,n):
    u=out(j,0,6); w=P2((492,1172),(505,1140),u); rm(c,o=0); look=j<14; a=.055*sm(j,3,8)*(1-sm(j,13,17)); hoody(c,'critic' if look else 'deadpan',(C0,grab(leaned(w,a))),gaze=14 if look else 0,blink=j in(13,14),lean=a); t=-.8+.16*sin(.55*j)*(j<14); fl=cos(.62*j) if 3<=j<19 else 1.
    def tri(): c.save(); c.translate(w[0]+158*cos(t),w[1]+158*sin(t)); c.scale(fl if abs(fl)>.12 else .12,1); SCRAP(c,0,0,SK_); c.restore()
    pinch(c,w,t,1.,tri); return '0 TOKENS',(372,972,1.5)
def s19(c,j,n):
    """he sticks the scrap on the bare tube, then takes the tube by its end again: frame 0"""
    PH[0]=0; rm(c,o=0,live=True); u=out(j,0,5); w=P2((452,1176),(474,1222),u)
    if j<9: hoody(c,'beaten',(C0,grab(w)),gaze=16); pinch(c,w,-.22,1.,lambda: SCRAP(c,w[0]+150,w[1]-24,SK_))
    else: SCRAP(c,622,1200,SK_); k=sm(j,9,13); hoody(c,'beaten',(C0,GRIP(0,-13*.97*sm(j,12,17))),gaze=0 if j<13 else 16)
    return None,P2((372,945,1.62),(540,960,1.),sm(j,9,n-1))
S=[('Empty tube',27,s1),('Panic',23,s2),('Caught',26,s3),('Relief',22,s4),('Not good enough',42,s5),('Grab',28,s6),('Chaos',39,s7),('The perfect one',24,s8),('Star eyes',24,s9),('Two millimetres',18,s10),('Limit',54,s11),('Empty pinch',16,s12),('Deadpan',25,s13),('Eva',24,s14),('Shame',36,s15),('Under the door',32,s16),('Rip',20,s17),('Triangle',26,s18),('Back on the tube',18,s19)]
ST=[sum(q[1] for q in S[:i]) for i in range(len(S)+1)]; N=ST[-1]
def frame(n):
    i=max(k for k in range(len(S)) if ST[k]<=n); j=n-ST[i]; fn=S[i][2]; SCR[0]=False; BLUSH[0]=1.; BW[0]=417.
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1080,1920); c=cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    # the camera is known only after the shot function runs: ask it once on a throwaway 1x1 surface when it moves
    cam=CAM.get(fn)
    if fn is s5 and FL[0]<=j<FL[1]: cam=lambda j,n:(788,1000,L(1.98,2.06,out(j,FL[0],FL[1])))
    cx,cy,z=cam(j,S[i][1]) if cam else (W if fn in(s10,s12,s17) or (fn is s16 and j>=IN) else WIDE)
    c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy); lab,_=fn(c,j,S[i][1]); bar(c,lab); return s
CAM={s2:lambda j,n:(442,945,L(1.52,1.60,out(j,0,n))),s8:lambda j,n:(838,1160,L(1.5,1.64,out(j,0,n))),s13:lambda j,n:(440,972,1.46),s18:lambda j,n:(446,972,1.46),s19:lambda j,n:P2((442,945,1.60),WIDE,sm(j,9,n-1))}
if __name__=='__main__':
    import multiprocessing as mp
    a,b=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,N); Q=O+'film.raw'
    if not os.path.exists(Q) or os.path.getsize(Q)!=N*1080*1920*3: np.memmap(Q,np.uint8,'w+',shape=(N,1920,1080,3)).flush()
    def work(k):
        M=np.memmap(Q,np.uint8,'r+',shape=(N,1920,1080,3))
        lo,hi=(a,(a+b)//2) if k==0 else ((a+b)//2,b)
        for n in range(lo,hi): s=frame(n); M[n]=np.frombuffer(s.get_data(),np.uint8).reshape(1920,1080,4)[...,2::-1]
        M.flush()
    P=[mp.Process(target=work,args=(k,)) for k in(0,1)]; [p.start() for p in P]; [p.join() for p in P]; print(N,ST,[p.exitcode for p in P])
