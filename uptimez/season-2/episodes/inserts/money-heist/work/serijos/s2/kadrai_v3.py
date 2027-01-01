"""Going Up v3 (after the grill, 1 Jan 17:50): the bag flies from 0.0 s, one push-in, the camera rides with the lift, Ruby only first and last, Otto silent.   python3 kadrai_v3.py [01 ...]"""
import sys; WANT=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"/home/claude/ag/heist/serijos/s2")
from build import *; import build as S
keep=S.say; c=lambda j: RY[j]+WH/2; W=640; KN=1080/W; OT=(1,4)
def dim(im,act):
    """windows whose gag is over go down a step, so the lit one leads the eye"""
    im=im.copy()
    for i,j in ((2,0),(2,1),(1,2),(1,3),(2,3),(1,4)):
        if (i,j) not in act: s=win(im,i,j,1); im[s]=im[s]*.50+np.float32((58,34,24))*.16
    return im
def otto_in(im,buzz):
    o=im.copy(); s=win(im,*OT,1); im=im.copy(); im[s]=PL[s]; im=stick(im,rgba(PK+"otto_graztas.png"),.19,500,990,CX[1]+66,b_(4)+2)
    if buzz: im=paint(im,lambda c_:([(c_.move_to(CX[1]+x0,RY[4]+y0),c_.line_to(CX[1]+x1,RY[4]+y1)) for x0,y0,x1,y1 in ((140,60,152,48),(146,76,162,74),(140,92,152,102))],c_.set_source_rgb(1,1,1),c_.set_line_width(6),c_.stroke()))
    o[s]=im[s]; return o
def car(im):
    X0,Y0=118+(958-DENT[0])*.40,1500; im=paint(im,lambda c_:(c_.save(),c_.translate(X0,Y0-2),c_.scale(320,16.8),c_.arc(0,0,1,0,7),c_.restore(),c_.set_source_rgba(.06,.07,.14,.75),c_.fill()))
    for part in ("back","front"): im=stick(im,don_car(part),.40,958,1010,X0,Y0)
    return im
def sc(cab,rider,lit,act,otto=False,buzz=False,**k): return scene(cab,rider,lit,extra=lambda im: dim(otto_in(im,buzz) if otto else im,act),**k)
def near(im,cy,t=None,x=0,y=0,w=0,h=0,tip=None,size=0):
    H=W*16/9; y0=min(max(0,cy-H*.52),1920-H); q=cv2.resize(im.astype(np.float32)[int(y0*Z):int((y0+H)*Z),395*Z:1035*Z],(OW,OH),interpolation=cv2.INTER_CUBIC).clip(0,255)
    if not t: return q
    T=((tip[0]-395)*KN,(tip[1]-y0)*KN); bx=min(max(T[0],x+60),x+w-60); B=(bx,y+h) if T[1]>y+h else (bx,y) if T[1]<y else ((x+w if T[0]>x+w else x),y+h/2); return keep(q,t,x,y,w,h,T,size,B)
def streak(im,y0,y1,xs): return paint(im,lambda c_:([(c_.move_to(x,y0+d),c_.line_to(x,y1+d)) for x,d in xs],c_.set_source_rgba(1,1,1,.85),c_.set_line_width(6),c_.stroke()))
def k01():
    """0.0 s: the bag is in the air, Cain has thrown it from the lift; the whole house is dark"""
    def o(im):
        im=stick(im,bag(),.105,600,690,CX[2]+148,RY[0]+92,-16); im=paint(im,lambda c_:([(c_.move_to(x,y),c_.line_to(x+26,y-3)) for x,y in ((792,278),(798,296),(790,314))],c_.set_source_rgb(1,1,1),c_.set_line_width(6),c_.stroke()))
        return keep(im,"Guard this.",520,446,380,130,(862,384),68,(856,446))
    return sc(RY[0],lambda im: man(im,cainp(1),172,XC+6,fy(0),True),("robot",),{(2,0)},bag_=False,door=0,lamp=0,up_=False,over_=o)
def k02():
    """1.3 s: one push-in; Cain is home already, the empty lift drops"""
    im=sc(RY[3]-60,None,("robot","cain"),{(2,1)},lamp=3,up_=False,rub=False); im=streak(im,RY[3]-190,RY[3]-80,((LX+40,0),(LX+75,-26),(LX+112,6))); return near(car(im),c(2)+30)
