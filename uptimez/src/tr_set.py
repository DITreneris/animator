"""The roof terrace, character scale (16:9 world, 960x540) — planning sketch for E17's frame story.

Geometry is taken FROM the bird's-eye building model (src/bld_set.py, roof()), so the two pictures agree:
the building is 16 m x 10 m; the deck is the front-right two thirds (x 6.2..15.0, y 1.0..9.0); the lift's
machine box stands back-left (x 1.0..5.4, y 5.0..9.4, 3 m) with its stair door on its right face; planters
run along the back edge (y 7.6..8.8); two round tables at (9.0, 3.4) and (13.0, 4.6); the railing runs the
front edge (y 0.6) and the right edge (x 15.4); string lights go from the box to the front-right corner.

The camera stands at the BACK of the roof and looks at the front railing. So screen x is the building's x,
depth into screen is the building's y, and the city sits beyond the rail, above the men.

This is a STAGING SKETCH for the set page, not a drawing script for a film: the cast is drawn only to be
flattened into silhouettes (marks, framing, cuts at the edges), so it does not pin a hands edition and no
shot is built from it. A film on this set calls canon_enforce.setup() as every new drawing script does.

  python3 tr_set.py        -> ../series/tr_plan_v1.png, tr_still_*.png, tr_sil_*.png
"""
import math
import os
import cairo

import pt_room as R

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "series")
INK = (0.16, 0.11, 0.09)

# the world
F = 400.0            # the railing's base: the deck's far edge
MID = 458.0
FRONT = 500.0
X0, X1 = 150.0, 900.0   # the deck's span on screen, building x 6.2 -> 15.0 (8.8 m)
MPX = (X1 - X0) / 8.8   # px per metre across, at the rail

# marks: (x, feet, scale) — canon scales, not new ones
MARKS = {
    "father": (440.0, MID, 0.581672),     # canon scale; left, at the rail
    "client": (575.0, MID, 0.52),         # canon scale; right, a head over Father
    "table":  (760.0, 470.0),             # the near round table (bld_set 13.0, 4.6)
    "box":    (60.0, 436.0),              # the lift's machine box, back-left, clipped by the frame edge
}

PAL = {
    "sky_hi": (0.42, 0.58, 0.70),
    "sky_lo": (0.76, 0.80, 0.78),
    "city":   (0.52, 0.52, 0.54),
    "city_b": (0.44, 0.44, 0.47),
    "rail":   (0.80, 0.82, 0.85),
    "deck":   (0.64, 0.50, 0.40),
    "deck_b": (0.56, 0.43, 0.34),
    "plant":  (0.36, 0.55, 0.38),
    "pot":    (0.61, 0.35, 0.27),
    "box":    (0.74, 0.76, 0.79),
    "table":  (0.70, 0.72, 0.75),
}


def _grad(c, y0, y1, a, b):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *a)
    g.add_color_stop_rgb(1, *b)
    c.set_source(g)
    c.rectangle(-400, y0, 1800, y1 - y0)
    c.fill()


LIGHTS = [True]


