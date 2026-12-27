# 0:23-0:28: Tomo F2 (antras piešinys, nuleista ranka iš pirmo), lapelio kirptis
MN='if __name'+'__'
_s=open(J2+'uz2.py').read().split('\n'+MN)[0]; exec(_s)
from gscene import G as G_
FA=cv2.imread(U+'5d885aec-image.jpg'); FB=cv2.imread(U+'e11f3279-image.jpg')
FM=FA.copy(); FM[1640:2150,1072:1449]=FB[1640:2150,1072:1449]
F0=bgcut(FM,16); F0[2425:]=0
PZ=(251,1077)                                                  # žirklių ašis
AK=isk(F0,[(165,855),(200,862),(250,1010),(262,1040),(240,1052),(226,1062),(205,1035),(172,935)]); AD=isk(F0,[(300,855),(322,870),(318,960),(290,1062),(276,1064),(258,1046),(250,1012),(270,940)])
RP=[(100,840),(420,840),(420,1300),(500,1430),(560,1560),(500,1625),(430,1600),(330,1400),(100,1360)]
def flora2(uzd=0.):                                            # uzd 0..1 – ašmenys susiveda; grąžina (kūnas, ranka priekyje)
    f=F0.copy()
    if uzd>0:
        m=np.zeros(f.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(150,840),(345,840),(330,960),(292,1068),(272,1056),(251,1048),(232,1056),(214,1066),(160,960)])],255); f[m>0]=0; o=f.astype(np.float32); o[...,:3]*=o[...,3:]/255
        for L,r in ((AD,-15*uzd),(AK,20*uzd)): q=suk(L,PZ,r); o=o*(1-q[...,3:]/255)+q
        o[...,:3]/=np.maximum(o[...,3:]/255,1e-3); f=o.clip(0,255).astype(np.uint8)
    return f,isk(f,RP)
def jayL(f,X_,Y_,z,lapas=True):
    J=jay(f,X_,Y_,z=z)
    h=cv2.cvtColor(J[...,:3],cv2.COLOR_BGR2HSV); m=((h[...,0]>40)&(h[...,0]<80)&(h[...,1]>90)&(h[...,2]>70)&(J[...,3]>100)).astype(np.uint8); m[int(Y_-355):]=0; m[:,:400]=0
    n,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))); i=1+np.argmax(st[1:,4]); m=cv2.dilate((l==i).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
    return J,m
SV=cv2.VideoCapture(J2+'local/Bug_in_My_Sobriety_FINAL_1080.mp4'); _sf={}
def sof(t):
    k=int(t*24)
    if k not in _sf: SV.set(1,k); _sf[k]=Image.fromarray(SV.read()[1][...,::-1])
    return _sf[k]
def jay2(f,X_,Y_,z,lapas=True,ax=348.5):
    J,m=jayL(f,X_,Y_,z); lp=J.copy(); mm=cv2.GaussianBlur(m.astype(np.float32),(0,0),1)[...,None]; lp=(lp*mm)
    if not lapas:
        M=np.float32([[-1,0,2*ax],[0,1,0]]); V=cv2.warpAffine(J,M,(1080,1920)); hv=cv2.cvtColor(V[...,:3],cv2.COLOR_BGR2HSV); bl=(hv[...,0]>100)&(hv[...,0]<125)&(hv[...,1]>60)&(V[...,3]>200); bl[int(Y_-300):]=0
        cx_=np.arange(400,640); ok=bl[:,cx_].any(0); p=np.polyfit(cx_[ok]-500,bl[:,cx_].argmax(0)[ok],3); fit=lambda x:np.polyval(p,np.asarray(x)-500)
        V[(np.arange(1920)[:,None]<fit(np.arange(1080))[None]-2)]=0
        m2=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))).astype(np.float32),(0,0),1.2)[...,None]; J=(J*(1-m2)+V*m2).clip(0,255).astype(np.uint8)
        xs=np.where(m2[...,0].max(0)>.5)[0]; xa=int(xs.min()); xb=int(xs.max()); q=np.stack([np.arange(xa-14,xb+12),fit(np.arange(xa-14,xb+12))-3],1); C=(23,28,41,255)
        cv2.polylines(J,[np.int32(q*16)],False,C,8,cv2.LINE_AA,4)
        yb=int(fit(xa)); col=np.where(J[:yb-6,xa-8,3]>200)[0]                # plaukų kampas prie lanko užsidaro kontūru
        for x in range(xa-4,xa+70):
            c_=J[:int(fit(x))-7,x]; c_[(np.arange(len(c_))>int(Y_-620))]*=0 if x>xa+4 else 1
        if len(col): cv2.line(J,(xa-6,int(col.min())+2),(xa+16,int(fit(xa+16))-3),C,8,cv2.LINE_AA)
    return J,lp                                                # abu premultiplied
