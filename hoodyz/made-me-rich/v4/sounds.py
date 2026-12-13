"""Frame-synced stereo cues and a short original motif. Run with numpy and scipy."""
import wave,numpy as np
from scipy.signal import butter,sosfilt
sr=48000
buf=np.zeros((sr*20,2))
rng=np.random.default_rng(413)
def place(f,x,p=0):
 k=round(f*1600);x=x[:len(buf)-k]
 a=(np.asarray(p)+1)*np.pi/4
 buf[k:k+len(x),0]+=x*np.cos(a)
 buf[k:k+len(x),1]+=x*np.sin(a)
def tone(f,h,d,v,j=0,p=0,attack=.004):
 t=np.arange(round(sr*d))/sr
 x=np.sin(2*np.pi*t*(h+.5*j*t))*np.exp(-5*t/d)*np.minimum(1,t/attack)
 place(f,v*x,p)
def noise(f,band,d,v,p=0,a=.01):
 t=np.arange(round(sr*d))/sr
 x=sosfilt(butter(2,band,btype='bandpass',fs=sr,output='sos'),rng.standard_normal(len(t)))
 place(f,x/np.std(x)*v*np.exp(-4*t/d)*np.minimum(1,t/a),p)
def pluck(f,h,v=.16,p=0):
 for r,amp,d in [(1,1,.75),(2,.4,.42),(3.003,.24,.31),(4.1,.07,.2)]:
  tone(f,h*r,d,amp*v,-6*r,p)
 noise(f,[550,2400],.06,.12*v,p,a=.001)
def clink(f,rev=False,p=0):
 for i,h in enumerate(([1230,2000] if rev else [2000,1230])):
  tone(f+3*i,h,.42,.12,0,p);tone(f+3*i,h*1.63,.24,.043,0,p)
  noise(f+3*i,[700,3900],.039,.061,p,a=.001)
def cup(f,p):
 # Same dry resonances on the piggy-bank plug and the final two taps.
 for k,h in [(0,490),(1.6,771),(2.2,1180)]:tone(f+k,h,.25,.115,-260,p)
 noise(f,[410,1500],.12,.1,p,a=.002)
def chop(frame):
 n=frame*1600
 buf[n-480:n]*=np.linspace(1,0,480)[:,None]
 buf[n:]=0
for f,h in [(0,392),(7,523),(18,330),(27,392)]:pluck(f,h,.15,-.15)
cup(36,-.25)
noise(41,[650,4700],.22,.092,-.1,.05)
noise(50,[700,2200],.07,.04,.16,.001)
tone(51,695,.22,.11,900,.3);tone(55,880,.19,.09,-1150,.3)
tone(61,275,.20,.2,900);noise(61,[360,4900],.095,.088,0,.001)
pluck(67,659,.12,.17)
for f,h in [(78,392),(87,523),(96,659),(105,1046)]:
 pluck(f,h,.16)
 pluck(f+1,h/2,.095)
for i,h in enumerate([659,784,1046,1318]):tone(106+i*1.5,h,.53,.077,0,.28-.19*i)
for f in [123,135,150]:
 for i,h in enumerate([262,392,523,659]):pluck(f+i*.7,h,.09,.08*i)
noise(136,[400,1100],.19,.071,a=.076)
noise(141,[790,5600],.165,.17,a=.001)
tone(141,220,.13,.144,-310);tone(142,1590,.42,.066)
chop(162)
for h,v in [(294,.13),(588,.09),(705,.044),(884,.057),(1530,.032)]:
 tone(166,h,2.4,v,0,-.18)
 tone(171,h-.7,2.25,v*.3,0,.28)
noise(175,[200,750],1.45,.013,-.27,.39)
clink(220,p=-.07)
# Phase-continuous engine. Drop to an idle before the robot leans over.
f=np.arange(227*1600)/1600+235
hz=np.interp(f,[235,247,261,274,435,447,461.99],[98,125,55,46,46,90,178])
phase=2*np.pi*np.cumsum(hz+np.sin(.71*f))/sr
x=np.sin(phase)+.61*np.sin(phase*2)+.32*np.sin(phase*3)+.12*np.sin(phase*4)
e=np.interp(f,[235,246,260,273,303,351,434,443,461.99],[0,.077,.103,.049,.032,.018,.019,.123,.068])
place(235,x*e,np.interp(f,[235,264,435,462],[.7,.28,.28,-.45]))
tone(258,647,.23,.041,-1280,.14)
noise(263,[110,560],.22,.072,.15)
for h in [440,554,659,831]:pluck(278,h,.064,.26)
noise(285,[1200,5200],.16,.045,.23)
tone(295,2314,.33,.077,0,.15);tone(295,1510,.39,.05)
for f,h in [(307,392),(314,523),(325,659),(336,784)]:pluck(f,h,.129,-.14)
noise(351,[600,1300],.35,.03,.14,.12)
noise(368,[900,1400],.078,.07,0,.002)
clink(377,True)
for f,h,j in [(400,640,1200),(404,840,-550),(408,695,-940),(412,520,210)]:
 tone(f,h,.135,.108,j,.21)
tone(419,310,.27,.25,-795,-.21)
tone(420,156,.22,.125,-463,-.15)
noise(437,[250,1400],.7,.046,0,.17)
chop(462)
noise(469,[100,1600],.25,.04,0,.04)
clink(479)
for f in range(484,518,2):
 tone(f,140,.07,.075)
 noise(f,[950,3400],.064,.044,a=.002)
for f,h,p in [(496,523,-.28),(506,659,0),(518,784,.28)]:
 tone(f,159,.14,.18,-500,p);pluck(f,h,.158,p)
 noise(f,[400,1200],.08,.08,p,.002)
for f in [518,528,538]:
 for i,h in enumerate([262,392,523,659,784,1046]):
  pluck(f+.42*i,h,.073,.15*(-1)**i)
for f in range(525,548,3):
 tone(f,1200+58*(f-525),.255,.067,0,.44*(-1)**f)
 noise(f,[1800,3900],.16,.033,.33*(-1)**f)
chop(549)
cup(570,.1);cup(582,.1)
with wave.open('full.wav','wb') as wav:
 wav.setparams((2,2,sr,0,'NONE','NONE'))
 wav.writeframes((buf*28300/np.max(np.abs(buf))).astype('<i2').tobytes())
