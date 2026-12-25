"""PAYDAY x UptimeZ stills v3: the right half lives. III: Ruby's report on TV, Father watches. II: Sofia at work. I: she comes to look."""
import payday_paths as PTH
import floors2 as F2
from floors2 import *
import gem_cut as G,cv2
SO=cv2.imread(PTH.S2+'/gemini-orders/s2-cast-sheets/25_sofia_s2_hands_A-D.png')
def sofia_cut(r,c,eyes=None):
    a=SO[r*844+6:(r+1)*844-6,c*600+6:(c+1)*600-6].copy();a[:70,:80]=a[100,100]
    l,near,keep=G.key(a,34);bg=np.isin(l,list(keep));
    m=(~bg).astype(np.uint8);n_,l_,st,_=cv2.connectedComponentsWithStats(m);m=(l_==1+np.argmax(st[1:,4])).astype(np.uint8)
    lab=cv2.cvtColor(a,cv2.COLOR_BGR2LAB).astype(int);B=np.median(lab[100:140,100:200].reshape(-1,3),0);sh=(np.abs(lab[...,1]-B[1])<7)&(np.abs(lab[...,2]-B[2])<9)&(lab[...,0]>70)&(lab[...,0]<B[0]+4);edge=cv2.dilate(1-m,np.ones((25,25)));m[(sh&(edge>0))]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)))
    if eyes:
        for (x,y,cut) in eyes:
            cv2.circle(a,(x,y),15,(255,255,255),-1,cv2.LINE_AA);cv2.circle(a,(x-7,y+1),11,(24,20,26),-1,cv2.LINE_AA);cv2.circle(a,(x-10,y-3),3,(255,255,255),-1,cv2.LINE_AA)
    m[757:]=0
    if eyes:
        sk=[int(v) for v in np.median(a[300:312,372:390].reshape(-1,3),0)];cv2.ellipse(a,(306,381),(48,25),0,0,360,sk,-1,cv2.LINE_AA)
        cv2.polylines(a,[np.array([(274,392),(286,379),(300,384),(316,377),(332,391)],int)],False,(24,20,200),11,cv2.LINE_AA)
    al=cv2.GaussianBlur(m*255,(0,0),1.0);return GM.surf(np.dstack([a,al]))
SOF={'work':sofia_cut(1,4),'ew':sofia_cut(3,3)}
def sof(c,k,x,y,s):
    """(x, y): her hem line (cell y 755)"""
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_surface(SOF[k],-294 if k!='x' else 0,-755);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
RU=cv2.imread(PTH.S2+'/split/gemini/e01_hall_sofia_s2_gemini_v1.png')[300:694,166:492];CO=cv2.imread(PTH.S2+'/episodes/01-breaking/covers/cover_e01_A_v2.png')[773:1078,142:599]
TT=[0.]
def op(a):return GM.surf(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]))
RUS,COS=op(RU),op(CO)
def tv(k,x,y,w,h):
    """Ruby's report, E01's own pictures: Ruby on the left, Don's portrait with DECEASED on the right"""
    c=k.c
    for q in(x+w*.3,x+w*.7):c.set_source_rgb(*INK);c.set_line_width(4);c.move_to(q,y-40);c.line_to(q,y);c.stroke()
    rect(k,x-9,y-9,w+18,h+18,(.09,.09,.11),1901,lw=2.4)
    lw=w*.43
    c.save();c.rectangle(x,y,lw,h);c.clip();z=max(lw/326,h/394);z*=1.03+.018*math.sin(TT[0]*5.5);c.translate(x+lw/2-163*z,y+h-394*z);c.scale(z,z);c.set_source_surface(RUS,0,0);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
    X=x+lw;W=w-lw;fill(c,X,y,W,h,(.05,.05,.06));sh=h*.30
    c.save();c.rectangle(X+3,y+3,W-6,h-sh-6);c.clip();z=max((W-6)/457,(h-sh-6)/305);c.translate(X+W/2-228*z,y+3);c.scale(z,z);c.set_source_surface(COS,0,0);c.get_source().set_filter(cairo.FILTER_BEST);c.paint();c.restore()
    fill(c,X,y+h-sh,W,sh,(.80,.07,.13));txt(c,'DECEASED',X+W/2,y+h-sh*.27,W*.172,(1,1,1))
    rect(k,x+8,y+8,46,19,(.80,.07,.13),1902,shadow=False,lw=1.4);txt(c,'LIVE',x+31,y+23,14,(1,1,1))
