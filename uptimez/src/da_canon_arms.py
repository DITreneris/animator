"""The Double Agent (15a, 15b), from zero (28 Dec, Tomas: "viską iš naujo daryk nuo nulio", "pagal kanoną"): the arms.

The canon's method, as season 2 draws everybody (uptimez/season-2/characters/gemini_arms_s2.py, Tomas 23 Dec): the library's
D sheets were painted on our own rigs, so a cell's ARM is cut WHOLE, shoulder to fingertips, sleeve and hand in one piece,
and laid at the rig's shoulder instead of the rig's arm. No code hand, no hand glued on a sleeve, no drawn wrist.
A pose is a cell of the sheet, held as painted; `turn` swings the whole arm about the shoulder.

  python3 da_canon_arms.py <uptimez/the-blueprint/rough_work/pic_hands>   cuts -> ../the-double-agent/canon_arms/*.png, bank.json, sheet.png
  install() after da_gem_hands.install() (BARE: every old hand off)"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-double-agent", "canon_arms")
U = 8
SHEET = {"don": "don_gemini/library_v1/don_library_D_basic.png", "pam": "pam_gemini/library_v1/pam_library_D_basic.png"}
S = {"don": 1.17, "pam": 1.13}                               # sheet pixels to a rig unit
# (who, pose, screen side): cell (row, col), shoulder pivot, seeds in the sleeve, seeds in the hand (sheet pixels)
CELLS = {("don", "rest", -1): ((93, 131), [(95, 180)], [(93, 258)]),
         ("don", "rest", 1): ((219, 131), [(214, 180)], [(222, 258)]),
         ("don", "flat", -1): ((1045, 1071), [(1030, 1120)], [(1012, 1200)]),
         ("don", "point", -1): ((424, 444), [(400, 443)], [(345, 440)]),
         ("don", "palm", -1): ((1043, 444), [(1040, 480), (1020, 507)], [(978, 518)]),
         ("don", "wave", -1): ((416, 758), [(425, 775), (378, 800)], [(377, 748)]),
         ("don", "finger", -1): ((730, 758), [(735, 775), (697, 805)], [(688, 768)]),
         ("don", "press", 1): ((219, 1071), [(214, 1110), (225, 1135)], [(247, 1118)]),
         ("don", "mug", -1): ((406, 1071), [(405, 1100), (400, 1130)], [(437, 1110)]),
         ("don", "grip", 1): ((846, 1071), [(843, 1095), (858, 1122)], [(882, 1110)]),
         ("don", "chest", -1): ((103, 758), [(95, 790), (125, 806)], [(160, 787)]),
         ("don", "thumb", -1): ((1044, 758), [(1034, 790), (1052, 808)], [(1092, 803)]),
         ("pam", "rest", -1): ((106, 152), [(97, 200)], [(86, 272)]), ("pam", "rest", 1): ((209, 152), [(216, 200)], [(229, 272)]),
         ("pam", "palm", -1): ((1047, 467), [(1040, 480), (1020, 520)], [(988, 531)]),
         ("pam", "grip", 1): ((834, 1093), [(840, 1110), (855, 1140)], [(887, 1118), (900, 1130)])}
# the bones as painted: shoulder is the pivot; elbow, wrist, the hand's middle (sheet pixels)
BONES = {"rest": ((92, 185), (92, 236), (92, 258)), "flat": ((1030, 1125), (1014, 1178), (1010, 1203)), "point": ((395, 443), (366, 441), (345, 440)),
         "palm": ((1033, 500), (1003, 513), (978, 514)), "wave": ((386, 814), (377, 774), (376, 742)),
         "finger": ((698, 814), (690, 782), (690, 758)), "press": ((214, 1135), (238, 1124), (256, 1110)),
         "mug": ((394, 1132), (424, 1120), (441, 1110)), "grip": ((841, 1125), (872, 1119), (890, 1110)),
         "chest": ((96, 820), (140, 797), (165, 786)), "thumb": ((1030, 820), (1072, 806), (1092, 802))}
# an arm the shot needs for something else (it holds the throne's armrest, the sheet): not a resting arm, waits for its own cell
BUSY = {("1.1", "don", -1), ("1.1h", "don", -1), ("0.1", "don", -1), ("0.1b", "don", -1), ("8", "don", -1), ("6.8", "don", 1), ("6.8b", "don", 1)}


BONES_PAM = {"palm": ((1030, 520), (1007, 528), (985, 531)), "grip": ((848, 1140), (872, 1137), (896, 1131)), "rest": ((94, 200), (86, 245), (86, 280))}


def build(lib):
    import cv2
    import numpy as np
    from scipy import ndimage as nd
    os.makedirs(OUT, exist_ok=True); bank = {}; tiles = []; sh = {}
    for (who, pose, side), (piv, sl, hd) in CELLS.items():
        if who not in sh:
            sh[who] = cv2.imread(os.path.join(lib, SHEET[who]))
        x0, y0 = max(0, piv[0] - 150), max(0, piv[1] - 100); im = sh[who][y0:piv[1] + 190, x0:piv[0] + 150]
        u = cv2.GaussianBlur(cv2.resize(im, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC), (0, 0), U * .30).astype(np.int16)
        B, G, R = u[..., 0], u[..., 1], u[..., 2]
        skin = (R > 205) & (R - B > 34) & (G > 130) & (R - G > 10)
        cloth = (R > 232) & (G > 232) & (B > 222) if who == "don" else (B - G > 46) & (R - G > 14) & (B > 90)
        if who == "pam":                                      # (the dark fill in the curl of her hanging hand read as a hole)
            br = ((R - B > 25) & (R > 110) & (R <= 205)).astype(np.uint8); skin |= cv2.dilate(cv2.morphologyEx(br, cv2.MORPH_OPEN, np.ones((2 * U, 2 * U), np.uint8)), np.ones((5, 5), np.uint8)) > 0
        q = lambda p: ((p[1] - y0) * U + U // 2, (p[0] - x0) * U + U // 2)
        got = {}
        for nm, cl, seeds in (("cloth", cloth, sl), ("skin", skin, hd)):
            lab, n = nd.label(nd.binary_erosion(cl, iterations=2)); m = np.zeros(cl.shape, bool)
            for p in seeds:
                yy, xx = q(p); w_ = lab[yy - 9 * U:yy + 9 * U + 1, xx - 9 * U:xx + 9 * U + 1]; hits = np.argwhere(w_)
                assert len(hits), (who, pose, side, nm, p)
                h_ = hits[np.argmin(((hits - 9 * U) ** 2).sum(1))]; m |= lab == w_[tuple(h_)]
            if nm == "skin":                                                    # fingers the ink divides: every whole piece by the hand
                yy, xx = q(hd[0])
                for i, o_ in enumerate(nd.find_objects(lab), 1):
                    cy, cx = [(z_.start + z_.stop) / 2 for z_ in o_]; big = max(z_.stop - z_.start for z_ in o_)
                    if math.hypot(cy - yy, cx - xx) < 44 * U and big < 46 * U and not (pose == 'wave' and cx > (404 - x0) * U) and (lab[o_] == i).sum() > 6 * U * U:
                        m |= lab == i
            got[nm] = nd.binary_dilation(m, iterations=2) & cl
        m = got["cloth"] | got["skin"]; ln = int(2.6 * U)                       # the ink between and round them
        full = nd.binary_fill_holes(cv2.morphologyEx(np.pad(m, 60).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ln * 2 + 1,) * 2)))[60:-60, 60:-60]
        full = cv2.dilate(full.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2.9 * U) | 1,) * 2)) > 0
        sm = lambda a, z: np.clip((cv2.GaussianBlur(a.astype(np.float32), (0, 0), z) - .5) * 1.6 + .5, 0, 1)
        out = np.dstack([sm(got["cloth"], 1.8), sm(got["skin"], 1.8), np.zeros(m.shape), sm(full, 2.0)])      # b: cloth, g: skin, a: all; the film colours them
        ys, xs = np.nonzero(full); a, b = ys.min() - 4, xs.min() - 4; out = out[max(0, a):ys.max() + 5, max(0, b):xs.max() + 5]
        nme = "%s_%s_%s" % (who, pose, "L" if side < 0 else "R"); cv2.imwrite(os.path.join(OUT, nme + ".png"), (out * 255).astype(np.uint8))
        q2 = lambda p: [(p[0] - x0) * U - int(max(0, b)), (p[1] - y0) * U - int(max(0, a))]
        bank[nme] = dict(p=q2(piv), s=S[who] * U, bones=[q2(p) for p in (BONES if who == "don" else BONES_PAM)[pose]] if pose in BONES and (pose, side) != ('rest', 1) else None, side=side)
        print(nme, out.shape)
    json.dump(bank, open(os.path.join(OUT, "bank.json"), "w"), indent=1)


_B, _C, _O = {}, {}, {}


def _pic(name, col, skin):
    import cairo, cv2, numpy as np, kit
    key = (name, tuple(col), tuple(skin))
    if key not in _C:
        m = cv2.imread(os.path.join(OUT, name + ".png"), -1).astype(np.float32) / 255; a = m[..., 3:]; f, h = m[..., :1], m[..., 1:2]
        rgb = np.array(kit.INK) * (1 - np.clip(f + h, 0, 1)) + np.array(col[:3]) * f + np.array(skin[:3]) * h
        px = (np.dstack([rgb[..., ::-1] * a, a]).clip(0, 1) * 255).astype(np.uint8).copy(order="C")
        _C[key] = (px, cairo.ImageSurface.create_for_data(px, cairo.FORMAT_ARGB32, px.shape[1], px.shape[0]))
    return _C[key][1]


def lay(k, who, pose, side, sx, sy, col, skin, w=17, turn=0.0):
    """the painted arm at the rig's shoulder (sx, sy)"""
    import cairo
    if not _B:
        _B.update(json.load(open(os.path.join(OUT, "bank.json"))))
    n = "%s_%s_%s" % (who, pose, "L" if side < 0 else "R"); e = _B[n]; c = k.c; z = 1.0 / e["s"]
    c.save(); c.translate(sx, sy); c.rotate(turn); c.scale(z, z); c.set_source_surface(_pic(n, col, skin), -e["p"][0], -e["p"][1])
    c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


