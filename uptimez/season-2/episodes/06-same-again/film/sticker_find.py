# E06: the FIND sticker (Tomas, 2 Jan, pick A): after the signature Don slaps the season's FIND sticker on Flora's
# open door, as Don does on Benny's sign in E04 (shot 5.1s). Everything reused: the sticker drawing is E04's
# find_sticker (E05's released design), the hand is Don's own Gemini back-view hand don_back_4 as E04's don_press
# places it, mirrored so it is his LEFT hand: in E06 his right sleeve was cut off and that hand holds the contract.
import math, cairo, cv2, numpy as np
import door as DR
D = "/home/claude/e06g/"
W, H = 1080, 1920
INK = (.15, .11, .10)
_C = {}


def find_sticker(c, x, y, r, rot=.14):
    """E04 e04_new_shots_v2.find_sticker, run from its own source (ref/ holds origin/main's copy)"""
    if 'fs' not in _C:
        s = open(D + "ref/e04_new_shots_v2.py").read(); s = s[s.index("def find_sticker"):]; ns = dict(INK=INK, math=math)
        exec(s[:s.index("\n\n\n")], ns); _C['fs'] = ns["find_sticker"]
    _C['fs'](c, x, y, r, rot)


def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)


def over(im, s):
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32); al = a[..., 3:] / 255
    return (a[..., :3] + im.astype(np.float32) * (1 - al)).clip(0, 255).astype(np.uint8)   # cairo is premultiplied


def don_press(im, tx, ty, lean, z, mirror=True):
    """E04 e04_new_shots_v3.don_press, with mirror=True for his left hand: fingertip at (tx, ty)"""
    r = cv2.imread(D + "ref/don_back_4.png", -1)
    r = (r[:, ::-1] if mirror else r)[:, :1070 - 762] if mirror else r[:, 762:]
    r = r.copy(); a = r[..., 3]; CUT = 812; ys, xs = np.nonzero(a[:CUT] > 128); top = ys.min(); tipx = xs[ys < top + 8].mean()
    sl = np.nonzero(a[CUT - 4] > 128)[0]; x0, x1 = int(sl.min()), int(sl.max())
    pm = r.astype(np.float32); pm[CUT:] = 0; pm[..., :3] *= pm[..., 3:] / 255
    R = np.float32([[math.cos(lean), -math.sin(lean)], [math.sin(lean), math.cos(lean)]]) * z
    T = np.float32([tx, ty]) - R @ np.float32([tipx, top + 12]); M = np.hstack([R, T[:, None]]).astype(np.float32)
    far = ((x0 - 60, 2600), (x1 + 20, 2600)) if mirror else ((x1 + 60, 2600), (x0 - 20, 2600))
    pts = [M @ np.float32([x, y, 1]) for x, y in ((x0 + 3, CUT - 6), (x1 - 3, CUT - 6), far[1], far[0])]
    s, c = surf(); c.move_to(*map(float, pts[0])); [c.line_to(*map(float, q)) for q in pts[1:]]; c.close_path()
    c.set_source_rgb(.976, .984, .957); c.fill(); c.set_source_rgb(*INK); c.set_line_width(5 * z)
    for u, v in ((0, 3), (1, 2)): c.move_to(*map(float, pts[u])); c.line_to(*map(float, pts[v])); c.stroke()
    im = over(im, s); q = cv2.warpAffine(pm, M, (W, H), flags=cv2.INTER_CUBIC).clip(0, 255)
    return (q[..., :3] + im * (1 - q[..., 3:] / 255)).clip(0, 255).astype(np.uint8)


# on the open leaf in the wide (k13 after the insert): drawn in the leaf's own plane, as door._pane draws its frame
LEAF = (92, 300, 34)                   # leaf units (200 x 630, x 0 at the hinge: its inner face, the side Don stuck it on): mid-leaf, a little above the handle


