import paths as PT
import numpy as np,subprocess,sys
sr=48000;S=PT.SONG;n=606*sr//24;X=int(float(sys.argv[1])*sr) if len(sys.argv)>1 else int(.12*sr)
def rd(p,*a):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,*a,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
s=rd(S);a=int(24.332*sr);x=s[a:a+n].copy();pre=s[a-X:a];k=np.linspace(0,1,X)[:,None];tail=x[-X:].copy()
print('corr tail/pre',np.corrcoef(tail.mean(1),pre.mean(1))[0,1])
x[-X:]=tail*np.cos(k*np.pi/2)+pre*np.sin(k*np.pi/2)
f=rd(PT.W+'sfx3.wav');f=f[:n];x[:len(f)]+=f
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-c:a','pcm_f32le',PT.W+'m3.wav'],input=np.r_[x,x,x].astype(np.float32).tobytes())
def lufs(fl):
    e=subprocess.run(['ffmpeg','-hide_banner','-i',PT.W+'m3.wav','-af',fl+'ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[-1];print(' '.join(e.split()));return float(e.split('I:')[1].split()[0])
g=-15
g-=lufs('')
for _ in range(2):
    fl=f'volume={g:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=0,';g+=-15-lufs(fl)
y=rd(PT.W+'m3.wav','-af',fl[:-1])[n:2*n];np.save(PT.W+'mix.npy',y)
d=np.abs(np.diff(y[:,0]));print('seam jump',abs(y[0]-y[-1]),'typ 99%',np.percentile(d,99),'max',d.max())
r=lambda z:20*np.log10(np.sqrt((z**2).mean()));print('lvl end/start 100ms',r(y[-4800:]),r(y[:4800]))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-',PT.W+'mix.wav'],input=y.astype(np.float32).tobytes())
