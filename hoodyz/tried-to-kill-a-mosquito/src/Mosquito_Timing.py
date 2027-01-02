"""HOODYZ | MY AI TRIED TO KILL A MOSQUITO
Runtime excerpt from the production plan with an adjusted right arm reach.
Inclusive frames. film.py controls final screen composition, bug path and props.
The picture, editing markers and animation geometry use the same zero-based clock.
"""
import math as m

FPS, N = 30, 480
W,H = 1080,1920
HUMAN, X, FLOOR = 928, 676, 1242
S = HUMAN*.6/464
ARM, TAIL = 255, 78                 # AI grip to head, separation of two grips
HSH = (316,1200)                    # proposed settled Hoody shoulder
H_LINKS = (112,104)                 # seated base rig, local scale 1.0
HAND_OFFSET = 20
EYES_Y, VISOR_Y = FLOOR-280*S, FLOOR-288*S
VO = (42,58,"Get it.")
IMPACTS = (120,227,258,282,435)
SILENT = (300,344)
PREHIT = (390,434)
DUAL = (292,297)
VISOR, FLIP, NOTICE = 345,351,390
REPLAY = 475
# z, stage centre x, stage centre y. N uses Hoody's face space, after the bed drop.
CAMS = {"N":(3.59,280,955),"W":(1.055,534,1076),"P":(1.29,477,982),
        "D":(1.055,534,1076),"R":(1.245,481,972)}
