"""SOFIA, "Office Noir 5: The Red Thread", v1 (29 Nov, Tomas "tvirtinu, daryk Sofia" after beat 01 v3).
Nothing in her rig changes: noir2_cast.sofia draws her (Noir 2's trench in the dream; coat=False is her own blazer,
awake). What Office Noir 5 adds, for the length of one call:
- GOLD HOOPS (Tomas, 29 Nov: gold is the dream's second accent: Sofia's hoops, Father's keys, Santa Don's trumpet):
  the pearl drop of sofia_ob is swapped for a hoop in mom_on5.GOLD (the accent key, so the grey pass keeps it gold),
  sofia_mf's size (HOOP_R) and its dark outline, swinging with `lag`;
- her lips grey in the dream (script: the one red is Mom's yarn; noir2's KEY red is not an accent key, so it goes grey);
- her hands through the canon (hands_v4.enable(phone="v4c")): the phone in 1.1/1.3 is phone_grip v4c.
Usage: o = sofia(k, x, feet, s, pose, face, look, coat=True, lag=0.0)    python3 sofia_on5.py [out_dir]"""
import contextlib
import math
import sys
import cairo
import kit
import hands_v4
import mom_on5 as m5
import noir2_cast as n2
import sofia_mf as sm
import sofia_ob as so
from kit import INK, Ctx, cut

HOOP_K = [0.88]                                            # v2 (board beat 04 review): the hoops 12 % smaller; v1 sheet: 1.0


