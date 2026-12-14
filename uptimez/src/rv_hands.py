"""Approved. (episode 16): the hands by the canon (Tomas 28 Nov: "atrakinam ir sutvarkom pagal taisykles").

The canon is DITreneris/uptimez docs/rules-hands-and-phones.md (main 81c0ac7). The audit of 28 Nov found this
episode's stills drawn past it: no hands_lr, no hands_v4, `relax` everywhere, `clutch` asked of hands_ps (which has no
such shape and drew `relax`), Father on kit's old hand, no gate. setup() puts every rv_ drawing script on the canon:

  1 left and right   hands_lr.setup() (the thumb on side arm x sign(sin a)); episode 15's da_arms rule, which its
                     modules install at import, is switched off for this process (the canon: "anything drawn after it
                     uses hands_lr"). Episode 15's own scripts never import this module.
  2 the sheet        hands_v4.enable(): grab, pinch and fist as on the class sheet v4.
  3 rest is quiet    hands_ps.reset turns `relax` into `quiet` (a shared rig is patched from the episode: don_ps and
                     pm_ps default to `relax`; they are not edited).
  4 one hand         Father (dh_cast) draws with kit's old hand unless kit.HAND is the canon's: father() here sets it.
  5 the gate         episode 15's da_hand_gate, installed; check(sid, jobs) runs its rules on a drawn frame.
Not covered (said, not hidden): the Client's rig has its own hand (client_ps.hand: fist, palm, point), as in episodes
13-15; the gate does not see it.
"""
import kit

_SET = [False]
CANON = [False]      # opt-in (14 Dec, Tomas "A"): canon_hands.setup() in place of the episode's own wiring (board v3 on)


def setup():
    if _SET[0]:
        return
    import da_sheets                                            # episode 15's modules first: they run da_arms.setup() at import
    import da_arms
    import hands_lr
    import hands_v4 as hv
    import hands_ps as hp
    import da_hand_gate as g
    da_arms._fix = lambda arm, d: arm                           # 1: hands_lr decides the side, alone
    if CLIENT_CANON[0]:                                         # 5: the Client's hands through hands_ps
        import client_ps
        CLIENT_ORIG[0] = client_ps.hand
        client_ps.hand = client_hand
    if TAPER[0]:                                                # 4: the canon's arm, tapered, in one cut-out
        import acts_ob as ac
        ac.arm = arm_tapered
    if CANON[0]:                                                # 14 Dec (Tomas "A"): the canon's one way in, current
        import canon_hands                                      # edition (quiet v8, palm/fist v6, pinch v9.1, the wrist,
        canon_hands.setup()                                     # arm_taper, handle_grip v6 at film size); it runs
    else:                                                       # hands_lr.setup() and hands_v4.enable() itself
        hands_lr.setup()
        hv.enable()                                             # 2
    keep = hp.reset

    def reset(left="quiet", right="quiet"):                     # 3
        q = lambda g_: "quiet" if g_ in ("relax", "relax_s") else g_
        return keep(q(left), q(right))
    hp.reset = reset
    g.install()                                                 # 5
    import rv_props                                             # 7 (28 Nov): the props as episode 15 ends (the price's
    rv_props.setup_canon()                                      # swing ticket, the REVIEW card v2), retired ones gated
    import hand_lib_v4 as hl                                    # 6 (28 Nov, the FUNC rule): episode 15's rig_hands hangs
    lib = hl.draw_lr                                            # an arm with no job as the library's RELAXED; here that
                                                                # arm gets the canon's quiet, by hands_ps (Pam at her desk)
    def draw_lr(k, pose, x, y, d, w, skin, arm, *a, **kw):
        import math
        if pose != "RELAXED":
            return lib(k, pose, x, y, d, w, skin, arm, *a, **kw)
        hp.draw(k, "quiet", x, y, w * 1.2, skin, d, arm)
        return math.atan2(d[1], d[0]), arm
    hl.draw_lr = draw_lr
    g.S[0] = 1.0                                                # the stills are drawn at 540x960: device = frame units
    _SET[0] = True


