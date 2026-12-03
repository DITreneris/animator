#!/usr/bin/env python3
"""ONE MORE.: the sound, cut to the same clock as the picture (timeline.py). Close sound and a tavern
waltz on a detuned upright piano.

  - the sip: glass on teeth, two gulps, a swallow; the fitting under the chin clunks as the drink enters
  - the tube: a glug climbing; the bellows heave with a leather wheeze
  - the reward: the brain's warm hum, the piano's chord blooms
  - the glass lowered: the tongs' brass ratchet, a slosh; the refill gurgles up the stem and rings the brim
  - the refusal: the tune sags a quarter-tone and thins; the freedom is a held breath (only the room)
  - the craving: three rope tugs, each a creak and a twang; the yank: pulley squeal, a whoosh, the clink
    of the rim on his teeth on the downbeat - and the waltz snaps back in tune into the next bar

Written over three cycles with the middle kept; events placed by sample; a look-ahead limiter over all
three cycles; loudness and peak measured after AAC (rules-loops section 8).
    python3 src/sound.py        # build/one_more.wav and build/one_more_x3.wav
"""
import os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import timeline as TL

SR = 48000
L = TL.N / TL.FPS
n = int(round(L * SR))
buf = np.zeros((3 * n, 2), np.float32)
rng = np.random.default_rng(23)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")


def T(d): return np.arange(int(d * SR)) / SR
def env(t, a, tau): return np.minimum(1, t / max(a, 1e-6)) * np.exp(-t / tau)


def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * g, len(x)).astype(np.float32)


def add(sig, t, pan=0.0, g=1.0):
    sig = np.asarray(sig, np.float32) * g
    l, r = np.sqrt(0.5 * (1 - pan)), np.sqrt(0.5 * (1 + pan))
    i0 = int(round((t % L) * SR))
    for k in range(3):
        idx = (np.arange(len(sig)) + i0 + k * n) % (3 * n)
        buf[idx, 0] += sig * l; buf[idx, 1] += sig * r


def noise(d, seed=None): return (np.random.default_rng(seed).normal(0, 1, int(d * SR)) if seed is not None else rng.normal(0, 1, int(d * SR))).astype(np.float32)


# ---------------------------------------------------------------- close sound
def clink(amp, f0=2900):
    t = T(0.8); y = 0
    for m, a, tau in ((1.0, 1.0, 0.35), (2.32, 0.5, 0.22), (4.1, 0.3, 0.12), (5.6, 0.2, 0.07)):
        y = y + a * np.sin(2 * np.pi * f0 * m * t + m) * env(t, 0.0004, tau)
    return amp * y / 2.0


def gulp(amp):
    t = T(0.22); f = 260 * np.exp(-t * 9) + 90
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(t, 0.01, 0.06)
    return amp * (s + 0.35 * bp(noise(0.22), 200, 1500) * env(t, 0.005, 0.04))


def glug(amp, f0=180):
    t = T(0.3)
    f = f0 * (1 + 0.6 * np.sin(2 * np.pi * 9 * t)) * np.exp(t * 1.2)
    return amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(t, 0.02, 0.1)


def wheeze(amp, d=0.6):
    t = T(d); x = bp(noise(d), 180, 1800)
    return amp * x * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5 * (1 + 0.5 * np.sin(2 * np.pi * 23 * t))


def creak(amp, d=0.25, f0=420):
    t = T(d); f = f0 + 140 * np.sin(2 * np.pi * 3 * t)
    pulses = (np.sin(2 * np.pi * np.cumsum(f) / SR) > 0.97).astype(np.float32)
    return amp * bp(np.convolve(pulses, np.exp(-np.arange(200) / 30.0), "same"), 300, 4000) * env(t, 0.02, d / 2)


def twang(amp, f0=196):
    t = T(0.6); y = sum(np.sin(2 * np.pi * f0 * k * t) * np.exp(-t * (5 + 3 * k)) / k for k in range(1, 6))
    return amp * y * env(t, 0.001, 0.25)


