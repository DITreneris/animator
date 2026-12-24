import cv2,numpy as np,cairo,math
D='/home/claude/E02-gagai/'; O=D+'be_aureoles/'
a=cv2.imread(D+'29-1_work.png'); b=cv2.imread(D+'29-5_kept.png'); H,W=b.shape[:2]
S=4                                                   # masks antialiased
def z(p,off=0): return [((x-off)/1.8+560,y/1.8+460) for x,y in p]
def mask(shapes):
    s=cairo.ImageSurface(cairo.FORMAT_A8,W,H); c=cairo.Context(s)
    for t in shapes:
        if t[0]=='e':
            _,x,y,rx,ry=t; c.save(); c.translate(x,y); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); c.fill()
        elif t[0]=='p':
            c.move_to(*t[1][0]); [c.line_to(*q) for q in t[1][1:]]; c.close_path(); c.fill()
    s.flush(); return np.ndarray((H,s.get_stride()),np.uint8,s.get_data())[:,:W].copy()
def ze(x,y,rx,ry,off=0): return ('e',(x-off)/1.8+560,y/1.8+460,rx/1.8,ry/1.8)
def don(im,off,L):
    m=mask(L); g=im.max(2); q=np.zeros_like(m); (x0,y0),(x1,y1)=z([(560+off,160),(682+off,300)],off)
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1)); q[y0:y1,x0:x1]=np.clip((120-g[y0:y1,x0:x1].astype(int))*4,0,255)
    m=np.maximum(m,q); h=im.astype(int); yel=((h[...,2]>150)&(h[...,2]-h[...,0]>85)&(h[...,1]>h[...,2]*.72)&(h[...,1]-h[...,0]>55)).astype(np.uint8)
    yy=np.mgrid[0:H,0:W][0]; yel[yy>850]=0; k=cv2.erode(m,np.ones((19,19),np.uint8)); yel[k>0]=0
    n,l,st,_=cv2.connectedComponentsWithStats((m>60).astype(np.uint8))
    for j in range(1,n):
        if st[j,4]<400: m[l==j]=0
    m[cv2.dilate(yel,np.ones((3,3),np.uint8))>0]=0; return m
m5=don(b,0,[ze(601,461,199,208),ze(400,461,22,60),('p',z([(780,412),(805,425),(820,450),(822,560),(805,592),(775,600)])),('p',z([(430,700),(480,640),(700,640),(745,690),(830,705),(840,900),(380,900)]))])
def cr(w): s=cairo.ImageSurface.create_for_data(w,cairo.FORMAT_ARGB32,W,H); return s,cairo.Context(s)
def bgra(i): return np.dstack([i,np.full((H,W),255,np.uint8)]).copy()
INK=(.13,.10,.09)
# ---- 29-5: storeroom behind the disc
f=b.copy()
f[575:760,752:790]=b[575:760,748:749]                 # chair seats run on to the crate
f[490:545,775:1000]=b[488:489,775:1000]; f[490:545,1000:1080]=np.median(b[465:485,1003:1030].reshape(-1,3),0)               # the chair back runs down to the crate
w=bgra(f); s,c=cr(w)
def poly(p,col,lw=3.2):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
def rgb(x,y): return tuple(np.median(b[y-3:y+4,x-3:x+4].reshape(-1,3),0)[::-1]/255)
W1,W2=(.52,.42,.31),(.44,.35,.26)
x0,x1,y0,y1=778,1077,526,806
poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],W2)
for x in range(x0+34,x1,34): c.move_to(x,y0); c.line_to(x,y1); c.set_line_width(2); c.stroke()
poly([(x0+24,y1-26),(x0+50,y1-26),(x1-24,y0+26),(x1-50,y0+26)],W1)
for r in ([x0,y0,x1,y0+26],[x0,y1-26,x1,y1],[x0,y0,x0+24,y1],[x1-24,y0,x1,y1]): poly([(r[0],r[1]),(r[2],r[1]),(r[2],r[3]),(r[0],r[3])],W1)
s.flush(); fill=w[...,:3].copy()
disc=mask([ze(645,345,293,300)]); disc=cv2.dilate(disc,np.ones((7,7),np.uint8))
reg=disc.copy(); reg[int(y0):int(y1)+2,x0-2:x1+2]=255; reg[int(y1)+2:]=0
al=(np.minimum(reg,255-m5)/255.)[...,None]
clean5=(b*(1-al)+fill*al).astype(np.uint8)
pole=mask([('p',z([(385,575),(440,560),(470,640),(262,822),(247,812),(225,802),(218,770)])),('p',z([(160,862),(188,860),(212,884),(80,1012),(60,985),(56,955)]))])
pole=np.where(m5>10,0,pole); pole[:807,776:]=0; pm=(pole>60).astype(np.uint8); pm[:,:592]=0
fl=np.median(b[900:940,700:760].reshape(-1,3),0); fl2=np.median(b[925:945,595:650].reshape(-1,3),0)*1.02; pp=(cv2.GaussianBlur(pm*255,(5,5),0)/255.)[...,None]
clean5=(clean5*(1-pp)+fl2*pp).astype(np.uint8)
cv2.imwrite(O+'29-5_work_clean.png',clean5)
# ---- 29-1: the city behind the disc
m1=don(a,936,[ze(1532,461,200,208,936),ze(1332,461,18,60,936),('p',z([(1715,412),(1740,425),(1756,450),(1756,560),(1740,592),(1705,600)],936)),
 ('p',z([(1160,512),(1255,625),(1330,640),(1390,650),(1420,640),(1630,650),(1680,690),(1740,684),(1800,700),(1800,900),(1290,900),(1310,740),(1200,650),(1110,560)],936))])
