"""One 16-second take, evaluated at every frame from the performance cues."""
from math import floor
from bisect import bisect_right

NAME = 'Payday-Deadpan-E'
COUNT = 480+54+84   # r2/r3/r4: reaction beat with the frame (54) and the loop reset (84); r5 recounts it after the ride warp
# Score cue, film frame at 30 Hz. The repeating journeys compress first.
# The grasp stays at unit speed. Eight extra frames let the smile linger.
EDIT = [(0,0),(12,9),(51,35),(62,43),(85,58),(106,73),(127,87),(146,101),
        (151,105),(167,117),(176,123),(183,128),(205,143),(241,163),(252,170),
        (271,183),(289,195),(309,208),(324,220),(333,227),(343,234),(350,239),
        (355,243),(369,254),(380,262),(397,275),(417,291),(426,298),
        (434,304),(451,316),(469,330),(477,336),(513,357),(520,362),
        (543,385),(557,399),(558,400),(561,411),(630+138,480+138)]

# r5: MY AI's lift rides play RIDE_SPEED times faster than in E (cue intervals of
# motion.LOADS: down/dock, up/mid, to_top/top, and the last ride down). Everything
# else keeps E's timing. Built once, before set_marks adds the contact frames.
RIDES=((10,51),(62,85),(106,127),(188,241),(252,271),(289,309),
       (350,375),(383,399),(417,434),(477,513))
RIDE_SPEED=1.3          # r5b: 1.7 also sped up his crank too much (the clock is shared)
def _ride_warp(pairs):
    old=lambda t:remap(t,pairs)
    cuts=sorted(set([a for a,_ in pairs]+[t for r in RIDES for t in r]))
    out=[];n=0.;prev=cuts[0]
    for t in cuts:
        if out:
            d=old(t)-old(prev)
            inside=any(a<=prev and t<=b for a,b in RIDES)
            n+=d/RIDE_SPEED if inside else d
        out.append((t,n));prev=t
    # keep the last section (cue 561 on: the take, the blocks, the reset) frame-exact
    shift=dict(out)[513];shift=round(shift)-shift      # whole frames from the end of the last ride on
    ends={t for r in RIDES for t in r}-{a for a,_ in pairs}
    out=[(t,x+(shift if t>=513 else 0)) for t,x in out]
    # E's own pairs on whole frames (contacts land on frames); the ride ends may stay between frames
    res=[]
    for t,x in out:
        r=x if t in ends else round(x)
        res.append((t,r if (not res or r>res[-1][1]) else round(x,4)))
    return res

def remap(t,pairs):
    i=max(0,min(len(pairs)-2,bisect_right(pairs,(t,float('inf')))-1))
    a,x=pairs[i];b,y=pairs[i+1]
    return x+(y-x)*(t-a)/(b-a)
EDIT=_ride_warp(EDIT)
COUNT=int(round(EDIT[-1][1]))
def frame(t):
    return floor(.5+remap(t,EDIT))
def set_marks(marks):
    # The die and the receiving surfaces make precise contact on a whole frame.
    for t in sorted(set(marks)):
        if t>=520 or t<=0:continue
        n=frame(t)
        same=[i for i,(x,y) in enumerate(EDIT) if x==t]
        if same:
            i=same[0]
            # r5: a pair the ride warp left between frames is moved onto its frame when it fits
            if EDIT[i][1]!=n and EDIT[i-1][1]<n<EDIT[i+1][1]:EDIT[i]=(t,n)
        elif all(y!=n for x,y in EDIT):
            EDIT.append((t,n));EDIT.sort()
    assert all(a<c and b<d for (a,b),(c,d) in zip(EDIT,EDIT[1:]))
def cue(n):return remap(n,[(y,x) for x,y in EDIT])
