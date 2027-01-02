"""E06: Flora's scissors really cut. One blade of the drawn scissors turns about the screw:
a little wider, shut exactly on the CHIK, open again with a small overshoot. 0 generations.
Each shot keeps its own geometry (pivot, the moving blade's tip, the other blade's tip);
the snip times are global, so a snip at a cut is seen across both shots."""
import numpy as np, cv2

FPS = 30
SNIPS = [6.50, 9.80, 13.80, 18.60, 18.78]   # k01 (0.00) and k09 (16.90, 17.10) wait for his pick
# frames from the CHIK: share of the closing angle (negative = wider than drawn)
CURVE = {-3: -0.22, -2: -0.30, -1: 0.55, 0: 1.0, 1: 1.0, 2: 0.78, 3: 0.42, 4: 0.12, 5: -0.07, 6: 0.0}

# shot: pivot, tip of the blade that moves, tip of the blade that stays, base half-width, screw radius
GEO = {   # P screw, R reach, rs screw radius, am/af rough angle of the moving / staying blade, w blade half-width
    # 1: dict(P=(588, 1038), R=330, rs=14, am=-53, af=-38, w=14, curve='open'),            # close-up: shut on frame 0, then opens wide
    5: dict(donor=6, pad=7, tm=(590, 1053), P=(536, 1134), R=95, rs=6, am=-57, af=-90, w=10, range=(-140, -40), grain=(0, 1)),
    6: dict(P=(538.5, 1135), R=95, rs=6, am=-59, af=-91, w=5, range=(-140, -40), grain=(0, 1)),   # hair edge runs straight down
    8: dict(donor=6, pad=7, P=(529, 1154), R=95, rs=6, am=-61, af=-92, w=5, tm=(567, 1085), tf=(531, 1070), range=(-140, -40), grain=(0, 1)),
    # 9: dict(donor=10, rot=-33, P=(456, 1735), R=120, rs=6, am=154, af=-162, w=6),   # k10's clean pair, turned to this pose
    10: dict(P=(425, 1627), R=110, rs=7, am=-172, af=-130, w=6, grain=(0, 1)),
}


def _wedge(P, T, w, grow=0):
    P, T = np.float32(P), np.float32(T)
    d = (T - P) / np.linalg.norm(T - P); n = np.float32([-d[1], d[0]])
    a = P - d * (w * 0.6) + n * (w + grow); b = P - d * (w * 0.6) - n * (w + grow)
    c = T + d * (2 + 1.6 * grow) - n * (1.5 + grow); e = T + d * (2 + 1.6 * grow) + n * (1.5 + grow)
    return np.int32([a, b, c, e])


_C = {}


def _metal(src, P, R, rs, lo, hi):
    lab = cv2.cvtColor(src, cv2.COLOR_BGR2LAB).astype(np.float32)
    L, A, B = lab[..., 0], lab[..., 1] - 128, lab[..., 2] - 128
    h, w = L.shape; yy, xx = np.mgrid[0:h, 0:w]
    r = np.hypot(xx - P[0], yy - P[1]); th = np.degrees(np.arctan2(yy - P[1], xx - P[0]))
    m = (L > 140) & (np.abs(A) < 9) & (B < 9) & (r < R) & (r > rs * 1.6) & (th > lo) & (th < hi)
    return m, th, r, L


def _axis(m, th, r, P, ang):
    sel = m & (np.abs((th - ang + 180) % 360 - 180) < 9)
    ys, xs = np.nonzero(sel); i = np.argmax(np.hypot(xs - P[0], ys - P[1]))
    return (float(xs[i]), float(ys[i]))


