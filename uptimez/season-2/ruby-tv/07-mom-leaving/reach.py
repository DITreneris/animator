"""One microphone, one long move (Tomas, 30 Dec: "viena judesi padaryti su Ruby ranka ilgesni"): the shelf's take 3, where both hold the one microphone.
Mom draws it to herself: Ruby's two arms get longer, the hands, the watch and the microphone move whole, Mom's own sleeve slips in behind her. Faces, bodies and seats are not touched."""
import cv2, numpy as np
def Z(*p): return [np.int32([(round(340 + x / 2.4), round(1080 + y / 2.4)) for x, y in p])]
UP_ = Z((10, 508), (180, 474), (262, 458), (300, 430), (380, 425), (480, 340), (500, 300), (540, 200), (550, 60), (640, 10), (720, 10), (900, 120), (930, 180), (1190, 292), (1190, 480), (900, 470), (800, 420), (760, 345), (720, 440), (700, 560), (640, 630), (530, 640), (500, 690), (400, 690), (405, 592), (345, 606), (170, 652), (10, 672))
LOW = Z((150, 660), (195, 630), (330, 598), (400, 575), (440, 590), (440, 660), (260, 760), (200, 740))
HER = Z((1068, 350), (1095, 332), (1130, 342), (1180, 398), (1235, 458), (1262, 428), (1600, 428), (1600, 900), (960, 900), (960, 650), (900, 580), (885, 480), (930, 452), (910, 410), (922, 376), (1000, 364), (1080, 392))
X0, X1, C0, C1, L0, L1 = 345, 455, 705, 835, 408, 515
class Reach:
    def __init__(s, l):
        h, w = l.shape[:2]; m = lambda p: cv2.fillPoly(np.zeros((h, w), np.uint8), p, 1) > 0; i = l.astype(int); teal = (i[..., 0] > i[..., 2] + 40) & (i[..., 1] > i[..., 2] + 40); teal[:, 852:] = False
        her = m(HER) & ~teal; u = m(UP_) & ~her; dark = i[..., :3].max(2) < 95; TOP, BOT = {}, {}
        for x in range(X0 - 2, 455):                                                                     # the forearm by its own two outlines
            c = int(1322 - (x - X0) * .22); t = c
            while not dark[t, x]: t -= 1
            y = t
            while dark[y - 1, x] and t - y < 5: y -= 1
            e = c
            while not dark[e, x]: e += 1
            z = e
            while dark[z + 1, x] and z - e < 5: z += 1
            TOP[x], BOT[x] = y, z
        med = lambda D: {x: int(np.median([D.get(k, D[x]) for k in range(x - 6, x + 7)])) for x in D}; TOP, BOT = med(TOP), med(BOT)
        for x in TOP: u[1150:1420, x] = False; u[TOP[x]:BOT[x] + 1, x] = True
        u[:, :X0 - 2] = False; lo = m(LOW) & ~u; cut = lambda k: (l * k[..., None]).astype(np.uint8); s.u, s.lo = cut(u), cut(lo); b = cut(~u & ~lo)
        for x in range(X0, 452): b[TOP[x] - 4:TOP[x] + 24, x] = b[TOP[x] - 6, x]                           # her blouse goes on a little way behind the arm
        for x in range(410, 512): y = np.nonzero(lo[:, x])[0]; y = y[y > 1290].min() if (y > 1290).any() else 0; s.lo[y - 22:y + 1, x] = s.lo[y + 2, x] if y else 0      # and so does the arm that is under the other
        t_ = np.median(l[1215:1230, 740:800].reshape(-1, 4), 0); P = np.int32([(712, 1204), (C1 + 14, 1212), (C1 + 14, 1302), (722, 1262), (692, 1249)]); g = np.zeros_like(l); cv2.fillPoly(g, [P], tuple(int(v) for v in t_)); cv2.line(g, (722, 1262), (C1 + 14, 1302), (22, 16, 30, 255), 6, cv2.LINE_AA); g[:, C1 + 12:] = 0      # the sleeve behind her other hand
        s.u[:, C1:C1 + 12] = l[:, C1:C1 + 12]; s.u[:1195, C1:C1 + 12] = 0; near = cv2.dilate(her.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0; near[:1205] = False; near[:, :712] = False; s.u[near] = 0; s.u = s.over(s.u, g); fr = her & (i[..., 1] > i[..., 2] + 12) & (i[..., 0] > i[..., 2] + 12); fr[:, 775:] = False; b[fr] = 0; s.l = l; s.b = b; s.xx, s.yy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    def get(s, d):
        if d < 1: return s.l
        x = s.xx; e = X1 + d; q = np.where(x < X0, x, np.where(x < e, X0 + (x - X0) * (X1 - X0) / (X1 - X0 + d), np.where(x < C0 + d, x - d, np.where(x < C1, C1 - (C1 - x) * (C1 - C0) / (C1 - C0 - d), x))))
        k = np.where(x < L0, x, L0 + (x - L0) * (L1 - L0) / (L1 - L0 + d + 5)); k = np.where(x > L1 + d + 12, -9, np.minimum(k, 507)); W = lambda im, mx: cv2.remap(im, mx.astype(np.float32), s.yy, cv2.INTER_LINEAR); o = s.over(W(s.u, q), W(s.lo, k)); return s.over(o, s.b, mom=True)
    def over(s, a, b, mom=False):
        """premultiplied; mom: her body lies over the sleeve, Ruby's blouse under the arm"""
        f = lambda t, u: (t + u * (1 - t[..., 3:] / 255.)).clip(0, 255).astype(np.uint8)
        if not mom: return f(a, b)
        o = f(a, b); o[:, 640:] = f(b[:, 640:], a[:, 640:]); return o
