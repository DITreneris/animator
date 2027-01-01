"""The run of We're Closed in motion with sound. bash fetch.sh; python3 track_door.py (once); python3 run_film.py OUT.mp4 [voice.wav]"""
import sys,json,subprocess,os,math,cv2,numpy as np,soundfile as sf,scipy.signal as sg
import run_board_v2 as V, run_board_v1 as R1, board_v5 as Y, neon_uptimez as NU, we_closed_stills_v1 as A
from board_v3 import put,bub,face,sweat
from we_closed_stills_v1 import W,H,OUT,surf,over
FPS=30; TR={int(k):np.array(v) for k,v in json.load(open(OUT+"klipai/v1_namas.json")).items()}; CL={}
def frames(v):
    if v not in CL:
        c=cv2.VideoCapture(OUT+"klipai/v%d.mp4"%v); L=[]
        while 1:
            ok,a=c.read()
            if not ok: break
            L.append(a)
        CL[v]=L
    return CL[v]
def fpv(v,i,z=1.): a=frames(v)[int(i)]; h,w=a.shape[:2]; ch=h/z; cw=ch*9/16; x=w/2-cw/2; y=(h-ch)/2; s=H/ch; return cv2.warpAffine(a,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32),x,y,s
def home(i,neon,z=1.):
    """the UptimeZ street, Tomas's neon standing on the awning, carried by the track"""
    im,x,y,s=fpv(1,i,z); M=TR[int(i)]; k=math.hypot(M[0,0],M[1,0]); p=M@np.array([635,332,1.]); X,Y_=(p[0]-x)*s,(p[1]-y)*s; q=118*k*s/858
    if neon is None or Y_<40: return im
    e=cv2.copyMakeBorder(np.clip(im,0,255).astype(np.uint8),400,400,0,0,cv2.BORDER_REPLICATE); d=int(round(540-X)); e=cv2.warpAffine(e,np.float32([[1,0,d],[0,1,0]]),(W,H+800),borderMode=cv2.BORDER_REPLICATE); g=NU.N.draw(np.ascontiguousarray(e),neon,q,int(Y_)+400); dl=g.astype(np.float32)-e.astype(np.float32); dl=cv2.warpAffine(dl,np.float32([[1,0,-d],[0,1,0]]),(W,H+800)); return im+dl[400:400+H]
def shard(im,x,y,u,n,seed,sp=330):
    """glass in flight, u seconds after the hit"""
    if u<0: return im
    s,c=surf(); r=np.random.default_rng(seed)
    for _ in range(n):
        a=r.random()*2*np.pi; v=sp*(1.4+2.6*r.random()); px,py=x+v*np.cos(a)*u*1.5,y+v*np.sin(a)*u*1.5-60*u+1500*u*u; q=14+r.random()*34; t=r.random()*6+u*(r.random()-.5)*26
        for j in range(3): w=t+j*2.1+.3; (c.move_to if j==0 else c.line_to)(px+q*np.cos(w),py+q*(.7 if j else 1.2)*np.sin(w))
        c.close_path(); A.fs(c,(.74,.90,.97),5)
    return over(im,s)
