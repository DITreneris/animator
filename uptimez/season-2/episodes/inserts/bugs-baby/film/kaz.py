import paths
import sys,os; from casino import *
from side import loadp
from bugs import flyc
VW,VH=1080,1920; vy,vx=np.mgrid[:VH,:VW].astype(np.float32)
MODE=['in']; ZF=1080/190; DX,DY=1950.,GY-169.          # the camera's way in: the golden door fills the picture
def camv(i):
    Z,cx,gy=cam0(i)
    if MODE[0]=='in' and i>130:
        q=(i-130)/34; q=min(1,q); q=q*q*(3-2*q); Zn=math.exp(math.log(Z)+(math.log(ZF)-math.log(Z))*q); w=(Zn-Z)/(ZF-Z); tx=540-Z*cx; ty=gy-Z*1013; txf=540-ZF*DX; tyf=960-ZF*DY; tx+=(txf-tx)*w; ty+=(tyf-ty)*w; return Zn,(540-tx)/Zn,ty+Zn*1013
    return Z,cx,gy
def cam0(i):
    k=sm((i-70)/46); q=sm((i-128)/110); return 1.26+(.77-1.26)*k+.012*q,1010+470*k,1640-160*k
FONT={'2':'111001111100111','0':'111101101101111','7':'111001001001001'}; PX_,PY_=61,98; DGX=[540+(k-1.5)*4.05*PX_ for k in range(4)]; DY0=246          # the swarm spells 2027
def dpath(k): X=DGX[k]; x0,x1=X-PX_,X+PX_; Y=[DY0+r*PY_ for r in range(5)]; return {'2':[(x0,Y[0]),(x1,Y[0]),(x1,Y[2]),(x0,Y[2]),(x0,Y[4]),(x1,Y[4])],'0':[(x0,Y[0]),(x1,Y[0]),(x1,Y[4]),(x0,Y[4]),(x0,Y[0])],'7':[(x0,Y[0]),(x1,Y[0]),(x1,Y[4])]}['2027'[k]]
SL=[]          # one fly every step along the line of each digit, corners always filled
for k in range(4):
    P=dpath(k)
    for (ax,ay),(bx,by) in zip(P,P[1:]):
        n=round(math.hypot(bx-ax,by-ay)/(61 if ay==by else 49)); SL+=[(ax+(bx-ax)*q/n,ay+(by-ay)*q/n) for q in range(n)]
    if P[0]!=P[-1]: SL.append(P[-1])
_o=random.Random(4); ORD=sorted(range(len(SL)),key=lambda n:abs(SL[n][0]-540)+abs(SL[n][1]-DY0-2*PY_)*.6); ORD=ORD[:1]+_o.sample(ORD[1:],len(ORD)-1)
T0=[144,152,152.6,160,160.5,161,161.5]+[168+.5*k for k in range(13)]+[176+15*k/max(1,len(SL)-20) for k in range(len(SL)-20)]     # 1, 2, 4... twenty, and it does not stop
def sign27(c,i):          # behind them the number lights up when the last one is in place
    g=sm((i-205)/5)
    if g<=0: return
    for w_,co,al in((74,'ff8a2e',.45),(54,'ffcf45',.95)):
        for k,ch in enumerate('2027'):
            c.new_path()
            for q,p in enumerate(dpath(k)): (c.line_to if q else c.move_to)(*p)
            c.set_line_join(1); c.set_line_cap(1); c.set_line_width(w_+14*math.exp(-((i-208)%16)/3)); c.set_source_rgba(*hx(co),al*g); c.stroke()
def lights(c,i):
    g=sm((i-172)/10) if MODE[0]=='fin' else 0
    if g>0:                 # the stage lights behind the choir
        c.save(); c.rectangle(0,0,VW,VH); c.clip(); c.translate(540,500)
        for r_,q_ in((1500*g,'1b2560'),): c.new_path(); c.arc(0,0,r_,0,7); c.set_source_rgb(*hx(q_)); c.fill()
        for a in range(12): th=a*math.pi/6+i*.012; c.move_to(0,0); c.line_to(1700*g*math.cos(th),1700*g*math.sin(th)); c.line_to(1700*g*math.cos(th+.26),1700*g*math.sin(th+.26)); c.close_path(); c.set_source_rgb(*hx('2c3a86' if a%2 else '4a2f86')); c.fill()
        c.restore()
