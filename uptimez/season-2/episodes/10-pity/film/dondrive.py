"""E10: the real Don in the car. He drives, he greets, he is ignored, he climbs out. No microphone: that one is printed on the cardboard"""
from motion import *
GP_={n:rd('g4c_%s.png'%n) for n in ('drive','hail','hey','climb')}; HC_={'drive':(197,132),'hail':(247,131),'hey':(191,136),'climb':(233,142)}; DKS=1.64
for n in GP_:                                                    # enlarged once, with clean edges
    q=GP_[n]; q=cv2.resize(q,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); b=cv2.GaussianBlur(q[...,:3],(0,0),2.2); q[...,:3]=np.clip(q[...,:3]*1.5-b*.5,0,255); q[...,3]=np.clip((q[...,3]-70)*1.9,0,255); GP_[n]=q
WHL=np.zeros((Hh,Ww,4),np.uint8); cw=(746,592); cv2.ellipse(WHL,cw,(36,128),-8,0,360,(18,14,14,255),42,cv2.LINE_AA); cv2.ellipse(WHL,cw,(36,128),-8,0,360,(46,40,40,255),22,cv2.LINE_AA); WHL=WHL.astype(np.float32); WHL[int(655):]=0
BD2=BODY.copy(); z_=np.zeros((Hh,Ww),np.uint8); cv2.ellipse(z_,(757,607),(21,54),-14,0,360,1,-1); z_=cv2.dilate(z_,np.ones((5,5))); z_[652:]=0; z_[:, :735]=0; BD2[z_>0]=0; tan=(BD2[...,2]>110)&(BD2[...,1]>80)&(yy<642)&(xx>1340)&(xx<1540); BD2[cv2.dilate(tan.astype(np.uint8),np.ones((3,3)))*(yy<638)>0]=0; PAD=300
def car2(pitch=0,roll=0,card=True,don=('drive',990,285,0,1.,1.,DKS)):
    """don: pose, where his head's middle is (in the car picture), turn, squash x, squash y, size"""
    o=np.zeros((Hh+PAD,Ww,4),np.float32)
    def lay(sp,M):
        M=np.float32(M).copy(); M[1,2]+=PAD
        p=sp.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.warpAffine(p,M,(Ww,Hh+PAD),flags=cv2.INTER_AREA if M[0][0]<.9 else cv2.INTER_LINEAR); a=np.clip(f[...,3:],0,255)/255; o[...,:3]=o[...,:3]*(1-a)+np.clip(f[...,:3],0,255); o[...,3]=np.maximum(o[...,3],a[...,0]*255)
    B=cv2.getRotationMatrix2D((920,881),pitch,1); B3=np.vstack([B,[0,0,1]])
    hug=don and don[0]=='hail'                                     # his arm goes round his cardboard, not over its face
    def cardlay(): c=CAR_CARD.copy(); c[int((700-CY)/CS):]=0; lay(c,(B3@np.array([[CS,0,CX],[0,CS,CY],[0,0,1.]]))[:2])
    if card and not hug: cardlay()
    seat=BD2.copy(); seat[(yy>line-4)|(xx<1100)]=0; lay(seat,B); rest=BD2.copy(); rest[(yy<=line-4)&(xx>=1100)&(xx<1330)]=0
    if don:
        n,x,y,rot,sx,sy,k=don; q=GP_[n]; hx,hy=HC_[n]; k=k/2; foot_=(q.shape[0]/2-hy)*2*k                       # squashed about the feet
        R_=np.vstack([cv2.getRotationMatrix2D((hx*2,hy*2+300),rot,1),[0,0,1]]); S_=np.array([[k*sx,0,x-hx*2*k*sx],[0,k*sy,y+foot_-(foot_+hy*2*k)*sy],[0,0,1]]); 
        if n!='drive': lay(WHL,B)
        lay(rest,B)if 0 else None
        q=q.copy(); q[int((HC_[n][1]+(800-y)/(2*k))*2):]=0
        lay(q,((B3 if n!='climb' else np.eye(3))@S_@R_)[:2])
    if card and hug: cardlay()
    lay(rest,B)
    if don and don[0]=='drive':                                   # the wheel and his hands stand before the dashboard
        pass
    for (cx,cy),q in zip(WC,WH_):
        R_=cv2.getRotationMatrix2D((WR+4,WR+4),roll,1); R_[:,2]+=[cx-WR-4,cy-WR-4]; lay(q,R_)
    al=o[...,3:]/255; o[...,:3]=np.where(al>.01,o[...,:3]/np.maximum(al,.01),0).clip(0,255); return o
def pop(u):
    """a new drawing lands: two short drawings of squash and stretch"""
    return (1.,1.) if u<0 or u>.20 else ((1.035,.95) if u<.067 else (.985,1.03) if u<.133 else (1.005,.995))
def don_at(T):
    """T: seconds from the first frame of the film"""
    if T<.62:
        d=lean(T)*.55; sx,sy=1,1+.012*np.sin(T*14)*(T<0); return ('drive',990-4*d,285+1.5*d,d,sx,sy,DKS)
    if T<1.499:
        u=T-.62; sx,sy=pop(u); j=abs(np.sin(np.pi*min(u/.28,2)))*22*(u<.56)*(1-.25*(u//.28)); return ('hail',905,262-j,0,sx,sy,DKS)            # three small jumps of joy
    if T<2.78:
        u=T-1.499; sx,sy=pop(u); return ('hey',985,236+26*sm(e(.45,.8,u)),3.5*sm(e(.5,.85,u)),sx,sy,DKS)                                     # then he sinks a little
    u=e(2.78,3.22,T); k=DKS+(1.14-DKS)*sm(u); ex=700-(634-142)*k; y=(262+(ex-262)*u)-120*np.sin(np.pi*u); v=e(3.22,3.42,T); return ('climb',985-215*u+75*v,y-46*abs(np.sin(np.pi*v)),(-8+14*u)*(u<1),1,1,k)
if __name__=='__main__':
    a=[]
    for T in (0,.3,.7,.9,1.8,2.7,2.9,3.05,3.2,3.3):
        im=np.full((Hh+PAD,Ww,3),120.,np.float32); c=car2(0,0,T<1.8,don_at(T)); al=c[...,3:]/255; im=im*(1-al)+c[...,:3]*al; a.append(cv2.resize(im,(640,460),interpolation=cv2.INTER_AREA))
    cv2.imwrite('v1.png',np.vstack([np.hstack(a[i:i+4]+[a[0]*0]*(4-len(a[i:i+4]))) for i in range(0,10,4)]).clip(0,255).astype(np.uint8))
