"""Heist 1 "We're Closed", the new concept (three break-ins; Tomas /grill-me 31 Dec): review board. bash fetch.sh; python3 board_v3.py"""
import we_closed_board_v2 as B, we_closed_stills_v1 as A, cv2, numpy as np, math
from we_closed_stills_v1 import W,H,K,OUT,INK,GOLD,surf,over,rr,fs
P=__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/../filipe/"
def pose(n):
    a=cv2.imread(P+"pozos/"+n+".png",-1).astype(np.float32); return a
def put(im,a,s,x,y,flip=False,clip=None):
    """x,y: where the drawing's own (0,0) lands"""
    a=a.copy(); 
    if flip: a=a[:,::-1]
    al=a[...,3:]/255; q=np.dstack([a[...,:3]*al,al]); q=cv2.warpAffine(q,np.float32([[s,0,x],[0,s,y]]),(W,H),flags=cv2.INTER_CUBIC); q[...,3]=q[...,3].clip(0,1); q[...,:3]=np.minimum(q[...,:3].clip(0,255),255*q[...,3:]); return im*(1-q[...,3:])+q[...,:3]
_s=cv2.imread(P+"filipe_lapas.png")
def face(i):
    """portrait i (0 calm, 1 smirk, 2 angry, 3 scared) off the sheet's flat lilac"""
    x0=[195,528,850,1176][i]; a=_s[655:917,x0:x0+296].astype(np.float32); bg=np.median(a[:20].reshape(-1,3),0); d=np.abs(a-bg).max(2); near=(d<14).astype(np.uint8); n,l=cv2.connectedComponents(near,connectivity=4); e=np.unique(np.r_[l[0],l[:,0],l[:,-1]]); keep=~(np.isin(l,e[e>0]))
    keep=cv2.erode(keep.astype(np.uint8),np.ones((3,3),np.uint8),borderValue=1); a=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC).clip(0,255); m=cv2.GaussianBlur(cv2.resize(keep.astype(np.float32),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC),(0,0),2.4); m=np.clip((m-.62)*4,0,1); return np.dstack([a,m*255])
