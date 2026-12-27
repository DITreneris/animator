"""E03 The Terrace: the EVENING state of the locked roof terrace (series/terrace-set.md) and the dinner's props.

Opt-in: tr_set.scene() is called as it is, with its palette swapped only inside the call; the day state and E17's T0 stay
byte-identical. Nothing on the locked set moves. The state adds: a dusk sky, a night tint under the horizon, lit windows,
the set's own string of bulbs lit, one more string nearer the camera, small bulbs along the rail, a cloth on the round
table (9.0, 3.4 building metres).
World units are the set's own (960x540); props are drawn in world units at the size they have beside a rig of scale .50."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.normpath(os.path.join(HERE, "..", "..", "..", "src"))
sys.path.insert(0, SRC)
import cairo
import tr_set as T

INK = (0.16, 0.11, 0.09)
WINE, WINE_D = (0.44, 0.05, 0.21), (0.31, 0.02, 0.15)          # v2: toward purple; the red of v1 read as blood
WET, WET_L = (0.62, 0.19, 0.37), (0.90, 0.76, 0.84)                # wine soaked into white cloth, and its pale edge
EVE = dict(sky_hi=(0.13, 0.15, 0.34), sky_lo=(0.80, 0.46, 0.44), rail=(0.98, 0.94, 0.88), deck=(0.80, 0.60, 0.50),
           deck_b=(0.70, 0.52, 0.44), plant=(0.24, 0.36, 0.34), pot=(0.46, 0.28, 0.28), box=(0.34, 0.33, 0.45),
           table=(0.70, 0.72, 0.80))
BULB, GLOW = (1.0, 0.90, 0.62), (1.0, 0.74, 0.36)
TB = dict(x=389.0, y=402.0, rx=112.0, ry=27.0)            # the dinner's round top: the locked far table's place, its cloth to the deck
CLOTH, CLOTH_D, CLOTH_L = (0.33, 0.44, 0.53), (0.24, 0.33, 0.42), (0.42, 0.54, 0.62)


def ink(c, w):
    c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_join(1); c.set_line_cap(1); c.stroke()


def bulb(c, x, y, r, glow=6.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r * glow)
    g.add_color_stop_rgba(0, *GLOW, 0.55); g.add_color_stop_rgba(1, *GLOW, 0)
    c.set_source(g); c.arc(x, y, r * glow, 0, 7); c.fill()
    c.arc(x, y, r, 0, 7); c.set_source_rgb(*BULB); c.fill_preserve(); ink(c, r * .28)


def string(c, x0, y0, x1, y1, sag, n, r):
    P = lambda t: (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t))
    c.new_path(); c.move_to(*P(0))
    for i in range(1, 41):
        c.line_to(*P(i / 40))
    ink(c, r * .42)
    for i in range(n):
        x, y = P((i + .5) / n); bulb(c, x, y + r * 1.1, r)


def evening(c, near=True):
    """the terrace behind the cast, evening."""
    keep, lk = dict(T.PAL), T.LIGHTS[0]
    T.PAL.update(EVE); T.LIGHTS[0] = True
    c.push_group()
    try:
        T.scene(c)
    finally:
        T.PAL.clear(); T.PAL.update(keep); T.LIGHTS[0] = lk
    hz = T.F - 130
    c.save(); c.rectangle(-400, -300, 1800, 574); c.rectangle(-170, 186, 250, 300); c.set_fill_rule(1); c.clip()   # the sky, but for the lift's box
    g = cairo.LinearGradient(0, 150, 0, 276)
    for a, b in ((0, (.10, .13, .33)), (.45, (.26, .22, .46)), (.80, (.60, .36, .50)), (1, (.90, .54, .47))):
        g.add_color_stop_rgb(a, *b)
    c.set_source(g); c.paint(); c.restore()
    c.set_operator(cairo.OPERATOR_MULTIPLY)               # the night tint: the city, the rail, the deck
    c.rectangle(-400, hz + 4, 1800, 900); c.set_source_rgb(0.62, 0.55, 0.78); c.fill()
    c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint()
    for x, w, top in ((-90, 120, 18), (40, 86, 44), (138, 64, 26), (214, 104, 56), (330, 72, 34), (414, 118, 22), (544, 68, 50),
                      (624, 96, 30), (732, 78, 60), (822, 110, 38), (944, 90, 24)):       # the set's own windows, lit
        for i in range(2):
            for j in range(2):
                if (x + 3 * i + 5 * j) % 4 != 1:
                    c.rectangle(x + 12 + i * (w - 36), hz + top + 16 + j * 20, 10, 8); c.set_source_rgba(1.0, 0.83, 0.47, 0.9); c.fill()
    bx, by = T.MARKS["box"]
    for k in range(1, 9):                                   # the set's own bulbs, lit (tr_set's curve)
        t = k / 9.0
        x = (1 - t) ** 2 * (bx - 10) + 2 * (1 - t) * t * 550 + t * t * 1000
        y = (1 - t) ** 2 * (by - 250) + 2 * (1 - t) * t * (T.F - 190) + t * t * (T.F - 230)
        bulb(c, x, y + 6, 4.0)
    for k in range(-4, 15):                                 # small bulbs along the rail, slack from post to post
        x0 = T.X0 + (T.X1 - T.X0) * k / 10.0; x1 = x0 + (T.X1 - T.X0) / 10.0
        string(c, x0, T.F - 95, x1, T.F - 95, 7, 4, 1.7)
    if near:
        string(c, 210, 206, 575, 200, 17, 11, 3.6)         # one more string, nearer the camera
    g = cairo.RadialGradient(389, 440, 20, 389, 440, 260)  # a warm pool on the deck
    g.add_color_stop_rgba(0, 1.0, 0.72, 0.40, 0.30); g.add_color_stop_rgba(1, 1.0, 0.72, 0.40, 0)
    c.save(); c.rectangle(-400, T.F, 1800, 500); c.clip(); c.set_source(g); c.paint(); c.restore()


def ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 7); c.restore()


def table(c, lw=1.1):
    """the round top under its cloth: the drop to the deck (F 458 + the near side), soft folds, no pattern."""
    x, y, rx, ry = TB["x"], TB["y"], TB["rx"], TB["ry"]; hem = 496
    c.new_path(); c.move_to(x - rx, y)
    c.line_to(x - rx - 5, hem - 14)
    n = 7
    for i in range(n):
        a = x - rx - 5 + (2 * rx + 10) * i / n; b = x - rx - 5 + (2 * rx + 10) * (i + 1) / n
        yy = hem - 14 + 26 * math.sin(math.pi * (i + .5) / n); y1 = hem - 14 + 26 * math.sin(math.pi * (i + 1) / n)
        c.curve_to(a + 6, yy + 6, b - 6, yy + 6, b, y1)
    c.line_to(x + rx, y); c.close_path(); c.set_source_rgb(*CLOTH_D); c.fill_preserve(); ink(c, lw * 1.3)
    for i, dx in enumerate((-.86, -.55, -.2, .17, .52, .84)):
        c.move_to(x + rx * dx, y + ry * math.sqrt(1 - dx * dx) + 3); c.line_to(x + rx * dx * 1.04, hem - 2 + 8 * (1 - abs(dx)))
        c.set_source_rgba(*INK, .35); c.set_line_width(lw); c.stroke()
    ell(c, x, y, rx, ry); c.set_source_rgb(*CLOTH); c.fill_preserve(); ink(c, lw * 1.3)
    ell(c, x - 6, y - 5, rx * .80, ry * .62); c.set_source_rgba(*CLOTH_L, .5); c.fill()


def shadow(c, x, y, rx, ry=None, a=.28):
    ell(c, x, y, rx, ry or rx * .3); c.set_source_rgba(.08, .08, .16, a); c.fill()


def glass(c, x, base, s=1.0, wine=.5, ang=0.0, lw=.9):
    """a red wine glass, 25 units tall at s 1, on its foot at (x, base); wine 0..1; ang tips it about the foot (degrees).
    The shape is the one in Sofia's approved cut W10_glass (Gemini, D82)."""
    c.save(); c.translate(x, base); c.scale(s, s)
    if ang:
        c.rotate(math.radians(ang))
    ell(c, 0, -.4, 5.2, 1.5); c.set_source_rgb(.88, .93, .97); c.fill_preserve(); ink(c, lw)
    c.rectangle(-.75, -10.5, 1.5, 9.8); c.set_source_rgb(.88, .93, .97); c.fill_preserve(); ink(c, lw * .7)
    def bowl():
        c.new_path(); c.move_to(-5.6, -25); c.curve_to(-8.4, -17, -6.6, -10.4, 0, -10.2); c.curve_to(6.6, -10.4, 8.4, -17, 5.6, -25); c.close_path()
    bowl(); c.set_source_rgba(.88, .94, .98, .72); c.fill()
    if wine > 0:
        c.save(); bowl(); c.clip(); top = -10.2 - 13.4 * wine
        c.rotate(-math.radians(ang)); c.rectangle(-30, top, 60, 40); c.set_source_rgb(*WINE); c.fill(); c.restore()
    bowl(); ink(c, lw)
    c.move_to(-4.6, -21.5); c.curve_to(-6, -17, -5.4, -14, -3.6, -12.4); c.set_source_rgba(1, 1, 1, .75); c.set_line_width(lw * .8); c.stroke()
    c.restore()


