"""One Sip (3 serija), v2: scena, daiktai, figūros.  Vienetas = namo taškas (1080 x 1920), tas pats kaip s4/gd_v4.py, todėl vietos sutampa su Going Down.
Dekoracija: ta pati namo kampo geometrija kaip Namas_tuscias.png, tik perbraižyta ryškiai vidutiniam planui; Pam kambarys – tas pats piešinys (namas/H/ref/aukstas_5.jpg)."""
import sys,os,math
import cv2,numpy as np,cairo
_a=sys.argv; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/ep1"); from sheets import cell; sys.argv=_a
A="/home/claude/ag/heist/"; ME3=A+"serijos/s3/v6/"; H_=A+"namas/H/"; S4=A+"serijos/s4/lapas/"; S2=A+"serijos/s2/lapas/"
CX=(228,412,596); RY=(195,415,635,855,1075); WW,WH=170,185; b_=lambda j:RY[j]+WH; SL=lambda j:b_(j)-16      # kaip gd_v4
INK=(.09,.05,.06); INKH=(.045,.04,.09); WALL=(.372,.446,.572); ROPE=(.845,.645,.385); CUP=(.87,.67,.26); K5=170/620.
_c={}
def once(f):
    def g(*a):
        k=(f.__name__,)+a
        if k not in _c: _c[k]=f(*a)
        return _c[k]
    return g
