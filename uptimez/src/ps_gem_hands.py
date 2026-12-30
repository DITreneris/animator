"""PICK A SIDE: the cast's Gemini hands in place of the coded ones (Tomas, 28 Dec: "rankos ... po penkis kamuolius", "dek rankas i
kadrus"). Nothing is painted here: cuts from the canon's libraries (uptimez pic_hands), through Daddy's Home's own code (dh_gem_hands,
dh_gem_hands2, dh_mom2, ctm_big_hands). Opt-in: v8 builds as before without install().
  build()   -> pick-a-side/gem_hands/*.png + bank.json        UPTIMEZ_LIB = the canon's pic_hands
  install() -> hands_ps.draw gives the paint for (who by skin, shape); use(sid) before each drawing"""
import json, math, os
import cairo, cv2
import numpy as np
from scipy import ndimage
import dh_gem_hands as GH, dh_gem_hands2 as G2, dh_mom_hands as MH, dh_mom2 as M2
import hands_ps as hp

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "pick-a-side", "gem_hands"); U = 4
SID = [None]
TAP_Q, TAP_A = 1.30, -0.20                                 # 4.2: the hand's size (his finger a sixth of the phone's width, as in 4.1), its lean
SH61 = [0]                                                  # 6.1: Sofia's painted patch moves with the frame (ps_frame)
WHO = {(0.96, 0.78, 0.66): "don", (1.0, 0.86, 0.67): "pam", (0.9, 0.69, 0.55): "guard", (0.87, 0.67, 0.52): "sofia"}
D, P = "don_gemini/library_v1/don_library_D_basic.png", "pam_gemini/library_v1/pam_library_D_basic.png"
# name: sheet, cell, window in the cell (2048 grid), a point on the hand, the wrist, the way the forearm runs, the rig's hand width, side
CUTS = {"don_thumb": (D, 11, (195, 220, 290, 330), (245, 285), (240, 318), (-0.12, -0.99), 47.6, "L", (175, 200, 246)),
        "don_bar": (D, 14, (380, 230, 472, 330), (440, 280), (396, 292), (0.98, -0.16), 47.6, "R", (175, 200, 246)),
        "pam_bar": (P, 14, (395, 275, 480, 362), (450, 320), (405, 327), (0.98, -0.16), 47.6, "R", None),
        "pam_mughand": (P, 13, (158, 280, 243, 356), (210, 315), (170, 330), (0.95, -0.30), 47.6, "L", None),
        "guard_give": ("pairs_gemini/library_v2/client_don_library_H_handover.png", 0, (166, 345, 246, 402), (205, 372), (172, 375), (1.0, -0.05), 34.0, "L", None),
        "guard_barfist": ("big_men_gemini/library_v1/guard_library_D_basic.png", 14, (398, 302, 484, 402), (440, 350), (405, 352), (1.0, -0.05), 34.0, "R", None)}
USE = {"don": {"relax": "hang", "quiet": "hang", "fist": "clench", "palm": "open_", "thumb": "thumb", "salute": "chest", "grab": "bar"},
       "pam": {"relax": "rest", "relax_s": "rest", "quiet": "rest", "cup": "mughand", "two_s": "mughand", "fist": "bar", "grab": "bar"},
       "guard": {"quiet": "rest", "relax": "rest", "grab": "give", "palm": "chest"}, "sofia": {"grab": "grip", "palm": "take"}}
DX_61 = [36, 28, 1.73]                                       # 6.1: Sofia and Pam a step right, Pam's phone hand off Mom's hand; the shot's zoom
FORCE = {(q, "don", "relax", -1): "clench" for q in ("1.1", "6.2")}
FORCE.update({("2.3", "don", "relax", 1): "bar", ("2.1", "don", "relax", 1): "bar", ("1.4", "don", "fist", 1): "bar", ("1.4", "don", "relax", 1): "bar", ("3.4", "don", "relax", -1): "thumb", ("3.4", "don", "relax", 1): "thumb"})      # his hand is on the blind's cord
MISSING = {}
FWD = {("sofia", "grip"): -0.75, ("guard", "give"): -0.95}
SIZE = {("sofia", "take"): 0.78}
SIDE = {}
TURN = {}                             # the salute: the fingers to his brow, not up at the headset
T = [0.0]
GRIP = 0.62                                                 # hand widths from the wrist to the rim in his fist
CORDX = 0.32                                                # 1.1: the painted fist's middle lies this far off its wrist line
KN = (88, -280)                                             # 5.1: the knock, in the guard's rig
LATE_ON = [False]
FD = [None]                                                 # the salute's forearm, for the sleeve's end
CANON = [False]                                             # ps_don_canon draws the cord and the hand on it
BAR = []                                                    # Don's hand round a rim: where, how big, which way
SAL = [74, -308]
PH61 = (-25, -140, 0.036, 0.0)      # her screen-left arm, the elbow down (the thumb is on the right side of that palm); the phone's scale, its lean
G = []                                                      # the guard's hands: recorded in his rig, laid once it is drawn


def key_all(b, w, tone):
    """G2.key, but every piece of skin in the window is the hand's (a fist round a bar: thumb, palm, four fingers)"""
    lb = G2.ndimage.label

    class N:
        def __getattr__(self, a):
            return getattr(ndimage, a)

        @staticmethod
        def label(m):
            return m.astype(int), 1
    keep = G2.ndimage; G2.ndimage = N()
    try:
        return G2.key(b, (b.shape[1] / 2, b.shape[0] / 2), tone, w=w)
    finally:
        G2.ndimage = keep


