# E06 stage 3: one move of the body in the shots where nobody acted (M4), pose to pose, arms turning about the shoulder.
# k06: Don's pointing arm comes down after the snip. k09, k10: Don waves the contract (still selling). k13: Don pumps the contract.
import cv2, numpy as np
from stage1 import diffmask, solid, sprite, put, ease, P


def keys(u, ks):
    v = ks[0][1]
    for (a, va), (b, vb) in zip(ks, ks[1:]):
        if a <= u <= b: return va + (vb - va) * ease((u - a) / (b - a))
        if u > b: v = vb
    return v


def arm_mask(img, box, keep_x=None, thr=40):
    x0, y0, x1, y1 = box
    d = diffmask(img, thr); m = np.zeros_like(d); m[y0:y1, x0:x1] = d[y0:y1, x0:x1]
    f = img.astype(int); navy = ((f[..., 0] - f[..., 2] > 25) & (f.max(2) > 50)).astype(np.uint8)
    m[cv2.dilate(navy, np.ones((9, 9), np.uint8)) > 0] = 0                      # the vest and its outline stay
    if keep_x: m[:, keep_x[0]:keep_x[1]] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 1: m = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    return solid(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)))


def light_mask(img, box):
    # paper, sleeve and hand by colour (the shop behind them is not the empty plate here), with their lines: the hull
    x0, y0, x1, y1 = box; f = img[y0:y1, x0:x1].astype(int)
    c = ((f.min(2) > 185) | ((f[..., 2] > 200) & (f[..., 2] - f[..., 0] > 40) & (f[..., 1] > 140))).astype(np.uint8)
    c = cv2.morphologyEx(c, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(c)
    keep = np.isin(l, [j for j in range(1, n) if st[j, 4] > 150])
    m = np.zeros(img.shape[:2], np.uint8)
    hull = cv2.convexHull(cv2.findNonZero(keep.astype(np.uint8)))
    cv2.fillConvexPoly(m[y0:y1, x0:x1], hull, 1)
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    ff = img.astype(int); navy = ((ff[..., 0] - ff[..., 2] > 25) & (ff.max(2) > 50)).astype(np.uint8)
    m[cv2.dilate(navy, np.ones((7, 7), np.uint8)) > 0] = 0
    return m


def swing(img, mask, pivot, ang, fill=None):
    if abs(ang) < 0.1: return img
    f = img.astype(int); navy = ((f[..., 0] - f[..., 2] > 25) & (f.max(2) > 50)).astype(np.uint8)
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    m = mask.astype(bool); ys, xs = np.nonzero(m)
    d = np.array(pivot, float) - np.array([xs.mean(), ys.mean()]); d /= np.linalg.norm(d)
    armside = ((xx - pivot[0]) * d[0] + (yy - pivot[1]) * d[1]) < 4
    near = (np.hypot(xx - pivot[0], yy - pivot[1]) < 70) & (cv2.dilate(navy, np.ones((15, 15), np.uint8)) > 0) & (navy == 0) & armside
    g = cv2.dilate(mask, np.ones((5, 5), np.uint8)).astype(bool) | near          # the sleeve's end at the vest goes too
    b = img.copy(); b[g] = (P if fill is None else fill)[g]
    # the sleeve runs on under the vest: smear its last 40 px toward the shoulder, so a turned arm never shows its cut end
    end = m & (np.hypot(xx - pivot[0], yy - pivot[1]) < 75)
    ext_rgb = img.copy(); ext_m = m.copy()
    for st in range(2, 34, 2):
        Mt = np.float32([[1, 0, d[0] * st], [0, 1, d[1] * st]])
        sm = cv2.warpAffine(end.astype(np.uint8), Mt, (img.shape[1], img.shape[0])).astype(bool) & ~ext_m
        si = cv2.warpAffine(img, Mt, (img.shape[1], img.shape[0]))
        ext_rgb[sm] = si[sm]; ext_m |= sm
    s, c = sprite(ext_rgb, ext_m.astype(np.uint8))
    M = cv2.getRotationMatrix2D(pivot, ang, 1.0); nc = M @ np.array([c[0], c[1], 1.0])
    return vest_front(put(b, s, nc, ang), img, pivot)


def vest_front(o, base, pivot, r=110):
    # the vest (and its dark edge) is in front of the sleeve at the shoulder: no chip, no stray dash at the joint
    f = base.astype(int); navy = ((f[..., 0] - f[..., 2] > 25) & (f.max(2) > 50)).astype(np.uint8)
    edge = cv2.dilate(navy, np.ones((7, 7), np.uint8)) & (f.max(2) < 110)
    m = (navy | edge).astype(bool)
    yy, xx = np.mgrid[0:o.shape[0], 0:o.shape[1]]
    m &= np.hypot(xx - pivot[0], yy - pivot[1]) < r
    o = o.copy(); o[m] = base[m]
    return o


SHOTS = {
    # shot: (box of the arm in the 1080 frame, x range kept out of the mask, shoulder, [(t, angle), ...] in film seconds)
    6:  ((0, 1040, 326, 1240), (318, 1080), (318, 1185), [(10.15, 0), (10.4, -6), (10.85, 36), (11.0, 32)]),
    # rig v1 (31 Dec): k04 "...they line up!" - his drawn point is in by 4.7 and then holds; one lift on "line up"
    4:  ((0, 1040, 326, 1240), (318, 1080), (318, 1185), [(4.95, 0), (5.1, 0), (5.27, -5), (5.55, -1.8), (5.95, 0)]),
}
_M = {}


def apply(img, k, t):
    if k not in SHOTS: return img
    box, keep, piv, ks = SHOTS[k]
    if not (ks[0][0] <= t): return img
    if k not in _M: _M[k] = light_mask(img, box) if keep == 'light' else arm_mask(img, box, keep)
    fill = None
    if k == 4:                                                         # behind his arm: this frame's own wall, column by column
        g = cv2.dilate(_M[k], np.ones((9, 9), np.uint8)).astype(bool); fill = img.astype(np.float32).copy()
        for x in np.where(g.any(0))[0]:
            ys = np.where(g[:, x])[0]
            for seg in np.split(ys, np.where(np.diff(ys) > 1)[0] + 1):
                a, b = max(seg[0] - 3, 0), min(seg[-1] + 3, img.shape[0] - 1)
                w = np.linspace(0, 1, len(seg))[:, None]
                fill[seg, x] = img[a, x] * (1 - w) + img[b, x] * w
        fill = fill.astype(np.uint8)
    if keep == 'light':                                                # behind the paper: the wall of this very frame, row by row
        g = cv2.dilate(_M[k], np.ones((5, 5), np.uint8)).astype(bool); fill = img.copy()
        for y in np.where(g.any(1))[0]:
            xs = np.where(~g[y])[0]; xs = xs[xs < box[2] + 40]
            if len(xs): fill[y, g[y]] = img[y, xs[np.argmin(np.abs(xs - box[2]))]]
    return swing(img, _M[k], piv, keys(t, ks), fill)
