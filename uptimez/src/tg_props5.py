"""Raises for Everyone v5: the turkey's three states and the flying leg (joke A; plan step 4, prop sheet first).

The turkey is tg_set.turkey (v4's drawing, unchanged). legs=2 and legs=1 are v4's own (1: the screen-right leg is a
stump, as after v4's tear). legs=0 is new: tg_set.turkey always draws the screen-left leg, so here that one call to
don_tg.turkey_leg is swapped, for this drawing only, for the same stump tg_set draws on the right. The leg is
don_tg.turkey_leg, the film's one leg prop, at the size tg_set's turkey carries it (0.55) while it flies, and at
Don's hand size (1.0) once he holds it: v4 draws the held leg at 1.0, so the catch scales it in over the catch.

In joke A the screen-right leg (toward Don) jumps off at the slap: legs 2 -> 1 at 0.15 s; v4's tear at 17 s then
takes the screen-left one: 1 -> 0."""
import math

import cairo

import don_tg as dt
import kit
import tg_set as ts

LEG_ON_TURKEY = (46, -34, 1.0, 20)      # tg_set.turkey's screen-right leg: dx, dy, scale, angle (x s)
LEG_SIZE = 1.0                          # Tomas 13 Dec (a): one leg, one size: the leg on the turkey is Don's held leg's
#                                         size (v4 drew 0.55 on the turkey and 1.0 in his hand: a jump at the catch)


def turkey(k, x, y, legs=2, s=1.0, seed=0, base=None):
    """base: the turkey drawer to wrap (default tg_set.turkey; a film that has its own wrap passes it).
    Its legs are drawn at LEG_SIZE (tg_set.turkey's 0.55 swapped in its one call to don_tg.turkey_leg)."""
    base = base or ts.turkey
    leg_v4 = dt.turkey_leg

    def sized(k_, lx, ly, ls, ang, bites, sd):
        return leg_v4(k_, lx, ly, LEG_SIZE * s if abs(ls - 0.55 * s) < 1e-6 else ls, ang, bites, sd)
    dt.turkey_leg = sized
    try:
        return _turkey(k, x, y, legs, s, seed, base)
    finally:
        dt.turkey_leg = leg_v4


def _turkey(k, x, y, legs, s, seed, base):
    if legs >= 1:
        return base(k, x, y, legs, s, seed)
    leg0 = dt.turkey_leg
    n = [0]

    def no_left(k_, lx, ly, ls, ang, bites, sd):
        n[0] += 1
        if n[0] == 1:                               # the screen-left leg: its stump, as tg_set draws the right one's
            kit.ellipse(k_, x - 36 * s, y - 22 * s, 8 * s, 7 * s, (0.95, 0.83, 0.68), seed + 8, shadow=False, lw=1.6)
            return None
        return leg0(k_, lx, ly, ls, ang, bites, sd)
    dt.turkey_leg = no_left
    try:
        return base(k, x, y, 1, s, seed)           # 1: the right stump; the left one drawn above
    finally:
        dt.turkey_leg = leg0


def leg_start(x, y, s=1.0):
    """Where the screen-right leg sits on the turkey: (x, y, scale, angle)."""
    dx, dy, ls, ang = LEG_ON_TURKEY
    return x + dx * s, y + dy * s, ls * s, ang


def flying_leg(k, t, p0, p1, apex_h=150.0, spins=1.25, s1=1.0, at=None):
    """The leg on a ballistic arc from p0 = (x, y, scale, angle) to p1 = (x, y, scale, angle), t in 0..1: rising,
    spinning, then easing into the catch's angle and scale over the last 30 %."""
    x0, y0, sc0, a0 = p0
    x1, y1, sc1, a1 = p1
    x = x0 + (x1 - x0) * t
    y = y0 + (y1 - y0) * t - 4 * apex_h * t * (1 - t)
    if at is not None:                                    # the caller's own path (tg_a5 A1: x eased out)
        x, y = at
    settle = max(0.0, (t - 0.7) / 0.3)
    spin = a0 + 360 * spins * min(t / 0.7, 1.0)
    ang = spin + (a1 + 360 * round((spin - a1) / 360) - spin) * settle
    sc = sc0 + (sc1 - sc0) * settle * settle
    dt.turkey_leg(k, x, y, sc, ang, 0, 4500)
    return x, y