SLOT0=np.array(Image.open(BB+'pov/slot/000.png').convert('RGB')).astype(np.float32)
def inside(a,X,Y,Z,i):          # through the open door: the machine that waits in there
    M=np.float32([[1080/190*0+Z/ZF,0,0],[0,Z/ZF,0]]); mx=((X-DX)*ZF+540).astype(np.float32); my=((Y-DY)*ZF+960).astype(np.float32); q=cv2.remap(SLOT0,mx,my,cv2.INTER_AREA if Z<2 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if Z<2.5: q=cv2.remap(cv2.resize(SLOT0,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),mx*.25,my*.25,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    o=sm((i-126)/12); half=150*o*.86; m=np.clip((half-np.abs(X-DX))*Z+.5,0,1)*np.clip((GY-Y)*Z+.5,0,1)*np.where(Y<GY-230,np.clip((143-np.hypot(X-DX,Y-(GY-230)))*Z+.5,0,1),1.); w=(m*sm((i-128)/10))[...,None]; g=sm((Z-.7)/2.2); q=q*(.55+.45*g)+np.array([255,225,130],np.float32)*(.45*(1-g)); return (a*(1-w)+q*w).astype(a.dtype)
def swarm(c,i,dx,dy,lead=0):
    b=i/16; p=b%1; bob=math.sin(math.pi*p)**.8; L=[]
    for n,(sl,t0) in enumerate(zip(ORD,T0)):
        d=i-t0
        if d<=0: continue
        X,Y=SL[sl]; q=min(1,d/17); e=1-(1-q)**2.6; hx_=dx+(X-dx)*e+math.sin(q*math.pi*2+n)*70*(1-q); hy=dy+(Y-dy)*e-0; w=36+(88-36)*sm(q*1.05); w*=1+(1.6*(1-sm((i-172)/8)) if n==0 else 0)*sm(q)
        on=q>=1; sg=1 if (sl+int(b))%2 else -1; y=hy-(12*bob if on else 0); w*=1+.05*(bob if on else 0)
        sing=(i>=192 and on) or (n==0 and on); m=(3+8*bob) if sing else 0
        if on and i>=208: st=(1 if int(round((Y-262)/138))%2 else -1)*min(1,(i-208)/8); x_=st*0*math.sin(math.pi*(i-208)/16)
        else: x_=0
        hx_+=x_
        big=max(0,(i-306)/29) if n==0 else 0
        if big>0: g=big**1.7; w=w*(1-g)+math.exp(math.log(w)+(math.log(6400)-math.log(w))*big**1.15)*1.0 if False else math.exp(math.log(w)+(math.log(6400)-math.log(w))*big**1.25); f=min(1,big*1.35); hx_+=(540-hx_)*f; m=8+26*min(1,big*1.5); y+=(960-y-w/100*(4+m*.35)*big)*f
        L.append((99999 if big>0 else Y if on else 9999,hx_,y,w,dict(lid=.12*max(0,1-big*3),wing_a=-.62+(.42 if (i+n)%2 else -.12),rot=(sg*.10*bob if not big else 0) if on else (X-hx_)/900,mouth=m,arm=None)))
    for _,x,y,w,kw in sorted(L,key=lambda q:q[0]):
        if (_==99999)==bool(lead): flyc(c,x,y,w,**kw)
def scene(i):
    Z,cx,gy=camv(i); sft=DT-dist(i); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH); c=cairo.Context(s); c.set_source_rgb(*hx('0e1433')); c.paint(); u=i/256
    for x,y,r in ST: c.new_sub_path(); c.arc(x*.5625,y*2.4,r,0,7); c.set_source_rgb(.95,.93,.8); c.fill()
    lights(c,i); c.save(); c.translate(-400,250); fireworks(c,(u*1.0)%1); c.restore()
    c.translate(540,gy); c.scale(Z,Z); c.translate(-cx,-1013); R_=random.Random(5); fw=212; L0,L1=cx-560/Z,cx+560/Z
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
    c.rectangle(L0,GY,L1-L0,600); c.set_source_rgb(*hx('353d72')); c.fill(); c.rectangle(L0,GY+62,L1-L0,14); c.set_source_rgb(*hx('5a64a0')); c.fill(); c.rectangle(L0,GY+76,L1-L0,1200); c.set_source_rgb(*hx('161d42')); c.fill()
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
    c.identity_matrix(); MODE[0]=='fin' and sign27(c,i); MODE[0]=='fin' and swarm(c,i,540+(dx-cx)*Z if dx else 0,gy+(GY-150-1013)*Z)
    s.flush(); a=np.ndarray((VH,VW,4),np.uint8,s.get_data())[...,:3].astype(np.float32); m=((a[...,2]>215)&(a[...,1]>165)&(a[...,0]<175)).astype(np.float32)[...,None]*a; m=cv2.GaussianBlur(cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),7); a+=cv2.resize(m,(VW,VH))*np.array([.10,.20,.26],np.float32)*(1.5 if i>=128 else 1); return a.clip(0,255)[...,::-1].copy(),Z,cx,gy
