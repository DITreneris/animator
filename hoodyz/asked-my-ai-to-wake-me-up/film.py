from kit import *
from math import *
import sys,subprocess
from pathlib import Path
gold=hx('f5b345'); cream=hx('fff7e6'); grey=hx('cfdfef')
NF=435
SAFE=dict(x0=60,x1=960,y0=210,y1=1600)
HEAD_OPEN,HEAD_BED=2.18,1.78
ROBOT_OPEN,ROBOT_BED=1.31,1.07
BELL_S,HORN_S=1.28,1.24
BOXES=[]
HANDLOG=[]
ARMLOG=[]
HAND_AI,HAND_HOODY,ARM_HOODY,ARM_AI=1.25,1.45,1.45,1.25
CUFF=hx('15203a')
BEND=.30  # Token Limit: the hand turns at most 17 degrees off the forearm
WRIST=35  # gate_wrist.py fails above 35 degrees
HOODY_SH=[None,None]
AI_SH=[None,None]
def note_hand(who,kind):
 HANDLOG.append((f,who,kind))
def note_arm(who,fore,hand,wrist,sh,target,clamp):
 ARMLOG.append((f,who,fore,hand,wrist,sh,target,clamp))
def rotpt(x,y,r,lx,ly):
 return (x+lx*cos(r)-ly*sin(r),y+lx*sin(r)+ly*cos(r))
def fit_hoody(*pairs,slack=.86):
 global ARM_HOODY
 need=HAND_HOODY
 for sh,wr in pairs:
  need=max(need,hypot(wr[0]-sh[0],wr[1]-sh[1])/(240*slack))
 ARM_HOODY=need
def grab_wrist(sh,prop,reach,cup=34):
 dx,dy=prop[0]-sh[0],prop[1]-sh[1];d=max(hypot(dx,dy),1e-6)
 m=min(max(d-cup,8),reach-1)
 return (sh[0]+dx*m/d,sh[1]+dy*m/d)
def bed_shoulders(X,Y,rot):
 s=2.94
 return rotpt(X,Y,rot,-82*s,208+20*s),rotpt(X,Y,rot,82*s,208+20*s)
def ai_pair(bx,by,s,r):
 return rotpt(bx,by,r,-70*s,110*s),rotpt(bx,by,r,70*s,110*s)
def ai_reach():
 return 136*ARM_AI
def follow(a,ang,lim=BEND):
 d=atan2(sin(ang-a),cos(ang-a));return a+max(-lim,min(lim,d))
def ik(a,b,l1,l2,side):
 dx,dy=b[0]-a[0],b[1]-a[1];r=max(hypot(dx,dy),1e-6)
 m=min(r,l1+l2-1);u=atan2(dy,dx)
 g=acos(max(-1,min(1,(l1*l1+m*m-l2*l2)/(2*l1*m))))
 e=(a[0]+l1*cos(u+side*g),a[1]+l1*sin(u+side*g));k=m/r
 return e,(a[0]+dx*k,a[1]+dy*k)
def reg(lab,x0,y0,x1,y1):
 m=c.get_matrix()
 pts=[m.transform_point(x0,y0),m.transform_point(x1,y0),m.transform_point(x0,y1),m.transform_point(x1,y1)]
 xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
 BOXES.append((lab,min(xs),min(ys),max(xs),max(ys)))
ERA[2026]=dict(hair=HAIR_DARK,volume=.93,beard=None,glasses=False,streak=False)
FACES['firm']=('open',('flat','flat'),'flat')
FACES['sleep']=('shut',(None,None),'o')
FACES['bliss']=('shut',(None,None),'smile')
def box(x,y,w,h,r,col,l=9):
 rr(c,x,y,w,h,r);fs(c,col,l)
def oval(x,y,a,b,col,l=8):
 ell(c,x,y,a,b);fs(c,col,l)
def line(pts,w=8,col=INK):
 c.move_to(*pts[0])
 for p in pts[1:]:c.line_to(*p)
 c.set_source_rgb(*col);c.set_line_width(w);c.stroke()
def label(s,x,y,size,col=INK,width=900):
 c.save();c.select_font_face('DejaVu Sans',0,1);c.set_font_size(size)
 a,b,w,h,*_=c.text_extents(s);c.translate(x,y);c.scale(min(1,width/w),1);c.move_to(-a-w/2,-b-h/2);c.set_source_rgb(*col);c.show_text(s);c.restore()
