"""PAYDAY x UptimeZ, animatic v1: the whole loop in one take-per-floor, one lift, no sound. film.py [times] | video"""
import payday_paths as PTH
from floors4 import *
import floors4 as Q,floors3 as F3,floors2 as F2,motion_test3 as MT,inspect as ins
M=MT
CUT=.90;X=.35;MT.WS+=X;W=MT.WS;MT.PRESS-=CUT;MT.GO-=CUT
_fs=ins.getsource(MT.face).replace('(12.42,','(11.52,').replace('(12.32,','(11.42,').replace('(11.16,','(10.24,');assert '(10.24,95' in _fs;exec(_fs,MT.__dict__)
# ---------------- time
T1=8.84-X                                    # the lift leaves the basement
Y=.24;II,SHEET,SIGN,BACK,B1,B2,B3,LIT=[v-X for v in(9.70,9.84,10.42,11.10,11.42+Y,11.68+Y,12.0+Y,12.36+Y)];TUCK=BACK+.42
UP2=12.90-X+Y;III=13.62-X+Y;D=tuple(v-X+Y for v in(13.72,13.98,14.24));PAN=14.66-X+Y
T5=14.93-X+Y                                    # local time of the clunk test starts here
CLUNK=T5+HIT;DOWN=T5+HIT+2.10;AT2=DOWN+.72;GO1=AT2+.62;AT1=GO1+.72
EW=AT1+.16;OUT=EW+1.02;STEAM=OUT+1.12;GIVE=STEAM+.42;PROUD=GIVE+.48
NEG=2.70;TOTAL=round((PROUD+1.50+NEG)*30)/30;LAST=TOTAL-NEG
EAT=LAST+NEG-.70-.86-.66;WASH=EAT+.56                                # the press takes the portrait in three bites, then lets off steam: that washes him
def feet(t):
    f0,f1,f2=FLOOR
    return keys(t,[(T1,f2),(II,f1),(UP2,f1),(III,f0),(DOWN,f0),(AT2,f1),(GO1,f1),(AT1,f2)])
def ldir(t):return -1 if T1-.05<t<II or UP2-.1<t<III else 1 if DOWN<t<AT2 or GO1-.08<t<AT1 else 0
# ---------------- the basement of the motion test, drawn into the film's own picture
LIFT=[True];s=ins.getsource(MT.frame_at)
def rp(a,b):
    global s
    assert s.count(a)>=1,a;s=s.replace(a,b)
rp("def frame_at(f,scale=1):","def basement(c,f,k0=None):")
i=s.index("    fl=FLOOR[2];cx,cy,z=");j=s.index("    sh=1.3*R(t,3.1,3.6)");s=s[:i]+"    fl=FLOOR[2];k=Ctx(c,0)\n"+s[j:]
rp("lift(k,LF,-1 if t>=PRESS else 0)","(lift(k,LF,-1 if t>=PRESS else 0) if LIFT[0] else None)")
rp("    robot_at(k,","    if LIFT[0]:robot_at(k,");rp("fly=money(k,LF,t) if up else money(k,fl,t)","fly=(money(k,LF,t) if up else money(k,fl,t)) if LIFT[0] else []")
rp("        else:\n            c.save();c.translate(562,LF-3)","        elif LIFT[0]:\n            c.save();c.translate(562,LF-3)");rp("    return sf","    return")
MT.LIFT=LIFT;exec(s,MT.__dict__);basement=MT.basement;MT.rise=lambda t:0
_money=MT.money
def money(k,fl,t):
    """before frame 0 the same crank fills the empty platform: the first bundle wears Don's own band"""
    if t>=.70:return _money(k,fl,t)
    ev=MT.EV[:];pl=MT.pile;MT.pile=lambda*a:None;MT.EV[:]=[(-.86,0),(-.49,1)]+ev[:1]
    try:return _money(k,fl,t)
    finally:MT.EV[:]=ev;MT.pile=pl
MT.money=money
_ik=MT.limb_ik;BL=[None]
def ik2(t,x,lean,up,fl):
    a=_ik(t,x,lean,up,fl)
    if BL[0] is None or BL[0]>=1:return a
    u=E(BL[0]);return (26+(a[0]-26)*u,100+(a[1]-100)*u,a[2])
