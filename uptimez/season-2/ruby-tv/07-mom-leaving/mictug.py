"""The microphone and the hand: Tomas's clip on green (30 Dec, 240 drawings, 24 a second). The clip draws a second microphone in Mom's hand (drawings 20-104); here there is one.
Holding (21-49): the second handle is taken out with Ruby as she is in drawing 14, the two red blocks become one. Pulling (55-97): the second block goes, and Mom with her armchair is drawn nearer until her fists are on the one microphone. 98-104 are never shown."""
import cv2, numpy as np, functools
NEAR = 14
def E(n): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
def red_(a): i = a.astype(int); return ((i[..., 2] > 115) & (i[..., 1] < 70) & (i[..., 0] < 85)).astype(np.uint8)
def skin_(a): i = a.astype(int); return ((i[..., 2] > 175) & (i[..., 1] > 110) & (i[..., 1] < 215) & (i[..., 2] - i[..., 0] > 35)).astype(np.uint8)
def isgreen(a): i = a.astype(int); return i[..., 1] - np.maximum(i[..., 0], i[..., 2]) > 60
class Tug:
    def __init__(s, frames): s.L = frames; s.base = cv2.imread(frames[13]); s.G = np.median(s.base[:60].reshape(-1, 3), 0)
    def raw(s, i): return cv2.imread(s.L[i - 1])
    @functools.lru_cache(3)
    def get(s, i):
        a = s.raw(i)
        if 21 <= i <= 53: return s.hold(a) if i < 50 else a
        if 54 <= i <= 97: p = s.pull(a); return p if p is not None else s.get(i - 1)
        return a
    def hold(s, a):
        a = a.copy(); x0, y0, x1, y1 = 480, 305, 520, 350; r = red_(a[300:372, 440:520]); q = a[300:372, 440:520]; m = cv2.morphologyEx(r, cv2.MORPH_CLOSE, np.ones((3, 13), np.uint8)); k = (m > 0) & (r == 0) & (q.max(2) < 150); q[k] = np.median(q[r > 0], 0)
        P = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(P, [np.int32([(484, 402), (509, 398), (517, 438), (478, 438), (478, 412)])], 1); fist = cv2.dilate(cv2.morphologyEx(skin_(a), cv2.MORPH_OPEN, E(3)), E(5)); fist[404:] = 0
        P = P * (1 - fist); w = cv2.GaussianBlur(P.astype(np.float32), (0, 0), .7)[..., None]; return (a * (1 - w) + s.base * w).astype(np.uint8)
    def pull(s, a):
        a = a.copy(); r = red_(a); r[:270] = 0; r[430:] = 0; r[:, :510] = 0; r[:, 700:] = 0; r = cv2.morphologyEx(r, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, l, st, ce = cv2.connectedComponentsWithStats(r, connectivity=4); k = [q for q in range(1, n) if st[q, 4] > 60]
        k.sort(key=lambda q: ce[q][0]); L = l == k[0]; (cx, cy), (w, h), an = cv2.minAreaRect(np.argwhere(L)[:, ::-1].astype(np.float32)); bx = cv2.boxPoints(((cx, cy), (w, h), an)); up = max(((bx[(j + 1) % 4] - bx[j]) for j in range(4)), key=lambda v: v[0] - .0 * v[1]); up = up / np.linalg.norm(up)      # along the block, to the right
        dn = np.array((-up[1], up[0])); dn = dn if dn[1] > 0 else -dn; hw = max(abs((bx - (cx, cy)) @ up)); hh = max(abs((bx - (cx, cy)) @ dn)); Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]]; u = (X - cx) * up[0] + (Y - cy) * up[1]; v = (X - cx) * dn[0] + (Y - cy) * dn[1]
        sk = cv2.morphologyEx(skin_(a), cv2.MORPH_OPEN, E(3)); n, l2, st, ce = cv2.connectedComponentsWithStats(sk); side = lambda f: np.isin(l2, [q for q in range(1, n) if st[q, 4] > 12 and f((ce[q][0] - cx) * up[0] + (ce[q][1] - cy) * up[1])]).astype(np.uint8); HL, HR = side(lambda w: w <= hw * .55), side(lambda w: w > hw * .55); grow = lambda h_, c: cv2.dilate(cv2.morphologyEx(h_, cv2.MORPH_CLOSE, E(c)), E(5)); solid = (grow(HL, 5) | grow(HR, 9)) > 0; dL, dR = (cv2.distanceTransform(1 - h_, cv2.DIST_L2, 5) for h_ in (HL, HR)); gap = (abs(dL - dR) < 1.3) & (dL > .8) & (dL < 11) & (dR < 11) & (v > hh) & (v < hh + 50) & (abs(u) < hw + 25); solid &= ~gap
        keep = (abs(u) < hw + 2.2) & (abs(v) < hh + 2.2) | (abs(u) < hw + 1.5) & (v < -hh) | solid; dark = (a.max(2) < 120) & (u > 2) & (v > -hh - 6) & (v < hh + 13) & (u < hw + 34); R2 = cv2.dilate((red_(a) & ~L & (u > 0) & (u < hw + 45) & (abs(v) < 45)).astype(np.uint8), E(15)) > 0
        kill = (R2 | dark) & ~keep; kill = cv2.morphologyEx(kill.astype(np.uint8), cv2.MORPH_CLOSE, E(3)) > 0; a[kill & ~keep] = s.G; a[gap] = s.G
        e = [np.array((cx, cy)) + up * (hw + 1.1) + dn * q for q in (-hh, hh)]; S = 16; cv2.line(a, tuple(int(round(z * S)) for z in e[0]), tuple(int(round(z * S)) for z in e[1]), (28, 20, 24), 2, cv2.LINE_AA, 4)                  # its edge, where the other one lay
        n, l3, st, ce = cv2.connectedComponentsWithStats((~isgreen(a)).astype(np.uint8)); big = [q for q in range(1, n) if st[q, 4] > 20000]; s.split = len(big) > 1
        if not s.split: return None
        mom = max(big, key=lambda q: ce[q][0]); m = cv2.dilate((l3 == mom).astype(np.uint8), E(7)); o = a.copy(); o[m > 0] = s.G; M = np.float32([[1, 0, -NEAR], [0, 1, 0]]); T = lambda q: cv2.warpAffine(q, M, (a.shape[1], a.shape[0]), borderMode=cv2.BORDER_REPLICATE); f = a.astype(np.float32); d = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), .7); al = (np.clip((190 - d) / 150, 0, 1) * m)[..., None]
        al, q = T(al)[..., None], T(a); o = (o * (1 - al) + q * al).astype(np.uint8); o[cv2.dilate(gap.astype(np.uint8), E(3)).astype(bool) & isgreen(o) & (dL < 5)] = (28, 20, 24); return o            # the line between their hands
