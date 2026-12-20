"""Hand wheel, timed belt drive, eccentric press and every visible moving coin."""
import cairo
from draw import *
from motion import *
from antique import casting, tread, gauge, vapor, hexnut, stuck

def wheel(c,pt,t,red=False):
    x,y=pt
    c.save();c.translate(x,y)
    dot(c,0,0,61,'202E41',6)
    dot(c,0,0,52,'B83B29' if red else 'BB7935',5)
    dot(c,0,0,35,'34485D',4)
    for j in range(5):
        a=t+j*tau/5
        pipe(c,[(0,0),(39*cos(a),39*sin(a))],'D04B31' if red else 'DEA351',11,3.8)
    dot(c,0,0,17,'CDD0AD',5);hexnut(c,0,0,11,t)
    if red:
        arc(c,0,0,46,t+.5,t+1.79,'FFB273',6)
        pipe(c,[(0,0),(CRANK*cos(t),CRANK*sin(t))],'FFD078',16,4.2)
        dot(c,CRANK*cos(t),CRANK*sin(t),14,'D9DDE1',4)
        dot(c,0,0,9,'708CA4',4)
    c.restore()
def machine(c,f):
    # r2: the press sits 13 % less saturated, so the gold is the brightest thing in the basement.
    c.push_group()
    _machine(c,f)
    group=c.pop_group()
    c.set_source(group);c.paint()
    c.save();c.set_operator(cairo.OPERATOR_HSL_SATURATION)
    c.set_source_rgba(.5,.5,.5,.13);c.mask(group);c.restore()
def _machine(c,f):
    angle=phase(f)
    casting(c)
    # A strip of blanks feeds the die from the right.
    box(c,756,1375,280,29,'678C99',5,5)
    box(c,802,1362,244,14,'FDC238',3,4)
    for k in range(5):
        xx=836+(k+(1-turns(f)%1))*37
        ln(c,[(xx,1366),(xx,1372)],'B47916',4)
    box(c,995,1329,61,73,'4C7583',10,5)
    for yy in (1349,1382):
        dot(c,1025,yy,12,'C1DAE6',4)
        ln(c,[radial((1025,yy),-8,angle),radial((1025,yy),8,angle)],I,3.2)
    box(c,731,1378,172,26,'33465A',7,6)
    box(c,727,1372,176,14,'D4E7E6',4,4)
    box(c,736,1389,138,20,'557C89',4,4)
    tread(c,f)
    stuck(c,f)
    wheel(c,HUB,angle,True)
    wheel(c,CAM,angle,False)
    pin,cross,die=press(f)
    pipe(c,[pin,cross],'B69979',21,6)
    ln(c,[(pin[0]-5,pin[1]),(cross[0]-5,cross[1])],'FFFFFF',4)
    box(c,798,cross[1]-19,165,38,'A7462D',10,6)
    box(c,811,cross[1]-11,112,8,'E09151',3)
    box(c,813,cross[1]+16,48,22,'DBE6E7',5,5)
    box(c,786,die-20,101,20,'983120',4,5)
    for p in (cross,pin):
        dot(c,*p,16,'6692A0',5);bolt(c,*p,7)
    gauge(c,f)
    # r1: no steam puffs.
    # A short, worn exit lip connects the die to the outgoing blank.
    poly(c,[(729,1360),(778,1360),(793,1370),(770,1385),(724,1381)],'304650',4.5)
    box(c,722,1372,66,9,'DAC18D',4,3.8)
def dock(c):
    box(c,460,1533,180,51,'364A60',8,6)
    box(c,431,1532,238,23,'8DB6C1',6,6)
    box(c,438,1535,224,6,'E3F8F8',2)
    for i in range(6):
        x=469+i*28
        poly(c,[(x,1560),(x+12,1560),(x+4,1578),(x-8,1578)],'F4B93A')
    box(c,544,1519,12,14,'526479',3,4)
def lift(c,f):
    y=elevation(f)
    # r2: the lit arrow on every floor shows where the car is going, like a real lift.
    dy=elevation(f+1)-elevation(f-1)
    if abs(dy)>2:
        d=-1 if dy<0 else 1
        for yy in (476,901,1268):
            ln(c,[(530,yy+d*32-9*d),(552,yy+d*32+9*d),(574,yy+d*32-9*d)],'E8912A',9)
    box(c,426,y+10,248,23,'3E4F6A',7,6)
    box(c,435,y+15,230,8,'AFCFDF',4)
    shadow(c,X,y+9,66,8)
    for x in [419,675]:box(c,x-7,y-14,18,47,'6A8599',4,4)
