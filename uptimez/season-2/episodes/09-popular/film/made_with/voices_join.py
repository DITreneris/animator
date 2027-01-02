"""one file to listen to: the seven lines in the film's order (guard A), then the guard's three voices, then the other 'A fan.'"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import where as WH
import sys; sys.argv = ["x"]; sys.path.insert(0, WH.E)
import numpy as np, soundfile as sf, subprocess, kokoro_onnx, json; from scipy.signal import resample_poly
import voices_fan as F
SR = 24000; V = (WH.E + "voices/"); z = lambda s: np.zeros(int(s * SR)); n = lambda a: np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.9, .9)
def r(x): a, s = sf.read(V + x + ".wav"); return n(resample_poly(a, 1, 2) if s == 48000 else a)
for q, ph, sp, st, a, h in F.res:
    if (ph, sp, st) == ("ɐ fˈæn.", .95, -2): sf.write(V + "7_dad.wav", n(a).astype(np.float32), SR)
L = [("1_don", .9), ("2_dad", .9), ("3_dad", .8), ("4_guard_A", .7), ("5_dad", 1.1), ("6_don", .6), ("7_dad", 1.8)]; X = [z(.3)]; t = .3
for x, g in L + [("4_guard_A", .8), ("4_guard_B", .8), ("4_guard_C", .6)]: a = r(x); print(x, "%.1f-%.1f s" % (t, t + len(a) / SR), F.hear(np.r_[z(.3), a, z(1)])); X += [a, z(g)]; t += len(a) / SR + g
sf.write(V + "all.wav", np.concatenate(X).astype(np.float32), SR); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V + "all.wav", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-b:a", "192k", (WH.E + "E09_balsai.mp3")], check=True); print("total", t)
