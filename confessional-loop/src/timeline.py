"""FULL DISCLOSURE clock: 225 frames = five bars of 3/4 at 120 BPM (45 frames a bar, 15 a beat).
Bar 1 (0-44)   the release: the lattice is open, the brain has lunged, the tap runs, the fist has wrung; the bladder
               empties, the brain sags in relief, the lattice slides shut and clacks on 45.
Bar 2 (45-89)  the refill: a drip down each tube on every beat, the bladder swells a step each time, glows more.
Bars 3, 4      false starts on 90 and 135: the rod lifts, the finger twitches up, the lattice rattles and holds,
               the brain presses at the bars, the fist cranks and springs back (harder in bar 4).
Bar 5 (180-224) it builds: the fist cranks, the finger rises, the lattice starts to give; it slams open on 0.
Everything is a function of the frame; periodic keys use a periodic Catmull-Rom over 225 frames."""
import numpy as np
N=225; BAR=45; BEAT=15
def cyc(keys,c,P=N):
    ks=sorted(keys); us=[k[0] for k in ks]; vs=[k[1] for k in ks]; n=len(ks); c=c%P
    U=us+[us[0]+P]; V=vs+[vs[0]]
    for i in range(n):
        if U[i]<=c<U[i+1] or (i==n-1):
            if not (U[i]<=c<U[i+1]): c2=c+P if c<U[0] else c
            else: c2=c
            t=(c2-U[i])/(U[i+1]-U[i]); p0=V[i-1]; p1=V[i]; p2=V[(i+1)%n]; p3=V[(i+2)%n]
            return 0.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3)
    return vs[0]
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def kick(c,t0,amp,decay=3.5,freq=1.9):
    """a struck spring: zero before t0 (periodic), rings down"""
    a=(c-t0)%N
    return amp*np.exp(-a/decay)*np.sin(a*freq) if a<40 else 0.0
def bump(c,t0,amp,up=2.5,down=6.0):
    a=(c-t0)%N
    if a>60: return 0.0
    return amp*(ss(a/up) if a<up else np.exp(-(a-up)/down))
# ---- drips: one per tube on every beat from 45 to 210; each arrives 9 frames after it leaves the kidney
DRIPS=[45+15*k for k in range(12)]                      # leave at 45..210
ARR=9
def jerk(c,t0,amp):
    a=(c-t0)%N
    if a>30: return 0.0
    if a<3: return amp*ss(a/3.0)
    if a<6: return amp
    if a<9: return amp*(1-ss((a-6)/3.0))
    return kick(c,t0+9,amp*0.08,2.5,2.2)
def blad(c):
    c=c%N
    if c<45:                                            # the release: the fist wrings it empty
        return float(np.interp(c,[0,5,14,26,36,44],[0.10,0.04,-0.06,-0.12,-0.14,-0.14]))
    n=sum(ss((c-(d+ARR))/5.0) for d in DRIPS)           # a step on every arrival
    return -0.14+0.0215*n
def glow(c):
    c=c%N; full=np.clip((blad(c)+0.14)/0.26,0,1)
    pulse=0.10*full*full*(0.5+0.5*np.cos(2*np.pi*(c%BEAT)/BEAT))           # it throbs on the beat when it is full
    return 0.62*full**1.4+pulse+(0.30*np.exp(-c/5.0) if c<45 else 0.0)
def lat(c):
    c=c%N
    if c<28: return 240.0
    if c<45: return 240.0*(1-ss((c-28)/17.0)**1.6)                  # slides shut, accelerating into the clack
    v=kick(c,45,3.0,2.5,2.2)                                          # the clack on 45
    v+=jerk(c,90,45.0)+jerk(c,135,80.0)                               # false starts: it jerks open and the latch snaps it back
    if c>=214: v+=240.0*ss((c-214)/11.0)**1.7*0.84                   # bar 5: it gives (about 195 px at 224), the slam finishes on 0
    return max(v,0.0)
def brain(c):
    c=c%N
    if c<45: return 1.13-0.10*ss(c/30.0)+bump(c,0,0.02,1.5,3)       # lunged, then sags back in relief
    s=1.03-0.03*ss((c-45)/10.0)
    s+=bump(c,90,0.06,3,7)+bump(c,135,0.09,3,7)                     # presses at the bars
    s+=0.012*(0.5-0.5*np.cos(2*np.pi*(c%BAR)/BAR))                  # breathes, once a bar
    if c>=200: s+=0.11*ss((c-200)/25.0)**1.5                          # leans in as it gives
    return s
def bdy(c):
    c=c%N
    return 4.0*ss(c/30.0)*(1-ss((c-40)/10.0)) if c<50 else 0.0       # the sigh: sinks a little, comes back
def bdx(c):
    c=c%N
    return -4.0*(1-ss(c/30.0)) if c<45 else (-4.0*ss((c-205)/20.0) if c>=205 else 0.0)
def rod(c): return 90.0*max(blad(c),0.0)+bump(c,90,2.0,2,5)+bump(c,135,3.0,2,5)
def hand(c):
    c=c%N
    base=1.6*rod(c)
    if c<45: base=max(base,14.0*(1-ss(c/18.0)))
    base+=bump(c,90,10.0,2,7)+bump(c,135,16.0,2,7)
    if c>=205: base=max(base,14.0*ss((c-205)/20.0))
    return base
def crank(c):
    c=c%N
    v=0.0
    if c<45: v=-20.0*(1-ss(c/16.0))+kick(c,16,3.0,4,1.2)            # wrung on the release, springs back
    v+=-(bump(c,87,18.0,3,8))-(bump(c,132,26.0,3,8))                # the fist cranks before each false start
    if c>=45: v+=-3.0*np.sin(np.pi*((c-45)%BEAT)/BEAT)**2             # nervous: a small wring on every beat
    if c>=196: v+=-20.0*ss((c-196)/29.0)**1.3                        # and hard into the trip
    return v
def tap(c):
    c=c%N
    if c<26: return 25.0
    if c<40: return 25.0*(1-ss((c-26)/14.0))
    if c>=221: return 25.0*ss((c-221)/4.0)
    return 0.0
def flow(c):
    c=c%N
    if c<24: return 1.0
    if c<34: return 1-ss((c-24)/10.0)
    if c>=221: return 0.75*ss((c-221)/3.5)                          # the first spurt comes as the tap turns, before 0
    return 0.0
def light(c):
    """the whole niche on the release: a flash that rises into the bar line over the last 4 frames, never a jump"""
    c=c%N
    return 0.05*np.exp(-c/6.0) if c<45 else (0.05*ss((c-221)/4.0) if c>=221 else 0.0)
def drip_pos(c):
    """for each tube, the positions (0..1 along the tube) of drips in flight"""
    c=c%N; out=[]
    for d in DRIPS:
        a=c-d
        if 0<=a<=ARR+2: out.append(min(a/ARR,1.0))
    return out
def kidney(c):
    c=c%N; return sum(bump(c,d-2,0.03,2,4) for d in DRIPS)         # a squeeze as each drip leaves
