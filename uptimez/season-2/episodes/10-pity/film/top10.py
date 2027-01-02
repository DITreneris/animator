# E10, ten ideas (2 Jan, 13:02). Runs inside film.py, before the shot list. Lengths and cuts stay the same
import jump as _jump
# 1 ---- everybody in the background moves on the beat of "Bugs, Baby" (14 bars = the film; the club cut is a downbeat)
BT_=35.0666667/56; BT0=12.6-5*35.0666667/14
def beat(): x=((people10.PH[0]-BT0)/BT_); return int(np.floor(x)),x%1
def _bb(i,a=5):
    n,p=beat(); loud=1.9 if 12.58<=people10.PH[0]<26.5 else 1.3; p=(p+.03*((i%3)-1))%1; return a*loud*(.5+.5*np.cos(2*np.pi*p))**1.4
people10.bb=_bb
def _figure(im,sp,x,fy,h,dark=.8,bob=0,blur=0,tint=(1,1,1),lay_=None):
    k=h/sp.shape[0]; p=sp.copy(); p[...,:3]*=np.float32(tint)*dark
    if blur: p[...,:3]*=p[...,3:]/255; p=cv2.GaussianBlur(p,(0,0),blur/k); p[...,:3]=np.where(p[...,3:]>1,p[...,:3]*255/np.maximum(p[...,3:],1),0).clip(0,255)
    H0=sp.shape[0]; M=[[k,0,x-sp.shape[1]*k/2],[0,k,fy-H0*k+bob]]; (lay_(im,p,M) if callable(lay_) else (place.lay(im,p,M) if lay_ else warp(im,p,M)))      # a whole figure dips on the beat: never bent, never swayed
people10.figure=_figure
# 5 ---- the rope has weight: two more swings, and it gives way when he leans on it
PRESS=[0.]
def ropeup(im,t,t0):
    u=t-t0; w_=1+(.78*np.exp(-3.5*u)*np.cos(2*np.pi*2.4*u) if u>=0 else 0)+PRESS[0]; warp(im,ROM,[[PP_,0,PX],[0,PP_*w_,PY+1037*PP_*(1-w_)]])
motion3.ropeup=_jump.ropeup=ropeup; _jump.__dict__['ropeup']=ropeup
# 6 ---- one eyebrow of the guard
def gbrow(q,x0,x1,y0,y1,up,ang):
    o=q.copy(); sk=np.median(o[y0-1:y1+1,x0-9:x0-4,:3].reshape(-1,3),0); w=o[y0:y1,x0:x1].copy(); dk=np.clip((150-w[...,:3].max(2))/70,0,1); o[y0-1:y1+1,x0:x1,:3]=sk; t=np.zeros_like(o); t[y0:y1,x0:x1,:3]=w[...,:3]*dk[...,None]; t[y0:y1,x0:x1,3]=dk*255
    M=cv2.getRotationMatrix2D(((x0+x1)/2,(y0+y1)/2),ang,1); M[1,2]-=up; f=cv2.warpAffine(t,M,(o.shape[1],o.shape[0]),flags=cv2.INTER_CUBIC).clip(0,255); k=f[...,3:]/255; o[...,:3]=o[...,:3]*(1-k)+f[...,:3]; return o
GST0=GST; GSTB=[GST0]+[gbrow(GST0,342,410,74,97,u,a) for u,a in ((5,3),(11,6))]
_s2=s2
def s2(t):
    global GST
    u=e(.34,.50,t)-e(1.02,1.16,t); GST=GSTB[int(round(2*max(u,0)))]; PRESS[0]=.42*np.sin(np.pi*e(.30,1.02,t))**2
    try: return _s2(t)
    finally: GST=GST0; PRESS[0]=0.
