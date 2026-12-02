"""SWEET TOOTH clock: 225 frames = five bars of 3/4 at 120 BPM (45 a bar, 15 a beat). Everything is a function of
the frame c (float allowed: 60 fps renders c = k/2).  The crown lasts as long as the sugar.
Bar 1  (0-44)    the crowning: the crown has landed on 0, the brain swells and glows; the tongue holds the crystal
                 curled; the empty spoon swings home.
Bar 2  (45-89)   the sugar melts; the tongue relaxes flat, its weight presses the lever, the thread pulls the arm
                 back, the rod slides up and lifts the crown off; the brain sags and pales.
Bar 3  (90-134)  craving: the brain throbs; the spoon swings down into the sugar bowl and comes up full.
Bar 4  (135-179) a near-miss: the spoon comes over the tongue and stops short, the tongue twitches, the crown jerks.
Bar 5  (180-224) the delivery: the spoon tips, the crystal drops onto the tongue, the tongue licks (curls), the
                 lever lifts, the arm tips, the rod slides, the crown falls and lands on 0."""
import numpy as np
N=225; BAR=45; BEAT=15
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def wrap(c): return c%N
DROP=104.0           # px the crown comes down to sit on the brain
LEV_MAX=7.0          # degrees the lever lifts on its hinge when the tongue's weight leaves it
SP_DIP=49.0; SP_TONGUE=7.0
CRYS_ON_TONGUE=np.array([600.,1075.])
# ---- the lick: 0 flat .. 1 curled
def lick(c):
    c=wrap(c)
    if c<38: return 1.0
    if c<70: return 1.0-ss((c-38)/32.0)                    # relaxes as the sugar melts
    if 150<=c<166: return 0.22*np.sin(np.pi*(c-150)/16.0)   # a twitch at the near-miss
    if c>=199: return ss((c-199)/11.0)                     # the lick: fast, after the crystal lands (198)
    return 0.0
# ---- the sugar on the tongue: size 1 .. 0 as it melts; None when it is not on the tongue
def crys_scale(c):
    c=wrap(c)
    if c<20: return 1.0
    if c<72: return 1.0-ss((c-20)/52.0)**0.9
    if c>=198: return 1.0
    return 0.0
def crys_fall(c):
    """the crystal between the spoon and the tongue: (t 0..1 of the fall, bounce px) or None"""
    c=wrap(c)
    if 192<=c<198: return ((c-192)/6.0,0.0)
    if 198<=c<204: a=c-198; return (1.0,-7.0*np.exp(-a/1.6)*abs(np.sin(a*1.6)))
    return None
# ---- the lever follows the tongue (its weight leaves it), the arm follows the lever through the taut thread
def lever(c): return LEV_MAX*lick(c)
def arm_tilt(c):
    a=np.radians(lever(c)); rise=170.0*np.sin(a)             # the ring rises; the thread lets the eye rise as much
    return float(np.degrees(np.arcsin(np.clip(rise/201.0,-1,1))))
# ---- the crown: released when the arm tips, it falls under its weight and lands on 0; lifted off in bar 2
def crown_drop(c):
    c=wrap(c)
    if c<6:  return DROP-5.0*np.exp(-c/1.5)*abs(np.sin(c*1.9))      # it rebounds a little off the brain
    if c<48: return DROP
    if c<84: return DROP*(1-ss((c-48)/36.0))                         # the thread draws it up as the tongue relaxes
    if 152<=c<170: return 10.0*np.sin(np.pi*(c-152)/18.0)            # the near-miss: a jerk
    if c>=210: return DROP*((c-210)/15.0)**2                         # falls, accelerating, lands on 225 = 0
    return 0.0
def swell(c):
    c=wrap(c)
    if c<4: return 0.6+0.4*np.sin(np.pi*c/4.0)+0.4*(c<1)              # the squash of the landing
    if c<60: return 0.6*(1-ss((c-30)/30.0))+0.4*np.exp(-(c-4)/6.0)
    if 90<=c<180: return 0.10*(0.5+0.5*np.sin(2*np.pi*(c-90)/15.0))*ss((c-90)/20.0)   # throbs on the beat
    if c>=220: return 0.5*ss((c-220)/5.0)
    return 0.0
def glow(c):
    c=wrap(c)
    if c<50: return 1.0-0.25*ss((c-10)/40.0)
    if c<86: return 0.75*(1-ss((c-50)/36.0))
    if c>=216: return 0.8*ss((c-216)/9.0)                             # rises into the landing
    return 0.0
# ---- the spoon: angle (+ = down) and whether it carries a crystal
def spoon_ang(c):
    c=wrap(c)
    keys=[(0,SP_TONGUE),(10,SP_TONGUE),(32,0.0),(98,0.0),(110,SP_DIP),(118,SP_DIP),(132,-2.0),(136,0.0),
          (146,4.0),(150,3.0),(158,4.5),(172,0.0),(182,0.0),(190,SP_TONGUE+1.0),(196,SP_TONGUE+3.0),(206,SP_TONGUE),(225,SP_TONGUE)]
    us=[k[0] for k in keys]; vs=[k[1] for k in keys]
    i=max(j for j in range(len(us)) if us[j]<=c); j=min(i+1,len(us)-1)
    if us[j]==us[i]: return vs[i]
    t=ss((c-us[i])/(us[j]-us[i])); return vs[i]+(vs[j]-vs[i])*t
def spoon_full(c):
    c=wrap(c); return 113<=c<192                                       # filled at the bottom of the dip, emptied at the tip
def spoon_in_bowl(c):
    c=wrap(c); return 100<=c<126
def spring(c): return 0.8*lick(c)
