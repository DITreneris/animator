"""MOM'S UMBRELLA, "Office Noir 5: The Red Thread", the prop on its own (v1, 29 Nov, Tomas's /grill-me):
- a classic gentleman's umbrella: long, slim, tightly furled black canopy, a strap with a silver press stud, a silver
  collar under the handle, a silver ferrule at the tip (Kingsman's elegance, an old lady's thing);
- the handle: a carved wooden DUCK'S HEAD, the neck wound with Mom's RED YARN (the film's one red: the same thread she
  knits with and ties her board with). The duck's beak is the hook that bites the garage roof's edge (2.1);
- inside: the board, photos pinned between the ribs, every red thread to Don (mom_on5.brolly_board, three stages).
Every state is drawn in the prop's own coordinates: the handle's grip point at (0, 0), the shaft along +x; the caller
rotates. The hand on the handle is the canon's handle_grip (of_cast.handle_grip) in Mom's black glove.
  furled(k, x, y, ang, s)            closed, tight (the sword 1.1, the cane 5.4, the raps on the bonnet 3.4)
  hooked(k, x, y, s)                 hanging from the beak, the beak over an edge at (x, y) (2.1, 2.3)
  opening(k, x, y, ang, s, u)        u 0..1: furled -> strap off -> ribs out -> full -> the pop's overshoot (1.2)
  open_side(k, x, y, ang, s)         open, seen from the side: a dome (over her head 1.2, 3.3; the shield 3.1; 5.4)
  open_inside(k, cx, cy, r, stage, grip=(x, y))   the board side to us (1.2 glimpse, 5.7, 7.5)
  on_chair(k, x, y, s, t)            hung by the duck's head on a chair's back, open, inside to us, dripping (7.5)
  python3 umbrella_on5.py [out_dir]  ->  uptimez-umbrella-on5-v1-sheet.png"""
import math
import sys
import cairo
import kit
import engine_on as eo
import of_cast as oc
import mom_on5 as m
from kit import Ctx, INK, cut, ellipse

CANOPY = (0.07, 0.07, 0.08)
CANOPY_HI = (0.30, 0.30, 0.34)
RIB = (0.40, 0.40, 0.45)
SILVER = (0.80, 0.81, 0.85)
SILVER_D = (0.52, 0.53, 0.58)
WOOD = (0.66, 0.52, 0.36)                                   # light carved wood: mid-grey in the dream, against the black cloth
WOOD_D = (0.40, 0.29, 0.18)
BEAK = (0.84, 0.70, 0.44)
RED, RED_DARK = m.RED, m.RED_DARK
GLOVE_C = m.GLOVE_C
L = 250                                                     # the umbrella's length, handle to tip, in its own units


def _line(c, pts, w, col, outline=2.2):
    for cc, ww in ((INK, w + 2 * outline), (col, w)):
        c.set_source_rgb(*cc); c.set_line_width(ww); c.set_line_cap(1); c.set_line_join(1)
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.stroke()
    c.set_line_cap(0); c.set_line_join(0)


