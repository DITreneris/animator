"""PAYDAY x UptimeZ: the sound. No music. Every effect is synthesised here (named as such); the only recording is Sofia's own "Ew." from S2 E01.
Every time comes from the film's own constants. python3 garsas.py A|B -> wav. The mix is a ring: tails run over the seam into frame 0."""
import payday_paths as PTH
import sys;VER=sys.argv[1] if __name__=='__main__' else 'A';sys.argv=['x']
import numpy as np,soundfile as sf,math
import film as FM,motion_test3 as MT,loaders as LD
from scipy.signal import butter,sosfilt,resample_poly
SR=48000;g=lambda n:getattr(FM,n)
T1,II,SHEET,SIGN,BACK,TUCK,B1,B2,B3,LIT,UP2,III,D,PAN,T5,CLUNK,DOWN,AT2,GO1,AT1,EW,OUT,STEAM,GIVE,PROUD,LAST,EAT,WASH,TOTAL,BOPEN,BSHUT=[g(n) for n in'T1 II SHEET SIGN BACK TUCK B1 B2 B3 LIT UP2 III D PAN T5 CLUNK DOWN AT2 GO1 AT1 EW OUT STEAM GIVE PROUD LAST EAT WASH TOTAL BOPEN BSHUT'.split()]
FR=round(TOTAL*30);N=FR*SR//30;rng=np.random.default_rng(1223);LOG=[]
bus={k:np.zeros((N,2)) for k in('fx','low','voice','bed')}
def tt(d):return np.arange(int(d*SR))/SR
def noise(n,lo,hi):
    v=rng.normal(size=n);return sosfilt(butter(2,[lo,min(hi,22000)],'band',fs=SR,output='sos'),v)
def nz(v):return v/(np.abs(v).max()+1e-9)
def env(t,a,d):return (1-np.exp(-t/a))*np.exp(-t/d)
OKW=[]
def put(t,v,vol,pan=0.,name='',b='fx'):
    if VER=='A' and b!='voice' and (b=='low' or name=='lift' or not any(a<=t%TOTAL<=c for a,c in OKW)):return         # over the chorus only nine sounds stay
    if vol<=.004:return
    i=int(round((t%TOTAL)*SR));idx=(i+np.arange(len(v)))%N;p=(pan+1)*math.pi/4
    np.add.at(bus[b],idx,(v*vol)[:,None]*np.array([math.cos(p),math.sin(p)])*1.2)
    if name:LOG.append((round(t%TOTAL,2),name,vol))
# ---------------- the kit
def modes(L,d,bright=.35,nd=.004,n=(1500,9000)):
    t=tt(d);v=sum(a*np.sin(2*np.pi*f*rng.uniform(.99,1.01)*t+rng.uniform(0,.6))*np.exp(-t/q) for f,a,q in L);return nz(v)*(1-np.exp(-t/.0004))+bright*nz(noise(len(t),*n))*np.exp(-t/nd)
