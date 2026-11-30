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
ARM_SHOULDER = {"s11b": (106.0, 26.0), "s12b": (106.0, 26.0), "s15b": (106.0, 104.0)}   # where the robot's arm enters at the
#   frame's right edge (98-unit space); in the APPROVED insert it comes in level, beside the cards, not down across them
ARM = (0.62, 0.64, 0.68)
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
    ex, ey = (sx + tx) / 2 + 6, min(sy, ty) - 14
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
    for t0, t1, y0, y1 in lines:
        u = max(0.0, min(1.0, (tl - t0) / (t1 - t0)))
        pts.append((t0, t1, x0 + 34 * sc * u, (y0 + y1) / 2))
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
                out = draw()
                _pencil_hand(k, tl)
                return out
            return o_screen(k, tl, nm, d)
        sb.screen = screen8
    if name in ARM_SHOTS:
        o_stamp = rs.stamp_prop

        def stamp(k, x, y, s=1.0, state="up", rot=0.0, seed=0):
            o_stamp(k, x, y, s, state, rot, seed)
            _arm_to(k, x, y, s, ARM_SHOULDER[name])
        saved.append((rs, "stamp_prop", o_stamp))
        rs.stamp_prop = stamp
        if name == "s15b":                                     # ss_anim5's insert wrapper calls its own saved copy
            import ss_anim5 as M5
            saved.append((M5, "_stamp0", M5._stamp0))
            M5._stamp0 = stamp
    try:
        yield
    finally:
        for mod, attr, old in reversed(saved):
            setattr(mod, attr, old)
        _M98[0] = None
