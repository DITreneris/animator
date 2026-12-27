from stage import *
W_,H_=1080,1920
def shot(fn,label,z=1.,cx=540,cy=960):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W_,H_); c=cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy); fn(c); bar(c,label); return s
def room(c,**k): wall(c); holder(c,k.pop('tube',True)); doorway(c,**k); toilet(c)
SH=lambda q:(HXX+q*82*1.1*HS,)
def arm(k,at,ang,side,mir=False,cuff=False,z=1.,k_=1.):
    def f(c,sh): w,a=sleeve(c,sh,at,side,cuff,k_*STR); hand(c,k,w,a if ang is None else follow(a,ang),mir,z)
    return f
L0=knee(-1); R0=knee(1)
TAKE=(150,25)                                   # the robot's arm up beside its head, on his side: he sees the square, nothing covers a face
TAKE=(150,25); C0=cover(-1); C1=cover(1)
POINT=arm('point',(474,1296),-.62,1,True,True,k_=.72)
HOLDP=(10,120); OUT=arm('palm',(474,1290),-.06,1,True,k_=.72)                # his polite open hand
def right_roll(c,x,rad,pose=HOLDP):
    p=rh(1,pose,x); roll(c,p[0]+4,p[1]-6,rad,106,rot=.04); mitt(c,(p[0]-16,p[1]+(30 if rad>40 else 12)),1); return pose
def take(c,X,rot,s=114): p=rh(-1,TAKE,X); sheet(c,p[0]-22,p[1]-80,s,rot,.05); mitt(c,p,-1)
def tube_r(c,X): p=rh(1,(2,145),X); roll(c,p[0]+2,p[1]-26,25,110,rot=pi/2-.15); mitt(c,(p[0],p[1]+6),1)
SHOW=(91,-138)

def f1(c): SCR[0]=True; room(c,closed=True); hoody(c,'nervous',(C0,POINT),gaze=16); sweat(c,86,700,.9)
def f2(c): SCR[0]=False; room(c,closed=True); hoody(c,'aghast',(C0,POINT),gaze=16); sweat(c,398,800)
def hug(c,X,tilt=0):
    P=(35,-125); robot(c,'happy',(P,P),turn=-.2,x=X,tilt=tilt); roll(c,X+6,1404,92,150)
    for q in(-1,1): p=rh(q,P,X); mitt(c,(p[0]+q*26,p[1]+10),q)
def f3(c): room(c); hoody(c,'embarrassed',(C0,C1),gaze=14); hug(c,872); sweat(c,86,700,.9)                   # caught
def f4(c): room(c); hoody(c,'relieved',(C0,arm('palm',(478,1140),-.12,1,True))); hug(c,872,6)
def f5(c):
    X=842; room(c); hoody(c,'confused',(C0,OUT),gaze=16)
    robot(c,'focus',(TAKE,HOLDP),turn=-.12,tilt=7,x=X); take(c,X,-.10); right_roll(c,X,88); sheet(c,985,690,104,.7,.12,.2)
def f6(c):
    X=842; a=.10; room(c,pile=150); hoody(c,'determined',(C0,arm('reach',leaned((548,980),a),-.62-a,1,True)),gaze=16,lean=a)
    robot(c,'happy',((165,10),HOLDP),turn=.1,tilt=8,x=X); p=rh(-1,(165,10),X); sheet(c,p[0]+34,p[1]-92,120,.30,.10); mitt(c,p,-1); right_roll(c,X,78)
    swish(c,((650,960),(650,930),(654,905),(664,880)),((622,950),(622,915),(628,888),(640,862)))
def f7(c):
    X=862; a=.15; room(c,pile=560,fly=((800,520,100,-.4,.12,.2),(1000,600,100,.6,.12,0),(900,700,96,-.7,.12,0),(1020,800,96,.3,.12,.2),(790,770,92,.8,.12,0)))
    hoody(c,'panic',(C0,arm('reach',leaned((556,960),a),-.80-a,1,True)),gaze=14,lean=a); sweat(c,150,650); sweat(c,112,760,.8)
    robot(c,'wide',(TAKE,HOLDP),turn=0,tilt=9,x=X); take(c,X,-.3,106); right_roll(c,X,48)
