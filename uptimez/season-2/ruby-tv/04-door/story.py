"""WHAT DOOR?: the whole story in stills. python3 story.py <season-2> <uptimez repo> <work dir>"""
import os
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/work_point.py').read().split("\nif __name__")[0])
PT_ = keyed(os.path.dirname(os.path.abspath(__file__)) + '/gemini/benny_point_take.jpg')
HT = lambda im, x, y, r=-.06, k=1.: over_(im, lam(lambda c: AT_(c, x, y, lambda c: P.hat(c, 118, 150, r), k)))
def side():
    """his standing picture with the take's worried head: he looks to the right."""
    n = benny(1); s = 1 / 2.5; z = cv2.warpAffine(PT_, np.float32([[s, 0, 313 - 760 * s], [0, s, 636 - 2060 * s]]), (n.shape[1], n.shape[0]), flags=cv2.INTER_AREA)
    top = lambda q: (lambda y: (y, int(np.median(np.where(q[y + 2, :, 3] > 90)[0]))))(int(np.where((q[..., 3] > 90).any(1))[0][0])); (y0, x0), (y1, x1) = top(n), top(z); print('hats', y0, x0, y1, x1); z = cv2.warpAffine(z, np.float32([[1, 0, x0 - x1], [0, 1, y0 - y1]]), (n.shape[1], n.shape[0]))
    k = np.zeros(z.shape[:2], np.uint8); k[:y0 + 205] = 1; cv2.ellipse(k, (x0, y0 + 150), (92, 86), 0, 0, 360, 1, -1); k[:, :x0 - 105] = 0; k[:, x0 + 105:] = 0; a = z[..., 3:] / 255. * cv2.GaussianBlur(k.astype(np.float32), (3, 3), 0)[..., None]; n[:y0 + 190] = 0; return np.dstack([(n[..., :3] * (1 - a) + z[..., :3] * a).astype(np.uint8), np.maximum(n[..., 3], (a[..., 0] * 255).astype(np.uint8))])
SIDE = side()
def solo(q, lit=99, lean=0., x=540, ax=313, cake=True):
    """Benny alone, closer, the cake before him."""
    im = put(Z(wall), q, 2.3, x, 1640, ax, 636); im = HT(im, x + 2, 520, k=1.12); im = glow(im, x, 1150, 460, .7) if cake else im; im = over_(im, lam(table)); return over_(im, lam(lambda c: (CS(c, x - 285, x + 285, TY + 14, .6), AT_(c, x, TY + 26, lambda c: P.cake(c, 560, 170, lit, lean))))) if cake else im
def ask():
    im = guard(Z(booth), 1010, 505); im = put(im, benny(1), KB, 760, 1540, 313, 636); im = HT(im, 762, 500); im = glow(im, 800, 1150, 380, .6); im = over_(im, lam(table)); im = over_(im, lam(lambda c: (CS(c, 560, 1060, TY + 14, .6), AT_(c, 810, TY, lambda c: P.cake(c, 480, 165))))); im = RIG.frame(1.75, im, (690, 960), at=AT1, k=RK, talk=1.2, hold=3., gaze='guest', lips=fix(POSE['U'])); return over_(im, lam(lambda c: (c.rectangle(0, TY - 40, 420, 900), c.clip(), table(c))))
def dad(bill, br=0.):
    def f():
        im = over_(over_(np.zeros((H, W, 3), np.uint8), cairo_layer(booth)), dl(ONE, br=br)); im = over_(im, cairo_layer(table))
        if bill: im = over_(im, cairo_layer(lambda c: (c.translate(236, TY + 34), P.bill(c, 230, 165, -.04))))
        return over_(im, cv2.warpAffine(OHAND, np.float32([[1, 0, 0], [0, 1, 8]]), (W, H)))
    global live_; k = live_; live_ = lambda im, on=True: im; o = cut(f, 1.2, 104, 40, 562, 316); live_ = k; return cv2.warpAffine(np.ascontiguousarray(o[..., :3]), np.float32([[1.2, 0, 40 - 104 * 1.2], [0, 1.2, 316 - 562 * 1.2]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
def armless(l):
    """Ruby with her hand under the table (Father has the microphone)."""
    D = math.radians; o = r2.draw(D(84), D(97), D(90), 0., POSE[l]); return over_(over_(Z(bare), pic(o, AT1)), lam(table))
def nodoor():
    """the same wall a step to the right: the handle, the falling hat, Father with her microphone."""
    im = Z(lambda c: (wall(c), AT_(c, 190, DY + P.HY - 40, lambda c: (c.scale(-1, 1), P.handle(c, .92))))); global live_; k = live_; live_ = lambda im, on=True: im; q = mic('dad_mic_take_out.jpg', -10); live_ = k; im = over_(im, q); im = over_(im, lam(lambda c: (c.rectangle(0, TY + 30, W, H), c.clip(), table(c)))); return HT(im, 120, 1300, .5)
if __name__ == '__main__':
    print('SIDE', SIDE.shape); b1 = s1(); b3 = s3(); CC = lambda im, t: C(live_(im), None, t) if t else live_(im)
    F = [('1', b1, "The first one's on the house!"), ('2', palm(b1, .45), None), ('3', b3, "Today is Benny's birthday!"), ('4', solo(benny(1)), "It's not my birthday."), ('5', dad(False), "It is now."), ('6', ask(), "How old are you, Benny?"), ('7', solo(SIDE, lean=-1.), "How old am I?"), ('8', dad(True), "Ninety-nine."), ('9', None, "Is that the door out?"), ('10', palm(b3, 1.), None), ('11', nodoor(), "What door?"), ('12', s12(), None), ('13', armless('I'), "What Benny?"), ('14', palm(b1, .3), None)]
    def pt():
        im = Z(lambda c: (wall(c), c.rectangle(DX + 216, 470, 26, 960), c.set_source_rgba(.05, .01, .02, .45), c.fill(), AT_(c, DX, DY, P.door))); k = KB / 2.5; im = over_(im, cv2.warpAffine(PT_, np.float32([[k, 0, 158 - 760 * k], [0, k, 1560 - 2060 * k]]), (W, H), flags=cv2.INTER_AREA)); return over_(HT(im, 172, 524, .05, .82), lam(table))
    R = []
    for t, f, s in F:
        f = CC(pt() if f is None else f, s); cv2.imwrite(W_ + '/st_%s.png' % t, f); g = cv2.resize(f, (432, 768), interpolation=cv2.INTER_AREA); cv2.putText(g, t, (372, 30), 0, .9, (255, 255, 255), 2, cv2.LINE_AA); R.append(cv2.copyMakeBorder(g, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(244,) * 3))
    cv2.imwrite(W_ + '/story.png', np.vstack([np.hstack(R[:7]), np.hstack(R[7:])]))
