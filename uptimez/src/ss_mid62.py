"""Secret Santa v6.2b: the middle of the film brought in line with its new first second (Tomas 30 Nov, the frame-by-frame
audit: "kadras po kadro").

What the audit found in the middle (v5's shots, untouched by v6):
- the tag in 8-15 was pam_sheet_ss.gift_tag with v5's kiss print (crease ticks: "lashes") and v5's bars, not the
  opening's tag6, print6 and fitted bars;
- the hits ran FROM, TO, kiss, while the opening runs TO (DON), kiss: two cold viewers, "they contradict" 2/2;
- in 11, 12 and the APPROVED insert the stamp hung in the air with no arm ("it floats, nobody holds it" 2/2).

Here, for the length of one frame (no import side effects):
- `sb.tag2` draws `ss6_props.tag6`; its bars are renamed by HIT_ORDER so the middle hits DON, then the kiss, then
  PAM: the opening's two hits, exactly, and a third that anonymises the sender (what "He won't." needs);
- `sb.BC2`, where 11 and 13 aim the stamp, follows tag6's bar centres under the same renaming;
- the kiss pressed on in 8 is `print6` (the opening's print), not props_ss.kiss;
- every stamp is on the robot's arm from the frame's right edge (`ARM_SHOULDER`), the opening's arm."""
import contextlib
import math

import kit
from kit import INK

HIT_ORDER = {"from": "to", "to": "kiss", "kiss": "from"}   # v5's bar name -> the bar drawn (11: DON, 12: kiss, 13: PAM)
ARM_SHOULDER = {"s11b": (12.0, 34.0), "s12b": (12.0, 34.0), "s15b": (106.0, 104.0)}   # v7: 11, 12 from 13's shoulder   # where the robot's arm enters at the
#   frame's right edge (98-unit space); in the APPROVED insert it comes in level, beside the cards, not down across them
ARM = (0.62, 0.64, 0.68)
ARM_BONE = 40.0                                            # v7: the robot arm's bone length (98-unit space)
ARM_SHOTS = ("s11b", "s12b", "s15b")                       # 13 draws its own arm (the robot's body in the corner)
_M98 = [None]


def _tag2(k, x, y, s, bars=(), rot=0.0, blank=False, kiss=True):
    import ss6_props as p6
    state = "blank" if blank else ("signed" if not kiss else "kissed")
    p6.tag6(k, x, y, s, rot=rot, bars=tuple(HIT_ORDER[b] for b in bars), state=state)


def _bc2():
    import ss6_props as p6
    return {v5: p6.BAR_C[now] for v5, now in HIT_ORDER.items()}


def _kiss_s8(k, x, y, s=1.0, ang=-0.12):
    """s8b presses the kiss on at the tag's old kiss place with props_ss.kiss at 0.26 x KISS x tag scale; draw the
    opening's print there instead, at its place and size on tag6 (the pop-in scale around it is kept)."""
    import ss6_props as p6
    import ss_sb as sb
    sc = s / (0.26 * sb.KISS)
    ox, oy = p6.KISS_AT[0] - 26.5, p6.KISS_AT[1] - 10.5            # s8b translates to (26.5, 10.5) x sc (TAG_FIX)
    p6.print6(k.c, x + ox * sc, y + oy * sc, p6.KISS_K * sc, ang=-0.16)


def _arm_to(k, x, y, s, shoulder):
    """The robot's arm from ARM_SHOULDER to the stamp's knob at (x, y - 46 s) (user space), drawn in the shot's
    98-unit space so a squash or a shake on the stamp does not bend the arm."""
    c = k.c
    if _M98[0] is None:
        return
    dx, dy = c.user_to_device(x + 3.5 * s, y - 44 * s)
    c.save(); c.set_matrix(_M98[0])
    tx, ty = c.device_to_user(dx, dy)
    sx, sy = shoulder
    D = math.hypot(tx - sx, ty - sy)                       # v7: two bones of fixed length, the elbow out to the right
    L = max(ARM_BONE, D / 2 + 2)                           # (a straight arm down to the kiss read "a pole")
    mx, my = (sx + tx) / 2, (sy + ty) / 2
    h_ = math.sqrt(max(0.0, L * L - (D / 2) ** 2))
    nx, ny = (ty - sy) / max(D, 1e-6), -(tx - sx) / max(D, 1e-6)
    if -ny < 0:                                            # the elbow up, every frame (no flip)
        nx, ny = -nx, -ny
    ex, ey = mx + nx * h_, my + ny * h_
    for col, lw in ((INK, 9.0), (ARM, 5.8)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1)
        c.new_path(); c.move_to(sx, sy); c.line_to(ex, ey); c.line_to(tx, ty); c.stroke()
    kit.ellipse(k, ex, ey, 4.6, 4.6, (0.86, 0.87, 0.90), 44, shadow=False, lw=1.6)
    c.set_line_cap(0); c.set_line_join(0)
    c.restore()