def on_leaf(img, theta=None):
    theta = DR.THETA_OPEN if theta is None else theta; q = np.float32(DR.quad(theta)); k = 4
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 200 * k, 630 * k); c = cairo.Context(s); c.scale(k, k)
    find_sticker(c, LEAF[0], LEAF[1], LEAF[2]); a = np.ndarray((630 * k, 200 * k, 4), np.uint8, s.get_data()).astype(np.float32)
    src = np.float32([[0, 0], [200 * k, 0], [200 * k, 630 * k], [0, 630 * k]])
    M = cv2.getPerspectiveTransform(src, np.float32([q[0], q[1], q[2], q[3]]))
    w = cv2.warpPerspective(a, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA); al = w[..., 3:] / 255
    return (w[..., :3] + img.astype(np.float32) * (1 - al)).clip(0, 255).astype(np.uint8)


# the insert: close on the open door's glass, face-on. What is behind it is the window's own street.
STK = (520, 860, 135)
WALL = (206, 229, 226)                 # BGR, median through the open leaf at 26.55 s (1080 frame)                  # sticker centre and radius in the insert


def plate():
    if 'pl' not in _C:
        # the leaf stands open into the shop: through it is the shop's own cream wall, as in the wide (measured there
        # through the open leaf, 26.55 s), not the street
        o = np.zeros((H, W, 3), np.uint8) + np.uint8(WALL)
        s, c = surf(); lw = 20                                                # the leaf's one line in the set's colour, 7 px in the wide
        c.set_source_rgb(*[v / 255 for v in DR.OUT[::-1]]); c.set_line_width(lw)
        c.rectangle(-420, 150, 1404, 2200); c.stroke()                       # free edge at the right (as the open leaf in the wide), top rail; the rest out of frame
        c.set_source_rgb(90 / 255, 144 / 255, 88 / 255); c.rectangle(0, 0, W, 132); c.fill()              # the shop's green header over the door
        c.set_source_rgb(*[v / 255 for v in DR.OUT[::-1]]); c.set_line_width(lw); c.move_to(0, 132); c.line_to(W, 132); c.stroke()
        c.rectangle(924, 930, 38, 230); c.set_source_rgb(120 / 255, 118 / 255, 116 / 255); c.fill_preserve()   # the handle, as door._pane draws it
        c.set_source_rgb(*[v / 255 for v in DR.OUT[::-1]]); c.set_line_width(8); c.stroke()
        _C['pl'] = over(o, s)
    return _C['pl'].copy()


def insert(u, hit=.20):
    """u: seconds into the insert. E04 d5_1s timing: the sticker flies in, lands at `hit`, squashes, the hand presses and leaves"""
    im = plate(); x, y, r0 = STK; v = u - hit
    if v < 0: k = 1 - (u / hit) ** 2.4; X, Y, sq = x - 40 * k, y + 1010 * k, (1, 1)
    else: X, Y, sq = x, y, {0: (1.22, .80), 1: (.95, 1.06), 2: (1.03, .98)}.get(round(v * 15), (1, 1))
    s, c = surf(); c.translate(X, Y); c.scale(*sq); find_sticker(c, 0, 0, r0); im = over(im, s)
    if 0 <= v < .14:
        s, c = surf()
        for a in (-2.6, -1.9, -1.2, -.5, 2.7):
            c.move_to(x + (r0 + 18 + 300 * v) * math.cos(a), y + (r0 + 18 + 300 * v) * math.sin(a)); c.line_to(x + (r0 + 50 + 520 * v) * math.cos(a), y + (r0 + 50 + 520 * v) * math.sin(a))
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(1); c.stroke(); im = over(im, s)
    back = 0 if v < .10 else 560 * ((v - .10) / .24) ** 2            # 2 Jan (his note: too long): the whole insert is 0.5 s
    return don_press(im, X - .48 * r0 - back, Y + .66 * r0 + back * .85 + (12 if 0 <= v < .05 else 0), .50, 1.45)   # the tip on the lower rim, the word clear


if __name__ == "__main__":
    import sys
    for u in (.2, .333, .40, .6):
        cv2.imwrite("/tmp/ins_%03d.png" % int(u * 1000), insert(u))
