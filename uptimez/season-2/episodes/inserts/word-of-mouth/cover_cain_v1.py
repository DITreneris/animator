"""Vote for Cain: the cover, three versions (Tomas, 23 Dec 20:23, /cover). Drawn from the characters' own sheets, not from film frames; the gold title and the lit wall of cover_wom00_A_v2.
A oblivious / he burns, she sees it / the burning hair / ON FIRE. FOR YOU.      B exhausted / her against his poster / VOTE FOR CAIN.      C fury / her glare against his grin / HE SAID YES.
    RW=/tmp/rw E02_CUT=... python3 cover_cain_v1.py [A B C] -> covers/cover_cain_*_v1.png + checks"""
import os, sys; ARG = sys.argv[1:] or list("ABC"); sys.argv = sys.argv[:1]
import cv2, numpy as np
import wom_cain_ad_v7 as Y
P, A, V, Q = Y.P, Y.A, Y.V, Y.Q; H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "covers"); W, HH = 1080, 1920
sys.path.insert(0, os.path.join(H, "..", "..", "..", "ruby-tv")); sys.argv = [sys.argv[0], "/tmp", "/tmp", "/tmp"]
import cover_hero_v1 as HC
HC.OUT = OUT; SU = A.SB; SOT = cv2.imread(os.path.join(H, "..", "..", "..", "characters", "politician", "SOT_politician_v2.png"))


def suzan(n):
    x = 30 + 418 * n; return tail(SU.trim(SU.PT.cut(SU.FACE, x, 945, x + 418, 1416, 9)), seam=True)


def mike(n):
    c = SU.PT.cut(SOT, 8 + 447 * n, 985, 8 + 447 * n + 447, 1498, 9); return tail(SU.trim(c))


def tail(c, n=500, seam=False):
    """the bust goes on down: its last clean row."""
    c = c[:-12]; w = c.shape[1]; t = c[-1:].copy(); d = t[0, :, :3].max(1) < 75; m = np.zeros(w, bool); m[int(w * .40):int(w * .60)] = True; j = np.nonzero(d & m)[0]
    if seam and len(j):                                            # her dress has a thin seam, not a black stripe
        a, b = j[0] - 3, j[-1] + 4; t[0, a:b, :3] = t[0, a - 3, :3]; t[0, (a + b) // 2 - 1:(a + b) // 2 + 1, :3] = (t[0, a - 3, :3] * .62).astype(np.uint8)
    return np.vstack([c, np.repeat(t, n, 0)])


def put(im, c, z, cx, top):
    c = cv2.resize(c, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC if z > 1 else cv2.INTER_AREA); y0 = int(top); x0 = int(cx - c.shape[1] / 2); o = im.copy(); a0, b0, a1, b1 = max(0, x0), max(0, y0), min(W, x0 + c.shape[1]), min(HH, y0 + c.shape[0]); q = c[b0 - y0:b1 - y0, a0 - x0:a1 - x0]; a = np.clip(q[..., 3:].astype(np.float32), 0, 255) / 255; o[b0:b1, a0:a1] = (o[b0:b1, a0:a1] * (1 - a) + q[..., :3] * a).astype(np.uint8); return o


def wall(col=(96, 176, 226), cy=900, dark=.42):
    yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); g = 1.12 - dark * np.clip(np.hypot((xx - 540) / 900, (yy - cy) / 1300), 0, 1) ** 1.5; return np.clip(np.float32(col) * g[..., None], 0, 255).astype(np.uint8)


def two(y0=0):
    im = np.zeros((HH, W, 3), np.uint8); im[:, :540] = [int(v * 255) for v in V.BL[::-1]]; im[:, 540:] = [int(v * 255) for v in V.RD[::-1]]; return im


def glow(im, x, y, r, col=(40, 150, 255), k=.55):
    yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); m = (np.clip(1 - np.hypot(xx - x, yy - y) / r, 0, 1) ** 1.4 * k)[..., None]; return np.clip(im * (1 - m) + np.float32(col) * m, 0, 255).astype(np.uint8)


def a_():
    r = Q.KEY(78).astype(np.uint8); ys, xs = np.nonzero(r[..., 3] > 60); r = r[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; g = r[..., 1].astype(int) - np.maximum(r[..., 2], r[..., 0]).astype(int); r[..., 1] = np.where(g > 0, np.maximum(r[..., 2], r[..., 0]), r[..., 1]); r[..., 3] = cv2.erode(r[..., 3], np.ones((3, 3), np.uint8)); z = 1.72; im = glow(wall((92, 160, 206)), 420, 960, 760); im = put(im, r, z, 425, 640); im = put(im, suzan(2), 1.27, 806, 1200); return HC.title(HC.title(im, "ON FIRE.", size=200, y=406), "FOR YOU.", size=200, y=594)


def b_():
    im = wall((112, 176, 212)); x, y, w, h = 110, 655, 860, 600
    def fr(c):
        c.set_source_rgba(0, 0, 0, .28); c.rectangle(x - 4, y + 10, w + 30, h + 26); c.fill()
        for a, b, col in ((x, w / 2, V.BL), (x + w / 2, w / 2, V.RD)):
            c.rectangle(a, y, b, h); c.set_source_rgb(*col); c.fill()
    im = A.ink(im, fr); k = put(im, mike(0), 1.13, 540, y + 22); im[y:y + h, x:x + w] = k[y:y + h, x:x + w]
    def ed(c):
        c.rectangle(x, y, w, h); c.set_source_rgb(1, 1, 1); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*A.INK); c.set_line_width(5); c.rectangle(x - 14, y - 14, w + 28, h + 28); c.stroke()
    im = A.ink(im, ed); im = put(im, suzan(3), 1.42, 540, 1180); return HC.title(HC.title(im, "VOTE FOR", size=186, y=404), "CAIN.", size=222, y=598)


def c_():
    im = two(); im = put(im, mike(1), 1.62, 690, 690); im = put(im, suzan(5), 1.40, 300, 1150); return HC.title(HC.title(im, "HE SAID", size=200, y=406), "YES.", size=236, y=616)


if __name__ == "__main__":
    F = []
    for n in ARG:
        im = {"A": a_, "B": b_, "C": c_}[n](); cv2.imwrite(os.path.join(OUT, "cover_cain_%s_v1.png" % n), im); s = HC.checks("cain_%s" % n, im); F.append(np.hstack([cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA), np.full((960, 20, 3), 255, np.uint8)])); F.append(np.vstack([cv2.resize(cv2.resize(im, (120, 213), interpolation=cv2.INTER_AREA), (120, 213)), np.full((747, 120, 3), 255, np.uint8)])); F.append(np.full((960, 30, 3), 255, np.uint8))
    cv2.imwrite("/tmp/Vote_for_Cain_virseliai_ABC.png", np.hstack(F))
