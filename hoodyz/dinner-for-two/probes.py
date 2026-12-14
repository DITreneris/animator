"""Layer measurements from production geometry. Any helper redrawing an actor uses a separate pose copy."""
from art import *
import numpy as np
from math import dist
import poses as P
from tools.check_trace import required,assess
def mask(p,fn,region=(0,0,1080,1920),view=(0,0,1),alpha=150):
    x,y,w,h=region; a,b,z=view
    sf=S.new_canvas(w,h)
    S.ctx.translate(-x,-y);S.ctx.scale(z,z);S.ctx.translate(-a,-b)
    m=S.ctx.get_matrix();m.invert()
    fn(dict(p,inverse=m,contacts=[],props={},owners={}))
    sf.flush()
    return np.frombuffer(sf.get_data(),np.uint8).reshape((h,w,4))[:,:,3]>alpha
def board(p):
    B.move_prop(p,'RAM','H.R',lambda:S.ram_module(3 if p['frame']>=471 else 4),p['ram_angle'],17,S.A['ram'],p['ram_offset'])
def grate(p):
    B.move_prop(p,'grater','H.L',S.short_grater,p['gr_angle'],19,S.A['grater'],p['gr_offset'])
def teeth(p):
    r=(0,875,501,515)
    return int(np.count_nonzero(mask(p,board,r)&mask(p,grate,r)))
def eyes(p):
    with S.local(*p['h'],1.083):
        for i in (-1,1):S.oval(i*42,8,23,27,'#111111')
def visible(p):
    f=p['frame']
    if not 232<=f<=355:return None
    r=(0,430,480,500)
    cloth=mask(p,O.toss if f<236 else drape,r)
    eye=mask(p,eyes,r)
    return int((eye & ~cloth).sum())
if __name__=='__main__':
    print([(f,v) for f in range(232,356) if (v:=visible(key(f)))>0])
    print([(f,teeth(key(f))) for f in range(415,461)])


def critical(p):
    f=p['frame'];cam=p['cam']
    if cam=='R':
        C.hoody_head(p);C.bot_head(p)
        if f<=367:drape(p)
        else:B.waiter(p)
        for k in ('H.L','H.R'):
            C.sleeve(p,k)
            if f>=368:C.ball(p,k)
    elif cam=='B':
        O.final_chip(p);board(p);grate(p)
    else:
        for i in ((1,) if cam=='I' else (-1,1)):S.plate(*S.platepos(float(p['row']['tray_deg']),i))
        if cam=='W':C.hoody_legs(p)
        if 257<=f<=288:O.rim_hand(p)
        if f>=471:O.final_chip(p)
def tail_target(p):
    if p['row']['speaker']=='Hoody':
        x,y,a=p['h'];a=radians(a)
        pos=(x+(122*cos(a)-18*sin(a))*1.083,y+68*cos(a)*1.083)
    else:
        v=p.get('turn',{58:-.22,444:.52}.get(p['f']))
        a=radians(float(p['row']['AI_head_tilt_deg']))
        dx=82+v*40-abs(v)*30
        pos=(p['a'][0]+(dx*cos(a)+8*sin(a))*C.Z,p['a'][1]+(dx*sin(a)-8*cos(a))*C.Z)
    x,y=shots.screen(p['view'],pos)
    return (x+20,y)
def dseg(v,a,b):
    dx=b[0]-a[0];dy=b[1]-a[1]
    t=max(0,min(1,((v[0]-a[0])*dx+(v[1]-a[1])*dy)/(dx**2+dy**2)))
    return math.dist(v,(a[0]+t*dx,a[1]+t*dy))
def observe(p):
    f=p['frame'];p['row']=P.ROW[f]
    g=p['type'];j=p['j'];w={a['item']:a for a in p['contacts']}
    def pt(k):return w[k]['world']
    def spot(coords):return C.fromlocal(p['h'][:2],p['h'][2],tuple(k*1.083 for k in coords))
    err={}
    def gap(label,key,dst):
        if isinstance(dst,str):
            if w[key]['owner']!=dst:raise ValueError((f,key,dst,w[key]))
            dst=j[dst][2]
        err[label]=round(dist(pt(key),dst),5)
    for label,prop,who in [('tongs_HL','hinge','H.L'),('tongs_AL','lower grip','A.L'),
            ('napkin_AR','cloth.B','A.R'),('napkin_HR','cloth.A','H.R'),('napkin_HL','cloth.B','H.L'),
            ('shaker_AL','shaker','A.L'),('hem_AR','hem','A.R'),('fork_ER','pasta fork','E.R'),
            ('fork_AR','cable fork','A.R'),('grater_HL','grater','H.L'),('ram_HR','RAM','H.R')]:
        if label in required(f):gap(label,prop,who)
    if 'tuck' in w and w['tuck']['owner']=='collar':
        gap('cloth_collar','tuck',C.fromlocal(p['h'][:2],p['h'][2],(-7,116)) if f!=227 else p['loose_corner'])
    if 'palm' in w and w['palm']['owner']=='H.brow':
        err['palm_brow']=round(dseg(pt('palm'),spot((74,-34)),spot((18,-12))),5)
    if p.get('touch'):
        theta=radians(float(p['row']['tray_deg'])-(153 if f>=280 else 0))
        gap('tray_ER','rim fingertip',(540+286*cos(theta),1240+160.16*sin(theta)))
    for k,i,anchor in [('eva_seat','E','right_seat'),('bot_seat','A','left_seat')]:
        if k in p:err['seat_'+i]=dist(S.A[anchor],p[k])
    if 'cloth' in w and w['cloth']['owner']=='left forearm':gap('cloth_forearm','cloth',between(*j['H.L'][1:],.48))
    over=teeth(p) if f>=415 else None
    if 'teeth' in required(f):
        # A nonempty intersection of both opaque silhouettes is a zero 2D separation.
        if over:err['teeth']=0.
    opened=visible(p)
    action=mask(p,critical,view=p['view'],alpha=127)
    bottom=int(np.flatnonzero(action.any(axis=1))[-1])+1
    lengths=[dist(x,y)-budget for k,(a,b,c) in j.items() for x,y,budget in [(a,b,P.LENGTHS[k[0]][0]),(b,c,P.LENGTHS[k[0]][1])]]
    return dict(frame=f,eyes_hidden=opened==0,eye_pop=p.get('hexpr')=='reveal' and p.get('gain',1)>1.6,
        seated='bot_seat' in p,rail=g['label'],bubble=g['bubble'],antenna=p['light'],
        plate_ids=[a['item'] for a in p['contacts'] if a['item'] in ['P1','P2']],
        P1=pt('P1'),P2=pt('P2'),errors_px=err,boxes=[z['box'] for z in g['boxes']],
        min_text_margin=min(z['inset'] for z in g['boxes']),tail_error=round(dist(g['tail'],tail_target(p)),5) if g['bubble'] else 0,
        story_bottom=bottom,scale=[1,round(C.Z*461.5/P.HEIGHT,5),1],pasta_parent=p['pasta'],cable_parent=p['cable'],
        eye_zone_visible_pixels=opened,grater_ram_shared_pixels=over,max_overreach_px=round(max(0,max(lengths)),6),
        cam=p['cam'],hash=p['sha256'])

