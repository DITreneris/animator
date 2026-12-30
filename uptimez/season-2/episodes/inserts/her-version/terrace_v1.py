"""Tomas's two terrace sheets of 28 Dec, 21:11 (oops_sheet: 6 drawings of Sofia and Ruby, sign_sheet: 6 of Ruby and the Client), laid on one another by what stands still."""
import cv2, numpy as np, os
from functools import lru_cache
G = os.path.dirname(os.path.abspath(__file__)) + "/gemini/"; W, H = 1080, 1920
BOX = {"p": ("oops_sheet", (24, 622, 1220), (30, 1150), 571, 1092), "s": ("sign_sheet", (43, 859, 1675), (35, 851), 778, 778)}
BASE = {"p": np.float32([[1.892, 0, 0], [0, 1.843, -20]]), "s": np.float32([[1.4, 0, -4], [0, 1.4, 250]])}
@lru_cache(None)
def raw(n): f, X, Y, w, h = BOX[n[0]]; i = int(n[1]) - 1; return cv2.imread(G + f + ".jpg")[Y[i // 3]:Y[i // 3] + h, X[i % 3]:X[i % 3] + w]
def still(k, h, w):
    """where nobody acts: sky, sign, candle, plate / railing, the folder, the plate, the wine at the edge"""
    m = np.zeros((h, w), np.uint8)
    if k == "p": m[0:175, :] = 255; m[600:h - 30, 0:370] = 255; m[720:830, 430:] = 255; m[830:, :] = 255
    else: m[600:, 0:] = 255; m[0:140] = 255
    return m
@lru_cache(None)
def matrix(n):
    """scale and place only, no slant: the camera did not move"""
    if n[1] == "1": return BASE[n[0]]
    a, b = raw(n), raw(n[0] + "1"); h, w = a.shape[:2]; s = cv2.SIFT_create(8000, contrastThreshold=.02); g = lambda x: s.detectAndCompute(cv2.cvtColor(x, 6), still(n[0], h, w)); (ka, da), (kb, db) = g(a), g(b)
    m = [p for p, q in cv2.BFMatcher().knnMatch(da, db, k=2) if p.distance < .75 * q.distance and np.hypot(*np.subtract(ka[p.queryIdx].pt, kb[p.trainIdx].pt)) < 45]; P = np.float32([ka[p.queryIdx].pt for p in m]); Q = np.float32([kb[p.trainIdx].pt for p in m]); r = np.random.default_rng(1); best = (0, None)
    if n == "s6": keep = (P[:, 1] < 140) | (P[:, 0] < 330); P, Q = P[keep], Q[keep]
    for _ in range(3000):
        i, j = r.integers(0, len(P), 2); d = P[i] - P[j]
        if abs(d[0]) < 80 or abs(d[1]) < 60: continue
        k = (Q[i] - Q[j]) / d; t = Q[i] - P[i] * k; ok = np.abs(P * k + t - Q).max(1) < (3 if n[0] == "p" else 4)
        if ok.sum() > best[0] and abs(k - 1).max() < .05: best = ok.sum(), ok
    ok = best[1]; f = [np.polyfit(P[ok, c], Q[ok, c], 1) for c in (0, 1)]; A = np.float32([[f[0][0], 0, f[0][1]], [0, f[1][0], f[1][1]]]); print(n, np.round(A, 3).tolist(), int(ok.sum()), len(m)) if __name__ == "__main__" else 0
    return np.float32((np.vstack([BASE[n[0]], [0, 0, 1]]) @ np.vstack([A, [0, 0, 1]]))[:2])
@lru_cache(None)
def cell(n): return cv2.warpAffine(raw(n), matrix(n), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
EL = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
def mix(a, b, m): m = m[..., None] if m.ndim == 2 else m; return (a * (1 - m) + b * m).clip(0, 255).astype(np.uint8)
# ---------------------------------------------------------------- "Oops.": the wine was on the table before the napkin fell into it
NAP4 = ((590, 1224), (612, 1208), (640, 1196), (668, 1185), (700, 1178), (728, 1166), (752, 1151), (770, 1151), (800, 1166), (840, 1166), (860, 1176), (884, 1200), (900, 1207), (945, 1211), (981, 1225), (945, 1243), (905, 1257), (872, 1256), (845, 1272), (808, 1298), (770, 1288), (735, 1278), (712, 1272), (690, 1256), (668, 1242), (630, 1234), (600, 1233))
UNDER = ((560, 1230), (600, 1190), (655, 1183), (700, 1184), (750, 1192), (800, 1196), (850, 1204), (890, 1216), (925, 1232), (948, 1252), (944, 1268), (900, 1280), (820, 1310), (700, 1290), (600, 1250))
@lru_cache(None)
def puddle():
    """the spilt wine of drawing 4 without the napkin: (picture, where it is)"""
    a = cell("p4").copy(); z = lambda: np.zeros(a.shape[:2], np.uint8); nap = cv2.dilate(cv2.fillPoly(z(), [np.int32(NAP4)], 1), EL(13)); und = cv2.fillPoly(z(), [np.int32(NICE(UNDER))], 1); f = a.astype(int); wine = np.uint8((f[..., 2] > 70) & (f[..., 2] - f[..., 1] > 55) & (f[..., 1] < 60)); wine[:1168] = 0; wine[1352:] = 0; wine[:, :480] = 0
    q = cv2.dilate(wine, EL(9)) & (1 - nap); e = cv2.dilate(und, EL(5)) & (1 - und) & nap; a[(und & nap) > 0] = (44, 4, 112); a[(e > 0) & (cv2.dilate(q, EL(3)) == 0)] = (30, 8, 50); q = q | (cv2.dilate(und, EL(5)) & nap); u = np.uint8((q | und) > 0); u = cv2.morphologyEx(u, cv2.MORPH_CLOSE, EL(7)); ins = cv2.erode(u, EL(9)); near = cv2.dilate(nap, EL(9)) & ins; dk = near & np.uint8(a[..., 2] < 112); a[cv2.dilate(dk, EL(3)) & near > 0] = (44, 4, 112); c = cv2.findContours(und | q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]; line = np.zeros_like(a); cv2.drawContours(line, c, -1, (255,) * 3, 4, cv2.LINE_AA); l = np.float32(line[..., 0]) / 255 * cv2.dilate(nap, EL(5)); a = mix(a, np.full_like(a, np.uint8((40, 10, 44))), l); q = u; q[1241:1352, 526:674] = 1; return a, q
def NICE(p):
    """a closed line through the points, rounded"""
    p = np.float32(p); n = len(p); o = []
    for i in range(n):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
        for t in np.arange(0, 1, .1): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.float32(o)
def bare(a):
    """where this drawing shows nothing but the blue table"""
    f = a.astype(int); return cv2.morphologyEx(np.uint8((f[..., 0] - f[..., 2] > 24) & (f[..., 0] > 95) & (f[..., 0] < 165) & (abs(f[..., 0] - f[..., 1]) < 42)), cv2.MORPH_OPEN, EL(3))
@lru_cache(None)
def frame(n):
    if n[0] == "s": f = sign(n); return name(f, n if n == "s5" else "s4", 622 if n == "s3" else 0) if n in ("s3", "s4", "s5") else f
    a = cell(n)
    if n[1] in "123": p, q = puddle(); m = q * bare(a); m[1241:1352, 526:674] = 1; a = mix(a, p, cv2.GaussianBlur(np.float32(m), (0, 0), 1.))
    return a
# ---------------------------------------------------------------- he signs
def jacket(a):
    """him: green, skin, white, and the line round it"""
    f = a.astype(int); g = (f[..., 1] > f[..., 0] + 22) & (f[..., 1] > f[..., 2] - 4); k = (f[..., 2] > 175) & (f[..., 1] > 125); m = cv2.morphologyEx(np.uint8(g | k), cv2.MORPH_CLOSE, EL(9)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, EL(9)); return cv2.dilate(m, EL(13))
def blue(a): f = a.astype(int); return (f[..., 0] - f[..., 2] > 26) & (f[..., 0] > 60)
SHEET = (520, 1092, 842, 1160)                                                           # the white of the folder above the line
INK = np.uint8((142, 66, 34))
@lru_cache(None)
def ink(n="s4"):
    """how much of his name is on each pixel, off the drawing itself"""
    f = cell(n).astype(np.float32); m = np.zeros((H, W), np.float32); r = slice(1105, 1168), slice(545, 815 if n == "s4" else 768); m[r] = (((f[..., 0] - f[..., 2]) - 6) / 42).clip(0, 1)[r]; k, L, S, _ = cv2.connectedComponentsWithStats(np.uint8(m > .3)); m *= cv2.dilate(np.uint8(np.isin(L, [q for q in range(1, k) if S[q, 4] > 60])), EL(5)); return cv2.GaussianBlur(m, (0, 0), .5)
@lru_cache(None)
def paper(n):
    """drawings 3, 4 and 5 with a clean sheet (Gemini added a second line, and a first try at the name); his name is laid on by name()"""
    if n not in ("s3", "s4", "s5"): return cell(n)
    a = cell(n).copy(); f = a.astype(int); x0, y0, x1, y1 = {"s3": (570, 1102, 752, 1163), "s4": (545, 1106, 815, 1163), "s5": (545, 1106, 768, 1163)}[n]; w = np.uint8(np.median(a[1140:1150, 556:572].reshape(-1, 3), 0)) if n != "s3" else np.uint8(np.median(a[1140:1150, 640:660].reshape(-1, 3), 0))
    q = np.uint8(np.abs(f - w).max(2) > 9); b = np.zeros_like(q); b[y0:y1, x0:x1] = q[y0:y1, x0:x1]; b = cv2.dilate(b, EL(5)); b[y1:] = 0; b[:1104] = 0
    if n == "s3": b[:, :624] = 0; b[(f[..., 2] - f[..., 0] > 55) & (f[..., 2] > 150)] = 0
    if n == "s5": b[(f[..., 2] - f[..., 0] > 55) & (f[..., 2] > 150)] = 0
    return mix(a, np.full_like(a, w), cv2.GaussianBlur(np.float32(b), (0, 0), .7))
def name(im, n="s4", x=0):
    """his name as far as the pen has come: he sits across the table, so it grows from the right"""
    m = ink(n).copy(); m[:, :max(0, int(x))] = 0; m[:, 752 if x else W:] = 0; return mix(im, np.full_like(im, INK), m)
@lru_cache(None)
def plate():
    """the terrace that stands still; above and below the drawing it goes on"""
    c = [cell("s%d" % i) for i in range(1, 6)]; a = np.median(np.stack(c), 0).astype(np.uint8); a[:470] = cell("s1")[:470]; return a
@lru_cache(None)
def him(n):
    """1 where somebody or his chair is, 0 where the terrace is seen past him, on the right side of the picture"""
    m = jacket(cell(n)); c = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]; cv2.drawContours(m, c, -1, 1, -1); m[:, :880] = 1; m[:700] = 1; m[1250:] = 0; m[980:1118, :958 if n in ("s1", "s2", "s3") else 880] = 1; return m
@lru_cache(None)
def sky():
    a = cell("s1"); o = np.zeros((290, W, 3), np.float32); c = np.median(a[262:290, 40:900].reshape(-1, 3), 0); top = np.float32((92, 38, 46)); u = np.linspace(0, 1, 290)[:, None] ** 1.1; o[:] = (top * (1 - u) + c * u)[:, None]; return o
@lru_cache(None)
def chair(n):
    """what is behind and under him: his chair, empty (off drawing 6), and in 1-3 the hem of the jacket and his lap off drawing 5"""
    z, w = cell("s6"), cell("s3"); c = z.copy(); y, x = np.mgrid[840:1006, 880:W].astype(np.float32); xs = 1056 - (y - 860) * .22; far = x < xs; c[840:1006, 880:] = cv2.remap(z, np.where(far, xs, x), np.where(far, y + (xs - x) * .12, y), cv2.INTER_LINEAR)
    c[1006:1034, 880:1030] = z[1006:1034, 1030:1031]; wall = np.median(w[1050:1080, 1015:1030].reshape(-1, 3), 0); floor = np.median(w[1160:1190, 985:1010].reshape(-1, 3), 0); c[1034:1121, 880:1040] = wall; c[1124:1262, 934:1046] = floor; c[1121:1124, 880:1046] = np.median(w[1121:1124, 985:1010], 1)[:, None]
    seat = np.median(c[900:950, 960:1000].reshape(-1, 3), 0) * .95; cv2.fillPoly(c, [np.int32([(940, 1290), (940, 1243), (1044, 1236), (1048, 1262)])], seat.tolist(), cv2.LINE_AA); cv2.line(c, (940, 1243), (1044, 1236), (24, 20, 40), 5, cv2.LINE_AA); c[1254:] = z[1254:]
    m = np.zeros((H, W), np.float32); m[1034:1262, 1034:] = 1; c = mix(c, z, cv2.GaussianBlur(m, (0, 0), 1)); e = cell("s4"); m[:] = 0; m[1090:1270, 905:952] = 1; c = mix(c, e, m)
    if n != "s4": v = cell("s5"); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(925, 1134), (960, 1141), (1000, 1130), (1020, 1122), (1020, 1160), (1008, 1200), (1000, 1236), (985, 1256), (925, 1270)])], 1); c = mix(c, v, cv2.GaussianBlur(np.float32(m), (0, 0), 1))
    return c
