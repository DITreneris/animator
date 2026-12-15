"""One locked cross-section. Coordinates use the 1080 x 1920 delivery plane."""
from math import sin,cos,pi,tau,atan2,dist
import cairo
import rig as R
K=R.K
I='111421'
steel='415575'
milk='F6FAFF'
brass='FFC025'
def col(s):return K.hx(s) if isinstance(s,str) else s
def src(c,z):
    if isinstance(z,cairo.Pattern):c.set_source(z)
    else:c.set_source_rgb(*col(z))
def grad(y,h,*colors):
    g=cairo.LinearGradient(0,y,0,y+h)
    for i,z in enumerate(colors):g.add_color_stop_rgb(i/(len(colors)-1),*col(z))
    return g
def paint(c,z,lw=0,ink=I):
    src(c,z)
    if lw:
        c.fill_preserve()
        src(c,ink);c.set_line_width(lw);c.stroke()
    else:c.fill()
def box(c,x,y,w,h,z,r=0,lw=0,ink=I):
    if r:K.rr(c,x,y,w,h,min(w/2,h/2,r))
    else:c.rectangle(x,y,w,h)
    paint(c,z,lw,ink)
def dot(c,x,y,r,z,lw=0,ink=I,ry=None):
    K.ell(c,x,y,r,ry if ry is not None else r);paint(c,z,lw,ink)
def path(c,p):
    c.move_to(*p[0])
    for xy in p[1:]:c.line_to(*xy)
def poly(c,p,z,lw=0,ink=I):
    path(c,p);c.close_path();paint(c,z,lw,ink)
def ln(c,p,z,w):
    path(c,p);src(c,z);c.set_line_width(w);c.stroke()
def pipe(c,p,z,w,edge=6):
    ln(c,p,I,w+edge*2);ln(c,p,z,w)
def curve(c,p,z,w):
    c.move_to(*p[:2]);c.curve_to(*p[2:]);src(c,z);c.set_line_width(w);c.stroke()
def arc(c,x,y,r,a,b,z,w):
    c.new_sub_path();c.arc(x,y,r,a,b);src(c,z);c.set_line_width(w);c.stroke()
def shine(c,x,y,r,t):
    p=[(x+r*cos(q*pi/4)*(1 if q%2==0 else .30),y+r*sin(q*pi/4)*(1 if q%2==0 else .30))for q in range(8)]
    poly(c,p,t)
def shadow(c,x,y,w,h,alpha=.16):
    K.ell(c,x,y,w,h);c.set_source_rgba(.04,.08,.2,alpha);c.fill()
def bolt(c,x,y,r=6):
    dot(c,x,y,r,'B1C3D0',3,'293748')
    ln(c,[(x-r*.45,y),(x+r*.45,y)],'61758B',2.4)
def new():
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920)
    c=cairo.Context(sf);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND)
    return sf,c

def sky(c):
    box(c,0,0,1080,723,grad(0,715,'6CBCD3','FFE7AC','FFD377'))
    dot(c,811,144,90,'FFF4C7')
    for x,y,s in ((-8,120,1.3),(240,58,.65),(685,168,.63),(984,94,.85)):
        c.save();c.translate(x,y);c.scale(s,s)
        for cx,cy,r in [(24,0,20),(55,-14,34),(92,-6,26),(121,3,15)]:dot(c,cx,cy,r,'FFFAE3')
        box(c,0,0,143,22,'FFFAE3',12);c.restore()
    for x,y,w in ((-38,178,130),(100,207,100),(913,168,113),(1035,117,89)):
        box(c,x,y,w,195,'7A9FB5');box(c,x+12,y-16,w-24,22,'7A9FB5')
        for k in range(3):box(c,x+14+24*k,y+17,10,170,'B7C7CA')
    # A quiet rooftop crown above the title rail.
    box(c,105,185,870,95,'24324C',14,8)
    box(c,262,150,556,95,'354766',8,7)
    for q in range(15):
        box(c,281+36*q,161,13,16,'8193A7',3)
    for x,y,w in [(440,113,200),(471,86,138),(500,60,80)]:
        box(c,x,y,w,130,'24324C',7,6)
    box(c,532,18,16,75,'E4AC56',6,5)
    dot(c,540,19,10,'FFDA67',5)
    for x in (480,510,540,570,600):box(c,x-4,124,8,66,'EFBE62',4)
    for x in (170,901):box(c,x,143,12,42,'485E78',4,4);dot(c,x+6,143,8,'EE845A',4)
    box(c,0,198,1080,152,'162238',0,8)
    box(c,0,202,1080,10,'D5A658')
    box(c,0,326,1080,12,'F3C26A')

