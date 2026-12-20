"""Shared press, load, lift and acting cues at the original 30 fps score rate."""
from math import sin,cos,tau,pi,sqrt,hypot,dist,acos,atan2
from bisect import bisect_right
from dataclasses import dataclass
from edit import COUNT,frame,cue,set_marks
X=550
TOP,MID,BOT=694,1117,1560
HUB=(347,1505)
CAM=(937,1505)
CRANK=47
RADIUS=56
PIN=31
ROD=225
S=.80
HS=.78
MONEY_Y=1531
DESK={-1:(344,644),1:(745,1072)}
PITCH=17
EXEC=22
def mix(a,b,u):return a+(b-a)*u
def xy(a,b,u):return tuple(mix(x,y,u) for x,y in zip(a,b))
def ramp(f,a,b):
    v=max(0.,min((f-a)/(b-a),1.))
    return v*v*(3-2*v)
def hold(f,a,b,e,h):return ramp(f,a,b)-ramp(f,e,h)
def keyed(f,keys):
    for (a,wa),(b,wb) in zip(keys,keys[1:]):
        if f<=b:return xy(wa,wb,ramp(f,a,b))
    return keys[-1][1]
def value(f,keys):
    for (a,wa),(b,wb) in zip(keys,keys[1:]):
        if f<=b:return mix(wa,wb,ramp(f,a,b))
    return keys[-1][1]

@dataclass(frozen=True)
class Load:
    down:int
    dock:int
    up:int
    mid:int
    to_top:int
    top:int
    small:tuple
    big:tuple
    hits:tuple
    def delivery(self,q):return self.small if q==1 else self.big
    def count(self,q):return len(self.hits)//3*(1 if q==1 else 2)

LOADS=(
    Load(10,51,62,85,106,127,(88,102),(130,146),(-3,12,30)),
    Load(188,241,252,271,289,309,(274,285),(312,324),(64,83,103,123,141,205)),
    Load(350,375,383,399,417,434,(402,414),(437,451),
         (248,256,264,273,282,291,300,309,318,328,339,355))
)
STRIKES=tuple(t for l in LOADS for t in l.hits)+(426,)
def arrival(hit):return hit+14
def pieces(l,q):return [h for j,h in enumerate(l.hits) if (1 if j%3==2 else -1)==q]
set_marks(list(STRIKES)+[x for l in LOADS for x in (*l.small,*l.big,l.mid,l.top,l.up)]+
          [6,152,161,167,179,187,190,195,328,337,343,348,356,374,393,410,440,464,469,489,505,516])

def brake(f,l,q):
    # The heavier car runs just above floor level and then settles on its springs.
    u=(f-(l.mid if q==1 else l.top))
    return (3+(.62 if q==1 else .53)*len(l.hits))*value(u,[(-4,0),(0,-1),(2,.28),(5,0)])
def elevation(f):
    y=TOP
    for l in LOADS:
        y+=(BOT-TOP)*ramp(f,l.down,l.dock)
        y+=(MID-BOT)*ramp(f,l.up,l.mid)
        y+=(TOP-MID)*ramp(f,l.to_top,l.top)
        y+=brake(f,l,1)+brake(f,l,-1)
    return y+(BOT-TOP)*ramp(f,477,513)

# A longer pull with one small slip, then the only actual jam of the shift.
DRAG=((141,0),(149,.285),(162,.409),(177,.485),(183,.533),(190,.617),
      (195,.568),(200,.713),(205,1))
LAST=((355,0),(363,.335),(374,.529),(381,.407),(393,.576),(401,.452),
      (410,.662),(416,.614),(421,.762),(426,1))
# A single downward finger motion, the courier registering it, then the drive.
TAPS=(6,179,348,464)
def respond(f):
    return sum(hold(f,t+1,t+5,t+8,t+14) for t in TAPS)
def heave(f):
    return (.36*hold(f,181,190,191,196)+.42*hold(f,196,201,202,206)+
            .72*hold(f,365,374,375,381)+.94*hold(f,383,393,394,402)+
            hold(f,402,410,411,416))
