import paths as PT
import sys,math,functools,subprocess,numpy as np,cv2,cairo
sys.argv=sys.argv
from fly import fly,STATES
import props as PR
from costume import H
C=PT.W+'cacheHD/';FPS=24;N=707;B=.5262235;E=np.load(PT.HERE+'env.npy')
SPOT,AMB,RIML,SPEC=(np.array(H(h),np.float32) for h in('#FFE5A3','#302044','#9870CE','#FFF8DC'))
@functools.lru_cache(14)
def G(n):return np.load(C+n+'.npy').astype(np.float32)
def over(im,l):return im*(1-l[...,3:])+l[...,:3]
def warp(l,s=1.,rot=0.,at=(270,480),to=None,size=(1080,1920)):
    to=to or at;a=math.radians(rot);R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])*s;o=np.array(to)-R@np.array(at);return cv2.warpAffine(l,np.float32(np.c_[R,o*2]),size,flags=cv2.INTER_LINEAR)
def zoom(im,s,at):M=np.float32([[s,0,at[0]*2*(1-s)],[0,s,at[1]*2*(1-s)]]);return cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def ez(x):x=min(1,max(0,x));return x*x*(3-2*x)
def lp(a,b,x):return a+(b-a)*x
def cdraw(im,f):                                       # f draws in 1080 coordinates
    q=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920);c=cairo.Context(q);c.set_line_join(1);c.set_line_cap(1);f(c);q.flush()
    a=np.ndarray((1920,1080,4),np.uint8,q.get_data()).astype(np.float32)/255;return im*(1-a[...,3:])+a[...,2::-1]
def flyp(im,x,y,w,s,t,view='front',air=1,**kw):        # wings beat while it is in the air
    k=dict(STATES[s],**kw)
    if air:
        b=.55*math.sin(t*2*math.pi*11);A=k.get('wing_a',-.62);k['wing_a']=tuple(v+b for v in A) if isinstance(A,tuple) else A+b;y+=9*math.sin(t*7);x+=6*math.sin(t*4.3)
    return cdraw(im,lambda c:fly(c,x,y,w,view=view,glow=True,**k))
def ell(p,r,b=2.5):p=(p[0]*2,p[1]*2);r=r*2;b=b*2;m=np.zeros((1920,1080),np.uint8);cv2.circle(m,(int(p[0]*8),int(p[1]*8)),int(r*8),255,-1,cv2.LINE_AA,3);return (cv2.GaussianBlur(m,(0,0),b).astype(np.float32)/255)[...,None]
YY,XX=np.mgrid[0:1920,0:1080].astype(np.float32)
def beam(p,r,src,w0=8):
    w0=w0*2;d=max(1,math.hypot(src[0]-p[0],src[1]-p[1]));n=(-(src[1]-p[1])/d,(src[0]-p[0])/d);m=np.zeros((1920,1080),np.uint8)
    P=np.array([[src[0]+n[0]*w0,src[1]+n[1]*w0],[p[0]+n[0]*r,p[1]+n[1]*r],[p[0]-n[0]*r,p[1]-n[1]*r],[src[0]-n[0]*w0,src[1]-n[1]*w0]]);cv2.fillPoly(m,[np.int32(P*8)],255,cv2.LINE_AA,3)
    t=((XX-src[0])*(p[0]-src[0])+(YY-src[1])*(p[1]-src[1]))/d**2;return (cv2.GaussianBlur(m,(0,0),5).astype(np.float32)/255*np.clip(1.05-.62*t,0,1))[...,None]
def spot(im,lit,p,r,k=.40):D=ell(p,r);o=beam((p[0]*2,p[1]*2),r*2,(900,-90))*(1-D)*k;im=im*(1-D)+lit*D;return im+(SPOT-im)*o
def star(im,x,y,r):
    def f(c):
        c.set_source_rgb(*map(float,SPEC));c.move_to(x,y-r)
        for v in((x+r*.12,y-r*.12,x+r*.12,y-r*.12,x+r,y),(x+r*.12,y+r*.12,x+r*.12,y+r*.12,x,y+r),(x-r*.12,y+r*.12,x-r*.12,y+r*.12,x-r,y),(x-r*.12,y-r*.12,x-r*.12,y-r*.12,x,y-r)):c.curve_to(*v)
        c.fill()
    return cdraw(im,f)
def lip(i):
    i=i//3*3;v=max(E[i%N],E[(i+1)%N],E[(i+2)%N])*.9;return 0 if v<.12 else 1+min(4,int(v*5))
