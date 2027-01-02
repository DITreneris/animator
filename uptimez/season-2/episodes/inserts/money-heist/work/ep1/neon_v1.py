"""Tomas's neon clip (v8_house_b, the right spelling) as Dad's last word after CLOSED. bash fetch.sh; python3 neon_v1.py"""
import props_in, club_v3 as V, club_v1 as K, cv2, numpy as np
from board_v5 import dad,lay
from board_v3 import bub
from we_closed_stills_v1 import W,H,OUT,surf,over,fs
def neon(i): c=cv2.VideoCapture(OUT+"klipai/v8_house_b.mp4"); c.set(1,i); return cv2.resize(c.read()[1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
def last(i,lit):
    im=neon(i); im=V.shade(im,540,860,700,760,.42 if lit else .34); s,c=surf(); r=(1,.62,.36) if lit else (.40,.16,.12)
    for x,y,k,kd in ((62,1960,1.22,"hat"),(1010,1960,1.3,"lady")): K.person(c,x,y,k,kd,up=True,rim=r,cig=False)
    im=over(im,s); im=lay(im,dad("dad_A"),.80,540-1288*.80,1175-140*.80); return im
def window():
    im=V.shade(neon(28),540,700,560,900,.34); im=K.ppl(im,[(250,1120,1.6,"hat"),(845,1075,1.6,"lady",True)]); im=lay(im,dad("dad_A"),1.05,540-1288*1.05,500-140*1.05); s,c=surf()
    for x,y,ww,hh in ((0,0,W,44),(0,0,74,H),(W-74,0,74,H),(0,1690,W,300)): c.rectangle(x,y,ww,hh); fs(c,(.17,.15,.18),11)
    return bub(over(im,s),"No.",(56,205),(172,335))
S=[("6   langas, neonas isjungtas",window()),("10b   CLOSED",V.S["10b"]),("10c   tamsu",last(125,False)),("10c   HOUSE",last(78,True)),("10c   Always",last(83,True)),("10c   WINS",last(88,True))]
T=[]
for j,(l,v) in enumerate(S):
    v=np.clip(v,0,255).astype(np.uint8); cv2.imwrite(OUT+"h%d.png"%j,v); g=np.full((760,416,3),255,np.uint8); g[42:753,8:408]=cv2.resize(v,(400,711),interpolation=cv2.INTER_AREA); cv2.putText(g,l,(10,30),0,.72,(30,30,30),2,cv2.LINE_AA); T.append(g)
cv2.imwrite(OUT+"We_Closed_neonas_v1.png",np.hstack(T))