def sign(n):
    """one drawing of the six in a whole film picture: the string of lamps, the railing and the cloth are one and the same in all"""
    a = paper(n); z = paper("s1"); a = a.copy()
    if n in ("s1", "s2", "s3", "s4"):                                                    # his chair is there from the start (off drawing 6)
        m = np.float32(1 - him(n)); m[:, :905] = 0; m[:1086, :] *= 1; m[:840] = 0; m[1086:, :920] = 0; m[1240:, 920:] = 1; a = mix(a, chair(n), cv2.GaussianBlur(m, (0, 0), .8))
    up = np.zeros((H, W), np.float32); up[:462] = 1
    if n == "s4": up[:462] *= 1 - cv2.dilate(np.uint8(np.abs(a[:462].astype(int) - z[:462]).max(2) > 60) * np.uint8((np.arange(W) > 380) & (np.arange(W) < 760))[None] * np.uint8(np.arange(462) > 400)[:, None], EL(9))
    a = mix(a, z, up); s = sky(); u = np.clip((np.arange(290) - 254) / 34., 0, 1)[:, None, None]; a[:290] = (s * (1 - u) + a[:290] * u).astype(np.uint8)
    y, x = np.mgrid[0:400, 0:W].astype(np.float32); b = cell("s1"); L = ((826, 277), (1018, 252))
    cv2.polylines(a, [np.int32([(700 + t * 380, 266 - 40 * t) for t in np.linspace(0, 1, 30)])], False, (50, 62, 88), 5, cv2.LINE_AA)
    for X, Y in L: g = np.exp(-((x - X) ** 2 + (y - Y) ** 2) / 2 / 46 ** 2) * .30; a[:400] = mix(a[:400], np.full_like(a[:400], np.uint8((96, 170, 235))), g * (np.hypot(x - X, y - Y) > 20)); o = np.clip(25 - np.hypot(x - X, y - Y), 0, 1); q = cv2.warpAffine(b, np.float32([[1, 0, X - L[0][0]], [0, 1, Y - L[0][1]]]), (W, H))[:400]; a[:400] = mix(a[:400], q, o)
    im = a; r = slice(1326 - 4, 1326); e = cv2.bilateralFilter(im[1324:1326].mean(0, keepdims=True).astype(np.uint8), 9, 14, 9); im[1326:] = e; return im
