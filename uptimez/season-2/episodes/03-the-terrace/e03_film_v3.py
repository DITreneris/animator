"""E03 *The Terrace* v3, 26 s (13 bars, 390 drawings), after the outside review of 27 Dec (7.2/10) and Tomas's 1A 2A:
the card is a white business card and gets a close-up; the opening's puddle stays; the monitor shows this scene; Sofia takes her contract back; shorter."""
import e03_film_v2 as F
from e03_film_v2 import *
N = [("1", 9), ("2", 27), ("dive", 16), ("3", 20), ("4", 24), ("5", 38), ("6", 28), ("8", 11), ("8b", 17), ("drop", 8), ("9", 10), ("10", 27), ("11", 35), ("12", 29), ("13", 26), ("14", 26), ("15", 13), ("16", 26)]
a_ = 0; C_ = []
for n_, k_ in N: C_.append((n_, a_, k_)); a_ += k_
assert a_ == 390; M.CUTS[:] = C_; SAY["friend"] = (SAY["friend"][0], "4", 5); SAY["thoughtful"] = (SAY["thoughtful"][0], "12", 4)
TC = lambda x, y: (545 + (x - 540) / 1.08, 900 + (y - 960) / 1.08)                                   # the takes' px -> T.png's px
def puddle(im, tf=lambda x, y: (x, y)):
    """what the opening spilled: it lies by his glass and hangs over the edge."""
    def f(c):
        P_ = lambda *q: [v for i in range(0, len(q), 2) for v in tf(q[i], q[i + 1])]
        c.move_to(*P_(884, 1078)); c.curve_to(*P_(898, 1034, 955, 1020, 1000, 1036)); c.curve_to(*P_(1016, 1044, 1016, 1064, 1004, 1080)); c.curve_to(*P_(994, 1092, 996, 1110, 995, 1140)); c.curve_to(*P_(994, 1160, 976, 1160, 975, 1140)); c.curve_to(*P_(975, 1122, 972, 1112, 962, 1112)); c.curve_to(*P_(952, 1112, 954, 1128, 952, 1136)); c.curve_to(*P_(950, 1148, 938, 1148, 937, 1134)); c.curve_to(*P_(936, 1112, 905, 1112, 884, 1094)); c.close_path()
        c.set_source_rgb(*WINE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4.5); c.stroke(); c.move_to(*P_(925, 1050)); c.curve_to(*P_(940, 1040, 958, 1038, 972, 1042)); c.set_source_rgb(.72, .34, .48); c.set_line_width(5); c.stroke()
    return draw(im, f)
rd0 = F.rd
@once
def wet(p): return puddle(rd0(p), TC)
def dive3(d): return dive(d * 19 / 15.)
def ddrop3(d): return ddrop(d * 8 / 7.)
bare0 = M.bare3
M.bare3 = once(lambda: puddle(bare0(), TC))
def d3(d): return M.d3(min(29, d * 1.4))
d4_ = F.d4
def d4(d):
    F.rd = lambda p: wet(p) if p in (P + "n2b.png", T3) else rd0(p)
    try: return d4_(d if d < 5 else d + (0 if d < 19 else 0))
    finally: F.rd = rd0
@once
def cardcu():
    a = cv2.imread(G + "3_card/take_picked.jpg"); return a
