"""Ruby TV 6, The Debate: cover concepts in the Ruby TV dressing (03-dad/work/covers.py: rays, gold Lilita). Cain from art/cain_hug.png (his largest drawing) with the wig taken off, Ruby from ruby-mic.
python3 covers.py <work dir> -> covers/cover_debate_A|B|C_v1.png, <work dir>/cov.png"""
import os, sys, math, ast, cv2, cairo, numpy as np
P_ = os.path.dirname(os.path.abspath(__file__)); W_ = sys.argv[1]; W, H = 1080, 1920; INK = (.15, .11, .09); sys.path.insert(0, P_ + '/../../runway/reusable/ruby-mic'); import ruby_mic as RM
YR, XR = np.mgrid[0:H, 0:W]
def lam(f):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); f(cairo.Context(s)); s.flush(); q = np.ndarray((H, W, 4), np.uint8, s.get_data(), 0, (s.get_stride(), 4, 1)).copy(); a = q[..., 3:].astype(np.float32); q[..., :3] = np.where(a > 0, q[..., :3] * 255. / np.maximum(a, 1), 0).clip(0, 255); return q
def over_(im, q): a = q[..., 3:] / 255.; return (im * (1 - a) + q[..., :3] * a).round().astype(np.uint8)
_s = open(P_ + '/../03-dad/work/covers.py').read(); exec('\n'.join(ast.get_source_segment(_s, n) for n in ast.parse(_s).body if isinstance(n, ast.FunctionDef) and n.name in ('rays2', 'title')))
def put(im, q, k, x, y, ax, ay, d=0.):
    r = math.radians(d); R = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]]) * k; M = np.float32(np.hstack([R, (np.array([x, y]) - R @ np.array([ax, ay]))[:, None]])); a = q[..., 3:].astype(np.float32) / 255; p = cv2.warpAffine(np.dstack([q[..., :3] * a, q[..., 3:]]).astype(np.float32), M, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); a = (p[..., 3:] / 255).clip(0, 1); return (im * (1 - a) + p[..., :3]).clip(0, 255).astype(np.uint8)
def undress():
    """Cain without the wig, and the wig."""
    from scipy.interpolate import splprep, splev
    f = cv2.imread(P_ + '/art/cain_hug.png', -1); o = f.copy(); IN, SK, DK = (24, 28, 50, 255), (160, 195, 247, 255), (112, 142, 218, 255); poly = lambda p: cv2.fillPoly(np.zeros(f.shape[:2], np.uint8), [np.int32(p)], 255)
    fm = poly([(524, 634), (580, 604), (700, 588), (800, 590), (904, 620), (902, 690), (922, 770), (930, 900), (504, 900), (510, 770), (532, 690)]); ear = poly([(400, 742), (452, 742), (482, 800), (490, 840), (490, 930), (400, 930)]) | poly([(1030, 740), (970, 740), (950, 800), (944, 840), (944, 930), (1030, 930)])
    m = np.zeros_like(fm); m[240:832, 395:1200] = 255; m[ear > 0] = 0; hair = m.copy(); hair[poly([(512, 624), (580, 590), (700, 570), (800, 572), (912, 600), (928, 640), (916, 690), (936, 770), (940, 832), (496, 832), (500, 770), (518, 680)]) > 0] = 0
    w = f.copy(); w[..., 3] = np.minimum(f[..., 3], hair); z = f[..., :3].astype(int); w[(z[..., 2] - z[..., 0] > 48) & (z[..., 2] > 110), 3] = 0; n, l, st, _ = cv2.connectedComponentsWithStats((w[..., 3] > 128).astype(np.uint8)); w[l != 1 + np.argmax(st[1:, 4]), 3] = 0
    f[m > 0] = 0; X = np.array([(490, 834), (466, 760), (456, 680), (470, 580), (526, 500), (614, 452), (716, 436), (822, 452), (906, 500), (960, 580), (974, 680), (962, 760), (940, 834)], float); c = np.array(splev(np.linspace(0, 1, 400), splprep(X.T, s=0)[0])).T; d = np.zeros_like(f); cv2.fillPoly(d, [np.int32(c)], SK, cv2.LINE_AA)
    e = d.copy(); cv2.fillPoly(e, [np.int32([(938, 834), (924, 740), (910, 640), (886, 560), (832, 452), (1010, 430), (1010, 834)])], DK, cv2.LINE_AA); d = np.where(d[..., 3:] > 0, e, d); cv2.line(d, (594, 528), (692, 498), (222, 236, 255, 255), 24, cv2.LINE_AA); cv2.polylines(d, [np.int32(c)], False, IN, 17, cv2.LINE_AA)
    f = np.where(f[..., 3:] > 200, f, d); q = (cv2.GaussianBlur(cv2.erode(fm, np.ones((25, 25))), (25, 25), 0) / 255.)[..., None]; f = (f * (1 - q) + o * q).astype(np.uint8); g = (cv2.dilate(ear, np.ones((3, 3))) > 0) & (o[..., 3] > 200); f[g] = o[g]; z = f[..., :3].astype(int); g = (z.min(-1) > 150) & (z.max(-1) - z.min(-1) < 45); g[:738] = 0; g[768:] = 0; g[:, 500:930] = 0; f[g] = 0
    return np.vstack([f, np.repeat(f[-4:-3], 500, 0)]), w
