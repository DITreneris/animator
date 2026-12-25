"""PAYDAY x UptimeZ: the floors with the Gemini library's hands and tools (stills v2)."""
import payday_paths as PTH
import floors as F0
from floors import *
import gems as GM,hands_ps as hp
put=GM.put
# ---- Don: every hand of his is a library cut-out, at the rig's wrist, along the rig's forearm
DON=['fist','restL'];HS=1.0
def don_hook(k,hx,hy,w,skin,seed,d,side):
    n=DON[1] if side<0 or don_hook.n%2==0 else DON[0];don_hook.n+=1
    s,a,base=GM.DH[n];ang=math.atan2(d[1],d[0])
    if n=='palm':                                                    # the cell's left hand, mirrored: palm up, fingers out
        put(k.c,s,hx-d[0]*7,hy-d[1]*7,HS,a,ang-.12+0.0,True)
    else:put(k.c,s,hx-d[0]*(9 if n=='fist' else 7),hy-d[1]*(9 if n=='fist' else 7),HS,a,ang-base)
don_hook.n=0
_body=M.body
def body(c,fl,t,right=None):
    n=right or('fist' if t<CR else 'palm' if t<7.2 or t>=8.0 and t<9.4 else 'fist' if t<8.0 else 'restR')
    DON[0]=n;don_hook.n=0;o=hp.hand;hp.hand=don_hook
    try:_body(c,fl,t)
    finally:hp.hand=o
M.body=body
# ---- the robot: the rig's body, the library's grippers
def tele(k,p,q,kind,ang=0.):
    """telescope from its hand p to the gripper's wrist q; ang: the gripper's turn (a machine may turn it)"""
    c=k.c;c.set_line_cap(1);P=lambda a:(p[0]+(q[0]-p[0])*a,p[1]+(q[1]-p[1])*a)
    for i,w in enumerate((14,11,9)):
        for col,lw in((INK,w+4),(((.66,.70,.76),(.55,.59,.65))[i%2],w)):c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(*P(i/3));c.line_to(*P((i+1)/3));c.stroke()
    c.set_line_cap(0);put(c,GM.RB[kind],q[0],q[1],1.12,{'open':(58,214),'sheet':(228,212),'point':(56,190)}[kind],ang,kind=='sheet');ellipse(k,*q,7.5,7.5,(.55,.59,.65),1602,shadow=False,lw=2.2)
ARM_=(-62,-40)
def finger(k,x,y,tx,ty,z):
    ex,ey=x+(tx-x)*z,y+(ty-y)*z;L=math.hypot(tx-x,ty-y);ux,uy=(tx-x)/L,(ty-y)/L
    tele(k,(x,y),(ex-ux*30,ey-uy*30),'point',math.atan2(uy,ux)-math.pi)
M.finger=finger
# ---- the Client: signs below without looking, both eyes on the lamp above
CX2,CS2=268,1.5;TOP1=FLOOR[1]-112
def cw(px,py):return CX2+(px-117)*CS2,TOP1+(py-200)*CS2
LX=cw(207,0)[0]+4
def pendant(k,on,sway=0.):
    c=k.c;y0=FH;y=TOP1-196
    c.save();c.translate(LX,y0);c.rotate(sway);c.translate(-LX,-y0)
    c.set_source_rgb(*INK);c.set_line_width(4);c.move_to(LX,y0);c.line_to(LX,y-26);c.stroke()
    if on:
        g=cairo.RadialGradient(LX,y+14,6,LX,y+14,190);g.add_color_stop_rgba(0,1,.93,.60,.80);g.add_color_stop_rgba(.35,1,.92,.58,.32);g.add_color_stop_rgba(1,1,.92,.55,0);c.set_source(g);c.arc(LX,y+14,190,0,7);c.fill()
    # a real bulb: neck, glass, glow
    fill(c,LX-7,y+6,14,12,(.55,.57,.60));c.set_source_rgb(*INK);c.set_line_width(2.4);c.rectangle(LX-7,y+6,14,12);c.stroke()
    c.new_path();c.move_to(LX-6,y+17);c.curve_to(LX-9,y+22,LX-15,y+24,LX-15,y+33);c.curve_to(LX-15,y+42,LX-8,y+47,LX,y+47);c.curve_to(LX+8,y+47,LX+15,y+42,LX+15,y+33);c.curve_to(LX+15,y+24,LX+9,y+22,LX+6,y+17);c.close_path()
    c.set_source_rgb(*((1,.90,.36) if on else (.78,.81,.85)));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.6);c.stroke()
    c.set_line_cap(1);c.set_source_rgb(*((1,1,.88) if on else (.93,.95,.97)));c.set_line_width(3);c.new_path();c.arc(LX,y+33,9.5,2.5,3.7);c.stroke()
    if on:
        for a in(.25,.95,2.2,2.9):c.set_source_rgb(*INK);c.set_line_width(5.4);c.move_to(LX+21*math.cos(a),y+33+21*math.sin(a));c.line_to(LX+29*math.cos(a),y+33+29*math.sin(a));c.stroke();c.set_source_rgb(1,.86,.25);c.set_line_width(2.6);c.move_to(LX+21*math.cos(a),y+33+21*math.sin(a));c.line_to(LX+29*math.cos(a),y+33+29*math.sin(a));c.stroke()
    c.set_line_cap(0)
    cut(k,[(LX-9,y-30),(LX+9,y-30),(LX+14,y-18),(LX+33,y+10),(LX-33,y+10),(LX-14,y-18)],(.80,.20,.16),shadow=False,lw=2.4);c.restore()
