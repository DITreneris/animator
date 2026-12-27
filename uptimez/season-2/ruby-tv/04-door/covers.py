"""Ruby TV 4, WHAT DOOR?: cover concepts from the film's own drawings, in the Ruby TV dressing (03-dad/work/covers.py: rays, gold Lilita, brown desk).
python3 covers.py <season-2> <uptimez repo> <work dir> [A B C]"""
import os
_c = os.path.dirname(os.path.abspath(__file__)); __file__ = _c + '/film.py'; exec(open(__file__).read().split("\nif __name__")[0])
_s = open(_c + '/../03-dad/work/covers.py').read(); exec(_s[_s.index("YR, XR ="):_s.index("def A(k=")]); exec(_s[_s.index("def rays2("):_s.index("def C2(")]); exec(_s[_s.index("def checks("):_s.rindex("if __name__")])
CO = _c + '/covers/'
def flat(q, k, x, y, ax, ay, rot=0): m = cv2.getRotationMatrix2D((ax, ay), rot, k); m[:, 2] += (x - ax, y - ay); return cv2.warpAffine(q, m, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
def A():
    """WHAT DOOR?: he points at a handle; there is no door."""
    k = .86; x, y = 200, 1850; im = rays2(900, 1300); im = over_(im, lam(lambda c: (c.translate(975, 1300), c.scale(-1.85, 1.85), P.handle(c)))); im = over_(im, flat(PT_, k, x, y, 760, 2060)); im = HT(im, x + 22, y - (2060 - 760) * k + 14, .08, 1.05)
    return title(desk_(im, 1640), [("WHAT", 600, 412, 200), ("DOOR?", 600, 600, 200)])
def B():
    """NOT MY BIRTHDAY: Benny's horror, the guard's stone face, two party hats, ninety-nine candles."""
    im = rays2(540, 1000); g = .80; gx, gy = 850, 850; im = over_(im, flat(GUARD, g, gx, gy, 725, 644)); im = HT(im, gx - 8, gy + 36, .10, 1.12); k = 2.75; x, y = 392, 2140; b = flat(benny15, k, x, y, 313, 636); e = cv2.GaussianBlur(b[..., 3], (0, 0), 3.2).astype(np.float32); b[..., 3] = np.clip((e - 100) * 2.6, 0, 255); im = over_(im, b); im = HT(im, x + 2, y - (636 - 122) * k + 26, -.10, 1.0)
    im = light(im, 470, 1420, 520, .55, 0.); im = desk_(im, 1720); im = over_(im, lam(lambda c: (CS(c, 90, 900, 1760, .6), AT_(c, 492, 1752, lambda c: P.cake(c, 700, 215, 99, .1))))); return title(im, [("NOT MY", 540, 382, 164), ("BIRTHDAY", 540, 540, 164)])
def C3():
    """ON THE HOUSE!: Ruby smiles at us, Benny hangs beside her, the coins fall."""
    im = rays2(540, 760); q = .95; im = over_(im, flat(T1K, q, 748, 1218, 1024, 1960)); s = RK * 1.12; o = np.zeros((1500, 1920, 4), np.uint8); f = np.zeros((H, W, 3), np.uint8)
    r = TALK[8]; u = over_(im, cv2.warpAffine(r, np.float32([[s, 0, 212 - 812 * s], [0, s, 800 - 431 * s]]), (W, H), flags=cv2.INTER_AREA)); im = desk_(u, 1255)
    im = over_(im, lam(lambda c: [P.coin(c, *a) for a in ((560, 700, 44, .3, .2), (968, 640, 44, .7, -.4), (985, 960, 40, .1, .3), (520, 1010, 40, 1.1, .6), (900, 1262, 42, 1.25, .1))])); return title(im, [("ON THE", 500, 1476, 182), ("HOUSE!", 500, 1640, 182)])
if __name__ == '__main__':
    os.makedirs(CO, exist_ok=True); R, Q = [], []
    for n, f in (('A', A), ('B', B), ('C', C3)):
        i = np.ascontiguousarray(f()[..., :3]); cv2.imwrite(CO + 'cover_door_%s_v1.png' % n, i); g = cv2.resize(i, (540, 960), interpolation=cv2.INTER_AREA); cv2.putText(g, n, (18, 60), 0, 1.8, (30, 30, 30), 5, cv2.LINE_AA); R.append(cv2.copyMakeBorder(g, 8, 8, 8, 8, cv2.BORDER_CONSTANT, value=(245,) * 3)); d, a, b = checks(i); s = np.full((400, 556, 3), 245, np.uint8); s[20:233, 10:130] = a; s[20:260, 145:325] = b; s[20:380, 340:543] = cv2.resize(d[10:650, 10:370], (203, 360), interpolation=cv2.INTER_AREA); Q.append(s)
    cv2.imwrite(W_ + '/cov.png', np.vstack([np.hstack(R), np.hstack(Q)]))