def hoop(k, x, y, lgx=0.0, spark=0.0, seed=0):
    """A gold hoop hanging from the lobe at (x, y): a dark outline, the accent gold, a highlight; it swings with lgx."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(-lgx * 0.05)
    R = sm.HOOP_R * HOOP_K[0]
    cy = R + 1
    c.set_source_rgb(*INK); c.set_line_width(8.5); c.new_path(); c.arc(0, cy, R, 0, 2 * math.pi); c.stroke()
    G, GD, GH = m5.GOLD_NOW[0]
    c.set_source_rgb(*G); c.set_line_width(5.5); c.new_path(); c.arc(0, cy, R, 0, 2 * math.pi); c.stroke()
    c.set_source_rgb(*GH); c.set_line_width(2.0); c.new_path(); c.arc(0, cy, R, 1.15 * math.pi, 1.55 * math.pi); c.stroke()
    c.set_source_rgb(*GD); c.set_line_width(1.6); c.new_path(); c.arc(0, cy, R - 2.6, 0.2 * math.pi, 0.8 * math.pi); c.stroke()
    c.restore()


PEARLS = [False]                                          # Tomas 29 Nov: no pearls in Noir 5 (strand and bracelet); sheets v1-v2 keep them


@contextlib.contextmanager
def _hoops():
    old = (so.drop, so.strand, so.pearl)
    so.drop = hoop
    if not PEARLS[0]:
        so.strand = lambda *a, **kw: None
        so.pearl = lambda *a, **kw: None
    try:
        yield
    finally:
        so.drop, so.strand, so.pearl = old


LIPS5 = (0.22, 0.20, 0.22)                                 # v4 (Tomas "tvarkom", 29 Nov): dark graphite lips in the dream (#383438)
LIPS_DARK = [False]                                        # v4 on; v1-v3 sheets and the boards sent so far: off
GOWN = (0.09, 0.09, 0.11)
GOWN_EDGE = (0.42, 0.42, 0.46)


def _gown(k, bt, seed):
    """v4: the cabaret costume, drawn where her blazer is (her rig untouched): a long black gown, off the shoulders,
    a straight neckline, a fitted bodice and a waist seam, the skirt to the floor with a slit on one side; her arms bare."""
    c = k.c
    floor = -6
    cut(k, [(-40, bt + 20), (40, bt + 20), (36, bt + 96), (-36, bt + 96)], GOWN, shadow=False, lw=2.2)        # the bodice
    cut(k, [(-36, bt + 96), (36, bt + 96), (50, floor), (34, floor), (27, bt + 150), (24, floor), (-50, floor)],
        GOWN, shadow=False, lw=2.2)                                                                        # the skirt, the slit
    c.set_source_rgb(*GOWN_EDGE); c.set_line_width(1.6)
    c.move_to(-38, bt + 22); c.line_to(38, bt + 22); c.stroke()                                            # the neckline's edge
    c.move_to(-36, bt + 96); c.curve_to(-10, bt + 102, 10, bt + 102, 36, bt + 96); c.stroke()            # the waist seam
    c.move_to(-30, bt + 110); c.curve_to(-38, bt + 160, -42, bt + 200, -44, floor - 2); c.stroke()      # one fold


GOWN5 = [False]                                            # v5: the gown cut to a figure, satin, long gloves, her lips over her teeth
SATIN = (0.19, 0.19, 0.20)                                 # the satin's light (#303033)
LIPS55 = (0.21, 0.19, 0.21)                                # v5 graphite (#353136)
GLOVE5 = (0.08, 0.08, 0.09)
so.POSES["hip5"] = (-40, 80, 8, 0)                         # v5: the hand on the hip's edge, the elbow out


def _gown5(k, bt, seed):
    """v5: the gown cut to a figure, over the rig: a sweetheart neckline, the waist seam curved in, the skirt widening
    over the hips and flaring to the floor, the slit at the side; satin: a light band down one side and two folds."""
    c = k.c
    floor = -6
    c.new_path(); c.move_to(-40, bt + 26)
    c.curve_to(-26, bt + 14, -10, bt + 16, 0, bt + 26); c.curve_to(10, bt + 16, 26, bt + 14, 40, bt + 26)   # sweetheart
    c.curve_to(40, bt + 60, 32, bt + 84, 32, bt + 96)                                                   # in to the waist
    c.curve_to(46, bt + 118, 50, bt + 140, 52, bt + 170)                                                # out over the hip
    c.curve_to(56, floor - 40, 64, floor - 10, 66, floor)                                               # the flare
    c.line_to(40, floor); c.line_to(33, bt + 160); c.line_to(28, floor)                                 # the slit
    c.line_to(-66, floor); c.curve_to(-64, floor - 10, -56, floor - 40, -52, bt + 170)
    c.curve_to(-50, bt + 140, -46, bt + 118, -32, bt + 96); c.curve_to(-32, bt + 84, -40, bt + 60, -40, bt + 26)
    c.close_path()
    c.set_source_rgb(*GOWN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.new_path(); c.move_to(-30, bt + 30); c.curve_to(-36, bt + 60, -26, bt + 86, -26, bt + 98)       # the satin's light
    c.curve_to(-40, bt + 130, -46, bt + 170, -52, floor - 4); c.line_to(-40, floor - 4)
    c.curve_to(-36, bt + 170, -30, bt + 130, -20, bt + 98); c.curve_to(-20, bt + 86, -28, bt + 60, -24, bt + 30)
    c.close_path(); c.set_source_rgb(*SATIN); c.fill()
    c.set_source_rgb(*SATIN); c.set_line_width(1.6)
    for (x0, x1) in ((-4, -12), (14, 22)):                                                              # two folds
        c.move_to(x0, bt + 104); c.curve_to(x0 - 2, bt + 150, x1, bt + 190, x1, floor - 6); c.stroke()
    c.set_source_rgb(0.30, 0.30, 0.32); c.set_line_width(1.6)
    c.move_to(-32, bt + 96); c.curve_to(-10, bt + 102, 10, bt + 102, 32, bt + 96); c.stroke()          # the waist seam


GLOVE_HAND = [False]         # opt-in (the hands audit, 29 Nov): the glove ends in hands_ps's hand (glove mode), not a ball
GLOVE_SHAPE = ["quiet"]
GLOVE_SHADE = [(0.30, 0.30, 0.34)]     # the hand's shade inside the glove (Noir 5 grey gloves, 30 Nov: lighter)
GLOVE_RIM = [False]          # opt-in (the hall v2 cold test: the black gloves on the black gown read as "something held"):
                             # a satin rim along each glove's edges, so the arm reads against the dress


ARM_W = [1.0]                # opt-in width factor for the tapered arm (30 Nov test: "thin tubes")
GLOVE_FULL = [False]         # opt-in (Noir 5, 30 Nov): the glove from the shoulder, no bare upper arm
ARM_TAPER = [False]          # opt-in (Noir 5, 30 Nov): the gloved arm as one tapered shape with an elbow (rules: TAPER, ELBOW)


def _taper_arm(k, sx, sy, gx, gy, ex, ey, hx, hy, w, skin):
    """The bare upper arm into the long glove: each part one outline that narrows (shoulder w, elbow 0.84 w, wrist
    0.6 w), the bend rounded, a crease on its inside, the glove's top a soft gathered edge."""
    c = k.c
    def side(pts, ws):
        L, R = [], []
        for i, (x, y) in enumerate(pts):
            if i == 0:
                dx, dy = pts[1][0] - x, pts[1][1] - y
            elif i == len(pts) - 1:
                dx, dy = x - pts[i - 1][0], y - pts[i - 1][1]
            else:
                dx, dy = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
            n = math.hypot(dx, dy) or 1.0
            nx, ny = -dy / n * ws[i] / 2, dx / n * ws[i] / 2
            L.append((x + nx, y + ny)); R.append((x - nx, y - ny))
        return L, R
    def fill(pts, ws, col):
        L, R = side(pts, ws)
        c.new_path(); c.move_to(*L[0])
        for p in L[1:]:
            c.line_to(*p)
        c.arc(pts[-1][0], pts[-1][1], ws[-1] / 2, math.atan2(L[-1][1] - pts[-1][1], L[-1][0] - pts[-1][0]),
              math.atan2(R[-1][1] - pts[-1][1], R[-1][0] - pts[-1][0]))
        for p in R[::-1]:
            c.line_to(*p)
        c.close_path(); c.set_line_join(1)
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
    fill([(sx, sy), (gx, gy)], [w, w * 0.9], skin)
    mx, my = (ex + hx) / 2, (ey + hy) / 2
    p0 = ((gx + ex) / 2, (gy + ey) / 2)                                   # the bend as a curve (30 Nov: "stiff at the elbow"):
    pts, ws = [(gx, gy)], [w * 0.95]                                       # a quadratic through the elbow, mid-upper to mid-fore
    for i in range(9):
        t = i / 8.0
        bx_ = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * ex + t * t * mx
        by_ = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * ey + t * t * my
        pts.append((bx_, by_)); ws.append(w * (0.9 - 0.18 * t))
    pts.append((hx, hy)); ws.append(w * 0.6)
    fill(pts, ws, GLOVE5)
    a_g = math.atan2(ey - gy, ex - gx)                                    # the glove's top: a gathered edge, not a band
    nx, ny = -math.sin(a_g) * w * 0.48, math.cos(a_g) * w * 0.48
    c.new_path(); c.move_to(gx + nx, gy + ny)
    c.curve_to(gx + nx * 0.4 + math.cos(a_g) * 3, gy + ny * 0.4 + math.sin(a_g) * 3, gx - nx * 0.4 - math.cos(a_g) * 2,
               gy - ny * 0.4 - math.sin(a_g) * 2, gx - nx, gy - ny)
    c.set_source_rgb(*SATIN); c.set_line_width(1.6); c.stroke()
    v1 = (ex - gx, ey - gy); v2 = (hx - ex, hy - ey)                      # the crease on the inside of the bend
    cr = v1[0] * v2[1] - v1[1] * v2[0]
    if abs(cr) > 1e-3:
        n1 = math.hypot(*v1) or 1; sgn = 1 if cr > 0 else -1
        px, py = -v1[1] / n1 * sgn, v1[0] / n1 * sgn
        c.new_path(); c.move_to(ex + px * w * 0.08, ey + py * w * 0.08); c.line_to(ex + px * w * 0.38, ey + py * w * 0.38)
        c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.22); c.set_line_width(2.0); c.set_line_cap(1)   # one satin sheen down the forearm
    c.new_path(); c.move_to(ex + (hx - ex) * 0.15, ey + (hy - ey) * 0.15 - 2); c.line_to(ex + (hx - ex) * 0.75, ey + (hy - ey) * 0.75 - 2); c.stroke()
    c.set_line_cap(0)


