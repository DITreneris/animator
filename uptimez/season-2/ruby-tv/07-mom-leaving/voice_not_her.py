"""Father's "Not her." again (Tomas, 30 Dec: it is heard "not hir"). The same voice B, but the last half of its three semitones keeps the mouth's own
colour (rubberband, formants kept), the vowel is opened and "her" is as loud as "not", its h heard. Run after voices.py.   KOKORO_DIR=... python3 voice_not_her.py"""
import os, sys, subprocess, tempfile, json; D = os.path.dirname(os.path.abspath(__file__)) + "/"; S = D + "../../../src/"; sys.path.insert(0, S); os.chdir(S)
import numpy as np, soundfile as sf, scipy.signal as sg, sound_on as so, dh_voices as dv, sound_bc as bc; ob = dv.ob; SR = so.SR
v = dv.FATHER[dv.FATHER_VOICE][0]; a, r = so.si.K.create("nˈɑt hˈɜː!", voice=so.blend(*v), speed=.85, lang="en-us", is_phonemes=True); q = np.gcd(SR, r); a = so.pitch(sg.resample_poly(np.asarray(a, float), SR // q, r // q), -1.5)
with tempfile.TemporaryDirectory() as W:
    sf.write(W + "/i.wav", a, SR); subprocess.run(["ffmpeg", "-v", "error", "-i", W + "/i.wav", "-af", "rubberband=pitch=%f:formant=preserved:transients=smooth" % 2 ** (-1.5 / 12), W + "/o.wav"], check=True); a = sf.read(W + "/o.wav")[0]
a = ob.trim(np.asarray(bc.norm(a), float)); n = int(.02 * SR); e = np.array([a[i:i + n].std() for i in range(0, len(a) - n, n)]); L = len(e); g = (int(L * .25) + np.argmin(e[int(L * .25):int(L * .62)])) * n; i = g - int(.05 * SR); f_ = np.linspace(0, 1, int(.03 * SR))
def bell(x, f, dB, Q): A = 10 ** (dB / 40); w = 2 * np.pi * f / SR; al = np.sin(w) / 2 / Q; c = np.cos(w); return sg.lfilter([1 + al * A, -2 * c, 1 - al * A], [1 + al / A, -2 * c, 1 - al / A], x)
def join(w): w = w.copy(); w[:len(f_)] = a[i:i + len(f_)] * (1 - f_) + w[:len(f_)] * f_; return np.r_[a[:i], w]
a = join(bell(bell(bell(a[i:], 300, -6, 1.), 560, 5, 1.6), 1550, 8, 1.2)); w = a[i:]; w = w + .9 * sg.sosfilt(sg.butter(2, [1100, 5000], "band", fs=SR, output="sos"), w); k = int(.01 * SR) * 3; env = lambda x: np.sqrt(np.convolve(x ** 2, np.ones(k) / k, "same"))
E = env(w); pk = np.sort(E)[-SR // 10:].mean(); ref = np.sort(env(a[:g]))[-SR // 10:].mean(); a = join(w * np.clip((pk / (E + 1e-4)) ** .45, 1, 2.6) * ref / pk * 1.08); a[-int(.04 * SR):] *= np.linspace(1, 0, int(.04 * SR)); sf.write(D + "voices/dnot.wav", a / np.abs(a).max() * .8, SR)
t = json.load(open(D + "voices/takes.json")); t["dnot"]["dur"] = round(len(a) / SR, 2); json.dump(t, open(D + "voices/takes.json", "w"), indent=1); print("dnot", t["dnot"])
