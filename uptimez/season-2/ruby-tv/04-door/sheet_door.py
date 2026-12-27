"""WHAT DOOR?: the prop sheet: each prop, its silhouette, and three stills of the story. python3 sheet_door.py <season-2> <uptimez repo> <work dir>"""
import os
_h = os.path.dirname(os.path.abspath(__file__)); _f = __file__; __file__ = _h + '/../03-dad/work/film.py'; exec(open(__file__).read().split("\nif __name__")[0]); __file__ = _f; sys.path.insert(0, _h)
import props_door as P
NF_ = S_ + '/characters/new_faces_library/'
def cutout(a, tol=24):
    """a figure off its flat ground (flood from the borders)."""
    h, w = a.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8); b = a.copy()
    for x, y in [(3, 3), (w - 4, 3), (3, h // 2), (w - 4, h // 2), (3, h - 8), (w - 4, h - 8)]:
        if m[y + 1, x + 1] == 0: cv2.floodFill(b, m, (x, y), 0, (tol,) * 3, (tol,) * 3, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE)
    return np.dstack([a, cv2.GaussianBlur(cv2.erode(255 - m[1:-1, 1:-1], np.ones((3, 3), np.uint8)), (3, 3), 0)])
def biggest(q): n, l, st, _ = cv2.connectedComponentsWithStats((q[..., 3] > 90).astype(np.uint8)); q[..., 3] = q[..., 3] * cv2.dilate((l == 1 + st[1:, 4].argmax()).astype(np.uint8), np.ones((3, 3), np.uint8)); return q
def benny(n):
    a = cv2.imread(NF_ + 'bodies_v2/benny_%s.jpg' % ('01-08' if n <= 8 else '09-16')); i = (n - 1) % 8; x0, y0 = 644 * (i % 4) + 9, 652 * (i // 4) + 9; q = a[y0:y0 + 636, x0:x0 + 626].copy()
    q[:72, :72] = q[90, 90]; return biggest(cutout(q))
def put(im, q, k, x, y, ax, ay, rot=0, flip=False):
    """q's point (ax, ay) at (x, y)."""
    m = cv2.getRotationMatrix2D((ax, ay), rot, k); m[:, 2] += (x - ax, y - ay); return over_(im, cv2.warpAffine(q, m, (W, H), flags=cv2.INTER_CUBIC))
_g = cv2.imread(S_ + '/../coming-to-the-meeting/gemini/guard_clasp_gemini_G1.jpg'); GUARD = biggest(cutout(_g, 26))
KB, KG = 2.03, .557                                                                       # by the heads: hat to chin 1.2 of Ruby's head (ruby-mic/README.md); the guard's hair to chin = hers
Z = lambda f: over_(np.zeros((H, W, 3), np.uint8), lam(f)); AT_ = lambda c, x, y, f, k=1.: (c.save(), c.translate(x, y), c.scale(k, k), f(c), c.restore())
def ruby(im, lip, gaze='camera'): return RIG.frame(0., im, (783, 895), at=AT1, k=RK, gaze=gaze, lips=fix(POSE[lip]))
def guard(im, x, top, hat=True):
    im = put(im, GUARD, KG, x, top, 725, 644); return over_(im, lam(lambda c: AT_(c, x - 6, top + 26, lambda c: P.hat(c, 118, 150, .05)))) if hat else im
def grip():
    """a big hand hanging over an edge, from Father's Gemini library (sheet A, the briefcase), no ring."""
    a = cv2.imread(U_ + '/the-blueprint/rough_work/pic_hands/father_gemini/library_v1/father_library_A_business.png')[1090:1254, 940:1254]; a = cv2.resize(a, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)[150:425, 180:520]; q = a.astype(int)
    m = ((q[..., 2] > 205) & (q[..., 1] > 150) & (q[..., 0] > 110) & (q[..., 2] - q[..., 0] > 40)).astype(np.uint8); m[:, 322:] = 0; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((17, 17), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + st[1:, 4].argmax()).astype(np.uint8); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))); return np.dstack([a, cv2.GaussianBlur(m * 255, (3, 3), 0)])
