"""The Next Table, order T1: the work frame for Gemini. Mike and Suzan (cut from his dinner picture) at a small round table on E03's evening terrace.
python3 work_t1.py OUT_DIR   -> T1_work.png, the empty terrace terrace_empty.png, the cut couple's check on magenta"""
import math, os, sys
import cv2, cairo, numpy as np
sys.path.insert(0, os.path.join(os.environ.get("UPTIMEZ", "/home/claude/uz"), "src")); import cain_gags as G          # a checkout of DITreneris/uptimez: put() only
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(HERE, "..", "..", ".."); W, H = 1080, 1920
E3 = os.path.join(S2, "episodes", "03-the-terrace"); DIN = os.path.join(S2, "episodes", "inserts", "word-of-mouth", "gemini_cain", "cain_dinner_16x9.jpg")
INK = (.11, .09, .16)


def draw(im, f):
    a = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, im.shape[1], im.shape[0]); c = cairo.Context(s); c.set_line_join(1); c.set_line_cap(1); f(c); s.flush(); return a[..., :3].copy()


def rgb(h): return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def terrace():
    """E03's evening terrace with nobody and no table: sky and lights from his painting, wall, rail and floor rebuilt in its own colours"""
    a = cv2.resize(cv2.imread(os.path.join(E3, "set_gemini", "4_fight", "sofia_leaves_clean.jpg")), (W, H), interpolation=cv2.INTER_AREA); b = a.copy()
    col = np.median(a[:, 4:26].astype(np.float32), 1); y0, fl = 408, 888
    b[:y0] = cv2.resize(cv2.imread(os.path.join(E3, "set_gemini", "2_three", "take2_picked.jpg")), (W, H), interpolation=cv2.INTER_AREA)[:y0]                # his other picture has nobody up there
    wall = np.linspace(0, 1, fl - y0)[:, None] * (np.float32(col[840:870].mean(0)) - col[440:470].mean(0)) + col[440:470].mean(0)
    b[y0:fl] = wall[:, None].astype(np.uint8); f0, f1 = np.median(a[1000:1040, 1040:1078].reshape(-1, 3), 0), np.median(a[1880:1910, 500:900].reshape(-1, 3), 0)
    b[fl:] = (np.linspace(0, 1, H - fl)[:, None] * (f1 - f0) + f0)[:, None].astype(np.uint8)

    def f(c):
        def line(x0, y0_, x1, y1, w, al=1.): c.move_to(x0, y0_); c.line_to(x1, y1); c.set_source_rgba(*INK, al); c.set_line_width(w); c.stroke()
        c.rectangle(0, 486, W, 402); c.set_source_rgba(.17, .11, .27, .42); c.fill()
        for x, y in ((60, 560), (60, 690), (190, 640), (330, 560), (330, 690), (470, 625), (610, 560), (610, 700), (760, 640), (890, 560), (890, 690), (1010, 640)): c.rectangle(x, y, 42, 34); c.set_source_rgb(*rgb("F0C878")); c.fill()
        line(-5, 528, W + 5, 528, 6); line(-5, 546, W + 5, 546, 4); line(-5, 888, W + 5, 888, 7)
        c.move_to(-5, 575)
        for i in range(4): c.curve_to(-5 + i * 275 + 90, 600, -5 + i * 275 + 185, 600, -5 + (i + 1) * 275, 575)
        c.set_source_rgb(.36, .28, .20); c.set_line_width(4); c.stroke()
        for i in range(12):
            x = 40 + i * 92; c.arc(x, 590, 8, 0, 7); c.set_source_rgb(1, .92, .66); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke()
        for x0, x1 in ((380, 212), (650, 640), (930, 1090)): line(x0, 890, x1, H, 3, .22)
        for y in (1060, 1320, 1720): line(0, y, W, y, 3, .22)
    return draw(b, f)


