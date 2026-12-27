import sys,filmhd as film
from filmhd import *
from board4 import shred
from filmhd import HIT
import random
import lips2
N=film.N=606;LP,LC=lips2.track(N);LV=np.where(LC,0,np.clip(np.round(LP[:,1]/7.2),1,5)).astype(int);LV[(LP[:,1]<11)]=0;film.E=LV/5.;E=film.E
film.lip=lip=lambda i:int(LV[i%N])
G0=film.G;CUR=[0];F_={'s_':1.,'g1':1.,'w_':.55,'g2b':.70,'g2s':.46}
@functools.lru_cache(600)
def spotlip(n):                                        # where her drawn lips are, and the skin beside them
    l=G0(n);m=((l[...,0]>.45)&(l[...,1]<.32)&(l[...,2]<.36)&(l[...,3]>.9)).astype(np.uint8);m[:760]=0;m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((17,17),np.uint8))
    k,lb,st,ce=cv2.connectedComponentsWithStats(m);B_=[j for j in range(1,k) if st[j,4]>440 and st[j,2]>=st[j,3]*.75 and ce[j][0]<680]
    if not B_:return None
    j=min(B_,key=lambda j:ce[j][1]);x,y,w,h,_=st[j];cx,cy=x+w/2,y+h/2;sk=np.median(l[max(0,y-18):y-8,max(0,int(cx)-16):int(cx)+16].reshape(-1,4),0);return cx,cy,w,h,sk
SETS={'bg_plum':'n_plum','bg_dark':'n_dark','bg_plumd':'n_plumd','bg_office':'n_office','stage':'n_stage','bg_plum6':'n_robot','bg_wide':'n_wide','bg_two':'n_two','cl_smile':'nl_smile','cl_cold':'nl_cold'}
def G(n):                                              # every picture of her gets the same mouth
    n=SETS.get(n,n)
    key_=next((k for k in ('g2b','g2s','g1','s_','w_') if n.startswith(k)),None)
    if key_ is None or n[:3]=='g1r' or n=='w_p0':return G0(n)
    q=spotlip(n)
    if q is None or (key_=='g1' and q[0]<380):return G0(n)
    cx,cy,w,h,sk=q;l=G0(n);e=np.zeros((1920,1080),np.uint8);p_=12*F_[key_]+2;cv2.ellipse(e,(int(cx*8),int(cy*8)),(int((w/2+p_)*8),int((h/2+p_)*8)),0,0,360,255,-1,cv2.LINE_AA,3);e=(cv2.GaussianBlur(e,(0,0),1.6).astype(np.float32)/255)[...,None]
    l=l*(1-e)+sk*e;i=CUR[0]%N;l[...,:3]=cdraw(l[...,:3],lambda c:lips2.draw(c,cx,cy,F_[key_],LP[i],bool(LC[i])));return l
film.G=G
def face(T,i,kind):y=film.bob(T);return over(G0('n_plum'),warp(G(f's_{kind}0'),to=(270,480+y/2))),y
film.face=face
def nod(T):p=T%(2*B);return 13*math.sin(math.pi*min(1,p/.30))        # a nod on the beat, then she holds
film.bob=nod;film.STAR=0
def punch(im,u,at=(270,480),k=.05):return zoom(im,1+k*(1-ez(u/.16)),at) if u<.16 else im
def m3(i):l=lip(i);return 0 if l==0 else 1 if l<3 else 2
def sing(u):                                            # she joins in: a leg on the chest, one big note
    k=ez((u-.42)/.12)*(1-ez((u-1.08)/.12))
    if k<=0:return {}
    return dict(tilt=.20*math.sin((u-.42)*8.5)*k,mouth=(8+4*abs(math.sin(u*13)))*k,wing_a=-1.22+.75*k*abs(math.sin(u*10)),arm='wide' if k>.5 else 'lift')
def s1(u,T,i):
    im,y=face(T,i,'x');lid=.46 if u<.35 else min(1,.46+(u-.35)*4)
    if u>1.2:lid=max(.46,1-(u-1.2)*4)
    return flyp(im,NX,NY+y,NW,'nose',T,air=0,lid=lid,**sing(u))
