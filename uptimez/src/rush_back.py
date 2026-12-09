"""RUSH from behind (canon sheet, Tomas 9 Dec: "paruošk Rush nugaros lapą"). For the over-the-shoulder shots of
the Prompt Telephone loop: 2/2 cold viewers could not tell who typed "Bald." and 2/2 called the NO finger from the
bottom edge "a pole"; the rules want the owner in the shot, the back is enough.

Built from RUSH v3's OWN rig measures (kit.person, rush_v3), as backs_on5 built Father and the Client, not from
another character's back (pt_ots v1 used Don's back from Daddy's Home: shoulders three heads wide; RUSH's head is
as wide as his shoulders):
  head r 50 at body_top - 44; the body 86 wide, tapered to 94 at the hem; shoulders (arm roots) at +-40,
  body_top + 14; arms two bones of 48, the upper 19 wide, the forearm 15, the series hand at 17 x 1.15;
  legs: rush_v3._trousers (waist at 45 % of the body), belt, shoes from the heel; the 5 deg hurry lean, mirrored.
From behind: no tie, pens or badge (all on his front); the hair covers the back of the head down to a bumpy nape,
sideburns over the ears; small ears (new: kit draws none in front, a back without ears reads as a ball); the
collar band; the shirt's yoke seam; the cowlick mirrored (up in a panic, the usual curl otherwise).

  rush_back(k, x, feet, s, arms=None, face="neutral", legs=True)
    arms: {side: (a1, a2)} kit angles (0 = down, + = screen right), side -1 screen left, +1 screen right;
          or {side: ("to", tx, ty, shape)}: the hand to a screen point by canon_hands.arm_ik, elbow "out".
    Returns {"head": (x, y), "arms": [(shoulder, elbow, hand)] on screen} (for canon_hands.arm_check).
"""
import math
import kit
import hands_ps as hp
import canon_hands
import rush_v3 as rv
from kit import INK, cut, rect, ellipse

SKIN = kit.PEOPLE["RUSH"]["skin"]
HAIR = kit.PEOPLE["RUSH"]["hair"]
SHADE = (0.80, 0.81, 0.86)
LN, W_UP, W_FORE = 48, 19, 15
PANIC = {"panic", "shock", "frantic"}


def _limb(c, a, b, w0, w1, col, extra=0.0):
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(ang), math.cos(ang)
    h0, h1 = w0 / 2 + extra, w1 / 2 + extra
    c.new_path()
    c.move_to(a[0] + nx * h0, a[1] + ny * h0); c.line_to(b[0] + nx * h1, b[1] + ny * h1)
    c.line_to(b[0] - nx * h1, b[1] - ny * h1); c.line_to(a[0] - nx * h0, a[1] - ny * h0); c.close_path()
    c.set_source_rgb(*col); c.fill()
    c.new_path(); c.arc(a[0], a[1], h0, 0, 2 * math.pi); c.fill()
    c.new_path(); c.arc(b[0], b[1], h1, 0, 2 * math.pi); c.fill()


def _arm(k, sh, el, hd, side, shape="quiet"):
    """Rig units. Outlines of both bones first, then the colour: one shape with a round elbow; a cuff line."""
    c = k.c
    L_ = math.hypot(hd[0] - el[0], hd[1] - el[1]) or 1.0
    d = ((hd[0] - el[0]) / L_, (hd[1] - el[1]) / L_)
    wr = (hd[0] - d[0] * 6, hd[1] - d[1] * 6)
    for e, col in ((2.0, INK), (0.0, rv.SHIRT)):
        _limb(c, sh, el, W_UP, W_FORE + 1, col, e)
        _limb(c, el, wr, W_FORE + 1, W_FORE, col, e)
    ang = math.atan2(hd[1] - el[1], hd[0] - el[0]) - math.atan2(sh[1] - el[1], sh[0] - el[0])
    if abs(math.remainder(ang, 2 * math.pi)) < math.radians(165):                   # a crease inside a real bend
        c.set_source_rgb(*SHADE); c.set_line_width(1.4); c.set_line_cap(1)
        mx, my = (sh[0] + hd[0]) / 2, (sh[1] + hd[1]) / 2
        vx, vy = mx - el[0], my - el[1]; n = math.hypot(vx, vy) or 1
        c.new_path(); c.move_to(el[0] + vx / n * 3, el[1] + vy / n * 3); c.line_to(el[0] + vx / n * 8, el[1] + vy / n * 8); c.stroke()
        c.set_line_cap(0)
    n_ = (-d[1], d[0])
    cx_, cy_ = wr[0] - d[0] * 5, wr[1] - d[1] * 5
    c.set_source_rgb(*INK); c.set_line_width(1.4); c.new_path()
    c.move_to(cx_ + n_[0] * 8, cy_ + n_[1] * 8); c.line_to(cx_ - n_[0] * 8, cy_ - n_[1] * 8); c.stroke()
    hp.draw(k, shape, hd[0], hd[1], 17 * 1.15, SKIN, d, side)


