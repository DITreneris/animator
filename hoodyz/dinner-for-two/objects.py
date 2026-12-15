"""One parent per prop and explicit separate paths for the two transfers."""
import stage as S,actors as C,business as B,poses as P
from stage import local,ln,rr,oval,tube,path,INK,hor,NAVY
from actors import grip_back, grip_front,fromlocal
from business import track,HEM,LINEN,COOL
from layout import *
from math import atan2,degrees
def mark(p,name,owner):
    if name in p['owners']:raise ValueError('Duplicate '+name)
    p['owners'][name]=owner
def point(p):
    with local(*p['j']['H.R'][2],-24):
        path([(-24,17),(-42,-9,-18,-39,6,-25),(26,-19,69,-23,76,-14),(84,-1,65,4,27,3),(37,23,17,34,-8,27)],C.SKIN,INK,7)
        ln([(-10,-5),(3,-19,19,-9,16,3)],INK,5)
        ln([(11,9),(28,8)],INK,4)
def tong_shape(p):
    with local(*p['tong_origin'],p['tong_angle']):
        for q in (-1,1):
            tube([(0,0),(q*7,53),(q*24,111),(q*19,126)],'#dce5ec',10,INK,3)
            with local(q*20,124,14*q):
                rr(-8,-9,16,30,6,'#32657b',INK,3)
                ln([(-3,-3),(-3,12)],'#97d6e5',2.2)
        oval(0,0,9,9,'#ffb631',INK,4);oval(0,0,2.4,2.4,INK)
        track(p,'hinge','H.L' if p['frame']<15 else 'free',(0,0))
        track(p,'lower grip','A.L' if p['frame']>=12 else 'free',(0,76))
def tongs(p):
    f=p['frame'];a=p['tong_angle'];holders=[]
    if f<15:holders.append('H.L')
    if f>=12:holders.append('A.L')
    mark(p,'tongs',' + '.join(holders))
    for k in holders:grip_back(p,k,a,.88)
    tong_shape(p)
    for k in holders:grip_front(p,k,a,.88,k=='H.L')
    if f==11:C.open_hand(p,'A.L',-70,.8)
    if f>=15:C.open_hand(p,'H.L',33,.83)
def rim_hand(p):
    # The outermost pixel of the index lies at the visible contour of the wooden tray.
    g=p['j']['E.R'][2]
    with local(*g):
        path([(15,-16),(34,4,21,24,7,30),(-19,40,-30,42,-40,32),(-61,38,-68,37,-68,30),
              (-68,21,-45,17,-37,14),(-25,7,-24,-8,-16,-14)],C.E.SKIN_E,INK,6)
        ln([(-36,14),(-30,13,-30,24,-19,24)],INK,4)
        ln([(-27,33),(-18,37,-11,28,-10,19)],INK,4)
        ln([(-11,34),(-1,34,2,25,2,17)],INK,4)
        track(p,'rim fingertip','E.R',(-71,30))
def caught_fabric(p):
    f=p['frame'];x,y=p['loose_corner'];u,v=p['j']['A.R'][2]
    with local(0,0):
        path([(x-7,y+3),(x+18,y-12,x+53,y+38,u+13,v-14),(u+8,v+33),
              (u-31,v+68,x+21,y+124,x-21,y+87),(x-34,y+33,x-20,y+48,x-7,y+3)],COOL,INK,6)
        path([(x,y),(x+47,y+24,u-43,v-11,u+13,v-14),(u+10,v+23),
              (u-41,v+38,x+37,y+84,x-16,y+77),(x-17,y+57,x+5,y+29,x,y)],LINEN,INK,6)
        ln([(x-7,y+64),(x+55,y+74,u-31,v+18,u+4,v+5)],HEM,8)
        ln([(x+20,y+19),(x+34,y+31,x+29,y+36,x+28,y+43)],'#c4d2e0',5)
        if f==227:
            path([(x-24,y-6),(x-3,y+11,x+12,y+9,x+34,y+10),(x+34,y+23),(x-8,y+24,x-22,y+12,x-24,y-6)],NAVY,INK,4)
        track(p,'tuck','collar' if f==227 else 'free',(x,y))
        track(p,'hem','A.R',(u,v))
def toss(p):
    # Width unfolds in air. The two eyes stay readable until the final drop.
    f=p['frame']
    x,y,w,h,ang={232:(274,696,191,88,17),233:(245,631,235,96,7),
                 234:(221,585,274,113,-3),235:(211,614,311,132,-7)}[f]
    with local(x,y,ang,w/320,h/143):
        path([(-151,21),(-179,-21,-127,-57,-156,-73),(-70,-93,-48,-40,11,-68),
              (70,-100,130,-39,167,-87),(159,-40,136,-11,147,21),(32,34,-91,69,-151,21)],COOL,INK,7)
        path([(-154,-34),(-85,-56,8,7,80,-31),(110,-47,149,-11,164,-27),
              (139,5,157,48,122,57),(53,76,-44,27,-126,69),(-156,47)],LINEN,INK,7)
        ln([(-144,41),(-38,6,66,61,124,39),(145,14,132,11,140,-9)],HEM,10)
        ln([(-85,-25),(-73,-1,-83,9,-79,19)],'#c0d2df',6)
        ln([(91,-19),(86,1,100,6,98,23)],'#c0d2df',6)
        track(p,'cloth flight','air')
