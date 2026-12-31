"""Vote for Her: three covers, the film's own drawings on a plain wall.  python3 cover_vote_v1.py <the film's own arguments> (see wom_vote_film_v1.py)
A  Dad's hand on the money, he looks at you          IT'S A FREE VOTE.
B  the robot loves the wrong singer, Dad sees it     VOTE FOR HER.
C  Sofia in the wind of a fan, Zoe with the coffee   LIKE NORMAL PEOPLE."""
import sys, os
import wom_vote_film_v1 as V, cv2, numpy as np
A_ = list(sys.argv); sys.path.insert(0, os.path.join(V.S.S2, "ruby-tv")); sys.argv = [A_[0], "/tmp", "/tmp", "/tmp"]; import cover_hero_v1 as HC
H, W = 1920, 1080; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers"); HC.OUT = OUT
def wall(c, g, y=1050): Y, X = np.mgrid[0:H, 0:W]; a = np.clip(1 - np.hypot(X - 540, (Y - y) * .9) / 1000, 0, 1)[..., None] ** 1.4 * .85; return np.uint8(np.float32(c) * (1 - a) + np.float32(g) * a)
def over(o, w): return np.uint8((o * (1 - w[..., 3:] / 255) + w[..., :3]).clip(0, 255))
def warp(p, k, x, y): return cv2.warpAffine(p.astype(np.float32), np.float32([[k, 0, x], [0, k, y]]), (W, H), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA).clip(0, 255)
def title(o, *t):
    for s, z, y in t: o = HC.title(np.ascontiguousarray(o), s, size=z, y=y)
    return np.ascontiguousarray(o[..., :3])
def desk(o, y, fy=1.25):                                                                                 # the studio's desk, its empty right part twice (Vale's hands lie on the left)
    t = V.studio("vale", V.S.photo(), "photo")[1441:, 620:]; t = t[:, :-24]; t = np.hstack([t[:, ::-1], t]); k = W / t.shape[1]; t = cv2.resize(t, None, fx=k, fy=fy, interpolation=cv2.INTER_CUBIC)[:, :W]; n = min(len(t), H - y); o[y:y + n] = t[:n]; o[y + n:] = t[n - 1]; return o
def a_():
    k = 1.68; y = 1640; o = desk(wall((92, 40, 22), (170, 92, 44)), y - 6); return title(over(o, warp(V.dadkey(1), k, 555 - 640 * k, y - 627 * k)), ("IT'S A", 170, 372), ("FREE VOTE.", 176, 535))
def tower(n):
    """the money that grows beside him (Tomas's clip of 31 Dec 11:40, its last drawing), off the magenta; n: how many of its rows from the top"""
    c = cv2.imread(os.path.dirname(V.AR[5]) + "/dg2/090.png")[134:720, 886:1192].astype(np.float32); m = cv2.GaussianBlur(np.minimum(c[..., 0], c[..., 2]) - c[..., 1], (0, 0), .7); a = 1 - ((m - 26) / 120).clip(0, 1); a = cv2.erode(a, np.ones((2, 2)))[..., None]
    f = ((c - (1 - a) * np.float32([255, 0, 255])) / np.maximum(a, .1)).clip(0, 255); e = np.minimum(f[..., 0], f[..., 2]) > f[..., 1] + 6; f[e] = f[e].min(1, keepdims=True); return np.dstack([f * a, a * 255])[:n]
def d_():                                                                                                # A, second version: more money, a higher desk; his face and the words as they were
    k = 1.46; y = 1530; o = desk(wall((92, 40, 22), (170, 92, 44)), y - 6, 1.75)
    def stand(o, n, q, x, d=62):
        t = tower(n).copy(); xs = np.where(t[-12, :, 3] > 200)[0]; t[-7:, xs[0]:xs[-1] + 1] = (20, 26, 36, 255); return over(o, warp(t, q, x - t.shape[1] * q / 2, y + d - n * q))
    o = stand(o, 560, 1.22, 905, 10); w = warp(V.dadkey(1), k, 520 - 640 * k, y - 627 * k); q = np.where(w[y + 52, :, 3] > 200)[0]; o = over(o, w); cv2.rectangle(o, (int(q[0]) - 2, y + 58), (int(q[-1]) + 2, y + 71), (20, 26, 36), -1); return title(stand(stand(o, 443, 1.22, 150), 285, 1.22, 965), ("IT'S A", 170, 372), ("FREE VOTE.", 176, 535))
def b_():
    o = wall((96, 34, 60), (170, 80, 130)); k = 1.38; y = 1600; V.SCI[0] = 6
    q = V.rig(lambda c: V.RM.robot(c, 800, 1700, 4.9, (0., 0, 0, (-30, -30), (30, 30)), "sofia", (0, 0), 1, talk=0, badge=False, head_dx=0, head_rot=-.05), w=1600); V.put(o, q, 318, 2395, 1.0); o = desk(o, y - 6); return title(over(o, warp(V.dadkey(1), k, 772 - 640 * k, y - 627 * k)), ("VOTE FOR", 176, 372), ("HER.", 200, 552))
def c_():
    F = V.F; b = F.bg("UPTIMEZ"); w_ = wall((110, 62, 20), (180, 130, 60)); o = w_.copy(); body, hand, T = V.VP.who("vale"); k = .64; bx, y = 330, F.TY + (body.shape[0] - T) * k; V.put(o, body, bx, y, k); t = F.table(); hs = cv2.cvtColor(b, cv2.COLOR_BGR2HSV)[..., 0]; t = t * cv2.erode(np.float32((hs < 25) | (hs > 165)), np.ones((3, 3)))[..., None]; t[1230:] *= (b[1230:].max(2) < 105)[..., None]; o = np.uint8(o * (1 - t) + b * t)
    V.on(o, lambda c: (F.fan(c, 1., 3, 552, 920, 100), F.button(c, 588, 1084, 0))); V.put(o, F.arms(body), bx, y, k); V.put(o, hand, bx, y, k); V.put(o, V.unmul(cv2.imread(V.TALK + "/060.png", -1)), *F.SOF); z = 1.42; M = np.float32([[z, 0, 568 - 628 * z], [0, z, 655 - 580 * z]])
    m = cv2.warpAffine(np.ones((H, W), np.uint8), M, (W, H)); q = cv2.warpAffine(o, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return title(q, ("LIKE NORMAL", 146, 372), ("PEOPLE.", 190, 545))
if __name__ == "__main__":
    for n in os.environ.get("ONLY", "D"): im = dict(A=a_, B=b_, C=c_, D=d_)[n](); cv2.imwrite(OUT + "/cover_vote_%s.png" % dict(D="A_v2").get(n, n + "_v1"), im); HC.checks("vote_%s" % dict(D="A_v2").get(n, n + "_v1"), im)
