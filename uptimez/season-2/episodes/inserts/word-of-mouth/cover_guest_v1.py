"""Word of Mouth "Be My Guest": three covers (Tomas, 25 Dec 07:29), each its own emotion / conflict / object, drawn from the film's figures and props, no film frame.
  A "BE MY GUEST."      smug against clueless: his finger on the button, Don talks on, the meter says what it costs
  B "I'M NOT PAYING!"   panic: Don against a receipt longer than he is
  C "DAD PAYS."         deadpan against chatter: Father counts notes, Don talks behind him
    RW=/tmp/rw E02_CUT=... python3 cover_guest_v1.py -> covers/cover_guest_{A,B,C}_v1.png + the checks, /tmp/Be_My_Guest_virseliai_ABC.png"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.argv = sys.argv[:1]; sys.path.insert(0, H)
import cv2, cairo, numpy as np
import wom_guest_cut_v11 as F, wom_guest_board_v3 as Q, wom_guest_board_v4 as M
sys.path.insert(0, os.path.join(H, "..", "..", "..", "ruby-tv")); sys.argv = [sys.argv[0], "/tmp", "/tmp", "/tmp"]
import cover_hero_v1 as HC
G, B1, txt, paint = F.G, F.B1, Q.txt, Q.paint; W, HH, OUT = 1080, 1920, os.path.join(H, "covers"); HC.OUT = OUT; INK = (.12, .07, .08); RED = (.80, .10, .10)


def wall(col, cy=900, dark=.40):
    yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); g = 1.12 - dark * np.clip(np.hypot((xx - 540) / 900, (yy - cy) / 1300), 0, 1) ** 1.5; return np.clip(np.float32(col) * g[..., None], 0, 255).astype(np.uint8)


def put(im, cell, z, cx, cy, at, clip=HH):
    A_ = np.float32([[z, 0, at[0] - z * cx], [0, z, at[1] - z * cy]]); c = cell.astype(np.float32); a = c[..., 3:] / 255; r = cv2.warpAffine(c[..., :3] * a, A_, (W, HH), flags=cv2.INTER_CUBIC); al = np.clip(cv2.warpAffine(c[..., 3], A_, (W, HH)), 0, 255)[..., None] / 255; r[int(clip):] = 0; al[int(clip):] = 0; return np.clip(im * (1 - al) + r, 0, 255).astype(np.uint8)


vale = lambda n: (G.vale(n, smk=3), G.DYN["v"][0].copy())[1]
def don(p, m):
    """his cell without the violet rim the cut-out left."""
    F._don(p, m); d = G.DYN["d"][0].copy(); d[..., 3] = cv2.erode(d[..., 3], np.ones((3, 3), np.uint8), iterations=1); f = d[..., :3].astype(int); m_ = np.minimum(f[..., 0], f[..., 2]) - f[..., 1] > 22; e = cv2.dilate((d[..., 3] < 200).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; d[m_ & e, :3] = (26, 20, 24); return d


def tail(c, n=500):
    """the body goes on down: its last clean row."""
    y = np.nonzero(c[..., 3].max(1) > 200)[0].max() - 6; return np.vstack([c[:y], np.repeat(c[y - 1:y], n, 0)])


def wood(im, y):
    def fn(c):
        c.rectangle(0, y, W, HH - y); c.set_source_rgb(.33, .18, .11); c.fill()
        for i in range(0, 14):
            c.rectangle(i * 82 + 20, y + 60, 5, HH); c.set_source_rgb(.24, .12, .08); c.fill()
        c.rectangle(-20, y, W + 40, 58); c.set_source_rgb(.47, .27, .16); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.rectangle(0, y + 40, W, 8); c.set_source_rgb(.90, .66, .25); c.fill()
    return paint(im, fn)


def meter(im, x, y, w, price):
    k = w / 544.
    def fn(c):
        c.save(); c.translate(x, y); c.scale(k, k); V = Q.V if hasattr(Q, "V") else F.G.V; V.rr(c, 8, 14, 544, 190, 26); c.set_source_rgba(0, 0, 0, .35); c.fill(); V.rr(c, 0, 0, 544, 190, 26); V.fs(c, (.95, .76, .20), 8); V.rr(c, 22, 22, 500, 132, 14); V.fs(c, (.10, .06, .08), 6); txt(c, price, 272, 128, 116, (1, .27, .17), "DejaVu Sans Mono")
        for i in range(9): c.rectangle(26 + i * 55, 167, 27, 9); c.set_source_rgb(*INK); c.fill()
        c.restore()
    return paint(im, fn)


def button(im, x, y, k=1.):
    def fn(c):
        for rx, ry, dy, col in ((74, 24, 16, (.86, .62, .22)), (52, 26, 0, (.88, .10, .12))):
            c.save(); c.translate(x, y + dy * k); c.scale(rx * k, ry * k); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    return paint(im, fn)


def paper(im, pts, h, cell=210, start=0, total=None):
    """the receipt as a band along a curve: pts at equal steps, one $100 after another."""
    L = 4000; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, L, h); c = cairo.Context(s); c.rectangle(0, 0, L, h); c.set_source_rgb(.98, .96, .90); c.fill()
    for i in range(L // cell + 1):
        c.set_source_rgb(*INK); c.set_line_width(5); c.set_dash([12, 10]); c.move_to(i * cell, 0); c.line_to(i * cell, h); c.stroke(); c.set_dash([]); txt(c, "$100", i * cell + cell / 2, h * .66, h * .47, RED)
    for y in (0, h): c.set_source_rgb(*INK); c.set_line_width(18); c.move_to(0, y); c.line_to(L, y); c.stroke()
    s.flush(); b = np.ndarray((h, L, 4), np.uint8, s.get_data()).copy(); P = np.float32(pts); d = np.gradient(P, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1); n /= np.linalg.norm(n, axis=1)[:, None]; S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; o = im.copy(); sh = np.zeros((HH, W), np.uint8); poly = np.int32(np.vstack([P - n * h / 2, (P + n * h / 2)[::-1]])); cv2.fillPoly(sh, [poly + (10, 26)], 255); m = cv2.GaussianBlur(sh, (0, 0), 12)[..., None] / 255. * .38; o = (o * (1 - m)).astype(np.uint8)
    for i in range(len(P) - 1):
        A0, A1, B0, B1_ = P[i] - n[i] * h / 2, P[i] + n[i] * h / 2, P[i + 1] - n[i + 1] * h / 2, P[i + 1] + n[i + 1] * h / 2; s0, s1 = S[i] + start, S[i + 1] + start; T = cv2.getPerspectiveTransform(np.float32([[s0, 0], [s0, h], [s1, 0], [s1, h]]), np.float32([A0, A1, B0, B1_])); k = np.zeros((HH, W), np.uint8); cv2.fillConvexPoly(k, np.int32(np.round([A0, B0, B1_, A1])), 255); k = cv2.dilate(k, np.ones((3, 3), np.uint8)); r = cv2.warpPerspective(b[..., :3], T, (W, HH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); o[k > 0] = r[k > 0]
    return o


WARM, CORAL, WINE = (120, 176, 206), (92, 104, 214), (70, 78, 190)
def a():
    im = wall(WARM); y, z = 1404, 1.06; im = put(im, don("calm", ""), z, 517, 850, (742, y + 8), y + 8); im = wood(im, y); im = put(im, vale("vale_press"), z, 512, 850, (330, y + 8), y - 4); im = button(im, 370, y + 10, .95); h = put(im, vale("vale_press"), z, 512, 850, (330, y + 8), y + 8); im[y - 90:y + 8, 330:486] = h[y - 90:y + 8, 330:486]
    im = meter(im, 190, y + 70, 700, "$27,000"); return HC.title(HC.title(im, "BE MY", size=190, y=392), "GUEST.", size=204, y=574)


def b():
    im = wall(CORAL); im = put(im, tail(don("worry", "A")), 1.42, 517, 190, (676, 716)); t = np.linspace(0, 1, 90); im = paper(im, np.stack([-60 + 1200 * t, 1436 + 56 * np.sin(2 * np.pi * (t * .95 + .05))], 1), 168, 232, 40); im = paper(im, np.stack([-60 + 1200 * t, 1620 - 42 * np.sin(2 * np.pi * (t * .9 + .02))], 1), 168, 232, 150); im = paper(im, np.stack([-60 + 1200 * t, 1800 + 40 * np.sin(2 * np.pi * (t * .9 + .1))], 1), 168, 232, 90); return HC.title(HC.title(im, "I'M NOT", size=198, y=398), "PAYING!", size=198, y=582)


def c():
    f, a_ = M.cell(3); d = np.dstack([f[..., :3], (a_ * 255 if a_.max() <= 1.01 else a_).astype(np.uint8)]); ys, xs = np.nonzero(d[..., 3] > 60); d = d[:ys.max() + 1]; im = wall(WINE); im = put(im, tail(don("point", "A"), 900), 1.12, 530, 483, (392, 1010)); k = 860. / (xs.max() - xs.min()); im = put(im, d, k, (xs.min() + xs.max()) / 2., ys.max(), (652, 1975)); return HC.title(HC.title(im, "DAD", size=200, y=398), "PAYS.", size=200, y=584)


if __name__ == "__main__":
    R = []
    for n, fn in (("A", a), ("B", b), ("C", c)):
        im = fn(); cv2.imwrite(os.path.join(OUT, "cover_guest_%s_v1.png" % n), im); HC.checks("guest_%s_v1" % n, im); R.append(im)
    o = np.full((1080, 1900, 3), 255, np.uint8)
    for i, im in enumerate(R):
        o[20:980, 20 + i * 560:560 + i * 560] = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); o[20 + i * 233:233 + i * 233, 1720:1840] = cv2.resize(im, (120, 213), interpolation=cv2.INTER_AREA); cv2.putText(o, "ABC"[i], (20 + i * 560, 1040), 0, 1.6, (0, 0, 0), 5)
    cv2.imwrite("/tmp/Be_My_Guest_virseliai_ABC.png", o)
