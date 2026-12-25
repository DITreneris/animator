"""DADDY'S HOME loop 1: Mom's wipe with the Runway take v2 (plan section 8, gag 4). Ours: she knocks the filter off him (nobody
holds it: it falls to the floor), the licked thumb, the line's bubble. Runway's: the rubbing.
  python3 dh_loop1_wipe.py WIPE.mp4 S6.wav OUT"""
import os
import subprocess
import sys

import cairo
import cv2
import numpy as np

import cs_sfx as fx
import dh_loop1_film as F
import dh_loop1_flight as FL
import kit

P, RW, L, dp, O = FL.P, FL.RW, FL.L, FL.dp, FL.O
MH, A6 = L.MH, L.A6
CAM = "J2"
FIX = None                                                   # dh_loop1_fix, when the whole loop is built
FALL = [(448, 287, -0.16), (437, 272, -0.9), (421, 296, -2.0), (405, 352, -3.3), (391, 432, -4.8), (381, 500, -6.1)]
FLOOR = (380, 507, -0.12)
THUMB = (45, L.MH.mb.HY + 72)
WIPE = [8, 12, 18, 22, 28, 34, 40, 44]                       # his mouth is still open: she gets there before the line's end
CEO = [48, 51, 54, 58, 62, 66, 70, 74, 78, 82, 86]           # the lips pressed: "...the CEO!"


def over(s, x, y, a, size):
    """the filter in the office's units over a drawn frame"""
    cx, cy, z = O.CAMS[CAM][0]; c = cairo.Context(s); c.scale(2, 2); c.translate(270, 480); c.scale(z, z); c.translate(-cx, -cy)
    if (x, y, a) == FLOOR:
        c.set_source_rgba(0.1, 0.08, 0.06, 0.18); c.save(); c.translate(x + 1, y + 2); c.scale(24, 4.5); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    dp.wet_filter(kit.Ctx(c, 0), x, y, size, a, drips=y < 420 and not FIX); return s


def drawn(sid, i):
    """8.2, 8.2' as the film has them, the filter not in her hand"""
    return RW.patched(dp, "wet_filter", lambda f: lambda *a, **k: None, lambda: L.frame(sid, i, 2, setup=CAM)[0])


