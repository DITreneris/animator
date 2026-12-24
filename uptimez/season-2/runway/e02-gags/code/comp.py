import cv2,numpy as np,cairo
exec(open('chk.py').read().split("for k,i in I.items()")[0])
H,W=I[1].shape[:2]; K=lambda n:np.ones((n,n),np.uint8)
def pm(*ps):
    m=np.zeros((H,W),np.uint8)
    for p in ps: cv2.fillPoly(m,[np.int32(p)],1)
    return m
def ell(x,y,a,b): m=np.zeros((H,W),np.uint8); cv2.ellipse(m,(x,y),(a,b),0,0,360,1,-1); return m
def refine(im,m,box,d=7):
    x0,y0,x1,y1=box; q=im[y0:y1,x0:x1].copy(); s=m[y0:y1,x0:x1]
    g=np.where(s>0,3,2).astype(np.uint8); g[cv2.erode(s,K(2*d+1))>0]=1; g[cv2.dilate(s,K(2*d+1))==0]=0
    cv2.grabCut(q,g,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK); r=((g==1)|(g==3)).astype(np.uint8)
    r=cv2.morphologyEx(cv2.morphologyEx(r,cv2.MORPH_CLOSE,K(5)),cv2.MORPH_OPEN,K(3)); o=np.zeros_like(m); o[y0:y1,x0:x1]=r; return o
def mix(a,b,m,soft=3):
    m=cv2.GaussianBlur(m.astype(np.float32),(soft,soft),0)[...,None]; return (a*(1-m)+b*m).astype(np.uint8)
