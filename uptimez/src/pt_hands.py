"""Canon hands for Prompt Telephone (the loop and its canon sheets), Tomas 9 Dec: "rankas pagal kanoną".
canon_hands.setup() once; a rig's hand on a wrist that holds a prop is recorded, not drawn (_HELD), and the prop's
row draws the one hand on that wrist (wrap_palm, clutch). Rows: docs/rules-hands-and-phones.md (uptimez canon)."""
import math
import kit
from kit import INK, rect
import hands_ps as hp
import canon_hands
import don_v4 as dv

canon_hands.setup()
_HELD = "_held"                                                    # the rig's hand is recorded, not drawn: the prop's
_orig_draw = hp.draw                                               # wrap_palm draws the one hand on that wrist


def _draw(k, g, *a, **kw):
    if g == _HELD:
        return None
    return _orig_draw(k, g, *a, **kw)


hp.draw = _draw


def last_hand(arm=1):
    """The rig's recorded hand on screen side `arm`: (matrix, hx, hy, w, d)."""
    for m, (g, hx, hy, w, skin, d, a) in reversed(hp.DRAWN):
        if a == arm:
            return m, hx, hy, w, d
    return None


def held(k, rec, ang, draw_prop, skin):
    """wrap_palm round a prop at a rig's recorded hand: back, the prop (in the hand's frame), front."""
    m, hx, hy, w, d = rec
    c = k.c
    c.save(); c.set_matrix(m)
    canon_hands.wrap_palm(c, hx, hy, w * 0.8, ang, skin, 1, "back")
    draw_prop(c, hx, hy, ang)
    canon_hands.wrap_palm(c, hx, hy, w * 0.8, ang, skin, 1, "front")
    c.restore()


def to_base(k, rec):
    """A recorded hand in this frame's user space: (x, y, w, d)."""
    import cairo
    m, hx, hy, w, d = rec
    X, Y = m.transform_point(hx, hy)
    inv = cairo.Matrix(*k.c.get_matrix()); inv.invert()
    ux, uy = inv.transform_point(X, Y)
    sc = math.sqrt(abs(m.xx * m.yy - m.xy * m.yx)) / math.sqrt(abs(k.c.get_matrix().xx * k.c.get_matrix().yy))
    return ux, uy, w * sc, d


def kit_ik(p, s, side, tx, ty, x, feet, ln=48):
    """kit arm angles (a1 upper, a2 relative fore) putting kit.person's hand at screen (tx, ty)."""
    bt = -300 * p["h"] + 78
    sx, sy = side * 40, bt + 14
    vx, vy = (tx - x) / s - sx, (ty - feet) / s - sy
    D = min(math.hypot(vx, vy), 2 * ln - 0.5)
    base = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * ln)))
    a1 = base - side * al
    return a1, 2 * side * al



def bottle(k, hx, hy, w, seed=640):
    """The pump bottle, upright, its body through the fist; the pump and nozzle above it."""
    c = k.c
    bw, bh = w * 0.95, w * 1.9
    rect(k, hx - bw / 2, hy - bh * 0.62, bw, bh, (0.80, 0.93, 0.96), seed, shadow=False, lw=1.8)
    rect(k, hx - bw * 0.22, hy - bh * 0.62 - w * 0.5, bw * 0.44, w * 0.5, (0.95, 0.95, 0.95), seed + 2, shadow=False, lw=1.5)
    rect(k, hx - bw * 0.22, hy - bh * 0.62 - w * 0.72, bw * 1.05, w * 0.24, (0.95, 0.95, 0.95), seed + 3, shadow=False, lw=1.5)


def new_order(k, sx, sy, sw, sh, u):
    """DON's new printout slides over the screen from the right: row clutch on the sheet's side edge, a white shirt
    stub and cuff out of the right frame edge (close-ups: hand + short wrist stub at the frame's edge)."""
    c = k.c
    px = sx + sw * (1.15 - 0.70 * u)
    py = sy + sh * 0.55
    c.save(); c.translate(px, py); c.rotate(-0.10)
    rect(k, -sw * 0.32, -sh * 0.42, sw * 0.64, sh * 0.84, (1, 1, 1), 3140, lw=2)
    c.set_source_rgb(0.7, 0.72, 0.76); c.set_line_width(2.4)
    for i in range(6):
        c.move_to(-sw * 0.24, -sh * 0.28 + i * sh * 0.1); c.line_to(sw * (0.2 - 0.04 * (i % 2)), -sh * 0.28 + i * sh * 0.1)
        c.stroke()
    f = sw / 450                                                      # everything scales with the screen
    ex, ey = sw * 0.32, 0.0                                            # the sheet's right edge, middle
    skin = kit.PEOPLE["DON"]["skin"]
    c.set_source_rgb(*INK); c.set_line_width(44 * f); c.set_line_cap(0)  # the shirt stub to the frame edge
    c.move_to(ex + 18 * f, ey); c.line_to(ex + 400 * f, ey); c.stroke()
    c.set_source_rgb(*dv.SHIRT); c.set_line_width(40 * f); c.move_to(ex + 20 * f, ey); c.line_to(ex + 400 * f, ey); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(2); c.move_to(ex + 34 * f, ey - 20 * f); c.line_to(ex + 34 * f, ey + 20 * f); c.stroke()
    canon_hands.clutch(k, ex, ey, 34 * f, skin, 1)
    c.restore()


