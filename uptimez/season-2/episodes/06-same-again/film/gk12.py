# E06 k12: Don and Flora from his green clip (gemini_generated_video_0507f2fb.mp4, 31 Dec; 1280x720, 24 fps), from his
# green picture of our k12 frame. Flora finishes her signature and lifts the pen; Don rocks, hands on hips.
# Copied from gk06 (same plate method). Clip -> film: x = (1.5 x - 587) / 0.98182, y = 1.5 y / 0.98182 + 820.
# (k06 notes below kept for the method.)
# Flora cuts the stained patch out of Don's vest; he puts his hand on the hole. The clip's last pose is the old
# k06 drawing, so the old figures sit under the clip's own outline: they are taken out (row-wise fill: flat wall,
# horizontal floor boards) and the clip goes over. Registration by the counter: x' = 1.3144 x - 171, y' = 1.3144 y + 251.
import cv2, numpy as np, glob
D = "/home/claude/e06g/"
FR = sorted(glob.glob(D + "gem_green/k12/f*.png"))             # 240 frames
M = np.float32([[1.5 / 0.98182, 0, -587 / 0.98182], [0, 1.5 / 0.98182, 820]])
                                                      # clip frame on the cut (9.80): the blades close on the stain
_C = {}

def key(i):
    if i in _C: return _C[i]
    im = cv2.imread(FR[i]); f = im.astype(np.float32)
    gd = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), 1.2)
    a = np.clip(1 - (gd - 60) / 40, 0, 1)                              # her apron is green too: cut only the real screen
    n, l, st, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8))
    keep = np.isin(l, [j for j in range(1, n) if st[j, 4] > 4000]).astype(np.uint8)
    # fill only small holes (specks); the gaps between her arm and her apron are real background
    inv = (1 - keep).astype(np.uint8); n2, l2, st2, cen = cv2.connectedComponentsWithStats(inv)
    outer = set(np.unique(np.r_[l2[0], l2[-1], l2[:, 0], l2[:, -1]]))
    small_ids = [j for j in range(1, n2) if st2[j, 4] < 1500 and j not in outer]
    # 2 Jan: the vest hole shows the green screen, so the fill made it a dark green blob; it becomes a cut hole
    # (skin inside, a frayed white edge like his Gemini hole). Other enclosed gaps (under his arm) are background.
    hole_ids = []
    for j in small_ids:
        p = M @ np.array([cen[j][0], cen[j][1], 1.0])
        if np.hypot(p[0] - 228, p[1] - 1358) < 60: hole_ids.append(j)   # film coords before the k12 punch-in
    small = np.isin(l2, hole_ids)
    hole = small.copy()
    apron = np.zeros_like(small)                                       # k12: her apron keys clean (gd ~45)
    solid = (keep | small | apron).astype(np.uint8)
    a = np.where(apron, 1.0, a * (keep | small))
    a = np.where(solid > 0, np.maximum(a, (cv2.erode(solid, np.ones((5, 5), np.uint8)) > 0).astype(np.float32)), 0)
    f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 12)
    if hole.any():
        hh = hole.astype(np.uint8)
        ys, xs = np.nonzero(hh); top, bot = ys.min(), ys.max()
        t = np.clip((ys - top) / max(1, bot - top) / 0.3, 0, 1)[:, None]
        f[ys, xs] = np.float32([126, 160, 205]) * (1 - t) * 0.0 + np.float32([126, 166, 218]) * t + np.float32([114, 152, 200]) * (1 - t)
        cs, _ = cv2.findContours(cv2.morphologyEx(hh, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cs = [cv2.convexHull(c) for c in cs]
        full = np.zeros_like(hh); cv2.drawContours(full, cs, -1, 1, -1)              # the hole's outer shape, stem and leaves inside
        ring = cv2.dilate(full, np.ones((5, 5), np.uint8)).astype(bool) & ~full.astype(bool)
        f[ring] = (238, 240, 240)
        cs = [c if len(c) > 30 else c for c in cv2.findContours(full, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]]
        rng = np.random.default_rng(5)
        for c in cs:
            Mo = cv2.moments(c); cx, cy = Mo['m10'] / max(1, Mo['m00']), Mo['m01'] / max(1, Mo['m00'])
            for (px, py) in c[::6, 0, :]:
                d = np.hypot(px - cx, py - cy) + 1e-6; L = rng.uniform(3, 7)
                q = (int(px + (px - cx) / d * L), int(py + (py - cy) / d * L))
                cv2.line(f, (int(px), int(py)), q, (238, 240, 240), 1, cv2.LINE_AA)
        a = np.where(hole, 1.0, a)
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

CB = (486, 1468)                       # the counter's front face (film, 1080): stays the film's own, in front of her apron
G0 = cv2.imread(D + "gem_green/k12/green.png")    # his green picture: exactly the old Don and Flora of the film

def _fill(img, mask):
    """Row fill from the right samples only: the wall's planks from the wall left of the counter, the counter's top
    from the counter, the floor from floor pixels (not the white sleeve or outlines on it)."""
    o = img.astype(np.float32).copy(); x0, y0 = CB; X = np.arange(img.shape[1])
    lum = img.astype(np.int16).mean(2)
    for y in np.nonzero(mask.any(1))[0]:
        m = mask[y]; ok = ~m
        if 1408 <= y < 1468: ok &= lum[y] < 215                         # the counter's top, not the dish
        for zone, src in ((X < x0, X < x0), (X >= x0, X == X if y < 1055 else ((X < x0) if y < 1408 else (X >= x0)))):
            xs = np.nonzero(m & zone)[0]; good = np.nonzero(ok & src)[0]
            if len(xs) == 0 or len(good) < 2: continue
            for ch in range(3): o[y, xs, ch] = np.interp(xs, good, o[y, good, ch])
    return o.astype(np.uint8)

def _old():
    g = cv2.resize(G0, (1920, 1080)).astype(np.int16)
    m = ((g[..., 1] - np.maximum(g[..., 0], g[..., 2])) < 60).astype(np.uint8)
    Mg = np.float32([[1 / 0.98182, 0, -587 / 0.98182], [0, 1 / 0.98182, 820]])
    return cv2.warpAffine(m, Mg, (1080, 1920), flags=cv2.INTER_NEAREST)

def plate(film):
    """The set behind both of them: the old drawing (his green picture) and every clip frame used, filled along the rows."""
    if 'plate' in _C: return _C['plate']
    u = _old()
    for i in range(36, 72, 2): u |= (key(i)[1] > 0.3).astype(np.uint8)
    u = cv2.dilate(u, np.ones((21, 21), np.uint8)).astype(bool)
    tight = cv2.dilate(_old(), np.ones((9, 9), np.uint8)).astype(bool)
    u[:1150, :CB[0]] = tight[:1150, :CB[0]]
    u[1150:CB[1], 757:] = False      # right of his picture (x 760): her back and apron ties stay the film's, joined at the edge
    u[CB[1]:, CB[0]:] = False
    sl = np.zeros(u.shape, np.uint8); sl[1700:1900, :300] = film[1700:1900, :300].min(2) > 200   # the cut sleeve on the floor stays
    n, l, st, _ = cv2.connectedComponentsWithStats(sl); sl = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8)  # (not his old sock)
    u &= ~cv2.dilate(sl, np.ones((5, 5), np.uint8)).astype(bool)
    p = _fill(film, u); p = cv2.GaussianBlur(p, (1, 9), 0) * u[..., None] + film * (~u[..., None])
    p = p.astype(np.uint8)
    rg = (slice(0, 1150), slice(0, CB[0]))
    p[rg] = cv2.inpaint(film[rg], u[rg].astype(np.uint8), 7, cv2.INPAINT_TELEA)
    #                                                                 below 1600: each board row's own colour (median), 
    for y in range(1600, 1920):                                     # not the sleeve or the scraps lying on it
        m = u[y, :CB[0]]
        if not m.any(): continue
        row = film[y, :CB[0]][~m]; l = row.astype(int).mean(1); row = row[(l > 120) & (l < 205)]
        if len(row) < 20: row = p[y - 1, :CB[0]][m][:1]
        p[y, :CB[0]][m] = np.median(row, axis=0).astype(np.uint8)
    _C['plate'] = (p.astype(np.uint8), u); return _C['plate']

def _case():
    """His hand and briefcase from his own walk-in drawing (bv/020: same hand, same case), at the k12 scale.
    The old Don stood in front of them in the k12 drawing, so the film has nothing to show there."""
    if 'case' in _C: return _C['case']
    import door as DR
    b = cv2.imread("/home/claude/e06g/bv/020.png"); ref = DR._ref()
    box = np.zeros(b.shape[:2], bool); box[828:930, 148:252] = True
    m = box & (np.abs(b.astype(int) - ref.astype(int)).max(2) > 40) & ~DR.buyer_mask(b)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(l, [i for i in range(1, n) if st[i, 4] > 300]).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)).astype(np.float32)
    S, (ax, ay), (bx, by) = 1.2, (200, 838), (162, 952)          # his cuff in bv/020 -> his cuff in k12
    Mc = np.float32([[S, 0, bx - S * ax], [0, S, by - S * ay]])
    cw = cv2.warpAffine(b.astype(np.float32), Mc, (1080, 1920), flags=cv2.INTER_LINEAR)
    mw = cv2.GaussianBlur(cv2.warpAffine(m, Mc, (1080, 1920), flags=cv2.INTER_LINEAR), (3, 3), 0)
    _C['case'] = (cw, mw[..., None]); return _C['case']

