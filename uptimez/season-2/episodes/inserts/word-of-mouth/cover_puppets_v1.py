"""Dad's investment: three covers, the film's own drawings on a plain wall, no film frame.  python3 cover_puppets_v1.py <canon repo> [A B C]
A  Dad holds Don and Sofia on strings       GOOD INVESTMENT.
B  the guards hold Jay by his ankles        FIVE OUT OF FIVE!
C  Dad points at you, the guards behind him  BE POLITE."""
import sys, os, cv2, numpy as np
CAN = sys.argv[1]; WHO = sys.argv[2:] or list("ABC"); sys.argv = [sys.argv[0], CAN]
import wom_puppets_still_v1 as P, wom_puppets_tv_shake as S
F = P.F; sys.path.insert(0, os.path.join(P.S2, "ruby-tv")); sys.argv = [sys.argv[0], "/tmp", "/tmp", "/tmp"]; import cover_hero_v1 as HC
W, H, OUT = 1080, 1920, os.path.join(P.H, "covers"); HC.OUT = OUT; Q = os.path.join(P.S2, "gemini-orders/s2-puppets"); L = CAN + "/the-blueprint/rough_work/pic_hands/"
def glow(o, x, y, r, c, k): Y, X = np.mgrid[0:H, 0:W]; a = np.clip(1 - np.hypot(X - x, (Y - y) * .9) / r, 0, 1)[..., None] ** 1.5 * k; return np.uint8(o * (1 - a) + np.float32(c) * a)
def wall(c, g, y=1050): o = np.zeros((H, W, 3), np.uint8); o[:] = c; return glow(o, 540, y, 980, g, .75)
def put(o, i, a, x, y): F.put(o, i, a, int(x), int(y))
def title(o, *t): [o := HC.title(np.ascontiguousarray(o), s, size=z, y=y) for s, z, y in t]; return np.ascontiguousarray(o[..., :3])
def down(o, i, a, x, y):                                                                                         # a straight coat goes on to the picture's edge
    put(o, i, a, x, y); y1 = int(y) + i.shape[0]
    if y1 < H: r = i[-6:-5]; q = a[-6:-5]; put(o, np.repeat(r, H - y1 + 6, 0), np.repeat(q, H - y1 + 6, 0), x, y1 - 6)
def ink(a, n=5): return cv2.GaussianBlur(cv2.erode(a, np.ones((n, n))), (0, 0), .8)
def shade(o, x, y, w, k=.45): m = np.zeros((H, W), np.float32); cv2.ellipse(m, (int(x), int(y)), (int(w), 26), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 9)[..., None] * k; o[:] = np.uint8(o * (1 - m))
def a_():
    o = wall((78, 62, 8), (150, 128, 30)); c = lambda n: cv2.imread("/tmp/m/a/%04d.png" % n); l, r = c(44), c(114); m = np.zeros((720, 1280), np.float32); m[:, :500] = 1; m[250:, :600] = 1; m = cv2.GaussianBlur(m, (3, 3), 0)[..., None]; i = np.uint8(l * m + r * (1 - m)); z = 1.28; i, a = P.key(i, z)
    xs = np.nonzero(a[:int(690 * z)].max(0) > .5)[0]; X, y0 = 540 - (xs[0] + xs[-1]) / 2, 700 - 20 * z; down(o, i, a, X, y0); t = P.room()[1366:]; t = cv2.resize(t, None, fx=1.45, fy=1.45, interpolation=cv2.INTER_CUBIC)[:, 243:1323]; T = 1452; o[T:] = t[-1:]; o[T:T + len(t)] = t[:H - T]        # the club's table, the puppets hang before it
    b = a.copy(); b[:, int(520 * z):int(790 * z)] = 0; put(o, i, b, X, y0); return title(o, ("GOOD", 190, 392), ("INVESTMENT.", 158, 552))
def b_():
    o = wall((120, 36, 78), (190, 70, 150), 1150); z = .94; i, a = S.key(cv2.imread(Q + "/56b_clip_start.png"), z); y = 676; x = 540 - 961 * z
    for q in (76, 211, 869, 1005): shade(o, q, y + 1004 * z, 92)
    put(o, i, a, x, y); return title(o, ("FIVE OUT", 178, 392), ("OF FIVE!", 178, 552))
def c_():
    o = wall((88, 40, 16), (160, 88, 36)); g, ga = F.cut(F.cell(L + "big_men_gemini/library_v1/guard_library_D_basic.png", 0, 1, m=4), 2.7, pockets=True); ga = ink(ga, 1)
    x = -75; down(o, g[:, ::-1], ga[:, ::-1], x - 105, 660); down(o, g, ga, W - x + 105 - g.shape[1], 660); d, a = F.cut(F.cell(L + "father_gemini/library_v1/father_library_B_gestures.png", 1, 0, m=4), 3.55); a = ink(a); put(o, d, a, 540 - d.shape[1] / 2, H - int(np.where(a.max(1) > .5)[0].max())); return title(o, ("BE", 200, 392), ("POLITE.", 200, 560))
if __name__ == "__main__":
    for n in WHO: im = dict(A=a_, B=b_, C=c_)[n](); cv2.imwrite(os.path.join(OUT, "cover_puppets_%s_v1.png" % n), im); HC.checks("puppets_%s_v1" % n, im)