# ---------------------------------------------------------------------------------------------------- the tablecloth
# Tomas 13 Dec ("uzdengiam staltiese stala ... sventine", the sheet first): a festive cloth to the floor, so Don's legs
# no longer show under the table as a box. Warm cream, a hem band of the garland's leaves (tg_set.LEAVES,
# pam_tg.maple_leaf) and, woven between them, small UptimeZ pulse marks (brand.mark, no words: a pattern, not a sign,
# so G3 does not apply to it). It replaces v4's modesty panel and runner; the table's top, its rim and the props are
# v4's, in v4's order.
CLOTH = (0.97, 0.92, 0.80)
CLOTH_SHADE = (0.86, 0.79, 0.64)
HEM_BAND = (0.52, 0.21, 0.12)           # a deep cranberry: the garland's gold and orange leaves read on it
CLOTH_BOTTOM = 806                      # past Don's feet (tg_sb.DON_FEET 786): nothing of the legs shows


# v2 (Tomas 13 Dec, "improve" on the outside review): folds fewer and uneven, a soft irregular hem, a contact shadow
# under the tabletop's edge, the leaves 10 % quieter (the marks keep their contrast: at feed size they are already
# only dots). Fixed numbers, no randomness: the cloth is the same drawing in every shot and at every scale.
FOLDS = [(0.07, 0.58, 1.6, 0.55), (0.21, 0.86, -2.4, 0.40), (0.34, 0.47, 1.0, 0.50), (0.52, 0.93, -1.6, 0.45),
         (0.66, 0.62, 2.6, 0.35), (0.79, 0.80, -1.0, 0.50), (0.93, 0.52, 1.8, 0.40)]   # x along the cloth, length
#                                                                                   (of the drop), sway, opacity
HEM_WAVE = [(0.0, 0.0), (0.09, 3.5), (0.17, 1.0), (0.30, 5.0), (0.41, 2.0), (0.50, 4.0), (0.62, 0.5), (0.71, 4.5),
            (0.83, 1.5), (0.91, 3.0), (1.0, 1.0)]                                  # x, how far the hem hangs down


def _hem(x0, x1, bot):
    """The hem's points right to left: a smooth interpolation through HEM_WAVE (soft, asymmetric)."""
    pts = []
    for i in range(41):
        u = 1 - i / 40.0
        for (ua, da), (ub, db) in zip(HEM_WAVE, HEM_WAVE[1:]):
            if ua <= u <= ub:
                v = (u - ua) / (ub - ua)
                v = v * v * (3 - 2 * v)
                pts.append((x0 + (x1 - x0) * u, bot + da + (db - da) * v))
                break
    return pts