def e(a,b):return ss((f-a)/(b-a))
def k(*args):
 for (a,x),(b,y) in zip(args,args[1:]):
  if f<=b:return lerp(x,y,e(a,b))
 return args[-1][1]
def at(x,y,s=1,r=0):
 c.save();c.translate(x,y);c.scale(s,s);c.rotate(r)
def clock(x,y,s,v,dep=0):
 at(x,y,s)
 box(-81,-110+dep,162,50,16,RED)
 box(-207,-78,414,175,38,hx('fc7559'));box(-182,-56,364,130,24,INK,0)
 label(v,0,9,108,hx('fff3ab'),330);reg('clock '+v,-207,-110,207,97);c.restore()
def rays(x,y,d):
 for i in [-1,0,1]:line([(x+d*25,y+i*19),(x+d*(78-13*abs(i)),y+i*49)],12,RED)
def bot(x,y,s,m,r=0,bend=0,shut=0):
 c.save();c.translate(x,y);c.rotate(r)
 emote={'joy':'happy','mad':'angry','flat':'nope','rest':'sleep','normal':None,'shock':None}.get(m)
 if shut>.8:emote='sleep'
 eye=(0,8) if m=='shock' else (0,0)
 robot(c,0,0,s,emote=emote,eye=eye,f=f,seed=4)
 c.restore()
HANDS=Path(__file__).resolve().parent/'hands'
_PNG={}
# Token Limit v3 / hands-gemini-v1: wrist anchor, PNG base angle, scale at Hoody 1.45.
HOODY_PNG={
 'palm':('hoody_H6_bold.png',(500,246),pi,.40),
 'reach':('hoody_H8_bold.png',(420,190),pi,.41),
 'fist':('hoody_H12_bold.png',(385,205),pi,.37),
}
AI_PNG={
 'claw':('myai_R1_bold.png',(201,133),0,.38),
}
def png(name):
 if name not in _PNG:_PNG[name]=cairo.ImageSurface.create_from_png(str(HANDS/name))
 return _PNG[name]
def paste(name,anchor,at,ang,scale,mir=False):
 c.save();c.translate(*at);c.rotate(ang);c.scale(-scale if mir else scale,scale);c.translate(-anchor[0],-anchor[1])
 c.set_source_surface(png(name),0,0);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
def mitt(p,a=0,s=None,q=1,kind='palm'):
 # Grab uses Gemini R1. Idle uses the series MY AI mitt: R3 turns into a hook when it follows a hanging arm.
 note_hand('ai',kind)
 z=ARM_AI if s is None else s
 if kind=='claw':
  name,anchor,base,sc=AI_PNG[kind]
  mir=q<0
  paste(name,anchor,p,a-((pi-base) if mir else base),sc*z/1.25,mir)
  return
 r=21*z
 ell(c,p[0],p[1],r+3,r+7);fs(c,WHITE,6)
 tx=p[0]+q*cos(a)*18*z-q*sin(a)*6*z
 ty=p[1]-sin(a)*18*z-cos(a)*6*z
 ell(c,tx,ty,9*z,9*z);fs(c,WHITE,5)
def bell(x,y,r,s=BELL_S):
 at(x,y,s,r);box(-12,-47,24,86,10,hx('bd6742'));oval(0,114,19,19,gold)
 c.move_to(-79,101);c.curve_to(-45,56,-71,19,0,12);c.curve_to(71,19,45,56,79,101);c.close_path();fs(c,YEL,9);box(-84,90,168,23,11,gold);c.restore()
def horn(x,y,d,r=0,s=HORN_S):
 at(x,y,s,r);c.scale(d,1);box(-31,-9,73,137,17,RED);box(-30,34,71,55,4,cream,6)
 c.move_to(-43,-32);c.line_to(38,-32);c.line_to(161,-98);c.line_to(161,89);c.line_to(38,23);c.line_to(-43,23);c.close_path();fs(c,RED,10)
 oval(161,-4,23,97,hx('982336'),10);c.restore()
def quilt(x,y,w,h):
 box(x,y,w,h,77,gold,12)
 for j in range(1,6):line([(x+w*j/6,y+80),(x+w*j/6,y+h-20)],6,hx('e59333'))
 box(x-1,y,w+2,91,43,hx('ffda82'),10)
