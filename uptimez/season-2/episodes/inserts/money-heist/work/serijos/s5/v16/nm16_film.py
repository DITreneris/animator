"""Not Mine, the full gate (doc of 2 Jan, vartai/), on top of ../v15/nm15_film.py, ending "We're open.": every spoken line has letter shapes on its own sounds, 30 drawings a second;
lights and bubbles come and go over 3-4 frames; a drawing from the library, or the whole drawing's own start and settle, between two poses; the son goes under; Dad takes his cards up again.
   . /tmp/cv/env.sh; python3 nm16_film.py SHEET.png f34,f120 | python3 nm16_film.py laikai OUT.json | 1080: ../../vartai/render.py nm OUT.mkv a-b"""
import sys,os; A16=sys.argv[1:]; sys.argv=["x"]; os.environ.pop("PAB",None); sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v15")
import nm15_film as Z15; from nm15_film import *; Z14,Z13,Z12,R,Q,M3,F,N1,K8=Z15.Z14,Z15.Z13,Z15.Z12,Z15.R,Z15.Q,Z15.M3,Z15.F,Z15.N1,Z15.K8; _pt=R._pt; BP=R.BP
NOW=R.NOW; fr=lambda:NOW["f"] if NOW["f"]<10**5 else NOW["q"]; now=lambda:fr()/30.+1e-4                     # the real frame: mouths, lights and bubbles go on ones, figures on the drawing's own frame
# ---------- every bubble opens in four even steps from the tip of its tail
BP.SCALES=(.55,.84,1.04,1.)
def out(s,L,n):
    """a bubble that ends inside a shot goes in three steps; n: frames since its last whole picture, 0 = the first thinner one"""
    return s if n>1 else (setattr(s,"q",BP.on(s.q,L*((2-n)/3.))),s)[1]
# ---------- letter shapes: (time in the take, how open, how wide, teeth); read off each take's own spectrum
VIS=dict(
 who=((.06,0,1,0),(.13,.34,.52,0),(.20,.48,.56,0),(.25,.20,1.05,1),(.34,.24,1.12,1),(.43,.15,1.,1),(.51,.82,.72,.2),(.60,.62,.66,0),(.67,.38,.85,.5),(.71,.22,1.,1),(.75,.42,.95,.4),(.785,0,.9,0),(.865,0,.8,0),(.91,1.,1.05,.5),(1.03,.92,1.1,.5),(1.14,.72,1.05,.5),(1.25,.36,1.,.7),(1.31,.20,.95,.6),(1.37,.34,.92,.3),(1.47,.16,.9,0),(1.53,0,.95,0)),
 me=((.0,.30,1.,1),(.05,0,.95,0),(.14,0,.72,0),(.18,.62,1.05,.6),(.23,.95,1.16,.6),(.28,.62,1.26,.9),(.33,.36,1.2,1),(.38,.16,1.05,1),(.43,0,1.,0)),
 vale=((.0,.20,1.,1),(.06,.85,.72,.2),(.13,.55,.58,0),(.18,.24,.8,.4),(.23,.55,.9,.4),(.28,.95,.95,.4),(.33,0,.9,0),(.36,0,.8,0),(.41,.60,1.1,.7),(.47,.26,1.05,1),(.53,.20,1.1,1),(.59,0,1.,0)),
 son=((.05,0,1,0),(.11,.70,1.,.5),(.17,.92,1.08,.5),(.215,.15,1.,0),(.24,0,.95,0),(.29,0,.82,0),(.325,.45,.9,.3),(.38,.20,1.1,1),(.45,.24,1.16,1),(.50,.46,.95,.5),(.56,.40,1.25,1),(.64,.60,1.3,.9),(.71,.40,1.22,1),(.77,0,1.,0),(.84,0,.85,0),(.87,.20,.8,0),(.95,0,1.,0)),
 whose=((.04,.06,.8,0),(.12,.36,.50,0),(.18,.62,.58,0),(.30,.46,.50,0),(.42,.34,.58,0),(.49,.20,1.05,1),(.56,.26,1.1,1),(.61,.14,1.,.6),(.65,.62,1.1,.6),(.73,.48,1.18,.7),(.80,.22,1.1,1),(.88,.28,1.02,1),(.93,.12,.95,.6),(.98,.62,1.08,.6),(1.08,.36,1.05,.7),(1.16,.18,1.,1),(1.24,.30,1.12,1),(1.34,.20,1.16,1),(1.44,.10,1.05,1),(1.50,0,1.,0)),
 suzan=((.03,0,1,0),(.08,.95,1.05,.5),(.15,.72,1.05,.5),(.20,.20,1.05,1),(.25,.28,1.,1),(.29,.12,.9,.5),(.34,.36,.92,.3),(.38,.66,1.1,.6),(.43,.30,1.05,.5),(.47,.10,1.,0),(.50,0,.98,0),(.60,0,.70,0),(.64,0,1.,0)),
 cain=((.02,.16,1.,1),(.08,.66,.84,.4),(.14,1.,.82,.4),(.21,.62,.9,.4),(.26,.18,1.1,1),(.31,0,1.,0),(.35,0,.84,0),(.40,.85,1.05,.6),(.48,1.05,1.16,.6),(.56,.55,1.25,1),(.62,.28,1.14,1),(.69,.14,1.,1),(.74,0,1.,0)),
 open=((.02,.10,.7,0),(.05,.30,.48,0),(.11,.42,.56,0),(.17,.58,1.1,.7),(.22,.34,.80,.3),(.27,.28,.66,0),(.32,.66,.70,0),(.39,.80,.64,0),(.45,.46,.54,0),(.49,0,.85,0),(.56,0,.76,0),(.60,.62,1.,.6),(.67,.40,1.05,.7),(.74,.20,1.05,1),(.82,.26,.95,1),(.88,.10,.95,.6),(.91,0,1.,0)))
