"""Not Mine (money heist 5), revised scenes as stills, after the gates and two cold viewers of 2 Jan 2027.   . /tmp/cv/env.sh; python3 nm8_kadrai.py NAME ... | lapas
   -> st/NAME.png, ../../perziura_v5/Not_Mine_perziura.png.   Built on ../v7/nm3_film.py; the seat is ../../perziura_v5/sedi.py"""
import sys; ME10="/home/claude/ag/heist/serijos/s5/v8/"; A8=sys.argv[1:]; sys.argv=["x"]
sys.path[:0]=["/home/claude/ag/heist/serijos/s5/v7","/home/claude/ag/heist/serijos/perziura_v5"]
from nm3_film import *; import nm3_film as M3, nm_film as F, sedi as SD
_st,_pt,_cell=NB._st,NB._pt,M3._cell
# ---------- the seat: on the front wing, in the dent
SD.POZOS[15]=(.395,300,356); SD.POZOS[16]=(.395,300,356)
def seated(s,n,dy=0,dim=1.,rot=0):
    k,px,py,x,y,_=SD.vieta(n,dy); t=s.tint
    if n in (15,16): P,z=whole5(n),1; P=P*np.float32((dim,dim,dim,1))
    elif isinstance(n,str): P,z=pic("filipe_"+n),1
    else: z=int(np.clip(np.ceil(k*s.k),2,5)); P=inked(n,z)
    s.tint=None; s.st(SD.seselis(P,n,z),k/z,px*z,py*z,x,y,rot); s.tint=t; return s.st(P,k/z,px*z,py*z,x,y,rot)
BAGP_={113:(153,1397),506:(151,1395),502:(153,1397),15:(154,1396)}
def onknees(s,n,state,dy=0,peel=None,dim=1.,rot=0): f=lambda s:seated(s,n,dy,dim,rot); f(s); x,y=BAGP_[n]; return bagk(s,state,x,y+dy,f,peel)
def lifted8(s,rot=0,state="lift",peel=None,face=None):
    """the bag over his head; rot: the whole drawing leans about the place he sits on"""
    P,_=liftpic(state,peel); P=face(P) if face else P; k,px,py,x,y,_=SD.vieta("kelia"); t=s.tint; s.tint=None; s.st(SD.seselis(P,"kelia"),k,px,py,x,y,rot); s.tint=t; return st_rot(s,P,k,(px,py),x,y,rot)
CURL=.16                                                      # from the splash on the sticker's upper edge stays curled
def moonst(s): return still
_bag=D2.bag
def bag_(k=1,state="dry",peel=None):
    """while only the edge is curled the lion is not to be seen yet: wet cloth under it"""
    if peel!=CURL: return _bag(k,state,peel)
    g0=D2.G["lion_mark"]; D2.G["lion_mark"]=lambda *a,**q:None
    try: return _bag(k,state,peel)
    finally: D2.G["lion_mark"]=g0
D2.bag=bag_
def night(s): carin(s); s.q=dusk(s.q,NIGHT); return s
# ---------- 1, 2
def talk(wave_):
    s=Shot(plate_("A"),*M3.TALK); glow(s); carin(s); eyes(s)
    if wave_: onknees(s,15,"dry")
    else: seated(s,118)
    mus(s,"valo_pistoleta",7 if wave_ else 1); lampin(s,*LAMP,"ON")
    return (say(s,"Me.",60,560,250,160,96,s.X(139,1305),170) if wave_ else say(s,"Who stole the bag?",170,520,690,156,78,s.X(287,1412),790)).out()
