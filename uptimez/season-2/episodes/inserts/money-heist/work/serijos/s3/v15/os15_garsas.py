"""One Sip v15 garsas: v13 garsas + medžiagos šiugždesys, kai ji pakelia puodelį, + temos užtaktas į pradžią.  python3 os15_garsas.py OUT.wav"""
import sys,numpy as np,soundfile as sf
S="/home/claude/ag/heist/serijos/s3/"; a,r=sf.read(S+"v13/garsas.wav"); T_,rt=sf.read("/home/claude/ag/heist/garsai/tema_bolero.wav"); T_=T_ if T_.ndim>1 else np.stack([T_]*2,1); a=a if a.ndim>1 else np.stack([a]*2,1)
if rt!=r:
    from scipy.signal import resample_poly; from math import gcd; g=gcd(r,rt); T_=resample_poly(T_,r//g,rt//g)
n=515*r//30; a=a[:n]; BAR=int(2*60/120.1*2*r); L=int(.50*r); u=T_[BAR-L:BAR].copy(); rms=lambda x:np.sqrt((x**2).mean()); u*=10**(-27/20)/rms(u); k=int(.12*r); u[:k]*=np.linspace(0,1,k)[:,None]; a[n-L:n]+=u
rg=np.random.default_rng(5); m=int(.16*r); z=rg.normal(size=m); z=np.convolve(z,np.ones(9)/9,"same"); z*=np.sin(np.linspace(0,np.pi,m))**2; z*=10**(-30/20)/rms(z); i=int(16.72*r); a[i:i+m]+=z[:,None]
p=np.abs(a).max(); a=a*min(1,10**(-2.3/20)/p); a=a.mean(1); sf.write(sys.argv[1],a,r); print(r,len(a)/r,p)
