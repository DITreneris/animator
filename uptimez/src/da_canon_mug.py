"""The Double Agent, 28 Dec (Tomas: "ar neturime rankų, kurios laiko puodelį"): Don's mug and sheet holds, the canon's own.

A held mug is the library's cell WHOLE: arm, fingers, handle and mug in one cut, never a hand from another job (the first
round put D15, the door bar's fist, on every handle). The shot is posed to the cell.
  mug    Don D14: a mug by its handle, at his chest
  give   Pam and Don H12: the mug held out by its handle, to the other one
  sheet  Pam and Don H2: a sheet by its side edge, four fingers on its front
H's Don is painted broader than D's: s brings his sleeve and hand to D's size. Outlines traced on the sheets by hand."""
import math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "the-double-agent", "canon_arms"); U = 8
D = "don_gemini/library_v1/don_library_D_basic.png"; H = "pairs_gemini/library_v2/pam_don_library_H_handover.png"


def _z(ox, oy, zx, pts, zy=0):
    return [(ox + (x - zx) / 9.0, oy + (y - zy) / 9.0) for x, y in pts]


_d = lambda *p: _z(376, 1056, 0, p); _h = lambda *p: _z(884, 616, 1180, p); _s = lambda *p: _z(390, 110, 0, p, 815)
_HAND14 = _d((405, 462), (430, 438), (470, 370), (530, 312), (590, 284), (650, 276), (700, 284), (762, 289))
_MUG14 = _d((764, 262), (775, 243), (800, 232), (860, 220), (945, 215), (1035, 221), (1095, 236), (1122, 256), (1130, 285), (1126, 400), (1128, 690), (1114, 716), (1060, 738), (945, 749),
            (840, 741), (785, 722), (763, 703))
_UNDER14 = _d((700, 713), (668, 708), (648, 692), (580, 695), (520, 682), (488, 660), (470, 660), (440, 682))
CELLS = {
    "mug": dict(sheet=D, s=1.17, S=(406, 1071), whole=_d((300, 60), (330, 30), (370, 12), (420, 7), (470, 20), (510, 48), (531, 90), (531, 130), (518, 175), (470, 295), (410, 455)) + _HAND14 + _MUG14 + _UNDER14
                + _d((390, 702), (300, 742), (240, 765), (180, 778), (125, 770), (75, 738), (45, 690), (40, 640), (55, 580), (100, 480), (200, 270)),
                unit=_d((355, 473)) + _HAND14 + _MUG14 + _UNDER14 + _d((400, 699)), mug=_d((615, 380), (640, 330), (690, 300), (764, 285)) + _MUG14 + _d((700, 713), (690, 670), (735, 640), (735, 400), (700, 385)),
                inside=(481.2, 1087.9, 15.6, 2.1), body=(462.5, 500.0, 1086, 1137.5), holes=[], w0=_d((377, 586))[0], ang=-19.0, wide=25.6, cuff=2.5, taper=1.0, sd=(421, 1068), E=(390.4, 1132.7)),
    "give": dict(sheet=H, s=.88, S=(999, 632), whole=_h((1250, 365), (1260, 337), (1300, 319), (1395, 308), (1490, 316), (1538, 336), (1550, 365), (1552, 390), (1590, 385), (1630, 400), (1650, 412),
                 (1700, 408), (1745, 430), (1790, 470), (1815, 490), (1900, 498), (2000, 516), (2094, 536), (2108, 500), (2128, 330), (2136, 130), (2155, 92), (2200, 78), (2250, 92), (2295, 140), (2312, 210),
                 (2312, 300), (2292, 480), (2268, 600), (2240, 668), (2200, 704), (2150, 721), (2080, 717), (1960, 699), (1800, 657), (1780, 641), (1700, 648), (1630, 637), (1610, 642), (1585, 656), (1552, 656),
                 (1545, 682), (1500, 706), (1395, 720), (1290, 708), (1252, 682), (1246, 600)), unit=None,
                 mug=_h((1250, 365), (1260, 337), (1300, 319), (1395, 308), (1490, 316), (1538, 336), (1550, 365), (1552, 388), (1590, 385), (1630, 400), (1670, 445), (1600, 450), (1585, 580), (1615, 610), (1625, 640),
                        (1585, 656), (1552, 656), (1545, 682), (1500, 706), (1395, 720), (1290, 708), (1252, 682), (1246, 600)),
                 inside=(908.4, 656.4, 13.0, 2.6), body=(892.5, 924.0, 655.5, 694), holes=[_h((1557, 446), (1582, 452), (1577, 520), (1580, 560), (1590, 588), (1557, 598))]),
    "sheet": dict(sheet=H, s=.95, S=(486, 121), whole=None, unit=_s((62, 1310), (85, 1250), (110, 1226), (160, 1211), (240, 1211), (300, 1235), (350, 1278), (368, 1276), (440, 1277), (440, 1452), (350, 1433), (330, 1426),
                  (270, 1440), (220, 1417), (150, 1422), (110, 1402), (80, 1370), (80, 1340)), mug=None, inside=None, body=None, holes=[], w0=_s((440, 1364))[0], ang=187.4, wide=20.4, cuff=7.0, taper=.98, sd=(486, 124), E=(480, 172)),
}

