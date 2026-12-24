"""Suzan talks with her own lips (Tomas, 23 Dec 20:15: "the lips differ when Suzan speaks"): her drawn mouth is parted along its own line. The upper lip stays, the lower lip and the chin give way,
teeth and dark between them; U and O draw the corners in. Nothing of the shared mouths is used.      seam = the line between her lips, corner to corner, in the picture's px"""
import math, cv2, cairo, numpy as np
from scipy.interpolate import PchipInterpolator
#        depth, width of the whole mouth, share of the seam that opens, teeth, tongue
SHAPE = {"C": (.055, .97, .74, .62, 0), "E": (.105, 1.0, .82, .46, 0), "A": (.185, .95, .82, .26, 1), "O": (.150, .86, .74, .16, 0), "U": (.085, .83, .56, 0, 0), "F": (.045, .96, .70, .95, 0)}
INK = (.105, .06, .05); Z = 4


def talk(im, seam, code, low, gain=1., line=2.4):
    """im: BGR(A), a new picture comes back. low: the lower lip's height under the seam in px."""
    dep, q, share, teeth, tongue = SHAPE[code]; sx, sy = np.float32(seam).T; L = sx[-1] - sx[0]; cx = (sx[0] + sx[-1]) / 2; D = dep * L * gain; x0, x1, y0, y1 = int(cx - L * .85), int(cx + L * .85), int(sy.min() - L * .34), int(sy.max() + low + L * .62)
    p = cv2.resize(im[y0:y1, x0:x1, :3], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); h, w = p.shape[:2]; X, Y = np.meshgrid((np.arange(w, dtype=np.float32) + .5) / Z + x0 - .5, (np.arange(h, dtype=np.float32) + .5) / Z + y0 - .5)
    my = float(sy.mean()); r = np.sqrt(((X - cx) / (L * .5)) ** 2 + ((Y - my) / (L * .42)) ** 2); m = np.clip((1.26 - r) / (1.24 - q), 0, 1); m = m * m * (3 - 2 * m); X1 = X + (X - cx) * (1 / q - 1) * m      # the corners drawn in
    kx = cx + (sx - cx) * q; S = PchipInterpolator(kx, sy); xs = np.clip(X[0], kx[0], kx[-1]); s = S(xs).astype(np.float32); a, b = cx - (kx[-1] - kx[0]) * share / 2, cx + (kx[-1] - kx[0]) * share / 2; prof = lambda x: np.clip(1 - np.abs((x - cx) / ((b - a) / 2)) ** 2.3, 0, 1) ** .75; wide = np.clip(1 - np.abs((X[0] - cx) / ((kx[-1] - kx[0]) * .56)) ** 2.4, 0, 1); g = D * prof(X[0]); up = .16 * g
    bot = s + g; v = Y - bot[None]; keep = low + 2; fade = L * .42; fall = np.clip(1 - (v - keep) / fade, 0, 1); fall = fall * fall * (3 - 2 * fall); jaw = np.maximum(g, D * .62 * wide); Y1 = np.where(v >= 0, Y - (g[None] * (fall > 0.999) + jaw[None] * fall * (fall <= .999)), Y); Y1 = np.where(v >= 0, Y - (g[None] + (jaw - g)[None] * np.clip((v - keep) / 6, 0, 1)) * fall, Y1)
    uu = Y - (s - up)[None]; f2 = np.clip(1 + uu / (L * .16), 0, 1); Y1 = np.where((uu < 0), Y + up[None] * f2, Y1); o = cv2.remap(p, ((X1 - x0 + .5) * Z - .5).astype(np.float32), ((Y1 - y0 + .5) * Z - .5).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    t = np.linspace(a, b, 60); top = S(t) - .16 * D * prof(t); low_ = S(t) + D * prof(t); sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); c.scale(Z, Z); c.translate(-x0 + .5, -y0 + .5); c.set_line_join(1); c.set_line_cap(1)

    def ring():
        c.new_path(); [c.line_to(x, y) for x, y in zip(t, top)]; [c.line_to(x, y) for x, y in zip(t[::-1], low_[::-1])]; c.close_path()
    ring(); c.set_source_rgb(.27, .065, .07); c.fill(); c.save(); ring(); c.clip()
    if tongue:
        c.save(); c.translate(cx, S(cx) + D * 1.02); c.scale((b - a) * .30, D * .42); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.72, .27, .28); c.fill()
    if teeth:
        c.new_path(); n = 1.16 * D * prof(t) * teeth; n = np.minimum(n, L * .062); [c.line_to(x, y - 1) for x, y in zip(t, top)]; [c.line_to(x, y) for x, y in zip(t[::-1], (top + n)[::-1])]; c.close_path(); c.set_source_rgb(.975, .955, .93); c.fill()
    c.restore(); c.set_source_rgb(*INK); c.set_line_width(line); ring(); c.stroke(); c.new_path(); T = np.linspace(kx[0], kx[-1], 60); [c.line_to(x, S(x) - (.16 * D * prof(np.array([x]))[0])) for x in T if x <= a]; c.stroke(); c.new_path(); [c.line_to(x, S(x)) for x in T if x >= b]; c.stroke(); sf.flush()
    q_ = np.ndarray((h, w, 4), np.uint8, sf.get_data()).astype(np.float32); o = np.clip(o * (1 - q_[..., 3:] / 255) + q_[..., :3], 0, 255).astype(np.uint8); o = cv2.resize(o, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); e = np.zeros((y1 - y0, x1 - x0), np.float32); e[3:-3, 3:-3] = 1; e = cv2.GaussianBlur(e, (0, 0), 1.6)[..., None]; r_ = im.copy(); z = r_[y0:y1, x0:x1]; z[..., :3] = (z[..., :3] * (1 - e) + o * e).astype(np.uint8); return r_


CLOSE = [(838.7, 463.7), (857.5, 475), (877.5, 480), (897.5, 483), (915, 482), (932.5, 475.5), (945, 465.5)]      # her small sad smile (43_b, shot 3)
TIRED = [(154.35, 288.1), (164.6, 281.85), (175.85, 278.35), (187.1, 278.6), (199.6, 278.1), (209.6, 282.35), (219.1, 287.35)]      # the tired bust ("Please.")


def close(im, code, dx=0):
    return talk(im, [(x - dx, y) for x, y in CLOSE], code, 21)


def tired(im, code):
    return talk(im, TIRED, code, 15, .95, 1.9)
