"""Thumbs-up, attempt v4 (Photo Booth, 12 Dec), on v2 (v3 was a regression: narrow, a sausage thumb, a long wrist).
Tomas's v4 brief: v2's fist width and finger proportions; v3's elbow inside the frame; the raised thumb 18 % shorter and its
root 15 % thicker; a clear notch between the thumb and the curled index; the visible wrist ~45 % shorter; the cuff turned
along the forearm (the fist turns up at the wrist); the whole hand 20 % bigger in the frame; a bigger, simpler smiley.
The thumb stays on the body's outside (the canon row's rule). Not canon yet: approved, it goes to DITreneris/uptimez as the
`thumb` row's next edition (shipped films keep theirs).
draw(c, x, y, w, skin, side, d): (x, y) the wrist; w the hand's width; side=-1 fingers to screen-right, the thumb on the
left; d the forearm's direction (unit), for the cuff. Returns (thumb tip, thumb width there)."""
import math

INK = (.07, .08, .13); NAVY = (.11, .15, .27)
TILT = math.radians(17)
ROLLS = [(-.77, .20, .105), (-.575, .20, .105), (-.38, .20, .105), (-.185, .19, .10)]   # v2's rolls: cy, rx, ry

def _union(c, shapes, fill, lw):
    for sh in shapes:
        sh(); c.set_source_rgb(*INK); c.set_line_width(2 * lw); c.set_line_join(1); c.stroke()
    for sh in shapes:
        sh(); c.set_source_rgb(*fill); c.fill()

def cuff(c, x, y, w, d, arm_w, lw, fill=NAVY):
    """The sleeve's end along the forearm, ending at the wrist (x, y)."""
    a = math.atan2(d[1], d[0]); L = .55 * w; cw = arm_w * 1.08
    c.save(); c.translate(x, y); c.rotate(a)
    c.new_path(); r = cw * .22
    c.move_to(-L, -cw / 2); c.line_to(-r, -cw / 2); c.arc(-r, -cw / 2 + r, r, -math.pi / 2, 0); c.line_to(0, cw / 2 - r)
    c.arc(-r, cw / 2 - r, r, 0, math.pi / 2); c.line_to(-L, cw / 2); c.close_path()
    c.set_source_rgb(*fill); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    c.restore()

def draw(c, x, y, w, skin, side=-1, d=(0, -1), arm_w=None, lw=None):
    lw = lw or .075 * w; inner = .75 * lw
    cuff(c, x, y + .06 * w, w, d, arm_w or .62 * w, lw)
    c.save(); c.translate(x, y); c.scale(-side, 1)                     # local: fingers toward +x, the thumb on the -x side
    def wrist():                                                        # short: v2's 0.30 w -> 0.16 w
        c.new_path(); c.rectangle(-.28 * w, -.16 * w, .46 * w, .24 * w)
    def fist():
        r = .22 * w; x0, x1, y0, y1 = -.46 * w, .30 * w, -.86 * w, -.10 * w
        c.new_path(); c.move_to(x0 + r, y0); c.line_to(x1, y0); c.line_to(x1, y1); c.line_to(x0 + r, y1)
        c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.line_to(x0, y0 + r); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
    rolls = [(lambda cy=cy, rx=rx, ry=ry: (c.new_path(), c.save(), c.translate(.30 * w, cy * w), c.scale(rx * w, ry * w),
                                            c.arc(0, 0, 1, 0, 2 * math.pi), c.restore())) for cy, rx, ry in ROLLS]
    # the thumb: a pad at its root (wider than the joint above it), a waist at the joint, a rounded tip; its inner edge
    # comes down into a notch against the index roll
    L = .51 * w                                                         # v2 0.62 -> 18 % shorter
    ux, uy = -math.sin(TILT), -math.cos(TILT); px, py = -uy, ux         # up-and-back, and across (toward the fingers)
    base = (-.20 * w, -.82 * w)
    P = lambda t, s: (base[0] + ux * L * t + px * s * w, base[1] + uy * L * t + py * s * w)
    tip = P(1, 0); wt = .32 * w
    def thumb():
        c.new_path()
        c.move_to(*P(-.25, -.27))                                       # outer root, inside the fist's top-back corner
        c.curve_to(*P(.05, -.33), *P(.30, -.20), *P(.52, -.16))         # the pad bulges, then the waist at the joint
        c.curve_to(*P(.70, -.17), *P(.85, -.17), *P(1, -.16))
        a = math.atan2(py, px)
        c.arc(tip[0], tip[1], wt / 2, a + math.pi, a + 2 * math.pi)     # the rounded tip
        c.curve_to(*P(.85, .17), *P(.62, .15), *P(.45, .16))            # inner edge, down
        c.curve_to(*P(.30, .17), *P(.12, .22), *P(-.02, .30))           # into the notch at the index
        c.line_to(*P(-.30, .25)); c.close_path()
    _union(c, [wrist, fist, thumb] + rolls, skin, lw)
    c.set_source_rgb(*INK); c.set_line_cap(1); c.set_line_width(inner)
    for (cy0, *_), (cy1, *_) in zip(ROLLS, ROLLS[1:]):
        cy = (cy0 + cy1) / 2; c.move_to(.14 * w, cy * w); c.line_to(.40 * w, cy * w); c.stroke()
    c.restore()
    return (x + (-side) * tip[0], y + tip[1]), wt
