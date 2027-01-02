"""1 Jan (his word): walk-in drawings 14-16 carry the old generated door in front of the buyer:
its glass greys him (hair turns grey) and its edge line runs through his body. Here the glass is taken
off him (the tint is measured on the empty set behind the same glass) and the line through him is painted out."""
import cv2, numpy as np
import door as DR
_C = {}

def _edge(img):
    """The old door's near-vertical dark edge through the doorway: x as a function of y (or None)."""
    dark = (img.max(2) < 80).astype(np.uint8) * 255; dark[:520] = 0; dark[1070:] = 0; dark[:, :140] = 0; dark[:, 430:] = 0
    ls = cv2.HoughLinesP(dark, 1, np.pi / 180, 120, minLineLength=320, maxLineGap=10)
    if ls is None: return None
    best = None
    for x1, y1, x2, y2 in ls.reshape(-1, 4):
        if abs(x2 - x1) > 0.12 * abs(y2 - y1): continue           # near vertical only
        L = abs(y2 - y1)
        if best is None or L > best[0]: best = (L, x1, y1, x2, y2)
    if best is None: return None
    _, x1, y1, x2, y2 = best
    return lambda y: x1 + (x2 - x1) * (y - y1) / float(y2 - y1 or 1)

def fix(img, n):
    if n not in (14, 15, 16): return img
    if n in _C: return _C[n]
    ref = DR._ref().astype(np.float32); f = img.astype(np.float32)
    h, w = img.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    ed = _edge(img)
    if ed is None: _C[n] = img; return img
    ex = ed(yy)
    him = DR.buyer_mask(img) | ((np.abs(f - ref).max(2) > 45) & (yy > 540) & (yy < 1070) & (xx > 120) & (xx < 460))
    him = cv2.morphologyEx(him.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)).astype(bool)
    glass = (xx >= ex + 6) & (xx < 455) & (yy > DR.YT + 10) & (yy < DR.SILL[0] - 8)
    bg = glass & ~cv2.dilate(him.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool) & (np.abs(f - ref).max(2) < 60)
    o = f.copy()
    if bg.sum() > 2000:
        for c in range(3):
            a, b = np.polyfit(ref[bg][:, c], f[bg][:, c], 1)
            if 0.3 < a < 1.05:
                sel = glass & him
                o[sel, c] = np.clip((f[sel, c] - b) / a, 0, 255)
    # the edge line through him: dark strokes within 7 px of the edge, on his body only
    line = (np.abs(xx - ex) < 7) & (f.max(2) < 95) & cv2.dilate(him.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (yy > 540) & (yy < 1070)
    o = o.astype(np.uint8)
    if line.any(): o = cv2.inpaint(o, cv2.dilate(line.astype(np.uint8), np.ones((3, 3), np.uint8)), 4, cv2.INPAINT_TELEA)
    _C[n] = o; return o
