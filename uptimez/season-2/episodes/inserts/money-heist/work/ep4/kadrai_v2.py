"""One Sip: establishing shot and stills   python3 kadrai_v1.py [name ...]"""
from lib4 import *
FPV="/home/claude/ag/heist/filipe/fpv/FPV_%02d.png"; WALL=(150,118,96); WALL=(.376,.455,.588); DARK=(.07,.06,.09)
def L(p,pad=0):
    return p
def at(im,p,k,px,py,x,y,rot=0):
    """the point px,py of a cut-out lands on x,y"""
    q=p if k<1.25 else up(p,k); z=k if k<1.25 else 1.; f=k if k>=1.25 else 1.; M=cv2.getRotationMatrix2D((px*f,py*f),rot,z); M[0,2]+=x-px*f; M[1,2]+=y-py*f; w=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_AREA if z<.7 else cv2.INTER_LINEAR); return im*(1-w[...,3:])+w[...,:3]
def office(n=11,x0=0,k=2.75,y=0,w=None):
    a=cv2.imread(FPV%n).astype(np.float32); p=np.dstack([a,np.ones(a.shape[:2],np.float32)]); q=up(p,k)[...,:3]; q=q[max(0,-y):]; y=max(0,y); x=int(x0*k); im=np.zeros((H,W,3),np.float32); im[:]=(30,26,36); h=min(H-y,len(q)); im[y:y+h]=q[:h,x:x+W]; return im
def desk(im,x0,x1,y,h=900,top=46,leg=True):
    return draw(im,lambda c:(c.rectangle(x0+26,y+top,x1-x0-52,h),fill(c,(.33,.19,.13),9),c.rectangle(x0,y,x1-x0,top),fill(c,(.50,.29,.18),9)))
def knot(c,x,y,w=26): [rope(c,[(x-w*1.9,y+d),(x+w*1.9,y+d+6)],w) for d in (-w*1.1,0,w*1.1)]; rope(c,[(x-w*.9,y-w*1.5),(x+w*.9,y+w*1.5)],w)
def rim(c,x,y,w,h,lw=26): c.rectangle(x,y,w,h); c.set_source_rgb(*DARK); c.set_line_width(lw); c.stroke()
# ---- wall of the house, near
def near(pl,wx=90,wy=120,ww=900,wh=720):
    """outside: the wall, a lit window wx,wy,ww,wh with picture pl behind its glass"""
    im=np.zeros((H,W,3),np.float32); im[:]=np.array(WALL[::-1])*255
    def w(c):
        for y in (wy-70,wy+wh+150,wy+wh+620): c.rectangle(-20,y,W+40,26); fill(c,(.30,.37,.50),7)
    im=draw(im,w); im[wy:wy+wh,wx:wx+ww]=pl[:wh,:ww]; return im
def frame(im,wx=90,wy=120,ww=900,wh=720,mull=()): return draw(im,lambda c:(rim(c,wx,wy,ww,wh),[(c.move_to(x,wy),c.line_to(x,wy+wh),c.set_source_rgb(*DARK),c.set_line_width(20),c.stroke()) for x in mull],c.rectangle(wx-40,wy+wh+4,ww+80,34),fill(c,(.44,.52,.66),9)))
def warm(im): return (im*np.float32((.62,.86,1.02))+np.float32((6,22,40))).clip(0,255)
# ---- 2 establishing
X0=866; VW=(540,790,127,157)          # Vale's window in the house: second floor, third column, in the 1080 picture
@once
def valeroom(man=False,wave=True):
    """his studio as the street sees it; the picture 90..990 x 150..970 is the glass"""
    pl=cv2.resize(cv2.imread(S+"vale.jpg")[420:1775,0:1449],(900,842),interpolation=cv2.INTER_AREA).astype(np.float32); f=np.zeros((H,W,3),np.float32); f[150:992,90:990]=pl
    if man: f=at(f,vale_wave() if wave else vale(),1.5,256,395,540,905)
    return draw(f,lambda c:(c.rectangle(60,900,960,140),fill(c,(.33,.19,.13),10),c.move_to(820,905),c.line_to(820,720),c.line_to(712,640),c.set_source_rgb(*INK),c.set_line_width(18),c.stroke(),c.save(),c.translate(694,622),c.rotate(-.85),c.rectangle(-30,-58,60,104),fill(c,(.16,.16,.20),9),c.restore()))
