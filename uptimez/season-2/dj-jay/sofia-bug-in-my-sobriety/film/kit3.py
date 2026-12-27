import paths as PT
EXK=.5;TURN=.3;LA=.87
from stills3 import *
from scipy import ndimage
import props as PR
V=PT.W+'vid/';UP=PT.GEM
PAM={'base':'43e8db9c','hold':'8fe3b858','right':'8d40aba8','left':'b3c7c295','cam':'610794cd','up':'43e8db9c','broken':'bb2d92ec'}
def key(im,holes=None,tol=17,inner=0):                         # lavender out: from the edges, and inside the fan's cage
    x=im.astype(np.int16);b=np.median(np.vstack([x[:12].reshape(-1,3),x[:,:6].reshape(-1,3)]),0)
    d=np.abs(cv2.GaussianBlur(im,(0,0),1.0).astype(np.int16)-b).max(2);near=d<tol
    lab,n=ndimage.label(near);e=set(np.unique(np.r_[lab[0],lab[:,0],lab[:,-1]]))-{0};m=np.isin(lab,list(e))
    if holes:
        x0,y0,x1,y1=holes;h=np.zeros_like(m);h[y0:y1,x0:x1]=True;m|=near&h
    if inner:                                          # gaps between arm and body, and Gemini's soft drop shadow
        xf=cv2.GaussianBlur(im,(0,0),.8).astype(np.float32);kk=(xf@b)/(b@b);sh_=(np.abs(xf-kk[...,None]*b).max(2)<9)&(kk>.66)&(kk<1.07)
        l2,n2=ndimage.label(sh_);sz=np.bincount(l2.ravel());dm=ndimage.binary_dilation(m,iterations=3)
        t=np.zeros(n2+1,bool);t[np.unique(l2[dm])]=True;ex=np.bincount(l2.ravel(),near.ravel());t|=(sz>inner)&(ex>EXK*sz);t[0]=False;m|=t[l2]
    m=ndimage.binary_dilation(m,iterations=1);a=1-cv2.GaussianBlur(m.astype(np.float32),(0,0),.9)
    return np.dstack([im[...,::-1].astype(np.float32)/255*a[...,None],a[...,None]])
def pam(n):                                            # Gemini Pam, our own flat fan drawn over hers
    im=cv2.imread(UP+PAM[n]+'-image.jpg');bg=tuple(int(v) for v in np.median(im[:12].reshape(-1,3),0))
    if n=='right':
        im0=im.copy();im=PR.on(im,lambda c:(PR.fan(c,1192,1545,208,270,898,(1012,1100,1650,1870),turn=TURN),PR.switch(c,1150,2085,15)))
        hs=cv2.cvtColor(im0,cv2.COLOR_BGR2HSV);m=np.zeros(im.shape[:2],bool);m[1790:2030,840:1215]=1            # her fingers stay on top of the stand
        sk=(hs[...,0]<20)&(hs[...,1]>45)&(hs[...,2]>190)&m;sk=cv2.morphologyEx(sk.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((19,19)));sk=cv2.dilate(sk,np.ones((13,13)))>0;im[sk&m]=im0[sk&m]
    if n in('up','base'):
        base=im.copy();cv2.rectangle(im,(470,120),(1110,858),bg,-1);cv2.rectangle(im,(595,855),(745,925),(62,58,60),-1)
        if n=='up':im=PR.on(im,lambda c:(PR.fan(c,850,485,225,318,500,(606,738,560,915),turn=TURN),PR.switch(c,800,955,17)))
        else:im=PR.on(im,lambda c:(PR.poly(c,[(606,918),(616,800),(640,838),(664,762),(690,826),(712,778),(728,830),(738,918)]),PR.fs(c,'#4B4753'),PR.switch(c,800,955,17)))
        im[860:1000,470:603]=base[860:1000,470:603]
    H_={'cam':(510,1600,940,2040),'broken':(660,1880,1150,2330)}.get(n);l=key(im,H_)
    if n in('up','base'):
        for b in((440,1000,970,1190),(440,1190,570,1420),(880,1190,970,1420),(790,2250,900,2576)):l=l*key(im,b)[...,3:]
    return l,1.
def robot():
    B=PT.UP_REPO+'/the-blueprint/rough_work/pic_hands/robot_gemini/library_v1/robot_library_D_basic.png'
    t=cv2.bilateralFilter(cv2.resize(cv2.imread(B)[945:1250,942:1250],(1080,1070),interpolation=cv2.INTER_LANCZOS4),9,28,5)
    big=np.full((1500,1400,3),np.median(t[8:60].reshape(-1,3),0),np.uint8);big[430:,:1080]=t
    
    def body(c):c.save();c.rectangle(0,1118,1400,500);c.clip();PR.ell(c,545,1228,158,180);PR.fs(c,'#F1ECDF');c.restore()
    b0=big.copy();cv2.rectangle(b0,(372,1346),(722,1412),tuple(int(v) for v in np.median(t[8:60].reshape(-1,3),0)),-1)
    im=PR.on(b0,lambda c:(body(c),PR.lamp(c,585,1290,-LA)))
    for x0,y0,x1,y1 in((318,1262,452,1352),(628,1262,760,1352)):                                             # both hands go back on top, on the lamp
        g=big[y0:y1,x0:x1].astype(int);sp=g.max(2)-g.min(2);m=((sp<34)&(g.mean(2)>95)&(g.mean(2)<205)).astype(np.uint8)
        n,lb,st,_=cv2.connectedComponentsWithStats(m);j=1+np.argmax(st[1:,4]);m=cv2.dilate(cv2.morphologyEx((lb==j).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))),np.ones((13,13)))>0;im[y0:y1,x0:x1][m]=big[y0:y1,x0:x1][m]
    return key(im)