SHOTS = [
 ("S01_Nose",0,35,"N","Extreme close-up","Feet touch. One little knee bends. Hoody snaps awake and crosses his pupils.","Bug looks straight at Hoody. Keep both eye whites and the red belly apart.","Nose contact below eyes. No room visible."),
 ("S02_Request",36,65,"W","Full room","Hoody points beside the insect and whispers. MY AI leans toward him.","Hoody looks right, AI down-left. Keep the fingertip outside the bug.","Torn-to-be pillow, bedside lamp, bed rail, fixed shelf and both folded tools."),
 ("S03_Slap",66,164,"P","Medium pair","Visor scans. Two red rings lock. AI pats the blanket, pulls back, then slaps.","Hoody trusts the pat and closes his eyes. His cheek compresses. AI checks its clean mitt.","Bug leaves early. Screen-left palm meets near cheek. Hold on both reactions."),
 ("S04_Deploy",165,206,"D","Two-shot, both tools","Two folded swatters fan out. Yellow first, turquoise second. Hoody huddles.","AI sights down both handles. Hoody tracks the tips, then uses the pillow as cover.","Keep both hinges, wrists and silhouettes. Bug perches on pillow rim."),
 ("S05_Wreck",207,338,"W","Locked room wide","A bursts pillow. B folds lamp and sticks. A breaks rail. Hoody catches the butt of A.","Hoody loses cover, light, then support. AI checks empty palms. A feather carries the bug down.","Separate shelf holds. Left grip transfers over F292–297. No cut on damage or transfer."),
 ("S06_Choice",339,464,"R","Shared medium, no push","Bug steps onto visor. Hoody raises A. Bug exits. He shows the slap print, then hits the visor. AI spins on its feet.","Both track up-right. The tool lowers. AI smiles. Hoody looks back and points at the cheek print. AI sees the mark and the smile dies. Paddle aims at the visor. Stillness before hit. He shuts his eyes.","Bug, eyes, hinge, grip, cheek print and antenna must read together. Cut only after the spin."),
 ("S07_Return",465,479,"N","Extreme close-up","Bug returns. Feet just touch on F479.","Hoody has given up and shut his eyes. Hold the bug's half lids.","Use the same face-space function as S01. Other damage stays outside the crop.")
]
# Original eleven intervals remain intact, independently of edits.
BEATS = [
 (0,35,"Wake","Smug landing, delayed eye pop","HIS ENEMY"),
 (36,65,"Request","Get it.","HIS ENEMY"),
 (66,119,"Lock","Nod, pat, red rings and draw back","HIS ENEMY"),
 (120,164,"Slap","He takes the hit. AI inspects its palm.","HIS ENEMY"),
 (165,224,"Deploy","Two tools. Hoody hides.","HIS ENEMY"),
 (225,299,"Three misses","Pillow, lamp, rail, transfer","HIS ENEMY"),
 (300,344,"Digital silence","Feathers descend. One has a passenger.","HIS ENEMY"),
 (345,389,"Shared enemy","Visor landing, then label change","HIS ENEMY to THEIR ENEMY at F351"),
 (390,434,"Decision","Lift, escape, reprieve, cheek print, smile dies, freeze, strike","THEIR ENEMY"),
 (435,464,"Whack","Visor contact, spin, sleep","THEIR ENEMY"),
 (465,479,"Return","Same landing at the seam","THEIR ENEMY to HIS ENEMY at F475")
]
# Actor playbook. These are instructions, not a claim that the poses have been drawn.
PLAY = [
 (0,"Lids shut","Outside crop","feet touch"),
 (3,"One eyelid twitches","Outside crop","knees load"),
 (9,"Snap open","Outside crop","still smug"),
 (15,"Cross pupils","Outside crop","half-lidded stare"),
 (27,"One eyebrow climbs","Outside crop","probe taps once"),
 (36,"Point beside bridge","Wake, tip left","stay"),
 (42,"Whisper to right","Follow finger","stay"),
 (59,"Drop hand","Friendly nod","stay"),
 (66,"Sink back","Focus visor","stay"),
 (78,"Release shoulders","Tracking rings tighten","stay"),
 (90,"Close lids in relief","Pat blanket once","stay"),
 (101,"Trust the helper","Rings off, palm rises","prepare exit"),
 (110,"Still trusting","Draw back","lift off"),
 (118,"Hold","Snap toward cheek","clear"),
 (120,"Near cheek squash","Palm contact","safe"),
 (124,"Recoil","Palm rebounds","float"),
 (133,"One eye reopens","Turn palm up","veer left"),
 (151,"Flat stare","Inspect clean palm","descend"),
 (165,"Grip pillow","Reach for two clips","choose pillow"),
 (177,"Raise chin","Close both grips","settle"),
 (184,"Lean away","Fan A open","perch"),
 (196,"Look right","Fan B open","smirk"),
 (205,"Hide behind pillow","Set sights","wait"),
 (212,"Brace","Wind A","bend knees"),
 (217,"Duck","Drive A","take off"),
 (227,"Flinch backward","A bursts pillow","clear A"),
 (231,"Clutch empty case","Recover A","arc to lamp"),
 (237,"Squint right","Aim B","rest on shade"),
 (249,"Look up","Wind B","take off"),
 (258,"Blink in shade","B trapped","clear B"),
 (261,"Grip edge","Still holding B","perch on rail"),
 (262,"Grip edge","Let B go","stay"),
 (274,"Brace on rail","Draw A back","take off"),
 (282,"Drop with bed","Break rail","clear A"),
 (287,"Reach for yellow butt","Hold shaft steady","coast"),
 (292,"Wrap the grip","Share the shaft","meet feather"),
 (295,"Rebound","Hold the grip","settle on feather"),
 (298,"Own A, keep low","Let go","ride down"),
 (300,"Land in wreckage","Back to base","ride down"),
 (312,"Expel one feather silently","Check open hands","ride down"),
 (326,"Look at grip","Happy closed arcs","ride down"),
 (339,"Find red belly","Keep arcs closed","step toward glass"),
 (345,"Spot the target","Unaware","visor contact"),
 (351,"Fingers tighten","Pleased","smug"),
 (366,"Weigh the handle","Keep arcs closed","stay"),
 (382,"Elbow loads, head still","Rest","stay"),
 (390,"Begin lift","Eyes open, see A","stay"),
 (400,"Raise the blade","Brace","lift clear"),
 (406,"Look up","Look up","clear of path"),
 (411,"Lower A","Smile in relief","fly aside"),
 (414,"Turn and look back at visor","Still relieved","hold aside"),
 (416,"Show the slap print","Looks at the cheek","hold aside"),
 (420,"Keep the print shown","Eyes shrink and antenna droops","watch"),
 (422,"Raise A again","Blank stare","watch"),
 (425,"Freeze","Freeze","hold"),
 (433,"Strike","Brace","hold"),
 (435,"Follow through","Contact squash","hold"),
 (438,"Relax grip","Pivot spin","watch"),
 (450,"Let A hang","Decelerate","turn home"),
 (458,"Close lids","Settle","approach"),
 (465,"Sleep","Outside crop","line up"),
 (475,"Sleep","Outside crop","extend feet"),
 (479,"Lids shut","Outside crop","feet touch")
]
# Mix sheet is created from audio cues in mix.py.
# Stage pose keys (F, shoulder degrees, elbow degrees, swatter angle).
# +X is right, +Y down. The lever angle goes clockwise from screen right.
# Elbow stays >= 0 so the forearm lifts outward. A few grips move a short way
# when the old inward fold was the only way to keep the previous hand point.
LEFT = [(0,10,4,0),(68,10,4,0),(90,47,5,0),(93,47,5,0),(108,69,68,0),
 (115,38,113,0),(118,38,113,0),(119,52,93,0),(120,98,8,0),(123,98,8,0),(129,59,76,0),(134,63,70,0),(149,63,70,0),(157,56,60,0),
 (165,0,4.75,0),(177,0,0,-100),(184,120,0,-80),(200,120,20,-90),
 (210,135,10,-80),(217,89,40,-113),(223,91,7,-177),(227,59,18,-197),(230,59,18,-197),
 (241,111,8,-234),(249,116,12,-267),(261,120,0,-267),
 (265,121,5,-305),(269,119,15,-338),(275,119,15,-338),
 (279,100,0,-338),(282,27,18,-327),(297,27,18,-327),(305,0,0,-327),
 (317,0,0,-327),(335,9,10,-327)]
