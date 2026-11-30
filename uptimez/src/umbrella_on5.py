"""v3 sheet (29 Nov): the hand on the handle is the canon's handle_grip v5b (HANDLE_V5B), the sleeve into its wrist anchor.
MOM'S UMBRELLA, "Office Noir 5: The Red Thread", the prop on its own. v2 (29 Nov, after the outside review "concept OK
9/10, animation-ready FAIL 5/10" and Tomas's "tobulinam"); v1 is umbrella_on5_v1.py, its sheet kept.
What v2 changes:
- ONE construction (CONSTR): one length, EIGHT ribs everywhere (four panels show from the side), the ferrule fixed to the
  canopy's crown, a runner (silver ring) that slides up the shaft as it opens, a press button under the handle, the strap
  that stays hanging when it is open, the duck fixed to the shaft;
- the duck: a sharper, slightly hooked beak, carved grooves, a smaller eye, a broad engraved silver collar, the red yarn
  wound unevenly with one knot and two short tails;
- contrast: a grey rim on the black cloth and a lighter glove, so glove and umbrella separate at 9:16;
- the hand has an owner: the sleeve and the wrist come into every grip; the back of the hand is drawn BEHIND the handle,
  the fingers (of_cast.handle_grip) IN FRONT of it (draw order, rules page: "the object, then the fingers over it");
- the hook: the beak over a round gutter rail, the rail inside the crook, a contact shadow;
- the board: Don's photo above the hub (mom_on5.DON_UP), so the shaft never covers him; stage 2 and stage 3 labelled;
- new: a three-quarter view of the pop toward the camera (1.2), Mom beside it at one scale, the closing (the opening's
  keys reversed, then the strap).
Every state is drawn in the prop's own coordinates: the grip at (0, 0), the shaft along +x; the caller rotates.
  furled, hooked, opening(u), open_side, open_three(u), open_inside, on_chair  (see each)
  python3 umbrella_on5.py [out_dir]  ->  uptimez-umbrella-on5-v2-sheet.png"""
import math
import sys
import cairo
import kit
import engine_on as eo
import of_cast as oc
import hands_ps as hp
import mom_on5 as m
from kit import Ctx, INK, cut, ellipse

CANOPY = (0.07, 0.07, 0.08)
CANOPY_HI = (0.30, 0.30, 0.34)
EDGE = (0.50, 0.50, 0.55)                                   # the grey rim on the cloth (v2)
RIB = (0.42, 0.42, 0.47)
SILVER = (0.84, 0.85, 0.89)
SILVER_D = (0.55, 0.56, 0.62)
WOOD = (0.66, 0.52, 0.36)
WOOD_D = (0.38, 0.27, 0.16)
BEAK = (0.82, 0.68, 0.42)
RED, RED_DARK = m.RED, m.RED_DARK
GLOVE = (0.24, 0.24, 0.27)                                  # v2: a tone lighter than the cloth
SLEEVE = (0.13, 0.13, 0.15)
SLEEVE_RIM = (0.55, 0.55, 0.60)
HANDLE_V5B = [True]                                         # the canon's handle_grip v5b (29 Nov) for the hand on the handle
_ARM = [1]
CONSTR = dict(L=250, ribs=8, hub=168, r=118, runner_shut=70, runner_open=128, button=34, strap=112)


def _line(c, pts, w, col, outline=2.2):
    for cc, ww in ((INK, w + 2 * outline), (col, w)):
        c.set_source_rgb(*cc); c.set_line_width(ww); c.set_line_cap(1); c.set_line_join(1)
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.stroke()
    c.set_line_cap(0); c.set_line_join(0)


def _yarn_bit(c, pts, w=2.6):
    c.new_path(); c.move_to(*pts[0])
    if len(pts) == 4:
        c.curve_to(*pts[1], *pts[2], *pts[3])
    else:
        for p in pts[1:]:
            c.line_to(*p)
    c.set_source_rgb(*INK); c.set_line_width(w + 2); c.set_line_cap(1); c.stroke_preserve()
    c.set_source_rgb(*RED); c.set_line_width(w); c.stroke(); c.set_line_cap(0)


