"""Tomas's clip of Don (2 Jan 10:51, ae42a1ad, 240 pictures, 24 fps) as drawings in the scale of don_sheet.cut(1): don(i, let) -> BGRA, his left edge of cut(1) is PADX in. Not used: 27-34 and 77-84 (a white star). From 118 the clip gives him a microphone by the mouth: it is taken off here, the ear pad is the sheet's plain one"""
import where as WH
import sys; sys.path.insert(0, WH.E)
import cv2, numpy as np
from functools import lru_cache
D, S, X0, Y0, X1 = (WH.E + "dc/"), 1.85, 330, 70, 900; PADX, PADY = (467.3 - X0) * S, (80 - Y0) * S; R1, R2 = np.float64((580.9, 200.7)), np.float64((643.4, 213.0)); INK = (18, 10, 52)
def lens(f):
    g = f.astype(int); m = np.uint8((g.max(2) < 62) & (g[..., 0] >= g[..., 2] - 4)); m[330:] = 0; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7))); k, l, s, c = cv2.connectedComponentsWithStats(m); o = sorted(np.argsort(-s[1:, 4])[:2] + 1, key=lambda j: c[j][0]); return c[o[0]], c[o[1]]
@lru_cache(None)
def head(i):
    """from the head of picture 170 to this one's, in the enlarged drawing; turned by the two lenses"""
    a, b = lens(cv2.imread(D + "%03d.png" % i)); u, v = R2 - R1, b - a; z = complex(*v) / complex(*u); M = np.float64([[z.real, -z.imag], [z.imag, z.real]]); return lambda p: (M @ (np.float64(p) - R1) + a - (X0, Y0)) * S, np.degrees(np.angle(z)), abs(z)
@lru_cache(None)
def plain(i):
    f = cv2.imread(D + "%03d.png" % i)[Y0:, X0:X1]; f = cv2.resize(f, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); f = cv2.bilateralFilter(f, 7, 22, 4).astype(np.float32); f = np.clip(f + .6 * (f - cv2.GaussianBlur(f, (0, 0), 1.7)), 0, 255)
    ex = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), 1.2); a = np.clip((95 - ex) / 60., 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 3); e = a[..., None]; f = np.where(e > .97, f, f * e + np.float32(INK) * (1 - e)); k, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(a > .15)); a = a * cv2.dilate(np.uint8(l == 1 + st[1:, 4].argmax()), np.ones((3, 3), np.uint8)); q = np.uint8(np.clip(np.dstack([f, a * 255]), 0, 255))
    if i < 118: return q
    at, ang, z = head(i); P = lambda *p: np.int32([np.round(at(v) * 16) for v in p]); c = np.ascontiguousarray(q[..., :3]); sk = np.int32(at((600, 262))); skin = tuple(int(v) for v in np.median(c[sk[1] - 5:sk[1] + 6, sk[0] - 5:sk[0] + 6].reshape(-1, 3), 0))
    cv2.fillPoly(c, [P((618, 257), (626, 255), (645, 254), (662, 256), (674, 251), (684, 245), (692, 252), (694, 259), (688, 260), (680, 266), (668, 273), (650, 278), (636, 279), (620, 277))], skin, cv2.LINE_AA, 4)
    o = at((699.5, 240)); ax = (15.5 * S * z, 20.5 * S * z); cv2.ellipse(c, (int(o[0] * 16), int(o[1] * 16)), (int(ax[0] * 16), int(ax[1] * 16)), ang + 10, 0, 360, (150, 148, 146), -1, cv2.LINE_AA, 4); cv2.ellipse(c, (int(o[0] * 16), int(o[1] * 16)), (int(ax[0] * 16), int(ax[1] * 16)), ang + 10, 0, 360, INK, 6, cv2.LINE_AA, 4); m = np.zeros(c.shape[:2], np.uint8); cv2.ellipse(m, (int(o[0]), int(o[1])), (int(ax[0]) + 3, int(ax[1]) + 3), ang + 10, 0, 360, 255, -1, cv2.LINE_AA); q[..., :3] = c; q[..., 3] = np.maximum(q[..., 3], m); return q
