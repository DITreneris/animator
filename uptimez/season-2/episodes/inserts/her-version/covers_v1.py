"""Covers of Her Version (part 1) and Good Aim (part 2), three each (docs/rules-covers.md). Figures off Tomas's own drawings in the film, on plain walls; the season's gold Lilita One title. Every headline is a line of the film.
  1A I STAYED CALM. / 1B OOPS. / 1C IS THAT TRUE?   2A DO YOU LOVE HIM? / 2B AGAIN. / 2C I FORGIVE HER.     python3 covers_v1.py <out dir>"""
import sys, os
OUT = sys.argv[1]; PICK = sys.argv[2:] or ["1A", "1B", "1C", "2A", "2B", "2C"]; sys.argv = ["x", "/tmp/hv", "list"]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cv2, numpy as np, cairo
import film_v1 as F
W, H = 1080, 1920; EL = lambda k: cv2.getStructuringElement(2, (k, k)); GOLD, INK = (.99, .80, .25), (.13, .07, .07)
def comps(m, least): n, L, S, _ = cv2.connectedComponentsWithStats(np.uint8(m), connectivity=4); return np.isin(L, [i for i in range(1, n) if S[i][4] >= least])
def title(img, lines, size, y, step=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.select_font_face("Lilita One"); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i, t in enumerate(lines): c.set_font_size(size); e = c.text_extents(t); c.move_to((W - e.x_advance) / 2, y + i * (step or size * .98)); c.text_path(t); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.fill()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32); return (img * (1 - a[..., 3:] / 255) + a[..., :3]).clip(0, 255).astype(np.uint8)
def wall(col, light, rays=False, at=(540, 1000)):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); g = np.ones((H, W, 3), np.float32) * np.float32(col); l = np.exp(-(((x - at[0]) / 700) ** 2 + ((y - at[1]) / 760) ** 2))[..., None]
    if rays: t = np.arctan2(y - at[1], x - at[0]); r = cv2.GaussianBlur(np.float32(np.sin(t * 11) > 0), (0, 0), 1.2)[..., None]; g = g + np.float32(light) * .55 * r
    return (g + np.float32(light) * l).clip(0, 255).astype(np.uint8)
def outline(body, ink, k=11):
    """an outline stays only beside what it outlines"""
    m = body | (ink & (cv2.dilate(np.uint8(body), EL(k)) > 0)); m = cv2.morphologyEx(np.uint8(m), cv2.MORPH_CLOSE, EL(5)) > 0; return comps(m, 500)
def full(m, most):
    """small holes inside a figure belong to it"""
    n, L, S, _ = cv2.connectedComponentsWithStats(np.uint8(~m), connectivity=4); return m | np.isin(L, [i for i in range(1, n) if S[i][4] < most])
YY, XX = np.mgrid[0:H, 0:W]
def terrace(a, rim, top, cut=(), only=None, keep=(), holes=900):
    """people, water and table without the evening: its colours, windows and lamps go"""
    q = cv2.cvtColor(a, 40).astype(int); h, s, v = q[..., 0], q[..., 1], q[..., 2]; ink = v < 70; blue = (h > 86) & (h < 108) & (s > 60) & (v > 150)
    bg = ((h > 116) & (h < 168) & (s > 40) & (s < 165) & (v > 82)) | ((h < 16) | (h > 158)) & (s > 30) & (s < 125) & (v > 82) & (v < 172); c = np.zeros((H, W), np.uint8); [cv2.fillPoly(c, [np.int32(p)], 1) for p in cut]; no = (c > 0) | (YY < top)
    body = ~bg & ~ink & ~no
    if only is not None: body &= ~only | blue
    body = comps(cv2.morphologyEx(np.uint8(body), cv2.MORPH_OPEN, EL(5)), 260) | comps(blue & ~no, 60) | (YY >= rim) & (c == 0) & (True if only is None else ~only); hair = (cv2.morphologyEx(np.uint8(ink), cv2.MORPH_OPEN, EL(19)) > 0) & ~no
    if only is not None: hair &= ~only; ink &= ~only
    k = np.zeros((H, W), np.uint8); [cv2.fillPoly(k, [np.int32(p)], 1) for p in keep]; return full(outline(body | hair | (k > 0), ink & ~no, 19), holes)
