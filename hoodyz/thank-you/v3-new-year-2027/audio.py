"""The sound of the New Year film: v2's own mix script, run as it is, with two changes (31 Dec, from the reviews):
1  Tomas's own take "You useless toaster!" is pushed: compressed, a little drive and presence and louder; "I remember." is 1.2 dB up so it keeps its place.
2  a very quiet room tone under everything, so no moment is digital zero (v2: 1 s at 13.05 s). It is far under every line.
Writes fin.wav (48 kHz stereo, -14 LUFS). `plain` as argument: v2's mix unchanged, to prove the rebuild."""
import os, sys, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); V2 = os.path.join(HERE, '..', 'v2'); PLAIN = 'plain' in sys.argv; OUT = os.path.join(HERE, '_mix.wav')
s = open(os.path.join(V2, 'audio.py')).read()
def r(a, b):
    global s
    assert s.count(a) == 1, a; s = s.replace(a, b)
r("wave.open('mix.wav','wb')", f"wave.open({OUT!r},'wb')")
if not PLAIN:
    r("add(vo,t,x/np.abs(x).max(),.85)", "add(vo,t,push(x) if n=='g2' else x/np.abs(x).max()*(1.15 if n=='t1' else 1),.85)")
    r("out=np.tanh(out)/np.abs(np.tanh(out)).max()*.9", "out=np.tanh(out)/np.abs(np.tanh(out)).max()*.9+room(N)")
def push(x):
    sr = 44100; x = x / np.abs(x).max(); X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / sr)
    x = np.fft.irfft(X * (1 + .6 * np.exp(-(np.log2(np.maximum(fr, 1) / 2800) / .8) ** 2)) * (fr > 90), len(x))      # presence round 2.8 kHz
    w = int(.012 * sr); e = np.sqrt(np.convolve(x * x, np.ones(w) / w, 'same')) + 1e-4; g = np.minimum(1, (.16 / e)) ** .6        # 2.5:1 over -16 dB
    g = np.convolve(g, np.ones(w) / w, 'same'); x = np.tanh(1.25 * x * g / np.abs(x * g).max()); return x / np.abs(x).max() * .97
def room(n):
    z = np.random.default_rng(27).standard_normal(n); Z = np.fft.rfft(z); fr = np.fft.rfftfreq(n, 1 / 44100); z = np.fft.irfft(Z / (1 + (fr / 500) ** 2), n); return z / np.sqrt((z * z).mean()) * 10 ** (-50 / 20)
exec(compile(s, os.path.join(V2, 'audio.py'), 'exec'), {'__file__': os.path.join(V2, 'audio.py'), '__name__': 'mix', 'push': push, 'room': room})
subprocess.run(['bash', os.path.join(V2, 'master.sh'), OUT, os.path.join(HERE, 'fin.wav')], check=True, cwd=HERE); os.remove(OUT)
