"""E06 k13: the walking Don keeps ONE head. Runway turned it on frames 27-29 (the earcup jumps up,
an ear grows on the right). Every frame's head is taken out and the take's first head (frame 1:
earcup low on the left, no ear, curl) is laid back on it, moved, scaled and tilted to that frame's head.
His line "Another satisfied customer." is spoken with library mouths (PROUD 76 half, 77 open;
closed = his own smile) on that head. 0 generations."""
import json, cv2, numpy as np
import mouths as MO

D = '/home/claude/e06g/'


_LAST = {}


def skin(a):
    b, g, r = [a[..., i].astype(int) for i in range(3)]
    return (r > 190) & (g > 130) & (g < 215) & (b > 100) & (b < 190) & (r - b > 40)


def head_geo(rgba):
    al = rgba[..., 3] > 100
    ys, xs = np.nonzero(al); top = ys.min()
    s = (skin(rgba) & al).astype(np.uint8); s[top + 230:] = 0           # the head is in the top of the figure
    n, l, st, c = cv2.connectedComponentsWithStats(s)
    j = 1 + int(np.argmax(st[1:, 4]))
    blob = (l == j).astype(np.uint8)
    core = cv2.morphologyEx(blob, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))   # no ear, no hand
    n, l, st, c = cv2.connectedComponentsWithStats(core)
    core = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    ys, xs = np.nonzero(core)
    ctr = np.array([xs.mean(), ys.mean()]); rad = np.sqrt(len(xs) / np.pi)
    if xs.min() <= 2 and 'rad' in _LAST:                               # leaving at the frame's edge: keep his size, find him by his right rim
        rad = _LAST['rad']
        ctr = np.array([xs.max() - rad * 1.02, ys.mean() if ys.max() - ys.min() > rad * 1.6 else _LAST['cy']])
    else:
        _LAST.update(rad=rad, cy=ys.mean())
    return ctr, rad, 0.0, core


def head_region(rgba, ctr, rad, core):
    """the head's own shape: its skin plus the outline round it, the curl above, the earcup at the left"""
    al = rgba[..., 3] > 30
    yy, xx = np.mgrid[0:al.shape[0], 0:al.shape[1]]
    r = np.hypot(xx - ctr[0], yy - ctr[1])
    cs, _ = cv2.findContours(core, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    shape = np.zeros(al.shape, np.uint8); cv2.drawContours(shape, [cv2.convexHull(np.vstack(cs))], -1, 1, -1)
    big = cv2.dilate(shape, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (33, 33))).astype(bool)
    shape = cv2.dilate(shape, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))).astype(bool)
    b_, g_, r_ = [rgba[..., i].astype(int) for i in range(3)]
    line = (rgba[..., :3].max(2) < 120) & ~((b_ > r_ + 15))                # dark outline, not the navy vest
    line = cv2.dilate(line.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)   # with its soft edge
    ring = big & line
    # keep only the outline ring that touches the head (not the hand's or collar's lines)
    n_, l_, st_, _ = cv2.connectedComponentsWithStats((ring | shape).astype(np.uint8))
    lab = l_[shape][0] if shape.any() else 0
    shape = shape | (ring & (l_ == np.bincount(l_[shape]).argmax()))
    curl = (yy < ctr[1] - rad * 0.5) & (r < rad * 2.4) & (np.abs(xx - ctr[0]) < rad * 0.95)
    cup = (r < rad * 1.5) & (xx < ctr[0] - rad * 0.4) & (yy > ctr[1] - rad * 0.4) & (yy < ctr[1] + rad * 0.9)
    cy_ = np.nonzero(core)[0].max()
    shape &= (yy < cy_ + 6) & (r < rad * 1.32)                            # down to the chin's line, no collar, no hand
    return al & (shape | curl | cup)


_CANON = {}


def key27():
    import k13walk as KW
    return KW.key(cv2.imread(KW.FR[26]))


