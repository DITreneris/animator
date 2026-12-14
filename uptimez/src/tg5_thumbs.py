"""Raises for Everyone v5: the thumb probe (13 Dec, Tomas: "jeigu alkune yra sulenkta nykstys negali ziureti zemyn").
rules-hands-and-phones.md: the elbow below the hand (the arm raised) -> the thumb up, toward the head; never down.
hands_lr.side() puts the thumb on side arm * sign(sin a): toward the head in x, which is DOWN on screen when a raised
forearm leans in across the head or the chest. hands_lr.check() does not look at it. This probe logs every drawn hand's
forearm and thumb directions on screen and fails a thumb that points down on a forearm raised or level.
  python3 tg5_thumbs.py            -> every v5 place drawn so far (Pam silhouettes, rig sheet, all of shot A)"""
import math

import hands_lr

LOG = []                     # (place, job, forearm (fx, fy), thumb (tx, ty)) on screen, unit vectors
JOB = [None]
PLACE = [""]
NO_THUMB = ("quiet", "point_t", "thumb")      # quiet: the thumb hidden; point_t: none; thumb: screen-aligned, up
RAISED = math.sin(math.radians(12))           # forearm at or above 12 deg below level counts as raised or level
DOWN = 0.30                                   # the thumb's screen y component: more than this is down


def _unit(x, y):
    n = math.hypot(x, y) or 1.0
    return x / n, y / n


def install():
    """After the canon is set up (hands_lr.setup has wrapped hands_ps.draw)."""
    import hands_ps as hp
    if getattr(hands_lr, "_tg5_rec", None):
        return
    o_rec = hands_lr._record

    def rec(k, hx, hy, w, d, s):
        c = k.c
        f = _unit(*c.user_to_device_distance(d[0], d[1]))
        t = _unit(*c.user_to_device_distance(-d[1] * s, d[0] * s))
        LOG.append((PLACE[0], JOB[0], f, t))
        return o_rec(k, hx, hy, w, d, s)
    hands_lr._record = rec
    o_draw = hp.draw

    def draw(k, g, *a, **kw):
        JOB[0] = g
        return o_draw(k, g, *a, **kw)
    hp.draw = draw
    hands_lr._tg5_rec = (o_rec, hp, o_draw)


def uninstall():
    st = getattr(hands_lr, "_tg5_rec", None)
    if st:
        o_rec, hp, o_draw = st
        hands_lr._record = o_rec
        hp.draw = o_draw
        hands_lr._tg5_rec = None


def faults(log=None):
    out = []
    for place, job, (fx, fy), (tx, ty) in (LOG if log is None else log):
        if job in NO_THUMB:
            continue
        if fy < RAISED and ty > DOWN:
            out.append((place, job, "THUMB DOWN on a %s forearm (forearm %+.0f deg, thumb %+.0f deg)" % (
                "raised" if fy < -RAISED else "level", math.degrees(math.atan2(fy, fx)), math.degrees(math.atan2(ty, tx)))))
    return out


def run_all():
    import cairo
    from kit import Ctx
    import tg_v5
    import tg_canon
    import tg5_pam_silhouettes as PS
    import tg5_sheet as SH
    import tg5_a_board as AB
    import tg_a5 as A
    tg_v5.enable()
    install()
    try:
        for name, target, job in PS.VARIANTS:
            PLACE[0] = "Pam silhouette " + name
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 480)
            PS.draw(Ctx(cairo.Context(s), 0), target, job)
        for i in range(int(A.T_END * 30) + 1 if hasattr(A, "T_END") else 79):
            PLACE[0] = "shot A f%02d" % i
            AB.frame(i / 30.0)
    finally:
        tg_v5.disable()
    for cell in SH.cells():
        PLACE[0] = "rig sheet: " + cell[0]
        SH.render(cell, True)
    uninstall()
    return faults()


if __name__ == "__main__":
    import collections
    tg_v5_faults = run_all()
    places = collections.Counter(p for p, _j, _w in [(f[0].split(" f")[0] if f[0].startswith("shot A") else f[0], f[1], f[2]) for f in tg_v5_faults])
    print("hands logged:", len(LOG), " thumb faults:", len(tg_v5_faults))
    for p, n in places.items():
        print("  %-40s %d" % (p, n))
    seen = set()
    for f in tg_v5_faults:
        key = (f[0].split(" f")[0], f[1])
        if key not in seen:
            seen.add(key); print("   e.g.", f)
