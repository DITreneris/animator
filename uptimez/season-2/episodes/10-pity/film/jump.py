"""E10: Don gets out of the car, cut on the action. And a sharp Dad from the canon sheet"""
from motion3 import *
import motion3,dondrive
# ---- Dad: body and head from the same sheet (father_reference_front), the eyes of the coffee Dad for the side look
def newdad():
    q=cv2.imread('da/ref.png'); q=cv2.resize(q,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC); s=q.astype(np.float32); bg=cv2.GaussianBlur(s,(0,0),1); d=(s[...,0]-s[...,2]); near=((s.min(2)>165)&(d>6)&(np.ptp(s,axis=2)<60))|((s.min(2)>120)&(d>4)&(np.ptp(s,axis=2)<30)&(np.abs(d-14)<16)); near=near.astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(near,connectivity=4); k=l[10,10]; a=(l!=k).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3))); n,l,st,_=cv2.connectedComponentsWithStats(a); a=(l==1+np.argmax(st[1:,4])).astype(np.uint8); a=cv2.erode(a,np.ones((5,5)))
    b=cv2.GaussianBlur(s,(0,0),2.2); s=np.clip(s*1.6-b*.6,0,255); return crop(np.dstack([s,cv2.GaussianBlur(a.astype(np.float32),(0,0),1.)*255]))
def dress(d):
    d=d.copy(); w=d.shape[1]; d[1120:1300,w-100:]=d[1120:1300,:100][:,::-1]                                     # the sheet's ring hand is broken: the other hand, mirrored
    yy_,xx_=np.mgrid[:d.shape[0],:w]; side=(xx_<118)|(xx_>w-118); sk=(d[...,2]>190)&(d[...,1]>140)&(d[...,2]-d[...,0]>40)&(d[...,3]>100); z=(side&sk&(yy_>1035)&(yy_<1128)).astype(np.uint8); z=cv2.dilate(z,np.ones((5,5)))>0; z&=(d[...,2]>60)&side&(yy_<1130); col=np.median(d[980:1030,60:100,:3].reshape(-1,3),0); d[z,:3]=col      # the sleeve goes to the wrist
    for a,b in (((34,1126),(97,1130)),((w-34,1126),(w-97,1130))): cv2.line(d,a,b,(22,26,38,255),9,cv2.LINE_AA)
    col=np.median(d[700:740,225:255,:3].reshape(-1,3),0); cv2.fillPoly(d,[np.int32([(173,762),(228,762),(228,852),(183,852),(174,838),(161,838)])],(*col.tolist(),255)); cv2.line(d,(163,830),(184,868),(22,26,38,255),9,cv2.LINE_AA)      # the black patch beside the arm
    return d
def look(d,dx):
    d=d.copy()
    for cx in (256,440):
        b=d[331:374,cx-52:cx+54]; yy_,xx_=np.mgrid[:b.shape[0],:b.shape[1]]; pu=((xx_-52)/25.)**2+((yy_-3)/31.)**2<1; inn=((b[...,:3].min(2)>170)|pu).astype(np.uint8); inn=cv2.morphologyEx(inn,cv2.MORPH_CLOSE,np.ones((5,5))); b[inn>0,:3]=(252,252,252); q=b.copy(); cv2.ellipse(q,(52+dx,2),(23,29),0,0,360,(22,26,38,255),-1,cv2.LINE_AA); m=cv2.GaussianBlur(inn.astype(np.float32),(0,0),.7)[...,None]; b[...,:3]=b[...,:3]*(1-m)+q[...,:3]*m
    return d
import dadhands
_d=dress(newdad()); DN=dadhands.arms(_d); DNS=dadhands.arms(look(_d,-21)); DNF=DN[:,::-1].copy(); DNSF=DNS[:,::-1].copy(); cv2.imwrite('dn.png',DNS)                # DNS looks to our left, mirrored to our right
motion3.DS=DN; motion3.DSF=DNSF; motion3.dk=motion3.DADH/DN.shape[0]
# ---- a body that bends: the shoes stay, the rest sinks; chain and hem come later than the head
def bend(sp,ch,cm,cb,shoe):
    """ch, cm, cb: how far the head, the middle and the hem have sunk (drawing pixels); shoe: the row where the shoes begin"""
    h=sp.shape[0]; y=np.arange(h,dtype=np.float32); pts=np.array([0,.50*h,.60*h,.86*h,shoe-1,h-1],np.float32); off=np.array([ch,ch,cm,cb,0,0],np.float32); dst=pts+off; dst=np.maximum.accumulate(dst+np.arange(6)*.01)
    if dst[3]>shoe+.02*h: pass                                     # the coat's hem may hang over the shoes
    src=np.interp(y,dst,pts).astype(np.float32); src[y<dst[0]]=-10; mx=np.tile(np.arange(sp.shape[1],dtype=np.float32),(h,1)); p=sp.copy(); p[...,:3]*=p[...,3:]/255; f=cv2.remap(p,mx,np.tile(src[:,None],(1,sp.shape[1])),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); f[...,:3]=np.where(f[...,3:]>1,f[...,:3]*255/np.maximum(f[...,3:],1),0).clip(0,255); return f