def wall():
    b=cv2.imread(S+"bld.png"); z=W/941; b=cv2.resize(b,(W,int(round(1672*z))),interpolation=cv2.INTER_CUBIC).astype(np.float32)[150:-4]; g=np.repeat(cv2.GaussianBlur(b[-3:-2],(0,0),40),H-len(b)+4,0); im=np.vstack([b,g])[:H]; x,y,w,h=VW; im[y:y+h,x:x+w]=cv2.resize(valeroom(True,False)[150:970,90:990],(w,h),interpolation=cv2.INTER_AREA); return im
def est(fy=560,who=3,crew=True,thief=True,pam_="mug"):
    im=wall(); ref=im.copy(); p=pam(pam_)
    im=at(im,p,.50,151,274,662,290); im=draw(im,lambda c:(c.rectangle(604,290,224,40),fill(c,(.33,.19,.13),3),c.rectangle(598,284,236,9),fill(c,(.55,.32,.19),3)))
    for a,b in ((590,603),(716,729),(830,870)): im[140:330,a:b]=ref[140:330,a:b]
    Y,X=np.mgrid[:H,:W]; below=Y>(322-(X-170)*.0335); im[below]=ref[below]
    if thief:
        im=draw(im,lambda c:rope(c,[(800,287),(832,291),(X0-4,300),(X0,312),(X0,fy+300)],7)); f=cell("virve_sonas",who); x0,y0,x1,y1=box(f); top=int(np.median(np.where(f[y0+4,:,3]>.5)[0])); im=at(im,f,.60,top,y0,X0,fy-120); im=put(im,bag(),.125,X0,fy+345)
    im[1596:1634,405:]=im[1640:1641,405:]                       # Tomas 13:05: the car big and near, cut by the edge; the road's line goes under it
    im=draw(im,lambda c:[(c.move_to(x,1705),c.line_to(x+146,1705),c.line_to(x+150,1715),c.line_to(x-6,1715),c.close_path(),fill(c,(.56,.56,.68))) for x in (424,672,920)]); im=auto(im,.626,878,1661)
    if crew:
        im=put(im,ruby(5),.335,318,1652); cm=camman().copy(); cm[272:474,347:623,:3]=cv2.resize(im[1010:1010+380,160:680].clip(0,255).astype(np.uint8),(276,202),interpolation=cv2.INTER_AREA)
        for x,y,dx,dy in ((368,295,1,1),(602,295,-1,1),(368,452,1,-1),(602,452,-1,-1)): cv2.line(cm,(x,y),(x+34*dx,y),(235,235,235,1.),4); cv2.line(cm,(x,y),(x,y+26*dy),(235,235,235,1.),4)
        im=at(im,cm,.52,0,1016,-30,H)
    return im
# ---- 1, 3: Pam
def s01():
    """Pam at night, the mug; the rope on her desk goes to the window"""
    im=office(11,0,2.75,0); im=at(im,pam("mug"),3.1,151,274,500,1180); im=desk(im,-60,930,1180); return draw(im,lambda c:(rope(c,[(905,1262),(1000,1214),(1100,1150)],30),knot(c,905,1262,30)))
def s03(pull):
    """one picture, two floors: her desk and him on one rope"""
    d=250 if pull else 0; pl=warm(office(11,0,1.9,-60)); f=np.zeros((H,W,3),np.float32); f[:]=(60,120,190); f[120:840,90:990]=pl[:720,:900]
    f=at(f,pam("desk" if pull else "mug"),1.75,151,274,330+(150 if pull else 0),690,rot=-6 if pull else 0); f=desk(f,110+d,700+d,690,300,28)
    im=near(f[120:840,90:990]); im=frame(im); rx=830; y=1010 if not pull else 905
    im=draw(im,lambda c:(rope(c,[(650+d,730),(min(rx-20,985),836),(rx,870),(rx,1800)],20),knot(c,650+d,736,18)))
    fy=1270 if pull else 900; p=cell("virve_sonas",6 if pull else 11); x0,y0,x1,y1=box(p); top=int(np.median(np.where(p[y0+4,:,3]>.5)[0])); return at(im,p,1.55,top,y0,rx,fy)
