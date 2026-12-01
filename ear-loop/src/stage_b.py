"""ECHO CHAMBER stage B: the 225 frames. Rig in master space (1449x2576), then the layout to 1080x1920.
   python3 stage_b.py OUT --from A --to B
Layout (my pick, Tomas said "proceed" without choosing): the painting at 0.70, 30 px up, so the ear's top is not cut
and the bell's clapper clears the captions; the cabinet's sides and base are extended by mirroring. Title ECHO /
CHAMBER on the dark wall right of the ear (one layer, same pixels every frame). Maker's plate PROMPTANATOMY.APP on
the back wall left of the bell. Rings of sound rise from the bell to the ear each bar. Bar 4: the pan stalls."""
import sys, os, numpy as np, cv2
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from PIL import Image, ImageDraw, ImageFilter
import plate_title_lib as PT
import rig2, timeline as T
args=sys.argv[1:]; OUT=args[0]; lo,hi=0,T.N
if "--from" in args: i=args.index("--from"); lo=int(args[i+1]); hi=int(args[i+3])
H,W=rig2.H,rig2.W; N=T.N; BAR=T.BAR
# ---- the plate on the back wall (drawn once into every layer that shows the wall there)
PBOX=(150,1965,448,2017)
for name in ("UNDER","PL","M"):
    setattr(rig2,name,PT.maker_plate(getattr(rig2,name),box=PBOX,text="PROMPTANATOMY.APP"))
rig2.BM=PT.maker_plate(rig2.BM,box=PBOX,text="PROMPTANATOMY.APP")
# ---- bar 4: the pan stalls on the press, then lets go hard; timing only, so the loop stays exact
PAN4=[(0,-0.7),(8,0.4),(14,0.0),(26,0.0),(30,2.4),(35,2.65),(38.5,2.8),(41.1,-2.3),(42.5,-1.5)]
FREE4=[(0,4.6),(5,2.2),(10,0.0),(39.5,0.0),(41.1,0.3),(42.8,3.4)]
def pan(c): return T.cyc(PAN4,c%BAR) if (c%N)//BAR==3 else T.pan(c)
def free(c): return max(0.0,T.cyc(FREE4,c%BAR)) if (c%N)//BAR==3 else T.free(c)
TH=np.array([rig2.bell_angle(pan(c))+free(c) for c in range(N)]); GAIN=np.full(N,4.5); GAIN[170:177]=1.5   # the bar-4 yank: the hand on the rope damps the clapper; one strike on 180
CL=T.clapper(TH,GAIN)
# ---- ear and eardrum
M=rig2.M; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
EAR=((M[...,0]>140)&(M[...,1]<0.80*M[...,0])&(yy<820)&(xx>280)&(xx<960)).astype(np.float32); EAR=cv2.GaussianBlur(EAR,(0,0),6)
DRUM=cv2.GaussianBlur(rig2.disc((735,535),92).astype(np.float32),(0,0),8)
def env(u,a,b,c,d): return float(np.clip((u-a)/(b-a),0,1)*np.clip((d-u)/(d-c),0,1))
# ---- rings of sound: three per strike, rising from the bell's mouth to the ear, growing and fading
SRC=np.array((684.,2120.)); DST=np.array((735.,560.))
def rings(img,c):
    lay=np.zeros((H,W),np.float32)
    for back in (0,1):                                    # the last bar's rings still travelling at the join
        u=c%BAR+back*BAR
        for k,t0 in enumerate((0.0,3.0,6.0)):
            age=u-t0
            if not 0<=age<=26: continue
            p=age/26.0; e=p*p*(3-2*p); cen=SRC+(DST-SRC)*e
            rx=110+250*np.sin(np.pi*min(p,1)*0.5)*(1-0.55*p); ry=rx*0.42
            a=0.85*min(age/2.0,1)*(1-p)**1.2*(1.0-0.22*k)
            cv2.ellipse(lay,(int(cen[0]),int(cen[1])),(int(rx),int(ry)),0,180,360,float(a),4,cv2.LINE_AA)
    glow=cv2.GaussianBlur(lay,(0,0),7)*1.6+cv2.GaussianBlur(lay,(0,0),1.2)
    gold=np.array([255,214,150],np.float32)
    return img+(gold-img*0.5)*np.clip(glow,0,0.95)[...,None]*0.85
