"""DADDY'S HOME loop 1: Don's painted hand on the phone (Gemini, Tomas 23 Dec) in 0.4, 0.5b, 0.6, 0.7b. The paint was made over
a frame of 0.4, so its place is known in phone_grip's own units: the film's phone is drawn with no hand, then the painted
thumb and four fingers over it, turned and moved with it.
  build(m) -> gem_hands/don_phone.png + .json     m: the grip's matrix in the work frame's px
  install() -> of_cast.phone_grip"""
import json
import math
import os

import cairo

import of_cast as oc

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "daddys-home", "gem_hands", "don_phone")
SRC = os.path.join(HERE, "..", "daddys-home", "gemini", "don_phone_hand_gemini.jpeg")
W, OX, OY, HI = 1536, 1200, 1600, 6                         # the work frame: 0.4's drawing 6 at 6x, cropped 1500 px from (OX, OY)
SEEN = []
_S = [None, None]


def build(m):
    import cv2
    import numpy as np
    a = cv2.resize(cv2.imread(SRC), (W, W), interpolation=cv2.INTER_AREA); sk = np.array([170, 198, 244])
    m_ = (np.abs(a.astype(int) - sk).max(2) < 30).astype(np.uint8); lab, n = cv2.connectedComponents(m_)[::-1]; keep = np.zeros((W, W), np.uint8)
    for i in range(1, n):
        ys, xs = np.nonzero(lab == i)
        if len(xs) > 1500 and ys.min() > 520 and xs.min() > 120 and xs.max() < 800 and ys.max() < 1010:
            keep[lab == i] = 1; print("piece", len(xs), xs.min(), ys.min(), xs.max(), ys.max())
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); full = cv2.dilate(keep, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
    t = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 1.0)[..., None]; col = np.array([20, 26, 38]) * (1 - t) + np.array([171, 199, 245]) * t
    al = cv2.GaussianBlur(full * 255, (0, 0), 1.0); ys, xs = np.nonzero(al); x0, y0 = int(xs.min()), int(ys.min())
    cv2.imwrite(OUT + ".png", np.dstack([col.astype(np.uint8), al])[y0:ys.max() + 1, x0:xs.max() + 1])
    json.dump(dict(at=(x0, y0), m=list(m)), open(OUT + ".json", "w"))


def install(shot, on=("0.4", "0.5b", "0.6", "0.7b")):
    real = oc.phone_grip

    def grip(k, x, y, s, screen=None, ang=0.0, **kw):
        c = k.c
        if shot[0] not in on:
            return real(k, x, y, s, screen=screen, ang=ang, **kw)
        c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); SEEN[:] = [tuple(c.get_matrix())]; c.restore()
        if not os.path.exists(OUT + ".json"):
            return real(k, x, y, s, screen=screen, ang=ang, **kw)
        if _S[0] is None:
            _S[:] = [cairo.ImageSurface.create_from_png(OUT + ".png"), json.load(open(OUT + ".json"))]
        oc.phone(k, x + 22 * s * math.sin(ang), y - 22 * s + 22 * s * (1 - math.cos(ang)), s, screen, ang=ang)
        inv = cairo.Matrix(*_S[1]["m"]); inv.invert()
        c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.transform(inv); c.translate(*_S[1]["at"])
        c.set_source_surface(_S[0], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    oc.phone_grip = grip
