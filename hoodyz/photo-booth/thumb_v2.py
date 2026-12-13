"""Thumbs-up, attempt v2 (Photo Booth, 12 Dec), after Tomas's thumb audit: FAIL on the shape of the canon row `thumb`
(hands_ps after canon_hands.setup): the raised digit too long, narrow and vertical, so the black silhouette can read as
a raised middle finger; a ring line round its base; a long wrist oval that reads as a second fist; it stood between
the hoodie's drawstrings.

v2, his order of fixes:
  - the raised part about 25 % shorter and wider, a taper from a wide root into the palm (a clear side root);
  - its top tilted 17 degrees away from the fingers;
  - the fist's front edge is four stacked finger rolls (the classic thumbs-up outline), one outline for fist and thumb;
  - the inner line at the thumb's root is one short thin crease, not a ring;
  - the wrist a third shorter, into a navy cuff (the sleeve);
  - the smiley comes back only after the silhouette passes.
Not canon yet: if Tomas approves it, it goes to DITreneris/uptimez as the `thumb` row's next edition; films that shipped
keep theirs (the freeze rule).

draw(c, x, y, w, skin, side): (x, y) the wrist's top, w the hand's width; side=+1 fingers to screen-left, thumb on the
right (the canon row's look on Hoody's screen-left hand), -1 mirrored. Returns the thumb's tip (for the smiley)."""
import math

INK = (.07, .08, .13); NAVY = (.11, .15, .27)
TILT = math.radians(17)

def _union(c, shapes, skin, lw):
    """Fill several shapes as one: every outline first (thick), then every fill on top: one outer contour."""
    for sh in shapes:
        sh(); c.set_source_rgb(*INK); c.set_line_width(2 * lw); c.set_line_join(1); c.stroke()
    for sh in shapes:
        sh(); c.set_source_rgb(*skin); c.fill()

def draw(c, x, y, w, skin, side=1, smiley=None, lw=None):
    lw = lw or .075 * w
    c.save(); c.translate(x, y); c.scale(-side, 1)                     # local: fingers toward +x, thumb on the -x side
    # the cuff (sleeve) and a short wrist
    c.save(); c.new_path(); c.rectangle(-.36 * w, .02 * w, .62 * w, .30 * w); c.restore()
    def wrist():
        c.new_path(); c.rectangle(-.30 * w, -.20 * w, .50 * w, .30 * w)
    def fist():
        r = .22 * w; x0, x1, y0, y1 = -.46 * w, .30 * w, -.86 * w, -.10 * w
        c.new_path(); c.move_to(x0 + r, y0); c.line_to(x1, y0); c.line_to(x1, y1); c.line_to(x0 + r, y1)
        c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.line_to(x0, y0 + r); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
    rolls = []
    for i in range(4):                                                  # the curled fingers, stacked on the front edge
        cy = -.77 * w + i * .195 * w
        rolls.append((lambda cy=cy: (c.new_path(), c.save(), c.translate(.30 * w, cy), c.scale(.20 * w, .105 * w), c.arc(0, 0, 1, 0, 2 * math.pi), c.restore())))
    # the thumb: wide root in the palm's top-back corner, tapering, its top tilted away from the fingers
    root = (-.22 * w, -.80 * w); L = .62 * w; wr, wt = .46 * w, .34 * w
    ux, uy = -math.sin(TILT), -math.cos(TILT)                            # up and back (toward -x)
    px, py = -uy, ux                                                     # perpendicular
    tip = (root[0] + ux * L, root[1] + uy * L)
    def thumb():
        c.new_path()
        c.move_to(root[0] + px * wr / 2, root[1] + py * wr / 2)
        c.line_to(tip[0] + px * wt / 2, tip[1] + py * wt / 2)
        a = math.atan2(py, px)
        c.arc_negative(tip[0], tip[1], wt / 2, a, a - math.pi)
        c.line_to(root[0] - px * wr / 2 + .10 * w, root[1] - py * wr / 2 + .14 * w)
        c.close_path()
    _union(c, [wrist, fist, thumb] + rolls, skin, lw)
    c.set_source_rgb(*INK); c.set_line_cap(1)
    for i in range(1, 4):                                                # short creases between the rolls (into the fist)
        cy = -.77 * w + (i - .5) * .195 * w
        c.move_to(.14 * w, cy); c.line_to(.40 * w, cy); c.set_line_width(lw * .9); c.stroke()
    c.move_to(root[0] + .10 * w, root[1] + .16 * w); c.line_to(root[0] + .22 * w, root[1] + .08 * w)   # one short crease at the root
    c.set_line_width(lw * .7); c.stroke()
    # the cuff: navy sleeve end under the wrist
    c.new_path(); c.rectangle(-.40 * w, .06 * w, .70 * w, .40 * w); c.set_source_rgb(*NAVY); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw * 1.4); c.stroke()
    c.restore()
    tx, ty = tip[0] + ux * .0, tip[1]
    return (x - side * tx, y + ty), wt
