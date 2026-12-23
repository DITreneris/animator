"""The politician's turn and his smiling walk with empty hands, from Tomas's Gemini sheets of 23 Dec 15:24. Bodies: 41a_turn_b; heads: the SOT's faces and the smiling walk's head, so it is one man.
Colours Gemini mixed up are put back: his right half blue, his left half red.   python3 politician_turn.py -> politician/turn_01..08.png, smile_{L,R}_01..06.png"""
import os, cv2, numpy as np
import politician_walk as PW
D = PW.D; G = os.path.join(D, "gemini"); T, C, S = [cv2.imread(p) for p in (os.path.join(G, "41a_turn_b_picked.jpg"), os.path.join(G, "41_smile_walk_L_picked.jpg"), os.path.join(D, "SOT_politician_v1.png"))]
W, H, K = 640, 740, 1.07; EL = PW.EL


def cut(I, x0, y0, x1, y1, tol=11):
    """BGRA of the same size as the box; the ground, also between arm and body, is clear."""
    i = I[y0:y1, x0:x1].copy(); h, w = i.shape[:2]; bg = np.median(np.concatenate([i[:6].reshape(-1, 3), i[:, :6].reshape(-1, 3), i[:, -6:].reshape(-1, 3)]), 0); d = np.abs(i.astype(int) - bg).max(2); n, l, st, _ = cv2.connectedComponentsWithStats((d < tol).astype(np.uint8), connectivity=4); m = np.ones((h, w), np.uint8)
    for k in range(1, n):
        x, y, ww, hh, a = st[k]
        if a > 90 and y > .42 * h:
            m[l == k] = 0
    n, l, st, _ = cv2.connectedComponentsWithStats((d < 2 * tol).astype(np.uint8), connectivity=4); e = set(l[0]) | set(l[-1]) | set(l[:, 0]) | set(l[:, -1]); m[np.isin(l, list(e - {0}))] = 0
    n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, EL(3))); m &= cv2.dilate((l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8), EL(3))
    a = cv2.GaussianBlur(cv2.erode(m, EL(3)).astype(np.float32), (0, 0), .8); return np.dstack([i, (np.clip(a * 1.15, 0, 1) * 255).astype(np.uint8)])


def paint(i, poly, to):
    """red or blue inside the polygon becomes `to`, its shade kept."""
    im = i[..., :3].copy(); hs = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); hh, s, v = hs[..., 0], hs[..., 1], hs[..., 2].astype(np.float32); blue = (hh > 98) & (hh < 126) & (s > 95) & (v > 45); red = ((hh < 8) | (hh > 168)) & (s > 150) & (v > 60); src, dst = (red, blue) if to == "blue" else (blue, red); g = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(g, [np.int32(poly)], 1); m = src & (g > 0)
    col = np.median(im[dst], 0) if dst.sum() > 500 else np.float32((182, 96, 56) if to == "blue" else (52, 50, 218)); a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .7)[..., None]; i[..., :3] = np.clip(im * (1 - a) + col * np.clip(v / np.median(v[src]), .2, 1.2)[..., None] * a, 0, 255).astype(np.uint8); return i


def wipe(i, line):
    """everything above the line goes: his other head."""
    h, w = i.shape[:2]; g = np.zeros((h * 1, w), np.uint8); cv2.fillPoly(g, [np.int32([(-5, -5), (-5, line[0][1])] + line + [(w + 5, line[-1][1]), (w + 5, -5)])], 255, cv2.LINE_AA); i[..., 3] = (i[..., 3] * (1 - g / 255.)).astype(np.uint8); return i


def over(b, t):
    a = t[..., 3:] / 255.; o = np.zeros_like(b, np.float32); o[..., 3:] = t[..., 3:] + b[..., 3:] * (1 - a); o[..., :3] = (t[..., :3] * a + b[..., :3] * (b[..., 3:] / 255.) * (1 - a)) / np.maximum(o[..., 3:] / 255., 1e-3); return o