def tick(p=1.):return nz(modes([(1900*p,.6,.006),(3400*p,.5,.005),(820*p,.5,.010)],.06,.7,.0025))
def wood(p=1.,d=.22):return nz(modes([(155*p,.9,.045),(290*p,.6,.035),(520*p,.45,.022),(1150*p,.3,.012)],d,.45,.004,(900,6000)))
def thud(p=1.):return nz(modes([(82*p,1.,.09),(165*p,.7,.06),(330*p,.5,.03)],.35,.5,.007,(700,5000)))
def bundle():t=tt(.2);return nz(wood(.8,.2)*.7+.8*nz(noise(len(t),1200,7000))*env(t,.002,.022))
def clang(p=1.,d=1.1):return nz(modes([(212*p,.8,.35),(437*p,.8,.42),(683*p,.7,.34),(1131*p,.6,.30),(1790*p,.5,.22),(2760*p,.45,.16),(4210*p,.3,.10)],d,.9,.010,(1000,12000)))
def tink(p=1.):return nz(modes([(2450*p,.7,.09),(3900*p,.6,.07),(6100*p,.4,.04)],.3,.3,.002))
def china(p=1.):return nz(modes([(2100*p,.7,.045),(3650*p,.8,.05),(5400*p,.5,.03)],.18,.35,.0015))
def ding():t=tt(1.3);return nz(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/q) for f,a,q in((1318,1,.38),(2637,.4,.22),(3960,.18,.12))))*(1-np.exp(-t/.001))
def beep(f,d=.09):t=tt(d);return nz(np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))*np.minimum(1,np.minimum(t/.004,(d-t)/.012))
def hiss(d,a=.02,dec=.25,lo=2200,hi=13000):t=tt(d);return nz(noise(len(t),lo,hi))*env(t,a,dec)*np.minimum(1,(d-t)/.04)
def brush(d,lo=1200,hi=7000):t=tt(d);return nz(noise(len(t),lo,hi))*np.sin(np.pi*t/d)**1.4
def creak(d,f0,f1,rough=.6):
    """stick-slip: a train of little woody/metal ticks whose rate climbs"""
    t=tt(d);f=f0+(f1-f0)*(t/d)**1.3+4*np.sin(2*np.pi*3.1*t);ph=np.cumsum(f)/SR;p=np.exp(-((ph%1)*9));v=p*(np.sin(2*np.pi*610*t)+.7*np.sin(2*np.pi*1240*t+1)+.5*np.sin(2*np.pi*2310*t))+rough*p*noise(len(t),700,5200);return nz(v)*np.sin(np.pi*np.minimum(1,t/d*1.0))**.35
def motor(d,up):
    t=tt(d);e=np.sin(np.pi*t/d)**.55;f=(120 if up else 112)*(1+.10*e*(1 if up else -.6));ph=2*np.pi*np.cumsum(f)/SR;return nz(np.sin(ph)+.55*np.sin(2.01*ph)+.40*np.sin(4.03*ph)+.22*np.sin(8.05*ph)+.30*nz(noise(len(t),500,2600)))*e
def servo(d,f0=520,f1=820):t=tt(d);f=f0+(f1-f0)*np.sin(np.pi*t/d);ph=2*np.pi*np.cumsum(f)/SR;return nz(np.sin(ph)+.4*np.sin(2*ph)+.3*np.sin(3.02*ph))*np.sin(np.pi*t/d)**.5
def heel():return nz(modes([(410,.7,.016),(930,.7,.012),(2300,.6,.007)],.09,.8,.003))
def sip():
    t=tt(.62);b=.5+.5*np.sin(2*np.pi*np.cumsum(21+16*t)/SR);v=nz(noise(len(t),900,3200))*b**1.4+.45*nz(noise(len(t),3200,8200))*b;return nz(v)*np.minimum(1,t/.05)*np.minimum(1,(.62-t)/.05)*(.55+.45*t/.62)
def crunch():
    t=tt(.24);v=np.zeros(len(t))
    for i in range(13):o=int(rng.uniform(0,.17)*SR);c=nz(noise(int(.02*SR),900,8000))*np.exp(-tt(.02)/.004);v[o:o+len(c)]+=c*rng.uniform(.4,1)
    return nz(v)
# ---------------- what is heard from where
def floor_gain(t,fl):
    """the ear follows the picture: full on the floor being looked at, low elsewhere (0=III,1=II,2=I)"""
    t%=TOTAL
    if VER=='A':
        W=lambda a,b:a<=t<b;act=0 if W(III-.25,T5+1.45) or W(CLUNK+.75,DOWN+.55) else 1 if W(II-.35,III-.25) or W(AT2-.45,AT1-.45) else 2;return 1. if act==fl else .40
    if T5+1.3<=t<CLUNK+.95:return 1.
    if DOWN+.5<=t<FM.PB:return 1. if (AT2-.7<=t<AT1-.45)==(fl==1) and fl<3 and fl>0 else .5
    act=0 if III-.35<=t<AT2-.45 else 1 if II-.45<=t<III-.35 or AT2-.45<=t<AT1-.45 else 2;return 1. if act==fl else .16