MT.limb_ik=ik2
AWS=op(cv2.imread(PTH.S2+'/episodes/01-breaking/covers/cover_e01_A_v2.png')[773:1040,190:552])       # the very photo the TV shows over DECEASED
RIB=[True];AH=62
def award(k,x,y,s=1.,ang=0.,sq=1.):
    """a gold frame, #1 EMPLOYEE, Don's TV portrait; (x, y) = the middle of its lower edge; sq squashes it down to that edge"""
    c=k.c;c.save();c.translate(x,y);c.rotate(ang);c.scale(s*(1+.35*(1-sq)),s*sq)
    rect(k,-52,-126,104,126,(.86,.66,.20),2001,lw=2.8);rect(k,-44,-118,88,110,(.98,.86,.48),2002,shadow=False,lw=1.8)
    fill(c,-41,-88,82,77,(.86,.88,.93));c.save();c.rectangle(-41,-88,82,77);c.clip();z=77/267;c.translate(-181*z*1.02,-88);c.scale(z*1.02,z*1.02);c.set_source_surface(AWS,0,0);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
    c.set_source_rgb(*INK);c.set_line_width(2);c.rectangle(-41,-88,82,77);c.stroke()
    fill(c,-44,-118,88,27,(.62,.10,.13));c.rectangle(-44,-118,88,27);c.stroke();txt(c,'#1',-8,-97.5,22,(1,.88,.40))
    rect(k,-41,-24,82,16,(.62,.10,.13),2003,shadow=False,lw=1.6);txt(c,'EMPLOYEE',0,-11.6,13.2,(1,.95,.80))
    if RIB[0]:cut(k,[(14,-126),(35,-126),(52,-109),(52,-88)],(.06,.06,.08),shadow=False,lw=1.8)
    c.restore()
# ---------------- II: the Client
def client5(c,t):
    if T5<=t<DOWN:
        s_=t-T5;u=t-CLUNK-.18
        if u<0:return client4(c,s_)
    k=Ctx(c,0);fl=FLOOR[1];top=fl-112;d=.18;u=t-CLUNK-d
    dead=u>0;F2.TW[0]=R(t,LIT-.62,LIT-.44)+R(t,LIT-.16,LIT) if t<T5 else 0;on=(LIT<=t<LIT+.05 or t>=LIT+.11) and u<.10
    sign=SIGN<=t<BACK;keep,kh=F2.pendant,F2.client_head
    sw=swing(t-T5,d,.07) if u>0 else .02*math.sin(t*5)*R(t,LIT-.3,LIT)+sum(.05*math.sin((t-q)*24)*math.exp(-7*(t-q)) for q in(LIT-.62,LIT-.16) if t>q)
    F2.pendant=lambda k_,on_,s0=0:keep(k_,on,sw);happy=LIT+.10<=t and u<.60
    F2.client_head=lambda c_,f_,l_:kh(c_,'warm' if happy else 'puzzled',(.75,-1.3) if happy else (.95,-.95))
    bs_=None;hd=GM.CL['sign'][1]
    c.save();c.translate(0,-hop(t-T5,d,11,.20,5.) if u>0 else 0)
    if u>0:                                                              # the clunk tips his money behind the desk; he only sees the lamp
        _d=F2.deskdeep
        def dd(k_,fl_):
            for i in(0,1):
                v=max(0,u-.05-.10*i);y=(top+16)-(70*v-420*v*v)*1.0+ (0)
                if v<.75:c.save();c.rectangle(150,FH,300,top+8-FH if v>.17 else 600);c.clip();c.translate(310+i*36+20*v,y);c.rotate(1.4*v);bundle(k_,0,0,1.1);c.restore()
            _d(k_,fl_)
        F2.deskdeep=dd
    try:
        if sign:
            j=1.7*math.sin((t-SIGN)*26)*(t<BACK-.12);x,y=cw(117,200);pendant_=F2.pendant
            sv=GM.CL['sign'];put0=F2.put
            def pj(c_,s_,x_,y_,*a,**kw):return put0(c_,s_,x_+(j if s_ is sv[1] else 0),y_,*a,**kw)
            F2.put=pj
            try:F2.client2(c,'sign')
            finally:F2.put=put0
            q=R(t,SIGN+.10,BACK-.15)
            c.save();c.rectangle(0,0,cw(96+44*q,0)[0],3000);c.clip();c.set_source_rgb(.10,.18,.60);c.set_line_width(3);c.set_line_cap(1);a=cw(98,214);c.move_to(*a);c.curve_to(a[0]+8,a[1]-16,a[0]+14,a[1]-10,a[0]+13,a[1]+2);c.curve_to(a[0]+22,a[1]-14,a[0]+28,a[1]-8,a[0]+28,a[1]+2);c.curve_to(a[0]+38,a[1]-10,a[0]+48,a[1]-6,a[0]+62,a[1]-4);c.stroke();c.set_line_cap(0);c.restore()
        else:F2.client2(c,'lit' if on else 'arrive')
    finally:
        F2.pendant,F2.client_head=keep,kh
        if u>0:F2.deskdeep=_d
    if u<=0:
        for i,te in enumerate((B1,B2)):
            if t>=te+.26:bundle(k,310+i*36,top+16-10*math.sin(math.pi*min(1,(t-te-.26)/.12)),1.1)
    c.restore()
