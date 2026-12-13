"""Office Noir 5: the props v2 (outside review of props sheet v1, 30 Nov; Tomas: "tvarkom").

The review: "an SVG icon library": one flat fill and one outline per prop, no material, no owner. Here every prop is
three flat tones (base, shadow, light: no gradients, as the review itself proposes) with thinner inner lines, and its
owner's character: Don's theatrical (the trumpet, the torch, the beard, the case), Father's solid and costly (the keys),
Pam's precise (the fork), Mom's old and practical (the knitting, the yarn ball), Sofía's macabre gift (the bottle).

Colour (Tomas's rules, not the review's palette): the one red is Mom's yarn (mom_on5.RED / RED_DARK, the accent keys);
gold only on the hoops, Father's keys and the trumpet (mom_on5.GOLD5 triple). Everything else goes grey in the film's
grey pass (on5_board.grey_layer), so the other props are drawn as values, not hues. No brass on the case, the lamp or
the whistle. The old functions are not edited; a film opts in by calling these.

  every function: f(k, x, y, s=1.0, ang=0.0, state=...)
"""
import math
from kit import INK
import mom_on5 as m5

BOW4 = [1.0]                                # poison4's bow loops x this (5.2 v10 pour: smaller, it read as a propeller)
CASE_HANDLE4 = [False]                      # case v4: the D handle (set by case4)
MOUTH_GOLD = [False]                        # trumpet v3: the mouthpiece in the trumpet's gold (4.3 cold test)
LW_OUT, LW_IN = 1.8, 1.0                    # one outline for the cast and the props (the series' paper cut-out), thinner
GLASS_D, GLASS, GLASS_L = (0.16, 0.17, 0.19), (0.26, 0.28, 0.31), (0.62, 0.66, 0.70)   # inner lines inside
STEEL_D, STEEL, STEEL_L = (0.48, 0.50, 0.54), (0.72, 0.74, 0.78), (0.95, 0.96, 0.98)
LEATHER_D, LEATHER, LEATHER_L = (0.12, 0.10, 0.09), (0.22, 0.19, 0.17), (0.40, 0.36, 0.33)
PLUSH_D, PLUSH = (0.20, 0.23, 0.30), (0.30, 0.34, 0.44)
PAPER_D, PAPER = (0.78, 0.76, 0.70), (0.93, 0.92, 0.88)
CORK_D, CORK, CORK_L = (0.50, 0.42, 0.32), (0.70, 0.62, 0.50), (0.84, 0.78, 0.68)
HAIR_D, HAIR, HAIR_L = (0.80, 0.80, 0.82), (0.95, 0.95, 0.96), (1.0, 1.0, 1.0)


def _gold():
    return m5.GOLD5, m5.GOLD5_DARK, m5.GOLD5_HI


def three(c, path, base, dark, light=None, off=(1.6, 1.6), light_path=None, lw=LW_OUT):
    """A shape in three flat tones: the shadow is the shape itself, the base the shape moved toward the light (up-left)
    and clipped to it, so a crescent of shadow stays on the lower-right; then the light line and the outline."""
    c.save(); path(); c.set_source_rgb(*dark); c.fill_preserve(); c.clip()
    c.translate(-off[0], -off[1]); path(); c.set_source_rgb(*base); c.fill()
    c.restore()
    if light and light_path:
        c.save(); path(); c.clip(); light_path(); c.set_source_rgb(*light); c.set_line_width(lw * 0.9); c.set_line_cap(1)
        c.stroke(); c.restore()
    path(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


def _ell(c, x, y, rx, ry):
    c.new_path(); c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()


# ---- Mom: old, practical --------------------------------------------------------------------------------------------
def yarn_ball(k, x, y, s=1.0, ang=0.0):
    """The red ball of yarn (script 1.2; it had no function): wound strands crossing, a loose end. Two reds only (the
    accent keys keep exactly RED and RED_DARK)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    three(c, lambda: _ell(c, 0, 0, 14, 13), m5.RED, m5.RED_DARK, off=(2.4, 2.4))
    c.save(); _ell(c, 0, 0, 14, 13); c.clip()
    c.set_source_rgb(*m5.RED_DARK); c.set_line_width(LW_IN)
    for a in (-0.9, -0.3, 0.3, 0.9):                                       # the strands, wound across each other
        c.new_path(); c.save(); c.rotate(a); c.scale(1.0, 0.42); c.arc(0, 0, 11, 0, 2 * math.pi); c.restore(); c.stroke()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(2.6); c.set_line_cap(1)        # the loose end, out and away
    c.new_path(); c.move_to(10, 8); c.curve_to(20, 16, 30, 10, 38, 18); c.stroke()
    c.set_source_rgb(*m5.RED); c.set_line_width(1.4)
    c.new_path(); c.move_to(10, 8); c.curve_to(20, 16, 30, 10, 38, 18); c.stroke()
    c.set_line_cap(0)
    c.restore()


def knitting(k, x, y, s=1.0, ang=0.0, rows=5, tension=0.0):
    """The knitting: a soft swatch of V stitches (real knit), its lower edge uneven, two wooden needles through its top
    row with round knobs, the working yarn leaving its corner. tension 0..1 pulls the yarn taut (6.4)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    w, rh = 34, 6.0
    h = rows * rh
    def body():
        c.new_path(); c.move_to(-w / 2, 0); c.line_to(w / 2, 0)
        for i in range(7):                                                  # the soft, uneven cast-on edge
            xx = w / 2 - i * w / 6
            c.line_to(xx, h + (2.0 if i % 2 else -0.5))
        c.close_path()
    three(c, body, m5.RED, m5.RED_DARK, off=(1.4, 1.4))
    c.save(); body(); c.clip()
    c.set_source_rgb(*m5.RED_DARK); c.set_line_width(LW_IN); c.set_line_cap(1)
    for r in range(rows):                                                   # the V stitches, column by column
        for col in range(5):
            cx = -w / 2 + 3.4 + col * 6.8
            cy = 1 + r * rh
            c.new_path(); c.move_to(cx - 2.6, cy); c.line_to(cx, cy + rh - 1); c.line_to(cx + 2.6, cy); c.stroke()
    c.restore()
    for dx, a in ((-2, -0.62), (2, -0.50)):                                 # the needles: wood (grey here), knob ends
        c.save(); c.translate(dx, 1); c.rotate(a)
        c.set_source_rgb(*INK); c.set_line_width(4.2); c.set_line_cap(1); c.move_to(-26, 0); c.line_to(30, 0); c.stroke()
        c.set_source_rgb(*STEEL); c.set_line_width(2.4); c.move_to(-26, 0); c.line_to(30, 0); c.stroke()
        c.set_source_rgb(*STEEL_L); c.set_line_width(0.9); c.move_to(-24, -0.6); c.line_to(28, -0.6); c.stroke()
        _ell(c, 31, 0, 3.4, 3.4); c.set_source_rgb(*STEEL_D); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
        c.restore()
    c.set_line_cap(0)
    sag = 10 * (1 - tension)                                                # the working yarn from the corner
    c.set_source_rgb(*m5.RED); c.set_line_width(1.8)
    c.new_path(); c.move_to(w / 2, 1); c.curve_to(w / 2 + 12, 4 + sag, w / 2 + 22, 6 + sag, w / 2 + 34, 4 + sag * 0.4); c.stroke()
    c.restore()


# ---- Don: theatrical ------------------------------------------------------------------------------------------------
def trumpet(k, x, y, s=1.0, ang=0.0, pressed=0):
    """Antique gold, the plumbing logical: mouthpiece (silver) -> leadpipe -> three valves (silver caps; `pressed`
    valves down) -> the tuning slide loop under them -> the bell, its throat dark. (x, y): the mouthpiece."""
    G, GD, GH = _gold()
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    def tube(pts, w):
        c.set_line_cap(1); c.set_line_join(1)
        for col, ww in ((INK, w + 3.2), (GD, w), (G, w - 1.6)):
            c.set_source_rgb(*col); c.set_line_width(ww); c.new_path(); c.move_to(*pts[0])
            if len(pts) == 4:
                c.curve_to(*pts[1], *pts[2], *pts[3])
            else:
                for p in pts[1:]:
                    c.line_to(*p)
            c.stroke()
        if len(pts) == 2:                                                   # a straight run's light line along its top
            c.set_source_rgb(*GH); c.set_line_width(1.0); c.new_path()
            c.move_to(pts[0][0], pts[0][1] - w * 0.25); c.line_to(pts[1][0], pts[1][1] - w * 0.25); c.stroke()
    tube([(10, 0), (34, 0)], 4.4)                                           # the leadpipe
    tube([(34, 0), (34, 14), (66, 14), (66, 2)], 4.4)                       # the tuning slide loop, under the valves
    tube([(56, -2), (98, -2)], 4.4)                                         # out of the valves to the bell
    for i, vx in enumerate((40, 48, 56)):                                   # three valve casings, silver caps
        down = 3 if i < pressed else 0
        three(c, lambda vx=vx: (c.new_path(), c.rectangle(vx - 3.2, -13, 6.4, 15)), G, GD, GH,
              light_path=lambda vx=vx: (c.new_path(), c.move_to(vx - 1.6, -12), c.line_to(vx - 1.6, 1)), lw=1.4)
        c.set_source_rgb(*INK); c.set_line_width(1.2); c.new_path(); c.move_to(vx, -13); c.line_to(vx, -18 + down); c.stroke()
        _ell(c, vx, -19 + down, 3.0, 1.6); c.set_source_rgb(*STEEL); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.1); c.stroke()
    def bell():
        c.new_path(); c.move_to(96, -6); c.curve_to(114, -7, 124, -20, 132, -26); c.line_to(132, 22)
        c.curve_to(124, 16, 114, 3, 96, 2); c.close_path()
    three(c, bell, G, GD, GH, off=(0, 2.6), light_path=lambda: (c.new_path(), c.move_to(98, -4), c.curve_to(114, -5, 123, -16, 130, -22)))
    _ell(c, 132, -2, 5.5, 24); c.set_source_rgb(*GD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(LW_OUT); c.stroke()
    _ell(c, 133, -2, 3.0, 17); c.set_source_rgb(0.20, 0.16, 0.08); c.fill()                     # the throat, dark
    if MOUTH_GOLD[0]:                                                                          # v3 (cold test: the silver
        c.new_path(); c.move_to(2, 0); c.line_to(11, 0)                                        # mouthpiece read as a cigarette):
        c.set_source_rgb(*INK); c.set_line_width(6.0); c.set_line_cap(1); c.stroke_preserve()  # short, the trumpet's own gold,
        c.set_source_rgb(*GD); c.set_line_width(3.6); c.stroke()                               # one with the leadpipe
        _ell(c, 1.5, 0, 2.2, 4.4); c.set_source_rgb(*G); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    else:
        c.new_path(); c.move_to(0, 0); c.line_to(11, 0)                                         # the mouthpiece, silver
        c.set_source_rgb(*INK); c.set_line_width(5.6); c.set_line_cap(1); c.stroke_preserve(); c.set_source_rgb(*STEEL); c.set_line_width(3.2); c.stroke()
        _ell(c, -0.5, 0, 2.0, 4.2); c.set_source_rgb(*STEEL_L); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.1); c.stroke()
    c.set_line_cap(0)
    c.restore()


