"""Hand-held props, contact witnesses and the transformations of the white cloth."""
from math import cos,sin,pi,atan2,radians,hypot
import actors as C
from actors import grip_back, grip_front, ball
import stage as S
from stage import local,ln,rr,oval,tube,path,INK,NAVY,hor,shadow
LINEN='#fffefa'; COOL='#dde7ef'; HEM='#203153'
def track(p,key,parents,pt=None,offset=(0,0)):
    # Read the projection back from the active drawing context at a local grip.
    px,py=S.ctx.user_to_device(*offset) if pt is None else S.ctx.user_to_device(*pt)
    xx,yy=p['inverse'].transform_point(px,py)
    p['contacts'].append(dict(item=key,owner=parents,world=[round(xx,4),round(yy,4)]))
def move_prop(p,key,who,fn,angle,rest_angle,anchor,offset=(0,0)):
    grip=p['j'][who][2]
    with local(*grip,angle):
        track(p,key,who)
        with local(*offset,-rest_angle):
            S.ctx.translate(-anchor[0],-anchor[1]);fn()
def tongs(p):
    f=p['f'];who='A.L';g=p['j'][who][2]
    a=p.get('tong_angle',39 if f==58 else -52)
    grip_back(p,who,a,.88)
    with local(*g,a):
        track(p,'tongs',who)
        if f==58:
            with local(0,119,-a):
                S.pasta(0)
                for k in (-16,5,21):
                    tube([(k,-10),(k-14,4,k+12,21,k+1,36)],'#ffcc39',5,'#ad5d27',1.8)
        for q in (-1,1):
            t=25 if f==58 else 31
            tube([(0,-26),(q*7,16),(q*t,78),(q*(t-4),95)],'#dce5ec',10,INK,3)
            with local(q*(t-3),94,14*q):
                rr(-8,-9,16,30,6,'#32657b',INK,3)
                ln([(-3,-3),(-3,12)],'#97d6e5',2.2)
        oval(0,-29,9,9,'#ffb631',INK,4)
        oval(0,-29,2.4,2.4,INK)
    grip_front(p,who,a,.88)
def pass_cloth(p):
    # Opposite corners are simultaneously supported. Only one cloth polygon.
    h,r=p['corners']
    for k in p['cloth_grips']:grip_back(p,k,0,.92)
    x,y=h;u,v=r
    path([(x-7,y-14),(x+50,y+2,u-54,v+47,u+8,v-10),(u+26,v+111),
          (u-20,v+123,u-37,v+110,u-61,v+137),(x-25,y+92)],COOL,INK,6)
    path([(x-7,y-14),(x+48,y+2,u-55,v+47,u+8,v-10),(u+4,v+99),
          (u-45,v+138,x+57,y+33,x-9,y+70)],LINEN,INK,6)
    ln([(x-1,y+3),(x+46,y+22,u-48,v+65,u+2,v+6)],HEM,8)
    ln([(x+1,y+54),(x+48,y+26,u-33,v+117,u-2,v+87)],HEM,6)
    ln([(x+36,y+11),(x+42,y+32)],'#becddc',5)
    ln([(u-32,v+45),(u-18,v+69)],'#cedbe7',5)
    track(p,'cloth.A','H.R' if 'H.R' in p['cloth_grips'] else 'free',h);track(p,'cloth.B','A.R' if 'A.R' in p['cloth_grips'] else 'free',r)
    if 'H.R' in p['cloth_grips']:grip_front(p,'H.R',-12,.92,True)
    if 'A.R' in p['cloth_grips']:grip_front(p,'A.R',6,.92)
def bib(p):
    x,y,a=p['h']
    with local(x-46,y+118,14):
        path([(-45,-20),(2,0,30,0,61,-10),(69,87),(20,119,-48,118,-70,91)],LINEN,INK,6)
        ln([(-55,83),(0,106,38,86,57,79)],HEM,7)
        ln([(-31,5),(-34,46)],'#ccdbe8',4);ln([(26,5),(21,42)],'#ccdbe8',4)
        track(p,'cloth','collar')
