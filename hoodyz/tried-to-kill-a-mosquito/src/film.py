"""HOODYZ • MY AI TRIED TO KILL A MOSQUITO • Episode V3.
Procedurally staged from a shared front elevation. Render with /usr/bin/python3.
"""
import cairo, os, sys, math as m, random, argparse, subprocess as sp, hashlib
from pathlib import Path
from math import sin,cos,pi,radians as rad,atan2,hypot,sqrt
import Mosquito_Timing as T
import lettering
RAIL=True
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'perfect-date'/'characters'))
import myai as AI, kit as K
W,H=1080,1920
ink='12152C';nav='1A2A4C';cold='101633';white='FFFFFF';cream='FFF2D7';skin='FFDCB9';hair='402219';blue='32C0FF'
gold='FFCC35';teal='46BDB6';red='FF242F';light='E5F5FF'
C=None
FRAME=0
HANDLOG=[]
ARMLOG=[]
HOODY_REACH=248
AI_REACH=136*T.S+2
def note_hand(who,kind):
 HANDLOG.append((FRAME,who,kind))
def note_arm(who,sh,hd,maxlen):
 ARMLOG.append((FRAME,who,hypot(hd[0]-sh[0],hd[1]-sh[1]),maxlen,sh,hd))
def col(c,a=1):C.set_source_rgba(*K.hx(c),a)
def finish(c=None,w=0,st=ink,a=1):
 if c:
  col(c,a)
  if w:C.fill_preserve()
  else:C.fill()
 if w:col(st,a);C.set_line_width(w);C.stroke()
def el(x,y,rx,ry,c,w=0,st=ink,a=1):
 K.ell(C,x,y,rx,ry);finish(c,w,st,a)
def rr(x,y,w,h,r,c,b=0,st=ink,a=1):
 K.rr(C,x,y,w,h,min(r,w/2,h/2));finish(c,b,st,a)
def rect(x,y,w,h,c,a=1):C.rectangle(x,y,w,h);finish(c,a=a)
def line(pts,w,c=ink,a=1):
 C.move_to(*pts[0])
 for p in pts[1:]:C.line_to(*p)
 finish(None,w,c,a)
def poly(pts,c,w=0,st=ink,a=1):
 C.move_to(*pts[0])
 for p in pts[1:]:C.line_to(*p)
 C.close_path();finish(c,w,st,a)
def path(p,c=None,w=0,st=ink,a=1):
 C.move_to(*p[0])
 for t in p[1:]:
  if len(t)==2:C.line_to(*t)
  else:C.curve_to(*t)
 if c:C.close_path()
 finish(c,w,st,a)
def arc(x,y,r,s,e,w,c):
 C.new_sub_path();C.arc(x,y,r,s,e);finish(None,w,c)
def shadow(x,y,rx,ry,alpha=.16):el(x,y,rx,ry,'0B163B',a=alpha)
def grad(x,y,w,h,c1,c2):
 g=cairo.LinearGradient(x,y,x,y+h);g.add_color_stop_rgb(0,*K.hx(c1));g.add_color_stop_rgb(1,*K.hx(c2));C.rectangle(x,y,w,h);C.set_source(g);C.fill()
def put(x,y,angle=0,s=1,t=None):
 C.save();C.translate(x,y);C.rotate(rad(angle));C.scale(s,s if t==None else t)
def pop():C.restore()
def mix(x,y,t):return x+(y-x)*t
def clamp(t):return min(1,max(0,t))
def ease(t):t=clamp(t);return t*t*(3-2*t)
def E(f,start,end):return ease((f-start)/(end-start))
def V(f,*keys):return T.interp(f,keys)
def F(f,*keys):return V(f,*keys)[0]
def pulse(f,a,b,d):return E(f,a,b)*(1-E(f,b,d))
def star(x,y,r,c):
 pts=[(x+r*(.29 if i%2 else .72)*cos(i*pi/4),y+r*(.29 if i%2 else 1)*sin(i*pi/4)) for i in range(8)]
 poly(pts,c)
def rod(p,q,w,c,b=5):
 line([p,q],w+2*b,ink);line([p,q],w,c)

# Set. All movement is anchored in world space.
def night(f):
 lit=1-E(f,258,261)
 grad(-300,-300,1780,2030,'536998','B3CDE9')
 rect(-300,0,1800,1594,'FFC77A',.28*lit)
 # Inset baseboard, floor and rug
 rr(-230,1487,1570,89,6,'657EA9',7,'35466F')
 rect(-300,1572,1850,820,'4B557D')
 for i in range(7):
  y=1571+i*113
  line([(-300,y),(1500,y)],5,'374168')
  for j in range(4):
   x=575*j-355+(i%2)*268;line([(x,y),(x-28,y+110)],5,'374168')
 el(476,1774,623,164,'232F52',7,'233154')
 el(476,1764,620,157,'5177A3',7,'253857')
 el(476,1764,578,134,None,6,'9BB9D9')
 el(476,1764,546,120,None,4,'385984')
 shadow(445,1658,492,77,.26)
 # Window. Cool empty sky and pale moon. The lower wall is kept clear for the insect.
 put(521,13)
 rr(5,14,511,558,23,'172550',a=.26)
 rr(0,0,508,549,20,'CEDFEF',8,'243458')
 C.save();K.rr(C,21,21,466,508,8);C.clip()
 grad(0,0,510,550,'192858','678AD4')
 for xx,yy,z in [(85,76,6),(290,115,7),(138,144,11),(194,243,5),(354,223,12),(300,348,8),(74,359,9),(331,60,8),(376,370,7),(39,246,7),(182,47,5),(147,272,4),(239,367,6)]:
  star(xx,yy,z,'E4FAFF')
 C.save();C.new_sub_path();C.arc(147,260,70,0,pi*2);C.new_sub_path();C.arc(175,235,66,0,pi*2)
 C.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);C.clip();el(147,260,70,70,'FFF0BB');C.restore()
 for k in (0,1):
  for j in range(9):
   xx=j*64-12+29*k;yy=392+((j*79+k*15)%91)+42*k
   rect(xx,yy,75,200,['3B5799','243B70'][k])
   for iy in range(5):
    for ix in range(3):
     if (j*5+ix+iy*7+k*9)%5==0:rr(xx+10+15*ix,yy+11+iy*20,7,11,1,'A5C9ED')
 C.restore()
 rr(21,21,466,508,9,None,6,'243458')
 rr(233,20,19,510,4,'D3E5F2',5,'243458')
 rr(-20,533,544,28,8,'D4E5F0',7,'293963')
 # Curtain drawn back on the far side.
 path([(334,-55),(515,-55),(515,589),(470,595,463,613,431,600),(414,592,398,614,373,600),(381,509,429,400,437,321),(387,267,348,118,334,-55)],'3B5089',7,'23365F')
 path([(436,317),(412,194,399,98,405,5)],None,7,'253966')
 path([(473,314),(480,222,472,130,463,18)],None,6,'647ABD')
 path([(455,337),(459,424,422,485,412,578)],None,6,'253966')
 rr(425,310,107,38,12,'7EA7DF',7,'253966')
 pop()
 # A single crooked wall print. The second blow disturbs it.
 swing=F(f,(0,0),(226,0),(231,3),(240,-3),(257,0),(263,-6),(275,-3),(281,-3),(286,-28),(296,-13),(307,-23),(318,-18),(330,-21))
 put(222,207+52*E(f,282,289),swing)
 rr(-124,14,270,298,11,'233263',a=.25)
 rr(-135,0,270,296,11,'323F66',8,'213050')
 rr(-118,17,236,262,6,'9FB1D0',3,'213050')
 rr(-100,35,200,226,2,'334F85')
 for a,b,r in [(-70,80,11),(72,159,8),(50,61,6),(-58,222,4),(14,225,10)]:star(a,b,r,'D4DFEE')
 put(1,148,-21)
 el(0,0,61,61,'80AEDE',6,'233867')
 path([(-63,6),(-155,-34,141,-31,65,6)],None,8,'B1D7EF')
 path([(-68,-11),(-175,28,152,34,72,-10)],None,12,'DDEEFF')
 pop();pop()
 # The one light going out changes the room, not the cast silhouettes.
 blackout=E(f,258,261)
 rect(-310,-340,1800,2380,'0A173E',.28*blackout)
 # Rim of cold window light after the bulb blows
 if blackout:
  poly([(522,574),(930,574),(502,1571),(-80,1571)],'89B4FA',a=.12*blackout)
 # Bed headboard, outer post and nightstand.
 rr(-127,815,582,725,51,'825446',10)
 rr(-114,830,548,49,22,'CC8657',8)
 rr(-78,896,495,540,27,'A6684D',8)
 rr(5,739,68,837,25,'BD7D56',9)
 rr(-2,790,80,28,12,'E4A46C',7)
 el(39,752,42,45,'D9965D',8);el(26,737,14,10,'FFBE7D')
 rr(768,1332,397,308,16,'936152',9)
 rr(777,1342,334,224,10,'AF7456',7)
 rr(795,1387,272,135,13,'D99667',7)
 rr(809,1398,243,12,6,'F3B67F')
 el(924,1458,25,19,'8E5947',6);el(924,1454,18,14,'FDC27C')
 rr(742,1311,407,58,14,'DF9762',8)
 rr(761,1322,354,11,5,'FEC089')
 # Raised platform belongs to the wall and remains stable through the break.
 poly([(572,1276),(778,1276),(778,1418)],'684748',7)
 rr(555,1259,229,53,8,'B17359',7)
 rr(526,1246,303,40,9,'C0835B',8)
 line([(539,1257),(812,1257)],6,'EEB376')
 shadow(681,1246,107,14,.32)
 if lit:
  poly([(890,1128),(573,610),(1250,610)],'FFEF9D',a=.105*lit)
  el(879,1190,193,137,'FFDC89',a=.13*lit)