def father(k, x, feet, s, hands=("quiet", "quiet"), **kw):
    """dh_cast.father with the canon's hand (4)."""
    import dh_cast as dc
    import hands_ps as hp
    old = kit.HAND[0]; kit.HAND[0] = hp.hand; hp.reset(*hands)
    try:
        return dc.father(k, x, feet, s, **kw)
    finally:
        kit.HAND[0] = old


def begin():
    """before a frame is drawn: the gate's lists empty, a new hands_lr frame (a still: a cut)."""
    import da_hand_gate as g
    import hands_lr
    g.reset()
    import rv_props
    del rv_props.PROP_FAULTS[:]
    del hands_lr.LOG[:]
    hands_lr.frame(cut=True)


def check(jobs=None):
    """after it: the gate's faults; jobs: [(who, side, job, row)] or None (no hands)."""
    import da_hand_gate as g
    _dedupe()
    if jobs:
        g.jobs(*jobs)
    else:
        g.nohands()
    import rv_props
    return [f for f in g.check() if not _other_figure(f)] + func_faults() + rv_props.props_faults()


# ---- FUNC (28 Nov, outside review "vis dar nesilaikom ranku canon"): the canon table names a FUNCTION per job ---------
# clutch -> of_cast.clutch (and hands_v4.board_two, two of them); point, grab, pinch, fist, palm, quiet -> hands_ps (via
# kit.HAND or hands_ps.draw, with hands_v4.enable()). This episode drew its held hands with episode 15's hand library
# (hand_lib_v4), which the gate counted by job name: 0 faults, and an outside review and two cold viewers saw
# "pasted", "a sticker", "no fingers round it". A library hand is a fault unless its job is one of episode 15's pending
# rows (the library's own tested shapes: pinch_pinky, saucer_hold).
def func_faults():
    import da_hand_gate as g
    return ["FUNC '%s' at (%d, %d) drawn by hand_lib_v4 (%s): the canon row's function is %s" %
            ((h["g"],) + tuple(int(v) for v in h["at"]) + (h["lib"], CANON_FUNC.get(h["g"], "?")))
            for h in g.HANDS if h.get("lib") and h["g"] not in g.PENDING]


CANON_FUNC = {"clutch": "canon_hands.clutch (of_cast.clutch with a side, 30 Nov)", "wrap_palm": "canon_hands.wrap_palm",
              "board_two": "hands_v4.board_two", "grab": "hands_ps", "pinch": "hands_ps",
              "palm": "hands_ps", "fist": "hands_ps", "quiet": "hands_ps", "point": "hands_ps"}


def clutch(k, h, name=None, rect=None, lift=0.30):
    """row clutch, by its canon function: of_cast.clutch at the wrist the rig freed (without_hands), the back of the
    hand on the edge's top, four fingers down over its front, the thumb under. The thing held is drawn BEFORE this
    (object, then fingers). The forearm reaches the hand from behind the thing (below it) or from above it.
    Returns the point on the edge's top (current user units), where the caller puts the thing's top edge."""
    x, y, d, w = _local(k, h)
    P = (x + d[0] * lift * w, y + d[1] * lift * w)
    return P


def clutch_draw(k, h, P):
    import of_cast as oc
    x, y, d, w = _local(k, h)
    oc.clutch(k, P[0], P[1], w, h["skin"])


def selftest():
    """a planted library CLUTCH must fail FUNC; the canon of_cast.clutch at the same wrist must pass it."""
    import cairo
    import da_hand_gate as g
    import hand_lib_v4 as hl
    setup()
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
    k = kit.K(s) if hasattr(kit, "K") else type("K", (), {"c": cairo.Context(s)})()
    ok = True
    begin(); hl.draw_lr(k, "CLUTCH", 200, 300, (0, -1), 20, MALE, 1)
    f1 = func_faults(); ok &= bool(f1)
    print("plant (library CLUTCH):", "FAIL as it must" if f1 else "PASSED: the rule is broken", f1[:1])
    begin()
    import of_cast as oc
    oc.clutch(k, 200, 300, 20, MALE)
    f2 = func_faults(); ok &= not f2
    print("canon (of_cast.clutch):", "PASS" if not f2 else "FAIL", f2[:1])
    return ok