def scene(c):
    """the terrace behind and under the cast, in the 960x540 world."""
    # sky
    _grad(c, -300, F - 126, PAL["sky_hi"], PAL["sky_lo"])
    # the horizon at eye level; the city below it, seen THROUGH the railing (lesson 244: own colours)
    HZ = F - 130
    # the far band: everything beyond, one pale plane
    c.rectangle(-400, HZ + 30, 1800, F - HZ - 30)
    c.set_source_rgb(0.66, 0.68, 0.70)
    c.fill()
    # the blocks: varied widths with gaps, each its own colour, tops below the horizon
    blocks = [(-90, 120, 18, 0.46), (40, 86, 44, 0.54), (138, 64, 26, 0.50), (214, 104, 56, 0.44),
              (330, 72, 34, 0.56), (414, 118, 22, 0.49), (544, 68, 50, 0.43), (624, 96, 30, 0.52),
              (732, 78, 60, 0.47), (822, 110, 38, 0.55), (944, 90, 24, 0.45)]
    for x, w, top, v in blocks:
        c.rectangle(x, HZ + top, w, F - HZ - top)
        c.set_source_rgb(v, v + 0.015, v + 0.04)
        c.fill()
        # two or three lit windows, small, so it reads as a city and not a wall
        c.set_source_rgba(0.95, 0.93, 0.86, 0.35)
        for i in range(2):
            for j in range(2):
                c.rectangle(x + 12 + i * (w - 36), HZ + top + 16 + j * 20, 10, 8)
        c.fill()
    # haze toward the horizon, light: distance, never fog
    g = cairo.LinearGradient(0, HZ, 0, F)
    g.add_color_stop_rgba(0, *PAL["sky_lo"], 0.50)
    g.add_color_stop_rgba(1, *PAL["sky_lo"], 0.04)
    c.set_source(g)
    c.rectangle(-400, HZ, 1800, F - HZ)
    c.fill()

    # the deck: boards running away from the camera, on the vanishing point at x 480
    c.rectangle(-400, F, 1800, 540 - F + 200)
    c.set_source_rgb(*PAL["deck"])
    c.fill()
    c.set_source_rgba(*INK, 0.20)
    c.set_line_width(1.5)
    for k in range(-3, 13):
        a = X0 + (X1 - X0) * k / 9.0
        c.move_to(a, F)
        c.line_to(480 + (a - 480) * 2.6, 760)
    c.stroke()
    # two seams across, spreading toward the camera
    for y, lw in ((F + 26, 1.2), (F + 86, 1.6), (F + 180, 2.0)):
        c.set_source_rgba(*INK, 0.16)
        c.set_line_width(lw)
        c.move_to(-400, y)
        c.line_to(1400, y)
        c.stroke()

    # the parapet rim at the deck's far edge
    c.rectangle(-400, F - 14, 1800, 14)
    c.set_source_rgb(*PAL["deck_b"])
    c.fill()
    c.set_source_rgb(*INK)
    c.set_line_width(2.0)
    c.move_to(-400, F - 14)
    c.line_to(1400, F - 14)
    c.stroke()

    # the railing: posts and a top rail, along the front edge
    top = F - 96
    c.set_source_rgb(*INK)
    c.set_line_width(6.0)
    c.move_to(-400, top)
    c.line_to(1400, top)
    c.stroke()
    c.set_source_rgb(*PAL["rail"])
    c.set_line_width(3.0)
    c.move_to(-400, top)
    c.line_to(1400, top)
    c.stroke()
    for k in range(-4, 15):
        x = X0 + (X1 - X0) * k / 10.0
        c.set_source_rgb(*INK)
        c.set_line_width(3.4)
        c.move_to(x, top)
        c.line_to(x, F - 12)
        c.stroke()
        c.set_source_rgb(*PAL["rail"])
        c.set_line_width(1.6)
        c.move_to(x, top)
        c.line_to(x, F - 12)
        c.stroke()

    # the lift's machine box at the frame's left, deep: a flat block with the stair door on its right face
    bx, by = MARKS["box"]
    c.rectangle(bx - 230, by - 250, 250, 250)
    c.set_source_rgb(*PAL["box"])
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(2.2)
    c.stroke()
    c.rectangle(bx - 46, by - 150, 44, 150)
    c.set_source_rgb(*PAL["deck_b"])
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(1.8)
    c.stroke()

    # one planter at the left, in from the box (the back-edge row, read as one piece)
    c.rectangle(bx + 40, F - 40, 120, 40)
    c.set_source_rgb(*PAL["pot"])
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(1.8)
    c.stroke()
    c.save()
    c.translate(bx + 100, F - 44)
    c.scale(1, 0.62)
    c.new_sub_path()
    c.arc(0, 0, 54, 0, 2 * math.pi)
    c.restore()
    c.set_source_rgb(*PAL["plant"])
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(1.8)
    c.stroke()

    # the far round table (bld_set 9.0, 3.4), behind the men, smaller and higher
    for tx, ty, rr in ((389.0, 438.0, 54.0),):
        c.set_source_rgb(*INK)
        c.set_line_width(5.0)
        c.move_to(tx, ty)
        c.line_to(tx, ty - 50)
        c.stroke()
        c.save()
        c.translate(tx, ty - 53)
        c.scale(1, 0.34)
        c.new_sub_path()
        c.arc(0, 0, rr, 0, 2 * math.pi)
        c.restore()
        c.set_source_rgb(*PAL["table"])
        c.fill_preserve()
        c.set_source_rgb(*INK)
        c.set_line_width(1.8)
        c.stroke()

    # the near round table, right: a top on one post, clear of the men
    tx, ty = MARKS["table"]
    c.set_source_rgb(*INK)
    c.set_line_width(7.0)
    c.move_to(tx, ty)
    c.line_to(tx, ty - 70)
    c.stroke()
    c.save()
    c.translate(tx, ty - 74)
    c.scale(1, 0.34)
    c.new_sub_path()
    c.arc(0, 0, 76, 0, 2 * math.pi)
    c.restore()
    c.set_source_rgb(*PAL["table"])
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(2.2)
    c.stroke()

    # contact shadows at the two marks (lock v3: a soft spread and a tight core)
    for who, w in (("father", 54), ("client", 64)):
        sx, feet, _ = MARKS[who]
        for rx, a in ((w * 1.5, 0.10), (w, 0.18), (w * 0.55, 0.26)):
            c.save()
            c.translate(sx, feet)
            c.scale(1, 0.22)
            c.new_sub_path()
            c.arc(0, 0, rx, 0, 2 * math.pi)
            c.restore()
            c.set_source_rgba(0.35, 0.28, 0.22, a)
            c.fill()

    # string lights, from the box to the right edge, slack
    if not LIGHTS[0]:                                       # opt-in off (E17 cover: nothing behind the title)
        return
    c.set_source_rgba(*INK, 0.6)
    c.set_line_width(1.8)
    c.move_to(bx - 10, by - 250)
    c.curve_to(400, F - 190, 700, F - 190, 1000, F - 230)
    c.stroke()
    for k in range(1, 9):
        t = k / 9.0
        x = (1 - t) ** 2 * (bx - 10) + 2 * (1 - t) * t * 550 + t * t * 1000
        y = (1 - t) ** 2 * (by - 250) + 2 * (1 - t) * t * (F - 190) + t * t * (F - 230)
        c.new_sub_path()
        c.arc(x, y + 6, 4.0, 0, 2 * math.pi)
        c.set_source_rgb(0.86, 0.87, 0.85)
        c.fill()


