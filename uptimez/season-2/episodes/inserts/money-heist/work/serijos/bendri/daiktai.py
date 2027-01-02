"""Shared props of the money heist (films 2 to 5): the street lamp and the bag in its four states. Vector, so every size is sharp.
  . /tmp/cv/env.sh; python3 daiktai.py            writes every PNG of this folder
  lamp(k, lit, hole)      the lamp of film 1's street (fpv_ref_gatve.png, street_run.webm), 445 units high at k=1 (Going Down's street: a man is 172)
  light(k)                its flat cone and pool, the same canvas: lies UNDER the lamp, goes away together with the light
  bag(k, state, peel)     1 YES.  2 wet with coffee  3 the sticker half off  4 the lion; canvas 1200x900 units, the same as ep4/src/bag_yes.png
  sticker(k, back)        the sticker alone, for its fall
Pictures are float32 BGRA, premultiplied, alpha 0..1: what stick / _st / put of the heist code take. Nothing outside this folder is edited.
Anchors, in units of the canvas (times k): lamp foot LFX,LFY, its glass LGX,LGY; bag foot 600,812; sticker and lion SX,SY, radius SR."""
import re,math,cairo,cv2,numpy as np
HERE="/home/claude/ag/heist/serijos/bendri/"; INK=(.16,.11,.09); INKL=(.09,.05,.06); PI=math.pi
def canvas(w,h,k,fn):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(round(w*k)),int(round(h*k))); c=cairo.Context(s); c.scale(k,k); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); fn(c); s.flush()
    a=np.ndarray((s.get_height(),s.get_width(),4),np.uint8,s.get_data()).astype(np.float32); return np.dstack([a[...,:3],a[...,3]/255]).astype(np.float32)