PALM = 14.0                                                 # rig units from the rig's sleeve end to the painted hand's middle
_H = {}


def _hand(name):
    """the painted hand with its cuff and the last of its painted sleeve -> (mask, wrist, hand's middle, axis angle,
    the sleeve's width there); mask pixels"""
    import cv2, numpy as np
    if name not in _H:
        e = _B[name]; U_ = 8; im = cv2.imread(os.path.join(OUT, name + ".png"), -1); E, W, C = [np.array(p, float) for p in e["bones"]]
        ax = (C - E) if "rest" not in name else (C - W); ax = ax / np.hypot(*ax); ys, xs = np.mgrid[:im.shape[0], :im.shape[1]]
        r = (xs - W[0]) * ax[0] + (ys - W[1]) * ax[1]; m = -(xs - W[0]) * ax[1] + (ys - W[1]) * ax[0]
        wide = max(9, 13) * U_ * 3
        sk = (im[..., 1] > 128) & (np.hypot(xs - C[0], ys - C[1]) < 60 * U_)      # the cuff's line: where the skin begins on the axis
        on = sk & (np.abs(m) < 2 * U_); r0 = r[on].min() if on.any() else 0.0
        cl = (im[..., 0] > 128) & (np.abs(r - (r0 - 5.5 * U_)) < U_ * .6) & (np.abs(m) < 16 * U_)
        h_ = np.zeros(33 * U_, bool); h_[np.round(m[cl]).astype(int) + 16 * U_] = True; mid0 = 16 * U_ + int(np.median(m[cl & (np.abs(m) < 6 * U_)]))
        lo = hi = mid0                                      # the forearm's own cloth, up to its lines (a folded upper arm lies beside it)
        while h_[lo - 3:lo].any():
            lo -= 1
        while h_[hi + 1:hi + 4].any():
            hi += 1
        lo, hi = lo - 16 * U_ - 2.3 * U_, hi - 16 * U_ + 2.3 * U_
        near = np.hypot(xs - C[0], ys - C[1]) < 62 * U_
        skin_ = cv2.dilate((im[..., 1] > 60).astype(np.uint8), np.ones((int(3.6 * U_) * 2 + 1,) * 2, np.uint8)) > 0
        keep = (r > r0 - 5 * U_) & near & (((im[..., 0] < 60) & skin_) | (np.abs(m - (lo + hi) / 2) < (hi - lo) / 2 + 1.0 * U_) & (r < r0 + 4 * U_))
        a_ = im.copy(); a_[~keep] = 0
        n_, lab, st, _ = cv2.connectedComponentsWithStats((a_[..., 3] > 20).astype(np.uint8)); big = 1 + int(np.argmax(st[1:, 4])); a_[lab != big] = 0
        mid = (lo + hi) / 2; w0 = W + ax * (r0 - 5 * U_ - 0) + np.array([-ax[1], ax[0]]) * mid
        _H[name] = (a_, w0, C, math.atan2(ax[1], ax[0]), (hi - lo) / U_)
    return _H[name]