def fill(c,col,lw=0,ink=INK): c.set_source_rgb(*col); (c.fill_preserve() if lw else c.fill()); (c.set_source_rgb(*ink),c.set_line_width(lw),c.stroke()) if lw else None
def poly(c,P): c.new_path(); c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path()
def svarus(): _c.clear()
# ---------------------------------------------------------------- paveikslėlis
class Kadras:
    """viena stovinti kamera: S taškų vienam namo vienetui, kairys viršutinis kampas x0,y0"""
    def __init__(s,S,x0,y0): s.S,s.x0,s.y0=S,x0,y0; s.im=np.zeros((1920,1080,3),np.float32)
    def paint(s,fn,unit=True):
        f=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920); c=cairo.Context(f); c.set_line_join(1); c.set_line_cap(1)
        if unit: c.scale(s.S,s.S); c.translate(-s.x0,-s.y0)
        fn(c); f.flush(); a=np.ndarray((1920,1080,4),np.uint8,f.get_data()); x,y,w,h=cv2.boundingRect(a[...,3])
        if w: q=a[y:y+h,x:x+w].astype(np.float32); s.im[y:y+h,x:x+w]=s.im[y:y+h,x:x+w]*(1-q[...,3:]/255)+q[...,:3]
        return s
    def stick(s,sp,k,px,py,x,y,rot=0,flip=False,clip=None,tone=None):
        """visa figūra sp=(RGBA, kiek kartų padidinta): jos taškas px,py atsistoja ant x,y; clip – namo vienetais"""
        p,f=sp; z=k*s.S/f
        if flip: p=p[:,::-1]; px=p.shape[1]/f-px
        q=cv2.resize(p,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC); ax,ay=px*f*z,py*f*z; X,Y=(x-s.x0)*s.S,(y-s.y0)*s.S
        M=cv2.getRotationMatrix2D((ax,ay),rot,1); M[0,2]+=X-ax; M[1,2]+=Y-ay
        if not rot: M[0,2]=round(M[0,2]); M[1,2]=round(M[1,2])
        h,w=q.shape[:2]; C=M@np.float64([[0,w,0,w],[0,0,h,h],[1,1,1,1]]); X0,Y0,X1,Y1=max(0,int(C[0].min())-2),max(0,int(C[1].min())-2),min(1080,int(C[0].max())+3),min(1920,int(C[1].max())+3)
        if clip: a,b,c,d=clip; X0,Y0,X1,Y1=max(X0,int(round((a-s.x0)*s.S))),max(Y0,int(round((b-s.y0)*s.S))),min(X1,int(round((c-s.x0)*s.S))),min(Y1,int(round((d-s.y0)*s.S)))
        if X1<=X0 or Y1<=Y0: return s
        M[0,2]-=X0; M[1,2]-=Y0; a=cv2.warpAffine(q,M,(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR).clip(0,255); al=a[...,3:].clip(0,1); b=a[...,:3] if tone is None else a[...,:3]*np.float32(tone); s.im[Y0:Y1,X0:X1]=s.im[Y0:Y1,X0:X1]*(1-al)+b; return s
    def plate(s,src,kx,x,y,clip,tone=1.,add=0.):
        """piešta dekoracija src: jos 0,0 taškas ties x,y, vienas jos taškas = kx vieneto; tik stačiakampyje clip"""
        z=kx*s.S; M=np.float32([[z,0,(x-s.x0)*s.S],[0,z,(y-s.y0)*s.S]]); a,b,c,d=[int(round(v)) for v in ((clip[0]-s.x0)*s.S,(clip[1]-s.y0)*s.S,(clip[2]-s.x0)*s.S,(clip[3]-s.y0)*s.S)]; a,b,c,d=max(0,a),max(0,b),min(1080,c),min(1920,d)
        if c<=a or d<=b: return s
        if z<.8: src=cv2.resize(src,None,fx=z,fy=z,interpolation=cv2.INTER_AREA); M[0,0]=M[1,1]=1
        M[0,2]-=a; M[1,2]-=b; s.im[b:d,a:c]=cv2.warpAffine(src,M,(c-a,d-b),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*tone+np.float32(add); return s
    def out(s): return s.im.clip(0,255).astype(np.uint8)
# ---------------------------------------------------------------- ryškus didinimas (figūra nelenkiama, tik aštrinami kraštai)
def shock(im,it=4,sig=2.6,st=5,blend=.5):
    for _ in range(it):
        g=cv2.cvtColor(im.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY); e=cv2.cornerEigenValsAndVecs(g,st*2+1,3).reshape(g.shape[0],g.shape[1],3,2); x,y=e[:,:,1,0],e[:,:,1,1]; f=cv2.GaussianBlur(g.astype(np.float32),(0,0),sig)
        m=(x*x*cv2.Sobel(f,cv2.CV_32F,2,0,ksize=5)+2*x*y*cv2.Sobel(f,cv2.CV_32F,1,1,ksize=5)+y*y*cv2.Sobel(f,cv2.CV_32F,0,2,ksize=5))<0; r=cv2.erode(im,np.ones((3,3),np.uint8)); d=cv2.dilate(im,np.ones((3,3),np.uint8)); r[m]=d[m]; im=im*(1-blend)+r*blend
    return im
def crisp(a,f,den=3,it=4):
    d=a.clip(0,255).astype(np.uint8)
    for _ in range(den): d=cv2.bilateralFilter(d,5,22,1.6)
    u=cv2.resize(d.astype(np.float32),None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC).clip(0,255); return cv2.bilateralFilter(shock(u,it).clip(0,255).astype(np.uint8),9,20,4).astype(np.float32)
def unkey(u,bg,ch):
    """spalvos fono nuėmimas: ch='g' žalias, 'm' rausvas; grąžina RGBA su padauginta spalva"""
    B,G,R=u[...,0],u[...,1],u[...,2]; bg=np.float32(bg); e=(G-np.maximum(B,R)) if ch=="g" else (np.minimum(B,R)-G); E=(bg[1]-max(bg[0],bg[2])) if ch=="g" else (min(bg[0],bg[2])-bg[1]); al=1-np.clip((e-E*.10)/(E*.80),0,1); al=np.where(al<.06,0,al)
    F=(u-(1-al[...,None])*bg).clip(0,255); return np.dstack([F,al]).astype(np.float32)
# ---------------------------------------------------------------- dekoracija
@once
def dangus():
    """nakties dangus: tas pats perėjimas ir tos pačios žvaigždės kaip name"""
    P=[(95,(24,42,72)),(200,(24,43,75)),(350,(23,42,85)),(600,(27,50,100)),(740,(30,57,112)),(1400,(32,62,122))]; y=np.linspace(0,1919,1920); r=np.stack([np.interp(y,[p[0] for p in P],[p[1][i] for p in P]) for i in (2,1,0)],1); return np.repeat(r[:,None].astype(np.float32),8,1)
STARS=[(145.6,179,1.0),(129,208,1.2),(56.6,219,1.2),(42.5,270,1.7),(35,336,1.3),(82.6,359.6,1.3),(62,401,1.2),(77.5,587,1.5),(101,500,1.0),(28,470,1.1),(48,700,1.0)]
@once
def kambarys():
    """Pam kambarys BE stalo: stalas dabar atskiras daiktas. Miestas ir krūmai pratęsti žemyn, lango rėmo apačia paimta iš to paties piešinio"""
    a=cv2.imread(H_+"ref/aukstas_5.jpg")[:,:997].astype(np.float32); Y=786; a[Y:]=cv2.GaussianBlur(a[Y-6:Y].mean(0,keepdims=True),(0,0),1.)[0][None]
    src=cv2.imread(H_+"ref/aukstas_5.jpg")[:,:997].astype(np.float32); bar=np.median(src[930:997,944:990],1); a[930:997,104:]=bar[:,None]; a[930:,:104]=a[700:701,96:97]; a[560:940,0:104]=a[560:561,98:99]
    bush=np.median(src[735:760,175:215].reshape(-1,3),0); ink=bush*.62
    f=cairo.ImageSurface(cairo.FORMAT_ARGB32,997,997); c=cairo.Context(f); c.set_line_join(1)
    def hump(P,col,lw):
        c.new_path(); c.move_to(150,938); c.line_to(150,P[0][1])
        for (x0,y0),(x1,y1) in zip(P,P[1:]): c.curve_to(x0+(x1-x0)*.1,y0-(38 if x1-x0>60 else 24),x1-(x1-x0)*.1,y1-(38 if x1-x0>60 else 24),x1,y1)
        c.line_to(997,938); c.close_path(); c.set_source_rgb(*(np.float32(col)[::-1]/255)); c.fill_preserve(); c.set_source_rgb(*(ink[::-1]/255)); c.set_line_width(lw); c.stroke()
    hump([(150,792),(215,776),(262,792),(310,820),(385,846),(470,838),(540,806),(610,812),(690,844),(770,858),(850,850),(930,862),(997,856)],bush,5)
    f.flush(); q=np.ndarray((997,997,4),np.uint8,f.get_data()).astype(np.float32); q[932:]=0; a=a*(1-q[...,3:]/255)+q[...,:3]; a[934:997,104:]=bar[4:,None]; return a.astype(np.float32)
@once
def tamsus(j):
    """neveikiantis langas: užgesintas lygiai kaip Going Down (house())"""
    P=cv2.imread(H_+"dekor/Namas_tuscias.png").astype(np.float32)[RY[j]-2:b_(j)+2,CX[0]-2:CX[0]+WW+2]; g=P.mean(2,keepdims=True); return cv2.GaussianBlur(np.float32((58,34,24))*.80+(g*.6+P*.4)*.10,(0,0),.8)
SASH=((.215,.180,.225),(.54,.375,.32),(.735,.535,.325),(.52,.365,.305),(.93,.95,.96)); STIKLAS=(.280,.400,.570)
@once
def vale_svetaine():
    """Vale svetainė prie šoninio lango (tas pats kambarys kaip gd_v4 (0,2)): namas/G/kambariai/3C"""
    return cv2.imread(A+"namas/G/kambariai/3C.png").astype(np.float32)
def varcia(c,j):
    """atidaryta šoninio lango varčia (lauke), rėmo kraštas ir Cain užuolaida"""
    y=RY[j]-195; poly(c,[(149.5,220.5+y),(204.5,209.5+y),(204.5,360+y),(149.5,363+y)]); fill(c,SASH[j],3.2,INKH); poly(c,[(160,231+y),(192.6,224.6+y),(192.6,347+y),(160,350.2+y)]); fill(c,STIKLAS,2.6,INKH)
    for a,b_y,d,e in ((166,281.5,188,249),(173.6,285,188,263)): c.move_to(a,b_y+y); c.line_to(d,e+y); c.set_source_rgb(.63,.72,.90); c.set_line_width(3.2); c.stroke()
def stakta(c,j,lit=True): y=RY[j]-195; c.rectangle(204.6,209.5+y,8.2,154); fill(c,(.895,.675,.455) if lit else (.40,.31,.28),2.6,INKH)
def uzuolaida(c):
    y,y2=RY[1]+14,b_(1)-14; c.move_to(212,y+2); c.curve_to(196,y+30,186,y+70,178,y2-22); c.curve_to(190,y2-16,202,y2-18,212,y2-12); c.close_path(); fill(c,(.76,.275,.265),3,INKH); c.move_to(208,y+30); c.curve_to(202,y+70,198,y2-50,196,y2-22); c.set_source_rgb(.45,.13,.15); c.set_line_width(2); c.stroke()
def palange(c,j):
    """0: Pam palangė kaip namo piešinyje; kitos storos, kaip gd_v4.sill()"""
    if j==0: c.rectangle(167.8,363.8,47.4,11.2); fill(c,(.565,.605,.705),3.4,INKH); return
    y=SL(j); c.rectangle(122,y,86,17); fill(c,(.55,.63,.78),4.6,INKH); c.rectangle(125,y+11,80,3.6); c.set_source_rgb(.38,.45,.60); c.fill()
def namas(K,pam=True,left=213,lit=()):
    """namo kairysis kampas: dangus, siena, Pam langas (priekinė siena prie šoninio lango nupjauta, kad matytųsi virvė), kiti langai tamsūs, nebent jų aukštas yra lit"""
    F=[j for j in range(5) if RY[j]-30<K.y0+1920/K.S and b_(j)+30>K.y0]; K.plate(np.repeat(dangus(),150,1),1.,0,0,(-50,0,1100,1919)); K.paint(lambda c:[(c.arc(x,y,r*2.1,0,7),c.set_source_rgba(.62,.70,.86,.16),c.fill(),c.arc(x,y,r,0,7),c.set_source_rgba(.74,.80,.92,.85),c.fill()) for x,y,r in STARS])
    K.paint(lambda c:([(c.rectangle(x,y,w,900),c.set_source_rgb(.096,.146,.283),c.fill()) for x,y,w in ((-20,760,90),(66,900,150))],[(c.rectangle(x,y,16,24),c.set_source_rgb(.97,.71,.33),c.fill()) for x,y in ((20,820),(20,900),(90,960),(130,1040),(90,1120),(24,1060))]))
    def siena(c):
        g=cairo.LinearGradient(0,136,0,760); g.add_color_stop_rgb(0,.366,.442,.566); g.add_color_stop_rgb(1,.392,.462,.588); c.rectangle(207,136,820,1150); c.set_source(g); c.fill(); c.rectangle(207,139,820,8); c.set_source_rgb(.285,.345,.475); c.fill(); c.move_to(207.5,136); c.line_to(207.5,1280); c.set_source_rgb(*INKH); c.set_line_width(4.6); c.stroke()
        c.rectangle(196,103,830,32); fill(c,(.432,.508,.664),4.6,INKH); c.rectangle(199,106,824,5); c.set_source_rgb(.56,.62,.75); c.fill()
        for j in F: y=b_(j); c.rectangle(207,y+15,820,4); c.set_source_rgb(.235,.275,.385); c.fill(); [(c.move_to(207,y+d),c.line_to(1030,y+d),c.set_source_rgb(*INKH),c.set_line_width(2.4),c.stroke()) for d in (14,20)]
    K.paint(siena)
    def remai(c):
        for j in F:
            x=left-8 if j==0 else CX[0]-5; c.rectangle(x,RY[j]-5,404-x-2,WH+10+3*(j==0)); c.set_source_rgb(*INKH); c.fill(); c.rectangle(217.5,b_(j)+4.6,184,8); fill(c,(.52,.58,.68),2.8,INKH); c.rectangle(407,RY[j]-5,200,WH+10+3*(j==0)); c.set_source_rgb(*INKH); c.fill()
    K.paint(remai)
    for j in F:
        R=(CX[0]+4,RY[j]+4,CX[0]+WW-5,b_(j)-4)
        if j==0: K.plate(kambarys(),K5,CX[0]-150*K5,RY[0]-322*K5,(left,RY[0]+7,393,b_(0)-4)) if pam else None
        elif j==2 and 2 in lit: K.plate(vale_svetaine(),K5,CX[0]-190*K5,RY[2]-200*K5,R)
        else: K.plate(tamsus(j),1.,CX[0]-2,RY[j]-2,R)
    def sonas(c):
        for j in F: varcia(c,j); (uzuolaida(c) if j==1 else stakta(c,j,j==0 or j in lit)); palange(c,j)
    return K.paint(sonas)
GLASS=(213,203,393,376)                                                # matoma Pam kambario dalis
# ---------------------------------------------------------------- stalas, puodelis, žirklės, virvė, krepšys
@once
def stalas():
    """tas pats pieštas Pam stalas: dešinysis galas ir jo veidrodis; 252 vienetų pločio. Už kairės kojos skydas atitrauktas: virvė apjuosia laisvą koją, ne lentą"""
    s=cv2.imread(H_+"ref/aukstas_5.jpg")[:,:997].astype(np.float32); P=[(480,795),(860,795),(970,876),(972,921),(939.4,923),(939.4,997),(480,997)]; m=np.zeros(s.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(np.round(P))],1)
    top=s[790:803,480:866]; top[:,:]=np.where((np.arange(13)[:,None,None]<7)|(top.max(2,keepdims=True)<100),np.float32((20,22,40)),top); al=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8); u=np.dstack([s*al[...,None],al])[790:997,513:973].copy()
    w=u.shape[1]; a,b=w-79,w-141; u[131:,b:a,:3]=(21,19,30); u[131:,b-3:b+2,:3]=(16,14,26); u[131:,a-1:a+3,:3]=(16,14,26); u[131:,b:a,3]=1; return np.hstack([u[:,::-1],u]).astype(np.float32),1.
