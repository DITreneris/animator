"""PAYDAY x UptimeZ: light by floor, a meaner press, a real "Ew.", and the wide shot in motion: one clunk in the basement climbs to Father's cup."""
import payday_paths as PTH
import floors3 as F3
from floors3 import *
from floors3 import s3,g3
import subprocess as sp,cairo as _ca
# ---- light: III gold, II office neutral, I cold and dirty (walls only: nobody's skin changes)
def polish(k):
    c=k.c
    for y0,col,a in((0,(1,.74,.28),.16),(2*FH,(.10,.20,.34),.20)):
        for x,w in((0,SH0),(SH1,WW-SH1)):fill(c,x,y0,w,FH-SL,col,a)
    for x,w in((0,SH0),(SH1,WW-SH1)):                                   # III: a gold rail and panels
        fill(c,x,FLOOR[0]-128,w,6,(.86,.66,.22));c.set_source_rgb(*INK);c.set_line_width(1.6);c.rectangle(x-2,FLOOR[0]-128,w+4,6);c.stroke()
        for i in range(int(w//100)):c.set_source_rgba(.45,.28,.10,.55);c.set_line_width(2);c.rectangle(x+14+i*100,FLOOR[0]-112,84,86);c.stroke()
    fl=FLOOR[2]                                                          # I: soot behind the press, oil under it, damp
    for i in range(26):
        a=i*2.399;r=8+15*math.sqrt(i);c.set_source_rgba(.10,.09,.10,.10);c.save();c.translate(388+r*math.cos(a)*1.3,fl-425+r*math.sin(a)*.7);c.scale(1.25,.85);c.new_path();c.arc(0,0,30-i*.5,0,7);c.restore();c.fill()
    for x,w in((372,54),(318,22),(424,16)):c.save();c.translate(x,fl-3);c.scale(w,6.5);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(.07,.07,.10,.85);c.fill()
    for x in(30,250,1000):
        for j in range(4):c.set_source_rgba(.08,.12,.16,.13);c.rectangle(x+j*7,2*FH,9,60+((x*3+j*41)%90));c.fill()
s4=s3.replace("walls=[ds.IN_WALL,kit.WALL,(.50,.53,.55)]","walls=[(.93,.82,.60),(.88,.89,.88),(.42,.46,.50)]").replace("    RS(k)\n","    PL(k);RS(k)\n")
i=s4.index("    c.set_source_rgb(*INK);c.set_line_width(2);c.move_to(796,2*FH)");j=s4.index("    for i,(x,y) in enumerate([])");s4=s4[:i]+s4[j:]        # the bulb swings: it moves out of the static set
s4=s4.replace("c.rectangle(-14,y-SL,WW+28,SL);c.stroke()","c.rectangle(-14,y-SL,WW+28,SL);c.stroke()")
g4=dict(g3,PL=polish);_door,_tv=F3.door,F3.tv
def right_static(k):
    F3.tv=lambda*a:None
    try:F3.right_side(k)
    finally:F3.tv=_tv
g4['RS']=right_static;exec(s4,g4);
def static4(k):
    g4['static_set'](k);c=k.c
    for i,n in enumerate('321'):
        c.set_source_rgba(.93,.94,.96,.40);c.select_font_face('Inter',0,1);c.set_font_size(104);e=c.text_extents(n);c.move_to(SH0+CW/2-e.x_advance/2,FLOOR[i]-150);c.show_text(n)
shots.static_set=static4;shots._static.clear()
# ---- soot: a powder puff, not cut paper
def soot(c,x,fl,lean,amt=1.):
    c.save();c.translate(x,fl);c.rotate(lean);c.scale(S,S);c.push_group();c.set_source_rgb(.17,.14,.14)
    for cx,cy,R0,n in((5,-337,16.5,17),(23,-264,11.5,13)):
        c.new_path();c.arc(cx,cy,R0*.62,0,7);c.fill()
        for i in range(n):
            a=i*2.399+cx;r=R0*(.45+.55*((i*37)%10)/10);q=R0*(.34-.018*i);c.new_path();c.arc(cx+r*1.25*math.cos(a),cy+r*.72*math.sin(a),max(1.1,q),0,7);c.fill()
        for i in range(6):a=i*1.9+cy;c.new_path();c.arc(cx+R0*1.75*math.cos(a),cy+R0*1.05*math.sin(a),.9+.5*(i%3),0,7);c.fill()
    c.pop_group_to_source();c.paint_with_alpha(.90*amt);c.restore()
M.soot=soot
SOOTY=[0]                                                                # the soot stays on him past the loop's cut into the crank, until the press blows it off
import inspect as _in
_bs=_in.getsource(F2._body);assert 'if t>=CR+.05:soot(c,x,fl,lean,1.)' in _bs
exec(_bs.replace('def body(','def body_raw(').replace('if t>=CR+.05:soot(c,x,fl,lean,1.)','if t>=CR+.05 or SOOTY[0]:soot(c,x,fl,lean,1.)'),M.__dict__);M.SOOTY=SOOTY;F2._body=M.body_raw
# ---- the clunk and how it climbs
T0=dict(tv=1.30,pull=.75,hit=3.45);HIT=T0['hit'];DUR=5.4
def hop(t,d,A,w=.15,k=5.5):
    u=t-HIT-d;return A*abs(math.sin(math.pi*u/w))*math.exp(-k*u) if u>0 else 0
def swing(t,d,A,f=7.,k=1.7):
    u=t-HIT-d;return A*math.sin(u*f)*math.exp(-k*u) if u>0 else 0
def bulb(k,t):
    c=k.c;c.save();c.translate(796,2*FH);c.rotate(swing(t,.02,.22));c.set_source_rgb(*INK);c.set_line_width(2);c.move_to(0,0);c.line_to(0,92);c.stroke()
    u_=t-HIT;on=True;b_=1-.8*math.exp(-4.5*u_) if u_>0 else 1.
    if on:g=cairo.RadialGradient(0,108,4,0,108,150);g.add_color_stop_rgba(0,1,.86,.5,.45*b_);g.add_color_stop_rgba(1,1,.86,.5,0);c.set_source(g);c.arc(0,108,150,0,7);c.fill()
    ellipse(k,0,106,13,16,tuple(p+(q-p)*b_ for p,q in zip((.55,.54,.50),(1,.90,.60))),851,shadow=False,lw=2);c.restore()
def beacon(k,t,x=424,y=None):
    c=k.c;y=y or FLOOR[2]-452;on=(t*2.6)%1<.5
    if on:
        g=cairo.RadialGradient(x,y-8,3,x,y-8,70);g.add_color_stop_rgba(0,1,.18,.10,.65);g.add_color_stop_rgba(1,1,.18,.10,0);c.set_source(g);c.arc(x,y-8,70,0,7);c.fill()
    c.new_path();c.arc(x,y-4,10,math.pi,0);c.line_to(x+10,y+3);c.line_to(x-10,y+3);c.close_path();c.set_source_rgb(*((1,.30,.20) if on else (.55,.10,.10)));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.2);c.stroke()
def don_part(c,t):
    fl=FLOOR[2];k=Ctx(c,0);T=turn(CR);u=t-HIT;done=u>=0
    lift_=R(t,HIT-1.12,HIT-.42)                                          # the wheel lies where it fell; he heaves it up and slams it on
    push=0 if done else -30*R(t,.05,.75)*(1-R(t,HIT-.14,HIT))
    jx=8*math.exp(-7*u)*math.sin(u*34) if done else 0
    c.save();c.translate(jx,-hop(t,0,13));step(k,fl);back(k,fl,T+(0 if not done else .0),(.10+.05*math.sin(t*50)) if not done else .10+.85*math.exp(-3*u)*abs(math.sin(u*16)),None);beacon(k,.3 if done else t);slide(k,fl);axle(k,fl);c.restore()
    if done and u<1.0:
        for i,(x,y,dx) in enumerate(((410,404,46),(352,398,-44),(384,430,4),(420,360,60))):puff(k,x+dx*E(u*1.5),fl-y-70*u,(15+4*(i%2))*(.6+1.1*E(u*2)),1-R(u,.45,1.),.75,6+i)
    else:wisps(k,fl)
    c.save();c.translate(push+jx,-(hop(t,0,10)));wx=(350-push)+(WH[0]-350+push)*lift_;wy=51+(WH[1]-51)*lift_+24*math.sin(math.pi*lift_);bent_wheel(k,wx,fl-wy,RW-5,crank(T)+(M.wheel_fly(30.)[2]-crank(T))*(1-lift_),.30,.95,.10*math.sin(t*22)*(0<lift_<1) if not done else 0)
    keep=M.face;M.face=lambda q:((117,'full') if t<.14 else (38,'full') if u<0 else (119,'full') if u<.55 else (75,'full'));M.DEAD[0]=None;K0=M.keys;a1,a2,_=M.limb_ik(8.45,262,.034,0,fl);a1,a2=8+(a1-8)*lift_,0+(a2-0)*lift_;M.keys=lambda q,K:(a1,a2) if K[0][1]==(24.,108.) else K0(q,K)
    c.translate(0,3*math.sin(t*38)*(t>HIT-.9)*(not done)*.5)
    try:body(c,fl,8.95-.50*R(t,0,.34),'fist')
    finally:M.face=keep;M.keys=K0
    c.restore();bolt(k,274,fl-6-hop(t,0,26),1.57,1.25)
    for i,x in enumerate((332,356,402)):ellipse(k,x,fl-7-hop(t,.01*i,22),7,7,(.80,.66,.30),1701+i,shadow=False,lw=2)
PER=[1.7];PH=[0.]
def loaders4(c,t):
    k=Ctx(c,0);fl=FLOOR[2];P=PER[0];q=((t+PH[0])%P)/P;bulb(k,t)
    c.save();c.translate(0,-hop(t,.05,7))
    if q>.52:                                                            # a box drops in and is eaten
        v=(q-.52)/.48;y=fl-262+0+(112+66*R(v,.35,1))*min(1,(v/.30)**2);c.save();c.rectangle(700,2*FH,300,fl-2*FH-150);c.clip();box(k,838,y,.95,.10+.15*math.sin(t*60)*(v>.35)*.3,7);c.restore()
    _b=F3.box;F3.box=lambda*a,**kw:None
    try:F3.shredder(k)
    finally:F3.box=_b
    c.restore()
    dx=-100*R(q,.12,.50)+100*R(q,.58,.92);have=q<.52 or q>.90
    c.save();c.rectangle(0,2*FH,WW,FH);c.clip()
    if have:box(k,938+dx+(60 if q>.90 else 0)*(1-R(q,.90,1.)),fl-262,.95,-.06,3)
    arm_in(k,952+dx,fl-250);box(k,958,fl-84-hop(t,.04,10),.95,.06,5);arm_in(k,972,fl-72,120);c.restore()
def client4(c,t):
    k=Ctx(c,0);d=.13;on=not(0<t-HIT-d<.07 or .13<t-HIT-d<.19);keep=F2.pendant
    F2.pendant=lambda k_,on_,sway=0:keep(k_,on,swing(t,d,.07));c.save();c.translate(0,-hop(t,d,5))
    try:F2.client2(c,'lit')
    finally:F2.pendant=keep
    for i in(0,1):bundle(k,310+i*36,FLOOR[1]-96-hop(t,d+.03*i,8),1.1)
    c.restore()
def sofia4(c,t):
    k=Ctx(c,0);fl=FLOOR[1];d=.20;h=hop(t,d,11,.20,5.);c.save();c.translate(0,-h);sof(c,'leave' if t>HIT+1.15 and 'leave' in SOF else 'work',812,fl-92+.8*math.sin(t*2),.50);desk(k,730,196,fl,h=96);da_cups.mug(k,762,fl-92-hop(t,d,9),1.1,handle=-1);[rect(k,868,fl-104-i*(6+hop(t,d,3)),46,7,(.98,.97,.93),1941+i,shadow=False,lw=1.4) for i in range(3)];c.restore()
def father4(c,t):
    k=Ctx(c,0);fl=FLOOR[0];top=fl-112;d=.80;u=t-HIT-d;sip=u>1.12;h=hop(t,.40,10,.20,5.)+hop(t,d,5,.16,4.)
    c.save();c.translate(0,-h);c.save();c.rectangle(0,-60,SH0,top+64);c.clip();c.translate(FX2,top+4);c.scale(1-.004*math.sin(t*3.1),1+.011*math.sin(t*3.1));c.translate(-FX2,-top-4);put(c,GM.FA['f2' if sip else 'f1'],FX2,top+4,FS2,(148,304));look_tv(c,'')
    if 0<u<1.12:                                                          # the cup rattles in his fingers; he does not
        s=GM.FA['f1'];w=11*math.exp(-1.7*u);ox,oy=w*.8*math.sin(t*61),-abs(w*1.15*math.sin(t*47));U=GM.U;K_=lambda px,py:(FX2+(px-148)*FS2,top+4+(py-304)*FS2)
        a,b=K_(150,178),K_(197,223);c.save();c.new_path();c.rectangle(a[0],a[1],(182-150)*FS2,b[1]-a[1]);c.set_source_rgb(.13,.12,.13);c.fill()
        c.translate(ox,oy);c.rectangle(a[0],a[1],(196-150)*FS2,b[1]-a[1]);c.clip();put(c,s,FX2,top+4,FS2,(148,304));c.restore()
        q=K_(172,176)
        for i,(vx,vy) in enumerate(((-62,150),(-26,205),(8,235),(40,190),(74,140))):
            y=vy*u-420*u*u
            if y>-6:c.new_path();c.arc(q[0]+vx*u,q[1]-y,6.2-.7*(i%3),0,7);c.set_source_rgb(.30,.17,.09);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(1.4);c.stroke()
        c.set_source_rgb(*INK);c.set_line_width(3);c.set_line_cap(1)
        if u<.6:
            for r_ in(0,1,2):
                X=q[0]-30-11*r_;hh=13+5*r_;c.new_path();c.move_to(X,q[1]+16-hh);c.curve_to(X-8,q[1]+16-hh*.4,X-8,q[1]+16+hh*.4,X,q[1]+16+hh);c.set_source_rgb(1,1,1);c.set_line_width(8);c.stroke_preserve();c.set_source_rgb(*INK);c.set_line_width(3.6);c.stroke()
        c.set_line_cap(0)
    c.restore();desk(k,150,250,fl);bag(k,366,fl+2-hop(t,d,4),.74,'open');c.restore()
    c.save();c.translate(0,0);lift(k,fl,0);robot(k,fl-hop(t,.40,9,.20,5.),None,True);c.restore()
LV=[1.6];BRK=[0.]
def tv4(c,t):
    F3.TT[0]=t
    k=Ctx(c,0);c.save();c.translate(838,24);c.rotate(swing(t,.42,.034,8));c.translate(-838,-24);F3.tv(k,662,66,352,232)
    if BRK[0]>0:                                                         # 1 = BREAKING, 0 = DECEASED; it flips like a board
        x_,w_,sh_=662+352*.43,352*.57,232*.30;y_=66+232-sh_;v=BRK[0];fill(c,x_,y_,w_,sh_,(.35,.04,.07));c.save();c.translate(0,y_+sh_/2);z_=max(.03,abs(2*v-1));c.scale(1,z_);b_=v>.5
        fill(c,x_,-sh_/2,w_,sh_,(.96,.72,.12) if b_ else (.80,.07,.13));txt(c,'BREAKING' if b_ else 'DECEASED',x_+w_/2,sh_*.23,w_*.172,(.08,.07,.10) if b_ else (1,1,1));c.restore()
    if ((t+PH[0])*LV[0])%1>.55:rect(k,670,74,46,19,(.35,.06,.08),1902,shadow=False,lw=1.4);txt(c,'LIVE',693,89,14,(.75,.70,.70))
    c.restore()
def scene(c,t):loaders4(c,t);sofia4(c,t);client4(c,t);don_part(c,t);tv4(c,t);father4(c,t)
WIDE4=(520,830,.515);TVC=(838,238,1.36)
def cam(t):
    if t>HIT+.48:
        u=R(t,HIT+.48,HIT+.98);A,B=WIDE4,(345,262,1.32);z=A[2]*(B[2]/A[2])**u;w=(1/z-1/A[2])/(1/B[2]-1/A[2]);return A[0]+(B[0]-A[0])*w,A[1]+(B[1]-A[1])*w,z
    u=R(t,T0['tv'],T0['tv']+T0['pull']);z=TVC[2]*(WIDE4[2]/TVC[2])**u;w=(1/z-1/TVC[2])/(1/WIDE4[2]-1/TVC[2]);return TVC[0]+(WIDE4[0]-TVC[0])*w,TVC[1]+(WIDE4[1]-TVC[1])*w,z
BIG=[None]
def frame(t,scale=1):
    if BIG[0] is None:BIG[0]=static(1.5)
    cx,cy,z=cam(t);zz=z*scale;W,H=540*scale,960*scale;sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);c.translate(W/2-cx*zz,H/2-cy*zz);c.save();c.scale(zz/1.5,zz/1.5);c.set_source_surface(BIG[0],-600*1.5,-500*1.5);c.get_source().set_filter(cairo.FILTER_GOOD);c.paint();c.restore();c.scale(zz,zz);scene(c,t);return sf