def veil(p):
    f=p['f'];x,y,a=p['h']
    if f==294:
        for id in ('H.R','H.L'):grip_back(p,id,0,.93)
    with local(x,y,a):
        if f==236:
            # F236 is the first frame across both eyes. The rear flap is still flying.
            path([(-152,34),(-185,-7,-163,-129,-121,-156),(-126,-111,-70,-114,-34,-127),
                  (59,-185,144,-71,211,-102),(173,-79,179,-24,133,2),(154,30),(109,54),
                  (-11,22,-56,90,-152,34)],COOL,INK,7)
            path([(-135,-63),(-64,-94,-28,-38,75,-74),(136,-89,165,-47,199,-56),
                  (151,-22,188,30,133,51),(61,75,-31,31,-130,69),(-156,47)],LINEN,INK,7)
            ln([(-139,40),(-42,7,67,61,125,34),(161,16,144,-11,169,-30)],HEM,10)
            ln([(-96,-62),(-81,-44,-86,-19,-83,-3)],'#c0d2df',6)
            ln([(90,-62),(84,-38,99,-19,94,5)],'#c0d2df',6)
        else:
            path([(-125,34),(-161,-26,-109,-102,-127,-133),(-108,-175,-60,-199,10,-202),
                  (98,-197,119,-154,121,-94),(149,-18,124,13,139,70),(74,80,40,47,5,58),
                  (-38,64,-89,80,-135,65)],LINEN,INK,7)
            path([(-122,-128),(-93,-176,-56,-180,-26,-186),(-97,-143,-67,-61,-104,40),
                  (-119,32),(-126,-29,-102,-69,-122,-128)],COOL)
            path([(63,-164),(118,-149,110,-69,123,-26),(110,19),(76,-12,112,-64,63,-164)],COOL)
            ln([(-123,44),(-57,57,-19,26,38,41),(80,56,96,55,126,53)],HEM,9)
            ln([(-72,-104),(-45,-75,-71,-25,-60,12)],'#c5d3dd',6)
            ln([(56,-87),(48,-34,79,-19,67,14)],'#c5d3dd',6)
        track(p,'cloth','over eyes')
    if f==294:
        for k in ['H.R','H.L']:
            track(p,'side fold',k,p['j'][k][2])
            grip_front(p,k,(-12 if k=='H.R' else 12),.93,k=='H.R')
def waiter(p):
    f=p['f'];a,b=p['j']['H.L'][1:]
    x=a[0]+(b[0]-a[0])*.48;y=a[1]+(b[1]-a[1])*.48
    with local(x,y,0,.64 if 405<=p.get('frame',0)<=416 else 1,1):
        track(p,'cloth','left forearm')
        if f==368:
            path([(-42,-17),(40,-23),(70,111),(26,143,-27,146,-55,125)],COOL,INK,7)
            path([(-46,-18),(-43,-58,30,-60,45,-21),(55,101),
                  (26,130,-15,99,-45,124)],LINEN,INK,7)
            ln([(-36,101),(4,84,17,109,45,91)],HEM,8)
            ln([(-18,-31),(-21,51)],'#c1d1dd',5)
            ln([(23,-35),(27,42)],'#c1d1dd',6)
        else:
            path([(19,-47),(47,-17,9,33,-7,42),(-34,69,-55,67,-67,103),(-109,88),
                  (-68,18,-87,-45,19,-47)],COOL,INK,7)
            path([(4,-37),(18,-22,-9,6,-18,48),(-44,61,-67,60,-82,107),(-117,90),
                  (-101,63,-104,-5,-81,-27),(-53,-49,-31,-30,4,-37)],LINEN,INK,7)
            ln([(-105,74),(-85,88),(-57,45,-35,49,-29,28)],HEM,7)
            ln([(-56,-19),(-67,27)],'#c3d4e4',5)
def shaker(p):
    who='A.L';theta=14
    grip_back(p,who,theta,.92)
    move_prop(p,'shaker',who,S.season,theta,0,S.A['season'],(0,4))
    grip_front(p,who,theta,.92)
def fork(p,who):
    cable=who=='A.R';g=p['j'][who][2];a=29 if cable else 171
    instrument='fork_l' if cable else 'fork_r'
    if instrument in p['owners']:raise ValueError('duplicate '+instrument)
    p['owners'][instrument]=who
    if cable:
        tube([(402,1222),(420,1198,552,1196,529,1104),(519,1042,562,1025,505,1018)],'#f63e31',13,'#6d1923',4)
        ln([(405,1219),(432,1193,544,1195,526,1103)],'#ff8469',3)
    grip_back(p,who,a,.87)
    with local(*g,a):
        track(p,'cable fork' if cable else 'pasta fork',who)
        with local(0,-33 if not cable else -17):S.utensil(0,0,0)
        if cable:
            for yy in (-80,-69):
                tube([(-17,yy),(1,yy+11,20,yy-5,33,yy+2)],'#ed3627',8,'#661b23',3)
        else:
            for yy in (-93,-77):
                tube([(-15,yy),(3,yy-6,11,yy+7,27,yy)],'#ffd434',6,'#a85e24',2)
    grip_front(p,who,a,.87,not cable)