def case(k, x, y, s=1.0, state="open", coins=3):
    """The trumpet case, three-quarter view from above: black leather, the lid up behind, the plush (grey-blue: no red)
    with the trumpet-shaped hollow, two silver latches (no brass), a handle on the front; coins lying at angles, their
    rims showing. (x, y): the front bottom edge's middle. state: "open" | "shut"."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    _ell(c, 4, 3, 60, 5); c.set_source_rgba(0, 0, 0, 0.30); c.fill()                        # its shadow on the stones
    front = lambda: (c.new_path(), c.move_to(-54, 0), c.line_to(54, 0), c.line_to(58, -12), c.line_to(-50, -12), c.close_path())
    top = lambda: (c.new_path(), c.move_to(-50, -12), c.line_to(58, -12), c.line_to(48, -30), c.line_to(-40, -30), c.close_path())
    if state == "open":
        lid = lambda: (c.new_path(), c.move_to(-40, -30), c.line_to(48, -30), c.line_to(44, -62), c.line_to(-36, -62), c.close_path())
        three(c, lid, LEATHER, LEATHER_D, LEATHER_L, light_path=lambda: (c.new_path(), c.move_to(-36, -61), c.line_to(44, -61)))
        _ell(c, 4, -46, 34, 9); c.set_source_rgb(*PLUSH_D); c.fill()                          # the lid's lining
        three(c, top, LEATHER, LEATHER_D)
        c.save(); top(); c.clip()                                                              # the plush inside
        c.new_path(); c.move_to(-44, -14); c.line_to(52, -14); c.line_to(44, -28); c.line_to(-36, -28); c.close_path()
        c.set_source_rgb(*PLUSH); c.fill()
        c.set_source_rgb(*PLUSH_D)                                                             # the trumpet's hollow
        c.new_path(); c.move_to(-30, -22); c.line_to(12, -22); c.curve_to(24, -24, 32, -28, 38, -27); c.line_to(40, -15)
        c.curve_to(32, -16, 24, -19, 12, -19); c.line_to(-30, -19); c.close_path(); c.fill()
        c.restore()
        for i, (cx, cy, a) in enumerate(((-20, -17, 0.3), (-6, -21, -0.5), (6, -16, 0.9))[:coins]):   # coins, at angles
            c.save(); c.translate(cx, cy); c.rotate(a)
            _ell(c, 0.6, 0.8, 4.6, 2.4); c.set_source_rgb(*STEEL_D); c.fill()                # the rim
            _ell(c, 0, 0, 4.6, 2.2); c.set_source_rgb(*STEEL); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(0.9); c.stroke()
            c.set_source_rgb(*STEEL_L); c.set_line_width(0.8); c.new_path(); c.arc(-1, -0.5, 2.2, 3.4, 4.6); c.stroke()
            c.restore()
    else:
        lidtop = lambda: (c.new_path(), c.move_to(-50, -12), c.line_to(58, -12), c.line_to(48, -30), c.line_to(-40, -30), c.close_path())
        three(c, lidtop, LEATHER, LEATHER_D, LEATHER_L, light_path=lambda: (c.new_path(), c.move_to(-40, -29), c.line_to(48, -29)))
    three(c, front, LEATHER, LEATHER_D, LEATHER_L, light_path=lambda: (c.new_path(), c.move_to(-50, -11), c.line_to(56, -11)))
    for lx in (-30, 34):                                                                       # the latches, silver
        three(c, lambda lx=lx: (c.new_path(), c.rectangle(lx - 3.5, -10, 7, 6)), STEEL, STEEL_D, lw=1.2)
    c.set_source_rgb(*INK); c.set_line_width(3.6); c.set_line_cap(1)                           # the handle
    c.new_path(); c.move_to(-6, -4); c.curve_to(-6, 4, 12, 4, 12, -4); c.stroke()
    c.set_line_cap(0)
    c.restore()


def torch(k, x, y, s=1.0, ang=0.0, on=True, beam=0):
    """Don the cop's torch, retro: a knurled grip (rings), a slide switch, the head widening into a reflector, the lens a
    separate ellipse, bright when on. (x, y): the tail; the head along ang. beam > 0: a cone that long (a layer)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if on and beam:
        c.new_path(); c.move_to(58, -9); c.line_to(58 + beam, -9 - beam * 0.32); c.line_to(58 + beam, 9 + beam * 0.32); c.line_to(58, 9); c.close_path()
        c.set_source_rgba(1, 1, 0.92, 0.22); c.fill()
    body = lambda: (c.new_path(), c.move_to(0, -5.5), c.line_to(40, -5.5), c.line_to(50, -9.5), c.line_to(58, -9.5),
                    c.line_to(58, 9.5), c.line_to(50, 9.5), c.line_to(40, 5.5), c.line_to(0, 5.5), c.close_path())
    three(c, body, GLASS, GLASS_D, STEEL, light_path=lambda: (c.new_path(), c.move_to(2, -3.5), c.line_to(40, -3.5), c.line_to(56, -7.5)))
    c.set_source_rgb(*GLASS_D); c.set_line_width(LW_IN)                                        # the knurled grip
    for gx in range(6, 32, 4):
        c.new_path(); c.move_to(gx, -5); c.line_to(gx, 5); c.stroke()
    three(c, lambda: (c.new_path(), c.rectangle(33, -8.5, 6, 3)), STEEL, STEEL_D, lw=1.0)      # the slide switch
    _ell(c, 58, 0, 2.8, 9.5); c.set_source_rgb(*(1.0, 1.0, 0.94) if on else STEEL_D); c.fill_preserve()   # the lens
    c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    c.restore()