def rim(f):
    """the magenta of the cut-out along the outline."""
    e = cv2.erode((f[..., 3] > 250).astype(np.uint8), np.ones((13, 13))) == 0; z = f[..., :3].astype(int); g = e & (np.minimum(z[..., 0], z[..., 2]) - z[..., 1] > 8); f = f.copy(); f[g, :3] = (24, 28, 50); f[..., 3] = cv2.erode(f[..., 3], np.ones((3, 3))); return f
BALD, WIG = map(rim, undress())
def ruby():
    """Ruby from the library, R01: one whole drawing, both arms as painted. Cut out of the studio by her own outline."""
    im = cv2.imread(P_ + '/../../characters/ruby_library/ruby_R01.png')[:1640]; h, w = im.shape[:2]; ink = im.max(-1) < 88; f = np.where(ink, 0, 1).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(f, connectivity=4); bg = np.zeros((h, w), bool)
    for x, y in ((40, 20), (300, 15), (900, 60), (1040, 400), (900, 180), (1000, 800), (900, 1100), (20, 560), (20, 700), (60, 760), (30, 950), (150, 1150), (205, 1200), (670, 1250), (700, 1150), (255, 1110), (640, 600), (690, 590), (780, 560), (735, 620), (850, 640), (700, 620)): bg |= (l == l[y, x]) & (l[y, x] > 0)
    [cv2.fillPoly(z_ := bg.astype(np.uint8), [np.int32(p)], 1) is None or bg.__ior__(z_ > 0) for p in ([(236, 676), (262, 655), (336, 606), (378, 640), (372, 651), (300, 652), (266, 660)], [(560, 642), (640, 604), (700, 640), (624, 656), (560, 656)])]
    cv2.fillPoly(z_ := np.zeros((h, w), np.uint8), [np.int32([(505, 655), (594, 655), (572, 780), (520, 930), (480, 1005), (490, 900)])], 1); bg &= ~(z_ > 0)
    bg[636:656, 598:760] = True; bg[636:656, 250:345] |= im[636:656, 250:345].min(-1) > 150      # the wall's strip over her shoulders
    fr = (~bg).astype(np.uint8); fr = cv2.morphologyEx(fr, cv2.MORPH_OPEN, cv2.getStructuringElement(2, (9, 9))); n, l, st, _ = cv2.connectedComponentsWithStats(fr); m = np.zeros((h, w), np.uint8); m[l == l[850, 460]] = 1; m |= ((l == l[575, 735]) & (l > 0)).astype(np.uint8); Y, X = np.mgrid[:80, :150].astype(np.float32)
    for x, y in ((374, 393), (547, 393)): z = im[y - 40:y + 40, x - 75:x + 75].copy(); im[y - 40:y + 40, x - 75:x + 75] = cv2.remap(z, X - 17 * np.exp(-((X - 86) / 32) ** 4 - ((Y - 40) / 20) ** 4), Y, cv2.INTER_LINEAR)      # she looks at him
    return np.dstack([im, (cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3))).astype(np.float32), (3, 3), 0) * 255).astype(np.uint8)])
RUBY = ruby()
def swish(im, L): return over_(im, lam(lambda c: [(c.set_line_cap(1), c.set_source_rgb(*INK), c.set_line_width(11), c.move_to(*a), c.curve_to(*b), c.stroke()) for a, b in L]))
def acted():
    """his own smile with his own eyes up: the second face of the character sheet (SOT_politician_v2), laid on the large drawing. Nothing drawn by code (Tomas, 27 Dec, of a grin I had drawn)."""
    f = BALD.copy(); f[938:1012, 596:838, :3] = np.median(f[1016:1026, 640:680, :3].reshape(-1, 3), 0); sh = cv2.imread(P_ + '/../../characters/politician/SOT_politician_v2.png')[1000:1500, 480:920]; h, w = f.shape[:2]
    big = cv2.resize(cv2.bilateralFilter(sh, 5, 14, 2), None, fx=6, fy=6, interpolation=cv2.INTER_LANCZOS4); g = cv2.GaussianBlur(big, (0, 0), 4.5); big = cv2.addWeighted(big, 2.3, g, -1.3, 0); big = cv2.GaussianBlur(big, (0, 0), 1.6)
    kx, ky = 2.2, 1.99; M = np.float32([[kx / 6, 0, 716 - (675 - 480) * kx], [0, ky / 6, 930 - (1336 - 1000) * ky]]); q = cv2.warpAffine(big, M, (w, h), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); X = lambda x: 716 + (x - 675) * kx; Y = lambda y: 930 + (y - 1336) * ky
    m = np.zeros((h, w), np.uint8)
    for p in EYES + MOUTH: cv2.fillPoly(m, [np.int32([(X(x), Y(y)) for x, y in p])], 255)
    m = (cv2.GaussianBlur(cv2.erode(m, np.ones((7, 7))), (0, 0), 3) / 255.)[..., None]; r = (m[..., 0] > .5) & (f[..., :3].min(-1) > 130); r2 = (m[..., 0] > .5) & (q.min(-1) > 130) & (q[..., 2].astype(int) - q[..., 0] > 50); d = np.median(f[r & (f[..., 2].astype(int) - f[..., 0] > 50), :3], 0) - np.median(q[r2], 0); q = np.where((q[..., 2:].astype(int) - q[..., :1] > 40) & (q.min(-1, keepdims=True) > 90), np.clip(q + d, 0, 255), q); f[..., :3] = (f[..., :3] * (1 - m) + q * m).astype(np.uint8); return f