def desk(K,X): return K.stick(stalas(),K5,1.5,0,X,RY[0]+(790-322)*K5,clip=GLASS)       # X: priekinis kairysis stalo kampas
def puodelis(K,x,y=331.,rot=0,pilnas=True):
    """Pam puodelis: geltonas, 26 x 28, kaip build.cup()"""
    def f(c):
        c.translate(x,y); c.rotate(math.radians(rot)); c.new_path(); c.arc(14.5,-13.5,7.6,0,7); c.set_source_rgb(*INK); c.set_line_width(7.4); c.stroke(); c.arc(14.5,-13.5,7.6,0,7); c.set_source_rgb(*CUP); c.set_line_width(3.6); c.stroke()
        c.new_path(); c.move_to(-13,-27); c.line_to(-13,-3); c.curve_to(-13,.6,-11,1,-8,1); c.line_to(8,1); c.curve_to(11,1,13,.6,13,-3); c.line_to(13,-27); c.close_path(); fill(c,CUP,2.6)
        c.rectangle(-9.5,-20,3.4,16); c.set_source_rgb(.95,.80,.42); c.fill(); c.rectangle(8,-21,3.6,20.5); c.set_source_rgb(.76,.55,.18); c.fill()
        c.save(); c.translate(0,-26.6); c.scale(1,.27); c.arc(0,0,13,0,7); c.restore(); fill(c,(.29,.16,.10) if pilnas else (.74,.55,.20),2.4)
        if not pilnas: c.save(); c.translate(0,-26.6); c.scale(1,.27); c.arc(0,0,11.6,0,7); c.restore(); c.clip(); c.rectangle(-13,-31,7.5,9); c.set_source_rgb(.55,.39,.13); c.fill(); c.rectangle(4.6,-31,3.2,9); c.set_source_rgb(.95,.80,.42); c.fill(); c.reset_clip()
    return K.paint(f)
def lasai(K,L):
    """kavos lašai ore: x,y,dydis,kryptis"""
    def f(c):
        for x,y,r,a in L: c.save(); c.translate(x,y); c.rotate(a); c.new_path(); c.move_to(0,-r*1.9); c.curve_to(r*.5,-r*.9,r,-r*.3,r,r*.25); c.arc(0,r*.25,r,0,math.pi); c.curve_to(-r,-r*.3,-r*.5,-r*.9,0,-r*1.9); c.close_path(); fill(c,(.33,.18,.10),1.1); c.restore()
    return K.paint(f)
def zirkles(K,x,y=339.5):
    """jos žirklės guli ant stalo nuo pirmo kadro: tokios pat kaip jos rankoje (raudonos kilpos, pilkos geležtės)"""
    def f(c):
        c.translate(x,y); c.rotate(-.04); c.scale(1,.72)
        for q in (3.9,2.1):
            for d,r in ((-4.0,4.3),(4.0,4.3)): c.new_path(); c.save(); c.translate(11.5,d); c.scale(1.45,1); c.arc(0,0,r,0,7); c.restore(); c.set_source_rgb(*(INK if q>3 else (.86,.33,.26))); c.set_line_width(q); c.stroke(); c.move_to(1,-d*.18); c.line_to(6.3,d*.72); c.stroke()
        poly(c,[(-21,-.6),(-3,-3.6),(3.2,-2.2),(3.2,1.4),(-3,1.2)]); fill(c,(.72,.73,.76),1.2); poly(c,[(-20,1.1),(-3,-.6),(3.2,-.6),(3.2,2.4),(-3,3.0)]); fill(c,(.62,.63,.67),1.2); c.arc(.6,.2,1.3,0,7); c.set_source_rgb(*INK); c.fill()
    return K.paint(f)