def lamp(f,front=False):
 k=E(f,258,263);j=F(f,(0,0),(258,0),(262,1),(266,.72),(270,.88),(275,.82),(279,.86),(284,.82))
 if not front:
  shadow(912,1315,113,15)
  rr(862,1289,137,28,11,'6080AD',8)
  rr(885,1273,88,23,10,'AEC3D9',7)
  p=(929,1273);q=(927+65*k,1216+21*k);z=(884-10*k,1176+79*k)
  rod(p,q,24,'9FBCDF');rod(q,z,20,'9FBCDF')
  el(*q,22,22,'7191BE',6);el(*q,6,6,'CDDEF2')
  el(*z,30,39,'FFF3BD' if f<259 else 'D0DBEF',7)
  return
 put(904+25*k+8*E(f,261,273),1198+44*k+23*E(f,261,273),j*38)
 if k>.4:
  path([(-111,-56),(-59,-84),(-21,-47),(17,-78),(68,-60),(108,35),(54,50),(20,28),(-42,59),(-105,27)],'B06D52',8)
  path([(-105,27),(-39,21,9,21,20,28),(57,14),(108,35),(46,60),(20,35),(-37,61)],'FFC991',5)
  line([(-58,-69),(-14,-16),(-39,21)],5,'844B42')
  line([(16,-61),(46,-21),(58,-31)],5,'844B42')
 else:
  path([(-67,-105),(-26,-116,24,-116,67,-105),(111,0),(69,29,-67,29,-111,0)],'F9B652',8)
  el(0,0,110,19,'FFE3A0',7)
  line([(-47,-92),(-73,-21)],7,'FFDE8E')
  line([(48,-92),(74,-21)],6,'DA8146')
 pop()
def breakfall(f):
 if f<282:return 0
 if f<=294:return ((f-282)/12)**2
 return 1+.20*sin((f-294)*.61)*m.exp(-.17*(f-294))*(1-E(f,307,314))
def bed(f,front=False):
 k=breakfall(f);dy=21*k
 if not front:
  # Lower mattress with a clean ivory piping stripe
  put(-65,1258-14*k,16.9*k)
  rr(-200,0,996,220,63,'7FA8C2',10)
  rr(-211,21,1009,170,59,'C6E6EB',9)
  path([(-160,67),(159,70,526,92,790,59)],None,7,'91B9CF')
  pop()
  return
 # Footboard drops once. The short right leg rotates about the break.
 put(-31,1426-12*k,17.4*k)
 rr(-128,10,779,136,18,'9B6454',9)
 put(82,147,-17.4*k)
 rr(-38,-29,82,129,20,'A46B50',8);rr(-29,64,64,30,10,'D99360',6)
 pop()
 rr(-130,0,767,58,10,'CE8558',9);line([(12,12),(620,12)],6,'F2AD6F')
 pop()
 # The snapped corner skids out, catches, bounces and comes to rest.
 u=F(f,(281,0),(287,.23),(295,1),(299,.91),(303,1))
 put(672+117*u,1339+330*u,71*u)
 poly([(-38,-54),(-15,-27),(0,-84),(15,-31),(37,-49),(42,246),(-31,246)],'B4764D',9)
 line([(-16,-7),(-14,224)],7,'DA9664');rr(-38,217,89,48,13,'D39260',8)
 el(13,60,12,12,'748399',6)
 pop()
 if f<282:
  rr(590,1261,160,119,23,'D99059',9);rr(597,1264,148,21,10,'F1B67F')
 else:
  put(670-55*k,1300+199*k,9*k)
  poly([(-70,-12),(-44,8),(-34,-8),(-11,24),(12,-24),(36,-9),(58,-38),(56,18),(-53,59)],'F2AC64',8)
  pop()
  for a,b,u,v,g in [(-49,-24,-8,-18,1.50),(47,-17,9,-14,1.28),(11,-41,6,-23,1.52),(-45,-26,-13,-10,1.34)]:
   t=max(0,f-282);x=705+a+u*min(28,t);y=1308+b+v*t+g*t*t
   if y>1775:y=1775+abs(u)*.6
   if t>28:y=1775+abs(u)*.6
   put(x,y,min(30,t)*u)
   poly([(-18,-10),(21,-5),(35,10),(0,5),(-12,10)],'E7A463',5);pop()
 # Duvet is anchored to the tilting bed. Only the upper hem moves with the sleeper.
 put(-45,1153+dy,14.4*k)
 path([(-85,19),(45,-45,212,7,336,-7),(475,-23,572,-30,622,28),(669,102,625,243,665,320),(615,376,544,345,475,372),(314,431,83,345,-90,403)],'367699',9)
 path([(13,94),(240,57,478,116,615,52),(690,205,565,243,600,350),(479,361,437,316,313,361),(192,391,76,320,-38,356)],'489DB0',7,'225679')
 path([(36,262),(171,215,397,313,581,248)],None,16,'71BCC4')
 path([(38,287),(186,242,391,338,580,273)],None,5,'72BCC2')
 for x,y in [(124,158),(324,213),(483,140)]:
  star(x,y,18,'84CAD2')
 top=14*pulse(f,83,90,98)
 lip=pulse(f,285,294,304)
 # The soft front hem flies up, briefly catching the sleeper just below his eyes.
 put(0,-2*lip,0,1,1+.1*lip)
 path([(-120,26),(-39,-38,171,-19,275,-26),(386,-40,430,-39+top,523,-24+top),(632,-14,643,15,608,67),(532,107,468,68,360,87),(215,113,100,66,-98,114)],'87D5DA',9)
 path([(-14,20),(164,-24,351,7,509,2+top)],None,10,'B2EEEE')
 path([(124,99),(113,120,113,139,112,149)],None,6,'296A87')
 path([(505,93),(474,120,466,157,478,183)],None,6,'296A87')
 pop();pop()
# The same front head and the same face-space crop at the seam.
def life(f):
 # Shared idle breath. Close-up stays locked for the loop. Named hold stays one drawing.
 if f<36 or f>=465 or 425<=f<=432:return 0.0
 amp=1.0 if T.shot(f)[3]=='W' else .74
 return amp*(.5+.5*sin((f+11)*2*pi/90))
def carry(f):
 # Paddle rides Hoody's breath after the shared grip. Shared grip, swing and contact stay locked.
 if f<298 or 433<=f<=437:return 0.0
 # Ease the lift in after the robot lets go so F298 does not snap.
 k=E(f,297,302) if f<302 else 1.0
 return -11*life(f)*k
def lids(f):
 # Idle blinks sit off the Get it. mouth window F042-F058.
 return F(f,(0,1),(8,1),(11,0),(59,0),(61,1),(64,0),(81,0),(92,1),(131,1),(135,0),(225,0),(228,1),(232,0),
 (256,0),(259,1),(263,0),(286,0),(289,1),(292,0),(298,0),(301,.45),(304,0),(317,0),(319,1),(322,0),(330,0),(333,1),(336,0),
 (370,0),(372,1),(375,0),(431,0),(434,1),(438,1),(443,0),(453,0),(458,1))
def manpose(f):
 x,y,a=V(f,(0,280,920,0),(35,280,920,0),(47,281,919,0),(54,280,920,0),(116,280,920,0),
 (120,287,930,-4),(123,264,939,-8),(128,210,904,-20),(138,244,928,-6),(152,244,915,-4),(165,242,914,-3),
 (182,232,931,-7),(194,248,927,-4),(205,262,950,-8),(219,276,959,-4),(227,256,980,-2),(233,224,962,-9),
 (248,228,953,-4),(258,210,966,-5),(263,200,966,-7),(279,208,944,-5),(282,238,915,-3),
 (286,240,878,-7),(290,246,983,4),(294,252,1021,7),(297,249,1014,8),(302,248,889,-4),(308,244,913,-4),(316,244,913,-4),
 (327,252,922,4),(337,246,917,1),(346,243,907,-4),(365,248,901,-4),(380,251,904,-3),
 (389,243,907,-4),(396,238,914,-7),(401,242,899,-6),
 (406,236,885,-12),(411,236,885,-12),(414,250,900,16),(418,256,910,24),(422,256,910,24),(425,256,910,18),(432,256,910,18),
 (435,268,901,5),(437,269,902,6),(441,257,895,3),(450,263,903,1),(457,276,916,-1),(464,280,920,0),(479,280,920,0))
 return x,y+T.DROP*breakfall(f)-11*life(f),a
