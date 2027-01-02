"""E09 step 4: the stills that were missing. python3 stills6.py [names]  ->  st/<name>.png. 2a 2b 3b 4a 5b 7a 7b 8b 9a 9b"""
import where as WH
import sys; sys.path.insert(0, WH.E); NAMES = sys.argv[1:]; sys.argv = ["x"]
import os, stills4 as S, don_sheet as D, don_curl as C, key as Q, client_still as N, guard_clip2 as G, tv_asset as T, cv2, cairo, numpy as np
from functools import lru_cache
W, H = 1080, 1920; E = WH.E; U = (WH.UZ + "the-blueprint/rough_work/pic_hands/"); I = S.Cam(1, 0, 0, 0, 0)
img = lambda p: cv2.imread(p, -1)
def surf(f):
    z = np.zeros((H, W, 4), np.uint8); x = cairo.Context(cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, W, H)); x.set_line_join(1); x.set_line_cap(1); f(x); return z
def over(o, z): a = z[..., 3:] / 255.; return np.uint8(np.clip(o * (1 - a) + z[..., :3], 0, 255))
@lru_cache(None)
def sg(j=32, side=-1):
    """a bodyguard to the waist, hands folded (uptimez heads_turn_v1): picture 1 = looking right, 32 = ahead; side 1 = mirrored, he looks left"""
    i = cv2.imread((WH.E + "ht/h%03d.png") % j); f = i.astype(np.float32); ex = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), .7); a = np.clip((70 - ex) / 55., 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 2); a[:, 960:] = 0; k, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(a > .3)); m = cv2.dilate(np.uint8(l == 1 + s[1:, 4].argmax()), np.ones((3, 3), np.uint8)); q = np.uint8(np.dstack([f, a * m * 255])); return q if side < 0 else q[:, ::-1]
@lru_cache(None)
def headx(j):
    """how far his face has turned: the middle of his glasses, so that the soot turns with the face (7b)"""
    if j == 0: return headx(32)
    q = sg(j, -1); m = np.uint8((q[..., :3].max(2) < 32) & (q[..., 3] > 200)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((21, 21), np.uint8)); k, l, st, c = cv2.connectedComponentsWithStats(m); g = [i for i in range(1, k) if 260 < c[i][1] < 480 and st[i, 4] > 1500]; return float(np.average([c[i][0] for i in g], weights=[st[i, 4] for i in g])) if g else 0.
@lru_cache(None)
def soot(j, side):
    """black from the fire; clean only where the glasses kept the smoke off"""
    q = (Q.ink(Q.clip(1)) if j == 0 else sg(j, -1)).copy(); f = q[..., :3].astype(np.float32); hh, ww = f.shape[:2]; n = lambda s, seed: cv2.GaussianBlur(np.random.default_rng(seed).normal(size=(hh, ww)).astype(np.float32), (0, 0), s) * s * 3.5
    sk = (f[..., 2] - f[..., 0] > 45) & (q[..., 3] > 100); dark = (f.max(2) < 30) & (q[..., 3] > 200); ys, xs = np.nonzero(sk[:560]); top, bot = ys.min(), ys.max()
    k, l, s, c = cv2.connectedComponentsWithStats(np.uint8(cv2.morphologyEx(np.uint8((f.max(2) < 32) & (q[..., 3] > 200)), cv2.MORPH_OPEN, np.ones((21, 21), np.uint8)))); g = [i for i in range(1, k) if 260 < c[i][1] < 480 and s[i, 4] > 1500]; z = np.zeros((hh, ww), np.uint8)
    for i in g: z |= np.uint8(l == i)
    far = cv2.distanceTransform(np.uint8(z == 0), cv2.DIST_L2, 5); nn = n(15, 5) + .35 * n(5, 6); nn[:580] = cv2.warpAffine(nn, np.float32([[1, 0, headx(j) - headx(32)], [0, 1, 0]]), (ww, hh), borderMode=cv2.BORDER_REFLECT)[:580]; sm = np.clip((nn - .30) * 5, 0, 1) * np.clip((far - 16) / 8, 0, 1)          # grey smudges; the face stays a face
    face = cv2.GaussianBlur(np.float32(sk) * sm, (0, 0), 1)[..., None] * .74; f = f * (1 - face) + np.float32((74, 70, 68)) * face
    wh = (f.min(2) > 150); wh = cv2.GaussianBlur(np.float32(wh) * np.clip((n(12, 8) - .2) * 4, 0, .75), (0, 0), 1)[..., None]; f = f * (1 - wh) + np.float32((96, 92, 90)) * wh
    gr = np.float32((f.max(2) < 60) & (np.mgrid[0:hh, 0:ww][0] > 560)) * np.clip((n(16, 11) - .75) * 3, 0, .42); gr = cv2.GaussianBlur(gr, (0, 0), 2)[..., None]; f = f * (1 - gr) + 120 * gr; q[..., :3] = np.uint8(np.clip(f, 0, 255)); return q if side < 0 else q[:, ::-1]
