"""The empty studio: Mom and Ruby taken out of Tomas's takes. Pixels nobody covers in some take are copied; what no take shows (chair backs, seats, a strip of skyline) is drawn."""
import cv2,numpy as np,cairo
G=lambda n:cv2.imread("set/%02d.png"%n)
S={n:G(n) for n in(4,3,15,16,17,10,8)}
def pm(p): m=np.zeros((2688,1512),np.uint8); cv2.fillPoly(m,[np.int32(p)],255); return m>0
P=S[3].copy()
def paste(n,p): m=pm(p); P[m]=S[n][m]
R=[(700,0),(1512,0),(1512,2688),(700,2688)]
paste(4,[(560,0),(1000,0),(925,790),(925,870),(945,1110),(930,1120),(895,1390),(560,1390)])        # window left of her, mic side
paste(4,[(560,1390),(900,1390),(860,1420),(905,1690),(905,2688),(560,2688)])
paste(16,[(860,1385),(1005,1375),(990,1480),(1015,1530),(1040,1610),(1025,1690),(1010,1700),(1010,1715),(860,1715)])
paste(16,[(895,1690),(1060,1705),(990,1770),(975,1800),(965,1860),(895,1860)])
paste(16,[(1130,1755),(1190,1755),(1240,1855),(1130,1855)])
paste(16,[(1000,560),(1512,560),(1512,740),(1185,740),(1100,735),(1000,790)])
paste(16,[(1440,740),(1512,740),(1512,1200),(1440,1170)])
def bgr(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
s=lambda x,y,n=16:tuple(np.median(S[n][y-4:y+5,x-4:x+5].reshape(-1,3),0)[::-1]/255)
LINE=s(1005,1550) if sum(s(1005,1550))<.5 else (.16,.09,.08)
LINE=(.17,.09,.08)
def draw(f):
    global P
    a=np.dstack([P,np.full(P.shape[:2],255,np.uint8)]).copy(); q=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_RGB24,1512,2688,1512*4); c=cairo.Context(q); c.set_line_join(1); c.set_line_cap(1); f(c); q.flush(); P=a[...,:3].copy()
def path(c,pts):
    if len(pts)>3 and all(len(p)==2 for p in pts) and getattr(path,"smooth",0):
        q=[pts[0]]+list(pts)+[pts[-1]]; c.move_to(*pts[0])
        for i in range(1,len(q)-2): a,b,d,e=q[i-1:i+3]; c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
        return
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p) if len(p)==2 else c.curve_to(*p)
def fs(c,pts,fill,w=6.5,close=True):
    path(c,pts); 
    if close: c.close_path()
    if fill: c.set_source_rgb(*fill); c.fill_preserve()
    if w: c.set_source_rgb(*LINE); c.set_line_width(w); c.stroke()
    c.new_path()
def lit(c,x0,y0,x1,y1,seed,col,dx=26,dy=31):
    r=np.random.default_rng(seed); c.set_source_rgb(*col)
    for y in range(y0,y1,dy):
        for x in range(x0,x1,dx):
            if r.random()<.42: c.rectangle(x,y,8,15); c.fill()
SKY=s(1330,650,16); FAR=s(1180,690,16); MID=s(1290,1060,3); DARK=s(1400,940,3); LIT=s(866,763,4); CRM=s(910,1600,16); CRM_T=s(980,1600,16); SHD=s(1370,1600,3); FLR=s(700,2300,4); FSH=s(1340,1790,3)
print({k:tuple(round(v,2) for v in globals()[k]) for k in("SKY","FAR","MID","DARK","LIT","CRM","CRM_T","SHD","FLR","FSH")})

