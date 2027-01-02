# E06 block 3: talk and entrance scenes k02, k03, k04, k07. Code only, from the approved frames.
import cv2, numpy as np
from stage1 import P, sprite, put, ease, solid, comp_box
from cuts2 import region_pop

D = '/home/claude/e06g/'
def rd(f): return cv2.imread(D + f + '.png')

def keys(u, ks):
    """piecewise eased value from [(time, value), ...]"""
    v = ks[0][1]
    for (a, va), (b, vb) in zip(ks, ks[1:]):
        if a <= u <= b: return va + (vb - va) * ease((u - a) / (b - a))
        if u > b: v = vb
    return v

# ---------- eyes: move the iris inside the white of the eye ----------
def eye_parts(img, box):
    x0, y0, x1, y1 = box; f = img[y0:y1, x0:x1].astype(int)
    white = (f.min(2) > 200).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(white, 8)
    if n < 2: return None
    w = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    hull = np.zeros_like(w); cv2.fillConvexPoly(hull, cv2.convexHull(cv2.findNonZero(w)), 1)
    hull = cv2.erode(hull, np.ones((3, 3), np.uint8))
    iris = (hull > 0) & (w == 0)
    return hull.astype(bool), iris, np.median(img[y0:y1, x0:x1][w > 0], 0)
def look(img, eyes, dx, dy):
    if abs(dx) < 0.3 and abs(dy) < 0.3: return img
    o = img.copy()
    for box, parts in eyes:
        if parts is None: continue
        hull, iris, col = parts; x0, y0, x1, y1 = box
        reg = o[y0:y1, x0:x1]; src = img[y0:y1, x0:x1].copy()
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        mv = cv2.warpAffine(src, M, (x1 - x0, y1 - y0), borderMode=cv2.BORDER_REPLICATE)
        mi = cv2.warpAffine(iris.astype(np.uint8), M, (x1 - x0, y1 - y0)) > 0
        reg[hull] = col
        put_ = mi & hull
        reg[put_] = mv[put_]
    return o