def effort(f):return .42*hold(f,151,186,202,219)+hold(f,353,367,419,439)
def jam(f):return hold(f,358,370,418,426)
def slam(f):return .54*hold(f,196,202,203,212)+hold(f,412,421,423,434)
def fatigue(f):return .08+.30*ramp(f,69,166)+.62*ramp(f,220,382)
def desk_brace(f):return hold(f,149,170,213,233)
def body_angle(f):
    # Clockwise from the right shoulder. A planted hand, a full-body lean,
    # then the weight stays forward until the handle starts moving again.
    return (.11*desk_brace(f)+.07*hold(f,254,321,351,365)+
            .14*hold(f,352,367,441,459)+.26*jam(f)*heave(f)+
            .27*hold(f,413,425,436,451)+.18*hold(f,572,595,604,628))
def tower_lean(f):
    # The upper coins slip left after landing. The centre of mass remains
    # inside the base of the stack. The executive makes room for them.
    return value(f,[(451,0),(458,42),(464,88),(469,80),(475,83)])
def hugging(f):
    return ramp(f,505,517)
def binding(f):
    # r2: the first bind of the next cycle starts before the cut, so it is also
    # played at 623..630 (it was only in the pre-roll, and the seam jumped).
    return (hold(f,-7,-1,3,11)+hold(f,35,43,51,64)+hold(f,208,218,237,248)+
            .63*hold(f,331,341,350,355)+hold(f-630,-7,-1,3,11))
def turns(f):
    i=bisect_right(STRIKES,f)-1
    if i<0:return (f-STRIKES[0])/15
    a=STRIKES[i]
    if i==len(STRIKES)-1:
        # The next pay cycle begins three frames before the cut. Angle, pin,
        # belt and the blank leaving the die continue on frame zero.
        if f>=627:return 22+turns(f-630)
        coast=.693*ramp(f,a,a+16)+.017*hold(f,a+10,a+16,a+16,a+20)
        wind=max(0,(f-605)/22)
        return i+coast+.307*(.42*wind**2+.58*wind**5)
    if a==141:return i+value(f,DRAG)
    if a==355:return i+value(f,LAST)
    b=STRIKES[i+1]
    if a in (30,205):
        return i+value(f,[(a,0),(a+9,.41),(a+14,.535),(b-12,.465),(b-6,.70),(b,1)])
    u=(f-a)/(b-a)
    drag=.051+.033*fatigue(f)+(.031 if a in (339,-3) else 0)
    if 248<=a<328:
        # Momentum carries the fast part of the production run.
        drag=.022+.027*ramp(f,265,321)
    return i+u+drag*sin(tau*u)
def phase(f):return pi/2+tau*turns(f)
def pressure(f):
    # The gauge responds to load at the hard point, rather than flywheel speed.
    resistance=(1+cos(phase(f)-1.51*pi))/2
    # The second pull tops out below the red sector. The final one pegs it.
    duty=(.16+.195*fatigue(f)+.158*resistance+.073*binding(f)+.118*ramp(f,284,352))
    duty=mix(duty,.58+.09*resistance+.055*heave(f),hold(f,182,189,201,206))
    duty=mix(duty,.81+.18*heave(f),jam(f))
    relief=1-.52*hold(f,205,209,211,217)
    p=mix(duty*relief,.035+.13*ramp(f,605,628),ramp(f,426,445))
    return mix(p,pressure(f-630),ramp(f,610,627)) if f>=610 else p
VENTS=((45,.24),(191,.52),(203,.46),(338,.36),
       (374,.64),(393,.90),(410,1.08),(425,.68))
def radial(xy0,r,t):return (xy0[0]+r*cos(t),xy0[1]+r*sin(t))
def handle(f):return radial(HUB,CRANK,phase(f))
def press(f):
    pin=radial(CAM,PIN,phase(f))
    cross=CAM[0],pin[1]-sqrt(ROD**2-(pin[0]-CAM[0])**2)
    return pin,cross,cross[1]+53

def bot(f):
    return X-7*hold(f,514,531,551,557),elevation(f)
def presentation(f,l,q):
    a,b=l.delivery(q)
    v=ramp(f,a-7,a)
    dip=hold(f,a-11,a-7,a-6,a)
    if q==-1 and l.count(q)>=4:
        return (q*(36*v-4*dip),5*dip-(49 if l==LOADS[-1] else 22)*v)
    return (q*(14*v-5*dip),5*dip-20*v)
