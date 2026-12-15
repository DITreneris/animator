"""Layered episode rigs. Head paths come from the series. Hands, folded limbs and costume are new."""
import math, cairo
from math import radians,cos,sin,atan2,pi
import kit as K, eva as E, visor as V
import stage as S
from stage import local,oval,ln,path,rr,tube,shadow,INK,NAVY,GOLD,vert,hor
from poses import ROBOT_SCALE as Z
W='#FFFDF9'; SKIN='#ffdec2'; DARK='#0b1020'; BLUE='#33bfff'; JEANS='#3b4a6b'
K.ERA['young']=dict(hair=K.HAIR_DARK,volume=1.0,beard=None,glasses=False,streak=False)
K.FACES.update({'content':('shut',(None,None),'soft'),'yell':('open',('angry','angry'),'o'),'settle':('half',('worried','flat'),'wobble'),'fury':('open',('angry','angry'),'frown'),'blind':('shut',(None,None),'o'),
                'flinch':('shut',('worried','worried'),'o'),'pleased':('open',('raised',None),'soft')})
def fromlocal(p,a,d):
    x,y=p;u,v=d;t=radians(a);return x+u*cos(t)-v*sin(t),y+u*sin(t)+v*cos(t)
def limb(points,col,w,edge=8):
    tube(points,col,w,INK,edge)
def torso_points(p,id):
    return [p['j'][id+'.'+q][0] for q in 'RL']
def hoody_legs(p):
    x,y=p['hip'];fl=p['f']==184
    legs=[]
    for q in (-1,1):
        fx=(116 if q<0 else 244) if fl else ((133 if q<0 else 220) if p['f']>=294 else (135 if q<0 else 226))
        k=(fx+(-22 if fl and q==-1 else 12),1374 if not fl else 1410)
        lift=0
        if 'feet_plan' in p:
            fx,lean,lift=p['feet_plan'][int(q>0)]
            k=(fx+12-34*lean,1374+36*lean-lift*.74)
        hip=(x+q*43,y-12)
        ankle=(fx,1624-lift);legs.append([hip,k,ankle,(fx,1660)])
        shadow(fx+7,1661,62,12,.18)
        limb([hip,k,ankle],JEANS if q>0 else '#324060',65,8)
        rr(fx-43,1613-lift,103,43,20,'#202338',INK,8)
        ln([(fx-24,1624-lift),(fx+9,1624-lift)],'#46536b',5)
    return legs
def hoody_torso(p):
    (lx,ly),(rx,ry)=torso_points(p,'H');hx,hy,ang=p['h'];x,y=p['hip']
    # Shoulder line follows the lean, with a hood drawn behind the head.
    oval((lx+rx)/2,(ly+ry)/2-12,112,82,'#1b243e',INK,10)
    path([(lx+5,ly-28),(lx-36,ly-4,lx-28,ly+72,x-112,y-20),
        (x-114,y+29,x-95,y+47,x-62,y+48),(x+67,y+48),
        (x+118,y+48,x+123,y+28,x+116,y-36),(rx+28,ry+83,rx+49,ry,rx+3,ry-27)],NAVY,INK,10)
    nx=(lx+rx)/2;ny=(ly+ry)/2-20
    with local(nx,ny,ang*.65):
        oval(0,0,85,42,'#0c1022',INK,7)
        for q in (-1,1):
            ln([(q*21,10),(q*23,86)],'#fcfcfa',9)
            oval(q*23,86,4.7,6,'#fcfcfa')
    with local(x,y):
        path([(-80,-67),(-60,-86),(62,-86),(87,-57),(88,39),(-84,39)],'#c6d6d7',INK,7)
        rr(-84,-70,171,17,5,'#f1f0dc',INK,4)
        ln([(-56,-20),(55,-20)],'#668691',5)
def hoody_head(p):
    f=p['f'];x,y,a=p['h']
    expr={58:'hopeful',73:'pleased',184:'fury',236:'blind',294:'blind',368:'deadpan',444:'deadpan'}[f]
    expr=p.get('hexpr',expr)
    K.hoodyz_head(S.ctx,x,y,1.083,'young',expr,0,radians(a),gaze=p.get('gaze',15 if f<236 else 0),op=p.get('op',0),blink=p.get('blink_h',False),eye_gain=p.get('gain',1))
def eva_legs(p):
    x,y=S.A['right_seat']
    shadow(x,1295,81,17,.24)
    p['eva_seat']=(x,y)
    legs=[]
    for q in (-1,1):
        hip=(x+q*35,y-30)
        knee=(x-63+q*51,y+41);ankle=(x-4+q*36,1505)
        limb([hip,knee,ankle],E.LEG if q<0 else E.LEG_FAR,45,7)
        rr(ankle[0]-43,1492,76,34,16,E.SHOE,INK,6)
        ln([(ankle[0]-28,1502),(ankle[0]-8,1502)],'#485572',4)
        legs.append([hip,knee,ankle,(ankle[0],1529)])
    return legs
