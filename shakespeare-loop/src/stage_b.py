"""SELF-MADE MAN, stage B: the 225 frames (five bars of 3/4 at 120 BPM, 45 frames a bar).
   python3 stage_b.py OUT_DIR WAKE.jpg frame_01.png ... frame_16.png [--from A --to B]
Everything that moves is a function of the frame clock c (0..224):
  arm, bowl, lips      the 16 cut-outs, DIS-flow between like poses, hard pose changes where he changes pose
  the swallow          frame 04's lying figure slides into the mouth (c 15-23), clipped at the lips
  the next one         frame 13's figure rises from behind the rim (c 180-190)
  in the glass         frame 07's figure moved down the tube, frame 08's through the bend into the boiler
  gears, crank         one big gear (3 turns back per loop); the small gear and crank rock 22 degrees each way, once a bar
  he wakes             head and chest from the wake image, bar 4
  camera               1.5x, drifting 70 px down and back on one cosine"""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont
args=sys.argv[1:]; lo,hi=0,225
if "--from" in args: i=args.index("--from"); lo=int(args[i+1]); hi=int(args[i+3]); args=args[:i]
OUT,WAKE,P=args[0],args[1],args[2:]
N=225; BAR=45
F=[np.asarray(Image.open(p).convert("RGB"),np.float32) for p in P]
H,W=F[0].shape[:2]
plate0=np.median(np.stack([F[i] for i in (8,9,10,11)]),0)
STILL=[(220,1350,880,1800),(640,480,1000,900),(60,1100,300,1700)]
def gain(f): return float(np.median([np.median(plate0[y0:y1,x0:x1])/max(np.median(f[y0:y1,x0:x1]),1) for x0,y0,x1,y1 in STILL]))
F=[np.clip(f*gain(f),0,255) for f in F]
med16=np.median(np.stack(F),0)
def poly(pts,v=255):
    z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[np.array(pts,np.int32)],v); return z
def soft(m,s): return cv2.GaussianBlur(m.astype(np.float32),(0,0),s)

# ---------- plate polish (same as stage A)
def polish(a):
    a=a.copy()
    mm=Image.new("L",(W,H),0); ImageDraw.Draw(mm).ellipse((462,268,540,352),fill=255)
    mm=np.asarray(mm.filter(ImageFilter.GaussianBlur(7)),np.float32)/255
    dark=np.clip((95-a.mean(axis=2))/45,0,1); a*=(1-0.22*mm*dark)[...,None]
    gm=soft(poly([(505,400),(615,400),(628,790),(492,790)],1),9)[...,None]
    grey=a.mean(axis=2,keepdims=True); cool=(grey+(a-grey)*0.80)*np.array([0.985,1.0,1.03],np.float32); cool=(cool-128)*1.08+128
    return np.clip(a*(1-gm*0.7)+cool*gm*0.7,0,255)
plate=polish(plate0)
wake=np.asarray(Image.open(WAKE).convert("RGB").resize((W,H),Image.LANCZOS),np.float32); wake=polish(wake)

# ---------- arm layer: alpha of arm, bowl, passenger in the bowl, lips
ZA=np.maximum(poly([(20,200),(335,200),(335,700),(20,700)]),poly([(200,200),(548,200),(548,372),(430,430),(200,430)]))
def alpha(f):
    d=cv2.GaussianBlur(np.abs(f-plate0).max(axis=2),(0,0),2.0)
    m=((d>17)&(ZA>0)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m,8); keep=np.zeros_like(m)
    for k in range(1,n):
        if st[k,4]>=260: keep[lab==k]=1
    keep=cv2.dilate(cv2.morphologyEx(keep,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),np.ones((7,7),np.uint8))
    return soft(keep,2.2)
A=[alpha(f) for f in F]
BX=(0,180,640,720)                      # the action crop for flow
def crop(a): return a[BX[1]:BX[3],BX[0]:BX[2]]
L=[crop(plate0*(1-a[...,None])+f*a[...,None]) for f,a in zip(F,A)]     # layer on the plate, for flow
Lc=[crop(f) for f in F]; Ac=[crop(a) for a in A]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def gray(a): return cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2GRAY)
yy,xx=np.mgrid[0:BX[3]-BX[1],0:BX[2]-BX[0]].astype(np.float32)
flows={}
def flow(i,j):
    if (i,j) not in flows: flows[(i,j)]=dis.calc(gray(L[i]),gray(L[j]),None)
    return flows[(i,j)]
