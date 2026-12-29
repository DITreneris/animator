#!/usr/bin/env python3
"""Lips of a talking clip against OUR voice (lesson 325, Zoe "Anonymous", 29 Dec).

A generated clip speaks the line with its own voice and its own timing. The film keeps our voice, so the clip's pictures must be
shown at other times. This lines the two recordings of the same words up sound by sound (dynamic time warping of their spectra)
and gives the table the film needs: at second u of our line, show second c of the clip.

  python3 tools/clip_lips.py OURS.wav CLIP.mp4 --clip 5.18,6.75 [--ours 0,1.0] [--step .08]     prints the table ((u, c), ...)
  python3 tools/clip_lips.py OURS.wav CLIP.mp4 --clip 5.18,6.75 --check "((0, 5.2), (1, 6.7))"  how far an existing table is off
  python3 tools/clip_lips.py --self-test

--clip and --ours are the seconds of the line in each file; cut them close to the words. The check FAILS over 60 ms on average or
150 ms at worst. It measures timing only: it does not see the picture, and it is not a listen. Needs numpy and ffmpeg."""
import argparse
import ast
import subprocess
import sys
import numpy as np

SR, HOP, WIN, MEAN_MS, MAX_MS = 16000, 160, 400, 60, 150


def load(path, a=0., b=None):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16) / 32768.
    return x[int(a * SR):None if b is None else int(b * SR)]


def features(x):
    """13 cepstral numbers and their slope every 10 ms, each brought to the same scale: the words count, not whose voice it is"""
    x = np.append(x[0], x[1:] - .97 * x[:-1]); f = np.stack([x[i:i + WIN] * np.hanning(WIN) for i in range(0, len(x) - WIN, HOP)]); s = np.abs(np.fft.rfft(f, 512)) ** 2
    mel = np.linspace(0, 2595 * np.log10(1 + 7000 / 700), 28); b = np.floor(513 * 700 * (10 ** (mel / 2595) - 1) / SR).astype(int)
    m = np.log(np.stack([s[:, b[i]:max(b[i + 2], b[i] + 1)].mean(1) for i in range(26)], 1) + 1e-6)
    c = np.stack([(m * np.cos(np.pi * k * (np.arange(26) + .5) / 26)).sum(1) for k in range(13)], 1); c[:, 0] *= .6; c = (c - c.mean(0)) / (c.std(0) + 1e-6)
    return np.hstack([c, np.gradient(c, axis=0)])


def path(x, y):
    """-> seconds in x, seconds in y, matched pairs"""
    d = np.sqrt(((x[:, None] - y[None]) ** 2).sum(2)); n, m = d.shape; c = np.full((n + 1, m + 1), 1e9); c[0, 0] = 0; back = np.zeros((n, m), int)
    for i in range(n):
        for j in range(m):
            q = (c[i, j], c[i, j + 1] + 2, c[i + 1, j] + 2); k = int(np.argmin(q)); back[i, j] = k; c[i + 1, j + 1] = d[i, j] + q[k]
    i, j, p = n - 1, m - 1, []
    while i >= 0 and j >= 0:
        p.append((i, j)); k = back[i, j]; i, j = (i - 1, j - 1) if k == 0 else (i - 1, j) if k == 1 else (i, j - 1)
    p = np.array(p[::-1]) * HOP / SR + WIN / 2 / SR
    return p[:, 0], p[:, 1]


def table(u, c, step=.08, slow=.35, fast=2.5):
    """smoothed, and never standing still or racing: between 0.35 and 2.5 times the clip's speed"""
    g = np.arange(0, u[-1] + step / 2, step); v = np.array([c[abs(u - q) < .05].mean() if (abs(u - q) < .05).any() else np.interp(q, u, c) for q in g]); v = np.convolve(np.pad(v, 1, "edge"), [.25, .5, .25], "valid")
    for i in range(1, len(v)): v[i] = min(max(v[i], v[i - 1] + slow * step), v[i - 1] + fast * step)
    return tuple((round(float(a), 2), round(float(b), 2)) for a, b in zip(g, v))


def error(u, c, t):
    e = np.abs(np.interp(u, *zip(*t)) - c) * 1000
    return e.mean(), e.max()


def self_test():
    rng = np.random.default_rng(1); T = np.arange(int(1.6 * SR)) / SR; f0 = 120 + 20 * np.sin(5 * T); ph = np.cumsum(f0) / SR * 2 * np.pi
    seg = np.minimum((T / .16).astype(int), 9); F = rng.uniform(300, 3000, (10, 3)); a = sum(np.sin(k * ph) * np.exp(-((k * f0 - F[seg, q]) / 180) ** 2) for k in range(1, 28) for q in range(3)) * .1 + rng.normal(0, .001, len(T))
    warp = lambda t: 1.6 * (t / 1.6) ** 1.35; b = np.interp(warp(T), T, a); u, c = path(features(b), features(a)); good, bad = error(u, c, table(u, c)), error(u, c, ((0, 0), (1.6, 1.6)))
    edges = np.arange(.16, 1.5, .16); at = 1.6 * (edges / 1.6) ** (1 / 1.35); true = np.abs(np.interp(at, *zip(*table(u, c))) - edges).max() * 1000                # only where the sound changes: inside one steady sound nothing can be told
    ok = good[0] <= MEAN_MS and good[1] <= MAX_MS and bad[1] > MAX_MS and true <= 100
    print("the found table: %.0f ms, worst %.0f; against the planted warp: worst %.0f ms; a straight stretch: worst %.0f ms (must fail)" % (*good, true, bad[1])); print("SELF-TEST", "OK" if ok else "FAIL"); return ok


if __name__ == "__main__":
    if "--self-test" in sys.argv: sys.exit(not self_test())
    p = argparse.ArgumentParser(); p.add_argument("ours"); p.add_argument("clip_file"); p.add_argument("--clip", required=True); p.add_argument("--ours", dest="span", default="0,"); p.add_argument("--step", type=float, default=.08); p.add_argument("--check"); a = p.parse_args()
    s = lambda q: [float(v) if v else None for v in q.split(",")]; o0, o1 = s(a.span); c0, c1 = s(a.clip); u, c = path(features(load(a.ours, o0 or 0., o1)), features(load(a.clip_file, c0, c1))); c = c + c0
    t = ast.literal_eval(a.check) if a.check else table(u, c, a.step); m, w = error(u, c, t)
    if not a.check: print("(" + ", ".join("(%.2f, %.2f)" % q for q in t) + ")")
    ok = m <= MEAN_MS and w <= MAX_MS; print("LIPS %s: off by %.0f ms on average, %.0f ms at worst (limits %d and %d)" % ("OK" if ok else "FAIL", m, w, MEAN_MS, MAX_MS)); sys.exit(not ok)
