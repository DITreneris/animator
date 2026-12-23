"""Word of Mouth #0 "Get me this client": covers v1, three concepts (docs/rules-covers.md 0-2), composed from the film's own figures, room and faces at cover size, never a frame.
The season's gold title is E01's and E02's (ruby-tv/cover_hero_v1).
  A  GET ME THIS CLIENT.  the idea on Vale's face, the studio falling apart on the TV behind him.
  B  WHO'S PAYING?        the two on the phone: he is furious, she is on air.
  C  FOUND YOU.           the ceiling found him: the lump on his shoulder, not a muscle moves.
    E02_DIR=... python3 cover_wom00_v1.py   (needs board/wom_00_tv.mp4 and board/ruby from the film's build)"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "covers"); os.makedirs(OUT, exist_ok=True); sys.argv = sys.argv[:1]
import cv2, cairo, numpy as np
import wom_00_cut_v5 as F
sys.path.insert(0, os.path.join(F.S2, "ruby-tv")); sys.argv = [sys.argv[0], "/tmp", "/tmp", "/tmp"]
import cover_hero_v1 as HC
HC.OUT = OUT; W, HH = 1080, 1920
D = os.environ.get("E02_DIR", os.path.join(F.S2, "episodes", "02-risen"))


def wall(z=1.6, x=560, y=1010, col=(128, 143, 152)):
    """his own bare wall (no TV, no window), and a plain lit top for the title."""
    r = cv2.warpAffine(F.base, np.float32([[z, 0, 540 - z * x], [0, z, 1000 - z * y]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); g = np.float32(col) * (1.12 - .30 * np.clip(np.hypot((xx - 540) / 900, (yy - 520) / 1300), 0, 1))[..., None]; return g, r


def plain(col=(150, 170, 180)):
    yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); g = 1.10 - .34 * np.clip(np.hypot((xx - 540) / 900, (yy - 700) / 1300), 0, 1) ** 1.5
    t = cv2.resize(F.base[1080:1380, 480:1000], (W, HH), interpolation=cv2.INTER_CUBIC).astype(np.float32); t = t - cv2.GaussianBlur(t, (0, 0), 60); return np.clip(np.float32(col) * g[..., None] + t * .6, 0, 255).astype(np.uint8)


def put(im, cell, z, cx, cy, at):
    """a figure cell at scale z, its point (cx, cy) landing on at."""
    M = np.float32([[z, 0, at[0] - z * cx], [0, z, at[1] - z * cy]]); c = cell.astype(np.float32); a = c[..., 3:] / 255; r = cv2.warpAffine(c[..., :3] * a, M, (W, HH), flags=cv2.INTER_CUBIC if z > 1 else cv2.INTER_AREA); al = np.clip(cv2.warpAffine(c[..., 3], M, (W, HH), flags=cv2.INTER_LINEAR), 0, 255)[..., None] / 255
    return np.clip(im * (1 - al) + r, 0, 255).astype(np.uint8)


def ink(im, fn):
    b, s, c = F.surf(); fn(c); s.flush(); return F.over(im, b)


def crack(P, w=11):
    def fn(c):
        c.set_line_join(0); c.set_line_cap(1)
        for lw, col, d in ((w * .9, (.88, .86, .80), 5), (w, (.16, .12, .11), 0)):
            for k, L in enumerate(P):
                c.set_line_width(lw * (1 if k == 0 else .7)); c.set_source_rgb(*col); c.move_to(L[0][0] + d, L[0][1] + d); [c.line_to(x + d, y + d) for x, y in L[1:]]; c.stroke()
    return fn


def studio():
    """the fallen studio, E02's own key with no labels on it (words on a screen fight the title)."""
    p = os.path.join(OUT, "tv_fallen.png")
    if not os.path.exists(p):
        import subprocess; subprocess.run([sys.executable, "-c", "import sys, cv2; sys.argv = ['x', '/tmp/e2/sk']; sys.path.insert(0, %r); import e02_sketches_v2 as E; k = E.pole[..., :3]; k = k if k.shape[1] == 1080 else cv2.resize(k, (1080, 1920)); cv2.imwrite(%r, k[330:938])" % (D, p)], check=True)      # its rigs must load alone
    return cv2.imread(p)


