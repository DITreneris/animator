from scipy.signal import butter,sosfilt,resample_poly
q=48000; n=int(END*q); subprocess.run(['ffmpeg','-y','-v','error','-i',J2+'local/Bug_in_My_Sobriety_FINAL_1080.mp4','-vn','-ac','1','-ar','48000',O+'bug.wav'],check=True); m_=sf.read(O+'bug.wav')[0]; LC_=int(606/24*q); m_=np.concatenate([m_[:LC_],m_[:LC_],m_[:LC_]])
rg_=np.random.default_rng(5); tt=lambda d:np.arange(int(d*q))/q; bp=lambda x,a,b:sosfilt(butter(2,(a,b),'band',fs=q,output='sos'),x); lp=lambda x,a:sosfilt(butter(2,a,'low',fs=q,output='sos'),x); ph=lambda f:2*np.pi*np.cumsum(f)/q
vo=np.zeros(n+q*2); fx=np.zeros(n+q*2)
for k,a in A.items(): v=resample_poly(V[k],2,1); i=int(a*q); vo[i:i+len(v)]+=v
def pt(t,x,db): x=x/(np.abs(x).max()+1e-9)*10**(db/20); i=max(0,int(t*q)); fx[i:i+len(x)]+=x
def cik(p=1.):                                                      # geležtės praslysta, tada susikerta
    t=tt(.075); a=bp(rg_.standard_normal(len(t)),3200,9500)*(t/.075)**1.6; u=tt(.2); b=(np.sin(2*np.pi*3150*p*u)+.8*np.sin(2*np.pi*4720*p*u)+.5*np.sin(2*np.pi*6310*p*u)+.35*np.sin(2*np.pi*1580*p*u))*np.exp(-u*30)+1.3*bp(rg_.standard_normal(len(u)),1500,8000)*np.exp(-u*120); return np.concatenate([a*.55/np.abs(a).max(),b/np.abs(b).max()])
for x,p in zip(SNIP,TON): pt(x-.075,cik(p),-13 if x==SE else -8.5)
pop=lambda f=520:(lambda t:np.sin(ph(f*(1+1.2*np.exp(-t*60))))*np.exp(-t*34)*np.minimum(1,t/.002))(tt(.12))
for j,(a,b,p) in enumerate(CUTS): pt(a+.15,pop(480+90*j),-20)
pt(SN0+.03,pop(430),-20); pt(tB1+.38,pop(240),-22)
for k_ in('Those',): pass
for a in(A['eyes']-.05,A['dress']-.05):                          # žvaigždutės
    for j,f in enumerate((1568,2093,2637)): t=tt(.28); pt(a+.05*j,np.sin(2*np.pi*f*t)*np.exp(-t*14)*np.minimum(1,t/.003),-27)
for j in range(4): t=tt(.05); pt(tP+.08+.2*j,pop(180-14*j),-27)
t=tt(.9); f=np.linspace(980,300,len(t))*(1+.05*np.sin(2*np.pi*5*t)); pt(SL+.58,(np.sin(ph(f))+.2*np.sin(2*ph(f)))*np.minimum(1,t/.05)*np.minimum(1,(.9-t)/.15),-23)      # lapelis krenta
for j,c in enumerate(CN): t=tt(.24); f=(820-130*j)*np.exp(-t*4.2); pt(c,(np.sin(ph(f))+.3*np.sin(2*ph(f)))*np.exp(-t*9)*np.minimum(1,t/.004),-17)
t=tt(.16); pt(tG+.32,bp(rg_.standard_normal(len(t)),2600,8000)*(t/.16)**.7*np.minimum(1,(.16-t)/.02),-19)      # žirklės praveriamos
t=tt(.4); pt(tZ+.02,bp(rg_.standard_normal(len(t)),500,2600)*np.sin(np.pi*t/.4)**2,-27)
mu=np.zeros(n); i0=int((OFF%(606/24))*q); mu[:]=m_[i0:i0+n]; gt=np.zeros(n); IT=lambda x:int(x*q)
lev=np.full(n,.42); e=np.convolve(np.abs(vo[:n]),np.ones(9600)/9600,'same'); lev=np.where(e>.010,.19,.42); lev[IT(tC):IT(tE)]=1.0; lev[IT(tP):IT(tS)]=.55; lev[IT(A['eyes']+ln('eyes')):IT(tFE)]=1.0; lev[IT(A['dress']+ln('dress')):IT(tA)]=1.0; lev[IT(tJ)-2000:IT(t1)-2000]=0; lev[IT(SL)-1200:]=0; lev[IT(tBl)-1500:IT(tK1)+1500]=0
lev=np.convolve(np.pad(lev,1440,'edge'),np.ones(2881)/2881,'valid')[:n]; lev[IT(SL):]=0; lev[:960]*=np.linspace(0,1,960)
w=sf.read(J1+'jingle/dj_jay_he_plays.wav')[0][int(.43*q):]; w=w[:IT(t1-tJ)].copy(); w[-3600:]*=np.linspace(1,0,3600); w*=10**(-17/20)/np.sqrt((w**2).mean()); jg=np.zeros(n); jg[IT(tJ):IT(tJ)+len(w)]=w
x=vo[:n]*1.05+mu*lev+fx[:n]+jg; g_=10**((-16.3-0)/20); sf.write(O+'f2_r.wav',x,q)
subprocess.run(['ffmpeg','-y','-v','error','-i',O+'f2_r.wav','-af','loudnorm=I=-16:TP=-2:LRA=11:linear=true','-ar','48000',O+'f2.wav'],check=True)
z_=sf.read(O+'f2.wav')[0]; print('garsas',len(z_)/q,'pikas',round(np.abs(z_).max(),2))
