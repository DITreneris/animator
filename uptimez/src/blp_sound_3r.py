"""Blooper 3 v2's sound: the song from three places (full from bar 5; backwards at double speed when the tape runs back; its quiet first bars under the slow replay), two takes we
had, the notes he counts, the remote, the armrest.  python3 blp_sound_3r.py <song.mp3> <out.wav>"""
import sys, re, librosa, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
from blp_sfx import SR, add, squeak, roll, thud, clink, tap, boop, bp, tt, rng
src = open("blp_3r.py").read(); FPS, BAR = 30, 334 / 30 / 4; END = round(6 * BAR * FPS) / FPS
F1, V1 = eval(re.search(r"^F1, V1 = (.+?)  ", src, re.M)[1]); FIT, OFFICE, SAY1, UP1, REW1, REPLAY, BACK, SAY2, UP2, REW2, PUSH = eval(re.search(r", PUSH = (.+)", src)[1]); SNAP = 43 / V1; CRACK, CPS = .95, 12
W1, W2 = eval(re.search(r"^W1, W2 = (.+?); ", src, re.M)[1]); L = round(END * SR); t = np.arange(L) / SR; S0 = 4 * BAR
y, _ = librosa.load(sys.argv[1], sr=SR, mono=False, duration=40); I = lambda s: int(round(s * SR))
def seg(a, b): return y[:, I(a):I(a) + I(b)].copy()
def back(a, d): return librosa.resample(y[:, I(a):I(a) + 2 * I(d)][:, ::-1], orig_sr=2 * SR, target_sr=SR)[:, :I(d)]       # d seconds, twice as fast, ending at the song's second a
def put(o, x, s, f0=.006, f1=.006):
    x = x.copy(); n0, n1 = max(1, I(f0)), max(1, I(f1)); x[:, :n0] *= np.linspace(0, 1, n0); x[:, -n1:] *= np.linspace(1, 0, n1); k = I(s); m = min(x.shape[1], L - k); o[:, k:k + m] += x[:, :m]
o = np.zeros((2, L)); lp = lambda x, f=750: sosfiltfilt(butter(2, f, fs=SR, output="sos"), x)
st = lambda a, w: np.clip((t - a) / w + .5, 0, 1); V = np.zeros(L); LEN = {}
for w, at in ((W1, SAY1), (W2, SAY2)):
    v, r = sf.read(w + ".wav"); v = v if v.ndim == 1 else v.mean(1); v = v if r == SR else librosa.resample(v, orig_sr=r, target_sr=SR); LEN[w] = len(v) / SR; V[I(at):I(at) + len(v)] += v * .115 / np.sqrt(np.mean(v[np.abs(v) > .02] ** 2))
live = seg(S0, OFFICE + .05); live[:, :0] = 0; put(o, live, 0, 0, .05)
room = np.zeros((2, L)); put(room, lp(seg(S0 + OFFICE, REW1 - OFFICE + .03)) * .7, OFFICE, .02, .02); room *= 1 - .8 * (st(SAY1 - .06, .14) - st(SAY1 + LEN[W1] + .08, .2)); o += room
put(o, back(S0 + 1, REPLAY - REW1) * .62, REW1, .02, .01)                                       # the tape runs back: so does the song
intro = seg(0, BACK - REPLAY + .02); put(o, intro * 1.9, REPLAY, .02, .02)                     # the slow replay: the song's first, quiet bars
put(o, lp(seg(BACK - REPLAY, .7)) * .9, BACK, .01, .55)                                        # and it dies away: the room is silent for his line
e = np.clip((t - PUSH) / (END - PUSH), 0, 1) ** 1.3; tail = np.zeros((2, L)); put(tail, back(S0, END - REW2), REW2, .02, 0); o += tail * (.45 + .55 * e)               # backwards again, ending on the note the film begins with
h, r = np.zeros(L + 2 * SR), np.zeros(L + 2 * SR); q = SNAP; n = tt(.4)
add(h, bp(rng.standard_normal(len(n)), 300, 2600) * np.sin(np.pi * (n / .4) ** 1.6) ** 2, q - .42, .42); add(h, squeak(q - .3, 5, 14, 620), .2, .16); add(h, tap(), q, 1.1); add(h, clink(3100), q, .10)
for b, f, j in ((.42, 2600, .10), (.50, 3300, .07), (.58, 2100, .08), (.67, 2900, .05), (.78, 3600, .04)): add(h, clink(f), q + b, j); add(h, tap(), q + b, j * 4)
n = OFFICE - FIT; add(h, squeak(n, 5, 3), FIT, .15); add(h, roll(n), FIT, .34); add(r, tap(), OFFICE + .35, .6)
note = lambda: bp(rng.standard_normal(I(.11)), 1800, 7500) * np.sin(np.pi * np.linspace(0, 1, I(.11)) ** .6) ** 2     # a banknote
def count(a, b, c0):
    k = 0
    for c in range(int(c0), int(c0) + int((b - a) * CPS) + 1):
        if c % 16 in (2, 6): add(h, note(), a + (c - c0) / CPS, .55 if c % 16 == 2 else .38)
