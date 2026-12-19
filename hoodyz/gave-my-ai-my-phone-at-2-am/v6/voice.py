"""Generate an alternate hushed delivery from the bundled dry Hoody recording."""
import wave
import numpy as np
fs=48000
def read(path):
    with wave.open(path,'rb') as w:
        assert w.getframerate()==fs and w.getnchannels()==1
        return np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(np.float64)/32768
def write(path,a):
    a=.80*a/(np.abs(a).max()+1.e-10)
    with wave.open(path,'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(fs)
        w.writeframes((a*32760).astype('<i2').tobytes())
def hushed(src,breathy,rate):
    # Re-excite the vocal-tract envelope with air in 8 ms steps. Leave sibilants distinct.
    rand=np.random.default_rng(3535)
    n=1920
    hop=n//5
    sig=np.pad(src,(n,n))
    air=rand.normal(size=len(sig))
    out=np.zeros_like(sig)
    win=np.sqrt(np.hanning(n)*2*hop/n)
    hz=np.fft.rfftfreq(n,1/fs)
    kernel=np.exp(-.5*((np.arange(-24,25))/4.3)**2)
    kernel/=kernel.sum()
    sh=np.interp(hz,[0,100,200,350,480,750,1200,2400,4800,6000,7500,8450,24000],[0,.04,.3,.56,.77,.94,1.10,1.30,1.35,1.34,.9,.03,0])
    for i in range(0,len(sig)-n,hop):
        x=sig[i:i+n]*win
        spec=np.fft.rfft(x)
        power=abs(spec)**2
        env=np.sqrt(np.convolve(power,kernel,mode='same'))
        p=np.fft.rfft(air[i:i+n]*win)*env*sh
        p*=np.sqrt(np.sum(power)/(np.sum(abs(p)**2)+1e-8))
        r=breathy*min(1.0,1.4*np.sum(power[1:75])/(np.sum(power)+1e-9)+.12)
        out[i:i+n]+=win*np.fft.irfft(p*r+spec*(1-r)**.77,n)
    out=out[n:-n]
    # Short pickup, a hurried middle and an inflection that falls on "again".
    u=np.arange(len(src))/fs
    volume=np.interp(u,[0,.09,.19,.28,.4,.7,.84,1.,1.15,1.3,1.43,1.61,1.74,1.88,1.95],[.92,1.14,1.1,1.08,.88,.79,1.22,1.32,1.03,1.17,1.12,1.,.98,.65,0])
    speed=np.interp(u,[0,.11,.26,.4,.56,.67,.85,.98,1.1,1.25,1.43,1.56,1.7,1.83,1.97],[1.10,1.145,1.08,1.10,1.09,1.12,1.225,1.14,1.12,1.12,1.16,1.18,1.105,1.035,1.0])
    source=np.cumsum(1/(rate*speed))
    a=np.interp(np.arange(int(source[-1])),source,out*volume)
    return a
if __name__=='__main__':
    write('hushed.wav',hushed(read('hoody_rms.wav'),.61,1.00))
