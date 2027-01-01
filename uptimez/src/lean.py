# Byte copy of DITreneris/uptimez src/lean.py at main 5a7e185 (1 Jan 2027), for Coming to the Meeting step 2 (ctm_act50).
"""The whole figure leans: a finished front-view drawing bent from the hip, the head after it (docs/acting-v1.md, "The lean").
From *Daddy's Home* loop 2 (animator uptimez/src/dh_act2.py), without that film's names, so any rig can use it.
  keys = [(second, body, head, height), ...]     degrees, + to the screen's right; height 1 = as drawn, squashed about the feet
  o, b = lean(k, draw, feet, keys, t)            draw(): draws the figure through k and returns a dict with "head" (x, y)
  b and laid(k, draw_mouth, b)                   whatever is laid on him later (a mouth, a sticker, a zip) goes through the same bend
  margin=200                                     px: a camera so close that the lean brings in what stood outside the frame
  python3 lean.py                                the self-test
CURVES: the film's own leans, by what they say. Needs cairo, opencv and numpy; k is anything with a cairo context in k.c."""
import math
import sys

import cairo
import cv2
import numpy as np

LAG = 1.5 / 12                                              # the head after the body, seconds
CURVES = {                                                  # the last key is held: a pose, never a sway
    "demand": [(0, -3, -5, 1.01), (.10, -4, -7, 1.015), (.22, 12, 14, .98), (.36, 8, 8, 1), (.72, 9, 10, 1), (.84, 5, 3, 1), (1.05, 12, 15, .99), (1.22, 9, 10, 1), (1.9, 11, 13, .995)],      # Father over Don: "Find. My money."
    "caught": [(0, .75, 2.25, .965), (.22, 0, 1.5, .955), (.38, 8.25, 10.5, 1.07), (.52, 5.25, 6, .99), (.90, 6, 6.75, 1), (1.05, 4.5, 5.25, .99), (1.22, 8.25, 11.25, .93), (1.4, 6.75, 9, .945), (1.9, 7.5, 10.5, .92)],      # Don away from him, smaller and smaller
    "point": [(0, 0, 0, 1), (.10, 2, 4, .975), (.25, -4, -8, 1.05), (.36, -2, -4, .99), (.50, -2, -5, 1), (.66, 3, 8, 1), (.95, 4, 10, 1), (1.2, 4, 11, 1)],      # Pam: the finger up, a tilt on the word
    "proud": [(0, 0, 0, .96), (.17, -2, -2, 1.055), (.30, -1, -1, 1), (.55, -4, -7, 1.015), (.80, -3, -5, 1), (.97, -1, 0, .95), (1.09, -2, -2, 1.07), (1.25, -1, -2, 1), (1.5, -1, -4, 1)],      # Don: "Green is all he sees."
    "nag": [(0, 0, 0, 1), (.22, 5, 11, 1), (.42, 4, 10, 1), (.55, 1, 3, .98), (.70, -4, -9, 1.035), (.84, -3, -6, 1), (1.10, -2, -9, 1), (1.32, -3, 4, .985), (1.50, -2, 0, 1), (1.9, -3, -1, 1)],      # Mom: "Different chair."
    "look": [(0, 0, 0, 1), (.085, 2, 4, .965), (.17, -4, -11, 1.03), (.25, -3, -8, 1), (.4, -3, -9, 1)]}      # one quick turn to somebody, 0.4 s


def at(keys, t, shiver=None):
    """(body, head, height) at second t. shiver: (from, to, degrees), each drawing the other way, for fear"""
    def val(j, a):
        a = max(keys[0][0], min(a, keys[-1][0]))
        for (t0, *u), (t1, *v) in zip(keys, keys[1:]):
            if a <= t1:
                e = (a - t0) / (t1 - t0); e = e * e * (3 - 2 * e); return u[j] + (v[j] - u[j]) * e
        return keys[-1][1 + j]
    b, h, z = val(0, t), val(1, t - (LAG if keys[-1][0] > 0.5 else 0.0)), val(2, t)
    if shiver and shiver[0] <= t < shiver[1]:
        d = shiver[2] * (1 if int(round(t * 12)) % 2 else -1); b += 0.4 * d; h += d
    return b, h, z


