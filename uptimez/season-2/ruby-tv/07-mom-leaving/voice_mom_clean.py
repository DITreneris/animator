"""Mom's lines without the dirt (Tomas, 30 Dec: "truputi purvinas girdisi, kai kalba mom"): the same voice F, the same words at the same speed, so the lips stay.
Out: the hard clipping of the shout (drive 5), the hiss mixed in for age, the 9 ms echo. Run after voices.py.   KOKORO_DIR=... python3 voice_mom_clean.py"""
import os, sys; D = os.path.dirname(os.path.abspath(__file__)) + "/"; S = D + "../../../src/"; sys.path.insert(0, S); os.chdir(S)
import numpy as np, soundfile as sf, scipy.signal as sg, sound_on as so, sound_bc as bc; SR = so.SR; si = so.si; V = so.blend("bf_alice", "bm_lewis", .30)
def clean(a): a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / 24000)), np.arange(len(a)), a); i = np.where(np.abs(a) > .01)[0]; return a[max(0, i[0] - 600):i[-1] + 2400]
def level(a, much):
    """a shout is even, not clipped: a slow gain, no new overtones"""
    e = np.sqrt(np.convolve(a ** 2, np.ones(int(.03 * SR)) / int(.03 * SR), "same")) + 1e-5; r = e.max(); return a * np.clip((r / e) ** much, 1, 3.)
def soft(a, d): u = sg.resample_poly(a / np.abs(a).max(), 4, 1); return sg.resample_poly(np.tanh(u * d) / np.tanh(d), 1, 4)       # four times oversampled: nothing folds back
def shout(t, sp): a = so.pitch(so.age(clean(np.asarray(si.K.create(t, voice=V, speed=sp, lang="en-gb")[0], np.float64)), rasp=0.), 1.2); a = a + (a - si.lp(a, 6)) * .22; return soft(level(a, .35), 1.3)
def talk(t, sp): return level(so.age(bc.mom_take(t, sp), rasp=0.), .18)
for k, f, t, S_ in (("mthing", talk, "One more thing.", (1., .95, 1.05)), ("mcoat", talk, "Take a coat.", (1., .95, 1.05)), ("mcall", talk, "Call your mother!", (1.05, 1., .95)), ("down", shout, "Put me down!", (.86, .92, .8, 1.)), ("stay", shout, "I'm not leaving!", (.9, .96, .84, 1.))):
    old = sf.info(D + "voices/%s.wav" % k).frames; a, sp = min(((f(t, s), s) for s in S_), key=lambda q: abs(len(q[0]) - old)); a = sg.sosfilt(sg.butter(2, 90, "high", fs=SR, output="sos"), a); a = a - .3 * sg.sosfiltfilt(sg.butter(1, 5500, "high", fs=SR, output="sos"), a); n = int(.008 * SR); a[:n] *= np.linspace(0, 1, n); a[-3 * n:] *= np.linspace(1, 0, 3 * n)
    print(k, sp, old, len(a)); sf.write(D + "voices/%s.wav" % k, a / np.abs(a).max() * .8, SR)