def client_head(c,face,look):
    k=Ctx(c,0);chin=cw(117,134.5)[1];s=.96;feet=chin-(client_ob.HY+62)*s
    c.save();c.new_path();c.save();c.translate(CX2,chin-60*s);c.scale(72*s,86*s);c.arc(0,-4/86,.93,0,7);c.restore();c.clip()
    c.push_group();ST._canon_draw(lambda:client_ob.client(k,CX2+4,feet,s,face=face,look=look,badge=False,roll=False,pose='open'));g=c.pop_group()
    # only the head: everything under the jaw line stays the library's collar and shirt
    c.new_path();c.move_to(CX2-90,chin-190);c.line_to(CX2+90,chin-190);c.line_to(CX2+90,chin-66);c.line_to(CX2+54,chin-34);c.line_to(CX2+44,chin-13);c.curve_to(CX2+24,chin+4,CX2-24,chin+4,CX2-44,chin-13);c.line_to(CX2-54,chin-34);c.line_to(CX2-90,chin-66);c.close_path();c.clip()
    c.set_source(g);c.paint();c.restore()
TW=[0.]
def fist_tool(k,part):
    """the screwdriver in the library's fist: shaft up into the lamp, yellow handle through the hand"""
    c=k.c;tw=TW[0];a,b=cw(189,137),cw(203,96);dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);ux,uy=dx/L,dy/L;P=lambda v:(a[0]+ux*v,a[1]+uy*v)
    def ln(p,q,w,col):
        for cc,lw in((INK,w+4),(col,w)):c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(*P(p));c.line_to(*P(q));c.stroke()
    c.set_line_cap(1)
    if part=='back':
        ln(L-10,L+31,4.5,(.80,.82,.86));c.set_line_cap(0);ln(L+6,L+12,9,(.55,.57,.60));c.set_line_cap(1);ln(L*.62,L+4,12.5,(.96,.75,.20))
    else:                                                                # the cut-out's old pen: its stub becomes handle, the strip in the fist becomes the shade of a closed hand
        W_=lambda x_,y_:(400+(x_-450)/6,745+(y_-500)/6)
        c.set_line_cap(0);ln(L*.70,L-3,12.5,(.96,.75,.20));c.set_source_rgb(.96,.75,.20);c.set_line_width(12.5);c.move_to(*P(L-8));c.line_to(*P(L+3));c.stroke()
        c.set_source_rgb(.80,.56,.10);c.set_line_width(2);n_=(-uy,ux)
        for v in((-3+tw*6+4)%8-4,(1+tw*6+4)%8-4):a_,b_=P(L*.80),P(L+3);c.move_to(a_[0]+n_[0]*v,a_[1]+n_[1]*v);c.line_to(b_[0]+n_[0]*v,b_[1]+n_[1]*v);c.stroke()
        c.new_path();[c.line_to(*W_(*q)) for q in((354,362),(446,390),(437,412),(395,400),(352,398))];c.close_path();c.set_source_rgb(.96,.75,.20);c.fill()
        c.set_source_rgb(*INK);c.set_line_width(2);c.move_to(*W_(355,362));c.line_to(*W_(350,396));c.move_to(*W_(447,390));c.line_to(*W_(439,412));c.stroke();c.set_line_width(2.4);c.move_to(*W_(344,398));c.curve_to(*W_(366,392),*W_(410,400),*W_(442,412));c.stroke()
        c.new_path();c.move_to(*W_(346,446));c.curve_to(*W_(334,500),*W_(300,560),*W_(280,668));c.line_to(*W_(300,680));c.line_to(*W_(318,672));c.curve_to(*W_(312,610),*W_(322,570),*W_(338,540));c.curve_to(*W_(344,510),*W_(372,500),*W_(396,486));c.close_path();c.set_source_rgb(.84,.58,.45);c.fill()
    c.set_line_cap(0)