def grip(x,y,a=0,s=None,kind='fist',mir=False):
 # Hoody hand from animator hands-gemini-v1, same placement as Token Limit v3.
 note_hand('hoody',kind)
 name,anchor,base,sc=HOODY_PNG[kind]
 z=(HAND_HOODY if s is None else s)/1.45
 paste(name,anchor,(x,y),a-((pi-base) if mir else base),sc*z,mir)
def sleeve(sh,wr,side,kind='fist',mir=False,want=None):
 # Token Limit v3: IK elbow, cuff at the wrist, hand follows the forearm.
 e,w=ik(sh,wr,124*ARM_HOODY,116*ARM_HOODY,side)
 limb(c,[sh,e,w],44*HAND_HOODY,NAVY)
 a=atan2(w[1]-e[1],w[0]-e[0])
 k=HAND_HOODY/1.45
 c.save();c.translate(*w);c.rotate(a);c.scale(k,k);rr(c,-26,-38,34,76,12);fs(c,CUFF,7);c.restore()
 hang=follow(a,a if want is None else want)
 note_arm('hoody',a,hang,w,sh,wr,hypot(w[0]-wr[0],w[1]-wr[1])>4)
 grip(*w,hang,kind=kind,mir=mir)
def rod(sh,wr,kind='palm',q=1,side=None):
 # MY AI arm is a shoulder-elbow-wrist chain. The claw and the mitt both follow the forearm.
 e,w=ik(sh,wr,68*ARM_AI,68*ARM_AI,-q if side is None else side)
 limb(c,[sh,e,w],24*ARM_AI,WHITE)
 a=atan2(w[1]-e[1],w[0]-e[0])
 ell(c,w[0],w[1],11*ARM_AI,11*ARM_AI);fs(c,WHITE,5)
 note_arm('ai',a,a,w,sh,wr,hypot(w[0]-wr[0],w[1]-wr[1])>4)
 mitt(w,a,q=q,kind=kind)
def wave(x,y,w,h,ang,col):
 at(x,y,1,ang)
 c.move_to(0,0);c.curve_to(w*.28,-h,w*.71,h,w,0)
 c.set_line_width(8);c.set_source_rgb(*col);c.stroke();c.restore()
def cover(y,tip,roll=0):
 # The piping and fabric share the same hand contact
 x,t=tip
 c.move_to(-110,y);c.curve_to(128,y-95,382,y+60,x,t)
 c.curve_to(x+38,t+140,x+160,1580,980,2050);c.line_to(-150,2050);c.close_path();fs(c,gold,12)
 for i in range(3):wave(-80,y+180+i*242,740,140,-.11-roll*.32,hx('d88931'))
 c.move_to(-110,y);c.curve_to(128,y-95,382,y+60,x,t)
 c.set_line_cap(1)
 for w,col in [(89,INK),(67,hx('ffda82'))]:c.set_source_rgb(*col);c.set_line_width(w);c.stroke_preserve()
 c.new_path()
def wrap(q,x,y,h):
 # One changing outline. Keep the hem on the grip until the cloth rolls away.
 def pair(a,b):return tuple(lerp(i,j,q) for i,j in zip(a,b))
 A=pair((-110,h),(107,1210))
 B=pair((x,y),(586,1018))
 u=pair((128,h-95),(11,917));v=pair((382,h+60),(491,794))
 def top():c.move_to(*A);c.curve_to(*u,*v,*B)
 top()
 c.curve_to(*pair((x+38,y+140),(790,1347)),*pair((x+160,1580),(850,1744)),*pair((980,2050),(654,1855)))
 c.curve_to(*pair((602,2170),(446,1921)),*pair((-148,2155),(159,1532)),*A)
 c.close_path();shell=c.copy_path()
 c.save();c.translate(14,26);c.new_path();c.append_path(shell);fs(c,hx('9ab7d0'),0);c.restore()
 c.append_path(shell);fs(c,gold,12)
 c.save();c.append_path(shell);c.clip()
 for i in range(3):
  d=(-1)**i
  t=h+180+i*242-56*q
  c.move_to(-140,t-174*q*d)
  c.curve_to(197,t-90-138*q*d,538,t+30+117*q*d,960,t-80+321*q*d)
  c.line_to(1050,2220);c.line_to(-250,2220);c.close_path()
  fs(c,hx('ffcb66') if i%2==0 else gold,6+5*q)
  wave(108+102*q,t+72,375,62,.35*d*q,hx('e39a34'))
 c.restore()
 top()
 for w,col in [(89,INK),(67,hx('ffda82'))]:
  c.set_source_rgb(*col);c.set_line_width(w*(1-.74*q));c.stroke_preserve()
 c.new_path()