def bez(*B,n=18):
    """taškai per Bezier atkarpas: [(p0),(c1,c2,p3),...]"""
    P=[B[0]];
    for c1,c2,p3 in B[1:]: p0=P[-1]; P+=[tuple((1-t)**3*np.float64(p0)+3*(1-t)**2*t*np.float64(c1)+3*(1-t)*t*t*np.float64(c2)+t**3*np.float64(p3)) for t in np.linspace(0,1,n+1)[1:]]
    return P
RW=3.72                                                                # pieštos virvės storis lapuose x .44
def virve(c,P,w=RW,col=ROPE,sukt=1,galai=False):
    """vyta virvė palei taškus P, tas pats būdas kaip gd_film: kontūras, spalva, vijų brūkšniai; sukt – vijos kryptis (apverstam piešiniui -1); galai – užapvalinti galai (vija aplink koją)"""
    c.set_line_cap(1 if galai else 0); c.set_line_join(1)
    for lw,q in ((w+1.4,INK),(w,col)): c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_source_rgb(*q); c.set_line_width(lw); c.stroke()
    c.new_path(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_source_rgba(1,.90,.66,.28); c.set_line_width(w*.30); c.stroke(); L=0.; st=w*1.55; c.set_line_cap(1)
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        d=math.hypot(x1-x0,y1-y0)
        if d<1e-6: continue
        nx,ny=(x1-x0)/d,(y1-y0)/d; t=(st*.5-L)%st
        while t<d: x,y=x0+nx*t,y0+ny*t; a=w*.44; b=a*.85*sukt; c.move_to(x-ny*a+nx*b,y+nx*a+ny*b); c.line_to(x+ny*a-nx*b,y-nx*a-ny*b); c.set_source_rgb(.44,.28,.12); c.set_line_width(w*.17); c.stroke(); t+=st
        L+=d
    c.set_line_cap(1)
def kutas(c,x,y,dx,dy,w=RW):
    """nukirpto ar atrišto galo kutas"""
    for lw,q in ((w*.42+1.4,INK),(w*.42,ROPE)):
        for e in (-1,-.38,.3,.95): c.move_to(x,y); c.curve_to(x+dx*.4+e*abs(dy)*.08,y+dy*.4+e*abs(dx)*.08,x+dx*.7+e*abs(dy)*.38,y+dy*.7+e*abs(dx)*.38,x+dx+e*abs(dy)*.50,y+dy+e*abs(dx)*.50); c.set_source_rgb(*q); c.set_line_width(lw); c.stroke()
def mazgas(c,X):
    """virvė pririšta prie laisvos stalo kojos po stalviršiu: dvi glaudžios vijos aplink koją; iki puodelio lieka visas stalviršis"""
    for y in (370.6,366.9): virve(c,bez((X+9.4,y+.5),((X+12,y+1.0),(X+17,y+.9),(X+20.4,y-.3)),n=8),galai=True)
def rysys(K,X):
    """pats mazgas vijų kairėje, ant virvės: trumpas išsiūręs galas kabo laisvas"""
    def f(c):
        c.rectangle(GLASS[0],GLASS[1],GLASS[2]-GLASS[0],376.5-GLASS[1]); c.clip(); P=bez((X+9.6,370.2),((X+8.2,372.0),(X+6.6,372.6),(X+5.6,374.4)),n=8); kutas(c,*P[-1],-1.4,3.4); virve(c,P,RW*.92)
        c.save(); c.translate(X+10.,368.5); c.rotate(-.35); c.scale(3.5,4.5); c.arc(0,0,1,0,7); c.restore(); fill(c,ROPE,1.4,INK); c.set_source_rgb(.44,.28,.12); c.set_line_width(RW*.17)
        for d in (-2.1,0,2.1): c.move_to(X+7.6,368.9+d+.9); c.line_to(X+12.4,368.1+d-.9); c.stroke()
    return K.paint(f)
KNOT=lambda X:(X+9.5,367.8)                                             # iš čia virvė išeina iš mazgo
EDGE=(167.,361.4)                                                      # Pam palangės išorinis kraštas: čia virvė lūžta žemyn
def luzis(p0,e,p1,r=3.):
    """virvė per briauną e: tiesiai, trumpas apvalus lūžis, tiesiai"""
    a,b,c=np.float64(p0),np.float64(e),np.float64(p1); u=(a-b)/np.hypot(*(a-b)); v=(c-b)/np.hypot(*(c-b)); return bez(tuple(b+u*r),(tuple(b+u*r*.35),tuple(b+v*r*.35),tuple(b+v*r)),n=8)
def per_palange(K,P0,P1,P2=None):
    """įtempta virvė: nuo P0 (mazgas ar Pam kumštis) tiesiai per palangės kraštą, tada TIESIAI iki P1 (jo kumštis); P2: dar viena briauna (Cain palangė) ir nuo jos žemyn. Linkio nėra niekur, tik lūžiai ties kraštais"""
    i=(214.,361.3); a=[P0]+([i] if P0[1]>361.4 and P0[0]>214 else []); a+=luzis(a[-1],EDGE,P1)
    if P2: a+=luzis(EDGE,P1,P2)+[P2]
    else: a+=[P1]
    return K.paint(lambda c:virve(c,a))
@once
def krepsys():
    """krepšys YES. su šviesiu kraštu, kaip build.bagl()"""
    a=cv2.imread(A+"ep4/src/bag_yes.png",-1).astype(np.float32); al=a[...,3]/255; al[al<.6]=0; p=np.dstack([a[...,:3]*al[...,None],al]); p=cv2.copyMakeBorder(p,30,30,30,30,cv2.BORDER_CONSTANT); e=cv2.GaussianBlur(cv2.dilate(p[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45))),(0,0),3); r=np.dstack([np.repeat(e[...,None],3,2)*np.float32((196,214,190)),e]); return (p+r*(1-p[...,3:])).astype(np.float32),1.
BAGX=176.
def bag(K,x=BAGX,y=None,rot=0): return K.stick(krepsys(),.076,630,840,x,y or SL(1)+2,rot)                        # kaip gd_v4.bagon()
# ---------------------------------------------------------------- figūros
@once
def fil(sheet,n):
    """Filipe iš virvės lapų (512 taškų langelis), aštriai padidintas 3 kartus"""
    p=cell(sheet,n); bg=np.float32((70,45,28)); u=crisp(p[...,:3]+bg*(1-p[...,3:]),3,1,3); al=cv2.resize(p[...,3],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC).clip(0,1); al=np.clip((al-.18)/.64,0,1); return np.dstack([(u-bg*(1-al[...,None])).clip(0,255)*(al[...,None]>0),al]).astype(np.float32),3.
@once
def asis(sheet,n):
    """kur lape eina virvė: eilutė -> x (tik ten, kur ji matosi atskirai nuo kūno)"""
    a=cell(sheet,n)[...,3]; d={}; v=308.
    for y in range(a.shape[0]):
        e=np.diff(np.r_[0,(a[y]>.5).astype(int),0]); L=[(x0+x1)/2 for x0,x1 in zip(np.where(e==1)[0],np.where(e==-1)[0]) if 9<=x1-x0<=15 and abs((x0+x1)/2-v)<12]
        if L: v=d[y]=min(L,key=lambda q:abs(q-v))
    return d
