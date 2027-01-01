"""The club's four empty sets and the flip sign (31 Dec 15:59: "reikia pasiruosti dekoracijas atskirai"). bash fetch.sh; python3 sets_v1.py"""
import we_closed_stills_v1 as A, cv2, numpy as np, math, random, cairo
from club_v1 import felt,lamp,chips,card
from we_closed_stills_v1 import W,H,OUT,INK,surf,over,fs,rr
P2=2*math.pi; D=OUT+"dekoracijos/"
GOLDC=(.80,.58,.22); WOOD=(.42,.19,.11); WOODD=(.27,.11,.08); RED=(.44,.07,.13); REDD=(.33,.05,.10); WALL=(.25,.07,.11)
def img(s): return A.arr(s)[...,:3].astype(np.float32)
def curtain(c,x0,x1,y1,n,tie=None):
    w=(x1-x0)/n
    for i in range(n):
        x=x0+i*w; c.new_path(); c.move_to(x,-10); c.line_to(x+w,-10); c.curve_to(x+w+6,y1*.4,x+w-6,y1*.7,x+w,y1); c.curve_to(x+w*.7,y1+14,x+w*.3,y1+14,x,y1); c.curve_to(x-6,y1*.7,x+6,y1*.4,x,-10); c.close_path(); fs(c,RED if i%2 else REDD,6)
    c.new_path(); c.move_to(x0,-10); c.line_to(x1,-10)
    m=max(2,int(n/2)); q=(x1-x0)/m; c.line_to(x1,150)
    for i in range(m): x=x1-i*q; c.curve_to(x-q*.25,235,x-q*.75,235,x-q,150)
    c.close_path(); fs(c,(.52,.09,.15),8); c.set_line_width(9); c.set_source_rgb(*GOLDC)
    for i in range(m): x=x1-i*q; c.move_to(x,150); c.curve_to(x-q*.25,235,x-q*.75,235,x-q,150); c.stroke()
def panel(c,x,y,w,h): rr(c,x,y,w,h,6); fs(c,WOOD,8); rr(c,x+26,y+26,w-52,h-52,6); fs(c,WOODD,6)
def bar(c,x,y,w,h,seed=5):
    rr(c,x-26,y-40,w+52,h+66,16); fs(c,WOOD,10); c.set_line_width(8); c.set_source_rgb(*GOLDC); rr(c,x-8,y-22,w+16,h+30,10); c.stroke(); rr(c,x,y,w,h,6); fs(c,(.62,.34,.14),6)
    rnd=random.Random(seed); n=3; q=h/n
    for j in range(n):
        yb=y+(j+1)*q-12; xx=x+18
        while xx<x+w-40:
            bw=22+rnd.random()*16; bh=q*(.42+rnd.random()*.22); col=rnd.choice([(.20,.36,.26),(.60,.22,.12),(.86,.62,.24),(.26,.12,.12),(.34,.46,.50)]); rr(c,xx,yb-bh,bw,bh,5); fs(c,col,4); c.rectangle(xx+bw*.32,yb-bh-q*.16,bw*.36,q*.17); fs(c,col,4); c.rectangle(xx+3,yb-bh*.62,bw-6,bh*.28); c.set_source_rgb(.94,.88,.70); c.fill(); xx+=bw+12
        c.rectangle(x,yb,w,14); fs(c,WOODD,5)
def sconce(c,x,y):
    c.rectangle(x-7,y,14,64); fs(c,GOLDC,5); c.new_path(); c.move_to(x-42,y+6); c.line_to(x+42,y+6); c.line_to(x+26,y-56); c.line_to(x-26,y-56); c.close_path(); fs(c,(1,.86,.52),7)
def neon(c,x0,x1):
    for y in (300,352): c.set_line_cap(1); c.set_line_width(22); c.set_source_rgba(.95,.18,.36,.30); c.move_to(x0,y); c.line_to(x1,y); c.stroke(); c.set_line_width(10); c.set_source_rgb(1,.30,.46); c.move_to(x0,y); c.line_to(x1,y); c.stroke()
    c.set_line_cap(0)