# ---------- 3: Vale sees him look up
VX,VW=CX[1]+74,206
def vale8(m):
    def room_(s):
        p=key_cream(cv2.imread("/home/claude/ag/heist/ep4/src/valeE.jpg").astype(np.float32)[6:506,518:1018],low=10.,hole=700) if m==0 else vale_sw(); s.st(p,.40,256,395,VX-(4 if m else 0),b_(2)-14); frontz(s,1,2,b.VDESK)
        if m==0: lightsw(s)
    im=plate_("B"); s=Shot(im,CX[1]+WW/2-VW/2,RY[2]-20,VW); inroom(s,1,2,room_,tone=off if m==2 else None)
    if m==1: sx,sy=CX[1]+156,b_(2)-69; s.pt(lambda c:([(c.move_to(sx+r0*np.cos(a),sy+r0*np.sin(a)),c.line_to(sx+r1*np.cos(a),sy+r1*np.sin(a))) for a,r0,r1 in ((-1.57,20,29),(-1.1,22,30),(-2.05,22,30))],c.set_source_rgb(1,1,1),c.set_line_width(3.4),c.stroke()))
    if m<2:                                                  # Mr. Mustard near us, his head back: only the frame's edge cuts him
        k=.80; cellz(s,206,k,62,70,CX[1]+96,b_(2)+72 if m==0 else b_(2)+75,24)
    if m==2: say(s,"No comment.",250,190,580,176,92,s.X(VX,b_(2)-92),540)
    return s.out()
def lightsw(s):
    """the same switch, no hand on it yet"""
    x0,y0,x1,y1=VX-4+(412-256)*.40,b_(2)-14+(222-395)*.40,VX-4+(482-256)*.40,b_(2)-14+(312-395)*.40; cx,cy=(x0+x1)/2,(y0+y1)/2
    return s.pt(lambda c:(c.rectangle(x0,y0,x1-x0,y1-y0),fill(c,(.66,.66,.67),2.2),[(c.arc(x,y,1.5,0,7),c.set_source_rgb(.36,.36,.38),c.fill()) for x in (x0+4,x1-4) for y in (y0+4,y1-4)],c.arc(cx,cy,8.4,0,7),fill(c,(.80,.80,.80),2.),c.arc(cx,cy,5.2,0,7),fill(c,(.97,.97,.95),1.4)))
