"""Token Limit v3 covers, drawn with the film's own cast and props through a closer camera, on a warm wall (a green
cover does not perform). python3 cover.py -> cover.png (D, "NOT NOW!", Tomas's pick of 27 Dec) and cover_checks.png
python3 cover.py --all -> the versions not picked, in build/ (A "SO CLOSE!", B2 "SO HELPFUL.", C "OCCUPIED!")"""
from film import *
from PIL import ImageDraw,ImageFont
Z,CX_,CY_=1.32,428,846
def warm(c,a='ff8a5c',b='e2473f'):
    g=cairo.LinearGradient(0,200,0,FLOOR); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint(); c.set_line_width(5)
    for y in range(120,FLOOR,170): c.move_to(-900,y); c.line_to(2000,y); c.set_source_rgba(1,1,1,.13); c.stroke()
    for x in range(-820,2000,170): c.move_to(x,-900); c.line_to(x,FLOOR); c.set_source_rgba(1,1,1,.13); c.stroke()
    c.rectangle(-900,FLOOR,3000,1500); c.set_source_rgb(*hx('ffd9a0')); c.fill(); c.move_to(-900,FLOOR); c.line_to(2000,FLOOR); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
def heap(c,x0,x1,top,seed=4):
    """the wasted roll: a hill of squares"""
    q=random.Random(seed); y=top; mid=(x0+x1)/2
    while y<1660:
        f=min(1,.30+(y-top)/420.); n=int((x1-x0)/64)
        for i in range(n):
            x=mid+(i-(n-1)/2)*64*f+q.uniform(-16,16)
            if q.random()<.86: sheet(c,x,y+q.uniform(-12,12),104,q.uniform(-.9,.9),.10,.0,5)
            else: ball(c,x,y+q.uniform(-8,8),54,q.random())
        y+=52
def head(c,lines,y,size,rot=-.045):
    """the series' cover title: Lilita One, white over yellow, thick ink"""
    c.save(); c.translate(540,y); c.rotate(rot)
    for i,(t,col) in enumerate(lines): txt(c,t,0,i*size*.94,size,col,lw=34)
    for i,(t,col) in enumerate(lines): txt(c,t,0,i*size*.94,size,col,lw=0)
    c.restore()
YL=hx('ffcf1f')
def cov(name,fn,label,title,ty,size,z=Z,cx=CX_,top=728):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1080,1920); c=cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); BW[0]=417.; SCR[0]=False
    c.save(); c.translate(540,960); c.scale(z,z); c.translate(-cx,-(640+(960-top)/z)); fn(c); c.restore(); head(c,title,ty,size); bar(c,label); s.write_to_png(S1+name)
def A_cover(c):
    """so close: one glowing square, his fingers, its smile"""
    a=.12; X=800; warm(c); toilet(c)
    hoody(c,'starstruck',(C0,arm('reach',leaned((500,1100),a),-.42-a,1,True,k_=.92)),gaze=14,lean=a)
    P=TAKE; robot(c,'happy',(P,(2,145)),turn=-.3,tilt=7,x=X); p=rh(-1,P,X); x,y=p[0]-12,p[1]-104; rays(c,x,y,122,170,9,13,.30); sheet(c,x,y,166,-.08,.05,0,8); mitt(c,p,-1); tube_r(c,X)
def B_cover(c):
    """it helped: the whole roll in a hill, his stone face, its pride"""
    X=588; warm(c); heap(c,330,1010,780); toilet(c); hoody(c,'deadpan',(C0,C1),gaze=0)
    P=(150,25); robot(c,'happy',((2,145),P),turn=-.15,tilt=6,x=X); p=rh(1,P,X); roll(c,p[0]+34,p[1]-50,36,136,rot=pi/2-.12,core=36); mitt(c,(p[0]+22,p[1]+6),1)
    for f in((720,770,104,.5,.12,.2),(500,800,96,-.5,.12,0)): sheet(c,*f)