START=dict(who=WHO0,me=T["me"]+.08,vale=T["vale"]+.68,son=M3.SAY["son"],whose=T["lens"]+.06,suzan=M3.SAY["suzan"],cain=M3.SAY["cain"],open=T["club"]+N1.LINE)
SPEECH={n:(START[n]+v[0][0],START[n]+v[-1][0]) for n,v in VIS.items()}
def vis(n,t=None):
    """(open, wide, teeth) at this frame, or None when the line is not on"""
    u=(now() if t is None else t)-START[n]; V=VIS[n]
    if not V[0][0]<=u<=V[-1][0]: return None
    X=[v[0] for v in V]; return tuple(float(np.interp(u,X,[v[j] for v in V])) for j in (1,2,3))
def lips16(s,x,y,w,v,skin,rot=0,cov=(.60,.30),dark=(.24,.07,.10),white=(.98,.97,.94),ink=None,px=False):
    """one mouth of the series with a letter's shape: the drawn mouth is covered by his own skin"""
    o,r,te=v; ink=ink or INK
    def f(c):
        E=lambda rx,ry,dy=0:(c.save(),c.translate(0,dy),c.scale(max(rx,.01),max(ry,.01)),c.new_path(),c.arc(0,0,1,0,7),c.restore()); c.translate(x,y); c.rotate(rot)
        if skin is not None: E(w*cov[0],w*cov[1]); c.set_source_rgb(*skin); c.fill()
        c.set_line_width(w*.065); c.set_line_cap(1); c.set_source_rgb(*ink)
        if o<.035: q=w*.27*r; c.move_to(-q,0); c.curve_to(-q*.4,w*.02,q*.4,w*.02,q,0); c.stroke(); return
        rx,ry=w*.335*r,w*(.028+.235*o); cy=ry*.30; E(rx,ry,cy); c.set_source_rgb(*dark); c.fill_preserve(); c.save(); c.clip()
        if te>.03: h=ry*(.35+.55*te)*min(1.,.75+.5*(1-o)); c.rectangle(-rx,cy-ry,2*rx,h); c.set_source_rgb(*white); c.fill()
        if o>.42 and dark[0]>.1: E(rx*.62,ry*.5,cy+ry*.86); c.set_source_rgb(.86,.36,.38); c.fill()
        c.restore(); E(rx,ry,cy); c.set_source_rgb(*ink); c.set_line_width(w*.065); c.stroke()
    if px: s.q=_pt(s.q,f,1); return s
    return s.pt(f)