# ---------------------------------------------------------------- 29 Dec, 06:41: eight more of each, between the first and the last (x "Oops.", v the signing)
MORE = {"x": ("oops2_sheet", (19, 663, 1306, 1949), (20, 663), 608, 606, "p"), "v": ("sign2_sheet", (17, 661, 1305, 1949), (19, 663), 610, 610, "s")}
REG2 = {}
@lru_cache(None)
def more(n):
    """a new square drawing on the film picture it was asked from; what its frame cut off (the hair, the sky, the folder, the cloth) comes from the old drawing nearest to it"""
    f, X, Y, w, h, o = MORE[n[0]]; i = int(n[1]) - 1; x, y = X[i % 4], Y[i // 4]; b = cv2.resize(cv2.imread(G + f + ".jpg")[y:y + h, x:x + w], (1080, round(h * 1080 / w)), interpolation=cv2.INTER_CUBIC); b = b[:1080] if len(b) >= 1080 else cv2.copyMakeBorder(b, 0, 1080 - len(b), 0, 0, cv2.BORDER_REPLICATE); t = frame(o + "1")[300:1380]; m = np.zeros((1080, 1080), np.uint8)
    if o == "p": m[830:1010, 60:330] = 255; m[0:60, 250:480] = 255; m[1020:1070] = 255
    else: m[0:90] = 255; m[930:1070, 0:480] = 255; m[1000:1070] = 255
    g = lambda z: cv2.GaussianBlur(cv2.cvtColor(z, 6), (0, 0), 2.5).astype(np.float32); s = lambda z: cv2.resize(z, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); A = np.float32([[1, 0, 0], [0, 1, 0]]); c, A = cv2.findTransformECC(s(g(t)), s(g(b)), A, cv2.MOTION_AFFINE, (3, 150, 1e-6), s(m), 5); A[:, 2] *= 2; REG2[n] = round(c, 3), np.round(A, 3).tolist()
    a = cv2.warpAffine(b, A, (1080, 1080), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    if o == "p": near = min("123456", key=lambda q: np.abs(frame("p" + q)[318:350].astype(int) - a[18:50]).mean()); y1 = 1322
    else: near = "6" if n in ("v7", "v8") else "1"; y1 = 1362
    z = frame(o + near).astype(np.float32); u = np.zeros((H, 1, 1), np.float32); u[312:y1, 0, 0] = 1; u = cv2.GaussianBlur(u[:, 0], (1, 13), 0)[:, None] if o == "s" else cv2.GaussianBlur(u[:, 0], (1, 5), 0)[:, None]; u = u.reshape(H, 1, 1); c = z.copy(); c[300:1380] = a; REG2[n] += (near,); return (z * (1 - u) + c * u).clip(0, 255).astype(np.uint8)
_f = frame
@lru_cache(None)
def frame(n): return more(n) if n[0] in MORE else _f(n)
# ---------------------------------------------------------------- 29 Dec, 09:30: the set stands
import steady_v1 as ST
SETS = {"p": ((40, 1180, 560, 1700), (0, 420, 1080, 560), (560, 1240, 1080, 1600)), "s": ((0, 300, 1080, 520), (0, 500, 1080, 640), (0, 1180, 760, 1420), (430, 760, 640, 1000))}; _loose = frame; LOG = {}
@lru_cache(None)
def frame(n):
    a = _loose(n); k = {"x": "p", "v": "s"}.get(n[0], n[0])
    if n in ("p1", "s1"): return a
    A, q = ST.lay(_loose(k + "1"), a, SETS[k]); A = A.copy()
    if k == "s": u = ST.fit(ST.points(_loose("s1"), a, ((0, 200, 1080, 480),), step=20, good=.9), 0); A[0] = (u[0], 0, u[1])       # across: the string of lights alone, nobody stands there
    f = ST.warp(a, A)
    if k == "s":                                                                       # what is left, read off the string of lights and the plate only
        P = ST.points(_loose("s1"), f, ((0, 200, 1080, 480), (240, 1180, 480, 1320)), step=20, good=.9); m = np.median(P[:, 2:4] - P[:, :2], 0) if len(P) > 12 else np.zeros(2); A = A.copy(); A[0, 2] += A[0, 0] * m[0]; A[1, 2] += A[1, 1] * m[1]; f = ST.warp(a, A)
    LOG[n] = np.round(A, 3).tolist(), q; return f
# ---------------------------------------------------------------- 29 Dec, 15:58: the signing still swayed: the lights stood, the table did not
_tied = frame; FOOT = {}
@lru_cache(None)
def frame(n):
    """the signing drawings: the lights at the top stay where they lie, the table is brought onto s1's table (a shift that grows from the lights down to the plate)"""
    a = _tied(n)
    if n[0] not in "sv" or n == "s1": return a
    r = _tied("s1"); med = lambda b, S=72, R=26, st=10, v=.86: (lambda P: (np.median(P[:, 2:4] - P[:, :2], 0), len(P)) if len(P) > 6 else (np.zeros(2), len(P)))(ST.points(r, a, b, S, R, st, v))
    foot = med(((230, 1170, 490, 1330),) + (((520, 1160, 760, 1290),) if n not in ("v6", "v7", "v8") else ())); rail = med(((930, 470, 1080, 780), (0, 470, 70, 780), (400, 640, 600, 860)), 40, 14, 6, .9); rim = med(((130, 1240, 460, 1420),), 60, 20, 10, .9); FOOT[n] = [(np.round(q[0], 1).tolist(), q[1]) for q in (rail, foot, rim)]
    y = np.arange(H, dtype=np.float32); f = [np.interp(y, (420, 540, 740, 1160, 1260, 1330), (0, rail[0][c], rail[0][c], foot[0][c], foot[0][c], rim[0][c] if c else foot[0][c])).astype(np.float32)[:, None] for c in (0, 1)]; X, Y = np.meshgrid(np.arange(W, dtype=np.float32), y); return cv2.remap(a, X + f[0], Y + f[1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
if __name__ == "__main__":
    r = [cv2.resize(frame(k + str(i))[200:1500], (320, 385), interpolation=3) for k in "xv" for i in range(1, 9)]; print(REG2); cv2.imwrite("/tmp/cv/fc.jpg", np.vstack([np.hstack(r[:8]), np.hstack(r[8:])]))
