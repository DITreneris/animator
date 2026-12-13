"""Raises for Everyone v5, joke A (Tomas 13 Dec: "darom A", "taip planuojam ir darom"): replaces v4's cold open and
the start of shot 1 (0-2.6 s). The first joke is physical and lands by 0:01: Don slaps the form so hard the turkey
jumps, its right leg flies, and he catches it without looking, grinning at his staff; he bites it after "Sign here."

Rows (tg-hand-jobs-v1.md): Don's screen-right hand palm (raised, then flat on the form), his screen-left hand quiet,
palm (the reach), fist round the bone (the catch, the bite). Arms: two bones of 48 solved with the elbow LOW and
checked by tg_canon._arm_faults (the canon's arm_check plus Tomas's no-arm-across-the-body rule).
Set: the canon office (tg_room, XD 420), the party table, FORM0 (v4's form mark) and the turkey on its mark.
Camera: one medium shot, Don, the turkey, the form and the robot whole; nothing at the edges.
Times are this shot's local seconds; the voice is v2's ("Raises for everyone! Sign here." from 0.10)."""
import math

import kit
import anim
from anim import ease, lerp, clamp

import don_tg as dt
import robot_tg as rt
import tg_sb as sb
import tg_set as ts
import tg_props5 as tp
import tg_canon

CAM = (538.0, 615.0, 1.48)            # dead zones (13 Dec): the form and the slam's star were under the button rail
#                                       (x to 507) at v8b's (517, 620, 1.62); a touch wider, centred right
CAM_V8B = (517.0, 620.0, 1.62)        # S2 (Tomas 13 Dec): the slap on the form, the turkey and Don on their marks,
#                                       Don big; the robot is not in this shot (he stands right behind Don's
#                                       shoulder, 565-735, over the form: no frame holds the form without him)
ROBOT_IN_A = False                    # he is at the table from s4 on (exception: SET_AIR, reason above)
DUR = 2.6
# A1 (Tomas 13 Dec, after the 10 fps cold strip 2/2: "no slap seen, his hand rests on a card", "the leg crosses his
# eye", "frames 8-14 a hold, no payoff"): a visible wind-up, a slam with an impact star, a pop at the socket, a low
# arc clear of his face, and the payoff: he bites the leg he caught.
T_WIND0, T_WIND1 = 0.20, 0.38      # frame 0's raised palm held, then up high (3 engine steps at 12 fps)
T_SLAP, T_HIT = T_WIND1, 0.48      # the slam: down onto the form
T_FLY0, T_FLY1 = 0.50, 1.02        # the leg pops off the turkey, lands in his hand
T_LINE = 1.50                      # his line after the bite (sound step)
T_REACH0 = 0.70                    # the left hand rises (open) to meet it
T_BITE0, T_BITE1 = 99.0, 99.0      # A1 bite: two failed tries (the leg left the hand, then sat at his chest): options to Tomas
T_CHEW1 = 1.45                     # chewing, then smug
T_SHOWMAN = 1.6                    # the wide (tg_wide5.A_CUT): his line, the showman
T_PAYOFF = 1.15                    # without the bite: the smug look and a glint on the raised leg
APEX = 18.0                        # a low hop sideways: the leg (about 60 long) passes under his chin, never over it

S = 1.0
X_DON, FEET = float(sb.X["don"]), float(sb.DON_FEET)
H_DON = kit.PEOPLE["DON"]["h"]
BT = -300 * H_DON + 78
SH_L, SH_R = (-40.0, BT + 14), (40.0, BT + 14)
LN = 48.0


def _d(a):
    return math.sin(math.radians(a)), math.cos(math.radians(a))


def ik(shoulder, target, side):
    """kit's (a1, a2) for a hand at target (rig units), the elbow LOW; side 0 screen-left, 1 screen-right."""
    vx, vy = target[0] - shoulder[0], target[1] - shoulder[1]
    D = min(math.hypot(vx, vy), 2 * LN * math.sin(math.radians(139) / 2))
    angD = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * LN)))
    best = None
    for sg in (1, -1):
        b1 = angD + sg * al
        if best is None or math.cos(math.radians(b1)) > math.cos(math.radians(best[0])):
            best = (b1, -2 * sg * al)
    return best


