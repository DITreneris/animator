"""Tomas's acting sheets of 28 Dec, 20:07 (shh_b, shh_d: 8 + 8 drawings of the two at the table), laid on one another by the things that stand still, at the film's width."""
import cv2, numpy as np, os
from functools import lru_cache
G = os.path.dirname(os.path.abspath(__file__)) + "/gemini/"; K = 1080 / 603.
CELL = {**{"b%d" % (i + 1): ("shh_b", (28, 667, 1306, 1945)[i % 4], (29, 743)[i // 4], 603, 678 if i < 4 else 677) for i in range(8)}, **{"d%d" % (i + 1): ("shh_d", (11, 654, 1297, 1939)[i % 4], (13, 734)[i // 4], 625, 702) for i in range(8)}, **{"l%d" % (i + 1): ("love_l", (29, 666, 1303, 1941)[i % 4], (31, 741)[i // 4], 606, 677) for i in range(8)}, **{"m%d" % (i + 1): ("aim_m", (40, 672, 1303, 1935)[i % 4], (38, 740)[i // 4], 600, 669) for i in range(8)}, **{"o%d" % (i + 1): ("again_o", (29, 666, 1303, 1941)[i % 4], (29, 741)[i // 4], 606, 678) for i in range(8)}, "n1": ("aim_n", 0, 0, 1277, 1435), "n2": ("aim_n", 1299, 0, 1277, 1435), "f1": ("shh_f", 36, 36, 1232, 1376), "f2": ("shh_f", 1307, 36, 1232, 1376)}
@lru_cache(None)
def raw(n): f, x, y, w, h = CELL[n]; return cv2.imread(G + f + ".jpg")[y:y + h, x:x + w]
W, H = 1080, 1214
def still():
    m = np.zeros((H, W), np.uint8); m[20:360, 60:500] = 255; m[700:1060, 0:70] = 255; m[0:380, 560:1070] = 255; m[1165:1205, 0:1080] = 255; return m
@lru_cache(None)
def cell(n):
    """one drawing at the film's width, registered on b1"""
    a = raw(n); k = W / a.shape[1]; b = cv2.resize(a, (W, round(a.shape[0] * k)), interpolation=cv2.INTER_CUBIC); b = b[:H] if b.shape[0] >= H else cv2.copyMakeBorder(b, 0, H - b.shape[0], 0, 0, cv2.BORDER_REPLICATE)
    if n == "b1": return b, np.eye(2, 3, dtype=np.float32), 1.
    t = cell("d6" if n[0] in "flmno" else "b1")[0]; g = lambda x: cv2.GaussianBlur(cv2.cvtColor(x, 6), (0, 0), 3).astype(np.float32); A = np.float32([[.985, 0, 7], [0, .902, -4]]) if n[0] == "d" else np.eye(2, 3, dtype=np.float32); c, A = cv2.findTransformECC(g(t), g(b), A, cv2.MOTION_AFFINE, (3, 200, 1e-6), still(), 5); return cv2.warpAffine(b, A, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE), A, c
Y0 = 400                                                                                     # the table's back edge lands on the film's own (1515)
@lru_cache(None)
def middle(s): return np.median(np.stack([cell("%s%d" % (s, i))[0] for i in range(1, 9)]), 0).astype(np.uint8)
VIRT = {}
# Gemini copied a leftover of an old nose onto her left cheek, and later two of them (Tomas, 28 Dec): windows on the bare cheek, read off a sheet at 322/380
NOSE = {"d6": (120, 138, 178, 198), "d7": (120, 138, 178, 198), "d8": (120, 138, 178, 198), "f1": (85, 146, 128, 202), "f2": (125, 138, 172, 198), "l1": (82, 136, 128, 192), "l2": (88, 140, 136, 188), "l3": (80, 142, 128, 194), "l4": (84, 150, 138, 206), "l5": (52, 172, 98, 238), "l6": (82, 142, 134, 202), "l8": (86, 146, 138, 204), "m1": (88, 144, 138, 204), "m2": (90, 138, 138, 198), "m3": (88, 138, 142, 198), "m4": (118, 126, 182, 206), "m5": (88, 142, 142, 202), "m7": (68, 138, 146, 200), "m8": (74, 142, 150, 204), "o2": (62, 138, 142, 202), "o3": (48, 164, 130, 242), "o4": (66, 122, 142, 192), "o5": (16, 142, 97, 222), "o6": (68, 138, 148, 200), "o7": (68, 138, 149, 200), "o8": (58, 138, 140, 202)}
EXACT = {"m7": (672, 1034, 742, 1096), "m8": (672, 1034, 741, 1096), "o2": (672, 1036, 743, 1098), "o3": (655, 1080, 731, 1142), "o4": (668, 1020, 744, 1090), "o5": (628, 1040, 684, 1106), "o6": (674, 1036, 744, 1096), "o7": (674, 1036, 747, 1096), "o8": (672, 1036, 743, 1098)}      # beside the real nose: film pixels
def one_nose(im, n, win=None, hard=95):
    """the faint lines in the window go, the skin under them stays; dark drawing (lashes, lips, glass, jaw) is not touched"""
    if n not in NOSE: return im
    if n == "o5" and win is None: im = one_nose(im, n, (728, 1034, 746, 1086))
    if win or n in EXACT: x0, y0, x1, y1 = win or EXACT[n]
    else: x0, y0, x1, y1 = [int(v * 1.18) for v in NOSE[n]]; x0 += 590; x1 += 590; y0 += 860; y1 += 860
    r = im[y0:y1, x0:x1].copy(); f = r.astype(int); sk = np.median(f.reshape(-1, 3), 0); d = np.abs(f - sk).max(2); dark = cv2.dilate((d > hard).astype(np.uint8), np.ones((9, 9), np.uint8)); m = cv2.dilate(((d > 5) & (dark == 0)).astype(np.uint8), np.ones((5, 5), np.uint8)) * (1 - dark)
    fl = cv2.GaussianBlur(cv2.medianBlur(cv2.copyMakeBorder(np.where(d[..., None] > 5, sk, f).astype(np.uint8), 20, 20, 20, 20, cv2.BORDER_REFLECT), 31), (0, 0), 5)[20:-20, 20:-20]; a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None]; im = im.copy(); im[y0:y1, x0:x1] = (r * (1 - a) + fl * a).round().astype(np.uint8); return im
@lru_cache(None)
def frame(n):
    """a full film frame: what does not act is one and the same picture in all eight; wall above and the table's front from the set"""
    if n in VIRT: return VIRT[n]()
    a, z = cell(n)[0], middle({"f": "d", "n": "m"}.get(n[0], n[0])); d = cv2.GaussianBlur(cv2.absdiff(a, z).max(2), (0, 0), 1.5); m = cv2.dilate(np.uint8(d > 20), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); k, L, S, _ = cv2.connectedComponentsWithStats(m); m = np.isin(L, [q for q in range(1, k) if S[q, 4] > 900]).astype(np.float32); m[:, 0:60] = 0; m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; c = (z * (1 - m) + a * m)
    p = cv2.imread(G + "8_set.png").astype(np.float32); f = p.copy(); top = np.median(z[14:40].astype(np.float32), 0)[None]; top[:, 130:] = cv2.GaussianBlur(top[:, 130:], (0, 0), 25); f[:Y0 + 6] = top; f[Y0 + 6:Y0 + 1200] = c[6:1200]
    for y in range(36): u = y / 36.; f[Y0 + 6 + y] = top * (1 - u) + f[Y0 + 6 + y] * u
    for y in range(10): u = y / 10.; f[Y0 + 1190 + y] = c[1190 + y] * (1 - u) + p[Y0 + 1190 + y] * u
    f = one_nose(f.clip(0, 255).astype(np.uint8), n)
    if n in ("o1", "o2", "o3", "o8"): f = one_nose(f, n, (772, 1276, 832, 1336), 200)                 # and scratches on her chest
    if n in ("o2", "o4", "o5", "o6", "o7", "o8"): q = np.zeros((1920, 1080), np.uint8); q[1074:1086, 574:644] = 255; f = f.copy(); f[1040:1120, 540:680] = cv2.inpaint(f[1040:1120, 540:680], q[1040:1120, 540:680], 4, cv2.INPAINT_TELEA)      # a scribble over the rim
    return f
# ---------------------------------------------------------------- 29 Dec, 06:07: four sheets of eight between two of the drawings above (p love, r true, s aim, q her)
NEW = {"p": ("love2", (21, 661, 1299, 1939), (18, 655), 616, 615), "r": ("true2", (24, 666, 1308, 1949), (24, 666), 601, 601), "s": ("aim2", (26, 663, 1301, 1939), (26, 657), 611, 604), "q": ("her2", (29, 666, 1300, 1937), (27, 657), 605, 604),
       "u": ("sofa2", (49, 677, 1305, 1933), (79, 747), 594, 623), "w": ("again2", (49, 679, 1309, 1940), (49, 665), 588, 574)}              # 06:41
INIT = {"u": ((1, 0, 0), (0, 1.0345, 18)), "w": ((1, 0, 0), (0, 1.0, 20))}
import json
_old, Q0 = frame, 600; RF = G + "reg_29dec.json"; REG = json.load(open(RF)) if os.path.exists(RF) else {}
def _still():
    m = np.zeros((1080, 1080), np.uint8); m[5:170, 90:470] = 255; m[520:900, 0:70] = 255; m[0:190, 600:1070] = 255; m[1000:1070] = 255; return m
@lru_cache(None)
def sq(n):
    """one new drawing, laid on the film's own picture"""
    f, X, Y, w, h = NEW[n[0]]; i = int(n[1]) - 1; x, y = X[i % 4], Y[i // 4]; a = cv2.imread(G + f + "_sheet.jpg")[y:y + h, x:x + w]; b = cv2.resize(a, (1080, round(h * 1080 / w)), interpolation=cv2.INTER_CUBIC); b = cv2.warpAffine(b, np.float32(INIT.get(n[0], np.eye(2, 3))), (1080, 1080), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); t = _old("l1")[Q0:Q0 + 1080]
    if n not in REG: g = lambda z: cv2.GaussianBlur(cv2.cvtColor(z, 6), (0, 0), 3).astype(np.float32); REG[n] = cv2.findTransformECC(g(t), g(b), np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE, (3, 100, 1e-5), _still(), 5)[1].tolist(); json.dump(REG, open(RF, "w"))
    A = np.float32(REG[n])
    return cv2.warpAffine(b, A, (1080, 1080), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
def tone(a, ref):
    """gain and shift per colour that bring a to ref, off what is alike in both"""
    o = []
    for c in range(3):
        x, y = a[::3, ::3, c].ravel().astype(np.float32), ref[::3, ::3, c].ravel().astype(np.float32); k = np.ones(len(x), bool)
        for _ in range(6): g, b = np.polyfit(x[k], y[k], 1); r = np.abs(x * g + b - y); k = r < max(6, np.percentile(r, 55))
        o.append((g, b))
    return o
def toned(a, T_): return np.dstack([cv2.LUT(a[..., c], (np.arange(256) * g + b).clip(0, 255).astype(np.uint8)) for c, (g, b) in enumerate(T_)])
@lru_cache(None)
def tone_of(k): return tone(np.vstack([sq(k + str(i)) for i in (1, 4)]), np.vstack([sq("s" + str(i)) for i in (1, 4)])) if k in NEW else tone(_old(k + ("1" if k != "d" else "4"))[Q0:Q0 + 1080], sq("s1"))
@lru_cache(None)
def sq_mid(k): return np.median(np.stack([toned(sq(k + str(i)), tone_of(k)) for i in range(1, 9)]), 0).astype(np.uint8)
@lru_cache(None)
def frame(n):
    if n[0] not in NEW:
        a = _old(n); k = n[0]
        if n == "o5":                                                                    # Gemini's smear over the rim: the wall, the line of her hair and the hair again
            a = a.copy(); t0, t1 = a[1073].copy().astype(np.float32), a[1093].copy().astype(np.float32); X = np.arange(584, 650); K_ = np.where(X > 616, .4, 0.)
            for y in range(1074, 1093): r = (y - 1073) / 20.; a[y, 584:650] = t0[np.int32(X - K_ * (y - 1073))] * (1 - r) + t1[np.int32(X + K_ * (1093 - y))] * r
            b = a[1068:1112, 536:616].copy(); wall, hair = np.median(a[1060:1070, 540:560].reshape(-1, 3), 0), np.median(a[1060:1070, 588:600].reshape(-1, 3), 0); y, x = np.mgrid[1068:1112, 536:616].astype(np.float32); e = 580 + (y - 1068) * .03; u = np.clip(x - e + .5, 0, 1)[..., None]; l = np.clip(4 - np.abs(x - e), 0, 1)[..., None]; c = (wall * (1 - u) + hair * u) * (1 - l) + np.array((18, 10, 32)) * l
            rim = 1110 - 5 * np.sqrt(np.clip(1 - ((x - 576) / 42) ** 2, 0, 1)); m = np.clip(rim - y, 0, 1) * np.clip((y - 1070) / 3, 0, 1) * np.clip((x - 538) / 4, 0, 1) * np.clip((610 - x) / 6, 0, 1); a[1068:1112, 536:616] = (b * (1 - m[..., None]) + c * m[..., None]).astype(np.uint8)
        if n == "o2": a = a.copy(); r = np.linspace(0, 1, 14)[:, None, None]; a[1077:1091, 612:648] = (a[1076:1077, 612:648] * (1 - r) + a[1091:1092, 612:648] * r).astype(np.uint8); a[1077:1087, 570:612] = a[1076:1077, 570:612]
        f = a.copy(); f[:1680] = toned(a[:1680], tone_of(k)) if k in "bdflmno" else a[:1680]; return f
    k = n[0]; a, z = toned(sq(n), tone_of(k)), sq_mid(k); d = cv2.GaussianBlur(cv2.absdiff(a, z).max(2), (0, 0), 1.5); m = cv2.dilate(np.uint8(d > 20), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); c_, L, S, _ = cv2.connectedComponentsWithStats(m); m = np.isin(L, [q for q in range(1, c_) if S[q, 4] > 900]).astype(np.float32); m[:, :60] = 0; m[:170, :470] = 0; m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]; c = z * (1 - m) + a * m
    f = frame("o7" if k in "uw" else "l1").astype(np.float32).copy(); e = np.ones((1080, 1, 1), np.float32); e[:40, 0, 0] = np.linspace(0, 1, 40); e[985:1000, 0, 0] = np.linspace(1, 0, 15); e[1000:] = 0; f[Q0:Q0 + 1080] = f[Q0:Q0 + 1080] * (1 - e) + c * e; return f.clip(0, 255).astype(np.uint8)
# ---------------------------------------------------------------- 29 Dec, 09:30: the set stands
import steady_v1 as ST
SET = ((64, 440, 480, 800), (0, 1030, 150, 1500), (0, 1490, 1080, 1600)); _loose = frame
@lru_cache(None)
def frame(n):
    a = _loose(n)
    if n == "l1": return a
    r = _loose("l1"); A, k = ST.lay(r, a, SET); f = ST.warp(a, A); u = np.ones((1920, 1, 1), np.float32); u[1590:] = 0; u[1575:1590, 0, 0] = np.linspace(1, 0, 15); f = f * u + a * (1 - u)
    v = np.zeros((1920, 1080, 1), np.float32); v[:760] = 1; v[760:775] = np.linspace(1, 0, 15)[:, None, None]; f = r * v + f * (1 - v); LOG[n] = np.round(A, 3).tolist(), k; return f.clip(0, 255).astype(np.uint8)
LOG = {}
if __name__ == "__main__":
    import sys
    for k in "uw": print(k, [REG[k + str(i)] for i in range(1, 9) if sq(k + str(i)) is not None][::3])
    r = [cv2.resize(frame(n)[560:1660], (320, 326), interpolation=cv2.INTER_AREA) for n in ["%s%d" % (k, i) for k in "uw" for i in range(1, 9)] + "o7 o3 o5 o6 o4 s8 o2 o7".split()]
    cv2.imwrite("/tmp/cv/bt.jpg", np.vstack([np.hstack(r[i:i + 8]) for i in range(0, 24, 8)]))