def vx(sheet,n,y): d=asis(sheet,n); return d[min(d,key=lambda q:abs(q-y))]
@once
def fkp(path,f=4):
    """Gemini lapo poza (fk_*.png, RGBA), aštriai padidinta"""
    a=cv2.imread(path,-1).astype(np.float32); al=a[...,3]/255; bg=np.float32((70,45,28)); pad=6; al=cv2.copyMakeBorder(al,pad,pad,pad,pad,cv2.BORDER_CONSTANT); c=cv2.copyMakeBorder(a[...,:3],pad,pad,pad,pad,cv2.BORDER_REPLICATE); u=crisp(c*al[...,None]+bg*(1-al[...,None]),f,2,3); A_=cv2.resize(al,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC).clip(0,1); A_=np.clip((A_-.2)/.6,0,1); return np.dstack([(u-bg*(1-A_[...,None])).clip(0,255)*(A_[...,None]>0),A_]).astype(np.float32),float(f)
def valyk(p,f,peel=2.6):
    """pilki dėmių likučiai už kontūro nulupami, žalsvas kontūro kraštas paverčiamas rudu; piešinio vidus neliečiamas"""
    al=p[...,3]; C=p[...,:3]/np.maximum(al[...,None],.02); mx=C.max(2); mn=C.min(2); cand=(((mx-mn)/np.maximum(mx,1)<.30)&(mx>78)&(mx<185))|(al<.35); hole=(al<.06); K_=np.ones((3,3),np.uint8)
    for _ in range(int(peel*f)): hole=hole|((cv2.dilate(hole.astype(np.uint8),K_)>0)&cand)
    m=cv2.GaussianBlur((~hole).astype(np.float32),(0,0),.9); m=np.clip((m-.25)/.5,0,1); p=p*np.minimum(1,m)[...,None]; near=cv2.dilate((p[...,3]<.1).astype(np.uint8),np.ones((int(2.4*f)|1,)*2,np.uint8))>0; q=p[...,:3]; lum=q.max(2)/np.maximum(p[...,3],.02); d=near&(lum<82)&(q[...,1]>.62*np.maximum(q[...,0],q[...,2])); L_=q.max(2); q=np.where(d[...,None],L_[...,None]*np.float32((.36,.50,.92)),q); i_=np.clip((84-L_/np.maximum(p[...,3],.02))/22,0,1)*near; p[...,:3]=q*(1-i_[...,None])+np.float32((18,14,25))*p[...,3:]*i_[...,None]; return p.astype(np.float32)
def virves_spalva(p,f,P):
    """Pam piešinių virvė nudažoma ta pačia auksine spalva kaip Filipe lapuose: viena virvė = viena spalva"""
    m=np.zeros(p.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(x*f,y*f) for x,y in P])],1); B,G,R=[p[...,i] for i in range(3)]; t=(m>0)&(R>95)&(R<222)&(R-B>26)&(R-B<118)&(G<192)&(G-B>14); w=cv2.GaussianBlur(t.astype(np.float32),(0,0),.8)[...,None]; p[...,:3]=p[...,:3]*(1-w)+np.minimum(p[...,:3]*np.float32((.87,1.06,1.17)),255*p[...,3:])*w; return p
GR={                                                                     # akinių grandinėlė ir tarpeliai po plaukais: lape tai 2-3 pilkšvi taškai. tarpas = fonas, linija = pertrauktas kontūras, violet = karoliuko dėmė ant palaidinės, karol = karoliukai
 3:dict(tarpas=[[(66.5,186.2),(67.0,192),(63.8,192),(64.6,189.6)],[(150.2,172.8),(152.6,175.2),(149.9,175.2)],[(60,125.6),(86,125.9),(89,128),(92.5,131),(90,131.4),(76,131.4),(72.5,133.2),(70.3,135.8),(66,138),(60,141)],[(153.5,129.6),(159.2,125.4),(165,126.6),(176,127.4),(176,140),(162,140),(153,133)]],linija=[[(72.5,134),(76,132.1),(82,132),(90,132.2)]],violet=[(78.2,135.4,2.8,2.6)],karol=[(82.8,104.7),(81.2,109.2),(79.9,115),(78.7,120.9),(78,126.8),(165.2,105.2),(166,110.3),(167,116),(167.6,121.8),(167.5,127.8)]),
 5:dict(tarpas=[[(132.2,180.4),(136.3,175.2),(136.9,181.2)],[(131,116.2),(136,116.5),(147.8,118),(149.3,114.4),(150.8,116.6),(156,123.6),(156,125.4),(152,126.4),(147.5,128.8),(141,134),(138,138),(131,138)],[(213,133.2),(221.5,128.9),(230,130.4),(243.5,132.6),(248,132.6),(248,156),(235.5,156),(233.4,149),(229.6,142.4),(226.5,138.6),(222,136.4),(214,134.2)]],linija=[[(221,137),(226,139.8),(229.3,143),(232,147.5)]],violet=[],karol=[(146.2,95),(143.5,100.3),(141.8,106.2),(140.2,112.2),(139.4,118.2),(227.8,108.5),(228.7,113.3),(229.5,118.9),(229.6,125.3),(229.4,131.6)]),
 9:dict(tarpas=[[(202.7,102.4),(206.4,102.4),(206.7,103.9),(202.5,103.9)],[(84,115.2),(88,115.4),(100.6,116.8),(101.8,113.6),(105,118.8),(110.4,124.6),(111,126.2),(106,126.6),(101,127.6),(98.6,129.4),(95.5,132.6),(92,138),(84,138)],[(172.6,127.6),(176.6,124.6),(179,125),(187,127.4),(197.6,129.8),(200,129.6),(213,129.6),(213,142),(208,139.6),(200,135.8),(189,131.2),(182,128.8),(176,128.2)]],linija=[[(178,129.3),(184,130.8),(189.6,132.6)],[(205.4,74.2),(209.4,74.9)]],violet=[(184.6,136,2.8,3.8)],karol=[(98.8,93.8),(97.2,98.8),(95.3,104.8),(93.8,110.7),(92.6,116.8),(182.3,105.2),(183.5,110),(184.5,116),(185,122),(185,128)]),
 10:dict(tarpas=[[(84,128.8),(88,128.8),(100.6,128.6),(102.4,125.6),(104.4,127),(107.4,130.4),(106.2,132.6),(102.6,135.2),(99.4,140),(96.5,147),(95,152),(84,152)],[(166.5,126),(170.4,123.2),(175,120.2),(185,120),(198,118.8),(204,118.8),(204,146),(199.5,144),(194,135),(188,129.6),(184.6,127.2),(179,125.8),(172,125.4)]],linija=[[(175,126.8),(181,127.7),(185.4,129.6),(189,132.4)],[(106.4,191.6),(109.6,199.4)]],violet=[(183.4,130.4,2.2,1.2)],karol=[(94.2,106.3),(93.2,111.2),(92.8,117),(92.8,123.5),(92.9,129.4),(175,98.7),(177,103),(178.7,108.3),(180,114.3),(181,120.8)]),
 7:dict(tarpas=[[(76,120.8),(98.5,120.6),(103,125),(96,126.2),(90,128.6),(84,133),(76,136)],[(176.5,120.6),(200,120.8),(200,136),(190,130),(184,126.6),(176,125.6),(172.5,125)]],linija=[],violet=[],karol=[(93.6,98.2),(92.2,103.4),(91.2,109),(90.4,115),(90,121),(181.6,98.2),(183,103.4),(184,109),(184.8,115),(185.2,121)]),
 16:dict(tarpas=[[(76,120.8),(98.5,120.6),(103,125),(96,126.2),(90,128.6),(84,133),(76,136)],[(176.5,120.6),(200,120.8),(200,136),(190,130),(184,126.6),(176,125.6),(172.5,125)]],linija=[],violet=[],karol=[(93.6,98.2),(92.2,103.4),(91.2,109),(90.4,115),(90,121),(181.6,98.2),(183,103.4),(184,109),(184.8,115),(185.2,121)]),
 13:dict(tarpas=[[(97.6,135.4),(100.6,137.8),(104.2,141),(100,141.2),(97.4,142)],[(78,140.2),(84,140.2),(90,141.4),(95.4,142.2),(94.6,143.4),(90,146.8),(86.4,151.6),(83,158),(76,158)],[(178.4,135.6),(178.8,141.2),(172.4,141.2),(174.6,138.8)],[(183,141.6),(190,140.8),(196,140),(202,139.8),(202,160),(192.8,160),(189.5,153),(186.8,148.6),(184,145.4),(181.6,142.8)]],linija=[[(96.4,143.6),(92.4,146.6),(89,150),(86.2,154.2)],[(179.6,142.8),(183,146),(186.5,149.6),(189.4,154)]],violet=[(91.6,152.6,2.2,2.6),(185,152,1.8,2.4)],karol=[(94.5,121.2),(92.8,126.2),(91.7,131.2),(91,136.8),(90.6,142.8),(182.2,121.5),(183.3,126.5),(184.8,131.3),(185.7,136.8),(186,142.8)])}
