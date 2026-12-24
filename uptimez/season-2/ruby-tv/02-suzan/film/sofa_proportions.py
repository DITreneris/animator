"""44a v2: the women of his take, slimmer matching armchairs, a smaller suitcase, the studio's own floor. A work frame for Gemini."""
from paths import *
from ruby_tv_1_2_boards_v5 import *
I = cv2.imread(GEM + '44a_first_too_big.jpg'); print(I.shape); I = cv2.resize(I, (1449, 2576), interpolation=cv2.INTER_CUBIC)
RU = [(20,1180),(40,1000),(70,920),(150,840),(330,818),(450,840),(505,900),(515,980),(495,1100),(502,1190),(480,1210),(455,1180),(400,1240),(440,1265),(470,1330),(502,1495),(490,1520),(440,1590),(455,1630),(585,1675),(600,1720),(595,1800),(565,2030),(600,2090),(645,2140),(640,2158),(580,2184),(540,2184),(440,2150),(430,2060),(450,2030),(412,1850),(405,1792),(205,1750),(188,1630),(175,1600),(130,1535),(103,1490),(120,1390),(60,1392),(20,1340),(35,1250)]
SU = [(845,1160),(880,1080),(845,1000),(878,860),(960,730),(1070,676),(1150,708),(1250,760),(1295,900),(1350,1040),(1330,1120),(1367,1160),(1340,1195),(1337,1290),(1300,1328),(1312,1400),(1307,1500),(1255,1540),(1110,1592),(1152,1600),(1132,1735),(1000,1775),(962,1755),(968,1830),(905,2060),(922,2110),(908,2183),(885,2190),(800,2220),(768,2195),(688,2195),(686,2172),(760,2060),(780,2040),(752,1830),(752,1690),(765,1640),(930,1550),(955,1492),(760,1522),(690,1562),(620,1568),(608,1530),(660,1478),(740,1463),(880,1400),(940,1230),(900,1275),(880,1180)]
BA = [(1290,1530),(1380,1510),(1402,1530),(1392,1745),(1418,1765),(1400,2165),(1395,2205),(1360,2210),(1296,2255),(1270,2275),(1248,2230),(1170,2250),(1130,2235),(1095,2140),(1098,1900),(1128,1790),(1240,1722),(1310,1730),(1310,1590)]


def seg(poly, band=13, white=0):
    m = np.zeros(I.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(poly)], 1); k = lambda n: cv2.getStructuringElement(2, (n, n)); big, sm = cv2.dilate(m, k(2 * band + 1)), cv2.erode(m, k(2 * band + 1))
    g = np.full(m.shape, cv2.GC_BGD, np.uint8); g[big > 0] = cv2.GC_PR_BGD; g[m > 0] = cv2.GC_PR_FGD; g[sm > 0] = cv2.GC_FGD
    ys, xs = np.nonzero(big); y0, y1, x0, x1 = max(ys.min() - 40, 0), ys.max() + 40, max(xs.min() - 40, 0), min(xs.max() + 40, 1449); q = g[y0:y1, x0:x1].copy(); cv2.grabCut(I[y0:y1, x0:x1], q, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    a = np.zeros(m.shape, np.uint8); a[y0:y1, x0:x1] = np.where((q == 1) | (q == 3), 255, 0); a = cv2.medianBlur(a, 7); _, lab, st, _ = cv2.connectedComponentsWithStats(a); a = np.where(lab == 1 + np.argmax(st[1:, 4]), 255, 0).astype(np.uint8)
    if white:                                                            # the old chair's cream between hair, ankles, handle
        h = cv2.cvtColor(I, cv2.COLOR_BGR2HSV); w = ((h[..., 1] < 48) & (h[..., 2] > 196)).astype(np.uint8); w[:white] = 0; w = cv2.dilate(cv2.morphologyEx(w, cv2.MORPH_OPEN, k(3)), k(5)); a[w > 0] = 0
        _, lab, st, _ = cv2.connectedComponentsWithStats(a); a = np.where(lab == 1 + np.argmax(st[1:, 4]), 255, 0).astype(np.uint8)
    return np.dstack([I, cv2.GaussianBlur(cv2.erode(a, k(3)), (3, 3), 0)])



UN = 1363 / 478.                                       # one sheet unit (Ruby seated = 478 units, head to shoe) in pixels of his take
CRM, CR2, CR3, WOOD, LN = (.98, .95, .87), (.93, .88, .78), (.86, .80, .69), (.55, .36, .25), (.24, .17, .12)
def pl(c, p, col, r=9, lw=3.2):
    """a polygon with rounded corners"""
    n = len(p); c.new_path()
    for i in range(n):
        a, b, d = p[i - 1], p[i], p[(i + 1) % n]; q = lambda u, v, rr: (u[0] + (v[0] - u[0]) * min(.5, rr / max(1e-6, math.dist(u, v))), u[1] + (v[1] - u[1]) * min(.5, rr / max(1e-6, math.dist(u, v))))
        s_, e_ = q(b, a, r), q(b, d, r); (c.line_to if i else c.move_to)(*s_); c.curve_to(*b, *b, *e_)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*LN); c.set_line_width(lw); c.stroke()


