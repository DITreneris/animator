"""Worn cast-iron press. Each articulation is driven from the hand wheel."""
from draw import *
from motion import *
from math import exp

def hexnut(c,x,y,r,t=0):
    poly(c,[radial((x,y),r,t+i*pi/3) for i in range(6)],'C5884E',4)
    dot(c,x,y,r*.54,'FFDC89',2.4)
    ln(c,[radial((x,y),-r*.40,t),radial((x,y),r*.40,t)],'63422D',2.4)

LACING=tau*RADIUS/2
def belt_travel(f,sign):
    return -sign*tau*RADIUS*turns(f)
def tread(c,f):
    # Leather belt pinned to the tangent points. The loose span whips on reversals.
    for sign in (-1,1):
        tension=min(1.,.32*pressure(f)+effort(f)*(.31+.45*heave(f)))
        reversing=ramp(turns(f-1)-turns(f+1),-.042,.042)
        slack=reversing if sign==1 else 1-reversing
        speed=min(1.,10*abs(turns(f+1)-turns(f-1)))
        def point(u):
            x=mix(HUB[0],CAM[0],u)
            y=HUB[1]+sign*RADIUS
            y+=(3+slack*(3+7*tension))*sin(pi*u)
            # r2: the whip phase wraps with the loop like the crank does.
            whip=mix(sin(tau*1.72*u+.51*f),sin(tau*1.72*u+.51*(f-630)),ramp(f,611,628))
            y+=sin(pi*u)*(1.65*speed+15*tension)*slack*whip
            return x,y
        gap=CAM[0]-HUB[0];pitch=LACING
        pipe(c,[point(j/44) for j in range(45)],'75432D',15,4)
        ln(c,[(x,y-4) for x,y in (point(j/44) for j in range(45))],'B67A44',3)
        v=belt_travel(f,sign)%pitch
        while v<gap:
            if v>7 and v<gap-8:
                for off in (-5,4):
                    x,y=point((v+off)/gap)
                    ln(c,[(x-2,y-5),(x+2,y+5)],'E2B077',3.5)
            v+=pitch

def casting(c):
    shadow(c,870,1574,178,11);shadow(c,347,1575,82,9)
    for x in (347,937):
        poly(c,[(x-59,1573),(x-22,1490),(x+22,1490),(x+59,1573)],'394D56',7)
        box(c,x-71,1567,142,17,'67817D',5,5)
    # Patched green headstock, bronze trim and an old riveted support.
    box(c,761,1211,245,338,'2F4443',22,7)
    box(c,749,1202,245,333,grad(1202,329,'57847C','365C59','325151'),21,8)
    box(c,772,1222,192,220,'292F38',11,6)
    box(c,802,1234,121,183,'8CA3A3',10,4)
    for x in (780,968):box(c,x,1219,18,241,'C4904C',6,5)
    for x in (784,972):box(c,x,1223,4,212,'F6CF86')
    box(c,742,1193,263,27,'87502D',8,6)
    box(c,750,1197,247,6,'E6AA68',3)
    box(c,772,1178,199,17,'A8723F',4,4)
    for x in (766,862,975):hexnut(c,x,1207,8,.33)
    # Worn edges, oxidised welds, old repair plate.
    for pts in [[(754,1290),(778,1300),(760,1320),(772,1330),(754,1356)],
                [(989,1250),(975,1260),(981,1270),(967,1281),(991,1297)],
                [(758,1517),(773,1507),(798,1529),(762,1529)]]:
        poly(c,pts,'8D4B2D')
    box(c,777,1414,93,91,'48716A',6,5)
    for x in (787,858):
        for y in (1427,1494):hexnut(c,x,y,6,.45)
    for i in range(3):box(c,795,1433+19*i,53,9,'1E3039',4)
    ln(c,[(750,1321),(772,1312),(767,1336),(794,1341)],I,4)
    pipe(c,[(757,1341),(722,1341),(709,1329),(709,1304)],'99603C',19,5)
    box(c,692,1294,34,14,'D9A659',4,4)
    # Angled old oil reservoir on the far edge.
    box(c,991,1400,41,97,'6B4930',12,5)
    box(c,1003,1412,17,71,'DEAE63',7,4)
    box(c,1005,1454,13,26,'8F4D25',5)
    box(c,990,1442,41,9,'AD8755',3,4)

def gauge(c,f):
    x,y=734,1236
    pin=pressure(f)
    dot(c,x,y,57,'794930',6)
    dot(c,x,y,49,'D8A557',4)
    dot(c,x,y,42,'FFF2C5',3)
    arc(c,x,y,34,-1.03,-.17,'CB392C',10)
    arc(c,x,y,34,-2.97,-1.18,'619A73',9)
    for j in range(7):
        a=-2.95+2.74*j/6
        ln(c,[radial((x,y),27,a),radial((x,y),37,a)],I,3.8)
    # The needle trembles in the red while the belt is stalled.
    a=mix(-2.87,-.24,pin)+.12*sin(f*1.9)*pin**3
    ln(c,[(x,y+5),radial((x,y+5),39,a)],'AE251B',7.4)
    dot(c,x,y+5,7,'CD7E34',3)
    box(c,x-13,y+20,26,6,'B18A61',3)
def vapor(c,f):
    # The valve breathes under load and releases when the clutch frees up.
    for t,big in VENTS:
        u=(f-t)/23
        if not 0<u<1:continue
        x=708-big*(21+95*u)
        y=1294-big*(14+61*u)
        k=big*(.40+.6*sin(pi*.70*u))
        c.save();c.push_group()
        for fill,mult,oy in [('37404B',1.07,0),('8D8F87',.95,-1),('B1B4AD',.69,-6)]:
            for a,b,r in [(0,0,35),(36,7,26),(18,-17,26),(-30,-12,28),(-20,12,22),(55,23,14)]:
                dot(c,x+a*k,y+(b+oy)*k,r*k*mult,fill)
        c.pop_group_to_source();c.paint_with_alpha(.97*(1-ramp(u,.57,1.0)))
        c.restore()
        if u<.48:
            for n in (0,1):
                ln(c,[(709-13*n,1285),(709-18*n-15,1268+5*n)],'F9F4DC',5)
def stuck(c,f):
    t=hold(f,361,371,412,421)
    if t<.01:return
    # The blank tips on edge and catches between the die and bed.
    x=858-t*24+1.8*t*sin(1.7*f)
    y=max(1362-29*t,press(f)[2]+29*t-2)
    c.save();c.translate(x,y);c.scale(1,.17+.83*min(t,max(.08,(1362-press(f)[2])/58)))
    dot(c,0,0,29,'FFCA38',5)
    dot(c,0,-1,22,'E7A318',3,'FFE471')
    arc(c,0,-1,19,-2.7,-1.9,'FFF5BC',4)
    c.restore()
    if 371<=f<=412:
        for i in (0,1):
            ln(c,[(793,1333+i*8),(768-i*8,1321+22*i)],'FFF2D3',5)

