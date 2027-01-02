import cv2, numpy as np
D = '/home/claude/e06g/'
P = cv2.imread(D + 'e06_shop_empty_v1.png')
def rd(f): return cv2.imread(D + f + '.png')
def diffmask(k, thr=40):
    return (np.abs(k.astype(int) - P.astype(int)).max(2) > thr).astype(np.uint8)
def comp_box(k, box, thr=40, close=5, minA=300):
    d = diffmask(k, thr); x0, y0, x1, y1 = box
    m = np.zeros_like(d); m[y0:y1, x0:x1] = d[y0:y1, x0:x1]
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2: return m
    k_ = 1 + np.argmax(st[1:, 4]); return (l == k_).astype(np.uint8)
def sprite(k, m):
    ys, xs = np.nonzero(m); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    s = np.dstack([k[y0:y1, x0:x1], (m[y0:y1, x0:x1] * 255).astype(np.uint8)])
    return s, ((x0 + x1) / 2, (y0 + y1) / 2)
def remove(k, m, grow=3):
    o = k.copy(); g = cv2.dilate(m, np.ones((grow, grow), np.uint8)).astype(bool); o[g] = P[g]; return o
def remove_inpaint(k, m, grow=7):
    g = cv2.dilate(m, np.ones((grow, grow), np.uint8))
    return cv2.inpaint(k, g, 7, cv2.INPAINT_TELEA)
def solid(m):
    h, w = m.shape; f = np.zeros((h + 2, w + 2), np.uint8); t = (m * 255).astype(np.uint8)
    cv2.floodFill(t, f, (0, 0), 128); return ((t != 128)).astype(np.uint8)
