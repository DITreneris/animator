"""Word of Mouth #0 "Get me this client": the cover, A v2 (Tomas 23 Dec: "A finalize"). The picture of cover_wom00_v1.py A; what changed for the phone: a warmer lit wall, a bigger title,
the TV drawn in on Ruby and Don with the junk room behind them paler, so three faces read at 120 px.
    python3 cover_wom00_v2.py -> covers/cover_wom00_A_v2.png + the checks sheet"""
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


def screen(w, h):
    k = studio().astype(np.float32); hsv = cv2.cvtColor(k.astype(np.uint8), cv2.COLOR_BGR2HSV); yy, xx = np.mgrid[0:608, 0:1080].astype(np.float32); m = np.zeros((608, 1080), np.float32)
    for cx, cy, rx, ry in ((235, 400, 205, 300), (905, 440, 215, 250), (545, 210, 135, 330)):                              # Ruby, Don, the stagehand stay as they are
        m = np.maximum(m, np.clip(1.6 - 1.25 * np.hypot((xx - cx) / rx, (yy - cy) / ry), 0, 1))
    m = cv2.GaussianBlur(m, (0, 0), 9)[..., None]; pale = k * .42 + np.float32((196, 200, 203)) * .58; k = np.clip(k * m + pale * (1 - m), 0, 255).astype(np.uint8); k = k[34:34 + 540, 40:40 + 960]
    k = cv2.resize(k, (w, h), interpolation=cv2.INTER_CUBIC); return cv2.addWeighted(k, 1.35, cv2.GaussianBlur(k, (0, 0), 1.6), -.35, 0)


def cover_a():
    im = plain((128, 172, 200)); x, y, w, h = 60, 712, 960, 540
    im = ink(im, crack([((330, 1240), (300, 1330), (210, 1400), (232, 1500), (150, 1590)), ((800, 1240), (838, 1320), (930, 1376), (905, 1470), (990, 1560)), ((930, 1376), (1010, 1360))]))
    def tv(c):
        c.set_source_rgba(0, 0, 0, .25); c.rectangle(x - 6, y + 4, w + 34, h + 36); c.fill(); c.set_source_rgb(.09, .09, .11); c.rectangle(x - 18, y - 18, w + 36, h + 36); c.fill()
    im = ink(im, tv); im[y:y + h, x:x + w] = screen(w, h)
    body = F.idea(1.); im = put(im, body, 1.32, 512, 330, (540, 1395)); return HC.title(HC.title(im, "GET ME", size=215, y=410), "THIS CLIENT.", size=172, y=600)


def ruby_cut(n):
    """her whole painted figure, cut along her ink line (the film's cut stops at the waist)."""
    a = F.ART[n]; w = cv2.morphologyEx((a.max(2) < 95).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); _, l, _, _ = cv2.connectedComponentsWithStats(1 - w, connectivity=4); bg = np.zeros(l.shape, np.uint8)
    for x, y in ((10, 10), (1070, 10), (1070, 700), (900, 640), (20, 400), (1000, 900), (1040, 1100), (900, 1250), (30, 1500), (150, 1300), (700, 1750), (1000, 1800), (729, 1069), (694, 938), (694, 960), (363, 659), (720, 1010)):
        bg |= ((l == l[y, x]) & (w == 0)).astype(np.uint8)
    fig = cv2.morphologyEx(1 - bg, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); _, l, _, _ = cv2.connectedComponentsWithStats(fig); fig = (l == l[430, 480]).astype(np.float32); return np.dstack([a, (cv2.GaussianBlur(fig, (0, 0), .8) * 255).astype(np.uint8)])


if __name__ == "__main__":
    im = cover_a(); cv2.imwrite(os.path.join(OUT, "cover_wom00_A_v2.png"), im); a = HC.checks("wom00_A_v2", im); o = cv2.resize(cv2.imread(os.path.join(OUT, "cover_wom00_A_v1.png")), (120, 213), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(OUT, "cover_wom00_A_v1_v2_feed.png"), np.hstack([np.pad(cv2.resize(q, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)), constant_values=255) for q in (o, a)]))
