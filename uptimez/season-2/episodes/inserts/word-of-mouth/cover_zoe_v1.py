"""Word of Mouth, Zoe "Anonymous": three covers, each its own emotion / conflict / object, from the film's own drawings on plain walls, no film frame.
  A "ANONYMOUS."             deadpan: she waves hello, only her eyes are hidden; the pixels
  B "SCANDAL!"               gossip: Ruby peeks through her fingers at the photo
  C "POLITICIAN FOR SALE!"   guilt: Cain's caught grin, the hundreds in the air
    env as wom_zoe_film_v1; python3 cover_zoe_v1.py -> covers/cover_zoe_{A,B,C}_v1.png + checks, /tmp/Zoe_virseliai.png"""
import os, sys, cv2, numpy as np
sys.argv = sys.argv[:1]
import cover_otto_v1 as O, wom_03_props_v1 as K, wom_zoe_board_v1 as ZB
C, T, W, HH, OUT = O.C, O.T, O.W, O.HH, O.OUT; H = os.path.dirname(os.path.abspath(__file__)); VIOLET, RED, BLUE = (128, 44, 92), (52, 48, 196), (150, 74, 24)


def rd(n): return cv2.resize(cv2.imread(os.path.join(H, "wom_zoe", n)), (W, HH), interpolation=cv2.INTER_CUBIC)


def cut(n, room, inside=(), tol=30):
    """a drawing off its room: the room's own colours, taken from the boxes in `room`, flooded from the edges (and from `inside`, the gaps under an arm) up to the ink; what is left hanging thin is opened away."""
    i = rd(n); q = np.vstack([i[y0:y1, x0:x1].reshape(-1, 3)[::7] for x0, y0, x1, y1 in room]).astype(np.float32); cv2.setRNGSeed(3); _, _, P = cv2.kmeans(q, 14, None, (3, 40, .5), 3, cv2.KMEANS_PP_CENTERS); f = cv2.medianBlur(i, 5).astype(np.float32); d = np.min([np.abs(f - p).max(2) for p in P], 0); ok = cv2.morphologyEx(np.uint8(d < tol), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)) & np.uint8(f.max(2) > 88)
    _, l = cv2.connectedComponents(ok, connectivity=4); b = np.isin(l, [v for v in [l[y, x] for x, y in inside] + [l[y, x] for y in range(0, 1100, 20) for x in (3, W - 4)] + list(l[3, ::20]) if v]); f = cv2.morphologyEx(np.uint8(~b), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); _, l, s, _ = cv2.connectedComponentsWithStats(f); f = np.uint8(l == 1 + s[1:, 4].argmax()); k, l, s, _ = cv2.connectedComponentsWithStats(1 - f, connectivity=4)
    for c in range(1, k):
        if s[c, 4] < 500: f[l == c] = 1
    return i, f


def tidy(f, k=9):
    f = cv2.morphologyEx(np.uint8(f > 0), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))); _, l, s, _ = cv2.connectedComponentsWithStats(f); return np.uint8(l == 1 + s[1:, 4].argmax())


def inked(i, seeds, ink=105): _, l = cv2.connectedComponents(np.uint8(i.max(2) > ink), connectivity=4); return np.uint8(~np.isin(l, [l[y, x] for x, y in seeds if l[y, x]]))          # by the ink alone: right for the chair, the hand and the ears


def edge(i, f): a = np.clip((cv2.GaussianBlur(f * 255., (0, 0), 2.2) - 140) * 3.2, 0, 255); return np.dstack([i, a]).astype(np.uint8)


