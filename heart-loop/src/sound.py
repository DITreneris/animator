#!/usr/bin/env python3
"""The heart loop's sound: one bar = one wheel turn = 1.5 s; five bars = 7.5 s.
Each bar: a ratchet tick as the hand steps, the squeeze (a low double thump, lub-dub),
ticks again as it lets go, over a wooden creak and a low drone. Written over three cycles,
the middle kept, so tails cross the seam. Loudness from the sustained bed, not the hits, and
a memoryless saturator only (rules-loops S2; AAC overshoots a hard-driven peak)."""
import os, wave
import numpy as np
SR, BAR, BARS = 48000, 1.5, 5
DUR = BAR * BARS; L = int(DUR * SR)
rng = np.random.default_rng(5)
HIT, BED, DRIVE = 0.8, 1.0, 1.2
T = lambda d: np.arange(int(d * SR)) / SR
env = lambda t, a, tau: np.minimum(1, t / max(a, 1e-6)) * np.exp(-t / tau)

def thump(f0, amp, dur=0.7):
    t = T(dur); f = f0 * np.exp(-t * 9) + 38
    return amp * (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(t, 0.004, 0.16)
                  + rng.normal(0, 1, len(t)) * env(t, 0.001, 0.02) * 0.08)

def tick(amp, f=2300.0):
    t = T(0.09)
    return amp * (np.sin(2 * np.pi * f * t) * env(t, 0.0003, 0.008)
                  + np.sin(2 * np.pi * f * 1.9 * t) * env(t, 0.0003, 0.004) * 0.5
                  + rng.normal(0, 1, len(t)) * env(t, 0.0002, 0.003) * 0.6)

def slosh(amp, dur=0.5):
    t = T(dur); n = rng.normal(0, 1, len(t)); y = np.zeros_like(n); p = 0.0
    for k in range(len(n)):
        p = 0.985 * p + 0.015 * n[k]; y[k] = p
    return amp * y / (np.abs(y).max() + 1e-9) * np.sin(np.pi * t / dur) ** 2

# frame times inside one turn (crank starts at 66 deg, 8 deg a frame)
fr = lambda deg: ((deg - 66.0) / 8.0) / 30.0
ev = []
for b in range(BARS):
    t0 = b * BAR
    ev += [(t0 + fr(124), tick(0.30)), (t0 + fr(148), tick(0.42, 1900)),
           (t0 + fr(148), thump(92, 0.95)),                     # lub: the hand closes
           (t0 + fr(148) + 0.26, thump(120, 0.55, 0.5)),        # dub
           (t0 + fr(160), slosh(0.30)),                         # the liquid climbs
           (t0 + fr(236), tick(0.26, 2600)), (t0 + fr(268), tick(0.22, 2900))]
buf = np.zeros(3 * L)
for cyc in range(3):
    for t0, s in ev:
        i = int((cyc * DUR + t0) * SR); n = min(len(s), len(buf) - i); buf[i:i + n] += s[:n] * HIT
t = np.arange(L) / SR
turn = 0.5 + 0.5 * np.sin(2 * np.pi * t / BAR - np.pi / 2)
# cosines: at the seam every partial sits on a crest, where it is flat. AAC pads the last
# packet, so the decoded join can land a few dozen samples off; on a zero crossing (sines)
# that offset was a 0.08 step, on a crest it is nothing.
bed = (np.cos(2 * np.pi * 48.0 * t) * 0.42 + np.cos(2 * np.pi * 72.0 * t) * 0.22
       + np.cos(2 * np.pi * 96.0 * t) * 0.10 * turn) * (0.34 + 0.16 * turn)
creak = np.sin(2 * np.pi * (180 + 22 * np.sin(2 * np.pi * t / BAR)) * t) * 0.018 * turn ** 3   # the wheel
mono = buf + np.tile(bed + creak, 3) * BED
it = np.arange(int(1.2 * SR)) / SR; ir = rng.normal(0, 1, len(it)) * np.exp(-it / 0.30); ir[0] = 0; ir /= np.abs(ir).sum() / 5.0
n2 = len(mono) + len(ir); wet = np.fft.irfft(np.fft.rfft(mono, n2) * np.fft.rfft(ir, n2))[:len(mono)]
mono = mono + 0.22 * wet                                         # a wooden box, not a hall
st = np.stack([mono, np.roll(mono, int(0.007 * SR)) * 0.9 + mono * 0.1], 1)[L:2 * L]
st /= np.abs(st).max(); st = np.tanh(DRIVE * st) / np.tanh(DRIVE); st /= np.abs(st).max() / 0.77
pcm = (st * 32767).astype(np.int16)
os.makedirs("build", exist_ok=True)
for name, d in (("heart_loop.wav", pcm), ("heart_loop_x3.wav", np.concatenate([pcm] * 3))):
    with wave.open("build/" + name, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())
print("sound: %.2f s, wrap step %.4f" % (DUR, float(np.abs(st[0] - st[-1]).max())))