def look(f):
 # The short vertical eye movement on the escape must be readable without sound.
 return V(f,(0,0,0),(9,0,0),(16,0,13),(37,0,13),(42,13,1),(58,14,0),(64,4,12),(86,0,13),
 (120,0,7),(132,15,4),(152,14,2),(177,12,0),(190,11,-14),(203,8,-14),(210,-8,12),(217,-8,12),(225,10,-10),(229,15,-6),(235,16,2),(258,14,5),
 (261,16,9),(266,13,3),(276,12,12),(282,15,-4),(286,14,6),(292,16,-1),(298,16,-1),(305,14,11),(315,13,5),(325,10,14),(332,10,14),(340,12,-11),(350,12,-7),
 (354,12,-7),(359,10,14),(367,10,14),(372,15,-3),(390,13,-5),(400,14,-3),(406,9,-18),(411,9,-18),(414,17,0),(432,17,0),(435,13,-7),
 (447,14,-3),(457,11,0),(464,0,0))
def headpose(f):
 x,y,r=manpose(f)
 quash=F(f,(0,0),(9,-.08),(13,0),(118,0),(121,.11),(125,0),(129,-.05),(138,0),(225,0),
 (228,.12),(236,0),(282,0),(289,-.10),(294,.09),(297,.085),(302,-.063),(308,0),(434,0),(436,.045),(442,0))
 return x,y,r,1.18*(1+quash*.58),1.18*(1-quash)
def cheek(f):
 # Cheek belongs to the squashed, tilted face, in the coordinates of the expression.
 x,y,r,s,t=headpose(f)
 a=rad(r)
 return x+52*s*cos(a)-59*t*sin(a), y+52*s*sin(a)+59*t*cos(a)
def imprint(f):
 if not 120<=f<465:return
 alpha=F(f,(120,0),(124,1),(150,1),(166,.82),(346,.88),(364,1),(432,1),(444,.55),(455,0))
 if alpha<=0:return
 put(52,59,-71,.92)
 C.push_group()
 c='E23A48'
 el(0,2,24,27,c)
 for x,y,dx in [(-21,-37,-5),(-8,-47,-3),(7,-52,2),(21,-43,6)]:
  line([(x*.67,-13),(x+dx,y)],9,c)
 line([(15,9),(28,5),(35,-10)],11,c)
 C.pop_group_to_source()
 C.paint_with_alpha(alpha)
 pop()
def head(f):
 put(*headpose(f))
 # Hoody's clean face uses the shared hair tufts without the historic era overlays.
 for bx,by,br in K.BLOBS:el(bx,by,br+4,br+4,ink)
 for q in (-1,1):el(q*104,18,18,24,skin,7)
 rr(-100,-72,200,178,84,skin,8)
 for bx,by,br in K.BLOBS:el(bx,by,br,br,hair)
 for bx,by,br in [(-72,-66,30),(-30,-80,31),(18,-84,30),(62,-66,28)]:el(bx,by,br,br,hair)
 gx,gy=look(f)
 shut=lids(f)
 imprint(f)
 # Keep the bridge on-model, including between the landing and the wake-up.
 nose_scale=F(f,(0,1),(110,1),(115,.51),(457,.51),(465,1))
 if nose_scale:
  n=pulse(f,0,4,9) if f<10 else 0
  put(0,39+19*nose_scale+4*n,0,(1.0+.12*n)*nose_scale,(1-.16*n)*nose_scale)
  path([(-15,-4),(-14,-18,12,-18,15,-3),(22,9,-14,14,-16,3)],'FFBF95',3.3,'A74E36')
  path([(-8,1),(-6,3,-4,4,-1,4)],None,2.4,'AC543D')
  pop()
 tired=F(f,(0,0),(136,0),(140,.50),(144,.50),(151,.96),(169,.75),(177,0),(306,0),(321,.65),(331,.65),(338,0),(346,.12),(361,.78),
 (386,.8),(396,.56),(400,.55),(406,0),(411,0),(418,.8),(425,.7),(432,.7),(436,0),(442,.68),(455,.81),(458,0))
 arch=F(f,(0,.02),(8,.02),(10,1),(20,.52),(28,.52),(36,.8),(67,.72),(92,0),(124,0),(136,.9),
 (151,.15),(177,.8),(221,1),(231,.5),(272,.94),(294,1),(301,.9),(321,.2),(339,.9),(359,.22),
 (390,.25),(400,.44),(406,1),(411,1),(418,.03),(432,.03),(435,.2),(455,.12),(462,0))
 narrow=.67*E(f,145,151)*(1-E(f,161,171))+E(f,355,377)*(1-E(f,400,406))+E(f,414,418)*(1-E(f,433,435))
 for q in (-1,1):
  xx=q*42
  s=shut
  if q<0 and 132<=f<=148:s=1-E(f,143,147)
  if q>0 and f<9:s-=.22*pulse(f,0,4,8)
  # Pupils converge on the nose and release independently on the close-up.
  cross=F(f,(0,0),(10,0),(16,17),(36,17),(42,0),(63,0),(68,11),(87,11),(94,0))
  dy=gy*(1-s)
  if s>.91:
   path([(xx-23,11),(xx-12,20,xx+9,21,xx+23,11)],None,7)
  else:
   ey=9+4*tired-(7 if f<115 or f>=465 else 0);hh=34*(1-s*.93)*(1-.32*tired)
   C.save()
   K.ell(C,xx,ey,30,hh);C.clip()
   rect(xx-33,ey-39,66,79,white)
   px=xx+gx-q*cross
   py=ey+dy
   el(px,py,10+2*tired,12+2*tired,ink)
   C.restore()
   el(xx,ey,30,hh,None,5.5)
   if tired>.02:
    yp=ey-hh+(hh*.83)*tired
    rr(xx-34,ey-hh-4,68,yp-ey+hh+5,1,skin)
    line([(xx-28,yp),(xx+28,yp)],6.5)
  b0=-24-arch*16-7*(q==1)*pulse(f,20,28,40)
  if f>=342 and f<=398 and q==1:b0-=8*pulse(f,342,360,394)
  if q<0:b0-=10*E(f,414,418)*(1-E(f,432,435))
  if s<.92 or (115<f<450):
   path([(q*70,b0-7*narrow),(q*59,b0-17*arch-4*narrow,q*31,b0-15*arch+5*narrow,q*20,b0+9*narrow)],None,7.6)
 if f<9:
  a=pulse(f,0,5,9)
  path([(-15,79),(-7,84-6*a,7,84-6*a,15,79-2*a)],None,5)
 elif 90<=f<120:
  trust=E(f,90,104)
  path([(-17-6*trust,79-6*trust),(-8,84+4*trust,8,84+4*trust,17+6*trust,79-6*trust)],None,5)
 elif f>=458:
  path([(-15,79),(-7,84,7,84,15,79)],None,5)
 elif f in range(42,59):
  op=F(f,(42,0),(45,7),(46,10),(48,2),(49,0),(53,8),(56,3),(58,0))
  el(1,83,11+op*.32,2+op*.75,'7E2631',5)
 elif 303<=f<319:
  a=pulse(f,303,311,319)
  el(8*a,69,8+3*a,5+5*a,'842B38',5)
 elif (9<=f<40) or (123<=f<142) or (177<=f<225) or (234<=f<295) or (298<=f<=302) or (335<=f<352):
  el(0,82 if f<40 else 75,11,8 if f<40 else 13,'812435',5)
 elif 120<=f<=122 or 226<=f<=233 or 295<=f<=297 or 435<=f<=437:
  rr(-22,58,44,21,8,white,5);line([(-19,68),(17,68)],3)
 elif 60<=f<91:
  path([(-18,78),(-7,86,8,86,18,78)],None,5)
 else:
  amt=F(f,(0,0),(151,0),(161,6),(188,6),(216,0),(360,0),(397,1),(420,0),(433,0),(440,4),(457,1))
  path([(-18,70),(-9,69-amt,10,69-amt,19,70)],None,6)
 pop()
def torso(f):
 x,y,r=manpose(f)
 # A compressed seated hoodie with a high dark collar and two visible white cords.
 k=1+.028*life(f)
 # Scale from the hem so the seat line stays still while the chest breathes.
 put(x,y+143+235*(1-k),r*.16,1,k)
 rr(-113,-22,226,257,61,nav,9)
 path([(-111,47),(-140,23,-134,-40,-87,-63),(-46,-87,61,-89,101,-51),(141,-22,128,24,102,43),(30,17,-49,14,-111,47)],'233961',9)
 el(0,-12,93,42,'0A152F',8)
 for q in (-1,1):
  a=q*31
  line([(a,15),(a+q*3,84)],15,ink)
  line([(a,15),(a+q*3,84)],9,white)
  rr(a+q*3-5,78,10,18,3,'B1C4E1',2)
 pop()
