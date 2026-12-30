import paths
import sys,os; from mirz import *
import soundfile as sf
VW,VH=1080,1920; XT,XB=420,120          # more sky above, a little more below
_r=random.Random(9); SKY=[(_r.randrange(0,W),_r.randrange(0,XT+60),_r.choice([1.6,2.2,2.8])) for _ in range(70)]
FWX=[(700,150,'ff6b81',0.,150),(1180,240,'ffd35c',.45,170),(900,330,'86b8ff',.8,120)]
def ext(a,b):          # his 16:9 picture with the sky carried on upward; b = beats
    top=np.repeat(a[:1],XT,0); sky=(np.abs(top.astype(int)-np.array([14,20,51])).max(2)<10)[...,None]; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,XT); c=cairo.Context(s)
    for x,y,r in SKY: c.new_sub_path(); c.arc(x,y,r,0,7); c.set_source_rgb(.95,.93,.8); c.fill()
    for x,y,col,p,R in FWX:
        q=((b/2+p)%1)/.55
        if q<1:
            r1=R*(1-(1-q)**3); r0=R*max(0,(q-.35)/.65)**1.5
            for k in range(12): t=k*math.pi/6; c.move_to(x+r0*math.cos(t),y+r0*math.sin(t)); c.line_to(x+r1*math.cos(t),y+r1*math.sin(t)); c.set_source_rgb(*hx(col)); c.set_line_width(8*(1-q*.55)); c.set_line_cap(1); c.stroke()
    s.flush(); f=np.ndarray((XT,W,4),np.uint8,s.get_data()).astype(np.float32); al=f[...,3:]/255*sky; top=top*(1-al)+f[...,2::-1]*sky
    return np.vstack([top,a.astype(np.float32),np.broadcast_to(np.median(a[-1],0),(XB,W,3)).astype(np.float32)])
def vw(im,A,fl=cv2.INTER_CUBIC): return cv2.warpAffine(im.astype(np.float32),(A@np.array([[1,0,0],[0,1,-XT],[0,0,1.]]))[:2] if im.shape[0]>H else A[:2],(VW,VH),flags=fl,borderMode=cv2.BORDER_REPLICATE)
# ---- lips: the separated voice of the song -> one of his mouths, every second picture
def voice():
    o=[]; sr=44100
    for k in range(94,124,6): v,_=sf.read(f'v_{k:03d}.wav',always_2d=True); m=int(sr); o.append(v[m:m+6*sr].mean(1))
    v=np.r_[np.concatenate(o),np.zeros(sr)]; return v[int(1.2*sr):int(1.2*sr)+int(28.085*sr)],sr
