"""What Dad's television shows, wide (16:9, no blurred sides): Jay's vertical film stood in his own studio carried on to the left, the watering-can score large on the wall; Sofia's clip on her own rings carried on to both sides.
jay(frame, two) and sofia(frame) -> 1556x876"""
import os, cv2, numpy as np
W, H = 1556, 876; HI = "/tmp/m/studio_hi"; _c = {}                                                                # wom_jay_studio_wide.py ... 3.2: the set at 1.456, its x = 1080 on the picture's right edge, its y = 196 on the top
def jay(f, two=False):
    K, tx, ty = (.6131, 172.01, 380.16) if two else (.7350, 80.04, 255.06); y0, h = (520, 850) if two else (400, 985); w = h * W / H; x1 = tx + 1080 * K                       # the film's place in the set (measured); the picture's right edge is the film's own
    b = _c.setdefault("b", cv2.imread(HI + "/back.png")); q = 1.456; z = W / w; P = lambda s, ox, oy: np.float32([[z * s, 0, z * (ox - (x1 - w))], [0, z * s, z * (oy - y0)]]); X0 = 1080 - b.shape[1] / q
    if two not in _c: _c[two] = cv2.warpAffine(b, P(1 / q, X0, 196), (W, H), flags=cv2.INTER_AREA if z / q < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    o = _c[two].copy(); m = np.ones(f.shape[:2], np.float32); m[224:440, 34:904] = 0; m = cv2.GaussianBlur(m, (0, 0), 2); M = P(K, tx, ty); g = cv2.warpAffine(cv2.GaussianBlur(f, (0, 0), .5), M, (W, H), flags=cv2.INTER_AREA); m = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]; m[:, -3:] = 1; o = np.uint8(o * (1 - m) + g * m)
    e = int(round(z * (tx - (x1 - w)))); p = _c.setdefault("p", cv2.warpAffine(b, P(1 / q, X0 - 105, 196), (W, H), borderMode=cv2.BORDER_REPLICATE)); o[:, :e] = p[:, :e]; cv2.line(o, (e, 0), (e, H), (24, 28, 40), 9)      # a split screen: his film on the right, the score on the wall on the left
    s = f[236:424, 48:890]; v = e - 70; s = cv2.resize(s, (v, int(188 * v / 842)), interpolation=cv2.INTER_AREA); x, y = 33, (H - s.shape[0]) // 2 - 30; o[y:y + s.shape[0], x:x + v] = s; return o
def sofia(f, first):
    if "r" not in _c:                                                                                            # her rings: one colour for each distance from their middle
        i = cv2.GaussianBlur(first, (0, 0), 3).astype(np.float32)[::6, ::6]; B, G, R = i[..., 0], i[..., 1], i[..., 2]; k = (R > G + 35) & (B > G + 15) & (G < 60) & (R > B); Y, X = np.nonzero(k); C = i[Y, X]; u = Y < 260; Y, X, C = Y[u], X[u], C[u]; best = None
        for cy in range(60, 260, 8):
            for cx in range(60, 121, 6):
                r = np.int32(np.hypot(X - cx, Y - cy) / 4); n = np.bincount(r) + 1e-6; e = sum(((C[:, c] - (np.bincount(r, C[:, c]) / n)[r]) ** 2).sum() for c in range(3))
                if best is None or e < best[0]: best = e, cx, cy
        _, cx, cy = best; r = np.int32(np.hypot(X - cx, Y - cy) / 4); n = np.bincount(r); t = np.stack([np.bincount(r, C[:, c]) / np.maximum(n, 1) for c in range(3)], 1); ok = np.nonzero(n > 6)[0]; t = np.stack([np.interp(np.arange(400), ok, t[ok, c]) for c in range(3)], 1); print("rings", cx * 6, cy * 6)
        _c["r"] = cx * 6, cy * 6, t
    cx, cy, t = _c["r"]; y0, h = 330, 1120; z = H / h; w = int(1080 * z); x = (W - w) // 2
    if "s" not in _c: Y, X = np.mgrid[0:H, 0:W]; r = np.hypot((X - x) / z - cx, Y / z + y0 - cy) / 24; _c["s"] = np.uint8(np.stack([np.interp(r, np.arange(400), t[:, c]) for c in range(3)], 2).clip(0, 255))
    o = _c["s"].copy(); o[:, x:x + w] = cv2.resize(f[y0:y0 + h], (w, H), interpolation=cv2.INTER_AREA); cv2.line(o, (x - 3, 0), (x - 3, H), (18, 14, 30), 7); cv2.line(o, (x + w + 2, 0), (x + w + 2, H), (18, 14, 30), 7); return o
