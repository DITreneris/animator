"""Dr. Otto after the outside audit of 25 Dec 12:57 (7/10): the stool that looked like the chair's leg is gone and its floor is flat; plaster without dots, flat dust and blush; his eyes go cold on "Or I sue."; 3a nearer.
    RW=/tmp/rw E02_CUT=... python3 wom_01_fix_v8.py -> board/wom01/v8_*.png"""
import os, math, cairo
import cv2, numpy as np
import wom_01_board_v6 as B
S, K, E, A, F, W, HH = B.S, B.K, B.E, B.A, B.F, 1080, 1920; Z = 1080 / 560; INK = (36, 40, 47)
UNDER = [(20, 1183), (98, 1183), (115, 1192), (150, 1211), (200, 1238), (250, 1260), (300, 1281), (350, 1296), (385, 1298), (412, 1293), (438, 1280), (456, 1258), (488, 1258), (490, 1290), (500, 1322), (524, 1346), (642, 1392)]      # the head rest's and the chair's lower edge, in the close picture
LINE = [(60, 1132), (68, 1143), (84, 1161), (100, 1177), (115, 1188), (150, 1207), (200, 1233), (250, 1255), (300, 1276), (350, 1290)]


def no_stool(im, close, hair=0):
    """Otto's stool out of the picture: wall, skirting, floor line and two flat floors where it stood. Whatever lies over the room (Ruby's hair) stays."""
    t = (lambda p: (np.float32(p) * 8).round().astype(np.int32)) if close else (lambda p: ((np.float32(p) / Z + (0, 735)) * 8).round().astype(np.int32)); k = 1 if close else 1 / Z; o = im.copy(); fp = lambda p, c: cv2.fillPoly(o, [t(p)], c, cv2.LINE_AA, 3); y2 = 2300; dx = lambda y: 642 - (y - 1392) * .594
    fp([(20, 1183), (300, 1183), (300, 1270), (0, 1480), (0, 1400)], tuple(int(v) for v in im[t((14, 1240))[1] // 8, t((14, 1240))[0] // 8])); fp([(0, 1423), (222, 1240), (234, 1246), (0, 1438)], (150, 144, 116))
    fp([(0, 1475), (255, 1265), (700, 1265), (700, 1392), (dx(1482), 1482), (0, 1482)], (154, 160, 158)); fp([(0, 1482), (dx(1482), 1482), (dx(y2), y2), (0, y2)], (170, 176, 174)); [cv2.line(o, *[tuple(int(v) for v in t(q)) for q in ((0, y), (dx(y), y))], (158, 164, 162), max(1, round(6 * k)), cv2.LINE_AA, 3) for y in (1596, 2012)]
    cv2.line(o, tuple(int(v) for v in t((0, 1475))), tuple(int(v) for v in t((262, 1259))), INK, max(2, round(8 * k)), cv2.LINE_AA, 3)
    m = np.zeros((HH, W), np.uint8); cv2.fillPoly(m, [t([(0, 1475), (0, 1300), (60, 1183)] + UNDER[1:] + [(dx(y2), y2), (0, y2)])], 255, cv2.LINE_AA, 3)
    if hair:
        d = (cv2.absdiff(im, K.room()).max(2) > 18).astype(np.uint8); d = cv2.morphologyEx(cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(d); d = np.isin(l, [i for i in range(1, n) if st[i][4] > 9000]).astype(np.uint8); d = cv2.dilate(d, np.ones((3, 3), np.uint8)); m[d > 0] = 0
    a = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.; r = (im * (1 - a) + o * a).astype(np.uint8)
    if not hair: cv2.polylines(r, [t(LINE)], False, INK, round(10 * k), cv2.LINE_AA, 3)
    return r


def lumps(im, L):
    """broken plaster: white face, grey broken side, one crack; no holes (they read as cheese)."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); c = cairo.Context(s)
    for x, y, k, a in L:
        c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); c.move_to(-24, 5); [c.line_to(*p) for p in ((-15, -13), (-3, -17), (3, -12), (14, -15), (25, 2), (10, 15), (-12, 14))]; c.close_path(); c.set_source_rgb(.955, .945, .915); c.fill_preserve(); c.save(); c.identity_matrix(); c.set_source_rgb(.17, .13, .11); c.set_line_width(6); c.set_line_join(1); c.stroke(); c.restore()
        c.move_to(-23, 5); [c.line_to(*p) for p in ((-11, 13), (10, 14), (24, 2), (12, 5), (2, 2), (-6, 5))]; c.close_path(); c.set_source_rgb(.70, .67, .62); c.fill(); c.set_source_rgb(.45, .41, .37); c.set_line_width(1.2); c.move_to(3, -11); c.line_to(-1, -6); c.line_to(3, -1); c.stroke(); c.restore()
    s.flush(); b = np.ndarray((HH, W, 4), np.uint8, s.get_data()).copy(); q = b[..., 3:] / 255.; return (im * (1 - q) + b[..., :3]).clip(0, 255).astype(np.uint8)


def flat_dust(im, L):
    for x, y, r in L: cv2.circle(im, (x, y), r, (214, 222, 226), -1, cv2.LINE_AA)
    return im


CH = (420, 990, 70, 56)
REST = [(318, 478, 3.2, .25), (905, 1010, 2.2, 2.2), (600, 1640, 3.0, 1.4), (860, 1740, 2.0, 2.8)]
def near(phone, L=REST):
    q, b = E.dust, B.bits; E.dust, B.bits = (lambda im, *a: im), (lambda im, l: im); im = B.near(phone); E.dust, B.bits = q, b; im = no_stool(im, 1)
    m = np.zeros((HH, W), np.uint8); cv2.ellipse(m, CH[:2], CH[2:], -36, 0, 360, 255, -1, cv2.LINE_AA); skin = ((im.min(2) > 70) & (im[..., 2] > 200)).astype(np.uint8) * 255; m = np.minimum(m, cv2.GaussianBlur(skin, (3, 3), 0)); a = m[..., None] / 255.; im = (im * (1 - a) + np.float32((108, 150, 246)) * a).astype(np.uint8)      # one flat red cheek
    im = flat_dust(im, [(245, 535, 13), (285, 512, 9), (392, 520, 12), (425, 535, 7), (222, 575, 7)]); return lumps(im, L) if L else im


EYES = [(377, 834), (502, 742)]
def cold(im, u=.42):
    """the lids come down half-way, level: "Or I sue." """
    im = im.copy(); up = np.float32((-.588, -.809)); yy, xx = np.mgrid[0:HH, 0:W]
    for x, y in EYES:
        w = (im.min(2) > 215).astype(np.uint8); w[int(y) - 14:int(y) + 15, int(x) - 14:int(x) + 15] = 1; n, l = cv2.connectedComponents(w); e = (l == l[y, x]).astype(np.uint8); e = cv2.morphologyEx(e, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); e = cv2.dilate(e, np.ones((5, 5), np.uint8)); h = (xx - x) * up[0] + (yy - y) * up[1]; R = h[e > 0].max(); cut = R * (1 - 2 * u)
        q = cv2.GaussianBlur(((h > cut) & (e > 0)).astype(np.uint8) * 255, (3, 3), 0)[..., None] / 255.; im = (im * (1 - q) + np.float32((96, 140, 214)) * q).astype(np.uint8); ln = ((np.abs(h - cut) < 4.5) & (cv2.dilate(e, np.ones((5, 5), np.uint8)) > 0)).astype(np.uint8) * 255; q = cv2.GaussianBlur(ln, (3, 3), 0)[..., None] / 255.; im = (im * (1 - q) + np.float32((20, 18, 34)) * q).astype(np.uint8)
    return im


Q3 = dict(y=1430, z=1.34, v=282, o=803)
def counter(im_room, vb, ob, P):
    """3a-3c: the two 10 % bigger, the counter's empty front a quarter less."""
    y, z = Q3["y"], Q3["z"]; im = im_room.copy(); im = A.put(im, vb[0], z, 512, vb[2], (Q3["v"], y + 4)); im = A.put(im, ob[0], z, 512, ob[2], (Q3["o"], y + 4)); im = A.counter(im, y); im = A.put(im, vb[1], z, 512, vb[2], (Q3["v"], y + 4)); im = A.put(im, ob[1], z, 512, ob[2], (Q3["o"], y + 4)); return A.put(im, P, .62, P.shape[1] / 2, P.shape[0], (556, y + 190))