def arrive(i,KS):
    a,Z,cx,gy=scene(i); X=(vx-540)/Z+cx; Y=(vy-gy)/Z+1013
    if MODE[0]=='in' and i>126: a=inside(a,X,Y,Z,i)
    b=i/16; p=b%1
    y,pt=hop(i/256)
    if I1<=i<I2: f=min(1,(i-I1)/8); y*=1-f; pt=pt*(1-f)-1.5*f; y-=5*f                      # the nose dives while he brakes
    elif I2<=i<128: t=(i-I2)/16; y=-5*(1-t)*math.cos(t*9); pt=-1.5*(1-t)*math.cos(t*9)          # and rocks back
    elif i>=128: up=math.sin(math.pi*p)**.8; k=int(b)%4; y=(46,20,46,20)[k]*up; pt=(3.0,-1.2,3.0,-1.2)[k]*up
    a=neon(a,X,Y,max(0,y),1-p); B,Ws=KS[(i//2)%32]; ang=-math.degrees(dist(i)/135); T=np.float32([[Z,0,540-Z*cx],[0,Z,gy-Z*1013]]); 
    def put(L): q=L.copy(); q[...,:3]*=q[...,3:]/255; o=cv2.warpAffine(q,T,(VW,VH),flags=cv2.INTER_AREA if Z<1 else cv2.INTER_LINEAR); al=o[...,3:]/255; a[:]=a*(1-al)+o[...,:3]
    put(bodyR(B,y,pt)); [put(wheel_at(w,ce,ang)) for w,ce in zip(Ws,FW_)]
    if MODE[0]=='fin' and i>306:          # the leader comes at the lens in front of the car
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH); c=cairo.Context(s); swarm(c,i,540+(CX0+DT-dist(i)+350-cx)*Z,gy+(GY-150-1013)*Z,1); s.flush(); o=np.ndarray((VH,VW,4),np.uint8,s.get_data()).astype(np.float32); a=a*(1-o[...,3:]/255)+o[...,2::-1]
    return a.clip(0,255).astype(np.uint8)

import lips as LS
class LK:          # his car pictures, each with the mouth of the film's own moment
    def __init__(s): s.g=0; s.c={}; s.w={n:flip(n) for n in range(1,33)}
    def __getitem__(s,q):
        k=(q+1,LS.idx(s.g))
        if k not in s.c:
            p=f'rep/{q+1:03d}.png'; a=np.array(Image.open(p).convert('RGB')).astype(np.float32); a=LS.relip(a,LS.lenses(a,(600,100,1300,560),46),k[1]); f=f'rep/L_{os.getpid()}.png'; Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f,compress_level=0); b,_=loadp(f); s.c[k]=b[:,::-1].copy()
            if len(s.c)>5: s.c.pop(next(iter(s.c)))
        return s.c.get(k) if k in s.c else None,s.w[q+1][1]
def film(g,KS):          # g = the picture in the whole film, 320..703
    KS.g=g
    if g<420: MODE[0]='in'; return arrive(g-256,KS)
    if g<512: return np.array(Image.open(BB+f'pov/slot/{g-420:03d}.png').convert('RGB'))
    MODE[0]='fin'; a=arrive(g-368,KS); return (a*(1 if g<698 else max(0,1-(g-697)/6))).astype(np.uint8)
if __name__=='__main__':
    KS=LK()
    if sys.argv[1]=='still': O=[Image.fromarray(film(g,KS)).resize((360,640)) for g in(376,386,396,406,413,419,470,524,560,640,684,693)]; w=Image.new('RGB',(2160,1280)); [w.paste(o,(q%6*360,q//6*640)) for q,o in enumerate(O)]; w.save('view/vert.png')
    else:
        from multiprocessing import Pool; import os; os.makedirs('pov/end',exist_ok=True)
        def one(g): Image.fromarray(film(g,KS)).save(f'pov/end/{g-320:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,range(int(sys.argv[2]),int(sys.argv[3]))))
