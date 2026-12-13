import numpy as np,wave
s=44100
buf=np.zeros(s*15)
rng=np.random.default_rng(42)
def a(f,h,d=.16,v=.2,j=0,n=0):
 t=np.arange(int(d*s))/s
 y=(np.sin(2*np.pi*(t*h+t*t*j/2))+n*rng.standard_normal(len(t)))*np.minimum(1,t*280)*np.exp(-4*t/d)*v
 k=int(f*s/30)
 buf[k:k+len(t)]+=y

def pluck(f,h,v=.115):
 t=np.arange(int(s*.65))/s
 y=sum(np.sin(2*np.pi*t*h*i*(1+.005*np.exp(-t*45)))*np.exp(-t*(5+2*i))/i**1.25 for i in range(1,9))
 k=f*1470
 buf[k:k+len(t)]+=y*np.minimum(1,t*900)*v
for i,h in enumerate([392,494,587,784,587,494,440,523,659,880,659,523,392]):
 pluck(2+i*8,h,.064 if i<9 else .089)
 if i%4==0:pluck(2+i*8,h/2,.095)
a(59,150,.9,.13,620,.24)
a(87,102,.14,.18,-200,.2)
a(108,410,.32,.11,-600)
for i,f in enumerate([129,150,171]):
 a(f,1220,.045,.12,0,.4);a(f+1,350+90*i,.26,.08,1800)
 a(f+12,480,.045,.16,-2400,.8);a(f+13,145,.13,.19,-550,.32);a(f+15,728,.053,.08,-500,.65)
 pluck(f+13,523*2**(i/3),.15)
t=np.arange(s*24//30)/s
buf[195*1470:219*1470]+=(np.sin(t*960+2*np.sin(t*61))+.3*np.sin(t*3950)+.33*rng.standard_normal(len(t)))*(.04+.024*np.sin(t*99))*np.sin(t*np.pi/.8)
a(219,180,.14,.19,-600,.4);a(229,105,.24,.05,95,1.3)
a(255,570,.32,.18,-1170);a(277,114,.2,.17,-300)
for f in [266,272]:a(f,782,.047,.045,-1200)
a(259,470,.13,.06,-1330,.04);a(316,193,.63,.1,710);a(345,290,.48,.12,1650)
for i,h in enumerate([784,988,1175]):pluck(356+i*2,h,.10)
pluck(95,1175,.085);pluck(399,1175,.105);a(403,420,.38,.085,-620,.02);pluck(413,147,.22);a(413,210,.48,.15,-275,.04)
a(431,355,.07,.17,-1200,.75);a(433,165,.13,.16,340,.45)
import subprocess as sp
def write(name,data):
 with wave.open(name+'.wav','wb') as w:
  w.setparams((1,2,s,0,'NONE','NONE'));w.writeframes((data.clip(-.98,.98)*32767).astype('<i2').tobytes())
write('effects',buf)
speech=np.zeros_like(buf)
for frame,voice,line,rate in [(4,'rms','One together?',1.05),(43,'slt','Say cheese!',1.08),(364,'slt',"You're in it.",1.00)]:
 open('line.txt','w').write(line)
 data=sp.check_output(['ffmpeg','-loglevel','error','-f','lavfi','-i','flite=voice='+voice+':textfile=line.txt','-af',f'aresample=44100,asetrate={int(rate*s)},aresample=44100,highpass=f=120,acompressor=threshold=0.07:ratio=4:attack=4:release=100','-f','f32le','-'])
 y=np.frombuffer(data,'<f4').astype(float)
 ids=np.where(abs(y)>.006)[0];y=y[max(0,ids[0]-400):ids[-1]+500]
 t=np.linspace(0,1,len(y))
 if voice=='slt':
  # a small parallel delay for a consistent visor voice
  y=y*(.93+.07*np.sin(2*np.pi*51*np.arange(len(y))/s))+.12*np.r_[np.zeros(520),y[:-520]]
  rate_curve=np.interp(t,[0,.35,.64,1],[1,.98,1.05,.94] if frame>300 else [1,.97,1.04,1.09])
 else:
  rate_curve=np.interp(t,[0,.2,.52,.79,1],[1.06,1.01,1.05,1.13,1.22])
 y=np.interp(np.cumsum(rate_curve),np.arange(len(y)),y,right=0)
 y*=.77/max(abs(y))
 print(line,frame,frame+len(y)/1470)
 start=frame*1470;speech[start:start+len(y)]=y
write('dialogue',speech)
write('booth',speech+buf)
import json
open('lip.js','w').write('const lip='+json.dumps([round(min(1,float(np.mean(abs(p)))*7),2) for p in speech.reshape(450,-1)])+';\n')
