"""E10 Pity, draft 540, the whole film. python3 film.py [sheet|render]"""
from motion3 import *
from jump import *
from neon10 import *
from people10 import *
import people10
from jump import *                                                # last: its rope shot is the one with the landing
DS=DN
import dadhands
CUP=dadhands.noring(CUP,(146,774,222,864),([(200,787),(224,787)],[(200,853),(224,853)]),11,(120,820)); SIP=dadhands.noring(SIP,(210,597,288,689),([(262,612),(290,613)],[(258,676),(290,677)]),10,(185,640))
CUP2,SIP2=[dadhands.flat(dadhands.crisp(q),0,2400) for q in (CUP,SIP)]; CUP=cv2.resize(CUP2,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); SIP=cv2.resize(SIP2,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
q=KEYS[372:440,262:335]; q[(q[...,:3].min(2)>150)&(np.ptp(q[...,:3],axis=2)<42),3]=0
KEYS2=dadhands.crisp(KEYS); _k=KEYS2[1270:1720,420:760].copy(); KEYS2=dadhands.flat(KEYS2,0,1792); KEYS2[1270:1720,420:760]=_k; KEYS2[...,3]=np.minimum(KEYS2[...,3],cv2.GaussianBlur(cv2.erode((KEYS2[...,3]>150).astype(np.uint8),np.ones((3,3)),iterations=5).astype(np.float32),(0,0),1)*255)
def rekey():
    q=KEYS2[1304:1710,420:760].copy(); b,g,r=q[...,0],q[...,1],q[...,2]; coat=(((r-g>34)&(r-b>26))|((q[...,:3].max(2)<62)&(np.mgrid[:q.shape[0],:q.shape[1]][1]>308))).astype(np.uint8); z=cv2.morphologyEx(1-coat,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(11,11))); n,l,st,_=cv2.connectedComponentsWithStats(z); z=(l==1+np.argmax(st[1:,4])).astype(np.uint8); q[...,3]=cv2.GaussianBlur(cv2.erode(z,np.ones((3,3))).astype(np.float32),(0,0),1)*255; q=crop(q); q[-44:]=0; q[int(q.shape[0]*.45):,-26:]=0; return cv2.resize(crop(q),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
print('key',KEY.shape); KEY=rekey(); print('key',KEY.shape)
import hands4
DH=dadhands.noring(DH,(226,418,408,634),([(310,442),(412,443)],[(310,606),(412,612),(470,628)]),31,(150,520)); DH=dadhands.flat(DH,0,830); DH[...,3]=cv2.GaussianBlur(cv2.erode((DH[...,3]>128).astype(np.uint8),np.ones((3,3)),iterations=5).astype(np.float32),(0,0),1.5)*255; hands4.DH=DH
import polish
TURN=[None]
def shot_5c(t):
    im,tb,m=club(.5)
    if TURN[0] is None: TURN[0]=polish.Turn(CUP2,SIP2,shot6g.CUPH)
    TURN[0].draw(im,t); return im
import soundfile as sf
sys.path.insert(0,'../../../../src')
import cairo,kit,speech; speech.series_look()
SR=48000; VO={}
def vo(n,f=None):
    a=sf.read('voices/%s.wav'%n)[0].astype(float); return f(a) if f else a
from scipy.signal import butter,sosfilt
far=lambda a:(sosfilt(butter(2,(200,4600),'band',fs=SR,output='sos'),a)*.75+a*.45)*1.15
VO=dict(im_don=vo('im_don'),inside=vo('inside'),fan=vo('fan'),like=vo('like'),finish=vo('finish'),dad=vo('dad',far),sentence=vo('sentence'),earned=vo('earned'),owner=vo('owner'),rules=vo('rules'),ruleis=vo('ruleis'))
LEN={k:len(a)/SR for k,a in VO.items()}
# lips by the sounds of the words (rules-lipsync 1-3): a letter per sound over the voiced part of the finished take, two frames early, each at least two frames; the opening follows the loudness
SAY=dict(im_don='AEMCOC',inside='COCOCECEECCAEC',fan='CFAAC',ruleis='UUCCAUUCC',like='UCOUOCAECAECCMAUCU',finish='UCECMEFECECC',dad='CAAAC',sentence='CECCECC',earned='AEUCCCEC',owner='AEMCCOOCUC',rules='CECUCOUCCUUCC')
class Lip(int): c=''; h=1.
def _lips(n):
    a=VO[n]; N=int(np.ceil(len(a)/SR*30)); r=np.array([np.sqrt((a[max(int((k-.5)*1600),0):int((k+1.5)*1600)]**2).mean()+1e-12) for k in range(N)]); p=np.percentile(r,92); on=r>.10*p
    idx=np.where(on)[0]; w=np.array([1.7 if c in 'AEOU' else .85 for c in SAY[n]]); e_=np.r_[0,np.cumsum(w)]/w.sum()*len(idx); code=['']*N
    for c,x0,x1 in zip(SAY[n],e_[:-1],e_[1:]):
        for q_ in range(int(round(x0)),max(int(round(x1)),int(round(x0))+1)):
            if q_<len(idx): code[idx[q_]]=c
    for k in range(1,N-1):                                        # a short gap keeps the small shape
        if not code[k] and k>idx[0] and k<idx[-1]: code[k]='C'
    return code,np.clip(.62+.62*r/p,.6,1.25)
LIPS={}
def lv(n,t):
    """the mouth at this moment of the line: 0 shut (rest, m, b, p), else open with its letter and its height"""
    if n not in LIPS: LIPS[n]=_lips(n)
    code,h=LIPS[n]; k=int(round(t*30))+2
    if k<2 or k>=len(code) or code[k] in ('','M'): return 0
    o=Lip(2 if code[k] in 'AO' else 1); o.c=code[k]; o.h=float(h[k])*(.88 if k%2 else 1.13); return o
SHAPE=dict(C=(.25,.095),E=(.35,.125),A=(.33,.25),O=(.215,.235),U=(.155,.15),F=(.27,.085))
def mouth(im,cx,cy,w,l,skin=None,wipe=(.74,.30),dy=0):
    if l==0: return
    sk=np.median(im[int(cy-w*.62):int(cy-w*.46),int(cx-w*.3):int(cx+w*.3)].reshape(-1,3),0) if skin is None else skin
    m=np.zeros(im.shape[:2],np.float32); cv2.ellipse(m,(int(cx),int(cy+dy)),(int(w*wipe[0]),int(w*wipe[1])),0,0,360,1,-1,cv2.LINE_AA); cv2.rectangle(m,(int(cx-w*.60),int(cy+dy-w*.15)),(int(cx+w*.60),int(cy+dy+w*.15)),1,-1); m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]; im[:]=im*(1-m)+sk*m
    a,b=SHAPE[l.c]; b*=l.h; L_=max(w*.07,4); S=16; c=(int(cx*S),int((cy+w*.03)*S)); E_=lambda ax,ay,col,g=im:cv2.ellipse(g,c,(int(max(ax,1)*S),int(max(ay,1)*S)),0,0,360,col,-1,cv2.LINE_AA,4)
    E_(w*a+L_,w*b+L_,(12,8,38)); E_(w*a,w*b,(26,14,92)); q=np.zeros(im.shape[:2],np.float32); E_(w*a,w*b,1,q)
    if l.c in 'CEF':                                              # the upper teeth
        t=q.copy(); t[int(cy+w*.03-w*b*(.15 if l.c!='F' else -.2)):]=0; t=t[...,None]; im[:]=im*(1-t)+np.float32((238,244,248))*t
    if l.c=='A':
        t=np.zeros(im.shape[:2],np.float32); cv2.ellipse(t,(int(cx),int(cy+w*.03+w*b*.72)),(int(w*a*.74),int(w*b*.5)),0,0,360,1,-1,cv2.LINE_AA); t=(t*q)[...,None]; im[:]=im*(1-t)+np.float32((112,98,240))*t
