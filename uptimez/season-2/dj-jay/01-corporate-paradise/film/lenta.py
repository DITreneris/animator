import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[os.path.abspath('../../../../src')]
import cairo as pc
import speech,speech_gate,kit
from bib import I,REF
import bib2
from gscene import *; import gscene, jay_fig
speech.series_look(); A=np.asarray
RGB=lambda p:Image.open(p).convert('RGB')
KL_={t:RGB(f'f/k{t}.png') for t in ('0.5','10.4','20.4','37.0','38.3','48.6')}
from v3 import news
_f=cv2.imread('f/r/5.8.png'); _h=cv2.cvtColor(_f,cv2.COLOR_BGR2HSV).astype(int); _m=(_h[...,0]>50)&(_h[...,0]<95)&(_h[...,1]>40); _h[...,1][_m]=np.clip(_h[...,1][_m]*1.9,0,215); _h[...,2][_m]=np.clip(_h[...,2][_m]*1.18,0,255); cv2.imwrite('f/r/fik.png',cv2.cvtColor(_h.astype(np.uint8),cv2.COLOR_HSV2BGR))
NEWS={'boom':news('f/r/3.7.png',(0,442,1080,1080)),'fik':news('f/r/fik.png',(545,582,865,771)),'pam':news('f/r/8.0.png',(0,665,1080,1303))}
O_=gscene.layer
# ---------- galva iš bet kurio veido (sutapdinti REF rėmeliai) ----------
def bgcut(c,tol=11):
    lab=cv2.cvtColor(c,cv2.COLOR_BGR2LAB).astype(int); b=np.median(lab[:14].reshape(-1,3),axis=0); bg=(np.abs(lab-b).max(2)<tol).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(bg,connectivity=4); h,w=bg.shape; k=np.zeros_like(bg)
    for i in range(1,n):
        x,y,ww,hh,a=st[i]
        if a>150 and (x==0 or y==0 or x+ww==w or y+hh==h or np.abs(lab[l==i].mean(0)-b).max()<3) or (a>40 and y<h*.74 and np.abs(lab[l==i].mean(0)-b).max()<8): k[l==i]=1
    fg=1-k; n,l,st,_=cv2.connectedComponentsWithStats(fg.astype(np.uint8)); fg=(l==1+np.argmax(st[1:,4])).astype(np.float32)
    a=np.clip((cv2.GaussianBlur(fg,(0,0),1.8)-.58)/.30,0,1); return np.dstack([c,(a*255).astype(np.uint8)])
def curl():
    a,b=REF[5].copy(),REF[0]; h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); y0,y1,x0,x1=70,235,370,530
    m=np.zeros(a.shape[:2],np.uint8); m[y0:y1,x0:x1]=((h[...,0]>24)&(h[...,0]<80)&(h[...,1]>60)&(h[...,2]>70))[y0:y1,x0:x1]
    m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),np.ones((13,13),np.uint8)); a[m>0]=b[m>0]; h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); m[:]=0; m[40:235,370:535]=((h[...,0]>24)&(h[...,0]<88)&(h[...,1]>75)&(h[...,2]>60))[40:235,370:535]; m=cv2.dilate(m,np.ones((9,9),np.uint8)); a=cv2.inpaint(a,m,5,cv2.INPAINT_TELEA)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,a.shape[1],a.shape[0]); c=cairo.Context(s); c.set_line_cap(1); c.set_line_join(1)
    P=[(430+(6+ t*5.1)*math.cos(t*.82+2.2), 118+(6+t*5.1)*math.sin(t*.82+2.2)) for t in np.linspace(0,9.2,60)]
    for w,col in ((30,'#291c17'),(20,'#8a7a3c')): c.set_source_rgb(*hx(col)); c.set_line_width(w); c.move_to(*P[0]); [c.line_to(*q) for q in P]; c.stroke()
    c.set_source_rgb(*hx('#6b5a2a')); c.set_line_width(3); c.move_to(*P[0]); [c.line_to(*q) for q in P]; c.stroke()
    L=arr(s); q=L[...,3:]/255.; return (a*(1-q)+L[...,:3]).clip(0,255).astype(np.uint8)
def face(f):
    if f=='panika': return curl()
    if isinstance(f,int): return REF[f-1]
    if f in bib2.S: return bib2.mouth(f)
    return cv2.imread(f'bib/{f}.png')
