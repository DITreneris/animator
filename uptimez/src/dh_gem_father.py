"""DADDY'S HOME loop 1: Father's painted hands on the tablet (Gemini, Tomas 23 Dec, the second of his two) in the booth shots 0.3,
0.5a, 0.7a. The paint was made over a frame of 0.3, so its place is known in the booth's own units: the film's hands are not
drawn, the cuffs are, and the paint goes over them; the ring hand moves a little when he taps. Skin flattened to his face's.
  build(m) -> gem_hands/father_L.png, father_R.png + father.json     m: the booth's matrix in the work frame's px
  install()"""
import json
import math
import os

import cairo

import dh_anim1 as A
import dh_cast as dc
import dh_props as dp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "daddys-home", "gem_hands")
SRC = os.path.join(HERE, "..", "daddys-home", "gemini", "father_tablet_hands_gemini.jpeg")
W, OY, HI = 2048, 1560, 4                                   # the work frame: 0.3's drawing 3 at 4x, 2160 px from (0, OY)
SEEN = []
_S = {}
TAP = [0.0]
WRIST = (468, 700)                                          # the ring hand turns here


def build(m):
    import cv2
    import numpy as np
    from scipy import ndimage
    a = cv2.imread(SRC); a = a if a.shape[0] == W else cv2.resize(a, (W, W), interpolation=cv2.INTER_AREA)
    B, G, R = [a[..., i].astype(int) for i in range(3)]; ink = np.array([20, 26, 38.0]); skin = np.array(dc.SKIN_F)[::-1] * 255; out = {}
    fam = (R > 195) & (G > 110) & (R - B > 38) & (R - G > 18) & (R - B < 150); L = a.astype(float).mean(2)
    for name, (x0, x1) in dict(L=(400, 760), R=(1080, 1690)).items():
        box = np.zeros((W, W), bool); box[900:1400, x0:x1] = True; lab, n = ndimage.label(fam & box); s = np.zeros((W, W), bool)
        for i in range(1, n + 1):
            if (lab == i).sum() > 900:
                s |= lab == i
        full = ndimage.binary_fill_holes(cv2.dilate(s.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21))) > 0)
        core = ndimage.binary_fill_holes(cv2.dilate(s.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
        t = np.clip((L - 55) / 85.0, 0, 1); t[~core] = np.minimum(t, 0)[~core]
        nail = cv2.GaussianBlur((core & (B > 188) & (R > 236)).astype(np.float32), (0, 0), 1.5)[..., None]
        base = skin * (1 - nail) + np.array([214, 228, 248]) * nail; t = cv2.GaussianBlur(t.astype(np.float32), (0, 0), 0.8)[..., None]
        col = ink * (1 - t) + base * t
        if name == "R":                                     # the ring keeps its paint
            r = np.zeros((W, W), np.uint8); r[1175:1290, 1318:1412] = ((R - B > 125) & (G > 120) | (R > 90) & (G < 70))[1175:1290, 1318:1412] * 255
            r = cv2.morphologyEx(r, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); lb, m_ = ndimage.label(r); r = ((lb > 0) & np.isin(lb, [i for i in range(1, m_ + 1) if (lb == i).sum() > 120]) & (np.abs(np.arange(W)[None] - 1362) < 34)).astype(np.uint8) * 255
            r = cv2.dilate(cv2.morphologyEx(r, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)), np.ones((13, 13), np.uint8)); q = cv2.GaussianBlur(r.astype(np.float32) / 255, (0, 0), 1.0)[..., None]
            col = col * (1 - q) + a * q
        al = cv2.GaussianBlur(full.astype(np.uint8) * 255, (0, 0), 1.0); ys, xs = np.nonzero(al)
        cv2.imwrite(os.path.join(OUT, "father_%s.png" % name), np.dstack([col.clip(0, 255).astype(np.uint8), al])[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
        out[name] = (int(xs.min()), int(ys.min())); print(name, xs.min(), ys.min(), xs.max(), ys.max())
    json.dump(dict(at=out, m=list(m)), open(os.path.join(OUT, "father.json"), "w")); _S.clear()


def paint(k, tap):
    c = k.c
    if not _S:
        _S.update(json.load(open(os.path.join(OUT, "father.json")))); _S["s"] = {q: cairo.ImageSurface.create_from_png(os.path.join(OUT, "father_%s.png" % q)) for q in "LR"}
    inv = cairo.Matrix(*_S["m"]); inv.invert()
    for q in "LR":
        c.save()
        if q == "R" and tap:
            c.translate(*WRIST); c.rotate(0.07 * tap); c.translate(-WRIST[0], -WRIST[1])
        c.transform(inv); c.translate(*_S["at"][q]); c.set_source_surface(_S["s"][q], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def install():
    import hands2 as h2
    import of_cast as oc
    b0, d0 = dp.booth, A.d_booth

    def booth(k, seed=2500, tap=0.0, face_down=False, post="simple"):
        keep = h2.hand, oc.clutch, dc.ring; h2.hand = oc.clutch = dc.ring = lambda *a, **kw: None   # none of the film's own hands
        try:
            b0(k, seed, tap, face_down, post)
        finally:
            h2.hand, oc.clutch, dc.ring = keep
        SEEN[:] = [tuple(k.c.get_matrix())]
        if os.path.exists(os.path.join(OUT, "father.json")):
            paint(k, tap)

    def d_booth(t, tap=0.0, down=False, jolt=0.0, turn=None):
        f = d0(t, tap, down, jolt, turn)

        def g(k, c):
            f(k, c)
            if turn is not None:                            # the tablet coming over: his hands stay on it
                z = 1.0 + 0.035 * A.ease(t / 1.6); c.save(); c.translate(270, 430 + jolt); c.scale(z, z); c.translate(-270, -430); paint(k, 0.0); c.restore()
        return g
    dp.booth, A.d_booth = booth, d_booth
