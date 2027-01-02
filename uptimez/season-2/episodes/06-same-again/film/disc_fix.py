"""2 Jan (his pick: the plate stays): the cut-out disc on Flora's plate read as food (cold test 2/3). Its white merged
with the plate's white, so only the red stain showed. The disc is drawn back as cut cloth: a torn edge, a shadow on
the plate, the stain on top. Plate centres are film coords at 540x960, per shot (static camera)."""
import cv2, numpy as np
PLATE = {6: (456, 636), 7: (516, 686), 8: (316, 714), 9: (484, 654), 10: (360, 714), 11: (530, 594), 12: (436, 620), 13: (362, 716)}
K7B_T = (12.62, 13.8, (154, 710))           # k07b is a crop of k07 with its own plate place

def fix(im, k, t):
    p = K7B_T[2] if (k == 7 and K7B_T[0] <= t < K7B_T[1]) else PLATE.get(k)
    if p is None: return im
    H, W = im.shape[:2]; s = W / 540.0
    cx, cy = int(p[0] * s), int(p[1] * s); rx, ry = int(44 * s), int(26 * s)
    x0, y0, x1, y1 = max(0, cx - rx), max(0, cy - ry), min(W, cx + rx), min(H, cy + ry)
    box = im[y0:y1, x0:x1]
    h = cv2.cvtColor(box, cv2.COLOR_BGR2HSV).astype(int)
    red = (((h[..., 0] < 12) | (h[..., 0] > 165)) & (h[..., 1] > 70) & (h[..., 2] > 120))
    plate = ((box.min(2) > 185) & (h[..., 1] < 40)) | red                     # the plate: white china plus the stain on it
    plate = cv2.morphologyEx(plate.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, l, st, ce = cv2.connectedComponentsWithStats(plate)
    if n < 2: return im
    i = max(range(1, n), key=lambda i: st[i, 4])
    if st[i, 4] < 250 * s * s or (red & (l == i)).sum() < 6 * s * s: return im   # covered, out of frame, or no stain
    cs = cv2.findContours((l == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
    c0 = max(cs, key=cv2.contourArea)
    if len(c0) < 5: return im
    (pcx, pcy), (pw, ph), pa = cv2.fitEllipse(c0)
    if pw < ph: pw, ph, pa = ph, pw, pa + 90                                    # long axis across
    if abs(((pa + 90) % 180) - 90) > 20: pa = 0
    ys, xs = np.nonzero(red & (l == i)); ex, ey = xs.mean(), ys.mean()
    c = (int(ex), int(ey + ph * 0.06)); a, b = pw * 0.36, ph * 0.36               # the disc: a smaller flat oval where the stain is
    ax = (int(a), int(b))
    o = im.copy(); ob = o[y0:y1, x0:x1]; stain = box.copy()
    cv2.ellipse(ob, (c[0] + max(1, int(1.2 * s)), c[1] + max(1, int(1.5 * s))), ax, pa, 0, 360, (186, 192, 200), -1, cv2.LINE_AA)   # shadow on the plate
    cv2.ellipse(ob, c, ax, pa, 0, 360, (248, 250, 252), -1, cv2.LINE_AA)
    rng = np.random.default_rng(3)
    for ang in np.arange(0, 360, 14):
        r = np.deg2rad(ang + rng.uniform(-5, 5)); q = rng.uniform(0.92, 1.12)
        p0 = (int(c[0] + a * np.cos(r)), int(c[1] + b * np.sin(r)))
        p1 = (int(c[0] + a * q * 1.08 * np.cos(r)), int(c[1] + b * q * 1.12 * np.sin(r)))
        cv2.line(ob, p0, p1, (150, 152, 158), 1, cv2.LINE_AA)
    cv2.ellipse(ob, c, ax, 0, 0, 360, (150, 152, 158), 1, cv2.LINE_AA)       # the cut edge, thin and grey (cloth, not china)
    inside = np.zeros(box.shape[:2], np.uint8); cv2.ellipse(inside, c, (int(a * 0.95), int(b * 0.95)), pa, 0, 360, 1, -1)
    keep = red & inside.astype(bool)
    ob[keep] = stain[keep]                                                    # the stain on top, only on the disc
    return o
