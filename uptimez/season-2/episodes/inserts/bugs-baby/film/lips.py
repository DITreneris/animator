# the words of the song with their measured times (Parakeet on the separated voice, checked on the loudness) -> one mouth letter per film picture
import paths
import numpy as np,cv2
from PIL import Image
from scipy import ndimage as N
FPS=376/15; V='AEOU'
W_=[(.24,.62,'FASEC'),(.64,1.0,'MACS'),(1.0,1.17,'SEC'),(1.18,1.34,'CE'),(1.36,2.2,'SACUAS'),(2.56,2.86,'UEF'),(2.88,3.1,'COU'),(3.12,3.58,'MACE'),(3.62,3.82,'EC'),(3.84,3.99,'A'),(4.0,4.5,'CAS'),
(5.46,5.72,'MUS'),(5.76,5.9,'CO'),(5.92,6.55,'ACS'),(6.64,7.0,'AM'),(7.06,8.22,'AAAE'),(8.28,8.86,'MACS'),(8.88,9.48,'MACS'),(9.5,9.95,'MEME'),(10.02,10.45,'CEC'),(10.56,11.18,'CEFECOMUS'),(11.2,11.42,'CO'),(11.44,11.9,'AU'),(11.92,12.08,'SU'),(12.1,12.45,'MASE'),
(12.76,13.42,'OOU'),(13.44,13.97,'MACS'),(14.0,14.58,'MACS'),(14.62,15.12,'MEME'),(15.52,15.82,'FECS'),(15.84,16.35,'UAC'),(16.62,16.84,'CAU'),(16.86,17.1,'CES'),(17.12,17.5,'SUECSE'),(17.84,18.5,'OOU'),(18.52,19.08,'MACS'),(19.1,19.72,'MACS'),(19.74,20.24,'MEME'),
(20.64,21.36,'CEFECOMUS'),(21.38,21.62,'CO'),(21.64,22.08,'AU'),(22.1,22.3,'SU'),(22.32,22.72,'MASE'),(22.84,23.18,'MAS'),(23.2,23.42,'ES'),(23.48,23.78,'SEM'),(23.8,24.02,'ES'),(24.08,24.34,'SEM'),(24.36,24.52,'ES'),(24.56,24.76,'CEM'),(24.76,24.9,'ES'),(24.92,25.32,'MUFEC'),
(25.44,25.98,'CAAME'),(26.02,26.38,'CU'),(26.42,26.98,'CEEU'),(27.0,28.0,'A')]
def track(n=704,lead=1.6):
    L=['']*n
    for t0,t1,co in W_:
        w=np.array([2.6 if q in V else 1.25 if q in 'MF' else 1. for q in co]); e=t0+(t1-t0)*np.r_[0,np.cumsum(w)/w.sum()]; e=np.round(e*FPS-lead).astype(int); k=len(co); keep=[[co[q],e[q],e[q+1]] for q in range(k)]
        for q in range(k):          # m, b, p and f, v always get two pictures; any other shorter than two gives way
            if co[q] in 'MF' and keep[q][2]-keep[q][1]<2: keep[q][2]=keep[q][1]+2
        for q,(cc,a,b) in enumerate(keep):
            if b-a<2 and cc not in 'MF': continue
            for g in range(max(0,a),min(n,b)): L[g]=cc
        for cc,a,b in keep:
            if cc in 'MF':
                for g in range(max(0,a),min(n,b)): L[g]=cc
        for g in range(max(0,e[0]),min(n,e[-1])): L[g]=L[g] or 'C'
    return L
TR=track()
IDX={'':0,'M':0,'F':15,'C':17,'S':6,'E':13,'A':19,'O':11,'U':9}; HALF={'A':17,'O':9,'E':25}
def idx(g):          # a long vowel opens first
    c=TR[g]; r=0
    while g-r-1>=0 and TR[g-r-1]==c and r<3: r+=1
    f=1
    while g+f<704 and TR[g+f]==c and f<8: f+=1
    return HALF[c] if c in HALF and r==0 and f>=4 else IDX[c]
_S={}
def sprite(k):          # his own mouths, cut from his own mirror drawing; lens to lens = 275
    if k not in _S:
        a=np.array(Image.open(BB+f'mz/{13+k:04d}.png').convert('RGB')).astype(np.float32)[735:900,835:1075]; sk=np.median(a[60:70,:30].reshape(-1,3),0); y,x=np.mgrid[:a.shape[0],:a.shape[1]]
        al=np.clip((np.abs(a-sk).max(2)-14)/40,0,1)*(((x-120)/114)**2+((y-80)/75)**2<1); _S[k]=np.dstack([a,al]).astype(np.float32)
    return _S[k]
