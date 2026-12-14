"""Dinner for Two. Static G3.S1 kitchen. Pycairo, 1080 x 1920, one master coordinate system.
Artwork is an original locked background plane plus independently drawn vector props.
G3.S2 bindings add a label parameter and a condiment state. Master anchors unchanged.
"""
import math, os, ctypes, ctypes.util, json, csv, cairo
from pathlib import Path
from contextlib import contextmanager
from math import sin,cos,pi,radians
ROOT=Path(__file__).resolve().parent
W,H=1080,1920
INK='#141826'; NAVY='#1C2645'; GOLD='#FFCF1B'; BG='#ffefd6'
WOOD='#A45C2B'; DARK='#422918'; GREY='#554334'; SEA='#117A7B'
C=(540,1240); Q=.56; PLATE_R=108; ORBIT=150; BOARD_R=286
A={'left_seat':(315,1300),'right_seat':(845,1300),'step':(481,1275),'pan':(408,1046),
   'tongs_rest':(489,1037),'season':(546,1032),'bowl':(640,1046),'candle':(745,1060),
   'napkin':(334,1063),'fork_l':(315,1132),'fork_r':(821,1144),'ram':(163,1125),'grater':(239,1120),'tray':C}
font='Lilita One'
def register_font():
    fn=ctypes.util.find_library('fontconfig')
    if not fn:return
    fc=ctypes.CDLL(fn)
    fc.FcConfigGetCurrent.restype=ctypes.c_void_p
    fc.FcConfigAppFontAddFile.argtypes=(ctypes.c_void_p,ctypes.c_char_p)
    fc.FcConfigAppFontAddFile(fc.FcConfigGetCurrent(),os.fsencode(ROOT/'assets/LilitaOne-Regular.ttf'))
register_font()
WALL=cairo.ImageSurface.create_from_png(str(ROOT/'assets/kitchen_wall.png'))
def rgb(s):
    if not isinstance(s,str): return s
    s=s.strip('#')
    return tuple(int(s[i:i+2],16)/255 for i in range(0,len(s),2)) + ((1.,) if len(s)==6 else ())
def col(s):
    if isinstance(s,cairo.Pattern):ctx.set_source(s)
    else:ctx.set_source_rgba(*rgb(s))
def gradient(x1,y1,x2,y2,*stops):
    g=cairo.LinearGradient(x1,y1,x2,y2)
    for i,cl in enumerate(stops):g.add_color_stop_rgba(i/(len(stops)-1),*rgb(cl))
    return g
def vert(y1,y2,*v):return gradient(0,y1,0,y2,*v)
def hor(x1,x2,*v):return gradient(x1,0,x2,0,*v)
def shadow(x,y,a,b,alpha=0.16):
    oval(x,y,a,b,(.22,.11,.08,alpha))
def finish(fill=None,stroke=None,lw=3):
    if fill is not None:col(fill);ctx.fill_preserve()
    if stroke and lw>0:col(stroke);ctx.set_line_width(lw);ctx.stroke()
    else:ctx.new_path()
def oval(x,y,a,b,fill,stroke=None,lw=3):
    ctx.new_path();ctx.save();ctx.translate(x,y);ctx.scale(a,b);ctx.arc(0,0,1,0,2*pi);ctx.restore();ctx.close_path();finish(fill,stroke,lw)
def rr(x,y,w,h,r,fill,stroke=None,lw=3):
    r=min(max(r,.01),w/2,h/2)
    ctx.new_path()
    for i,(xx,yy) in enumerate([(x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r)]):
        ctx.arc(xx,yy,r,(i-1)*pi/2,i*pi/2)
    ctx.close_path();finish(fill,stroke,lw)
def path(pts,fill=None,stroke=None,lw=3,closed=True):
    ctx.new_path();ctx.move_to(*pts[0])
    for pt in pts[1:]:
        if len(pt)==6:ctx.curve_to(*pt)
        else:ctx.line_to(*pt)
    if closed:ctx.close_path()
    finish(fill,stroke,lw)