def _other_figure(fault):
    """hands_lr.check pairs a hand with the NEAREST other hand; two people standing close get paired across (3.9: Don's
    right hand with Father's left) and a correct hand is reported "turned away from the body". Such a fault is dropped
    only when the hand is right against its own partner, the hand logged next to it by the same rig (within 8 hand
    widths: the Client's hands hang 6.3 widths apart, 29 Nov)."""
    import re
    import hands_lr
    m = re.match(r"THUMB hands_lr: \((\d+), (\d+), 'thumb turned away from the body'\)", fault)
    if not m:
        return False
    idx = int(m.group(2))
    rows = {r[1]: r for r in hands_lr.LOG}
    r = rows.get(idx)
    for j in (idx - 1, idx + 1):
        n = rows.get(j)
        if r and n and abs(n[2][0] - r[2][0]) < 8 * r[6] and abs(n[2][1] - r[2][1]) < 2.5 * r[6] \
                and r[5] == hands_lr._sgn(n[2][0] - r[2][0]) and n[5] == hands_lr._sgn(r[2][0] - n[2][0]):
            return True                                         # thumbs toward each other: mirrored, toward the body
    return False


def drawn():
    import da_hand_gate as g
    _dedupe()
    return sorted([h["g"] for h in g.HANDS] + [r["job"] for r in g.ROBOT])


# ---- a rig's hand replaced by a holding hand (the canon: one hand per wrist; the object, then the fingers over it) ----
MALE = (0.96, 0.78, 0.66)


def without_hands(k, draw, idxs, gestures=("quiet", "quiet")):
    """draw() draws ONE rig that calls kit.HAND (dc.father(...), dp.don(..., hands=False)) and returns its record.
    The rig's hands whose index is in idxs (0 screen-left, 1 screen-right) are NOT drawn (of_cast.held's method); the
    others are drawn with the canon hand in `gestures`. Returns (record, {idx: hand}) where hand = where the wrist is,
    in device units, for lib_hand()."""
    import math
    import hands_ps as hp
    c = k.c
    rec = []
    old = kit.HAND[0]
    kit.HAND[0] = lambda k_, hx, hy, *a: rec.append((k_.c.get_matrix(), hx, hy, a))
    try:
        o = draw()
    finally:
        kit.HAND[0] = old
    hp.reset(*gestures)
    held = {}
    for i, (m, hx, hy, a) in enumerate(rec):
        if i in idxs:
            w, skin, _seed, d = a[0], a[1], a[2], a[3]
            held[i] = dict(dev=m.transform_point(hx, hy), d=m.transform_distance(*d),
                           w=w * 1.25 * math.hypot(m.xx, m.yx), skin=skin, arm=-1 if i % 2 == 0 else 1)
        else:
            c.save(); c.set_matrix(m); hp._N[0] = i; hp.hand(k, hx, hy, *a); c.restore()
    return o, held


def _local(k, h):
    import math
    c = k.c
    x, y = c.device_to_user(*h["dev"])
    dx, dy = c.device_to_user_distance(*h["d"]); n = math.hypot(dx, dy) or 1.0
    m = c.get_matrix()
    return x, y, (dx / n, dy / n), h["w"] / math.hypot(m.xx, m.yx)


def contact(k, h, pose, name, reach=None):
    """where the library hand's contact (hand_lib_v4.POSES[pose]["contacts"][name]) will be, in the current units."""
    import math
    import hand_lib_v4 as hl
    import hands_lr
    x, y, d, w = _local(k, h)
    side = (reach if reach is not None else h["arm"]) if pose == "SAUCER_SUPPORT" else hands_lr.side(h["arm"], d)
    return hl.to_screen(pose, x, y, math.atan2(d[1], d[0]), w, side, hl.contact(pose, name))


def lib_hand(k, h, pose, back_obj=None, obj=None, reach=None, lws=0.6):
    """the hand library's pose at a wrist without_hands() freed: back_obj(k) first (the thing held), the hand over it,
    obj(k) after (a saucer on a palm). Logged by the gate and by hands_lr (hand_lib_v4.draw_lr)."""
    import hand_lib_v4 as hl
    x, y, d, w = _local(k, h)
    keep = hl.LWS[0]; hl.LWS[0] = lws
    try:
        return hl.draw_lr(k, pose, x, y, d, w, h["skin"], h["arm"], obj=obj, back_obj=back_obj, reach=reach)
    finally:
        hl.LWS[0] = keep