def _gloved_arm(k, sx, sy, a1, a2, seed, ln=48, w=17):
    """v5: her arm in the gown: the upper arm bare, a long black evening glove from above the elbow to the fingertips."""
    import sofia_v4 as sv
    d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    ex, ey = sx + d(a1)[0] * ln, sy + d(a1)[1] * ln
    hx, hy = ex + d(a1 + a2)[0] * ln, ey + d(a1 + a2)[1] * ln
    gx, gy = sx + (ex - sx) * 0.62, sy + (ey - sy) * 0.62                 # the glove starts above the elbow
    if GLOVE_FULL[0]:                                                     # opt-in (30 Nov test B): opera glove to the shoulder
        gx, gy = sx + (ex - sx) * 0.06, sy + (ey - sy) * 0.06
    if ARM_TAPER[0]:                                                      # Noir 5, 30 Nov (cold: "segmented, a robot arm"):
        _taper_arm(k, sx, sy, gx, gy, ex, ey, hx, hy, w * ARM_W[0], sv.SKIN)         # one tapered shape, a real elbow, no rim lines
    else:
        for (ax, ay, bx, by), col, ww in (((sx, sy, gx, gy), sv.SKIN, w), ((gx, gy, ex, ey), GLOVE5, w * 0.92),
                                           ((ex, ey, hx, hy), GLOVE5, w * 0.80)):
            ang = math.atan2(by - ay, bx - ax)
            nx, ny = -math.sin(ang) * ww / 2, math.cos(ang) * ww / 2
            cut(k, [(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], col, shadow=False, lw=2)
            if GLOVE_RIM[0] and col == GLOVE5:
                k.c.set_source_rgba(0.80, 0.80, 0.86, 0.85); k.c.set_line_width(1.8); k.c.set_line_cap(1)
                for sg in (0.72, -0.72):
                    k.c.move_to(ax + nx * sg, ay + ny * sg); k.c.line_to(bx + nx * sg, by + ny * sg); k.c.stroke()
                k.c.set_line_cap(0)
        ang = math.atan2(gy - sy, gx - sx)
        k.c.set_source_rgb(*SATIN); k.c.set_line_width(1.6)                  # the glove's top edge catches the light
        k.c.move_to(gx - math.sin(ang) * w * 0.46, gy + math.cos(ang) * w * 0.46); k.c.line_to(gx + math.sin(ang) * w * 0.46, gy - math.cos(ang) * w * 0.46); k.c.stroke()
    if GLOVE_HAND[0]:                                                     # the canon's hand in the glove (on5_hands, 29 Nov)
        import hands_ps as hp_
        og = hp_.GLOVE[0]; hp_.GLOVE[0] = {"shade": GLOVE_SHADE[0], "shine": True}
        try:
            hp_.draw(k, GLOVE_SHAPE[0], hx, hy, w * 1.1, GLOVE5, d(a1 + a2), -1 if sx < 0 else 1)
        finally:
            hp_.GLOVE[0] = og
        return hx, hy
    import kit as kit_
    kit_.ellipse(k, hx, hy, w * 0.52, w * 0.52, GLOVE5, seed, shadow=False, lw=2)
    return hx, hy


def _lips5(k, head, s, look):
    """v5: her lips over the knowing mouth in the dream: full, graphite, closed, one corner up (no teeth)."""
    c = k.c
    hx, hy = head
    c.save(); c.translate(hx + look[0] * 2 * s, hy + 29.5 * s); c.scale(s * 1.18, s * 1.22)
    c.new_path(); c.move_to(-12, 1); c.curve_to(-6, -5, -2, -3, 0, -2); c.curve_to(3, -4, 9, -6, 14, -4)   # upper lip, the right corner up
    c.curve_to(10, 5, -6, 8, -12, 1); c.close_path()
    c.set_source_rgb(*LIPS55); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    c.set_source_rgb(0.34, 0.32, 0.35); c.set_line_width(1.2); c.move_to(-4, 3); c.curve_to(0, 4.5, 4, 4, 7, 2.5); c.stroke()
    c.restore()


def sofia(k, x, feet, s=0.47, pose="n_walk", face="knowing", look=(-0.8, 0.0), coat=True, lag=0.0, lean=0.0,
          phone=False, gown=False):
    """Office Noir 5's Sofia: noir2_cast.sofia with the gold hoops; phone=True: her phone lit in her right hand (1.1).
    v4: face "knowing" by default; gown=True: the cabaret's evening gown (bare shoulders and arms); LIPS_DARK: graphite
    lips in the dream (awake, coat=False and no gown, her lips stay red)."""
    import contextlib as cl
    import sofia_bc as sbc
    import sofia_v4 as sv
    with cl.ExitStack() as st:
        st.enter_context(_hoops())
        if LIPS_DARK[0] and (coat or gown):
            old = n2.KEY; n2.KEY = LIPS5
            st.callback(lambda: setattr(n2, "KEY", old))
        if gown:
            ob_, ol, osh, obz, obe = sbc._blazer, sv.BLOUSE, sv.BLOUSE_SHADE, sbc.BLAZER, sbc.BLAZER_EDGE
            shade = tuple(v * 0.86 for v in sv.SKIN)
            sbc._blazer, sv.BLOUSE, sv.BLOUSE_SHADE, sbc.BLAZER, sbc.BLAZER_EDGE = (_gown5 if GOWN5[0] else _gown), sv.SKIN, shade, sv.SKIN, shade
            if GOWN5[0]:
                oa = sv._arm; sv._arm = _gloved_arm
                st.callback(lambda: setattr(sv, "_arm", oa))
            st.callback(lambda: (setattr(sbc, "_blazer", ob_), setattr(sv, "BLOUSE", ol), setattr(sv, "BLOUSE_SHADE", osh),
                                 setattr(sbc, "BLAZER", obz), setattr(sbc, "BLAZER_EDGE", obe)))
        o = n2.sofia(k, x, feet, s, pose, face, look, lean=lean, umbrella_=False, coat=coat and not gown)
        if GOWN5[0] and LIPS_DARK[0] and (coat or gown) and face == "knowing":
            _lips5(k, o["head"], s, look)
    if phone:
        (lx, ly), (rx, ry) = o["hands"]
        import of_cast as oc
        oc.phone_grip(k, rx, ry, s, screen=lambda c: None, ang=0.0, body_x=x)
    return o


# ---- the sheet ------------------------------------------------------------------------------------------------------
def sheet(out, v=2):
    if v >= 4:
        return sheet4(out, v)
    PEARLS[0] = v < 3
    m5.GOLD_NOW[0] = (m5.GOLD, m5.GOLD_DARK, m5.GOLD_HI) if v < 3 else (m5.GOLD5, m5.GOLD5_DARK, m5.GOLD5_HI)
    m5.ACCENTS_NOW[0] = m5.ACCENTS if v < 3 else m5.ACCENTS5
    import on5_board as ob
    import don_on5 as dn
    PAPER = (0.95, 0.93, 0.88)

    def label(c, t, x, y, size=16, bold=True):
        c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*INK)
        e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)

    def panel(w, h, draw, grey=True, colour=None):
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); cb = cairo.Context(bg)
        g = cairo.RadialGradient(w * 0.4, h * 0.3, 10, w * 0.4, h * 0.3, max(w, h))
        g.add_color_stop_rgb(0, 0.30, 0.30, 0.32); g.add_color_stop_rgb(1, 0.10, 0.10, 0.11); cb.set_source(g); cb.paint()
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); cf = cairo.Context(fg)
        hands_v4.enable(phone="v4c")
        m5.PROP_V2[0] = True
        try:
            draw(Ctx(cf, 0), cf)
        finally:
            hands_v4.disable(); m5.PROP_V2[0] = False
        if grey:
            ob.grey_layer(fg, ob.CHAR_G)                     # the board's own pass: the people as on the board
        cb.set_source_surface(fg, 0, 0); cb.paint()
        if colour:                                           # awake: in colour, not through the dream's pass
            colour(Ctx(cb, 0), cb)
        return bg

    W, H = 1700, 1800
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_rgb(*PAPER); c.paint()
    HOOP_K[0] = 1.0 if v == 1 else 0.88
    label(c, "SOFIA in OFFICE NOIR 5: THE RED THREAD  (v%d, 29 Nov)" % v, W / 2, 46, 28)
    label(c, "Noir 2's trench in the dream; GOLD HOOPS (the second accent) instead of the pearl drops; lips grey (the one red "
          "is Mom's yarn); her hands through the canon.", W / 2, 78, 15, False)
    fl, S_ = 600, 1.25

    def row1(k, c):
        n2.sofia(k, 150, fl, S_, "n_walk", "neutral", (0.2, 0), umbrella_=False)            # before: Noir 2, the pearls
        sofia(k, 470, fl, S_, "n_walk", "neutral", (0.2, 0))
        sofia(k, 790, fl, S_, "n_walk", "sideeye", (-1, 0), phone=True)
        sofia(k, 1110, fl, S_, "point_l", "knowing", (-1, 0))
    def awake(k, c):
        sofia(k, 1440, fl, S_, "stand", "smile", (0.2, 0), coat=False)
    c.set_source_surface(panel(1640, 640, row1, colour=awake), 30, 100); c.paint()
    for x, t in ((150, "before: Noir 2 (pearl drops)"), (470, "Noir 5: gold hoops"), (790, "1.1 the phone, lit (v4c)"),
                 (1110, "6.7 she points (point)"), (1440, "7.x awake, in colour")):
        label(c, t, 30 + x, 770, 14)

    def faces(k, c):
        for i, f in enumerate(("sideeye", "surprised", "curious", "closed", "unimpressed", "knowing", "smile")):
            sofia(k, 120 + i * 233, 230 + 302 * 1.6, 1.6, "n_walk", f, (-0.6 if i < 5 else 0.3, 0.2))
    c.set_source_surface(panel(1640, 420, faces), 30, 800); c.paint()
    for i, t in enumerate(("1.1 snaps round", "1.2 the pop", "1.2 leans in", "1.2 the blink", "unimpressed", "5.x knowing", "5.9 pleased")):
        label(c, t, 30 + 120 + i * 233, 1246, 14)

    def scale(k, c):
        f2 = 440
        sofia(k, 110, f2, 0.47 * 0.85, "n_walk", "neutral")
        m5.rim_light(k, lambda: m5.agent(k, 270, f2, 0.50 * 0.85))
        dn.santa(k, 440, f2, 0.60 * 0.85, "play3", trumpet_="play")
    c.set_source_surface(panel(600, 470, scale), 30, 1280); c.paint()
    label(c, "series scale: Sofia 0.47, Mom 0.50, Don 0.60", 30 + 300, 1772, 14)

    def phone(k, c):
        sofia(k, 270, 1060, 1.1, "n_walk", "sideeye", (-1, 0), phone=True)
    p = panel(540, 960, phone)
    c.save(); c.translate(660, 1280); c.scale(0.5, 0.5); c.set_source_surface(p, 0, 0); c.paint(); c.restore()
    label(c, "1.1 at 270 px", 660 + 135, 1772, 13)
    rules = ["Rules this sheet keeps (v1)",
             "- gold = her hoops, Father's keys, the trumpet",
             "  only (mom_on5.GOLD, the accent key)",
             "- the one red is Mom's yarn: her lips grey",
             "- the rig is noir2_cast.sofia, untouched; the",
             "  hoop is swapped in for one call (sofia_ob.drop)",
             "- hands: hands_v4.enable(phone=\"v4c\")",
             "- she KNOWS Mom (script v6): 1.2 she leans in",
             "- her faces are the rig's own (sofia_v4)"]
    for i, r in enumerate(rules):
        c.select_font_face("Inter", 0, 1 if i == 0 else 0); c.set_font_size(16); c.set_source_rgb(*INK)
        c.move_to(970, 1310 + i * 28); c.show_text(r)
    if v >= 2:
        c.select_font_face("Inter", 0, 1); c.set_font_size(16); c.set_source_rgb(*INK)
        c.move_to(970, 1310 + len(rules) * 28 + 10); c.show_text("v2: the hoops 12 % smaller (beat 04 review);")
        c.move_to(970, 1310 + len(rules) * 28 + 38); c.show_text("the pearls kept (the series' pearl rule)" if v == 2 else
                                                              "v3 (Tomas): no pearls in Noir 5; antique gold #B59446")
    HOOP_K[0] = 0.88
    PEARLS[0] = False
    m5.GOLD_NOW[0] = (m5.GOLD, m5.GOLD_DARK, m5.GOLD_HI)
    m5.ACCENTS_NOW[0] = m5.ACCENTS
    S.write_to_png(out)