def warp(img,fl,t): return cv2.remap(img,xx-t*fl[...,0],yy-t*fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def layer(i,j,t):
    """colour and alpha of the arm layer between source frames i and j (0-based), t in 0..1"""
    if t<=0 or i==j: return Lc[i],Ac[i]
    if t>=1: return Lc[j],Ac[j]
    fa,fb=flow(i,j),flow(j,i)
    c=(1-t)*warp(Lc[i],fa,t)+t*warp(Lc[j],fb,1-t); a=(1-t)*warp(Ac[i],fa,t)+t*warp(Ac[j],fb,1-t)
    return c,a
def ss(x): x=min(max(x,0.0),1.0); return x*x*(3-2*x)
# source timeline: (c0, c1, i, j): between c0 and c1 go from source i to j; i==j is a held pose under other motion
SEG=[(0,5,0,1),(5,11,1,2),(11,15,3,3),(15,20,4,4),(20,45,4,5),(45,75,5,6),(75,105,6,7),(105,135,7,8),
     (135,150,8,9),(150,165,9,10),(165,180,10,11),(180,190,11,11),(190,200,12,12),(200,210,13,14),(210,218,14,15),(218,225,15,0)]
def arm(c):
    for c0,c1,i,j in SEG:
        if c0<=c<c1: return layer(i,j,(c-c0)/float(c1-c0) if i!=j else 0)
# ---------- sprites
def blob(d,zone,thr,k,minarea,close,dil=3):
    m=((cv2.GaussianBlur(d,(0,0),1.2)>thr)&(zone>0)).astype(np.uint8)
    m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((k,k),np.uint8)),cv2.MORPH_CLOSE,np.ones((close,close),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m,8); keep=np.zeros_like(m)
    for q in range(1,n):
        if st[q,4]>=minarea: keep[lab==q]=1
    return soft(cv2.dilate(keep,np.ones((dil,dil),np.uint8)),1.3)
TUBE=poly([(529,405),(590,405),(590,640),(575,690),(556,722),(556,778),(494,778),(494,722),(512,690),(529,640)],1)
TUBEs=soft(TUBE,1.5)
t07=blob(np.abs(F[6]-plate0).max(axis=2),TUBE,30,7,400,11)
t08=blob(np.abs(F[7]-plate0).max(axis=2),TUBE,30,7,400,11); t08[735:]=0
BOWL=poly([(200,200),(480,200),(480,400),(200,400)],1)
p04=blob(np.abs(F[3]-F[4]).max(axis=2),BOWL,26,5,600,13)
XX=np.mgrid[0:H,0:W][1].astype(np.float32); xx_full=XX-240; rim=(350-xx_full*(22/230.0))+4   # the rim under the lying figure
yy_full=np.mgrid[0:H,0:W][0].astype(np.float32)
p04*=np.clip((rim-yy_full)/3,0,1)*np.clip((xx_full+240-232)/3,0,1)
p13=blob(np.abs(F[12]-F[11]).max(axis=2),BOWL,26,5,600,13)
CR=poly([(660,865),(830,865),(830,1030),(660,1030)],1)
cr=blob(np.abs(F[0]-med16).max(axis=2),CR,24,5,500,13)
dsc=np.zeros((H,W),np.float32); cv2.circle(dsc,(683,900),37,1,-1); cr=np.maximum(cr,soft(dsc,1.3))
big=np.zeros((H,W),np.float32); cv2.circle(big,(668,787),66,1,-1); big=soft(big,1.2)
def shift(img,dx,dy):
    M=np.float32([[1,0,dx],[0,1,dy]]); return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def rot(img,cx,cy,deg):
    M=cv2.getRotationMatrix2D((cx,cy),deg,1.0); return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def over(base,col,a): return base*(1-a[...,None])+col*a[...,None]
# ---------- wake masks
hm=Image.new("L",(W,H),0); ImageDraw.Draw(hm).ellipse((440,95,790,440),fill=255)
HEAD=np.asarray(hm.filter(ImageFilter.GaussianBlur(26)),np.float32)/255
cm=Image.new("L",(W,H),0); ImageDraw.Draw(cm).ellipse((330,430,810,1110),fill=255); ImageDraw.Draw(cm).rectangle((596,640,860,1080),fill=0)
CHEST=np.asarray(cm.filter(ImageFilter.GaussianBlur(22)),np.float32)/255
def env(c,up0,up1,dn0,dn1): return ss((c-up0)/float(up1-up0))*(1-ss((c-dn0)/float(dn1-dn0)))
# ---------- look (stage A): zone map, crop, sharpen, grain, title
t=Image.new("L",(W,H),int(255*0.10)); d=ImageDraw.Draw(t)
d.polygon([(60,560),(330,470),(760,470),(1030,560),(1060,1920),(20,1920)],fill=int(255*0.35)); d.ellipse((440,95,790,440),fill=int(255*0.40))
d.polygon([(40,230),(330,230),(330,1010),(240,1010),(40,640)],fill=int(255*0.65)); d.ellipse((330,640,810,1110),fill=int(255*0.65))
d.polygon([(495,395),(625,395),(640,800),(480,800)],fill=int(255*0.60))
T=np.asarray(t.filter(ImageFilter.GaussianBlur(24)),np.float32)/255
rng=np.random.default_rng(7); G=cv2.GaussianBlur(rng.normal(0,1,(1920,1080)).astype(np.float32)*18,(0,0),0.7)
c1=ImageFont.truetype("Cinzel.ttf",40); c2=ImageFont.truetype("Cinzel.ttf",86); c3=ImageFont.truetype("Cinzel.ttf",22)
for f in (c1,c2,c3):
    try: f.set_variation_by_name("Bold")
    except Exception: pass
