"""Order 48, Tomas's pictures of Mom and Don: cut out of the studio. Everything at 1152x2048."""
import cv2,os,numpy as np
P_=os.path.dirname(os.path.abspath(__file__))+"/"; G_=P_+"gemini/"; SET_=P_+"../../../ruby-tv/05-alpha/film/set/"
GW,GH=1152,2048
_C=cv2.imread(SET_+"plate_empty.webp")
ST=cv2.warpAffine(_C,np.float32([[GW/1080,0,(540-1010)*GW/1080],[0,GW/1080,(960-1180)*GW/1080]]),(GW,GH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def load(n): return cv2.resize(cv2.imread(G_+n.replace(".png",".webp")),(GW,GH),interpolation=cv2.INTER_AREA if n[0] in"abc" else cv2.INTER_CUBIC)
def cut(im,out=(),inn=()):
    d=np.abs(cv2.GaussianBlur(im,(5,5),0).astype(np.int16)-cv2.GaussianBlur(ST,(5,5),0)).max(2); ink=(im.max(2)<100).astype(np.uint8)
    n,l,s,c=cv2.connectedComponentsWithStats(1-ink,connectivity=4); big=np.bincount(l.ravel(),weights=(d>34).ravel().astype(float),minlength=n)/np.maximum(1,s[:,4]); fg=(big>.55)&(s[:,4]>20); fg[0]=False
    lum=[np.bincount(l.ravel(),weights=im[...,k].ravel().astype(float),minlength=n)/np.maximum(1,s[:,4]) for k in range(3)]
    for i in range(1,n):
        x,y,w,h,a=s[i]; cx,cy=c[i]
        if a<15: continue
        if x>640 and x+w<1092 and y>1085 and y+h<1660: fg[i]=True                                    # shirt front, the hand on her sleeve
        if a<1300 and (572<cx<705 or 1060<cx<1150) and 860<cy<1180 and lum[1][i]>200 and w<45 and h<45: fg[i]=True   # the beads
        if cy>1300 and lum[2][i]>220 and lum[1][i]<213 and a<30000 and x>3: fg[i]=True                        # hands
        if cy>1860 and lum[1][i]>140 and a<60000: fg[i]=True                                          # her legs
    for x,y in inn: fg[l[y,x]]=True
    for x,y in out: fg[l[y,x]]=False
    m=fg[l].astype(np.uint8); own=ink&cv2.dilate(m,cv2.getStructuringElement(2,(21,21))); mass=cv2.dilate(cv2.morphologyEx(ink,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(15,15))),np.ones((5,5),np.uint8))&ink; m|=own|mass; m[300:445,255:395]|=ink[300:445,255:395]; m[1870:2048,700:1010]|=(im[1870:2048,700:1010,1]>140).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(1-m,connectivity=4)
    for i in range(1,n):
        if s[i,4]<160: m[l==i]=1
    m[1545:1820,514:578]=0                                     # the armchair's bits between them
    n,l,s,_=cv2.connectedComponentsWithStats(m)
    for i in range(1,n):
        if s[i,4]<3000: m[l==i]=0
    return m
OUT={"d":[(612,1077),(615,1110),(640,1120),(1065,1077),(1070,1040),(600,1310),(612,1290)]}
def layer(im,m): a=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8); return np.dstack([im,(a*255).astype(np.uint8)])
def fig(n):
    im=load(n)
    if n[0]=="d":                                               # the same bump as in the other pictures
        a=load("a.jpg"); q=np.zeros((GH,GW),np.uint8); cv2.circle(q,(376,526),62,1,-1); yy,xx=np.mgrid[0:GH,0:GW]; im[(q>0)&(im.max(2)>112)&(((xx-291)/222)**2+((yy-655)/218)**2<.95)]=np.median(im[600:640,230:330].reshape(-1,3),0); q[:]=0; cv2.ellipse(q,(357,493),(55,45),0,0,360,1,-1); im[q>0]=a[q>0]
    inn=[]
    if n[0]=="r": inn=[(x,y) for y in range(470,530,3) for x in range(398,470,3) if ((x-291)/222)**2+((y-655)/218)**2<.93 and im[y,x].max()>150]
    L_=layer(im,cut(im,out=OUT.get(n[0],()),inn=inn))
    if n[0]=="d":                                               # his head's outline runs on past the bump
        from scipy.interpolate import CubicSpline
        P=np.float64([(330,441.5),(369,453),(394,468),(418,488.5),(435.5,507.5),(461.5,540.5)]); q=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; C=CubicSpline(q,P)(np.linspace(q[1]-14,q[4],60)); z=np.zeros((GH*2,GW*2),np.uint8); cv2.polylines(z,[np.int32(C*2)],False,255,17,cv2.LINE_AA)
        z=cv2.resize(z,(GW,GH),interpolation=cv2.INTER_AREA); w=z[...,None]/255.; L_[...,:3]=(L_[...,:3]*(1-w)+np.float32([12,10,18])*w).astype(np.uint8); L_[...,3]=np.maximum(L_[...,3],z)
    return L_