def ln(pts,stroke=INK,lw=3):path(pts,None,stroke,lw,False)
def tube(p,fill,width,edge=INK,lw=3):
    ln(p,edge,width+lw*2);ln(p,fill,width)
def text(s,x,y,size,fill=INK,face=font,align='center',maxw=None):
    ctx.save();ctx.select_font_face(face,0,cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    e=ctx.text_extents(s)
    if maxw and e.width>maxw:
        size*=maxw/e.width;ctx.set_font_size(size);e=ctx.text_extents(s)
    off={'center':.5,'left':0,'right':1}[align]
    ctx.move_to(x-e.x_bearing-e.width*off,y-e.y_bearing-e.height*.5);col(fill);ctx.show_text(s);ctx.restore()
@contextmanager
def local(x=0,y=0,rot=0,sx=1,sy=None):
    ctx.save();ctx.translate(x,y);ctx.rotate(radians(rot));ctx.scale(sx,sx if sy is None else sy)
    try:yield
    finally:ctx.restore()
def new_canvas(w,h):
    global ctx
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);ctx=cairo.Context(sf)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND);ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    return sf
PICTURE=(18.5,628.5,85,744.5)
def wall_picture():
    # Plate pixels. Paints over the canvas inside the gold frame on the left wall; the frame stays from the plate.
    x0,y0,x1,y1=PICTURE
    rr(x0,y0,x1-x0,y1-y0,0,vert(y0,y1,'#d6e6d6','#bcd4c4'),INK,2)
    rr(x0+1,712,x1-x0-2,y1-713,0,'#e2b26f')
    ln([(x0+1,712),(x1-1,712)],'#9a6232',1.6)
    oval(52,722,24,4,(.36,.18,.07,.22))
    path([(46,684),(42,672,47,664,52,663),(58,664,62,672,58,684),(64,694,60,704,52,704),(44,704,40,694,46,684)],'#b2c86b',INK,1.8)
    ln([(52,664),(53,657)],'#5b3a1e',1.8)
    path([(53,660),(57,654,63,655,64,657),(61,661,56,662,53,660)],'#6f9a46',INK,1.2)
    for x,y,t in ((41,700,-14),(63,699,12)):
        with local(x,y,t):
            oval(0,0,10,7.5,'#f6cd45',INK,1.8);oval(-3,-3,3.2,1.8,'#fff0a8')
    path([(32,703),(34,722,70,722,72,703)],vert(703,720,'#fbf6ea','#e3d6bf'),INK,2)
    ln([(36,707),(50,711,64,710,68,707)],'#ffffff',1.6)
def room():
    # Static background plate on a 1080-wide image plane. A separate floor plane projects from the kickboard.
    with local(sx=W/WALL.get_width()):
        ctx.set_source_surface(WALL,0,0);ctx.get_source().set_extend(cairo.EXTEND_PAD);ctx.paint()
        wall_picture()
    rr(0,1186,1080,H-1186,0,vert(1186,1920,'#c38b53','#F7BD7C','#f0b37b','#e19b65'))
    for i,(y,x) in enumerate([(1219,50),(1280,720),(1355,301),(1445,914),(1548,130),(1662,625),(1794,304)]):
        end=[1280,1355,1445,1548,1662,1794,1939][i]
        ln([(0,y),(1080,y)],'#bc7c4a',2.4);ln([(0,y+3),(1080,y+3)],'#ffd79b',1.8)
        ln([(x,y),(x+(x-540)*.105,end)],'#bf824c',2)
        for k in range(2):
            xx=(i*401+k*613)%1110-40;yy=y+13+(k+1)*(end-y)*.16
            ln([(xx,yy),(xx+52,yy-5,xx+134,yy+6,xx+257,yy-1)],(.57,.24,.08,.105),2.6)
    ln([(0,1186),(1080,1186)],'#674224',3)
    # Pool of warm light on floor
    oval(522,1658,506,75,(.44,.19,.09,.075))