step2=lambda u,h:h*abs(np.sin(np.pi*2*u))                         # two steps
B=[]                                                              # bubbles of the drawing now made: (text, box middle x, box foot y, tip, widest row, shout)
def bub(text,cx,foot,tip,mw=300,shout=False): B.append((text,cx,foot,tip,mw,shout))
def bubbles(im):
    """im: 540x960 BGR uint8"""
    if not B: return im
    a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy(); s=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,540,960); c=cairo.Context(s); k=kit.Ctx(c,0); out=[]
    for text,cx,foot,tip,mw,sh in B:
        speech.SHOUT[0]=sh; rows,size,font,bw,bh=speech._metrics(k,text,False,mw); x0=min(max(cx-bw/2,18),522-bw); box=(x0,foot-bh,x0+bw,foot); speech._paint(k,box,tip,rows,size,font); out.append((text,tuple(round(v) for v in box))); speech.SHOUT[0]=False
        BOXES.setdefault(text,(out[-1][1],tip,len(rows)))
    s.flush(); return a[...,:3].copy()
BOXES={}
EV=[]                                                             # sounds: (film second, name, loudness)
# ------------------------------------------------ at the rope
KS=1.12; FX,FY=350,612+STAND.shape[0]*1.12
def rope_scene(don,guard='stop',rt=9.,gx=0,t=0,gl=0,hop=0,sq=(1,1),hit=True,dx=0):
    fx_=FX+dx
    im=FR0.copy(); ft(im,fx_,FY-4,205,20)
    sp,hx,ms=don; k=KS; h=sp.shape[0]; M=[[k*sq[0],0,fx_-hx*k*sq[0]],[0,k*sq[1],FY-hop-h*k*sq[1]]]; warp(im,sp,M)
    if ms: l,mx,my,w=ms; mouth(im,fx_+(mx-hx)*k*sq[0],FY-hop-(h-my)*k*sq[1],w*k,l)
    ft(im,PX+118*PP_,1802,110,15); put(im,POM,PX,PY,PP_); ropeup(im,rt,0)
    ft(im,GX_+gx+GM.shape[1]*GG*.62,GYF-6,215,24)
    if guard=='stop': put(im,GST,GX_+gx-GP*GG,GYF-806*GG,GG)
    else: put(im,GM,GX_+gx,GYF-806*GG,GG)
    mouth(im,GX_+gx+212*GG,GYF-(806-193)*GG,54*GG,gl); return im
