"""captures -> the detective's sheet and 16 cut-outs, the empty house, five empty floors, one overview"""
import cv2,glob,numpy as np
g=lambda b:cv2.imread(glob.glob('/tmp/claude-tool-results/*/*%s*.jpg'%b)[0])
a,b=g('blspuf'),g('w68vsi'); S=np.zeros((1024,1024,3),np.uint8); S[:732]=a[:,:1024]; S[620:]=b[108:512,:1024]; cv2.imwrite('Tyrejas_16_pozu.png',S)
bg=np.median(S.reshape(-1,3),0); d=np.abs(S.astype(float)-bg).max(2); f=(d<14).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(f,connectivity=4); back=np.zeros_like(f)
for i in range(1,n):
    if s[i,4]>60: back|=(l==i).astype(np.uint8)
lt=((S.min(2)>172)&(S.max(2).astype(int)-S.min(2)<32)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(lt*(1-back)); bd=cv2.dilate(back,np.ones((5,5),np.uint8))
for i in range(1,n):
    x,y=s[i,0],s[i,1]
    if s[i,4]>6 and not(195<x<235 and 330<y<400) and (bd[l==i].any() or s[i,4]>60): back[l==i]=1
m=1-back; n,l,s,c=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((5,5),np.uint8))); big=sorted([i for i in range(1,n) if s[i,4]>4000],key=lambda i:(round((s[i,1]+s[i,3]/2-150)/240),s[i,0])); print(len(big))
ed=cv2.dilate(back,np.ones((9,9),np.uint8)); al=np.where(ed==1,((d-22)/95).clip(0,1),1.).astype(np.float32)
far=cv2.distanceTransform(1-back,cv2.DIST_L2,5); al[(far>3.2)]=1; al[back==1]=0
S=((S.astype(np.float32)-bg*(1-al[...,None]))/np.maximum(al[...,None],.15)).clip(0,255).astype(np.uint8)
for k,i in enumerate(big):
    x,y,w,h=s[i,:4]; w0=(l==i)[y:y+h,x:x+w]; p=np.dstack([S[y:y+h,x:x+w],(al[y:y+h,x:x+w]*w0*255).astype(np.uint8)]); cv2.imwrite('poz/tyrejas_%02d.png'%(k+1),p)
H=np.zeros((1920,1080,3),np.uint8); H[:732]=g('ch53qb')[:,:1080]; H[600:1332]=g('x6yzka')[:,:1080]; H[1188:]=g('lrln75')[:,:1080]; H[729:732]=H[732]; cv2.imwrite('dekor/Namas_tuscias.png',H)
F={}
for n,b in zip('54321',('1y762z','wjkhnm','gte85w','cd32tj','n87ug9')): F[n]=g(b)[:654,:1528]; cv2.imwrite('dekor/Aukstas_%s.png'%n,F[n])
t=F['2'].astype(np.float32); p=cv2.imread('poz/tyrejas_01.png',-1).astype(np.float32); k=1.5; M=np.float32([[k,0,748-58*k],[0,k,492-142*k]]); A=p[...,3:]/255; w=cv2.warpAffine(np.dstack([p[...,:3]*A,A]),M,(1528,654),flags=cv2.INTER_CUBIC).clip(0,255); o=t*(1-w[...,3:])+w[...,:3]
q=np.zeros((654,1528),np.float32); cv2.fillPoly(q,[np.int32([(594,452),(700,452),(728,470),(737,500),(737,612),(600,612)])],1,cv2.LINE_AA); q=cv2.GaussianBlur(q,(0,0),.8)[...,None]; o=o*(1-q)+t*q; cv2.imwrite('Bandymas_tyrejas_namuose.png',o.clip(0,255).astype(np.uint8))
W=1000; r=int(654*W/1528); G=10; hh=5*r+4*G; hw=int(1080*hh/1920); L=np.full((hh+2*G,hw+W+3*G,3),235,np.uint8); L[G:G+hh,G:G+hw]=cv2.resize(H,(hw,hh),interpolation=cv2.INTER_AREA)
for j,n in enumerate('54321'): L[G+j*(r+G):G+j*(r+G)+r,2*G+hw:2*G+hw+W]=cv2.resize(F[n],(W,r),interpolation=cv2.INTER_AREA)
cv2.imwrite('Dekoracijos_lapas.png',L)
pz=[cv2.imread('poz/tyrejas_%02d.png'%(i+1),-1) for i in range(len(big))]; C=np.full((500,16*130,3),(200,90,200),np.uint8)
for i,p in enumerate(pz): h,w=min(p.shape[0],240),min(p.shape[1],128); j,i2=divmod(i,8); a=p[:h,:w,3:]/255.; y,x=j*250+5,i2*130+2; C[y:y+h,x:x+w]=C[y:y+h,x:x+w]*(1-a)+p[:h,:w,:3]*a
cv2.imwrite('chk.png',C[:,:1040])