def bob(T):return 5*(1-math.cos(2*math.pi*T/(2*B)))    # one nod every two beats, zero at the loop point
def path(P,u):                                         # keyframes (time,x,y), eased
    for a,b in zip(P,P[1:]):
        if u<b[0]:k=ez((u-a[0])/(b[0]-a[0]));return lp(a[1],b[1],k),lp(a[2],b[2],k)
    return P[-1][1:]
NOSE=(398,982-0)
def face(T,i,kind):
    y=bob(T);l=G(f's_{kind}{lip(i)}');return over(G('bg_plum'),warp(l,to=(270,480+y/2))),y
NX,NY,NW=398,(440+14.8*3.45)*2,31*.85*3.45*2
def s1(u,T,i):
    im,y=face(T,i,'x');lid=.46 if u<.35 else min(1,.46+(u-.35)*3)
    if u>1.75:lid=max(.46,1-(u-1.75)*3)
    return flyp(im,NX,NY+y,NW,'nose',T,air=0,lid=lid,tilt=.10*math.sin(2*math.pi*u/(2*B)))
def s2(u,T,i):
    im=over(G('bg_plum'),G(f'g1_{min(91,40+int(u*FPS))}'))
    st='bored' if u<.75 else 'flip1' if u<.95 else 'flip2' if u<1.15 else 'flip3' if u<1.75 else 'judges';return flyp(im,*path(((0,700,1010),(.5,800,1000),(9,800,1000)),u),225,st,T)
def s3(u,T,i):
    im=over(G('bg_office'),G(f'g2s_{130+int(u*FPS)%42}'));im=over(im,G(f'pr{int(T*FPS)%6}'));x,y=path(((0,900,560),(.8,560,650),(1.58,300,520)),u)
    im=flyp(im,x,y,130,'bored',T,view='side');s=lp(2.1,1,ez(u/.55));return zoom(im,s,(330,520))
def s4(u,T,i):
    k=ez((u-.35)/.45);j=int(round(k*8));la=.50+j*.37/8;im=over(G('bg_plum6'),G(f'rob{j}'));lx,ly=585+math.cos(la)*440,1290-math.sin(la)*440;S=(lx*.95-200,1920-(1500-ly)*.95)
    d=350;P=(S[0]+d*.95*math.cos(la),S[1]-d*math.sin(la)*1.0);D=ell(P2:=(P[0]/2,P[1]/2),80,2);o=np.clip(beam(P,160,S,w0=67)*1.5,0,1)*.42*(1-D);im=im+(SPOT-im)*o;im=im*(1-D)+(im*.4+SPOT*.6)*D
    F=(800,1085);st='bored' if u<.75 else 'judges' if u<1.0 else 'encore';return flyp(im,*F,185,st,T,view='front')
def s56(u,T,i):
    f=75+int(u*FPS);l=G(f'g1_{f}');r=G(f'g1r_{f}')[...,None];bg=G('bg_dark');sc=over(bg,l);dk=sc*np.array([.40,.35,.56],np.float32)+AMB*.10;dk=dk*(1-r*.9)+RIML*r*.9
    K=((0,640,520),(.45,820,470),(1.0,800,480),(1.5,300,300),(2.0,200,420),(2.35,850,640),(9,850,640));F=path(K,u);L=path(((0,640,520),(.55,820,470),(1.25,800,480),(1.95,300,300),(2.55,210,420),(2.95,470,360),(3.12,845,640),(9,850,640)),u)
    im=spot(dk,sc*1.02+SPOT*.12,(L[0]/2,L[1]/2),75)
    if u<.5:k=('bored',{})
    elif u<1.1:k=('judges',dict(wing_a=(-1.1-.3*math.sin(u*14),-.3)))
    elif u<2.35:k=('bored',{})
    elif u<3.0:k=('bored',dict(look=(-1.3,-.9),lid=(.30,.52),tilt=.12))
    else:k=('judges',{})
    return flyp(im,*F,190,k[0],T,**k[1])
