"""DADDY'S HOME loop 1: the repairman's painted hand on the brush (Gemini, Tomas 23 Dec, the second of his two) in 7.2a, 7.2a'.
The film draws the brush; the painted fist, wrist, cuff and sleeve go over it and move with it.
  build(m) -> gem_hands/repair_tool.png + .json     m: the hand's matrix in the work frame's px
  install()"""
import json
import os

import cairo

import dh_anim5 as V5
import dh_anim5_v8 as A5
import dh_scenes as ds

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "daddys-home", "gem_hands", "repair_tool")
SRC = os.path.join(HERE, "..", "daddys-home", "gemini", "repairman_tool_hand_gemini.jpeg")
W = 2048
SEEN, _S = [], []


def build(m):
    import cv2
    import numpy as np
    from scipy import ndimage
    a = cv2.imread(SRC); a = a if a.shape[0] == W else cv2.resize(a, (W, W), interpolation=cv2.INTER_AREA)
    B, G, R = [a[..., i].astype(int) for i in range(3)]; L = a.astype(float).mean(2); ink = np.array([20, 26, 38.0]); skin = np.array(ds._co.SKIN)[::-1] * 255
    box = np.zeros((W, W), bool); box[800:1380, 950:1760] = True
    s = box & (R > 205) & (G > 140) & (R - B > 55) & (R - B < 130); lab, n = ndimage.label(s); s = np.isin(lab, [i for i in range(1, n + 1) if (lab == i).sum() > 250])
    q = W / 1932.0; arm = np.zeros((W, W), np.uint8)       # the cuff and the sleeve to the frame's edge
    cv2.fillPoly(arm, [np.int32(np.array([(1632, 848), (1690, 826), (1935, 836), (1935, 1258), (1690, 1236), (1672, 1190), (1610, 1160), (1640, 1010)]) * q)], 1)
    hand = ndimage.binary_fill_holes(cv2.dilate(s.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))) > 0)
    core = ndimage.binary_fill_holes(cv2.dilate(s.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
    col = a.astype(float); t = cv2.GaussianBlur((np.clip((L - 50) / 90.0, 0, 1) * core).astype(np.float32), (0, 0), 0.8)[..., None]
    org = (R > 215) & (B < 90) & hand & ~core; h = ink * (1 - t) + skin * t; use = (hand & ~(arm > 0) & ~org)[..., None]
    col = np.where(use, h, col); full = (hand | (arm > 0)).astype(np.uint8)
    al = cv2.GaussianBlur(full * 255, (0, 0), 1.0); ys, xs = np.nonzero(al)
    cv2.imwrite(OUT + ".png", np.dstack([col.clip(0, 255).astype(np.uint8), al])[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    json.dump(dict(at=(int(xs.min()), int(ys.min())), m=list(m)), open(OUT + ".json", "w")); del _S[:]


def brush_hand(k, back, touch):
    c = k.c; hx = V5.MX - 62 * V5.MZ - back; hy = V5.MY - 92 * V5.MZ + A5.TIP_DY[0]; bs = A5.BRUSH_S[0]; bx = hx + 8 + A5.TIP_DX[0] - 27 * bs
    hand = (bx - 23 * bs, hy + 9)
    V5.dc.brush(k, bx, hy + 4, bs, 0.0)
    c.save(); c.translate(*hand); SEEN[:] = [tuple(c.get_matrix())]
    if os.path.exists(OUT + ".json"):
        if not _S:
            _S[:] = [cairo.ImageSurface.create_from_png(OUT + ".png"), json.load(open(OUT + ".json"))]
        inv = cairo.Matrix(*_S[1]["m"]); inv.invert(); c.transform(inv); c.translate(*_S[1]["at"])
        c.set_source_surface(_S[0], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
    c.restore()
    if touch:
        ds._lines(k, [(hx + 14, hy - 10, hx + 24, hy - 20), (hx + 18, hy + 4, hx + 30, hy + 4), (hx + 14, hy + 18, hx + 24, hy + 28)])


def install():
    V5.brush_hand = A5.brush_hand = brush_hand
