"""E04 board v3 (25 Dec, Tomas: 1A, 2B, 3A): on top of e04_new_shots_v2 (untouched).
  s43   4.3 seen FROM BEHIND: a work-frame guide made from 30b7 (same camera, paper, seal, unsigned)   NEEDS GEMINI
  s51b  5.1s the FIND sticker, sign and sticker whole; hand = Don's back view (don_back_4)              NEEDS GEMINI
  s54   5.4 the two passers-by, cut again from the crowd sheets (soles whole), heads matched to Zoe's
  s73   7.3 APPROVE; the same back-view hand                                                            NEEDS GEMINI
  python3 e04_new_shots_v3.py <out dir> [work]"""
import math, os, sys
import cairo, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import e04_new_shots_v2 as N
from e04_new_shots_v2 import F, SX, S2, W, H, INK, lay
CANON = os.environ.get("UPTIMEZ_CANON", "/home/claude/ag/canon"); BACK = os.path.join(CANON, "the-blueprint/rough_work/pic_hands/don_gemini/library_v2/back/don_back_4.png")


def s43():
    """30b7 (unsigned, bagel seal) turned round: his back, seat and heels painted over the front, all inside its own outlines"""
    im = N.s43(); base = im.copy(); q = 1080 / 1449.; P = lambda pts: np.int32([(x * q, y * q) for x, y in pts]); s, c = F.surf(); navy = tuple(v / 255. for v in base[int(420 * q), int(560 * q), ::-1]); kh = tuple(v / 255. for v in base[int(1000 * q), int(620 * q), ::-1])
    path = lambda pts: (c.new_path(), c.move_to(*[v * q for v in pts[0]]), [c.line_to(x * q, y * q) for x, y in pts[1:]])
    path([(505, 735), (505, 812), (560, 850), (690, 878), (724, 878), (760, 878), (890, 850), (985, 800), (985, 730)]); c.close_path(); c.set_source_rgb(*kh); c.fill()                   # no fly, no front pockets
    path([(526, 0), (930, 0), (944, 110), (966, 206), (998, 640), (1000, 690), (930, 716), (820, 724), (632, 726), (520, 712), (456, 684), (460, 620), (486, 206), (520, 90)]); c.close_path(); c.set_source_rgb(*navy); c.fill()   # one plain back
    c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(.17, .10, .08); c.set_line_width(6); path([(452, 690), (520, 716), (632, 728), (820, 728), (930, 720), (1004, 692)]); c.stroke()                      # its hem
    c.set_line_width(3.4); path([(727, 730), (727, 876)]); c.stroke()                                                                                                                                               # the seat's seam
    for x in (520, 800): path([(x, 772), (x + 132, 772), (x + 132, 850), (x + 66, 872), (x, 850), (x, 772)]); c.stroke()                                                                                             # two back pockets
    im = F.over(im, s)
    for x0, x1, y0, y1, cut in ((424, 650, 1545, 1692, True), (796, 1022, 1545, 1692, False)):                                                                                                                     # heels: laces and toe shine off
        a, b, d, e = (int(v * q) for v in (x0, x1, y0, y1)); g = base[d:e, a:b]; m = (g.max(2) < 150) & (g.max(2).astype(int) - g.min(2) < 32); m = m.astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
        cs, _ = cv2.findContours(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m[:] = 0; cv2.drawContours(m, cs, -1, 1, -1); inn = cv2.erode(m, np.ones((7, 7), np.uint8))
        r = im[d:e, a:b]; ys, xs = np.nonzero(inn); r[inn > 0] = (38, 36, 36); mx = (a + b) // 2 - a; low = inn.copy(); low[:int(ys.max() - 26)] = 0; r[low > 0] = (18, 17, 17); seam = np.zeros_like(inn); cv2.line(seam, (mx, 0), (mx, int(ys.max() - 26)), 1, 3); cv2.line(seam, (0, int(ys.max() - 26)), (b - a, int(ys.max() - 26)), 1, 3); r[(seam & inn) > 0] = (84, 80, 78)
    return im


def don_press(im, tx, ty, lean, z):
    """Don's own Gemini hand from behind (don_back_4: index up, back of the hand to us): fingertip at (tx, ty), forearm leaning by `lean`, his sleeve runs out of the frame"""
    r = cv2.imread(BACK, -1)[:, 762:].copy(); a = r[..., 3]; CUT = 812; ys, xs = np.nonzero(a[:CUT] > 128); top = ys.min(); tipx = xs[ys < top + 8].mean(); sl = np.nonzero(a[CUT - 4] > 128)[0]; x0, x1 = int(sl.min()), int(sl.max())
    pm = r.astype(np.float32); pm[CUT:] = 0; pm[..., :3] *= pm[..., 3:] / 255; R = np.float32([[math.cos(lean), -math.sin(lean)], [math.sin(lean), math.cos(lean)]]) * z; T = np.float32([tx, ty]) - R @ np.float32([tipx, top + 12]); M = np.hstack([R, T[:, None]]).astype(np.float32)
    pts = [M @ np.float32([x, y, 1]) for x, y in ((x0 + 3, CUT - 6), (x1 - 3, CUT - 6), (x1 + 60, 2600), (x0 - 20, 2600))]; s, c = F.surf(); c.move_to(*map(float, pts[0])); [c.line_to(*map(float, q)) for q in pts[1:]]; c.close_path(); c.set_source_rgb(.976, .984, .957); c.fill(); c.set_source_rgb(*INK); c.set_line_width(5 * z)
    for u, v in ((0, 3), (1, 2)): c.move_to(*map(float, pts[u])); c.line_to(*map(float, pts[v])); c.stroke()
    im = F.over(im, s); q = cv2.warpAffine(pm, M, (W, H), flags=cv2.INTER_CUBIC).clip(0, 255); return (q[..., :3] + im * (1 - q[..., 3:] / 255)).clip(0, 255).astype(np.uint8)


def s51b(hand=True):
    im = N.s51b(False); z = N.Z51; x, y = z * N.STICK[0] + 400 - 330 * z, z * N.STICK[1] + 740 - 440 * z; return don_press(im, x + 24, y + 40, -.50, 1.45) if hand else im


def s73(hand=True):
    im = N.s73(False); return don_press(im, 640, 1000, -.45, 1.75) if hand else im


def crowd(sheet, row, k):
    """one walk cell cut again from Tomas's crowd sheet: down to the soles (the library's cut stopped 12 px short), 3x"""
    sys.path.insert(0, os.path.join(S2, "characters/npc_walkers")); import build_crowd as B
    im = cv2.imread(os.path.join(S2, "characters/npc_walkers/src/crowd", "crowd_sheet_%d.jpg" % sheet)); x, y, w, h = B.cells(im)[row][k]; c = im[y + 5:y + h - 6, x + 5:x + w - 5]; c = cv2.resize(c, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC); c = cv2.bilateralFilter(c, 7, 22, 7)
    bg = np.median(c[:60].reshape(-1, 3), axis=0); near = np.abs(c.astype(int) - bg).max(2) <= 17; warm = c[..., 2].astype(int) - c[..., 0] >= 9; g = (near & warm).astype(np.uint8); g = cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(g, connectivity=4)
    edge = set(l[0]) | set(l[:, 0]) | set(l[:, -1]) | set(l[-1]); out = np.isin(l, [i for i in range(1, n) if i in edge or st[i, 4] > 2200]); fg = (~out).astype(np.uint8); fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(fg); fg = (l == 1 + st[1:, 4].argmax()).astype(np.uint8); fg = cv2.erode(fg, np.ones((5, 5), np.uint8)); ys, xs = np.nonzero(fg); a = cv2.GaussianBlur(fg * 255, (5, 5), 0); return np.dstack([c, a])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def person(im, q, cx, h, feet):
    s = h / q.shape[0]; pm = q.astype(np.float32); pm[..., :3] *= pm[..., 3:] / 255; pm = cv2.resize(pm, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); sh = np.zeros((H, W), np.uint8); cv2.ellipse(sh, (int(cx), feet - 8), (int(pm.shape[1] * .42), int(h * .03)), 0, 0, 360, 255, -1); im = (im * (1 - cv2.GaussianBlur(sh, (0, 0), 11)[..., None] / 255. * .35)).astype(np.uint8)
    x, y = int(cx - pm.shape[1] / 2), feet - pm.shape[0]; xe = min(W, x + pm.shape[1]); p = pm[:, :xe - x]; im[y:feet, x:xe] = (p[..., :3] + im[y:feet, x:xe] * (1 - p[..., 3:] / 255)).clip(0, 255).astype(np.uint8); return im


def s54(line=True):
    im = N.stuck(SX.lift(SX.load("43_take2.jpg")), True); im = person(im, crowd(3, 0, 3), 830, 690, 1478); im = person(im, crowd(1, 0, 1), 610, 650, 1500)
    return N.bubble(im, "Did you hear about UptimeZ?", (302, 512, 30), (284, 530), [(350, 337, 46), (402, 492, 34)], [(48, 96, 286, 185)], aim=(277, 529), pin=(22, 452, 258, 539)) if line else im


ALL = dict(s43=s43, s51b=s51b, s54=s54, s73=s73)
if __name__ == "__main__":
    od = sys.argv[1]
    for n, f in ALL.items(): cv2.imwrite(os.path.join(od, n + ".png"), f())