def rays(c,x,y,r0,r1,n=9,w=9,a=.36):
    for i in range(n): t=-pi/2+(i-n//2)*a; c.move_to(x+cos(t)*r0,y+sin(t)*r0); c.line_to(x+cos(t)*r1,y+sin(t)*r1); c.set_source_rgb(*hx('ffb400')); c.set_line_width(w); c.stroke()
def f8(c):
    X=850; room(c,pile=740); robot(c,'happy',(TAKE,HOLDP),turn=-.1,tilt=5,x=X); p=rh(-1,TAKE,X); rays(c,p[0]-20,p[1]-84,92,122); take(c,X,-.04,120); right_roll(c,X,25)
def f9(c):
    X=884; room(c,pile=740); hoody(c,'starstruck',(C0,OUT),gaze=0)
    robot(c,'happy',(SHOW,(2,145)),turn=-.35,tilt=-4,x=X); p=rh(-1,SHOW,X); sheet(c,p[0]+2,p[1]-72,112,-.05,.05); mitt(c,p,-1); tube_r(c,X)
def bg(c): wall(c)
def f10(c):                                                                        # two millimetres
    bg(c); rays(c,800,960,330,400,13,20,.26); limb(c,[(1240,1420),(1010,1200)],120,WHITE); sheet(c,852,980,440,-.05,.05,0,17)
    ell(c,985,1190,110,110); fs(c,WHITE,17); ell(c,905,1120,46,46); fs(c,WHITE,14); hand(c,'point',(2,1010),.02,True,3.0)
def f11(c):
    X=848; room(c,pile=740); hoody(c,'eager',(C0,OUT),gaze=12)
    robot(c,'happy',(TAKE,(2,145)),turn=-.1,tilt=6,talk=.5,x=X); take(c,X,.10); tube_r(c,X)
    swish(c,((716,1300),(700,1270),(688,1240),(680,1200)),((744,1290),(730,1262),(716,1236),(708,1200)))
    bubble(c,("YOU'VE REACHED","YOUR TOKEN LIMIT."),520,560,520,190,(752,1040),(738,0),50)
def pinch(c,w,ang,z,held=None):
    hand(c,'pinchB',w,ang,True,z)
    if held: held()
    hand(c,'pinchF',w,ang,True,z)
def f12(c):                                                                        # the fingers close on nothing
    bg(c); w=(330,1130); limb(c,[(-260,1420),(300,1142)],190,NAVY); c.save(); c.translate(312,1136); c.rotate(-.43); rr(c,-60,-118,96,236,34); fs(c,CUFF,17); c.restore(); pinch(c,w,-.30,3.1)
    for t in(-1.0,-.5,0,.5): x,y=742+cos(t)*70,1000+sin(t)*70; c.move_to(x,y); c.line_to(x+cos(t)*70,y+sin(t)*70); c.set_source_rgb(*hx('3d676d')); c.set_line_width(16); c.stroke()
def grab(w,ang=-.75,z=1.):
    def f(c,sh): sleeve(c,sh,w,1,True,.70)
    return f
def f13(c): w=(505,1140); room(c,pile=740); hoody(c,'deadpan',(C0,grab(w))); pinch(c,w,-.8,1.)
import eva as EV
def eva(c,expr,out=1.,gaze=0,tilt=0,op=0,s=1.34):
    """Eva leans in from behind the left door post; the wall hides the rest of her. out: 0 hidden .. 1"""
    x0,y0,x1,y1=DOOR; c.save(); c.rectangle(x0+4,y0+4,600,y1-y0-4); c.clip(); c.translate(610-230*(1-out),1590); c.rotate(.20*out); EV.eva(c,0,0,s,expr=expr,gaze=gaze,leash=False,cup=False,tilt=tilt,op=op); c.restore()
def wave(c,X=884,eye='happy'):
    W=(96,62); robot(c,eye,(W,(2,145)),turn=-.2,tilt=7,x=X); tube_r(c,X); p=rh(-1,W,X); sheet(c,p[0]-26,p[1]-74,104,-.25,.10,.2); mitt(c,p,-1); return p
def f14(c):                                                                        # goodbye - and Eva's nose round the door post
    room(c,pile=740); eva(c,'notices',.80,gaze=-14); hoody(c,'deadpan',(C0,C1)); p=wave(c)
    swish(c,((p[0]-104,p[1]-36),(p[0]-120,p[1]-70),(p[0]-120,p[1]-100),(p[0]-104,p[1]-132)))
def f15(c):                                                                        # she has seen everything
    room(c,pile=740); eva(c,'impressed',1.,gaze=-14); BLUSH[0]=1.5; hoody(c,'terrified',(C0,C1),gaze=16); BLUSH[0]=1.; sweat(c,86,690); sweat(c,60,800,.8); sweat(c,462,700,.9); wave(c)
def under(c):
    y1=DOOR[3]; c.move_to(DOOR[0],y1); c.line_to(1090,y1); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
def f16(c):
    a=.12; room(c,closed=True); c.save(); c.rectangle(500,DOOR[3],600,300); c.clip(); c.translate(800,1600); c.scale(1,.56); sheet(c,0,0,200,.10,.05,0,9); c.restore(); under(c)
    hoody(c,'hopeful',(C0,arm('reach',leaned((560,1390),a),.45-a,1,True)),gaze=16,lean=a)
def f17(c):                                                                        # RRRIP
    y1=820; c.rectangle(0,0,1080,1920); c.set_source_rgb(*hx('cfe6df')); c.fill(); c.set_line_width(9)
    for x in range(-600,1800,330): c.move_to(540+(x-540)*.8,y1); c.line_to(540+(x-540)*1.7,1920); c.set_source_rgb(*hx('a9cfc9')); c.stroke()
    for y in(1080,1480): c.move_to(0,y); c.line_to(1080,y); c.stroke()
    Z=[(420,1128),(470,1096),(458,1056),(512,1034),(500,990)]                             # the tear
    poly(c,[(500,y1-30),(500,990)]+Z[::-1][1:]+[(420,1128),(560,1236),(1010,1216),(1000,y1-30)],'fffefb',16)
    c.save(); c.new_path(); c.rectangle(520,y1,480,390); c.clip()
    for i in range(7):
        for j in range(6): ell(c,560+i*70+(30 if j%2 else 0),870+j*68,9,9); c.set_source_rgb(*hx('c3d1db')); c.fill()
    c.restore()
    for i in range(3): rr(c,640+118*i,y1-80,98,250,49); fs(c,WHITE,16)
    c.rectangle(-20,-20,1120,y1-90); c.set_source_rgb(*hx('3db3ad')); c.fill(); rr(c,170,-300,740,840,40); c.set_source_rgb(*hx('2f9a95')); c.set_line_width(20); c.stroke(); c.rectangle(-20,y1-110,1120,120); fs(c,hx('274a55'),16)
    w=(104,1330); limb(c,[(-300,1760),(74,1362)],160,NAVY); c.save(); c.translate(84,1350); c.rotate(-.80); rr(c,-54,-100,84,200,30); fs(c,CUFF,16); c.restore(); tri=[(330,1010),(392,984),(380,1034),(436,1062),(384,1112),(300,1150)]
    pinch(c,w,-.72,2.6,lambda: poly(c,tri,'fffefb',14))
    for t in(-2.2,-1.5,-.8): x,y=448+cos(t)*40,1010+sin(t)*40; c.move_to(x,y); c.line_to(x+cos(t)*60,y+sin(t)*60); c.set_source_rgb(*hx('d9483b')); c.set_line_width(14); c.stroke()
SCRAP=lambda c,x,y,k=1.: poly(c,[(x-13*k,y+10*k),(x+1*k,y-18*k),(x+15*k,y+7*k)],'fffefb',5)
def f18(c):
    w=(505,1140); room(c,closed=True); hoody(c,'critic',(C0,grab(w)),gaze=14); pinch(c,w,-.8,1.,lambda: SCRAP(c,612,1024,1.35))
def f19(c):
    SCR[0]=False; room(c,closed=True); SCRAP(c,628,1200,1.35); hoody(c,'beaten',(C0,POINT))
F=[(f1,None,1,540,960),(f2,None,1.62,372,945),(f3,'100 TOKENS',1,540,960),(f4,'100 TOKENS',1,540,960),(f5,'99 TOKENS',1,540,960),(f6,'98 TOKENS',1,540,960),(f7,'41 TOKENS',1,540,960),(f8,'1 TOKEN',1.6,838,1160),(f9,'1 TOKEN',1,540,960),(f10,'1 TOKEN',1,540,960),(f11,'0 TOKENS',1,540,960),(f12,'0 TOKENS',1,540,960),(f13,'0 TOKENS',1.5,362,972),(f14,'0 TOKENS',1,540,960),(f15,'0 TOKENS',1,540,960),(f16,'0 TOKENS',1,540,960),(f17,'0 TOKENS',1,540,960),(f18,'0 TOKENS',1.5,372,972),(f19,None,1.62,372,945)]
if __name__=='__main__':
    from PIL import ImageDraw,ImageFont
    n=len(F)
    for i,(fn,l,z,x,y) in enumerate(F,1): shot(fn,l,z,x,y).write_to_png(O+f'f{i:02d}.png')
    C=7; w,h=378,672; o=Image.new('RGB',(C*(w+20)+20,3*(h+70)+14),'white'); D=ImageDraw.Draw(o); ft=ImageFont.truetype(S1+'../fonts/LilitaOne-Regular.ttf',42)
    for i in range(n):
        im=Image.open(O+f'f{i+1:02d}.png').convert('RGB'); X,Y=20+(i%C)*(w+20),14+(i//C)*(h+70); D.text((X,Y),str(i+1),font=ft,fill='#182544'); o.paste(im.resize((w,h),Image.LANCZOS),(X,Y+54))
    o.save(O+'token-limit-v3-frames.png'); print(o.size)