def _trousers_back(k, waist):
    """rush_v3._trousers seen from behind (Tomas 9 Dec: the front pair's dark fly gap read as a split seat): one
    seat across both legs, the centre seam, two back pockets, the legs parting only below the seat, the shoes from
    the heel (no toe shine)."""
    c = k.c
    crotch = waist * 0.52                                                 # where the legs part (y up is negative)
    cut(k, [(-47, waist), (47, waist), (47, -18), (8, -22), (6, crotch), (-6, crotch), (-8, -22), (-47, -18)],
        rv.TROUSER, shadow=False, lw=2)
    c.set_source_rgb(*rv.TROUSER_GAP); c.set_line_width(1.8)
    c.new_path(); c.move_to(0, waist + 4); c.line_to(0, crotch + 2); c.stroke()          # the seat's centre seam
    c.new_path(); c.move_to(-31, crotch - 4); c.curve_to(-18, crotch + 4, -8, crotch + 2, -2, crotch - 2); c.stroke()
    c.new_path(); c.move_to(31, crotch - 4); c.curve_to(18, crotch + 4, 8, crotch + 2, 2, crotch - 2); c.stroke()
    for sx in (-1, 1):                                                    # back pockets
        c.new_path(); c.rectangle(sx * 27 - 11, waist + 12, 22, 18); c.stroke()
    for sx in (-1, 1):                                                    # shoes from the heel
        cut(k, [(sx * 44, -2), (sx * 43, -16), (sx * 10, -18), (sx * 9, -2), (sx * 12, 0), (sx * 42, 0)],
            rv.SHOE, shadow=False, lw=1.8)
        c.set_source_rgba(0, 0, 0, 0.55); c.set_line_width(2)
        c.new_path(); c.move_to(sx * 42, -5); c.line_to(sx * 11, -5); c.stroke()         # the heel's edge


