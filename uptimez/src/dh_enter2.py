"""DADDY'S HOME loop 2, 9.1b-9.2': the bodyguards come in, from *Coming to the Meeting* (Tomas, 23 Dec: "turejome bodyguards iejima ir
vaiksciojima ... reuse"): their Gemini clasp (ctm_big_hands), the duck under the lintel and the canon front legs (ctm_legs.front_walk).
9.1b: the first ducks in under the blind and goes to the right mark, the second right behind him to the left one. 9.2: they step apart,
Father stands in the doorway. 9.2': he walks to his mark between them, slowly; his hands do not swing.
OVER draws in the room's own units (dh_office2), twelve drawings a second."""
import math

import cairo

import bp_leg_side as BL
import ctm_big_hands as BH
import ctm_legs
import dh_cast as dc
import dh_scenes as ds

GS, FS = ds.GS, ds.FS
DX, DY = -13, -342
DOOR = (20, 219, 114, 181)                                  # inside the jambs, under the blind, down to the threshold
SILL = (77.0, 399.0)
MARK_R, MARK_L = (167.0, 452.0), (57.0, 452.0)
GAP_L, GAP_R = (ds.GAP7[0] + DX - 4, 452.0), (ds.GAP7[1] + DX + 6, 452.0)
FATHER = (112.0, 480.0)
DUCK = 0.80
LEN = {"9.1b": 14}                                          # drawings: the film's 0.5 s was a held picture; a walk needs its time


def ease(u):
    return u * u * (3 - 2 * u)


def walk(k, who, a, b, u, steps, s, body, mirror0=False):
    """who at u 0..1 of the way from a to b in a whole number of steps: the planted foot stays where it landed"""
    if u <= 0 or u >= 1:
        p = a if u <= 0 else b; body(k, p[0], p[1], s); return p
    P = lambda d: (a[0] + (b[0] - a[0]) * d / steps, a[1] + (b[1] - a[1]) * d / steps); d = u * steps; n = min(steps - 1, int(d)); frac = min(0.999, d - n)
    at = lambda j: max(0.0, min(float(steps), j + 0.5)); spec = BL.COSTUME[who]; side = (BL._gap(spec["hip"]) + spec["splay"]) * s
    st = 1.0 if (n % 2 == 0) != mirror0 else -1.0; off = lambda p, sg: (p[0] + sg * side, p[1])
    plant = off(P(at(n)), st); swing = off(P(at(n - 1) + frac * (at(n + 1) - at(n - 1))), -st); x, y = P(d); m = st < 0
    lift = 0.5 * spec["hip"] * 0.12 * math.sin(math.pi * frac)
    ctm_legs.front_walk(k, plant[0] - (-1.0 if m else 1.0) * ctm_legs.stance_blend(who, frac, 1) * s, y, s, who, frac, lambda bk, bx, bf, bs: body(bk, bx, bf, bs), root=x, forward=1,
                        swing=swing[0], swing_lift=lift, dy=(plant[1] - y, swing[1] - y), mirror=m, knee_cap=9.0)
    return x, y


def ground(a, b, u, steps):
    """the floor under his feet in mid-step: between the planted foot and the swinging one"""
    if not 0 < u < 1:
        return a[1] + (b[1] - a[1]) * max(0, min(1, u))
    d = u * steps; n = min(steps - 1, int(d)); f = d - n; at = lambda j: max(0.0, min(float(steps), j + 0.5)); m = (at(n) + max(at(n), at(n - 1) + f * (at(n + 1) - at(n - 1)))) / 2 - 0.12 * f
    return a[1] + (b[1] - a[1]) * m / steps


def shadow(k, x, y, w=44):
    c = k.c; c.save(); c.set_source_rgba(0.10, 0.07, 0.05, 0.20); c.translate(x, y + 1); c.scale(w, 6); c.arc(0, 0, 1, 0, 6.2832); c.fill(); c.restore()


def guard(k, a, b, u, steps, flip, duck=1.0, inside=False, mirror0=False):
    c = k.c; night = inside and c.push_group() is None; x, y = a[0] + (b[0] - a[0]) * max(0, min(1, u)), a[1] + (b[1] - a[1]) * max(0, min(1, u)); c.save()
    if inside:
        c.rectangle(*DOOR); c.clip()
    else:
        shadow(k, x, ground(a, b, u, steps))
    if duck != 1.0:
        c.translate(x, y); c.scale(1, duck); c.translate(-x, -y)
    walk(k, "guard", a, b, u, steps, GS, lambda bk, bx, bf, bs: dc.guard(bk, bx, bf, bs, flip=flip, seed=1610 if flip else 1600), mirror0)
    if inside:                                              # the street's dark on him until he is over the threshold
        c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(0.25, 0.32, 0.40, 0.28); c.paint()
    c.restore()
    if night:
        c.pop_group_to_source(); c.paint()


