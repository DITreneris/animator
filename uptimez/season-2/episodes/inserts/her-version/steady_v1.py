"""One set for every drawing (Tomas, 29 Dec, 09:30: the frame is static). Gemini's sheets never lie quite alike: each drawing is laid on the first one by what does not act."""
import cv2, numpy as np
G = lambda a: cv2.cvtColor(a, 6)
def points(ref, im, boxes, S=72, R=26, step=26, good=.93):
    """where small squares of the set are in im: [(x, y in ref, x, y in im)]"""
    a, b, o = G(ref), G(im), []; q = lambda l, m, h: (l - h) / (2 * (l - 2 * m + h)) if abs(l - 2 * m + h) > 1e-6 else 0.
    for x0, y0, x1, y1 in boxes:
        for y in range(max(R, y0), min(a.shape[0] - S - R, y1 - S) + 1, step):
            for x in range(max(R, x0), min(a.shape[1] - S - R, x1 - S) + 1, step):
                t = a[y:y + S, x:x + S]; gx, gy = np.abs(np.diff(t.astype(int), axis=1)).mean(), np.abs(np.diff(t.astype(int), axis=0)).mean()
                if t.std() < 9: continue
                r = cv2.matchTemplate(b[y - R:y + S + R, x - R:x + S + R], t, cv2.TM_CCOEFF_NORMED); _, v, _, (u, w) = cv2.minMaxLoc(r)
                if v < good or not (0 < u < 2 * R and 0 < w < 2 * R): continue
                o.append((x + S / 2, y + S / 2, x + S / 2 + u - R + q(r[w, u - 1], v, r[w, u + 1]), y + S / 2 + w - R + q(r[w - 1, u], v, r[w + 1, u]), gx > .6, gy > .6))
    return np.array(o, float).reshape(-1, 6)
def fit(P, c):
    """ref -> im along one axis, a scale and a shift, the odd ones left out"""
    P = P[P[:, 4 + c] > 0]; x, y = P[:, c], P[:, 2 + c]
    if len(x) < 4: return 1., 0., 0
    d = y - x; k = np.abs(d - np.median(d)) < 6
    for t in (4, 2.5, 1.5, 1.): 
        if k.sum() < 60 or np.ptp(x[k]) < 400: return 1., float(np.median(d[k])) if k.any() else 0., int(k.sum())
        s, m = np.polyfit(x[k], y[k], 1); k = np.abs(s * x + m - y) < t
    return s, m, int(k.sum())
def lay(ref, im, boxes):
    P = points(ref, im, boxes); (sx, tx, nx), (sy, ty, ny) = fit(P, 0), fit(P, 1); return np.float32([[sx, 0, tx], [0, sy, ty]]), (nx, ny)
def warp(im, A): return cv2.warpAffine(im, A, (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
