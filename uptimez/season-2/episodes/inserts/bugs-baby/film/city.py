import paths
import cv2, cairo, math, random, sys, subprocess, numpy as np
from PIL import Image
W,H=1920,1080; F,HZ,CAMY=950,468,1.95; L=112.; T=64*60/94/4   # 16 beats
INK=(.17,.11,.09); hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
_f=cairo.ToyFontFace('Lilita One')
VX,CX,VY=0.,0.,0.
def P(x,y,z): return W/2+VX+F*(x-CX)/z, HZ+VY-F*(y-CAMY)/z
def quad(c,pts,col,lw=0):
    c.new_path(); [c.line_to(*P(*p)) for p in pts]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve() if lw else c.fill()
    if lw: c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()
lwz=lambda z:max(2.5,min(10,95/max(z,1)))
def rr(c,x,y,w,h,r): c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def text(c,s,cx,cy,size,col,maxw=None):
    c.set_font_face(_f); c.set_font_size(size); e=c.text_extents(s)
    if maxw and e.width>maxw: size*=maxw/e.width; c.set_font_size(size); e=c.text_extents(s)
    c.move_to(cx-e.x_bearing-e.width/2,cy-e.y_bearing-e.height/2); c.set_source_rgb(*col); c.show_text(s)
S={'BAGELS':('e8a33c','3a2114',['BAGELS']),'FLOWERS':('f7a8c4','7a1f45',['FLOWERS']),'LION':('2a1230','f6c23c',['GOLDEN','LION']),'TV':('d9264a','ffffff',['RUBY TV']),'OTTO':('eaf6f6','1f7f86',['DR. OTTO','DENTIST']),'CASINO':('5b1d58','ffd35c',['CASINO']),'CAIN':('f4f0e4','2d4f9e',['VOTE','FOR CAIN'])}
#      colour, height, sign
LEFT =[('b5546b',7.6,'BAGELS'),('5a6fae',9.2,None),('6a3f86',8.0,'LION'),('c77f4a',6.6,None),('3f7f8c',8.8,'TV'),('a85a4a',7.0,None),('6c78b8',9.6,None),('8a4f7d',7.4,None)]
RIGHT=[('4f78a8',8.4,None),('6fa09a',7.0,'OTTO'),('b06a50',9.0,None),('7a2f6e',8.2,'CASINO'),('5a6fae',6.8,None),('c08a4c',8.6,'CAIN'),('4d7f74',7.2,None),('c2607a',7.8,'FLOWERS')]
FAR=36.
def sign(c,sg,z,key):
    bg,fg,tx=S[key]; k=F/z/100; X,Y=P(sg*6.2,4.3,z); lw=lwz(z); op=max(0.,min(1.,(31-z)/5.))
    if op<=0: return
    X+=sg*F/z*1.7*(1-op)
    a=P(sg*8,5.0,z); b=P(sg*7.5,5.0,z); c.move_to(*a); c.line_to(*b); c.set_source_rgb(*INK); c.set_line_width(lw*1.3); c.stroke()
    c.save(); c.translate(X,Y); c.scale(k*op,k); h=190 if len(tx)>1 else 130; rr(c,-160,-h/2,320,h,26); c.set_source_rgb(*hx(bg)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw/k); c.stroke()
    rr(c,-146,-h/2+14,292,h-28,16); c.set_source_rgb(*hx(fg)); c.set_line_width(5); c.stroke()
    for i,t in enumerate(tx): text(c,t,0,(i-(len(tx)-1)/2)*72,78 if len(tx)==1 else 62,hx(fg),250)
    c.restore()