def long(q, n=900, up=3):
    """the body goes on below the drawing's edge"""
    ys = np.nonzero(q[..., 3].max(1) > 200)[0].max() - up; return np.vstack([q[:ys], np.repeat(q[ys:ys + 1], n, 0)])
def wisp(x, cx, y, h=190, s=1.):
    """a thread of smoke, still going up from his hair"""
    for d, w, al in ((0, 15 * s, .55), (26 * s, 10 * s, .40)):
        x.new_path(); x.move_to(cx + d, y); x.curve_to(cx + d - 46 * s, y - h * .3, cx + d + 50 * s, y - h * .55, cx + d + 4 * s, y - h * (1 if d == 0 else .8)); x.set_source_rgba(.45, .44, .46, al); x.set_line_width(w); x.stroke()
def room(z, cx, cy, sx, sy): c = S.Cam(z, cx, cy, sx, sy); return c, c.room(Q.hall())
def s2a(pic="lid_6.5"):
    r = T.on_hall(img(E + "dad/%s.png" % pic)[..., :3]); c = S.Cam(1.05, 514, 191, 540, 262); o = c.room(r); Y, kd = 1150, .76; s = Q.smiling(); yb = int(Y + 802 * kd); o = c.put(o, Q.cairo_base(W, H, 132, yb), 0, 0, 1); o = c.put(o, Q.border(Q.clean(s)), 132 - 368 * kd, Y - 258 * kd, kd); return c.put(o, s, 381 + 100 - 338 * kd, Y - 228 * kd, kd)
