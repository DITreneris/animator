"""SWEET TOOTH clock v2: 225 frames = five bars of 3/4 at 120 BPM (45 a bar, 15 a beat). c may be fractional (60 fps).
Bar 1 (0-44)    the crowning: the crown has landed on 0 and shivers; the tongue savours (rolls on each beat), the
                grains melt from the first beat on a spreading wet shine, the glow pulses; the empty spoon goes home.
Bar 2 (45-89)   the last grains go; the tongue straightens, its weight presses the lever, the thread pulls the arm
                back, the rod slides up and lifts the crown off; the brain sags and pales.
Bar 3 (90-134)  craving: the brain throbs; the spoon swings down into the sugar bowl and comes up with grains.
Bar 4 (135-179) a near-miss: the spoon comes over the tongue and stops short, the tongue twitches, the crown jerks.
Bar 5 (180-224) the delivery: the spoon tips 13 deg and holds, the grains slide off its lip onto the tongue, the
                tongue licks toward them (its tip swings to the sugar), the lever lifts, a warm pulse runs up the
                cord, then the crown falls and lands on 0."""
import numpy as np
N=225; BAR=45; BEAT=15
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def wrap(c): return c%N
DROP=104.0; LEV_MAX=7.0; SP_DIP=49.0; SP_TONGUE=7.0; SP_POUR=20.0
HEAP=np.array([606.,1086.])
# ---- the lick (0 flat .. 1 swung to the sugar)
def _sav(c): return 0.86+0.14*np.cos(2*np.pi*c/BEAT)            # savouring: rolls on each beat, 1.0 on the beat
def lick(c):
    c=wrap(c)
    if c<38: return _sav(c)
    if c<70: return _sav(38)*(1-ss((c-38)/32.0))
    if 150<=c<166: return 0.25*np.sin(np.pi*(c-150)/16.0)
    if c>=199: return ss((c-199)/10.0)
    return 0.0
# ---- the grains: in the spoon from the dip, sliding off at the pour, on the tongue till they melt
rng=np.random.default_rng(11); NG=11
G_SPOON=np.c_[rng.uniform(-30,26,NG),rng.uniform(-20,-2,NG)]              # offsets in the spoon's bowl (unturned)
G_LAND=HEAP+np.c_[rng.uniform(-34,34,NG),rng.uniform(-14,14,NG)]          # where each lands on the tongue
G_SCALE=rng.uniform(0.30,0.48,NG); G_ROT=rng.uniform(-60,60,NG)
G_LEAVE=193+np.sort(rng.uniform(0,5.0,NG))                                 # when each slides off the lip
G_MELT0=4+rng.uniform(0,18,NG); G_MELT1=G_MELT0+rng.uniform(22,40,NG)
G_MELT1[[2,7,9]]=np.array([66,74,80])                                      # three stragglers into bar 2
def grains(c):
    """list of (state, pos or offset, scale, rot, alpha, melt) per grain; state in 'spoon','fall','tongue',None"""
    c=wrap(c); out=[]
    for i in range(NG):
        if 113<=c<G_LEAVE[i]: out.append(('spoon',G_SPOON[i],G_SCALE[i],G_ROT[i],1.0,0.0)); continue
        if G_LEAVE[i]<=c<G_LEAVE[i]+5: out.append(('fall',(c-G_LEAVE[i])/5.0,G_SCALE[i],G_ROT[i]-50*(c-G_LEAVE[i])/5.0,1.0,0.0)); continue
        if c>=G_LEAVE[i]+5 or c<G_MELT1[i]:
            if c>=G_LEAVE[i]+5: m=0.0; sc=G_SCALE[i]; a_=c-G_LEAVE[i]-5; dy=-6*np.exp(-a_/1.5)*abs(np.sin(a_*1.7))+min(a_,20)*0.08
            else:
                m=ss((c-G_MELT0[i])/(G_MELT1[i]-G_MELT0[i])); sc=G_SCALE[i]*(1-0.92*m); dy=1.6+3*m
            if c<G_MELT1[i] or c>=G_LEAVE[i]+5:
                out.append(('tongue',G_LAND[i]+[0,dy],sc,G_ROT[i]-50,1.0-0.5*m,m)); continue
        out.append((None,None,0,0,0,0))
    return out
def wet(c):
    c=wrap(c)
    if c>=199: return 0.5*ss((c-199)/12.0),0.6+0.4*ss((c-199)/26.0)
    if c<60: return 0.5+0.4*ss(c/30.0),1.0+0.5*ss(c/50.0)
    if c<90: return 0.9*(1-ss((c-60)/30.0)),1.5
    return 0.0,1.0
# ---- lever, arm, the pulse, the crown
def lever(c): return LEV_MAX*min(1.0,lick(c)/0.86) if wrap(c)<70 or wrap(c)>=199 else LEV_MAX*lick(c)
def arm_tilt(c):
    a=np.radians(lever(c)); return float(np.degrees(np.arcsin(np.clip(170.0*np.sin(a)/201.0,-1,1))))
def pulse(c):
    c=wrap(c); return (c-204)/9.0 if 204<=c<=213 else None
def crown_drop(c):
    c=wrap(c)
    if c<6:  return DROP-5.0*np.exp(-c/1.5)*abs(np.sin(c*1.9))
    if c<48: return DROP
    if c<84: return DROP*(1-ss((c-48)/36.0))
    if 152<=c<170: return 10.0*np.sin(np.pi*(c-152)/18.0)
    if c>=213: return DROP*((c-213)/12.0)**2                     # released when the pulse reaches the arm
    return 0.0
def shiver(c):
    c=wrap(c); return 2.2*np.sin(c*2.6)*np.exp(-c/2.2) if c<10 else 0.0
def swell(c):
    c=wrap(c)
    if c<4: return 0.75+0.25*np.sin(np.pi*c/4.0)
    if c<60: return (0.55+0.12*np.cos(2*np.pi*c/BEAT))*(1-ss((c-34)/26.0))+0.2*np.exp(-(c-4)/6.0)
    if 90<=c<180: return 0.10*(0.5+0.5*np.sin(2*np.pi*(c-90)/15.0))*ss((c-90)/20.0)
    if c>=218: return 0.6*ss((c-218)/7.0)
    return 0.0
def glow(c):
    c=wrap(c)
    if c<50: return (1.0-0.25*ss((c-10)/40.0))*(0.88+0.12*np.cos(2*np.pi*c/BEAT))
    if c<86: return 0.75*(1-ss((c-50)/36.0))*(0.88+0.12*np.cos(2*np.pi*50/BEAT))
    if c>=213: return 0.88*ss((c-213)/12.0)
    return 0.0
# ---- the spoon
def spoon_ang(c):
    c=wrap(c)
    keys=[(0,SP_TONGUE),(10,SP_TONGUE),(32,0.0),(98,0.0),(110,SP_DIP),(118,SP_DIP),(132,-2.0),(136,0.0),
          (146,4.0),(150,3.0),(158,4.5),(172,0.0),(180,0.0),(188,SP_TONGUE),(190,SP_TONGUE),(193,SP_POUR),(199,SP_POUR),(208,SP_TONGUE),(225,SP_TONGUE)]
    us=[k[0] for k in keys]; vs=[k[1] for k in keys]
    i=max(j for j in range(len(us)) if us[j]<=c); j=min(i+1,len(us)-1)
    if us[j]==us[i]: return vs[i]
    t=ss((c-us[i])/(us[j]-us[i])); return vs[i]+(vs[j]-vs[i])*t
def spoon_in_bowl(c): c=wrap(c); return 100<=c<126
def spring(c): return 0.85*lick(c)