# the cameras: cx, cy, zoom — read in through the 9:16 window, like the room's
CAMS = {
    "T0": ((523, 304, 1.95), "frame 0 and the last frame: the two-shot at the rail, sky over them"),
    "T1": ((440, 400, 2.60), "the invoice: Father's hand opening over the rail (insert)"),
    "T2": ((575, 395, 2.50), "the cup: the Client's fist (insert)"),
}


def still(cam, out=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(s)
    c.set_source_rgb(1, 1, 1)
    c.paint()
    c.save()
    R.view(c, *cam)
    scene(c)
    c.restore()
    if out:
        s.write_to_png(out)
    return s


def _father(x, f, look=(0, 0)):
    def d(k):
        import dh_cast as dc
        return dc.father(k, x, f, 0.581672, "stand", "hard", look)
    return d


def _client(x, f, look=(0, 0)):
    def d(k):
        import client_ps as cp
        return cp.client(k, x, f, 0.52, look=look)
    return d


CAST = {
    "T0": [("Client", _client(MARKS["client"][0], MID, look=(-0.7, 0.0))),
           ("Father", _father(MARKS["father"][0], MID, look=(-0.8, 0.0)))],
    "T1": [("Father", _father(MARKS["father"][0], MID, look=(-0.4, 0.4)))],
    "T2": [("Client", _client(MARKS["client"][0], MID, look=(-0.6, 0.1)))],
}


def still_v2(name, out):
    """the terrace with the cast as dark-slate silhouettes; returns the boxes and the measured faults."""
    import numpy as np
    from kit import Ctx
    import canon_hands
    cam, _ = CAMS[name]
    base = still(cam)
    sil = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    boxes = {}
    for who, fn in CAST.get(name, []):
        one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        k = Ctx(cairo.Context(one), 0)
        k.c.save()
        R.view(k.c, *cam)
        with canon_hands.people():
            fn(k)
        k.c.restore()
        a = np.ndarray((960, 540, 4), np.uint8, one.get_data())[:, :, 3]
        ys, xs = np.nonzero(a > 20)
        if len(xs):
            boxes[who] = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
        cc = cairo.Context(sil)
        cc.set_source_surface(one, 0, 0)
        cc.paint()
    a = np.ndarray((960, 540, 4), np.uint8, sil.get_data())[:, :, 3].copy()
    img = np.ndarray((960, 540, 4), np.uint8, base.get_data())
    m = a > 20
    img[m, 0], img[m, 1], img[m, 2] = 70, 52, 46
    base.mark_dirty()
    base.write_to_png(out)
    faults = []
    for who, (x0, y0, x1, y1) in boxes.items():
        if x0 <= 1 or x1 >= 538:
            faults.append("%s cut at the %s edge" % (who, "left" if x0 <= 1 else "right"))
        if y0 <= 1:
            faults.append("%s cut at the top" % who)
        elif y0 < 48:
            faults.append("%s headroom %d px (< 5 %%)" % (who, y0))
        if y1 > 940:
            faults.append("%s runs off the bottom" % who)
    return boxes, faults


def plan(out):
    """the roof from above, in building metres, with the deck, the furniture, the marks and the camera cone."""
    W, D = 16.0, 10.0
    K = 56.0
    pad = 70
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * K) + pad * 2, int(D * K) + pad * 2)
    c = cairo.Context(s)
    c.set_source_rgb(1, 1, 1)
    c.paint()

    def P(x, y):
        # building y runs back into the block; the camera is at the back, so draw y downward = toward the rail
        return (pad + x * K, pad + (D - y) * K)

    # the roof slab
    c.rectangle(*P(0, D), W * K, D * K)
    c.set_source_rgb(0.90, 0.88, 0.84)
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(2.0)
    c.stroke()
    # the deck
    x0, y0 = P(6.2, 9.0)
    c.rectangle(x0, y0, (15.0 - 6.2) * K, (9.0 - 1.0) * K)
    c.set_source_rgb(*PAL["deck"])
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(1.6)
    c.stroke()
    # the machine box
    x0, y0 = P(1.0, 9.4)
    c.rectangle(x0, y0, 4.4 * K, 4.4 * K)
    c.set_source_rgb(*PAL["box"])
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(1.6)
    c.stroke()
    c.move_to(*P(5.4, 8.2))
    c.line_to(*P(5.4, 6.0))
    c.set_source_rgb(0.8, 0.3, 0.2)
    c.set_line_width(4.0)
    c.stroke()
    # planters
    for a in (7.0, 10.0, 13.0):
        x0, y0 = P(a, 8.8)
        c.rectangle(x0, y0, 2.2 * K, 1.2 * K)
        c.set_source_rgb(*PAL["plant"])
        c.fill_preserve()
        c.set_source_rgb(*INK)
        c.set_line_width(1.2)
        c.stroke()
    # tables
    for tx, ty in ((9.0, 3.4), (13.0, 4.6)):
        c.new_sub_path()
        c.arc(*P(tx, ty), 0.6 * K, 0, 2 * math.pi)
        c.set_source_rgb(*PAL["table"])
        c.fill_preserve()
        c.set_source_rgb(*INK)
        c.set_line_width(1.4)
        c.stroke()
    # the railing: front edge and right edge
    c.set_source_rgb(0.15, 0.35, 0.6)
    c.set_line_width(5.0)
    c.move_to(*P(0.6, 0.6))
    c.line_to(*P(15.4, 0.6))
    c.line_to(*P(15.4, 9.4))
    c.stroke()
    # the camera at the back, its cone to the rail
    cam = P(10.6, 9.6)
    c.set_source_rgba(0.1, 0.1, 0.1, 0.10)
    c.move_to(*cam)
    c.line_to(*P(5.6, 0.2))
    c.line_to(*P(15.6, 0.2))
    c.close_path()
    c.fill()
    c.new_sub_path()
    c.arc(cam[0], cam[1], 9, 0, 2 * math.pi)
    c.set_source_rgb(0.1, 0.1, 0.1)
    c.fill()
    # the marks, from the screen xs: building x = 6.2 + (sx - X0)/MPX
    for who, col in (("father", (0.75, 0.2, 0.15)), ("client", (0.15, 0.3, 0.7))):
        sx, feet, _ = MARKS[who]
        bx = 6.2 + (sx - X0) / MPX
        by = 2.2                                        # both at the rail plane: 2.2 m in, one step from it
        c.new_sub_path()
        c.arc(*P(bx, by), 11, 0, 2 * math.pi)
        c.set_source_rgb(*col)
        c.fill()
        c.move_to(P(bx, by)[0] - 26, P(bx, by)[1] + 32)
        c.set_source_rgb(*INK)
        c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(19)
        c.show_text("%s (%.1f, %.1f)" % (who.upper(), bx, by))
    # labels
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(17)
    for t, x, y in (("rail / city", 7.2, 0.2), ("lift box + stair door", 1.2, 5.4),
                    ("planters", 10.2, 9.2), ("camera T0", 9.4, 9.9)):
        c.move_to(*P(x, y))
        c.set_source_rgb(*INK)
        c.show_text(t)
    s.write_to_png(out)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    plan(OUT + "/tr_plan_v1.png")
    for k, (cam, _) in CAMS.items():
        still(cam, OUT + "/tr_still_%s.png" % k)
        b, f = still_v2(k, OUT + "/tr_sil_%s.png" % k)
        print(k, b, f)
