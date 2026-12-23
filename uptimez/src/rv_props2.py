"""Approved. (E16): props v2, 14 Dec. The outside props review (6.5/10) and Tomas's "proceed kaip geriau": picks
A (chair) / B (paper under the leg) / A+A' (report) / A in Daddy's Home's look (invoice) / A (screens) / the machine
with its own dial / B steam. Locked: tape, throne, REVIEW tag, mug, the machine's design, the robot.

Everything here is NEW and opt-in: rv_props is not changed except one keyword with an unchanged default
(screen(pad=1.55)), so board v3 draws byte-identically. Each prop answers one line of the review's gate:

  chair(k, x, feet, s, state)          neutral / tilt / fixed. The back right leg is 9 short; tilt rocks the chair about
                                       the planted left foot (it never slides); fixed stands it on the paper wedge.
  wedge(k, x, floor, s)                four layers of folded paper, a wedge, dented where the foot presses.
  report(k, x, y, s, u)                ONE strip, the same width in every state: u 0 folded stack, 0.25 opening,
                                       0.5 half-open, 0.8 extended, 1.0 resting (flat on the floor).
  invoice(k, x, y, s)                  Daddy's Home's sheet (paper, INVOICE, the red $80) with E16's REPAIR line and
                                       the UNPAID stamp, both smaller, the stamp inside the paper.
  machine(k, x, base, s, needle, t)    dh_props.coffee_machine("ok") unchanged, its own steam masked; the colour zones
                                       and the needle drawn on ITS dial (same centre, same radius 13), one fixed hub.
  steam(k, x, y, s, t)                 The Onboarding's steam (on_film.steam): three wavy lines, lengths and opacity
                                       differing, rising and fading, starting at (x, y).
"""
import math
import cairo
import kit
import rv_props as rp

INK = kit.INK
PAPER = rp.PAPER
PAPER_SHADE = (0.92, 0.89, 0.80)
DH_PAPER, DH_RED = (0.99, 0.98, 0.94), (0.80, 0.12, 0.12)

SHORT = 9.0                     # how much shorter the back right leg is (chair units)
FOOT_L, FOOT_R = (-38.0, 0.0), (38.0, 0.0)
TILT = math.atan2(SHORT, FOOT_R[0] - FOOT_L[0])          # the angle that puts the short foot on the floor
WEDGE_H = 9.0                   # the paper's height under the foot once pressed (= SHORT: the chair stands level)


def _line(c, pts, w, col):
    c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(1.4)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]


def _limb(c, a, b, w, col):
    """a steel tube with an ink edge: ink first, then the colour inside, so every tube has the same outline."""
    c.set_line_cap(1)
    c.set_source_rgb(*INK); c.set_line_width(w + 2.6); c.move_to(*a); c.line_to(*b); c.stroke()
    c.set_source_rgb(*col); c.set_line_width(w); c.move_to(*a); c.line_to(*b); c.stroke()


def chair_feet(state):
    """The two front feet in chair units after the state's rotation: what the gate measures."""
    fl, fr = FOOT_L, (FOOT_R[0], -SHORT)
    if state == "tilt":
        px, py = FOOT_L
        ca, sa = math.cos(TILT), math.sin(TILT)
        rx, ry = fr[0] - px, fr[1] - py
        fr = (px + rx * ca - ry * sa, py + rx * sa + ry * ca)
    return fl, fr


FOOT_SHADOWS = [False]   # opt-in (E16, 20 Dec, Tomas: "po senio kėde turi būti šešėlis"): a contact shadow under each foot


def _foot_shadows(k, state):
    """one soft brown shadow under each of the four feet, on the floor (not turned with a tilt); a foot off the floor
    (the short leg, neutral) gets a lighter, wider one."""
    c = k.c
    import rv_set_bp as S_
    shade = getattr(S_.R.bs, "SHADE", (0.10, 0.08, 0.10)) if hasattr(S_.R, "bs") else (0.10, 0.08, 0.10)
    for fx, off in ((-30, 0.0), (30, 0.0), (FOOT_L[0], 0.0), (FOOT_R[0], SHORT if state == "neutral" else 0.0)):
        c.save(); c.translate(fx + 2, 1.5); c.scale(13 + off * 0.6, 3.6 + off * 0.2)
        c.set_source_rgba(*shade, 0.34 if off == 0 else 0.18); c.arc(0, 0, 1, 0, 2 * math.pi); c.fill()
        c.restore()


