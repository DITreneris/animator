# E06 k04: Don and Flora from his green clip (gemini_generated_video_ccd3b877.mp4, 31 Dec; 1280x720, 24 fps), made
# from his green picture of our k04 waist frame. Don points at the street, Flora rolls her eyes, scissors by his mic.
# The take's first second (frames 0-25) is not used: a smeared hand, a point at his own chest, a hand at the ear.
# Works in the wide frame (1080x1920, before the waist crop), so the window's passer is still pasted after it.
# Behind the old figures: the empty set (door._ref, the same camera). Lips: the library's, tracked on the clip.
import cv2, numpy as np, glob, sys
sys.path.insert(0, "/home/claude/repo/uptimez/src")
import door as DR, lips as LP, mouths as MO
D = "/home/claude/e06g/"
FR = sorted(glob.glob(D + "gem_green/k04/f*.png"))             # 240 frames
X0, Y0, CW = 40, 560, 740; S = 1080 / CW                          # the waist crop (CROP_B)
# clip (1280x720) -> green 16:9 (x1.5) -> waist frame 1080 ((X-656)/0.5625) -> wide frame (/S + crop origin)
def _m(k):
    a = k / 0.5625 / S
    return np.float32([[a, 0, -656 / 0.5625 / S + X0], [0, a, Y0]])
M = _m(1.5); MG = _m(1.0)
START, T0 = 26, 4.1
# k04 (A), 31 Dec: from this take only Flora's head (her eye roll); Don, her arm and the scissors stay the film's.
# Her head in the take: x >= 729, y <= 333 (take pixels), faded out over the neck (y 313-333).
HX, HY, HF = 712, 333, 20
_C = {}

def key(i):
    if i in _C: return _C[i]
    f = cv2.imread(FR[i]).astype(np.float32)
    gd = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), 1.2)
    a = np.clip(1 - (gd - 60) / 40, 0, 1)                            # her apron is green too: cut only the real screen
    n, l, st, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8))
    keep = np.isin(l, [j for j in range(1, n) if st[j, 4] > 4000]).astype(np.uint8)
    inv = (1 - keep).astype(np.uint8); n2, l2, st2, _ = cv2.connectedComponentsWithStats(inv)
    outer = set(np.unique(np.r_[l2[0], l2[-1], l2[:, 0], l2[:, -1]]))
    small = np.isin(l2, [j for j in range(1, n2) if st2[j, 4] < 1500 and j not in outer]).astype(np.uint8)
    solid = keep | small
    a = a * solid
    a = np.where(solid > 0, np.maximum(a, (cv2.erode(solid, np.ones((5, 5), np.uint8)) > 0).astype(np.float32)), 0)
    f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 12)
    _C[i] = (cv2.warpAffine(f, M, (1080, 1920)), cv2.warpAffine(a, M, (1080, 1920)))
    ints = [k for k in _C if isinstance(k, int)]
    if len(ints) > 6: _C.pop(ints[0])
    return _C[i]

def idx(t): return min(START + int((t - T0) * 24), len(FR) - 1)

def _region():
    if 'R' in _C: return _C['R']
    r = np.zeros((720, 1280), np.float32); r[:275, HX:] = 1; r[275:HY, 729:] = 1   # below 275 her scissors' blades stay the film's
    r[HY - HF:HY, HX:] *= np.linspace(1, 0, HF, dtype=np.float32)[:, None]
    _C['R'] = cv2.warpAffine(r, M, (1080, 1920)); return _C['R']

def plate_mask():
    """her old head (his green picture, the same region), to be filled from the empty set where the take's head is not"""
    if 'u' in _C: return _C['u']
    g = cv2.resize(cv2.imread(D + "gem_green/k04/green.png"), (1920, 1080)).astype(np.int16)
    m = ((g[..., 1] - np.maximum(g[..., 0], g[..., 2])) < 60).astype(np.uint8)
    m[:, :int(HX * 1.5)] = 0; m[int((HY - HF) * 1.5):] = 0
    u = cv2.warpAffine(m, MG, (1080, 1920), flags=cv2.INTER_NEAREST)
    u = cv2.dilate(u, np.ones((9, 9), np.uint8)).astype(bool)
    _C['u'] = u & (cv2.erode((_region() > 0.99).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)   # never at the region's edge
    return _C['u']

def frame(film, t):
    """film: the k04 wide frame (1080x1920), before the window paste, lips and the waist crop."""
    u = plate_mask(); o = film.copy(); o[u] = DR._ref()[u]
    rw, aw = key(idx(t)); a = (aw * _region())[..., None]
    return (rw * a + o.astype(np.float32) * (1 - a)).clip(0, 255).astype(np.uint8)

# lips: (line start, speaker, head box in the wide frame, eye spacing, library ids for shut / half / open)
SPK = {5.84: ('flora', (610, 1000, 800, 1180), 79, (None, 37, 37))}

def mouths(img, t):
    import json
    if LP.VIS is None: LP.VIS = json.load(open(D + 'e06_visemes.json'))
    for t0, (who, box, eyes, ids) in SPK.items():
        key_ = 100 + int(t0 * 10)
        if key_ not in LP._REF:                                        # set up on a clip frame with the mouth shut
            ref = frame(DR._ref().copy(), T0 + (8 if who == 'flora' else 1) / 24)
            LP.CFG[key_] = (-1, who, box, eyes, 0, True)   # shot -1: lips.apply never runs it
            LP._setup(key_, ref)
        R = LP._REF[key_]; x0, y0, x1, y1 = R['box']
        sy = max(0, y0 - 120); area = cv2.cvtColor(img[sy:y1 + 120], cv2.COLOR_BGR2GRAY)
        res = cv2.matchTemplate(area, R['tmpl'], cv2.TM_CCOEFF_NORMED); _, _, _, ml = cv2.minMaxLoc(res)
        dx, dy = ml[0] - x0, sy + ml[1] - y0
        s = LP.shape_at(t0, t); s = 0 if s is None else s
        i = ids[s]
        if t0 == 4.13 and s == 1 and int((t - LP.VIS[str(t0)]['start']) * 15) % 2: i = 82
        e = R['ebox']; eb = (int(e[0] + dx - 18), int(e[1] + dy - 8), int(e[2] + dx + 18), int(e[3] + dy + 12))
        jy = LP.jaw(t0, t) * 1.3                                       # her jaw follows our take through the whole line (as k02)
        ctr = (R['ctr'][0] + dx, R['ctr'][1] + dy + jy)
        o, _ = MO.erase(img, eb, (ctr[0], ctr[1] - jy))
        if i is None: rgba, sc = R['own_rgba'], 1.0
        else:
            rgba, le = (MO.don_mouth if who == 'don' else MO.flora_mouth)(i)
            sc = eyes / le * (1.35 if who == 'don' else 0.85)
            if i == 37 and s == 2: sc *= 1.6                                  # her open: the same red round, wider (31 Dec)
        img = MO.paste(o, rgba, sc, ctr)
    return img


def lips(img, t):
    """Don: the film's own lips (lips.apply without her line); Flora: the library's, tracked on the take's head."""
    cfg = LP.CFG.pop(5.84)
    try: img = LP.apply(img, 4, t)
    finally: LP.CFG[5.84] = cfg
    return mouths(img, t)