_PX = {}


def _paint(name, col, skin):
    import cairo, numpy as np, kit
    key = (name, tuple(col), tuple(skin))
    if key not in _PX:
        m = _hand(name)[0].astype(np.float32) / 255; a = m[..., 3:]; f, h = m[..., :1], m[..., 1:2]
        rgb = np.array(kit.INK) * (1 - np.clip(f + h, 0, 1)) + np.array(col[:3]) * f + np.array(skin[:3]) * h
        px = (np.dstack([rgb[..., ::-1] * a, a]).clip(0, 1) * 255).astype(np.uint8).copy(order="C")
        _PX[key] = (px, cairo.ImageSurface.create_for_data(px, cairo.FORMAT_ARGB32, px.shape[1], px.shape[0]))
    return _PX[key][1]


LW = 2.6 / 1.17                                             # the sheet's line in rig units
SH, EL = 22.0, 19.5                                         # the sheet's sleeve: at the shoulder, at the elbow (outside the line)


ELBOWS, CUR = [], [None]                                     # every painted bent arm of the drawing: who, side, shoulder, elbow, wrist
IN_BODY, FOLDED, OVER = -10, 45, 6                          # rig units toward his middle; degrees inside the bend; units over the shoulder


def _seen(k, S_, el, W_):
    import da_hand_gate as g
    if CUR[0] and not g._IN_REDRAW[0] and k.c.get_target().get_width() > 100:
        m = k.c.get_matrix(); t = -math.atan2(-m.xy, m.yy); ca, sa = math.cos(t), math.sin(t)      # (his own upright: a bow or a lean taken out)
        ELBOWS.append(CUR[0] + tuple((x * ca - y * sa, x * sa + y * ca) for x, y in (m.transform_point(*p) for p in (S_, el, W_))))


def check_elbows():
    """(28 Dec, Tomas: "ar taip būna pas žmogų?") the painted arms of the drawing just made. BODY: the elbow bent in
    toward his own middle. FOLD: the bend shut tighter than an arm goes. OVER: the elbow above the shoulder with the
    hand under it. The old gates read the code's arms, not these."""
    out = {}
    for who, side, S_, E, W_ in ELBOWS:                     # the last drawing of an arm is the one that is seen
        l1 = math.hypot(E[0] - S_[0], E[1] - S_[1]); l2 = math.hypot(W_[0] - E[0], W_[1] - E[1])
        if l1 < 1 or l2 < 1:
            continue
        u = l1 / 48.0; a = math.degrees(math.acos(max(-1, min(1, ((S_[0] - E[0]) * (W_[0] - E[0]) + (S_[1] - E[1]) * (W_[1] - E[1])) / (l1 * l2))))); f = []
        if side * (E[0] - S_[0]) / u < IN_BODY:
            f.append("BODY %d" % (side * (E[0] - S_[0]) / u))
        if a < FOLDED and side * (W_[0] - S_[0]) / u > 20:      # (a mug at his own chest or mouth, D14: the bend is the cell's)
            f.append("FOLD %d deg" % a)
        if S_[1] - E[1] > OVER * u and W_[1] > S_[1]:
            f.append("OVER")
        out[(who, side)] = f
    return ["%s %s: %s" % (w, "L" if s_ < 0 else "R", ", ".join(f)) for (w, s_), f in out.items() if f]


