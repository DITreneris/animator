"""Sofía, season 2 (D30; the season looks grill of 21 Dec: A hybrid, a code rig re-dressed; Gemini faces only on held
close-ups). Her S2 look as Gemini drew it for E01 (`split/gemini/e01_hall_sofia_s2_gemini_v1.png`): a charcoal suit
(jacket with lapels, a pencil skirt), a white blouse, a gold chain with a red drop pendant, red drop earrings on gold
studs, the high blonde ponytail with its gold cuff, black tights, black court shoes, no badge (season 2 has none), the
Gemini bank's dark red manicure and gold bracelet; no pearls, no belt, no boots.
A season module: it reuses sofia_fs's body proportions, head, ponytail, hair and faces (fs_face / kit faces) and draws
the S2 costume itself; nothing shared is edited (sofia_fs's colours are patched only inside the call and restored).
Hands: the canon only (canon_enforce): `quiet` (v8) at rest, `pinch` v9.1 for a thin thing (the spoon), set per call
with hands=(left_job, right_job); the job "pinch" draws the spoon from the contact along the forearm.
  sofia(k, x, feet, s, pose, face_kind, look, lag, seed, badge, hands=("quiet", "quiet"), spoon=30,
        gem=None, gem_face_no=None)
Opt-in (D82, 22 Dec): gem=(left_id, right_id) lays library v3 hand cuts on the wrists (None on a side keeps the canon
hand); gem_face_no lays a library face over the rig's face. Without them it draws exactly as before."""
import math, os, sys
import cairo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import kit
import brand
import sofia_fs as sfs
import sofia_v4 as sf
import hands_ps as hp
import canon_hands as CH
from kit import INK, cut, rect, ellipse, text

CHARCOAL = (0.20, 0.22, 0.28)
CHARCOAL_DARK = (0.12, 0.13, 0.17)
CHARCOAL_LIGHT = (0.34, 0.37, 0.45)
BLOUSE = (0.98, 0.98, 0.97)
PENDANT_RED = (0.80, 0.10, 0.14)
NAIL = (0.62, 0.06, 0.10)                     # dark red, as the Gemini hand bank paints them (library_v2 S, T, W)
SHOE = (0.06, 0.06, 0.07)
TIGHTS = (0.40, 0.31, 0.29)                 # sheer black over skin, as E01 drew them
STATE = {}


def earring_s2(k, x, y, lgx=0.0, spark=0.0, seed=0):
    """A gold stud and a red drop under it (E01's Gemini look), swinging with lag."""
    c = k.c
    ellipse(k, x, y, 3.8, 3.8, sf.GOLD, seed, shadow=False, lw=1.4)
    c.save(); c.translate(x, y + 4); c.rotate(-lgx * 0.04)
    c.set_source_rgb(*INK); c.set_line_width(1.6); c.move_to(0, 0); c.line_to(0, 7); c.stroke()
    cut(k, [(0, 6), (5.2, 14), (4.2, 21), (0, 24), (-4.2, 21), (-5.2, 14)], PENDANT_RED, shadow=False, lw=1.6)
    c.set_source_rgba(1, 1, 1, 0.55 + 0.4 * spark); c.arc(-1.6, 14, 1.6, 0, 2 * math.pi); c.fill()
    c.restore()