def steam(c,x,y,u=0.,light=1):
    for j in (-1,1):
        a=x+j*12
        z=cairo.SolidPattern(1,1,.95,.8*light)
        curve(c,(a,y,a+13,y-17,a-17+u,y-25,a-3+u,y-47+(5*j)),z,6)
def mug(c,x,y,red=True,flip=1,s=.93,hot=True):
    # x,y is cup centre. The visible finger opening is (+49,0) in cup space.
    c.save();c.translate(x,y);c.scale(flip*s,s)
    red1,red2,red3=('F95840','BB3128','FF9B64') if red else ('FFFDF7','DFE0EC','FFDD6F')
    arc(c,42,0,20,-1.7,1.7,I,21)
    arc(c,42,0,20,-1.7,1.7,red1,9)
    box(c,-41,-34,82,76,red2,14,6)
    box(c,-38,-33,76,61,red1,10)
    dot(c,0,-31,40,red3,5,I,10)
    dot(c,0,-31,33,'653429',0,I,6)
    if red:
        box(c,-31,-15,7,30,'FFAE8D',4)
        if hot:steam(c,2,-44)
    else:
        box(c,-37,11,74,7,'E79B24')
    c.restore()
    return x+49*flip*s,y
def rail(c):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,155)
    r=cairo.Context(s);R.P.C.topbar(r,'PAYDAY',7)
    c.save();c.translate(12,207);c.scale(.952,.925);c.set_source_surface(s,0,0);c.paint();c.restore()

def sheet(c,x,y,w,h,ang,color,clip=True):
    c.save();c.translate(x,y);c.rotate(ang)
    box(c,-w/2,-h/2,w,h,color,3,3,'657286')
    if clip:dot(c,0,-h/2+6,5,'C05F3C',1.8)
    for i in range(3):box(c,-w*.31,-h*.23+13*i,w*(.45 if i==2 else .62),4,'9AA3AF',2)
    c.restore()

def background(c,header=True):
    sky(c)
    # Continuous floors, one clear central lane.
    box(c,0,339,1080,385,grad(340,367,'F9BC55','FFE6AA','FFDA78'))
    dot(c,877,448,65,'FFF4C7')
    for j,(x,y,w) in enumerate([(6,520,93),(94,432,122),(195,528,108),(312,509,90),(453,569,64),(567,495,99),(666,553,80),(728,447,95),(813,535,89),(924,497,160)]):
        fill=('EFB865','F7C575','E9AD5D')[j%3]
        box(c,x,y,w,648-y,fill)
        if j%2==1:box(c,x+17,y-14,w-34,38,fill)
        for k in range(3):box(c,x+13+(w-20)/3*k,y+14,9,636-y,'FFDF98')
    for x in (24,333,748,1040):
        box(c,x,341,12,324,'A67647')
        box(c,x+2,341,3,317,'EAD3A3')
    box(c,0,629,1080,96,'DB985E')
    box(c,0,622,1080,13,'FFD27B',0,4,'865632')
    box(c,0,688,1080,36,'B3754A')
    vault(c)
    box(c,0,742,1080,398,grad(742,383,'7DB1AE','B8DECD','A9D4C0'))
    # A pin board, no diagnostic panel or buttons.
    box(c,38,796,253,193,'5D807A',10,5,'32545A')
    box(c,50,807,230,167,'A5CCC0',6)
    sheet(c,106,883,74,114,-.13,'F6F8EC')
    sheet(c,206,858,83,73,.09,'FFE599')
    sheet(c,199,932,105,67,-.05,'F9F5E9')
    box(c,0,1051,1080,98,'5D9C93')
    box(c,0,1064,1080,10,'4F7B78')
    box(c,0,1115,1080,37,'7BA8A2')
    box(c,20,1098,182,17,'3F565D',3,4)
    for i,z in enumerate(['385B77','E9AB61','576F7B','DFE9E0']):
        x=33+38*i
        box(c,x,1013,34,84,z,4,3,'37505B')
        box(c,x+7,1023,19,24,'F7F9E8',2)
        dot(c,x+17,1077,6,'273F53')
    # The basement has a cast iron workbench and an open press.
    box(c,0,1166,1080,549,grad(1166,510,'94ABB9','D7E4E5','B6CAD3'))
    for x in (37,266,746,1039):
        box(c,x,1172,5,467,'96ACBB')
        for y in (1194,1564):dot(c,x+3,y,6,'788C9D')
    box(c,0,1551,1080,129,'8195AF')
    # Base of the building, outside the story band.
    box(c,0,1670,1080,250,grad(1670,250,'334967','152136'))
    for x in range(34,1080,180):
        box(c,x,1700,124,224,'253753',8,3,'192D4B')
        box(c,x+14,1721,96,7,'3D5474',3)
    for y in (711,1135,1665):
        box(c,-2,y,1084,34,'25344B',1,5)
        box(c,0,y+3,1080,7,'65788A')
    for x in (0,1062):box(c,x,338,18,1335,'27384B')
    # Shallow public elevator recessed into the same building.
    for a,b,color in [(340,743,'F6D495'),(744,1167,'A7CAC6'),(1168,1658,'BCD0D9')]:
        box(c,424,a,253,b-a+1,color)
    for x in (414,671):
        box(c,x,340,15,1327,'41556B')
        box(c,x+4,340,5,1327,'BCCED8')
    for y in (476,901,1268):
        for d in (-1,1):
            ln(c,[(530,y+d*32-9*d),(552,y+d*32+9*d),(574,y+d*32-9*d)],'8198A5',8)
    if header:rail(c)
    # Seats have different silhouettes and materials.
    box(c,41,384,287,323,'702931',75,7)
    box(c,57,396,256,269,'B95141',56,5,'E8975B')
    box(c,88,435,189,220,'9C3A38',45)
    for x in (35,281):box(c,x,549,46,141,'86302C',25,7)
    box(c,746,884,252,205,'345265',55,7)
    box(c,45,1387,230,250,'495A77',42,6)
    box(c,56,1398,208,206,'677F9C',40)