def coming(k, i, i0, to, flip, steps, mirror0):
    """drawing i: 2 drawings ducked in the doorway, then over the threshold and up out of the duck"""
    j = i - i0
    if j < 0:
        return
    if j < 2:
        guard(k, SILL, to, 0.0, steps, flip, DUCK - (0.03 if j == 0 else 0.0), True); return
    u = min(1.0, (j - 1) / 6.0); u = 1 - (1 - u) ** 1.5; r = ease(min(1.0, max(0.0, (j - 2) / 3.0))); guard(k, SILL, to, u, steps, flip, DUCK + (1 - DUCK) * r + (0.012 if j == 6 else 0), False, mirror0)


def r_in(k, box, t, tt, n):
    i = int(round(t * 12)); coming(k, i, 5, MARK_L, False, 2, False) if i < 7 else None
    coming(k, i, 0, MARK_R, True, 3, True); i >= 7 and coming(k, i, 5, MARK_L, False, 2, False)


def father(k, u, steps=2, a=(80.0, 400.0)):
    x, y = a[0] + (FATHER[0] - a[0]) * u, a[1] + (FATHER[1] - a[1]) * u; shadow(k, x, ground(a, FATHER, u, steps), 34)
    s = FS * (0.86 + 0.14 * u)                               # farther away in the doorway: smaller, his eyes under the blind
    c = k.c; c.save()
    if u <= 0:                                               # still in the doorway: his hair behind the blind
        c.rectangle(*DOOR); c.clip()
    walk(k, "father", a, FATHER, u, steps, s, lambda bk, bx, bf, bs: dc.father(bk, bx, bf, bs, look=(0.3, 0.1))); c.restore()


def r_gap(k, box, t, tt, n):
    i = int(round(t * 12)); father(k, 0.0)
    ur, ul = min(1.0, i / 5.0), min(1.0, max(0, i - 2) / 5.0)       # the right one first, the left two drawings later
    guard(k, MARK_L, GAP_L, ul, 1, False); guard(k, MARK_R, GAP_R, ur, 1, True)


def r_step(k, box, t, tt, n):
    i = int(round(t * 12)); u = min(1.0, (i + 1) / 10.0); u = u if u < 0.8 else 0.8 + 0.2 * ease((u - 0.8) / 0.2)
    guard(k, MARK_L, GAP_L, 1.0, 1, False); guard(k, MARK_R, GAP_R, 1.0, 1, True); father(k, u)


def r_open_hands(k, x, feet, s, pose, flip=False, seed=1600, mouth=None):
    """a guard whose arms are not folded: the rig without its hands, the painted ones at its wrists"""
    import dh_gem_hands as GH
    with BH.no_hands():
        o = BH._ORIG["guard"](k, x, feet, s, pose=pose, flip=flip, seed=seed, mouth=mouth)
    if GH2SKIP():
        pass
    hs = sorted(o["hands"], key=lambda h: h[0])
    for q, (hx, hy) in enumerate(hs):
        a = math.radians(pose[2 * q] + pose[2 * q + 1]); d = (math.sin(a), math.cos(a)); arm = -1 if q == 0 else 1
        if arm == GH2SKIP():
            continue
        GH.lay(k, "guard", "chest" if d[1] < 0 else "rest", hx, hy, W * s, d, arm)
    return o


W = 30.0


def GH2SKIP():
    import dh_gem_hands2 as G2
    return G2.SKIP[0]


OVER = {"9.1b": r_in, "9.2": r_gap, "9.2'": r_step}


def install():
    BH.install(); g0 = dc.guard

    def guard_(k, x, feet, s=1.0, pose=None, flip=False, seed=1600, mouth=None):
        if pose is not None and pose is not dc.GUARD_POSE:
            return r_open_hands(k, x, feet, s, pose, flip, seed, mouth)
        return g0(k, x, feet, s, pose=pose, flip=flip, seed=seed, mouth=mouth)
    dc.guard = guard_