def ev(t,v,vol,fl,pan=0.,name=''):put(t,v,vol*floor_gain(t,fl),pan,name)
L_,C_,R_=-.35,.05,.45
# ---------------- I: the press (old clock -> film time)
fs=np.arange(-(TOTAL-LAST),T1+.6,1/240.);ac=np.array([MT.clock(f)[0] for f in fs])
def ft(a):return float(fs[np.argmax(ac>=a)])
CRk=ft(MT.CR);STOPf=float(fs[np.argmax(ac>=MT.STOP-.002)])
if VER=='A':OKW+=[(ft(3.05)-.02,STOPf),(CRk-.01,CRk+.9),(II+.045,II+.055),(III+.045,III+.055),(AT2+.035,AT2+.045),(AT1+.025,AT1+.035),(T5+.39,T5+.66),(CLUNK-.01,CLUNK+2.75),(EAT-.01,WASH+.6)]
last=None
for f,a in zip(fs,ac):                                                    # the ratchet: ten teeth a turn
    if a>=MT.CR:break
    n=math.floor(MT.turn(a)*10)
    if last is not None and n>last:ev(f,tick(rng.uniform(.9,1.1)),.17,2,L_*.6,'ratchet' if n%10==0 else '')
    last=n
for te in(-.86,-.49,-.12,MT.cross(1),MT.cross(2)):                         # stamp, bundle out, bundle down
    x=ft(te);ev(x-.10,wood(.8),.34,2,-.15,'stamp');ev(x-.10,clang(1.5,.25),.10,2,-.15);ev(x,brush(.12),.10,2,0);ev(x+(ft(te+.62)-ft(te)),bundle(),.40,2,.08,'bundle lands')
ev(ft(1.42),creak(max(.3,ft(2.6)-ft(1.42)),16,30),.20,2,L_*.6,'he hangs on the crank')
a0,a1=ft(3.05),STOPf;ev(a0,creak(a1-a0,22,70,.9)*np.linspace(.35,1,int((a1-a0)*SR)),.36,2,-.2,'it jams: strain')
p0=ft(MT.JAM);d_=a1-p0;t=tt(d_);ph=2*np.pi*np.cumsum(500+2100*(t/d_)**2)/SR;ev(p0,(nz(noise(len(t),2500,9000))*.8+.5*np.sin(ph))*(t/d_)**1.6*np.minimum(1,(d_-t)/.006),.24,2,-.1,'pressure climbs')
# the dead stop: nothing at all, then it lets go
ev(CRk,clang(.8,1.3),.95,2,-.1,'BANG');ev(CRk,thud(.9),.80,2,-.1);ev(CRk+.01,hiss(.7,.004,.16,900,12000),.45,2,-.1)
for q,v in((.45,.55),(.75,.30)):x=ft(MT.CR+q);ev(x,clang(1.25,.6),v,2,-.15,'wheel bounces');ev(x,wood(.8),v*.7,2,-.15)
for q in(.34,.47,.55,.70,.83):ev(CRk+q,tink(rng.uniform(.8,1.25)),.13,2,rng.uniform(-.4,.1),'nuts' if q==.34 else '')
ev(ft(7.0),brush(.30,2500,9000),.12,2,-.2,'his one note');ev(ft(8.0),brush(.45,2200,8000),.11,2,0.,'it slips away')
ev(ft(8.70),servo(.28,300,420),.13,2,.1,'robot rolls onto it');ev(ft(9.02),wood(1.4,.12),.18,2,.1)
pr=ft(MT.PRESS);ev(pr-.5,servo(.42),.10,2,.1,'finger');ev(pr,tick(.7),.35,2,.1);ev(pr+.01,beep(1180,.10),.16,2,.1,'lift button')
# ---------------- the lift
def ride(a,b,up,f0,f1,vm=1.):
    v=motor(b-a+.10,up);m=(floor_gain(a,f0)+floor_gain(b,f1))/2;v=v*np.linspace(vm*.4,1,len(v)) if vm<1 else v;put(a-.02,v,.17*vm*max(.6,m),.1,'lift');ev(a,wood(.6),.20,f0,.1);ev(b,thud(1.3),.34,f1,.1,'lift stops')
