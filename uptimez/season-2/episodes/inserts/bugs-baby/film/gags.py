import paths
import cairo,cv2,numpy as np,math,random,sys,os
from PIL import Image
VW,VH=1080,1920; hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(0,2,4)); INK=hx('35100a')
SRC=BB+'src_gemini/group.png'; U=3
sm=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
def sprite(x0,y0,x1,y1):
    a=np.array(Image.open(SRC).convert('RGB').crop((x0,y0,x1,y1))).astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]
    al=1-np.clip((g-np.maximum(r,b)-15)/170,0,1); k=al>.6
    from scipy import ndimage as N
    a[...,1]=np.minimum(g,np.maximum(r,b)+4); ix=N.distance_transform_edt(~k,return_indices=True)[1]; a=np.where(k[...,None],a,a[ix[0],ix[1]])
    f=lambda q:cv2.resize(q,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC)
    A=f(a); A=cv2.bilateralFilter(A.clip(0,255).astype(np.float32),7,28,4); A=(A+.8*(A-cv2.GaussianBlur(A,(0,0),3))).clip(0,255)
    m=cv2.GaussianBlur(f(al.astype(np.float32)),(0,0),2.2); m=np.clip((m-.5)*3+.5,0,1); return np.dstack([A,m*255]).astype(np.float32)
def surf(p):
    q=p.copy(); q[...,:3]*=q[...,3:]/255; b=q[...,[2,1,0,3]].clip(0,255).astype(np.uint8).copy(); return cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,b.shape[1],b.shape[0]),b
def fs(c,col,lw):
    if col: c.set_source_rgb(*hx(col)); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
