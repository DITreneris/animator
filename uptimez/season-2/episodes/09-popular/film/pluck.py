"""The ending, proposal (Tomas's eight drawings, 12:19): Dad straightens Don's curl, it comes off; he looks at it; he sticks it back, crooked; Don straightens it = the film's first picture."""
import where as WH
import sys; sys.path.insert(0, WH.E); import don_curl as C, don_sheet as D, dad_hand as A, stills4 as S, key as Q, cv2, numpy as np
from functools import lru_cache
W, H = 1080, 1920; kd = 790 / 1078.; Z = 4.4; K = kd * Z; CX, CY = 247, 58; AX, AY = 520, 690; ROOT = (196, 106)
@lru_cache(None)
def panel(n):
    """one of his drawings: the hand alone (no head, no number), hair kept apart"""
    i = cv2.imread((WH.E + "sheets/curl_hands.jpg")); c, r = (n - 1) % 4, (n - 1) // 4; x, y = (30, 668, 1306, 1944)[c], (30, 743)[r]; p = i[y:y + 676, x:x + 602].copy(); p[:70, :70] = p[90, 20]
    f = p.astype(np.float32); ex = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), .7); a = np.clip((150 - ex) / 110., 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 6); q = np.dstack([f, a * 255]); k, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(a > .2)); j = l[:, -1][l[:, -1] > 0]; best = l[150:420, -2]; best = np.bincount(best[best > 0]).argmax() if (best > 0).any() else np.bincount(j).argmax(); q[..., 3] *= cv2.dilate(np.uint8(l == best), np.ones((3, 3), np.uint8)); sk = np.clip((q[..., :3].min(2) - 110) / 40., 0, 1)[..., None]; q[..., :3] = np.clip(q[..., :3] * (1 - sk) + q[..., :3] * (np.float32((168, 194, 236)) / np.float32((170, 203, 252))) * sk, 0, 255); return np.uint8(q)          # Dad's own skin
@lru_cache(None)
def bald():
    """Don at his phone, the curl gone: the skull's own line closes the place"""
    q = D.raw(1).copy(); m = q[..., 3] > 128; P = [(x, np.nonzero(m[:, x])[0].min()) for x in range(110, 300, 4) if not 176 < x < 262]; A_ = np.float64([[x, y, 1] for x, y in P]); b = np.float64([-(x * x + y * y) for x, y in P]); u = np.linalg.lstsq(A_, b, rcond=None)[0]; cx, cy = -u[0] / 2, -u[1] / 2; R = (cx * cx + cy * cy - u[2]) ** .5; print("skull", round(cx), round(cy), round(R), "worst", round(max(abs(np.hypot(x - cx, y - cy) - R) for x, y in P), 1))
    yy, xx = np.mgrid[0:q.shape[0], 0:q.shape[1]]; d = np.hypot(xx - cx, yy - cy); z = (xx > 150) & (xx < 272) & (yy < 125); q[..., 3] = np.where(z, np.minimum(q[..., 3], np.clip(R + .5 - d, 0, 1) * 255), q[..., 3]); ink = np.median(q[100:104, 192:199, :3].reshape(-1, 3), 0); skin = np.median(q[128:134, 190:215, :3].reshape(-1, 3), 0); w = np.clip(R - 5.8 - d, 0, 1)[..., None]; near = z & (d > R - 12) & (xx > 176) & (xx < 220); q[..., :3] = np.where(near[..., None], ink * (1 - w) + skin * w, q[..., :3]); return q
def room():
    c = S.Cam(Z, 592 - 258 * kd + CX * kd, 1768 - 1078 * kd + CY * kd, AX - 34, AY); o = c.room(Q.hall()); f = cv2.GaussianBlur(o, (0, 0), 3).astype(np.float32); return np.uint8(np.clip(o + 1.2 * (o - f), 0, 255))
def lay(o, q, M): a = q[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([q[..., :3] * a, a]), np.float32(M), (W, H), flags=cv2.INTER_CUBIC); al = np.clip(w[..., 3:], 0, 1); return np.uint8(np.clip(o * (1 - al) + w[..., :3], 0, 255))
def at(q, p, to, s, deg=0): M = cv2.getRotationMatrix2D((float(p[0]), float(p[1])), deg, s); M[:, 2] += (to[0] - p[0], to[1] - p[1]); return M
def scr(x, y): return AX + (x - CX) * K, AY + (y - CY) * K
def head(o, hair=True): q = D.raw(1) if hair else bald(); return lay(o, C.big(q[:600], K), [[1, 0, AX - CX * K], [0, 1, AY - CY * K]])
def curl(o, to, deg=0): q, r = D.curl(); k = K / 1.; return lay(o, C.big(q, k), at(None, (r[0] * k, r[1] * k), to, 1, deg))
def mark(o, p, r0, r1, n=7):
    for a in np.linspace(-160, -20, n): v = np.float32([np.cos(np.radians(a)), np.sin(np.radians(a))]); cv2.line(o, tuple(np.int32((p + v * r0) * 16).tolist()), tuple(np.int32((p + v * r1) * 16).tolist()), (20, 14, 44), 9, cv2.LINE_AA, 4)
    return o
def board():
    r = np.float32(scr(*ROOT)); S_ = 1.72; o = room()
    a = lay(head(o), panel(2), at(None, (215, 440), (r[0] + 215, r[1] - 235), S_, 0))
    b = lay(head(o), A.hand(), at(None, (201, 577), (AX, AY), .765 * 1.06))
    c = head(o, False); c = mark(c, r + (0, 4), 34, 92); d0 = (70, -190); c = curl(c, r + d0, 0); c = lay(c, A.hand(), at(None, (201, 577), (AX + d0[0], AY + d0[1]), .765 * 1.06))
    h7 = panel(7).copy(); yy, xx = np.mgrid[0:676, 0:602]; h7[..., 3][(yy < 153) | ((yy < 166) & (xx > 284) & (xx < 300))] = 0
    e = head(o, False); m7 = at(None, (293, 215), (700, 560), 1.45, 0); e = lay(e, h7, m7); e = curl(e, (697, 568), 0)
    f = curl(head(o, False), r + (20, 4), -118)          # stuck back in a hurry: it hangs over his forehead
    return [a, b, c, e, f, C.own()]
if __name__ == "__main__":
    B = board(); g = np.full((H, 24, 3), 255, np.uint8); rows = [np.hstack([B[i], g, B[i + 1], g, B[i + 2]]) for i in (0, 3)]; cv2.imwrite((WH.E + "E09_pabaiga_isrove.png"), cv2.resize(np.vstack([rows[0], np.full((24, rows[0].shape[1], 3), 255, np.uint8), rows[1]]), None, fx=.45, fy=.45, interpolation=cv2.INTER_AREA))