# ---------- "Who stole the bag?": his lips; the thief stops laughing (the drawing that still hugs the bag), then the bag goes on his lap
LAP_=(1.05,1.15)                                                  # the in-between: he has stopped laughing and still hugs the bag
def ask(t,mine=True):
    n=at(Z14.WIPE,t)[1]; f0=int(round((t-1e-4)*30)); b0,m0,s0,l0=R.bub,F.mus,R.seated,R.LAUGH; keep={}
    def m(s,name,k,*a,**q):
        m0(s,name,n if name=="valo_pistoleta" and mine else k,*a,**q); v=vis("who") if mine else None
        if v: x,y=Z14.mouth(n); lips16(s,x,y,13.4,v,M3.skinof(Z14._sk(),948,408,972,414),0,(.62,.32))
        return s
    def bu(s,t_,a,z,text,x,y,w,h,size,tip,bx):
        if text[0]!="W": return b0(s,t_,a,z,text,x,y,w,h,size,tip,bx)
        A=(text,x,y,w,h,size,s.X(262,1390),700); k=fr()-45
        if 0<=k<2:
            e=type("E",(),{})()
            def d(im): e.q=im; R.say(e,*A); return e.q
            return out(s,BP.layer_of(d,1920,1080),k)
        return b0(s,t_,a,z,*A)
    F.mus=m; R.bub=bu; R.LAUGH=LAP_[1]; kk=LAP_[0]<=t<LAP_[1]
    if kk: R.seated=lambda s,n_,dy=0,*a,**q:s0(s,"k8",dy if t<1.12 else 0.)
    try: return R.street(t)
    finally: F.mus,R.bub,R.seated,R.LAUGH=m0,b0,s0,l0
# ---------- "Me."
def talk(t):
    s=Z13._talk(t); u=now()-T["me"]; v=vis("me")
    if u<.10 or (v is None and u>=.66): return s
    k,px,py,x,y,_=Q.vieta9(15); p=Q.whole5(15); lips16(s,x+(304-px)*k,y+(172.5-py)*k,44*k,v or ((.30,1.,1.) if u<.2 else (0,1.,0)),M3.skinof(p,296,150,312,154),-.05,(.56,.28))
    return R.bub(s,t,T["me"]+.14,T["vale"],"Me.",52,560,250,160,96,s.X(93,1309),160)
R.talk=talk; Z15.talk=talk
# ---------- Vale: the detective below sinks those two units in four drawings; in the dark his teeth are seen with his eyes
_vale=FN["vale"]
def vale(t):
    c0,b0=R.cellz,R.bub; u=now()-T["vale"]; y206=75-2*cl((u-.30)/.133); base=75 if at([(0,0),(.12,1),(.32,5)],t-T["vale"])[1]<2 else 73
    def ce(s,n,k,px,py,x,y,*a): return c0(s,n,k,px,py,x,y+(y206-base if n==206 else 0),*a)
    def bu(s,t_,a,z,text,*q):
        v=vis("vale")
        if v: x,y=CX[1]+74-4+(250-256)*.40,b_(2)-14+(163.5-395)*.40; X,Y=s.X(x-13,y+2); sk=rgb_(np.median(s.q[int(Y)-5:int(Y)+5,int(X)-5:int(X)+5].reshape(-1,3),0)); lips16(s,x,y,40*.40*1.15,v,sk,-.06,(.62,.30),dark=(.015,.015,.03),white=(.76,.77,.82),ink=(.02,.02,.045))
        return b0(s,t_,a,z,text,*q)
    R.cellz,R.bub=ce,bu
    try: return _vale(t)
    finally: R.cellz,R.bub=c0,b0
