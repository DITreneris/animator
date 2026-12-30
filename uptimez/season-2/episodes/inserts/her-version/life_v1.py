"""Small life on Tomas's drawings (29 Dec, 07:42, his picks): an earring follows a turn of the head and stops, lids close on a thought, the wine answers the hand. No body moves here; everything comes to rest."""
import cv2, numpy as np, math, cairo
from functools import lru_cache
import sheets_v1 as SH
W, H = 1080, 1920; EL = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)); INK = (20, 14, 40)
def mix(a, b, m): m = m[..., None] if m.ndim == 2 else m; return (a * (1 - m) + b * m).clip(0, 255).astype(np.uint8)
def swing(d, hits, period=4.6, damp=2.1):
    """a hanging thing after the hits (drawing, degrees): out, back, a little out, still: over in six drawings"""
    return sum(a * math.exp(-(d - t) / damp) * math.cos(2 * math.pi * (d - t) / period) for t, a in hits if 0 <= d - t < 7)
def comps(m): k, L, S, C = cv2.connectedComponentsWithStats(np.uint8(m)); return [(q, *S[q], *C[q]) for q in range(1, k)], L
# ---------------------------------------------------------------- earrings
@lru_cache(None)
def rings(n):
    """[(pivot, mask of what hangs)] of a drawing"""
    a = SH.frame(n); f = a.astype(int); g = (f[..., 2] > 185) & (f[..., 1] > 120) & (f[..., 0] < 95) & (f[..., 2] - f[..., 0] > 110) & (f[..., 2] - f[..., 1] < 95); g[:1010] = 0; g[1260:] = 0; g[:, :575] = 0; C, L = comps(g); o = []
    for q, x, y, w, h, s, cx, cy in C:
        if not (190 < s < 1500 and h > 1.35 * w and 11 < w < 40 and 24 < h < 66): continue
        up = [c for c in C if c[0] != q and abs(c[6] - cx) < 22 and 18 < y - c[7] < 52 and c[5] > 60 and c[4] < 34 and c[3] < 36]
        piv = (up[0][6], up[0][7]) if up else (cx + 2, y - 26); m = np.zeros((H, W), np.uint8); m[L == q] = 1; m = cv2.dilate(m, EL(9)); y0 = int(piv[1] + (13 if up else 8)); cv2.line(m, (int(piv[0]), y0), (int(cx), y + 4), 1, 7); m[:y0] = 0; o.append(((piv[0], piv[1]), m))
    return o
@lru_cache(None)
def bare(n):
    im = SH.frame(n); u = np.zeros((H, W), np.uint8)
    for _, m in rings(n): u |= m
    if not u.any(): return im
    y, x = np.nonzero(u); s = slice(y.min() - 24, y.max() + 24), slice(x.min() - 24, x.max() + 24); o = im.copy(); o[s] = cv2.inpaint(im[s], cv2.dilate(u[s], EL(5)), 5, cv2.INPAINT_TELEA); return o
def earrings(im, n, deg):
    """im: this drawing (maybe with lips on it already)"""
    if abs(deg) < .6: return im
    o = im
    for (px, py), m in rings(n):
        y, x = np.nonzero(m); s = slice(max(0, y.min() - 26), y.max() + 26), slice(max(0, x.min() - 30), x.max() + 30); A = cv2.getRotationMatrix2D((float(px), float(py)), deg, 1.); e = cv2.GaussianBlur(np.float32(cv2.dilate(m, EL(5))), (0, 0), 1); o = mix(o, bare(n), e); a = cv2.GaussianBlur(np.float32(m), (0, 0), .7); o = mix(o, cv2.warpAffine(SH.frame(n), A, (W, H), flags=cv2.INTER_CUBIC), cv2.warpAffine(a, A, (W, H)))
    return o