def duck(k):
    """The handle, grip point at (0, 0): the neck rises from the shaft's end (toward -x, then up, -y), the head on top,
    the beak forward (toward +x, over the shaft). Red yarn wound round the neck. Returns the beak's tip."""
    c = k.c
    _line(c, [(0, 0), (-14, 0)], 13, WOOD)                                          # the neck's foot, where the hand goes
    c.new_path(); c.move_to(-8, 7); c.curve_to(-30, 6, -34, -14, -30, -34)          # the neck, carved, curving up
    c.line_to(-16, -36); c.curve_to(-18, -16, -14, -7, -6, -7); c.close_path()
    c.set_source_rgb(*WOOD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.new_path(); c.save(); c.translate(-20, -44); c.scale(17, 14); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()   # the head
    c.set_source_rgb(*WOOD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.new_path(); c.move_to(-6, -50); c.curve_to(10, -52, 20, -46, 22, -40); c.curve_to(14, -38, 4, -38, -4, -38)   # the beak
    c.close_path(); c.set_source_rgb(*BEAK); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.0); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(1.2); c.new_path(); c.move_to(-2, -44); c.line_to(18, -43); c.stroke()  # its line
    c.new_path(); c.arc(-16, -48, 3.2, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()                       # a black glass eye
    c.new_path(); c.arc(-15, -49, 1.1, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    c.set_source_rgb(*WOOD_D); c.set_line_width(1.2)                                                         # carved feathers
    for i in range(3):
        c.new_path(); c.arc(-28 + i * 2, -40 + i * 7, 6, 0.3, 1.6); c.stroke()
    for i in range(5):                                                               # the red yarn, wound round the neck
        y = -10 - i * 5
        x0, x1 = -30 + i * 0.6, -15 - i * 0.4
        c.new_path(); c.move_to(x0 - 1, y + 2); c.curve_to(x0 + 4, y - 3, x1 - 4, y - 3, x1 + 1, y + 1)
        c.set_source_rgb(*INK); c.set_line_width(4.6); c.stroke_preserve(); c.set_source_rgb(*RED); c.set_line_width(2.8); c.stroke()
    c.new_path(); c.move_to(-16, -28); c.curve_to(-6, -24, -2, -18, 4, -20)          # its loose end
    c.set_source_rgb(*INK); c.set_line_width(3.8); c.stroke_preserve(); c.set_source_rgb(*RED); c.set_line_width(2.2); c.stroke()
    c.new_path(); c.rectangle(-3, -9, 9, 18); c.set_source_rgb(*SILVER); c.fill_preserve()                   # the silver collar
    c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    return (22, -40)


def _ferrule(c, x):
    _line(c, [(x, 0), (x + 20, 0)], 4, SILVER, 1.6)


def furled(k, x, y, ang, s=1.0, hand=True):
    """Closed tight: a long slim cone of black cloth round the shaft, the strap with its silver stud, the ferrule."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    _line(c, [(4, 0), (L - 22, 0)], 4, RIB, 1.6)                                    # the shaft, where it shows
    cut(k, [(16, -4), (36, -11), (130, -9), (L - 30, -3), (L - 30, 3), (130, 9), (36, 11), (16, 4)], CANOPY, shadow=False, lw=2.2)
    c.set_source_rgb(*CANOPY_HI); c.set_line_width(1.6)                              # the wrap's folds, spiralling
    for i in range(6):
        x0 = 40 + i * 30
        c.new_path(); c.move_to(x0, -9 + i * 0.8); c.curve_to(x0 + 8, -2, x0 + 10, 4, x0 + 18, 8 - i * 0.6); c.stroke()
    cut(k, [(104, -11), (116, -12), (116, 12), (104, 11)], CANOPY, shadow=False, lw=1.8)  # the strap round it
    c.new_path(); c.arc(110, 0, 3.2, 0, 2 * math.pi); c.set_source_rgb(*SILVER); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    _ferrule(c, L - 30)
    duck(k)
    if hand:
        oc.handle_grip(k, -4, 0, 24, 0.0, GLOVE_C)
    c.restore()


def hooked(k, x, y, s=1.0, swing=0.0):
    """Hanging by the beak over an edge at (x, y) (the beak's inside on the edge), the tip down, swaying by swing (rad)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(swing); c.scale(s, s)
    c.translate(-14, 40)                                                    # the beak's inside sits on the edge
    c.rotate(math.pi / 2)                                                   # the shaft hangs down (+x -> down)
    c.scale(1, -1)                                                          # the beak faces the edge
    furled(k, 0, 0, 0.0, 1.0, hand=False)
    c.restore()


def _dome(c, ln, r, u, rows=6):
    """The canopy's profile, the hub at (ln, 0), opened by u (0 shut along the shaft .. 1 open .. 1.1 the pop's overshoot)."""
    a = min(1.1, u) * 1.05                                                  # half-angle of the ribs off the shaft
    tips = []
    for sgn in (-1, 1):
        tips.append((ln - r * math.cos(a), sgn * r * math.sin(a)))
    (x0, y0), (x1, y1) = tips
    c.new_path(); c.move_to(x0, y0)
    c.curve_to(ln + r * 0.55 * u, y0 * 0.95, ln + r * 0.55 * u, y1 * 0.95, x1, y1)
    n = rows
    for i in range(n, 0, -1):                                               # the scallops between rib tips (seen edge on)
        ya, yb = y1 + (y0 - y1) * (n - i) / n, y1 + (y0 - y1) * (n - i + 1) / n
        xa = x0 + (1 - abs(ya) / max(1e-6, abs(y0))) * r * 0.10 * u
        xb = x0 + (1 - abs(yb) / max(1e-6, abs(y0))) * r * 0.10 * u
        c.curve_to(xa + 10 * u, ya + (yb - ya) * 0.3, xb + 10 * u, yb - (yb - ya) * 0.3, xb, yb)
    c.close_path()
    return tips


def opening(k, x, y, ang, s=1.0, u=1.0, ln=150, r=118, hand=True):
    """u 0: furled; 0.15: the strap undone, the cloth loose; 0.5: ribs half out; 1: open; 1.1: the pop (ribs past, back)."""
    c = k.c
    if u <= 0.02:
        return furled(k, x, y, ang, s, hand)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    _line(c, [(4, 0), (ln + 22, 0)], 5, RIB, 1.6)                           # the shaft
    uu = max(0.0, (u - 0.12) / 0.88) if u < 1.0 else u
    rr = r * (0.55 + 0.45 * min(1.0, uu))
    hub = ln + 18
    if uu < 0.05:                                                           # strap undone: the cloth loose round the shaft
        cut(k, [(36, -6), (60, -18), (hub - 10, -10), (hub + 4, -2), (hub + 4, 2), (hub - 10, 10), (60, 18), (36, 6)], CANOPY,
            shadow=False, lw=2.2)
    else:
        tips = _dome(c, hub, rr, uu)
        c.set_source_rgb(*CANOPY); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
        c.set_source_rgb(*RIB); c.set_line_width(1.6)                       # the ribs and stretchers
        for i in range(1, 6):
            t = -1 + 2 * i / 6
            c.new_path(); c.move_to(hub, 0); c.curve_to(hub - rr * 0.2, tips[0][1] * t * 0.6, tips[0][0] + 6, tips[0][1] * t * 0.95,
                                                         tips[0][0], tips[0][1] * t); c.stroke()
        for sgn in (-1, 1):
            c.new_path(); c.move_to(hub - 70 * min(1, uu), 0); c.line_to(hub - rr * 0.5, sgn * abs(tips[0][1]) * 0.55); c.stroke()
        c.set_source_rgba(0.85, 0.86, 0.92, 0.8); c.set_line_width(2.0)     # wet shine
        c.new_path(); c.arc(hub - 4, 0, rr * 0.82, -1.2, -0.5); c.stroke()
        _line(c, [(hub + rr * 0.48 * uu, 0), (hub + rr * 0.48 * uu + 14, 0)], 4, SILVER, 1.4)   # the ferrule on top
        if u > 1.0:                                                         # the pop: two strokes off the rim
            c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
            for sgn in (-1, 1):
                tx, ty = tips[0][0], sgn * abs(tips[0][1])
                c.new_path(); c.move_to(tx - 6, ty + sgn * 8); c.line_to(tx - 18, ty + sgn * 22); c.stroke()
            c.set_line_cap(0)
    duck(k)
    if hand:
        oc.handle_grip(k, -4, 0, 24, 0.0, GLOVE_C)
    c.restore()


def open_side(k, x, y, ang, s=1.0, hand=True):
    return opening(k, x, y, ang, s, 1.0, hand=hand)


def open_inside(k, cx, cy, r, stage=3, grip=None, s=1.0):
    """The board side to us; grip: where her hand holds the handle (the shaft runs from the hub to it), or None."""
    c = k.c
    m.brolly_board(k, cx, cy, r, stage)
    if grip:
        gx, gy = grip
        a = math.atan2(cy - gy, cx - gx)
        _line(c, [(gx + math.cos(a) * 6 * s, gy + math.sin(a) * 6 * s), (cx - math.cos(a) * r * 0.10, cy - math.sin(a) * r * 0.10)],
              5 * s, RIB, 1.6)
        c.save(); c.translate(gx, gy); c.rotate(a); c.scale(s, s); duck(k); oc.handle_grip(k, -4, 0, 24, 0.0, GLOVE_C); c.restore()


def on_chair(k, x, y, s=1.0, t=0.0, stage=3, r=150):
    """Hung by the duck's head on a chair's back (its top bar at (x, y)), open, inside to us, dripping."""
    c = k.c
    cx, cy = x + 10 * s, y + 46 * s + r * s
    m.brolly_board(k, cx, cy, r * s, stage)
    c.save(); c.translate(x, y); c.scale(s, s)                              # the handle over the bar, the shaft down to the hub
    _line(c, [(4, 30), (10, 46)], 5, RIB, 1.6)
    c.save(); c.translate(4, 30); c.rotate(math.pi / 2); c.scale(1, -1); duck(k); c.restore()
    c.restore()
    c.set_source_rgba(0.85, 0.88, 0.95, 0.9)                                # drips off the rib tips, falling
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
    """A plain office chair's back, its top bar at (x, y), for the sheet."""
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


def sheet(out):
    W, H = 1700, 2500
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_rgb(*PAPER); c.paint()
    label(c, "MOM'S UMBRELLA  (Office Noir 5: The Red Thread, prop v1, 29 Nov)", W / 2, 46, 28)
    label(c, "A gentleman's umbrella: slim, tightly furled, silver collar and tip. The handle a carved duck's head, its neck wound with "
          "her red yarn. Inside: her case board.", W / 2, 78, 15, False)

    def hero(k, c):                                                         # the handle close, and the whole thing
        c.save(); c.translate(250, 250); c.scale(4.2, 4.2); duck(k); c.restore()
        furled(k, 560, 210, 0.0, 1.9, hand=False)
    p = panel(1640, 420, hero); c.set_source_surface(p, 30, 100); c.paint()
    label(c, "the handle, 4x: carved duck, glass eye, red yarn round the neck, silver collar", 30 + 250, 540, 14)
    label(c, "furled, tight: the strap with a silver stud, the ferrule", 30 + 1090, 540, 14)

    states = [
        ("1  furled: the sword (1.1)", "handle_grip", lambda k, c: furled(k, 90, 200, -0.05, 1.15)),
        ("2  the cane (5.4, the agent)", "handle_grip", lambda k, c: furled(k, 200, 60, math.pi / 2 - 0.10, 1.15)),
        ("3  the beak on the roof's edge (2.1)", "no hand: it hangs", lambda k, c: (_roof(k), hooked(k, 200, 112, 1.1, 0.10))),
        ("4  open over her head (1.2, 3.3)", "handle_grip", lambda k, c: open_side(k, 210, 330, -math.pi / 2 + 0.12, 1.0)),
        ("5  the shield (3.1)", "handle_grip + palm on the shaft", lambda k, c: (open_side(k, 70, 230, -0.08, 1.0), _palm(k, 150, 222))),
        ("6  the raps on the bonnet (3.4)", "handle_grip", lambda k, c: (_bonnet(k), furled(k, 70, 150, 0.55, 1.1))),
    ]
    for i, (t, job, f) in enumerate(states):
        col, row = i % 3, i // 3
        p = panel(540, 400, f)
        x0, y0 = 30 + col * 550, 570 + row * 470
        c.set_source_surface(p, x0, y0); c.paint()
        label(c, t, x0 + 270, y0 + 424, 15)
        label(c, "hand: " + job, x0 + 270, y0 + 446, 13, False)

    def phases(k, c):
        for i, u in enumerate((0.0, 0.10, 0.45, 0.80, 1.0, 1.08)):
            opening(k, 70 + i * 270, 330, -math.pi / 2 + 0.10, 0.82, u)
    p = panel(1640, 400, phases); c.set_source_surface(p, 30, 1520); c.paint()
    for i, t in enumerate(("furled", "strap off, cloth loose", "ribs half out", "nearly open", "open", "the pop: past, then back")):
        label(c, t, 30 + 70 + i * 270 + 60, 1944, 13)
    label(c, "7  opening (1.2, the 0:01 pop), side on: six keys", W / 2, 1968, 15)

    def inside(k, c):
        open_inside(k, 220, 190, 150, 2, grip=(60, 360), s=0.9)
        chair_back(k, 640, 40, 0.9)
        on_chair(k, 640, 40, 0.9, 0.3, 3)
    p = panel(1000, 420, inside); c.set_source_surface(p, 30, 1990); c.paint()
    label(c, "8  inside: the board held out (5.7)", 30 + 220, 2436, 15)
    label(c, "9  on the chair, dripping (7.5)", 30 + 640, 2436, 15)
    rules = ["Rules", "- the one red is the yarn on the neck", "  and the board's threads", "- the duck faces the way the shaft",
             "  points; the beak is the hook", "- the hand is the canon's handle_grip", "  in her black glove", "- the board: drawings, no words"]
    for i, r in enumerate(rules):
        c.select_font_face("Inter", 0, 1 if i == 0 else 0); c.set_font_size(16); c.set_source_rgb(*INK)
        c.move_to(1070, 2010 + i * 26); c.show_text(r)
    S.write_to_png(out)


def _roof(k):
    c = k.c
    cut(k, [(0, 112), (540, 112), (540, 132), (0, 132)], (0.30, 0.30, 0.33), shadow=False, lw=2.2)
    cut(k, [(0, 132), (540, 132), (540, 400), (0, 400)], (0.52, 0.52, 0.55), shadow=False, lw=2.0)
    c.set_source_rgb(0.40, 0.40, 0.44); c.set_line_width(2)
    for y in range(150, 400, 22):
        c.new_path(); c.move_to(0, y); c.line_to(540, y); c.stroke()


def _bonnet(k):
    c = k.c
    c.new_path(); c.move_to(0, 330); c.curve_to(120, 250, 360, 230, 540, 250); c.line_to(540, 400); c.line_to(0, 400); c.close_path()
    c.set_source_rgb(0.18, 0.18, 0.21); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
    c.set_source_rgba(0.9, 0.9, 0.95, 0.7); c.set_line_width(2.0); c.new_path(); c.move_to(120, 300); c.curve_to(240, 262, 380, 256, 500, 262); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(3); c.set_line_cap(1)
    for dx in (0, 14):
        c.new_path(); c.move_to(300 + dx, 236); c.line_to(306 + dx, 222); c.stroke()
    c.set_line_cap(0)


def _palm(k, x, y):
    import hands_ps as hp
    old = hp.GLOVE[0]; hp.GLOVE[0] = {"shade": (0.30, 0.30, 0.34), "shine": True}
    try:
        hp.draw(k, "palm", x, y, 26, GLOVE_C, (0.0, -1.0), 1)
    finally:
        hp.GLOVE[0] = old


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "../office-noir-5"
    sheet(d + "/uptimez-umbrella-on5-v1-sheet.png")  # v1, kept as built
    print("ok")
