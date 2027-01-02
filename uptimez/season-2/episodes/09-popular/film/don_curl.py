"""Tomas's second picture (12:13): the star Don straightens his own curl, no microphone. whole() = him; hand() = his forearm and hand alone, for the close-up 1b / 10a on the cardboard's curl."""
import where as WH
import sys; sys.path.insert(0, WH.E); ARG = sys.argv[1:]; sys.argv = ["x"]
import don_sheet as D, key as Q, stills4 as S, cv2, numpy as np
from functools import lru_cache
W, H = 1080, 1920
@lru_cache(None)
def whole():
    o = D.SRC; D.SRC = (WH.E + "sheets/don_curl.jpg"); D.sheet.cache_clear(); q = D.sheet()[50:1400, 900:1780].copy(); D.SRC = o; D.sheet.cache_clear(); k, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(q[..., 3] > 40)); m = np.uint8(l == 1 + s[1:, 4].argmax()); q[..., 3] *= cv2.dilate(m, np.ones((3, 3), np.uint8)); return q
def big(q, k):
    """a flat drawing enlarged: smooth, then its edges made crisp again"""
    a = q[..., 3:].astype(np.float32) / 255; c = cv2.resize(np.dstack([q[..., :3] * a, a]), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); A = np.clip(c[..., 3:], 0, 1); f = np.clip(c[..., :3] / np.maximum(A, .02), 0, 255); f = cv2.bilateralFilter(np.uint8(f), 9, 30, 7).astype(np.float32); f = np.clip(f + .55 * (f - cv2.GaussianBlur(f, (0, 0), k * .55)), 0, 255); A = np.clip((A - .5) * 2.2 + .5, 0, 1); return np.uint8(np.dstack([f, A * 255]))
@lru_cache(None)
def hand():
    """his hand and sleeve alone, turned to come in from the right; the second value is the point where the fingers meet"""
    q = whole()[:285, :420].copy(); P = [(379, 54), (389, 68), (396, 82), (395, 92), (388, 99), (377, 103), (376, 111), (364, 118), (345, 120), (325, 132), (303, 145), (284, 150), (270, 150), (270, 158), (276, 168), (275, 176), (271, 188), (276, 200), (271, 210), (257, 218), (258, 232), (251, 242), (241, 249), (242, 260), (234, 270), (214, 272), (192, 270), (188, 284), (0, 284), (0, 0), (330, 0)]
    m = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P) * 16], 255, cv2.LINE_AA, 4); q[..., 3] = np.minimum(q[..., 3], m); return q[:, ::-1], (419 - 387, 96)
def close(deg=24, dx=0, dy=0, stem=330, top=800):
    """1b / 10a: the cardboard's curl, his fingers at its outer edge"""
    kd = .76; X = 232; z = 4.4; c = S.Cam(z, 207, 1030, stem, top); r = cv2.resize(Q.hall()[820:1420, 60:520], None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); o = c.room(Q.hall())
    f = cv2.GaussianBlur(o, (0, 0), 3).astype(np.float32); o = np.uint8(np.clip(o + 1.2 * (o - f), 0, 255)); o[:40] = o[40:41]
    k = kd * z; b = big(Q.border(Q.clean(Q.smiling()))[:560], k); ox, oy = (X - 368 * kd) * z + c.x, (1760 - 1060 * kd) * z + c.y; I = S.Cam(1, 0, 0, 0, 0); o = I.put(o, b, ox, oy, 1)
    h, (px, py) = hand(); kh = k / 1.303; g = big(h, kh); M = cv2.getRotationMatrix2D((px * kh, py * kh), deg, 1); tx, ty = ox + (386.9 + 30) * k + dx, oy + (39.6 + 30) * k + dy; M[:, 2] += (tx - px * kh, ty - py * kh)
    a = g[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([g[..., :3] * a, a]), np.float32(M), (W, H), flags=cv2.INTER_CUBIC); A = np.clip(w[..., 3:], 0, 1); return np.uint8(np.clip(o * (1 - A) + w[..., :3], 0, 255))
