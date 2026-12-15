"""One master, one draw order per physical interaction. Static S3 proofs."""
from pathlib import Path
import math,sys,json,hashlib
import stage as S,actors as C,business as B,objects as O,poses as P
from layout import *
from stage import local,ln,rr,oval,INK,NAVY
ROOT=P.ROOT
def legs_e(p):
    legs=[]
    for q in (-1,1):
        x=846+q*47;u=ease((p['frame']-40)/18)
        pts=[between((x,1265),(845+q*35,1270),u),between((x,1436),(782+q*51,1341),u),between((x,1628),(841+q*36,1505),u)]
        S.shadow(x,1660,57,9,.15);C.limb(pts,C.E.LEG if q<0 else C.E.LEG_FAR,46,7)
        rr(pts[2][0]-48+5*u,1614-122*u,83-7*u,42-8*u,18,C.E.SHOE,INK,7-u)
        legs.append(pts+[(x,1660)])
    return legs
def spring(p):
    t,z,c=p['jump'],p['lift'],p['crouch'];legs=[]
    level=mix(1275,1300,sat((p['frame']-286)/8))-z
    centre=mix(481,315,t)
    for q in (-1,1):
        hip=plus(between((499+q*43,1114),(351.5+q*43,1182),t),(0,c-z))
        knee=plus(between((489+q*45,1181),(343+q*44,1243),t),(c*.68,c*.46-z))
        foot=(centre+q*mix(34,38,t),level-(33 if t>.02 else 31))
        if z==0:S.shadow(foot[0],level,29,6,.22)
        C.limb([hip,knee,foot],C.W,46,8)
        if t>.02:
            oval(*knee,23+3*t,23+3*t,C.W,INK,6)
            rr(foot[0]-31,foot[1]-25,62,54,24,'#edf4fb',INK,8)
        legs.append([hip,knee,foot,(foot[0],level)])
    p['props']['feet']=[centre,level,z]
    return legs
def jumping_body(p):
    (lx,ly),(rx,ry)=C.torso_points(p,'A');cx=(lx+rx)/2;cy=(ly+ry)/2
    top=cy-61;end=mix(1154,1215,p['jump'])-p['lift']+p['crouch']
    rr(lx,top,rx-lx,end-top,65,C.W,INK,10)
    oval(cx+14*p['jump'],cy+57,44,45,C.V.CHEST,INK,7)
def base(p,mode):
    f=p['frame']
    if mode=='scene':S.room()
    else:
        rr(0,0,1080,1920,0,'#faf6ee')
        rr(0,1661,1080,260,0,'#e5e9ec')
        ln([(0,1660),(1080,1660)],'#abb8c4',4)
    S.seating()
    jump=257<=f<294
    p['legs']={}
    for id,legs,body in [('H',C.hoody_legs,C.hoody_torso),('E',legs_e if f<58 else C.eva_legs,C.eva_torso),
                         ('A',spring if jump else C.bot_legs,jumping_body if jump else C.bot_torso)]:
        p['legs'][id]=legs(p);body(p)
    if f==294:p['props']['feet']=[315,1300,0]
def heads(p):
    C.hoody_head(p);C.eva_head(p);C.bot_head(p)
def make(p,mode='scene'):
    f=p['frame'];base(p,mode)
    scene=mode=='scene'
    def island():
        if scene:S.island();O.counter(p)
    def back(skip,ungripped=()):
        for k in p['j']:
            if k not in skip:
                C.sleeve(p,k)
                if k not in ungripped:C.ball(p,k)
    if f<=16:
        back(['H.R','H.L','A.L']);heads(p)

        island()
        C.sleeve(p,'H.L');C.sleeve(p,'A.L');O.tongs(p)
        C.sleeve(p,'H.R');O.point(p)
    elif f<=76:
        back(['A.L','A.R'],['H.R']);heads(p);C.sleeve(p,'A.R')
        B.pass_cloth(p)
        if f==70:C.open_hand(p,'H.R',78,.79)
        if f>=75:C.open_hand(p,'A.R',-34,.8)
        O.mark(p,'napkin',' + '.join(p['cloth_grips'][::-1]))
        island();C.sleeve(p,'A.L');B.tongs(p);O.mark(p,'tongs','A.L')
    elif f<=208:
        B.bib(p);O.mark(p,'napkin','collar')
        back(['A.R','A.L'],['H.R','H.L'])
        C.ball(p,'H.R',-14,True);C.ball(p,'H.L',23,True)
        heads(p);C.sleeve(p,'A.R');C.palm_stop(p)
        with local(*p['j']['A.R'][2],12):B.track(p,'palm','H.brow' if 184<=f<=207 else 'free',(-28,-4))
        island();C.sleeve(p,'A.L');O.shaker(p);O.season_flight(p)
    elif f<=236:
        back(['A.R','E.R']);heads(p);C.sleeve(p,'A.R')
        if f<=231:
            C.grip_back(p,'A.R',11,.94);O.caught_fabric(p);C.grip_front(p,'A.R',11,.94)
            O.mark(p,'napkin','collar + A.R' if f==227 else 'A.R')
        else:
            C.open_hand(p,'A.R',-49,.93)
            if f<236:O.toss(p);O.mark(p,'napkin','air')
            else:B.veil(p);O.mark(p,'napkin','eyes')
        island();C.sleeve(p,'E.R');C.open_hand(p,'E.R',191,.77)
    elif f<=294:
        back(['E.R'],['H.R','H.L']);heads(p);B.veil(p);O.mark(p,'napkin','eyes')
        island();C.sleeve(p,'E.R')
        if f==294:C.open_hand(p,'E.R',208,.77)
        elif f>=289:C.open_hand(p,'E.R',mix(227,208,ease((f-289)/5)),.77)
        else:O.rim_hand(p)
    else:
        heads(p);island()
        C.sleeve(p,'E.L');C.ball(p,'E.L',32)
        C.sleeve(p,'E.R');B.fork(p,'E.R')
        if scene:S.candle()
        C.sleeve(p,'A.L');C.point_up(p)
        C.sleeve(p,'A.R');B.fork(p,'A.R')
        C.sleeve(p,'H.L');B.waiter(p);C.sleeve(p,'H.R')
        O.mark(p,'napkin','H.L forearm')
        if f>=406:O.raised_grater(p);O.mark(p,'grater','H.L')
        else:C.open_hand(p,'H.L',178,.78)
        if f>=415:O.raised_board(p);O.mark(p,'RAM','H.R')
        elif f==414:C.open_hand(p,'H.R',120,.72)
        else:C.ball(p,'H.R',-30)
        O.shaving(p);O.final_chip(p)
    # Text lives above the world camera in composition.py.