NAVY=(.085,.115,.27)
def building(c,sg,i,z0,spec,NEAR=2.2,FAR=72.):
    col,h,key=spec; col=hx(col); t_=max(0,min(1,(z0-4)/42)); col=tuple((v*w_+o_)*(1-t_)+n_*t_ for v,w_,o_,n_ in zip(col,(.56,.56,.66),(.0,.0,.06),NAVY)); wm=lambda h_:tuple(v*(1-.30*t_)+n_*.30*t_ for v,n_ in zip(hx(h_),NAVY)); aw_=1-.72*t_; a=max(z0,NEAR); b=min(z0+14,FAR)
    if b<=a: return
    r=random.Random(i*7+(3 if sg>0 else 0)); x=sg*8; lw=lwz(a); dk=tuple(v*.62 for v in col)
    if z0>NEAR: quad(c,[(x,0,a),(x,h,a),(sg*26,h,a),(sg*26,0,a)],dk,lw)
    quad(c,[(x,0,a),(x,h,a),(x,h,b),(x,0,b)],col,lw)
    def wall(u0,u1,y0,y1,cc,l=1):          # a rectangle on the street side; u runs 0..14 m along the house
        p,q=max(z0+u0,NEAR),min(z0+u1,FAR)
        if q-p>.05: quad(c,[(x,y0,p),(x,y1,p),(x,y1,q),(x,y0,q)],cc,lwz(p)*.75 if l else 0)
    wall(0,14,h-.55,h,tuple(min(1,v*1.25) for v in col))
    y=3.9
    while y+1.5<h-.7:
        for k in range(4): wall(1.3+k*3.2,2.9+k*3.2,y,y+1.35,wm(r.choice(['ffc95c','ffc95c','dfa04a','131a40','131a40','182050'])))
        y+=2.1
    lit=r.choice([2,2,1,0]) if not key else 2; sc=wm(('1a2148','dfa04a','ffcf66')[lit]); wall(1,9,.5,2.5,sc); wall(10,12.4,0,2.6,hx('15183a'))
    if lit:
        p,q=max(z0+.6,NEAR),min(z0+9.4,FAR)
        if q-p>.05: quad(c,[(x,.01,p),(x,.01,q),(sg*5.3,.01,q),(sg*5.3,.01,p)],tuple(v*(1-t_)+n_*t_ for v,n_ in zip(hx('8f7355' if lit==2 else '5f5560'),(.17,.2,.4))))
    if key: aw=hx(S[key][0]) if key!='LION' else hx('f6c23c')
    else: aw=hx(('ef6a5a','6fc2b4','f2b84b')[r.randrange(3)])
    for k in range(6):
        p,q=max(z0+.7+k*1.43,NEAR),min(z0+.7+(k+1)*1.43,FAR,33.)
        if q-p>.05: quad(c,[(x,3.3,p),(x,3.3,q),(sg*6.9,2.6,q),(sg*6.9,2.6,p)],tuple((v*.8 if k%2 else .76)*aw_+n_*(1-aw_) for v,n_ in zip(aw,NAVY)),lwz(p)*.6)
def lamp(c,z,n=0):
    if not 2.4<z<46: return
    g=min(1.,(46-z)/5); c.new_path()
    lw=max(1.6,lwz(z)); far=max(0,min(1,(z-8)/50)); post=tuple(a*(1-far)+b*far for a,b in zip(hx('4a5384'),hx('2a3262')))
    for sg in(-1,1):
        X,Y=P(sg*5.7,.02,z); k=F/z; c.save(); c.translate(X,Y); c.scale(k*1.55*g,k*.62*g*1.95/z*1.6); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx('c99a4a' if far<.5 else '8a7050')); c.fill()
        c.save(); c.translate(X,Y); c.scale(k*.95*g,k*.38*g*1.95/z*1.6); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx('ffdf8a' if far<.5 else 'c9a05c')); c.fill()
        for w,col in((lw*2.3,INK),(lw*1.1,post)): c.move_to(*P(sg*5.7,0,z)); c.line_to(*P(sg*5.7,4.9*g,z)); c.curve_to(*P(sg*5.7,5.6*g,z),*P(sg*5.3,5.7*g,z),*P(sg*4.7,5.6*g,z)); c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.stroke()
        x,y=P(sg*4.45,5.45*g,z); c.save(); c.translate(x,y); c.scale(k*.52*g,k*.17*g); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx('ffe08a')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw*.8); c.stroke()
    if n%2 or z>30: return
    n=13; B=[P(-5.7+11.4*i/(n-1),6.6-1.2*math.sin(math.pi*i/(n-1)),z) for i in range(n)]
    c.move_to(*B[0]); [c.line_to(*p) for p in B[1:]]; c.set_source_rgb(*INK); c.set_line_width(lw*.7); c.stroke()
    for i,(X,Y) in enumerate(B): c.new_sub_path(); c.arc(X,Y,F*.17/z,0,7); c.set_source_rgb(*hx(('ffd35c','ff4d7d','3fdcb4','5f9bff')[i%4])); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw*.5); c.stroke()
