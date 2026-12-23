"""DADDY'S HOME loop 1: POP -> the filter over the whole office -> Don's head (Runway takes of gags 2 and 3; the flight is ours).
The office is drawn once as a wide picture (16:9 and more); the 9:16 camera runs along it after the filter. No credits.
  python3 dh_loop1_flight.py POP.mp4 LAND.mp4 S5.wav OUT cut|pan"""
import os
import subprocess
import sys

import cairo
import cv2
import numpy as np

import cs_sfx as fx
import dh_loop1_pop as P
from kit import Ctx

RW, L, dp, O = P.RW, P.L, P.dp, P.L.O
A5 = P.A5
Z, CY, X0, N = 3.1, 349.0, 365.0, 4                          # the wide picture: N tiles of 540/Z units
TW = 540 / Z
DRIPS = [True]
PEOPLE_DX = 45                                               # Sofía and Mom step aside: between the throne and the desk
none = lambda *a, **k: None


def wide():
    """the office from the throne to the door, everyone in his place, the filter gone, the note still up"""
    room0, off = O.room, L.OFF.get("7.2b")

    def room(k, name, behind=(), front=(), **kw):
        kw["machine"] = "broken"; return room0(k, name, behind=list(behind) + [lambda k_: L._pam_home("7.1a")(k_, {}, 0, 0, 0)], front=front, **kw)
    T = []
    for i in range(N):
        O.CAMS["PP"] = ((X0 + TW * (i + .5), CY, Z), "wide")
        if i == 0:
            T.append(P.arr(RW.patched(dp, "wet_filter", lambda f: none, lambda: RW.shot("7.3", 0, "PP", face=75)))); continue
        O.room = room; L.OFF["7.2b"] = (L.DX + PEOPLE_DX, L.DY)
        try:
            T.append(P.arr(RW.patched(L.ds, "_lines", lambda f: none, lambda: RW.patched(L.V5.ds, "_lines", lambda f: none, lambda: RW.patched(dp, "wet_filter", lambda f: none, lambda: no_dash(lambda: L.frame("7.2b", 2, 2, setup="PP")[0]))))))
        finally:
            O.room = room0; L.OFF.pop("7.2b") if off is None else L.OFF.__setitem__("7.2b", off)
    O.CAMS["PP"] = ((X0 + TW * .5, CY, Z), "wide"); O.room = room; L.OFF["7.2b"] = (L.DX + PEOPLE_DX, L.DY)          # Sofía's hair reaches into Don's tile
    try:
        q = P.arr(RW.patched(L.ds, "_lines", lambda f: none, lambda: RW.patched(dp, "wet_filter", lambda f: none, lambda: no_dash(lambda: L.frame("7.2b", 2, 2, setup="PP")[0]))))
    finally:
        O.room = room0; L.OFF.pop("7.2b") if off is None else L.OFF.__setitem__("7.2b", off)
    x = int((519 - X0) * Z * 2); T[0][:, x:] = q[:, x:]
    return np.hstack(T)


def no_dash(call):
    """7.2b's dashed trail behind its own filter: not drawn"""
    keep = cairo.Context.set_dash
    d0 = A5.sc.DRAW["7.2b"]

    class C:                                                 # the context with strokes off while a dash is set
        def __init__(s, c):
            s.__dict__["c"], s.__dict__["d"] = c, False

        def __getattr__(s, a):
            if a == "set_dash":
                def f(v, *r):
                    s.__dict__["d"] = bool(list(v)); return s.c.set_dash(v, *r)
                return f
            if a == "stroke" and s.d:
                return s.c.new_path
            return getattr(s.c, a)

    def d(s_, k, *a):
        c = k.c; k.c = C(c)
        try:
            return d0(s_, k, *a)
        finally:
            k.c = c
    A5.sc.DRAW["7.2b"] = d
    try:
        return call()
    finally:
        A5.sc.DRAW["7.2b"] = d0


