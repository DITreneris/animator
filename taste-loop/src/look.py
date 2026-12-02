"""SWEET TOOTH: the parts as functions (spoon, thread, lever, crystal), the title layer, the maker's plate, the finish.
Imported by the stills and the frames.  All coordinates are master pixels (1080 x 1920)."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
import sys; sys.path.insert(0,HERE)
import plate_title_lib as PT
os.chdir(ROOT)
A=dict(np.load('build/stageA.npz'))
PL=A['PL']; UNDER=A['UNDER']; H,W=PL.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
HINGE=A['HINGE']; BOWLC=A['BOWLC']; ARM_EYE=A['ARM_EYE']; PUL1=A['PUL1']; PUL2=A['PUL2']; LEV_RING=A['LEV_RING']
def soft(m,s): return cv2.GaussianBlur(m.astype(np.float32),(0,0),s)
def rect(x0,y0,x1,y1): m=np.zeros((H,W),np.float32); m[y0:y1,x0:x1]=1; return m
def over(b,c,a): return b*(1-a[...,None])+c*a[...,None]
def R(c,deg): return cv2.getRotationMatrix2D((float(c[0]),float(c[1])),deg,1.0)
def warp(im,M,inter=cv2.INTER_CUBIC): return cv2.warpAffine(im,M,(W,H),flags=inter,borderMode=cv2.BORDER_CONSTANT)
lum=lambda im: im@np.array([0.3,0.59,0.11],np.float32)
def tone(src,ref,m):
    ring=(cv2.dilate(m.astype(np.uint8),np.ones((41,41),np.uint8))-cv2.dilate(m.astype(np.uint8),np.ones((9,9),np.uint8)))>0
    a,b=src[ring],ref[ring]; return (src-a.mean(0))*(b.std(0)/(a.std(0)+1e-3))+b.mean(0)

# ---------------- the spoon: full (with the crystal) and empty
SPOON=A['SPOON']; CRYS=A['CRYS']
_bowl=np.zeros((H,W),np.uint8); cv2.ellipse(_bowl,(int(BOWLC[0]),int(BOWLC[1])+6),(64,26),-8,0,360,1,-1)
CRYS_OUT=CRYS*(1-_bowl)                                  # the part of the crystal above the bowl's rim
SP_FULL=PL.copy(); A_FULL=soft(SPOON,0.8)
_inp=cv2.inpaint(np.clip(PL,0,255).astype(np.uint8),cv2.dilate(CRYS.astype(np.uint8),np.ones((5,5),np.uint8)),7,cv2.INPAINT_TELEA).astype(np.float32)
# the empty bowl comes from edit C's empty spoon (same angle, same size, 32 px lower): its silver pixels, shifted up
_EC=cv2.cvtColor(cv2.imread('edits/curl_C_reg.png'),cv2.COLOR_BGR2RGB).astype(np.float32)
_CPOLY=[(572,1022),(583,1000),(623,988),(680,986),(707,985),(712,1000),(697,1017),(667,1035),(623,1040),(583,1032)]   # edit C's bowl, traced
_cb=np.zeros((H,W),np.uint8); cv2.fillPoly(_cb,[np.int32(_CPOLY)],1); _cbm=_cb.astype(np.float32)
_Ms=np.float32([[1,0,2],[0,1,-32]])
_cbS=warp(_EC,_Ms); _cbA=soft(warp(_cbm,_Ms,cv2.INTER_LINEAR),1.0)
SP_EMPTY=over(PL,_cbS,_cbA)
A_EMPTY=soft(np.maximum(SPOON*(1-cv2.dilate(CRYS.astype(np.uint8),np.ones((5,5),np.uint8))),_cbA),0.8)
def spoon(img,ang,full=True,front=None):
    """the spoon turned by ang degrees about its hinge (+ = the bowl goes down); front: alpha drawn over it (the bowl's rim)"""
    M=R(HINGE,ang); s=warp(SP_FULL if full else SP_EMPTY,M); a=warp(A_FULL if full else A_EMPTY,M,cv2.INTER_LINEAR)
    sh=soft(warp(SPOON,M,cv2.INTER_LINEAR),5); sh=np.roll(np.roll(sh,10,0),-4,1)*0.35   # its shadow on the wall
    img=img*(1-sh[...,None])
    if front is not None: a=a*(1-front)
    return over(img,s,a)
def spoon_bowl_at(ang):
    M=R(HINGE,ang); return M@np.array([BOWLC[0],BOWLC[1],1.0])

# ---------------- the plate's lever (it lifts when the tongue's weight leaves the plate) and the thread
LEV=((PL[...,0]>110)&(PL[...,0]-PL[...,2]>40)).astype(np.float32)*rect(214,1168,352,1226)
LEV=cv2.morphologyEx(LEV.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)).astype(np.float32)
LEV_PIV=np.array([340.,1208.])
_lev_inp=cv2.inpaint(np.clip(UNDER,0,255).astype(np.uint8),cv2.dilate(LEV.astype(np.uint8),np.ones((9,9),np.uint8)),7,cv2.INPAINT_TELEA).astype(np.float32)
def lever(img,ang):
    """ang > 0 lifts the ring end (degrees about the pivot under the tongue)"""
    if abs(ang)<0.05: return img,LEV_RING.copy()
    m=cv2.dilate(LEV.astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32)*(xx<LEV_PIV[0]-6)
    img=over(img,_lev_inp,soft(m,1.5))
    M=R(LEV_PIV,-ang); img=over(img,warp(PL,M),warp(soft(LEV,0.8),M,cv2.INTER_LINEAR))
    return img,M@np.array([LEV_RING[0],LEV_RING[1],1.0])
