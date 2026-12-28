"""New Year 2027 "Stuck", sound v1 made in code (Tomas 12:27): tick before midnight, three blows each a tone higher, pop, rattle, boing, chime, four bars of Auld Lang Syne (traditional, 18th c.) on a toy horn cut off mid note, bonk, thunk, power-down. The living sounds (crowd, party horn, cork, sigh, rubber creak) come from Runway and are laid in by name if their files are in sfx/.   python3 ny_sound_v15.py <out.wav>"""
import sys, os, numpy as np, wave
SR, T = 48000, 8.5; N = int(SR * T); L = np.zeros(N + SR); R = np.random.RandomState(27)
def t_(d): return np.arange(int(SR * d)) / SR
def put(x, at, g=1.):
    i = int(at * SR); L[i:i + len(x)] += g * x[:len(L) - i]
def env(d, a=.004, k=6.): t = t_(d); return np.minimum(1, t / a) * np.exp(-k * t / d)
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.
    for i, v in enumerate(x): s = a * s + (1 - a) * v; y[i] = s
    return y
def noise(d): return R.uniform(-1, 1, int(SR * d))
def sweep(d, f0, f1, k=5.): t = t_(d); f = f1 + (f0 - f1) * np.exp(-k * t / d); return np.sin(2 * np.pi * np.cumsum(f) / SR)
def tick(hi): d = .05; return (np.sin(2 * np.pi * (2300 if hi else 1700) * t_(d)) * env(d, .0005, 14) + .5 * (noise(d) - lp(noise(d), 3000)) * env(d, .0005, 40))
def boom(k):                                                                              # a blow: dull thump and a rubber squeak, a tone higher each time
    d = .34; x = sweep(d, 95 * k, 48 * k) * env(d, .003, 7) + .5 * lp(noise(d), 500) * env(d, .002, 16); q = .13; t = t_(q); f = 520 * k * (1 + .9 * t / q) * (1 + .05 * np.sin(2 * np.pi * 38 * t)); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / q) ** .7; x[int(.03 * SR):int(.03 * SR) + len(s)] += .35 * s; return x
def step(): d = .09; return lp(noise(d), 380) * env(d, .004, 9)
def pop(): d = .16; return sweep(d, 620, 150, 9) * env(d, .001, 9) + .7 * (noise(d) - lp(noise(d), 1500)) * env(d, .0005, 30)
def rattle(): d = .11; x = noise(d); return (x - lp(x, 2500)) * env(d, .01, 5) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 55 * t_(d))))
def boing(): d = .5; t = t_(d); f = 240 + 190 * np.exp(-5 * t) * np.sin(2 * np.pi * 17 * t) + 60 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(d, .004, 5)
def chime(): d = .9; t = t_(d); return sum(a * np.sin(2 * np.pi * f * t) for f, a in ((1318.5, 1), (1760, .7), (2637, .5), (3520, .25))) * env(d, .002, 6) / 2.4
def horn(notes, cut):
    """a toy horn: buzzy, a little flat, with vibrato; the last note sags like a record stopped by hand"""
    out = []
    for i, (f, d) in enumerate(notes):
        t = t_(d); last = i == len(notes) - 1; ff = f * (1 + .012 * np.sin(2 * np.pi * 6 * t)) * (np.exp(-9 * np.maximum(0, t - (d - cut)) ** 1.0 / cut * .5) if last else 1); ph = 2 * np.pi * np.cumsum(ff) / SR
        x = sum(np.sin(n * ph) / n ** .8 for n in range(1, 9)); x = lp(x, 2600) * np.minimum(1, t / .012) * np.minimum(1, (d - t) / (.02 if not last else cut * .9)); out.append(x)
    return np.concatenate(out) / 3.2
def bonk(): d = .2; t = t_(d); return (np.sin(2 * np.pi * 410 * t) + .6 * np.sin(2 * np.pi * 655 * t)) * env(d, .001, 11) / 1.6 + .4 * lp(noise(d), 900) * env(d, .001, 30)
def thunk(): d = .38; return sweep(d, 120, 42, 8) * env(d, .002, 7) + .7 * lp(noise(d), 420) * env(d, .002, 14)
def down(): d = .62; t = t_(d); f = 70 + 420 * (1 - t / d) ** 2.2; ph = 2 * np.pi * np.cumsum(f) / SR; return lp(sum(np.sin(n * ph) / n for n in range(1, 6)), 1800) * np.minimum(1, t / .01) * (1 - t / d) ** .6 / 2.2
def whoosh(): d = .32; x = noise(d); return (x - lp(x, 1800)) * np.sin(np.pi * np.minimum(1, t_(d) / d)) ** .5 * np.exp(-4 * t_(d) / d)
# ---- the track (times are the film's)
for i in range(34):                                                                        # the clock: until she takes hold of him, and again once she has gone; 8.5 s is 17 half seconds, so the loop keeps time
    tt = i * .25
    if tt < 3.05 or tt >= 7.5: put(tick(i % 2 == 0), tt, (.30 if i % 2 == 0 else .20) * (1.5 if tt >= 7.5 else 1.))
L[:N] += .012 * lp(noise(T), 300)[:N] * 6                                                    # the room: a low hum under everything, so no part is dead silence
for (a, _), k in zip(((0.50, 0), (1.20, 0), (1.90, 0)), (1., 1.122, 1.26)): put(boom(k), a, .9)
for a in (2.42, 2.62, 2.82, 2.98): put(step(), a, .35)
if not os.path.exists("sfx/cork.wav"): put(pop(), 3.60, .9)
put(rattle(), 3.70, .45); put(rattle(), 3.86, .45); put(boing(), 4.02, .5)
put(whoosh(), 4.40, .5); put(chime(), 4.40, .35)
F4, G4, A4, C4, E4 = 349.23, 392.0, 440.0, 261.63, 329.63
put(horn(((C4, .16), (F4, .27), (E4, .09), (F4, .18), (A4, .34)), .20), 5.22, .40)                          # after the shout, so the words are heard;   # "Should auld acquaintance be for-": cut off at 6.25, as she lowers him
put(bonk(), 6.50, .8); put(thunk(), 7.35, 1.); put(down(), 7.37, .45)
for a in (7.72, 7.92, 8.12, 8.30): put(step(), a, .35 - .06 * (a - 7.72) / .2)
def lay(name, at, g):
    p = os.path.join("sfx", name + ".wav")
    if not os.path.exists(p): return
    w = wave.open(p); assert w.getframerate() == SR and w.getsampwidth() == 2; x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    put(x, at, g)
for name, at, g in (("creak", 3.10, 1.3), ("cork", 3.51, 1.3), ("crowd", 4.40, .55), ("sigh", 6.78, 1.7)): lay(name, at, g)   # the cork's crack is .09 s into its file; the creak is the take's .35-.87 s
L[:SR] += L[N:N + SR]; x = L[:N]; x = np.tanh(2.6 * x / np.abs(x).max()) / np.tanh(2.6) * .39                                 # tails that run past the end come round to the start; soft limit, peak -3 dB
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.repeat((x * 32767).astype(np.int16)[:, None], 2, 1).tobytes()); w.close()
