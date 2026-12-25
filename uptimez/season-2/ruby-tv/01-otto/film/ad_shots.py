"""The commercial inside the show: Ruby presents Dr. Otto (hero.png), then a burst of three ad pictures and the BOOK NOW card. Pictures: Gemini, picked by Tomas 24 Dec 2026; hero.png with its headline taken off and the hair under it put back.
Everything moves on our own layers; the lips are lips.py."""
import sys; F_ = sys.modules.get('film') or sys.modules['__main__']; globals().update({k: v for k, v in vars(F_).items() if not k.startswith('__')})
AD = os.path.join(HERE_, 'ad') + '/'; CUTS = (0, 27 / 30, 41 / 30, 54 / 30); CARD = 36 / 30; AD_LEN = CUTS[3] + CARD; PRESS = .72
def afr(im, M): return cv2.warpAffine(im, np.float32(M), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def rot_(cx, cy, deg, sx=1., sy=1., dx=0, dy=0): a = math.radians(deg); c, s = math.cos(a), math.sin(a); return [[c * sx, -s * sy, cx - c * sx * cx + s * sy * cy + dx], [s * sx, c * sy, cy - s * sx * cx - c * sy * cy + dy]]
def oshut(c, eyes, r, sk):
    for x, y in eyes: c.arc(x, y, r * 1.15, 0, 7); c.set_source_rgb(*sk); c.fill(); c.arc(x, y - r * .3, r * .8, .25, math.pi - .25); c.set_source_rgb(*INK); c.set_line_width(r * .24); c.set_line_cap(1); c.stroke()
def _cut():
    """hero.png by its own ink: her regions and the ink round them are hers (she stands in front), the rest is his, the rays are the room's."""
    a = cv2.imread(AD + 'hero.png'); ink_ = a.max(2) < 78; n, l, z, _ = cv2.connectedComponentsWithStats(cv2.erode((~ink_).astype(np.uint8), np.ones((3, 3), np.uint8)), connectivity=4)
    at = lambda I: np.isin(l, I); D = lambda m: cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5)
    room = at([1, 89, 76, 99, 177, 179, 184, l[1535, 1077], l[1850, 1074]]) & (l > 0)                        # the regions by number (hero.png is fixed)
    her = at([22, 23, 64, 66, 69, 70, 71, 73, 93, 94, 109, 116, 117, 119, 125, 126, 129, 134, 140, 146, 147, 149, 171, 174, 180, 182]); hb = a[1140:1255, 585:785].astype(int); her[1140:1255, 585:785] |= hb[..., 2] > hb[..., 0] + 30      # her fingertips by colour
    her = cv2.dilate(her.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; m = her | (ink_ & (D(her) < 13)); m[1630:, 50:516] |= ink_[1630:, 50:516]; c, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); k = max(c, key=cv2.contourArea); M = np.zeros((H, W), np.uint8); cv2.drawContours(M, [k], -1, 255, -1); M = cv2.morphologyEx(M, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))); hole = cv2.dilate(at([99]).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; M[hole] = 0
    rm = cv2.dilate(room.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; his = ~rm & (M == 0); his[:640, :530] = 0; his[:, :490] = 0
    # under her edge: whoever stands nearest carries on
    small = cv2.resize(a, (W // 2, H // 2), interpolation=cv2.INTER_AREA); fill = cv2.resize(cv2.inpaint(small, cv2.resize(cv2.dilate(M, np.ones((7, 7), np.uint8)), (W // 2, H // 2), interpolation=cv2.INTER_NEAREST), 4, cv2.INPAINT_TELEA), (W, H), interpolation=cv2.INTER_CUBIC)
    hid = (M > 0) & (D(his) < D(rm & (M == 0))); o = his | hid; under = a.copy(); q = cv2.dilate(M, np.ones((9, 9), np.uint8)) > 0; under[q] = fill[q]; q = cv2.dilate(M, np.ones((25, 25), np.uint8)) > 0; q[:1130] = 0; q[1262:] = 0; q[:, :600] = 0; q[:, 800:] = 0; under[q] = np.median(a[1080:1120, 640:760].reshape(-1, 3), 0)          # behind her palm: his plain coat
    soft = lambda m: cv2.GaussianBlur(m.astype(np.uint8) * (255 if m.dtype == bool else 1), (3, 3), 0)
    return np.dstack([a, soft(M)]), np.dstack([under, soft(o)])
def _clean(r, o):
    """what stood behind the other one is drawn, not guessed (Tomas, 25 Dec, 0:06: her arm ran into his coat). His sleeve, coat and ear are redrawn where she hid them, his fingers are tucked under the arm; her arm gets one even ink line, without the stubs of his."""
    r, o = r.copy(), o.copy(); q = r[..., :3].astype(int); n = r[..., 3] > 128; blue = q[..., 0] > q[..., 2] + 25; own = n & (q.max(2) > 95) & ~blue; own = cv2.morphologyEx(own.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); d = cv2.distanceTransform(1 - own, cv2.DIST_L2, 5)
    for x0, y0, x1, y1, w in ((535, 1262, 720, 1515, 9), (470, 1350, 535, 1515, 9), (470, 1080, 535, 1350, 11), (560, 1190, 598, 1262, 8), (555, 560, 600, 880, 11.5)):
        z, e = r[y0:y1, x0:x1], d[y0:y1, x0:x1]; k = np.clip(w - e, 0, 1); paint = (e > .5) & ((z[..., 3] < 255) | blue[y0:y1, x0:x1]) | (e > w - 2.5); z[paint, :3] = [int(v * 255) for v in INK[::-1]]; z[..., 3] = np.where(paint, (k * 255).astype(np.uint8), z[..., 3])
    z = r[1130:1262, 585:790]; b, rd = z[..., 0].astype(float), z[..., 2].astype(float); h = (b > rd + 6) & (z[..., 3] > 0); k = np.clip(1 - (b - 40) / 170, 0, 1); z[..., 3] = np.where(h, np.minimum(z[..., 3], k * 255), z[..., 3]).astype(np.uint8); z[h, :3] = [int(v * 255) for v in INK[::-1]]      # the coat's blue rim on her fingertips
    co, sk, hr = [tuple(v / 255 for v in o[y, x, 2::-1]) for y, x in ((1120, 640), (700, 640), (560 + 85, 580))]; o[597:852, :586] = 0; o[585:600, :540] = 0; o[1150:1500, :520] = 0
    def line(c, w=14): c.set_line_join(1); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(w); c.stroke()
    def fill(c, P, col): c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgb(*col); c.fill()
    def f(c):
        c.move_to(562, 668); c.curve_to(524, 646, 508, 690, 512, 738); c.curve_to(516, 784, 540, 806, 576, 796); c.set_source_rgb(*sk); c.fill_preserve(); line(c, 13)            # his ear
        fill(c, [(560, 690), (606, 650), (606, 870), (592, 856), (574, 780)], sk); fill(c, [(600, 612), (618, 594), (624, 596), (624, 650), (607, 640)], sk); fill(c, [(549, 594), (616, 594), (600, 612), (607, 640), (582, 690), (562, 716)], hr); c.move_to(616, 595); c.line_to(600, 612); c.line_to(607, 640); c.line_to(582, 690); c.line_to(562, 718); line(c, 12); c.move_to(547, 590); c.line_to(562, 718); c.line_to(574, 790); c.line_to(589, 850); line(c)
        c.move_to(496, 1138); c.curve_to(484, 1230, 474, 1340, 480, 1430); c.curve_to(482, 1470, 494, 1488, 522, 1494); c.line_to(640, 1470); c.line_to(640, 1352); c.line_to(752, 1319); c.line_to(752, 1190); c.line_to(560, 1150); c.close_path(); c.set_source_rgb(*co); c.fill()
        fill(c, [(560, 1340), (700, 1330), (700, 1420), (560, 1480)], co); c.move_to(496, 1138); c.curve_to(484, 1230, 474, 1340, 480, 1430); c.curve_to(482, 1476, 500, 1500, 548, 1506); line(c); c.move_to(868, 1304); c.line_to(578, 1366); line(c)                                             # the arm's outside, the fold over the other sleeve
    p = cairo_layer(f); a = p[..., 3:] / 255.; b = o[..., 3:] / 255.; t = a + b * (1 - a); rgb = (p[..., :3] * a + o[..., :3] * b * (1 - a)) / np.maximum(t, 1e-3); return r, np.dstack([rgb.clip(0, 255), t * 255]).astype(np.uint8)
RH, OH = _clean(*_cut())
def _rays(cx, cy, turn, n=12, A=(222, 227, 198), B_=(236, 230, 231)):
    an = np.arctan2(yy - cy, xx - cx) + turn; k = np.clip(.5 + np.sin(an * n) * np.hypot(xx - cx, yy - cy) / n * .8, 0, 1)[..., None]; g = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * 330. ** 2)))[..., None] * .75; o = np.float32(A) * k + np.float32(B_) * (1 - k); return (o * (1 - g) + np.float32((176, 238, 250)) * g).astype(np.uint8)
def _noface():
    q = RH[930:1075, 150:420, :3].astype(np.float32); sk = np.float32((137, 180, 243)); d = np.abs(q - sk).max(2) > 26; c = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, l, z, _ = cv2.connectedComponentsWithStats(c); k = l[50, 133]; m = cv2.dilate((l == k).astype(np.uint8), np.ones((9, 9), np.uint8)); y = np.arange(145)[:, None]; m[128:] = 0; m[:25] = 0; ok = (~d & (m == 0)).astype(np.float32)[..., None]; g = cv2.GaussianBlur(q * ok, (0, 0), 22) / np.maximum(cv2.GaussianBlur(ok, (0, 0), 22)[..., None], 1e-4); a = cv2.GaussianBlur(m * 1., (5, 5), 0)[..., None]; r = RH.copy(); r[930:1075, 150:420, :3] = q * (1 - a) + g * a; return r
RB = _noface(); G1, G2, G3, G4, G5 = gauss(290, 790, 270, 300), gauss(655, 1230, 110, 110), gauss(268, 1260, 85, 150), gauss(820, 640, 250, 290), gauss(20, 1180, 90, 240); EH, EO = [(213, 846), (376, 858)], [(726, 727), (914, 727)]
def two(t, line, tt):
    """'This man changed my life!': a nod on every stress, the palm shows him; he looks at her, takes it with his brows, breathes in, turns to us. The rays go round."""
    p = line.pose(tt); p = np.array(POSE[''], float) if p is None else p; r = RB.copy(); X0, Y0 = 283, 974; b_ = np.zeros((220, 320, 4), np.uint8); s = cairo.ImageSurface.create_for_data(b_, cairo.FORMAT_ARGB32, 320, 220); c = cairo.Context(s); c.translate(160, 70); c.rotate(math.radians(4.5)); c.scale(.93, .93); draw_ruby(c, p); s.flush(); a = b_[..., 3:] / 255.; z = r[Y0 - 70:Y0 + 150, X0 - 160:X0 + 160, :3]; z[:] = (z * (1 - a) + b_[..., :3]).clip(0, 255)
    if .04 > abs(t - .95) or .04 > abs(t - 2.0): r = np.dstack([shut(r[..., :3].copy(), EH, 64, 42, 9, (290, 780)), r[..., 3]])
    b, sw, d1, sd = beats(line, tt), swing(line, tt), beats(line, tt, .05), swing(line, tt, .10); out = sm((t - .10) / .16); w = Warp(); w.shift(3 * sw, 15 * b, G1); w.turn(math.radians(1.5 * sm((t - .3) / .2) - 1.5 * sm((t - 1.6) / .3) + 2.0 * sw), 290, 1080, G1); w.shift(-13 * (sd - sw), 5 * d1, G5); w.turn(math.radians(13 - 13 * out - 9 * d1), 480, 1430, G2); w.shift(2 * sw, -11 * d1, G3); r = warpfig(r, w)
    lk = 14 * (sm((t - .42) / .07) - sm((t - 1.45) / .07)); up = sm((t - 1.02) / .07) * (1 - .55 * sm((t - 1.16) / .06) + .55 * sm((t - 1.26) / .06)) * (1 - sm((t - 1.75) / .12)); o = F_.oact(OH, EO, (70, 93, 33), -lk, up, min(abs(t - .16), abs(t - 1.47), abs(t - 2.3)) < .045, 61)
    v = Warp(); v.turn(math.radians(-3.4 * (sm((t - .42) / .14) - sm((t - 1.45) / .16)) + 1.6 * spring(t - 1.6, 2.4, 4)), 820, 1000, G4); v.shift(0, -9 * sm((t - .95) / .14) * (1 - sm((t - 1.8) / .3)), G4); o = warpfig(o, v); br = 1 + .034 * sm((t - .95) / .16) * (1 - sm((t - 1.85) / .35)) + .02 * spring(t - .1, 2.4, 4) + .005 * math.sin(t * 5); z = 1.015 + .03 * sm(t / 2.6)
    im = over_(over_(_rays(800, 640, -t * .10), afr(o, rot_(800, 1920, 0, 2 - br, br))), afr(r, rot_(290, 1920, .5 * sd, 1 + .008 * d1, 1 - .014 * d1))); return cam(im, z, 560, 800)
# ---------------------------------------------------------------- the burst and the card
PIC = [cv2.imread(AD + n + '.jpg') for n in ('otto_wave', 'otto_brush', 'otto_hands_up')]; WORD = (('THE OTTO', 'SMILE!'), ('CLEAN!',), ('CHEAP!',))                      # cut on the voice: The new Otto Smile! / Clean! / Cheap! / Book now!
HANDS = [((150, 960, 95, 105, 250, 1340),), ((345, 1040, 95, 150, 470, 1390),), ((130, 1050, 95, 105, 215, 1380), (950, 1050, 95, 105, 865, 1380))]
def _card():
    q = cv2.imread(AD + 'book_now.jpg'); c, _ = cv2.findContours(np.uint8([[0]]), 0, 1)
    def f(c):                                                                       # the seal's band: CANDY! for CHECKUP SPECIAL
        P = [(757, 1541), (1016, 1503), (1006, 1540), (1026, 1577), (768, 1616), (778, 1578)]; c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgb(.945, .78, .27); c.fill(); c.save(); c.translate(893, 1561); c.rotate(math.radians(-8.4)); text(c, 'CANDY!', 0, 25, 78, tuple(INK), line=0); c.restore()
    q = ink(q, f)[..., :3]; s = .71; x0 = int((W - W * s) / 2); y0 = 262; o = np.zeros((H, W, 3), np.uint8); k = cv2.resize(q, (int(W * s), int(H * s)), interpolation=cv2.INTER_AREA); cx, cy = x0 + 559 * s, y0 + (969 - 204) * s; xe = np.clip(xx, x0 + 5, x0 + W * s - 6); f_ = np.where(np.abs(xx - cx) > 1, (xe - cx) / np.where(np.abs(xx - cx) < 1, 1, xx - cx), 1); ye = np.clip(cy + (yy - cy) * f_, y0 + 2, y0 + (1919 - 204) * s); o = cv2.remap(k, ((xe - x0)).astype(np.float32), (ye - y0 + 204 * s).astype(np.float32), cv2.INTER_LINEAR)
    o[1470:] = (110, 124, 24); o[1464:1474] = (69, 199, 241); T_ = lambda x, y: (x0 + x * s, y0 + (y - 204) * s); return o, T_
CARD_, T_ = _card(); BTN = [int(v) for v in (*T_(236, 1709), *T_(846, 1852))]; SEAL = [int(v) for v in (*T_(734, 1406), *T_(1044, 1674))]
def _pop(im, src, box, k):
    x0, y0, x1, y1 = box; q = cv2.resize(src[y0:y1, x0:x1], None, fx=k, fy=k, interpolation=cv2.INTER_LINEAR); h, w = q.shape[:2]; X, Y = (x0 + x1 - w) // 2, (y0 + y1 - h) // 2; m = np.zeros((h, w), np.uint8); e = int(4 * k)
    if box is BTN: cv2.rectangle(m, (e + 26, e), (w - e - 26, h - e), 255, -1); cv2.rectangle(m, (e, e + 26), (w - e, h - e - 26), 255, -1); [cv2.circle(m, (a, b), 26, 255, -1) for a in (e + 26, w - e - 26) for b in (e + 26, h - e - 26)]
    else: m[:] = ((np.abs(q.astype(int) - src[y0 + 4, x0 + 4]).max(2) > 30) * 255).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    a = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.; z = im[Y:Y + h, X:X + w]; z[:] = z * (1 - a) + q * a
def advert(t):
    i = max(j for j in range(4) if t + 1e-6 >= CUTS[j]); u = t - CUTS[i]; z = 1.03 + .15 * math.exp(-u * 17)
    if i < 3:
        w = Warp(); [w.turn(math.radians((1 if j == 0 else -1) * 9 * math.sin(u * 24)), ex, ey, gauss(x, y, a, b)) for j, (x, y, a, b, ex, ey) in enumerate(HANDS[i])]; im = cv2.warpAffine(w.do(PIC[i]), np.float32(rot_(540, 900, (1.4, -1.4, 1.4)[i] * math.exp(-u * 9), z, z)), (W, H), borderMode=cv2.BORDER_REPLICATE); k = 1.18 * sm(u / .08) - .18 * sm((u - .08) / .07)
        def f(c): c.translate(500, 1285); c.rotate(-.07 if i % 2 == 0 else .05); c.scale(max(.01, k), max(.01, k)); [text(c, w_, 0, 50 + (j - (len(WORD[i]) - 1) / 2) * 140, 158, (1, .85, .25), line=22) for j, w_ in enumerate(WORD[i])]
        return ink(im, f)[..., :3]
    im = CARD_.copy(); s = 1.0 + .20 * abs(spring(u - .16, 3.2, 5)) if u > .16 else 1.; _pop(im, CARD_, SEAL, s); d = u - PRESS; _pop(im, CARD_, BTN, 1 + .035 * (1 + math.sin(u * 15)) * (d < 0) + (.10 * math.exp(-d * 7) if d > .06 else 0)); im = cam(im, 1 + .10 * math.exp(-u * 17), 540, 860)
    return star(im, 486, 925, 70, u - .35, .55)
