"""The Double Agent (15a, 15b): the cast's hands cut out of the canon's own Gemini sheets (28 Dec, Tomas: "tikrink ranku
kanonus"; preferences: hands come from DITreneris/uptimez pic_hands, nothing new is painted when the library has it).

  python3 da_gem_cut.py [path to uptimez/the-blueprint/rough_work/pic_hands]
      -> ../the-double-agent/gem_hands/<who>_<name>[_front].png + bank.json + sheet.png

A cut: the skin round its seed points with the ink round it, flat skin in the rig's own colour, crisp ink. A grip (the
bar, cell 15) is ONE painted hand in two passes: `<name>.png` (wrist, palm, thumb) before the thing held, `_front.png`
(the four fingers) after it. `cuff` = the middle of the sleeve's end, `d` = the forearm's direction into the hand, `w` =
the rig's hand width on that sheet, all in the sheet's own pixels (1254)."""
import json, math, os, sys
import cv2
import numpy as np
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-double-agent", "gem_hands")
U = 6
D = {"don": "don_gemini/library_v1/don_library_D_basic.png", "pam": "pam_gemini/library_v1/pam_library_D_basic.png",
     "pamE": "pam_gemini/library_v1/pam_library_E_office.png", "father": "father_gemini/library_v1/father_library_D_basic.png",
     "client": "client_gemini/library_v1/client_library_D_basic.png",
     "sofiaA": "sofia_gemini/library_v1/sofia_library_A_phone_docs.png"}
W = {"don": 27.5, "pam": 25.0, "pamE": 25.0, "father": 28.5, "client": 41.0, "sofiaA": 24.0, "mom": 150.0}
TONE = {"don": (0.96, 0.78, 0.66), "pam": (0.99, 0.86, 0.66)}
INK = np.array([20, 26, 38.0])
# who, name, sheet, screen side it was painted on, cuff, direction, seeds, front seeds
CUTS = [
    ("don", "rest", "don", -1, (93, 236), (0, 1), [(93, 258)], []),
    ("don", "aim", "don", -1, (367, 443), (-1, 0), [(355, 440), (318, 432), (334, 446), (341, 452), (346, 446)], []),
    ("don", "give", "don", -1, (1005, 512), (-1, .12), [(980, 515)], []),
    ("don", "press", "don", 1, (238, 1119), (.94, -.34), [(250, 1112), (272, 1100)], []),
    ("don", "grip", "don", 1, (868, 1114), (1, -.03), [(872, 1115), (877, 1098)], [(896, 1094), (896, 1105), (896, 1115), (896, 1126)]),
    ("don", "mug", "don", 1, (418, 1112), (1, -.05), [(430, 1112)], []),
    ("don", "chest", "don", 1, (141, 799), (.93, -.36), [(155, 793)], []),
    ("don", "up", "don", -1, (379, 767), (-.18, -1), [(376, 745)], []),
    ("don", "index", "don", -1, (694, 777), (-.18, -1), [(690, 760), (697, 727)], []),
    ("pam", "rest", "pam", -1, (89, 251), (0, 1), [(86, 275)], []),
    ("pam", "give", "pam", -1, (1007, 527), (-1, .25), [(975, 532)], []),
    ("pam", "press", "pam", 1, (237, 1131), (.93, -.30), [(250, 1125), (276, 1117)], []),
    ("pam", "grip", "pam", 1, (872, 1137), (1, -.05), [(876, 1140), (884, 1122)], [(903, 1119), (903, 1128), (903, 1137), (903, 1146)]),
    ("pam", "mug", "pam", 1, (415, 1142), (1, -.12), [(432, 1134)], []),
    ("pam", "flat", "pam", -1, (1014, 1190), (-.10, 1), [(1008, 1212)], []),
    ("pam", "sheet", "pamE", 1, (262, 546), (-1, 0), [(246, 546)], []),
    ("father", "rest", "father", 1, (222, 232), (.05, 1), [(224, 255)], []),
    ("father", "down", "father", -1, (714, 521), (.05, 1), [(714, 545), (728, 575)], []),
    ("father", "grip", "father", 1, (872, 1125), (.97, .22), [(878, 1127)], [(898, 1115), (893, 1130), (898, 1144)]),
    ("father", "mug", "father", 1, (427, 1122), (1, 0), [(442, 1122)], []),
    ("father", "press", "father", 1, (242, 1112), (.95, .28), [(256, 1118), (284, 1115)], []),
    ("client", "rest", "client", -1, (83, 259), (0, 1), [(83, 282)], []),
    ("client", "down", "client", 1, (869, 552), (0, 1), [(870, 575), (862, 600)], []),
    ("client", "grip", "client", 1, (873, 1149), (.95, -.25), [(884, 1140)], [(902, 1124), (902, 1136), (902, 1147), (902, 1158)]),
    ("client", "flat", "client", -1, (1018, 1192), (-.05, 1), [(1018, 1222), (1018, 1203)], []),
    ("don", "flatL", "don", -1, (1012, 1182), (-.15, 1), [(1008, 1207)], []),
    ("sofia", "holdL", "sofiaA", -1, (416, 850), (.35, -1), [(425, 838), (434, 830)], []),
    ("sofia", "holdR", "sofiaA", 1, (520, 850), (-.35, -1), [(510, 838), (500, 830)], []),
    ("client", "point", "client", -1, (367, 512), (-1, 0), [(355, 512), (330, 499), (345, 522), (340, 529), (350, 531)], []),
]