def ew4(c):
    fl=FLOOR[2];k=Ctx(c,0);still_client(c);step(k,fl);back(k,fl,turn(CR),.1,None);beacon(k,.1);wisps(k,fl);slide(k,fl);axle(k,fl);bent_wheel(k,WH[0],fl-WH[1],RW-5,crank(turn(CR)),.05)
    keep=M.face;M.face=lambda t:(75,'full');M.DEAD[0]=None
    try:body(c,fl,11.6,'restR')
    finally:M.face=keep
    lift(k,fl,0);robot(k,fl,(-20,-95),True,rb=66)
    c.save();c.translate(486,fl);c.rotate(.115);c.translate(-486,-fl);sof(c,'ew',486,fl-92,.50)
    for q in(-1,1):x=486+q*10;rect(k,x-6,fl-93,12,86,(.40,.31,.29),1951+q,shadow=False,lw=2);cut(k,[(x-8,fl-12),(x+7,fl-12),(x+8,fl-1),(x-15 if q<0 else x-9,fl-1)],(.06,.06,.07),shadow=False,lw=1.8)
    c.restore();bubble(k,'Ew.',372,fl-440,78,40,(476,fl-300))
if __name__=='__main__':
    A=[a for a in sys.argv[1:]]
    if A and A[0]=='video':
        p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','540x960','-r','30','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',PTH.OUT+'/payday_uptimez_smugis_v1.mp4'],stdin=sp.PIPE)
        for f in range(int(DUR*30)):s=frame(f/30);s.flush();p.stdin.write(bytes(s.get_data()))
        p.stdin.close();p.wait();sys.exit()
    ts=[float(a) for a in A] or [1.9,2.5,2.98,3.1,3.35,3.6,3.8,4.2,4.9];I=Image.new('RGB',(405*5,720*2))
    for i,t in enumerate(ts[:9]):s=frame(t);s.write_to_png(PTH.OUT+'/x.png');I.paste(Image.open(PTH.OUT+'/x.png').convert('RGB').resize((400,711),Image.LANCZOS),(i%5*405,i//5*720))
    view(ride(2),ew4).write_to_png(PTH.OUT+'/f4_ew.png');I.paste(Image.open(PTH.OUT+'/f4_ew.png').convert('RGB').resize((400,711),Image.LANCZOS),(4*405,720));I.save(PTH.OUT+'/z.png')