def k03(): return near(car(sc(RY[4],st("reakcijos",5,158,4),("robot","cain"),{OT},otto=True,buzz=True,lamp=4,rub=False)),c(4)-175)
def k04(): return near(car(sc(RY[3],st("reakcijos",12,142,3),("robot","cain","must","tv"),{(1,3),(2,3)},otto=True,mus=3,lamp=3,rub=False)),c(3),"Shh!",60,560,360,200,(506,866),120)
def k05(): return near(sc(RY[2],st("tarp",3,160,2),("robot","cain","must","tv","vale"),{(1,2)},otto=True,mus=2,lamp=2,rub=False),c(2),"Not impressed.",30,560,600,180,(492,652),84)
def k06():
    def r(im): im=man(coil(im,LX+LW-30,fy(1)-6,18),F("reakcijos",3),158,XC-3,fy(1)+2,True); return stick(im,cainp(2),172/231,97,120,XC-29,b_(1)-3-172*(231-120)/231)
    return near(sc(RY[1],r,("robot","cain","must","tv","vale"),{(2,1)},otto=True,mus=2,cain=1,door=1,lamp=1,rub=False),c(1),"Vote Cain!",330,1090,540,190,(742,575),96)
def k07():
    im=sc(RY[0],st("reakcijos",1,160,0),("robot","cain","must","tv","vale"),{(2,0)},otto=True,mus=2,door=0,lamp=0,cn=1,rub=False)
    im=paint(im,lambda c_:(c_.move_to(CX[2]+88,RY[0]+58),c_.line_to(LX+LW-24,RY[0]+16),c_.line_to(LX+LW-24,b_(0)-4),c_.close_path(),c_.set_source_rgba(.35,.95,1,.34),c_.fill(),c_.move_to(LX+16,RY[0]+88),c_.line_to(LX+LW-24,RY[0]+98),c_.set_source_rgba(.75,1,1,.95),c_.set_line_width(6),c_.stroke()))
    return near(im,c(0),"Zero results.",30,760,560,180,(CX[2]+30,b_(0)-64),88)
def bagman(im): im=man(im,F("reakcijos",16),164,XC-34,fy(0),True); im=coil(im,LX+LW-36,fy(0)-6,20); return stick(im,bag(),.100,600,520,XC-BX,b_(0)-BY,-4)
ALL=("robot","must","tv","vale","cain")
def k08(): return near(sc(RY[0],bagman,ALL,{(2,0)},otto=True,bag_=False,mus=2,door=0,lamp=0,cn=1,rub=False),c(0),"Perfetto.",560,760,440,190,(858,388),100)
def k09(): return sc(RY[0],bagman,ALL,{(2,0)},otto=True,bag_=False,mus=2,door=0,lamp=0,nr=0,cn=1)
SH=[("01",k01,"0-1.3 krepsys lekia"),("02",k02,"1.3-2.5 liftas krenta"),("03",k03,"2.5-5 Otto, bzzz"),("04",k04,"5-7.8 tyrejas"),("05",k05,"7.8-10.4 Vale"),("06",k06,"10.4-14 Cain"),("07",k07,"14-17 robotas"),("08",k08,"17-18.6 paima"),("09",k09,"18.6-19.8 atitraukimas"),("10",S.s09,"19.8-22 veidrodis"),("11",S.s10,"22-24 Perfect.")]
if __name__=="__main__":
    os.makedirs(ME+"v3",exist_ok=True)
    for n,f,t in SH:
        if WANT and n not in WANT: continue
        cv2.imwrite(ME+"v3/%s.png"%n,cv2.resize(f().clip(0,255).astype(np.uint8),(1080,1920),interpolation=cv2.INTER_AREA))
    T=[cv2.copyMakeBorder(cv2.resize(cv2.imread(ME+"v3/%s.png"%n),(450,800),interpolation=cv2.INTER_AREA),48,10,7,7,cv2.BORDER_CONSTANT,value=(255,255,255)) for n,f,t in SH]
    for q,(n,f,t) in zip(T,SH): cv2.putText(q,n+"  "+t,(10,34),0,.82,(25,25,25),2,cv2.LINE_AA)
    T.append(np.full_like(T[0],255)); cv2.imwrite(ME+"Going_Up_kadrai_v3.png",np.vstack([np.hstack(T[:6]),np.hstack(T[6:])]))
