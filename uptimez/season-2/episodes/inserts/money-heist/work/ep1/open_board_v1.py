"""The first 9 s of We're Closed from the nine new sheets: stills. bash fetch.sh; python3 open_board_v1.py"""
import film_v2 as F, club_v3 as V, scene_v2 as X, board_v3 as B3, we_closed_stills_v1 as A, run_film_v3 as R, board_v5 as Y, cv2, numpy as np
from sheets import cell
from board_v3 import bub
from we_closed_stills_v1 import W,H,OUT,surf,over,fs
def on(im,q,k,x,y): return F.place(im,q,k,x,y)
# ---- the club's door from close by: brick, frame, the leaf with its lock at KX,KY
KX,KY,KD,GY=782,942,2.4,1600
def outside(gap=0):
    im=B3.wall()*.62; d=A.door(); s=.9; M=np.float32([[s,0,KX-465*s],[0,s,KY-1272*s]]); q=cv2.warpAffine(d,M,(W,H),borderMode=cv2.BORDER_REPLICATE); x0=int(KX-465*s); im[:,x0:]=q[:,x0:]; s_,c=surf()
    c.rectangle(x0-46,-20,46,H); fs(c,(.17,.09,.10),9); c.rectangle(-20,GY-70,W+40,600); fs(c,(.22,.24,.36),9); c.set_source_rgb(.10,.10,.16); c.set_line_width(6)
    for a,b in ((140,20),(430,370),(730,740),(1020,1090)): c.move_to(a,GY-66); c.line_to(b,1920); c.stroke()
    if gap:
        c.rectangle(KX-465*.9+540*.9-gap/2,-10,gap,GY-62); c.set_source_rgb(1,.80,.45); c.fill()
    im=over(im,s_); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=np.exp(-(((xx-560)/620)**2+((yy-900)/900)**2)); return im*(.55+.6*g)[...,None]
def sh(im,cx,w,y=GY): s,c=surf(); c.save(); c.translate(cx,y); c.scale(w,22); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(.02,.02,.06,.45); c.fill(); return over(im,s)
OX,OY=KX-478*KD,GY-477*KD
def door(n,gap=0): return on(sh(outside(gap),330,300),cell("durys",n),KD,OX,OY)
def spark(im,x,y): s,c=surf(); c.set_source_rgb(1,.93,.6); c.set_line_width(9); [ (c.move_to(x+48*np.cos(a),y+48*np.sin(a)),c.line_to(x+92*np.cos(a),y+92*np.sin(a)),c.stroke()) for a in np.arange(8)*np.pi/4+.2 ]; return over(im,s)
# ---- what Dad sees: the open door, the blue night behind Filipe
def seen(n,k=2.6,dx=0):
    b,*_=R.fpv(3,10); im=cv2.GaussianBlur(b,(0,0),5); d=A.door(); w=170; im[:,:w]=cv2.resize(d[:,:540],(w,H),interpolation=cv2.INTER_AREA)*.8; im[:,W-w:]=cv2.resize(d[:,540:],(w,H),interpolation=cv2.INTER_AREA)*.8; s,c=surf(); c.rectangle(-20,1560,W+40,500); fs(c,(.38,.07,.12),9); c.rectangle(w-6,-20,12,1580); fs(c,(.75,.55,.2),5); c.rectangle(W-w-6,-20,12,1580); fs(c,(.75,.55,.2),5); im=over(im,s); im=sh(im,540,260,1690); q=cell("durys",n); c=np.where((q[330:400,:,3]>.5).any(0))[0]; return on(im,q,k,540-((c[0]+c[-1])/2+dx)*k,1690-480*k)
# ---- Dad at his table
def dadc(n): return on_dad(cell("dad8",n))
def on_dad(q):
    k=2.17; a=q[...,3]>.5; top=int(np.where(a.any(1))[0][0]); c=np.where(a[top+110:top+190].any(0))[0]; im=on(F.CG,q,k,540-(c[0]+c[-1])/2*k,460-top*k); return V.front(im,F.PF,1383,1409)