def sleeve(k, S_, el, W_, wr, col, crease=True):
    """the sheet's sleeve in one outline, shoulder, elbow, cut wrist (wr: its width there, its line included)"""
    import cairo, kit
    (sx, sy), (wx, wy), c = S_, W_, k.c
    _seen(k, S_, el, W_)

    def cap(x0, y0, x1, y1, r0, r1, flat=False):
        a = math.atan2(y1 - y0, x1 - x0); c.new_path(); c.arc(x0, y0, r0, a + math.pi / 2, a + 1.5 * math.pi)
        if flat:
            c.line_to(x1 + math.sin(a) * r1, y1 - math.cos(a) * r1); c.line_to(x1 - math.sin(a) * r1, y1 + math.cos(a) * r1)
        else:
            c.arc(x1, y1, r1, a - math.pi / 2, a + math.pi / 2)
        c.close_path()
    r = lambda w_: w_ / 2
    up = (sx, sy, el[0], el[1], r(SH), r(EL)); fo = (el[0], el[1], wx, wy, r(EL), wr / 2)
    cap(*up); c.set_source_rgb(*kit.INK); c.fill()
    cap(*(up[:4] + (up[4] - LW, up[5] - LW))); c.set_source_rgb(*col[:3]); c.fill()
    cap(*fo, flat=True); c.set_source_rgb(*kit.INK); c.fill()
    e_ = 1.2; q = math.hypot(wx - el[0], wy - el[1]) or 1; fx, fy = wx + (wx - el[0]) / q * e_, wy + (wy - el[1]) / q * e_
    cap(el[0], el[1], fx, fy, r(EL) - LW, wr / 2 - LW, flat=True); c.set_source_rgb(*col[:3]); c.fill()
    b = math.atan2(sy - el[1], sx - el[0]); g = abs((b - math.atan2(wy - el[1], wx - el[0]) + math.pi) % (2 * math.pi) - math.pi)
    if g > 0.55:                                            # one sleeve round the elbow: the upper arm's end cleared of the lower's line
        c.save(); c.new_path(); c.arc(el[0], el[1], r(EL) + 1.0, 0, 2 * math.pi); c.clip()
        cap(*(up[:4] + (up[4] - LW, up[5] - LW))); c.set_source_rgb(*col[:3]); c.fill(); c.restore()
    if crease and 1.1 < g < 2.2:                                             # the sheet's short crease inside the bend
        h = b + ((math.atan2(wy - el[1], wx - el[0]) - b + math.pi) % (2 * math.pi) - math.pi) / 2; rr = r(EL) - LW
        d0 = min(rr / max(math.sin(g / 2), .30), 30); c.move_to(el[0] + math.cos(h) * (d0 + 1), el[1] + math.sin(h) * (d0 + 1))
        c.line_to(el[0] + math.cos(h) * (d0 - 7), el[1] + math.sin(h) * (d0 - 7)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(LW); c.set_source_rgb(*kit.INK); c.stroke()


def lay_to(k, name, flip, sx, sy, el, hd, col, skin, rot=0.0, only_hand=False):
    """the canon's arm bent as the shot bends it: the sheet's sleeve (its widths, its line, its round elbow) in one
    outline from the shoulder into the painted cuff and hand; hd: the painted hand's middle. rot: the wrist turned"""
    import cairo, kit
    if not _B:
        _B.update(json.load(open(os.path.join(OUT, "bank.json"))))
    m, w0, C, ang, wide = _hand(name); z = 1.0 / _B[name]["s"]; c = k.c; wr = wide / _B[name]["s"] * 8
    if flip:
        W_ = m.shape[1]; w0 = (W_ - 1 - w0[0], w0[1]); C = (W_ - 1 - C[0], C[1]); ang = math.pi - ang
    fa = math.atan2(hd[1] - el[1], hd[0] - el[0]) + rot; t = fa - ang; ca, sa = math.cos(t), math.sin(t)
    vx, vy = (w0[0] - C[0]) * z, (w0[1] - C[1]) * z; wx, wy = hd[0] + vx * ca - vy * sa, hd[1] + vx * sa + vy * ca   # the cut sleeve's middle

    c.save(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if only_hand:
        return _put(c, name, flip, m, C, hd, t, z, col, skin)
    sleeve(k, (sx, sy), el, (wx, wy), wr, col)
    _put(c, name, flip, m, C, hd, t, z, col, skin)


def _put(c, name, flip, m, C, hd, t, z, col, skin):
    import cairo
    c.translate(hd[0], hd[1]); c.rotate(t); c.scale(z, z)
    if flip:
        c.translate(m.shape[1] - 1 - C[0], -C[1]); c.scale(-1, 1); c.set_source_surface(_paint(name, col, skin), 0, 0)
    else:
        c.set_source_surface(_paint(name, col, skin), -C[0], -C[1])
    c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


MUG = dict(give=False, turn=0.0, u=0.0, up=(0, 0), inside=None)   # what the shot asks of the mug cell (set by the shot, da_canon_mug)
HANG = 34                                                   # degrees off straight down: both bones within it = the arm hangs
LAID = []; BARE_NOW = []
# (shot, side) -> the cell; a function of (upper, fore) angles where one shot does two things
JOBS = {("1.1", -1): "grip", ("1.1h", -1): "grip", ("0.1", -1): "grip", ("0.1b", -1): "grip", ("8", -1): "grip",
        ("1.2", -1): "palm", ("1.2", 1): "rest", ("1.3", -1): "wave", ("1.3", 1): "wave", ("2.4", 1): "rest", ("2.4", -1): "rest",
        ("3.1", -1): "MUG", ("3.1", 1): "palm", ("3.3r", -1): "MUG", ("4.1", 1): "palm",
        ("4.2", -1): "finger", ("4.2", 1): "palm", ("5.2", -1): "palm", ("5.2", 1): "MUG", ("0.1c", -1): "point",
        ("6.4", 1): "press", ("6.8", -1): "press", ("6.8", 1): "SHEET", ("6.8b", 1): "SHEET", ("7.2", 1): "palm", ("7.2", -1): "palm",
        ("7.4", -1): "wave", ("7.4", 1): "wave", ("7.3", 1): "wave"}
AIM = {**{(s_, -1): (3, -2) for s_ in ("1.1", "1.1h", "0.1", "0.1b", "8")}, ("4.1", 1): (-10, -5), ("5.2", -1): (-9, -9), ("7.2", 1): (24, -20)}                                                    # (shot, side): the hand moved onto the thing it holds (rig units)
TOP = []                                                    # this frame's hands, to lay again over the thing they hold
# Pam (28 Dec, her turn). PMUG: D14, the mug by its handle. PSHEET: H1/H2, a sheet. PSTAR: S63, a sticker pressed on
JOBS_PAM = {("4.1", -1): "palm", ("4.3", 1): "grip", ("6.1", -1): "PSHEET", ("6.2", -1): "PSHEET", ("6.4", -1): "PSHEET", ("7.2", -1): "PSHEET"}
AS_HELD = {}                                                # (shot, side) -> the shot's own elbow kept (its page lies along the forearm)
DON_AT = {}                                                 # (shot, side) -> his hand's middle on the frame
PAM = {}                                                    # (shot, side) -> what this drawing asks: dict(p=, at= on the frame, ...)


def want(k, side, p, at=None, **kw):
    """the shot asks for Pam's cell; at: where the thing is (this drawing's own space). p None: by JOBS_PAM or hanging"""
    import da_gem_hands as GH
    q = (GH.SHOT[0], side); PAM.pop(q, None)
    if p:
        c = k.c if hasattr(k, "c") else k; PAM[q] = dict(p=p, at=c.user_to_device(*at) if at else None, **kw)


def big(k, n, tip, ang, z, col, skin, from_="contact", **kw):
    """an insert: her cell `n` alone at scale z (frame px per rig unit), its forearm along `ang` (degrees) from out of
    frame; tip: where its working point lands (pstar: the fingertip; psheet: the edge under her fingers; pmug: the
    handle, or with base=True the mug's base)"""
    import da_canon_mug as M
    e = M.CELLS[n]; u = 1 / e["s"]; c = k.c; a = math.radians(ang); fl = kw.pop("flip", math.cos(a) * math.cos(math.radians(e["ang"])) < 0); q_ = -1 if fl else 1
    P = dict(pstar=(476, 984), psheet=(349.5, 171), pmug=(457, 1131), cpalm=(1230, 560), cmug=(453, 1167), cflat=(1025, 1238), cdown=(864, 611))[n]
    if kw.pop("base", False):
        P = ((467.8 + 505.6) / 2, 1156.8) if n == "pmug" else (473.8, 1189)
    d = ((P[0] - e["w0"][0]) * u, (P[1] - e["w0"][1]) * u); b = math.atan2(math.sin(a), math.cos(a) * q_); r = b - math.radians(e["ang"])
    o = (d[0] * math.cos(r) - d[1] * math.sin(r), d[0] * math.sin(r) + d[1] * math.cos(r)); E = (-300 * math.cos(b), -300 * math.sin(b))
    c.save(); c.translate(*tip); c.scale(z, z); c.translate(-o[0] * q_, -o[1]); m = c.get_matrix()
    M.bent(k, n, fl, 0, 0, col, skin, W=(0.001, 0), E=E, **kw); c.restore()


def big_palm(k, hand, ang, z, col, skin, flip=True):
    """an insert: her open palm (D8) at scale z, its forearm along `ang` from out of frame"""
    a = math.radians(ang); c = k.c; c.save(); c.translate(*hand); c.scale(z, z); E = (-300 * math.cos(a), -300 * math.sin(a))
    lay_to(k, "pam_palm_L", flip, 2 * E[0], 2 * E[1], E, (0, 0), col, skin); c.restore()


CLIENT = {}                                                 # (shot, side) -> dict(p=, turn=): his cell where the rig's style does not say it
BEND = [None]                                               # opt-in (31 Dec, 15b): degrees his pointing hand may turn from its forearm
NOFING = set()                                              # opt-in: (shot, side) her fingers not over the plan's edge (another hand is there)
DESK = [False]                                              # opt-in (31 Dec, 15b): behind the desk her elbows hang by her sides, not over her shoulders
PHI = [None]                                                # opt-in (31 Dec, 15b): her arm with the mug by its own bones (the upper arm's angle), no stretch to a typed place
LIMIT = 26                                                  # degrees: a hand flat on a desk turns this far with its forearm, no more


def chand(k, hx, hy, w, skin, seed, d, side):
    """the Client's hand at the end of his bare forearm (client_ps.hand's place): D16 on the desk, D7 where he points"""
    import client_ps as cps, client_ob as co, da_canon_mug as M, da_gem_hands as GH
    st = cps._STYLE.get("now", "fist"); arm = 1 if hx > 0 else -1; n = "cdown" if st == "point" else "cflat"
    n = CLIENT.get((GH.SHOT[0], arm), n); e = M.CELLS[n]; fl = arm > 0 if n == "cflat" else False; c = k.c
    q = math.hypot(*d) or 1; W = (hx - d[0] / q * 8, hy - d[1] / q * 8); a = math.degrees(math.atan2(d[1], d[0])); aim = cps._STYLE.get("aim_dev") if n == "cdown" else None
    if aim:
        ax, ay = c.device_to_user(*aim); a = math.degrees(math.atan2(ay - W[1], ax - W[0])) + 6
        if BEND[0] is not None:
            fa = math.degrees(math.atan2(d[1], d[0])); a = fa + max(-BEND[0], min(BEND[0], (a - fa + 180) % 360 - 180))
    elif n == "cflat":
        a = 90 + max(-LIMIT, min(LIMIT, (a - 90 + 180) % 360 - 180))
    c.save(); c.translate(*W); c.rotate(math.radians(a - 90)); c.scale(-1 if fl else 1, 1); z = 1 / e["s"]
    c.translate((e["S"][0] - e["w0"][0]) * z, (e["S"][1] - e["w0"][1]) * z); M._place(k, n, "unit", M._surf(n, "unit", (1, 1, 1), co.SKIN, M.WHITE, M.CHINA), False); c.restore()
    LAID.append(("client", n, arm))


def gem():
    import sys
    GH = sys.modules.get("da_gem_hands"); return bool(GH and GH.ON[0] and "kit" in _O)


def _pam(k, p, w, side, sx, sy, a1, a2, col, skin, ln, W0=17):
    """one of her arms; returns what `top` may lay again over the thing"""
    import da_canon_mug as M
    d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a))); u, f = d(a1), d(a1 + a2)
    el = (sx + u[0] * ln, sy + u[1] * ln); at = k.c.device_to_user(*w["at"]) if w.get("at") else None
    if p == "PMUG":
        fl = w.get("flip", side > 0); q_ = -1 if fl else 1; kw = dict(mug=w.get("mug", M.WHITE), inside=w.get("inside", M.COFFEE), gift=w.get("gift", False), kind=w.get("kind", "unit"), turn=w.get("turn", 0.0), grow=w.get("grow", 1.0))
        E = M.CELLS["pmug"]; z = 1 / E["s"]; q = lambda x, y: ((x - E["S"][0]) * z, (y - E["S"][1]) * z)
        if at is None or w.get("home", 0.0) >= 1.0:
            fn = lambda k_, over=False: M.bent(k_, "pmug", fl, sx, sy, col, skin, **kw)
            t = q(*E["w0"])
        else:                                               # the mug's base (or the handle, w["on"]) stands at `at`, the hand upright with it
            b = q((467.8 + 505.6) / 2, 1156.8) if w.get("on", "base") == "base" else q(457, 1131); W_ = q(*E["w0"]); a = math.radians(kw["turn"])
            ox, oy = (b[0] - W_[0]) * kw["grow"], (b[1] - W_[1]) * kw["grow"]; T = ((at[0] - sx) * q_, at[1] - sy); h_ = w.get("home", 0.0); T = (T[0] + (b[0] - T[0]) * h_, T[1] + (b[1] - T[1]) * h_); W = (T[0] - ox * math.cos(a) + oy * math.sin(a), T[1] - ox * math.sin(a) - oy * math.cos(a))
            t_ = math.radians(E["ang"] + kw["turn"]); dx, dy = -math.cos(t_), -math.sin(t_); up = w.get("l1", ln)
            bb = W[0] * dx + W[1] * dy; cc = W[0] ** 2 + W[1] ** 2 - up * up; di = bb * bb - cc; l2 = -bb + math.sqrt(di) if di > 0 else 40
            l2 = min(max(l2, 18), 62); Eb = (W[0] + dx * l2, W[1] + dy * l2); kw.pop("turn"); t = W
            if PHI[0] is not None and w.get("on", "base") == "base":
                p_ = math.radians(PHI[0]); l2 = max(30.0, math.hypot(*[b_ - a_ for a_, b_ in zip(q(*E["E"]), W_)])); Eb = (ln * math.sin(p_), ln * math.cos(p_)); W = t = (Eb[0] - dx * l2, Eb[1] - dy * l2)
            fn = lambda k_, over=False: M.bent(k_, "pmug", fl, sx, sy, col, skin, W=W, E=Eb, over=over, **kw)
        fn(k); return (sx + t[0] * q_, sy + t[1]), (p, side, fn)
    if p in ("PSHEET", "PSTAR"):
        if p == "PSHEET":
            if at is None:
                hd = (el[0] + f[0] * (ln - 6), el[1] + f[1] * (ln - 6)); e0 = el; el = _out((sx, sy), el, hd, side, ln, ln - 6); kept = hd[0] < e0[0]
            else:
                if DESK[0] and w.get("whole"):
                    at = (at[0] + side * DESK[0][2], at[1] + DESK[0][3])                                           # `at`: the sheet's edge between her fingers and her palm, 20 past the cuff
                l2 = ln + 14; el = _elbow((sx, sy), at, ln, l2, (sx + side * 14, sy + 90) if not w.get("whole") else (sx + side * DESK[0][0], sy + DESK[0][1]) if DESK[0] else (sx + side * 60, sy - 5)); g = (l2 - 20) / l2; hd = (el[0] + (at[0] - el[0]) * g, el[1] + (at[1] - el[1]) * g)
            n, fl = "psheet", (kept if at is None else hd[0] < el[0])
        else:
            l2 = ln - 14 + 51; el = _elbow((sx, sy), at, ln, l2, (sx + side * 40, sy + 60)); g = (ln - 14) / l2; hd = (el[0] + (at[0] - el[0]) * g, el[1] + (at[1] - el[1]) * g); n, fl = "pstar", hd[0] > el[0]
        q_ = -1 if fl else 1; E_ = ((el[0] - sx) * q_, el[1] - sy); W_ = ((hd[0] - sx) * q_, hd[1] - sy)
        fn = lambda k_, over=False: M.bent(k_, n, fl, sx, sy, col, skin, W=W_, E=E_, over=over and not w.get("whole"))   # (whole: the arm comes over the edge)
        fn(k)
        if DESK[0] and w.get("whole") and at is not None:   # the arm stays behind the plan; over its top edge her four fingers alone (da_gem_hands.over_plan's canon)
            import da_gem_hands as GH

            def fn(k_, over=False):
                if (GH.SHOT[0], side) in NOFING:
                    return
                was, GH.BARE[0] = GH.BARE[0], False
                try:
                    GH.lay(k_, "pam", "sheet", at[0], at[1] + DESK[0][4], DESK[0][5], (0.12 * side, 1), side, back=0, flip=side > 0)
                finally:
                    GH.BARE[0] = was
            return at, (p, side, fn)
        return hd, (p, side, fn)
    if p == "rest":
        lay(k, "pam", "rest", side, sx, sy, col, skin, W0); return None
    n = DRAWN[p]; hd = (el[0] + f[0] * (ln + PALM), el[1] + f[1] * (ln + PALM)); m_ = AIM_PAM.get((w.get("sid"), side))
    if at:
        hd = at; el = _elbow((sx, sy), hd, ln, ln + PALM, (sx + side * 14, sy + 90))
    elif m_:
        hd = (hd[0] + m_[0], hd[1] + m_[1]); el = _elbow((sx, sy), hd, ln, ln + PALM, el)
    fl = ((n < 0) != (side < 0)) if "flip" not in w else w["flip"]; a = ("pam_%s_%s" % (p, "L" if n < 0 else "R"), fl, sx, sy, el, hd, col, skin)
    lay_to(k, *a, rot=w.get("rot", 0.0)); return hd, a


