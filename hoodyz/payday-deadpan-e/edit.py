"""One 16-second take, evaluated at every frame from the performance cues."""
from math import floor
from bisect import bisect_right

NAME = 'Payday-Deadpan-E'
COUNT = 480+24+84   # r2/r3: a 24-frame reaction beat and an 84-frame loop reset (loopback.py)
# Score cue, film frame at 30 Hz. The repeating journeys compress first.
# The grasp stays at unit speed. Eight extra frames let the smile linger.
EDIT = [(0,0),(12,9),(51,35),(62,43),(85,58),(106,73),(127,87),(146,101),
        (151,105),(167,117),(176,123),(183,128),(205,143),(241,163),(252,170),
        (271,183),(289,195),(309,208),(324,220),(333,227),(343,234),(350,239),
        (355,243),(369,254),(380,262),(397,275),(417,291),(426,298),
        (434,304),(451,316),(469,330),(477,336),(513,357),(520,362),
        (543,385),(557,399),(558,400),(561,411),(630+108,480+108)]

def remap(t,pairs):
    i=max(0,min(len(pairs)-2,bisect_right(pairs,(t,float('inf')))-1))
    a,x=pairs[i];b,y=pairs[i+1]
    return x+(y-x)*(t-a)/(b-a)
def frame(t):
    return floor(.5+remap(t,EDIT))
def set_marks(marks):
    # The die and the receiving surfaces make precise contact on a whole frame.
    for t in sorted(set(marks)):
        if t>=520 or t<=0:continue
        n=frame(t)
        if all(x!=t and y!=n for x,y in EDIT):
            EDIT.append((t,n));EDIT.sort()
    assert all(a<c and b<d for (a,b),(c,d) in zip(EDIT,EDIT[1:]))
def cue(n):return remap(n,[(y,x) for x,y in EDIT])
