"""Going Up (episode 2): ten rough stills + contact sheet.   . /tmp/cv/env.sh; python3 build.py [01 02 ...]"""
import sys,os; ARGS=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/namas/H")
from going_up import *
ME=os.path.dirname(os.path.abspath(__file__))+"/"; RB="/home/claude/animator/uptimez/season-2/characters/ruby_library_b/runway_R16b_try%d.png"; CH="/home/claude/animator/uptimez/season-2/characters/ruby_library/"
DT={"robot":(2,0),"cain":(2,1),"otto":(0,4),"must":(1,3),"tv":(2,3),"vale":(1,2),"pam":(0,0)}
def cut(f,seeds=()):
    i=cv2.imread(f)
    if i.shape[0]!=1920: i=cv2.resize(i,(1080,1920),interpolation=cv2.INTER_AREA)
    m=outer(i,seeds or RS[16]); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); k,l,st,_c=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8); return prem(i,cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.))
lips=once(lambda n: cut(CH+"ruby_R16.png") if n==0 else cut(RB%n)); 
# ---------- small parts
def say(im,t,x,y,w,h,tip,size=60,base=None):
    """speech bubble: rounded box x,y,w,h; its tail leaves from base and ends on tip"""
    bx,by=base; dx,dy=(24,0) if by<=y+2 or by>=y+h-2 else (0,20)
    def f(c):
        def tail(): c.move_to(bx-dx,by-dy); c.line_to(*tip); c.line_to(bx+dx,by+dy); c.close_path()
        def body(): c.new_sub_path(); r=26; [c.arc(*a) for a in ((x+w-r,y+r,r,-np.pi/2,0),(x+w-r,y+h-r,r,0,np.pi/2),(x+r,y+h-r,r,np.pi/2,np.pi),(x+r,y+r,r,np.pi,1.5*np.pi))]; c.close_path()
        c.set_source_rgb(*INK); c.set_line_width(13); body(); c.stroke(); tail(); c.stroke(); c.set_source_rgb(1,.99,.95); body(); c.fill(); tail(); c.fill()
        c.select_font_face("Lilita One"); c.set_font_size(size); e=c.text_extents(t); c.set_source_rgb(*INK); c.move_to(x+w/2-e.width/2-e.x_bearing,y+h/2-e.height/2-e.y_bearing); c.show_text(t)
    return paint(im,f)
def doorway(im,j):
    """the flat's door to the lift stands open: wall between window 3 and the cabin is gone"""
    y0,y1=RY[j]+22,b_(j)-3
    def f(c):
        c.rectangle(CX[2]+WW-4,y0,LX-CX[2]-WW+30,y1-y0); fill(c,(.56,.33,.17),0)
        for y in (y0,y1): c.move_to(CX[2]+WW-8,y); c.line_to(LX+14,y); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    im=paint(im,f); u=im[(y0+3)*Z:(y1-3)*Z,(LX+40)*Z:(LX+44)*Z].mean(1,keepdims=True); im[(y0+3)*Z:(y1-3)*Z,(CX[2]+WW-4)*Z:(LX+34)*Z]=u; return im
def coil(im,x,y,r=24):
    """his rope on the floor"""
    return paint(im,lambda c:[rope(c,[(x+r*np.cos(a),y-d+r*.30*np.sin(a)) for a in np.linspace(0,2*np.pi,25)],5) for d in (0,8,16)])
def man(im,p,h,x,y,flip=False): x0,y0,x1,y1=box(p); return stick(im,p,h/(y1-y0),(x0+x1)/2,y1,x,y,0,flip)
@once
def sticker():
    p=bag().copy(); Y,X=np.mgrid[:p.shape[0],:p.shape[1]]; m=np.clip(113-np.hypot(X-600,Y-633),0,1)[...,None]; return (p*m).astype(np.float32)
@once
def cainp(n):
    """new sheet pose n; the bag in his arms (08) gets the YES. sticker"""
    p=rgba(H_+"poz/cain_%02d.png"%n).copy()
    if n==8: M=cv2.getRotationMatrix2D((600,633),6,.135); M[0,2]+=52-600; M[1,2]+=127-633; w=cv2.warpAffine(sticker(),M,(p.shape[1],p.shape[0]),flags=cv2.INTER_AREA); p=p*(1-w[...,3:])+w
    return p.astype(np.float32)