SUZ = [(1100,106),(1180,118),(1250,170),(1278,240),(1276,330),(1300,420),(1302,515),(1262,560),(1238,600),(1262,650),(1310,715),(1385,742),(1470,770),(1560,770),(1582,812),(1545,822),(1440,800),(1420,850),(1360,850),(1290,842),(1190,850),(1100,850),(1500,1000),(1490,1100),(1420,1120),(1470,1240),(1530,1310),(1625,1395),(1600,1420),(1480,1418),(1425,1400),(1432,1318),(1398,1238),(1352,1168),(1316,1190),(1290,1370),(1300,1412),(1232,1412),(1228,1380),(1238,1240),(1135,1240),(1128,1130),(1000,1090),(900,1010),(872,940),(884,880),(930,800),(930,640),(930,602),(890,560),(864,490),(900,440),(878,400),(890,330),(930,240),(990,150)]
MIK = [(1770,215),(1722,190),(1722,140),(1770,95),(1880,74),(2000,86),(2090,150),(2122,230),(2112,310),(2090,380),(2055,400),(2050,440),(2200,520),(2215,640),(2236,780),(2232,830),(2060,838),(2020,826),(1940,838),(1868,826),(1850,806),(1740,806),(1712,740),(1745,640),(1800,540),(1920,496),(1885,480),(1850,400),(1836,300),(1846,220)]


def cutout(im, pts, grow=9):
    """the person inside a hand-traced outline; the edge itself found by GrabCut in a band round it"""
    m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(pts)], 255); k = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2)
    g = np.full(m.shape, cv2.GC_BGD, np.uint8); g[cv2.dilate(m, k(grow)) > 0] = cv2.GC_PR_BGD; g[m > 0] = cv2.GC_PR_FGD; g[cv2.erode(m, k(grow + 3)) > 0] = cv2.GC_FGD
    cv2.grabCut(im, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK); q = np.uint8((g == 1) | (g == 3)) * 255; q = cv2.morphologyEx(cv2.morphologyEx(q, cv2.MORPH_CLOSE, k(3)), cv2.MORPH_OPEN, k(3)); return cv2.GaussianBlur(q, (0, 0), 1.)


K = .74; SHIFT = -170                                                     # his picture -> ours; Mike sits nearer than in the restaurant
def place(bg, im, m, dx, x0=742, y0=100, top=452):
    M = np.float32([[K, 0, 18 + (dx - x0) * K], [0, K, top - y0 * K]]); a = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_AREA)[..., None] / 255.; p = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA); return (bg * (1 - a) + p * a).astype(np.uint8)
def P(x, y, dx=0): return 18 + (x + dx - 742) * K, 452 + (y - 100) * K