def pieces(b, seeds):
    """the skin pieces of window b (BGR, enlarged) under the seeds, holes filled"""
    B, G, R = [b[..., i].astype(np.float32) for i in range(3)]
    skin = (R > 190) & (R - B > 34) & (R - G > 10) & (R - G < 95) & (G > 120)
    skin = ndimage.binary_opening(skin, iterations=2); lab, n = ndimage.label(skin); m = np.zeros(skin.shape, bool)
    for x, y in seeds:
        i = lab[y, x]
        if not i:                                          # a seed on a crease: the nearest skin
            q = np.argwhere(lab); q = q[np.argmin(((q - (y, x)) ** 2).sum(1))]; i = lab[tuple(q)]
        m |= lab == i
    return m


def cut(b, seeds, tone, w, red=False, under=None, nails=False):
    m = pieces(b, seeds); r = int(0.10 * w); own = None; nl = None
    if nails:                                              # her red nails belong to the fingers and keep their colour
        B, G, R = [b[..., i].astype(np.float32) for i in range(3)]
        q = ndimage.binary_opening((R > 140) & (G < 90) & (B < 100) & (R - G > 80), iterations=1); lab, n = ndimage.label(q); nl = np.zeros(m.shape, bool)
        near = ndimage.binary_dilation(m, iterations=int(.10 * w))
        for i in range(1, n + 1):
            if (lab == i).sum() > (.05 * w) ** 2 and (near & (lab == i)).any():
                nl |= lab == i
        m = m | nl
    if under:                                              # a grip's back pass: one whole palm under the bar, not the scraps
        own = ndimage.binary_fill_holes(ndimage.binary_dilation(m, iterations=int(.05 * w)))   # seen beside it
        q = m | pieces(b, under); h_ = cv2.convexHull(np.argwhere(q)[:, ::-1].astype(np.int32)); f_ = np.zeros(m.shape, np.uint8)
        cv2.fillConvexPoly(f_, h_, 1); xf = np.nonzero(pieces(b, under))[1]; f_[:, int(np.percentile(xf, 55)):] = 0; m = m | (f_ > 0)
    if red:                                                # his ring stands on two fingers: gold and stone join the skin
        B, G, R = [b[..., i].astype(np.float32) for i in range(3)]
        q = (R > 175) & (G > 125) & (G < 215) & (B < 105); lab, n = ndimage.label(ndimage.binary_dilation(q, iterations=3))
        near = ndimage.binary_dilation(m, iterations=int(.22 * w))
        for i in range(1, n + 1):
            if (lab == i).sum() > (.25 * w) ** 2 and (near & (lab == i)).any():
                m |= ndimage.binary_fill_holes(lab == i)
        sk_, n = ndimage.label(ndimage.binary_opening((B > 90) & (R > 190) & (R - B > 34) & (R - G > 10), iterations=2))
        for i in np.unique(sk_[ndimage.binary_dilation(m, iterations=int(.16 * w)) & (sk_ > 0)]):
            if (sk_ == i).sum() < (.55 * w) ** 2:
                m |= sk_ == i
    m = ndimage.binary_closing(np.pad(m, 40), structure=cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2).astype(bool))
    m = ndimage.binary_fill_holes(m)
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.018 * w)[40:-40, 40:-40] > 0.5
    f = b.astype(np.float32); lum = cv2.GaussianBlur(f, (0, 0), 1.8).mean(2); core = ndimage.binary_erosion(m, iterations=int(.08 * w))
    med = np.median(f[core & (lum > 150)], 0) if (core & (lum > 150)).any() else np.array([168, 199, 245.0])
    sk = med if tone is None else np.array(tone[::-1]) * 255
    t = np.clip((lum - 118) / 42.0, 0, 1)[..., None]; col = INK * (1 - t) + sk * t
    if red:                                                # his ring keeps its own colours
        B, G, R = f[..., 0], f[..., 1], f[..., 2]
        q = ((R - G > 70) & (B < 110) & (R > 90)) | ((R > 180) & (G > 130) & (B < 100))
        lab, n = ndimage.label(ndimage.binary_closing(q & m, iterations=6)); q = np.zeros(m.shape, bool)
        for i in range(1, n + 1):
            if (lab == i).sum() > (.12 * w) ** 2:
                q |= lab == i
        q = cv2.GaussianBlur(ndimage.binary_fill_holes(q).astype(np.float32), (0, 0), 2)[..., None]; col = col * (1 - q) + f * q
    if nl is not None and nl.any():
        q = cv2.GaussianBlur(ndimage.binary_dilation(nl, iterations=2).astype(np.float32), (0, 0), 1.2)[..., None]; col = col * (1 - q) + np.array([40, 24, 200.0]) * q
    if own is not None:
        col[~own] = sk
    k = max(3, int(round(0.052 * w))); el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1,) * 2)
    o = cv2.dilate(m.astype(np.uint8), el) > 0; edge = o & ~m; col[edge] = INK
    al = cv2.GaussianBlur((o * 255).astype(np.uint8), (0, 0), 1.3)
    return np.dstack([col.clip(0, 255).astype(np.uint8), al])


