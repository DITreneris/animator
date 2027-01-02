"""2 Jan (his pick A): the plate goes; the cut-out piece of shirt lies on the counter as a crumpled cloth scrap
(his Gemini drawing, e06_scrap_sprite.png). Per frame: find the plate near its place in the shot, fill it with the
counter, lay the scrap over it. Plate places are film coords at 540x960 (static camera)."""
import cv2, numpy as np, os
PLATE = {6: (456, 636), 7: (516, 686), 8: (316, 714), 9: (484, 594), 10: (360, 714), 11: (530, 594), 12: (436, 620), 13: (362, 716)}
K7B = (12.62, 13.8, (154, 710))
MISS = []
SCRAP = cv2.imread('/home/claude/e06g/e06_scrap_sprite.png', cv2.IMREAD_UNCHANGED)

def find(im, p, s, stain=True):
    H, W = im.shape[:2]; cx, cy = int(p[0] * s), int(p[1] * s); rx, ry = int(50 * s), int(30 * s)
    x0, y0, x1, y1 = max(0, cx - rx), max(0, cy - ry), min(W, cx + rx), min(H, cy + ry)
    b = im[y0:y1, x0:x1]; h = cv2.cvtColor(b, cv2.COLOR_BGR2HSV).astype(int)
    red = ((h[..., 0] < 10) | (h[..., 0] > 165)) & (h[..., 1] > 140) & (h[..., 2] > 120)   # the stain, not her skin
    m = (((b.min(2) > 158) & (h[..., 1] < 55)) | red).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    n, l, st, ce = cv2.connectedComponentsWithStats(m)
    best = None
    for i in range(1, n):
        x, y, w, hh, a = st[i]
        edge = x == 0 or x + w >= b.shape[1]
        if a < 40 * s * s or a > 4000 * s * s or (w < 1.6 * hh and not edge) or w < 10 * s: continue
        if stain and not (red & (l == i)).any() and not edge: continue              # the plate carries the stain (at the frame edge it may be cut off)
        d = np.hypot(ce[i][0] + x0 - cx, ce[i][1] + y0 - cy)
        if d < 30 * s and (best is None or d < best[0]): best = (d, i)
    if best is None: return None
    full = np.zeros(im.shape[:2], np.uint8); full[y0:y1, x0:x1] = (l == best[1])
    return full

def rowfill(im, g):
    """fill the plate row by row from the counter left and right of it (the counter's bands are level)"""
    o = im.copy(); ys = np.nonzero(g.any(1))[0]; W = im.shape[1]
    for y in ys:
        xs = np.nonzero(g[y])[0]; a, b = xs.min() - 3, xs.max() + 3
        if a < 0: a = b
        if b >= W: b = a
        a, b = max(0, min(W - 1, a)), max(0, min(W - 1, b))
        L, R = im[y, a].astype(np.float32), im[y, b].astype(np.float32)
        u = ((xs - xs.min()) / max(1, xs.max() - xs.min()))[:, None]
        o[y, xs] = (L * (1 - u) + R * u).astype(np.uint8)
    return cv2.GaussianBlur(o, (1, 5), 0) * g[..., None] + im * (1 - g[..., None])

EARLY = {}   # 2 Jan: removing the early empty plate by code failed twice (rim left, then streaks); waits for a Gemini edit of the k03/k04 paintings

import early_plate as EP

def fix(im, k, t):
    if k in EP.ORG and os.path.exists(EP.D + f'gem_plate_k{k:02d}_v1.png'): return EP.fix(im, k)
    if k in EARLY:
        s = im.shape[1] / 540.0; m = find(im, EARLY[k], s, stain=False)
        if m is None:
            MISS.append((k, round(t, 3))); return im
        cs = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]; c = max(cs, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(c)
        g = np.zeros(m.shape, np.uint8)                                 # the whole plate: china, grey rim, outline (its bounding oval, grown)
        cv2.ellipse(g, (int(x + w / 2), int(y + h / 2 + 2 * s)), (int(w * 0.62), int(h * 0.95 + 3 * s)), 0, 0, 360, 1, -1)
        hv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)
        skin = (hv[..., 0] <= 25) & (hv[..., 1] > 40) & (hv[..., 2] > 150)   # his hand on it stays
        skin = cv2.dilate(skin.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
        g[skin] = 0
        return rowfill(im, g)
    p = K7B[2] if (k == 7 and K7B[0] <= t < K7B[1]) else PLATE.get(k)
    if p is None: return im
    s = im.shape[1] / 540.0
    m = find(im, p, s)
    if m is None:
        MISS.append((k, round(t, 3))); return im
    x, y, w, h = cv2.boundingRect(m)
    g = cv2.dilate(m, np.ones((int(9 * s) | 1,) * 2, np.uint8))          # the plate, its grey side and its outline
    o = rowfill(im, g)
    sw = int(w * 1.2); sh = int(SCRAP.shape[0] * sw / SCRAP.shape[1])
    spr = cv2.resize(SCRAP, (sw, sh), interpolation=cv2.INTER_AREA)
    X = int(x + w / 2 - sw / 2); Y = int(y + h - sh * 0.86)                # its front edge where the plate's was
    H, W = o.shape[:2]; xa, ya, xb, yb = max(0, X), max(0, Y), min(W, X + sw), min(H, Y + sh)
    if xb <= xa or yb <= ya: return o
    sp = spr[ya - Y:yb - Y, xa - X:xb - X]; a = sp[..., 3:4].astype(np.float32) / 255
    # keep anything that was in front of the plate (her hand, the pen) in front of the scrap
    front = (~g.astype(bool)) & (im.astype(int).max(2) - im.astype(int).min(2) > 60)
    fr = front[ya:yb, xa:xb][..., None]
    reg = o[ya:yb, xa:xb].astype(np.float32)
    o[ya:yb, xa:xb] = np.where(fr, im[ya:yb, xa:xb], (sp[..., :3] * a + reg * (1 - a))).astype(np.uint8)
    return o