RIGHT = [(0,10,4,0),(151,10,4,0),(165,0,4.75,0),(177,0,0,-82),(181,0,137,-83),(187,20,136,-88),(192,60,85,-92),(196,71,58,-93),
 (203,91,24,-94),(211,94,26,-93),(232,118,13,-80),(244,118,13,-80),(251,106,8,-89),(255,126,70,20),
 (258,120,75,87),(261,120,75,87),(272,0,20.25,87),(315,0,0,87),(337,9,10,87)]
# Stage coordinates of the thorax. A bigger silhouette sits directly on its surface.
# Each hop starts with a quick ascending arc. Rest windows intentionally have identical endpoints.
BUG = [(0,280,978),(109,280,978),(114,398,831),(119,462,790),
 (127,468,750),(139,463,749),(155,228,705),(172,134,756),(182,135,961),
 (191,142,1071),(197,142,1071),(211,142,1021),(216,142,1021),
 (221,411,937),(227,507,699),(231,682,655),(235,840,898),
 (237,870,1049),(248,870,1049),(253,697,1063),(257,578,1115),
 (261,623,1220),(273,623,1220),(277,452,1139),(282,473,828),
 (295,560,677),(300,551,682),(314,466,725),(332,489,760),
 (339,519,773),(342,624,769),(345,676,856),(399,676,856),(403,761,732),(406,714,642),
 (414,790,520),(449,790,520),(456,630,641),(464,402,840),(465,380,872),(475,298,963),(479,280,978)]
# Relative face drop after the bed breaks. The camera follows it only in the final shot.
DROP = 105
def interp(f,seq):
    if f<=seq[0][0]:return seq[0][1:]
    for a,b in zip(seq,seq[1:]):
        if f<=b[0]:
            u=(f-a[0])/(b[0]-a[0])
            u=u*u*(3-2*u)
            return tuple(x+(y-x)*u for x,y in zip(a[1:],b[1:]))
    return seq[-1][1:]

def pt(p,dist,deg):
    r=m.radians(deg)
    return p[0]+dist*m.cos(r),p[1]+dist*m.sin(r)