def glow(im,i):
    """the office lamps of the top floor: without them its night windows look as dark as the unlit ones"""
    s=win(im,i,0); h,w=im[s].shape[:2]; y=np.linspace(0,1,h)[:,None,None]; a=np.clip(.80-.50*y,.34,1)*np.ones((h,w,1)); im=im.copy(); im[s]=im[s]*(1-a)+np.float32((88,186,250))*a; return im
def room_robot(im,bag_=True):
    o=im=glow(im,2); im=stick(im,robot(),.088,625,2100,CX[2]+58,b_(0)+6); im=front(im,2,0,rm(2,0,TABLE))
    if bag_: im=stick(im,bag(),.094,600,690,CX[2]+110,b_(0)-22)
    o[win(im,2,0)]=im[win(im,2,0)]; return o
def scene(cab,rider=None,lit=("robot",),bag_=True,door=None,cain=None,otto=1,mus=1,nr=0,lamp=None,up_=True,rub=True,over_=None,extra=None,cn=16):
    """one wide picture; lit: who has his light on; rider: f(im) draws what is in the cabin; over_: f(im) on top"""
    im=PL.copy()
    for n in lit:
        if n=="robot": im=room_robot(im,bag_)
        elif n=="cain" and cain is None:
            o=im.copy(); im=man(im,cainp(cn),172,CX[2]+(96 if cn==1 else 88),b_(1)-4); o[win(im,2,1)]=im[win(im,2,1)]; im=o
        elif n in ("cain","pam"): pass
        else: im=who(n,im,*DT[n],{"otto":otto,"must":mus}.get(n,1))
    on={DT[n] for n in lit}
    for i in range(3):
        for j in range(5):
            if (i,j) not in on and not(i==2 and j==4): s=win(im,i,j,1); g=im[s].mean(2,keepdims=True); im[s]=np.float32((58,34,24))*.80+(g*.6+im[s]*.4)*.10
    if extra: im=extra(im)
    im=cabin(im,cab); im=doorway(im,door) if door is not None else im
    if rider: im=rider(im)
    def lamps(c):
        for j in range(5):
            if j!=door: c.arc(LM,RY[j]+WH/2,9,0,7); fill(c,(1,.83,.25) if j==lamp else (.20,.24,.36),4)
        x=LX+LW/2; s=1 if up_ else -1; c.move_to(x,76-s*14); c.line_to(x+20,76+s*12); c.line_to(x-20,76+s*12); c.close_path(); fill(c,(1,.83,.25),5)
    im=paint(im,lamps); X0,Y0=118+(958-DENT[0])*.40,1500
    if not rub: return im.clip(0,255)
    im=paint(im,lambda c:(c.save(),c.translate(X0,Y0-2),c.scale(320,16.8),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(.06,.07,.14,.75),c.fill()))
    for part in ("back","front"): im=stick(im,don_car(part),.40,958,1010,X0,Y0)
    im=stick(im,lips(nr),.37,463,1780,842,1925)
    return (over_(im) if over_ else im).clip(0,255)
F=lambda s,n: cell(s,n)
XC=LX+LW/2; fy=lambda j: b_(j)+1
ride=lambda j: (lambda im: man(im,fil(RIDER),160,XC,fy(j)))
def st(s,n,h,j,x=XC,flip=True,rope_=True): return lambda im: man(coil(im,LX+LW-42,fy(j)-6,20) if rope_ else im,F(s,n),h,x,fy(j),flip)
# ---------- the ten stills
def s01():
    def r(im):
        return man(im,cainp(10),172,XC-10,fy(0),True)
    def o(im):
        im=paint(im,lambda c:([(c.move_to(CX[2]+x0,b_(0)-y0),c.line_to(CX[2]+x1,b_(0)-y1)) for x0,y0,x1,y1 in ((124,92,128,78),(146,84,158,72))],c.set_source_rgb(1,1,1),c.set_line_width(6),c.stroke()))
        return say(im,"Guard this.",520,446,380,130,(852,384),68,(846,446))
    return scene(RY[0],r,("robot",),door=0,lamp=0,up_=False,over_=o)
def s01a(): return scene(RY[0],lambda im: man(im,cainp(8),172,XC-44,fy(0)),("robot",),bag_=False,door=0,lamp=0,up_=False)
def s02():
    def sil(im):
        p=fil(RIDER); w=man(np.zeros_like(im),p/np.float32((1,1,1,1)),1,0,0) if 0 else None; x0,y0,x1,y1=box(p); k=150/(y1-y0)*Z; M=np.float32([[k,0,(CX[2]+88)*Z-(x0+x1)/2*k],[0,k,(b_(4)+14)*Z-y1*k]]); a=cv2.warpAffine(p[...,3],M,(OW,OH),flags=cv2.INTER_AREA)[...,None]; a[:(RY[4]+46)*Z]=0; return im*(1-a*.86)+np.float32((40,52,84))*a*.86
    return scene(RY[4],None,("robot","cain"),lamp=4,up_=False,extra=sil)
