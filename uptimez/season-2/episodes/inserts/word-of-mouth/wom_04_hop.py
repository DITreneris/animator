"""The Official Photo: "That's not me!": the wig hops on a lie. Clip 54c frame n with its hair lifted off; the bald head under it is the clip's own (frame 199)."""
import cv2, numpy as np
import wom_04_cain_clip as C
EL = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
def parts(n, dx=112, dy=5, side=(367, 562), eye=None):
    """(the man without his wig, the wig), both 720x1280."""
    c = C.cut(n); f = c[..., :3]; hi, lo = f.max(2), f.min(2); m = np.uint8((hi > 105) & (hi - lo < 62) & (f[..., 0] >= f[..., 2] - 4) & (c[..., 3] > 200)); m[705:] = 0
    k, l, s, ct = cv2.connectedComponentsWithStats(m); sd = lambda i: ct[i][0] < side[0] or ct[i][0] > side[1]; m = np.uint8(np.isin(l, [i for i in range(1, k) if s[i, 4] > 60 and (s[i, 1] < 540 or sd(i))])); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, EL(9))
    skin = np.uint8((f[..., 2] - f[..., 0] > 50) & (hi > 110)); w = c.copy(); a = cv2.dilate(m, EL(13)); a[cv2.dilate(skin, np.ones((3, 3), np.uint8)) > 0] = 0; a = cv2.morphologyEx(a, cv2.MORPH_OPEN, EL(5)); w[..., 3] *= cv2.GaussianBlur(np.float32(a), (0, 0), .8)
    off = cv2.dilate(m, EL(19)); off[720:] = 0; off = cv2.GaussianBlur(np.float32(off), (0, 0), 1.)[..., None]; b = cv2.warpAffine(C.cut(199), np.float32([[1, 0, dx], [0, 1, dy]]), (720, 1280)); g = lambda i: np.dstack([i[..., :3] * i[..., 3:] / 255., i[..., 3:]])
    if eye: x0, y0, x1, y1 = eye; b[y0:y1, x0:x1, :3] = np.median(b[y0 - 24:y0 - 12, x0 + 40:x1 - 40, :3].reshape(-1, 3), 0)          # the other frame's eye and brow: skin
    p = g(c) * (1 - off) + g(b) * off; p[..., :3] /= np.maximum(p[..., 3:] / 255., .004); return p, w
def hop(n, up, rot=-7, dx=0):
    p, w = parts(n); g = lambda i: np.dstack([i[..., :3] * i[..., 3:] / 255., i[..., 3:]]); M = cv2.getRotationMatrix2D((460, 560), rot, 1); M[:, 2] += dx, -up; w = cv2.warpAffine(g(w), M, (720, 1280), flags=cv2.INTER_CUBIC).clip(0, 255); o = g(p) * (1 - w[..., 3:] / 255.) + w; o[..., :3] /= np.maximum(o[..., 3:] / 255., .004); return o
def press(n, sy, rot=0., up=0.):
    """before it flies (frames 168-178, he is turned to Vale): the wig pressed to his head by sy, rocked by rot; the bald head is under it."""
    p, w = parts(n, 8, 5, (268, 452), (270, 572, 478, 695)); g = lambda i: np.dstack([i[..., :3] * i[..., 3:] / 255., i[..., 3:]]); M = np.vstack([cv2.getRotationMatrix2D((350, 585), rot, 1), [0, 0, 1]]) @ np.float64([[1 + (1 - sy) * .35, 0, -350 * (1 - sy) * .35], [0, sy, 585 * (1 - sy) - up], [0, 0, 1]]); w = cv2.warpAffine(g(w), M[:2], (720, 1280), flags=cv2.INTER_CUBIC).clip(0, 255); o = g(p) * (1 - w[..., 3:] / 255.) + w; o[..., :3] /= np.maximum(o[..., 3:] / 255., .004); return o