# ---------------------------------------------------------------- lids
@lru_cache(None)
def eyes(n):
    """her open eyes in a drawing: [mask of white and iris]"""
    a = SH.frame(n); w = np.uint8(a.min(2) > 205); w[:930] = 0; w[1110:] = 0; w[:, :610] = 0; w[:, 1010:] = 0; w = cv2.morphologyEx(w, cv2.MORPH_CLOSE, EL(31)); C, L = comps(w); C = sorted([c for c in C if c[5] > 700 and 45 < c[3] < 130 and 18 < c[4] < 80], key=lambda c: c[2])[:2]; o = []
    for q, *_ in sorted(C, key=lambda c: c[6]): m = np.uint8(L == q); h = cv2.convexHull(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0][0]); z = np.zeros((H, W), np.uint8); cv2.fillPoly(z, [h], 1); o.append(z)
    return o
def paint(im, f):
    p = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy(); f(cairo.Context(cairo.ImageSurface.create_for_data(p, cairo.FORMAT_ARGB32, W, H))); return p[..., :3].copy()
LASH = ((649, 1043, 736, 1077), (772, 1022, 875, 1064))
@lru_cache(None)
def lash(i):
    """the shut eyes of his drawing p8: (ink, alpha)"""
    x0, y0, x1, y1 = LASH[i]; r = SH.frame("p8")[y0:y1, x0:x1].astype(np.float32); sk = np.median(SH.frame("p8")[1076:1084, 690:720].reshape(-1, 3), 0); return np.uint8((24, 14, 34)), ((sk.mean() - r.mean(2) - 18) / 90).clip(0, 1)
@lru_cache(None)
def outline(n, i):
    """the long dark lines by this eye: the edge of her face and her hair stay when the eye shuts"""
    m = eyes(n)[i]; y, x = np.nonzero(m); y0, y1, x0, x1 = y.min(), y.max(), x.min(), x.max(); d = np.uint8(SH.frame(n).max(2) < 120); d[cv2.dilate(m, EL(17)) > 0] = 0; w = np.zeros_like(d); w[y0 - 55:y1 + 75, x0 - 70:x1 + 71] = d[y0 - 55:y1 + 75, x0 - 70:x1 + 71]; C, L = comps(w); o = np.zeros((H, W), np.uint8)
    for c in C:
        if c[4] > 58: o[L == c[0]] = 1
    return cv2.dilate(o, EL(7))
def blink(im, n, k):
    """k .5 = half, 1 = shut: the lid comes down in its own colour; shut, she has the lashes Tomas's drawing gives her"""
    if k <= 0: return im
    src = SH.frame(n)
    for i, m in enumerate(eyes(n)):
        y, x = np.nonzero(m); x0, x1, y0, y1 = x.min(), x.max(), y.min(), y.max(); c0 = (x0 + x1) // 2; sk = np.median(src[y1 + 12:y1 + 20, c0 - 12:c0 + 12].reshape(-1, 3), 0); p = src[y0 - 24:y0 - 6, c0 - 14:c0 + 14].reshape(-1, 3); p = p[p.mean(1) > 95]; lid = np.median(p, 0) if len(p) > 20 else sk * .86
        if k < 1:
            q = y0 + (y1 - y0) * k; z = cv2.dilate(m, EL(3)); z[int(q):] = 0; im = mix(im, np.full_like(im, lid.astype(np.uint8)), cv2.GaussianBlur(np.float32(z), (0, 0), .8)); a, b = (x0, x1) if i == 0 else (x1, x0); g = 1 if i == 0 else -1
            def f(c): c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*[v / 255 for v in INK[::-1]]); c.set_line_width(7); c.move_to(a - g * 2, q - 3); c.curve_to(a + g * 22, q + 3, b - g * 22, q + 3, b - g * 2, q + 1); c.stroke()
            im = paint(im, f); continue
        z = cv2.dilate(m, EL(27)); z[:y0 - 11] = 0; z[y1 + 9:] = 0; ox = slice(x0 - 21, x0 + 4) if i == 0 else slice(x1 - 4, x1 + 22); t_ = np.zeros((H, W), np.uint8); t_[y0 - 13:y0 + 26, ox] = cv2.dilate(np.uint8(src[y0 - 13:y0 + 26, ox].max(2) < 185), EL(5)); oy = slice(y1 - 6, y1 + 24); ow = slice(x0 - 24, c0 + 8) if i == 0 else slice(c0 - 8, x1 + 25); t_[oy, ow] |= cv2.dilate(np.uint8(np.abs(src[oy, ow].astype(int) - sk).max(2) > 26), EL(5)); t_ *= 1 - outline(n, i); im = mix(im, np.full_like(im, sk.astype(np.uint8)), cv2.GaussianBlur(np.float32(t_), (0, 0), 1.2)); z = cv2.dilate(m, EL(15)); z[:y0 - 7] = 0; z[y1 + 9:] = 0; u = np.clip((np.arange(H) - y0 + 6) / 26., 0, 1)[:, None, None]; col = np.broadcast_to(lid * (1 - u) + sk * u, im.shape); im = mix(im, col, cv2.GaussianBlur(np.float32(z), (0, 0), 1.6)); ink, al = lash(i); h, w = al.shape; sx = (x1 - x0 + 26) / w; A = np.float32([[sx, 0, x0 - (20 if i == 0 else 6)], [0, sx, y0 + (y1 - y0) * .86 - h * sx * .82]]); im = mix(im, np.full_like(im, ink), cv2.warpAffine(al, A, (W, H), flags=cv2.INTER_LINEAR))
    return im