class Land:
    def __init__(self, path):
        cap = cv2.VideoCapture(path); self.f = []
        while True:
            ok, x = cap.read()
            if not ok:
                break
            self.f.append(cv2.resize(x, (1080, 1920), interpolation=cv2.INTER_CUBIC))
        a = P.arr(RW.g3(0)); self.before = P.arr(RW.patched(dp, "wet_filter", lambda f: none, lambda: RW.shot("7.3", 0, "B2", face=75))); self.after = P.arr(RW.g3(1))
        x, y = [q.reshape(-1, 3)[::97].astype(float) for q in (self.f[0], a)]; fit = [np.polyfit(x[:, i], y[:, i], 1) for i in range(3)]
        self.lut = np.array([[np.clip(p[0] * v + p[1], 0, 255) for p in fit] for v in range(256)], np.uint8)

    def __call__(self, i):
        ref = self.before if i < 17 else self.after; x = cv2.LUT(self.f[i], self.lut[None]); bl = lambda q: cv2.GaussianBlur(q, (0, 0), 4).astype(int)
        m = (np.abs(bl(x) - bl(ref)).max(2) > 12).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        m = np.isin(lab, [j for j in range(1, n) if st[j, 4] > 90]).astype(np.uint8); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27)))
        w = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)[..., None]; self.share = float(m.mean()); return (x * w + ref * (1 - w)).round().astype(np.uint8)


# the camera's middle and the filter (x, y, turn) at each twelfth from the take's frame 20 on
CAM = [815, 812, 802, 778, 738, 682, 612, 538, 478, 448.6]
FLY = [None, None, None, (742, 219, -1.9), (708, 218, -2.7), (664, 219, -3.6), (612, 221, -4.6), (560, 225, -5.6), (520, 231, -6.5), (503, 237, -7.0)]
IDX = [20, 22, 24, 26, 28, 30, 32, 34, 34, 34]