# ---- what the film shows: (its second, the clip's drawing); the words' stretches come from tools/clip_lips.py (our voice, his clip)
SAY1, SAY2 = .36, .50
L1 = ((0.00, 0.94), (0.08, 1.00), (0.16, 1.08), (0.24, 1.17), (0.32, 1.25), (0.40, 1.33), (0.48, 1.41), (0.56, 1.49), (0.64, 1.58), (0.72, 1.68), (0.80, 1.77), (0.88, 1.86), (0.96, 1.97), (1.04, 2.02))
L2 = ((0.00, 7.18), (0.08, 7.28), (0.16, 7.38), (0.24, 7.46), (0.32, 7.54), (0.40, 7.62), (0.48, 7.70), (0.56, 7.77), (0.64, 7.83), (0.72, 7.89), (0.80, 7.97), (0.88, 8.05), (0.96, 8.13), (1.04, 8.24), (1.12, 8.35), (1.20, 8.43))
PULL, WIN, END1 = 1.46, 2.11, 2.75
def first(u):
    if u < .34: return 8 + int(u / .34 * 10.99)
    if u < PULL: return max(23, min(49, int(np.interp(u - SAY1, *zip(*L1)) * 24 + 1)))
    if u < WIN: return 55 + int((u - PULL) / (WIN - PULL) * 39.99)
    return min(126, 105 + int((u - WIN) * 32))
def second(u):
    if u < .40: return 148 + int(u / .40 * 13.99)
    if u < SAY2: return 169 + int((u - .40) * 30)
    return int(np.interp(u - SAY2, *zip(*L2)) * 24 + 1) if u < SAY2 + 1.2 else min(214, 203 + int((u - SAY2 - 1.2) * 24))
