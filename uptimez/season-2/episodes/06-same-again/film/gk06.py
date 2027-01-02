# E06 k06: Don and Flora from his green clip (Flora_Don_Perziura.mp4, 31 Dec; 1254x1254, 30 fps, drawn on 3s).
# Flora cuts the stained patch out of Don's vest; he puts his hand on the hole. The clip's last pose is the old
# k06 drawing, so the old figures sit under the clip's own outline: they are taken out (row-wise fill: flat wall,
# horizontal floor boards) and the clip goes over. Registration by the counter: x' = 1.3144 x - 171, y' = 1.3144 y + 251.
import cv2, numpy as np, glob
D = "/home/claude/e06g/"
FR = sorted(glob.glob(D + "gem_green/k06clip/f*.png"))         # 66 frames
M = np.load(D + "gem_green/k06clip/M.npy").astype(np.float32)
BAND = np.load(D + "gem_green/k06clip/band_bg.npy")      # built from 8 waist frames (background-coloured pixels)
START = 30                                                      # clip frame on the cut (9.80): the blades close on the stain
_C = {}

def key(i):
    if i in _C: return _C[i]
    im = cv2.imread(FR[i]); f = im.astype(np.float32)
    gd = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), 1.2)
    a = np.clip(1 - (gd - 25) / 55, 0, 1)
    n, l, st, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8))
    keep = np.isin(l, [j for j in range(1, n) if st[j, 4] > 4000]).astype(np.uint8)
    # fill only small holes (specks); the gaps between her arm and her apron are real background
    inv = (1 - keep).astype(np.uint8); n2, l2, st2, cen = cv2.connectedComponentsWithStats(inv)
    outer = set(np.unique(np.r_[l2[0], l2[-1], l2[:, 0], l2[:, -1]]))
    small = np.isin(l2, [j for j in range(1, n2) if st2[j, 4] < 1500 and j not in outer])
    # Gemini keyed parts of Flora's green apron out with the screen: holes inside her (right of x 760) are apron
    apron = np.isin(l2, [j for j in range(1, n2) if j not in outer and st2[j, 4] >= 1500 and cen[j][0] > 760 and 420 < cen[j][1] < 900])
    f[apron] = (86, 146, 85)
    solid = (keep | small | apron).astype(np.uint8)
    a = np.where(apron, 1.0, a * (keep | small))
    a = np.where(solid > 0, np.maximum(a, (cv2.erode(solid, np.ones((5, 5), np.uint8)) > 0).astype(np.float32)), 0)
    f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 12)
    rw = cv2.warpAffine(f, M, (1080, 1920), flags=cv2.INTER_LINEAR)
    aw = cv2.warpAffine(a, M, (1080, 1920), flags=cv2.INTER_LINEAR)
    _C[i] = (rw, aw)
    ints = [k for k in _C if isinstance(k, int)]
    if len(ints) > 6: _C.pop(ints[0])
    return _C[i]

def _rowfill(img, mask):
    o = img.astype(np.float32).copy()
    for y in np.nonzero(mask.any(1))[0]:
        m = mask[y]; good = np.nonzero(~m)[0]
        if len(good) < 2: continue
        xs = np.nonzero(m)[0]
        for ch in range(3): o[y, xs, ch] = np.interp(xs, good, o[y, good, ch])
    return o.astype(np.uint8)

def plate(film):
    """The set behind both of them: every pixel any clip frame or the old drawing covers, filled along the rows."""
    if 'plate' in _C: return _C['plate']
    u = np.zeros((1920, 1080), np.uint8)
    for i in range(0, len(FR), 3): u |= (key(i)[1] > 0.3).astype(np.uint8)
    u = cv2.dilate(u, np.ones((25, 25), np.uint8))
    f = film.astype(int); arm = np.zeros_like(u)                  # the old pointing arm and hand (white sleeve, skin)
    box = f[640:1060, 0:460]; floor = np.array([133, 165, 191]); wall = np.array([210, 230, 240])
    other = ((np.abs(box - floor).max(2) > 40) & (np.abs(box - wall).max(2) > 40)) | (box.min(2) > 234)   # not floor/wall, or sleeve white
    other = cv2.morphologyEx(other.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))   # thin board lines go
    arm[640:1060, 0:460] = other
    u = (u | cv2.dilate(arm, np.ones((21, 21), np.uint8))).astype(bool)
    u[1334:] = False                                             # the counter and the floor in front stay the film's own
    p = _rowfill(film, u); p = cv2.GaussianBlur(p, (1, 9), 0) * u[..., None] + film * (~u[..., None])
    _C['plate'] = (p.astype(np.uint8), u); return _C['plate']