def payload(f,l,q):
    k=ramp(f,l.up-7,l.up)
    y=elevation(f) if f>=l.up-7 else BOT
    dx,dy=presentation(f,l,q)
    return X+q*53+dx,y-29-18*k+dy
def tower_before(l,q):
    # The CEO has already pulled the first delivery over to his coffee.
    return 4 if q==-1 and l==LOADS[-1] else 0
def delivery(f,l,q):
    a,b=l.delivery(q)
    p=payload(a,l,q)
    before=tower_before(l,q)
    end=(DESK[q][0],DESK[q][1]-EXEC*before)
    k=max(0,min(1,(f-a)/(b-a)))
    if before:
        x=mix(p[0],end[0],ramp(k,.27,.94))
        high=end[1]-16
        y=mix(p[1],high,ramp(k,0,.27))+(end[1]-high)*ramp(k,.68,1)
        return x,y
    x,y=xy(p,end,ramp(k,0,1))
    arc=21-.86*l.count(q)
    return x,y-4*arc*k*(1-k)
def settle(f,q):
    for i,l in enumerate(LOADS):
        d=f-l.delivery(q)[1]
        if 0<=d<=12:return sin(d*.75)*(1-d/12)**2*(i+1)
    return 0
def trajectory(f,hit,q,index):
    # A short movement out of the die, then a free parabolic flight to the dock.
    a=hit+1
    b=arrival(hit)
    t=max(0,min(1,(f-a)/(b-a)))
    single=(hit==STRIKES[-1])
    y=1489 if single else MONEY_Y-(28 if index==1 else 26 if index==2 else min(126,(index-.5)*20))
    x=X+q*53+(18 if index==2 else 0)
    xx,yy=xy((808,1368),(x,y),t)
    return xx,yy-4*t*(1-t)*(50 if q==1 else 61),t

def human(f):
    x,y=_human(f)
    return x,y+OV.get('hoody_dy',0)   # r3b: his exhale in the reaction beat
def _human(f):
    t=phase(f)
    lean=hold(f,446,462,466,488)
    taking=hold(f,446,462,589,604)
    x=145+22*cos(t)*(1-taking)+68*lean+14*effort(f)-19*heave(f)+11*slam(f)
    # At speed his trunk stops chasing the hand and braces against the drive.
    rush=hold(f,241,253,334,354)
    x-=(8*cos(t)+6.8)*rush
    x-=12*desk_brace(f)+3*jam(f)
    x+=3.8*binding(f)-5*hold(f,204,208,210,215)-6*hold(f,356,360,366,372)-4*hold(f,428,432,435,441)
    y=1346+17*sin(t)+12*lean+17*fatigue(f)+4*binding(f)+9*ramp(f,566,599)
    y-=6*sin(t)*rush
    y+=22*effort(f)-26*heave(f)+22*slam(f)+12*desk_brace(f)
    y-=17*hold(f,462,490,561,584)
    if f>610:return xy((x,y),_human(f-630),ramp(f,611,628))
    return x,y
def working_hand(f):
    if f<=446 or f>=603:return handle(f)
    return keyed(f,[(446,handle(446)),(457,(405,1458)),(469,(392,1452)),
                    (483,(340,1428)),(493,(316,1427)),(545,(316,1427)),(551,(313,1416)),(557,(315,1428)),(579,(315,1428)),(588,(315,1430)),(595,(333,1436)),(603,handle(603))])
def regrip(f):return ramp(f,590,603)
def payday_radius(f):
    return 1.18*(36+2*hold(f,472,490,543,557))
def last_coin(f):
    # r4: the payday coin stays on the tray. Hoody gets the frame (award.py);
    # MY AI lifts the coin off the tray to its own chest.
    if f<=549:return (497,1489)
    if f>=557:return chest(f)
    u=ease01(ramp(f,549,557));x,y=chest(557)
    return 497+(x-497)*u,1489+(y-1489)*u-22*sin(pi*u)