# ---------- 5: the shot in the street, from the new seat
def shot8(f):
    hit=f>=0; lit=f<2; s=Shot(plate_("A2" if lit else "D"),*M3.WIDE)
    if lit: glow(s)
    carin(s)
    if not lit: s.q=dusk(s.q,NIGHT); s.tint=FIG
    if f<2: seated(s,118)
    elif f<14: seated(s,507,-9 if f<8 else -3)
    else: seated(s,"k8")
    s.tint=None if lit else (.97,.95,.94)
    if f<2: mus(s,"valo_pistoleta",1)
    else: mus(s,"issauna",(M3.F.RECOIL+M3.F.AWAY)[min((f-2)//2,19)],keep=20000)
    s.tint=None; x,y,k=LAMP; lampin(s,x,y,k,"ON_HIT" if lit else "OFF",(y-HOLE)/k)
    if f<8: W4.hitz(s,x,y,k)
    if f<2: s.st(flash(),.20,14,F.flash_mid(),MUX+89,1459)
    if f>=2: v=cl((f/30.-.05)/.38); s.pt(lambda c:(c.save(),c.translate(312+26*v,1458+154*v*v),c.scale(1,1-.5*(v>=1)),cloth(c,0,0,.35-1.6*(1-v),1.05),c.restore()))
    return s.out()
# ---------- 6: close on Pam
PW,PX0,PY0=152,CX[0]+4,178; GOLD_=(.87,.67,.26)
def cupxy(x,y): return PXL+x*KP_,PYT+y*KP_
def coffee_in(s):
    X,Y=cupxy(473,733); return s.pt(lambda c:(c.save(),c.translate(X,Y),c.scale(70*KP_,10.5*KP_),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(*N.COFF),c.fill()))
def steam(s):
    X,Y=cupxy(473,700)
    def f(c):
        for d in (-4.5,1,6): c.move_to(X+d,Y); c.curve_to(X+d-4,Y-5,X+d+4,Y-10,X+d,Y-15); c.set_source_rgba(1,1,1,.8); c.set_line_width(1.5); c.set_line_cap(1); c.stroke()
    return s.pt(f)
def bang(s):
    """the shot, seen from up here: one flat warm light from below and three rings that come up from the street"""
    x0,y0=s.X(PX0,0)[0],s.X(0,PYT+430*KP_)[1]; m=M._paint(np.zeros((1920,1080,3),np.float32),lambda c:(c.move_to(0,1920),c.line_to(0,y0+120),c.line_to(300,y0),c.line_to(880,y0),c.line_to(1080,y0+80),c.line_to(1080,1920),c.close_path(),c.set_source_rgb(1,1,1),c.fill()),1)[...,:1]/255; s.q=s.q*(1+np.float32((-.14,.16,.26))*m)+np.float32((0,16,30))*m; X=PX0+PW*.5
    return s.pt(lambda c:[(c.new_path(),c.arc(X,b_(0)+66,r,-math.pi*.74,-math.pi*.26),c.set_source_rgb(1,.93,.62),c.set_line_width(w),c.set_line_cap(1),c.stroke()) for r,w in ((22,4.4),(33,3.6),(44,2.8))])
SPRAY=((193,43,6.2),(165,31,4.6),(216,24,3.4))
def coffeeout(s):
    """it jumps off the rim as a fan: every lump still hangs on the cup by its tail; loose round drops ahead"""
    X,Y=cupxy(362,502)
    def tear(c,a,l,r):
        c.save(); c.translate(X,Y); c.rotate(math.radians(-a)); c.new_path(); c.move_to(-3,-3.); c.curve_to(l*.45,-1.5,l*.70,-r*.9,l,-r); c.arc(l,0,r,-math.pi/2,math.pi/2); c.curve_to(l*.70,r*.9,l*.45,1.5,-3,3.); c.close_path(); c.restore()
    def f(c):
        c.set_line_join(1)
        for w in (1,0):
            for q in SPRAY:
                tear(c,*q); c.set_source_rgb(*(INK if w else N.COFF))
                if w: c.set_line_width(4.2); c.stroke()
                else: c.fill()
        for a,l,r in SPRAY[:4]: q=math.radians(a); x,y=X+l*math.cos(q),Y-l*math.sin(q); c.new_path(); c.arc(x,y,r*.55,math.radians(190),math.radians(290)); c.set_source_rgb(*SHINE); c.set_line_width(1.8); c.set_line_cap(1); c.stroke()
        for a,l,r in ((179,53,4.),(160,46,3.2),(203,58,2.8),(146,37,2.4),(222,37,2.8),(170,62,2.2),(150,56,1.9),(212,48,1.9)): q=math.radians(a); c.new_path(); c.arc(X+l*math.cos(q),Y-l*math.sin(q),r,0,7); c.set_source_rgb(*N.COFF); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.9); c.stroke()
    return s.pt(f)
SHINE=(.62,.40,.24)
def pam8(m):
    i,dx,dy={"full":(24,0,0),"lips":(46,0,0),"bang":(46,0,-4),"out":(38,3,-2),"empty":(95,0,0)}[m]
    s=Shot(plate_("E" if m in("out","empty") else "P0"),PX0,PY0,PW)
    def f(s):
        herself(s,i,dx,dy)
        if m=="full": coffee_in(s); steam(s)
    inroom(s,0,0,f)
    if m=="out":
        keep=s.q.copy(); coffeeout(s); g1=glassmask(s,0,0); s.q=keep*(1-g1)+s.q*g1
    if m=="bang": bang(s)
    return s.out()
# ---------- the drop: one size on the phone in every picture
def onedrop(s,x,y,px=27,rot=0): r=px/s.k; return s.pt(lambda c:(drop(c,x,y,r,rot,2.),c.save(),c.translate(x,y),c.rotate(rot),c.move_to(-r*.40,-r*.9),c.curve_to(-r*.62,-r*.3,-r*.66,r*.2,-r*.42,r*.62),c.restore(),c.set_source_rgb(*N.COFH),c.set_line_width(2.3),c.stroke()))
def smalld(s,L): return s.pt(lambda c:[drop(c,x,y,r/s.k,q,1.6) for x,y,r,q in L])
HIT8=(153,1386)
def drop8(m):
    if m=="win":
        s=Shot(plate_("E"),84,160,322); inroom(s,0,0,lambda s:herself(s,95)); onedrop(s,112,420); return smalld(s,[(122,392,11,.1),(104,380,9,0),(118,350,10,.2),(130,325,8,.4)]).out()
    s=Shot(plate_("E"),44,1168,218); night(s); s.tint=FIG
    if m=="above": onknees(s,113,"dry"); s.tint=None; onedrop(s,149,1345); return smalld(s,[(140,1262,11,0),(152,1215,9,0)]).out()
    onknees(s,502,"wet",2.5); s.tint=None; x,y=HIT8
    return s.pt(lambda c:[drop(c,x+a*d,y-4+e*d,r/s.k,np.arctan2(a,-e)+np.pi,1.5) for a,e,d,r in ((-.95,-.45,30,14),(-.6,-.9,31,11),(.55,-.95,30,12),(.95,-.5,31,14),(-1.,.1,37,10),(1.,.12,37,10))]).out()
def bagclose(peel):
    """the cause, close: the coffee runs over the sticker and its upper edge lets go"""
    s=Shot(plate_("H"),153-41,1318,82,sharp=False); s.q=cv2.GaussianBlur(s.q,(0,0),9)
    for n in ("back","dent"): s.st(N.sub(carp(n),300,440,700,1030),.40,958-300,1010-440,X0,Y0)
    s.q=dusk(s.q,(.74,.68,.66)); s.tint=(.97,.95,.94); f=lambda s:seated(s,113); f(s); bagk(s,"lift" if peel else "wet",153,1397,f,peel); s.tint=None; return s.out()
# ---------- 7
def lens8(n,rot=0):
    s=Shot(plate_("F"),-62,1090,336); night(s); rag(s); s.tint=FIG; onknees(s,n,"lift",0,CURL,DIM15 if n==15 else 1.,rot); x,y=BAGP_[n]; F.lens205(s,x-.5,y-13.4,.54); s.tint=None; return say(s,"Whose is this?",44,250,520,166,76,s.X(68,1376),170).out()
DIM15=.86
# ---------- 10
def out8(s,n,fx,th,cut=None):
    """Cain out of the dentist's side window: his hips are behind the corner of the house; nothing of his legs"""
    f_,k,a=CAP_[n]; z0=s.q.copy(); y=SL(4)+3; s.tint=(.98,.95,.93); st_rot(s,pic(f_),k,a,fx,y,th); s.tint=None; A=s.q; X=lambda v:int(np.clip(s.X(v,0)[0],0,1080)); Y=lambda v:int(np.clip(s.X(0,v)[1],0,1920)); cut=cut or CORNER; A[:,X(cut):]=z0[:,X(cut):]; A[Y(SL(4)+3.5):,X(fx-34):]=z0[Y(SL(4)+3.5):,X(fx-34):]; s.q=A; return s
CORNER=213
def reach8(n,fx,th,rot):
    s=Shot(plate_("R4"),-22,1028,318); street0(s); s.tint=MOON; lifted8(s,rot,"lift",CURL); s.tint=None; return out8(s,n,fx,th).out()
def hole8():
    s=Shot(plate_("R4d"),18,962,408); street0(s); rag(s); s.tint=MOON; lifted8(s,22,"lift",CURL); s.tint=None; out8(s,"s15",184,-41); x,y,k=LAMP; s.tint=(.95,.92,.90); lampin(s,x,y,k,"OFF",(y-HOLE)/k); s.tint=MOON; F.lens205(s,x-1,HOLE,.60,1.9); s.tint=None; return s.out()
def run8(j,x):
    s=Shot(plate_({2:"R2",3:"R3",4:"R4"}[j]),-28,626,440); street0(s)
    if j<4: keep=s.q.copy(); m=glassmask(s,0,j); s.tint=(.94,.94,.94); p=clean("cain_07"); s.st(p,.745,p.shape[1]/2,p.shape[0],CX[0]+x,b_(j)-9,4); s.tint=None; s.q=keep*(1-m)+s.q*m
    s.tint=MOON; lifted8(s,8 if j==4 else 0,"lift",CURL); s.tint=None
    if j==4: out8(s,"A",206,-50)
    return s.out()
# ---------- 11: his eyes go after the sticker
EYES=(((344,750),(350,738),(362,726),(378,719),(390,722),(397,737),(398,746),(392,757),(352,757)),((453,741),(458,725),(468,714),(480,714),(489,723),(493,736),(490,747),(478,750),(456,748)))
IRIS=((380.5,737,14.5,17),(474.5,730,13.5,16)); PADF=0
def look(dx,dy):
    """the same drawing; only its own two irises are moved inside the whites of its eyes"""
    def f(P):
        P=P.copy(); src=P[...,:3].copy()
        for E,(ix,iy,rx,ry) in zip(EYES,IRIS):
            m=np.zeros(P.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(x*8,y*8+PADF*8) for x,y in E])],1,cv2.LINE_8,3); m=cv2.erode(m,np.ones((3,3),np.uint8)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),.7)[...,None]
            w=np.full_like(src,250.); e=cv2.ellipse(np.zeros(P.shape[:2],np.float32),((ix,iy+PADF),(2*rx,2*ry),8),1,-1,cv2.LINE_AA); T_=np.float32([[1,0,dx],[0,1,dy]]); sz=(P.shape[1],P.shape[0]); i2=cv2.warpAffine(src,T_,sz); e2=cv2.warpAffine(e,T_,sz)[...,None]; P[...,:3]=src*(1-m)+(w*(1-e2)+i2*e2)*m
        return P
    return f
