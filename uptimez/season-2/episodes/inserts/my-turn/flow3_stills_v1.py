"""*My Turn*, third edition (Tomas, 31 Dec, 9:07 "Taip"): four stills of the new scenes.  python3 flow3_stills_v1.py <out dir>
1 the interview  2 Vale and Sofía, one jealous face  3 Dad pays, one pile per tap  4 the giant TV. Everything from the libraries; code only places it."""
import sys, os, glob, cv2, numpy as np, cairo
import ending_v2 as E
from ending_v2 import S2, W, H, INK, size, put, draw, vale_taps, ruby_talk, speech, don_sings, SX0, SX1, SY0, SY1, T
for d in ("/episodes/inserts/word-of-mouth", "/ruby-tv/03-dad", ""): sys.path.append(S2 + d)
sys.path.append(os.path.dirname(glob.glob(S2 + "/**/rtvcap.py", recursive=True)[0])); import rtvcap, money_tower as MT
LIB = E.CANON + "/../the-blueprint/rough_work/pic_hands/"; OUT = sys.argv[1]
wood = [c / 255 for c in vale_taps.WOOD["tap"][::-1]]


def magenta(p):
    a = cv2.imread(p).astype(np.float32); m = np.clip((np.minimum(a[..., 0], a[..., 2]) - a[..., 1] - 75) / 120, 0, 1); q = 1 - m; fg = np.clip((a - m[..., None] * np.array((255, 0, 255), np.float32)) / np.maximum(q, 1 / 255)[..., None], 0, 255); return np.dstack([fg, q * 255]).astype(np.uint8)