rgb_=lambda c:tuple(float(v)/255 for v in c[::-1])
# ---------- "I'm asleep.": the light goes in three frames, his lids shut; one eye looks; he goes down under the sill with his pad and its light
SINK=(0,2,6,12,20,31,45,62,82,105,128)
def son(t):
    u=t-T["son"]; g=fr()-109; w=cl((g+1)/3.) if g>=0 else 0.; m=0 if u<.07 else 1+int((u-.07)/.13)%3; l,r=at([(0,0,0),(.13,1,1),(.50,0,1)],u)[1:]; dn=SINK[int(np.clip(fr()-127,0,10))]; v=vis("son"); P=Z14.boy14(l,r)
    def tone(q):
        if w<=0: return q
        g1=(1.,1.,.88,.95)[m]; x,y=CX[1]+78,b_(1)-38+dn; k=1080/246.; X,Y=(x-CX[1]-WW/2+123)*k,(y-RY[1]+37)*k; yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32); r_=np.exp(-(((xx-X)/(58*k))**2+((yy-Y)/(66*k))**2))[...,None]; gg_=q.mean(2,keepdims=True); d=q*.34+gg_*.66; d=d*(np.float32((.20,.13,.10))+r_*np.float32((1.52,.92,.40))*g1)+np.float32((16,7,3))*(1-r_); return q*(1-w)+d*w
    def f(s):
        s.st(P,.235,530,720,CX[1]+78,b_(1)+1+dn); X,Y=CX[1]+78+(513-530)*.235,b_(1)+1+dn+(437-720)*.235; sk=M3.skinof(b.boy(),490,478,540,486)
        if g>=0 or v: lips16(s,X,Y-1,27,v or (0,1.,0),sk,0,(.62,.33))
    key="C/16%d%.2f%d%d%d%s"%(m,w,l,r,dn,"" if v is None else "%.2f%.2f%.2f"%v); s=F.room(key,1,1,f,tone); return M3.bub(s,t-T["son"],.08,2,"I'm asleep.",270,M3.BY_,540,176,92,s.X(CX[1]+80,b_(1)-52),520,"t")
# ---------- the street lamp dies over three frames: the same figures in both lights
_shot=FN["shot"]
def shot(t):
    f=int(round((t-TS)*30)); k=f-N1.DARK; g=fr()-int(round(TS*30))-N1.DARK
    if not 0<=g<2: return _shot(t)
    d0=N1.DARK
    try:
        N1.DARK=99; A=_shot(t).q.copy(); N1.DARK=-99; s=_shot(t)
    finally: N1.DARK=d0
    w=(g+1)/3.; s.q=A*(1-w)+s.q*w; return s
# ---------- the drop on the bag: he looks up, then down at it
_drop=FN["drop"]
def drop(t):
    f=int(round((t-1e-4)*30)); o0=Q.onknees
    def ok(s,n,state,dy=0,*a,**q):
        if f in (220,221): return o0(s,505,state,dy-1.5,*a,**q)
        return o0(s,502 if f>=222 else n,state,dy+((1.6,.5,0)[f-222] if 222<=f<225 else 0),*a,**q)
    Q.onknees=ok
    try: return _drop(t)
    finally: Q.onknees=o0
