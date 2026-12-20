"""Hand silhouettes and executive portraits. All coordinates in the 1080 x 1920 plane."""
from draw import *
from motion import *
from math import hypot,atan2,dist

def profile(c,pts,fill,edge=6):
    c.move_to(*pts[0])
    for p in pts[1:]:
        if len(p)==2:c.line_to(*p)
        else:c.curve_to(*p)
    c.close_path();paint(c,fill,edge)

def glove(c,p,clr,s=1,q=1,kind='hold',ang=0):
    c.save();c.translate(*p);c.rotate(ang);c.scale(s*q,s)
    if kind=='thumb':
        profile(c,[(-26,8),(-25,-8),(-11,-15,-4,-27,-3,-43),(-2,-66,19,-64,21,-45),
                   (22,-35,19,-27,15,-18),(35,-18),(46,-17,50,-10,47,0),
                   (42,23),(40,32,31,34,22,33),(-7,32),(-26,25)],clr,6)
        for j in (0,12):ln(c,[(31-j*.16,j),(44-j*.2,j)],I,3.8)
        ln(c,[(-11,0),(-11,24)],I,3)
    elif kind=='palm':
        profile(c,[(-20,11),(-19,-8),(-11,-10),(3,-12,9,-30,18,-23),(25,-20,17,-11,11,-7),
                    (31,-7),(56,-12,64,-27,72,-18),(80,-7,57,15,37,18),(14,22),(-4,20)],clr,6)
        curve(c,(29,1,44,0,55,-5,62,-10),I,3)
    elif kind=='point':
        box(c,-24,-20,48,42,clr,12,6)
        box(c,7,0,20,67,clr,9,6)
        box(c,-5,-16,26,26,clr,4)
        ln(c,[(-6,11),(-6,19)],I,3);ln(c,[(-16,11),(-16,17)],I,3)
    elif kind=='carry':
        box(c,-33,-11,68,25,clr,11,5)
        dot(c,18,-7,10,clr,4,I,9)
    else:
        box(c,-24,-21,48,44,clr,15,5)
        for yy in (-7,5):ln(c,[(8,yy),(23,yy)],I,3.5)
        box(c,-18,-25,27,13,clr,6,4)
    c.restore()
def arm(c,sh,el,h,colr,width=33,skin=None):
    if skin:
        pipe(c,[sh,el],colr,width,6)
        pipe(c,[el,h],skin,width-8,5)
        a=atan2(h[1]-el[1],h[0]-el[0])
        c.save();c.translate(*el);c.rotate(a)
        box(c,-12,-width*.66,24,width*1.32,'D8E9F0',4,4);c.restore()
    else:pipe(c,[sh,el,h],colr,width,6)

MAN='C78359'
# r2: the loop reset (loopback.py) overrides a few values for its frames only.
# Empty everywhere else, so every other frame draws exactly as before.
def ov(name,value):return OV.get(name,value)   # OV lives in motion.py
def breath(f,phase):
    # r1: an uneven breath instead of a sine bob. Both periods divide the 630-cue loop.
    return 1.0*sin(f*tau/90+phase)+.55*sin(f*tau/63+1.1+phase)

