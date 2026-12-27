"""E03 The Terrace: the three at the table, from the season's own rigs and approved cuts (nothing shared is edited).
  sofia  characters/sofia_s2.py + her painted hands (order 13, D82), turned to face Ruby as on the sofia_client handover sheet
  ruby   src/host_s2.ruby2, the champagne dress and its stain; the gold watch on her right wrist; canon hands with ruby nails
  client src/client_ob.client, look B, no badge
Every hand a rig draws here is a canon row or a painted cut; what has neither is drawn as a WORK hand (see WORK)."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); S2D = os.path.normpath(os.path.join(HERE, "..", "..")); SRC = os.path.normpath(os.path.join(S2D, "..", "src"))
sys.path[:0] = [SRC, os.path.join(S2D, "characters"), os.path.join(S2D, "split")]
import cairo, numpy as np
import canon_enforce as CE
CE.setup()
import canon_hands as CH, hands_ps as hp, kit
from kit import INK
import sofia_s2 as SS, sofia_faces_s2 as SF, host_s2 as HS, client_ob as CO
from cand_bc import ik

_draw = hp.draw


def _maybe(k, g, *a, **kw):                                   # job "none": the caller draws this hand (one hand per wrist)
    return None if g == "none" else _draw(k, g, *a, **kw)


hp.draw = _maybe


def ik2(sx, sy, tx, ty, l1, l2, elbow="low"):
    """two bones; elbow "low" | "high" | "in" | "out" (toward / away from the body's middle line, x 0). Angles as the rigs use them."""
    dx, dy = tx - sx, ty - sy; D = max(abs(l1 - l2) + .5, min(math.hypot(dx, dy), l1 + l2 - .5)); g = math.degrees(math.atan2(dx, dy))
    al = math.degrees(math.acos((l1 * l1 + D * D - l2 * l2) / (2 * l1 * D))); be = 180 - math.degrees(math.acos((l1 * l1 + l2 * l2 - D * D) / (2 * l1 * l2)))
    S = [(g + q * al, -q * be) for q in (1, -1)]; P = [(sx + l1 * math.sin(math.radians(a)), sy + l1 * math.cos(math.radians(a))) for a, _ in S]
    key = dict(low=lambda i: -P[i][1], high=lambda i: P[i][1], out=lambda i: -abs(P[i][0]), **{"in": lambda i: abs(P[i][0])})[elbow]
    return S[min((0, 1), key=key)]


SK, SKR = SS.sfs.SKIN, HS.E["skin"]
NAIL_R = (0.68, 0.07, 0.16)
CUTS = json.load(open(os.path.join(SS.HANDS_CUT, "hands.json")))
ACT = dict(W3_spoon=-1, W4_sheet=-1, W6_palm=-1, W7_napkin=-1, W8_tap=-1, W22_stop=-1, W2_mug=1, W9_soaked=1, W10_glass=1, W5_point=1)   # the working side of each cut
HANGS = (5, 0)
_C = {}
HS.FACES_RUBY["live_hit"] = (-13, -13, (0, 0), (-25, -28, -25, -28), "star", 2.0, 0.0)      # E03 5b: LIVE is on, so the smile stays; only the eyes know


def _cut(n):
    if n not in _C:
        _C[n] = _clean(cairo.ImageSurface.create_from_png(os.path.join(SS.HANDS_CUT, n + ".png")))
    return _C[n]


def _clean(sf):
    """in memory only (the library file stays): the paint's grey ground left in the finger gaps goes, hairline scraps go."""
    import cv2
    W, H = sf.get_width(), sf.get_height(); a = np.ndarray((H, sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :W].copy()
    q = a[..., :3].astype(int); b, g, r = q[..., 0], q[..., 1], q[..., 2]; al = a[..., 3] > 0
    grey = al & (b - r > 14) & (b > 70) & (b < 200) & (g - r > -6)                      # blue-grey only: no skin, gold, white, red or ink
    grey = cv2.dilate(cv2.morphologyEx(grey.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)), np.ones((3, 3), np.uint8)) & (b - r > 4).astype(np.uint8)
    m = (al & (grey == 0)).astype(np.uint8); m &= cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((4, 4), np.uint8)), np.ones((3, 3), np.uint8))
    n_, lb, st, _ = cv2.connectedComponentsWithStats(m); keep = np.isin(lb, [i for i in range(1, n_) if st[i, 4] > 160])
    k = cv2.GaussianBlur(keep.astype(np.float32), (3, 3), 0) * keep; a = (a * k[..., None]).astype(np.uint8); o = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    d = np.ndarray((H, o.get_stride() // 4, 4), np.uint8, o.get_data()); d[:, :W] = a; o.mark_dirty(); return o


# where a mirrored cut's own bracelet is left out (she wears it on her right wrist only): the cut ends at x, a plain white cuff goes on
BARE = dict(W7_napkin=(252, (240, 1404), 29, 46), W6_palm=(281, (274, 1382), 31, 46))


def bare_cuff(c, n, lw):
    """in the cut's own pixels: the cuff from the wrist toward the elbow."""
    _, (x, y), hw, ln = BARE[n]; g = math.radians(sum(CUTS[n]["pose"][:2])); d = (-math.sin(g), -math.cos(g)); q = (-d[1], d[0])
    P = [(x + d[0] * a + q[0] * b, y + d[1] * a + q[1] * b) for a, b in ((0, hw), (ln, hw + 2), (ln, -hw - 2), (0, -hw))]; c.new_path()
    for w in P: c.line_to(*w)
    c.close_path(); c.set_source_rgb(*SS.BLOUSE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


def lay_cut(c, n, x, feet, s, side, box=None):
    """the working half of painted cut n at the rig's (x, feet, s), on screen side -1 / +1 (mirrored when the cut was painted
    on the other side). box: only this part of the 1080x1920 cut."""
    m = CUTS[n]; a = ACT[n]; r = s / m["s"]; f = 1 if side == a else -1
    c.save(); c.translate(x, feet); c.scale(r * f, r); c.translate(-m["x"], -m["feet"])
    c.save(); mir = side != a and n in BARE
    if box:
        c.rectangle(*box)
    elif mir:
        c.rectangle(0, 0, BARE[n][0], 1920)
    elif a < 0:
        c.rectangle(0, 0, m["x"] - 60, 1920)
    else:
        c.rectangle(m["x"] + 60, 0, 1080, 1920)
    c.clip(); p = cairo.SurfacePattern(_cut(n)); p.set_filter(cairo.FILTER_BEST); c.set_source(p); c.paint(); c.restore()
    if mir: bare_cuff(c, n, 7)
    c.restore()


def _angles(n, side):
    m = CUTS[n]["pose"]; m = (-8, 0, 8, 0) if isinstance(m, str) else m; a = ACT[n]; u = m[:2] if a < 0 else m[2:]
    return u if side == a else (-u[0], -u[1])


def sofia(k, x, feet, s, face=302, look=None, L=None, R=None, tilt=0.0, only=None, open_arms=None, hands=("none", "none")):
    """turned: her ponytail falls away from Ruby (screen-left). L, R: the painted cut in her screen-left / screen-right hand
    (None = that arm hangs behind the table). only: (side, capsule half width) draws just that arm again, over the table."""
    c = k.c; ang = {}
    for side, n in ((-1, L), (1, R)):
        ang[side] = _angles(n, side) if n else (open_arms[side] if open_arms and side in open_arms else (side * 7, side * -14))
    pose = (-ang[1][0], -ang[1][1], -ang[-1][0], -ang[-1][1])            # mirrored rig: its left arm is on screen-right
    P = dict(SF.FACES[face])
    if look is not None:
        P["look"] = (-look[0], look[1])
    keep = SS.sfs.FS_FACES, SS.sfs.fs_face
    SS.sfs.FS_FACES = tuple(keep[0]) + ("_e03",); SS.sfs.fs_face = lambda k_, x_, y_, kind, look_=(0, 0), seed=0: SF.face(k_, x_, y_, P, seed)
    pts = arm_pts(x, feet, s, ang)
    c.save(); c.push_group()
    c.save(); c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
    try:
        with (only_arm(c, SS, "arm_s2", -only, costume=True) if only else contextlib.nullcontext()):
            SS.sofia(k, x, feet, s, pose=pose, face_kind="_e03", look=(0, 0), hands=hands)
    finally:
        SS.sfs.FS_FACES, SS.sfs.fs_face = keep
    c.restore(); c.pop_group_to_source(); c.paint(); c.restore()
    if not only:
        for side, n in ((-1, L), (1, R)):
            if n: lay_cut(c, n, x, feet, s, side)
    elif (L if only < 0 else R):
        lay_cut(c, L if only < 0 else R, x, feet, s, only)
    return dict(head=(x, feet + SS.sfs.HY * s), pts=pts)


def _d(a): return math.sin(math.radians(a)), math.cos(math.radians(a))


def arm_pts(x, feet, s, ang, sh=(39, None), ln=(48, 48), bt=-228.0):
    out = {}
    for side in (-1, 1):
        a1, a2 = ang[side]; sx, sy = side * sh[0], bt + (14 if sh[1] is None else sh[1])
        ex, ey = sx + _d(a1)[0] * ln[0], sy + _d(a1)[1] * ln[0]; hx, hy = ex + _d(a1 + a2)[0] * ln[1], ey + _d(a1 + a2)[1] * ln[1]
        out[side] = [(x + p * s, feet + q * s) for p, q in ((sx, sy), (ex, ey), (hx, hy))]
    return out


import contextlib


@contextlib.contextmanager
def only_arm(c, mod, name, side, extra=None, costume=False):
    """everything the rig draws is clipped away except the arm function's call for this side: the arm alone, to lay over the table."""
    f = getattr(mod, name)

    def g(k, sx, sy, *a, **kw):
        if costume and not SS.STATE.get("costumed"):
            SS.STATE["costumed"] = True; SS._costume(k, SS.sfs.BODY_TOP, SS.STATE.get("seed", 7), False)
        if (sx > 0) != (side > 0):
            return f(k, sx, sy, *a, **kw)
        k.c.save(); k.c.reset_clip(); o = f(k, sx, sy, *a, **kw)
        if extra: extra(k, o, a)
        k.c.restore(); return o
    setattr(mod, name, g); c.save(); c.new_path(); c.rectangle(-9999, -9999, .001, .001); c.clip()
    try:
        yield
    finally:
        c.restore(); setattr(mod, name, f)


@contextlib.contextmanager
def no_arm(mod, name, side):
    f = getattr(mod, name); setattr(mod, name, lambda k, sx, sy, *a, **kw: (sx, sy) if (sx > 0) == (side > 0) else f(k, sx, sy, *a, **kw))
    try:
        yield
    finally:
        setattr(mod, name, f)


def _client_cuff(side):
    def x(k, o, a):                                          # client_ob draws his cuff and his watch after the limb: the same shapes
        (hx, hy), u, f_ = o, a[0], a[1]; dx, dy = _d(u + f_); px, py = -dy, dx; hr = CO.HAND; W = CO.SHIRT; wx, wy = hx - dx * (hr + 1), hy - dy * (hr + 1)
        CO.cut(k, [(wx + px * 19 - dx * 7, wy + py * 19 - dy * 7), (wx + px * 18, wy + py * 18), (wx - px * 18, wy - py * 18), (wx - px * 19 - dx * 7, wy - py * 19 - dy * 7)], W, shadow=False, lw=1.8)
        if side == 1:
            bx, by = hx - dx * (hr - 8), hy - dy * (hr - 8)
            CO.cut(k, [(bx + px * 17 - dx * 5, by + py * 17 - dy * 5), (bx + px * 17 + dx * 5, by + py * 17 + dy * 5), (bx - px * 17 + dx * 5, by - py * 17 + dy * 5), (bx - px * 17 - dx * 5, by - py * 17 - dy * 5)], CO.STEEL, shadow=False, lw=1.4)
            CO.ellipse(k, bx, by, 10, 10, CO.GOLD, 918, shadow=False, lw=1.6); CO.ellipse(k, bx, by, 6.4, 6.4, (.10, .16, .14), 919, shadow=False, lw=1.0)
    return x


def ruby(k, x, feet, s, face="onair", look=(0, 0), stained=False, tl=None, tr=None, jobs=("quiet", "quiet"), only=None, blot=0, el=("low", "low"), skip=0):
    """skip: that side's arm is not drawn (the insert draws it itself: never three arms).   tl, tr: hand targets in WORLD units (screen-left = her right hand, with the watch; screen-right). None = hanging."""
    c = k.c; bt = -228.0; f2 = feet - HS.LEG_V6 * s; ang = {}
    for side, t in ((-1, tl), (1, tr)):
        ang[side] = tuple(ik2(side * 39, bt + 14, (t[0] - x) / s, (t[1] - f2) / s, 48, 48, el[0 if side < 0 else 1])) if t else (side * 6, side * -10)
    pose = ang[-1] + ang[1]; pts = arm_pts(x, f2, s, ang)
    c.save()
    c.push_group()
    for m in (HS.sbc, HS.ss):
        m.POSES["_ruby"] = pose
    keepl = HS.FACES_RUBY[face]
    if keepl[2] is not None:
        HS.FACES_RUBY[face] = keepl[:2] + (look,) + keepl[3:]
    try:
        with CH.people(*jobs), (only_arm(c, HS.sd, "_canon_arm", only) if only else no_arm(HS.sd, "_canon_arm", skip) if skip else contextlib.nullcontext()):
            o = HS.ruby2(k, x, feet, s, outfit="stained" if stained else "champagne", ear="chandelier", face_kind=face, look=look, pose="_ruby")
    finally:
        HS.FACES_RUBY[face] = keepl
        for m in (HS.sbc, HS.ss):
            m.POSES.pop("_ruby", None)
    if blot and not only:
        soak(c, x, f2, s, blot)
    for side in ((only,) if only else [q for q in (-1, 1) if q != skip]):
        (ex, ey), (hx, hy) = pts[side][1:]; g = math.atan2(hy - ey, hx - ex)
        if side < 0:                                        # the gold watch, always (D18, ruby-poses-v2)
            c.save(); c.translate(hx - math.cos(g) * 11 * s, hy - math.sin(g) * 11 * s); c.rotate(g); HS.watch(k, 0, 0, 1.0 * s); c.restore()
        nails(k, hx, hy, g, 15 * 1.25 * s, side, jobs[0 if side < 0 else 1])
    c.pop_group_to_source(); c.paint(); c.restore()
    return dict(head=(x, f2 + (SS.sfs.HY - HS.NECK_V6) * s), pts=pts, bt=f2 + bt * s)


def soak(c, x, f2, s, u=1.0):
    """WORK: the dress changed by the wine (lesson 146): the whole front dark and wet, wider than the rig's own stain."""
    c.save(); c.translate(x, f2 - 228 * s); c.scale(s, s)
    c.new_path(); c.move_to(-24, 26); c.curve_to(-14, 14, 14, 10, 26, 24); c.curve_to(36, 40, 28, 60, 25, 78); c.curve_to(34, 96, 37, 116, 32, 134)
    for a, b in ((24, 150), (16, 128), (8, 158), (0, 132), (-9, 154), (-17, 122), (-26, 142)):
        c.line_to(a, b)
    c.curve_to(-32, 112, -26, 92, -23, 76); c.curve_to(-30, 58, -32, 40, -24, 26); c.close_path()
    c.set_source_rgb(.37, .05, .19); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    c.set_source_rgba(1, .75, .78, .35); c.set_line_width(2.4); c.set_line_cap(1); c.move_to(-15, 34); c.curve_to(-20, 46, -18, 58, -14, 70); c.stroke()
    c.restore()


def nails(k, px, py, g, w, side, job):
    """ruby-red nails on the canon hand's fingertips (the coded hand has none): WORK, the paint brings the real ones."""
    c = k.c; tips = {"quiet": [(.92, .37), (1.06, .40)], "point": [(1.45, -.05)], "point_t": [(1.45, 0)], "fist": [], "grab": [], "pinch": []}.get(job, [])
    import hands_v6 as h6
    sg = h6._side(side); c.save(); c.translate(px, py); c.rotate(g)
    for a, b in tips:
        c.save(); c.translate(a * w, sg * b * w); c.scale(1, .75); c.new_path(); c.arc(0, 0, .10 * w, 0, 7); c.restore()
        c.set_source_rgb(*NAIL_R); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(.06 * w); c.stroke()
    c.restore()


def client(k, x, feet, s, face="confident", look=(-.8, 0), tl=None, tr=None, jobs=("quiet", "quiet"), only=None, rot=0.0, mouth=None, el=("low", "low")):
    c = k.c; ang = {}
    for side, t in ((-1, tl), (1, tr)):
        ang[side] = tuple(ik2(side * CO.SH[0], CO.SH[1], (t[0] - x) / s, (t[1] - feet) / s, CO.LN1, CO.LN2, el[0 if side < 0 else 1])) if t else (side * 10, side * -5)
    pts = arm_pts(x, feet, s, ang, sh=(CO.SH[0], CO.SH[1] - CO.BT), ln=(CO.LN1, CO.LN2), bt=CO.BT)
    c.save()
    if rot:
        c.translate(x, feet + CO.HIP * s); c.rotate(rot); c.translate(-x, -feet - CO.HIP * s)
    keep = CO.CANON_HANDS[0]; CO.CANON_HANDS[0] = jobs; keept = CO.TILT; CO.TILT = 0.0
    try:
        with (only_arm(c, CO, "limb", only, _client_cuff(only)) if only else contextlib.nullcontext()):
          CO.client(k, x, feet, s, pose=ang[-1] + ang[1], face=face, look=look, badge=False, mouth=mouth)
    finally:
        CO.CANON_HANDS[0] = keep; CO.TILT = keept
    c.restore()
    return dict(head=(x, feet + CO.HY * s), pts=pts)
