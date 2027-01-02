"""Tema (Runway, sausio 2): 120,1 BPM, taktas 2,0 s nuo 0. Kiekvienas gabalas baigiasi takto pradžia – tiksliai ant juoko (kaip patikra_2/v13/garsas13.py)."""
import numpy as np,soundfile as sf,math
BAR=2*60/120.1*2
def tema(S,n,G_,lygis):
    """G_: (nuo, iki, garsumas, lėtas galas?); grąžina n taškų, vidutinis garsumas – lygis"""
    T,r=sf.read("/home/claude/ag/heist/garsai/tema_bolero.wav"); T=T if T.ndim==1 else T.mean(1); assert r==S; mu=np.zeros(n+S); pos=0.
    for a,b,g,l in G_:
        d=b-a; k=math.ceil((pos+d)/BAR-1e-6)*BAR
        if k>len(T)/S: k=math.ceil(d/BAR)*BAR
        o=k-d; x=T[int(o*S):int(o*S)+int(d*S)].copy(); q=int(.03*S); x[:q]*=np.linspace(0,1,q); q=int((.35 if l else .02)*S); x[-q:]*=np.linspace(1,0,q); i=int(a*S); mu[i:i+len(x)]+=x*g; pos=k; print("tema %.2f-%.2f nuo %.2f"%(a,b,o))
    return mu[:n]/np.sqrt(np.mean(mu[np.abs(mu)>1e-4]**2))*lygis
def garsas(f,S): x,r=sf.read("/home/claude/ag/heist/garsai/"+f); x=x if x.ndim==1 else x.mean(1); assert r==S; return x/np.abs(x).max()
