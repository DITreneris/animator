"""DADDY'S HOME loop 2: the bodies act (Tomas 24 Dec: "kai kur primena kadru prezentacija, o ne animacija"). Where only a mouth moved, the figure now bends
from the hips, the head follows two drawings later, the feet stay: rules-motion 1 (wind-up, action, overshoot, settle), 3 (not all at once), 5b (the body, not the arm).
The rig draws the figure as before on a sheet of its own, the sheet is bent; what is laid on the face later (a mouth) goes through the same bend.
  install()          KEYS: shot -> who -> [(second, bend, head, height)]; degrees, + to the screen's right; height 1 = as drawn, about the feet
  python3 dh_act2.py OUT [shots]   a strip of drawings for each shot"""
import math
import sys

import cairo
import cv2
import numpy as np

import dh_anim3_v8 as A3
import dh_anim7_v8 as A7
import dh_anim8 as V8a
import dh_anim8_v8 as A8
import dh_cast as dc
import dh_don_faces as DF
import dh_gem_hands as GH
import dh_poses as dq
import dh_scenes as ds
import kit

LAG = 1.5 / 12                                              # the head after the body
KEYS = {
    "3.4": {"pam": [(0, 0, 0, 1), (.10, 2, 4, .975), (.25, -4, -8, 1.05), (.36, -2, -4, .99), (.50, -2, -5, 1), (.66, 3, 8, 1), (.95, 4, 10, 1), (1.2, 4, 11, 1)]},                 # wind-up, the finger, then a tilt on "one"
    "3.5": {"don": [(0, 0, 0, .96), (.17, -2, -2, 1.055), (.30, -1, -1, 1), (.55, -4, -7, 1.015), (.80, -3, -5, 1), (.97, -1, 0, .95), (1.09, -2, -2, 1.07), (1.25, -1, -2, 1), (1.5, -1, -4, 1), (1.75, -1, -4, 1)]},
    "4.3": {"mom": [(0, 0, 0, 1), (.22, 5, 11, 1), (.42, 4, 10, 1), (.55, 1, 3, .98), (.70, -4, -9, 1.035), (.84, -3, -6, 1), (1.10, -2, -9, 1), (1.32, -3, 4, .985), (1.50, -2, 0, 1), (1.9, -3, -1, 1)]},
    "8.3": {"mom": [(0, 0, 0, 1), (.20, 0, 7, 1), (.45, 0, -6, 1), (.75, 0, 7, 1), (1.05, 0, 3, 1), (1.25, -5, -7, 1.02), (1.40, 5, 9, 1), (1.77, 4, 7, 1)],
            "don": [(0, 0, 0, 1), (.28, 0, -7, 1), (.60, 0, 5, 1), (.95, 0, -5, 1), (1.12, 0, 0, 1)]},
    "10.2": {"father": [(0, 0, 0, 1), (.12, -3, -4, 1), (.33, 8, 10, 1), (.48, 5, 7, 1), (1.05, 7, 8, 1), (1.22, -3, -7, 1.015), (1.45, 9, 12, .985), (1.60, 7, 8, 1), (2.15, 9, 11, 1), (2.32, 5, 4, 1), (2.60, 11, 15, .98), (2.78, 9, 10, 1), (3.3, 11, 12, 1)],
             "don": [(0, 0, 0, 1), (.25, 0, 0, 1), (.42, 6, 9, 1.02), (.58, 4, 5, 1), (1.15, 5, 7, .99), (1.40, 2, 0, .95), (1.55, 9, 12, 1.045), (1.72, 6, 7, .99), (2.40, 7, 5, .975), (2.70, 9, 13, .95), (3.3, 8, 11, .955)]},
    "10.4a": {"father": [(0, 0, 0, 1), (.10, -3, -6, 1.01), (.25, 6, 13, .975), (.42, 1, -2, 1), (.58, 3, 6, .99), (.80, 1, 1, 1), (1.1, 0, 0, 1)],
              "don": [(0, 0, 0, 1), (.35, 0, 0, 1), (.52, -2, -3, 1.035), (.75, 2, 5, .95), (1.1, 1, 3, .965)]},
    "10.4a'": {"father": [(0, -3, -5, 1.01), (.10, -4, -7, 1.015), (.22, 12, 14, .98), (.36, 8, 8, 1), (.72, 9, 10, 1), (.84, 5, 3, 1), (1.05, 12, 15, .99), (1.22, 9, 10, 1), (1.9, 11, 13, .995)],
               "don": [(0, 1, 3, .965), (.22, 0, 2, .955), (.38, 11, 14, 1.07), (.52, 7, 8, .99), (.90, 8, 9, 1), (1.05, 6, 7, .99), (1.22, 11, 15, .93), (1.4, 9, 12, .945), (1.9, 10, 14, .92)]},
    "11.1": {"father": [(0, -3, -6, 1), (.085, 2, 2, 1), (.17, 7, 12, .985), (.25, 5, 9, 1), (.4, 5, 9, 1)], "don": [(0, 6, 8, .95), (.4, 7, 10, .94)]},
    "11.2": {"don": [(0, 0, 0, 1.06), (.085, 0, 0, .90), (.17, 0, -5, .955), (.25, 0, 5, .945)]},
    "11.3": {"mom": [(0, 3, 5, .955), (.085, -5, -7, 1.055), (.17, -8, -13, 1.01), (.25, -6, -10, 1), (.4, -7, -11, 1)]},
    "11.4": {"pam": [(0, 0, 0, 1), (.085, 2, 4, .965), (.17, -4, -11, 1.03), (.25, -3, -8, 1), (.4, -3, -9, 1)]}}