def bones(p,q,u,v,bend):
 dx=q[0]-p[0];dy=q[1]-p[1];r=max(hypot(dx,dy),.1)
 d=min(u+v-.01,max(abs(u-v)+.01,r));nx,ny=dx/r,dy/r
 a=(d*d+u*u-v*v)/(2*d);h=sqrt(max(0,u*u-a*a))*bend
 return p[0]+nx*a-ny*h,p[1]+ny*a+nx*h
def outward_bend(p,q,bodyx):
 e1=bones(p,q,108,109,1);e2=bones(p,q,108,109,-1)
 return 1 if abs(e1[0]-bodyx)>=abs(e2[0]-bodyx) else -1
def sleeve(p,q,bend=None,bodyx=None):
 if bend is None:bend=outward_bend(p,q,p[0] if bodyx is None else bodyx)
 a=atan2(q[1]-p[1],q[0]-p[0]);wrist=(q[0]-19*cos(a),q[1]-19*sin(a))
 elbow=bones(p,wrist,107,105,bend);u=atan2(wrist[1]-elbow[1],wrist[0]-elbow[0])
 wrist=(q[0]-14*cos(u),q[1]-14*sin(u))
 elbow=bones(p,wrist,108,109,bend)
 u=atan2(q[1]-elbow[1],q[0]-elbow[0])
 pts=[p,elbow,wrist]
 line(pts,64,ink);line(pts,49,nav)
 put(*q,m.degrees(u))
 rr(-56,-30,42,60,10,'293D69',7)
 line([(-44,-19),(-44,19)],4,'455A86')
 pop()
 note_arm('hoody',p,q,HOODY_REACH)
 return m.degrees(u),elbow
def fist(x,y,d,sc=1):
 note_hand('hoody','fist')
 put(x,y,d,sc)
 rr(-22,-18,40,36,13,skin,6)
 for yy in (-7,1,9):
  line([(8,yy),(18,yy)],3.2)
 put(-3,16,18)
 rr(-4,-5,22,10,5,skin,5)
 pop();pop()
def open_palm(x,y,d,sc=1):
 note_hand('hoody','open')
 put(x,y,d,sc)
 for i,yy in enumerate((-14,-5,5,14)):
  rr(6,yy-4,22-abs(i-1.5)*3,8,4,skin,5)
 rr(-16,-18,32,36,12,skin,6)
 put(-2,18,20)
 rr(-3,-5,20,10,5,skin,5)
 pop();pop()
def grip(x,y,d,f,strength=1):
 # Fist around the shaft: knuckles on the far side, thumb across the near side.
 note_hand('hoody','grip')
 k=pulse(f,351,358,368) if strength>=.5 else 0
 put(x,y,d,1+.11*k,1-.10*k)
 rr(-24,-20,46,40,14,skin,6)
 for yy in (-8,1,10):
  line([(10,yy),(20,yy)],3.2)
 path([(-8,-16),(-28,-28,-34,-8,-22,4),(-8,8,6,2,8,-8)],skin,5)
 pop()
def wrap(x,y,d,f,strength=1):
 if strength<.5:open_palm(x,y,d)
 else:grip(x,y,d,f,strength)
def hoodyhand(f):
 if f>=292:
  x,y=T.tail(f)
  return (x,y+carry(f))
 # Keys stay outside the shoulder fold. A runtime clamp used to pop the huddle hand.
 return V(f,(0,373,1179),(34,373,1179),(36,402,1162),(37,435,1122),(38,441,1071),(40,434,1039),(45,422,1014),(55,422,1014),
 (58,434,1054),(59,442,1096),(60,425,1144),(61,403,1166),(63,386,1175),(118,386,1176),(120,396,1179),(123,419,1142),
 (126,415,1118),(139,395,1143),(144,389,1147),(168,355,1168),(184,352,1172),(195,346,1178),(199,350,1188),(205,392,1185),
 (211,398,1188),(218,406,1196),(224,392,1212),(227,386,1220),(229,378,1216),(240,379,1170),(249,368,1182),(258,368,1192),
 (278,357,1170),(282,335,1178),(285,332,1147),(286,351,1132),(287,403,1069),(288,383,1044),(290,418,1071),(292,*T.TWO))
def boyarm(f,top):
 xx,yy,d=manpose(f)
 q=hoodyhand(f)
 if not top:
  if f<36 or f>=465:return
  sh=(xx+72,yy+172)
  if 165<=f<227:
   # Back arm stays behind the near pillow, with the same outward elbow.
   sleeve(sh,q,bodyx=xx)
  else:sleeve(sh,q,bodyx=xx)
  if 165<=f<227:return
  if f<292:
   if f<64:
    put(*q,-58*E(f,35,41)*(1-E(f,55,64)))
    if 37<=f<=60:
     note_hand('hoody','point')
     path([(-21,18),(-33,4,-21,-8,-14,-18),(-13,-71),(-13,-86,9,-86,10,-71),(10,-23),
           (25,-27,33,-16,31,-4),(39,10,24,31,9,30),(-7,32,-14,28,-21,18)],skin,6)
     path([(-26,12),(-36,4,-28,-14,-17,-15),(-13,-15,6,-13,7,-4), (7,4,-8,7,-14,4)],skin,5)
     line([(15,-21),(14,-11)],4)
     line([(24,-17),(23,-9)],3.5)
    else:
     note_hand('hoody','fist')
     rr(-22,-18,40,36,13,skin,6)
     for yy in (-7,1,9):
      line([(8,yy),(18,yy)],3.2)
    pop()
   elif f<284:wrap(*q,10,f,.4)
   # F284+ draws the open reach or the paddle grip on the top pass.
 elif 284<=f<292:
  # Reach from a clear position above and to the left of the striped grip.
  put(*q,F(f,(284,11),(288,30),(291,43)),.88)
  note_hand('hoody','open')
  path([(-22,20),(-37,-6,-19,-25,-14,-30),(-3,-48,12,-38,5,-25),(-1,-16),
        (29,-30),(45,-36,49,-21,37,-17),(20,-10),(44,-14),(58,-16,62,1,46,3),
        (24,6),(44,7),(53,8,56,22,42,22),(19,20),(29,25),(43,32,31,43,21,39),
        (-7,31),(-12,29,-18,24,-22,20)],skin,6)
  pop()
 elif f>=292:
  d=blade(f,-1)[2]
  if 438<=f<=449:
   k=E(f,437,441)*(1-E(f,441,450));h=blade(f,-1)[1]
   end=(mix(h[0],546,k),mix(h[1],1094,k))
   d=m.degrees(atan2(end[1]-q[1],end[0]-q[0]))
  wrap(*q,d,f)
def pillow(f):
 if f<165:
  put(164,1051,-9)
  path([(-180,-103),(-88,-91,30,-123,114,-91),(162,-137,194,-93,155,-57),(180,6,164,43,141,60),(178,95,137,126,108,91),(80,105,-150,114,-193,77)],'F7F9FF',8)
  pop();return
 x,y,d=V(f,(165,141,1124,-8),(176,171,1187,4),(189,192,1200,0),(197,192,1195,0),(211,192,1148,2),(219,192,1148,2),(226,193,1198,-3),(228,197,1228,1),
 (246,135,1256,5),(282,131,1259,6),(287,109,1190,-6),(296,118,1356,22),(307,113,1335,20))
 put(x,y,d)
 if f<227:
  path([(-151,-59),(-169,-105,-132,-99,-113,-78),(-30,-90,42,-78,119,-76),(155,-106,184,-92,149,-46),(165,-8,172,40,143,64),(161,99,141,120,109,91),(35,100,-101,90,-129,89),(-170,108,-189,92,-153,60),(-171,24,-176,-32,-151,-59)],'F7F8FF',8)
  path([(-146,61),(-68,93,68,65,136,68)],None,9,'C0D6EE')
  line([(-136,-59),(-104,-36)],5,'A7BDD9')
 else:
  path([(-113,-39),(-91,-34),(-76,-48),(-56,-26),(-23,-19),(-18,-31),(3,-20),(21,-28),(26,-43),(57,-39),(88,-51),(74,-18),(126,-36),(112,24,91,58,37,67),(-98,43),(-140,57,-139,48,-119,33)],'EBF2FF',7)
  line([(-89,-6),(-58,23),(-7,39)],6,'B5CEE5')
 pop()