P=S[3].copy() if False else P
P[:,:690]=S[4][:,:690]; P[:,690:705]=S[4][:,690:705]
KEEP=P.copy()
TAN=(.885,.80,.715); CR=(.97,.905,.80); CRL=(.975,.925,.835)
WALL=s(760,1330,4)
def off(pts,dx,dy): return [tuple(v+(dx if i%2==0 else dy) for i,v in enumerate(p)) for p in pts]
def region(c,pts): path(c,pts); c.close_path(); c.clip()
def skyline(c,blocks,band,seed):
    for i,(x0,y0,x1,col,w) in enumerate(blocks):
        c.rectangle(x0,y0,x1-x0,1300-y0); c.set_source_rgb(*col); c.fill()
        if w: lit(c,x0+14,y0+24,x1-14,1200,seed+i,(.98,.84,.55))
    path(c,band); c.close_path(); c.set_source_rgba(1,.93,.93,.10); c.fill()
FAR_R=s(1100,700,16); MID_R=s(1300,880,3); MID_L=s(548,870,4); FAR_L=s(400,700,4); FAR_LL=s(290,700,4); DK_L=DK_M=tuple(np.array(DARK)*.985); LOW=s(1280,1130,3); print(FAR_R,MID_R,FAR_L)
def right(c):
    o=lambda p:off(p,700,560)
    c.save(); region(c,o([(212,205),(300,225),(370,232),(445,250),(505,275),(540,340),(566,430),(564,470),(550,535),(560,560),(640,600),(640,668),(200,668),(222,560),(247,550),(224,310)]))
    b=lambda x,y,x1,col,w:(x+700,y+560,x1+700,col,w); D=tuple(np.array(DARK)*.98); M2=(.74,.47,.50)
    skyline(c,[b(200,0,640,MID_R,0),b(365,0,441,FAR_R,0),b(453,0,480,FAR_R,0),b(480,110,573,FAR_R,0),b(200,181,280,D,1),b(290,340,366,LOW,0),b(573,263,640,MID_R,0),b(520,480,585,LOW,1),b(372,395,522,D,1)],o([(600,0),(735,0),(0,625),(0,490)]),5); c.restore()
    c.save(); region(c,o([(195,700),(640,700),(640,840),(180,840)])); c.set_source_rgb(*WALL); c.paint(); c.restore()
    c.save(); region(c,o([(200,666),(640,666),(640,702),(200,702)])); c.set_source_rgb(*s(760,1244,4)); c.paint(); c.set_source_rgb(.36,.2,.13); c.set_line_width(5); 
    for y in(668,700): c.move_to(890,560+y); c.line_to(1400,560+y); c.stroke()
    c.restore()
    fs(c,o([(292,980),(282,690),(284,640,300,628,340,624),(470,611),(560,609),(640,612),(735,624),(760,630,762,650,762,680),(752,860),(740,980)]),CR)
    fs(c,o([(300,955),(305,815),(270,822),(232,862),(245,985)]),TAN,0); 
    path(c,o([(196,846),(235,826),(297,813)])); c.set_source_rgb(*LINE); c.set_line_width(6.5); c.stroke()
    path(c,o([(294,812),(299,960)])); c.set_line_width(5.5); c.stroke()
    fs(c,o([(206,1060),(590,1040),(590,1192),(505,1187),(420,1168),(325,1147),(206,1130)]),CR,0)
    fs(c,o([(245,1010),(243,985,262,970,300,962),(420,952),(590,962),(580,1060),(575,1100,565,1106,545,1105),(335,1084),(262,1074),(243,1068,243,1045,243,1030)]),CRL)
    path(c,o([(266,990),(400,1012),(568,1034)])); c.set_line_width(3.5); c.stroke()
    fs(c,o([(262,1080),(335,1090),(540,1110),(572,1106),(572,1122),(530,1122),(335,1102),(262,1092)]),TAN,0)
    c.save(); region(c,o([(268,1152),(330,1150),(420,1170),(505,1190),(566,1196),(566,1345),(262,1345)])); c.set_source_rgb(*FLR); c.paint(); fs(c,o([(180,1240),(270,1120),(620,1150),(620,1284),(540,1292),(400,1300),(270,1262)]),FSH,0)
    fs(c,o([(382,1150),(386,1184),(408,1186),(413,1150)]),(.55,.36,.22),6); c.restore()
    path(c,o([(212,1139),(325,1147),(420,1168),(505,1187),(592,1190)])); c.set_source_rgb(*LINE); c.set_line_width(6.5); c.stroke()
