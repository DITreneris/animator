"""The shot scene with Tomas's five guests in place of the shadows (31 Dec 16:47). bash fetch.sh; python3 scene_v2.py"""
import props_in as P, club_v3 as V, club_v1 as K, sets_v1 as Z, neon_v1 as N, guests as G, we_closed_stills_v1 as A, cv2, numpy as np
from board_v5 import dad,clip,lay
from board_v3 import bub,put
from we_closed_stills_v1 import W,H,OUT,surf,over,fs
def g(im,n,x0,x1,k=1.,dx=0,dy=0,b=1.,flip=False):
    a=G.cut(n)[:, x0:x1].copy(); a[...,:3]*=b; return put(im,cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA),1.,dx,dy) if not flip else put(im,cv2.resize(a[:,::-1],None,fx=k,fy=k,interpolation=cv2.INTER_AREA),1.,dx,dy)
S={}
# 4: the door; one guest in the dark
Pf=V.shade(V.plate("1_durys"),540,900,620,1150,.30); im=g(Pf,"bar_1",0,540,1.,640,60,.20,True); s,c=surf(); P.prop(c,"11_Cigar",862,1000,-90,.15); im=K.glow(over(im,s),0,0,1,(1,.45,.1),0); im=K.glow(im,905,994,42,(1,.45,.1),.7); im=lay(im,dad("dad_A"),.98,540-1288*.98,455-140*.98); im=V.front(im,Pf,1383,1409)
w=70; d=A.door(); im[:,:w]=cv2.resize(d[:,:540],(w,H))*.5; im[:,W-w:]=cv2.resize(d[:,540:],(w,H))*.5; S["4"]=bub(im,"No.",(56,200),(168,315))
# 6: the window; two of them
im=V.shade(N.neon(28),540,700,560,900,.34); im=g(im,"bar_1",0,540,1.25,-120,-330,.55); im=g(im,"bar_1",560,1010,1.25,600,-420,.55); im=lay(im,dad("dad_A"),1.05,540-1288*1.05,500-140*1.05); s,c=surf()
for x,y,ww,hh in ((0,0,W,44),(0,0,74,H),(W-74,0,74,H),(0,1690,W,300)): c.rectangle(x,y,ww,hh); fs(c,(.17,.15,.18),11)
S["6"]=bub(over(im,s),"No.",(56,120),(172,335))
# 7: from the rope; all five
Pa=V.shade(V.plate("3_virve"),540,1050,720,1000,.62); C=dad("dad_C"); k=.80; ox,oy=-432,40; im=lay(Pa,C,k,ox,oy); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); m=np.clip((1-np.sqrt(((xx-540)/503)**2+((yy-1248)/434)**2))*400,0,1)[...,None]; im=im*(1-m)+Pa*m
a=C.copy(); yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; a[...,3]*=((xx<1040)|((xx<1092)&(yy>960)))&(yy>700); im=lay(im,a,k,ox,oy); s,c=surf(); T1=(.93,.62,.42); T2=(.50,.29,.18)
for q,col,hair,sk in (((975,1080,-1.25,"lady"),(.60,.07,.12),(.13,.10,.12),T1),((960,1450,-1.35,"man"),(.90,.82,.70),(.12,.09,.08),T2),((640,1720,.12,"bald"),(.20,.15,.16),(.72,.68,.66),T1),((255,1690,.45,"lady"),(.36,.12,.38),(.85,.60,.25),T1),((75,1370,1.35,"man"),(.09,.14,.20),(.35,.17,.10),T1)): K.top(c,*q[:3],{"man":"hat","bald":"bald","lady":"lady"}[q[3]],col,hair,sk)
S["7"]=over(im,s)
def full(n): return cv2.resize(cv2.imread(OUT+"sveciai/"+n+".webp"),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
def crop(im,x,y,w): h=w*16/9; return cv2.resize(im[int(y):int(y+h),int(x):int(x+w)],(W,H),interpolation=cv2.INTER_CUBIC)
def spade(im): s,c=surf(); K.card(c,914,1480,.42,1.42,"b"); return over(im,s)
S["9a"]=V.shade(spade(full("poker_1")),540,1100,700,800,.6)
def side(i,t,up):
    Q=V.shade(V.plate("4_suvis"),560,1080,560,760,.45); im=Z.sign(Q,898,1094,.66,t); im=lay(im,clip(i),.56,-248,770); im=V.front(im,Q,1283,1314); return K.glow(im,745,1095,110,(1,.80,.40),.4) if up else im
S["9b"]=side(8,0.,False); S["10a"]=side(10,.36,True)
im=Z.sign(V.shade(V.plate("5_zenklas"),540,880,620,700,.40),540,880,2.05,1.,hole=True); S["10b"]=im
def cards(im,L):
    s,c=surf()
    for x,y,q,f,k in L: K.card(c,x,y,q,k,f)
    return over(im,s)
S["10c"]=cards(V.shade(spade(full("poker_3")),540,1000,800,900,.75),((150,420,.4,"r",1.6),(420,260,1.2,"b",1.5),(700,380,2.,None,1.7),(930,250,.3,"r",1.5),(560,520,.9,"b",1.4)))
S["10d"]=V.shade(full("bar_3"),540,1000,800,900,.75)
im=V.shade(N.neon(92),540,860,700,760,.42); im=g(im,"bar_4",0,540,1.12,-250,420,.8); im=g(im,"bar_4",540,1080,1.12,745,420,.8); im=lay(im,dad("dad_A"),.80,540-1288*.80,1175-140*.80); S["10e"]=im
if __name__=="__main__":
    T=[]
    for k_,l in (("4","No."),("6","No."),("7","is virsaus"),("9a","klubas pilnas"),("9b","taiko"),("10a","BANG"),("10b","CLOSED"),("10c","pokeris"),("10d","baras"),("10e","neonas")):
        v=np.clip(S[k_],0,255).astype(np.uint8); cv2.imwrite(OUT+"s%s.png"%k_,v); q=np.full((760,416,3),255,np.uint8); q[42:753,8:408]=cv2.resize(v,(400,711),interpolation=cv2.INTER_AREA); cv2.putText(q,k_+"  "+l,(12,31),0,.8,(30,30,30),2,cv2.LINE_AA); T.append(q)
    cv2.imwrite(OUT+"We_Closed_suvio_scena_v2.png",np.vstack([np.hstack(T[:5]),np.hstack(T[5:])]))
