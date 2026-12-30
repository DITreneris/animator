import paths
import sys; from side import *; import side as SD
FPS=376/15; FW_=[(1919-1372,882),(1919-472,882)]     # facing right: rear, front
S['LION']=('2a1230','f6c23c',['GOLDEN LION']); SEQ=[5,4,3,6,1,0]; SD.HS.append(('4a2f6e',610,'LION'))
_px=SD.house
def flip(n): b,w=load(n); return b[:,::-1].copy(),[w[1][:,::-1].copy(),w[0][:,::-1].copy()]
def hopR(u): y,p=hop(u); return y,p     # the nose is now on the right
def wheel_at(w,c,deg): M=cv2.getRotationMatrix2D(c,deg,1); q=w.copy(); q[...,:3]*=q[...,3:]/255; o=cv2.warpAffine(q,M,(W,H)); o[...,:3]/=np.maximum(o[...,3:]/255,1e-3); return o
def bodyR(B,y,p): M=cv2.getRotationMatrix2D((919,860),p,1); M[1,2]-=y; q=B.copy(); q[...,:3]*=q[...,3:]/255; o=cv2.warpAffine(q,M,(W,H)); o[...,:3]/=np.maximum(o[...,3:]/255,1e-3); return o
def neon(a,X,Y,up,pulse):
    for rx,ry,s_,col in((800,74,.55,(120,40,190)),(620,46,.55+.35*pulse,(236,60,170))):
        g=np.clip(1.15-((X-985)/rx)**2-((Y-1000)/ry)**2,0,1)**.8; g=(np.ceil(g*3)/3*s_)[...,None]; a=a*(1-g*.75)+np.array(col,np.float32)*g*.75
    return np.where(((((X-985)/(740-up*3))**2+((Y-1010)/20)**2)<1)[...,None],a*.35,a)
def loopframe(i,K):
    u=i/256; a=street(u,-1); y,p=hop(u); a=neon(a,xx,yy,y,1-(u*16)%1); over(a,bodyR(K[0],y,p)); [over(a,w) for w in K[1]]; return a.clip(0,255).astype(np.uint8)