def ceo(c,f):
    # All he ever moves is his coffee and his index finger.
    h=command(f)
    sip=coffee(f)
    action=push(f)
    # A sideways glance follows the piles. Same expression for every payday.
    alert=hold(f,-9,0,20,26)+hold(f,118,131,167,175)+hold(f,207,220,233,246)+hold(f,285,307,345,353)+hold(f,428,445,474,482)
    impatience=.73*hold(f,155,166,200,211)+.74*hold(f,325,329,344,351)+hold(f,446,453,473,480)
    withdraw=ramp(f,456,469)
    h=ov('ceo_h',h);action=ov('ceo_action',action);withdraw=ov('ceo_withdraw',withdraw)
    x=173+2*action-38*withdraw
    y=477+ov('ceo_breath',breath(f,0.))+action
    c.save();c.translate(x,y)
    box(c,-90,81,180,151,'26334D',35,7)
    poly(c,[(-44,87),(0,195),(44,87)],'F9F8F3',5)
    poly(c,[(-14,116),(13,116),(7,130),(17,163),(0,185),(-16,163),(-7,130)],'D13B33',4)
    for q in (-1,1):poly(c,[(q*42,87),(q*81,103),(q*50,128),(q*63,141),(q*11,186)],'435671',5)
    c.save();c.rotate(.025*hold(f,5,16,24,35)-.07*sip+.025*alert+.03*impatience-.067*withdraw)
    for q in (-1,1):dot(c,89*q,22,18,K.SKIN,6,I,23)
    box(c,-87,-65,174,166,K.SKIN,52,7)
    poly(c,[(-86,20),(-103,-65),(-70,-50),(-87,-86),(-45,-78),(-25,-99),(48,-105),(95,-77),(103,-27),(88,14),(72,9),(64,-40),(22,-57),(-6,-35),(-60,-29),(-72,12)],'9EACBC',7)
    c.move_to(-84,-44);c.curve_to(-135,-127,-32,-79,-12,-122);c.curve_to(30,-105,103,-110,93,-49)
    c.line_to(61,-61);c.curve_to(19,-26,-18,-16,-84,-44);paint(c,'F0F0E7',7)
    curve(c,(-56,-54,-9,-48,3,-74,33,-75),'BBC9D2',10)
    for q in (-1,1):
        k=q*37
        if any(0<=f-b<d for b,d in ((56,20),(108,3),(145,5),(173,10),(190,8),(253,3),(301,3),(363,3),(389,13),(406,19),(487,3))):
            curve(c,(k-15,20,k-8,28,k+5,28,k+14,21),I,6)
        else:
            lid=15-2*alert+impatience
            cup_check=hold(f,211,219,239,250)
            dot(c,k+2+8*alert+3*impatience-21*cup_check,19+2*alert+4*cup_check,12,I,0,I,13)
            box(c,k-18,0,36,lid+1,K.SKIN)
            ln(c,[(k-16,lid),(k+18,lid)],I,5)
        height=-1-(9 if q==1 else 0)*impatience
        ln(c,[(k-17,height+q*2),(k+15,height-q*2)],I,8)
    curve(c,(-18,60,-4,61,10,61,22,59+5*impatience),I,6)
    c.restore();c.restore()
    cupx,cupy,tilt=ov('ceo_cup',cup(f))
    left=radial((cupx,cupy),49*.90,tilt)
    arm(c,(x-62,y+116),xy((94,632),(91,607),sip),left,'2C3B54',32)
    c.save();c.translate(cupx,cupy);c.rotate(tilt)
    mug(c,0,0,False,1,.9,False)
    c.restore()
    glove(c,left,K.SKIN,.76,1,'hold',tilt)
    # The long reach is reserved for his own money.
    reach=ov('ceo_reach',hold(f,132,146,153,167)+hold(f,326,335,347,357))
    e=ov('ceo_elbow',xy((252,616),(.43*h[0]+142+20*reach,min(619,h[1]+69)),action))
    arm(c,(x+62,y+119),e,h,'2A3853',33)
    point=ov('ceo_point',pointing(f))
    return (h,K.SKIN,1.02,1,'point' if point else 'hold',-.03 if point else 0)