def pillow():
 at(428,950,1,-.105)
 for dx,dy,col,l in [(6,27,hx('a0bad3'),0),(0,0,cream,12)]:
  at(dx,dy)
  c.move_to(-403,-274);c.curve_to(-371,-349,-208,-251,141,-282)
  c.curve_to(363,-301,465,-370,412,-167);c.curve_to(383,-58,443,179,423,239)
  c.curve_to(410,337,193,235,-46,282);c.curve_to(-441,368,-430,282,-395,122)
  c.curve_to(-378,24,-447,-183,-403,-274);c.close_path();fs(c,col,l);c.restore()
 for x,y,a in [(-383,-212,.7),(-365,123,-.32),(383,-211,2.52),(364,161,-2.62)]:
  wave(x,y,115,26,a,hx('e0cab1'))
 oval(-79,39,243,210,hx('eddac0'),0);c.restore()
def view(x,y,z):
 c.translate(540,1120);c.scale(z,z);c.translate(-x,-y)
FACES['urgent']=('big',('worried','worried'),'flat')
from lips import mouth_track
def scene():
 global HAND_AI,HAND_HOODY,ARM_HOODY,ARM_AI,HOODY_SH,AI_SH
 HAND_AI=ROBOT_OPEN if f<36 else ROBOT_BED
 HAND_HOODY=1.70 if f<36 else 1.45
 ARM_HOODY=HAND_HOODY
 ARM_AI=HAND_AI
 late=f>=399
 c.set_source_rgb(*hx('354875' if f<36 else 'ffcd96' if late else 'a7dafa'));c.paint()
 if f<36:
  oval(126,455,86,86,cream,0);oval(165,417,81,81,hx('354875'),0)
  for x,y in [(560,440),(890,500),(410,563)]:oval(x,y,8,8,WHITE,0)
  t=sin(f*.74)*max(0,1-f/24);nod=sin(pi*e(24,34))
  x=704+28*t;y=938+18*t+36*nod
  rr_= .15-.3*nod
  Ls,Rs=hoodie(c,281,1150,3.2)
  Ls,Rs=(max(Ls[0],78),Ls[1]+18),(min(Rs[0],1000),Rs[1]+18)
  HOODY_SH[:]=[Ls,Rs]
  holdL,holdR=(x-90,y+214),(x+112,y+208)
  fit_hoody((Ls,holdL),(Rs,holdR),slack=.78)
  sleeve(Rs,holdR,1,kind='fist',mir=True)
  hoodyz_head(c,323+15*t,867,HEAD_OPEN,expr='urgent',f=f,gaze=11,rot=.18,op=mouth_track[f] if f<len(mouth_track) else 0)
  AI_SH[:]=[rotpt(x,y,rr_,-70*ROBOT_OPEN,110*ROBOT_OPEN),rotpt(x,y,rr_,70*ROBOT_OPEN,110*ROBOT_OPEN)]
  for d,sh in ((-1,AI_SH[0]),(1,AI_SH[1])):
   rod(sh,(sh[0]+d*28,sh[1]+78*HAND_AI),kind='palm',q=d)
  bot(x,y,ROBOT_OPEN,'shock' if nod<.3 else 'flat',rr_,43+36*t)
  sleeve(Ls,holdL,1,kind='fist',mir=False)
  box(-40,1510,1200,530,30,hx('bd744c'))
  clock(536,1449,1.46,'7:00')
  return
 oval(873,470,72,72,hx('fff5be'),0)
 box(-120,575,1330,1560,120,hx('4d739c'),12)
 box(-72,645,1220,1470,125,hx('d8e9f8'),12)
 tick=16*sin(f*2.8) if 36<=f<52 else 0
 if f<51 or 83<=f<144 or 207<=f<247 or late:clock(392,466,.9+.03*sin(f*2.8) if 36<=f<52 else .9,'6:59' if f<44 else '11:47' if late else '7:00',tick)
 if 36<=f<52:rays(195,460,-1);rays(589,460,1)
 pillow()
 b=sin(.22*f)*(16 if 36<=f<52 else 7) if not late else -18*sin(2*pi*(f-399)/19)
 roll=e(108,124)-e(208,232)
 sh=sin((f-232)*1.02)*e(225,234)*(1-e(254,261))
 hug=e(261,265)
 X=319-30*roll+40*sh+45*hug+23*e(312,324)
 Y=937+b+18*sh-28*hug+15*e(312,324)
 brot=-.52+.18*roll+.13*sh
 at(X,Y,1,brot)
 hoodie(c,0,208,2.94);c.restore()
 HOODY_SH[:]=list(bed_shoulders(X,Y,brot))
 if f<247:
  tx=k((36,614),(88,614),(107,731),(122,490),(202,490),(231,635),(246,700))
  ty=k((36,1342),(88,1342),(107,1230),(122,1050),(203,1050),(229,1370),(246,1500))
  def duvet():
   wrap(roll,tx,ty,1326-260*roll+153*e(210,247))
  duvet()
 else:
  pass
 hoodyz_head(c,X,Y,HEAD_BED,expr='bliss' if f>=266 else 'sleep',f=f,rot=-.52-.27*roll-.31*sin(pi*roll)+.21*sh+.85*hug)
 if f>=247:
  embrace(X,Y,b,sh,hug);return
 bx=k((36,792),(89,792),(108,838),(122,612),(139,612),(147,792),(173,792),(179,848),(195,778),(208,778),(218,698),(225,628),(233,604),(246,612))+sh*12+(10*sin(f*2.6) if 36<=f<52 or 192<=f<207 else 0)
 by=k((36,1004),(88,1004),(108,990),(123,1328),(127,1304),(131,1328),(139,1328),(147,978),(175,978),(180,930),(195,998),(207,998),(218,1024),(226,1148),(231,1122),(246,1162))+sh*26+(8*sin(f*2.2) if 36<=f<52 or 192<=f<207 else 0)
 r=k((87,0),(108,.31),(123,-2.03),(128,-1.85),(134,-2.01),(139,-2.01),(148,0),(174,0),(180,.36),(194,0),(208,0),(223,-.28),(246,0))
 m='flat' if f<44 else 'joy' if f<78 else 'shock' if f<90 or 111<=f<148 or 175<=f<194 else 'mad'
 bend=k((90,0),(108,15),(123,-53),(141,-53),(147,16),(174,16),(179,102),(194,58),(207,41))
 fall=e(114,123)-e(139,147)
 shadow(c,bx+77*fall,by+374-218*fall,152+54*fall)
 at(bx,by,1,r)
 for d in [-1,1]:
  step=sin(pi*e(207,219) if d<0 else pi*e(217,229))
  if 207<=f<247:
   stride=e(207,219) if d<0 else e(217,229)
   fx=lerp(821+d*87,625+d*87,stride)
   fy=lerp(1331,1516,stride)-124*step
   fy=min(fy,by+391)
   c.save();c.rotate(-r);c.translate(-bx,-by)
   hip=(bx+46*d*cos(r)-196*sin(r),by+46*d*sin(r)+196*cos(r))
   limb(c,[hip,((fx+hip[0])/2-48*step,(fy+hip[1])/2-28*step),(fx,fy),(fx-30,fy)],42,WHITE)
   c.restore()
  else:limb(c,[(46*d,196),(66*d,274),(66*d-24,275)],42,WHITE)
 c.restore()
 bot(bx,by,ROBOT_BED,m,r,bend)
 AI_SH[:]=list(ai_pair(bx,by,ROBOT_BED,r))
 Ls,Rs=HOODY_SH
 if 36<=f<144:
  lift=e(139,144)
  shadow(c,888,1684,112*(1-.7*lift))
  horn(888-150*lift,1542-200*lift,-1)
 if f<83 or 144<=f<207:
  idle=(AI_SH[1][0]+18,AI_SH[1][1]+92*HAND_AI-90*e(186,197))
  rod(AI_SH[1],idle,kind='palm',q=1)
 if f<83:
  x=k((36,700),(51,700),(57,572),(67,572),(78,248));y=k((36,1268),(51,1268),(57,1048),(67,1048),(78,1530))
  if f<81:bell(x,y,.42*sin(f*1.17) if 55<=f<67 else 0)
  p=(max(x,572),y if f<68 else 1048+52*sin(f*1.23)*(f<80)+104*e(80,87))
  rod(AI_SH[0],grab_wrist(AI_SH[0],p,ai_reach()),kind='claw',q=-1)
  if 56<=f<65:rays(504,1114,-1)
  if 62<=f<82:
   fit_hoody((Ls,(x,y)))
   wr=grab_wrist(Ls,(x,y),240*ARM_HOODY,42)
   sleeve(Ls,wr,-1,kind='reach',want=atan2(y-wr[1],x-wr[0]))
   c.save();c.rectangle(0,1230,545,650);c.clip();duvet();c.restore()
 elif f<144:
  for i in [0,1]:
   p=(tx-111*i,ty+(1326-260*roll-ty)*.31*i)
   shn=AI_SH[i]
   reach=e(83,94)
   p=(lerp(572 if not i else 900,p[0],reach),lerp(1148 if not i else 1268,p[1],reach))
   if f>=111:
    release=e(111,118)
    p=(lerp(p[0],shn[0]+54,release),lerp(p[1],shn[1]+84,release))
   if not i and f>=130:
    p=(lerp(p[0],888-150*lift,e(130,139)),lerp(p[1],1604-200*lift,e(130,139)))
   rod(shn,grab_wrist(shn,p,ai_reach()),kind='claw',q=-1 if not i else 1)
  if 122<=f<132:rays(438,1365,-1)
 elif f<207:
  x=k((144,748),(147,748),(153,604),(162,604),(169,506),(182,506),(191,342));y=k((144,1348),(147,1304),(153,1072),(182,1072),(191,1443))
  if f<192:
   at(x,y)
   if 165<=f<=167:
    box(-40,0,80,138,20,RED);oval(0,0,95,96,RED,10);oval(0,0,69,69,hx('972335'),6);oval(0,0,25,25,INK,0)
   else:horn(0,0,-1 if f<166 else 1)
   c.restore()
  drop=e(162,169)
  p=(lerp(x,bx-108,drop),lerp(y+70,by+176-70*e(186,195),drop))
  rod(AI_SH[0],grab_wrist(AI_SH[0],p,ai_reach()),kind='claw',q=-1)
  if 153<=f<161:rays(438,1054,-1)
  if 175<=f<183:rays(686,1054,1)
  if 158<=f<192:
   c.save();c.move_to(0,1150);c.line_to(390,1275);c.line_to(580,1160);c.line_to(545,1800);c.line_to(0,1800);c.close_path();c.clip();duvet();c.restore()
  if f>=169:horn(x,y,1)
  if 158<=f<192:
   fit_hoody((Ls,(x,y+41)))
   wr=grab_wrist(Ls,(x,y+41),240*ARM_HOODY,42)
   sleeve(Ls,wr,-1,kind='reach',want=atan2(y+41-wr[1],x-wr[0]))
 elif f<247:
  horn(342,1443,1)
  for d,shn in ((-1,AI_SH[0]),(1,AI_SH[1])):
   rod(shn,(shn[0]+d*18,shn[1]+92*HAND_AI),kind='palm',q=d)
 else:
  for d,shn in ((-1,AI_SH[0]),(1,AI_SH[1])):
   reach=e(207,214) if d<0 else e(214,221)
   plant=e(217,228) if d<0 else e(222,231)
   target=(lerp(530+d*65,377+62*d+32*sh,plant),lerp(1112+55*d,1231+d*63+26*sh,plant))
   p=(lerp(shn[0]+d*24,target[0],reach),lerp(shn[1]+80,target[1],reach))
   rod(shn,grab_wrist(shn,p,ai_reach(),18),kind='claw',q=d)
