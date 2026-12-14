"""Revised animation exposure F000–030 only. All positions in the original stage space.
Both arms refer to one rigid utensil. Source and target points at F030 are the pickup pose.
"""
import actors as C, world as W, transfer as T, objects as O, seam
from layout import seed,arm,between,plus
from stage import local,path,ln,INK
from actors import fromlocal
from math import hypot
C.K.FACES['caught']=('open',('raised','worried'),'o')
C.K.FACES['uncertain']=('open',('worried','raised'),'flat')

def pose(f,at,align):
    assert f in range(31)
    p=seed(f,58)
    def xy(knots):return at(f,knots)
    p.update(block='count',gesture=('count' if f<=7 else 'choose' if f<=21 else 'chest'),
             mode='open' if f<9 else 'focus' if f<15 else 'happy' if f<23 else 'focus',
             turn=xy({0:-.24,8:-.35,12:-.39,17:-.13,22:-.19,30:-.22}),
             look=xy({0:(-7,10),8:(-11,6),12:(-11,8),17:(-3,6),30:(-9,7)}),
             a=xy({0:(514,826),4:(514,844),8:(512,884),10:(507,892),12:(502,896),14:(508,870),
                   16:(529,816),18:(543,792),21:(525,786),24:(513,796),30:(506,805)}),
             h=xy({0:(172,662,4),5:(174,674,6),9:(177,659,-5),13:(178,660,-5),15:(186,663,1),17:(177,653,5),
                  20:(168,661,7),23:(172,667,-3),26:(176,682,3),30:(176,670,-4)}),
             e=xy({0:(838,645,-3),7:(834,639,-6),10:(828,663,-2),13:(831,645,-6),
                   17:(833,652,-4),22:(834,656,-2),30:(838,651,-3)}),
             hexpr='hopeful' if f<15 or f>=23 else 'caught' if f<=19 else 'uncertain',
             eexpr='notices' if f<=7 or f>=21 else 'charmed' if f<=11 else 'evacalm',
             gaze=xy({0:12,5:14,8:24,14:24,17:19,21:14,24:19,30:15}),
             egaze=xy({0:-16,6:-23,12:-21,16:-12,21:-14,25:-22,30:-17}),
             op=xy({0:0,2:0,5:.3,7:.1,9:0,12:0,14:.10,15:0,21:0,23:.28,26:.50,30:.42}))
    # Eva's small nod and return. Feet share their existing anchors for the full exposure.
    arm(p,'E.R',(688,986),(768,1124),(747,821))
    # A quiet acknowledgement with her nearer hand against the scarf.
    p['j']['E.L'][0]=(925,819)
    align(p,'E.L',xy({0:(962,1134),3:(977,1122),6:(955,964),8:(890,867),10:(864,853),15:(863,855),
                   18:(862,873),21:(914,968),26:(968,1108),30:(962,1134)}),
                   xy({0:(975,982),4:(1000,971),8:(990,959),12:(973,950),17:(977,952),22:(996,953),30:(975,982)}))
    dz=xy({0:6,5:16,10:38,12:38,15:15,17:0})

    arm(p,'A.R',(334,1067),(337,1162),(392,982+dz))
    # Screen-left hand first counts both covers, then points along a line to Eva's chest.
    # Torso stays quiet so that the eye sees the forearm move from table level to the guest.
    hr=xy({0:(110,860),4:(138,884),6:(168,861),8:(244,805),10:(254,800),13:(254,800),
           15:(223,818),17:(186,832),20:(181,835),21:(159,850),22:(132,863),23:(114,877),25:(135,879),27:(138,874),30:(152,865)})
    ehr=xy({0:(57,966),5:(64,975),8:(118,902),10:(122,900),13:(122,900),15:(97,924),20:(85,935),24:(55,957),30:(70,966)})
    p['j']['H.R'][0]=xy({0:(86,836),10:(87,834),15:(93,831),19:(84,833),30:(87,836)})
    align(p,'H.R',hr,ehr)
    p['thumb_rotation']=xy({21:0,23:-32,25:-45,27:-40,30:0})
    p['count_angle']=xy({0:24,4:34,6:19,8:-17,10:-18,13:-18,18:-10,20:-9,21:-4})
    # One metal hinge. Before the grab it rises from the pan in the host's own hand.
    x,y,a=xy({0:(294,933,-58),4:(291,924,-55),8:(289,905,-52),11:(297,904,-54),
              12:(297,904,-54),13:(303,900,-56),14:(322,894,-60),
              15:(423,919,-63),16:(478,905,-55),17:(506,889,-44),18:(504,882,-32),
              20:(475,876,-14),23:(429,875,-5),24:(417,884,-4),26:(407,870,-4),
              30:(403.9985079954465,882.9851321802533,-4)})
    p['tong_origin']=origin=(x,y);p['tong_angle']=a
    p['tong_robot']=r=fromlocal(origin,a,(0,76))
    p['jaw']=xy({0:.38,4:.17,8:0,13:0,14:.42,15:1,16:.54,17:.22,18:0,23:0,
                 24:1,25:.61,26:.22,27:0,30:0})
    p['tip']=fromlocal(origin,a,(0,129))
    # The metal arrives in the robot's hand before the host's hand begins following it.
    hl=origin if f<=14 else xy({15:(325,891),16:(329,900),17:(351,905),18:(365,916),
             19:(364,921),21:(352,932),23:(321,946),26:(295,1016),30:(280,1051)})
    ehl=xy({0:(302,1010),5:(307,1006),12:(302,994),14:(332,981),17:(332,966),
            20:(329,971),23:(327,987),26:(326,977),30:(307,970)})
    p['j']['H.L'][0]=xy({0:(249,836),12:(249,832),15:(267,834),17:(257,835),21:(247,840),30:(248,847)})
    align(p,'H.L',hl,ehl)
    # Shoulder leads the reach. The open fingers get to the handle just before they close.
    p['j']['A.L'][0]=xy({0:(599,980),5:(603,961),8:(624,926),10:(599,934),12:(581,932),14:(586,947),17:(614,951),20:(622,950),24:(604,968),30:(599,980)})
    al=r if f>=12 else xy({0:(610,1114),4:(641,1065),6:(661,978),7:(628,966),8:(565,992),9:(501,996),
                          10:(437,993),11:(385,981),12:(348,945)})
    eal=xy({0:(645,1034),4:(660,1042),6:(683,1031),7:(684,1023),8:(658,1045),9:(609,1062),10:(544,1057),
            11:(478,1040),12:(464,1013),13:(468,1016),14:(485,1032),16:(579,1021),18:(627,1013),
            21:(577,1022),24:(520,1028),30:(503,1015)})
    sx,sy=p['j']['A.L'][0]
    p['j']['A.L'][0]=(sx,sy+dz*.86)
    align(p,'A.L',al,eal)
    return p