def s2b(pic="say_E"):
    z = 1.42; c = S.Cam(z, 578, 392, 540, 860); o = c.room(T.on_hall(img(E + "dad/lid_6.5.png")[..., :3])); x0, y0, x1, y1 = T.SCR; a, b, d, e = [int(round(v)) for v in (x0 * z + c.x + 9, y0 * z + c.y + 9, x1 * z + c.x - 9, y1 * z + c.y - 9)]; p = pic if isinstance(pic, np.ndarray) else img(E + "dad/%s.png" % pic)[..., :3]; th, tw = p.shape[:2]; cw = int(tw * .53); ch = int(cw * (e - b) / (d - a)); o[b:e, a:d] = cv2.resize(p[215:215 + ch, (tw - cw) // 2:(tw + cw) // 2], (d - a, e - b), interpolation=cv2.INTER_AREA); return o
def turned(q, u):
    """the board round its own foot: u 1 = front, 0 = edge-on, a brown line with a white rim"""
    h, w = q.shape[:2]; n = max(int(w * abs(u)), 1); t = 20
    if u < .12: o = np.zeros((h, 60, 4), np.uint8); ys = np.nonzero(q[..., 3].any(1))[0]; cv2.rectangle(o, (8, int(ys[0]) + 6), (52, int(ys[-1])), (36, 28, 26, 255), -1); cv2.rectangle(o, (14, int(ys[0]) + 12), (46, int(ys[-1]) - 5), (92, 142, 184, 255), -1); cv2.rectangle(o, (14, int(ys[0]) + 12), (21, int(ys[-1]) - 5), (226, 240, 246, 255), -1); return o, 30
    f = cv2.resize(q, (n, h), interpolation=cv2.INTER_AREA); d = int(round(30 * (1 - u * u) ** .5))
    if d < 2: return f, 368 * u
    o = np.zeros((h, n + d, 4), np.float32); a = f[..., 3].astype(np.float32) / 255; side = np.zeros((h, n + d), np.float32); core = side.copy(); e = cv2.erode(np.uint8(a * 255), np.ones((7, 3), np.uint8)).astype(np.float32) / 255          # its thickness: brown, behind, inked at the rim
    for i in range(1, d + 1): side[:, i:i + n] = np.maximum(side[:, i:i + n], a); core[:, i:i + n] = np.maximum(core[:, i:i + n], e) if i < d - 2 else core[:, i:i + n]
    o[..., :3] = np.float32((36, 28, 26)) * (1 - core[..., None]) + np.float32((92, 142, 184)) * core[..., None]; o[..., 3] = side * 255; o[:, :n, :3] = o[:, :n, :3] * (1 - a[..., None]) + f[..., :3] * a[..., None]; o[:, :n, 3] = np.maximum(o[:, :n, 3], f[..., 3]); return np.uint8(np.clip(o, 0, 255)), 368 * u
def s3b(u=0., j=60):
    """the guard has stepped past the real Don, who goes on posing behind him (2 Jan: he was missing here)"""
    c, o = room(1.30, 572, 990, 540, 560); Y, kd, kg = 1150, .76, .73; X = 300; yb = int(Y + 802 * kd); q = Q.smiling(); import donclip; q0 = donclip.phone_mike().copy(); yb_ = np.nonzero((q[..., 3] > 200).sum(1) > 120)[0].max(); lo = np.nonzero((q[yb_ - 24:yb_, :, 3] > 200).sum(0) > 16)[0].min(); q0[yb_ - 112:, :max(lo - 3, 0), 3] = 0; q0[yb_ + 6:, :, 3] = 0; o = S.shadow(o, c, 872, yb - 14, 150, 12); o = c.put(o, q0, 872 - 338 * kd, Y - 12 - 228 * kd, kd)
    b, ax = turned(Q.border(Q.clean(q)), u); o = c.put(o, Q.cairo_base(W, H, X, yb), 0, 0, 1); o = c.put(o, b, X - ax * kd, Y - 258 * kd, kd); g = Q.ink(Q.clip(j)); a = g[:, :, 3] > 128; tip = np.nonzero(a[300:620].any(0))[0].min(); return c.put(o, g, X + 12 - tip * kg, 1738 - box(g)[1] * kg, kg)
def dark(o, k=.20): return np.uint8(np.clip(o * np.float32((.34, .22, .17)) * (k / .20), 0, 255))
def torch(o, cx, cy, r):
    n = dark(o); yy, xx = np.mgrid[0:H, 0:W]; d = np.hypot(xx - cx, (yy - cy) * 1.04); m = np.clip((r - d) / 16 + .5, 0, 1)[..., None]; halo = np.exp(-np.clip(d - r, 0, None) / 70.)[..., None] * .30; l = np.clip(o * np.float32((.86, 1.0, 1.06)) * 1.04, 0, 255); return np.uint8(np.clip(n * (1 - m) + l * m + o * halo * (1 - m), 0, 255))
def s4a(cx=530, cy=790, r=405):
    k = 3.05; c = S.Cam(4.0, 300, 1120, 540, 760); o = c.room(Q.hall()); b = C.big(Q.border(Q.clean(Q.smiling()))[:760], k); o = I.put(o, b, 585 - 396 * k, 930 - 342 * k, 1); return torch(o, cx, cy, r)
@lru_cache(None)
def scrap():
    """all that is left of the board: the grin on a burnt scrap"""
    q = Q.clean(Q.smiling()); h, w = q.shape[:2]; cx, cy = 360, 306; t = np.linspace(0, 2 * np.pi, 46, endpoint=False); g = np.random.default_rng(12); r = 1 + .10 * np.sin(3 * t + .6) + .07 * np.sin(7 * t) + .06 * g.normal(size=46); P = np.c_[cx + 104 * r * np.cos(t), cy + 62 * r * np.sin(t)]; m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32(P * 16)], 255, cv2.LINE_AA, 4)
    f = q[..., :3].astype(np.float32); sk = np.median(f[345:350, 300:330].reshape(-1, 3), 0); keep = np.zeros((h, w), np.uint8); cv2.fillPoly(keep, [np.int32([(305, 287), (427, 287), (424, 306), (408, 330), (366, 340), (324, 330), (308, 306)])], 255); keep = cv2.GaussianBlur(keep, (0, 0), 1)[..., None] / 255.; f = f * keep + sk * (1 - keep); d = cv2.distanceTransform(np.uint8(m > 128), cv2.DIST_L2, 5); n = cv2.GaussianBlur(g.normal(size=(h, w)).astype(np.float32), (0, 0), 4) * 14; u = np.clip((15 + 5 * n - d) / 7, 0, 1)[..., None]; f = f * (1 - u) + np.float32((92, 142, 184)) * u; u = np.clip((9 + 4 * n - d) / 4, 0, 1)[..., None]; f = f * (1 - u) + np.float32((22, 26, 38)) * u; u = np.clip(1 - np.abs(d - 2.5) / 2, 0, 1)[..., None] * (n > -.3)[..., None]; f = f * (1 - u) + np.float32((50, 140, 255)) * u          # skin, brown cardboard, black, a glowing rim
    return np.uint8(np.dstack([np.clip(f, 0, 255), m]))