def s03m():
    """Pam's eyes: the mug leaves her hand"""
    im=office(11,60,2.75,-420); im=draw(im,lambda c:(c.move_to(120,700),c.line_to(960,700),c.line_to(1400,2000),c.line_to(-320,2000),c.close_path(),fill(c,(.50,.29,.18),11),c.new_path()))
    im=draw(im,lambda c:(rope(c,[(790,716),(812,560),(820,300),(824,-20)],26),knot(c,790,726,26)))
    def mug(c):
        c.save(); c.translate(640,930); c.arc(-118,20,62,0,7); c.set_source_rgb(*INK); c.set_line_width(44); c.stroke(); c.arc(-118,20,62,0,7); c.set_source_rgb(.87,.67,.26); c.set_line_width(26); c.stroke(); c.move_to(-110,-110); c.line_to(-98,120); c.curve_to(-60,160,60,160,98,120); c.line_to(110,-110); c.close_path(); fill(c,(.87,.67,.26),11); c.save(); c.translate(0,-110); c.scale(1,.3); c.arc(0,0,110,0,7); c.restore(); fill(c,(.29,.16,.10),11); c.restore()
        for i,(x,y) in enumerate(((560,1150),(640,1180),(720,1150))): c.move_to(x-20*(1-i),y); c.line_to(x-60*(1-i),y+110); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    im=draw(im,mug); h=hand(1).copy(); h=sleeve(h); return at(at(im,h,1.5,192,60,420,1290,0),h[:,::-1],1.5,192,60,830,1330,0)
def cuffs(l,Y): q=((l<62)&(Y>225)&(Y<370)).astype(np.uint8); return cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((17,17),np.uint8))>0
def sleeve(h):
    """his painted hand in her purple sleeve and her skin (a stand-in until her own hands are painted)"""
    a=h[...,:3].copy(); al=h[...,3:]; f=a/np.maximum(al,.01); l=f.max(2); s=(f[...,2]-f[...,0]); Y=np.mgrid[:len(a),:a.shape[1]][0]; white=(s<40)&(l>150); skin=(s>=40)&(l>120); f[white]=f[white]*np.float32((.63,.28,.44)); f[skin]=f[skin]*np.float32((1.15,1.14,1.08)); cuff=cuffs(l,Y); f[cuff]=(120,40,78); return np.dstack([f.clip(0,255)*al,al]).astype(np.float32)
# ---- 4: his eyes up the rope
def up_wall(im):
    a=cv2.imread(S+"bld.png"); sky=a[40:300,560:940]; im[:]=cv2.resize(sky[150:200,330:380],(W,H)).astype(np.float32).mean((0,1))
    def w(c):
        V=(560,-700); T=lambda u,t:(V[0]+(u-V[0])*t,V[1]+(1950-V[1])*t); c.move_to(*T(-500,1.1)); c.line_to(*T(-500,.25)); c.line_to(*T(1900,.25)); c.line_to(*T(1900,1.1)); c.close_path(); fill(c,WALL,12)
        for t in (.36,.47,.62,.83): c.move_to(*T(-500,t)); c.line_to(*T(1900,t)); c.set_line_cap(0); c.set_source_rgb(.27,.34,.46); c.set_line_width(26*t+6); c.stroke()
        for t0,t1 in ((.50,.59),(.66,.79),(.88,1.1)):
            for u0,u1 in ((-330,60),(1060,1450)):
                P=[T(u0,t0),T(u1,t0),T(u1,t1),T(u0,t1)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); fill(c,(.13,.17,.30),14*t1+4)
    return draw(im,w)
