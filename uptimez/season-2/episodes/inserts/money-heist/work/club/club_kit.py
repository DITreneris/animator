"""The club kit (season 2): Tomas's Gemini sets, props, flip sign and neon, with the shadow guests. Needs cv2, numpy, pycairo.
    import club_kit as C
    im=C.room("side", dark=.42); im=C.people(im,[(400,1390,.6,"lady")],up=True); im=C.sign(im,898,1094,.66,180); im=C.table(im,"side")
Pictures are float32 BGR, 1080x1920. people: x, waist y, size, "hat" | "lady" | "bald"."""
import os,math,cv2,cairo,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))+"/"; W,H=1080,1920; P2=2*math.pi; INK=(.16,.11,.09); SH=(.13,.035,.065); RIM=(.86,.42,.22)
TABLE={"front":(1383,1409),"side":(1283,1314)}                                   # the rim's back edge: y at the middle, y at the frame's sides
_c={}
def surf(): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); return s,cairo.Context(s)
def over(im,s):
    s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4).astype(np.float32); return im*(1-a[...,3:]/255)+a[...,:3]
def fs(c,col,lw=8): c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
def _jpg(p): return cv2.resize(cv2.imread(HERE+p),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
def shade(im,dark,at=(540,960),r=(600,900)):
    """a pool of lamp light; dark 1 = untouched"""
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=np.exp(-(((xx-at[0])/r[0])**2+((yy-at[1])/r[1])**2)); return im*(dark+(1.06-dark)*g)[...,None] if dark<1 else im
def room(name,dark=1.,**k): return shade(_jpg("sets/"+name+".jpg"),dark,**k)        # front, window, above, side, sign_wall
def neon(state="all",dark=1.,**k): return shade(_jpg("neon/neon_"+state+".jpg"),dark,**k)   # the window set with the sign: off, house, house_always, all
def table(im,name,dark=1.,**k):
    """the table back over whoever sits behind it (front, side); same dark as the room"""
    p=room(name,dark,**k); a,b=TABLE[name]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); m=np.clip(yy-(a+(b-a)*((xx-540)/540)**2)+.5,0,1)[...,None]; return im*(1-m)+p*m
def table_above(im,dark=1.,**k):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); m=np.clip((1-np.sqrt(((xx-540)/503)**2+((yy-1248)/434)**2))*400,0,1)[...,None]; return im*(1-m)+room("above",dark,**k)*m
def _png(p):
    if p not in _c:
        a=cv2.imread(HERE+p+".png",-1).astype(np.float32); h,w=a.shape[:2]; q=np.dstack([a[...,:3]*a[...,3:]/255,a[...,3]]).astype(np.uint8).copy(); x,y,bw,bh=cv2.boundingRect((a[...,3]>20).astype(np.uint8)); _c[p]=(cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,w,h,w*4),x+bw/2,y+bh/2,bw,q)
    return _c[p]
def draw(c,p,x,y,w,a=0,mid=None):
    s,cx,cy,pw,_=_png(p); cx,cy=mid or (cx,cy); k=w/pw; c.save(); c.translate(x,y); c.rotate(a); c.scale(k,k); c.set_source_surface(s,-cx,-cy); c.paint(); c.restore()
def prop(im,name,x,y,w,a=0): s,c=surf(); draw(c,"props/"+name,x,y,w,a); return over(im,s)
def sign(im,x,y,s,deg,hole=False):
    """OPEN 0 .. CLOSED 180, the seven keys; (x,y) is the axle, s 1 = 380 px of board"""
    g,c=surf(); k=int(round(min(max(deg,0),180)/30))*30; p="sign/sign_%03d"%k; draw(c,p,x,y,_png(p)[3]*380*s/856,0,(512,256))
    if hole and k==180: c.arc(x+150*s,y-46*s,11*s,0,P2); c.set_source_rgb(.10,.05,.06); c.fill()
    return over(im,g)
