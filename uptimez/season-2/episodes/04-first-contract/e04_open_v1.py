"""E04, the first second (Tomas 30 Dec: the phone comes to the glass and springs back): her camera fills the frame, the shutter, a huge 0 RESULTS,
the phone drops away and the man it cannot find stands behind it, waving. The last shot ends with Benny's phone coming to the glass, so the loop meets itself.
  python3 e04_open_v1.py <dir>"""
import os, sys, math, cv2, cairo, numpy as np
import e04_film_v1 as M, e04_pov_screens_v1 as PS
from e04_film_v1 import once, keys, ss, XX, YY, W, H
S = 1449 / 1080.; C0 = np.float32(PS.CORNERS) / S; NEAR = 2.9; MID = np.float32([540, 905])
SNAP, HITS, DROP = 2, 4, 9                          # drawings: the shutter, the 0, the drop

@once
def parts():
    """(the kiosk without phone and hand, 1080; the phone and hand as a layer, native)"""
    t = cv2.imread(PS.TAKE); c = PS.clean_view(t); d = (np.abs(t.astype(int) - c).max(2) > 26).astype(np.uint8); d[:, 740:] = 0; q = np.int32([C0[0], C0[1], C0[1] + C0[2] - C0[0], C0[2]] * np.float32([S])); cv2.fillConvexPoly(d, q, 1)
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, cv2.getStructuringElement(2, (15, 15))); d = cv2.morphologyEx(d, cv2.MORPH_OPEN, cv2.getStructuringElement(2, (25, 25))); m = M.solid(M.big(d)).astype(np.float32)
    def body(px): g = np.zeros(d.shape, np.uint8); cv2.fillConvexPoly(g, q, 1); return cv2.dilate(g, cv2.getStructuringElement(2, (2 * px + 1, 2 * px + 1)))
    yy, xx = np.mgrid[0:d.shape[0], 0:d.shape[1]]; full = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA); m[((yy < 1435) | ((yy < 1560) & (xx < 540))) & (body(11) == 0)] = 0; t = t.copy(); w = cv2.dilate(((body(12) > 0) & (t.min(2) > 175) & (t.max(2).astype(int) - t.min(2) < 40)).astype(np.uint8), np.ones((5, 5), np.uint8)); w = np.maximum(w, cv2.erode(body(1), np.ones((9, 9), np.uint8))); b = cv2.GaussianBlur(w.astype(np.float32), (3, 3), 0)[..., None]; t = (t * (1 - b) + np.float32([28, 20, 18]) * b).astype(np.uint8)
    m = np.clip((cv2.GaussianBlur(m, (0, 0), 2.2) - .5) * 2.4 + .5, 0, 1)
    return cv2.resize(c, (W, H), interpolation=cv2.INTER_AREA), np.dstack([t.astype(np.float32) * m[..., None], m * 255]), full
def apron(im):
    """a white hand printed on his apron by the take: it is in no other shot"""
    m = cv2.GaussianBlur(M.poly([(845, 1172), (918, 1172), (918, 1250), (845, 1250)], 1).astype(np.float32), (0, 0), 3)[..., None]; col = np.median(im[1150:1168, 850:910].reshape(-1, 3), 0); return (im * (1 - m) + col * m).astype(np.uint8)
def scene(D, mouth=2):
    import e04_film_v2 as F; u = D / 15.; c, L, m = parts(); im = M.pov_wave(1, 17 * math.sin(2 * math.pi * 2.0 * u)); k = cv2.dilate(m, np.ones((17, 17), np.uint8)); k = (cv2.GaussianBlur((k > .02).astype(np.float32), (5, 5), 0))[..., None]; k[:, 536:] = 0; im = apron((im * (1 - k) + c * k).astype(np.uint8)); im = F.pov_talk(im, mouth)
    v = u - (DROP + 1.5) / 15; h = 46 * max(0, math.sin(math.pi * v / .40)) if 0 < v < .40 else 32 * max(0, math.sin(math.pi * (v - .44) / .36)) if .44 < v < .80 else 0; return cv2.remap(im, XX, (YY + F.hopw() * h).astype(np.float32), cv2.INTER_LINEAR) if h else im
