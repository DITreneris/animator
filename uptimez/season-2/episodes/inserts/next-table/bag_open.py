"""0:00 under the table: Mike's shoe steps on the money bag and pulls it behind his legs. Pose to pose, Tomas's own pictures: B6 legs, B1 the foot on the bag, B2 pulled back.
The bag moves only with the shoe on it."""
import cv2, numpy as np
X0, Y0, X1, Y1 = 700, 1210, 1152, 1640                                     # the window, in the 1152 x 2048 picture
E_ = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n)); dil = lambda m, n: cv2.dilate(m.astype(np.uint8), E_(n)) > 0
def ch(a): return [q.astype(int) for q in cv2.split(cv2.cvtColor(a, cv2.COLOR_BGR2HSV))]
def red(a): h, s, v = ch(a); return ((h < 6) | (h > 172)) & (s > 165) & (v > 120)
def brown(a): h, s, v = ch(a); return (h >= 5) & (h < 17) & (s > 115) & (v < 175) & (v > 45)
def green(a): h, s, v = ch(a); return ((h > 45) & (h < 90) & (s > 45)) | ((h > 17) & (h < 35) & (s > 110) & (v > 120))
def big(m, k=1): n, l, s, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8)); return np.isin(l, 1 + np.argsort(-s[1:, 4])[:k])
def fill(m): c, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); o = np.zeros(m.shape, np.uint8); cv2.drawContours(o, c, -1, 1, -1); return o > 0
def move(a, dx, dy): return cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR)
class Open:
    def __init__(s, pic):
        W = lambda n: pic(n)[Y0:Y1, X0:X1].copy(); s.full = pic('B6').copy(); F, M = [], []; h, w = Y1 - Y0, X1 - X0; yy, xx = np.mgrid[:h, :w]
        for j in list(range(97, 130, 3)) + list(range(134, 196, 4)):       # the empty floor: what each pixel is when nothing of his stands there
            a = W('V1:%d' % j); g = green(a); f = dil(red(a), 15) | dil(big(brown(a), 2), 13) | dil(g, 19); ys, xs = np.where(big(g)); f[max(0, ys.min() - 34):ys.max() + 14, max(0, xs.min() - 12):xs.max() + 14] = True; F.append(a); M.append(f)
        F, M = np.stack(F).astype(np.float32), np.stack(M); F[M] = np.nan; bg = np.nanmedian(F, 0); hole = dil(np.isnan(bg[..., 0]), 7) & (xx > 108); bg = np.nan_to_num(bg).astype(np.uint8)
        v = W('V1:195'); bg[118:312, 252:291] = v[118:312, 294:333]; bg[118:312, 288:294] = v[118:312, 291:297]; hole[118:312, 250:300] = False      # beside the near chair leg: the floor 42 px to the right
        b1, b2, b6 = W('B1'), W('B2'), W('B6'); near = cv2.GaussianBlur((xx < 116).astype(np.float32), (9, 9), 0)[..., None]; s.bg = (b1 * near + bg * (1 - near)).astype(np.uint8); s.chair = b6
        s.bg[hole] = b2[hole]; k = np.roll(np.roll(s.bg, -46, 0), -6, 1); m = hole & (np.abs(xx - 184.5 - (yy - 200) * .13) < 16.5) & (yy < 175); s.bg[m] = k[m]      # the far chair leg goes on up under the cloth
        b6 = b6.copy(); b6[190:290, 244:263] = b6[190:290, 263:264]
        d = lambda a: np.abs(a.astype(int) - s.bg.astype(int)).max(2) > 26
        cl = lambda m: cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, E_(9)) > 0
        def cut(a, core, lim, n=11, ink=None): m = fill(cl(core & lim)); return a, cv2.GaussianBlur((fill(dil(m, n) & ((d(a) if ink is None else a.max(2) < ink) | m)) & lim).astype(np.float32), (3, 3), 0)
        q = (xx > 100) & (xx < 205) & (yy > 208); s.bg[q] = b1[q]
        s.rest0 = s.chair.copy(); s.v97 = W('V1:97'); s.own = dict(on=pic('B1'), pull=pic('B2'), hid=pic('B3'))
        s.bag = cut(b6, green(b6) | ((xx >= 246) & (xx < 264) & (yy > 192) & (yy < 286)), (xx > 245) & ~((xx > 366) & (xx < 388) & (yy > 135) & (yy < 182)), 13); hd = (xx > 262) & (xx < 388) & (yy > 165) & (yy < 200) & (b6.max(2) < 75); s.bag = (b6, np.maximum(s.bag[1], cv2.GaussianBlur(dil(hd, 3).astype(np.float32), (3, 3), 0)))
        s.b1leg = cut(b1, (red(b1) | brown(b1)) & (yy < 222), xx > 114)
        p = (xx > 219) & (xx < 253) & (yy < 356); cloth = np.zeros((h, w), bool); c = b6; H, S, V = ch(c); cloth = big((H > 98) & (H < 112) & (S > 60) & (V < 125) & (yy < 105)); cloth = dil(cl(cloth), 7) & (yy < 108)
        s.front = p & (d(b6) | ~d(b6)); s.front &= ~((yy > 335) & (((xx - 236) ** 2 + (yy - 338) ** 2) > 17.5 ** 2)); s.cloth = cloth
    def put(s, im, lay, dx=0, dy=0):
        a, m = lay
        if dx or dy: a, m = move(a, dx, dy), move(m, dx, dy)
        return (im * (1 - m[..., None]) + a * m[..., None]).astype(np.uint8)
    def pose(s, n):
        """'on', 'pull', 'hid' are his pictures as they are; 'out' and 'over' set the bag on the same spot of the floor as in B1"""
        if n in s.own: return s.own[n].copy()
        if n == 'out':
            im = s.rest0.copy(); im[118:320, 254:] = s.bg[118:320, 254:]; im[60:125, 300:] = s.v97[60:125, 300:]; im[96:320, 210:221] = s.v97[96:320, 210:221]; im = s.put(im, s.bag, 0, 27)
        if n == 'over': im = s.put(s.put(s.bg, s.bag, 0, 27), s.b1leg, -4, -26)
        for m in (s.cloth, s.front): m = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)[..., None]; im = (im * (1 - m) + s.chair * m).astype(np.uint8)
        o = s.full.copy(); o[Y0:Y1, X0:X1] = im; return o