LV8=(155-54,1196.,110.)
def live8(state,peel=None,fall=None,eyes_=None,at_=None,ui=True):
    s=Shot(plate_("R0"),*(at_ or LV8),sharp=False); s.q=cv2.GaussianBlur(s.q,(0,0),11); [s.st(N.sub(carp(n),300,440,700,1030),.40,958-300,1010-440,X0,Y0) for n in ("back","dent")]; s.q=dusk(s.q,(.74,.68,.66)); s.tint=(.99,.97,.96); lifted8(s,0,state,peel,look(*eyes_) if eyes_ else None)
    if fall: _,(bx,by,z)=liftpic("gone",None); k,px,py,x,y,_=SD.vieta("kelia"); P=D2.sticker(z*k*s.k,wet=True); s.st(P,1/s.k,P.shape[1]/2,P.shape[0]/2,x+(bx-px)*k+fall[0],y+(by-py)*k+fall[1],fall[2])
    s.tint=None
    if ui: live(s)
    return s.out()
# ---------- 12: the cards
@b.once
def side_nochair():
    """he looks to his television; the chair's back, which no other picture of him has, is left out"""
    p=F.side_dad().copy(); c=p[...,:3]/np.maximum(p[...,3:],.02); h,w=p.shape[:2]; x0=int(w/2+145); m=np.zeros((h,w),np.uint8); m[330:,x0:]=((np.ptp(c,axis=2)<34)&(c.max(2)>70))[330:,x0:]; m=cv2.dilate(m,el(7)); red=(c[...,2]>c[...,1]+45)&(c[...,2]>70); p[(m>0)&~red]=0
    n,l,s_,_=cv2.connectedComponentsWithStats((p[...,3]>.3).astype(np.uint8)); p[l!=1+s_[1:,4].argmax()]=0; return p