def bottle(c, x, y, ang=0.0, s=1.0, lw=1.0):
    """the wine bottle, 46 units long at s 1; (x, y) = the middle of its body, ang = degrees clockwise from upright.
    A plain cream label with a gold half sun: no words, no brand. Returns the mouth's point."""
    c.save(); c.translate(x, y); c.rotate(math.radians(ang)); c.scale(s, s)
    c.new_path(); c.move_to(-6.6, 17); c.line_to(-6.6, -8); c.curve_to(-6.6, -13, -2.6, -13, -2.5, -18); c.line_to(-2.5, -29); c.line_to(2.5, -29)
    c.line_to(2.5, -18); c.curve_to(2.6, -13, 6.6, -13, 6.6, -8); c.line_to(6.6, 17); c.curve_to(6, 18.4, -6, 18.4, -6.6, 17); c.close_path()
    c.set_source_rgb(.17, .13, .15); c.fill_preserve(); ink(c, lw * 1.1)
    c.rectangle(-2.9, -29.3, 5.8, 5.4); c.set_source_rgb(.62, .10, .16); c.fill_preserve(); ink(c, lw * .8)
    c.rectangle(-6.4, -3, 12.8, 13); c.set_source_rgb(.96, .92, .82); c.fill_preserve(); ink(c, lw * .7)
    c.new_path(); c.arc(0, 6.2, 3.3, math.pi, 0); c.close_path(); c.set_source_rgb(.83, .64, .24); c.fill_preserve(); ink(c, lw * .5)
    c.move_to(-4.4, -9); c.line_to(-4.6, -5); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(lw); c.stroke()
    m = c.user_to_device(0, -29.3); c.restore()
    return c.device_to_user(*m)


