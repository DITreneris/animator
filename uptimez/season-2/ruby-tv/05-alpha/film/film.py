"""Ruby TV: How to Raise an Alpha, rough cut v1 (26 Dec). Finished pictures only.   python3 film.py A|B [stills t ...]"""
import sys,os,json,math,subprocess,re,cv2,numpy as np,cairo,soundfile as sf,scipy.signal as sg
from concurrent.futures import ProcessPoolExecutor
W0=os.path.dirname(os.path.abspath(__file__))+"/"; sys.path[:0]=[W0,W0+"stub"]+[W0+"../../../runway/reusable/"+d for d in("mom-don","don-faces-on-paint","live-captions")]; OUTD=os.environ.get("ALPHA_OUT","/tmp/alpha")+"/"; os.makedirs(OUTD+"stills",exist_ok=True)
exec(open(W0+"board.py").read())
import types                                                 # Ruby's drawn mouths; the rest of that film's modules are not needed
LP=types.ModuleType("lips"); _l=open(S2+"ruby-tv/01-otto/film/lips.py").read().replace("from moves import *","").replace("TIMES = json.load(open(VOX + 'times.json')); ",""); LP.__dict__.update(json=json,math=math,np=np,cv2=cv2,sf=sf); exec(_l,LP.__dict__); sys.modules["lips"]=LP
END=sys.argv[1] if len(sys.argv)>1 else "A"; FPS=30; VX=W0+"voices/"; TK=json.load(open(VX+"takes.json"))
ss=lambda x:(lambda x:x*x*(3-2*x))(min(1.,max(0.,x)))
# ------------------------------------------------ time
S=dict(scrub=0.,mom0=.95,intro=1.8,ask=3.45,r1=4.85,r1b=6.85,r2=8.05,r2b=9.75,r3=10.95,r3b=12.45,need=14.2,glare=15.38,no=15.85,end=17.6)
SAY=dict(r1=1.9,r2=3.6,m1=4.98,m2=8.15,m3=11.05,r3=14.3,m4=16.)
S["end"]=17.5
# v5: a shorter way in, the middle as it was, no dead air at the end
_o=dict(S); S={k:round(v-.65,3) for k,v in S.items()}; S.update(scrub=0.,mom0=.85,intro=1.55,ask=3.05); SAY={k:round(v-.65,3) for k,v in SAY.items()}; SAY.update(r1=1.62,r2=3.12)
if END=="A": SAY["m5"]=S["end"]+.32; SAY["m6"]=S["end"]+1.70; S["lick"]=S["end"]+2.86; S["reach"]=S["end"]+3.24; TOTAL=614/30
else: SAY["d1"]=17.65; SAY["m6"]=18.45; S["lick"]=19.75; TOTAL=20.6
ORDER=sorted(S.items(),key=lambda q:q[1])
# ------------------------------------------------ lips: sounds spread over the voiced part, 12 drawings a second
from kokoro_onnx.tokenizer import Tokenizer
_tok=Tokenizer(); VOW=set("aæɐɑʌəɛeɪiɜɚoɔuʊAIWOY"); BIG=dict(A="A",I="I",W="A",O="O",Y="O",Q="O")
def seq(k):
    a,sr=sf.read(VX+k+".wav"); h=sr//100; e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]); v=np.nonzero(e>e.max()*.08)[0]; p,q=v[0]/100,v[-1]/100; ph=[]
    for c in _tok.phonemize(TK[k]["text"],"en-gb" if k[0]=="m" else "en-us"):
        if c=="ː" and ph: ph[-1][1]+=1; continue
        g=LP.SND.get(c) or BIG.get(c)
        if g: ph.append([g,2.2 if c in VOW else 1.])
    tot=sum(w for _,w in ph); o=[]; acc=0
    for g,w in ph: o.append((p+(q-p)*acc/tot-.05,g)); acc+=w
    return o,q+.04
SEQ={k:seq(k) for k in SAY}
def sound(k,t):
    u=t-SAY[k]
    if k not in SAY or u<0 or u>SEQ[k][1]: return None
    u=math.floor(u*12)/12+.04; g=None
    for a,c in SEQ[k][0]:
        if a<=u: g=c
    return g
MM=dict(A=79,Æ=79,E=68,I=68,O=76,U=77,R=77,S=68,J=77,L=68,C=68,F=71,M=65)
def mouth(k,t,rest): g=sound(k,t) if k in SAY else None; return MM[g] if g else rest
# ------------------------------------------------ clips
def violet(im,y1,x1=1080):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); m=(((h[...,0]<9)|(h[...,0]>174))&(h[...,1]>95)&(h[...,2]>70)).astype(np.uint8); m[y1:]=0; m[:,x1:]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,s_,_=cv2.connectedComponentsWithStats(m)
    if n<2: return im
    m=(l==1+s_[1:,4].argmax()).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8))
    q=h.copy(); q[...,0]=138; q[...,1]=np.clip(h[...,1]*.72,0,255); q[...,2]=np.clip(h[...,2]*.86,0,255); q=cv2.cvtColor(q,cv2.COLOR_HSV2BGR)
    w=((((h[...,0]<9)|(h[...,0]>174))&(h[...,1]>95)).astype(np.uint8)&m).astype(np.float32); w=cv2.GaussianBlur(w,(3,3),0)[...,None]; return (im*(1-w)+q*w).astype(np.uint8)