def ease01(t):return t*t*(3-2*t)
def chest(f):return bot(f)[0],elevation(f)-130*S
HAND_OVERRIDE=[None]     # r4: award.hand, MY AI's left hand while it handles the frame
def claw(f,q):
    x,y=bot(f)
    if q==-1 and HAND_OVERRIDE[0] and not 557<f<POST[1]+6:
        h=HAND_OVERRIDE[0](f)
        if h is not None:return h
    if q==-1 and 557<f<POST[1]+6:
        # r3b: the hand rides on the coin while it turns, pushes it into the slot, lets go.
        cx,cy=post_coin(min(f,POST[1]-.01))
        hold_pt=(cx-40,cy+20)
        push=(cx-24,y-130*S-8)
        _,sink=post(f)
        p=xy(hold_pt,push,ramp(sink,0,.35))
        return xy(p,(510,1476),ramp(f,POST[1],POST[1]+6))
    if f>=511 and q==-1:
        if f<=543:
            return keyed(f,[(511,(464,y-44)),(519,(458,1500)),(527,(437,1466)),
                            (536,(405,1403)),(543,(389,1391))])
        if f<=557:
            t=ramp(f,544,553)
            ang=mix(atan2(9,46),atan2(24,-42),t)
            return radial(last_coin(f),mix(hypot(46,9),hypot(42,24),t),ang)
        return keyed(f,[(557,(508,1480)),(565,(510,1476)),(630,(510,1476))])
    if f>=511 and q==1:
        return keyed(f,[(511,(636,y-44)),(540,(627,1500)),(571,(636,1505)),(577,(640,1487)),
                        (589,(682,1414)),(630,(682,1414))])
    for l in LOADS:
        a,b=l.delivery(q)
        if l.dock-8<=f<b+8:
            rest=(x+q*86,y-44)
            u=ramp(f,a,b)
            cx,cy=delivery(min(b,f),l,q) if f>=a else payload(f,l,q)
            below=ramp(f,l.up-6,l.up+1)
            roll=ramp(u,.35,.92)
            dx=mix(30,-43 if q==1 else -47,roll)
            dy=mix(-13+16*below,-22,roll)
            h=(cx+q*dx,cy+dy)
            sh=(x+q*72*S,y-168*S)
            d=dist(h,sh)
            grip=xy(sh,h,min(1,107.95/d))
            return xy(rest,grip,hold(f,l.dock-8,l.up-7,b,b+8))
    return x+q*86,y-44

def elbow(shoulder,hand,u,v,side):
    dx=hand[0]-shoulder[0];dy=hand[1]-shoulder[1]
    d=hypot(dx,dy)
    if d>u+v+.0001 or d<abs(u-v)-.0001:raise ValueError((shoulder,hand,d,u+v))
    a=(u*u-v*v+d*d)/(2*d);h=sqrt(max(0,u*u-a*a))
    return shoulder[0]+(a*dx-side*h*dy)/d,shoulder[1]+(a*dy+side*h*dx)/d
def hoody_arm(f):
    x,y=human(f);sh=(x+90.2*HS,y+172*HS)
    p=working_hand(f)
    return sh,elbow(sh,p,118*HS,112*HS,1),p
def robot_arm(f,q):
    x,y=bot(f)
    sh=(x+q*72*S,y-168*S);h=claw(f,q)
    turn=900 if q==-1 else 574
    if abs(f-turn)<=8:
        d=dist(sh,h)
        h=xy(h,xy(sh,h,136*S/d),ramp(8-abs(f-turn),0,8))
    return sh,elbow(sh,h,68*S,68*S,q if f>=turn else -q),h

def brace(f):
    k=hold(f,356,368,413,424)
    desk=xy((87,1562),(59,1562),desk_brace(f))
    x,y=xy(desk,radial(HUB,55,phase(f)-1.95),k)
    return (x,y+(-26 if f<400 else 32)*sin(pi*k)),k

# Both of the manager's piles stay on the desk. A receipt is pulled in first,
# then counted across. At the breakdown he checks the same piece twice more.
COUNT_Y=DESK[1][1]
COUNTS=((111,131,1),(162,181,-1),(184,204,1),(294,314,1),(317,337,1),
        (422,441,1),(444,462,1),(465,483,1),(486,504,1))
