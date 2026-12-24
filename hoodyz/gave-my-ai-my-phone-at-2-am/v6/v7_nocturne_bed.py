import numpy as np, soundfile as sf, subprocess
fs=48000
f,_=sf.read('film.wav'); m,_=sf.read('noct.wav')
N=len(f); s=int(1.0*fs); m=m[s:s+N]
def db(x): return 10**(x/20)
# level: about 9 LU under the film; duck 5 dB under anything loud in the mix (voices, foley)
env=np.sqrt(np.convolve((f**2).mean(1),np.ones(int(.05*fs))/int(.05*fs),'same'))
duck=np.where(env>db(-30),db(-5),1.)
duck=np.convolve(duck,np.ones(int(.25*fs))/int(.25*fs),'same')
g=np.ones(N)*duck
# silent while she writes and her AI snatches (frames 350-368, before the safe cut)
a,b=int(350/30*fs),int(368/30*fs); r=int(.15*fs)
g[a:b]=0; g[a-r:a]*=np.linspace(1,0,r); g[b:b+r]*=np.linspace(0,1,r)
g[:int(.5*fs)]*=np.linspace(0,1,int(.5*fs)); g[-int(1.2*fs):]*=np.linspace(1,0,int(1.2*fs))
mrms=np.sqrt((m**2).mean()); frms=np.sqrt((f**2).mean())
k=frms/mrms*db(-11)
out=f+m*(g*k)[:,None]
sf.write('mix_noct.wav',out,fs,subtype='PCM_24')