def ratchet(amp, f0=2200):
    t = T(0.05); return amp * np.sin(2 * np.pi * f0 * t) * env(t, 0.0003, 0.008) + amp * 0.5 * noise(0.05) * env(t, 0.0002, 0.003)


def squeal(amp, d=0.3):
    t = T(d); f = 1400 + 900 * t / d
    return amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) * 0.6


def whoosh(amp, d=0.3):
    t = T(d); x = bp(noise(d), 400, 5000)
    return amp * x * np.sin(np.pi * t / d) ** 2


def clunk(amp):
    t = T(0.25); f = 110 + 80 * np.exp(-t * 40)
    return amp * (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(t, 0.002, 0.06) + 0.3 * clink(0.6, 1700)[:len(t)])


def gurgle(amp, d=0.9):
    out = np.zeros(int(d * SR), np.float32)
    r = np.random.default_rng(31)
    for i in range(16):
        tt = (i / 16) * d * 0.9 + r.uniform(0, 0.03)
        b = glug(r.uniform(0.3, 0.7), r.uniform(320, 700))[: int(0.12 * SR)]
        j = int(tt * SR); out[j:j + len(b)] += b[: len(out) - j]
    return amp * out


def hum(amp, d=1.2, f0=55):
    t = T(d); return amp * (np.sin(2 * np.pi * f0 * t) + 0.4 * np.sin(2 * np.pi * 2 * f0 * t)) * np.sin(np.pi * t / d) ** 2


U = TL.YANK
add(clink(0.55), 0.0, -0.3)                                  # rim on his teeth: the downbeat of the loop
add(gulp(0.9), 0.30, -0.2); add(gulp(0.8), 0.68, -0.2)       # two gulps
add(gulp(1.0), 0.80, -0.1)                                   # the swallow
add(clunk(0.8), 0.98, 0.0)                                   # the fitting under the chin
for k in range(4): add(glug(0.35, 160 + 60 * k), 1.0 + 0.22 * k, 0.15 + 0.1 * k)   # climbing the tube
add(wheeze(0.6, 0.55), 1.65, 0.45)                           # the bellows heave
add(hum(0.35, 1.4), 1.9, 0.3)                                # the brain's warm hum
add(wheeze(0.35, 0.8), 2.2, 0.45)                            # the bellows let out
for k in range(7): add(ratchet(0.45), 3.32 + 0.09 * k, -0.6)  # the tongs lower the glass
add(bp(noise(0.5, 3), 150, 1200) * env(T(0.5), 0.02, 0.15) * 0.4, 4.3, -0.5)   # slosh on landing
add(gurgle(0.6, 0.9), 3.9, -0.5)                             # the refill, up the stem
add(clink(0.25, 3400), 4.68, -0.5)                           # the brim rings
for t0 in (5.92, 6.15, 6.33):                                # three tugs
    add(creak(0.5), t0, 0.1); add(twang(0.35, 220), t0 + 0.05, -0.2)
add(squeal(0.5, 0.32), U[0], -0.6); add(whoosh(0.6, 0.34), U[0] + 0.02, -0.3)
add(twang(0.5, 165), U[0] + 0.05, -0.5)
add(clink(0.75), U[0] + U[1], -0.3)                          # the rim meets his teeth, dead stop
add(bp(noise(0.25, 9), 300, 3000) * env(T(0.25), 0.01, 0.06) * 0.3, 0.0, -0.3)

# ---------------------------------------------------------------- the waltz: detuned upright piano, 3/4 at 120
def hz(m, cents=0.0): return 440.0 * 2 ** ((m - 69 + cents / 100) / 12.0)


def piano(m, d, amp, sag=0.0):
    """A cheap, slightly out-of-tune upright: two strings per note beating, a soft hammer."""
    t = T(d); y = np.zeros_like(t)
    for det in (-7 + sag, 6 + sag):
        f = hz(m, det)
        for k, a in ((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.12), (5, 0.06)):
            y += a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.6 + 0.9 * k))
    y *= np.minimum(1, t / 0.004)
    y += 0.2 * bp(noise(d), 800, 5000) * env(t, 0.0005, 0.01)
    return amp * y / 3.0