if 505 not in Q.BAGP: Q.BAGP[505]=Q.BAGP[113]
# ---------- "Whose is this?": bent he says "Whose is", up he says "this?" with his own mouth of the clip
_l205=F.lens205; LUP=Z14.LUP
@b.once
def mouthmask(i):
    """where his open mouth is in this frame of his clip (its hull with the ink), and his moustache with its ink, which stays over whatever he says"""
    p=Z14.lupa(i); c=p[...,:3]; B,G,R_=c[...,0],c[...,1],c[...,2]; h,w=G.shape; yy,xx=np.mgrid[0:h,0:w]; z=(yy>200)&(yy<275)&(xx>505)&(xx<640); m=((R_-G>62)&(G<118)&z).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m); m=l==1+st[1:,4].argmax(); ys,xs=np.where(m); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    g=((np.abs(R_-G)<26)&(c.max(2)<200)&(c.max(2)>92)&(p[...,3]>.9)&(yy>y0-75)&(yy<y1)&(xx>x0-75)&(xx<x1+55)).astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(g); g=(l==1+st[1:,4].argmax()).astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); mo=cv2.dilate(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    t_=(c.min(2)>170)&(yy>y0-16)&(yy<y1)&(xx>x0-6)&(xx<x1+24); P_=np.argwhere(m|t_)[:,::-1].astype(np.int32); H=np.zeros(G.shape,np.uint8); cv2.fillConvexPoly(H,cv2.convexHull(P_),1); H=cv2.dilate(H,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))); sk=np.median(p[y1+10:y1+15,(x0+x1)//2-8:(x0+x1)//2+8,:3].reshape(-1,3),0); q=P_; return H.astype(np.float32),cv2.GaussianBlur(mo.astype(np.float32),(0,0),.6)[...,None],((q[:,0].min()+q[:,0].max())/2.,(y0+y1)/2.-1,float(q[:,0].max()-q[:,0].min())),sk
def lupa16(i,v):
    """the same drawing, his mouth with a letter's shape under his own moustache"""
    p=Z14.lupa(i).copy(); H,mo,(cx,cy,w_),sk=mouthmask(i); h=cv2.GaussianBlur(H,(0,0),1.)[...,None]; q=p[...,:3]*(1-h)+np.float32(sk)*h; e=type("E",(),{})(); e.q=q; lips16(e,cx,cy,w_*1.45,v,None,.10,px=True); a=p[...,3:]; p[...,:3]=(e.q*(1-mo)+p[...,:3]*mo)*np.where(a>.99,1.,0)+p[...,:3]*np.where(a>.99,0.,1.); return p
def lens(t):
    u=t-T["lens"]; v=vis("whose"); b0=R.bub; bu=lambda s,t_,a,z,*q:b0(s,t_,a,9 if z==1.36 else z,*q)
    def bent(s,lx,ly,k,*a):
        _l205(s,lx,ly,k,*a)
        if v: X,Y=s.X(lx+(169-K8.LENS[0])*k,ly+(141.5-K8.LENS[1])*k); lips16(s,lx+(169-K8.LENS[0])*k,ly+(133.-K8.LENS[1])*k,27*k,v,rgb_(np.median(s.q[int(Y)-3:int(Y)+3,int(X)-8:int(X)+8].reshape(-1,3),0)),.03,(.42,.17))
        return s
    def up(s,lx,ly,k,*a):
        n=at(LUP,u)[1]; x,y=lx-150*k,ly+232*k; z=.325; s.pt(lambda c:(c.save(),c.translate(x,y),c.scale(92*k,9*k),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.06,.12,.55),c.fill())); return s.st(lupa16(n,v or (0,1.,0)),z,500,655,x,y)
    F.lens205=bent if u<LUP[0][0] else up; R.bub=bu
    try: return R.lens(t)
    finally: F.lens205=_l205; R.bub=b0
# ---------- "Ask him.": hand from her face, both on her hips, out to him
def suz(t):
    f=int(round((t-1e-4)*30)); u=t-T["suz"]; m=0 if f<322 else 1 if f<324 else 2; k=.1125; v=vis("suzan"); x,y=CX[2]+10+((4.,1.6,.5)[f-324] if 324<=f<327 else 0),RY[1]+14; A=(CX[2]+80,RY[1]+17); dark=u>=.90+7/30. and False
    def g(s):
        if m<2:
            p=clean("suzan_04" if m==0 else "suzan_06"); ax=84 if m==0 else 69; s.st(p,.84,ax,0,*A); mx,my=(92,79) if m==0 else (71,75)
            if v: lips16(s,A[0]+(mx-ax)*.84,A[1]+my*.84,17*.84*1.1,v,M3.skinof(p,86,84,94,87) if m==0 else M3.skinof(p,66,79,74,81),0 if m==0 else -.3,(.60,.32))
        else:
            P=W4.pic("suzan_rodo"); W4.put(s,P,"s",k,0,0,x,y)
            if v: lips16(s,x+776*k,y+523*k,112*k*1.1,v,M3.skinof(P,740,560,800,572),.05,(.58,.30))
    s=F.room("F8/16%d%.1f%s"%(m,x,"" if v is None else "%.2f%.2f%.2f"%v),2,1,g,None); return M3.bub(s,u,.12,9,"Ask him.",400,M3.BY_,430,176,96,s.X(CX[2]+92,RY[1]+92) if m<2 else s.X(CX[2]+10+770*k,y+566*k),600,"t")
# ---------- "Not mine!": he lies, the wig jumps; he goes down behind the chair, comes up in alarm and runs out to the right
def cain(t):
    u=t-T["cain"]; f=fr(); JU=.44; j=u-JU; up=0. if u>.20 else 40*(1-M3.eo(u/.20)); dn={366:3,367:12,368:28,369:52}.get(f,0 if f<366 else 60); air=0<=j<.64; h=(1-((j-.23)/.23)**2)*14 if 0<=j<.46 else (1-((j-.55)/.09)**2)*3.5 if .46<=j<.64 else 0; v=vis("cain")
    bald,wig,wo=b.rgba(CG+"hug_bald.png").copy(),b.rgba(CG+"wig_front.png"),b.rgba(CG+"hug_wig_on.png").copy(); bald[1500:]=0; wo[1500:]=0; sk=M3.skinof(bald,640,1014,790,1024); lift_=4.5*min(1.,max(0.,now()-START["cain"])/.10) if f<366 else 4.5
    def g(s):
        F.yes_things(s); kk=.074; X,Y=CX[0]+86-M3.SHX,RY[1]+92+up+dn-lift_; s.st(bald if air else wo,kk,655,1160,X,Y); mx,my=X+(714-655)*kk,Y+(974-1160)*kk
        if v or u>.20: lips16(s,mx,my,21.5,v or (0,.8,0),sk,0,(.47,.26))
        frontz(s,0,1,CHAIR)
        if air: s.st(wig,kk,790,560,X+4-h*.55,RY[1]+46-lift_-h*1.22,-8*min(1,h/8))
        if 0<=j<.42: s.pt(lambda c:([(c.move_to(X+a,RY[1]+b0),c.line_to(X+a+d,RY[1]+b0+e)) for a,b0,d,e in ((-48,46,-9,4),(-52,32,-9,-2),(-46,18,-7,-6))],c.set_source_rgb(1,1,1),c.set_line_width(3),c.stroke()))
    s=F.room("G9/16%.2f%.1f%.1f%.1f%d%s"%(h,up,dn,lift_,0<=j<.42,"" if v is None else "%.2f%.2f%.2f"%v),0,1,g,None); A=("Not mine!",250,M3.BY_,580,190,112,s.X(CX[0]+86-M3.SHX,RY[1]+84),520,"t")
    if 367<=f<369:
        e=type("E",(),{})()
        def d(im): e.q=im; M3.say(e,*A); return e.q
        return out(s,BP.layer_of(d,1920,1080),f-367)
    return M3.bub(s,u,.28,1.20,*A) if f<367 else s
RUN16=((11,92,30),(11,94,8),(11,96,0),(11,99,1),(7,112,2),(7,124,0),(7,138,4),(7,153,0),(7,170,3),None)
def run(t):
    f=int(np.clip(fr()-370,0,9)); z=RUN16[f]
    def g(s):
        F.yes_things(s); K16=s.q.copy()
        if z: p=Z14.smooth("cain_%02d"%z[0]); s.st(p,.73/3,p.shape[1]/2,p.shape[0],CX[0]+z[1],b_(1)-9-(z[2] if z[0]==7 else -z[2]))
        if f<4: q=s.q; Y=int(s.X(0,b_(1)-12)[1]); q[Y:]=K16[Y:]                                                # below the chair's seat only the floor is seen
        frontz(s,0,1,CHAIR)
    return F.room("G9/r16%d"%f,0,1,g,None)
# ---------- the start of his fall: he tips over, the whole drawing, and then the falling one goes on turning
_reach=FN["reach"]; TIP16={410:2.,411:5.,412:10.,413:17.}; B16={414:-13.,415:-8.,416:-4.,417:-1.5}
def reach(t):
    f=int(round((t-1e-4)*30)); c0,z0=Z12.cain_,Z15.cain13
    Z12.cain_=lambda s,n,x,y,rot:c0(s,n,x,y+.25*TIP16.get(f,0),rot-TIP16.get(f,0)); Z15.cain13=lambda s,n,x,y,rot=0:z0(s,n,x,y,rot-B16.get(f,0))
    try: return _reach(t)
    finally: Z12.cain_,Z15.cain13=c0,z0
# ---------- the end: "We're open."; the chip; he takes his cards up again and goes on sorting them
def dadlips(s,x,y,w,o,skin,rot=0,cov=(.60,.17),teeth=True):
    v=vis("open"); return lips16(s,x,y,w,v,skin,rot,(.60,.30),px=not hasattr(s,"pt")) if v else s
N1.lips=dadlips
N1.ACT=tuple(q for q in N1.ACT if q[0]<3.8)+((3.60,4,"chip",3),(3.72,3,"chip",0),(3.79,2,"chip",0),(3.86,1,"",0),(4.00,2,"",0),(4.07,1,"",0),(4.17,2,"",0),(4.23,1,"",0))
FN.update(ask=ask,me=lambda t:ask(t,False),vale=vale,son=son,shot=shot,drop=drop,lens=lens,suz=suz,cain=cain,run=run,reach=reach); frame=F.frame
def shown(f): NOW.update(q=f,f=10**6); return frame(f)
NF=Z15.NF; SPK=[(int(math.floor(a*30)),int(math.ceil(z*30))+1) for a,z in SPEECH.values()]; speak=lambda f:any(a<=f<=z for a,z in SPK)
TOUCH=((32,40),(45,47),(76,85),(108,139),(160,170),(216,226),(318,330),(362,380),(408,420),(634,658))
# ---------- klubo televizorius: matosi visas Filipe veidas ir krepšys virš galvos, ne tik plaukai (Tomas, 01-02 15:54)
sys.modules["nm12_film"].WIDE12=((28,1221.,166.),(0,66,995))
ONES=lambda f:Z15.ONES(f) or any(a<=f<z for a,z in TOUCH); CUT16=[["ask",0],["vale",69],["son",108],["close1",138],["wide1",158],["pam",176],["drop1",204],["drop2",213],["close",229],["lens",258],["suz",306],["cain",333],["reach",380],["wide",467],["lion",485],["club",530]]
if __name__=="__main__" and A16:
    if A16[0].endswith(".png"):
        w=int(os.environ.get("SW","300")); nc=int(os.environ.get("NC","8")); L=[]
        for x in A16[1].split(","): a=cv2.resize(shown(int(x.strip("f"))),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%nc); cv2.imwrite(A16[0],np.vstack([np.hstack(L[i:i+nc]) for i in range(0,len(L),nc)]))
    elif A16[0]=="laikai":
        import json; z=[q[1] for q in CUT16[1:]]+[NF]; C_=R.CUTS()[:-1]+[NF]; json.dump([[n,round(a/30.,4),round(e/30.,4)] for (n,a),e in zip(CUT16,z)],open(A16[1],"w")); print(CUT16,C_,{k:(round(a,2),round(e,2)) for k,(a,e) in SPEECH.items()})
