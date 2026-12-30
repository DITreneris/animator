"""Teaser 1, trailer cut with the "Again." ending. 30 fps, 120 BPM (a beat = 15 frames)."""
import neon,tvon,subprocess,cv2,numpy as np,ruby0,theme,t1,sys
from t1b import *
from scipy.signal import fftconvolve
HELLO,BLAST,MISS,DEC,WAVE,TIT,OFF,SOFA=75,60,45,15,22,45,8,45
M_=[('tooth',6.55,15),('her',18.55,8),('door',3.75,7),('bug',13.4,8),('jay2',34.12,7),('debate',15.75,15)]      # after each film's own cut or stray hand
C={m[0]:m[3:7] for m in MONT}
D_=[('good',17.6,43),('chair',19.35,43),('iknow',21.0,22),('welc',22.1,32)]; DC={d[6]:d[3:6] for d in DESK}
R=np.random.default_rng(7)
def hblur(im,k): return cv2.blur(im,(k,1)) if k>1 else im
def punch(i): return 1+.10*max(0,1-i/5)**2
def shake(i,amp,n):
    if i>=n: return 0,0
    q=amp*(1-i/n)**1.5; return q*(1 if i%2 else -1),q*.7*(1 if (i//2)%2 else -1)
def mv(im,dx,dy,z=1.): return cv2.warpAffine(im,np.float32([[z,0,540-z*540+dx],[0,z,860-z*860+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def tvoff(im,i):
    o=np.full((H,W,3),(14,10,10),np.uint8)
    if i<4:
        h=[H,700,160,24][i]; w=[W,W,W,1000][i]; s=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA); s=np.clip(s.astype(float)*(1+.5*i)+50*i,0,255).astype(np.uint8); y=960-h//2; x=540-w//2; o[max(y,0):max(y,0)+h,x:x+w]=s
    elif i<7:
        cv2.ellipse(o,(540,960),([430,180,30][i-4],7),0,0,360,(255,250,240),-1,cv2.LINE_AA); o=cv2.add(o,cv2.GaussianBlur(o,(0,0),22))
    return o
def main(out):
    P=[];cuts=[];vo=[]
    def mark(n): cuts.append((len(P),n))
    mark('ruby'); P+=[ruby0.frame(i) for i in range(HELLO)]
    mark('bum'); h=frames(S['hero'],3.56,51)
    old=[bool(x[385:425,120:300].min(2).max()>215 and abs(int(x[430,300,2])-int(x[430,300,0])-31)<14 and x[400,27,2]>150 and x[400,27,1]<80) for x in h]; k=old.index(True)
    h=[x if i<k else t1.strap(x) for i,x in enumerate(h)]; h=h[2:]; h+=[h[-1]]*(BLAST-len(h))
    for i,x in enumerate(h): dx,dy=shake(i,26,16); o=mv(x,dx,dy,1+.06*max(0,i-14)/45); o[:445]=mv(x,dx,dy)[:445]; P.append(o)
    for s,a,f in M_:
        mark(s); cx,cy,z,r=C[s]
        for i,x in enumerate(frames(S[s],a,f)): P.append(hblur(view(x,cx,cy,z*punch(i)*(1+.004*i),r),[91,31,1][min(i,2)]))
    mark('missing'); c=frames(S['e01'],14.745,16); flip=next(i for i in range(1,16) if np.abs(c[i].astype(int)-c[0]).mean()>1.)
    P+=[ruby0.rtvcap.cap(zoom(c[0],1+.06*i/MISS),'','CEO is missing.') for i in range(MISS)]
    mark('deceased'); d=list(c[flip:]); d=(d+[d[-1]]*DEC)[:DEC]
    for i,x in enumerate(d): dx,dy=shake(i,20,9); P.append(mv(x,dx,dy,1.06*punch(i)*1.04))
    mark('wave'); P+=list(frames(S['e01'],15.345+.7,WAVE))
    for v,a,f in D_:
        mark(v); cx,cy,z=DC[v]; vo.append((aud(VO[v]['wav']),len(P)/30+VO[v]['t']-a)); last=None
        for i,x in enumerate(frames(S['e01'],a,f)): P.append(view(x,cx,cy,z*(1+.03*i/f)))
    TT=len(P); mark('title'); last=P[dict((b,a) for a,b in cuts)['welc']]
    for i in range(TIT): dx,dy=shake(i,22,10); P.append(mv(title(last,i),dx,dy,1.02))
    TO=len(P); mark('off'); q=P[-1]; P+=[tvoff(q,i) for i in range(OFF)]
    TS=len(P); mark('sofa'); P+=[view(x,560,900,1.12+.03*i/SOFA,0,540,900) for i,x in enumerate(frames(S['aim'],18.2,SOFA))]
    mark('tvon'); P+=[tvon.pic(P[0],i) for i in range(tvon.ON)]
    N=len(P); n=N*SR//30; print(cuts,N,N/30)
    TB=HELLO/30; TM=(HELLO+BLAST+60)/30; TD=TM+MISS/30
    assert abs(TM*30-dict((b,a) for a,b in cuts)['missing'])<.01
    vo+=[(t1.rv('hello'),ruby0.T0),(t1.rv('expl'),TB+.45),(t1.rv('miss'),TM+.10),(t1.rv('again'),TS/30+.12)]
    V=np.zeros((n+SR,2))
    for y,o in sorted(vo,key=lambda v:v[1]):
        e=np.abs(y).max(1); y=y*(.135/np.sqrt((y[e>.05*e.max()]**2).mean())); print('   voice %.2f-%.2f'%(o,o+len(y)/SR)); o=int(o*SR); y=y[-min(o,0):]; V[max(o,0):max(o,0)+len(y)]+=y
    V=V[:n]; mu=np.zeros((n+3*SR,2)); f8=int(.008*SR)
    def put(t,a,d,g=1.,fin=.008,fout=.008):
        x=theme.M[int(a*SR):int((a+d)*SR)].copy()*g; i,j=int(fin*SR),int(fout*SR); x[:i]*=np.linspace(0,1,i)[:,None]; x[-j:]*=np.linspace(1,0,j)[:,None]; p=int(t*SR); mu[p:p+len(x)]+=x; return x
    T=TT/30; put(0,5.5,TB); x=put(TB,16,4.0,fout=.02)
    # the band rings out into the silence
    r=np.random.default_rng(3); m=int(1.1*SR); ir=r.normal(0,1,(m,2))*np.exp(-np.arange(m)/SR*5.5)[:,None]; tail=x[-int(.28*SR):]; w=np.stack([fftconvolve(tail[:,c_],ir[:,c_]) for c_ in (0,1)],1); w=sosfilt(butter(2,3200,fs=SR,output='sos'),w,axis=0); w*=.5*np.sqrt((tail**2).mean())/np.sqrt((w[:SR//4]**2).mean()); p=int((TB+4)*SR)-len(tail); w[:len(tail)]*=np.linspace(0,1,len(tail))[:,None]; mu[p:p+len(w)]+=w
    lead=T-2-(dict((b,a) for a,b in cuts)['chair']/30); put(T-2-lead,4-lead,lead,.75,fin=.35); put(T-2,22,2,.8); put(T,16,TIT/30,fout=.01)
    mu=mu[:n]; mu*=.16/np.sqrt((x**2).mean())*1.05
    F=np.zeros((n+3*SR,2)); lp=lambda a,b,m: (lambda z:z/z.std())(sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),r.normal(0,1,m)))
    def boom(t,g,deb=0.):
        m=int(1.6*SR); tt=np.arange(m)/SR; z=g*(lp(35,700,m)*.20*np.exp(-tt*4)+.5*np.sin(2*np.pi*(74*tt-15*tt**2)*(tt<2))*np.exp(-tt*4.2)+lp(300,5000,m)*.16*np.exp(-tt*16)); z+=deb*lp(1800,9000,m)*np.exp(-tt*7); z[:48]*=np.linspace(0,1,48); p=int(t*SR); F[p:p+m]+=z[:,None]
    def whoosh(t,g):      # ends on the cut
        m=int(.16*SR); u=np.linspace(0,1,m); z=lp(500,5000,m)*u**3*g; p=int(t*SR)-m; F[p:p+m]+=z[:,None]
    def click(t,g):
        m=int(.02*SR); z=lp(1500,7000,m)*np.exp(-np.arange(m)/SR*260)*g; p=int(t*SR); F[p:p+m]+=z[:,None]
    boom(TB,1.,.05); boom(TD,.8); boom(T,.6)
    [whoosh(a/30,.06) for a,b in cuts if b in C]
    t0=TO/30; m=int(.28*SR); tt=np.arange(m)/SR; z=.10*np.sin(2*np.pi*(2600*tt*np.exp(-tt*6)))*np.exp(-tt*12); p=int(t0*SR); F[p:p+m]+=z[:,None]; click(t0,.25)
    room=lp(60,500,n)*.004; g=np.zeros(n); g[int(t0*SR):]=1; F[:n]+=(room*g)[:,None]
    neon.sound(F,T,SR,lp); tvon.sound(F,mu,n,r,lp); F=F[:n]
    w=int(.12*SR); env=np.convolve((np.abs(V).max(1)>.02).astype(float),np.ones(2*w)/(2*w),'same'); env=np.clip(env*2.5,0,1); w2=int(.05*SR); env=np.convolve(env,np.ones(w2)/w2,'same')
    mix=np.tanh((V*1.3+F+mu*(1-.72*env)[:,None])*.9); mix[:96]*=np.linspace(0,1,96)[:,None]; mix[-96:]*=np.linspace(1,0,96)[:,None]
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','a1.wav'],stdin=subprocess.PIPE); pr.communicate(mix.astype(np.float32).tobytes())
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i','a1.wav','-af','loudnorm=I=-15:TP=-2:LRA=11,aresample=48000','-c:v','libx264','-crf','16','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{N/30:.4f}','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for x in P: assert x.shape==(H,W,3); pr.stdin.write(np.ascontiguousarray(x).tobytes())
    pr.stdin.close(); assert pr.wait()==0
    import json; json.dump(cuts,open('cuts1.json','w'))
if __name__=='__main__': main('d1.mp4')