def count(p):
    # A side-on pair, separated at the tips with the thumb folded across the palm.
    f=p['frame'];x,y=p['j']['H.R'][2]
    with local(x,y,p['count_angle']):
        k=0 if f<7 else .33 if f==7 else .78 if f==8 else 1
        if k<1:
            end=77-39*k
            path([(-32,13),(-44,-11,-27,-34,-4,-34),
                  (26,-32),(62,-32),(81,-32,83,-12,69,-11),(26,-9),
                  (end-10,-1+4*k),(end+9,2,end+7,24,end-11,22),(22,15),
                  (19,36,-16,34,-32,13)],C.SKIN,INK,7.3)
            path([(-20,-20),(-15,-32,9,-35,16,-24),(29,-12,14,1,1,-7),
                  (-6,-12,-12,-11,-10,-6)],C.SKIN,INK,5.1,False)
            ln([(1,4),(16,6,17,14,9,20)],INK,4.7)
        else:
            path([(-32,14),(-41,-10,-22,-32,4,-30),(76,-30),(97,-29,96,-7,77,-6),
                  (26,-3),(36,9,29,25,15,28),(-4,34,-23,27,-32,14)],C.SKIN,INK,7.2)
            path([(-25,-15),(-20,-30,3,-34,17,-20),(29,-8,12,4,0,-6),(-9,-12,-13,-10,-14,-5)],
                 C.SKIN,INK,5,False)
            ln([(17,1),(24,7,23,13,16,15)],INK,4.8)
            ln([(-1,8),(9,9,11,16,5,22)],INK,4.6)

def curl(p):
    # Fingers have just closed on nothing, with the palm facing the missing hinge.
    f=p['frame']
    if f<=16:
        C.open_hand(p,'H.L',64 if f==15 else 72,.99)
    elif f==17:
        with local(*p['j']['H.L'][2],-5):
            path([(-30,13),(-35,-5,-26,-33,-3,-41),(15,-47,34,-37,38,-24),
                  (42,-9,24,-8,17,-19),(6,-13),(26,-1),(44,-2,43,17,28,21),
                  (12,38,-21,31,-30,13)],C.SKIN,INK,7)
            ln([(1,8),(14,6,20,16,30,11)],INK,5)
    elif f<=21:C.ball(p,'H.L',-18,True)
    else:C.ball(p,'H.L',-6)

def render(p):
    f=p['frame']
    T.base(p,'scene')
    W.back(p,('H.R','H.L','A.L','E.L'))
    C.sleeve(p,'E.L')
    if 5<=f<=23:
        C.open_hand(p,'E.L',-53,.86)
    else:C.ball(p,'E.L')
    T.heads(p)
    if f<=6:
        C.sleeve(p,'A.L')
        if f<=4:C.ball(p,'A.L')
        else:C.open_hand(p,'A.L',-24-18*(f-5),.86)
    W.table(p)
    C.sleeve(p,'H.L')
    if f>=7:C.sleeve(p,'A.L')
    a=p['tong_angle']
    holders=(['H.L'] if f<15 else [])+(['A.L'] if f>=12 else [])
    O.mark(p,'tongs',' + '.join(holders))
    for k in holders:C.grip_back(p,k,a,.92)
    seam.jaws(p)
    for k in holders:C.grip_front(p,k,a,.92,k=='H.L')
    if 7<=f<12:C.open_hand(p,'A.L',-79,.86)
    if f>=15:curl(p)
    if 15<=f<=17:
        # Two short recoil ticks follow the accelerating metal hinge, never the hand.
        x,y=p['tong_origin']
        with local(x,y,6 if f==15 else -5):
            n={15:22,16:45,17:25}[f]
            path([(-18,-5),(-19-n,-4),(-20,-11),(-16,-11,-15,-6,-18,-5)],INK)
            path([(-24,10),(-27-n*.81,12),(-24,5),(-19,4,-21,10,-24,10)],INK)
    C.sleeve(p,'H.R')
    if f<22:count(p)
    else:
        pos=p['j']['H.R'][2]
        with local(*pos,p['thumb_rotation']):
            with local(-pos[0],-pos[1]):W.thumb(p)
    p.update(pasta='pan',cable='prep bowl')