def duck(k):
    """The handle, the grip at (0, 0): the neck rises from the shaft's end (toward -x, then up, -y), the head on top, the
    beak forward over the shaft, sharp, a little hooked. Returns the inside of the crook (where a rail sits)."""
    c = k.c
    _line(c, [(2, 0), (-14, 0)], 13, WOOD)
    c.new_path(); c.move_to(-8, 7); c.curve_to(-30, 6, -34, -14, -30, -34)
    c.line_to(-17, -35); c.curve_to(-19, -16, -14, -7, -6, -7); c.close_path()
    c.set_source_rgb(*WOOD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.new_path(); c.move_to(-36, -40); c.curve_to(-36, -58, -10, -60, -4, -48)
    c.curve_to(-2, -42, -6, -36, -14, -34); c.curve_to(-26, -32, -36, -32, -36, -40); c.close_path()
    c.set_source_rgb(*WOOD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.new_path(); c.move_to(-6, -51); c.curve_to(8, -54, 22, -50, 30, -44)
    c.curve_to(32, -42, 31, -38, 27, -37); c.curve_to(18, -38, 6, -37, -6, -38); c.close_path()
    c.set_source_rgb(*BEAK); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.0); c.stroke()
    c.set_source_rgb(*WOOD_D); c.set_line_width(1.2)
    c.new_path(); c.move_to(-2, -44); c.line_to(24, -42); c.stroke()
    for i in range(4):
        c.new_path(); c.move_to(-32 + i * 6, -50 + i * 0.5); c.curve_to(-30 + i * 6, -44, -32 + i * 6, -40, -34 + i * 6, -36); c.stroke()
    c.new_path(); c.move_to(-28, -30); c.curve_to(-24, -20, -24, -12, -26, -4); c.stroke()
    c.new_path(); c.arc(-17, -47, 2.0, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.new_path(); c.arc(-16.5, -47.6, 0.7, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    for (y, dx, sk) in ((-11, 0.0, 1.0), (-15, 1.2, 0.8), (-20, -0.6, 1.1), (-24, 0.8, 0.9), (-28, -0.4, 1.0)):
        x0, x1 = -29.5 + dx, -15.5 + dx * 0.5
        _yarn_bit(c, [(x0 - 1, y + 2), (x0 + 4, y - 3 * sk), (x1 - 4, y - 3 * sk), (x1 + 1, y + 1)], 2.6)
    c.new_path(); c.arc(-14, -18, 3.4, 0, 2 * math.pi)
    c.set_source_rgb(*RED); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    _yarn_bit(c, [(-12, -17), (-6, -14), (-3, -8)], 2.0)
    _yarn_bit(c, [(-12, -19), (-5, -21), (0, -19)], 2.0)
    c.new_path(); c.rectangle(-4, -10, 12, 20); c.set_source_rgb(*SILVER); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    c.set_source_rgb(*SILVER_D); c.set_line_width(1.0)
    for x in (-1, 5):
        c.new_path(); c.move_to(x, -9); c.line_to(x, 9); c.stroke()
    return (16, -36)


def _button(c, x):
    c.new_path(); c.save(); c.translate(x, -5); c.scale(4, 3); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*SILVER); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()


def _runner(c, x):
    c.new_path(); c.rectangle(x - 5, -6, 10, 12); c.set_source_rgb(*SILVER); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()


def _rim(c):
    c.set_source_rgb(*INK); c.set_line_width(3.0); c.stroke_preserve()
    c.set_source_rgb(*EDGE); c.set_line_width(1.2); c.stroke()


def grip_back(k, ang_arm, s_arm=1.0, ln=80):
    """Her sleeve and wrist coming in along ang_arm (radians, prop coordinates, outward from the grip), and the back of her
    hand behind the handle. Drawn BEFORE the umbrella. With HANDLE_V5B the sleeve runs into the canon hand's wrist anchor."""
    c = k.c
    ox, oy = 0.0, 0.0
    if HANDLE_V5B[0]:
        import hands_v4 as h4
        _ARM[0] = 1 if math.sin(ang_arm) < 0 else -1
        ox, oy = h4.wrist_anchor_v5b(0, 0, 26, 0.0, _ARM[0])
        ang_arm = math.atan2(oy, ox) if abs(math.sin(ang_arm)) > 0.2 else ang_arm
    ax, ay = ox + math.cos(ang_arm) * ln * s_arm, oy + math.sin(ang_arm) * ln * s_arm
    nx, ny = -math.sin(ang_arm), math.cos(ang_arm)
    w0, w1 = 12, 17
    pts = [(ax + nx * w1, ay + ny * w1), (ox + nx * w0, oy + ny * w0), (ox - nx * w0, oy - ny * w0), (ax - nx * w1, ay - ny * w1)]
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); c.set_source_rgb(*SLEEVE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.new_path(); c.move_to(*pts[0]); c.line_to(*pts[1]); c.set_source_rgb(*SLEEVE_RIM); c.set_line_width(1.4); c.stroke()
    cx, cy = ox + (ax - ox) * 0.12, oy + (ay - oy) * 0.12
    c.new_path(); c.move_to(cx + nx * 14, cy + ny * 14); c.line_to(cx - nx * 14, cy - ny * 14)
    c.set_source_rgb(*SLEEVE_RIM); c.set_line_width(4); c.stroke()
    if HANDLE_V5B[0]:
        h4.handle_grip_v5b(c, 0, 0, 26, 0.0, GLOVE, _ARM[0], part="back", ink=EDGE)
        return
    _line(c, [(ax * 0.22, ay * 0.22), (0, 0)], 16, GLOVE, 2.0)
    c.new_path(); c.save(); c.scale(13, 11); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*GLOVE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.0); c.stroke()


def grip_front(k):
    if HANDLE_V5B[0]:
        import hands_v4 as h4
        h4.handle_grip_v5b(k.c, -2, 0, 26, 0.0, GLOVE, _ARM[0], part="front", ink=EDGE)
        return
    oc.handle_grip(k, -4, 0, 24, 0.0, GLOVE)


def press(k):
    """The thumb on the press button (pending row 'press')."""
    c = k.c
    x = CONSTR["button"]
    c.new_path(); c.save(); c.translate(x - 8, -10); c.rotate(0.35); c.scale(13, 6); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*GLOVE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.8); c.stroke()