def beard(k, x, y, s=1.0, ang=0.0, state="loose"):
    """The Santa beard: wavy locks with a moustache on top and the elastic band. state: "on" (stretched: the band taut,
    the locks hanging straight), "loose" (held: the band slack), "limp" (dropped: the locks bunched, the band in a loop).
    (x, y): the moustache's middle."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    ln = {"on": 40, "loose": 34, "limp": 24}[state]
    spread = {"on": 1.0, "loose": 0.9, "limp": 1.25}[state]
    c.set_source_rgb(*INK); c.set_line_width(1.2)
    band = {"on": lambda: (c.move_to(-22, -3), c.line_to(-40, -10)), "loose": lambda: (c.move_to(-22, -3), c.curve_to(-34, 6, -42, 0, -46, -8)),
            "limp": lambda: (c.move_to(-20, 0), c.curve_to(-34, 14, -18, 22, -10, 10))}[state]
    c.new_path(); band(); c.set_source_rgb(0.30, 0.30, 0.32); c.set_line_width(1.6); c.stroke()      # the elastic
    def locks():
        c.new_path(); c.move_to(-20, 0)
        n = 7
        for i in range(n + 1):                                             # the wavy lower edge: one lock each
            t = i / n
            xx = (-20 + 40 * t) * spread
            yy = ln * (0.75 + 0.25 * math.sin(t * math.pi)) + (3 if i % 2 else -2)
            c.line_to(xx, yy)
        c.line_to(20, 0); c.close_path()
    three(c, locks, HAIR, HAIR_D, off=(1.6, 2.0))
    c.save(); locks(); c.clip()
    c.set_source_rgb(*HAIR_D); c.set_line_width(LW_IN)
    for i in range(6):                                                     # the strands, waved
        xx = (-15 + i * 6) * spread
        c.new_path(); c.move_to(xx, 4); c.curve_to(xx + 3, ln * 0.35, xx - 3, ln * 0.6, xx + 1, ln * 0.9); c.stroke()
    c.restore()
    for sx in (-1, 1):                                                     # the moustache: two curls over it
        three(c, lambda sx=sx: (c.new_path(), c.move_to(0, -2), c.curve_to(sx * 8, -8, sx * 18, -6, sx * 22, 2),
                                c.curve_to(sx * 14, 0, sx * 6, 4, 0, 2), c.close_path()), HAIR, HAIR_D, off=(0.8, 1.2), lw=1.4)
    c.restore()


def whistle(k, x, y, s=1.0, ang=0.0):
    """The police whistle: a chrome barrel (the chamber), a flat mouthpiece, the air slot on top, a ring for the cord.
    (x, y): the mouthpiece's end."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); c.arc(31, 7, 3.0, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()     # the ring
    three(c, lambda: (c.new_path(), c.move_to(0, -2.6), c.line_to(18, -3.4), c.line_to(18, 3.4), c.line_to(0, 2.6), c.close_path()),
          STEEL, STEEL_D, STEEL_L, light_path=lambda: (c.new_path(), c.move_to(1, -1.8), c.line_to(17, -2.6)), lw=1.4)
    three(c, lambda: (c.new_path(), c.move_to(16, -6), c.line_to(26, -6), c.curve_to(33, -6, 34, 6, 26, 6.5), c.line_to(16, 6.5),
                      c.close_path()), STEEL, STEEL_D, STEEL_L, off=(1.2, 1.2),
          light_path=lambda: (c.new_path(), c.move_to(17, -4.8), c.line_to(26, -4.8)))
    c.new_path(); c.rectangle(18, -6.6, 5, 2.4); c.set_source_rgb(0.08, 0.08, 0.09); c.fill()        # the air slot, on top
    c.restore()


# ---- Father: solid, costly ------------------------------------------------------------------------------------------
def keys(k, x, y, s=1.0, ang=0.0, swing=0.0, v4=False):
    """Father's keys: a heavy ring (thick, two golds and its glint), three keys of different cuts and one ornate key
    (a clover bow, long shank, deep bit). (x, y): the ring's top; swing tilts the bunch (radians)."""
    G, GD, GH = _gold()
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    def key(a, ln, bow, ornate=False):
        c.save(); c.translate(0, 18); c.rotate(a + swing * (1.45 if (v4 and ornate) else 1.0))
        if ornate:                                                          # the clover bow
            for dx, dy in ((-4, 0), (4, 0), (0, -4)):
                _ell(c, dx, 6 + dy, 4.2, 4.2); c.set_source_rgb(*G); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
            _ell(c, 0, 6, 1.6, 1.6); c.set_source_rgb(*GD); c.fill()
        else:
            three(c, lambda: _ell(c, 0, 6, bow, bow * 0.8), G, GD, off=(0.8, 0.8), lw=1.3)
            _ell(c, 0, 6, bow * 0.38, bow * 0.3); c.set_source_rgb(*GD); c.fill()
        three(c, lambda: (c.new_path(), c.rectangle(-1.6, 10, 3.2, ln)), G, GD, GH,
              light_path=lambda: (c.new_path(), c.move_to(-0.8, 11), c.line_to(-0.8, 10 + ln)), lw=1.2)
        if v4 and ornate:                                                   # v4: a stepped bit, three steps down the shank's end
            c.new_path(); c.move_to(1.6, 10 + ln * 0.62); c.line_to(9.5, 10 + ln * 0.62); c.line_to(9.5, 10 + ln * 0.74)
            c.line_to(7.0, 10 + ln * 0.74); c.line_to(7.0, 10 + ln * 0.86); c.line_to(4.6, 10 + ln * 0.86); c.line_to(4.6, 10 + ln)
            c.line_to(1.6, 10 + ln); c.close_path(); c.set_source_rgb(*GD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.1); c.stroke()
            c.restore(); return
        c.new_path(); c.move_to(1.6, 10 + ln * 0.55); c.line_to(6.5, 10 + ln * 0.6); c.line_to(6.5, 10 + ln * 0.78)   # the bit
        c.line_to(4, 10 + ln * 0.78); c.line_to(4, 10 + ln * 0.88); c.line_to(6.5, 10 + ln * 0.88); c.line_to(6.5, 10 + ln)
        c.line_to(1.6, 10 + ln); c.close_path(); c.set_source_rgb(*GD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.1); c.stroke()
        c.restore()
    key(-0.55, 16, 4.6); key(0.55, 14, 4.2); key(-0.18, 18, 4.0)
    c.set_source_rgb(*INK); c.set_line_width(6.2); c.new_path(); c.arc(0, 9, 10, 0, 2 * math.pi); c.stroke()   # the ring
    c.set_source_rgb(*GD); c.set_line_width(4.0); c.new_path(); c.arc(0, 9, 10, 0, 2 * math.pi); c.stroke()
    c.set_source_rgb(*G); c.set_line_width(2.4); c.new_path(); c.arc(-0.6, 8.4, 10, 0, 2 * math.pi); c.stroke()
    c.set_source_rgb(*GH); c.set_line_width(1.3); c.new_path(); c.arc(0, 9, 10, 3.6, 4.6); c.stroke()
    key(0.2 if not v4 else 0.34, 26 if not v4 else 38, 0, ornate=True)      # in front: the ornate one, longest (v4: clear of the bunch)
    c.restore()