def C_cover(c):
    """occupied: caught by Eva"""
    x0,y0=520,628; warm(c); rr(c,x0-26,y0-30,700,1100,10); fs(c,hx('8fa9b8'),8); c.rectangle(x0,y0,700,917); fs(c,hx('ffe2a6'),8)
    c.save(); c.rectangle(x0+4,y0+4,700,913); c.clip(); c.translate(700,1672); c.rotate(-.05); EV.eva(c,0,0,1.34,expr='impressed',gaze=-14,leash=False,cup=False); c.restore()
    toilet(c); BLUSH[0]=1.7; hoody(c,'terrified',(C0,C1),gaze=0,lean=-.04); BLUSH[0]=1.; sweat(c,86,700,1.2); sweat(c,66,830,1.); sweat(c,452,690,1.2)
def bigheap(c,x0,x1,top,seed=9):
    """half the pieces, twice the size, shaded so the white robot stands clear of it"""
    q=random.Random(seed); y=top; mid=(x0+x1)/2; c.push_group()
    while y<1700:
        f=min(1,.34+(y-top)/420.); n=int((x1-x0)/118)
        for i in range(n): sheet(c,mid+(i-(n-1)/2)*118*f+q.uniform(-22,22),y+q.uniform(-14,14),172,q.uniform(-.8,.8),.10,.12*(q.random()<.3),7)
        y+=88
    p=c.pop_group(); c.set_source(p); c.paint(); c.set_source_rgba(.42,.30,.52,.26); c.mask(p)
def tubehand(c,X,P,k=1.6,dx=30):
    p=rh(1,P,X); c.save(); c.translate(p[0]+dx,p[1]-62); c.scale(k,k); roll(c,0,0,30,112,rot=pi/2-.10,core=30); c.restore(); mitt(c,(p[0]+dx-14,p[1]+12),1)
def B2_cover(c):
    X=584; warm(c); bigheap(c,330,1010,800); toilet(c); hoody(c,'critic',(C0,C1),gaze=0); P=(150,25); robot(c,'happy',('down',P),turn=-.15,tilt=6,x=X); tubehand(c,X,P,1.5,26)
def D_cover(c):
    """not now: no paper, the robot proud of the bare tube, Eva's face in the opening door"""
    x0,y0=506,636; warm(c); rr(c,x0-26,y0-30,700,1100,10); fs(c,hx('8fa9b8'),8); c.rectangle(x0,y0,700,909); fs(c,hx('ffe2a6'),8)
    c.save(); c.rectangle(x0+4,y0+4,190,901); c.clip(); c.translate(664,1640); c.rotate(-.06); EV.eva(c,0,0,1.34,expr='impressed',gaze=-14,leash=False,cup=False); c.restore()
    c.rectangle(x0+186,y0,500,909); fs(c,hx('7a3145'),8); rr(c,x0+222,y0+46,420,330,16); c.set_source_rgb(*hx('5f2436')); c.set_line_width(9); c.stroke()
    toilet(c); BLUSH[0]=1.7; hoody(c,'terrified',(C0,C1),gaze=0,lean=-.03); BLUSH[0]=1.; sweat(c,92,720,1.3); sweat(c,74,850,1.1)
    X=588; P=(150,25); robot(c,'happy',('down',P),turn=-.15,tilt=6,x=X); tubehand(c,X,P,1.6,22)
if __name__=='__main__':
    L_=[('cover.png',D_cover,(('NOT NOW!',YL),),486,190,1.34,448,690)]
    if '--all' in sys.argv: L_+=[('build/cover_A.png',A_cover,(('SO',WHITE),('CLOSE!',YL)),446,152,1.2,476),('build/cover_B2.png',B2_cover,(('SO',WHITE),('HELPFUL.',YL)),446,152,1.32,448),('build/cover_C.png',C_cover,(('OCCUPIED!',YL),),486,182)]
    for f,fn,*k in L_: cov(f,fn,'1 TOKEN' if fn is A_cover else '0 TOKENS',*k)
    im=Image.open(S1+'cover.png').convert('RGB'); o=Image.new('RGB',(960,900),'#1b1b22'); o.paste(im.resize((450,800),Image.LANCZOS),(20,50)); o.paste(im.resize((120,213),Image.LANCZOS),(500,50)); o.paste(im.crop((0,240,1080,1680)).resize((300,400),Image.LANCZOS),(640,50)); o.save(S1+'cover_checks.png')