f=a.copy(); f[530:890,700:1070]=a[528:529,700:1070]
w=bgra(f); s,c=cr(w)
A=[a[y,x][::-1]/255. for x,y in ((640,560),(700,840))]
def bld(x,y,x2,col):
    c.set_source_rgb(*col); c.rectangle(x,y,x2-x,878-y); c.fill()
    c.set_source_rgb(.98,.84,.58)
    for yy in range(y+16,870,26):
        for xx in range(x+10,x2-12,20):
            if (xx*7+yy*3)%5<2: c.rectangle(xx,yy,7,11); c.fill()
bld(700,600,790,(.60,.38,.44)); bld(905,640,1027,(.62,.40,.45)); bld(780,560,850,(.52,.31,.38)); bld(850,690,930,(.50,.30,.37)); bld(960,730,1027,(.50,.30,.37))
s.flush(); fill=w[...,:3].copy()
fill[530:877,1024:1070]=a[528:529,1024:1070]
fill[877:]=a[877:]
reg=cv2.dilate(mask([ze(1523,448,304,304,936)]),np.ones((9,9),np.uint8)); reg[878:]=0
al=(np.minimum(reg,255-m1)/255.)[...,None]; clean1=(a*(1-al)+fill*al).astype(np.uint8)
w=bgra(clean1); s,c=cr(w); hx,hy=z([(1532,461)],936)[0]; c.save(); c.translate(hx,hy); c.scale(196/1.8,204/1.8); c.arc(0,0,1,-1.25,-.18); c.restore(); c.set_source_rgb(.08,.05,.05); c.set_line_width(5); c.set_line_cap(1); c.stroke(); s.flush(); clean1=w[...,:3].copy()
cv2.imwrite(O+'29-1_work_clean.png',clean1)
# ---- the halo as its own layers, one place for the whole film: that of the approved 29-5
cx,cy=915.5,651.0; R=157
def drawn():
    w=np.zeros((H,W,4),np.uint8); s,c=cr(w); n=16
    for i in range(n):
        t=2*math.pi*(i-.5)/n; c.move_to(cx,cy); c.arc(cx,cy,R,t,t+2*math.pi/n+.004); c.close_path(); c.set_source_rgb(*((.93,.74,.30) if i%2 else (1,.90,.60))); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(4); c.arc(cx,cy,R-1,0,7); c.stroke(); s.flush(); return w
A1=drawn(); cv2.imwrite(O+'halo_A_clean.png',A1)
A2=A1.copy(); vis=np.minimum(mask([ze(645,345,289,296)]),255-cv2.dilate(m5,np.ones((5,5),np.uint8)))
vis[807:]=0; v=(vis/255.)[...,None]
A2[...,:3]=(A2[...,:3]*(1-v)+b*v); A2[...,3]=np.maximum(A2[...,3],vis)
cv2.imwrite(O+'halo_B_tape.png',A2)
P=np.zeros((H,W,4),np.uint8); w=P; s,c=cr(w)            # the broomstick, whole, behind him
p0,p1=(604,1000),(880,722)
c.set_line_cap(0); 
for col,l in ((INK,21),((.70,.48,.27),14)): c.set_source_rgb(*col); c.set_line_width(l); c.move_to(*p0); c.line_to(*p1); c.stroke()
c.set_source_rgb(.56,.36,.20); c.set_line_width(4); c.move_to(p0[0]+4,p0[1]+4); c.line_to(p1[0]+4,p1[1]+4); c.stroke(); s.flush(); cv2.imwrite(O+'halo_pole.png',P)
def over(im,l,m=None):
    k=l[...,3:]/255.
    if m is not None: k=k*(1-m[...,None]/255.)
    return (im*(1-k)+l[...,:3].astype(float)/np.maximum(l[...,3:]/255.,1e-3)*k).clip(0,255).astype(np.uint8)
t1=over(clean1,A1,m1); 
hand=mask([('p',z([(70,740),(215,720),(222,800),(255,822),(330,850),(420,700),(420,960),(330,935),(200,868),(180,858),(80,830)])),('p',z([(0,960),(56,960),(82,1000),(82,1045),(110,1040),(120,1120),(0,1120)]))])
t5=over(over(clean5,P,np.maximum(m5,hand)),A2,m5)
cv2.imwrite('/tmp/g2/t.jpg',np.hstack([cv2.resize(i[380:1100,520:],(560,720)) for i in (clean1,t1,clean5,t5)]))
cv2.imwrite('/tmp/g2/zc.jpg',np.hstack([cv2.resize(i[460:1020,560:],None,fx=1.8,fy=1.8) for i in (clean1,clean5)]))

cv2.imwrite('/tmp/g2/f.jpg',np.hstack([cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA) for i in (clean1,clean5,t1,t5)]))

al=np.full((960,540,3),(205,205,205),np.uint8); al=cv2.resize(al,(W,H))
cv2.imwrite(O+'perziura_su_aureole.jpg',np.hstack([cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA) for i in (t1,t5)]))