def _strip(m, L, P, T, w, h, wd, Bc=None):
    P, T = np.float32(P), np.float32(T); L_ = np.linalg.norm(T - P); d = (T - P) / L_; n = np.float32([-d[1], d[0]])
    yy, xx = np.mgrid[0:h, 0:wd]
    pr = (xx - P[0]) * d[0] + (yy - P[1]) * d[1]; pe = np.abs((xx - P[0]) * n[0] + (yy - P[1]) * n[1])
    S = (pr > -2) & (pr < L_ + 7) & (pe < w + 3)
    met = ((m | ((L > 150) & (Bc < 8) & (pe < w * 0.6))) & S).astype(np.uint8)
    met = cv2.morphologyEx(met, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) & S.astype(np.uint8)
    cs, _ = cv2.findContours(met, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(met, cs, -1, 1, -1)                         # no holes inside the blade
    near = cv2.dilate(met, np.ones((5, 5), np.uint8)).astype(bool) & S
    return met


def _prep(k, src):
    g = GEO[k]; P, w, rs = g['P'], g['w'], g['rs']
    h, wd = src.shape[:2]
    m, th, r, Lc = _metal(src, P, g['R'], rs, *g.get('range', (-180, 180)))
    Bc = cv2.cvtColor(src, cv2.COLOR_BGR2LAB)[..., 2].astype(np.float32) - 128
    Tm = g.get('tm') or _axis(m, th, r, P, g['am']); Tf = g.get('tf') or _axis(m, th, r, P, g['af'])
    g['Tm'], g['Tf'] = Tm, Tf
    M = _strip(m, Lc, P, Tm, w, h, wd, Bc)
    FX = _strip(m, Lc, P, Tf, w, h, wd, Bc)
    yy, xx = np.mgrid[0:h, 0:wd]
    def pe(T):
        d = np.float32(T) - np.float32(P); d /= np.linalg.norm(d)
        return np.abs((xx - P[0]) * -d[1] + (yy - P[1]) * d[0])
    near_m = pe(Tm) < pe(Tf)
    M &= near_m.astype(np.uint8); FX &= (~near_m).astype(np.uint8)   # each metal pixel to its own blade
    cv2.circle(M, tuple(map(int, P)), rs + 1, 0, -1)             # the screw stays where it is
    ol = g.get('ol', 2)                                          # our own clean outline round the metal
    body = cv2.dilate(M, np.ones((2 * ol + 1,) * 2, np.uint8))
    spr = src.copy(); spr[(body > 0) & (M == 0)] = (38, 32, 34)
    alpha = cv2.GaussianBlur(body.astype(np.float32), (3, 3), 0)
    fb = cv2.dilate(FX, np.ones((2 * ol + 1,) * 2, np.uint8)); cv2.circle(fb, tuple(map(int, P)), rs + 1, 0, -1)
    fspr = src.copy(); fspr[(fb > 0) & (FX == 0)] = (38, 32, 34)
    falpha = cv2.GaussianBlur(fb.astype(np.float32), (3, 3), 0)
    base = M | (FX if 'donor' in g else 0)
    if 'donor' in g:                                             # the donor's pair at this screw marks where blades are too
        d = _C[g['donor']]; Pd = GEO[g['donor']]['P']
        Tt = cv2.getRotationMatrix2D(tuple(map(float, Pd)), -g.get('rot', 0), g.get('sc', 1.0)); Tt[0, 2] += P[0] - Pd[0]; Tt[1, 2] += P[1] - Pd[1]
        base |= (cv2.warpAffine(d['body2'], Tt, (wd, h)) > 0).astype(np.uint8)
        if 'tm' in g: cv2.fillPoly(base, [_wedge(P, g['tm'], w, 1)], 1)
    hole = cv2.dilate(base, np.ones((g.get("pad", 9),) * 2, np.uint8))
    if 'donor' not in g:
        hole &= 1 - cv2.dilate(FX, np.ones((2 * g.get('ol', 2) + 1,) * 2, np.uint8))   # never paint over the blade that stays
    cv2.circle(hole, tuple(map(int, P)), int(rs * 1.8), 0, -1)
    d = (np.float32(Tm) - np.float32(P)); d /= np.linalg.norm(d)
    hy, hx = np.nonzero(hole)
    n = np.float32(g['grain']) / np.linalg.norm(g['grain']) if 'grain' in g else np.float32([-d[1], d[0]])
    mx = np.arange(wd, dtype=np.float32)[None].repeat(h, 0); my = np.arange(h, dtype=np.float32)[:, None].repeat(wd, 1)
    A = (mx.copy(), my.copy()); B = (mx.copy(), my.copy()); wt = np.zeros((h, wd), np.float32)
    bad = cv2.dilate(fb, np.ones((5, 5), np.uint8)) if 'donor' not in g else np.zeros_like(fb)
    for i in range(len(hx)):                       # across the blade: blend the two sides it covers
        e = []
        for sg in (1, -1):
            for st in range(1, 120):
                qx, qy = hx[i] + n[0] * st * sg, hy[i] + n[1] * st * sg
                if not hole[int(round(qy)), int(round(qx))]:
                    sx, sy = qx + n[0] * sg * 3, qy + n[1] * sg * 3
                    ok = 0 <= int(sy) < h and 0 <= int(sx) < wd and not bad[int(round(sy)), int(round(sx))]
                    e.append((sx, sy, st if ok else 1e6)); break
        if len(e) == 2 and min(e[0][2], e[1][2]) < 1e6:
            A[0][hy[i], hx[i]], A[1][hy[i], hx[i]] = e[0][0], e[0][1]
            B[0][hy[i], hx[i]], B[1][hy[i], hx[i]] = e[1][0], e[1][1]
            wt[hy[i], hx[i]] = e[1][2] / (e[0][2] + e[1][2])
    ang = np.degrees(np.arctan2(Tf[1] - P[1], Tf[0] - P[0]) - np.arctan2(Tm[1] - P[1], Tm[0] - P[0]))
    ang = (ang + 180) % 360 - 180
    screw = np.zeros((h, wd), np.float32); cv2.circle(screw, tuple(map(int, P)), rs + 1, 1, -1)
    screw = cv2.GaussianBlur(screw, (3, 3), 0)
    wt = cv2.GaussianBlur(wt, (5, 5), 0)
    _C[k] = dict(A=A, B=B, wt=wt[..., None], src=src.copy(), spr=spr, alpha=alpha, fspr=fspr, falpha=falpha, body2=(body | fb), hole=hole, ang=ang, screw=screw)
    return _C[k]


OPEN = {0: 1.0, 1: 1.0, 2: 0.2, 3: -1.2, 4: -2.0, 5: -2.2, 6: -1.8, 7: -1.2, 8: -0.6, 9: -0.2, 10: 0.0}   # k01: wider than drawn, then back


def share(t, k=None):
    if k in GEO and GEO[k].get('curve') == 'open':
        f = int(round(t * FPS))
        return OPEN.get(f, 0.0)
    fs = [int(round((t - s) * FPS)) for s in SNIPS]
    fs = [f for f in fs if f in CURVE]
    return CURVE[min(fs, key=abs)] if fs else 0.0


def apply(img, k, t, src=None):
    if k not in GEO:
        return img
    v = share(t, k)
    if v == 0.0:
        return img
    c = _C.get(k) or _prep(k, src if src is not None else img)
    g = GEO[k]; P = tuple(map(float, g['P']))
    o = cv2.remap(img, *c['A'], cv2.INTER_LINEAR) * c['wt'] + cv2.remap(img, *c['B'], cv2.INTER_LINEAR) * (1 - c['wt'])
    diff = (np.abs(img.astype(np.int16) - c['src'].astype(np.int16)).max(2) >= 30).astype(np.uint8)
    diff = cv2.dilate(cv2.morphologyEx(diff, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), np.ones((7, 7), np.uint8))
    same = diff == 0                                             # something in front (the mic, a falling piece) stays
    hm = ((c['hole'] > 0) & same)[..., None]
    o = np.where(hm, o, img).astype(np.float32)
    if 'donor' in g:                                             # blurry small blades: the clean k06 pair, moved to this screw
        dk = g['donor']; d = _C[dk]; Pd = tuple(map(float, GEO[dk]['P'])); dx, dy = P[0] - Pd[0], P[1] - Pd[1]
        Tm_ = cv2.getRotationMatrix2D(Pd, -g.get('rot', 0), g.get('sc', 1.0)); Tm_[0, 2] += dx; Tm_[1, 2] += dy
        fs = cv2.warpAffine(d['fspr'], Tm_, (img.shape[1], img.shape[0])); fa = cv2.warpAffine(d['falpha'], Tm_, (img.shape[1], img.shape[0]))[..., None]
        o = fs * fa + o * (1 - fa)
        R = cv2.getRotationMatrix2D(Pd, -d['ang'] * v - g.get('rot', 0), g.get('sc', 1.0)); R[0, 2] += dx; R[1, 2] += dy
        blade = cv2.warpAffine(d['spr'], R, (img.shape[1], img.shape[0])); al = cv2.warpAffine(d['alpha'], R, (img.shape[1], img.shape[0]))[..., None]
        o = blade * al + o * (1 - al)
        return o.astype(np.uint8)
    R = cv2.getRotationMatrix2D(P, -c['ang'] * v, 1.0)       # cv2 turns counter-clockwise for positive angles (y down)
    blade = cv2.warpAffine(c['spr'], R, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR)
    al = cv2.warpAffine(c['alpha'], R, (img.shape[1], img.shape[0]))[..., None]
    o = (blade * al + o * (1 - al))
    sc = c['screw'][..., None]
    o = c['src'] * sc + o * (1 - sc)
    return o.astype(np.uint8)


REF = {6: 10.5, 10: 18.6, 5: 7.6, 8: 14.6}          # a frame of each shot with the blades open and nothing in front


def setup(raw):
    """raw(k, t) -> the shot's drawing before arms, lips and crop. Donors first."""
    for k in (6, 10, 5, 8):
        if k in GEO and k not in _C:
            _prep(k, raw(k, REF[k]))
