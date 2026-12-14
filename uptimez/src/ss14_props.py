"""Secret Santa v14 props, polished after the outside props audit (Tomas, 14 Dec: "yes" to 1 and 2). v14 only:
ss_set.present and xmas_set.banner stay as shipped (Secret Santa v1-v13 and Happy Compliance keep drawing them);
ss14_set_sheet switches to these through POLISH[0].

1. The gift: the front face as before, plus a top plane drawn the way the canon counter draws its own (bp_set
   _counter_v3: the back edge inset at both ends, no side face: the camera looks straight at it); a contact shadow
   down and to the right (bp_set: "contact shadows down and to the right, #817463"); the ribbon runs up the front
   and on across the top; a bow of two folded loops and a knot (not two balloons); Don's stripes run on across the top.
2. The banner: Happy Compliance's string, letters and colours; each flag hangs from the string at its point and
   turns with it, with a fixed +-3 deg of hand-hung irregularity; a faint contact shadow on the wall.
Units are ss_set.present's and xmas_set.banner's own: callers scale as before."""
import math
import random
import kit
from kit import INK

SHADE = (0.506, 0.455, 0.388)             # bp_set SHADE, #817463
DEPTH = 0.28                              # the top plane's depth, as a share of the box width
INSET_L, INSET_R = 0.08, 0.06             # the back edge's inset at the left and right ends (the counter's 8 and 6)


def _mix(col, f):
    return tuple(min(1.0, max(0.0, v * f)) for v in col)


