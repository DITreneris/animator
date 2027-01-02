"""Tomas's burning clip (2 Jan, 07:06; 1920x1080, 24 fps, 240 pictures, flat green): key(j) = picture j, see-through. Foot of the board at (960, 1010), made from fire_start.py at .86.
1-25 the flame at the foot · 26-60 up the legs · 61-100 the coat · 101-135 the head · 136-165 the curl comes off · 166-215 the grin alone · 216-240 it falls to ash, the curl lies on it"""
import where as WH
import cv2, numpy as np
from functools import lru_cache
@lru_cache(8)
def key(j):
    f = cv2.imread((WH.E + "burn/%03d.png") % j).astype(np.float32); ex = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), .6); a = np.clip((150 - ex) / 110., 0, 1); lim = np.maximum(f[..., 0], f[..., 2]) + 4; e = a < .98; g = np.where(ex > 6, np.minimum(f[..., 1], lim), f[..., 1]); f = np.dstack([f[..., 0], g, f[..., 2]]); f = np.where(e[..., None], f * a[..., None] + np.float32((14, 16, 30)) * (1 - a[..., None]), f); return np.uint8(np.clip(np.dstack([f, a * 255]), 0, 255))