def card(c,x,y,a,s=1.,face=None): draw(c,"props/"+{None:"card_back","r":"card_diamond","b":"card_spade"}[face],x,y,60*s,a)
def person(c,x,y,s,kind="hat",up=False,col=SH,rim=RIM,cig=True,flip=False):
    """a shadow from the waist up, waist at y"""
    c.save(); c.translate(x,y); c.scale(-s if flip else s,s); c.set_line_join(1); c.set_line_cap(1)
    def shape(f,w=0):
        f(); c.set_source_rgb(*rim); c.save(); c.translate(0,-5); f(); c.fill(); c.restore(); f(); c.set_source_rgb(*col); c.fill()
    def arm(sx):
        for co,dy in ((rim,-5),(col,0)):
            c.set_source_rgb(*co); c.set_line_width(46 if kind!="lady" else 28)
            if up: c.move_to(sx*(84 if kind!="lady" else 52),-190+dy); c.line_to(sx*150,-270+dy); c.line_to(sx*146,-430+dy); c.stroke(); c.arc(sx*146,-466+dy,27 if kind!="lady" else 20,0,P2); c.fill(); c.set_line_width(12)
            if up:
                for a in (-.5,-.17,.17,.5): c.move_to(sx*146,-470+dy); c.line_to(sx*146+56*math.sin(a),-470-56*math.cos(a)+dy); c.stroke()
            else: c.move_to(sx*(84 if kind!="lady" else 52),-180+dy); c.line_to(sx*122,-70+dy); c.line_to(sx*34,-22+dy); c.stroke()
    if kind=="lady":
        def body(): c.new_path(); c.move_to(-62,20); c.curve_to(-52,-60,-84,-130,-70,-190); c.curve_to(-50,-222,-20,-214,-15,-262); c.line_to(15,-262); c.curve_to(20,-214,50,-222,70,-190); c.curve_to(84,-130,52,-60,62,20); c.close_path()
        def head(): c.new_path(); c.arc(0,-312,50,0,P2); c.close_path(); c.new_sub_path(); c.arc(18,-372,34,0,P2); c.close_path()
        shape(body); shape(head); c.set_line_width(9); c.set_source_rgb(*rim); c.move_to(34,-392); c.curve_to(60,-450,100,-470,126,-452); c.stroke(); arm(-1); arm(1)
        c.set_source_rgb(.95,.72,.25); [ (c.arc(sx*50,-284,7,0,P2),c.fill()) for sx in (-1,1)]
        if cig and not up: c.set_line_width(5); c.set_source_rgb(.9,.8,.6); c.move_to(-26,-292); c.line_to(-104,-322); c.stroke(); c.arc(-108,-323,8,0,P2); c.set_source_rgb(1,.45,.12); c.fill()
    else:
        def body(): c.new_path(); c.move_to(-118,20); c.line_to(-122,-150); c.curve_to(-116,-206,-60,-214,-30,-236); c.line_to(30,-236); c.curve_to(60,-214,116,-206,122,-150); c.line_to(118,20); c.close_path()
        def head(): c.new_path(); c.arc(0,-290,56,0,P2); c.close_path()
        def hat():
            c.new_path(); c.save(); c.translate(0,-326); c.scale(1,.17); c.arc(0,0,104,0,P2); c.restore(); c.close_path(); c.new_sub_path(); c.move_to(-60,-326); c.line_to(-50,-402); c.curve_to(-30,-420,-12,-398,0,-398); c.curve_to(12,-398,30,-420,50,-402); c.line_to(60,-326); c.close_path()
        shape(body); shape(head)
        if kind=="hat": shape(hat)
        arm(-1); arm(1)
        if cig: c.set_line_width(13); c.set_source_rgb(.34,.18,.10); c.move_to(-34,-262); c.line_to(-84,-254); c.stroke(); c.arc(-88,-253,11,0,P2); c.set_source_rgb(1,.42,.10); c.fill()
    c.restore()
def top(c,x,y,a,kind):
    c.save(); c.translate(x,y); c.rotate(a)
    for sx in (-1,1): c.set_line_width(44 if kind=="hat" else 26); c.set_line_cap(1); c.set_source_rgb(*SH); c.move_to(sx*96,-10); c.line_to(sx*92,-110); c.line_to(sx*30,-150); c.stroke()
    c.save(); c.scale(1.5 if kind=="hat" else 1.15,.62); c.arc(0,0,92,0,P2); c.restore(); fs(c,SH,7)
    if kind=="hat": c.arc(0,-12,84,0,P2); fs(c,(.21,.07,.10),7); c.save(); c.scale(.82,1); c.arc(0,-12,48,0,P2); c.restore(); fs(c,(.13,.04,.07),7)
    else: c.arc(0,-14,56,0,P2); fs(c,(.24,.08,.10),7); c.arc(0,26,30,0,P2); fs(c,(.24,.08,.10),7)
    for j,q in enumerate((-.3,0,.3)): card(c,(j-1)*24,-196+abs(j-1)*6,q,.95,"rb"[j%2])
    c.restore()
def people(im,L,**k):
    """L: (x, waist y, size, kind[, flip[, cigar]]); up=True lifts everybody's hands"""
    s,c=surf()
    for p in L: person(c,*p[:3],kind=p[3],flip=p[4] if len(p)>4 else False,cig=p[5] if len(p)>5 else True,**k)
    return over(im,s)
SEATS=((975,1080,-1.25,"lady"),(960,1450,-1.35,"hat"),(640,1720,.12,"hat"),(255,1690,.45,"lady"),(75,1370,1.35,"hat"))   # round the table in "above"
def seated(im,L=SEATS):
    s,c=surf()
    for p in L: top(c,*p)
    return over(im,s)