def arm_s2(k, sx, sy, a1, a2, seed, ln=48, w=15):
    """The suit's sleeve to a white cuff; the canon hand for this side's job. The first arm call draws the S2
    costume first (sofia_fs draws its coat, then the arms: the costume goes between them, over the coat and belt)."""
    if not STATE.get("costumed"):
        STATE["costumed"] = True
        _costume(k, sfs.BODY_TOP, STATE.get("seed", 7), STATE.get("badge", True))
    d_ = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    ex, ey = sx + d_(a1)[0] * ln, sy + d_(a1)[1] * ln
    hx, hy = ex + d_(a1 + a2)[0] * ln, ey + d_(a1 + a2)[1] * ln
    for (ax, ay, bx, by), ww in (((sx, sy, ex, ey), w), ((ex, ey, hx, hy), w * 0.92)):
        g = math.atan2(by - ay, bx - ax)
        nx, ny = -math.sin(g) * ww / 2, math.cos(g) * ww / 2
        cut(k, [(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], CHARCOAL,
            shadow=False, lw=2)
    g = math.atan2(hy - ey, hx - ex)
    nx, ny = -math.sin(g) * (w / 2 + 1.0), math.cos(g) * (w / 2 + 1.0)
    cx, cy = hx - math.cos(g) * 7, hy - math.sin(g) * 7
    cut(k, [(cx + nx, cy + ny), (hx - math.cos(g) * 2 + nx, hy - math.sin(g) * 2 + ny),
            (hx - math.cos(g) * 2 - nx, hy - math.sin(g) * 2 - ny), (cx - nx, cy - ny)], BLOUSE, shadow=False, lw=1.6)
    d = (math.cos(g), math.sin(g))
    px, py = hx + d[0] * 3, hy + d[1] * 3
    side = -1 if sx < 0 else 1
    job = STATE["hands"][0 if side < 0 else 1]
    if job == "none":                            # a work frame for a Gemini hand paint (the canon method): no hand
        return px, py
    if job == "pinch":
        import hands_v9_pinch as h9
        off = h9.RIM_X * w * 1.25                              # the contact: RIM_X hand widths along the forearm
        x0, y0 = px + d[0] * off, py + d[1] * off
        ln_ = STATE.get("spoon", 30)
        x1, y1 = x0 + d[0] * ln_, y0 + d[1] * ln_
        c = k.c; c.set_line_cap(1)
        c.set_source_rgb(*INK); c.set_line_width(5.2); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
        c.set_source_rgb(0.80, 0.82, 0.86); c.set_line_width(2.8); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
        c.save(); c.translate(x1 + d[0] * 5, y1 + d[1] * 5); c.rotate(g); c.scale(1.0, 0.62)
        c.arc(0, 0, 7, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.80, 0.82, 0.86); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.0); c.stroke()
        CH.pinch(k, px, py, w * 1.25, sfs.SKIN, d, side, STATE.get("pinch_pose", "grip"))
    elif STATE.get("gem") and STATE["gem"][0 if side < 0 else 1]:
        gem_hand(k, STATE["gem"][0 if side < 0 else 1], px, py, w, g)       # D82: the Gemini cut on the wrist
        return px, py
    else:
        hp.draw(k, job, px, py, w * 1.25, sfs.SKIN, d, side)
    nails(k, px, py, w * 1.25, d, side, job)
    if side < 0:
        bracelet(k, ex, ey, hx, hy, w * 0.92)
    return px, py


LIB3 = os.environ.get("SOFIA_LIB3", "/home/claude/uptimez/the-blueprint/rough_work/pic_hands/sofia_gemini/library_v3")
_CACHE = {}


def _gem_hand_src(n):
    """The cut (cairo surface, premultiplied), its wrist point, and where the skin starts above the sleeve stub."""
    if n in _CACHE:
        return _CACHE[n]
    import json, numpy as np, cv2
    meta = json.load(open(os.path.join(LIB3, "hands", "cut", "hands.json")))[str(n)]
    im = cv2.imread(os.path.join(LIB3, "hands", "cut", "%s.png" % n), cv2.IMREAD_UNCHANGED)
    wx, wy = meta["wrist"]; down = meta["dir"] == "down"
    if down:                                                  # turn it so the forearm comes from the bottom
        im = cv2.rotate(im, cv2.ROTATE_180); wx, wy = im.shape[1] - 1 - wx, im.shape[0] - 1 - wy
    sk = np.array([150, 185, 235])                              # BGR of the Gemini skin
    skin = (np.abs(im[..., :3].astype(int) - sk).sum(2) < 90) & (im[..., 3] > 128)
    col = skin[:, max(0, wx - 6):wx + 7].any(1)
    ys = np.where(col[:wy])[0]
    top_of_stub = int(ys.max()) if len(ys) else wy - 20       # the first skin above the cuff, on the wrist line
    a = im[..., 3:4].astype(np.float32) / 255.0
    pre = np.dstack([(im[..., :3] * a).astype(np.uint8), im[..., 3]])
    pre = np.ascontiguousarray(pre)
    surf = cairo.ImageSurface.create_for_data(bytearray(pre.tobytes()), cairo.FORMAT_ARGB32, pre.shape[1], pre.shape[0],
                                              pre.shape[1] * 4)
    _CACHE[n] = (surf, wx, wy, top_of_stub, meta["sleeve_w"])
    return _CACHE[n]


