"""DADDY'S HOME loop 1: the opening (plan section 8, gag 1): DAD rings, the wide office (the logo, the first client, Don with his
feet up), the camera goes in on him, he freezes, the seat falls (Runway take, 58-88), he is up and straightens his vest.
  python3 dh_loop1_open.py OPEN.mp4 OUT"""
import os
import subprocess
import sys

import cv2
import numpy as np

import cs_sfx as fx
import dh_loop1_film as F
import dh_loop1_flight as FL

P, RW, L, O = FL.P, FL.RW, FL.L, FL.O
WIDE = (438, 360, 1.35)
STILL, GO = 5, 17                                            # 30ths: the wide holds, then goes in to camera A
DROP = [58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 84, 88]


class Drop(FL.Land):
    def __init__(self, path):
        cap = cv2.VideoCapture(path); self.f = []
        while True:
            ok, x = cap.read()
            if not ok:
                break
            self.f.append(cv2.resize(x, (1080, 1920), interpolation=cv2.INTER_CUBIC))
        self.a, self.b = P.arr(RW.KEYS["g1_first"]()), P.arr(RW.KEYS["g1_last"]()); x, y = [q.reshape(-1, 3)[::97].astype(float) for q in (self.f[0], self.a)]
        fit = [np.polyfit(x[:, i], y[:, i], 1) for i in range(3)]; self.lut = np.array([[np.clip(p[0] * v + p[1], 0, 255) for p in fit] for v in range(256)], np.uint8)

    def __call__(self, i):
        self.before = self.after = self.a if i < 70 else self.b; return super().__call__(i)


def zoom():
    """[(picture, seconds)]: drawn at every 30th by the scene itself, so it is as sharp as the stills"""
    a = O.CAMS["A"][0]; out = []; n = STILL + GO + 5
    for f in range(n):
        u = min(1.0, max(0.0, (f - STILL) / float(GO))); u = u * u * (3 - 2 * u); z = WIDE[2] * (a[2] / WIDE[2]) ** u; q = (1 / z - 1 / WIDE[2]) / (1 / a[2] - 1 / WIDE[2])
        O.CAMS["PP"] = ((WIDE[0] + (a[0] - WIDE[0]) * q, WIDE[1] + (a[1] - WIDE[1]) * q, z), "in"); i = int(f * 12 / 30.0)
        out.append((P.arr(L.frame("0.2a", i % 4, 2, setup="PP")[0] if f < STILL + GO - 7 else L.frame("0.2a'", 2, 2, setup="PP")[0]), 1 / 30.0))
    return out


def build(take):
    seq = []; add = lambda n, p, s=1 / 12.0: seq.append((n, p, s)); D = Drop(take); L.BUB[0] = False
    for i in range(5):
        add("dad", P.arr(F.insert(1, "0.1", i, 2)))
    for p, s in zoom():
        add("zoom", p, s)
    for i in DROP:
        add("drop", D(i))
    for i in range(6):
        add("up", P.arr(L.frame("0.2c", i, 2)[0]))
    return seq


def sound(seq, wav):
    import soundfile as sf
    SR = 48000; at, n = {}, 0.0
    for name, _, h in seq:
        at.setdefault(name, n); n += h
    x = np.zeros(int(n * SR))

    def put(a, t, g=1.0):
        i = int(t * SR); a = np.asarray(a)[:max(0, len(x) - i)]; x[i:i + len(a)] += a * g
    put(fx.ring(0.78), 0.02, 0.35); put(fx.ring(0.40), at["zoom"] + 0.62, 0.22); put(fx.ring(0.40), at["up"] + 0.02, 0.26)
    hit = at["drop"] + 6.5 / 12; put(fx.whoosh(0.5), hit - 0.42, 0.6); put(fx.sweep(900.0, 180.0, 0.32), hit - 0.30, 0.18); put(fx.step(), hit, 1.0); put(fx.tap(95.0), hit + 0.02, 0.8); put(fx.tap(140.0), hit + 0.17, 0.35)
    put(fx.rustle(0.3), at["up"] + 0.1, 0.4); sf.write(wav, x * 0.9 / max(0.9, np.abs(x).max()), SR); return n


if __name__ == "__main__":
    take, out = [os.path.abspath(p) for p in sys.argv[1:3]]; os.makedirs(out, exist_ok=True); RW.install(); RW.LEGS.update({"7.3", "0.2c"})
    seq = build(take); lst = open(out + "/open.txt", "w")
    for j, (n, p, h) in enumerate(seq):
        f = "%s/open_%03d.png" % (out, j); cv2.imwrite(f, p); lst.write("file '%s'\nduration %.6f\n" % (f, h))
    lst.write("file '%s'\n" % f); lst.close(); d = sound(seq, out + "/open.wav")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", out + "/open.txt", "-i", out + "/open.wav", "-vf", "fps=30,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-af",
                           "loudnorm=I=-15:TP=-2,aresample=48000", "-t", "%.3f" % d, "-c:v", "libx264", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out + "/open.mp4"])
    print("open", round(d, 2), "s")