_wall=np.full((H,W,3),(193,219,231),np.uint8); _wall[1440:]=(127, 160, 182); F=lambda i:_wall                 # the season 1 clips are gone; only their wall and floor colours stay
O_=[violet(F(i),1060) for i in range(0,18,2)]; O4=[violet(F(i),660) for i in range(46,63,2)]; O5=[violet(F(i),1300) for i in range(64,92,2)]; LK=[F(i) for i in range(19,45)]
Z_=[cv2.imread(W0+"clip/z%02d.webp"%min(i,19)) for i in range(24)]; ZK=Z_[0].shape[1]/1080.
SMALL=(SX,SY,SW,SH); BIG_=(12,253,1056,1655)
def rect(u): return tuple(int(round(a+(b-a)*u)) for a,b in zip(SMALL,BIG_))
def tv(im,pic,crop,u=0.,k=1.):
    """crop: (cx,cy,w) in 1080 units; the height follows the screen's shape."""
    x,y,w,h=rect(u); cx,cy,cw=crop; s=w/(cw*k); M_=np.float32([[s,0,w/2-cx*k*s],[0,s,h/2-cy*k*s]]); im=im.copy(); im[y:y+h,x:x+w]=cv2.warpAffine(pic,M_,(w,h),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    def f(c):
        for lw,col in ((24,INK),(14,GOLD)): c.rectangle(x-3,y-3,w+6,h+6); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    return ink(im,f)
mix=lambda a,b,u: tuple(p+(q-p)*u for p,q in zip(a,b))
def step(L,t,d): return L[min(len(L)-1,max(0,int(t/d)))]
def pong(L,t,d): n=len(L); i=int(t/d)%(2*n-2); return L[i if i<n else 2*n-2-i]
st=studio(); _m={}
spring=lambda t,hz=2.6,d=6.: math.exp(-d*t)*math.sin(2*math.pi*hz*t) if t>=0 else 0.
def momf(im,pose,b,e,m,cx,cy,size,dy=0.,sq=0.):
    k=(pose,b,e,m,size)
    if k not in _m:
        r=mom(pose,b,e,m); fx,fy,s=headbox(pose); z=size/s; r=cv2.resize(r,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC); _m[k]=(r,fx*z,fy*z)
        if len(_m)>40: _m.pop(next(iter(_m)))
    r,fx,fy=_m[k]; M_=np.float32([[1+sq*.5,0,cx-fx*(1+sq*.5)],[0,1-sq,cy+dy-fy*(1-sq)]]); q=cv2.warpAffine(r,M_,(W,H),flags=cv2.INTER_LINEAR); a=cv2.merge([q[...,3]]*3); return cv2.add(cv2.multiply(q[...,:3],a,scale=1/255),cv2.multiply(im,255-a,scale=1/255))
def bl(t,*at): return any(0<=t-a<.13 for a in at)
def rb(im,t,k,at,key,**kw):
    g=sound(key,t); p=LP.POSE[g] if g else None; return R.frame(t,im,k=k,at=at,target=(1700,1300),talk=99,hold=1,lips=(lambda _:p) if p is not None else None,**kw)[...,:3]
def tags(im,t):
    def f(c):
        for i,(s,col) in enumerate((("EX-CEO",(.24,.34,.55)),("DECEASED",(.78,.10,.16)),("RISEN",(.86,.62,.12)),("LADIES' MAN",(.75,.20,.42)))):
            u=(t-.05-i*.27)/.12
            if u<=0: continue
            z=1+.35*(1-ss(u)); y=326+i*110+47; c.save(); c.translate(790,y); c.scale(z,z); c.rectangle(-200,-47,400,94); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); text(c,s,0,20,58); c.restore()
    return ink(im,f)
import rtvcap                                                              # the host has no name on her lines, a guest has (as in the approved films)
CAP=[("r1",None,"You raised an alpha male."),("r2",None,"What's your secret?"),("m1","MOM","Never touch an alpha."),("m2","MOM","Let him get dirty."),("m3","MOM","Let him breathe."),("r3",None,"Does he still need you?"),("m4","MOM","Of course not."),("m5","MOM","Young man."),("m6","MOM","Hold still.")]
CAPX={"m1":-14}                                                           # clear of the apps' buttons, as film 2 does with its suitcase
def eek(im,t):
    if not 0<=t<1.1: return im
    z=1+.3*(1-ss(t/.1)); return ink(im,lambda c:(c.save(),c.translate(845,420),c.rotate(.1),c.scale(z,z),text(c,"eek!",0,0,110,(1,.86,.25),16),c.restore()))