def frame(film, t):
    """film: the k12 frame at 1080x1920 (before the punch-in)."""
    p, u = plate(film) if 'plate' not in _C else _C['plate']
    o = film.copy(); o[u] = p[u]
    cw, mw = _case(); o = (cw * mw + o.astype(np.float32) * (1 - mw)).astype(np.uint8)
    sv = o[1150:CB[1], 757:805].astype(np.float32)                 # her apron ties past the edge: the clip's darker green
    g = (sv[..., 1] > sv[..., 2] + 6) & (sv[..., 1] > sv[..., 0] + 6)
    sv[g] = np.float32([56, 77, 65])[None] * (sv[g].mean(1, keepdims=True) / 90.0); o[1150:CB[1], 757:805] = sv.astype(np.uint8)
    i = min(38 + int(round((t - 23.9) * 24 * 1.1)), len(FR) - 1)       # signature's last strokes, the flourish by the cut
    rw, aw = key(i)
    a = aw.copy(); a[CB[1]:, CB[0]:] = 0
    a[:, 757:761] *= np.float32([0.85, 0.6, 0.35, 0.1])             # the picture's edge melts into the film's sliver
    a = a[..., None]
    return (rw * a + o.astype(np.float32) * (1 - a)).clip(0, 255).astype(np.uint8)
