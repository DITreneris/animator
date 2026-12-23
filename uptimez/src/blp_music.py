"""Bloopers' music bed: 3 bars of his "Corporate Paradise". Full in the hall, behind the glass in Father's office, lower under the line.
python3 blp_music.py <song.mp3> <start s> <length s> <cut s> <duck from> <duck to> <out.wav> <line.wav> <sfx.wav>"""
import sys, librosa, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
src, (s, ln, cut, d0, d1), out = sys.argv[1], map(float, sys.argv[2:7]), sys.argv[7]
y, sr = librosa.load(src, sr=48000, mono=False); L, x, i = round(ln * sr), int(.012 * sr), int(s * sr)
c = y[:, i:i + L].copy(); f = np.linspace(0, 1, x); c[:, :x] = c[:, :x] * np.sqrt(f) + y[:, i + L:i + L + x] * np.sqrt(1 - f)   # the head carries the tail: no click at the seam
low = sosfiltfilt(butter(2, 750, fs=sr, output="sos"), np.hstack([c, c, c]))[:, L:2 * L] * 10 ** (-3 / 20)
t = np.arange(L) / sr; step = lambda a, w: np.clip((t - a) / w + .5, 0, 1)
g = 1 - (1 - 10 ** (-13 / 20)) * (step(d0, .12) - step(d1, .25))
m = step(cut, .02); o = c * (1 - m) + low * g * m
e = int(.006 * sr); m2 = np.ones(L); m2[-e:] = np.linspace(1, 0, e); o = o * m2 + c * 0
if len(sys.argv) > 8:                                                # Father's line, dry, well over the bed
    v, vr = sf.read(sys.argv[8]); assert vr == sr; k = round((d0 + .0) * sr); v = v * .115 / np.sqrt(np.mean(v ** 2)); o[:, k:k + len(v)] += v
if len(sys.argv) > 9: o += sf.read(sys.argv[9])[0].T * .55                 # blp_sfx.py's bed
sf.write(out, o.T, sr, subtype="PCM_24")