def s7(u,T,i):x=lp(-420,0,ez(u/.22));return over(G('bg_plumd'),warp(G(f'pb{int(T*FPS)%6}'),to=(270+x/2,480+2*math.sin(T*40)*(u>.25))))
def s8(u,T,i):return over(G('bg_two'),G(f'g2b_{24+int(u*FPS)}'))
def _rope(n=70,k=17,sub=24):                          # one heavy chain, both ends at the neck, wind from the left after 0.12 s
    A,Z=np.array([304.,507.]),np.array([377.,507.]);Ln=166.;t=np.linspace(0,1,k);P=np.c_[A[0]+(Z[0]-A[0])*t,507+69*4*t*(1-t)];O=P.copy();d=Ln/(k-1);out=[];h=1/24/sub
    for f_ in range(-24,n):
        for q in range(sub):
            tt=f_/24+q*h;g_=ez((tt-.12)/.25)*(1.0+.34*math.sin(tt*14)+.16*math.sin(tt*25+1));x=np.linspace(0,1,k)
            a=np.zeros_like(P);a[:,1]=1500;a[:,0]=1480*g_;a[:,1]-=130*g_*0+90*g_*(1+.8*np.sin(tt*21-x*7));V=(P-O)*(1-4.2*h);O=P.copy();P=P+V+a*h*h
            for _ in range(14):
                D_=P[1:]-P[:-1];l=np.linalg.norm(D_,axis=1,keepdims=True)+1e-9;c_=D_*(1-d/l)*.5;P[:-1]+=c_;P[1:]-=c_;P[0]=A;P[-1]=Z
                E_=P[5:]-P[:-5];l=np.linalg.norm(E_,axis=1,keepdims=True)+1e-9;c_=E_*np.minimum(0,1-3.7*d/l)*.12;P[:-5]+=c_;P[5:]-=c_;P[0]=A;P[-1]=Z
        if f_>=0:out.append(P.copy())
    return out
ROPE=_rope()
def s9(u,T,i):                                         # only the chain moves; his face does not
    im=over(G('bg_two'),G('client'));X=lambda p:((p[0]-345)*2.75+520,(p[1]-470)*2.75+1010);R_=[X(p) for p in ROPE[min(len(ROPE)-1,int(u*FPS))]]
    def curve(c):
        c.move_to(*R_[0])
        for j in range(len(R_)-1):
            a,b=R_[max(0,j-1)],R_[j];d,e=R_[j+1],R_[min(len(R_)-1,j+2)];c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    def f(c):
        c.rectangle(0,(511.5-470)*2.75+1010,1080,1920);c.clip()
        for lw,co in((31,PR.INKB),(18,H('#D9A93E'))):c.set_source_rgb(*co);c.set_line_width(lw);curve(c);c.stroke()
        c.translate(-2,-4);c.set_source_rgb(*H('#F4D888'));c.set_line_width(4);c.set_dash([13,11]);curve(c);c.stroke()
    return cdraw(im,f)
STAR=.13;HIT=2*B
def don(im,n,rot):return over(im,warp(G('don_'+n),s=.57*(1449/1512)*1.0435,rot=rot,at=(720*K_/2,2576*K_/2),to=(176,975)))
K_=1.
def s10(u,T,i):
    im=G('bg_wide').copy();v=u-HIT;ph=int(T*FPS)%6
    if v<0:
        w=ez((u-.55)/.4);im=don(im,'angry' if u>.25 else 'calm',-4*w+.8*math.sin(T*6));im=over(im,G(f'pu{ph}'))
    else:
        rot=lp(-4,11,ez((v+.03)/.09)) if v<.5 else lp(11,0,ez((v-.5)/.25))
        im=don(im,'hit' if v<.62 else 'calm',rot if v<.62 else 0);im=over(im,G('pbase'))
        def f(c):
            x=862+520*v;y=640-1500*v+2300*v*v
            if y<2300:c.save();c.translate(x,y);c.rotate(9*v);c.scale(.5,.5);PR.fan(c,0,0,225,318,-350,(-240,-110,60,190));c.restore()
            for j in range(7):
                a=j*.9;c.save();c.translate(780+v*520*math.cos(a),690+v*620*math.sin(a)-300*v+1500*v*v);c.rotate(a+v*12);PR.poly(c,[(-22,-12),(20,-8),(4,20)]);PR.fs(c,'#8D86A6',6);c.restore()
        im=cdraw(im,f)
        if v<STAR:im=star(im,670,650,150*(1-v*4))
    F=path(((0,250,560),(.5,475,900),(HIT-.14,475,900),(HIT+.10,270,640),(2,230,620),(9,300,600)),u);im=flyp(im,*F,150,'bored' if v<.45 else 'judges',T,view='front' if not -.14<v<.3 else 'side')
    if 0<=v<.25:im=zoom(im,1.03,(270+int(9*math.sin(v*90)),480+int(12*math.cos(v*70))))
    return im
