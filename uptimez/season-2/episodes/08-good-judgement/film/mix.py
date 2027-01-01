"""Sound only, onto the finished picture: the season's sly groove (music-bank s2-teaser-theme, 120 BPM, bars 0-16 s and 10-16 s = 22 s, so it loops), ducked under every word; a quiet room; the level for phones."""
import os, sys; sys.argv[1:3] = map(os.path.abspath, sys.argv[1:3])
import paths, numpy as np, soundfile as sf, subprocess, sys
from scipy.signal import butter, sosfilt
from scipy.ndimage import maximum_filter1d, uniform_filter1d
sr = 48000; x, _ = sf.read("v/mix.wav"); n = int(22 * sr); x = np.pad(x, (0, max(0, n - len(x))))[:n]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", paths.THEME, "-ac", "1", "-ar", "48000", "v/theme.wav"], check=True); th, _ = sf.read("v/theme.wav"); f = int(.012 * sr)
def cut(a, b): return th[int(a * sr):int(b * sr) + f].copy()
m = np.zeros(n + f)
for at, a, b in ((0, 0, 16), (16, 10, 16)): s = cut(a, b); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); m[int(at * sr):int(at * sr) + len(s)] += s
m[:f] += m[n:n + f]; m = m[:n]
e = uniform_filter1d(maximum_filter1d((np.abs(x) > .05).astype(float), int(.3 * sr)), int(.12 * sr)); m *= 10 ** (-(4 + 9 * e) / 20) * .10 / np.sqrt((m ** 2).mean()) * .85
g = np.random.default_rng(3).standard_normal(n + sr); r = sosfilt(butter(2, [90, 900], "band", fs=sr, output="sos"), g)[sr // 2:]; h = sr // 2; r[:h] = r[:h] * np.sqrt(np.linspace(0, 1, h)) + r[n:n + h] * np.sqrt(np.linspace(1, 0, h)); r = r[:n] / np.sqrt((r[:n] ** 2).mean()) * 10 ** (-50 / 20)
v = np.abs(x) > .05; print("words over music: %.1f dB" % (20 * np.log10(np.sqrt((x[v] ** 2).mean()) / np.sqrt((m[v] ** 2).mean()))))
sf.write("v/m2.wav", x + m + r, sr)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sys.argv[1], "-i", "v/m2.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "volume=%sdB,alimiter=limit=0.8:attack=2:release=60:level=false" % (sys.argv[3] if len(sys.argv) > 3 else "6"), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", sys.argv[2]], check=True)
