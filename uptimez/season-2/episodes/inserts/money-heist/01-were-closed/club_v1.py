"""The "closed" club that is full (Tomas, /grill-me 31 Dec 15:49): Noir 3's hat men (alley_on3.shadow_man's cut) and ladies as burgundy shadows round Dad's card table."""
import we_closed_board_v2 as B, we_closed_stills_v1 as A, cv2, numpy as np, math, random, cairo
from board_v5 import dad,clip,lay,S as OLD,LAB
from board_v3 import bub
from we_closed_stills_v1 import W,H,OUT,INK,surf,over,fs,rr
P2=2*math.pi; SH=(.13,.035,.065); FAR=(.20,.05,.09); RIM=(.86,.42,.22)
def base(c,col): c.set_source_rgb(*col); c.paint()
def glow(im,x,y,r,col,a):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r))[...,None]*a; return im+(np.array(col[::-1])*255-im*.35)*g
def cone(im,x,y,x0,x1,yb,a=.22):
    m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32([[x-70,y],[x+70,y],[x1,yb],[x0,yb]])],1.); m=cv2.GaussianBlur(m,(0,0),26); f=np.linspace(1.15,.55,H)[:,None]; return im+(np.array([150,215,255.])-im*.2)*(m*f*a)[...,None]
def smoke(im,seed,ys,a=.10):
    r=np.random.RandomState(seed); m=np.zeros((H//8,W//8),np.float32)
    for i in range(16): cv2.ellipse(m,(int(r.randint(0,W//8)),int((ys+r.randint(-150,150))/8)),(int(r.randint(14,44)),int(r.randint(3,8))),float(r.randint(-12,12)),0,360,float(r.uniform(.3,1)),-1)
    m=cv2.resize(cv2.GaussianBlur(m,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC); return im+(200-im*.5)*(m*a)[...,None]
def hall(k=1.,b=1.):
    """the hall: curtains, a lit bar at the back, neon"""
    s,c=surf(); base(c,(.10,.03,.06))
    for i in range(14): x=i*86-30; c.rectangle(x,0,43,1300); c.set_source_rgb(.15,.04,.08); c.fill()
    for y in (470,560): c.set_line_width(26); c.set_source_rgba(.95,.15,.35,.22); c.move_to(0,y); c.line_to(W,y); c.stroke(); c.set_line_width(9); c.set_source_rgb(1,.28,.46); c.move_to(0,y); c.line_to(W,y); c.stroke()
    rr(c,330,640,720,300,14); fs(c,(.30,.12,.08),9); rnd=random.Random(5)
    for y in (770,915):
        c.rectangle(344,y,692,12); c.set_source_rgb(.62,.34,.16); c.fill()
        for i in range(15): x=362+i*45; h=58+rnd.random()*44; c.set_source_rgb(*rnd.choice([(.55,.30,.12),(.30,.42,.30),(.70,.46,.16),(.42,.12,.14)])); c.rectangle(x,y-h,24,h); c.fill(); c.rectangle(x+8,y-h-20,8,22); c.fill()
    return A.arr(s)[...,:3].astype(np.float32)*b
def person(c,x,y,s,kind="hat",up=False,col=SH,rim=RIM,cig=True,flip=False):
    """a shadow from the waist up, waist at y"""
    c.save(); c.translate(x,y); c.scale(-s if flip else s,s); c.set_line_join(1); c.set_line_cap(1)
    def shape(f,w=0):
        f(); c.set_source_rgb(*rim); c.save(); c.translate(0,-5); f(); c.fill(); c.restore(); f(); c.set_source_rgb(*col); c.fill()
    def arm(sx):
        for co,dy in ((rim,-5),(col,0)):
            c.set_source_rgb(*co); c.set_line_width(46 if kind!="lady" else 28)
            if up: c.move_to(sx*(84 if kind!="lady" else 52),-190+dy); c.line_to(sx*150,-270+dy); c.line_to(sx*146,-430+dy); c.stroke(); c.arc(sx*146,-466+dy,27 if kind!="lady" else 20,0,P2); c.fill(); c.set_line_width(12)
            if up:
                for a in (-.5,-.17,.17,.5): c.move_to(sx*146,-470+dy); c.line_to(sx*146+56*math.sin(a),-470-56*math.cos(a)+dy); c.stroke()
            else: c.move_to(sx*(84 if kind!="lady" else 52),-180+dy); c.line_to(sx*122,-70+dy); c.line_to(sx*34,-22+dy); c.stroke()
    if kind=="lady":
        def body(): c.new_path(); c.move_to(-62,20); c.curve_to(-52,-60,-84,-130,-70,-190); c.curve_to(-50,-222,-20,-214,-15,-262); c.line_to(15,-262); c.curve_to(20,-214,50,-222,70,-190); c.curve_to(84,-130,52,-60,62,20); c.close_path()
        def head(): c.new_path(); c.arc(0,-312,50,0,P2); c.close_path(); c.new_sub_path(); c.arc(18,-372,34,0,P2); c.close_path()
        shape(body); shape(head); c.set_line_width(9); c.set_source_rgb(*rim); c.move_to(34,-392); c.curve_to(60,-450,100,-470,126,-452); c.stroke(); arm(-1); arm(1)
        c.set_source_rgb(.95,.72,.25); [ (c.arc(sx*50,-284,7,0,P2),c.fill()) for sx in (-1,1)]
        if cig and not up: c.set_line_width(5); c.set_source_rgb(.9,.8,.6); c.move_to(-26,-292); c.line_to(-104,-322); c.stroke(); c.arc(-108,-323,8,0,P2); c.set_source_rgb(1,.45,.12); c.fill()
    else:
        def body(): c.new_path(); c.move_to(-118,20); c.line_to(-122,-150); c.curve_to(-116,-206,-60,-214,-30,-236); c.line_to(30,-236); c.curve_to(60,-214,116,-206,122,-150); c.line_to(118,20); c.close_path()
        def head(): c.new_path(); c.arc(0,-290,56,0,P2); c.close_path()
        def hat():
            c.new_path(); c.save(); c.translate(0,-326); c.scale(1,.17); c.arc(0,0,104,0,P2); c.restore(); c.close_path(); c.new_sub_path(); c.move_to(-60,-326); c.line_to(-50,-402); c.curve_to(-30,-420,-12,-398,0,-398); c.curve_to(12,-398,30,-420,50,-402); c.line_to(60,-326); c.close_path()
        shape(body); shape(head)
        if kind=="hat": shape(hat)
        arm(-1); arm(1)
        if cig: c.set_line_width(13); c.set_source_rgb(.34,.18,.10); c.move_to(-34,-262); c.line_to(-84,-254); c.stroke(); c.arc(-88,-253,11,0,P2); c.set_source_rgb(1,.42,.10); c.fill()
    c.restore()
def card(c,x,y,a,s=1.,face=None):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); rr(c,-26,-37,52,74,8); fs(c,(.98,.96,.90) if face else (.66,.10,.16),5)
    if face: c.set_source_rgb(*((.78,.08,.12) if face=="r" else (.1,.08,.1))); c.move_to(0,-20); c.line_to(16,0); c.line_to(0,20); c.line_to(-16,0); c.close_path(); c.fill()
    c.restore()
def chips(c,x,y,n,col,s=1.):
    for i in range(n): c.save(); c.translate(x,y-i*12*s); c.scale(s,s*.42); c.arc(0,0,32,0,P2); c.restore(); fs(c,col,5)
def felt(c,y0,ed=46):
    """the table seen from the seat, its near edge"""
    c.new_path(); c.move_to(-40,y0+50); c.curve_to(200,y0,880,y0,W+40,y0+50); c.line_to(W+40,H+20); c.line_to(-40,H+20); c.close_path(); fs(c,(.08,.36,.22),9)
def lamp(c,x,y): c.set_source_rgb(*INK); c.set_line_width(9); c.move_to(x,-10); c.line_to(x,y-60); c.stroke(); c.new_path(); c.move_to(x-40,y-64); c.line_to(x+40,y-64); c.line_to(x+130,y); c.line_to(x-130,y); c.close_path(); fs(c,(.10,.40,.26),9); c.rectangle(x-108,y-3,216,12); c.set_source_rgb(1,.93,.66); c.fill()
def table_front(im,y0,cards=True):
    s,c=surf(); felt(c,y0)
    if cards:
        for x,y,a,f in ((190,y0+110,-.25,None),(236,y0+104,.05,None),(820,y0+120,.3,"r"),(880,y0+132,.5,"b")): card(c,x,y,a,1.3,f)
        chips(c,400,y0+150,5,(.80,.14,.18),1.2); chips(c,480,y0+168,3,(.93,.75,.25),1.2); chips(c,690,y0+146,6,(.20,.28,.52),1.2)
    c.new_path(); c.move_to(-40,y0+270); c.curve_to(200,y0+330,880,y0+330,W+40,y0+270); c.line_to(W+40,y0+350); c.curve_to(880,y0+410,200,y0+410,-40,y0+350); c.close_path(); fs(c,(.46,.22,.13),9)
    c.new_path(); c.move_to(-40,y0+350); c.curve_to(200,y0+410,880,y0+410,W+40,y0+350); c.line_to(W+40,H+20); c.line_to(-40,H+20); c.close_path(); fs(c,(.17,.06,.05),9); return over(im,s)
def ppl(im,L,**k):
    s,c=surf()
    for p in L: person(c,*p[:3],kind=p[3],flip=p[4] if len(p)>4 else False,cig=p[5] if len(p)>5 else True,**k)
    return over(im,s)
S={}
# 2, 4: the door. Dad in the lamp's light, one cigar in the dark
im=hall(b=.42); s,c=surf(); person(c,1030,1120,.95,"hat",col=(.045,.014,.03),rim=(.30,.11,.09)); im=over(im,s); im=glow(im,946,880,40,(1,.45,.1),.75)
s,c=surf(); lamp(c,540,190); im=cone(over(im,s),540,196,60,1020,1500,.20); im=lay(im,dad("dad_A"),.98,540-1288*.98,430-140*.98); im=table_front(im,1400)
w=70; d=A.door(); im[:,:w]=cv2.resize(d[:,:540],(w,H))*.5; im[:,W-w:]=cv2.resize(d[:,540:],(w,H))*.5; S[2]=im; S[4]=bub(im.copy(),"No.",(56,190),(168,300))
# 6: the window, from below: two shadows behind him
s,c=surf(); base(c,(.10,.03,.06))
for i in range(12): c.new_path(); c.move_to(540+(i-6)*150,-10); c.line_to(540+(i-5.5)*150,-10); c.line_to(540+(i-5.5)*64,900); c.line_to(540+(i-6)*64,900); c.close_path(); c.set_source_rgb(.15,.04,.08); c.fill()
im=over(A.arr(s)[...,:3].astype(np.float32),surf()[0]); s,c=surf(); lamp(c,540,330); im=over(im,s); im=cone(im,540,336,-60,1140,1700,.24)
im=ppl(im,[(250,1120,1.6,"hat"),(822,1075,1.6,"lady",True)]); im=smoke(im,3,560,.16); im=lay(im,dad("dad_B"),1.05,540-1288*1.05,420-160*1.05); s,c=surf()
for x,y,ww,hh in ((0,0,W,120),(0,0,74,H),(W-74,0,74,H),(0,1690,W,300)): c.rectangle(x,y,ww,hh); fs(c,(.17,.15,.18),11)
S[6]=bub(over(im,s),"No.",(56,120),(176,318))
# 7: from the rope: the whole table
s,c=surf(); base(c,(.27,.06,.10))
for r in (900,700): c.set_line_width(18); c.set_source_rgb(.40,.12,.13); c.arc(540,1230,r,0,P2); c.stroke()
im=A.arr(s)[...,:3].astype(np.float32); C=dad("dad_C"); k=.80; ox,oy=-432,40; im=lay(im,C,k,ox,oy)
def top(c,x,y,a,kind,SH=SH,hair=None,skin=None):
    c.save(); c.translate(x,y); c.rotate(a)
    for sx in (-1,1): c.set_line_width(44 if kind=="hat" else 26); c.set_line_cap(1); c.set_source_rgb(*SH); c.move_to(sx*96,-10); c.line_to(sx*92,-110); c.line_to(sx*30,-150); c.stroke()
    c.save(); c.scale(1.5 if kind=="hat" else 1.15,.62); c.arc(0,0,92,0,P2); c.restore(); fs(c,SH,7)
    if hair is not None:                                       # a real guest: coat SH, hair or bald crown, hands
        for sx in (-1,1): c.arc(sx*30,-150,19,0,P2); fs(c,skin,5)
        c.arc(0,-12,58,0,P2); fs(c,hair,7)
        if kind=="bald": c.arc(0,-18,40,0,P2); fs(c,skin,5)
        if kind=="lady": c.arc(0,22,30,0,P2); fs(c,hair,6)
    elif kind=="hat": c.arc(0,-12,84,0,P2); fs(c,(.21,.07,.10),7); c.save(); c.scale(.82,1); c.arc(0,-12,48,0,P2); c.restore(); fs(c,(.13,.04,.07),7)
    else: c.arc(0,-14,56,0,P2); fs(c,(.24,.08,.10),7); c.arc(0,26,30,0,P2); fs(c,(.24,.08,.10),7)
    for j,q in enumerate((-.3,0,.3)): card(c,(j-1)*24,-196+abs(j-1)*6,q,.95,"rb"[j%2])
    c.restore()
s,c=surf(); c.save(); c.translate(540,1250); c.scale(1,.86); c.arc(0,0,500,0,P2); c.restore(); fs(c,(.46,.22,.13),11); c.save(); c.translate(540,1250); c.scale(1,.86); c.arc(0,0,456,0,P2); c.restore(); fs(c,(.08,.38,.23),9)
for p in ((975,1080,-1.25,"lady"),(960,1450,-2.1+.75,"hat"),(640,1720,.12-0,"hat"),(255,1690,.45,"lady"),(75,1370,1.35,"hat")): top(c,*p)
for x,y,a in ((560,1200,.3),(610,1230,-.4),(520,1250,1.1),(590,1280,.1),(640,1180,.9)): c.save(); c.translate(x,y); c.rotate(a); rr(c,-50,-25,100,50,5); fs(c,(.52,.70,.46),5); c.arc(0,0,13,0,P2); c.set_source_rgb(.30,.48,.28); c.fill(); c.restore()
for x,y,col in ((700,1290,(.80,.14,.18)),(740,1330,(.93,.75,.25)),(470,1350,(.20,.28,.52)),(430,1310,(.80,.14,.18)),(690,1350,(.20,.28,.52))): c.arc(x,y,24,0,P2); fs(c,col,5); c.arc(x,y,12,0,P2); c.set_source_rgba(1,1,1,.35); c.fill()
im=over(im,s); G=C.copy(); yy,xx=np.mgrid[0:G.shape[0],0:G.shape[1]]; G[...,3]*=((xx<1040)|((xx<1092)&(yy>960)))&(yy>700); im=lay(im,G,k,ox,oy)
im=glow(im*.86,540,1180,420,(1,.86,.58),.16); im=smoke(im,8,900,.10)
s,c=surf(); c.move_to(985,-20); c.line_to(1065,-20); c.line_to(1034,470); c.line_to(1016,470); c.close_path(); fs(c,(.85,.64,.34),7); S[7]=over(im,s)
# 9, 10: the shot; everybody
def shot(i,word,ang,up):
    im=hall(b=1.45 if up else .9); fr=(.34,.09,.13) if up else FAR; rm=(1,.74,.36) if up else RIM
    if not up: im=ppl(im,[(520,1200,.72,"hat"),(800,1200,.70,"hat")],col=FAR,rim=(.46,.20,.14))
    s,c=surf(); lamp(c,560,300); im=over(im,s); im=cone(im,560,306,-40,1160,1500,.20)
    im=ppl(im,[(425,1350,1.22,"lady",True),(690,1350,1.22,"hat"),(965,1350,1.22,"hat")],up=up,rim=rm); im=smoke(im,5,760,.14)
    if up: im=glow(im,820,1010,130,(1,.80,.40),.5)
    im=table_front(im,1310); im=lay(im,clip(i),.62,-245,650); s,c=surf()
    c.rectangle(-20,1306,330,40); im=im
    im=B.closed_sign(im,938,1010 if not up else 840,.92,word,ang); s,c=surf()
    if up:
        rnd=random.Random(4)
        for x,y,t in ((330,560,.4),(470,470,1.2),(560,610,2.),(400,690,.9),(660,500,.2),(800,590,1.7),(930,520,.6),(1020,660,2.4),(640,730,1.1)): card(c,x,y,t,.95,rnd.choice(["r","b","b",None]))
    im=over(im,s); s,c=surf()
    for x,y,k,kd in ((150,2060,2.0,"hat"),(930,2080,1.9,"lady")): person(c,x,y,k,kd,up=False,col=(.06,.018,.035),rim=(.40,.16,.12),cig=False)
    return over(im,s)
S[9]=shot(8,"OPEN",0,False); S[10]=shot(10,"CLOSED",-.2,True)
if __name__=="__main__":
    T=[]
    for i in (2,4,6,7,9,10):
        v=np.clip(S[i],0,255).astype(np.uint8); cv2.imwrite(OUT+"c%02d.png"%i,v); t=cv2.resize(v,(540,960),interpolation=cv2.INTER_AREA); g=np.full((1012,556,3),255,np.uint8); g[46:1006,8:548]=t; cv2.putText(g,"%d   %s s"%(i,LAB[i-1]),(12,34),0,.9,(30,30,30),2,cv2.LINE_AA); T.append(g)
    cv2.imwrite(OUT+"We_Closed_klubas_v1.png",np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]))
