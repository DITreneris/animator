"""The press v3, after the 09:00 audit: a foot step on the base, the bent leg, the money's path, the wheel's kick, the note in Don's hand."""
import payday_paths as PTH
from press2 import *
import press as P1
def step(k,fl):
    """the base's foot step on Don's side"""
    rect(k,322,fl-54,34,54,STEEL,991,shadow=False,lw=2.2);rect(k,317,fl-60,42,10,LITE,992,shadow=False,lw=2)
    for x in(325,334,343):fill(k.c,x,fl-57,5,4,(.45,.48,.50))
def slide(k,fl):
    """the chute: from the table down to the mouth of the car, with a rail so it reads as a slide"""
    cut(k,[(SH0-14,fl-314),(SH0+2,fl-312),(SH0+25,fl-268),(SH0+9,fl-262)],LITE,shadow=False,lw=2.2)
    stroke(k.c,[(SH0+3,fl-318),(SH0+28,fl-271)],BRASS,4,3)
def whoosh(k,x,y0,y1):
    for dx in(-9,0,9):stroke(k.c,[(x+dx,y0+abs(dx)*.7),(x+dx,y1)],INK,2,0)
def kick(k,fl):
    """the wheel lets go: arcs round the rim"""
    c=k.c;x,y=WH[0],fl-WH[1]
    for r,a0,a1 in((RW+7,2.5,4.1),(RW+13,2.8,3.9),(RW+7,5.5,6.9),(RW+13,5.7,6.6)):
        c.set_line_cap(1);c.set_source_rgb(*INK);c.set_line_width(2.6);c.new_path();c.arc(x,y,r,a0,a1);c.stroke()
    c.set_line_cap(0)
def wisps(k,fl):
    c=k.c
    for x0,s in((X0+8,1),(X1-10,2)):
        for col,lw in((INK,5.5),((.80,.81,.82),3)):
            c.set_line_cap(1);c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(x0,fl-456);c.curve_to(x0-9,fl-466,x0+10,fl-474,x0,fl-486);c.curve_to(x0-7,fl-494,x0+6,fl-500,x0+2,fl-508);c.stroke()
    c.set_line_cap(0)
def bent_leg(c,x,fl,lean):
    """his far leg: hip, knee, shin, the foot flat on the step"""
    k=Ctx(c,0);import don_v4 as dv
    h=(x+25-150*math.sin(-lean),fl-134);an=(337,fl-70);t=62;d=math.dist(h,an);q=math.sqrt(max(0,t*t-(d/2)**2));mx,my=(h[0]+an[0])/2,(h[1]+an[1])/2
    ux,uy=(an[0]-h[0])/d,(an[1]-h[1])/d;kn=(mx+uy*q,my-ux*q)
    dark=tuple(v*.86 for v in dv.KHAKI)
    c.set_line_join(1);c.set_line_cap(1)
    def limb(a,b,w,col):
        for cc,lw in((INK,w+5),(col,w)):c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(*a);c.line_to(*b);c.stroke()
    limb(kn,(an[0],an[1]-8),33,dark);limb(h,kn,42,dv.KHAKI)
    limb_=kn;c.set_line_cap(0)
    c.set_source_rgb(*INK);c.set_line_width(2.2);c.new_path();c.arc(kn[0]-2,kn[1]+1,13,-.3,1.7);c.stroke()                       # the knee's fold
    rect(k,an[0]-20,an[1]-14,40,10,dv.KHAKI,995,shadow=False,lw=2)
    c.new_path();c.move_to(an[0]-19,an[1]-3);c.line_to(an[0]+15,an[1]-3);c.curve_to(an[0]+27,an[1]-2,an[0]+36,an[1]+1,an[0]+36,an[1]+9);c.line_to(an[0]-20,an[1]+9);c.close_path();c.set_source_rgb(.24,.18,.13);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2.4);c.stroke()
def hand_shake(k,fl,turn):
    hx,hy=handle(turn,fl)
    for q in(-1,1):
        for m in(0,1):stroke(k.c,[(hx+q*(17+6*m),hy-9),(hx+q*(20+6*m),hy),(hx+q*(17+6*m),hy+9)],INK,2.2,0)
def don3(c,fl,turn,x,lean,face,mode='full',step_=False,free=None,squash=1.,up=0.):
    df.SCHEDULE['p']=[(0,9,face,mode)];df.CUR[0]=('p',1)
    keep=don_ps._legs
    def one_leg(k,x_,feet,s,u):
        import don_v4 as dv
        q=k.c;q.save();q.translate(x_,feet);q.scale(s,s);w=don_ps.WAIST_Y
        cut(k,[(-45,w),(30,w),(20,w+26),(0,w+40),(-3,-10),(-47,-10)],dv.KHAKI,shadow=False,lw=2);cut(k,[(-50,-12),(4,-12),(6,2),(-52,2)],(.24,.18,.13),shadow=False,lw=2);q.restore()
    don_ps._legs=one_leg
    try:
        if up:
            fill(c,x-44,fl-3,92,5,(0,0,0),.28);c.save()
        if free:don2(c,fl,turn,x,lean,face,mode,free=free)
        else:
            if up:                                      # he hangs: his feet are off the floor, his hand stays on the crank
                import press as q
                hk=q.handle;q.handle=lambda t,f:(hk(t,f)[0],hk(t,f)[1]+up)
                c.translate(0,-up)
                try:don2(c,fl,turn,x,lean,face,mode)
                finally:q.handle=hk
            else:don2(c,fl,turn,x,lean,face,mode,knee=.6 if step_ else 0)
        if up:c.restore()
    finally:don_ps._legs=keep;df.CUR[0]=None