def farhand(f):
 # Free hand. The cheek-show rises over the far shoulder, points on F418, then drops before the hold.
 return V(f,(0,88,1163),(160,88,1163),(175,79,1164),(189,59,1187),(197,59,1187),(211,59,1119),(219,59,1119),(227,59,1187),(233,82,1239),(255,94,1233),
 (282,96,1237),(288,72,1098),(294,90,1157),(302,90,1325),(317,86,1315),(414,86,1315),
 (415,90,1240),(416,88,1140),(417,170,1078),(418,204,1088),(422,204,1088),(423,96,1148),(424,86,1315),(442,86,1315),(465,120,1319))
def point_tip(f):
 q=farhand(f);cx,cy=cheek(f)
 d=atan2(cy-q[1],cx-q[0])
 # Matches pointcheek: local index tip (74, 2) at scale 1.2.
 return q[0]+1.2*(74*cos(d)-2*sin(d)),q[1]+1.2*(74*sin(d)+2*cos(d))
def pointcheek(x,y,d):
 note_hand('hoody','point')
 put(x,y,d,1.2)
 # Palm sits left of the cheek. A long index aims at the slap print and leaves the mark clear.
 rr(-22,-16,36,34,12,skin,6)
 path([(8,-10),(28,-12),(28,-4),(10,-2)],skin,5)
 path([(8,-2),(26,-3),(26,5),(10,6)],skin,5)
 path([(8,6),(24,6),(24,14),(8,14)],skin,5)
 path([(12,-8),(48,-10),(72,-6),(74,2),(50,6),(14,4)],skin,5)
 path([(-8,10),(-4,22,8,24,14,16),(10,8,-2,6,-8,10)],skin,5)
 line([(0,-8),(8,-8)],3)
 line([(0,0),(8,0)],3)
 pop()
def fararm(f):
 if f<36 or f>=465:return
 x,y,r=manpose(f)
 q=farhand(f)
 sleeve((x-76,y+158),q,bodyx=x)
 if 418<=f<=422:
  cx,cy=cheek(f)
  pointcheek(*q,m.degrees(atan2(cy-q[1],cx-q[0])))
 elif (f<165 or f>=227) and not 288<=f<=299:wrap(*q,14,f,.9)
def pillowed(f):
 if 165<=f<227:
  wrap(*farhand(f),15,f)
def aiarm(f,q):
 return T.interp(f,T.LEFT if q<0 else T.RIGHT)[:2]
def ai_hand(f,q):
 x,y=AI.hand_at(T.X,T.FLOOR,T.S,q,aiarm(f,q))
 return x,y
def aiface(f):
 gaze=V(f,(0,-5,1),(56,-8,-3),(87,-8,2),(120,-8,5),(130,-12,9),(150,-12,9),(155,-10,-11),(161,-10,-11),(168,-5,9),(200,-9,-8),
 (223,-12,6),(230,-4,12),(237,12,9),(254,12,8),(263,8,11),(277,0,10),(302,-6,9),(315,2,6),
 (327,0,0),(389,-3,0),(398,-10,0),(400,-10,-6),(405,9,-13),(410,9,-13),(411,-2,1),(417,-2,1),(418,-12,6),(420,-12,6),(423,-12,1),(433,-12,1))
 if f<=53:return 'open',gaze
 if f<=65:return 'happy',gaze
 if f<101:return 'focus',gaze
 if f<117:return 'happy',gaze
 if f<127:return 'focus',gaze
 if f<135:return 'wide',gaze
 if f<152:return 'confused',gaze
 if f<169:return 'small',gaze
 if f<201:return 'happy',gaze
 if f<=282:return 'focus',gaze
 if f<318:return 'open',gaze
 if f<390:return 'happy',gaze
 if f<411:return 'wide',gaze
 if f<420:return 'happy',gaze
 if f<=432:return 'blank',gaze
 return 'focus',gaze
def antenna(f):
 return F(f,(0,0),(125,0),(137,.4),(155,.77),(162,.7),(174,0),(182,.19),(189,0),(238,.15),(248,0),
 (282,0),(290,.52),(301,.27),(316,.28),(325,0),(419,0),(425,1),(432,1),(434,.9),(438,1))
def bot(f):
 if f>=438:return spin(f)
 eye,gaze=aiface(f)
 tilt=F(f,(0,0),(42,-8),(55,-10),(61,4),(65,0),(115,-3),(120,-7),(129,2),(135,-11),(148,-11),(157,-3),(163,0),(194,3),
 (212,-3),(228,-7),(237,7),(248,7),(257,9),(264,0),(282,-5),(295,-3),(310,6),(322,-3),(336,0),
 (396,0),(406,-4),(410,-4),(411,6),(419,6),(424,0),(432,0),(437,0))
 tilt+=7*pulse(f,227,230,236)+6*pulse(f,258,261,267)+8*pulse(f,282,285,292)
 tilt+=1.8*(life(f)-.5)
 # Always preserve socket positions from the actual kit, in the unrotated master.
 armL=aiarm(f,-1);armR=aiarm(f,1)
 if 435<=f<=437:
  k=F(f,(433,0),(435,1),(437,.56))
  # Flatten on contact, keeping the matte visor centred on the mesh.
  put(676,1242-.055*(1242-T.VISOR_Y)*k,0,1.0+.03*k,1-.055*k)
  AI.myai(C,0,0,1.2,eye=eye,look=gaze,arms=(armL,armR),tilt=tilt,droop=antenna(f))
  pop()
 else:
  AI.myai(C,T.X,T.FLOOR,T.S,eye=eye,look=gaze,arms=(armL,armR),tilt=tilt,droop=antenna(f))
 if f<177:
  # Two compact blades in physical clips on either side of the robot's waist.
  for q,co in [(-1,gold),(1,teal)]:
   x,y=ai_hand(177,q)
   put(x,y,9*q)
   rr(-10,-52,20,104,9,co,5)
   rr(-19,-56,38,39,9,co,6)
   line([(-10,-36),(10,-36)],5)
   pop()
 if 99<=f<=161:open_mitt(f)
def striking_pose(f):
 # Spring-loaded white cuff. The extending cuff attaches to the existing wrist, then
 # a palm holds the same moving point on the cheek for four complete exposures.
 x,y=ai_hand(f,-1)
 growth=E(f,98,106)*(1-E(f,152,162))
 dx,dy,d,s=V(f,(99,0,0,-53,.34),(107,-18,-6,-29,.77),(115,-19,-17,-8,.88),
   (118,-19,-17,-8,.88),(119,-22,-22,-32,.96),(120,-65,-18,-68,1.03),(123,-65,-18,-68,1.03),
   (126,-30,-7,-82,.89),(131,-20,-6,-84,.82),(136,-16,-4,-34,.82),(149,-16,-4,-34,.82),
   (155,-11,0,-56,.66),(162,0,0,-9,.29))
 landing=E(f,119,120)*(1-E(f,123,126))
 px,py=cheek(f)
 return mix(x+dx,px,landing),mix(y+dy,py,landing),d,s,growth
def open_mitt(f):
 x,y=ai_hand(f,-1)
 px,py,d,s,k=striking_pose(f)
 if k<.04:return
 # The near edge of the cuff crosses the socket. Fill over the standard mitt's thumb.
 if k>.4:
  el(x,y,28,28,white,6)
 if 117<=f<=127 or k>.85:
  rod((x+1,y),(px,py),31,white,6)
  if 119<=f<=125:
   put(x,y,m.degrees(atan2(py-y,px-x)))
   rr(-6,-21,17,42,6,'BED4EA',5)
   pop()
 put(px,py,d,s*(1+.14*pulse(f,119,120,125)),s*(1-.12*pulse(f,119,120,125)))
 note_hand('ai','slap')
 # A connected palm, four fanned fingers and a separate thumb profile.
 path([(-31,5),(-33,-9,-41,-28,-47,-40),(-52,-53,-37,-61,-30,-49),(-17,-28),
       (-25,-59),(-29,-73,-12,-77,-8,-64),(0,-33),(1,-70),(1,-85,20,-86,21,-69),(20,-31),
       (28,-54),(34,-70,51,-60,46,-46),(34,-4),(47,-13),
       (62,-22,71,-5,61,6),(34,31,19,39,-4,32),(-21,28,-27,17,-31,5)],white,6.6)
 path([(34,-4),(23,1,16,8,15,17)],None,5)
 if 132<=f<=152:
  path([(-15,-5),(-6,4,1,-1,7,5)],None,4,'89A2C0')
 pop()
def botgrips(f):
 if f>=434:return
 for q in (-1,1):
  release=298 if q<0 else 262
  if 177<=f<release:
   x,y=ai_hand(f,q);d=T.lever(f,q)[2]
   put(x,y,d)
   note_hand('ai','grip')
   rr(-20,-18,40,36,12,white,5)
   for yy in (-7,1,9):
    line([(8,yy),(17,yy)],2.8)
   path([(-6,-14),(-24,-24,-28,-6,-18,4),(-6,8,8,2,8,-8)],white,5)
   pop()
  elif release<=f<release+11:
   x,y=ai_hand(f,q);open_=pulse(f,release-1,release+3,release+11)
   put(x,y,(12 if q==-1 else -55))
   note_hand('ai','open')
   rr(-16,-16,30,32,10,white,5)
   for t in (-1,1):
    path([(0,14*t),(-14,28*t,-26,(18+17*open_)*t,-36,(5+18*open_)*t)],None,17)
    path([(0,14*t),(-14,28*t,-26,(18+17*open_)*t,-36,(5+18*open_)*t)],None,8,white)
   pop()
