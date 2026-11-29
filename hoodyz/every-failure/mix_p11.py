"""Every Failure mix p11 (Tomas, 29 Nov: voice C, a touch softer): the motto and "Success!" get a light synthetic layer
(vo/tomas/*_c2.wav: 75 % his voice + 38 % a monotone robotised copy, mild compression, a short echo); Ta-da!, Whoa! and Oof stay human. mix_p10.py untouched.

p10 notes: Every Failure mix p10: mix p9 + the music bed (music_p10.py), ducked under every line and cut for the push-in silence. mix_p9.py untouched.

p9 notes: Every Failure mix p9 (29 Nov): Tomas's guru takes (recordings 67-72, cut to vo/tomas/g_*.wav and g2_*.wav), his old Whoa! and Oof,
MY AI's "We did it!" in Kokoro (bm_george, as the series' robot), effects synthesised with numpy. Cues are film frames of p9
(340 frames); tails wrap across the loop. Writes mix_p9.wav (mono 48 kHz, exactly NF frames)."""
import os, sys, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
NF = 340; SR = 48000; N = NF * SR // 30
rng = np.random.default_rng(29)
vo = np.zeros(N); fx = np.zeros(N); amb = np.zeros(N); ef = np.zeros(N)
T = lambda d: np.arange(int(d * SR)) / SR
f = lambda n: n / 30
def add(buf, t, x, g=1.0):
    i = int(t * SR) % N; n = len(x); end = min(N, i + n); buf[i:end] += x[:end - i] * g
    if i + n > N: buf[:i + n - N] += x[end - i:] * g
def lp(x, fc):
    from scipy.signal import lfilter
    a = np.exp(-2 * np.pi * fc / SR); return lfilter([1 - a], [1, -a], x)
def hp(x, fc): return x - lp(x, fc)
def loadr(p, db):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x[:, 0]
    if sr != SR: import scipy.signal as S; x = S.resample_poly(x, SR, sr)
    v = x[np.abs(x) > np.abs(x).max() * .05]; return x * 10 ** (db / 20) / np.sqrt(np.mean(v ** 2))
TOM = lambda n: f'vo/tomas/{n}.wav'

amb += lp(rng.standard_normal(N), 400) * .03                                   # desert wind
def thud(w):
    t = T(.45); return (np.sin(2 * np.pi * (55 + 30 * w) * t * (1 - .5 * t)) * np.exp(-t * 9) + lp(rng.standard_normal(len(t)), 900) * np.exp(-t * 22) * .6) * (.5 + .5 * w)
def tick(fq=2400, g=.5): t = T(.06); return (np.sin(2 * np.pi * fq * t) * np.exp(-t * 90) + lp(rng.standard_normal(len(t)), 6000) * np.exp(-t * 120) * .5) * g
def whoosh(d=.35): t = T(d); return lp(rng.standard_normal(len(t)), 2500) * np.sin(np.pi * t / d) ** 2 * 1.4
def crack(d=.5):
    t = T(d); n = hp(rng.standard_normal(len(t)), 1500); env = np.zeros(len(t))
    for k in rng.uniform(0, d * .8, 14): i = int(k * SR); env[i:i + 400] += np.exp(-np.arange(min(400, len(t) - i)) / 60)
    return n * env * .8 + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 6) * .3
def rumble(d=1.4): t = T(d); return lp(rng.standard_normal(len(t)), 250) * np.sin(np.pi * t / d) * 2.2
def click(): t = T(.08); return hp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 120) * 1.2 + np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 200) * .4
def spragt(): return np.concatenate([click(), np.zeros(int(.05 * SR)), click() * .7])        # a phone camera: shutter, two clicks
def ding(): t = T(1.0); return sum(np.sin(2 * np.pi * f0 * t) * np.exp(-t * 3) / (j + 1) for j, f0 in enumerate((1318, 1975, 2637)))
def pop(): t = T(.12); return np.sin(2 * np.pi * (600 + 2400 * t) * t) * np.exp(-t * 30) * .6
def beep(fq): t = T(.07); return np.sin(2 * np.pi * fq * t) * np.exp(-t * 30) * .25