def headm(r):
    P=[[(0,0),(2000,0),(2000,471),(0,471)],[(0,465),(158,465),(158,505),(0,505)],[(410,465),(2000,465),(2000,473),(410,473)],[(146,395),(204,538),(372,538),(429,395)]]
    m=jay_fig.poly_mask(r.shape[:2],[[(x*KSR,y*KSR) for x,y in p] for p in P]); r=r.copy(); r[...,3]=cv2.min(r[...,3],m); return r
KSR=REF[0].shape[1]/573
def merge(B,H): a=H[...,3:].astype(np.float32)/255; return np.clip(B*(1-a)+H,0,255).astype(np.uint8)
TF=None
def jay(f,cx=335,chin=1172,wave=False,z=1):
    r=headm(bgcut(face(f))); s=150/(168*KSR/1.051); H=warp(r,s*z,cx,chin,ax=288*KSR/r.shape[1],ay=537*KSR/r.shape[0])[0]
    if wave:
        T=I['T']; k=T.shape[1]/2576; c=bgcut(T[int(225*k):int(1240*k),int(1790*k):int(2205*k)]); a=c[...,3]; a[:int(330*k),:int(360*k)]=0
        a[:int(385*k),int(40*k):int(290*k)]=cv2.min(a[:int(385*k),int(40*k):int(290*k)],jay_fig.poly_mask(a.shape,[[(60*k,372*k),(280*k,360*k),(330*k,300*k),(420*k,300*k),(420*k,1000*k),(0,1000*k),(0,390*k)]])[:int(385*k),int(40*k):int(290*k)])
        B=warp(c,1.03/k,cx,chin,ax=(1972-1790)/415,ay=(602-225)/1015)[0]
    else: B=warp(jay_fig.body(),.557*1.04*z,cx,chin,ax=830*jay_fig.KL/1728,ay=905*jay_fig.KL/2304)[0]
    return merge(B,H)
def studio(f,nw=None,cl=None,on=False,wave=False,bright=False):
    J=jay(f,wave=wave) if f else np.zeros((1920,1080,4),np.uint8); gscene.layer=lambda q:J if q=='J' else O_(q)
    gscene.BOOM=NEWS['boom'] if nw is None else nw; gscene.CL=KL_['10.4'] if cl is None else cl; gscene.CLD=ImageEnhance.Brightness(gscene.CL).enhance(.55)
    im=wide(who='J',on=on,mx='mix' if on else 'pop',news=nw is not None,clip=bright); gscene.layer=O_; return im
def cam(im,x0,y0,z): return cv2.warpAffine(im,np.float32([[z,0,-x0*z],[0,z,-y0*z]]),(1080,1920),flags=cv2.INTER_CUBIC)
K6=(50,400,1.6); K8=(108,682,2.25); K9=(72,490,1.8)
def med(f,cl=None,nw=None,K=None):
    x0,y0,z=K or K6; b=studio(None,nw=nw,cl=cl); b[1400:1484,0:30]=b[1400:1484,31:32]; im=cam(b,x0,y0,z).astype(np.float32); X=lambda x:(x-x0)*z; Y=lambda y:(y-y0)*z
    J=jay(f,X(335),Y(1172),z=z); cut_=max(0,min(1920,int(Y(1398)))); J[cut_:]=0; W_=np.zeros((1920,1080),np.uint8); W_[:cut_]=255; put(im,J,sh=(17,17),op=.2,rim=False,clip=W_)
    for n,w,x,y in (('pop',490,440,1484),('mic_c',172,150,1478)): put(im,warp(G(n),w/G(n).shape[1]*z,X(x),Y(y))[0],sh=(10,9),op=.2,rim=False)
    return im.clip(0,255).astype(np.uint8)
def close(pic,cx,cy,sx=540,sy=1000,z=2.75):                  # K7: klipo ekranas arti, objektas (cx,cy) dekoracijos koordinatėmis
    x0,y0=cx-sx/z,cy-sy/z; im=cam(studio(1,cl=pic,bright=True),x0,y0,z).astype(np.float32); r=G('big_w'); sc=(.90*758)/r.shape[0]*z
    put(im,warp(screen(r,pic),sc,(768-x0)*z,(1222-y0)*z,rot=2)[0],sh=None,rim=False); return im.clip(0,255).astype(np.uint8)
