"""The nod, for any rig (15 Dec, Tomas: "linktelėjimo rig irgi reikia sukurto, jo reikės ateityje").

Father's nod made general (dh_cast.FATHER_NOD, episode 15, audit 26 Nov): the head and hair drop straight down at the
neck; the body stays still. Two passes: the body below the neck line as drawn, then everything above it moved down by the
drop, clipped so the head slides over the neck (the neck shortens; nothing tears). No tilt: a sideways tip was tried for
Father (sheet v3) and read as an eye roll 2/2.

    import rig_nod as RN
    RN.guard(k, x, feet, s, n=RN.depth(t, t0))          # a guard nodding at t0 (n 0..1)
    RN.nodded(k, neck_y, drop, lambda: any_rig(k, ...))   # any rig: its neck line and the drop in canvas units

n = 0 draws exactly what the rig draws (one pass, no clip): byte-identical, the module only wraps.
The depth of a nod is a fraction of the head: DROP (rig units, multiplied by the rig's scale). The timing is
`depth(t, t0)`: down fast, a short hold, up slower (a nod, not a bow; one beat, ~0.5 s).
"""
import dh_cast as dc

co = dc.co
# the neck line in rig units above the feet (multiply by the rig's scale): where the head meets the collar
NECK = {
    "guard": co.HY + 55,                 # dh_cast._heavy: the head is scaled about (0, HY + 55), the chin
    "father": -300 * 1.12 + 78 + 2,      # dh_cast.father's own (FATHER_NOD)
}
# the depth as a share of the head's height (outside review 15 Dec: "normalise by the head"): a new rig gets its HEAD_H
# measured (chin to crown, rig units) and its NECK, and nods at the same proportions. The reference is the guard's Y.
HEAD_H = {"guard": (55 + 62) * co.HEAD}   # dh_cast._heavy: the chin at HY + 55, the hair's crown at HY - 62, scaled by HEAD
LEVELS = {                                # (head drop, face slide) as shares of HEAD_H
    "micro": (6.0 / HEAD_H["guard"], 0.0),                     # X: "easy to miss" 2/2: only where it should be
    "standard": (6.0 / HEAD_H["guard"], 9.0 / HEAD_H["guard"]),  # Y: "a clear nod" 2/2 (the default)
}                                         # no "deep": Z (10 + 14) read "shrinking into his collar / dozing" 2/2; a deep
                                          # assent is a bow at the hips (bld_office_sil.guard_lean), not a deeper nod


def amounts(rig, level="standard"):
    """(drop, face) in that rig's units for a level"""
    hd, fc = LEVELS[level]
    return hd * HEAD_H[rig], fc * HEAD_H[rig]


DROP = {"guard": 6.0, "father": 6.0}     # rig units at n = 1 (guard: Y on bld_nod_v1_sheet, two cold viewers 2/2;
                                          # Z, 10 + 14, read "shrinking into his collar / dozing" 2/2; X "easy to miss")
FACE = {"guard": 9.0}                     # rig units at n = 1: the face slid down inside the head (dh_cast.GUARD_FACE_DY),
                                          # the hairline with it (the face of a nod); Father's rig has no such switch


def depth(t, t0, down=0.14, hold=0.10, up=0.24):
    """0 before t0; eased to 1 over `down` s, held, eased back to 0 over `up` s"""
    def ease(u):
        u = min(1.0, max(0.0, u))
        return u * u * (3 - 2 * u)
    u = t - t0
    if u <= 0:
        return 0.0
    if u < down:
        return ease(u / down)
    if u < down + hold:
        return 1.0
    return 1.0 - ease((u - down - hold) / up)


def nodded(k, neck, drop, draw):
    """draw a rig twice: below `neck` as it is, above it moved down by `drop` (canvas units). Returns the first pass's
    result (the body's hands and head points: the head point is moved down by `drop` when the result has one)."""
    if not drop:
        return draw()
    c = k.c
    c.save(); c.rectangle(-5000, neck, 10000, 5000); c.clip()
    try:
        o = draw()
    finally:
        c.restore()
    c.save(); c.rectangle(-5000, -5000, 10000, 5000 + neck + drop); c.clip(); c.translate(0, drop)
    try:
        draw()
    finally:
        c.restore()
    if isinstance(o, dict) and o.get("head"):
        o = dict(o, head=(o["head"][0], o["head"][1] + drop))
    return o


def guard(k, x, feet, s=1.0, n=0.0, drop=None, face=None, level=None, **kw):
    """dh_cast.guard with a nod of depth n (0..1): the head drops at the neck and the face slides down inside it.
    level: "micro" / "standard" (LEVELS) instead of drop and face"""
    if level:
        drop, face = amounts("guard", level)
    d = (DROP["guard"] if drop is None else drop) * n * s
    fd = (FACE["guard"] if face is None else face) * n
    old = dc.GUARD_FACE_DY[0]
    dc.GUARD_FACE_DY[0] = fd
    try:
        return nodded(k, feet + NECK["guard"] * s, d, lambda: dc.guard(k, x, feet, s, **kw))
    finally:
        dc.GUARD_FACE_DY[0] = old


def father(k, x, feet, s=1.0, n=0.0, drop=None, **kw):
    """dh_cast.father with a nod of depth n (0..1): the same two passes as FATHER_NOD"""
    d = (DROP["father"] if drop is None else drop) * n * s
    return nodded(k, feet + NECK["father"] * s, d, lambda: dc.father(k, x, feet, s, **kw))
