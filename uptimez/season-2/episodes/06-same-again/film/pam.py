# E06: the whole Pam replaced by the user's Gemini animations.
# Wide shots (k03-k13, buyer shot): idle loop + sip at 14.4-16.6.  k14: glance.  k15: button drawings 5-10.
import cv2, numpy as np, json, glob

D = '/home/claude/e06g/'
GREEN = lambda im: ((lambda h: (h[..., 0] > 40) & (h[..., 0] < 80) & (h[..., 1] > 120))(cv2.cvtColor(im, cv2.COLOR_BGR2HSV)))

def key(im):
    f = im.astype(np.float32); b, g, r = f[..., 0], f[..., 1], f[..., 2]; sp = g - np.maximum(r, b)
    a = np.clip(1 - (sp - 25) / 70, 0, 1)
    return np.dstack([b, np.where(sp > 0, np.maximum(r, b), g), r, a * 255]).astype(np.uint8)

def register(src_bgr, dst_bgr, dst_mask, full=False):
    s = cv2.SIFT_create(4000)
    m1 = (~GREEN(src_bgr)).astype(np.uint8) * 255
    k1, d1 = s.detectAndCompute(cv2.cvtColor(src_bgr, cv2.COLOR_BGR2GRAY), m1)
    k2, d2 = s.detectAndCompute(cv2.cvtColor(dst_bgr, cv2.COLOR_BGR2GRAY), (dst_mask > 0).astype(np.uint8) * 255)
    mm = cv2.BFMatcher().knnMatch(d1, d2, k=2); good = [a for a, b in mm if a.distance < 0.75 * b.distance]
    M, inl = (cv2.estimateAffine2D if full else cv2.estimateAffinePartial2D)(np.float32([k1[a.queryIdx].pt for a in good]),
                                         np.float32([k2[a.trainIdx].pt for a in good]), ransacReprojThreshold=3)
    return M, len(good), int(inl.sum())

def row_fill(img, hole):
    o = img.copy(); W = img.shape[1]
    for y in np.where(hole.any(1))[0]:
        h = hole[y]; xs = np.where(h)[0]
        runs = np.split(xs, np.where(np.diff(xs) > 1)[0] + 1)
        for r in runs:
            a, b = r[0] - 1, r[-1] + 1
            ca = img[y, a].astype(float) if a >= 0 else None
            cb = img[y, b].astype(float) if b < W else None
            if ca is None: ca = cb
            if cb is None: cb = ca
            w = (r - a) / max(1, (b - a))
            o[y, r] = (ca[None] * (1 - w[:, None]) + cb[None] * w[:, None]).astype(np.uint8)
    return o