PT,CO,PM=DON['points'],DON['coin'],DON['palm']
def smile(sp,mx,my):                                              # the coin Don with his mouth shut: the smile of the palm Don
    o=sp.copy(); sk=np.median(o[283:288,mx-20:mx+20,:3].reshape(-1,3),0); z=np.zeros(o.shape[:2],np.uint8); cv2.ellipse(z,(mx,my),(60,33),0,0,360,1,-1); o[z>0,:3]=sk; cv2.ellipse(o,(mx,my-22),(30,20),0,35,145,(8,8,38,255),6,cv2.LINE_AA); return o
CO_S=smile(CO,251,312)
PMC=PM.copy(); coin(PMC,151,611,27)
def s2(t):
    """he steps up to the rope; the guard steps in and he goes back"""
    a,b=.16,.16+LEN['im_don']+.20; g='stop' if t<b-.12 else 'open'; u=e(.06,.50,t); v=e(b-.06,b+.38,t); dx=66*sm(u)-130*sm(v); gx=22*sm(v); hop=step2(u,17)+step2(v,13)
    l=lv('im_don',t-a); d=(PT,250,(l,250,302,62)) if t<b+LEN['inside'] else (STAND,255,None); sq=pop(t-.04) if t<.3 else pop(t-b-LEN['inside']-.02)
    im=rope_scene(d,g,gl=lv('inside',t-b),sq=sq,dx=dx,hop=hop,gx=gx)
    if a<=t<a+LEN['im_don']+.12: bub("I'm Don.",140,338,(134+dx/2,360-hop/2))
    if b<=t<b+LEN['inside']+.12: bub("Don's already inside.",352,300,(432+gx/2,317))
    return im