def pan(pop, w):
    """[(picture, seconds)] at 30 a second: the camera glides, the drawings stay on twelfths"""
    s = Z * 2; out = []; ly = lambda y: (y - (CY - 480 / Z)) * s; lx = lambda x: (x - X0) * s; e2 = O.CAMS["E2"][0]
    zs = np.interp(np.arange(len(CAM)), [0, len(CAM) - 1], [e2[2], O.CAMS["B2"][0][2]]); cys = np.interp(np.arange(len(CAM)), [0, len(CAM) - 1], [e2[1], O.CAMS["B2"][0][1]]); layers = []
    for j, i in enumerate(IDX):
        base = w.copy(); p = pop(i).copy()
        if i >= 22:
            p[P.NOTE_Y:] = pop.a[P.NOTE_Y:]
        if FLY[j]:
            p[:330, :150] = pop.b[:330, :150]                # Runway's own filter off: ours goes on from there
        q = s / (e2[2] * 2); M = np.float32([[q, 0, lx(e2[0] - 270 / e2[2])], [0, q, ly(e2[1] - 480 / e2[2])]])
        W = base.shape[1]; o = cv2.warpAffine(p, M, (W, 1920), flags=cv2.INTER_AREA); k = cv2.warpAffine(np.full(p.shape[:2], 255, np.uint8), M, (W, 1920)); base[k > 250] = o[k > 250]
        if FLY[j]:
            x, y, a = FLY[j]; su = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, 1920); c = cairo.Context(su); c.scale(s, s); c.translate(-X0, -(CY - 480 / Z))
            dp.wet_filter(Ctx(c, 0), x, y, FS[j], a, drips=DRIPS[0])
            su.flush(); g = np.ndarray((1920, W, 4), np.uint8, su.get_data()); al = g[..., 3:].astype(np.float32) / 255; base = (g[..., :3] + base * (1 - al)).round().astype(np.uint8)
        layers.append(base)
    n = int(round(len(IDX) * 30 / 12.0)); prev = None
    for f in range(n):
        t = f * 12 / 30.0; j = min(len(IDX) - 1, int(t + 1e-6)); u = min(len(CAM) - 1, t)
        cx, z, cy = [float(np.interp(u, np.arange(len(CAM)), v)) for v in (CAM, zs, cys)]; q = z / Z
        im = cv2.warpAffine(layers[j], np.float32([[q, 0, 540 - lx(cx) * q], [0, q, 960 - ly(cy) * q]]), (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        v = 0 if prev is None else abs(cx - prev) * z * 2; prev = cx; b = int(v * 0.22) | 1
        out.append((cv2.blur(im, (b, 1)) if b > 5 else im, 1 / 30.0))
    return out


FS = [0, 0, 0, 0.42, 0.46, 0.51, 0.57, 0.64, 0.71, 0.77]        # it comes nearer as it flies: from the machine's size to the landing's


def build(pop_mp4, land_mp4, how):
    seq = []; add = lambda n, p, s=1 / 12.0: seq.append((n, p, s)); pop = P.Take(pop_mp4); land = Land(land_mp4)
    for b in (34, 26, 18, 12, 8):
        add("tap", P.tap(b, False, "7.2a"))
    for b, t in ((8, False), (0, True), (0, True), (6, False), (26, False), (70, False), (130, False)):
        add("tap", P.tap(b, t))
    add("beat", pop.a, 4 / 12.0)

    def up(i):
        p = pop(i)[0]
        if i >= P.HELD:
            p[P.NOTE_Y:] = pop.a[P.NOTE_Y:]
        return p
    for i in range(12, 20 if how == "pan" else P.OUT_AT, 2):
        add("pop", up(i))
    if how == "pan":
        w = wide(); cv2.imwrite(OUT + "/wide.png", w); one = lambda i: pop(i)[0]; one.a, one.b = pop.a, pop.b
        for p, s in pan(one, w):
            add("pan", p, s)
    for i in list(range(2 if how == "pan" else 0, 28, 2)) + [40, 52, 64, 76, 88]:
        add("land", land(i))
    add("hold", land.after, 4 / 12.0); L.BUB[0] = True
    for i in range(20):
        add("robot", P.arr(L.frame("7.3b", i, 2)[0]))
    return seq


def sound(seq, s5, wav, how):
    import soundfile as sf
    SR = 48000; at, n = {}, 0.0
    for name, _, h in seq:
        at.setdefault(name, n); n += h
    x = np.zeros(int(n * SR)); film, _ = sf.read(s5); T0 = A5.sc.T0

    def put(a, t, g=1.0):
        i = int(t * SR); a = np.asarray(a)[:max(0, len(x) - i)]; x[i:i + len(a)] += a * g
    put(fx.tap(400.0), at["tap"] + 5.5 / 12, 0.5); put(fx.whirr(0.4), at["tap"] + 0.5, 0.25); put(fx.pop(), at["pop"], 1.0); put(fx.whoosh(0.4), at["pop"] + 0.05, 0.5)
    if how == "pan":
        put(fx.whoosh(0.85), at["pan"] + 0.1, 0.9)
    hit = at["land"] + (7.5 if how == "pan" else 8.5) / 12; put(fx.whoosh(0.35), hit - 0.4, 0.45); put(fx.step(), hit, 1.0); put(fx.rustle(0.25), hit, 0.9)
    a = film[int(T0["7.3b"] * SR):int((T0["7.3b"] + 20 / 12.0) * SR)].copy(); e = np.linspace(0, 1, 480); a[:480] *= e; a[-480:] *= e[::-1]; put(a, at["robot"])
    sf.write(wav, x * 0.9 / max(0.9, np.abs(x).max()), SR); return n


if __name__ == "__main__":
    a, b, s5, OUT = [os.path.abspath(p) for p in sys.argv[1:5]]; how = sys.argv[5]; os.makedirs(OUT, exist_ok=True)
    RW.install(); RW.LEGS.update({"7.3"}); L.BUB[0] = False
    seq = build(a, b, how); lst = open("%s/%s.txt" % (OUT, how), "w")
    for j, (n, p, h) in enumerate(seq):
        f = "%s/%s_%03d.png" % (OUT, how, j); cv2.imwrite(f, p); lst.write("file '%s'\nduration %.6f\n" % (f, h))
    lst.write("file '%s'\n" % f); lst.close(); d = sound(seq, s5, "%s/%s.wav" % (OUT, how), how)
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "%s/%s.txt" % (OUT, how), "-i", "%s/%s.wav" % (OUT, how), "-vf", "fps=30,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                           "-af", "loudnorm=I=-15:TP=-2,aresample=48000", "-t", "%.3f" % d, "-c:v", "libx264", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k",
                           "-movflags", "+faststart", "%s/flight_%s.mp4" % (OUT, how)])
    print(how, round(d, 2), "s")