def s13(u,T,i):
    im=over(G('bg_plumd'),warp(G('pbrk'),s=1+.05*u,at=(270,480)));d=min(1,u/.20);y=lp(-500,1765,d*d)-(90*math.sin(min(1,(u-.20)/.22)*math.pi) if .20<u<.42 else 0);r=1.15 if u>.42 else lp(-.6,1.15,u/.42)
    def f(c):
        c.save();c.translate(600,y);c.rotate(r);c.scale(.78,.78);PR.fan(c,0,0,225,318,-350,(-250,-110,60,240),turn=.9+6*max(0,.42-u));c.restore()
        if u>.2:
            for x,yy,z in((210,1800,.4),(300,1700,1.2),(905,1830,2.2),(960,1690,.2)):h=120*math.sin(min(1,(u-.2)/.3)*math.pi);c.save();c.translate(x,yy-h);c.rotate(z);PR.poly(c,[(-44,-24),(40,-16),(8,40)]);PR.fs(c,'#8D86A6',9);c.restore()
    return cdraw(im,f)
def fsing(i,arm):
    v=E[i%N];return dict(mouth=3+11*v,lid=1,wing_a=-.45-.7*v,arm=arm,tilt=-.10*math.sin(i*.12))
def s14(u,T,i):im=over(G('bg_plum'),G(f'g1_{min(229,180+int(u*FPS))}'));return flyp(im,398,905,235,'sings',T,air=0,**fsing(i,None))
def solo(i,k):
    b=G('bg_dark');l=G('solo');a=l[...,3:];sc=over(b,l);dk=sc*np.array([.44,.38,.60],np.float32)+AMB*.10;r=np.clip(a-cv2.warpAffine(a[...,0],np.float32([[1,0,-13],[0,1,4.6]]),(1080,1920))[...,None],0,1);dk=dk*(1-r*.95)+RIML*r*.95
    return dk*(1-k)+sc*k if k>0 else spot(dk,sc*1.02+SPOT*.05,(199,442),66,.30)
def s15(u,T,i):return zoom(flyp(solo(i,0),398,905,215,'solo',T,air=0,**dict(fsing(i,'belly' if (u//(2*B))%2==0 else 'wide'),mouth=(7.5+5.5*max(E[i%N],abs(math.sin(math.pi*u/B))**.6)+.8*math.sin(u*38))*(1 if (u%(2*B))<1.75*B else .45))),1+.045*u,(199,452))
def s16(u,T,i):
    im=solo(i,0)
    if u<.55:k=dict(STATES['bows'],dy=19*math.sin(min(1,u/.55)*math.pi*.5));
    elif u<.75:k=dict(dy=19*(1-(u-.55)/.2),arm='belly',lid=.6)
    elif u<1.15:k=dict(lid=.12,look=(-1.3,0))
    elif u<1.5:k=dict(lid=.12,look=(1.3,0))
    else:k=dict(lid=(.62,.55),look=(0,.2),tilt=.12)
    return zoom(cdraw(im,lambda c:fly(c,398,905,215,glow=True,**k)),1.11,(199,452))
CN,CW=(343.6,747.2),105.
def s17(u,T,i):
    im=G('cl_smile' if 1.45<=u<1.98 else 'cl_cold');F=path(((0,60,420),(.4,520,560),(.75,*CN),(2.75,*CN),(3.2,900,300)),u);sit=.75<=u<2.75
    k=dict(STATES['looks'],arm='lift') if sit else {};k=dict(k,wing_a=-1.0-.2*math.sin(T*9)) if sit else k
    im=flyp(im,*F,CW if sit else 115,'looks' if sit else 'bored',T,air=0 if sit else 1,**k);z=1+.20*ez((u-.8)/.6)-.0;return zoom(im,z,(235,400))
def s18(u,T,i,D=6*B):
    land=D-1.05;im,y=face(T,i,'x' if u>land+.05 else 'r' if .35<u else 'f');F=path(((0,1200,300),(.55,860,520),(1.1,760,900),(1.55,610,560),(land,NX,NY),(9,NX,NY)),u)
    if u<land:return flyp(im,*F,lp(250,NW,ez((u-.5)/1.2)),'bored',T,look=(-.8,.4))
    return flyp(im,NX,NY+y,NW,'nose',T,air=0,tilt=0)
SH=[(0,s1),(4,s2),(8,s3),(11,s4),(14,s56),(20,s7),(22,s8),(24,s9),(26,s10),(31,s13),(33,s14),(36,s15),(41,s16),(44,s17),(50,s18),(56,None)]
def frame(i):
    T=i/FPS
    for (a,f),(b,_) in zip(SH,SH[1:]):
        if T<b*B-1e-6:return (np.clip(f(T-a*B,T,i),0,1)*255+.5).astype(np.uint8)