def door(k,x,fl,w=74,h=296):
    c=k.c;rect(k,x-6,fl-h-6,w+12,h+6,(.40,.34,.30),1911,shadow=False,lw=2);rect(k,x,fl-h,w,h,(.55,.60,.62),1912,shadow=False,lw=2);ellipse(k,x+12,fl-h*.47,5,5,(.85,.70,.25),1913,shadow=False,lw=1.6)
    rect(k,x+17,fl-h+24,w-34,34,(.96,.96,.92),1914,shadow=False,lw=1.6);c.set_source_rgb(*INK);c.set_line_width(3);c.move_to(x+23,fl-h+52)
    for i in range(4):c.rel_line_to(0,-6);c.rel_line_to(7.5,0)
    c.stroke()
def right_side(k):
    """static: the TV wall, Sofia's office, the stairs' doors"""
    c=k.c;tv(k,662,66,352,232)
    c.save();c.translate(1000-188,FLOOR[0]-bs.F);bs._ficus(k);c.restore()
    rect(k,690,FLOOR[0]-52,200,42,(.45,.28,.17),1921,shadow=False,lw=2.2);[rect(k,x,FLOOR[0]-12,14,12,(.25,.17,.12),1922+x,shadow=False,lw=1.6) for x in(700,866)];[rect(k,698+i*62,FLOOR[0]-46,58,30,ds.DESK,1925+i,shadow=False,lw=1.5) for i in range(3)]
    fill(c,0,0,0,0,(0,0,0));rect(k,914,FH+44,110,112,(.98,.97,.93),1931,shadow=False,lw=2.4);brand.mark(c,953,FH+50,32,zzz=False);txt(c,'99.9 %',969,FH+116,27);txt(c,'UPTIME',969,FH+143,23.5)
    for i in range(3):rect(k,664+i*30,FLOOR[1]-250,24,64,((.62,.16,.20),(.20,.34,.50),(.25,.42,.30))[i],1935+i,shadow=False,lw=1.8)
    fill(c,652,FLOOR[1]-186,110,8,(.55,.36,.22));c.set_source_rgb(*INK);c.set_line_width(2);c.rectangle(652,FLOOR[1]-186,110,8);c.stroke()
    door(k,944,FLOOR[1]);door(k,650,FLOOR[2])
PIPE='pipe(c,[(150,2*FH+240),(96,2*FH+240),(96,2*FH+18),(900,2*FH+18),(900,FH+268)],18)'
assert PIPE in src
s3=src.replace(PIPE,'pipe(c,[(392,2*FH+34),(392,2*FH+18),(752,2*FH+18),(752,FLOOR[2]-70),(790,FLOOR[2]-70)],18)').replace('for i,(x,y) in enumerate([(700,0),(800,0),(900,0),(748,72),(850,72)]):','for i,(x,y) in enumerate([]):').replace("window(k,712,FH+78,250,170);TB(k)","TB(k)").replace("rect(k,30,FH+80,120,86,(.98,.97,.93),841,shadow=False,lw=2);brand.mark(c,70,FH+92,40,zzz=False);txt(c,'99.9 % UPTIME',90,FH+154,11)","pass").replace("window(k,690,70,300,190)","pass").replace("desk(k,690,300,FLOOR[0])","pass").replace("desk(k,690,200,FLOOR[1],h=84)","pass").replace("c.save();c.translate(1000-188*1.0,FLOOR[1]-bs.F);bs._ficus(k);c.restore()","pass").replace("    # slabs, outer walls, roof","    RS(k)\n    # slabs, outer walls, roof")
assert s3.count('RS(k)')==1 and 'find_screen(k,712' not in s3
g3=dict(world.__dict__,TB=toolboard2,RS=right_side);exec(s3,g3);shots.static_set=g3['static_set'];shots._static.clear()
def box(k,x,y,s=1.,ang=0.,seed=0):
    """a plain cardboard box, its bottom middle at (x, y)"""
    c=k.c;c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s);rect(k,-44,-66,88,66,(.74,.57,.38),1960+seed,shadow=False,lw=2.4);fill(c,-6,-64,12,62,(.86,.74,.54));c.restore()
