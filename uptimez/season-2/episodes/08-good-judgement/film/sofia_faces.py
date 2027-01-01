"""Sofia's giggle for E08 without any video: the eyes, brows and lips of her library faces (library_v3/faces/cut) laid on Tomas's drawing P4. Hair, head, hand and remote stay P4's."""
import paths, cv2, numpy as np, stage as T
D = paths.UZ + "the-blueprint/rough_work/pic_hands/sofia_gemini/library_v3/faces/cut/"
S0, S1 = T.SR, T.SL; X, Y = np.meshgrid(np.arange(S0.shape[1]), np.arange(S0.shape[0]))
SKIN = np.median(S0[600:650, 1915:1970, :3].reshape(-1, 3), 0)
def bare():
    """P4's head with its own features taken off: everything on the skin below the fringe that is not skin"""
    m = np.zeros(S0.shape[:2], np.uint8); cv2.ellipse(m, (1940, 590), (196, 160), 0, 0, 360, 1, -1); m[:440] = 0
    p = S0[..., :3].astype(int); d = (np.abs(p - SKIN).max(2) > 22) & (m > 0); n, l, s, _ = cv2.connectedComponentsWithStats(cv2.dilate(d.astype(np.uint8), np.ones((3, 3)))); k = np.zeros_like(m)
    for i in range(1, n):
        x, y, w, h, a = s[i]
        if y > 484 and a > 60: k[l == i] = 1
    return cv2.GaussianBlur(cv2.dilate(k, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 2)[..., None], k
BM, BK = bare()
UP, KX = 3, 2.3
def feat(n, only=False, ky=1.):
    """eyes and lips of library face n, on P4's canvas, premultiplied"""
    a = cv2.imread(D + "%s.png" % n); f = a[126:232, 100:262].reshape(-1, 3).astype(int); f = f[(f[:, 2] > 205) & (f[:, 1] > 140) & (f[:, 1] < 205) & (f[:, 0] > 90) & (f[:, 0] < 170)]; sk = np.median(f, 0)
    b = cv2.resize(a, None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC).astype(np.float32); q = np.uint8(np.abs(b - sk).max(2) > 30); r = np.zeros(q.shape, np.uint8); cv2.ellipse(r, (181 * UP, 163 * UP), (82 * UP, 69 * UP), 0, 0, 360, 1, -1); r[:(172 if only else 127) * UP] = 0
    q &= r; edge = cv2.dilate(1 - r, np.ones((5, 5), np.uint8)); c, l, s, _ = cv2.connectedComponentsWithStats(q); keep = np.zeros_like(q)
    for i in range(1, c):
        if s[i, 4] > 60 and not edge[l == i].any(): keep[l == i] = 1
    cs, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(keep, cs, -1, 1, -1); al = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 1.3)
    k = KX / UP; al = al.copy(); M = np.float32([[k, 0, 1942 - 181 * KX], [0, k * ky, 563 - 149 * KX]]); M[1, 2] += 668 * (1 - ky) if only else 0; M[1, 2] = M[1, 2] if not only else 668 - (668 - (563 - 149 * KX)) * ky; return cv2.warpAffine(np.dstack([b * al[..., None], al]), M, S0.shape[1::-1], flags=cv2.INTER_LINEAR)
_c = {}
LIPS = BM.copy(); LIPS[:640] = 0
def sofia(n, lit=False, ky=1.):
    """P4 with face n (None: her own)"""
    if n is None: return S1 if lit else S0
    ky = round(ky / .04) * .04 if isinstance(n, str) else 1.; key_ = (n, lit, ky)
    if key_ not in _c:
        o = (S1 if lit else S0).copy(); w = isinstance(n, str); f = feat(int(n[1:]) if w else n, w, ky); g = LIPS if w else BM; p = o[..., :3] * (1 - g) + SKIN * g; o[..., :3] = np.uint8(np.clip(p * (1 - f[..., 3:]) + f[..., :3], 0, 255)); _c[key_] = o
    return _c[key_]
_b = []
def blink(q):
    """her eyes shut: the library's lash arcs instead of skin discs inside the old outlines"""
    if not _b: g = BM.copy(); g[626:] = 0; f = feat(331); f[618:] = 0; _b.extend((g, f))
    g, f = _b; o = q.copy(); p = o[..., :3] * (1 - g) + SKIN * g; o[..., :3] = np.uint8(np.clip(p * (1 - f[..., 3:]) + f[..., :3], 0, 255)); return o