P_ = "pam_gemini/library_v1/pam_library_D_basic.png"
_p = lambda *p: [(376 + x / 8, 1064 + y / 8) for x, y in p]; _q = lambda *p: [(262 + x / 9, 104 + y / 9) for x, y in p]
_PH = _p((405, 550), (415, 520), (440, 470), (470, 425), (510, 398), (560, 393)); _PT = _p((470, 712), (440, 705), (400, 727), (340, 757))
_PM = _p((728, 365), (740, 350), (790, 336), (890, 331), (985, 337), (1035, 352), (1050, 375), (1048, 500), (1046, 700), (1020, 728), (950, 743), (890, 749), (810, 741), (745, 721), (725, 700))
CELLS.update({
    "pmug": dict(who="pam", sheet=P_, s=1.13, S=(419.5, 1093), whole=_p((285, 135), (300, 115), (340, 102), (385, 102), (425, 125), (455, 165), (463, 220), (440, 270), (385, 400), (374, 440), (366, 490), (372, 550)) + _PH
                 + _p((610, 393), (640, 383), (725, 383)) + _PM + _p((722, 689), (650, 691), (625, 702), (600, 705), (530, 708)) + _PT + _p((260, 790), (200, 812), (150, 820), (90, 808), (50, 770), (38, 715), (50, 650), (100, 530), (180, 330), (240, 190)),
                 unit=_p((262, 586), (310, 573)) + _PH + _p((610, 393), (640, 383), (725, 383)) + _PM + _p((722, 689), (650, 691), (625, 702), (600, 705), (530, 708)) + _PT + _p((262, 790)),
                 bare=_p((262, 586), (310, 573)) + _PH + _p((620, 398), (655, 420), (668, 455), (662, 480), (684, 510), (686, 545), (664, 575), (664, 605), (645, 625), (644, 655), (625, 690), (600, 705), (530, 708)) + _PT + _p((262, 790)),
                 mug=_p((640, 385), (725, 380)) + _PM + _p((722, 692), (650, 692), (638, 655), (655, 632), (690, 628), (694, 450), (668, 436), (640, 408)), inside=(486.9, 1110.8, 16.2, 2.7), body=(467.8, 505.6, 1107, 1156.8),
                 holes=[_p((694, 458), (723, 455), (723, 626), (684, 626), (690, 560), (694, 500))], w0=_p((280, 682))[0], ang=-19.0, wide=24.4, cuff=2.5, taper=1.0, sd=(420.5, 1090), E=(392, 1151), handle=_p((690, 540))[0]),
    "psheet": dict(who="pam", sheet=H, s=.9, S=(281, 125), whole=None, unit=_q((570, 516), (650, 508), (690, 478), (740, 455), (800, 448), (880, 458), (935, 485), (949, 545), (935, 600), (912, 630), (890, 655), (800, 662), (740, 668), (680, 665), (570, 697)),
                   mug=None, inside=None, body=None, holes=[], w0=_q((580, 605))[0], ang=-8.0, wide=20.2, cuff=6.5, taper=.97, sd=(281, 125), E=(290, 175)),
    "pstar": dict(who="pam", sheet="pam_gemini/library_v1/in_shot/S63_bare_cut.png", s=11.0, S=(1080, 980), whole=None, unit="alpha", mug=None, inside=None, body=None, holes=[], w0=(1040, 990), ang=180.0, wide=262.0, cuff=4.0, taper=1.0, sd=(1080, 980),
                  E=(1500, 980), tip=(476, 984)),
})