def desks(c):
    for x,y,w,front,trim,h in [(-8,646,430,'873928','CA7642',64),(688,1074,401,'476873','7F9A9F',58),(-6,1585,1094,'3A5368','7F9CAF',80)]:
        box(c,x+9,y+8,w-18,h,front,2,6)
        box(c,x,y,w,24,trim,6,6)
        box(c,x+6,y+3,w-12,5,'FBD181' if x<0 else 'AED0C5',3)
    box(c,134,686,144,6,'E6A552',3)
    box(c,800,1114,130,6,'9AB5B5',3)
    for x in range(40,1080,110):bolt(c,x,1637,7)
    for x in (745,994):box(c,x-49,1070,98,8,'D4BD75',3,3)

def coin(c,x,y,r=36,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(r/40,r/40)
    dot(c,0,0,40,'D57705',5)
    dot(c,0,-3,36,'FFDF35',2,'F49E00')
    dot(c,0,-3,29,'FFCA17',2.4,'ED9907')
    arc(c,0,-3,32,3.44,4.88,'FFFFB4',4.5)
    K.txt(c,'$',0,-2,51,K.hx('8F4904'),lw=0)
    c.restore()
def stack(c,x,y,n,pitch=17,w=47,face=True):
    if n<=0:return
    if n==1 and face:
        coin(c,x,y-28,28)
        return
    if n==2 and face:
        coin(c,x-18,y-25,25,-.11)
        coin(c,x+18,y-26,26,.10)
        return
    for j in range(n):
        yy=y-(j+1)*pitch
        box(c,x-w,yy,w*2,pitch,'F29B09',5,4)
        box(c,x-w*.82,yy+2,w*.42,pitch-4,'FFDC32',2)
        box(c,x+w*.44,yy+2,w*.21,pitch-4,'D77B07',2)
        dot(c,x,yy,w,'FFDE26',3.3,I,6)
    dot(c,x,y-n*pitch-1,w*.77,'F9BB10',2,'CC8006',4.5)
    if face:coin(c,x+3,y-31,31)

def vault(c):
    # Existing personal savings stay apart from the two live piles.
    box(c,744,438,257,253,'4A3F4A',20,7)
    box(c,727,428,231,245,'405068',17,7)
    box(c,744,446,197,205,'7E91A3',12,6)
    box(c,755,459,175,180,'1D273B',12,5)
    for x in [744,914]:box(c,x,670,29,25,'393746',4,5)
    for x,y,n in [(790,631,12),(888,631,14),(840,636,10)]:
        stack(c,x,y,n,12,35,False)
    coin(c,795,608,26);coin(c,855,607,28)
    for y in (475,592):box(c,922,y,38,29,'FBBD4F',5,5)
    poly(c,[(950,443),(1039,403),(1039,693),(950,661)],'8A9BB0',7)
    poly(c,[(960,459),(1026,433),(1026,669),(960,645)],'485B78',5)
    dot(c,979,549,21,'E6A544',5,I,42)
    box(c,969,538,44,21,'FFC857',7,5)
    for x,y,n in [(731,699,5),(904,699,6),(839,696,3)]:stack(c,x,y,n,13,35,False)
    coin(c,789,669,30);coin(c,846,671,28);coin(c,942,679,20)

