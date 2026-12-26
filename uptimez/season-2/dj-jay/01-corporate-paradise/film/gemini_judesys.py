# Gemini klipo judesys ant mūsų kadro: judantys taškai iš klipo, fonas ir burna mūsų, burbulas uždedamas viršuje
exec(open('kalba3.py').read().split("hold=lambda")[0])
_f0=lenta.face
PG=[(204,425),(396,425),(402,466),(368,540),(232,540),(198,466)]     # po nosimi: ūsai, burna, smakras (veido lapo koordinatės)
def f1(f):
    if f=='KAUKE':
        r=REF[1].astype(np.float32).copy(); w=np.zeros(r.shape[:2],np.float32); cv2.fillPoly(w,[np.int32(PG)],1); w=w[...,None]; return (r*(1-w)+np.array([255,0,255],np.float32)*w).clip(0,255).astype(np.uint8)
    return _f0(f)
lenta.face=f1; pozos.face=f1
def kadrai(p):
    c=cv2.VideoCapture(p); L=[]
    while 1:
        r,f=c.read()
        if not r or len(L)>=135: return L
        L.append(f)
class Judesys:
    def __init__(s,p,key,K,pose=None,wall=None):
        s.F=kadrai(p); s.K,s.pose=K,pose; s.key=key; k=cv2.imread(key); s.k=k; g0=cv2.resize(s.F[0],(1080,1920),interpolation=cv2.INTER_CUBIC)
        s.cf=[np.polyfit(g0[...,i].ravel()[::97].astype(float),k[...,i].ravel()[::97].astype(float),1) for i in range(3)]
        s.g0=s.cor(0); bl=Image.new('RGB',(356,628),'#24262a'); fm=lambda f:med((f,pose) if pose else f,cl=bl,K=K); s.fm=fm
        a=fm('KAUKE'); d=(np.abs(a.astype(int)-[255,0,255]).sum(2)<200).astype(np.uint8); s.mk=cv2.GaussianBlur(cv2.erode(d,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),2)
        x0,y0,z=K; X=lambda x:int((x-x0)*z); Y=lambda y:int((y-y0)*z); hm=np.zeros((1920,1080),np.uint8); cv2.rectangle(hm,(max(0,X(195)),max(0,Y(790))),(min(1079,X(475)),Y(1085)),255,-1); s.hm=hm
        nb=studio(None,cl=bl); nb[1400:1484,0:30]=nb[1400:1484,31:32]; nb=lenta.cam(nb,x0,y0,z); sl=(cv2.absdiff(k,nb).max(2)>14).astype(np.uint8); pr_=np.zeros((1920,1080),np.float32)
        for nm,wd,px,py in (('pop',490,440,1484),('mic_c',172,150,1478)): pr_=np.maximum(pr_,warp(G(nm),wd/G(nm).shape[1]*z,(px-x0)*z,(py-y0)*z)[0][...,3].astype(np.float32)/255)
        s.pr=cv2.GaussianBlur(pr_,(0,0),.8); sl[Y(1398):]=0; s.sl=cv2.morphologyEx(sl,cv2.MORPH_CLOSE,np.ones((21,21),np.uint8))
        s.sf=cv2.SIFT_create(1500); s.k0,s.d0=s.sf.detectAndCompute(cv2.cvtColor(s.g0,cv2.COLOR_BGR2GRAY),hm); s.B={}; s._M={}
    def cor(s,i): f=cv2.resize(s.F[i],(1080,1920),interpolation=cv2.INTER_CUBIC); return np.dstack([np.clip(f[...,c]*s.cf[c][0]+s.cf[c][1],0,255) for c in range(3)]).astype(np.uint8)
    def galva(s,i):
        if i in s._M: return s._M[i][0],s.cor(i),0,0
        g=s.cor(i); hm=cv2.dilate(s.hm,np.ones((61,61),np.uint8)); k1,d1=s.sf.detectAndCompute(cv2.cvtColor(g,cv2.COLOR_BGR2GRAY),hm); mt=cv2.BFMatcher().knnMatch(s.d0,d1,k=2); q=[a for a,b in mt if a.distance<.75*b.distance]
        M,inl=cv2.estimateAffinePartial2D(np.float32([s.k0[a.queryIdx].pt for a in q]),np.float32([k1[a.trainIdx].pt for a in q]),ransacReprojThreshold=5); s._M[i]=(M,); return M,g,int(inl.sum()),len(q)
    def lygink(s,a,b):                                        # kampas iš galvos, vieta iš nosies ir ūsų; tada sulyginta laike
        from scipy.ndimage import gaussian_filter1d as gf, median_filter as mf
        x0,y0,z=s.K; X=lambda x:(x-x0)*z; Y=lambda y:(y-y0)*z; bx=[int(v) for v in (X(268),Y(1035),X(402),Y(1118))]; c=((bx[0]+bx[2])/2,(bx[1]+bx[3])/2); idx=list(range(a,b)); ang=[]; P=[]
        for i in idx: M=s.galva(i)[0]; ang.append(np.degrees(np.arctan2(M[1,0],M[0,0]))); P.append(M@np.array([c[0],c[1],1]))
        ang=gf(mf(np.array(ang),5,mode='nearest'),1.2,mode='nearest'); P=mf(np.array(P),(5,1),mode='nearest'); g0=cv2.cvtColor(s.g0,cv2.COLOR_BGR2GRAY); hw,hh=int((bx[2]-bx[0])/2),int((bx[3]-bx[1])/2); Q=[]; sc=[]
        for j,i in enumerate(idx):
            R_=cv2.getRotationMatrix2D(c,-ang[j],1); t=cv2.warpAffine(g0,R_,(1080,1920)); t=t[int(c[1])-hh:int(c[1])+hh,int(c[0])-hw:int(c[0])+hw]; g=cv2.cvtColor(s.galva(i)[1],cv2.COLOR_BGR2GRAY); r=16; x1,y1=int(P[j][0])-hw-r,int(P[j][1])-hh-r
            w=g[y1:y1+2*(hh+r),x1:x1+2*(hw+r)]; m=cv2.matchTemplate(w,t,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(m); lx,ly=l
            sx=lambda p,q,o:0 if p+o-2*q==0 else .5*(p-o)/(p+o-2*q)
            dx=sx(m[ly,lx-1],m[ly,lx],m[ly,lx+1]) if 0<lx<m.shape[1]-1 else 0; dy=sx(m[ly-1,lx],m[ly,lx],m[ly+1,lx]) if 0<ly<m.shape[0]-1 else 0; Q.append((x1+lx+dx+hw+c[0]%1,y1+ly+dy+hh+c[1]%1)); sc.append(v)
        Q=np.array(Q); Q=mf(Q,(3,1),mode='nearest'); Q=gf(Q,.7,axis=0,mode='nearest'); s.L={}
        for j,i in enumerate(idx): R_=cv2.getRotationMatrix2D(c,-ang[j],1); R_[:,2]+=[Q[j][0]-c[0],Q[j][1]-c[1]]; s.L[i]=R_
        s.sekimas=(min(sc),float(np.mean(sc)),Q); return s
    def burna(s,m):
        if m not in s.B: s.B[m]=s.fm(m).astype(np.float32)
        return s.B[m]
    def kadras(s,i,base,m=None):                              # base – mūsų kadras su tikrais ekranais (1080)
        M,g,_,_=s.galva(i); d=(cv2.absdiff(g,s.g0).max(2)>24).astype(np.uint8); d=cv2.morphologyEx(cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); n,l,st,_c=cv2.connectedComponentsWithStats(d)
        keep=np.isin(l,[j for j in range(1,n) if st[j,4]>260]).astype(np.uint8)|s.sl; a=cv2.GaussianBlur(cv2.dilate(keep,np.ones((9,9),np.uint8)).astype(np.float32),(0,0),1.5)[...,None]
        o=base*(1-a)+g*a
        if m: M=s.L[i]; w=cv2.warpAffine(s.mk,M,(1080,1920))[...,None]*(1-s.pr[...,None]); o=o*(1-w)+cv2.warpAffine(s.burna(m),M,(1080,1920),flags=cv2.INTER_CUBIC)*w
        return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    A=Judesys('local/gv/v3.mp4','DJ_Jay_kadras_1_moja.png',KM,'moja'); B=Judesys('local/gv/v1.mp4','DJ_Jay_kadras_2_kalba.png',K9); D=Judesys('local/gv/v4.mp4','DJ_Jay_kadras_3_linguoja.png',K6)
    for n,J_ in (('moja',A),('kalba',B),('linguoja',D)):
        r=[]
        for i in range(0,130,4): M,_,a,b=J_.galva(i); r.append((i,round(M[0,2]+M[0,0]*500-500),round(M[1,2]+M[1,1]*800+M[1,0]*500-800),round(float(np.degrees(np.arctan2(M[1,0],M[0,0]))),1),a))
        print(n,r)
    ba=med((3,'moja'),K=KM); bb=med('M',cl=TI,K=K9); bd=med('v2_01',cl=vf(41.4),K=K6)
    o=[A.kadras(i,ba,m) for i,m in((6,'O'),(14,'A'),(22,'E'),(52,'AA'))]+[B.kadras(i,bb,m) for i,m in((10,'A'),(22,'O'),(30,'AA'),(110,'E'))]+[D.kadras(i,bd) for i in(62,75,88,100)]
    o=[cv2.resize(x,(432,768),interpolation=cv2.INTER_AREA) for x in o]; cv2.imwrite('an/w.png',np.vstack([np.hstack(o[:6]),np.hstack(o[6:])]))
