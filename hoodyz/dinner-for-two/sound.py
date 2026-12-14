"""Original temporary instrumental and spot effects. 1600 samples per picture at 48 kHz.
The two + three speech cues stay unvoiced for the cast. This module needs no external audio."""
from pathlib import Path
import math,wave,subprocess,csv,json,re
import numpy as np
from poses import ROW,CHIP_LAND
from math import pi
SR=48000; N=504*1600
gen=np.random.default_rng(12807)
T=np.arange(N)/SR
room=np.zeros((N,2));fx=room.copy();music=room.copy()
OUT=Path('audio');OUT.mkdir(exist_ok=True)
def tt(d):return np.arange(int(d*SR))/SR
def sin(t,f):return np.sin(2*pi*t*f)
def env(t,atk=.003,dec=.1,fade=.02):
    return np.minimum(t/atk,1)*np.exp(-t/dec)*np.minimum((t[-1]-t)/fade,1)
def mix(bus,frame,y,amp=.1,pan=0):
    a=round(frame*1600);y=y[:len(bus)-a]*amp
    bus[a:a+len(y)]+=y[:,None]*np.sqrt([(1-pan)/2,(1+pan)/2])
def noise(t,lo=1200,hi=4000):
    length=len(t)
    h=np.fft.rfftfreq(length,1/SR)
    filt=(h/(h+lo))**3/(1+(h/hi)**5)
    y=np.fft.irfft(np.fft.rfft(gen.normal(size=length))*filt,n=length)
    return y/(y.std()+1e-8)
def ping(f,hz,level=.22,pan=0,d=.12,metal=1):
    t=tt(d*4+.05)
    y=sum(sin(t,hz*r)*np.exp(-t*r**.82/d)*v for r,v in [(1,1),(1.49,.19*metal),(2.719,.32*metal),(4.13,.14*metal)] if hz*r<17000)
    y+=noise(t,800,5400)*.35*np.exp(-t/.008)
    mix(fx,f,y*env(t,.0009,4),level,pan)
def bend(f,a,b,d,level=.15,pan=0,dec=.09):
    t=tt(d);u=t/d
    phi=t*(a+(b-a)*(.95*u-.3*u**2))
    mix(fx,f,(sin(phi,1)+.26*sin(phi,2)+.18*sin(phi,3))*env(t,.003,dec),level,pan)
def dust(f,d,lo,hi,level,pan=0,at=.05,dec=.2):
    t=tt(d)
    y=noise(t,lo,hi)*env(t,at,dec,min(.04,.28*d))
    mix(fx,f,y,level,pan)
def hit(f,hz=210,vol=.16,pan=0):
    bend(f,hz*1.65,hz*.45,.09,vol,pan,.032);dust(f,.062,620,3400,vol*.48,pan,.001,.012)
def chord(frame,tones,amp=.056,d=.45):
    for i,n in enumerate(tones):pluck(frame+i*.23,n,d,amp*(1-i*.04),-.19+i*.13)
def pluck(frame,n,d,amp,pan=0,bass=False):
    f=440*2**((n-69)/12)
    t=tt(d);a1=.19 if bass else .135
    w=t*f*(1+.01*np.exp(-t/.03))
    y=sin(w,1)*.92+.40*sin(w,2.002)*np.exp(-t/.12)+.19*sin(w,3.001)*np.exp(-t/.09)
    y+=.12*noise(t,1400,3000)*np.exp(-t/.011)
    if bass:y+=.21*sin(w,2)
    mix(music,frame,y*env(t,.006 if bass else .003,a1,.055),amp,pan)
def bell(frame,n,level):
    t=tt(.517);f=440*2**((n-69)/12)
    y=sin(t,f)+.27*sin(t,3.97*f)*np.exp(-t/.06)+.16*sin(t,1.008*f)
    mix(music,frame,y*env(t,.003,.138),level,.22)
def dinner(start,scale=1,second=False):
    # A small pizzicato trio in 3/4. The answer trades the top two notes.
    chords=([59,62,66,69],[62,65,69,72],[61,64,67,71]) if second else ([55,59,62,66],[57,60,64,67],[57,60,63,66])
    for b,n in enumerate(([43,38,45] if second else [40,45,38])):
        f=start+b*30
        pluck(f,n,.41,.154*scale,-.03,True)
        chord(f+9.9,chords[b],.072*scale,.29);chord(f+20.1,chords[b][1:],.048*scale,.241)
        for k in (0,10,20):
            t=tt(.082)
            mix(music,f+k,noise(t,3600,7900)*env(t,.003,.023),.027*scale,-.28)
    melody=[(0,79),(7,78),(10,74),(20,71),(30,72),(47,76),(51,79),(60,78),(70,74),(77,71)]
    if second:melody=[(0,71),(7,74),(10,78),(20,81),(31,79),(47,77),(51,76),(60,73),(71,76),(81,79),(90,78)]
    for beat,note in melody:bell(start+beat,note,.099*scale)
    if second:pluck(start+90,38,.44,.111,-.1,True);chord(start+90,[54,57,60,64],.058)
def ramp(a,b):
    v=np.clip((T*30-a)/(b-a),0,1);return v*v*(3-2*v)