def embrace(X,Y,b,sh,v):
 w=e(365,396);wig=sin((f-272)*1.05)*e(269,274)*(1-e(291,297))
 snug=e(312,324)
 bx=598+32*v-20*w+14*wig-22*snug;by=1168-86*v+28*w+b+12*wig
 a=e(247,254)
 Ls,Rs=HOODY_SH
 holdR=(bx+86,by+138+18*v); holdL=(bx-78,by+156+10*v)
 restR=(Rs[0]-18,Rs[1]+108); restL=(Ls[0]+46,Ls[1]+112)
 wrR=(lerp(lerp(restR[0],holdR[0],a),holdR[0]-18*snug,v),lerp(lerp(restR[1],holdR[1],a),holdR[1]-8*snug,v))
 wrL=(lerp(lerp(restL[0],holdL[0],a),holdL[0]+16*snug,v),lerp(lerp(restL[1],holdL[1],a),holdL[1]-10*snug,v)-12*wig)
 fit_hoody((Rs,wrR),(Ls,wrL))
 sleeve(Rs,wrR,1,kind='fist',mir=True)
 at(bx,by,1,-.15*v)
 for d in [-1,1]:
  kick=sin((f-264)*.83+d)*e(264,268)*(1-e(288,297))
  foot=(d*(66+94*v)+kick*36,274-8*v+kick*70)
  limb(c,[(44*d,202),(d*(64+34*v),234+kick*22),foot,(foot[0]-24,foot[1])],42,WHITE)
 c.restore()
 m='mad' if f<254 or 275<=f<317 else 'shock' if f<275 else 'normal'
 z=k((360,0),(372,.76),(376,0),(381,0),(392,1))
 tw=sum(48*sin(pi*e(j,j+8)) for j in (400,419))
 sc=ROBOT_BED+.14*v-.16*sin(pi*e(263,271)); rr_= -.16*v+.09*wig-.14*w
 bot(bx,by,sc,m,rr_,39-102*v+tw+19*wig,z)
 AI_SH[:]=list(ai_pair(bx,by,sc,rr_))
 ARM_AI=sc
 if f<264:
  for d,shn in ((-1,AI_SH[0]),(1,AI_SH[1])):
   plant=(377+62*d+32*sh,1231+d*63+26*sh)
   rod(shn,grab_wrist(shn,plant,ai_reach(),18),kind='palm',q=d)
 else:
  idle=(AI_SH[1][0]+16,AI_SH[1][1]+88*sc)
  rod(AI_SH[1],idle,kind='palm',q=1)
 sleeve(Ls,wrL,-1,kind='fist')
 hem=1517-230*e(342,360)+11*e(360,367)+b
 if f>=264:
  h=e(295,309);j=e(320,341);u=e(363,381)
  px=lerp(490,536,h)+82*j-264*u
  py=lerp(1291,1135,h)+j*(hem-9-1135)-120*u
  poke=grab_wrist(AI_SH[0],(px,py),ai_reach(),16)
  if 295<=f<336:
   angle=-2.18+3.72*e(320,335)
   limb(c,[(poke[0],poke[1]),(poke[0]+94*cos(angle)*h*(1-e(321,332)),poke[1]+94*sin(angle)*h*(1-e(321,332)))],28,WHITE)
  rod(AI_SH[0],poke,kind='palm',q=-1)
 cover(1502-215*e(342,360)+b,(1127,hem-44))