def s04(cut=True):
    """his eyes: up the rope, his fists, Pam in the lit window with the scissors"""
    im=up_wall(np.zeros((H,W,3),np.float32)); im=draw(im,lambda c:(c.rectangle(250,130,620,420),fill(c,(.98,.74,.36),22)))
    im=at(im,pam("cut" if cut else "desk"),1.55,151,274,540,545); im=draw(im,lambda c:(c.rectangle(210,540,700,44),fill(c,(.44,.52,.66),12)))
    im=draw(im,lambda c:rope(c,[(640,520),(640,590)],22)) ; im=draw(im,lambda c:(c.move_to(629,560),c.line_to(651,560),c.line_to(690,2000),c.line_to(560,2000),c.close_path(),fill(c,(.83,.64,.34),12),[(c.move_to(629-69*t*1.0+2,560+1440*t),c.line_to(651+39*t-2,560+1440*t-10-40*t),c.set_source_rgb(.50,.33,.14),c.set_line_width(3+7*t),c.stroke()) for t in np.linspace(.03,1,26)**1.35]))
    h=hand(7); g=hand(8); im=at(im,g,2.35,150,140,660,960,30); return at(im,h,2.15,230,140,640,1390,-14)
def s05():
    """Perfetto: almost down, his hair"""
    im=np.zeros((H,W,3),np.float32); im[:]=np.array(WALL[::-1])*255; im=draw(im,lambda c:([(c.rectangle(-20,y,W+40,26),fill(c,(.30,.37,.50),7)) for y in (180,1330)],c.rectangle(-60,420,300,620),fill(c,(.13,.17,.30),20),c.rectangle(880,420,300,620),fill(c,(.13,.17,.30),20)))
    p=cell("virve_sonas",3); x0,y0,x1,y1=box(p); top=int(np.median(np.where(p[y0+4,:,3]>.5)[0])); im=draw(im,lambda c:rope(c,[(590,-20),(590,1940)],30)); return at(im,p,2.5,top,y0,590,150)
# ---- 5: past Vale
def s06(n=4,man=True):
    im=frame(near(valeroom(True)[150:970,90:990],90,150,900,820),90,150,900,820)
    if not man: return im
    im=draw(im,lambda c:[(c.move_to(1080,y),c.line_to(x,y+d),c.set_source_rgb(.93,.94,.97),c.set_line_width(w),c.stroke()) for y,x,d,w in ((1085,900,40,9),(1190,930,40,7),(1320,880,46,9))]); return put(im,cell("krenta",n),1.75,500,1560,rot=-16)
@once
def whole(n):
    """he sits on the roof and the car has its nose too"""
    p=crash(n); o=np.zeros((760,614,4),np.float32); k=1.165; o=cv2.warpAffine(car(),np.float32([[k,0,306-306.5*k],[0,k,508-385*k]]),(614,760)); o[:506]=0; t=np.zeros_like(o); t[:511]=p[:511]; a=t[...,3:]; return o*(1-a)+t
# ---- 6, 7: the cameraman's eyes
def street(k=2.2,cx=560,cy=1230):
    b=cv2.imread(S+"bld.png"); z=W/941*k; M=np.float32([[z,0,W/2-cx*k],[0,z,H/2-(cy+150)*k]]); return cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
def ui(im,rec=True):
    def u(c):
        c.set_source_rgb(.96,.95,.92); c.set_line_width(9)
        for x,y,dx,dy in ((70,230,1,1),(W-70,230,-1,1),(70,1400,1,-1),(W-70,1400,-1,-1)): c.move_to(x+110*dx,y); c.line_to(x,y); c.line_to(x,y+110*dy); c.stroke()
        c.rectangle(110,270,230,86); fill(c,(.88,.12,.14)); c.arc(152,313,15,0,7); fill(c,(1,1,1)); c.select_font_face("Lilita One"); c.set_font_size(58); c.move_to(184,333); c.set_source_rgb(1,1,1); c.show_text("LIVE")
    return draw(im,u)
def burst(im,x,y,r0,r1,n=11,a0=-3.0,a1=-.14):
    return draw(im,lambda c:[(c.move_to(x+r0*math.cos(t),y+r0*math.sin(t)),c.line_to(x+(r1 if i%2 else r1*.82)*math.cos(t),y+(r1 if i%2 else r1*.82)*math.sin(t)),c.set_source_rgb(.99,.96,.86),c.set_line_width(13),c.stroke()) for i,t in enumerate(np.linspace(a0,a1,n))])