def rot_region(o, src, box, ang, pivot, feather=21, sy=1.0, anchor_y=None):
    """turn (and squash) a feathered box of `src` about a pivot, over `o`"""
    x0, y0, x1, y1 = box
    M = cv2.getRotationMatrix2D(pivot, ang, 1.0)
    if sy != 1.0:
        ay = anchor_y if anchor_y is not None else pivot[1]
        S = np.float32([[1, 0, 0], [0, sy, ay * (1 - sy)], [0, 0, 1]])
        M = (S @ np.vstack([M, [0, 0, 1]]))[:2]
    H, W = o.shape[:2]
    rgb = cv2.warpAffine(src, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    al = np.zeros((H, W), np.float32); al[y0:y1, x0:x1] = 1
    al = cv2.GaussianBlur(al, (feather, feather), 0)
    a = cv2.warpAffine(al, M, (W, H))[..., None]
    return (rgb * a + o * (1 - a)).astype(np.uint8)

# ---------- k02: Flora sees a passer-by, sighs, a small snip on "anymore" ----------
K2 = rd('e06_k02_shop_v1')
EYES2 = [((610, 1060, 690, 1110), None), ((700, 1060, 790, 1110), None)]
EYES2 = [(b, eye_parts(K2, b)) for b, _ in EYES2]
HEAD2 = (560, 880, 850, 1250); NECK2 = (705, 1250)
BODY2 = (380, 860, 980, 1432)
SCIS2 = (400, 1110, 560, 1310)
COUNTER2 = 1432
from stage1 import diffmask
_d2 = diffmask(K2); _d2[COUNTER2:] = 0; _d2[:, :380] = 0; _d2[:, 990:] = 0; _d2[:840] = 0
_d2 = cv2.morphologyEx(_d2, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
_n2, _l2, _s2, _ = cv2.connectedComponentsWithStats(_d2)
FLORA2_M = solid((_l2 == 1 + int(np.argmax(_s2[1:, 4]))).astype(np.uint8))
FLORA2_M[COUNTER2 - 2:] = 1 * (FLORA2_M[COUNTER2 - 2:] > 0)
FLORA2, FLORA2_C = sprite(K2, FLORA2_M)
K2_BASE = K2.copy(); _g2 = cv2.dilate(FLORA2_M, np.ones((5, 5), np.uint8)).astype(bool); K2_BASE[_g2] = P[_g2]
def k02(t):
    u = t - 0.6; o = K2
    dx = keys(u, [(0.0, 0), (0.1, 0), (0.3, -9), (1.0, -9), (1.2, 0)])           # eyes to the window
    tilt = keys(u, [(0.0, 0), (0.1, 0), (0.4, 3.0), (1.0, 3.0), (1.25, 0)])       # head follows the eyes
    sq = keys(u, [(0.0, 1), (0.75, 1), (1.0, 0.985), (1.3, 0.985), (1.5, 1)])     # sigh: shoulders down
    o = K2
    if sq < 1:                                         # Flora alone sinks a little into the counter
        c = (FLORA2_C[0], COUNTER2 - (COUNTER2 - FLORA2_C[1]) * sq)
        o = put(K2_BASE.copy(), FLORA2, c, 0, 1.0, sq)
        o[COUNTER2:] = K2[COUNTER2:]                   # the counter stays in front
    if 1.5 <= u < 1.6:                                                             # snip on "anymore"
        i = int((u - 1.5) * 30); o = region_pop(o, o, SCIS2, 1.0, [4, -3, 1][min(2, i)], [-3, 2, -1][min(2, i)])
    return o

# ---------- k03: Don's last step lands (body bob and settle), then he holds the open hand ----------
K3 = rd('e06_k03_don_in_v3')
_m3 = comp_box(K3, (40, 900, 640, 1870), minA=50) if False else None
from stage1 import diffmask
_d3 = diffmask(K3)
_lim = np.zeros(_d3.shape, np.uint8)
_lim[900:1280, 40:400] = 1; _lim[1280:1325, 40:440] = 1; _lim[1325:1405, 40:600] = 1; _lim[1405:1420, 40:540] = 1; _lim[1420:1870, 40:450] = 1
_d3 = cv2.morphologyEx(_d3 * _lim, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
_n, _l, _st, _ = cv2.connectedComponentsWithStats(_d3)
DON3_M = solid((_l == 1 + int(np.argmax(_st[1:, 4]))).astype(np.uint8))
DON3, DON3_C = sprite(K3, DON3_M)
_g3 = cv2.dilate(DON3_M, np.ones((9, 9), np.uint8)).astype(bool)
_g3[1760:1890, 30:480] = True                                         # the old floor shadow goes too
from stage1 import remove_rows as _rr
K3_BASE = _rr(K3, _g3.astype(np.uint8), np.zeros(_g3.shape, bool), 3)
import json as _json
WALK = [cv2.imread(D + f'don_walk/cycle/don_walk_{i:02d}.png', cv2.IMREAD_UNCHANGED) for i in range(1, 33)]
_WM = _json.load(open(D + 'don_walk/cycle/don_walk.json'))
WALK_M = np.array(_WM['e06_k03_transform_from_source'], np.float64)     # source -> k03 (scale 1.153)
WALK_V = _WM['speed_px_per_frame']; WALK_CROP = _WM['crop_in_source']; GROUND_SRC = 1586
def walk_frame(base, idx, dx_src, sy=1.0):
    """walk drawing idx (1..32), moved dx_src source px along the floor, squashed sy from the floor"""
    spr = WALK[idx - 1]
    T = np.array([[1, 0, WALK_CROP[0] + dx_src], [0, 1, WALK_CROP[1]], [0, 0, 1.0]])
    M = np.vstack([WALK_M, [0, 0, 1]]) @ T
    gy = WALK_M[1, 1] * GROUND_SRC + WALK_M[1, 2]
    if sy != 1.0:
        cx = WALK_M[0, 0] * (470 + dx_src) + WALK_M[0, 2]
        S = np.array([[1 + (1 - sy) * 0.6, 0, cx * (-(1 - sy) * 0.6)], [0, sy, gy * (1 - sy)], [0, 0, 1.0]])
        M = S @ M
    H, W = base.shape[:2]
    rgb = cv2.warpAffine(np.ascontiguousarray(spr[..., :3]), M[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    al = cv2.warpAffine(spr[..., 3], M[:2], (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255
    o = base.astype(np.float32)
    sh = np.zeros((H, W), np.float32)                                  # soft floor shadow under the feet
    cx = WALK_M[0, 0] * (465 + dx_src) + WALK_M[0, 2]
    cv2.ellipse(sh, (int(cx), int(gy + 4)), (150, 18), 0, 0, 360, 1, -1)
    sh = cv2.GaussianBlur(sh, (31, 31), 0)[..., None] * 0.22
    o = o * (1 - sh)
    return (rgb * al + o * (1 - al)).astype(np.uint8)
def k03(t):
    u = t - 2.6; n = int(round(u * 30))
    if n < 16:                                                         # last step in: drawings 17..32, feet locked
        return walk_frame(K3_BASE, 17 + n, -(16 - n) * WALK_V)
    v = u - 16 / 30                                                    # lands on drawing 1 (= the k03 pose) and settles
    sy = keys(v, [(0.0, 1.0), (0.07, 0.975), (0.18, 1.012), (0.28, 0.997), (0.36, 1.0)])
    return walk_frame(K3_BASE, 1, 0, sy)

# ---------- k04: Don's pointing arm, pose to pose; Flora rolls her eyes on "They droop." ----------
K4 = rd('e06_k04_point_v5')
SHOULDER4 = (318, 1150)
ARM4_M = comp_box(K4, (20, 1030, 330, 1240)); ARM4_M[:, 316:] = 0
_f4 = K4.astype(int); _navy = ((_f4[..., 0] - _f4[..., 2] > 25) & (_f4.max(2) > 50)).astype(np.uint8)
ARM4_M[cv2.dilate(_navy, np.ones((9, 9), np.uint8)) > 0] = 0                                  # the vest and its outline stay
ARM4_M = solid(cv2.morphologyEx(ARM4_M, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)))
EYES4 = [(b, eye_parts(K4, b)) for b in ((600, 1030, 700, 1110), (700, 1030, 800, 1110))]
def k04(t):
    u = t - 4.1; o = K4
    ang = keys(u, [(0.0, 0), (0.05, 0), (0.2, 12), (0.3, -7), (0.42, 2), (0.52, 0)])  # back, thrust, overshoot, settle
    if abs(ang) > 0.1:
        hole = ARM4_M.copy(); hole[:, 296:] = 0
        g = cv2.dilate(hole, np.ones((5, 5), np.uint8)).astype(bool)
        b = K4.copy(); b[g] = P[g]
        s, c = sprite(K4, ARM4_M)
        M = cv2.getRotationMatrix2D(SHOULDER4, ang, 1.0)
        nc = M @ np.array([c[0], c[1], 1.0])
        o = put(b, s, nc, ang)
    return o

# ---------- k07: Flora's hand pats the rose into the hole; on "They grow wild." she glances at the sleeve ----------
K7 = rd('e06_k07_rose_v7')   # 2 Jan: the vest hole from his approved Gemini hole
ROSE7 = (440, 1290, 620, 1420)
EYES7 = [(b, eye_parts(K7, b)) for b in ((620, 1040, 720, 1120), (720, 1040, 820, 1120))]
K7_OPEN = rd('e06_k07_open_v1'); K7_NOARM = rd('gem_k07/k07_noarm_v4')
ARM7, ARM7_C = sprite(K7_OPEN, np.load(D + 'gem_k07/arm_mask.npy').astype(np.uint8))
K7_OPEN = rd('e06_k07_open_v4')   # 2 Jan (his Gemini key): once Don's arm lands, Flora's hand leaves the rose and rests on the counter
SHOULDER7 = (318, 1178)
def k07(t):
    u = t - 11.0; o = K7
    if u >= 0.5:                                                   # "everywhere": fist off the hip, a wind-up, the arm swings open
        ang = keys(u, [(0.45, 40), (0.65, 55), (1.1, -8), (1.25, 3), (1.4, 0)])
        if abs(ang) < 0.1: return K7_OPEN
        M = cv2.getRotationMatrix2D(SHOULDER7, ang, 1.0); nc = M @ np.array([ARM7_C[0], ARM7_C[1], 1.0])
        return put(K7_NOARM.copy(), ARM7, nc, ang)
    sc = keys(u, [(0.0, 1.0), (0.05, 1.0), (0.15, 0.95), (0.27, 1.02), (0.35, 1.0)])   # hand presses the rose in, settles
    if abs(sc - 1) > 0.002: o = region_pop(o, K7, ROSE7, sc)
    return o

def frame(k, t):
    return {2: k02, 3: k03, 4: k04, 7: k07}[k](t)