def s2(u,T,i):
    im=over(G('bg_plum'),G(f'g1_{min(83,44+int(u*FPS))}'));st='bored' if u<.55 else 'flip1' if u<.75 else 'flip2' if u<.93 else 'flip3' if u<1.3 else 'judges'
    return punch(flyp(im,*path(((0,700,1010),(.4,800,1000),(9,800,1000)),u),225,st,T),u)
def s4(u,T,i):
    im=film.s4(u*1.35,T,i);h=ez((u-.24)/.06)*(1-ez((u-.32)/.10));return punch(zoom(im,1+.03*h,(160,900)),u)
def s3(u,T,i):
    v=u*1.4;im=over(G('bg_office'),G(f'g2s_{130+int(v*FPS)%42}'));im=over(im,lift(G(f'pr{int(T*FPS)%6}'),130));x,y=path(((0,700,640),(.8,540,650),(1.58,300,520)),v)
    return zoom(flyp(im,x,y,130,'bored',T,view='side'),lp(2.1,1,ez((v-.10)/.55)),S3C)
S3C=(335,475)
def lift(l,d):o=np.empty_like(l);o[:-d]=l[d:];o[-d:]=l[-3:-2];return o   # figures higher, clear of the apps' caption band; legs run on below
UP=190
def raised(l,s,rot,at,to):a=math.radians(rot);R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])*s;return cv2.warpAffine(l[:2566],np.float32(np.c_[R,np.array(to)-R@np.array(at)]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)   # his whole figure; trousers run on along the leg
STG=(330,715)
def wide(sx,look,i,px,rx,on=1.,mouth=None,shx=0):
    b=G(f'w_{look}0');b=warp(b,to=(270+(sx-540)/2,480));a=b[...,3:];bg=G('stage').copy();bg*=1-.42*sh_(sx);sc=over(bg,b)
    r=np.clip(a-cv2.warpAffine(a[...,0],np.float32([[1,0,-8],[0,1,2.8]]),(1080,1920))[...,None],0,1)*a;dk=sc*np.array((.42,.36,.58),np.float32)+AMB*.12;dk=dk*(1-r*.85)+RIML*r*.85
    if on<=0:return dk,sc
    m,e=pool(px,rx);m=m*on;e=e*on;im=dk*(1-m)+(sc*1.04+SPOT*.10)*m;return im+(SPOT-im)*e*(1-a)*.45,sc
def blob(pts,el,b):
    q=np.zeros((1920,1080),np.uint8)
    if pts is not None:cv2.fillPoly(q,[np.int32(np.array(pts)*8)],255,cv2.LINE_AA,3)
    cv2.ellipse(q,(int(el[0]),int(el[1])),(int(el[2]),int(el[3])),0,0,360,255,-1,cv2.LINE_AA);return (cv2.GaussianBlur(q,(0,0),b*2).astype(np.float32)/255)[...,None]
def sh_(x):return blob(None,(x,1764,250,24),1)
def pool(x,rx,y=1760):
    src=(x+(540-x)*.35,-160);P=[[src[0]-26,src[1]],[src[0]+26,src[1]],[x+rx,y],[x-rx,y]];return blob(P,(x,y,rx,rx*.2),2),blob(None,(x,y,rx,rx*.2),1.5)
def streak(im,x,d,k):
    if k<=0:return im
    return cdraw(im,lambda c:[(c.set_source_rgba(*map(float,RIML),k),c.set_line_width(9),c.move_to(x-d*330,y),c.line_to(x-d*(330+l*k),y),c.stroke()) for y,l in((1500,230),(1610,320),(1715,260))])
def wA(u,T,i):                                         # the light leaves her with the fly
    L=path(((0,330,0),(.30,330,0),(.62,800,0),(9,800,0)),u)[0];F=path(((0,500,900),(.18,520,900),(.45,800,1050),(9,800,1050)),u);look='f' if u<.62 else 'r'
    im,_=wide(330,look,i,L,215-25*ez((u-.3)/.3));return flyp(im,*F,210,'bored' if u<.75 else 'judges',T)
def wB(u,T,i):                                         # eyes only
    x=3 if u<.35 else 6;im=G(f'ecu{int(round(x))}');m=np.zeros((1920,1080,1),np.float32);h=int(386*ez((u+.06)/.09));m[944-h:944+h]=1;return im*m+np.array(H('#120812'),np.float32)*(1-m)
def wC(u,T,i):                                         # she glides into the light; it is already leaving
    x=lp(330,715,ez((u-.10)/.20));L=path(((0,760,0),(.36,760,0),(.62,240,0),(9,240,0)),u)[0];F=path(((0,800,1050),(.16,800,1050),(.42,240,980),(9,240,980)),u);im,_=wide(x,'r' if u<.45 else 'l',i,L,195)
    im=streak(im,x,1,max(0,1-abs(u-.26)/.18));return flyp(im,*F,210,'bored' if u<.5 else 'judges',T,look=(0,0) if u<.5 else (.9,0))
BUG=33.58-24.332-17*B
def wD(u,T,i):                                         # the lamp catches up, she sings along, then hears the word
    x=lp(-420,270,ez((u-.03)/.16));im=G('stage')*.45;d=ell((x,480),165+190*ez((u-BUG)/.10),1.5);im=im*(1-d)+np.array((.97,.86,.60),np.float32)*d;lit=u>.13;v=u-BUG
    if not lit:k=dict(STATES['bored'],look=(-1.3,-.3),lid=(.20,.45),tilt=.14)
    elif v<0:k=dict(STATES['sings'],lid=(.80,.80),mouth=3+2*LV[i%N])
    elif v<.40:k=dict(lid=(.06,.06) if v<.09 else (.44,.44) if not .25<v<.31 else (1,1),look=(0,0),wing_a=-.35)
    else:q=v-.40;k=dict(lid=(1,1),arm='wide',mouth=5+9*ez(q/.08)+1.3*math.sin(q*40),wing_a=-1.15+.2*math.sin(q*22),tilt=-.13*ez(q/.12),dy=-4*ez(q/.12))        # she does not care: a bigger note
    z=1+.36*ez(v/.09)-.06*ez((v-.40)/.08);n=cdraw(im,lambda c:fly(c,540,980+(80*ez(v/.09)),760*z,glow=True,**k));return n if lit else n*np.array((.62,.52,.78),np.float32)
def s7(u,T,i):x=lp(-420,0,ez(u/.16));return over(G('n_pam'),warp(G(f'pb{int(T*FPS)%6}'),to=(270+x/2,480)))
def s8(u,T,i):return punch(film.s8(u,T,i),u)
FP=((0,-90,520),(.22,250,330),(.48,560,300),(.72,880,400),(.90,965,640),(9,950,600))
def s9(u,T,i):                                         # only his pupils and the chain move
    im=film.s9(u,T,i);X=lambda x,y:((x-345)*2.75+520,(y-470)*2.75+1010);F=path(FP,max(0,u-.06))
    def f(c):
        for ex,ey in((289,350.5),(387,349.5)):
            x,y=X(ex,ey);dx,dy=F[0]-x,F[1]-y;q=math.hypot(dx,dy)/min(1,math.hypot(dx,dy)/220);px,py=x+dx/q*25,y+dy/q*20
            PR.ell(c,x,y,53,54);c.set_source_rgb(.985,.98,.97);c.fill();c.save();c.rectangle(0,X(0,325.5)[1],1080,400);c.clip();PR.ell(c,x,y,62,66);c.clip()
            PR.ell(c,px,py,39,40);c.set_source_rgb(.42,.28,.16);c.fill();PR.ell(c,px+1,py+1,20,20);c.set_source_rgb(.05,.04,.04);c.fill();PR.ell(c,px-12,py-13,13,13);c.set_source_rgb(1,1,1);c.fill();c.restore()
    im=cdraw(im,f);F=path(FP,u);im=flyp(im,*F,165,'bored' if u<.85 else 'judges',T,view='side' if u<.72 else 'front');return zoom(im,1+.05*ez(u/1.0),(260,480))
FZ=5/24
EYL=((597,1382),(640,1397),(676,1406),(684,1430),(670,1460),(635,1473),(600,1456),(581,1425),(585,1398))
EYR=((772,1410),(800,1398),(850,1383),(868,1397),(876,1425),(866,1455),(838,1471),(805,1468),(782,1445))
def donlook(n,dx,dy):                                  # his pupils follow the fly
    l=G('don_'+n).copy();y0,y1,x0,x1=1340,1500,540,920;p=l[y0:y1,x0:x1];q=cairo.ImageSurface(cairo.FORMAT_ARGB32,x1-x0,y1-y0);c=cairo.Context(q);c.translate(-x0,-y0)
    for cx,cy,P in((631,1427,EYL),(825,1425,EYR)):
        c.save()
        if n=='angry':PR.poly(c,P)
        else:PR.ell(c,cx,cy,49,48)
        c.set_source_rgb(.915,.875,.94);c.fill_preserve();c.clip();PR.ell(c,cx+dx*24,cy+(dy*20 if n=='calm' else max(-4,dy*14)),22,22);c.set_source_rgb(.13,.10,.10);c.fill();c.restore()
    q.flush();a=np.ndarray((y1-y0,x1-x0,4),np.uint8,q.get_data()).astype(np.float32)/255;p[...,:3]=p[...,:3]*(1-a[...,3:])+a[...,2::-1];return l
def dn(im,n,rot,F,sh=0):
    hx,hy=350+sh,1285-UP;dx,dy=(F[0]-hx)*1.7,F[1]-hy;q=max(1,math.hypot(dx,dy));l=G('don_hit') if n=='hit' else donlook(n,dx/q,dy/q);return over(im,raised(l,.57,rot,(720,2576),(352+sh,1950-UP)))
def s10(u,T,i):
    if HIT<=u<HIT+FZ:v=u-HIT;return zoom(G('freezeup'),1.10-.30*v,(300,480))
    t=u if u<HIT else u-FZ;v=t-HIT;F=path(((0,200,460),(.42,600,690),(HIT-.14,600,690),(HIT+.10,270,500),(2,230,480),(9,300,460)),t);im=G('bg_wide').copy();ph=int(T*FPS)%6
    if v<0:
        w=ez((t-.45)/.25);bk=ez((t-(HIT-.19))/.10);im=dn(im,'angry' if t>.30 else 'calm',-3*w-7*bk,F,sh=72*bk);im=over(im,lift(G(f'pu{ph}'),UP))       # the last frames: he draws back
        return flyp(im,*F,150,'bored' if t<.6 else 'judges',T,view='front' if v<-.14 else 'side')
    rot=lp(-4,11,ez((v+.03)/.09)) if v<.5 else lp(11,0,ez((v-.5)/.25));im=dn(im,'hit' if v<.62 else 'calm',rot if v<.62 else 0,F);im=over(im,lift(G('pbase'),UP))
    def f(c):
        c.translate(0,-UP);x=862+520*v;y=640-1500*v+2300*v*v
        if y<2300:c.save();c.translate(x,y);c.rotate(9*v);c.scale(.5,.5);PR.fan(c,0,0,225,318,-350,(-240,-110,60,190));c.restore()
        for j in range(7):
            a=j*.9;c.save();c.translate(780+v*520*math.cos(a),690+v*620*math.sin(a)-300*v+1500*v*v);c.rotate(a+v*12);PR.poly(c,[(-22,-12),(20,-8),(4,20)]);PR.fs(c,'#8D86A6',6);c.restore()
    im=cdraw(im,f)
    if v<film.STAR:im=star(im,670,650-UP,150*(1-v*4))
    im=flyp(im,*F,150,'bored' if v<.45 else 'judges',T,view='front' if v>=.3 else 'side')
    return zoom(im,1.03,(270+int(9*math.sin(v*90)),480+int(12*math.cos(v*70)))) if v<.25 else im
ZP,DP=1.30,570
def s13(u,T,i):                                        # Pam's horror fills the frame
    im=zoom(film.over(G0('n_plumd'),film.warp(G0('pbrk'),s=1+.05*u,at=(270,480))),ZP,(270,950));d=min(1,u/.20);y=lp(-500,1765,d*d)-(90*math.sin(min(1,(u-.20)/.22)*math.pi) if .20<u<.42 else 0);r=1.15 if u>.42 else lp(-.6,1.15,u/.42)
    def f(c):
        c.translate(540-540*ZP,-DP);c.scale(ZP,ZP);c.save();c.translate(600,y);c.rotate(r);c.scale(.78,.78);PR.fan(c,0,0,225,318,-350,(-250,-110,60,240),turn=.9+6*max(0,.42-u));c.restore()
        if u>.2:
            for x,yy,z in((210,1800,.4),(300,1700,1.2),(905,1830,2.2),(960,1690,.2)):h=120*math.sin(min(1,(u-.2)/.3)*math.pi);c.save();c.translate(x,yy-h);c.rotate(z);PR.poly(c,[(-44,-24),(40,-16),(8,40)]);PR.fs(c,'#8D86A6',9);c.restore()
    return cdraw(im,f)
R=random.Random(11);CF=[(R.choice((R.uniform(10,250),R.uniform(840,1070),R.uniform(10,250),R.uniform(840,1070),R.uniform(300,780))),R.uniform(-2300,1700),R.uniform(620,980),R.choice((3,4,5,19,20,21,22,23,28,30,31,32)),R.uniform(1.5,2.1),R.uniform(-5,5),R.uniform(0,6),R.uniform(75,105)) for _ in range(32)]
def confetti(im,u):
    def f(c):
        for x,y,v,j,z,w,p,L in CF:
            Y=y+v*u
            if -140<Y<2060:
                c.save();c.translate(x+34*math.sin(u*4+p),Y);c.rotate(p+w*u);fl=math.cos(u*7+p);c.scale(z*(.25+.75*abs(fl)),z);shred(c,j,L,8*math.sin(u*6+p));c.restore()
    return cdraw(im,f)
def band(col):return np.ones((1920,1080,3),np.float32)*np.array(H(col),np.float32)
YB=(0,640,1080,1920)
def tri(u,T,i):
    o=s13(1.5*B,T,i).copy();off=[int(1080*(1-ez((u-d)/.12))) for d in(-.05,.08,.21)]
    a=over(band('#8E2450'),warp(G(f'g1_{180+int(u*FPS)}'),s=1.10,at=(199,440),to=(270,150)))
    b=cdraw(band('#D99A36'),lambda c:[(c.new_path(),c.arc(540,860,r,0,7),c.set_source_rgb(*H(h)),c.fill()) for r,h in((430,'#E3AC4E'),(300,'#EFC26B'))]);v=E[i%N]
    b=cdraw(b,lambda c:fly(c,540,870,470,**dict(STATES['high'],mouth=max(2.5,13.5*v),wing_a=-.55-.5*v,arm='up' if (u//B)%2==0 else 'wide')))
    r=over(band('#3B2A78'),G('bandup_rob%d'%(1 if u<.7 else 2 if u<1.2 else 0)))
    for k,(im,d) in enumerate(((a,-1),(b,1),(r,-1))):
        y,y2=YB[k:k+2];x=off[k]
        if x>=1080:continue
        if d>0:o[y:y2,x:]=im[y:y2,:1080-x]
        else:o[y:y2,:1080-x]=im[y:y2,x:]
    o=cdraw(o,lambda c:[(c.rectangle(0,y-9,1080,18),c.set_source_rgb(*PR.INKB),c.fill()) for y in YB[1:3]] if u>.30 else None);return confetti(o,u) 
Z0,FXY=1.62,(505,960)
def push(im,z):return cv2.warpAffine(im,np.float32([[z,0,FXY[0]-398*z],[0,z,FXY[1]-905*z]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def s15(u,T,i):
    z=lp(1.12,Z0,ez(u/.22))+.05*u;k=dict(fsing(i,'belly' if u<B else 'wide'),mouth=(7.5+5.5*max(E[i%N],abs(math.sin(math.pi*u/B))**.6)+.8*math.sin(u*38))*(1 if u<1.75*B else .45))
    return cdraw(push(solo(i,0),z),lambda c:fly(c,*FXY,215*z,glow=True,**dict(STATES['solo'],**k)))
_M=[None]
def hexm():
    R0=190;dx=R0*math.sqrt(3);yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);X=np.zeros((1920,1080),np.float32);Y=X.copy();K=np.zeros((1920,1080),np.float32)
    for j in range(-1,9):
        for q in range(-1,5):
            cx=q*dx+(dx/2 if j%2 else 0);cy=j*R0*1.5-20;m=np.zeros((1920,1080),np.uint8);cv2.fillPoly(m,[np.int32(np.array([[cx+(R0-9)*math.sin(t*math.pi/3),cy+(R0-9)*math.cos(t*math.pi/3)] for t in range(6)])*8)],255,cv2.LINE_AA,3)
            d=math.hypot(cx-540,cy-960)/900;z=(2*R0+20)/900*(1.12-.20*d);s=m>0;X[s]=410+(xx[s]-cx)/z;Y[s]=(800+(yy[s]-cy)/z);K[s]=m[s]/255*(1.05-.38*d)
    return X,Y,K[...,None]
def eyes(u,T,i):
    if _M[0] is None:_M[0]=hexm()
    X,Y,K=_M[0];src=over(G('bg_plum'),G(f'g1_{190+int(u*FPS)}'));im=cv2.remap(src,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*np.array([1.05,.90,.74],np.float32)*K+np.array(H('#1B0B14'),np.float32)*(1-np.minimum(1,K*1.4));return zoom(im,1.0+.35*(1-ez(u/.18))+.05*u,(270,480))
def s16(u,T,i):z=Z0+.05;return cdraw(push(solo(i,0),z),lambda c:fly(c,*FXY,215*z,glow=True,**dict(STATES['bows'],dy=19*math.sin(min(1,min(u,.52)/.55)*math.pi*.5))))
HX,HY2=580,412*2-62*1.72*2-20
def w2(u,T,i):
    x=lp(-160,540,ez((u-.05)/.25));lift=ez((u-.62)/.22);look='f' if u<.42 else 'p' if u<.62 else 'u';F=path(((0,540,1000),(.12,540,1000),(.34,860,560),(.52,860,560),(.80,HX,HY2+10),(9,HX,HY2+10)),u)
    im,sc=wide(x,look,i,540,250*(1-lift),on=1-lift,mouth=0 if look=='p' else None)
    if lift>0:P=(lp(540,HX,lift),lp(1500,HY2,lift));D=ell((P[0]/2,P[1]/2),75)*lift;o=film.beam(P,150,(900,-90))*(1-D)*.4*lift;im=im*(1-D)+(sc*1.02+SPOT*.14)*D;im=im+(SPOT-im)*o
    im=streak(im,x,1,max(0,1-abs(u-.24)/.18));s='bored' if u<.8 else 'encore' if u<1.25 else 'judges';return flyp(im,*F,200,s,T,air=0 if u>.82 else 1)
CX=(545,935)
def cl(u,T,i):                                         # wide: lands. close: he goes cross-eyed. wide: she likes it. close: the fly winks. blackout
    if .52<=u<1.22 or u>=1.74:
        a=u<1.5;q=u-.52;n=(0 if q<.12 else 1 if q<.24 else 2 if q<.36 else 3 if q<.46 else 4) if a else 4;im=G(f'cc{n}');v=u-1.74;wk=.18<=v<.44
        k=dict(STATES['looks'],arm='lift',wing_a=-1.0-.12*math.sin(T*16)*(q<.2)) if a else dict(lid=(.30,1.) if wk else (.30,.30),look=(0,.0),arm='lift' if v>.12 else None,wing_a=-1.0,tilt=.18*ez((v-.08)/.09),mouth=0)
        im=cdraw(im,lambda c:fly(c,CX[0],CX[1]+(18*(1-ez(q/.07)) if a else 0),315,glow=True,**k))
        if not a and .24<v<.46:im=star(im,CX[0]+150,CX[1]-140,85*math.sin(math.pi*(v-.24)/.22))
        im=zoom(im,1+(.05*ez(q/.7) if a else .05+.10*ez(v/.4)),(270,390));return im*(1-ez((u-2.32)/.05)) if u>2.32 else im
    if u<1.0:n=0
    else:n=3 if u<1.32 else 4 if u<1.46 else 5
    im=G(f'cl{n}');F=path(((0,60,420),(.25,520,560),(.48,*CN),(9,*CN)),u);sit=u>=.48;k=dict(STATES['looks'],arm='lift',wing_a=-1.0) if sit else {}
    im=flyp(im,*F,112,'looks' if sit else 'bored',T,air=0 if sit else 1,**k);return zoom(im,1 if u<1 else 1.22+.05*ez((u-1.22)/.5),(400,430))
@functools.lru_cache(9)
def eyem(n):
    l=G0('s_'+n);im=over(G('bg_plum'),l);w=((im.min(2)>.80)&(im.max(2)-im.min(2)<.12)).astype(np.uint8);w[:770]=0;w[1010:]=0;w[:,760:]=0;k,lb,st,_=cv2.connectedComponentsWithStats(w);e=np.zeros((1920,1080),np.uint8)
    for j in range(1,k):
        if st[j,4]>600:e|=((lb==j)*255).astype(np.uint8)
    e=cv2.morphologyEx(e,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)));return (cv2.GaussianBlur(cv2.dilate(e,np.ones((9,9))),(0,0),1.4).astype(np.float32)/255)[...,None],im
def dark(n,op=1.):
    m,im=eyem(n);b=im*.035+np.array(H('#0B050D'),np.float32)
    if op<1:c=np.zeros_like(m);h=max(0,int(68*op));c[910-h:910+h]=1;m=m*c
    return b*(1-m)+im*np.array([.86,.80,1.],np.float32)*m
def dk1(u,T,i):
    n='f0' if u<.42 else 'l0' if u<.70 else 'r0' if u<.94 else 'f0';op=0 if u<.10 else ez((u-.10)/.07)
    for t in(.37,.89):op*=min(1,abs(u-t-.05)/.05) if abs(u-t-.05)<.05 else 1
    return dark(n,op)
def dk2(u,T,i,D=4*B):
    land=1.25;F=path(((0,1160,250),(.35,850,430),(.62,850,430),(land,NX,NY),(9,NX,NY)),u);look='f0' if u<.16 else 'u0' if u<.85 else 'r0' if u<land else None;y=0
    if look:im=dark(look);lit=eyem(look)[1]
    else:lit,y=face(T,i,'x');im=lit*np.array([.16,.13,.26],np.float32)
    r=lp(135,235,ez((u-land)/.15))+1500*ez((u-1.55)/.50) if u>land else 135;c_=(F[0]/2,F[1]/2) if u<land else (199,lp(NY/2,430,ez((u-land)/.15)));d=ell(c_,r/2,2);im=im*(1-d)+(lit+SPOT*.12*(1-ez((u-1.55)/.4)))*d
    k=1-ez((u-1.5)/.3)
    if k>0:o=film.beam((c_[0]*2,c_[1]*2),r,(960,-90))*(1-d)*.42*k;im=im+(SPOT-im)*o
    if u<land:return flyp(im,*F,lp(200,NW,ez((u-.7)/.5)),'bored',T,look=(-.9,.5))
    return flyp(im,NX,NY+y,NW,'nose',T,air=0,tilt=0)
SH=[(0,s1),(3,s2),(6,s3),(8,s4),(10,wA),(12,wB),(13,wC),(14.5,s7),(15.5,s8),(17,wD),(19,s9),(21,s10),(25,s13),(26.5,tri),(30,s15),(32,eyes),(33,s16),(34,w2),(37,cl),(42,dk1),(44,dk2),(48,None)]
def frame(i):
    T=i/FPS;CUR[0]=i
    for (a,f),(b,_) in zip(SH,SH[1:]):
        if T<b*B-1e-6 or b==48:return (np.clip(f(T-a*B,T,i),0,1)*255+.5).astype(np.uint8)