def build(lib):
    os.makedirs(OUT, exist_ok=True); bank = {}; tiles = []; sh = {}
    for who, name, s, side, cuff, d, seeds, front in CUTS:
        if s not in sh:
            sh[s] = cv2.imread(os.path.join(lib, D[s]))
        r = 84; x0, y0 = max(0, cuff[0] - r), max(0, cuff[1] - r); b = sh[s][y0:cuff[1] + r, x0:cuff[0] + r]
        b = cv2.resize(b, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC); w = W[s] * U; e = {}
        for part, sd in (("", seeds), ("_front", front)):
            if not sd:
                continue
            im = cut(b, [((x - x0) * U + U // 2, (y - y0) * U + U // 2) for x, y in sd], TONE.get(who), w, red=who == "father", nails=who == "sofia",
                     under=[((x - x0) * U + U // 2, (y - y0) * U + U // 2) for x, y in front] if front and not part else None)
            ys, xs = np.nonzero(im[..., 3] > 4); a = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; f = "%s_%s%s.png" % (who, name, part)
            cv2.imwrite(os.path.join(OUT, f), a, [cv2.IMWRITE_PNG_COMPRESSION, 9]); e["at" + part] = [int(xs.min()), int(ys.min())]
        L = float(np.hypot(*d)); e.update(p=[(cuff[0] - x0) * U, (cuff[1] - y0) * U], d=[d[0] / L, d[1] / L], w=w, side=side, seeds_front=bool(front))
        bank["%s_%s" % (who, name)] = e
        t = np.full(b.shape, 232, np.uint8)
        for part in ("", "_front"):
            if "at" + part in e:
                a = cv2.imread(os.path.join(OUT, "%s_%s%s.png" % (who, name, part)), -1); X, Y = e["at" + part]; q = a[..., 3:] / 255.0
                t[Y:Y + a.shape[0], X:X + a.shape[1]] = (t[Y:Y + a.shape[0], X:X + a.shape[1]] * (1 - q) + a[..., :3] * q).astype(np.uint8)
        cv2.circle(t, tuple(e["p"]), 7, (0, 0, 255), -1); cv2.line(t, tuple(e["p"]), (int(e["p"][0] + e["d"][0] * 70), int(e["p"][1] + e["d"][1] * 70)), (0, 0, 255), 3)
        t = cv2.resize(cv2.copyMakeBorder(t, 0, 1020 - t.shape[0], 0, 1020 - t.shape[1], cv2.BORDER_CONSTANT, value=(232,) * 3), (270, 270), interpolation=cv2.INTER_AREA)
        cv2.putText(t, "%s_%s" % (who, name), (6, 20), 0, .6, (150, 0, 0), 2); tiles.append(t)
    lib2 = os.path.join(lib, "daddys_home_gemini", "library_v2")                # Mom: already cut in the canon, taken as they are
    q = json.load(open(os.path.join(lib2, "mom.json")))
    for n in ("rest", "hip", "flat", "open"):
        a = cv2.imread(os.path.join(lib2, "mom_%s.png" % n), -1); cv2.imwrite(os.path.join(OUT, "mom_%s.png" % n), a)
        t = math.radians(q[n]["nat"])
        bank["mom_" + n] = dict(at=[0, 0], p=[q[n]["wx"], q[n]["wy"]], d=[math.sin(t), math.cos(t)], w=W["mom"], side=-1 if q[n]["side"] == "L" else 1)
    while len(tiles) % 7:
        tiles.append(np.full((270, 270, 3), 255, np.uint8))
    cv2.imwrite(os.path.join(OUT, "sheet.png"), np.vstack([np.hstack(tiles[i:i + 7]) for i in range(0, len(tiles), 7)]))
    json.dump(bank, open(os.path.join(OUT, "bank.json"), "w"), indent=1); print(len(bank), "hands")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "..", "uptimez", "the-blueprint", "rough_work", "pic_hands"))