def inventory(f):
    left=sum(l.count(1) for l in LOADS if f>=l.small[1])
    right=0
    for a,b,q in COUNTS:
        if f>=a:
            if q==1:left-=1
            else:right-=1
        if f>=b:
            if q==1:right+=1
            else:left+=1
    return left,right
def snatch(f):
    return sum(hold(f,l.small[1],l.small[1]+8,end,end+8) for l,end in zip(LOADS,(131,338,504)))
def guard(f):
    return (hold(f,134,141,150,159)+hold(f,214,222,266,281)+
            hold(f,344,353,396,410)+ramp(f,505,516))
def barrier(f):
    # r3b: the forearm laid across the stash as a barrier, only on MY AI's passes.
    # At the end he holds the stack with a hand on each side instead (canon: no crossed forearms).
    return guard(f)-ramp(f,505,516)
# r3b: the reset and the reaction beat set these; empty everywhere else.
OV={}
def stash(f,side):
    return (745+61*snatch(f)) if not side else (993-56*guard(f)-31*hugging(f))
def position(f,side,existing):
    x=stash(f,side)
    if existing==0:return x,COUNT_Y-28
    if existing==1:return x+(18 if side==0 else -18),COUNT_Y-26
    return x,COUNT_Y-existing*PITCH-16
def counting(f):
    for a,b,q in COUNTS:
        if a<=f<b:
            i=0 if q==1 else 1
            n=inventory(f)
            p0=position(f,i,n[i])
            p1=position(f,1-i,n[1-i])
            u=(f-a)/(b-a)
            hub=(870,1004)
            if u<.48:
                k=ramp(u,0,.48)
                x,y=xy(p0,hub,k)
            else:
                k=ramp(u,.52,1)
                x,y=xy(hub,p1,k)
            return (x,y-12*sin(pi*k)),u,q
    return None

def manager_hands(f):
    h=[(806,1042),(937,1041)]
    for j in (0,1):
        for start,end,q in COUNTS:
            i=0 if q==1 else 1
            if start-6<=f<=end+6:
                if i==j:
                    pick=position(start,i,inventory(start)[j])
                    want=(pick[0]+q*37,pick[1]+4)
                    relax=(870-37*q,1012)
                    if f<start:h[j]=xy(h[j],want,ramp(f,start-6,start))
                    elif f<end:
                        pos,u,_=counting(f)
                        k=ramp(u,0,.46)
                        w=(pos[0]+q*(37-74*k),pos[1]+4+21*sin(k*pi))
                        h[j]=xy(w,h[j],ramp(u,.48,.8)) if u<.56 else xy(relax,h[j],ramp(u,.52,.78))
                else:
                    if f<start:continue
                    goal=position(end,j,inventory(end)[j]-1)
                    if f>=end:
                        h[j]=xy((goal[0]-q*37,goal[1]+4),h[j],ramp(f,end,end+6))
                    else:
                        pos,u,_=counting(f)
                        k=ramp(u,.54,1)
                        take=(870+q*37,1012)
                        h[j]=xy(h[j],take,ramp(u,.18,.48)) if u<.52 else (pos[0]+q*(37-74*k),pos[1]+4+21*sin(k*pi))
    for l,a in zip(LOADS,(111,294,422)):
        # Pin the delivered edge before the bookkeeper moves the entire pile.
        b=l.small[1]
        height=(l.count(1)*PITCH-2 if l.count(1)>2 else 23)
        h[0]=xy(h[0],(stash(f,0)+37,COUNT_Y-height),hold(f,b-6,b,b+5,a))
    n=inventory(f)[1]
    if n:
        top=COUNT_Y-min(72,max(56,n*PITCH+6))
        h[1]=xy(h[1],(stash(f,1)-41,top+9),guard(f))
    # With the last receipt counted, close both forearms around it.
    k=hugging(f)
    # r3b: a hand on each side of the stack, elbows out (variant A).
    h[0]=xy(h[0],(stash(f,1)-56,1038),k)
    h[1]=xy(h[1],(stash(f,1)+56,1036),k)
    return h
def look_up(f):
    return hold(f,137,141,148,151)+hold(f,352,357,367,372)+hold(f,499,504,510,516)

def crooked(f):
    return value(f,[(318,0),(324,14),(328,37),(332,34),(337,34),(343,0)])
