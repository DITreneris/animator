"""The press v4: the wheel really comes off, the money climbs to the robot's shoulder (still six bundles), he hangs with both feet off the floor, the robot parks on his note."""
import payday_paths as PTH
from press3 import *
import press3 as Q
HUBXY=lambda fl:(WH[0],fl-WH[1])
def bent_wheel(k,x,y,r,a,bend=0.,sx=1.,rot=0.,crank_=True):
    """the hand wheel as one loose thing; bend: the spokes bow and the rim goes oval before it lets go"""
    c=k.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(sx*(1+.10*bend),1-.09*bend)
    c.new_path();c.arc(0,0,r,0,7);c.set_source_rgb(*INK);c.set_line_width(14.5);c.stroke();c.arc(0,0,r,0,7);c.set_source_rgb(*RED);c.set_line_width(10);c.stroke()
    c.set_line_cap(1)
    for i in range(5):
        b=a+.6+i*2*math.pi/5;e=((r-3)*math.cos(b),(r-3)*math.sin(b));m=(e[0]*.5-e[1]*.42*bend,e[1]*.5+e[0]*.42*bend)
        for col,lw in((INK,9),(RED,5.5)):c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(0,0);c.curve_to(*m,*m,*e);c.stroke()
    if crank_:
        e=((CR)*math.cos(a),(CR)*math.sin(a));stroke(c,[(0,0),e],BRASS,10,4)
    disc(k,0,0,10,LITE,2);disc(k,0,0,4.5,DARK,1.4);c.restore();c.set_line_cap(0)
def axle(k,fl):
    x,y=HUBXY(fl);rect(k,x-9,y,18,WH[1]-140,DARK,961,shadow=False,lw=2);disc(k,x,y,13,DARK,2.2);disc(k,x,y,7.5,LITE,1.8);disc(k,x,y,2.6,DARK,0)
PYR=[(0,0),(1,0),(2,0),(.5,1),(1.5,1),(1,2)]
def pile(k,fl,n):
    for i in range(n):
        q,row=PYR[i];bundle(k,SH0+33+q*30,fl-row*64,1.16)
def shoes_hang(c,x,fl,lean,up):
    """both shoes under the trouser legs, toes down, a clear gap to the floor"""
    c.save();c.translate(x,fl-up);c.rotate(lean);c.scale(S,S)
    for q,r in((-24,.28),(20,.40)):
        c.save();c.translate(q,-2);c.rotate(r);c.move_to(-15,-4);c.line_to(13,-4);c.curve_to(23,-3,29,2,28,9);c.line_to(-16,9);c.close_path();c.set_source_rgb(.24,.18,.13);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2);c.stroke();c.restore()
    c.restore()
def scene4(ph,scale=2,fx=True):
    fl=FLOOR[2];cx,cy,z=404,2*FH+FH/2+26,1.17
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,540*scale,960*scale);c=cairo.Context(sf);zz=z*scale;ox,oy=270*scale-cx*zz,480*scale-cy*zz
    c.set_source_surface(static(zz),round(ox-600*zz),round(oy-500*zz));c.paint();c.translate(round(ox),round(oy));c.scale(zz,zz);k=Ctx(c,0)
    desk(k,150,250,FLOOR[1]);j=ph.get('shake',0) if fx else 0;D=dict(ph['don'])
    c.save();c.translate(j,0);step(k,fl);c.translate(X0+40,fl);c.rotate(ph.get('tilt',0));c.translate(-X0-40,-fl);back(k,fl,ph['turn'],ph['strain'],ph.get('load'));c.restore()
    if j:
        for q,yy in((-1,fl-375),(1,fl-360)):
            xx=(X0-9) if q<0 else X1+2
            for m in range(2):stroke(c,[(xx+q*5*m,yy-13),(xx+q*(5*m+3),yy),(xx+q*5*m,yy+13)],INK,2.2,0)
    if fx:
        if ph.get('wisps'):wisps(k,fl)
        else:smoke(k,fl,ph.get('smoke',0),ph.get('t',.3),ph.get('tone',0))
        for bx,by,br,sd in ph.get('puffs',()):puff(k,bx,fl-by,br,1,.5,sd)
    lift(k,fl,0);rb=ph.get('robot',0);rig(c,'robot',SH0+CW/2+rb,fl,1.08,dim=.16)
    pile(k,fl,ph['n']) if not ph.get('pile_dx') else (c.save(),c.translate(ph['pile_dx'],0),pile(k,fl,ph['n']),c.restore())
    slide(k,fl)
    if ph.get('slide'):bundle(k,SH0+6,fl-266,.84,.5)
    for fx_,fy,fa in ph.get('fall',()):whoosh(k,fx_,fl-fy-92,fl-fy-70);bundle(k,fx_,fl-fy,1.16,fa)
    w=ph.get('wheel')
    c.save();c.translate(j,0)
    if w:
        axle(k,fl)
        if not w.get('late'):bent_wheel(k,w['x'],fl-w['y'],RW-5,w['a'],0,w.get('sx',1),w.get('rot',0))
    else:
        x,y=HUBXY(fl);rect(k,x-9,y,18,WH[1]-140,DARK,961,shadow=False,lw=2);bent_wheel(k,x,y,RW-5,crank(ph['turn']),ph.get('bend',0))
    c.restore()
    if D.get('up'):shoes_hang(c,D['x'],fl,D['lean'],D['up'])
    don3(c,fl,ph['turn'],**D)
    if D.get('step_'):bent_leg(c,D['x'],fl,D['lean'])
    if w and w.get('late'):
        for r0,r1,a0,a1 in((58,58,2.2,3.5),(65,65,2.4,3.3)):
            c.set_line_cap(1);c.set_source_rgb(*INK);c.set_line_width(2.6);c.new_path();c.arc(w['x'],fl-w['y'],r0,a0-1.6,a1-1.6);c.stroke();c.new_path();c.arc(w['x'],fl-w['y'],r0,a0+1.5,a1+1.5);c.stroke()
        bent_wheel(k,w['x'],fl-w['y'],RW-5,w['a'],.25,w.get('sx',1),w.get('rot',0))
    if fx:
        if ph.get('handshake'):hand_shake(k,fl,ph['turn'])
        if ph.get('sparks'):sparks(k,CAM[0],fl-330,ph['sparks'],2,1.15)
        if ph.get('sparks2'):sparks(k,*HUBXY(fl),ph['sparks2'],5,1.1)
        if ph.get('bolt'):bolt(k,ph['bolt'][0],fl-ph['bolt'][1],ph['bolt'][2],1.25)
    if ph.get('soot'):soot(c,D['x'],fl,D['lean'],1.)
    if ph.get('note'):note(k,ph['note'][0],fl-ph['note'][1],ph['note'][3],ph['note'][2])
    if ph.get('under'):
        x=SH0+CW/2+rb                                        # the robot's tyre stands on his note
        c.save();c.translate(x+4,fl-3);c.scale(1.5,.62);note(k,0,0,1.);c.restore()
        c.save();c.rectangle(x-28,fl-52,56,47);c.clip();rig(c,'robot',x,fl-5,1.08,dim=.16);c.restore()
        for q in(-1,1):stroke(c,[(x-44-7*q,fl-30),(x-34-7*q,fl-30)],INK,2,0)
    return sf