VEYE = ((341, 1016), (449, 1014))
@lru_cache(None)
def veyes(n):
    a = SH.frame(n); g = cv2.GaussianBlur(cv2.cvtColor(a, 6), (0, 0), 1); o = []; t = np.arange(0, 2 * np.pi, np.pi / 60)
    for x, y in VEYE:                                                                     # the ring: the darkest circle near where it always is
        best = min(((np.mean(g[np.int32(y + dy + r * np.sin(t)).clip(0, H - 1), np.int32(x + dx + r * np.cos(t))]), x + dx, y + dy, r) for dx in range(-9, 10) for dy in range(-7, 8) for r in (27, 28, 29, 30, 31, 32)), key=lambda q: q[0]); o.append(best[1:])
    return o
def vblink(im, n, k):
    """Mr. Vale's lid: slow, in the pink of his own lid"""
    if k <= 0: return im
    src = SH.frame(n)
    for i, (x, y, r) in enumerate(veyes(n)):
        lid = np.median(src[int(y - r * .68):int(y - r * .5), int(x - 8):int(x + 8)].reshape(-1, 3), 0) if i == 0 else lid; q = y - r + 2 * r * (.52 + .26 * k)
        def f(c):
            c.save(); c.arc(x, y, r - 1.5, 0, 7); c.clip(); c.rectangle(x - r, y - r, 2 * r, q - y + r); c.set_source_rgb(*[v / 255 for v in lid[::-1]]); c.fill()
            if k >= 1: c.rectangle(x - r, q, 2 * r, 2 * r); c.fill()
            c.set_source_rgb(*[v / 255 for v in INK[::-1]]); c.set_line_width(5); c.move_to(x - r, q); c.curve_to(x - r * .4, q + 4, x + r * .4, q + 4, x + r, q); c.stroke(); c.restore()
        im = paint(im, f)
    return im
def shut(d, *at, slow=False):
    """how far the lids are down: at = first drawing of a blink"""
    T = (.5, 1., 1., 1., .5) if slow else (.5, 1., .5); return max([T[d - t] for t in at if 0 <= d - t < len(T)] + [0.])
# ---------------------------------------------------------------- wine
@lru_cache(None)
def wine(n):
    f = SH.frame(n).astype(int); m = (f[..., 2] > 80) & (f[..., 2] < 185) & (f[..., 1] < 42) & (f[..., 0] < 100) & (f[..., 0] > 18); m[:1000] = 0; m[1530:] = 0; m[:, :470] = 0; C, L = comps(cv2.morphologyEx(np.uint8(m), cv2.MORPH_OPEN, EL(5))); C = [c for c in C if c[5] > 1500 and 50 < c[3] < 120]
    return None if not C else np.uint8(L == max(C, key=lambda c: c[5])[0])