S1 = os.environ.get("SOFIA_S1", "/home/claude/out/s1hands")
HAND_LEN = 1.7


def _s1_src(n):
    """Her own approved hands (sofia_hands_s1.py): 'name' or 'name~' (mirrored for the other side)."""
    if n in _CACHE:
        return _CACHE[n]
    import json, numpy as np, cv2
    mir = n.endswith("~"); name = n.rstrip("~")
    meta = json.load(open(os.path.join(S1, "hands_s1.json")))[name]
    im = cv2.imread(os.path.join(S1, name + ".png"), cv2.IMREAD_UNCHANGED)
    (wx, wy), ang = meta["wrist"], meta["axis_deg"]
    if mir:
        im = cv2.flip(im, 1); wx = im.shape[1] - 1 - wx; ang = 180 - ang
    a = im[..., 3:4].astype(np.float32) / 255.0
    pre = np.ascontiguousarray(np.dstack([(im[..., :3] * a).astype(np.uint8), im[..., 3]]))
    surf = cairo.ImageSurface.create_for_data(bytearray(pre.tobytes()), cairo.FORMAT_ARGB32, pre.shape[1], pre.shape[0],
                                              pre.shape[1] * 4)
    a_ = im[..., 3] > 128; ys_, xs_ = np.nonzero(a_)
    L = float(((xs_ - wx) * math.cos(math.radians(ang)) + (ys_ - wy) * math.sin(math.radians(ang))).max())
    _CACHE[n] = (surf, wx, wy, math.radians(ang), L)
    return _CACHE[n]


HANDS_CUT = os.environ.get("SOFIA_S2_HANDS", os.path.join(HERE, "..", "gemini-orders", "s2-hands-cut"))


def pose_hands(k, n, x, feet, s):
    """Her painted hands for pose n (order 13, the canon method): the cut was made on a work frame drawn at the
    frame's (x, feet, s); here it is painted in this call's coordinates, so it follows the camera. Only for the pose it
    was painted for (hands.json keeps the pose)."""
    import json
    meta = json.load(open(os.path.join(HANDS_CUT, "hands.json")))[n]
    key = ("cut", n)
    if key not in _CACHE:
        _CACHE[key] = cairo.ImageSurface.create_from_png(os.path.join(HANDS_CUT, n + ".png"))
    r = s / meta["s"]
    c = k.c
    c.save(); c.translate(x - meta["x"] * r, feet - meta["feet"] * r); c.scale(r, r)
    pat = cairo.SurfacePattern(_CACHE[key]); pat.set_filter(cairo.FILTER_BEST); c.set_source(pat); c.paint(); c.restore()


def gem_hand(k, n, px, py, w, g):
    if isinstance(n, str):                       # her own hands (S1): the paint's forearm axis turned onto the rig's
        surf, wx, wy, ax, L = _s1_src(n)
        sc = (HAND_LEN * w) / max(L, 1)          # wrist to fingertip = HAND_LEN forearm widths (her slim, long hand)
        c = k.c
        c.save(); c.translate(px, py); c.rotate(g - ax); c.scale(sc, sc); c.translate(-wx, -wy)
        pat = cairo.SurfacePattern(surf); pat.set_filter(cairo.FILTER_BEST); c.set_source(pat); c.paint(); c.restore()
        return
    """D82: a Gemini cut laid on the wrist. Its sleeve stub's width = the rig's cuff width; the first skin above its
    stub lands on the rig's wrist (px, py); the cut's 'up' turned onto the forearm's direction g."""
    surf, wx, wy, ys, sw = _gem_hand_src(n)
    sc = (w + 2.0) / max(sw, 1)
    c = k.c
    c.save(); c.translate(px, py); c.rotate(g + math.pi / 2); c.scale(sc, sc)
    c.translate(-wx, -ys)
    c.rectangle(-10, -10, surf.get_width() + 20, ys + 10 + 3)   # the cut's own sleeve stub stays out: the rig's cuff is the cuff
    c.clip()
    c.set_source_surface(surf, 0, 0); c.paint(); c.restore()


FEATURES_ONLY = True                          # 22 Dec: the whole face read as a patch (tone, edge); features only
RIG_EYES = ((-17.0, 5.0), (17.0, 5.0))        # her rig's eye centres, rig units from the head point (measured 22 Dec)
INK_RGB = (0.17, 0.12, 0.10)                  # kit INK
LIP_RGB = (0.86, 0.10, 0.12)
WHITE_RGB = (1.0, 1.0, 1.0)
_FACE = {}