def mouth(i): at, ang, z = head(i); return at((611, 249)), ang + 3, skin(i)
def skin(i): at, _, _ = head(i); p = np.int32(at((600, 262))); return tuple(int(v) for v in np.median(plain(i)[p[1] - 5:p[1] + 6, p[0] - 5:p[0] + 6, :3].reshape(-1, 3), 0))

@lru_cache(None)
def phone_mike():
    """the cardboard's own pose, but what he holds to his mouth is his phone: no microphone comes from nowhere (2 Jan 10:51)"""
    import key as Q
    q = Q.smiling().copy(); c = np.ascontiguousarray(q[..., :3]); src = c.copy(); T = lambda *p: np.int32([((x - 900) / 1.8, y / 1.8 + 150) for x, y in p]); fist = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(fist, [T((1262, 368), (1302, 362), (1345, 372), (1366, 400), (1390, 436), (1386, 470), (1362, 494), (1338, 500), (1330, 532), (1300, 542), (1268, 516), (1240, 502), (1205, 556), (1192, 520), (1190, 470), (1206, 420), (1236, 384))], 255, cv2.LINE_AA)
    g = src.astype(int); sk = np.uint8((g[..., 2] > 215) & (g[..., 1] > 165) & (g[..., 0] > 130) & (fist > 128)); sk = cv2.morphologyEx(sk, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); fist = np.minimum(fist, cv2.GaussianBlur(cv2.dilate(sk, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))) * 255, (0, 0), .8))          # the hand and its own line, no more
    band = np.zeros(c.shape[:2], np.uint8); cv2.line(band, tuple(T((1216, 578))[0].tolist()), tuple(T((1122, 838))[0].tolist()), 255, 26); gr = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY); th = (cv2.morphologyEx(gr, cv2.MORPH_BLACKHAT, np.ones((1, 15), np.uint8)) > 34) & (band > 0); c[:] = cv2.inpaint(c, cv2.dilate(np.uint8(th) * 255, np.ones((3, 5), np.uint8)), 4, cv2.INPAINT_TELEA)          # the cable leaves his sleeve
    al = np.uint8(q[..., 3] > 128); body = cv2.dilate(cv2.morphologyEx(al, cv2.MORPH_OPEN, np.ones((13, 13), np.uint8)), np.ones((7, 7), np.uint8)); cut = (body == 0) & (np.mgrid[0:al.shape[0], 0:al.shape[1]][0] > 560) & (np.mgrid[0:al.shape[0], 0:al.shape[1]][1] < 190); q[..., 3][cut] = 0
    a, b = np.float32(T((1228, 588))[0]), np.float32(T((1404, 276))[0]); d = (b - a) / np.linalg.norm(b - a); n = np.float32((-d[1], d[0])); m = np.zeros(c.shape[:2], np.uint8); R = lambda w, r, e=0.: np.int32(np.round(np.concatenate([np.float32([ctr + r * (np.cos(t) * u + np.sin(t) * v) for t in np.linspace(0, np.pi / 2, 9)]) for ctr, u, v in ((b - d * (r + e) + n * (w - r), n, d), (b - d * (r + e) - n * (w - r), d, -n), (a + d * (r + e) - n * (w - r), -n, -d), (a + d * (r + e) + n * (w - r), -d, n))]) * 16))
    cv2.fillPoly(c, [R(41, 13)], INK, cv2.LINE_AA, 4); cv2.fillPoly(c, [R(36, 9, 5)], (72, 66, 64), cv2.LINE_AA, 4); cv2.fillPoly(m, [R(41, 13)], 255, cv2.LINE_AA, 4)
    k = b - d * 26 + n * -16; cv2.circle(c, tuple(np.int32(k * 16).tolist()), 9 * 16, INK, -1, cv2.LINE_AA, 4); cv2.circle(c, tuple(np.int32(k * 16).tolist()), 4 * 16, (150, 140, 136), -1, cv2.LINE_AA, 4)
    f = fist[..., None] / 255.; c[:] = np.uint8(c * (1 - f) + src * f); q[..., :3] = c; q[..., 3] = np.maximum(q[..., 3], m); return q
