"""PAYDAY POV, the sound: pov_sound.py <song> <line.wav> <out.wav>. A ring of six bars. Corporate Paradise plays small out of the lift's own speaker; when Sofia's doors fly open the last
chorus-drop lands in full. Effects: garsas.py's kit, all synthesised."""
import payday_paths as PTH,sys,re,math,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfilt,sosfiltfilt
SONG,LINE,OUTW=sys.argv[1:4];SR=48000;rng=np.random.default_rng(1224)
src=open(PTH.SRC+'/garsas.py').read();a=src.index('def tt(d)');b=src.index('def env(t,a,d)');c_=src.index('def modes(');d_=src.index('# ---------------- what is heard');exec(src[a:b]+src[b:src.index('OKW=[]')]+src[c_:d_])
fs_=open(PTH.SRC+'/pov_film.py').read();i=fs_.index('DC1,DC2');exec(fs_[i:fs_.index('GOLD_,LAMP_')])
N_=round(TOT*SR);fx=np.zeros((N_,2));T=np.arange(N_)/SR
def put(t,v,vol,pan=0.):
    ix=(int(t*SR)+np.arange(len(v)))%N_;p=(pan+1)*math.pi/4;np.add.at(fx,ix,(v*vol)[:,None]*np.array([math.cos(p),math.sin(p)])*1.2)
def door(t,d,vol,shut):
    put(t,brush(d+.05,220,1700),vol*.55);put(t,motor(d+.05,not shut),vol*.16)
    if shut:put(t+d-.02,thud(1.15),vol*.9);put(t+d-.01,tick(.7),vol*.35)
# Dad
door(0,.22,.22,0)
for t in(.12,.40,.68,.94):put(t,brush(.085,2200,9000),.20,-.1);put(t+.05,tick(.8),.05)
door(DC1,DC2-DC1,.50,1);door(DO,.22,.34,0);put(DO+.16,china(.95),.17,.1);put(DO+.42,sip(),.20);door(D_END,.28,.24,1)
# the nails: a small click and a glint with each
for k,(t,_) in enumerate(N):
    if k:put(t,tick(1.05+.12*k),.20);put(t+.01,tink(.85+.10*k),.085)
for t,v in((PR1,.34),(PR2,.34),(CALL,.30)):put(t,tick(.62),v);put(t+.015,beep(880 if t<CALL else 660,.10),v*.30)
def travel(a,b,up=False):put(a-.05,motor(b-a+.25,up),.12);put(a,brush(b-a+.1,140,900),.10)
travel(R1,O2);travel(R2,O3);travel(R3,TOT,True)
for t in(O2-.06,O3-.06,OPEN-.05,TOT-.12):put(t,ding(),.13)
# the Client
door(O2,.24,.24,0)
for t in(O2+.24,O2+.44):put(t,creak(.15,26,52,.5),.10,.3)
put(LITT,tick(.9),.26,.3);put(LITT,china(1.3),.07,.3);h=tt(DEAD-LITT);put(LITT,(np.sin(2*np.pi*100*h)+.5*np.sin(2*np.pi*200*h)+.25*np.sin(2*np.pi*400*h))*np.minimum(1,h/.03),.022,.3)
for t,v in((DEAD-.17,.16),(DEAD-.10,.13),(DEAD,.34)):put(t,tick(.75),v,.3)
put(DEAD,thud(1.6),.10,.2);put(BL,tick(2.0),.10,-.05);put(BL+.10,tick(2.3),.09,-.05);door(C_END,.26,.24,1)
# Don
door(O3,.24,.24,0);put(O3+.02,creak(STOP-O3-.02,13,46),.23,.2);put(STOP,clang(1.1,.7),.16,.3);u=0.;k=0
while u<1.45:                                                                # the freed wheel ticks itself to a stop
    put(STOP+u,tick(.95+.05*(k%2)),.17*(1-u/1.7),.35);u+=.045+.10*(u/1.45)**2;k+=1
door(DN_END,.25,.30,1)
put(OUT_+.02,brush(.30,300,1500),.12);put(CALL+.16,brush(.16,400,1800),.10)
door(OPEN,.20,.22,0);door(OPEN+.52,.46,.30,0)
for k,f in enumerate((.8,1.,1.25)):put(OPEN+.10+.07*k,tink(f),.085,-.2+.2*k)
door(SH,.30,.28,1)
# ---- the song: one piece, so the drop falls on the doors
HIT=OPEN+.58;S0=55.85-HIT;y,_=librosa.load(SONG,sr=SR,mono=False,offset=S0-.2,duration=TOT+.6);o=int(.2*SR);m=y[:,o:o+N_].T.copy();x=int(.12*SR);f=np.linspace(0,1,x)[:,None]
m[-x:]=m[-x:]*np.sqrt(1-f)+y[:,o-x:o].T*np.sqrt(f)                              # into its own first beat
mono=m.mean(1);sp=np.tile(mono,3);sp=sosfilt(butter(3,[420,3000],'band',fs=SR,output='sos'),sp)[N_:2*N_];sp=np.tanh(sp*3.2)/3.2;sp=np.stack([sp,sp],1)
def ramp(t,a,b):return np.clip((t-a)/(b-a),0,1)
g=ramp(T,OPEN+.40,HIT)*(1-ramp(T,SH+.02,R3-.02));mid=ramp(T,OPEN,OPEN+.2)*(1-ramp(T,SH+.1,R3))
low=np.tile(m,(3,1));low=sosfiltfilt(butter(2,900,fs=SR,output='sos'),low,axis=0)[N_:2*N_]
closed=np.ones(N_)
music=sp*(.95*(1-g))[:,None]+low*(.40*mid*(1-g))[:,None]+m*(1.0*g)[:,None]
ln,sr=sf.read(LINE);ln=librosa.resample(np.asarray(ln,float),orig_sr=sr,target_sr=SR);ln*=.17/np.sqrt((ln[np.abs(ln)>.02]**2).mean());vo=np.zeros((N_,2));i=int((SAY-.02)*SR);vo[i:i+len(ln)]=ln[:,None]
e=np.convolve((np.abs(vo[:,0])>.004).astype(float),np.ones(int(.12*SR))/int(.12*SR),'same').clip(0,1);music*=(1-.62*e)[:,None]
air=np.tile(noise(N_//2,70,420),2)[:N_];air=air/np.abs(air).max()*.020*(1-g)
mix=music*.62+fx*.9+vo+air[:,None];tp=np.tile(mix,(3,1));tp*=.150/np.sqrt((mix**2).mean());tp=np.tanh(tp*1.12)/1.12*.93;sf.write(OUTW,tp[N_:2*N_],SR,subtype='PCM_24');sf.write(OUTW.replace('.wav','_x3.wav'),tp,SR,subtype='PCM_24')
print('drop at',round(HIT,2),'line',round(len(ln)/SR,2),'peak',np.abs(tp).max().round(3))