def lamp(k, x, y, s=1.0, on=True):
    """The booth's table lamp, Art Deco: a pleated shade (vertical folds, a lighter top band), a slim dark stem, a
    stepped base (no brass: the stem dark metal). (x, y): the base's middle on the table. The light itself stays
    cabaret_on5's glow (it lights the set)."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    for i, (w, h) in enumerate(((18, 3), (13, 3), (8, 3))):                 # the stepped base
        y0 = -3 * (i + 1)
        three(c, lambda w=w, y0=y0: (c.new_path(), c.rectangle(-w / 2, y0, w, 3)), GLASS, GLASS_D, lw=1.2)
    three(c, lambda: (c.new_path(), c.rectangle(-1.5, -34, 3, 25)), GLASS, GLASS_D, STEEL,
          light_path=lambda: (c.new_path(), c.move_to(-0.6, -33), c.line_to(-0.6, -10)), lw=1.2)
    shade = lambda: (c.new_path(), c.move_to(-8, -52), c.line_to(8, -52), c.line_to(15, -34), c.line_to(-15, -34), c.close_path())
    sh = (0.98, 0.94, 0.84) if on else (0.70, 0.68, 0.64)
    three(c, shade, sh, (sh[0] * 0.82, sh[1] * 0.82, sh[2] * 0.82))
    c.save(); shade(); c.clip()
    c.set_source_rgb(sh[0] * 0.80, sh[1] * 0.80, sh[2] * 0.80); c.set_line_width(LW_IN)   # the pleats
    for i in range(-3, 4):
        c.new_path(); c.move_to(i * 2.3, -52); c.line_to(i * 4.3, -34); c.stroke()
    c.new_path(); c.rectangle(-9, -52, 18, 2.6); c.set_source_rgb(*PAPER); c.fill()       # the top band
    c.restore()
    shade(); c.set_source_rgb(*INK); c.set_line_width(LW_OUT); c.stroke()
    c.restore()


# ---- Sofía's gift: macabre ------------------------------------------------------------------------------------------
def cork(k, x, y, s=1.0, ang=0.0):
    """The cork: a short tapered cylinder with an elliptic top, pores, a side shade. Sized to the bottle's neck (8)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    side = lambda: (c.new_path(), c.move_to(-5, -4), c.line_to(5, -4), c.line_to(4.2, 6), c.line_to(-4.2, 6), c.close_path())
    three(c, side, CORK, CORK_D, off=(1.2, 0), lw=1.4)
    _ell(c, 0, 6, 4.2, 1.4); c.set_source_rgb(*CORK_D); c.fill()
    _ell(c, 0, -4, 5, 1.8); c.set_source_rgb(*CORK_L); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()
    c.set_source_rgb(*CORK_D)
    for (px, py) in ((-2, -0.5), (1.8, 1.5), (-0.6, 3.6), (2.6, -2.2)):
        _ell(c, px, py, 0.7, 0.55); c.fill()
    c.restore()