def spoon(c, x, y, ang=0.0, s=1.0, lw=.8):
    """the series' one teaspoon as the W3_spoon / W8_tap cuts hold it: an oval bowl, a thin silver handle; 24 units."""
    c.save(); c.translate(x, y); c.rotate(math.radians(ang)); c.scale(s, s)
    c.new_path(); c.move_to(-.7, 14); c.line_to(-.5, -4); c.line_to(.5, -4); c.line_to(.7, 14); c.curve_to(.7, 15.4, -.7, 15.4, -.7, 14); c.close_path()
    c.set_source_rgb(.82, .84, .88); c.fill_preserve(); ink(c, lw)
    ell(c, 0, -7.4, 2.9, 4.4); c.set_source_rgb(.82, .84, .88); c.fill_preserve(); ink(c, lw)
    ell(c, -.4, -7.8, 1.5, 2.7); c.set_source_rgba(1, 1, 1, .55); c.fill(); c.restore()


def napkin_folded(c, x, y, s=1.0, lw=.9):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-10, 2.4), (6, 4.4), (11, -1.5), (-4, -3.2)], (.97, .97, .98), lw); c.move_to(-8, 1.2); c.line_to(7, 3); c.set_source_rgba(*INK, .45); c.set_line_width(lw * .6); c.stroke(); c.restore()


def poly(c, P, col, lw=.9):
    c.new_path(); c.move_to(*P[0])
    for p in P[1:]:
        c.line_to(*p)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); ink(c, lw)