# ---------------- III: Father and the TV
import world as WO
NB=[9];BOPEN=III-.30;BSHUT=DOWN+1.75;_b0=WO.ns['bundle'];_g0=WO.ns['bag'];_ct=[0]
def _bcount(*a,**kw):
    _ct[0]+=1
    if _ct[0]<=NB[0]:_b0(*a,**kw)
def bag(*a,**kw):_ct[0]=0;_g0(*a,**kw)
WO.ns['bundle']=_bcount;Q.bag=bag
def father5(c,t):
    if T5<=t<DOWN+.1:F3.TT[0]=t;father4_nolift(c,t-T5);return
    k=Ctx(c,0);fl=FLOOR[0];top=fl-112;sip=DOWN<=t<DOWN+1.6
    c.save();c.rectangle(0,-60,SH0,top+64);c.clip();c.translate(FX2,top+4);bq=math.sin(2*math.pi*t*15/TOTAL);c.scale(1-.004*bq,1+.011*bq);c.translate(-FX2,-top-4);put(c,GM.FA['f2' if sip else 'f1'],FX2,top+4,FS2,(148,304))
    if PAN-.22<t<PB or FULL[0]:look_tv(c,'')
    c.restore();desk(k,150,250,fl)
    b=sum(4*math.sin(math.pi*min(1,max(0,(t-q-.27)/.12))) for q in D);op_=BOPEN<=t<BSHUT;NB[0]=sum(m*(t>=q+.25) for m,q in zip((2,2,1),D))
    z=1-.10*sum(math.sin(math.pi*min(1,max(0,(t-q)/.16))) for q in(BOPEN,BSHUT));c.save();c.translate(366,fl+2);c.scale(1+(1-z)*.5,z);c.translate(-366,-fl-2);bag(k,366,fl+2+b*.4,.74,'open' if op_ else 'closed');c.restore();NB[0]=9
src4=ins.getsource(Q.father4);i=src4.index("    c.save();c.translate(0,0);lift(k,fl,0)");exec(src4[:i].replace("def father4","def father4_nolift"),Q.__dict__);father4_nolift=Q.father4_nolift
# ---------------- the lift, the robot, Sofia
SOF['stand']=F3.sofia_cut(0,0);SOF['leave']=F3.sofia_cut(2,0)
def sof_full(c,kind,x,fl,lean=0.,z=1.):
    k=Ctx(c,0);c.save();c.translate(x,fl);c.rotate(lean);c.scale(z,z);c.translate(-x,-fl);sof(c,kind,x,fl-92,.50)
    for q in(-1,1):X=x+q*10;rect(k,X-6,fl-93,12,86,(.40,.31,.29),1951+q,shadow=False,lw=2);cut(k,[(X-8,fl-12),(X+7,fl-12),(X+8,fl-1),(X-15 if q<0 else X-9,fl-1)],(.06,.06,.07),shadow=False,lw=1.8)
    c.restore()
def doorway(k,x,fl,o,back_=True):
    """the stairs' door, o = how far open; the leaf turns on its left edge"""
    c=k.c
    if back_:fill(c,x,fl-296,74,296,(.13,.15,.20));[fill(c,x+14+i*12,fl-22-i*22,60-i*12,22,(.24+.03*i,.27+.03*i,.33+.03*i)) for i in range(5)]
    if o<.97:c.save();c.rectangle(x-1,fl-298,76,298);c.clip();c.translate(x,0);c.scale(max(.03,1-o),1);c.translate(-x,0);F3.door(k,x,fl);c.restore()
    c.set_source_rgb(*INK);c.set_line_width(2);c.rectangle(x,fl-296,74,296);c.stroke()
def ew_bubble(k,x,y,w,h,tip):
    """the bubble with its tail bent round her hair: down the shaft of the press, then in to her cheek, level with the mouth"""
    c=k.c;r=h/2;X=x+w*.52;W=w*.17;ym=y+h
    def body_():c.new_path();c.arc(x+w-r,y+r,r,-math.pi/2,math.pi/2);c.arc(x+r,y+r,r,math.pi/2,1.5*math.pi);c.close_path()
    def tail():c.new_path();c.move_to(X,ym-6);c.curve_to(X+4,ym+50,tip[0]-46,tip[1]-14,*tip);c.curve_to(tip[0]-28,tip[1]-26,X+W+2,ym+44,X+W,ym-6);c.close_path()
    c.set_line_join(1)
    for f_ in(body_,tail):f_();c.set_source_rgb(*INK);c.set_line_width(5.5);c.stroke()
    for f_ in(body_,tail):f_();c.set_source_rgb(1,1,1);c.fill()
    txt(c,'Ew.',x+w/2,y+h*.70,h*.62)