C_ = "client_gemini/library_v1/client_library_D_basic.png"   # the Client: bare arms here, so his cells are cut at the wrist
_c = lambda **k: dict(dict(who="client", sheet=C_, s=1.0, whole=None, mug=None, inside=None, body=None, holes=[], cuff=2.0, taper=1.0), **k)
CELLS.update({
    "cflat": _c(S=(1019, 1204), sd=(1019, 1204), E=(1019, 1150), w0=(1019, 1204), ang=90.0, wide=33.0,          # D16, a hand flat on the desk
                unit=[(1003, 1208), (1010, 1203), (1020, 1200.5), (1030, 1201.5), (1037, 1204.5), (1043, 1211), (1049, 1216.5), (1057, 1220), (1060.5, 1226), (1058, 1232), (1051, 1235.8), (1044.8, 1235.5), (1043, 1240.5),
                      (1037, 1244), (1031, 1243.5), (1027, 1240.8), (1024, 1244), (1017, 1245.8), (1011, 1244), (1008, 1240.2), (1004, 1242), (997, 1242), (992, 1239), (991.3, 1233), (995.5, 1222), (998.5, 1214)]),
    "cdown": _c(S=(870, 557), sd=(870, 557), E=(870, 500), w0=(870, 557), ang=90.0, wide=33.0, tip=(864, 611),      # D7, he points down
                unit=[(855.5, 561), (862, 556.5), (871, 553.5), (880, 554), (886, 557), (890, 563), (892.3, 571), (891, 580), (889, 587), (885.5, 590.5), (881, 592.3), (876.5, 594), (872.7, 594), (872.3, 606), (869, 611.5),
                      (864, 614), (859, 611.5), (856.3, 605), (856, 589.5), (852, 582), (850.8, 571)]),
    "cpalm": _c(S=(1184, 556), sd=(1184, 556), E=(1130, 556), w0=(1185, 556.5), ang=3.0, wide=31.0,             # D8, the open palm
                unit=[(1184, 541.5), (1188, 541.5), (1192, 544.5), (1196, 540), (1202, 537.3), (1210, 535.3), (1217, 531.3), (1223, 529.3), (1229, 531.8), (1232.3, 538), (1230, 544), (1226, 547.7), (1221, 549), (1230, 551), (1242, 553.8), (1249, 557.8),
                      (1252, 564), (1249, 569.5), (1244, 574), (1238, 577), (1230, 577.8), (1224, 579), (1216, 578.7), (1200, 577), (1192, 575), (1184, 571.5)]),
    "cmug": _c(S=(412, 1176), sd=(412, 1176), E=(360, 1176), w0=(413, 1176.5), ang=0.0, wide=28.5,                # D14, a mug by its handle
               unit=[(412, 1162), (416, 1163), (418.5, 1158.5), (423, 1153.5), (430, 1149), (437, 1145.3), (444, 1143.3), (449, 1144.3), (452.5, 1147.5), (454.5, 1145.5), (458, 1144.3), (488, 1144.3), (492, 1146.5), (492, 1187.5), (488.5, 1190.3), (457, 1190.3),
                     (454, 1187.5), (450.5, 1187.5), (447, 1190.3), (441, 1190.3), (436, 1191.8), (430, 1192.3), (422, 1190.3), (412, 1190.8)],
               mug=[(445, 1145), (492, 1144), (492, 1190), (449, 1190), (452, 1180), (452.5, 1160), (446, 1152)], body=(457, 490.5, 1146, 1189)),
})