def shaker(p):
    f=p['frame'];n=sum(f>=a for a in (189,197,203))
    a=p['shake']
    # Preserve the held S2 drawing at the contact.
    if f<=185:B.shaker(p)
    else:
        grip_back(p,'A.L',a,.92)
        B.move_prop(p,'shaker','A.L',lambda:S.season(3-n),a,0,S.A['season'],(0,4))
        grip_front(p,'A.L',a,.92)
    p['props']['cap']=fromlocal(p['j']['A.L'][2],a,(0,-79))
def loose_part(which,pct):
    if which<2:
        rr(-6,-9,12,27,1,'#b4cad1',INK,3)
        for k in range(3):ln([(-8,1+6*k),(7,-4+6*k)],'#233348',2.4)
        rr(-12,-19,24,12,3,'#cfdee5',INK,3)
    else:
        for j in (-1,1):
            for v in [-10,0,10]:ln([(v,14*j),(v,21*j)],'#1d2534',6);ln([(v,14*j),(v,20*j)],'#f7cc63',2.3)
        rr(-20,-14,40,28,3,'#202537',INK,2.4);oval(-12,-7,2.8,2.8,'#7dcdd3')
def season_flight(p):
    f=p['frame']
    for i,(release,landing,dx,dy,a) in enumerate([(189,194,-35,-29,-38),(197,202,19,35,62),(203,208,6,-16,21)]):
        if not release<=f<=landing:continue
        r=state(release)
        start=fromlocal(r['j']['A.L'][2],r['shake'],(0,-79))
        end=(690+dx,1235+.58*dy)
        t=(f-release)/(landing-release)
        x=mix(start[0],end[0],t);y=mix(start[1],end[1],t*t)
        p['props']['season'+str(i+1)]=[x,y,release,landing]
        if f==landing:continue
        with local(x,y,0,1,1-.42*t):
            with local(0,0,a+170*(1-t)):loose_part(i,t)
def food(p):
    f=p['frame'];d=float(p['row']['tray_deg'])
    S.board(d)
    for which in (-1,1):
        a,b=S.platepos(d,which);S.plate(a,b)
        with local(a,b):
            track(p,'P1' if which==-1 else 'P2','board')
            if which==-1 and f>=70:S.pasta(d)
            elif which==1 and f>=183:
                n=sum(f>=k for k in [194,202,208])
                S.cable(d,n>0,n)
def counter(p):
    f=p['frame']
    if f<379:
        S.ram_module();S.short_grater();S.left_fork();S.right_fork()
        mark(p,'fork_l','counter');mark(p,'fork_r','counter')
        mark(p,'RAM','ledge');mark(p,'grater','ledge')
    else:
        if f<415:S.ram_module();mark(p,'RAM','ledge')
        if f<406:S.short_grater();mark(p,'grater','ledge')
    S.pan();S.tongs_rest()
    if f<40:
        with local(406,997,0,.68,.365):S.pasta(0)
    if not 183<=f<=208:S.season()
    S.bowl()
    if f<379:S.candle()
    if f>=183:S.parked_tongs();mark(p,'tongs','rest')
    if f<70:S.folded_cloth();mark(p,'napkin','ledge')
    food(p)
def raised_grater(p):
    angle=p['gr_angle']
    grip_back(p,'H.L',angle,.95)
    B.move_prop(p,'grater','H.L',S.short_grater,angle,19,S.A['grater'],p['gr_offset'])
    grip_front(p,'H.L',angle,.95)
def raised_board(p):
    angle=p['ram_angle'];n=3 if p['frame']>=471 else 4
    grip_back(p,'H.R',angle,.98)
    B.move_prop(p,'RAM','H.R',lambda:S.ram_module(n),angle,17,S.A['ram'],p['ram_offset'])
    grip_front(p,'H.R',angle,.98,True)
def final_chip(p):
    f=p['frame']
    if f<P.CHIP_CAUGHT:return
    frac=float(p['row']['chip_drop_pct'])/100
    # The square slides to the lower lip and waits there until it breaks free.
    x,y=between((305,1163),(401,1158),ease((f-P.CHIP_CAUGHT)/3))
    # Slide off the corner, then drift horizontally with a quadratic vertical fall.
    if f>=P.CHIP_FALL:x=mix(412,429,sat((f-P.CHIP_FALL)/(P.CHIP_LAND-P.CHIP_FALL)))
    y=mix(y,1253,frac)
    p['props']['chip']=[x,y,frac]
    owner='grater' if f<P.CHIP_FALL else ('air' if f<P.CHIP_LAND else 'P2')
    track(p,'RAM4',owner,(x,y))
    with local(x,y,mix(17 if f<P.CHIP_FALL else 11,-13,frac)):
        if f>=P.CHIP_LAND:oval(1,10,26,10,(.13,.09,.07,.29))
        for q in (-1,1):
            for b in (-11,0,11):
                rr(b-3,15*q-5,6,10,1,'#ffc251',INK,2.3)
        rr(-19,-16,38,32,4,'#243348',INK,3.8)
        ln([(-12,-10),(9,-10)],'#7790a2',3.3)
        oval(-11,-7,2.4,2.4,'#ffe292')
def shaving(p):
    f=p['frame']
    if 446<=f<=450:
        t=min(1,(f-446)/3)
        x,y=337+21*t,1184+74*t*t
        p['props']['shaving']=[x,y]
        with local(x,y,33+t*81):
            ln([(-6,1),(-1,-6,9,4,7,9)],INK,7)
            ln([(-6,1),(-1,-6,9,4,7,9)],'#d8edc8',3)

