"""Work frame 56a for Gemini, 16:9, green: two guards hold DJ Jay upside down, a leg each. All from the libraries.   python3 frame_56a_jay_shaken.py <canon repo> <out.png>"""
import sys, os
CAN, OUT = map(os.path.abspath, sys.argv[1:3]); H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.abspath(H + "/../.."); SRC = os.path.abspath(S2 + "/../src"); sys.path[:0] = [H, SRC]
import cv2, numpy as np
import frame_55a_dad_marionettes as F
os.chdir(SRC); sys.argv = sys.argv[:1]
import cairo, rv_board4_act1, kit, rig_nod as RN  # noqa: F401
GREEN = F.GREEN; o = np.zeros((1080, 1920, 3), np.uint8); o[:] = GREEN; LIB = CAN + "/the-blueprint/rough_work/pic_hands/big_men_gemini/library_v1/guard_library_D_basic.png"
def rot(i, a, ang, piv=None):
    h, w = a.shape; D = int(np.hypot(h, w)) + 4; px, py = piv or (w / 2, h / 2); M = cv2.getRotationMatrix2D((px, py), ang, 1); M[:, 2] += [D - px, D - py]; return cv2.warpAffine(i, M, (2 * D, 2 * D), flags=cv2.INTER_CUBIC), cv2.warpAffine(a, M, (2 * D, 2 * D)), D
def flood(i, seeds, tol):
    h, w = i.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8)
    for x, y in seeds: cv2.floodFill(i.copy(), m, (x, y), 0, (tol,) * 3, (tol,) * 3, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE)
    a = np.uint8(m[1:-1, 1:-1] == 0); n, l, s, _ = cv2.connectedComponentsWithStats(a); a = np.uint8(l == 1 + s[1:, 4].argmax()); return cv2.GaussianBlur(np.float32(cv2.erode(a, np.ones((3, 3), np.uint8))), (3, 3), 0)
S, K = 2.33, 3.14
def body(cx, fl):                                                                                                 # the rig's legs, the painted guard over them, his palm hidden by the fist
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s); k = kit.Ctx(c, 0); c.translate(cx, 1070); c.scale(S, S); RN.guard(k, 0, 0, 1.0, flip=False, seed=1610); s.flush()
    g = np.ndarray((1080, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :1920].astype(np.float32); al = g[..., 3] / 255; al[:700] = 0; L = np.uint8(np.clip(g[..., :3] / np.maximum(al[..., None], 1e-3), 0, 255)); F.put(o, L, al, 0, 0)
    d, a = F.cut(F.cell(LIB, 2, 1, m=4), K, pockets=True); a[int(130 * K):int(200 * K), :int(92 * K)] = 0; d, a = (d[:, ::-1], a[:, ::-1]) if fl else (d, a); F.put(o, d, a, cx - d.shape[1] // 2, 30 - 229)
def fist(x, y, fl, ang):
    c = F.G(F.cell(LIB, 3, 2, m=4), K); h, w = c.shape[:2]; kk = K * 313 / 450; P = np.int32(np.float32([[338, 290], [350, 274], [375, 266], [402, 272], [418, 290], [417, 315], [410, 332], [385, 340], [362, 334], [350, 322]]) * kk) - 4 * int(K)
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [P], 1); m = cv2.GaussianBlur(np.float32(m), (3, 3), 0); x0, y0 = P.min(0) - 6; x1, y1 = P.max(0) + 6; i, a = c[y0:y1, x0:x1], m[y0:y1, x0:x1]
    a = a * (1 - cv2.dilate(np.float32((i.min(2) > 178)), np.ones((3, 3)))); a[:, :int(9 * K)] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(a > .3)); a = a * (l == 1 + st[1:, 4].argmax())
    if fl: i, a = i[:, ::-1], a[:, ::-1]
    i, a, D = rot(i.copy(), a.copy(), ang); F.put(o, i, a, x - D, y - D)
