"""DADDY'S HOME loop 1: the POP with the Runway take (plan section 8, gag 2) cut into its scene.
Ours: the tap, the hand leaving, the beat before, the green lamp and the coffee. Runway's: the puff, the filter's flight, the
note's fall. Where the take did not move anything our own drawing stays (composite), so only the moving things are Runway's.
  python3 dh_loop1_pop.py TAKE.mp4 S5.wav OUT_DIR A|B
  A: the whole POP in one shot, then the filter lands.  B: cut on the filter's exit; the note and the lamp before "All clear." """
import os
import subprocess
import sys

import cairo
import cv2
import numpy as np

import cs_sfx as fx
import dh_loop1_film as F
import dh_loop1_rw as RW

L, dp, DF = RW.L, RW.dp, RW.DF
A5 = L.A5
FLOOR = (800, 462)
OUT_AT = 34                                                  # the take's frame with the filter gone by the left edge
NOTE_END = 78
HELD, NOTE_Y = 22, 590                                       # from this frame the machine stands still again; the note is below this row


def arr(s):
    s.flush(); return np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data())[..., :3].copy()


def on_top(k):
    dp.wet_filter(k, L.MX + 38 * L.MS, L.MB - 143 * L.MS, 0.55 * L.MS, 0.0)


def with_over(sid, fn, call):
    keep = L.OVER.get(sid); L.OVER[sid] = fn(keep)
    try:
        return call()
    finally:
        L.OVER[sid] = keep


def tap(back, touch, sid="7.2a'"):
    def f(old):
        def g(k, b, t, tt, n):
            on_top(k); c = k.c; q = L.MS / L.V5.MZ; c.save(); c.translate(L.MX, L.MB); c.scale(-q, q); c.translate(-L.V5.MX, -L.V5.MY)
            L.V5.brush_hand(k, back, touch); c.restore()
        return g
    return arr(with_over(sid, f, lambda: L.frame(sid, 0, 2)[0]))


def fixed(i):
    """the machine works: lamp, coffee, steam; its note on the floor"""
    return arr(with_over("7.2a''", lambda old: lambda k, *a: RW.sheet_on_floor(k, *FLOOR), lambda: L.frame("7.2a''", i, 2)[0]))


def hung(T):
    """the note still on the dead machine, the filter gone"""
    p = T.b.copy(); p[NOTE_Y:] = T.a[NOTE_Y:]; return p


class Take:
    def __init__(self, path):
        cap = cv2.VideoCapture(path); self.f = []
        while True:
            ok, x = cap.read()
            if not ok:
                break
            self.f.append(cv2.resize(x, (1080, 1920), interpolation=cv2.INTER_CUBIC))
        self.a, self.b = arr(RW.g2(0)), arr(RW.g2(1)); x = self.f[0].reshape(-1, 3)[::97].astype(float); y = self.a.reshape(-1, 3)[::97].astype(float)
        self.fit = [np.polyfit(x[:, i], y[:, i], 1) for i in range(3)]; self.lut = np.array([[np.clip(p[0] * v + p[1], 0, 255) for p in self.fit] for v in range(256)], np.uint8)
        print("take", len(self.f), "colour fit", [tuple(np.round(p, 3)) for p in self.fit])

    def __call__(self, i):
        x = cv2.LUT(self.f[i], self.lut[None]); bl = lambda q: cv2.GaussianBlur(q, (0, 0), 5).astype(int)
        blank = self.b.copy(); y0, y1, x0, x1 = 1600, 1730, 230, 670; blank[y0:y1, x0:x1] = self.a[y0:y1, x0:x1]      # the room with neither filter nor note
        d = np.abs(bl(x) - bl(blank)).max(2); m = (d > 9).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        m = np.isin(lab, [j for j in range(1, n) if st[j, 4] > 260]).astype(np.uint8); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
        w = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)[..., None]
        return (x * w + blank * (1 - w)).round().astype(np.uint8), float(m.mean())


def landing(i):
    if i == 0:
        return arr(RW.g3(0))
    return arr(L.frame("7.3", i, 2, setup="B2")[0])