def likuciai(p,f,n):
    """pilkšvai žali fono trupiniai siauruose plyšiuose (pažastys, tarpai tarp pirštų): randami patys, tik tie, kurie liečiasi su skaidriu fonu"""
    a=p[...,3]; q=p[...,:3]/np.maximum(a[...,None],.02); mx,mn=q.max(2),q.min(2); c=(a>.25)&(q[...,1]>=q[...,2]-8)&(q[...,1]>=q[...,0]-14)&(mx>66)&(mx<205)&((mx-mn)/np.maximum(mx,1)<.42); h=cv2.dilate((a<.05).astype(np.uint8),np.ones((5,5),np.uint8))>0
    k,l,s,ce=cv2.connectedComponentsWithStats(c.astype(np.uint8)); m=np.zeros(a.shape,np.uint8); L=[]
    for j in range(1,k):
        if 5<s[j,4]<30*f*f and h[l==j].any(): m[l==j]=1; L.append((round(ce[j][0]/f,1),round(ce[j][1]/f,1),int(s[j,4])))
    likuciai.rasta=L; return p*(1-cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8))[...,None]
def grandinele(p,f,n):
    """tie patys karoliukai kaip didžiajame jos piešinyje (Pam_kerpa_3): aiškūs, auksiniai; tarpeliai po plaukais švarūs"""
    g=GR.get(n)
    if not g: return p
    m=np.zeros(p.shape[:2],np.float32); [cv2.fillPoly(m,[np.int32([(x*f,y*f) for x,y in P])],1.) for P in g["tarpas"]]; p=p*(1-cv2.GaussianBlur(m,(0,0),.9))[...,None]; h,w=m.shape; q=p[...,:3]/np.maximum(p[...,3:],.02); q0=q; z=cv2.dilate(m,np.ones((int(3.4*f)|1,)*2,np.uint8))>0; L_=q.max(2); z&=(L_>66)&(q[...,2]<200)&~((q[...,0]>q[...,1]+22)&(q[...,0]>q[...,2]+8)); p=p*(1-cv2.GaussianBlur(cv2.dilate(z.astype(np.float32),np.ones((3,3),np.uint8)),(0,0),.8))[...,None]; vi=q[(p[...,3]>.9)&(q[...,0]>120)&(q[...,0]>q[...,2]+20)&(q[...,2]>q[...,1]+15)]; v=np.median(vi,0)[::-1]/255
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.scale(f,f); c.set_line_cap(1); c.set_line_join(1)
    for x,y,a,b in g["violet"]: c.save(); c.translate(x,y); c.scale(a,b); c.arc(0,0,1,0,7); c.restore(); Y0,X0=int((y-b-7)*f),int((x-a-7)*f); R_=q0[Y0:int((y+b+7)*f),X0:int((x+a+7)*f)].reshape(-1,3); R_=R_[(R_[:,0]>110)&(R_[:,0]>R_[:,2]+18)&(R_[:,2]>R_[:,1]+12)]; c.set_source_rgb(*(np.median(R_,0)[::-1]/255 if len(R_)>50 else v)); c.fill()
    for P in g["linija"]: c.new_path(); [c.line_to(*z) for z in P]; c.set_source_rgb(.10,.055,.07); c.set_line_width(2.0); c.stroke()
    for x,y in g["karol"]: c.new_path(); c.arc(x,y,1.55,0,7); c.set_source_rgb(.945,.72,.27); c.fill()
    s.flush(); b=np.ndarray((h,w,4),np.uint8,s.get_data()).astype(np.float32); al=b[...,3:]/255; return np.dstack([p[...,:3]*(1-al)+b[...,:3],p[...,3:]*(1-al)+al]).astype(np.float32)
ROPEP={5:[(0,170),(120,170),(160,195),(165,276),(120,276),(118,205),(0,205)],9:[(28,104),(66,104),(70,276),(28,276)],10:[(20,150),(70,150),(150,196),(210,236),(210,276),(20,276)],11:[],12:[]}
@once
def pam(n,f=6):
    """Pam iš 16 pozų lapo (256 taškų langelis, paraštė 10), aštriai padidinta 6 kartus; taškai kaip langelyje (276 x 276)"""
    S=cv2.copyMakeBorder(cv2.imread(H_+"Pam_16_pozu.png"),10,10,10,10,cv2.BORDER_REPLICATE).astype(np.float32); j,i=(n-1)%4,(n-1)//4; a=S[i*256:(i+1)*256+20,j*256:(j+1)*256+20]; p=unkey(crisp(a,f),(83,148,57),"g")
    q,l,s,ce=cv2.connectedComponentsWithStats((p[...,3]>.4).astype(np.uint8)); big=1+int(np.argmax(s[1:,4])); keep=[t for t in range(1,q) if t==big or (s[t,4]>f*f*3 and 12*f<ce[t][0]<264*f and 6*f<ce[t][1]<262*f)]; p*=cv2.dilate(np.isin(l,keep).astype(np.uint8),np.ones((5,5),np.uint8))[...,None]; p=valyk(p,f)
    if ROPEP.get(n): p=virves_spalva(p,f,ROPEP[n])
    return likuciai(grandinele(p,f,n),f,n).astype(np.float32),float(f)