def stool(x,y,side):
    with local(x,y,0,.78,1):
        shadow(0,356,137,19,.19)
        for q in (-1,1):
            tube([(q*62,29),(q*81,318)],'#784328',18,DARK,5)
            tube([(q*68,-390),(q*65,-4)],'#a26438',19,DARK,5)
        ln([(-65,-280),(65,-280)],DARK,21)
        rr(-101,-455,202,132,35,vert(-455,-317,'#ffb678','#b96339'),DARK,6)
        rr(-91,-445,182,111,28,vert(-445,-326,'#F1A364','#D87846'),'#874021',3)
        ln([(-76,-409),(-76,-445,-32,-431,27,-433)],'#ffc690',3.3)
        for u in (-52,0,52):
            oval(u,-386,6,6,'#BA5935','#864120',2.3);oval(u-1,-388,3.8,2.1,'#ffcb86')
        for q in (-1,1):
            tube([(q*57,26),(q*90,347)],'#b77840',22,DARK,5)
            ln([(q*54,42),(q*85,336)],'#e4a365',4)
            rr(q*90-12,333,25,24,5,'#c79745',DARK,4)
        tube([(-75,239),(75,239)],'#e2b95e',13,DARK,4)
        ln([(-68,236),(68,236)],'#ffe1a0',3)
        rr(-93,3,186,46,16,'#854323',DARK,5)
        oval(0,11,110,39,'#aa4b2a',DARK,5)
        oval(0,-2,111,38,vert(-42,35,'#ffd392','#d47443'),DARK,5)
        oval(0,-5,98,29,None,'#ffbf81',2)
def robot_step():
    with local(*A['step']):
        shadow(0,378,107,18,.17)
        for q in (-1,1):
            tube([(q*42,13),(q*61,365)],'#4b8c89',19,INK,4)
            tube([(q*42,16),(q*57,354)],'#83cbbe',10,'#335b5d',2)
            rr(q*61-12,353,24,25,6,'#355056',INK,4)
        for level,w in [(286,151),(146,128),(14,132)]:
            rr(-w/2,level-5,w,29,6,SEA,INK,4)
            path([(-w/2,level-5),(-w/2+9,level-23),(w/2-9,level-23),(w/2,level-5)],'#8bdace',INK,4)
            ln([(-w/2+21,level-14),(w/2-21,level-14)],'#55aeaa',3)
            for x in (-w/2+12,w/2-12):oval(x,level+9,3.8,3.8,'#d9f9ee')
def seating():
    stool(*A['left_seat'],-1);stool(*A['right_seat'],1);robot_step()
def island():
    # Open span at the front keeps the supports distinct. Cabinet legs sit outside both stools.
    shadow(540,1768,517,68,.10);shadow(540,1762,467,44,.12)
    for x in [90,990]:
        with local(x,0):
            shadow(0,1767,89,17,.22)
            rr(-53,1470,106,291,6,hor(-50,52,'#17243e','#34496a','#21314c'),INK,6)
            rr(-32,1511,64,204,5,'#13253d','#0d192d',4)
            rr(-24,1517,48,189,4,'#33486a')
            ln([(-30,1516),(-30,1713),(32,1713)],'#516686',3)
            rr(-58,1716,116,48,6,'#21324c',INK,6)
            rr(-62,1748,124,23,6,hor(-60,64,'#ac7930','#f4c769','#bd8635'),INK,5)
    rr(52,1432,976,77,11,vert(1430,1510,'#10192c','#263755','#344c6d'),INK,7)
    ln([(66,1490),(1014,1490)],'#627593',3)
    rr(63,1497,954,12,4,'#bf9047',INK,4)
    for x in (111,969):
        with local(x,0,0,1 if x==111 else -1,1):
            path([(31,1508),(99,1508),(68,1511,64,1576,31,1580)],'#1e2d4d',INK,5)
            ln([(38,1517),(73,1517),(52,1525,58,1540,38,1558)],'#435579',4)
    # Stone edge and top share one outline.
    def top(dy):
        return [(92,984+dy),(988,984+dy),(1013,984+dy,1016,997+dy,1019,1018+dy),(1061,1395+dy),
                (1064,1426+dy,1046,1440+dy,1018,1440+dy),(62,1440+dy),(31,1440+dy,15,1423+dy,19,1395+dy),(61,1018+dy),(64,994+dy,72,984+dy,92,984+dy)]
    path(top(35),vert(1000,1475,'#c4b197','#cbbfac','#dfd1bd'),INK,6)
    path(top(0),vert(980,1440,'#f3dfc5','#fff5df','#fdf7e9','#fffcf3'),INK,7)
    ln([(43,1450),(68,1459),(1017,1459),(1037,1451)],'#f5ebd7',4)
    # Warm quiet veining at the outer edges of the white quartz.
    for p in [[(52,1154),(93,1145),(115,1132),(146,1128)],[(35,1342),(124,1313),(150,1293),(222,1271)],[(160,1437),(190,1410),(238,1398),(277,1372)],[(1030,1166),(964,1183),(933,1206),(902,1204)],[(1052,1387),(980,1351),(941,1348),(911,1328)]]:
        ln(p,'#e9dcc8',2.7)
