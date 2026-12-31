import paths
import sys; exec(open(BB+'aplus.py').read()); os.chdir(BB)
RW_,GAP,X0,CY,RH=185.6,22.4,199.2,600,250.6; PT=216
dad=Image.open(UPZ+'the-blueprint/rough_work/pic_hands/father_gemini/library_v1/father_library_A_business.png').convert('RGB').crop((388,5,552,165))
def dadcut():
    a=np.array(dad); m=np.zeros((a.shape[0]+2,a.shape[1]+2),np.uint8); b=a.copy()
    for p in((1,1),(a.shape[1]-2,1),(1,a.shape[0]-3),(a.shape[1]-2,a.shape[0]-3)): cv2.floodFill(b,m,p,0,(14,)*3,(14,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    al=255-m[1:-1,1:-1]; px6=[0,88,160,235,330,440,530,630,740,810,880,984]; py6=[2000,702,796,872,914,939,916,918,864,796,702,2000]; yb=np.interp(np.arange(al.shape[1])*6+3,px6,py6)/6; yb[:14]=117; yb[148:]=117; al[np.arange(al.shape[0])[:,None]>yb[None]]=0; return Image.fromarray(np.dstack([a,cv2.GaussianBlur(al,(0,0),.7)]))
DAD=dadcut().resize((int(164*1.12*2),int(160*1.12*2)),Image.LANCZOS)
def tile(k):
    S_=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(RW_*2),PT*2); c=cairo.Context(S_); c.scale(2,2); c.set_source_rgb(*SC.CREAM); c.paint(); x,y=RW_/2,PT/2
    if k=='7': SC.text(c,'7',x,y,190,(.86,.12,.2),stroke=12,scol=INK_)
    if k=='BAR':
        for q in(-1,0,1): SC.rr(c,x-78,y+q*52-23,156,46,10); c.set_source_rgb(*hx('1b1d2a')); c.fill_preserve(); c.set_source_rgb(*GOLD_); c.set_line_width(5); c.stroke(); SC.text(c,'BAR',x,y+q*52,38,GOLD_)
    if k=='U':
        c.save(); c.translate(x,y); c.rotate(-.18); SC.rr(c,-84,-44,168,88,8); c.set_source_rgb(*hx('6fbf73')); c.fill_preserve(); c.set_source_rgb(*INK_); c.set_line_width(7); c.stroke(); SC.rr(c,-72,-32,144,64,5); c.set_source_rgb(*hx('2f7d3b')); c.set_line_width(4); c.stroke(); c.restore()
        c.new_path(); c.arc(x,y,60,0,7); c.set_source_rgb(*GOLD_); c.fill_preserve(); c.set_source_rgb(*INK_); c.set_line_width(8); c.stroke(); c.arc(x,y,47,0,7); c.set_source_rgb(*hx('c98a17')); c.set_line_width(4); c.stroke(); SC.text(c,'U',x,y,84,INK_)
    if k=='A':
        c.move_to(x,y-30); c.curve_to(x-30,y-62,x-88,y-46,x-74,y+18); c.curve_to(x-62,y+80,x-24,y+84,x,y+68); c.curve_to(x+24,y+84,x+62,y+80,x+74,y+18); c.curve_to(x+88,y-46,x+30,y-62,x,y-30); c.close_path(); c.set_source_rgb(*hx('d9264a')); c.fill_preserve(); c.set_source_rgb(*INK_); c.set_line_width(8); c.stroke()
        c.move_to(x,y-32); c.curve_to(x,y-54,x+6,y-68,x+16,y-78); c.set_source_rgb(*hx('5b3524')); c.set_line_width(10); c.set_line_cap(1); c.stroke(); c.move_to(x+10,y-60); c.curve_to(x+30,y-88,x+62,y-82,x+70,y-66); c.curve_to(x+50,y-46,x+26,y-46,x+10,y-60); c.set_source_rgb(*hx('4fae5a')); c.fill_preserve(); c.set_source_rgb(*INK_); c.set_line_width(6); c.stroke()
        c.save(); c.translate(x-42,y-4); c.rotate(.4); c.scale(9,20); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(1,1,1,.65); c.fill()
    if k=='BUG': flyb(c,x,y-12,158,lid=.12)
    if k=='DAD': c.save(); c.translate(x-DAD.width/4,y-DAD.height/4+4); c.scale(.5,.5); s,_1=srf(DAD); c.set_source_surface(s,0,0); c.paint(); c.restore()
    S_.flush(); a=np.ndarray((PT*2,S_.get_stride()//4,4),np.uint8,S_.get_data())[:,:int(RW_*2),2::-1].astype(np.float32); return a
T_={k:tile(k) for k in('7','BAR','U','A','BUG','DAD')}
STRIP=['BUG','DAD','7','U','A','BAR','7','U']                # from the bottom up as it falls: the last ones to come are DAD, then BUG
ROLL=[np.vstack([T_[k] for k in q]) for q in(['BUG','A','7','DAD','U','BAR','7','A'],['BUG','DAD','BAR','U','7','A','BAR','U'],STRIP)]
def reel(r,off,blur):      # off in tiles: 0 = BUG in the middle; growing off = earlier in the spin
    R_=ROLL[r]; n=R_.shape[0]; hh=int(RH*2); acc=0; m=8 if blur>.12 else 1
    for q in range(m):
        o=off+blur*(q/m-.5); top=int(round((o+.5)*PT*2-hh/2)); acc=acc+R_[np.arange(top,top+hh)%n]
    a=acc/m; yy=np.linspace(-1,1,hh)[:,None,None]; a=a*(1-.42*np.abs(yy)**3.2); return cv2.resize(a.astype(np.float32),(int(RW_),int(RH)),interpolation=cv2.INTER_AREA)
def pos(r,t):              # where the reel is at picture t; the stops land on beats: 12, 28, then DAD 44, BUG 60
    if t<4: return (4,12,21)[r],0
    if r<2:
        E=(12,28)[r]
        if t>=E: d=t-E; return -.10*math.exp(-d/2.2)*math.cos(d*1.5),0
        return (E-t)*.5,min(.5,(t-3)*.13)
    if t<28: return 1+16*.18+(28-t)*.71333,min(.7,(t-3)*.18)
    if t<44: q=(44-t)/16; return 1+16*.18*q**1.9,.30*q
    if t<58: d=t-44; return 1-.05*math.exp(-d/2)*math.cos(d*1.4)-(.06*max(0,(d-9)/5)**2*math.cos(d*2.2) if d>9 else 0),0
    if t<60: return 1-(t-57)/3,.4
    d=t-60; return -.13*math.exp(-d/2.4)*math.cos(d*1.4),0
MSK=None
def machine(lit,b,look):
    SC.LEVER=(950,5000); SC.CASINO_STATE[0]='rest'; SC.CASINO_COUNTER[0]=' '; SC.CASINO_WIN[0]=(lit,b); S_=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920); c=cairo.Context(S_); SC.casino_insert(c); S_.flush(); return np.ndarray((1920,1080,4),np.uint8,S_.get_data())[...,2::-1].astype(np.float32).copy()
MM={(l,b):machine(l,b,0) for l,b in((0,0),(0,6),(0,13),(1,13),(1,6))}
R0=random.Random(9); BUGS=[(60.6+k*.58,R0.uniform(-11.5,11.5),R0.uniform(-20,-31),R0.uniform(130,300),R0.uniform(-.5,.5)) for k in range(30)]
def slot(t):
    lose=t>=60; k=(1,13) if lose and int(t)%4<2 else (1,6) if lose else (0,(0,6,13)[int(t/3)%3]); a=MM[k].copy(); 
    for r in range(3):
        o,bl=pos(r,t); q=reel(r,o,bl); x=int(round(X0+r*(RW_+GAP))); m=np.zeros((int(RH),int(RW_)),np.float32); cv2.rectangle(m,(8,8),(int(RW_)-9,int(RH)-9),1,-1); m=cv2.GaussianBlur(m,(0,0),1.0)[...,None]; w=a[CY:CY+int(RH),x:x+int(RW_)]; a[CY:CY+int(RH),x:x+int(RW_)]=w*(1-m)+q*m
    S_=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920); c=cairo.Context(S_); st=lambda w=8:(c.set_source_rgb(*INK_),c.set_line_width(w),c.stroke())
    if 44<=t<58 or lose:                                     # a gold frame on the reel that decides, red when it is lost
        for r in(range(3) if lose else(2,)): SC.rr(c,X0+r*(RW_+GAP)-5,CY-5,RW_+10,RH+10,20); c.set_source_rgb(*INK_); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*(hx('ff3b4e') if lose else GOLD_)); c.set_line_width(11); c.stroke()
    y0=CY+RH+GAP*3.2; SC.rr(c,500-640*.42,y0,640*.84,640*.16,19); c.set_source_rgb(*hx('0c1020')); c.fill_preserve(); st()
    if not lose: SC.text(c,'$1,000,000',500,y0+51,74,hx('8df0a0') if int(t/2)%4 else hx('3b7a4c'))
    else: f=min(1,(t-59)/3); c.save(); c.translate(500,y0+51); c.scale(1+.35*math.exp(-(t-60)/4),f); SC.text(c,'-$1,000,000',0,0,70,(1,.25,.28)); c.restore()
    g=0 if t<1 else (min(1,(t-1)/4) if t<8 else max(0,1-(t-8)/7)); an=math.radians(6+118*g); bx,by=950,880; ex,ey=bx+300*math.sin(an)*.42+20,by-300*math.cos(an)
    SC.rr(c,bx-22,by-30,44,90,14); c.set_source_rgb(*hx('c9d2de')); c.fill_preserve(); st(6)
    for w,q in((26,INK_),(14,hx('dde4ee'))): c.move_to(bx,by); c.line_to(ex,ey); c.set_source_rgb(*q); c.set_line_width(w); c.set_line_cap(1); c.stroke()
    c.new_path(); c.arc(ex,ey,42,0,7); c.set_source_rgb(*hx('e0263c')); c.fill_preserve(); st(8)
    if lose:                                                 # it pays out in bugs
        L=[]
        for (t0,vx,vy,w,ro) in BUGS:
            d=t-t0
            if d>0: s=min(1,.25+d/9); X=500+vx*d*1.5; Y=1455+vy*d*.9+1.55*d*d; L.append((s*w,X,Y,ro+math.sin(d)*.15))
        for w,X,Y,ro in sorted(L): flyb(c,X,Y,w,lid=.1,rot=ro)
    S_.flush(); o=np.ndarray((1920,1080,4),np.uint8,S_.get_data()).astype(np.float32); a=a*(1-o[...,3:]/255)+o[...,2::-1]
    e=lambda x:(lambda q:q*q*(3-2*q))(min(1,max(0,x)))
    p=e((t-26)/18); z=1.12+.42*p if t<60 else 1.12+.06*math.exp(-(t-60)/6); fx,fy=((560,1000),(505,735)) ; px_=fx[0]+(fy[0]-fx[0])*(p if t<60 else 0); py_=fx[1]+(fy[1]-fx[1])*(p if t<60 else 0); oy=960-60*(p if t<60 else 0)
    sx,sy=((11*math.exp(-(t-60)/7)*math.sin(t*2.9),14*math.exp(-(t-60)/7)*math.cos(t*2.3)) if lose else (0,0))
    M=np.float32([[z,0,540-px_*z+sx],[0,z,oy-py_*z+sy]]); return cv2.warpAffine(a,M,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still': w=Image.new('RGB',(2160,1280)); [w.paste(Image.fromarray(slot(t)).resize((360,640)),(q%6*360,q//6*640)) for q,t in enumerate((2,8,13,30,40,48,57,59,62,68,76,85))]; w.save('view/slot.png')
    else:
        from multiprocessing import Pool; os.makedirs('pov/slot',exist_ok=True)
        def one(t): Image.fromarray(slot(t)).save(f'pov/slot/{t:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,range(92)))