def frame(im): D=A.door(); w=70; im=im.copy(); im[:,:w]=cv2.resize(D[:,:540],(w,H),interpolation=cv2.INTER_AREA)*.5; im[:,W-w:]=cv2.resize(D[:,540:],(w,H),interpolation=cv2.INTER_AREA)*.5; return im
# ---- the window
KW=2.55; WX,WY=1058-523*KW,1700-480*KW
def window(n,dadin=False):
    im=F.W5.copy(); px=lambda x:int(WX+(x*1.06+51)*KW); py=lambda y:int(WY+y*1.06*KW); x0,x1,y0,y1=px(272),px(440),py(44),py(292)
    q=np.clip(F.inside(0),0,255) if dadin else np.clip(V.shade(F.NV.neon(28),540,700,560,900,.34),0,255); hw,hh=x1-x0,y1-y0; h=int(W*hh/hw); q=cv2.warpAffine(np.float32(q),np.float32([[1,0,0],[0,1,330]]),(W,H),borderMode=cv2.BORDER_REPLICATE)[:h]; q=cv2.resize(q,(hw,hh),interpolation=cv2.INTER_AREA); im[y0:y1,x0:x1]=q*(1 if dadin else .55)
    return on(sh(im,300,230,1700),cell("langas",n),KW,WX,WY)
# ---- the rope
KR=2.75; RX=309
def rope(n,cy=250,cx=560,blur=0,name="virve"):
    im=F.BG8 if not blur else cv2.blur(np.float32(F.BG8),(1,blur)); s,c=surf(); 
    q=cell(name,n); g=lambda r:np.where(q[r[0]:r[1],:,3].mean(0)>.5)[0]; t_,b_=g((2,12)),g((498,508)); xt=cx+(t_.mean()-RX)*KR; xb=cx+(b_.mean()-RX)*KR; ang=0
    for a,b,cx_ in ((-20,cy+10,xt),(cy+512*KR-12,H+20,xb)):
        if b>a: 
            c.rectangle(cx_-15,a,30,b-a); fs(c,(.85,.64,.34),7); c.set_source_rgb(.55,.36,.16); c.set_line_width(5)
            for y in range(int(a),int(b),44): c.move_to(cx_-12,y+26); c.line_to(cx_+12,y); c.stroke()
    im=over(im,s); im=on(im,cell(name,n),KR,cx-RX*KR,cy)
    if blur:
        s,c=surf(); c.set_source_rgba(1,.93,.85,.75); c.set_line_width(8)
        for x,a,b in ((110,120,520),(210,900,1500),(880,60,420),(960,700,1240),(800,1300,1760)): c.move_to(x,a); c.line_to(x,b); c.stroke()
        im=over(im,s)
    return im
if __name__=="__main__":
    L=[("1 rakina",door(1)),("2 klausosi",door(3)),("3 SPRAGT",spark(door(4),KX+20,KY)),("4 svarkas",door(7)),("5",bub(door(8),"Perfetto.",(40,130),(176,262))),("6 stumia",door(10,46)),("7 ir stai as!",seen(12)),
       ("8 Dad kortos",frame(dadc(1))),("9 sustingsta",seen(14)),("10 pakelia",frame(dadc(4))),("11",bub(seen(16),"Ciao! Are you open?",(56,150),(232,252))),("12",F.s4(.3)),
       ("13 langas",window(1)),("14 nejuda",window(3)),("15 visu kunu",window(6)),("16 plaukai",window(9)),("17 atsidare",window(11)),("18",bub(window(14,True),"And now?",(40,268),(196,378))),("19 gaidukas",bub(cv2.warpAffine(np.float32(frame(dadc(7))),np.float32([[1.12,0,-65],[0,1.12,-110]]),(W,H)),"No.",(56,170),(190,262))),
       ("20 virve",rope(2)),("21 slysta",rope(6,170,blur=60)),("22 sustoja",rope(9,330)),("23 pamato",rope(14,230)),("24",bub(rope(15,230),"...Per favore?",(30,110),(214,224))),("25 mirkteli",F.take(13)),("26 BANG",F.take(15))]
    T=[]
    for i,(l,v) in enumerate(L): v=np.clip(v,0,255).astype(np.uint8); cv2.imwrite("/dev/shm/o%02d.png"%(i+1),v); g=np.full((560,300,3),255,np.uint8); g[36:556,4:296]=cv2.resize(v,(292,520),interpolation=cv2.INTER_AREA); cv2.putText(g,l,(6,26),0,.62,(30,30,30),2,cv2.LINE_AA); T.append(g)
    T+=[np.full_like(T[0],255)]*(-len(T)%9); cv2.imwrite(OUT+"Were_Closed_pradzia_lenta.png",np.vstack([np.hstack(T[i:i+9]) for i in range(0,len(T),9)]))