def utensil(x,y,rot,left=False):
    with local(x,y,rot,.805,.935):
        if left:ctx.translate(-6.7,0)
        # Local origin is the grip, prongs face the back edge.
        def shape(colour,edge):
            path([(-19,40),(-6,12),(-6,-25),(-24,-37,-24,-50,-22,-73),(-16,-73),(-16,-52),(-11,-52),(-10,-73),(-6,-73),(-6,-52),(-1,-52),(0,-73),(5,-73),(5,-52),(9,-52),(10,-73),(15,-73),(16,-44,18,-37,6,-25),(6,12),(-1,40),(-3,56,-24,56,-19,40)],colour,edge,3.6)
        with local(4,5):shape((.27,.14,.08,.13),None)
        shape(hor(-13,10,'#a8c3d3','#fafcfa','#90a9bb'),INK)
        ln([(-3,6),(-11,33)],'#ffffff',2.4)
def ram_module(count=4):
    with local(*A['ram'],17,.84,.945):
        # One green memory stick, four large chips and a notched gold contact edge.
        with local(-10,33):
            rr(-36,-91,80,202,6,(.18,.12,.08,.14))
            rr(-41,-98,78,201,5,'#13835e',INK,5)
            for y in range(-88,95,11):
                if -7<y<7:continue
                rr(-38,y,11,8,1,'#ffc347','#6b5429',1)
            for y in (-73,-27,19,65)[:count]:
                rr(-20,y-16,40,34,4,'#243348',INK,3)
                ln([(-14,y-10),(12,y-10)],'#536079',2.5)
            for y in [-82,-40,32,84]:
                oval(28,y,3,3,'#fbd572')
            rr(-40,-9,10,14,2,'#fff6dc',INK,1.8)
def short_grater():
    with local(*A['grater'],19,.78,.9):
        with local(4,6):rr(-37,33,78,147,10,(.16,.10,.03,.18))
        rr(-15,-46,30,98,12,'#18445a',INK,5)
        rr(-15,-12,30,15,3,'#d9a64a',INK,3)
        oval(0,-31,5.3,5.3,'#fff4d7',INK,2.2)
        rr(-37,32,74,144,8,hor(-39,38,'#839eac','#fcffff','#90a7b5'),INK,4.7)
        rr(-29,39,58,127,5,'#c5d5da','#698598',2.1)
        for j in range(6):
            for i in range(3 if j%2==0 else 2):
                x=(i-(1 if j%2==0 else .5))*17;y=52+20*j
                oval(x,y,5.6,4.6,'#506370')
                ln([(x-5,y+1),(x-4,y+6,x+4,y+6,x+5,y+1)],'#ffffff',2)
def left_fork():utensil(*A['fork_l'],48,True)
def right_fork():utensil(*A['fork_r'],-32)
def service_tools():
    ram_module();short_grater();left_fork();right_fork()
def folded_cloth():
    with local(*A['napkin'],-1,.88,.92):
        shadow(-31,5,50,12)
        path([(-77,-9),(-63,-50),(-6,-47),(5,7),(-75,9)],'#e0e7e8',INK,4)
        path([(-73,-39),(-7,-48),(-5,3),(-82,0)],'#fffefa',INK,3.7)
        ln([(-75,-13),(-10,-10),(-16,-41)],NAVY,4.3)
        ln([(-46,-37),(-7,-11)],'#b7c1ce',2)