def save(name,p): a=p[...,3:]; c=np.where(a>0,p[...,:3]/np.maximum(a,1e-4),0); cv2.imwrite(HERE+name,np.dstack([c,a*255]).clip(0,255).round().astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,9])
def ink(c,w,col=INKL): c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
def tone(c,col,w=0,line=INKL): c.set_source_rgb(*col); (c.fill_preserve(),ink(c,w,line)) if w else c.fill()
def poly(c,P): c.new_path(); [c.line_to(*p) for p in P]; c.close_path()
def ell(c,x,y,rx,ry,a=0,b=2*PI): c.save(); c.translate(x,y); c.scale(rx,ry); c.arc(0,0,1,a,b); c.restore()
# ================================================================ the lamp
LW,LH,LFX,LFY=360,490,100,460; LGX,LGY=LFX+76,LFY-385             # canvas; the foot's middle; the middle of its glass
POST,POSTL,WARM=(.185,.205,.275),(.33,.38,.49),(.93,.66,.34); LN=5
def lamp(k=2,lit=True,hole="dome"):
    """hole: dome (he shoots up into it) | post (Tomas's clip: the barrel is level, 116 units over the ground, so the bullet meets the post)"""
    def f(c):
        c.translate(LFX,LFY)
        def arm(): c.new_path(); c.move_to(0,-100); c.line_to(0,-402); c.arc(38,-402,38,PI,2*PI); c.line_to(76,-396)
        c.set_line_cap(cairo.LINE_CAP_BUTT); arm(); ink(c,16+2*LN); arm(); ink(c,16,POST)                        # post and arm, one pipe
        c.set_line_cap(cairo.LINE_CAP_ROUND); edge=WARM if lit else POSTL
        c.save(); arm(); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_BUTT); c.restore()
        poly(c,[(3,-112),(8,-112),(8,-366 if lit else -402),(3,-352 if lit else -402)]); tone(c,edge)            # the side that faces the light: a second tone with a hard edge
        c.new_path(); c.arc(38,-402,41.5,PI*1.06,PI*1.72); ink(c,4,POSTL)                                          # the arm's upper light
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        poly(c,[(-17,-15),(-17,-103),(-10,-113),(10,-113),(17,-103),(17,-15)]); tone(c,POST,LN); poly(c,[(5,-17),(5,-110),(9,-110),(14.5,-102),(14.5,-17)]); tone(c,edge)
        c.new_path(); c.rectangle(-22,-15,44,15); tone(c,POST,LN); c.rectangle(6,-12.5,13.5,10); tone(c,edge)
        dome=lambda: (c.new_path(),c.save(),c.translate(76,-385),c.scale(42,38),c.arc(0,0,1,PI,2*PI),c.restore(),c.save(),c.translate(76,-385),c.scale(42,15.5),c.arc(0,0,1,0,PI),c.restore(),c.close_path())
        dome(); tone(c,POST,LN); c.save(); dome(); c.clip(); ell(c,70,-371,36,40,PI,2*PI); c.restore()
        c.new_path(); c.arc(76,-385,31,PI*1.56,PI*1.83); ink(c,5,POSTL)                                            # one light stroke on the dome
        ell(c,76,-385,42,15.5); tone(c,(.13,.14,.19),LN)
        if lit: ell(c,76,-384.5,36.5,11.6); tone(c,(1.,.80,.33)); ell(c,76,-383.5,24,6.6); tone(c,(1.,.95,.70))
        else:
            ell(c,76,-384.5,36.5,11.6); tone(c,(.055,.065,.11))
            for a,b,d in ((.93,1.10,.46),(1.22,1.44,.70),(1.62,1.80,.52),(-.05,.10,.42),(.24,.40,.60),(.58,.80,.66)):   # teeth of glass left in the rim
                q=lambda t,r=1.: (76+36.5*r*math.cos(t*PI),-384.5+11.6*r*math.sin(t*PI)); poly(c,[q(a),q((a+b)/2),q(b),q((a+b)/2+.03,1-d)]); tone(c,(.66,.84,.97),1.7)
            hx,hy=(60,-409.5) if hole=="dome" else (-.5,-128)                # dome: where the bullet left, on the arm's side; post: just over the collar
            for t,l in (((.93,10.5),(1.38,7.6),(.02,12),(.42,7.2)) if hole=="dome" else ((.42,13),(1.58,13),(.60,9),(1.36,10))): c.new_path(); c.move_to(hx,hy); c.line_to(hx+l*math.cos(t*PI),hy+l*math.sin(t*PI)); ink(c,2.4)
            poly(c,[(hx+r*math.cos(t),hy+r*math.sin(t)) for t,r in zip(np.linspace(0,2*PI,10)[:-1],(6.4,5.,6.2,5.2,6.6,4.9,6.1,5.3,5.8))]); tone(c,(.66,.72,.82)); c.new_path(); c.arc(hx-.5,hy-.5,4.2,0,7); tone(c,(.02,.02,.05))
    return canvas(LW,LH,k,f)
def light(k=2):
    def f(c):
        c.translate(LFX,LFY); R=134; poly(c,[(76-37,-384),(76+37,-384),(76+R,-4),(76-R,-4)]); c.set_source_rgba(1,.80,.40,.20); c.fill(); ell(c,76,-4,R,19,0,PI); c.set_source_rgba(1,.80,.40,.20); c.fill(); ell(c,76,-4,R,19); c.set_source_rgba(1,.84,.48,.30); c.fill()
    return canvas(LW,LH,k,f)
# ================================================================ the bag: the closed bag of props/bag_sheet_v3.py, drawn by its own source, with its own lion
SRC="/home/claude/animator/uptimez/season-2/props/bag_sheet_v3.py"
class K_:
    def __init__(s,c): s.c=c