def chair_front(c, f=1., arm=1.):
    """the T sheet's club armchair, front. f = width against the canon, arm = arm thickness. Origin: middle of the seat's top, units of the sheet."""
    h, a = 166 * f, 62 * arm; i = h - a
    for x in (-h + 32, h - 32): pl(c, [(x - 9, 78), (x + 9, 78), (x + 6, 144), (x - 8, 144)], WOOD, 3)
    pl(c, [(-h * .71, -138), (h * .71, -138), (h * .71, 40), (-h * .71, 40)], CRM, 22); pl(c, [(-h + 6, 40), (h - 6, 40), (h - 16, 104), (-h + 16, 104)], CR2, 14); pl(c, [(-i, 0), (i, 0), (i, 62), (-i, 62)], CR2, 12)
    for g in (-1, 1): pl(c, [(g * h, -52), (g * i, -58), (g * (i - 2), 64), (g * (i + 6), 98), (g * (h - 15), 100)], CRM, 20)


def chair_34(c, layer, f=1., arm=1.):
    """the T sheet's three-quarter view, turned right. layer 0 = behind the sitter, 1 = the near arm in front. Origin: middle of the cushion's top."""
    L, R_ = -224 * f, 134 * f; a = 136 * f * arm; n = L + a; far = 48 * arm
    if layer == 0:
        for x, y in ((L + 38, 84), (R_ - 40, 100)): pl(c, [(x - 9, y - 26), (x + 9, y - 26), (x + 6, y + 40), (x - 9, y + 40)], WOOD, 3)
        pl(c, [(L + 20, -142), (R_ - 108 * f, -146), (R_ - 104 * f, 20), (L + 24, 20)], CR2, 20); pl(c, [(L + 40, -142), (R_ - 108 * f, -146), (R_ - 104 * f, 20), (L + 44, 20)], CRM, 18)
        pl(c, [(R_ - 112 * f, -70), (R_, -58), (R_ - 20, 84), (R_ - far - 8, 92), (R_ - far - 14, -30)], CR3, 16); pl(c, [(n - 14, 46), (R_ - far + 6, 40), (R_ - 24, 88), (n - 14, 104)], CR2, 8); pl(c, [(n - 14, 6), (R_ - far - 2, -6), (R_ - far - 2, 46), (n - 14, 56)], CRM, 9)
    else:
        x = n - 22; pl(c, [(x - 9, 80), (x + 9, 80), (x + 5, 144), (x - 9, 144)], WOOD, 3); pl(c, [(L, -58), (L + 14, -64), (n - 36, -54), (n - 24, 102), (L + 26, 76), (L + 12, 62)], CR3, 14); pl(c, [(n - 44, -56), (n - 4, -48), (n - 2, 84), (n - 26, 104)], CRM, 16)


