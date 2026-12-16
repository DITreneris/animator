"""Coming to the Meeting 1.6: the legs row `toward` (docs/rules-legs.md, draft 15 Dec 2026).

The canon front legs are bp_leg_side.front (the Blueprint's signed front pictures: one pelvis, two hip joints under
the clothes, thigh and shin of fixed length, the stance sole planted, the swing ankle lifted). Its costume table has
the office cast only; the guards and Father are added here at run time (setdefault: bp_leg_side is not edited, its
own stills draw as before). Values measured on each rig drawn alone at s = 1 (15 Dec).
"""
import math
import os

import bp_leg_side as BL

DARK = (0.10, 0.10, 0.12)
BL.COSTUME.setdefault("guard", dict(
    hip=170, hem=DARK, leg=DARK, shoe=(0.05, 0.05, 0.06), sole=(0.02, 0.02, 0.02),
    cover=22, thick=48, erase=100, kind="shoe", splay=8,
    foot=dict(open=16, sole=18, height=14, heel_h=3, heel=18)))
BL.COSTUME.setdefault("father", dict(
    hip=112, hem=(0.11, 0.11, 0.13), leg=(0.11, 0.11, 0.13), shoe=(0.06, 0.06, 0.07), sole=(0.02, 0.02, 0.02),
    cover=10, thick=40, erase=60, kind="shoe", splay=6,
    foot=dict(open=12, sole=14, height=12, heel_h=3, heel=14)))


def _legs_depth(c, spec, pose, gap, shift, extra, forward, swing, swing_lift, dy, knee_cap=None):
    """bp_leg_side._front_legs with one addition: each leg's floor dy[stance], dy[swing] local units below the body's
    floor (a foot nearer the lens lands lower on the screen). dy (0, 0) draws exactly as _front_legs."""
    import math
    built, hy = BL._front_built(spec, pose, gap, shift, extra, forward, swing, swing_lift)
    l1, l2 = pose["l1"], pose["l2"]
    for leg in built:
        d = dy[0] if leg["sign"] > 0 else dy[1]
        hx, hy_ = leg["hip"]
        ax, ay = leg["ankle"]
        kx, ky = leg["knee"]
        if d:                                                 # depth foreshortens the leg; it does not bend it more:
            r = math.hypot(ax - hx, ay + d - hy_) / max(1e-6, math.hypot(ax - hx, ay - hy_))   # the canon knee kept,
            leg["ankle"] = (ax, ay + d)                                                      # scaled along the leg
            kx, ky = hx + (kx - hx) * r, hy_ + (ky - hy_) * r
            ax, ay = leg["ankle"]
        leg["floor"] = d
        if knee_cap is not None:                              # the review: the knees less out to the sides
            mid = (hx + ax) / 2.0
            kx = mid + max(-knee_cap, min(knee_cap, kx - mid))
        leg["knee"] = (kx, ky)
    foot = spec["foot"]
    hip_half = spec["thick"] * 0.5
    open_half = foot.get("open", foot.get("shaft"))
    pant_half = max(3.0, open_half - 2.0)
    for leg in built:
        bot = BL._sole_y(leg["sole"]) + leg["floor"]
        opening = (leg["ankle"][0], bot - foot["height"])
        BL._taper(c, leg["hip"], leg["knee"], opening, hip_half, pant_half, spec["leg"])
    BL._crotch(c, built, spec, hy, hip_half, pant_half)
    for leg in built:
        c.save(); c.translate(0, leg["floor"])
        BL._front_shoe(c, leg["ankle"][0], leg["sole"], spec["shoe"], spec["sole"], spec["kind"], foot)
        c.restore()
    return built, hy


def front_depth(k, x, feet, s, who, pose_name, body, root, forward, swing, swing_lift, dy, mirror=False,
                knee_cap=None, tilt=0.0):
    """bp_leg_side.front (the walk branch) drawing its legs with _legs_depth. Same body clip, same hip.
    mirror: the legs drawn mirrored about x (the stance leg on the screen-left side; the canon's stance leg is the
    right one), so a walk toward the lens can change legs; the body is never mirrored."""
    import cairo
    spec = BL.COSTUME[who]
    pose = BL.cycle(spec["hip"])[pose_name]
    hip_len = spec["hip"]
    gap = BL._gap(hip_len)
    shift = BL._shift(pose_name, gap)
    c = k.c
    m = -1.0 if mirror else 1.0
    body_x = root
    extra = m * (root - x) / s
    swing_local = None if swing is None else m * (swing - x) / s
    _built, hy = BL._front_built(spec, pose, gap, shift, extra, forward, swing_local, swing_lift)
    body_feet = feet + (hy + hip_len) * s
    yh = feet + hy * s
    erase = spec["erase"] * s
    top = yh + spec["cover"] * s
    c.save()
    c.set_antialias(cairo.ANTIALIAS_NONE)
    c.rectangle(-80, -80, 2000, 2000)
    c.rectangle(body_x - erase, top, erase * 2, 2000)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.clip()
    c.set_antialias(cairo.ANTIALIAS_DEFAULT)
    if tilt:                                                  # the torso turns a degree about the hip (the review)
        c.translate(body_x, yh); c.rotate(math.radians(tilt)); c.translate(-body_x, -yh)
    body(k, body_x, body_feet, s)
    c.restore()
    if os.environ.get("CTM_NOLEGS"):
        return []
    c.save()
    c.translate(x, feet)
    c.scale(m * s, s)
    c.set_antialias(cairo.ANTIALIAS_NONE)
    c.rectangle(-220, hy + spec["cover"] - 8, 440, 900)
    c.clip()
    c.set_antialias(cairo.ANTIALIAS_DEFAULT)
    built, _ = _legs_depth(c, spec, pose, gap, shift, extra, forward, swing_local, swing_lift, (dy[0] / s, dy[1] / s),
                           knee_cap)
    c.restore()
    return built