def _gem_features(n):
    """Fix A (22 Dec review): the face's features only (no source skin), snapped to the rig's palette, a hard edge,
    and its two eye centres (white blobs) so the face is anchored on the rig's eyes, not on its own box."""
    if n in _FACE:
        return _FACE[n]
    import json, numpy as np, cv2
    meta = json.load(open(os.path.join(LIB3, "faces", "cut", "faces.json")))[str(n)]
    im = cv2.imread(os.path.join(LIB3, "faces", "cut", "%s.png" % n))
    x, y, bw, bh = meta["box"]
    crop = im[y:y + bh, x:x + bw].astype(int)
    sk = np.array([125, 170, 225])
    face = (np.abs(crop - sk).sum(2) < 80).astype(np.uint8)
    cs, _ = cv2.findContours(face, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    inside = np.zeros_like(face); cv2.drawContours(inside, [max(cs, key=cv2.contourArea)], -1, 1, -1)
    inside = cv2.erode(inside, np.ones((3, 3), np.uint8))
    feat = (np.abs(crop - sk).sum(2) > 70) & (inside > 0)
    b, g, r = crop[..., 0], crop[..., 1], crop[..., 2]
    red = feat & (r > 150) & (g < 110) & (b < 120)
    white = feat & (crop.min(2) > 190)
    ink = feat & ~red & ~white
    U = 4
    n_, lab, st, cen = cv2.connectedComponentsWithStats(white.astype(np.uint8))
    blobs = sorted([(st[i, 4], cen[i]) for i in range(1, n_) if st[i, 4] > 0.002 * bw * bh and cen[i][1] < 0.65 * bh],
                   key=lambda t: -t[0])[:2]
    if len(blobs) == 2:
        (_, a), (_, c_) = sorted(blobs, key=lambda t: t[1][0])
        eyes = ((a[0] * U, a[1] * U), (c_[0] * U, c_[1] * U))
    else:                                                       # eyes closed: where this set's open eyes sit in the box
        eyes = ((0.30 * bw * U, 0.42 * bh * U), (0.70 * bw * U, 0.42 * bh * U))
    #                                                      # smooth the class edges: up 4x, threshold, then a clean
    out = np.zeros((bh * U, bw * U, 4), np.uint8)               # alpha from a light blur (no stair steps), premultiplied
    for m, (R, G, B) in ((white, WHITE_RGB), (red, LIP_RGB), (ink, INK_RGB)):
        up = cv2.resize(m.astype(np.float32), (bw * U, bh * U), interpolation=cv2.INTER_CUBIC)
        up = cv2.GaussianBlur(up, (0, 0), U * 0.6)
        a = np.clip((up - 0.5) * 6 + 0.5, 0, 1)
        for ch, v in enumerate((B, G, R)):
            out[..., ch] = (out[..., ch] * (1 - a) + v * 255 * a).astype(np.uint8)
        out[..., 3] = np.maximum(out[..., 3], (a * 255).astype(np.uint8))
    bw, bh = bw * U, bh * U
    surf = cairo.ImageSurface.create_for_data(bytearray(np.ascontiguousarray(out).tobytes()), cairo.FORMAT_ARGB32,
                                              bw, bh, bw * 4)
    _FACE[n] = (surf, eyes)
    return _FACE[n]


def gem_face(k, n, head, s):
    """A library face's features on the rig's own face: the rig's features cleared (its outline kept), the Gemini
    eyes' centres put on the rig's eye centres (one similarity transform, one resample)."""
    surf, ((ax, ay), (bx, by)) = _gem_features(n)
    hx, hy = head
    c = k.c
    c.set_source_rgb(*sfs.SKIN)
    c.save(); c.translate(hx, hy + 2 * s); c.scale(1.0, 0.95); c.arc(0, 0, 43 * s, 0, 2 * math.pi); c.restore(); c.fill()
    (rx0, ry0), (rx1, ry1) = RIG_EYES
    sc = (rx1 - rx0) * s / max(bx - ax, 1.0)
    mx, my = (ax + bx) / 2, (ay + by) / 2
    c.save(); c.translate(hx + (rx0 + rx1) / 2 * s, hy + (ry0 + ry1) / 2 * s); c.scale(sc, sc); c.translate(-mx, -my)
    pat = cairo.SurfacePattern(surf); pat.set_filter(cairo.FILTER_BEST)
    c.set_source(pat); c.paint(); c.restore()


def nails(k, px, py, w, d, side, job):
    """The manicure (Tomas 21 Dec: "manikiūrą pridėk iš Gemini sugeneruoto banko"): dark red on the fingertips the
    canon hand shows, in the hand's own frame (+x along the forearm to the tips, the side as hands_ps draws it)."""
    import hands_v6 as h6
    c = k.c
    sg = h6._side(side)
    c.save(); c.translate(px, py); c.rotate(math.atan2(d[1], d[0]))
    if job == "pinch":                                                     # the tips of the index and the thumb
        import hands_v9_pinch as h9
        s_ = h9._side(side)
        iu, tu, _ = h9.pose_geometry(STATE.get("pinch_pose", "grip"))
        tips = []
        for pts, r in ((h9._pts(w, s_, iu), 0.085), (h9._pts(w, s_, tu), 0.08)):
            (ax, ay), (bx, by) = pts[-2], pts[-1]
            L = math.hypot(bx - ax, by - ay) or 1.0
            tips.append((bx - (bx - ax) / L * 0.07 * w, by - (by - ay) / L * 0.07 * w, r))
    else:                                                                                     # quiet v8: the curl
        tips = [(0.92 * w, sg * 0.37 * w, 0.085), (1.06 * w, sg * 0.40 * w, 0.085)]
    for tx, ty, r in tips:
        c.save(); c.translate(tx, ty); c.scale(1.0, 0.75); c.arc(0, 0, r * w, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*NAIL); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(0.9); c.stroke()
    c.restore()


def bracelet(k, ex, ey, hx, hy, w):
    """The gold bracelet on her screen-left wrist (the Gemini bank), across the forearm just above the cuff."""
    c = k.c
    g = math.atan2(hy - ey, hx - ex)
    bx, by = hx - math.cos(g) * 10, hy - math.sin(g) * 10
    nx, ny = -math.sin(g) * (w / 2 + 1.5), math.cos(g) * (w / 2 + 1.5)
    for col, lw in ((INK, 5.2), (sf.GOLD, 3.0)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1)
        c.move_to(bx + nx, by + ny); c.line_to(bx - nx, by - ny); c.stroke()


def _costume(k, bt, seed, badge):
    """Drawn over sofia_fs's body: the skirt, the jacket with lapels, the blouse, the chain and pendant, the badge."""
    c = k.c
    for sx_ in (-14, 14):                                                                         # black court shoes
        o = 1 if sx_ > 0 else -1
        cut(k, [(sx_ - 7, -12), (sx_ + 7, -12), (sx_ + 6 + o * 9, -3), (sx_ + 6 + o * 9, 0), (sx_ - 7, 0)],
            SHOE, shadow=False, lw=1.6)
        cut(k, [(sx_ - o * 6.0, -6), (sx_ - o * 3.0, -6), (sx_ - o * 3.6, 0), (sx_ - o * 5.6, 0)], SHOE,
            shadow=False, lw=1.2)                                                                 # the heel
    cut(k, [(-34, bt + 104), (34, bt + 104), (32, -70), (-32, -70)], CHARCOAL, lw=2.2)            # the pencil skirt
    c.set_source_rgb(*CHARCOAL_DARK); c.set_line_width(2.0); c.move_to(0, -96); c.line_to(0, -70); c.stroke()  # its slit
    jacket = [(-37, bt), (37, bt), (41, bt + 36), (31, bt + 76), (30, bt + 110), (-30, bt + 110), (-31, bt + 76),
              (-41, bt + 36)]
    cut(k, jacket, CHARCOAL, lw=2.4)
    cut(k, [(-15, bt - 1), (15, bt - 1), (8, bt + 46), (0, bt + 60), (-8, bt + 46)], BLOUSE, shadow=False, lw=1.8)
    cut(k, [(-9, bt - 1), (9, bt - 1), (0, bt + 16)], sfs.SKIN, shadow=False, lw=1.4)                 # the open collar
    for o in (-1, 1):                                                                             # the lapels
        cut(k, [(o * 15, bt - 2), (o * 24, bt - 1), (o * 22, bt + 30), (o * 12, bt + 54), (o * 7, bt + 48)],
            CHARCOAL_DARK, shadow=False, lw=1.8)
    c.set_source_rgb(*CHARCOAL_LIGHT); c.set_line_width(1.8)
    c.move_to(-26, bt + 70); c.curve_to(-27, bt + 88, -28, bt + 100, -28, bt + 108); c.stroke()        # a soft fold
    ellipse(k, 0, bt + 74, 2.6, 2.6, CHARCOAL_DARK, seed + 48, shadow=False, lw=1.2)                  # the button
    c.set_source_rgb(*sf.GOLD); c.set_line_width(1.4)                                               # the chain
    c.move_to(-7, bt + 2); c.curve_to(-6, bt + 16, -3, bt + 26, 0, bt + 30)
    c.move_to(7, bt + 2); c.curve_to(6, bt + 16, 3, bt + 26, 0, bt + 30); c.stroke()
    cut(k, [(0, bt + 29), (4, bt + 35), (0, bt + 42), (-4, bt + 35)], PENDANT_RED, shadow=False, lw=1.4)
    if badge:
        rect(k, 9, bt + 40, 30, 18, (1, 1, 1), seed + 40, shadow=False, lw=1.5)
        c.set_source_rgb(*brand.GREEN); c.rectangle(12, bt + 42, 24, 3.2); c.fill()
        text(k, "SOFÍA", 24, bt + 52, 8, INK)


def sofia(k, x, feet, s=1.0, pose="stand", face_kind="smile", look=(0, 0), lag=(0, 0), seed=7, badge=True,
          hands=("quiet", "quiet"), spoon=30, pinch_pose="grip", gem=None, gem_face_no=None, painted=None):
    badge = False                                      # season 2 has no badges (Tomas 21 Dec): the argument is ignored
    if painted:                                        # her painted hands (order 13): the pose comes from the cut
        import json
        m_ = json.load(open(os.path.join(HANDS_CUT, "hands.json")))[painted]
        pose = m_["pose"] if isinstance(m_["pose"], str) else tuple(m_["pose"])
        hands = ("none", "none")
    """Returns sofia_fs's {"head", "hands"}."""
    keep = (sfs.FUCHSIA, sfs.FUCHSIA_DARK, sfs.FUCHSIA_LIGHT, sfs.BOOT, sfs.TIGHTS, sfs.PATENT, sfs.earring,
            sfs.arm_long, None)
    STATE.update(hands=hands, spoon=spoon, pinch_pose=pinch_pose, costumed=False, seed=seed, badge=badge, gem=gem)
    sfs.FUCHSIA, sfs.FUCHSIA_DARK, sfs.FUCHSIA_LIGHT = CHARCOAL, CHARCOAL_DARK, CHARCOAL_LIGHT
    sfs.BOOT, sfs.TIGHTS, sfs.PATENT = TIGHTS, TIGHTS, CHARCOAL           # boots become tights; the belt melts in
    sfs.earring = earring_s2
    sfs.arm_long = arm_s2
    orig_cut = sfs.cut

    def cut_no_coat(k_, pts, col, *a, **kw):
        if col == CHARCOAL and len(pts) == 12:
            return None
        return orig_cut(k_, pts, col, *a, **kw)
    sfs.cut = cut_no_coat
    c = k.c
    c.save()                                                    # the coat-dress's hem strokes, left and right of the
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)                   # pencil skirt at knee height: nothing else is there
    c.rectangle(-1e5, -1e5, 2e5, 2e5)
    for o in (-1, 1):
        x0 = x + (33 if o > 0 else -46) * s
        c.rectangle(x0, feet - 112 * s, 13 * s, 46 * s)
    c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    try:
        out = sfs.sofia(k, x, feet, s, pose, face_kind, look, lag, seed, badge=False)
    finally:
        (sfs.FUCHSIA, sfs.FUCHSIA_DARK, sfs.FUCHSIA_LIGHT, sfs.BOOT, sfs.TIGHTS, sfs.PATENT, sfs.earring,
         sfs.arm_long, _) = keep
        sfs.cut = orig_cut
        c.restore()
    if gem_face_no is not None:
        gem_face(k, gem_face_no, out["head"], s)
    if painted:
        pose_hands(k, painted, x, feet, s)
    return out