def ins_clip(pic,f=1,**k):
    z=1.75; x0,y0=463,335; im=cam(studio(f,cl=pic,**k),x0,y0,z).astype(np.float32); r=G('big_w'); sc=(.90*758)/r.shape[0]*z
    put(im,warp(screen(r,pic),sc,(768-x0)*z,(1222-y0)*z,rot=2)[0],sh=None,rim=False); put(im,warp(G('pop'),490/G('pop').shape[1]*z,(440-x0)*z,(1484-y0)*z)[0],sh=(14,14),op=.2,rim=False); return im.clip(0,255).astype(np.uint8)
def ins_news(pic,f=1):
    z=2.3; x0,y0=15,40; im=cam(studio(f,nw=pic),x0,y0,z).astype(np.float32); r=G('tv_w'); sc=418/r.shape[1]*z
    im*=.80; put(im,warp(screen(r,pic),sc,(250-x0)*z,(643-y0)*z)[0],sh=None,rim=False); return im.clip(0,255).astype(np.uint8)
def hand(n):
    r=I['r1']; k=r.shape[1]/2576; x0,y0,x1,y1=dict(rodo=(900,315,1262,705))[n]; c=bgcut(r[int(y0*k):int(y1*k),int(x0*k):int(x1*k)].copy(),9); return c,k
def point(im,tx,ty,rot=0,s=1.25):
    c,k=hand('rodo'); f=im.astype(np.float32); L,M=warp(c,s/k,tx,ty,ax=(1228-900)/362,ay=(350-315)/390,rot=rot)
    q=lambda x,y:M@np.array([(x-900)*k,(y-315)*k,1]); p1,p2=q(921,578),q(1016,690); e=q(1040,560); m_=(p1+p2)/2; v=m_-e; v/=np.hypot(*v); a_,b_=p1-v*14,p2-v*14
    def arm(c):                                               # rankovė iki kadro krašto (tęsinys kodu)
        c.push_group(); poly(c,[tuple(a_),tuple(b_),tuple(b_+v*1500),tuple(a_+v*1500)],'#215c41',7); c.pop_group_to_source(); c.paint()
    put(f,cv2.max(O_(arm),0),sh=(12,14),op=.2,rim=False); put(f,L,sh=None,rim=False); return f.clip(0,255).astype(np.uint8)