def table(c,y0,stuff=True):
    felt(c,y0); c.set_line_width(5); c.set_source_rgba(.75,.86,.45,.65); c.move_to(-10,y0+96); c.curve_to(220,y0+50,860,y0+50,W+10,y0+96); c.stroke()
    if stuff:
        card(c,175,y0+140,-.3,1.35); card(c,226,y0+132,0,1.35); card(c,850,y0+150,.25,1.35,"r"); card(c,912,y0+160,.45,1.35,"b"); chips(c,395,y0+180,5,(.80,.14,.18),1.25); chips(c,480,y0+202,3,(.93,.75,.25),1.25); chips(c,690,y0+176,6,(.20,.28,.52),1.25)
    for a,b,col in ((290,366,(.50,.24,.13)),(366,392,GOLDC)): c.new_path(); c.move_to(-40,y0+a); c.curve_to(200,y0+a+60,880,y0+a+60,W+40,y0+a); c.line_to(W+40,y0+b); c.curve_to(880,y0+b+60,200,y0+b+60,-40,y0+b); c.close_path(); fs(c,col,8)
    c.new_path(); c.move_to(-40,y0+392); c.curve_to(200,y0+452,880,y0+452,W+40,y0+392); c.line_to(W+40,H+20); c.line_to(-40,H+20); c.close_path(); fs(c,(.24,.09,.07),8)
def axle(c,x0,x1,y):
    for x in (x0,x1): rr(c,x-20,y-52,40,104,8); fs(c,GOLDC,8)
    c.rectangle(x0,y-9,x1-x0,18); fs(c,(.93,.74,.34),7); [ (c.arc(x,y,19,0,P2),fs(c,(.93,.74,.34),7)) for x in (x0,x1)]
def sign(im,x,y,s,t,hole=False):
    """the flip sign on its axle; t 0 OPEN .. 1 CLOSED (180 degrees)"""
    q=math.cos(math.pi*t); word="OPEN" if q>0 else "CLOSED"; k=max(abs(q),.06); g,c=surf(); c.translate(x,y); c.scale(s,s*k); rr(c,-190,-78,380,156,18); fs(c,(.97,.94,.86),10); rr(c,-172,-60,344,120,10); c.set_line_width(6); c.set_source_rgb(.72,.08,.12); c.stroke()
    c.select_font_face("Lilita One"); c.set_font_size(98 if word=="OPEN" else 84); e=c.text_extents(word); c.move_to(-e.width/2-e.x_bearing,34); c.set_source_rgb(.72,.08,.12); c.show_text(word)
    if hole and word=="CLOSED": c.new_path(); c.arc(150,-44,11,0,P2); fs(c,(.10,.05,.06),5)
    return over(im,g)
def set_front(tab=True):
    s,c=surf(); c.set_source_rgb(*WALL); c.paint(); neon(c,240,840); bar(c,250,470,580,520); curtain(c,-20,190,1420,5); curtain(c,890,1100,1420,5); 
    c.rectangle(-20,1130,W+40,400); fs(c,WOODD,8); lamp(c,540,170); im=img(s)
    if tab: s,c=surf(); table(c,1400); im=over(im,s)
    return im
def set_window():
    s,c=surf(); c.set_source_rgb(.20,.06,.10); c.paint(); vx,vy=540,1500
    def P(x,y,k): return (vx+(x-vx)*k,vy+(y-vy)*k)
    for i in range(-6,7):
        c.new_path(); [ (c.move_to if j==0 else c.line_to)(*p) for j,p in enumerate((P(540+i*210-90,-300,1.),P(540+i*210+90,-300,1.),P(540+i*210+90,-300,.62),P(540+i*210-90,-300,.62)))]; c.close_path(); fs(c,WOOD if i%2 else WOODD,7)
    y=P(0,-300,.62)[1]; c.rectangle(-20,y-14,W+40,44); fs(c,GOLDC,8); c.rectangle(-20,y+30,W+40,H); fs(c,WALL,8)
    curtain2=((-20,250),(830,1100))
    for a,b in curtain2:
        for i in range(5): w=(b-a)/5; c.rectangle(a+i*w,y+30,w,H); fs(c,RED if i%2 else REDD,6)
    for yy in (y+120,y+176): c.set_line_width(22); c.set_source_rgba(.95,.18,.36,.30); c.move_to(270,yy+30); c.line_to(540,yy); c.line_to(810,yy+30); c.stroke(); c.set_line_width(10); c.set_source_rgb(1,.30,.46); c.move_to(270,yy+30); c.line_to(540,yy); c.line_to(810,yy+30); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(12); c.move_to(540,-10); c.line_to(540,150); c.stroke(); c.new_path(); c.move_to(480,140); c.line_to(600,140); c.line_to(720,250); c.line_to(360,250); c.close_path(); fs(c,(.10,.40,.26),9); c.save(); c.translate(540,252); c.scale(1,.26); c.arc(0,0,180,0,P2); c.restore(); fs(c,(1,.91,.62),9)
    return img(s)
