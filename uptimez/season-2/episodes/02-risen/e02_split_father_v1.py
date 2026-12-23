"""E02 Risen: Father's "Of course. He sells." cut at its pause (0.85 s) into two takes, so the cut can hold a longer pause between them (Tomas 23 Dec)."""
import os
import numpy as np, soundfile as sf
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voices"); a, r = sf.read(os.path.join(V, "2b_father.wav")); m = int(.85 * r)
for n, x in (("2b1_father", a[:m].copy()), ("2b2_father", a[m:].copy())):
    x[:200] *= np.linspace(0, 1, 200); x[-1200:] *= np.linspace(1, 0, 1200); sf.write(os.path.join(V, n + ".wav"), x, r); print(n, round(len(x) / r, 2))
# "You'll be the Charlie. Echo. Oscar.": a little quicker, and the last gap shorter (3.4 -> about 2.8 s); run once after e02_voices.py 4a_father
import subprocess
b, r = sf.read(os.path.join(V, "4a_father.wav"))
if len(b) / r > 3.2:
    c0, c1 = int(2.38 * r), int(2.50 * r); b = np.concatenate([b[:c0], b[c1:]]); sf.write("/tmp/4a_t.wav", b, r)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/4a_t.wav", "-af", "atempo=1.17", "-ar", str(r), "-ac", "1", os.path.join(V, "4a_father.wav")], check=True); print("4a_father", sf.info(os.path.join(V, "4a_father.wav")).duration)
