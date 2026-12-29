"""The Double Agent, 29 Dec: Sofia's two hands on a page or a box, the canon's own (uptimez, sofia_library_A_phone_docs,
row 3 cell 2): the sleeves as painted, the thing, then her forearms and hands with the red nails over its edges.
  python3 da_canon_sofia.py <uptimez/the-blueprint/rough_work/pic_hands>   rebuilds the cuts"""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "the-double-agent", "canon_arms"); U = 8
SHEET = "sofia_gemini/library_v1/sofia_library_A_phone_docs.png"; S = 0.91
_z = lambda *p: [(395 + x / 11, 750 + y / 11) for x, y in p]
P = _z((786, 195))[0]                                       # her middle, the top of the sleeves
POLY = {"sleeves": [_z((226, 194), (300, 180), (445, 170), (472, 250), (444, 350), (424, 500), (404, 805), (375, 818), (270, 810), (130, 800), (156, 640), (196, 400)),
                    _z((1085, 176), (1200, 196), (1310, 230), (1344, 400), (1384, 640), (1422, 804), (1290, 812), (1200, 819), (1168, 804), (1148, 500), (1108, 350), (1045, 350), (1063, 250))],
        "hands": [_z((165, 783), (270, 790), (290, 798), (420, 793), (490, 823), (532, 853), (543, 885), (533, 905), (557, 930), (563, 955), (548, 985), (543, 1012), (512, 1037), (492, 1072), (440, 1095), (330, 1098),
                     (290, 1133), (240, 1148), (228, 1172), (195, 1176), (130, 1158), (93, 1112), (80, 1050), (102, 980), (127, 930), (138, 860)),
                  _z((1290, 790), (1392, 783), (1404, 850), (1434, 940), (1448, 1010), (1433, 1082), (1392, 1123), (1330, 1133), (1270, 1118), (1235, 1095), (1150, 1095), (1088, 1068), (1072, 1032), (1032, 1007),
                     (1027, 977), (1007, 950), (1032, 915), (1027, 885), (1047, 843), (1120, 803), (1200, 793))]}
# The box of paperclips (29 Dec): Tomas's Gemini paint on our own frame (canon_arms/sofia_box_gemini.jpg, the third of three): both
# hands under its lower corners, four fingers up the front, the thumb along the side. PAINT: its pixels in her units.
PAINT = "sofia_box_gemini.jpg"; PZ = 1536 / 1438 / 7.5; PO = (719.0, (2660 - 234 * 7.5) * 1438 / 1536); BOX_Y, BOX_Z = 20.0, 1.0
EDGE = (368 / 11.0, 1205 / 11.0)                            # the page's sides on the sheet: the thing is made this wide
HOLD_Y = (950 - 195) / 11 / S                               # the hands' height under the sleeves' top, her units
WIDTH = (EDGE[1] - EDGE[0]) / S


def build(lib):
    import cv2, json
    o = {}
    for n, polys in POLY.items():
        im = cv2.imread(os.path.join(lib, SHEET))
        A = np.concatenate([np.array(p) for p in polys]); x0, y0 = np.floor(A.min(0)).astype(int) - 4; x1, y1 = np.ceil(A.max(0)).astype(int) + 4
        u = cv2.GaussianBlur(cv2.resize(im[y0:y1, x0:x1], None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC), (0, 0), U * .30).astype(int); B, G, R = u[..., 0], u[..., 1], u[..., 2]
        m = np.zeros(R.shape, np.uint8)
        for p in polys:
            cv2.fillPoly(m, [np.round((np.array(p) + .5 - (x0, y0)) * U).astype(np.int32)], 255, cv2.LINE_AA)
        a = np.clip((cv2.GaussianBlur(m, (0, 0), 7) / 255. - .5) * 4 + .5, 0, 1); ring = (a > .02) & (cv2.erode((a > .5).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=int(1.5 * U)) == 0)
        red = (R > 135) & (R - G > 95); gold = (R > 150) & (R - B > 115) & ~red; skin = (R > 150) & (G > 100) & (R - B > 40) & ~red & ~gold
        if n.startswith("sleeves"):
            cloth = (B > 58) & (B >= R - 4); red = gold = skin = np.zeros(R.shape, bool)
        else:
            cloth = np.zeros(R.shape, bool); xs = np.mgrid[:R.shape[0], :R.shape[1]][1] / U + x0; gold &= xs < 395 + 24
        soft = lambda q: (cv2.GaussianBlur((q & ~ring).astype(np.float32), (0, 0), 1.6) * 255).round().astype(np.uint8)
        cv2.imwrite(os.path.join(OUT, "sofia_%s.png" % n), np.dstack([soft(cloth), soft(skin), soft(gold), (a * 255).astype(np.uint8)])); cv2.imwrite(os.path.join(OUT, "sofia_%s_red.png" % n), soft(red)); o[n] = (int(x0), int(y0))
    o.update(build_box()); json.dump(o, open(os.path.join(OUT, "sofia_bank.json"), "w"))


