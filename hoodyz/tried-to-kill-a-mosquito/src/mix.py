"""Original dry performances and spot effects. 1600 samples per frame, 48 kHz stereo."""
from pathlib import Path
import math
import csv
import numpy as np
from scipy import signal
from scipy.io import wavfile

BASE=Path(__file__).resolve().parents[1]
A=BASE/'audio'
R=48000
SPF=R//30
N=480*SPF
tracks={k:np.zeros((N,2),dtype=float) for k in ('voice','insect','foley')}
cues=[]
def load(n):
    sr,x=wavfile.read(A/(n+'.wav'))
    assert sr==R
    if x.ndim==2:x=x.astype(float).mean(axis=1)
    return x/32768.
fx=load('fx')
more=load('hard')
bug=load('buzz')
vo=load('get_it')
def clip(src,head,end,rate=1,fade=.008,out=.03):
    y=src[round(head*R):round(end*R)].copy()
    if rate!=1:
        y=signal.resample(y,round(len(y)/rate))
    n=min(round(fade*R),len(y)//2)
    if n:y[:n]*=np.sin(np.linspace(0,np.pi/2,n))**2
    n=min(round(out*R),len(y)//2)
    if n:y[-n:]*=np.cos(np.linspace(0,np.pi/2,n))**2
    return y
def lay(name,frame,src,db,pan=0,offset=0,track='foley'):
    z=10**(db/20)*src/max(1e-10,np.max(np.abs(src)))
    start=round(frame*SPF+offset*R)
    assert 0<start<N
    if isinstance(pan,tuple):p=np.linspace(*pan,len(z))
    else:p=np.full(len(z),pan)
    stereo=np.stack((z*np.sqrt(1-p),z*np.sqrt(1+p)),axis=1)
    ix=(start+np.arange(len(z)))%N
    tracks[track][ix]+=stereo
    cues.append([name,track,frame,round(start/R,5),round((start+len(z))/R,5),db])
def contact(name,frame,src,a,b,peak,db,pan=0,rate=1,offset=.003,tail=.03):
    lay(name,frame,clip(src,a,b,rate,.001,tail),db,pan,offset-(peak-a)/rate)
def buzz(name,frame,d,vol,pan,part=2.28,rate=1,fade=.033,out=.032):
    cut=clip(bug,part,part+d*rate,rate,fade,out)
    cut=signal.sosfilt(signal.butter(2,[280,6500],fs=R,btype='bandpass',output='sos'),cut)
    lay(name,frame,cut,vol,pan,track='insect')
# Build the wrap as one sound event. Split only when writing to the circular buffer.
buzz('return to nose / wraps at 16 s',461,.865,-13,(.39,-.06),2.13,.91,.08,.08)
contact('eyelids open',9,more,6.359,6.477,6.385,-19,rate=2.2,tail=.042)
buzz('irritated wing twitch',16,.195,-21,-.08,2.52,1.14,.027,.039)
lay('Get it.',42,vo,-6,-.105,offset=.02,track='voice')
lay('focus circles',69,clip(more,.115,1.367,1.59,.01,.036),-16,(.21,-.13))
contact('soft pat',90,fx,7.625,7.894,7.665,-24,-.14,1.59)
buzz('hand escape',109,.308,-12,(-.34,.06),2.449,1.28)
lay('palm wind',117,clip(fx,9.457,9.535,.84,.005,.009),-16,(.18,-.21))
contact('palm slap',120,fx,.126,.343,.215,-4.1,-.22,rate=1.04,offset=.004)
contact('slap body',120,more,6.359,6.613,6.385,-14,-.2,rate=1.16)
contact('wrist retracts',126,fx,1.615,1.762,1.645,-24,-.05,rate=1.20)
buzz('satisfied hover',130,1.48,-18,(.12,-.32),1.69,.963,.134,.09)
lay('pull pillow',165,clip(fx,3.664,4.103,1.25),-20,-.26)
contact('two hands to the clips',177,fx,1.60,1.80,1.645,-22,.07,rate=.77)
buzz('land on seam',178,.376,-19,-.38,2.412,1.15)
contact('yellow latch',184,fx,1.599,1.77,1.645,-9,-.15,rate=1.12)
contact('teal latch',196,fx,2.0,2.175,2.045,-8,.29,rate=.82)
lay('duvet guard',202,clip(fx,3.658,4.085,1.4),-22,-.33)
buzz('pillow to lamp',217,.66,-15,(-.36,.41),2.189,1.2)
lay('A wind',223,clip(fx,.115,.214,.66,.01,.009),-13,-.30)
contact('pillow burst',227,more,1.726,2.28,1.775,-7.2,-.29,1.12)
contact('cloth tearing',227,fx,3.678,4.27,3.74,-11,-.29,1.16,.045)
buzz('lamp to rail',249,.38,-14,(.37,.05),2.47,1.17)
lay('B wind',254,clip(fx,9.457,9.535,.62,.002,.006),-15,.26)
contact('bent metal',258,fx,5.265,5.918,5.30,-6.7,.35,1.035)
contact('bulb pops',258,fx,2,2.131,2.045,-14,.27,.68,.054)
buzz('rail escape',274,.46,-15,(.21,-.13),2.48,1.13)
lay('A wind down',279,clip(fx,.122,.21,.9,.008,.01),-12,.12)
contact('split timber',282,more,4.113,4.587,4.142,-5,.05,rate=1.13)
contact('crack',282,fx,7.135,7.493,7.175,-9,.19,1.27)
contact('bed hits rug',294,fx,7.598,7.904,7.665,-5.7,-.21,1.28,.001,.044)
# Tiny feather touchdown. No additional clues in the decision.
contact('step on glass',345,fx,1.633,1.701,1.645,-23,.1,1.15,.032,.016)
buzz('visor twitch',355,.32,-21,.12,2.489,1.05)
contact('visor / hollow wallop',435,more,6.355,6.929,6.385,-4,.14,.9,.026)
contact('visor / crack',435,fx,9.521,9.692,9.54,-4.4,.15,1.12,.02)
lay('one full turn',439,clip(fx,10.934,12.508,2.32,.006,.09),-13,(.24,-.08))
# Exact quiet over the wreckage and before the strike, including through the lift.
for t in tracks.values():
    for start,end in ((300,345),(390,435)):
        first,last=start*SPF,end*SPF
        t[first-400:first]*=np.linspace(1.,0.,400)[:,None]
        t[first:last]=0.
# Common stereo peak detector with 3 ms lookahead and 63 ms release.
# Circular input keeps the bug's pitch, position and amplitude continuous at the seam.
from scipy.ndimage import maximum_filter1d
def master(y, gain=8.0, ceiling=.746):
    y=y*10**(gain/20)
    p=maximum_filter1d(np.max(np.abs(y),axis=1),int(.006*R)+1,mode='wrap')
    required=np.minimum(ceiling/(1e-8+p),1)
    envelope=np.ones(len(required))
    k=1-np.exp(-1/(.063*R))
    state=1.
    for i,b in enumerate(required):
        state=min(b,state+k*(b-state))
        envelope[i]=state
    return y*envelope[:,None]
def premix(x):
    return 1.32*np.tanh(1.34*x)
standard=premix(sum(tracks.values()))
scale=.8128/np.max(np.abs(standard))
y=master(standard*scale)
fxonly=master(premix(tracks['foley']+tracks['insect'])*scale)
for a,b in [(300,345),(390,435)]:
    assert np.max(np.abs(y[a*SPF:b*SPF]))==0
    assert np.max(np.abs(fxonly[a*SPF:b*SPF]))==0
def write(name,data):
    wavfile.write(A/(name+'.wav'),R,np.int16(np.round(data*32767)))
write('mix',y)
write('effects_only',fxonly)
with (BASE/'review'/'sound.csv').open('w',newline='') as h:
    writer=csv.writer(h);writer.writerow(['source','track','marker_frame','start_s','end_s_unwrapped','peak_db_before_pan'])
    writer.writerows(sorted(cues,key=lambda v:v[2]))
print('Master',y.shape,'peak',round(20*np.log10(abs(y).max()),2),'RMS',round(10*np.log10(np.mean(y*y)),2))
print('Wrap jump',np.max(abs(y[0]-y[-1])),'RMS 2 sample step',np.std(np.diff(np.r_[y[-300:],y[:300]],axis=0)))
