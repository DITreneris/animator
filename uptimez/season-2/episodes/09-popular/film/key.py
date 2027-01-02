"""E09 step 2, the key picture, beat 3: "Which one?". Work frame from the libraries: two star Dons (rapper_v1), one of them cardboard, Dad (reference), a guard (sheet D, cell 6)."""
import where as WH
import os, sys, cv2, cairo, numpy as np
F8 = WH.F8; sys.path.insert(0, F8); _a = sys.argv; sys.argv = ["x"]
import paths, plate as K, speech
H8 = (WH.UZ + "the-blueprint/rough_work/pic_hands/"); W, H = 1080, 1920
def solid(q):
    n, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(q[..., 3] > 60)); m = cv2.dilate(np.uint8(l == 1 + s[1:, 4].argmax()), np.ones((3, 3), np.uint8)); q = q.copy(); q[..., 3] *= m; return q
def star():
    q = solid(K.green(cv2.imread(H8 + "don_gemini/rapper_v1/don_Aplus_green.png")))[40:1070, 620:1360]; return q
def grin(q, cx, cy, k=1.):
    """the library's grin (face 36) in place of the singing mouth"""
    f = cv2.imread(WH.REPO + "uptimez/the-review/don_faces/gemini/cut/36.png", -1); h = f.shape[0]; ys, xs = np.nonzero(f[int(h * .53):, :, 3] > 60); ys = ys + int(h * .53); m = f[ys.min() - 2:ys.max() + 3, xs.min() - 2:xs.max() + 3]; k = k * 118 / m.shape[1]; m = cv2.resize(m, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    q = q.copy(); y0, x0 = int(cy - m.shape[0] / 2), int(cx - m.shape[1] / 2); r = q[y0:y0 + m.shape[0], x0:x0 + m.shape[1]]; a = m[..., 3:] / 255.; r[..., :3] = np.uint8(r[..., :3] * (1 - a) + m[..., :3] * a); return q
def flat(x, tol=26):
    """a figure off a plain ground with a soft shadow"""
    f = x.astype(int); bg = np.median(f[:20, :20].reshape(-1, 3), 0); g = (np.abs(f - bg).max(2) < tol) | ((f.max(2) - f.min(2) < 32) & (f.min(2) > 140) & (f[..., 0] >= f[..., 2] - 4)); n, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(g), connectivity=4); e = np.unique(np.r_[l[0], l[:, 0], l[:, -1]]); m = np.uint8(~np.isin(l, e[e > 0])); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); return solid(np.dstack([x, cv2.GaussianBlur(m * 255, (0, 0), .8)]))
def border(q, w=9):
    """cardboard: a white cut edge all round"""
    q = q.copy(); low = q[480:, :170, 3]; low[:] = np.minimum(low, cv2.dilate(cv2.morphologyEx(low, cv2.MORPH_OPEN, np.ones((19, 19), np.uint8)), np.ones((5, 5), np.uint8))); q = solid(q)          # the microphone's loose cable is not cut out in cardboard
    p = cv2.copyMakeBorder(q, 30, 30, 30, 30, cv2.BORDER_CONSTANT); a = p[..., 3]; e = lambda r: cv2.GaussianBlur(cv2.morphologyEx(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)), (0, 0), .8)
    o = np.zeros_like(p); o[..., :3] = (36, 28, 26); sh = lambda m, d: np.maximum.reduce([cv2.warpAffine(m, np.float32([[1, 0, t], [0, 1, t * .35]]), m.shape[::-1]) for t in range(d + 1)])          # the board's thickness, brown, on its right side
    o[..., 3] = sh(e(w + 4), 13); b = sh(e(w), 13)[..., None] / 255.; o[..., :3] = np.uint8(o[..., :3] * (1 - b) + np.float32((92, 142, 184)) * b); ln = np.clip(e(w + 2).astype(int) - e(w), 0, 255)[..., None] / 255.; o[..., :3] = np.uint8(o[..., :3] * (1 - ln) + np.float32((36, 28, 26)) * ln); i = e(w)[..., None] / 255.; o[..., :3] = np.uint8(o[..., :3] * (1 - i) + np.float32((226, 240, 246)) * i); k = a[..., None] / 255.; o[..., :3] = np.uint8(o[..., :3] * (1 - k) + p[..., :3] * k); return o
