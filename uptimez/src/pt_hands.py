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
    if g == _HELD:                                                 # draw it into a group that is thrown away: hands_lr
        k.c.push_group()                                           # still logs this hand (its index and side in the shot),
        try:                                                       # so the other hand keeps its own side (9 Dec: a skipped
            return _orig_draw(k, "quiet", *a, **kw)                # hand shifted the indices: the gate found two right hands)
        finally:
            k.c.pop_group()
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


def ik2(hand, shoulder, l1, l2, side):
    """of_scenes.ik2, line for line (importing of_scenes pulls in client_of's patch of client_ob, which fails
    outside The Offer): the elbow of a two-bone arm with FIXED lengths; side picks the bend."""
    dx, dy = hand[0] - shoulder[0], hand[1] - shoulder[1]
    reach = math.hypot(dx, dy)
    if reach > 0.0:
        d = max(1e-6, min(reach, l1 + l2 - 0.5))
        ux, uy = dx / reach, dy / reach
    else:
        d = min(max(abs(l1 - l2) + 0.5, 1e-6), l1 + l2 - 0.5)
        ux, uy = 0.0, 1.0
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d); h = math.sqrt(max(0.0, l1 * l1 - a * a))
    return (shoulder[0] + ux * a - uy * h * side, shoulder[1] + uy * a + ux * h * side)


def kit_ik(p, s, side, tx, ty, x, feet, ln=48, max_reach=88.0, low=False):
    """kit arm angles (a1 upper, a2 fore relative) for kit.person's arm `side` toward screen (tx, ty), through the
    canon's of_scenes.ik2: two bones of fixed length (ln), the elbow OUT from the body, the reach capped so the
    elbow keeps a real bend (rules: "an elbow under about 20 deg that does not hang is a pole"). The hand lands
    short of a target out of reach (shorten the travel); returns (a1, a2), and the hand point it lands on."""
    bt = -300 * p["h"] + 78
    sh = (side * 40, bt + 14)
    t = ((tx - x) / s, (ty - feet) / s)
    dx, dy = t[0] - sh[0], t[1] - sh[1]
    r = math.hypot(dx, dy)
    if r > max_reach:
        t = (sh[0] + dx * max_reach / r, sh[1] + dy * max_reach / r)
    cands = [ik2(t, sh, ln, ln, sd) for sd in (1, -1)]
    el = max(cands, key=lambda e: e[1] if low else e[0] * side)     # low: lesson 262's ELBOW_RULE (the lower elbow); else away from the body
    a1 = math.degrees(math.atan2(el[0] - sh[0], el[1] - sh[1]))
    a2 = math.degrees(math.atan2(t[0] - el[0], t[1] - el[1])) - a1
    return (a1, a2), (x + t[0] * s, feet + t[1] * s)


def wrap_side(hand, elbow_dir, ang):
    """wrap_palm's `arm`: the side of the handle the forearm leaves on, in the handle's own frame."""
    lx = (math.cos(ang - math.pi / 2), math.sin(ang - math.pi / 2))
    return 1 if (elbow_dir[0] * lx[0] + elbow_dir[1] * lx[1]) >= 0 else -1



def bottle(k, hx, hy, w, seed=640, tall=1.0):
    """The pump bottle, upright, its body through the fist; the pump and nozzle above it."""
    c = k.c
    bw, bh = w * 0.95, w * 1.9 * tall
    rect(k, hx - bw / 2, hy - bh * 0.62, bw, bh, (0.80, 0.93, 0.96), seed, shadow=False, lw=1.8)
    rect(k, hx - bw * 0.22, hy - bh * 0.62 - w * 0.5, bw * 0.44, w * 0.5, (0.95, 0.95, 0.95), seed + 2, shadow=False, lw=1.5)
    rect(k, hx - bw * 0.22, hy - bh * 0.62 - w * 0.72, bw * 1.05, w * 0.24, (0.95, 0.95, 0.95), seed + 3, shadow=False, lw=1.5)


def new_order(k, sx, sy, sw, sh, u):
    """DON's new printout pushed over the screen from the right by his flat palm on it (row palm), a white shirt stub
    and cuff out of the right frame edge (close-ups: hand + short wrist stub at the frame's edge)."""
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
    skin = kit.PEOPLE["DON"]["skin"]
    hw = 84 * f                                                        # the palm, flat ON the sheet, pushing it left
    hx, hy = sw * 0.10, sh * 0.06                                      # (Tomas 9 Dec grill: "stumia delnu"; the same
    wx = hx + 0.62 * hw                                                # picture as frame 0: a palm on a printout)
    c.set_source_rgb(*INK); c.set_line_width(44 * f); c.set_line_cap(0)  # the shirt stub to the frame edge
    c.move_to(wx, hy); c.line_to(wx + 420 * f, hy); c.stroke()
    c.set_source_rgb(*dv.SHIRT); c.set_line_width(40 * f); c.move_to(wx + 2, hy); c.line_to(wx + 420 * f, hy); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(2); c.move_to(wx + 16 * f, hy - 20 * f); c.line_to(wx + 16 * f, hy + 20 * f); c.stroke()
    hp.draw(k, "palm", hx, hy, hw, skin, (-1.0, 0.0), 1)
    c.restore()




def grip(k, rec, prop, flip=1):
    """Row wrap_palm, attached the canon way (9 Dec: 'visi daiktų laikymai blogi'): the hand's wrist sits on the arm's
    end (hands_v6.wrap_wrist_anchor), the thing crosses the forearm (a fist holds across, never along it); the
    thing's direction comes from the arm, not from the scene. prop(c, cx, cy, ang, w) draws the thing with its axis
    at ang (pointing to its 'top') through the hand centre. Returns (cx, cy, ang, w)."""
    hx, hy, w, d = to_base(k, rec)
    w = w * 0.8
    a_d = math.atan2(d[1], d[0])                                     # along the forearm, toward the hand
    ang = a_d - flip * math.pi / 2                                    # the thing's axis: across the forearm
    side = flip                                                       # the wrist on the elbow's side (checked: anchor = arm end)
    ox, oy = side * 1.30 * w, 0.06 * w                                # hands_v6.wrap_wrist_anchor, inverted
    a = ang - math.pi / 2
    cx = hx - (ox * math.cos(a) - oy * math.sin(a))
    cy = hy - (ox * math.sin(a) + oy * math.cos(a))
    return cx, cy, ang, w, side