def lay(i, k, src, dst, ky=None):
    ky = ky or k
    p = i.astype(np.float32); p[..., :3] *= p[..., 3:] / 255; p = cv2.warpAffine(p, np.float32([[k, 0, dst[0] - k * src[0]], [0, ky, dst[1] - ky * src[1]]]), (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); p = np.clip(p, 0, 255); p[..., :3] = np.clip(p[..., :3] / np.maximum(p[..., 3:] / 255, 1e-3), 0, 255); return p


def face(n, look=0):
    """one of the SOT's six big faces, cut along the jaw; look = the irises moved sideways (px)."""
    x0 = 20 + 446 * n; i = cut(S, x0, 985, x0 + 440, 1512, 8); m = np.zeros(i.shape[:2], np.uint8); q = [(0, 1404), (174, 1404), (181, 1420), (194, 1435), (212, 1441), (252, 1441), (268, 1435), (280, 1420), (286, 1404), (470, 1404), (470, 980), (0, 980)]
    cv2.fillPoly(m, [np.int32([(x - 20, y - 985) for x, y in q])], 255, cv2.LINE_AA); i[..., 3] = np.minimum(i[..., 3], m); return i


HEAD = cut(C, 270, 40, 510, 300); wipe_h = np.zeros(HEAD.shape[:2], np.uint8)      # the smiling head, looking left, with its neck
cv2.fillPoly(wipe_h, [np.int32([(-5, -5), (-5, 216), (128, 216), (136, 220), (142, 219), (155, 213), (170, 201), (175, 190), (245, 190), (245, -5)])], 255); HEAD[..., 3] = np.minimum(HEAD[..., 3], wipe_h)
CALM = cut(S, 1660, 60, 1905, 360, 8); g = np.zeros(CALM.shape[:2], np.uint8)
cv2.fillPoly(g, [np.int32([(-5, -5), (-5, 251), (118, 251), (122, 262), (136, 272), (150, 268), (170, 255), (186, 243), (188, 230), (300, 230), (300, -5)])], 255); CALM[..., 3] = np.minimum(CALM[..., 3], g)
# box x, y; what goes above the collar; recolouring; head, scale, the head's point and where it sits on the body
F = [
    (300, 40, [(300, 262), (408, 262), (413, 264), (425, 274), (440, 283), (452, 289), (458, 283), (462, 276)], [([(464, 270), (530, 270), (535, 482), (515, 484), (500, 499), (482, 499), (473, 470), (469, 400), (476, 330)], "red"), ([(444, 545), (451, 511), (470, 502), (482, 497), (508, 495), (505, 672), (438, 672), (443, 560)], "red")], ("smile", True), (452, 291)),
    (866, 40, [(866, 262), (974, 262), (979, 264), (991, 274), (1006, 283), (1018, 289), (1024, 283), (1028, 276)], [([(1008, 545), (1015, 512), (1035, 502), (1047, 497), (1072, 495), (1070, 672), (1002, 672), (1007, 560)], "red")], ("smile", True), (1018, 291)),
    (1420, 40, [(1420, 262), (1541, 262), (1543, 273), (1594, 273), (1596, 262)], [], 0, (1569, 277)),
    (1980, 40, [(1980, 262), (2104, 262), (2106, 273), (2156, 273), (2158, 262)], [], 2, (2131, 277)),
    (295, 740, [(295, 962), (418, 962), (420, 974), (471, 974), (473, 962)], [], 3, (446, 978)),
    (860, 740, [(860, 978), (984, 978), (990, 985), (997, 991), (1015, 981), (1030, 970), (1037, 963), (1042, 960)], [], ("calm", False), (997, 993)),
    (1410, 740, [(1410, 978), (1546, 978), (1551, 986), (1558, 991), (1575, 981), (1592, 968), (1599, 961)], [([(1500, 1195), (1538, 1197), (1558, 1208), (1567, 1225), (1570, 1290), (1570, 1376), (1500, 1376)], "blue")], ("smile", False), (1558, 993)),
    (1975, 740, [(1975, 978), (2112, 978), (2118, 985), (2124, 991), (2140, 982), (2158, 968), (2166, 961)], [([(2114, 974), (2045, 995), (2045, 1200), (2092, 1200), (2098, 1160), (2099, 1096), (2106, 1060), (2113, 1000), (2119, 984)], "blue"), ([(2083, 1194), (2105, 1198), (2124, 1213), (2132, 1245), (2137, 1300), (2137, 1372), (2078, 1372)], "blue")], ("smile", False), (2124, 993))]


def turn():
    out = []
    for x0, y0, line, pol, hd, at in F:
        b = cut(T, x0, y0, x0 + 300, y0 + 676); b = wipe(b, [(x - x0, y - y0) for x, y in line])
        for p, to in pol:
            b = paint(b, [(x - x0, y - y0) for x, y in p], to)
        a = b[..., 3] > 128; foot = np.nonzero(a.any(1))[0].max(); xs = np.nonzero(a[int(.55 * a.shape[0]):int(.62 * a.shape[0])].any(0))[0]; cx = (xs.min() + xs.max()) / 2; B = lay(b, K, (cx, foot), (W / 2, H - 6)); to = (W / 2 + K * (at[0] - x0 - cx), H - 6 + K * (at[1] - y0 - foot))
        if isinstance(hd, int):
            x, y = to; s = np.zeros((H, W, 4), np.uint8); cv2.rectangle(s, (int(x - 31), int(y - 16)), (int(x + 31), int(y + 14)), (110, 142, 205, 255), -1); [cv2.line(s, (int(x + e), int(y - 18)), (int(x + e), int(y + 4)), (26, 20, 24, 255), 3, cv2.LINE_AA) for e in (-31, 31)]; B = over(s.astype(np.float32), B)
            o = over(B, lay(face(hd), .52 * K, (212, 456), to, .475 * K))
        else:
            h, p, k = (HEAD, (141, 222), K * .99) if hd[0] == "smile" else (CALM, (136, 275), K * .86)
            if hd[1]:
                h = h[:, ::-1]; p = (h.shape[1] - 1 - p[0], p[1])
            s = np.zeros((H, W, 4), np.float32); x, y = to; e = 1 if hd[1] else -1; nk = np.zeros((H, W), np.uint8); cv2.fillPoly(nk, [np.int32([(x + e * 8, y - 18), (x + e * 6, y - 8), (x, y + 3), (x - e * 14, y - 4), (x - e * 40, y - 28), (x - e * 38, y - 40)])], 255); s[nk > 0] = (128, 158, 218, 255)
            o = over(over(s, lay(h, k, p, (x - e * (4 if hd[0] == 'smile' else 0), y))), B)
        out.append(np.clip(o, 0, 255).astype(np.uint8))
    return out


def smile():
    X = [(230, 40), (830, 40), (1400, 40), (225, 742), (830, 742)]; P = [cut(C, x, y, x + 380, y + 682) for x, y in X]; P[4] = paint(P[4], [(x - 830, y - 742) for x, y in ((943, 960), (880, 1130), (930, 1155), (946, 1118), (944, 1050), (943, 1000))], "blue"); L = []
    i = P[2].copy(); i[..., :3] = PW.other(P[2][..., :3]); P.append(i)
    for i in P:
        a = i[..., 3] > 128; foot = np.nonzero(a.any(1))[0].max(); hx = np.nonzero(a[:int(.12 * a.shape[0])].any(0))[0]; L.append(np.clip(lay(i, 1., ((hx.min() + hx.max()) / 2, foot), (W / 2 - 15, H - 6)), 0, 255).astype(np.uint8))
    R = []                                                          # to the right = the mirror with the two colours exchanged: the same physical suit
    for i in L:
        m = i[:, ::-1].copy(); q = m.copy(); full = [(-1, -1), (W, -1), (W, H), (-1, H)]; r = paint(m.copy(), full, "blue"); b = paint(m.copy(), full, "red"); hs = cv2.cvtColor(m[..., :3], cv2.COLOR_BGR2HSV); isb = cv2.dilate(((hs[..., 0] > 98) & (hs[..., 0] < 126) & (hs[..., 1] > 95)).astype(np.uint8), EL(3)) > 0; q[..., :3] = np.where(isb[..., None], b[..., :3], r[..., :3]); R.append(q)
    return L, R


if __name__ == "__main__":
    A = turn(); L, R = smile()
    for n, i in enumerate(A):
        cv2.imwrite(os.path.join(D, "turn_%02d.png" % (n + 1)), i)
    for s, Q in (("L", L), ("R", R)):
        for n, i in enumerate(Q):
            cv2.imwrite(os.path.join(D, "smile_%s_%02d.png" % (s, n + 1)), i)
    f = lambda i: i[..., :3] * (i[..., 3:] / 255.) + np.float32((150, 200, 170)) * (1 - i[..., 3:] / 255.); c = lambda Q: np.hstack([f(i)[:, 120:520] for i in Q]); os.makedirs("/tmp/pol", exist_ok=True); cv2.imwrite("/tmp/pol/t_turn.png", np.vstack([c(A[:4]), c(A[4:])])); cv2.imwrite("/tmp/pol/t_smile.png", np.vstack([c(L), c(R)]))