def worried(sp,cx,cy,w):
    o=sp.copy(); sk=np.median(o[140:165,470:530,:3].reshape(-1,3),0); m=np.zeros(o.shape[:2],np.float32); cv2.ellipse(m,(int(cx),int(cy)),(int(w*.74),int(w*.47)),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]; o[...,:3]=o[...,:3]*(1-m)+sk*m
    c=(int(cx),int(cy+w*.05)); cv2.ellipse(o,c,(int(w*.25),int(w*.31)),0,0,360,(12,8,38,255),-1,cv2.LINE_AA); cv2.ellipse(o,c,(int(w*.17),int(w*.23)),0,0,360,(40,20,130,255),-1,cv2.LINE_AA); return o
# arms up, but not happy any more: how he flies
HW=worried(GP_['hail'],484,352,160); GP_['fly']=HW; HC_['fly']=HC_['hail']
# ---- in the car: he props himself on the door, swings the leg over, pushes off
CLM=GP_['climb']; HANDY=(590-220)*2; HEADY=142*2
def prop(r):
    """hands stay where they are, the body above them rises by r (drawing pixels): the arms push him up"""
    h=CLM.shape[0]; y=np.arange(h,dtype=np.float32); pts=np.array([0,300,420,700,h-1],np.float32); off=np.array([-r,-r,-r,0,0],np.float32)+PADT; src=np.interp(y if 0 else np.arange(h+PADT,dtype=np.float32),pts+off,pts).astype(np.float32); src[np.arange(h+PADT)<off[0]]=-10; w=CLM.shape[1]; p=CLM.copy(); p[...,:3]*=p[...,3:]/255
    f=cv2.remap(p,np.tile(np.arange(w,dtype=np.float32),(h+PADT,1)),np.tile(src[:,None],(1,w)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); f[...,:3]=np.where(f[...,3:]>1,f[...,:3]*255/np.maximum(f[...,3:],1),0).clip(0,255); return f
PADT=120
for i,r_ in enumerate((-26,24,64)): GP_['prop%d'%i]=prop(r_); HC_['prop%d'%i]=(233,142+PADT/2)
OUT=1.95                                                          # second of 1b at which the film cuts, he is in the air
def don_at(T):
    if T<.50: d=lean(T)*.55; return ('drive',990-4*d,285+1.5*d,d,1,1+.012*np.sin(T*14)*(T<0),DKS)
    if T<.62: return ('drive',990,302,0,1.02,.97,DKS)                # he gathers himself
    if T<1.499:
        u=T-.62; y=(345,272,246,262)[min(int(u*15),3)]; j=abs(np.sin(np.pi*e(.34,.86,u)*2))*20; return ('hail',905,y-j,0,1,1,DKS)
    X0=T-1.2                                                         # the clock of 1b
    if X0<1.40: u=T-1.499; sx,sy=pop(u); return ('hey',985,236+26*sm(e(.45,.8,u)),3.5*sm(e(.5,.85,u)),sx,sy,DKS)
    yh=652-(HANDY-HEADY)/2*DKS                                       # his hands lie on the door's edge
    if X0<1.53: return ('prop0',975,yh,0,1,1,DKS)                    # he leans, the weight on his hands
    if X0<1.66: return ('prop1',972,yh,-3,1,1,DKS)                   # the arms push
    if X0<1.75: return ('prop2',968,yh,-5,1,1,DKS)                   # the knee comes up
    v=e(1.75,OUT+.05,X0); return ('climb',966-34*v,yh-44-215*v,-7-3*v,1,1,DKS)   # and off: one size all the way
dondrive.don_at=don_at; motion3.don_at=don_at
# ---- the landing, seen from the door
CUTL=.20                                                          # second of 1c at which he touches the carpet
def land(t):
    """returns (drawing, his middle, height above the carpet, turn)"""
    if t<CUTL: v=e(0,CUTL,t); return GP_['fly'],494,470*(1-v**1.6),-5*(1-v)
    u=t-CUTL; c=lambda q:0 if q<0 else 92*np.sin(np.pi*min(q/.30,1)*.5+np.pi*.18*(q<.0))*np.exp(-max(q-.10,0)*11) if q<.5 else 0
    def c(q):                                                     # down in two drawings, up in four, a little over
        return float(np.interp(q,[0,.067,.133,.267,.34,.44],[30,104,96,26,-10,0]))if q>=0 else 0.
    if u<.14: return bend(GP_['fly'],c(u),c(u-.05)*1.05,c(u-.10)*.9,1180),494,0,0
    return bend(GP_['hey'],c(u),c(u-.06)*1.1,c(u-.12),1186),382,0,0
def ropew(t):
    T=.94; im=FR0.copy(); j=np.exp(-8*max(t-T,0))*(t>=T); fx,fy=350,612+STAND.shape[0]*1.12; K=STAND.shape[0]*1.12/634/2
    def don_(q,hx,foot_,k,x,y,rot=0,sx=1,sy=1):
        M=cv2.getRotationMatrix2D((hx,foot_*.5),rot,1); M=np.array([[k*sx,0,x-hx*k*sx],[0,k*sy,y-foot_*k*sy],[0,0,1]])@np.vstack([M,[0,0,1]]); warp(im,q,M[:2])
    if t<.62:
        q,hx,hgt,rot=land(t); g=1-hgt/620; ft(im,fx,fy-4,205*g,20*g,.55*g,8+14*(1-g)); don_(q,hx,1278 if hx==382 else 1276,K,fx,fy-hgt,rot)
        if CUTL<=t<CUTL+.20:                                         # dust from under the shoes
            w=e(CUTL-.03,CUTL+.20,t); m=np.zeros((H,W),np.float32)
            for s_ in (-1,1):
                for a_,b_ in ((0,0),(46,-14)): cv2.ellipse(m,(int(fx+s_*(175+95*w+a_*w)),int(fy-14+b_)),(int(20+30*w),int(13+16*w)),0,0,360,.55*(1-w),-1)
            m=cv2.GaussianBlur(m,(0,0),3)[...,None]; im=im*(1-m)+np.float32((205,205,225))*m
    else:
        ft(im,fx,fy-4,205,20); sx,sy=pop(t-.62); don_(STAND,255,STAND.shape[0],1.12,fx-16*j,fy,3.2*j,sx,sy)
    ft(im,PX+118*PP_,1802,110,15); put(im,POM,PX,PY,PP_)
    if t>=T: ropeup(im,t,T)
    else:
        v=sm(e(T-.32,T-.02,t)); a=np.array((958,1333.)); hx,hy=625,1345; b=np.array((hx+(126-hx)*v,hy+(1328-hy)*v-120*np.sin(np.pi*v))); m=(a+b)/2+np.array((0,210-60*v)); tt=np.linspace(0,1,50)[:,None]; q=np.int32(((1-tt)**2*a+2*(1-tt)*tt*m+tt*tt*b)*16)
        cv2.polylines(im,[q],False,(14,6,50),40,cv2.LINE_AA,4); cv2.polylines(im,[q],False,(44,24,132),27,cv2.LINE_AA,4)
    ft(im,GX_+GM.shape[1]*GG*.62,GYF-6,215,24)
    if t>=T+.06: put(im,GST,GX_-GP*GG,GYF-806*GG,GG)
    else: put(im,GM,GX_,GYF-806*GG,GG)
    if t<T: warp(im,HKM,[[PP_,0,b[0]-95],[0,PP_,b[1]-42]])
    return im
if __name__=='__main__':
    L=[carw(t) for t in (.47,.53,.6,.63,.7,.77)]+[cardw(t) for t in (1.3,1.43,1.57,1.7,1.77,1.84,1.91)]+[ropew(t) for t in (0,.067,.133,.2,.267,.333,.4,.467,.533,.6,.667,.8)]
    L=[cv2.resize(i.clip(0,255).astype(np.uint8),(270,480),interpolation=cv2.INTER_AREA) for i in L]
    d=np.full((480,270,3),120.,np.float32); k=440/DN.shape[0]; put(d,DN,135-DN.shape[1]*k/2,20,k); L.append(d.astype(np.uint8))
    while len(L)%9: L.append(L[0]*0)
    cv2.imwrite('v1.png',np.vstack([np.hstack(L[i:i+9]) for i in range(0,len(L),9)]))
