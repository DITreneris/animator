"""Teasers 2-4, trailer cut (same rules as teaser_1.py): no old film sound at all, hits on the theme, a blooper after the TV goes off."""
import neon,tvon,sys,subprocess,json,math,cv2,numpy as np,theme
from t1b import view
from mk import *
from scipy.signal import fftconvolve
VO['dadfake']={'wav':R0+'episodes/inserts/spoon-flick/voices/dadfake.wav'}
TIT,OFF=45,8
def c(cx,cy,z,r=0.): return (cx,cy,z,r)
# film, in, frames, voices, crop, flags: p punch-in, s shake, b whip blur, sound tags name@frame
T={2:dict(name='Stay_Calm',shots=[
 ('tooth',5.60,36,[],None,'','crack@15'),
 ('crisis',8.90,83,['three'],c(575,560,1.35),'',''),
 ('crisis',21.35,31,['sosorry'],c(500,850,1.45),'p','whoosh@0'),
 ('crisis',22.68,27,[],c(540,1000,1.12),'s','boom@0'),
 ('crisis',24.12,63,['ceil'],c(480,1000,1.1),'',''),
 ('her',14.95,45,['calm'],c(548,1110,1.1),'p','whoosh@0 splash@0'),
 ('spoon',17.17,15,[],c(740,800,1.75,-5.5),'pb','whoosh@0 splash@3'),
 ('her',13.20,15,[],c(760,780,1.7,5.5),'p','whoosh@0'),
 ('crisis',27.95,60,['tcri'],c(480,1000,1.1),'','rumble@15')],
 bgf=('crisis',30.0,c(480,1000,1.1)),hit=150,stop=315,pre=[(3,5)],band=5.5,lead=0,rise=0,end=('spoon',20.2,45,'dadfake',.10,c(650,850,1.3))),
3:dict(name='Whose_Bag',shots=[
 ('next',0.0,36,[],c(640,900,1.15),'','thud@26'),
 ('zoe',.22,37,['scan'],c(540,900,1.0),'','whoosh@0'),
 ('zoe',.22+37/30,56,['sale'],c(470,600,1.2),'p',''),
 ('zoe',3.50,13,[],c(480,900,1.12),'p','click@1 click@7'),
 ('debate',12.9,53,['bag'],c(560,1005,1.3),'','whoosh@0'),
 ('debate',16.33,30,['no1'],c(620,1030,1.35),'p',''),
 ('next',8.02,33,['two'],c(540,760,1.12),'','whoosh@0'),
 ('next',9.24,42,['noc','nom'],c(540,760,1.15),'p',''),
 ('crisis',34.0,15,[],c(540,1000,1.3,-5.5),'psb','boom@0'),
 ('lost',4.3,15,[],c(560,850,1.5,5.5),'pb','whoosh@0'),
 ('next',15.2,15,[],c(560,650,1.4,-5.5),'pb','whoosh@0'),
 ('next',14.3,15,[],c(540,560,1.9,5.5),'pb','whoosh@0'),
 ('crisis',36.62,45,['fr'],c(480,960,1.15),'',''),
 ('crisis',38.6,30,['took'],c(625,1130,1.85),'',''),
 ('debate',20.45,45,['have'],c(560,1000,1.3),'','')],
 hit=300,stop=360,pre=[(4,2),(0,8)],band=2,lead=0,rise=2,end=('debate',26.5,48,None,0,None)),
4:dict(name='Her_Version',shots=[
 ('e01',.6,45,[],None,'','spray@12'),
 ('e01',4.12,60,['yest'],c(452,1000,1.27),'',''),
 ('e01',2.6,15,[],c(540,960,1.05),'pb','whoosh@0'),
 ('e01',27.8,60,['newceo'],c(500,800,1.2),'',''),
 ('e03',.7,30,[],c(660,950,1.3),'p','splash@6'),
 ('alpha',1.6,42,['alpha'],c(548,1030,1.06),'','whoosh@0'),
 ('alpha',6.39,21,[],c(540,950,1.08),'p','squeak@2 squeak@9'),
 ('her',7.29,30,['att'],c(589,1175,1.1),'p','whoosh@0'),
 ('e03',15.70,42,['oops'],c(560,950,1.12),'','splash@2'),
 ('e07',.4,15,[],c(480,1200,1.5,-5.5),'ps','boom@0'),
 ('jay2',33.76,15,[],c(400,1000,1.6,5.5),'pb','whoosh@0'),
 ('debate',0.0,15,[],c(740,700,2.0,-5.5),'pb','whoosh@0'),
 ('next',17.15,15,[],c(540,760,1.5,5.5),'pb','whoosh@0'),
 ('e03',18.35,45,['pay'],c(514,880,1.05),'',''),
 ('zoe',29.05,42,['zknow'],c(500,600,1.4),'',''),
 ('zoe',31.75,63,['znext'],c(540,900,1.0),'','')],
 hit=345,stop=405,pre=[(2.5,3.5),(0,8)],band=2,lead=1.3,rise=2,end=('hero',22.6,45,None,0,None))}