ride(T1,II,1,2,1);ev(II+.05,ding(),.20,1,.1,'ding II');ride(UP2,III,1,1,0);ev(III+.05,ding(),.20,0,.1,'ding III')
ride(DOWN,AT2,0,0,1,.45);ev(AT2+.04,ding(),.20,1,.1,'ding II');ride(GO1,AT1,0,1,2);ev(AT1+.03,ding(),.18,2,.1,'ding I')
for x,fl in((II,1),(III,0)):[ev(x+.10+.09*i,bundle(),.16*(1-.3*i),fl,.1,'money settles' if i==0 else '') for i in range(3)]
# ---------------- II: the Client
ev(SHEET,servo(.24),.09,1,.1);ev(SHEET+.05,brush(.22,2500,9000),.22,1,0,'contract');ev(SIGN-.02,wood(1.5,.1),.14,1,-.2)
d_=BACK-.15-SIGN-.08;t=tt(d_);ev(SIGN+.08,nz(noise(len(t),2600,8200))*(.25+.75*np.abs(np.sin(2*np.pi*6.2*t))**2),.24,1,-.25,'he signs')
ev(BACK+.08,brush(.16,2500,9000),.24,1,0,'contract back');ev(TUCK+.02,brush(.14,2500,9000),.18,1,.15)
for x in(B1,B2):ev(x,servo(.2,420,560),.06,1,.1);ev(x+.26,bundle(),.42,1,-.1,'his money')
ev(B3,servo(.34,420,640),.08,1,.1);ev(B3+.36,wood(1.7,.1),.30,1,.15,'robot keeps one')
for x in(LIT-.62,LIT-.16):[ev(x+.035*i,tick(1.25),.24,1,-.05,'screwdriver' if i==0 else '') for i in range(5)]
ev(LIT,tick(.6),.38,1,0,'lamp on');t=tt(.55);ev(LIT+.01,nz(np.sin(2*np.pi*100*t)+.8*np.sin(2*np.pi*200*t)+.6*np.sin(2*np.pi*1200*t)+.4*np.sin(2*np.pi*2400*t))*np.exp(-t/.16),.12,1,0)
# ---------------- III: Father
t=tt(.26);ev(BOPEN,nz(noise(len(t),2200,9000)*(.4+.6*np.sign(np.sin(2*np.pi*np.cumsum(70+240*t)/SR))))*np.sin(np.pi*t/.26)**.5,.22,0,-.1,'bag opens')
for x in D:ev(x,servo(.2,420,560),.06,0,.1);ev(x+.27,bundle(),.42,0,-.1,'into the bag')
ev(BSHUT,nz(noise(len(t),2200,9000)*(.4+.6*np.sign(np.sin(2*np.pi*np.cumsum(300-200*t)/SR))))*np.sin(np.pi*t/.26)**.5,.22,0,-.1,'bag shuts')
if VER=='A':ev(T5+.40,brush(.2,900,5000),.20,0,.4);ev(T5+.64,thud(1.6),.95,0,.4,'DECEASED');ev(T5+.64,tick(.6),.6,0,.4)
else:put(T5-.05,thud(1.5),.34,.0,'DECEASED');put(T5-.05,hiss(.25,.004,.06,1800,9000),.12)
# the newsroom's teletype out of the TV: a small box, a small sound
x=T5+(.02 if VER=='B' else .10);i=0
while x<T5+2.35:
    put(x,tick(rng.uniform(1.15,1.45)),(.17 if VER=='B' else .10)*(1-.6*max(0,(x-T5-1.3)/1.05))*rng.uniform(.6,1),.45 if VER=='A' else .1,'teletype' if i==0 else '');i+=1;x+=.062 if i%9 else .21