CH=((985,1040,-1.2),(985,1470,-1.95+.55),(620,1735,.12),(215,1665,.5),(85,1290,1.45))
def set_top():
    s,c=surf(); c.set_source_rgb(.40,.08,.13); c.paint(); c.set_line_width(5); c.set_source_rgba(.62,.20,.18,.75)
    for i in range(-3,16):
        for j in range(-1,20): x=i*120+(60 if j%2 else 0); y=j*104; c.new_path(); c.move_to(x,y-42); c.line_to(x+42,y); c.line_to(x,y+42); c.line_to(x-42,y); c.close_path(); c.stroke()
    c.save(); c.translate(556,1276); c.scale(1,.86); c.arc(0,0,540,0,P2); c.restore(); c.set_source_rgba(0,0,0,.35); c.fill()
    for x,y,a in CH: c.save(); c.translate(x,y); c.rotate(a); rr(c,-92,-60,184,140,34); fs(c,(.62,.12,.17),9); rr(c,-104,62,208,44,20); fs(c,WOOD,9); c.restore()
    for r,col in ((500,(.50,.24,.13)),(462,GOLDC),(446,(.08,.40,.25))): c.save(); c.translate(540,1250); c.scale(1,.86); c.arc(0,0,r,0,P2); c.restore(); fs(c,col,9)
    c.save(); c.translate(540,1250); c.scale(1,.86); c.arc(0,0,330,0,P2); c.restore(); c.set_line_width(6); c.set_source_rgba(.75,.86,.45,.65); c.stroke()
    for x,y,a in ((545,1200,.3),(610,1230,-.4),(505,1255,1.1),(590,1290,.1),(655,1190,.9)): c.save(); c.translate(x,y); c.rotate(a); rr(c,-54,-27,108,54,5); fs(c,(.55,.74,.48),5); c.arc(0,0,14,0,P2); c.set_source_rgb(.28,.48,.28); c.fill(); c.restore()
    for x,y,col in ((715,1290,(.80,.14,.18)),(752,1336,(.93,.75,.25)),(420,1350,(.20,.28,.52)),(376,1305,(.80,.14,.18)),(700,1352,(.20,.28,.52))): c.arc(x,y,27,0,P2); fs(c,col,5); c.arc(x,y,14,0,P2); c.set_source_rgba(1,1,1,.4); c.fill()
    c.arc(330,1420,36,0,P2); fs(c,(.75,.78,.80),6); c.arc(330,1420,22,0,P2); fs(c,(.35,.33,.35),4)
    return img(s)
def set_side(tab=True,ax=True):
    s,c=surf(); c.set_source_rgb(*WALL); c.paint(); neon(c,40,610); bar(c,230,470,330,430,seed=9); curtain(c,-20,170,1330,4)
    c.rectangle(650,-20,W,H); fs(c,(.36,.10,.15),10); c.rectangle(650,-20,26,H); fs(c,GOLDC,7); c.rectangle(-20,1130,W+40,400); fs(c,WOODD,8); lamp(c,430,170)
    if ax: axle(c,742,1054,1095)
    im=img(s)
    if tab: s,c=surf(); table(c,1320); im=over(im,s)
    return im
def set_sign():
    s,c=surf(); c.set_source_rgb(.36,.10,.15); c.paint(); c.set_line_width(6); c.set_source_rgb(.30,.08,.13)
    for x in range(-20,W+90,135): c.move_to(x,0); c.line_to(x,H); c.stroke()
    c.rectangle(-20,1560,W+40,400); fs(c,WOODD,9); c.rectangle(-20,1536,W+40,30); fs(c,GOLDC,8); sconce(c,150,420); sconce(c,930,420); axle(c,90,990,880); return img(s)
if __name__=="__main__":
    N={"1_Durys_priekis":set_front(),"2_Langas_is_apacios":set_window(),"3_Virve_is_virsaus":set_top(),"4_Suvis_is_sono":set_side(),"5_Zenklas_is_arti":set_sign()}
    T=[]
    for k,v in N.items():
        v=v.clip(0,255).astype(np.uint8); cv2.imwrite(D+"Klubas_"+k+".png",v); t=np.full((760,416,3),255,np.uint8); t[42:753,8:408]=cv2.resize(v,(400,711),interpolation=cv2.INTER_AREA); cv2.putText(t,k,(8,30),0,.72,(30,30,30),2,cv2.LINE_AA); T.append(t)
    cv2.imwrite(OUT+"Klubo_dekoracijos_v1.png",np.hstack(T))
