import cv2, numpy as np, sys
SRC='/mnt/user-data/uploads/5c4742c5-image.png'
img=cv2.imread(SRC); H,W=img.shape[:2]; BASE=681
# --- the wall only: cream connected to the wall, above the skirting; objects have outlines and stay out
d=np.abs(img.astype(np.int16)-np.array([192,218,233])).max(2)
m=((d<40)&(img[:,:,2]>195)&(img[:,:,2].astype(int)-img[:,:,0]>22)).astype(np.uint8); m[BASE:]=0
n,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
wall=np.zeros((H,W),np.uint8)
for p in [(60,60),(1000,100),(500,600),(1080,640),(1510,640),(1500,250),(200,1650),(1300,640),(1655,500),(1200,665),(1420,660),(1185,650)]:
    x,y=p if p[0]<W and p[1]<H else (0,0)
    if l[y,x]: wall[l==l[y,x]]=1
for i in range(1,n):                                  # pieces cut off by the old soot
    x,y,w,h,a=st[i]
    if a>60 and (470<x<1115) and y>330 and not (785<x<960 and y<350) and not (930<x and y>530 and x+w<1045): wall[l==i]=1
g=(np.abs(img[:,:,2].astype(int)-img[:,:,0])<28)&(img[:,:,2]<222)      # the plate's old tongues on the wall: covered by the new ones
old=np.zeros((H,W),np.uint8); old[240:BASE,600:1150]=g[240:BASE,600:1150]; old[:352,600:965]=0
old[530:BASE,930:1050]=0; old[555:BASE,1146:]=0; old[:560,1116:]=0
obj=((~g)&(wall==0)).astype(np.uint8); wall|=cv2.morphologyEx(old,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
wisp=np.zeros((H,W),np.float32); wisp[60:300,1050:1420]=((wall==0)&(np.abs(img[:,:,2].astype(int)-img[:,:,0])<30))[60:300,1050:1420]; wisp[272:,1115:1370]=0
wall[352:530,600:1112]=1
wall=cv2.dilate(wall,np.ones((3,3),np.uint8),iterations=2)
wall[BASE:]=0
S=2; hh,ww=H*S,W*S
yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32)/S
def noise(shape,cells,seed):
    r=np.random.default_rng(seed); o=np.zeros(shape,np.float32); a=1;t=0
    for k in range(4):
        g=r.random((int(cells[0]*2**k)+2,int(cells[1]*2**k)+2)).astype(np.float32)
        o+=a*cv2.resize(g,(shape[1],shape[0]),interpolation=cv2.INTER_CUBIC); t+=a; a*=.5
    return o/t-.5
cx,cy=1385.,515.
dx,dy=xx-cx,yy-cy; r=np.hypot(dx,dy*1.15); th=np.arctan2(dy,dx)
fine=noise((hh,ww),(16,28),5); fin2=noise((hh,ww),(60,106),6)
left=np.clip(-np.cos(th),0,1); up=np.clip(-np.sin(th),0,1)
def edge(f,w=.012): return np.clip(f/w+.5,0,1)
def burst(rays,seed,wob):                              # the plate's own language: jagged tongues out of the machine
    q=np.random.default_rng(seed); o=np.full((hh,ww),-9.,np.float32)
    for deg,L,w in rays:                               # deg: 180 = left, 90 = up
        a=-np.deg2rad(deg)
        for k in range(3):
            aa=a+(0 if k==0 else q.normal()*np.deg2rad(w)*.75); LL=L*(1 if k==0 else .55+.35*q.random()); ww_=np.deg2rad(w)*(1 if k==0 else .6)
            dt=np.abs(np.angle(np.exp(1j*(th-aa)))).astype(np.float32)
            o=np.maximum(o,(1-r/LL)-(dt/ww_)**.9*.62)
    return edge(o+wob*fine*.42+wob*fin2*.16)
