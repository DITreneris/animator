import cv2,numpy as np
S=cv2.imread('/tmp/04b.jpg'); H=cv2.cvtColor(S,cv2.COLOR_BGR2HSV); h,s,v=[H[...,k].astype(int) for k in range(3)]
poly=np.zeros(S.shape[:2],np.uint8); cv2.fillPoly(poly,[np.int32([(590,1510),(640,1290),(720,1245),(812,1250),(868,1300),(905,1420),(1004,1452),(1008,1520),(900,1516),(866,1500),(866,1660),(862,1900),(850,2040),(745,2040),(655,2030),(640,1640),(600,1615)])],255)
red=((h<9)|(h>171))&(s>150)&(v>110); blue=(h>98)&(h<118)&(s>150)&(v>105)
m=np.uint8((red|blue)&(poly>0))*255; n,l,st,_=cv2.connectedComponentsWithStats(m); keep=np.isin(l,[k for k in range(1,n) if st[k,4]>120]); m=cv2.morphologyEx(np.uint8(keep)*255,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
a=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(3,3),0)[...,None]/255.
def nolion(i):
    o=i.copy(); k=np.zeros(i.shape[:2],np.uint8); cv2.ellipse(k,(1048,2012),(41,50),0,0,360,255,-1); g=np.median(i[2040:2070,985:1000].reshape(-1,3),0); q=cv2.GaussianBlur(k,(5,5),0)[...,None]/255.; return np.uint8(o*(1-q)+g*q)
def black(i,which='rb'):
    M=a*0+0; 
    w=(red if which=='r' else (red|blue)); w=cv2.dilate(np.uint8(w)*255,np.ones((5,5),np.uint8))[...,None]/255.*a if which=='r' else a
    lum=np.where(red,v/225.,v/165.).clip(.55,1.15)[...,None]; col=np.array([62,54,54.])*lum; o=i*(1-w)+col*w
    if which!='r':                                                                     # the seam between the halves goes too
        for p in ([(722,1283),(716,1400),(722,1500),(712,1640)],): pass
    e=(cv2.dilate(m,np.ones((13,13),np.uint8))>0)&((red|blue)|((v<125)&(s>70)&((h<12)|(h>165)|((h>98)&(h<125)))))&(poly>0); g=o.mean(2,keepdims=True)*np.array([1.03,.98,.98]); o=np.where(e[...,None],np.minimum(g,60),o)
    return np.uint8(o.clip(0,255))
def scarf(i):
    o=i.copy(); z=8; T=(172,163,22); D=(140,130,14); K=(24,16,20); G=(70,205,235); P=lambda q:np.int32([(int(x*z),int(y*z)) for x,y in q])
    tail=[(742,1278),(806,1282),(812,1420),(806,1560),(744,1556),(738,1420)]; wrap=[(712,1262),(712,1236),(750,1246),(800,1254),(822,1246),(836,1262),(826,1292),(780,1304),(740,1298),(718,1284)]
    cv2.fillPoly(o,[P(tail)],T,cv2.LINE_AA,3); cv2.fillPoly(o,[P([(790,1290),(806,1290),(812,1420),(806,1560),(790,1558)])],D,cv2.LINE_AA,3); cv2.polylines(o,[P(tail)],True,K,5,cv2.LINE_AA,3)
    for x in (757,772,788): cv2.line(o,tuple(P([(x,1534)])[0]),tuple(P([(x,1557)])[0]),K,3,cv2.LINE_AA,3)
    for x,y in ((760,1350),(786,1400),(762,1450),(786,1500)): cv2.circle(o,(x*z,y*z),6*z,G,-1,cv2.LINE_AA,3)
    cv2.fillPoly(o,[P(wrap)],T,cv2.LINE_AA,3); cv2.polylines(o,[P(wrap)],True,K,5,cv2.LINE_AA,3); cv2.polylines(o,[P([(722,1266),(770,1280),(824,1270)])],False,D,4,cv2.LINE_AA,3); return o
if __name__=='__main__':
    b=nolion(S); st=[b,black(b),scarf(black(b))]; c=[q[980:2140,560:1213] for q in st]; cv2.imwrite('/tmp/ph/s.png',cv2.resize(np.hstack(c),None,fx=.8,fy=.8,interpolation=3))
    for k,q in enumerate(st): cv2.imwrite('/tmp/ph/state%d.png'%k,q)
