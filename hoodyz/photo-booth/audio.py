"""Photo Booth sound (13 Dec; Tomas: lock and go to sound, A). Mono 48 kHz mix.wav for ../thank-you/v2/master.sh.
Everything is placed on the film's frames (film.py) and added modulo the loop length, so the sound loops with the
picture: a tail that runs past frame 497 lands at the start. Voices: vo/ (voices.py). Effects and music: synthesized here.
Sound carries the hand-overs the cold viewers missed (Tomas A): a whoosh each way. Eva is silent (Tomas 13 Dec). Writes mix.wav and lines.json (the spoken lines, for qa.py)."""
import os, json, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SR = 48000; NF = 498; D = NF / 30; N = int(round(D * SR)); rng = np.random.default_rng(7)
mus, fx, vo = np.zeros(N), np.zeros(N), np.zeros(N)
def add(buf, t, x, g=1.0):
    idx = (int(round(t * SR)) + np.arange(len(x))) % N; np.add.at(buf, idx, x * g)
fr = lambda f: f / 30                                                       # a frame -> seconds
T = lambda d: np.arange(int(d * SR)) / SR
env = lambda t, a=.003, dec=8: np.minimum(t / a, 1) * np.exp(-t * dec)
def tone(f, d, dec=8, kind='sine'):
    t = T(d); ph = 2 * np.pi * f * t
    w = np.sin(ph) if kind == 'sine' else np.sign(np.sin(ph)) * .6 if kind == 'sq' else (2 * ((f * t) % 1) - 1) * .5
    return w * env(t, dec=dec)
def sweep(a, b, d, dec=3, kind='sine'):
    t = T(d); f = np.geomspace(a, b, len(t)); ph = np.cumsum(f) / SR * 2 * np.pi
    return (np.sin(ph) if kind == 'sine' else np.sign(np.sin(ph)) * .5) * env(t, .01, dec)
def noise(d, dec=10, lp=None):
    x = rng.standard_normal(int(d * SR)) * env(T(d), .005, dec)
    if lp:                                                                  # one-pole low-pass, cut-off in Hz
        a = np.exp(-2 * np.pi * lp / SR); y = np.zeros_like(x); acc = 0.0
        for i, v in enumerate(x): acc = (1 - a) * v + a * acc; y[i] = acc
        x = y / (np.abs(y).max() + 1e-9)
    return x
def M(*xs):                                                                 # sum sounds of different lengths
    n = max(len(x) for x in xs); y = np.zeros(n)
    for x in xs: y[:len(x)] += x
    return y
def lp_sweep_noise(d, f0, f1, dec=4):                                       # a swish: noise through a moving low-pass
    x = rng.standard_normal(int(d * SR)); fs = np.geomspace(f0, f1, len(x)); y = np.zeros_like(x); acc = 0.0
    for i, v in enumerate(x):
        a = np.exp(-2 * np.pi * fs[i] / SR); acc = (1 - a) * v + a * acc; y[i] = acc
    y /= np.abs(y).max() + 1e-9; t = T(d); return y * np.sin(np.pi * np.minimum(t / d, 1)) ** 1.5 * np.exp(-t * dec * .2)