def parked_tongs():
    # The tips stop inside the open strip between the gold pan and the turntable.
    with local(*A['tongs_rest']):
        for a,b,c in [(13,-75,27),(17,-72,43)]:
            dx=10
            pts=[(dx,0),(-9,a),(b,c)]
            ln([(x+3,y+4) for x,y in pts],(.18,.1,.04,.16),13)
            tube(pts,'#c7d7e1',8,INK,2.7)
            ln([(x,y-1) for x,y in pts],'#f4fcff',1.8)
            with local(b,c,-15 if c<30 else -22):
                rr(-15,-5.5,24,11,5,'#305d74',INK,2.8)
                ln([(-12,-3),(1,-3)],'#7ac3cd',2)
        oval(10,1,7,7,'#ffc252',INK,2.7)
        oval(10,1,2.1,2.1,INK)
def pan():
    with local(*A['pan']):
        shadow(0,6,73,11,.17)
        tube([(-58,-43),(-124,-77)],'#3c4a5d',15,INK,4)
        oval(-120,-75,3,3,'#f9ddad')
        path([(-72,-48),(-66,-10,-51,4,-21,5),(21,5),(51,3,66,-10,72,-48)],hor(-69,68,'#b76624','#f8c763','#ad5227'),INK,4.8)
        oval(0,-47,73,24,'#ffda80',INK,4.5)
        oval(0,-47,63,16,'#625048',INK,2.5)
        ln([(-52,-24),(-42,-15,-19,-12,0,-13)],'#ffda89',3.1)
def tongs_rest():
    with local(*A['tongs_rest']):
        shadow(6,7,23,9,.16)
        rr(-6,-15,32,23,9,'#95b9c9',INK,3)
        oval(10,-13,15,8,'#edf6f6',INK,3)
        oval(10,-14,8,3,'#97b6c8')
def season(inventory=3):
    with local(*A['season'],0,.852,1):
        shadow(2,4,27,9,.18)
        rr(-24,-62,48,65,10,hor(-22,24,'#8eb6bf','#fcfcf7','#bad9de'),INK,4)
        rr(-24,-79,48,27,6,hor(-21,22,'#aab7ca','#fefffd','#a2b3c0'),INK,4)
        oval(0,-77,23,8,'#f0f3f5',INK,3)
        for k in [-12,0,12]:oval(k,-77,2.8,2,'#535965')
        for x,y,a in [(-9,-16,-18),(9,-24,36),(-4,-39,70)][:inventory]:
            with local(x,y,a):rr(-4,-8,8,15,1,'#72899e',INK,1.6);ln([(-6,-9),(6,-9)],INK,3)
        ln([(-16,-42),(-16,-24)],'#ffffff',3.2)
def bowl():
    with local(*A['bowl'],0,.916,1):
        shadow(0,3,54,10,.18)
        path([(-63,-53),(-56,-10,-32,-1,-21,2),(21,2),(32,-1,56,-10,63,-53)],hor(-57,60,'#14737d','#61bfbc','#04717a'),INK,5)
        oval(0,-52,65,19,'#ecffff',INK,4)
        oval(0,-52,55,12,'#356d72')
        ln([(-38,-31),(-35,-25,-30,-20,-22,-17)],'#bffff7',3.5)