def solve(shoulder, target, side):
    """The arm whose hand is nearest the target among those that pass tg_canon._arm_faults (the canon's ELBOW, FOLD,
    TUCK and the no-arm-across-the-body rule), on a 1-degree grid: the same search as tg_canon.fixed_pose."""
    tx, ty = target[0] - shoulder[0], target[1] - shoulder[1]
    best = None
    for c1 in range(-180, 181):
        for c2 in range(-145, 146):
            f, h = tg_canon._arm_faults(c1, c2, side)
            if f:
                continue
            dd = (h[0] - tx) ** 2 + (h[1] - ty) ** 2
            if best is None or dd < best[0]:
                best = (dd, float(c1), float(c2))
    return best[1], best[2]


def solve_dir(shoulder, target, side, lo, hi):
    """solve(), with the forearm's screen direction (degrees, -90 straight up) kept between lo and hi: the canon
    palm reads open only with a steep forearm (tested 13 Dec: -90..-70 open; -50..-30 the fingers bunch, a fist)."""
    tx, ty = target[0] - shoulder[0], target[1] - shoulder[1]
    best = None
    for c1 in range(-180, 181):
        for c2 in range(-145, 146):
            sx, sy = _d(c1 + c2)
            fd = math.degrees(math.atan2(sy, sx))
            if not lo <= fd <= hi:
                continue
            f, h = tg_canon._arm_faults(c1, c2, side)
            if f:
                continue
            dd = (h[0] - tx) ** 2 + (h[1] - ty) ** 2
            if best is None or dd < best[0]:
                best = (dd, float(c1), float(c2))
    return best[1], best[2]


def to_rig(wx, wy):
    return (wx - X_DON) / S, (wy - FEET) / S


FORM = sb.FORM0                                          # v4's form mark on the table
RAISE_R = solve_dir(SH_R, (SH_R[0] + 22, SH_R[1] - 18), 1, -108, -80)   # frame 0: an open palm up beside his
#                                                     shoulder (P0, review 13 Dec: it read as a fist), elbow low
SLAP_R = solve(SH_R, to_rig(FORM[0], FORM[1] - 16), 1)      # the wrist just above the form: the palm flat on it
RAISE_HI = solve_dir(SH_R, (SH_R[0] + 30, SH_R[1] - 88), 1, -115, -78)   # A1: the wind-up, the palm up over his head
QUIET_L = (-8.0, 0.0)
CATCH_L = solve(SH_L, (SH_L[0] - 55, SH_L[1] - 20), 0)   # A1: raised, shoulder high (was +40: the leg sat over the turkey)      # O3's lean in O4 (Tomas 13 Dec): out to his side,
#                                                            elbow low, the leg leaning out like a trophy
BITE_L = solve(SH_L, (SH_L[0] + 6, SH_L[1] + 26), 0)        # the fist at his chest on his own side; the leg
#                                                            reaches his mouth (two bones cannot: elbow low, 40+)
MOUTH = (X_DON, FEET + sb.DON_HY * S + 30 * S)


def check_poses():
    out = {}
    for name, (a1, a2), side in (("RAISE_R", RAISE_R, 1), ("SLAP_R", SLAP_R, 1), ("CATCH_L", CATCH_L, 0),
                                 ("BITE_L", BITE_L, 0)):
        out[name] = tg_canon._arm_faults(a1, a2, side)[0]
    return out


def _corridor(a1, a2, side):
    """An in-between keeps the canon's corridor: if the tween crosses a straight or a tight elbow, the bend is held
    at 76-140 (the hand moves a little short of the straight line); a hanging rest (|a1|, |a2| small) is left alone."""
    if abs(a1) < 12 and abs(a2) < 12:
        return a1, a2
    inner = 180.0 - abs(a2)
    sg = 1.0 if a2 >= 0 else -1.0
    if a2 == 0:
        sg = -1.0 if side == 0 else 1.0
    if inner > 140.0:
        a2 = sg * 40.0
    elif inner < 76.0:
        a2 = sg * 104.0
    return a1, a2


def pose_at(t):
    p, jobs = _pose_at(t)
    l = _corridor(p[0], p[1], 0)
    r = _corridor(p[2], p[3], 1)
    return l + r, jobs