def scene3(ph,scale=2):
    fl=FLOOR[2];cx,cy,z=404,2*FH+FH/2+26,1.17
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,540*scale,960*scale);c=cairo.Context(sf);zz=z*scale;ox,oy=270*scale-cx*zz,480*scale-cy*zz
    c.set_source_surface(static(zz),round(ox-600*zz),round(oy-500*zz));c.paint();c.translate(round(ox),round(oy));c.scale(zz,zz);k=Ctx(c,0)
    desk(k,150,250,FLOOR[1]);j=ph.get('shake',0)
    c.save();c.translate(j,0);step(k,fl);c.translate(X0+40,fl);c.rotate(ph.get('tilt',0));c.translate(-X0-40,-fl);back(k,fl,ph['turn'],ph['strain'],ph.get('load'));c.restore()
    if j:
        for q,yy in((-1,fl-375),(1,fl-360)):
            xx=(X0-9) if q<0 else X1+2
            for m in range(2):stroke(c,[(xx+q*5*m,yy-13),(xx+q*(5*m+3),yy),(xx+q*5*m,yy+13)],INK,2.2,0)
    if ph.get('wisps'):wisps(k,fl)
    else:smoke(k,fl,ph.get('smoke',0),ph.get('t',.3),ph.get('tone',0))
    if ph.get('burst'):
        for bx,by,br,sd in((356,352,17,2),(424,360,16,5),(372,384,20,3),(408,392,21,6),(390,428,26,7),(350,418,20,9)):puff(k,bx,fl-by,br,1,.55,sd)
    lift(k,fl,0);rig(c,'robot',SH0+CW/2,fl,1.08,dim=.16)
    for i in range(ph['n']):bundle(k,SH0+36+i*25,fl,1.16)
    slide(k,fl)
    if ph.get('slide'):bundle(k,SH0+6,fl-266,.84,.5)
    for fx,fy,fa in ph.get('fall',()):whoosh(k,fx,fl-fy-92,fl-fy-70);bundle(k,fx,fl-fy,1.16,fa)
    c.save();c.translate(j,0);front(k,fl,ph['turn'])
    if ph.get('nohand'):grip(k,fl,ph['turn'])
    c.restore()
    if ph.get('kick'):kick(k,fl)
    don3(c,fl,ph['turn'],**ph['don'])
    if ph['don'].get('step_'):bent_leg(c,ph['don']['x'],fl,ph['don']['lean'])
    if ph.get('handshake'):hand_shake(k,fl,ph['turn'])
    if ph.get('soot'):soot(c,ph['don']['x'],fl,ph['don']['lean'],1.)
    if ph.get('sparks'):sparks(k,CAM[0],fl-330,ph['sparks'],2,1.15)
    if ph.get('sparks2'):sparks(k,WH[0]+2,fl-262,ph['sparks2'],5,.8)
    if ph.get('bolt'):bolt(k,ph['bolt'][0],fl-ph['bolt'][1],ph['bolt'][2],1.25)
    if ph.get('note'):note(k,ph['note'][0],fl-ph['note'][1],ph['note'][3],ph['note'][2])
    return sf
PH=[('1  Lengva: presas, latakas, liftas',dict(turn=0.,strain=.08,load='bundle',n=1,slide=1,don=dict(x=264,lean=-.02,face=75))),
    ('2  Pakimba visu svoriu',dict(turn=.25,strain=.42,n=2,don=dict(x=256,lean=.10,face=100,mode='full_m',up=15))),
    ('3  Traukia atgal: dreba',dict(turn=.80,strain=.72,n=4,shake=2,smoke=.35,t=.25,handshake=1,don=dict(x=270,lean=-.075,face=38))),
    ('4  Koja ant pakopos: stringa',dict(turn=.10,strain=1.03,load='jam',n=5,shake=-3,tilt=.018,smoke=.8,t=.5,tone=.3,sparks=5,bolt=(334,356,-.7),don=dict(x=278,lean=-.10,face=31,step_=True))),
    ('5  Atšoka: ratas išsprūsta',dict(turn=.62,strain=.55,n=5,fall=[(452,120,-.1)],smoke=1.35,t=.75,tone=.75,burst=1,kick=1,sparks2=4,nohand=1,soot=1,bolt=(318,95,1.2),don=dict(x=283,lean=-.09,face=119,free=(-1,-8,24,108)))),
    ('6  Tyla: vienas jam',dict(turn=.62,strain=.0,n=6,wisps=1,nohand=1,soot=1,bolt=(300,6,1.57),note=(366,318,-.12,1.45),don=dict(x=256,lean=0.,face=117,free=(-4,0,14,136))))]
if __name__=='__main__':
    H=900;S_=Image.new('RGB',(20+3*730,70+2*(H+60)+330),'#F6F3EC');d=ImageDraw.Draw(S_)
    d.text((20,14),'Presas v3: koja, pinigų kelias, finalas',font=F(32),fill='#1F2A44')
    for i,(t,p) in enumerate(PH):
        scene3(p).write_to_png(PTH.OUT+'/x.png');im=Image.open(PTH.OUT+'/x.png').convert('RGB');im.save(PTH.OUT+f'/ph{i+1}.png')
        x=20+(i%3)*730;y=70+(i//3)*(H+60);d.text((x,y),t,font=F(24),fill='#1F2A44')
        S_.paste(im.crop((0,250,1080,250+1369)).resize((710,H)),(x,y+38));S_.paste(im.resize((162,288)),(20+i*180,70+2*(H+60)+20))
    d.text((1120,2030),'Telefono dydžiu, visas kadras.\nRankos dar laukia Gemini.',font=F(22,0),fill='#444')
    S_.save(PTH.OUT+'/payday_uptimez_presas_v3.png')