def _star(lib, n, e):
    """S63, her hand that presses the star: a close-up's thin lines brought to the film's line"""
    import cv2
    im = cv2.imread(os.path.join(lib, e["sheet"]), -1); im = im[790:1140, 455:1080]; x0, y0 = 455, 790; f_ = 5.0 / 11
    a = im[..., 3] > 90; a = cv2.morphologyEx(a.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); im = im.astype(int); B, G, R = im[..., 0], im[..., 1], im[..., 2]
    ns, lab, st, _ = cv2.connectedComponentsWithStats(a); a = (lab == 1 + int(np.argmax(st[1:, 4])))
    inv, li, s2, _ = cv2.connectedComponentsWithStats((~a).astype(np.uint8), connectivity=4)
    for i in range(1, inv):
        if s2[i, 4] < 1500: a |= li == i
    ink = ((R + G + B) / 3 < 95) | ((R + G + B) / 3 < 130) & (abs(B - R) < 45); cloth = (B - G > 30) & (B > R - 10) & ~ink
    ink = cv2.dilate((ink & a).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
    ink &= ~(np.mgrid[:a.shape[0], :a.shape[1]][1] < 60) | (cv2.erode(a.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))) == 0)   # (no nail line)
    a = cv2.dilate(a.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))) > 0
    edge = a & (cv2.erode(a.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (43, 43)), borderValue=1) == 0); ys, xs = np.mgrid[:a.shape[0], :a.shape[1]]
    ink |= edge; cl = (xs > 515) & ~ink; ink &= ~((xs > 528) & (abs(ys - 188) < 95)); cl = (xs > 515) & ~ink
    soft = lambda m: cv2.GaussianBlur((m * 255).astype(np.uint8), (0, 0), 1.8)
    f = os.path.join(OUT, "%s_unit.png" % n); cv2.imwrite(f, np.dstack([soft(cl), soft(~ink & ~cl & a), np.zeros(a.shape, np.uint8), soft(a)])); cv2.imwrite(f[:-4] + "_in.png", np.zeros(a.shape, np.uint8)); e["o"] = (x0, y0); e["u"] = 1


def build(lib):
    """cloth, skin, mug + alpha at 8 px a sheet pixel; the mug's inside apart"""
    import cv2
    tiles = []
    for n, e in CELLS.items():
        if e["unit"] == "alpha":
            _star(lib, n, e); continue
        im = cv2.imread(os.path.join(lib, e["sheet"])); P = np.array(e["whole"] or e["unit"]); x0, y0 = np.floor(P.min(0)).astype(int) - 6; x1, y1 = np.ceil(P.max(0)).astype(int) + 6
        u = cv2.GaussianBlur(cv2.resize(im[y0:y1, x0:x1], None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC), (0, 0), U * .30).astype(int); B, G, R = u[..., 0], u[..., 1], u[..., 2]

        def poly(p):
            m = np.zeros(R.shape, np.uint8); cv2.fillPoly(m, [np.round((np.array(p) + .5 - (x0, y0)) * U).astype(np.int32)], 255, cv2.LINE_AA); return np.clip((cv2.GaussianBlur(m, (0, 0), 9) / 255. - .5) * 7 + .5, 0, 1)   # (its corners rounded)
        light = (R + G + B) / 3 > 148; skin = light & (R - B > 34); white = light & ~skin
        cloth = white
        if e.get("who") == "pam":
            cloth = (B - G > 40) & (B > 88); skin = (R - B > 30) & (R > 165) & ~cloth; white = light & ~skin & ~cloth
        if e.get("who") == "client":
            cloth = np.zeros(R.shape, bool); skin = (R - B > 40) & (R > 150); white = light & ~skin
        mg = poly(e["mug"]) > .5 if e["mug"] else np.zeros(R.shape, bool); ins = np.zeros(R.shape, bool); mg0 = mg
        if e["inside"]:
            cx, cy, rx, ry = e["inside"]; ys, xs = np.mgrid[:R.shape[0], :R.shape[1]]; q = ((xs / U + x0 - .5 - cx) / rx) ** 2 + ((ys / U + y0 - .5 - cy) / ry) ** 2; ins = q < 1
        soft = lambda m: (cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6) * 255).round().astype(np.uint8)
        hole = np.ones(R.shape)
        for h in e["holes"]:
            hole *= 1 - poly(h)
        for kind in ("whole", "unit", "bare"):
            if e.get(kind):
                a = poly(e[kind]) * (hole if kind != "bare" else 1); mg = mg0 if kind != "bare" else np.zeros(R.shape, bool)
                ring = (a > .02) & (cv2.erode((a > .5).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=int(1.7 * U)) == 0)   # the outline closed where the trace ran past it
                if kind != "whole":                          # (not at the cut sleeve: the drawn sleeve goes on from there)
                    ys, xs = np.mgrid[:R.shape[0], :R.shape[1]]; w_ = (np.array(e["w0"]) + .5 - (x0, y0)) * U; t_ = math.radians(e["ang"]); r_ = (xs - w_[0]) * math.cos(t_) + (ys - w_[1]) * math.sin(t_)
                    m_ = -(xs - w_[0]) * math.sin(t_) + (ys - w_[1]) * math.cos(t_); ring &= ~(r_ < 4.5 * U)
                f = os.path.join(OUT, "%s_%s.png" % (n, kind))
                cv2.imwrite(f, np.dstack([soft((cloth if kind != "bare" or cloth is not white else cloth) & ~mg & ~ins & ~ring), soft(skin & ~ins & ~ring), soft(white & mg & ~ins & ~ring), (a * 255).astype(np.uint8)])); cv2.imwrite(f[:-4] + "_in.png", soft(ins)); tiles.append((n + " " + kind, f))
        e["o"] = (int(x0), int(y0))
    import json
    json.dump({n: e["o"] for n, e in CELLS.items()}, open(os.path.join(OUT, "mug_bank.json"), "w"))