# 9 ---- the curl and the hem come later than the body
def follow(sp,v,c=.055):
    """v: how fast he rises (px a second; falls: below zero)"""
    h=sp.shape[0]; a=float(np.clip(v*c,-34,34)); b=float(np.clip(v*c*.9,-22,30)); pts=np.array([0,112,.62*h,.855*h,.905*h,h-1],np.float32); dst=pts+np.array([a,0,0,b,0,0],np.float32); dst=np.maximum.accumulate(dst+np.arange(6)*.01); y=np.arange(h,dtype=np.float32); src=np.interp(y,dst,pts).astype(np.float32); src[y<dst[0]]=-10
    return remap_(sp,src,None)
def remap_(sp,src,dx):
    h,w=sp.shape[:2]; mx=np.tile(np.arange(w,dtype=np.float32),(h,1)); mx=mx if dx is None else mx-np.float32(dx)[:,None]; p=sp.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.remap(p.astype(np.float32),mx,np.tile(src[:,None],(1,w)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); f[...,:3]=np.where(f[...,3:]>1,f[...,:3]*255/np.maximum(f[...,3:],1),0).clip(0,255); return f
def curl(sp,s,foot=118):
    """the curl bends to the side by s at its tip"""
    h=sp.shape[0]; y=np.arange(h,dtype=np.float32); return remap_(sp,y,s*np.clip((foot-y)/foot,0,1)**1.5)
DRV,HAIL=GP_['drive'],GP_['hail']
def _swing(T): return -46*np.exp(-4.2*(T-.34))*np.cos(2*np.pi*2.7*(T-.34)) if T>=.34 else -46*sm(e(.14,.34,T))
def _car(fn,T0_):
    def g(t,*a):
        T=t+T0_; s=_swing(T); GP_['drive']=curl(DRV,s); GP_['hail']=curl(HAIL,s*1.2)
        try: return fn(t,*a)
        finally: GP_['drive'],GP_['hail']=DRV,HAIL
    return g
carw=_car(carw,0.); cardw=_car(cardw,1.2)
def s4b(t):
    hp=lambda x:40*np.sin(np.pi*e(0,.9,x)*2)**2*1.25; l=lv('dad',t-.04); im=door_view((follow(CO_S,(hp(t)-hp(t-.05))*20),251),t,hop=hp(t),ms=(l,251,306,88) if l else None)
    bub("DAD!",170,372,(196,372+14),shout=True) if t<LEN['dad']+.25 else None; return im
def s5a(t):
    hp=lambda x:40*abs(np.sin(np.pi*(e(.0,.5,x)*2)))
    if t<.55: return door_view((follow(CO_S,(hp(t)-hp(t-.05))*20),251),t,hop=hp(t),dx=26*np.sin(np.pi*2*e(0,.5,t)))
    q=sm(e(.84,1.42,t)); dr_=sm(e(.72,.86,t)); sp=PMC if t<.72 else curl(SAD,-26*np.sin(np.pi*e(.72,1.30,t))*np.exp(-1.2*(t-.72))); return door_view((sp,222),t,z=1-.12*q,hop=step2(e(.84,1.42,t),9))
# 2, 4 ---- the cardboard falls on Dad's shoulder while he talks to it; then he drinks its health and waits for an answer
CHEAD=CARD.copy(); CHEAD[425:]=0; CHEAD[345:,548:]=0
def cardat(im,ang,dx=0.,dy=0.,head=False):
    M=cv2.getRotationMatrix2D((330,1085),-ang,1.); M[:,2]+=[-105+dx,450+dy]; warp(im,CARD if not head else CHEAD,M)
HIT=1.30                                                          # second of shot 4 at which it lands on him
def topple(t,b):
    """its angle, and how Dad gives way"""
    if t<HIT: u=e(.52,HIT,t); return 15.5*u**2.6,0.
    c=b+.52; j=np.exp(-9*(t-HIT))*np.cos(2*np.pi*4*(t-HIT))
    if t<c: return 15.5-2.2*j*(t>HIT)+2.2*np.exp(-30*(t-HIT)),3.2*np.exp(-7*(t-HIT))
    u=t-c; return 15.5*(1-so(e(0,.24,u)))-7*np.sin(2*np.pi*1.9*max(u-.16,0))*np.exp(-4.5*max(u-.16,0))*(u>.16),0.
DB=None
def dadbase(im,an,y,brow,dxp=None,lid=0,cup=(0,0)):
    """Dad without the cup in his hand, and the hand that lifts it"""
    if TURN[0] is None: shot_5c(0)
    T=TURN[0]; R_=np.vstack([cv2.getRotationMatrix2D((749,1420),an,1),[0,0,1]]); M=R_@np.array([[.40,0,335],[0,.40,y],[0,0,1.]]); polish.warpn(im,T.head(dxp,brow,lid),M[:2]); k=.305; x=692+cup[0]; yy=1046+cup[1]; M=R_@np.array([[k,0,x-2115*k],[0,k,yy-670*k],[0,0,1.]]); polish.warpn(im,T.h,M[:2])
def s4(t,line='like'):
    im=CL.copy(); guests(im,(('blonde',438,1150,560),('white',1010,1150,600),('mous',60,1130,640))); a=.34; b=a+LEN['like']+.12; y=435
    n,t0=(('like',a) if t<b-.05 else ('finish',b)) if line=='like' else ('sentence',.10); l=lv(n,t-t0)
    if line=='like':
        ca,g=topple(t,b); cardat(im,ca); c=b+.52; an=6.*sm(e(.50,.86,t))*(1-.45*(t>=HIT))-g+6.5*np.sin(np.pi*e(c-.10,c+.34,t))-3.3*sm(e(c+.1,c+.4,t)); sp=SIP if t<.27 else CUP
        M=cv2.getRotationMatrix2D(((749-335)/.8,(1420-y)/.8),an,.80); M[:,2]+=[749-(749-335)/.8,1420-(1420-y)/.8]; warp(im,sp,M)
    else:
        cardat(im,0); up=so(e(.72,.92,t)); an=5.*sm(e(.50,.86,t)); wob=5*np.exp(-9*(t-.92))*np.cos(30*(t-.92)) if t>.92 else 0; dadbase(im,an,y,.25*round(4*sm(e(.88,1.06,t)))*.9,None,0,(-34*up,-118*up+wob))
    r=np.deg2rad(an); d_=1420-(y+539*.8); mouth(im,749-d_*np.sin(r),1420-d_*np.cos(r),100,l)
    if line=='like' and (.60<=t<.68 or HIT<=t<HIT+.10): lids(im,743,y+377*.8,78,58,50)
    if line=='like': cardat(im,ca,head=True)                         # its head comes to lie against his cheek
    im=im*(1-CM)+CT*CM; hit=(t-HIT) if line=='like' else 9; put(im,WF,232,1225-(9*abs(np.sin(28*hit))*np.exp(-9*hit) if hit>=0 else 0),215/WF.shape[0])
    if n=='like' and a<=t<a+LEN['like']+.1: bub("You know what I like about you?",350,200,(352,219))
    if n=='finish' and b<=t: bub("You let me finish a\u2014",350,200,(352,219))
    if n=='sentence' and .1<=t<.1+LEN['sentence']+.25: bub("...sentence.",350,200,(352,219))
    return im
# 7 ---- heavy keys: they pull his hand down, the coin jumps
def s7b(t):
    im=cv2.GaussianBlur(FR0,(0,0),7); l=lv('earned',t-.72); g=so(e(.78,1.22,t)); D_=float(np.interp(t,[.26,.34,.44,.56,.66,.76],[0,104,88,-16,8,0])); m=hd=0.; K7=K70*(1+.13*g); X7=540-222*K7; Y7=300-(K7-K70)*80+D_
    h=PM.shape[0]; yy=np.arange(h,dtype=np.float32); pts=np.array([0,335,560,640,h-1],np.float32); dst=pts+np.array([hd,hd,m,m,m*.3],np.float32); src=np.interp(yy,dst,pts).astype(np.float32); src[yy<dst[0]]=-10; sp=remap_(PM,src,None) if abs(m)>.5 else PM
    put(im,sp,X7,Y7,K7); mouth(im,X7+222*K7,Y7+(304+hd)*K7,62*K7,l); px_,py_=X7+118*K7,Y7+(597+m)*K7; j=e(.28,.66,t); coin(im,X7+151*K7-20*np.sin(np.pi*j),Y7+611*K7-240*np.sin(np.pi*j),27*K7*.9,(.55,.95,.35,.8)[int(t*15)%4] if 0<j<1 else .55)
    v=e(0,.26,t); y=py_-20-(900*(1-v*v)); x=118+(px_+52-118)*max(0,(v*v-.45)/.55); fl=t>=.26; c=(int(x+62),int(y-34)); cv2.ellipse(im,c,(36,25 if fl else 36),-14,0,360,(14,8,30),18,cv2.LINE_AA); cv2.ellipse(im,c,(36,25 if fl else 36),-14,0,360,(205,210,215),9,cv2.LINE_AA); put(im,KEY,x-KEY.shape[1]*.45,y-12-KEY.shape[0]*.45,.9,ang=-72 if fl else -20-200*v)
    if .72<=t<.72+LEN['earned']+.25: bub("I earned this.",122,206,(206,226))
    return im
# 10 ---- the camera comes closer, on pity and on the one left behind the rope
def zoom(im,k,cx,cy): return im if k<=1.0005 else cv2.warpAffine(np.float32(im),np.float32([[k,0,cx*(1-k)],[0,k,cy*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
_s5c=shot_5c
def shot_5c(t): return zoom(_s5c(t),1+.08*sm(e(.28,1.75,t)),540,860)
# 3 ---- Dad's faces at the rope: sure, puzzled, he understands, tired
def face8(d,L=(0,0),R=(0,0),lid=0):
    o=d.copy(); sk=np.median(o[300:312,425:440,:3].reshape(-1,3),0)
    for (x0,x1),(up,ang) in (((252,424),L),((440,612),R)):
        if not up and not ang: continue
        w=o[240:300,x0:x1].copy(); a=np.clip((np.abs(w[...,:3]-sk).sum(2)-26)/40,0,1); o[240:300,x0:x1,:3]=sk; t=np.zeros_like(o); t[240:300,x0:x1,:3]=w[...,:3]*a[...,None]; t[240:300,x0:x1,3]=a*255; M=cv2.getRotationMatrix2D(((x0+x1)/2,270),ang,1); M[1,2]-=up; f=cv2.warpAffine(t,M,(o.shape[1],o.shape[0]),flags=cv2.INTER_LINEAR).clip(0,255); k=f[...,3:]/255; o[...,:3]=o[...,:3]*(1-k)+f[...,:3]
    if lid:
        for x0,x1 in ((270,412),(448,594)): y=352 if lid==1 else 364; cv2.rectangle(o,(x0,316),(x1,y if lid==1 else 392),(*sk.tolist(),255),-1); cv2.line(o,(x0+10,y),(x1-10,y),(22,26,38,255),15,cv2.LINE_AA)
    return o
F8=dict(sure=DNSF,puzz0=face8(DNSF,(-3,0),(14,-5)),puzz=face8(DNSF,(-8,-4),(30,-12)),get0=face8(DNSF,(12,0),(18,-3)),get=face8(DNF,(24,0),(24,0)),sad0=face8(DNF,(12,5),(12,-5)),sad=face8(DNF,(4,10),(4,-10)),half=face8(DNF,(4,10),(4,-10),1),shut=face8(DNF,(4,10),(4,-10),2))
_s8a=s8a
def s8a(t):
    global DNSF,DNF
    b=.34+LEN['owner']+.28; z=b+LEN['rules']; n='sure'
    for T,k in ((b-.10,'puzz0'),(b-.02,'puzz'),(b+.62,'get0'),(b+.70,'get'),(z+.04,'sad0'),(z+.12,'sad'),(z+.34,'half'),(z+.40,'shut'),(z+.54,'half'),(z+.60,'sad')):
        if t>=T: n=k
    o=DNSF,DNF; DNSF=DNF=F8[n]
    try: im=_s8a(t)
    finally: DNSF,DNF=o
    return zoom(im,1+.42*sm(e(z+.25,z+.72,t)),250,720)
