"""Sound for I Will Replace You v3 (11 Dec): the v2 release's mix (voices, stings, room: its Kokoro takes are not kept,
so the track is taken from uptimez_iwry_anim_v2_1080.mp4) plus v3's bolt: her fingertip's tick at the flick (24.43) and
the bolt landing on the counter at frame 0 (0.25), after v2's own floor clink (24.82). Foley shapes as sound_iwry.py.
Usage: python3 sound_iwry_v3.py V2_MP4 OUT_WAV"""
import subprocess
import sys
import numpy as np
import soundfile as sf

SR, DUR = 48000, 25.0
L = int(SR * DUR)
rng = np.random.default_rng(23)


def tt(d):
    return np.arange(int(SR * d)) / SR


def lp(x, n):
    return np.convolve(x, np.ones(n) / n, mode="same")


def noise(d):
    return rng.standard_normal(int(SR * d))


def add(buf, a, t0, g=1.0):                   # tails wrap across the loop point
    i = int(t0 * SR)
    for j in range(len(a)):
        buf[(i + j) % L] += a[j] * g


def tick(f=3000):
    t = tt(0.05)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 160)


def clank():
    t = tt(0.7)
    return (sum(np.sin(2 * np.pi * f * t) * g * np.exp(-t * k) for f, g, k in
                ((520, 1, 7), (1230, 0.6, 9), (2890, 0.35, 14), (4100, 0.2, 18)))
            + lp(noise(0.7), 2) * np.exp(-t * 60) * 0.6)


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).astype(np.float64)[:L]
    a = np.pad(a, (0, L - len(a)))
    fx = np.zeros(L)
    add(fx, tick(3400), 24.43, 0.18)          # her fingertip on the bolt's head
    out = a + fx
    sf.write(dst, np.stack([out, out], 1), SR, subtype="FLOAT")
    print("peak", round(float(np.max(np.abs(out))), 3))
