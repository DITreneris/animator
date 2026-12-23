"""Blooper 1a's whole sound: song (chorus B), the two voices (dry), the effects. python3 blp_sound_1a.py <song.mp3> <out.wav>"""
import sys, re, librosa, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
import blp_sfx as F
from blp_sfx import SR, squeak, roll, tap, boop, bp, tt, rng
src = open("blp_1a.py").read(); END = 334 / 30
STOP, DAD, PAM, OFF, DEAD, HUSH, GO, CUT, F2, F3, F4 = eval(re.search(r"STOP, DAD, PAM, OFF, DEAD, HUSH, GO, CUT, F2, F3, F4 = (.+)", src)[1])
S0, L, x = 136.15, round(END * SR), int(.012 * SR)
y, _ = librosa.load(sys.argv[1], sr=SR, mono=False); i = int(S0 * SR); c = y[:, i:i + L].copy(); f = np.linspace(0, 1, x); c[:, :x] = c[:, :x] * np.sqrt(f) + y[:, i + L:i + L + x] * np.sqrt(1 - f)
low = sosfiltfilt(butter(2, 750, fs=SR, output="sos"), np.hstack([c, c, c]))[:, L:2 * L] * 10 ** (-3 / 20)
t = np.arange(L) / SR; st = lambda a, w: np.clip((t - a) / w + .5, 0, 1); v1, v2 = (sf.read(f"blp_voices/{n}.wav")[0] for n in ("father_1a", "pam_1a_whole"))
g = 1 - .87 * (st(DAD - .05, .16) - st(DEAD, .03))                                      # low from his line to hers; the signal dies: the chorus is back at once
OUT = END - .5; m = st(CUT, .02) * (1 - np.clip((t - OUT) / (END - OUT), 0, 1) ** 1.5);        # the pull-out opens the sound again: the song runs through the loop
o = c * g * (1 - m) + low * m
for v, a in ((v1, DAD), (v2, PAM)): k = round(a * SR); o[:, k:k + len(v)] += v * .115 / np.sqrt(np.mean(v ** 2))
h, r = np.zeros(L + SR), np.zeros(L + SR); add = F.add
add(h, squeak(STOP, 5.0, 2.2), 0, .16); add(h, roll(STOP), 0, .32); add(h, squeak(.2, 3.0, 2.0, 1150), STOP - .06, .14)
[add(h, tap(), STOP + d, q) for d, q in ((.17, .6), (.52, .35), (.86, .18))]
n = tt(DEAD - OFF + .06); z = bp(rng.standard_normal(len(n)), 700, 6500) * (.55 + .45 * (np.sin(2 * np.pi * 27 * n) > 0)) * (rng.random(len(n) // 700 + 1) > .2).repeat(700)[:len(n)]
add(h, z * np.linspace(.5, 1, len(n)), OFF, .22); add(h, boop(420, 90, .16), DEAD - .02, .34)                                                # static, then the line drops
add(h, boop(700, 1050, .13), HUSH + .18, .13)
add(h, squeak(CUT - GO, 2.6, 6.0), GO, .16); add(h, roll(CUT - GO), GO, .34)
add(r, squeak(F2 - CUT, 5.2), CUT, .26); add(r, roll(F2 - CUT), CUT, .5); add(r, squeak(F4 - F3, 9.5, 9.5, 1600), F3, .34); add(r, roll(F4 - F3), F3, .9)       # what his CCTV hears
add(r, boop(900, 1900, .42), F3 + .1, .24); add(r, squeak(.5, 9.0, 7.0, 1600) * np.linspace(1, 0, int(.5 * SR)), F4, .14)                 # wheee; going away under his closed eyes
tiny = sosfiltfilt(butter(2, (500, 2600), "band", fs=SR, output="sos"), r)[:L]; w = np.ones(L); w[:240] = np.linspace(0, 1, 240); w[-240:] = w[:240][::-1]
n = tt(.5); air = bp(rng.standard_normal(len(n)), 250, 1500) * np.sin(np.pi * (n / .5) ** .8) ** 2; add(h, squeak(.42, 6.0, 5.0) * np.linspace(0, 1, int(.42 * SR)) ** 1.5, END - .42, .16); add(h, air, OUT, .16)
o += (h[:L] * ((t < CUT) | (t >= OUT)) * .55 + tiny * .5) * w; sf.write(sys.argv[2], o.T, SR, subtype="PCM_24")