def rush_back(k, x, feet, s=1.0, arms=None, face="neutral", legs=True, lean=True, reach_away=False, min_reach=None):
    c = k.c
    arms = arms or {-1: (-8, 0), 1: (8, 0)}                              # hanging a little out, as in front
    bt = -300 * kit.PEOPLE["RUSH"]["h"] + 78
    hy = bt - 44
    c.save(); c.translate(x, feet)
    if lean:
        c.rotate(math.radians(-rv.LEAN))                                  # his hurry, seen from behind
    c.scale(s, s)
    m = c.get_matrix()
    out_arms = []
    waist = bt * 0.45                                                     # ALWAYS: the shirt ends at the belt, the
    _trousers_back(k, waist)                                              # trousers below it (legs=False once ran the
    rect(k, -45, waist - 6, 90, 11, rv.BELT, 7061, shadow=False, lw=1.6)  # shirt to the feet: v1's "white tube to the
    for bx in (-30, 0, 30):                                               # floor" again, Tomas 9 Dec)
        rect(k, bx - 2, waist - 8, 4, 14, rv.BELT, 7062 + bx, shadow=False, lw=1.0)
    body = [(-39, bt), (39, bt), (46, waist - 4), (-46, waist - 4)]
    cut(k, body, rv.SHIRT, shadow=False, lw=2.2)                          # the shirt's back
    c.set_source_rgb(*SHADE); c.set_line_width(1.6)                      # the yoke seam and a centre pleat
    c.new_path(); c.move_to(-36, bt + 20); c.curve_to(-12, bt + 26, 12, bt + 26, 36, bt + 20); c.stroke()
    c.new_path(); c.move_to(0, bt + 25); c.line_to(0, bt + 60); c.stroke()
    drawn = []
    for side in (-1, 1):                                                  # the arms over the back (from behind they
        sh = (side * 40, bt + 14)                                         # hang beside it, or reach away past the head)
        a = arms.get(side, (side * -8, 0))
        if a[0] == "at":                                                  # a target in rig units (x from his centre,
            el, hd = canon_hands.arm_ik(sh, (a[1], a[2]), LN, LN, elbow=a[4] if len(a) > 4 else "out", side=side)
            shape = a[3]
        elif a[0] == "to":
            inv = cairo_inv(m)
            tx, ty = inv(a[1], a[2])
            if min_reach:                                                 # opt-in: a reach that passes the shoulder
                d_ = math.hypot(tx - sh[0], ty - sh[1]) or 1e-6           # keeps the hand this far out (x a bone), so
                if d_ < min_reach * LN:                                   # the elbow never folds under the corridor
                    tx, ty = sh[0] + (tx - sh[0]) / d_ * min_reach * LN, sh[1] + (ty - sh[1]) / d_ * min_reach * LN
            el, hd = canon_hands.arm_ik(sh, (tx, ty), LN, LN, elbow=a[4] if len(a) > 4 else "out", side=side)
            shape = a[3]
        else:
            r1 = math.radians(a[0]); r12 = math.radians(a[0] + a[1])
            el = (sh[0] + math.sin(r1) * LN, sh[1] + math.cos(r1) * LN)
            hd = (el[0] + math.sin(r12) * LN, el[1] + math.cos(r12) * LN)
            shape = "quiet"
        drawn.append((sh, el, hd, side, shape))
        out_arms.append(tuple(c.user_to_device(*p) for p in (sh, el, hd)))
    if reach_away:                                                        # reaching away from us (the keyboard): the
        for a_ in drawn:                                                  # head covers the hands' far side
            _arm(k, *a_)
    cut(k, [(-26, bt - 4), (0, bt + 6), (26, bt - 4), (24, bt + 8), (0, bt + 14), (-24, bt + 8)], rv.SHIRT,
        shadow=False, lw=1.8)                                             # the collar band
    for sx in (-1, 1):                                                    # the ears (small, kit's head r 50)
        ellipse(k, sx * 49, hy + 4, 7, 11, SKIN, 7100 + sx, shadow=False, lw=1.8)
    ellipse(k, 0, hy, 50, 50, SKIN, 7110, shadow=True)                    # kit's head (its shadow)
    c.save()                                                              # the hair over the back of the head: inside
    c.new_path(); c.arc(0, hy, 50, 0, 2 * math.pi); c.clip()              # the head's outline, down to a bumpy nape
    c.set_source_rgb(*HAIR); c.paint()
    nape = [(52, hy + 18), (40, hy + 27), (28, hy + 22), (16, hy + 30), (4, hy + 24), (-8, hy + 31), (-20, hy + 24),
            (-32, hy + 29), (-44, hy + 20), (-52, hy + 16), (-60, hy + 60), (60, hy + 60)]
    cut(k, nape, SKIN, shadow=False, outline=False)
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(2); c.set_line_join(1)
    c.new_path(); c.move_to(*nape[0])
    for q in nape[1:10]:
        c.line_to(*q)
    c.stroke(); c.set_line_join(0)
    c.new_path(); c.arc(0, hy, 50, 0, 2 * math.pi); c.set_line_width(2.4); c.stroke()     # the head's outline again
    for sx in (-1, 1):                                                    # the sideburns over the ears' tops
        cut(k, [(sx * 50, hy - 4), (sx * 52, hy + 6), (sx * 46, hy + 10), (sx * 45, hy - 2)], HAIR, shadow=False, lw=1.4)
    c.set_source_rgba(1, 1, 1, 0.13); c.set_line_width(4); c.set_line_cap(1)          # a sheen on the crown
    c.new_path(); c.arc(8, hy - 14, 28, 3.8, 4.7); c.stroke(); c.set_line_cap(0)
    lock = ([(7, hy - 50), (2, hy - 86), (-6, hy - 84), (-8, hy - 50)] if face in PANIC
            else [(7, hy - 50), (-4, hy - 82), (-14, hy - 72), (-8, hy - 50)])  # rush_v3's cowlick, mirrored
    cut(k, lock, HAIR, shadow=False, lw=1.8)
    if not reach_away:                                                    # hanging or raised: beside the head, in front
        for a_ in drawn:
            _arm(k, *a_)
    head = c.user_to_device(0, hy)
    c.restore()
    return {"head": head, "arms": out_arms}


def cairo_inv(m):
    import cairo
    inv = cairo.Matrix(*m); inv.invert()
    return inv.transform_point