EYES = [[(584, 1244), (606, 1236), (640, 1234), (658, 1246), (661, 1290), (640, 1308), (600, 1306), (582, 1288)], [(692, 1246), (706, 1236), (740, 1234), (764, 1244), (770, 1288), (752, 1306), (712, 1308), (690, 1290)]]
MOUTH = [[(606, 1326), (650, 1338), (675, 1343), (702, 1338), (744, 1326), (752, 1350), (742, 1378), (716, 1400), (634, 1400), (608, 1378), (600, 1350)]]
def drop(c, x, y, k): c.save(); c.translate(x, y); c.scale(k, k); c.move_to(0, -34); c.curve_to(8, -14, 22, 0, 22, 16); c.curve_to(22, 42, -22, 42, -22, 16); c.curve_to(-22, 0, -8, -14, 0, -34); c.close_path(); c.set_source_rgb(.60, .83, .98); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
def live(im, x, y):
    def g(c):
        c.rectangle(x, y, 236, 96); c.set_source_rgb(.86, .09, .14); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.arc(x + 44, y + 48, 15, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); c.select_font_face('Lilita One', 0, 0); c.set_font_size(66); c.move_to(x + 76, y + 71); c.show_text('LIVE')
    return over_(im, lam(g))
def back():
    """the studio's evening windows, darker, out of focus."""
    s = cv2.imread(P_ + '/take/sit/01.jpg'); z = s[480:1050, 985:1145]; im = cv2.GaussianBlur(cv2.resize(np.hstack([z[:, ::-1], z]), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 6).astype(np.float32); return (im * np.array((.80, .62, .60))).clip(0, 255).astype(np.uint8)
TILT = 20                                                                                          # on his head, one side up: the bald head shows (Tomas, 27 Dec: in the air nobody knew what it was)
def D(t=(('LOWER TAXES?', 540, 398, 140), ('YES.', 540, 556, 190))):
    """LOWER TAXES? YES.: her question and his answer at 0:08, whole (Tomas, 27 Dec: "HE PROMISES." alone means nothing)."""
    im = back(); im = put(im, RUBY, .70, 150, 1196, 465, 400); f = acted(); f[1322:] = 0; f = np.vstack([f[:1322], np.repeat(f[1318:1319], 60, 0)]); im = put(im, f, 1.06, 600, 1000, 716, 436); im = put(im, WIG, 1.06, 600 + (955 - 716) * 1.06, 1000 + (740 - 436) * 1.06, 955, 740, TILT)
    im = over_(im, lam(lambda c: drop(c, 446, 1195, 1.1))); return title(im, list(t))
def checks(im):
    d = im.copy(); o = d.copy(); o[:240] = (200, 60, 200); o[H - 250:] = (60, 60, 200); o[760:1720, 940:] = (60, 160, 255); d = cv2.addWeighted(d, .6, o, .4, 0); s = np.full((960, 1480, 3), 245, np.uint8); f = lambda i, z: cv2.resize(i, z, interpolation=cv2.INTER_AREA); s[:, :540] = f(im, (540, 960)); s[:, 550:1090] = f(d, (540, 960)); s[10:223, 1110:1230] = f(im, (120, 213)); s[240:720, 1110:1470] = f(im[240:1680], (360, 480)); return s
if __name__ == '__main__':
    os.makedirs(P_ + '/covers', exist_ok=True); im = np.ascontiguousarray(live(D(), 36, 626)[..., :3]); cv2.imwrite(P_ + '/covers/cover_debate_v2.png', im); cv2.imwrite(P_ + '/covers/cover_debate_v2_checks.png', checks(im))