def left(c):
    o=lambda p:off(p,-812,560)
    c.save(); region(c,o([(905,500),(930,330),(1000,235),(1110,205),(1225,205),(1314,250),(1344,380),(1342,480),(1338,560),(1332,668),(925,668)]))
    b=lambda x,y,x1,col,w:(x-812,y+560,x1-812,col,w); M2=(.74,.47,.50)
    skyline(c,[b(880,0,1400,MID_L,0),b(1065,0,1150,MID_L,0),b(1163,0,1290,MID_L,0),b(880,215,978,DK_L,1),b(1290,270,1350,tuple(G(18)[900,522][::-1]/255),0),b(1040,330,1150,LOW,0),b(1180,420,1388,DK_M,1),b(1000,455,1100,DK_L,1)],o([(1310,0),(1445,0),(880,490),(880,370)]),21); c.restore()
    c.save(); region(c,o([(1235,700),(1320,700),(1320,850),(1235,850)])); c.set_source_rgb(*WALL); c.paint(); c.restore()
    c.save(); region(c,o([(1180,666),(1376,666),(1376,702),(1180,702)])); c.set_source_rgb(*s(760,1244,4)); c.paint(); c.set_source_rgb(.36,.2,.13); c.set_line_width(5)
    for y in(668,700): c.move_to(300,560+y); c.line_to(640,560+y); c.stroke()
    c.restore()
    fs(c,o([(885,985),(864,760),(858,700),(858,682,880,672,922,662),(1080,652),(1215,656),(1248,658,1256,675,1256,700),(1264,850),(1262,985)]),CR)
    fs(c,o([(1258,985),(1258,846),(1372,872),(1346,900),(1338,1005)]),TAN,0)
    path(c,o([(1258,846),(1300,853),(1350,866),(1392,880)])); c.set_line_width(6.5); c.set_source_rgb(*LINE); c.stroke()
    path(c,o([(1258,846),(1256,980)])); c.set_line_width(5.5); c.stroke()
    fs(c,o([(1376,876),(1352,882,1346,900,1344,925),(1340,1040),(1336,1146),(1376,1136),(1394,890)]),CR,0)
    path(c,o([(1376,878),(1352,884,1346,900,1344,925),(1338,1010)])); c.set_line_width(5.5); c.stroke()
    fs(c,o([(1050,985),(1160,962),(1300,975),(1338,990,1350,1000,1348,1030),(1345,1060),(1340,1078,1325,1084,1305,1088),(1170,1114),(1085,1119),(1068,1119,1065,1110,1064,1090)]),CRL)
    path(c,o([(1068,1048),(1200,1036),(1340,1010)])); c.set_line_width(3.5); c.stroke()
    fs(c,o([(1050,1122),(1170,1118),(1310,1090),(1352,1078),(1352,1142),(1160,1182),(1050,1206)]),CR,0)
    fs(c,o([(1064,1123),(1170,1118),(1310,1092),(1345,1078),(1345,1092),(1310,1104),(1170,1130),(1064,1135)]),TAN,0)
    c.save(); region(c,o([(1062,1204),(1160,1184),(1328,1152),(1326,1370),(1062,1370)])); c.set_source_rgb(*FLR); c.paint(); fs(c,o([(1000,1180),(1390,1140),(1392,1238),(1300,1262),(1180,1296),(1000,1305)]),FSH,0); c.restore()
    path(c,o([(1048,1206),(1160,1184),(1290,1158),(1376,1141)])); c.set_source_rgb(*LINE); c.set_line_width(6.5); c.stroke()
draw(right); draw(left)
def back(p,dx): m=pm(off(p,dx,560)); P[m]=KEEP[m]
back([(668,862),(745,834),(812,850),(812,1300),(560,1300),(570,1190),(578,1110),(572,1040),(574,985),(592,905)],700)   # her chair's near arm, as painted
back([(820,868),(868,870),(985,902),(1036,930),(1056,1040),(1060,1115),(1056,1204),(1062,1310),(820,1310)],-812)
def edges(c):
    path.smooth=1
    for p,d in(([(748,835),(664,866),(616,886),(592,906),(580,960),(573,1040),(570,1108)],700),([(868,871),(985,901),(1024,916),(1042,940),(1054,1010),(1063,1080),(1064,1122)],-812)):
        path(c,off(p,d,560)); c.set_source_rgb(*LINE); c.set_line_width(6); c.stroke()
    path.smooth=0
