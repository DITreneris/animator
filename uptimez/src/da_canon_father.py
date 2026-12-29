"""The Double Agent, 29 Dec: Father's hands, the canon's own (uptimez, father_gemini/library_v1). Cut whole, ring included.
  fold   D2   seated at the desk: both hands folded, the two arms as painted
  hangL, hangR   D1   his arms at his sides (the walk past the lens)
  tag    A1   a card held by its edge (REVIEW TOMORROW)
  leave  B6   the open hand, level, going back
  body   A8   a thing held round its body, four fingers on its front (the mug)
  empty  B3   the open palm, empty
  python3 da_canon_father.py <uptimez/the-blueprint/rough_work/pic_hands>   rebuilds the cuts"""
import math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "the-double-agent", "canon_arms"); U = 8
F = "father_gemini/library_v1/father_library_"


def _z(ox, oy, s, *p):
    return [(ox + x / s, oy + y / s) for x, y in p]


_a = lambda *p: _z(380, 100, 4.93333, *p); _b = lambda *p: _z(60, 100, 3.89474, *p); _c = lambda *p: _z(80, 150, 4.27273, *p)
_d = lambda *p: _z(470, 540, 5.94937, *p); _e = lambda *p: _z(1010, 470, 3.88430, *p); _f = lambda *p: _z(740, 120, 3.81443, *p)
# s: sheet pixels to a unit; P: the point put on the frame; hands alone: w0 the cut wrist, ang the forearm's way, wide its sleeve
CELLS = {
    "fold": dict(sheet=F + "D_basic.png", s=1.16, P=_a((443, 138))[0], poly=_a(
        (165, 103), (148, 125), (110, 235), (75, 330), (59, 395), (61, 432), (85, 472), (150, 517), (285, 607), (328, 632), (340, 668), (372, 714), (410, 735), (445, 741), (500, 728), (545, 702), (574, 660), (585, 612),
        (610, 604), (740, 520), (800, 476), (825, 432), (826, 395), (808, 330), (772, 230), (747, 130), (730, 100), (700, 84), (660, 86), (630, 110), (616, 150), (622, 190), (652, 282), (681, 372), (600, 434), (515, 497),
        (470, 507), (400, 505), (358, 497), (290, 447), (206, 372), (212, 330), (253, 220), (271, 165), (271, 130), (252, 100), (225, 84), (190, 86))),
    "hangL": dict(sheet=F + "D_basic.png", s=1.0, P=(157, 302), poly=_b((142, 108), (160, 77), (195, 63), (229, 77), (244, 115), (241, 160), (171, 510), (171, 545), (185, 600), (178, 660), (174, 705), (152, 724), (100, 714),
                  (60, 690), (44, 640), (48, 600), (79, 545), (77, 508), (110, 310))),
    "hangR": dict(sheet=F + "D_basic.png", s=1.0, P=(157, 302), poly=_b((613, 108), (595, 77), (560, 63), (527, 77), (511, 115), (514, 160), (586, 510), (586, 545), (568, 600), (570, 650), (578, 680), (580, 710), (610, 724),
                  (660, 714), (697, 690), (712, 640), (707, 600), (677, 545), (680, 508), (645, 310))),
    "down": dict(sheet=F + "D_basic.png", s=1.17, P=(735, 442.5), poly=_z(685, 420, 8, (400, 72), (345, 84), (300, 125), (215, 280), (128, 450), (121, 500), (123, 840), (128, 885), (92, 950), (73, 1040), (78, 1110), (105, 1160),
                 (140, 1165), (165, 1190), (205, 1195), (240, 1212), (266, 1205), (266, 1290), (285, 1330), (320, 1350), (358, 1332), (376, 1290), (381, 1140), (410, 1105), (429, 1030), (415, 965), (367, 885), (370, 800),
                 (367, 500), (425, 390), (505, 230), (515, 170), (490, 110), (450, 80))),
    "tag": dict(sheet=F + "A_business.png", s=1.0, P=_c((497, 345))[0], w0=_c((772, 330))[0], ang=192.0, wide=48.0, poly=_c((453, 290), (462, 262), (500, 225), (550, 180), (590, 152), (630, 143), (670, 150), (730, 190),
                (770, 225), (795, 290), (806, 350), (806, 420), (795, 470), (775, 505), (740, 530), (690, 548), (640, 562), (590, 566), (560, 548), (547, 515), (520, 505), (506, 480), (504, 447), (484, 430), (474, 395),
                (480, 360), (490, 342), (465, 325))),
    "leave": dict(sheet=F + "B_gestures.png", s=1.0, P=_d((105, 275))[0], w0=_d((690, 260))[0], ang=180.0, wide=40.0, poly=_d((98, 270), (108, 240), (150, 220), (200, 210), (240, 175), (310, 135), (390, 112), (460, 107), (540, 120), (610, 150), (670, 190),
                  (712, 240), (728, 300), (722, 350), (700, 378), (670, 384), (640, 368), (600, 382), (560, 382), (515, 365), (495, 350), (450, 356), (400, 348), (370, 330), (330, 335), (270, 335), (235, 325), (200, 328),
                  (150, 328), (115, 312))),
    "body": dict(sheet=F + "A_business.png", s=1.0, P=_e((465, 400))[0], w0=_e((575, 420))[0], ang=180.0, wide=50.0, poly=_e((456, 226), (490, 230), (530, 260), (562, 300), (585, 340), (607, 380), (606, 430), (592, 480), (568, 525), (545, 528),
                 (520, 520), (480, 534), (420, 542), (360, 537), (300, 522), (275, 492), (271, 478), (243, 460), (234, 420), (243, 398), (230, 370), (234, 343), (266, 328), (268, 300), (288, 277), (340, 270), (456, 280))),
    "empty": dict(sheet=F + "B_gestures.png", s=1.0, P=_f((110, 420))[0], w0=_f((420, 520))[0], ang=205.0, wide=46.0, poly=_f((205, 291), (237, 296), (254, 328), (262, 378), (315, 376), (392, 336), (398, 298), (428, 258), (470, 236), (512, 234),
                  (543, 258), (552, 290), (532, 328), (494, 372), (492, 432), (474, 492), (438, 544), (402, 594), (350, 619), (290, 634), (200, 632), (138, 604), (92, 562), (64, 510), (62, 450), (72, 416), (102, 406),
                  (109, 378), (128, 354), (158, 346), (161, 318), (178, 297))),
}
CELLS.update({n + "_w": dict(CELLS[n]) for n in ("hangL", "hangR")})


