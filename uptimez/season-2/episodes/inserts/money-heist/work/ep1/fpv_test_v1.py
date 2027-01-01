"""Heist 1, the first-person stretch 6.1-15 s as a 540 motion test (mute). Clips: klipai/v2.mp4 (escape, 9:16), klipai/v1.mp4 (discovery, 16:9). bash fetch.sh; python3 fpv_test_v1.py OUT.mp4"""
import we_closed_board_v2 as B, we_closed_stills_v1 as A, cv2, numpy as np, math, subprocess, sys
from we_closed_stills_v1 import W,H,K,OUT
R=30; OUTF=sys.argv[1]; HERE="/home/claude/ag/heist/ep1/klipai/"
def clip(p):
    c=cv2.VideoCapture(HERE+p); L=[]
    while 1:
        ok,f=c.read()
        if not ok: return L
        L.append(f)
ESC,DIS=clip("v2.mp4"),clip("v1.mp4")
def at(L,t): return L[int(np.clip(round(t*24),0,len(L)-1))]
def layer(fn):
    """anything drawn by a helper that wants a background -> a see-through layer"""
    b=fn(np.zeros((H,W,3),np.float32)); w=fn(np.full((H,W,3),255,np.float32)); al=1-(w-b).mean(2)/255; return np.dstack([b,al])          # premultiplied
def put(im,L,dx,dy):
    M=np.float32([[1,0,dx],[0,1,dy]]); q=cv2.warpAffine(L,M,(W,H)); return im*(1-q[...,3:])+q[...,:3]
def smear(im,n):
    n=int(n)|1; return im if n<5 else cv2.blur(im.astype(np.float32),(n,1),borderType=cv2.BORDER_REFLECT)
def esc(t):                                                                      # the clip's own bare hands live in its bottom sixth: closer crop, top kept
    f=at(ESC,t); h=int(1280*.815); w=int(h*9/16); x=(720-w)//2; return cv2.resize(f[:h,x:x+w],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
# OPEN hangs on the clip's own left door: placed on the frame at 7.4 s, carried back by a feature fit
REF=7.4; o=cv2.SIFT_create(3000); rg=cv2.cvtColor(at(DIS,REF),6); mk=np.zeros_like(rg); mk[150:640,330:960]=255; kr,dr=o.detectAndCompute(rg,mk); TR={}
def track(i):
    if i not in TR:
        k,d=o.detectAndCompute(cv2.cvtColor(DIS[i],6),None); q=[m for m,n in cv2.BFMatcher().knnMatch(dr,d,k=2) if m.distance<.75*n.distance]
        M,inl=cv2.estimateAffinePartial2D(np.float32([kr[m.queryIdx].pt for m in q]),np.float32([k[m.trainIdx].pt for m in q]),ransacReprojThreshold=3) if len(q)>8 else (None,None); TR[i]=M if M is not None and inl.sum()>10 else None
    return TR[i]
def sgn():
    s=B.closed_sign(np.zeros((H,W,3),np.float32),540,960,3.0,"OPEN"); return s
def dis(t,sign):
    i=int(np.clip(round(t*24),0,239)); f=DIS[i].astype(np.float32); S=2.0
    x0=640-203; im=cv2.resize(f[:,x0:x0+405],(W,H),interpolation=cv2.INTER_CUBIC); 
    if t>4.2:
        M=track(i)
        if M is not None:
            z=H/720; p=M@np.array([sign[0],sign[1],1.]); s=math.hypot(M[0,0],M[1,0]); im=opensign(im,(p[0]-x0)*z,p[1]*z,s*z*sign[2])
    return im
def opensign(im,x,y,k):
    s,c=A.surf(); c.translate(x,y); c.scale(k,k); c.set_source_rgb(*A.INK); c.set_line_width(4); c.move_to(-60,-40); c.line_to(0,-95); c.line_to(60,-40); c.stroke(); A.rr(c,-105,-42,210,88,12); A.fs(c,(.80,.13,.14),7)
    c.select_font_face("Lilita One"); c.set_font_size(66); e=c.text_extents("OPEN"); c.move_to(-e.width/2-e.x_bearing,24); c.set_source_rgb(1,.97,.9); c.show_text("OPEN"); return A.over(im,s)