def a():
    i, f = cut("studio/wave1.jpg", ((0, 0, 1080, 90), (0, 90, 40, 610), (1030, 90, 1080, 610)))
    g = inked(i, ((20, 60), (1060, 60), (300, 560), (800, 500))); e = np.zeros((HH, W), np.uint8); cv2.ellipse(e, (366, 452), (40, 66), 0, 0, 360, 1, -1); e &= np.uint8(i[..., 2].astype(int) - i[..., 0] > 0) & np.uint8(i[..., 1] > 135); e = cv2.dilate(cv2.morphologyEx(e, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); f = tidy(f | g | e)          # her left ear
    z = edge(i, f); g = np.ascontiguousarray(z[..., :3]); x, y, w, h = 384, 340, 304, 130; s = 38
    for j in range(y, y + h, s):                                                     # the squares are bigger than in the film: they read at 120 px
        for k in range(x, x + w, s): g[j:min(j + s, y + h), k:min(k + s, x + w)] = np.uint8(g[j:min(j + s, y + h), k:min(k + s, x + w)].reshape(-1, 3).mean(0))
    z[..., :3] = g; im = O.over(C.wall(VIOLET, dark=.16), z, O.at(1.42, -190, 420)); return T(im, "ANONYMOUS.", size=150, y=430)


def photo(w):
    p = ZB.ST[0][940:2140, 560:1449]; p = cv2.resize(p, (w, int(w * 1200 / 889)), interpolation=cv2.INTER_AREA); o = cv2.copyMakeBorder(p, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=(244, 248, 250)); o = cv2.copyMakeBorder(o, 7, 7, 7, 7, cv2.BORDER_CONSTANT, value=(22, 26, 36)); return np.dstack([o, np.full(o.shape[:2], 255, np.uint8)])


def b():
    i, f = cut("studio/peek.jpg", ((0, 0, 1080, 36), (930, 40, 1080, 380), (0, 40, 30, 1000), (1000, 720, 1080, 1100)), ((760, 540), (790, 560), (745, 600), (800, 590))); d = cv2.GaussianBlur(cv2.absdiff(i, rd("ruby_studio_plate.png")).max(2), (0, 0), 1.); g = np.zeros((HH, W), np.uint8); cv2.fillPoly(g, [BODY], 1); g &= np.uint8(d > 14); g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); g = tidy(g); c, _ = cv2.findContours(g, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q = g.copy(); cv2.drawContours(q, c, -1, 1, -1); g[715:] = q[715:]
    im = O.over(C.wall(BLUE, dark=.14), edge(i, tidy(rail(i, f | g))), O.at(1.14, -40, 470)); im = O.over(im, photo(400), M_(400, 7, 800, 1500)); return T(im, "SCANDAL!", size=215, y=440)


def rail(i, f):
    """the studio's gold rail behind her shoulder and under her chin: out, up to the ink."""
    v = cv2.cvtColor(i, cv2.COLOR_BGR2HSV); room = np.uint8(i.max(2) > 100)
    for x0, y0, x1, y1, seeds in ((225, 585, 420, 665, ((300, 632), (330, 632), (350, 640), (360, 634), (330, 615), (345, 610), (320, 645))), (540, 580, 694, 662, ((640, 620), (610, 632), (660, 615), (590, 636), (675, 612), (640, 606)))):
        _, l = cv2.connectedComponents(room[y0:y1, x0:x1], connectivity=4); k = np.isin(l, [l[y - y0, x - x0] for x, y in seeds if l[y - y0, x - x0]]) & (v[y0:y1, x0:x1, 1] > 48); f[y0:y1, x0:x1][cv2.dilate(np.uint8(k), np.ones((3, 3), np.uint8)) > 0] = 0
    s = np.zeros_like(f); cv2.fillPoly(s, [SLEEVE], 1); f[600:, 690:] = np.where(np.arange(HH)[600:, None] < 760, s[600:, 690:], f[600:, 690:]); return f          # the sleeve by its own outline


SLEEVE = np.int32([(690, 634), (760, 600), (830, 560), (1010, 560), (1003, 590), (982, 612), (956, 640), (935, 658), (850, 692), (726, 742), (714, 740), (700, 690), (688, 650)])
BODY = np.int32([(330, 640), (700, 640), (810, 640), (960, 560), (1010, 600), (830, 760), (800, 1000), (900, 1700), (300, 1700), (380, 1150), (250, 1050), (330, 800)])
def M_(w, deg, cx, cy): p = photo(w); M = cv2.getRotationMatrix2D((p.shape[1] / 2, p.shape[0] / 2), deg, 1.); M[:, 2] += (cx - p.shape[1] / 2, cy - p.shape[0] / 2); return np.float32(M)


def c():
    im = C.wall(RED, dark=.14); im[1620:] = (232, 240, 246); im = K.cv(im, lambda c: (c.move_to(-10, 1620), c.line_to(1100, 1620), c.set_source_rgb(*K.INK), c.set_line_width(12), c.stroke())); m, ln = K.cain(5, 4.0); m = np.pad(m, ((20, 20), (20, 20), (0, 0))); q = np.uint8(m[..., 3] > 128); g = np.clip((cv2.GaussianBlur(q * 1., (0, 0), 7) - .53) * 5 + .5, 0, 1); top = int(ln) - 60 + 20; w = np.clip((np.arange(m.shape[0])[:, None] - top) / 30., 0, 1); g = g * (1 - w) + m[..., 3] / 255. * w          # the cut's steps ironed out; the hands keep their own edge
    core = cv2.erode(q, np.ones((5, 5), np.uint8)); fill = cv2.inpaint(m[..., :3].copy(), np.uint8((core == 0) & (cv2.dilate(q, np.ones((15, 15), np.uint8)) > 0)), 5, cv2.INPAINT_NS); m = np.dstack([fill, np.uint8(g * 255)])
    K.V.blit(im, m, int(540 - m.shape[1] / 2), int(1620 - ln) - 20 + 9)
    im = K.cv(im, lambda c: [K.note(c, x, y, a, k) for x, y, a, k in ((130, 960, .5, .85), (965, 900, -.45, .85), (120, 1330, -.7, .8), (985, 1290, .8, .8))]); return T(T(im, "POLITICIAN", size=172, y=372), "FOR SALE!", size=190, y=552)


if __name__ == "__main__":
    o = np.full((1080, 1980, 3), 255, np.uint8)
    for i, (n, f) in enumerate((("A", a), ("B", b), ("C", c))):
        im = np.ascontiguousarray(f()[..., :3]); cv2.imwrite(os.path.join(OUT, "cover_zoe_%s_v1.png" % n), im); C.HC.checks("zoe_%s_v1" % n, im); o[20:980, 20 + i * 560:560 + i * 560] = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); o[20 + i * 300:233 + i * 300, 1760:1880] = cv2.resize(im, (120, 213), interpolation=cv2.INTER_AREA); cv2.putText(o, n, (20 + i * 560, 1045), 0, 1.8, (0, 0, 0), 5); cv2.putText(o, n, (1900, 60 + i * 300), 0, 1.2, (0, 0, 0), 3)
    cv2.imwrite("/tmp/Zoe_virseliai.png", o)