def s5b(j=143, z=2.0, cy=330):
    """the fire close, Tomas's clip; the camera stands on the head, so the grin stays where the face was"""
    import burn; o = dark(S.Cam(3.3, 596, 1120, 540, 760).room(Q.hall()), .30); yy, xx = np.mgrid[0:H, 0:W]; gl = np.exp(-(((xx - 540) / 560.) ** 2 + ((yy - 900) / 620.) ** 2))[..., None]; o = np.uint8(np.clip(o + gl * (1 - .78 * np.clip((j - 166) / 14., 0, 1)) * np.float32((18, 78, 150)), 0, 255)); q = burn.key(j); return I.put(o, C.big(q[0:900, 660:1260], z), 540 - 300 * z + 10, 900 - cy * z, 1)
def dadq(n): return img(E + "dadp/%s.png" % n)
# ONE TABLE OF SIZES (2 Jan, Tomas: sizes and proportions). Standing height without Don's curl, in one picture at one depth: Don 1.00, a guard .97, Dad .84. Heads keep to it, legs are never lengthened.
GUARD, DAD = .97, .84; DON_K = 1012 * .935          # Don's drawing: 1012 px with the curl, 946 without
def box(q): ys, xs = np.nonzero(q[..., 3] > 60); return ys.min(), ys.max(), xs.min(), xs.max()
@lru_cache(None)
def dadw(n="front"):
    """Dad whole, in his library's own build (sheet T: big head, wide, short legs), with the face that can act (the TV's rig)"""
    t = cv2.imread(U + "father_gemini/library_v2/father_library_T_turn.png")[2:254, 2:254]; q = C.big(Q.flat(cv2.resize(t, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)), 1.5); ak = cv2.GaussianBlur(cv2.dilate(q[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), .8); inn = cv2.GaussianBlur(cv2.erode(q[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))), (0, 0), 1.2)[..., None] / 255.; q[..., :3] = np.uint8(q[..., :3] * inn + np.float32((22, 18, 34)) * (1 - inn)); q[..., 3] = ak; y0, y1, x0, x1 = box(q); hh = (y1 - y0) * .38; top = q[y0:int(y0 + hh * .8), :, 3] > 60; hx = np.nonzero(top.any(0))[0]; w = hx.max() - hx.min(); cx = (hx.max() + hx.min()) / 2
    r = dadq(n); m = np.zeros(r.shape[:2], np.uint8); P = [(337, 176), (265, 180), (200, 238), (184, 312), (190, 396), (226, 394), (262, 441), (322, 471), (388, 465), (420, 447), (446, 412), (456, 393), (489, 388), (490, 318), (474, 240), (410, 180)]; cv2.fillPoly(m, [np.int32([(x / .45, y / .45) for x, y in P])], 255, cv2.LINE_AA); r = r.copy(); r[..., 3] = np.minimum(r[..., 3], m); ry0, ry1, rx0, rx1 = box(r); k = w / float(rx1 - rx0); M = np.float32([[k, 0, cx - (rx0 + rx1) / 2 * k], [0, k, y0 - ry0 * k]]); al = r[..., 3:].astype(np.float32) / 255; c = cv2.warpAffine(np.dstack([r[..., :3] * al, al]), M, q.shape[1::-1], flags=cv2.INTER_AREA); A = c[..., 3:]; out = q.astype(np.float32); out[..., :3] = out[..., :3] * (1 - A) + c[..., :3]; out[..., 3:] = np.maximum(out[..., 3:], A * 255); return np.uint8(np.clip(out, 0, 255))