def lips():
    v,sr=voice(); n=int(sr*2*15/376); F=[]
    for q in range(352):
        s=v[max(0,int((q+.35)*n)-n//2):int((q+.35)*n)+n//2+1]; s=np.pad(s,(0,max(0,n-len(s)))); P=np.abs(np.fft.rfft(s*np.hanning(len(s))))**2; f=np.fft.rfftfreq(len(s),1/sr); lo=P[(f>150)&(f<4000)].sum(); hi=P[f>=4500].sum(); b=(f>300)&(f<2800); F.append((np.sqrt((s**2).mean()),hi/(lo+hi+1e-9),(P[b]*f[b]).sum()/(P[b].sum()+1e-9)))
    F=np.array(F); r=F[:,0]/np.percentile(F[:,0],92); cm=np.median(F[r>.3,2]); out=[]; from scipy.ndimage import maximum_filter1d,minimum_filter1d; loc=maximum_filter1d(r,7); dip=(r==minimum_filter1d(r,5))&(r<.72*loc); r=r*np.clip(r/loc,.5,1)**.8; r=np.where(dip,np.where(r<.42*loc,.05,.2),r)
    for a,h,ce in zip(r,F[:,1],F[:,2]):
        rnd=ce<cm
        out.append(0 if a<.10 else (6 if a>.3 else 7) if h>.38 else 0 if a<.17 else (1 if rnd else 25) if a<.36 else (9 if rnd else 17) if a<.6 else (10 if rnd else 18) if a<.88 else (11 if rnd else 19))
    return out,r,F
import lips as LS
class D(dict):
    def __missing__(s,k): s[k]=don(k); return s[k]
MK=D()
class Lip:          # stands in for K in close(): picks the mouth by the film's own time
    def __init__(s,g): s.g=g
    def __getitem__(s,_): return MK[LS.idx(s.g)]
# ---- cameras (source 16:9 -> 1080x1920)
A0=np.array([[1.42,0,540-960*1.42],[0,1.42,1920-1080*1.42],[0,0,1.]]); C1=np.array([[1.5,0,540-955*1.5],[0,1.5,930-540*1.5],[0,0,1.]]); A1=C1@Mx
def camA(e):
    o=np.eye(3)
    for k in(0,1): s0,s1=A0[k,k],A1[k,k]; s=math.exp(math.log(s0)*(1-e)+math.log(s1)*e); w=(s-s0)/(s1-s0); o[k,k]=s; o[k,2]=A0[k,2]*(1-w)+A1[k,2]*w
    return o
RM=rrm(9,25,1911,1055,280).astype(np.float32)
def pov(g):          # film pictures 112..255
    i=g-112; b=i/16; c=close(i-Z1 if i>=Z1 else i-Z1+64,Lip(g)); v=ext(np.array(Image.open(f'pov/filmL/{i:03d}.png' if i<64 else f'pov/film/{min(i,255):03d}.png').convert('RGB')),b)
    if i<Z0: k=1+.03*i/Z0; return (vw(v,np.array([[k,0,540*(1-k)],[0,k,700*(1-k)],[0,0,1.]])@A0)).clip(0,255).astype(np.uint8)
    n=1 if i>=Z1 else 5; o=0
    for s in range(n):
        if i>=Z1: j=i-Z1; k=1+.045*math.exp(-j/3.2)*math.cos(j) if j<14 else 1.; k*=1+.012*(1-(j/16)%1)**3; k*=1+.05*j/80; A=np.array([[k,0,540*(1-k)],[0,k,930*(1-k)],[0,0,1.]])@A1; f=1
        else: e=ease((i+s*.055-Z0)/(Z1-Z0)); q=1+.03*(1-e); A=np.array([[q,0,540*(1-q)],[0,q,700*(1-q)],[0,0,1.]])@camA(e); f=max(0,min(1,(e-.12)/.3))
        w=vw(v,A,cv2.INTER_LINEAR)
        if i>=Z1: w=cv2.GaussianBlur(w,(0,0),9)*.55+np.array([6,8,24])
        if f>0: Mc=A@np.linalg.inv(Mx); w_=vw(c,Mc,cv2.INTER_CUBIC if i>=Z1 else cv2.INTER_LINEAR); m=vw(RM,Mc,cv2.INTER_LINEAR)[...,None]*f; w=w*(1-m)+w_*m
        o=o+w
    return (o/n).clip(0,255).astype(np.uint8)
# ---- side, close, with the money
R2=random.Random(21); BILLS=[(R2.uniform(-12,60),R2.uniform(-.55,.35),R2.uniform(.8,1.5),R2.uniform(0,6),R2.uniform(520,900)) for _ in range(40)]
def bill(c,x,y,s,rot,fl):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s*(.25+.75*abs(math.cos(fl)))); c.set_line_join(1); rr(c,-62,-33,124,66,7); c.set_source_rgb(*hx('7cc37a')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.rectangle(-50,-22,100,44); c.set_source_rgb(*hx('4f9a55')); c.set_line_width(4); c.stroke(); c.arc(0,0,17,0,7); c.set_source_rgb(*hx('ffd21f')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); text(c,'U',0,1,24,INK,40); c.restore()
def side9(g):          # film pictures 48..111
    i=g-48; a=ext(np.array(Image.open(f'pov/rightL/{i:03d}.png').convert('RGB')),i/16); q=i/64; z=1.50+.16*sm(q); k=z; X0=905+12*q; Y0=560-30*q
    A=np.array([[k,0,540-X0*k],[0,k,900-Y0*k],[0,0,1.]]); o=vw(a,A); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH); c=cairo.Context(s)
    for t0,dy,sz,ph,sp in BILLS:          # out of his open hand, back past the camera
        t=(i-t0)/16
        if 0<t<2.2: e=t; x=(640-X0)*k+540+(sp*1.15-430)*e-520*e*e; y=(405-Y0)*k+900+dy*520*e-760*e+640*e*e+22*math.sin(ph+t*7); bill(c,x,y,(.55+.75*e)*sz,math.sin(ph+t*4)*.6,ph+t*6)
    s.flush(); f=np.ndarray((VH,VW,4),np.uint8,s.get_data()).astype(np.float32); return (o*(1-f[...,3:]/255)+f[...,2::-1]).clip(0,255).astype(np.uint8)
sm=lambda t:(lambda t:t*t*(3-2*t))(max(0,min(1,t)))
def film(g): return side9(g) if g<112 else pov(g)
if __name__=='__main__':
    if sys.argv[1]=='still':
        w=Image.new('RGB',(2160,1280)); [w.paste(Image.fromarray(film(g)).resize((360,640)),(q%6*360,q//6*640)) for q,g in enumerate((66,74,80,108,112,140,165,169,173,178,205,250))]; w.save('view/vd.png')
    else:
        from multiprocessing import Pool; os.makedirs('pov/drive',exist_ok=True); [MK[LS.idx(g)] for g in range(150,256)]
        def one(g): Image.fromarray(film(g)).save(f'pov/drive/{g-48:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,range(int(sys.argv[2]),int(sys.argv[3]))))
