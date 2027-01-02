"""2 Jan: the vest hole in moving shots (k13 walk) drawn like his approved Gemini hole: the beige oval near the rose
becomes skin with a frayed white edge. Found per frame: beige pixels close to the rose, their hull is the hole."""
import cv2, numpy as np

def fix(rgb, al, reach=110):
    hsv = cv2.cvtColor(rgb, cv2.COLOR_BGR2HSV).astype(int)
    on = al[..., 0] > 0.5 if al.ndim == 3 else al > 0.5
    red = on & (((hsv[..., 0] < 9) | (hsv[..., 0] > 165)) & (hsv[..., 1] > 110) & (hsv[..., 2] > 100))
    if red.sum() < 30: return rgb
    ys, xs = np.nonzero(red); rx, ry = np.median(xs), np.median(ys)
    yy, xx = np.mgrid[0:rgb.shape[0], 0:rgb.shape[1]]
    near = (np.hypot(xx - rx, yy - ry) < reach) & on
    tan = near & (hsv[..., 0] >= 9) & (hsv[..., 0] <= 26) & (hsv[..., 1] >= 45) & (hsv[..., 1] <= 150) & (hsv[..., 2] >= 110) & (hsv[..., 2] <= 215)
    tan = cv2.morphologyEx(tan.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(tan)
    if n < 2: return rgb
    big = [i for i in range(1, n) if st[i, 4] > 40]
    if not big: return rgb
    pts = np.column_stack(np.nonzero(np.isin(l, big)))[:, ::-1].astype(np.int32)
    hull = cv2.convexHull(pts)
    full = np.zeros(tan.shape, np.uint8); cv2.fillConvexPoly(full, hull, 1)
    if full.sum() > 20000: return rgb                       # not a hole (gate failed)
    o = rgb.copy()
    inside = full.astype(bool) & np.isin(l, big) | (full.astype(bool) & (hsv[..., 0] >= 9) & (hsv[..., 0] <= 26) & (hsv[..., 2] < 225) & (hsv[..., 2] > 100))
    yy2 = np.nonzero(full)[0]; top, bot = yy2.min(), yy2.max()
    ys, xs = np.nonzero(inside); t = np.clip((ys - top) / max(1, bot - top) / 0.3, 0, 1)[:, None]
    o[ys, xs] = (np.float32([126, 166, 218]) * t + np.float32([114, 152, 200]) * (1 - t)).astype(np.uint8)
    # the old outline and lace just outside: white torn cloth
    ring = cv2.dilate(full, np.ones((3, 3), np.uint8)).astype(bool) & ~full.astype(bool) & on   # 2 Jan: thin rim
    lace = ring & ~((hsv[..., 1] > 110) & ((hsv[..., 0] < 9) | (hsv[..., 0] > 35)))   # not the rose or leaves
    o[lace] = (226, 231, 234)
    out = cv2.dilate(full, np.ones((9, 9), np.uint8)).astype(bool) & ~full.astype(bool) & on
    navy = (hsv[..., 0] >= 100) & (hsv[..., 0] <= 130) & (hsv[..., 1] > 80)
    o[out & (hsv[..., 2] < 130) & ~navy & (hsv[..., 1] <= 110)] = (226, 231, 234)   # 2 Jan: no dark outline round torn cloth
    rng = np.random.default_rng(5)
    for (px, py) in hull[:, 0, :]:
        pass
    c = cv2.findContours(full, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0][0]
    Mo = cv2.moments(c); cx, cy = Mo['m10'] / max(1, Mo['m00']), Mo['m01'] / max(1, Mo['m00'])
    for (px, py) in c[::5, 0, :]:
        d = np.hypot(px - cx, py - cy) + 1e-6; L = rng.uniform(2, 4)
        cv2.line(o, (int(px), int(py)), (int(px + (px - cx) / d * L), int(py + (py - cy) / d * L)), (205, 210, 215), 1, cv2.LINE_AA)
    return o