# ---------------- music: a light pluck bed, 8 bars of 4 beats on the loop's length (seamless by construction)
BEAT = D / 32; mid = lambda n: 440 * 2 ** ((n - 69) / 12)
CH = [(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [57, 60, 65]), (43, [55, 59, 62])] * 2     # C  Am  F  G
for b in range(32):
    root, tri = CH[b // 4]; t = b * BEAT
    add(mus, t, tone(mid(root - 12 if b % 2 == 0 else root), BEAT * .9, 7), .30)                  # bass
    for j, n in enumerate(tri):                                                                    # a broken chord, plucked
        add(mus, t + j * BEAT / 4, tone(mid(n + 12), BEAT * .7, 11, 'saw'), .10)
    if b % 2: add(mus, t, noise(.05, 70), .025)                                                    # a soft brush
    add(mus, t, tone(60, .12, 30), .22 if b % 4 == 0 else .12)                                     # a soft kick

# ---------------- effects (frame times from film.py)
add(fx, fr(9), M(tone(180, .18, 18), noise(.06, 60) * .4), .55)                        # the elbow: a wooden bonk
add(fx, fr(12), sweep(700, 180, .35, 6), .22); add(fx, fr(12), lp_sweep_noise(.35, 3000, 400), .25)   # he flies out
for f in (22, 80, 140):                                                              # the shutter + the flash's whine
    add(fx, fr(f), noise(.03, 120), .5); add(fx, fr(f) + .07, noise(.04, 90), .4); add(fx, fr(f), sweep(2500, 5200, .35, 8), .06)
add(fx, fr(58), sweep(200, 900, .42, 2, 'sq'), .10)                                  # the neck telescopes up: zzzip
for k in range(6): add(fx, fr(58) + k * .065, noise(.02, 150), .12)                  # its ratchet
add(fx, fr(110), noise(.03, 140), .3)                                                # the claw clacks shut on the drape
add(fx, fr(116), lp_sweep_noise(.55, 600, 4000), .3)                                 # the curtain: a long swish
add(fx, fr(157), sweep(500, 1300, .12, 20), .14)                                     # the date bubble pops in
t = T(.45); add(fx, fr(158), (np.sign(np.sin(2 * np.pi * 95 * t)) * .5 + .3 * rng.standard_normal(len(t))) * np.sin(np.pi * t / .45) * .5, .18)   # printer whirr
add(fx, fr(200), lp_sweep_noise(.3, 500, 1500), .12)                                 # the curtain as he steps out
add(fx, fr(37), M(tone(140, .12, 25), noise(.04, 80) * .4), .40)                     # 4A: his hand slaps the bench's edge
add(fx, fr(40), sweep(180, 320, .25, 6), .10); add(fx, fr(44), M(tone(100, .15, 18), noise(.05, 70) * .3), .35)   # he heaves up, lands
for f_ in (458, 462, 466): add(fx, fr(f_), noise(.05, 70, lp=1500), .22)              # 4A: his three steps to the door
t = T(.4); add(fx, fr(457), np.sin(2 * np.pi * 70 * t) * (.5 + .5 * np.sin(2 * np.pi * 18 * t)) * np.sin(np.pi * t / .4), .08)   # MY AI rolls after
add(fx, fr(464), sweep(240, 700, .22, 5), .12)                                       # both hop for the door
for f_ in (23, 473): add(fx, fr(f_), M(sweep(400, 1400, .1, 14), tone(1400, .12, 18) * .5), .20)   # 5A: the label pops
add(fx, fr(243), noise(.04, 90, lp=2500), .18)                                       # the insert: both pinch the strip (paper)
add(fx, fr(249), lp_sweep_noise(.18, 800, 6000), .55); add(fx, fr(249), sweep(300, 1200, .18, 10), .12)   # THE SNATCH (the insert's yank, 13 Dec)
add(fx, fr(298), sweep(800, 1600, .3, 6), .07)                                       # the magnifier slides in
add(fx, fr(314), M(tone(1568, .3, 9), tone(2093, .3, 9) * .6), .10)                    # ...ding, on the thumb
add(fx, fr(333), noise(.04, 90, lp=2500), .18)                                       # the insert: both pinch it
add(fx, fr(337), lp_sweep_noise(.24, 6000, 800), .55); add(fx, fr(337), sweep(1200, 300, .2, 10), .12)   # she yanks it back (13 Dec)
add(fx, fr(345), lp_sweep_noise(.4, 500, 2500), .22)                                 # the curtain ripples: MY AI rolls out (2A)
t = T(.45); add(fx, fr(347), np.sin(2 * np.pi * 70 * t) * (.5 + .5 * np.sin(2 * np.pi * 18 * t)) * np.sin(np.pi * t / .45), .10)   # its wheels
add(fx, fr(368), sweep(300, 180, .12, 10), .15)                                      # MY AI crouches
add(fx, fr(373), sweep(220, 880, .3, 4), .22)                                        # boing
add(fx, fr(379), M(noise(.05, 60, lp=2500), tone(900, .08, 30) * .5), .45)             # the smooch
for k in range(3): add(fx, fr(381) + k * .12, tone(1760 * 2 ** (k / 6), .15, 16), .06)   # little hearts
add(fx, fr(392), M(tone(90, .2, 14), noise(.05, 70) * .3), .5)                         # it lands
for k in range(5): add(fx, fr(404) + k * .41, noise(.04, 80, lp=1800), .12)          # her steps away
add(fx, fr(470), M(tone(2637, .25, 10), tone(3520, .2, 14) * .6), .16)                 # the coin drops in
add(fx, fr(472), noise(.03, 120), .4); add(fx, fr(472), sweep(2500, 5200, .4, 6), .07)   # the flash through the curtain
add(fx, fr(494), M(tone(110, .18, 16), noise(.04, 80) * .3), .35)                      # they land on the bench (frame 0)

# ---------------- voices
def load(n):
    x, sr = sf.read(f'vo/{n}.wav'); assert sr == SR; return x / (np.abs(x).max() + 1e-9)
LINES = [('h_oof', fr(11), None, .70), ('h_huh', fr(60), None, .75), ('h_mmf', fr(118), None, .70),
         ('h_where', fr(255), 'Where am I?', .95),                        # back wide after the insert (13 Dec); Eva is silent
         ('ai_inside', fr(303), "You're in it.", .85),
         ('h_sigh', 13.30, None, .60), ('h_together', fr(437), 'One together?', .90)]
lines = []
for n, t0, text, g in LINES:
    x = load(n); add(vo, t0, x, g)
    if text: lines.append({'name': n, 'start': round(t0, 3), 'dur': round(len(x) / SR, 3), 'text': text})
json.dump(lines, open('lines.json', 'w'))

# ---------------- duck the music (and a little fx) under the voices, sum
e = np.abs(vo); k = int(.03 * SR); e = np.convolve(e, np.ones(k) / k, 'same'); e = np.maximum.accumulate(e[::-1])[::-1] * 0 + e
duck = 1 - .6 * np.clip(e / (e.max() * .25 + 1e-9), 0, 1)
out = mus * .55 * duck + fx * (1 - .25 * (1 - duck)) + vo
out /= np.abs(out).max() * 1.12
sf.write('mix.wav', out, SR, subtype='PCM_16')
print('mix.wav', round(D, 3), 's;', len(lines), 'spoken lines')
