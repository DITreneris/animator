"""Shared props of the money heist, v2 (v1 stays in ../daiktai.py and is not changed).   . /tmp/cv/env.sh; python3 daiktai_v2.py   writes every PNG of this folder
  lamp(k, state, hole, **look)   ON | OFF (hole in the post, glass whole, bulb dark) | BROKEN (hole in the dome, glass broken) | ON_HIT (the post already hit, still burning: for the flicker)
                                 hole: how high over its foot the bullet went into the post, units; look: ln, warm, post, postl, glow, core (film 5's quieter colours)
  light(k)                       its cone and pool, under the lamp, only while it burns
  lamp_state(frame)              frame 0 = the shot, 30 fps, drawn on twos -> dict(state, light, sparks)
  sparks(k, hole, size)             the spark at the post, over the lamp, the same canvas
  bag(k, state)                  dry | wet | lift (the top edge just lifting) | half (the lion partly seen) | gone;  v1's numbers 1 2 3 4 = dry wet half gone;  peel: any stage between, 0..1
  sticker(k, back, wet)          the loose sticker; after the coffee its front is wet, as on the bag
  shadow(k, kind)                the bag's contact shadow: knees | sill | floor | desk; the bag's canvas and foot; under the bag. knees: only inside the sitter (shade_on)
Canvases and anchors are v1's: lamp foot 100,460 of 360x490; bag foot 600,812 of 1200x900. Pictures: float32 BGRA, premultiplied, alpha 0..1."""
import sys; sys.path.insert(0,"/home/claude/ag/heist/serijos/bendri")
from daiktai import *; import daiktai as V1
HERE="/home/claude/ag/heist/serijos/bendri/v2/"; V1.HERE=HERE
# ================================================================ the lamp
def lamp(k=2,state="ON",hole=128,ln=LN,warm=WARM,post=POST,postl=POSTL,glow=(1.,.80,.33),core=(1.,.95,.70)):
    lit=state in ("ON","ON_HIT"); assert state in ("ON","OFF","BROKEN","ON_HIT"),state
    def bullet(c,hx,hy,rays):
        for t,l in rays: c.new_path(); c.move_to(hx,hy); c.line_to(hx+l*math.cos(t*PI),hy+l*math.sin(t*PI)); ink(c,2.4)
        poly(c,[(hx+r*math.cos(t),hy+r*math.sin(t)) for t,r in zip(np.linspace(0,2*PI,10)[:-1],(6.4,5.,6.2,5.2,6.6,4.9,6.1,5.3,5.8))]); tone(c,(.66,.72,.82)); c.new_path(); c.arc(hx-.5,hy-.5,4.2,0,7); tone(c,(.02,.02,.05))
    def f(c):
        c.translate(LFX,LFY); BUTT,ROUND=cairo.LINE_CAP_BUTT,cairo.LINE_CAP_ROUND; edge=warm if lit else postl
        def arm(): c.new_path(); c.move_to(0,-100); c.line_to(0,-402); c.arc(38,-402,38,PI,2*PI); c.line_to(76,-396)
        c.set_line_cap(BUTT); arm(); ink(c,16+2*ln); arm(); ink(c,16,post)
        poly(c,[(3,-112),(8,-112),(8,-366 if lit else -402),(3,-352 if lit else -402)]); tone(c,edge); c.new_path(); c.arc(38,-402,41.5,PI*1.06,PI*1.72); c.set_line_cap(ROUND); ink(c,4,postl)
        poly(c,[(-17,-15),(-17,-103),(-10,-113),(10,-113),(17,-103),(17,-15)]); tone(c,post,ln); poly(c,[(5,-17),(5,-110),(9,-110),(14.5,-102),(14.5,-17)]); tone(c,edge)
        c.new_path(); c.rectangle(-22,-15,44,15); tone(c,post,ln); c.rectangle(6,-12.5,13.5,10); tone(c,edge)
        c.new_path(); c.save(); c.translate(76,-385); c.scale(42,38); c.arc(0,0,1,PI,2*PI); c.restore(); c.save(); c.translate(76,-385); c.scale(42,15.5); c.arc(0,0,1,0,PI); c.restore(); c.close_path(); tone(c,post,ln)
        c.new_path(); c.arc(76,-385,31,PI*1.56,PI*1.83); ink(c,5,postl); ell(c,76,-385,42,15.5); tone(c,(.13,.14,.19),ln)
        if lit: ell(c,76,-384.5,36.5,11.6); tone(c,glow); ell(c,76,-383.5,24,6.6); tone(c,core)
        elif state=="OFF":                                                                 # whole glass, no light: two cold tones, the dark bulb behind it, one reflection
            ell(c,76,-384.5,36.5,11.6); tone(c,(.34,.41,.53)); ell(c,76,-383.5,24,6.6); tone(c,(.22,.27,.37)); c.save(); ell(c,76,-384.5,36.5,11.6); c.clip(); poly(c,[(50,-398),(58,-398),(48,-371),(40,-371)]); tone(c,(.60,.69,.80)); c.restore()
        else:
            ell(c,76,-384.5,36.5,11.6); tone(c,(.055,.065,.11))
            for a,b,d in ((.93,1.10,.46),(1.22,1.44,.70),(1.62,1.80,.52),(-.05,.10,.42),(.24,.40,.60),(.58,.80,.66)):
                q=lambda t,r=1.: (76+36.5*r*math.cos(t*PI),-384.5+11.6*r*math.sin(t*PI)); poly(c,[q(a),q((a+b)/2),q(b),q((a+b)/2+.03,1-d)]); tone(c,(.66,.84,.97),1.7)
            bullet(c,60,-409.5,((.93,10.5),(1.38,7.6),(.02,12),(.42,7.2)))
        if state in ("OFF","ON_HIT"): bullet(c,-.5,-hole,((.42,13),(1.58,13),(.60,9),(1.36,10)))
    return canvas(LW,LH,k,f)