def sofa(a):
    """the two of them, the sofa and the table; the wall, its poster, lamp and curtain go"""
    b, g, r = [cv2.GaussianBlur(a, (0, 0), 1)[..., i].astype(int) for i in range(3)]; q = cv2.cvtColor(a, 40).astype(int); s, v = q[..., 1], q[..., 2]; mx = a.max(2).astype(int); x0, y0, x1, y1 = 72, 430, 486, 975
    w = (b - r > 11) & (b > 45) & (g <= b) & (b < 150); w |= (XX > 860) & (YY > 540) & (YY < 1170) & (s < 100) & (mx < 165) & (mx > 45) & (g - r < 12); w = cv2.morphologyEx(np.uint8(w), cv2.MORPH_OPEN, EL(5)); n, L, S, _ = cv2.connectedComponentsWithStats(w, connectivity=4); seeds = [(600, 300), (600, 700), (1040, 700), (520, 1000), (1050, 1000), (140, 1050), (520, 1090)]; bg = np.isin(L, [L[y, x] for x, y in seeds if L[y, x]]); bg |= (YY < 430)
    bg |= (XX < np.interp(YY, (0, 1250, 1514), (122, 126, 103))) & (YY < 1480) & ~((g > r + 6) & (g > b)) & (cv2.dilate(np.uint8((g > r + 12) & (g > b + 6) & (XX < 200)), EL(9)) == 0)
    p = (XX > x0) & (XX < x1) & (YY > y0) & (YY < y1); hair = comps(cv2.morphologyEx(np.uint8((mx < 60) & p), cv2.MORPH_OPEN, EL(15)), 4000); hair = cv2.morphologyEx(np.uint8(hair), cv2.MORPH_CLOSE, EL(27)) > 0
    face = p & (s < 80) & (v > 88) & (XX > 197) & (YY > 860); me = comps(hair | face, 3000); me = outline(me, (mx < 70) & p, 13); me = full(me, 6000) & (YY > 783); z = np.zeros((H, W), np.uint8); [cv2.fillPoly(z, [np.int32(q_)], 1) for q_ in (((425, 775), (500, 775), (500, 880), (493, 858), (474, 833), (447, 806)), ((60, 966), (186, 966), (186, 984), (60, 984)))]; me = cv2.medianBlur(np.uint8(me & (z == 0) & ~((XX > 440) & (YY < 885) & (r - b > 30))), 15) > 0; bg = np.where(p | (z > 0) | (XX < 502) & (YY < 783), ~me, bg); m = full(~cv2.dilate(np.uint8(bg), EL(3)).astype(bool), 900); return comps(m, 9000)
