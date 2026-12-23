"""Approved. (E16) 1.4a: the two Runway keys (Tomas "A", 20 Dec; runway-shot-from-canon). Locked camera, the board's
1.4a framing; Don on his back with the mug up (D-12) in both. first: Father mid-step entering from screen right (the
robot is at the left edge); last: the board's 1.4a, Father stopped over Don. No lip sync (mouths shut), no drift."""
import contextlib
import math
import os
import sys

import rv_board4 as B
import rv_board4_act1 as A1
import rv_board4_act6 as A6
import rv_film4_act1 as F
import rv_gemini_hands as gh
import dh_cast as dc

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-review")


@contextlib.contextmanager
def father_dx(dx):
    """Father, his contact shadow, his F1 hands and the folded chair moved dx (user units); Don and the set stay."""
    f0, c0, l0 = dc.father, B.contact, gh.lay

    def father(k, x, *a, **kw):
        return f0(k, x + dx, *a, **kw)

    def contact(k, x, f, w):
        return c0(k, x + dx if abs(x - 470) < 1 else x, f, w)

    def lay(k, pid, x, *a, **kw):
        return l0(k, pid, x + dx if pid == "F1" else x, *a, **kw)
    dc.father, B.contact, gh.lay = father, contact, lay
    try:
        yield
    finally:
        dc.father, B.contact, gh.lay = f0, c0, l0


def key(dx):
    sp, ctx = F.beats("1.4a", 0.5, 2.90)                       # t < 1.2: the mug up (D-12)
    sp = A1.SHOTS["1.4a"]()
    keep = A1.SHOTS["1.4a"]
    A1.SHOTS["1.4a"] = lambda: sp
    try:
        with contextlib.ExitStack() as st:
            for c in ctx:
                st.enter_context(c)
            st.enter_context(father_dx(dx))
            im, faults, _ = A6.still("1.4a")
    finally:
        A1.SHOTS["1.4a"] = keep
    return im.convert("RGB"), faults


if __name__ == "__main__":
    dxs = [float(a) for a in sys.argv[1:]] or [0.0]
    for dx in dxs:
        im, faults = key(dx)
        p = os.path.join(OUT, "rw_14a_key_dx%+d.png" % dx)
        im.save(p)
        print(p, im.size, "faults:", faults)


SHORT_BOTTOM = [3]
CONTACT_K = [B.F_S]                     # scene units per rig unit at his scale (set from B.F_S)                    # rig units under the feet: covers the coat's last band under the shoes


@contextlib.contextmanager
def short_coat(plate_png):
    """20 Dec (Tomas: "reikes tvarkyti kojas"): the rig's coat body runs to the floor; the standing trousers hide it, the
    walking legs don't (a long red panel between them). For this shot only: before the costume draws the legs, the empty
    room (the plate) is laid over the coat below its hem, between the hem and the shoes. Opt-in, no shared code changed."""
    import cairo
    plate = cairo.ImageSurface.create_from_png(plate_png)
    keep = dc._father_costume

    def costume(k, name, p, body_top, seed):
        c = k.c
        if dc.FATHER_STEP[0]:
            waist = body_top + 150
            pts = [c.user_to_device(px_, py_) for px_, py_ in ((-56, waist + 9), (56, waist + 9), (-56, SHORT_BOTTOM[0]), (56, SHORT_BOTTOM[0]))]
            xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
            c.save(); c.identity_matrix()
            c.rectangle(min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)); c.clip()
            c.set_source_surface(plate, 0, 0); c.paint()
            c.restore()
            c.save(); c.scale(1 / CONTACT_K[0], 1 / CONTACT_K[0])   # the floor shadow under him, laid back
            import rv_set_bp as S_
            S_.R.contact(k, 0, 0, 34)
            c.restore()
        return keep(k, name, p, body_top, seed)
    dc._father_costume = costume
    try:
        yield
    finally:
        dc._father_costume = keep


WALK_FROM, WALK_X0, WALK_STEPS = 200.0, 470.0, 3


def gait(dx):
    """rules-legs `onto a mark` (ps_motion.k_gait's plant) with the `toward` legs: the clock is distance. Each step the
    stance foot holds its world x (the body passes over it at mid-step), the swing foot goes from the last plant to the
    next; the stance side changes each step. dx 0: standing on the mark."""
    L = WALK_FROM / WALK_STEPS
    xb = WALK_X0 + dx
    if dx <= 0.01:
        return dict(body=xb, plant=xb, swing=xb, frac=0.0, mirror=(WALK_STEPS % 2 == 0), moving=False)
    u = (WALK_FROM - dx) / L
    kk = min(WALK_STEPS - 1, int(u)); f = u - kk
    P = WALK_X0 + WALK_FROM - (kk + 0.5) * L
    e = 0.5 - 0.5 * math.cos(math.pi * f)
    S = P + L - 2 * L * e
    if kk == WALK_STEPS - 1:                                   # the last step lands beside the stance foot, not past it
        S = P + L - (L + 0.5 * L) * e
    return dict(body=xb, plant=P, swing=S, frac=f, mirror=(kk % 2 == 1), moving=True)


@contextlib.contextmanager
def walking(dx):
    """Father drawn by ctm_legs.front_walk (rules-legs `toward`, approved in Coming to the Meeting 1.6: one hip, the
    canon front legs under the coat, his own legs clipped under the hem), walking screen-left."""
    import kit
    import ctm_legs
    g = gait(dx)
    f0 = dc.father

    def father(k, x, feet, s, *a, **kw):
        out = {}

        def body(bk, bx, bfeet, bs_):
            keep = dc.FATHER_STEP[0]; dc.FATHER_STEP[0] = None
            try:
                out["o"] = f0(bk, bx, bfeet, bs_, *a, **kw)
            finally:
                dc.FATHER_STEP[0] = keep
        fwd = -1
        m = -1.0 if g["mirror"] else 1.0
        frac = g["frac"] if g["moving"] else 0.0
        origin = g["plant"] - m * ctm_legs.stance_blend("father", frac, fwd) * s
        spec = ctm_legs.BL.COSTUME["father"]
        lift = 0.5 * spec["hip"] * 0.12 * math.sin(math.pi * frac) if g["moving"] else 0.0
        c = k.c
        for fx_, lifted in ((g["plant"], False), (g["swing"], g["moving"] and 0.15 < frac < 0.85)):
            kk_ = 0.6 if lifted else 1.0
            c.save(); c.translate(fx_, feet + 1); c.scale(spec["thick"] * 0.75 * s * kk_, 5 * s * kk_)
            c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(0.05, 0.06, 0.10, 0.14 if lifted else 0.28); c.fill()
        ctm_legs.front_walk(k, origin, feet, s, "father", frac, body, root=x, forward=fwd,
                            swing=g["swing"], swing_lift=lift, dy=(0.0, 0.0), mirror=g["mirror"], knee_cap=9.0)
        return out["o"]
    dc.father = father
    try:
        yield g
    finally:
        dc.father = f0