LOGO=Image.open('lg/h_15.png').convert('RGBA'); LOGO=LOGO.crop(LOGO.getbbox()); _a=np.array(LOGO).astype(np.float32); _a[...,:3]*=_a[...,3:]/255; _a=np.ascontiguousarray(_a[...,[2,1,0,3]].astype(np.uint8)); LS=cairo.ImageSurface.create_for_data(_a,cairo.FORMAT_ARGB32,LOGO.width,LOGO.height)
LA=np.ndarray((LOGO.height,LOGO.width,4),np.uint8,_a.data)
def hq(c):          # as in Tomas's painted night frame: the office far away, the road runs to its door
    Z=78.; g=hx('1b2556'); q=lambda x0,x1,y0,y1,col,lw=2.6,z=Z: quad(c,[(x0,y0,z),(x0,y1,z),(x1,y1,z),(x1,y0,z)],col,lw)
    for x in(-12.5,12.5): q(min(x,x*.7),max(x,x*.7),0,9.6,hx('141c46'))
    q(-10,10,0,8.6,g,3.4); q(-10.4,10.4,8.6,9.2,hx('2b3778'),2.6)
    for k in range(7): q(-8.8+k*2.6,-7.2+k*2.6,6.15,7.75,hx('ffc95c' if k not in(1,4) else '101742'),2)
    quad(c,[(-9.6,2.05,Z-1.2),(9.6,2.05,Z-1.2),(9.6,2.05,Z),(-9.6,2.05,Z)],hx('0d1230')); q(-9.6,9.6,2.15,5.65,hx('fbf6e6'),3.6,Z-1.2)
    for k in(-1,1): q(k*6-1.9,k*6+1.9,.35,1.75,hx('dfa04a'),2)
    q(-2.9,2.9,0,1.95,hx('ffdf8a'),2.6); a=P(0,0,Z); b=P(0,1.95,Z); c.move_to(*a); c.line_to(*b); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    quad(c,[(-2.9,0,Z),(2.9,0,Z),(4.4,0,56),(-4.4,0,56)],hx('6b6070'))                 # the light of the door on the road
    x0,y0=P(-9.0,5.4,Z-1.2); x1,y1=P(9.0,2.4,Z-1.2); k=min((x1-x0)/LOGO.width,(y1-y0)/LOGO.height); w,h=LOGO.width*k,LOGO.height*k; K=1
    c.save(); c.translate((x0+x1-w)/2,(y0+y1-h)/2); t=cv2.resize(LA,(int(w*3),int(h*3)),interpolation=cv2.INTER_AREA); t=np.ascontiguousarray(t); c.scale(w/t.shape[1],h/t.shape[0]); st=cairo.ImageSurface.create_for_data(t,cairo.FORMAT_ARGB32,t.shape[1],t.shape[0]); c.set_source_surface(st,0,0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
ST=[(random.Random(i).uniform(0,W),random.Random(i+500).uniform(0,430),random.Random(i+900).uniform(1.6,3.6)) for i in range(90)]
FW=[(505,120,0,'ff6b81',120),(1400,150,.25,'ffd35c',130),(585,215,.5,'6fe0c0',95),(1330,95,.7,'8fb8ff',110),(250,70,.4,'ffd35c',110),(1680,80,.05,'ff6b81',110)]
def fireworks(c,u):
    for x,y,p,col,R in FW:
        for rep in(0,.5):
            q=((u-p-rep)%1)*1; q=q/.17
            if q>=1: continue
            r=R*(1-(1-q)**3); r0=R*max(0,(q-.35)/.65)**1.5*.98
            for k in range(12):
                a=k*math.pi/6; c.move_to(x+r0*math.cos(a),y+r0*math.sin(a)); c.line_to(x+r*math.cos(a),y+r*math.sin(a)); c.set_source_rgb(*hx(col)); c.set_line_width(8*(1-q*.55)); c.set_line_cap(1); c.stroke()
def city(u):        # u 0..1, one full loop; the street answers the steering wheel (4 turns a loop)
    global VX,CX,VY
    b_=u*16; VY=(5,5,5,14)[int(b_)%4]*math.sin(math.pi*(b_%1))**.8
    w=2*math.pi*(u*4)-.95; VX=-11*math.sin(w); CX=-.30*math.cos(w)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W+2*MG,H+MG); c=cairo.Context(s); c.translate(MG,MG); c.set_source_rgb(*hx('0e1433')); c.paint()
    for x,y,r in ST: c.new_sub_path(); c.arc(x+VX,y,r,0,7); c.set_source_rgb(.95,.93,.8); c.fill()
    c.save(); c.translate(VX,0); fireworks(c,u); c.restore(); d=u*L
    c.rectangle(-200,HZ+VY,W+400,H-HZ); c.set_source_rgb(*hx('353d72')); c.fill(); quad(c,[(-4.8,0,1.2),(-4.8,0,400),(4.8,0,400),(4.8,0,1.2)],hx('161d42'))
    for sg in(-1,1):          # two headlight beams
        quad(c,[(sg*1.15,0,7.5),(sg*1.0,0,34),(sg*3.0,0,34),(sg*3.0,0,7.5)],hx('5d5560')); quad(c,[(sg*1.4,0,7.5),(sg*1.35,0,24),(sg*2.5,0,24),(sg*2.75,0,7.5)],hx('a08a66')); quad(c,[(sg*1.6,0,7.5),(sg*1.6,0,17),(sg*2.2,0,17),(sg*2.5,0,7.5)],hx('dcbf7e'))
    for sg in(-1,1): quad(c,[(sg*4.8,0,1.2),(sg*4.8,0,400),(sg*5.05,0,400),(sg*5.05,0,1.2)],hx('4a548c'))
    for k in range(int(L/4)):
        z=(k*4-d)%L; a,b=max(z,1.5),z+2
        if z<60: quad(c,[(-.11,0,a),(-.11,0,b),(.11,0,b),(.11,0,a)],hx('f3e9c8'))
    for k in range(2):
        z=(k*56+30-d)%L
        if z<70:
            for j in range(8): x=-4.3+j*1.16; quad(c,[(x,0,max(z,1.5)),(x,0,z+3),(x+.6,0,z+3),(x+.6,0,max(z,1.5))],hx('f1efe6'))
    items=[]
    hq(c)
    for i in range(8):
        z=(i*14+PH-d+14)%L-14
        for sg,A in((-1,LEFT),(1,RIGHT)):
            items.append((z+14,0,lambda sg=sg,i=i,z=z,A=A: building(c,sg,i,z,A[i],2.2,72.)))
            if A[i][2] and 2.6<z+4<34: items.append((z+4,1,lambda sg=sg,z=z,A=A,i=i: sign(c,sg,z+4,A[i][2])))
        zl=(i*14+PH-d+11)%L; items.append((zl,1,lambda zl=zl,i=i: lamp(c,zl,i)))
    houses=sorted([q for q in items if q[1]==0],key=lambda q:-q[0]); [q[2]() for q in houses]
    [q[2]() for q in sorted([q for q in items if q[1]],key=lambda q:-q[0])]
    s.flush(); a=np.ndarray((H+MG,W+2*MG,4),np.uint8,s.get_data())[...,:3].copy()
    b=a.astype(np.float32); m=((b[...,2]>215)&(b[...,1]>165)&(b[...,0]<175)).astype(np.float32)[...,None]*b; m=cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); m=cv2.GaussianBlur(m,(0,0),7); a=(b+cv2.resize(m,(a.shape[1],a.shape[0]))*np.array([.10,.20,.26],np.float32)).clip(0,255).astype(np.uint8)      # a small warm glow
    return cv2.remap(a,MX,MY,cv2.INTER_LINEAR)[...,::-1]