def eva_torso(p):
    x,y,a=p['e'];(lx,ly),(rx,ry)=torso_points(p,'E')
    mid=(lx+rx)*.5;my=(ly+ry)*.5
    with local(mid,my-46,a*.5):
        rr(-40,-62,80,96,30,E.SKIN_E,INK,7)
    rr(763,1180,161,116,43,E.DRESS,INK,8)
    path([(lx-10,ly+15),(lx-8,ly-72,rx+10,ry-72,rx+10,ry+14),
          (rx+10,ry+93,962,1102,955,1231),(924,1263,759,1262,732,1235),
          (725,1096,lx-11,ly+71,lx-10,ly+15)],E.DRESS,INK,8)
    with local(mid,my-46,a*.5):
        scoop=[(-64,4),(-58,74,58,74,64,4)]
        path(scoop+[(64,-30),(-64,-30)],E.SKIN_E)
        ln(scoop,INK,7)
        for q in (-1,1):ln([(q*40,-50),(q*40,-14),(q*40,-2,q*52,4,q*64,4)],INK,7)
        ln([(-46,26),(-24,56,24,56,46,26)],GOLD,4)
        path([(0,44),(19,64,16,88,0,98),(-16,88,-19,64,0,44)],E.PENDANT,INK,6)
        oval(-5,66,5,8,'#bdf0ff')
def eva_head(p):
    f=p['f'];x,y,a=p['e']
    e={58:'notices',73:'evacalm',184:'flinch',236:'impressed',294:'notices',368:'evacalm',444:'notices'}[f]
    e=p.get('eexpr',e)
    E.eva_head(S.ctx,x,y,1.0,e,p.get('egaze',-23 if f>=294 else -17),radians(a),blink=p.get('blink_e',False))
    if 294<=p.get('frame',f)<=306:
        with local(x,y,a):
            for q in (-1,1):oval(q*60,45,19,10,(.99,.32,.38,.43*min(1,(307-p.get('frame',f))/8)))
def bot_legs(p):
    seated=p['f']>=294
    x,y=p['a'];bx=(p['j']['A.R'][0][0]+p['j']['A.L'][0][0])/2
    legs=[]
    # At landing both feet are folded onto the existing cushion under the shell.
    if seated:
        shadow(320,1300,83,14,.23)
        for q in (-1,1):
            hip=(bx+q*43,1182);knee=(343+q*44,1243);ankle=(315+q*38,1267)
            limb([hip,knee,ankle],W,50,8)
            oval(*knee,26,26,W,INK,6)
            rr(ankle[0]-31,1242,62,54,24,'#edf4fb',INK,8)
            legs.append([hip,knee,ankle,(ankle[0],1300)])
    else:
        for q in (-1,1):
            hip=(bx+q*43,1114);knee=(489+q*45,1181);ankle=(481+q*34,1244)
            shadow(ankle[0],1275,29,6,.22)
            limb([hip,knee,ankle],W,46,8)
            legs.append([hip,knee,ankle,(ankle[0],1275)])
    if seated:p['bot_seat']=tuple(sum(i[-1][j] for i in legs)/2 for j in (0,1))
    return legs
def bot_torso(p):
    x,y=p['a'];(lx,ly),(rx,ry)=torso_points(p,'A');cx=(lx+rx)/2;cy=(ly+ry)/2
    top=cy-61;end=1215 if p['f']>=294 else 1154
    rr(lx,top,rx-lx,end-top,65,W,INK,10)
    oval(cx+(14 if p['f']>=294 else 0),cy+57,44,45,V.CHEST,INK,7)
def bot_head(p):
    x,y=p['a'];f=p['f'];a=float(p['row']['AI_head_tilt_deg'])
    turn={58:-.22,73:-.27,184:.22,236:-.15,294:.58,368:.51,444:.52}[f]
    look={58:(-7,10),73:(-9,6),184:(7,9),236:(-10,-3),294:(6,-7),368:(7,-6),444:(6,-4)}[f]
    mode={58:'focus',73:'open',184:'focus',236:'happy',294:'open',368:'happy',444:'happy'}[f]
    mode=p.get('mode',mode);turn=p.get('turn',turn);look=p.get('look',look)
    with local(x,y,a,Z):
        ax=turn*40
        ln([(ax,-86),(ax,-135)],INK,9)
        p['light']='lit' if p['row']['antenna']=='lit' else 'normal'
        if p['light']=='lit':
            for r,t in [(41,.14),(31,.22)]:oval(ax,-140,r,r,(.12,.8,1,t))
        oval(ax,-140,17,17,V.EYE,INK,7)
        for q in (-1,1):
            if turn*q<-.5:continue
            oval(q*110-turn*10,0,22-abs(turn)*3,38,V.EARS,INK,8)
        rr(-108,-95,216,180,78,W,INK,8)
        vx=turn*40
        rr(-82+vx,-54,164-abs(turn)*30,92,40,V.VISOR,INK,6)
        V.eyes(S.ctx,mode,(look[0]+turn*34,look[1]))