def arm(x,gy,s,q,pose):
    a=max(0,min(165,pose[0])); b=max(0,min(140,pose[1]))
    a,b=map(m.radians,(a,b))
    return (x+s*q*(72+68*(m.sin(a)+m.sin(a+b))),
            gy+s*(-168+68*(m.cos(a)+m.cos(a+b))))

def hand(f,q,fn=arm):
    a,b,d=interp(f,LEFT if q==-1 else RIGHT)
    return fn(X,FLOOR,S,q,(a,b)),d

BASE,DEG = hand(292,-1)
TWO = pt(BASE,-TAIL,DEG)
TARGET=(X,VISOR_Y)
WANGLE=-39
WHAND=pt(TARGET,-(ARM+TAIL),WANGLE)
# Palm centres. Use Hoody's two-link solve to a wrist 20 px proximal to that centre.
RANGE = [(292,*TWO,33),(366,*TWO,33),(389,*TWO,33),(390,429,1129,32),
 (394,411,1134,-8),(398,416,1099,-69),(402,444,1065,-91),(408,444,1065,-91),
 (414,439,1121,-88),(421,439,1121,-88),(424,490,1000,-55),(432,490,1000,-55),
 (433,462,1040,-50),(434,438,1076,-44),
 (435,*WHAND,WANGLE),(437,*WHAND,WANGLE),(444,440,1137,-29),
 (459,432,1146,14),(479,432,1143,24)]
# Tilt out of the picture plane toward the lens. Project a rigid shaft by cos(pitch).
# The fabric head stays full size in object space. Build the actual foreshortened keys.
def pitch(f,q):
    if q==1:
        return interp(f,[(250,0),(253,75),(254,74),(256,67),(258,0)])[0]
    return interp(f,[(260,0),(264,61),(267,65),(270,0),(390,0),(394,62),(396,65),(398,66),(402,0),(408,0),(414,26),(421,26),(424,0),(441,0),(452,58),(479,58)])[0]
def lever(f,q):
    if f<177:return None
    c=m.cos(m.radians(pitch(f,q)))
    if q==-1 and f>=292:
        x,y,d=interp(f,RANGE)
        return pt((x,y),TAIL*c,d),pt((x,y),(TAIL+ARM)*c,d),d,(x,y)
    grip,d=hand(min(f,261) if q==1 else f,q)
    return grip,pt(grip,ARM*c,d),d,pt(grip,-TAIL*c,d)
def shot(f):return next(r for r in SHOTS if r[1]<=f<=r[2])
def play(f):return next(r[1:] for r in reversed(PLAY) if r[0]<=f)
def label(f):return "THEIR ENEMY" if FLIP<=f<REPLAY else "HIS ENEMY"
def bug(f):
    x,y=interp(f,BUG)
    # Ease the bed correction in while the insect is in flight, avoiding a cut jump.
    return x,y+interp(f,[(449,0),(465,DROP)])[0]
def cam(f):
    k=shot(f)[3]
    z,x,y=CAMS[k]
    return z,x,y+(DROP if f>=465 else 0)
def project(f,p):
    z,cx,cy=cam(f)
    return W/2+z*(p[0]-cx),H/2+z*(p[1]-cy)
def xy(p):
    return ["",""] if p is None else [round(n,3) for n in p]
def tail(f):
    if f<292:return None
    return lever(f,-1)[3]
def armrow(f,q):
    a,b,d=interp(f,LEFT if q==-1 else RIGHT)
    l=lever(f,q)
    # Robot hands in the local upright rig only. The spin needs a separate body transform.
    if f>=438:return [""]*4
    return [round(a,3),round(b,3),*xy(hand(f,q)[0])]
def stickrow(f,q):
    l=lever(f,q)
    if not l:return [""]*6
    return [*xy(l[0]),*xy(l[1]),round(l[2]%360,3),round(pitch(f,q),3)]
def owner(f):
    return ("rack" if f<177 else "AI" if f<292 else "both" if f<=297 else "Hoody",
            "rack" if f<177 else "AI" if f<258 else "AI+lamp" if f<=261 else "lamp")