def ell(c,x,y,a,b,col=None,lw=0): c.new_path(); c.save(); c.translate(x,y); c.scale(max(a,.01),max(b,.01)); c.arc(0,0,1,0,7); c.restore(); (fs(c,col,lw) if lw else (c.set_source_rgb(*hx(col)),c.fill()))
def box(c,x,y,w,h,col,lw=0): c.new_path(); c.rectangle(x,y,w,h); fs(c,col,lw) if lw else (c.set_source_rgb(*hx(col)),c.fill())
R=random.Random(7); BL=[(x,R.randrange(150,420),R.choice(['232a63','2a2358','1d2f5e']),[R.random()<.4 for _ in range(24)]) for x in range(120,960,105)]
FW=[(300,330,'ff6b81',0,150),(760,260,'ffd35c',5,180),(540,470,'6fe3b8',11,130),(850,520,'86b8ff',9,120)]
def room(c,b,on):          # the UptimeZ office at night; on 0..1 = the party lights
    box(c,0,0,VW,VH,'171b40'); box(c,0,1240,VW,700,'11142f'); box(c,110,150,860,860,'0e1433'); c.save(); c.rectangle(110,150,860,860); c.clip()
    r=random.Random(3)
    for _ in range(40): ell(c,r.randrange(110,970),r.randrange(150,700),2.2,2.2,'e8e4cf')
    for x,h,col,w in BL:
        box(c,x,1010-h,100,h+9,col)
        for i,l in enumerate(w[:h//52*3]): box(c,x+12+i%3*28,1010-h+18+i//3*46,17,26,'ffc95c' if l else '171b45')
    for x,y,col,t0,rr in FW:
        q=((b*16-t0)%24)/16
        if q<1 and on>0:
            r1=rr*(1-(1-q)**3); r0=rr*max(0,(q-.35)/.65)**1.4
            for k in range(12): a=k*math.pi/6; c.move_to(x+r0*math.cos(a),y+r0*math.sin(a)); c.line_to(x+r1*math.cos(a),y+r1*math.sin(a)); c.set_source_rgba(*hx(col),on); c.set_line_width(9*(1-q*.6)); c.set_line_cap(1); c.stroke()
    c.restore(); c.rectangle(110,150,860,860); fs(c,None,16); box(c,530,150,20,860,'2c3270',8); box(c,80,1000,920,38,'343b7c',10)
    if on>0:
        for i,(x,col) in enumerate([(60,'ff4f8b'),(1020,'ffb42e'),(400,'7b5cff'),(720,'28c7d9')]):
            a=(.42 if i%2==0 else -.42)*math.sin(b*math.pi/2+i)+(.25 if x<540 else -.25); c.save(); c.translate(x,-30); c.rotate(-a); c.move_to(-20,0); c.line_to(20,0); c.line_to(260,2100); c.line_to(-260,2100); c.close_path(); c.restore(); c.set_source_rgba(*hx(col),.17*on); c.fill()
def speaker(c,x,b,s=1):
    p=math.exp(-(b%1)*5); c.save(); c.translate(x+math.sin(b*50)*3*p,0); box(c,-170*s,880,340*s,1100,'23242e',14)
    for y,r in((1060,72),(1370,132),(1720,132)):
        ell(c,0,y,r+16,r+16,'3a3c4a',12); ell(c,0,y,r*(1+.07*p),r*(1+.07*p),'16171e',8); ell(c,0,y,r*.42*(1+.35*p),r*.42*(1+.35*p),'f5b81f',8)
    c.restore()
CF=[(R.uniform(0,1),R.uniform(0,1),R.uniform(0,6),R.choice(['ff4f8b','ffd21f','28c7d9','ffffff','ff7a2e','7b5cff'])) for _ in range(110)]
def confetti(c,t,front):          # two cannons, t in pictures since the shot
    if t<0: return
    for n,(a,v,ph,col) in enumerate(CF):
        if (n%3==0)!=front: continue
        s=1 if n%2 else -1; T=t/16; vx=(200+760*a)*1.0; vy=1500+1500*v; dr=1.7; e=(1-math.exp(-dr*T))/dr
        x=(-40 if s>0 else 1120)+s*vx*e*1.6+20*math.sin(ph+t*.3); y=1500-vy*e+260*T*T+90*T; c.save(); c.translate(x,y); c.rotate(ph+t*.22*s); c.scale(1,abs(math.cos(ph+t*.35))*.9+.1); k=1.35 if front else 1; c.rectangle(-15*k,-9*k,30*k,18*k); c.restore(); c.set_source_rgb(*hx(col)); c.fill()
def draw(c,S,x,y,sc,rot=0,ax=0,ay=0,sy=1):          # S placed so that its own point (ax,ay) lands on x,y
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc*sy); c.set_source_surface(S[0],-ax,-ay); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
# ---- MAX
MP=sprite(24,240,440,1030); mo=(24,240); mp=lambda x,y:((x-mo[0])*U,(y-mo[1])*U)
def maxs(lift,blink):
    p=MP; fx,fy=mp(281,700)
    if lift:
        yy,xx=np.mgrid[:p.shape[0],:p.shape[1]].astype(np.float32); w=np.exp(-((xx-fx)/40)**2-((yy-fy)/38)**2); p=cv2.remap(p,xx,yy-lift*w,cv2.INTER_LINEAR)
    S=surf(p); c=cairo.Context(S[0])
    if blink:
        for ex in(185,276):
            x,y=mp(ex,385.7); r=35.2*U; c.save(); c.new_path(); c.arc(x,y,r,0,7); c.clip(); c.rectangle(x-r,y-r,2*r,2*r*(1 if blink==2 else .62)); c.set_source_rgb(*hx('f6c07a')); c.fill(); yl=y+(.30 if blink==2 else .24)*r; c.move_to(x-r,yl); c.line_to(x+r,yl); c.set_source_rgb(*INK); c.set_line_width(6*U); c.stroke(); c.restore()
    return S
def gmax(i):
    d=i//2*2; on=1 if i>=16 else 0; S=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH); c=cairo.Context(S)
    k=.05*math.exp(-(i-16)/4) if on else 0; z=1+k+.0012*i; c.translate(540,1300); c.scale(z,z); c.translate(-540+(8*math.sin(i*2.4)*math.exp(-(i-16)/4) if on else 0),-1300)
    room(c,i/16,on); confetti(c,i-16,False)
    lift=(-20*sm((d-4)/6) if d<14 else (24 if d<20 else 24*(1-(d-20)/4) if d<24 else 0)); bl={22:1,24:2,26:2,28:1}.get(d,0); sc=2.25/U; M=maxs(lift,bl)
    if on:          # a light behind him
        g=cairo.RadialGradient(540,1290,60,540,1290,760); a=.75*math.exp(-(i-16)/9); g.add_color_stop_rgba(0,1,.86,.35,a); g.add_color_stop_rgba(1,1,.86,.35,0); c.set_source(g); c.paint()
    draw(c,M,540,1300,sc,0,*mp(231,735))
    if on and i<28:
        x,y=540+(281-231)*2.25,1300+(722-735)*2.25; q=(i-16)/12
        for n in range(10): a=n*math.pi/5+.3; r0,r1=36+150*q,60+190*q**.6; c.move_to(x+r0*math.cos(a),y+r0*math.sin(a)); c.line_to(x+r1*math.cos(a),y+r1*math.sin(a)); c.set_source_rgb(*hx('fff2a8')); c.set_line_width(13*(1-q)+1); c.set_line_cap(1); c.stroke()
    confetti(c,i-16,True)
    if i>=24:          # one piece ends on his hair; he does not care
        q=min(1,(i-23)/5); c.save(); c.translate(600-40*(1-q),330+90*q-90); c.rotate(.35+2*(1-q)); c.rectangle(-26,-15,52,30); c.restore(); c.set_source_rgb(*hx('ff4f8b')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if not on: c.identity_matrix(); c.set_source_rgba(.03,.04,.14,.5); c.paint(); g=cairo.RadialGradient(540,1290,40,540,1100,700); g.add_color_stop_rgba(0,.55,.75,1,.28); g.add_color_stop_rgba(1,.55,.75,1,0); c.set_source(g); c.paint()
    return np.ndarray((VH,VW,4),np.uint8,S.get_data())[...,2::-1].copy()
# ---- KEVIN
KP=sprite(1510,205,1905,1030); ko=(1510,205); kp=lambda u,v:((1550+u/3-ko[0])*U,(210+v/3-ko[1])*U)          # u,v = the 3x look at (1550,210)
def poly(P): m=np.zeros(KP.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([kp(*p) for p in P]).round().astype(int)],255); return cv2.GaussianBlur(m,(0,0),1).astype(np.float32)/255
brim=[(20,440),(70,434),(160,418),(250,404),(340,394),(410,400),(480,407),(540,401),(600,394),(700,404),(800,418),(880,436),(940,440)]
HM=poly(brim+[(940,0),(20,0)]); pix=lambda u,v:'%02x%02x%02x'%tuple(int(t) for t in KP[int(kp(u,v)[1]),int(kp(u,v)[0]),:3])
low=poly([(u,v+13) for u,v in brim]+[(940,0),(20,0)])
SM=poly([(20,100),(940,100),(940,560),(760,738),(634,738),(630,820),(622,860),(606,881),(342,881),(326,862),(318,820),(314,738),(180,738),(20,560)])*(1-low)
def part(m): q=KP.copy(); q[...,3]*=m; return q
HAT=surf(part(HM)); BS=surf(part(1-np.maximum(low,SM))); SK={}
for look in(0,1):
    B=surf(np.zeros_like(KP)); c=cairo.Context(B[0]); x,y=kp(475,420); ell(c,x,y,333,290,pix(475,460),22); T=surf(part(SM)); c.set_source_surface(T[0],0,0); c.paint()
    if look:
        for u in(345,605): ell(c,*kp(u+20,491),27,27,pix(u-30,560)); ell(c,*kp(u+4,575),20,20,'ffffff')
    SK[look]=B
def neck():
    B=surf(np.zeros_like(KP)); c=cairo.Context(B[0])
    for P in([(300,830),(400,832),(428,870),(425,940),(330,940)],[(650,830),(555,832),(522,870),(525,940),(620,940)]):
        c.new_path(); [c.line_to(*kp(*p)) for p in P]; c.close_path(); c.set_line_join(1); fs(c,'f5a53b',20)
    for v in(925,872,820): x,y=kp(475,v); ell(c,x,y,37,27,'f8f1e2',18)
    c.set_source_surface(BS[0],0,0); c.paint(); return B
BODY=neck()
def gkev(i):
    d=i//2*2; b=i/16; S=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH); c=cairo.Context(S); p=math.exp(-(b%1)*6); z=1+.03*p; c.translate(540,1300); c.scale(z,z); c.translate(-540,-1300)
    room(c,b+1,1); speaker(c,110,b); speaker(c,970,b); confetti(c,i+18,False); sc=2.3/U; cx,cy=540,1290; dip=9*math.exp(-(d%16)/3)
    for n in range(2):          # the push of the bass
        q=(b%1)*1.5-n*.25
        if 0<q<1:
            for x in(110,970): c.new_path(); c.arc(x,1370,150+230*q,0,7); c.set_source_rgba(1,.83,.3,.55*(1-q)); c.set_line_width(16*(1-q)+2); c.stroke()
    arc=lambda t,T,h:h*4*(t/T)*(1-t/T) if 0<t<T else 0
    ys=arc(d,16,160)+arc(d-16,6,26); yh=arc(d,22,225)+arc(d-22,6,20) ; rs=.20*math.sin(math.pi*2*d/16) if d<16 else .05*math.sin((d-16)*1.3)*math.exp(-(d-16)/5); rh=-.34*math.sin(math.pi*2*d/22) if d<22 else 0
    yh=max(yh,ys); A=kp(475,1440); draw(c,BODY,cx,cy+dip,sc,0,*A)
    J=kp(475,860); jx,jy=cx,cy+dip+(J[1]-A[1])*sc; draw(c,SK[1 if 2<=d<16 else 0],jx,jy-ys,sc,rs,*J)
    dx,dy=0,(kp(475,420)[1]-J[1])*sc; hx_,hy=(jx-dy*math.sin(rs),jy-ys+dy*math.cos(rs)); f=sm((yh-ys)/40); draw(c,HAT,hx_*(1-f)+jx*f,hy-(yh-ys),sc,rs*(1-f)+rh*f,*kp(475,420))
    confetti(c,i+18,True); return np.ndarray((VH,VW,4),np.uint8,S.get_data())[...,2::-1].copy()
def fr(g): return gmax(g) if g<32 else gkev(g-32)
if __name__=='__main__':
    if sys.argv[1]=='still':
        w=Image.new('RGB',(2160,1280)); [w.paste(Image.fromarray(fr(g)).resize((360,640)),(q%6*360,q//6*640)) for q,g in enumerate((2,12,16,20,24,30,32,36,40,46,50,60))]; w.save('view/gag.png')
    else:
        from multiprocessing import Pool; os.makedirs('pov/gag',exist_ok=True)
        def one(g): Image.fromarray(fr(g)).save(f'pov/gag/{g:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,range(64)))