def put(dst, s, c, ang=0.0, sx=1.0, sy=1.0):
    h, w = s.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, 1.0)
    M[0] *= sx; M[1] *= sy
    M[0, 2] += c[0] - w / 2 * sx; M[1, 2] += c[1] - h / 2 * sy
    H, W = dst.shape[:2]
    rgb = cv2.warpAffine(np.ascontiguousarray(s[..., :3]), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    al = cv2.warpAffine(np.ascontiguousarray(s[..., 3]), M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    a = cv2.GaussianBlur(al.astype(np.float32) / 255, (3, 3), 0)[..., None]
    return (rgb * a + dst * (1 - a)).astype(np.uint8)
def ease(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def fall(u, dur):  # 0..1 with gravity
    x = min(max(u / dur, 0.0), 1.0); return x * x

# ---------- k08: heavy rip, sleeve hangs, then drops; wave pose to pose ----------
K8 = rd('e06_k08_sleeve_v7')      # 2 Jan (his Gemini key): Flora's hand off the rose, on the counter; v7: her scissors in front of her chest, off Don's head (cold test 2/3)
SLV_M = comp_box(K8, (30, 1720, 235, 1850))
SLV, SLV_C = sprite(K8, SLV_M)
ARM_M = comp_box(K8, (120, 905, 330, 1215)); ARM_M[:, 300:] = 0
K8_BASE = remove_inpaint(K8, SLV_M, 9)
BUNCH, BUNCH_C = sprite(rd('e06_k08_bunch_v1'), (cv2.imread(D + 'e06_k08_bunch_mask.png', 0) > 127).astype(np.uint8))   # 2 Jan: the cut sleeve bunched on his arm (his Gemini key)
ELBOW = (232, 1065)
_K8NS = {}
def k8_noshadow():
    # floor before the sleeve lands: no sleeve, no sleeve shadow, floor line whole
    if 'b' not in _K8NS:
        g0 = cv2.dilate(SLV_M, np.ones((9, 9), np.uint8))
        f0 = remove_rows(K8, g0, np.zeros(g0.shape, bool), 3)
        box = np.zeros(g0.shape, bool); box[1715:1875, 20:200] = True
        dd = f0.astype(int).sum(2) - K8.astype(int).sum(2)
        sh = box & (dd > 15) & (K8.astype(int).sum(2) > 260)
        sh = cv2.dilate(sh.astype(np.uint8), np.ones((5, 5), np.uint8))
        b = remove_rows(K8, (g0 | sh).astype(np.uint8), np.zeros(g0.shape, bool), 5)
        b[:, 205:] = K8_BASE[:, 205:]          # keep Don's own shoe shadow
        _K8NS['b'] = b
    return _K8NS['b']
def k08(t):
    u = t - 13.8; o = (k8_noshadow() if u < 0.65 else K8_BASE).copy()
    # wave: forearm swings about the elbow, pose -> pose (holds between)
    keys = [(0.0, 0), (1.05, 0), (1.2, -14), (1.6, -14), (1.75, 2), (2.1, 2), (2.25, -14)]
    ang = keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if a <= u <= b: ang = va + (vb - va) * ease((u - a) / (b - a)); break
        if u > b: ang = vb
    if abs(ang) > 0.1:
        cut = ELBOW[1] + 25
        hole = ARM_M.copy(); hole[cut - 3:, :] = 0
        fore = ARM_M.copy(); fore[cut + 4:, :] = 0
        o2 = remove(o, hole, 5)
        s, c = sprite(K8, fore)
        M = cv2.getRotationMatrix2D(ELBOW, ang, 1.0)
        nc = M @ np.array([c[0], c[1], 1.0])
        o = put(o2, s, nc, ang)
    # sleeve
    # 1 Jan (cold viewers read the sleeve as rags already on the floor): it hangs longer, falls slower, lands with ticks
    import hitlines as HL
    HANG = (266, 1224)                                                # 1 Jan: from the shoulder seam (295, 1150), down his left side, off the vest
    # 2 Jan (his pick, Gemini key e06_k08_bunch_v1): cold viewers took the hanging sleeve for a rag (2/3). Now the cut
    # sleeve is still on his raised arm, bunched at the armpit, slips down it, then drops to the floor.
    if u < 0.3:
        v = ease(u / 0.3)
        o = put(o, BUNCH, (BUNCH_C[0] + 4 * v, BUNCH_C[1] + 10 * v + 1.5 * np.sin(u * 50)), -3 * v)
    elif u < 0.65:
        f = fall((u - 0.3) * 0.3 / 0.35, 0.3); x0, y0 = BUNCH_C[0] + 4, BUNCH_C[1] + 10
        p = (x0 + (SLV_C[0] - x0) * f, y0 + (SLV_C[1] - 8 - y0) * f)
        ob = put(o, BUNCH, p, -3 - 70 * f)
        w = 1.0 if f > 0.82 else 0.0                                   # no blend (two ghost sleeves): it flops open on the landing frames
        if w > 0:
            os_ = put(o, SLV, p, -40 * (1 - w), 0.6 + 0.4 * w, 1.0)
            ob = (ob.astype(np.float32) * (1 - w) + os_.astype(np.float32) * w).astype(np.uint8)
        o = ob
    elif u < 0.73:
        o = put(o, SLV, (SLV_C[0], SLV_C[1] + 6), 0, 1.06, 0.86)
    else:
        o = put(o, SLV, SLV_C)
    o = HL.ticks(o, (SLV_C[0] + 40, SLV_C[1] - 20), u - 0.65, up=(0.4, -1))
    return o

# ---------- k09: Don lifts his leg himself, two absurdly fast snips ----------
K9A = rd('e06_k09_knees_calm_v5'); K9B = rd('e06_k09_lift_v3')   # 2 Jan: Gemini cut hole
SCIS9 = (190, 1650, 600, 1790)
def shake(o, box, amt):
    x0, y0, x1, y1 = box; reg = o[y0:y1, x0:x1].copy()
    M = np.float32([[1, 0, amt], [0, 1, -abs(amt) // 2]])
    o = o.copy(); o[y0:y1, x0:x1] = cv2.warpAffine(reg, M, (x1 - x0, y1 - y0), borderMode=cv2.BORDER_REPLICATE); return o
def k09(t):
    u = t - 16.6
    # 1 Jan (his word): the leg is already up when we cut in (no one-frame pop from K9A), and no box shake on the
    # CHIKs (it moved a rectangle and left a seam in the floor and the hem); the blades shutting carry the CHIK
    return K9B.copy()

# ---------- k10: both trouser pieces drop together ----------
K10 = rd('e06_k10_shorts_calm_v6')   # 2 Jan: Gemini cut hole
PA_M = solid(cv2.morphologyEx(comp_box(K10, (130, 1830, 300, 1915), 35), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)))
PB_M = solid(cv2.morphologyEx(comp_box(K10, (335, 1795, 499, 1890), 35), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)))
PB_M[:, 486:] = 0
def main_part(m, minA=1500):
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 0).astype(np.uint8), 8)
    keep = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= minA] or [1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))]
    return np.isin(lab, keep).astype(m.dtype)