# ---------- Floros parduotuvė ----------
R_='../../../'
_noF=False
def shop(body,hd,tvpic,s=2.12,cx=350,top=690):
    a=cv2.imread(R_+'episodes/inserts/r1-roses/set_gemini/flora_shop_r1_v2.png'); a=cv2.resize(a,(1080,1920),interpolation=cv2.INTER_AREA)
    a[425:1062,60:292]=a[425:1062,318:319]                                   # filmavimo kamera nuimta
    sc=a[215:515,495:1000]; hs=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); m=((a[...,2]>225)&(a[...,1]>185)&(a[...,1]<222)&(a[...,0]<222)).astype(np.uint8); m[:, :500]=0; m[540:]=0
    n,l,st,_=cv2.connectedComponentsWithStats(m); i=1+np.argmax(st[1:,4]); x,y,w,h=st[i,:4]; mm=cv2.morphologyEx((l==i).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    if tvpic is None: v=np.full((h,w,3),(52,46,44),np.uint8); g=np.zeros((h,w),np.uint8); cv2.fillPoly(g,[np.int32([(w*.6,0),(w*.75,0),(w*.45,h),(w*.3,h)])],255); v=(v+(255-v)*(g[...,None]/255*.13)).astype(np.uint8)
    else: q=max(w/tvpic.shape[1],h/tvpic.shape[0]); v=cv2.resize(tvpic,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)[:h,:w]
    t=a[y:y+h,x:x+w]; t[mm[y:y+h,x:x+w]>0]=v[mm[y:y+h,x:x+w]>0]
    if _noF: return a
    F_=cv2.imread(R_+'characters/new_faces_library/bodies_v2/'+('flora_01-08.jpg' if body<9 else 'flora_09-16.jpg')); i=(body-1)%8; W,H=F_.shape[1]/4,F_.shape[0]/2
    c=F_[int((i//4)*H)+6:int((i//4)*H+H)-4,int((i%4)*W)+6:int((i%4)*W+W)-4].copy(); c[:75,:75]=c[90,90]
    c=bgcut(c,16); hx={2:.497,8:.480,9:.465,1:.497}[body]; f=a.astype(np.float32)
    L=warp(c,s,cx,top,ax=hx,ay=.16)[0]; put(f,L,sh=(12,14),op=.18,rim=False)
    if hd:
        q=cv2.imread(R_+f'characters/new_faces_library/flora/{hd:02d}.png',-1); hw=118/300*W*s; put(f,warp(q,hw/(290/320*q.shape[1]),cx+2,top-6,ax=.5,ay=.03)[0],sh=None,rim=False)
    return f.clip(0,255).astype(np.uint8)
# ---------- burbulas: series_look + speech.draw(below=True) + vartai ----------
REP=[]
def say(im,txt,chin,hd,avoid=(),tag='',shout=False):
    b=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy(); b=np.ascontiguousarray(b); s=pc.ImageSurface.create_for_data(memoryview(b),pc.FORMAT_ARGB32,1080,1920); s.set_device_scale(2,2); c=pc.Context(s); k=kit.Ctx(c,0)
    bef=speech_gate.snapshot(s); av=[tuple(v/2 for v in a) for a in avoid]+[speech_gate.RAIL]
    box,tip=speech.draw(k,txt,tuple(v/2 for v in hd),chin=(chin[0]/2,chin[1]/2),below=True,avoid=av,shout=shout)
    speech.SHOUT[0]=False
    if box is None: REP.append((tag,txt,'NĖRA VIETOS')); return im
    s.flush(); G_=speech_gate.check(s,box,tip,[tuple(v/2 for v in hd)],aim=tip,before=bef,avoid=av,fill=speech.SHOUT_FILL if shout else None); mt=speech_gate.measured_tip(s,box,before=bef); rows=round((box[3]-box[1]-18)/34.5); REP.append((tag,txt,f'dėžė {[round(v) for v in box]} eil. {rows} vartai {G_ or "OK"}')); return b[...,:3].copy()
def m6(x,y,K=K6): return ((x-K[0])*K[2],(y-K[1])*K[2])
JH=(*m6(335,1062),100*1.6); JC=m6(335,1163); AV=[(*m6(64,1128),*m6(233,1480)),(*m6(494,1126),*m6(665,1400))]
def sayK(im,t,K,tag='',shout=False):
    q=lambda x,y:m6(x,y,K); return say(im,t,q(335,1163),(*q(335,1062),100*K[2]),[(*q(64,1128),*q(233,1480)),(*q(494,1126),*q(665,1400))],tag,shout)
jsay=lambda im,t,tag='':sayK(im,t,K6,tag)
def note(im,t):
    p=Image.fromarray(im[...,::-1]); d=ImageDraw.Draw(p); f=F(34); w=d.textlength(t,font=f); d.rectangle((40,1560,40+w+40,1624),fill='#ffd23f',outline='#2a1c17',width=4); d.text((60,1571),t,font=f,fill='#2a1c17'); return np.array(p)[...,::-1].copy()
def rating(im,n=2):
    f=im.astype(np.float32); put(f,layer(lambda c:rr(c,50,226,890,200,16,'#fdf1d3')),sh=(10,12),op=.22,rim=False); r=G('can')
    for i in range(5):
        q=r.copy()
        if i>=n: g=q[...,:3].mean(2,keepdims=True); q[...,:3]=np.where(g<75,150,205+(g-128)*.12).clip(0,255)
        put(f,warp(q,152/r.shape[1],138+i*178,380)[0],sh=None,rim=False)
    return f.clip(0,255).astype(np.uint8)

def shout(im,t,tag=''):
    return sayK(im,t,K8,tag,True)
# HUMAN APPROVAL REQUIRED: vieta kaip 1080 originale (lapas 52.8 s); filmui imti originalą
def approval():
    p=RGB('f/k36.2.png').convert('L').convert('RGB'); d=ImageDraw.Draw(p); d.rectangle((34,14,322,172),fill='#161616'); f=F(44)
    for i,t in enumerate(('HUMAN','APPROVAL','REQUIRED')): d.text((178-d.textlength(t,font=f)/2,20+i*48),t,font=f,fill='#d6d6d6')
    return p
KL_['A']=approval()