def scena2(f,uzd=0.,lapas=True,krit=None,fl=(0,0),K=(80,255,1.36),FX=858,s=.5415,on=True,flora=True,lz=None):
    x0,y0,z=K; b=studio(None,on=on,cl=sof(8.2),bright=True); b[1400:1484,0:30]=b[1400:1484,31:32]; im=cam(b,x0,y0,z).astype(np.float32); fon=im.copy(); X=lambda x:(x-x0)*z; Y=lambda y:(y-y0)*z
    cut_=int(Y(1398)); W_=np.zeros((1920,1080),np.uint8); W_[:cut_]=255; r=None
    if flora:
        F_,R_2=flora2(uzd); a=dict(ax=862/1449,ay=900/2576); T=lambda L:warp(L,s,FX+fl[0],Y(1172)-549+fl[1],**a)[0]; q=T(F_); q[cut_:]=0; put(im,q,sh=(17,17),op=.2,rim=False,clip=W_); r=T(R_2)
    J,lp=jay2(f,X(335),Y(1172),z,lapas); J[cut_:]=0; put(im,J,sh=(17,17),op=.2,rim=False,clip=W_)
    if r is not None: put(im,r,sh=(8,9),op=.18,rim=False)
    if krit: dx,dy,ro=krit; M=cv2.getRotationMatrix2D((525,Y(1172)-554),-ro,1); M[0,2]+=dx; M[1,2]+=dy; put(im,cv2.warpAffine(lp,M,(1080,1920)).clip(0,255).astype(np.uint8),sh=(8,9),op=.18,rim=False)
    for n,w,x,y in (('mix' if on else 'pop',490,440,1484),('mic_c',172,150,1478),('dry',178,778,1466),('plastic',178,898,1484)): put(im,warp(G_(n),w/G_(n).shape[1]*z,X(x),Y(y),ax=.36 if n=='dry' else .5,flip=n=='dry')[0],sh=(10,9),op=.2,rim=False)
    return im.clip(0,255).astype(np.uint8)
aug=None
def _aug():                                                    # vazonai ant stalo lieka prieš Florą
    x0,y0,z=80,500,1.36; b=cam(studio(None,on=True),x0,y0,z); h=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); g=((h[...,0]>18)&(h[...,0]<90)&(h[...,1]>95))|((h[...,0]<16)&(h[...,1]>150)); g=g.astype(np.uint8); g[:1050]=0; g[1221:]=0; g[:,:800]=0
    return cv2.dilate(cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),np.ones((5,5),np.uint8))[...,None]
if __name__=='__main__':
    S0=lambda *a,**k:scena2(*a,**k)
    A=scena2('v2_06'); B_=scena2('v2_08',1.,False,(30,-60,35)); C_=scena2('v2_04',1.,False,(70,330,130))
    A=rating(A,5); B_=rating(B_,5); C_=rating(C_,2)
    im=np.full((1130,1800,3),244,np.uint8)
    for i,x in enumerate((A,B_,C_)): cv2.imwrite(O+f's{i}.png',x); im[20:1051,15+i*595:595+i*595]=cv2.resize(x,(580,1031),interpolation=cv2.INTER_AREA)
    from PIL import ImageDraw,ImageFont; import PIL.Image as PI
    im=PI.fromarray(im[...,::-1]); dr=ImageDraw.Draw(im); F_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
    for i,t in enumerate(('0:23  „Five out of five!“','0:25  ČIK','0:27  „Two.“')): dr.text((22+i*595,1068),t,fill=(40,30,25),font=F_)
    im.save(O+'DJ_Jay2_lapelis_kadrai_v1.png')