_P, _O = {}, {}
WHITE, CHINA, COFFEE = (.975, .975, .965), (.74, .73, .72), (.36, .22, .12)


def _surf(n, kind, col, skin, mug, inside):
    import cairo, cv2, json, kit
    key = (n, kind, tuple(col), tuple(skin), tuple(mug), tuple(inside))
    if not _O:
        _O.update(json.load(open(os.path.join(OUT, "mug_bank.json"))))
    if key not in _P:
        f = os.path.join(OUT, "%s_%s.png" % (n, kind)); m = cv2.imread(f, -1).astype(np.float32) / 255; i = cv2.imread(f[:-4] + "_in.png", 0).astype(np.float32)[..., None] / 255; a = m[..., 3:]
        rgb = np.array(kit.INK) * (1 - np.clip(m[..., :3].sum(2, keepdims=True) + i, 0, 1)) + np.array(col[:3]) * m[..., :1] + np.array(skin[:3]) * m[..., 1:2] + np.array(mug) * m[..., 2:3] + np.array(inside) * i
        px = (np.dstack([rgb[..., ::-1] * a, a]).clip(0, 1) * 255).astype(np.uint8).copy(order="C")
        _P[key] = (px, cairo.ImageSurface.create_for_data(px, cairo.FORMAT_ARGB32, px.shape[1], px.shape[0]))
    return _P[key][1]


LAST = {}                                                    # where the painted mug stood last: device points of its base, its rim's ends


