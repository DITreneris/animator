import paths
import sys; from city import *; import city as CT
WH=[(472,882),(1372,882)]; RW=135.2; LP=2*math.pi*135*4; HW=LP/6     # the street moves exactly as fast as the wheels roll
yy,xx=np.mgrid[:H,:W].astype(np.float32)
def load(n): return loadp(f'rep/{n:03d}.png')
def loadp(p):
    a=np.array(Image.open(p).convert('RGB')).astype(np.float32); ex=a[...,1]-np.maximum(a[...,0],a[...,2]); ex=cv2.GaussianBlur(ex,(0,0),.8)
    al=np.clip((225-ex)/165,0,1); al[al<.06]=0; a[...,1]=np.where(ex>8,np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])),a[...,1]); e=(al<.97)&(al>0); a[e]=np.minimum(a[e],np.array([70,34,30],np.float32))
    red=(a[...,0]>120)&(a[...,1]<a[...,0]*.34)&(yy>560); a[red]*=np.array([.86,.62,.9],np.float32)
    k=np.dstack([a,al*255]); wheels=[]; body=k.copy()
    for cx,cy in WH:
        d=np.hypot(xx-cx,yy-cy); m=np.clip(RW+.5-d,0,1); w=k.copy(); w[...,3]*=m; wheels.append(w); arch=d<RW+8; body[arch&(yy<948)]=(16,14,26,255); body[arch&(yy>=948)]=(0,0,0,0)
    return body,wheels
def over(bg,L): a=L[...,3:]/255; bg*=1-a; bg+=L[...,:3]*a
def hop(u):         # on the beat: a small bounce, the nose and the tail in turn; every fourth beat a real hop
    b=u*16; k=int(b)%4; p=b%1; up=math.sin(math.pi*p)**.8; A=(13,13,13,34)[k]; pit=(1.0,-.8,1.0,2.3)[k]; return A*up,pit*up
def body_at(B,u):
    y,p=hop(u); M=cv2.getRotationMatrix2D((1000,860),-p,1); M[1,2]-=y; B=B.copy(); B[...,:3]*=B[...,3:]/255; o=cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_LINEAR); o[...,:3]/=np.maximum(o[...,3:]/255,1e-3); return o
def px(c,x,y,w,h,col,lw=6,r=0):
    c.new_path(); rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h); c.set_source_rgb(*col); c.fill_preserve() if lw else c.fill()
    if lw: c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()