def put(bgim, im, m, w, cx, cy, ty):
    """a camera w wide on (cx, cy); cy lands on ty"""
    k = W / w; T = np.float32([[k, 0, W / 2 - cx * k], [0, k, ty - cy * k]]); a = cv2.warpAffine(im, T, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = cv2.addWeighted(a, 1.3, cv2.GaussianBlur(a, (0, 0), 2), -.3, 0) if k > 1.1 else a
    m = cv2.GaussianBlur(np.float32(cv2.erode(np.uint8(m), EL(3))), (0, 0), .8); al = cv2.warpAffine(m, T, (W, H), borderMode=cv2.BORDER_REPLICATE)[..., None]; return (bgim * (1 - al) + a * al).clip(0, 255).astype(np.uint8)
BOX = lambda x0, y0, x1, y1: ((x0, y0), (x1, y0), (x1, y1), (x0, y1))
def poly(*P): z = np.zeros((H, W), np.uint8); [cv2.fillPoly(z, [np.int32(p)], 1) for p in P]; return z > 0
def blank(a, p):
    """the card keeps its place, its words go: nothing but the headline is read"""
    a = a.copy(); m = poly(p); f = a.astype(int); w = m & (f.min(2) > 190); c = np.median(a[w], 0); a[m] = c; return a
def cry():
    a = F.B.clean("cry", 20); only = ((XX < 440) | (XX < 478) & (YY > 940)) & (YY < np.interp(XX[0], (130, 230, 260, 280, 330, 400, 470), (1060, 1005, 996, 992, 984, 972, 968)))
    m = terrace(a, 978, 540, (BOX(435, 735, 462, 782), BOX(1030, 728, 1080, 776)), only, [((326, 782), (390, 782), (372, 880), (303, 880)), ((402, 957), (460, 957), (458, 1005), (440, 1024), (424, 1024), (404, 1005))])
    q = cv2.cvtColor(a, 40).astype(int); blue = (q[..., 0] > 86) & (q[..., 0] < 108) & (q[..., 1] > 40) & (q[..., 2] > 150); m = (cv2.morphologyEx(np.uint8(m), cv2.MORPH_OPEN, EL(11)) > 0) | (m & (blue | (YY > 960))); m &= ~(poly(BOX(1066, 900, 1080, 975), BOX(478, 645, 494, 662), BOX(506, 636, 522, 654)) & ~blue)
    a = blank(a, ((742, 1019), (888, 1010), (892, 1060), (748, 1070))); b = a.copy(); y = slice(985, 1090), slice(715, 925); b[y] = cv2.medianBlur(a[y], 5); p = np.float32(poly(((340, 1088), (640, 1084), (760, 1100), (760, 1184), (590, 1185), (480, 1178), (372, 1168)))); t = np.float32((q[..., 0] > 95) & (q[..., 0] < 112) & (q[..., 2] > 95) & (q[..., 2] < 150) & (YY > 1000) & (YY < 1184)); f = cv2.GaussianBlur(np.float32(a) * t[..., None], (0, 0), 38) / np.maximum(cv2.GaussianBlur(t, (0, 0), 38), 1e-3)[..., None]
    w = np.minimum(cv2.GaussianBlur(p, (0, 0), 9), t)[..., None]; return (b * (1 - w) + f * w).astype(np.uint8), m          # the seam the film's painting has on the cloth
def oops():
    a = F.FL2.oops(2); m = terrace(a, 1070, 268, (BOX(496, 620, 512, 690), BOX(426, 782, 512, 860), BOX(50, 950, 72, 1024), BOX(1040, 550, 1080, 600), ((0, 1060), (62, 1060), (62, 1140), (0, 1162))), None, [((130, 830), (180, 815), (420, 818), (445, 845), (478, 915), (510, 1000), (595, 890), (655, 955), (520, 1105), (470, 1095), (60, 1095), (70, 950))]); return blank(a, ((342, 1358), (670, 1376), (665, 1486), (337, 1474))), m
def two(n):
    a = F.SH.frame(n); m = sofa(a); p = (XX > 200) & (XX < 500) & (YY > 780) & (YY < 975); return a, (m | (p & (a.max(2) < 70) & sofa(F.SH.frame("l3"))) if n == "r4" else m)
def alone():
    """she by herself: he, the sofa and the wall go, the table stays"""
    a = F.SH.frame("b8"); q = cv2.cvtColor(a, 40).astype(int); m = sofa(a); green = (q[..., 0] > 48) & (q[..., 0] < 100) & (q[..., 1] > 50) & (YY < 1520); m &= ~(cv2.dilate(np.uint8(green), EL(3)) > 0); m &= ~poly(((0, 0), (640, 0), (640, 860), (608, 905), (590, 960), (575, 1086), (569, 1199), (588, 1338), (579, 1438), (598, 1456), (640, 1456), (640, 1516), (0, 1516)), BOX(1006, 1100, 1080, 1160), BOX(1040, 1498, 1080, 1516)); m &= ~((YY > 1505) & (YY < 1532) & (XX < 592) & (a.max(2) < 75)); m[1108:1165, 982:] = 0; m[1100:1118, 989:997] = 1; m[cv2.ellipse(np.zeros((H, W), np.uint8), (993, 1137), (11, 24), 0, 0, 360, 1, -1) > 0] = 1; m &= ~(green & (YY < 1200)); m = cv2.medianBlur(np.uint8(m), 9) > 0; a = a.copy(); a[1512:, 1055:] = a[1512:, 1054:1055]; m[1524:] = 1; m &= ~((q[..., 0] > 30) & (q[..., 0] < 100) & (q[..., 1] > 40) & (XX > 950) & (YY > 1090) & (YY < 1140)); m = comps(cv2.morphologyEx(np.uint8(m), cv2.MORPH_OPEN, EL(5)), 200)
    a[1518:1540, :640] = a[1541:1542, :640]; a[1518:, :330] = a[1518:, 660:330:-1]; a[1514:1518, :640] = (18, 12, 28); m[1500:1514, :560] = 0; m[1514:, :640] = 1;  e = cv2.GaussianBlur(np.float32(m & ~(cv2.erode(np.uint8(m), EL(11)) > 0) & (YY < 1512) & ~((XX > 975) & (YY > 1080) & (YY < 1170))), (0, 0), .8)[..., None]; a = (a * (1 - e) + np.float32((18, 12, 28)) * e).astype(np.uint8); z = np.zeros((H, W), np.uint8); cv2.line(z, (993, 1104), (993, 1124), 1, 5); a[z > 0] = (18, 12, 28); m |= z > 0; return a, m          # her own ink line all round, where the sofa had it
D = (58, 66, 196), (52, 60, 54)
P, B, O, R = ((120, 52, 92), (60, 50, 62)), ((150, 82, 34), (60, 52, 40)), ((92, 142, 238), (40, 44, 16)), ((105, 48, 120), (52, 46, 66))
SETS = {"1A": (cry, D, True, (800, 650, 690, 960), ("I STAYED", "CALM."), 226, 440), "1B": (oops, P, False, (1080, 540, 500, 930), ("OOPS.",), 330, 510), "1C": (lambda: two("r4"), B, False, (985, 574, 1000, 1040), ("IS THAT", "TRUE?"), 236, 440),
        "2A": (lambda: two("l3"), R, False, (985, 574, 1000, 1040), ("DO YOU", "LOVE HIM?"), 194, 440), "2B": (lambda: two("w5"), P, False, (965, 590, 1000, 1015), ("AGAIN.",), 310, 500), "2C": (alone, B, False, (700, 800, 1000, 1010), ("I FORGIVE", "HER."), 206, 430)}
def cover(n): f, (c, l), rays, cam, T, size, y = SETS[n]; a, m = f(); return title(put(wall(c, l, rays), a, m, *cam), T, size, y)
def feed(im): return cv2.resize(cv2.resize(im, (120, 213), interpolation=cv2.INTER_AREA), (240, 426), interpolation=cv2.INTER_NEAREST)
def checks(im):
    o = im.copy(); o[:240] = (255, 0, 255); o[1670:] = (0, 0, 255); o[760:1720, 940:] = (0, 140, 255); s = np.full((960, 1410, 3), 245, np.uint8); s[:, :540] = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); s[:, 550:1090] = cv2.resize(cv2.addWeighted(o, .3, im, .7, 0), (540, 960), interpolation=cv2.INTER_AREA); s[20:446, 1130:1370] = feed(im); s[480:936, 1080 + 10:1080 + 10 + 320] = cv2.resize(im[240:1680], (320, 456), interpolation=cv2.INTER_AREA); return s
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in PICK: im = cover(n); cv2.imwrite(OUT + "/cover_%s_v1.png" % n, im); cv2.imwrite(OUT + "/cover_%s_v1_checks.png" % n, checks(im))