def walk(k, x, y, sw=0.0, z=2.77):
    """past the lens: the lower ends of D1's arms beside his jacket; (x, y) its hem's middle; sw: the arms' swing"""
    for nm, s_ in (("hangL_w", 1), ("hangR_w", -1)):
        put(k, nm, x, y, z, rot=sw * s_)


# the ring as painted (to take off), lines to draw on, its new middle, the finger's way, half across, half along (sheet px)
# One ring, one finger (29 Dec, Tomas: "tas pats žiedas ant skirtingų pirštų?"): his LEFT hand's RING finger, in every cell
RING = {"fold": ([(489.3, 222.6), (495.5, 229.6), (498, 235), (489, 243.5), (484.6, 242.6), (477.8, 233)], [[(467, 235), (471, 231.6)], [(473, 242), (477, 238.7)]], (469.0, 239.2), (-.75, .66), 3.5, 2.6),
        "hangR": ([(226.6, 254.5), (237.5, 254.5), (241.5, 270.2), (226.6, 270.2)], [[(229.2, 271.5), (229.6, 259)], [(235.6, 273), (235.9, 260)]], (238.5, 266.0), (-.1, 1.0), 3.0, 2.9),
        "tag": (_c((640, 372), (715, 305), (735, 312), (785, 402), (775, 420), (700, 472), (672, 455)), [_c((630, 378), (722, 325)), _c((640, 478), (712, 453))], _c((672, 407))[0], (-.9, .42), 10.6, 8.6),
        "body": (_e((336, 412), (434, 412), (434, 500), (336, 500)), [_e((335, 422), (440, 446)), _e((340, 490), (420, 506))], _e((374, 461))[0], (-.97, -.2), 8.8, 8.0),
        "leave": (_d((418, 238), (485, 172), (565, 188), (592, 245), (520, 298), (476, 268)), [_d((470, 184), (396, 256)), _d((580, 240), (530, 290)), _d((700, 275), (655, 324))], _d((612, 292))[0], (-.7, .7), 8.6, 6.4),
        "empty": (_f((214, 556), (285, 508), (346, 556), (332, 594), (282, 622), (250, 612)), [], _f((86, 478))[0], (.06, 1.0), 6.2, 5.0)}
RING["hangR_w"] = RING["hangR"]


