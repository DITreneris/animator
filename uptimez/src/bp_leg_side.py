"""Leg canon for the Blueprint stills. The forty stills are drawn by bp_leg_canon.

Side: one hip. Front: two hip joints on that same pelvis, on the office body.
Thigh and shin keep their lengths. The knee bends toward the walk. The sole is
the contact, and the standing sole stays at world x 0. The ankle sits inside
the shoe. sofia_ss.LEGS stays untouched.

front() with no root and forward 1 is the still. A walk passes root as the
eased body x and lowers the hip only when the stance leg would pass the bones.
The step back passes forward -1. Every other call leaves those off.

The passing pose is the high one: the standing leg is as long as the hip is
high. The down pose is the low one. A review that asks for the up pose to be
the highest disagrees with this, and with docs/rules-legs.md.
"""
import math

import cairo

INK = (0.16, 0.11, 0.09)
SHOE_LEN = 22.0
ANKLE_LOCAL = (6.0, -12.0)
UPPER = ((0, 0), (0, -9), (5, -16), (14, -16), (22, -9), (22, 0))

# hip: local units above the feet, the same cut the office body uses.
# hem is only the side diagram. cover: how far the clothes hang below the hip.
# thick: the trouser or boot as drawn. erase: how wide the old legs are.
COSTUME = {
    "don": dict(hip=108, hem=(0.14, 0.20, 0.33), leg=(0.78, 0.70, 0.52),
                shoe=(0.36, 0.24, 0.14), sole=(0.16, 0.10, 0.07),
                cover=0, thick=36, erase=54, kind="shoe", splay=8,
                foot=dict(open=11, sole=13, height=12, heel_h=3, heel=13)),
    "sofia": dict(hip=70, hem=(0.86, 0.18, 0.52), leg=(0.20, 0.17, 0.21),
                  shoe=(0.08, 0.08, 0.10), sole=(0.02, 0.02, 0.02),
                  cover=2, thick=16, erase=34, kind="boot", splay=0,
                  foot=dict(shaft=7, foot=8, height=14, heel_h=4)),
    "pam": dict(hip=112, hem=(0.40, 0.27, 0.58), leg=(0.80, 0.73, 0.60),
                shoe=(0.97, 0.97, 0.97), sole=(0.55, 0.58, 0.64),
                cover=4, thick=28, erase=40, kind="trainer", splay=0,
                foot=dict(open=11, sole=13, height=11, band=4)),
    "mom": dict(hip=64, hem=(0.10, 0.36, 0.38), leg=(0.86, 0.72, 0.62),
                shoe=(0.50, 0.33, 0.44), sole=(0.36, 0.22, 0.32),
                cover=6, thick=16, erase=44, kind="pump", splay=0,
                foot=dict(open=7, sole=9, height=9, heel_h=4, heel=4)),
    "client": dict(hip=178, hem=(0.44, 0.49, 0.31), leg=(0.27, 0.28, 0.32),
                   shoe=(0.36, 0.23, 0.14), sole=(0.18, 0.12, 0.09),
                   cover=36, thick=66, erase=86, kind="boot", splay=0,
                   foot=dict(shaft=14, foot=16, height=18, heel_h=4)),
}

POSES = ("contact", "down", "pass", "up")
FRONT = (("contact", "00"), ("down", "01"), ("pass", "02"), ("up", "03"))


def knee(hip, ankle, l1, l2, forward=1.0):
    """Knee point. Bones stay l1 and l2. The bend is toward +x when forward is 1."""
    dx, dy = ankle[0] - hip[0], ankle[1] - hip[1]
    dist = math.hypot(dx, dy) or 1e-6
    reach = min(max(dist, abs(l1 - l2) + 1e-3), l1 + l2 - 1e-3)
    ux, uy = dx / dist, dy / dist
    along = (l1 * l1 - l2 * l2 + reach * reach) / (2 * reach)
    height = math.sqrt(max(l1 * l1 - along * along, 0.0))
    px, py = -uy, ux
    if px * forward < 0:
        px, py = -px, -py
    return (hip[0] + ux * along + px * height, hip[1] + uy * along + py * height)


def _xf(x, y, roll):
    """Shoe-local point. Heel and toe rolls pivot on the sole, so the sole stays the contact."""
    if roll == "heel":
        a = -0.40
        ca, sa = math.cos(a), math.sin(a)
        return (x * ca - y * sa, x * sa + y * ca)
    if roll == "toe":
        a = 0.72
        x -= SHOE_LEN
        ca, sa = math.cos(a), math.sin(a)
        x, y = (x * ca - y * sa, x * sa + y * ca)
        return (x + SHOE_LEN, y)
    return (x, y)


