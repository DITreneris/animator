"""One physical stage with the original S3 transfers. The camera and lettering live elsewhere."""
import stage as S,actors as C,business as B,objects as O,transfer as T,poses as P
from stage import rr,ln,local,path,INK,NAVY,oval,tube
from business import LINEN,COOL,HEM
from layout import *
from shots import pose
def fixed_set():
    S.room();S.seating();S.island();S.service_tools();S.prep()
    S.folded_cloth();S.parked_tongs();S.dishes(0,'meal')
def two(p):
    with local(*p['j']['H.R'][2],-13):
        path([(-24,17),(-32,3,-34,-19,-25,-26),(-37,-67),(-40,-83,-21,-87,-17,-69),
              (-3,-34),(12,-70),(20,-84,36,-77,32,-62),(18,-22),(39,-19,37,5,21,17),
              (8,28,-14,29,-24,17)],C.SKIN,INK,7)
        path([(-27,-22),(-22,-29,1,-29,9,-19),(21,-6,9,1,-4,-7),(4,7,9,5,11,11)],C.SKIN,INK,5,False)
        ln([(28,-14),(13,-5,13,9,20,11)],INK,4)
def thumb(p):
    with local(*p['j']['H.R'][2],3):
        path([(-34,13),(-41,-7,-24,-39,8,-28),(29,-22),(53,-41,74,-27,62,-16),
              (26,7),(27,27,6,36,-18,28)],C.SKIN,INK,7)
        ln([(-12,-27),(-22,-10,-15,1,-5,0)],INK,4.7)
        ln([(-3,-25),(-12,-9,0,6,6,-6)],INK,4.7)
        ln([(13,-20),(6,-14,6,-2,18,-1)],INK,4.7)
def table(p):
    S.island();O.counter(p)
    f=p['frame']
    if 112<=f<183:
        with local(690,1240):S.cable(0,False,0,plug=f>=118)
def back(p,skip):
    for k in p['j']:
        if k not in skip:
            C.sleeve(p,k)
            if k=='E.L' and p.get('block')=='lift':C.brace(p)
            else:C.ball(p,k)
def arrival(p):
    f=p['frame'];T.base(p,'scene')
    if f<=10 or f>=17 and f<40:
        back(p,('H.L','H.R') if f<=10 else ('A.L','H.L','H.R'));T.heads(p);table(p)
        C.sleeve(p,'H.R');C.sleeve(p,'H.L')
        if f<=10:
            two(p);O.tongs(p)
        else:
            thumb(p);C.ball(p,'H.L')
            C.sleeve(p,'A.L');C.grip_back(p,'A.L',p['tong_angle'],.88)
            O.tong_shape(p);C.grip_front(p,'A.L',p['tong_angle'],.88)
            O.mark(p,'tongs','A.L')
    elif f>=40:
        back(p,['A.L']);T.heads(p);table(p)
        C.sleeve(p,'A.L');B.tongs(p);O.mark(p,'tongs','A.L')
def bib(p):
    f=p['frame'];x,y=p['h'][:2]
    with local(x,y+114):
        path([(-51,1),(1,23,19,17,52,5),(75,166),(6,185,-54,168,-76,163)],COOL,INK,7)
        path([(-48,3),(-17,20,32,14,51,5),(67,150),(24,166,-36,155,-68,148)],LINEN,INK,6)
        ln([(-59,132),(-22,141,31,147,59,132)],HEM,8)
        ln([(-24,34),(-29,111)],'#ccdae3',5)
        ln([(21,35),(24,92)],'#ccdae3',5)
        B.track(p,'cloth','collar',(0,8))
        O.mark(p,'napkin','collar')