def path(u,a,b,h=46):u=E(u);return a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u-h*math.sin(math.pi*u)
def robot5(c,t):
    NOW[0]=t;k=Ctx(c,0);F=feet(t);lift(k,F,ldir(t));band=None;f1,f0,f2=FLOOR[1],FLOOR[0],FLOOR[2]
    boarded=AT2+.05;rb=24+45*R(t,boarded-.02,boarded+.26)*(1-R(t,OUT+.45,OUT+.85))-24*R(t,LAST-.55,LAST-.2)
    n=6-(t>=B1)-(t>=B2)-(t>=B3)-sum(t>=q for q in D);x=SH0+CW/2+rb
    grip=None;arm=(-8,0);carry=None
    def up(a,b,c_,d_):return R(t,a,b)*(1-R(t,c_,d_))
    if SHEET-.05<t<LIT+.45:
        p=up(SHEET-.05,SHEET+.18,LIT+.2,LIT+.45);ex=(1-R(t,TUCK+.04,B1-.01));arm=(-8-(54-32*ex)*p,-40*p)
        rest=(466,f1-172);P=[(SHEET+.05,rest),(SHEET+.30,(446,f1-190)),(SHEET+.42,(446,f1-190)),(SIGN,(376,f1-122)),(SIGN+.2,rest),(BACK-.05,rest),(BACK+.10,(376,f1-122)),(BACK+.24,(470,f1-196)),(TUCK,(470,f1-196)),(TUCK+.13,(532,f1-168)),(B1,(470,f1-196)),(B1+.26,(352,f1-150)),(B2,(474,f1-160)),(B2+.26,(388,f1-150)),(B3,(476,f1-130)),(B3+.36,(500,f1-128)),(LIT+.35,rest)]
        grip=(keys(t,P),'sheet' if SHEET<=t<SIGN or BACK+.10<=t<TUCK+.12 else 'open')
        for te,(tx,ty) in((B1,(310,f1-96)),(B2,(346,f1-96))):
            if te<=t<te+.26:v=path((t-te)/.26,(SH0+63,f1-90),(tx,ty));carry=(v[0],v[1],1.12,0.)
        if B3<=t<B3+.38:v=path((t-B3)/.38,(SH0+48,f1-64),(x+4,f1-112),58);carry=(v[0],v[1],1.12-.5*E((t-B3)/.38),0.)
    if D[0]-.15<t<PAN-.02:
        p=up(D[0]-.15,D[0],D[2]+.24,D[2]+.40);arm=(-8-40*p,-28*p)
        for i,q in enumerate(D):
            if q<=t<q+.27:v=path((t-q)/.27,(SH0+33+(2-i)*30,f0),(372+i*10,f0-92),120);carry=(v[0],v[1],1.12,-.5*(t-q)/.27)
        g=(carry[0]+26,carry[1]-52) if carry else (452,f0-120);grip=(g,'open')
    band=None
    aw=None
    if STEAM<t<PROUD+.1:
        p=up(STEAM,STEAM+.16,PROUD-.1,PROUD+.1);arm=(-8-54*p,-40*p)
        q=R(t,STEAM+.06,GIVE-.02);aw=(x-10-(x-10-440)*q,f2-150-105*q,.62+.53*q)                      # out from behind its back, the gripper on it from the start
        if t>GIVE:v=R(t,GIVE,GIVE+.30);aw=(440-36*v,f2-255+5*v,1.15)
        g=(aw[0]+44*aw[2]/1.15,aw[1]+2);grip=((g[0]+(486-g[0])*R(t,GIVE+.36,PROUD-.05),g[1]+60*R(t,GIVE+.36,PROUD-.05)),'open')
        if t>=GIVE+.32:aw=None
        else:award(k,aw[0],aw[1],aw[2])
        aw=None
    c.save();c.translate(0,-hop(t-T5,.40,9,.20,5.) if T5<t<DOWN else 0)
    if t<OUT+.05 and not(t>=OUT):c.save();c.translate(562,F-3);c.scale(1.5,.62);note(k,0,0,1.);c.restore()
    if t<T1+.45:MT.robot_at(k,x,F,t+OFF-MT.LEN+W)
    else:
        if grip and grip[1]=='sheet' and t>=TUCK:                               # signed: it goes behind the robot's back
            c.push_group();h=robot(k,F,arm,None,note_=False,rb=rb);c.pop_group();F2.SIG[0]=True;F2.held_sheet(k,h,*grip[0]);grip=None
        full=True if B3+.34<=t<GIVE+.75 else None;h=robot(k,F,arm,full,note_=False,rb=rb)
        if full and t>GIVE+.42:v=R(t,GIVE+.42,GIVE+.70);rect(k,x+4-24,F-158,48,46*v+.5,(.80,.80,.78),1777,shadow=False,lw=2.2)
        elif B3-.12<t<B3+.34:v=R(t,B3-.12,B3);rect(k,x+4-24,F-158,48,46,(.55,.58,.63),1501,shadow=False,lw=2.4);fill(c,x-14,F-152,36,34*v,(.10,.13,.20))
    pile6(k,F,n)
    if carry:bundle(k,*carry)
    if t>=T1+.45 and grip:
        F2.SIG[0]=t>SIGN
        if grip[1]=='sheet':F2.held_sheet(k,h,*grip[0])
        else:F2.tele(k,h,grip[0],grip[1])
    if aw:award(k,aw[0],aw[1],1.15)
    c.restore()
    if AT2+.02<t<OUT+1.10:                                                 # she gets on at II, takes one look at I, takes the stairs
        sx=keys(t,[(AT2+.02,690.),(AT2+.46,474.),(OUT+.06,474.),(OUT+.86,687.)]);mv=(t<AT2+.46) or OUT+.06<t<OUT+.84;b=7*abs(math.sin(t*15)) if mv else 0;ew_=EW<=t<OUT
        le=.115*R(t,EW,EW+.12)*(1-R(t,OUT-.05,OUT+.08))+(.05 if t>OUT else -.05 if t<AT2+.46 else 0)
        c.save()
        if t>=OUT+.30:doorway(k,650,F,R(t,OUT+.30,OUT+.50))
        c.save()
        if t>=OUT+.84:c.rectangle(648,2*FH,78,FH);c.clip()
        if OUT<=t<OUT+.80:c.save();c.translate(sx+6,F-3);c.scale(1.4,.55);note(k,0,0,1.);c.restore()     # his only note leaves on her heel
        sof_full(c,'ew' if ew_ else 'leave',sx,F-b,le,1-.23*R(t,OUT+.45,OUT+.86));c.restore()
        if t>=OUT+.84:doorway(k,650,F,1-R(t,OUT+.86,OUT+1.06),False)
        if EW+.10<t<OUT-.04:
            v=min(1,(t-EW-.10)/.10);c.save();c.translate(476,F-300);c.scale(.6+.4*v,.6+.4*v);c.translate(-476,-F+300);ew_bubble(k,*((314,F-482,150,78) if whole(t) else (334,F-458,110,57)),(464,F-279));c.restore()
        c.restore()
