"""Original procedural Foley. No music, speech, external samples, or network calls."""
import json,re,subprocess as sp
from pathlib import Path
import numpy as np
import soundfile as sf
from motion import COUNT,STRIKES,LOADS,arrival,COUNTS,frame,VENTS,TAPS
from edit import NAME
from edit import frame as _frame
from loopback import REACT_AT,REACT,HOLD,LENGTH,BOSS,MGR,AI_RIDE,boss_steps,mgr_steps,POUR_STEP,POUR_FALL
from motion import POST
def frame(t):
    # r2/r3: the basement waits through the reaction beat and the reset; its sounds move with it.
    if t<REACT_AT:return _frame(t)
    if t<HOLD-1:return _frame(t+REACT)
    return _frame(t+REACT+LENGTH)

SR=48000
TICK=SR//30
def times(duration):
    return np.arange(round(duration*SR))/SR
class Foley:
    def __init__(self):
        self.mix=np.zeros((COUNT*TICK,2),np.float64)
        self.rng=np.random.default_rng(413)
    def put(self,f,a,pan=0):
        i=round(TICK*f)
        v=np.asarray(a)
        if i<0:v=v[-i:];i=0
        if not len(v) or i>=len(self.mix):return
        n=min(len(v),len(self.mix)-i)
        self.mix[i:i+n]+=v[:n,None]*np.sqrt([1-pan,1+pan])
    def air(self,t,f0=800,width=500):
        v=self.rng.normal(size=len(t))
        bins=np.fft.rfftfreq(len(v),1/SR)
        spectrum=np.exp(-((bins-f0)/width)**2)*(1-np.exp(-(bins/100)**2))
        a=np.fft.irfft(spectrum*np.fft.rfft(v),len(v))
        return a/(a.std()+1.e-10)
    def contact(self,f,kind,vol,pan=0,dur=1.):
        # Aperiodic impact energy into mixed short inharmonic modes.
        modes={
            # r1: a dull coin on wood, no bright game jingle partials.
            'cash':((612,.30,.010),(1005,.25,.016),(1690,.17,.017),(2580,.08,.012)),
            'wood':((140,.78,.032),(273,.46,.028),(431,.26,.026),(1075,.19,.018)),
            'cast':((91,.7,.059),(195,.53,.042),(327,.29,.038),(488,.34,.029),(975,.23,.02),(2010,.15,.024)),
            'cup':((266,.42,.022),(491,.32,.022),(1350,.23,.034),(2775,.33,.044),(3534,.22,.022)),
            'click':((365,.36,.012),(714,.40,.011),(1780,.38,.008),(3059,.35,.006))
        }
        t=times(.29*dur)
        u=t/dur
        v=np.zeros_like(t)
        for hz,g,d in modes[kind]:
            v+=g*np.exp(-u/d)*np.sin(2*np.pi*hz*self.rng.uniform(.997,1.003)*t+self.rng.uniform(-1.5,1.5))
        v+=.59*self.air(t,2800,2100)*np.exp(-u/.0049)
        v+=.29*self.air(t,810,760)*np.exp(-u/.014)
        self.put(f,vol*v*(1-np.exp(-u/.00056)),pan)
    def brush(self,f,length,vol,pan=0,hz=1450):
        t=times(length); k=t/length
        v=self.air(t,hz,hz*.81)*np.sin(k*np.pi)**1.54
        self.put(f,v*vol,pan)
    def lift(self,a,b,up,g=.7):
        t=times((b-a)/30)
        u=t/t[-1]
        env=np.sin(np.pi*u)**.65
        cycles=np.cumsum(114+env*5.2+.65*np.sin(23*t))/SR
        motor=np.sin(2*np.pi*cycles)+.48*np.sin(2*np.pi*cycles*2.013)
        v=env*(.01*motor+.019*self.air(t,520,340)+.008*self.air(t,1470,790))
        self.put(a,v*g*(.85+.15*np.sin(2*np.pi*t*14)))
        self.contact(a,'click',.085*g)
        self.contact(b,'wood',.12*g)
    def grind(self,a,b,strength):
        # A dry leather pull, low bushing chatter, then a short metallic release.
        t=times((b-a)/30)
        u=t/t[-1]
        env=np.sin(np.pi*u)**1.35
        slip=np.cumsum(34+18*np.sin(np.pi*u)**2+15*np.sin(t*21))/SR
        grit=self.air(t,386,233)*(.62+.38*np.cos(2*np.pi*slip))
        tone=np.sin(slip*2*np.pi*3.13)+.52*np.sin(slip*2*np.pi*6.21)
        self.put(a,strength*env*(.042*grit+.015*self.air(t,1460,500)+.025*tone),-.24)
        self.contact(b,'wood',.066*strength,-.28)
    def sip(self,a,b):
        # Two tiny pulls of liquid at the rim. No voice or comic gulp.
        t=times((b-a)/30);u=t/t[-1]
        env=np.sin(np.pi*u)**1.6*(.68+.21*np.sin(29*t)+.11*np.sin(48*t))
        liquid=self.air(t,1060,534)*(.5+.5*np.cos(301*t+np.sin(8*t)))
        self.put(a,env*(.048*liquid+.021*self.air(t,2520,1370)),-.36)
    def accepted(self,f):
        t=times(.221)
        env=(1-np.exp(-t/.0033))*np.exp(-t/.047)
        v=np.sin(2*np.pi*1046.5*t)+.22*np.sin(2*np.pi*2094*t)+.10*np.sin(2*np.pi*3136*t)
        self.put(f,.078*env*v,.04)
    def render(self):
        t=times(COUNT/30)
        room=.0027*self.air(t,274,213)+.0017*self.air(t,1447,935)+.0018*np.sin(2*np.pi*100*t)
        self.put(0,room)
        for i,k in enumerate(STRIKES):
            impact=frame(k) if k>=0 else frame(627)
            self.brush(impact-3,.106,.019,.28,765)
            self.contact(impact,'cast',.155 if i<9 else .133 if i<21 else .218,.24)
            self.contact(impact+.52,'wood',.081,.17)
            self.contact(impact+1.4,'click',.061,.22)
            a=frame(arrival(k))
            self.contact(a,'cash',.116 if i<9 else .098 if i<21 else .162,.02)
            self.contact(a+1.09,'cash',.04,.02,.56)
            if 0<i<len(STRIKES)-1 and STRIKES[i+1]-k<25:
                dt=frame(STRIKES[i+1])-impact
                self.brush(impact+1.3,(dt-1.3)/30,.013,-.17,860)
                self.contact(impact+.58*dt,'click',.039,-.19)
        # One packet, then the weight of the larger loads on the springs.
        for i,l in enumerate(LOADS):
            self.lift(frame(l.down),frame(l.dock),False)
            self.lift(frame(l.up),frame(l.mid),True,.64+.12*i)
            self.lift(frame(l.to_top),frame(l.top),True,.64+.08*i)
            for q in (1,-1):
                a,stop=l.delivery(q);b=frame(stop)
                self.contact(b,'wood',.094+.042*i,q*.27,.92+i*.19)
                if i:self.contact(b+1.1,'cast',.03*i,q*.24,.72)
                for k in range(min(l.count(q)+1,6)):
                    self.contact(b+.57*k+self.rng.uniform(.02,.23),'cash',(.123+.018*i)/(1+.43*k),q*.26)
            self.brush(frame(l.small[1]+1),.177,.022,.34,1620)
            self.contact(frame(l.up-3),'cast',.059)
        # A dry relay in the lift after each order. The first, small load
        # only makes the leather flex. One work stroke gets all the way stuck.
        for t in TAPS:
            self.contact(frame(t+3),'click',.10,-.04,1.18)
            self.contact(frame(t+5),'wood',.066,.13,.81)
        for f,e,g in ((37,46,.31),(182,191,.69),(195,203,.58),
                      (216,223,.36),(353,362,.55),(366,374,1.10),
                      (383,393,1.22),(402,410,1.43),(415,423,1.57)):
            self.grind(max(0,frame(f)),frame(e),g)
        # r1: no steam hiss; the steam puffs are gone from the picture.
        self.contact(frame(196),'cast',.077,.18,1.13)
        self.contact(frame(366),'cast',.165,.26,1.32)
        self.contact(frame(411),'cast',.119,.15,1.38)
        self.brush(frame(427),.39,.022,-.21,843)
        for a,b,q in COUNTS:
            self.brush(frame(a)-1,.10,.018,.35,2540)
            self.contact(frame(b),'wood',.079,.38,.75)
            self.contact(frame(b),'cash',.145 if b<=205 else .107,.38,1.20)
            self.contact(frame(b)+.91,'cash',.044,.36,.64)
        for a,b in ((58,75),(145,161),(174,194),(387,405),(406,423)):
            self.sip(frame(a),frame(b))
        for b in (101,255,478):
            self.contact(frame(b),'cup',.095,-.39)
            self.contact(frame(b)+.66,'wood',.048,-.39)
        self.contact(frame(223),'cup',.054,-.27,.72)
        self.contact(frame(223)+.34,'cash',.071,-.27,.68)
        self.brush(frame(151),.38,.026,-.20,1862)
        self.contact(frame(167),'cash',.091,-.26,.86)
        self.brush(frame(337),.16,.021,-.20,2420)
        self.contact(frame(343),'cash',.106,-.21,.61)
        self.brush(frame(453),.24,.015,-.24,1457)
        self.contact(frame(463),'cash',.054,-.24,.64)
        self.brush(frame(460),.23,.016,-.18,981)
        self.brush(frame(505),.17,.029,.31,1319)
        self.contact(frame(515),'wood',.044,.33,.64)
        self.contact(frame(469),'cash',.083,-.15,.85)
        self.lift(frame(477),frame(513),False,.52)
        self.brush(frame(537),.16,.013,-.09,1309)
        self.contact(frame(543),'cash',.059,-.12,.62)
        # r1: a precise contact, then only the room. No electronic confirmation.
        self.contact(frame(557),'cash',.123,.02,.75)
        self.contact(frame(557)+.73,'click',.084,.02)
        self.brush(frame(596),.19,.013,-.23,1105)
        self.contact(frame(603),'wood',.082,-.22,.7)
        self.brush(frame(605),.552,.016,-.14,737)
        self.contact(frame(617),'click',.062,-.15,.88)
        # r3: the post. The slot opens, the coin drops inside MY AI, the slot shuts.
        self.contact(frame(POST[0]-2),'click',.045,.02,1.1)
        self.contact(frame(POST[1]-3),'cash',.08,.02,.55)
        self.contact(frame(POST[1]+2),'click',.05,.02,.9)
        # r2/r3: the loop reset, one floor at a time, dry and close.
        # r4: the dispenser. Click, the frame slides out, it is set in his palm; later taken back in.
        D=_frame(REACT_AT)
        self.contact(D+1,'click',.06,.02,1.0)
        self.brush(D+2,.26,.016,.0,1309)
        self.contact(D+9,'click',.05,.0,.8)
        self.contact(D+22,'wood',.06,-.14,.6)
        self.brush(frame(590),.12,.012,-.2,1309)           # lifted to the nail
        self.contact(frame(594),'wood',.07,-.22,.6)        # ta-dam: hung
        F=_frame(HOLD+REACT)
        self.lift(F+AI_RIDE[0],F+AI_RIDE[1],True,.6)
        st=boss_steps()
        self.brush(F+st['open'][0],.15,.016,-.30,980);self.contact(F+st['open'][1],'wood',.06,-.30,.8)
        self.contact(F+st['tip'][0],'click',.04,-.28,1.2)              # one fingertip on the top coin
        t0=st['pour']
        for i in range(0,12,2):                                       # the tower pours in, coin after coin
            self.contact(F+t0+(11-i)*POUR_STEP+POUR_FALL,'cash',.07+.006*i,-.30,.55)
        self.contact(F+t0+11*POUR_STEP+POUR_FALL+.5,'wood',.07,-.30,.6)
        self.contact(F+st['small'][0]+8,'cash',.06,-.28,.62)           # the cup-side pile
        self.contact(F+st['shut'][1],'wood',.09,-.30,.75)
        st=mgr_steps()
        self.brush(F+st['open'][0],.12,.013,.30,1050);self.contact(F+st['open'][1],'wood',.05,.30,.85)
        d0=st['drop'][0]
        for k,g in ((7,.09),(9.5,.06)):self.contact(F+d0+k,'cash',g,.30,.62)
        self.contact(F+st['shut'][1],'wood',.075,.30,.8)
        # Small early reflections glue the different mechanisms to the building.
        mixed=self.mix.copy()
        # r3: the building goes quiet while he looks at his one coin, and comes back with the lift.
        n=len(mixed);t=np.arange(n)/SR
        q0,q1=frame(471)/30,frame(498)/30
        quiet=np.clip((t-q0)/.10,0,1)*np.clip((q1-t)/.20,0,1)
        mixed*=(1-.88*quiet)[:,None]
        for d,g in ((.018,.085),(.032,.067),(.057,.044),(.082,.033),(.107,.021)):
            n=round(SR*d);mixed[n:]+=self.mix[:-n,::-1]*g
        mixed[:320]*=np.linspace(0,1,320)[:,None]
        mixed[-550:]*=np.linspace(1,0,550)[:,None]
        return mixed

def measure(path):
    report=sp.run(['ffmpeg','-hide_banner','-nostats','-i',str(path),'-af','ebur128=peak=true',
                   '-f','null','-'],capture_output=True,text=True,check=True).stderr
    return (float(re.findall(r'I:\s+(-?[\d.]+) LUFS',report)[-1]),
            float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',report)[-1]))

def produce(folder):
    stems=Foley().render()
    wav=folder/'effects.wav'
    target=folder/(NAME+'.mp4')
    gain=1.4
    for _ in range(5):
        sf.write(wav,.74*np.tanh(stems*gain/.74),SR,subtype='PCM_24')
        sp.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(folder/'silent.mp4'),'-i',str(wav),
                '-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','224k',
                '-movflags','+faststart',str(target)],check=True)
        lufs,tp=measure(target)
        print('AAC',lufs,'LUFS,',tp,'dBTP')
        if -15.6<=lufs<=-14.6 and tp<=-1:break
        gain*=10**((-15.1-lufs)/19)
    assert -16<=lufs<=-14 and tp<=-1
    return target