G=dict(math=math,cairo=cairo,INK=INK,GOLD=(.90,.72,.26),VELVET=(.45,.07,.15),VELVET_D=(.31,.04,.10)); _t=open(SRC).read()
exec("\n".join(l for l in _t.split("\n") if re.match(r"(COLS|STRAP|Wb, Hb) ",l)),G)
for n in ("lion_mark","bag"): exec(re.search(r"^def %s\(.*?(?=^\S)"%n,_t,re.S|re.M).group(0).replace("for shade in (True, False)","for shade in (False,)"),G)     # without its faint ground shadow: the films cut that off anyway
BX,BY,BS=600,800,4.6; SX,SY,SR=600,BY-86*.42*BS,27*BS              # the sticker's middle and radius, as measured on bag_yes.png
def body(c): G["club_mark"]=lambda *a,**k: None; G["bag"](K_(c),BX,BY,BS,"closed","green")
def straps(c):
    """the near handle again, over the coffee"""
    c.save(); c.translate(BX,BY); c.scale(BS,BS); h=86
    for col,l in ((INK,11),(G["STRAP"],7)): c.new_path(); c.move_to(-44,-h*.45); c.line_to(-44,-h); c.curve_to(-44,-h-12,44,-h-12,44,-h); c.line_to(44,-h*.45); ink(c,l,col)
    c.restore()
def lion(c): c.save(); c.translate(SX,SY); c.scale(BS,BS); G["lion_mark"](c); c.restore()      # 1.00 here, 1.12 on the sheet: only so can the sticker cover its whole mane
CREAM,BACK,BACKD=(.973,.961,.933),(.86,.83,.75),(.69,.655,.57); COF,COFL=(.545,.315,.155),(.80,.545,.31)
def face(c):
    """the sticker's front, its middle on 0,0 (fitted to bag_yes.png, error under 1 of 255)"""
    u=BS; c.save(); c.rotate(-.0984); c.new_path(); c.arc(0,0,27*u,0,7); c.set_source_rgb(*INK); c.fill(); c.arc(0,0,25*u,0,7); c.set_source_rgb(*CREAM); c.fill()
    for a,b,col in ((PI*.5,PI*1.5,(.137,.318,.682)),(-PI*.5,PI*.5,(.863,.149,.169))): c.new_path(); c.arc(0,0,21.5*u,a,b); ink(c,4*u,col)
    c.select_font_face("Lilita One"); c.set_font_size(17*u); e=c.text_extents("YES."); c.move_to(-e.width/2-e.x_bearing-.31*u,-e.height/2-e.y_bearing); c.set_source_rgb(*INK); c.show_text("YES."); c.restore()
# the coffee: x of each run, half its width, where it ends; it came from above
RUN=[(258,25,566),(330,20,508),(449,18,606),(560,23,580),(632,18,556),(748,18,596),(856,25,590),(924,17,512)]; VAL=445
DRY={3:(560,23,505),4:(632,18,499)}                        # the two runs over the sticker, once it is off
def runs(c,on=True,top=412):
    L=[q if on else DRY.get(i,q) for i,q in enumerate(RUN)]; c.new_path(); c.move_to(L[0][0]-L[0][1],top)
    for i,(x,r,y) in enumerate(L):
        c.line_to(x-r,y-r); c.arc_negative(x,y-r,r,PI,0)
        if i+1<len(RUN): x2,r2,_=RUN[i+1]; a,b=x+r,x2-r2; q=(b-a)/2; z=min(q,34); c.line_to(a,VAL+z); c.curve_to(a,VAL-z*.33,b,VAL-z*.33,b,VAL+z)
    c.line_to(RUN[-1][0]+RUN[-1][1],top); c.close_path()
def coffee(c,on_sticker):
    """on the cloth, and in state 2 over the sticker's upper edge; the place under the sticker stays clean"""
    runs(c,on_sticker); tone(c,COF,11,INK)
    for x,y0,y1 in ((247,432,530),(322,432,476),(441,460,570),(549,432,538 if on_sticker else 480),(846,432,550)): c.new_path(); c.move_to(x,y0); c.line_to(x,y1); ink(c,8,COFL)
    for x,y,r in ((318,604,13),(232,650,9),(842,668,14),(944,600,9),(884,722,8)): ell(c,x,y,r,r*1.2); tone(c,COF,7,INK)