def s07():
    """his viewfinder: Ruby; behind her Filipe hits the bonnet"""
    im=street(1.75,640,1180); im=burst(im,790,1310,215,300); im=hit_car(im,.50,790,1500,7,.88); im=at(im,ruby(5),.80,463,900,330,1130); return ui(im)
def s08():
    """the camera swings to him"""
    return ui(hit_car(street(2.6,830,1262),.80,470,1600,15,1.22))
def paper(c,y,w=1000):
    x=(W-w)/2; c.move_to(x,y); c.line_to(W/2,y+26); c.line_to(W-x,y); c.line_to(W-x+20,y+1900); c.line_to(x-20,y+1900); c.close_path(); fill(c,(.93,.90,.82),12); c.move_to(W/2,y+26); c.line_to(W/2,y+1900); c.set_source_rgb(.62,.58,.50); c.set_line_width(7); c.stroke()
    c.set_source_rgb(.35,.33,.31)
    for s in (0,1):
        X=x+50+s*(w/2); c.rectangle(X,y+80,w/2-100,34); c.fill()
        for i in range(16): c.rectangle(X,y+150+i*44,(w/2-100)*(1 if i%5 else .7),12); c.fill()
def s09():
    """the detective's eyes: the newspaper goes down, and there he is"""
    im=street(2.0,760,1120); im=hit_car(im,.70,540,1290,16,1.25); im=put(im,bag(),.27,540,1100,-4); im=draw(im,lambda c:paper(c,1130)); h=must_hand(); return at(at(im,h,1.7,192,70,110,1290,0),h[:,::-1],1.7,192,70,970,1290,0)
def must_hand():
    h=hand(7); a=h[...,:3]; al=h[...,3:]; f=a/np.maximum(al,.01); l=f.max(2); s=f[...,2]-f[...,0]; w=(s<40)&(l>150); f[w]=f[w]*np.float32((.33,.68,.88)); Y=np.mgrid[:len(a),:a.shape[1]][0]; f[cuffs(l,Y)]=(38,62,84); return np.dstack([f.clip(0,255)*al,al]).astype(np.float32)
def s10():
    """his eyes from the car: the rope comes back, Pam lifts the mug"""
    im=up_wall(np.zeros((H,W,3),np.float32)); im=draw(im,lambda c:(c.rectangle(250,130,620,420),fill(c,(.98,.74,.36),22))); im=at(im,pam("mug"),1.55,151,274,540,545); im=draw(im,lambda c:(c.rectangle(210,540,700,44),fill(c,(.44,.52,.66),12)))
    im=draw(im,lambda c:rope(c,[(760,540),(772,600),(740,760),(800,930),(720,1120),(790,1300)],34)); return at(im,hand(3),1.5,250,130,700,1390,0)
SH=[("01",s01,"0-1.5  Pam"),("02",est,"1.5-4  establishing"),("03a",lambda:s03(0),"4-8.5  ji traukia: jis aukstyn"),("03b",lambda:s03(1),"4-8.5  jis zemyn: stalas i langa"),("03c",s03m,"Pam akimis"),("04",s04,"8.5-10  jo akimis"),("05",s05,"10-11  Perfetto."),("06",s06,"11-13  Vale: Obviously."),("07",s07,"13-16  operatoriaus akimis"),("08",s08,"16-18.5  operatoriaus akimis"),("09",s09,"18.5-20  tyrejo akimis"),("10",s10,"20-24  jo akimis")]
if __name__=="__main__":
    os.makedirs(HERE+"st2",exist_ok=True); w=sys.argv[1:]
    for n,f,t in SH:
        if not w or n in w: cv2.imwrite(HERE+"st2/%s.png"%n,f().clip(0,255).astype(np.uint8))
    T=[cv2.copyMakeBorder(cv2.resize(cv2.imread(HERE+"st2/%s.png"%n),(405,720),interpolation=cv2.INTER_AREA),44,8,6,6,cv2.BORDER_CONSTANT,value=(28,24,30)) for n,f,t in SH]
    for a,(n,f,t) in zip(T,SH): cv2.putText(a,n+"  "+t,(10,30),0,.6,(235,235,235),1,cv2.LINE_AA)
    cv2.imwrite(HERE+"lenta_v2.png",np.vstack([np.hstack(T[:6]),np.hstack(T[6:])]))