# ---------------- the clunk climbs the house
ev(T5+.30,servo(.01),0,2);d_=.62;ev(CLUNK-1.12,creak(d_,14,26),.22,2,L_,'he heaves the wheel');ev(CLUNK-.42,brush(.3,500,3000),.16,2,L_)
G=1.
put(CLUNK,clang(.72,1.3),.95,-.25,'CLUNK');put(CLUNK,thud(.8),.95,-.25);put(CLUNK+.03,wood(.7),.4,.4)
put(CLUNK+.18,clang(1.7,.4),.30,-.1,'II shakes');put(CLUNK+.19,wood(1.1),.34,-.1);[put(CLUNK+.21+.05*i,tink(1.2),.12*(1-.15*i),-.05) for i in range(5)]
put(CLUNK+.40,wood(1.5),.24,.4,'III shakes');put(CLUNK+.41,clang(2.2,.3),.12,.4)
for i in range(26):
    q=i*.041;put(CLUNK+.80+q,china(rng.uniform(.94,1.08)),(.85 if VER=='A' else .42)*math.exp(-1.7*q)*rng.uniform(.6,1),-.2,'his cup rattles' if i==0 else '')
[ev(CLUNK+.42+.10*i,bundle(),.24,1,-.1) for i in(0,1)]
put(CLUNK+1.96,sip(),1.5 if VER=='A' else .88,-.15,'SIP');put(CLUNK+2.72,china(.85),.30,-.15,'cup down');put(CLUNK+2.72,wood(1.6,.1),.12,-.15)
# ---------------- Sofia
def steps(a,b,fl,vol,p0=0.,p1=0.,nm='heels'):
    n=math.ceil(a*15/math.pi);first=True
    while n*math.pi/15<b:x=n*math.pi/15;ev(x,heel(),vol,fl,p0+(p1-p0)*(x-a)/(b-a),nm if first else '');first=False;n+=1
steps(AT2-.62,AT2,1,.24,.4,.2)
steps(AT2+.02,AT2+.46,1,.17,.3,.05)
steps(OUT+.06,OUT+.84,2,.32,.05,.4)
ev(OUT+.30,wood(1.9,.08),.20,2,.35,'stairs door');ev(OUT+.32,creak(.2,30,44),.09,2,.35);ev(OUT+1.04,thud(1.5),.48,2,.38,'door shuts');ev(OUT+1.05,tick(.7),.25,2,.38)
up=OUT+(1.75 if VER=='A' else 1.30);end=up+(1.02 if VER=='A' else .92);ev(up,wood(1.9,.08),.30,1,.5);steps(up+.24,end,1,.36,.5,.35,'heels home');ev(up+.84,thud(1.6),.44,1,.5)
v,sr=sf.read(PTH.S2+'/episodes/01-breaking/voices/01b_sofia.wav');v=v if v.ndim==1 else v[:,0];v=nz(v);on=np.argmax(np.abs(v)>.05);v=v[max(0,on-200):];put(EW+.10,v,.86,.05,'EW.','voice')
# ---------------- the prize
ev(STEAM+.02,servo(.30),.11,2,.15,'robot reaches back');ev(GIVE-.06,beep(784,.09),.17,2,.1,'ta-da');ev(GIVE+.04,beep(1175,.20),.19,2,.1)
ev(GIVE+.32,wood(1.3,.14),.30,2,-.05,'portrait in his hand');ev(GIVE+.70,wood(1.8,.08),.18,2,.15);ev(LAST-.08,wood(1.05),.40,2,-.05,'onto the press');ev(LAST-.07,tink(.8),.12,2,-.05)
for q in(0,.26,.52):ev(EAT+q,crunch(),.95 if VER=='A' else .55,2,-.05,'press bites');ev(EAT+q,wood(.7),.42,2,-.05)
ev(WASH,hiss(.8,.03,.26),.46,2,-.25,'steam washes him');ev(WASH+.46,tink(1.5),.20,2,-.3,'gleam');ev(WASH+.58,tink(1.9),.13,2,-.2)
# ---------------- the loading corner: under everything, louder only in the wide
P=TOTAL/12
def lg(t):
    t%=TOTAL
    if VER=='B' and DOWN+.6<=t<FM.PB:return .40
    if VER=='B':return 1. if T5+1.4<=t<CLUNK+.8 else (.30 if floor_gain(t,2)==1 else 0.)
    return .75 if floor_gain(t,2)==1 else .30