def canon(first):
    if 'h' in _CANON: return _CANON
    ctr, rad, tilt, blob = head_geo(first)
    reg = head_region(first, ctr, rad, blob)
    yy, xx = np.mgrid[0:reg.shape[0], 0:reg.shape[1]]
    near = cv2.dilate(blob, np.ones((9, 9), np.uint8)).astype(bool)
    hand = skin(first) & ~near & (xx > ctr[0] + rad * 0.3) & (yy > ctr[1] + rad * 0.3)
    hand = cv2.dilate(hand.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) & ~near   # his fingers at the collar stay out
    reg &= ~hand
    rr = np.hypot(xx - ctr[0], yy - ctr[1]) / rad
    dk = (first[..., :3].max(2) < 120) & (first[..., 3] > 60)
    cb = np.nonzero(blob)[0].max()
    reg |= dk & (rr > 0.85) & (rr < 1.35) & ~((xx > ctr[0] + rad * 0.3) & (yy > ctr[1] + rad * 0.5)) & ~hand & (yy < cb + 6)   # the whole rim, no gaps
    cs_, _ = cv2.findContours(reg.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    filled = np.zeros(reg.shape, np.uint8); cv2.drawContours(filled, cs_, -1, 1, -1)
    reg = filled.astype(bool) & (first[..., 3] > 0) | (filled.astype(bool) & cv2.erode(filled, np.ones((7, 7), np.uint8)).astype(bool))   # no pin-holes
    h = first.copy()
    a_ = (np.maximum(h[..., 3], 255 * cv2.erode(filled, np.ones((7, 7), np.uint8))) * reg).astype(np.uint8)
    a_ = np.where(cv2.erode(a_, np.ones((3, 3), np.uint8)) > 0, a_, (a_ * (first[..., :3].max(2) < 120)).astype(np.uint8))   # trim the light key fringe, keep the dark rim
    h[..., 3] = cv2.GaussianBlur(a_, (3, 3), 0)
    _CANON.update(h=h, ctr=ctr, rad=rad, tilt=tilt)
    # mouth of the frame-1 head: the smile
    ys, xs = np.nonzero(blob)
    mb = (int(ctr[0] - rad * 0.62), int(ctr[1] + rad * 0.02), int(ctr[0] + rad * 0.75), int(ctr[1] + rad * 0.72))
    _CANON['mbox'] = mb
    _CANON['mctr'] = (ctr[0] + rad * 0.02, ctr[1] + rad * 0.45)
    return _CANON


def head_with_mouth(shape):
    key = ('m', shape)
    if key in _CANON: return _CANON[key]
    C = _CANON; h = C['h'].copy()
    if shape:                                                          # 1 half, 2 open: PROUD 76 / 77 from the library
        rgb = np.ascontiguousarray(h[..., :3])
        o = rgb.copy(); x0, y0, x1, y1 = C['mbox']
        reg_ = o[y0:y1, x0:x1].astype(int); sk_ = np.median(reg_[reg_.max(2) > 150], 0)
        dark = (reg_.max(2) < 170) | (np.abs(reg_ - sk_).max(2) > 45)            # the whole smile, both dimples
        ys_, xs_ = np.nonzero(dark); mc = (x0 + xs_.mean(), y0 + ys_.mean() + 2)   # the library mouth sits where the smile was
        full_ = np.zeros(o.shape[:2], np.uint8); full_[y0:y1, x0:x1] = cv2.dilate(dark.astype(np.uint8), np.ones((7, 7), np.uint8))
        o = cv2.inpaint(o, full_, 6, cv2.INPAINT_TELEA)
        rgba, lib_eyes = MO.don_mouth(76 if shape == 1 else 82)   # capped at half (77 under shut eyes read as a yawn); 2 -> the other half, 82
        o = MO.paste(o, rgba, C['rad'] * 0.62 / lib_eyes * 1.1, mc)
        h[..., :3] = o
    _CANON[key] = h
    return h


VIS = json.load(open(D + 'e06_visemes.json'))['24.9']


def shape_at(t):
    if not (VIS['start'] <= t < VIS['end']): return 0
    seq = list(VIS['seq'])
    for j in range(2, len(seq)):
        if seq[j] == seq[j - 1] == seq[j - 2]: seq[j] = 2 if seq[j] == 1 else 1
    return seq[min(len(seq) - 1, int((t - VIS['start']) * 15))]


def fix(rgba, first, t):
    C = canon(first)
    ctr, rad, tilt, blob = head_geo(rgba)
    reg = head_region(rgba, ctr, rad, blob)
    yy, xx = np.mgrid[0:rgba.shape[0], 0:rgba.shape[1]]
    r = np.hypot(xx - ctr[0], yy - ctr[1])
    b_, g_, r_ = [rgba[..., i].astype(int) for i in range(3)]
    cloth = ((b_ > r_ + 15) & (b_ < 140)) | ((rgba[..., :3].min(2) > 205) & (r_ - b_ < 25) & (r > rad * 1.0))   # navy vest, white shirt
    ear = (rgba[..., 3] > 30) & (r < rad * np.where(xx > ctr[0], 1.45, 1.45)) & (yy < ctr[1] + rad * 0.55) & ~cloth
    sk = skin(rgba) & (rgba[..., 3] > 100)
    ear |= (rgba[..., 3] > 30) & (xx > ctr[0] + rad * 0.2) & (r < rad * 1.75) & (yy < ctr[1] + rad * 1.05) & ~sk & ~cloth   # old rim, right
    has_ear = (sk & (xx > ctr[0] + rad * 1.05) & (np.abs(yy - ctr[1]) < rad * 0.5)).sum() > 25   # only frames 28+ grew one
    if has_ear:
        ear |= (rgba[..., 3] > 30) & (xx > ctr[0] + rad * 0.5) & (r < rad * 1.9) & (yy > ctr[1] - rad * 0.9) & (yy < ctr[1] + rad * 0.7) & ~cloth & ~sk   # its outline
        ear |= sk & (xx > ctr[0] + rad * 0.8) & (r < rad * 1.7) & (yy > ctr[1] - rad * 0.6) & (yy < ctr[1] + rad * 0.7)   # the ear itself   # old earcup, grown ear, outline bits
    ear |= (rgba[..., 3] > 30) & (yy < ctr[1] - rad * 0.3) & (r < rad * 2.4) & (np.abs(xx - ctr[0]) < rad * 1.4)   # the old curl
    nearh = cv2.dilate(blob, np.ones((13, 13), np.uint8)).astype(bool)
    hand = sk & ~nearh & (yy > ctr[1] + rad * 0.72)
    protect = cv2.dilate(hand.astype(np.uint8), np.ones((11, 11), np.uint8)).astype(bool)   # his hand at the collar, outline too
    ear &= ~protect; reg = reg & ~protect
    o = rgba.copy(); o[..., 3][reg | ear] = 0
    h = head_with_mouth(shape_at(t))
    M = cv2.getRotationMatrix2D(tuple(map(float, C['ctr'])), 0.0, rad / C['rad'])   # no tilt: Runway's curl leans, the face stays upright
    M[:, 2] += ctr - C['ctr']
    W, H = rgba.shape[1], rgba.shape[0]
    hrgb = cv2.warpAffine(np.ascontiguousarray(h[..., :3]), M, (W, H), flags=cv2.INTER_CUBIC)
    ha = cv2.warpAffine(h[..., 3], M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255
    gone = (reg | ear) & (ha[..., 0] < 0.5) & (yy > ctr[1] + rad * 0.35) & ((xx < ctr[0] + rad * 0.3) | (yy > ctr[1] + rad * 0.8))   # beside the neck: what the old head left uncovered
    if gone.any():                                                     # is shoulder and collar, filled from around it
        base = np.ascontiguousarray(o[..., :3]); keep = (o[..., 3] > 128) & ~gone
        fillsrc = base.copy(); fillsrc[~keep] = 0
        o[..., :3] = np.where(gone[..., None], cv2.inpaint(fillsrc, (~keep & (np.hypot(xx - ctr[0], yy - ctr[1]) < rad * 2)).astype(np.uint8), 5, cv2.INPAINT_TELEA), o[..., :3])
        o[..., 3][gone] = 255
    oa = o[..., 3:].astype(np.float32) / 255
    rgb = hrgb * ha + o[..., :3] * (1 - ha)
    a = ha + oa * (1 - ha)
    return np.dstack([rgb, a * 255]).astype(np.uint8)