@once
def pam5():
    """poza 5 (traukia visu kūnu) be virvės: virvės atkarpos tarp kumščių ir prieš juos nuimtos, kūnas ir rankos neliesti; kumščiai ima stalo kampą"""
    p,f=pam(5); p=p.copy(); m=np.zeros(p.shape[:2],np.float32)
    for P in ([(0,176),(49.6,176),(49.3,184),(47,188),(44.6,193),(44.4,200),(0,200)],[(81.3,185.5),(123.4,185.5),(112.9,195.1),(110.2,197.6),(83,197.6),(81.6,195.2),(81.4,190)],[(137.5,213.5),(147,207),(156,240),(158,276),(132,276)]): cv2.fillPoly(m,[np.int32([(x*f,y*f) for x,y in P])],1.)
    jac=np.median(p[int(222*f):int(235*f),int(185*f):int(200*f),:3].reshape(-1,3),0); t=m.copy(); t[:int(206*f)]=0; g=cv2.GaussianBlur(t,(0,0),1.)[...,None]; p[...,:3]=p[...,:3]*(1-g)+jac*g; h=m.copy(); h[int(206*f):]=0; p*=1-cv2.GaussianBlur(h,(0,0),.9)[...,None]
    q=np.ascontiguousarray(p).astype(np.float32); O=np.median(p[int(178*f):int(182*f),int(60*f):int(72*f),:3].reshape(-1,3),0)*.94; w=np.zeros(p.shape[:2],np.float32); cv2.fillPoly(w,[np.int32([(x*f,y*f) for x,y in ((77.0,186.2),(80.6,185.8),(81.3,190),(81.5,194.6),(76.2,194.8),(77.6,190.4))])],1.); w=cv2.GaussianBlur(w,(0,0),.8)[...,None]; q[...,:3]=q[...,:3]*(1-w)+O*w; q[...,3:]=np.maximum(q[...,3:],w); cv2.polylines(q,[np.int32([(x*f,y*f) for x,y in ((80.4,185.2),(81.5,190),(81.8,195.6))])],False,(18.,14.,24.,1.),int(1.7*f),cv2.LINE_AA); return q.astype(np.float32),f    # delno pusė, kur lindo virvė, užbaigta jos pačios odos spalva
RANKOS5=([(44,173),(52,171.5),(66,171.5),(80,175.5),(83.5,182),(81.6,188),(82,196),(76,203.5),(62,206),(46,203),(42,194)],[(109.5,199),(113,194.5),(124,186),(132,180),(141,181),(150,186.4),(160,186),(189,186.4),(194,180),(217,180),(214.6,195),(209.4,202.6),(203,208.8),(196,212.2),(185,212.6),(170,211.8),(156,209.8),(147.5,208.2),(145,207.6),(138,212.6),(130,214),(118,209.4),(110,204)])
def pagal(sp,PP):
    """iš figūros paliekama tik nurodyta jos pačios dalis (kumščiai virš stalo krašto)"""
    p,f=sp; m=np.zeros(p.shape[:2],np.float32); [cv2.fillPoly(m,[np.int32([(x*f,y*f) for x,y in P])],1.) for P in PP]; return p*cv2.GaussianBlur(m,(0,0),1.)[...,None],f
KAVA={("D",14):(267,232),("E",12):(258.4,232.2)}                       # puodelio angos vidurys lape
def kava(a,sheet,n):
    """jo balto puodelio viduje matosi kava (piešinyje vidus tuščias, pilkas): tik angos viduje, žemiau krašto"""
    cx,cy=KAVA[(sheet,n)]; f=cairo.ImageSurface(cairo.FORMAT_ARGB32,a.shape[1],a.shape[0]); c=cairo.Context(f); c.translate(cx,cy); c.save(); c.scale(28.6,5.3); c.arc(0,0,1,0,7); c.restore(); c.clip(); c.translate(0,3.4); c.scale(28.6,5.3); c.arc(0,0,1,0,7); c.set_source_rgb(.30,.17,.10); c.fill(); f.flush(); q=np.ndarray(a.shape[:2]+(4,),np.uint8,f.get_data()).astype(np.float32); return a*(1-q[...,3:]/255)+q[...,:3]
@once
def vale(sheet,n):
    """Mr. Vale iš savo lapų (512 taškų langelis), fonas nuimtas iki kontūro"""
    im=cv2.imread(A+"ep4/src/vale%s.jpg"%sheet); j,i=(n-1)%4,(n-1)//4; a=im[i*512+7:(i+1)*512-3,j*512+7:(j+1)*512-7].copy(); bg=np.median(a[40:120,4:40].reshape(-1,3),0); d=np.abs(a.astype(int)-bg).max(2); k,l=cv2.connectedComponents((d<26).astype(np.uint8),connectivity=4); e=set(np.unique(np.r_[l[0],l[:,0],l[:,-1]]))-{0}; o=np.isin(l,[t for t in range(1,k) if t in e or ((l==t).sum()>260 and not(150<np.where(l==t)[1].mean()<330 and np.where(l==t)[0].mean()<330))]); al=cv2.GaussianBlur(cv2.erode((~o).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8); return np.dstack([kava(a.astype(np.float32),sheet,n)*al[...,None],al]).astype(np.float32),1.
@once
def pam3L():
    """poza 3, apversta: ji tiesia ranką į kairę. Pilka sruoga perkelta, kad ir apverstoje Pam liktų toje pačioje pusėje kaip visur"""
    p,f=pam(3); p=p.copy(); P=np.float32([(80,63),(92,49),(108,38),(118,33),(129,41),(114,49),(102,59),(97,71),(88,70)]); m=np.zeros(p.shape[:2],np.float32); cv2.fillPoly(m,[np.int32(P*f)],1.); m2=cv2.GaussianBlur(cv2.dilate(m,np.ones((int(4.5*f)|1,)*2,np.uint8)),(0,0),2.)[...,None]; m=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),np.uint8)),(0,0),1.2)[...,None]; xc=118.; old=p.copy(); hair=np.median(p[int(40*f):int(60*f),int(128*f):int(145*f),:3].reshape(-1,3),0); p[...,:3]=p[...,:3]*(1-m2)+hair*m2; M=np.float32([[-1,0,2*xc*f],[0,1,0]]); w=cv2.warpAffine(old,M,(p.shape[1],p.shape[0])); mw=cv2.warpAffine(m[...,0],M,(p.shape[1],p.shape[0]))[...,None]; p[...,:3]=p[...,:3]*(1-mw)+w[...,:3]*mw; return p[:,::-1].copy(),f