def dad():
    q = flat(cv2.imread(H8 + "father_gemini/father_reference_front.png")); return np.vstack([q[:1250], np.repeat(q[1250:1251], 360, 0), q[1250:]])          # he stands on the floor behind them; only the knees of it are ever seen
def guard():
    c = cv2.imread(H8 + "big_men_gemini/library_v1/guard_library_D_basic.png"); n = c.shape[0] / 4; g = c[int(n) + 4:int(2 * n) - 3, int(n) + 4:int(2 * n) - 3]; g = cv2.resize(g, None, fx=3, fy=3, interpolation=cv2.INTER_LANCZOS4); q = cv2.copyMakeBorder(flat(g, 34), 0, 0, 40, 0, cv2.BORDER_CONSTANT); hole = (q[..., :3].min(2) > 150) & (q[..., 0].astype(int) - q[..., 2] > 4) & (np.mgrid[0:q.shape[0], 0:q.shape[1]][0] > 560); q[..., 3][cv2.dilate(np.uint8(hole), np.ones((5, 5), np.uint8)) > 0] = 0
    ys = np.nonzero(q[430:640, 44, 3] > 128)[0] + 430; ys = ys[ys < ys[0] + 60]; c, h = (ys[0] + ys[-1]) // 2, (ys[-1] - ys[0]) // 2          # the cell cut off the tip of his finger
    t = np.zeros_like(q); cv2.ellipse(t, (44, int(c)), (30, int(h)), 0, 90, 270, (22, 20, 24, 255), -1, cv2.LINE_AA); cv2.ellipse(t, (44, int(c)), (23, int(h) - 8), 0, 90, 270, tuple(int(v) for v in np.median(q[c - 5:c + 5, 60:90, :3].reshape(-1, 3), 0)) + (255,), -1, cv2.LINE_AA); q[:, :44] = t[:, :44]; return q
def clip(j=41):
    """the guard from Tomas's second clip (guard_clip2.py), whole, one still camera; frame 41 = he says it"""
    import guard_clip2 as G; p = G.still(j); return np.uint8(np.dstack([np.clip(p[..., :3] / np.maximum(p[..., 3:] / 255., 1e-3), 0, 255), p[..., 3:]]))
def clean(q):
    """the cardboard's shirt has no stain: the real one's has"""
    q = q.copy(); z = np.zeros(q.shape[:2], bool); z[545:655, 288:400] = True; f = q[..., :3].astype(int); red = z & (f[..., 2] - f[..., 1] > 45) & (np.abs(f[..., 1] - f[..., 0]) < 45) & (f[..., 2] > 130); m = (cv2.dilate(np.uint8(red), np.ones((5, 5), np.uint8)) > 0) & z & (f[..., 2] > 130) & ~((f[..., 1] - f[..., 0] > 45)); q[..., :3][m] = np.median(f[z & (f.min(2) > 225)], 0); return q
def hall():
    """the season's locked hall (D); its plant is carried out for this episode, it stood behind the bubble"""
    return cv2.imread((WH.E + "hall_v3.png"))          # Tomas's polished hall, its TV included
def ink(q, w=4):
    """a clip's figure brought to the drawings' own hardness: flat paint, crisp lines, one dark outline all round"""
    f = cv2.bilateralFilter(q[..., :3].copy(), 9, 26, 7).astype(np.float32); f = np.clip(f + 1.1 * (f - cv2.GaussianBlur(f, (0, 0), 2.6)), 0, 255); a = q[..., 3]; A = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * w + 1,) * 2)), (0, 0), .8); m = cv2.GaussianBlur(cv2.erode(np.float32(a > 225), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), .9)[..., None]; w_ = np.float32((q[..., :3].min(2) > 130) & (a > 120)); w_[400:] = 0; w_[:200] = 0; w_[:, :1002] = 0; m = np.maximum(m, cv2.GaussianBlur(w_, (0, 0), .7)[..., None]); return np.dstack([np.uint8(f * m + np.float32((20, 18, 30)) * (1 - m)), A])
