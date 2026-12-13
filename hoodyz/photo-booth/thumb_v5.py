"""Thumbs-up, v5 candidates (Photo Booth, 12 Dec), on v4 (Tomas's base). The audit of 12 Dec: the palm too wide, the thumb
and the index run together, four identical horizontal rolls, the wrist a rectangular notch. Two candidates, one sheet:
  a: v4's thumb; palm 8 % narrower; four fingers of different length and thickness (index longest, little finger shortest
     and thinnest); short curved creases instead of straight bars; a wrist that tapers into the cuff; one ink line where
     the thumb's root meets the index.
  b: a, plus a slimmer thumb (tip width 0.32 -> 0.28 w) with a deeper notch against the index.
draw(c, x, y, w, skin, side, d, arm_w, variant): the same contract as thumb_v4.draw. Not canon until approved."""
import math
import thumb_v4 as T4

INK, NAVY = T4.INK, T4.NAVY
TILT = T4.TILT
ROLLS = [(-.77, .225, .108, .30), (-.575, .21, .104, .30), (-.385, .185, .096, .29), (-.215, .15, .080, .27)]  # cy, rx, ry, cx

def draw(c, x, y, w, skin, side=-1, d=(0, -1), arm_w=None, lw=None, variant='a'):
    lw = lw or .075 * w; inner = .75 * lw
    T4.cuff(c, x, y + .06 * w, w, d, arm_w or .62 * w, lw)
    c.save(); c.translate(x, y); c.scale(-side, 1)
    aw = arm_w or .62 * w; dl = (-side * d[0], d[1]); n = math.hypot(*dl); dl = (dl[0] / n, dl[1] / n)
    pp = (-dl[1], dl[0]); h = aw * 1.08 * .14                          # the cuff's mouth (a little inside its rim): centre (0, .06 w), across d
    m1 = (pp[0] * h, .06 * w + pp[1] * h); m2 = (-pp[0] * h, .06 * w - pp[1] * h)
    if m1[1] < m2[1]: m1, m2 = m2, m1                                   # m1 the mouth's lower end
    def wrist():                                                        # the heel rounds from the fist down into the cuff's mouth
        c.new_path(); c.move_to(-.30 * w, -.16 * w); c.line_to(.16 * w, -.16 * w)
        mc = ((m1[0] + m2[0]) / 2, (m1[1] + m2[1]) / 2)                # A (Tomas, 12 Dec): the heel ends at the mouth's middle, no point
        c.curve_to(.17 * w, -.06 * w, mc[0] + .07 * w, mc[1] - .03 * w, *mc)
        c.line_to(*m2); c.line_to(min(m2[0], -.10 * w), -.10 * w); c.close_path()
    def fist():
        r = .22 * w; x0, x1, y0, y1 = -.40 * w, .28 * w, -.86 * w, -.12 * w      # 8 % narrower than v4
        c.new_path(); c.move_to(x0 + r, y0); c.line_to(x1, y0); c.line_to(x1, y1); c.line_to(x0 + r, y1)
        c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.line_to(x0, y0 + r); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
    rolls = [(lambda cy=cy, rx=rx, ry=ry, cx=cx: (c.new_path(), c.save(), c.translate(cx * w, cy * w), c.scale(rx * w, ry * w),
                                                  c.arc(0, 0, 1, 0, 2 * math.pi), c.restore())) for cy, rx, ry, cx in ROLLS]
    slim = variant == 'b'
    L = .51 * w
    ux, uy = -math.sin(TILT), -math.cos(TILT); px, py = -uy, ux
    base = (-.17 * w, -.82 * w)
    P = lambda t, s: (base[0] + ux * L * t + px * s * w, base[1] + uy * L * t + py * s * w)
    tip = P(1, 0); wt = (.28 if slim else .32) * w; k = .875 if slim else 1
    def thumb():
        c.new_path()
        c.move_to(*P(-.25, -.25 * k))
        c.curve_to(*P(.05, -.31 * k), *P(.30, -.19 * k), *P(.52, -.15 * k))
        c.curve_to(*P(.70, -.16 * k), *P(.85, -.16 * k), *P(1, -.14 * k))
        a = math.atan2(py, px)
        c.arc(tip[0], tip[1], wt / 2, a + math.pi, a + 2 * math.pi)
        c.curve_to(*P(.85, .15 * k), *P(.62, .13 * k), *P(.45, .14 * k))
        if slim: c.curve_to(*P(.28, .14), *P(.05, .14), *P(-.12, .24))   # deeper notch: the inner edge runs lower before the index
        else: c.curve_to(*P(.30, .16), *P(.12, .21), *P(-.02, .28))
        c.line_to(*P(-.30, .23)); c.close_path()
    T4._union(c, [wrist, fist, thumb] + rolls, skin, lw)
    c.set_source_rgb(*INK); c.set_line_cap(1); c.set_line_width(inner)
    for (cy0, _, _, cx0), (cy1, _, _, cx1) in zip(ROLLS, ROLLS[1:]):    # short curved creases, not full bars
        cy = (cy0 + cy1) / 2; cx = (cx0 + cx1) / 2
        c.move_to((cx - .13) * w, cy * w + .01 * w); c.curve_to((cx - .02) * w, cy * w - .01 * w, (cx + .08) * w, cy * w - .005 * w, (cx + .16) * w, cy * w + .015 * w); c.stroke()
    n0 = P(-.02, .28) if not slim else P(-.12, .24)                     # where the thumb's root meets the index
    c.move_to(*n0); c.curve_to(n0[0] + .03 * w, n0[1] + .04 * w, n0[0] + .08 * w, n0[1] + .05 * w, n0[0] + .13 * w, n0[1] + .05 * w); c.stroke()
    c.restore()
    return (x + (-side) * tip[0], y + tip[1]), wt