def master_frame(c):
    u=c%BAR; bar=(c%N)//BAR
    img,info=rig2.pose(pan(c),CL[c%N],free=free(c))
    # the eardrum shivers as the rings arrive (u 21-29); the ear flushes while the pan stalls in bar 4
    sh=env(u,20,23,26,30)*(0.5+0.5*np.sin(u*2.4))
    if sh>0: img=img*(1+0.10*sh*DRUM[...,None])
    if bar==3:
        fl=env(u,31,36,40,44)
        if fl>0: img=img*(1-fl*EAR[...,None]*np.array([-0.10,0.07,0.07],np.float32))
    img=rings(img,c)
    # light on the downbeat: the bell's strike lights the niche a little, rising over the bar's last 4 frames
    k=max(np.exp(-u/7.0),(u-40)/5.0 if u>40 else 0.0)
    return np.clip(img*(1+0.045*k),0,255)
# ---- layout to 1080x1920
S=0.70; OX=int(round((1080-W*S)/2)); OY=-30
def layout(img):
    small=cv2.resize(img,(int(round(W*S)),int(round(H*S))),interpolation=cv2.INTER_AREA)
    can=np.zeros((1920,1080,3),np.float32); h,w=small.shape[:2]
    y0=max(0,OY); sy0=y0-OY; hh=min(1920-y0,h-sy0)
    can[y0:y0+hh,OX:OX+w]=small[sy0:sy0+hh]
    can[:,:OX]=can[:,2*OX-1:OX-1:-1]; can[:,OX+w:]=can[:,OX+w-1:2*(OX+w)-1080-1:-1]      # the sides, mirrored
    b=y0+hh; can[b:]=can[2*b-1920-1:b-1][::-1] if 2*b-1920-1>0 else can[b-1]          # the base, mirrored
    return can
TITLE_X,TITLE_Y=705,178
def title_layer():
    ink=Image.new("L",(1080,1920),0); d=ImageDraw.Draw(ink)
    PT.tracked(d,(TITLE_X+4,TITLE_Y),"ECHO",PT.font(78,"Black"),255,0.14)
    PT.tracked(d,(TITLE_X,TITLE_Y+86),"CHAMBER",PT.font(44,"Bold"),255,0.16)
    I=np.asarray(ink,np.float32)/255
    r=np.random.default_rng(21); low=cv2.GaussianBlur(r.uniform(0,1,(1920,1080)).astype(np.float32),(0,0),9); low=(low-low.min())/(low.max()-low.min())
    fine=cv2.GaussianBlur(r.uniform(0,1,(1920,1080)).astype(np.float32),(0,0),1.3); fine=(fine-fine.min())/(fine.max()-fine.min())
    edge=cv2.GaussianBlur(I,(0,0),1.6); a=np.clip(cv2.GaussianBlur(I,(0,0),0.5)*1.05-0.55*np.clip(fine-0.62,0,1)*(1.25-edge),0,1)
    sh=lambda dx,dy,s_: cv2.GaussianBlur(np.roll(np.roll(I,dy,0),dx,1),(0,0),s_)
    col=np.array([210,186,137],np.float32)[None,None,:]*(0.94+0.12*low[...,None])
    under=[(sh(3,3,1.3)*0.85,np.array([28,18,9],np.float32)),(sh(-1,-1,0.6)*0.55,np.array([240,224,184],np.float32))]
    blk=np.zeros((1920,1080),np.float32); blk[TITLE_Y-20:TITLE_Y+150,TITLE_X-25:TITLE_X+300]=1; dark=cv2.GaussianBlur(blk,(0,0),40)[...,None]*0.40
    return a[...,None],col,under,dark
TA,TC,TU,TD=title_layer()
rng=np.random.default_rng(7); GR=cv2.GaussianBlur(rng.normal(0,1,(1920,1080)).astype(np.float32)*18,(0,0),0.7)
def finish(can):
    im=Image.fromarray(np.clip(can,0,255).astype(np.uint8)); o=np.asarray(im.filter(ImageFilter.UnsharpMask(1.1,90,2)),np.float32)
    o=o*(1-TD)
    for m,cc in TU: o=o*(1-m[...,None])+cc*m[...,None]
    o=o*(1-TA)+TC*TA+GR[...,None]*0.38
    return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True)
    for c in range(lo,hi):
        finish(layout(master_frame(c))).save(OUT+"/f_%03d.png"%c,compress_level=1)
        if c%15==0: print("frame",c,flush=True)
