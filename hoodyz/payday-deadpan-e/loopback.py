"""The warped clock: the reaction beat (r3) and the loop reset (r2, slowed in r3).

The film's own cues run 0..630. Two blocks are inserted into them:
  REACT  at cue 589: the thumb is up; Hoody turns his eyes to us and gives one tired
         blink. Everything else holds. The camera is pushed in on the basement.
  RESET  at cue 606: Hoody's hand is back on the crank. One floor at a time the building
         goes back to frame 0: MY AI rides up, the boss tips his tower into his drawer,
         the manager drops his stack into his.
Every layer keeps its own clock:
  basement (Hoody, the press, the dock)   holds through both blocks, then plays to 630,
                                           whose wrap is frame 0;
  upper floors and the lift                play the reset, then their pre-roll (-24..0).
Before cue 589 every clock is the original cue: those frames draw exactly as before.
"""
from cast import *
import cast, mint
from mint import lift, machine, money, dock

REACT_AT=589; REACT=24+30       # frames of the reaction beat: r4 the frame (30), then his look (24)
HOLD=606; LENGTH=84             # frames of the reset
TOTAL=630+REACT+LENGTH          # length of the warped clock
PRE=HOLD-630                    # the upper floors resume at -24

def ease(t):t=max(0.,min(1.,t));return t*t*(3-2*t)
def win(n,a,b):return ease((n-a)/(b-a))
def lerp(p,q,t):return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)

def clocks(w):
    """(basement, upper, block, step). Block is None, 'react' or 'reset'."""
    if w<REACT_AT:return w,w,None,None
    if w<REACT_AT+REACT:return REACT_AT,REACT_AT,'react',w-REACT_AT
    v=w-REACT
    if v<HOLD:return v,v,None,None
    if v<HOLD+LENGTH:return HOLD,HOLD,'reset',v-HOLD
    return v-LENGTH,v-LENGTH-630,None,None

def zoom(w):
    """r3: 1.5x on the basement from the take until just before the reset (lesson 191).
    1.4x cut either his hair or the manager's face at an edge; 1.5x clears both."""
    z_in=win(w,557,566)
    z_out=win(w,HOLD+REACT-9,HOLD+REACT)
    return 1+.5*z_in*(1-z_out)
ANCHOR=(40,1600)                # his hair stays in, the manager's face goes fully out; the ground line keeps its height

# ---------------------------------------------------------------- drawers
BOSS_DRAWER=(104,308,672,713,'873928','2A0F0B','DD9A4E')
MGR_DRAWER=(790,940,1098,1136,'476873','16242B','9AB5B5')
def drawer_mouth(c,d,u):
    x0,x1,top,bot,front,inner,handle=d
    if u<=0:return
    box(c,x0,top,x1-x0,18*u+4,inner,3,4,I)
def drawer_front(c,d,u):
    x0,x1,top,bot,front,inner,handle=d
    if u<=0:return
    w=x1-x0;g=18*u;grow=7*u
    box(c,x0,top-1,w,bot-top+2,front)          # cover the closed handle line
    box(c,x0,top,w,g+4,inner,3,4,I)
    box(c,x0-grow,top+g,w+2*grow,bot-top,front,6,5,I)
    box(c,x0+w*.15,top+g+(bot-top)*.45,w*.7,6,handle,3)
def clip_above(c,y):
    c.save();c.rectangle(-50,-50,1180,y+50);c.clip()

# ---------------------------------------------------------------- reset timing (steps)
AI_RIDE=(0,13)
AI_SETTLE=(13,17)
BOSS=(15,49)        # drawer opens and waits, nudge, the tower pours in top first, shut, finger up
MGR=(47,82)         # drawer opens, the stack tips in, his hands hold the empty air, then let go

def elevation_at(n):
    u=win(n,*AI_RIDE)
    y=BOT+(TOP-BOT)*u
    k=n-AI_SETTLE[0]
    if 0<=k<=AI_SETTLE[1]-AI_SETTLE[0]:y+=6*sin(pi*k/4)*(1-k/4)
    return y

