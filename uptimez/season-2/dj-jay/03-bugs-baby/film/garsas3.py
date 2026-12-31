from scipy.signal import butter,sosfilt,resample_poly
q=48000; n=int(round(END*FPS)/FPS*q); subprocess.run(['ffmpeg','-y','-v','error','-i',keliai3.L3+'Bugs_Baby_FINAL.mp4','-vn','-ac','1','-ar','48000',O3+'out/bugs.wav'],check=True); m_=sf.read(O3+'out/bugs.wav')[0]
rg_=np.random.default_rng(7); tt=lambda d:np.arange(int(d*q))/q; bp=lambda x,a,b:sosfilt(butter(2,(a,b),'band',fs=q,output='sos'),x); ph=lambda f:2*np.pi*np.cumsum(f)/q
vo=np.zeros(n+q*2); fx=np.zeros(n+q*2)
for k,a in A.items(): v=resample_poly(V[k],2,1)*(.55 if k=='aah' else 1.12 if k in('dont','going') else 1); i=int(a*q); vo[i:i+len(v)]+=v
def pt(t,x,db): x=x/(np.abs(x).max()+1e-9)*10**(db/20); i=max(0,int(t*q)); fx[i:i+len(x)]+=x
pop=lambda f=520:(lambda t:np.sin(ph(f*(1+1.2*np.exp(-t*60))))*np.exp(-t*34)*np.minimum(1,t/.002))(tt(.12))
sw=lambda d,a,b:bp(rg_.standard_normal(int(d*q)),a,b)*np.sin(np.pi*tt(d)/d)**2
def dun(): t=tt(.26); return np.sin(ph(62+85*np.exp(-t*38)))*np.exp(-t*16)+.35*bp(rg_.standard_normal(len(t)),180,1500)*np.exp(-t*34)
def boing(d=.5,f0=170,f1=430): t=tt(d); f=f0+(f1-f0)*t/d+30*np.sin(2*np.pi*13*t); return (np.sin(ph(f))+.35*np.sin(2*ph(f)))*np.exp(-t*4.5)*np.minimum(1,t/.004)
clk=lambda:sum(np.sin(2*np.pi*f*tt(.09))*np.exp(-tt(.09)*d) for f,d in ((2300,70),(3650,95),(1180,60)))+.5*bp(rg_.standard_normal(int(.09*q)),1500,7000)*np.exp(-tt(.09)*120)
for a_ in (.02,.24): pt(a_,sw(.18,1800,5200),-27)
pt(.5,clk(),-19); pt(JU+.02,boing(.55,190,520),-13); pt(JU+.42,dun(),-19)
for a_ in (tSw+.35,tSw+.65): pt(a_,sw(.18,1800,5200),-29)
pt(tM-.08,clk(),-21); pt(tV+.58,dun(),-15); pt(tV+.6,clk(),-19)
for j in range(5): pt(t5+.05*j+.02,pop(420+90*j),-17)
pt(tZm,sw(.5,200,1600),-19); pt(tSw,dun(),-16)
t=tt(.55); f=560*np.exp(-t*1.9); pt(tSw+.8,(np.sin(ph(f))+.25*np.sin(2*ph(f)))*np.minimum(1,t/.02)*np.exp(-t*3),-19)
pt(tV+1.22,sw(.16,300,2200),-18); pt(tW,dun(),-15); pt(tSh+.02,boing(.32,240,560),-17); pt(tSh+.5,pop(900),-15)
pt(tZ5+.05,sw(.55,200,1500),-18); pt(tS5,bp(rg_.standard_normal(int(.14*q)),900,7000),-24)
for a_ in (tZ5+.45,tZ5+.85): pt(a_,sw(.18,1800,5200),-28)
for a_ in (tG+.24,tG+.45): pt(a_,sw(.12,150,900),-22)
pt(tC+.3,sw(.2,500,3500),-22)
for k in (6,12,18): pt(tK+k/24,dun(),-10)
_w=tCU
while _w<tST-.1: pt(_w,dun(),-19); pt(_w+.05,sw(.14,300,1800),-24); _w+=1/3.1
pt(tST,dun(),-12); pt(tCV,sw(.12,400,3000),-20)
for j,a_ in enumerate((tK+6/24,tK+18/24,tO+.1,tO+.28)): t=tt(.24); f=(760-120*j)*np.exp(-t*4.2); pt(a_+.02,(np.sin(ph(f))+.3*np.sin(2*ph(f)))*np.exp(-t*9)*np.minimum(1,t/.004),-16)
mu=np.zeros(n); I=lambda x:int(x*q); LC_=len(m_); c0=I(tC); cB=I(tB)
for a,b,s in ((0,c0,-tC),(c0,cB,0.),(cB,n,None)):                 # daina: iki klipo – jos pačios galas, nuo tB – šuolis per taktą
    idx=np.arange(a,b)-c0 if s is not None else np.arange(a,b)-cB+I(CB); mu[a:b]=m_[idx%LC_]
xf=480; r_=np.linspace(0,1,xf); mu[cB:cB+xf]=mu[cB:cB+xf]*r_+m_[(np.arange(xf)+cB-c0)%LC_]*(1-r_)
P_t=[(0,.0),(1.0,.0),(1.6,.10),(t1,.13),(tC-.12,.13),(tC,1.),(tZm,1.),(tSw,.8),(tSw+.4,.34),(tM,.2),(tV,.12),(tBs-.1,.12),(tBs,.2),(tW-.03,.2),(tW+.02,.0),(END,0.)]
lev=np.interp(np.arange(n)/q,[a for a,_ in P_t],[b for _,b in P_t]); x=vo[:n]*1.15+mu*lev*.62+fx[:n]; x[:240]*=np.linspace(0,1,240); x[-960:]*=np.linspace(1,0,960); sf.write(O3+'out/g_r.wav',x,q)
subprocess.run(['ffmpeg','-y','-v','error','-i',O3+'out/g_r.wav','-af','loudnorm=I=-16:TP=-2:LRA=11:linear=true','-ar','48000',O3+'out/g.wav'],check=True); z_1=sf.read(O3+'out/g.wav')[0]; print('garsas',len(z_1)/q,'pikas',np.abs(z_1).max())