@lru_cache(None)
def gw(j, side, dirty=True):
    """a guard with folded hands, whole: the head-turn drawing, and under his jacket the legs and shoes of carry_v1 at the same head size"""
    q = soot(j, -1) if dirty else sg(j, -1); y0, y1, x0, x1 = box(sg(32, -1)); i = cv2.imread(U + "big_men_gemini/carry_v1/guards_carry_mom.png"); g = Q.K.green(i).copy(); g[:, 452:] = 0; by0, by1, bx0, bx1 = box(g); hem = 628; L = g[hem - 20:by1 + 2].copy(); r_ = by1 - hem + 20 - 46; L[..., 3][:r_, :228] = 0; L[..., 3][:r_, 400:] = 0; L[..., 3][r_:, :190] = 0          # the legs alone, no hands
    lx = np.nonzero((L[90] [:, 3] > 128))[0]; lw = lx.max() - lx.min(); last = np.nonzero(q[y1 - 6, :, 3] > 128)[0]; k = (last.max() - last.min()) / float(lw); z = np.zeros((y1 + int((by1 - hem) * k) + 20, q.shape[1], 4), np.uint8); M = np.float32([[k, 0, last.mean() - lx.mean() * k], [0, k, y1 - 30 - 20 * k]]); a = L[..., 3:].astype(np.float32) / 255; c = cv2.warpAffine(np.dstack([L[..., :3] * a, a]), M, z.shape[1::-1], flags=cv2.INTER_CUBIC); A = np.clip(c[..., 3:], 0, 1); z = np.dstack([np.clip(c[..., :3] / np.maximum(A, .01), 0, 255), A * 255]); u = q[:y1 - 4].astype(np.float32); ua = u[..., 3:] / 255; z[:y1 - 4, :, :3] = z[:y1 - 4, :, :3] * (1 - ua) + u[..., :3] * ua; z[:y1 - 4, :, 3:] = np.maximum(z[:y1 - 4, :, 3:], u[..., 3:]); z = np.uint8(z); return z if side < 0 else z[:, ::-1]
@lru_cache(None)
def smoked(side):
    """Tomas's Gemini drawing G2 (2 Jan 08:36): a guard black from the fire, whole; side -1 = the left one, 1 = the right one"""
    i = cv2.imread((WH.E + "sheets/guards_sooty.jpg")); m = i.shape[1] // 2; i = i[:, :m] if side < 0 else i[:, m:]; f = i.astype(np.float32); ex = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), .7); a = np.clip((150 - ex) / 110., 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 4); e = a[..., None]; f = np.where(e > .97, f, f * e + np.float32((16, 14, 16)) * (1 - e)); k, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(a > .15)); g = cv2.dilate(np.uint8(l == 1 + st[1:, 4].argmax()), np.ones((3, 3), np.uint8)); return np.uint8(np.dstack([np.clip(f, 0, 255), a * g * 255]))