def napkin_soaked(c, x, y, s=1.0, lw=.9, drip=2):
    """the soaked napkin: a wrung wet lump, wine all the way through, white only at two corners."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-11, 1); c.curve_to(-13, -5, -6, -8, -2, -6); c.curve_to(2, -10, 10, -7, 10, -2); c.curve_to(15, 0, 12, 6, 6, 5.4); c.curve_to(2, 8, -9, 7.4, -11, 1); c.close_path()
    P = c.copy_path(); c.set_source_rgb(.985, .975, .97); c.fill(); c.save(); c.append_path(P); c.clip()
    for g, col in ((1.16, WET_L), (1, WET)): ell(c, -1, .5, 10 * g, 6.2 * g); c.set_source_rgb(*col); c.fill()
    c.restore(); c.append_path(P); ink(c, lw)
    c.new_path(); c.move_to(8, -6.4); c.line_to(14.5, -8); c.line_to(11.2, -1.4); c.close_path(); c.set_source_rgb(.97, .90, .91); c.fill_preserve(); ink(c, lw * .8)
    for a in (((-8, 0), (-3, -3), (2, -1)), ((-4, 4), (1, 1), (7, 1)), ((0, -6), (2, -3), (6, -3))):
        c.move_to(*a[0]); c.curve_to(*a[0], *a[1], *a[2]); c.set_source_rgb(*WINE_D); c.set_line_width(lw * 1.1); c.stroke()
    for i in range(drip):
        drop(c, -5 + 9 * i, 10 + 4 * i, 1.5, lw)
    c.restore()


def drop(c, x, y, r, lw=.8):
    c.new_path(); c.move_to(x, y - 2.3 * r); c.curve_to(x + .4 * r, y - r, x + r, y - .6 * r, x + r, y + .1 * r)
    c.curve_to(x + r, y + 1.3 * r, x - r, y + 1.3 * r, x - r, y + .1 * r); c.curve_to(x - r, y - .6 * r, x - .4 * r, y - r, x, y - 2.3 * r); c.close_path()
    c.set_source_rgb(*WINE); c.fill_preserve(); ink(c, lw * .8)


TEAL, GOLD = (0.05, 0.62, 0.63), (0.88, 0.68, 0.24)


def scarf_mark(c, x, y, s=1.0, lw=.7):
    """Vale's mark: his teal scarf with the gold dots (new_faces_library, Vale 1-16): one loop, two tails. 14 units high."""
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(.4, -1), (4.6, -1), (5.4, 8), (1.4, 8)], TEAL, lw); poly(c, [(-4.4, -1), (0, -1), (-.6, 5.4), (-4.6, 5.4)], TEAL, lw)
    ell(c, 0, -2.6, 6.2, 3.4); c.set_source_rgb(*TEAL); c.fill_preserve(); ink(c, lw)
    for px, py in ((-3.6, -2.6), (0, -1.6), (3.6, -2.6), (2.9, 3.6), (-2.4, 2.4)):
        c.new_path(); c.arc(px, py, .62, 0, 7); c.set_source_rgb(*GOLD); c.fill()
    c.restore()


def card(c, x, y, s=1.0, ang=0.0, flat=1.0, lw=.8):
    """Vale's card, 26 x 16 units: white, the scarf mark in its corner, two grey lines, no words. flat < 1: lying down."""
    c.save(); c.translate(x, y); c.rotate(math.radians(ang)); c.scale(s, s * flat)
    poly(c, [(-13, -8), (13, -8), (13, 8), (-13, 8)], (.99, .98, .94), lw); scarf_mark(c, -6.4, -.8, .92, lw * .8)
    for i, w in enumerate((12, 8)):
        c.rectangle(0, -2.6 + 4 * i, w, 1.3); c.set_source_rgb(.62, .60, .62); c.fill()
    c.restore()


def contract(c, x, y, s=1.0, ang=0.0, flat=.42, lw=1.0, open_=True):
    """the first contract in its folder (the sheet's colours, lines and red seal: split/s2_contract.py): 58 x 40 units open."""
    import s2_contract as SC
    c.save(); c.translate(x, y); c.rotate(math.radians(ang)); c.scale(s, s * flat)
    if not open_:
        poly(c, [(-16, -20), (16, -20), (16, 20), (-16, 20)], (.80, .60, .34), lw * 1.4); c.restore(); return
    poly(c, [(-31, -21), (31, -21), (31, 21), (-31, 21)], (.80, .60, .34), lw * 1.4); c.move_to(0, -21); c.line_to(0, 21); ink(c, lw)
    poly(c, [(2.5, -18.5), (28.5, -18.5), (28.5, 18.5), (2.5, 18.5)], SC.FRONT, lw); poly(c, [(-28.5, -18.5), (-2.5, -18.5), (-2.5, 18.5), (-28.5, 18.5)], SC.FRONT, lw)
    c.set_source_rgb(.30, .22, .16); c.rectangle(-24, -14, 17, 3); c.fill()
    for x0 in (-25, 6):
        for i in range(6 if x0 < 0 else 5):
            c.rectangle(x0, (-7 if x0 < 0 else -14) + 4 * i, (19, 15, 18, 12, 19, 10)[i], 1.3); c.set_source_rgb(*SC.TEXT); c.fill()
    c.move_to(6, 14); c.line_to(19, 14); ink(c, lw)
    c.new_path(); c.arc(23.6, 12, 3.6, 0, 7); c.set_source_rgb(*SC.SEAL); c.fill_preserve(); ink(c, lw * .7); c.restore()