def _ankle(contact, roll):
    ax, ay = _xf(ANKLE_LOCAL[0], ANKLE_LOCAL[1], roll)
    return (contact[0] + ax, contact[1] + ay)


def _bones(hip):
    span = hip - 12.0
    return span / 2.0, span / 2.0


def cycle(hip):
    """Four keys. The landing sole stays at x 0. Both side legs share one hip."""
    step = 0.42 * hip
    l1, l2 = _bones(hip)
    ax = ANKLE_LOCAL[0]
    # (hip xy, list of (sole x, sole y, roll, stays))
    # Contact stays long, so the knee is a small bend. Down is the low, bent pose.
    raw = {
        "contact": ((-step * 0.40, -hip * 0.96),
                    [(0.0, 0.0, "heel", True), (-step, 0.0, "toe", False)]),
        "down": ((-step * 0.08, -hip * 0.82),
                 [(0.0, 0.0, "flat", True), (-step, 0.0, "toe", False)]),
        "pass": ((ax, -hip),
                 [(0.0, 0.0, "flat", True), (0.14 * hip, -0.10 * hip, "flat", False)]),
        "up": ((step * 0.08, -hip * 0.97),
               [(0.0, 0.0, "toe", True), (0.36 * hip, -0.12 * hip, "heel", False)]),
    }
    out = {}
    for name, (hip_xy, feet) in raw.items():
        legs = []
        for sx, sy, roll, stays in feet:
            contact = (sx, sy)
            ankle = _ankle(contact, roll)
            legs.append(dict(
                hip=hip_xy, knee=knee(hip_xy, ankle, l1, l2, 1.0),
                ankle=ankle, contact=contact, roll=roll, stay=stays, l1=l1, l2=l2))
        out[name] = dict(hip=hip_xy, legs=legs, l1=l1, l2=l2)
    return out


def _shoe_points(contact, roll):
    pts = []
    for x, y in UPPER:
        px, py = _xf(x, y, roll)
        pts.append((contact[0] + px, contact[1] + py))
    return pts


def faults(who):
    """Empty when the plant sole is still, the bones hold, and a planted sole stays on the floor."""
    spec = COSTUME[who]
    bad = []
    hips_y = {}
    for name, pose in cycle(spec["hip"]).items():
        hips_y[name] = pose["hip"][1]
        hips = {tuple(leg["hip"]) for leg in pose["legs"]}
        if hips != {tuple(pose["hip"])}:
            bad.append("%s %s two hips" % (who, name))
        stay = [leg for leg in pose["legs"] if leg["stay"]]
        if len(stay) != 1 or abs(stay[0]["contact"][0]) > 0.01 or abs(stay[0]["contact"][1]) > 0.01:
            bad.append("%s %s plant moved" % (who, name))
        for leg in pose["legs"]:
            hk = math.hypot(leg["knee"][0] - leg["hip"][0], leg["knee"][1] - leg["hip"][1])
            ka = math.hypot(leg["ankle"][0] - leg["knee"][0], leg["ankle"][1] - leg["knee"][1])
            if abs(hk - pose["l1"]) > 0.6 or abs(ka - pose["l2"]) > 0.6:
                bad.append("%s %s bone" % (who, name))
            for px, py in _shoe_points(leg["contact"], leg["roll"]):
                if py > 0.6:
                    bad.append("%s %s sole through floor" % (who, name))
                    break
        if name == "pass":
            stand = stay[0]
            if abs(stand["knee"][0] - stand["hip"][0]) > 2.0:
                bad.append("%s pass knee bent" % who)
            swing = [leg for leg in pose["legs"] if not leg["stay"]][0]
            if swing["knee"][1] < pose["hip"][1] - 2:
                bad.append("%s pass knee high" % who)
    if not (hips_y["down"] > hips_y["contact"] > hips_y["up"] > hips_y["pass"]):
        bad.append("%s body rise" % who)
    return bad


def _shoe(c, contact, roll, shoe, sole):
    pts = _shoe_points(contact, roll)
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.set_source_rgb(*shoe)
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(1.4)
    c.stroke()
    a = _xf(2, 0, roll)
    b = _xf(SHOE_LEN - 1, 0, roll)
    c.set_source_rgb(*sole)
    c.set_line_width(2.2)
    c.move_to(contact[0] + a[0], contact[1] + a[1])
    c.line_to(contact[0] + b[0], contact[1] + b[1])
    c.stroke()


