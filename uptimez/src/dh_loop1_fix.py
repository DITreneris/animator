"""DADDY'S HOME loop 1, the pass after the two audits of v3 (lesson 309, Tomas "darom" 23 Dec): the coffee reads as coffee and not
as hair (in our drawings and over the two Runway takes), Father's tablet keeps its size when it turns, 16:59 holds and blinks
whole, "Mom! I'm..." stays until "...the CEO!", Don's head gives a little under her thumb."""
import math

import cairo
import cv2
import numpy as np

import dh_anim1 as A
import dh_gem_father as GF
import dh_loop1_wipe as WP
import kit

FL, P, RW, L, dp = WP.FL, WP.P, WP.RW, WP.L, WP.dp
LIGHT, SHINE, EDGE = (0.64, 0.39, 0.18), (0.86, 0.63, 0.38), (0.25, 0.14, 0.07)
GROW = [1.0]                                                 # how far the drops have run (the landing)
SHOW = [1.0, 1.0]                                            # the left one, the right one (the wipe)
RUNS = ((-19, -42, -33, 4.6), (2, -46, -11, 6.2), (27, -40, -33, 4.6))        # x, from, to, how fat: left, the long one between his brows, right
old_run = dp.coffee_run


def coffee_run(k, head, s, seed=0):
    """three wet drops from under the filter, each its own length: thin at the top, fat at the end, light brown, outlined, a shine"""
    c = k.c; c.save(); c.translate(*head); c.scale(s, s); c.set_line_join(1)
    for j, (x, y0, y1, w) in enumerate(RUNS):
        al = SHOW[1 if j == 2 else 0]; y = y0 + (y1 - y0) * GROW[0]
        if al <= 0 or GROW[0] <= 0.02:
            continue
        r = w * 0.72; top = min(y0, y - 2 * r); c.push_group(); c.move_to(x - w * 0.16, top)
        c.curve_to(x - w * 0.30, y - r * 1.9, x - r * 1.05, y - r * 1.2, x - r, y); c.arc_negative(x, y, r, math.pi, 0); c.curve_to(x + r * 1.05, y - r * 1.2, x + w * 0.30, y - r * 1.9, x + w * 0.16, top); c.close_path()
        c.set_source_rgb(*EDGE); c.set_line_width(2.6); c.stroke_preserve(); c.set_source_rgb(*LIGHT); c.fill()
        c.set_source_rgb(*SHINE); c.arc(x - r * 0.3, y - r * 0.1, r * 0.28, 0, 7); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(al)
    c.set_source_rgb(*EDGE); c.arc(-40, 62, 4.6, 0, 7); c.fill(); c.set_source_rgb(*LIGHT); c.arc(-40, 62, 3.2, 0, 7); c.fill(); c.restore()


# ---- the takes: Runway's long streaks off, ours on
def with_run(fn, call):
    dp.coffee_run = fn
    try:
        return call()
    finally:
        dp.coffee_run = coffee_run


class Land(FL.Land):
    def __init__(self, path):
        super().__init__(path); draw = lambda: RW.g3(1); self.none = P.arr(with_run(lambda *a, **k: None, draw)); self.f = [cv2.LUT(q, self.lut[None]) for q in self.f]; self.lut = np.repeat(np.arange(256, dtype=np.uint8)[:, None], 3, 1); self.full = self.after

    def __call__(self, i):
        self.after = self.none
        if i < 17:                                           # on its way: no drips on its rim, they read as little legs (both cold viewers)
            p = super().__call__(i); q = p.astype(int); m = (np.abs(q - np.array([30, 56, 92])).max(2) < 26).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
            m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); w = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.0)[..., None]; return (p * (1 - w) + self.before * w).round().astype(np.uint8)
        if i < 28:
            return super().__call__(i)
        GROW[0] = float(np.interp(i, [40, 88], [0.0, 1.0]))
        try:
            ref = P.arr(RW.g3(1))
        finally:
            GROW[0] = 1.0
        return ref                                           # after the splash only the coffee moves: the rest of the take is our own picture