# ---------------------------------------------------------------- MY AI rides up
def ai_reset(c,n):
    x=X;y=elevation_at(n)
    k=win(n,0,14)                       # arms travel from the thumb to the frame-0 rest
    turn=-.42*(1-win(n,2,15))
    R.A.myai(c,x,y,S,eye='open',look=(0,-6*win(n,2,8)+6*win(n,12,17)),arms=(None,None),turn=turn,tilt=0)
    AW.coin_window(c,x+turn*22*S,y-130*S,1-win(n,20,34))     # r5c: the coin in its chest, gone by the top
    rel_start={-1:(510-X,1476-BOT),1:(682-X,1414-BOT)}
    for q in (-1,1):
        sh=(x+q*72*S,y-168*S)
        h=lerp((x+rel_start[q][0],y+rel_start[q][1]),(x+q*86,y-44),k)
        side=1
        if q==1:
            # The near arm changes its bend side only while it is straight.
            flip=win(n,5,9)
            d=dist(sh,h)
            h=lerp(h,lerp(sh,h,136*S/d),sin(pi*flip))
            side=1 if flip<.5 else -1
        e=elbow(sh,h,68*S,68*S,side)
        pipe(c,[sh,e,h],milk,20,4.7)
        if q==1 and n<2:glove(c,h,milk,.96,q,'thumb',q*.07)
        else:
            dot(c,*h,17,milk,4.5)
            dot(c,h[0]-q*10,h[1]-9,8,milk,3.8)

# ---------------------------------------------------------------- the boss
def fall(n,start,length):
    u=max(0.,min(1.,(n-start)/length))
    return u*u                         # gravity: slow off the edge, fast into the drawer
def boss_steps():
    a=BOSS[0]
    return dict(open=(a,a+5),reach=(a+2,a+8),tip=(a+8,a+11),pour=a+10,small=(a+22,7.),
                shut=(a+29,a+33),up=(a+26,a+34),cup=(a+27,a+34))
POUR_STEP=.8; POUR_FALL=6.
def boss_tower(c,n):
    """r3b: the nudge tips the top over the desk's edge and the tower pours in, top first:
    every coin falls on its own under gravity into the open drawer."""
    x0,y0=DESK[-1];lean=tower_lean(HOLD);t0=boss_steps()['pour']
    mouth=BOSS_DRAWER[2]+16
    for i in range(12):
        x=x0-lean*(i/11)**1.16;y=y0-i*EXEC
        u=(n-(t0+(11-i)*POUR_STEP))/POUR_FALL
        if u>=1:continue
        if u<=0:
            stack(c,x,y,1,EXEC,56,False)
        else:
            tx=min(270,max(140,x-60))
            c.save();c.translate(x+(tx-x)*ease(u),y+(mouth-y)*u*u)
            c.rotate((.35 if i%2 else -.3)*u)
            stack(c,0,0,1,EXEC,56,False);c.restore()
    u=(n-(t0+11*POUR_STEP))/POUR_FALL      # the face coin goes with the bottom one
    if u<1:
        u=max(0,u)
        c.save();c.translate(-60*ease(u),(mouth-(y0-31))*u*u);coin(c,x0+1,y0-31,31);c.restore()
def boss_small(c,n):
    u=fall(n,*boss_steps()['small'])
    if u>=1:return
    x=first_cash(HOLD)
    c.save();c.translate(-10*u,150*u)
    stack(c,x,644,2,EXEC,53,False);coin(c,x+1,619,24)
    c.restore()
