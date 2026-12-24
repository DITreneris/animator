"""The press v2: the struggle in six phases. The construction is v1's; new: load reactions, code-drawn smoke, sparks, a loose bolt, soot, Don's library faces."""
import payday_paths as PTH
import press as P
from press import *
import rv_don_faces as df
df.DIR=PTH.PIC+'don_gemini/library_v2/faces';df.install()
import json
df._META.update({int(q):dict(v['box']) for q,v in json.load(open(df.DIR+'/cut/faces.json')).items()})
import random
GREY=[(.60,.61,.63),(.72,.73,.75),(.84,.85,.86)]
def puff(k,x,y,r,a=1.,tone=0,seed=1):
    """one clean smoke cloud: a scalloped ink edge, a lighter heart"""
    c=k.c;rn=random.Random(seed);n=7;c.push_group()
    B=[(x+r*.62*math.cos(i*2*math.pi/n+seed),y+r*.50*math.sin(i*2*math.pi/n+seed),r*(.42+.16*rn.random())) for i in range(n)]+[(x,y,r*.6)]
    c.set_source_rgb(*INK)
    for bx,by,br in B:c.arc(bx,by,br+1.6,0,7);c.fill()
    base=tuple(v*(1-.35*tone) for v in GREY[1]);c.set_source_rgb(*base)
    for bx,by,br in B:c.arc(bx,by,br,0,7);c.fill()
    c.set_source_rgb(*(min(1,v*1.13) for v in base))
    for bx,by,br in B[4:7]:c.arc(bx-r*.08,by-r*.12,br*.62,0,7);c.fill()
    c.pop_group_to_source();c.paint_with_alpha(a)
def smoke(k,fl,amt,t=0.,tone=0.):
    """two streams from the press's crown: they rise to the ceiling and run along it. amt 0..1, t: the clock (1 = one puff's life)"""
    if amt<=0:return
    for q,(sx,dirx) in enumerate(((X0+6,-1),(X1-8,.45))):
        for i in range(5):
            u=((i/5+t+.1*q)%1.);r=(6+21*u)*(.55+.7*amt)
            x=sx+dirx*(8*u+70*max(0,u-.35)*amt*1.6);y=fl-452-30*min(1,u*2.2)+3*math.sin(6*u+q)
            puff(k,x,y+7,r,(1-max(0,u-.6)/.4)*min(1,.5+amt*.6),tone,i+3*q)
def sparks(k,x,y,n,seed=1,s=1.):
    c=k.c;rn=random.Random(seed)
    for i in range(n):
        a=-math.pi*(.08+.84*(i+.5)/n)+rn.uniform(-.12,.12);r0,r1=(15+rn.uniform(0,6))*s,(31+rn.uniform(0,16))*s
        p,q=(x+r0*math.cos(a)*1.3,y+r0*math.sin(a)),(x+r1*math.cos(a)*1.3,y+r1*math.sin(a))
        stroke(c,[p,q],(1,.80,.20),4*s,3);c.set_source_rgb(1,.97,.75);c.arc(*q,2.4*s,0,7);c.fill()
def bolt(k,x,y,a,s=1.):
    c=k.c;c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);rect(k,-3,0,6,15,LITE,981,shadow=False,lw=1.7);cut(k,[(-8,-7),(8,-7),(10,-2),(8,2),(-8,2),(-10,-2)],LITE,shadow=False,lw=1.8);c.restore()
def note(k,x,y,s=1.,a=0.):
    c=k.c;c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    cut(k,[(-24,-9),(-13,-14),(-6,-8),(4,-15),(13,-9),(24,-12),(21,2),(25,9),(12,8),(3,14),(-8,8),(-19,13),(-22,2)],ns['NOTE'],shadow=False,lw=2)
    c.set_source_rgb(*ns['NOTE_DK']);c.set_line_width(1.4)
    for p in([(-13,-14),(-8,2),(-19,13)],[(4,-15),(1,1),(3,14)],[(13,-9),(12,8)]):
        c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.stroke()
    txt(c,'100',-3,4,11,(.16,.22,.16));c.restore()
