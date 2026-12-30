import sys,cv2,numpy as np,cairo
from paths import R0 as S2,ASSETS,GREEN
sys.path[:0]=[S2+'runway/reusable/live-captions',S2+'episodes/inserts/word-of-mouth',S2+'ruby-tv/01-otto/film']
import rtvcap, wom_02_ruby as RB
_t=open(S2+'ruby-tv/01-otto/film/lips.py').read(); _d={}; exec(_t[_t.index("POSE = {"):_t.index("SND = dict")],_d); POSE=_d['POSE']
import types,math
_m=types.ModuleType('lips'); _m.__dict__.update(cairo=cairo,np=np,math=math); exec(_t[_t.index('LINE_, LIPC'):_t.index('def draw_otto')],_m.__dict__); sys.modules['lips']=_m      # the drawn mouth alone, without the film's imports
W,H=1080,1920; TOP=236; KID=1.25/.945; AT0=(-654/1.25*KID,1305/1.25*KID)
PL=cv2.resize(cv2.imread(S2+'episodes/inserts/word-of-mouth/wom_zoe/ruby_studio_plate.png'),(W,H),interpolation=cv2.INTER_AREA); DEB=cv2.imread(ASSETS+'ruby_live_bar.png')
_g={}
def green(c,n):
    if (c,n) not in _g:
        q=cv2.imread(f'{GREEN}/{n:03d}.png')
        if c[0]=='0': q=np.uint8(np.clip(q*np.float32([1.035,1.045,1.03]),0,255))
        q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC); q=cv2.addWeighted(q,1.35,cv2.GaussianBlur(q,(0,0),1.6),-.35,0); f=q.astype(np.int16); ex=f[...,1]-np.maximum(f[...,0],f[...,2])
        a=np.clip((66-cv2.GaussianBlur(ex.astype(np.float32),(0,0),1.9))/36.,0,1); q[...,1]=np.minimum(f[...,1],np.maximum(f[...,0],f[...,2])); m=np.uint8(a>.5); k,l,s,_=cv2.connectedComponentsWithStats(m); a[(l!=1+s[1:,4].argmax())&(m>0)]=0
        _g[c,n]=q,a[...,None]
    return _g[c,n]
g8=lambda x:np.float32(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)); BOX=(300,300,620,470)      # brows, eyes, nose: they carry the head
REF=RB.place(np.zeros((H,W,3),np.uint8),AT0,KID,'camera',None,False); _o={}
def off(c,n):
    if (c,n) not in _o:
        q,_=green(c,n); x0,y0,x1,y1=BOX; best=None; t=g8(REF)[y0:y1,x0:x1]; r=cv2.matchTemplate(g8(q)[y0-90:y1+90,x0-90:x1+90],t,cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r); _o[c,n]=(p[0]-90,p[1]-90,v)
    return _o[c,n]
_mi={}
def micat(c,n):
    if (c,n) not in _mi:
        q,_=green(c,n); t=g8(REF)[624:736,405:521]; r=cv2.matchTemplate(g8(q)[624-60:736+90,405-80:521+80],t,cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r); _mi[c,n]=(p[0]-80,p[1]-60); _o['mic',n]=(*_mi[c,n],v)
    return _mi[c,n]
def RAW(c,n,code=None,loud=1.,blink=False,own=False):
    q,a=green(c,n); q=q.copy()
    if not own:
        dx,dy,v=off(c,n); p=None
        if code is not None: p=list(POSE[code]); p[3]*=.8+.4*loud
        r=RB.place(np.zeros((H,W,3),np.uint8),AT0,KID,'camera',p,blink); M=np.float32([[1,0,dx],[0,1,dy]]); r=cv2.warpAffine(r,M,(W,H))
        sk=lambda z:np.median(z[470+dy:490+dy,345+dx:395+dx].reshape(-1,3),0); r=np.clip(r*(sk(q)/np.maximum(sk(r),1)),0,255)
        m=np.zeros((H,W),np.uint8); m[474+dy:634+dy,322+dx:604+dx]=255
        # only the face's own outline inside, and the microphone stays the clip's
        f=q.astype(np.int16); mx,my=micat(c,n); e=np.zeros((H,W),np.uint8); cv2.ellipse(e,(463+mx,678+my),(50,55),0,0,360,255,-1); m[e>0]=0
        m=cv2.GaussianBlur(cv2.erode(m,np.ones((9,9),np.uint8)),(9,9),0)[...,None]/255.; q=np.uint8(q*(1-m)+r*m)
        if blink:
            m=np.zeros((H,W),np.uint8); m[336+dy:444+dy,306+dx:634+dx]=255; m=cv2.GaussianBlur(m,(9,9),0)[...,None]/255.; q=np.uint8(q*(1-m)+r*m)
    return np.uint8(PL*(1-a)+q*a)
def ruby(*a,**k):
    o=RAW(*a,**k); o=np.vstack([DEB[:TOP],o[:H-TOP]])
    o[256:330,34:200]=DEB[256:330,34:200]; return o
# hand-aligned to the take (vo/hello.wav): (start s, mouth)
LIP=[(0,'C'),(.04,'E'),(.09,'L'),(.14,'O'),(.27,'U'),(.40,None),(.45,'L'),(.51,'I'),(.57,'S'),(.64,'I'),(.68,'S'),(.75,'C'),(.80,'U'),(.90,'C'),(.94,'M'),(1.0,'O'),(1.12,'R'),(1.17,'L'),(1.23,'I'),(1.28,'C'),(1.34,'R'),(1.40,'U'),(1.49,'M'),(1.54,'I'),(1.72,None)]
T0=.20; A='fe06abb5'; D='0fe90b87'
def arm(u):
    """finger up, the palm opens with "Hello!" and beats on GOOD and on RUBY: his clip d, the smeared pictures 125-127 left out"""
    k=int(u*24+1e-6); seq=[118,119,120,121,122,123,124]
    if k<len(seq): return D,seq[k]
    for b in (T0+.72,T0+1.32):
        q=int((u-b)*24+1e-6)
        if 0<=q<7: return D,(133,132,131,130,131,132,133)[q]
    k=128+k-len(seq); return D,(k if k<=169 else max(140,338-k))
def PRE(c,n,code,bl): return RAW(c,n,'' if code is None else code,1.,bl)
def frame(i):
    u=i/30.; c,n=arm(u); v=u-T0+1/30.; code=None
    for t,q in LIP:
        if v>=t: code=q
    if v<0: code=None
    bl=any(b<=u<b+.10 for b in (2.16,))
    o=ruby(c,n,'' if code is None else code,1.,bl)
    pass
    if T0-.04<=u<T0+.42: o=rtvcap.cap(o,'',"Hello!")
    elif T0+.42<=u<2.2: o=rtvcap.cap(o,'',"This is Good Morning, Ruby!")
    return o
if __name__=='__main__':
    ix=[0,4,7,9,11,13,15,18,21,24,27,29,31,34,38,44,47,52,64,73]
    r=[cv2.resize(frame(i),(270,480),interpolation=cv2.INTER_AREA) for i in ix]
    cv2.imwrite('r0.jpg',np.vstack([np.hstack(r[:7]),np.hstack(r[7:14]),np.hstack(r[14:]+[r[-1]*0])])); print({k:(v[0],v[1],round(v[2],2)) for k,v in _o.items()})
    cv2.imwrite('r1.jpg',np.hstack([frame(x)[236:1100] for x in (10,14,31,42,66)])[::2,::2])
