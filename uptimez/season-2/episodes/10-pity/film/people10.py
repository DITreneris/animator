"""E10: the club has guests and a queue. Library: club/guests (season 2), npc_walkers/crowd. They stand, breathe with the beat, look at their phones"""
from motion3 import *
from neon10 import *
import neon10,place,motion3
def npc(n,d,f):
    q=crop(rd('pp/%s__walk_%s_%02d.png'%(n,d,f))); a=q[...,3]; q[...,3]=cv2.erode(a,np.ones((3,3))); return q
def figure(im,sp,x,fy,h,dark=.8,bob=0,blur=0,tint=(1,1,1),lay_=None):
    """x: middle, fy: soles"""
    k=h/sp.shape[0]; p=sp.copy(); p[...,:3]*=np.float32(tint)*dark
    if blur: p[...,:3]*=p[...,3:]/255; p=cv2.GaussianBlur(p,(0,0),blur/k); p[...,:3]=np.where(p[...,3:]>1,p[...,:3]*255/np.maximum(p[...,3:],1),0).clip(0,255)
    sy=(h-bob)/h; M=[[k,0,x-sp.shape[1]*k/2],[0,k*sy,fy-sp.shape[0]*k*sy]]; (lay(im,p,M) if lay_ else warp(im,p,M))
SW=dict()
def N(n,d,f):
    if (n,d,f) not in SW: SW[n,d,f]=npc(n,d,f)
    return SW[n,d,f]
PH=[0.]                                                          # the film's clock, for everybody in the background
B8=60/117.2
def bb(i,a=5): x=(PH[0]/B8+i*.37)%1; return a*(x<.5)
# ---- the queue behind Don, at the kerb; seen from the door
QUEUE=[('blonde_trench','R',2,86,1462,760),('hipster','L',4,620,1470,790),('red_coat_woman','L',2,742,1452,740),('businessman','R',4,222,1444,740)]
FRC=FR0.copy()
def queue(t):
    im=FRC.copy()
    for i,(n,d,f,x,fy,h) in enumerate(sorted(QUEUE,key=lambda q:q[4])): ft(im,x,fy-3,92,10,.5,6); figure(im,N(n,d,f),x,fy,h,.58,bb(i),1.6,(1.10,.97,.92))
    return im
# ---- the queue along the wall, seen from the street
WALLQ=[('red_coat_woman','L',2,985,1408,545),('hipster','L',4,1080,1414,570),('blonde_trench','L',2,1168,1410,550),('businessman','R',4,20,1408,560),('green_coat_woman','R',2,-72,1412,545)]
P0=place.posts
def posts(c,rp=True):
    for i,(n,d,f,x,fy,h) in enumerate(WALLQ): foot(c,x,fy-3,70,9,.5,5); figure(c,N(n,d,f),x,fy,h,.66,bb(i,4),0,(1.02,.95,.95),True)
    P0(c,rp)
place.posts=posts; motion3.posts=posts
# ---- the guests
def cutg(f,x0,x1,foot_=None):
    q=rd('pp/%s.png'%f)[:,x0:x1].copy()
    if foot_: q[foot_:]=0
    return crop(q)
GUE=dict(mous=cutg('bar_1',0,540,1375),lady=cutg('bar_1',560,1000,1375),blonde=cutg('poker_1',0,332),big=cutg('poker_1',332,728),white=cutg('poker_1',728,1080))
def legs(sp):                                                    # for the far ones: the body goes on down, in the dark
    h,w=sp.shape[:2]; o=np.zeros((int(h*2.05),w,4),np.float32); o[:h]=sp; r=np.where(sp[int(h*.80),:,3]>120)[0]; a,b=r.min(),r.max(); m=(a+b)//2; c=np.median(sp[int(h*.62):int(h*.78),a+12:b-12,:3].reshape(-1,3),0)*.6
    z=np.zeros(o.shape,np.float32); cv2.fillPoly(z,[np.int32([(a+6,int(h*.80)),(b-6,int(h*.80)),(b-int(w*.10),o.shape[0]-4),(m+6,o.shape[0]-4),(m,int(h*1.25)),(m-6,o.shape[0]-4),(a+int(w*.10),o.shape[0]-4)])],(*c.tolist(),255)); al=o[...,3:]/255; return np.dstack([o[...,:3]*al+z[...,:3]*(1-al),np.maximum(o[...,3],z[...,3])])
FULL={k:legs(v) for k,v in GUE.items()}
def inside_far(im,L,base_,h,dark,blur):
    for i,(n,x) in enumerate(L): figure(im,FULL[n],x,base_,h,dark,bb(i,7),blur,(.95,.85,1.08))
DR0=neon10.dr
def dr(op):                                                      # a full house behind the open door
    global FAC_
    f0=neon10.FAC
    if op>0: neon10.FAC=FAC_P
    o=DR0(op); neon10.FAC=f0; return o
FAC_P=neon10.FAC.copy(); inside_far(FAC_P,(('mous',262),('lady',352),('big',735),('blonde',640),('white',832)),1326,470,.50,1.5); place.dr=dr
def guests(im,L,dark=.66,blur=1.2):
    """behind Dad's table: L of (name, middle x, waist y, height)"""
    for i,(n,x,wy,h) in enumerate(L): figure(im,GUE[n],x,wy,h,dark,bb(i,8),blur,(.97,.92,1.03))
if __name__=='__main__':
    L=[N(n,d,f) for n in ('blonde_trench','hipster','red_coat_woman','businessman','green_coat_woman') for d,f in (('L',1),('L',2),('L',3),('L',4))]; c=np.full((H,W,3),140.,np.float32)
    for i,s_ in enumerate(L): figure(c,s_,70+(i%8)*132,600+600*(i//8),540 if 0 else 380,1.)
    cv2.imwrite('v1.png',c.clip(0,255).astype(np.uint8))