# the montage: FAIL heavy and cracking the wall, then a faster patter, BROKE a soft knock at his feet
add(fx, f(36), thud(1.0), .95); add(fx, f(36) + .05, crack(.35), .4)
for n_ in (50, 61, 69, 76, 88): add(fx, f(n_), thud(.45), .55)
for n_ in (26, 44, 56, 65, 72, 84): add(fx, f(n_), whoosh(.2), .25)                     # each throw
add(fx, f(82), tick(1400, .4))
# the robot trots past during "Success!" (n 136-160), catches the medal (ding), the label pops, the selfie
for n_ in range(136, 161, 3): add(fx, f(n_), beep(1100 + 200 * (n_ % 2)), .4)
add(fx, f(156), whoosh(.4), .35); add(fx, f(167), ding(), .35); add(fx, f(164), pop(), .5)
add(fx, f(172), spragt(), .6)
# he grabs BROKE (scrape), jumps (whoosh), lands (thud + a creak), FAIL gurgles, her photo, the break, the collapse
t = T(.25); add(fx, f(210), lp(rng.standard_normal(len(t)), 1800) * np.exp(-t * 8) * .6)
add(fx, f(222), whoosh(.3), .5); add(fx, f(230), thud(.9), .9)
t = T(.4); add(fx, f(232), np.sin(2 * np.pi * (180 - 80 * t) * t) * np.exp(-t * 5) * .35)                  # the creak
add(fx, f(234), crack(.35), .5); add(fx, f(238), spragt(), .6)
add(fx, f(248), crack(.6), 1.0); add(fx, f(248), rumble(1.4), .9)
for k, n_ in enumerate((256, 262, 270)): add(fx, f(n_), thud(.5 - .12 * k), .5)                          # stones hitting the bottom
add(fx, f(261), tick(900, .5))                                                                              # his stumble
# the robot hauls FAIL up (strain beeps), throws it (whoosh), he catches it (thud)
for n_ in range(272, 286, 4): add(fx, f(n_), beep(500 + 40 * (n_ % 8)), .8)
add(fx, f(286), whoosh(.4), .5); add(fx, f(298), thud(.8), .8)
add(fx, f(310), spragt(), .7)                                                                               # her last photo

# voices
HV = [('g2_every_b_c2', .05, -17), ('g2_builds_c2', 1.5, -16), ('g2_success_tail_c2', 2.37, -18), ('g_success_b_c2', 3.75, -16), ('g2_tada', 7.40, -16)]   # recordings 70-71 for the motto and Ta-da
for name, t0, db in HV: add(vo, t0, loadr(TOM(name), db))
add(vo, 5.7, loadr('vo/ai_wedidit.wav', -17))
for name, t0, db in [('e_whoa', f(252), -17), ('e_oof', f(298) + .02, -18)]: add(ef, t0, loadr(TOM(name), db))

duck = np.convolve(np.abs(vo) > .02, np.ones(int(.15 * SR)) / int(.15 * SR), 'same')
mus, _ = sf.read('music_p10.wav'); MG = float(os.environ.get('MUSIC_GAIN', '.22'))
mix = vo + ef + fx * .7 * (1 - .7 * np.clip(duck, 0, 1)) + amb * (1 - .5 * np.clip(duck, 0, 1)) + mus * MG * (1 - .6 * np.clip(duck, 0, 1))
s0, s1 = int(f(181) * SR), int(f(200) * SR); w = np.ones(s1 - s0) * .15; w[:600] = np.linspace(1, .15, 600); w[-1200:] = np.linspace(.15, 1, 1200)
mix[s0:s1] *= w                                                                                              # the push-in: near silence
mix = mix / np.abs(mix).max() * .9
sf.write('mix_p11.wav', mix, SR); print('mix ok', len(mix) / SR, 's')
json_lines = [dict(name='h_every', start=.05, dur=1.6, text='Every failure'), dict(name='h_builds', start=1.45, dur=2.15, text='builds success'),
              dict(name='h_success', start=3.75, dur=1.9, text='Success'), dict(name='ai_wedidit', start=5.7, dur=.9, text='We did it'),
              dict(name='h_tada', start=7.4, dur=1.1, text='Ta-da')]
import json; json.dump(json_lines, open('lines_p9.json', 'w'), indent=1)