def _cloth(k, t0):
    import pam_tg as pt
    import brand
    from kit import INK
    c = k.c
    x0, x1 = ts.TABLE_X0 - 6, ts.TABLE_X1 + 6
    top, bot = t0 + 14, CLOTH_BOTTOM
    kit.cut(k, [(x0, top), (x1, top)] + _hem(x0, x1, bot), CLOTH, lw=2.2)
    c.save()
    g = cairo.LinearGradient(0, top, 0, top + 16)                # the contact shadow under the tabletop's edge
    g.add_color_stop_rgba(0, 0.25, 0.16, 0.08, 0.11)
    g.add_color_stop_rgba(1, 0.25, 0.16, 0.08, 0.0)
    c.set_source(g); c.rectangle(x0 + 1, top + 1, x1 - x0 - 2, 16); c.fill()
    c.set_line_width(2.2); c.set_line_cap(1)
    drop = bot - 52 - (top + 20)
    for fx, ln, sway, op in FOLDS:                               # folds: uneven, of different lengths, curved
        gx = x0 + (x1 - x0) * fx
        y0, y1 = top + 20, top + 20 + drop * ln
        c.set_source_rgba(*CLOTH_SHADE, op)
        c.move_to(gx, y0); c.curve_to(gx + sway * 2, y0 + (y1 - y0) * 0.35, gx - sway, y0 + (y1 - y0) * 0.7,
                                      gx + sway * 1.5, y1)
        c.stroke()
    by0, by1 = bot - 46, bot - 12                                # the hem band
    c.set_source_rgb(*HEM_BAND); c.rectangle(x0 + 1, by0, x1 - x0 - 2, by1 - by0); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(1.6)
    for y in (by0, by1):
        c.move_to(x0 + 1, y); c.line_to(x1 - 1, y); c.stroke()
    step = 46
    for j, x in enumerate(range(x0 + 24, x1 - 10, step)):
        cy = (by0 + by1) / 2
        if j % 2 == 0:                                           # a leaf of the garland, 10 % toward the band
            pt.maple_leaf(c, x, cy + 1, 11, math.pi + (0.35 if j % 4 == 0 else -0.35))
            lc = ts.LEAVES[(j // 2) % 2]
            c.set_source_rgb(*[a + (b - a) * 0.10 for a, b in zip(lc, HEM_BAND)]); c.fill_preserve()
            c.set_source_rgba(*INK, 0.85); c.set_line_width(1.2); c.stroke()
        else:                                                    # the company's mark, woven in
            brand.mark(c, x - 8, cy - 8, 16, zzz=False)
    c.restore()


def cloth_table(k, legs=2, form_at=None, props=True):
    """tg_set.table with the festive cloth in place of the modesty panel and the runner."""
    t0 = ts.TABLE_TOP
    kit.cut(k, [(ts.TABLE_X0 + 10, t0), (ts.TABLE_X1 - 10, t0), (ts.TABLE_X1, t0 + 18), (ts.TABLE_X0, t0 + 18)],
            ts.WOOD, lw=2.2)
    _cloth(k, t0)
    if props:
        ts.pumpkin(k, ts.TABLE_X0 + 40, t0 + 8, 1.0, 980)
        ts.pumpkin(k, ts.TABLE_X1 - 40, t0 + 8, 0.85, 981)
        ts.tub(k, 250, t0 + 10, "MASH", (0.96, 0.92, 0.78), 982)
        ts.tub(k, 330, t0 + 10, "STUFFING", (0.70, 0.52, 0.32), 983)
        ts.turkey(k, ts.POS["turkey"], t0 + 12, legs, 1.0, 984)
    if form_at:
        ts.form_flat(k, form_at[0], form_at[1] if len(form_at) > 1 else t0 + 8)



# ---------------------------------------------------------------------------------------------------- Don's note
# O4 (Tomas 13 Dec: "renkames O4", the outside review: "the top slip as Don's personal note, not part of the form"):
# no bubble in joke A; Don's line is a yellow sticky note in his hand-lettering stuck on the form, so the joke
# reads on mute too: the note promises a raise, the form under it says the opposite. A prop in the world (on the
# form on the table, and in the form inserts), not a speech card. Text in Comic Relief, his hand.
NOTE = (1.0, 0.90, 0.36)
NOTE_SHADE = (0.93, 0.78, 0.22)
NOTE_LINES = ("Raises for", "everyone!", "Sign here. \u2014Don")


def sticky_note(k, x, y, size=150.0, ang=0.10, text=True):
    """The note, centred at (x, y), size wide, turned ang; its bottom-right corner curls up."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang)
    h = size / 2.0
    c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(-h + 4, -h + 5, size, size); c.fill()
    c.move_to(-h, -h); c.line_to(h, -h); c.line_to(h, h - 22 * size / 150); c.line_to(h - 22 * size / 150, h)
    c.line_to(-h, h); c.close_path()
    c.set_source_rgb(*NOTE); c.fill_preserve()
    c.set_source_rgb(0.16, 0.11, 0.09); c.set_line_width(2.0 * size / 150); c.stroke()
    c.move_to(h, h - 22 * size / 150); c.line_to(h - 22 * size / 150, h - 18 * size / 150)
    c.line_to(h - 22 * size / 150, h); c.close_path()
    c.set_source_rgb(*NOTE_SHADE); c.fill_preserve()
    c.set_source_rgb(0.16, 0.11, 0.09); c.stroke()
    c.set_source_rgba(0.93, 0.78, 0.22, 0.6); c.rectangle(-h + 2, -h + 2, size - 4, 14 * size / 150); c.fill()
    if text:
        import cairo as _c
        c.select_font_face("Comic Relief", _c.FONT_SLANT_NORMAL, _c.FONT_WEIGHT_BOLD)
        for i, (ln, fs) in enumerate(zip(NOTE_LINES, (25, 25, 17))):
            f = fs * size / 150
            c.set_font_size(f)
            e = c.text_extents(ln)
            c.move_to(-e.x_advance / 2 - e.x_bearing, -h + (40 + i * 33) * size / 150)
            c.set_source_rgb(0.12, 0.16, 0.42); c.show_text(ln)
        c.set_source_rgb(0.12, 0.16, 0.42); c.set_line_width(2.2 * size / 150)   # his underline under the promise
        c.move_to(-48 * size / 150, -h + 80 * size / 150)
        c.curve_to(-15 * size / 150, -h + 84 * size / 150, 20 * size / 150, -h + 77 * size / 150,
                   50 * size / 150, -h + 82 * size / 150)
        c.stroke()
    c.restore()


NOTE_ON_INSERT = (352.0, 628.0, 140.0, 0.08)     # dead zones (13 Dec): under s2's push (x1.3 on the signature) it ran
#                                                  into the rail and the bottom quarter; now its corner stays at 425, 702 before the push
NOTE_ON_INSERT_V4B = (378.0, 652.0, 165.0, 0.08)     # in the form's empty space right, over the signature line: inside the safe area (under the app's top bar), clear of the form's words


NOTE_ON_SIGNED = (426.0, 668.0, 72.0, 0.10)      # dead zones (13 Dec): its bottom over y 720 before; now to ~715      # s11b (13 Dec review P0, Tomas "improve"): the stamp is the last word;
#                                                  the note smaller, down in the form's bottom-right corner, clear of
#                                                  the robot's signature and the stamp (v4's place, unchanged)
NOTE_NOW = [NOTE_ON_INSERT]                       # tg_anim5 switches it per panel
NOTE_POP = [None]                                 # s2 (Tomas 13 Dec, A+C): seconds since the note began to pop on;
#                                                   None: there; < 0: not yet


def form_insert(k, t, base=None):
    """tg_sb.form_insert with Don's note on it (where NOTE_NOW says)."""
    import tg_sb as sb
    (base or sb.form_insert)(k, t)
    x, y, size, ang = NOTE_NOW[0]
    p = NOTE_POP[0]
    if p is not None:
        if p < 0:
            return
        import anim
        sc = max(0.02, anim.back_out(min(1.0, p / 0.22), 2.4))         # slapped on: a pop with a little overshoot
        size, ang = size * sc, ang + 0.25 * (1.0 - min(1.0, p / 0.22))
    sticky_note(k, x, y, size, ang)


def form_flat(k, x, y, s=1.0, ang=-0.1, base=None):
    """tg_set.form_flat with the note's yellow square on its corner (seen from Don's table, at the same angle)."""
    (base or ts.form_flat)(k, x, y, s, ang)
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s * 0.42)
    c.translate(14, -18); c.rotate(0.12)
    c.set_source_rgb(*NOTE); c.rectangle(-11, -11, 22, 22); c.fill_preserve()
    c.set_source_rgb(0.16, 0.11, 0.09); c.set_line_width(1.6); c.stroke()
    c.restore()


# ---------------------------------------------------------------------------------------------------- the signing
# Tomas 13 Dec ("pabaigoje robot turi pasirasyti su savo hand is kanono"): v4's steel hand with the pen (a box, an
# ellipse and a stick, tg_sb.signed_form) becomes the canon's: row pinch (pen; v9.1, canon_hands.pinch), in an insert
# with the forearm from the frame's edge (rows tap_insert / rules l.142: the stub runs out of the nearest edge). The
# robot's skin is its steel (waiter_kit's arms pass STEEL_DARK as skin). The pen starts at the contact point and runs
# away from the hand (v9.1), so forearm, hand and pen are one line from the right edge to the signature. tg_sb is not
# edited: tg_v5 swaps tg_sb.signed_form for signed_form() here.
SIGN_D = (-0.96, 0.28)             # the forearm in from the right edge, nearly level: under the form's words, never across them
SIGN_W = 64.0                       # the hand's width in the insert
PEN_L = 74.0                        # the pen, contact point to tip
PEN = (0.12, 0.20, 0.55)            # the signature's ink


def _steel_forearm(c, hx, hy, d, w):
    import robot_tg as rt
    bx, by = hx - d[0] * 0.30 * w, hy - d[1] * 0.30 * w
    ex, ey = hx - d[0] * 900, hy - d[1] * 900                  # far out of the frame
    for col, lw in ((kit.INK, 0.58 * w + 5), (rt.w.STEEL, 0.58 * w)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1)
        c.move_to(bx, by); c.line_to(ex, ey); c.stroke()
    cx, cy = hx - d[0] * 1.05 * w, hy - d[1] * 1.05 * w        # a steel cuff ring: the wrist joint
    for col, lw in ((kit.INK, 0.74 * w + 5), (rt.w.STEEL_DARK, 0.74 * w)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(0)
        c.move_to(cx - d[0] * 7, cy - d[1] * 7); c.line_to(cx + d[0] * 7, cy + d[1] * 7); c.stroke()


def signing_hand(k, tip, out=0.0):
    """The robot's hand writing with its pen tip at `tip` (form-local units); out 0..1 pulls it back up the forearm's
    line, off the frame."""
    import canon_hands as ch
    import robot_tg as rt
    c = k.c
    d = SIGN_D
    tx, ty = tip[0] - d[0] * out * 520, tip[1] - d[1] * out * 520
    rim = __import__("hands_v9_pinch").RIM_X
    px, py = tx - d[0] * PEN_L, ty - d[1] * PEN_L                 # the contact point
    hx, hy = px - d[0] * rim * SIGN_W, py - d[1] * rim * SIGN_W   # the hand
    _steel_forearm(c, hx, hy, d, SIGN_W)
    for col, lw in ((kit.INK, 9.0), (PEN, 5.5)):                  # the pen: contact point to tip, away from the hand
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1)
        c.move_to(px, py); c.line_to(tx - d[0] * 6, ty - d[1] * 6); c.stroke()
    c.set_source_rgb(*kit.INK); c.move_to(tx, ty)                 # its tip
    c.line_to(tx - d[0] * 12 + d[1] * 4, ty - d[1] * 12 - d[0] * 4); c.line_to(tx - d[0] * 12 - d[1] * 4, ty - d[1] * 12 + d[0] * 4)
    c.close_path(); c.fill()
    ch.pinch(k, hx, hy, SIGN_W, rt.w.STEEL_DARK, d, 1, pose="grip")


def signed_form(k, t):
    """tg_sb.signed_form (v2 11b) with the canon's hand: the form (with Don's note), the robot's squiggle, the hand with
    the pen on its end until it leaves, then the stamp."""
    import math as m
    import anim
    import tg_sb as sb
    c = k.c
    sb.form_insert(k, t)
    prog = sb.u(t, 32.55, 0.65)
    c.save(); c.translate(270, 470); c.rotate(-0.06)
    pts = []
    for i in range(int(60 * prog) + 1):
        a = i / 60.0
        pts.append((-120 + 240 * a, 186 - 14 * m.sin(a * 19) - 6 * m.sin(a * 41)))
    if len(pts) > 1:
        c.set_source_rgb(*PEN); c.set_line_width(4); c.set_line_cap(1); c.set_line_join(1)
        c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
        c.stroke()
    if t < 33.6:                                          # the hand writes, then leaves up its forearm's line
        out = 0.0 if t < 33.3 else min(1.0, (t - 33.3) / 0.3) ** 2
        signing_hand(k, pts[-1], out)
    if t >= 33.4:                                         # the stamp slams down (v4)
        sc = max(0.02, anim.back_out(sb.u(t, 33.4, 0.18), 2.2))
        c.save(); c.translate(30, 112); c.rotate(-0.16); c.scale(sc * (1 + 0.6 * (1 - min(1, sc))), sc)
        c.set_source_rgb(0.85, 0.12, 0.12); c.set_line_width(7)
        c.rectangle(-150, -46, 300, 92); c.stroke()
        c.set_line_width(2.5); c.rectangle(-140, -36, 280, 72); c.stroke()
        kit.text(k, "100% SATISFACTION", 0, 9, 24, (0.85, 0.12, 0.12), font="Inter", bold=True)
        c.restore()
    c.restore()