def boss_reset(n):
    st=boss_steps()
    withdraw=1-win(n,*st['reach'])
    reach=win(n,*st['reach'])
    tip=win(n,*st['tip'])
    up=win(n,*st['up'])
    def bez(p0,p1,p2,t):return lerp(lerp(p0,p1,t),lerp(p1,p2,t),t)
    hand=bez((232,600),(338,520),(262,376),reach)   # up and round the far side of the tower
    hand=lerp(hand,(236,384),tip)                   # one nudge
    hand=bez(hand,(300,420),(318,560),win(n,st['tip'][1]+1,st['tip'][1]+8))  # and straight down: he does not watch it fall
    hand=lerp(hand,(333,479),up)                    # and the finger back where frame 0 has it
    action=reach*(1-up)
    x=173+2*action-38*withdraw;y=477+breath_bridge(n,0.)+action
    sh=(x+62,y+119)
    e_film=xy((252,616),(.43*hand[0]+142,min(619,hand[1]+69)),action)
    d=dist(sh,hand);L=124
    if d<2*L-1:
        a=elbow(sh,hand,L,L,1);b=elbow(sh,hand,L,L,-1)
        e_ik=a if a[1]>b[1] else b                  # canon: the elbow low
    else:e_ik=xy(sh,hand,.5)
    # IK only once the hand is back down: up at the tower the film's own elbow (already approved) stays
    ik=win(n,st['tip'][1],st['tip'][1]+6)*(1-win(n,st['up'][1]-3,st['up'][1]))
    cx,cy,_=cup(HOLD)
    OV.update(ceo_h=hand,ceo_action=action,ceo_withdraw=withdraw,ceo_point=n>=st['reach'][0],
              ceo_reach=0,ceo_elbow=lerp(e_film,e_ik,ik),
              ceo_cup=(cx+(cup(PRE)[0]-cx)*win(n,*st['cup']),cy,0))
    return win(n,*st['open'])-win(n,*st['shut'])

# ---------------------------------------------------------------- the manager
def mgr_steps():
    a=MGR[0]
    return dict(open=(a,a+5),drop=(a+7,a+17),letgo=(a+25,MGR[1]),shut=(a+17,a+21))
def mgr_reset(n):
    st=mgr_steps()
    letgo=win(n,*st['letgo'])           # r3b: about 8 frames of hands holding a stack that is gone
    start=manager_hands(HOLD);end=manager_hands(PRE)
    hands=[lerp(p,q,letgo) for p,q in zip(start,end)]
    a,b=MGR
    OV.update(mgr_hands=hands,mgr_bar=0,mgr_guard=1-win(n,a+25,b-2),mgr_hug=1-win(n,a+25,b-2),
              mgr_watch=.52*(1-win(n,a+25,b)))
    return win(n,*st['open'])-win(n,*st['shut']),fall(n,st['drop'][0],10.)
def mgr_stack(c,n,drop):
    if drop>=1:return
    x=stash(HOLD,1);y=COUNT_Y
    clip_above(c,MGR_DRAWER[2]+18)
    # r3b: it tips forward off the edge and drops, instead of sliding down as a block
    c.save();c.translate(x-44,y);c.rotate(-.55*min(1,3*drop));c.translate(-(x-44),-y)
    c.translate(-26*drop,170*drop)
    stack(c,x,y,inventory(HOLD)[1],PITCH,44)
    c.restore()
    c.restore()

def breath_bridge(n,phase):
    # Two running breaths cross-faded, so both ends meet the film's own breath.
    t=n/LENGTH
    return (1-t)*breath(HOLD+n,phase)+t*breath(HOLD-LENGTH+n,phase)

# ---------------------------------------------------------------- frames
def layers(c,fb,fu,fa):
    ch=ceo(c,fu)
    manager(c,fu)
    machine(c,fb)
    lift(c,fa)
    ai(c,fa)
    dock(c)
    hoody(c,fb)
    desks(c)
    money(c,fu)       # after the reset fu==fb-630, so money() also draws the first blank's flight
    manager_front(c,fu)
    award_front(c,fb)
    if 540<=fa<POST[1]:
        p=claw(fa,-1)
        h=last_coin(fa)
        glove(c,p,milk,.80,-1,'hold',atan2(p[1]-h[1],p[0]-h[0]))
    glove(c,*ch)

