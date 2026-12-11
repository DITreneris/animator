"""Mandatory Fun v5: the cuffs on the rigs' own wrists (Tomas 11 Dec: "sutvarkom Mandatory"; his OK/FAIL: the cuffed hands
were skin balls beside an upright cuff, no wrist). The canon's row `cuffed_wrist` (DITreneris/uptimez, hands_cuff, synced
here): a ring round the rig's own wrist in two passes, a chain of fixed links and length.

How it goes round a rig that draws its own arm (kit.arm): a dry pass on a scratch surface records every kit.arm call
(its arguments, the matrix, where the hand lands and which way the forearm points); the real pass then draws the cuff's
back, the rig, the cuff's front. A hand that rests on the table is drawn by the rig behind the table: after the table
the same arm is drawn again over the table's top face only (the canon's "one hand, two passes", a mask), so the cuffed
hand lies on the table and no second hand is made.

Opt-in: mf_yank.CUFF_CANON, mf_sb.CUFF_CANON (False keeps v4 exactly)."""
import contextlib
import math

import cairo
import kit
import hands_cuff

LINKS, LINK = 12, 170.0 / 12            # the chain: 170 world units, taut at the yank's widest (wrist to wrist 168)


@contextlib.contextmanager
def recording(out):
    orig = kit.arm

    def arm(k, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
        c = k.c
        hx, hy = orig(k, sx, sy, a1, a2, col, skin, seed, ln, w)
        f = math.radians(a1 + a2)
        dev_h = c.user_to_device(hx, hy)
        dd = c.user_to_device_distance(math.sin(f), math.cos(f))
        wd = math.hypot(*c.user_to_device_distance(w * 1.15, 0))
        out.append(dict(args=(sx, sy, a1, a2, col, skin, seed, ln, w), matrix=c.get_matrix(), hand=dev_h, d=dd, w=wd))
        return hx, hy
    kit.arm = arm
    try:
        yield out
    finally:
        kit.arm = orig


def record(c, draw):
    """draw(k) on a scratch surface with c's matrix; -> the kit.arm calls, in order."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)
    sc = cairo.Context(s); sc.set_matrix(c.get_matrix())
    out = []
    with recording(out):
        draw(kit.Ctx(sc, 0))
    return out


def _user(c, rec):
    inv = c.get_matrix(); inv.invert()
    hx, hy = inv.transform_point(*rec["hand"])
    dx, dy = inv.transform_distance(*rec["d"])
    w = math.hypot(*inv.transform_distance(rec["w"], 0))
    return hx, hy, w, (dx, dy)


def wrist(c, rec):
    hx, hy, w, d = _user(c, rec)
    return hands_cuff.wrist_point(hx, hy, w, d)


def cuff(k, rec, part, toward, pull):
    hx, hy, w, d = _user(k.c, rec)
    return hands_cuff.cuffed_wrist(k, hx, hy, w, d, part=part, toward=toward, pull=pull)


def chain(k, a, b, swing=0.0):
    """swing (v6 yank, opt-in): the hanging chain's low point thrown sideways this far, then drawn with the canon's
    links (hands_cuff's own drawing code, its curve bent by a sideways parabola)."""
    if not swing:
        return hands_cuff.chain(k, a, b, LINKS, LINK)
    import math as _m
    span = _m.hypot(b[0] - a[0], b[1] - a[1])
    sag = hands_cuff._sag_for(span, LINKS * LINK)
    c = k.c
    if sag <= 1e-6:
        return hands_cuff.chain(k, a, b, LINKS, LINK)
    n = 200
    pts = []
    for i in range(n + 1):
        t = i / n
        d = 4 * t * (1 - t)
        pts.append((a[0] + (b[0] - a[0]) * t + swing * d, a[1] + (b[1] - a[1]) * t + sag * d))
    cum = [0.0]
    for i in range(n):
        cum.append(cum[-1] + _m.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
    total = cum[-1]

    def at(s_):
        s_ = min(max(s_, 0.0), total)
        j = next((j for j in range(1, n + 1) if cum[j] >= s_), n)
        f = (s_ - cum[j - 1]) / ((cum[j] - cum[j - 1]) or 1.0)
        return (pts[j - 1][0] + (pts[j][0] - pts[j - 1][0]) * f, pts[j - 1][1] + (pts[j][1] - pts[j - 1][1]) * f,
                _m.atan2(pts[j][1] - pts[j - 1][1], pts[j][0] - pts[j - 1][0]))
    link, links = LINK, LINKS
    step = min(link, total / links)
    for i in range(links):
        x, y, ang = at((i + 0.5) * step + (total - step * links) / 2)
        c.save(); c.translate(x, y); c.rotate(ang); c.new_path()
        if i % 2 == 0:
            c.save(); c.scale(link * 0.62, link * 0.36); c.arc(0, 0, 1, 0, 2 * _m.pi); c.restore()
            c.set_source_rgb(*kit.INK); c.set_line_width(link * 0.29 + 2); c.stroke_preserve()
            c.set_source_rgb(*hands_cuff.YELLOW); c.set_line_width(link * 0.29); c.stroke()
        else:
            c.rectangle(-link * 0.55, -link * 0.13, link * 1.10, link * 0.26)
            c.set_source_rgb(*hands_cuff.YELLOW_DARK); c.fill_preserve(); c.set_source_rgb(*kit.INK)
            c.set_line_width(1.2); c.stroke()
        c.restore()
    return {"span": span, "length": links * link, "sag": sag, "over": 0.0}


def arm_again(k, rec, top, bottom):
    """The same arm, drawn again only between world y `top` and `bottom` (the table's top face)."""
    c = k.c
    c.save()
    c.rectangle(-4000, top, 9000, bottom - top); c.clip()
    c.set_matrix(rec["matrix"])
    kit.arm(k, *rec["args"])
    c.restore()


def cuff_open(k, rec, toward):
    """Shot 10 before its click: the ring open, its near half swung away on the hinge (MF's own state; the canon's row
    draws a closed cuff). Drawn after the rig, like the front pass."""
    hx, hy, w, d = _user(k.c, rec)
    c = k.c
    wx, wy = hands_cuff.wrist_point(hx, hy, w, d)
    a = math.atan2(d[1], d[0])
    R = hands_cuff.RY * w
    c.save(); c.translate(wx, wy); c.rotate(a)
    c.translate(0, -R); c.rotate(-1.0); c.translate(0, R)          # swung open on the hinge at the ring's top
    hands_cuff._band(c, w, math.pi / 2, 1.5 * math.pi, hands_cuff.YELLOW)
    c.restore()


def chain_lying(k, a, b, top, links=None, link=None):
    """Both wrists on the table: the chain lies on the table's top in a loose S (the same links and length as
    hands_cuff.chain; its slack goes into the wave, not into a loop hanging over the table's edge). The wave stays
    inside the top face (world y top .. top + 18)."""
    links, link = links or LINKS, link or LINK
    L = links * link
    span = math.hypot(b[0] - a[0], b[1] - a[1])
    if span >= L:
        return chain(k, a, b)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    nx, ny = -math.sin(ang), math.cos(ang)
    waves = max(1, int(round(L / 60.0)))

    def path(A, n=240):
        pts = []
        for i in range(n + 1):
            u = i / n
            off = A * math.sin(u * math.pi * waves) * math.sin(u * math.pi)
            pts.append((a[0] + (b[0] - a[0]) * u + nx * off, a[1] + (b[1] - a[1]) * u + ny * off * 0.35 + 6 * math.sin(u * math.pi)))
        return pts

    def length(pts):
        return sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1))
    lo, hi = 0.0, L
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if length(path(mid)) < L else (lo, mid)
    pts = path((lo + hi) / 2)
    cum = [0.0]
    for i in range(len(pts) - 1):
        cum.append(cum[-1] + math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
    c = k.c
    for i in range(links):
        s_ = (i + 0.5) * link
        j = next((j for j in range(1, len(pts)) if cum[j] >= s_), len(pts) - 1)
        x, y = pts[j]
        a_ = math.atan2(pts[j][1] - pts[j - 1][1], pts[j][0] - pts[j - 1][0])
        c.save(); c.translate(x, y); c.rotate(a_)
        c.new_path()
        if i % 2 == 0:
            c.save(); c.scale(link * 0.62, link * 0.36); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(*hands_cuff.INK); c.set_line_width(link * 0.29 + 2); c.stroke_preserve()
            c.set_source_rgb(*hands_cuff.YELLOW); c.set_line_width(link * 0.29); c.stroke()
        else:
            c.rectangle(-link * 0.55, -link * 0.13, link * 1.10, link * 0.26)
            c.set_source_rgb(*hands_cuff.YELLOW_DARK); c.fill_preserve()
            c.set_source_rgb(*hands_cuff.INK); c.set_line_width(1.2); c.stroke()
        c.restore()
    return {"span": span, "length": L, "lying": True}


def chain_auto(k, a, b, table_top):
    """Lying on the table when both loops are at the table's top, else hanging (hands_cuff.chain)."""
    on = lambda p: table_top - 30 <= p[1] <= table_top + 22
    return chain_lying(k, a, b, table_top) if on(a) and on(b) else chain(k, a, b)


# ---------------------------------------------------------------- the canon's hands (Tomas 11 Dec: "daryk")
# v5's first stills kept kit's ball hand (MF predates the hands canon) and only put the cuff on it. The canon comes
# first: canon_hands.setup() and every cuffed character drawn inside canon_hands.people(). Edition 2026-12-11 (quiet v8,
# the canon's rows) without the tapered arm, so the shots not reworked keep their arms; the taper is a whole-film call.
EDITION = "2026-12-11b"                  # the film's edition (mf_canon): the whole film on the canon hands


def canon_setup():
    import canon_hands as ch
    ch.setup(edition=EDITION)


@contextlib.contextmanager
def hands(left, right):
    import canon_hands as ch
    canon_setup()
    with ch.people(left, right):
        yield


def arm_again_canon(k, rec, top, bottom, shape, side):
    """arm_again with the canon's hand on it: `shape`, drawn as the rig's `side` (-1 its screen-left arm) hand."""
    import hands_ps as hp
    with hands(shape, shape):
        hp._N[0] = 0 if side < 0 else 1
        arm_again(k, rec, top, bottom)