MG=190; _y,_x=np.mgrid[:H,:W].astype(np.float32); _r=((_x-W/2)**2+(_y-HZ)**2)/1000**2; _k=1+.125*_r; MX=((_x-W/2)*_k+W/2+MG).astype(np.float32); MY=((_y-HZ)*_k+HZ+MG).clip(0,H+MG-1).astype(np.float32)   # wide lens, the street only
PH=9.
def key(n,mo=None):
    a=np.array(Image.open(f'src_gemini/don_pov/Don_{n:02d}.png').convert('RGB')).astype(np.float32)
    if mo is not None: import lips as LS; a=LS.relip(a,LS.lenses(a,(840,150,1080,380),27),mo)
    a[968:978,586:602]=np.median(a[955:962,575:590].reshape(-1,3),0) if a[968:978,586:602].max(2).min()<60 and a[930:966,584:604].max(2).min()>120 else a[968:978,586:602]
    a[569:575,915:955]=(0,255,0)
    ex=a[...,1]-np.maximum(a[...,0],a[...,2]); al=np.clip(1-ex/215,0,1); al[ex<14]=1; al[al<.05]=0
    a[...,1]=np.where(al<1,np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])),a[...,1]); fg=np.where(al[...,None]>0,a/np.maximum(al[...,None],.05),0); fg=np.where((al>0)[...,None]&(al<1)[...,None],np.minimum(fg,(60,40,34)),a)
    f=fg.astype(np.float32); r,g,b=f[...,0],f[...,1],f[...,2]; mir=np.zeros((H,W),bool); mir[88:388,680:1240]=True; low_=_y>560
    rat=g/np.maximum(r,1); br=low_&(r>60)&(rat>.45)&(rat<.665)&(b<r*.5); rd=~mir&(r>90)&(rat<.32)&(_y<720); near=((_x-960)/215)**2+((_y-815)/125)**2<1
    f[br]*=np.array([.62,.60,.66]); f[br&near]*=1.30; f[rd]*=np.array([.80,.45,.85])
    arm=low_&(r>120)&(rat>=.665)&((np.abs(_x-960)>125)|(_y<750))&~((np.abs(_x-960)<135)&(_y<865))&(_x>520)&(_x<1400)&~((_y>885)&(np.abs(_x-960)<78)); warm=((_x-960)/290)**2+((_y-835)/175)**2<1
    f[arm]*=np.array([.94,.88,.86]); hs=arm&(b>105); up=hs&~np.roll(hs,9,0)&warm; f[up]=(255,236,150)
    gl=np.zeros((H//4,W//4,3),np.float32)
    for gx in(889,1030): cv2.ellipse(gl,(gx//4,806//4),(56//4,49//4),0,0,360,(255,190,70),3)
    f+=cv2.resize(cv2.GaussianBlur(gl,(0,0),4),(W,H))*.38*low_[...,None]
    bgm=(1-np.abs(f-np.array([64,77,135])).max(2)/26).clip(0,1)*mir; bgm=cv2.GaussianBlur((bgm>.2).astype(np.float32),(0,0),.7)
    dk=mir&(np.abs(f-np.array([24,30,42])).max(2)<20)&(_y>205)&(_y<330)&(np.abs(_x-960)<115); n_,lab,st,ce=cv2.connectedComponentsWithStats(dk.astype(np.uint8)); L_=sorted([k for k in range(1,n_) if st[k,4]>1200],key=lambda k:ce[k,0])[:2]
    skin=mir&(r>225)&(rat>.68)&(rat<.93)&(b>120)&(b<215)
    return f.clip(0,255),al[...,None],bgm,[(lab==k,ce[k]) for k in L_],skin
COLS=['ffd35c','ff6b9d','5fd3e8','ff9a4d','b48cff','6fe0c0']
def cabin(K,u):     # what the street does inside the car: lights in the mirror, in the glasses and over his face
    f,al,bgm,lens,skin=K; f=f.copy(); s=cairo.ImageSurface(cairo.FORMAT_RGB24,560,300); c=cairo.Context(s); c.set_source_rgb(*hx('1d2650')); c.paint()
    c.move_to(0,300); c.line_to(250,150); c.line_to(310,150); c.line_to(560,300); c.close_path(); c.set_source_rgb(*hx('2c3768')); c.fill(); R=random.Random(12)
    for k in range(16):
        q=(u*8+k/16*1.)%1; q=(k/16+u*8)%1; sg=1 if k%2 else -1; d=300*(1-q)**1.8+34; y=150-(d*R.uniform(.12,.42)); w=max(5,d*.20); h=max(3,d*.06); rr(c,280+sg*d-w/2,y-h/2,w,h,h/2); c.set_source_rgb(*hx(COLS[k%6])); c.fill()
    s.flush(); m=np.ndarray((300,560,4),np.uint8,s.get_data())[...,2::-1].astype(np.float32); w=bgm[88:388,680:1240,None]; f[88:388,680:1240]=f[88:388,680:1240]*(1-w)+m*w
    q=(u*8+.35)%1
    if q<.42: y0=130+q/.42*250; b=skin&(np.abs(_y-y0-(_x-960)*.35)<19); f[b]=f[b]*.35+np.array([255,241,196])*.65        # a street lamp slides over his face
    for n,(mk,(cx,cy)) in enumerate(lens):
        for k in range(2):
            t=(u*8+k*.5+n*.08)%1; px=cx-34+68*t; b=mk&(np.abs((_x-px)+(_y-cy)*.55)<4.5)&(np.abs(_y-cy-8)<17-6*abs(2*t-1)); f[b]=np.array(hx(COLS[(int(u*8)*2+k*3)%6 if False else (k*2+1+n)%6]))*255
    return f,al
def comp(bg,k): return (k[0]*k[1]+bg*(1-k[1])).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still':
        K=key(1); Image.fromarray(comp(city(0),cabin(K,0))).save('Don_Runway_2_POV_miestas.png'); S_=Image.new('RGB',(1600,1350))
        for q in range(6): S_.paste(Image.fromarray(comp(city(q/6),cabin(K,q/6))).resize((800,450)),(q%2*800,q//2*450))
        S_.save('view/city.png')

    if sys.argv[1]=='film':
        from multiprocessing import Pool
        KS=[key(n) for n in range(1,33)]; import os; os.makedirs('pov/film',exist_ok=True)
        def one(i): Image.fromarray(comp(city(i/256),cabin(KS[(i//2)%32],i/256))).save(f'pov/film/{i:03d}.png',compress_level=1); return i
        with Pool(4) as p: list(p.imap(one,range(int(sys.argv[2]),int(sys.argv[3]))))