def poison(k, x, y, s=1.0, ang=0.0, cork_in=True, bow=True):
    """The poison bottle, v2: thick dark glass (a light edge and a glint), a lip ring on the neck, an old label (ivory:
    grey in the film) with a big skull and crossbones, a silk bow with two hanging tails and its fold shadows. Base at
    (x, y), up along ang (0: upright). Same size and neck as on5_board_b05.poison."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    bot = lambda: (c.new_path(), c.move_to(-13, 0), c.line_to(13, 0), c.line_to(13, -22), c.curve_to(13, -30, 5, -32, 4, -34),
                   c.line_to(4, -44), c.line_to(-4, -44), c.line_to(-4, -34), c.curve_to(-5, -32, -13, -30, -13, -22), c.close_path())
    three(c, bot, GLASS, GLASS_D, GLASS_L, off=(2.0, 0.0),
          light_path=lambda: (c.new_path(), c.move_to(-10, -3), c.line_to(-10, -24), c.curve_to(-9, -29, -4, -31, -2.6, -33)))
    three(c, lambda: (c.new_path(), c.rectangle(-5.2, -48, 10.4, 4.2)), GLASS, GLASS_D, lw=1.4)   # the lip ring
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(1.2); c.new_path(); c.move_to(9, -6); c.line_to(9, -10); c.stroke()   # glint
    lab = lambda: (c.new_path(), c.move_to(-11, -3), c.line_to(11, -3), c.line_to(11, -22), c.line_to(-11, -22), c.close_path())
    three(c, lab, PAPER, PAPER_D, off=(1.0, 1.0), lw=1.2)
    c.set_source_rgb(*PAPER_D); c.set_line_width(0.8); c.new_path(); c.move_to(-11, -21); c.curve_to(-6, -20, -2, -21.5, 2, -20.5); c.stroke()  # worn edge
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)        # the crossed bones
    c.new_path(); c.move_to(-7.5, -5); c.line_to(7.5, -11.5); c.move_to(7.5, -5); c.line_to(-7.5, -11.5); c.stroke()
    for (bx, by) in ((-7.5, -5), (7.5, -11.5), (7.5, -5), (-7.5, -11.5)):
        _ell(c, bx, by, 1.6, 1.6); c.fill()
    c.set_line_cap(0)
    _ell(c, 0, -15.8, 5.4, 5.2); c.fill()                                   # the skull, big
    c.new_path(); c.rectangle(-3.0, -12.2, 6.0, 3.0); c.fill()
    c.set_source_rgb(*PAPER)
    for ex in (-2.1, 2.1):
        _ell(c, ex, -16.4, 1.6, 1.7); c.fill()
    _ell(c, 0, -13.6, 0.7, 0.9); c.fill()
    if bow:                                                                 # the bow: two loops, a knot, two tails
        silk, silk_d = (0.92, 0.92, 0.94), (0.70, 0.70, 0.74)
        for sx in (-1, 1):
            three(c, lambda sx=sx: (c.new_path(), c.move_to(sx * 1.5, -39), c.line_to(sx * 2.5, -33), c.line_to(sx * 7.5, -24),
                                    c.line_to(sx * 4.5, -23), c.line_to(sx * 1.0, -32), c.close_path()), silk, silk_d, off=(0.6, 0.6), lw=1.1)
            three(c, lambda sx=sx: (c.new_path(), c.move_to(0, -39), c.curve_to(sx * 8, -47, sx * 13, -38, 0, -39), c.close_path()),
                  silk, silk_d, off=(0.8, 0.8), lw=1.2)
            c.set_source_rgb(*silk_d); c.set_line_width(0.8); c.new_path(); c.move_to(sx * 2, -40); c.line_to(sx * 7, -41.5); c.stroke()
        three(c, lambda: _ell(c, 0, -39, 2.2, 2.0), silk, silk_d, off=(0.5, 0.5), lw=1.1)
    if cork_in:
        cork(k, 0, -51, 1.0)
    c.restore()


def glass(k, x, y, s=1.0, state="full", tilt=0.0):
    """The drink glass: an elliptic rim, thin walls, the drink's surface an ellipse (dark), two light glints, a slim
    stem, an elliptic foot. state: "empty" | "full" | "tilted" (to drink: tilt the bowl, the drink stays level).
    (x, y): the foot's middle."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    _ell(c, 0, -1.2, 7, 2.0); c.set_source_rgb(*GLASS_L); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(2.6); c.new_path(); c.move_to(0, -2); c.line_to(0, -11); c.stroke()
    c.set_source_rgb(*GLASS_L); c.set_line_width(1.0); c.new_path(); c.move_to(0, -2); c.line_to(0, -11); c.stroke()
    c.translate(0, -11); c.rotate(tilt)
    bowl = lambda: (c.new_path(), c.move_to(-9, -17), c.curve_to(-8, -8, -4, -1, 0, 0), c.curve_to(4, -1, 8, -8, 9, -17))
    if state != "empty":                                                    # the drink, its surface level to the screen
        lvl = -10
        c.save(); bowl(); c.close_path(); c.clip()
        c.rotate(-tilt); c.new_path(); c.rectangle(-14, lvl, 28, 20); c.set_source_rgb(*GLASS_D); c.fill()
        _ell(c, 0, lvl, 7.0, 1.4); c.set_source_rgb(*GLASS); c.fill()
        c.restore()
    bowl(); c.set_source_rgba(0.85, 0.88, 0.92, 0.25); c.close_path(); c.fill()
    bowl(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    _ell(c, 0, -17, 9, 2.2); c.set_source_rgba(0.90, 0.92, 0.95, 0.35); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    c.set_source_rgb(1, 1, 1); c.set_line_width(1.1); c.set_line_cap(1)     # two glints
    c.new_path(); c.move_to(-6.5, -14); c.curve_to(-6, -9, -4, -5, -2.5, -3); c.stroke()
    c.new_path(); c.move_to(5.5, -14); c.line_to(5.8, -11.5); c.stroke()
    c.set_line_cap(0)
    c.restore()


# ---- Pam: precise ---------------------------------------------------------------------------------------------------
def fork_head(k, s=1.0):
    """Pam's fork's head, v2, in fork coordinates (pam_on5.fork: handle 0..40, tines out along +x): a curved neck
    swelling into the head, four clear tines, a bright glint. Drawn by pam_on5.fork when FORK_V2 is on."""
    c = k.c
    head = lambda: (c.new_path(), c.move_to(38, -2.6), c.curve_to(42, -3, 44, -7, 47, -7.6), c.line_to(47, 7.6),
                    c.curve_to(44, 7, 42, 3, 38, 2.6), c.close_path())
    three(c, head, STEEL, STEEL_D, STEEL_L, off=(0.6, 0.8),
          light_path=lambda: (c.new_path(), c.move_to(39, -1.6), c.curve_to(42, -2.2, 44, -5.6, 46.6, -6.2)), lw=1.4)
    for i, dy in enumerate((-6, -2, 2, 6)):
        c.set_source_rgb(*INK); c.set_line_width(2.8); c.set_line_cap(1); c.new_path(); c.move_to(46.5, dy); c.line_to(62, dy); c.stroke()
        c.set_source_rgb(*(STEEL_L if i == 0 else STEEL)); c.set_line_width(1.4); c.new_path(); c.move_to(46.5, dy); c.line_to(62, dy); c.stroke()
    c.set_line_cap(0)
    c.set_source_rgb(1, 1, 1); c.new_path(); c.move_to(41, -4.2); c.line_to(42.2, -6.6); c.line_to(43, -4.0); c.close_path(); c.fill()   # glint


SHEET = [  # (prop, owner, states the shots need, function call for the sheet)
    ("yarn ball (new)", "Mom", "at her feet 1.2; the thread off it 5.9-6.5", "yarn_ball"),
    ("knitting", "Mom", "neutral 1.2, 3.3, 5.4, 7.2; taut yarn 6.4", "knitting"),
    ("trumpet", "Don", "at the lips 4.1-4.2; valves down 4.2 (louder); lowered 4.3", "trumpet"),
    ("trumpet case + coins", "Don", "open, three coins 4.1; one more 4.3; the gift out of it 4.3", "case"),
    ("poison + bow", "Sofía's gift", "corked, bow 4.3; cork in teeth 5.2a; open 5.2b; tipped 5.2c", "poison"),
    ("cork", "the bottle", "in the bottle 4.3; in her teeth 5.2a; flying 5.2b", "cork"),
    ("glass", "the booth", "full 5.1-5.4; tipped to drink 5.5; empty 5.6", "glass"),
    ("Father's keys", "Father", "on the table 5.1; sliding 5.8; caught, held up 5.9; swinging 6.6, 7.3", "keys"),
    ("fork (head v2)", "Pam / the robot", "stuck, thrown, held (5.1, 5.3, 6.1), one size", "fork"),
    ("table lamp", "the booth", "on 5.x; pulled down over her 6.4", "lamp"),
    ("torch", "Don the cop", "on, the beam on her 6.2; hidden behind his back 6.3", "torch"),
    ("beard", "Santa Don", "on 4.1-4.3; loose (held) 6.1; limp on the torch 6.2, on her shoulder 6.5", "beard"),
    ("whistle", "Don the cop", "at his lips 6.1", "whistle"),
]


# ---- v3 (second outside review, 30 Nov; Tomas: "tvarkom"): the silhouettes that did not read at 270 px -------------
# beard ("a curtain, white teeth"), case ("a laptop"), fork ("blunt, short"), whistle ("a USB plug"), glass ("generic"),
# cork ("a tiny cup"). v2 stays as it was; the sheet v3 shows v2 | v3.

def _blobs(c, circles, base, dark, lw=LW_OUT, off=(1.2, 1.4)):
    """A soft, curly shape as a union of circles: the ink ring of all first, then the shadow tone, then the base moved
    toward the light: one outline round the union, crescents of shadow inside it."""
    for (x, y, r) in circles:
        c.new_path(); c.arc(x, y, r + lw, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    for (x, y, r) in circles:
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*dark); c.fill()
    for (x, y, r) in circles:
        c.new_path(); c.arc(x - off[0], y - off[1], max(0.5, r - 1.0), 0, 2 * math.pi); c.set_source_rgb(*base); c.fill()


def beard3(k, x, y, s=1.0, ang=0.0, state="on"):
    """The fake Santa beard v3: a big U of curls, uneven (a curl longer on one side), a moustache of two curls with the
    mouth's gap between them, the elastic up from both top corners. state: "on" (the band taut, up out of frame),
    "loose" (held: the band slack in a loop), "limp" (dropped: squashed, tilted, the band in a heap).
    (x, y): the mouth's gap."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang + (0.35 if state == "limp" else 0.0))
    c.scale(s, s * (0.72 if state == "limp" else 1.0))
    band = (0.30, 0.30, 0.32)
    c.set_source_rgb(*band); c.set_line_width(1.8); c.set_line_cap(1)
    for sx in (-1, 1):                                                    # the elastic, from the top corners
        c.new_path(); c.move_to(sx * 20, -6)
        if state == "on":
            c.line_to(sx * 26, -40)
        elif state == "loose":
            c.curve_to(sx * 34, -18, sx * 10, -30, sx * 2, -24)
        else:
            c.curve_to(sx * 30, 2, sx * 18, 12, sx * 8, 8)
        c.stroke()
    c.set_line_cap(0)
    curls = []
    for i in range(9):                                                    # the U: curls round the chin, one side longer
        t = i / 8.0
        a = math.pi * (1.05 - 1.1 * t)
        rr = 22 + (6 if 0.35 < t < 0.6 else 0)
        cx, cy = math.cos(a) * 20, 6 + math.sin(a) * rr + (5 if t > 0.75 else 0)
        curls.append((cx, cy, 7.2 + (1.6 if i % 3 == 0 else 0)))
    for (cx, cy) in ((-10, 10), (10, 12), (0, 20), (-4, 30), (6, 26)):    # the middle filled in
        curls.append((cx, cy, 8.0))
    curls += [(-18, -2, 6.5), (18, -2, 6.5)]                              # the cheeks
    _blobs(c, curls, HAIR, HAIR_D)
    c.set_source_rgb(*HAIR_D); c.set_line_width(LW_IN)                    # the curls' swirls
    for (cx, cy, r) in curls[::2]:
        c.new_path(); c.arc(cx + 0.5, cy + 0.5, r * 0.45, 0.4, 3.6); c.stroke()
    _ell(c, 0, 1, 6.5, 2.6); c.set_source_rgb(0.10, 0.10, 0.11); c.fill()   # the mouth's gap
    _blobs(c, [(-9, -3, 5.0), (-4, -4, 4.4), (4, -4, 4.4), (9, -3, 5.0), (-14, -1, 3.4), (14, -1, 3.4)], HAIR, HAIR_D, off=(0.8, 1.0))
    c.restore()


def _case_shape(c, sc=1.0):
    """The trumpet case's own outline (seen from above): narrow at the mouthpiece end, swelling round the valves, wide
    and round at the bell. That shape is the read: a box of that outline is a trumpet case."""
    c.new_path()
    c.move_to(-56, -6 * sc); c.curve_to(-40, -8 * sc, -20, -15 * sc, 0, -14 * sc); c.curve_to(18, -13 * sc, 30, -18 * sc, 42, -24 * sc)
    c.curve_to(60, -30 * sc, 64, 30 * sc, 42, 24 * sc); c.curve_to(30, 18 * sc, 18, 13 * sc, 0, 14 * sc)
    c.curve_to(-20, 15 * sc, -40, 8 * sc, -56, 6 * sc); c.curve_to(-60, 5 * sc, -60, -5 * sc, -56, -6 * sc); c.close_path()


def case3(k, x, y, s=1.0, state="open", coins=3):
    """The trumpet case v3: shaped like the trumpet (narrow end, swell, round bell end), black leather with a stitched
    seam (dashes) and worn, lighter corners; seen from above at a tilt. Open: the lid hinged up behind, the same outline
    foreshortened, its lining; the plush (grey-blue) with the trumpet's hollow, coins at angles. A carrying handle on the
    near side, two silver latches. (x, y): its middle on the stones."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    _ell(c, 3, 10, 64, 8); c.set_source_rgba(0, 0, 0, 0.30); c.fill()
    if state == "open":                                                   # the lid, up behind, foreshortened
        c.save(); c.translate(0, -18); c.scale(1.0, 0.55)
        three(c, lambda: _case_shape(c), LEATHER, LEATHER_D, LEATHER_L)
        c.save(); _case_shape(c, 0.78); c.set_source_rgb(*PLUSH_D); c.fill(); c.restore()
        c.restore()
    c.save(); c.translate(0, 6); c.scale(1.0, 0.62)                       # the side wall (depth)
    three(c, lambda: _case_shape(c), LEATHER, LEATHER_D)
    c.restore()
    c.save(); c.scale(1.0, 0.62)
    three(c, lambda: _case_shape(c), LEATHER, LEATHER_D, LEATHER_L,
          light_path=lambda: (c.new_path(), c.move_to(-50, -6), c.curve_to(-30, -10, -10, -14, 0, -13)))
    if state == "open":
        _case_shape(c, 0.80); c.set_source_rgb(*PLUSH); c.fill()          # the plush
        c.set_source_rgb(*PLUSH_D)                                        # the trumpet's hollow
        c.new_path(); c.move_to(-46, -2); c.line_to(10, -3); c.curve_to(24, -4, 34, -12, 44, -14); c.line_to(46, 12)
        c.curve_to(34, 10, 24, 4, 10, 3); c.line_to(-46, 2); c.close_path(); c.fill()
        for (cx, cy, a) in ((-24, 6, 0.3), (-10, -6, -0.5), (4, 7, 0.9))[:coins]:
            c.save(); c.translate(cx, cy); c.rotate(a); c.scale(1.0, 1.4)
            _ell(c, 0.6, 0.8, 4.6, 2.4); c.set_source_rgb(*STEEL_D); c.fill()
            _ell(c, 0, 0, 4.6, 2.2); c.set_source_rgb(*STEEL); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(0.9); c.stroke()
            c.restore()
    else:
        c.set_source_rgb(*LEATHER_L); c.set_line_width(0.9); c.set_dash([2.2, 2.0])   # the stitched seam
        _case_shape(c, 0.86); c.stroke(); c.set_dash([])
    c.restore()
    for lx in (-30, 24):                                                  # latches on the near wall
        three(c, lambda lx=lx: (c.new_path(), c.rectangle(lx - 3.5, 6.5, 7, 5)), STEEL, STEEL_D, lw=1.2)
    if CASE_HANDLE4[0]:                                                   # v4: a D handle with air under it (the shut
        hp = lambda: (c.new_path(), c.move_to(-16, 13), c.curve_to(-18, 31, 14, 31, 12, 13))   # silhouette read "baguette")
        c.set_line_cap(1)
        c.set_source_rgb(*INK); c.set_line_width(5.4); hp(); c.stroke()
        c.set_source_rgb(*LEATHER_L); c.set_line_width(2.2); hp(); c.stroke()
        for hx in (-16, 12):
            three(c, lambda hx=hx: (c.new_path(), c.rectangle(hx - 3, 10.5, 6, 4.5)), STEEL, STEEL_D, lw=1.1)
        c.set_line_cap(0); c.restore(); return
    c.set_source_rgb(*INK); c.set_line_width(4.0); c.set_line_cap(1)      # the carrying handle
    c.new_path(); c.move_to(-12, 12); c.curve_to(-12, 20, 8, 20, 8, 12); c.stroke()
    c.set_source_rgb(*LEATHER_L); c.set_line_width(1.6); c.new_path(); c.move_to(-12, 12); c.curve_to(-12, 20, 8, 20, 8, 12); c.stroke()
    c.set_line_cap(0)
    c.restore()


def fork_head3(k, s=1.0):
    """The fork's head v3, in fork coordinates (handle 0..40): a narrow neck, the head flaring, four LONG tines (to 76)
    tapering to points, a bright edge along the top. Threatening, still a table fork."""
    c = k.c
    head = lambda: (c.new_path(), c.move_to(38, -2.0), c.curve_to(44, -2.2, 46, -7.5, 52, -8.0), c.line_to(52, 8.0),
                    c.curve_to(46, 7.5, 44, 2.2, 38, 2.0), c.close_path())
    three(c, head, STEEL, STEEL_D, STEEL_L, off=(0.5, 0.8),
          light_path=lambda: (c.new_path(), c.move_to(39, -1.2), c.curve_to(44, -1.6, 46, -6.2, 51.6, -6.8)), lw=1.4)
    for i, dy in enumerate((-6.4, -2.1, 2.1, 6.4)):                      # the tines: tapered to points
        tine = lambda dy=dy: (c.new_path(), c.move_to(51.5, dy - 1.5), c.line_to(70, dy - 0.8), c.line_to(76, dy),
                              c.line_to(70, dy + 0.8), c.line_to(51.5, dy + 1.5), c.close_path())
        tine(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke_preserve()
        c.set_source_rgb(*(STEEL_L if i == 0 else STEEL)); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(0.9)                      # the bright edge on the top tine and neck
    c.new_path(); c.move_to(53, -7.2); c.line_to(72, -6.8); c.stroke()


def whistle3(k, x, y, s=1.0, ang=0.0):
    """The police whistle v3 (the classic shape, exaggerated): a big round chamber, the flattened mouthpiece tube out of
    its top-left, the air window cut in the tube's top where it meets the chamber, a ring for the cord hanging off the
    chamber's far side. (x, y): the mouthpiece's end."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); c.arc(42, 10, 3.6, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(1.8); c.stroke()   # ring
    c.set_source_rgb(0.30, 0.30, 0.32); c.set_line_width(1.4); c.new_path(); c.move_to(44, 13); c.curve_to(48, 24, 40, 30, 46, 38); c.stroke()  # cord
    three(c, lambda: _ell(c, 30, 4, 12.5, 12.5), STEEL, STEEL_D, STEEL_L, off=(1.8, 1.8),
          light_path=lambda: (c.new_path(), c.arc(28, 2, 8, 3.5, 4.9)))
    tube = lambda: (c.new_path(), c.move_to(0, -6.5), c.line_to(24, -7.5), c.line_to(26, 0), c.line_to(0, -1.0), c.close_path())
    three(c, tube, STEEL, STEEL_D, STEEL_L, light_path=lambda: (c.new_path(), c.move_to(1, -5.6), c.line_to(23, -6.6)), lw=1.6)
    c.new_path(); c.move_to(16, -7.2); c.line_to(23, -7.6); c.line_to(22, -3.0); c.line_to(17, -2.8); c.close_path()   # the window
    c.set_source_rgb(0.06, 0.06, 0.07); c.fill()
    c.restore()


def glass3(k, x, y, s=1.0, state="full", tilt=0.0):
    """The glass v3: a tall tulip bowl, a thin stem, a round foot; ONE bold glint band down the bowl; the drink's
    surface a clear dark ellipse with a light edge. state "empty" | "full" | "tilted". (x, y): the foot."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    _ell(c, 0, -1.2, 7.5, 2.0); c.set_source_rgb(*GLASS_L); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(2.2); c.new_path(); c.move_to(0, -2); c.line_to(0, -16); c.stroke()
    c.set_source_rgb(*GLASS_L); c.set_line_width(0.8); c.new_path(); c.move_to(0, -2); c.line_to(0, -16); c.stroke()
    c.translate(0, -16); c.rotate(tilt)
    bowl = lambda: (c.new_path(), c.move_to(-8, -26), c.curve_to(-10, -14, -6, -2, 0, 0), c.curve_to(6, -2, 10, -14, 8, -26))
    if state != "empty":
        c.save(); bowl(); c.close_path(); c.clip(); c.rotate(-tilt)
        c.new_path(); c.rectangle(-16, -16, 32, 24); c.set_source_rgb(*GLASS_D); c.fill()
        _ell(c, 0, -16, 8.6, 1.6); c.set_source_rgb(*GLASS); c.fill()
        c.set_source_rgb(*GLASS_L); c.set_line_width(0.8); c.new_path(); c.save(); c.translate(0, -16); c.scale(8.6, 1.6)
        c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); c.stroke()
        c.restore()
    bowl(); c.close_path(); c.set_source_rgba(0.85, 0.88, 0.92, 0.22); c.fill()
    bowl(); c.set_source_rgb(*INK); c.set_line_width(1.5); c.stroke()
    _ell(c, 0, -26, 8, 1.8); c.set_source_rgba(0.90, 0.92, 0.95, 0.30); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    c.set_source_rgb(1, 1, 1); c.set_line_width(2.2); c.set_line_cap(1)  # the one glint band
    c.new_path(); c.move_to(-5.2, -22); c.curve_to(-6.4, -14, -4.6, -7, -2.6, -3.5); c.stroke()
    c.set_line_cap(0)
    c.restore()


def cork3(k, x, y, s=1.0, ang=0.0):
    """The cork v3: a cylinder a little taller than wide, tapered; its top the SAME cork tone as its side (a light top
    read as a cup's opening), pores on the side and the top; a dark ring where it sat in the neck."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    side = lambda: (c.new_path(), c.move_to(-5, -6), c.line_to(5, -6), c.line_to(4.0, 7), c.line_to(-4.0, 7), c.close_path())
    three(c, side, CORK, CORK_D, off=(1.2, 0), lw=1.4)
    c.new_path(); c.rectangle(-4.2, 4.2, 8.4, 1.6); c.set_source_rgb(*CORK_D); c.fill()     # the neck's ring mark
    _ell(c, 0, -6, 5, 1.6); c.set_source_rgb(*CORK); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()
    c.set_source_rgb(*CORK_D)
    for (px, py) in ((-2.2, -2), (1.6, 0.5), (-0.4, 3), (2.4, -3.5), (-2.6, 1.8), (-1, -6.2), (2, -5.8)):
        _ell(c, px, py, 0.75, 0.6); c.fill()
    c.restore()


def bench(k, x, y, s=1.0):
    """The square's bench (4.3: the granny sits on it, watching): three dark slats, a back of two, cast-iron ends.
    (x, y): the seat's front middle on the ground line under it."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):                                                    # the iron ends
        c.new_path(); c.move_to(sx * 52, 0); c.curve_to(sx * 50, -10, sx * 56, -18, sx * 50, -26); c.line_to(sx * 50, -52)
        c.set_source_rgb(*INK); c.set_line_width(4.6); c.stroke()
        c.new_path(); c.move_to(sx * 52, 0); c.curve_to(sx * 50, -10, sx * 56, -18, sx * 50, -26); c.line_to(sx * 50, -52)
        c.set_source_rgb(*GLASS); c.set_line_width(2.4); c.stroke()
    for i, yy in enumerate((-30, -26.5, -23)):                            # the seat
        three(c, lambda yy=yy: (c.new_path(), c.rectangle(-58, yy, 116, 3.2)), LEATHER_L, LEATHER, lw=1.0)
    for yy in (-50, -42):                                                 # the back
        three(c, lambda yy=yy: (c.new_path(), c.rectangle(-56, yy, 112, 4.0)), LEATHER_L, LEATHER, lw=1.0)
    c.restore()


# ---- v4 (two outside reviews of the review pack, 30 Nov; Tomas: "tvarkom") -------------------------------------------
# What correlated: hands cover the part that must read; dark on dark; physics (a glass that bends). The old functions
# are untouched (keys/case3 behind a keyword/flag, off by default).
def glass4(k, x, y, s=1.0, state="full", tilt=0.0, grip=(0.0, -9.0)):
    """The glass v4: ONE rigid cut-out (foot, stem, bowl, glint) turned about the grip on the stem; the drink's surface
    stays level on its own layer. v3 turned the bowl alone and the glass bent. (x, y): the foot when upright."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.translate(*grip); c.rotate(tilt); c.translate(-grip[0], -grip[1])
    _ell(c, 0, -1.2, 7.5, 2.0); c.set_source_rgb(*GLASS_L); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(2.2); c.new_path(); c.move_to(0, -2); c.line_to(0, -16); c.stroke()
    c.set_source_rgb(*GLASS_L); c.set_line_width(0.8); c.new_path(); c.move_to(0, -2); c.line_to(0, -16); c.stroke()
    c.translate(0, -16)
    bowl = lambda: (c.new_path(), c.move_to(-8, -26), c.curve_to(-10, -14, -6, -2, 0, 0), c.curve_to(6, -2, 10, -14, 8, -26))
    if state != "empty":
        lvl = -16 if state == "full" else -12                             # the drink: level in the world, clipped to the bowl
        c.save(); bowl(); c.close_path(); c.clip()
        c.translate(0, lvl * 0.55); c.rotate(-tilt)
        c.new_path(); c.rectangle(-40, lvl * 0.45, 80, 60); c.set_source_rgb(*GLASS_D); c.fill()
        c.set_source_rgb(*GLASS_L); c.set_line_width(1.0); c.new_path(); c.move_to(-40, lvl * 0.45); c.line_to(40, lvl * 0.45); c.stroke()
        c.restore()
    bowl(); c.close_path(); c.set_source_rgba(0.85, 0.88, 0.92, 0.22); c.fill()
    bowl(); c.set_source_rgb(*INK); c.set_line_width(1.5); c.stroke()
    _ell(c, 0, -26, 8, 1.8); c.set_source_rgba(0.90, 0.92, 0.95, 0.30); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    c.set_source_rgb(1, 1, 1); c.set_line_width(2.2); c.set_line_cap(1)
    c.new_path(); c.move_to(-5.2, -22); c.curve_to(-6.4, -14, -4.6, -7, -2.6, -3.5); c.stroke()
    c.set_line_cap(0)
    c.restore()


def cork4(k, x, y, s=1.0, ang=0.0):
    """The cork v4: shorter, a domed top with no rim ellipse (the rim made it a cup), wider at the top than where it
    sat in the neck, pores, the neck's dark ring."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    side = lambda: (c.new_path(), c.move_to(-5.2, -2), c.curve_to(-5.2, -7.5, 5.2, -7.5, 5.2, -2), c.line_to(3.8, 5), c.line_to(-3.8, 5),
                    c.close_path())
    three(c, side, CORK, CORK_D, off=(1.2, 0.4), lw=1.4)
    c.new_path(); c.rectangle(-4.0, 2.4, 8.0, 1.4); c.set_source_rgb(*CORK_D); c.fill()
    c.set_source_rgb(*CORK_D)
    for (px, py) in ((-2.2, -2.6), (1.6, -0.6), (-0.4, 1.2), (2.6, -3.6), (-0.8, -4.8)):
        _ell(c, px, py, 0.75, 0.6); c.fill()
    c.restore()