SET={i:cv2.imread(W0+"set/%02d.webp"%i) for i in (1,4,6,7,11,15)}; Q=1.4                                   # Tomas's Gemini takes, 1512x2688
PLATE=cv2.imread(W0+"set/plate.webp")
_a,_b,_x,_y=M.POSES["heart"][1]; _hw=mom("heart",18,18,20).shape[1]/2; _k=.45*Q
T4=np.float32([[_a*_k,_b*_k,(842-_hw*.45)*Q+_x*_k],[-_b*_k,_a*_k,(1128-1690*.45)*Q+_y*_k]])                  # library cell -> take 4 (his head is our work frame's)
G=lambda o,*p:[(o+x*600/420,700+y*600/420) for x,y in p]
MARK={4:G(900,(108,170),(275,163)),11:G(900,(97,165),(263,167)),1:G(900,(107,202),(261,218)),6:G(780,(142,201),(311,193)),7:G(780,(35,232),(191,213))}
def turn_to(n):
    (ax,ay),(bx,by)=MARK[4]; (cx,cy),(dx,dy)=MARK[n]; z=complex(dx-cx,dy-cy)/complex(bx-ax,by-ay); A=np.array([[z.real,-z.imag],[z.imag,z.real]]); t=np.array([cx,cy])-A@np.array([ax,ay]); return np.float32(np.hstack([A@T4[:,:2],(A@T4[:,2]+t)[:,None]]))
LF=M.LIB+"/faces/"; _lay={}
def layer(n,k):
    if (n,k) not in _lay: _lay[n,k]=cv2.imread(LF+"layers/M%03d_%s.png"%(n,k),-1)
    return _lay[n,k]
ZONE=[(152,272),(260,258),(384,254),(510,258),(616,272),(612,368),(582,368),(582,492),(636,500),(622,580),(590,640),(540,672),(230,672),(180,640),(146,580),(134,500),(188,492),(188,368),(156,368)]
_f={}
def blot(im):
    """take 1: paint the drawn mouth's two corners over with the skin next to them"""
    im=im.copy(); T=turn_to(1); g=im[...,:3].max(2); h,w=g.shape
    m=np.zeros((h,w),np.uint8); q=np.zeros((768,768),np.uint8)
    for x0,x1 in((255,338),(432,540)): cv2.rectangle(q,(x0,505),(x1,600),255,-1)
    q=cv2.warpAffine(q,T,(w,h)); n,l,st,_=cv2.connectedComponentsWithStats(((g<190)).astype(np.uint8),8)
    for i in range(1,n):
        c=l==i
        if st[i,4]<4000 and (q[c]>0).any(): m[c]=255
    print("blot",int((m>0).sum())); return np.dstack([cv2.inpaint(im[...,:3].astype(np.uint8),cv2.dilate(m,np.ones((13,13),np.uint8)),7,cv2.INPAINT_TELEA)]+([im[...,3]] if im.shape[2]==4 else [])).astype(im.dtype)