PH=[('1  Lengva: presas, latakas, liftas',dict(turn=0.,strain=.08,load='bundle',n=1,slide=1,don=dict(x=264,lean=-.02,face=75))),
    ('2  Pakimba: abi pėdos ore',dict(turn=.12,strain=.42,n=2,don=dict(x=262,lean=.05,face=100,mode='full_m',up=27))),
    ('3  Traukia atgal: dreba',dict(turn=.80,strain=.72,n=3,shake=2,smoke=.3,t=.25,handshake=1,bend=.25,don=dict(x=270,lean=-.075,face=38))),
    ('4  Stringa: ratas linksta',dict(turn=.10,strain=1.03,load='jam',n=5,shake=-3,tilt=.018,smoke=.7,t=.5,tone=.3,sparks=5,bolt=(334,356,-.7),bend=1.,don=dict(x=278,lean=-.10,face=31,step_=True))),
    ('5  Avarija: ratas nulekia',dict(turn=.62,strain=.55,n=5,fall=[(452,150,-.1)],smoke=.9,t=.75,tone=.6,puffs=[(410,418,17,6),(372,408,15,3)],sparks2=7,soot=1,wheel=dict(x=346,y=118,a=.9,sx=.82,rot=-.35,late=1),don=dict(x=283,lean=-.09,face=119,free=(-1,-8,24,108)))),
    ('6  Tyla: vienas jam',dict(turn=.62,strain=.0,n=6,wisps=1,soot=1,wheel=dict(x=350,y=51,a=2.2,sx=.9,rot=.1),note=(366,318,-.12,1.45),don=dict(x=256,lean=0.,face=117,free=(-4,0,14,136))))]
FIN=[('7a  Iškrenta iš rankos',dict(turn=.62,strain=0.,n=6,wisps=1,soot=1,wheel=dict(x=350,y=51,a=2.2,sx=.9,rot=.1),note=(446,196,.5,1.3),don=dict(x=256,lean=.02,face=119,free=(-4,0,26,70)))),
     ('7b  Robotas užvažiuoja. Šypsosi.',dict(turn=.62,strain=0.,n=6,wisps=1,soot=1,under=1,robot=30,wheel=dict(x=350,y=51,a=2.2,sx=.9,rot=.1),don=dict(x=256,lean=0.,face=117,free=(-4,0,8,0))))]
if __name__=='__main__':
    A=PH+FIN;H=790;Wd=623;S_=Image.new('RGB',(20+4*643,70+2*(H+60)+300),'#F6F3EC');d=ImageDraw.Draw(S_)
    d.text((20,14),'Presas v4: ratas, pinigų krūva, finalo antras smūgis',font=F(32),fill='#1F2A44')
    for i,(t,p) in enumerate(A):
        scene4(p).write_to_png(PTH.OUT+'/x.png');im=Image.open(PTH.OUT+'/x.png').convert('RGB');im.save(PTH.OUT+f'/ph{i+1}.png')
        x=20+(i%4)*643;y=70+(i//4)*(H+60);d.text((x,y),t,font=F(24),fill='#1F2A44')
        S_.paste(im.crop((0,250,1080,250+1369)).resize((Wd,H)),(x,y+38));S_.paste(im.resize((152,270)),(20+i*170,70+2*(H+60)+10))
    d.text((1410,1800),'Telefono dydžiu, visas kadras.\nRankos ir 4 kadro koja laukia Gemini.',font=F(22,0),fill='#444')
    S_.save(PTH.OUT+'/payday_uptimez_presas_v4.png')
    scene4(PH[3][1],fx=False).write_to_png(PTH.OUT+'/payday_koja_gemini_work.png')