def _lerp(a, b, w):
    return a + (b - a) * w


def _lerp2(p, q, w):
    return (_lerp(p[0], q[0], w), _lerp(p[1], q[1], w))


def stance_blend(who, frac, forward):
    """bp_leg_side.stance_local, blended between the two poses either side of frac (a step's 0..1)."""
    a, b, w = _pose_pair(frac)
    return _lerp(BL.stance_local(who, a, forward), BL.stance_local(who, b, forward), w)


def _pose_pair(frac):
    q = max(0.0, min(0.9999, frac)) * 4.0
    i = int(q)
    return BL.POSES[i], BL.POSES[(i + 1) % 4], q - i


def front_walk(k, x, feet, s, who, frac, body, root, forward, swing, swing_lift, dy, mirror=False,
               knee_cap=9.0, tilt=0.0, bob_k=0.25):
    """`toward`, smooth (Tomas 15 Dec, "kodėl strigtinėjam"): the canon's four signed poses are drawn as keys and the
    frames between them blended (hips, knees, ankles, soles) by the step's phase, so nothing jumps from one frame
    to the next; the hip's dip (the canon's low "down") kept at bob_k of its size (~1 % of the height); the knees
    solved again from the canon bone lengths after that, capped at knee_cap to the side. Depth and mirror as
    front_depth."""
    import cairo
    spec = BL.COSTUME[who]
    hip_len = spec["hip"]
    gap = BL._gap(hip_len)
    pa, pb, w = _pose_pair(frac)
    m = -1.0 if mirror else 1.0
    extra = m * (root - x) / s
    swing_local = None if swing is None else m * (swing - x) / s
    poses = BL.cycle(hip_len)
    ba, hya = BL._front_built(spec, poses[pa], gap, BL._shift(pa, gap), extra, forward, swing_local, swing_lift)
    bb, hyb = BL._front_built(spec, poses[pb], gap, BL._shift(pb, gap), extra, forward, swing_local, swing_lift)
    hy_top = min(poses[p]["hip"][1] for p in BL.POSES)                  # the highest hip of the cycle (y up is -)
    hy = _lerp(hya, hyb, w)
    hy = hy_top + (hy - hy_top) * bob_k
    l1, l2 = poses[pa]["l1"], poses[pa]["l2"]
    built = []
    for la in ba:
        lb = [x_ for x_ in bb if x_["sign"] == la["sign"]][0]
        hip = (_lerp(la["hip"][0], lb["hip"][0], w), hy)
        ankle = _lerp2(la["ankle"], lb["ankle"], w)
        sole = _lerp(la["sole"], lb["sole"], w)
        built.append(dict(hip=hip, ankle=ankle, sole=sole, sign=la["sign"]))
    body_x = root
    body_feet = feet + (hy + hip_len) * s
    yh = feet + hy * s
    erase = spec["erase"] * s
    top = yh + spec["cover"] * s
    c = k.c
    c.save()
    c.translate(x, feet)
    c.scale(m * s, s)
    c.set_antialias(cairo.ANTIALIAS_NONE)
    c.rectangle(-220, hy + spec["cover"] - 8, 440, 900)
    c.clip()
    c.set_antialias(cairo.ANTIALIAS_DEFAULT)
    foot = spec["foot"]
    hip_half = spec["thick"] * 0.5
    open_half = foot.get("open", foot.get("shaft"))
    pant_half = max(3.0, open_half - 2.0)
    for leg in built:
        d = (dy[0] if leg["sign"] > 0 else dy[1]) / s
        leg["floor"] = d
        ax, ay = leg["ankle"]
        leg["ankle"] = (ax, ay + d)
        kn = BL.knee(leg["hip"], leg["ankle"], l1, l2, leg["sign"])
        mid = (leg["hip"][0] + leg["ankle"][0]) / 2.0
        leg["knee"] = (mid + max(-knee_cap, min(knee_cap, kn[0] - mid)), kn[1])
    for leg in built:
        bot = BL._sole_y(leg["sole"]) + leg["floor"]
        opening = (leg["ankle"][0], bot - foot["height"])
        BL._taper(c, leg["hip"], leg["knee"], opening, hip_half, pant_half, spec["leg"])
    BL._crotch(c, built, spec, hy, hip_half, pant_half)
    for leg in built:
        c.save(); c.translate(0, leg["floor"])
        BL._front_shoe(c, leg["ankle"][0], leg["sole"], spec["shoe"], spec["sole"], spec["kind"], foot)
        c.restore()
    c.restore()
    c.save()
    c.set_antialias(cairo.ANTIALIAS_NONE)
    c.rectangle(-80, -80, 2000, 2000)
    c.rectangle(body_x - erase, top, erase * 2, 2000)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.clip()
    c.set_antialias(cairo.ANTIALIAS_DEFAULT)
    if tilt:
        c.translate(body_x, yh); c.rotate(math.radians(tilt)); c.translate(-body_x, -yh)
    body(k, body_x, body_feet, s)
    c.restore()
    return built
