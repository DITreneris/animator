"""*My Turn*, the opening: three stills. python3 opening_stills_v1.py <out dir>
1 "My new star."  2 the wine hits the TV  3 the empty glass, "My turn."  Drawings: ruby_vale.py; Sofía from her clip's own rig; the wine is code."""
import sys, os, cv2, numpy as np, cairo
from ending_v2 import plate, put, draw, INK, W, H, SX0, SX1, SY0, SY1, speech
import ruby_vale as rv
OUT = sys.argv[1]


def cam(im, z, x0, y0): return cv2.resize(im[y0:y0 + int(H / z), x0:x0 + int(W / z)], (W, H), interpolation=cv2.INTER_CUBIC)


VALE = dict(head=(364, 1028, 130), mouth=(399, 1132), chin=(392, 1207)); RUBY = dict(head=(816, 1041, 150), mouth=(801, 1141), chin=(806, 1216))


def shot(im, txt, who, x, cam_=None):
    """the two on the sofa, his or her line under the chin (row `below`, as in Her Version); x = the box's left side, 1080 picture"""
    Z, X0, Y0 = cam_ or (1.10, 62, 330); p = lambda q: ((q[0] - X0) * Z / 2, (q[1] - Y0) * Z / 2); h = p(who["head"]); im = cam(im, Z, X0, Y0)

    def f(c):
        c.scale(2, 2); speech.series_look(); k = dict(below=True, chin=p(who["chin"]))
        b = speech.draw(c, txt, (*h, who["head"][2] * Z / 2), p(who["mouth"]), aim=(p(who["mouth"])[0], p(who["chin"])[1]), pin=x, **k); print(txt, b)
    return draw(im, f)


def empty(im, box):
    """the wine is out of the glass: what is behind the clear part shows through, a last drop stays at the bottom"""
    x0, y0, x1, y1 = box; o = im[y0:y1, x0:x1]; r = o.astype(int); m = ((r[..., 2] > 80) & (r[..., 1] < 70) & (r[..., 0] < 110) & (r[..., 2] - r[..., 1] > 60)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(st[1:, 4]); hull = cv2.convexHull(cv2.findContours((l == k).astype(np.uint8), 0, 1)[0][0])
    a = np.zeros(m.shape, np.uint8); cv2.fillPoly(a, [hull], 255); a = cv2.dilate(a, np.ones((5, 3), np.uint8)); y, x = np.where(a > 0); top, bot = y.min(), y.max(); clear = np.median(o[top - 22:top - 8, (x.min() + x.max()) // 2 - 8:(x.min() + x.max()) // 2 + 6].reshape(-1, 3), 0); print("glass", box, top, bot, clear)
    pool = a.copy(); pool[:int(bot - .20 * (bot - top))] = 0; red = np.median(o[(l == k)], 0); hi = np.zeros_like(a); cx, w = x.min(), np.ptp(x); cv2.ellipse(hi, (int(cx + w * .62), int(top)), (int(w * .50), int((bot - top) * .62)), 0, 130, 178, 255, 5, cv2.LINE_AA)
    for mask, col, al in ((a, clear, 1), (hi, np.array((225, 240, 250)), .75), (pool, red, 1)): q = cv2.GaussianBlur(mask, (0, 0), .8)[..., None] / 255 * al; o[:] = (o * (1 - q) + col * q).astype(np.uint8)
    return im


def wine(im, cx, cy, s):
    """a splash with a thick edge, drops flung out, runs down over the glass, the frame and the console"""
    rng = np.random.default_rng(11); n = 16; P = []
    for i in range(n): a = 2 * np.pi * i / n + rng.uniform(-.06, .06); q = s * (rng.uniform(.98, 1.2) if i % 2 else rng.uniform(.70, .82)); P.append((cx + q * 1.25 * np.cos(a), cy + q * .85 * np.sin(a)))
    runs = [(-.78, .30, 26, 1.35), (-.42, .55, 34, 2.35), (.30, .55, 38, 2.5), (.72, .35, 26, 1.95)]; drops = [(cx + s * 1.25 * d * np.cos(a), cy + s * .9 * d * np.sin(a), q) for d, a, q in [(1.5, -2.5, 17), (1.62, 3.0, 24), (1.3, -1.9, 21), (1.6, 2.6, 12)]]

    def path(c, g):
        c.new_path(); M = [((P[i][0] + P[(i + 1) % n][0]) / 2, (P[i][1] + P[(i + 1) % n][1]) / 2) for i in range(n)]; c.move_to(*M[-1])
        for i in range(n): c.curve_to(*P[i], *P[i], *M[i])
        c.close_path(); c.new_sub_path()
        for dx, dy, w, L in runs: x = cx + dx * s; y = cy + L * s * .85; c.rectangle(x - w / 2, cy + dy * s * .4, w, y - cy - dy * s * .4); c.new_sub_path(); c.arc(x, y, w * .72, 0, 7); c.new_sub_path()
        for x, y, q in drops: c.arc(x, y, q, 0, 7); c.new_sub_path()
        c.set_fill_rule(cairo.FILL_RULE_WINDING)

    def f(c):
        c.set_line_join(1); path(c, 0); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke_preserve(); c.set_source_rgb(.50, .06, .24); c.fill()
        c.set_line_cap(1); c.set_source_rgba(.86, .32, .40, .9); c.set_line_width(10)
        for x0, y0, x1, y1, x2, y2 in ((-.62, -.30, -.40, -.52, -.12, -.52), (.36, 1.2, .355, 1.7, .355, 2.0), (-.47, 1.0, -.47, 1.3, -.47, 1.55)): c.move_to(cx + x0 * s, cy + y0 * s * .8); c.curve_to(cx + x1 * s, cy + y1 * s * .8, cx + x1 * s, cy + y1 * s * .8, cx + x2 * s, cy + y2 * s * .8); c.stroke()
    return draw(im, f)


def one(): return shot(rv.pair("r7", "r1").copy(), "My new star.", VALE, None)
def two(): return shot(rv.pair("r7", "r2").copy(), "She ruined my dress.", RUBY, (172, 502, 464, 555))


def three():
    im, m = plate(); w, h = SX1 - SX0, SY1 - SY0; A = os.path.dirname(os.path.abspath(__file__)) + "/art/"; scr = cv2.resize(cv2.imread(A + "sofia_rays.png"), (w, int(w * 1920 / 1080)))[300:300 + h].copy(); q = cv2.imread(A + "sofia_layer.png", -1); k = .60; q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); a = q[..., 3:] / 255.; xo, yo = w - 648, -238
    x1 = min(w, xo + q.shape[1]); q, a = q[-yo:-yo + h, :x1 - xo], a[-yo:-yo + h, :x1 - xo]; scr[:, xo:x1] = np.clip(scr[:, xo:x1] * (1 - a) + q[..., :3], 0, 255); f = im.copy(); f[SY0:SY1, SX0:SX1] = scr; im = (im * (1 - m) + f * m).astype(np.uint8); return wine(cam(im, 1.12, 58, 60), 470, 420, 170)


def four(): return shot(empty(rv.pair("s2", "p2").copy(), (640, 1080, 800, 1240)), "My turn.", dict(RUBY, chin=(806, 1198)), (327, 508, 467, 561), (1.35, 280, 475))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); I = [one(), two(), three(), four()]
    for n, i in enumerate(I, 1): cv2.imwrite(OUT + "/open_%d.png" % n, i)
    cv2.imwrite(OUT + "/open.png", np.hstack([cv2.resize(i, (675, 1200), interpolation=cv2.INTER_AREA) for i in I]))