AIM_PAM = {}
# (31 Dec, Tomas: "kodėl Don visą laiką rankos priklijuotos, turime aibę pozų") opt-in: (shot, side) -> what Don's arm does in this drawing:
# dict(whole=cell, turn=) the sheet's arm as painted, or dict(p=cell, a=(upper, fore) degrees from straight down) an in-between;
# under=fn(k, hand, forearm's angle): the thing in his fist, drawn before the arm. Set by da_gest15
ACT = {}


def lay_side(k, who, cell, side, sx, sy, col, skin, turn=0.0):
    """the painted arm whole, turned over for his other side"""
    n = DRAWN.get(cell, -1); c = k.c; c.save(); c.translate(sx, sy)
    if n != side:
        c.scale(-1, 1)
    c.rotate(turn); lay(k, who, cell, n, 0, 0, col, skin)
    e = _B["%s_%s_%s" % (who, cell, "L" if n < 0 else "R")]
    if e.get("bones"):
        q = [((b[0] - e["p"][0]) / e["s"], (b[1] - e["p"][1]) / e["s"]) for b in e["bones"][:2]]; _seen(k, (0, 0), *q)
    c.restore()
DRAWN = {"hang": -1, "flat": -1, "point": -1, "palm": -1, "wave": -1, "finger": -1, "press": 1, "mug": -1, "grip": 1}