def _place(k, n, kind, sf, gift):   # gift: True, or None for her name only
    """the cut at the current origin = the cell's S, in rig units"""
    import cairo
    e = CELLS[n]; c = k.c; z = 1 / e["s"]; ox, oy = _O[n]; u_ = 1 if e["unit"] == "alpha" else U; c.save(); c.scale(z / u_, z / u_); c.set_source_surface(sf, (ox - e["S"][0]) * u_, (oy - e["S"][1]) * u_)
    c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    if e["body"] and kind != "bare":
        l, r, t, b = [(v - e["S"][i // 2]) * z for i, v in enumerate(e["body"])]; m = c.get_matrix()
        LAST[n] = dict(base=m.transform_point((l + r) / 2, b), rim=(m.transform_point(l, t), m.transform_point(r, t)), w=math.hypot(*m.transform_distance(r - l, 0)))
        if gift or gift is None:                                            # her name and the bow, never mirrored with the hand
            import da_cups as cu
            s = (r - l) / 26.0; c.save(); c.translate((l + r) / 2, b); c.scale(-1 if m.xx < 0 else 1, 1); side = 1 if m.xx < 0 else -1
            gift and cu.dpr.bow_v2(k, -side * 1.5 * s, -12 * s, .7 * s); cu._label(k, 0, (-19.4 if gift else -11.5) * s, s * (.76 if gift else .86), "PAM"); c.restore()


def whole(k, n, flip, sx, sy, col, skin, mug=WHITE, inside=CHINA, gift=False):
    """the cell's arm as painted, shoulder to mug"""
    c = k.c; c.save(); c.translate(sx, sy); c.scale(-1 if flip else 1, 1); _place(k, n, "whole", _surf(n, "whole", col, skin, mug, inside), gift); c.restore()


def bent(k, n, flip, sx, sy, col, skin, turn=0.0, up=(0, 0), u=0.0, drop=0.0, W=None, E=None, over=False, mug=WHITE, inside=CHINA, gift=False, kind="unit", behind=None, grow=1.0):
    """the same hand and mug in one piece, moved by the elbow and the shoulder: `turn` degrees about the elbow, `up` (rig
    units) the hand lifted, u 0..1 how far; or W, E: the wrist and the elbow given (a sheet, an insert). over: no sleeve"""
    import kit, da_canon_arms as CA
    if kind == "unit" and W is None and not turn and not u and CELLS[n]["whole"]:
        return whole(k, n, flip, sx, sy, col, skin, mug, inside, gift)     # at rest: the cell as painted, nothing drawn
    e = CELLS[n]; z = 1 / e["s"]; q = lambda p: ((p[0] - e["S"][0]) * z, (p[1] - e["S"][1]) * z); Sd, E0, W0 = q(e["sd"]), q(e["E"]), q(e["w0"]); a = math.radians(turn); c = k.c
    c.save(); c.translate(sx, sy); c.scale(-1 if flip else 1, 1)
    if W is None:
        l1 = math.hypot(E0[0] - Sd[0], E0[1] - Sd[1]); l2 = math.hypot(W0[0] - E0[0], W0[1] - E0[1])
        if u > 0:
            W = (W0[0] + up[0] * u, W0[1] + up[1] * u); t_ = math.radians(e["ang"] + turn + drop * u); l2 += (38 - l2) * u; E = (W[0] - l2 * math.cos(t_), W[1] - l2 * math.sin(t_))   # the forearm always straight into the painted cuff
        else:
            dx, dy = W0[0] - E0[0], W0[1] - E0[1]; W = (E0[0] + dx * math.cos(a) - dy * math.sin(a), E0[1] + dx * math.sin(a) + dy * math.cos(a)); E = E0
    else:
        Sd = (0, 0); a = math.atan2(W[1] - E[1], W[0] - E[0]) - math.radians(e["ang"])
    if not over:
        CA.sleeve(k, Sd if math.hypot(*E) < 200 else (2 * E[0], 2 * E[1]), E, W, e["wide"] * z * grow, col, crease=False)
        if drop and u > 0:                                  # the bent wrist: the sleeve's end round, no gap at the cuff
            for r_, q_ in ((e["wide"] * z * grow / 2, kit.INK), (e["wide"] * z * grow / 2 - CA.LW, col)):
                c.new_path(); c.arc(W[0], W[1], r_, 0, 2 * math.pi); c.set_source_rgb(*q_[:3]); c.fill()
    c.translate(*W); c.rotate(a); c.scale(grow, grow); c.translate(-W0[0], -W0[1]); behind(k, W0) if behind else None; _place(k, n, kind, _surf(n, kind, col, skin, mug, inside), gift)
    c.translate(*W0); c.rotate(math.radians(e["ang"])); h = e["wide"] * z / 2 - CA.LW / 2 / grow; c.set_source_rgb(*kit.INK); c.set_line_width(CA.LW / grow); c.set_line_cap(1)
    for v in (-h, h):                                       # the sleeve's two lines run whole into the painted cuff
        c.new_path(); c.move_to(-3 if over else -5, v); c.line_to(e["cuff"], v * e["taper"]); c.stroke()
    c.set_line_cap(0); c.restore()


if __name__ == "__main__":
    import sys
    build(sys.argv[1])