def shake(i,amp,n):
    if i>=n: return 0,0
    q=amp*(1-i/n)**1.5; return q*(1 if i%2 else -1),q*.7*(1 if (i//2)%2 else -1)
def nolive(im):
    """the crop would cut the LIVE tag in half: the sky's own rows go over it"""
    o=im.copy(); x1=245; o[222:335,:x1]=im[222:335,x1:x1+14].mean(1,keepdims=True).astype(np.uint8); return o
def clean(im):
    """Hero's off-air plate has a loose scrap of an outline left of her elbow: any dark piece that floats alone in that box goes"""
    x0,y0,x1,y1=0,1040,185,1260; b=im[y0:y1,x0:x1]; m=(b.max(2)<165).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(m); k=np.zeros_like(m)
    for i in range(1,n):
        x,y,w,h,a=s[i]
        if y>0 and x+w<x1-x0 and y+h<y1-y0 and a>3: k[l==i]=1
    o=im.copy(); o[y0:y1,x0:x1]=cv2.inpaint(b.copy(),cv2.dilate(k,np.ones((17,17),np.uint8)),5,cv2.INPAINT_TELEA); return o
def crop(im,C,z=1.,dx=0,dy=0):
    cx,cy,z0,r=C or (540,960,1.,0.); z0*=z; ax,ay=(540,860) if C else (540,960)
    if r==0:        # the picture's edge never enters the frame
        cx=min(max(cx,ax/z0),W-(W-ax)/z0); cy=min(max(cy,ay/z0),H-(H-ay)/z0)
    return view(im,cx,cy,z0,r,ax+dx,ay+dy)
def tvoff(im,i):
    o=np.full((H,W,3),(14,10,10),np.uint8)
    if i<4:
        h=[H,700,160,24][i]; w=[W,W,W,1000][i]; s=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA); s=np.clip(s.astype(float)*(1+.5*i)+50*i,0,255).astype(np.uint8); y=960-h//2; x=540-w//2; o[max(y,0):max(y,0)+h,x:x+w]=s
    elif i<7: cv2.ellipse(o,(540,960),([430,180,30][i-4],7),0,0,360,(255,250,240),-1,cv2.LINE_AA); o=cv2.add(o,cv2.GaussianBlur(o,(0,0),22))
    return o
class Reel:
    def __init__(s,p): s.f=open(p,'wb+'); s.n=0
    def append(s,x): s.f.seek(s.n*W*H*3); s.f.write(np.ascontiguousarray(x).tobytes()); s.n+=1
    def __len__(s): return s.n
    def __getitem__(s,i): i=i+s.n if i<0 else i; s.f.seek(i*W*H*3); return np.frombuffer(s.f.read(W*H*3),np.uint8).reshape(H,W,3)
    def __iter__(s): return (s[i] for i in range(s.n))
def build(k):
    D=T[k]; P=Reel(f'reel{k}.raw'); cuts=[]; vo=[]; fx=[]
    for s,a,f,vs,C,fl,snd in D['shots']:
        t=len(P); cuts.append(t); vo+=[(aud(VO[v]['wav']),t/30+VO[v]['t']-a,v) for v in vs]; fx+=[(n.split('@')[0],t+int(n.split('@')[1])) for n in snd.split()]
        for i,x in enumerate(frames(S[s],a,f)):
            z=(1+.025*i/f)*(1+(.10*max(0,1-i/5)**2 if 'p' in fl else 0)); dx,dy=shake(i,22,12) if 's' in fl else (0,0); x=nolive(x) if (s,'att' in vs)==('her',True) else x; y=crop(x,C,z*(1.03 if 's' in fl else 1),dx,dy)
            if 'b' in fl and i<2: y=cv2.blur(y,([91,31][i],1))
            P.append(y)
    TT=len(P); assert D['hit'] in cuts and D['stop'] in cuts,(cuts,TT); cuts.append(TT)
    s,a,f,vs,C=[D['shots'][-1][i] for i in range(5)]; last=P[TT-f] if 'bgf' not in D else crop(frames(S[D['bgf'][0]],D['bgf'][1],1)[0],D['bgf'][2])      # the shot's first picture: no bubble yet
    for i in range(TIT): dx,dy=shake(i,22,10); x=title(last,i); P.append(cv2.warpAffine(x,np.float32([[1.02,0,-10.8+dx],[0,1.02,-19+dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE))
    TO=len(P); cuts.append(TO); q=P[-1]; [P.append(tvoff(q,i)) for i in range(OFF)]
    TS=len(P); cuts.append(TS); s,a,f,v,off,C=D['end']; [P.append(crop(clean(x) if s=='hero' else x,C,1+.025*i/f)) for i,x in enumerate(frames(S[s],a,f))]
    if v: vo.append((aud(VO[v]['wav']),TS/30+off,v))
    cuts.append(len(P)); q0=P[0]; [P.append(tvon.pic(q0,i)) for i in range(tvon.ON)]
    N=len(P); n=N*SR//30; V=np.zeros((n+2*SR,2)); prev=0
    for y,o,v in sorted(vo,key=lambda v:v[1]):
        e=np.abs(y).max(1); i=np.where(e>.02*e.max())[0]; y=y*(.135/np.sqrt((y[e>.05*e.max()]**2).mean())); b=o+i[-1]/SR; print('   %-8s %.2f-%.2f %s'%(v,o+i[0]/SR,b,'PERSIDENGIA' if o+i[0]/SR<prev else '')); prev=b
        o=int(o*SR); y=y[-min(o,0):]; o=max(o,0); V[o:o+len(y)]+=y
    V=V[:n]; mu=np.zeros((n+3*SR,2)); r=np.random.default_rng(k)
    def put(t,a,d,g=1.,fin=.008,fout=.008):
        x=theme.M[int(a*SR):int((a+d)*SR)].copy()*g; i,j=int(fin*SR),int(fout*SR); x[:i]*=np.linspace(0,1,i)[:,None]; x[-j:]*=np.linspace(1,0,j)[:,None]; p=int(t*SR); mu[p:p+len(x)]+=x; return x
    t=0
    for a,d in D['pre']: put(t,a,d); t+=d
    assert abs(t-D['hit']/30)<1e-6; x=put(t,16,D['band'],fout=.02); TE=t+D['band']; assert abs(TE*30-D['stop'])<1e-6; TL=TT/30
    m=int(1.1*SR); ir=r.normal(0,1,(m,2))*np.exp(-np.arange(m)/SR*5.5)[:,None]; tail=x[-int(.28*SR):]; w=np.stack([fftconvolve(tail[:,j],ir[:,j]) for j in (0,1)],1); w=sosfilt(butter(2,3200,fs=SR,output='sos'),w,axis=0); w*=.5*np.sqrt((tail**2).mean())/np.sqrt((w[:SR//4]**2).mean()); p=int(TE*SR)-len(tail); w[:len(tail)]*=np.linspace(0,1,len(tail))[:,None]; mu[p:p+len(w)]+=w
    if D['lead']: put(TL-2-D['lead'],4-D['lead'],D['lead'],.75,fin=.35)
    if D['rise']: put(TL-2,22,2,.8)
    put(TL,16,TIT/30,fout=.01); mu=mu[:n]*(.168/np.sqrt((x**2).mean()))
    F=np.zeros((n+3*SR,2)); lp=lambda a,b,m: (lambda z:z/z.std())(sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),r.normal(0,1,m)))
    GAIN={'crack':1.7,'spray':2.4,'splash':2.3,'squeak':2.8,'thud':1.6,'click':1.5}; cur=[1.]
    def add(t,z): p=int(t*SR); z=z*cur[0]; z[:48]*=np.linspace(0,1,48); q=max(p,0); z=z[q-p:]; F[q:q+len(z)]+=z[:,None]
    def tt(d): return np.arange(int(d*SR))/SR
    def snd(name,t,g=1.):
        if name=='boom': u=tt(1.6); add(t,g*(lp(35,700,len(u))*.20*np.exp(-u*4)+.5*np.sin(2*np.pi*(74*u-15*u**2))*np.exp(-u*4.2)+lp(300,5000,len(u))*.16*np.exp(-u*16)))
        elif name=='thud': u=tt(.4); add(t,.35*np.sin(2*np.pi*(110*u-90*u**2))*np.exp(-u*14)+lp(100,1500,len(u))*.09*np.exp(-u*30))
        elif name=='crack': u=tt(.5); add(t,lp(900,7000,len(u))*.30*np.exp(-u*45)+.3*np.sin(2*np.pi*(160*u-100*u**2))*np.exp(-u*16)); add(t+.045,lp(1500,9000,int(.2*SR))*.16*np.exp(-tt(.2)*60))
        elif name=='splash': u=tt(.55); add(t,lp(500,6000,len(u))*.10*np.exp(-u*8)*(1+.5*np.sin(2*np.pi*23*u)))
        elif name=='spray': u=tt(.9); add(t,lp(2000,9000,len(u))*.07*np.minimum(1,u/.04)*np.clip((.9-u)/.25,0,1))
        elif name=='squeak': u=tt(.16); add(t,.07*np.sin(2*np.pi*(900*u+2200*u**2))*np.sin(np.pi*u/.16))
        elif name=='click': u=tt(.03); add(t,lp(1500,7000,len(u))*.24*g*np.exp(-u*220))
        elif name=='rumble': u=tt(TL-t); add(t,lp(40,260,len(u))*.13*(u/u[-1])**1.6)
        elif name=='whoosh': u=tt(.16); add(t-.16,lp(500,5000,len(u))*.06*(u/.16)**3)
    for a,b in fx: cur[0]=GAIN.get(a,1.); snd(a,b/30); cur[0]=1.
    dk=np.ones(n)      # the music steps back for a moment under each effect that is not itself a hit of the band
    for a,b in fx:
        if a in GAIN: p=int(b/30*SR); q=min(n-p,int(.45*SR)); u=np.arange(q)/SR; dk[p:p+q]=np.minimum(dk[p:p+q],1-.65*np.clip((.45-u)/.2,0,1))
    mu*=dk[:,None]
    snd('boom',TL,.7); u=tt(.28); add(TO/30,.10*np.sin(2*np.pi*(2600*u*np.exp(-u*6)))*np.exp(-u*12)); snd('click',TO/30)
    g=np.zeros(n); g[int(TO/30*SR):]=1; F[:n]+=(lp(60,500,n)*.004*g)[:,None]
    if k==3: snd('thud',TS/30+.13); snd('squeak',TS/30+.45); snd('thud',TS/30+1.0)
    if k==4: snd('click',TS/30+1.38)
    neon.sound(F,TL,SR,lp); tvon.sound(F,mu,n,r,lp); F=F[:n]; w=int(.12*SR); env=np.convolve((np.abs(V).max(1)>.02).astype(float),np.ones(2*w)/(2*w),'same'); env=np.clip(env*2.5,0,1); w2=int(.05*SR); env=np.convolve(env,np.ones(w2)/w2,'same')
    np.savez(f'stems{k}.npz',V=V.mean(1).astype(np.float32),F=F.mean(1).astype(np.float32),mu=(mu*(1-.72*env)[:,None]).mean(1).astype(np.float32),fx=np.array([f'{a}@{b}' for a,b in fx]+[f'title@{TT}'],object))
    mix=np.tanh((V*1.3+F+mu*(1-.72*env)[:,None])*.9); mix[:96]*=np.linspace(0,1,96)[:,None]; mix[-96:]*=np.linspace(1,0,96)[:,None]
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-',f'a{k}.wav'],input=mix.astype(np.float32).tobytes(),check=True)
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i',f'a{k}.wav','-af','loudnorm=I=-15:TP=-2:LRA=11,aresample=48000','-c:v','libx264','-crf','16','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{N/30:.4f}','-movflags','+faststart',f'd{k}.mp4'],stdin=subprocess.PIPE)
    for x in P: pr.stdin.write(np.ascontiguousarray(x).tobytes())
    pr.stdin.close(); assert pr.wait()==0; P.f.close(); import os; os.remove(f'reel{k}.raw'); json.dump(cuts,open(f'cuts{k}.json','w')); print(k,N,round(N/30,2),'s'); look(k,cuts)
def look(k,cuts):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'd{k}.mp4','-vf','scale=216:384','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout; v=np.frombuffer(r,np.uint8).reshape(-1,384,216,3); e=cuts+[len(v)]; t=[]
    d=np.abs(np.diff(v.astype(int),axis=0)).mean((1,2,3)); print('  jumps',[(i+1,int(q)) for i,q in enumerate(d) if q>22 and i+1 not in e])
    for a,b in zip(e,e[1:]):
        for i in sorted({a,a+3,(a+b)//2,b-1}): z=v[i].copy(); cv2.putText(z,str(i),(4,378),0,.6,(0,255,255),2); t.append(z)
    while len(t)%14: t.append(t[0]*0)
    cv2.imwrite(f'y{k}.jpg',np.vstack([np.hstack(t[i:i+14]) for i in range(0,len(t),14)]))
    e=subprocess.run(['ffmpeg','-nostats','-i',f'd{k}.mp4','-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; print('  ',[l.strip() for l in e.splitlines() if ' I:' in l or 'Peak:' in l])
if __name__=='__main__': [build(int(k)) for k in sys.argv[1].split(',')]