def soot(c,x,fl,lean,amt=1.):
    """face only, clear of the eyes: a smudge on the brow and one on the cheek; his shirt keeps the ketchup alone"""
    c.save();c.translate(x,fl);c.rotate(lean);c.scale(S,S);c.set_source_rgba(.17,.14,.14,.92*amt)
    for pts in([(-11,-335),(-4,-346),(7,-342),(16,-349),(25,-341),(20,-334),(12,-336),(6,-329),(-1,-333),(-7,-328)],[(11,-265),(18,-272),(26,-269),(32,-275),(34,-264),(27,-260),(24,-253),(18,-258)]):
        n=len(pts);m=[((pts[i][0]+pts[(i+1)%n][0])/2,(pts[i][1]+pts[(i+1)%n][1])/2) for i in range(n)]
        c.move_to(*m[-1])
        for i in range(n):p=pts[i];q=m[i];c.curve_to(*p,*p,*q)
        c.close_path();c.fill()
    c.set_line_width(2);c.set_line_cap(1)
    for l in([(-16,-340),(-9,-344)],[(29,-334),(33,-329)],[(27,-248),(20,-246)]):c.move_to(*l[0]);c.line_to(*l[1]);c.stroke()
    c.restore()
def don2(c,fl,turn,x,lean,face,mode='full',knee=0.,free=None,left=(-8,0),squash=1.):
    df.SCHEDULE['p']=[(0,9,face,mode)];df.CUR[0]=('p',1)
    c.save();c.translate(x,fl);c.scale(1+(1-squash)*.6,squash);c.translate(-x,-fl)
    try:
        if free:
            import don_v4 as dv
            o=dv.staff_badge;dv.staff_badge=lambda*a,**kw:None
            try:ST._canon_draw(lambda:don_ps.don(Ctx(c,0),x,fl,S,pose=free,lean=lean,knee=knee))
            finally:dv.staff_badge=o
        else:
            don(c,fl,turn,x=x,lean=lean,knee=knee,left=left)
    finally:c.restore();df.CUR[0]=None
def scene(ph,scale=2):
    fl=FLOOR[2];cx,cy,z=404,2*FH+FH/2+26,1.17
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,540*scale,960*scale);c=cairo.Context(sf);zz=z*scale;ox,oy=270*scale-cx*zz,480*scale-cy*zz
    c.set_source_surface(static(zz),round(ox-600*zz),round(oy-500*zz));c.paint();c.translate(round(ox),round(oy));c.scale(zz,zz);k=Ctx(c,0)
    desk(k,150,250,FLOOR[1])
    j=ph.get('shake',0)
    c.save();c.translate(j,0)
    c.save();c.translate(X0+40,fl);c.rotate(ph.get('tilt',0));c.translate(-X0-40,-fl);back(k,fl,ph['turn'],ph['strain'],ph.get('load'));c.restore()
    c.restore()
    if j:
        for q,yy in((-1,fl-250),(-1,fl-110),(1,fl-375),(-1,fl-385)):
            xx=(X0-9) if q<0 else X1+2
            for m in range(2):stroke(c,[(xx+q*5*m,yy-13),(xx+q*(5*m+3),yy),(xx+q*5*m,yy+13)],INK,2.2,0)
    smoke(k,fl,ph.get('smoke',0),ph.get('t',.3),ph.get('tone',0))
    if ph.get('burst'):
        for bx,by,br,sd in((356,352,17,2),(424,360,16,5),(372,384,20,3),(408,392,21,6),(390,428,26,7),(350,418,20,9)):puff(k,bx,fl-by,br,1,.55,sd)
    lift(k,fl,0);rig(c,'robot',SH0+CW/2,fl,1.08,dim=.16)
    cut(k,[(SH0-12,fl-311),(SH0+26,fl-296),(SH0+26,fl-288),(SH0-12,fl-300)],LITE,shadow=False,lw=2)
    for i in range(ph['n']):bundle(k,SH0+36+i*25,fl,1.16)
    for f in ph.get('fall',()):bundle(k,f[0],fl-f[1],1.16,f[2])
    c.save();c.translate(j,0);front(k,fl,ph['turn'])
    if ph.get('nohand'):grip(k,fl,ph['turn'])
    c.restore()
    don2(c,fl,ph['turn'],**ph['don'])
    if ph.get('soot'):soot(c,ph['don']['x'],fl,ph['don']['lean'],ph['soot'])
    if ph.get('sparks'):sparks(k,CAM[0],fl-330,ph['sparks'],2,1.15)
    if ph.get('bolt'):bolt(k,*[ph['bolt'][0],fl-ph['bolt'][1],ph['bolt'][2]],1.25)
    if ph.get('note'):note(k,ph['note'][0],fl-ph['note'][1],1.15,ph['note'][2])
    return sf
