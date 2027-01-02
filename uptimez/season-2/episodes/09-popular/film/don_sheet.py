"""Tomas's Gemini sheet of the star Don (12:07): selfie, glasses, on his knees with the curl, the same looking up. cut(n) = BGRA, whole; the thin curl in his fingers becomes the cardboard's own thick one."""
import where as WH
import sys; sys.path.insert(0, WH.E); ARG = sys.argv[1:]; sys.argv = ["x"]
import key as Q, cv2, numpy as np
from functools import lru_cache
SRC = (WH.E + "sheets/don_star.jpg"); BOX = {1: (60, 180, 700, 1290), 2: (710, 180, 1290, 1290), 3: (1290, 440, 1930, 1290), 4: (1930, 380, 2530, 1290)}
@lru_cache(None)
def sheet():
    i = cv2.imread(SRC); f = i.astype(np.float32); ex = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); ex = cv2.GaussianBlur(ex, (0, 0), .7); a = np.clip((150 - ex) / 110., 0, 1); g = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 6); o = np.dstack([f[..., 0], np.where(ex > 8, g, f[..., 1]), f[..., 2]])
    e = a[..., None]; ink = np.float32((20, 18, 48)); o = np.where(e > .97, o, o * e + ink * (1 - e)); return np.uint8(np.dstack([np.clip(o, 0, 255), a * 255]))
@lru_cache(None)
def raw(n):
    x0, y0, x1, y1 = BOX[n]; q = sheet()[y0:y1, x0:x1].copy(); k, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(q[..., 3] > 40)); m = np.uint8(l == 1 + s[1:, 4].argmax()); q[..., 3] *= cv2.dilate(m, np.ones((3, 3), np.uint8)); return q
@lru_cache(None)
def curl():
    """the curl alone, from his own head (pose 2): all above the skull's line"""
    q = raw(2)[:104, 320:430].copy(); m = np.uint8(q[..., 3] > 40); k, l, s, _ = cv2.connectedComponentsWithStats(m[:72]); j = 1 + s[1:, 4].argmax(); keep = np.zeros(m.shape, np.uint8); xs = np.nonzero((l == j)[71])[0]; xs = xs[xs < xs.min() + 16]; keep[:72] = m[:72]; 
    for y in range(72, 104): keep[y, max(xs.min() - 3, 0):xs.max() + 3] = 1
    w = np.zeros(m.shape, np.uint8); w[72:94, xs.max() + 12:] = m[72:94, xs.max() + 12:]; keep = np.maximum(keep, w)          # the spiral's lower turn
    q[..., 3] *= cv2.dilate(keep, np.ones((3, 3), np.uint8)); q[92:, :, 3] = 0; return q, (int(xs.mean()), 90)
def laid(q, c, root, at, k, deg, behind=True):
    M = cv2.getRotationMatrix2D(root, deg, k); M[:, 2] += np.float32(at) - root; a = c[..., 3:] / 255.; w = cv2.warpAffine(np.float32(np.dstack([c[..., :3] * a, a])), M, q.shape[1::-1]); qa = q[..., 3:] / 255.; qp = q[..., :3] * qa; A = qa + w[..., 3:] * (1 - qa); return np.uint8(np.clip(np.dstack([(qp + w[..., :3] * (1 - qa)) / np.maximum(A, 1e-4), A * 255]), 0, 255))
@lru_cache(None)
def cut(n):
    q = raw(n)
    if n < 3: return q
    q = q.copy(); c, r = curl(); pad = 40
    if n == 3: q[741:, :130, 3] = 0; at, d = (91, 738), 180
    else: q[:319, :140, 3] = 0; at, d = (98, 325), 0
    return laid(q, c, r, at, .78, d)
if __name__ == "__main__":
    o = []
    for n in BOX:
        q = cut(n); a = q[..., 3:] / 255.; c = np.uint8(q[..., :3] * a + np.float32((150, 120, 190)) * (1 - a)); c = cv2.copyMakeBorder(c, 0, 1110 - c.shape[0], 0, 640 - c.shape[1], cv2.BORDER_CONSTANT, value=(150, 120, 190)); o.append(c)
    cv2.imwrite("/tmp/s1.jpg", np.hstack(o))
    z = lambda n, x, y, w: cv2.resize(o[n - 1][y:y + w, x:x + w], (620, 620), interpolation=cv2.INTER_CUBIC); cv2.imwrite("/tmp/s2.jpg", np.hstack([z(1, 440, 90, 200), z(3, 0, 620, 200), z(4, 0, 250, 200)]))