def face(n,m,b=None,e=None):
    """take n with a library mouth, or the whole library face when brows and eyes are given."""
    if (n,m,b,e) in _f: return _f[n,m,b,e]
    im=SET[n].copy(); im=blot(im) if n==1 else im; T=turn_to(n); h,w=im.shape[:2]; X=lambda p:(T@np.float32([p[0],p[1],1]))
    ys=[X((384+dx,520)) for dx in (-30,30)] if n==1 else [X((384+dx,520)) for dx in (-70,70)]; sk=np.median(np.concatenate([im[int(y)-7:int(y)+7,int(x)-7:int(x)+7,:3].reshape(-1,3) for x,y in ys]),0); parts=[(m,"mouth")]
    if b:
        hd=cv2.imread(LF+"mom_head_blank.png",-1).astype(np.float32); near=np.clip((45-np.abs(hd[...,:3]-np.array([155,189,246],np.float32)).max(2))/20,0,1)[...,None]; hd[...,:3]+=(sk-np.array([155,189,246]))*near; z=np.zeros((768,768),np.uint8); cv2.fillPoly(z,[np.int32(ZONE)],255); z=cv2.GaussianBlur(z,(5,5),0); parts=[(b,"brows"),(e,"eyes")]+parts
    else: hd=np.zeros((768,768,4),np.float32); hd[...,:3]=sk; z=np.zeros((768,768),np.uint8); (cv2.ellipse(z,(384,592),(112,56),0,0,360,255,-1) if n in(6,7) else (cv2.ellipse(z,(404,602),(150,74),0,0,360,255,-1),cv2.circle(z,(484,540),36,255,-1),cv2.circle(z,(296,560),30,255,-1))); z=cv2.GaussianBlur(z,(15,15),0)
    p=hd[...,:3].copy()
    for q,k in parts: a=layer(q,k).astype(np.float32); al=a[...,3:]/255; p=p*(1-al)+a[...,:3]*al
    pw=cv2.warpAffine(p,T,(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); zw=cv2.warpAffine(z,T,(w,h))[...,None]/255.; _f[n,m,b,e]=(im*(1-zw)+pw*zw).clip(0,255).astype(np.uint8); return _f[n,m,b,e]
RM={"A":1,"Æ":1,"E":1,"I":4,"O":15,"U":15,"R":15,"S":4,"J":15,"L":1,"C":4,"F":4,"M":4}; BOX=(296,1000,436,1100)
def ruby_says(im,key,t):
    """her own drawn mouths: take 1 open, take 15 round; she sits on the same pixels in all of them"""
    g=sound(key,t); n=RM.get(g,4)
    if n==4: return im
    x0,y0,x1,y1=BOX; im=im.copy(); w=np.zeros((y1-y0,x1-x0),np.float32); w[8:-8,8:-8]=1; w=cv2.GaussianBlur(w,(13,13),0)[...,None]; im[y0:y1,x0:x1]=(im[y0:y1,x0:x1]*(1-w)+SET[n][y0:y1,x0:x1]*w).astype(np.uint8); return im
def lens(im,z,cx,cy,px,py,dy=0.):
    """the studio through a camera: the point (cx,cy) of the 1080 picture lands on (px,py), z times as big; the show's band on top."""
    k=z/Q; o=cv2.warpAffine(im,np.float32([[k,0,px-cx*z],[0,k,py-cy*z+dy]]),(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); o[:241]=HEAD; return o
def nod(im,t,cx,cy,amp):
    """one small dip of the head and shoulders on a word; the room stands still"""
    v=amp*spring(t)*Q
    if abs(v)<.4: return im
    x0,x1,y0,y1=int((cx-230)*Q),int(min(1080,cx+230)*Q),int((cy-230)*Q),int((cy+330)*Q); yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); w=np.exp(-((xx/Q-cx)/125)**4-((yy/Q-cy)/170)**4); im=im.copy(); im[y0:y1,x0:x1]=cv2.remap(im,xx,yy-v*w,cv2.INTER_LINEAR); return im
import gags2 as g2                                                        # the gags' acting: wind up, jump, pass the pose, settle
CLEAR=g2.P; _al={}
def alpha(n,who):
    if (n,who) not in _al: q=g2.layers(n); _al[n,who]=cv2.merge([q[who][g2.Y0:g2.Y1,:,3]]*3)
    return _al[n,who]
def accent(key,t,amp): return amp*Q*spring(t-SAY[key]) if key in SAY and t>=SAY[key] else 0.
SEQM=[(0,4,0,0),(S["r1"],4,1,.45),(S["r2"],1,-1,.7),(S["r3"],11,-1,.8),(S["need"],4,0,0),(S["glare"],6,1,.9),(S["no"],7,-1,1.3)]
SEQR=[(0,4,0,0),(S["intro"],4,1,.5),(S["ask"],4,0,0),(S["need"],4,1,.4),(S["glare"]+.13,6,-1,1.),(S["no"]+.12,7,-1,1.)]
def pair(t,mom_im=None,ruby_im=None):
    """the empty studio with each of them on her own clock; mom_im, ruby_im: (take) -> picture with the mouth of this moment"""
    o=CLEAR.copy()
    for who,sq_,fn in(("M",SEQM,mom_im),("R",SEQR,ruby_im)):
        n,le,sq,q,d=g2.acting(sq_,t); im=(fn(n) if fn else SET[n])[g2.Y0:g2.Y1]; a=alpha(n,who)
        sq+=sum(accent(k,t,v) for k,v in((("m1",7),("m2",7),("m3",7),("m4",8)) if who=="M" else (("r1",6),("r2",5),("r3",5))))
        l=np.zeros((2688,1512,4),np.uint8); l[g2.Y0:g2.Y1,:,:3]=cv2.multiply(im,a,scale=1/255); l[g2.Y0:g2.Y1,:,3]=a[...,0]; g2.over(o,g2.bend(l,le,sq),0,g2.Y0)
    return o
MU=lambda im,dy=0.: lens(im,1.55,842,690,540,1104,dy)   # her chin stays over the caption
TWO=lambda im: lens(im,1.,540,690,540,1040)
LV=(400,896)
def rubbed(pic,t,y0=690):
    """her thumb moves the whole head, and the curl swings after it"""
    ph=2*math.pi*2.1*t; dx=11*math.sin(ph); yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32); u=np.clip((y0-yy)/200,0,1.2)*np.clip((330-np.abs(xx-540))/80,0,1)
    return cv2.remap(pic,xx-dx-34*math.sin(ph-1.1)*u**1.3,yy-3*abs(math.cos(ph)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def purple(pic,b):
    """no air: his face goes red from the collar up, then he shudders"""
    v=ss((b-.75)/.6)
    if v<=0: return pic
    k=ZK; h,w=pic.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); f=pic.astype(np.float32); skin=((f[...,2]>205)&(f[...,2]-f[...,0]>45)&(f[...,1]>120)&(f[...,0]>120)&(f[...,1]<225)).astype(np.float32)
    m=skin*(((xx/k-485)/150)**2+((yy/k-385)/165)**2<1)*np.clip((v*1.35*330-(560-yy/k))/60,0,1); m=cv2.GaussianBlur(m,(3,3),0)[...,None]*.62
    o=(f*(1-m)+f*np.float32([.52,.42,.93])*m).astype(np.uint8); j=3.2*k*ss((b-1.15)/.2)*math.sin(b*2*math.pi*11); return cv2.warpAffine(o,np.float32([[1,0,j],[0,1,0]]),(w,h),borderMode=cv2.BORDER_REPLICATE)
# ---- the ending: Don turns up, she sees him, wets her thumb and goes for the bump: the first frame
def lay(o,l,z,x,y,rot=0.):
    """layer l: its point (0,0) of the 1080 picture lands on (x,y), z times as big"""
    a=l[...,3:].astype(np.uint16); p=np.dstack([(l[...,:3]*a//255).astype(np.uint8),l[...,3]]); M_=np.float32([[z,0,x],[0,z,y]])
    q=cv2.warpAffine(p,M_,(W,H),flags=cv2.INTER_CUBIC if z>1 else cv2.INTER_AREA); return cv2.add(cv2.multiply(o,cv2.merge([255-q[...,3]]*3),scale=1/255),q[...,:3])
_e={}
def once(k,f):
    if k not in _e: _e[k]=f()
    return _e[k]
def back():
    b=cv2.warpAffine(CLEAR,np.float32([[1.45,0,540-1000*1.45],[0,1.45,880-990*1.45]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); b=cv2.GaussianBlur(b,(0,0),7); b[:241]=HEAD; return b
import g48; KG=g48.GW/1080.
def curl(l,ph,amp=30):
    """his curl swings after the rubbing thumb"""
    y,x=np.mgrid[290:440,200:460].astype(np.float32); u=np.clip((432-y)/140,0,1.1); o=l.copy(); o[290:440,200:460]=cv2.remap(l,x-amp*math.sin(ph-1.1)*u**1.4,y,cv2.INTER_LINEAR); return o
def flat(l,dx=0.):
    """the archive: the figures on the season 1 office wall, not in Ruby's studio"""
    bg=once("wall",lambda:cv2.resize(np.vstack([np.full((1690,8,3),F(46)[60,60],np.uint8),np.full((10,8,3),(24,28,38),np.uint8),np.full((348,8,3),F(46)[1890,5],np.uint8)]),(g48.GW,g48.GH),interpolation=cv2.INTER_NEAREST)); a=l[...,3:].astype(np.uint16); p=np.dstack([(l[...,:3]*a//255).astype(np.uint8),l[...,3]])
    if dx: p=cv2.warpAffine(p,np.float32([[1,0,dx],[0,1,0]]),(g48.GW,g48.GH),borderMode=cv2.BORDER_REPLICATE)
    return cv2.add(cv2.multiply(bg,cv2.merge([255-p[...,3]]*3),scale=1/255),p[...,:3])
def curlup(l,k):
    """his curl shoots up"""
    if abs(k-1)<.02: return l
    y,x=np.mgrid[150:436,200:460].astype(np.float32); o=l.copy(); o[150:436,200:460]=cv2.remap(l,x,434-(434-y)/k,cv2.INTER_LINEAR); return o
def eyes_up(o,dx):
    """her painted eyes from the thumb picture: up and to the left, at him"""
    b=once("eyes",lambda:cv2.resize(B48()[...,:3],(W,H),interpolation=cv2.INTER_AREA)); x0,y0,x1,y1=652,806,940,920; m=once("eyem",lambda:cv2.GaussianBlur(cv2.rectangle(np.zeros((y1-y0,x1-x0),np.float32),(9,9),(x1-x0-10,y1-y0-10),1,-1),(0,0),2.5)[...,None])
    i=int(round(dx)); q=o[y0:y1,x0+i:x1+i]; q[:]=(q*(1-m)+b[y0:y1,x0:x1]*m).astype(np.uint8); return o
import dface as DF
HD=dict(seed=(200,745),box=(50,420,560,885),ylim=548); DY={37:20,119:16,34:22,99:10,115:10}
def at(L,t):
    """L: [(time, face)] -> the face now and 1 in its first two frames (it comes a little too big)"""
    q=[x for x in L if t>=x[0]-1e-4]; return (q[-1][1],int(t-q[-1][0]<.06)) if q else (None,0)
def df(key,im,fp,**k):
    """Don's head in Tomas's pictures a, b, d, rub with a library face"""
    no,p=fp
    if no is None: return im
    return once(("df",key,no,p),lambda:DF.put(key,im,no,291,655+DY.get(no,0),432*(1+.06*p),**{**HD,**k}))
def tvdon(t):
    """the interview: a face for every title"""
    no,p=at([(S["intro"]+.05+.27*i,f) for i,f in enumerate((75,119,98,87))]+[(S["ask"]+.12,None)],t)
    return DON if no is None else once(("tv",no,p),lambda:DF.put("t",DON,no,604,735+(6 if no==119 else 0),246*(1+.06*p),sx=.95,seed=(600,660),box=(505,595,775,870),ylim=655))
def zipped(t):
    """zipped up to the nose: only the eyes are left to act"""
    no,p=at([(S["need"]+.18,52),(S["glare"]+.05,93),(S["no"]+.35,42)],t); K=ZK
    J=lambda *q:tuple(int(round(v*K)) for v in q)
    return Z_[23] if no is None else once(("z",no,p),lambda:DF.put("z",Z_[23],no,485*K,411*K,212*K*(1+.05*p),seed=J(485,335),box=J(370,300,600,540),ylim=355*K,rects=[J(405,370,565,441),J(405,437,421,464),J(549,437,566,464)]))
RUB=lambda t:at([(0,None),(.5,38),(1.05,60),(S["r1"]+.95,None),(S["r1"]+1.45,38),(S["r1b"]+.05,60),(S["r1b"]+.62,41),(S["reach"],None)],t)
RF=15.; PH=lambda t:2*math.pi*(t*RF/8)
def rubL(t,tf=None): i=int(t*RF+1e-4)%8; return curl(df(("rub",i),once(("rub",i),lambda:g48.fig("rub_0%d.png"%(i+1))),RUB(t if tf is None else tf)),PH(t))
def rubP(t): return flat(rubL(t),9*math.sin(PH(t)))
A_=lambda:once("A",lambda:g48.fig("a.jpg")); B48=lambda:once("B",lambda:g48.fig("b.jpg"))
ENDF=lambda t:at([(S["end"],96),(SAY["m5"]+.10,37),(SAY["m5"]+.62,72),(SAY["m6"]+.06,116),(S["lick"]-.27,114),(S["lick"]+.06,119)],t)
def licked(t):
    """picture b: the thumb and the tongue go up and down"""
    l=df("b",B48(),ENDF(t)) if t>=S["lick"]-.001 else B48(); y,x=np.mgrid[960:1260,660:1000].astype(np.float32); w=np.exp(-((x-822)/85)**4-((y-1095)/85)**4); o=l.copy(); o[960:1260,660:1000]=cv2.remap(l,x,y-9*math.sin(2*math.pi*3.2*t)*w,cv2.INTER_LINEAR); return o
def shirt(t):
    """picture d: the napkin goes back and forth over the stain, his whole body gives a little"""
    arm,base=once("D",lambda:g48.scrub(g48.fig("d.png"),A_())); ph=2*math.pi*2.3*t; y,x=np.mgrid[1080:1420,200:830].astype(np.float32); w=np.clip((770-x)/320,0,1); w=w*w*(3-2*w)
    m=arm[1080:1420,200:830]*0; m[:]=cv2.remap(arm,x-30*math.sin(ph)*w,y-15*math.sin(ph*2)*w,cv2.INTER_LINEAR); o=df("d",base,at([(S["r2b"]+.42,34),(S["r2b"]+.82,117)],t),blush=True).copy(); q=o[1080:1420,200:830]; a=m[...,3:]/255.; q[...,:3]=q[...,:3]*(1-a)+m[...,:3]*a; q[...,3]=np.maximum(q[...,3],m[...,3]); return flat(o)
import lickb; a_=lambda t:t-S["r1"]
def ending(name,d,t):
    o=once("st",lambda:cv2.resize(g48.ST,(W,H),interpolation=cv2.INTER_AREA)).copy(); Z=1/KG
    if name=="end":
        k=ss(d/.16); y=1100*(1-k)-46*spring(d-.1,2.6,7); f1=t-SAY["m5"]-.10; f2=t-SAY["m6"]-.06; j=lambda q,a:-a*math.sin(math.pi*min(1,q/.17)) if 0<=q<.17 else 0.
        y+=78*(1-ss(f1/.09))+j(f1-.05,16)+j(f2,14)-9*spring(f1-.2,3.4,8); hx=-24*ss(f1/.1)+7*spring(f1-.1,4.,7)-12*ss(f2/.1)
        up=1+.30*(ss(f1/.06)*(1-ss((f1-.16)/.22)))+.22*(ss(f2/.06)*(1-ss((f2-.14)/.2)))-.12*spring(f1-.3,3.,6)*(f1>.3)
        o=lay(o,curlup(df("don",once("don",lambda:g48.don(A_())),ENDF(t)),up),Z,hx,y)
        if y<0: e0=H+int(y)-4; x0_=int(85+hx); x0_=max(0,x0_); o[e0:,x0_:x0_+400]=o[e0-2:e0-1,x0_:x0_+400]                    # his trousers go on below the picture when he overshoots
        tl=spring(d-.38)
        look=2 if d>.3 else 39; br=39 if d>.46 else 1; e=11 if bl(d,1.58) else look
        mx=-10*abs(tl)-9*ss((t-SAY["m5"]+.05)/.12)
        o=momf(o,"crossed",br,e,mouth("m6" if t>=SAY["m6"]-.05 else "m5",t,65),792+mx,860,.74,dy=0,sq=.022*tl)
        if d>.42 and e!=11 and abs(tl)<.25: o=eyes_up(o,mx)
    elif name=="reach": o=lay(o,rubL(t-TOTAL,t),Z,0,0)
    if name=="lick":
        b=once("st2",lambda:cv2.warpAffine(once("st",lambda:0),np.float32([[1.18,0,540-560*1.18],[0,1.18,250-250*1.18]]),(W,H),flags=cv2.INTER_CUBIC)).copy(); o=lay(b,licked(t),Z*1.18,540-560*1.18,250-250*1.18)
    o[:241]=HEAD; return live(o,890,270)
def rule(t,t0,t1,key,n,be,pics,small,big,rest):
    u=ss((t-t1)/.17); a=SAY[key]; pic,k=pics(t-t0,t-t1)
    im=MU(pair(t,lambda k:face(n,mouth(key,t,rest),be[0],11 if bl(t,t0+.9) else be[1]) if k==n else SET[k]),0)
    return tv(live(im) if u<.05 else im,pic,mix(small,big(t-t1) if callable(big) else big,u),u,k)
def frame(t):
    name,t0=[q for q in ORDER if q[1]<=t+1e-6][-1]; d=t-t0
    if name=="scrub": im=once("wall1",lambda:np.zeros((H,W,3),np.uint8)); im=cv2.warpAffine(rubP(t),np.float32([[W/590/KG,0,W/2-300*W/590],[0,W/590/KG,H/2-625*W/590]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    elif name=="mom0":
        u=1-ss(d/.32); pic=rubP(t); im=MU(pair(t),700*u); im=tv(live(im),pic,(300,572,590),0,KG) if u<=0 else im
        x,y,w,h=[int(a+(b-a)*u) for a,b in zip(SMALL,(0,0,W,H))]
        if u>0: s=w/590/KG; im[y:y+h,x:x+w]=cv2.warpAffine(pic,np.float32([[s,0,w/2-300*KG*s],[0,s,h/2-(572+53*u)*KG*s]]),(w,h),flags=cv2.INTER_AREA)
    elif name=="intro": im=lens(pair(t,None,lambda k:ruby_says(SET[k],"r1",t)),1.62,285,690,500,1130); im=live(tags(tv(im,tvdon(t),(715,738,570)),d))
    elif name in("ask","need"):
        key="r2" if name=="ask" else "r3"; pic,k,cr=(tvdon(t),1,(715,738,570)) if name=="ask" else (zipped(t),ZK,(392,395,784))
        e=11 if bl(t,t0+.5) else 1; im=pair(t,(lambda k:face(4,65,16,e)) if name=="need" else None,lambda k:ruby_says(SET[k],key,t)); im=live(tv(TWO(im),pic,cr,0,k),*LV); im=im
    elif name=="glare": im=live(tv(TWO(pair(t)),zipped(t),(392,395,784),0,ZK),*LV)
    elif name=="no": im=pair(t,lambda k:face(7,mouth("m4",t,None)) if sound("m4",t) else SET[k]); im=live(tv(TWO(im),zipped(t),(392,395,784),0,ZK),*LV)
    elif name in("r1","r1b"): im=rule(t,S["r1"],S["r1b"],"m1",4,(17,4),lambda a,b:(lickb.frame(a,(B48()[...,3],F(46)[60,60])),lickb.K) if a<.95 else (rubP(t),KG),(797-lickb.OX,933-lickb.OY,500-34*ss(a_(t)/.75)) if t-S["r1"]<.95 else (320,572,640),lambda b:(445,800,850),65)
    elif name in("r2","r2b"): im=rule(t,S["r2"],S["r2b"],"m2",1,(None,None),lambda a,b:(flat(A_()) if a<.62 else shirt(t),KG),(285,1160,330) if t-S["r2"]<.62 else (330,1080,640),lambda b:mix((500,930,1000),(430,935,840),b/.8),20)
    elif name in("r3","r3b"): im=rule(t,S["r3"],S["r3b"],"m3",11,(63,63),lambda a,b:(step(Z_,a,.13) if b<0 else purple(step(Z_[11:],b-.12,1/12.),b),ZK),(392,480,784),lambda b:mix((392,590,740),(470,440,440),ss((b-.35)/.3)),65); im=eek(im,t-S["r3b"]-.45)
    elif name in("end","lick","reach"): im=ending(name,d,t)
    for k,who,s in CAP:
        if k in SAY and SAY[k]-.04<=t<SAY[k]+TK[k]["dur"]+.05 and name not in("r1b","r2b","r3b","lick","reach"): d_=CAPX.get(k,0); im=np.ascontiguousarray(np.roll(rtvcap.cap(np.ascontiguousarray(np.roll(im,-d_,1)),who,s),d_,1))
    return im
# ------------------------------------------------ sound: dry voices; everything else is made here
def sound_track(path):
    sr=48000; n=int(TOTAL*sr); v=np.zeros(n); fx=np.zeros(n); rng=np.random.default_rng(4); tt=lambda d:np.arange(int(d*sr))/sr
    def add(b,x,t,g=1.): i=int(t*sr); m=min(len(x),n-i); b[i:i+m]+=x[:m]*g
    bp=lambda x,a,b: sg.sosfilt(sg.butter(2,[a,b],"band",fs=sr,output="sos"),x); env=lambda d,a=.004,r=.03:np.minimum(1,np.minimum(tt(d)/a,(d-tt(d))/r))
    def rub(d,wet=1.,rate=7.5): x=tt(d); s=np.abs(np.sin(np.pi*rate*x))**1.5; f=620+240*np.sin(2*np.pi*rate/2*x); sq=np.sin(2*np.pi*np.cumsum(f)/sr)*(s>.55)*.22; return (bp(rng.normal(size=len(x)),700,3800)*.5*s+sq*wet*s)*env(d)
    def lick(d=.5): x=tt(d); f=260+500*(x/d)**2; b=np.sin(2*np.pi*np.cumsum(f)/sr)*.25+bp(rng.normal(size=len(x)),500,2600)*.8; return b*(.55+.45*np.sin(2*np.pi*23*x))*np.sin(np.pi*x/d)
    def zipp(d=.42): x=tt(d); f=55+110*(x/d); c=(np.sin(2*np.pi*np.cumsum(f)/sr)>.75)*1.; return bp(c*rng.normal(size=len(x)),1800+0,9000)*1.6*(.4+.6*x/d)*env(d)
    def pop(f=420): x=tt(.09); return np.sin(2*np.pi*(f*x+900*x*x))*np.exp(-x*45)
    def whoosh(d=.22): x=tt(d); return bp(rng.normal(size=len(x)),300,2400)*np.sin(np.pi*x/d)**2*.6
    def squeak(d=.22): x=tt(d); f=1500+900*np.sin(np.pi*x/d); return np.sin(2*np.pi*np.cumsum(f)/sr)*env(d,.01,.08)*.35
    for k,t in SAY.items(): a,r=sf.read(VX+k+".wav"); a=sg.resample_poly(a,sr//24000,1) if r==24000 else sg.resample_poly(a,sr,r); a=a*np.minimum(1,np.minimum(np.arange(len(a))/200,np.arange(len(a))[::-1]/900)); add(v,a,t)
    add(fx,rub(.95),0,.50); add(fx,rub(.8),.95,.18); add(fx,whoosh(.3),.95,.35)
    for i in range(4): add(fx,pop(360+90*i),S["intro"]+.05+.32*i,.30)
    for q in("r1b","r2b","r3b"): add(fx,whoosh(),S[q]-.02,.45)
    add(fx,rub(.95),S["r1b"]+.2,.50); add(fx,rub(1.05,.35,8.5),S["r2b"]+.12,.52); add(fx,zipp(),S["r3b"]+.02,.75); add(fx,squeak(),S["r3b"]+.47,.5)
    add(fx,whoosh(.2),S["end"],.4); add(fx,pop(300),S["end"]+.12,.4); add(fx,whoosh(.25),S["reach"],.4)
    add(fx,lick(.48),S["lick"]+.02,.62)
    m=subprocess.run(["ffmpeg","-loglevel","error","-i",S2+"music-bank/ruby/good-morning-ruby-theme-a.mp3","-t",str(TOTAL+.6),"-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True,check=True).stdout; m=np.frombuffer(m,np.float32).astype(float); o=int(.5*sr); w=np.linspace(0,1,o); b=m[:n].copy(); b[:o]=b[:o]*np.sqrt(w)+m[n:n+o]*np.sqrt(1-w); b/=np.sqrt((b**2).mean()); e=np.convolve(np.abs(v)>.01,np.ones(sr//5)/(sr//5),"same"); quiet=np.convolve([1. if (S["no"]+1.5<i/sr<S["end"]+.05) else 0. for i in range(0,n,480)],np.ones(10)/10,"same"); q=np.interp(np.arange(n),np.arange(0,n,480),quiet)
    sf.write(path,np.clip(v+fx*.42+b*.022*(1-.45*np.minimum(1,e*2))*(1-.85*q),-1,1),sr)
def part(a):
    i0,i1,p=a; cv2.setNumThreads(1); q=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",p],stdin=subprocess.PIPE)
    for i in range(i0,i1): q.stdin.write(cv2.cvtColor(frame(i/FPS),cv2.COLOR_BGR2RGB).tobytes())
    q.stdin.close(); assert q.wait()==0; return p
if __name__=="__main__":
    if len(sys.argv)>2 and sys.argv[2]=="stills":
        for t in sys.argv[3:]: cv2.imwrite(OUTD+"stills/%s_%05.2f.jpg"%(END,float(t)),frame(float(t)))
    else:
        N=round(TOTAL*FPS); w=OUTD; os.makedirs(w,exist_ok=True); sound_track(w+END+".wav")
        with ProcessPoolExecutor(2) as ex: P=list(ex.map(part,[(0,N//2,w+END+"0.mp4"),(N//2,N,w+END+"1.mp4")]))
        open(w+END+".txt","w").write("".join("file '%s'\n"%p for p in P)); out=OUTD+"ruby_tv_alpha.mp4"
        subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",w+END+".txt","-i",w+END+".wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-15:TP=-2:LRA=7,volume=2.6dB,alimiter=limit=0.68:level=disabled:attack=2:release=60","-ar","48000","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True); print(out,N)