class second_pass(object):
    """a rig drawn again through a clip (a head kept level over a leaning body): its hands are not counted twice."""
    def __enter__(self):
        import da_hand_gate as g
        import hands_lr
        self.g = g.paused(); self.g.__enter__(); self.n = len(hands_lr.LOG); return self

    def __exit__(self, *a):
        import hands_lr
        del hands_lr.LOG[self.n:]
        self.g.__exit__(*a)


def prop(k, name, x, y, w, h):
    """a thing a holding hand may hold, declared to the gate (its AIR rule)."""
    import da_hand_gate as g
    g.prop(k, name, x, y, w, h)


def _dedupe():
    """Pam's rig (pam_bc) draws her arms twice, the second pass over her cardigan: the same hand at the same wrist is
    one hand (the canon: one hand, two passes)."""
    import da_hand_gate as g
    import hands_lr
    seen, keep = set(), []
    for h in g.HANDS:
        key = (h["g"], round(h["at"][0]), round(h["at"][1]))
        if key not in seen:
            seen.add(key); keep.append(h)
    g.HANDS[:] = keep
    seen, keep = set(), []
    for r in hands_lr.LOG:
        key = (r[0], round(r[2][0]), round(r[2][1]), r[4])
        if key not in seen:
            seen.add(key); keep.append(r)
    hands_lr.LOG[:] = keep


# ---- GESTURE (28 Nov, Tomas after M4 v2: "rankos vis dar nesilaiko kanono"): the gate counted jobs by name and never
# read the gesture. Two canon rules it now reads on the drawn hands (device units, after the camera):
#   POINT  "Fingertip, level" (rules: pointing level reads; up beside the face reads as a phone call or counting): a
#          `point` whose forearm is more than POINT_TOL degrees off level is a fault (`point_t` is the down/insert row).
#   HIPS   "Standing: fists on the hips, elbows out": in a shot whose pose is "fists on hips", each fist on the side
#          of his body: |fist x - body x| between 0.6 and 1.15 of the torso's half width (46 x scale). Beside it is a
#          flipper (M4 v2 cold: "the hands point down like little flippers"); nearer, the fists meet in front.
POINT_TOL = 20.0
TORSO_HALF = 46.0


RAISED_AT = {"6.5": "robot", "6.6": "robot"}                  # shots using the canon's raised row: point at whose screen


def gesture_faults(bodies, hips=False, raised=None):
    """bodies: {who: (x, y, scale[, radius])} in device units, the figure's head (the robot's: its screen); hips: the
    shot's pose is fists on hips; raised: the figure a raised point must aim at (canon row "Fingertip, raised"): the
    finger within 15 deg of the line to its middle, the tip short of its edge by 0.25-1.25 of the hand's width (a finger
    at a sign reads as holding it; Don's arm cannot reach nearer without standing under the screen: 6.5, 28 Nov)."""
    import math
    import da_hand_gate as g
    out = []
    for h in g.HANDS:
        if h["g"] == "point" and raised and raised in bodies:
            tx, ty = bodies[raised][:2]
            rad = bodies[raised][3] if len(bodies[raised]) > 3 else 0.0
            hx, hy = h["at"]; dx, dy = h["d"]
            tip = (hx + dx * h["w"], hy + dy * h["w"])
            aim = math.degrees(math.atan2(ty - hy, tx - hx)); dirn = math.degrees(math.atan2(dy, dx))
            off = abs((dirn - aim + 180) % 360 - 180)
            gap = math.hypot(tx - tip[0], ty - tip[1]) - rad
            if off > 15 or not 0.25 * h["w"] <= gap <= 1.25 * h["w"]:
                out.append("GESTURE raised point at (%d, %d): %.0f deg off the %s's middle, tip %.0f from its edge "
                           "(canon: aimed within 15, the tip %.0f-%.0f short)" % (hx, hy, off, raised, gap, 0.25 * h["w"],
                                                                              1.25 * h["w"]))
            continue
        if h["g"] == "point":
            a = abs(math.degrees(math.asin(max(-1.0, min(1.0, h["d"][1])))))
            if a > POINT_TOL:
                out.append("GESTURE point at (%d, %d) %.0f deg off level (canon: fingertip, level; down is point_t)"
                           % (h["at"][0], h["at"][1], a))
    if hips:
        for h in g.HANDS:
            if h["g"] != "fist" or not bodies:
                continue
            who, (bx, by, bs) = min(((w_, b_[:3]) for w_, b_ in bodies.items()), key=lambda kv: abs(kv[1][0] - h["at"][0]))
            hw = TORSO_HALF * bs
            r = abs(h["at"][0] - bx) / hw
            if not 0.6 <= r <= 1.15 or h["at"][1] < by:
                out.append("GESTURE %s's fist at (%d, %d) not on the hip (%.2f of the half width; on the hip 0.6-1.15)"
                           % (who, h["at"][0], h["at"][1], r))
    return out