def manager(c,f):
    step=counting(f)
    positions=ov('mgr_hands',manager_hands(f))
    impulse=sum(hold(f,b-9,b-5,b,b+6) for a,b,q in COUNTS)
    watch=0 if f<91 else -.6
    if step:watch=(step[0][0]-870)/126
    else:
        for a,b,q in COUNTS:
            if b<=f:watch=q
            if a-7<=f<a:watch=mix(watch,-q,ramp(f,a-7,a))
        if f>514:watch=1-.48*ramp(f,515,534)
    up=look_up(f)
    watch=mix(watch,-.84,up)
    watching=hold(f,228,237,259,264)+hold(f,371,380,396,406)
    watch=mix(watch,-1,watching)
    watch=ov('mgr_watch',watch);g=ov('mgr_guard',guard(f));hug=ov('mgr_hug',hugging(f))
    x=870+6*watch+6*g-31*hug
    y=889+1.6*impulse+.8*ov('mgr_breath',breath(f,2.1))+4*g-5*up-15*hug
    c.save();c.translate(x,y)
    box(c,-90,81,180,158,'F6FCFF',41,7)
    poly(c,[(-44,85),(2,121),(-31,149),(-62,103)],'D5E9F1',4)
    poly(c,[(43,85),(2,121),(30,148),(58,101)],'D5E9F1',4)
    poly(c,[(-13,118),(15,118),(11,140),(22,199),(-17,199),(-5,139)],'177F80',5)
    box(c,36,151,35,27,'8EA9BE',3,4)
    c.save();c.rotate(.048*watch-.012*impulse-.061*up)
    for q in (-1,1):dot(c,92*q,13,16,MAN,6,I,23)
    box(c,-91,-84,182,178,MAN,67,7)
    profile(c,[(-89,13),(-104,-18,-106,-72,-84,-85),(-69,-118,-3,-111,15,-109),
               (48,-108,82,-110,93,-131),(110,-122,111,-95,96,-79),
               (127,-78,119,-24,87,9),(77,-19),(69,-42),(41,-22,-12,-29,-52,-57),
               (-72,-48),(-77,-8)],'2F2531',8)
    curve(c,(-45,-81,-13,-60,43,-55,72,-86),'58404A',9)
    curve(c,(77,-81,91,-75,93,-61,92,-51),'58404A',6)
    for q in (-1,1):
        m=q*43
        dot(c,m,8,35,'FFFAEF',6,'20253B',32)

        gx=m+13*watch
        gy=18+2*impulse-23*up-7*watching
        if any(0<=f-a<3 for a in (55,104,133,177,258,349,419,482,558)):
            curve(c,(m-13,9,m-8,19,m+8,19,m+13,9),I,6)
        else:
            dot(c,gx,gy,11,I,0,I,14)
            dot(c,gx+3,gy-6,3,'FFFFFF')
            # Keep the round spectacles, lower the lids inside them.
            lid=6+6*g-22*up-7*watching
            c.save();K.ell(c,m,8,31,28);c.clip()
            box(c,m-32,-27,64,lid+27,'F9E8D0')
            ln(c,[(m-21,lid-1*q),(m+21,lid+1*q)],I,5)
            c.restore()
        v=-28-2*impulse
        curve(c,(m-21,v,m-7,v-3,m+4,v-2,m+20,v-1),I,6)
        ln(c,[(q*79,5),(q*92,4)],I,6)
    ln(c,[(-7,1),(7,1)],I,5)
    ln(c,[(-16,59),(16,59)],I,6)
    c.restore();c.restore()
    for q,h in zip((-1,1),positions):
        target=(x+q*60,y+128)
        extent=1-ramp(abs(h[0]-x),58,90)
        e=(x+q*(70+23*extent),1049)
        if q==1:
            k=ov('mgr_bar',barrier(f))
            e=xy(e,(1005,1046),k)
            if k>0.02:
                target=xy(target,(955,993),k)
                pipe(c,[target,xy(target,e,.56),e],'F3F9FA',32,6)
                continue
        arm(c,target,e,h,'F3F9FA',32,MAN)
        glove(c,h,MAN,.85,-q,'hold',-.08*q)
    return positions
def manager_front(c,f):
    # The forearm passes in front of the stash, as a physical barrier to MY AI.
    k=ov('mgr_bar',barrier(f))
    hands=ov('mgr_hands',manager_hands(f));h=hands[1]
    if k>.02:
        c.save()
        # Draw exactly one forearm and one hand, from the same elbow as the
        # shirt sleeve. Never dissolve between two different wrist positions.
        x=870+6*ov('mgr_watch',mix(mix(1,-.84,look_up(f)),-1,hold(f,228,237,259,264)+hold(f,371,380,396,406)))+6*k
        e=xy((x+70+23*(1-ramp(abs(h[0]-x),58,90)),1049),(1005,1046),k)
        pipe(c,[e,h],MAN,24,5)
        a=atan2(h[1]-e[1],h[0]-e[0])
        c.save();c.translate(*e);c.rotate(a)
        box(c,-10,-20,22,40,'D8E9F0',4,4);c.restore()
        glove(c,h,MAN,.84,-1,'hold',-.09+.17*k)
        c.restore()
    if ov('mgr_sleeve',0)>.01:   # r3b: no forearm across the stack's face any more
        # His other sleeve slides across the near face of the stack.
        h=hands[0]
        u=ov('mgr_hug',hugging(f))
        watch=ov('mgr_watch',1-.48*ramp(f,515,534))
        xx=870+6*mix(watch,-.84,look_up(f))+6*k-31*u
        extent=1-ramp(abs(h[0]-xx),58,90)
        e=(xx-70-23*extent,1049)
        origin=xy(h,e,.83*u)
        pipe(c,[origin,h],MAN,24,5)
        if u>.6:
            c.save();c.translate(*e);c.rotate(atan2(h[1]-e[1],h[0]-e[0]))
            box(c,-10,-20,22,40,'D8E9F0',4,4);c.restore()
        glove(c,h,MAN,.85,1,'hold',.08)
    # The left thumb stays visible on the rim while he drags the deposit in.
    for l in LOADS:
        end=l.small[1]
        if end-1<=f<end+9:
            x,y=manager_hands(f)[0]
            box(c,x-18,y-15,23,14,MAN,7,4)

