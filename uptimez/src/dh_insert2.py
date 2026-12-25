"""DADDY'S HOME loop 2: the shots out of the room (plan step 4): 3.3 Don's painted finger on APPROVE (his own D6 hand, gem_hands/don_aim_L),
3.3' the green star, 10.1 the star on the robot's screen. No other hands in them.
  frame(sid, i, hi) -> surface"""
import json
import math
import os

import cairo

import dh_loop2 as Q
import dh_props as dp
import dh_scenes as ds
import hands_ps as hp
import kit
from kit import Ctx

A3, A8 = Q.A3, Q.A8
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "daddys-home", "gem_hands")
TIP = (270, 470)                                            # the middle of the pad
SCALE, TILT = 0.62, math.radians(15)                        # frame units per px of the cut; the arm comes in from the right, a little below
_S = []


def _crisp(p):
    """the cut's soft edge made crisp: here it stands on a light ground, 1:1"""
    import cv2
    import numpy as np
    a = cv2.imread(p, -1).astype(np.float32); al = np.clip((a[..., 3:] / 255 - 0.5) * 3.5 + 0.5, 0, 1); b = np.dstack([a[..., :3] * al, al * 255]).round().astype(np.uint8)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, b.shape[1], b.shape[0]); np.ndarray((b.shape[0], s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :b.shape[1]] = b; s.mark_dirty(); return s


def _hand():
    if not _S:
        s = _crisp(os.path.join(DIR, "don_aim_L.png")); b = json.load(open(os.path.join(DIR, "bank2.json")))["don_aim_L"]
        W, H, st, d = s.get_width(), s.get_height(), s.get_stride(), bytes(s.get_data()); x = next(x for x in range(W) if any(d[y * st + 4 * x + 3] > 200 for y in range(H)))
        ys = [y for y in range(H) if d[y * st + 4 * (x + 8) + 3] > 200]
        _S.extend([s, (x + 26, sum(ys) / len(ys)), (b["p"][0] - b["at"][0], b["p"][1] - b["at"][1])])
    return _S


def finger(c, x, y):
    """his arm out of the right edge, the white cuff over the wrist, the painted hand, its fingertip at (x, y)"""
    s, tip, wr = _hand(); c.save(); c.translate(x, y); c.rotate(TILT); c.scale(SCALE, SCALE); c.translate(-tip[0], -tip[1])
    c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
    x0, y0, lw = wr[0] - 10, wr[1], 7.0
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(lw)
    c.new_path(); c.move_to(x0 + 78, y0 - 57); c.line_to(x0 + 700, y0 - 88); c.line_to(x0 + 700, y0 + 88); c.line_to(x0 + 78, y0 + 57); c.close_path()      # the sleeve
    c.set_source_rgb(0.98, 0.98, 0.96); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke()
    c.new_path(); c.move_to(x0, y0 - 60); c.curve_to(x0 - 6, y0 - 20, x0 - 6, y0 + 20, x0, y0 + 60); c.line_to(x0 + 84, y0 + 66); c.curve_to(x0 + 90, y0 + 22, x0 + 90, y0 - 22, x0 + 84, y0 - 66); c.close_path()
    c.set_source_rgb(0.98, 0.98, 0.96); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke()       # the cuff over it
    c.new_path(); c.arc(x0 + 44, y0 + 26, 13, 0, 2 * math.pi); c.set_source_rgb(0.95, 0.76, 0.22); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(5); c.stroke()
    c.restore()


def r_approve(k, c, t, n):
    dx = A3.seq(t, [150, 40, -6, 0]); c.set_source_rgb(0.86, 0.88, 0.90); c.paint(); kit.rect(k, 110, 300, 320, 400, (0.10, 0.13, 0.18), 3501, lw=4)
    for r in (40, 62, 84, 106):
        c.set_source_rgb(0.30, 0.75, 0.95); c.set_line_width(5); c.new_path(); c.arc(270, 460, r, 0.4, 2.74); c.stroke()
    if dx <= 0:
        c.set_source_rgb(0.30, 0.95, 0.55); c.set_line_width(7)
        for r in (118, 140):
            c.new_path(); c.arc(270, 460, r + (5 if n % 2 else 0), 0, 2 * math.pi); c.stroke()
    dp._T(c, "APPROVE", 270, 664, 40, col=(0.80, 0.88, 0.95)); finger(c, TIP[0] + dx, TIP[1])


def r_green(k, c, t, tt):                                   # the number grows with the star: at the first drawing it lay over the robot's face
    z = A3.seq(t, [0.62, 1.10, 0.97, 1.0]); c.set_source_rgb(0.05, 0.07, 0.10); c.paint()
    c.save(); c.translate(270, 400); c.scale(z, z); c.rotate(0.03 * math.sin(tt * 9) if z == 1.0 else 0.0); c.translate(-270, -400); ds.s3_green(k, c); dp._T(c, "1 / 5", 270, 716, 58, col=(1, 1, 1)); c.restore()


def jump(end, hi=2):
    """4.2's two keys for Runway: she sits in fright / the empty throne, Mom with her eyes shut: she saw nothing. The same camera, throne and tag"""
    keep, face = A3.throned, Q.M2.face
    if end:
        A3.throned = lambda *a, **kw: None; Q.M2.face = lambda sid, t: face(sid, 0.75)
    try:
        return Q.frame("4.2", 1, hi)[0]
    finally:
        A3.throned, Q.M2.face = keep, face


def PAPER(s):
    import dh_office2 as O
    h = s.get_height(); return tuple(v / 255.0 for v in O.arr(s)[int(h * 0.3125), int(s.get_width() * 0.463)][::-1])


def frame(sid, i, hi=1):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * hi, 960 * hi); c = cairo.Context(s); c.scale(hi, hi); k = Ctx(c, 0); t = i / 12.0; n = int(round(Q.T0(sid) * 12)) + i; tt = n / 12.0
    A3.NOBUB[0] = Q.E.NOBUB[0] = True; kit.HAND[0] = hp.hand
    try:
        if sid == "3.3":
            r_approve(k, c, t, n)
        elif sid == "3.3'":
            r_green(k, c, t, tt)
        elif sid == "8.1":                                  # 16:59, the colon off for three drawings in six
            Q.A6.sc.INS[sid](Q.A6.sc, k, c, 0.0, Q.T0(sid), n)
            if (i // 3) % 2:
                c.set_source_rgb(*PAPER(s)); c.rectangle(237, 435, 36, 105); c.fill()
        else:
            A8.sc.INS[sid](A8.sc, k, c, t, tt, n)
    finally:
        kit.HAND[0] = None
    return s