def poison4(k, x, y, s=1.0, ang=0.0, cork_in=True, bow=True):
    """The poison bottle v4: v2's bottle and label; a bold light band down one side and round the shoulder (dark glass
    on a dark dress merged); the bow's loops out past the shoulders, one bigger, pale; cork4. Same base, size, neck."""
    c = k.c
    poison(k, x, y, s, ang, False, False)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_line_cap(1)
    c.set_source_rgb(*GLASS_L); c.set_line_width(2.6)                      # the light band: side and shoulder
    c.new_path(); c.move_to(-10.6, -23.5); c.curve_to(-10, -28.5, -5, -30.5, -3, -33); c.stroke()
    c.new_path(); c.move_to(11.2, -24); c.line_to(11.2, -27); c.stroke()
    c.set_source_rgb(0.86, 0.89, 0.92); c.set_line_width(1.5)
    c.new_path(); c.move_to(-2.2, -35.5); c.line_to(-2.2, -42.5); c.stroke()
    c.set_line_cap(0); c.set_source_rgb(*GLASS_L); c.set_line_width(1.7)   # the lit edge, the whole side beside the label
    c.new_path(); c.move_to(-11.9, -0.9); c.line_to(-11.9, -23); c.stroke()
    c.set_line_cap(0)
    if bow:
        silk, silk_d = (0.95, 0.95, 0.96), (0.72, 0.72, 0.76)
        for sx, big in ((-1, 0.72 * BOW4[0]), (1, 0.95 * BOW4[0])):                          # cold test 30 Nov: at 1.0/1.35 the bow read as a bow tie, a propeller
            three(c, lambda sx=sx: (c.new_path(), c.move_to(sx * 1.5, -39), c.line_to(sx * 3.0, -32), c.line_to(sx * 9.5, -22.5),
                                    c.line_to(sx * 5.5, -22), c.line_to(sx * 0.8, -32), c.close_path()), silk, silk_d, off=(0.6, 0.6), lw=1.1)
            lp = lambda sx=sx, b=big: (c.new_path(), c.move_to(0, -39), c.curve_to(sx * 9 * b, -52 * (0.9 + 0.1 * b), sx * 19 * b, -40, sx * 14 * b, -35),
                                       c.curve_to(sx * 9 * b, -33, sx * 4, -37, 0, -39), c.close_path())
            three(c, lp, silk, silk_d, off=(0.9, 0.9), lw=1.3)
            c.set_source_rgb(*silk_d); c.set_line_width(0.9); c.new_path(); c.move_to(sx * 2.5, -40); c.line_to(sx * 10 * big, -41.5); c.stroke()
        three(c, lambda: _ell(c, 0, -39, 2.6, 2.3), silk, silk_d, off=(0.5, 0.5), lw=1.1)
    if cork_in:
        cork4(k, 0, -50, 1.0)
    c.restore()