def rim(c):
    """the top edge's ink again, over the coffee"""
    c.new_path(); c.move_to(BX-89*BS,BY-86*BS); c.line_to(BX+89*BS,BY-86*BS); ink(c,3*BS,INK)
def peeled(c,u,t=.50,F=.38):
    """u 0..1: how much of the sticker has let go, from its upper right; what let go hangs folded over the rest"""
    d=SR*(1-2*u); h=math.sqrt(max(SR*SR-d*d,0)); c.save(); c.translate(SX,SY); c.rotate(t)                 # now -y points to the side that lets go; the fold lies on y=-d
    c.save(); c.rectangle(-200,-d,400,400); c.clip(); c.rotate(-t); face(c); c.restore()
    am=math.acos(max(-1,min(1,d/SR))); low=[(SR*math.sin(a),-d+(SR*math.cos(a)-d)*F) for a in np.linspace(-am,am,90)]
    c.save(); c.new_path(); c.arc(0,0,SR,0,7); c.clip(); c.rectangle(-200,-d,400,400); c.clip(); poly(c,[(-h,-d)]+[(x+9,y+13) for x,y in low]+[(h,-d)]); c.set_source_rgba(.10,.07,.06,.45); c.fill(); c.restore()     # its hard shadow on the rest
    poly(c,[(-h,-d)]+low+[(h,-d)]); tone(c,BACK,10,INK); c.save(); poly(c,[(-h,-d)]+low+[(h,-d)]); c.clip(); c.rectangle(-200,-d+5,400,20*min(1,h/90)); tone(c,BACKD); c.restore()                                    # the back of the paper; the fold is the darker tone
    c.restore()
def bag(k=1,state=1,peel=.52):
    def f(c):
        body(c)
        if state==1: c.save(); c.translate(SX,SY); face(c); c.restore(); return
        if state>=3: lion(c)
        else: c.save(); c.translate(SX,SY); face(c); c.restore()
        coffee(c,state==2); rim(c); straps(c)
        if state==3: peeled(c,peel)
    p=canvas(1200,900,k,f)
    if state>1: a=canvas(1200,900,k,body)[...,3:]; p=np.dstack([p[...,:3]/np.maximum(p[...,3:],1e-4)*a,a]).astype(np.float32)     # one outline for every state, to the pixel
    return p
def sticker(k=1,back=False):
    """300x300 units, its middle in the middle"""
    def f(c):
        c.translate(150,150)
        if not back: face(c); return
        c.arc(0,0,27*BS-5,0,7); tone(c,BACK,10,INK); c.save(); c.arc(0,0,27*BS-10,0,7); c.clip(); c.rectangle(-150,30,300,150); tone(c,BACKD); c.restore()
    return canvas(300,300,k,f)
NAMES={1:"krepsys_1_yes",2:"krepsys_2_sriubuoja_kava",3:"krepsys_3_lipdukas_atsiklijaves",4:"krepsys_4_liutas"}
def write():
    for lit,n in ((True,"zibintas_sviecia"),(False,"zibintas_uzgeses")): save(n+".png",lamp(2,lit)); save(n+"_didelis.png",lamp(6,lit))
    save("zibintas_uzgeses_stulpas.png",lamp(2,False,"post")); save("zibintas_uzgeses_stulpas_didelis.png",lamp(6,False,"post"))
    save("zibintas_sviesa.png",light(2)); save("zibintas_sviesa_didelis.png",light(6))
    for s,n in NAMES.items(): save(n+".png",bag(1,s)); save(n+"_didelis.png",bag(3,s))
    save("lipdukas.png",sticker(1)); save("lipdukas_nugara.png",sticker(1,True))
if __name__=="__main__": write()