def closeup(d):
    """the card in his hands (Tomas's painting, 1449 px wide): a white card, Vale's scarf, two lines."""
    z = 400 + settle(d, 26, 1.7, .5); a = cardcu(); s = 1080 / z; cx, cy = 1158, 1012; im = cv2.warpAffine(a, np.float32([[s, 0, 540 - cx * s], [0, s, 960 - cy * s]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return cv2.addWeighted(im, 1.6, cv2.GaussianBlur(im, (0, 0), 3), -.6, 0)
A5 = [6, 8, 10, 12, 13, 15, 16, 18, 19, 20, 21, 21]; B5 = [44, 46, 48, 49, 51, 53, 55, 57, 60, 60, 63, 63, 66, 66, 69]
def d5(d):
    if 12 <= d < 23: return closeup(d - 12)
    i = A5[d] if d < 12 else B5[d - 23]; im = draw(puddle(big2(i)), lambda c: fall(c, 985, 1160, d + 7, 14, 7.5, 3.6, 3)); k = d >= 23; return cam(im, 1080 - 300 * k, 540 - 150 * k, 960 - 91 * k)
big3_ = F.big3
@once
def back():
    """the contract back on Sofia's side (where shots 11-13 have it): (picture, place)"""
    a, b = cam(M.bare3.__wrapped__(), 760, 400, 850), cam(rd0(G + "6_napkin_back/napkin_picked.png"), 760, 400, 850); L = ((324, 1190), (612, 1170), (622, 1250), (334, 1280)); l = poly(L, 4); r = poly(((712, 1112), (1079, 1112), (1079, 1232), (712, 1232)), 4)
    x1, x2 = poly(((618, 1174), (662, 1174), (662, 1218), (624, 1222)), 3), poly(((700, 1124), (724, 1124), (724, 1168), (700, 1168)), 3); t = big3_(5).copy(); t = mix(t, a, r); t = mix(t, b, l); m = ((np.maximum(x1, x2) > .02) & (l < .02)).astype(np.uint8); return cv2.inpaint(t, m, 7, cv2.INPAINT_TELEA), np.maximum.reduce([l, r, x1, x2])
F.big3 = lambda i: mix(big3_(i), *back()) if i < 31 or i >= 50 else big3_(i)
F.L6 = [4, 5, 5, 6, 6, 7, 8, 9, 11, 13, 15, 16, 17, 19, 20, 18, 17, 16, 17, 19, 21, 24, 25, 26, 27, 28, 29, 30]
SCR = (258, 1364, 466, 1518)                                                                          # the monitor's glass in 6a_on
d11_ = F.d11
def d11(d):
    e = d if d < 5 else 31 if d >= 30 else d; im = d11_(e)
    if e < 5 or e >= 31:
        x0, y0, x1, y1 = SCR; h = int(1080 * (y1 - y0) / (x1 - x0)); s = cv2.resize(rd0(P + "6a_on.png")[400:400 + h], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); m = np.zeros((H, W), np.uint8); cv2.rectangle(m, (x0, y0), (x1 - 1, y1 - 1), 255, -1); o = im.copy(); o[y0:y1, x0:x1] = s; im = mix(im, o, cv2.GaussianBlur(m, (0, 0), 1) / 255.)
    return im
F.L13 = [6, 8, 10, 11, 12, 14, 15, 18, 19, 20, 21, 22, 23, 24, 26, 28, 30, 33, 36, 39, 42, 45, 48, 51, 54, 56]; F.L14 = F.L14[:26]
F.TALK.clear(); F.TALK.update({SAY[n][1]: n for n in SAY})
import e03_hair_fix as HF
@once
def big5(i): a = cv2.resize(HF.fixed(i), (W, H), interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(a, 1.45, cv2.GaussianBlur(a, (0, 0), 2.2), -.45, 0)
R13 = [4, 6, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50]; R14 = [51, 52, 60, 62, 64, 66, 68, 70, 71, 72, 73, 74, 76, 77, 78, 79, 80, 81, 82, 83, 84, 83, 84, 83, 84, 84]      # 19-23 and 53-59 smear
def d13(d): k = ss((d - 14) / 3.); return cam(big5(R13[d]), 1026 - 206 * k, 548 - 128 * k, 912 - 62 * k)               # in on the napkin while she rubs
def d14(d): k = ss((d - 12) / 4.); return cam(big5(R14[d]), 1026 - 146 * k, 548 - 90 * k, 912 - 62 * k)                # both stains in one frame
@once
def open_jacket():
    """shot 12: her jacket is already open over the white blouse, as in the take."""
    s = cv2.imread(HF.V_ + "e03_start_napkin_hug.png"); T = np.float32([[1.0201, 0, -28.7], [0, 1.0201, -125.4]]); b = cv2.warpAffine(s, T, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP); q = [((x * 1.5 + 28.7) / 1.0201, (y * 1.5 + 300 + 125.4) / 1.0201) for x, y in ((150, 316), (182, 322), (238, 324), (256, 314), (272, 350), (283, 398), (274, 436), (262, 450), (212, 452), (160, 461), (132, 468), (140, 420), (146, 360))]
    return mix(rd0(P + "n7b.png"), b, poly(tuple(q), 4))
d12_ = F.d12
def d12(d):
    F.rd = lambda p: open_jacket() if p == P + "n7b.png" else rd0(p)
    try: return d12_(d)
    finally: F.rd = rd0
DRAW.update({"12": d12, "13": d13, "14": d14}); DRAW.pop("7", None); DRAW.update({"dive": dive3, "drop": ddrop3, "3": d3, "4": d4, "5": d5, "11": d11})
if __name__ == "__main__": F.main()