count(OFFICE, REPLAY - .05, 0); a2 = SAY2 + LEN[W2] + .1; count(a2, END - 1.2, 0)
for a in (REW1, REW2): add(h, tap(), a - .02, 1.5); add(h, clink(1800), a - .02, .12)                                  # the remote
def whir(d): n = tt(d); f = 500 + 900 * (n / d); p = 2 * np.pi * np.cumsum(f) / SR; return (.4 * np.sin(p) + bp(rng.standard_normal(len(n)), 900, 4200)) * (.6 + .4 * np.sin(2 * np.pi * 23 * n)) * np.minimum(1, np.minimum(n, d - n) / .05)
add(h, whir(REPLAY - REW1), REW1, .10); add(h, whir(END - REW2 - .1), REW2, .085)
z = REW2 + .1 + (END - 1 / FPS - REW2 - .1) * .64; u = np.zeros(I(.9))                                              # the break, backwards, as the pieces come home
for b, f, j in ((0, 3100, .12), (.42, 2600, .10), (.5, 3300, .07), (.58, 2100, .08), (.67, 2900, .05)): x = clink(f); k = I(b); m = min(len(x), len(u) - k); u[k:k + m] += x[:m] * j
add(h, u[::-1] * .9, z - .9, 1.0); add(h, tap()[::-1], z, 1.0)
n = tt(CRACK); add(h, squeak(CRACK, 7, 15, 300) , REPLAY, .24); add(h, thud(), REPLAY + CRACK, .8); add(h, tap(), REPLAY + CRACK, .9)     # slow: the same sounds, lower and longer
for b, f in ((.35, 900), (.8, 1150), (1.25, 760), (1.75, 1010), (2.2, 880)):
    n = tt(1.0); add(h, (np.sin(2 * np.pi * f * n) + .5 * np.sin(2 * np.pi * f * 1.58 * n)) * np.exp(-n * 6) * np.minimum(1, n / .02), min(REPLAY + CRACK + b, BACK - 1.0), .055)
h[I(BACK):I(a2 - .02)] = 0
for b in (0,): count(BACK, BACK + 4 / CPS, 12)
w = np.ones(L); w[-240:] = np.linspace(1, 0, 240); w[:240] = np.linspace(0, 1, 240); tiny = sosfiltfilt(butter(2, (300, 2800), "band", fs=SR, output="sos"), r)[:L]
o = o * .95 + (h[:L] * .6 + tiny * .5) * w + V; sf.write(sys.argv[2], o.T, SR, subtype="PCM_24")
R = np.sqrt((o[0][:L // SR * SR].reshape(-1, SR) ** 2).mean(1)); print("rms by second", np.round(20 * np.log10(R + 1e-9)).astype(int))