def spin_arm(f,q):
 # Two-link spin arms. Fists stay outside the torso and elbows bend outward.
 yaw=rad(F(f,(437,0),(438,16),(440,97),(443,209),(446,307),(450,382),(454,348),(459,365),(463,360)))
 sn,cs=sin(yaw),cos(yaw)
 t=E(f,437,440)*(1-E(f,449,458))
 sx=cs*q*66
 if abs(sx)<24:
  sx=24 if (q if abs(cs)<.08 else cs*q)>=0 else -24
 side=1 if sx>=0 else -1
 hx=cs*q*(86+46*t)
 if hx*side<abs(sx)+28:hx=side*(abs(sx)+28+18*t)
 hy=-108-36*t+q*sn*8
 sh,hd=(sx,-163),(hx,hy)
 e1=bones(sh,hd,52,50,1);e2=bones(sh,hd,52,50,-1)
 bend=1 if abs(e1[0])>=abs(e2[0]) else -1
 return sh,bones(sh,hd,52,50,bend),hd
def spin(f):
 # Feet trace shallow ellipses about the fixed axis, with the body leading the head.
 yaw=rad(F(f,(437,0),(438,16),(440,97),(443,209),(446,307),(450,382),(454,348),(459,365),(463,360)))
 lean=F(f,(437,0),(441,8),(445,-5),(450,5),(454,-3),(460,0))
 k=F(f,(437,.96),(440,1.02),(445,.99),(450,1.03),(454,.98),(459,1))
 put(676,1242,lean,1.2,1.2*k)
 sn,cs=sin(yaw),cos(yaw)
 for q in sorted((-1,1),key=lambda q:q*sn):
  dx=q*37*cs;lift=(abs(sn)*16 if q<0 else 0)* (1-E(f,449,454))
  rod((dx,-75),(dx+sn*17,-lift),32,white,7)
 def arm(q):
  a,b,d=spin_arm(f,q)
  line([a,b,d],44,ink);line([a,b,d],28,white)
  note_arm('ai',a,d,220)
  note_hand('ai','fist')
  put(*d,0,1.2)
  rr(-16,-15,32,30,11,white,5)
  for yy in (-6,1,8):
   line([(6,yy),(14,yy)],2.6)
  pop()
 arm(-1 if sn>0 else 1)
 rr(-72,-195,144,135,44,white,8)
 if cs>.08:el(29*sn,-130,30*cs,30,'D3DEEF',6)
 else:rr(-29,-150,58,47,10,'D5DFF0',6);line([(-13,-130),(13,-130)],5,'6B7F9E')
 arm(1 if sn>0 else -1)
 # Rear casing, ear discs, face and wobbling stem. No flat image rotation.
 xx=sin(yaw+.09*(1-E(f,449,458)))
 yy=cos(yaw+.09*(1-E(f,449,458)))
 put(0,-195,-lean*.74)
 d=F(f,(437,1),(443,.18),(448,.8),(454,.1),(458,.65),(464,.39))
 ax=26*xx;bx=ax+58*d*yy-42*xx
 path([(ax,-175),(ax,-227,bx-20,-238+27*d,bx,-225+25*d)],None,9)
 el(bx,-225+25*d,17,17,blue,7)
 for q in (-1,1):
  if q*xx>.04:continue
  el(q*104*yy,-85,23,37,'A2B0CB',8)
 hw=97+11*abs(yy)
 rr(-hw,-180,hw*2,180,75,white,8)
 if yy<.04:
  w=max(.08,-yy)
  rr(-xx*39-48*w,-131,96*w,80,18,'E5ECF5',5,'8CA3C3')
  for j in range(3):line([(-xx*39-23*w,-109+j*17),(-xx*39+23*w,-109+j*17)],5,'8399BB')
 else:
  put(xx*63,-85,0,max(.16,yy),1)
  rr(-82,-54,164,92,40,'0B1020',6)
  # A diagonal afterimage of the mesh is held on the rotating visor beneath the eyes.
  C.save()
  K.rr(C,-81,-53,162,90,40);C.clip()
  put(1,-8,-39)
  strength=.66*E(f,443,447)*(1-E(f,455,463))
  for j in range(-4,5):
   line([(25*j,-115),(25*j,115)],5,'EF9F35',strength)
   line([(-115,25*j),(115,25*j)],5,'EF9F35',strength)
  pop()
  C.restore()
  for q in (-1,1):
   if f<458:
    pts=[]
    for i in range(49):
     a=i/48*3.8*pi+(f-438)*.48;r=1+i*.36
     pts.append((q*36+cos(a)*r,-8+sin(a)*r))
    line(pts,10,ink);line(pts,5.5,blue)
   else:el(q*36,-4,8,9,blue)
  pop()
 for q in (-1,1):
  if q*xx>.04:el(q*104*yy,-85,23+abs(xx)*10,37,'A2B0CB',8)
 pop();pop()
 if 439<=f<=452:
  for i in range(2):
   g=(f-439)*.65+i*pi;put(676,916+48*i,0,1,.20);arc(0,0,209+i*20,g,g+1.14,12,'FFF9DF');pop()
def blade(f,q):
 if f<177:return None
 ratio=E(f,177,184) if q<0 else E(f,188,196)
 g,h,d,butt=T.lever(f,q)
 if ratio<1:
  h=(mix(g[0],h[0],.1+.9*ratio),mix(g[1],h[1],.1+.9*ratio))
 if q==1 and f>=262:
  # Tip the captured B handle away from the head, keeping the blade in the same lamp.
  d+=26*E(f,261,271)
  h=(h[0]+102*E(f,261,273),h[1]+50*E(f,261,273))
  g=T.pt(h,-255,d)
 if q<0 and f>=292:
  dy=carry(f)
  g=(g[0],g[1]+dy);h=(h[0],h[1]+dy)
  if 433<=f<=434:
   g=hoodyhand(f)
   h=T.pt(g,(T.TAIL+T.ARM)*m.cos(m.radians(T.pitch(f,-1))),d)
 if q<0 and 438<=f<=449:
  # Clear the visor promptly so that the full turn remains readable.
  k=E(f,437,441)*(1-E(f,441,450))
  palm=hoodyhand(f)
  end=(mix(h[0],546,k),mix(h[1],1094,k))
  d=m.degrees(atan2(end[1]-palm[1],end[0]-palm[0]))
  h=end;g=(mix(palm[0],h[0],78/333),mix(palm[1],h[1],78/333))
 return g,h,d,ratio
def tool(f,q):
 if f<177:return
 g,h,d,ratio=blade(f,q)
 height=hypot(h[0]-g[0],h[1]-g[1])
 bright=gold if q<0 else teal;hi='FFF08B' if q<0 else '87F7E5';deep='DF8A13' if q<0 else '008A86'
 put(*g,d)
 s=max(.26,height/255)
 tail=(51+62*E(f,272,283))*s if q<0 else (50+27*E(f,217,230))*s
 rr(-tail,-12,tail+height-16,24,10,bright,7)
 line([(-tail+8,-5),(height-33,-5)],3,hi)
 if q<0:
  for i in (-43,-29):line([(i*s,-10),(i*s,10)],7,nav)
  rr(-tail-8,-18,14,36,5,deep,5)
 # Mesh and rim. Pitch narrows the projection around the transverse axle.
 hit=(q<0 and f in (*range(227,231),*range(282,285),*range(435,438))) or (q>0 and f>=258)
 put(height,0,0,(.23+.89*ratio)*(.74+.26*s),(.24+.88*ratio)*(1.06 if hit else 1))
 poly([(-90,-12),(-53,-37),(-53,37),(-90,12)],deep,6)
 rr(-80,-70,168,140,40,bright,8)
 rr(-61,-52,130,104,26,deep,5)
 C.save();K.rr(C,-58,-50,125,100,23);C.clip()
 for i in range(-4,5):line([(-80,i*23),(91,i*23)],7,bright)
 for i in range(-3,4):line([(i*24,-52),(i*24,53)],7,bright)
 C.restore()
 path([(-56,-54),(-46,-64,20,-61,47,-61)],None,5,hi)
 pop();pop()
 if q>0 and f>=262:
  # A pleat of the collapsing lampshade folds across the near corner of the mesh.
  k=E(f,261,268)
  put(h[0],h[1],5,k,k)
  path([(-121,49),(-84,33),(-41,59),(-24,43),(26,60),(58,24),(68,36),(96,-5),(122,57),(86,83),(70,74),(39,88),(-7,75),(-33,89),(-75,66),(-108,78)],'D78948',8)
  path([(-119,52),(-85,40),(-42,66),(-26,52),(27,67),(57,33),(68,45),(95,8)],None,6,'FFD08B')
  line([(73,49),(70,73)],5,'973C25')
  line([(-38,69),(-33,88)],4,'A04937')
  pop()