def deskdeep(k,fl):
    desk(k,150,250,fl);cut(k,[(146,fl-112),(404,fl-112),(412,fl-56),(138,fl-56)],S8.DESK_TOP,shadow=False,lw=2.2)
    rect(k,150,fl-56,250,56,(.40,.26,.17),5790,shadow=False,lw=2.2)
    for x in(166,283):rect(k,x,fl-44,100,32,ds.DESK,5791+x,shadow=False,lw=1.6);world.pull(k,x+50,fl-28)
def client2(c,ph):
    k=Ctx(c,0);fl=FLOOR[1];on=ph=='lit'
    b,h=GM.CL['sign' if ph=='sign' else 'rest'];x,y=cw(117,200)
    pendant(k,on);fist_tool(k,'back')
    c.save();c.rectangle(0,FH,SH0+60,FH);c.clip();put(c,b,x,y,CS2,(117,200));c.restore()
    fist_tool(k,'front')
    client_head(c,'warm' if on else 'puzzled',(.95,-.95))
    deskdeep(k,fl);put(c,h,x,y,CS2,(117,200))
def toolboard2(k):
    toolboard.__globals__['FHX']=0;c=k.c;x,y,w,h=60,FH+56,140,150;rect(k,x,y,w,h,(.80,.67,.47),1201,shadow=False,lw=2.4);c.set_source_rgba(.35,.25,.15,.45)
    for i in range(9):
        for j in range(9):c.new_path();c.arc(x+10+i*15.2,y+11+j*16,1.7,0,7);c.fill()
    for i,l in enumerate((58,66,74,82)):
        X=x+20+i*33;c.set_line_cap(1)
        for cc,lw in((INK,10),((.72,.74,.78),6)):c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(X,y+30);c.line_to(X,y+32+l);c.stroke()
        c.set_line_cap(0);ellipse(k,X,y+27,9,9,(.72,.74,.78),1210+i,shadow=False,lw=2);ellipse(k,X,y+24,3.6,4.5,(.80,.67,.47),1213+i,shadow=False,lw=1.4)
g2=dict(world.__dict__,TB=toolboard2);exec(src.replace("rect(k,30,FH+80,120,86,(.98,.97,.93),841,shadow=False,lw=2);brand.mark(c,70,FH+92,40,zzz=False);txt(c,'99.9 % UPTIME',90,FH+154,11)","pass"),g2);shots.static_set=g2['static_set'];shots._static.clear()
SIG=[False]
def redx(c,x,y,r=5.4):
    """'sign here'"""
    c.set_line_cap(1);c.set_source_rgb(.80,.13,.12);c.set_line_width(3.8)
    for q in(-1,1):c.move_to(x-r,y-q*r);c.line_to(x+r,y+q*r);c.stroke()
    c.set_line_cap(0)
def held_sheet(k,p,qx,qy):
    """the contract in the robot's gripper, three layers: the far jaw, the paper, the near jaw; p = the robot's own hand"""
    c=k.c;X,Y=qx-59,qy+12;Q=(X+63+13,Y+30);c.set_line_cap(1);P=lambda a:(p[0]+(Q[0]-p[0])*a,p[1]+(Q[1]-p[1])*a)
    if math.dist(p,Q)>6:
        for i,w in enumerate((14,11,9)):
            for col,lw in((INK,w+4),(((.66,.70,.76),(.55,.59,.65))[i%2],w)):c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(*P(i/3));c.line_to(*P((i+1)/3));c.stroke()
    c.set_line_cap(0);x,y=Q
    cut(k,[(x+3,y-8),(x-12,y-19),(x-34,y-15),(x-36,y-8),(x-13,y-6),(x-3,y+4)],(.50,.54,.61),shadow=False,lw=2.4)
    cut(k,[(X,Y),(X+63,Y+1),(X+64,Y+79),(X+2,Y+78)],(1.,.99,.96),shadow=False,lw=2.6)
    c.set_source_rgb(.62,.63,.68);c.set_line_width(2.8)
    for i,l in enumerate((40,46,30)):c.move_to(X+8,Y+12+i*9);c.line_to(X+8+l*(.72 if i==1 else 1),Y+12+i*9);c.stroke()
    redx(c,X+12,Y+57);c.set_source_rgb(*INK);c.set_line_width(2.6);c.move_to(X+21,Y+64);c.line_to(X+57,Y+64);c.stroke()
    if SIG[0]:
        c.set_source_rgb(.10,.20,.66);c.set_line_width(3.8);c.set_line_cap(1);c.set_line_join(1);c.move_to(X+21,Y+62);c.curve_to(X+27,Y+38,X+33,Y+42,X+31,Y+61);c.curve_to(X+37,Y+43,X+42,Y+46,X+41,Y+60);c.curve_to(X+47,Y+51,X+51,Y+52,X+59,Y+55);c.stroke();c.set_line_cap(0)
    cut(k,[(x-3,y-4),(x-15,y+1),(x-34,y+2),(x-37,y+9),(x-14,y+15),(x+4,y+8)],(.66,.70,.76),shadow=False,lw=2.4);ellipse(k,x,y,8,8,(.55,.59,.65),1602,shadow=False,lw=2.2)