for n in range(12):
    z=lambda q,v,vol,pan,nm='':put((n+q)*P,v,vol*lg((n+q)*P)*(.12 if EW-.1<((n+q)*P)%TOTAL<OUT or STOPf-.03<((n+q)*P)%TOTAL<CRk+.5 else 1),pan,nm if n==6 else '','low')
    z(.08,brush(.28,600,3200),.14,.6,'box slides on');z(.20,wood(.75),.20,.55);z(.45,brush(.12,900,4200),.12,.55);z(.72+.205/P,wood(.62),.34,.42,'box drops')
    d_=(LD.GONE-LD.BITE)*P;t=tt(d_);z(LD.BITE,nz(noise(len(t),300,3400))*(.35+.65*(np.sin(2*np.pi*23*t)>0))*np.sin(np.pi*t/d_)**.4,.20,.42,'shredder');[z(LD.BITE+q,crunch(),.26,.42) for q in(.03,.09,.14)]
    d_=LD.RUN;t=tt(d_);ph=2*np.pi*np.cumsum(170+210*t/d_+30*np.sin(2*np.pi*7*t))/SR;pn=.42;z(.93,nz(np.sin(ph)*(.4+.6*np.sin(2*np.pi*7*t)**2)+.35*nz(noise(len(t),500,1800))*np.sin(2*np.pi*7*t)**2)*np.sin(np.pi*t/d_)**.5,.15,pn,'lump in the pipe')
    z(.93+LD.RUN/P,wood(.55),.34,-.1,'press gulps');z(.93+LD.RUN/P+.004,hiss(.16,.004,.04),.09,-.1)
# ---------------- the room: barely there, so that silence is not a dropout
f=np.fft.rfftfreq(N,1/SR);S=np.fft.rfft(rng.normal(size=N))*np.exp(-((f-210)/160)**2);bed=nz(np.fft.irfft(S,N));k_=round(100*TOTAL)/TOTAL;t=np.arange(N)/SR
if VER=='B':bus['bed']+=(bed*.010+.0035*np.sin(2*np.pi*k_*t)+.0025*np.sin(4*np.pi*k_*t))[:,None]
# ---------------- the song
import muzika as MU
sm=lambda x,a,b,w:np.clip((x-a)/w+.5,0,1)-np.clip((x-b)/w+.5,0,1)
t=np.arange(N)/SR;duck=1-.70*sm(t,EW+.05,EW+.62,.03);song=np.zeros((N,2))
if VER=='A':
    song=MU.ring_A(T5+.64,TOTAL,CRk,STOPf,CLUNK,CLUNK+1.96,EW+.10,EAT,WASH);song=song/np.sqrt((song**2).mean())*.150
else:
    LN=MU.lines();AT={'op':6.72,'cl':10.62,'em':T5+.02,'up':0,'nn':CLUNK+.60,'nine':AT2+.42}
    AT['up']=CLUNK-.05-len(LN['up'])/SR
    for k,x in AT.items():
        v=LN[k];d=len(v)/SR;put(x,v*(.095/np.sqrt((v**2).mean())),1.,.0,'ROBOT '+k,'voice');duck*=1-(.62 if k!='nn' else .50)*sm(t,x,x+d,.06);print('robot',k,round(x,2),'-',round(x+d,2))
    x0=PROUD+.10;st=MU.sting(EAT-x0);st=st/np.abs(st).max();i=int(x0*SR);idx=(i+np.arange(st.shape[1]))%N;np.add.at(song,idx,st.T*.60);duck*=1-.4*sm(t,x0,EAT-.02,.1);print('sting',round(x0,2),round(EAT,2))