def place(k, e, C=C0, mid=MID, turn=10.5, dx=0, dy=0):
    """the 2x3 map of the phone's own picture (1080 units): k times bigger, e of the way to the middle of the glass, turned upright"""
    c = (C[1] + C[2]) / 2; a = math.radians(turn * e); A = np.float32([[k * math.cos(a), -k * math.sin(a), 0], [k * math.sin(a), k * math.cos(a), 0]]); A[:, 2] = c + (mid - c) * e + np.float32([dx, dy]) - A[:, :2] @ c; return A
def corners(A, C=C0): return np.float32([A[:, :2] @ q + A[:, 2] for q in C])
def view(c, h, live, white=0):
    """the camera of FIND: the whole kiosk in it, sign and man"""
    U = PS.U; U._base(c, h, col=(.05, .05, .06)); PS.draw_img(c, live, 0, 24, 100, h - 56); U.status(c, dark=True); U.txt(c, "FIND", 50, 20, 7.2, (1, 1, 1), True, .5); c.set_source_rgba(1, 1, 1, .95); c.arc(50, h - 16, 10.5, 0, 6.3); c.fill(); c.set_source_rgba(0, 0, 0, .4); c.set_line_width(1.3); c.arc(50, h - 16, 8, 0, 6.3); c.stroke()
    for sx in (0, 1):
        for sy in (0, 1): x, y = (8, 92)[sx], (32, h - 40)[sy]; i, j = (1, -1)[sx], (1, -1)[sy]; c.move_to(x + 9 * i, y); c.line_to(x, y); c.line_to(x, y + 9 * j); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(1.6); c.stroke()
    if white: c.rectangle(0, 0, 100, h); c.set_source_rgba(1, 1, 1, white); c.fill()
def found(c, h, thumb, pop):
    PS.result_screen(c, h, thumb); U = PS.U
    if pop != 1: c.rectangle(4, 101, 92, 74); c.set_source_rgb(*U.BG if hasattr(U, "BG") else (.953, .957, .973)); c.fill(); c.save(); c.translate(50, 140); c.scale(pop, pop); c.translate(-50, -140); U.txt(c, "0", 50, 145, 42, U.RED, True, .5); U.txt(c, "RESULTS", 50, 167, 15, U.TXT, True, .5); c.restore()
def phone(im, A, fn, *a):
    L = parts()[1]; N = A.copy(); N[:, :2] /= S; tl, tr, bl = corners(A); w, h = float(np.hypot(*(tr - tl))), float(np.hypot(*(bl - tl))); s, c = M.surf(); c.transform(cairo.Matrix((tr[0] - tl[0]) / w, (tr[1] - tl[1]) / w, (bl[0] - tl[0]) / h, (bl[1] - tl[1]) / h, tl[0], tl[1])); b = w / 273.; PS.U.rr(c, -23 * b, -21 * b, w + 37 * b, h + 28 * b, w * .15); c.set_source_rgb(.07, .08, .11); c.fill_preserve(); c.set_source_rgb(.13, .08, .08); c.set_line_width(w * .018); c.stroke(); im = M.over(im, s)      # the body in one even line, under the fingers
    im = M.comp(im, cv2.warpAffine(L, N, (W, H), flags=cv2.INTER_CUBIC if A[0, 0] > 1.3 else cv2.INTER_AREA).clip(0, 255)); tl, tr, bl = corners(A); w, h = float(np.hypot(*(tr - tl))), float(np.hypot(*(bl - tl))); s, c = M.surf(); c.transform(cairo.Matrix((tr[0] - tl[0]) / w, (tr[1] - tl[1]) / w, (bl[0] - tl[0]) / h, (bl[1] - tl[1]) / h, tl[0], tl[1])); U = PS.U
    e = w * .012; U.rr(c, -e, -e, w + 2 * e, h + 2 * e, w * .09); c.set_source_rgb(.07, .08, .11); c.fill(); U.rr(c, 0, 0, w, h, w * .09); c.clip(); c.scale(w / 100, w / 100); fn(c, h * 100 / w, *a); return M.over(im, s)