def first_cash(f):
    return mix(344,171,ramp(f,151,167))
def command(f):
    if 151<=f<=167:return (first_cash(f)+45,555)
    if 337<=f<=343:return (392+crooked(f),509)
    return keyed(f,[(0,(333,479)),(6,(344,514)),(12,(344,513)),(18,(339,491)),(27,(255,606)),
                    (136,(255,606)),(143,(353,478)),(147,(389,498)),(151,(389,555)),(167,(216,555)),
                    (174,(309,461)),(175,(309,461)),(179,(309,513)),(186,(309,513)),(195,(305,517)),
                    (211,(251,609)),(325,(251,609)),(332,(367,449)),(335,(427,470)),
                    (337,(426,509)),(343,(392,509)),(346,(387,479)),(348,(385,512)),(352,(385,512)),(357,(367,469)),
                    (366,(255,604)),(449,(255,604)),(458,(247,516)),(464,(237,539)),
                    (470,(237,539)),(479,(232,600)),(630,(232,600))])
def pointing(f):return f<23 or 139<=f<206 or 332<=f<359 or 455<=f<475
def push(f):return hold(f,132,142,196,211)+hold(f,325,332,356,366)+hold(f,-7,0,18,27)+hold(f,449,458,470,478)
def coffee(f):
    return hold(f,39,58,78,101)+hold(f,112,136,208,238)+hold(f,366,389,444,478)

def cup(f):
    # The first deposit now sits where he always puts his coffee.
    x,y=keyed(f,[(0,(144,604)),(37,(144,604)),(58,(127,554)),(78,(127,554)),
                 (101,(144,604)),(112,(144,604)),(136,(127,554)),(208,(127,554)),
                 (223,(144,556)),(229,(144,556)),(234,(133,542)),(244,(50,546)),(255,(50,604)),
                 (366,(50,604)),(376,(52,540)),(389,(127,554)),(444,(127,554)),
                 (463,(50,543)),(478,(50,604))])
    sip=coffee(f)
    tilt=.10*sip+.077*sum(hold(f,a,a+6,a+10,a+18) for a in (59,143,170,189,391,404,420))
    return x,y+1.4*sip*sin(.189*f),tilt

def support_arm(f):
    # The near shoulder rolls forward as he turns towards the machine.
    x,y=human(f);p,k=brace(f)
    a=body_angle(f)
    sh=(x+90.2*HS-2*90.2*HS*cos(a)+83*k,y+172*HS-2*90.2*HS*sin(a)+5*k)
    d=dist(sh,p)
    if d>176:sh=xy(p,sh,176/d)
    # His relaxed arm points partly into the scene. The full lengths come
    # into the picture plane before his hand takes any load.
    if k==0:return sh,(max(31,x-97-15*desk_brace(f)),1539+5*desk_brace(f)),p
    desired=elbow(sh,p,118*HS,112*HS,1)
    relaxed=xy((max(41,x-97),1536),(x+40,1564),k)
    return sh,xy(relaxed,desired,ramp(k,.62,1)),p

def relief(f):return hold(f,492,509,561,574)
# r3: MY AI posts the coin into its chest right after the take, while Hoody watches.
POST=(562,581)
def post(f):
    """(edge-on, sunk) of the stolen coin going into the chest slot. r3b: slower, pushed in."""
    return ramp(f,POST[0],POST[0]+5),ramp(f,POST[0]+6,POST[1])
def post_coin(f):
    x,y=chest(f);r=payday_radius(f);edge,sink=post(f)
    return x,y-r*edge+(2*r+4)*sink*sink
def last_look(f):
    # r3: eyes on the empty palm until the take, then on MY AI through the post and
    # the thumb. At 589 the reaction beat (loopback.py) turns them to us; after it
    # he looks at us (0,0) until his face goes back to the frame-0 face.
    if f>=589:return 0.,0.
    # r3b: palm -> the coin going into the slot -> MY AI's face and thumb.
    down=hold(f,469,483,562,566)
    slot=hold(f,563,567,578,583)
    face=ramp(f,580,585)
    gaze=15+6*down+15*max(slot,face)
    return gaze, 13*down+9*slot-5*face