def frame(film, t):
    """film: the k06 frame at 1080x1920 (after the waist crop, before the new framing)."""
    p, u = plate(film) if 'plate' not in _C else _C['plate']
    o = film.copy(); o[u] = p[u]
    o[600:1100, 0:370] = BAND[:, :370]                             # his old pointing arm moves in the film: empty wall and floor there
    i = min(START + int(round((t - 9.8) * 30)), len(FR) - 1)
    rw, aw = key(i)
    a = aw[..., None]
    out = (rw * a + o.astype(np.float32) * (1 - a)).clip(0, 255).astype(np.uint8)
    return _tone(out, np.ones(out.shape[:2], np.float32))          # 2 Jan: the hole takes k08's skin (it was khaki)

import hole_tone as _HT
_TC = {}
def _tone(rw, aw):
    """the hole in his clip: the darker skin-coloured piece inside the hole's oval (his hand is lighter)."""
    k = id(rw)
    im = np.clip(rw, 0, 255).astype(np.uint8)
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)
    m = np.zeros(im.shape[:2], np.uint8); cv2.ellipse(m, (504, 1132), (90, 136), 2, 0, 360, 1, -1)   # pre-punch coords (k06 punch 240,300,840)
    s = (m > 0) & (aw > 0.5) & (h[..., 0] >= 4) & (h[..., 0] <= 26) & (h[..., 1] >= 30) & (h[..., 2] >= 90) & (h[..., 2] < 228)
    s = cv2.morphologyEx(s.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(s, connectivity=4)
    keep = [j for j in range(1, n) if st[j, 4] > 400]
    if not keep: return rw
    hole = np.isin(l, keep)
    o = _HT.tone(im, hole)
    full = cv2.morphologyEx(hole.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cs = cv2.findContours(full, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
    c = max(cs, key=cv2.contourArea)
    if cv2.contourArea(c) < 0.5 * cv2.contourArea(cv2.convexHull(c)): return o   # 9.8: only the thin cut line, not a hole yet
    return _fray(o, full, c, h)

def _fray(o, full, c, h):
    """2 Jan (his pick 1): the clip's hole had a thick dark outline; the Gemini keys after 10.4 have a torn white edge.
    The outline round the hole becomes shirt, and short white threads cross the edge, as in the keys."""
    hand = (h[..., 0] >= 4) & (h[..., 0] <= 26) & (h[..., 1] >= 30) & (h[..., 2] >= 228)
    hand = cv2.dilate(hand.astype(np.uint8), np.ones((19, 19), np.uint8)).astype(bool)   # his fingers' outline stays
    vest = (h[..., 0] >= 100) & (h[..., 0] <= 130) & (h[..., 1] > 80)
    ring = cv2.dilate(full, np.ones((9, 9), np.uint8)).astype(bool) & ~full.astype(bool)
    dark = h[..., 2] < 150
    o[ring & dark & ~vest & ~hand] = _HT.TARGET * 0.78          # try 2: the outline becomes the hole's shaded rim, not a white band
    Mo = cv2.moments(c); cx, cy = Mo['m10'] / max(1, Mo['m00']), Mo['m01'] / max(1, Mo['m00'])
    rng = np.random.default_rng(7); lay = o.copy()
    for (px, py) in c[::4, 0, :]:
        if hand[py, px] or vest[py, px]: continue
        d = np.hypot(px - cx, py - cy) + 1e-6; ux, uy = (px - cx) / d, (py - cy) / d
        a0, a1 = rng.uniform(2, 5), rng.uniform(3, 8); tw = rng.uniform(-0.35, 0.35)
        p0 = (int(px - ux * a0), int(py - uy * a0)); p1 = (int(px + (ux + tw * uy) * a1), int(py + (uy - tw * ux) * a1))
        cv2.line(lay, p0, p1, (242, 244, 246), 1, cv2.LINE_AA)
    keep = hand | vest
    lay[keep] = o[keep]
    return lay