def frame(i):
 global f,c
 f=i;BOXES.clear();HANDLOG.clear();ARMLOG.clear();surf=cairo.ImageSurface(cairo.FORMAT_RGB24,1080,1920);c=cairo.Context(surf);c.set_line_cap(1);c.set_line_join(1)
 c.save()
 if 51<=f<83:view(548,1100,1.22)
 elif 144<=f<192:view(568,1058,1.16)
 elif 192<=f<207:view(498,1110,1.08)
 elif 247<=f<295:view(528,1128,1.10)
 elif 295<=f<363:view(512,1148,1.18)
 elif 363<=f<399:view(518,1100,1.16)
 scene();c.restore()
 box(71,222,877,118,40,WHITE,8);box(86,244,168,74,34,INK,0);label('HOODYZ',170,281,30,WHITE,150);label('ME + MY AI',400,281,48,INK,250)
 tag='HIS ALARM' if f<267 else 'ITS PROBLEM'
 box(618,240,310,82,40,YEL,6);label(tag,773,281,40,INK,280)
 reg('bar',71,222,948,340);reg('HOODYZ',86,244,254,318);reg('ME + MY AI',275,250,525,312);reg(tag,618,240,928,322)
 if 267<=f<282:
  z=1+.04*sin(pi*(f-267)/15);at(773,281,z);box(-148,-52,296,104,52,YEL);label(tag,0,0,48,INK,270)
  reg('pop '+tag,-148,-52,148,52);c.restore()
 return surf
if __name__=='__main__':
 if len(sys.argv)>1:
  for i in map(int,sys.argv[1:]):frame(i).write_to_png('/tmp/%03d.png'%i)
 else:
  p=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgr0 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709 -pix_fmt yuv420p -c:v libx264 -preset veryfast -crf 16 -colorspace bt709 -color_trc bt709 -color_primaries bt709 -movflags +faststart HOODYZ_Wake_V6.mp4'.split(),stdin=subprocess.PIPE)
  for i in range(435):p.stdin.write(frame(i).get_data())
  p.stdin.close();assert p.wait()==0
