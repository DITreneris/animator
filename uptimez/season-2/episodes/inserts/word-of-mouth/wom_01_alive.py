"""Dr. Otto: parts of a finished drawing moved softly in place (his "ok" to the motion map, 25 Dec 17:50): a head tips, a lamp swings, a cheek throbs, fingers drum. Nothing is redrawn."""
import math
import cv2, numpy as np
_m = {}


def mask(shape, hw, soft):
    """shape: ("c", x, y, rx, ry) or a polygon; soft: the width of the give round it. Quarter size."""
    k = (repr(shape), hw, soft)
    if k not in _m:
        m = np.zeros((hw[0] // 4, hw[1] // 4), np.float32)
        if shape[0] == "c": cv2.ellipse(m, (int(shape[1] / 4), int(shape[2] / 4)), (max(1, int(shape[3] / 4)), max(1, int(shape[4] / 4))), 0, 0, 360, 1, -1)
        else: cv2.fillPoly(m, [np.int32(np.float32(shape) / 4)], 1)
        _m[k] = cv2.GaussianBlur(m, (0, 0), soft / 4)
    return _m[k]


def move(im, parts):
    """parts: (shape, soft, dict(rot=deg, at=(x, y), dx=, dy=, k=scale))."""
    parts = [p for p in parts if any(abs(p[2].get(a, z) - z) > e for a, z, e in (("rot", 0, .02), ("dx", 0, .2), ("dy", 0, .2), ("k", 1, .002)))]
    if not parts: return im
    H, W = im.shape[:2]; yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32); xx = xx * 4 + 1.5; yy = yy * 4 + 1.5; fx, fy = np.zeros_like(xx), np.zeros_like(xx)
    for s, soft, d in parts:
        m = mask(s, (H, W), soft); ax, ay = d.get("at", (0, 0)); t = math.radians(d.get("rot", 0)); k = 1 / d.get("k", 1.); X, Y = xx - ax - d.get("dx", 0), yy - ay - d.get("dy", 0); c, n = math.cos(t) * k, math.sin(t) * k; fx += m * (c * X + n * Y + ax - xx); fy += m * (-n * X + c * Y + ay - yy)
    fx, fy = (cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR) for f in (fx, fy)); gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); return cv2.remap(im, gx + fx, gy + fy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def blink(im, eyes, skin, tilt=0.):
    """the whites closed for a moment: the lid's skin and one line."""
    im = im.copy()
    for x, y in eyes:
        w = (im.min(2) > 205).astype(np.uint8); n, l = cv2.connectedComponents(w); r = 70; q = l[y - r:y + r, x - r:x + r]; ids = [i for i in np.unique(q) if i and (q == i).sum() > 250 and (l == i).sum() < 14000]; e = np.isin(l, ids).astype(np.uint8); e[: y - r] = e[y + r:] = 0; e[:, : x - r] = e[:, x + r:] = 0
        if not e.any(): continue
        p = cv2.convexHull(np.argwhere(e)[:, ::-1].astype(np.int32)); m = np.zeros(e.shape, np.uint8); cv2.fillConvexPoly(m, p, 1); m = cv2.dilate(m, np.ones((9, 9), np.uint8)) * (im.max(2) > 60); im[m > 0] = skin; (cx, cy), (a, b), _ = cv2.fitEllipse(p); R = (a + b) / 4; cv2.ellipse(im, (int(cx), int(cy)), (int(R), int(R * .35)), tilt, 0, 180, (18, 18, 28), 7, cv2.LINE_AA)
    return im


def pupils(im, eyes, dx, dy):
    """each pupil lifted out whole and set down again inside its own white; eyes: a point on each pupil."""
    if abs(dx) + abs(dy) < .5: return im
    src = im; im = im.copy(); R = 62
    for x, y in eyes:
        y0, x0 = y - R, x - R; w = src[y0:y + R, x0:x + R].astype(np.float32); dark = (w.max(2) < 110).astype(np.uint8); dark = cv2.morphologyEx(dark, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, l, st, ce = cv2.connectedComponentsWithStats(dark); ok = [j for j in range(1, n) if 40 < st[j][4] < 2600 and max(st[j][2], st[j][3]) < 56]
        if not ok: continue
        i = min(ok, key=lambda j: np.hypot(*(ce[j] - R))); cx, cy = st[i][0] + st[i][2] / 2, st[i][1] + st[i][3] / 2; r = max(st[i][2], st[i][3]) / 2 + 3; yy, xx = np.mgrid[0:2 * R, 0:2 * R]; d = np.hypot(xx - cx, yy - cy)
        white = ((w.min(2) > 205) | (d < r)).astype(np.uint8); n2, l2 = cv2.connectedComponents(white); eye = cv2.erode((l2 == l2[int(cy), int(cx)]).astype(np.uint8), np.ones((3, 3), np.uint8)); eye = cv2.GaussianBlur(eye.astype(np.float32), (3, 3), 0)[..., None]
        a = np.clip(r - d, 0, 1).astype(np.float32); base = w * (1 - np.clip(r + 1.5 - d, 0, 1)[..., None]) + 252 * np.clip(r + 1.5 - d, 0, 1)[..., None]; M = np.float32([[1, 0, dx], [0, 1, dy]]); a2 = cv2.warpAffine(a, M, (2 * R, 2 * R))[..., None]; p2 = cv2.warpAffine(w * a[..., None], M, (2 * R, 2 * R)); new = base * (1 - a2) + p2
        im[y0:y + R, x0:x + R] = np.clip(w * (1 - eye) + new * eye, 0, 255).astype(np.uint8)
    return im