def feather(x,y,s,d):
 put(x,y,d,s)
 path([(-49,4),(-28,-28,-2,-27,22,-18),(16,-10),(29,-14),(41,-11,48,-4,54,0),(32,13,16,23,1,16),(-7,8),(-5,17),(-29,15,-42,10,-49,4)],'F9FBFF',4,'273350')
 path([(-65,8),(-23,-2,7,-1,37,-1)],None,3.8,'63799E')
 pop()
rng=random.Random(63527)
debris=[(rng.uniform(-1.7,1.7),rng.uniform(14,32),rng.uniform(.31,.59),rng.uniform(-8,8),rng.randrange(4)) for i in range(24)]
def feathers(f,front):
 if f<227:return
 for i,(az,v,s,d,start) in enumerate(debris):
  if front!=(i%6==1):continue
  t=f-227-start
  if t<0:continue
  # Quadratic ejection then drag, drift and a terminal falling speed.
  t=min(t,178)
  u=1-m.exp(-t/21)
  x=190+u*(240+az*295)+19*sin(t*.097+i)*u
  y=1178-(v+6)*29*(1-m.exp(-t/29))+t*(8.4+sin(i)*1.5)
  if y>=1670:y=1670+35*sin(i)
  if t>128:
   y=mix(y,1670+35*sin(i),ease((t-128)/50))
  if x < -85 or x>1160:continue
  if front and 80<x<839 and 652<y<1290:continue
  # The leftward bias leaves a quiet channel above the lamp.
  if x>435 and f<325:
   x-=min(250,(x-435)*.45)*(1-E(f,288,325))
  feather(x,y,s,az*40+min(21,t)*d+35*sin(t*.09+i))
 if front:
  # spare down on Hoody's lip is blown away in the silence
  if 283<=f<343:
   x,y,_=manpose(f);t=max(0,f-311)
   if f<304:x,y=V(f,(283,87,683),(292,112,887),(298,115,960),(302,176,1076),(304,249,1089))
   else:x,y=x+5-t*10,y+82-14*t+.29*t*t
   feather(x,y,.49,-11-4*t)
def takeoff(f):
 return 10*(pulse(f,208,213,217)+pulse(f,242,247,249)+pulse(f,267,272,274)+pulse(f,395,398,400))
def bugxy(f):
 if f<9:return 280,978+7*pulse(f,0,4,9)
 x,y=T.bug(f)
 # Bodies drop as knees bend. The contact ends of the legs do not leave their perch.
 return x,y+takeoff(f)
def hero(f):
 if not 227<=f<=392:return
 x,y=bugxy(f)
 if f<295:
  x,y=V(f,(227,190,1175),(239,384,867),(255,361,670),(270,393,603),(284,405,620),(289,485,669),(295,560,735))
  d=F(f,(227,-20),(242,125),(268,196),(295,351))
 elif f<340:
  y+=58
  d=-9+6*sin((f-295)*.14)
 else:
  x,y=V(f,(339,519,831),(350,477,900),(367,522,1034),(377,541,1288),(392,493,1641))
  d=-9+(f-339)*4.2
 feather(x,y,1.34,d)
def insect(f):
 x,y=bugxy(f)
 fly=110<=f<191 or 217<=f<237 or 249<=f<261 or 274<=f<295 or 340<=f<345 or 400<=f<475
 a=F(f,(0,0),(109,0),(115,-12),(124,0),(137,7),(163,-5),(190,0),
 (216,0),(224,-10),(237,0),(248,0),(253,7),(261,0),(273,0),(287,-7),
 (295,-3),(328,1),(345,0),(399,0),(406,-8),(414,-3),(436,-3),(452,5),(469,-8),(479,0))
 # Folds legs on each hop. The nose and visor have their own contact heights.
 close=f<110 or f>=465
 sc=.90 if close else .90+.63*E(f,109,115)*(1-E(f,458,465))
 if 340<=f<406:sc-=.18*(E(f,340,345)*(1-E(f,399,406)))
 if 403<=f<456:sc-=.06*E(f,403,406)*(1-E(f,449,456))
 # Turn on the long cross-room pass. A single narrow silhouette bridges the two views.
 turn=F(f,(0,1),(214,1),(215,.55),(216,-.62),(217,-1),(232,-1),(233,-.58),(234,.60),(235,1))
 put(x,y,a,sc*turn,sc)
 wing=sin(f*pi*.8) if fly else (.68*pulse(f,0,3,7)+.33*pulse(f,14,18,24)+.45*pulse(f,356,358,362)+.6*pulse(f,239,241,245)+.52*pulse(f,267,269,272))
 if 425<=f<=432:wing=0
 if f==479 or f==0:wing=0
 # Outline knock-out against dark hair, bright glass edge and the night wall.
 if 110<=f<465:
  # Separate the red outline and the dark face from the two paddles on the rapid return.
  if 235<=f<=282:
   for u,v,r,h in [(25,1,39,22),(-18,0,24,22),(-25,-8,18,16)]:
    el(u,v,r,h,'DEF5FF',4,'192143')
  # A cool narrow key line keeps red separated from the warm lampshade.
  el(22,1,39,20,'DEF5FF')
  el(-18,-1,22,20,'DEF5FF')
  for xx in (-28,-13):el(xx,-6,13.2,13.2,'DEF5FF')
  poly([(-28,0),(-56,27),(-20,8)],'DEF5FF')
 for i in range(6):
  X=(-12,-8,-3,1,6,9)[i]
  s=1 if i>=3 else -1
  h=(1 if not fly else .44)
  z=(i%3)
  dx=s*(11+z*6) + (5*sin(f*.9+i) if fly else 0)
  base=(20 if close else 27)-(7.7*pulse(f,0,4,8) if f<10 else 0)
  if 295<=f<340:base=25
  if 345<=f<400:base=28
  yy=base*h+(3 if z==1 else 0)-takeoff(f)/sc
  pts=[(X,6),(dx*.62,8+(3*z if fly else 2)),(dx,yy),(dx+3*s,yy)]
  if 110<=f<465:line(pts,4,'CCEEFF')
  line(pts,2.4,'1A1D43')
 for j in (0,1):
  put(0,-7,(wing*36 if fly else wing*12)+(5 if j else -28)+(15 if (f<110 or f>=465) else 0))
  path([(0,2),(4,-18,28,-34,33,-24),(40,-13,15,-2,0,2)],'8AF5FC',2.4,'101233')
  pop()
 if not close:
  path([(3,0),(13,-24,49,-22,58,4),(52,24,15,22,3,8)],red,3.4,'171533')
 else:
  path([(3,0),(16,-20,45,-17,53,4),(48,19,15,20,3,8)],red,3,'171533')
 path([(28,-9),(33,-10,39,-6,42,-3)],None,3.8,'FFEBAC')
 el(0,0,12,10,'262654',2.5)
 el(-18,-1,18,16,'141638',2.6)
 for i in (0,1):
  ex=-28+i*15
  hh=1-.93*(pulse(f,362,363,365)+pulse(f,136,137,139)+pulse(f,449,450,452))
  el(ex,-6,10,10*hh,'FFFFFF',2.3)
  # It looks down at both victims with the same sideways smile.
  side=F(f,(0,-3.2),(20,-3.2),(26,3.8),(104,2.5),(110,-3),(124,-3.6),(180,-3),(190,3.1),(211,3.1),(227,-3.1),(464,-3.1),(472,-3.2))
  el(ex+side,-5.7+1.4*pulse(f,118,126,148)+1.4*pulse(f,408,418,454),4,4.4*hh,'171435')
  path([(ex-10,-9),(ex-7,-19,ex+8,-21,ex+10,-10),(ex-10,-8)],'292C5A',2)
  line([(ex-9,-9),(ex+9,-10)],2.3)
 brow=E(f,21,26)*(1-E(f,32,36))
 line([(-35,-22-brow),(-29,-25-5*brow),(-24,-24-5*brow)],2.2)
 line([(-18,-24),(-12,-27),(-6,-26)],2.2)
 angle=9*pulse(f,0,3,7)+5*pulse(f,20,27,34)
 poly([(-28,3),(-53,25+angle),(-24,7)],'15142F')
 grin=.48+pulse(f,119,128,149)+pulse(f,400,410,448)+pulse(f,2,11,30)
 path([(-26,5),(-19,9,-11,6,-6,1-1.6*grin),(-8,12+grin,-20,15+grin,-26,5)],white)
 pop()