def ash(up=True, deg=24, rot=0., hx=0., hy=0.):
    """6: the curl stands in the ash, the same hand, the same framing"""
    import cairo; k = .76 * 4.4; c = S.Cam(4.4, 300, 1760, 330, 1160); o = c.room(Q.hall()); f = cv2.GaussianBlur(o, (0, 0), 3).astype(np.float32); o = np.uint8(np.clip(o + 1.2 * (o - f), 0, 255))
    n, r = D.curl(); n = big(n, k / .94); R = (r[0] * k / .94, r[1] * k / .94); n0 = n
    fall = lambda o: o
    if rot:          # the curl leans and falls round its foot, in front of the heap
        n = cv2.copyMakeBorder(n, 500, 500, 500, 500, cv2.BORDER_CONSTANT); n = cv2.warpAffine(n, cv2.getRotationMatrix2D((R[0] + 500, R[1] + 500), rot, 1), n.shape[1::-1], flags=cv2.INTER_CUBIC); u_ = min(abs(rot) / 80., 1.); nf = n; fall = lambda o: S.Cam(1, 0, 0, 0, 0).put(o, nf, 432 - R[0] - 500 + 34 * u_, 968 - R[1] - 500 - 34 * u_, 1); n = n0
    else: o = S.Cam(1, 0, 0, 0, 0).put(o, n, 432 - R[0], 968 - R[1], 1)
    z = np.zeros((H, W, 4), np.uint8); x = cairo.Context(cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, W, H)); x.set_line_join(1); rs = np.random.RandomState(7)
    def poly(P, col): x.move_to(*P[0]); [x.line_to(*v) for v in P[1:]]; x.close_path(); x.set_source_rgb(*col); x.fill_preserve(); x.set_source_rgb(.15, .05, .03); x.set_line_width(13); x.stroke()
    poly([(70, 1290), (20, 1090), (96, 1120), (140, 1020), (230, 1260)], (.36, .25, .16)); poly([(640, 1250), (720, 1020), (760, 1100), (850, 1050), (900, 1290)], (.44, .32, .20))
    x.move_to(-60, 1400); x.curve_to(0, 1260, 110, 1190, 190, 1130); x.curve_to(280, 1000, 340, 930, 430, 950); x.curve_to(560, 965, 620, 1080, 740, 1140); x.curve_to(860, 1190, 1000, 1260, 1030, 1400); x.curve_to(800, 1445, 160, 1445, -60, 1400); x.close_path(); p = x.copy_path(); x.set_source_rgb(.70, .69, .70); x.fill_preserve(); x.save(); x.clip()
    x.move_to(0, 1460); x.curve_to(420, 1400, 600, 1260, 640, 1060); x.line_to(1100, 1060); x.line_to(1100, 1460); x.close_path(); x.set_source_rgb(.55, .54, .56); x.fill()
    for _ in range(46): a, b = rs.uniform(20, 980), rs.uniform(1010, 1400); x.save(); x.translate(a, b); x.rotate(rs.uniform(0, 3)); x.scale(1, .5); x.arc(0, 0, rs.uniform(6, 15), 0, 7); x.restore(); x.set_source_rgb(.28, .26, .28); x.fill()
    x.restore(); x.append_path(p); x.set_source_rgb(.15, .05, .03); x.set_line_width(13); x.stroke(); a = z[..., 3:] / 255.; o = fall(np.uint8(np.clip(o * (1 - a) + z[..., :3], 0, 255)))
    if not up: return o
    h, (px, py) = hand(); kh = k / 1.303; g = big(h, kh); M = cv2.getRotationMatrix2D((px * kh, py * kh), deg, 1); al = n[..., 3] > 128; xs = np.nonzero(al.any(0))[0].max(); ys = np.nonzero(al[:, xs - 3])[0].mean(); M[:, 2] += (hx + 432 - R[0] + xs - 12 - px * kh, hy + 968 - R[1] + ys - 18 - py * kh)
    a = g[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([g[..., :3] * a, a]), np.float32(M), (W, H), flags=cv2.INTER_CUBIC); A = np.clip(w[..., 3:], 0, 1); return np.uint8(np.clip(o * (1 - A) + w[..., :3], 0, 255))