PA, PA_C = sprite(K10, main_part(cv2.morphologyEx(PA_M, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))))); PB, PB_C = sprite(K10, main_part(PB_M))
def floor_clear(k, m, box):
    x0, y0, x1, y1 = box
    hsv = cv2.cvtColor(k, cv2.COLOR_BGR2HSV)
    shadow = np.zeros_like(m)
    darker = (P.astype(int).sum(2) - k.astype(int).sum(2) > 25) & (hsv[..., 2] > 75)
    shadow[y0:y1, x0:x1] = darker[y0:y1, x0:x1]
    mm = cv2.dilate(m | shadow, np.ones((7, 7), np.uint8)).astype(bool)
    ring = cv2.dilate(mm.astype(np.uint8), np.ones((25, 25), np.uint8)).astype(bool) & ~mm
    ratio = (k[ring].astype(float) + 1).mean(0) / (P[ring].astype(float) + 1).mean(0)
    o = k.copy(); o[mm] = np.clip(P[mm] * ratio, 0, 255).astype(np.uint8)
    return o
def floor_from(k, src, m, box):
    x0, y0, x1, y1 = box
    hsv = cv2.cvtColor(k, cv2.COLOR_BGR2HSV); hs = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)
    darker = (src.astype(int).sum(2) - k.astype(int).sum(2) > 25) & (hsv[..., 2] > 75)
    sh = np.zeros_like(m); sh[y0:y1, x0:x1] = darker[y0:y1, x0:x1]
    mm = cv2.dilate(m | sh, np.ones((7, 7), np.uint8))
    yy0, xx0 = np.mgrid[0:k.shape[0], 0:k.shape[1]]
    mm[SLV10 > 0] = 0
    mm[xx0 >= 486] = 0
    ok = mm.astype(bool) & (hs[..., 2] > 85)
    yy_, xx_ = np.mgrid[0:k.shape[0], 0:k.shape[1]]
    ok &= (SLV10 == 0) & (xx_ < 486)
    o = k.copy(); o[ok] = src[ok]
    rest = (mm.astype(bool) & ~ok).astype(np.uint8)
    return cv2.inpaint(o, rest, 5, cv2.INPAINT_TELEA) if rest.any() else o
SLV10 = cv2.dilate(solid(comp_box(K10, (25, 1720, 232, 1850), 40)), np.ones((5, 5), np.uint8))
SLV10 = SLV10 & ~cv2.dilate(PA_M, np.ones((3, 3), np.uint8))
K10_BASE = floor_from(K10, rd('e06_k09_knees_calm_v5'), PA_M | PB_M, (110, 1790, 520, 1920))
def drop(o, s, c, u, y0, a0):
    if u < 0: return put(o, s, (c[0], y0), a0)
    if u < 0.18:
        f = fall(u, 0.18); return put(o, s, (c[0], y0 + (c[1] - y0) * f), a0 * (1 - f))
    if u < 0.24: return put(o, s, (c[0], c[1] + 4), 0, 1.05, 0.88)
    return None
def k10(t):
    u = t - 18.6
    if u >= 0.47: return K10.copy()
    o = K10_BASE.copy()
    for s_, c_, du, y0, a0 in ((PA, PA_C, 0, 1660, 35), (PB, PB_C, 0.18, 1640, -30)):   # two snips, the second faster
        if u < du: continue
        r = drop(o, s_, c_, u - du, y0, a0)
        o = r if r is not None else put(o, s_, c_)
    return o

# ---------- k11: Don leaps back with the contract, empty SNAP, flinch ----------
K11 = rd('e06_k11_contract_v7')
DON_M = solid(comp_box(K11, (85, 915, 470, 1845), 30, 9))
yy, xx = np.mgrid[0:1920, 0:1080]
FLOOR11 = np.zeros_like(DON_M)
for box in ((25, 1735, 212, 1860), (335, 1795, 505, 1870)):
    FLOOR11 |= comp_box(K11, box, 35)