def lenses(a,box,rr):          # two dark round glasses of radius about rr inside box
    x0,y0,x1,y1=box; q=a[y0:y1,x0:x1]; best=None
    for th in(62,70,54,46):
        for it in(.18,.3,.45,.08):
            m=(q.max(2)<th)&(q[...,2]>=q[...,0]-6); m=N.binary_opening(m,iterations=max(1,int(rr*it))); l,n=N.label(m); C=[]
            for i in range(1,n+1):
                ys,xs=np.where(l==i); A=len(ys)
                if .4*np.pi*rr*rr<A<1.7*np.pi*rr*rr and max(np.ptp(xs),np.ptp(ys))<2.8*rr: C.append(((xs.min()+xs.max())/2+x0,(ys.min()+ys.max())/2+y0))
            for i,p in enumerate(C):
                for r in C[i+1:]:
                    d=np.hypot(p[0]-r[0],p[1]-r[1])
                    if 1.9*rr<d<3.*rr and abs(p[1]-r[1])<.7*rr and (best is None or p[1]+r[1]<best[0][1]+best[1][1]-4): best=sorted((p,r))
            if best: return best
    return None
def relip(a,P,k):          # only the face is worked on
    D=np.hypot(P[1][0]-P[0][0],P[1][1]-P[0][1]); cx,cy=(P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2; x0,x1,y0,y1=[int(v) for v in(max(0,cx-1.4*D),cx+1.4*D,max(0,cy-.6*D),cy+2*D)]
    o=a.astype(np.float32).copy(); o[y0:y1,x0:x1]=relip_(o[y0:y1,x0:x1],[(p[0]-x0,p[1]-y0) for p in P],k); return o
def relip_(a,P,k):          # a float rgb; P = the two lenses; k = which mouth
    (x0,y0),(x1,y1)=P; D=np.hypot(x1-x0,y1-y0); th=np.arctan2(y1-y0,x1-x0); s=D/275; cx,cy=(x0+x1)/2,(y0+y1)/2; co,si=np.cos(th)*s,np.sin(th)*s
    H,W=a.shape[:2]; yy,xx=np.mgrid[:H,:W].astype(np.float32); u=((xx-cx)*np.cos(th)+(yy-cy)*np.sin(th))/D; v=(-(xx-cx)*np.sin(th)+(yy-cy)*np.cos(th))/D
    near=(np.abs(u)<1.1)&(v>.3)&(v<1.7); g=near&(a.max(2)-a.min(2)<26)&(a.mean(2)>38)&(a.mean(2)<150); l,n=N.label(N.binary_opening(g,iterations=1)); mic=np.zeros((H,W),bool)
    if n: z=N.sum(np.ones_like(l),l,range(1,n+1)); i=int(np.argmax(z))+1; mic=N.binary_dilation(N.binary_closing(l==i,iterations=max(2,int(D*.06))),iterations=max(2,int(D*.055)))
    r2=np.hypot((u-.02)/.66,(v-.62)/.46)<1; sk1=(np.abs(a-np.median(a[(np.hypot((u-.036)/.37,(v-.645)/.275)<1)&(a[...,0]>205)&(a[...,1]>150)&(a[...,1]<225)&(a[...,2]>110)],0)).max(2)<26); l2,n2=N.label(r2&~sk1&~mic); rim=set(np.unique(l2[r2&~N.binary_erosion(r2,iterations=2)])); old=r2&~sk1&~mic&~np.isin(l2,list(rim)); old=N.binary_dilation(old,iterations=2)
    er=np.clip((1-np.sqrt(((u-.036)/.37)**2+((v-.645)/.275)**2))*D*.27+.5,0,1); sk0=(a[...,0]>205)&(a[...,1]>150)&(a[...,1]<225)&(a[...,2]>110)&(er>.5); sk=np.median(a[sk0],0)
    keep=cv2.GaussianBlur((~mic).astype(np.float32),(0,0),.6)*(~mic); e=(np.maximum(er,old)*keep)[...,None]; o=a*(1-e)+sk*e
    S=sprite(k); U=u*275+947.5-835; Vv=v*275+630-735; sp=cv2.remap(cv2.GaussianBlur(S,(0,0),max(.01,.32/s-.3)) if s<.9 else S,U.astype(np.float32),Vv.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0); m=(sp[...,3]*keep)[...,None]
    return o*(1-m)+sp[...,:3]*m
if __name__=='__main__':
    print(''.join(c or '.' for c in TR)); w=[]
    def show(p,box,rr,crop,ks=(0,17,19,11,9,6)):
        a=np.array(Image.open(p).convert('RGB')).astype(np.float32); P=lenses(a,box,rr); print(p,P)
        if P:
            for k in ks: w.append(Image.fromarray(relip(a,P,k).clip(0,255).astype(np.uint8)).crop(crop).resize((300,300)))
    for t in('034','017','325'): show(f'tug/{t}.jpg',(520,60,780,260),33,(520,60,780,320))
    for f in(20,33): show(f'grp/{f:03d}.png',(1020,250,1290,560),38,(1010,260,1310,560))
    for f in(1,12): show(f'rep/{f:03d}.png',(760,150,1200,460),46,(780,150,1200,570))
    show('pov/Don_01.png',(840,150,1080,380),27,(860,170,1060,370))
    W=Image.new('RGB',(1800,300*((len(w)+5)//6))); [W.paste(q,(n%6*300,n//6*300)) for n,q in enumerate(w)]; W.save('view/lip.png')