def bubble():
    """the line's own box, placed by the film on this shot: (picture, mask)"""
    L.BUB[0] = True; a = P.arr(RW.g4(0, False)); L.BUB[0] = False; b = P.arr(RW.g4(0, False))
    return a, cv2.dilate((np.abs(a.astype(int) - b).max(2) > 2).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0


class Wipe(FL.Land):
    def __init__(self, path):
        cap = cv2.VideoCapture(path); self.f = []
        while True:
            ok, x = cap.read()
            if not ok:
                break
            self.f.append(cv2.resize(x, (1080, 1920), interpolation=cv2.INTER_CUBIC))
        self.first, self.after = P.arr(RW.g4(0, False)), P.arr(RW.g4(1, False)); self.before = self.after
        x, y = [q.reshape(-1, 3)[::97].astype(float) for q in (self.f[0], self.first)]; fit = [np.polyfit(x[:, i], y[:, i], 1) for i in range(3)]
        self.lut = np.array([[np.clip(p[0] * v + p[1], 0, 255) for p in fit] for v in range(256)], np.uint8)


def setup():
    RW.install(); RW.LEGS.update({"7.3", "8.2'"}); L.BUB[0] = False; MH.no_filter()
    MH.SHOTS["8.2"] = dict(L="rest", R="up"); MH.SHOTS["8.2'"] = dict(L="rest", R="thumb"); L.A6.LICK_POSE[0] = "stand"
    G = L.ds.sb.mfs._body.__globals__; G["_tissue"] = L.MH.mb._tissue = lambda *a, **k: None; g = G["POSES"]; g["lick"] = tuple(g["lick"][:2]) + L.MH.mb._ik_low(1, *THUMB)      # the elbow low, her thumb up at her tongue


def build(take):
    seq = []; add = lambda n, p, h=1: seq.append((n, p, h / 12.0)); W = FIX.Wipe(take) if FIX else Wipe(take); say = FIX.held_line() if FIX else None
    for i in range(6):
        s = drawn("8.2", 3); x, y, a = FALL[i]; add("peel", P.arr(over(s, x, y, a, 0.62 - 0.02 * i)))
    L.BUB[0] = True
    for i in range(8):
        add("lick", P.arr(over(drawn("8.2'", i), *FLOOR, 0.52)))
    L.BUB[0] = False
    for i in WIPE:
        p = W(i)
        if say:                                              # the sentence is cut in half: its first bubble waits for the second
            p[say[1]] = say[0][say[1]]
        add("wipe", p)
    b, m = bubble()
    for i in CEO:
        p = W(i); p[m] = b[m]; add("ceo", p)
    add("hold", W.after, 3); L.BUB[0] = True
    for i in range(12):
        add("sit", P.arr(L.frame("SIT", i, 2)[0]))
    return seq


def sound(seq, s6, wav):
    import soundfile as sf
    from scipy.signal import butter, sosfilt
    SR = 48000; at, n = {}, 0.0
    for name, _, h in seq:
        at.setdefault(name, n); n += h
    x = np.zeros(int(n * SR)); v = np.asarray(A6.sc.WAV["8.2"], float); cut = int((A6.sc.T0["8.2''"] - A6.sc.AT["8.2"]) * SR)

    def put(a, t, g=1.0):
        i = int(t * SR); a = np.asarray(a)[:max(0, len(x) - i)]; x[i:i + len(a)] += a * g

    def fade(a):
        a = a.copy(); e = np.linspace(0, 1, 360); a[:360] *= e; a[-360:] *= e[::-1]; return a
    say = lambda a: fade(a); film, _ = sf.read(s6); g = np.sqrt(np.mean(film[int(1.0 * SR):int(1.5 * SR)] ** 2)) / max(1e-6, np.sqrt(np.mean(v[int(0.06 * SR):int(0.56 * SR)] ** 2)))
    put(say(v[:cut]), at["lick"] + 0.04, g); m = sosfilt(butter(4, 1250, "low", fs=SR, output="sos"), v[cut:]); put(say(m), at["ceo"], g * 1.7)      # through pressed lips
    put(fx.whoosh(0.2), at["peel"], 0.5); put(fx.tap(300.0), at["peel"] + 1 / 12.0, 0.5); put(fx.rustle(0.25), at["peel"] + 5 / 12.0, 0.6)
    for j in range(5):
        put(fx.scratch(0.12), at["wipe"] + 0.05 + j * 0.3, 0.22)
    put(fx.step(), at["sit"] + 0.08, 0.45); put(fx.tap(150.0), at["sit"] + 0.30, 0.35); sf.write(wav, x * 0.9 / max(0.9, np.abs(x).max()), SR); return n


if __name__ == "__main__":
    take, s6, out = [os.path.abspath(p) for p in sys.argv[1:4]]; os.makedirs(out, exist_ok=True); setup()
    seq = build(take); lst = open(out + "/wipe.txt", "w")
    for j, (n, p, h) in enumerate(seq):
        f = "%s/wipe_%03d.png" % (out, j); cv2.imwrite(f, p); lst.write("file '%s'\nduration %.6f\n" % (f, h))
    lst.write("file '%s'\n" % f); lst.close(); d = sound(seq, s6, out + "/wipe.wav")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", out + "/wipe.txt", "-i", out + "/wipe.wav", "-vf", "fps=30,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-af",
                           "loudnorm=I=-15:TP=-2,aresample=48000", "-t", "%.3f" % d, "-c:v", "libx264", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out + "/wipe.mp4"])
    print("wipe", round(d, 2), "s", [c for c in L.SAY.CHECKS if c[3]])