def _owner(k, hand):
    if hand is None:
        return lambda: None
    grip_back(k, hand)
    return lambda: grip_front(k)


def furled(k, x, y, ang, s=1.0, hand=None, strap=True, pressing=False):
    """Closed tight; hand: the arm's angle (prop coordinates) to draw her hand, sleeve and wrist on it."""
    c = k.c
    C = CONSTR
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    front = _owner(k, hand)
    _line(c, [(4, 0), (C["L"] - 22, 0)], 4, RIB, 1.6)
    c.new_path()
    for i, p in enumerate([(16, -4), (36, -11), (130, -9), (C["L"] - 30, -3), (C["L"] - 30, 3), (130, 9), (36, 11), (16, 4)]):
        (c.move_to if i == 0 else c.line_to)(*p)
    c.close_path(); c.set_source_rgb(*CANOPY); c.fill_preserve(); _rim(c)
    c.set_source_rgb(*CANOPY_HI); c.set_line_width(1.6)
    for i in range(6):
        x0 = 40 + i * 30
        c.new_path(); c.move_to(x0, -9 + i * 0.8); c.curve_to(x0 + 8, -2, x0 + 10, 4, x0 + 18, 8 - i * 0.6); c.stroke()
    if strap:
        cut(k, [(C["strap"] - 6, -11), (C["strap"] + 6, -12), (C["strap"] + 6, 12), (C["strap"] - 6, 11)], CANOPY, shadow=False, lw=1.8)
        c.new_path(); c.arc(C["strap"], 0, 3.2, 0, 2 * math.pi); c.set_source_rgb(*SILVER); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    _runner(c, C["runner_shut"]); _button(c, C["button"])
    _line(c, [(C["L"] - 30, 0), (C["L"] - 8, 0)], 4, SILVER, 1.6)
    duck(k)
    front()
    if pressing:
        press(k)
    c.restore()