N,I1,I2=192,64,112; V=640/FPS; DT=V*I1+V*(I2-I1)/2; CX0,CW=1360,1040
def dist(i): j=min(i,I1); d=V*j; t=max(0,min(i,I2)-I1)/(I2-I1); return d+V*(I2-I1)*(t-t*t/2)
sm=lambda t:(lambda t:t*t*(3-2*t))(max(0,min(1,t)))
def casino(c,x,i):
    on=i>=128; b=(i%16)/16; pur=hx('5b1d58'); top=GY-900; w=CW
    px(c,x,top,w,900,pur,9); px(c,x-14,top-26,w+28,44,hx('8a2f7e'),7); [px(c,x+q,top,34,900,hx('7a2a74'),7) for q in(24,w-58)]
    for q in range(3):
        for r_ in range(2): px(c,x+110+q*300,top+44+r_*0+(0 if r_==0 else 0),110,120,hx('ffc95c' if (q+i//16)%2 else 'dfa04a'),6) if r_==0 else None
    sx,sy=x+90,top+200; px(c,sx,sy,w-180,210,hx('2a0c30'),10,34); n=26; 
    for k in range(2*n+12):
        if k<n: X,Y=sx+22+k*(w-224)/(n-1),sy+20
        elif k<2*n: X,Y=sx+22+(k-n)*(w-224)/(n-1),sy+190
        else: X,Y=(sx+22 if k%2 else sx+w-202),sy+20+((k-2*n)//2+1)*170/7
        lit=((k+i//4)%3==0) if not on else (k+i//2)%2==0; c.new_path(); c.arc(X,Y,8,0,7); c.set_source_rgb(*hx('fff0a8' if lit else '9a6a2c')); c.fill()
    text(c,'CASINO',x+w/2,sy+106,150,hx('ffd35c') if on or (i//8)%2 or i<96 else hx('c9973a'),w-300)
    px(c,x+w/2-170,sy+232,340,72,hx('b0205f') if on else hx('5a1a48'),7,20); text(c,'WE TAKE ALL',x+w/2,sy+268,50,hx('ffffff') if on else hx('a88aa0'),300)
    dx=x+w/2+70; o=sm((i-126)/12)          # the golden door; it opens on the beat
    c.new_path(); c.move_to(dx-150,GY); c.line_to(dx-150,GY-230); c.arc(dx,GY-230,150,math.pi,0); c.line_to(dx+150,GY); c.close_path(); c.set_source_rgb(*hx('ffe58c' if o>.05 else 'e0b040')); c.fill_preserve(); c.save(); c.clip()
    if o>.05:
        for k in range(9): a_=math.pi+(k+.5*((i//8)%2))*math.pi/8; c.move_to(dx,GY-60); c.line_to(dx+600*math.cos(a_),GY-60+600*math.sin(a_)); c.line_to(dx+600*math.cos(a_+.16),GY-60+600*math.sin(a_+.16)); c.close_path(); c.set_source_rgb(*hx('fff6cf')); c.fill()
    for sg in(-1,1): wd=150*(1-o*.86); q=dx+sg*150; px(c,min(q,q-sg*wd),GY-390,wd,395,hx('c8912c'),7); wd>60 and px(c,q-sg*wd+(sg*14 if sg>0 else -30),GY-190,16,60,hx('fff0a8'),4,8)
    c.restore(); c.new_path(); c.move_to(dx-150,GY); c.line_to(dx-150,GY-230); c.arc(dx,GY-230,150,math.pi,0); c.line_to(dx+150,GY); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*hx('ffc93c')); c.set_line_width(13); c.stroke()
    return dx
def scene(i):
    k=sm((i-78)/46); Z=1-.2*k; off=270*k; sft=DT-dist(i); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*hx('0e1433')); c.paint(); u=i/256
    for x,y,r in ST: c.new_sub_path(); c.arc(x,y*.8,r,0,7); c.set_source_rgb(.95,.93,.8); c.fill()
    fireworks(c,(u*1.0)%1); i>=128 and fireworks(c,(u+.47)%1)
    c.translate(960,1013); c.scale(Z,Z); c.translate(-960-off,-1013); R_=random.Random(5); fw=212; L0,L1=960+off-980/Z,960+off+980/Z
    B8=[(R_.randrange(420,640),0) for _ in range(8)]
    for m in range(-14,26):
        X=m*fw+(sft/2)
        if L0-fw<X<L1: h=B8[m%8][0]; px(c,X,GY-h,fw,h,hx('19214f'),4); [px(c,X+24+b*62,GY-h+30+a*70,30,38,hx('8a7040') if (a*3+b*5+m%8)%4==0 else hx('10173c'),0) for a in range(4) for b in range(3)]
    for q in range(12):
        X=CX0-(q+1)*HW+sft
        if L0-HW<X<L1: house(c,SEQ[q%6],X)
    for q in range(3):
        X=CX0+CW+q*HW+sft
        if L0-HW<X<L1: house(c,(3,5,4)[q],X)
    X=CX0+sft; dx=casino(c,X,i) if L0-CW<X<L1 else None
    c.rectangle(L0,GY,L1-L0,600); c.set_source_rgb(*hx('353d72')); c.fill(); c.rectangle(L0,GY+62,L1-L0,14); c.set_source_rgb(*hx('5a64a0')); c.fill(); c.rectangle(L0,GY+76,L1-L0,600); c.set_source_rgb(*hx('161d42')); c.fill()
    if dx:
        o=sm((i-126)/12)
        if o>0: c.move_to(dx-140,GY); c.line_to(dx+140,GY); c.line_to(dx+140+170*o,GY+215*o); c.line_to(dx-140-170*o,GY+215*o); c.close_path(); c.set_source_rgb(*hx('8f7355')); c.fill()
        c.move_to(dx-105,GY); c.line_to(dx+105,GY); c.line_to(dx+135,GY+66); c.line_to(dx-135,GY+66); c.close_path(); c.set_source_rgb(*hx('c4203c')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for q in range(-3,12):
        X=CX0-60-q*HW+sft
        if L0-200<X<L1+200 and q>=0:
            for a,b,cc in((230,30,'8f7355'),(150,19,'dcbf7e')): c.save(); c.translate(X,GY+34); c.scale(a,b); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx(cc)); c.fill()
            px(c,X-8,GY-640,16,672,hx('3b4478'),5); px(c,X-8,GY-648,120,14,hx('3b4478'),5,7); c.save(); c.translate(X+112,GY-628); c.scale(52,17); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hx('ffe08a')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for m in range(-10,30):
        X=m*282.7+sft-1400
        if L0-140<X<L1: px(c,X,1046,130,11,hx('f3e9c8'),0)
    s.flush(); a=np.ndarray((H,W,4),np.uint8,s.get_data())[...,:3].astype(np.float32); m=((a[...,2]>215)&(a[...,1]>165)&(a[...,0]<175)).astype(np.float32)[...,None]*a; m=cv2.GaussianBlur(cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),7); a+=cv2.resize(m,(W,H))*np.array([.10,.20,.26],np.float32)*(1.5 if i>=128 else 1); return a.clip(0,255)[...,::-1].copy(),Z,off
def arrive(i,KS):
    a,Z,off=scene(i); X=(xx-960)/Z+960+off; Y=(yy-1013)/Z+1013; b=i/16; p=b%1
    y,pt=hop(i/256)
    if I1<=i<I2: f=min(1,(i-I1)/8); y*=1-f; pt=pt*(1-f)-1.5*f; y-=5*f                      # the nose dives while he brakes
    elif I2<=i<128: t=(i-I2)/16; y=-5*(1-t)*math.cos(t*9); pt=-1.5*(1-t)*math.cos(t*9)          # and rocks back
    elif i>=128: up=math.sin(math.pi*p)**.8; k=int(b)%4; y=(46,20,46,20)[k]*up; pt=(3.0,-1.2,3.0,-1.2)[k]*up
    a=neon(a,X,Y,max(0,y),1-p); B,Ws=KS[(i//2)%32]; ang=-math.degrees(dist(i)/135); T=np.float32([[Z,0,960-Z*(960+off)],[0,Z,1013-Z*1013]]); 
    def put(L): q=L.copy(); q[...,:3]*=q[...,3:]/255; o=cv2.warpAffine(q,T,(W,H),flags=cv2.INTER_AREA if Z<1 else cv2.INTER_LINEAR); al=o[...,3:]/255; a[:]=a*(1-al)+o[...,:3]
    put(bodyR(B,y,pt)); [put(wheel_at(w,ce,ang)) for w,ce in zip(KS[0][1],FW_)]
    return a.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    KS=[flip(n) for n in range(1,33)]
    if sys.argv[1]=='still':
        O=[Image.fromarray(q) for q in(arrive(8,KS),arrive(70,KS),arrive(100,KS),arrive(120,KS),arrive(136,KS),loopframe(56,KS[28]))]; w=Image.new('RGB',(1920,1620)); [w.paste(o.resize((960,540)),(q%2*960,q//2*540)) for q,o in enumerate(O)]; w.save('view/cas.png')
    else:
        from multiprocessing import Pool; import os; [os.makedirs(f'pov/{q}',exist_ok=True) for q in('cas','right')]
        def one(i):
            if i<N: Image.fromarray(arrive(i,KS)).save(f'pov/cas/{i:03d}.png',compress_level=1)
            Image.fromarray(loopframe(i,KS[(i//2)%32])).save(f'pov/right/{i:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,range(256)))
