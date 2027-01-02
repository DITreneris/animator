"""Not Mine, the four fixed places of doc/juosteles.md on top of ../v9/nm9_film.py; frame(f) is the whole film with the new times.
   . /tmp/cv/env.sh; python3 nm10_film.py SHEET.png t,t,t | python3 nm10_film.py juostos [1 2 3 4 5]   -> ../../juosteles/Not_Mine_N.png + Not_Mine.json (top: the film as it is, bottom: new)"""
import sys; A10=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s5/v9")
import nm9_film as Q; from nm9_film import *
_st,_pt,_cell=NB._st,NB._pt,K8._cell
T.update(son=3.68,shot=4.68,club=17.70,end=22.00); TS=F.TS=M3.TS=Q.TS=5.30; M3.SAY.update(son=T["son"]+.08,open=T["club"]+2.60)
HOLE=Q.HOLE=1443                                              # where the barrel points once the cloth is off it (8 degrees up); the magnifier later looks at the same place
for n_ in ("vale","open"): M3.W_[n_]=M3.sf.read("/home/claude/ag/heist/serijos/s5/v10/balsai/%s.wav"%n_)
# ---------- every bubble opens from the tip of its tail (bendri/burbulas_pop.py)
import burbulas_pop as BP
NOW=dict(q=0,f=0,last=-9,log={})
CUTS=lambda: [int(math.ceil(v*FPS-.01)) for v in T.values()]
def bub(s,t,a,z,*q,**k):
    if not a<=t<z: return s
    A=a+(NOW["q"]/FPS+1e-4-t); c0=max(c for c in CUTS() if c<=NOW["q"]); n=c0
    while n/FPS+1e-4<A-1e-9: n+=2
    NOW["last"]=n; NOW["log"][n]=q[0]; i=NOW["f"]-n
    if i>=4: return say(s,*q,**k)
    e=type("E",(),{})(); tip=q[6]
    def d(im): e.q=im; say(e,*q,**k); return e.q
    s.q=BP.on(s.q,BP.pop(BP.layer_of(d,1920,1080),tip,i)); return s
for m_ in (Q,M3,F): m_.bub=bub
# ---------- 1: click, dark, the line; only his eyes are left, they close
VL,VLEN=.64,.92
@b.once
def vale_eyes(half=False):
    """the whites and pupils of the very drawing that pressed the switch"""
    p=vale_sw().copy(); m=np.zeros(p.shape[:2],np.uint8)
    for x,y in ((217.5,112),(280.5,110.5)): cv2.ellipse(m,(int(x*8),int(y*8)),(int(16.2*8),int(14.6*8)),0,0,360,1,-1,cv2.LINE_8,3)
    m[:111]=0; m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.5)[...,None]; return p*m
@b.once
def vale_lids():
    """his blink: the shut lids of the same face on the same sheet (valeE, third row, last), in the place of his open eyes"""
    E=cv2.imread("/home/claude/ag/heist/ep4/src/valeE.jpg").astype(np.float32); p=vale_calm().copy(); a=E[518:1018,1030:1530]; c=E[1030:1530,1542:2042]; n_=a[95:150,232:268]; r=cv2.matchTemplate(c[70:175,200:300],n_,cv2.TM_SQDIFF); x,y=cv2.minMaxLoc(r)[2]; dx,dy=200+x-232,70+y-95
    m=np.zeros(p.shape[:2],np.uint8)
    for ex,ey in ((217.5,112.),(280.5,110.)): cv2.ellipse(m,(int(ex*8),int((ey+1)*8)),(24*8,21*8),0,0,360,1,-1,cv2.LINE_8,3)
    m[:, 234:264]=0; m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)[...,None]; src=cv2.warpAffine(c,np.float32([[1,0,-dx],[0,1,-dy]]),(500,500)); p[...,:3]=p[...,:3]*(1-m)+src*m*p[...,3:]; return p
