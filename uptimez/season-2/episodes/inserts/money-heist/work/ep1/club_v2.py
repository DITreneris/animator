"""Frames 6, 9, 10, 11 on the empty sets, after the 15:59 audit. bash fetch.sh; python3 club_v2.py"""
import sets_v1 as Z, club_v1 as K, cv2, numpy as np, random
from board_v5 import dad,clip,lay
from board_v3 import bub
from we_closed_stills_v1 import W,H,OUT,surf,over,fs
S={}
im=Z.set_window(); im=K.ppl(im,[(250,1120,1.6,"hat"),(845,1075,1.6,"lady",True)]); im=K.smoke(im,3,700,.12); im=lay(im,dad("dad_A"),1.05,540-1288*1.05,470-140*1.05); s,c=surf()
for x,y,ww,hh in ((0,0,W,60),(0,0,74,H),(W-74,0,74,H),(0,1690,W,300)): c.rectangle(x,y,ww,hh); fs(c,(.17,.15,.18),11)
S["6"]=bub(over(im,s),"No.",(56,190),(172,320))
def side(i,t,up):
    im=Z.set_side(tab=False); im=K.ppl(im,[(400,1410,.60,"lady",True,not up),(585,1410,.60,"hat",False,not up)],up=up,rim=(1,.74,.36) if up else K.RIM); im=K.cone(im,430,176,60,800,1330,.10); im=K.smoke(im,5,760,.10); s,c=surf(); Z.table(c,1320); im=over(im,s)
    im=Z.sign(im,898,1095,.66,t); im=lay(im,clip(i),.56,-248,770); s,c=surf(); Z.felt(c,1376) if 0 else None
    if up:
        im=K.glow(im,745,1095,90,(1,.80,.40),.35)
        for x,y,q,f in ((380,900,.4,"r"),(470,780,1.2,"b"),(560,900,2.,None),(610,700,.2,"r"),(330,760,.9,"b")): K.card(c,x,y,q,.95,f)
    K.person(c,880,2120,1.8,"hat",col=(.06,.018,.035),rim=(.40,.16,.12),cig=False); return over(im,s)
S["9"]=side(8,0.,False); S["10a"]=side(10,.36,True)
im=Z.set_sign(); im=Z.sign(im,540,880,2.05,1.,hole=True); im=K.ppl(im,[(110,2010,1.25,"hat"),(400,2010,1.3,"lady"),(690,2010,1.25,"hat"),(985,2010,1.25,"hat")],up=True,rim=(1,.66,.30)); s,c=surf()
for x,y,q,f in ((170,560,.4,"r"),(330,420,1.2,"b"),(760,500,2.,None),(900,640,.2,"r"),(250,1180,.9,"b"),(820,1160,1.7,"r"),(560,330,.6,"b")): K.card(c,x,y,q,1.5,f)
S["10b"]=over(im,s)
T=[]
for k,l in (("6","5.2-6.2 s"),("9","8-8.5 s"),("10a","8.5-8.9 s  BANG"),("10b","8.9-9.6 s")):
    v=np.clip(S[k],0,255).astype(np.uint8); cv2.imwrite(OUT+"d%s.png"%k,v); g=np.full((1012,556,3),255,np.uint8); g[46:1006,8:548]=cv2.resize(v,(540,960),interpolation=cv2.INTER_AREA); cv2.putText(g,k+"   "+l,(12,34),0,.9,(30,30,30),2,cv2.LINE_AA); T.append(g)
cv2.imwrite(OUT+"We_Closed_klubas_v2.png",np.hstack(T))