mid =burst([(181,747,9),(171,592,8),(163,828,8),(153,562,8),(143,666,8),(131,458,9),(117,473,10),(101,447,11),(84,481,11),(66,447,11),(46,404,12),(190,473,8),(28,361,12),(12,326,12),(-6,309,12)],41,.62)
dark=burst([(177,473,7),(166,562,6),(156,481,7),(146,451,6),(134,387,8),(119,369,8),(103,318,9),(85,335,8),(64,309,9),(45,283,9),(187,404,6),(20,258,10)],52,.62)
haze=np.clip(1-r/1250+.45*noise((hh,ww),(5,9),8),0,1)
ceil=np.clip(1-yy/(170+260*noise((hh,ww),(1,8),3)),0,1)*np.clip((xx-150)/1000,0,1)
haze=np.maximum(haze*.62,ceil*.6)
def splat(c,x,y,R,seed,ang=None):
    q=np.random.default_rng(seed); k=90; t=np.linspace(0,2*np.pi,k,endpoint=False)
    rad=R*(.62+.12*np.sin(3*t+q.random()*6)+.08*q.random(k))
    for _ in range(int(9+R/7)):
        i=q.integers(k); rad[i]*=1.35+q.random()*.9; rad[(i+1)%k]*=1.15
    p=np.stack([x+rad*np.cos(t),y+rad*np.sin(t)],1)
    cv2.fillPoly(c,[np.round(p*S*8).astype(np.int32)],1.,cv2.LINE_8,3)
    for _ in range(int(14+R/3)):
        a=q.random()*6.283 if ang is None or q.random()<.45 else ang+q.normal()*.35
        dd=R*(1.05+q.random()**1.6*1.5); s=max(1.,R*.09*q.random()**1.5+1)
        cv2.circle(c,(int((x+dd*np.cos(a))*S),int((y+dd*np.sin(a))*S)),int(s*S),1.,-1)
sp=np.zeros((hh,ww),np.float32); sg=sp.copy()
A=np.pi
for v in [(470,235,44,1),(330,150,24,2),(655,395,38,3),(500,470,27,4),(720,560,34,5),(215,235,30,6),(95,165,38,7),(560,600,20,9),(300,330,17,10),(1590,170,40,11),(1655,480,20,12),(450,90,18,14),(1505,215,17,15)]: splat(sp,*v,A)
for v in [(420,385,52,21),(590,170,48,22),(160,95,34,23),(700,650,30,24),(290,255,26,25),(470,610,30,26),(1640,250,34,27),(560,330,46,41),(760,520,40,42),(620,250,30,43)]: splat(sg,*v,A)
halo=cv2.GaussianBlur(cv2.resize(np.maximum(sp,sg),(W,H),interpolation=cv2.INTER_AREA),(0,0),13)*.55
dn=lambda a:cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)
mid,dark,haze,sp,sg=map(dn,(mid,dark,haze,sp,sg))
Y,X=np.mgrid[0:H,0:W].astype(np.float32)              # the logo stays readable
logo=np.exp(-(np.maximum(np.abs(X-716)-150,0)/45)**2-(np.maximum(np.abs(Y-66)-38,0)/35)**2)
keep=1-.96*logo; hk=1-.35*logo
out=img.astype(np.float32)/255; wa=cv2.GaussianBlur(wall.astype(np.float32),(0,0),.6)
def lay(a,mult):
    global out
    a=(np.clip(a,0,1)*wa*hk)[...,None]; out=out*(1-a+a*np.array(mult,np.float32))
wc=np.array([192,218,233],np.float32)
lay(haze+halo,np.array([128,134,138])/wc)
out0=out.copy()
def flat(a,col):                                      # flat soot, but never lighter than what is there
    global out
    a=(np.clip(a,0,1)*wa*keep)[...,None]; c=np.minimum(out,np.array(col,np.float32)/255)
    out=out*(1-a)+c*a
flat(np.maximum(mid,sg),(116,121,124)); flat(np.maximum(dark,sp),(49,48,48))
wm=(cv2.GaussianBlur(wisp,(0,0),.7)*.75)[...,None]; out=out*(1-wm)+wm*np.array([.70,.71,.72])
res=np.clip(out*255,0,255).astype(np.uint8)
cv2.imwrite(sys.argv[1],res); 