body(500, True); body(1420, False)
FX = (788, 1920 - 788); FY = 392                                                                            # where the two fists are
bw = cv2.imread(S2 + "/characters/new_faces_library/bodies/benny_W_walk.jpg"); q = 2048 / 900; lg = bw[int(818 * q):int(891 * q), int(500 * q):int(625 * q)]; lg = F.G(lg, 2.0)
la = flood(lg, [(3, 3 + y) for y in range(0, lg.shape[0] - 8, 8)] + [(lg.shape[1] - 4, 3 + y) for y in range(0, lg.shape[0] - 8, 8)], 30); la[int(lg.shape[0] * .975):] = 0; pale = np.uint8((lg.min(2) > 120) & (lg[..., 0] < lg[..., 2].astype(int) + 18)); la = la * (1 - cv2.dilate(pale, np.ones((5, 5), np.uint8))); la[:, :int(lg.shape[1] * .12)] = 0; la[:, int(lg.shape[1] * .88):] = 0; la = cv2.morphologyEx(la, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); hw = lg.shape[1] // 2
HIP = 690
for sd, fx in ((0, FX[0]), (1, FX[1])):                                                                           # each leg turned up from the hip to its fist
    i, a = lg.copy(), la.copy(); a[:, hw:] = 0 if sd else a[:, hw:]; a[:, :hw] = a[:, :hw] if sd else 0
    if sd: pass
    i, a = i[::-1, ::-1].copy(), a[::-1, ::-1].copy(); hx = 960 + (-103 if sd == 0 else 103); ang = np.degrees(np.arctan2(fx - hx, HIP - FY + 120)); L = np.hypot(fx - hx, HIP - FY + 120) / a.shape[0]
    i = cv2.resize(i, None, fx=1.05, fy=L * 1.12); a = cv2.resize(a, None, fx=1.05, fy=L * 1.12); ys, xs = np.where(a > .5); px = xs[ys > ys.max() - 20].mean(); i, a, D = rot(i, a, -ang, (float(px), a.shape[0] - 1.)); F.put(o, i, a, hx - D, HIP + 6 - D)
JN = (96, 82, 72); PT = np.int32([[862, 612], [960, 575], [1058, 612], [1062, 700], [858, 700]]); cv2.fillPoly(o, [PT], JN, cv2.LINE_AA); cv2.line(o, (960, 575), (960, 640), (14, 18, 30), 5, cv2.LINE_AA); cv2.polylines(o, [PT[[4, 0]], PT[[2, 3]]], False, (14, 18, 30), 5, cv2.LINE_AA)      # the hips
B = S2 + "/dj-jay/01-corporate-paradise/film/"; J = cv2.imread(B + "bib/v2_04.png"); W = cv2.imread(B + "DJ_Jay_kadras_1_moja.png")
kk = 487 / 674; w = cv2.resize(W, None, fx=kk, fy=kk, interpolation=cv2.INTER_AREA); t = J[265:430, 60:160]; r = cv2.matchTemplate(w, t, cv2.TM_CCOEFF_NORMED); _, v, _, (tx, ty) = cv2.minMaxLoc(r); print("face match", round(v, 2))
f = w[ty - 265:ty - 265 + J.shape[0], tx - 60:tx - 60 + J.shape[1]]; m = np.zeros(J.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([[170, 250], [430, 250], [430, 420], [395, 500], [372, 535], [215, 535], [195, 500], [168, 420]])], 1); m = cv2.GaussianBlur(np.float32(m), (9, 9), 0)[..., None]; J = np.uint8(J * (1 - m) + f * m)
ja = flood(J, [(3, y) for y in range(3, 700, 20)] + [(592, y) for y in range(3, 700, 20)] + [(x, 3) for x in range(3, 590, 20)], 26); leaf = (J[..., 1] > 110) & (J[..., 1] > J[..., 2].astype(int) + 28) & (J[..., 1] > J[..., 0].astype(int) + 28); leaf[200:] = 0; ja = ja * (1 - cv2.dilate(np.float32(leaf), np.ones((11, 11)))); n, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(ja > .3)); ja = ja * (l == 1 + st[1:, 4].argmax()); kj = .56; J = cv2.resize(J, None, fx=kj, fy=kj, interpolation=cv2.INTER_AREA); ja = cv2.resize(ja, None, fx=kj, fy=kj, interpolation=cv2.INTER_AREA)
e = 900 / 1220; X = lambda x: int((x) / e); A = W[480 + X(80):480 + X(600), X(5):X(235)].copy(); aa = flood(A, [(3, y) for y in range(3, A.shape[0] - 4, 25)] + [(A.shape[1] - 4, 3), (A.shape[1] - 60, 200), (X(195), X(40)), (X(178), X(180)), (X(60), X(480))], 34); aa[X(470):] = 0
ka = .56 * kk * 1.0; A = cv2.resize(A, None, fx=ka, fy=ka, interpolation=cv2.INTER_AREA); aa = cv2.resize(aa, None, fx=ka, fy=ka, interpolation=cv2.INTER_AREA); A, aa = A[::-1, ::-1], aa[::-1, ::-1]
h, w2 = ja.shape; T = HIP - 20
F.put(o, A, aa, 960 + 92, T - 6); F.put(o, A[:, ::-1], aa[:, ::-1], 960 - 92 - aa.shape[1], T - 6)
F.put(o, J[::-1, ::-1], ja[::-1, ::-1], 960 - w2 // 2, T)
fist(FX[0], FY, False, 0); fist(FX[1], FY, True, 0); cv2.imwrite(OUT, o)