def compose():
    # Ventilation under the quiet beats. No public recordings or generated speech.
    for i in range(2):
        room[:,i]=.0013*noise(T,88,910)+.00085*sin(T,120+.028*i)+.00064*sin(T,181)
    dinner(38);dinner(375,.88,True)
    pluck(300,43,.42,.122,-.05,True);chord(309,[59,62,66,69],.048)
    bell(318,78,.065);bell(325,79,.064)
    music[:]*=((1-ramp(117,118))+ramp(299,300)*(1-ramp(330,338))+ramp(374,375)*(1-ramp(471,473)))[:,None]
    for f,h in [(15,1979),(24,2304)]:
        hit(f,470,.13,-.29);ping(f+.15,h,.115,-.26,.034);ping(f+.62,h*.66,.077,-.16,.024)
    for k in range(5):bend(59.45+.73*k,441+41*k,990+51*k,.087,.089,-.24,.037)
    dust(59,.19,620,2400,.032,-.24)
    dust(78.7,.16,2200,7100,.052,-.38,.043,.076);hit(80,380,.088,-.4)
    hit(118,275,.37,.31);ping(118.04,1437,.154,.31,.069);hit(119.4,630,.09,.29)
    dust(152,.225,937,2880,.152,-.17,.094,.138);dust(154,.128,2300,6400,.053,.08,.026,.067)
    ping(157,1813,.128,-.06,.08);hit(157.55,341,.085,-.05)
    bend(184,466,49,.228,.305,-.43,.094);hit(184,180,.204,-.43)
    for f,h in [(194,1661),(202,2217),(208,2637)]:
        ping(f,h,.183,.32,.11);hit(f,h*.27,.125,.32)
    hit(215,232,.171);ping(215,1025,.094,-.08,.054)
    dust(227.57,.14,1800,5444,.09,-.43,.018,.06)
    bend(228,410,760,.076,.085,-.43,.043)
    dust(231,.218,419,2057,.09,-.4,.109,.13)
    hit(236,120,.268,-.47);dust(236,.19,450,1700,.094,-.47,.007,.08)
    hit(247,133,.18,-.43)
    t=tt(26/30);win=np.sin(pi*t/(26/30))**.81
    friction=noise(t,210,1260)*.033+.042*sin(t,151+8*win)+.020*sin(t,234)
    mix(fx,260,friction*win*(.68+.26*sin(t,14)),1)
    for f0 in (260,264,267,269.4,271.5,273.6,276.2,279,282.7):
        hit(f0,205+gen.uniform(-40,40),.091,.12*np.sin(f0*.4))
    hit(286,174,.233,.08);ping(286.15,1077,.079,.12,.076)
    hit(294,134,.263,-.25);bend(294.15,601,293,.148,.150,-.26,.083)
    ping(305,1452,.087,.3,.087);ping(305.55,2217,.043,.27,.11)
    dust(350,.342,560,2025,.026,-.44,.093,.162)
    ping(379,2349,.132,-.27,.125);hit(379,675,.078,-.23)
    hit(406,322,.156,-.35);ping(406.15,1097,.076,-.26,.059)
    for f,k in ((435,1),(459,1.09)):
        # Twelve ridges pass under the RAM. Taps tighten in the middle and spread on release.
        t=tt(14/30)
        mix(fx,f,noise(t,1250,4370)*np.sin(pi*t/(14/30))**1.25,.044*k,-.22)
        for i in range(12):
            u=(np.arccos(1-2*(i+.33)/12)/pi)
            frame=f+14*u
            dust(frame,.039,1400,5951,.079*k,-.24,.001,.013)
            bend(frame,534+130*u,231,.039,.096*k,-.24,.015)
    ping(CHIP_LAND,1567.98,.275,-.19,.175);ping(CHIP_LAND+.06,2349.32,.11,-.19,.116)
    # A short early reflection in the room. Keep the two pauses dry.
    for b in (fx,music):
        for delay,amp in ((1021,.10),(1743,.066),(3011,.041)):
            b[delay:]+=amp*b[:-delay,::-1]
    music[118*1600:300*1600]=0;music[339*1600:375*1600]=0;music[473*1600:]=0
    for b in (music,room,fx):b[:]*=(ramp(0,1)*(1-ramp(501,504)))[:,None]
def write(name,data):
    with wave.open(str(OUT/(name+'.wav')),'wb') as w:
        w.setparams((2,2,SR,N,'NONE','not compressed'))
        w.writeframes((np.clip(data,-1,1)*32766).astype('<i2').tobytes())
def meter(file):
    s=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(file),'-vn','-af','loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,check=True)
    return json.loads(re.search(r'\{[^{}]+\}',s.stderr.decode()).group(0))
def build():
    compose()
    base=music+room+fx
    # Keep recoverable source stems before the listening-copy saturation.
    for name,b in (('room',room),('score',music),('foley',fx)):write(name,b)
    with (OUT/'cues.csv').open('w',newline='') as stream:
        w=csv.writer(stream,lineterminator='\n');w.writerow(['frame','sample','sec','cue'])
        for f,r in ROW.items():
            if r['sound']:w.writerow([f,f*1600,f'{f/30:.6f}',r['sound']])
    target='review/Dinner_for_Two_G4_1.mp4'
    gain=1.5;peak=.754
    for _ in range(4):
        write('mix',peak*np.tanh(base*gain/peak))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i','review/lettered_silent.mp4','-i','audio/mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',target],check=True)
        measured=meter(target)
        print(gain,measured['input_i'],measured['input_tp'])
        loud=float(measured['input_i']);tp=float(measured['input_tp'])
        if -15.75<=loud<=-14.25 and tp<=-1:break
        gain*=10**((-15.1-loud)/18)
        if tp> -1:peak*=10**((-1.4-tp)/20)
    Path('qa/sound.json').write_text(json.dumps(dict(post_AAC=measured,rate=SR,frames=504,sample_count=N,cues=sum(bool(r['sound']) for r in ROW.values()),voiced_lines=0),indent=2))
if __name__=='__main__':build()