KP=.552                                                                # Pam mastelis: galva–klubai 122 vienetai, kaip pamwin()
KF=.44                                                                 # Filipe mastelis virvės lapams, kaip gd_v4
# ---------------------------------------------------------------- judesys ir burbulas
def bruksniai(K,L,w=2.2,col=(.96,.96,.98)): return K.paint(lambda c:[(c.move_to(a,b),c.line_to(d,e),c.set_source_rgb(*col),c.set_line_width(w),c.stroke()) for a,b,d,e in L])
def spinduliai(K,x,y,r0,r1,a0,a1,n,w=3.,col=(.99,.95,.80)): return bruksniai(K,[(x+r0*math.cos(t),y+r0*math.sin(t),x+r1*math.cos(t),y+r1*math.sin(t)) for t in np.linspace(a0,a1,n)],w,col)
def burbulas(K,t,x,y,w,h,tip,size=92,side=None):
    """burbulas paveikslėlio taškais, tokia pati išvaizda kaip s2/build.say(); tip – burna, taškais"""
    if side is None: side="b" if tip[1]>y+h else "t" if tip[1]<y else "r" if tip[0]>x+w else "l"
    bx=min(max(tip[0],x+60),x+w-60); by=min(max(tip[1],y+50),y+h-50); bx,by,dx,dy={"b":(bx,y+h,24,0),"t":(bx,y,24,0),"r":(x+w,by,0,22),"l":(x,by,0,22)}[side]
    def f(c):
        def tail(): c.new_path(); c.move_to(bx-dx,by-dy); c.line_to(*tip); c.line_to(bx+dx,by+dy); c.close_path()
        def body(): c.new_sub_path(); r=26; [c.arc(*a) for a in ((x+w-r,y+r,r,-np.pi/2,0),(x+w-r,y+h-r,r,0,np.pi/2),(x+r,y+h-r,r,np.pi/2,np.pi),(x+r,y+r,r,np.pi,1.5*np.pi))]; c.close_path()
        c.set_source_rgb(*INK); c.set_line_width(13); body(); c.stroke(); tail(); c.stroke(); c.set_source_rgb(1,.99,.95); body(); c.fill(); tail(); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(size); e=c.text_extents(t); c.set_source_rgb(*INK); c.move_to(x+w/2-e.width/2-e.x_bearing,y+h/2-e.height/2-e.y_bearing); c.show_text(t)
    return K.paint(f,False)

def pliupsnis(K,x,y,rot,k=1.):
    """kava išlekia iš puodelio viena banga: kaklelis prie angos x,y, banga kryptimi rot (laipsniai), aplink lašai"""
    def f(c):
        c.translate(x,y); c.rotate(math.radians(rot)); c.scale(k,k); c.new_path(); c.move_to(-1,-6); c.curve_to(8,-9,15,-13,24,-11); c.curve_to(30,-10,31,-4,26,-4); c.curve_to(22,-4,21,-2,25,0); c.curve_to(31,2,29,8,22,6); c.curve_to(14,4,8,5,-1,6); c.close_path(); fill(c,(.33,.18,.10),1.5/k)
        c.new_path(); c.move_to(6,-5); c.curve_to(12,-8,17,-9.5,23,-8.6); c.set_source_rgb(.55,.34,.20); c.set_line_width(1.3); c.stroke()
        for a,b,d in ((37,-10,2.9),(34,3,2.1),(42,-2,1.7),(30,-17,1.8),(31,12,1.6)): c.new_path(); c.arc(a,b,d,0,7); fill(c,(.33,.18,.10),1.2/k)
    return K.paint(f)
@once
def fil16():
    """virve_sonas 16 (rėkia, viena ranka ant virvės, kitos delnas į priekį): daužomas langas ir šukės nuimti, figūra sveika; piešta virvė virš kumščio nuimta"""
    p,f=fil("virve_sonas",16); p=p.copy(); h,w=p.shape[:2]; m=np.zeros((h,w),np.uint8); m[:,:int(381*f)]=1; Q=lambda P:np.int32([(x*f,y*f) for x,y in P])
    cv2.fillPoly(m,[Q([(361,213),(382,211),(382,246),(360,246)])],0)
    for P in ([(374,122),(381,124),(387,127),(390,133),(392.6,139),(392.6,147),(394.6,153),(391.6,158.6),(384,161.6),(374,162)],
              [(380,262.4),(388,263.6),(400,271.4),(410,281),(421,288.6),(435,299),(451,308.6),(455,316),(465,310.6),(472.6,300),(477,290),(482,286.4),(487.6,291.6),(491.6,302),(491.4,310),(482.4,312),(484.4,322),(483.4,335),(477,341),(471,341.6),(473,350),(471,359),(466.4,363),(457,358.6),(449,350.6),(443,343.6),(437,347),(431,345),(419,335),(405,325),(392,315),(380,308.6)],
              [(366,345),(382.6,385),(393,402),(405,419),(405,433),(414,419),(428,412.4),(441,415),(442,430),(437,446),(421,456),(422,462),(411,475),(401,478.6),(394,471),(380,455)]): cv2.fillPoly(m,[Q(P)],1)
    cv2.polylines(m,[Q([(383,160),(392,180),(402,200),(410,220),(415,240),(417,260),(415,280),(409,300),(400,320),(388,335),(378,345),(368,356)])],False,1,int(13.6*f))
    cv2.fillPoly(m,[Q([(325,-2),(347,-2),(377,122),(371,130.5),(365,128.5)])],0); p*=cv2.GaussianBlur(m.astype(np.float32),(0,0),.9)[...,None]
    p[int(472*f):,:int(340*f)]=0; q=p[...,:3]/np.maximum(p[...,3:],.05); e=cv2.erode((p[...,3]>.5).astype(np.uint8),np.ones((int(3.2*f)|1,)*2,np.uint8))<1; Y_,X_=np.mgrid[:p.shape[0],:p.shape[1]]; bt=((X_>430*f)&(Y_>280*f))|(Y_>405*f); cy=(q[...,0]>q[...,2]+np.where(bt,8,3))&(q[...,1]>q[...,2]+np.where(bt,4,0))&(q.max(2)>np.where(bt,64,50))&e; cy[:,:int(372*f)]=False; p*=1-cv2.GaussianBlur(cv2.dilate(cy.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8)[...,None]      # melsvi lango likučiai prie kontūro
    k,l,s,_=cv2.connectedComponentsWithStats((p[...,3]>.35).astype(np.uint8)); b=1+int(np.argmax(s[1:,4])); return (p*cv2.dilate((l==b).astype(np.uint8),np.ones((5,5),np.uint8))[...,None]).astype(np.float32),f

# ---------------------------------------------------------------- trys nauji piešiniai (serijos/nauji, Tomas 2027-01-02)
@once
def naujas(n):
    a=cv2.imread(A+"serijos/nauji/%s.png"%n,-1).astype(np.float32); al=a[...,3:]/255; return np.dstack([a[...,:3]*al,al]).astype(np.float32),1.
KT=.129                                                                # pam_traukia: galva 65 vienetai, kaip jos 16 pozų lape
KB=.118                                                                # filipe_basta: galva 35 vienetai, kaip kituose virvės kadruose
KG=.085                                                                # vale_geria: galva 68 vienetai, kaip valeD 14
TRAUKIA=[[(-8,535),(190,530),(700,425),(1100,470),(1100,560),(1006,606),(700,650),(412,694),(330,700),(296,740),(150,740),(120,690),(-8,680)]]       # rankos virš stalo
VIRVEB=[(178.5,330),(178.5,460),(177.5,620),(176.5,780),(176,940),(178.5,1060),(182.5,1180),(190,1300),(200,1420),(209.5,1540),(214,1660),(215,1740),(213,1800),(205,1900),(194,1990),(187.5,2050),(186,2120),(189,2190),(198,2240),(207.5,2285)]   # jo pieštos virvės ašis