def arm_in(k,x,y,ln=170):
    """a worker's arm from the building's edge: the library's palm (Don D8), a blue work sleeve"""
    c=k.c
    cut(k,[(x+4,y-13),(x+ln,y-21),(x+ln,y+23),(x+4,y+14)],(.25,.42,.62),shadow=False,lw=2.4);cut(k,[(x-3,y-15),(x+13,y-16),(x+13,y+17),(x-3,y+16)],(.18,.31,.48),shadow=False,lw=2.2)
    s,a,_=GM.DH['palm'];put(c,s,x+3,y,1.5,(61,192))
def shredder(k,gulp=.5):
    """boxes go in, pulp goes up the pipe to the press"""
    c=k.c;fl=FLOOR[2]
    box(k,838,fl-150+30*gulp,.95,.10,7)
    cut(k,[(778,fl-182),(898,fl-182),(872,fl-122),(804,fl-122)],(.80,.24,.18),shadow=False,lw=2.6)
    rect(k,790,fl-122,96,108,(.42,.50,.53),1971,shadow=False,lw=2.6);rect(k,782,fl-14,112,14,(.28,.31,.35),1972,shadow=False,lw=2.2)
    fill(c,806,fl-104,64,34,(.10,.13,.17));c.set_source_rgb(*INK);c.set_line_width(2);c.rectangle(806,fl-104,64,34);c.stroke()
    for i in range(6):cut(k,[(808+i*10,fl-103),(818+i*10,fl-103),(813+i*10,fl-90)],(.78,.80,.82),shadow=False,lw=1.2);cut(k,[(808+i*10,fl-71),(818+i*10,fl-71),(813+i*10,fl-84)],(.78,.80,.82),shadow=False,lw=1.2)
    for i,(x,y,a) in enumerate(((800,196,.4),(872,204,-.5),(850,216,.9),(812,214,-.2))):c.save();c.translate(x,fl-y);c.rotate(a);rect(k,-8,-4,16,8,(.80,.64,.44),1980+i,shadow=False,lw=1.5);c.restore()
    c.set_source_rgb(.95,.74,.20);c.new_path();c.arc(838,fl-42,13,0,7);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(2);c.stroke()
def loaders(c):
    k=Ctx(c,0);fl=FLOOR[2];shredder(k)
    c.save();c.rectangle(0,2*FH,WW,FH);c.clip();box(k,938,fl-262,.95,-.10,3);arm_in(k,952,fl-250);box(k,958,fl-84,.95,.06,5);arm_in(k,972,fl-72,120);c.restore()
def sofia_work(c):
    k=Ctx(c,0);fl=FLOOR[1];sof(c,'work',832,fl-92,.50);desk(k,730,196,fl,h=96)
    da_cups.mug(k,762,fl-92,1.1,handle=-1);[rect(k,868,fl-104-i*6,46,7,(.98,.97,.93),1941+i,shadow=False,lw=1.4) for i in range(3)]