def _limb(c, hip, kn, ankle, ink_w, fill, colour):
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.set_source_rgb(*INK)
    c.set_line_width(ink_w)
    c.move_to(*hip)
    c.line_to(*kn)
    c.line_to(*ankle)
    c.stroke()
    c.set_source_rgb(*colour)
    c.set_line_width(fill)
    c.move_to(*hip)
    c.line_to(*kn)
    c.line_to(*ankle)
    c.stroke()


def _hem(c, hx, hy, half, drop, colour):
    c.move_to(hx - half - 8, hy - 18)
    c.line_to(hx + half + 8, hy - 18)
    c.line_to(hx + half, hy + drop)
    c.line_to(hx - half, hy + drop)
    c.close_path()
    c.set_source_rgb(*colour)
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(1.6)
    c.stroke()


def draw(k, x, feet, s, who, pose_name):
    """Hip-down side pose. The sole is on the floor. Returns the local pose."""
    spec = COSTUME[who]
    pose = cycle(spec["hip"])[pose_name]
    c = k.c
    c.save()
    c.translate(x, feet)
    c.scale(s, s)
    hx, hy = pose["hip"]
    order = sorted(pose["legs"], key=lambda leg: leg["contact"][0])
    for leg in order:
        _limb(c, leg["hip"], leg["knee"], leg["ankle"], 15, 11, spec["leg"])
        _shoe(c, leg["contact"], leg["roll"], spec["shoe"], spec["sole"])
    _hem(c, hx, hy, 26, 8, spec["hem"])
    c.restore()
    return pose


def _gap(hip):
    return max(16.0, hip * 0.10)


def _shift(name, gap):
    return {"contact": 0.22, "down": 0.42, "pass": 0.30, "up": 0.16}[name] * gap


def stance_local(who, pose_name, forward=1):
    """Stance ankle x in the leg's own units. forward 1 is the still."""
    spec = COSTUME[who]
    pose = cycle(spec["hip"])[pose_name]
    gap = _gap(spec["hip"])
    shift = _shift(pose_name, gap)
    stay = [leg for leg in pose["legs"] if leg["stay"]][0]
    along = (stay["ankle"][0] - pose["hip"][0]) * forward
    return shift + gap + (along * 0.10 + spec["splay"])


def _drop_hy(hx, hy, ax, ay, l1, l2):
    """Lower the hip until the stance bones meet. A reach that already fits stays."""
    limit = l1 + l2 - 1e-3
    dx = hx - ax
    dy = hy - ay
    dist = math.hypot(dx, dy)
    if dist <= limit or abs(dx) >= limit:
        return hy
    return ay - math.sqrt(limit * limit - dx * dx)


def front(k, x, feet, s, who, pose_name, body, root=None, forward=1, swing=None, swing_lift=0.0):
    """The office body stays whole. The hips are under the clothes. No pelvis shape is drawn.

    body(k, x, feet, s) draws the standing figure, hands included. The old legs are not
    painted from the hem down, including below the floor. The new sole stops on y 0.

    root None and forward 1 is the still: the body stays on x and the hip keeps the
    pose height. A walk passes root as the eased x. The leg origin stays x, so the
    stance sole does not follow the body. The hip drops only when that stance leg
    would pass the bones. swing is the swing ankle's world x. None keeps the still
    ankle. forward -1 is the step back. The face is not mirrored.
    swing_lift 0 keeps the signed sole. A positive value raises the swing sole and
    ankle together, in the figure's units.     The stance sole stays on the floor.
    """
    spec = COSTUME[who]
    pose = cycle(spec["hip"])[pose_name]
    hip_len = spec["hip"]
    gap = _gap(hip_len)
    shift = _shift(pose_name, gap)
    c = k.c
    if root is None:
        body_x = x + shift * s
        extra = 0.0
        swing_local = None
    else:
        body_x = root + shift * s
        extra = (root - x) / s
        swing_local = None if swing is None else (swing - x) / s
    _built, hy = _front_built(spec, pose, gap, shift, extra, forward, swing_local, swing_lift)
    body_feet = feet + (hy + hip_len) * s
    yh = feet + hy * s
    cover = spec["cover"]
    erase = spec["erase"] * s
    top = yh + cover * s
    c.save()
    c.set_antialias(cairo.ANTIALIAS_NONE)
    c.rectangle(-80, -80, 2000, 2000)
    c.rectangle(body_x - erase, top, erase * 2, 2000)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.clip()
    c.rectangle(-80, -80, 2000, feet + 80)
    c.clip()
    c.set_antialias(cairo.ANTIALIAS_DEFAULT)
    body(k, body_x, body_feet, s)
    c.restore()
    c.save()
    c.translate(x, feet)
    c.scale(s, s)
    c.set_antialias(cairo.ANTIALIAS_NONE)
    c.rectangle(-220, hy + cover - 8, 440, 700)
    c.clip()
    c.rectangle(-220, -800, 440, 800)
    c.clip()
    c.set_antialias(cairo.ANTIALIAS_DEFAULT)
    _front_legs(c, spec, pose, gap, shift, extra, forward, swing_local, swing_lift)
    c.restore()
    return pose