def rings(f):
 if not 68<=f<=102:return
 x,y=bugxy(f);u=E(f,68,85);alpha=E(f,68,73)*(1-E(f,89,99))
 put(x,y,0,1)
 for j in range(2):
  r=22+j*8+(1-u)*(18+j*16)
  for q in range(4):
   a=pi*.5*q+f*.08*(1-2*j)
   C.new_sub_path();C.arc(0,0,r,a,a+1.05);finish(None,4.6,'E92C43',alpha)
 for q in range(4):
  a=pi*.5*q
  line([(cos(a)*34,sin(a)*34),(cos(a)*44,sin(a)*44)],4,'E92C43',alpha)
 pop()
def dust(f):
 # Expand an off-white cotton cloud away from the contact. Leave the gaze lane clear.
 if 227<=f<240:
  t=f-227
  for i in range(12):
   d=2*pi*i/12
   u=1-m.exp(-t/3.2)
   size=(27+28*(i%3==0)+14*(i%2))*(1-E(f,229+i%2,236+i%4))
   if size<2:continue
   x=197+(74+163*u)*cos(d)
   y=1178+(32+98*u)*sin(d)+10*sin(i)
   if y<1085 and 103<x<351:continue
   el(x,y,size,size*.84,'F9FBFF',3,'97B0CD')
 if 292<=f<=308:
  t=f-292
  for i in range(8):
   left=i<4
   x=614+(i%4-1.42)*29+(-1 if left else 1)*(54+15*(i%3))*t**.5
   y=1761-6*t+0.12*t*t+(i%4-2)*12
   r=(19+13*(i%3))*(1-E(f,296+i%4,305+i%4))
   if r>2:el(x,y,r,r*.75,'ACC4E0',a=.8*(1-E(f,298,305)))
def burst(f):
 if f<227 or f>=256:return
 t=f-227
 for i in range(19):
  a=i*2*pi/19+.2;u=1-m.exp(-t/8)
  x=196+cos(a)*(70+u*(210+86*sin(i*7)));y=1175+sin(a)*(34+u*(202+48*cos(i*9)))+t*t*.29
  sz=1-E(f,238+(i%6),250+(i%6))
  if sz<.02:continue
  if y<1080 and 101<x<403:continue
  feather(x,y,(.4+.22*cos(i*5))*sz,a*57+t*8)
def impact(f,x,y,b,start,n=5):
 t=f-start
 if not 0<=t<n:return
 u=t/n;put(x,y,t*3,1+u*.44)
 for i in (0,1,2,3,4,5,6,7,8):
  a=2*pi*i/9; k=b*(.96+(.24 if i%2 else .04))
  def pt(r,offset=0):return (cos(a+offset)*r,sin(a+offset)*r)
  poly([pt(.62*k,-.045),pt(k*(1-.18*u)),pt(.68*k,.045)],'FFBE1C' if i%2 else 'FFF6D6',3,ink,1-u*u)
 pop()
def nose(f):
 # The cut is staged on face coordinates. The bed stays broken outside the final crop.
 off=T.DROP if f>464 else 0
 put(0,off)
 grad(-86,435,789,1029,'6684BB','B8D7E8')
 rr(-125,826,844,713,56,'996451',10);rr(-158,836,870,54,23,'D9935C',9)
 rr(-102,924,838,459,98,'E2F2FF',9)
 pop();torso(f);head(f)
 put(0,off)
 path([(115,1197),(105,1030,210,1015,193,1116),(193,1244)],nav,8)
 path([(420,1197),(437,1039,352,1032,373,1112),(373,1244)],nav,8)
 path([(-90,1336),(-32,1118,86,1152,208,1140),(321,1126,447,1160,630,1133),(716,1370),(0,1600)],'70C8D2',8)
 path([(-20,1195),(162,1157,395,1191,638,1179)],None,10,'95DCE1')
 pop()
 insect(f)
def world(f):
 night(f);lamp(f);bed(f)
 if f<165:pillow(f)
 feathers(f,False)
 if f<247:hero(f)
 torso(f)
 sunk=288<=f<=299
 if sunk:
  fararm(f)
  boyarm(f,False)
 head(f)
 bed(f,True)
 if sunk:
  # Hands stay on top of the hem while both sleeves pass behind the face.
  wrap(*farhand(f),14,f,.9)
  # The shorter visible segment stays outside the cheek. The quilt hides the elbow.
  qx,qy=hoodyhand(f)
  put(qx,qy,0)
  a=-18-11*E(f,288,292)
  rod((a,59-E(f,288,292)*14),(-5,5),43,nav,7)
  put(-5,20,19)
  rr(-26,-13,52,29,6,'293D69',6)
  line([(-17,5),(17,5)],3.5,'455A86')
  pop();pop()
 else:fararm(f)
 if 165<=f<227:boyarm(f,False)
 if f>=165:pillow(f);pillowed(f)
 if 165<=f<227:wrap(*hoodyhand(f),-12,f,.95)
 bot(f)
 dust(f)
 if 120<=f<=124:
  # Sparse, blunt wedges radiating from contact. Keep his closed eye and palm clear.
  put(360,985,0,1+E(f,120,124)*.4)
  for a in [-102,-69,-38,37,77,119]:
   put(0,0,a)
   poly([(106,-10),(179,0),(104,10),(120,0)],'FFF4B8' if a in [-102,-38,77] else 'FFB114',3,ink,1-E(f,121,125))
   pop()
  pop()
 if 227<=f<235:impact(f,196,1175,194,227,7)
 if 282<=f<289:impact(f,709,1310,226,282,7)
 if 435<=f<440:impact(f,676,896,192,435)
 lamp(f,True)
 if 258<=f<264:impact(f,825,1175,190,258,6)
 burst(f)
 tool(f,1)
 if not sunk and not 165<=f<227:boyarm(f,False)
 tool(f,-1);botgrips(f);boyarm(f,True)
 feathers(f,True)
 if f>=247:hero(f)
 insect(f);rings(f)
def cam(f):return T.cam(f)
def draw(c,f):
 global C,FRAME;C=c
 FRAME=f
 HANDLOG.clear();ARMLOG.clear()
 AI.LOG=note_hand
 # Hold a single cel, including the flying insect's legs, wings and every feather.
 if 425<=f<=432:f=425
 FRAME=f
 c.save();c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND)
 z,cx,cy=cam(f);c.translate(540,960);c.scale(z,z);c.translate(-cx,-cy)
 if f<36 or f>=465:nose(f)
 else:world(f)
 c.restore()
 if RAIL:
  g=sys.modules[__name__]
  lettering.rail(g,f)
  lettering.request(g,f)
def still(f,w=540):
 s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,round(w*16/9));c=cairo.Context(s);c.scale(w/1080,w/1080);draw(c,f);s.flush();return s
def strip(keys,path,columns=4,w=270):
 h=round(w*16/9);rows=m.ceil(len(keys)/columns)
 s=cairo.ImageSurface(cairo.FORMAT_ARGB32,(w+8)*columns+8,(h+34)*rows+8)
 c=cairo.Context(s);c.set_source_rgb(.075,.105,.18);c.paint()
 for i,f in enumerate(keys):
  x=8+(w+8)*(i%columns);y=8+(h+34)*(i//columns)
  c.save();c.translate(x,y);c.rectangle(0,0,w,h);c.clip();c.scale(w/1080,w/1080);draw(c,f);c.restore()
  c.set_source_rgb(.96,.96,.96);c.select_font_face('DejaVu Sans',0,1);c.set_font_size(15);c.move_to(x+1,y+h+20);c.show_text('F%03d   /   %.2f s'%(f,f/30))
 s.write_to_png(str(path))
def render(path,first,last,w):
 h=round(w*16/9)
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{w}x{h}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-an','-vcodec','libx264','-preset','fast','-crf','15','-threads','5','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-movflags','+faststart',str(path)]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 d={}
 for f in range(first,last+1):
  s=still(f,w);buf=s.get_data();p.stdin.write(buf)
  if f in (0,479) or f in range(425,433):d[f]=hashlib.sha256(buf).hexdigest()
 p.stdin.close();ret=p.wait();assert ret==0
 if 425 in d and 432 in d:assert len({d[f] for f in range(425,433)})==1
 if 0 in d and 479 in d:assert d[0]==d[479]
 print('Render',path,first,last,'hold & endpoints checked where present.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('out');p.add_argument('--first',type=int,default=0);p.add_argument('--last',type=int,default=479);p.add_argument('--width',type=int,default=1080);p.add_argument('--sheet');p.add_argument('--cols',type=int,default=4);p.add_argument('--frame',type=int)
 p.add_argument('--clean',action='store_true',help='omit title rail')
 a=p.parse_args()
 RAIL=not a.clean
 if a.sheet:strip([int(i) for i in a.sheet.split(',')],a.out,a.cols,a.width)
 elif a.frame is not None:still(a.frame,a.width).write_to_png(a.out)
 else:render(a.out,a.first,a.last,a.width)