class Wipe(WP.Wipe):
    """the rub: Runway's arm and faces, our coffee, and his head gives under the thumb"""
    def __init__(self, path):
        super().__init__(path); first = lambda: RW.g4(0, False); self.f = [cv2.LUT(q, self.lut[None]) for q in self.f]; self.lut = np.repeat(np.arange(256, dtype=np.uint8)[:, None], 3, 1)
        self.open = P.arr(with_run(lambda *a, **k: None, first)); self.keyed = self.open.copy(); self.shut = self.after; self.wet = P.arr(with_run(old_run, first)); self.unthumb(); self.n = 0; self.prev = None; self.kick = 0.0

    def unthumb(self):
        """both keys have her thumb on his temple: under it is the take's own picture from when she is off it (34)"""
        self.k = np.s_[HEAD[1] - 112:HEAD[1] - 28, HEAD[0] - 122:HEAD[0] - 58]; self.open[self.k] = self.f[34][self.k]; self.wet[self.k] = self.open[self.k]

    def run(self, i):
        j = self.n; self.n += 1; SHOW[:] = [(1, 1, 1, 0.6, 0, 0, 0, 0)[min(j, 7)], (1, 1, 1, 1, 1, 1, 0.8, 0.5)[min(j, 7)]]
        try:
            p = P.arr(RW.g4(0, False)); q = np.abs(p.astype(int) - self.keyed).max(2) > 2; o = self.open.copy(); o[q] = p[q]; return o
        finally:
            SHOW[:] = [1.0, 1.0]

    def __call__(self, i):
        """what neither the clean picture nor the old coffee on it explains is her arm (or a face on its way): that is Runway's, all else ours"""
        from scipy import ndimage
        x = self.f[i]; f = x.astype(np.float32); mouth = np.s_[HEAD[1] + 60:HEAD[1] + 110, HEAD[0] - 40:HEAD[0] + 50]
        base = min((self.open, self.shut), key=lambda q: np.abs(q[mouth].astype(int) - x[mouth]).mean()); ref = self.run(i) if base is self.open else base
        a = base.astype(np.float32); d = self.wet.astype(np.float32) - self.open; u = np.clip(((f - a) * d).sum(2) / np.maximum(1, (d * d).sum(2)), 0, 1.1)[..., None]; off = np.abs(f - a - u * d).max(2)
        m = (cv2.GaussianBlur(off, (0, 0), 1.0) > 26).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8); big = np.isin(lab, [j for j in range(1, n) if st[j, 4] > 500])
        m = ndimage.binary_fill_holes(cv2.morphologyEx(big.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))).astype(np.uint8); m = cv2.dilate(m, np.ones((3, 3), np.uint8)); m[708:752, 525:568] = 0; m[self.k] *= i not in (8, 18, 22)       # the drop on his sleeve is ours
        w = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.9)[..., None]; p = (f * w + ref * (1 - w)).round().astype(np.uint8); return self.give(p, m)

    def give(self, p, arm):
        """his head goes a few pixels with the thumb, held at the neck"""
        cx, cy, r = HEAD; m = arm[cy - r - 60:cy + r, cx - r - 90:cx + r + 30]; xs = np.nonzero(m)[1]; at = float(np.percentile(xs, 97)) if len(xs) > 300 else None
        dx = 0.0 if at is None or self.prev is None else float(np.clip(0.22 * (at - self.prev), -7, 7)); self.prev = at; self.kick = dx if abs(dx) > 1.5 else -0.5 * self.kick
        if abs(self.kick) < 0.6:
            return p
        yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32); q = np.hypot((xx - cx) / (r * 1.0), (yy - cy) / (r * 1.0)); w = np.clip((1.22 - q) / 0.20, 0, 1); w = w * w * (3 - 2 * w) * np.clip((cy + r * 1.02 - yy) / (r * 0.7), 0, 1)
        return cv2.remap(p, xx - w * self.kick, yy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


HEAD = (0, 0, 0)


def head_at():
    global HEAD
    L.SAY.HEADS.clear(); RW.g4(0, False); (x, y), z = L.SAY.HEADS["don"]; HEAD = (int(x), int(y), int(48 * 0.60 * WP.O.CAMS["J2"][0][2] * 2))


def held_line():
    """"Mom! I'm..." on the wipe's own picture: (picture, mask)"""
    S = L.SAY; keep = S.LINES["8.2''"], S.PLACE["8.2''"]; S.LINES["8.2''"] = ("don", lambda tt: "Mom! I'm..."); S.PLACE["8.2''"] = ["below"]
    try:
        return WP.bubble()
    finally:
        S.LINES["8.2''"], S.PLACE["8.2''"] = keep


# ---- Father's tablet: its back is its front's own rectangle
TAP = [0.0]                                                  # his ring hand on the tablet, once, in the pause
LEAN = [None]                                                # the booth's camera on its own clock, when two of its shots run together


def booth(t, tap=0.0, down=False, jolt=0.0, turn=None):
    t = t if LEAN[0] is None else LEAN[0]; tap = max(tap, TAP[0])
    if turn is None and not down:
        return old_booth(t, tap, down, jolt, turn)

    def f(k, c):
        z = 1.0 + 0.035 * A.ease(t / 1.6); up = turn is not None and turn < 0.5; c.save(); c.translate(270, 430 + jolt); c.scale(z, z); c.translate(-270, -430); dp.booth(k)
        c.save(); c.translate(262, 560); c.rotate(0.08); c.scale(1.7, 1.7)
        kit.rect(k, -66, -112, 132, 224, (0.12, 0.12, 0.15), 4200, lw=2.6); c.set_source_rgba(1, 1, 1, 0.16); c.set_line_width(1.6); c.rectangle(-60, -106, 120, 212); c.stroke()
        c.set_source_rgb(0.34, 0.36, 0.42); c.arc(-47, -93, 7, 0, 7); c.fill(); c.set_source_rgb(0.06, 0.06, 0.08); c.arc(-47, -93, 3.6, 0, 7); c.fill()       # one lens, a tablet's
        if up:                                               # the light of its screen, going
            c.set_source_rgba(0.92, 0.95, 1.0, 0.9); c.rectangle(62, -108, 4, 216); c.fill()
        c.restore(); GF.paint(k, 0.0); c.restore()
    return f


def clock(i):
    """16:59: three drawings on, the colon off for three, on for three"""
    p = P.arr(WP.F.insert(6, "8.1", 0, 2))
    if (i // 3) % 2:
        p[870:1080, 474:546] = p[600, 500]
    return p


# ---- the office's own wall clock (canon mark (612, 118), bp_set._clock), in one close-up only: the walls of the wide shots stay bare (Tomas, 9 Dec)


def wall_clock(k, m, swept=0.0):
    """canon's case and face; for the close-up twelve ticks, a short thick hour hand and a long thin minute hand. swept: the minutes the long hand has just run over"""
    c = k.c; x, y = 612, 118; tau = 2 * math.pi; ink = (0.149, 0.102, 0.078)
    c.save(); c.set_source_rgba(0.1, 0.08, 0.06, 0.10); c.arc(x + 3, y + 4, 22, 0, tau); c.fill(); c.set_source_rgb(*ink); c.arc(x, y, 24.5, 0, tau); c.fill(); c.set_source_rgb(0.97, 0.96, 0.92); c.arc(x, y, 20.5, 0, tau); c.fill()
    ang = lambda turns: turns * tau - math.pi / 2; c.set_line_cap(1)
    if swept > 0:                                            # the long hand is too fast to see: the part of the dial it crossed
        a1 = ang(m / 60.0); a0 = a1 - min(swept / 60.0, 0.62) * tau; c.set_source_rgba(*ink, 0.22); c.move_to(x, y); c.arc(x, y, 15.5, a0, a1); c.close_path(); c.fill()
    c.set_source_rgb(*ink)
    for h in range(12):
        q = ang(h / 12.0); big = h % 3 == 0; c.set_line_width(1.7 if big else 1.0); r0 = 15.8 if big else 17.2; c.move_to(x + math.cos(q) * r0, y + math.sin(q) * r0); c.line_to(x + math.cos(q) * 18.6, y + math.sin(q) * 18.6); c.stroke()
    for turns, r, w in ((m / 720.0, 9.6, 2.7), (m / 60.0, 14.8, 1.7)):
        q = ang(turns); c.set_line_width(w); c.move_to(x, y); c.line_to(x + math.cos(q) * r, y + math.sin(q) * r); c.stroke()
    c.arc(x, y, 1.9, 0, tau); c.fill(); c.restore()


def later(t0=120.0, t1=285.0, lead=3, spin=9, rest=4):
    """the hours go by: [(picture, minutes run in this drawing)]"""
    O = WP.O; O.CAMS["CLOCK"] = ((610.5, 121, 8.7), "later"); out = []; u = lambda q: q * q * (3 - 2 * q); last = t0
    for i in range(lead + spin + rest):
        m = t0 + (t1 - t0) * u(min(1.0, max(0.0, (i - lead + 1) / float(spin)))); ran = m - last if m - last > 4 else 0.0
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); c.scale(2, 2); O.room(kit.Ctx(c, 0), "CLOCK", behind=[lambda k: wall_clock(k, m, ran)]); out.append((P.arr(s), m - last)); last = m
    return out


def black_cuff():
    """the repairman's hand on the brush: his sleeve is black to the wrist; the paint's white shirt cuff read as somebody else's hand"""
    import json
    import dh_gem_tool as GT
    a = cv2.imread(GT.OUT + ".png", cv2.IMREAD_UNCHANGED); lum = a[..., :3].astype(float).mean(2); flat = np.ptp(a[..., :3].astype(int), axis=2) < 40; m = (lum > 60) & flat
    m[:, :a.shape[1] // 2] = False; t = np.clip((lum - 60) / 180.0, 0, 1)[..., None]; dark = np.array([38, 30, 28.0]); a[..., :3] = np.where(m[..., None], dark * t + np.array([20, 26, 38.0]) * (1 - t), a[..., :3]).astype(np.uint8)
    al = a[..., 3:].astype(float) / 255; a[..., :3] = (a[..., :3] * al).round(); buf = np.ascontiguousarray(a); h, w = a.shape[:2]
    GT._S[:] = [cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, w, h), json.load(open(GT.OUT + ".json"))]; GT._S.append(buf)


def setup():
    global old_booth
    dc0 = L.A1.d_call

    def d_call(t, tt, *a, key=None, drop=None, **k):          # the sweat runs on "I arrive at five." now, and is down by "Dad!"
        if key is not None:
            k["key"] = key
        return dc0(t, tt, *a, drop=1.0 if key == "0.4" else min(1.0, t / 1.3) if L.GH.SHOT[0] == "0.5b" else drop, **k)
    L.A1.d_call = d_call; black_cuff(); FL.DRIPS[0] = False
    dp.coffee_run = coffee_run; old_booth = A.d_booth; A.d_booth = booth; fr = L.frame

    def frame(sid, *a, **k):                                 # 7.7: the drop off his jaw is the same coffee
        if sid != "7.7":
            return fr(sid, *a, **k)
        keep, wf = dp.COFFEE, dp.wet_filter; dp.COFFEE = LIGHT

        def filt(*q, **w):                                   # the filter itself keeps its colour
            dp.COFFEE = keep
            try:
                return wf(*q, **w)
            finally:
                dp.COFFEE = LIGHT
        dp.wet_filter = filt
        try:
            return fr(sid, *a, **k)
        finally:
            dp.COFFEE, dp.wet_filter = keep, wf
    L.frame = frame