def chairs(c):
    for x, y in (P(905, 590), P(2085, 590, SHIFT)):
        c.new_path(); r = 34; w, h = 190, 330; x -= 60
        for ax, ay, a0 in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)): c.arc(ax, ay, r, math.radians(a0), math.radians(a0 + 90))
        c.close_path(); c.set_source_rgb(*rgb("77689B")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()


CX, CY, RX, RY = 560, 1015, 392, 88
def table(c):
    def ell(rx, ry, y=CY): c.save(); c.translate(CX, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    for x, y1 in ((CX - 215, 1452), (CX + 318, 1410), (CX, 1500)):         # three thin legs; the right one does not reach the floor: it is the short one
        c.move_to(x, CY + 60); c.line_to(x, y1); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke(); c.move_to(x, CY + 60); c.line_to(x, y1); c.set_source_rgb(.47, .45, .55); c.set_line_width(22); c.stroke()
    c.new_path(); c.move_to(CX - RX, CY); n = 7; d = 105
    pts = [(CX - RX * math.cos(math.pi * i / n), CY + d + RY * math.sin(math.pi * i / n)) for i in range(n + 1)]; c.line_to(*pts[0])
    for a, b in zip(pts, pts[1:]): c.curve_to(a[0] + 10, a[1] + 26, b[0] - 10, b[1] + 26, *b)
    c.line_to(CX + RX, CY); c.close_path(); c.set_source_rgb(*rgb("3B5069")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for x, y in pts[1:-1]: c.move_to(x, y - d + 14); c.line_to(x, y - 8); c.set_source_rgba(*INK, .45); c.set_line_width(4); c.stroke()
    ell(RX, RY); c.set_source_rgb(*rgb("4C6B85")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()


def glass(c, x, y, k=1.):
    c.save(); c.translate(x, y); c.scale(k, k); c.set_line_width(5)
    c.save(); c.scale(1, .32); c.arc(0, 0, 32, 0, 7); c.restore(); c.set_source_rgb(.90, .92, .95); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.rectangle(-4, -62, 8, 62); c.set_source_rgb(.90, .92, .95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.5); c.stroke()
    def bowl(t): c.move_to(-34, t); c.curve_to(-38, -84, -24, -62, 0, -62); c.curve_to(24, -62, 38, -84, 34, t); c.close_path()
    bowl(-140); c.set_source_rgba(.80, .88, .95, .75); c.fill(); bowl(-106); c.set_source_rgb(.46, .06, .20); c.fill(); bowl(-140); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()


def candle(c, x, y):
    c.rectangle(x - 34, y - 74, 68, 74); c.set_source_rgb(.62, .68, .78); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.rectangle(x - 26, y - 40, 52, 34); c.set_source_rgb(.98, .93, .78); c.fill()
    c.move_to(x, y - 66); c.curve_to(x + 12, y - 50, x + 7, y - 40, x, y - 40); c.curve_to(x - 7, y - 40, x - 12, y - 50, x, y - 66); c.set_source_rgb(1, .74, .25); c.fill()


HS = [(1150,770),(1310,715),(1385,742),(1480,772),(1560,768),(1584,815),(1545,824),(1425,806),(1420,852),(1360,852),(1290,843),(1190,852),(1040,848),(960,700),(1000,640),(1100,770)]
HM = [(1712,730),(1745,640),(1850,640),(1870,735),(2040,765),(2130,640),(2215,640),(2236,780),(2232,832),(2060,840),(2020,828),(1940,840),(1868,828),(1850,808),(1740,808)]


def his_legs(im):
    """whole legs and shoes from his own turn sheet (turn_08, three-quarter to the left), from the knee down; the tablecloth covers the cut"""
    q = cv2.imread(os.path.join(S2, "characters", "politician", "turn_08.png"), cv2.IMREAD_UNCHANGED).copy(); q[:560] = 0; v = q[..., :3].astype(int); w = np.uint8((v.min(2) > 175) & (np.ptp(v, 2) < 45)) * 255                      # the sheet's paper left between the legs
    q[..., 3][cv2.dilate(w, np.ones((3, 3), np.uint8)) > 0] = 0; return G.put(im, q, 1.72, 778, 1462, 320, 728)


def main(out):
    os.makedirs(out, exist_ok=True); d = cv2.imread(DIN); bg = terrace(); cv2.imwrite(os.path.join(out, "terrace_empty.png"), bg)
    cv2.fillPoly(hand := d.copy(), [np.int32([(1420,752),(1475,762),(1540,770),(1548,820),(1420,806)])], tuple(int(v) for v in d[800, 1340])); [cv2.line(hand, p, q, (20, 28, 40), 7, cv2.LINE_AA) for p, q in (((1420, 752), (1540, 768)), ((1420, 806), (1545, 822)))]
    cv2.fillPoly(d, [np.int32([(1726,736),(1846,740),(1846,804),(1744,804)])], tuple(int(v) for v in d[700, 1800])); cv2.line(d, (1738, 804), (1846, 806), (40, 20, 20), 7, cv2.LINE_AA); cv2.rectangle(d, (1838, 742), (1858, 800), (240, 240, 245), -1)   # the restaurant's candle off his sleeve
    s, m = cutout(hand, SUZ), cutout(d, MIK)
    mg = np.full((H, W, 3), (255, 0, 255), np.uint8); cv2.imwrite(os.path.join(out, "cut_check.png"), place(place(his_legs(mg), hand, s, 0), d, m, SHIFT))
    im = draw(bg, chairs); im = G.put(im, cv2.imread(os.path.join(HERE, "art", "bag_closed.png"), cv2.IMREAD_UNCHANGED), .24, 945, 1396, 600, 800); im = his_legs(im); im = place(im, d, m, SHIFT); im = place(im, hand, s, 0)
    f = np.zeros_like(s); cv2.fillPoly(f, [np.int32([(1424,1322),(1530,1306),(1630,1390),(1612,1426),(1480,1424),(1420,1404)])], 255); im = place(im, hand, np.minimum(f, s), -196, top=452 + 74 * K)   # his picture cuts her other shoe: the whole one again
    im = draw(im, table)
    for pts, k, dx, src in ((HS, s, 0, hand), (HM, m, SHIFT, d)):                         # the arms and hands lie on the new top
        a = np.zeros_like(k); cv2.fillPoly(a, [np.int32(pts)], 255); im = place(im, src, np.minimum(k, a), dx)
    im = draw(im, lambda c: (candle(c, 560, 1076), glass(c, 392, 1082, .78), glass(c, 730, 1084, .78)))
    cv2.imwrite(os.path.join(out, "T1_work.png"), im); cv2.imwrite(os.path.join(out, "see.jpg"), np.hstack([im, cv2.imread(os.path.join(out, "cut_check.png")), bg]))


if __name__ == "__main__":
    main(sys.argv[1])
