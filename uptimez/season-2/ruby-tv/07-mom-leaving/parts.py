"""Ruby TV "Mom Is Leaving": the two armchairs lifted off the empty studio, and the studio without them. Nothing generated."""
import os, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + "/"; RM = D + "../../runway/reusable/ruby-mom/"; K = 1512 / 506; INK = (24, 20, 33)
R_ = [(327,400),(345,391),(480,390),(499,402),(503,470),(503,492),(480,584),(442,592),(440,621),(427,621),(423,590),(375,582),(372,587),(361,587),(360,578),(318,573),(313,606),(302,606),(305,570),(287,490),(289,473),(302,463),(329,458)]
L_ = [(3,420),(18,406),(147,404),(152,412),(152,467),(193,480),(201,492),(189,572),(188,607),(176,607),(172,575),(86,592),(79,625),(66,625),(66,589),(33,576),(29,602),(17,602),(20,568),(2,490),(5,478)]
P = cv2.imread(RM + "studio_empty.png")
WALLC = np.median(P[1300:1390, 480:560].reshape(-1, 3), 0).astype(int); E_ = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
def chair(poly):
    """an armchair on clear ground (premultiplied), its outline drawn again all the way round"""
    m = np.zeros(P.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.array(poly) * K)], 1); g = np.zeros(m.shape, np.uint8); g[cv2.dilate(m, np.ones((9, 9), np.uint8)) > 0] = cv2.GC_PR_FGD; b = P.astype(int)
    g[(g != 0) & ((b[..., 2] - b[..., 1] > 75) & (b[..., 1] < 100) & (b[..., 2] > 110))] = cv2.GC_BGD; g[(cv2.erode(m, np.ones((31, 31), np.uint8)) > 0) & (g != 0)] = cv2.GC_FGD
    x, y, w, h = cv2.boundingRect(m); x0, y0 = max(0, x - 30), y - 30; s = (slice(y0, y + h + 30), slice(x0, x + w + 30)); gg = g[s].copy(); cv2.grabCut(P[s].copy(), gg, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    f = np.zeros(m.shape, np.uint8); f[s] = (gg == 1) | (gg == 3); f = cv2.morphologyEx(cv2.morphologyEx(f, cv2.MORPH_CLOSE, E_(9)), cv2.MORPH_OPEN, E_(17)); n, l, st, _ = cv2.connectedComponentsWithStats(f); f = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
    o = P.copy(); cs, _ = cv2.findContours(f, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c = max(cs, key=cv2.contourArea)[:, 0].astype(np.float32); q = np.concatenate([c[-9:], c, c[:9]]); c = np.stack([np.convolve(q[:, i], np.ones(9) / 9, "same")[9:-9] for i in (0, 1)], 1)
    c = np.int32(c * 16); cv2.polylines(o, [c], True, INK, 9, cv2.LINE_AA, 4); a = np.zeros(m.shape, np.uint8); cv2.fillPoly(a, [c], 255, cv2.LINE_AA, 4); cv2.polylines(a, [c], True, 255, 9, cv2.LINE_AA, 4)
    return np.dstack([(o * (a[..., None] / 255.)).astype(np.uint8), a])
def bare(*which):
    """the studio with these armchairs gone (their floor shadow too)"""
    o = P.copy(); clean = np.median(P[:, 604:616], 1).astype(np.uint8)
    for poly in which:
        a = np.array(poly) * K; x0, x1 = int(max(0, a[:, 0].min() - 12)), int(min(1512, a[:, 0].max() + 12)); x1 = min(x1, 600) if x0 < 300 else x1; x0 = max(x0, 858) if x0 > 300 else x0
        top = int(a[:, 1].min()) - 14
        for y in range(top, 1226): o[y, x0:x1] = P[top - 1, x0:x1]
        sill = np.median(P[1226:1264, 470:495], 1).astype(np.uint8); o[1226:1264, x0:x1] = WALLC; o[1226:1264, max(x0, 34):min(x1, 1478)] = sill[:, None]
        for y in range(1264, 1590): o[y, x0:x1] = clean[y] if y > 1518 else WALLC
        o[1590:1900, x0:x1] = clean[1588]; f = np.linspace(0, 1, 310)[:, None, None]; o[1590:1900, x0:x1] = (clean[1588] * (1 - f) + np.median(P[1900:1910, x0:x1], (0, 1)) * f).astype(np.uint8)
        xm = (592, 733) if x0 < 300 else (733, 866); q = o[1264:1518, xm[0]:xm[1]]; q[np.abs(q.astype(int) - WALLC).max(2) < 26] = WALLC                           # one colour of wall round the table
        t = o.copy(); w = lambda im, y, c, t_: cv2.ellipse(im, (733, y), (143, 23), 0, 0, 360, c, t_, cv2.LINE_AA)                                               # the table's end the armchair hid
        w(t, 1486, INK, 7); w(t, 1486, (72, 128, 190), -1); cv2.rectangle(t, (590, 1470), (876, 1486), (72, 128, 190), -1); [cv2.line(t, (x, 1470), (x, 1486), INK, 6) for x in (590, 876)]; w(t, 1470, INK, 7); w(t, 1470, (98, 172, 224), -1)
        z = slice(560, 602) if x0 < 300 else slice(856, 900); o[1430:1520, z] = t[1430:1520, z]
    if any(p is R_ for p in which): o[1590:1900, 762:866] = P[1590:1900, 600:704][:, ::-1]                                              # the table's round shadow, whole again
    return o
if __name__ == "__main__":
    b = bare(L_, R_); c = [chair(L_), chair(R_)]; g = np.full(P.shape, (90, 200, 90), np.uint8)
    for a in c: g = (g * (1 - a[..., 3:] / 255.) + a[..., :3]).astype(np.uint8)
    cv2.imwrite("/tmp/mom_leaving_parts.jpg", cv2.resize(np.hstack([b[1000:2000], g[1000:2000]]), (1800, 595)))