def don(a):
    """Don alone. Below his elbow Mom covered his arm in picture a, so the whole arm and hand come from rub_01 (same drawing, same place)"""
    q=np.zeros((GH,GW),np.uint8); cv2.fillPoly(q,[np.int32([(0,0),(640,0),(600,600),(560,690),(538,750),(552,860),(559,1090),(561,1132),(500,1132),(500,1490),(512,1490),(514,1700),(520,2048),(0,2048)])],1); b=a.copy(); b[...,3]*=q
    r=np.roll(fig("rub_01.png"),1,0); yy,xx=np.mgrid[0:GH,0:GW].astype(np.float32); r=cv2.remap(r,xx-1.7*np.clip((1210-yy)/78,0,1)*np.clip((xx-515)/25,0,1),yy,cv2.INTER_LINEAR); p=np.zeros_like(q); cv2.fillPoly(p,[np.int32([(500,1132),(561,1132),(566,1160),(580,1200),(606,1290),(600,1340),(593,1390),(592,1420),(589,1460),(586,1493),(500,1493)])],1); r[...,3]*=p; k=p>0; b[k]=r[k]; b[1492:1530,511:,3]=0; return b
def scrub(d,a):
    """picture d in two: the scrubbing arm, and the two of them with his shirt whole underneath"""
    im=d[...,:3]; k=GW/941.; ink=(im.max(2)<100).astype(np.uint8); n,l,_,_=cv2.connectedComponentsWithStats(1-ink,connectivity=4); m=np.zeros((GH,GW),np.uint8)
    for x,y in((245,1060),(300,1008),(300,1050),(340,1080),(372,1060),(470,1030),(270,1112)): m|=(l==l[int(y*k),int(x*k)]).astype(np.uint8)
    q=np.zeros_like(m); cv2.fillPoly(q,[np.int32([(x*k,y*k) for x,y in((222,1000),(245,984),(342,1000),(365,1022),(480,962),(590,908),(640,960),(580,1030),(465,1096),(370,1108),(328,1134),(222,1122))])],1)
    m&=q; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25))); m|=cv2.dilate(m,cv2.getStructuringElement(2,(17,17)))&ink; m&=q
    arm=layer(im,m); base=d.copy(); h=cv2.dilate(m,np.ones((19,19),np.uint8))>0; xx=np.arange(GW)[None]; w=h&(xx<553); f=a.copy(); nv=(f[...,0]>f[...,2].astype(int)+22)&(f[...,:3].max(2)<125); f[nv,:3]=np.clip(f[nv,:3].astype(int)+(np.median(d[1300:1500,150:200,:3].reshape(-1,3),0)-np.median(a[1300:1500,150:200,:3].reshape(-1,3),0)).astype(int),0,255); base[w]=f[w]; g=(cv2.dilate(m,np.ones((11,11),np.uint8))>0)&(xx>=553)&(xx<690); base[g,3]=0; return arm,base
