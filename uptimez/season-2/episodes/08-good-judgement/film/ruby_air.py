"""Ruby on air for E08, nothing generated: Tomas's microphone pose (wom_zoe/ruby_green_poses_tomas.jpg, no. 5), the wide eyes and the lipstick arm of the
library take ruby_phone_lipstick (picture 90). Both are the same drawing of her head: found by features, not by eye.
All pictures are kept in the take's pixels (720x1280), then doubled."""
import cv2, numpy as np
import paths; F = paths.take(paths.RUBY + "runway/ruby_phone_lipstick.webm"); Q = 2
def reg(b, a, box=None):
    s = cv2.SIFT_create(6000); m = None
    if box: m = np.zeros(b.shape[:2], np.uint8); m[box[1]:box[3], box[0]:box[2]] = 255
    ka, da = s.detectAndCompute(cv2.cvtColor(a, 6), None); kb, db = s.detectAndCompute(cv2.cvtColor(b, 6), m); g = [x for x, y in cv2.BFMatcher().knnMatch(db, da, k=2) if x.distance < .75 * y.distance]
    M, i = cv2.estimateAffinePartial2D(np.float32([kb[x.queryIdx].pt for x in g]), np.float32([ka[x.trainIdx].pt for x in g]), ransacReprojThreshold=4); return M, int(i.sum())
up = lambda M: np.float32(M) * Q
SZ = (720 * Q, 1280 * Q)
def key(x):
    f = x.astype(np.float32); d = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), 1.2); a = 1 - np.clip((d - 18) / 60, 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 4); return np.dstack([f, a * 255]).astype(np.uint8)
_g = cv2.imread(paths.WL + "wom_zoe/ruby_green_poses_tomas.jpg"); _w = _g.shape[1] / 5; POSE = _g[:, int(4 * _w) + 6:int(5 * _w) - 6]
M5, n5 = reg(POSE, F[45].copy()); _b = cv2.warpAffine(POSE, up(M5), SZ, flags=cv2.INTER_CUBIC, borderValue=(56, 176, 0)); BODY = key(_b)
T90 = cv2.resize(F[90], SZ, interpolation=cv2.INTER_CUBIC)