# ---- 4 TAPER (28 Nov, M4 v3 cold 2/2: "one long, straight, even white tube, a pole"; rules, "The arm": the wrist
# narrower than the forearm, the upper arm wider, a real elbow). Don's rig draws his arms with acts_ob.arm (one cut-out,
# one width 17), swapped in by acts_ob.arms() inside don_ps, so episode 15's da_arms.tapered() (a kit.arm patch) never
# reaches him. Opt-in: acts_ob.arm is replaced from the episode by the same one cut-out with episode 15's widths
# (w + 3 at the shoulder, w + 1 at the elbow, w - 4 at the wrist). acts_ob.py is not edited; films that shipped keep it.
TAPER = [True]


SHOULDER = [True]   # 4b (28 Nov, M4 v4 cold 2/2: the raised arm "grows out of the chest near the badge"): an arm raised
                    # past 45 deg is pivoted at the torso's top corner (up 14, out 4, eased in from 45 to 90 deg), so it
                    # rises from behind his head's edge like a shoulder, not from under the chin by the badge.


def arm_tapered(k, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
    import math
    import kit
    from kit import cut, ellipse
    d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    side = 1 if sx > 0 else -1
    up = max(0.0, min(1.0, (abs(a1) - 45) / 45.0)) if SHOULDER[0] else 0.0
    if up > 0:
        sx += side * 4 * up                                     # the pivot up and out to the torso's top corner (kit.person:
        sy -= 14 * up                                           # body_top), behind his head's lower edge: a raised arm
                                                                # rises from the shoulder beside the head, not the chest
    d1, d2 = d(a1), d(a1 + a2)
    ex, ey = sx + d1[0] * ln, sy + d1[1] * ln
    hx, hy = ex + d2[0] * ln, ey + d2[1] * ln
    hs, he, hw = (w + 3) / 2.0, (w + 1) / 2.0, (w - 4) / 2.0
    n1, n2 = (-d1[1], d1[0]), (-d2[1], d2[0])
    turn = d1[0] * d2[1] - d1[1] * d2[0]
    sg = 1 if turn >= 0 else -1
    inner, outer = [], []
    if abs(a2) > 4:
        mx, my = n1[0] + n2[0], n1[1] + n2[1]
        m = math.hypot(mx, my) or 1.0
        cosh = max(0.45, m / 2.0)
        inner = [(ex + sg * mx / m * he / cosh, ey + sg * my / m * he / cosh)]
        b1, b2 = math.atan2(-sg * n1[1], -sg * n1[0]), math.atan2(-sg * n2[1], -sg * n2[0])
        dd = (b2 - b1 + math.pi) % (2 * math.pi) - math.pi
        outer = [(ex + he * math.cos(b1 + dd * i / 4.0), ey + he * math.sin(b1 + dd * i / 4.0)) for i in range(5)]
    else:
        inner = [(ex + sg * n1[0] * he, ey + sg * n1[1] * he)]
        outer = [(ex - sg * n1[0] * he, ey - sg * n1[1] * he)]
    b0 = math.atan2(sg * n1[1], sg * n1[0])
    back = math.atan2(-d1[1], -d1[0])
    dd = (back - b0 + math.pi) % (2 * math.pi) - math.pi
    cap = [(sx + hs * math.cos(b0 + 2 * dd * i / 4.0), sy + hs * math.sin(b0 + 2 * dd * i / 4.0)) for i in range(4, -1, -1)]
    pts = cap + inner + [(hx + sg * n2[0] * hw, hy + sg * n2[1] * hw), (hx - sg * n2[0] * hw, hy - sg * n2[1] * hw)] + outer[::-1]
    cut(k, pts, col, shadow=False, lw=2)
    if kit.ARM_RIM[0] and sum(col) < 0.6:
        c = k.c
        c.new_path(); c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
        c.close_path(); c.set_source_rgb(*kit.ARM_RIM[0]); c.set_line_width(2.2); c.stroke()
    if ELBOW[0] and abs(a2) > 15 and inner:                     # 4c: the elbow's mark, a sleeve crease from the inside corner
        c = k.c
        ix, iy = inner[0]
        vx, vy = ex - ix, ey - iy
        m = math.hypot(vx, vy) or 1.0
        vx, vy = vx / m, vy / m
        ln_ = he * (1.3 if abs(a2) > 30 else 0.8)
        c.new_path(); c.set_line_cap(1); c.set_source_rgb(0.12, 0.10, 0.10); c.set_line_width(2.0)
        c.move_to(ix + vx * 1.5, iy + vy * 1.5); c.line_to(ix + vx * ln_, iy + vy * ln_)
        px, py = -vy, vx                                        # a second, shorter fold beside it, toward the forearm
        o = 3.2 * (1 if (px * d2[0] + py * d2[1]) > 0 else -1)
        c.move_to(ix + vx * 2 + px * o, iy + vy * 2 + py * o); c.line_to(ix + vx * ln_ * 0.6 + px * o, iy + vy * ln_ * 0.6 + py * o)
        c.stroke()
    if kit.HAND[0]:
        kit.HAND[0](k, hx, hy, w * 1.15, skin, seed, d2, 1 if a2 >= 0 else -1)
    else:
        ellipse(k, hx, hy, w * 0.6, w * 0.6, skin, seed, shadow=False, lw=2)
    return hx, hy


ELBOW = [True]      # 4c (29 Nov, Tomas /grill-me after "a tube, no elbow" three times, v4 / v4b / v5): the drawing, not
                    # the angle: a bent arm (over 15 deg) gets a crease at the elbow's inside corner, two short ink folds


# ---- 5 CLIENT_CANON (29 Nov, the picture pass, rules-hands 5): the Client's hands were client_ps.hand, episode 13's
# cartoon hand (of_cast.cartoon_hand) and its own point and palm, in every shot he stands in (1.6, 3.2, 3.6, 3.7a-c,
# 4.2, 6.3). The gate never saw them: they log nothing. Now they go through hands_ps (one hand for the cast): the rig's
# styles map to the canon's rows, and its default ("fist", asked by no shot) is the canon's rest, `quiet`.
# client_ps.py is not edited; the films that shipped keep their hands.
CLIENT_CANON = [True]
CLIENT_ORIG = [None]                                            # client_ps's own hand: the plant
CLIENT_ROW = {"fist": "quiet", "point": "point", "palm": "palm"}


def client_hand(k, hx, hy, w, skin, seed, d, side):
    import client_ps
    import hands_ps as hp
    g = CLIENT_ROW.get(client_ps._STYLE.get("now", "fist"), "quiet")
    if skin == client_ps.OIL:
        skin = client_ps.HAND_OIL
    xx = k.c.get_matrix()[0]                                    # the screen side (rules-hands: `arm` is the screen side,
    arm = (1 if hx > 0 else -1) * (1 if xx > 0 or not MIRROR_FIX[0] else -1)   # -1 screen-left): the rig draws about its centre
    return hp.draw(k, g, hx, hy, w, skin, d, ARM_SIGN[0] * arm)


ARM_SIGN = [1]
MIRROR_FIX = [False]   # a mirrored Client keeps the rig side: hands_ps reads the forearm in the rig's own (mirrored) units


if __name__ == "__main__":
    import sys
    sys.exit(0 if selftest() else 1)