RAISE=84                                                      # he sits a little higher, so that the hand with the cards is seen over the table's rim
def cardb(c,x,y,a):
    """the back of the cards he holds"""
    c.save(); c.translate(x,y); c.rotate(a); c.scale(1.18,1.18); c.rectangle(-22,-30,44,60); fill(c,(.97,.94,.90),4); c.rectangle(-16,-24,32,48); c.set_source_rgb(.86,.42,.42); c.fill(); c.rectangle(-16,-24,32,48); c.save(); c.clip(); c.set_source_rgb(.97,.80,.77); c.set_line_width(2)
    for d in range(-60,61,9): c.move_to(d,-30); c.line_to(d+60,30); c.move_to(d,-30); c.line_to(d-60,30)
    c.stroke(); c.restore(); c.restore()
def dad8(card,cards=(),deg=180,near=0,line=None):
    sys.path.insert(0,"/home/claude/ag/heist/club"); import club_kit as K_
    TX,TY,TW,TH=30,840,540,566; D=470; im=K_.room("sign_wall",.66,at=(560,1130)); im=np.vstack([im[D:],np.repeat(im[-1:],D,0)]); im=K_.sign(im,540,407,1.42,deg); im=plaque(im,300,650,102)
    if card=="side": p=side_nochair(); ys=np.where(p[...,3].max(1)>.5)[0][0]; im=_st(im,p,1.,p.shape[1]/2,ys,800,812-RAISE,z=1)
    else: p=_cell("dad16",card); x0,y0,x1,y1=b.box(p); im=_st(im,p,1.50,(x0+x1)/2,y1,752,1496-RAISE,z=1)
    im=K_.table(im,"front",.86); g_,c_=K_.surf(); K_.card(c_,912,1560,.42,1.42,"b"); im=K_.over(im,g_); im=_pt(im,lambda c:[cardb(c,x,y,a) for x,y,a in cards],1)
    q=live8("gone",at_=(155-39,1217.,84.),ui=False); W,H=TW-52,TH-78; z=1080/W; y0=0; pc=q[y0:y0+int(1080*H/W)].astype(np.float32); pc=_pt(pc,lambda c:(c.rectangle(20*z,18*z,104*z,40*z),fill(c,(.88,.12,.14)),c.arc(39*z,38*z,6.5*z,0,7),fill(c,(1,1,1)),c.select_font_face("Lilita One"),c.set_font_size(27*z),c.move_to(53*z,47.5*z),c.set_source_rgb(1,1,1),c.show_text("LIVE")),1)
    im=N.tvset(im,pc,TX,TY,TW,TH); return im.clip(0,255).astype(np.uint8)