D2=.16+LEN['im_don']+.20+LEN['inside']+.24
SN=DON['sneak']
def guest_clean(m):
    o=m.copy(); u=np.zeros_like(o); c=(26,20,24,255)
    for p in ([(14,532),(30,524),(62,531),(104,548),(113,560),(104,568),(62,568),(28,553)],[(236,561),(268,531),(298,524),(313,535),(300,556),(287,568),(238,568)]): cv2.fillPoly(u,[np.int32(p)],c,cv2.LINE_AA)
    a=cv2.GaussianBlur(cv2.erode((o[...,3]>140).astype(np.uint8),np.ones((3,3)),iterations=2).astype(np.float32),(0,0),.8)[...,None]; o[...,:3]=o[...,:3]*a+u[...,:3]*(1-a); o[...,3]=np.maximum(a[...,0]*255,u[...,3]); return o
MOB=guest_clean(MOB)
def s3a(t):
    """he lifts the rope to slip under; a guest on the phone takes it for service"""
    im=FR0.copy(); up=so(e(0,.22,t)); dx,ds=205,1.0; dy=FY-SN.shape[0]*ds+40*(1-up)+ (6 if .9<t<1.0 else 0); u=e(.06,.98,t)
    def guest():
        s=1.62+.62*u; x=790-1480*u; fy=1668+215*u; bob=abs(np.sin(np.pi*u*6))*16; ft(im,x+170*s*.9,fy-6,150*s/2,18); put(im,MOB,x,fy-570*s-bob,s)
    bw=11*np.sin(np.pi*e(.05,1.35,t)); gx=70; ft(im,GX_+gx+250,GYF-6,215,24); M=cv2.getRotationMatrix2D((226,806),bw,GG); M[:,2]+=[GX_+gx+226*GG-226,GYF-806]      # the guard bows to the guest, so he does not see Don
    def grd(): warp(im,GM,M)
    grd()
    if u<.24: guest()
    put(im,POM,PX,PY,PP_); ys=np.where(SN[:,8,3]>200)[0]; yl=dy+ds*ys.mean(); tl=ds*len(ys); ys=np.where(SN[:,-9,3]>200)[0]; yr=dy+ds*ys.mean(); c_=(44,24,132)
    def bz(p,w):
        tt=np.linspace(0,1,50)[:,None]; p=np.array(p,float); q=np.int32(((1-tt)**2*p[0]+2*(1-tt)*tt*p[1]+tt*tt*p[2])*16); cv2.polylines(im,[q],False,(14,6,50),int(w),cv2.LINE_AA,4); cv2.polylines(im,[q],False,c_,int(w-14),cv2.LINE_AA,4)
    bz([(dx+14,yl),(dx-60,yl+40),(112,1318)],tl); bz([(dx+ds*SN.shape[1]-14,yr),(985,yr+150),(1010,1318)],tl); ft(im,dx+330,FY-4,230,20); put(im,SN,dx,dy,ds)
    cx_,cy_=dx+112,dy+728
    def toss():                                                   # he flicks it over his shoulder while he is still in the picture
        v=e(.50,1.10,t); x=150+(cx_-150)*v; y=985+(cy_-985)*v-430*np.sin(np.pi*v)*(1-v*.15)-(24*np.sin(np.pi*e(1.10,1.24,t))); coin(im,x,y,46-10*v,(.95,.35,.8,.5)[int(t*15)%4] if v<1 else .55)
    if .50<=t<.70: toss()                                         # first behind him, then it shows over his back
    if u>=.24: guest()
    if t>=.70: toss()
    return im