def look_tv(c,ph):
    """Father's eyes go to the TV; nothing else on him moves (cell coordinates, 1 unit = 1 source pixel)"""
    c.save();c.translate(FX2-148*FS2,FLOOR[0]-108-304*FS2);c.scale(FS2,FS2)
    for x in(127.5,175.5):
        c.save();c.rectangle(x-20,90.4,40,30);c.clip();c.save();c.translate(x,93);c.scale(13.2,10.8);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(1,1,1);c.fill()
        c.new_path();c.arc(x+7,95,5.6,0,7);c.set_source_rgb(.10,.06,.06);c.fill();c.restore()
    c.restore()
_f2=F2.father2
def father2(c,ph,extra=0):_f2(c,ph);(look_tv(c,ph) if LOOK[0] else None)
LOOK=[False];F2.father2=father2
def wide3(c):
    LOOK[0]=True
    try:loaders(c);sofia_work(c);still_client(c);don_below2(c);F2.father_scene(c,'sip')
    finally:LOOK[0]=False
def bubble(k,t,x,y,w,h,tip):
    c=k.c;r=h/2
    def body_():c.new_path();c.arc(x+w-r,y+r,r,-math.pi/2,math.pi/2);c.arc(x+r,y+r,r,math.pi/2,1.5*math.pi);c.close_path()
    def tail():c.new_path();c.move_to(x+w*.62,y+h*.7);c.line_to(*tip);c.line_to(x+w*.84,y+h*.7);c.close_path()
    c.set_line_join(1)
    for f_ in(body_,tail):f_();c.set_source_rgb(*INK);c.set_line_width(5.5);c.stroke()
    for f_ in(body_,tail):f_();c.set_source_rgb(1,1,1);c.fill()
    txt(c,t,x+w/2,y+h*.70,h*.62)
def ew(c):
    """the lift is back down: the robot with the empty band, and Sofia came along to look"""
    fl=FLOOR[2];k=Ctx(c,0);still_client(c);step(k,fl);back(k,fl,turn(CR),0.,None);wisps(k,fl);slide(k,fl);axle(k,fl);bent_wheel(k,WH[0],fl-WH[1],RW-5,crank(turn(CR)),.05)
    keep=M.face;M.face=lambda t:(75,'full');M.DEAD[0]=None
    try:body(c,fl,11.6,'restR')
    finally:M.face=keep
    lift(k,fl,0);h=robot(k,fl,(-20,-95),True,rb=64);band_v2(k,540,fl-128,.95) if False else None
    sof(c,'ew',482,fl-92,.50)
    c.save();fill(c,0,0,0,0,(0,0,0));c.restore()
    for q in(-1,1):                                                    # her legs and shoes, S2 colours
        x=482+q*10;rect(k,x-6,fl-93,12,86,(.40,.31,.29),1951+q,shadow=False,lw=2);cut(k,[(x-8,fl-12),(x+7,fl-12),(x+8,fl-1),(x-15 if q<0 else x-9,fl-1)],(.06,.06,.07),shadow=False,lw=1.8)
    bubble(k,'Ew.',350,fl-452,96,50,(441,fl-296))
SOF['ew']=sofia_cut(3,3,[(255,314,0),(333,322,0)])
SH3=[('w3',(520,735,.515),wide3),('ew',ride(2),ew),('tv',(836,1240,1.05),wide3)]
if __name__=='__main__':
    ims=[]
    for n,cam,d in SH3:
        sf=view(cam,d);sf.write_to_png(PTH.OUT+f'/f3_{n}.png');ims.append(Image.open(PTH.OUT+f'/f3_{n}.png').convert('RGB'))
    S_=Image.new('RGB',(2200,1400));S_.paste(ims[0].resize((788,1400)),(0,0));S_.paste(ims[1].resize((788,1400)),(800,0));S_.paste(ims[2].crop((0,440,1080,1500)).resize((600,589)),(1595,0));S_.paste(Image.open(PTH.OUT+'/f3_w3.png').convert('RGB').crop((620,640,1080,1160)).resize((600,678)),(1595,600));S_.save(PTH.OUT+'/z.png')