def chair_side(c, f=1.):
    for x in (-90 * f, 78 * f): pl(c, [(x - 9, 78), (x + 9, 78), (x + 6, 144), (x - 8, 144)], WOOD, 3)
    pl(c, [(-116 * f, -138), (-62 * f, -138), (-40 * f, 20), (-108 * f, 20)], CRM, 22); pl(c, [(-112 * f, -46), (104 * f, -46), (106 * f, 100), (-98 * f, 104)], CR3, 14)


def at(c, x, y, s, fn, flip=1): c.save(); c.translate(x, y); c.scale(s * flip, s); fn(c); c.restore()


R, S = seg(RU, white=1660), seg(SU, white=1180); bag = trim(seg(BA, white=1))
RSEAT, SSEAT = (330, 1742), (985, 1757)                 # the middle of each seat in his take


def sit(im, who, sx, sy, k, rel, f, arm, flip, mask=None):
    """a woman (rel = her size) in the chair (its size never changes); k = pixels of the shot per pixel of his take."""
    u = UN * k; r, (px, py) = (R, RSEAT) if who == "R" else (S, SSEAT); z = k * rel; d = 0 if who == 'R' else (440 - 460 * rel) * k; im = ink(im, lambda c: at(c, sx, sy, u, lambda c: chair_34(c, 0, f, arm), flip))
    M = np.float32([[z, 0, sx - px * z + (5 if flip > 0 else 9) * u], [0, z, sy - py * z + 12 * u + d]]); w = cv2.warpAffine(r, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA); a = w[..., 3:] / 255.; im = (im * (1 - a) + w[..., :3] * a).astype(np.uint8)
    return ink(im, lambda c: at(c, sx, sy, u, lambda c: chair_34(c, 1, f, arm), flip))


def room():
    im = cv2.resize(STUDIO[520:1220, 150:544], (W, H), interpolation=cv2.INTER_CUBIC)
    return ink(im, lambda c: (c.rectangle(0, 1000, W, 260), c.set_source_rgb(.89, .82, .71), c.fill(), c.rectangle(0, 992, W, 14), c.set_source_rgb(*GOLD), c.fill(), c.rectangle(0, 1230, W, 700), c.set_source_rgb(*RED), c.fill(), c.rectangle(0, 1218, W, 14), c.set_source_rgb(*GOLD), c.fill()))


def shot(rel=.88, f=.76, arm=.75, k=.63, sy=1230):
    u = UN * k; im = room(); X = (282, 735); im = ink(im, lambda c: [(c.save(), c.translate(x, sy + 142 * u), c.scale(1, .13), c.arc(0, 0, 235, 0, 7), c.restore(), c.set_source_rgba(.28, 0, .05, .5), c.fill()) for x in (X[0] - 20, X[1] + 20)])
    im = sit(im, "R", X[0], sy, k, 1, f, arm, 1); im = sit(im, "S", X[1], sy, k, rel, f, arm, -1); g = cv2.resize(bag, None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA); return put(im, g, 1, 1000, sy + 168 * u - g.shape[0])


def lab(c, t, x, y, z=30, col=(.15, .13, .12), bold=True, mid=True): text(c, t, x, y, z, col, "Inter", bold, mid=mid)


