"""DADDY'S HOME loop 2 (plan step 5): Don's weight where he slid like a board: 2.3b he shoves the throne with his whole body, 10.5b he sways while he
whistles, 10.6b and 10.6d he winds up, throws himself in front of the price, goes too far and settles.   install(); degrees, one a drawing, about his feet"""
import math

import dh_anim3_v8 as A3
import dh_gem_hands as GH
import dh_scenes as ds
import dh_don_faces as DF

LEAN = {"2.3b": [-4, -9, -11, -6, 2, 1, 0], "10.6b": [5, -9, -12, -7, -9, -8], "10.6d": [-6, 5, 7, 4, 0, 2, 1]}
SWAY = {"10.5b": (2.2, 0.95)}


def lean():
    sid, t = GH.SHOT[0], DF.T[0]; i = int(t * 12 + 1e-6)
    if sid in SWAY:
        a, p = SWAY[sid]; return a * math.sin(2 * math.pi * t / p)
    q = LEAN.get(sid); return q[min(i, len(q) - 1)] if q else 0.0


def about(real, pick):
    def f(k, *a, **kw):
        d = lean()
        if not d:
            return real(k, *a, **kw)
        x, y = pick(a); c = k.c; c.save(); c.translate(x, y); c.rotate(math.radians(d)); c.translate(-x, -y)
        try:
            o = real(k, *a, **kw)
        finally:
            c.restore()
        r = math.radians(d); turn = lambda p: (x + (p[0] - x) * math.cos(r) - (p[1] - y) * math.sin(r), y + (p[0] - x) * math.sin(r) + (p[1] - y) * math.cos(r))
        o = dict(o, head=turn(o["head"])); return o
    return f


def install():
    ds.dq.don_block = about(ds.dq.don_block, lambda a: (a[0], a[1])); import dh_anim2_v8 as A2; A2.V7.don_at = about(A2.V7.don_at, lambda a: (a[0], a[1]))
    import dh_anim7_v8 as A7
    seq, hop = A7.V7.seq, A7.sc.DRAW["9.5'"]

    def low(*a):                                             # 9.5': the robot's hop a little lower: close up its antenna went into its own words
        A7.V7.seq = lambda t, v: seq(t, [0.48 * q for q in v])
        try:
            return hop(*a)
        finally:
            A7.V7.seq = seq
    A7.sc.DRAW["9.5'"] = low
