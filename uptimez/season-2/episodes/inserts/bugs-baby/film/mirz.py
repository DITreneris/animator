import paths
import sys; from city import *; import city as CT
CT.hq=lambda c:None
yy,xx=np.mgrid[:H,:W].astype(np.float32)
def rrm(x0,y0,x1,y1,r): qx=np.maximum(np.maximum(x0+r-xx,xx-(x1-r)),0); qy=np.maximum(np.maximum(y0+r-yy,yy-(y1-r)),0); return np.clip(r-np.hypot(qx,qy)+.5,0,1)*((xx>=x0-1)&(xx<=x1+1)&(yy>=y0-1)&(yy<=y1+1))
IN=rrm(108,127,1812,955,190)[...,None]; BG=np.array([25,34,82],np.float32)
def don(k):
    a=np.array(Image.open(f'mz/{13+k%32:04d}.png').convert('RGB')).astype(np.float32); L=a[846:915,734:870].copy(); a[846:915,1039:1175]=L[:,::-1]
    bg=a[400,300]; al=np.clip((np.abs(a-bg).max(2)-7)/26,0,1); al[(xx<540)|(xx>1400)|(yy<130)|(yy>954)]=0; al=al[...,None]
    d=np.where(al>.02,(a-bg*(1-al))/np.maximum(al,.02),0).clip(0,255); return a,d,al
def face(d,u):      # u in beats
    d=d.copy(); q=(u*.5)%1
    if q<.45: b=(d[...,0]>235)&(np.abs(d[...,1]-188)<16)&(np.abs(d[...,2]-153)<22)&(np.abs(yy-(230+q/.45*760)+(xx-954)*-.3)<58); d[b]=(255,226,176)
    for n,(cx,cy) in enumerate(((810,631),(1085,629))):
        t=(u+n*.08)%1; m=(np.hypot(xx-cx,yy-cy)<94)&(d.max(2)<45); s=xx-cx+(yy-cy)*.6-(-150+300*t)
        for o,w,c in((0,13,'ffc95c'),(34,6,'ff8a3d')): d[m&(np.abs(s-o)<w)]=np.array(hx(c))*255
    return d
def close(i,K):     # i = picture number after the landing, 32 pictures a beat... here 16
    u=i/16; a,d,al=K[(i//2)%32]; st=CT.city((-(i+64)/256)%1).astype(np.float32)[:,::-1]; st=np.roll(st,66,0); st=st*np.array([.62,.62,.74])+np.array([4,6,20])
    p=u%1; dn=(1-math.sin(math.pi*p)**.8); sg=1 if int(u)%2 else -1; rot=sg*2.0*math.sin(math.pi*p); M=cv2.getRotationMatrix2D((954,1010),rot,1); M[1,2]+=16+22*dn
    L=np.dstack([face(d,u)*al,al*255]).astype(np.float32); L=cv2.warpAffine(L,M,(W,H)); A=L[...,3:]/255; inn=st*(1-A)+L[...,:3]; return a*(1-IN)+inn*IN
Mx=np.array([[1904/548,0,8-686*1904/548],[0,1032/294,24-88*1032/294],[0,0,1.]])
def cam(e): k=e; s=np.exp(np.log(Mx[0,0])*k); sy=np.exp(np.log(Mx[1,1])*k); c=(s-1)/(Mx[0,0]-1); cy=(sy-1)/(Mx[1,1]-1); return np.array([[s,0,Mx[0,2]*c],[0,sy,Mx[1,2]*cy],[0,0,1.]])
Z0,Z1,N=50,64,192
def ease(t): t=max(0,min(1,t)); return t*t*t*(4-3*t) if t<1 else 1
def warp(im,M,fl=cv2.INTER_CUBIC): return cv2.warpAffine(im,M[:2],(W,H),flags=fl,borderMode=cv2.BORDER_REPLICATE)
def frame(i,K):
    if i<Z0: return np.array(Image.open(f'pov/film/{i:03d}.png').convert('RGB'))
    c=close(i-Z1 if i>=Z1 else i-Z1+64,K)
    if i>=Z1:
        j=i-Z1; k=1+.045*math.exp(-j/3.2)*math.cos(j*1.0) if j<14 else 1.; p=(j/16)%1; k*=1+.012*(1-p)**3; S_=np.array([[k,0,960*(1-k)],[0,k,540*(1-k)],[0,0,1.]]); return warp(c,S_,cv2.INTER_LINEAR).clip(0,255).astype(np.uint8)
    v=np.array(Image.open(f'pov/film/{i:03d}.png').convert('RGB')).astype(np.float32); o=0
    for s in range(5):
        e=ease((i+s*.055-Z0)/(Z1-Z0)); M=cam(e); f=max(0,min(1,(e-.12)/.3)); w=warp(v,M)
        if f>0: Mc=M@np.linalg.inv(Mx); q=warp(c,Mc,cv2.INTER_AREA if e<.6 else cv2.INTER_LINEAR); m=warp(rrm(9,25,1911,1055,280).astype(np.float32),Mc,cv2.INTER_LINEAR)[...,None]*f; w=w*(1-m)+q*m
        o=o+w
    return (o/5).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    K=[don(k) for k in range(32)] if sys.argv[1]=='film' else None
    if sys.argv[1]=='still':
        class D(dict):
            def __missing__(s,k): s[k]=don(k); return s[k]
        K=D(); O=[Image.fromarray(frame(i,K)) for i in(53,57,60,66,84,133)]; w=Image.new('RGB',(1920,1620)); [w.paste(o.resize((960,540)),(q%2*960,q//2*540)) for q,o in enumerate(O)]; w.save('view/z.png')
    else:
        from multiprocessing import Pool; import os; os.makedirs('pov/zoom',exist_ok=True)
        def one(i): Image.fromarray(frame(i,K)).save(f'pov/zoom/{i:03d}.png',compress_level=1)
        with Pool(2) as p: list(p.imap(one,range(N)))