TI=Image.new("RGBA",(1080,1920),(0,0,0,0)); dd=ImageDraw.Draw(TI)
for s,f,y,col in (("SELF-MADE",c1,58,(214,178,104)),("MAN",c2,96,(214,178,104)),("PROMPTANATOMY.APP",c3,196,(190,165,120))):
    dd.text((72,y+2),s,font=f,fill=(20,14,8,255)); dd.text((70,y),s,font=f,fill=col+(255,))
def cam(a,y0,interp=cv2.INTER_LANCZOS4):
    M=np.float32([[1.5,0,-90*1.5],[0,1.5,-y0*1.5]]); return cv2.warpAffine(a,M,(1080,1920),flags=interp,borderMode=cv2.BORDER_REFLECT)
def look(comp,sharp_a,y0):
    im=Image.fromarray(np.clip(cam(comp,y0),0,255).astype(np.uint8))
    lo_=np.asarray(im.filter(ImageFilter.UnsharpMask(1.0,60,2)),np.float32); hi_=np.asarray(im.filter(ImageFilter.UnsharpMask(1.6,170,2)),np.float32)
    tt=np.maximum(cam(T,y0,cv2.INTER_LINEAR),0.70*cam(sharp_a,y0,cv2.INTER_LINEAR))[...,None]
    o=Image.fromarray((lo_*(1-tt)+hi_*tt+G[...,None]*(0.30+0.15*tt)).clip(0,255).astype(np.uint8)).convert("RGBA")
    return Image.alpha_composite(o,TI).convert("RGB")

def frame(c):
    b=plate.copy(); sa=np.zeros((H,W),np.float32)
    # gears: the big one 3 turns back per loop
    b=over(b,rot(med16,668,787,-3*360.0*c/N),big)
    # he wakes (bar 4): the glow first, the eyes with it
    g=env(c,135,141,150,177); e=env(c,134,138,163,174)
    if g>0: b=over(b,wake,CHEST*g)
    if e>0: b=over(b,wake,HEAD*e)
    # the passenger in the glass
    if 30<=c<100:
        u=ss((c-30)/45.0) if c<75 else 1+0.45*ss((c-75)/25.0)            # 0..1 down to his own place, then on to the bend
        dx,dy=(-9*(1-u),-236*(1-u)) if u<=1 else (0,(u-1)*110)
        a=shift(t07,dx,dy)*TUBEs*(1-ss((c-93)/7.0)); b=over(b,shift(F[6],dx,dy),a); sa=np.maximum(sa,a)
    if 93<=c<128:
        u=ss((c-100)/26.0); dx,dy=-17*u,95*u
        a=shift(t08,dx,dy)*TUBEs*ss((c-93)/7.0); b=over(b,shift(F[7],dx,dy),a); sa=np.maximum(sa,a)
    if 30<=c<128:                                                         # the glass in front of him
        hl=np.clip(plate.mean(axis=2)-150,0,255)*0.55*TUBEs; b=np.clip(b+(hl*(sa>0.05))[...,None],0,255)
    # small gear + crank
    ang=22.0*np.sin(2*np.pi*c/BAR)      # rocks 22 degrees each way, once a bar: a full turn swept over the boiler and hid the passenger
    a=rot(cr,683,900,ang); b=over(b,rot(F[0],683,900,ang),a); sa=np.maximum(sa,a)
    # arm, bowl, lips
    col,al=arm(c); full_c=b.copy(); full_a=np.zeros((H,W),np.float32)
    full_a[BX[1]:BX[3],BX[0]:BX[2]]=al; full_c[BX[1]:BX[3],BX[0]:BX[2]]=col
    b=over(b,full_c,full_a); sa=np.maximum(sa,full_a)
    # the swallow: frame 04's lying figure slides along the rim into the mouth
    if 15<=c<24:
        u=((c-15)/8.0)**1.6; dx=265*u; dy=-0.096*dx
        a=shift(p04,dx,dy)*np.clip((486-xx_full-240)/5,0,1); b=over(b,shift(F[3],dx,dy),a); sa=np.maximum(sa,a)
    # the next one rises from behind the rim
    if 180<=c<190:
        dy=78*(1-ss((c-180)/10.0)); a=shift(p13,0,dy)*np.clip((349-yy_full)/2.5,0,1); b=over(b,shift(F[12],0,dy),a); sa=np.maximum(sa,a)
    y0=35*(1-np.cos(2*np.pi*c/N))
    return look(b,sa,y0)
if __name__=="__main__":
    import os; os.makedirs(OUT,exist_ok=True)
    for c in range(lo,hi):
        frame(c).save(OUT+"/f_%03d.png"%c,compress_level=1)
        if c%15==0: print("frame",c,flush=True)