def _front_built(spec, pose, gap, shift, extra=0.0, forward=1, swing=None, swing_lift=0.0):
    """The two front legs. The still and the slit check both measure these joints.

    extra 0, forward 1 and no swing are the still. A walk moves both hips by extra,
    keeps the stance ankle on the plant, and puts the swing ankle at swing.
    swing_lift raises the swing sole and its ankle by the same amount. 0 is the signed pose.
    """
    stay = [leg for leg in pose["legs"] if leg["stay"]][0]
    other = [leg for leg in pose["legs"] if not leg["stay"]][0]
    hy = pose["hip"][1]
    l1, l2 = pose["l1"], pose["l2"]
    still = extra == 0.0 and forward == 1 and swing is None
    placed = []
    for leg, sign in ((other, -1.0), (stay, 1.0)):
        along = leg["ankle"][0] - pose["hip"][0]
        if still:
            hx = shift + sign * gap
            ax = hx + sign * (along * 0.10 + spec["splay"])
        else:
            along = along * forward
            hx = shift + sign * gap + extra
            lean = sign * (along * 0.10 + spec["splay"])
            if leg["stay"] or swing is None:
                ax = shift + sign * gap + lean
            else:
                ax = swing
        placed.append((leg, sign, hx, ax))
    if not still:
        stay_leg, _sign, hx, ax = [row for row in placed if row[0]["stay"]][0]
        hy = _drop_hy(hx, hy, ax, stay_leg["ankle"][1], l1, l2)
    built = []
    for leg, sign, hx, ax in placed:
        sole = leg["contact"][1]
        ay = leg["ankle"][1]
        if (not leg["stay"]) and swing_lift:
            sole -= swing_lift
            ay -= swing_lift
        hip = (hx, hy)
        ankle = (ax, ay)
        lifted = sole < -1.0
        low = hy > -0.90 * spec["hip"]
        cap = 14.0 if lifted else (10.0 if low else 0.0)
        kn = knee(hip, ankle, l1, l2, sign)
        mid = (hip[0] + ankle[0]) / 2.0
        kn = (mid + max(-cap, min(cap, kn[0] - mid)), kn[1])
        built.append(dict(hip=hip, knee=kn, ankle=ankle, sole=sole, sign=sign))
    return built, hy


def _front_legs(c, spec, pose, gap, shift, extra=0.0, forward=1, swing=None, swing_lift=0.0):
    """Two hips on one pelvis. A walk's swing ankle is swing, in these same units."""
    built, hy = _front_built(spec, pose, gap, shift, extra, forward, swing, swing_lift)
    foot = spec["foot"]
    hip_half = spec["thick"] * 0.5
    open_half = foot.get("open", foot.get("shaft"))
    pant_half = max(3.0, open_half - 2.0)
    for leg in built:
        bot = _sole_y(leg["sole"])
        opening = (leg["ankle"][0], bot - foot["height"])
        _taper(c, leg["hip"], leg["knee"], opening, hip_half, pant_half, spec["leg"])
    _crotch(c, built, spec, hy, hip_half, pant_half)
    for leg in built:
        _front_shoe(c, leg["ankle"][0], leg["sole"], spec["shoe"], spec["sole"], spec["kind"], foot)


def _sole_y(sole_y):
    """A planted sole is the floor. A lifted sole stays above it."""
    bot = 0.0 if sole_y >= -0.5 else sole_y
    return 0.0 if bot > 0 else bot


def _fill(c, pts, colour):
    c.new_path()
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.set_source_rgb(*colour)
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(1.5)
    c.stroke()


