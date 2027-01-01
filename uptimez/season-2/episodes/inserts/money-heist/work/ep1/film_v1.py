"""Heist 1 "We're Closed", whole draft. bash fetch.sh; python3 voices.py; python3 film_v1.py OUT.mp4   (540; "1080" as 2nd argument for full size)"""
import sys; _o=sys.argv[1]; FULL=len(sys.argv)>2; sys.argv=["x","/dev/null"]
import fpv_test_v2 as F, we_closed_board_v2 as B, we_closed_stills_v1 as A, cv2, numpy as np, math, subprocess, soundfile as sf
from we_closed_stills_v1 import W,H,K
R=30; FP=6.5; N=int((FP+9.3)*R)
HC=F.clip("v4_ranka.mp4"); eo=lambda u:1-(1-min(max(u,0),1))**3; ease=F.ease
def back(u): u=min(max(u,0),1); return 1-(1-u)**3
# ---- the hand clip: lock 222-405 x 158-540 of 1280x720
def hc(i,x0,y0,s=.72,nolock=False):
    k=A.key(HC[int(np.clip(i,0,239))]); 
    if nolock: k[:,:414,3]=0
    k[...,:3]*=k[...,3:]/255; k[...,3]/=255; q=cv2.warpAffine(k,np.float32([[s,0,x0],[0,s,y0]]),(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); return q
def lay(im,q): return im*(1-q[...,3:])+q[...,:3]
LX,LY=242,1022; D0=lay(A.door(),hc(236,LX,LY)); DB=A.door()
def leaves(im,p):
    w=int(540*(1-p)); 
    if w<8: return im
    im=im.copy(); d=1-.42*p; im[:,:w]=cv2.resize(D0[:,:540],(w,H),interpolation=cv2.INTER_AREA)*d; im[:,W-w:]=cv2.resize(D0[:,540:],(w,H),interpolation=cv2.INTER_AREA)*d; e=max(3,int(12*min(1,p*4))); im[:,w-e:w]=(18,14,20); im[:,W-w:W-w+e]=(18,14,20); return im
# ---- Dad: the clip, the crown carried from frame 84 by a smoothed fit
f0,f1=110,194; r=cv2.imread(K+"c/084.png"); o=cv2.SIFT_create(4000); mr=np.zeros((720,1280),np.uint8); mr[:300,450:830]=255; kr,dr=o.detectAndCompute(cv2.cvtColor(r,6),mr); P=[]
for f in range(f0,f1+1):
    a=cv2.cvtColor(cv2.imread(K+"c/%03d.png"%f),6); m=np.zeros_like(a); m[:446]=255; k,d=o.detectAndCompute(a,m); q=[x for x,y in cv2.BFMatcher().knnMatch(dr,d,k=2) if x.distance<.75*y.distance]
    M,_=cv2.estimateAffinePartial2D(np.float32([kr[x.queryIdx].pt for x in q]),np.float32([k[x.trainIdx].pt for x in q]),ransacReprojThreshold=4); c=M@np.array([646,150,1.]); P.append([M[0,0],M[1,0],c[0],c[1]])
P=np.array(P); pad=8; g=np.exp(-.5*(np.arange(-pad,pad+1)/2.6)**2); g/=g.sum(); PS=np.stack([np.convolve(np.pad(np.array([np.median(np.pad(P[:,j],2,'edge')[i:i+5]) for i in range(len(P))]),pad,'edge'),g,'valid') for j in range(4)],1); print("crown fit, px moved by smoothing: max %.1f"%np.abs(PS[:,2:]-P[:,2:]).max())
def mat(f): a,b,x,y=PS[int(f)-f0]; M=np.array([[a,-b,0],[b,a,0.]]); M[:,2]=np.array([x,y])-M[:,:2]@np.array([646,150.]); return M
RK=A.key(r)
def dad(f,mouth=0):
    f=int(np.clip(f,f0,f1)); Z=170; a=A.key(cv2.imread(K+"c/%03d.png"%f)); M=mat(f); M2=M.copy(); M2[1,2]+=Z; full=np.zeros((720+Z,1280,4),np.float32); full[Z:]=a; j=Z+7; top=cv2.warpAffine(RK,M2,(1280,720+Z),flags=cv2.INTER_CUBIC).clip(0,255); full[:j,380:1000]=top[:j,380:1000]
    if mouth>0:
        x,y=M2@np.array([646,280,1.]); s=math.hypot(M[0,0],M[1,0]); sk=np.median(full[int(y+14*s):int(y+22*s),int(x-20):int(x+20),:3].reshape(-1,3),0); b=full[...,:3].copy()
        cv2.ellipse(b,(int(x*8),int(y*8)),(int(46*s*8),int(11*s*8)),0,0,360,sk.tolist(),-1,cv2.LINE_AA,3); cv2.ellipse(b,(int(x*8),int((y+1)*8)),(int(17*s*8),int((3+13*mouth)*s*8)),0,0,360,(28,26,52),-1,cv2.LINE_AA,3); cv2.ellipse(b,(int(x*8),int((y+1)*8)),(int(17*s*8),int((3+13*mouth)*s*8)),0,0,360,(20,22,34),int(5*s),cv2.LINE_AA,3); full[...,:3]=b
    return full,Z,M
BT=A.booth()
def room(f,sc,mouth=0):
    d,Z,M=dad(f,mouth); cx=(M@np.array([646,150,1.]))[0]; d[...,:3]*=d[...,3:]/255; d[...,3]/=255; q=cv2.warpAffine(d,np.float32([[sc,0,540-cx*sc],[0,sc,1290-(720+Z)*sc]]),(W,H),flags=cv2.INTER_CUBIC).clip(0,255); q[...,3]=q[...,3].clip(0,1); return A.table(lay(BT,q),1290)
AL={n:F.layer(lambda i,n=n,x=x,y=y:B.arm(i,n,x,y,1.3)) for n,x,y in (("openL",-24,1340),("openR",716,1300),("gripL",-60,1400))}
def fr(t):
    if t<1.15: return lay(DB,hc(31+t*24,LX,LY))
    if t<1.55: return lay(DB,hc(172+(t-1.15)/.40*46,LX,LY))
    if t<FP:
        f=112+(t-1.55)*24
        if t>3.13: f=150+(t-3.13)/1.92*31
        if t>5.05: f=181+min((t-5.05)*24,12)
        m=0
        if 5.80<t<6.22: m=math.sin(math.pi*(t-5.80)/.42)**.6
        im=room(f,.92+.33*ease((t-1.6)/1.0),m)
        if t<2.05: im=leaves(im,eo((t-1.55)/.50)**1.3)
        if t>3.18:                                                               # the pick jumps out of the hand and lands on Dad's table
            u=min((t-3.18)/.44,1); x=300+80*u; y=1470*(1-u)+1300*u-900*u*(1-u); b=0 if t<3.62 else 16*abs(math.sin((t-3.62)*22))*math.exp(-(t-3.62)*11); im=B.tool(im,x,y-b,.06+(1-u)*7.5)
        if t>3.15: im=F.put(im,AL["openR"],0,620*(1-back((t-3.15)/.20)))
        if t>3.18: im=F.put(im,AL["gripL"],0,520*(1-back((t-3.18)/.16))) if t<3.36 else F.put(im,AL["openL"],0,90*(1-eo((t-3.36)/.14)))
        if 3.75<=t<5.02: im=A.bub(im,"...Are you open?",(196,628),(270,748))
        if 5.72<=t: im=A.bub(im,"No.",(24,318),(174,346))
        return im
    u=t-FP
    if u<.18: return F.smear(LASTDAD(),20+u/.18*520)
    if u<7.0: return F.frame(int(round(u*R)))
    u-=7.0; im=F.doors(ease((u-1.02)/.34)); i=218-(218-184)*eo(u/.80); return lay(im,hc(i,283,757,nolock=True))
_L=[None]
def LASTDAD():
    if _L[0] is None: _L[0]=fr(FP-.001)
    return _L[0]
# ---- sound: all made here except the two voices
S=48000; rng=np.random.default_rng(7); mix=np.zeros(int(N/R*S)+S)
def add(t,a,g=1.): i=int(t*S); a=a[:len(mix)-i]; mix[i:i+len(a)]+=a*g
def tt(d): return np.arange(int(d*S))/S
import scipy.signal as sg
def bp(x,a,b): return sg.sosfilt(sg.butter(2,[a,b],'band',fs=S,output='sos'),x)
def click(f=2600,d=.05): t=tt(d); return (np.sin(2*np.pi*f*t)*.5+np.sin(2*np.pi*f*1.53*t)*.3+rng.normal(size=len(t))*.35)*np.exp(-t*140)
def clack(): t=tt(.16); return (np.sin(2*np.pi*420*t)*.7+np.sin(2*np.pi*1180*t)*.4)*np.exp(-t*45)+np.pad(click(1700),(0,len(t)-int(.05*S)))
def whoosh(d,a=300,b=2400): t=tt(d); n=rng.normal(size=len(t)); return bp(n,a,b)*np.sin(np.pi*t/d)**2*1.6
def creak(d): t=tt(d); f=170+90*t/d; s=sg.sawtooth(2*np.pi*np.cumsum(f)/S); return bp(s*(.5+.5*np.sin(2*np.pi*23*t))**2,350,2600)*np.sin(np.pi*t/d)*.8
def ring(fs,d,k): t=tt(d); return sum(np.sin(2*np.pi*f*t)*g for f,g in fs)*np.exp(-t*k)
def step(g=1.): t=tt(.13); return (np.sin(2*np.pi*(95-160*t)*t)*np.exp(-t*38)+bp(rng.normal(size=len(t)),900,3800)*np.exp(-t*70)*.55)*g
def tone(d,a,b): return bp(rng.normal(size=int(d*S)),a,b)
add(0,tone(6.6,60,260),.012); add(6.5,tone(N/R-6.5,120,700),.013)
for t_,g in ((.28,.30),(.46,.24),(.62,.32),(.80,.24)): add(t_,click(2300+900*rng.random()),g)
add(1.02,clack(),.50); add(1.17,whoosh(.3),.10); add(1.55,creak(.48),.16); add(1.98,step(),.35)
add(2.55,whoosh(.4,200,1500),.12); add(3.02,click(1500),.16); add(3.15,whoosh(.2),.22); add(3.62,ring(((3150,.6),(4720,.4),(6900,.2)),.5,16),.26); add(3.74,ring(((3300,.5),(5010,.3)),.3,24),.10)
add(5.18,clack(),.30); add(5.42,clack(),.55); v,_=sf.read("voices/thief_open_95.wav"); add(3.76,v); v,_=sf.read("voices/dad_no.wav"); add(5.72,v)
add(FP,whoosh(.42,250,3000),.55); t_=FP+.42
while t_<FP+2.85: add(t_,step(),.55); t_+=.255
add(FP+2.86,whoosh(.34,250,3000),.45)
for t_ in (3.16,3.44,3.72): add(FP+t_,creak(.16),.13)
add(FP+3.96,whoosh(.34,250,3000),.45); t_=FP+4.28; dt=.27
while t_<FP+6.95: add(t_,step(),.46); t_+=dt; dt*=1.09
add(FP+7.1,whoosh(.4,400,1800),.08); add(FP+7.98,ring(((1318.5,.6),(1975.5,.35),(2637,.15)),1.3,4.2),.30); add(FP+8.02,whoosh(.5,150,900),.42); add(FP+8.36,step(),.25)
if __name__=="__main__":
    m=mix[:int(N/R*S)]; m=np.tanh(m*1.5)/1.5; sf.write("/dev/shm/k/mix.wav",m,S); sz=(1080,1920) if FULL else (540,960)
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%sz,"-r",str(R),"-i","-","-i","/dev/shm/k/mix.wav","-af","loudnorm=I=-15:TP=-1.5:LRA=11","-ar","48000","-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",_o],stdin=subprocess.PIPE)
    for n in range(N):
        im=np.clip(fr(n/R),0,255).astype(np.uint8); p.stdin.write((im if FULL else cv2.resize(im,sz,interpolation=cv2.INTER_AREA)).tobytes())
    p.stdin.close(); p.wait(); print(N,N/R)