def _poly(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()


def _stripes(c, pts, x0, x1, y0, y1, col):
    c.save(); _poly(c, pts); c.clip()
    c.set_source_rgba(*col, 0.8); c.set_line_width(4)
    h = y1 - y0
    i = -12
    while x0 + i * 10 < x1 + h:
        c.move_to(x0 + i * 10, y1); c.line_to(x0 + i * 10 + h, y0); c.stroke()
        i += 1
    c.restore()


def _loop(c, kx, ky, side, ribbon, lw):
    """One folded loop: out from the knot to a rounded fold, back in; the fold's crease drawn inside."""
    s = side
    pts_out = (kx + s * 3, ky - 2, kx + s * 15, ky - 13, kx + s * 19, ky - 6)
    pts_back = (kx + s * 21, ky + 1, kx + s * 12, ky + 3, kx + s * 3, ky + 1)
    c.move_to(kx, ky)
    c.curve_to(*pts_out); c.curve_to(*pts_back); c.close_path()
    c.set_source_rgb(*ribbon); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    c.set_source_rgba(*_mix(ribbon, 0.72), 0.9); c.set_line_width(lw * 0.8)          # the crease
    c.move_to(kx + s * 5, ky - 1); c.curve_to(kx + s * 10, ky - 5, kx + s * 14, ky - 6, kx + s * 17, ky - 4); c.stroke()


def present(k, x, y, w, h, paper, ribbon, seed=0, stripes=None):
    """(x, y) = bottom centre, as ss_set.present."""
    c = k.c
    d = DEPTH * w
    fl, fr, top = x - w / 2, x + w / 2, y - h
    back = top - d
    front = [(fl, top), (fr, top), (fr, y), (fl, y)]
    lid = [(fl, top), (fr, top), (fr - INSET_R * w, back), (fl + INSET_L * w, back)]
    # the contact shadow on the counter, down and to the right
    c.save(); c.translate(x + w * 0.10, y + 1.5); c.scale(w * 0.56, 3.2)
    c.arc(0, 0, 1, 0, 2 * math.pi); c.set_source_rgba(*SHADE, 0.45); c.fill(); c.restore()
    # front and lid
    c.set_line_join(1)
    _poly(c, front); c.set_source_rgb(*paper); c.fill()
    _poly(c, lid); c.set_source_rgb(*_mix(paper, 1.14)); c.fill()
    if stripes:
        _stripes(c, front, fl, fr, top, y, stripes)
        _stripes(c, lid, fl, fr, back, top, _mix(stripes, 1.0))
    # the ribbon: up the front, then over the lid to the back edge; and across the lid, side to side
    rw = 8.0
    mid_back = (fl + INSET_L * w + fr - INSET_R * w) / 2
    c.set_source_rgb(*ribbon)
    _poly(c, [(x - rw / 2, y), (x + rw / 2, y), (x + rw / 2, top), (x - rw / 2, top)]); c.fill()
    _poly(c, [(x - rw / 2, top), (x + rw / 2, top), (mid_back + rw * 0.4, back), (mid_back - rw * 0.4, back)]); c.fill()
    ly = top - d * 0.5
    _poly(c, [(fl + INSET_L * w * 0.5, ly - rw * 0.32), (fr - INSET_R * w * 0.5, ly - rw * 0.32),
              (fr - INSET_R * w * 0.5, ly + rw * 0.32), (fl + INSET_L * w * 0.5, ly + rw * 0.32)]); c.fill()
    c.set_source_rgba(*_mix(ribbon, 0.75), 1.0); c.set_line_width(1.0)          # the ribbon's edges
    for sx in (-1, 1):
        c.move_to(x + sx * rw / 2, y); c.line_to(x + sx * rw / 2, top); c.stroke()
    # outlines
    c.set_source_rgb(*INK); c.set_line_width(2.0)
    _poly(c, front); c.stroke()
    c.set_line_width(1.6); _poly(c, lid); c.stroke()
    # the bow: two folded loops and a knot, on the lid's middle
    kx, ky = (x + mid_back) / 2, ly
    for side in (-1, 1):
        _loop(c, kx, ky, side, ribbon, 1.4)
    for side in (-1, 1):                                     # two short tails
        c.move_to(kx + side * 2, ky + 2); c.line_to(kx + side * 8, ky + 9); c.line_to(kx + side * 5, ky + 10)
        c.line_to(kx + side * 0.5, ky + 3); c.close_path()
        c.set_source_rgb(*_mix(ribbon, 0.9)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    c.save(); c.translate(kx, ky); c.scale(4.2, 3.4); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*_mix(ribbon, 0.92)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()


def _bez(p0, p1, p2, p3, u):
    a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; cc = 3 * (1 - u) * u * u; d = u ** 3
    x = a * p0[0] + b * p1[0] + cc * p2[0] + d * p3[0]
    y = a * p0[1] + b * p1[1] + cc * p2[1] + d * p3[1]
    dx = 3 * (1 - u) ** 2 * (p1[0] - p0[0]) + 6 * (1 - u) * u * (p2[0] - p1[0]) + 3 * u * u * (p3[0] - p2[0])
    dy = 3 * (1 - u) ** 2 * (p1[1] - p0[1]) + 6 * (1 - u) * u * (p2[1] - p1[1]) + 3 * u * u * (p3[1] - p2[1])
    return x, y, math.atan2(dy, dx)


def banner(k, x0, x1, y, words="MERRY CHRISTMAS TO ALL", seed=4411):
    """xmas_set.banner's string, letters and colours; each flag hangs from the string and turns with it."""
    c = k.c
    rnd = random.Random(seed)
    L = x1 - x0
    P = ((x0 - 10, y), (x0 + L * 0.3, y + 22), (x0 + L * 0.7, y + 22), (x1 + 10, y))
    samples = [_bez(*P, u / 400.0) for u in range(401)]
    chars = list(words)
    step = L / len(chars)
    flags = []
    for i, ch in enumerate(chars):
        if ch == " ":
            continue
        fx = x0 + step * (i + 0.5)
        px, py, ang = min(samples, key=lambda s: abs(s[0] - fx))
        ang += math.radians(rnd.uniform(-3, 3))
        col = (0.80, 0.12, 0.15) if i % 2 == 0 else (0.15, 0.50, 0.30)
        flags.append((px, py, ang, col, ch))
    tri = [(-step * 0.45, 0), (step * 0.45, 0), (0, step * 1.15)]
    for px, py, ang, col, ch in flags:                        # the faint shadow on the wall first
        c.save(); c.translate(px + 1.6, py + 2.2); c.rotate(ang)
        _poly(c, tri); c.set_source_rgba(*SHADE, 0.28); c.fill(); c.restore()
    c.set_source_rgb(*INK); c.set_line_width(2)
    c.move_to(*P[0]); c.curve_to(*P[1], *P[2], *P[3]); c.stroke()
    for px, py, ang, col, ch in flags:
        c.save(); c.translate(px, py); c.rotate(ang)
        kit.cut(k, tri, col, shadow=False, lw=1.6)
        kit.text(k, ch, 0, step * 0.52, step * 0.6, (1, 1, 1), bold=True)
        c.restore()
