"""E02 Risen 6b, the bag, staging A (Tomas 23 Dec: "taip"): Mom's eyeline through the office glass, the window filling the frame.
The bodyguard faces us, hands folded over the bag's handles, and lowers it at the Client's feet; the Client (back of the head over
his chair) does not turn; Father in profile, calm; Mom's curls at the bottom edge. No code hands and no new paint:
the guard's hands are the approved cut-out (ctm_big_hands, guard_clasp), heads from the turnaround sheets (uptimez library_v2).
Outside review 23 Dec (8.5, KEEP): the straight, lift-like drop stays as the gag; the note sways and settles, the bag lands on a
visible floor clear of the sill, the pane's veil is lighter.
  shot(q, sway): q 0..1 = the bag up -> down, sway = the note's extra turn (rad); at(u) = the shot at u seconds.      python3 e02_bag_shot_v1.py <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(HERE, "..", ".."); _o = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e2/bag"
sys.argv = [sys.argv[0], "/tmp/e2/sk"]; sys.path.insert(0, HERE)
import e02_sketches_v2 as E
import cairo, cv2, numpy as np, math
import bag_sheet_v3 as BG, bp_set as bs, dh_cast as dc, ctm_big_hands as CB
CB.install()
LIB = os.path.join(os.environ.get("UPTIMEZ_CANON", "/home/claude/uptimez"), "the-blueprint", "rough_work", "pic_hands")
CAM = (753, 253.4, 6.2); PX = 2 * CAM[2]; X0, Y0 = CAM[0] - 540 / PX, CAM[1] - 960 / PX; SILL = (314 - Y0) * PX
INK = (.13, .10, .09)


def cell(sheet, r, c, n=4, up=6, seeds=((6, 6),), colours=14):
    """one library cell off its paper, enlarged with clean flat colours and hard edges"""
    im = cv2.imread(os.path.join(LIB, sheet)); s = im.shape[0] / n; m = 5
    a = im[int(r * s) + m:int((r + 1) * s) - m, int(c * s) + m:int((c + 1) * s) - m]
    b = cv2.resize(a, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC); b = cv2.bilateralFilter(b, 13, 40, 9)
    h, w = b.shape[:2]; mk = np.zeros((h + 2, w + 2), np.uint8)
    for x, y in ((8, 8), (w - 9, 8)): cv2.floodFill(b.copy(), mk, (x, y), 0, (16, 16, 16), (16, 16, 16), 4 | cv2.FLOODFILL_FIXED_RANGE | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    al = 255 - cv2.dilate(mk[1:-1, 1:-1], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); sharp = cv2.addWeighted(b, 2.2, cv2.GaussianBlur(b, (0, 0), up * .9), -1.2, 0)
    pts = sharp[al > 0].reshape(-1, 3).astype(np.float32); cv2.setRNGSeed(3)
    _, _, cen = cv2.kmeans(pts[::37], colours, None, (3, 30, .5), 3, cv2.KMEANS_PP_CENTERS)
    lab = np.argmin(np.stack([cv2.GaussianBlur(((sharp.astype(np.float32) - k) ** 2).sum(2), (0, 0), 1.6) for k in cen]), 0)
    out = cv2.GaussianBlur(cen[lab].astype(np.uint8), (0, 0), 1.1)
    return np.dstack([out, cv2.GaussianBlur(al, (0, 0), 1.4)])


_KEEP = []
KNEES = [False]                                    # True from e02_rough_v4.py on


def surf(a):
    k = a[..., 3:].astype(np.uint16); p = a.copy(); p[..., :3] = (a[..., :3].astype(np.uint16) * k // 255).astype(np.uint8); p = np.ascontiguousarray(p)
    s = cairo.ImageSurface.create_for_data(p, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); _KEEP.append(p); return s


def put(c, a, x, y, w):
    """a cut-out with its left top at x, y and width w (frame px)"""
    z = w / (a.get_width() if isinstance(a, cairo.Surface) else a.shape[1]); c.save(); c.translate(x, y); c.scale(z, z); c.set_source_surface(a, 0, 0) if isinstance(a, cairo.Surface) else c.set_source_surface(surf(a), 0, 0)
    c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def shape(c, pts, col, lw=7):
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*pts[0])
    for p in pts[1:]: c.curve_to(*p) if len(p) == 6 else c.line_to(*p)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


CLIENT = cell("client_gemini/library_v2/client_library_T_turn.png", 3, 3); CLIENT = CLIENT[:int(CLIENT.shape[0] * .60)]; FATHER = cell("father_gemini/library_v2/father_library_T_turn.png", 3, 2)[:, ::-1]
GX, GF, GS = 545, 1700, 2.75                       # the guard: x, feet, scale; his clasped hands stand 195 units over the feet
DROP = 214; FLOOR = 1580; VEIL = .40


def note(c, x, y, z, a):
    """the hundred in the zip (bag_sheet_v3's drawing, on its own so that it can sway about the zip)"""
    import kit
    c.save(); c.translate(x, y); c.scale(z, z); c.translate(68, -BG.Hb + 10); c.rotate(.24 + a); c.scale(1.5, 1.5); b = a * 16
    c.move_to(-13, 6); c.curve_to(-15, -10, -10 + b, -22, -14 + b, -38); c.line_to(12 + b, -41); c.curve_to(15 + b, -24, 10, -12, 13, 6); c.close_path()
    c.set_source_rgb(*[min(1, v * 1.08) for v in BG.NOTE]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
    c.set_source_rgb(*BG.NOTE_DK); c.set_line_width(1.2); c.move_to(-10, 4); c.curve_to(-11, -10, -6.5 + b, -21, -10 + b, -34); c.line_to(8.5 + b, -36.5); c.curve_to(11 + b, -23, 6.5, -11, 9.5, 4); c.stroke()
    kit.text(k_(c), "100", -.5 + b * .7, -27, 10, (.16, .22, .16), bold=True, rot=-.10); c.restore()


def room(q, sway):
    """the office behind the pane, in frame pixels"""
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(sf)
    c.set_source_rgb(*[v * .80 for v in bs.WALL]); c.paint()
    shape(c, [(-40, 1190), (1120, 1190), (1120, 1250), (-40, 1250)], (.47, .30, .18)); shape(c, [(-40, 1250), (1120, 1250), (1120, FLOOR), (-40, FLOOR)], (.33, .21, .12))      # the desk
    c.set_source_rgb(.17, .11, .07); c.rectangle(270, 1254, 560, FLOOR - 1256); c.fill()                               # its kneehole
    c.set_source_rgb(.50, .42, .33); c.rectangle(0, FLOOR + 3, 1080, 400); c.fill()                                   # the floor
    d = DROP * q; hy = GF - 195 * GS + d; bz = 2.35; by = hy + 34 + (BG.Hb + 9) * bz; land = GF - 195 * GS + DROP + 34 + (BG.Hb + 9) * bz
    c.save(); c.translate(GX, land + 4); c.scale(265 - 40 * (1 - q), 20); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(.10, .07, .05, .20 + .30 * q); c.fill()
    yf = 1692 - 76 * q                                                                                                # his soles stay on the floor: the squat is behind the bag
    c.save(); c.rectangle(0, 0, 1080, yf - 8); c.clip(); dc.guard(k_(c), GX, GF + d, GS, seed=1600); c.restore()      # all of him ...
    for sg in (-1, 1):
        c.save(); c.translate(GX + sg * 78, yf); c.scale(74, 24); c.arc(0, 0, 1, math.pi, 0); c.close_path(); c.restore(); c.set_source_rgb(.12, .11, .13); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    if GRIP[0]:                                                                                                        # the old folded hands go under his jacket
        c.set_source_rgb(.105, .105, .12); c.rectangle(GX - 150, hy - 116, 300, 188); c.fill()
    if KNEES[0]:                                                                                                       # 23 Dec, mute test (4 of 4: "he sinks into the floor"): the knees come up and out, a squat
        kq = min(1, max(0, q)); ky = 1340 - 130 * kq; o = 78 + 150 * kq ** .8
        for sg in (-1, 1):
            K = lambda x: GX + sg * x
            shape(c, [(K(40), yf - 6), (K(30), yf - 120, K(o - 78), ky + 90, K(o - 62), ky + 16), (K(o - 50), ky - 40 * kq, K(o + 44), ky - 40 * kq, K(o + 56), ky + 24), (K(o + 60), ky + 130, K(124), yf - 110, K(118), yf - 6)], (.215, .22, .255), 7)
            c.set_source_rgb(.33, .34, .39); c.set_line_width(4); c.move_to(K(o), ky + 4); c.curve_to(K(o), ky + 80, K(84), yf - 120, K(80), yf - 20); c.stroke()
    note(c, GX, by, bz, sway); BG.bag(k_(c), GX, by, bz, "closed", "green")
    if GRIP[0]: fists(c, hy, by)
    else: c.save(); c.rectangle(GX - 130, hy - 130, 260, 190); c.clip(); HANDS(c, d); c.restore()                              # ... and his hands again, over the handles
    # the Client: his chair's back, the back of his head over it, one white sleeve on the armrest
    shape(c, [(270, 1240), (360, 1210, 405, 1290, 392, 1390), (380, 1450), (270, 1450)], (.95, .94, .90)); shape(c, [(260, 1440), (412, 1440), (412, 1490), (260, 1490)], (.16, .12, .10))
    put(c, CS, -150, 745, 640)
    shape(c, [(-25, 1800), (-17, 1190), (-5, 1120, 45, 1105, 160, 1105), (275, 1105, 325, 1120, 337, 1190), (345, 1800)], (.27, .17, .11), 9)
    c.set_source_rgb(.36, .24, .16); c.set_line_width(7); c.move_to(25, 1200); c.curve_to(70, 1165, 250, 1165, 297, 1200); c.stroke()
    put(c, FS, 722, 975, 740); sf.flush()
    return np.ndarray((1920, 1080, 4), np.uint8, sf.get_data())[..., :3].astype(np.float32)


def k_(c):
    from kit import Ctx
    return Ctx(c, 0)


_h = cv2.imread(os.path.join(CB.G, "guard_clasp_cut.png"), -1); _hs = surf(_h)
def HANDS(c, d):
    x, f, s = CB.GUARD_AT; z = GS / s; c.save(); c.translate(GX - x * z, GF + d - f * z); c.scale(z, z); c.set_source_surface(_hs, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


GRIP = [False]                                     # True: a fist on each handle (Tomas 23 Dec: "rankas, laikancias krepsi"), from the guard's own library sheet D, cell 15 (the door bar), turned
_F = []


def fist():
    """the library fist round a bar, its cuff, without the bar and the sleeve"""
    if not _F:
        up = 8; k = up * 1254 / 1400.; m = 5 * up; c = cell("big_men_gemini/library_v1/guard_library_D_basic.png", 3, 2, up=up)
        h = c[int(195 * k - m):int(280 * k - m), int(250 * k - m):int(350 * k - m - 40)].copy(); mk = np.zeros(h.shape[:2], np.uint8)
        P = [(118, 330), (128, 225), (150, 208), (186, 206), (215, 150), (250, 114), (296, 98), (335, 108), (362, 134), (430, 138), (480, 134), (520, 150), (536, 205), (528, 252), (542, 310), (524, 370), (526, 420), (505, 470), (440, 490), (360, 482), (300, 462), (268, 474), (205, 482), (168, 468), (140, 420)]
        cv2.fillPoly(mk, [np.int32(P)], 255, cv2.LINE_AA); h[..., 3] = np.minimum(h[..., 3], cv2.GaussianBlur(mk, (0, 0), 1.2)); _F.append(surf(h))
    return _F[0]


def fists(c, hy, by):
    """two straight arms down to the two handles, a fist round the top of each"""
    for sg in (-1, 1):
        X = lambda x: GX + sg * x
        shape(c, [(X(178), hy - 250), (X(196), hy - 170, X(170), hy - 90, X(118), hy - 22), (X(26), hy - 30), (X(40), hy - 110, X(72), hy - 170, X(84), hy - 230)], (.105, .105, .12), 6)
        c.save(); c.translate(X(68), hy + 34); c.scale(sg, 1); c.rotate(math.pi / 2 + .16); c.scale(.33, .33); c.translate(-400, -310); c.set_source_surface(fist(), 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def mom(im):
    a = E.MS.cut("judge"); al = a[..., 3]; ys, xs = np.nonzero(al > 100); t = ys.min(); z = 640 / 900.; x, y = 40, 1752
    b = cv2.resize(a[t:t + 420, 380:1340], None, fx=z, fy=z, interpolation=cv2.INTER_AREA)[:1920 - y]; h, w = b.shape[:2]
    g = b[..., :3].astype(int); skin = cv2.dilate(((g[..., 2] > 170) & (g[..., 2] - g[..., 0] > 45)).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; b[skin, :3] = (108, 112, 118)   # from behind: hair, no forehead
    m = b[..., 3:] / 255.; r = im[y:y + h, x:x + w]; im[y:y + h, x:x + w] = (r * (1 - m) + b[..., :3] * m).astype(np.uint8); return im


CS, FS = surf(CLIENT), surf(FATHER)


def plates(cam=None):
    """the hall side once: what the pane adds (v) and lets through (t), measured with a white and a black room behind it"""
    out = []; keep = bs.BLINDS[0], bs.INSIDE[0]; bs.BLINDS[0] = "raised"
    try:
        for g in (1, 0):
            def flat(k, g=g): k.c.set_source_rgb(g, g, g); k.c.rectangle(500, 0, 600, 600); k.c.fill()
            bs.INSIDE[0] = flat; out.append(E.SP.render(cam or CAM, E.SP.LAYOUTS["D"]["tv"], [])[..., :3].astype(np.float32))
    finally: bs.BLINDS[0], bs.INSIDE[0] = keep
    t = (out[0] - out[1]) / 255; v = out[1]; pane = np.clip((t.mean(2) - .02) / .66, 0, 1)[..., None]
    fade = np.median(v[:338][pane[:338, :, 0] < .1], 0); wall = v.copy(); wall[:338] = v[:338] * .55 + fade * .45              # the blinds' lines paler, as bag_sheet_v3
    s = np.where(pane > .97, VEIL, 1.0); return np.where(pane < .02, wall, v * s), 1 - (1 - t) * s * (pane > .02) - (pane <= .02)


_P = []


def shot(q=0.0, sway=0.0):
    if not _P: _P.extend(plates())
    return mom(np.clip(_P[0] + room(q, sway) * _P[1], 0, 255).astype(np.uint8))


T0, T1 = .25, .72                                  # the drop; then he holds, dead still, only the note swings


def motion(u):
    q = lambda u: (lambda x: x * x * (2.2 - 1.2 * x))(min(1, max(0, (u - T0) / (T1 - T0)))); a = 0.0
    if T0 < u <= T1: a = .34 * math.sin(math.pi * .5 * (u - T0) / (T1 - T0))                                              # it trails up behind the falling bag
    elif u > T1: a = .34 * math.exp(-(u - T1) * 3.4) * math.cos((u - T1) * 17)
    bump = -.045 * math.sin(math.pi * (u - T1) / .10) if T1 < u < T1 + .10 else 0
    return q(u) + bump, a


def at(u): return shot(*motion(u))


if __name__ == "__main__":
    os.makedirs(_o, exist_ok=True); U = (0, .5, .65, .8, .95, 1.7); F = [at(u) for u in U]
    for u, f in zip(U, F): cv2.imwrite(os.path.join(_o, "6b_u%03d.png" % (u * 100)), f)
    cv2.imwrite(os.path.join(_o, "6b_all.png"), np.hstack([cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA) for f in F]))