D3A=1.56
def s3b(t):
    if t<.42: return rope_scene((PMC,221,None),'stop',rt=t,gx=62,sq=pop(t))
    a=.50; c=a+LEN['fan']+.18; u=e(.52,.96,t); v=e(c-.06,c+.38,t); dx=14*sm(u)-86*sm(v); gx=78-58*sm(v); hop=step2(u,34)+step2(v,12)      # he shows the coin to the guard; the guard steps in
    im=rope_scene((CO_S,251,(lv('fan',t-a),251,306,74)),'stop',rt=t,sq=pop(t-.42),gx=gx,hop=hop,dx=dx,gl=lv('ruleis',t-c))
    if a<=t<c-.02: bub("A fan!",124,330,(134+dx/2,360-hop/2))
    if c<=t<c+LEN['ruleis']+.25: bub("Rules are rules.",400,300,(432+gx/2,317))
    return im
D3B=.50+LEN['fan']+.18+LEN['ruleis']+.22
# ------------------------------------------------ inside
def steam(im,x,y,t,s=1.):
    m=np.zeros((H,W),np.float32)
    for i in (0,1):
        p=[]
        for j in range(14): v=j/13; p.append((x+(i*44-22)*s+np.sin(v*5+t*4+i*2)*13*s*v,y-v*120*s))
        for j in range(13): cv2.line(m,tuple(map(int,p[j])),tuple(map(int,p[j+1])),.34*np.sin(np.pi*(j+1)/14),int(9*s),cv2.LINE_AA)
    m=cv2.GaussianBlur(m,(0,0),4)[...,None]; im[:]=im*(1-m)+255*m
CL,CT,CM=club()
def s4(t,line='like'):
    im=CL.copy(); guests(im,(('blonde',438,1150,560),('white',1010,1150,600),('mous',60,1130,640))); put(im,CARD,-105,450,1.0); a=.34; b=a+LEN['like']+.12; n,t0=(('like',a) if t<b-.05 else ('finish',b)) if line=='like' else ('sentence',.10)
    l=lv(n,t-t0); y=435; an=6.*(sm(e(.85,1.25,t))-sm(e(b-.10,b+.22,t))) if line=='like' else 6.*sm(e(.50,.98,t))      # he sips, leans over to his favourite, sits back
    sp=SIP if line=='like' and t<.27 else CUP; M=cv2.getRotationMatrix2D(((749-335)/.8,(1420-y)/.8),an,.80); M[:,2]+=[749-(749-335)/.8,1420-(1420-y)/.8]; warp(im,sp,M); r=np.deg2rad(an); d_=1420-(y+539*.8); mouth(im,749-d_*np.sin(r),1420-d_*np.cos(r),100,l)
    if line=='like' and (.60<=t<.68 or b+.55<=t<b+.63): lids(im,743,y+377*.8,78,58,50)
    im=im*(1-CM)+CT*CM; put(im,WF,232,1225,215/WF.shape[0])
    if n=='like' and a<=t<a+LEN['like']+.1: bub("You know what I like about you?",350,200,(352,219))
    if n=='finish' and b<=t: bub("You let me finish a\u2014",350,200,(352,219))
    if n=='sentence' and .1<=t<.1+LEN['sentence']+.35: bub("...sentence.",350,200,(352,219))
    return im
D4=.34+LEN['like']+.12+LEN['finish']+.02
DK_=cv2.GaussianBlur(cv2.resize(club(.34)[0][300:900],(W,H)),(0,0),14)*.8
def door_view(don,t,hop=0,ms=None,dy=0,z=1.,dx=0):
    o=FR0.copy(); ft(o,540+dx,FY-4-620*(1-z),205*z,20*z); sp,hx=don; h=sp.shape[0]; warp(o,sp,[[KS*z,0,540+dx-hx*KS*z],[0,KS*z,FY-hop-620*(1-z)-h*KS*z]])
    if ms: l,mx,my,w=ms; mouth(o,540+(mx-hx)*KS,FY-hop-(h-my)*KS,w*KS,l,skin=np.median(sp[283:288,mx-20:mx+20,:3].reshape(-1,3),0))
    put(o,POM,PX,PY,PP_); ropeup(o,9,0); im=DK_.copy(); x0,x1,y0=150,930,300; im[y0:,x0:x1]=o[y0:,x0:x1]
    for p,q_ in (((x0,H),(x0,y0)),((x1,H),(x1,y0)),((x0-17,y0),(x1+17,y0))): cv2.line(im,p,q_,(12,8,16),46); cv2.line(im,p,q_,(30,60,96),34)
    return im
