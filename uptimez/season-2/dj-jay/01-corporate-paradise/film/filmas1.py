exec(open('gemini_judesys.py').read().split("if __name__=='__main__':")[0].replace("split(\"hold=lambda\")[0])","split(\"hold=lambda\")[0].replace(\"'B3.'\",\"'F1.'\"))"))
from PIL import Image; import os
exec(open('stambus.py').read()); DT=len(SK)/FPS; TK=T[ix['A5']][3]-.3     # tylus stambus planas po HUMAN APPROVAL: viskas po jo pasislenka
for x in T:
    if x[0]>=5: x[3]+=DT; x[4]+=DT
au=np.insert(au,int(TK*SR),np.zeros(int(DT*SR)))
D1=68/FPS; J0=3.09                                            # dainuota įžanga vietoj „DJ Jay, on The Lunch Break!“
def be_dj(x,q): x=np.insert(x,int(4.98*q),np.zeros(int(D1*q))); x[int(3.07*q):int((5.0+D1)*q)]=0; return x
for x in T:
    if x[0]>=3: x[3]+=D1; x[4]+=D1
au=be_dj(au,SR)
hold=lambda p,key:(lambda u:(p,key))
exec(open('gyvas.py').read())
g1=np.load('rw/gagai.npz.tmp.npz')['G1']; slam=np.load('rw/slam_n.npy')[:-1]; APZ=Image.new('RGB',AP.size,'#0b0b0b'); APZ.paste(AP,(0,44))   # tekstas žemiau programėlės viršaus (y>220)
NOD=[0]; _j=lenta.jay
def jn(f,cx=335,chin=1172,wave=False,z=1):
    if not NOD[0]: return _j(f,cx,chin,wave,z)
    r=headm(bgcut(lenta.face(f))); H=warp(r,150/(168*KSR/1.051)*z,cx,chin+NOD[0],ax=288*KSR/r.shape[1],ay=537*KSR/r.shape[0])[0]
    B=warp(jay_fig.body(),.557*1.04*z,cx,chin+NOD[0]*.25,ax=830*jay_fig.KL/1728,ay=905*jay_fig.KL/2304)[0]; return merge(B,H)
lenta.jay=jn
def linguoja(d):
    k=('nod',d)
    if k not in C: NOD[0]=d; C[k]=cv2.resize(med('v2_01',cl=vf(41.4),K=K6),(1080,1920),interpolation=cv2.INTER_AREA); NOD[0]=0
    return C[k]
GA=Judesys('local/gv/v3.mp4','DJ_Jay_kadras_1_moja.png',KM,'moja'); GB=Judesys('local/gv/v1.mp4','DJ_Jay_kadras_2_kalba.png',K9); GD=Judesys('local/gv/v4.mp4','DJ_Jay_kadras_3_linguoja.png',K6)
GA.lygink(3,66); GB.lygink(2,52)
def GM(a,b,obj,fr,cl=None,txt=None): # Gemini judesys: fr(u) -> klipo kadras
    bs=med((3,'moja') if obj is GA else 'v2_01' if obj is GD else 'M',cl=cl,K=obj.K); bu=sayK(bs,txt,obj.K,txt[:12]) if txt else bs
    mb=cv2.morphologyEx((cv2.absdiff(bs,bu).max(2)>3).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))[...,None]; S.append((a,b,'GM',(obj,fr,bs,bu,mb,cl is not None)))
def gmk(s,u,m):
    obj,fr,bs,bu,mb,_=s[3]; i=int(np.clip(round(fr(u)),0,len(obj.F)-1)); k=(id(bs),i,m)
    if k not in C: o=obj.kadras(i,bs,m); C[k]=cv2.resize(np.where(mb>0,bu,o),(1080,1920),interpolation=cv2.INTER_AREA)
    return C[k]
