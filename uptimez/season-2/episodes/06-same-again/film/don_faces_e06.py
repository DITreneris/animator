# E06 (Tomas, 2 Jan, pick A: "Don is a stick"): Don's eyes and brows change with the beat, taken from his Gemini faces
# library (library_v2/faces/cut). The painted eyes and brows are inpainted away from the head's own skin, the library's
# go on, scaled by eye spacing. The mouth stays the painting's (or the lip sync's) unless the beat says 'full'.
# Nothing during a CHIK's hold (6.5, 9.8, 13.8 + 0.5 s). Applied on the film-size frame, coordinates measured at 1080.
import cv2, numpy as np
LIB = '/home/claude/uptimez/the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut/'

# shot: (eye left (x, y), eye right (x, y)) in the 1080 frame, measured with life.find_eyes on the master
EYES = {4: ((528, 742), (622, 742)), 5: ((524, 746), (624, 754)), 7: ((658, 746), (768, 752)), 8: ((405, 1072), (470, 1076))}
# (shot, t0, t1, face id, 'upper' | 'full')
BEATS = [
    (4, 4.10, 5.40, 75, 'upper'),   # "With FIND, they line up!": PROUD, heavy lids, sure of himself
    (4, 5.40, 6.50, 75, 'full'),    # "They droop.": he only smiles
    (5, 7.00, 8.45, 81, 'upper'),   # "Your shop on every phone!": INVESTOR, one brow up
    (5, 8.45, 9.80, 81, 'full'),    # "They get spots.": the smug closed smile
    (7, 11.25, 12.62, 98, 'upper'), # "Customers everywhere!": PLEASED UP, brows up, big eyes
    (8, 14.30, 14.60, 115, 'full'), # after the sleeve's CHIK: DOUBLE TAKE
    (8, 14.60, 16.35, 87, 'upper'), # "Sign, and they never stop coming.": SCHEMING Q
    (8, 16.35, 16.60, 87, 'full'),
]
_C = {}


def _lib(i):
    """library face i: rgba, its two eye centres, the row that splits eyes+brows from the mouth"""
    if i in _C: return _C[i]
    a = cv2.imread(LIB + f'{i}.png', -1); al = a[..., 3] > 40
    dark = al & (a[..., :3].max(2) < 120)
    n, l, st, c = cv2.connectedComponentsWithStats(cv2.dilate(dark.astype(np.uint8), np.ones((3, 3), np.uint8)))
    comps = [j for j in range(1, n) if st[j, 4] > 30]
    mouth = max(comps, key=lambda j: c[j][1])                    # the lowest piece is the mouth
    split = st[mouth, 1] - 4
    # the eyes: white discs inside rings, above the split
    wh = (al & (a[..., :3].min(2) > 200)).astype(np.uint8); wh[split:] = 0
    n2, l2, st2, c2 = cv2.connectedComponentsWithStats(wh)
    big = sorted([j for j in range(1, n2) if st2[j, 4] > 80], key=lambda j: -st2[j, 4])[:2]
    if len(big) == 2: e = sorted([tuple(c2[j]) for j in big])
    else:                                                        # lids so heavy there is little white: the rings' pieces
        up = [j for j in comps if j != mouth and c[j][1] > st[mouth, 1] * 0.25]
        xs = sorted(up, key=lambda j: c[j][0]); e = [tuple(c[xs[0]]), tuple(c[xs[-1]])]
    _C[i] = (a, e, split); return _C[i]


def _skin(img, p0, p1, sp):
    """the head's own skin: median just below the eyes, between them"""
    cx, cy = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    r = img[int(cy - .05 * sp):int(cy + .05 * sp), int(cx - .08 * sp):int(cx + .08 * sp)].reshape(-1, 3)   # the gap between the eyes
    return np.median(r, 0)


def face(img, k, t, scale=1.0):
    """scale = W / 1080"""
    b = next((q for q in BEATS if q[0] == k and q[1] <= t < q[2]), None)
    if b is None: return img
    _, _, _, fid, mode = b
    p0, p1 = [np.float32(p) * scale for p in EYES[k]]; sp = float(p1[0] - p0[0])
    skin = _skin(img, p0, p1, sp)
    # what goes: eyes and brows (and the mouth for 'full'): pixels off the skin inside the face's oval
    cx, cy = (p0 + p1) / 2; H, W = img.shape[:2]
    reg = np.zeros((H, W), np.uint8)
    cv2.ellipse(reg, (int(cx), int(cy - .10 * sp)), (int(1.12 * sp), int(.74 * sp)), 0, 0, 360, 1, -1)   # eyes measured by their whites: the rings reach lower
    if mode == 'full': cv2.ellipse(reg, (int(cx), int(cy + .80 * sp)), (int(.95 * sp), int(.45 * sp)), 0, 0, 360, 1, -1)   # the painted smile sits low (k08: +0.85 eye spacing)
    f = img.astype(int); off = (((skin - f).max(2) > 8) | (f.min(2) > 215)).astype(np.uint8) & reg   # darker than the skin (soft old lines too) or the eye whites; the shine is lighter and stays
    off = cv2.dilate(off, np.ones((11, 11), np.uint8)) & reg
    o = img.copy(); o[off > 0] = skin.astype(np.uint8)                  # flat skin (the heads are flat cartoon skin below the shine)
    soft = cv2.GaussianBlur(o, (0, 0), 1.5); ring = cv2.dilate(off, np.ones((5, 5), np.uint8)) - cv2.erode(off, np.ones((5, 5), np.uint8)); o[ring > 0] = soft[ring > 0]
    # the library's features, by eye spacing, eye centres on eye centres
    a, e, split = _lib(fid); ls = e[1][0] - e[0][0]; z = sp / ls
    src = a.copy()
    if mode == 'upper': src[split:, :, 3] = 0
    lc = np.float32([(e[0][0] + e[1][0]) / 2, (e[0][1] + e[1][1]) / 2])
    M = np.float32([[z, 0, cx - z * lc[0]], [0, z, cy - z * lc[1]]])
    rgb = cv2.warpAffine(np.ascontiguousarray(src[..., :3]), M, (W, H), flags=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    al = cv2.warpAffine(src[..., 3], M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255
    return (rgb * al + o * (1 - al)).clip(0, 255).astype(np.uint8)