def candle():
    with local(*A['candle']):
        shadow(0,6,57,12,.18)
        brass=hor(-27,27,'#ad6323','#faca67','#fff0ad','#b77227')
        oval(0,-3,44,12,brass,DARK,4)
        path([(-30,-5),(-8,-11,-7,-37,-9,-64),(9,-64),(7,-36,8,-11,30,-5)],brass,DARK,4)
        oval(0,-47,14,9,brass,DARK,3.6)
        rr(-20,-87,40,28,9,brass,DARK,4)
        oval(0,-84,27,8,'#ffc460',DARK,3.3)
        rr(-13,-174,26,92,4,hor(-13,13,'#fff2c6','#fff9de','#e5b878'),DARK,3.8)
        path([(-13,-175),(0,-169,6,-179,13,-174),(13,-158),(8,-152,8,-145,4,-148),(0,-152,5,-168,-11,-165)],'#fff4d1',DARK,1.6)
        ln([(0,-174),(-1,-187)],DARK,3)
        g=cairo.RadialGradient(0,-201,1,0,-201,80);g.add_color_stop_rgba(0,1,.76,.14,.43);g.add_color_stop_rgba(1,1,.78,.26,0);oval(0,-201,81,81,g)
        path([(0,-181),(-28,-186,-5,-212,1,-224),(7,-208,27,-185,0,-181)],'#ffb72a','#884821',3)
        path([(0,-183),(-11,-185,-3,-199,2,-205),(1,-198,11,-186,0,-183)],'#fffcab')

def prep():
    pan();tongs_rest();season();bowl();candle()
def board(deg):
    x,y=C
    shadow(x+4,y+30,292,165,.16)
    oval(x,y+21,BOARD_R,BOARD_R*Q,'#824426',DARK,5)
    oval(x,y+15,BOARD_R+1,BOARD_R*Q,'#C77A3F',DARK,3.8)
    oval(x,y+9,BOARD_R,BOARD_R*Q,'#e1a15a')
    oval(x,y,BOARD_R,BOARD_R*Q,vert(y-170,y+150,'#ffe0a2','#f6c580','#dc9751'),DARK,5.6)
    with local(x,y,0,1,Q):
        ctx.rotate(radians(deg))
        ctx.arc(0,0,277,0,2*pi);ctx.clip()
        for i,k in enumerate((-235,-164,-94,-24,42,104,181,244)):
            ln([(-290,k),(290,k)],(.42,.17,.04,.16),2.8)
            ln([(-290,k+4),(290,k+4)],(1,.95,.72,.3),2)
            for s in (-1,1):
                yy=k+31-14*s
                ln([(-275,yy),(-167,yy+9*s,-115,yy-s*14,40,yy),(120,yy+3,185,yy-7*s,290,yy-3)],(.5,.2,.04,.11),2.6)
        oval(0,0,270,270,None,'#ad632e',3.3)
        oval(0,0,266,266,None,'#ffdea2',2.4)
        oval(0,-270,11,11,'#aa642b','#714022',2)
        oval(0,-270,6,6,'#ffe093')
    oval(x,y,16,9,'#b67c39',DARK,2.4)
    oval(x,y-2,12,6,'#f8da87')
    with local(x,y-2,0,1,Q):
        ctx.rotate(radians(deg))
        ln([(-7,0),(7,0)],'#885129',3)
def platepos(deg,sign):
    return C[0]+sign*ORBIT*cos(radians(deg)),C[1]+sign*ORBIT*Q*sin(radians(deg))
def plate(x,y):
    with local(x,y):
        shadow(2,12,110,61,.19)
        oval(0,7,103,58,vert(-6,64,'#bfc4c3','#ebe7d8','#a8aba7'),INK,4)
        oval(0,0,106,58.48,'#fffef7',INK,4)
        oval(0,0,96,52.4,None,'#2a5061',2.7)
        oval(0,0,91,49.5,None,'#e9b766',1.8)
        oval(0,0,78,42.5,vert(-45,29,'#c7c9be','#f5eee1','#FFFDF7'),'#ccc4ae',2.1)