def skin(who):
    return {'H':SKIN,'A':W,'E':E.SKIN_E}[who[0]]
def sleeve(p,who):
    sh,el,w=p['j'][who]
    style={'H':(NAVY,62,9),'E':(E.COAT,46,8),'A':(W,37,9)}
    fill,wid,edge=style[who[0]]
    limb([sh,el,w],fill,wid,edge)
    # Keep an uninterrupted junction from shoulder to sleeve.
    oval(*sh,wid/2-1,wid/2-1,fill)
    dx=w[0]-el[0];dy=w[1]-el[1];t=math.degrees(atan2(dy,dx))
    with local(*w,t):
        if who[0]=='A':
            rr(-45,-21,23,42,7,'#cbd7e3',INK,5)
        elif who[0]=='H':
            rr(-53,-32,31,64,10,'#2c395c',INK,6)
            ln([(-45,-25),(-45,24)],'#4b5c82',3)
        else:
            rr(-43,-25,23,50,7,'#f2b51e',INK,5)
def ball(p,who,angle=0,fist=False):
    x,y=p['j'][who][2];c=skin(who);s=.88 if who[0]=='E' else 1
    with local(x,y,angle,s):
        oval(0,0,31,30,c,INK,8)
        if fist:
            path([(-20,-14),(-15,-32,11,-29,13,-17),(17,-8,4,0,-8,-6)],c,INK,5,False)
            ln([(-6,13),(-4,23)],INK,4)
        else:
            path([(16,-9),(30,-28,43,-5,25,11)],c,INK,6,False)
def open_hand(p,who,angle=0,s=.9):
    c=skin(who);x,y=p['j'][who][2]
    with local(x,y,angle,s):
        path([(-23,15),(-29,4,-33,-8,-35,-18),(-39,-30,-24,-35,-17,-18),
              (-20,-43),(-21,-58,-3,-59,-2,-44),(0,-31),(3,-52),(6,-66,21,-62,21,-47),
              (19,-25),(26,-39),(34,-51,47,-39,40,-23),(35,-4),
              (32,14,24,29,6,30),(-8,32,-17,27,-23,15)],c,INK,7)
        ln([(-16,-17),(-10,-8,-8,-2,-9,4)],INK,4)
def point_up(p):
    x,y=p['j']['A.L'][2]
    with local(x,y,13):
        path([(-29,7),(-32,-12,-14,-19,-12,-21),(-12,-63),(-12,-83,13,-83,14,-64),
              (14,-25),(38,-23,41,-12,34,2),(34,22,17,30,0,30),(-16,29,-26,20,-29,7)],W,INK,8)
        ln([(-14,-16),(1,-28,25,-20,11,-5),(2,0)],INK,5)
        ln([(20,-6),(32,-4)],INK,5)
def grip_back(p,who,ang=0,s=1):
    xy=p['j'][who][2]
    with local(*xy,ang,s):
        rr(-35,-29,66,60,25,skin(who),INK,7)
def grip_front(p,who,ang=0,s=1,flip=False):
    # Three fingers on the near side of the handle, thumb closing from the other side.
    with local(*p['j'][who][2],ang,(-s if flip else s),s):
        c=skin(who)
        path([(-20,-17),(-12,-14,-11,-19,4,-17),(17,-17,20,-7,14,-1),
              (22,7,18,14,11,16),(15,26,4,30,-5,29),(-22,30,-32,21,-33,6)],c,INK,6,False)
        ln([(-1,0),(13,0)],INK,4.5);ln([(-2,14),(11,15)],INK,4.5)
        path([(28,10),(43,-14,23,-34,6,-27),(-10,-24,-18,-8,-5,-5),(4,-4,8,-12,16,-11)],c,INK,6,False)
def palm_stop(p):
    # Contact is the left lip of the white palm against Hoody's brow.
    x,y=p['j']['A.R'][2]
    with local(x,y,12):
        path([(-19,22),(-26,5,-29,-7,-28,-30),(-27,-58,-1,-64,2,-44),
              (4,-18),(14,-31),(27,-40,36,-22,27,-9),(21,4),
              (19,29,1,39,-19,22)],W,INK,8)
        ln([(-12,-37),(-12,-9)],'#aabfd7',5)
        ln([(4,-18),(0,0)],INK,5)

def brace(p):
    """EVA.L on the outside seat lip. The fingers curl down over the leather edge."""
    x,y=p['j']['E.L'][2]
    with local(x,y,6):
        path([(-24,-9),(-21,-25,0,-29,14,-15),(25,-7,14,9,23,17),
              (35,26,38,47,25,48),(21,58,8,56,4,50),
              (-9,50,-15,38,-15,28),(-35,24,-37,9,-24,-9)],E.SKIN_E,INK,7)
        ln([(7,28),(14,37,8,43,8,49)],INK,4)
        ln([(19,26),(25,32,25,41,24,46)],INK,4)
        ln([(-15,28),(-10,16,-7,12,-2,11)],INK,4)