def room(im,fl,at=None):                               # a cheap office wearing leftover stage light
    im=im/max(np.median(im),1e-3)*.42;w=im*np.array([.60,.27,.56],np.float32)+np.array([.02,.0,.02],np.float32)
    if at:
        for r,k in((430,.045),(330,.05),(240,.055)):w=w+disc(at,r,1)*np.array([1.,.32,.62],np.float32)*k
    f=im*np.array([.42,.24,.46],np.float32);y=int(fl);o=w.copy();o[y:]=f[y:];o[y-5:y+4]=np.array(H('#1C0C1F'),np.float32);return o
def vid(g,f):return key(cv2.imread(V+f'g{g}/{f+1:03d}.png'),inner=2500 if g==3 else 250)
def lay(sp,scale,ax,ay,px,py,size=(1080,1920)):        # sprite point (ax,ay) lands on (px,py)
    M=np.float32([[scale,0,px-ax*scale],[0,scale,py-ay*scale]]);return cv2.warpAffine(sp,M,size,flags=cv2.INTER_AREA if scale<1 else cv2.INTER_CUBIC)
def over(im,l):return im*(1-l[...,3:])+np.clip(l[...,:3],0,1)
def shade(l,k=(.80,.74,.90),rw=7):
    a=l[...,3:];c=l[...,:3]*np.array(k,np.float32);r=rim(a,rw)*a;return np.dstack([c*(1-r*.7)+RIML*r*.7*a,a])
def plum(dark=1.,rr=((300,(.36,.10,.28)),(245,(.52,.15,.35)),(198,(.68,.24,.41))),at=(224,430)):
    q,c,k=surf();c.set_source_rgb(*H('#35142F'));c.paint()
    for r,col in rr:c.arc(*at,r,0,2*math.pi);c.set_source_rgb(*col);c.fill()
    return arr(q)[0]*dark
def office(cam=(298.5,331,2.58)):
    DO.CAMS['b']=(cam,'b');q,c,k=surf();DO.room(k,'b',machine='ok',throne=False);g=np.ones((1920,1080,1),np.float32)*.56
    return arr(q)[0]*g*np.array([.90,.80,1.10],np.float32)+AMB*.10
def shadow(im,x,y,w,h=16):e=soft(lambda m:cv2.ellipse(m,(int(x),int(y)),(int(w),h),0,0,360,255,-1,cv2.LINE_AA),2);return im*(1-e*.42)
def spot(im,lit,p,r,src=(900,-90),k=.40):
    D=disc(p,r,4);B=beam(p,r,src);im=im*(1-D)+lit*D;o=B*(1-D)*k;return im+(SPOT-im)*o
def flyat(im,x,y,w,s='bored',v='front',**kw):return put_fly(im,x,y,w,view=v,glow=True,shadow=(0,0) if kw.pop('air',0) else (-5,6),**dict(STATES[s],**kw))
DON={'calm':'47e529bc','angry':'caaa17f0','hit':'7f4b6872'}
def don(n):                                            # Gemini Don: crown redrawn smooth, only his own body kept (its fly and swing lines go)
    im=cv2.imread(UP+DON[n]+'-image.jpg');k=im.shape[1]/1449;P=lambda v:(np.array(v,float)*k).astype(np.int32)
    xs=np.linspace(545,872,60);ys=1121+((xs-709)/163)**2*46
    bg=tuple(int(v) for v in np.median(im[:12].reshape(-1,3),0));sk=tuple(int(v) for v in im[int(1165*k),int(760*k)])
    up=np.vstack([np.c_[xs,ys],[[840,1098],[590,1098]]]);dn=np.vstack([np.c_[xs,ys],[[835,1172],[585,1172]]])
    im=im.copy();cl=slice(int(1095*k),int(1180*k)),slice(int(585*k),int(845*k));w_=im.copy()
    cv2.fillPoly(w_,[P(up)],bg);cv2.fillPoly(w_,[P(dn)],sk);cv2.polylines(w_,[P(np.c_[xs,ys])],False,(20,20,22),int(14*k),cv2.LINE_AA);im[cl]=w_[cl]
    l=key(im);lab,q=ndimage.label(l[...,3]>.5);b=np.argmax(np.r_[0,np.bincount(lab.ravel())[1:]])
    return l*ndimage.binary_dilation(lab==b,iterations=2)[...,None],k
L=lambda n:np.asarray(Image.open(O+n).convert('RGB')).astype(np.float32)/255
def lib(n):                                            # library cells already cut to 1080x1920 on lavender
    return key(cv2.imread(O+n))
def add(t0,t1,im,what,tmp=''):F.append((t0,t1,(np.clip(im,0,1)*255).astype(np.uint8),what,tmp));print(t0,what,flush=True)

def sof1(f):return lay(vid(1,f),1.755,205/540*720,498/960*1280,398,880)
def cut(n):return shade(n,(.92,.88,.95))
TWO=((470,(.36,.10,.28)),(380,(.52,.15,.35)))
