"""Thumbs-up, attempt v3 (Photo Booth, 12 Dec), on v2's construction after Tomas's v2 audit (FAIL: the thumb too long,
straight and cylindrical, reading as a separate finger fixed to the fist; four equal bumps like a comb; the root line not a
joint; an abrupt wrist into the sleeve).
v3: thumb 18 % shorter, 12 degrees off vertical, a wide root tapering to a narrower tip; a more compact, rounder fist; the
finger rolls unequal and flatter; inner lines 25 % thinner than the outline; the root line a short curve; the wrist tapering
into the sleeve. The thumb is on the body's outside (the canon row's rule, hands_ps: "the thumb toward the body's
outside"); v2 had it on the inside, against the drawstrings.
Not canon yet: approved, it goes to DITreneris/uptimez as the `thumb` row's next edition (shipped films keep theirs).
draw(c, x, y, w, skin, side): (x, y) the wrist's top, w the hand's width; side=-1: fingers to screen-right, the thumb on
the left (Hoody's screen-left hand); +1 mirrored. Returns (the thumb's tip, its width there)."""
import math

INK = (.07, .08, .13); NAVY = (.11, .15, .27)
TILT = math.radians(12)

def _union(c, shapes, skin, lw):
    for sh in shapes:
        sh(); c.set_source_rgb(*INK); c.set_line_width(2 * lw); c.set_line_join(1); c.stroke()
    for sh in shapes:
        sh(); c.set_source_rgb(*skin); c.fill()

def draw(c, x, y, w, skin, side=-1, lw=None):
    lw = lw or .075 * w; inner = .75 * lw
    c.save(); c.translate(x, y); c.scale(-side, 1)                     # local: fingers toward +x, the thumb on the -x side
    # the sleeve's end, first: the wrist comes out of it
    def sleeve():
        c.new_path(); r = .10 * w; x0, x1, y0, y1 = -.30 * w, .22 * w, .08 * w, .50 * w
        c.move_to(x0, y1); c.line_to(x0, y0 + r); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.line_to(x1 - r, y0)
        c.arc(x1 - r, y0 + r, r, 1.5 * math.pi, 2 * math.pi); c.line_to(x1, y1); c.close_path()
    def wrist():                                                        # tapers from the fist's heel into the sleeve
        c.new_path(); c.move_to(-.34 * w, -.22 * w); c.line_to(.20 * w, -.22 * w); c.curve_to(.16 * w, -.02 * w, .14 * w, .04 * w, .13 * w, .14 * w)
        c.line_to(-.22 * w, .14 * w); c.curve_to(-.24 * w, .04 * w, -.30 * w, -.06 * w, -.34 * w, -.22 * w); c.close_path()
    def fist():
        r = .28 * w; x0, x1, y0, y1 = -.42 * w, .24 * w, -.78 * w, -.14 * w
        c.new_path(); c.move_to(x0 + r, y0); c.line_to(x1, y0); c.line_to(x1, y1); c.line_to(x0 + r, y1)
        c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.line_to(x0, y0 + r); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
    ROLLS = [(-.69, .15, .100, .00), (-.52, .14, .093, .01), (-.36, .13, .086, .02), (-.225, .11, .074, .04)]   # cy, rx, ry, inset
    rolls = [(lambda cy=cy, rx=rx, ry=ry, ins=ins: (c.new_path(), c.save(), c.translate((.24 - ins) * w, cy * w), c.scale(rx * w, ry * w),
                                                     c.arc(0, 0, 1, 0, 2 * math.pi), c.restore())) for cy, rx, ry, ins in ROLLS]
    root = (-.20 * w, -.74 * w); L = .51 * w; wr, wt = .52 * w, .30 * w
    ux, uy = -math.sin(TILT), -math.cos(TILT)
    px, py = -uy, ux
    tip = (root[0] + ux * L, root[1] + uy * L)
    def thumb():                                                        # a wide root merging into the palm, tapering to the tip
        c.new_path()
        a = math.atan2(py, px)
        c.move_to(root[0] + px * wr / 2, root[1] + py * wr / 2 + .06 * w)
        c.curve_to(root[0] + px * wr / 2 + ux * L * .5, root[1] + py * wr / 2 + uy * L * .5,
                   tip[0] + px * wt / 2, tip[1] + py * wt / 2 + .08 * w, tip[0] + px * wt / 2, tip[1] + py * wt / 2)
        c.arc_negative(tip[0], tip[1], wt / 2, a, a - math.pi)
        c.curve_to(tip[0] - px * wt / 2 - ux * L * .2, tip[1] - py * wt / 2 + .16 * w,
                   root[0] - px * wr / 2 + .02 * w, root[1] - py * wr / 2 + .02 * w, root[0] - px * wr / 2 + .14 * w, root[1] - py * wr / 2 + .18 * w)
        c.close_path()
    sleeve(); c.set_source_rgb(*NAVY); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    _union(c, [wrist, fist, thumb] + rolls, skin, lw)
    c.set_source_rgb(*INK); c.set_line_cap(1); c.set_line_width(inner)
    for (cy0, *_), (cy1, *_) in zip(ROLLS, ROLLS[1:]):                 # short creases between the rolls
        cy = (cy0 + cy1) / 2; c.move_to(.06 * w, cy * w); c.line_to(.30 * w, cy * w); c.stroke()
    c.new_path(); c.arc(root[0] + .19 * w, root[1] + .02 * w, .12 * w, math.radians(150), math.radians(235)); c.stroke()   # the root: a short curve
    c.restore()
    return (x - (-side) * tip[0] * -1 if False else x + (-side) * tip[0], y + tip[1]), wt
