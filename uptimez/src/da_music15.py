"""The Double Agent's music (30 Dec, Tomas: one reusable Runway theme for all its parts): a 20 s bed at 120 BPM, cut in cells of two bars
(A, B: bass and snaps; C, D: with the chords; E: the last chord's ring-out) and laid under a finished film. The picture is copied.
The bar is stretched (varispeed, under 4 %) so whole bars fill the film and the loop's seam falls on a downbeat.
python3 da_music15.py <theme.mp3> <15a1|15a2> <film.mp4> <its mix.f32> <out.mp4>"""
import subprocess
import sys

import numpy as np
from scipy.signal import butter, resample, sosfiltfilt

SR = 48000
CELL = {"A": 0.0, "B": 4.0, "C": 8.0, "D": 12.0, "E": 16.0}  # seconds in the theme; a cell is 4 s
# (cell, from bar, to bar), a bar = the film / BARS; the talk (s) where the bed steps back
FILMS = {
    # the bed stops on its chord as Don sinks behind the glass, after "An expense."; back on the first downbeat
    "15a1": dict(bars=6, cells=[("D", 0, 2), ("A", 2, 4), ("C", 4, 5.25), ("E", 5.25, 6)],
                 talk=[(.1, 1.78), (1.78, 3.0), (5.25, 6.2), (6.2, 7.5), (8.85, 9.85), (9.85, 11.0)]),
    # ... and here at the door's stop: nothing but the room under "That's for THEM!" and "Your rule, sweetheart."
    # (v16) the bed breaks off on the chord as his shoe hits the wall on his own line
    "15a2": dict(lift=1.4, bars=14, cells=[("A", 0, 2), ("B", 2, 4), ("A", 4, 6), ("C", 6, 7.71), ("E", 7.71, 10), ("A", 10, 12), ("B", 12, 14)],
                 talk=[(1.13, 3.13), (3.13, 4.78), (5.68, 7.38), (7.38, 8.38), (8.38, 9.83), (9.86, 11.26), (13.43, 14.53), (17.25, 20.05), (27.7, 29.0)]),
    # (31 Dec) 15b in two parts. Part 1: the bed breaks off on its chord with the star on her cardigan, back as she tries to peel it off
    "15b1": dict(lift=2.4, bars=12, cells=[("A", 0, 2), ("B", 2, 4), ("A", 4, 6), ("C", 6, 8.75), ("E", 8.75, 9.5), ("A", 9.5, 11), ("D", 11, 12)],
                 talk=[(1.5, 2.5), (2.62, 3.6), (3.72, 4.52), (6.73, 8.4), (8.58, 10.5), (12.47, 13.7), (15.22, 16.85)]),
    # part 2: nothing under the clip's click and the fall; back under "I will kill you!"
    "15b2": dict(lift=1.6, bars=8, cells=[("D", 0, 2), ("A", 2, 3.25), ("E", 3.25, 4.5), ("B", 4.5, 6.5), ("C", 6.5, 8)],
                 talk=[(.63, 1.4), (1.93, 2.87), (4.9, 6.38), (8.15, 9.55), (9.7, 10.77), (10.85, 11.6), (13.53, 16.0)]),
}
UNDER, GAP = -12.0, -8.0                                     # dB against the voices, on a phone's band: under talk, between lines


def band(x, lo, hi):
    return sosfiltfilt(butter(2, (lo, hi), "band", fs=SR, output="sos"), x)


def rms(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def theme(path):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32).astype(float)
    low = band(x, 50, 260)                                    # a phone plays nothing under ~200 Hz: the bass gets its overtones
    over = band(np.tanh(low / (np.abs(low).max() + 1e-9) * 4), 240, 1500)
    return 0.20 * low + 0.30 * over * np.abs(low).max() + 1.9 * band(x, 260, 14000)


