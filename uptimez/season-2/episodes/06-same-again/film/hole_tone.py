"""2 Jan: one skin for the vest hole in every shot. The colours of his approved k08 Gemini hole (e06_k08_sleeve_v6)
are laid onto any hole by brightness order, so each hole keeps its own shading but gets k08's skin."""
import cv2, numpy as np
_D = '/home/claude/e06g/'

def _skin(im, m, lo=30):
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)
    return (m > 0) & (h[..., 0] >= 4) & (h[..., 0] <= 26) & (h[..., 1] >= lo) & (h[..., 2] >= 90)

_k8 = cv2.imread(_D + 'e06_k08_sleeve_v6.png')
_m = np.zeros(_k8.shape[:2], np.uint8); cv2.ellipse(_m, (383, 1335), (60, 96), 4, 0, 360, 1, -1)
_r = _k8[_skin(_k8, _m)].astype(np.float32)
REF = _r[np.argsort(_r @ np.float32([0.114, 0.587, 0.299]))]
MEAN = REF.mean(0)

TARGET = np.median(_r, 0)                                   # k08's skin (median, so the cut edge does not pull it)

def tone(im, mask):
    """mask: bool, the hole's skin pixels. Shifts them so their median is k08's skin; the hole keeps its own shading."""
    o = im.copy(); ys, xs = np.nonzero(mask)
    if len(ys) == 0: return o
    px = im[ys, xs].astype(np.float32)
    o[ys, xs] = np.clip(px - np.median(px, 0) + TARGET, 0, 255).astype(np.uint8); return o

def hole_comp(im, centre, axes, ang, pick):
    """the skin component of a still key that is the hole (pick = its centroid, from a listing)"""
    m = np.zeros(im.shape[:2], np.uint8); cv2.ellipse(m, centre, (axes[0] + 20, axes[1] + 20), ang, 0, 360, 1, -1)
    s = _skin(im, m).astype(np.uint8); n, l, st, ce = cv2.connectedComponentsWithStats(s, connectivity=4)
    i = min(range(1, n), key=lambda i: np.hypot(*(ce[i] - pick)) if st[i, 4] > 200 else 1e9)
    return l == i