def pose_of(who, side, a1, a2):
    """the cell for the arm the shot asks for; None: not cut yet (the sleeve stays, with no hand)"""
    import da_gem_hands as GH
    if who == "pam":
        sid = GH.SHOT[0]; w = PAM.get((sid, side))
        return w["p"] if w else "PSHEET" if (sid, side) == ("7.2", -1) else "rest" if abs(a1) <= HANG and abs(a1 + a2) <= HANG else JOBS_PAM.get((sid, side))
    if who != "don":
        return None
    sid = GH.SHOT[0]; i = now(sid)
    if (sid, side) in DON_AT:
        return "palm"
    if sid == "2.4":                                        # he holds her gift out by its handle (H12), then lets go
        return "GIVE" if side < 0 and MUG["give"] else "rest"
    if (sid, side) in JOBS and JOBS[(sid, side)] in ("MUG", "SHEET"):
        return JOBS[(sid, side)]
    if sid == "6.8" and side < 0:                           # his finger through the paper, twice
        return "press" if 20 <= i < 34 else "rest"
    if sid == "4.2" and side < 0 and i is not None and i < 30 and not (abs(a1) <= HANG and abs(a1 + a2) <= HANG):
        return "wave"                                       # he smooths his hair
    if abs(a1) <= HANG and abs(a1 + a2) <= HANG and (sid, "don", side) not in BUSY:
        return "rest"
    j = JOBS.get((sid, side))
    return "hang" if j == "palm" and abs(a1 + a2) <= HANG else j            # the forearm down: the hanging hand