def vale(t):
    u=t-T["vale"]; m=at([(0,0),(.12,1),(.32,5),(.39,2),(.54,3),(VL,4)],u)[1]; open_=u<VL+.53; VX_=CX[1]+74; VW_=206
    def room_(s):
        p=shift_eyes(vale_calm(),VE,*((0,0),(-6.5,5.5),(8.5,2.5))[m]) if m in (1,2) else vale_calm() if m==0 else vale_lids() if m==5 else vale_sw()
        s.st(p,.40,256,395,VX_-4,b_(2)-14); frontz(s,1,2,b.VDESK)
        if m<3 or m==5: K8.lightsw(s)
    def over(s): s.tint=(.80,.74,.70); s.st(vale_eyes(),.40,256,395,VX_-4,b_(2)-14); s.tint=None
    def mk(s): inroom(s,1,2,room_,tone=off if m==4 else None,over=over if m==4 and open_ else None); return s
    s=still("B/v10%d%d"%(m,open_),mk,CX[1]+WW/2-VW_/2,RY[2]-20,VW_)
    if m==3: sx,sy=CX[1]+156,b_(2)-69; s.pt(lambda c:([(c.move_to(sx+r0*np.cos(a),sy+r0*np.sin(a)),c.line_to(sx+r1*np.cos(a),sy+r1*np.sin(a))) for a,r0,r1 in ((-1.57,20,29),(-1.1,22,30),(-2.05,22,30))],c.set_source_rgb(1,1,1),c.set_line_width(3.4),c.stroke()))
    down=at([(0,0),(VL,8),(VL+.066,30),(VL+.133,64),(VL+.2,110)],u)[1]                            # he goes, his whole drawing sinks out of the picture
    if u<VL+.26: cellz(s,206,.80,62,70,CX[1]+34,b_(2)+(75 if m<2 else 73)+down,22)
    return bub(s,u,VL,9,"No comment.",300,190,580,176,92,s.X(VX_+15,b_(2)-95),640)
# ---------- 2: the cloth slips off, the finger is on the trigger; then the shot
CLOSE=TS-T["shot"]; SLIP=(15,17,19,20,21,22,23,24,24); CL_=(192,1300,184)
def must(s,name,n,keep=None): s.pt(lambda c:(c.save(),c.translate(MUX+2,1587),c.scale(77,8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.05,.06,.12,.55),c.fill())); p=key_cream(clip_frame(name,n),keep); fx,fy=(907.5,1036.) if name=="valo_pistoleta" else (618.5,1041.); return s.st(p,232/955.,fx,fy,MUX,1590)
@b.once
def flash_level():
    """the clip's own flash, turned to the barrel"""
    return flash()
TAIL=(22,23,24,24,24,25,26,27)
E16=((291.,149.,5.6,142,(280,140,303,158)),(323.,149.,5.6,142,(311,140,334,158))); E15=((287.,145.6,5.2,139,(275,138,297,151)),(318.6,142.4,5.2,138,(309,137,330,150)))
@b.once
def looks(n): p=whole5(n); return shift_eyes(p,E16 if n==16 else E15,4.,.5)          # his own pupils, towards the detective
LAUGH=1.08
def talk(t):
    def mk(s): glow(s); carin(s); return s
    s=still("A/tk",mk,*Q.TALK9); u=t-T["me"]
    if int(t/.24)%2==0: eyes(s)
    if t<LAUGH: seated(s,118,-1.6*(int(t/.20)%2))
    else:
        n=16 if u<.10 else 15; lk=(n==16 and t>=LAUGH+.13) or (n==15 and .36<=u<.72); keep=Q.whole5
        if lk: Q.whole5=looks
        try: onknees(s,n,"dry",0,bdy=(3. if t<LAUGH+.07 else -5 if 0<=u<.065 else 1.5 if .065<=u<.13 else 0))
        finally: Q.whole5=keep
    i=int(t*12)%62; F.mus(s,"valo_pistoleta",1+(i if i<32 else 62-i)); x,y,k_=LAMP; lampin(s,x,y,k_,"ON",(y-HOLE)/k_)
    bub(s,t,.12,T["me"],"Who stole the bag?",170,520,690,156,78,s.X(287,1412),790); return bub(s,t,T["me"]+.14,T["vale"],"Me.",52,560,250,160,96,s.X(93,1309),160)