def s4b(t):
    l=lv('dad',t-.04); im=door_view((CO_S,251),t,hop=40*np.sin(np.pi*e(0,.9,t)*2)**2,ms=(l,251,306,88) if l else None)
    bub("DAD!",170,372,(196,372+14),shout=True) if t<LEN['dad']+.25 else None; return im
D4B=.95
def s5a(t):
    if t<.55: return door_view((CO_S,251),t,hop=40*abs(np.sin(np.pi*e(.0,.5,t)*2)),dx=26*np.sin(np.pi*2*e(0,.5,t)))
    v=e(.55,.62,t); q=sm(e(.84,1.42,t)); return door_view((PMC if t<.72 else SAD,222),t,z=1-.12*q,hop=step2(e(.84,1.42,t),9))      # his head goes down, he steps back
D5A=1.60
S5B=[None]
def s5b(t):
    people10.PH[0]=AT['5b']; ln=sm(e(.06,.34,t)); im=s5b_(round(ln*6)/6); polish.party5b(im,t,-34*round(ln*6)/6); return im
def s5b_(ln=0):
    im=club(.62)[0].copy(); tb,m=club(.62)[1:]; guests(im,(('mous',92,1210,820),('lady',985-34*ln,1210+6*ln,800)),.64,1.5); put(im,CARD,-45,206,1.72); im=im*(1-m)+tb*m; polish.nochips(im); put(im,WF,500,1150,340/WF.shape[0]); return im
D5B=.95
D5C=2.05
import shot6g
hands4.PG=shot6g.PAGE; T6=hands4.table6(); KEY=shot6g.KEYB
def s6(t):
    """from Dad's place: his finger hooks the keys off the page, the cup comes down on her face"""
    return shot6g.take(T6,t) if t<1.02 else shot6g.put_cup(T6,t-1.02)
D6=1.02+1.10
# ------------------------------------------------ outside: Dad comes out of the door, Don stands on the carpet
FARL=(('mous',170),('lady',330),('white',760),('blonde',905))
GIVE=None
def s7a(t):
    global GIVE
    if GIVE is None: GIVE=polish.Give(KEYS2,DN,shot6g.ALONE)
    im=DSGN[1.].copy(); im*=1-.20*np.clip((900-np.arange(H,dtype=np.float32))/320,0,1)[:,None,None]; inside_far(im,FARL,1500,760,.60,2); u=so(e(0,.22,t)); GIVE.draw(im,70*(1-u),t); return im
D7A=.90
K70=1.9
def s7b(t):
    im=cv2.GaussianBlur(FR0,(0,0),7); sp=PM; l=lv('earned',t-.72); g=so(e(.78,1.22,t)); dip=34*np.sin(np.pi*e(.26,.52,t)); K7=K70*(1+.085*g); X7=540-222*K7; Y7=300-(K7-K70)*80+dip; put(im,sp,X7,Y7,K7); mouth(im,X7+222*K7,Y7+304*K7,62*K7,l); px_,py_=X7+118*K7,Y7+597*K7; coin(im,px_-34,py_+2,40)
    v=e(0,.26,t); y=py_-20-(900*(1-v*v)) - 46*np.sin(np.pi*e(.26,.40,t)); x=118+(px_+52-118)*max(0,(v*v-.45)/.55); fl=t>=.26; c=(int(x+62),int(y-34)); cv2.ellipse(im,c,(36,25 if fl else 36),-14,0,360,(14,8,30),18,cv2.LINE_AA); cv2.ellipse(im,c,(36,25 if fl else 36),-14,0,360,(205,210,215),9,cv2.LINE_AA); put(im,KEY,x-KEY.shape[1]*.45,y-12-KEY.shape[0]*.45,.9,ang=-72 if fl else -20-200*v)
    if .72<=t<.72+LEN['earned']+.25: bub("I earned this.",122,206,(206,226))
    return im