PENCIL = (0.10, 2.05)          # v6.2b: s8b's own clock, the pencil and her hand in the shot ("the pencil writes by itself")
PENCIL_GRIP = 0.62              # where along the pencil (0 tip .. 1 top) her pinch holds it
PENCIL_LEN = 1.7                # the pencil, longer than v5's stroke, so its point shows below her fingers


def _pencil_hand(k, tl):
    """Her pencil, in her hand, from the frame's top-right edge (the write-on's two lines: TO then FROM; between them
    and around them the pencil rests near the line it will write)."""
    import hands_ps as hp
    import pam_mf as pm
    import pam_ss as ps
    if not (PENCIL[0] <= tl < PENCIL[1]):
        return
    tx, ty, sc = 49, 90, 1.22
    x0 = tx - 16 * sc
    lines = ((0.25, 1.0, ty - 16 * sc, ty - 2 * sc), (1.15, 1.8, ty + 1 * sc, ty + 15 * sc))
    pts = []
    for (t0, t1, y0, y1), line in zip(lines, WRITE):
        u = max(0.0, min(1.0, (tl - t0) / (t1 - t0)))
        x_, y_, _ = _tip(line, u, sc) if HANDWRITE[0] else (x0 + 34 * sc * u, (y0 + y1) / 2, 0)
        pts.append((t0, t1, x_, y_))
    if tl < lines[0][1]:
        px, py = pts[0][2], pts[0][3]
    elif tl < lines[1][0]:                                     # across to the FROM line
        w = (tl - lines[0][1]) / (lines[1][0] - lines[0][1]); w = w * w * (3 - 2 * w)
        px, py = pts[0][2] + (x0 - pts[0][2]) * w, pts[0][3] + (pts[1][3] - pts[0][3]) * w
    else:
        px, py = pts[1][2], pts[1][3]
    if tl < lines[0][0]:                                      # coming in
        w = tl / lines[0][0]
        px, py = px + 30 * (1 - w), py - 30 * (1 - w)
    c = k.c
    c.set_source_rgb(0.15, 0.15, 0.30); c.set_line_width(3.2); c.set_line_cap(1)
    vx, vy = 18 * PENCIL_LEN, -32 * PENCIL_LEN
    c.new_path(); c.move_to(px, py); c.line_to(px + vx, py + vy); c.stroke(); c.set_line_cap(0)
    L = math.hypot(vx, vy)
    d = (-vx / L, -vy / L)                                    # her forearm runs down the pencil into the hand
    gx, gy = px + vx * PENCIL_GRIP, py + vy * PENCIL_GRIP
    sx0, sy0 = gx - d[0] * 120, gy - d[1] * 120
    for col, lw in ((INK, 21.5), (pm.PURPLE, 18.0)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(0)
        c.new_path(); c.move_to(sx0, sy0); c.line_to(gx - d[0] * 20, gy - d[1] * 20); c.stroke()
    hp.draw(k, "pinch", gx, gy, 21, ps.SKIN, d, 1)


HANDWRITE = [True]      # v6.2d (Tomas 30 Nov, "Darom Pam raidžių rašymą"): the names come out under the pen's tip,
#   stroke by stroke (v5 wiped them on with a growing rectangle: "typed on a keyboard")
WRITE = ((0.25, 1.0, -16, -2, 7), (1.15, 1.8, 1, 15, 7))   # s8b's clock: t0, t1, the line's top and bottom (tag units),
#   the tip's up-and-down strokes over the line


def _tip(line, u, sc, tx=49, ty=90):
    t0, t1, a, b, n = line
    y0, y1 = ty + a * sc, ty + b * sc
    x = tx - 16 * sc + 34 * sc * u
    y = (y0 + y1) / 2 + 0.34 * (y1 - y0) * math.sin(2 * math.pi * n * u)
    return x, y, (y1 - y0)


def _s8_written(k, tl):
    import ss_set as S
    import ss_sb as sb
    c = k.c
    sc, tx, ty = 1.22, 49, 90
    c.set_source_rgb(0.97, 0.97, 0.95); c.rectangle(0, 0, 98, 174); c.fill()
    c.set_source_rgb(*S.RED); c.rectangle(-10, 118, 120, 70); c.fill()
    c.set_source_rgb(*S.GOLD); c.rectangle(40, 118, 14, 70); c.fill()
    _tag2(k, tx, ty, sc, blank=True)
    for line in WRITE:
        u = max(0.0, min(1.0, (tl - line[0]) / (line[1] - line[0])))
        if u <= 0:
            continue
        c.save()
        x0, y0 = tx - 16 * sc, ty + line[2] * sc
        c.rectangle(x0 - 2, y0, 40 * sc, (line[3] - line[2]) * sc); c.clip()   # this line only
        c.new_path()
        n = max(2, int(u * 160))
        for i in range(n + 1):                                  # every place the tip has been, a little round brush
            x, y, h = _tip(line, u * i / n, sc)
            c.new_sub_path(); c.arc(x, y, 0.36 * h, 0, 2 * math.pi)
        if u >= 1:
            c.rectangle(x0 - 2, y0, 40 * sc, (line[3] - line[2]) * sc)
        c.clip()
        _tag2(k, tx, ty, sc, kiss=False)
        c.restore()
    if tl > 1.95:                                               # the kiss, pressed on: its own beat
        import ss6_props as p6
        a = min(1.0, (tl - 1.95) / 0.15)
        c.save(); c.translate(tx + p6.KISS_AT[0] * sc, ty + p6.KISS_AT[1] * sc); c.scale(0.7 + 0.3 * a, 0.7 + 0.3 * a)
        p6.print6(c, 0, 0, p6.KISS_K * sc, ang=-0.16)
        c.restore()
    _pencil_hand(k, tl)


@contextlib.contextmanager
def frame(name):
    import ss_sb as sb
    import robot_ss as rs
    import props_ss as props
    import ss6_props as p6
    saved = [(sb, "tag2", sb.tag2), (sb, "BC2", sb.BC2), (sb, "screen", sb.screen)]
    sb.tag2 = _tag2
    sb.BC2 = _bc2()
    o_screen = sb.screen

    def screen(k, tl, nm, draw):
        def d():
            _M98[0] = k.c.get_matrix()
            return draw()
        return o_screen(k, tl, nm, d)
    sb.screen = screen
    if name == "s8b":
        saved.append((props, "kiss", props.kiss))
        props.kiss = _kiss_s8

        def screen8(k, tl, nm, draw):
            def d():
                _M98[0] = k.c.get_matrix()
                return _s8_written(k, tl) if HANDWRITE[0] else (draw(), _pencil_hand(k, tl))[0]
            return o_screen(k, tl, nm, d)
        sb.screen = screen8
    if name in ARM_SHOTS:
        o_stamp = rs.stamp_prop

        def stamp(k, x, y, s=1.0, state="up", rot=0.0, seed=0):
            if name == "s15b" and STAMP_FIT[0] and abs(x - 63) < 0.01 and abs(s - 0.6) < 1e-6:
                lift = 144.0 - y                               # v9: the insert's stamp onto its own print
                s = STAMP_S
                sq = 0.86 if state == "down" else 1.0
                x, y, rot = IMP[0], IMP[1] + 6.0 * s * sq - lift, IMP[2]
            o_stamp(k, x, y, s, state, rot, seed)
            _arm_to(k, x, y, s, ARM_SHOULDER[name])
        saved.append((rs, "stamp_prop", o_stamp))
        rs.stamp_prop = stamp
        if name == "s15b":                                     # ss_anim5's insert wrapper calls its own saved copy
            import ss_anim5 as M5
            saved.append((M5, "_stamp0", M5._stamp0))
            M5._stamp0 = stamp
    ex = extra(name)
    for mod, attr, _, new in ex:
        setattr(mod, attr, new)
    try:
        yield
    finally:
        for mod, attr, old, _ in reversed(ex):
            setattr(mod, attr, old)
        for mod, attr, old in reversed(saved):
            setattr(mod, attr, old)
        _M98[0] = None


# ---------------------------------------------------------------- v6.2c (Tomas 30 Nov: "kur dengia robot veidą bubble,
# 0:28 kodėl? skiriasi kokybė pačių bubbles?" and the outside audit of v6.2b)
BUBBLE_SIZE = 26                 # every speech box one size (they were 24, 26, 28 and 30)
BUBBLE_AT = {                    # shot -> {first words: box centre (540 x 960 screen)}
    "s6b": {"Sofía.": (270, 680), "Or a full": (270, 680)},      # off his badges ("a third name card")
    "s10b": {"Personal data": (200, 400)},                       # above the robot: at (270, 830) the safe area pushed
                                                                 # the box up onto its face
    "s15b": {"Will Don": (198, 370), "He won't": (107, 398)},    # v13c: each box 18 px over the speaker's head, in
    "s1": {"Sofía…": (199, 327), "On your lips": (388, 451)},     # the wall the lifted camera (CAM_UP) leaves there
    "s2b": {"Would Don": (155, 331), "Don notices": (388, 492)},
    "s5b": {"Don… what": (172, 319)},                            # under the garland, the tail to Pam
}
STAMP_FIT = [True]   # v9 (v8 audit: "the stamp overlaps the handwritten message, while the green impression appears
#   underneath"): the APPROVED insert's rubber face is the print's size and angle, centred on it, so at the hit it covers
#   the print it leaves (v8: a 24-unit face above a 51-unit print, landing on FROM: DON)
STAMP_S = 0.95                 # the stamp's scale in the insert (v8 0.6): its face 38 units wide
IMP_K = 0.55                   # the print's scale (v8 0.85): 37 x 9 units, the face's footprint
IMP = (63.0, 141.0, -0.10)     # the print's centre and angle in the insert (card at (49, 112): + (14, 30))
TICK_PULSE = (True, 4.15, 0.35)   # on, the storyboard time in s15b (the insert's end), length
TAG14_HAND = [True]
TAG14_GRIP = (-34.0, 4.0)   # 14 cuts the tag's bottom edge off: her hand on its left edge, below TO:
TAG14_WRIST = 0.35
REACT15 = [True]   # v12 (audit: "the robot's answer gets no reaction", "the same composition held long"): Pam glances
#   at Don once while she asks, then on "He won't." freezes, eyes to the robot, then sinks
REACT15_BEATS = ((1.75, 2.10, "incredulous", (1.0, -0.1)),    # a glance at Don (screen right) mid-question
                 (2.40, 2.75, "pressed", (-1.0, 0.0)),        # "He won't.": she freezes on the robot
                 (2.75, 3.30, "hurt", (-0.6, 0.6)))           # then it lands: eyes drop
YW_DELAY = 0.22                  # "You're welcome." pops when the robot says it, after the APPROVED stamp has lifted
RUB_END, FLASH = 1.25, (1.25, 1.65)   # s6b: one rub while Sofia asks, then the arm still; one flash on the bare crown
HEART_T = (1.0, 1.18)            # s8b: the heart after DON, its own beat (the pen lifted), popping in


def _speech_wrap(name):
    import xmas_bubbles as xb
    o = xb.speech

    def speech(k, s, anchors, t, t0, *a, **kw):
        c = k.c
        m0 = c.get_matrix()
        v1_size = kw.get("size", 26) * math.hypot(m0.xx, m0.yx)   # v13c: the size v1 drew it at (its own size x the
        if "size" in kw:                                            # shot's push/zoom, as v1 drew under the camera)
            kw["size"] = BUBBLE_SIZE
        for key, at in BUBBLE_AT.get(name, {}).items():
            if s.startswith(key):
                kw["at"] = at
                inv = cairo_inverse(c)
                kw["at"] = inv(*at)
        if s.startswith("You're welcome") and name == "s15b":
            t0 = t0 + YW_DELAY
            if t < t0:
                return None
        conv = lambda p: c.user_to_device(*p)
        if isinstance(anchors, tuple):
            anchors = conv(anchors)
        elif anchors:
            anchors = [conv(p) for p in anchors]
        if kw.get("at"):
            kw["at"] = conv(kw["at"])
        c.save(); c.identity_matrix()                  # every box drawn at the frame's own scale (no push, no zoom)
        try:
            for key, ap in ANCHOR_AT.get(name, {}).items():
                if ONE_STYLE[0] and s.startswith(key):
                    anchors = ap
                    kw["at"] = ANCHOR_BOX[name][key]
            if ONE_STYLE[0]:                           # v13b (Tomas 6 Dec, "visi bubbles skirtingi"): one style for
                c.set_dash([])                         # every line: white, solid, size 26, the box TAIL_GAP from the
                kw["fill"] = (1, 1, 1)                 # speaker's anchor (the series' 10-20 px tail)
                kw["size"] = BUBBLE_SIZE
            if V1_SIZE[0]:                             # v13c (Tomas 7 Dec, "per mažos raidės ir burbulai", checked
                kw["size"] = max(BUBBLE_SIZE, round(v1_size))   # against v1): never under v1's size
            return o(k, s, anchors, t, t0, *a, **kw)
        finally:
            c.restore()
    return xb, "speech", o, speech


ONE_STYLE = [True]
CAM_UP = [True, {"s1": ("CAM1", 30.0), "s2b": ("CAM2", 30.0), "s5b": ("CAM5", 30.0), "s15b": ("CAM15B", 30.0)}]
V1_SIZE = [True]
SHOUT_V1 = [True]   # v13c: the yellow shout of v1 back (my v13b turned it into a small white box)
S6_DOWN = 13.0         # units (x 5.51 px): Don's ECU moved down
ANCHOR_AT = {                    # v13b: where the tail touches (540 x 960 screen), where the scene's anchor sat on a face
    "s6b": {"Sofía.": (250, 214), "Or a full": (250, 214)},      # Don's ECU: the tail on his scalp (canon "overhead")
}
ANCHOR_BOX = {"s6b": {"Sofía.": (270, 168), "Or a full": (270, 168)}}   # the box in the wall the camera made over him




def cairo_inverse(c):
    def inv(x, y):
        return c.device_to_user(x, y)
    return inv


def _s12b_on_kiss():
    """12's stamp came down on the top row while the bar appeared on the kiss: the stamp moved onto the kiss bar."""
    import robot_ss as rs
    import ss6_props as p6
    kx, ky = p6.bar_point(47, 96, 1.25, "kiss", 0.06)
    ky = 96 + (ky - 96) * 0.84
    dx, dy = kx - 48, (ky - 5.5) - 80
    o_stamp, o_il = rs.stamp_prop, rs.impact_lines

    def stamp(k, x, y, *a, **kw):
        c = k.c
        if _M98[0] is not None:
            px, py = c.user_to_device(0, 0)
            m = c.get_matrix()
            c.save(); c.set_matrix(_M98[0]); ux, uy = c.device_to_user(px, py); c.restore()
            c.save(); c.set_matrix(_M98[0]); c.translate(ux + dx, uy + dy)
            c.transform(cairo_scale_only(m, _M98[0]))
            try:
                return o_stamp(k, x, y, *a, **kw)
            finally:
                c.restore()
        return o_stamp(k, x, y, *a, **kw)

    def il(c, x, y, *a):
        return o_il(c, x + dx, y + dy, *a)
    return [(rs, "stamp_prop", o_stamp, stamp), (rs, "impact_lines", o_il, il)]


def cairo_scale_only(m, base):
    """The linear part of m relative to base (no translation)."""
    import cairo
    b = cairo.Matrix(*base); b.invert()
    r = cairo.Matrix(*m).multiply(b)
    return cairo.Matrix(r.xx, r.yx, r.xy, r.yy, 0, 0)


def _s15_card():
    """The APPROVED insert: his white card taller, APPROVED inside it under FROM: DON, not across the blue box."""
    import ss_anim4 as M4
    import robot_ss as rs
    o_card = M4.card

    def card(k, x, y, s, lift):
        if s != 1.0:
            return o_card(k, x, y, s, lift)
        o_card(k, x, y, s, None)
        c = k.c
        c.save(); c.translate(x, y); c.rotate(-0.04); c.scale(s, s)
        kit.rect(k, -40, 18, 80, 23, (0.99, 0.99, 0.97), 982, shadow=False, lw=1.8)
        c.set_source_rgb(0.99, 0.99, 0.97); c.rectangle(-39.0, 16.0, 78.0, 7.5); c.fill()   # one card: no seam
        c.restore()
        if lift is not None and lift < 1:
            ks = IMP_K if STAMP_FIT[0] else 0.85
            c.save(); c.translate(x + 14 * s, y + (29 if STAMP_FIT[0] else 30) * s); c.rotate(-0.10); c.scale(ks * s, ks * s)
            c.set_source_rgb(*rs.GREEN); c.set_line_width(2.2); c.rectangle(-30, -8, 60, 15); c.stroke()
            c.select_font_face("Inter", 0, 1); c.set_font_size(10.5); e = c.text_extents("APPROVED")
            c.move_to(-e.x_advance / 2, 4); c.show_text("APPROVED")
            c.restore()
    return [(M4, "card", o_card, card)]


def _heart_beat():
    """s8b: the heart is not revealed with the pen; it pops in after DON, the pen lifted (its own beat)."""
    import pam_sheet_ss as pss
    import ss_sb as sb
    o_h = pss.heart

    def heart(c, x, y, s, col):
        tl = sb.RAW_T - 17.6                                    # s8b's storyboard start
        if col == pss.RED and abs(x - 13) < 1e-6:
            if tl < HEART_T[0]:
                return None
            u = min(1.0, (tl - HEART_T[0]) / (HEART_T[1] - HEART_T[0]))
            k_ = 1.35 - 0.35 * u if u < 1 else 1.0
            k_ *= min(1.0, 0.3 + u * 1.4)
            c.save(); c.translate(x, y); c.scale(k_, k_)
            try:
                return o_h(c, 0, 0, s, col)
            finally:
                c.restore()
        return o_h(c, x, y, s, col)
    return [(pss, "heart", o_h, heart)]


S9_DY = 18.0        # v7: in 9 her face is bigger: the tag sits this much lower than in the opening, under her chin
S12_SAME = True     # v7 (cold viewers 2/2: "at 30.5 s the tag and the background jump"): 12 keeps 11's frame (the
#   table, the tag's place and size, the same stamp on the same arm); only the bar it hits is new


def _s12b_same_frame():
    import ss_sb as sb
    o_screen = sb.screen

    def screen(k, tl, nm, draw):
        def d():
            c = k.c
            _M98[0] = c.get_matrix()
            th = 0.40
            dx, dy = sb.mo.shake(tl, th, 2.4, 0.3, seed=12)
            c.translate(dx, dy)
            sb.sss.table_top(c, 40)
            hit = tl >= th
            sb.tag2(k, 49, 110, 1.25, ("from", "to") if hit else ("from",))
            bx, by = sb.hit2(k, 49, 110, 1.25, "to", 2, sb.mo.stamp_track(tl, th, 70, up_after=0.35))
        return o_screen(k, tl, nm, d)                     # no impact lines: one crossed PAM; the shake carries it
    return [(sb, "screen", sb.screen, screen)]


GIFT_UP = (0.85, 0.30, 46.0)   # v7c (grill 2, "Pam pastato dovaną"): s7b's red gift comes up into frame over 0.3 s
#   from this far below (it appeared in one frame) and settles with a small bounce


def _s7b_gift():
    """s7b drawn here (ss_sb.s7b's own lines), the gift's y moving: cairo contexts cannot be patched."""
    import ss_sb as sb
    o_screen = sb.screen

    def screen(k, tl, nm, draw):
        def d():
            c = k.c
            sb.sss.wall_bg(k)
            sb.sss.soft_sofia(k, 0)
            if tl < 0.6:
                face, lk = "hurt", (0, 0)
            elif tl < 0.85:
                face, lk = "pressed", (0.3, 0.2)
            else:
                face, lk = "hopeful", (0.8, 0.4)
            sb.ps.pam(k, 40, 112 - sb.ps.HY * 1.05 - (2 if tl > 0.85 else 0), 1.05, "stand", face, look=lk,
                      glasses="chain")
            t0, dur, far = GIFT_UP
            if tl > t0:
                u = min(1.0, (tl - t0) / dur)
                dy = far * (1 - u) ** 3 - 3 * math.sin(math.pi * min(1.0, max(0.0, (tl - t0 - dur) / 0.15)))
                y = 138 + dy
                c.set_source_rgb(*sb.S.RED); c.rectangle(70, y, 40, 40); c.fill()
                c.set_source_rgb(*sb.S.GOLD); c.rectangle(86, y, 6, 40); c.fill()
                c.set_source_rgb(*INK); c.set_line_width(1.6); c.rectangle(70, y, 40, 40); c.stroke()
        return o_screen(k, tl, nm, d)
    return [(sb, "screen", sb.screen, screen)]


def extra(name):
    """The v6.2c patches for one shot: [(module, attr, old, new)]."""
    out = [_speech_wrap(name)]
    if CAM_UP[0] and name in CAM_UP[1]:                        # v13c (Tomas 7 Dec: "burbulai dengia veidus"; rules-bubbles:
        import ss_sb as sb_                                    # no wall beside the mouth, move the camera): these shots
        attr, dy = CAM_UP[1][name]                             # frame lower, the wall over their heads for the lines
        cam = getattr(sb_, attr)
        out.append((sb_, attr, cam, (cam[0], cam[1] - dy) + tuple(cam[2:])))
    if ONE_STYLE[0] and not SHOUT_V1[0]:                       # v13b: the shout in the same box as every other line
        import xmas_bubbles as xb_
        o_sh = xb_.shout

        def shout(k, s_, anchor, t, t0, cx=270, cy=170, size=38):
            return xb_.speech(k, s_, anchor, t, t0, size=BUBBLE_SIZE)
        out.append((xb_, "shout", o_sh, shout))
    if name == "s7b":
        out += _s7b_gift()
    if name == "s15b":                                         # v7c (grill 3): at the table 0.4-0.8 s she pushed her
        import ss_sb as sb                                     # glasses up with v5's bridge finger, the arm up like
        o_pam = sb.ps.pam                                      # a stick: now she keeps both hands on her gift

        def pam15(k, x, feet, s, pose, *a, **kw):
            if pose is sb.ps.POSE_GLASSES or pose == sb.ps.POSE_GLASSES:
                pose = sb.ps.POSE_SHY
                kw.pop("finger", None)
                kw["glasses"] = "chain"
            if REACT15[0] and len(a) >= 1 and a[0] == "incredulous":
                tl = sb.RAW_T - 28.8
                for t0, t1, face, look in REACT15_BEATS:
                    if t0 <= tl < t1:
                        a = (face,) + tuple(a[1:])
                        if look is not None:
                            kw["look"] = look
                        if face != "incredulous":
                            kw.pop("mouth", None)
                        break
            return o_pam(k, x, feet, s, pose, *a, **kw)
        out.append((sb.ps, "pam", o_pam, pam15))
        if TICK_PULSE[0]:                                      # v12 (audit: "the green tick is static"): it lands
            import robot_ss as rs_                             # when the wide shot comes back: 1.25 -> 1, settling
            o_scr_ = rs_.screen

            def screen_t(k, state, *a, **kw):
                if state == "tick":
                    u = (sb.RAW_T - 28.8 - TICK_PULSE[1]) / TICK_PULSE[2]
                    if 0 <= u < 1:
                        g = 1 + 0.25 * math.exp(-4 * u) * math.cos(9 * u)
                        k.c.save(); k.c.scale(g, g)
                        try:
                            return o_scr_(k, state, *a, **kw)
                        finally:
                            k.c.restore()
                return o_scr_(k, state, *a, **kw)
            out.append((rs_, "screen", o_scr_, screen_t))
    if name == "s6b" and ONE_STYLE[0]:                         # v13b: Don's ECU lower in the frame, so his line sits in
        import ss_sb as sb                                     # the wall over his scalp, not on his face
        o_d6 = sb.ds.don

        def don6(k, x, feet, *a, **kw):
            k.c.save(); k.c.translate(0, S6_DOWN)
            try:
                return o_d6(k, x, feet, *a, **kw)
            finally:
                k.c.restore()
        out.append((sb.ds, "don", o_d6, don6))
    if name == "s14b" and TAG14_HAND[0]:                       # v13 (Tomas 6 Dec): her blacked-out tag in her hand,
        import ss_sb as sb                                     # as in frame 0 (v12 cold test 2/2: "floats, no hand")
        import ss_anim6 as A6
        o_t14 = sb.tag2

        def tag14(k, x, y, s, *a, **kw):
            if (x, y) == (50, 164):
                return A6.tag_in_hand(k, x, y, s, kw.get("rot", 0.0), lambda: o_t14(k, x, y, s, *a, **kw), grip=TAG14_GRIP, wrist=TAG14_WRIST)
            return o_t14(k, x, y, s, *a, **kw)
        out.append((sb, "tag2", o_t14, tag14))
    if name == "s9b":                                          # v7: 9 is the opening's picture: the tag in her
        import ss_sb as sb                                     # canon pinch (it "floated, no hand" 1/2)
        import ss_anim6 as A6
        o_t = sb.tag2

        def tag2(k, x, y, s, *a, **kw):
            if (x, y) == (52, 160):
                return A6._held(k, "kissed", dy=S9_DY)
            return o_t(k, x, y, s, *a, **kw)
        out.append((sb, "tag2", o_t, tag2))
    if name == "s13b":                                         # v7: 13 in 11-12's frame too (its tag sat 6 lower
        import ss_sb as sb                                     # and 3 left, the table 20 lower: a jump at 32.0)
        o_scr, o_tt = sb.screen, sb.sss.table_top

        def screen13(k, tl, nm, draw):
            def d():
                k.c.translate(3, -6)
                return draw()
            return o_scr(k, tl, nm, d)

        def table_top(c, h, *a, **kw):
            return o_tt(c, h - 14 if h == 60 else h, *a, **kw)
        out += [(sb, "screen", o_scr, screen13), (sb.sss, "table_top", o_tt, table_top)]
    if name == "s12b":
        out += _s12b_same_frame() if S12_SAME else _s12b_on_kiss()
    if name == "s6b":
        import props_ss as props
        import ss_sb as sb
        o_sp = props.sparkle

        def sparkle(c, x, y, r, a=1.0):
            tl = sb.RAW_T - 13.0
            if r > 9 and not (FLASH[0] <= tl < FLASH[1]):          # the crown's flash (not the bg's small sparkle)
                return None
            if ONE_STYLE[0] and x > 40:                              # v13b: on his dome, moved down with him
                c.save(); c.translate(-14 if r > 9 else 0, S6_DOWN + (8 if r > 9 else 0))   # the flash off the tail
                try:
                    return o_sp(c, x, y, r, a)
                finally:
                    c.restore()
            return o_sp(c, x, y, r, a)
        out.append((props, "sparkle", o_sp, sparkle))
    if name == "s8b":
        out += _heart_beat()
    if name == "s15b":
        out += _s15_card()
        if HANDOVER[0]:
            out += _s15_handover()
    return out


HANDOVER = [True]   # v13b (Tomas 6 Dec, frame by frame: at 37.17 the robot's pose snapped and Pam's present slid off
#   her hands with nothing holding it; at 36.60 Don's lean switched in one drawing). The slide was v5's move to the
#   UNCLAIMED corner, whose card the wide shot no longer draws: a move with no meaning and no hand. Lesson 261(f),
#   simplify: her present stays in her hands, the robot stays standing. Lesson 1063: Don's lean over 4 drawings.
LEAN_RAMP = (1.20, 1.53)     # s15b time: Don's lean 0 -> 6 (it switched in one drawing at 1.2)


def _s15_handover():
    import ss_sb as sb
    import robot_ss as rs
    o_rob, o_don, o_pres, o_tag = rs.robot, sb.ds.don, sb.S.present, sb.sss.tag
    home = (sb.X["don"] + 2, sb.S.FEET - 112)

    def robot(k, x, feet, s=1.0, pose="stand", *a, **kw):
        if pose is rs.POSE_STAMP_DOWN:
            pose = "stand"
        return o_rob(k, x, feet, s, pose, *a, **kw)

    def present(k, x, y, w, h, *a, **kw):
        if a and a[-1] == 966:
            x, y, w, h = home[0], home[1], 64, 50
        return o_pres(k, x, y, w, h, *a, **kw)

    def tag(k, x, y, s, *a, **kw):
        if kw.get("rot") == 0.18 and abs(s - 1.0) <= 0.2001:
            x, y, s = home[0] + 28, home[1] - 38, 1.0
        return o_tag(k, x, y, s, *a, **kw)

    def don(k, x, feet, s=1.0, *a, **kw):
        if kw.get("lean") == 6:
            tl = sb.RAW_T - 28.8
            u = min(1.0, max(0.0, (tl - LEAN_RAMP[0]) / (LEAN_RAMP[1] - LEAN_RAMP[0])))
            kw["lean"] = 6 * u * u * (3 - 2 * u)
        return o_don(k, x, feet, s, *a, **kw)
    return [(rs, "robot", o_rob, robot), (sb.ds, "don", o_don, don), (sb.S, "present", o_pres, present),
            (sb.sss, "tag", o_tag, tag)]