CONE,POOL=(1,.84,.42,.34),(1,.88,.52,.34)
def light(k=2):
    def f(c):
        c.translate(LFX,LFY); R=134; c.new_path(); c.move_to(76-37,-384); c.line_to(76+37,-384); c.line_to(76+R,-4); c.save(); c.translate(76,-4); c.scale(R,19); c.arc(0,0,1,0,PI); c.restore(); c.close_path(); c.set_source_rgba(*CONE); c.fill(); ell(c,76,-4,R,19); c.set_source_rgba(*POOL); c.fill()
    return canvas(LW,LH,k,f)
def lamp_state(frame):
    """30 fps, drawn on twos, frame 0 = the bullet meets the post: 0-1 spark, still burning | 2-3 dark | 4-7 burns again | 8... dark for good"""
    on=frame<2 or 4<=frame<8; return dict(state=("ON" if frame<0 else "ON_HIT" if on else "OFF"),light=on,sparks=0<=frame<2)
def sparks(k=2,hole=128,size=1.):
    def f(c):
        c.translate(LFX-.5,LFY-hole); c.scale(size,size); R=((-.15,34),(.12,20),(.40,38),(.66,21),(.95,32),(1.2,20),(1.42,40),(1.68,20)); P=[]
        for i,(t,r) in enumerate(R): u=(t+R[(i+1)%8][0]+(2 if i==7 else 0))/2; P+=[(r*1.15*math.cos(t*PI),r*1.15*math.sin(t*PI)),(17*math.cos(u*PI),17*math.sin(u*PI))]
        poly(c,P); tone(c,(1.,.83,.28),3); poly(c,[(x*.56,y*.56) for x,y in P]); tone(c,(1.,.98,.84))
        for t,a,l in ((.02,46,12),(.27,40,10),(.80,42,11),(1.06,46,12),(1.30,44,10),(1.56,46,9)):
            for w,col in ((7,INKL),(3.4,(1.,.83,.28))): c.new_path(); c.move_to(a*math.cos(t*PI),a*math.sin(t*PI)); c.line_to((a+l)*math.cos(t*PI),(a+l)*math.sin(t*PI)); ink(c,w,col)
    return canvas(LW,LH,k,f)