def cover_a():
    im = plain(); x, y, w, h = 60, 700, 960, 540
    im = ink(im, crack([((330, 1240), (300, 1330), (210, 1400), (232, 1500), (150, 1590)), ((800, 1240), (838, 1320), (930, 1376), (905, 1470), (990, 1560)), ((930, 1376), (1010, 1360))]))
    def tv(c):
        c.set_source_rgba(0, 0, 0, .25); c.rectangle(x - 6, y + 4, w + 34, h + 36); c.fill(); c.set_source_rgb(.09, .09, .11); c.rectangle(x - 18, y - 18, w + 36, h + 36); c.fill()
    im = ink(im, tv); im[y:y + h, x:x + w] = cv2.resize(studio(), (w, h), interpolation=cv2.INTER_AREA)
    body = F.idea(1.); im = put(im, body, 1.32, 512, 330, (540, 1395)); return HC.title(HC.title(im, "GET ME", size=190, y=390), "THIS CLIENT.", size=150, y=570)


def ruby_cut(n):
    """her whole painted figure, cut along her ink line (the film's cut stops at the waist)."""
    a = F.ART[n]; w = cv2.morphologyEx((a.max(2) < 95).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); _, l, _, _ = cv2.connectedComponentsWithStats(1 - w, connectivity=4); bg = np.zeros(l.shape, np.uint8)
    for x, y in ((10, 10), (1070, 10), (1070, 700), (900, 640), (20, 400), (1000, 900), (1040, 1100), (900, 1250), (30, 1500), (150, 1300), (700, 1750), (1000, 1800), (729, 1069), (694, 938), (694, 960), (363, 659), (720, 1010)):
        bg |= ((l == l[y, x]) & (w == 0)).astype(np.uint8)
    fig = cv2.morphologyEx(1 - bg, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); _, l, _, _ = cv2.connectedComponentsWithStats(fig); fig = (l == l[430, 480]).astype(np.float32); return np.dstack([a, (cv2.GaussianBlur(fig, (0, 0), .8) * 255).astype(np.uint8)])