def _pose_at(t):
    """(left a1, a2, right a1, a2) and the jobs (left, right) at local time t."""
    if t < T_WIND0:
        r, rj = RAISE_R, "palm"
    elif t < T_WIND1:
        r = tuple(lerp(a, b, ease((t - T_WIND0) / (T_WIND1 - T_WIND0))) for a, b in zip(RAISE_R, RAISE_HI))
        rj = "palm"
    elif t < T_HIT:
        v = (t - T_WIND1) / (T_HIT - T_WIND1)
        r = tuple(lerp(a, b, v * v) for a, b in zip(RAISE_HI, SLAP_R))      # accelerating down
        rj = "palm"
    else:
        r, rj = SLAP_R, "palm"
    if t < T_REACH0:
        l, lj = QUIET_L, "quiet"
    elif t < T_FLY1:
        v = ease(clamp((t - T_REACH0) / (T_FLY1 - 0.05 - T_REACH0)))
        vb = ease(clamp(v * 2.5))                       # the elbow bends first, then the arm rises: no straight
        l, lj = (lerp(QUIET_L[0], CATCH_L[0], v), lerp(QUIET_L[1], CATCH_L[1], vb)), "palm"   # in-between
    elif t < T_BITE0:
        l, lj = CATCH_L, "fist"
    else:
        v = ease(clamp((t - T_BITE0) / (T_BITE1 - T_BITE0)))
        l, lj = tuple(lerp(a, b, v) for a, b in zip(CATCH_L, BITE_L)), "fist"
    return (l[0], l[1], r[0], r[1]), (lj, rj)


def _catch_grip():
    """Where the held leg sits at the catch (world, its bone end and angle): the flight ends exactly there."""
    import cairo
    sc = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)), 0)
    GRIP[0] = (0.0, 0.0)                                  # placeholder while the scratch frame is drawn
    draw(sc, T_FLY1)
    return LAST_HELD[0]


GRIP = [None]
HELD_ANG = -165.0                       # the leg pointing up-in from his fist (the held drawing's angle)


def _hand_world(pose, side):
    sh = SH_L if side == 0 else SH_R
    a1, a2 = pose[2 * side], pose[2 * side + 1]
    ex, ey = sh[0] + _d(a1)[0] * LN, sh[1] + _d(a1)[1] * LN
    return X_DON + (ex + _d(a1 + a2)[0] * LN) * S, FEET + (ey + _d(a1 + a2)[1] * LN) * S


LAST_HELD = [None]                      # (x, y, angle) of the held leg as last drawn (world)
LIFT = (1.35, 1.75)                     # P1: the leg rises a little on "everyone!"


def held_pose(t):
    """The catch pose, with the wrist's give (P1: 8 degrees down and back over 0.15 s) and the lift on the line.
    A1: from T_BITE0 the left arm goes on to BITE_L (_pose_at's lerp), so the leg reaches his mouth."""
    l1, l2 = CATCH_L
    if t >= T_BITE0:
        p, _j = _pose_at(t)
        return _corridor(p[0], p[1], 0) + tuple(SLAP_R)
    give = 8.0 * math.sin(math.pi * clamp((t - T_FLY1) / 0.15))
    lift = 0.0                                   # v6: no lift on the line (it raised the leg into his line's box)
    return _corridor(l1 - lift, l2 + give, 0) + tuple(SLAP_R)   # the lift from the shoulder: the elbow keeps its bend


def face_at(t):
    """P1 (review 13 Dec): a brow up before the slap ("smug": one brow up), the grin through the flight and the catch,
    a proud smirk on his line ("smug" again). The rig's own faces; nothing theatrical."""
    if t < T_HIT:
        return "smug"
    if t < T_BITE1 and t < T_PAYOFF:
        return "grin"
    if t < T_CHEW1 and T_BITE1 < 99:
        return "chew"
    if t < T_SHOWMAN:
        return "wink"                            # Tomas 13 Dec (face map): the payoff is a wink (don_mf's "wink")
    return "showman"                             # the wide: "Raises for everyone!" with the pitchman's grin (don_ss)


def shoulder_dip(t):
    """P0: on the hit his shoulders drop 4 px and come back (2 frames down, 3 up)."""
    v = t - T_HIT
    if 0 <= v < 2 / 30.0:
        return 4.0 * v / (2 / 30.0)
    if 2 / 30.0 <= v < 5 / 30.0:
        return 4.0 * (1 - (v - 2 / 30.0) / (3 / 30.0))
    return 0.0


def eyes_at(t):
    """P1 (review 13 Dec): the grin stays, the pupils go to the flying leg and back to his staff; the head never turns."""
    staff = (-0.6, 0.4)
    if T_FLY0 + 0.05 <= t < T_FLY1 - 0.15:
        p0 = tp.leg_start(ts.POS["turkey"], ts.TABLE_TOP + 12)
        v = (t - T_FLY0) / (T_FLY1 - T_FLY0)
        x, y = fly_xy(p0, GRIP[0], v)
        hx, hy = X_DON, FEET + sb.DON_HY * S
        dx, dy = x - hx, y - hy
        n = math.hypot(dx, dy) or 1.0
        return (dx / n, dy / n)
    return staff