def build(take, ver):
    """[(name, picture, drawings it holds)]"""
    T = Take(take); seq = []; add = lambda n, p, h=1: seq.append((n, p, h))
    for b in (34, 26, 18, 12, 8):
        add("tap", tap(b, False, "7.2a"))
    for b, t in ((8, False), (0, True), (0, True), (6, False), (26, False), (70, False), (130, False)):
        add("tap", tap(b, t))
    add("beat", T.a, 4); cov = []

    def pic(i, part=None):
        """part "up": the note still hangs (ours below the jolt); "down": the puff is long gone (ours above the note)"""
        p, c = T(i); cov.append((i, round(c, 3)))
        if part == "up" and i >= HELD:
            p[NOTE_Y:] = T.a[NOTE_Y:]
        elif part == "down":
            p[:NOTE_Y] = T.b[:NOTE_Y]
        return p
    for i in range(12, OUT_AT, 2):
        add("pop", pic(i, "up" if ver == "B" else None))

    def note():
        for i in ([22, 24, 28, 32] if ver == "B" else []) + [36] + list(range(46, NOTE_END, 4)):      # its hover at 36-44 is short
            add("note", pic(i, "down" if ver == "B" else None))
        add("note", T.b)
        for i in range(7):
            add("lamp", fixed(i))
    if ver == "A":
        note()
    for i in range(0, 13):
        add("land", landing(i))
    L.BUB[0] = True
    for i in range(20):
        add("robot", arr(L.frame("7.3b", i, 2)[0]))
    if ver == "B":
        L.BUB[0] = False; add("note", hung(T)); note(); L.BUB[0] = True
    old = L.OVER["7.4"]
    for i in range(12):
        add("clear", arr(with_over("7.4", lambda o: lambda k, *a: (RW.sheet_on_floor(k, *FLOOR), o(k, *a)), lambda: L.frame("7.4", i, 2)[0])))
    print("share of Runway's pixels", cov); return seq


def sound(seq, s5, wav):
    import soundfile as sf
    SR = 48000; at, n = {}, 0
    for name, _, h in seq:
        at.setdefault(name, n / 12.0); n += h
    x = np.zeros(int(n / 12.0 * SR)); film, _ = sf.read(s5); T0 = A5.sc.T0

    def put(a, t, g=1.0):
        i = int(t * SR); a = np.asarray(a)[:max(0, len(x) - i)]; x[i:i + len(a)] += a * g

    def cut(a, b, t):
        y = film[int(a * SR):int(b * SR)].copy(); e = np.linspace(0, 1, 480); y[:480] *= e; y[-480:] *= e[::-1]; put(y, t)
    put(fx.tap(400.0), at["tap"] + 5.5 / 12, 0.5); put(fx.whirr(0.4), at["tap"] + 6 / 12.0, 0.25)
    put(fx.pop(), at["pop"], 1.0); put(fx.whoosh(0.4), at["pop"] + 0.05, 0.6); put(fx.whoosh(0.3), at["land"] - 0.02, 0.35)
    put(fx.rustle(0.5), at["note"] + 0.25, 0.35); put(fx.rustle(0.2), at["lamp"] - 0.2, 0.5); put(fx.key(), at["lamp"], 0.8)
    put(fx.step(), at["land"] + 0.09, 0.8); put(fx.rustle(0.2), at["land"] + 0.09, 0.7)
    cut(T0["7.3b"], T0["7.3b"] + 20 / 12.0, at["robot"]); cut(T0["7.4"], T0["7.4"] + 1.0, at["clear"])
    sf.write(wav, x * 0.9 / max(0.9, np.abs(x).max()), SR); return n / 12.0


if __name__ == "__main__":
    take, s5, out, ver = [os.path.abspath(p) if j < 3 else p for j, p in enumerate(sys.argv[1:5])]
    os.makedirs(out, exist_ok=True); RW.install(); RW.LEGS.update({"7.3"}); L.BUB[0] = False
    seq = build(take, ver); lst = open("%s/%s.txt" % (out, ver), "w")
    for j, (n, p, h) in enumerate(seq):
        f = "%s/%s_%03d.png" % (out, ver, j); cv2.imwrite(f, p); lst.write("file '%s'\nduration %.6f\n" % (f, h / 12.0))
    lst.write("file '%s'\n" % f); lst.close(); d = sound(seq, s5, "%s/%s.wav" % (out, ver))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "%s/%s.txt" % (out, ver), "-i", "%s/%s.wav" % (out, ver), "-vf",
                           "fps=30,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-af", "loudnorm=I=-15:TP=-2,aresample=48000", "-t", "%.3f" % d, "-c:v", "libx264", "-crf", "17", "-colorspace", "bt709",
                           "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "%s/pop_%s.mp4" % (out, ver)])
    print(ver, round(d, 2), "s", [(n, h) for n, _, h in seq if n in ("beat",)])
