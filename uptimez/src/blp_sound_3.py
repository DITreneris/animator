"""Blooper 3's whole sound: the song from its first bar, six takes we already had (dry), the armrest, the throne. python3 blp_sound_3.py <song.mp3> <out.wav> [song start]"""
import sys, re, collections, librosa, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
from blp_sfx import SR, add, squeak, roll, thud, clink, tap, boop, bp, tt, rng
src = open("blp_3.py").read(); BAR, FPS = 334 / 30 / 4, 30
Day = collections.namedtuple("Day", re.search(r'namedtuple\("Day", "(.+?)"\)', src)[1]); DAYS = eval(re.search(r"^DAYS = (\(.+?\)\))$", src, re.S | re.M)[1])
START = [round(sum(d.bars for d in DAYS[:i]) * BAR * FPS) / FPS for i in range(len(DAYS) + 1)]; END = START[-1]
S0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0; L, x = round(END * SR), int(.012 * SR)
y, _ = librosa.load(sys.argv[1], sr=SR, mono=False); i = int(S0 * SR); c = y[:, i:i + L].copy(); f = np.linspace(0, 1, x); c[:, :x] = c[:, :x] * np.sqrt(f) + y[:, i + L:i + L + x] * np.sqrt(1 - f)
low = sosfiltfilt(butter(2, 750, fs=SR, output="sos"), np.hstack([c, c, c]))[:, L:2 * L] * 10 ** (-3 / 20)
t = np.arange(L) / SR; st = lambda a, w: np.clip((t - a) / w + .5, 0, 1); m, g = np.zeros(L), np.ones(L); h, r = np.zeros(L + 2 * SR), np.zeros(L + 2 * SR); V = np.zeros(L)
crack = lambda: bp(rng.standard_normal(int(.12 * SR)), 900, 7000) * np.exp(-tt(.12) * 55)
for d, s, e in zip(DAYS, START, START[1:]):
    a = s + d.office; p = s + d.push; m += (st(a, .02) * (1 - np.clip((t - p) / (e - p), 0, 1) ** 1.5)) * (t < e)
    for w, at in ((d.w1, d.say1), (d.w2, d.say2)):
        v, sr = sf.read(w + ".wav"); v = v if v.ndim == 1 else v.mean(1); v = v if sr == SR else librosa.resample(v, orig_sr=sr, target_sr=SR); k = round((s + at) * SR); V[k:k + len(v)] += v * .115 / np.sqrt(np.mean(v[np.abs(v) > .02] ** 2))
        g *= 1 - .85 * (st(s + at - .06, .14) - st(s + at + len(v) / SR + .06, .2))
    a0, a1 = s + d.say2 - .5, max(s + d.push, s + d.hush - .6); g *= 1 - .97 * (st(a0, .06) - st(a1, .5))       # no music round Father's answer
    q = (43 - d.f1) / d.v1                                                                   # the armrest: a big strain, a whoosh, and a tiny "tik"
    n = tt(.4); add(h, bp(rng.standard_normal(len(n)), 300, 2600) * np.sin(np.pi * (n / .4) ** 1.6) ** 2, s + max(.02, q - .42), .42); add(h, squeak(max(.2, q - .12), 5, 14, 620), s + .06, .16)
    add(h, tap(), s + q, 1.1); add(h, clink(3100), s + q, .10)
    for b, f, j in ((.42, 2600, .10), (.50, 3300, .07), (.58, 2100, .08), (.67, 2900, .05), (.78, 3600, .04)): add(h, clink(f), s + q + b, j); add(h, tap(), s + q + b, j * 4)         # bolts and splinters on the floor
    for A, B, w in d.close:
        if w == "tag": add(h, squeak(B - A, 1.5, 1.5, 900), s + A, .13)
        if w == "robot": add(h, clink(2093), s + A + .06, .22); add(h, boop(1046, 1046, .16), s + A + .06, .10)                                  # ding
    n = min(50 / d.v2, 2.0); add(h, squeak(n, 5, 2.4), s + d.t2, .15); add(h, roll(n), s + d.t2, .34); add(r, squeak(n, 5, 2.4), s + d.t2, .2); add(r, roll(n), s + d.t2, .4); z = d.t2 + n          # it rolls in
    b = h if z < d.office else r; add(b, tap(), s + z, .6); add(b, boop(700, 1050, .13), s + z + .08, .13)
    n = 38 / d.v3; add(r, squeak(n, 3, 5), s + d.t3, .24); add(r, roll(n), s + d.t3, .5); add(r, clink(1700), s + d.t3 + 47 / d.v3, .2); add(r, thud(), s + d.t3 + 47 / d.v3, .5)               # out, the arm back on
    [add(r, thud(), s + d.t3 + j / d.v3, .7) for j in (72, 81)]                              # and again it does not fit
    n = tt(.5); add(h, bp(rng.standard_normal(len(n)), 250, 1500) * np.sin(np.pi * (n / .5) ** .8) ** 2, e - .75, .16)                                                               # into the screen
tiny = sosfiltfilt(butter(2, (300, 2800), "band", fs=SR, output="sos"), r)[:L]; w = np.ones(L); w[:240] = np.linspace(0, 1, 240); w[-240:] = w[:240][::-1]
for d, s, e in zip(DAYS, START, START[1:]): h[:L][(t >= s + d.office) & (t < e - .8)] = 0; tiny[(t >= s) & (t < s + d.office)] = 0
sm = lambda v: v
o = c * (1 - m) + low * m * g + (h[:L] * .6 + tiny * .55) * w + V
print("song rms by second", np.round(20 * np.log10(np.sqrt((c[0][:L // SR * SR].reshape(-1, SR) ** 2).mean(1)) + 1e-9), 0)[:28]); sf.write(sys.argv[2], o.T, SR, subtype="PCM_24")