def cover_b():
    im = plain(); g = np.clip(plain((95, 178, 246)).astype(int) + 6, 0, 255).astype(np.uint8); yy, xx = np.mgrid[0:HH, 0:W]; left = xx < 575 - (yy - 960) * .10
    im = np.where(left[..., None], g, im).astype(np.uint8); im = ink(im, lambda c: (c.set_source_rgb(.99, .98, .94), c.set_line_width(12), c.move_to(575 + 96 + 2, -10), c.line_to(575 - 96, 1930), c.stroke()))
    im = put(im, ruby_cut("onair_X"), .90, 470, 430, (262, 1010))
    z, at = 1.42, (752, 1140); m = F.PH.patch(F.PH.body, F.PH.src["closed"], F.PH.MOUTH); y0 = int(at[1] + z * (F.PH.T - 330)); im = brows(put(im, m, z, 512, 330, at), z, at)                                                # he leads: nearer, in front of her
    k = z / F.K; t = cv2.warpAffine(F.base, np.float32([[k, 0, at[0] - k * 420], [0, k, y0 - k * F.E]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); tm = cv2.morphologyEx(((t[..., 2].astype(int) > t[..., 0] + 22)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); tm = cv2.morphologyEx(tm, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); tm[:y0] = 0; im[tm > 0] = t[tm > 0]; im = put(im, F.PH.hand, z, 512, 330, at)       # his cardboard table
    return HC.title(HC.title(im, "WHO'S", size=210, y=400), "PAYING?", size=210, y=600)


def brows(im, z, at):
    q = lambda x, y: (at[0] + z * (x - 512), at[1] + z * (y - 330)); a, b_ = q(396, 250), q(640, 303); r = im[int(a[1]):int(b_[1]), int(a[0]):int(b_[0])]; s = im[int(q(0, 378)[1]), int(q(485, 0)[0])].astype(int); m = cv2.dilate((r.sum(2) < 300).astype(np.uint8), np.ones((9, 9), np.uint8)); lim = int((293 - 250) * z); m[lim:] = 0; r[m > 0] = s
    def fn(c):
        c.set_source_rgb(.04, .03, .03)
        for P in (((404, 252), (408, 268), (490, 300), (492, 284)), ((632, 254), (627, 270), (532, 302), (530, 286))):
            c.move_to(*q(*P[0])); [c.line_to(*q(*p)) for p in P[1:]]; c.close_path(); c.fill()
    return ink(im, fn)


def cover_c():
    im = plain(); im = ink(im, crack([((770, 690), (800, 740), (740, 830), (830, 930), (786, 1030), (850, 1130)), ((800, 740), (900, 780), (930, 870), (1030, 900)), ((740, 830), (650, 800), (600, 700)), ((830, 930), (930, 1000), (960, 1100))], 13))
    im = put(im, F.turned, 1.62, 512, 330, (480, 1130)); sx, sy = 480 + 1.62 * (700 - 512), 1130 + 1.62 * (470 - 330)
    L = [(sx - 10 + dx, sy - 95 + dy, r, a, 1) for dx, dy, r, a in ((-90, 30, 40, .55), (100, 10, 46, .55), (150, 50, 34, .5), (30, -90, 30, .4), (120, -80, 24, .4))] + [(sx + dx, sy + dy, k, a, 0) for dx, dy, k, a in ((130, -150, 1.0, 1), (190, -40, .8, 2), (-60, -210, .9, .4), (170, 60, .7, 2.4))]
    im = F.bits(im, L)
    def lump(c):
        c.translate(sx + 6, sy - 78); c.rotate(-.12); P = ((-128, 52), (-112, -10), (-70, -62), (-18, -50), (22, -88), (84, -66), (96, -22), (134, 8), (108, 60), (40, 78), (-40, 70)); c.set_line_join(1)
        c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); c.set_source_rgb(.95, .93, .88); c.fill_preserve(); c.set_source_rgb(.10, .07, .07); c.set_line_width(11); c.stroke()
        Q = ((-122, 48), (-60, 30), (-10, 42), (44, 28), (128, 10), (104, 55), (38, 72), (-40, 64)); c.move_to(*Q[0]); [c.line_to(*q) for q in Q[1:]]; c.close_path(); c.set_source_rgb(.66, .61, .55); c.fill()
        c.set_source_rgb(.42, .38, .34); c.set_line_width(6)
        for L_ in (((-30, -48), (-14, -14), (-34, 8), (-18, 34)), ((-14, -14), (26, -4)), ((70, -60), (58, -26), (76, -6))):
            c.move_to(*L_[0]); [c.line_to(*q) for q in L_[1:]]; c.stroke()
    im = ink(im, lump); return HC.title(HC.title(im, "FOUND", size=230, y=400), "YOU.", size=230, y=615)


if __name__ == "__main__":
    S = []
    for n, fn in (("A", cover_a), ("B", cover_b), ("C", cover_c)):
        im = fn(); cv2.imwrite(os.path.join(OUT, "cover_wom00_%s_v1.png" % n), im); S.append(HC.checks("wom00_" + n, im))
    cv2.imwrite(os.path.join(OUT, "cover_wom00_ABC_feed.png"), np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)), constant_values=255) for s in S]))
    cv2.imwrite("/tmp/abc.png", np.hstack([cv2.resize(cv2.imread(os.path.join(OUT, "cover_wom00_%s_v1.png" % n)), (720, 1280), interpolation=cv2.INTER_AREA) for n in "ABC"]))