def zoom(im,z,cx=540,cy=960): return cv2.warpAffine(im.astype(np.float32),np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def seq(L,f):
    for n,d in L:
        if f<d: return n
        f-=d
    return L[-1][0]
def shake(im,f,a): r=np.random.default_rng(f+99); return cv2.warpAffine(im.astype(np.float32),np.float32([[1,0,a*(r.random()*2-1)],[0,1,a*(r.random()*2-1)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def bullet(im,f,f0,y,sl=0):
    """a streak that crosses the picture in three frames"""
    k=f-f0
    return Y.streak(im,y+sl*k,-300+520*k,120+520*k) if 0<=k<3 else im
def s1(f): im=R1.street(200+52*f,(1,) if f>=2 else ()); n=seq([(1,3),(28,3),(25,9)],f); x=1*760-(200+52*f)+120+195; im=R1.fil(im,n,470+6*f); im=shard(im,x,575,(f-2)/30,24,3); return shake(V.tilt(im,-8-.4*f),f,14 if 2<=f<5 else 4)
def s2(f): b,*_=fpv(3,4+2.2*f); im=V.red(b,1-.07*f); u=f/9; lift=210*math.sin(math.pi*min(1,.12+.8*u)); im=V.fig(im,25 if f<1 else 23,520+10*f,1570-lift,3.0); im=bullet(im,f,1,1650); im=Y.star(im,560,1650,95-8*(f-2),seed=f) if 2<=f<5 else im; return shake(V.tilt(im,10),f,12 if 2<=f<5 else 4)
def s3(f): b,*_=fpv(3,26+2.6*f); b=np.roll(b,0,0); im=bullet(bullet(b,f,1,740,-10),f,5,1120,16); return V.tilt(cv2.warpAffine(im,np.float32([[1,0,0],[0,1,26*abs(math.sin(f*.75))-13]]),(W,H),borderMode=cv2.BORDER_REPLICATE),-12+f*.5)
def s4(f): b,*_=fpv(3,70+1.2*f); n=seq([(35,2),(36,2),(37,3),(38,2),(44,3)],f); im=V.fig(b,n,390+13*f,1600,3.0); im=shard(im,860,620,(f-1)/30,20,6,260); return V.tilt(im,9)
def s5(f): b,*_=fpv(3,84+.4*f); im=V.far(b); k=1.06*(1+.012*(f//1%2)); im=put(im,face(3),k,-88-(k-1.06)*560,760-(k-1.06)*300); im=sweat(sweat(im,820+9*f,980-7*f,1.3),170-8*f,1090-5*f,1.1); return shake(V.tilt(zoom(im,1+.014*f,540,1150),-10),f,16)
def s6(f): b,*_=fpv(3,140+2*f); n=seq([(50,3),(47,3),(5,2),(8,9)],f); im=V.fig(b,n,430+24*f,1610,2.9); im=bullet(im,f,0,700); im=shard(im,900,560,(f-1)/30,22,8,260); return shake(V.tilt(im,7),f,10 if f<4 else 4)
def s7(f): i=38+f*2.0; return V.tilt(home(i,None if f<4 else (f-4)*2.4,1.22),-5*(1-min(1,f/11))+0)
def s8(f):
    im=home(76+f*.7,60 if f not in (3,) else 0,1.); im=cv2.warpAffine(im,np.float32([[1.3,0,-120],[0,1.3,-560]]),(W,H),borderMode=cv2.BORDER_REPLICATE); im=cv2.GaussianBlur(im,(0,0),4); n=0 if f<3 else 1; j=-26*math.sin(math.pi*min(1,max(0,(f-3)/5))) if f>=3 else 0; return zoom(put(im,face(n),1.09,-105,800+j),1+.006*f,540,1000)
def s9(f): im=home(88+f*1.3,60); n=seq([(31,3),(64,3),(32,3),(64,3),(31,9)],f); k=2.7-.045*f; im=V.fig(im,n,290+15*f,1720-9*f,k); return bub(im,"Basta!",(30,390),(int(415+14*f)//2,1090//2)) if f>=1 else im
def s10(f): i=min(160,124+f*2.6); im=home(i,60); return cv2.warpAffine(im,np.float32([[1,0,0],[0,1,22*abs(math.sin(f*.75))-11]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def rush(im,k,cx=540,cy=960):
    """speed: the picture smeared out from the point he runs to"""
    o=im.astype(np.float32).copy()
    for j in range(1,11): o+=zoom(im,1+k*j/10,cx,cy)
    return o/11
def run_cam(im,t,tl=0.):
    """his own eyes while he runs: up and down on every step, a roll and a sway on every second one"""
    a=2*np.pi*t*2.9; y=-46*abs(math.sin(a))+23; x=24*math.sin(a); r=tl+2.6*math.sin(a+.5); z=1.05+abs(math.sin(math.radians(r)))*1.35; M=cv2.getRotationMatrix2D((540,960),r,z); M[0,2]+=x; M[1,2]+=y; return cv2.warpAffine(im.astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def past(im,f,f0,x,y,vx=540,vy=900):
    """a bullet from behind our head to the far wall in four frames, then its spark there"""
    k=f-f0
    if not 0<=k<6: return im
    q=lambda u:(x+(vx-x)*u,y+(vy-y)*u); s,c=surf()
    if k<4:
        a,b=(0,.34,.62,.80)[k],(.42,.70,.88,.97)[k]; (x0,y0),(x1,y1)=q(a),q(b); w0,w1=26*(1-a)+3,26*(1-b)+2; d=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/d,(x1-x0)/d
        c.move_to(x0,y0); c.line_to(x1+nx*w1,y1+ny*w1); c.line_to(x1-nx*w1,y1-ny*w1); c.close_path(); A.fs(c,(1,.86,.40),5 if k<2 else 3); return over(im,s)
    return Y.star(im,*q(1.),58-18*(k-4),seed=k)
def f1(f): b,*_=fpv(3,4+3.8*f); b=rush(V.red(b,max(0,.45-.06*f)),.045,540,1000); b=past(b,f,1,1080,1500,640,800); b=past(b,f,8,-40,1250,430,860); b=past(b,f,12,1000,300,600,840); return run_cam(b,f/30,-9)
def f2(f): b,*_=fpv(3,88+3.6*f); b=rush(b,.045,540,1000); b=shard(b,880,560,(f-2)/30,26,12,300); b=past(b,f,1,1120,700,820,560); b=past(b,f,6,200,1700,560,900); return run_cam(b,f/30+.09,8)
def f3(f):
    i=26+f*1.75; n=None if i<44 else (i-44)*1.9; b=home(i,n) if int(i) in TR else fpv(1,i)[0]; return run_cam(rush(b,.04 if f<11 else .014,540,900),f/30,-10*(1-min(1,f/14)))
def f4(f): b=home(min(170,98+f*3.9),60); return run_cam(rush(b,.018+.0008*f,540,900),f/30+.04,0)
ST=[None]
def s11(f):
    if ST[0] is None: ST[0]=NU.u(A.street("r5.png",(385,1010,1.5)))
    k=NU.N.R.level; z=.12 if f in (9,10,12) else None
    if z: NU.N.R.level=lambda i,t,B,b:z if i==6 else k(i,t,B,b)
    im=NU.N.draw(ST[0],60,.86,452).astype(np.float32); NU.N.R.level=k; n=seq([(28,3),(22,3),(31,3),(64,3),(32,9)],f); return V.fig(im,n,-120+34*f,1690,2.6)
CUT=[(s1,8),(s2,8),(f1,18),(s4,12),(s5,11),(f2,14),(s6,10),(f3,21),(s8,11),(s9,14),(f4,19),(s11,16)]; N=sum(d for _,d in CUT); T0=[sum(d for _,d in CUT[:i])/FPS for i in range(len(CUT)+1)]
# ---------------- sound
S=48000; rng=np.random.default_rng(4); mix=np.zeros(int(N/FPS*S)+3*S); tt=lambda d:np.arange(int(d*S))/S
def bp(x,a,b): return sg.sosfilt(sg.butter(2,[a,b],'band',fs=S,output='sos'),x)
def add(t,a,g=1.): i=int(t*S); a=a[:max(0,len(mix)-i)]; mix[i:i+len(a)]+=a*g
def gun(p=1.,far=0):
    """the shot out of Tomas's Dad clip, another pitch every time; far: farther behind him"""
    a,_=sf.read("/dev/shm/k/dad.wav"); a=a[int(.592*S):int(1.0*S)]; a=np.interp(np.arange(0,len(a)-1,p),np.arange(len(a)),a); a=a/np.abs(a).max(); a=np.r_[a,np.zeros(int(.35*S))]; e=np.zeros_like(a)
    for d,g in ((.085,.30),(.15,.18),(.24,.10)): k=int(d*S); e[k:]+=a[:-k]*g
    a=a+bp(e,150,1800); return bp(a,90,900)*.9 if far else a
def tick(): t=tt(.07); return (np.sin(2*np.pi*3400*t)*.5+np.sin(2*np.pi*5230*t)*.4+rng.normal(size=len(t))*.5)*np.exp(-t*110)       # the bullet's tick on stone
def ric(a=3600,b=1100,d=.42): t=tt(d); f=b+(a-b)*np.exp(-t*5.5); f*=1+.02*np.sin(2*np.pi*38*t); return (np.sin(2*np.pi*np.cumsum(f)/S)+.35*np.sin(4.02*np.pi*np.cumsum(f)/S))*np.exp(-t*8)*np.minimum(1,t/.004)
def zip_(d=.13): t=tt(d); x=rng.normal(size=len(t)); return (bp(x,2500,9000))*np.exp(-((t-d*.4)/(d*.16))**2)*1.6
def glass(big=1.):
    t=tt(1.1); x=bp(rng.normal(size=len(t)),2200,14000)*np.exp(-t*24)*1.3*big+np.sin(2*np.pi*170*t)*np.exp(-t*40)*.6*big
    for _ in range(46): d=abs(rng.normal())*.26; k=int(d*S); q=tt(.35); f=2300+7600*rng.random(); g=(np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.51*q))*np.exp(-q*(16+30*rng.random()))*(.10+.18*rng.random())*np.exp(-d*2.2); m=min(len(g),len(x)-k); x[k:k+m]+=g[:m]
    return x
def step(g=1.): t=tt(.12); return (np.sin(2*np.pi*(105-190*t)*t)*np.exp(-t*40)+bp(rng.normal(size=len(t)),1200,5000)*np.exp(-t*80)*.6)*g
def whoosh(d): t=tt(d); return bp(rng.normal(size=len(t)),300,2600)*np.sin(np.pi*t/d)**2*1.6
def sound(voice=None):
    subprocess.run(["ffmpeg","-v","error","-y","-i",OUT+"klipai/v11_dad_casino.mp4","-vn","-ac","1","-ar","48000","/dev/shm/k/dad.wav"],check=True); at=lambda i,f:T0[i]+f/FPS
    add(at(0,0),gun(1.),.80); add(at(0,2),glass(),.42); add(at(1,0),gun(.93),.80); add(at(1,2),tick(),.60); add(at(1,2.4),ric(),.22)
    for f,p,g in ((0,1.08,.75),(7,.97,.75),(11,1.03,.6)): add(at(2,f),gun(p),g); add(at(2,f+.8),zip_(),.75); add(at(2,f+4.6),tick(),.5)
    add(at(2,12),ric(4200,1500,.35),.17); add(at(3,0),glass(.8),.36); add(at(3,2),whoosh(.3),.35); add(at(3,6),step(1.4),.5); add(at(4,1),gun(1.03,1),.45)
    add(at(5,0),gun(1.05),.72); add(at(5,1),zip_(),.7); add(at(5,2),glass(.9),.40); add(at(5,5),gun(.94),.70); add(at(5,6),zip_(),.7); add(at(5,10),tick(),.5); add(at(5,10.3),ric(3000,900,.4),.16)
    add(at(6,0),gun(1.),.6); add(at(6,1),glass(.7),.30); add(at(6,5),tick(),.4); add(at(7,3),gun(.95,1),.42); add(at(7,4),zip_(),.4); add(at(9,2),gun(1.,1),.26); add(at(10,9),gun(.9,1),.16)
    t=T0[0]+.02; d=.20
    while t<N/FPS: add(t,step(),.30 if t<T0[7] else .42); t+=d; d=max(.155,d*.988)
    for i in (2,5,7,10): add(T0[i]-.05,whoosh(.26),.20)
    b=NU.N.B
    for k in range(7):
        q=tt(.13); add(at(7,11)+b[k]/3.2,(bp(rng.normal(size=len(q)),2500,9000)*np.exp(-q*160)*.8+.22*np.sign(np.sin(2*np.pi*(240 if k<6 else 480)*q))*np.exp(-q*26)),.30)
    q=tt(N/FPS-T0[7]); add(T0[7],bp(np.sign(np.sin(2*np.pi*120*q)),110,900)*np.minimum(1,q/.6),.018)
    if voice: voice(at,add)
    m=mix[:int(N/FPS*S)]; return np.tanh(m*1.25)/1.1
def temp_voice(at,add):
    v,s=sf.read(OUT+"voices/temp_h_scream.wav"); v=v if v.ndim==1 else v.mean(1); v=sg.resample_poly(v,S,s); i=np.where(np.abs(v)>.05*np.abs(v).max())[0][0]; v=v[max(0,i-200):][:int(.55*S)]; v=v/np.abs(v).max(); v*=np.minimum(1,(len(v)-np.arange(len(v)))/(.12*S)); add(at(4,0),v,.55)
    b,_=sf.read(OUT+"voices/A6_basta.wav"); b=b/np.abs(b).max(); add(at(9,1),b,.75)
if __name__=="__main__":
    a=sound(temp_voice); sf.write("/dev/shm/k/run.wav",a,S); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","540x960","-r","30","-i","-","-i","/dev/shm/k/run.wav","-af","volume=1.5dB,alimiter=limit=0.70:level=0:attack=1:release=40","-ar","48000","-c:v","libx264","-crf","16","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","192k","-movflags","+faststart",sys.argv[1]],stdin=subprocess.PIPE); G=[]
    for s,d in CUT:
        for f in range(d): im=cv2.resize(np.clip(s(f),0,255).astype(np.uint8),(540,960),interpolation=cv2.INTER_AREA); p.stdin.write(im.tobytes()); G.append(cv2.resize(im,(150,267),interpolation=cv2.INTER_AREA))
    p.stdin.close(); p.wait(); print(N,N/FPS,[round(x,2) for x in T0]); G=G[::2]; G+=[G[0]*0]*(-len(G)%13); cv2.imwrite("/dev/shm/rg.png",np.vstack([np.hstack(G[i:i+13]) for i in range(0,len(G),13)]))