def cairo_base(w, h, cx, y):
    """the cardboard's own foot, brown, on the floor"""
    z = np.zeros((h, w, 4), np.uint8); x = cairo.Context(cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, w, h)); x.set_line_join(1)
    for p, col in (([(cx + 30, y - 250), (cx + 150, y + 6), (cx + 30, y + 6)], (.60, .45, .28)), ([(cx - 150, y - 4), (cx + 140, y - 4), (cx + 168, y + 22), (cx - 178, y + 22)], (.72, .56, .36))):
        x.move_to(*p[0]); [x.line_to(*v) for v in p[1:]]; x.close_path(); x.set_source_rgb(*col); x.fill_preserve(); x.set_source_rgb(.10, .11, .14); x.set_line_width(5); x.stroke()
    return z
def smiling():
    q = star(); sk = q[345:352, 300:340, :3].reshape(-1, 3); sk = np.median(sk, 0); m = np.zeros(q.shape[:2], np.uint8); cv2.ellipse(m, (341, 311), (29, 32), 0, 0, 360, 255, -1); a = cv2.GaussianBlur(m, (0, 0), 1)[..., None] / 255.; q[..., :3] = np.uint8(q[..., :3] * (1 - a) + sk * a); return grin(q, 366, 312, .95)
def put(p, q, x, y, k):
    a = q[..., 3:].astype(np.float32) / 255; c = cv2.warpAffine(np.dstack([q[..., :3] * a, a * 255]), np.float32([[k, 0, x], [0, k, y]]), (W, H), flags=cv2.INTER_LINEAR); return np.uint8(np.clip(p * (1 - c[..., 3:] / 255) + c[..., :3], 0, 255))
def key(words=True):
    r = hall(); s = smiling(); c = border(clean(s))          # the season's locked hall (D)
    m = np.uint8((np.abs(r.astype(int) - 46).max(2) < 16)); m[:255] = 0; m[712:] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))); m = np.uint8(l == 1 + st[1:, 4].argmax()); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8)); ys, xs = np.nonzero(m); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    t = cv2.imread((WH.E + "dad_club_brow.png")); th, tw = t.shape[:2]; cw = int(tw * .74); ch = int(cw * (y1 - y0) / (x1 - x0)); pic = r.copy(); pic[y0:y1, x0:x1] = cv2.resize(t[20:20 + ch, (tw - cw) // 2:(tw + cw) // 2], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); al = cv2.GaussianBlur(np.float32(m), (0, 0), .7)[..., None]; r = np.uint8(r * (1 - al) + pic * al)
    Y, kd, kg = 1150, .76, .80          # one row: the cardboard, the real one, two guards; Dad on the screen from his club
    f = cairo_base(W, H, 132, int(Y + 802 * kd)); r = put(r, f, 0, 0, 1)
    g2 = clip(1); g2[640:, :862][g2[640:, :862, 2] > 90] = 0          # his far hand would peep out between the first one's legs
    o = put(r, c, 132 - 368 * kd, Y - 258 * kd, kd); o = put(o, ink(g2), 1000 - 947 * .81, Y - 6 - 372 * .81, .81); o = put(o, ink(clip()), 870 - 949 * kg, Y - 372 * kg, kg)
    o = put(o, s, 381 - 338 * kd, Y - 228 * kd, kd)
    if words:
        speech.series_look(); speech.MAX_W[0] = 100; z = np.zeros((H, W, 4), np.uint8); x = cairo.Context(cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, W, H)); x.scale(2, 2); print(speech.draw(x, "Which\none?", (435, 514, 50), mouth=(435, 525), others=[(66, 575, 52), (190, 575, 52)], avoid=[(200, 548, 380, 610)], safe=(18, 96, 522, 720))); a = z[..., 3:] / 255.; o = np.uint8(np.clip(o * (1 - a) + z[..., :3], 0, 255))
    return o
TV = (152, 265, 927, 696)
if __name__ == "__main__": cv2.imwrite((WH.E + "E09_pagrindinis_kadras.png"), key())