BEAT = 0.5
# five bars: | F  | F  | Bb | C7 | F  |  - oom (bass) pah pah (chord); melody on top
BASS = [41, 41, 46, 36, 41]
CHORD = [[60, 65, 69], [60, 65, 69], [62, 65, 70], [60, 64, 70], [60, 65, 69]]
MEL = [(0, 72, 1.0), (1, 74, 0.5), (1.5, 72, 0.5), (2, 69, 1.0), (3, 70, 0.5), (3.5, 69, 0.5), (4, 67, 1.0), (5, 65, 1.5),
       (6.5, 67, 0.5), (7, 70, 1.0), (8, 69, 0.5), (8.5, 67, 0.5), (9, 64, 1.0), (10, 67, 0.5), (10.5, 70, 0.5),
       (11, 72, 1.0), (12, 69, 1.0), (13, 65, 1.0), (14, 64, 0.5), (14.5, 67, 0.5)]


def sag_at(t):
    """The tune sags a quarter-tone through the refusal and the freedom; the yank snaps it back."""
    a = np.clip((t - 4.5) / 0.6, 0, 1); b = 1 - np.clip((t - U[0]) / 0.08, 0, 1)
    return -50.0 * a * b


def thin_at(t):
    a = np.clip((t - 4.6) / 0.4, 0, 1); b = 1 - np.clip((t - 5.9) / 0.2, 0, 1)
    return 1 - 0.75 * a * b                                   # the freedom: almost nothing but the room


for bar in range(5):
    t0 = bar * 3 * BEAT
    for beat in range(3):
        tb = t0 + beat * BEAT
        g = thin_at(tb); s = sag_at(tb)
        if beat == 0:
            add(piano(BASS[bar], 0.9, 0.9 * g, s), tb, -0.1)
        else:
            for m in CHORD[bar]: add(piano(m, 0.35, 0.33 * g, s), tb + 0.01, 0.1)
for beat, m, dur in MEL:
    tb = beat * BEAT
    g = thin_at(tb); s = sag_at(tb)
    bloom = 1.25 if 1.9 <= tb < 3.3 else 1.0                  # the reward: the tune swells
    add(piano(m, dur + 0.3, 0.55 * g * bloom, s), tb, 0.2)

# ---------------------------------------------------------------- room, limiter, the middle cycle
ir_t = T(0.7); rev = np.zeros_like(buf)
for ch in range(2):
    ir = (rng.normal(0, 1, len(ir_t)) * np.exp(-ir_t / 0.16)).astype(np.float32); ir[: int(SR * 0.012)] = 0
    nf = 1 << int(np.ceil(np.log2(len(buf) + len(ir))))
    full = np.fft.irfft(np.fft.rfft(buf[:, ch], nf) * np.fft.rfft(ir, nf), nf)
    rev[:, ch] = full[: len(buf)]; rev[: len(full) - len(buf), ch] += full[len(buf):][: len(buf)]
rev /= max(np.abs(rev).max(), 1e-9)
mix = buf / np.abs(buf).max() * 0.8 + rev * 0.14


def save(name, a):
    with wave.open(name, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())


def load(name):
    with wave.open(name, "rb") as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768


os.makedirs(OUT, exist_ok=True)
GAIN = os.environ.get("GAIN", "5.5"); LIM = os.environ.get("LIM", "0.62")
save(OUT + "/raw3.wav", mix / np.abs(mix).max() * 0.5)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", OUT + "/raw3.wav", "-af",
                "highpass=f=30,lowpass=f=15000,volume=%sdB,alimiter=limit=%s:attack=3:release=60:level=disabled" % (GAIN, LIM),
                OUT + "/lim3.wav"], check=True)
x = load(OUT + "/lim3.wav")
print("cycles 2 and 3 equal: %.5f" % float(np.abs(x[n:2 * n] - x[2 * n:3 * n]).max()))
mid = x[n:2 * n].copy()
save(OUT + "/one_more.wav", mid); save(OUT + "/one_more_x3.wav", np.concatenate([mid, mid, mid]))
