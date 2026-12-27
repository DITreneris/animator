"""E03 order 6: the terrace from above. His night bird's eye, recomposed so the roof stands in the free zone, dusk light."""
import os,cv2,cairo,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); D='/home/claude/ag/out/e03/gemini_orders_v2/6_from_above/'
s=cv2.imread(H+'/../../../../series/building-gemini-birdseye-night-v2.jpg'); Z=1.35; T=310
top=cv2.resize(s[0:215,690:1449][:,::-1],(1073,T),interpolation=cv2.INTER_CUBIC); src=np.vstack([top,s[:2576-T,:1073]])
im=cv2.resize(src,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC)[:2576,:1449].astype(np.float32)
im=np.clip(im*np.array([1.08,.86,1.06])+np.array([20,4,16]),0,255).astype(np.uint8)
cv2.imwrite('/home/claude/ag/out/e03/tmp/base_above.png',im)
if __name__=='__main__': cv2.imwrite('/home/claude/ag/out/e03/tmp/ab.png',im[350:1500])
import math
b=cv2.cvtColor(im,cv2.COLOR_BGR2BGRA).copy(); S=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_RGB24,1449,2576); c=cairo.Context(S); c.translate(0,350); c.set_line_cap(1); c.set_line_join(1); INK=(.15,.10,.12)
def poly(P,col,w=0,a=1):
    c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgba(*col,a); c.fill_preserve()
    if w: c.set_source_rgb(*INK); c.set_line_width(w); c.stroke()
    c.new_path()
A,B,C_,E_=(265,606),(690,628),(1175,622),(732,846)                      # the deck: left, the box's foot, right, the front corner
deck=[A,(560,545),B,(852,560),C_,E_]
poly(deck,(.62,.40,.36))
c.save(); c.new_path(); [c.line_to(*p) for p in deck]; c.clip(); c.set_source_rgba(.25,.12,.14,.55); c.set_line_width(3)
for i in range(-12,14): x=732+i*62; c.move_to(x-600,846-300); c.line_to(x+300,846+150); c.stroke()
g=cairo.RadialGradient(732,700,20,732,700,380); g.add_color_stop_rgba(0,1,.80,.45,.55); g.add_color_stop_rgba(1,1,.8,.45,0); c.set_source(g); c.paint(); c.restore()
def box(x,y,w,h):                                                     # planter, isometric
    poly([(x,y),(x+w,y+w*.5),(x+w,y+w*.5+h),(x,y+h)],(.24,.36,.34),5); poly([(x,y),(x+w,y+w*.5),(x+w+34,y+w*.5-17),(x+34,y-17)],(.30,.44,.38),5)
    for i in range(4): q=x+16+i*(w)/3.4; c.arc(q+14,y-14+(q-x)*.5,24,0,7); c.set_source_rgb(.36,.55,.34); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
box(330,590,90,34)
def rail(p,q,n):
    for i in range(n+1): t=i/n; x=p[0]+(q[0]-p[0])*t; y=p[1]+(q[1]-p[1])*t; c.move_to(x,y); c.line_to(x,y-58); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for dy in (58,34): c.move_to(p[0],p[1]-dy); c.line_to(q[0],q[1]-dy); c.set_line_width(7 if dy==58 else 4); c.stroke()
def bulbs(p,q,sag,n):
    f=lambda t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t+sag*4*t*(1-t)); c.move_to(*p); [c.line_to(*f(i/30)) for i in range(31)]; c.set_source_rgb(.33,.25,.13); c.set_line_width(5); c.stroke()
    for i in range(n):
        x,y=f((i+.5)/n); y+=9; g=cairo.RadialGradient(x,y,4,x,y,58); g.add_color_stop_rgba(0,1,.8,.4,.65); g.add_color_stop_rgba(1,1,.8,.4,0); c.set_source(g); c.arc(x,y,58,0,7); c.fill(); c.arc(x,y,12,0,7); c.set_source_rgb(1,.90,.58); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
def post(x,y,h): c.move_to(x,y); c.line_to(x,y-h); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
rail((1212,606),(880,452),6); rail((190,600),(520,462),6)
t=cv2.imread(H+'/own_2b.png'); P=[(28,740),(40,640),(90,580),(180,572),(250,640),(330,640),(474,745),(484,745),(500,640),(560,558),(720,550),(850,600),(862,760),(850,880),(905,960),(1005,915),(1020,700),(1140,635),(1290,720),(1306,870),(1290,940),(1390,980),(1425,1120),(1400,1230),(1345,1290),(1362,1760),(1240,1822),(1170,1822),(970,1870),(850,1910),(680,1930),(500,1905),(390,1870),(200,1820),(3,1760),(33,1290),(130,1190),(160,960),(62,1080)]
m=np.zeros(t.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(P)],255); K=.225; tt=cv2.resize(t,None,fx=K,fy=K,interpolation=cv2.INTER_AREA); mm=cv2.resize(m,None,fx=K,fy=K,interpolation=cv2.INTER_AREA)
q=np.dstack([(tt*(mm[...,None]/255.)).astype(np.uint8),mm]).copy(); G=cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,q.shape[1],q.shape[0],q.shape[1]*4)
c.save(); c.translate(735,752); c.scale(1,.3); c.arc(0,0,175,0,7); c.restore(); c.set_source_rgba(.15,.08,.12,.4); c.fill()
c.set_source_surface(G,735-684*K,762-1930*K); c.paint()
post(1190,612,250); post(275,612,250); bulbs((690,330),(275,365),30,6); bulbs((690,330),(1190,365),30,7)
rail((190,612),(732,882),9); rail((732,882),(1232,622),9)
S.flush(); cv2.imwrite(D+'E03_6_darbinis_kadras.png',b[...,:3]); cv2.imwrite('/home/claude/ag/out/e03/tmp/ab.png',b[350:1500,:,:3])
