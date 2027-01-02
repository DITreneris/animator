"""The ending after the audit of 2 Jan 07:05: 8 he holds the curl, Dad softens, Dad takes it; 9 he pays, the new cardboard comes, bald; 10a Dad puts the saved curl on it; 10b the gag; 10c = 1a."""
import where as WH
import sys; sys.path.insert(0, WH.E); ARG = sys.argv[1:]; sys.argv = ["x"]
import stills6 as T, pluck_move as P, don_curl as C, don_sheet as D, stills4 as S, key as Q, cv2, numpy as np
from functools import lru_cache
W, H, I, E = 1080, 1920, T.I, WH.E; G1 = np.eye(3); SMILE = Q.smiling
@lru_cache(None)
def bald():
    """the star Don's drawing without the curl, the skull closed"""
    q = Q.clean(SMILE()).copy(); al = q[..., 3] > 128; X = [(x, np.nonzero(al[:, x])[0].min()) for x in range(250, 440, 4) if not 312 < x < 406]; u = np.linalg.lstsq(np.float64([[x, y, 1] for x, y in X]), np.float64([-(x * x + y * y) for x, y in X]), rcond=None)[0]; cx, cy = -u[0] / 2, -u[1] / 2; R = (cx * cx + cy * cy - u[2]) ** .5; yy, xx = np.mgrid[0:q.shape[0], 0:q.shape[1]]; d = np.hypot(xx - cx, yy - cy); z = (yy < 120) & (xx > 290) & (xx < 412); q[..., 3] = np.where(z, np.minimum(q[..., 3], np.clip(R + .5 - d, 0, 1) * 255), q[..., 3])
    ink = np.float32((8, 12, 62)); sk = np.median(q[112:118, 300:312, :3].reshape(-1, 3), 0); w = np.clip(R - 5.5 - d, 0, 1)[..., None]; near = z & (d > R - 12) & (xx > 316) & (xx < 350); q[..., :3] = np.where(near[..., None], ink * (1 - w) + sk * w, q[..., :3]); return q
def knees(z=2.05, cx=560, cy=1300, sx=640, sy=900):
    """Don close: his face and the curl in his fingers"""
    c = S.Cam(z * .86, 620, 1430, sx, sy); o = c.room(Q.hall()); q = D.cut(4); k = z; return q, o, k, (sx - 300 * k, sy - 330 * k)
@lru_cache(None)
def parts8():
    """Don without the curl in his fingers, and that curl alone"""
    q = D.raw(4).copy(); q[:319, :140, 3] = 0; return q
def s8c(t):
    """Dad's hand comes, pinches the curl (at .42), and goes up with it"""
    q, o, k, (x, y) = knees(); ez = P.ez; o = I.put(o, C.big(parts8(), k), x, y, 1); c, r = D.curl(); d = ez((t - .50) / .36) * 760; off = np.float32((-.62, -1)) * d; z = np.zeros((400, 400, 4), np.uint8); cu = C.big(c, k * .78); root = np.float32(r) * k * .78; o = P.lay(o, cu, P.T(None, root, (x + 98 * k + off[0], y + 325 * k + off[1]), 1.), G1)
    a = (1 - ez(t / .40)) * 760; off = off + np.float32((-.62, -1)) * a; h, p, s = P.hnd(5); m = h[:, ::-1]; return P.lay(o, m, P.T(None, (m.shape[1] - 1 - p[0], p[1]), (x + 92 * k + off[0], y + 270 * k + off[1]), 1.3, deg=-44), G1)
def s8a(hand=False):
    q, o, k, (x, y) = knees(); o = I.put(o, C.big(q, k), x, y, 1)
    if hand:          # Dad's hand comes from his side, the left, and takes it
        h, p, s = P.hnd(5); m = h[:, ::-1]; to = (x + 92 * k, y + 270 * k); o = P.lay(o, m, P.T(None, (m.shape[1] - 1 - p[0], p[1]), to, 1.3, deg=-44), G1)          # from above, so that his sleeve is seen
    return o
def s8b(): return T.s8b("soft")
def s9b(dy=26):
    """the new one is set down: it has no curl"""
    f = Q.smiling; Q.smiling = bald
    try: return T.s9a(dy)
    finally: Q.smiling = f
def s10a(up=0., lift=0.):
    """the same framing as 1c: the hand now is Dad's, the curl is the one he saved"""
    f = Q.smiling; Q.smiling = bald; h0 = C.hand; C.hand = lambda: (np.zeros((40, 40, 4), np.uint8), (20, 20))
    try: o = C.close()
    finally: Q.smiling = f; C.hand = h0
    k = .76 * 4.4; c = S.Cam(4.4, 207, 1030, 330, 800); ox, oy = (232 - 368 * .76) * 4.4 + c.x, (1760 - 1060 * .76) * 4.4 + c.y; r = np.float32((ox + (331.8 + 30) * k, oy + (86 + 30) * k - up)); q, cp, e = P.lc(); s = k / P.K; o = P.lay(o, q, P.T(None, cp, r, s / 1.2), G1); h, p, sc = P.hnd(5); return P.lay(o, h, P.T(None, p, r + e * s + np.float32((lift * .6, -lift)), sc * s), G1) if lift < 900 else o
if __name__ == "__main__":
    for n, a in (("8a", s8a()), ("8b", s8b()), ("8c", s8a(True)), ("9a", T.s9b()), ("9b", s9b()), ("10a", s10a(26))): cv2.imwrite(E + "st/%s.png" % n, a)