SHIVER = {("10.4a'", "don"): (1.1, 9, 2.2), ("11.1", "don"): (0, 9, 2.5), ("11.2", "don"): (0.16, 9, 2.0)}          # (from, to, degrees): each drawing the other way
IN, AT = [None], {}                                         # the figure being drawn; who -> its bend in this drawing, for what is laid on later
SAY = [None]                                                # dh_loop1_say's heads
MARGIN = [0]                                                # a cover's closer camera: the sheet wider than the frame by this much each side


def pose(who, t):
    q = KEYS.get(GH.SHOT[0], {}).get(who)
    if not q:
        return None

    def val(j, a):
        a = max(q[0][0], min(a, q[-1][0]))
        for (t0, *u), (t1, *v) in zip(q, q[1:]):
            if a <= t1:
                e = (a - t0) / (t1 - t0); e = e * e * (3 - 2 * e); return u[j] + (v[j] - u[j]) * e
    b, h, z = val(0, t), val(1, t - (LAG if q[-1][0] > 0.5 else 0.0)), val(2, t); s = SHIVER.get((GH.SHOT[0], who))
    if s and s[0] <= t < s[1]:
        d = s[2] * (1 if int(round(t * 12)) % 2 else -1); b += 0.4 * d; h += d
    return b, h, z


class Bend:
    """feet, head: on the picture. The body turns about the hip, more the higher; the head once more about the neck"""

    def __init__(self, feet, head, p):
        (self.x, self.y), self.p = feet, p; self.h = feet[1] - head[1]; self.hip = self.y - 0.36 * self.h; self.neck = self.y - 0.79 * self.h; self.nx = head[0]

    def to(self, x, y):
        b, h, z = self.p; H = self.h; r = lambda q: q * q * (3 - 2 * q); step = lambda a, w: r(np.clip((a - y) / w, 0, 1)); v = np.radians(h) * step(self.neck + 0.05 * H, 0.12 * H); u = np.radians(b) * step(self.y - 0.22 * H, 0.40 * H)
        dx, dy = x - self.nx, y - self.neck; x2 = self.nx + dx * np.cos(v) - dy * np.sin(v); y2 = self.neck + dx * np.sin(v) + dy * np.cos(v)
        dx, dy = x2 - self.x, y2 - self.hip; x3 = self.x + dx * np.cos(u) - dy * np.sin(u); y3 = self.hip + dx * np.sin(u) + dy * np.cos(u)
        return self.x + (x3 - self.x) * (2 - z), self.y + (y3 - self.y) * z

    def lay(self, c, s):
        s.flush(); P = int(s.get_device_offset()[0]); w, h = s.get_width() - 2 * P, s.get_height(); a = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w + 2 * P]; q = 4
        X, Y = np.meshgrid(np.arange(0, w + q, q, np.float32), np.arange(0, h + q, q, np.float32)); sx, sy = X.copy(), Y.copy()
        for _ in range(12):                                 # where each point of the new picture came from
            fx, fy = self.to(sx, sy); sx += 0.8 * (X - fx); sy += 0.8 * (Y - fy)
        M = np.float32([[1.0 / q, 0, 0], [0, 1.0 / q, 0]]); up = lambda g: cv2.warpAffine(g.astype(np.float32), M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        o = cv2.remap(a.copy(), up(sx) + P, up(sy), cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT); o[..., :3] = np.minimum(o[..., :3], o[..., 3:]); o = np.ascontiguousarray(o)
        c.save(); c.identity_matrix(); c.set_source_surface(cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, w, h, w * 4), 0, 0); c.paint(); c.restore()