def size_sheet():
    P = 700; im = np.full((1010, 3 * P + 40, 3), 250, np.uint8); k, u = .43, UN * .43; sy = 760; out = []
    for i, (rel, t, d) in enumerate(((1., "A. Now: 100 %", "%s"), (.94, "B. 94 %", "%s"), (.88, "C. 88 %", "%s"))):
        x0 = 20 + i * P; im = ink(im, lambda c: (c.rectangle(x0 + 6, 96, P - 12, 890), c.set_source_rgb(.90, .90, .92), c.fill()))
        im = sit(im, "R", x0 + 208, sy, k, 1, .76, .75, 1); im = sit(im, "S", x0 + 492, sy, k, rel, .76, .75, -1); y1 = sy + 12 * u - 924 * k; y2 = sy + 12 * u + (440 - 460 * rel) * k - 1081 * k * rel; pc = round(100 * (y1 - y2) / (1364 * k)); out.append(pc)
        def f(c):
            for y, a, b, col in ((y1, 20, P - 20, (.72, .1, .15)), (y2, 300, P - 20, (.05, .45, .35))): c.set_dash([12, 9]); c.move_to(x0 + a, y); c.line_to(x0 + b, y); c.set_source_rgb(*col); c.set_line_width(4); c.stroke(); c.set_dash([])
            c.move_to(x0 + 20, sy + 12 * u + 446 * k); c.line_to(x0 + P - 20, sy + 12 * u + 446 * k); c.set_source_rgb(.3, .3, .3); c.set_line_width(4); c.stroke(); lab(c, t, x0 + P / 2, 150, 44); lab(c, "Suzan sits %d %% higher than Ruby" % pc if pc > 0 else "Heads level, like Ruby and Pam in the canon", x0 + P / 2, 194, 25, bold=False)
        im = ink(im, f)
    im = ink(im, lambda c: lab(c, "Ruby and Suzan: size comparison. Red line = Ruby's head, green line = Suzan's. Same chairs, same floor.", 30, 60, 30, mid=False)); print("Suzan above Ruby, % of her seated height:", out); cv2.imwrite('Ruby_Suzan_size_sheet.png', im)


def chair_sheet():
    im = np.full((1980, 2200, 3), 250, np.uint8); s = 1.12
    def f(c):
        lab(c, "Ruby's studio armchair: the canon model, two sizes", 30, 66, 40, mid=False)
        for j, (fw, ar, t) in enumerate(((1., 1., "CANON: Ruby's own sheet"), (.76, .75, "SLIM: 24 % narrower, arms 25 % thinner"))):
            y = 370 + j * 430; c.rectangle(20, y - 260, 1560, 416); c.set_source_rgb(.90, .90, .92); c.fill(); lab(c, t, 44, y - 218, 32, mid=False)
            at(c, 236, y, s, lambda c: chair_front(c, fw, ar)); at(c, 690, y, s, lambda c: (chair_34(c, 0, fw, ar), chair_34(c, 1, fw, ar))); at(c, 1010, y, s, lambda c: chair_side(c, .5 + fw / 2))
            wd = 332 * fw * s; c.move_to(236 - wd / 2, y - 172); c.line_to(236 + wd / 2, y - 172); c.set_source_rgb(.72, .1, .15); c.set_line_width(4); c.stroke(); lab(c, "%d %% of Ruby's seated height" % round(100 * 332 * fw / 478), 236, y - 184, 24, (.72, .1, .15))
            c.push_group(); at(c, 1402, y, s, lambda c: (chair_34(c, 0, fw, ar), chair_34(c, 1, fw, ar))); m = c.pop_group(); c.set_source_rgb(.1, .1, .1); c.mask(m); lab(c, "silhouette", 1402, y - 184, 24, bold=False)
    im = ink(im, f); a = shot(f=1., arm=1., k=.50); b = shot(); hh = 960
    for x, q, t in ((1620, cv2.resize(b, (540, hh), interpolation=3), "In the shot (540 px)"),): im[110:110 + hh, x:x + 540] = q; im = ink(im, lambda c: lab(c, t, x + 270, 1110, 28))
    for x, q, t in ((60, sit2(1., 1.), "Canon chair: she sinks in it, two do not fit"), (800, sit2(.76, .75), "Slim chair: both fit, hands on the arms")): im[1090:1090 + 800, x:x + 700] = q; im = ink(im, lambda c: lab(c, t, x + 350, 1940, 28))
    q = cv2.resize(b, (270, 480), interpolation=3); im[1200:1680, 1755:2025] = q; im = ink(im, lambda c: lab(c, "Phone size (270 px)", 1890, 1722, 28)); cv2.imwrite('Studio_armchair_sheet.png', im)


def sit2(f, arm):
    q = np.full((800, 700, 3), 230, np.uint8); q = sit(q, "R", 185, 530, .42, 1, f, arm, 1); return sit(q, "S", 500, 530, .42, .88, f, arm, -1)


if __name__ == "__main__":
    size_sheet(); chair_sheet(); cv2.imwrite('order_44/44a_sofa_work.png', shot())