def sheet4(out, v=4):
    """v4: knowing by default, graphite lips in the dream, the cabaret's gown; no pearls, antique gold."""
    import on5_board as ob
    PAPER = (0.95, 0.93, 0.88)
    PEARLS[0] = False; LIPS_DARK[0] = True; HOOP_K[0] = 0.88 if v == 4 else 0.79; GOWN5[0] = v >= 5
    m5.GOLD_NOW[0] = (m5.GOLD5, m5.GOLD5_DARK, m5.GOLD5_HI); m5.ACCENTS_NOW[0] = m5.ACCENTS5

    def label(c, t, x, y, size=16, bold=True):
        c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*INK)
        e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)

    def panel(w, h, draw, colour=None):
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); cb = cairo.Context(bg)
        g = cairo.RadialGradient(w * 0.4, h * 0.3, 10, w * 0.4, h * 0.3, max(w, h))
        g.add_color_stop_rgb(0, 0.30, 0.30, 0.32); g.add_color_stop_rgb(1, 0.10, 0.10, 0.11); cb.set_source(g); cb.paint()
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); cf = cairo.Context(fg)
        hands_v4.enable(phone="v4c")
        try:
            draw(Ctx(cf, 0), cf)
        finally:
            hands_v4.disable()
        ob.grey_layer(fg, ob.CHAR_G)
        cb.set_source_surface(fg, 0, 0); cb.paint()
        if colour:
            colour(Ctx(cb, 0), cb)
        return bg

    try:
        W, H = 1700, 1380
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
        c.set_source_rgb(*PAPER); c.paint()
        label(c, "SOFIA in OFFICE NOIR 5  (v%d, 29 Nov)" % v, W / 2, 46, 28)
        label(c, "knowing is her face; graphite lips in the dream; the cabaret's black gown (a costume: her rig untouched); "
              "no pearls; antique gold #B59446", W / 2, 78, 15, False)
        fl, S_ = 640, 1.3

        def row(k, c):
            sofia(k, 150, fl, S_, "n_walk")                               # the trench, knowing
            sofia(k, 470, fl, S_, "n_walk", gown=True)
            sofia(k, 790, fl, S_, "hip5" if v >= 5 else "hip", gown=True, look=(0.4, 0))
            sofia(k, 1110, fl, S_, "point_l", "sideeye", (-1, 0), gown=True)

        def awake(k, c):
            sofia(k, 1440, fl, S_, "stand", "smile", (0.2, 0), coat=False)
        c.set_source_surface(panel(1640, 680, row, awake), 30, 100); c.paint()
        for x, t in ((150, "the trench (alley, square)"), (470, "the gown (the cabaret)"), (790, "the gown, hip"),
                     (1110, "the gown, pointing"), (1440, "awake: red lips, colour")):
            label(c, t, 30 + x, 808, 14)

        def faces(k, c):
            for i, f in enumerate(("knowing", "sideeye", "unimpressed", "surprised", "closed")):
                sofia(k, 160 + i * 330, 210 + 302 * 1.6, 1.6, "n_walk", f, (-0.4, 0.2), gown=True)
        c.set_source_surface(panel(1640, 420, faces), 30, 840); c.paint()
        for i, t in enumerate(("knowing (her face)", "sideeye", "unimpressed", "surprised (1.2 only)", "closed")):
            label(c, t, 30 + 160 + i * 330, 1290, 14)
        S.write_to_png(out)
    finally:
        LIPS_DARK[0] = False; PEARLS[0] = False; GOWN5[0] = False; HOOP_K[0] = 0.88
        m5.GOLD_NOW[0] = (m5.GOLD, m5.GOLD_DARK, m5.GOLD_HI); m5.ACCENTS_NOW[0] = m5.ACCENTS


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "../characters"
    sheet(d + "/uptimez-sofia-on5-v1-sheet.png", 1)
    sheet(d + "/uptimez-sofia-on5-v2-sheet.png", 2)
    sheet(d + "/uptimez-sofia-on5-v3-sheet.png", 3)
    sheet(d + "/uptimez-sofia-on5-v4-sheet.png", 4)
    sheet(d + "/uptimez-sofia-on5-v5-sheet.png", 5)
    print("ok")
