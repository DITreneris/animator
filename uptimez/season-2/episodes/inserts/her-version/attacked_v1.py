"""TV: "She attacked me!" off Tomas's sheet of 29 Dec, 10:31 (8 drawings). One set for all of them; nothing stretched."""
import os, cv2, numpy as np
from functools import lru_cache
import steady_v1 as ST
P = os.path.dirname(os.path.abspath(__file__)) + "/gemini/attacked_sheet.jpg"; W, H, TOP = 1080, 1920, 88
SET = ((0, 40, 1080, 210), (560, 1000, 1080, 1200))
@lru_cache(None)
def cell(n):
    x, y = (30, 668, 1305, 1942)[(n - 1) % 4], (30, 742)[(n - 1) // 4]; a = cv2.imread(P)[y:y + 677, x:x + 603]; a = cv2.resize(a, (W, round(677 * W / 603)), interpolation=cv2.INTER_LANCZOS4)
    if n == 1: return a
    q = ST.points(cell(1), a, ((0, 26, 1080, 330),), step=20, good=.9); sx, tx, k = ST.fit(q, 0); r = ST.points(cell(1), a, SET + ((0, 1080, 1080, 1212),), step=20, good=.9); sy, ty, j = ST.fit(r, 1)
    LOG[n] = round(sx, 4), round(tx, 1), k, round(sy, 4), round(ty, 1), j; return ST.warp(a, np.float32([[sx, 0, tx], [0, sy, ty]]))
LOG = {}
def glass(a):
    """her glass, which Gemini left out of 7 and 8: the bowl of 6, where it stood (the stem is behind the show's corner)"""
    g = cell(6); m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(GLASS)], 1); m = cv2.GaussianBlur(np.float32(m), (0, 0), 1.)[..., None]; return (a * (1 - m) + g * m).astype(np.uint8)
GLASS = ((322, 846), (396, 846), (404, 900), (404, 930), (392, 962), (376, 975), (376, 1010), (346, 1010), (346, 975), (326, 960), (314, 930), (314, 900))
@lru_cache(None)
def frame(n):
    a = glass(cell(n)) if n > 6 else cell(n); o = np.empty((H, W, 3), np.uint8); o[:TOP] = a[:1]; h = len(a) - 8; o[TOP:TOP + h] = a[:h]; o[TOP + h:] = cell(1)[h - 1:h]; return o
K = ((0, 1), (2, 2), (4, 3), (7, 4), (9, 5), (13, 6), (17, 8))          # she shouts; a breath; the finger; the napkin torn away; the slap on the table; Ruby hides; one eye over the napkin. 7 is out: the napkin lies on the table there
def pose(d): return frame([n for t, n in K if d >= t][-1])