def s03(): return scene(RY[4],st("reakcijos",5,158,4),("robot","cain","otto"),lamp=4,nr=0,over_=lambda im: say(im,"First tooth free!",236,880,470,124,(296,1082),58,(330,1004)))
def s04(): return scene(RY[3],st("reakcijos",12,142,3),("robot","cain","otto","must","tv"),mus=3,lamp=3,nr=2,over_=lambda im: say(im,"Shh!",236,672,230,128,(506,866),76,(420,800)))
def s05(): return scene(RY[2],st("tarp",3,160,2),("robot","cain","otto","must","tv","vale"),mus=2,lamp=2,nr=1,over_=lambda im: say(im,"Not impressed.",236,450,350,124,(492,652),50,(440,574)))
def s06():
    def r(im):
        im=man(coil(im,LX+LW-30,fy(1)-6,18),F("reakcijos",3),158,XC-3,fy(1)+2,True); p=cainp(2); return stick(im,p,172/231,97,120,XC-29,b_(1)-3-172*(231-120)/231)
    def o(im): return say(im,"Vote Cain!",236,440,330,124,(722,474),62,(566,500))
    return scene(RY[1],r,("robot","cain","otto","must","tv","vale"),mus=2,cain=1,door=1,lamp=1,nr=1,over_=o)
def s07():
    def o(im):
        im=paint(im,lambda c:(c.move_to(CX[2]+88,RY[0]+58),c.line_to(LX+LW-24,RY[0]+16),c.line_to(LX+LW-24,b_(0)-4),c.close_path(),c.set_source_rgba(.35,.95,1,.34),c.fill(),c.move_to(LX+16,RY[0]+88),c.line_to(LX+LW-24,RY[0]+98),c.set_source_rgba(.75,1,1,.95),c.set_line_width(6),c.stroke()))
        return say(im,"Zero results.",226,226,346,124,(CX[2]+14,RY[0]+80),54,(572,290))
    return scene(RY[0],st("reakcijos",1,160,0),("robot","cain","otto","must","tv","vale"),mus=2,door=0,lamp=0,nr=1,cn=1,over_=o)
def s08(rub=True):
    """he stands in the open door with the bag; the robot's table is empty; Pam's window stays dark"""
    def r(im):
        im=man(im,F("reakcijos",16),164,XC-34,fy(0),True); im=coil(im,LX+LW-36,fy(0)-6,20); return stick(im,bag(),.100,600,520,XC-BX,b_(0)-BY,-4)
    o=lambda im: say(im,"Perfetto.",600,652,334,118,(850,394),66,(852,652)) if rub else im
    return scene(RY[0],r,("robot","otto","must","tv","vale","cain"),bag_=False,mus=2,door=0,lamp=0,nr=0,rub=rub,cn=1,over_=o)
BX,BY=66,62
# the cut-in: her own hand mirror (R16) near; in its glass her own face (R11) and the real house with its lit windows, both mirrored
HM=[(232,398),(255,402),(285,425),(310,460),(330,500),(345,540),(349,560),(347,580),(342,600),(333,620),(322,634),(305,643),(303,655),(305,669),(318,665),(329,671),(336,685),(336,700),(333,712),(341,725),(341,738),(338,742),(344,752),(345,765),(339,770),(344,782),(341,792),(338,797),(343,822),(341,836),(331,845),(315,847),(302,839),(296,828),(291,842),(281,850),(277,862),(282,875),(279,890),(270,903),(240,903),(225,896),(210,894),(196,881),(187,868),(186,850),(191,835),(200,823),(210,820),(222,820),(221,800),(213,770),(211,740),(215,715),(224,700),(245,682),(262,675),(271,671),(267,656),(257,653),(235,646),(210,626),(190,599),(175,566),(163,531),(159,500),(161,470),(171,440),(190,414),(210,401)]
GC,GA,GB,GT=(253.5,528.),58.5,100.5,-16.3          # the glass in R16: centre, half axes, tilt
@once
def head():
    """R11, head and shoulders: her open neck kept, what is left of the studio under the chin gone"""
    i=cv2.imread(CH+"ruby_R11.png")[:925]; m=outer(i); z=np.zeros_like(m); cv2.fillPoly(z,[np.int32([(372,662),(405,640),(525,640),(572,660),(474,924),(456,924)])],1); m=m|z; g=np.zeros_like(m); cv2.fillPoly(g,[np.int32([(255,660),(290,622),(318,602),(345,622),(380,645),(405,652),(405,655),(340,656),(262,664)])],1); b=i.astype(int); g&=(b.max(2)>100).astype(np.uint8); m[g>0]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); k,l,st,_c=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8); return prem(i,cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.9))