def signed_sheet(k,x,y):pass
def client_scene(c,ph):
    k=Ctx(c,0);fl=FLOOR[1];top=fl-112;client2(c,ph)
    if ph=='arrive':k,h=lift_scene(c,1,ARM_,6);tele(k,h,(446,fl-190),'sheet');signed_sheet(k,392,fl-158)
    if ph=='sign':lift_scene(c,1,None,6)
    if ph=='lit':
        lift_scene(c,1,ARM_,3,True)
        for i in(0,1):bundle(k,310+i*36,top+16,1.1)
        k=Ctx(c,0);h=robot(k,fl,ARM_,True);pile6(k,fl,3);tele(k,h,(480,fl-182),'open');band_v2(k,444,fl-192,1.0)
# ---- Father: the library's own espresso, whole
FX2,FS2=272,.84
def father2(c,ph,extra=0):
    k=Ctx(c,0);fl=FLOOR[0];top=fl-112
    c.save();c.rectangle(0,0,SH0,top+4);c.clip();put(c,GM.FA['f2' if ph=='sip' else 'f1'],FX2,top+4,FS2,(148,304));c.restore()
    desk(k,150,250,fl);bag(k,366,fl+2,.74,'open')
def father_scene(c,ph):
    fl=FLOOR[0];father2(c,ph)
    if ph=='pay':k,h=lift_scene(c,0,(-40,-30),1,True);bundle(k,404,fl-128,1.05,.10);tele(k,h,(430,fl-176),'open',-.95)
    else:lift_scene(c,0,None,0,True)
def still_client(c):
    k=Ctx(c,0);client2(c,'lit');[bundle(k,310+i*36,FLOOR[1]-96,1.1) for i in(0,1)]
def others2(c,here):
    if here==1:
        father2(c,'pay');k=Ctx(c,0);fl=FLOOR[2];step(k,fl);back(k,fl,turn(CR),0.,None);wisps(k,fl);slide(k,fl);axle(k,fl);M.DEAD[0]=None;M.body(c,fl,11.6)
    else:still_client(c)
def don_below2(c):
    o=M.body;M.body=lambda c_,fl,t:body(c_,fl,t,'fist')
    try:don_below(c)
    finally:M.body=o
def wide2(c):still_client(c);don_below2(c);father_scene(c,'sip')
SH2=[('c1',ride(1),lambda c:(others2(c,1),client_scene(c,'arrive'))),('c2',ride(1),lambda c:(others2(c,1),client_scene(c,'sign'))),('c3',ride(1),lambda c:(others2(c,1),client_scene(c,'lit'))),
     ('f1',ride(0),lambda c:(others2(c,0),father_scene(c,'pay'))),('f2',ride(0),lambda c:(others2(c,0),father_scene(c,'sip'))),('w',(520,735,.515),wide2)]
if __name__=='__main__':
    ims=[]
    for n,cam,d in SH2:
        if len(sys.argv)>1 and n not in sys.argv[1:]:continue
        sf=view(cam,d);sf.write_to_png(PTH.OUT+f'/f2_{n}.png');ims.append(Image.open(PTH.OUT+f'/f2_{n}.png').convert('RGB').resize((540,960),Image.LANCZOS))
    S_=Image.new('RGB',(550*min(3,len(ims))-10,970*((len(ims)+2)//3)-10),(255,255,255))
    for i,im in enumerate(ims):S_.paste(im,(i%3*550,i//3*970))
    S_.save(PTH.OUT+'/floors2.png')