def zoom(im,z,cx,cy): return cv2.warpAffine(np.clip(im,0,255),np.float32([[z,0,540-cx*z],[0,z,960-cy*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def club(sign=False):
    im=cv2.resize(cv2.imread(K+"r2.png"),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); s,c=surf(); c.arc(540,640,82,0,7); fs(c,(.13,.05,.06),8); c.save(); c.translate(540,640); c.scale(2.75,2.75); A.lion(c); c.restore(); im=over(im,s); return B.closed_sign(im,540,1010,1.5,a=.08) if sign else im
def night(im,k=.55): return im*k*np.array([1.12,1.0,.94])
def bub(im,t,box,tip,w=200): return A.bub(im,t,box,tip,w)
def sweat(im,x,y,s=1.):
    q,c=surf(); c.translate(x,y); c.scale(s,s); c.move_to(0,-34); c.curve_to(8,-12,20,0,20,14); c.arc(0,14,20,0,math.pi); c.curve_to(-20,0,-8,-12,0,-34); c.close_path(); fs(c,(.66,.86,.98),6); return over(im,q)
def dadin(sc,cx,by,f=172):
    d,Z=A.dad(f); al=d[...,3]; col=np.where(al[Z+40:Z+300].max(0)>200)[0]; fx=(col[0]+col[-1])/2; return d,sc,cx-fx*sc,by-(720+Z)*sc
S={}
S[1]=bub(put(night(zoom(club(),1.75,430,860),.8),pose("01_Visraktis"),3.05,-560,560),"Perfetto.",(345,250),(300,395))
S[2]=A.leaves(A.room(172,1.25,540,1290),150,.5) if 0 else None
im=A.room(172,1.25,540,1290); w=70; D=A.door(); im[:,:w]=cv2.resize(D[:,:540],(w,H))*.5; im[:,W-w:]=cv2.resize(D[:,540:],(w,H))*.5; S[2]=im
bg3=night(zoom(club(),2.1,540,700),.75)
S[3]=sweat(bub(put(bg3,face(0),1.06,-88,809),"Ciao! Are you open?",(60,290),(222,424)),800,1010,1.3); S[4]=bub(S[2].copy(),"No.",(40,270),(176,346))
def wall():
    s,c=surf(); c.set_source_rgb(.24,.11,.13); c.paint()
    for j in range(0,40):
        for i in range(-1,8): x=i*170+(85 if j%2 else 0); rr(c,x+4,j*52+4,160,44,5); c.set_source_rgb(*((.36,.16,.17) if (i*7+j*3)%5 else (.31,.13,.15))); c.fill()
    return A.arr(s)[...,:3]
z=2.25; ox,oy=-215,330; im=wall(); hole=(int(ox+333*z),int(oy+178*z),int(ox+523*z),int(oy+374*z)); R=A.booth(); r=R.copy(); d,sc,dx,dy=dadin(.50,(hole[0]+hole[2])/2,hole[3]-46); al=d[...,3:]/255; q=cv2.warpAffine(np.dstack([d[...,:3]*al,al]),np.float32([[sc,0,dx],[0,sc,dy]]),(W,H),flags=cv2.INTER_AREA); r=r*(1-q[...,3:])+q[...,:3]; r=A.table(r,hole[3]-46)
im[hole[1]:hole[3],hole[0]:hole[2]]=r[hole[1]:hole[3],hole[0]:hole[2]]; S[5]=bub(put(im,pose("10_Pakelia_langa"),z,ox,oy),"And now?",(150,150),(150,262))
im=A.room(178,1.62,540,1400); s,c=surf()
for x,y,ww,hh in ((0,0,W,150),(0,0,86,H),(W-86,0,86,H),(0,1560,W,H)): c.rectangle(x,y,ww,hh); fs(c,(.62,.38,.18),11)
c.rectangle(86,150,W-172,24); c.set_source_rgba(0,0,0,.35); c.fill(); S[6]=bub(over(im,s),"No.",(56,240),(170,350))
im=A.room(172,.80,730,1640); S[7]=bub(put(im,pose("08_Leidziasi_virve"),1.6,-270,60),"...Per favore?",(290,150),(182,200)); 
s,c=surf(); c.rectangle(-270+308*1.6,-10,14*1.6,80+60*1.6); fs(c,(.85,.64,.34),6); S[7]=over(S[7],s); S[7]=put(S[7],pose("08_Leidziasi_virve"),1.6,-270,60); S[7]=bub(S[7],"...Per favore?",(290,150),(182,200))
S[8]=A.room(187,2.55,700,1920)
S[9]=bub(put(night(zoom(club(True),1.55,700,820),.85),face(2),1.06,-88,809),"Basta!",(330,330),(345,430))
o=B.near(B.opened(A.street("r5.png"))); S[10]=put(o,pose("16_Suolis"),1.55,-60,520); S[11]=bub(B.near(B.opened(A.street("r5.png",(385,1010,.95)))),"...Perfetto.",(200,330),(290,470))
LAB=["0-1.5","1.5-3","3-4.5","4.5-5.5","5.5-7","7-8","8-10","10-11.5","11.5-13","13-15.5","15.5-18"]; T=[]
for i in sorted(S):
    v=np.clip(S[i],0,255).astype(np.uint8); cv2.imwrite(OUT+"n%02d.png"%i,v); t=cv2.resize(v,(400,711),interpolation=cv2.INTER_AREA); g=np.full((770,416,3),255,np.uint8); g[48:759,8:408]=t; cv2.putText(g,"%d   %s s"%(i,LAB[i-1]),(10,34),0,.85,(30,30,30),2,cv2.LINE_AA); T.append(g)
T.append(np.full_like(T[0],255)); cv2.imwrite(OUT+"Were_Closed_lenta_v3.png",np.vstack([np.hstack(T[:6]),np.hstack(T[6:])]))
