"""The Client speaks with his curious face: his own open mouth (from the surprised one), smaller, over the closed line. Adds faces say_A, say_O, say_C to client_p5.F"""
import cv2, numpy as np, client_p5 as CP
S, C = CP.F["surprise"], CP.F["curious"]
def mouth():
    x0, y0, x1, y1 = 1196, 470, 1310, 600; q = S[y0:y1, x0:x1, :3]; sk = np.median(q[40:90, 90:104].reshape(-1, 3), 0); d = np.uint8(np.abs(q - sk).max(2) > 40); d[:, :12] = 0; d[118:] = 0; n, l, s, _ = cv2.connectedComponentsWithStats(d); m = np.uint8(l == 1 + s[1:, 4].argmax()); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, c, -1, 1, -1); ys, xs = np.nonzero(m); return S[y0:y1, x0:x1, :3], cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8), (xs.mean(), (ys.min() + ys.max()) / 2)
Q, MK, CT = mouth()
def bare():
    p = np.uint8(np.clip(C[..., :3], 0, 255)); x0, y0, x1, y1 = 1190, 478, 1325, 548; b = p[y0:y1, x0:x1]; g = b.astype(int); m = np.uint8(g.sum(2) < np.median(g.sum(2)) - 60); m = cv2.dilate(m, np.ones((7, 7), np.uint8)); m[:, :3] = 0; r = p.copy(); r[y0:y1, x0:x1] = cv2.inpaint(b, m, 5, cv2.INPAINT_TELEA); return r
B = bare()
SIZE = dict(say_A=(.78, .62), say_O=(.55, .52), say_C=(.72, .34))
def face(n, ky=1.):
    """his mouth n, opened ky times as far -> its name in CP.F"""
    ky = round(ky / .04) * .04; key_ = n if abs(ky - 1) < .01 else "%s_%.2f" % (n, ky)
    if key_ not in CP.F:
        sx, sy = SIZE[n]; sy *= ky; M = np.float32([[sx, 0, 1256 - CT[0] * sx], [0, sy, 512 - CT[1] * sy]]); w = cv2.warpAffine(Q * MK[..., None], M, B.shape[1::-1], flags=cv2.INTER_AREA); a = cv2.warpAffine(MK, M, B.shape[1::-1], flags=cv2.INTER_AREA)[..., None]; o = C.copy(); o[..., :3] = B * (1 - a) + w; o[..., :3] = np.where(C[..., 3:] > 250, o[..., :3], C[..., :3]); CP.F[key_] = o
    return key_
for n in SIZE: face(n)
