"""A clean key of Father counting money for Tomas to multiply (22 Dec): his approved cell A5 redrawn sharp, the rig's own head, a flat magenta ground.  python3 blp_3_dadkey.py <canon> <out.png>"""
import sys
CAN, DST = sys.argv[1], sys.argv[2]; sys.argv = [sys.argv[0], CAN, "lib", ""]
import blp_lift as L, blp_two as W, dh_cast, kit, cairo, cv2, numpy as np
N = 2048; K = N / 1000                                                                       # the cell's 900 units with air round them
g0 = cv2.imread(CAN + "/the-blueprint/rough_work/pic_hands/father_gemini/library_v1/father_library_A_business.png")[317:623, 4:310]
S = 1840; g = cv2.resize(g0, (S, S), interpolation=cv2.INTER_LANCZOS4)
for _ in range(3): g = cv2.bilateralFilter(g, 11, 38, 9)
u = S / 900 * 314 / 306; off = 4 * 900 / 314
PAL = [(237, 194, 166), (122, 16, 34), (76, 7, 22), (38, 26, 22), (222, 173, 58), (158, 180, 122), (180, 197, 144), (138, 160, 104), (196, 38, 28)]      # the drawing's own colours, one each
C = np.array(PAL, np.uint8)[:, ::-1]; LC = cv2.cvtColor(C[None], cv2.COLOR_BGR2LAB)[0].astype(np.float32); G = cv2.cvtColor(g, cv2.COLOR_BGR2LAB).astype(np.float32)
B = np.stack([cv2.GaussianBlur(((G - q) ** 2).sum(2), (0, 0), 3.4) for q in LC]); yy, xx = np.mgrid[0:S, 0:S] / u + off; box = lambda x0, y0, x1, y1: (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1)
bills = np.zeros((S, S), np.uint8); cv2.fillPoly(bills, [np.array([[int((x - off) * u), int((y - off) * u)] for x, y in ((426, 578), (550, 560), (566, 640), (660, 645), (668, 690), (640, 733), (500, 733), (462, 770), (446, 812), (390, 830), (380, 652), (380, 625), (417, 623))], np.int32)], 1); bills = bills > 0
ring = box(540, 830, 620, 900); chain = box(405, 450, 530, 560) & ~box(436, 440, 492, 482); far = 1e9                      # each colour only where it belongs
for i, ok in ((1, ~bills & ~chain & ~ring), (2, ~bills & ~chain & ~ring), (4, chain | ring), (5, bills), (6, bills), (7, bills), (8, ring)): B[i][~ok] = far
lab = B.argmin(0).astype(np.uint8)
for _ in range(2): lab = cv2.medianBlur(lab, 9)
n_, l_, t_, _ = cv2.connectedComponentsWithStats((lab == 3).astype(np.uint8))
for i in range(1, n_):
    if t_[i][4] < 3000 and bills[l_ == i].mean() > .8: lab[l_ == i] = 7
flat = cv2.GaussianBlur(C[lab].astype(np.uint8), (0, 0), 1.3)
m = np.zeros((S + 2, S + 2), np.uint8)
for p in ((30, 30), (S - 30, 30), (30, S // 2), (S - 30, S // 2)): cv2.floodFill(g.copy(), m, p, 0, (5,) * 3, (5,) * 3, 4 | (1 << 8) | cv2.FLOODFILL_MASK_ONLY)
a = 1 - m[1:-1, 1:-1]; u = S / 900 * 314 / 306; off = 4 * 900 / 314
pt = lambda P: np.array([[int((x - off) * u), int((y - off) * u)] for x, y in P], np.int32)
cv2.fillPoly(a, [pt([(225, 0), (225, 352), (300, 356), (345, 425), (463, 460), (582, 425), (628, 356), (700, 352), (700, 0)])], 0); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((15, 15), np.uint8))
n, l, st, _ = cv2.connectedComponentsWithStats(a, connectivity=4); a = cv2.erode((l == 1 + st[1:, 4].argmax()).astype(np.uint8), np.ones((9, 9), np.uint8)); a[-12:] = 0
al = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.6)[..., None]
s = cairo.ImageSurface(cairo.FORMAT_RGB24, N, N); c = cairo.Context(s); c.set_source_rgb(1, 0, 1); c.paint()
kk = N / 900 * .985; ox, oy = N / 2 - 463 * kk, N - 880 * kk                                  # a unit of the cell in this picture; the coat runs off the bottom edge
sc = 97 / .86 / 448; hs = kk / (97 / 448) * .86                                              # the rig's scale at which its head is the cell's
head = cairo.ImageSurface(cairo.FORMAT_ARGB32, N, N); hc = cairo.Context(head); dh_cast.LOOK_GAIN[0] = 6.5; dh_cast.FATHER_LID[0] = 6.5; X, F = 463 * kk + ox, 455 * kk + oy + 252 * hs
dh_cast.father(kit.Ctx(hc, 0), X, F, hs, face="hard", look=(.05, 1)); head.flush()
h = np.ndarray((N, N, 4), np.uint8, head.get_data()).copy(); J = np.array([(470, 60), (470, 790), (556, 792), (630, 880), (722, 950), (818, 992), (917, 1012), (1015, 994), (1112, 1006), (1216, 956), (1296, 890), (1362, 776), (1392, 780), (1440, 766), (1450, 60)]) * 1.06 + [0, 13 * kk]
q = np.zeros((N, N), np.uint8); cv2.fillPoly(q, [J.astype(np.int32)], 1); h[q == 0] = 0                                  # his head only, down to the jaw
o = np.ascontiguousarray(np.dstack([(flat * al).astype(np.uint8), (al[..., 0] * 255).astype(np.uint8)])); b = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, S, S)
def body(): c.save(); c.translate(ox + off * kk, oy + off * kk); c.scale(kk / u, kk / u); c.set_source_surface(b, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
c.set_source_rgb(.72, .55, .47); c.rectangle(X - 45 * kk, 455 * kk + oy - 20 * kk, 84 * kk, 45 * kk); c.fill(); body(); hh = np.ascontiguousarray(h); c.set_source_surface(cairo.ImageSurface.create_for_data(hh, cairo.FORMAT_ARGB32, N, N), 0, 0); c.paint(); s.flush()
cv2.imwrite(DST, np.ndarray((N, N, 4), np.uint8, s.get_data())[..., :3])
