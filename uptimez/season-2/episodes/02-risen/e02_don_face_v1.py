"""E02 Risen: Don acts through Ruby's first question (Tomas 23 Dec: "Don's face does not change at the very start"). On the studio key 29-2 (E.calm, 1080x1920):
grin at her -> "Don...": a glance into the lens, brows up, the grin shrinks (me?) -> a blink -> "was it a miracle?": eyes up to his own halo, heavy lids, a saint's
closed smile (the season plan's RISEN) -> the grin again, and he leans in.      at(t) = parameters; draw(im, *at(t)) = the picture"""
import math, numpy as np, cv2, cairo
INK = (.075, .065, .07)
EYE = ((805.8, 712.0, 23.2, 24.3), (885.2, 716.6, 25.6, 25.2)); PUP = (-13.4, 1.0); BROW = ((805, 663.5, 17.5, -.06), (893, 669, 19, .22))
MIC = [(886, 788), (894, 781), (914, 780), (927, 777), (927, 802), (908, 806), (890, 804)]
# t: pupils (x, y), brows' lift, brows' inner raise, lids 0..1, mouth 1 = the grin .. 0 = the closed smile
KEYS = [(0, PUP, 0, 0, 0, 1), (.29, PUP, 0, 0, 0, 1), (.42, (1.5, 2), 9, 0, 0, .35), (.74, (1.5, 2), 9, 0, 0, .35), (.92, (-3, -8), 5, 5, .17, 0), (1.46, (-3, -8), 5, 5, .17, 0), (1.60, PUP, 0, 0, 0, 1), (9, PUP, 0, 0, 0, 1)]
BLINK = .76


def at(t):
    t = math.floor(t * 12 + 1e-6) / 12
    for a, b in zip(KEYS, KEYS[1:]):
        if a[0] <= t < b[0]:
            u = (t - a[0]) / (b[0] - a[0]); u = u * u * (3 - 2 * u); m = lambda p, q: p + (q - p) * u
            return ((round(m(a[1][0], b[1][0]), 1), round(m(a[1][1], b[1][1]), 1)),) + tuple(round(m(p, q), 2) for p, q in zip(a[2:], b[2:]))


_B = {}


def old_mouth(m):
    cv2.ellipse(m, (852, 778), (49, 30), 0, 0, 360, 255, -1); cv2.circle(m, (812, 762), 9, 255, -1); cv2.circle(m, (889, 762), 11, 255, -1); return m


def blank(im):
    """his head without brows, eyes and mouth: the skin's own gradient carried across; the headset's microphone kept"""
    if "b" not in _B:
        m = np.zeros(im.shape[:2], np.uint8)
        for x, y, a, b in EYE: cv2.ellipse(m, (int(x), int(y)), (int(a + 6), int(b + 6)), 0, 0, 360, 255, -1)
        for x, y, w, _ in BROW: cv2.ellipse(m, (int(x), int(y) + 2), (int(w + 7), 13), 0, 0, 360, 255, -1)
        old_mouth(m); cv2.fillPoly(m, [np.int32(MIC)], 0)
        x0, x1, y0, y1 = 740, 960, 620, 850; r = im[y0:y1, x0:x1].astype(np.float32); k = m[y0:y1, x0:x1] == 0; g = k & (np.abs(r - np.array([150, 190, 250])).sum(2) < 95)
        yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0] / 230.; A = np.stack([np.ones_like(xx), xx, yy, xx * yy, xx ** 2, yy ** 2], -1); o = im.copy()
        c = [np.linalg.lstsq(A[g], r[g][:, i], rcond=None)[0] for i in range(3)]; fit = np.stack([A @ q for q in c], -1); w = cv2.GaussianBlur(m, (0, 0), 1.5)[y0:y1, x0:x1, None] / 255.
        w[cv2.dilate((~k).astype(np.uint8), np.ones((3, 3))) == 0] = 0; o[y0:y1, x0:x1] = np.clip(r * (1 - w) + fit * w, 0, 255); _B["b"] = o
    return _B["b"]


def draw(im, pup, lift, inner, lid, grin):
    if (pup, lift, inner, lid, grin) == (PUP, 0, 0, 0, 1): return im
    im = im[..., :3]; o = blank(im).copy(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, im.shape[1], im.shape[0]); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    sk = blank(im)[690, 846][::-1] / 255.
    for i, (x, y, a, b) in enumerate(EYE):
        c.save(); c.translate(x, y); c.scale(a, b); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.99, .985, .98); c.fill_preserve(); c.save(); c.clip()
        c.set_source_rgb(*INK); c.arc(x + pup[0], y + pup[1], 6.6, 0, 7); c.fill()
        if lid:
            ly = y - b + 2 * b * lid; c.rectangle(x - a - 2, y - b - 4, 2 * a + 4, ly - y + b + 4); c.set_source_rgb(*sk); c.fill(); c.set_source_rgb(*INK); c.set_line_width(4); c.move_to(x - a, ly); c.curve_to(x - a / 2, ly + 3, x + a / 2, ly + 3, x + a, ly); c.stroke()
        c.restore(); c.save(); c.translate(x, y); c.scale(a, b); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*INK); c.set_line_width(3.2); c.stroke()
        x, y, w, tl = BROW[i]; sg = 1 if i == 0 else -1; c.save(); c.translate(x, y - lift); c.rotate(tl - sg * inner * .045)
        c.move_to(-w, 5); c.curve_to(-w * .4, -5, w * .5, -5.5, w, 1); c.set_line_width(5.2); c.stroke(); c.restore()
    if grin < 1:
        x, y, w = 851, 777, 30 + 6 * grin; h = 24 * grin
        c.move_to(x - w, y - 3); c.curve_to(x - w * .5, y + 10, x + w * .5, y + 10, x + w, y - 4)
        if h > 3:
            c.curve_to(x + w * .7, y + 10 + h, x - w * .7, y + 10 + h, x - w, y - 3); c.close_path(); c.set_source_rgb(.36, .08, .09); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(3.6); c.stroke()
        for sg in (-1, 1): c.move_to(x + sg * (w + 3), y - 8); c.curve_to(x + sg * (w + 1), y - 4, x + sg * (w - 1), y - 2, x + sg * (w - 4), y - 1); c.stroke()
    s.flush(); q = np.ndarray((im.shape[0], im.shape[1], 4), np.uint8, s.get_data()).astype(np.float32); al = q[..., 3:] / 255.; r = np.clip(o * (1 - al) + q[..., :3], 0, 255).astype(np.uint8)
    if grin == 1: m = old_mouth(np.zeros(im.shape[:2], np.uint8))
    else: m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(MIC)], 255)
    m = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.; return (r * (1 - m) + im * m).astype(np.uint8)