@lru_cache(None)
def whole_phone():
    """the same pose, but the phone stays in his other hand (it was there a second ago): hand and phone of pose 1 on his own sleeve"""
    q = whole().copy(); p = D.raw(1); m = np.zeros(p.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(470, 88), (622, 88), (628, 230), (606, 268), (590, 288), (576, 304), (566, 303), (552, 292), (542, 289), (534, 276), (522, 281), (506, 280), (494, 262), (470, 150)])], 255, cv2.LINE_AA); p = p.copy(); p[..., 3] = np.minimum(p[..., 3], m)
    e = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(e, [np.int32([(693, 606), (700, 628), (716, 636), (720, 652), (738, 664), (870, 690), (870, 500), (700, 500)])], 255, cv2.LINE_AA); q[..., 3] = np.minimum(q[..., 3], 255 - e)
    M = cv2.getRotationMatrix2D((560, 290), -34, 1.24); M[:, 2] += (712 - 560, 640 - 290); a = p[..., 3:].astype(np.float32) / 255; z = cv2.copyMakeBorder(q, 0, 0, 0, 120, cv2.BORDER_CONSTANT); c = cv2.warpAffine(np.dstack([p[..., :3] * a, a]), np.float32(M), z.shape[1::-1], flags=cv2.INTER_CUBIC); A = np.clip(c[..., 3:], 0, 1); qa = z[..., 3:] / 255.; out = qa + A * (1 - qa); f = (z[..., :3] * qa + c[..., :3] * (1 - qa)) / np.maximum(out, 1e-3); z = np.uint8(np.clip(np.dstack([f, out * 255]), 0, 255))          # the sleeve is in front of the wrist
    P = np.int32([(692, 608), (699, 626), (712, 630), (716, 646), (730, 650), (738, 664)]); w = np.zeros(z.shape[:2], np.uint8); cv2.polylines(w, [P * 16], False, 255, 10, cv2.LINE_AA, 4); w = w[..., None] / 255.; ink = np.median(q[640:645, 630:634, :3].reshape(-1, 3), 0); z[..., :3] = np.uint8(z[..., :3] * (1 - w) + np.float32((8, 10, 60)) * w); z[..., 3:] = np.maximum(z[..., 3:], np.uint8(w * 255)); return z
def own():
    """he straightens his own curl beside the cardboard"""
    c = S.Cam(1.17, 455, 990, 500, 385); kd = .76; X = 232; o = c.room(Q.hall()); o = c.put(o, Q.cairo_base(W, H, X, 1760), 0, 0, 1); o = c.put(o, Q.border(Q.clean(Q.smiling())), X - 368 * kd, 1760 - 1060 * kd, kd); k = kd / 1.303; o = S.shadow(o, c, 625, 1760, 165, 16); return c.put(o, whole_phone(), 625 - 395 * k, 1768 - 1320 * k, k)
if __name__ == "__main__":
    a, b, d = own(), close(), ash(); g = np.full((H, 24, 3), 255, np.uint8); cv2.imwrite((WH.E + "E09_garbana_stambiai.png"), cv2.resize(np.hstack([a, g, b, g, d]), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA))
    o = np.full((1080, 1920, 3), (0, 255, 0), np.uint8)          # the order for Dad's hand
    def lay(o, q, M): al = q[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([q[..., :3] * al, al]), np.float32(M), (1920, 1080), flags=cv2.INTER_AREA); return np.uint8(np.clip(o * (1 - w[..., 3:]) + w[..., :3], 0, 255))
    h, (px, py) = hand(); h = big(h, 2.5); M = cv2.getRotationMatrix2D((px * 2.5, py * 2.5), 24, 1); M[:, 2] += (150 - px * 2.5, 430 - py * 2.5); o = lay(o, h, M)
    f = Q.flat(cv2.imread(Q.H8 + "father_gemini/father_reference_front.png")); ys, xs = np.nonzero(f[..., 3] > 60); k = 1000 / (ys.max() - ys.min()); o = lay(o, f, [[k, 0, 1560 - k * (xs.min() + xs.max()) / 2], [0, k, 45 - k * ys.min()]]); cv2.imwrite((WH.E + "E09_Gemini_garbana.png"), o); cv2.imwrite("/tmp/g.jpg", o)