WK = 2.5                                                                                  # the order's picture: Benny at 2.5, 2048 square, his waist at y 330
def work():
    n = 2048; o = np.zeros((n, n, 4), np.uint8); q = benny(7); m = cv2.getRotationMatrix2D((330, 636), 180, WK); m[:, 2] += (1024 - 330, 330 - 636); o = cv2.warpAffine(q, m, (n, n), flags=cv2.INTER_CUBIC); g = grip(); g2 = g[:, ::-1]
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, n, n); c = cairo.Context(sf); c.set_line_join(1)
    for s in (-1, 1):
        c.save(); c.translate(1024, 0); c.scale(s, 1)
        for P_, col in (([(80, -20), (520, -20), (372, 300), (92, 300)], (.085, .085, .10)), ([(84, 262), (384, 262), (370, 322), (102, 322)], (.98, .97, .94))): c.new_path(); [c.line_to(*p) for p in P_]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
        c.restore()
    s_ = np.ndarray((n, n, 4), np.uint8, sf.get_data()).copy(); a = s_[..., 3:] / 255.; o = np.dstack([(o[..., :3] * (1 - a) + s_[..., :3]).astype(np.uint8), np.maximum(o[..., 3], s_[..., 3])])
    for h, x in ((g, 1024 - 232), (g2, 1024 + 232)):
        k = 1.12; z = cv2.warpAffine(h, np.float32([[k, 0, x - h.shape[1] * k / 2], [0, k, 285]]), (n, n), flags=cv2.INTER_CUBIC); a = z[..., 3:] / 255.; o = np.dstack([(o[..., :3] * (1 - a) + z[..., :3] * a).astype(np.uint8), np.maximum(o[..., 3], z[..., 3])])
    return o
CS = lambda c, x0, x1, y, a=.42: MT.shade(c, x0, x1, y, a)
TAKE1 = os.path.dirname(os.path.abspath(__file__)) + '/gemini/benny_ankles_take.jpg'
def keyed(p, er=5): a = cv2.imread(p); q = a.astype(int); m = ((q[..., 0] > 120) & (q[..., 2] > 120) & (np.minimum(q[..., 0], q[..., 2]) - q[..., 1] > 60)).astype(np.uint8); return np.dstack([a, cv2.GaussianBlur(cv2.erode((1 - m) * 255, np.ones((er, er), np.uint8)), (3, 3), 0)])
def s1(q=.85):
    """the whole Benny by the ankles (Tomas's take, 27 Dec)."""
    im = Z(booth); im = over_(im, cv2.warpAffine(keyed(TAKE1), np.float32([[q, 0, 728 - 1024 * q], [0, q, 1452 - 1960 * q]]), (W, H), flags=cv2.INTER_AREA)); im = ruby(im, 'A'); im = over_(im, lam(table))
    return over_(im, lam(lambda c: [P.coin(c, *a) for a in ((505, 1215, 29, .3, .2), (985, 1235, 29, .7, -.4), (1010, 960, 27, .1, .3), (560, 1080, 27, 1.1, .6))]))
def glow(im, x, y, r, a):
    """candlelight: a warm pool on what is already there (screen), two flat steps."""
    m = np.zeros((H, W), np.float32); [cv2.circle(m, (x, y), int(r * f), v, -1, cv2.LINE_AA) for f, v in ((1., .45), (.72, .75), (.45, 1.))]; m = cv2.GaussianBlur(m, (181, 181), 0)[..., None] * a; b = im[..., :3].astype(np.float32); w = np.array([70, 165, 255], np.float32); return (b + (255 - b) * (w / 255.) * m * .55).clip(0, 255).astype(np.uint8)