def _profile(hip, knee, opening, hip_half, open_half):
    """The same centers the taper strokes, as (point, half) from the hip downward."""
    if knee[1] > opening[1] - 4:
        return ((hip, hip_half), (opening, open_half))
    knee_half = (hip_half + open_half) * 0.5
    return ((hip, hip_half), (knee, knee_half), (opening, open_half))


def _at(profile, y):
    pts = sorted(profile, key=lambda item: item[0][1])
    if y <= pts[0][0][1]:
        return pts[0][0][0], pts[0][1]
    if y >= pts[-1][0][1]:
        return pts[-1][0][0], pts[-1][1]
    for a, b in zip(pts, pts[1:]):
        y0, y1 = a[0][1], b[0][1]
        if y0 <= y <= y1 or y1 <= y <= y0:
            span = y1 - y0
            t = 0.0 if abs(span) < 1e-6 else (y - y0) / span
            return (a[0][0] + (b[0][0] - a[0][0]) * t, a[1] + (b[1] - a[1]) * t)
    return pts[-1][0][0], pts[-1][1]


def _paint(c, pts, colour):
    c.new_path()
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.set_source_rgb(*colour)
    c.fill()


def _halves(spec):
    foot = spec["foot"]
    hip_half = spec["thick"] * 0.5
    open_half = foot.get("open", foot.get("shaft"))
    return hip_half, max(3.0, open_half - 2.0)


def _pair(built):
    left = [leg for leg in built if leg["sign"] < 0][0]
    right = [leg for leg in built if leg["sign"] > 0][0]
    return left, right


def _inner(leg, spec, y, hip_half, pant_half):
    foot = spec["foot"]
    bot = _sole_y(leg["sole"])
    opening = (leg["ankle"][0], bot - foot["height"])
    x, half = _at(_profile(leg["hip"], leg["knee"], opening, hip_half, pant_half), y)
    return x - leg["sign"] * half


def _opening(built, spec, hy):
    """The seam y and the higher knee, in local y.

    The seam is the hem when the inner edges are already apart, otherwise the
    first y where the gap exceeds 0.2. If they never separate, the seam is the knee.
    """
    hem = hy + spec["cover"]
    knee = min(leg["knee"][1] for leg in built)
    hip_half, pant_half = _halves(spec)
    left, right = _pair(built)

    def gap(y):
        return _inner(right, spec, y, hip_half, pant_half) - _inner(left, spec, y, hip_half, pant_half)

    if knee <= hem or gap(hem) > 0.2:
        return hem, knee
    prev_y, prev_g = hem, gap(hem)
    steps = 32
    for i in range(1, steps + 1):
        y = hem + (knee - hem) * i / steps
        g = gap(y)
        if g > 0.2:
            span = g - prev_g
            t = 0.0 if abs(span) < 1e-6 else (0.2 - prev_g) / span
            t = min(1.0, max(0.0, t))
            return prev_y + (y - prev_y) * t, knee
        prev_y, prev_g = y, g
    return knee, knee


def seam(who, pose_name):
    """The seam and the higher knee, in local y. The plate check starts below the seam."""
    spec = COSTUME[who]
    pose = cycle(spec["hip"])[pose_name]
    built, hy = _front_built(spec, pose, _gap(spec["hip"]), _shift(pose_name, _gap(spec["hip"])))
    return _opening(built, spec, hy)


def inners(who, pose_name, y):
    """The two inner edges at local y, left then right."""
    spec = COSTUME[who]
    pose = cycle(spec["hip"])[pose_name]
    built, _hy = _front_built(spec, pose, _gap(spec["hip"]), _shift(pose_name, _gap(spec["hip"])))
    hip_half, pant_half = _halves(spec)
    left, right = _pair(built)
    return (_inner(left, spec, y, hip_half, pant_half),
            _inner(right, spec, y, hip_half, pant_half))


def _shoe_half(spec):
    foot = spec["foot"]
    kind = spec["kind"]
    if kind == "boot":
        return max(foot["shaft"], foot["foot"])
    if kind == "trainer":
        return max(foot["open"], foot["sole"])
    return max(foot["open"], foot["sole"], foot.get("heel", 0))


def shoes(who, pose_name):
    """Each new front shoe as local (cx, half, top, bot). The half includes the stroke."""
    spec = COSTUME[who]
    pose = cycle(spec["hip"])[pose_name]
    built, _hy = _front_built(spec, pose, _gap(spec["hip"]), _shift(pose_name, _gap(spec["hip"])))
    half = _shoe_half(spec) + 2.0
    height = spec["foot"]["height"]
    out = []
    for leg in built:
        bot = _sole_y(leg["sole"])
        out.append((leg["ankle"][0], half, bot - height, bot))
    return out