def yarn_ball4(k, x, y, s=1.0, ang=0.0):
    """The yarn ball v4: three bands of parallel curved wraps (the symmetric crossed loops read as a badge), a lumpy
    outline, the tail unwinding tangentially from the outer wrap. Two reds only."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    ball = lambda: (c.new_path(), c.move_to(-14, 1), c.curve_to(-15, -9, -6, -14.5, 2, -13.5), c.curve_to(10, -13, 15.5, -6, 14.5, 2),
                    c.curve_to(14, 10, 6, 14, -2, 13), c.curve_to(-9, 12.5, -13.5, 8, -14, 1), c.close_path())
    c.set_line_cap(1)                                                      # the tail first: it leaves from behind the wrap
    tail = lambda: (c.new_path(), c.move_to(4, 12.5), c.curve_to(14, 15, 22, 13, 28, 16), c.curve_to(33, 18.5, 36, 17, 40, 19))
    c.set_source_rgb(*INK); c.set_line_width(3.0); tail(); c.stroke()
    c.set_source_rgb(*m5.RED); c.set_line_width(1.6); tail(); c.stroke()
    c.set_line_cap(0)
    three(c, ball, m5.RED, m5.RED_DARK, off=(2.4, 2.4))
    c.save(); ball(); c.clip(); c.set_source_rgb(*m5.RED_DARK); c.set_line_width(LW_IN)
    for i in range(5):                                                     # band 1: wraps sweeping up to the right
        c.new_path(); c.move_to(-16, -6 + i * 3.2); c.curve_to(-6, -12 + i * 3.2, 2, -15 + i * 3.4, 8, -16 + i * 3.6); c.stroke()
    for i in range(4):                                                     # band 2: across the lower right
        c.new_path(); c.move_to(-2 + i * 3.2, 15); c.curve_to(4 + i * 3.0, 8, 10 + i * 2.4, 2, 17, -3 + i * 2.6); c.stroke()
    for i in range(3):                                                     # band 3: the outer wrap the tail comes off
        c.new_path(); c.move_to(-15, 5 + i * 2.6); c.curve_to(-8, 10 + i * 2.2, -2, 12 + i * 1.6, 6, 12 + i * 1.4); c.stroke()
    c.restore()
    ball(); c.set_source_rgb(*INK); c.set_line_width(LW_OUT); c.stroke()
    c.restore()


def case4(k, x, y, s=1.0, state="open", coins=3):
    """The trumpet case v4: case3 with a D handle that has air under it."""
    CASE_HANDLE4[0] = True
    try:
        case3(k, x, y, s, state, coins)
    finally:
        CASE_HANDLE4[0] = False


def beard4(k, x, y, s=1.0, ang=0.0, state="on"):
    """The beard v4: "on" and "loose" as v3. "limp" redrawn (off the face it read as beads): draped over something,
    the top edge folded over (a flat roll of curls), one side bunched up short, the other hanging long, the elastic in
    a slack loop off the long side. (x, y): the fold's middle (what it lies on)."""
    if state != "limp":
        return beard3(k, x, y, s, ang, state)
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgb(0.30, 0.30, 0.32); c.set_line_width(1.8); c.set_line_cap(1)
    c.new_path(); c.move_to(18, 2); c.curve_to(34, 6, 36, 24, 26, 30); c.curve_to(20, 33, 22, 22, 28, 20); c.stroke()
    c.new_path(); c.move_to(-20, 0); c.curve_to(-28, 4, -26, 12, -22, 14); c.stroke()
    c.set_line_cap(0)
    hang = [(-17, 8, 6.2), (-12, 13, 6.0), (-18, 15, 5.0),                # the bunched side: short, crowded
            (-4, 12, 7.6), (4, 18, 8.0), (10, 28, 8.2), (14, 38, 7.4), (17, 47, 6.2), (19, 55, 4.6),   # the long side sags
            (2, 30, 7.0), (7, 42, 6.0), (16, 14, 7.4), (20, 26, 6.6), (-6, 22, 6.0)]
    _blobs(c, hang, HAIR, HAIR_D)
    c.set_source_rgb(*HAIR_D); c.set_line_width(LW_IN)
    for (cx, cy, r) in hang[::2]:
        c.new_path(); c.arc(cx + 0.5, cy + 0.5, r * 0.45, 0.4, 3.6); c.stroke()
    fold = [(-20, 1, 5.2), (-12, -1, 5.8), (-3, -2, 6.2), (6, -1.5, 6.2), (15, 0, 5.8), (22, 3, 4.8)]   # the folded-over edge
    c.save(); c.scale(1.0, 0.78)
    _blobs(c, fold, HAIR, HAIR_D, off=(0.8, 1.6))
    c.restore()
    c.set_source_rgb(*HAIR_D); c.set_line_width(1.2); c.new_path(); c.move_to(-22, 5.5); c.curve_to(-8, 4.5, 8, 4.5, 23, 7.5); c.stroke()
    c.restore()


def lamp_pool(k, x, y, s=1.0, on=True, w=46):
    """The lamp's light on the tabletop (v4): a pale pool under the lamp when on, nothing when off: the on/off change
    that survives a wide shot. (x, y): the lamp's foot on the table."""
    if not on:
        return
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    _ell(c, 0, 2, w, w * 0.2); c.set_source_rgba(1, 1, 0.96, 0.16); c.fill()
    _ell(c, 0, 2, w * 0.6, w * 0.12); c.set_source_rgba(1, 1, 0.96, 0.22); c.fill()
    c.restore()
