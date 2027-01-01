"""The club on Tomas's five Gemini sets, and his clip of Filipe walking in (31 Dec 16:11). bash fetch.sh; python3 club_v3.py"""
import board_v4 as Q, sets_v1 as Z, club_v1 as K, we_closed_board_v2 as B, we_closed_stills_v1 as A, cv2, numpy as np
from board_v5 import dad,clip,lay,streak
from board_v3 import bub,put
from we_closed_stills_v1 import W,H,OUT,surf,over,fs
G=OUT+"dekoracijos/gemini/"
def plate(n):
    p=cv2.resize(cv2.imread(G+n+".jpg"),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32); at={"1_durys":(912,1560),"4_suvis":(914,1480)}.get(n)
    if at: s,c=surf(); K.card(c,at[0],at[1],.42,1.42,"b"); p=over(p,s)
    return p
def shade(im,x,y,rx,ry,lo): 
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2)); return im*(lo+(1.06-lo)*g)[...,None]
def front(im,pl,yc,ye):
    """the table (rim included) back over whoever sits behind it"""
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); y=yc+(ye-yc)*((xx-540)/540)**2; m=np.clip(yy-y+.5,0,1)[...,None]; return im*(1-m)+pl*m
S={}
P=shade(plate("1_durys"),540,900,620,1150,.30); s,c=surf(); K.person(c,1000,1330,1.15,"hat",col=(.05,.015,.035),rim=(.36,.14,.10)); im=K.glow(over(P,s),899,1039,44,(1,.45,.1),.7); im=lay(im,dad("dad_A"),.98,540-1288*.98,455-140*.98); im=front(im,P,1383,1409)
w=70; d=A.door(); im[:,:w]=cv2.resize(d[:,:540],(w,H))*.5; im[:,W-w:]=cv2.resize(d[:,540:],(w,H))*.5; S["4"]=bub(im,"No.",(56,200),(168,315))
im=shade(plate("2_langas"),540,700,560,900,.34); im=K.ppl(im,[(250,1120,1.6,"hat"),(845,1075,1.6,"lady",True)]); im=lay(im,dad("dad_A"),1.05,540-1288*1.05,500-140*1.05); s,c=surf()
for x,y,ww,hh in ((0,0,W,44),(0,0,74,H),(W-74,0,74,H),(0,1690,W,300)): c.rectangle(x,y,ww,hh); fs(c,(.17,.15,.18),11)
S["6"]=bub(over(im,s),"No.",(56,205),(172,335))
P=plate("3_virve"); im=shade(P,540,1050,720,1000,.5); C=dad("dad_C"); k=.80; ox,oy=-432,40; im=lay(im,C,k,ox,oy)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); m=np.clip((1-np.sqrt(((xx-540)/503)**2+((yy-1248)/434)**2))*400,0,1)[...,None]; im=im*(1-m)+shade(P,540,1050,720,1000,.5)*m
a=C.copy(); yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; a[...,3]*=((xx<1040)|((xx<1092)&(yy>960)))&(yy>700); im=lay(im,a,k,ox,oy); s,c=surf()
for q in ((975,1080,-1.25,"lady"),(960,1450,-1.35,"hat"),(640,1720,.12,"hat"),(255,1690,.45,"lady"),(75,1370,1.35,"hat")): K.top(c,*q)
S["7"]=over(im,s)
def side(i,t,up):
    P=shade(plate("4_suvis"),560,1080,560,760,.42); im=K.ppl(P,[(395,1390,.60,"lady",True,not up),(585,1390,.60,"hat",False,not up)],up=up,rim=(1,.74,.36) if up else K.RIM); im=lay(im,clip(i),.56,-248,770) if 0 else im
    im=Z.sign(im,898,1094,.66,t); im=lay(im,clip(i),.56,-248,770); im=front(im,P,1283,1314)
    if up:
        im=K.glow(im,745,1095,90,(1,.80,.40),.35); s,c=surf()
        for x,y,q,f in ((380,900,.4,"r"),(470,780,1.2,"b"),(560,900,2.,None),(610,700,.2,"r"),(330,760,.9,"b")): K.card(c,x,y,q,.95,f)
        im=over(im,s)
    s,c=surf(); K.person(c,900,2150,1.7,"hat",col=(.06,.018,.035),rim=(.40,.16,.12),cig=False); return over(im,s)
S["9"]=side(8,0.,False); S["10a"]=side(10,.36,True)
im=Z.sign(shade(plate("5_zenklas"),540,880,620,700,.40),540,880,2.05,1.,hole=True); im=K.ppl(im,[(110,2010,1.25,"hat"),(400,2010,1.3,"lady"),(690,2010,1.25,"hat"),(985,2010,1.25,"hat")],up=True,rim=(1,.66,.30)); s,c=surf()
for x,y,q,f in ((250,300,.4,"r"),(400,480,1.2,"b"),(700,420,2.,None),(840,250,.2,"r"),(250,1180,.9,"b"),(820,1160,1.7,"r"),(560,250,.6,"b")): K.card(c,x,y,q,1.5,f)
S["10b"]=over(im,s)
def walk(i):
    """his clip on flat blue: the door frame and Filipe cut out"""
    c=cv2.VideoCapture(OUT+"klipai/v6_ieina.mp4"); c.set(1,i); f=c.read()[1].astype(np.float32); bg=np.median(f[:60,:60].reshape(-1,3),0); d=np.abs(f-bg).max(2); near=(d<16).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(near,connectivity=4); m=np.isin(l,[j for j in range(1,n) if st[j,4]>150]).astype(np.uint8); m=cv2.dilate(m,np.ones((3,3),np.uint8)); al=1-cv2.GaussianBlur(m.astype(np.float32),(0,0),.8); return np.dstack([f,al*255])
def enter(i):
    im=A.street("r5.png"); s,c=surf(); c.rectangle(222,706,564,720); fs(c,(.20,.23,.35),8); im=over(im,s); k=.70; a=cv2.resize(walk(i),None,fx=k,fy=k,interpolation=cv2.INTER_AREA); im=put(im,a,1.,505-873*k,1422-1106*k); im=B.near(im,cx=440,y0=520,w=760); return Q.opn(im,838,640,.86)
for i in (0,20,47): S["13_%d"%i]=enter(i)
T=[]
for k_,l in (("4","3.5-4.2"),("6","5.2-6.2"),("7","6.2-7"),("9","8-8.5"),("10a","8.5-8.9 BANG"),("10b","8.9-9.6"),("13_0","ieina"),("13_20",""),("13_47","durys uzsidaro")):
    v=np.clip(S[k_],0,255).astype(np.uint8); cv2.imwrite(OUT+"e%s.png"%k_,v); g=np.full((760,416,3),255,np.uint8); g[42:753,8:408]=cv2.resize(v,(400,711),interpolation=cv2.INTER_AREA); cv2.putText(g,k_.split("_")[0]+"   "+l,(12,31),0,.8,(30,30,30),2,cv2.LINE_AA); T.append(g)
T.append(np.full_like(T[0],255)); cv2.imwrite(OUT+"We_Closed_klubas_v3.png",np.vstack([np.hstack(T[:5]),np.hstack(T[5:])]))
