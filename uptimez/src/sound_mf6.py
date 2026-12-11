"""Mandatory Fun v6 sound (sound_mf6.py; usage: python3 sound_mf6.py v4_audio.wav out.wav): v4's final audio with s11's old yank effects taken out (29.95-32.00, where the bed under
them is ~-45 dB) and the same effects (sound_mf's own functions) put on the v6 beats: two twangs, quiet then loud."""
import os, sys, types
import numpy as np
import soundfile as sf
for m in ("kokoro_onnx",):
    mod = types.ModuleType(m); mod.Kokoro = lambda *a, **k: None; sys.modules[m] = mod
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sound_mf as s
import sound_xmas as sx

# v4's final audio, stereo: ffmpeg -i ../mandatory-fun/uptimez_mf_anim_v4.mp4 -vn -ar 48000 mf_v4_audio.wav
x, sr = sf.read(sys.argv[1] if len(sys.argv) > 1 else "mf_v4_audio.wav")
assert sr == s.SR, (sr, s.SR)
S0 = 29.75                                    # s11 starts here in the film


def bank(cues):
    b = np.zeros(len(x))
    for f, t, g in cues:
        a = f()
        i = int(t * sr)
        n = min(len(a), len(b) - i)
        b[i:i + n] += a[:n] * g
    return b


OLD = [(s.step, S0 + 0.0 + j * 0.31, 0.3) for j in range(5)] + [
    (lambda: sx.whoosh(0.4), S0 + 0.25, 0.4), (s.twang, S0 + 0.80, 0.8),
    (lambda: s.thud(90, 0.3), S0 + 1.05, 0.7), (s.pop, S0 + 1.05, 0.4), (s.creak, S0 + 1.44, 0.6),
    (lambda: s.thud(55, 0.4), S0 + 1.50, 0.8), (lambda: s.thud(240, 0.12), S0 + 1.65, 0.4), (s.tick, S0 + 2.05, 0.9)]
NEW = [(s.step, S0 + j * 0.31, 0.3) for j in range(5)] + [
    (lambda: sx.whoosh(0.4), S0 + 0.30, 0.4),
    (s.twang, S0 + 0.70, 0.45),                                   # tug 1: quiet
    (lambda: sx.whoosh(0.2), S0 + 1.05, 0.3),
    (s.twang, S0 + 1.20, 1.0),                                    # tug 2: loud
    (lambda: s.thud(90, 0.3), S0 + 1.35, 0.7), (s.pop, S0 + 1.35, 0.4),
    (s.creak, S0 + 1.70, 0.6), (lambda: s.thud(55, 0.4), S0 + 1.80, 0.8),
    (lambda: s.thud(240, 0.12), S0 + 2.30, 0.4),                  # the cap lands on his head
    (s.tick, S0 + 2.45, 0.9)]                                     # glasses
# scale: the old cues' level against what is in v4's audio over the same window
a0, a1 = int((S0 + 0.2) * sr), int((S0 + 2.2) * sr)
old = bank(OLD)
mono = x.mean(1)
k = np.sqrt(np.mean(mono[a0:a1] ** 2)) / np.sqrt(np.mean(old[a0:a1] ** 2))
new = bank(NEW) * k
pk_old = np.abs(x[a0:a1]).max()
new *= min(1.0, pk_old / np.abs(new).max())                # no louder than v4's own yank peak
# take the old effects out: fade v4 down to 0 over 29.95-32.00 (30 ms ramps); the bed there is ~-45 dB
g = np.ones(len(x)); m0, m1, r = int(29.95 * sr), int(32.0 * sr), int(0.03 * sr)
g[m0:m1] = 0; g[m0 - r:m0] = np.linspace(1, 0, r); g[m1:m1 + r] = np.linspace(0, 1, r)
room = np.convolve(np.random.default_rng(7).standard_normal(len(x)), np.ones(160) / 160, "same") * 10 ** (-48 / 20) / 0.08
out = x * g[:, None] + (new + room * (1 - g))[:, None]
print("k", round(float(k), 3), "peak", round(float(np.abs(out).max()), 3))
# v6.1: 1.0 s of quiet room tone after the robot's line (38.35), for the take at the end (mf_anim6.EXTRA)
i, n, r = int(38.35 * sr), int(1.0 * sr), int(0.02 * sr)
fill = np.convolve(np.random.default_rng(3).standard_normal(n), np.ones(160) / 160, "same")
fill *= 10 ** (-46 / 20) / np.sqrt(np.mean(fill ** 2))
a, b = out[:i].copy(), out[i:].copy()
a[-r:] *= np.linspace(1, 0.3, r)[:, None]; b[:r] *= np.linspace(0.3, 1, r)[:, None]
out = np.concatenate([a, np.stack([fill, fill], 1), b])
sf.write(sys.argv[2] if len(sys.argv) > 2 else "mf_mix_v6.wav", out.astype(np.float32), sr)
# encode: -af "volume=1dB,alimiter=limit=0.62:level=false" -c:a aac -b:a 192k  (-15.6 LUFS, -2.3 dBTP)
