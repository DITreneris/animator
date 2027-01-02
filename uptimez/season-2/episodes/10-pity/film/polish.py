"""E10 polish (2 Jan, 10:53), all code"""
import cv2,numpy as np
e=lambda a,b,t:float(np.clip((t-a)/(b-a),0,1)); sm=lambda u:u*u*(3-2*u)
def warpn(im,s,M):
    p=s.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.warpAffine(p,np.float32(M)[:2],(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA); k=np.clip(f[...,3:],0,255)/255; im[:]=im*(1-k)+np.clip(f[...,:3],0,255)
# 7c: both eyes shut, nothing of the open eye left
def blink7c(im,k,top):
    sk=np.median(im[int(top+295*k):int(top+308*k),530:550].reshape(-1,3),0).tolist()
    for s in (-1,1):
        x=540+s*92*k; cv2.rectangle(im,(int(x-74*k),int(top+311*k)),(int(x+74*k),int(top+386*k)),sk,-1); cv2.line(im,(int(x-58*k),int(top+358*k)),(int(x+58*k),int(top+358*k)),(20,26,38),10,cv2.LINE_AA)
# 7a: the head of the other shots, the new keys on his finger
def halves(A):
    yy,xx=np.mgrid[:A.shape[0],:A.shape[1]]; f=(xx-527)**2+(yy-610)**2<=131**2; z=np.zeros(A.shape[:2],np.uint8); cv2.fillPoly(z,[np.int32([(432,690),(560,712),(478,1040),(404,1092),(346,1020),(326,930),(372,770)])],1); ring=yy<478; r2=(xx-594)**2+(yy-405)**2<=152**2
    fr=A.copy(); fr[~(f|(z>0)|ring|(r2&(yy<545)&(xx<600)))]=0; bk=A.copy(); g=(xx-674)**2+(yy-608)**2<=131**2; z=np.zeros(A.shape[:2],np.uint8); cv2.fillPoly(z,[np.int32([(600,700),(772,690),(886,980),(842,1070),(752,1036),(650,850)])],1); bk[~(g|(z>0))]=0; w=(f&g); return fr,bk
class Give:
    def __init__(s,KEYS2,DN,ALONE):
        b=KEYS2.copy(); hd=DN.copy(); z=np.zeros(hd.shape[:2],np.uint8); z[:428]=1; cv2.fillPoly(z,[np.int32([(150,420),(185,440),(230,522),(284,558),(395,600),(465,581),(526,587),(578,556),(678,455),(700,420)])],1); hd[z==0]=0; r=(hd[...,2]-hd[...,1]>48)&(hd[...,2]<150)&(np.mgrid[:hd.shape[0],:hd.shape[1]][0]>430); hd[cv2.dilate(r.astype(np.uint8),np.ones((3,3)))>0]=0; s.head=hd[:600]
        f=KEYS2.copy(); z=np.zeros(f.shape[:2],np.uint8); cv2.fillPoly(z,[2*np.int32([(252,470),(324,470),(322,560),(314,589),(298,597),(276,595),(262,577)])],1); f[z==0]=0; f[(f[...,:3].min(2)>150)&(np.ptp(f[...,:3],axis=2)<34)]=0; s.finger=f
        b[:2*384]=0; b[2*384:2*462,2*333:]=np.where(np.mgrid[:2*78,:b.shape[1]-666][0][...,None]<2*52,0,b[2*384:2*462,666:]); col=np.median(KEYS2[2*700:2*760,2*170:2*200,:3].reshape(-1,3),0).tolist()
        z=np.zeros(b.shape[:2],np.uint8); cv2.fillPoly(z,[2*np.int32([(214,598),(228,580),(250,566),(254,600),(300,606),(322,594),(322,522),(366,522),(366,880),(210,880)])],1); yy,xx=np.mgrid[:b.shape[0],:b.shape[1]]; dark=np.median(KEYS2[2*492:2*520,2*336:2*352,:3].reshape(-1,3),0); w=(np.clip((xx/2-292)/44,0,1)*np.clip((720-yy/2)/170,0,1))[...,None]
        m=cv2.GaussianBlur(z.astype(np.float32),(0,0),1.5)[...,None]; b[...,:3]=b[...,:3]*(1-m)+(np.float32(col)*(1-w)+np.float32(dark)*w)*m; b[z>0,3]=255; cv2.line(b,(2*368,2*520),(2*369,2*885),(14,10,18,255),17,cv2.LINE_AA); s.body=b; s.keys,s.back=halves(ALONE)
    def draw(s,im,dy,t):
        k=.73; M=[[k,0,-90],[0,k,655+dy]]; warpn(im,s.body,M); x,y=289*1.46-90,546*1.46+655+dy
        for q,lag in ((s.back,.07),(s.keys,0.)):                  # a pendulum on his finger: 20, 16, 10, 6 degrees; the back key comes a little later
            a=np.interp(t-lag,[0,.16,.34,.50,.64,.76,.86],[-20,0,16,0,-10,6,0]); c_,s_=.52*np.cos(np.deg2rad(a)),.52*np.sin(np.deg2rad(a)); warpn(im,q,[[c_,-s_,x-c_*594+s_*278],[s_,c_,y-s_*594-c_*278]])
        warpn(im,s.finger,M); K=1.168; warpn(im,s.head,[[K,0,538-423*K],[0,K,640+dy]])
# 5b: bubbles in the full glass, and she winks at a piece of paper
RB=np.random.RandomState(5); FZ=[(RB.uniform(560,735),RB.uniform(0,1),RB.uniform(.55,1.),RB.randint(4,9)) for _ in range(17)]
def party5b(im,t,lx=0):
    for x,p,v,r in FZ:
        u=(p+v*t)%1; y=1412-195*u; x_=x+4*np.sin(9*u+p*6)
        if 548<x_<745: cv2.circle(im,(int(x_*8),int(y*8)),int(r*8),(140,214,255),-1,cv2.LINE_AA,3); cv2.circle(im,(int((x_-r*.3)*8),int((y-r*.3)*8)),int(r*3),(225,246,255),-1,cv2.LINE_AA,3)
    if .42<=t<.76:
        ox=int(lx); oy=5
        sk=np.median(im[665+oy:690+oy,975+ox:1010+ox].reshape(-1,3),0).tolist(); cv2.ellipse(im,(980+ox,600+oy),(47,29),-8,0,360,sk,-1,cv2.LINE_AA); cv2.polylines(im,[np.int32([(934,604),(955,618),(982,621),(1006,608),(1036,578)])+np.int32((ox,oy))],False,(24,18,26),9,cv2.LINE_AA); cv2.line(im,(1012+ox,604+oy),(1030+ox,606+oy),(24,18,26),5,cv2.LINE_AA)
# 5c: the cup comes down through three drawings
class Down:
    def __init__(s,CUP2,SIP2):
        z=np.zeros(CUP2.shape[:2],np.uint8); cv2.fillPoly(z,[2*np.int32([(66,830),(68,780),(112,692),(196,645),(290,636),(348,664),(372,668),(392,658),(524,656),(532,690),(524,770),(504,808),(450,826),(398,808),(382,782),(350,772),(350,800),(334,832),(304,844),(304,862),(292,884),(280,888),(280,908),(264,932),(218,944),(202,958),(165,970),(118,952),(86,902)])],1); h=s.hand=CUP2.copy(); h[z==0]=0; B,G,R=h[...,0],h[...,1],h[...,2]; j=((R-G>45)&(R<160)&(B<75))|((R>150)&(G>110)&(B<120)&(R-B>90)); h[cv2.dilate(j.astype(np.uint8),np.ones((3,3)))>0]=0
        s.base=SIP2.copy(); s.base[:1290]=CUP2[:1290]; s.base[:1290]=np.where((z[:1290]>0)[...,None],SIP2[:1290],s.base[:1290])
    def draw(s,im,off,d):
        M=[[.775,0,-240],[0,.775,330+d]]; warpn(im,s.base,M); warpn(im,s.hand,[[.775,0,-240],[0,.775,330+d+off*1.55]])
# the queue's phones flash
def flash(im,x,y,a,r=230):
    h,w=im.shape[:2]; yy,xx=np.mgrid[:h,:w].astype(np.float32); dx,dy=xx-x,yy-y; q=np.exp(-(dx*dx+dy*dy)/(2*(r*.42)**2))*.75+np.exp(-(dx*dx+dy*dy)/(2*17.**2))*1.6+np.exp(-np.abs(dy)/5-np.abs(dx)/(r*.5))*.9+np.exp(-np.abs(dx)/5-np.abs(dy)/(r*.42))*.9
    im[:]=np.clip(im+q[...,None]*a*np.float32((255,246,232)),0,255)
# ---- 5c, the turn of the film (audit of 11:20): he sees his son, the cup stops in the air, pity, the cup goes down
def eyes5(q2,dx=None,brow=0.,lid=0):
    """q2: the coffee Dad at twice the size; dx: where the pupils look (None: as drawn, at the cardboard); brow: how far the inner ends rise; lid: 0 open, 1 half, 2 shut"""
    o=q2.copy(); sk=np.median(o[2*326:2*336,2*505:2*525,:3].reshape(-1,3),0).tolist(); ink=(22,26,38); S=16
    for c in (424,616):
        I=np.array([(c-51,364),(c+51,364),(c+46,384),(c+26,399),(c,404),(c-26,399),(c-46,384)],np.float32)
        if dx is not None:
            z=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(z,[np.int32(I*2*S)],255,cv2.LINE_AA,4); z=z[...,None]/255.; p=np.zeros_like(o[...,:3])+252; cv2.ellipse(p,(int((c+dx)*2),2*366),(2*25,2*28),0,0,360,ink,-1,cv2.LINE_AA); o[...,:3]=o[...,:3]*(1-z)+p*z
        if dx is not None: cv2.rectangle(o,(2*(c-54),2*350),(2*(c+54),2*365),(*ink,255),-1)
        if lid: y=380 if lid==1 else 392; cv2.rectangle(o,(2*(c-70),2*344),(2*(c+70),2*(y if lid==1 else 417)),(*sk,255),-1); cv2.line(o,(2*(c-58),2*y),(2*(c+58),2*y),(*ink,255),26 if lid==1 else 24,cv2.LINE_AA)
    if brow:
        for c,s in ((412,1),(612,-1)):
            x0,x1,y0,y1=2*(c-94),2*(c+94),2*262,2*322; w=o[y0:y1,x0:x1].copy(); d=np.abs(w[...,:3]-np.float32(sk)).sum(2)
            a=np.clip((d-26)/40,0,1)*255; w=np.dstack([w[...,:3],a]); o[y0:y1,x0:x1,:3]=sk; pv=(float(2*(c-s*82)),float(2*292)); M=cv2.getRotationMatrix2D(pv,s*9.*brow,1.); M[1,2]-=5*brow
            t=np.zeros_like(o); t[y0:y1,x0:x1]=w; t[...,:3]*=t[...,3:]/255; f=cv2.warpAffine(t,M,(o.shape[1],o.shape[0])); k=f[...,3:]/255; o[...,:3]=o[...,:3]*(1-k)+np.clip(f[...,:3],0,255)
    return o
class Turn:
    def __init__(s,CUP2,SIP2,HANDCUP):
        b=Down(CUP2,SIP2).base; red=np.median(CUP2[2*1010:2*1030,2*270:2*290,:3].reshape(-1,3),0).tolist()
        cv2.fillPoly(b,[2*np.int32([(128,640),(342,640),(350,690),(336,812),(292,836),(128,836)])],(*red,255)); b[2*646:,2*372:]=SIP2[2*646:,2*372:]; dk=np.median(SIP2[2*870:2*890,2*385:2*405,:3].reshape(-1,3),0).tolist(); cv2.fillPoly(b,[2*np.int32([(336,634),(392,634),(392,716),(350,716)])],(*dk,255)); s.b=b; s.h=HANDCUP; s.c={}
    def head(s,*k):
        if k not in s.c:
            if len(s.c)>1: s.c.pop(next(iter(s.c)))               # each head is 130 MB
            s.c[k]=eyes5(s.b,*k)
        return s.c[k]
    def draw(s,im,t):
        """0 sip, .32 his eyes go to the door, the cup stops; .85 the brows; 1.15 a slow blink; 1.40 the shoulders; 1.60 the cup goes down"""
        d=6*sm(e(.30,.45,t))+24*sm(e(1.38,1.72,t)); up=sm(e(.34,.54,t)); dn=sm(e(1.58,1.90,t)); off=-266+166*up+66*dn; x=538-50*up-18*dn
        dx=None if t<.33 else (-10 if t<.40 else 3); br=round(sm(e(.84,1.08,t))*4)/4*1.; lid=1 if 1.14<=t<1.21 or 1.34<=t<1.41 else (2 if 1.21<=t<1.34 else 0)
        warpn(im,s.head(dx,br,lid),[[.775,0,-240],[0,.775,330+d]]); k=.58; warpn(im,s.h,[[k,0,x-k*2110],[0,k,1600+d+off-k*880+(5*np.exp(-16*(t-1.9))*np.cos(30*(t-1.9)) if t>1.9 else 0)]])
# 5b: the chips stand clear of the glass
def nochips(im):
    m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(660,1388),(790,1388),(800,1540),(655,1540)])],1); src=im[1388:1566,524:664].copy(); a=np.zeros((178,170),np.float32); a[10:-10,12:-12]=1; a=cv2.GaussianBlur(a,(0,0),5)[...,None]; big=np.hstack([src,src[:,::-1]])[:,:170]; im[1388:1566,644:814]=im[1388:1566,644:814]*(1-a)+big*a