def s3():
    im = guard(Z(booth), 962, 505); im = put(im, benny(15), KB, 650, 1540, 313, 636); im = over_(im, lam(lambda c: AT_(c, 652, 500, lambda c: P.hat(c, 118, 150, -.06)))); im = glow(im, 690, 1120, 420, .75); im = ruby(im, 'I'); im = over_(im, lam(table)); return over_(im, lam(lambda c: (CS(c, 400, 985, TY + 14, .6), AT_(c, 692, TY, lambda c: P.cake(c, 540, 185)))))
DX, DY = 782, TY
def s9():
    im = Z(lambda c: (wall(c), c.rectangle(DX + 216, 470, 26, 960), c.set_source_rgba(.05, .01, .02, .45), c.fill(), AT_(c, DX, DY, P.door))); q = benny(2)[:, ::-1].copy(); im = put(im, q, KB, 158, 1560, 626 - 313, 636); im = over_(im, lam(lambda c: AT_(c, 160, 520, lambda c: P.hat(c, 118, 150, -.06)))); return over_(im, lam(table))
def bare(c): wall(c); AT_(c, DX + 135 + 6, DY + P.HY + 8, lambda c: (c.scale(-.92, .92), c.push_group(), P.handle(c), c.pop_group_to_source(), c.paint_with_alpha(.0))); AT_(c, DX + 135, DY + P.HY, lambda c: (c.scale(-1, 1), P.handle(c, .92)))
def s11(): im = ruby(Z(bare), 'M' if 'M' in POSE else '', gaze='guest'); im = over_(im, lam(table)); return over_(im, lam(lambda c: AT_(c, 690, 1270, lambda c: P.hat(c, 118, 150, .5))))
def s12(tip=(702, 1262)):
    im = Z(bare); w = (np.array([(tip[0] - AT1[0]) / RK, 1080 + (tip[1] - AT1[1]) / RK]) - (np.array([FX, FY]) - RM.WR)); a = r2.solve(w); print('push', a); im = over_(im, pic(r2.draw(*a, r2.a0[2], 1.), AT1)); im = over_(im, lam(lambda c: (table(c)))) if False else im
    im = over_(im, lam(lambda c: (c.rectangle(0, TY - 28, W, H), c.clip(), table(c)))); return over_(im, lam(lambda c: (CS(c, 760, 862, TY - 2), AT_(c, 775, TY - 14, lambda c: P.hat(c, 118, 150, .16)))))
if __name__ == '__main__':
    CC = lambda im, t: C(live_(im), None, t) if t else live_(im); F = [('1', CC(s1(), "The first one's on the house!")), ('2', CC(s3(), "Today is Benny's birthday!")), ('3', CC(s9(), "Is that the door out?")), ('4', CC(s11(), "What door?")), ('5', CC(s12(), None))]
    for t, f in F: cv2.imwrite(W_ + '/door_%s.png' % t, f)
    o = work(); m = np.zeros((2048, 2048, 3), np.uint8); m[:] = (255, 0, 255); a = o[..., 3:] / 255.; cv2.imwrite(W_ + '/benny_fists_work.png', (m * (1 - a) + o[..., :3] * a).astype(np.uint8))
    cv2.imwrite(W_ + '/door_board.png', np.hstack([cv2.copyMakeBorder(cv2.resize(f, (432, 768), interpolation=cv2.INTER_AREA), 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(244,) * 3) for _, f in F]))
    g = grip(); a = cv2.imread(U_ + '/the-blueprint/rough_work/pic_hands/father_gemini/library_v1/father_library_A_business.png')[1090:1236, 944:1250]; a = cv2.resize(a, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); b = cv2.imread(S_ + '/../coming-to-the-meeting/gemini/guard_clasp_gemini_G1.jpg')[1300:2300, 60:1390]; b = cv2.resize(b, (a.shape[1], int(1000 * a.shape[1] / 1330)), interpolation=cv2.INTER_AREA); cv2.imwrite(W_ + '/big_hands_examples.png', np.vstack([a, np.full((14, a.shape[1], 3), 255, np.uint8), b]))