import loaders as LD
def loaders4(c,s_):
    k=Ctx(c,0);bulb(k,s_);LD.corner(k,s_+T5,TOTAL/12,lambda d,A:hop(s_,d,A),FLOOR[2])
def pile6(k,F,n):
    """the stack in the lift: when it stops, each row jumps a little later and a little higher than the one under it"""
    for i in range(min(n,6)):
        q,row=PYR[i];y=0;a=0
        for ts in(II,III):
            u=NOW[0]-ts-.03*row
            if 0<u<.7:e=math.exp(-6*u);y+=(3+5*row)*abs(math.sin(math.pi*u/.17))*e;a+=(.02+.03*row)*(1 if i%2 else -1)*math.sin(u*24)*e
        bundle(k,SH0+33+q*30,F-row*64-y,1.16,a) if a else bundle(k,SH0+33+q*30,F-row*64-y,1.16)
NOW=[0]
# ---------------- I: Don after the clunk
def don5(c,t):
    if t<T5:LIFT[0]=False;basement(c,t);LIFT[0]=True;return
    if t<DOWN:don_part(c,t-T5);return
    fl=FLOOR[2];k=Ctx(c,0);T=turn(MT.OFF-NEG);u=t-WASH;clean=False
    step(k,fl);back(k,fl,T,.10,None);beacon(k,.3 if t>EW-.05 else t) if u<.1 else None
    if u<0:wisps(k,fl)
    slide(k,fl);axle(k,fl);bent_wheel(k,WH[0],fl-WH[1],RW-5,crank(T),.05*(1-R(t,OUT,LAST)))
    loose(k,fl,0)
    f=(75,'full')
    if AT1+.02<t<EW+.45:f=(75,'full')
    elif EW+.45<=t<OUT+.95:f=(94,'full')
    elif OUT+.95<=t<STEAM+.18:f=(117,'full')
    elif STEAM+.18<=t<GIVE+.28:f=(119,'full')
    elif GIVE+.28<=t<PROUD+.62:f=(78,'full')
    elif t>=PROUD+.62:f=(75,'full')
    keep,k0,so_=M.face,M.keys,M.soot;M.face=lambda q:f;M.DEAD[0]=None
    a=keys(t,[(GIVE-.05,(8.,0.)),(GIVE+.28,(30.,66.)),(PROUD,(27.,72.)),(LAST-.26,(27.,72.)),(LAST-.04,(26.,100.))])
    M.keys=lambda q,K:a if K[0][1]==(24.,108.) else k0(q,K)
    if clean:M.soot=lambda*a_,**kw:None
    q_=R(t,LAST-.26,LAST);th=2*math.pi*T-1;c.save();c.translate(262+q_*(11+7*math.sin(th)),fl);c.rotate(q_*(-.02+.055*math.sin(th)));c.translate(-262,-fl)
    try:body(c,fl,11.6,'restR' if t<GIVE-.02 else 'palm')
    finally:M.face,M.keys,M.soot=keep,k0,so_;c.restore()