def react_frame(c,k):
    """r4: the thumb is up and MY AI dispenses the frame into his palm (AW.DISPENSE steps).
    Then Hoody's eyes come off it to us, one tired blink, then hold."""
    OV.clear()
    centre,clip,hand=AW.dispense(min(k,AW.DISPENSE))
    OV['ai_left']=hand;OV['in_react']=True
    OV['award_hold']=AW.GRAB[0]+1<=k<AW.LET[0]+1
    if k<AW.DISPENSE:
        g0,d0=last_look(REACT_AT-1e-6)
        at=ramp(k,2,7)*(1-ramp(k,AW.GIVE[1]-2,AW.GIVE[1]+3))   # to the slit, then down at the frame in his hand
        down=ramp(k,AW.GIVE[1]-2,AW.GIVE[1]+3)
        OV['hoody_look']=(g0+4*at-14*down,d0+10*at+14*down)
        # r5: hope as the frame slides out, it sags once it is in his hand and he sees what it is
        OV['hoody_hope']=ramp(k,2,6)*(1-ramp(k,AW.GIVE[1]+1,AW.GIVE[1]+6))
        OV['hoody_lid']=.53*(1-OV['hoody_hope'])
        try:
            layers(c,REACT_AT,REACT_AT,REACT_AT)
            AW.slit(c,ramp(k,0,2)*(1-ramp(k,AW.SLIDE[1]-1,AW.SLIDE[1]+1)))
            AW.draw(c,centre,0.,clip)
            if k>=AW.GIVE[1]-1:AW.fingers(c,REACT_AT)
            if OV['award_hold']:glove(c,hand,milk,.80,-1,'hold',pi-.1)
        finally:OV.clear()
        return
    k-=AW.DISPENSE
    OV['ai_left']=hand;OV['in_react']=True
    g0,d0=last_look(REACT_AT-1e-6);g0,d0=g0-14,d0+14       # from the frame in his hand
    t=win(k,2,8)
    OV['hoody_look']=(g0*(1-t),d0*(1-t))
    lid=.53                                    # his deadpan lids from the take
    OV['hoody_lid']=lid+.25*win(k,9,12)-.25*win(k,18,22)
    OV['hoody_blink']=13<=k<16
    OV['hoody_dy']=7*win(k,4,12)*(1-win(k,17,23))   # r3b: one exhale, the shoulders drop and come back
    try:
        layers(c,REACT_AT,REACT_AT,REACT_AT)
        AW.draw(c,AW.palm_centre(REACT_AT));AW.fingers(c,REACT_AT)
    finally:OV.clear()

def reset_frame(c,n):
    OV.clear()
    look=win(n,*AI_RIDE)
    back=1-win(n,34,46)
    OV['hoody_look']=(15*win(n,0,6)*back,-16*look*back)   # his eyes follow his coin up the shaft
    OV['ceo_breath']=breath_bridge(n,0.)
    OV['mgr_breath']=breath_bridge(n,2.1)
    bdraw=boss_reset(n)
    mdraw,drop=mgr_reset(n)
    if n<MGR[0]:OV.update(mgr_hands=manager_hands(HOLD),mgr_bar=0,mgr_guard=1,mgr_hug=1,mgr_watch=.52)
    ch=ceo(c,HOLD)
    manager(c,HOLD)
    machine(c,HOLD)
    keep=mint.elevation
    mint.elevation=lambda f:elevation_at(n+f-HOLD)
    try:lift(c,HOLD)
    finally:mint.elevation=keep
    ai_reset(c,n)
    dock(c)
    hoody(c,HOLD)
    desks(c)
    drawer_mouth(c,BOSS_DRAWER,bdraw)
    clip_above(c,BOSS_DRAWER[2]+18*bdraw+2)
    boss_tower(c,n)
    boss_small(c,n)
    c.restore()
    drawer_front(c,BOSS_DRAWER,bdraw)
    drawer_mouth(c,MGR_DRAWER,mdraw)
    mgr_stack(c,n,drop)
    drawer_front(c,MGR_DRAWER,mdraw)
    manager_front(c,HOLD)
    u=ramp(n,*AW.MELT)                           # r4: the frame melts away while the building resets
    if u<1:
        c.push_group();AW.nail(c);c.pop_group_to_source();c.paint_with_alpha((1-u)**.7)
    AW.melt(c,u)
    glove(c,*ch)
    OV.clear()

def picture_at(c,w):
    fb,fu,block,n=clocks(w)
    if block=='react':react_frame(c,n)
    elif block=='reset':reset_frame(c,n)
    else:layers(c,fb,fu,fu)
