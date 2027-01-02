"""E10 Pity: covers A, B, C from the film's own drawings on the season's rays and title. python3 cover_e10.py"""
import sys,ast,math,subprocess; sys.path.insert(0,'.'); sys.argv=['x','none']; exec(open('film.py').read().split("if __name__=='__main__':")[0])
W,H=1080,1920; INK=(.15,.11,.09)
def lam(f):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); f(cairo.Context(s)); s.flush(); q=np.ndarray((H,W,4),np.uint8,s.get_data(),0,(s.get_stride(),4,1)).copy(); a=q[...,3:].astype(np.float32); q[...,:3]=np.where(a>0,q[...,:3]*255./np.maximum(a,1),0).clip(0,255); return q
def over_(im,q): a=q[...,3:]/255.; return (im*(1-a)+q[...,:3]*a).round().astype(np.uint8)
YR,XR=np.mgrid[0:H,0:W]; _s=open('../../../ruby-tv/03-dad/work/covers.py').read()
exec('\n'.join(ast.get_source_segment(_s,n) for n in ast.parse(_s).body if isinstance(n,ast.FunctionDef) and n.name in ('rays2','title')))
def rays(x,y,dark,light):
    g=rays2(x,y).astype(np.float32).mean(2); a,b=np.percentile(g,(5,95)); u=np.clip((g-a)/(b-a),0,1)[...,None]; return np.uint8(np.float32(dark)*(1-u)+np.float32(light)*u)