# ---- the studio behind them, painted where the sitting pair hid it
def plate():
    w=np.dstack([I[7],np.full((H,W),255,np.uint8)]).copy(); s=cairo.ImageSurface.create_for_data(w,cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    px=lambda x,y:tuple(np.median(I[7][y-2:y+3,x-2:x+3].reshape(-1,3),0)[::-1]/255.)
    pale,dark,dark2,sky,yel=px(1060,560),px(975,1000),px(1355,1090),px(1300,740),px(280,725)
    def R(x0,y0,x1,y1,col): c.set_source_rgb(*col); c.rectangle(x0,y0,x1-x0,y1-y0); c.fill()
    def win(x0,y0,x1,y1,seed):
        r=np.random.RandomState(seed); c.set_source_rgb(.98,.85,.55)
        for y in range(y0,y1,33):
            for x in range(x0,x1,27):
                if r.rand()<.38: c.rectangle(x,y,9,14); c.fill()
    c.rectangle(945,735,435,443); c.clip()
    R(1094,735,1131,1178,pale); R(1131,735,1220,1178,pale); R(1220,735,1290,1178,sky); R(1290,735,1374,858,sky)
    R(1094,935,1236,1178,dark); R(1230,858,1374,1178,dark2); R(1000,805,1094,1178,dark)
    win(1110,960,1225,1160,3); win(1250,885,1325,1160,5); win(1025,840,1085,1160,8); c.reset_clip()
    # behind her head
    c.rectangle(66,740,434,438); c.clip()
    P=px(280,690); R(160,745,552,1178,px(505,830)); R(243,740,323,1178,P); R(337,740,480,1178,P); R(66,742,158,1178,px(80,1130)); R(190,900,330,1178,px(500,1130)); R(330,980,545,1178,px(500,1130))
    win(80,765,150,1170,2); win(205,925,320,1170,4); win(345,1005,480,1170,6); c.reset_clip(); s.flush(); b=w[...,:3].copy()
    b[1178:1455,560:1449]=np.repeat(I[7][1178:1455,690:691],889,1); b[1178:1455,0:1]=b[1178:1455,560:561]; b[1178:1455,30:560]=np.repeat(I[7][1178:1455,690:691],530,1)
    b[1165:1215,1374:1449]=I[7][1100:1101,1374:1449]; b[1130:1512,1374:1449]=np.where((np.arange(1130,1512)<1455)[:,None,None],I[7][1100:1101,1374:1449],b[1130:1512,1374:1449]); b[1205:1455,1385:1449]=I[7][1300,690]
    return b
PL=plate()
# keep the original pixels wherever the original already shows the studio (outside a generous silhouette of the pair)
near=pm([(80,1172),(80,760),(200,725),(400,725),(515,800),(515,1050),(440,1130),(440,1300),(400,1300),(400,1172)],[(985,1200),(985,780),(1120,715),(1240,715),(1360,850),(1360,1112),(1300,1112),(1300,1330),(1000,1330),(1000,1395),(822,1395),(815,1340),(900,1270)])
PL=mix(I[7],PL,near,9)
# ---- cut-outs
curl=((I[7].max(2)<85)&(pm([(1130,725),(1215,725),(1215,800),(1175,828),(1130,808)])>0)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(curl); curl=(l==1+np.argmax(st[1:,4])).astype(np.uint8); curl[790:,1167:]=0; curl[790:,:1146]=0
M=np.float32([[1,0,-344],[0,1,12]]); cm=cv2.GaussianBlur(cv2.warpAffine(curl*255,M,(W,H)),(3,3),0); ci=np.full((H,W,3),(14,16,20),np.uint8)
def don(im):
    m=ell(847,985,164,178)|ell(684,1018,17,48)|pm([(985,890),(1012,900),(1026,940),(1036,985),(1036,1030),(1018,1070),(1000,1085)],
     [(998,1085),(1065,1087),(1094,1092),(1178,1119),(1307,1125),(1390,1133),(1424,1150),(1434,1200),(1428,1342),(1440,1362),(1436,1440),(1418,1513),(846,1513),(832,1440),(828,1392),(825,1367),(836,1333),(869,1317),(898,1290),(915,1275),(890,1250),(865,1217),(855,1192),(860,1165)])
    r=refine(im,m,(640,770,1449,1560)); r[1500:]=m[1500:]; r|=cv2.erode(m,K(9))
    ink=((im.max(2)<105)&(cv2.dilate(r,K(13))>0)&(cv2.dilate(m,K(9))>0)).astype(np.uint8); r=cv2.morphologyEx(r|ink,cv2.MORPH_CLOSE,K(5))
    r=cv2.morphologyEx(r,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)))
    hp=ell(847,985,164,177)|pm([(985,890),(990,896),(1009,921),(1023,944),(1028,971),(1036,998),(1036,1036),(1023,1066),(1004,1080),(998,1090),(960,1090),(960,900)],[(695,962),(676,977),(667,1010),(669,1042),(679,1064),(700,1072)])
    r[850:1086,985:1060]=hp[850:1086,985:1060]; r[940:1090,650:700]=hp[940:1090,650:700]
    hd=ell(847,985,164,177); r[:1150]|=hd[:1150]; e=cv2.erode(m,K(19)); r[1130:,1315:]=e[1130:,1315:]; r[1395:,:850]=e[1395:,:850]; return r