def hooked(k, x, y, s=1.0, swing=0.0, rail_r=7):
    """Hanging from a round gutter rail centred at (x, y): the rail inside the crook, the beak over it, the shaft down."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(swing); c.scale(s, s)
    c.save(); c.translate(-16, 36); c.rotate(math.pi / 2); c.scale(1, -1)
    furled(k, 0, 0, 0.0, 1.0)
    c.restore()
    c.restore()
    c.new_path(); c.save(); c.translate(x + 2 * s, y + rail_r * s + 2); c.scale(10 * s, 2.5 * s); c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore(); c.set_source_rgba(0, 0, 0, 0.35); c.fill()


def _dome(c, hub, r, u):
    a = min(1.1, u) * 1.05
    t0 = (hub - r * math.cos(a), -r * math.sin(a)); t1 = (hub - r * math.cos(a), r * math.sin(a))
    c.new_path(); c.move_to(*t0)
    c.curve_to(hub + r * 0.55 * u, t0[1] * 0.95, hub + r * 0.55 * u, t1[1] * 0.95, *t1)
    n = 4
    for i in range(n, 0, -1):
        ya, yb = t1[1] + (t0[1] - t1[1]) * (n - i) / n, t1[1] + (t0[1] - t1[1]) * (n - i + 1) / n
        c.curve_to(t0[0] + 12 * u, ya + (yb - ya) * 0.3, t0[0] + 12 * u, yb - (yb - ya) * 0.3, t0[0], yb)
    c.close_path()
    return t0, t1


def opening(k, x, y, ang, s=1.0, u=1.0, hand=None, pressing=False):
    """u 0 furled; 0.12 strap off, cloth loose; 0.5 ribs half out; 1 open; 1.1 the pop. The runner climbs with u."""
    c = k.c
    C = CONSTR
    if u <= 0.02:
        return furled(k, x, y, ang, s, hand, pressing=pressing)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    front = _owner(k, hand)
    hub = C["hub"]
    _line(c, [(4, 0), (hub + 4, 0)], 5, RIB, 1.6)
    uu = max(0.0, (u - 0.12) / 0.88) if u < 1.0 else u
    rr = C["r"] * (0.55 + 0.45 * min(1.0, uu))
    run = C["runner_shut"] + (C["runner_open"] - C["runner_shut"]) * min(1.0, uu)
    if uu < 0.05:
        c.new_path()
        for i, p in enumerate([(36, -6), (60, -18), (hub - 10, -10), (hub + 4, -2), (hub + 4, 2), (hub - 10, 10), (60, 18), (36, 6)]):
            (c.move_to if i == 0 else c.line_to)(*p)
        c.close_path(); c.set_source_rgb(*CANOPY); c.fill_preserve(); _rim(c)
        top = hub + 4
    else:
        t0, t1 = _dome(c, hub, rr, uu)
        c.set_source_rgb(*CANOPY); c.fill_preserve(); _rim(c)
        c.set_source_rgb(*RIB); c.set_line_width(1.6)
        for i in range(1, 4):
            t = -1 + 2 * i / 4
            c.new_path(); c.move_to(hub, 0); c.curve_to(hub - rr * 0.2, t0[1] * t * 0.6, t0[0] + 6, -t0[1] * t * 0.95, t0[0], -t0[1] * t); c.stroke()
        for sgn in (-1, 1):
            c.new_path(); c.move_to(run, 0); c.line_to(hub - rr * 0.5, sgn * abs(t0[1]) * 0.55); c.stroke()
        c.set_source_rgba(0.85, 0.86, 0.92, 0.8); c.set_line_width(2.0)
        c.new_path(); c.arc(hub - 4, 0, rr * 0.82, -1.2, -0.5); c.stroke()
        top = hub + rr * 0.40 * min(1.1, uu) - 2
        if u > 1.0:
            c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
            for tt in (t0, t1):
                sg = 1 if tt[1] > 0 else -1
                c.new_path(); c.move_to(tt[0] - 6, tt[1] + sg * 8); c.line_to(tt[0] - 18, tt[1] + sg * 22); c.stroke()
            c.set_line_cap(0)
        c.save(); c.translate(t1[0] + 6, t1[1] * 0.92)
        cut(k, [(-3, 0), (3, 0), (6, 26), (0, 30), (-4, 24)], CANOPY, shadow=False, lw=1.6)
        c.new_path(); c.arc(1, 24, 2.4, 0, 2 * math.pi); c.set_source_rgb(*SILVER); c.fill(); c.restore()
    _line(c, [(top, 0), (top + 16, 0)], 4, SILVER, 1.4)
    _runner(c, run); _button(c, C["button"])
    duck(k)
    front()
    if pressing:
        press(k)
    c.restore()


def open_side(k, x, y, ang, s=1.0, hand=None):
    return opening(k, x, y, ang, s, 1.0, hand)


def open_three(k, x, y, s=1.0, u=1.0, stage=1, tilt=0.0):
    """Three-quarter, opening toward the camera (1.2's pop): the canopy an ellipse, its inside to us (the board's first
    glimpse), the shaft to the handle below at (x, y)."""
    c = k.c
    C = CONSTR
    r = C["r"] * (0.40 + 0.60 * min(1.1, u)) * s
    cx, cy = x + 20 * s, y - 150 * s
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.scale(1.0, 0.62); c.translate(-cx, -cy)
    m.brolly_board(k, cx, cy, r, stage)
    c.restore()
    _line(c, [(x, y), (cx, cy)], 5 * s, RIB, 1.6)
    c.save(); c.translate(x, y); c.rotate(math.atan2(cy - y, cx - x)); c.scale(s, s); duck(k); grip_front(k); c.restore()


def open_inside(k, cx, cy, r, stage=3, grip=None, s=1.0):
    """The board side to us; grip: her hand on the handle, the shaft from the hub to it (Don's photo stays clear above)."""
    c = k.c
    m.brolly_board(k, cx, cy, r, stage)
    if grip:
        gx, gy = grip
        a = math.atan2(cy - gy, cx - gx)
        c.save(); c.translate(gx, gy); c.rotate(a); c.scale(s, s); grip_back(k, math.pi + 0.5); c.restore()
        _line(c, [(gx, gy), (cx, cy)], 5 * s, RIB, 1.6)
        c.save(); c.translate(gx, gy); c.rotate(a); c.scale(s, s); duck(k); grip_front(k); c.restore()


def on_chair(k, x, y, s=1.0, t=0.0, stage=3, r=150):
    """Hung by the duck's crook on a chair's top bar at (x, y), open, inside to us, dripping."""
    c = k.c
    cx, cy = x + 10 * s, y + 46 * s + r * s
    m.brolly_board(k, cx, cy, r * s, stage)
    c.save(); c.translate(x, y); c.scale(s, s)
    _line(c, [(4, 30), (10, 46)], 5, RIB, 1.6)
    c.save(); c.translate(4, 30); c.rotate(math.pi / 2); c.scale(1, -1); duck(k); c.restore()
    c.restore()
    c.set_source_rgba(0.85, 0.88, 0.95, 0.9)
    for i in range(8):
        a = -math.pi / 2 + i * 2 * math.pi / 8
        if math.sin(a) < 0.3:
            continue
        tx, ty = cx + r * s * math.cos(a), cy + r * s * math.sin(a)
        for j in range(2):
            dy = ((t * 120 + j * 37 + i * 13) % 74) * s
            c.new_path(); c.save(); c.translate(tx, ty + 6 * s + dy); c.scale(2.6 * s, 4.2 * s); c.arc(0, 0, 1, 0, 2 * math.pi)
            c.restore(); c.fill()


def chair_back(k, x, y, s=1.0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    cut(k, [(-90, -6), (90, -6), (86, 120), (-86, 120)], (0.24, 0.24, 0.27), shadow=False, lw=2.2)
    _line(c, [(-96, 0), (96, 0)], 12, (0.34, 0.34, 0.38))
    c.restore()


# ---- the sheet ------------------------------------------------------------------------------------------------------
PAPER = (0.95, 0.93, 0.88)


def label(c, t, x, y, size=16, bold=True):
    c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*INK)
    e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)


