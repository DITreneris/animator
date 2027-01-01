"""Heist 1 "We're Closed", board v5: Tomas's three Dad angles and the shot (31 Dec 15:45), shots and glass during the run (15:46). bash fetch.sh; python3 board_v5.py"""
import board_v4 as Q, we_closed_board_v2 as B, we_closed_stills_v1 as A, cv2, numpy as np, math, random
from board_v3 import put,pose,face,bub,sweat,wall
from we_closed_stills_v1 import W,H,OUT,INK,surf,over,fs,rr
D=__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/dad/"
def key(im):
    a=im.astype(np.float32); b,g,r=a[...,0],a[...,1],a[...,2]; e=g-np.maximum(b,r); al=1-np.clip((e-14)/62,0,1); a[...,1]=np.minimum(g,np.maximum(b,r)+4); c=np.dstack([a,al*255])
    bg=e>50; c[...,3]=np.where(bg,0,c[...,3]); return c
def dad(n): return key(cv2.imread(D+n+".jpg"))
def clip(i): c=cv2.VideoCapture(D+"dad_shot.mp4"); c.set(1,i); return key(c.read()[1])
def lay(im,a,s,x,y,flip=False):
    a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); return put(im,a,1.,x,y,flip)
def star(im,x,y,R,seed=1):
    s,c=surf(); rnd=random.Random(seed)
    for col,k in (((1,.95,.75),1.),((1,.72,.16),.62)):
        for i in range(18): a=i*math.pi/9; q=R*k*(1 if i%2==0 else .45)*(.8+.4*rnd.random()); (c.move_to if i==0 else c.line_to)(x+q*math.cos(a),y+q*math.sin(a))
        c.close_path(); fs(c,col,6)
    return over(im,s)
def shards(im,x,y,n,sp,seed=3,up=.3):
    s,c=surf(); rnd=random.Random(seed)
    for i in range(n):
        a=rnd.random()*2*math.pi; d=sp*(.25+.75*rnd.random()); cx,cy=x+d*math.cos(a),y+d*math.sin(a)-up*sp; q=14+rnd.random()*34; t=rnd.random()*6
        for j in range(3): u=t+j*2.1+rnd.random()*.6; (c.move_to if j==0 else c.line_to)(cx+q*math.cos(u),cy+q*(.7 if j else 1.2)*math.sin(u))
        c.close_path(); fs(c,(.74,.90,.97),5)
    return over(im,s)
def streak(im,y,x0,x1):
    s,c=surf(); c.set_line_width(9); c.set_source_rgba(1,.88,.45,.95); c.move_to(x0,y); c.line_to(x1,y-8); c.stroke(); c.set_line_width(4); c.set_source_rgba(1,1,1,.8); c.move_to(x0+60,y+16); c.line_to(x1-80,y+10); c.stroke(); return over(im,s)