def _crotch(c, built, spec, hy, hip_half, pant_half):
    """The overlap only, closed on the point where the inner edges separate.

    An open gap is not painted. Nothing above the hem. No stroke.
    """
    cross, knee = _opening(built, spec, hy)
    hem = hy + spec["cover"]
    if cross <= hem + 0.05 or cross >= knee - 1e-4:
        return
    left, right = _pair(built)
    ys = [hem + (cross - hem) * i / 6.0 for i in range(6)]

    def edge(y):
        a = _inner(left, spec, y, hip_half, pant_half)
        b = _inner(right, spec, y, hip_half, pant_half)
        return min(a, b), max(a, b)

    cx = (_inner(left, spec, cross, hip_half, pant_half)
          + _inner(right, spec, cross, hip_half, pant_half)) * 0.5
    _paint(c, [(edge(y)[0], y) for y in ys] + [(cx, cross)]
           + [(edge(y)[1], y) for y in reversed(ys)], spec["leg"])


def _taper(c, hip, knee, opening, hip_half, open_half, colour):
    """Wide at the hip, narrow where the shoe starts. The shoe height is fixed."""
    if knee[1] > opening[1] - 4:
        centers = (hip, opening)
        halves = (hip_half, open_half)
    else:
        centers = (hip, knee, opening)
        halves = (hip_half, (hip_half + open_half) * 0.5, open_half)
    left = [(p[0] - h, p[1]) for p, h in zip(centers, halves)]
    right = [(p[0] + h, p[1]) for p, h in zip(centers, halves)]
    _fill(c, left + right[::-1], colour)


def _band(c, cx, bot, half, height, colour):
    """A band whose bottom edge is the sole. It does not cross the floor."""
    _fill(c, [
        (cx - half, bot - height), (cx + half, bot - height),
        (cx + half, bot), (cx - half, bot),
    ], colour)


def _toe(c, cx, y, half):
    c.new_path()
    c.move_to(cx - half, y)
    c.line_to(cx + half, y)
    c.set_source_rgb(*INK)
    c.set_line_width(1.3)
    c.stroke()


def _front_shoe(c, cx, sole_y, shoe, sole, kind, foot):
    """A closed front shoe. The heel bottom is the sole."""
    bot = _sole_y(sole_y)
    if kind == "boot":
        shaft, wide, height, heel_h = foot["shaft"], foot["foot"], foot["height"], foot["heel_h"]
        flare = bot - heel_h - 3
        _fill(c, [
            (cx - shaft, bot - height), (cx + shaft, bot - height),
            (cx + shaft, flare), (cx + wide, bot - heel_h),
            (cx + wide, bot), (cx - wide, bot),
            (cx - wide, bot - heel_h), (cx - shaft, flare),
        ], shoe)
        _toe(c, cx, bot - heel_h - 2, wide - 2)
        _band(c, cx, bot, wide, heel_h, sole)
        return
    if kind == "trainer":
        band = foot["band"]
        _fill(c, [
            (cx - foot["open"], bot - foot["height"]),
            (cx + foot["open"], bot - foot["height"]),
            (cx + foot["sole"] - 1, bot - band),
            (cx - foot["sole"] + 1, bot - band),
        ], shoe)
        _toe(c, cx, bot - band - 3, foot["open"] - 2)
        _band(c, cx, bot, foot["sole"], band, sole)
        return
    if kind == "pump":
        _fill(c, [
            (cx - foot["open"], bot - foot["height"]),
            (cx + foot["open"], bot - foot["height"]),
            (cx + foot["sole"], bot), (cx - foot["sole"], bot),
        ], shoe)
        _toe(c, cx, bot - foot["heel_h"] - 2, foot["open"] - 2)
        _band(c, cx, bot, foot["heel"], foot["heel_h"], sole)
        return
    _fill(c, [
        (cx - foot["open"], bot - foot["height"]),
        (cx + foot["open"], bot - foot["height"]),
        (cx + foot["sole"], bot), (cx - foot["sole"], bot),
    ], shoe)
    _toe(c, cx, bot - foot["heel_h"] - 2.5, foot["open"] - 2)
    _band(c, cx, bot, foot["heel"], foot["heel_h"], sole)
