"""DJ Jay 2: A v2 – Flora +20 %, lapelis tarp ašmenų, pakeltas antakis, siauras stalas; antraštė – eilutė iš filmo"""
from keliai import J1,J2
exec(open(J2+'cover2.py').read().split("\nif __name"+"__")[0])
FZ,FXc,FY0=1.356,850,584                                     # Flora: mastelis (v1 1.13), galvos centras x, kaspino viršus y
JZ,JXc,JY=1.0,258,1412                                       # Jay: mastelis, akių vidurys
def antakis(f,up=24,rot=9):                                  # vienas antakis aukštyn: iškerpam tamsius taškus, užtaisom oda, dedam aukščiau
    x0,x1,y0,y1=757,840,620,674; p=f[y0:y1,x0:x1].copy(); m=(p[...,:3].max(2)<150).astype(np.uint8)
    n,lb,st,_=cv2.connectedComponentsWithStats(m,8); i=1+int(np.argmax(st[1:,4])); m=(lb==i).astype(np.uint8)*255; m=cv2.dilate(m,np.ones((3,3),np.uint8))
    f=f.copy(); f[y0-8:y1+8,x0-8:x1+8,:3]=cv2.inpaint(f[y0-8:y1+8,x0-8:x1+8,:3].copy(),cv2.dilate(cv2.copyMakeBorder(m,8,8,8,8,cv2.BORDER_CONSTANT),np.ones((7,7),np.uint8)),5,cv2.INPAINT_TELEA)
    P=np.zeros_like(f); a=cv2.GaussianBlur(m,(0,0),.7).astype(np.float32)/255; P[y0:y1,x0:x1,:3]=p[...,:3]*a[...,None]; P[y0:y1,x0:x1,3]=a*255
    R=cv2.getRotationMatrix2D(((x0+x1)/2,(y0+y1)/2),rot,1.06); R[1,2]-=up; P=cv2.warpAffine(P,R,(W_,H_),flags=cv2.INTER_CUBIC).astype(np.float32); A=P[...,3:]/255
    f[...,:3]=(f[...,:3]*(1-A)+P[...,:3]).clip(0,255).astype(np.uint8); return f
def vA2(txt=(('WHAT',540,400,186),('A DIVA!',540,560,186))):
    f,r=fl5(0.,None,'M'); f=antakis(f); J,_=jy3('#v4_16:AA',False); J=J.clip(0,255).astype(np.uint8).copy(); w_=J[1100:1222,155:215]; w_[cv2.dilate((w_[...,:3].min(2)>195).astype(np.uint8),np.ones((7,7),np.uint8))>0]=0
    q=lambda L:ast4(zm(L,FZ,858,403,FXc,FY0)); im=siena(); im=put_(im,q(f)); im=put_(im,ast4(zm(J,JZ,346,989,JXc,JY)))
    px,py=FXc+(528-858)*FZ,FY0+(793-403)*FZ                  # žirklių ašis
    M=cv2.getRotationMatrix2D(LB,LR,LZ); M[0,2]+=px+LD[0]-LB[0]; M[1,2]+=py+LD[1]-LB[1]; im=put_(im,ast4(cv2.warpAffine(LAPB,M,(W_,H_),flags=cv2.INTER_CUBIC)))
    F_=q(f)[...,3:]/255.; im=(put_(im,q(r),sh=None)*F_+put_(im,q(r))*(1-F_)).astype(np.uint8); im=stalas(im,1840); return title(im,txt)
LR,LZ,LD=28,1.3,(0,6)
if __name__=='__main__':
    im=vA2(); cv2.imwrite(CV_+'DJ_Jay2_virselis_A_v2.png',im); checks('A_v2',im)