D7B=.72+LEN['earned']+.30
def lids(im,cx,cy,dx,w,h):
    sk=np.median(im[int(cy+h*1.3):int(cy+h*1.5),int(cx-6):int(cx+6)].reshape(-1,3),0)
    for s in (-1,1): c=(int(cx+s*dx),int(cy)); cv2.rectangle(im,(int(c[0]-w*1.13),int(cy-h*.62)),(int(c[0]+w*1.13),int(cy+h*.62)),sk.tolist(),-1); cv2.line(im,(int(c[0]-w*.9),int(cy+h*.3)),(int(c[0]+w*.9),int(cy+h*.3)),(20,26,38),9,cv2.LINE_AA)
def s7c(t):
    im=DSGN[.18 if .60<=t<.66 or .73<=t<.80 else 1.].copy(); inside_far(im,FARL,1500,760,.60,2); k=1830/DS.shape[0]; put(im,DS,540-DS.shape[1]*k/2,655+10*sm(e(.50,.84,t)),k)
    if .33<=t<.45: polish.blink7c(im,k,655)
    return im
D7C=1.15
EYES=KEYS[243:306,306:560].copy(); z=np.zeros(EYES.shape[:2],np.float32); z[5:-5,5:-5]=1; EYES[...,3]=cv2.GaussianBlur(z,(0,0),2)*255
def lastcam(t):                                                   # he turns his eyes to us
    motion3.DSF=DNF; im=lastw(t); motion3.DSF=DNSF; return im
XD8,KD8=822,1.19
def s8a(t):
    a=.34; b=a+LEN['owner']+.28; z=b+LEN['rules']; im=FR0.copy(); d=DNSF if t<z+.18 else DNF; u0=e(0,.42,t); v=e(b-.06,b+.36,t); ds=1150/d.shape[0]*(.90+.10*sm(u0)); xd=345-34*sm(v); fd=1766-52*(1-sm(u0))-step2(u0,16); ft(im,xd,1764-52*(1-sm(u0)),205,20); put(im,d,xd-d.shape[1]*ds/2,fd-1150*ds*d.shape[0]/1150,ds); ft(im,PX+118*PP_,1802,110,15); put(im,POM,PX,PY,PP_); ropeup(im,t,0)
    XD=XD8+30-62*sm(v); hp=step2(v,15)
    mouth(im,xd-1,fd-1150*(867/1150)*ds*d.shape[0]/1150,82,lv('owner',t-a)); K=KD8; sx,sy=pop(t-.02) if t<.3 else pop(t-b); fy=1820-hp; ft(im,XD,fy-5,225,22); h=PMC.shape[0]; X=lambda x:XD+(x-221)*K*sx; Y=lambda y:fy-(h-y)*K*sy; warp(im,PMC,[[K*sx,0,X(0)],[0,K*sy,Y(0)]]); mouth(im,X(222),Y(304),62*K,lv('rules',t-b))
    j=135*np.sin(np.pi*e(z+.14,z+.52,t)); c=(int(X(160)),int(Y(580)-j)); cv2.ellipse(im,c,(24,17 if j<5 else 24),-14,0,360,(14,8,30),13,cv2.LINE_AA); cv2.ellipse(im,c,(24,17 if j<5 else 24),-14,0,360,(205,210,215),6,cv2.LINE_AA); put(im,KEY,X(148)-KEY.shape[1]*.3,Y(590)-KEY.shape[0]*.3-j,.60,ang=-72 if j<5 else -20)      # the keys lie in his palm, he tosses them once
    if a<=t<a+LEN['owner']+.1: bub("I'm the owner.",172,291,(172,307))
    if b<=t<b+LEN['rules']+.25: bub("Then you know the rules.",282,306,(374+(XD-XD8)/2,354-hp/2),190)
    return im