def loose(k,fl,roll):
    if roll<.7:
        bolt(k,274-420*roll,fl-6,1.57+9*roll,1.25)
        for i,x in enumerate((332,356,402)):ellipse(k,x-(430+40*i)*roll,fl-7,7,7,(.80,.66,.30),1701+i,shadow=False,lw=2)
def wash(c,t):
    """the press swallowed his face and lets off steam: right at him, and it washes him"""
    u=t-WASH;fl=FLOOR[2];k=Ctx(c,0)
    if 0<u<.75:                                                          # the press lets off its last steam: right in his face, and it washes him
        for i,(dx,dy,r) in enumerate(((0,0,26),(-26,14,30),(-52,-6,34),(-80,12,30),(-34,-26,27),(-66,30,26),(-100,-14,22))):
            v=E(u*2.6);c.save();puff(k,346+dx*v,fl-372-dy*v-60*max(0,u-.25),r*(.35+.9*v),1-R(u,.22+.02*i,.62),0,6+i);c.restore()
def gleam(c,t):
    u=t-WASH-.44
    if not 0<u<.55:return
    fl=FLOOR[2];k=Ctx(c,0)
    for x,y,s_,d in((226,fl-418,1.,0),(296,fl-398,.62,.12)):
        v=(u-d)/.40
        if 0<v<1:
            r=26*s_*math.sin(math.pi*v);p=[]
            for i in range(8):a=i*math.pi/4+.5*v;q=r if i%2==0 else r*.26;p.append((x+q*math.cos(a),y+q*math.sin(a)))
            cut(k,p,(1,1,.92),shadow=False,lw=2.4)
def basement5(c,t):
    if t<T1:LIFT[0]=True;BL[0]=None;basement(c,t);return True
    if t>=LAST:
        f=t-TOTAL;LIFT[0]=True;SOOTY[0]=t<WASH+.18;BL[0]=(t-LAST)/.22;tb=NEG-.70-.86;kf=M.face;M.face=lambda q:(119,'full') if EAT-.02<t<WASH+.16 else (103,'full') if WASH+.16<=t<WASH+.34 else (117,'full') if WASH+.34<=t<WASH+.62 else kf(q);basement(c,f);M.face=kf;SOOTY[0]=0;BL[0]=None;u=t-LAST;k=Ctx(c,0);fl=FLOOR[2]
        bite=.70-.86-.0                                                  # the first bundle leaves the table here (old clock -.86)
        q=t-EAT
        if t<WASH+.1:beacon(k,.3);wisps(k,fl)
        loose(k,fl,max(0,t-WASH))
        if q<.66:
            dn=.34*R(q,0,.10)+.32*R(q,.26,.36)+.36*R(q,.52,.60) if q>0 else 0      # it goes in like a sheet, his face stays his face
            c.save();c.rectangle(200,0,400,fl-316);c.clip();award(k,405,fl-317+150*dn,1.15,.02*math.sin(u*40)*(q>-.2));c.restore()
        if 0<q<.96:
            q=q%.26 if q<.52 else q-.52
            for i,(dx,dy) in enumerate(((-52,40),(-20,66),(24,70),(56,44),(-66,12),(68,10))):
                v=E(q*2.6);c.save();c.translate(394+dx*v,fl-330-dy*v+90*q*q);c.rotate(i+q*9);rect(k,-6,-4,12,8,((.86,.66,.20),(.62,.10,.13),(.86,.88,.93))[i%3],2010+i,shadow=False,lw=1.4);c.restore()
        wash(c,t);gleam(c,t)
        return True
    don5(c,t);return False