def build(lib):
    """b cloth, g skin, r (free), a; the ring apart in its own colours"""
    import cv2, json
    o = {}
    for n, e in CELLS.items():
        im = cv2.imread(os.path.join(lib, e["sheet"])); P = np.array(e["poly"]); x0, y0 = np.floor(P.min(0)).astype(int) - 4; x1, y1 = np.ceil(P.max(0)).astype(int) + 4
        u = cv2.GaussianBlur(cv2.resize(im[y0:y1, x0:x1], None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC), (0, 0), U * .30).astype(int); B, G, R = u[..., 0], u[..., 1], u[..., 2]
        m = np.zeros(R.shape, np.uint8); cv2.fillPoly(m, [np.round((P + .5 - (x0, y0)) * U).astype(np.int32)], 255, cv2.LINE_AA); a = np.clip((cv2.GaussianBlur(m, (0, 0), 9) / 255. - .5) * 4 + .5, 0, 1)
        skin = (R > 185) & (G > 130) & (R - B > 30) & (R - B < 118); near = cv2.dilate((skin & (a > .5)).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        gold = (R > 125) & (G > 80) & (R - B > (62 if e["s"] > 1 or n.startswith("hang") else 85)) & ~(skin & (R - B < 100))
        red = (R > 95) & (R - G > 78) & (n in ("tag", "leave", "body", "empty"))
        if n in RING:
            pass
        elif red.any():
            red &= a > .5; gold &= cv2.dilate(red.astype(np.uint8), np.ones((8 * U, 8 * U), np.uint8)) > 0
        cloth = (R - G > 45) & (R > 72) & ~skin & ~gold & ~red if n in ("fold", "down", "hangL", "hangR", "hangL_w", "hangR_w") else np.zeros(R.shape, bool)
        ys = np.mgrid[:R.shape[0], :R.shape[1]][0] / U + y0
        if n in RING:                                       # (29 Dec, Tomas: "žiedas yra ant plaštakos": the sheet's sits on the
            old, lines, ctr, d, ac, al = RING[n]            # back of the hand): taken off, skin there, and put on his ring finger
            f_ = lambda q: cv2.fillPoly(np.zeros(R.shape, np.uint8), [np.round((np.array(q) + .5 - (x0, y0)) * U).astype(np.int32)], 1) > 0
            gone = f_(old); skin |= gone; cloth &= ~gone; gold[:] = False; red = np.zeros(R.shape, bool)
            for ln_ in lines:                               # the finger's line, which began under it
                w_ = np.zeros(R.shape, np.uint8); cv2.polylines(w_, [np.round((np.array(ln_) + .5 - (x0, y0)) * U).astype(np.int32)], False, 1, int((1.5 if n in ("fold", "hangR", "hangR_w") else 2.7) * U)); skin &= w_ == 0
            d = np.array(d) / np.hypot(*d); m_ = np.array([-d[1], d[0]]); q_ = lambda g: f_([np.array(ctr) + m_ * i * (ac + g) + d * j * (al + g) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
            t = 1.0 if n in ("fold", "hangR", "hangR_w") else 2.0; skin &= ~q_(1.2 * t); gold = q_(0); red = q_(-1.4 * t); gold &= ~q_(-1.0 * t)
        if n.startswith("hang"):
            cloth &= ys < 236
        ring = (a > .02) & (cv2.erode((a > .5).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=int((2.0 if e["s"] > 1 else 2.6) * U)) == 0)   # its outline closed
        if n.endswith("_w"):                                # (laid big, past the lens: the ink thinned to the shot's line)
            t_ = lambda q: cv2.dilate(q.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))) > 0
            cl_, sk_, gd_, rd_ = t_(cloth & ~ring), t_(skin & ~ring), t_(gold & ~ring), t_(red & ~ring); sk_ &= ~cl_; gd_ &= ~sk_; rd_ &= ~gd_ & ~sk_
            cloth, skin, gold, red = cl_, sk_, gd_, rd_; ring = np.zeros_like(ring)
            a = cv2.GaussianBlur((cv2.erode((a > .5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))).astype(np.float32), (0, 0), 1.6)
        soft = lambda q: (cv2.GaussianBlur(q.astype(np.float32), (0, 0), 1.6) * 255).round().astype(np.uint8)
        cv2.imwrite(os.path.join(OUT, "father_%s.png" % n), np.dstack([soft(cloth & ~ring), soft(skin & ~ring), soft(gold & ~ring), (a * 255).astype(np.uint8)])); cv2.imwrite(os.path.join(OUT, "father_%s_red.png" % n), soft(red & ~ring))
        o[n] = (int(x0), int(y0))
    json.dump(o, open(os.path.join(OUT, "father_bank.json"), "w"))


_S, _O = {}, {}


def surf(n, col, skin):
    import cairo, cv2, json, kit
    if not _O:
        _O.update(json.load(open(os.path.join(OUT, "father_bank.json"))))
    key = (n, tuple(col[:3]), tuple(skin[:3]))
    if key not in _S:
        f = os.path.join(OUT, "father_%s.png" % n); m = cv2.imread(f, -1).astype(np.float32) / 255; r = cv2.imread(f[:-4] + "_red.png", 0).astype(np.float32)[..., None] / 255; a = m[..., 3:]
        rgb = np.array(kit.INK) * (1 - np.clip(m[..., :3].sum(2, keepdims=True) + r, 0, 1)) + np.array(col[:3]) * m[..., :1] + np.array(skin[:3]) * m[..., 1:2] + np.array((.93, .74, .22)) * m[..., 2:3] + np.array((.62, .05, .12)) * r
        px = (np.dstack([rgb[..., ::-1] * a, a]).clip(0, 1) * 255).astype(np.uint8).copy(order="C"); _S[key] = (px, cairo.ImageSurface.create_for_data(px, cairo.FORMAT_ARGB32, px.shape[1], px.shape[0]))
    return _S[key][1]


def put(k, n, x, y, z=None, rot=0.0, col=None, skin=None, at="P", turn_at=None):
    """the cell with its point P (or its wrist, at="w0") on (x, y); z: frame units to a sheet pixel (None: the rig's)"""
    import cairo, dh_cast as dc
    e = CELLS[n]; c = k.c; z = z or 1 / e["s"]; s = surf(n, col or dc.VELVET, skin or dc.SKIN_F); p = e[at]; o = _O[n]
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(z / U, z / U); c.set_source_surface(s, (o[0] - p[0]) * U, (o[1] - p[1]) * U); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


PIVOT = {"hangL": (110.1, 128.8), "hangR": (203.8, 128.8)}   # D1's shoulders


def arm(k, side, sx, sy, a1, a2):
    """his rig's arm, painted: seated, both hands folded (D2 whole, laid once); else hanging (D1)"""
    import da_gem_hands as GH, da_layouts as L
    if abs(a2) > 5 or GH.SHOT[0] == "2.2":
        r = L.PHOTO22["reach"] if GH.SHOT[0] == "2.2" and L.PHOTO22_MODE[0] == "finger" else 0.0
        if r > 0.25 and side < 0:                           # D7: one finger on the photo's top edge, tipping it over
            put(k, "down", sx, sy, rot=14 * (1 - r)); return "down"
        if r <= 0.25:
            if side > 0:
                put(k, "fold", 0, sy)
            return "fold"
    n = "hangL" if side < 0 else "hangR"; e = CELLS[n]; keep = e["P"]; e["P"] = PIVOT[n]
    try:
        put(k, n, sx, sy, 1 / 1.17)
    finally:
        e["P"] = keep
    return "hang"


def reach(k, n, x, y, z, rot=0.0, far=(600, 0), col=None):
    """an insert: the hand at (x, y) by its point P, its sleeve running out of the frame towards `far` (from the wrist)"""
    import da_canon_arms as CA, dh_cast as dc
    e = CELLS[n]; a = math.radians(rot); dx, dy = (e["w0"][0] - e["P"][0]) * z, (e["w0"][1] - e["P"][1]) * z
    wx, wy = x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a); c = k.c; q = e["wide"] * z * 1.12 / CA.EL
    c.save(); c.translate(wx, wy); c.scale(q, q); E = (far[0] / q, far[1] / q); CA.sleeve(k, (E[0] * 1.5, E[1] * 1.5), E, (0, 0), e["wide"] * z / q, col or dc.VELVET, crease=False); c.restore()
    put(k, n, x, y, z, rot, col)


if __name__ == "__main__":
    import sys
    build(sys.argv[1])
    import cairo
    sys.path.insert(0, HERE); import kit
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1800, 1100); c = cairo.Context(s); c.set_source_rgb(.8, .85, .8); c.paint(); k = kit.Ctx(c, 0)
    for i, (n, z) in enumerate((("fold", 3.4), ("hangL", 2.4), ("hangR", 2.4))):
        put(k, n, (330, 1000, 1200)[i], (120, 560, 560)[i], z)
    for i, (n, r) in enumerate((("tag", 0), ("leave", 0), ("body", 0), ("empty", 0))):
        reach(k, n, 60 + 450 * i, 850, 2.4, r, (420, 60))
    s.write_to_png("/tmp/aud/fc.png")