@lru_cache(None)
def smoked_turn(i, side):
    """the same guard while his head turns: Tomas's clip (08:41, sg/), frame i; the head and shoulders are the clip's, all below is the still's own drawing"""
    q = smoked(side); h, w = q.shape[:2]; f = cv2.imread(E + "sg/%03d.png" % i); f = (f[:, :640] if side < 0 else f[:, 640:]).astype(np.float32); ex = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); ex = cv2.GaussianBlur(cv2.resize(ex, (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 1.5); a = np.clip((95 - ex) / 60., 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 4); f = np.clip(cv2.resize(f, (w, h), interpolation=cv2.INTER_CUBIC), 0, 255); f = cv2.bilateralFilter(np.uint8(f), 9, 26, 5).astype(np.float32); f = np.clip(f + .7 * (f - cv2.GaussianBlur(f, (0, 0), 1.6)), 0, 255); e = a[..., None]; f = np.where(e > .97, f, f * e + np.float32((16, 14, 16)) * (1 - e)); k, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(a > .15)); a = a * cv2.dilate(np.uint8(l == 1 + st[1:, 4].argmax()), np.ones((3, 3), np.uint8)); u = np.clip((np.arange(h) - 470) / 14., 0, 1)[:, None, None]; return np.uint8(np.clip(np.dstack([f, a * 255]) * (1 - u) + q * u, 0, 255))
def whole(o, q, cx, yb, h, ref=None):
    """feet on yb, h px tall; centred on the head"""
    y0, y1, x0, x1 = box(q); k = h / float(y1 - y0); hx = np.nonzero((q[y0:y0 + int((y1 - y0) * .2), :, 3] > 60).any(0))[0]; return I.put(o, q, cx - (hx.min() + hx.max()) / 2 * k, yb - y1 * k, k)
def s7a(dadn="front"):
    c, o = room(1.62, 520, 1500, 540, 1120); yb = 1392; HT = 946 * 790 / 1078. * 1.62 * .93          # they stand half a step behind Don
    for x_, w_ in ((96, 150), (330, 170), (700, 150)): o = S.shadow(o, I, x_, yb - 2, w_, 13)
    o = whole(o, smoked(-1), 92, yb - 16, HT * GUARD); o = whole(o, smoked(1), 700, yb - 16, HT * GUARD); o = whole(o, dadw(dadn), 340, yb, HT * DAD); t = yb - 16 - HT * GUARD; o = over(o, surf(lambda x: (wisp(x, 70, t + 6, 120, .8), wisp(x, 722, t + 6, 120, .8))))
    k = 790 / 1078.; FL = S.FLOOR; x0 = 452; h = S.heap(372, FL - 2, 128, 62); h = np.dstack([np.uint8(np.clip(h[..., :3] / np.maximum(h[..., 3:] / 255., 1e-3), 0, 255)), h[..., 3:]]); o = S.shadow(o, c, x0 + 380 * k, FL, 200, 15); o = c.put(o, h, 0, 0, 1); return c.put(o, D.cut(4), x0, FL + 6 - 882 * k, k)
def s7b(j=1, dadn="up"):
    c, o = room(1.62, 560, 1700, 540, 1440); yb = 1470; HT = 1130
    for x_, w_ in ((226, 190), (540, 180), (854, 190)): o = S.shadow(o, I, x_, yb - 4, w_, 14)
    o = whole(o, gw(j, -1), 226, yb - 22, HT * GUARD); o = whole(o, gw(j, 1), 854, yb - 22, HT * GUARD); o = whole(o, dadw(dadn), 540, yb, HT * DAD); t = yb - 22 - HT * GUARD; return over(o, surf(lambda x: (wisp(x, 186, t + 8, 130), wisp(x, 880, t + 8, 120))))
def s4b(sq=1., beam=0., dy=0.):
    """night: he has jumped; the torch in his hand lights the way to the grin"""
    import g1_sheet as G1; c = S.Cam(1.62, 560, 1700, 540, 1440); o = dark(c.room(Q.hall()), .34); q = G1.carry(); k = 1.06; x, y = 34, 300 + dy; f = q[..., :3].astype(np.float32) * np.float32((1.0, .92, .88)) + np.float32((26, 16, 12)); n = np.dstack([np.uint8(np.clip(f, 0, 255)), q[..., 3]]); fy = y + 1186 * k; tx, ty = x + 905 * k, fy - (1186 - 412) * k * sq; z = np.zeros((H, W), np.float32); cv2.fillPoly(z, [np.int32([(tx, ty - 34), (W + 40, ty - 170 + beam), (W + 40, ty + 190 + beam), (tx, ty + 34)])], 1); z = cv2.GaussianBlur(z, (0, 0), 6)[..., None]; o = S.shadow(o, I, x + 400 * k, fy, 260, 16, .5); o = np.uint8(np.clip(o + z * np.float32((70, 120, 130)), 0, 255)); al = n[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([n[..., :3] * al, al]), np.float32([[k / sq ** .5, 0, x + 400 * k * (1 - 1 / sq ** .5)], [0, k * sq, fy - 1186 * k * sq]]), (W, H), flags=cv2.INTER_LINEAR); return np.uint8(np.clip(o * (1 - w[..., 3:]) + w[..., :3], 0, 255))
def s8b(dadn="down", dy=0):
    c, o = room(3.0, 560, 1120, 540, 760); q = dadw(dadn); y0, y1, x0, x1 = box(q); k = 2650 / float(y1 - y0); return I.put(o, q, 540 - (x0 + x1) / 2 * k, 330 + dy - y0 * k, k)
@lru_cache(None)
def carriers():
    """the two guards who carry (carry_v1), what they carry taken out; the hands that hold, apart"""
    i = cv2.imread(U + "big_men_gemini/carry_v1/guards_carry_mom.png"); q = Q.K.green(i).copy(); f = lambda P: np.int32([(100 + x / 1.8, 500 + y / 1.8) for x, y in P]); hl = [(588, 176), (640, 74), (662, 92), (688, 92), (694, 128), (742, 136), (802, 140), (802, 166), (764, 192), (700, 199), (640, 182)]; hr = [(1414, 168), (1368, 78), (1350, 92), (1290, 100), (1262, 128), (1250, 148), (1204, 146), (1206, 168), (1250, 196), (1310, 206), (1370, 184)]
    m = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(m, [f(hl)], 255, cv2.LINE_AA); cv2.fillPoly(m, [f(hr)], 255, cv2.LINE_AA); hands = q.copy(); hands[..., 3] = np.minimum(hands[..., 3], m); w = q.shape[1]; m = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(0, 0), (452, 0), (452, 505), (466, 545), (448, 606), (420, 610), (420, 941), (0, 941)])], 255, cv2.LINE_AA); cv2.fillPoly(m, [f(hl)], 255, cv2.LINE_AA); b = q.copy(); b[..., 3] = np.minimum(b[..., 3], m); m = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(m, [f(hl)], 255, cv2.LINE_AA); h = q.copy(); h[..., 3] = np.minimum(h[..., 3], m)          # one guard and his mirror picture: the other one was half behind the armchair
    both = lambda z: (lambda o: (lambda r: np.where(r[..., 3:] > o[..., 3:], r, o))(np.roll(z[:, ::-1], 1314 - w, 1)))(z); return both(b), both(h)