def slosh(im, n, k):
    """the surface tilts k px at the rim, and comes level"""
    m = wine(n)
    if m is None or abs(k) < 1: return im
    o = im.astype(np.float32); y, x = np.nonzero(m); X = np.arange(x.min() + 2, x.max() - 1); T = np.array([np.flatnonzero(m[:, c])[0] for c in X], float); keep = np.abs(T - np.median(T)) < 9; P = np.polyfit(X[keep], T[keep], 2); xc, h = (X[0] + X[-1]) / 2, (X[-1] - X[0]) / 2; col = np.median(im[int(np.median(T)) + 9:int(np.median(T)) + 20, int(xc) - 14:int(xc) + 14].reshape(-1, 3), 0); hi = col * .62 + np.array((170, 140, 225)) * .38
    for c in X:
        t = np.polyval(P, c); s = t + k * (c - xc) / h * min(1, (c - X[0]) / 14., (X[-1] - c) / 8.); a, b = int(t - 16), int(t + 14); yy = np.arange(a, b); bg = im[int(t) - 13:int(t) - 9, c].mean(0); v = np.clip(yy - s + .5, 0, 1)[:, None]; e = np.clip(2.2 - np.abs(yy - s - 1.5), 0, 1)[:, None]; e[:] *= .8; n_ = bg * (1 - v) + col * v; n_ = n_ * (1 - e) + hi * e; lo = im[a:b, c].astype(np.float32); inside = (yy > t - 12)[:, None] & (yy < t + 12)[:, None]; keepb = (np.arange(a, b) > s + 3)[:, None] & (np.arange(a, b) > t + 3)[:, None]; o[a:b, c] = np.where(inside & ~keepb, n_, lo)
    return o.clip(0, 255).astype(np.uint8)
# ---------------------------------------------------------------- the candle on the terrace
@lru_cache(None)
def flame(get, n):
    a = get(n); f = a.astype(int); m = np.uint8((f[..., 2] > 205) & (f[..., 1] > 175) & (f[..., 0] < 120)); m[:1040] = 0; m[1330:] = 0; m[:, :120] = 0; m[:, 420:] = 0; C, L = comps(m); C = [c for c in C if c[5] > 120 and c[4] > c[3]]
    if not C: return None
    c = max(C, key=lambda c: c[5]); m = np.uint8(L == c[0]); m = cv2.dilate(m, EL(9)); s = slice(c[2] - 24, c[2] + c[4] + 24), slice(c[1] - 24, c[1] + c[3] + 24); b = a.copy(); b[s] = cv2.inpaint(a[s], cv2.dilate(m[s], EL(5)), 5, cv2.INPAINT_TELEA); return (c[1] + c[3] / 2., c[2] + c[4] + 2.), m, b, a
FLK = ((0, 1.), (.10, 1.08), (-.06, .95), (.03, 1.12), (-.12, 1.02), (.05, .92), (.0, 1.07), (-.08, 1.1), (.13, .97), (-.03, 1.04))
def candle(im, get, n, d):
    """the flame leans and stretches about its wick, a new shape every second drawing"""
    q = flame(get, n)
    if q is None: return im
    (x, y), m, b, a = q; k, h = FLK[(d // 2) % len(FLK)]; A = np.float32([[1, k, -k * y], [0, h, y * (1 - h)]]); im = mix(im, b, cv2.GaussianBlur(np.float32(cv2.dilate(m, EL(5))), (0, 0), 1)); return mix(im, cv2.warpAffine(a, A, (W, H), flags=cv2.INTER_CUBIC), cv2.warpAffine(cv2.GaussianBlur(np.float32(m), (0, 0), .7), A, (W, H)))
if __name__ == "__main__":
    r = []
    for n in ("p4", "p6", "p7", "l6", "s2", "s3", "s4", "l8"):
        a = SH.frame(n); b = blink(a, n, 1); b = earrings(b, n, 14); b = slosh(b, n, 7); b = vblink(b, n, 1); c = blink(a, n, .5); c = earrings(c, n, -14); c = slosh(c, n, -7); c = vblink(c, n, .5); r.append(np.vstack([z[880:1500, 280:1030] for z in (b, c)])); print(n, len(rings(n)), len(eyes(n)), wine(n) is not None, [tuple(round(v) for v in e) for e in veyes(n)])
    cv2.imwrite("/tmp/cv/bt.jpg", cv2.resize(np.hstack(r[:4]), None, fx=.8, fy=.8)); cv2.imwrite("/tmp/cv/fc.jpg", cv2.resize(np.hstack(r[4:]), None, fx=.8, fy=.8))