# ---------------- the neon sign: a starter's tick and a short buzz for each letter; a fizz as it dies
def neon(d,q):
    t=tt(d);v=np.tanh(3*np.sin(2*np.pi*100*t))*.5+.6*np.sin(2*np.pi*200*t)+.5*np.sin(2*np.pi*1200*t)*(np.sin(2*np.pi*100*t)>.3)+.35*nz(noise(len(t),2500,8000));return nz(v*np.exp(-t/q))*np.minimum(1,(d-t)/.02)
for i,x in enumerate(FM.BORN):
    m=.9 if VER=='A' else .8;put(x,tick(1.1+.05*i),.24*m,.05,'neon on' if i==0 else '','voice');put(x+.115,tick(1.4),.13*m,.05,'','voice');put(x+.19,neon(.26,.09),.15*m,.05,'','voice')
put(FM.BLOW+.30,neon(.45,.12),.13,.05,'neon dies','voice')
mix=(bus['fx']+bus['low']+bus['bed'])*duck[:,None]+bus['voice']+song
def peaklim(x,c):
    """look-ahead limiter on a ring"""
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    m=np.abs(x).max(1);gn=np.minimum(1,c/np.maximum(m,1e-9));gn=minimum_filter1d(gn,int(.006*SR),mode='wrap');gn=uniform_filter1d(gn,int(.006*SR),mode='wrap');return x*gn[:,None]
if __name__=='__main__':
    import subprocess,re
    def lufs(x):
        sf.write(PTH.OUT+'/_l.wav',x,SR,subtype='FLOAT');r=subprocess.run(f'ffmpeg -hide_banner -i {PTH.OUT}/_l.wav -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr.split('Summary')[-1];return float(re.search(r'I:\s*(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s*(-?[\d.]+)',r)[1])
    gain=1.
    for _ in range(6):y=peaklim(mix*gain,.77);I,_p=lufs(y);gain*=10**(((-14.5 if VER=='A' else -16.)-I)/20)
    y=peaklim(mix*gain,.77);print(VER,'LUFS,TP',lufs(y),'gain',round(gain,2),'frames',FR);sf.write(PTH.OUT+f'/garsas_{VER}.wav',y,SR,subtype='PCM_24')
    # each named effect against what sounds around it just before
    yy=np.abs(y).max(1);rms=lambda a,b:20*math.log10(np.sqrt((y[np.arange(int(a*SR),int(b*SR))%N]**2).mean())+1e-6)
    for t_,n,v in sorted(LOG):print(f'{t_:6.2f} {n:24s} {rms(t_,t_+.12):6.1f} dB  before {rms(t_-.12,t_-.01):6.1f}')
    # the key sounds and the voice against the song and everything else, each measured alone
    fxo=(bus['fx']+bus['low']+bus['bed'])*duck[:,None];w=lambda x,a,b:20*math.log10(np.sqrt((x[np.arange(int(a*SR),int(b*SR))%N]**2).mean())+1e-6)
    for nm,a,b in(('BANG',CRk,CRk+.35),('CLUNK',CLUNK,CLUNK+.25),('cup',CLUNK+.8,CLUNK+1.3),('SIP',CLUNK+2.0,CLUNK+2.55),('bites',EAT,EAT+.6),('steam',WASH,WASH+.35),('DECEASED',T5+.64 if VER=='A' else T5-.05,T5+.80 if VER=='A' else T5+.02)):print(f'{nm:9s} effect {w(fxo,a,b):6.1f}  song {w(song,a,b):6.1f}  = {w(fxo,a,b)-w(song,a,b):+.1f} dB')
    print('Ew against all else %+.1f dB'%(w(bus['voice'],EW+.12,EW+.45)-w(fxo+song,EW+.12,EW+.45)))
    if VER=='B':[print('robot',k,'%+.1f dB over the rest'%(w(bus['voice'],x,x+len(LN[k])/SR)-w(fxo+song,x,x+len(LN[k])/SR))) for k,x in AT.items()]