def pasta(deg):
    # All garnish and the spirals use the same local food plane.
    with local(0,-7,0,1,.59):
        ctx.rotate(radians(deg))
        oval(1,1,77,68,'#b6471c','#8c381c',3)
        for i,(rx,ry,cx,cy,angle) in enumerate([(62,59,3,0,30),(70,37,2,9,-29),(68,36,1,-1,62),(61,56,-8,-7,94),(62,29,-1,-10,28),(51,31,9,-9,-38),(43,38,-8,2,30),(52,14,-4,10,40),(35,25,11,0,66),(18,24,0,-12,6)]):
            with local(cx,cy,angle):
                a=i*.83
                pts=[(rx*cos(a+j*.135),ry*sin(a+j*.135)) for j in range(38)]
                tube(pts,'#ffd44b' if i%2 else '#ffbf18',9,'#b65c15',2.7)
                ln([(x-1,y-2) for x,y in pts[4:30]],'#ffe48b',2.7)
        for x,y in [(38,36),(-42,-16),(-20,33)]:
            oval(x,y,10,8,'#da4621','#963513',1.6);oval(x-3,y-2,4,2,'#ff977a')
        for a,b in [(40,'#39a64c'),(-58,'#50b854')]:
            with local(4,-11,a):
                path([(0,3),(-22,-7,-13,-32,7,-46),(24,-28,25,-7,0,3)],b,'#174922',3)
                ln([(0,1),(4,-28)],'#154b2d',2.9)
def cable(deg,seasoned=True,parts=3,plug=True):
    with local(0,-5,0,1,.58):
        ctx.rotate(radians(deg))
        oval(0,1,75,68,'#7c1d16')
        for i,(rx,ry,cx,cy,a) in enumerate([(70,59,-2,3,5),(65,42,-5,-11,-17),(61,37,8,7,40),(57,37,-9,2,64),(48,23,-3,6,23),(34,22,10,-10,-20)]):
            with local(cx,cy,a):
                pts=[(rx*cos(j*.142),ry*sin(j*.142)) for j in range(42)]
                tube(pts,'#f3382a',14,'#611b21',3.1)
                ln([(x,y-3) for x,y in pts[5:34]],'#ff8371',2.8)
        if not plug:return
        tube([(17,7),(41,19,58,-16,82,0)],'#ef332d',15,'#47151c',3)
        rr(74,-12,19,26,4,'#323d49',INK,3)
        rr(85,-20,26,42,4,'#303a4d',INK,3.8)
        rr(111,-15,16,31,1,'#c8d6dd',INK,3.5)
        for y in [-7,6]:rr(117,y-3,6,6,1,'#1b2433')
        ln([(92,-12),(100,-12)],'#97a6ae',2.6)
        if not seasoned:return
        for x,y,a in [(-35,-29,-38),(19,35,62)][:parts]:
            with local(x,y,a):
                rr(-6,-9,12,27,1,'#b4cad1',INK,3)
                for k in range(3):ln([(-8,1+6*k),(7,-4+6*k)],'#233348',2.4)
                rr(-12,-19,24,12,3,'#cfdee5',INK,3)
        if parts<3:return
        with local(6,-16,21):
            for j in (-1,1):
                for v in [-10,0,10]:ln([(v,14*j),(v,21*j)],'#1d2534',6);ln([(v,14*j),(v,20*j)],'#f7cc63',2.3)
            rr(-20,-14,40,28,3,'#202537',INK,2.4)
            oval(-12,-7,2.8,2.8,'#7dcdd3')
def dishes(deg=0,mode='empty'):
    board(deg)
    for which in [-1,1]:
        x,y=platepos(deg,which);plate(x,y)
        with local(x,y):
            if mode=='marked':
                oval(0,-1,68,35,GOLD if which==-1 else '#cb3e2d',INK,3.5)
                text('P1' if which==-1 else 'P2',0,-2,39,INK if which==-1 else '#ffffff')
            elif mode=='meal':
                (pasta if which==-1 else cable)(deg)
def rail(label="HIS DINNER",pop=1):
    # Separate screen-space overlay. Keep the current dinner label through the tray rotation.
    y=289
    rr(64,222,892,135,40,'#ffffff',INK,7)
    rr(79,y-37,187,74,37,NAVY)
    with local(111,y+1,sx=.57):
        path([(-34,34),(-34,-4),(-34,-46,34,-46,34,-4),(34,34)],'#ffffff')
        oval(0,-2,20,18,'#ffdebe')
    text('HOODYZ',191,y,30,'#ffffff',maxw=116)
    text('ME + MY AI',451,y,65,NAVY,maxw=342)
    with local(790,y,0,pop):
        rr(-150,-43,301,86,42,GOLD,INK,6)
        text(label,0,0,53,INK,maxw=239)