def now(sid):
    import da_canon15 as C
    return C._LAST.get(sid, 0)


def _elbow(S_, H, l1, l2, near):
    dx, dy = H[0] - S_[0], H[1] - S_[1]; q = math.hypot(dx, dy) or 1; d = min(q, l1 + l2 - .5); a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0, l1 * l1 - a * a)); ux, uy = dx / q, dy / q
    P = [(S_[0] + ux * a - s_ * uy * h, S_[1] + uy * a + s_ * ux * h) for s_ in (1, -1)]
    return min(P, key=lambda p: math.hypot(p[0] - near[0], p[1] - near[1]))


def _out(S_, el, hd, side, l1, l2):
    """an elbow bent into his own body goes to the other side of the arm, away from it, where the hand hangs near him"""
    if side * (el[0] - S_[0]) < -5 and side * (hd[0] - S_[0]) < 0.62 * l1:
        q = _elbow(S_, hd, l1, l2, (S_[0] + side * 200, S_[1] + 60))
        if side * (q[0] - S_[0]) > side * (el[0] - S_[0]) and q[1] > S_[1] + 8:
            return q
    return el


def _keep(S_, el, hd, side, ln):
    """(29 Dec) an elbow a hair past the line (15b 6.4 0.73 s: -11, the limit -10): the whole arm turned at the shoulder by
    that hair, the hand with it. More than a hair is left as it is: the gate stops the build"""
    u = ln / 48.0; r = side * (el[0] - S_[0]) / u; lim = IN_BODY + 0.8
    if not (IN_BODY - 4 < r < lim) or el[1] <= S_[1]:
        return el, hd
    x, y = el[0] - S_[0], el[1] - S_[1]; a = math.asin(side * lim * u / math.hypot(x, y)) - math.atan2(x, y); ca, sa = math.cos(a), math.sin(a)
    t = lambda p: (S_[0] + (p[0] - S_[0]) * ca + (p[1] - S_[1]) * sa, S_[1] + (p[1] - S_[1]) * ca - (p[0] - S_[0]) * sa)
    return t(el), t(hd)


NO_TOP = ("palm", "hang", "wave")                           # a thing stands ON these: nothing goes over it


def top(c, x, y, who="don"):
    """the film has just drawn a thing in his hand: the painted hand goes over it (its fingers on the front)"""
    if not TOP:
        return
    c = c.c if hasattr(c, "c") else c; X = c.user_to_device(x, y); last = list({t[2][:2]: t for t in TOP if (len(t) > 3) == (who == "pam")}.values())   # (a shot may draw him twice: his last arm)
    if not last:
        return
    d, m, a = min(last, key=lambda t: math.hypot(t[0][0] - X[0], t[0][1] - X[1]))[:3]
    if any("_%s_" % n in a[0] for n in NO_TOP) or "rest" in a[0] or a[0] in ("MUG", "GIVE"):
        return

    from kit import Ctx
    k = Ctx(c, 0); c.save(); c.set_matrix(m); a[2](k, over=True) if a[0] in ("PSHEET", "PSTAR", "PMUG") else a[2](k) if a[0] == "SHEET" else lay_to(k, *a, only_hand=True); c.restore()