KEEPC=((646,1462,-.22),(656,1463,-.10),(666,1465,.03)); RIMC=((668,1428,-.22),(678,1429,-.10),(688,1431,.03))
ST8={"1":lambda:talk(0),"2":lambda:talk(1),"3a":lambda:vale8(0),"3b":lambda:vale8(1),"3c":lambda:vale8(2),"5a":lambda:shot8(0),"5b":lambda:shot8(6),"5c":lambda:shot8(20),
 "6a":lambda:pam8("full"),"6b":lambda:pam8("lips"),"6c":lambda:pam8("bang"),"6d":lambda:pam8("out"),"6e":lambda:pam8("empty"),"6f":lambda:drop8("win"),"6g":lambda:drop8("above"),"6h":lambda:drop8("hit"),"6i":lambda:bagclose(None),"6j":lambda:bagclose(CURL),
 "7a":lambda:lens8(15),"7b":lambda:lens8(506,21),"10a":lambda:run8(2,52),"10b":lambda:run8(3,104),"10c":lambda:run8(4,0),"10d":lambda:reach8("A",200,-47,13),"10e":lambda:reach8("s14",196,-46,17),"10f":lambda:reach8("s15",184,-41,22),"10g":hole8,
 "11a":lambda:live8("half",.47),"11b":lambda:live8("gone",None,(6,26,-60),(-3,4)),"11c":lambda:live8("gone",None,(14,62,-120),(-6,9)),"11d":lambda:live8("gone"),
 "12a":lambda:dad8(1),"12b":lambda:dad8(2),"12c":lambda:dad8(3),"12c2":lambda:dad8(3,RIMC),"12d":lambda:dad8(4,KEEPC),"12e":lambda:dad8("side",KEEPC)}