def panel(w, h, draw):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); k = Ctx(c, 0)
    g = cairo.RadialGradient(w * 0.4, h * 0.3, 10, w * 0.4, h * 0.3, max(w, h))
    g.add_color_stop_rgb(0, 0.80, 0.80, 0.82); g.add_color_stop_rgb(1, 0.40, 0.40, 0.43); c.set_source(g); c.paint()
    draw(k, c)
    eo.accent_pass(s, m.ACCENTS)
    return s


def _roof(k):
    c = k.c
    cut(k, [(0, 140), (540, 140), (540, 400), (0, 400)], (0.52, 0.52, 0.55), shadow=False, lw=2.0)
    c.set_source_rgb(0.40, 0.40, 0.44); c.set_line_width(2)
    for y in range(160, 400, 22):
        c.new_path(); c.move_to(0, y); c.line_to(540, y); c.stroke()
    cut(k, [(0, 108), (540, 108), (540, 132), (0, 132)], (0.30, 0.30, 0.33), shadow=False, lw=2.2)
    _line(c, [(-10, 124), (550, 124)], 12, (0.58, 0.58, 0.62))


def _bonnet(k):
    c = k.c
    c.new_path(); c.move_to(0, 330); c.curve_to(120, 250, 360, 230, 540, 250); c.line_to(540, 400); c.line_to(0, 400); c.close_path()
    c.set_source_rgb(0.18, 0.18, 0.21); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
    c.set_source_rgba(0.9, 0.9, 0.95, 0.7); c.set_line_width(2.0); c.new_path(); c.move_to(120, 300); c.curve_to(240, 262, 380, 256, 500, 262); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(3); c.set_line_cap(1)
    for dx in (0, 14):
        c.new_path(); c.move_to(318 + dx, 228); c.line_to(324 + dx, 214); c.stroke()
    c.set_line_cap(0)


