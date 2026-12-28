"""Tomas's Gemini clip of Father (28 Dec 15:36, gemini/dad_spill/dad_spill.mp4, green, 720x1280, 24/s): keyed, his cup emptied after the spill, laid on the set.
  paste(im, cam, n, X, lips): frame n (1..240) onto a rendered picture; X: where the start picture's centre line stands on the set"""
import os, cv2, numpy as np, cairo, functools, spoon_board_v1 as V; M = V.M
HERE = os.path.dirname(os.path.abspath(__file__)); _F = {}
def raw(n):
    if not _F:
        c = cv2.VideoCapture(HERE + "/gemini/dad_spill/dad_spill.mp4"); i = 0
        while i < 150:
            ok, f = c.read(); i += 1
            if not ok: break
            _F[i] = f
    return _F[n]
@functools.lru_cache(None)
def cut(n):
    f = raw(n).astype(np.float32); B, G, R = f[..., 0], f[..., 1], f[..., 2]; k = G - np.maximum(R, B); al = 1 - np.clip((k - 16) / 62, 0, 1); al = np.where(al < .12, 0, al); g = np.minimum(G, np.maximum(R, B) + 4); bg = np.array((70, 169, 4), np.float32); c = np.dstack([B, g, R]); un = (f - bg * (1 - al[..., None])) / np.maximum(al[..., None], .15); c = np.where((al < .98)[..., None] & (al > .15)[..., None], np.minimum(un, np.maximum(un[..., 2:], un[..., :1]) + 4), c).clip(0, 255)
    if n >= 58:          # the cup: the biggest white thing by his near hand; what is dark inside its rim goes
        w = ((f.min(2) > 185) & (f.max(2) - f.min(2) < 40)).astype(np.uint8); w[:480] = 0; w[760:] = 0; q, L, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))); i = 1 + int(np.argmax([s[4] if s[3] > 28 else 0 for s in st[1:]])); x, y, ww, h, _ = st[i]
        body = cv2.morphologyEx((L == i).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)); yy, xx = np.nonzero(body); an = float(np.interp(n, (58, 64, 72, 80), (-9, -9, -4, 0))); u = c.astype(np.uint8).copy(); e_ = ((float(xx.min() + xx.max()) / 2, float(yy.min()) + (-2 if n < 72 else -5)), (float(xx.max() - xx.min()) + 5, 13.0), an); cv2.ellipse(u, e_, (200, 206, 210), -1, cv2.LINE_AA); cv2.ellipse(u, e_, (27, 27, 41), 2, cv2.LINE_AA); c = u.astype(np.float32)
    if 52 < n < 72:          # the coffee: the clip blurs it into the green; here it is the film's coffee, one colour, with the line round it
        cof = ((al > .30) & (c[..., 2] > c[..., 0] + 14) & (c[..., 1] > c[..., 0] + 5) & (c.max(2) < 150)).astype(np.uint8); cof[:, (225 if n <= 58 else 240 if n < 66 else 165):] = 0; cof[:440] = 0; q, L, st, _ = cv2.connectedComponentsWithStats(((al > .5) & (cof == 0)).astype(np.uint8)); him = (L == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); ct, _ = cv2.findContours(him, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(him, ct, -1, 1, -1); him = cv2.dilate(cv2.morphologyEx(him, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((15, 15), np.uint8)); cof[him > 0] = 0; cof = cv2.morphologyEx(cv2.morphologyEx(cof, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); q, L, st, _ = cv2.connectedComponentsWithStats(cof); cof = np.isin(L, [i for i in range(1, q) if st[i, 4] > 14]).astype(np.uint8); e = cv2.GaussianBlur(cof.astype(np.float32), (0, 0), .8)[..., None]; o = cv2.GaussianBlur(cv2.dilate(cof, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), .7); free = ((al < .6) & (him == 0)) | (cof > 0); ln = np.where(free, o, 0)[..., None]
        c = c * (1 - ln) + np.array((27, 27, 41), np.float32) * ln; e = np.clip(e * 1.3, 0, 1); c = c * (1 - e) + np.array((26, 51, 84), np.float32) * e; al = np.maximum(al * (1 - ln[..., 0]) if False else al, np.maximum(ln[..., 0], e[..., 0]))
    return np.dstack([c * al[..., None], al * 255]).clip(0, 255).astype(np.uint8)
def mouth(n):
    """the closed line of his mouth: centre in the frame"""
    f = raw(n)[420:500, 330:470].max(2); m = (f < 90).astype(np.uint8); q, L, st, ce = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 21), np.uint8))); i = min(range(1, q), key=lambda j: abs(st[j][2] - 50) + 6 * abs(st[j][3] - 9)); return 330 + ce[i][0], 420 + ce[i][1]
def lipped(n, code):
    a = np.ascontiguousarray(cut(n).copy())
    if code in (None, "M"): return a
    import iwry_mouths as IM; x, y = mouth(n); skin = a[int(y) - 16, int(x)][:3][::-1] / 255.; s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, 720, 1280); c = cairo.Context(s); c.translate(x, y); z = .40 * .60 / .58 * 5.9 / 1.5; c.scale(z, z); IM.mouth(M.P.kit.Ctx(c, 0), 0, 0, code, tuple(skin), erase=(24, 9)); s.flush(); return a
def paste(im, cam, n, X, lips=None, left=None):
    a = lipped(n, lips); u = 1.5 / 5.9; (x0, y0), (x1, _) = (M.S.to540((X + (px * 1.5 - 720) / 5.9, 500 - 1650 / 5.9), cam) for px in (0, 720)); x0, x1, y0 = 2 * x0, 2 * x1, 2 * y0; z = (x1 - x0) / 720; A = np.float32([[z, 0, x0], [0, z, y0]]); b = cv2.warpAffine(a, A, (1080, 1920), flags=cv2.INTER_CUBIC).astype(np.float32); t = b[..., 3:].clip(0, 255) / 255
    return (im * (1 - t) + b[..., :3]).clip(0, 255).astype(np.uint8)