# ================================================================ the coffee: the colour of Pam's cup in One Sip v3, thin, uneven, one long run over the sticker
COF,COFL,WET=(.33,.18,.10),(.50,.30,.17),(.075,.215,.135)
# x at the top, half width there, half width at the end, where it ends, how far it wanders, its phase
RUNS=[(258,7,4.2,497,3,0.),(352,12,6,648,6,2.1),(452,6,4,486,2,.4),(548,8,4.6,556,4,.9),(601,6,4,492,2,1.9),(685,15,9.5,783,7,2.6),(722,7,4.4,540,4,.2),(806,10,5.5,604,6,1.2),(852,5,3.6,466,2,2.9)]
LONG=5; ON_ST=(3,LONG,6)                                     # the long one runs over the sticker beside the word, so YES. stays readable; the peeling starts there
EDGES=[[(322,404),(330,426),(354,450),(392,430),(452,432),(498,426),(548,446),(600,428),(640,446),(685,470),(712,446),(744,420),(752,404)],[(778,404),(784,420),(808,442),(836,424),(858,430),(874,418),(880,404)],[(240,404),(245,416),(258,424),(271,414),(277,404)]]
DROPS=[(226,530,6),(268,590,4.5),(308,520,5.5),(858,560,6),(926,486,5),(905,640,4),(752,664,4.5),(470,736,5)]
def run_path(c,x,a,b,y1,w,ph,y0=400):
    n=36; L=[]; R=[]
    for i in range(n+1):
        u=i/n; y=y0+(y1-b*1.2-y0)*u; m=x+w*math.sin(ph+u*(y1-y0)/46)-w*math.sin(ph); h=b+(a-b)*(1-u)**1.7; L.append((m-h,y)); R.append((m+h,y))
    m=(L[-1][0]+R[-1][0])/2; y=L[-1][1]; r=b*1.28; c.new_path(); [c.line_to(*p) for p in L]; c.curve_to(m-r*1.1,y+r*1.2,m-r*.9,y+r*2.3,m,y+r*2.3); c.curve_to(m+r*.9,y+r*2.3,m+r*1.1,y+r*1.2,*R[-1]); [c.line_to(*p) for p in reversed(R)]; c.close_path()