O=Q.S; S={}; S[1]=O[1]; S[3]=O[3]; S[5]=O[5]; S[8]=O[8]
# door: from the front, whole head
im=A.booth(); im=lay(im,dad("dad_A"),.98,540-1288*.98,430-140*.98); im=A.table(im,1560); w=70; d=A.door(); im[:,:w]=cv2.resize(d[:,:540],(w,H))*.5; im[:,W-w:]=cv2.resize(d[:,540:],(w,H))*.5; S[2]=im; S[4]=bub(im.copy(),"No.",(56,190),(168,300))
# window: from below, over the sill
s,c=surf(); c.set_source_rgb(.16,.05,.10); c.paint(); im=A.arr(s)[...,:3]; s,c=surf()
for y in (250,330): c.set_line_width(20); c.set_source_rgb(.95,.22,.42); c.move_to(-20,y+60); c.line_to(540,y); c.line_to(1100,y+60); c.stroke()
im=lay(over(im,s),dad("dad_B"),1.05,540-1288*1.05,420-160*1.05); s,c=surf()
for x,y,ww,hh in ((0,0,W,120),(0,0,74,H),(W-74,0,74,H),(0,1690,W,300)): c.rectangle(x,y,ww,hh); fs(c,(.17,.15,.18),11)
S[6]=bub(over(im,s),"No.",(56,210),(180,330))
# rope: his own view from above
s,c=surf(); c.set_source_rgb(.34,.07,.12); c.paint(); c.set_line_width(26); c.set_source_rgb(.74,.55,.20); c.arc(540,980,640,0,7); c.stroke(); c.set_line_width(8); c.arc(540,980,590,0,7); c.stroke(); im=A.arr(s)[...,:3]
s,c=surf(); c.save(); c.translate(560,1010); c.scale(1.25,1); c.arc(0,0,330,0,7); c.restore(); c.set_source_rgba(0,0,0,.28); c.fill(); im=lay(over(im,s),dad("dad_C"),.92,560-1290*.92,960-740*.92)
s,c=surf()
c.move_to(900,-20); c.line_to(975,-20); c.line_to(880,640); c.line_to(862,640); c.close_path(); fs(c,(.85,.64,.34),7); S[7]=over(im,s)
# the shot, from the side; the sign answers
def side(i,word,ang):
    im=A.booth(); im=lay(im,clip(i),.62,-245,650); im=A.table(im,1310); return B.closed_sign(im,938,1010 if i<10 else 850,.92,word,ang)
S[9]=side(8,"OPEN",0); S[10]=side(10,"CLOSED",-.2); 
# the run: he looks back; glass behind him
im=wall(); s,c=surf(); c.rectangle(-20,1620,W+40,400); fs(c,(.22,.24,.36),9)
for y in (70,128): rr(c,-30,y,W+60,20,10); c.set_source_rgb(.90,.20,.30); c.fill()
c.rectangle(40,470,400,470); fs(c,(.17,.15,.18),11); c.rectangle(76,506,328,398); fs(c,(.62,.10,.18),7)
P=((76,506),(230,506),(190,590),(120,610),(130,720),(76,760)),((404,904),(404,740),(330,790),(300,850),(220,904)),((404,506),(404,610),(350,570),(330,506))
for p in P:
    for j,(x,y) in enumerate(p): (c.move_to if j==0 else c.line_to)(x,y)
    c.close_path(); fs(c,(.74,.90,.97),6)
im=shards(over(im,s),250,740,26,420); im=streak(streak(im,700,-20,330),1010,-20,240); im=put(im,pose("15_Atsigrezia"),2.0,-30,520); S[11]=bub(im,"Basta!",(330,225),(330,318))
# UptimeZ, still shut; bullets and lamp glass
im=streak(streak(O[11].copy(),1180,-20,170),1330,-20,60); S[12]=shards(im,120,820,16,210,seed=8)
S[13]=streak(O[12].copy(),1010,-20,120); S[14]=B.near(A.street("r5.png")); S[14]=Q.opn(S[14],250,900,1.5); S[15]=O[14]
LAB=["0-1","1-2","2-3.5","3.5-4.2","4.2-5.2","5.2-6","6-6.8","6.8-8","8-8.6","8.6-9.4","9.4-10.6","10.6-11.7","11.7-12.5","12.5-13.3","13.3-15.5"]; T=[]
for i in sorted(S):
    v=np.clip(S[i],0,255).astype(np.uint8); cv2.imwrite(OUT+"q%02d.png"%i,v); t=cv2.resize(v,(330,587),interpolation=cv2.INTER_AREA); g=np.full((645,346,3),255,np.uint8); g[48:635,8:338]=t; cv2.putText(g,"%d   %s s"%(i,LAB[i-1]),(10,34),0,.8,(30,30,30),2,cv2.LINE_AA); T.append(g)
T.append(np.full_like(T[0],255)); cv2.imwrite(OUT+"Were_Closed_lenta_v5.png",np.vstack([np.hstack(T[:8]),np.hstack(T[8:])]))