def build():
    os.makedirs(OUT, exist_ok=True); bank = {}
    for n, (f, cell, (x0, y0, x1, y1), near, p, d, w, side, tone) in CUTS.items():
        sh = cv2.resize(cv2.imread(os.path.join(GH.LIB, f)), (2048 * U, 2048 * U), interpolation=cv2.INTER_CUBIC); ox, oy = (cell % 4) * 512, (cell // 4) * 512
        b = sh[(oy + y0) * U:(oy + y1) * U, (ox + x0) * U:(ox + x1) * U]; t_ = None if tone is None else np.array(tone, float); im = key_all(b, w * U, t_) if "bar" in n else G2.key(b, ((near[0] - x0) * U, (near[1] - y0) * U), t_, w=w * U)
        if n == "guard_barfist":                                # the bar is gone from his fist: skin where it ran
            c0 = np.vstack([p_ for p_ in cv2.findContours((im[..., 3] > 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]]); hl = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(hl, [cv2.convexHull(c0)], 255)
            md = np.median(im[(im[..., 3] > 250) & (im[..., 2] > 150)][:, :3], 0); inn = cv2.erode(hl, np.ones((17, 17), np.uint8)) > 0; gap = (hl > 0) & (im[..., 3] < 200); im[gap & inn, :3] = md; im[gap & ~inn, :3] = (20, 26, 38); im[hl > 0, 3] = 255
        ys, xs = np.nonzero(im[..., 3]); a, e = ys.min(), xs.min(); q = "%s_%s" % (n, side); cv2.imwrite(os.path.join(OUT, q + ".png"), im[a:ys.max() + 1, e:xs.max() + 1])
        bank[q] = dict(at=(int(x0 * U + e), int(y0 * U + a)), p=(p[0] * U, p[1] * U), d=d, w=w * U); print(q, im.shape)
    im = cv2.imread(os.path.join(GH.LIB, "sofia_gemini/library_v3/hands/cut/205.png"), -1)[:238]; ys, xs = np.nonzero(im[..., 3] > 30); a, e = ys.min(), xs.min()
    sk = np.median(im[(im[..., 3] > 200) & (im[..., 2] > 225) & (im[..., 0] < 170)][:, :3], 0); q_ = np.abs(im[..., :3].astype(int) - sk).max(2) < 70      # her film skin
    im[q_, :3] = np.clip(im[q_, :3] + (np.array([133, 171, 222]) - sk), 0, 255).astype(np.uint8)
    cv2.imwrite(os.path.join(OUT, "sofia_take_L.png"), im[a:, e:]); bank["sofia_take_L"] = dict(at=(int(e), int(a)), p=(195, 215), d=(-0.75, -0.66), w=62.0)
    json.dump(bank, open(os.path.join(OUT, "bank.json"), "w"), indent=1)
    a = cv2.imread(os.path.join(GH.LIB, "client_gemini/library_v1/in_shot/I-6.2_gemini_1.png"))[1450:1920, 560:1080]; v = a.astype(int); B, G, R = v[..., 0], v[..., 1], v[..., 2]
    sk = (R > 140) & (R - B > 28) & (R - G > 12); sk[:60] = False; lab, n = ndimage.label(ndimage.binary_opening(sk, iterations=1)); m = lab == lab[300, 300]
    m = ndimage.binary_fill_holes(ndimage.binary_closing(np.pad(m, 20), iterations=8))[20:-20, 20:-20].astype(np.uint8)
    cv2.fillPoly(m, [np.array([(90, 242), (104, 236), (122, 256), (110, 276), (96, 262), (88, 250)])], 1)                                       # the thumb's nail, whole
    o = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    cv2.fillPoly(o, [np.array([(236, 398), (229, 428), (234, 449), (300, 418), (360, 400), (411, 391), (402, 361), (380, 354)])], 1)      # the cuff, as painted
    a = a.copy()
    ring = (o > 0) & (m == 0) & (np.arange(470)[:, None] < 352); a[ring & (v.max(2) > 90)] = (16, 24, 48)
    cv2.imwrite(os.path.join(OUT, "client_tap.png"), np.dstack([a, cv2.GaussianBlur(o * 255, (0, 0), 1.0)]))
    N = 6; m = (cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.2) > 0.5).astype(np.uint8); h_ = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); f = a.astype(np.float32); f[h_ == 0] = (16, 24, 48)      # 4.2 close: the same hand six times larger, its flat colours cut clean
    _, lb, ce = cv2.kmeans(f[h_ > 0], 6, None, (3, 60, 0.2), 4, cv2.KMEANS_PP_CENTERS) if not cv2.setRNGSeed(7) else None
    im = np.zeros(h_.shape, int); im[h_ > 0] = lb.ravel(); best = None
    for i in range(6):
        w_ = cv2.GaussianBlur(cv2.resize(((im == i) & (h_ > 0)).astype(np.float32), None, fx=N, fy=N, interpolation=cv2.INTER_CUBIC), (0, 0), 0.75 * N)
        best = [w_, np.zeros(w_.shape, int)] if best is None else [np.maximum(best[0], w_), np.where(w_ > best[0], i, best[1])]
    big = cv2.GaussianBlur(ce[best[1]].astype(np.float32), (0, 0), 1.2); al = cv2.GaussianBlur(cv2.resize(h_.astype(np.float32), None, fx=N, fy=N, interpolation=cv2.INTER_CUBIC), (0, 0), 0.9 * N)
    sm = lambda q_, r: cv2.GaussianBlur(cv2.resize(q_.astype(np.float32), None, fx=N, fy=N, interpolation=cv2.INTER_CUBIC), (0, 0), r * N)
    ms = sm(m, 1.8); dk = int(np.argmin(ce.sum(1))); sk_ = int(np.argmax(np.bincount(lb.ravel(), minlength=6) * (ce.sum(1) > 330)))
    rim = (ms > 0.5) & (ms < 0.93) & (best[1] == dk); big = ce[np.where(rim, sk_, best[1])].astype(np.float32)            # one thin outline, drawn from the hand's own smooth edge
    d_in = cv2.distanceTransform((ms <= 0.5).astype(np.uint8), cv2.DIST_L2, 5); big[ms <= 0.5] = (16, 24, 48); big = cv2.GaussianBlur(big, (0, 0), 1.2); al = (d_in < 3.4 * N) * 1.0
    al = cv2.GaussianBlur(al.astype(np.float32), (0, 0), 1.2); cv2.imwrite(os.path.join(OUT, "client_tap_big.png"), np.dstack([big, al * 255]).clip(0, 255).astype(np.uint8))


