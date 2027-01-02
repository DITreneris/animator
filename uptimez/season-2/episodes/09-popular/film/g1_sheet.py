"""Tomas's last drawing (2 Jan): carry() one guard in the other's arms with the torch; crouch() the guard with the lighter."""
import where as WH
import cv2, numpy as np
from functools import lru_cache
@lru_cache(None)
def sheet():
    f = cv2.imread((WH.E + "sheets/guards_carry_lighter.jpg")).astype(np.float32); ex = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), .7); a = np.clip((74 - ex) / 56., 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 2); e = (a < .97)[..., None]; f = np.where(e, f * a[..., None] + np.float32((16, 14, 14)) * (1 - a[..., None]), f); k, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(a > .3)); return np.uint8(f), a, l, s
def one(x0, x1):
    f, a, l, s = sheet(); ids = [i for i in range(1, len(s)) if x0 <= s[i, 0] and s[i, 0] + s[i, 2] <= x1 and s[i, 4] > 300]; m = cv2.dilate(np.uint8(np.isin(l, ids)), np.ones((3, 3), np.uint8)); q = np.dstack([f, np.uint8(a * m * 255)]); ys, xs = np.nonzero(q[..., 3] > 60); return q[ys.min() - 4:ys.max() + 5, xs.min() - 4:xs.max() + 5].copy()
@lru_cache(None)
def carry(): return one(0, 1250)
@lru_cache(None)
def crouch(): return one(1350, 2576)