def sofia(n):
    """her cell of the face sheet, the grey ground and the label out"""
    i = cv2.imread(LIB + "sofia_gemini/library_v3/faces/faces_B_348-359.png"); h, w = i.shape[:2]; k = n - 348; c = i[k // 4 * h // 3 + 2:(k // 4 + 1) * h // 3 - 3, k % 4 * w // 4 + 3:(k % 4 + 1) * w // 4 - 4]; c = cv2.bilateralFilter(cv2.resize(c, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC), 9, 24, 6)
    g = c.astype(int); bg = ((g.min(2) > 175) & (g[..., 0] > g[..., 2] + 4)).astype(np.uint8); red = cv2.dilate(((g[..., 2] > g[..., 1] + 60) & (np.arange(c.shape[0])[:, None] < 100) & (np.arange(c.shape[1]) < c.shape[1] * .56)).astype(np.uint8), np.ones((15, 15), np.uint8)); bg |= red
    n_, l = cv2.connectedComponents(bg, connectivity=4); out = set(np.unique(np.r_[l[0], l[:, 0], l[:, -1], l[-1, :60], l[-1, -60:]])) - {0}; st = cv2.connectedComponentsWithStats(bg, connectivity=4)[2:]; HH = c.shape[0]; out |= {k for k in range(1, n_) if st[0][k, 4] > 40 and not (.34 * HH < st[1][k][1] < .56 * HH) and np.median((g[..., 0] - g[..., 2])[l == k]) > 7}; a = (~np.isin(l, list(out))).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n_, l, st, _ = cv2.connectedComponentsWithStats(a); a = cv2.erode((l == 1 + np.argmax(st[1:, 4])).astype(np.uint8), np.ones((5, 5), np.uint8))
    return np.dstack([c, cv2.GaussianBlur(a * 255, (0, 0), 1)])


def vale(im, t, face, cx, k):
    """him at the table line T, any size; cx = his middle"""
    X, Y = cx - int(969 * E.K * k), T - int(873 * E.K * k); put(im, size(E.body(E.finger(t)), int(E.body(E.finger(t)).shape[0] * k)), X, Y); g = 1.756 * k; put(im, size(E.face(face)[4:314], int(310 * g)), cx - int(160.5 * g), Y + int(33.8 * E.K * k) - int(6 * g)); return im


def one():
    bg = cv2.imread(S2 + "/episodes/inserts/word-of-mouth/wom_zoe/ruby_studio_plate.png"); k = H / bg.shape[0]; im = cv2.resize(bg, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); x = (im.shape[1] - W) // 2; im = im[:, x:x + W].copy()
    q, _ = don_sings.don(E.SONG0 + 4.3 * E.B); y0, y1, x0, x1 = (lambda y, x: (y.min(), y.max() + 1, x.min(), x.max() + 1))(*np.where(q[..., 3] > 40)); put(im, size(q[y0:y1, x0:x1], 1600), -110, 400); put(im, size(ruby_talk.frame("who", 130), 1560), 395, 440)
    return rtvcap.cap(im, "", "Are you a star now, Don?")


def two():
    t = 5 * E.B; im = E.world(t); s = size(sofia(355), 730); put(im, s, 428, T - 726)

    def tab(c): c.rectangle(0, T, W, 60); c.set_source_rgb(*wood); c.fill(); c.set_source_rgb(*INK); c.set_line_width(9); c.move_to(0, T); c.line_to(W, T); c.stroke()
    return vale(draw(im, tab), t, 37, 306, .74)


def three():
    im = E.world(5 * E.B); d = magenta(S2 + "/ruby-tv/03-dad/gemini/dad_one_take.jpg"); s = 1330; d = cv2.resize(d, (s, s), interpolation=cv2.INTER_AREA); top = T + 66 - s; cut = T - top; d[cut:, int(s * .29):, 3] = 0; put(im, d, 0, top)
    def f(c):
        c.set_source_rgb(*INK); c.set_line_width(9); c.move_to(int(s * .29), T); c.line_to(W, T); c.stroke()
        for x, y, n in ((560, 1560, 13), (800, 1590, 13), (330, 1620, 9)): MT.tower(c, x, y, n, seed=5 + x)
    return draw(im, f)


def four():
    im = E.world(5 * E.B); old = im.copy(); X0, X1 = 40, 1040; fr = old[SY0 - 40:SY1 + 40].copy(); a, b = 90, 1190                    # the same TV, its screen made far taller
    mid = cv2.resize(old[SY0 + 200:SY0 + 240], (W, b - a)); im[a:b] = mid; im[a - 40:a] = old[SY0 - 40:SY0]; foot = old[SY1:SY1 + 40].copy(); foot[:, 110:960] = foot[:, 560:561]; im[b:b + 40] = foot; h, w = b - a, SX1 - SX0
    bg = cv2.imread(S2 + "/episodes/inserts/word-of-mouth/wom_zoe/ruby_studio_plate.png"); k = (w + 2) / bg.shape[1]; scr = cv2.resize(bg, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[:h, :w].copy(); q, _ = don_sings.don(E.SONG0 + 5.25 * E.B); y0, y1, x0, x1 = (lambda y, x: (y.min(), y.max() + 1, x.min(), x.max() + 1))(*np.where(q[..., 3] > 40)); put(scr, size(q[y0:y1, x0:x1], 1900), -110, 60); m = E.memo("plate", E.plate)[1][SY0 + 200:SY0 + 201, SX0:SX1]; im[a:b, SX0:SX1] = (im[a:b, SX0:SX1] * (1 - m) + scr[:h, :w] * m).astype(np.uint8)
    def tab(c): c.rectangle(0, T, W, 380); c.set_source_rgb(*wood); c.fill()
    draw(im, tab); return vale(im, 5 * E.B, 37, 540, .60)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); I = [one(), two(), three(), four()]
    for n, i in enumerate(I, 1): cv2.imwrite(OUT + "/f3_%d.png" % n, i)
    cv2.imwrite(OUT + "/f3.png", np.hstack([cv2.resize(i, (675, 1200), interpolation=cv2.INTER_AREA) for i in I]))