def patch(c,P):
    c.new_path(); c.move_to(*P[0])
    for i in range(1,len(P)-1): mx,my=(P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2; x,y=c.get_current_point(); c.curve_to(x+(P[i][0]-x)*.67,y+(P[i][1]-y)*.67,mx+(P[i][0]-mx)*.67,my+(P[i][1]-my)*.67,mx,my)
    c.line_to(*P[-1]); c.line_to(P[-1][0],385); c.line_to(P[0][0],385); c.close_path()
def coffee(c,ids=None,top=True,w=5.5):
    """outline first, then the colour: one liquid, no lines where the runs meet"""
    Q=[lambda q=q: run_path(c,*q) for i,q in enumerate(RUNS) if ids is None or i in ids]+([lambda P=P: patch(c,P) for P in EDGES] if top else [])+([lambda d=d: ell(c,d[0],d[1],d[2]*.9,d[2]*1.15) for d in DROPS] if top else [])
    for q in Q: q(); ink(c,2*w,INK)
    for q in Q: q(); c.set_source_rgb(*COF); c.fill()
    if top:
        for x,y0,y1 in ((349,462,540),): c.new_path(); c.move_to(x,y0); c.line_to(x-1,y1); ink(c,4,COFL)
def soaked(c):
    """the cloth round the runs, darker where it is wet"""
    c.save(); c.translate(0,6)
    for i,q in enumerate(RUNS): run_path(c,q[0],q[1]+13,q[2]+12,q[3]+12,q[4],q[5]); c.set_source_rgb(*WET); c.fill()
    for P in EDGES: patch(c,P); c.set_source_rgb(*WET); c.fill_preserve(); ink(c,26,WET)
    c.restore()
def disc(c,r=SR): c.new_path(); c.arc(SX,SY,r,0,7); c.close_path()
def wetface(c):
    """the sticker as it lies on the bag (bag's units), the long run and the short ones over it; the wet paper is a little darker beside the run"""
    c.save(); c.translate(SX,SY); face(c); c.restore(); c.save(); disc(c,SR-9); c.clip(); q=RUNS[LONG]; run_path(c,q[0],q[1]+13,q[2]+13,q[3]+12,q[4],q[5]); c.set_source_rgba(.45,.30,.18,.28); c.fill(); c.restore()
    c.save(); disc(c,SR); c.clip(); coffee(c,ON_ST,False); c.restore()
ST={1:"dry",2:"wet",3:"half",4:"gone"}; PEEL=dict(lift=.13,half=.47); TILT=.46
def peeled2(c,u):
    """what let go, from its top edge, hangs folded over the rest: the grey back of the paper"""
    d=SR*(1-2*u); h=math.sqrt(max(SR*SR-d*d,0)); t=TILT; F=.46; rot=lambda: (c.translate(SX,SY),c.rotate(t)); un=lambda: (c.rotate(-t),c.translate(-SX,-SY))
    c.save(); rot(); c.rectangle(-200,-d,400,400); c.clip(); un(); wetface(c); c.restore()
    c.save(); rot(); am=math.acos(max(-1,min(1,d/SR))); low=[(SR*math.sin(a)*.95,-d+(SR*math.cos(a)-d)*F) for a in np.linspace(-am,am,90)]
    c.save(); c.new_path(); c.arc(0,0,SR,0,7); c.clip(); c.rectangle(-200,-d,400,400); c.clip(); poly(c,[(-h,-d)]+[(x+7,y+14) for x,y in low]+[(h,-d)]); c.set_source_rgba(.10,.07,.06,.45); c.fill(); c.restore()
    poly(c,[(-h,-d)]+low+[(h,-d)]); tone(c,BACK,9,INK); c.save(); poly(c,[(-h,-d)]+low+[(h,-d)]); c.clip(); c.rectangle(-200,-d+4,400,18*min(1,h/90)); tone(c,BACKD); c.restore(); c.restore()
def bag(k=1,state="dry",peel=None):
    state=ST.get(state,state); u=PEEL.get(state) if peel is None else peel
    if peel is not None: state="wet" if peel<=0.01 else "gone" if peel>=.99 else "half"
    def f(c):
        body(c)
        if state=="dry": c.save(); c.translate(SX,SY); face(c); c.restore(); return
        c.save(); body_clip(c); soaked(c); c.restore(); coffee(c)
        if state=="wet": wetface(c)
        else:
            disc(c,SR-2); tone(c,G["COLS"]["green"][0],9,WET); lion(c)                                   # under the sticker the cloth stayed clean and dry
            if state!="gone": peeled2(c,u)
        rim(c); straps(c)
    p=canvas(1200,900,k,f)
    if state!="dry": a=canvas(1200,900,k,body)[...,3:]; p=np.dstack([p[...,:3]/np.maximum(p[...,3:],1e-4)*a,a]).astype(np.float32)
    return p
def body_clip(c):
    w,h,t=101,86,-86; X=lambda x,y:(BX+x*BS,BY+y*BS); c.new_path(); c.move_to(*X(-w+13,t+1)); c.line_to(*X(w-13,t+1))
    c.curve_to(*X(w-4,-h*.72),*X(w+9,-h*.42),*X(w+6,-h*.16)); c.curve_to(*X(w+5,-3),*X(w-5,-1.5),*X(w-16,-1.5)); c.line_to(*X(-w+16,-1.5)); c.curve_to(*X(-w+5,-1.5),*X(-w-5,-3),*X(-w-6,-h*.16)); c.curve_to(*X(-w-9,-h*.42),*X(-w+4,-h*.72),*X(-w+13,t+1)); c.close_path(); c.clip()
def sticker(k=1,back=False,wet=False):
    def f(c):
        if back: c.translate(150,150); c.arc(0,0,27*BS-5,0,7); tone(c,BACK,10,INK); c.save(); c.arc(0,0,27*BS-10,0,7); c.clip(); c.rectangle(-150,30,300,150); tone(c,BACKD); c.restore(); return
        c.translate(150-SX,150-SY)
        if wet: wetface(c)
        else: c.translate(SX,SY); face(c)
    return canvas(300,300,k,f)
def lion_alone(k=1):
    """the same lion without the bag, 300x300 units, its middle in the middle: for the club's table or wall"""
    return canvas(300,300,k,lambda c:(c.translate(150-SX,150-SY),lion(c)))
# ================================================================ where the bag touches: one flat tone, hard edge
SHC=(.05,.05,.10)
def shadow(k=1,kind="floor"):
    def f(c):
        if kind=="knees":                                                                          # it sinks between the thighs: deepest over each leg, both legs' inner sides in shade
            c.new_path(); c.move_to(165,690); c.line_to(1035,690); c.line_to(1035,800); c.curve_to(1000,862,880,880,790,856); c.curve_to(720,838,660,846,600,846); c.curve_to(540,846,480,838,410,856); c.curve_to(320,880,200,862,165,800); a=.42
        elif kind=="sill": c.new_path(); c.rectangle(150,800,900,88); a=.55                          # the ledge is seen from its front: a strip along its upper edge
        elif kind=="desk": c.new_path(); c.move_to(170,790); c.line_to(1030,790); c.line_to(1120,888); c.line_to(230,888); a=.42                                              # the top is seen a little from above, light from the left
        else: ell(c,612,812,470,44); a=.62
        c.close_path(); c.set_source_rgba(*SHC,a); c.fill()
    return canvas(1200,900,k,f)
def shade_on(im,lay,figure):
    """a shadow layer on a picture, only where the figure (its alpha on the same picture) is"""
    a=lay[...,3:]*figure[...,None]; return im*(1-a)+lay[...,:3]*figure[...,None]
NAMES2=dict(dry="krepsys_1_sausas",wet="krepsys_2_slapias",lift="krepsys_3_krastas_atsoka",half="krepsys_4_puse",gone="krepsys_5_liutas"); SHAD=dict(knees="seselis_keliai",sill="seselis_palange",floor="seselis_grindys",desk="seselis_stalas")
def write():
    for s in ("ON","ON_HIT","OFF","BROKEN"): [save("zibintas_%s%s.png"%(s,e),lamp(k,s)) for k,e in ((2,""),(6,"_didelis"))]
    for k,e in ((2,""),(6,"_didelis")): save("zibintas_sviesa%s.png"%e,light(k)); save("zibintas_kibirkstis%s.png"%e,sparks(k))
    for s,n in NAMES2.items(): save(n+".png",bag(1,s)); save(n+"_didelis.png",bag(3,s))
    for n,a in (("lipdukas_sausas",{}),("lipdukas_slapias",dict(wet=True)),("lipdukas_nugara",dict(back=True))): save(n+".png",sticker(1,**a)); save(n+"_didelis.png",sticker(3,**a))
    save("liutas.png",lion_alone(1)); save("liutas_didelis.png",lion_alone(3))
    for s,n in SHAD.items(): save(n+".png",shadow(1,s)); save(n+"_didelis.png",shadow(3,s))
if __name__=="__main__": write()