def street(t):
    if t<T["vale"]: return talk(t)
    u=t-T["shot"]; f=int(round((t-TS)*30)); x,y,k_=LAMP
    if f<0:                                                     # close: what his hands do
        def mk(s): glow(s); carin(s); return s
        s=still("A/cl",mk,*CL_); must(s,"valo_pistoleta",SLIP[min(on2(u),len(SLIP)-1)]); lampin(s,x,y,k_,"ON",(y-HOLE)/k_); return s
    lit=f<2
    def mk(s):
        if lit: glow(s)
        carin(s)
        if not lit: s.q=dusk(s.q,NIGHT)
        return s
    s=still(("A2" if lit else "D")+"/st",mk,*Q.WIDE9)
    if not lit: s.tint=FIG
    if lit: seated(s,118)
    elif f<14: seated(s,507,Q.HOP[min(f//2,6)])
    else: seated(s,"k8",-2 if f<16 else 0)
    if not lit: s.tint=(.97,.95,.94)
    if lit: F.mus(s,"valo_pistoleta",24)
    else: F.mus(s,"issauna",TAIL[(f-2)//2] if (f-2)//2<len(TAIL) else 28,keep=20000)
    s.tint=None; lampin(s,x,y,k_,"ON_HIT" if lit else "OFF",(y-HOLE)/k_)
    if lit: s.st(flash(),.20,14,F.flash_mid(),MUX+89,1450,8)
    else: v=cl((f/30.-.03)/.42); s.pt(lambda c:(c.save(),c.translate(312+26*v,1424+188*v*v),c.scale(1,1-.5*(v>=1)),cloth(c,0,0,.35-1.6*(1-v),1.05),c.restore()))       # it falls from where his hand let it go
    return s
# ---------- 3: the cup is snatched down; what was in it is still in the air
PDN=((.07,46,4,-4),(.135,38,3,-1),(.27,86,0,2),(.34,86,0,0),(.40,89,0,0),(.47,92,0,0),(9,95,0,0)); JF=.135; CUP86=(455,590)
PE=((163.5,160.,11.6,148,(137,149,193,181)),(259.,160.,11.6,148,(232,149,289,181)))
_r=np.random.default_rng(4); THREAD=np.linspace(0,.105,150); LOOSE=[(-.005,-120,-26,2.7),(-.005,-70,26,2.2),(-.008,-190,8,1.9),(.030,-6,-46,1.9),(.055,22,26,2.2),(.085,30,-22,1.7),(.115,46,10,1.5)]
def thread(s,j,X,Y):
    """a thin stream: one thread out of the cup, thinner and thinner, that breaks into drops; each bit on its own parabola"""
    pos=lambda a,q,vx=0,vy=0:(X-(272+vx*-1)*a+1.6*math.sin(q*70+1)*min(1,a*14),Y-(112-vy)*a+760*a*a)
    th=[]
    for q in THREAD:
        a=j-q
        if a<0: continue
        cutq=max(0,math.sin(q*205+.6))**.6*3.6*cl((a-.05)*14); th.append((*pos(a,q),max(0,1.55-3*q+.55*math.sin(q*205+2.2)*cl(a*12)-cutq*.62)))
    dr=[(*pos(j-q,q,vx,vy),r) for q,vx,vy,r in LOOSE if j-q>.015]; lead=pos(j,0)
    def f(c):
        c.set_line_cap(1); c.set_line_join(1)
        for w in (1.45,0):
            c.set_source_rgb(*(INK if w else N.COFF))
            for (x0,y0,r0),(x1,y1,r1) in zip(th,th[1:]):
                if r0>.35 and r1>.35: c.move_to(x0,y0); c.line_to(x1,y1); c.set_line_width(r0+r1+2*w); c.stroke()
            for x,y,r in dr+([(*lead,3.3)] if th else []): c.new_path(); c.arc(x,y,r+w,0,7); c.fill()
        for x,y,r in dr+[(*lead,3.3)]:
            if r>1.8: c.new_path(); c.arc(x,y,r*.52,math.radians(195),math.radians(285)); c.set_source_rgb(*K8.SHINE); c.set_line_width(1.1); c.stroke()
    return s.pt(f)
def pamz(s,i,dx,dy,look_):
    p=M3.pamf(i); p=shift_eyes(p,PE,-10,1.5) if look_ else p; st_rot(s,p,KP_*2,(0,0),PXL+dx,PYT+dy,0); return frontz(s,0,0,b.DESK)
def pam(t):
    u=t-T["pam"]; j=u-PBANG; look_=False
    if u<.30: i,dx,dy=24,0,0
    elif u<PBANG: i,dx,dy=PUP[min(on2(u-.30),4)],0,0
    else: i,dx,dy=next(q for q in PDN if j<q[0])[1:]; look_=i==95 and .47<=j<.58                      # it is gone; she looks where it went, and back
    def mk(s):
        def f(s):
            pamz(s,i,dx,dy,look_)
            if i==24: K8.coffee_in(s); K8.steam(s)
        return inroom(s,0,0,f)
    s=still(("P0" if j<0 else "E")+"/p10%d,%d,%d,%d"%(i,dx,dy,look_),mk,K8.PX0,K8.PY0,K8.PW)
    if JF<=j<.66: keep=s.q.copy(); X,Y=K8.cupxy(*CUP86); thread(s,j-JF+.03,X,Y+1); g1=glassmask(s,0,0); s.q=keep*(1-g1)+s.q*g1
    return s
PBANG=Q.PBANG; PUP=Q.PUP
# ---------- 4: the top chip, squeezed by the cards he laid on it, slides off; he looks down at it
WARP=.14; CH=3.50;                                          # the look at the television is .14 s shorter; the line then starts at 20.16
CHIP=((0,690,1497,0),(.066,676,1496,-6),(.133,652,1501,-17),(.20,624,1524,-34),(.267,604,1566,-16),(.333,598,1588,0),(.40,594,1578,7),(.467,590,1588,0))
def chip_(c,x,y,a,sq=1.):
    """one blue chip of the painted stack, lying: the same size, colours and ink"""
    c.save(); c.translate(x,y); c.rotate(math.radians(a)); rx,ry,h=37,13.5*sq,12; E=lambda dy,k=1.:(c.save(),c.translate(0,dy),c.scale(rx*k,ry*k),c.arc(0,0,1,0,7),c.restore())
    c.new_path(); c.save(); c.scale(rx,ry); c.arc(0,0,1,math.pi,0); c.restore(); c.line_to(rx,h); c.save(); c.translate(0,h); c.scale(rx,ry); c.arc(0,0,1,0,math.pi); c.restore(); c.close_path(); fill(c,(.17,.25,.49),7)
    for q0,q1 in ((.30,.44),(.56,.70),(.05,.13),(.87,.95)):
        c.new_path(); P=[(rx*math.cos(math.pi*q),ry*math.sin(math.pi*q)) for q in np.linspace(q0,q1,8)]; [c.line_to(*p) for p in P]; [c.line_to(x_,y_+h) for x_,y_ in P[::-1]]; c.close_path(); c.set_source_rgb(.80,.84,.91); c.fill()
    c.new_path(); E(0); fill(c,(.24,.36,.66),4)
    for q in range(6): c.new_path(); P=[(rx*k*math.cos(w),ry*k*math.sin(w)) for k,w in [(.94,q*1.047+.35+d) for d in (-.16,0,.16)]+[(.70,q*1.047+.35+d) for d in (.16,0,-.16)]]; [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgb(.90,.92,.95); c.fill()
    c.new_path(); E(0,.62); c.set_source_rgb(.13,.18,.36); c.set_line_width(2.2); c.stroke(); c.restore()
DROPC=13                                                       # a chip's height: the cards sink by it
def lower_stack(im):
    """the painted stack with its top chip gone: its own top moved down by one chip, the felt beside it above"""
    x0,x1,y0,y1=644,736,1476,1520; src=im.copy(); yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]].astype(np.float32); cap=((xx-690)/42)**2+((yy-1497)/18.5)**2<=1
    col=src[y0:1512,742:752].mean(1,keepdims=True); z=slice(y0,1512),slice(x0,x1); m=(cap[z]|((np.abs(xx[z]-690)<42)&(yy[z]>=1497))); im[z]=np.where(m[...,None],col,src[z]); Y,X=np.where(cap); im[Y+DROPC,X]=src[Y,X]; return im
DEYE=((273,171,9.6,172,(250,170,298,192)),(340,171,9.6,172,(318,170,366,192)))
def end_room(state):
    """state: on | off (the chip has left the stack) | eyes (he looks down at it)"""
    import club_kit as K_
    D=470; im=K_.room("sign_wall",.66,at=(560,1130)); im=np.vstack([im[D:],np.repeat(im[-1:],D,0)]); im=K_.sign(im,540,407,1.42,0); im=plaque(im,300,650,102); p=_cell("dad16",4); x0,y0,x1,y1=b.box(p); p=shift_eyes(p,DEYE,-5.,6.) if state=="eyes" else p; im=_st(im,p,1.50,(x0+x1)/2,y1,752,1496-RAISE,z=1)
    im=K_.table(im,"front",.86); im=lower_stack(im) if state!="on" else im; g_,c_=K_.surf(); K_.card(c_,912,1560,.42,1.42,"b"); im=K_.over(im,g_); return N.tvset(im,tvp(),30,840,540,566)
def club(t):
    u=t-T["club"]
    if u<CH-.07: return Q.club(t if u<1.66 else t+WARP)
    v=u-CH; e=u>=CH+.40; st="on" if v<0 else "eyes" if e else "off"; s=on(BG(("end",st),lambda:end_room(st)),0,0,1080)
    if int(round((u+WARP)*30))%30>=18: s.q=_pt(s.q,lambda c:(c.arc(30+26+39,840+26+38,7.6,0,7),c.set_source_rgb(.88,.12,.14),c.fill()),1)
    if v>=0:
        _,x,y,a=at(CHIP,v)[0:4]; h=max(0,1588-y)/90.
        s.q=_pt(s.q,lambda c:(c.save(),c.translate(x+5,1603),c.scale(40*(1-.35*h),11*(1-.35*h)),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.03,.10,.07,.50*(1-.6*h)),c.fill()) if v>=.13 else None,1); s.q=_pt(s.q,lambda c:chip_(c,x,y,a,1+.35*(abs(a)>25)),1)
    dy=0 if v<0 else 5 if v<.066 else DROPC; s.q=_pt(s.q,lambda c:[K8.cardb(c,x,y+dy,a) for x,y,a in K8.KEEPC],1); return s
# ---------- 5: "Whose is this?": he sits calm, and then he does not know either
KG=.172; SD.POZOS["guzteli"]=(KG,310,757); BAGP["guzteli"]=BAGP[113]
def lens(t):
    u=t-T["lens"]; shrug=u>=.66; s=still("F/l9",night,-107,1090,336); rag(s); s.tint=FIG; dy=at([(0,0),(.59,1.6),(.66,-3.5),(.726,-1.5),(.79,0)],u)[1]; f=(lambda s:shrugs(s,dy)) if shrug else (lambda s:seated(s,113,dy)); f(s)
    x,y=BAGP[113]; bagk(s,"lift",x,y,f,CURL); a=eo((u-.10)/.26); nod=-1.5*math.sin(math.pi*cl((u-.86)/.3)); F.lens205(s,x-.5-22*(1-a),y-13.4-6*(1-a)+nod,.54); s.tint=None
    return bub(s,u,.14,1.36,"Whose is this?",44,250,520,166,76,s.X(23,1376),170)
def shrugs(s,dy=0):
    """Tomas's drawing (nauji/filipe_guzteli.png), whole, on the same seat, his head as big as in 113; he already looks at the detective"""
    k,px,py,x,y,_=vieta9("guzteli",dy); z=min(1.,k*s.k*1.02); P=cv2.resize(pic("filipe_guzteli"),None,fx=z,fy=z,interpolation=cv2.INTER_AREA); t_=s.tint; crease(s); s.tint=None; S_=SD.seselis(P,"guzteli",z); [s.st(S_,k/z,px*z,py*z,x,y) for _ in (0,1)]; s.tint=tuple(np.float32(t_ or (1,1,1))*np.float32(GMATCH)); s.st(P,k/z,px*z,py*z,x,y); s.tint=t_; return s
GMATCH=(.838,.824,.827)                                             # the new drawing's suit to the calm one's, measured on the picture
FN.update(ask=street,me=street,vale=vale,shot=street,pam=pam,club=club,lens=lens); frame=F.frame
def shown(f): NOW.update(q=f,f=10**6); return frame(f)
# ---------- the strips
OUTD="/home/claude/ag/heist/serijos/juosteles/"; FILM="/home/claude/ag/heist/serijos/siusti/Not_Mine_juodrastis.mp4"
PL={1:dict(old=[2.90,3.00,3.13,3.27,3.47,3.67,3.87,3.97],new=[2.90,2.97,3.04,3.11,3.18,3.38,3.58,3.64],a=(2.9,4.0),len=.78,what="switch, dark at once, the line; the detective sinks out; only Vale's eyes are left, then they close. Dark .64 s instead of .85 s"),
    2:dict(old=[4.98,5.05,5.11,5.18,5.25,5.32,5.38,5.45,5.52,5.72],new=[4.69,4.89,4.96,5.02,5.16,5.28,5.34,5.41,5.47,5.74],a=(4.98,6.06),len=1.38,what="close first: the cloth slips off the muzzle, bare barrel, finger on the trigger; then flash, dark, cap, he looks at the lamp"),
    3:dict(old=[6.93,7.00,7.06,7.13,7.20,7.26,7.33,7.40,7.47,7.60],new=[6.93,7.00,7.07,7.13,7.20,7.27,7.33,7.40,7.46,7.60],a=(6.9,7.6),len=.70,what="the cup is snatched down from her lips, a thin stream leaps out of its open rim and breaks into drops; she looks after it, same face"),
    4:dict(old=[20.30,20.50,20.70,20.90,21.10,21.30,21.50,21.60,21.70,21.76],new=[20.50,21.13,21.20,21.27,21.34,21.40,21.47,21.54,21.61,21.97],a=(19.36,21.77),len=2.64,what="his look at the television .14 s shorter, the line at 20.16; after the line the top chip, squeezed by the cards, slides off the stack and lands; his eyes go down to it, hold .4 s; the film ends at 22.0"),
    5:dict(old=[9.66,9.90,10.08,10.14,10.20,10.27,10.50,10.90],new=[9.66,9.90,10.15,10.22,10.29,10.36,10.60,10.90],a=(9.56,10.94),len=1.38,what="he sits calm, the bag on his lap; the question; a small dip, then the shrug (new drawing), hold, eyes on the detective")}
def strips(which):
    import json
    from PIL import Image,ImageDraw,ImageFont
    fo=lambda z,b_=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b_ else ""),z); c=cv2.VideoCapture(FILM); fr=[]
    for n,d in PL.items():
        if n not in which: continue
        w,h=300,533; nc=max(len(d["old"]),len(d["new"])); S=Image.new("RGB",(90+nc*(w+8),2*(h+38)+8),"white"); g=ImageDraw.Draw(S)
        for r,(k,L) in enumerate((("OLD",d["old"]),("NEW",d["new"]))):
            y=8+r*(h+38); g.text((8,y+h//2),k,font=fo(26),fill=(190,30,38) if r else (90,90,90))
            for i,t in enumerate(L):
                if r==0: c.set(cv2.CAP_PROP_POS_FRAMES,min(652,int(round(t*30)))); q=c.read()[1]
                else: q=shown(int(round(t*FPS)))
                q=cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA); x=90+i*(w+8); S.paste(Image.fromarray(q[...,::-1]),(x,y)); g.text((x+4,y+h+3),"%.2f"%t,font=fo(22,False),fill=(30,26,28))
        S.save(OUTD+"Not_Mine_%d.png"%n); print(n,S.size,flush=True)
    json.dump([dict(n=n,old_start=d["a"][0],old_end=d["a"][1],new_len=d["len"],what=d["what"]) for n,d in PL.items()],open(OUTD+"Not_Mine.json","w"),indent=1)
if __name__=="__main__":
    if A10[0].endswith(".mkv"):
        import resource,time,json
        a,z=(int(x) for x in A10[1].split("-")); oh=OWD*16//9; t0=time.time(); C_=CUTS(); O1=(int(T["drop"]*30),int((T["drop"]+.52)*30)); last=None
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(OWD,oh),"-r","30","-i","-","-c:v","ffv1",A10[0]],stdin=subprocess.PIPE)
        for f in range(a,z):
            c0=max(c for c in C_ if c<=f); q=f if O1[0]<=f<O1[1] else c0+(f-c0)//2*2; NOW.update(q=q,f=f)
            if last is None or last[0]!=q or 0<=f-NOW["last"]<5: last=(q,cv2.resize(frame(q),(OWD,oh),interpolation=cv2.INTER_AREA).tobytes())
            p.stdin.write(last[1])
        p.stdin.close(); p.wait(); json.dump(NOW["log"],open(A10[0][:-3]+"json","w")); print(a,z,"%.0f s"%(time.time()-t0),"%.2f GB"%(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
    elif A10[0]=="juostos": strips([int(v) for v in A10[1:]] or [1,2,3,4,5])
    else:
        w=int(os.environ.get("SW","300")); nc=int(os.environ.get("NC","8")); L=[]
        for x in A10[1].split(","): a=cv2.resize(shown(int(round(float(x)*FPS))),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(a,x,(6,w*16//9-7),0,.6,(0,255,255),2); L.append(a)
        L+=[L[0]*0]*(-len(L)%nc); cv2.imwrite(A10[0],np.vstack([np.hstack(L[i:i+nc]) for i in range(0,len(L),nc)]))
