# 8 ---- the lady straightens the cardboard's collar, then lays her cheek on it (Tomas's Gemini picture G8). Runs inside film.py after top10.py
def _key8():
    s=cv2.imread('g8.jpg').astype(np.float32); k=s.shape[1]/2576.; g=s[...,1]-np.maximum(s[...,0],s[...,2]); a=1-np.clip((g-14)/60,0,1); a=cv2.erode(a,np.ones((3,3))); a=cv2.GaussianBlur(a,(0,0),.7); s[...,1]=np.minimum(s[...,1],np.maximum(s[...,0],s[...,2])); q=np.dstack([s,a*255])
    if abs(k-1)>.01: q=cv2.resize(q,(2576,int(round(s.shape[0]/k))),interpolation=cv2.INTER_AREA)
    return q[:,200:1230].copy(),q[:,1500:2400].copy()
LA,LB=_key8()
def _front(q,polys,x0):
    m=np.zeros(q.shape[:2],np.uint8); [cv2.fillPoly(m,[np.int32([(x-x0,y) for x,y in p])],255) for p in polys]; o=q.copy(); r=(q[...,2]-q[...,1]>70)&(q[...,1]<72)&(q[...,2]>75)&(np.mgrid[:q.shape[0],:q.shape[1]][0]>690); r=cv2.dilate(cv2.morphologyEx(r.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7))),np.ones((3,3))); m[r>0]=0      # no dress on her arms
    a=(np.minimum(o[...,3],m)>128).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9))); n,l,st,_=cv2.connectedComponentsWithStats(a); a=np.isin(l,[i for i in range(1,n) if st[i,4]>4000]).astype(np.float32); o[...,3]=np.minimum(o[...,3],cv2.GaussianBlur(a,(0,0),1)*255); return o
LAF=_front(LA,[[(230,600),(400,610),(442,720),(440,800),(470,805),(466,890),(540,995),(562,1078),(600,1100),(520,1172),(500,1172),(440,1060),(360,930)],[(440,640),(590,650),(632,720),(664,850),(702,850),(702,900),(892,1108),(900,1230),(840,1222),(740,1120),(660,990),(604,960),(560,880),(470,800)]],200)
LBF=_front(LB,[[(1590,750),(1755,750),(1778,818),(1806,884),(1828,985),(1890,975),(1892,1040),(2112,1172),(2180,1290),(2085,1296),(1960,1222),(1868,1112),(1800,1100),(1590,900)],[(1540,220),(2080,220),(2080,660),(1960,620),(1870,700),(1740,740),(1540,620)]],1500)
K8=.60
def s5b(t):
    im,tb,m=club(.62); im=im.copy(); guests(im,(('blonde',905,1150,640),('white',1030,1160,660)),.60,1.5)
    cx=-165+(7*np.sin(np.pi*e(.10,.24,t))+6*np.sin(np.pi*e(.28,.40,t))+10*np.sin(np.pi*e(.50,.66,t)))      # the board gives a little when she touches it
    def lady(q,ax,ay,x,y): put(im,q,x-ax*K8,y-ay*K8,K8)
    if t<.50: u=6*np.sin(np.pi*e(.10,.24,t))+6*np.sin(np.pi*e(.28,.40,t)); q,f,a=LA,LAF,(330,720,648+u,930-u*.6)
    else: d=so(e(.48,.62,t)); q,f,a=LB,LBF,(330,860,790+16*(1-d),1060-14*(1-d))
    whole=t<.50; whole or lady(q,*a); put(im,CARD,cx,206,1.72); lady(q if whole else f,*a); im=im*(1-m)+tb*m; polish.nochips(im); put(im,WF,330,1150,340/WF.shape[0])
    for x,p,v,r in polish.FZ:                                      # the drink sparkles
        u=(p+v*t)%1; y=1412-195*u; x_=x-170+4*np.sin(9*u+p*6)
        if 378<x_<575: cv2.circle(im,(int(x_*8),int(y*8)),int(r*8),(140,214,255),-1,cv2.LINE_AA,3); cv2.circle(im,(int((x_-r*.3)*8),int((y-r*.3)*8)),int(r*3),(225,246,255),-1,cv2.LINE_AA,3)
    return im
