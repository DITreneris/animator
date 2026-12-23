"""E02 Risen: Don leans in to the microphone, from key 29-2 (upright) to key 29-3 (leaning), in code: his upper body is cut from
both keys, bent along one set of landmarks (a thin-plate spline) and laid over the empty chair; the halo stays on its stick.
frame(p): p 0 upright .. 1 leaning, 1080x1920 without the show dressing.      python3 e02_lean_v1.py -> /tmp/e2/lean.png"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); _a = sys.argv; sys.argv = [_a[0], "/tmp/e2/sk"]
import e02_sketches_v2 as E
sys.argv = _a
import cv2, numpy as np
f = 1.677; P = lambda q, ox=0: np.float32([((x - ox) * f, y * f + 450) for x, y in q])
#        head: top, left, right, chin, centre | headset ear | collar | shoulders L R | elbow R | wrist R, hand R | elbow L, hand L | hem L R | waist
A = P([(520, 88), (450, 157), (590, 157), (520, 222), (520, 155), (580, 172), (518, 232), (478, 240), (568, 242), (602, 300), (560, 330), (546, 356), (432, 296), (390, 328), (442, 352), (540, 368), (492, 362)])
B = P([(1018, 93), (946, 168), (1092, 168), (1020, 243), (1019, 168), (1084, 180), (1072, 246), (1030, 262), (1122, 222), (1216, 270), (1208, 335), (1196, 356), (1036, 305), (1030, 328), (1110, 362), (1190, 335), (1140, 362)], 644)
HA = P([(500, 58), (545, 58), (548, 88), (600, 120), (604, 200), (580, 228), (612, 262), (622, 318), (574, 372), (470, 372), (430, 358), (372, 352), (364, 318), (420, 280), (470, 226), (440, 190), (440, 130), (480, 88)])
HB = P([(1000, 62), (1036, 62), (1040, 90), (1100, 130), (1108, 208), (1150, 214), (1224, 262), (1236, 366), (1190, 372), (1106, 372), (1060, 352), (1010, 350), (1004, 316), (1026, 290), (1016, 250), (950, 226), (936, 168), (960, 108)], 644)


def cut(im, other, hull):
    r = np.zeros((1920, 1080), np.uint8); cv2.fillPoly(r, [np.int32(hull)], 1); d = (cv2.absdiff(im, other).max(2) > 26) & (r > 0)
    g = np.where(r > 0, 3, 0).astype(np.uint8); g[(r > 0) & ~cv2.dilate(d.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)] = 2
    g[cv2.erode(cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)), np.ones((25, 25), np.uint8)) > 0] = 1
    y0, y1, x0, x1 = 500, 1130, 380, 1080; q = g[y0:y1, x0:x1].copy(); cv2.grabCut(im[y0:y1, x0:x1].copy(), q, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    m = np.zeros((1920, 1080), np.uint8); m[y0:y1, x0:x1] = ((q == 1) | (q == 3)) * 255; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.where(l == 1 + np.argmax(st[1:, 4]), 255, 0).astype(np.uint8)
    h = cv2.bitwise_not(m); cv2.floodFill(h, None, (0, 0), 0); m |= h; return m


K2, K3 = E.K[2][..., :3], E.K[3][..., :3]
MA, MB = cut(K2, K3, HA), cut(K3, K2, HB); MA[:819] = np.minimum(MA[:819], 0) | E.HD.mask(*E.HD.UP)[:819]; MA[819:] = np.maximum(MA[819:], cut(K2, K3, HA)[819:])
MA = np.maximum(MA, E.curl(E.K[2], 846, 545, 54, 56)); MB[:606, 560:690] = 0; MB = np.maximum(MB, E.curl(E.K[3], 588, 545, 58, 78))      # the curl is a line: the city does not travel inside it


# ---- the head: a hard shape. It is turned and slid, never bent
def _fit3():
    g = K3.astype(int); s = ((g[..., 2] > 215) & (g[..., 2] - g[..., 0] > 60) & (g[..., 1] > 140)).astype(np.uint8); s[:595] = 0; s[875:] = 0; s[:, :500] = 0; s[:, 770:] = 0
    s = cv2.morphologyEx(s, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); c = max(cv2.findContours(s, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[:, 0].astype(np.float32)
    best = None; rng = np.random.default_rng(2)                          # the ear cup, boom and neck bite into the skin: fit to the outermost arc, robustly
    for _ in range(400):
        q = c[rng.choice(len(c), 7, replace=False)]; e = cv2.fitEllipseDirect(q); (x, y), (w, h), an = e
        if not (225 < w < 262 and 240 < h < 285): continue
        t = np.radians(an); d = (c - (x, y)) @ np.float32([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]); n = (abs(np.hypot(d[:, 0] / (w / 2), d[:, 1] / (h / 2)) - 1) < .012).sum()
        if best is None or n > best[0]: best = (n, e)
    return best[1]


E3 = _fit3(); print("29-3 head", E3)


def ell3(grow, a0=0, a1=360):
    (x, y), (w, h), an = E3; t = np.radians(np.linspace(a0, a1, 240)); u, v = (w / 2 + grow) * np.cos(t), (h / 2 + grow) * np.sin(t); q = np.radians(an); return np.stack([x + u * np.cos(q) - v * np.sin(q), y + u * np.sin(q) + v * np.cos(q)], 1)


def _heads():
    m2 = E.HD.mask(*E.HD.UP, chin=False); m2 = np.maximum(m2, E.curl(E.K[2], 846, 545, 54, 56)); k3 = K3.copy(); L = E.HD.LW
    big = np.zeros((H4 := 1920 * 2, 1080 * 2), np.uint8); P3 = ell3(L / 2); keep = [p for p in P3 if not (p[0] > E3[0][0] + 70 and p[1] > 690)]                      # not over the cup and the boom
    k = [i for i, p in enumerate(P3) if p[0] > E3[0][0] + 70 and p[1] > 690]; q = np.roll(P3, -(k[-1] + 1), 0)[:len(P3) - len(k)] if k else P3
    cv2.polylines(big, [np.int32(np.round(q * 2 * 16))], False, 255, int(round(L * 2)), cv2.LINE_AA, 4); a = cv2.resize(big, (1080, 1920), interpolation=cv2.INTER_AREA)[..., None] / 255.; k3 = (k3 * (1 - a) + np.float32(E.HD.INK) * a).astype(np.uint8)
    m3 = np.zeros((1920, 1080), np.uint8); cv2.fillPoly(m3, [np.int32(np.round(ell3(L + .4) * 16))], 255, cv2.LINE_AA, 4)
    side = MB.copy(); side[:, :int(E3[0][0] + 60)] = 0; side[:640] = 0; side[812:] = 0; left = MB.copy(); left[:, int(E3[0][0] - 90):] = 0; left[:690] = 0; left[790:] = 0
    m3 = np.maximum(np.maximum(m3, np.maximum(side, left)), E.curl(E.K[3], 588, 545, 58, 78)); return m2, k3, m3


HM2, K3H, HM3 = _heads(); C2, C3 = np.float32(E.HD.UP[:2]), np.float32(E3[0])


def _room():
    a, b = (cv2.dilate(m, np.ones((13, 13), np.uint8)) > 0 for m in (MA, MB)); o = K2.copy(); o[a] = K3[a]; both = (a & b).astype(np.uint8)
    return cv2.inpaint(o, both, 5, cv2.INPAINT_TELEA)


ROOM = _room()


def tps(src, dst):
    """an inverse map: for every pixel of the bent picture, where it comes from"""
    n = len(dst); U = lambda r2: r2 * np.log(r2 + 1e-6); d2 = ((dst[:, None] - dst[None]) ** 2).sum(2); L = np.zeros((n + 3, n + 3)); L[:n, :n] = U(d2) + np.eye(n) * 40
    L[:n, n] = 1; L[:n, n + 1:] = dst; L[n:, :n] = L[:n, n:].T; w = np.linalg.solve(L, np.vstack([src, np.zeros((3, 2))])); s = 8
    yy, xx = np.mgrid[0:1920:s, 0:1080:s].astype(np.float32); q = np.stack([xx.ravel(), yy.ravel()], 1); K = U(((q[:, None] - dst[None]) ** 2).sum(2)); r = K @ w[:n] + w[n] + q @ w[n + 1:]
    return cv2.resize(r.reshape(1920 // s, 1080 // s, 2).astype(np.float32), (1080, 1920), interpolation=cv2.INTER_LINEAR)


def frame(p):
    if p <= 0: return E.calm
    if p >= 1: return None
    im, m, src = (K2, MA, A) if p < .5 else (K3, MB, B); arc = np.zeros_like(A); arc[:7, 1] = 26 * np.sin(np.pi * p)               # the head dips on its way
    dst = A * (1 - p) + B * p + arc; mp = tps(src, dst); mp = mp - 3.5 * 0
    w = cv2.remap(im, mp, None, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = cv2.GaussianBlur(cv2.remap(m, mp, None, cv2.INTER_LINEAR), (3, 3), 0)
    # the body, then the head over it: 29-2's head for the first half, 29-3's after it
    a[:int((C2 * (1 - p) + C3 * p)[1]) + 84] = 0; c = C2 * (1 - p) + C3 * p + (0, 14 * np.sin(np.pi * p)); hi, hm, c0, z, tn = (K2, HM2, C2, 1 + .12 * p, 9 * p) if p < .5 else (K3H, HM3, C3, 1 - .10 * (1 - p), -8 * (1 - p))
    M = cv2.getRotationMatrix2D((float(c0[0]), float(c0[1])), tn, z); M[:, 2] += c - c0; hp = cv2.warpAffine(hi, M, (1080, 1920), flags=cv2.INTER_CUBIC); ha = cv2.warpAffine(hm, M, (1080, 1920), flags=cv2.INTER_LINEAR)
    o = E.halo(ROOM, np.maximum(a, ha)); k = a[..., None] / 255.; o = o * (1 - k) + w * k; k = ha[..., None] / 255.; return (o * (1 - k) + hp * k).astype(np.uint8)


if __name__ == "__main__":
    fr = [E.calm] + [frame(p) for p in (.15, .35, .55, .75, .92)] + [E.halo(E.K[3], E.squeal)]
    cv2.imwrite("/tmp/e2/lean.png", np.hstack([cv2.resize(x[430:1430], (540, 500), interpolation=cv2.INTER_AREA) for x in fr[:4]] ))
    cv2.imwrite("/tmp/e2/lean2.png", np.hstack([cv2.resize(x[430:1430], (540, 500), interpolation=cv2.INTER_AREA) for x in fr[4:] + [ROOM]]))
    a = cv2.imread("/tmp/e2/lean.png"); b = cv2.imread("/tmp/e2/lean2.png"); cv2.imwrite("/tmp/e2/lean.png", np.vstack([a, b]))