R=lambda a,b,o,n,**k:S.append((a,b,'R',(o,n,k)))
S.append((0,s_('Hello2')-.08,'G1',None))
GM(s_('Hello2')-.08,s_('DJ2')-.04,GA,lambda u:5+u*24,txt='Hello, city!')
S.append((J0,s_('Today3')-.1,'JGL',None))
t3=s_('Today3')-.1
def title(u):
    k=min(16,max(1,1+int((u-1.2)*14))); sub=['CORPORATE','PARADISE'] if u>s_('Corporate3')-t3 else []
    if u<1.2: q=int(u*24)/24; return skaic(q),('sk',q)
    if k<16: return kort(k,sub),('ti',k,len(sub))
    b=(srct(t3+u)-36-BP)/BT%1; p=round(.075*np.exp(-b*5),3); return kort(16,sub,s=1+p,rot=0),('ti',16,len(sub),p)
AP0=card(1,[]).copy(); AP0.paste(AP0.getpixel((5,600)),(0,0,712,1256))
CLP(t3,s_('World3')-.06,0,title)
tS=e_('World3')+.15
_m=sf.read('an/m.wav')[0]; _q=480; _e=np.sqrt((_m[:len(_m)//_q*_q].reshape(-1,_q)**2).mean(1)); _o=np.maximum(np.diff(np.log(_e+1e-3)),0); BT=.698; BP=max((sum(_o[int((36+p+k*BT)*100)-1:int((36+p+k*BT)*100)+2].max() for k in range(10)),p) for p in np.arange(0,BT,.01))[1]
PK=[50,64,76,88,104,117,130]
def nodf(u):                                             # galvos kraštinės padėtys krenta ant dainos takto
    b=(35.0+6.55+u-36-BP)/BT; b0=np.floor((41.55-36-BP)/BT); return float(np.interp(b-b0,range(len(PK)),PK))
GM(s_('World3')-.06,tS,GB,lambda u:max(3,24-max(0,u-.12)*34),cl=TI,txt='World premiere!')
T0=tS+.3; tN=T0+6.55; S.append((tS,tN,'DAINA',None)); GM(tN,tN+1.75,GD,nodf,cl=vf(41.4))
srct=lambda t:35.0+(t-T0)
kv,ko=vf(35.6),vf(41.0)
CLP(tN+1.75,s_('Nothing4')-.05,5,hold(kv,'kv'))
tK=round((s_('A5')-.05-DT)*FPS)/FPS; R(s_('Nothing4')-.05,s_('A5')-.5-DT,5,4,base=5,K=K6,cl=kv,txt='Nothing happened.')
CLP(s_('A5')-.5-DT,tK,4,hold(AP,'AP')); S.append((tK,s_('A5')-.05,'STB',None))
R(s_('A5')-.05,s_('Too6')-.5,4,3,base='v1_02',K=K6,cl=AP,txt='A fight with paperwork?!')
CLP(s_('Too6')-.5,s_('Too6')-.05,3,hold(ko,'ko'))
R(s_('Too6')-.05,s_('Ninety7')-.12,3,2,base='v2_03',K=K6,cl=ko,txt='Too realistic.')
tb=e_('Ninety7')+.12; t9=s_('Ninety7')-.12
def bega(u):                                             # 0 -> 99.9, sustoja, tada raidės ima drebėti prieš sprogimą
    v=99.9*(1-(1-min(1,u/1.25))**2.6); tr=np.clip((u-1.5)/(tb-t9-1.5),0,1); i=int(u*24); s=1+.10*max(0,1-abs(u-1.27)/.12) if u>1.25 else 1
    a=(round(s,3),round(9*tr*np.sin(i*2.4),1),round(8*tr*np.cos(i*3.3),1),round(2.2*tr*np.sin(i*2.9),2)); t=f'{v:.1f}%'; return kort(16,[t,'uptime'],True,*a),('bg',t,a)
CLP(t9,tb,2,bega); S.append((tb,s_('Well8')-.1,'B',None))
J(s_('Well8')-.1,s_('Anyway9')-.2,base=5,K=K6,key='B',nw=N['boom'],cl=END_,txt="There's the 0.1%.")
R(s_('Anyway9')-.2,s_('Two9')-.05,2,2,base=2,K=K6,cl=END_,txt='Anyway. Final score!')
R(s_('Two9')-.05,s_('Jay10')-.1,2,2,base='v2_03',K=KP,cl=END_,pose='piest',txt='Two out of five.')
tG=round((e_('Jay10')+.08)*FPS)/FPS; GM(s_('Jay10')-.1,tG,GA,lambda u:38+u*24,cl=END_,txt='Jay out!')
END=tG+len(slam)/FPS; tM=tG+6/FPS; S.append((tG,END,'SLAM',None))
JG=os.environ.get('JINGLE')=='1'
# ---- garsas
def garsas():
    q=48000; subprocess.run('ffmpeg -y -v error -i voices/DJ_Jay_balsas_F1.mp3 -ar 48000 -ac 1 an/v.wav',shell=True,check=True)
    v=sf.read('an/v.wav')[0]; v=np.insert(v,int(TK*q),np.zeros(int(DT*q))); v=be_dj(v,q); m=sf.read('an/m.wav')[0]; n=int(END*q); vo=np.zeros(n); vo[:min(n,len(v))]=v[:n]; mu=np.zeros(n)
    def seg(a,b,s,fi,fo):
        i=int(a*q); k=min(int((b-a)*q),n-i); x=m[int(s*q):int(s*q)+k].copy(); g=np.ones(len(x))
        if fi: w=int(fi*q); g[:w]*=np.linspace(0,1,w)
        if fo: w=int(fo*q); g[-w:]*=np.linspace(1,0,w)
        mu[i:i+len(x)]+=x*g
    A0=srct(0); seg(0,J0,A0,0,.1); seg(t3,tN+1.75,srct(t3),.03,.12); seg(s_('Anyway9')-.1,e_('Jay10')+.05,44.0,.05,.05); seg(END-.14,END,A0-.14,.12,0) if JG else seg(tM,END,A0-(END-tM),.004,0)
    e=np.convolve(np.abs(vo),np.ones(9600)/9600,'same'); d=np.where(e>.010,.17,.34); i,j=int(tS*q),int((tN+1.75)*q); d[i:j]=1.6; i=int(tM*q); d[i:]=.7; d=np.convolve(np.pad(d,3600,'edge'),np.ones(7201)/7201,'valid')[:n]
    fx=efektai(n,q); jg=np.zeros(n); w=sf.read('jingle/dj_jay_he_plays.wav')[0][int(.43*q):]; w=w[:int((t3-J0+.12)*q)].copy(); w[-int(.3*q):]*=np.linspace(1,0,int(.3*q)); w*=10**(-17/20)/np.sqrt((w[:4*q]**2).mean()); i=int(J0*q); jg[i:i+len(w)]+=w
    if JG:                                                # ON AIR užsidega, choriukas: „Water your plants!“, Jay laisto pultą
        w=sf.read('an/c48.wav')[0][int(2.965*q):int(4.375*q)].copy(); w[:240]*=np.linspace(0,1,240); w[-2400:]*=np.linspace(1,0,2400); w*=10**(-15/20)/np.sqrt((w**2).mean()); jg[n-len(w):]=w
    x=vo+mu*d+fx+jg; print('garsas: pradžia iš',round(A0,2),'END',round(END,2),'pikas',round(abs(x).max(),2)); rm=lambda a,b:round(20*np.log10(np.sqrt((x[int(a*q):int(b*q)]**2).mean())+1e-9),1); print('kalba',rm(5,9),'daina',rm(T0+.5,tN),'tyla',rm(tN+1.755,s_('Nothing4')-.02)); sf.write('an/f1_jg.wav' if JG else 'an/f1.wav',np.tanh(x*1.02)*.95,q)
def efektai(n,q):
    from scipy.signal import butter,sosfilt
    rg=np.random.default_rng(7); tt=lambda d:np.arange(int(d*q))/q; bp=lambda x,a,b:sosfilt(butter(2,(a,b),'band',fs=q,output='sos'),x); lp=lambda x,a:sosfilt(butter(2,a,'low',fs=q,output='sos'),x); o=np.zeros(n+q*2)
    def put_(t,x,db): x=x/(np.abs(x).max()+1e-9)*10**(db/20); i=max(0,int(t*q)); o[i:i+len(x)]+=x[:len(o)-i]
    ph=lambda f:2*np.pi*np.cumsum(f)/q; B1=14/FPS; H2=s_('Hello2')-.08; tW=tG+33/FPS                  # vanduo: vienas gabalas per kilpos siūlę
    L1,L2=int((END-tW)*q),int(H2*q); w=bp(rg.standard_normal(L1+L2+q),500,5200)[q:]; w=w/np.sqrt((w**2).mean()); w*=(1+.35*lp(rg.standard_normal(len(w)),14)/.02*.02); w*=10**(-33/20); g=np.ones(len(w)); g[:int(.12*q)]=np.linspace(0,1,int(.12*q)); g[-600:]=np.linspace(1,0,600); w*=g
    o[n-L1:n]+=w[:L1]; o[:L2]+=w[L1:L1+L2]
    def boing(d=.75,f0=150): t=tt(d); f=f0*(1+1.5*np.exp(-t*9))*(1+.22*np.exp(-t*3)*np.sin(2*np.pi*11*t)); return (np.sin(ph(f))+.45*np.sin(2*ph(f))+.2*np.sin(3.01*ph(f)))*np.exp(-t*4.6)*np.minimum(1,t/.004)
    def klik(f=1500): t=tt(.05); return bp(rg.standard_normal(len(t)),700,4000)*np.exp(-t*110)+.6*np.sin(2*np.pi*f*t)*np.exp(-t*140)
    def zap(): t=tt(.09); return bp(rg.standard_normal(len(t)),1800,7000)*(np.sin(2*np.pi*95*t)>0)*np.exp(-t*22)
    put_(B1,boing(),-11); put_(B1,klik(),-15); [put_(B1+a,zap(),-25) for a in(.1,.36,.8)]
    for j,kk in enumerate((1,2,4,5,6,7,10)): t=tt(.08); f=np.linspace(420+70*j,620+90*j,len(t)); put_(t3+1.2+(kk-1)/14,np.sin(ph(f))*np.sin(np.pi*t/.08),-22)
    t=tt(.16); f=np.linspace(520,1250,len(t)); put_(tK+4/FPS,(np.sin(ph(f))+.3*np.sin(2*ph(f)))*np.exp(-t*16)*np.minimum(1,t/.003),-19)      # akys iššoka
    for j in range(3): t=tt(.13); put_(t3+j*.4,np.sin(2*np.pi*(1320 if j==2 else 880)*t)*np.minimum(1,t/.004)*np.minimum(1,(.13-t)/.03),-24)      # 3-2-1
    for j in range(16): u_=1.25*(1-(1-j/16)**(1/1.6)); t=tt(.03); put_(t9+u_,klik(900+45*j)[:len(t)],-27)                                    # 99.9 bėga
    t=tt(.12); put_(t9+1.25,(np.sin(2*np.pi*1046*t)+.5*np.sin(2*np.pi*1568*t))*np.exp(-t*22),-20)
    D_=tb-t9-1.5; t=tt(D_); put_(t9+1.5,lp(rg.standard_normal(len(t)),160)*(t/D_)**2,-18)
    a_,b_=s_('Final9'),s_('Two9')+.06
    for j in range(int((b_-a_)*13)): put_(a_+j/13,klik(1100+160*(1,2,3,4,5,4,3,2)[j%8]),-26)
    t=tt(.3); put_(b_,(np.sin(2*np.pi*784*t)+.6*np.sin(2*np.pi*1175*t))*np.exp(-t*12)*np.minimum(1,t/.004),-19)
    t=tt(.5); put_(tS,bp(rg.standard_normal(len(t)),300,2600)*np.sin(np.pi*t/.5)**2,-24)
    for a,b,k_,v_ in S:
        if k_=='R' and v_[0]!=v_[1]: t=tt(.26); f=880*np.exp(-t*4.2); put_(a+.42,(np.sin(ph(f))+.3*np.sin(2*ph(f)))*np.exp(-t*9)*np.minimum(1,t/.004),-17)
    t=tt(1.1); put_(tb+.3,lp(rg.standard_normal(len(t)),900)*np.exp(-t*4.5)*3+np.sin(ph(70*np.exp(-t*3)+32))*np.exp(-t*4),-7)
    t=tt(.3); th_=np.sin(ph(62+55*np.exp(-t*40)))*np.exp(-t*15)+.35*bp(rg.standard_normal(len(t)),300,1800)*np.exp(-t*60); put_(tG+4/FPS,th_,-9); put_(tM,klik(1900),-15)
    t=tt(.45); put_(tM,(np.sin(2*np.pi*120*t)+.5*np.sin(2*np.pi*240*t))*np.exp(-t*6),-26); o[n-1200:n]*=1
    return o[:n]
# ---- vaizdas
def daina(t):
    v=max(35.0,min(41.5,srct(t))); v=float(np.interp(v,[35,35.65,36.0,36.35,37.04,37.74,38.43,38.78,39.13,39.48,40.17,41.5],[35,35.6,35.97,36.3,37.08,37.9,38.37,38.65,38.97,39.35,40.23,41.5])); v=round(v*15)/15; pic=vf(v); full=vfull(v)[...,::-1]
    u=(t-tS)/.5
    if u>=1: return full
    im=clipf(pic,0,('v',v)); w=u*u*(3-2*u); z=1+1.3*w; o=cv2.warpAffine(im,np.float32([[z,0,(540-526*z)*w+(526-526*z)*(1-w)],[0,z,(960-1084*z)*w+(1084-1084*z)*(1-w)]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    k=np.clip((u-.7)/.3,0,1); return cv2.addWeighted(o,1-k,full,k,0)
def ruleta(t):                                           # prieš įvertinimą laistytuvai bėga, sustoja ties 2 ant žodžio „Two“
    a,b=s_('Final9'),s_('Two9')+.06
    if t<a: return 2,{}
    if t>=b: z=.3*np.exp(-(t-b)*7)*np.cos((t-b)*20); return 2,{0:1+z,1:1+z}
    n=(1,2,3,4,5,4,3,2)[int((t-a)*13)%8]; return n,{n-1:1.16}
def jay_gyvas(i,t,u,s,k,on):
    m=mth(i); base,K,cl,ps,tx=k['base'],k['K'],k.get('cl'),k.get('pose'),k.get('txt'); nw=None; a0=s[0]; lv=float(LV[i]/max(LV[int(a0*FPS):int(s[1]*FPS)].max(),1e-6)); sm=lambda x:float(np.clip(x,0,1)**2*(3-2*np.clip(x,0,1)))
    if base==5 and on: P=(3.2*np.sin(2*np.pi*u*1.35)*sm(u/.2),17*np.sin(2*np.pi*u*1.35)*sm(u/.2),7*lv,1,0)                      # „Nothing happened.“ purto galvą
    elif base=='v1_02': g=sm((u-.05)/.22); P=(-3.5*g+1.5*np.sin(u*9)*lv,4*g,16*lv-6*g,1+.055*g+.02*lv,-1.2*g)                    # pasilenkia arčiau
    elif base=='v2_03' and ps!='piest': g=sm(u/.35); P=(5.5*g+1.2*np.sin(u*8),12*g,-10*g+15*lv,1-.02*g,1.5*g)                  # atsilošia
    elif ps=='piest': g=sm((t-s_('Two9'))/.18); P=(-3*g+1.6*np.sin(u*7),-5*g,18*lv,1+.02*lv,2.2*np.sin(2*np.pi*u*2.1)*np.exp(-u*.9))        # moja pieštuku
    elif not on:                                             # „Well.“ sustingsta, tada gūžteli
        w=s_("There's8")-.12; nw=sprogimas(i)
        if t<w: base='v2_08'; P=(0,0,-16*sm(u/.12)+10*lv,1+.03*sm(u/.12),0)
        else: g=sm((t-w)/.25); base=1; h=sm((t-e_("There's8"))/.2); P=(-5*g+10*h,-10*g+20*h,14*lv-8*h,1,-1.2*g+2.4*h)
    else: P=(2.6*np.sin(2*np.pi*u*.95),8*np.sin(2*np.pi*u*.95),20*lv,1+.02*lv,1.*np.sin(2*np.pi*u*.95))                        # „Final score!“
    im=gyvas(f'{base}+{m}',P,K,cl,nw,ps)
    if on:
        if s[0]>=s_('Anyway9')-.3: im=panel2(im,*ruleta(t))
        else: o,n_=on; q=n_ if u>=.42 else o; pp=0 if not .42<=u<.67 else (1,1,.5,.5,.2,.2,.1)[min(6,int((u-.42)*24))]; im=panel(im,q,pp)
    b,mb=burb(K,tx,cl,N['boom'] if nw is not None else None,ps,f"{k['base']}+-"); return cv2.resize(np.where(mb>0,b,im),(1080,1920),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    garsas(); au_=au; e=np.array([np.sqrt((au[max(0,int((i/FPS-.02)*SR)):int((i/FPS+.04)*SR)]**2).mean()) if int(i/FPS*SR)<len(au) else 0 for i in range(int(END*FPS)+2)]); e=np.nan_to_num(e)
    def mth(i):
        t=(i//3*3)/FPS; q=[x for x in T if x[3]-.02<=t<=x[4]-.04]
        if not q: return '-'
        x=q[0]; r=e[i//3*3:i//3*3+3].mean()/e[int(x[3]*FPS):int(x[4]*FPS)+1].max(); w=x[2]
        return 'M' if r<.16 else 'mazas' if r<.36 else 'E' if r<.6 else 'O' if (i//6)%2 and any(z in w for z in('Two','out','Nothing','World','goes','point')) else 'AA' if r>.85 else 'A'
    pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i','an/f1_jg.wav' if JG else 'an/f1.wav','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','176k','-movflags','+faststart','DJ_Jay_1_filmas_1080.mp4'],stdin=subprocess.PIPE)
    LV=np.convolve(np.pad(e,2,'edge'),np.ones(5)/5,'valid'); BJ={}
    for i in range(round(END*FPS)):
        t=i/FPS; s=[x for x in S if x[0]<=t+1e-6][-1]; u=t-s[0]; K_=s[2]
        if K_=='G1': im=g1[min(len(g1)-1,i)]
        elif K_=='SLAM': im=slam[min(len(slam)-1,int(u*FPS+.5))]
        elif K_=='JGL': im=izanga(u)
        elif K_=='STB': j=SK[min(len(SK)-1,int(u*FPS+.5))]; im=fix(('stb',j),lambda:stambus(j,AP))
        elif K_=='DAINA': im=daina(t)
        elif K_=='GM': m=mth(i); im=gmk(s,u,None if s[3][0] is GD else ('M' if m=='-' else m) if s[3][0] is GB else ('AA' if m=='-' else m))
        elif K_=='NOD': im=linguoja((0,9,18,9)[int(((t-T0)%.698)/.698*4)])
        elif K_=='J': im=jay_gyvas(i,t,u,s,dict(s[3]),None)
        elif K_=='C': p,key=s[3][1](u); im=clipf(p,s[3][0],key)
        elif K_=='R': im=jay_gyvas(i,t,u,s,dict(s[3][2]),s[3][:2])
        elif K_=='B':
            kk=2 if u<.3 else min(9,3+int((u-.3)*16)); im=fix(('bt',kk),lambda:ins_news(boomtv(kk))) if kk<9 else fix('boom',lambda:ins_news(N['boom']))
        ts=t-(tb+.3)
        if 0<=ts<.75: A_=26*np.exp(-ts*5); im=cv2.warpAffine(im,np.float32([[1,0,A_*np.sin(i*2.3)],[0,1,A_*np.cos(i*3.1)]]),(1080,1920),borderMode=cv2.BORDER_REPLICATE)
        if K_ in('J','R','C','B'):
            z=1+.012*min(1,u/2.5)+(.02*max(0,1-u/.12)); im=cv2.warpAffine(im,np.float32([[z,0,540*(1-z)],[0,z,800*(1-z)]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        pr.stdin.write(im[...,::-1].tobytes())
    pr.stdin.close(); pr.wait()
    for r in REP:
        if 'OK' not in r[2]: print('BLOGAI',r)
    print('burbulai',len(REP),'kadrai',len(S)); json.dump([(round(s[0],2),round(s[1],2),s[2]) for s in S],open('an/S1.json','w'))