def build_box():
    """the skin, nails and beads by their colour inside a loose frame round the arms, and the ink one line's width round them"""
    import cv2
    im = cv2.imread(os.path.join(OUT, PAINT)); u = cv2.GaussianBlur(im, (0, 0), 1.0).astype(int); B, G, R = u[..., 0], u[..., 1], u[..., 2]
    m = np.zeros(R.shape, np.uint8)
    for p in ([(236, 1274), (412, 1274), (420, 1380), (440, 1500), (520, 1462), (600, 1450), (660, 1510), (640, 1600), (560, 1640), (400, 1625), (300, 1600), (236, 1480)],
              [(1202, 1274), (1026, 1274), (1018, 1380), (998, 1500), (918, 1462), (838, 1450), (778, 1510), (798, 1600), (878, 1640), (1038, 1625), (1138, 1600), (1202, 1480)]):
        cv2.fillPoly(m, [np.array(p, np.int32)], 1)
    m = m > 0; red = m & (R > 135) & (R - G > 95) & (R - B > 95); gold = m & (R > 150) & (R - B > 115) & ~red & (np.mgrid[:R.shape[0], :R.shape[1]][1] < 500)
    skin = m & (R > 150) & (G > 100) & (R - B > 40) & ~red & ~gold; dark = R + G + B < 330
    q = (red | gold | skin).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(q); q = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 120]).astype(np.uint8)
    ell = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    a = ((cv2.dilate(q, ell(18)) > 0) & (dark | (q > 0)) | (cv2.dilate(q, ell(4)) > 0)).astype(np.uint8)
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, ell(3)); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, ell(5))
    n, lab, st, _ = cv2.connectedComponentsWithStats(a); a = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 5000]).astype(np.uint8)
    Y, X = np.where(a); y0, y1, x0, x1 = Y.min() - 3, Y.max() + 4, X.min() - 3, X.max() + 4
    soft = lambda v: (cv2.GaussianBlur((v & (q > 0)).astype(np.float32), (0, 0), .8) * 255).round().astype(np.uint8)[y0:y1, x0:x1]; al = (cv2.GaussianBlur(a.astype(np.float32), (0, 0), .8) * 255).astype(np.uint8)[y0:y1, x0:x1]
    cv2.imwrite(os.path.join(OUT, "sofia_boxhands.png"), np.dstack([np.zeros_like(al), soft(skin), soft(gold), al])); cv2.imwrite(os.path.join(OUT, "sofia_boxhands_red.png"), soft(red))
    return {"boxhands": (int(x0), int(y0))}


_S, _O = {}, {}


def lay(k, n, col, skin):
    """at her middle, the sleeves' top; her own units"""
    import cairo, cv2, json, kit
    if not _O:
        _O.update(json.load(open(os.path.join(OUT, "sofia_bank.json"))))
    if n not in _S:
        f = os.path.join(OUT, "sofia_%s.png" % n); m = cv2.imread(f, -1).astype(np.float32) / 255; r = cv2.imread(f[:-4] + "_red.png", 0).astype(np.float32)[..., None] / 255; a = m[..., 3:]
        rgb = np.array(kit.INK) * (1 - np.clip(m[..., :3].sum(2, keepdims=True) + r, 0, 1)) + np.array(col[:3]) * m[..., :1] + np.array(skin[:3]) * m[..., 1:2] + np.array((.90, .66, .14)) * m[..., 2:3] + np.array((.86, .08, .16)) * r
        px = (np.dstack([rgb[..., ::-1] * a, a]).clip(0, 1) * 255).astype(np.uint8).copy(order="C"); _S[n] = (px, cairo.ImageSurface.create_for_data(px, cairo.FORMAT_ARGB32, px.shape[1], px.shape[0]))
    c = k.c; z = 1 / (S * U); o = _O[n]; c.save(); c.scale(*((z, z) if n != "boxhands" else (PZ, PZ))); c.set_source_surface(_S[n][1], (o[0] - P[0]) * U, (o[1] - P[1]) * U) if n != "boxhands" else c.set_source_surface(_S[n][1], o[0] - PO[0], o[1] - PO[1]); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


TOP = [-6.0]                                                # the sleeves' top off her rig's shoulder line (bt)


def holds(k, x, feet, s, bt, board, draw_box, draw_binder, col, skin):
    """the thing at her hands' height and as wide as the cell's page, her hands over it"""
    c = k.c; c.save(); c.translate(x, feet + (bt + TOP[0]) * s); c.scale(s, s)   # (the sleeves: laid already, under her head)
    c.save(); c.translate(0, HOLD_Y); (draw_box if board == "box" else draw_binder)(k, WIDTH); c.restore()
    lay(k, "hands", col, skin); c.restore()


def carries(k, x, feet, s, bt, clips, col, skin):
    """the box (da_clipbox, `clips` left in it) on both her palms; returns its rim's screen-left corner on the frame"""
    import da_clipbox as CB
    c = k.c; z = WIDTH / CB.W * BOX_Z; c.save(); c.translate(x, feet + (bt + TOP[0]) * s); c.scale(s, s)
    c.save(); c.translate(0, HOLD_Y + BOX_Y); c.scale(z, z); CB.box(c, clips, far=s < 1.6); c.restore(); lay(k, "boxhands", col, skin); c.restore()
    return x - CB.W / 2 * z * s, feet + (bt + TOP[0] + HOLD_Y + BOX_Y - CB.H * z) * s


if __name__ == "__main__":
    import sys
    build(sys.argv[1])