# Draw the performance inside this episode. The hair, head and torso come
# directly from the locked source. The smile outlasts the coin.
K.FACES.setdefault('payday',('open',(None,None),None))
def hoody(c,f):
    x,y=human(f);s=HS
    # Roll around the working shoulder so the grip never slides on the crank.
    a=body_angle(f)
    px,py=x+90.2*s,y+172*s
    c.save()
    c.translate(px,py);c.rotate(a);c.translate(-px,-py)
    if a>.015:
        # Follow the pelvis behind the desk as the shoulders roll forward.
        box(c,x-67,y+175*s,134,193,K.NAVY,42,6)
    sh1,sh2=K.hoodie(c,x,y+150*s,s*1.1)
    c.restore()
    p,k=brace(f)
    a,e,h=hoody_arm(f)
    assert dist(a,sh2)<.0001
    arm(c,a,e,h,K.NAVY,35)
    u,v,p=support_arm(f)
    arm(c,u,v,p,K.NAVY,34)
    glove(c,p,K.SKIN,.89,1,'hold',-.11-.17*k+.31*desk_brace(f))
    if k>.76:
        c.save();c.translate(*p);c.rotate(-.11-.17*k)
        # The near thumb closes over the outside edge of the rim.
        box(c,2,-15,21,12,K.SKIN,5,3.8)
        c.restore()
    def face(f):
        x=y=0.
        angle=body_angle(f)
        gaze,down=ov('hoody_look',last_look(f))
        gaze+=7*hold(f,142,148,162,165)+7*hold(f,342,350,364,369)
        t=phase(f)
        angle=body_angle(f)
        fatigue_drop=fatigue(f)*(1-hold(f,440,462,564,586))*(1-ramp(f,610,630))
        pressure_pose=effort(f)+.38*(binding(f)+ramp(f,621,630))
        downlook=hold(f,534,557,568,579)
        rot=(.018+.042*sin(t)+.076*fatigue_drop+.086*hold(f,450,470,559,577)-
             .068*ramp(f,580,595)+.53*angle+.12*pressure_pose+.086*slam(f)+
             .098*downlook+.05*desk_brace(f))
        x+=90.2*s*(1-cos(angle))+172*s*sin(angle)
        y+=172*s*(1-cos(angle))-90.2*s*sin(angle)
        x-=11*cos(t)*(1-hold(f,446,462,589,604));y-=11*sin(t)
        x+=6*pressure_pose+6*slam(f)+8*downlook
        y+=12*pressure_pose+5*slam(f)+10*fatigue_drop+10*downlook
        # Suppress the head's circular tracking at speed. His force reads in the
        # shoulders, elbow and wrist, with one hard recoil on each release.
        rush=hold(f,240,255,339,351)
        x-=1*cos(t)*rush
        y+=1*sin(t)*rush
        rot-=.034*sin(t)*rush
        blink=any(0<=f-a<d for a,d in ((26,3),(73,3),(132,3),(199,4),(226,4),
                   (300,4),(355,4),(404,10),(420,10),(460,3),(492,3),(585,4)))
        relax=relief(f)
        load=max(pressure_pose,.69*hold(f,241,269,339,349),.55*hold(f,-7,0,20,37))
        dead=ramp(f,576,589)
        lid=.53*dead+.29*hold(f,205,212,232,245)+.51*hold(f,423,431,441,453)+.18*rush+.33*jam(f)
        blink=ov('hoody_blink',blink);lid=ov('hoody_lid',lid)
        hope=OV.get('hoody_hope',0.)      # r5: a flicker of hope when the frame comes out of MY AI
        if hope:
            lid*=1-hope;dead*=1-hope;relax=max(relax,.8*hope)
        return gaze,down,rot,x,y,relax,load,dead,lid,blink,pressure_pose,t
    gaze,down,rot,dx,dy,relax,load,dead,lid,blink,pressure_pose,t=face(f)
    if f>610:
        # r2: his face goes back to the frame-0 face with the body (human() blends the same way).
        k=ramp(f,611,628)
        z=face(f-630)
        gaze,down,rot,dx,dy,relax,load,dead,lid=[mix(u,v,k) for u,v in zip((gaze,down,rot,dx,dy,relax,load,dead,lid),z)]
    x+=dx;y+=dy
    K.hoodyz_head(c,x,y,s,era='young',expr='payday',gaze=gaze,blink=blink,rot=rot)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for q in (-1,1):
        # The glances and eyelids stay in the local head coordinates.
        box(c,q*42-36,-26,76,80,K.SKIN)
        c.save();c.translate(0,down)
        if blink:K.eye_closed(c,q,False)
        else:K.eye_open(c,q,gaze,lid=lid)
        c.restore()
        hope=OV.get('hoody_hope',0.)
        effort_brow=load-.18*relax-1.1*hope        # hope: the inner ends of the brows go up
        if load>.02 or dead>.02 or lid>.12 or hope>.02:
            rise=12*effort_brow
            curve(c,(q*69,-26-rise*.56,q*53,-26-rise*.12,q*39,-26+rise*.35,q*20,-26+rise),I,7)
    smile=relax
    curve(c,(-19,68-7*smile,-10,68+13*smile,10,68+13*smile,19,68-7*smile),I,6.6)
    c.restore()
    # r1: no sweat drops. The effort reads in the grip and the brow.
    if f<477 or f>=601:
        # A visible edge of the handle is held between palm and hooked thumb.
        grip=.91+.047*effort(f)
        angle=-.10+.12*sin(t-.3)
        glove(c,h,K.SKIN,grip,1,'hold',angle)
        if f<=446 or f>=603:
            c.save();c.translate(*h);c.rotate(angle)
            dot(c,-11,-4,8,'767985',3)
            dot(c,-13,-6,3,'DEE2DF')
            box(c,-19,-22,27,13,K.SKIN,6,3.8)
            c.restore()
    else:
        grip=regrip(f)
        c.save();c.translate(*h);c.rotate(.02+.49*grip-.13*hold(f,546,552,552,561))
        c.scale(1-.48*grip,1+.17*grip)
        glove(c,(0,0),K.SKIN,.83,1,'palm')
        c.restore()