def bed(x, film, n):
    f = FILMS[film]; bar = n / f["bars"]; out = np.zeros(n); k = bar / (2.0 * SR); pre, fade = int(.012 * SR), int(.05 * SR)
    for c, b0, b1 in f["cells"]:
        a = CELL[c]; a += 0 if c == "E" else (b0 % 2) * 2.0
        ln = 4.0 if c == "E" else (b1 - b0) * 2.0
        i0 = int(a * SR); src = np.concatenate([np.zeros(pre), x])[i0:i0 + int(ln * SR) + pre + fade]   # opens 12 ms before the beat
        y = resample(src, int(round(len(src) * k)))
        p, q = int(pre * k), int(fade * k)
        y[:p] *= np.linspace(0, 1, p); y[-q:] *= np.linspace(1, 0, q)
        if c == "E":                                          # its ring-out dies before the bed comes back
            m = int((b1 - b0) * bar) + p; y = y[:m]; r = min(m // 3, SR // 2); y[-r:] *= np.linspace(1, 0, r)
        at = int(round(b0 * bar)) - p
        np.add.at(out, np.arange(at, at + len(y)) % n, y)     # tails wrap over the seam
    return out


def main(th, film, mp4, mix, dst):
    v = np.fromfile(mix, np.float32).astype(float); n = len(v); x = bed(theme(th), film, n); t = np.arange(n) / SR
    talk = np.zeros(n)
    for a, b in FILMS[film]["talk"]:
        talk[(t >= a - .08) & (t <= b + .1)] = 1
    pv, px = band(v, 250, 6000), band(x, 250, 6000)
    fr = lambda s, m: np.array([np.sqrt(np.mean(s[i:i + 2400] ** 2)) for i in range(0, n - 2400, 2400) if m[i:i + 2400].all()])
    e = fr(pv, talk > 0); voice = 20 * np.log10(np.sqrt(np.mean(e[e > e.max() * .15] ** 2)))
    on = fr(px, np.ones(n)); lev = 20 * np.log10(np.sqrt(np.mean(on[on > on.max() * .1] ** 2)))
    x = x / 10 ** (lev / 20); c = 10 ** (9 / 20); x = np.tanh(x / c) * c       # its pluck peaks rounded off; level 0 dB now
    px = band(x, 250, 6000)
    g = np.full(n, GAP + voice)
    for a, b in FILMS[film]["talk"]:                          # under each line by that line's own level
        i, j = max(0, int((a - .08) * SR)), int((b + .1) * SR)
        g[i:j] = min(GAP + voice, UNDER + rms(v[i:j]) - max(rms(x[i:j]), -20), UNDER + rms(pv[i:j]) - max(rms(px[i:j]), -20))
    k = int(.12 * SR); w = np.hanning(2 * k + 1); w /= w.sum()
    g = np.convolve(np.concatenate([g[-k:], g, g[:k]]), w, "valid")
    m = x * 10 ** (g / 20); full = v + m
    raw = dst[:-4] + ".f32"; full.astype(np.float32).tofile(raw)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", raw, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-15:TP=-2:LRA=11,volume=%.1fdB,alimiter=limit=0.82:level=false" % FILMS[film].get("lift", 0), "-ar", str(SR), "-c:a", "aac", "-b:a", "160k", dst], check=True)
    print(film, "bar %.4f s, stretch %+.1f %%" % (n / FILMS[film]["bars"] / SR, 100 * (n / FILMS[film]["bars"] / SR / 2 - 1)))
    pm = band(m, 250, 6000)
    print("  s     mix   music (phone band)  talk")
    for i in range(0, n, SR):
        print("  %4.0f %6.1f %6.1f   %s" % (i / SR, rms(pv[i:i + SR]), rms(pm[i:i + SR]), "talk" if talk[i:i + SR].mean() > .4 else ""))
    print("  peak of the bed %.1f dB, of the mix %.1f dB; seam step %.4f" % (20 * np.log10(np.abs(m).max()), 20 * np.log10(np.abs(full).max()), abs(m[0] - m[-1])))
    import os
    os.remove(raw); m.astype(np.float32).tofile("/tmp/mus/bed_%s.f32" % film)


if __name__ == "__main__":
    main(*sys.argv[1:])