def preparing(p):
    f=p['frame'];T.base(p,'scene')
    back(p,['A.L','H.L','H.R']);bib(p)
    for k in ('H.L','H.R'):
        C.sleeve(p,k)
        if f<140:C.open_hand(p,k,28 if k=='H.R' else -32,.73)
        else:C.ball(p,k,-9,True)
    T.heads(p)
    if f>=143:
        C.sleeve(p,'H.L');C.ball(p,'H.L',-10,True)
    table(p)
    C.sleeve(p,'A.L')
    if f in (95,96):
        # The red lead connects to the bowl, with its plug still hidden.
        with local(640,994):
            tube([(-36,1),(-44,-41,-13,-55,4,-42),(32,-30,42,-8,24,-3)],'#f23c27',13,'#6a1917',3.3)
            ln([(-36,-3),(-34,-34,-16,-41,5,-36)],'#ff9981',2)
    B.tongs(p);O.mark(p,'tongs','A.L')
    if f in (95,96):
        with local(640,1046,0,.916,1):
            path([(-63,-53),(-56,-10,-32,-1,-21,2),(21,2),(32,-1,56,-10,63,-53),
                 (55,-40,-55,-40,-63,-53)],S.hor(-57,60,'#14737d','#61bfbc','#04717a'),INK,4)
            ln([(-38,-31),(-35,-25,-30,-20,-22,-17)],'#bffff7',3.5)
            ln([(-62,-53),(-48,-34,48,-34,62,-53)],'#bffff7',5)
def meal(p):
    f=p['frame'];S.island();S.ram_module();S.short_grater();O.mark(p,'RAM','ledge');O.mark(p,'grater','ledge')
    if f<379:S.left_fork();O.mark(p,'fork_l','counter')
    if f<305:S.right_fork();O.mark(p,'fork_r','counter')
    S.pan();S.tongs_rest();S.parked_tongs();S.season();S.bowl();O.mark(p,'tongs','rest')
    O.food(p)
def fork_eva(p):
    f=p['frame']
    C.sleeve(p,'E.L');C.ball(p,'E.L',32);C.sleeve(p,'E.R')
    if f<305:C.open_hand(p,'E.R',200,.77)
    else:
        gx,gy=p['j']['E.R'][-1]
        if gy<1100:
            with local(gx,gy):
                for i in (-7,1,7):
                    tube([(i-20,129),(i-26,141,i-7,146,i+14,153)],'#ffcd37',6,'#a85e24',2)
        B.fork(p,'E.R')
    S.candle()
def pair(p):
    T.base(p,'scene')
    back(p,['H.R','H.L','E.R','E.L'])
    C.sleeve(p,'H.R');C.sleeve(p,'H.L');T.heads(p);B.veil(p);O.mark(p,'napkin','eyes')
    meal(p);fork_eva(p)
def lowering(p):
    x=176;y=p['hem_y']
    for k in ['H.R','H.L']:C.grip_back(p,k,0,.9)
    with local(x,y):
        path([(-116,7),(-62,-4,45,19,115,3),(132,116),
              (72,130,38,151,-30,134),(-85,126,-110,143,-138,104)],COOL,INK,7)
        path([(-118,4),(-55,15,66,2,118,0),(114,102),(59,130,24,106,-19,121),
              (-70,135,-92,109,-123,114)],LINEN,INK,7)
        ln([(-118,90),(-63,85,-91,114,-33,100),(30,79,51,120,112,86)],HEM,8)
        ln([(-74,23),(-52,55,-61,71,-64,78)],'#ccdbe8',5)
        ln([(78,18),(63,60)],'#ccdbe8',5)
        for k,q in (('H.R',-1),('H.L',1)):B.track(p,'hem',k,(q*116,27))
    for k in ('H.R','H.L'):C.grip_front(p,k,7,.9,k=='H.R')
    O.mark(p,'napkin','eyes' if p['frame']<=338 else 'held')
def reaction(p):
    f=p['frame'];T.base(p,'scene')
    back(p,['H.L','H.R','E.R','E.L'])
    T.heads(p)
    if f<=355:
        C.sleeve(p,'H.R');C.sleeve(p,'H.L');lowering(p)
    elif f>=368:
        C.sleeve(p,'H.R');C.ball(p,'H.R')
    meal(p);fork_eva(p)
    if f>=356:
        C.sleeve(p,'H.L');C.open_hand(p,'H.L',-76,.84);B.waiter(p)
        if f<368:
            C.sleeve(p,'H.R');C.ball(p,'H.R',12,True)
        O.mark(p,'napkin','H.L forearm')
def draw(p):
    f=p['frame'];b=p.get('block')
    if b=='two' or b=='self' or b=='lift':arrival(p)
    elif b=='prep':preparing(p)
    elif b=='pair':pair(p)
    elif b in ('reaction','waiter','fold'):reaction(p)
    else:T.make(p)
def render(f):
    p=pose(f);m=S.ctx.get_matrix();m.invert();p['inverse']=m
    draw(p)
    return p

