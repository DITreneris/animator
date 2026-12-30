"""Tomas's 32 Gemini pictures of Sofía (28 Dec 07:47, gemini/oops_seq) laid into the hall. They keep the start picture's frame, so one fixed transform puts every pose on her mark. She is never redrawn."""
import os, cv2, numpy as np, cairo
import spoon_board_v1 as V
HERE = os.path.dirname(os.path.abspath(__file__)); Z, FX, FY = 5.3, 690, 1560; _C = {}


def cut(n):
    """the flat grey out (the gaps between her arms, tail and legs too, but not the pale spoon handle), the outline's soft edge kept"""
    if n not in _C:
        a = cv2.imread("%s/gemini/oops_seq/%02d.png" % (HERE, n)).astype(np.float32); bg = np.median(a[:200].reshape(-1, 3), 0); d = np.abs(a - bg).sum(2); q, L, st, _ = cv2.connectedComponentsWithStats((d < 7).astype(np.uint8), connectivity=4)
        out = np.isin(L, [i for i in range(1, q) if st[i, 4] > 260 and min(st[i, 2], st[i, 3]) > 11]).astype(np.uint8); near = cv2.dilate(out, np.ones((5, 5), np.uint8)) > 0; ink = np.array((27, 27, 41), np.float32)
        t = np.clip(d / np.abs(ink - bg).sum(), 0, 1); al = np.where(out > 0, 0, np.where(near & (t < .97), t, 1.0)); rgb = np.where((near & (al < 1))[..., None], ink, a)
        _C[n] = np.ascontiguousarray(np.dstack([rgb * al[..., None], al * 255]).clip(0, 255).astype(np.uint8))
    return _C[n]


def lay(k, n, air=0.0):
    """air: a breath in, 0..1 (she grows a little from the floor up)"""
    x, y, _ = V.SOF; a = cut(n); c = k.c; c.save(); c.translate(x, y); c.scale(1 - .004 * air, 1 + .022 * air); c.translate(-FX / Z, -FY / Z); c.scale(1 / Z, 1 / Z); c.set_source_surface(cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
def at(px, py):
    """a point of the picture, on the set"""
    return V.SOF[0] + (px - FX) / Z, V.SOF[1] + (py - FY) / Z
