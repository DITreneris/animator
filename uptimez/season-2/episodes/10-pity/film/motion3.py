"""E10 motion test v3: the same beats in the real street (place.py)"""
from place import *
from hands4 import *
from dondrive import *
import place,motion
def base(op=0.): c=wall(op); ground(c); carpet(c); lamp(c); night(c); return c
BG=base()
# ---- car
OFFW=1250; cardx=CX0+CSC*CX+CSC*CS*CARDT.shape[1]/2; DADH=575; dk=DADH/DS.shape[0]; DADX=cardx+62; print('dad x',DADX)
def carw(t,dad=False):
    c=BG.copy(); posts(c); man(c,GL,-82); off=car_off(t)/OFF*OFFW
    if dad and t<-.16:
        dn=430*sm(e(-.47,-.20,t)); D=c.copy(); foot(D,DADX,GFY-3,110,14); lay(D,DS,[[dk,0,DADX-DS.shape[1]*dk/2],[0,dk,GFY+4-DADH+dn]]); c[:GFY+8+OY]=D[:GFY+8+OY]
    if off<OFFW-1: cartop(c,off,im=car2(pitch(t),off/(WR*CSC)*57.3,True,don_at(t)),pad=PAD)
    return view(c)
# ---- the cardboard is taken out of the car
hm=np.zeros(GM.shape[:2],np.uint8); cv2.fillPoly(hm,[np.int32([(0,452),(66,436),(84,416),(84,505),(0,520)])],1); HND=GM.copy(); HND[hm==0]=0
CARE=None; SHR=.24
OPEN=None
def cardw(t):
    """he comes, bends, takes the board by its edge, straightens up with it, turns it edge-on, backs in. The board hangs on his hand all the time"""
    global OPEN
    if OPEN is None: OPEN=base(1.)
    op=so(e(.30,.65,t)); c=base(op) if 0<op<1 else (BG.copy() if op==0 else OPEN.copy()); posts(c,False); fall=sm(e(.02,.34,t))
    if fall<1:
        M=np.float32([[PS,0,540*(1-PS)],[0,PS,1490-1474*PS]]); R_=cv2.getRotationMatrix2D((148,1042),-72*fall,1-.6*fall); lay(c,RO,(np.vstack([M,[0,0,1]])@np.vstack([R_,[0,0,1]]))[:2])
    k=int(round(t*15)); come=so(e(0,.28,t)); up=sm(e(.40,.66,t)); side=sm(e(.66,1.15,t)); turn=sm(e(1.24,1.46,t)); back=sm(e(1.20,1.95,t)); ph=[1,0,-1,0][(k//2)%4] if 0<back<1 or 0<side<1 else 0
    c0=CSC*CS; W0,H0=CARD0.shape[1],CARD0.shape[0]; cL=CX0+CSC*CX+c0*90; cT=WB2-1018*CSC+CSC*CY+c0*20                 # the board in the car: its left and top
    fxr,fyr=.735,.345; nx,ny=cL+fxr*W0*c0,cT+fyr*H0*c0                                                              # where he takes it: the edge by its neck
    gk=GS*(1-SHR*back); h,w=GBODY.shape[:2]; dip=ny-(GFY-h*GS+GH[1]*GS)                                               # so low must he bend
    hx=(nx+150*(1-come))-(80*up)-45*side; hx=hx+(700-(nx-125))*back; hy=ny-(dip+34)*up
    fy=GFY+(1362-GFY)*back; hy_s=fy-h*gk+GH[1]*gk-34*(1-back); hy=hy if back==0 else hy_s
    gx=hx-GH[0]*gk; gy=hy-GH[1]*gk; G_=[[gk,0,gx],[0,gk,gy]]
    foot(c,gx+w*gk*.66,fy-4,w*gk*.24,13); lay(c,step(GBODY,ph),G_)
    grab=t>=.28; ck=c0*(1-SHR*back); flat=abs(np.cos(turn*np.pi/2)); ang=(-5*np.sin(np.pi*e(.40,.75,t)))
    if not grab: bx,by,ck,flat=nx,ny,c0,1.
    else: bx,by=hx,hy
    flat=max(flat,.20)
    src=CAR_CARD if flat>.9 else CARDT; T=np.array([[ck*flat,0,bx-(90+fxr*W0)*ck*flat],[0,ck,by-(20+fyr*H0)*ck],[0,0,1]]); R_=np.vstack([cv2.getRotationMatrix2D((90+fxr*W0,20+fyr*H0),ang,1),[0,0,1]])
    if flat<=.9: sl=slab(46,int(H0*.93)); lay(c,sl,[[ck*(1-flat)*1.75,0,bx-26*ck],[0,ck,by-(fyr*H0-25)*ck]])
    hug=t<.299
    if not hug: lay(c,src,(T@R_)[:2])
    lay(c,GARM,G_)
    bow=7*np.sin(np.pi*e(.45,1.05,t)); h,w=GL.shape[:2]; foot(c,-82+w*GS/2,GFY-5,w*GS*.36,15); M=cv2.getRotationMatrix2D((w*.5,h*1.),-bow,GS); M[:,2]+=[-82+w*GS/2-w*.5,GFY-h]; lay(c,GL,M)
    cartop(c,0,im=car2(pitch(1.2+t),0,hug,don_at(1.2+t)),pad=PAD)
    if hug: lay(c,GARM,G_)
    return view(c)
# ---- at the rope: Don on the left, the guard on the right, as they stand seen from the door
FR0=front(); PP_=1.08; PX=(W-W*PP_)/2-6; PY=208; GG=1.49; GYF=1822; GX_=585; ROM=RO[:,::-1].copy(); POM=PO; HKM=HOOK[:,::-1].copy()
def ropeup(im,t,t0):
    w_=1+.55*np.exp(-7*(t-t0))*np.cos(2*np.pi*4*(t-t0)) if t>=t0 else 1; warp(im,ROM,[[PP_,0,PX],[0,PP_*w_,PY+1037*PP_*(1-w_)]])
def ropew(t):
    T=.80; im=FR0.copy(); j=np.exp(-8*max(t-T,0))*(t>=T); fx,fy=350,612+STAND.shape[0]*1.12
    def don_(q,hx,foot_,k,x,y,rot=0,sx=1,sy=1):                     # hx: his middle, foot_: his soles, in the drawing
        M=cv2.getRotationMatrix2D((hx,foot_),rot,1); M=np.array([[k*sx,0,x-hx*k*sx],[0,k*sy,y-foot_*k*sy]],float)@np.vstack([M,[0,0,1]]); warp(im,q,M)
    K=STAND.shape[0]*1.12/634/2
    if t<.30:                                                        # he runs up, worried
        u=e(0,.30,t); hop=abs(np.sin(np.pi*u*2))*34; k=K*(.82+.18*so(u)); y=fy-92*(1-so(u)); ft(im,fx-60*(1-u),y-4,190*k/K,20); don_(GP_['climb'],400,1258,k,fx-90*(1-so(u)),y-hop,4 if u<.5 else -3)
    elif t<.50:                                                      # he sees the guard
        ft(im,fx,fy-4,205,20); sx,sy=pop(t-.30); don_(GP_['hey'],382,1278,K,fx,fy,0,sx,sy)
    else:                                                            # and puts the smile on
        ft(im,fx,fy-4,205,20); sx,sy=pop(t-.50); don_(STAND,255,STAND.shape[0],1.12,fx-16*j,fy,3.2*j,sx,sy)
    for x in (118,): ft(im,PX+x*PP_,1802,110,15)
    put(im,POM,PX,PY,PP_)
    if t>=T: ropeup(im,t,T)
    else:
        v=sm(e(.48,.78,t)); a=np.array((958,1333.)); hx,hy=625,1345; b=np.array((hx+(126-hx)*v,hy+(1328-hy)*v-120*np.sin(np.pi*v))); m=(a+b)/2+np.array((0,210-60*v)); tt=np.linspace(0,1,50)[:,None]; q=np.int32(((1-tt)**2*a+2*(1-tt)*tt*m+tt*tt*b)*16)
        cv2.polylines(im,[q],False,(14,6,50),40,cv2.LINE_AA,4); cv2.polylines(im,[q],False,(44,24,132),27,cv2.LINE_AA,4)
    ft(im,GX_+GM.shape[1]*GG*.62,GYF-6,215,24)
    if t>=T+.06: put(im,GST,GX_-GP*GG,GYF-806*GG,GG)
    else: put(im,GM,GX_,GYF-806*GG,GG)
    if t<T: warp(im,HKM,[[PP_,0,b[0]-95],[0,PP_,b[1]-42]])
    return im
DSF=DS[:,::-1].copy(); MGF=MGS[:,::-1].copy()
def lastw(t):
    im=FR0.copy(); ds=1150/DS.shape[0]; ft(im,345,1764,205,20); put(im,DSF,345-DS.shape[1]*ds/2,616,ds); ft(im,PX+118*PP_,1802,110,15); put(im,POM,PX,PY,PP_); ropeup(im,t,0); ft(im,862,1812,190,22); put(im,MGF,1080-800+92,532,1.); star(im,1080+92-277+0,791,1.03); return im
def frames():
    fps=30
    for i in range(36): yield '1a',i,carw(i/fps)
    for n,f,N in (('1b',cardw,66),('1c',ropew,46),('5c',shot_5c,24),('6b',shot6,42),('8a',lastw,27)):
        for i in range(0,N,2): im=f(i/fps); yield n,i,im; yield n,i+1,im
    st=carw(T0,True)
    for i in range(-38,0): yield '8b',i,(st if i<-25 else carw(i/fps,True))
if __name__=='__main__':
    if len(sys.argv)>1:
        L=[cv2.resize(f(t).clip(0,255).astype(np.uint8),(300,533),interpolation=cv2.INTER_AREA) for f,t in eval(sys.argv[1])]
        while len(L)%7: L.append(L[0]*0)
        cv2.imwrite('v1.png',np.vstack([np.hstack(L[i:i+7]) for i in range(0,len(L),7)])); sys.exit()
    p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 540x960 -r 30 -i - -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart /home/claude/out/E10_judesio_bandymas.mp4'.split(),stdin=subprocess.PIPE); n=0; log=[]
    for nm,i,im in frames(): p.stdin.write(cv2.resize(im.clip(0,255).astype(np.uint8),(540,960),interpolation=cv2.INTER_AREA).tobytes()); log.append(nm); n+=1
    p.stdin.close(); p.wait(); print(n,n/30,{k:log.index(k) for k in dict.fromkeys(log)})