def held(c,t):
    """his portrait on his palm, over everything, the lift's wall included"""
    if GIVE+.32<=t<LAST:
        fl=FLOOR[2];award(Ctx(c,0),*keys(t,[(GIVE+.32,(404.,fl-250)),(PROUD,(400.,fl-257)),(LAST-.24,(400.,fl-257)),(LAST-.06,(405.,fl-317))]),1.15,.04*math.sin((t-PROUD)*5)*(PROUD<t<LAST-.24))
FULL=[False]
def _sofia_doc():pass
def sofia_full(c,t):
    """the whole-building version sees all of her trip: desk, lift, basement, the stairs, desk"""
    k=Ctx(c,0);f1,f2=FLOOR[1],FLOOR[2];wk=lambda q:7*abs(math.sin(q*15));go=AT2-.62;up=OUT+(1.75 if FULL[0] else 1.30);end=up+(1.02 if FULL[0] else .92)
    if t<go or t>end:
        Q.sofia4(c,t-T5-(TOTAL if t>up else 0))
        return
    if t<AT2+.04:sof_full(c,'leave',812+(690-812)*(t-go)/(AT2+.04-go),f1-wk(t),-.05)
    if t>=up:
        doorway(k,944,f1,R(t,up,up+.20)*(1-R(t,up+.62,up+.86)))
        if t>=up+.16:c.save();(c.rectangle(942,FH,78,FH),c.clip()) if t<up+.24 else None;sof_full(c,'leave',keys(t,[(up+.24,981.),(end,812.)]),f1-(wk(t) if t>up+.24 else 0),-.05*R(t,up+.24,up+.4),.77+.23*R(t,up+.24,up+.62));c.restore()
    _s=Q.sof;Q.sof=lambda*a,**kw:None
    try:Q.sofia4(c,t-T5)
    finally:Q.sof=_s
# ---------------- camera
PA,PB=OUT+2.04,OUT+2.74                                                 # the one push back in: from the whole house to Don and his portrait
def zoom(A,B,u):
    """an even zoom between two framings: the far point stays put"""
    z=A[2]*(B[2]/A[2])**u;w=(1/z-1/A[2])/(1/B[2]-1/A[2]);return A[0]+(B[0]-A[0])*w,A[1]+(B[1]-A[1])*w,z
def whole(t):return FULL[0] or DOWN<=t<PB                               # the camera version sees the whole house from Sofia's trip on
def cam5(t):
    if FULL[0]:return Q.WIDE4
    if T5<=t<DOWN:
        return zoom(Q.WIDE4,(345,262,1.32),R(t,CLUNK+.66,CLUNK+1.30)) if t>CLUNK else Q.cam(t-T5)
    x,y,z=401,feet(t)-200,1.17
    if PAN<=t<T5:
        u=R(t,PAN,T5);a=(x,y,z);b=Q.TVC;return tuple(p+(q-p)*u for p,q in zip(a,b))
    if DOWN<=t<PB:return zoom((345,262,1.32),Q.WIDE4,R(t,DOWN+.12,DOWN+.86)) if t<PA else zoom(Q.WIDE4,(x,y,z),R(t,PA,PB))
    return x,y,z
DIM=.22
def focus(c,t,g=1.):
    e=.40;W_=lambda a,b:R(t,a-e/2,a+e/2)*(1-R(t,b-e/2,b+e/2))
    w=[W_(III-.25,T5+1.45)+W_(CLUNK+.75,DOWN+.55),W_(II-.35,III-.25)+W_(AT2-.45,AT1-.45),0];w[2]=max(0,1-w[0]-w[1])
    for i in range(3):
        a=g*DIM*(1-min(1,w[i]))
        if a>.004:[fill(c,x,i*FH,b-x,FH-SL if i<2 else FH,(.03,.04,.10),a) for x,b in((0,SH0),(SH1,WW))]
GU=[9.]
def _gul(f,hop_=True,kick=False):
    def g(k,fl,*a,**kw):
        u=GU[0];e=math.exp(-7*u) if u<.8 else 0;c=k.c
        if kick and e and len(a)>1:a=(a[0],a[1]+.42*e*abs(math.cos(u*13)))+tuple(a[2:])
        c.save();c.translate(0,-9*e*abs(math.sin(math.pi*u/.16)));r_=f(k,fl,*a,**kw);c.restore()
        if kick:LD.muff(k)
        return r_
    return g