def _bez(p0,p1,p2,n=40):
    t=np.linspace(0,1,n)[:,None]; return (1-t)**2*p0+2*(1-t)*t*p1+t*t*p2
def thread(img,ring,slack):
    """the red cord: arm eye -> over the top pulley -> down past the lower pulley -> the lever's ring.
    slack in px: the last run bows out to the left as the ring rises (the cord has length to spare)"""
    r1=22.0; r2=20.0
    pts=[ARM_EYE,PUL1+[ 6,-r1+2]]
    a=np.linspace(-np.pi/2-0.25,-np.pi,8); pts+= [PUL1+[r1*np.cos(t),r1*np.sin(t)] for t in a]     # over the top pulley's left side
    seg=[PUL1+[-r1,0],PUL2+[-r2+1,-4]]
    p0=PUL2+[-r2+3,8]; p2=np.array(ring); mid=(p0+p2)/2+[-1.1*slack,0.15*slack]
    last=_bez(p0,mid,p2)
    path=np.vstack([np.array(pts),np.array(seg),last])
    lay=np.zeros((H,W),np.float32); hl=np.zeros((H,W),np.float32); dk=np.zeros((H,W),np.float32)
    P=np.int32(np.round(path*4))
    cv2.polylines(lay,[P],False,1.0,6,cv2.LINE_AA,shift=2)
    cv2.polylines(dk,[np.int32(np.round((path+[2,3])*4))],False,1.0,6,cv2.LINE_AA,shift=2)
    # the twist: short light ticks along the cord
    L=np.cumsum(np.r_[0,np.hypot(*np.diff(path,axis=0).T)])
    for s in np.arange(4,L[-1],7.0):
        i=np.searchsorted(L,s); i=min(max(i,1),len(path)-1); p=path[i]; d=path[i]-path[i-1]; d=d/(np.hypot(*d)+1e-6); n=np.array([-d[1],d[0]])
        q0=p+n*2.2-d*1.6; q1=p-n*2.2+d*1.6; cv2.line(hl,tuple(np.int32(q0*4)),tuple(np.int32(q1*4)),0.9,1,cv2.LINE_AA,shift=2)
    lay=soft(lay,0.6); hl=soft(hl,0.5)*lay; dk=soft(dk,2.0)*(1-lay)
    img=img*(1-0.35*dk[...,None])
    img=over(img,np.array([128,22,20],np.float32)+0*img,lay)
    return img+hl[...,None]*np.array([95,40,32],np.float32)

# ---------------- the sugar bowl (edit 4, only the bowl)
E4=A['E4']; BOWL_A=A['BOWL_A']; SHB=A['SHB']
E4T=tone(E4,PL,BOWL_A>0.5)*0.5+E4*0.5
def bowl(img): return over(img*(1-0.25*SHB[...,None]),E4T,BOWL_A)

# ---------------- title SWEET / TOOTH: one layer, the same pixels on every frame, on the dark wall right of the crown
TX,TY=823,500                  # between the hanging crown (to x 637) and the gilt column (from x ~1000)
def title_layer(k=1.0):
    ink=Image.new("L",(W,H),0); d=ImageDraw.Draw(ink)
    f1=PT.font(int(round(74*k)),"Black")
    def width(t,f,tr): return sum(d.textlength(ch,font=f)*(1+tr) for ch in t)-d.textlength(t[-1],font=f)*tr
    w1=width("SWEET",f1,0.06); w2=width("TOOTH",f1,0.06)
    PT.tracked(d,(TX-w1/2,TY),"SWEET",f1,255,0.06); PT.tracked(d,(TX-w2/2,TY+86*k),"TOOTH",f1,255,0.06)
    I=np.asarray(ink,np.float32)/255
    r=np.random.default_rng(21); low=cv2.GaussianBlur(r.uniform(0,1,(H,W)).astype(np.float32),(0,0),9); low=(low-low.min())/(low.max()-low.min())
    fine=cv2.GaussianBlur(r.uniform(0,1,(H,W)).astype(np.float32),(0,0),1.3); fine=(fine-fine.min())/(fine.max()-fine.min())
    edge=cv2.GaussianBlur(I,(0,0),1.6); a=np.clip(cv2.GaussianBlur(I,(0,0),0.5)*1.05-0.55*np.clip(fine-0.62,0,1)*(1.25-edge),0,1)
    sh=lambda dx,dy,s_: cv2.GaussianBlur(np.roll(np.roll(I,dy,0),dx,1),(0,0),s_)
    col=np.array([216,190,138],np.float32)[None,None,:]*(0.94+0.12*low[...,None])
    under=[(sh(3,3,1.3)*0.85,np.array([28,18,9],np.float32)),(sh(-1,-1,0.6)*0.55,np.array([240,224,184],np.float32))]
    ys,xs=np.where(I>0.1); blk=np.zeros((H,W),np.float32); blk[ys.min()-20:ys.max()+22,xs.min()-26:xs.max()+26]=1
    dark=cv2.GaussianBlur(blk,(0,0),30)[...,None]*0.36
    return a[...,None],col,under,dark,(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max()))
TA,TC,TU,TD,TBOX=title_layer()
# ---------------- maker's plate on the shelf front, under the tongue's tip
PBOX=(438,1395,642,1419)
rng=np.random.default_rng(7); GR=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32)*18,(0,0),0.7)
def finish(img):
    img=PT.maker_plate(img,box=PBOX,text="PROMPTANATOMY.APP")
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8)); o=np.asarray(im.filter(ImageFilter.UnsharpMask(1.0,60,2)),np.float32)
    o=o*(1-TD)
    for m,cc in TU: o=o*(1-m[...,None])+cc*m[...,None]
    o=o*(1-TA)+TC*TA+GR[...,None]*0.30
    return np.clip(o,0,255).astype(np.uint8)