DON_M[(FLOOR11 > 0) & ~((yy < 1835) & (xx > 225) & (xx < 345))] = 0
def remove_rows(k, m, keep, grow=7):
    # fill along the horizontal grain: each row from its own clean background pixels
    g = cv2.dilate(m, np.ones((grow, grow), np.uint8)).astype(bool) & ~keep
    gi = (k.astype(float) + 1); pi = (P.astype(float) + 1)
    ratio = np.median((gi / pi)[~g].reshape(-1, 3), 0)
    clean = (np.abs(k.astype(float) - P * ratio).sum(2) < 45) & ~cv2.dilate(g.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) & ~keep
    o = k.copy(); X = np.arange(k.shape[1])
    for y in np.where(g.any(1))[0]:
        cx = np.where(clean[y, :560])[0]
        if len(cx) < 2: continue
        gx = np.where(g[y])[0]
        for ch in range(3):
            o[y, gx, ch] = np.interp(gx, cx, k[y, cx, ch].astype(float))
    return o
_fill = remove_rows(K11, DON_M | FLOOR11, np.zeros(DON_M.shape, bool), 15)
SHOES = np.zeros_like(DON_M)
_box = np.zeros(DON_M.shape, bool); _box[1700:1835, 215:455] = True
_dk = K11.astype(int).sum(2) < 260
SHOES = cv2.dilate(main_part((_box & _dk).astype(np.uint8), 800), np.ones((5, 5), np.uint8))
_dif = np.abs(K11.astype(int) - _fill.astype(int)).sum(2) > 60
OBJ = np.zeros(DON_M.shape, bool)
for x0_, y0_, x1_, y1_ in ((20, 1730, 242, 1872), (130, 1832, 302, 1910), (338, 1795, 512, 1882)):
    OBJ[y0_:y1_, x0_:x1_] = _dif[y0_:y1_, x0_:x1_]
_dd = np.abs(K11.astype(int) - _fill.astype(int)).sum(2)
_shadowlike = (_dd < 110) & (K11.astype(int).sum(2) < _fill.astype(int).sum(2))
OBJ &= (SHOES == 0) & ~_shadowlike
OBJ = cv2.morphologyEx(OBJ.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
OBJ = main_part(solid(OBJ), 400).astype(bool)
DON_M2 = (DON_M > 0) & ~cv2.dilate(OBJ.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
_strong = np.abs(K11.astype(int) - _fill.astype(int)).sum(2) > 140
SHADOW11 = DON_M2 & (yy > 1735) & ~(_strong | (SHOES > 0))
DON_M2 &= ~SHADOW11
DON, DON_C = sprite(K11, main_part(DON_M2.astype(np.uint8), 5000))
K11_BASE = remove_rows(K11, (DON_M2 | SHADOW11).astype(np.uint8), OBJ, 15)
K11_BASE_SH = K11_BASE.copy(); K11_BASE_SH[SHADOW11] = K11[SHADOW11]   # shadow back once he lands
FEET11 = 1830
def k11(t):
    u = t - 19.8
    f = int(round(u * 30))
    o = (K11_BASE if f < 3 else K11_BASE_SH).copy()
    path = {0: (150, -70, 1.0, 1.08), 1: (90, -55, 1.0, 1.05), 2: (35, -20, 1.0, 1.0),
            3: (0, 0, 1.06, 0.92), 4: (0, 0, 0.98, 1.03)}
    dx, dy, sx, sy = path.get(f, (0, 0, 1.0, 1.0))
    if 0 <= u - 0.5 < 0.1: dx = -14            # flinch at the empty SNAP
    h = DON.shape[0]
    c = (DON_C[0] + dx, FEET11 - (FEET11 - DON_C[1]) * sy + dy)
    o = put(o, DON, c, 0, sx, sy)
    if 0 <= u - 0.5 < 0.07:
        o = shake(o, (420, 1360, 640, 1480), 6 if (u - 0.5) < 0.035 else -5)
    return o

def frame(k, t):
    return {8: k08, 9: k09, 10: k10, 11: k11}[k](t)
