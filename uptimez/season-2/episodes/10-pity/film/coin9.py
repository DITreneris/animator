# the coin falls INTO his hand (Tomas, 2 Jan, 14:19; his Gemini picture G9). Runs inside film.py after lady8.py
def _key9(x0):
    s=cv2.imread('g9.png').astype(np.float32)[60:1040]; s=s[:,x0:x0+660]; g=s[...,1]-np.maximum(s[...,0],s[...,2]); a=1-np.clip((g-10)/70,0,1); s[...,1]=np.minimum(s[...,1],np.maximum(s[...,0],s[...,2])+4); m=(a>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m); a=a*cv2.dilate((l==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((5,5))); q=np.dstack([s*a[...,None],a*255]); q=cv2.resize(q,None,fx=KG,fy=KG,interpolation=cv2.INTER_CUBIC).clip(0,255); q[...,:3]=np.where(q[...,3:]>2,q[...,:3]*255/np.maximum(q[...,3:],1),0).clip(0,255); q[...,3]=cv2.GaussianBlur(cv2.erode(q[...,3],np.ones((3,3))),(0,0),.7); return q
KG=SN.shape[1]/611.; OPENH,HOLDH=_key9(160),_key9(1070); OX,OY=(202-160)*KG,(99-60)*KG      # where the old drawing's corner lies in the new ones
PALM=((246-202)*KG,(704-99)*KG)                                   # the middle of the open palm, from that corner
LANDT=1.04
def s3a(t):
    """he lifts the rope to slip under; a guest on the phone takes it for service and tips him: the coin drops straight into the open palm"""
    im=FR0.copy(); up=so(e(0,.22,t)); ds=1.; dx=205; kick=15*np.sin(np.pi*e(LANDT,LANDT+.16,t)); dy=FY-SN.shape[0]*ds+40*(1-up)+kick; u=e(.06,.98,t)
    def guest():
        s=1.62+.62*u; x=790-1480*u; fy=1668+215*u; bob=abs(np.sin(np.pi*u*6))*16; ft(im,x+170*s*.9,fy-6,150*s/2,18); put(im,MOB,x,fy-570*s-bob,s)
    bw=11*np.sin(np.pi*e(.05,1.35,t)); gx=70; ft(im,GX_+gx+250,GYF-6,215,24); M=cv2.getRotationMatrix2D((226,806),bw,GG); M[:,2]+=[GX_+gx+226*GG-226,GYF-806]; warp(im,GM,M)
    if u<.24: guest()
    put(im,POM,PX,PY,PP_); ys=np.where(SN[:,8,3]>200)[0]; yl=dy+ds*ys.mean(); tl=ds*len(ys); ys=np.where(SN[:,-9,3]>200)[0]; yr=dy+ds*ys.mean(); c_=(44,24,132)
    def bz(p,w):
        tt=np.linspace(0,1,50)[:,None]; p=np.array(p,float); q=np.int32(((1-tt)**2*p[0]+2*(1-tt)*tt*p[1]+tt*tt*p[2])*16); cv2.polylines(im,[q],False,(14,6,50),int(w),cv2.LINE_AA,4); cv2.polylines(im,[q],False,c_,int(w-14),cv2.LINE_AA,4)
    bz([(dx+14,yl),(dx-60,yl+40),(112,1318)],tl); bz([(dx+ds*SN.shape[1]-14,yr),(985,yr+150),(1010,1318)],tl); ft(im,dx+330,FY-4,230,20); held=t>=LANDT+.06
    put(im,HOLDH if held else OPENH,dx-OX*ds,dy-OY*ds,ds); cx_,cy_=dx+PALM[0],dy+PALM[1]
    def toss():                                                   # over the shoulder, a high arc, then straight down into the palm
        v=e(.46,LANDT,t); w=min(v/.72,1.); x=150+(cx_-150)*sm(w); y=985+(cy_-985)*v-470*np.sin(np.pi*v)*(1-v*.15); coin(im,x,y,46-8*v,(.95,.35,.8,.5)[int(t*15)%4] if v<1 else .38)
    if .46<=t<.66: toss()
    if u>=.24: guest()
    if t>=.66 and not held: toss()
    return im
