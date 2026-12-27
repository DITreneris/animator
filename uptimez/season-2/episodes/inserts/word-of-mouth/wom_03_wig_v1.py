"""Mike Cain is bald under a wig, and the wig jumps when he lies (Tomas 27 Dec 20:01, D106). His own drawing (characters/politician/bow 01-05) taken apart as in Ruby TV 6, The Debate (06-debate/covers.py `undress`): the wig is his own hair, the bald head is the one Tomas approved there.
    hop(m, i, k, h, a): his picture m (phase i, scale k) with the wig h source units up, turned a degrees."""
import cv2, numpy as np
from scipy.interpolate import splprep, splev
_c = {}; Z = 4
FACE = [(108, 150), (110, 112), (110, 96), (112, 84), (117, 74), (130, 71), (150, 69.5), (170, 70.5), (184, 72.5), (194, 77), (196, 90), (198, 112), (200, 150)]
SKULL = [(109, 113), (105, 98), (102, 80), (106, 60), (118, 45), (134, 37), (153, 34.5), (172, 37), (188, 46), (199, 61), (202, 80), (202, 98), (200, 113)]
def parts(base, i):
    """(where the hair was, the bald head there, the wig), all at 4x."""
    if i in _c: return _c[i]
    f = base(i, Z)[0]; P = lambda q: np.int32([(x * Z, y * Z) for x, y in q]); h, w = f.shape[:2]; m = np.zeros((h, w), np.uint8); m[6 * Z:112 * Z, 84 * Z:252 * Z] = 255
    z = f[..., :3].astype(int); face = cv2.fillPoly(np.zeros((h, w), np.uint8), [P(FACE)], 255); skin = (z[..., 2] - z[..., 0] > 48) & (z[..., 2] > 110)
    ear = np.zeros((h, w), np.uint8); ear[107 * Z:, :109 * Z] = 255; ear[107 * Z:, 200 * Z:] = 255; grey = cv2.dilate(cv2.morphologyEx(np.uint8((z.min(2) > 140) & (z.max(2) - z.min(2) < 50)), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((9, 9), np.uint8)) > 0; ear[grey] = 0; m[(ear == 0) & grey & (np.arange(h)[:, None] > 100 * Z) & (np.arange(h)[:, None] < 122 * Z) & ((np.arange(w)[None] < 110 * Z) | (np.arange(w)[None] > 198 * Z))] = 255
    hair = m.copy(); hair[(face > 0) | (ear > 0)] = 0; wg = f.copy(); wg[..., 3] = np.minimum(f[..., 3], hair); wg[skin, 3] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(wg[..., 3] > 128)); wg[l != 1 + np.argmax(st[1:, 4]), 3] = 0; op = cv2.dilate(cv2.morphologyEx(np.uint8(wg[..., 3] > 128), cv2.MORPH_OPEN, cv2.getStructuringElement(2, (17, 17))), np.ones((3, 3), np.uint8)); wg[op == 0, 3] = 0
    X = np.array(SKULL, float).T * Z; c = np.int32(np.array(splev(np.linspace(0, 1, 400), splprep(X, s=0)[0])).T); t = f[int(80 * Z):int(84 * Z), int(135 * Z):int(165 * Z), :3].reshape(-1, 3); sk = tuple(int(v) for v in np.median(t, 0)) + (255,); dk = tuple(int(v * q) for v, q in zip(sk, (.74, .74, .90))) + (255,); ink = (20, 16, 30, 255)
    d = np.zeros_like(f); cv2.fillPoly(d, [c], sk, cv2.LINE_AA); e = d.copy(); cv2.fillPoly(e, [P([(196, 112), (194, 92), (191, 74), (186, 60), (176, 40), (214, 34), (214, 112)])], dk, cv2.LINE_AA); d = np.where(d[..., 3:] > 0, e, d); cv2.line(d, *[tuple(int(v * Z) for v in q) for q in ((130, 51), (148, 46))], (222, 236, 255, 255), 6 * Z, cv2.LINE_AA); cv2.polylines(d, [c], False, ink, 3 * Z, cv2.LINE_AA)
    q = (cv2.GaussianBlur(cv2.erode(face, np.ones((5 * Z + 1,) * 2)), (4 * Z + 1,) * 2, 0) / 255.)[..., None]; b = d * (1 - q) + f * q; b[ear > 0] = np.where(f[ear > 0][:, 3:] > 60, f[ear > 0], d[ear > 0]); _c[i] = (m, np.uint8(b), wg); return _c[i]


def hop(m, base, i, k, h, a=0.):
    if h < .3 or i > 5: return m
    z, b, w = parts(base, i); H, W = m.shape[:2]; r = lambda q: cv2.resize(q, (W, H), interpolation=cv2.INTER_AREA); o = np.where(r(z)[..., None] > 127, r(b), m).astype(np.float32); g = r(w).astype(np.float32); g[..., :3] *= g[..., 3:] / 255.
    M = cv2.getRotationMatrix2D((150 * k, 90 * k), a, 1.); M[1, 2] -= h * k; pad = int(60 * k); o = np.pad(o, ((pad, 0), (0, 0), (0, 0))); g = np.pad(g, ((pad, 0), (0, 0), (0, 0))); M2 = M.copy(); M2[1, 2] += pad - M[1, 1] * pad; M2[0, 2] -= M[0, 1] * pad
    g = cv2.warpAffine(g, M2, (W, H + pad)); A = g[..., 3:] / 255.; o0 = o[..., 3:] / 255.; na = A + o0 * (1 - A); o[..., :3] = (g[..., :3] + o[..., :3] * o0 * (1 - A)) / np.maximum(na, 1e-3); o[..., 3:] = na * 255; return np.uint8(np.clip(o, 0, 255))


import math, wom_03_times as TM
#      when the lie is out, how long the wig is in the air, how high (source units), the turn (Tomas 27 Dec 20:22 "Ok": a little for the friend, more for each "No!")
LIES = ((TM.TIMES["cain_friend"] + .84, .34, 17, 4), (TM.TIMES["cain_no"] + .04, .44, 36, -9), (TM.TIMES["cain_no2"] + .04, .48, 44, 10))
def now(t):
    """one hop, up fast and down on his head; no bounce."""
    for s, d, h, a in LIES:
        q = (t - s) / d
        if 0 < q < 1: return h * 4 * q * (1 - q), a * math.sin(math.pi * q)
    return 0., 0.
