# Flora už Jay: 8 poza (pakelta ranka, gera alkūnė) + plaštaka su žirklėmis iš Tomo F1 + naujas veidas
_s=open(J2+'flora3.py').read().split("if __name__")[0]; exec(_s)
def poza_n(n,k=3):
    a=cv2.imread(LIB+'bodies_v2/flora_01-08.jpg'); H,W=a.shape[0]/2,a.shape[1]/4; r,cc=(n-1)//4,(n-1)%4; c=a[int(r*H)+6:int((r+1)*H)-4,int(cc*W)+6:int((cc+1)*W)-4].copy(); c[:75,:75]=c[90,90]
    b=bgcut(cv2.resize(c,(PW,PH),interpolation=cv2.INTER_CUBIC),16); b[:14]=0;b[-14:]=0;b[:,:14]=0;b[:,-14:]=0; return b
kk=1080/1449/S1
P8=poza_n(8); g=lambda L:cv2.cvtColor(L[...,:3],6).astype(np.float32)
_a=g(P)[380:680,540:1140]; _r=cv2.matchTemplate(g(P8)[300:760,440:1300],_a,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(_r); DX,DY=440+ml[0]-540,300+ml[1]-380
def P8v(G): z=np.zeros_like(P8); z[...,3]=255; base=cv2.warpAffine(P8,np.float32([[1,0,-DX],[0,1,-DY]]),(PW,PH)); v=veidas(base,G); return cv2.warpAffine(v,np.float32([[1,0,DX],[0,1,DY]]),(PW,PH))
RKZ=isk(C1,[(742,1262),(770,1222),(805,1190),(838,1172),(838,1142),(862,1130),(900,1130),(942,1112),(958,1098),(975,1010),(1000,960),(1036,920),(1056,928),(1050,985),(1022,1085),(1128,985),(1138,996),(1122,1050),(1070,1115),(1006,1162),(1003,1222),(1016,1250),(1006,1272),(986,1302),(935,1335),(905,1345),(850,1330),(800,1315)])
h_=cv2.cvtColor(RKZ[...,:3],cv2.COLOR_BGR2HSV); br=((h_[...,0]>8)&(h_[...,0]<16)&(h_[...,1]>165)&(h_[...,2]<175)); br[:1100]=0; br[1225:]=0; RKZ[cv2.dilate(cv2.morphologyEx(br.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),np.ones((3,3),np.uint8))>0,3]=0
def flora_uz(G,rot=-22,wx=1262,wy=1190,s=1.0):
    L=P8v(G); L[:1175,1175:]=0                                  # rodanti plaštaka nuimta iki riešo
    M=cv2.getRotationMatrix2D((790,1275),-rot,kk*s); M[0,2]+=wx-790; M[1,2]+=wy-1275; p=RKZ.astype(np.float32); p[...,:3]*=p[...,3:]/255; q=cv2.warpAffine(p,M,(PW,PH),flags=cv2.INTER_AREA); return L,q
def merge2(L,q): a=L.astype(np.float32); al=a[...,3:]/255; p=a.copy(); p[...,:3]*=al; o=p*(1-q[...,3:]/255)+q; o[...,:3]/=np.maximum(o[...,3:]/255,1e-3); return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    print(mv,DX,DY); L,q=flora_uz(G4); m=merge2(L,q)[:,::-1]; w=(m[...,:3]*(m[...,3:]/255.)+np.array([90,200,90])*(1-m[...,3:]/255.)).astype(np.uint8); cv2.imwrite(O+'w.png',cv2.resize(w[300:1700],None,fx=.6,fy=.6,interpolation=3))
def flora_uz(G,rot=-38,wx=1262,wy=1172,s=1.0):
    L=P8v(G); ps=cv2.warpAffine(P,np.float32([[1,0,DX],[0,1,DY]]),(PW,PH)); L[:1175,1175:]=0; t=ps[:1175,1175:1222]; L[:1175,1175:1222]=t
    M=cv2.getRotationMatrix2D((790,1275),-rot,kk*s); M[0,2]+=wx-790; M[1,2]+=wy-1275; p=RKZ.astype(np.float32); p[...,:3]*=p[...,3:]/255; return L,cv2.warpAffine(p,M,(PW,PH),flags=cv2.INTER_AREA)
def scena(f,G=None,K=(80,500,1.36),FX=835,FYc=520,hw=410,on=True,rk=True):
    x0,y0,z=K; b=studio(None,on=on); b[1400:1484,0:30]=b[1400:1484,31:32]; im=cam(b,x0,y0,z).astype(np.float32); X=lambda x:(x-x0)*z; Y=lambda y:(y-y0)*z
    cut_=int(Y(1398)); W_=np.zeros((1920,1080),np.uint8); W_[:cut_]=255; q=None
    if G is not None:
        L,h=flora_uz(G); s=hw/670; cxP=PW-884; k=lambda A:np.ascontiguousarray(A[:,::-1])
        F_,_=warp(k(L),s,FX,FYc,ax=cxP/PW,ay=790/PH); F_[cut_:]=0; put(im,F_,sh=(17,17),op=.2,rim=False,clip=W_); hh=k(h); hh[...,:3]/=np.maximum(hh[...,3:]/255,1e-3); q=warp(hh.clip(0,255).astype(np.uint8),s,FX,FYc,ax=cxP/PW,ay=790/PH)[0]
    J=jay(f,X(335),Y(1172),z=z); J[cut_:]=0; put(im,J,sh=(17,17),op=.2,rim=False,clip=W_)
    if q is not None and rk: put(im,q,sh=(8,9),op=.18,rim=False)
    for n,w,x,y in (('mix' if on else 'pop',490,440,1484),('mic_c',172,150,1478)): put(im,warp(G_(n),w/G_(n).shape[1]*z,X(x),Y(y))[0],sh=(10,9),op=.2,rim=False)
    return im.clip(0,255).astype(np.uint8)
from gscene import G as G_
if __name__=='__main__':
    a=scena('A',G4); cv2.imwrite(O+'DJ_Jay2_F2_flora_uz_jay.png',a)
if __name__=='__main__':
    P8[1560:, :650]=np.where((cv2.cvtColor(P8[1560:,:650,:3],cv2.COLOR_BGR2HSV)[...,0:1]>36)|(np.arange(1560,PH)[:,None,None]>1800),0,P8[1560:,:650])
    a=scena('A',G4,FX=812,FYc=385,hw=430); cv2.imwrite(O+'DJ_Jay2_F2_scena.png',a)
    L,h=flora_uz(G4); m=np.ascontiguousarray(merge2(L,h)[:,::-1]); u=np.full((1920,1080,3),(214,190,196),np.uint8); s=590/670
    u=u.astype(np.float32); put(u,warp(m,s,640,640,ax=(PW-884)/PW,ay=790/PH)[0],sh=None,rim=False); u=u.clip(0,255).astype(np.uint8); cv2.imwrite(O+'DJ_Jay2_F2_flora_lapelis.png',u); cv2.imwrite(O+'w.png',np.hstack([a,u]))