def held_leg(k, rec, bites=0):
    """P0 (review 13 Dec: the fingers read as one knot): the hold that must read is wrap_palm (rules: "A hold that
    must read"), attached the canon way (canon_hands.grip, as I Will Replace You v3's wrench): the palm's back, the leg
    across the forearm, the four fingers and the thumb in front."""
    import canon_hands as ch
    import cairo
    m, hx, hy, w, d, skin = rec
    X, Y = m.transform_point(hx, hy)
    inv = cairo.Matrix(*k.c.get_matrix()); inv.invert()
    ux, uy = inv.transform_point(X, Y)
    cx, cy, ang, ww, side = ch.grip(ux, uy, w, d, 1)
    if math.sin(ang) > 0:                                  # the leg's meat up (its axis toward the head)
        cx, cy, ang, ww, side = ch.grip(ux, uy, w, d, -1)
    ch.wrap_palm(k.c, cx, cy, ww, ang, skin, side, "back")
    a = math.degrees(ang)
    bx, by = cx - math.cos(ang) * 10, cy - math.sin(ang) * 10
    dt.turkey_leg(k, bx, by, S, a, bites, 4541)
    ch.wrap_palm(k.c, cx, cy, ww, ang, skin, side, "front")
    LAST_HELD[0] = (bx, by, a)


def fly_xy(p0, p1, v):
    """the leg's path: x eased out (it leaves sideways, away from his face), y a low arc (APEX)"""
    xe = 1 - (1 - v) ** 3                                # sideways first: off his face's column within 0.15
    ye = 1 - (1 - v) ** 2                                # and up at once: a diagonal away from his face, never
    return p0[0] + (p1[0] - p0[0]) * xe, p0[1] + (p1[1] - p0[1]) * ye - 4 * APEX * v * (1 - v)   # back over the bird


def star(k, x, y, r, col=(1.0, 0.86, 0.25)):
    """a comic impact star (8 points), outlined"""
    c = k.c
    c.save(); c.translate(x, y)
    for i in range(16):
        a = math.pi * i / 8 - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.45
        (c.move_to if i == 0 else c.line_to)(math.cos(a) * rr, math.sin(a) * rr)
    c.close_path()
    c.set_source_rgb(*col); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(2.2); c.stroke()
    c.restore()


def puff(k, x, y, v):
    """the pop at the socket: three small clouds swelling and fading, and two short lines"""
    c = k.c
    a = 1.0 - v
    for dx, dy, r in ((-8, -4, 9), (6, -10, 8), (10, 2, 7)):
        c.set_source_rgba(1, 1, 1, 0.9 * a); c.arc(x + dx * (1 + v), y + dy * (1 + v), r * (0.6 + v), 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*kit.INK, a); c.set_line_width(2.2); c.set_line_cap(1)
    for ang in (-2.4, -0.8):
        c.move_to(x + math.cos(ang) * 16, y + math.sin(ang) * 16)
        c.line_to(x + math.cos(ang) * 26, y + math.sin(ang) * 26); c.stroke()


def turkey_hop(t):
    """The turkey's jump on the slap: up 22 and back with one small bounce."""
    if t < T_HIT:
        return 0.0
    v = t - T_HIT
    if v < 0.22:
        return -34 * math.sin(math.pi * v / 0.22)               # A1: a bigger jump
    if v < 0.34:
        return -8 * math.sin(math.pi * (v - 0.22) / 0.12)
    return 0.0