def over(base, rgba, M):
    H, W = base.shape[:2]
    rgb = cv2.warpAffine(np.ascontiguousarray(rgba[..., :3]), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    al = cv2.warpAffine(rgba[..., 3], M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255
    return (rgb * al + base * (1 - al)).astype(np.uint8)

# ---------------- wide shots ----------------
K3 = cv2.imread(D + 'e06_k03_don_in_v3.png')
PAM_M = np.load(D + 'gem_pam/pam_mask.npy').astype(np.uint8)
HOLE = cv2.dilate(PAM_M, np.ones((9, 9), np.uint8)).astype(bool)
_floor = np.zeros_like(HOLE); _floor[1790:1880, 760:1080] = True          # her old floor shadow
_flr = np.median(K3[1860:1900, 700:1080].reshape(-1, 3), 0)
_shd = _floor & (K3.astype(int).sum(2) < _flr.sum() - 25) & (K3.astype(int).sum(2) > 200)   # her soft shadow, not ink
HOLE |= cv2.dilate(_shd.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)

IDLE = [cv2.imread(f, cv2.IMREAD_UNCHANGED) for f in sorted(glob.glob(D + 'pam_idle/idle/pam_idle_*.png'))]
SIP = [cv2.imread(f, cv2.IMREAD_UNCHANGED) for f in sorted(glob.glob(D + 'pam_sip/sip/pam_sip_*.png'))]
_i1 = cv2.imread(D + 'pam_idle/src/0001.png'); _s1 = cv2.imread(D + 'pam_sip/stab/0001.png')
_DR = cv2.imread(D + 'gem_pam/E06_pam_clean_start.png')                 # both videos start from this drawing
_A = lambda M: np.vstack([M, [0, 0, 1]])
_MD, *_rd = register(_DR, K3, PAM_M)
_Mi, *_ri = register(_i1, _DR, (~GREEN(_DR)).astype(np.uint8), full=True)
_Ms, *_rs = register(_s1, _DR, (~GREEN(_DR)).astype(np.uint8), full=True)
M_IDLE = _A(_MD) @ _A(_Mi) @ np.array([[1, 0, 500], [0, 1, 70], [0, 0, 1.]])
def _bb(im):
    ys, xs = np.nonzero(~GREEN(im)); return np.array([xs.min(), xs.max(), ys.min(), ys.max()], float)
_ib = _bb(_i1) - [500, 500, 70, 70]; _sb = _bb(_s1) - [200, 200, 220, 220]
_c = (M_IDLE[:2] @ np.array([[_ib[0], _ib[2], 1], [_ib[1], _ib[3], 1]]).T)   # idle box in film pixels
_sx = (_c[0, 1] - _c[0, 0]) / (_sb[1] - _sb[0]); _sy = (_c[1, 1] - _c[1, 0]) / (_sb[3] - _sb[2])
M_SIP = np.array([[_sx, 0, _c[0, 0] - _sx * _sb[0]], [0, _sy, _c[1, 0] - _sy * _sb[2]], [0, 0, 1.]]); _rs = ('box', round(_sx, 3), round(_sy, 3))
_BASES = {}
GAGS = [(13.7, 14.4), (16.5, 19.0), (19.8, 20.5)]

def wide(im, key_, t):
    if key_ not in _BASES:
        _BASES[key_] = row_fill(im, HOLE)
    base = _BASES[key_]
    if im is not None and key_ in _BASES and not np.array_equal(im[HOLE], im[HOLE]): pass
    o = base.copy()
    out = im.copy(); out[HOLE] = o[HOLE]                                   # keep everything else from this frame (it may move)
    # shadow under her feet
    sh = np.zeros(out.shape[:2], np.float32); cv2.ellipse(sh, (925, 1838), (125, 16), 0, 0, 360, 1, -1)
    sh = cv2.GaussianBlur(sh, (31, 31), 0)[..., None] * 0.22; out = (out * (1 - sh)).astype(np.uint8)
    if 13.8 <= t < 16.6:                                                # the whole k08 shot is the sip drawing (switch only at cuts)
        n = 0 if t < 14.4 else min(82, 9 + int((t - 14.4) * 73 / 2.2))
        return over(out, SIP[n], M_SIP[:2])
    if any(a <= t < b for a, b in GAGS):                                 # nothing else moves during a gag
        return over(out, IDLE[0], M_IDLE[:2])
    t0 = 20.5 if t >= 20.5 else 19.0 if t >= 19.0 else 2.6               # idle restarts from its open-eyed first frame after each gag
    n = int((t - t0) * 24) % len(IDLE)
    return over(out, IDLE[n], M_IDLE[:2])

# ---------------- k14 / k15 close shots ----------------
K14 = cv2.imread(D + 'e06_k14_cardigan_v3.png'); K15 = cv2.imread(D + 'e06_k15_button_v2.png')
M14 = np.load(D + 'gem_pam/pam14_mask.npy').astype(np.uint8)
_d15 = (np.abs(K15.astype(int) - K14.astype(int)).max(2) > 40); _d15[:, :530] = False; _d15[:480] = False
_ear = np.zeros(M14.shape, bool); _ear[830:1020, 530:640] = True
_fk = K14.astype(int); _ear &= (_fk[..., 2] > 150) & (_fk[..., 2] - _fk[..., 0] > 70) & (_fk[..., 1] > 100)   # her orange earring beads
HOLE14 = cv2.dilate(M14 | _d15.astype(np.uint8) | cv2.dilate(_ear.astype(np.uint8), np.ones((9, 9), np.uint8)), np.ones((17, 17), np.uint8)).astype(bool)
# 1 Jan: Flora's fingertips on the counter lay in the hole, so row_fill dragged her finger lines right as long strips. Her hand is whole in
# the k15 drawing (Pam stands further right there): take it from there, then fill only what is left of the hole, from the counter beyond it.
HAND = (slice(1380, 1580), slice(520, 600))
_s14 = K14.copy(); _s14[HAND] = K15[HAND]; _h14 = HOLE14.copy(); _h14[HAND] = False
BASE14 = row_fill(_s14, _h14)
_b15 = K15.copy(); _b15[HOLE14] = BASE14[HOLE14]
# 1 Jan: the old Pam's elbow in the k15 drawing stuck out of the hole on the left (a purple sliver with a straight edge): take it out too
_f = K15.astype(int); _el = np.zeros(HOLE14.shape, bool); _el[1100:1420, 470:560] = True
_el &= (_f[..., 0] - _f[..., 1] > 40) & (_f[..., 2] - _f[..., 1] > 20)   # the purple sleeve only (the scissors' dark outline stays)
_near = cv2.dilate(_el.astype(np.uint8), np.ones((29, 29), np.uint8)).astype(bool)
_el = (_el | (_near & (_f.max(2) < 120))); _el[:, :494] = False                 # its dark outline, right of the scissors' tips (x 490)
_el = cv2.dilate(_el.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & ~HOLE14; _el[:, :492] = False
_el[HAND] = False
BASE15 = row_fill(_b15, _el) if _el.any() else _b15
GL = [None] * 241
_g1 = cv2.imread(D + 'pam_glance/src/0001.png')
M_GL, *_rg = register(_g1, K14, M14)
BTN = [cv2.imread(D + f'pam_button/reg/pam_button_{j:02d}.png') for j in range(1, 17)]
BTN = [key(b) for b in BTN]

def glance(t):
    n = int(np.clip(30 + (t - 27.0) * 24, 1, 240))
    if GL[n] is None: GL[n] = key(cv2.imread(D + f'pam_glance/src/{n:04d}.png'))
    o = K14.copy(); o[HOLE14] = BASE14[HOLE14]
    return over(o, GL[n], M_GL[:2])

def button(t):
    j = int(np.clip(5 + (t - 28.0) * 12, 5, 10))                          # drawings 5..10 at 12 per second, then hold
    return over(BASE15.copy(), BTN[j - 1], np.float32([[1, 0, 0], [0, 1, 0]]))

def info():
    return {'idle': _ri, 'sip': _rs, 'glance': _rg}
