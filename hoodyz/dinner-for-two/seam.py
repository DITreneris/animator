"""One physical pass at the G3.S5 splice. Every frame is drawn in world coordinates.
There is one timebase. Alternate B changes only the lens between F474 and F487.
"""
from pathlib import Path
import math, json, hashlib, csv, sys
import cairo
import stage as S, actors as C, business as B, objects as O, transfer as T, world as W, graphics as G
from layout import arm,between,mix,ease,sat,plus,first,service
from shots import pose,CAM,INSERT
from poses import ROW,ROOT,LENGTHS
from stage import local, path, oval, tube, rr, ln, INK
from actors import fromlocal
PREROLL=list(range(459,474))
END=list(range(474,504))
START=list(range(30))
CORE=END+START
ALL=PREROLL+CORE
CUT=list(range(474,488))
OUT=ROOT/'review'
QA=ROOT/'qa'
def name(f):return 'F%03d'%f
def letter(f,take):return 'B' if take=='B' and f in CUT else 'A'
def pathof(f,take='A'):
    return ROOT/'frames'/letter(f,take)/(name(f)+'.png')
def lens(f,take):return INSERT if letter(f,take)=='B' else CAM['W']
def interpolate(a,b,t):return [between(x,y,t) for x,y in zip(a,b)]
def arc(a,b,t,offset):
    return plus(between(a,b,t),tuple(4*t*(1-t)*d for d in offset))
def start(f):
    # S4 key exposures are stationary reference drawings. Move the arms between them.
    p=pose(f)
    if 5<=f<=10:
        s=pose(4);e=first(11)
        u=ease((f-4)/7)
        p.update(h=between(s['h'],e['h'],u),look=between(s['look'],e['look'],u),
                 turn=mix(s['turn'],e['turn'],u),mode='open' if f<=6 else 'happy',
                 tong_angle=mix(s['tong_angle'],e['tong_angle'],u))
        for k in ('A.L','H.L','H.R'):
            p['j'][k]=interpolate(s['j'][k],e['j'][k],u)
        # Keep the V legible through F007, flex the middle finger as his wrist turns.
        t=ease((f-7)/4)
        p['j']['H.R'][2]=arc((78,856),(175,829),t,(0,-6))
        p['j']['H.R'][1]=between((61,975),(61,941),t)
        p['tong_origin']=p['j']['H.L'][2]
        # Follow a shallow arc up from behind the ledge. F011 is the last unheld exposure.
        elbows=[(641,1036),(631,1031),(605,1020),(578,1029),(548,1037),(517,1025)]
        wrists=[(613,1060),(620,990),(572,971),(524,1001),(471,1043),(417,1036)]
        arm(p,'A.L',elbows[f-5],wrists[f-5])
    elif 17<=f<=22:
        a=first(16);b=pose(23)
        t=(f-16)/7;u=ease(t)
        p.update(h=between(a['h'],b['h'],u),e=between(a['e'],b['e'],u),
                 look=between(a['look'],b['look'],u),mode='happy' if f<=20 else 'focus',
                 tong_angle=mix(-52,-4,u),tong_origin=arc((361,909),(404,883),u,(14,-17)))
        for k in ('A.L','H.L','H.R'):
            p['j'][k]=interpolate(a['j'][k],b['j'][k],u)
        # Single hinge controls both moving tips and the grip centre throughout.
        p['j']['A.L'][2]=fromlocal(p['tong_origin'],p['tong_angle'],(0,76))
        p['j']['H.L'][2]=arc((233,868),(280,1051),u,(24,0))
        v=ease((f-20)/3)
        p['j']['H.R'][2]=between((175,829),(152,865),v)
    elif f>=24:
        # A small nod toward his own chest. Tips close, rebound and reopen over the pan.
        u=ease((f-23)/3) if f<=26 else ease((30-f)/4)
        p['h']=(176+4*u,670+10*u,-4+6*u)
        p['j']['H.R'][2]=(152+5*u,865+5*u)
        p['tong_origin']=(404,883-5*u)
        p['j']['A.L'][2]=fromlocal(p['tong_origin'],p['tong_angle'],(0,76))
    p['jaw']={14:.48,15:1.,16:.50,17:.12,24:1.,25:.61,26:.22}.get(f,0)
    p['gesture']='two' if f<8 else 'fold' if f<10 else 'point' if f<22 else 'thumb'
    return p