def draw(k, t, mouth=None):
    """The whole shot at local time t, in the world (call under ts.with_cam(c, CAM))."""
    if GRIP[0] is None:
        GRIP[0] = _catch_grip()
    sb.room(k, t)
    if ROBOT_IN_A:
        rt.robot(k, sb.X["robot"], ts.FEET_BACK, 1.0, "stand", "eager", seed=97)
    pose, jobs = pose_at(t)
    leg = None
    if t >= T_FLY1:
        ang = HELD_ANG
        if t >= T_BITE0:                                 # the leg turns from his fist to his mouth
            hx, hy = _hand_world(pose, 0)
            to_mouth = math.degrees(math.atan2(MOUTH[1] - hy, MOUTH[0] - hx))
            ang = lerp(HELD_ANG, to_mouth, ease(clamp((t - T_BITE0) / (T_BITE1 - T_BITE0))))
        leg = (0, ang, 0)
    face = face_at(t)
    look = eyes_at(t)
    held = t >= T_FLY1
    if held:
        pose = held_pose(t)
    rec = []
    with tg_canon._people(*jobs):
        hook = kit.HAND[0]

        def hand(k_, hx, hy, w, skin, seed, d, side):
            import hands_ps as hp
            if held and hp._N[0] % 2 == 0:            # the screen-left hand holds the leg: recorded, not drawn
                rec.append((k_.c.get_matrix(), hx, hy, w * 1.25, d, skin))   # (pt_hands._HELD's way: drawn into a
                k_.c.push_group()                                              # discarded group, so hands_lr still
                try:                                                           # counts it and the other keeps its side)
                    return hook(k_, hx, hy, w, skin, seed, d, side)
                finally:
                    k_.c.pop_group()
            return hook(k_, hx, hy, w, skin, seed, d, side)
        kit.HAND[0] = hand
        dip = shoulder_dip(t)
        k.c.save(); k.c.translate(0, dip)
        try:
            o = dt.don(k, X_DON, FEET, S, pose, face, look=look, seed=98)
        finally:
            kit.HAND[0] = hook
            k.c.restore()
    if held and rec:
        held_leg(k, rec[0], 1 if t >= T_BITE1 else 0)
    legs = 2 if t < T_FLY0 else 1
    hop = turkey_hop(t)
    squash = 1.0 - (0.14 if T_HIT <= t < T_HIT + 2 / 30.0 else 0.0)    # P0: 2 frames of squash on the hit
    jolt = 3.0 if T_HIT <= t < T_HIT + 2 / 30.0 else 0.0                 # P0: the plate and the table jump a little
    turkey0 = ts.turkey

    def turkey(k_, x, y, lg, s, seed):
        c_ = k_.c
        c_.save(); c_.translate(x, y + hop - jolt); c_.scale(1.0 + (1.0 - squash) * 0.5, squash); c_.translate(-x, -y)
        try:
            return tp.turkey(k_, x, y, legs, s, seed, base=turkey0)
        finally:
            c_.restore()
    ts.turkey = turkey
    try:
        k.c.save(); k.c.translate(0, -jolt)
        ts.table(k, legs, form_at=FORM)
        k.c.restore()
    finally:
        ts.turkey = turkey0
    if T_HIT <= t:                                         # P0: the palm on the form, over it (one hand, two passes)
        import hands_ps as hp
        hx, hy = _hand_world(pose, 1)
        hp.redraw_at(k, hx, hy)
    if T_HIT <= t < T_HIT + 0.30:
        c = k.c
        c.save(); c.translate(FORM[0], FORM[1] - 8); c.scale(1.6, 1.6); c.translate(-FORM[0], -(FORM[1] - 8))
        sb.slap_lines(k, FORM[0], FORM[1] - 8)                       # P0: bolder, longer
        c.restore()
    if T_PAYOFF <= t < T_PAYOFF + 0.30 and LAST_HELD[0] and T_BITE0 >= 99:   # the payoff glint on the leg's meat
        bx, by, a = LAST_HELD[0]
        mx, my = bx + math.cos(math.radians(a)) * 46, by + math.sin(math.radians(a)) * 46
        star(k, mx + 10, my - 8, 13 * math.sin(math.pi * (t - T_PAYOFF) / 0.30), col=(1, 1, 1))
    if T_HIT <= t < T_HIT + 0.17:                          # A1: the impact star under the palm
        star(k, FORM[0] + 14, FORM[1] - 4, 30 * (1.0 - 0.3 * (t - T_HIT) / 0.17))
    p_sock = tp.leg_start(ts.POS["turkey"], ts.TABLE_TOP + 12)
    if T_FLY0 <= t < T_FLY0 + 0.30:                        # A1: the pop where the leg was
        puff(k, p_sock[0] - 6, p_sock[1] + hop, (t - T_FLY0) / 0.30)
    if T_FLY0 <= t < T_FLY1:
        p0 = tp.leg_start(ts.POS["turkey"], ts.TABLE_TOP + 12 + hop)
        v = (t - T_FLY0) / (T_FLY1 - T_FLY0)
        x, y = fly_xy(p0, GRIP[0], v)
        tp.flying_leg(k, v, p0, (GRIP[0][0], GRIP[0][1], 1.0, GRIP[0][2]), apex_h=APEX, at=(x, y))