ROWS=[("1. Vagis sėdi ant kapoto (ne prieš ratą)",[("1","0,0","Ta pati pradžia, nauja sėdynė."),("2","1,4","„Me.“ nekeista, tik vieta.")]),
 ("2. Vale: pamato, spaudžia, tamsu",[("3a","2,4","Tyrėjas pakelia galvą. Vale jį mato."),("3b","2,7","Iškart spaudžia jungiklį."),("3c","2,9","Tamsu. Tik tada žodžiai.")]),
 ("3. Šūvis gatvėje",[("5a","4,5","Liepsna ir skylė stulpe."),("5b","4,6","Kepurė ore, žibintas užgeso."),("5c","5,1","Matyti skylė. Vagis dairosi.")]),
 ("4. Kava iš arti: tas pats šūvis Pam lange",[("6a","5,5","Pilnas puodelis, garuoja."),("6b","5,8","Prie lūpų."),("6c","6,2","BANG iš apačios: šviesa ir garsas."),("6d","6,3","Kava iš puodelio. Burna užčiaupta."),("6e","6,7","Tuščias. Tas pats veidas.")]),
 ("5. Lašas ir lipduko kraštas",[("6f","7,0","Krenta žemyn."),("6g","7,5","Lašas ekrane to paties dydžio."),("6h","7,6","Pataiko į lipduką."),("6i","7,8","Kava bėga per YES."),("6j","8,1","Kraštas atlimpa ir toks lieka.")]),
 ("6. Viena naktis, kraštas atlipęs",[("7a","8,9","Viena ranka, ta pati šviesa."),("7b","9,3","Abi rankos.")]),
 ("7. Cain bėga: visada į dešinę, prie laiptų",[("10a","12,9","3 aukštas: šviesa, prabėga, tamsu."),("10b","13,2","2 aukštas: taip pat."),("10c","13,5","1 aukštas: pro odontologo langą.")]),
 ("8. Cain siekia: kojų nematyti, klubai už kampo",[("10d","13,9","1 kartas."),("10e","14,4","2 kartas."),("10f","14,8","3 kartas, tik 0,3 s."),("10g","15,1","Tyrėjas to nemato.")]),
 ("9. Lipdukas krenta, akys jį palydi",[("11a","16,3","Lipdukas pusiau atlipęs."),("11b","16,5","Pažiūri į jį."),("11c","16,7","Palydi žemyn."),("11d","16,8","Liūtas. Tyla, šypsena ta pati.")]),
 ("10. Kortos padedamos matomai, kėdės nėra",[("12a","17,7","Kortos rankose."),("12b","18,0","Suglaudžia."),("12c","18,2","Ranka prie stalo krašto."),("12c2","18,3","Kortos nuslysta ant stalo."),("12d","18,4","Guli, rankos tuščios."),("12e","18,7","Pažiūri į televizorių.")])]
def sheet8(w=330,g_=14,nc=9):
    from PIL import Image,ImageDraw,ImageFont
    F_=lambda s,b_=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b_ else ""),s); h=w*16//9; RH=h+128; K_=(28,24,26); L=[]; cur=[]; n=0
    for r in ROWS:
        if n+len(r[1])>nc: L.append(cur); cur=[]; n=0
        cur.append(r); n+=len(r[1])
    L.append(cur); S=Image.new("RGB",(g_+nc*(w+g_),80+len(L)*RH),"white"); d=ImageDraw.Draw(S); d.text((g_,18),"5 serija „Not Mine“: pakeistos scenos",font=F_(36),fill=K_); d.text((S.width-g_,30),"filmas būtų apie 22 s",font=F_(23,False),fill=(90,86,88),anchor="ra")
    for i,row in enumerate(L):
        x=g_; y=80+i*RH
        for ti,ps in row:
            W_=len(ps)*(w+g_)-g_; d.rectangle((x,y+4,x+W_,y+38),fill=(70,24,38)); assert d.textlength(ti,font=F_(21))<W_-10,ti; d.text((x+8,y+8),ti,font=F_(21),fill="white")
            for k,sec,tx in ps:
                d.text((x,y+44),sec+" s",font=F_(20),fill=(196,30,38)); ln=[""]
                for q in tx.split():
                    if d.textlength(ln[-1]+" "+q,font=F_(17,False))>w: ln.append("")
                    ln[-1]=(ln[-1]+" "+q).strip()
                assert len(ln)<3,tx
                for j_,q in enumerate(ln): d.text((x,y+68+j_*21),q,font=F_(17,False),fill=K_)
                S.paste(Image.open(ME10+"st/%s.png"%k).convert("RGB").resize((w,h),Image.LANCZOS),(x,y+112)); x+=w+g_
    S.save("/home/claude/ag/heist/serijos/perziura_v5/Not_Mine_perziura.png"); print(S.size)
if __name__=="__main__":
    import time,traceback
    for k in (list(ST8) if A8==["visi"] else A8):
        if k in ST8:
            try: t0=time.time(); cv2.imwrite(ME10+"st/%s.png"%k,ST8[k]()); print(k,"%.1f"%(time.time()-t0),flush=True)
            except Exception: traceback.print_exc(limit=3)
    if "lapas" in A8: sheet8()