def ending(f):
    p=service(f)
    p.update(eexpr='evacalm',mode='open',look=(7,-6),gesture='one')
    if 475<=f<=479:
        # The nod is behind the action. The square, both of Hoody's hands and his gaze stay put.
        u=math.sin(math.pi*(f-474)/6)**2
        p['a']=plus(p['a'],(0,7*u))
    if 489<=f<=501:
        # A breath settles into the exact S4 pose before the restart. No wrist slide.
        u=ease((f-488)/4) if f<=492 else ease((502-f)/10)
        p['h']=(180-u,697-6*u,8-1.6*u)
        for k in ('H.L','H.R'):
            p['j'][k][0]=plus(p['j'][k][0],(0,-5*u))
            p['j'][k][1]=plus(p['j'][k][1],(0,-2*u))
    return p
def newpose(f):
    if f in START:return start(f)
    if f in PREROLL or f in END:return ending(f)
    raise ValueError('This shot review contains F459–503 and F000–029 only.')
def turning_hand(p):
    # The extended index traces a continuous arc as the other finger curls into the palm.
    f=p['frame']
    with local(*p['j']['H.R'][2],(13 if f==8 else 42)):
        ht=-52 if f==8 else -32
        path([(-24,17),(-32,3,-34,-19,-25,-26),(-30,ht+9),
              (-32,ht-8,-15,ht-14,-10,ht+4),(-4,-30),(10,-68),(13,-86,37,-80,32,-62),
              (19,-21),(41,-18,36,6,21,17),(8,28,-14,29,-24,17)],C.SKIN,INK,7)
        path([(-27,-22),(-22,-29,1,-29,9,-19),(21,-6,9,1,-4,-7),(4,7,9,5,11,11)],C.SKIN,INK,5,False)
        ln([(28,-14),(13,-5,13,9,20,11)],INK,4)
def jaws(p):
    # The invariant portion up to the gripped handle matches the S3 drawing.
    d=p['jaw'];f=p['frame']
    if not d:
        O.tong_shape(p);return
    with local(*p['tong_origin'],p['tong_angle']):
        for q in (-1,1):
            tube([(0,0),(q*7,53),(q*(24-11*d),111),(q*(19-10*d),126)],'#dce5ec',10,INK,3)
            with local(q*(20-11*d),124,14*q*(1-d)):
                rr(-8,-9,16,30,6,'#32657b',INK,3)
                ln([(-3,-3),(-3,12)],'#97d6e5',2.2)
        oval(0,0,9,9,'#ffb631',INK,4);oval(0,0,2.4,2.4,INK)
        B.track(p,'hinge','H.L' if f<15 else 'free',(0,0))
        B.track(p,'lower grip','A.L' if f>=12 else 'free',(0,76))
def welcome(p):
    f=p['frame']
    if f<=4:W.arrival(p);return
    T.base(p,'scene')
    W.back(p,('H.R','H.L','A.L'))
    T.heads(p)
    if f<7:
        C.sleeve(p,'A.L')
        C.open_hand(p,'A.L',mix(-24,-70,ease((f-5)/6)),.8)
    W.table(p)
    # The reaching arm passes the lip above the small bowl on its way forward.
    C.sleeve(p,'H.L')
    if f>=7:C.sleeve(p,'A.L')
    a=p['tong_angle']
    holders=(['H.L'] if f<=14 else [])+(['A.L'] if f>=12 else [])
    O.mark(p,'tongs',' + '.join(holders))
    for k in holders:C.grip_back(p,k,a,.88)
    jaws(p)
    for k in holders:C.grip_front(p,k,a,.88,k=='H.L')
    if 7<=f<=11:C.open_hand(p,'A.L',mix(-24,-70,ease((f-5)/6)),.8)
    if 15<=f<=19:C.open_hand(p,'H.L',33+18*ease((f-16)/3),.83)
    if f>=20:C.ball(p,'H.L')
    C.sleeve(p,'H.R')
    {'two':W.two,'fold':turning_hand,'point':O.point,'thumb':W.thumb}[p['gesture']](p)
def draw(f,take='A',w=1080,words=True):
    surface=S.new_canvas(w,w*16//9);S.ctx.scale(w/1080,w/1080)
    view=lens(f,take);a,b,z=view
    c=S.ctx;c.save();c.scale(z,z);c.translate(-a,-b)
    p=newpose(f);m=c.get_matrix();m.invert();p['inverse']=m
    if f in START:welcome(p)
    else:T.make(p)
    c.restore()
    if words:p['type']=G.draw(f,view,p)
    p['camera']='W' if view==CAM['W'] else 'B'
    p['view']=view
    return surface,p
def render():
    traces=[]
    for take,seq in [('A',ALL),('B',CUT)]:
        for f in seq:
            src,p=draw(f,take);src.write_to_png(str(pathof(f,take)))
            rec={k:v for k,v in p.items() if k not in ('row','inverse','legs')}
            traces.append(rec)
    (QA/'trace.json').write_text(json.dumps(traces,indent=1,ensure_ascii=False)+'\n')
    print(len(traces),'distinct compositions exported')
if __name__=='__main__':render()

