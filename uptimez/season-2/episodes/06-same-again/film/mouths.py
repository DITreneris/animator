# E06 lips: only the mouth changes, taken from the libraries (Don: don_gemini/library_v2/faces/cut, Flora: new_faces_library/flora).
import cv2, numpy as np

DON_LIB = '/home/claude/uptimez/the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut/'
FLO_LIB = '/home/claude/wt-e06/uptimez/season-2/characters/new_faces_library/flora/'


def _main_comp(m, near):
    n, l, st, c = cv2.connectedComponentsWithStats(m.astype(np.uint8))
    if n < 2: return m.astype(bool)
    j = min(range(1, n), key=lambda j: np.hypot(*(c[j] - near)) - st[j, 4] * 0.01)
    return l == j


def don_mouth(i):
    a = cv2.imread(DON_LIB + f'{i}.png', cv2.IMREAD_UNCHANGED)
    m = _main_comp(a[..., 3] > 40, np.array([177, 270]))
    ys, xs = np.nonzero(m); y0, y1, x0, x1 = ys.min() - 3, ys.max() + 4, xs.min() - 3, xs.max() + 4
    c = a[y0:y1, x0:x1].copy(); c[..., 3] = (c[..., 3] * cv2.dilate(m[y0:y1, x0:x1].astype(np.uint8), np.ones((5, 5)))).astype(np.uint8)
    return c, 112.0                                           # rgba, eye spacing in the library


def flora_mouth(i):
    a = cv2.imread(FLO_LIB + f'{i:02d}.png').astype(int)
    box = a[200:290, 90:230]; skin = np.median(a[195:205, 120:200].reshape(-1, 3), 0)
    d = np.abs(box - skin).max(2)
    m = _main_comp(d > 38, np.array([70, 40]))
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)).astype(bool)
    ys, xs = np.nonzero(m)
    y0, y1, x0, x1 = ys.min() - 2, ys.max() + 3, xs.min() - 2, xs.max() + 3
    al = np.clip((d[y0:y1, x0:x1] - 22) / 22, 0, 1) * m[y0:y1, x0:x1]
    c = np.dstack([box[y0:y1, x0:x1], al * 255]).astype(np.uint8)
    return c, 102.0


def erase(img, box, near):
    # only the drawn mouth goes: its own component, filled from the skin around it
    x0, y0, x1, y1 = box; r = img[y0:y1, x0:x1].astype(int)
    ring = np.ones(r.shape[:2], bool); ring[3:-3, 3:-3] = False
    skin = np.median(r[ring], 0)
    m = _main_comp(np.abs(r - skin).max(2) > 40, np.array(near) - [x0, y0])
    m = cv2.dilate(m.astype(np.uint8), np.ones((7, 7), np.uint8))
    full = np.zeros(img.shape[:2], np.uint8); full[y0:y1, x0:x1] = m
    o = img.copy(); o[full > 0] = skin.astype(np.uint8)      # flat cartoon skin, edges softened
    soft = cv2.GaussianBlur(o, (0, 0), 1.2); edge = cv2.dilate(full, np.ones((5, 5), np.uint8)) & ~cv2.erode(full, np.ones((5, 5), np.uint8))
    o[edge > 0] = soft[edge > 0]
    return o, skin


def paste(img, rgba, scale, center, angle=0.0):
    h, w = rgba.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, scale); M[:, 2] += np.array(center) - [w / 2, h / 2]
    H, W = img.shape[:2]
    rgb = cv2.warpAffine(np.ascontiguousarray(rgba[..., :3]), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    al = cv2.warpAffine(rgba[..., 3], M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255
    return (rgb * al + img * (1 - al)).astype(np.uint8)


# per shot: who -> (erase box, eye spacing in the frame, mouth centre, tilt, library ids closed/half/open; None = the frame's own)
SHOTS = {
    'k04': {'don': ((385, 1095, 475, 1158), 64 * 1.35, (428, 1118), 0, (75, 76, None)),
            'flora': ((672, 1102, 735, 1134), 79 * 0.85, (703, 1119), -4, (None, 37, 41))},
}


def mouth(img, shot, who, shape):
    box, eyes, ctr, ang, ids = SHOTS[shot][who]
    i = ids[shape]
    if i is None: return img
    o, _ = erase(img, box, ctr)
    rgba, lib_eyes = (don_mouth if who == 'don' else flora_mouth)(i)
    return paste(o, rgba, eyes / lib_eyes, ctr, ang)