_sg,_bg,_lg=_gul(MT.step),_gul(MT.back,kick=True),_gul(MT.slide)
for g_ in(MT.__dict__,Q.__dict__,globals()):g_['step'],g_['back'],g_['slide']=_sg,_bg,_lg                       # when a lump arrives the press gulps: a hop, and the needle jumps
# ---------------- UPTIMEZ down the shaft (Tomas 12-23): instead of the floor numbers
import raides as RD
BORN=RD.born(feet,DOWN,AT1);BLOW=next(f/240 for f in range(240*9) if MT.clock(f/240)[0]>=MT.CR);_lift0=lift
def _nonum(k):Q.g4['static_set'](k)
Q.shots.static_set=_nonum;Q.shots._static.clear()
TNOW=[0.]
def lift(k,fe,dirn):
    """cables, then the letters in front of them, then the car"""
    c=k.c;top=fe-404;c.set_source_rgb(.10,.10,.12);c.set_line_width(4)
    for x in(SH0+CW/2-16,SH0+CW/2+16):c.move_to(x,-SL);c.line_to(x,top);c.stroke()
    RD.draw(c,TNOW[0],BORN,BLOW,fe-RD.CAR);c.save();c.rectangle(-2000,top-20,6000,4000);c.clip();_lift0(k,fe,dirn);c.restore()
MT.lift=lift
def scene5(c,t):
    TNOW[0]=t
    GU[0]=LD.arrive(t,TOTAL/12)
    _scene5(c,t)
def _scene5(c,t):
    if whole(t):
        s_=t-T5;Q.PER[0]=TOTAL/18;Q.PH[0]=T5;Q.LV[0]=round(1.6*TOTAL)/TOTAL
        loaders4(c,s_);sofia_full(c,t);BRK[0]=0 if not FULL[0] else 1-R(t,T5+.40,T5+.66)*(1-R(t,LAST+.3,LAST+.5));tv4(c,s_);client5(c,t if t<LAST else t-TOTAL);father5(c,t)
        if not basement5(c,t):robot5(c,t);held(c,t)
        focus(c,t,1. if FULL[0] else R(t,DOWN+.2,DOWN+.9)*(1-R(t,PA,PB)));return
    s_=t-T5;wide=T5<=t<DOWN
    if wide:loaders4(c,s_);sofia4(c,s_)
    if T5-.3<=t<DOWN+.3:tv4(c,s_)
    client5(c,t if t<LAST else t-TOTAL)
    if PAN-6<t<GO1+.45:father5(c,t)
    if not basement5(c,t):robot5(c,t);held(c,t)
BS=[1.5]                                                                  # the painted set's own scale: 2.8 for the camera version at 1080
def film(t,scale=1):
    if Q.BIG[0] is None:Q.BIG[0]=static(BS[0])
    cx,cy,z=cam5(t);zz=z*scale;W,H=540*scale,960*scale;sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);c.translate(round(W/2-cx*zz),round(H/2-cy*zz)) if abs(z-1.17)<1e-6 else c.translate(W/2-cx*zz,H/2-cy*zz);c.save();c.scale(zz/BS[0],zz/BS[0]);c.set_source_surface(Q.BIG[0],-600*BS[0],-500*BS[0]);c.get_source().set_filter(cairo.FILTER_GOOD);c.paint();c.restore();c.scale(zz,zz);scene5(c,t);return sf
def tiles(ts,out,n=10,w=216):
    h=w*960//540;I=Image.new('RGB',((w+4)*n,(h+4)*((len(ts)+n-1)//n)))
    for i,t in enumerate(ts):
        s=film(t);a=np.ndarray((960,540,4),np.uint8,s.get_data())[:,:,2::-1].copy();I.paste(Image.fromarray(a).resize((w,h),Image.LANCZOS),(i%n*(w+4),i//n*(h+4)))
    I.save(out)
if __name__=='__main__':
    A=sys.argv[1:]
    if A and A[0]=='full':FULL[0]=True;A=A[1:]
    HD=bool(A) and A[0]=='hd'
    if HD:BS[0]=2.8;A=A[1:]
    SC=2 if FULL[0] or HD else 1;PF='full' if FULL[0] else 'hd' if HD else 'part'
    print({k:round(v,2) for k,v in dict(T1=T1,LIT=LIT,III=III,T5=T5,CLUNK=CLUNK,DOWN=DOWN,AT2=AT2,AT1=AT1,EW=EW,OUT=OUT,STEAM=STEAM,GIVE=GIVE,PROUD=PROUD,LAST=LAST,TOTAL=TOTAL).items()})
    if A and A[0]=='part':                                               # part i n: one worker's frames as raw video
        i,n=int(A[1]),int(A[2]);N=round(TOTAL*30);a,b=N*i//n,N*(i+1)//n
        p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{540*SC}x{960*SC}','-r','30','-i','-','-c:v','libx264','-crf','15','-pix_fmt','yuv420p',PTH.OUT+f'/{PF}{i}.mp4'],stdin=sp.PIPE)
        for f in range(a,b):s=film(f/30,SC);s.flush();p.stdin.write(bytes(s.get_data()))
        p.stdin.close();p.wait()
    else:tiles([float(x) for x in A],PTH.OUT+'/z.png')
