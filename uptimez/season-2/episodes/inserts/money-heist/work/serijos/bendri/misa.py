"""Bendras galutinis garsas 2, 3 ir 4 serijai: pirkti garsai (garsai/), gago motyvas, BANG ir suvedimas.
  P=Pirkti(S,n)            P.deti("G8_stalas",t,stipr,a,b,drive=1,nuo=False)  – gabalas a–b s; t – kada jo stipriausia vieta (nuo=True: kada jis prasideda)
  P.motyvas("motyvas_12",t,balsas)   4 dB tyliau už balso įrašą         P.bang(t)   baigti(...) – suveda, matuoja, rašo"""
import numpy as np,soundfile as sf,scipy.signal as sg,subprocess
GD="/home/claude/ag/heist/garsai/"; db=lambda x:20*np.log10(max(float(x),1e-9))
def rd_(f,S): x,r=sf.read(GD+f+".wav"); assert r==S; return x if x.ndim==1 else x.mean(1)
def rms(x,S,w): k=int(w*S); return np.sqrt(np.convolve(x*x,np.ones(k)/k,"same"))
class Pirkti:
    def __init__(s,S,n): s.S=S; s.gx=np.zeros(n); s.mx=np.zeros(n); s.bx=np.zeros(n); s.L=[]
    def _i(s,b,i,x):
        if i<0: x=x[-i:]; i=0
        x=x[:max(0,len(b)-i)]; b[i:i+len(x)]+=x
    def deti(s,f,t,g,a=0.,b=None,drive=1.,nuo=False):
        S=s.S; x=rd_(f,S); x=x[int(a*S):None if b is None else int(b*S)].copy(); x/=np.abs(x).max(); x=np.tanh(drive*x)/np.tanh(drive) if drive>1 else x; q=int(.004*S); x[:q]*=np.linspace(0,1,q); q=min(len(x)//3,int(.05*S)); x[-q:]*=np.linspace(1,0,q); p=0 if nuo else int(np.abs(x).argmax()); s._i(s.gx,int(t*S)-p,x*g); s.L.append((f,round(t,2)))
    def motyvas(s,f,t,balsas):
        S=s.S; x=rd_(f,S); v=rms(balsas,S,.3).max(); x=x*v*10**(-4/20)/rms(x,S,.3).max(); s._i(s.mx,int(t*S),x); s.L.append((f,round(t,2)))
    def bang(s,t): x=rd_("G1_bang",s.S); s._i(s.bx,int((t-.045)*s.S),x/np.abs(x).max())
def riba(a,S,c):
    e=np.abs(sg.resample_poly(a,4,1))[:len(a)*4].reshape(-1,4).max(1); g=np.minimum(1,c/np.maximum(e,1e-9)); w=int(.002*S); q_=np.lib.stride_tricks.sliding_window_view(np.pad(g,(w,w),constant_values=1),2*w+1).min(1); o=np.empty_like(q_); v=1.; k=np.exp(-1/(.06*S))
    for i,q in enumerate(q_): v=q if q<v else min(q,1-(1-v)*k); o[i]=v
    return a*np.convolve(o,np.ones(w)/w,"same")
def lufs(a,S,out):
    sf.write(out,a,S,subtype="PCM_24"); e=subprocess.run(["ffmpeg","-nostats","-i",out,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr.split("Summary:")[1]; return float(e.split("I:")[1].split("LUFS")[0]),float(e.split("Peak:")[1].split("dBFS")[0])
def baigti(out,S,N,fx,hx,mu,vo,P,rng,tikslas=-15.5):
    L=N; fx,hx,mu,vo,gx,mx,bx=(np.r_[q,np.zeros(max(0,L-len(q)))][:L] for q in (fx,hx,mu,vo,P.gx,P.mx,P.bx)); env=sg.sosfiltfilt(sg.butter(1,10,fs=S,output="sos"),np.abs(vo)).clip(0); e=np.clip(env/.08,0,1); duck=1-.6*e
    room=sg.sosfilt(sg.butter(2,(90,420),"band",fs=S,output="sos"),rng.normal(size=L)); room=room/np.abs(room).max()*.010; M_=mu*duck; G_=gx*(1-.25*e); rm=rms(M_,S,.06); rg=rms(G_,S,.06)
    for f,t in P.L:
        if f[0]!="G": continue
        i,j=int(max(0,t-.03)*S),int((t+.15)*S); d=db(rg[i:j].max())-db(rm[i:j].max()); d<6 and print("  TYLU",f,t,"virš muzikos %.1f dB"%d)
    m=fx*duck+hx*(1-.25*e)+G_+M_+vo+mx+room; z=int(.05*S); m[-z:]*=np.linspace(1,0,z); yra=np.abs(bx).max()>0
    if yra: b=np.abs(bx); b=sg.sosfiltfilt(sg.butter(1,12,fs=S,output="sos"),b).clip(0); m=m*(1-.7*np.clip(b/b.max()*1.6,0,1)); bx=np.tanh(2.*bx)/np.tanh(2.)
    g=1.; c=10**((-1.75 if yra else -2.3)/20)
    for _ in range(6): a=riba(m*g,S,10**(-6.2/20) if yra else c); a=riba(a+bx*c,S,c) if yra else a; I,Pk=lufs(a,S,out); g*=10**((tikslas-I)/20*(1.15 if yra else 1))
    print("LUFS",I,"virsune",Pk,"ilgis",round(len(a)/S,3)); return a