PH=[('1  Lengva: švarus pluoštas',dict(turn=0.,strain=.10,load='bundle',n=0,fall=[(446,188,.06)],don=dict(x=264,lean=-.02,face=75))),
    ('2  Spaudžia visu svoriu',dict(turn=.46,strain=.55,n=2,don=dict(x=256,lean=.13,face=100,mode='full_m',squash=.975))),
    ('3  Traukia atgal: dreba, dūmai',dict(turn=.80,strain=.80,n=4,shake=2,smoke=.35,t=.25,don=dict(x=274,lean=-.075,face=38))),
    ('4  Koja į presą: stringa',dict(turn=.10,strain=1.02,load='jam',n=5,shake=-3,tilt=.018,smoke=.85,t=.5,tone=.3,sparks=5,bolt=(338,352,-.7),don=dict(x=292,lean=-.13,face=31,knee=.85))),
    ('5  Atšoka: dūmų pliūpsnis',dict(turn=.62,strain=.25,n=5,fall=[(446,176,-.14)],burst=1,smoke=1.35,t=.75,tone=.75,nohand=1,soot=1.,bolt=(330,60,1.2),don=dict(x=284,lean=-.09,face=119,free=(-1,-8,24,108)))),
    ('6  Tyla: vienas suglamžytas',dict(turn=.62,strain=.04,n=6,smoke=.22,t=.6,nohand=1,soot=1.,bolt=(338,8,1.57),note=(470,88,.15),don=dict(x=262,lean=0.,face=117,free=(-8,0,8,0))))]
if __name__=='__main__':
    H=900;S_=Image.new('RGB',(20+3*730,70+2*(H+60)+330),'#F6F3EC');d=ImageDraw.Draw(S_)
    d.text((20,14),'Presas v2: vargas auga šešiais žingsniais',font=F(32),fill='#1F2A44')
    for i,(t,p) in enumerate(PH):
        scene(p).write_to_png(PTH.OUT+'/x.png');im=Image.open(PTH.OUT+'/x.png').convert('RGB');im.save(PTH.OUT+f'/ph{i+1}.png')
        x=20+(i%3)*730;y=70+(i//3)*(H+60);d.text((x,y),t,font=F(24),fill='#1F2A44')
        S_.paste(im.crop((0,250,1080,250+1369)).resize((710,H)),(x,y+38))
        S_.paste(im.resize((162,288)),(20+i*180,70+2*(H+60)+20))
    d.text((1120,2030),'Telefono dydžiu, visas kadras.\nVeidai iš Dono bibliotekos: 75, 100, 38, 31, 119, 117.\nRankos ir koja dar laukia Gemini.',font=F(22,0),fill='#444')
    S_.save(PTH.OUT+'/payday_uptimez_presas_v2.png')