def s9a(dy=26):
    """the new one is set down; the last bit to the floor"""
    c, o = room(1.17, 540, 990, 540, 420); b, h = carriers(); k = .955; x, y = 540 - 657 * k, 1352 - box(b)[1] * k; kd = .76 * 1.10; X = 552; F = 1362 - dy; o = S.shadow(o, I, 250, 1352, 130, 12); o = S.shadow(o, I, 840, 1352, 130, 12); o = S.shadow(o, I, X, 1372, 200, 12); o = I.put(o, b, x, y, k)
    o = I.put(o, Q.cairo_base(W, H, 540, 1362), X - 540, -dy, 1); o = I.put(o, Q.border(Q.clean(Q.smiling())), X - 368 * kd, F - 1060 * kd, kd); return I.put(o, h, x, y, k)
@lru_cache(None)
def payer():
    i = cv2.imread((WH.UZ + "the-blueprint/rough_work/gags/library_v1/dad_pays/first.png")); f = i.astype(np.float32); ex = cv2.GaussianBlur(np.minimum(f[..., 0], f[..., 2]) - f[..., 1], (0, 0), .7); a = np.clip((200 - ex) / 110., 0, 1); e = (a < .97)[..., None]; f = np.where(e, np.float32((18, 16, 40)), f); k, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(a > .3)); return np.uint8(np.dstack([f, a * np.uint8(l == 1 + s[1:, 4].argmax()) * 255]))[:, 540:1380]
def s9b():
    """he pays: the stack goes on the hall's own brown bench"""
    c, o = room(2.0, 560, 1100, 540, 700); q = payer(); k = 1.16; o = I.put(o, q, 540 - 430 * k, 1380 - 1076 * k, k); B = np.median(Q.hall()[1530:1590, 60:200].reshape(-1, 3), 0)[::-1] / 255.
    def bench(x):
        x.rectangle(-20, 1376, 1120, 600); x.set_source_rgb(*B); x.fill_preserve(); x.set_source_rgb(.11, .09, .10); x.set_line_width(9); x.stroke(); x.rectangle(40, 1436, 1000, 600); x.set_source_rgb(*[v * 1.35 for v in B]); x.set_line_width(5); x.stroke()
    return over(o, surf(bench))
if __name__ == "__main__":
    os.makedirs(E + "st", exist_ok=True)
    for n in NAMES or "2a 2b 3b 4a 4b 5b 7a 7b 8b 9a 9b".split(): cv2.imwrite(E + "st/%s.png" % n, globals()["s" + n]())
    b, h = carriers(); g = lambda q: np.uint8(q[..., :3] * (q[..., 3:] / 255.) + np.float32((150, 120, 190)) * (1 - q[..., 3:] / 255.)); cv2.imwrite("/tmp/car.jpg", np.hstack([g(b), cv2.resize(g(h)[500:650, 400:950], None, fx=2.5, fy=2.5)[:941]]) if 0 else g(h)[480:640, 380:950])
