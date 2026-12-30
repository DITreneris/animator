"""One Ruby (Tomas, 30 Dec, 06:40: the viewer sees another nose). Her nose in one size and her irises brown, as in the canon library (ruby_R09), on every sofa drawing."""
import cv2, numpy as np, sheets_v1 as SH, life_v1 as LF
from functools import lru_cache
RAW = SH.frame
EL = lambda k: cv2.getStructuringElement(2, (k, k)); CUTS = {"d4": 104}; X0, X1, Y0, Y1 = 640, 940, 960, 1130
def skin(a): r = a[Y0:Y1, X0 + 10:X1 - 10]; return np.array([np.bincount(r[..., c].ravel()).argmax() for c in range(3)], float)
def nose(n):
    """(x, y, w, h, mask) of the painted nose line"""
    a = RAW(n); r = a[Y0:Y1, X0:X1].astype(int); lum = (skin(a) - r).mean(2); m = np.uint8((lum > 22) & (r.max(2) > 88)); m[CUTS.get(n, 999):] = 0; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, EL(3)); k, L, S, C = cv2.connectedComponentsWithStats(m)
    c = [(S[q][3], q) for q in range(1, k) if 26 <= S[q][3] <= 80 and 10 <= S[q][2] <= 50 and 90 < S[q][4] < 1000 and 40 < C[q][0] < 260 and S[q][1] > 12]
    if not c: return None
    q = max(c)[1]; x, y, w, h, _ = S[q]; return x + X0, y + Y0, w, h, np.uint8(L == q)
def renose(im, n, src):
    """n's nose taken off, src's put where it was: the same bridge, the same foot line grows down only as far as the lips allow"""
    x, y, w, h, m = nose(n); r = im[Y0:Y1, X0:X1]; im = im.copy(); im[Y0:Y1, X0:X1] = cv2.inpaint(r, cv2.dilate(m, EL(9)), 5, cv2.INPAINT_TELEA)
    sx, sy, sw, sh, sm = nose(src); b = RAW(src); p = 6; g = b[sy - p:sy + sh + p, sx - p:sx + sw + p].astype(float) / skin(b); k = cv2.GaussianBlur(np.float32(cv2.dilate(sm, EL(7)))[sy - p - Y0:sy + sh + p - Y0, sx - p - X0:sx + sw + p - X0], (0, 0), 1.)[..., None]
    cx = x + w / 2; bot = y + h; top = int(round(bot - sh + (sh - h) * (0 if n in ("d3", "d4", "r1") else .35))); l = int(round(cx - sw / 2)); t = im[top - p:top + sh + p, l - p:l + sw + p]; t[:] = (t * (1 - k + g * k)).clip(0, 255).astype(np.uint8); return im
@lru_cache(None)
def lids(n):
    """her open eyes in the drawing as painted; half-shut ones too"""
    a = RAW(n); w = np.uint8(a.min(2) > 198); w[:900] = 0; w[1110:] = 0; w[:, :620] = 0; w[:, 1010:] = 0; w = cv2.morphologyEx(w, cv2.MORPH_CLOSE, EL(33)); k, L, S, C = cv2.connectedComponentsWithStats(w); o = []
    for q in sorted([q for q in range(1, k) if S[q][4] > 250 and 28 < S[q][2] < 135 and 9 < S[q][3] < 85], key=lambda q: S[q][1])[:2]: z = np.zeros(w.shape, np.uint8); cv2.fillPoly(z, [cv2.convexHull(cv2.findContours(np.uint8(L == q), 0, 1)[0][0])], 1); o.append(z)
    return o
PUPIL = {"l4": ((747, 1029, 13, 1019), (865, 1029, 13, 1019)), "p1": ((None,), (842, 1006, 12.5, 999)), "p7": ((None,), (803, 1055, 13, 1044)), "r1": ((None,), (820, 1019, 12.5, 0)), "r3": ((832, 1000, 13, 0), (933, 992, 11.5, 0)), "r4": ((829, 1001, 13, 0), (933, 992, 11.5, 0)),
         "r5": ((832, 999, 13, 0), (940, 994, 12, 0)), "r6": ((826, 997, 13, 0), (936, 992, 12, 0)), "r7": ((824, 991, 13, 0), (934, 976, 12, 0))}          # read by eye where the dot runs into the lid: x, y, radius, the lid's lower edge
def eye(im, a, x, y, R, al2):
    """her brown eye at x, y: a dark rim, brown, the pupil, a light"""
    s = 4; k = 160; c = (k, k); z = np.zeros((2 * k, 2 * k, 3), np.float32); al = np.zeros((2 * k, 2 * k), np.float32); r = R * s; cv2.circle(al, c, round(r), 1, -1, cv2.LINE_AA)
    for q, col in ((1.06, (18, 14, 22)), (.86, (30, 52, 92)), (.52, (16, 14, 20))): cv2.circle(z, c, round(r * q), col, -1, cv2.LINE_AA)
    cv2.circle(z, (round(k - r * .34), round(k - r * .36)), round(r * .25), (255, 255, 255), -1, cv2.LINE_AA); H, W = im.shape[:2]
    A = np.float32([[1 / s, 0, x - k / s], [0, 1 / s, y - k / s]]); b = cv2.GaussianBlur; f = lambda v: cv2.warpAffine(b(v, (0, 0), 1.6), A, (W, H), flags=cv2.INTER_LINEAR); aa = (f(al) * al2)[..., None]; return (im * (1 - aa) + f(z) * aa).clip(0, 255).astype(np.uint8)
def iris(im, n):
    """the black dot becomes her brown eye; never outside the open eye"""
    im = im.copy(); a = RAW(n); H = PUPIL.get(n, ()); soft = lambda m: cv2.GaussianBlur(np.float32(m), (0, 0), .7)
    E = sorted(lids(n), key=lambda e: np.where(e.any(0))[0].mean())
    for i in range(2):
        if len(H) > i and H[i][0]:
            x, y, r, lid = H[i]; m = np.ones(a.shape[:2], np.uint8); m[:lid] = 0; im = eye(im, a, x, y, r, soft(m)); continue
        if i >= len(E): continue
        e = E[i]; d = cv2.morphologyEx(np.uint8((a.max(2) < 70) & (cv2.erode(e, EL(5)) > 0)), cv2.MORPH_OPEN, EL(5)); k, L, S, C = cv2.connectedComponentsWithStats(d)
        if k < 2: continue
        (x, y), r = cv2.minEnclosingCircle(cv2.findContours(np.uint8(L == 1 + S[1:, 4].argmax()), 0, 1)[0][0]); im = eye(im, a, x, y, min(16, r * 1.25), soft(cv2.erode(e, EL(3))))
    return im

NOSE = dict([("b%d" % i, "u1") for i in range(1, 9)] + [("d3", "u1"), ("r1", "u1"), ("r2", "q3")] + [("r%d" % i, "q3") for i in range(3, 9)]); DARK = ["b%d" % i for i in range(1, 9)] + ["d3"] + ["r%d" % i for i in range(1, 8)] + ["l%d" % i for i in (1, 2, 3, 4, 6)] + ["p%d" % i for i in range(1, 8)]
@lru_cache(None)
def frame(n):
    a = RAW(n); a = iris(a, n) if n in DARK else a; return renose(a, n, NOSE[n]) if n in NOSE else a