class Bend:
    """feet, head: on the picture, px. The body turns about the hip, more the higher; the head once more about the neck"""

    def __init__(self, feet, head, p):
        (self.x, self.y), self.p = feet, p; self.h = feet[1] - head[1]; self.hip = self.y - 0.36 * self.h; self.neck = self.y - 0.79 * self.h; self.nx = head[0]

    def to(self, x, y):
        """where a point of the upright drawing goes"""
        b, h, z = self.p; H = self.h; r = lambda q: q * q * (3 - 2 * q); step = lambda a, w: r(np.clip((a - y) / w, 0, 1)); v = np.radians(h) * step(self.neck + 0.05 * H, 0.12 * H); u = np.radians(b) * step(self.y - 0.22 * H, 0.40 * H)
        dx, dy = x - self.nx, y - self.neck; x2 = self.nx + dx * np.cos(v) - dy * np.sin(v); y2 = self.neck + dx * np.sin(v) + dy * np.cos(v)
        dx, dy = x2 - self.x, y2 - self.hip; x3 = self.x + dx * np.cos(u) - dy * np.sin(u); y3 = self.hip + dx * np.sin(u) + dy * np.cos(u)
        return self.x + (x3 - self.x) * (2 - z), self.y + (y3 - self.y) * z

    def lay(self, c, s):
        """the sheet s, bent, onto c"""
        s.flush(); P = int(s.get_device_offset()[0]); w, h = s.get_width() - 2 * P, s.get_height(); a = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w + 2 * P]; q = 4
        X, Y = np.meshgrid(np.arange(0, w + q, q, np.float32), np.arange(0, h + q, q, np.float32)); sx, sy = X.copy(), Y.copy()
        for _ in range(12):                                 # where each point of the new picture came from
            fx, fy = self.to(sx, sy); sx += 0.8 * (X - fx); sy += 0.8 * (Y - fy)
        M = np.float32([[1.0 / q, 0, 0], [0, 1.0 / q, 0]]); up = lambda g: cv2.warpAffine(g.astype(np.float32), M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        o = cv2.remap(a.copy(), up(sx) + P, up(sy), cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT); o[..., :3] = np.minimum(o[..., :3], o[..., 3:]); o = np.ascontiguousarray(o)
        c.save(); c.identity_matrix(); c.set_source_surface(cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, w, h, w * 4), 0, 0); c.paint(); c.restore()


def _sheet(k, draw, margin):
    c = k.c; t = c.get_target(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, t.get_width() + 2 * margin, t.get_height()); s.set_device_offset(margin, 0); d = cairo.Context(s); d.set_matrix(c.get_matrix()); k.c = d
    try:
        return draw(), s
    finally:
        k.c = c


def lean(k, draw, feet, keys, t, margin=0, shiver=None):
    """feet: (x, y) in k's own units. -> (what draw returned with "head" moved and the upright one in "flat", the Bend)"""
    keys = CURVES[keys] if isinstance(keys, str) else keys; o, s = _sheet(k, draw, margin); m = k.c.get_matrix()
    b = Bend(m.transform_point(*feet), m.transform_point(*o["head"][:2]), at(keys, t, shiver)); b.lay(k.c, s); i = cairo.Matrix(*m); i.invert()
    return dict(o, head=i.transform_point(*map(float, b.to(*map(np.float64, m.transform_point(*o["head"][:2]))))), flat=o["head"]), b


def laid(k, draw, b, margin=0):
    """a mouth, a sign, a collar drawn after the figure, bent with it"""
    o, s = _sheet(k, draw, margin); b.lay(k.c, s); return o


def selftest():
    class K:
        pass

    def scene(keys, t, margin=0, sticker=True, x=90, w=200):
        k = K(); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, 400); k.c = cairo.Context(s); k.c.set_source_rgb(1, 1, 1); k.c.paint()

        def man():
            c = k.c; c.set_source_rgb(0, 0, 1); c.rectangle(x - 25, 130, 50, 250); c.fill(); c.set_source_rgb(1, 0, 0); c.arc(x, 95, 35, 0, 2 * math.pi); c.fill(); return {"head": (x, 95)}

        def spot():
            k.c.set_source_rgb(0, 1, 0); k.c.arc(x, 95, 8, 0, 2 * math.pi); k.c.fill()
        o, b = lean(k, man, (x, 380), keys, t, margin)
        laid(k, spot, b, margin) if sticker else spot(); s.flush(); return np.ndarray((400, w, 4), np.uint8, s.get_data())[..., :3].astype(int).copy(), o
    mid = lambda m: np.argwhere(m).mean(0)[::-1]; red = lambda a: (a[..., 2] > 200) & (a[..., 1] < 60); grn = lambda a: (a[..., 1] > 200) & (a[..., 2] < 60); bad = []

    def say(name, ok):
        print("%-62s %s" % (name, "OK" if ok else "FAIL")); bad.append(name) if not ok else None
    up, _ = scene([(0, 0, 0, 1), (1, 0, 0, 1)], 1); a, o = scene("demand", 1.9)
    say("the lean moves the head to the right", mid(red(a) | grn(a))[0] - mid(red(up) | grn(up))[0] > 20)
    say("the feet stay where they stood", np.abs(up[372:380] - a[372:380]).max() < 60)
    say("the returned head is where the head was drawn", np.hypot(*(np.array(o["head"]) - mid(red(a) | grn(a)))) < 6)
    say("a spot laid through the bend stays on the face", np.hypot(*(mid(grn(a)) - np.array(o["head"]))) < 6)
    p, q = scene("demand", 1.9, sticker=False); say("planted: a spot laid without it is caught", np.hypot(*(mid(grn(p)) - np.array(q["head"]))) > 15)
    keys = [(0, 14, 14, 1), (1, 14, 14, 1)]; cut, _ = scene(keys, 1, 0, x=4); whole, _ = scene(keys, 1, 200, x=4)
    say("planted: a figure at the frame's edge is cut without margin", (red(whole) | grn(whole)).sum() > 1.15 * (red(cut) | grn(cut)).sum())
    return not bad


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1)