HS=[('6a2f62',560,'BAGELS'),('2f3f86',690,'UPTIMEZ'),('3d2a6e',600,'CASINO'),('24566e',540,'OTTO'),('6b3148',650,'TV'),('2f3a80',580,'FLOWERS')]
GY=800
def house(c,i,x):
    col,h,k=HS[i]; r=random.Random(i+40); col=hx(col); top=GY-h; px(c,x,top,HW,h,col,8); px(c,x-6,top-16,HW+12,30,tuple(min(1,v*1.3) for v in col),6)
    for a in range(int((h-330)//120)+1):
        for b in range(4): px(c,x+46+b*126,top+44+a*118,84,82,hx(r.choice(['ffc95c','dfa04a','131a40','131a40','182050'])),6)
    px(c,x+34,GY-205,330,150,hx('ffcf66'),7); px(c,x+410,GY-215,118,215,hx('15183a'),7); aw=hx({'BAGELS':'e8a33c','UPTIMEZ':'2fb574','CASINO':'b0407a','OTTO':'5fb8b8','TV':'d9264a','FLOWERS':'e889ad','LION':'f6c23c'}[k])
    for b in range(8): c.new_path(); c.move_to(x+34+b*42,GY-262); c.line_to(x+76+b*42,GY-262); c.line_to(x+71+b*45,GY-196); c.line_to(x+26+b*45,GY-196); c.close_path(); c.set_source_rgb(*(tuple(v*.85 for v in aw) if b%2 else (.8,.78,.8))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    y=GY-362; w=330
    if k=='UPTIMEZ': px(c,x+30,y-10,480,96,hx('fbf6e6'),8,18); q=440/LOGO.width; c.save(); c.translate(x+50,y+38-LOGO.height*q/2); c.scale(q,q); c.set_source_surface(LS,0,0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    else: bg,fg,tx=S[k]; px(c,x+40,y,w,84,hx(bg),8,20); text(c,' '.join(tx[:1]),x+40+w/2,y+43,62,hx(fg),w-40)
def street(u,dr=1):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*hx('0e1433')); c.paint()
    for x,y,r in ST: c.new_sub_path(); c.arc(x,y*.8,r,0,7); c.set_source_rgb(.95,.93,.8); c.fill()
    fireworks(c,u); d=(dr*u*LP)%LP; R_=random.Random(5); fw=LP/2/8
    blk=[(R_.randrange(420,640),R_.random()) for _ in range(8)]
    for i in range(-1,14):          # far roofs, half the speed
        h,q=blk[i%8]; x=i*fw+(d/2)%(fw*8)-fw*8*0; 
        for X in(x,x-fw*8): 
            if -fw<X<W: px(c,X,GY-h,fw,h,hx('19214f'),4); [px(c,X+24+b*62,GY-h+30+a*70,30,38,hx('8a7040') if (a*3+b*5+i%8)%4==0 else hx('10173c'),0) for a in range(4) for b in range(3)]
    for i in range(6):
        for m in(-1,0,1):
            x=i*HW+d+m*LP-HW
            if -HW-20<x<W+20: house(c,i,x)
    c.rectangle(0,GY,W,H-GY); c.set_source_rgb(*hx('353d72')); c.fill(); c.rectangle(0,GY+62,W,14); c.set_source_rgb(*hx('5a64a0')); c.fill(); c.rectangle(0,GY+76,W,H); c.set_source_rgb(*hx('161d42')); c.fill()
    for i in range(12):
        x=((i+.5)*LP/12+d)%LP-200
        if x<W+200:
            if i%2==0:
                for a,b,cc in((230,30,'8f7355'),(150,19,'dcbf7e')): c.save(); c.translate(x,GY+34); c.scale(a,b); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx(cc)); c.fill()
                px(c,x-8,GY-640,16,672,hx('3b4478'),5); px(c,x-8,GY-648,120,14,hx('3b4478'),5,7); c.save(); c.translate(x+112,GY-628); c.scale(52,17); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx('ffe08a')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        X=(i*LP/12+d)%LP-160; px(c,X,1046,130,11,hx('f3e9c8'),0)
    s.flush(); a=np.ndarray((H,W,4),np.uint8,s.get_data())[...,:3].astype(np.float32); m=((a[...,2]>215)&(a[...,1]>165)&(a[...,0]<175)).astype(np.float32)[...,None]*a; m=cv2.GaussianBlur(cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),7); a+=cv2.resize(m,(W,H))*np.array([.10,.20,.26],np.float32); return a.clip(0,255)[...,::-1].copy()
def frame(u,K):
    a=street(u); up,p=hop(u); pulse=1-(u*16)%1
    for rx,ry,s_,col in((800,74,.55,(120,40,190)),(620,46,.55+.35*pulse,(236,60,170))):      # neon under the car, brighter on the beat
        g=np.clip(1.15-((xx-930)/rx)**2-((yy-1000)/ry)**2,0,1)**.8; g=(np.ceil(g*3)/3*s_)[...,None]; a=a*(1-g*.75)+np.array(col,np.float32)*g*.75
    sh=(((xx-930)/(740-up*3))**2+((yy-1010)/20)**2<1)[...,None]; a=np.where(sh,a*.35,a); B,Ws=K
    for w,(cx,cy) in zip(Ws,WH): pass
    b=body_at(B,u); over(a,b)
    for w in Ws: over(a,w)
    return a.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still':
        O=[Image.fromarray(frame(i/256,load((i//2)%32+1))) for i in(0,56,122,184)]; w=Image.new('RGB',(1920,1080)); [w.paste(o.resize((960,540)),(q%2*960,q//2*540)) for q,o in enumerate(O)]; w.save('view/side.png')
    else:
        from multiprocessing import Pool
        import os; os.makedirs('pov/side',exist_ok=True); KS=[load(n) for n in range(1,33)]
        def one(i): Image.fromarray(frame(i/256,KS[(i//2)%32])).save(f'pov/side/{i:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,range(256)))