@once
def handmirror(k):
    a=cv2.imread(CH+"ruby_R16.png").astype(np.float32); m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(HM)],1); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),4.5); m=np.clip((m-.76)*6+.5,0,1); return up(prem(a,m)[380:920,120:380],k)
@once
def house_m(): return s08(False)[:,::-1].copy()
def refl(hk,hx,hy,rk,rx,ry):
    """what the glass shows: house point (robot's window and the open lift) on hx,hy at scale hk; Ruby's lips centre on rx,ry at scale rk"""
    h=house_m(); M=np.float32([[hk/Z,0,hx-(1080-778)*hk],[0,hk/Z,hy-(RY[0]+WH/2)*hk]]); im=cv2.warpAffine(h,M,(1080,1920),flags=cv2.INTER_AREA,borderValue=(104,52,24))*.90
    r=head()[:,::-1]; im[:]=at_(im,r,rk,(1080-473,563),rx,ry); return im
def mirror(R,rot,x,y,k=4.6):
    im=np.zeros((1920,1080,3),np.float32); im[:]=(64,36,20)
    im=draw(im,lambda c:([(c.rectangle(*a),fill(c,(.10,.15,.28),0)) for a in ((-10,560,190,1500),(900,300,300,1700))],[(c.rectangle(*a,34,50),c.set_source_rgb(.62,.46,.22),c.fill()) for a in ((30,640),(110,800),(30,960),(960,420),(1020,600),(960,780),(1020,1180),(60,1260))]))
    p=handmirror(k); M=cv2.getRotationMatrix2D(((GC[0]-120)*k,(GC[1]-380)*k),rot,1); M[0,2]+=x-(GC[0]-120)*k; M[1,2]+=y-(GC[1]-380)*k; w=cv2.warpAffine(p,M,(1080,1920)); im=im*(1-w[...,3:])+w[...,:3]
    m=np.zeros((1920,1080),np.uint8); cv2.ellipse(m,(int(x),int(y)),(int(GA*k),int(GB*k)),GT-rot,0,360,1,-1); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)[...,None]
    R=paint(R,lambda c:[(c.move_to(x+q,y-520),c.line_to(x+q+t,y-520),c.line_to(x+q+t-560,y+520),c.line_to(x+q-560,y+520),c.close_path(),c.set_source_rgba(1,1,1,.13),c.fill()) for q,t in ((500,60),(600,26))],1); return im*(1-a)+R*a
def s09(): return mirror(refl(1.55,500,500,.74,560,1010),6,540,760)
def s10():
    im=mirror(refl(1.55,420,-250,3.3,540,735),-10,540,760); W_=(60,1235,420,140); return say1(im,"Perfect.",*W_,(430,905),84,(300,1235))
def say1(im,*a):
    """a bubble on a 1080 picture"""
    b=cv2.resize(im,(OW,OH)); return cv2.resize(say(b,*a),(1080,1920),interpolation=cv2.INTER_AREA)
if __name__=="__main__":
    FN={k[1:]:v for k,v in list(globals().items()) if k[0]=="s" and k[1:3].isdigit()}
    for k in sorted(FN):
        if ARGS and k not in ARGS: continue
        a=FN[k](); a=cv2.resize(a.clip(0,255).astype(np.uint8),(1080,1920),interpolation=cv2.INTER_AREA); cv2.imwrite(ME+"st/%s.png"%k,a); print(k,flush=True)
    fs=["%02d"%i for i in range(1,11)]; w,h,g=540,960,24; L=np.full((2*(h+64)+g*3,5*w+6*g,3),238,np.uint8)
    for i,f in enumerate(fs):
        a=cv2.resize(cv2.imread(ME+"st/%s.png"%f),(w,h),interpolation=cv2.INTER_AREA); x,y=g+(i%5)*(w+g),g+(i//5)*(h+64+g); L[y+60:y+60+h,x:x+w]=a; cv2.putText(L,str(i+1),(x+4,y+46),cv2.FONT_HERSHEY_DUPLEX,1.5,(40,30,30),3,cv2.LINE_AA)
    cv2.imwrite(ME+"kadrai.png",L)