def lay(im,q,k,x,y,ang=0.,ax=0,ay=0,dark=1.,ring=0):
    """the drawing's point (ax, ay) lands on (x, y)"""
    q=q.astype(np.float32); a=q[...,3:]/255; c,s=math.cos(math.radians(ang))*k,math.sin(math.radians(ang))*k; p=cv2.warpAffine(np.dstack([q[...,:3]*a*dark,a]),np.float32([[c,-s,x-c*ax+s*ay],[s,c,y-s*ax-c*ay]]),(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC).clip(0,255); al=p[...,3:].clip(0,1); im=im.astype(np.float32)
    if ring: r=cv2.GaussianBlur(cv2.dilate(al[...,0],cv2.getStructuringElement(2,(2*ring+1,)*2)),(0,0),.8)[...,None]; im=im*(1-r)+np.float32([22,16,30])*r
    return np.uint8((im*(1-al)+p[...,:3]).clip(0,255))
def alone(f):
    """a figure that the film only draws over a picture: drawn over black and over white"""
    b,w=np.zeros((H,W,3),np.float32),np.full((H,W,3),255,np.float32); f(b); f(w); a=1-((w-b).mean(2)/255).clip(0,1); return np.dstack([(b/np.maximum(a,1e-3)[...,None]).clip(0,255),a*255])
BLUE,LBLUE=(120,48,26),(150,68,40); VIO,LVIO=(112,36,66),(140,54,90); TEAL,LTEAL=(168,96,30),(190,118,48)
def keys(im,x,y,k,ang=-72):
    c=(int(x+12*k/.6),int(y-9*k/.6)); cv2.ellipse(im,c,(int(40*k),int(28*k)),-14,0,360,(14,8,30),int(22*k),cv2.LINE_AA); cv2.ellipse(im,c,(int(40*k),int(28*k)),-14,0,360,(205,210,215),int(10*k),cv2.LINE_AA); return lay(im,KEY,k,x,y,ang,KEY.shape[1]*.3,KEY.shape[0]*.3)
def box(q): y,x=np.where(q[...,3]>40); return q[y.min():y.max()+1,x.min():x.max()+1]
def A(words=True):
    """two identical men: the paper one is in, the real one is not"""
    im=rays(540,1000,BLUE,LBLUE); im=lay(im,GM,1.66,545,655,0,214,12,ring=4)
    im=lay(im,CARD,1.20,800,1115,4,330,210); im=lay(im,GP_['hey'],1.12,262,1120,-3,355,260,ring=3)
    return title(im,[("DON'S ALREADY",540,392,136),("INSIDE.",540,578,190)]) if words else im
PITY=None
def pity():
    """Dad's face of 5c, eyes open and on his son, the brows up at the inner ends, on his whole body without the cup"""
    global PITY
    if PITY is None: shot_5c(0); PITY=alone(lambda b:TURN[0].draw(b,BT)); PITY[1205:]=0
    return PITY
BT=1.12
def span(q,y): x=np.where(q[y,:,3]>128)[0]; return x.min(),x.max()
def B(words=True):
    """he is given the keys out of pity and thinks he earned them"""
    d=pity(); ys=np.where(d[...,3].max(1)>128)[0][0]; yd=np.where(DN[...,3].max(1)>128)[0][0]; wd=max(np.ptp(span(d,y)) for y in range(ys+300,1150,10)); wn=max(np.ptp(span(DN,y)) for y in range(yd+100,yd+330,5)); r=wn/wd; xd=np.mean(span(d,ys+60)); xn=np.mean(span(DN,yd+int(60*r)))
    K=1.16; X,Y=650,645; im=rays(660,960,VIO,LVIO); body=DN.copy(); body[:int(yd+(1180-ys)*r)]=0; im=lay(im,d,K*r,X,Y,0,xd,ys,ring=3); im=lay(im,body,K,X,Y,0,xn,yd); im=lay(im,d,K*r,X,Y,0,xd,ys)
    im=lay(im,PM,1.22,285,1215,0,222,300,ring=4); im=keys(im,285+(118-222)*1.22-30,1215+(597-300)*1.22+14,.86,KA)
    return title(im,[("I EARNED",540,400,184),("THIS.",540,584,184)]) if words else im
KA=-58
def C(words=True):
    """the owner stands behind his own rope"""
    im=rays(480,1000,TEAL,LTEAL); im=lay(im,DN,1.02,318,650,0,429,8,ring=3)
    r=box(ROM if 'ROM' in globals() else RO); k=690/r.shape[1]; im=lay(im,r,k,-60,1440,0,0,0,ring=3); im=lay(im,PM,1.34,770,1075,0,222,300,ring=4); im=keys(im,770+(118-222)*1.34-32,1075+(597-300)*1.34+14,.94,KA)
    return title(im,[("I'M THE",540,400,184),("OWNER.",540,584,184)]) if words else im
def checks(L):
    f=lambda i,w,h:cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA); S=np.full((1010,1560,3),245,np.uint8)
    for n,(k,g) in enumerate(L):
        im=g(); x=10+n*520; d=im.copy(); o=d.copy(); o[:240]=(200,60,200); o[H-250:]=(60,60,200); o[760:1720,940:]=(60,160,255); d=cv2.addWeighted(d,.6,o,.4,0)
        S[10:650,x:x+360]=f(d,360,640); S[10:223,x+375:x+495]=f(im,120,213); S[235:395,x+375:x+495]=f(im[240:1680],120,160); S[407:620,x+375:x+495]=f(g(False),120,213); cv2.putText(S,k,(x,700),0,1,(0,0,0),2,cv2.LINE_AA)
    return S[:720]
if __name__=='__main__' or True:
    L=[('A',A),('B',B),('C',C)]; P=[g() for _,g in L]; O='build/'
    for (k,_),p in zip(L,P): cv2.imwrite(O+f'E10_virselis_{k}.png',p)
    cv2.imwrite(O+'abc.png',np.hstack([cv2.resize(p,(600,1067),interpolation=cv2.INTER_AREA) for p in P])); cv2.imwrite(O+'checks.png',checks(L))

    cv2.imwrite(O+'z.png',np.hstack([P[0][1150:1700,300:960],P[1][1150:1700,420:1080],P[1][1300:1850,20:680],P[2][1200:1750,420:1080]]))
    F=[]
    for t in (.75,.9,1.0,1.1,1.45,1.6,1.8): F.append(cv2.resize(shot_5c(t),(270,480),interpolation=cv2.INTER_AREA))
    cv2.imwrite(O+'f5c.png',np.hstack(F))
