"""Blooper 2's sound: song C full, the caster's squeak climbing with the speed, the pushes, the air of every turn, the brake. python3 blp_sound_2.py <song.mp3> <out.wav>"""
import sys, re, librosa, numpy as np, soundfile as sf
from scipy.interpolate import PchipInterpolator
from blp_sfx import SR, tap, thud, clink, boop, bp, tt, rng, add, squeak
src = open("blp_2.py").read(); END = 251 / 30; L = round(END * SR); x = int(.012 * SR)
P = PchipInterpolator(*eval("(" + re.search(r"PchipInterpolator\((.+)\)\n", src)[1] + ")")); PUSH = eval(re.search(r"PUSH = (\(.+?\))", src)[1])
y, _ = librosa.load(sys.argv[1], sr=SR, mono=False); i = int(150.12 * SR); c = y[:, i:i + L].copy(); f = np.linspace(0, 1, x); c[:, :x] = c[:, :x] * np.sqrt(f) + y[:, i + L:i + L + x] * np.sqrt(1 - f)
t = np.arange(L) / SR; a = P(t); v = np.abs(np.gradient(a, 1 / SR)); lvl = np.clip(v / .5, 0, 1)
ph = 2 * np.pi * a * 3; p = 2 * np.pi * np.cumsum(1250 + 260 * np.clip(v, 0, 2.2) + 240 * np.sin(ph)) / SR
sq = (np.sin(p) + .35 * np.sin(2 * p) + .15 * np.sin(3 * p)) * np.clip(np.sin(ph + 1.2), 0, 1) ** 3 * lvl
air = bp(rng.standard_normal(L), 220, 1100) * np.clip((v - .7) / 1.4, 0, 1) * (.35 + .65 * np.clip(np.cos(2 * np.pi * a), 0, 1) ** 2)
h = np.zeros(L + SR); h[:L] = sq * .17 + air * .75
for n, b in enumerate(PUSH): add(h, thud(), b + .30, .34 + .1 * n); add(h, tap(), b + .31, .5)
add(h, boop(700, 1000, .12), 1.1, .10); add(h, boop(850, 1250, .12), 2.7, .11); add(h, boop(900, 2000, .5), 4.3, .10)      # the robot likes it
add(h, squeak(.34, 3.2, 1.6, 1100), 6.85, .20); add(h, clink(1900), 7.28, .09); [add(h, tap(), 7.3 + d, g) for d, g in ((0, .6), (.12, .35), (.27, .2))]
add(h, boop(520, 430, .16), 7.86, .10)                                                    # his blink
w = np.ones(L); w[:240] = np.linspace(0, 1, 240); w[-240:] = w[:240][::-1]; o = c * .95 + h[:L] * w * .5; sf.write(sys.argv[2], o.T, SR, subtype="PCM_24")