def money(c,f):
    # The first two stay exactly where the coffee was. Show every subsequent
    # coin on the tower, each one accounted for at the press.
    if f>=146:
        x=first_cash(f)
        stack(c,x,644,2,EXEC,53,False)
        coin(c,x+1,619,24)
    if f>=324:
        x,y=DESK[-1]
        n=4 if f<451 else 12
        osc=settle(f,-1)
        pitch=EXEC-.28*osc
        c.save();c.translate(x,y)
        c.transform(cairo.Matrix(1,0,-.006*osc,1,0,0))
        if n==4:
            stack(c,0,0,2,pitch,56,False)
            stack(c,crooked(f),-2*pitch,2,pitch,56,False)
            coin(c,0,-31,31)
        else:
            # Coins migrate one at a time into his personal space. Keep the
            # edges level and the middle of the stack over the desk support.
            lean=tower_lean(f)
            for i in range(n):
                xx=-lean*(i/(n-1))**1.16
                stack(c,xx,-i*pitch,1,pitch,56,False)
            coin(c,1,-31,31)
        c.restore()
    for i,n in enumerate(inventory(f)):
        stack(c,stash(f,i),COUNT_Y,n,PITCH,44)
    moving=counting(f)
    if moving:
        p,u,q=moving
        coin(c,*p,28+3*sin(u*pi),.15*q*sin(tau*u))
    for l in LOADS:
        for q in (-1,1):
            start,end=l.delivery(q)
            if f>=end: continue
            hits=pieces(l,q)
            n=sum(1 for h in hits if f>=arrival(h))
            if n:
                moving=f>=start
                x,y=delivery(f,l,q) if moving else payload(f,l,q)
                # Coins tip into their final profile on the receiving edge.
                pitch=mix(min(20,126/n),EXEC if q==-1 else PITCH,ramp(f,start,end))
                w=46+((7 if l==LOADS[0] else 10) if q==-1 else -2)*ramp(f,start,end)
                if q==-1 and l==LOADS[0] and f>=start+6:
                    u=ramp(f,start+6,end)
                    for index in range(2):
                        v=mix(25+index,11,u)
                        ww=mix(25+index,w,u)
                        xx=x+(2*index-1)*18*(1-u)
                        yy=y-mix(25+index,(index+.5)*pitch,u)
                        c.save();c.translate(xx,yy);c.scale(ww/25,v/25)
                        coin(c,0,0,25,(2*index-1)*.1*(1-u))
                        c.restore()
                    if u>.08:
                        c.save();c.translate(x+1,y-25);c.scale(1,u)
                        coin(c,0,0,24)
                        c.restore()
                elif q==-1 and l==LOADS[1] and f>=start-8:
                    stack(c,x,y,n-2,pitch,w,False)
                    stack(c,x+crooked(f),y-(n-2)*pitch,2,pitch,w,False)
                    coin(c,x,y-31,31)
                elif q==-1 and l==LOADS[2] and f>=start-8:
                    stack(c,x,y,n,pitch,w,False)
                    roll=1-ramp(f,start-8,start)
                    if roll>.01:
                        c.save();c.translate(x+3,y-31*roll);c.scale(1,roll)
                        coin(c,0,0,31)
                        c.restore()
                else:stack(c,x,y,n,pitch,w)
                # Fingers curl around the bottom edge while the palm supports it.
                if l.up-4<=f<end:
                    hx,hy=claw(f,q)
                    k=hold(f,l.up-4,l.up,start+(end-start)*.25,end-1)
                    if k>0.55:
                        c.save();c.translate(hx,hy);c.scale(1,k)
                        box(c,-13,-12,25,17,milk,7,4)
                        c.restore()
            for i,h in enumerate(hits):
                if h+1<=f<arrival(h):flying(c,f,h,q,i+1)
    if f>=628:flying(c,f-630,STRIKES[0],-1,1)
    h=STRIKES[-1]
    if h+1<=f<arrival(h):flying(c,f,h,-1,1)
    if arrival(h)<=f<POST[1]:
        x,y=last_coin(f)
        r=payday_radius(f)
        edge,sink=post(f)
        if sink>0:
            c.save();c.rectangle(-50,-50,1180,y+50);c.clip()
        # r4 fix: the coin is drawn where it is (his palm, MY AI's hand) until the post starts
        c.save();c.translate(*(post_coin(f) if f>=POST[0] else (x,y)));c.scale(1-.82*edge,1)
        coin(c,0,0,r,.24*sin(pi*ramp(f,543,556)))
        c.restore()
        if sink>0:c.restore()
def flying(c,f,h,q,index):
    x,y,t=trajectory(f,h,q,index)
    c.save()
    if t<.35:
        c.rectangle(385,1285,426,236)
        c.clip()
    c.translate(x,y)
    flatten=.72*ramp(t,.70,1) if index>=3 else 0
    c.scale(1,.27+.73*ramp(t,0,.24)-flatten)
    radius=payday_radius(f) if h==STRIKES[-1] else 28 if index==1 else 26 if index==2 else 43
    coin(c,0,0,mix(27,radius,ramp(t,.25,1))+7*sin(pi*t),.30*sin(tau*t))
    c.restore()