def stream(c, x0, y0, x1, y1, w=2.6, bow=5, lw=.8):
    """wine falling in one thread from the bottle's mouth to where it lands."""
    c.new_path(); c.move_to(x0 - w * .5, y0); c.curve_to(x0 + bow, y0 + 1, x1 - w * .7, y0 + 7, x1 - w * .6, y1); c.line_to(x1 + w * .6, y1)
    c.curve_to(x1 + w * .7, y0 + 5, x0 + bow + w, y0 - 2, x0 + w * .5, y0 - w * .6); c.close_path(); c.set_source_rgb(*WINE); c.fill_preserve(); ink(c, lw)


def camera(c, live=True, x=0, y=0, s=1.0):
    """her show's operator from behind, foreground, in FRAME units (540x960): his cap and shoulder, the camera on it, the
    tally as a lamp with its word. New drawing; the crew of split/s2_bts_v2.py has the same colours. The lamp: x 150-268, y 600-646 at s 1."""
    c.save(); c.translate(x, y); c.scale(s, s); lw = 2.6; blk, blk2 = (.15, .16, .20), (.24, .25, .30)
    c.new_path(); c.move_to(-40, 1000); c.curve_to(-40, 850, 0, 806, 60, 800); c.curve_to(140, 800, 190, 850, 200, 1000); c.close_path(); c.set_source_rgb(.10, .11, .15); c.fill_preserve(); ink(c, lw)
    c.rectangle(34, 772, 46, 44); c.set_source_rgb(.72, .50, .38); c.fill_preserve(); ink(c, lw)
    ell(c, 56, 728, 56, 60); c.set_source_rgb(.20, .14, .11); c.fill_preserve(); ink(c, lw)
    c.new_path(); c.move_to(-2, 728); c.curve_to(-4, 640, 116, 640, 114, 728); c.curve_to(80, 742, 30, 742, -2, 728); c.close_path(); c.set_source_rgb(.12, .13, .18); c.fill_preserve(); ink(c, lw)
    poly(c, [(108, 664), (292, 664), (292, 778), (108, 778)], blk, lw); poly(c, [(292, 684), (326, 676), (326, 764), (292, 756)], blk2, lw)
    poly(c, [(124, 678), (238, 678), (238, 764), (124, 764)], (.07, .08, .11), lw * .8)
    c.rectangle(130, 684, 102, 74); c.set_source_rgb(.20, .22, .32) if not live else c.set_source_rgb(.52, .36, .42); c.fill()
    c.set_source_rgba(1, 1, 1, .7); c.set_line_width(1.6)
    for a, b, d, e in ((138, 692, 1, 1), (224, 692, -1, 1), (138, 750, 1, -1), (224, 750, -1, -1)):
        c.move_to(a + 12 * d, b); c.line_to(a, b); c.line_to(a, b + 10 * e); c.stroke()
    poly(c, [(134, 648), (284, 648), (290, 664), (128, 664)], blk2, lw)
    c.new_path(); x0, y0, w, h, r = 140, 600, 138, 48, 10
    for a, b, t in ((x0 + w - r, y0 + r, -90), (x0 + w - r, y0 + h - r, 0), (x0 + r, y0 + h - r, 90), (x0 + r, y0 + r, 180)):
        c.arc(a, b, r, math.radians(t), math.radians(t + 90))
    c.close_path()
    if live:
        g = cairo.RadialGradient(209, 624, 20, 209, 624, 130); g.add_color_stop_rgba(0, 1, .15, .12, .5); g.add_color_stop_rgba(1, 1, .15, .12, 0)
        P = c.copy_path(); c.new_path(); c.set_source(g); c.arc(209, 624, 130, 0, 7); c.fill(); c.append_path(P)
    c.set_source_rgb(*((.90, .08, .10) if live else (.22, .20, .23))); c.fill_preserve(); ink(c, lw)
    c.select_font_face("Lilita One", 0, 0); c.set_font_size(36); e = c.text_extents("LIVE"); c.move_to(209 - e.width / 2 - e.x_bearing + (12 if True else 0), 637)
    c.set_source_rgb(*((1, 1, 1) if live else (.42, .40, .44))); c.show_text("LIVE")
    c.new_path(); c.arc(158, 624, 7, 0, 7); c.set_source_rgb(*((1, .86, .84) if live else (.36, .33, .37))); c.fill()
    c.restore()