def chair(k, x, feet, s=1.0, state="neutral"):
    """Father's folding chair ("Executive."), front view. The X braces are the front legs, joined by one bolt where they
    cross; the right one ends SHORT above the floor (neutral), rests on the floor with the whole chair rocked about the
    left foot (tilt), or stands on the paper wedge (fixed)."""
    c = k.c
    c.save(); c.translate(x, feet); c.scale(s, s)
    if FOOT_SHADOWS[0]:
        _foot_shadows(k, state)
    if state == "tilt":
        c.translate(*FOOT_L); c.rotate(TILT); c.translate(-FOOT_L[0], -FOOT_L[1])
    for lx in (-30, 30):                                     # the back legs rise into the back frame
        _limb(c, (lx, 0), (lx * 0.9, -150), 5.0, rp.STEEL_DARK)
    kit.cut(k, [(-31, -154), (31, -154), (29, -120), (-29, -120)], rp.SEAT, lw=2.2)        # the back panel
    _limb(c, (FOOT_L[0], 0), (34, -70), 4.6, rp.STEEL)                                       # the X: the left brace
    _limb(c, (FOOT_R[0], -SHORT), (-34, -70), 4.6, rp.STEEL)                                 # the right one, short
    bx, by = 0.0, -35.0 - SHORT * 0.47                       # where the braces cross (the short one moves it a little)
    c.set_source_rgb(0.80, 0.81, 0.83); c.arc(bx, by, 4.2, 0, 2 * math.pi); c.fill()      # the bolt
    c.set_source_rgb(*INK); c.set_line_width(1.6); c.arc(bx, by, 4.2, 0, 2 * math.pi); c.stroke()
    c.arc(bx, by, 1.2, 0, 2 * math.pi); c.fill()
    for fx, fy in (FOOT_L, (FOOT_R[0], -SHORT)):             # rubber feet: where the chair meets the floor
        kit.cut(k, [(fx - 6, fy - 3), (fx + 6, fy - 3), (fx + 6, fy), (fx - 6, fy)], (0.16, 0.16, 0.18), lw=1.2,
                shadow=False)
    kit.cut(k, [(-41, -76), (41, -76), (37, -62), (-37, -62)], rp.SEAT, lw=2.2)               # the seat
    for ex in (-34, 34):                                     # the seat rides on the braces: two small rivets
        c.set_source_rgb(*INK); c.arc(ex, -66, 1.6, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(2); c.move_to(-30, -73); c.line_to(10, -73); c.stroke()
    c.restore()
    if state == "fixed":
        wedge(k, x + FOOT_R[0] * s, feet, s)


def wedge(k, x, floor, s=1.0):
    """A sheet folded four times into a wedge: thick (11) at the fold on the left, thin (5) at the right, its top
    pressed flat to WEDGE_H over the 14 units under the foot at x. Four layer lines show the folds."""
    c = k.c
    c.save(); c.translate(x, floor); c.scale(s, s)
    L, R = -16.0, 18.0
    def top(u):                                             # the unpressed top, thick to thin
        return 11.0 + (5.0 - 11.0) * (u - L) / (R - L)
    xs = [L + (R - L) * i / 24 for i in range(25)]
    pts = []
    for u in xs:
        h = top(u)
        if abs(u) <= 7.0:
            h = WEDGE_H                                     # pressed under the foot
        pts.append((u, -h))
    outline = [(L, 0.0)] + pts + [(R, 0.0)]
    kit.cut(k, outline, PAPER, lw=1.6, shadow=False)
    c.set_source_rgba(*INK, 0.45); c.set_line_width(0.9)
    for f in (0.25, 0.5, 0.75):                              # the layers
        c.move_to(L + 2, 0); [c.line_to(u, -h * f) for (u, h) in [(p[0], -p[1]) for p in pts]]; c.stroke()
    c.set_source_rgba(*INK, 0.6); c.set_line_width(1.1)      # the folded edge on the left: a soft crease
    c.move_to(L + 2.5, -1.0); c.curve_to(L + 0.6, -3.5, L + 0.6, -7.5, L + 2.5, -10.0); c.stroke()
    c.restore()


# ---- the report ----------------------------------------------------------------------------------------------------
N_PANELS, PANEL, WIDTH, DROP, R_CORNER = 12, 26.0, 36.0, 130.0, 0.0   # DROP = 5 panels: a fold on the floor


def _path(d):
    """The point and direction at arc length d along hand -> down -> round the corner -> along the floor (+x)."""
    v = DROP - R_CORNER
    if d <= v:
        return (0.0, d), (0.0, 1.0)
    q = math.pi / 2 * R_CORNER
    if d <= v + q:
        a = (d - v) / R_CORNER                               # 0 .. pi/2
        cx, cy = R_CORNER, v
        return (cx - R_CORNER * math.cos(a), cy + R_CORNER * math.sin(a)), (math.sin(a), math.cos(a))
    return (R_CORNER + d - v - q, DROP), (1.0, 0.0)


def report(k, x, y, s=1.0, u=0.0):
    """u 0: the folded stack in the hand at (x, y); 1: all twelve panels out, the last ones flat on the floor. Every
    panel is WIDTH wide whatever u is; panels alternate paper and shade (the accordion), each with three type lines."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    out = int(round(max(0.0, min(1.0, u)) * N_PANELS))
    left = N_PANELS - out
    if left:                                                 # what is still folded: a stack in the hand
        h = 6 + left * 2.0
        kit.cut(k, [(-WIDTH / 2, -h), (WIDTH / 2, -h), (WIDTH / 2, 0), (-WIDTH / 2, 0)], PAPER, lw=2.0)
        c.set_source_rgba(*INK, 0.45); c.set_line_width(0.9)
        for i in range(1, left):
            c.move_to(-WIDTH / 2, -h + 6 + i * 2.0); c.line_to(WIDTH / 2, -h + 6 + i * 2.0); c.stroke()
        c.set_source_rgba(*INK, 0.5); c.set_line_width(1.1)
        for j in range(3):                                   # the top panel's type
            c.move_to(-12, -h + 2.2 + j * 1.6); c.line_to(12 - 6 * (j == 2), -h + 2.2 + j * 1.6)
        c.stroke()
    hang = int(round(DROP / PANEL))                           # panels that hang (a fold lands exactly on the floor)
    lift = 0.0 if u >= 1.0 else 3.0                           # resting: the accordion has settled flat
    for i in range(out):
        if i < hang:                                          # hanging, face on: WIDTH wide, three type lines
            y0, y1 = i * PANEL, (i + 1) * PANEL
            kit.cut(k, [(-WIDTH / 2, y0), (WIDTH / 2, y0), (WIDTH / 2, y1), (-WIDTH / 2, y1)],
                    PAPER if i % 2 == 0 else PAPER_SHADE, lw=2.0, shadow=False)
            c.set_source_rgba(*INK, 0.42); c.set_line_width(1.0)
            for f in (0.3, 0.5, 0.7):
                yy = y0 + PANEL * f
                c.move_to(-WIDTH / 2 + 6, yy); c.line_to(WIDTH / 2 - 10, yy); c.stroke()
        else:                                                 # on the floor: the same strip lying flat, seen from
            j = i - hang                                      # above at a low angle (WIDTH foreshortened to 12)
            x0, x1 = -WIDTH / 2 + j * PANEL, -WIDTH / 2 + (j + 1) * PANEL
            h0 = lift if j % 2 else 0.0                       # the folds lift a little until it rests
            h1 = 0.0 if j % 2 else lift
            kit.cut(k, [(x0, DROP - h0), (x1, DROP - h1), (x1 + 8, DROP - 12 - h1), (x0 + 8, DROP - 12 - h0)],
                    PAPER if i % 2 == 0 else PAPER_SHADE, lw=2.0, shadow=False)
    c.restore()


INVOICE_TEXT_W = [0.0]   # the widest line drawn (the gate compares it with the paper, 88)


# ---- the invoice ---------------------------------------------------------------------------------------------------
def invoice(k, x, y, s=1.0, ang=-0.05):
    """Daddy's Home's $80 sheet (dh_poses.visitor_invoice: the paper, INVOICE, the red $80) with E16's REPAIR line
    (15 % smaller than rv_props.invoice's) and its UNPAID stamp (13 % smaller, wholly inside the paper)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    kit.cut(k, [(-44, -58), (44, -58), (44, 58), (-44, 58)], DH_PAPER, lw=2.2)
    c.set_source_rgb(*INK)
    for txt, yy, fs, wt in (("INVOICE", -40, 12.0, 1), ("COFFEE MACHINE", -27, 7.6, 0), ("REPAIR", -18, 7.6, 0)):
        c.select_font_face(kit.FONT, 0, wt); c.set_font_size(fs)
        e = c.text_extents(txt); c.move_to(-e.x_advance / 2, yy); c.show_text(txt)
        INVOICE_TEXT_W[0] = max(INVOICE_TEXT_W[0], e.x_advance)
    c.select_font_face(kit.FONT, 0, 1)
    c.set_line_width(1); c.set_source_rgba(*INK, 0.40)
    for yy in (-10, -5):
        c.move_to(-30, yy); c.line_to(30, yy); c.stroke()
    c.set_source_rgb(*DH_RED); c.set_font_size(32); e = c.text_extents("$80")
    c.move_to(-e.x_advance / 2, 22); c.show_text("$80")
    c.save(); c.translate(0, 41); c.rotate(-0.18); c.scale(0.87, 0.87)           # the stamp, inside the paper
    c.set_source_rgb(*rp.RED); c.set_line_width(2.6); c.rectangle(-36, -11, 72, 22); c.stroke()
    c.set_font_size(15); e = c.text_extents("UNPAID"); c.move_to(-e.x_advance / 2, 6); c.show_text("UNPAID")
    c.restore()
    c.restore()


# ---- the machine ---------------------------------------------------------------------------------------------------
DIAL = (36.0, -108.0, 13.0)          # dh_props.coffee_machine's own gauge: centre and radius, machine units
NEEDLE = {"green": 0.12, "yellow": 0.40, "orange": 0.64, "red": 0.90}
NEEDLE_R = [0.80]     # the needle's length (x the dial's radius); E17 v6 sets 0.75 (21 Dec audit: its tip met the rim)
STEAM_FROM = (4.0, -168.0)           # the cups on top: where the machine's own steam starts (dh_props)


DIAL_V2 = [False]   # opt-in (night sheet review, 14 Dec: "the indicator brighter than the housing; red: a subtle red
                    # inside"): zones 40 % wider and 15 % more saturated, and in the red a red glow inside the face


def _sat(col, f):
    m = sum(col) / 3.0
    return tuple(min(1.0, max(0.0, m + (v - m) * f)) for v in col)


def machine(k, x, base, s=1.0, needle="green", t=0.0, steam_on=True):
    """The canon machine in its "ok" state, unchanged, with its built-in steam masked off (the steam is ours below);
    then the coloured zones and the needle on its OWN dial. The needle turns about the dial's centre; nothing else
    changes between needle states (the gate compares the masks)."""
    import dh_props as dhp
    c = k.c
    c.save()
    c.rectangle(x - 400, base - 168.5 * s, 800, 400 * s); c.clip()  # everything below the steam's start
    dhp.coffee_machine(k, x, base, s, state="ok", t=t)
    c.restore()
    cx, cy, r = x + DIAL[0] * s, base + DIAL[1] * s, DIAL[2] * s
    c.save()
    c.set_source_rgb(0.97, 0.96, 0.91); c.arc(cx, cy, r - 1.0 * s, 0, 2 * math.pi); c.fill()   # a clean face
    zones = [((0.20, 0.70, 0.30), 0.0, 0.3), ((0.95, 0.80, 0.15), 0.3, 0.55), ((0.95, 0.50, 0.12), 0.55, 0.78),
             ((0.86, 0.14, 0.14), 0.78, 1.0)]
    a0, a1 = math.pi * 0.85, math.pi * 2.15
    if DIAL_V2[0] and needle == "red":                       # the red: a glow inside the face, clipped to it
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, r)
        g.add_color_stop_rgba(0, 0.95, 0.18, 0.15, 0.0); g.add_color_stop_rgba(1, 0.95, 0.18, 0.15, 0.30)
        c.save(); c.arc(cx, cy, r - 1.0 * s, 0, 2 * math.pi); c.clip(); c.set_source(g); c.paint(); c.restore()
    for col, u0, u1 in zones:
        if DIAL_V2[0]:
            col = _sat(col, 1.15)
        c.set_source_rgb(*col); c.set_line_width((4.5 if DIAL_V2[0] else 3.2) * s)
        c.new_path(); c.arc(cx, cy, r * 0.70, a0 + (a1 - a0) * u0, a0 + (a1 - a0) * u1); c.stroke()
    a = a0 + (a1 - a0) * NEEDLE[needle]
    c.set_source_rgb(*INK); c.set_line_width(2.2 * s); c.set_line_cap(1)
    c.move_to(cx, cy); c.line_to(cx + math.cos(a) * r * NEEDLE_R[0], cy + math.sin(a) * r * NEEDLE_R[0]); c.stroke()
    c.set_line_cap(0); c.arc(cx, cy, 2.0 * s, 0, 2 * math.pi); c.fill()
    c.set_line_width(2.0); c.arc(cx, cy, r, 0, 2 * math.pi); c.stroke()                   # the rim, as before
    c.restore()
    if steam_on:
        steam(k, x + STEAM_FROM[0] * s, base + STEAM_FROM[1] * s, s, t)
    return (cx, cy)


def steam(k, x, y, s=1.0, t=0.0):
    """on_film.steam's three wavy lines, each its own length and opacity, rising from (x, y) and fading as they go."""
    c = k.c
    c.save()
    for j, (dx, ln, al) in enumerate(((-16, 70, 0.55), (0, 95, 0.75), (16, 60, 0.45))):
        ph = (t * 0.6 + j / 3) % 1.0
        n = 18
        prev = None
        for i in range(n + 1):
            v = i / n
            px = x + (dx + math.sin(v * 5 + t * 2 + j) * 6) * s
            py = y - (v * ln + ph * 10) * s
            if prev:
                c.set_source_rgba(1, 1, 1, al * (1 - v) * (1 - 0.4 * ph)); c.set_line_width(4.0 * s); c.set_line_cap(1)
                c.move_to(*prev); c.line_to(px, py); c.stroke()
            prev = (px, py)
    c.restore()
