"""Heist 1 "We're Closed", board v4 after two outside audits (31 Dec). bash fetch.sh; python3 board_v4.py"""
import board_v3 as V, we_closed_board_v2 as B, we_closed_stills_v1 as A, cv2, numpy as np
from board_v3 import put,pose,face,bub,sweat,night,zoom,club,wall
from we_closed_stills_v1 import W,H,OUT,INK,surf,over,fs,rr
O=V.S; S={}
S[1]=O[1]; S[2]=O[2]; S[3]=O[3]; S[4]=O[4]
# 5: he stands on the pavement; the window is black like the club
im=wall(); s,c=surf(); c.rectangle(-20,1730,W+40,300); fs(c,(.22,.24,.36),9); c.set_source_rgb(.10,.10,.16); c.set_line_width(6)
for a,b in ((180,60),(470,400),(770,760),(1040,1110)): c.move_to(a,1734); c.line_to(b,1920); c.stroke()
for y in (70,128): rr(c,-30,y,W+60,20,10); c.set_source_rgb(.90,.20,.30); c.fill()
im=over(im,s); R=O[5].copy(); z=2.25; ox,oy=-215,330; p=pose("10_Pakelia_langa").copy(); bl,g,r=p[...,0],p[...,1],p[...,2]; w=(bl<78)&(r>70)&(r-bl>45)&(np.arange(704)[None]>(288+40*((np.arange(704)[:,None]>225)&(np.arange(704)[:,None]<283)))); Y=(.11*bl+.59*g+.3*r)[...,None]; dark=np.clip(Y*np.array([.42,.36,.36])+8,0,255); p[...,:3]=np.where(w[...,None],dark,p[...,:3])
hx0,hy0,hx1,hy1=V.hole; im[hy0:hy1,hx0:hx1]=V.r[hy0:hy1,hx0:hx1]; S[5]=bub(put(im,p,z,ox,oy),"And now?",(150,150),(150,262))
# 6: the same Dad; black frame
im=A.room(178,1.62,540,1400); s,c=surf()
for x,y,ww,hh in ((0,0,W,150),(0,0,86,H),(W-86,0,86,H),(0,1560,W,H)): c.rectangle(x,y,ww,hh); fs(c,(.17,.15,.18),11)
S[6]=bub(over(im,s),"No.",(56,240),(170,350))
# 7: rope, wide, no words;  8: his face, the elegance gone
im=A.room(172,.80,730,1640); s,c=surf(); c.rectangle(-270+308*1.6,-10,14*1.6,80+60*1.6); fs(c,(.85,.64,.34),6); S[7]=put(over(im,s),pose("08_Leidziasi_virve"),1.6,-270,60)
im=zoom(A.booth(),1.5,540,620); s,c=surf(); c.rectangle(820,-10,44,H+20); fs(c,(.85,.64,.34),9); c.set_source_rgb(.55,.36,.16); c.set_line_width(6)
for y in range(-20,H,52): c.move_to(824,y+34); c.line_to(860,y); c.stroke()
im=put(over(im,s),face(3),1.06,-120,809); im=sweat(sweat(sweat(im,820,980,1.3),160,1130,1.1),770,1190,.9); S[8]=bub(im,"...Per favore?",(40,300),(205,424))
S[9]=O[8]
# 10: CLOSED whole, over his head
im=B.closed_sign(zoom(club(),1.25,540,1130),540,560,2.3,a=.06); S[10]=bub(put(night(im,.85),face(2),.98,-40,892),"Basta!",(30,400),(190,478))
# 11: the shut door says OPEN;  12: it opens before he touches it
S[11]=put(A.street("r5.png",(385,1010,1.5)),pose("14_Sprintas"),1.2,-230,960)
def opn(im,x,y,k):
    s,c=surf(); c.translate(x,y); c.scale(k,k); c.set_source_rgb(*INK); c.set_line_width(4); c.move_to(-60,-40); c.line_to(0,-95); c.line_to(60,-40); c.stroke(); rr(c,-105,-42,210,88,12); fs(c,(.80,.13,.14),7); c.select_font_face("Lilita One"); c.set_font_size(66); e=c.text_extents("OPEN"); c.move_to(-e.width/2-e.x_bearing,24); c.set_source_rgb(1,.97,.9); c.show_text("OPEN"); return over(im,s)
o=opn(B.near(B.opened(A.street("r5.png"))),200,860,1.35); S[13]=o; S[12]=put(o,pose("16_Suolis"),1.55,-60,520)
# 14: he is back in the picture
lob=cv2.imread(A.K+"lob.png"); h,w0=lob.shape[:2]; cw=int(h*9/16*.62); ch=int(h*.62); x0=(w0-cw)//2; bg=cv2.resize(lob[int(h*.2):int(h*.2)+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
im=put(bg,face(1),1.06,-88,809); s,c=surf()
for x,y,a,k in ((500,860,-.5,1.),(610,850,.55,.85),(395,905,-1.2,.7)):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(k,k); c.move_to(0,40); c.curve_to(-75,-30,-55,-150,0,-210); c.curve_to(55,-150,75,-30,0,40); c.close_path(); fs(c,(.36,.55,.24),9); c.move_to(0,34); c.line_to(0,-170); c.set_source_rgb(.18,.30,.12); c.set_line_width(5); c.stroke(); c.restore()
S[14]=bub(over(im,s),"...Perfetto.",(20,270),(140,500))
LAB=["0-1","1-2","2-3.5","3.5-4.2","4.2-5.2","5.2-6","6-6.8","6.8-8","8-9","9-10","10-11","11-12","12-12.8","12.8-15"]; T=[]
for i in sorted(S):
    v=np.clip(S[i],0,255).astype(np.uint8); cv2.imwrite(OUT+"m%02d.png"%i,v); t=cv2.resize(v,(360,640),interpolation=cv2.INTER_AREA); q=np.full((698,376,3),255,np.uint8); q[48:688,8:368]=t; cv2.putText(q,"%d   %s s"%(i,LAB[i-1]),(10,34),0,.85,(30,30,30),2,cv2.LINE_AA); T.append(q)
cv2.imwrite(OUT+"Were_Closed_lenta_v4.png",np.vstack([np.hstack(T[:7]),np.hstack(T[7:])]))
