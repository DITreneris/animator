"""'Side effects may include smiling': Benny's passport photo. Smiling is forbidden; he holds it, and on the word the grin springs out by itself. Two Gemini pictures (Tomas, 24 Dec 2026) of one pose: benny_no_smile.png lends the face, benny_smile.png everything else."""
import sys; F_ = sys.modules.get('film') or sys.modules['__main__']; globals().update({k: v for k, v in vars(F_).items() if not k.startswith('__')})
P0, P1 = [cv2.imread(os.path.join(HERE_, 'ad', n + '.png')) for n in ('benny_no_smile', 'benny_smile')]; SNAP, POP, SNAP3 = .30, 1.0, 1.72; Q = 1080 / 1449.
def _layers():
    """the room without the clerk's hand and without Benny, the hand, Benny (his brown line closes him; the room's lines are grey)."""
    room = P1.copy(); x0, y0, y1 = int(1070 * Q), int(1026 * Q), int(1566 * Q)
    for a_, b_, e in ((x0, int(1212 * Q), int(1332 * Q)), (int(1212 * Q), W, y1)): f = np.linspace(0, 1, e - y0)[:, None, None]; room[y0:e, a_:b_] = P1[y0 - 5:y0, a_:b_].mean(0)[None] * (1 - f) + P1[e:e + 5, a_:b_].mean(0)[None] * f      # columns only: short beside his shoulder
    m = np.zeros((H, W), np.uint8); m[y0:y1, x0:] = (np.abs(P1[y0:y1, x0:].astype(int) - room[y0:y1, x0:]).max(2) > 14) * 255; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); k = max(c, key=cv2.contourArea); m[:] = 0; cv2.drawContours(m, [k], -1, 255, -1); hand = np.dstack([P1, cv2.GaussianBlur(m, (3, 3), 0)])
    q = room.astype(int); wall = ((q[..., 2] - q[..., 0] > 12) & (q.max(2) < 125)).astype(np.uint8); wall = cv2.dilate(wall, np.ones((3, 3), np.uint8)); n, l, z, _ = cv2.connectedComponentsWithStats(1 - wall, connectivity=4); ids = {l[int(y * Q), int(x * Q)] for x, y in ((700, 200), (300, 1200), (1150, 1250), (1150, 960), (1200, 1450), (100, 1450), (1400, 1800), (1400, 2300), (180, 2000), (720, 2540), (260, 1000), (100, 2450))}; bg = np.isin(l, list(ids)) & (wall == 0)
    b = (~cv2.dilate(bg.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)).astype(np.uint8) * 255; b = cv2.morphologyEx(b, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); c, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); k = max(c, key=cv2.contourArea); b[:] = 0; cv2.drawContours(b, [k], -1, 255, -1); ben = np.dstack([room, cv2.GaussianBlur(b, (3, 3), 0)])
    g = cv2.resize(cv2.dilate(b, np.ones((13, 13), np.uint8)), (W // 3, H // 3), interpolation=cv2.INTER_NEAREST); lo = cv2.resize(cv2.inpaint(cv2.resize(room, (W // 3, H // 3), interpolation=cv2.INTER_AREA), g, 4, cv2.INPAINT_TELEA), (W, H), interpolation=cv2.INTER_CUBIC); a = cv2.GaussianBlur(cv2.dilate(b, np.ones((9, 9), np.uint8)), (7, 7), 0)[..., None] / 255.; return (room * (1 - a) + lo * a).astype(np.uint8), hand, ben
ROOM, HAND, BEN = _layers()
def _face():
    """the held face laid inside the same head."""
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(x * Q, y * Q) for x, y in ((556, 1100), (640, 1064), (724, 1056), (808, 1064), (892, 1100), (912, 1200), (928, 1300), (915, 1375), (870, 1425), (800, 1452), (724, 1460), (650, 1452), (580, 1425), (535, 1375), (520, 1300), (536, 1200))])], 255); a = cv2.GaussianBlur(m, (9, 9), 0)[..., None] / 255.; r = BEN.copy(); r[..., :3] = BEN[..., :3] * (1 - a) + P0 * a; return r
HELD = _face(); GH, GM1, GM2 = gauss(540, 850, 210, 230), gauss(615 * Q, 1362 * Q, 34, 24), gauss(832 * Q, 1362 * Q, 34, 24); EYB = [(636 * Q, 1172 * Q), (806 * Q, 1172 * Q)]
def flash_(im, u, k=1.):
    if not 0 <= u < .30: return im
    a = k * math.exp(-u * 13); g = np.exp(-(np.hypot(xx - 95, yy - 690) / 900) ** 2)[..., None]; im = im.astype(np.float32); im = im + (255 - im) * np.clip(a * (.35 + .75 * g), 0, 1); return im.clip(0, 255).astype(np.uint8)
def photo(t):
    u = t - POP; w = Warp()
    if u < 0:                                                                          # he holds it; the corners start to climb
        s = sm((t - .45) / .5); j = s * math.sin(t * 46); r = HELD; w.shift(-5 * s, -15 * s * (.7 + .3 * math.sin(t * 31)), GM1); w.shift(5 * s, -15 * s * (.7 + .3 * math.sin(t * 27)), GM2); w.shift(2.5 * j, -4 * s + 9 * (sm(t / .1) * math.exp(-t * 9)), GH); pr = 1 + .012 * s
        [w.shift(9 * sm((t - .52) / .07), -5 * sm((t - .52) / .07), gauss(x, y, 17, 17)) for x, y in EYB]                  # a look at the sign
    else: r = BEN; pr = 1 + .055 * spring(u, 3.4, 6); w.turn(math.radians(2.2 * spring(u - .03, 2.6, 4)), 540, 1090, GH); w.shift(0, -14 * spring(u, 3.0, 5), GH); [w.shift(9 * (sm((u - .22) / .06) - sm((u - .58) / .06)), -5 * (sm((u - .22) / .06) - sm((u - .58) / .06)), gauss(x, y, 17, 17)) for x, y in EYB]
    if t < SNAP + .16 and t >= SNAP + .03: r = np.dstack([ink(r[..., :3].copy(), _lids)[..., :3], r[..., 3]])
    r = warpfig(r, w); im = over_(ROOM, aff(r, rot(540, 1900, 0, sx=2 - pr, sy=pr))); h = sm((t - POP - .12) / .13)
    if h > 0: v = max(0, t - POP - .30); tap = abs(math.sin(min(v, .45) / .15 * math.pi)) * (v < .45); im = over_(im, aff(HAND, rot(1080, 1130, -5 + 7 * tap, dx=420 * (1 - h) - 16 * tap, dy=60 * (1 - h) - 14 * tap)))
    im = cam(im, 1.02 + .02 * sm(t / POP) + .045 * sm(u / .10) - .008 * sm((u - .1) / .4), 560, 800, *(shake(u, .5) if u >= 0 else (0, 0))); im = flash_(flash_(flash_(im, t - SNAP, .8), u, 1.), t - SNAP3, .75); return star(im, 612, 1000, 84, t - SNAP3 + .12, .4)
def _lids(c):
    for x, y in EYB: c.save(); c.translate(x, y + 2); c.scale(33, 27); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.965, .70, .55); c.fill(); c.arc(x, y - 8, 27, .3, math.pi - .3); c.set_source_rgb(*INK); c.set_line_width(6); c.set_line_cap(1); c.stroke()