def ruby(im):
    x=im.astype(int); hair=((x[...,2]>75)&(x[...,1]<x[...,2]*.62)&(x[...,2]-x[...,0]>45)).astype(np.uint8); hair[:745]=0; hair[1130:]=0; hair[:,480:]=0
    hair=cv2.morphologyEx(hair,cv2.MORPH_OPEN,K(3)); n,l,st,_=cv2.connectedComponentsWithStats(hair); hair=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    ink=((im.max(2)<95)&(cv2.dilate(hair,cv2.getStructuringElement(2,(15,15)))>0)).astype(np.uint8); h=cv2.morphologyEx(hair|ink,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(5,5)))|hair|pm([(200,965),(240,960),(245,1075),(226,1080),(196,1078),(192,1060),(205,1020)]); h=cv2.morphologyEx(h,cv2.MORPH_CLOSE,K(3))
    body=pm([(235,880),(330,830),(440,850),(475,900),(462,1000),(440,1070),(395,1120),(383,1128),(400,1165),(410,1222),(470,1212),(500,1195),(528,1185),(540,1180),(530,1165),(556,1117),(572,1110),(570,1085),(590,1068),(620,1068),(643,1090),(645,1115),(632,1140),(626,1158),(604,1205),(588,1212),(586,1240),(560,1278),(540,1280),(518,1302),(495,1297),(490,1270),(440,1278),(430,1310),(500,1345),(560,1365),(574,1400),(566,1513),(30,1513),(12,1440),(12,1385),(26,1365),(16,1240),(20,1200),(38,1178),(80,1167),(160,1163),(180,1135),(255,1105),(275,1080),(235,1000)])
    r=refine(im,body,(0,830,680,1560),6); r[1500:]=body[1500:]; r|=cv2.erode(body,K(11)); ink=((im.max(2)<105)&(cv2.dilate(r,K(13))>0)&(cv2.dilate(body,K(7))>0)).astype(np.uint8); r=cv2.morphologyEx(cv2.morphologyEx(r|ink,cv2.MORPH_CLOSE,K(5)),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9))); r[pm([(419,1278),(446,1278),(446,1312),(432,1306),(421,1300)])>0]=0
    e=cv2.erode(body,K(19)); r[1180:,:120]=e[1180:,:120]; r[1410:,540:]=e[1410:,540:]; return h|r
def low(im,ref):                                        # below the carpet's edge: the take, with the studio's red
    o=im.copy()
    a=np.median(im[1513:,[590,600,800,815]],1); b=np.median(ref[1513:,[590,600,800,815]],1); a=cv2.GaussianBlur(a.astype(np.float32),(1,81),0); b=cv2.GaussianBlur(b.astype(np.float32),(1,81),0)
    q=im[1513:].astype(np.float32); d=np.abs(q-a[:,None]).max(2); k=np.clip((60-d)/25,0,1)[...,None]; r=(q[...,2]-q[...,1]>70)[...,None]; o[1513:]=(q+(b-a)[:,None]*k*r).clip(0,255); return o
def key(im,name,tilt):
    b=PL.copy(); f=low(im,I[7]); b[1513:]=f[1513:]
    rm=ruby(f) ; dm=don(f)
    if tilt: b=mix(b,f,rm)
    else:                                               # her outline is the same as in the city picture: only the face changes
        sil=pm([(0,0),(600,0),(600,1512),(0,1512)]); b=np.where(sil[...,None]>0,I[7],b)
        fc=pm([(238,880),(455,880),(455,985),(440,1035),(400,1080),(350,1085),(290,1060),(245,1000)]); b=mix(b,im,fc,9)
    if tilt:
        b[1310:1384,575:835]=np.repeat(I[7][1310:1384,690:691],260,1)
        x=f.astype(int); mg=pm([(590,1325),(695,1325),(695,1415),(590,1415)],[(715,1325),(822,1325),(822,1415),(715,1415)])
        t=(x[...,2]-x[...,1]>90).astype(np.uint8)&mg; t|=((f.max(2)<100)&(cv2.dilate(t,K(13))>0)).astype(np.uint8)&mg; t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,K(5)); n,l,st,_=cv2.connectedComponentsWithStats(t)
        t=np.isin(l,[j for j in range(1,n) if st[j,4]>800]).astype(np.uint8)
        cs,_=cv2.findContours(t,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); t[:]=0; cv2.drawContours(t,cs,-1,1,-1); t=cv2.morphologyEx(t,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)))
        b=mix(b,f,(ell(702,1408,124,20)>0).astype(np.uint8)); b=mix(b,f,t)
        b=mix(b,f,rm)
    b=mix(b,f,dm); a=cm[...,None]/255.; b=(b*(1-a)+ci*a).astype(np.uint8)
    
    if tilt:
        z=np.zeros((H,W),np.uint8); z[1062:1312,494:660]=1; b=mix(b,I[7],z,7)
    cv2.imwrite(name,b); return b