D8A=.34+LEN['owner']+.28+LEN['rules']+.80
def s8b(t): return carw(max(t-1.07,T0) if t>.22 else T0,True)
D8B=1.07
exec(open('top10.py').read())
exec(open('lady8.py').read())
exec(open('coin9.py').read())
SH=[('1a',carw,1.2,1),('1b',cardw,OUT,2),('1c',ropew,1.70,2),('2',s2,D2,2),('3a',s3a,D3A,2),('3b',s3b,D3B,2),('4',s4,D4,2),('4b',s4b,D4B,2),('4c',lambda t:s4(t,'s'),.10+LEN['sentence']+.45,2),('5a',s5a,D5A,2),('5b',s5b,D5B,2),('5c',shot_5c,D5C,2),('6',s6,D6,2),('7a',s7a,D7A,2),('7b',s7b,D7B,2),('7c',s7c,D7C,2),('8a',s8a,D8A,2),('8b',s8b,D8B,1)]
AT={}; T_=0; PLAN=[]
for n,f,d,st in SH: k=int(round(d*30)); AT[n]=T_/30; PLAN.append((n,f,k,st)); T_+=k
NOW=[0.]
FLASH=[]
FL1B=[(AT['1b']+.50,58,985),(AT['1b']+.78,1064,980),(AT['1b']+1.12,14,1000),(AT['1b']+1.42,1016,985)]      # the queue photographs the cardboard, never Don
_b2=.16+LEN['im_don']+.20; _b3=.50+LEN['fan']+.18; _b4=.34+LEN['like']+.12; _b8=.34+LEN['owner']+.28
LINES=[('im_don',AT['2']+.16),('inside',AT['2']+_b2),('fan',AT['3b']+.5),('ruleis',AT['3b']+_b3),('like',AT['4']+.34),('finish',AT['4']+_b4),('dad',AT['4b']+.04),('sentence',AT['4c']+.10),('earned',AT['7b']+.72),('owner',AT['8a']+.34),('rules',AT['8a']+_b8)]
talk=lambda T:any(a-.08<=T<a+LEN[n]+.05 for n,a in LINES)          # thirty drawings a second where somebody speaks
def one(f,t):
    people10.PH[0]=NOW[0]+t; B.clear(); FR0[:]=queue(t); [polish.flash(FR0,x,y,.95*np.exp(-15*(NOW[0]+t-T))) for T,x,y in FLASH if 0<=NOW[0]+t-T<.26]; im=f(t); [polish.flash(im,x,y,.8*np.exp(-15*(NOW[0]+t-T)),170) for T,x,y in FL1B if 0<=NOW[0]+t-T<.26]; return bubbles(cv2.resize(im.clip(0,255).astype(np.uint8),(540,960),interpolation=cv2.INTER_AREA))
if __name__=='__main__':
    print('length',round(T_/30,2),{k:round(v,2) for k,v in AT.items()})
    if sys.argv[1]=='sheet':
        FN={n:f for n,f,_,_ in PLAN}; L=[]
        for n,t in eval(sys.argv[2]): NOW[0]=AT[n]; L.append(one(FN[n],t)); c=int(sys.argv[3]); w=int(sys.argv[4]); L=[cv2.resize(i,(w,w*16//9),interpolation=cv2.INTER_AREA) for i in L]
        while len(L)%c: L.append(L[0]*0)
        cv2.imwrite('v1.png',np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]))
    else:
        p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 540x960 -r 30 -i - -c:v libx264 -crf 16 -pix_fmt yuv420p film_v.mp4'.split(),stdin=subprocess.PIPE)
        for n,f,k,st in PLAN:
            NOW[0]=AT[n]
            for i in range(k):
                if i%st==0 or talk(AT[n]+i/30): q=one(f,i/30)
                p.stdin.write(q.tobytes())
        p.stdin.close(); p.wait(); print(BOXES)