def install():
    """after da_gem_hands.install(): the rigs' arm drawer lays the canon's whole arm where there is one"""
    import acts_ob, kit
    import da_gem_hands as GH
    if "kit" in _O:
        return

    def wrap(fn):
        def arm(k, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
            who = GH.who(skin); side = -1 if sx < 0 else 1
            if who == "don" and GH.SHOT[0] == "7.4" and side > 0 and a1 > 62:
                a1, a2 = 48, 84                             # both palms up at once (on its way his hand was behind his head)
            CUR[0] = (who, side)
            try:
                return arm_(k, who, side, sx, sy, a1, a2, col, skin, seed, ln, w)
            finally:
                CUR[0] = None

        def arm_(k, who, side, sx, sy, a1, a2, col, skin, seed, ln, w):
            if who == "mom" and abs(a2) > 90:                # (29 Dec) Mom: E5, fists on her hips
                import da_canon_mom as CMm
                k.c.push_group()
                try:
                    out = fn(k, sx, sy, a1, a2, col, skin, seed, ln=ln, w=w)
                finally:
                    k.c.pop_group()
                CMm.hip(k, side, sx, sy, a1, a2, col, skin, ln); LAID.append((who, "hip", side)); return out
            if who == "father" and abs(abs(sx) - 40) < 4:   # (29 Dec) Father: D2 seated, D1 standing
                import da_canon_father as CF
                k.c.push_group()
                try:
                    out = fn(k, sx, sy, a1, a2, col, skin, seed, ln=ln, w=w)
                finally:
                    k.c.pop_group()
                LAID.append((who, CF.arm(k, side, sx, sy, a1, a2), side)); return out
            act = ACT.get((GH.SHOT[0], side)) if who == "don" and math.hypot(k.c.get_matrix().xx, k.c.get_matrix().yx) > .9 else None   # (not his portrait on the wall)
            p = pose_of(who, side, a1, a2) if not act else act.get("whole") or act["p"]
            if act and "a" in act:
                a1, a2 = act["a"][0], act["a"][1] - act["a"][0]
            if p is None:
                if who in ("don", "pam"):
                    BARE_NOW.append((GH.SHOT[0], side, round(a1), round(a2)))
                was = kit.HAND[0]
                if was is None and GH.BARE[0]:              # (kit.arm's own ball at the wrist: Mom's)
                    kit.HAND[0] = lambda *a, **kw: None
                try:
                    return fn(k, sx, sy, a1, a2, col, skin, seed, ln=ln, w=w)
                finally:
                    kit.HAND[0] = was
            k.c.push_group()                                # (the rig's own arm runs on for the logs, unseen)
            try:
                out = fn(k, sx, sy, a1, a2, col, skin, seed, ln=ln, w=w)
            finally:
                k.c.pop_group()
            if who == "pam":
                r_ = _pam(k, p, dict(PAM.get((GH.SHOT[0], side)) or {}, sid=GH.SHOT[0]), side, sx, sy, a1, a2, col, skin, ln, w)
                if r_ and k.c.get_target().get_width() > 100:   # (not the measuring passes on their small surfaces)
                    q = k.c.get_matrix(); TOP.append((q.transform_point(*r_[0]), q, r_[1], "pam"))
                LAID.append((who, p, side)); return out
            if p in ("GIVE", "MUG", "SHEET"):
                import da_canon_mug as M
                ins = MUG["inside"] or M.CHINA
                if p == "GIVE":
                    import da_set as ds
                    fn_ = lambda k_: M.whole(k_, "give", side < 0, sx, sy, col, skin, mug=ds.MUG, inside=M.COFFEE, gift=True)
                elif p == "MUG" and GH.SHOT[0] == "5.2" and __import__("da_frame15").ON[0]:     # (30 Dec) the small cup Pam gave him
                    import da_cup15 as C15_
                    fn_ = lambda k_, m_=dict(MUG): C15_.arm(k_, side > 0, sx, sy, col, skin, u=m_["u"], tip=min(0.0, m_["turn"] + 12) if m_["u"] else 0.0)
                elif p == "MUG":
                    fn_ = lambda k_, m_=dict(MUG): M.bent(k_, "mug", side > 0, sx, sy, col, skin, turn=m_["turn"], up=m_["up"], u=m_["u"], drop=m_.get("drop", 0.0), inside=ins)
                else:
                    d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a))); u, f = d(a1), d(a1 + a2); fl = f[0] > 0; q_ = -1 if fl else 1
                    E_ = (u[0] * ln * q_, u[1] * ln); W_ = (E_[0] + f[0] * (ln - 6) * q_, E_[1] + f[1] * (ln - 6))
                    e_ = (E_[0] * q_, E_[1]) if AS_HELD.get((GH.SHOT[0], side)) else _out((0, 0), (E_[0] * q_, E_[1]), (W_[0] * q_, W_[1]), side, ln, ln - 6); E_ = (e_[0] * q_, e_[1])
                    e_, w_ = _keep((0, 0), e_, (W_[0] * q_, W_[1]), side, ln); E_, W_ = (e_[0] * q_, e_[1]), (w_[0] * q_, w_[1])
                    fn_ = lambda k_, over=False: M.bent(k_, "sheet", fl, sx, sy, col, skin, W=W_, E=E_, over=over)
                fn_(k); q = k.c.get_matrix()
                if p == "SHEET":
                    TOP.append((q.transform_point(sx + W_[0] * q_, sy + W_[1]), q, (p, side, lambda k_: fn_(k_, over=True))))
                else:
                    TOP.append((q.transform_point(sx, sy), q, (p, side, fn_)))
            elif act and act.get("whole"):
                lay(k, who, p, side, sx, sy, col, skin, w, act.get("turn", 0.0)) if p == "rest" else lay_side(k, who, p, side, sx, sy, col, skin, act.get("turn", 0.0))
            elif p == "rest":
                lay(k, who, p, side, sx, sy, col, skin, w)
            else:
                d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a))); u, f = d(a1), d(a1 + a2)
                el = (sx + u[0] * ln, sy + u[1] * ln); hd = (el[0] + f[0] * (ln + PALM), el[1] + f[1] * (ln + PALM)); n = DRAWN[p]
                m_ = AIM.get((GH.SHOT[0], side)) if not act else None; t_ = DON_AT.get((GH.SHOT[0], side))
                if t_:                                      # the shot says where the hand is (under a saucer)
                    hd = k.c.device_to_user(*t_); el = _elbow((sx, sy), hd, ln, ln + PALM, (sx - side * 30, sy + 90)); m_ = None
                if m_:                                      # the elbow found again for the moved hand, bent the same way
                    hd = (hd[0] + m_[0], hd[1] + m_[1]); el = _elbow((sx, sy), hd, ln, ln + PALM, el if p != "grip" else (sx + side * 60, sy + 40))   # (on the armrest: the elbow out, never in)
                if p not in ("finger", "wave") and not act:
                    el = _out((sx, sy), el, hd, side, ln, ln + PALM)
                el, hd = _keep((sx, sy), el, hd, side, ln)
                nm = "%s_%s_%s" % (who, "rest" if p == "hang" else p, "L" if n < 0 else "R"); fl = n != side
                if act and act.get("under"):
                    act["under"](k, hd, math.atan2(hd[1] - el[1], hd[0] - el[0]))
                lay_to(k, nm, fl, sx, sy, el, hd, col, skin); q = k.c.get_matrix()
                TOP.append((q.transform_point(*hd), q, (nm, fl, sx, sy, el, hd, col, skin))); 
            LAID.append((who, p, side)); return out
        return arm
    import don_ps as dp
    if "don" not in _O:
        d0 = _O["don"] = dp.don

        def don(k, *a, **kw):                               # a hand at his own head: the arm goes over the head, not behind it
            n = len(TOP); r = d0(k, *a, **kw)
            if GH.SHOT[0] == "4.2":
                for d_, m_, a_ in [t[:3] for t in TOP[n:] if "wave" in t[2][0] or "finger" in t[2][0]]:
                    k.c.save(); k.c.set_matrix(m_); lay_to(k, *a_); k.c.restore()
            if True:                                        # the arm with the mug over everything of his: his other arm, his face at the sip
                for d_, m_, a_ in [t[:3] for t in TOP[n:] if t[2][0] in ("MUG", "GIVE")]:
                    k.c.save(); k.c.set_matrix(m_); a_[2](k); k.c.restore()
            return r
        dp.don = don
    import client_ob                                        # (28 Dec) the Client's own hands, in his rig's canon slot: his row is
    import hands_ps as hp                                   # "client", painted by chand (no oil creases of the rig's under them)
    p0 = GH._O["paint"]; p0 = getattr(p0, "under", p0)

    def paint(k, g_, x, y, w, skin, d=(1.0, 0.0), arm=1, *a, **kw):
        return chand(k, x, y, w, skin, 0, d, arm) if g_ == "client" else p0(k, g_, x, y, w, skin, d, arm, *a, **kw)
    paint.under = p0; GH._O["paint"] = hp.draw = paint; client_ob.CANON_HANDS[0] = ("client", "client")
    _O["kit"], _O["ac"] = kit.arm, acts_ob.arm
    kit.arm = wrap(kit.arm); acts_ob.arm = wrap(acts_ob.arm)


if __name__ == "__main__":
    build(sys.argv[1])
