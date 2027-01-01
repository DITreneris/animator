"""The run of We're Closed from Tomas's 64 poses, eight stills. bash fetch.sh; python3 run_board_v1.py"""
import board_v5 as Y, cv2, numpy as np, neon_uptimez as NU
from board_v3 import put,bub,wall
from we_closed_stills_v1 import W,H,OUT,surf,over,fs,rr
from run_v1 import run
G=1570; K=3.05
def street(sc,broken=()):
    """the club's side wall, scrolled by sc; a window every 760 px, the numbers in broken have lost their glass"""
    im=np.roll(wall(),-int(sc)%170,1); im=im if True else im; s,c=surf()
    c.rectangle(-20,1470,W+40,500); fs(c,(.22,.24,.36),9); c.set_source_rgb(.12,.13,.21); c.set_line_width(6)
    for i in range(-2,9): x=i*230-sc%230; c.move_to(x+60,1474); c.line_to(x-90,1920); c.stroke()
    for y in (70,128): rr(c,-30,y,W+60,20,10); c.set_source_rgb(.90,.20,.30); c.fill()
    for i in range(-1,12):
        x=i*760-sc+120
        if not -420<x<W+20: continue
        c.rectangle(x,360,390,430); fs(c,(.17,.15,.18),11)
        if i in broken:
            c.rectangle(x+34,394,322,362); fs(c,(.62,.10,.18),7)
            for p in (((0,0),(150,0),(110,80),(45,100),(55,200),(0,240)),((322,362),(322,210),(250,255),(220,310),(150,362)),((322,0),(322,100),(270,60),(250,0))):
                for j,(a,b) in enumerate(p): (c.move_to if j==0 else c.line_to)(x+34+a,394+b)
                c.close_path(); fs(c,(.74,.90,.97),6)
        else:
            c.rectangle(x+34,394,322,362); fs(c,(.20,.09,.14),7); c.move_to(x+34,560); c.line_to(x+200,394); c.line_to(x+270,394); c.line_to(x+34,630); c.close_path(); c.set_source_rgba(1,.8,.85,.12); c.fill()
    return over(im,s)
def fil(im,n,cx,lift=0,k=1.):
    """pose n, soles on the pavement (lift px over it), its shadow under it"""
    p=run(n); q=K*k; h,w=p.shape[:2]; s,c=surf(); c.save(); c.translate(cx,G+6); c.scale(w*q*.42*(1-lift/900),24); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(.03,.03,.08,.45); c.fill(); im=over(im,s); return put(im,p,q,cx-w*q/2,G-lift-h*q)
def hit(im,x,y,R=70): return Y.star(im,x,y,R,seed=int(x))
if __name__=="__main__":
    F=[]
    F.append(("1  0,0 s",fil(street(0),1,520)))
    F.append(("2  0,25 langas",fil(Y.shards(street(300,(1,)),775,560,24,330,up=0),54,500)))
    F.append(("3  0,55 suvis",hit(Y.streak(fil(street(620,(1,)),23,540,170),G+30,-20,480),540,G+36,85)))
    F.append(("4  0,85 langas",fil(Y.streak(Y.shards(street(960,(1,2)),680,560,22,300,seed=6,up=0),815,-20,420),35,520)))
    F.append(("5  1,05",fil(street(1180,(1,2)),37,540)))
    F.append(("6  1,25",fil(street(1380,(2,)),44,540)))
    F.append(("7  1,45 langas",bub(fil(Y.shards(street(1700,(2,3)),700,560,24,320,seed=9,up=0),55,520),"Basta!",(60,300),(262,410))))
    a=Y.O[11] if False else None
    import board_v4 as Q, we_closed_stills_v1 as A
    im=A.street("r5.png",(385,1010,1.5)); im=NU.N.draw(NU.u(im),9,.86,452).astype(np.float32); im=put(im,run(32),2.45,-60,1690-2.45*run(32).shape[0]); F.append(("8  2,1-2,9 UPTIMEZ",im))
    T=[]
    for n,(l,v) in enumerate(F):
        l=l.replace("perooka","persoka"); v=np.clip(v,0,255).astype(np.uint8); cv2.imwrite("/dev/shm/b%d.png"%(n+1),v); g=np.full((760,416,3),255,np.uint8); g[42:753,8:408]=cv2.resize(v,(400,711),interpolation=cv2.INTER_AREA); cv2.putText(g,l,(10,31),0,.75,(30,30,30),2,cv2.LINE_AA); T.append(g)
    cv2.imwrite(OUT+"Were_Closed_begimas.png",np.vstack([np.hstack(T[:4]),np.hstack(T[4:])]))