def sheet(k, draw):
    c = k.c; t = c.get_target(); P = 200 if GH.SHOT[0] == "4.1" else MARGIN[0]; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, t.get_width() + 2 * P, t.get_height()); s.set_device_offset(P, 0); d = cairo.Context(s); d.set_matrix(c.get_matrix()); k.c = d
    try:
        return draw(), s
    finally:
        k.c = c


def figure(mod, name, who):
    real = getattr(mod, name)

    def f(k, x, feet, *a, **kw):
        p = None if IN[0] or not hasattr(k.c.get_target(), "get_width") or k.c.get_target().get_width() < 540 else pose(who, DF.T[0])
        if p is None:
            return real(k, x, feet, *a, **kw)
        IN[0] = who
        try:
            o, s = sheet(k, lambda: real(k, x, feet, *a, **kw))
        finally:
            IN[0] = None
        m = k.c.get_matrix(); b = AT[who] = Bend(m.transform_point(x, feet), m.transform_point(*o["head"][:2]), p); b.lay(k.c, s); i = cairo.Matrix(*m); i.invert()
        turn = lambda q: i.transform_point(*map(float, b.to(*map(np.float64, m.transform_point(*q[:2]))))); H = SAY[0]
        if H and who in H:
            H[who] = (m.transform_point(*turn(o["head"])), H[who][1])
        return dict(o, head=turn(o["head"]), flat=o["head"])
    for q in ("_real", "_mh", "_mf"):
        if hasattr(real, q):
            setattr(f, q, getattr(real, q))
    setattr(mod, name, f)


def later(mod, name, who):
    """a mouth or a sign laid on after the figure"""
    real = getattr(mod, name)

    def f(k, *a, **kw):
        if IN[0] or who not in AT or pose(who, DF.T[0]) is None:
            return real(k, *a, **kw)
        o, s = sheet(k, lambda: real(k, *a, **kw)); AT[who].lay(k.c, s); return o
    setattr(mod, name, f)


SOFTER = 0.75                                                # Don's lean beside Father, after the vest was mended (Tomas, 24 Dec)
for _q in ("10.2", "10.4a'"):
    KEYS[_q]["don"] = [(a, b * SOFTER, h * SOFTER, z) for a, b, h, z in KEYS[_q]["don"]]


def install():
    import dh_loop1_say as S
    SAY[0] = S.HEADS
    for mod, name, who in ((dc, "father", "father"), (dq, "don_zipped", "don"), (A7, "_dz", "don"), (ds.sb, "don", "don"), (ds.sb.mfs, "mom", "mom"), (ds.pb, "pam", "pam")):
        figure(mod, name, who)                              # A7._dz: thumb_don draws Don by it, and only his body leaned: the zip and the collar stayed upright (Tomas, 24 Dec)
    later(V8a, "father_mouth", "father"); later(A3.A, "mouth", "don"); later(ds, "_hand_sticker", "pam")
    import dh_anim6 as A6a
    A6a._hs0 = ds._hand_sticker                             # 8.4b puts back the one it kept at its import: drawn after it, 11.4's label no longer leaned with Pam


if __name__ == "__main__":
    import dh_loop2_film as F
    F.SY.install()
    for sid in sys.argv[2:] or KEYS:
        n = F.count(sid); T = []
        for i in range(n):
            a = cv2.resize(F.picture(sid, i), (324, 576), interpolation=cv2.INTER_AREA)[60:470].copy(); cv2.putText(a, "%d" % i, (6, 24), 0, .7, (0, 0, 200), 2); T.append(a)
        while len(T) % 10:
            T.append(np.full_like(T[0], 255))
        cv2.imwrite("%s/%s.png" % (sys.argv[1], sid.replace("'", "p")), np.vstack([np.hstack(T[r:r + 10]) for r in range(0, len(T), 10)])); print(sid, n, flush=True)
