"""DJ Jay 3: trys viršeliai (antraštės – eilutės iš filmo). A FIVE OUT OF FIVE!  B WHAT'S GOING ON?!  C BOO."""
import keliai3
import sys; sys.argv=['x']
exec(open(keliai3.O3+'filmas3.py').read().split("\nif __name__=='__main__' or True")[0])
import cairo as pc
_c2=open(J2+'cover2.py').read(); _s=_c2[_c2.index('import cairo as pc'):_c2.index('def vA(')].replace("CV_=O+'virselis/'","CV_=O3+'out/virs/'").replace("DJ_Jay2_","DJ_Jay3_"); exec(_s)
def fonas_(rgb,cy=1080):
    im=wall(rgb,cy=cy,dark=.42).astype(np.float32); yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); return (im*(1-.22*np.exp(-(((xx-540)/560)**2+((yy-430)/250)**2)**1.4))[...,None]).clip(0,255).astype(np.uint8)
def lay(d,a,x,y):                                                  # iškarpa -> 1080x1920 sluoksnis (BGRA, premultiplied kaip kiti)
    T=np.zeros((H_,W_,3),np.uint8); A_1=T.copy(); FF.put(T,d,a,x,y); FF.put(A_1,np.full_like(d,255),a,x,y); return np.dstack([T,A_1[...,0]])
def sarg_(x,fl,z,y): 
    d,a=lib('big_men_gemini/library_v1/guard_library_D_basic.png',0,1,z); d=np.ascontiguousarray(d[:,::-1] if fl else d); a=np.ascontiguousarray(a[:,::-1] if fl else a); a=np.float32(a); a=a/255 if a.max()>1.5 else a; s=z/3.4; c=d.shape[1]//2; h=np.zeros(a.shape,np.float32); P=[((X+70-0)*s,(Y+380)*s) for X,Y in ((64,117),(58,134),(51,149),(43,166),(54,169),(66,174),(67,158),(64,146),(66,130))]; P=[(c+(-1 if fl else 1)*X,Y) for X,Y in P]; cv2.fillPoly(h,[np.int32(P)],1.); a=a*(1-cv2.GaussianBlur(h,(0,0),.9)); a=np.minimum(a,cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),.8)); return lay(d,a,x-d.shape[1]//2,y)
def jayv(f,z,x,ch):                                                # stačias Jay: smakras ties ch
    J=jay2(f,540,1000,1.6,True)[0].clip(0,255).astype(np.uint8).copy(); return ast4(zm(J,z/1.6,540,1000,x,ch))
def kan(im,x0,y,w,n=5):
    q=im.astype(np.float32); r=G_('can')
    for i in range(n): put(q,warp(r,w/r.shape[1],x0+i*(w+18),y,rot=-6)[0],sh=(8,10),op=.25,rim=False)
    return q.clip(0,255).astype(np.uint8)
def ilgas(f):                                                      # rankovės tęsiasi už kadro, kelnės mėlynos kaip filme
    J=cuj(f).copy(); 
    for x in list(range(150,336))+list(range(745,931)):
        q=np.where(J[900:,x,3]>200)[0]
        if len(q) and q[-1]>150: e=900+q[-1]-14; J[e:,x]=J[e,x]
    B=J[1400:].astype(int); m=(B[...,2]>B[...,0]+8)&(B[...,2]>B[...,1]+2)&(B[...,:3].max(2)>50)&(B[...,:3].max(2)<200)&(B[...,3]>200)&(abs(np.arange(1080)-540)<205)[None]; l=B[...,:3].mean(2); K=J[1400:]; K[...,0][m]=np.clip(l*1.15,0,255)[m]; K[...,1][m]=np.clip(l*.88,0,255)[m]; K[...,2][m]=np.clip(l*.52,0,255)[m]; return J
PUR=(140,40,96)
def cA():
    im=fonas_(PUR); im=put_(im,sarg_(172,False,4.0,540)); im=put_(im,sarg_(908,True,4.0,540)); im=put_(im,jayv('!',1.72,540,1560)); im=stalas(im,1735); return title(im,[('FIVE',540,405,196),('OUT OF FIVE!',540,575,150)])
def cB():
    im=fonas_(PUR); im=put_(im,sarg_(150,False,3.7,640)); im=put_(im,sarg_(930,True,3.7,640)); im=stalas(im,1735); J=ilgas('v2_08+O'); M=cv2.getRotationMatrix2D((540,470),186,1.16); M[:,2]+=[0,1170-470]; im=put_(im,ast4(cv2.warpAffine(J,M,(W_,H_),flags=cv2.INTER_CUBIC))); return title(im,[("WHAT'S",540,390,186),('GOING ON?!',540,560,168)])
def cC():
    z=1.42; X=700; im=fonas_((52,30,196)); J=ast4(zm(cuj('v2_08+O'),.93,540,800,275,1290)); M=cv2.getRotationMatrix2D((275,1000),-9,1); im=put_(im,cv2.warpAffine(J,M,(W_,H_))); i=cv2.imread(O3+'out/kt/0100.png'); i=cv2.resize(i,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); f=i.astype(np.float32); g=cv2.GaussianBlur(f[...,1]-np.maximum(f[...,0],f[...,2]),(0,0),1); al=1-np.clip((g-14)/30,0,1); f[...,1]=np.minimum(f[...,1],np.where((al<1)|(cv2.erode(al,np.ones((7,7)))<1),np.maximum(f[...,0],f[...,2]),255)); al=al.astype(np.float32); al[int(617*z):]=0; im=put_(im,lay(f.clip(0,255).astype(np.uint8),al,X-int(637*z),1735-int(617*z))); im=stalas(im,1735); return title(im,[('BOO.',540,500,300)])
if __name__=='__main__':
    o=[]
    for n,g in (('A_v1',cA),('B_v1',cB),('C_v1',cC)): im=g(); cv2.imwrite(CV_+f'DJ_Jay3_virselis_{n}.png',im); checks(n,im); o.append(im)
    s=np.full((960+240,3*560,3),245,np.uint8)
    for i,im in enumerate(o): s[:960,i*560+10:i*560+550]=cv2.resize(im,(540,960),interpolation=3); s[975:1188,i*560+220:i*560+340]=cv2.resize(im,(120,213),interpolation=3)
    cv2.imwrite(CV_+'DJ_Jay3_virseliai_v1.png',s)