def _palm_on_shaft(k, x, y):
    old = hp.GLOVE[0]; hp.GLOVE[0] = {"shade": (0.40, 0.40, 0.44), "shine": True}
    try:
        hp.draw(k, "palm", x, y, 26, GLOVE, (0.0, -1.0), 1)
    finally:
        hp.GLOVE[0] = old


def sheet(out):
    W, H = 1700, 2780
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_rgb(*PAPER); c.paint()
    label(c, "MOM'S UMBRELLA  (Office Noir 5: The Red Thread, prop v2, 29 Nov)", W / 2, 46, 28)
    label(c, "One construction: length 250, 8 ribs, the runner and the press button, the strap, the ferrule on the crown. The duck is "
          "fixed to the shaft. Her hand has an owner.", W / 2, 78, 15, False)

    def hero(k, c):
        c.save(); c.translate(230, 270); c.scale(4.0, 4.0); duck(k); c.restore()
        furled(k, 520, 140, 0.0, 1.9)
        opening(k, 540, 330, 0.0, 1.0, 0.45)
        o = m.agent(k, 1310, 400, 0.80, "a_poise2", brolly=None)              # Mom with THIS umbrella as her cane
        rx, ry = o["hands"][1]
        ln = (400 - ry) / 0.80 - 10
        furled(k, rx, ry, math.atan2(400 - ry, 24), 0.80 * (ln / (CONSTR["L"] - 8)), hand=math.pi + 1.3)
    p = panel(1640, 440, hero); c.set_source_surface(p, 30, 100); c.paint()
    label(c, "the handle 4x: sharp beak, grooves, small eye, broad collar, the yarn uneven with a knot", 30 + 300, 562, 13)
    label(c, "furled; open half way (the runner on the shaft)", 30 + 800, 586, 13)
    label(c, "at Mom's scale (0.80)", 30 + 1400, 562, 13)

    states = [
        ("1  the sword (1.1)", "handle_grip, the sleeve behind", lambda k, c: furled(k, 120, 200, -0.05, 1.15, hand=math.pi + 0.5)),
        ("2  the cane (5.4)", "pending row 'cane': the palm on top", lambda k, c: furled(k, 220, 70, math.pi / 2 - 0.08, 1.15, hand=math.pi + 0.9)),
        ("3  the beak over the gutter rail (2.1)", "no hand: it hangs", lambda k, c: (_roof(k), hooked(k, 250, 124, 1.1, 0.06))),
        ("4  open over her head (1.2, 3.3)", "handle_grip", lambda k, c: open_side(k, 210, 330, -math.pi / 2 + 0.12, 1.0, hand=math.pi * 0.35)),
        ("5  the shield (3.1)", "handle_grip + palm on the shaft", lambda k, c: (open_side(k, 80, 230, -0.08, 1.0, hand=math.pi + 0.4), _palm_on_shaft(k, 150, 220))),
        ("6  the raps on the bonnet (3.4)", "handle_grip", lambda k, c: (_bonnet(k), furled(k, 90, 130, 0.55, 1.1, hand=math.pi + 0.2))),
    ]
    for i, (t, job, f) in enumerate(states):
        col, row = i % 3, i // 3
        p = panel(540, 400, f)
        x0, y0 = 30 + col * 550, 610 + row * 470
        c.set_source_surface(p, x0, y0); c.paint()
        label(c, t, x0 + 270, y0 + 424, 15)
        label(c, "hand: " + job, x0 + 270, y0 + 446, 13, False)

    def phases(k, c):
        keys = (0.0, 0.0, 0.10, 0.45, 0.80, 1.08)
        for i, u in enumerate(keys):
            opening(k, 80 + i * 270, 340, -math.pi / 2 + 0.10, 0.82, u, hand=math.pi * 0.35, pressing=(i == 1))
    p = panel(1640, 400, phases); c.set_source_surface(p, 30, 1560); c.paint()
    for i, t in enumerate(("furled", "the thumb on the button", "strap off, cloth loose", "ribs half out, runner up",
                           "nearly open", "the pop: past, then back")):
        label(c, t, 30 + 80 + i * 270 + 50, 1984, 13)
    label(c, "7  opening (1.2's 0:01 pop), side on. Closing (5.4): the same keys backwards, then the strap", W / 2, 2008, 15)

    def three(k, c):
        for i, u in enumerate((0.3, 0.7, 1.08)):
            open_three(k, 140 + i * 280, 370, 1.0, u, 1, tilt=-0.10)
    p = panel(820, 420, three); c.set_source_surface(p, 30, 2040); c.paint()
    label(c, "8  three-quarter, toward the camera (1.2): the board's first glimpse", 30 + 410, 2484, 14)

    def inside(k, c):
        open_inside(k, 210, 200, 150, 2, grip=(60, 380), s=0.9)
    p = panel(400, 420, inside); c.set_source_surface(p, 870, 2040); c.paint()
    label(c, "9  held out (5.7): board stage 2", 870 + 200, 2484, 14)

    def chair(k, c):
        chair_back(k, 200, 40, 0.9); on_chair(k, 200, 40, 0.9, 0.3, 3)
    p = panel(400, 420, chair); c.set_source_surface(p, 1280, 2040); c.paint()
    label(c, "10  on the chair (7.5): board stage 3", 1280 + 200, 2484, 14)
    label(c, "8 photos at stage 2 and 10 at stage 3 on purpose: the case grows (1.2 two, 5.7 eight, 7.5 ten)", W / 2, 2512, 14, False)
    rules = ["Rules this sheet keeps",
             "- one construction: every state is drawn by this module from CONSTR; nothing is redrawn by hand in a shot",
             "- the hand: sleeve and wrist behind, the back of the hand behind the handle, the fingers (handle_grip) in front",
             "- the one red is the yarn on the neck and the board's threads and pins; a grey rim on the black cloth",
             "- Don's photo sits above the hub: the shaft never covers him",
             "- pending rows for Noir 5's hand table: 'cane' (the palm on top), 'press' (the thumb on the button); the strap: 'pinch'",
             "- at the motion-test stage: the opening and the two-handed shield as tests"]
    for i, r in enumerate(rules):
        c.select_font_face("Inter", 0, 1 if i == 0 else 0); c.set_font_size(16); c.set_source_rgb(*INK)
        c.move_to(40, 2560 + i * 28); c.show_text(r)
    S.write_to_png(out)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "../office-noir-5"
    sheet(d + "/uptimez-umbrella-on5-v3-sheet.png")
    print("ok")