def noband(im,c,a0,a1,curlpts):
    """take the headset's band off the head: past the head's own outline, the background from just outside the band"""
    T=np.arange(a0,a1,.004); E=np.full(len(T),np.nan); F=E.copy(); R=np.arange(120,230,.5)
    pt=lambda t,r:(int(round(c[0]+r*np.cos(t))),int(round(c[1]+r*np.sin(t))))
    for n,t in enumerate(T):
        q=np.array([im[pt(t,r)[::-1]] for r in R]).astype(int); dk=q.max(1)<62; i=np.argmax(dk); e=i+np.argmax(~dk[i:]); g=q[e:e+14]
        if ((g.max(1)-g.min(1)<26)&(g.max(1)>62)&(g.max(1)<165)).sum()<5: continue
        d=e+np.argmax(dk[e:]); f=d+np.argmax(~dk[d:])
        if d>e and f-e<60: E[n],F[n]=R[e],R[f]
    ok=~np.isnan(E); from numpy import interp
    E=interp(T,T[ok],E[ok]); F=interp(T,T[ok],F[ok]); med=lambda v:np.array([np.median(v[max(0,k-12):k+13]) for k in range(len(v))]); E,F=med(E),med(F)
    o=im.copy(); yy,xx=np.mgrid[0:H,0:W]; th=np.arctan2(yy-c[1],xx-c[0]); rr=np.hypot(yy-c[1],xx-c[0]); e=interp(th,T,E); f=interp(th,T,F)
    m=(th>T[0])&(th<T[ok].max())&(th>T[ok].min())&(rr>e)&(rr<f+4); Y,X=np.nonzero(m); rs=f[m]+8
    sx=(c[0]+rs*np.cos(th[m])).round().astype(int); sy=(c[1]+rs*np.sin(th[m])).round().astype(int); o[Y,X]=cv2.medianBlur(im,9)[sy,sx]
    cv2.polylines(o,[np.int32(np.array(curlpts)*8)],False,(14,16,20),6,cv2.LINE_AA,3); return o
if __name__=='__main__':
    A=key(I[6],'k3.png',False); B=key(I[3],'k4.png',True)
    C=noband(I[1],(1195,962),-2.93,-.05,[(1187,780),(1187,792),(1190,806),(1195,818),(1201,826)]); D=noband(I[7],(1171,955),-1.5,-.08,[(1143,782),(1145,797),(1152,810),(1160,820)])
    w=cv2.resize(cv2.imread('/home/claude/E02-gagai/be_aureoles/29-5_work_clean.png'),(W,H),interpolation=cv2.INTER_CUBIC)
    z=pm([(800,1120),(1000,1060),(1030,700),(1449,700),(1449,1500),(836,1500),(828,1395),(800,1270)]); z[1455:]=0
    q=mix(I[8],w,z,15)
    lg=pm([(836,1440),(1449,1440),(1449,1513),(836,1513)]); E5=mix(q,I[8],pm([(905,1040),(1042,1040),(1042,1082),(1092,1086),(1066,1124),(1012,1218),(992,1238),(940,1220),(920,1208),(914,1165)],[(868,1258),(900,1262),(922,1276),(912,1290),(870,1306),(835,1326),(805,1338),(805,1308)]),7)
    ec=pm([(1322,966),(1345,974),(1358,990),(1364,1010),(1360,1036),(1348,1056),(1332,1064),(1318,1062),(1306,1050),(1300,1000)])
    E5[1015:1072,1340:1374]=np.median(E5[985:1010,1376:1398].reshape(-1,3),0); E5=mix(E5,I[1],ec)
    OUT='/home/claude/E02-gagai/kadrai/'; import os; os.makedirs(OUT,exist_ok=True)
    for n,i in (('29-1',C),('29-2',D),('29-3',A),('29-4',B),('29-5',E5)): cv2.imwrite(OUT+n+'_kept.png',cv2.resize(i,(1080,1920),interpolation=cv2.INTER_AREA))
    cv2.imwrite('c.jpg',np.vstack([np.hstack([i[700:1500] for i in (A,B)]),np.hstack([i[700:1500] for i in (C,D)])])); cv2.imwrite('e.jpg',np.hstack([i[720:1420,790:1449] for i in (C,D,E5)]))
