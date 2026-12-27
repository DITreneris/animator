import paths as PT
import numpy as np,wave
B=.5262235;sr=48000;n=int(48*B*sr);t=np.arange(n)/sr;o=np.zeros(n);R=np.random.default_rng(3)
def put(at,x):i=int(at*sr);x=x[:n-i];o[i:i+len(x)]+=x
def env(d,k):q=np.arange(int(d*sr))/sr;return q,np.exp(-q*k)
def lp(x,w):return np.convolve(x,np.ones(w)/w,'same')
q,e=env(.25,28);put(23*B,(lp(R.normal(size=len(q)),9)*1.6+np.sin(2*np.pi*(120-180*q)*q))*e*.6)
def clang(at,g,fs,k=9):q,e=env(.8,k);put(at,sum(np.sin(2*np.pi*f*q+i)*np.exp(-q*i*3) for i,f in enumerate(fs))*e*g)
clang(23*B+.21,.10,(523,1187,1743,2630,3391));clang(25*B+.20,.13,(311,742,1290,2017,2950));clang(25*B+.42,.07,(350,820,1410,2203));q,e=env(.18,30);put(25*B+.20,R.normal(size=len(q))*e*.3)
Q=10**(-3.5/20)                                         # audit 14:30: both whooshes 3-4 dB down
def whoosh(at,d,g):m=int(d*sr);x=lp(R.normal(size=m),14)-lp(R.normal(size=m),60);put(at,x*np.sin(np.pi*np.arange(m)/m)**2*g*Q)
whoosh(13*B+.06,.32,.55);whoosh(34*B+.02,.36,.6)
for d in(0,.08,.21):whoosh(26.5*B+d,.14,.35)
def clunk(at,g=.35):q,e=env(.12,45);put(at,(np.sin(2*np.pi*170*q)+.5*np.sin(2*np.pi*940*q)+.4*R.normal(size=len(q)))*e*g)
clunk(8*B+.30);clunk(37*B+2.33,.45);clunk(44*B+.18,.25);clunk(44*B+1.55,.3);clang(37*B+1.99,.035,(2637,3951,5274),7)
for a,b,g in((6*B,8*B,.012),(13*B,14.6*B,.010),(19*B,20.6*B,.010),(21*B,23*B,.010),(37*B,38*B,.010),(44*B,44*B+1.2,.018)):
    m=(t>=a)&(t<b);w=np.sin(np.pi*(t[m]-a)/(b-a))**.5;f=190+14*np.sin(t[m]*9);o[m]+=g*w*np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))
for a,b,g in((6*B,8*B,.030),(14.5*B,15.5*B,.045),(21*B,23*B,.032)):      # the fan's motor, only behind the scenes; hard cut with the picture
    m=(t>=a)&(t<b);q=t[m]-a;nz=lp(R.normal(size=m.sum()),40)*4;h=np.sin(2*np.pi*100*q)+.6*np.sin(2*np.pi*200*q)+.35*np.sin(2*np.pi*300*q)+nz;o[m]+=g*h*(1+.35*np.sin(2*np.pi*23*q))*np.clip(np.minimum(q,(b-a)-q)/.006,0,1)
w=wave.open(PT.W+'sfx3.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes());w.close()