def ai(c,f):
    x,y=bot(f)
    turn= -.48*hold(f,-9,0,13,35)-.51*hold(f,471,507,540,555)-.42*ramp(f,570,580)
    for l in LOADS:
        turn+=.55*hold(f,l.up+6,l.mid,l.to_top-5,l.to_top+6)
        turn-=.54*hold(f,l.to_top+9,l.top,l.big[1],l.big[1]+12)
    verify=hold(f,547,556,568,577)
    spot=hold(f,515,525,542,550)
    tilt=-5*hold(f,495,522,544,557)+3.6*respond(f)
    tilt+=7*sin(pi*(f-579)/3.5)*hold(f,579,580,585,589)   # r3b: a happy wiggle with the thumb
    R.A.myai(c,x,y,S,eye='open',look=(-7*spot,12*verify+8*spot+8*respond(f)),arms=(None,None),turn=turn,tilt=tilt)
    if 538<=f<557 or 559<=f<POST[1]+5:
        t=hold(f,538,547,556,558)+hold(f,559,562,POST[1],POST[1]+4)
        dot(c,*chest(f),23*t,'18293A',3)
        box(c,x-18,chest(f)[1]-4,36,8,'FEC62D',4)
    if f>=POST[1]-1:
        # r5c: the coin is now behind the window in its chest, with one glint as it lands
        import award as _AW
        _AW.coin_window(c,x+turn*22*S,chest(f)[1],ramp(f,POST[1]-1,POST[1]+1),hold(f,POST[1],POST[1]+1,POST[1]+3,POST[1]+9))
    for q in (-1,1):
        a,e,h=robot_arm(f,q)
        pipe(c,[a,e,h],milk,20,4.7)
        if q==-1 and 540<=f<POST[1]:continue
        if q==-1 and award_holds(f):continue          # r4: drawn over the frame
        if f>=579 and q==1:
            u=ramp(f,579,589)
            glove(c,h,milk,.76+.20*u,q,'thumb',q*.07)
        elif 522<=f<536 and q==-1:
            glove(c,h,milk,.78,q,'palm',-.11)
        elif 536<=f<540 and q==-1:
            glove(c,h,milk,.80,q,'hold',-.10)
        elif any(l.dock-4<=f<l.delivery(q)[1]+2 for l in LOADS):
            glove(c,h,milk,.86,-q,'carry')
        else:
            dot(c,*h,17,milk,4.5)
            dot(c,h[0]-q*10,h[1]-9,8,milk,3.8)

# ---------------------------------------------------------------- r4: the award frame
import award as AW
def award_holds(f):
    return OV.get('award_hold',False)
def award_front(c,f):
    """After the reaction beat: Hoody hangs it on the nail (cue 589..606). The dispense is drawn by
    loopback.react_frame, the melting by loopback.reset_frame."""
    if OV.get('in_react'):return
    centre,ang,held=AW.hung(f)
    if centre is None:return
    AW.nail(c)
    AW.draw(c,centre,ang)
    if held:AW.fingers(c,f)