def opening(D):
    import e04_film_v2 as F; k_ = F.mk("1.1", D); sc = scene(D, k_ if k_ is not None else 2); K = keys(D, (0, 2.62), (SNAP, 2.9), (HITS, 2.84), (HITS + 1, 3.0), (HITS + 2, 2.9), (DROP - 1, 2.98), (DROP, 1.75), (DROP + 1, .97), (DROP + 2, 1.06), (DROP + 3, 1.)); e = np.clip((K - 1) / (NEAR - 1), 0, 1.); sh = (9, -6, 3)[D - HITS] if HITS <= D < HITS + 3 else 0
    A = place(K, e, dy=sh + keys(D, (DROP, 0), (DROP + 1, 26), (DROP + 2, -8), (DROP + 3, 0)))
    if D < HITS: im = phone(sc, A, view, PS.surface_from(sc[60:1905]), {SNAP: .96, SNAP + 1: .5}.get(D, 0))
    else: im = phone(sc, A, found, PS.surface_from(cv2.resize(scene(0)[313:1118, 60:1073], (1360, 1080), interpolation=cv2.INTER_CUBIC)), {HITS: 1.26, HITS + 1: .92, HITS + 2: 1.05}.get(D, 1.))
    return im
def d11(u, d): return bubbled(d)
def d12(u, d): return bubbled(d + 8)
def bubbled(D):
    import e04_film_v2 as F; im = opening(D); return F.T.say(im, "1.1 %02d" % D if D < 8 else "1.2 %02d" % (D - 8), "Fresh bagels!", "below", (424, 529), (428, 480, 42), at=409, w=120) if D >= DROP + 1 else im

# ---------------------------------------------------------------- the last drawings: his phone comes to the glass, and the film begins again
IN = 25
@once
def hand10():
    b, fg = M.hall102(); hsv = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); sk = ((hsv[..., 0] < 25) & (hsv[..., 1] > 50) & (hsv[..., 2] > 110)).astype(np.uint8); sk[:, 560:] = 0; sk[:930] = 0; sk[1400:] = (M.poly([(166, 1400), (174, 1440), (167, 1480), (143, 1570), (102, 1676), (76, 1690), (65, 1715), (64, 1735), (36, 1788), (46, 1816), (31, 1840), (31, 1870), (12, 1922), (309, 1922), (311, 1886), (334, 1866), (331, 1800), (342, 1770), (336, 1748), (320, 1733), (331, 1590), (343, 1525), (353, 1508), (400, 1458), (436, 1396)], 1) > .5)[1400:]; q = np.abs(M.PB.phone(np.zeros((H, W, 3), np.uint8)).astype(int) - M.PB.phone(np.full((H, W, 3), 255, np.uint8))).max(2) < 60; q = q.astype(np.uint8); m = M.solid(M.big(cv2.morphologyEx(np.maximum(sk, q), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)))).astype(np.uint8); skin = cv2.morphologyEx(sk, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); m = cv2.dilate(m, cv2.getStructuringElement(2, (5, 5))) * np.maximum(cv2.erode(q, np.ones((5, 5), np.uint8)), cv2.dilate(skin, np.ones((17, 17), np.uint8))); return M.layer(M.PB.phone(b.copy()), cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2))
def closing(fn):
    def f(u, d):
        im = fn(u, d)
        if d < IN: return im
        k = (1.22, 1.62, 2.15, 2.5, 2.6)[d - IN]; C = np.float32(M.PB.B.CORNERS); e = min(1, (k - 1) / (2.6 - 1)); A = place(k, e, C, turn=10.5); im = M.comp(im, cv2.warpAffine(hand10(), A, (W, H), flags=cv2.INTER_CUBIC).clip(0, 255)); keep, kb = M.PB.PC.TARGET, M.PB.PC.BEZEL; M.PB.PC.TARGET, M.PB.PC.BEZEL = corners(A, C), 26 * k
        try: return M.PB.PC.screen(im)
        finally: M.PB.PC.TARGET, M.PB.PC.BEZEL = keep, kb
    return f