_S = {}


def png(p):
    if p not in _S:
        _S[p] = cairo.ImageSurface.create_from_png(p)
    return _S[p]


def paste(c, p, x, y, sc, ang=0.0, at=(0, 0), flip=False):
    """a cut, its pixel `at` on (x, y), sc user units a pixel"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(-sc if flip else sc, sc); c.translate(-at[0], -at[1]); c.set_source_surface(png(p), 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


CAN_FIST = [False]
KNOCK = [False]                                              # v17: he does not knock; the glass slides open for him
DAD_PEN = [0.30, 0.95, 158, 366]


def use(sid, t=0.0):
    SID[0] = sid; T[0] = t; MH.CUR[0] = "11.3"; MH.SPEC[0] = MH.SHOTS["11.3"]


def install():
    if getattr(hp.draw, "_psgem", False):
        return
    MH.install(); M2.install(); __import__("dh_props").TAG[0] = False      # Daddy's Home hangs its own price tag on the throne: not here
    GH._BANK.update(json.load(open(os.path.join(GH.OUT, "bank.json")))); GH._BANK.update(json.load(open(os.path.join(GH.OUT, "bank2.json"))))
    for q, e in json.load(open(os.path.join(OUT, "bank.json"))).items():
        GH._BANK[q] = dict(e, file=os.path.join(OUT, q))
    GH.FWD.update({("guard", "barfist"): 0.0, ("pam", "rest"): 0.0, ("pam", "mughand"): 0.0, ("pam", "bar"): 0.0, ("don", "aim"): 0.0}); GH._BANK["don_open__L"] = dict(GH._BANK["don_up_L"], file="don_up_L")
    d0 = hp.draw

    def draw(k, g, hx, hy, w, skin, d, arm):
        if SID[0] == "4.2" and g == "point_t":                   # the Client's own finger on a screen (One Star I-6.2), tip on the heel
            return paste(k.c, os.path.join(OUT, "client_tap_big.png"), hx + d[0] * 1.35 * w, hy + d[1] * 1.35 * w + 12, TAP_Q / 6, TAP_A, (150 * 6, 76 * 6))     # the phone fills the frame, so the hand is as large: the finger, the rest past the edge
        who = WHO.get(tuple(round(v, 2) for v in skin)); n = FORCE.get((SID[0], who, g, arm)) or FORCE.get((SID[0], who, g)) or USE.get(who, {}).get(g)
        if n == "nil":
            return
        if n is None:
            if who:
                MISSING[(SID[0], who, g)] = 1
            return d0(k, g, hx, hy, w, skin, d, arm)
        if SID[0] == "2.5" and who == "don" and arm == 1 and d[1] < -0.2:
            FD[0] = FD[0] if LATE_ON[0] else d; n, d = "chest", (-0.90, -0.44); hp.LATE.append((k.c.get_matrix(), (g, hx, hy, w, skin, d, arm))) if not LATE_ON[0] else None
        f = (-0.62 if who == "pam" and SID[0] == "5.6" else -1.2 if n == "grip" and SID[0] == "5.3" else FWD.get((who, n), 0.0)) * w; L = math.hypot(*d); d = (d[0] / L, d[1] / L); q = SIDE.get((who, n, SID[0]), 0.0) * w; a = TURN.get((who, n), 0.0) * arm
        hx, hy = hx + d[0] * f - d[1] * q, hy + d[1] * f + d[0] * q; d = (d[0] * math.cos(a) - d[1] * math.sin(a), d[0] * math.sin(a) + d[1] * math.cos(a))
        if SID[0] in ("1.1", "6.2") and who == "don" and arm < 0 and not CANON[0]:       # the fist closed round the cord: its middle on the hand's point
            hx, hy = hx - 0.45 * w * d[0] + CORDX * w, hy - 0.45 * w * d[1]
        if n == "bar" and who == "don":
            BAR[:] = [(k.c.get_matrix(), hx, hy, w, d)]
        GH.lay(k, who, n, hx, hy, w * SIZE.get((who, n), 1.0), d, arm)
    import of_scenes as ofs_; cuff0 = ofs_.insert_cuff; ofs_.insert_cuff = lambda *a, **kw: None if SID[0] == "4.2" else cuff0(*a, **kw)
    draw._psgem = True; hp.draw = draw; late0 = hp.redraw_late

    def redraw_late(k):                                         # the salute once more, over his head and headset
        LATE_ON[0] = True
        try:
            late0(k)
        finally:
            LATE_ON[0] = False
    hp.redraw_late = redraw_late
    import kit, dh_cast as dc, ps_motion as pm, ps_film_end as fe, ps_scenes as ps, ps_set as pss
    cord0 = pm.cord_to

    def cord_to(c, x, top, hand, pull):                         # the cord runs into his fist: the fist once more, over it
        cord0(c, x, top, hand, pull)
        if tuple(pull) == tuple(pss.PULL):
            hp.redraw_at(kit.Ctx(c, 0), *hand)
    pm.cord_to = cord_to
    guard0 = dc.guard

    def guard(k, *a, **kw):                                     # his balls off; each wrist gets one painted hand, after the cuff
        if dc.FRONT_HAND[0] and dc.ARM_FRONT[0] is not None:
            return guard0(k, *a, **kw)
        G.clear(); keep = kit.HAND[0]; kit.HAND[0] = lambda k_, x, y, w, skin, seed, d, side: G.append((k_.c.get_matrix(), x, y, w, d, side))
        ell = dc.co.SKIN
        try:
            r = guard0(k, *a, **kw)
        finally:
            kit.HAND[0] = keep
        for i, (m, x, y, w, d, side) in enumerate(G):
            if i == 1 and SID[0] == "5.3" and 1.25 <= T[0] < 2.27:
                continue                                    # the hand-over draws that hand itself, on the card
            glay(k, i)
        return r

    def glay(k, i):
        m, x, y, w, d, side = G[i]
        if KNOCK[0] and SID[0] == "5.1" and i == 1:             # the knuckles at the glass, the wrist behind them
            y, d = y + 0.35 * w, (0.10, -1.0)
        n = "barfist" if CAN_FIST[0] and i == 1 and SID[0] == "5.3G" else "rest" if abs(d[0]) < 0.45 and d[1] > 0 else ("chest" if d[1] > -0.2 and not (KNOCK[0] and SID[0] == "5.1" and i == 1) else "barfist")
        k.c.save(); k.c.set_matrix(m); GH.lay(k, "guard", n, x, y, w * (0.98 if n == "chest" else 0.92 if n == "barfist" else 1.12), d, -1 if i == 0 else 1); k.c.restore()
    dc.guard = guard
    import pm_ps
    mug0 = pm_ps.mug_at

    def mug(k, x, y, s_, tilt=0.0):                             # the handle on her hand's side: she holds it, not the mug's body
        if SID[0] == "5.7":                                   # it stands on the counter there: as it was
            pm_ps.MUG_ART[0] = None
            try:
                return mug0(k, x, y, s_, tilt)
            finally:
                pm_ps.MUG_ART[0] = mug
        c = k.c; c.save(); c.translate(x - 27 * s_, y - 2 * s_); c.scale(-1, 1); pm_ps.MUG_ART[0] = None
        try:
            mug0(k, 0, 0, s_, -tilt)
        finally:
            pm_ps.MUG_ART[0] = mug; c.restore()
    pm_ps.MUG_ART[0] = mug

    def phone57(k):                                             # 5.7: her own phone, her mug beside it
        c = k.c; c.set_source_rgb(0.55, 0.48, 0.40); c.paint(); c.save(); c.translate(446, 640); c.scale(2.4, 2.4); c.set_source_rgb(*kit.INK); c.set_line_width(4); c.new_path(); c.arc(18, 0, 10, -1.57, 1.57); c.stroke(); c.restore()
        c.save(); c.translate(446, 640); c.scale(-1, 1); keep = SID[0]; SID[0] = "5.7"; pm_ps.mug_at(k, 0, 0, 2.4); SID[0] = keep; c.restore()
        paste(c, os.path.join(OUT, "pam_phone_cu.png"), 0, 0, 0.352, 0.0, (100, -190))
    import ps_film as pf
    for sh in (ps.SHOTS if isinstance(ps.SHOTS, list) else []):
        if sh["id"] == "5.7":
            sh["draw"] = phone57
    if "5.7" in pf.BOARD:
        pf.BOARD["5.7"]["draw"] = phone57
    ps._post_bridge_ = lambda k, c, ocs: paste(c, os.path.join(OUT, GUARD_PHONE[0]), 0, 0, 0.30, 0.0, (-160, -620))

    def ins_cv(hand=False):                                     # 5.2: his painted hand; the pen's tip where the coded pen had it
        def f(k):
            c = k.c; c.set_source_rgb(0.24, 0.035, 0.07); c.paint(); ps.sp.cv_coo(k, 250, 540, 3.0); ox, oy = ps.PEN_C[0]; q = 0.42; x, y = 254.5 + ox, 326.8 + oy
            q, ang, y0, y1 = DAD_PEN                             # v17: Father writes: his skin, his velvet sleeve; the arm comes from below, so the sleeve is seen
            c.save(); c.translate(x, y); c.rotate(ang); c.scale(q, q); c.translate(-12, -42); c.set_line_join(1); c.new_path()
            for p in ((394, y0), (1500, y0 - 60), (1500, y1 + 60), (394, y1)):
                c.line_to(*p)
            c.close_path(); c.set_source_rgb(0.47, 0.05, 0.13); c.fill_preserve(); c.set_source_rgb(0.15, 0.11, 0.09); c.set_line_width(9); c.stroke(); c.restore()
            c.save(); c.translate(x, y); c.rotate(ang); c.scale(q, q); c.translate(-12, -42); c.rectangle(-20, -20, 416, 460); c.clip(); c.set_source_surface(png(os.path.join(OUT, "dad_pen_cu.png")), 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.reset_clip(); c.set_line_cap(1); c.move_to(395, y0 + 2); c.line_to(395, y1 - 2); c.set_source_rgb(0.15, 0.11, 0.09); c.set_line_width(9); c.stroke(); c.restore()
        return f
    if "5.2" in pf.BOARD:
        pf.BOARD["5.2"]["draw"] = ins_cv()
    import pam_mf, don_ps as dp, acts_ob as ac
    dp.POSES["salute"] = (-8, 0) + ac._pose(1.12, right=tuple(SAL))[2:]      # the elbow out, the hand in front of the headset, fingertips at his brow

    def cast_61(k, t, buzz=False):                               # 6.1: Sofia as Tomas's take has her; Pam's phone in 5.7's own hand
        heads = {}; c = k.c; _, heads["mom"] = ps.mom(k, "mom_tape", "folded", "stern", (1, -0.6)); _, heads["sofia"] = ps.sofia(k, (ps.SOF_61[0] + DX_61[0], ps.F + 40), "chest", "smile", (0.1, 1.0))
        c.save(); c.set_matrix(M61[0] or c.get_matrix()); c.identity_matrix(); c.translate(0, SH61[0]); q = 1080 / 1449.0 / 6.0; paste(c, os.path.join(OUT, "sofia_card_patch.png"), 1170 / 6.0 + DX_61[0] * DX_61[2], 1740 / 6.0, q); c.restore()
        ok = t >= fe.PRESS_61 and not buzz; pm_ps.P_POSES["ph61"] = PH61[:2] + (8, 0); pm_ps.P_HANDS["ph61"] = ("none", "relax_s"); keep = USE["pam"].get("none"); USE["pam"]["none"] = "nil"
        o, heads["pam"] = ps.pam(k, (fe.e.PAM_X_61N[0] + DX_61[1], ps.F + 40), "ph61", "quiet" if ok or buzz else "doubt", (0.15, 1.0), mug=False); px, py = o["hands"][0]
        jx = (2.0 if int(round(t * pf.DPS)) % 2 else -2.0) if buzz else 0.0
        paste(c, os.path.join(OUT, "pam_phone_ok_small.png" if t >= fe.PRESS_61 else "pam_phone_cu_small.png"), px + jx + 5, py + 13, PH61[2], PH61[3], (880, 2110)); return heads
    M61 = [None]; fe.cast_61 = cast_61

    class Off(list):                                        # her three coded fingertips (5.5) stay off; the painted hand holds the card
        def __setitem__(self, i, v):
            pass
    ps.CV_FINGERS = Off([False]); card0 = ps.sp.cv_coo

    def cv_coo(k, x, y, s=1.0, *a, **kw):
        r = card0(k, x, y, s, *a, **kw)
        if SID[0] == "5.5":
            hp.draw(k, "grab", x + 31 * s, y + 9 * s, 10.5 * s / 0.75, ps.sp.sbc.sf.SKIN, (-1.0, 0.12), 1)
        return r
    ps.sp.cv_coo = cv_coo
    gat = fe.e.guard_at

    def guard_at(k, x, pose_r=None, pose_l=None, flip=False):    # 5.1: he knocks with the elbow down, the forearm toward the door
        if SID[0] != "5.1" or not pose_r:
            return gat(k, x, pose_r=pose_r, pose_l=pose_l, flip=flip)
        co = dc.co; g = list(dc.GUARD_POSE)
        if pose_l:
            g[0], g[1] = dc.ik(-co.SH[0], co.BT + 26, pose_l[0], pose_l[1], co.LN1, co.LN2, -1)
        g[2], g[3] = dc.ik(co.SH[0], co.BT + 26, pose_r[0], pose_r[1], co.LN1, co.LN2, -1); return dc.guard(k, x, ps.F + 46, fe.e.GS, pose=tuple(g), flip=flip)
    fe.e.guard_at = guard_at
    # --- 28 Dec, Tomas: no hand across a thing, through the blind or through the glass ---
    roll0 = dp.tape_roll

    def tape_roll(k, x, y, s_, ang=0.0):                       # the roll held by its rim, like a door's handle: the fist closed round it
        c = k.c
        if not BAR:
            return roll0(k, x, y, s_, ang)
        m, hx, hy, w, d = BAR[0]; c.save(); c.set_matrix(m); X, Y = c.user_to_device(hx + d[0] * GRIP * w, hy + d[1] * GRIP * w); vx, vy = c.user_to_device_distance(*d); c.restore()
        X, Y = c.device_to_user(X, Y); vx, vy = c.device_to_user_distance(vx, vy); L = math.hypot(vx, vy); keep = dp.ROLL_GRIP[0]; dp.ROLL_GRIP[0] = 0
        roll0(k, X + vx / L * 27 * s_, Y + vy / L * 27 * s_, s_, 0.0); dp.ROLL_GRIP[0] = keep; c.save(); c.set_matrix(m); GH.lay(k, "don", "bar", hx, hy, w, d, 1); c.restore()
    dp.tape_roll = tape_roll
    cape0, crail0 = dp.blind_cape, dp.cape_rail

    def blind_cape(k, head, s_, *a):                           # 1.4: rail and slats both behind him: nothing runs through his neck or arms
        cape0(k, head, s_, *a); crail0(k, head, s_)
    dp.blind_cape = blind_cape; dp.cape_rail = lambda *a, **kw: None
    pmp = ps.pm; br0, rb0 = pmp.blind_rail, pmp.rail_bar

    def blind_rail(k, a, b, s_, *r):                           # 5.6, 5.3: the whole blind behind her head, her two fists over the rail
        br0(k, a, b, s_, *r); rb0(k, a, b, s_)
    pmp.blind_rail = blind_rail; pmp.rail_bar = lambda *a, **kw: None
    don0 = ps.don; cord1 = pm.cord_to; TUGX = [None]

    def don_t(k, at, *a, **kw):                                # 1.1, 6.2: his cord hangs behind him; only the fist closes over it
        if SID[0] in ("1.1", "6.2") and not BUSY[0] and not CANON[0]:
            BUSY[0] = True; k.c.push_group()
            try:
                hand = don0(k, at, *a, **kw)[0]["hands"][0]
            finally:
                k.c.pop_group(); BUSY[0] = False
            u = min(1.0, max(0.0, (hand[1] - (ps.at("don_cord")[1] - 310 * pm.DON_S)) / (150 * pm.DON_S))); cord0(k.c, pss.CORD_L, pss.GY0 + 2, (hand[0] + 3 - 12 * u, hand[1]), pss.PULL)
            o, h = don0(k, at, *a, **kw); hs = list(o["hands"]); hs[0] = (hs[0][0] - 10 * u, hs[0][1] - 66); return dict(o, hands=hs), h      # the pull's two strokes: above his fist, not across his arm
        return don0(k, at, *a, **kw)
    BUSY = [False]; ps.don = don_t
    pm.cord_to = lambda c, x, top, hand, pull: None if tuple(pull) == tuple(pss.PULL) else cord0(c, x, top, hand, pull)
    rob0 = ps.robot

    def robot(k, at, *a, **kw):                                # 5.3: its arms beside it, not across Sofia and not into the guard
        if SID[0] == "5.3" and "arms" in kw:
            kw["arms"] = {((-80, -30), (40, 0)): ((-12, -10), (6, 0))}.get(kw["arms"], kw["arms"]); kw["arms"] = ((-30, -40), kw["arms"][1]) if kw["arms"][0] == (-70, -20) else kw["arms"]
        return rob0(k, at, *a, **kw)
    ps.robot = robot

    def s51(t):                                                # 5.1: he knocks ON the pane: the fist front-on, whole inside the glass
        near = any(0.0 <= t - q < 0.07 for q in fe.KNOCKS_51); up = t >= fe.KNOCKS_51[0] - 0.12

        def cast(k):
            e = fe.e; heads = {}; tx, ty = KN if near else (KN[0] - 5, KN[1] + (14 if up else 30))
            o = e.through_glass(k, lambda: guard_at(k, e.sto.DOOR[0] + e.sto.DOOR[2] / 2 - 14, pose_r=(tx, ty), pose_l=(-40, -200)), 0.0)
            heads["guard"] = (o["head"][0], o["head"][1], 40 * e.GS); lx, ly = o["hands"][0]; e.cv_plain(k, lx - 4, ly + 22, 0.62, word=False); e.fingers(k, lx + 6, ly + 2, d=-1)
            if near:
                c = k.c; rx, ry = o["hands"][1]; ry -= 9; rx += 2; c.set_source_rgb(*kit.INK); c.set_line_width(2.4); c.set_line_cap(1)
                for a in (-2.6, -2.0, -1.4, -0.8):              # short strokes on the pane round the fist
                    c.move_to(rx + 23 * math.cos(a), ry - 4 + 23 * math.sin(a)); c.line_to(rx + 32 * math.cos(a), ry - 4 + 32 * math.sin(a)); c.stroke()
                c.set_line_cap(0)
            return heads
        pss.DOOR_OPEN[0] = 0.0
        return dict(ps.S("5.1n", (130, ps.F - 150, 1.75), dict(blind="torn", tape=True, spun=True), cast), own_cam=True)
    fe.s51 = s51
    for nm in dir(pf):
        v = getattr(pf, nm)
        if isinstance(v, dict) and callable(v.get("5.1")):
            v["5.1"] = s51
    fe.e.fingers = lambda k, *a, **kw: glay(k, 0) if G else None


GUARD_PHONE = ["guard_phone_cu.png"]                          # ps_cut10: the picture with the film's own photo on it
PHONE = os.path.join(HERE, "..", "season-2", "episodes", "04-first-contract", "set", "set_gemini", "phone_cu", "36a_take1.jpg")
EDGE = [(288, 640), (291, 590), (308, 560), (340, 541), (380, 532), (860, 470), (905, 475), (940, 505), (962, 555), (1040, 1172), (1062, 1154), (1085, 1146), (1110, 1150), (1130, 1175), (1150, 1250), (1175, 1300), (1203, 1345),
        (1212, 1380), (1217, 1500), (1226, 1580), (1222, 1630), (1195, 1730), (1160, 1820), (1120, 1890), (1088, 1928), (1068, 2010), (1054, 2108), (1077, 2145), (1077, 2175), (1042, 2325), (1049, 2348), (1005, 2576), (522, 2576),
        (560, 2480), (610, 2300), (636, 2235), (668, 2085), (680, 2065), (703, 2055), (707, 2004), (690, 1994), (640, 1950), (590, 1890), (550, 1843), (530, 1846), (480, 1835), (445, 1800), (432, 1742), (380, 1702), (340, 1650),
        (323, 1610), (325, 1578), (345, 1555), (312, 1520), (299, 1480), (302, 1440), (325, 1412), (295, 1380), (287, 1340), (295, 1300), (320, 1272), (352, 1265), (374, 1252), (330, 1222), (280, 1180), (256, 1140), (258, 1100), (280, 1082), (310, 1078), (344, 1085)]
QUAD = [(325, 583), (914, 508), (1066, 1728), (480, 1806)]    # his screen's corners in the take


def build_phones():
    """0:42 and 1:04: Don's own phone hand of S2 E04 (Tomas's Gemini, approved), his skin and sleeve changed, our screens on it"""
    import of_ui, ps_ui
    a = cv2.imread(PHONE).astype(np.float32); H, W = a.shape[:2]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array(EDGE, np.int32)], 255, cv2.LINE_AA); yy, xx = np.mgrid[:H, :W]
    B, G_, R = a[..., 0], a[..., 1], a[..., 2]; q = np.zeros((H, W), np.uint8); cv2.fillPoly(q, [np.array(QUAD, np.int32)], 255); inq = q > 0
    dark = a.max(2) < 95; skin = (R - B > 40) & (R > 150) & ~dark
    near = inq & (xx < 480) & (yy > 1240) & (yy < 1720) & ((np.abs(a - np.array([249, 243, 245])).max(2) > 26)); lab, n = ndimage.label(near); big = [i for i in range(1, n + 1) if (lab == i).sum() > 1500]; finger = ndimage.binary_dilation(np.isin(lab, big), iterations=1)
    k_ = np.zeros((H, W), np.uint8); cv2.fillPoly(k_, [np.array([(288, 640), (291, 590), (308, 560), (340, 541), (380, 532), (860, 470), (905, 475), (940, 505), (962, 555), (1098, 1650), (1096, 1700), (1080, 1735), (1050, 1760), (1010, 1775), (530, 1846), (480, 1835), (445, 1800), (432, 1742)], np.int32)], 255)
    corner = inq & ~finger & (dark | (np.abs(a - np.array([249, 243, 245])).max(2) > 40)) & ((yy < 600) | (yy > 1690)) & (B >= R - 2)      # the screen's round corners stay the frame's
    lab, n = ndimage.label(corner | ((k_ > 0) & ~inq & (B >= R - 2) & dark)); frame = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1; corner &= frame; rim = (m > 0) & (cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5) < 11) & (yy < 2570)
    for who, tone, slv, fr in (("pam", (171, 219, 255), (145, 69, 102), (158, 100, 134)), ("guard", (140, 176, 230), None, None)):
        o = a.copy(); r = np.clip(a.min(2) / 158.0, 0.5, 1.0); f = np.where(r > 0.93, 1.0, 0.93)[..., None]; f = cv2.GaussianBlur(f.astype(np.float32), (0, 0), 1.2)[..., None]
        ink = np.clip((a.max(2) - 60) / 120.0, 0, 1)[..., None]; dk = np.array([22, 28, 40.0])
        sk = (yy < 2150) & ~inq | finger; o = np.where(sk[..., None], dk * (1 - ink) + np.array(tone) * f * ink, o)
        sl = (yy > 2040) & (R - B < 40); low = yy > np.interp(xx, [636, 700, 760, 850, 950, 1010, 1042], [2262, 2240, 2234, 2245, 2280, 2315, 2350])
        if who == "pam":
            o = np.where(sl[..., None], dk * (1 - ink) + np.array(slv) * ink, o)
        else:
            o = np.where((sl & low)[..., None], np.array([26, 20, 20.0]) + 22 * (1 - ink), np.where(sl[..., None], dk * (1 - ink) + np.array([240, 246, 247.0]) * ink, o))
        if fr:
            d = ndimage.distance_transform_edt(~(~(k_ > 0))); t = np.clip((d - 9) / 2.0, 0, 1)[..., None]; o = np.where((frame & ~inq | corner)[..., None], dk * (1 - t) + np.array(fr) * t, o)
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1040, 2160); c = cairo.Context(s); c.scale(10, 10); of_ui.full(c, 0, 0, 104, 216, of_ui.invite_small if who == "pam" else ps_ui.post); s.flush()
        t = np.ndarray((2160, 1040, 4), np.uint8, s.get_data())[..., :3].copy(); M = cv2.getPerspectiveTransform(np.float32([(0, 0), (1040, 0), (1040, 2160), (0, 2160)]), np.float32(QUAD))
        w = cv2.warpPerspective(t, M, (W, H), flags=cv2.INTER_AREA).astype(np.float32); al = cv2.GaussianBlur((inq & ~finger & ~corner).astype(np.float32), (0, 0), 0.9)[..., None]; o = o * (1 - al) + w * al
        rm = cv2.GaussianBlur(rim.astype(np.float32), (0, 0), 0.8)[..., None]; o = o * (1 - rm) + dk * rm
        cv2.imwrite(os.path.join(OUT, "%s_phone_cu.png" % who), np.dstack([o.clip(0, 255).astype(np.uint8), cv2.GaussianBlur(m, (0, 0), 0.8)]))


GEM = os.path.join(HERE, "..", "pick-a-side", "gemini")


def build_takes():
    """Tomas's own Gemini takes of 28 Dec: the guard's writing hand (0:51) and Sofia with the card in both hands (1:06)"""
    a = cv2.imread(os.path.join(GEM, "3_Pen_051_gemini.jpg")); H, W = a.shape[:2]; bg = np.median(a[600:1000, 200:1200].reshape(-1, 3), 0); m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.array([(855, 1676), (900, 1692), (925, 1690), (1000, 1660), (1220, 1690), (1449, 1770), (1449, 2030), (1100, 2010), (900, 1850), (915, 1765), (885, 1735)], np.int32)], 255)
    d = np.abs(a.astype(int) - bg).max(2) > 26; lab, n = ndimage.label(ndimage.binary_closing(d & (m > 0), iterations=2)); k_ = ndimage.binary_fill_holes(lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    sh = (a.max(2) - a.min(2) < 40) & (a.mean(2) > 130) & (np.mgrid[:H, :W][1] < 925); k_ &= ~sh
    al = cv2.GaussianBlur((k_ * 255).astype(np.uint8), (0, 0), 0.9); cv2.imwrite(os.path.join(OUT, "guard_pen_cu.png"), np.dstack([a, al])[1640:2040, 850:])
    g = cv2.imread(os.path.join(GEM, "6_Sofia_card_106_gemini.jpg")); w = cv2.resize(cv2.imread(os.path.join(GEM, "6_Sofia_card_106_work.png")), (g.shape[1], g.shape[0]), interpolation=cv2.INTER_CUBIC)
    m = np.zeros(g.shape[:2], np.uint8); cv2.fillPoly(m, [np.array([(345, 1075), (470, 1075), (620, 1060), (820, 1060), (975, 1090), (1040, 1090), (1135, 1165), (1262, 1390), (1290, 1720), (1290, 1860), (1190, 2000), (1190, 2370), (870, 2440), (490, 2440), (490, 1960), (365, 1900), (330, 1500), (285, 1470), (318, 1420)], np.int32)], 255)
    al = cv2.GaussianBlur(m, (0, 0), 2.0); al[(np.abs(g.astype(int) - w).max(2) < 14) & (cv2.erode(m, np.ones((25, 25), np.uint8)) == 0)] = 0
    pur = (g[..., 0].astype(int) - g[..., 1] > 45) & (g[..., 2] < 130) & (np.mgrid[:g.shape[0], :g.shape[1]][1] < 420); al[cv2.dilate(pur.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0] = 0
    cv2.imwrite(os.path.join(OUT, "sofia_card_patch.png"), np.dstack([g, al]))
    b = cv2.imread(os.path.join(OUT, "pam_phone_cu.png"), -1); v = b.astype(int); gr = (v[..., 1] - v[..., 2] > 60) & (v[..., 1] - v[..., 0] > 40); ys, xs = np.nonzero(gr); cx, cy, L = xs.mean(), ys.mean(), np.ptp(xs) / 2
    s = cairo.ImageSurface.create_from_png(os.path.join(OUT, "pam_phone_cu.png")); c = cairo.Context(s); c.translate(cx, cy); c.rotate(math.radians(-7.2)); r = 0.42 * L; h = 0.44 * L; w_ = 1.02 * L
    c.new_path(); c.arc(w_ - r, 0, r, -math.pi / 2, math.pi / 2); c.arc(-w_ + r, 0, r, math.pi / 2, 1.5 * math.pi); c.close_path(); c.set_source_rgb(0.06, 0.42, 0.20); c.fill(); c.set_source_rgb(1, 1, 1); c.set_line_width(0.15 * L); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(-0.26 * L, 0.02 * L); c.line_to(-0.06 * L, 0.2 * L); c.line_to(0.3 * L, -0.2 * L); c.stroke(); s.write_to_png(os.path.join(OUT, "pam_phone_ok.png"))
    for n_ in ("cu", "ok"):                                  # 6.1: her own sleeve is the rig's; only the hand and its wrist
        z = cv2.imread(os.path.join(OUT, "pam_phone_%s.png" % n_), -1); yy, xx = np.mgrid[:z.shape[0], :z.shape[1]]; edge = np.interp(xx[0], [680, 760, 850, 950, 1060], [2068, 2052, 2056, 2078, 2115]); z[yy > edge[None] + 6] = 0
        cv2.imwrite(os.path.join(OUT, "pam_phone_%s_small.png" % n_), z)


if __name__ == "__main__":
    build(); build_phones(); build_takes()