draw(edges)
P[1075:1262,508:520]=G(18)[1075:1262,508:520]; P[1262:1400,470:520]=G(7)[1262:1400,540:590]; P[1090:1400,519:706]=G(7)[1090:1400,519:706]
o=lambda p,d:off(p,d,560)
def haze(hole,blocks_fn,ylim):
    """the drawn skyline takes the haze of the painted one round it: the difference on the rim, spread inwards"""
    global P
    keep=P.copy(); blank=np.zeros_like(P); P=blank; draw(blocks_fn); sk=P.astype(np.float32); P=keep
    h=pm(hole).astype(np.uint8); rim=(cv2.dilate(h,np.ones((31,31),np.uint8))-cv2.dilate(h,np.ones((7,7),np.uint8))); rim[ylim-55:]=0
    df=keep.astype(np.float32)-sk; ok=(rim>0)&(np.abs(df).max(2)<48); w=ok.astype(np.float32); num=0; den=0
    for sg in(12,40,120): b=cv2.GaussianBlur(w,(0,0),sg)+1e-7; k=1/sg**2; num=num+cv2.GaussianBlur(df*w[...,None],(0,0),sg)*k; den=den+b*k
    a=cv2.GaussianBlur(cv2.dilate(h,np.ones((9,9),np.uint8)).astype(np.float32),(0,0),2.2); a[ylim:]=np.where(h[ylim:]>0,1,0); a[(keep.max(2)<100)&(h==0)]=0
    P=(keep*(1-a[...,None])+np.clip(sk+num/den[...,None],0,255)*a[...,None]).astype(np.uint8)
def sky_r(c):
    o=lambda p:off(p,700,560)
    b=lambda x,y,x1,col,w:(x+700,y+560,x1+700,col,w); D=tuple(np.array(DARK)*.98); M2=(.74,.47,.50)
    skyline(c,[b(200,0,640,MID_R,0),b(365,0,441,FAR_R,0),b(453,0,480,FAR_R,0),b(480,110,573,FAR_R,0),b(200,181,280,D,1),b(290,340,366,LOW,0),b(573,263,640,MID_R,0),b(520,480,585,LOW,1),b(372,395,522,D,1)],o([(600,0),(735,0),(0,625),(0,490)]),5)
def sky_l(c):
    o=lambda p:off(p,-812,560)
    b=lambda x,y,x1,col,w:(x-812,y+560,x1-812,col,w); M2=(.74,.47,.50)
    skyline(c,[b(880,0,1400,MID_L,0),b(1065,0,1150,MID_L,0),b(1163,0,1290,MID_L,0),b(880,215,978,DK_L,1),b(1290,270,1350,tuple(G(18)[900,522][::-1]/255),0),b(1040,330,1150,LOW,0),b(1180,420,1388,DK_M,1),b(1000,455,1100,DK_L,1)],o([(1310,0),(1445,0),(880,490),(880,370)]),21)
haze(o([(212,205),(300,225),(370,232),(445,250),(505,275),(540,340),(566,430),(564,470),(550,535),(560,560),(600,585),(600,604),(560,601),(470,603),(340,616),(300,620),(280,640),(276,664),(200,664),(222,560),(247,550),(224,310)],700),sky_r,1170)
haze(o([(905,500),(930,330),(1000,235),(1110,205),(1225,205),(1314,250),(1344,380),(1342,480),(1338,560),(1332,664),(1258,664),(1236,648),(1080,643),(922,652)],-812),sky_l,1205)
if __name__=="__main__":
    cv2.imwrite("x/pl.jpg",P[560:2000]); cv2.imwrite("set/plate_empty.png",P)