DOOR=A.street("r5.png",(385,1010,.95)).clip(0,255); _k=B.K
lob=cv2.imread(K+"lob.png"); f_=lob.shape[1]/540; x0,x1,y0,y1=230,778,712,1420
INS=np.clip(cv2.resize(lob[int(243*f_):int(693*f_),int(112*f_):int(462*f_)],(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32)*np.array([.72,1.10,1.38])+np.array([6,16,24.]),0,255)
def doors(p):
    im=DOOR.copy()
    if p>0:
        L=im[y0:y1,x0:505].copy(); Q=im[y0:y1,505:x1].copy(); a=int(275+(84-275)*p); b=int(273+(84-273)*p); im[y0:y1,x0:x1]=INS; sh=1-.18*p
        im[y0:y1,x0:x0+a]=cv2.resize(L,(a,y1-y0),interpolation=cv2.INTER_AREA)*sh; im[y0:y1,x1-b:x1]=cv2.resize(Q,(b,y1-y0),interpolation=cv2.INTER_AREA)*sh
        for x in (x0+a,x1-b): im[y0:y1,x-3:x+4]=(24,22,28)
    return B.near(im)
FL=layer(lambda i:B.arm(i,"fistL",-30,760,1.3)); FR=layer(lambda i:B.arm(i,"fistR",700,760,1.3)); PK=layer(lambda i:A.pick(i,int((516-155)*W/700),int((1128-430)*W/700)))
CLUB=B.club_far(); DAD=cv2.imread(OUT+"b06.png").astype(np.float32)
def ease(u): u=min(max(u,0),1); return u*u*(3-2*u)
def runarms(im,t,step=.30,k=1.):
    ph=math.pi*t/step; l=.5+.5*math.sin(ph); r=1-l; return put(put(im,FL,0,330+(1-l)*560),FR,0,330+(1-r)*560)
def frame(n):
    t=n/R
    if t<.18: return smear(DAD,20+t/.18*520)
    if t<.36: return smear(esc(.35),560*(1-(t-.18)/.18))
    if t<2.9:                                                                    # the escape, clip 0.35-5.4 s
        return runarms(esc(.35+(t-.36)/2.54*5.05),t)
    if t<3.06: return smear(esc(5.4),40+(t-2.9)/.16*520)
    if t<4.0:                                                                    # the look back: the club, already shut, going away with the steps
        u=t-3.06; z=1.10-.10*u/.94; b=abs(math.sin(math.pi*u/.34))*16; M=np.float32([[z,0,540*(1-z)],[0,z,800*(1-z)-b]]); im=cv2.warpAffine(CLUBS(u),M,(W,H),borderMode=cv2.BORDER_REFLECT)
        return smear(im,520*(1-u/.14)) if u<.14 else im
    if t<4.14: return smear(CLUBS(.94),30+(t-4.0)/.14*520)
    if t<7.0:                                                                    # the discovery: clip 0.55-7.5 s, a run that slows to a walk
        u=(t-4.14)/2.86; c=.55+6.95*(1-(1-u)**1.35); im=dis(c,SG); im=smear(im,520*(1-(t-4.14)/.14)) if t<4.28 else im
        k=1-ease((u-.30)/.30); return im if k<=0 else put(put(im,FL,0,330+(1-(.5+.5*math.sin(math.pi*t/.32)))*560+900*(1-k)),FR,0,330+(.5+.5*math.sin(math.pi*t/.32))*560+900*(1-k))
    u=t-7.0; p=ease((u-1.0)/.34); im=doors(p); a=ease(u/.62); dx=620*(1-a)+46; dy=420*(1-a)+34
    if u>1.0: dx+=26*ease((u-1.0)/.12); dy+=0
    if u>1.75: dy+=150*ease((u-1.75)/.55); dx+=40*ease((u-1.75)/.55)
    return put(im,PK,dx,dy)
_c0=cv2.resize(cv2.imread(K+"r2.png"),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); _s,_c=A.surf(); _c.arc(540,640,82,0,7); A.fs(_c,(.13,.05,.06),8); _c.save(); _c.translate(540,640); _c.scale(2.75,2.75); A.lion(_c); _c.restore(); _c0=A.over(_c0,_s)
def CLUBS(u): return B.closed_sign(_c0,540,1010,1.5,a=.34*math.exp(-2.2*u)*math.cos(2*math.pi*u/.55))                                       # just hung: it still swings
SG=(571,366,.47)
if __name__=="__main__":
    N=int(9.6*R); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r",str(R),"-i","-","-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart",OUTF],stdin=subprocess.PIPE)
    for n in range(N): p.stdin.write(cv2.resize(np.clip(frame(n),0,255).astype(np.uint8),(540,960),interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close(); p.wait(); print(N)
