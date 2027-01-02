# E06 k02: Flora from his Gemini clip on green (gemini_generated_video_1871f132.mp4, 31 Dec; 1280x720, 24 fps, 10 s),
# made from gem_green/v2/k02_flora_green.png. She sighs and drops her hands on "anymore".
# The clip sits on our green picture (ECC 0.997, identity at 2/3 scale), so clip -> film is
# X = 330 + (1.5 x - 335) / 1.7363, Y = 840 + 1.5 y / 1.7363 (the cut box and scale of the green picture).
import cv2, numpy as np, glob
D = "/home/claude/e06g/"
FR = sorted(glob.glob(D + "gem_green/k02clip/f*.png"))          # 240 frames
S = 1.5 / 1.7363
M = np.float32([[S, 0, 330 - 335 / 1.7363], [0, S, 840]])
_C = {}

def key(i):
    if i in _C: return _C[i]
    im = cv2.imread(FR[i]); f = im.astype(np.float32)
    gd = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), 1.2)
    a = np.clip(1 - (gd - 60) / 40, 0, 1)                              # her apron is green too (gd ~45): cut only real screen
    a[(a < 0.7) & (f.min(2) > 110)] = 0                                # the fading edge of her sigh puffs: no green ghost
    n, l, st, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8))
    keep = np.isin(l, [j for j in range(1, n) if st[j, 4] > 3000]).astype(np.uint8)
    inv = (1 - keep).astype(np.uint8); n2, l2, st2, cen = cv2.connectedComponentsWithStats(inv)
    outer = set(np.unique(np.r_[l2[0], l2[-1], l2[:, 0], l2[:, -1]]))
    inner = np.isin(l2, [j for j in range(1, n2) if j not in outer and st2[j, 4] < 1500])   # specks only; gaps by her arms are real
    a = np.where(inner, 1.0, a * keep)
    f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 12)
    rw = cv2.warpAffine(f, M, (1080, 1920), flags=cv2.INTER_LINEAR)
    aw = cv2.warpAffine(a, M, (1080, 1920), flags=cv2.INTER_LINEAR)
    _C[i] = (rw, aw)
    ints = [k for k in _C if isinstance(k, int)]
    if len(ints) > 6: _C.pop(ints[0])
    return _C[i]

def clip_time(t):
    return max(0.0, t - 0.85)            # the hands drop (clip 0.95-1.6 s) lands on "anymore" (film 1.8-2.45 s)

def frame(film, ref, oldmask, t):
    o = film.copy(); o[oldmask] = ref[oldmask]
    rw, aw = key(min(int(round(clip_time(t) * 24)), len(FR) - 1))
    a = aw[..., None]
    return (rw * a + o.astype(np.float32) * (1 - a)).clip(0, 255).astype(np.uint8)

def oldmask(film):
    """Her old drawing in the wide frame: the part unlike the empty set, as one piece, a little wider."""
    if 'old' in _C: return _C['old']
    import door as DR
    ref = DR._ref()
    d = (np.abs(film.astype(int) - ref.astype(int)).max(2) > 35).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(d)
    i = [j for j in range(1, n) if 380 < st[j, 0] < 450 and st[j, 4] > 50000][0]
    m = cv2.dilate((l == i).astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool)
    _C['old'] = (m, ref); return _C['old']


# ---- her mouth: our voice decides it (the take's own mouth says other things) ----
import lips as LP, mouths as MO
LP.CFG[99] = (99, 'flora', (590, 1000, 830, 1230), 80, 0, True)      # shot 99: never picked up by LP.apply

def mouth(img, t, ref_img):
    """Erase the take's mouth and lay ours: her lips shut outside the line, the library round on its vowels."""
    if 99 not in LP._REF: LP._setup(99, ref_img)
    R = LP._REF[99]; x0, y0, x1, y1 = R['box']
    area = cv2.cvtColor(img[max(0, y0 - 120):y1 + 120, :], cv2.COLOR_BGR2GRAY)
    res = cv2.matchTemplate(area, R['tmpl'], cv2.TM_CCOEFF_NORMED); _, _, _, ml = cv2.minMaxLoc(res)
    dx, dy = ml[0] - x0, max(0, y0 - 120) + ml[1] - y0
    s = LP.shape_at(0.7, t) if LP.VIS and str(0.7) in LP.VIS else None
    s = 0 if s is None else s
    i = LP.FLO_IDS[s]
    e = R['ebox']; eb = (int(e[0] + dx - 16), int(e[1] + dy - 10), int(e[2] + dx + 16), int(e[3] + dy + 30))   # her sigh opens wider
    jy = LP.jaw(0.7, t) * 1.3                                         # her jaw follows our take through the whole line
    ctr = (R['ctr'][0] + dx, R['ctr'][1] + dy + jy)
    o, _ = MO.erase(img, eb, (ctr[0], ctr[1] + 10))
    if i is None: rgba, sc = R['own_rgba'], 1.0
    else:
        rgba, le = MO.flora_mouth(i); sc = R['eyes'] / le * 0.85
        if i == 37 and s == 2: sc *= 1.6                                  # her open: the same red round, wider (31 Dec)
    return MO.paste(o, rgba, sc, ctr)
