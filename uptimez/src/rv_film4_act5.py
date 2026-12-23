"""Approved. (E16): Act V acted, 0:28.9-0:39.8 (acting sheet act5 v1, 20 Dec, after Act IV v2 "proceed").

5.1  ROBOT "Yes." (0.30): its screen's rim glows on the word (the robot has no mouth: its screen speaks).
5.2  it rolls the last 24 units to Father (0-0.3); the report unfurls from its chest (0.15-0.85) over Don's shoes;
     Don leans further back from it (no foot slide: rules-legs, a planted stance).
5.3  the board's key (the invoice in Father's pinch, FS3), held.
5.4  the sheet and his fingers slide down into the inside pocket (P: 18 units, 3 deg), the pocket's lip over them.
5.6 / 5.8  the screens: a blip (the rim glows once at the cut).
5.8b DON "Excellent margins." (0.15) lip-synced; two investor's nods.
5.9  Father straightens in his chair (3 units up, 0.10-0.35); his eyes go up to the throne (0.30-0.55).
5.10 DON "Executive infrastructure." (0.15) lip-synced; his palm tilts the throne's back (lean 0.11 -> 0.14,
     0.25-0.75): ~4 px under his still palm (the paint holds both hands; turned with the back it lost the other).
"""
import contextlib
import math
import os
import sys

import rv_film4_act1 as F
import rv_board4_act1 as A1
import rv_board4_act5 as A5
import rv_board4_act2 as A2
import rv_board4 as B

V = "v9"
ease, seg = F.ease, F.seg

SHOTS = [("5.1", 1.07, []), ("5.2", 1.20, []), ("5.3", 1.00, []), ("5.4", 1.00, []), ("5.6", 0.80, []),
         ("5.8", 0.80, []), ("5.8b", 1.55, [("5.8b_don", 0.15, "don")]), ("5.9", 0.80, []),
         ("5.10", 2.20, [("5.10_don", 0.15, "don")])]
THRONE_PIVOT = (430, 478)
DON_58B_DX = 12.0                 # v9 (outside review 2: the lever's red knob "out of his hip"): covered by him
ROLL_FROM = 330.0               # 5.2 v6: it enters at the W frame's left edge (361): half of it already in
ROLL_T = 0.55                   # the roll, then the brake
OVERSHOOT = 4.0                 # v7: it runs past its mark and back (world units)
STOP_GAP = 10.0                 # v7: it stops 10 short of A5.ROBOT_AT (its hand was on Father's chair)
PULSES = [(0.60, 0.02), (0.64, 0.25), (0.74, 0.25), (0.78, 0.65), (0.84, 0.65), (0.88, 0.92), (1.06, 0.92), (1.09, 1.0)]


def report_pulses(t):
    """v7: the report printed in jerks: a twitch (0.60), 25 % (0.64), 65 % (0.78), the floor (0.88), and after it has
    landed one more, unexpected (1.06-1.09)"""
    if t <= PULSES[0][0]:
        return 0.0
    for (ta, ua), (tb, ub) in zip(PULSES, PULSES[1:]):
        if t <= tb:
            return ua + (ub - ua) * ease(seg(t, ta, tb))
    return 1.0


def mix2(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


@contextlib.contextmanager
def patch(mod, name, fn):
    keep = getattr(mod, name)
    setattr(mod, name, fn(keep))
    try:
        yield
    finally:
        setattr(mod, name, keep)


def rim(k, sx, sy, p):
    if p <= 0:
        return
    c = k.c
    r = A2.SCREEN_R
    for lw, a in ((4.0, 0.25), (2.0, 0.5)):
        c.set_source_rgba(0.55, 0.95, 1.0, a * p); c.set_line_width(lw)
        c.arc(sx, sy, r * 0.98, 0, 2 * math.pi); c.stroke()


def screen_glow(p):
    """the robot's screen rim glows (p 0..1) wherever its screen is drawn this frame."""
    import robot_ps as rp

    def wrap(keep):
        def robot(k, *a, **kw):
            o = keep(k, *a, **kw)
            rim(k, *o["screen"][:2], p)
            return o
        return robot
    return patch(rp, "robot", wrap)


def beats(sid, t, dur):
    import don_ps as dp
    ctx = []
    if sid == "5.1":
        ctx.append(screen_glow(math.sin(math.pi * seg(t, 0.30, 0.60))))
        ctx.append(patch(A5, "S51_HOLD", lambda keep: [True]))   # v8 (21 Dec, cold test 3/3): held to its chest, not handed
        return None, ctx
    if sid in ("5.6", "5.8"):
        ctx.append(screen_glow(math.sin(math.pi * seg(t, 0.0, 0.25))))
        return None, ctx
    if sid == "5.2":                                          # v6 (21 Dec, Tomas: "it comes from nowhere"): it rolls in
        import rv_props2 as p2                                # from screen left (the side of 5.1's corner), behind Don,
        import robot_ps as rp                                 # leaning into the move, its wheel turning. v7 (outside
        x1, f0 = A5.ROBOT_AT                                  # review, "tvarkom"): an overshoot and its arms lagging; the
        x1 -= STOP_GAP                                        # report printed in pulses with a shadow; Don's eyes follow
        x0 = ROLL_FROM

        def tilt_at(tt):
            uu_ = seg(tt, 0.0, ROLL_T)
            if tt < ROLL_T:                                   # leans into it accelerating, back braking
                return 0.10 * math.sin(2 * math.pi * uu_)
            w = tt - ROLL_T                                   # past the stop: a small rock, damped
            return -0.07 * math.exp(-6.0 * w) * math.sin(2 * math.pi * 2.4 * w)
        u = seg(t, 0.0, ROLL_T)
        x = x0 + (x1 - x0) * (u * u * (3 - 2 * u)) + OVERSHOOT * math.sin(math.pi * seg(t, ROLL_T - 0.08, ROLL_T + 0.20))
        tilt = tilt_at(t)
        lag = -140.0 * tilt_at(max(0.0, t - 0.10))            # the arms swing behind the body (3 frames late), in degrees
        spin = (x - x0) / 12.0                                # the wheel's turn (radius ~12 world units)
        ctx.append(patch(A5, "ROBOT_AT", lambda keep: (x, f0)))

        def roller(keep):
            def robot(k, x_, feet, s_=0.48, *a, **kw):
                kw["tilt"] = kw.get("tilt", 0.0) + tilt
                if kw.get("arms"):
                    (u0, f0_), (u1, f1_) = kw["arms"]
                    kw["arms"] = ((u0, f0_), (u1 + lag, f1_ + lag))   # its bent arm lags; the straight one stays (it read as a POLE swung)
                B.contact(k, x_, feet, 16)                    # a darker core under the wheel (it rolls on the floor)
                o = keep(k, x_, feet, s_, *a, **kw)
                c = k.c                                       # the wheel's two spokes, turning with the distance
                wx, wy, r = x_, feet - 25 * s_, 23 * s_
                c.save(); c.set_source_rgb(0.62, 0.64, 0.68); c.set_line_width(2.2); c.set_line_cap(1)
                for a_ in (spin, spin + math.pi):
                    c.move_to(wx + 0.45 * r * math.cos(a_), wy + 0.45 * r * math.sin(a_))
                    c.line_to(wx + 0.85 * r * math.cos(a_), wy + 0.85 * r * math.sin(a_))
                c.stroke(); c.restore()
                return o
            return robot
        ctx.append(patch(rp, "robot", roller))
        uu = report_pulses(t)
        drop = 2.5 * math.sin(math.pi * seg(t, 0.97, 1.05)) + 1.5 * math.sin(math.pi * seg(t, 1.12, 1.19))   # it lands, twice

        def report(keep):
            def rep(k, x_, y, s_=1.0, u=0.0):
                if uu <= 0.0 and u == 1.0:
                    return None                               # nothing out until it has stopped
                if u != 1.0:
                    return keep(k, x_, y, s_, u)
                c = k.c
                c.push_group()
                c.save(); c.translate(0, -drop)
                try:
                    o = keep(k, x_, y, s_, uu)
                finally:
                    c.restore()
                pat = c.pop_group()
                c.save(); c.translate(-3, 3); c.set_source_rgba(0.05, 0.06, 0.10, 0.35); c.mask(pat); c.restore()   # its shadow
                c.set_source(pat); c.paint()
                return o
            return rep
        ctx.append(patch(p2, "report", report))
        back = ease(seg(t, 0.30, 0.65))                       # Don leans back as it passes behind him
        ctx.append(F.force(dp, "don", lean=lambda kw: kw.get("lean", 0.0) - 0.05 * back if kw.get("lean") else kw.get("lean", 0.0)))
        if t < 0.40:                                          # his eyes: ahead; to the robot; down with the paper; the floor
            lk = (0.2, 0.3)
        elif t < 0.60:
            lk = mix2((0.2, 0.3), (1.0, 0.0), ease(seg(t, 0.40, 0.53)))         # the robot is at his right
        elif t < 0.95:
            lk = mix2((1.0, 0.0), (0.7, 0.9), ease(seg(t, 0.62, 0.92)))         # the paper coming down
        else:
            lk = mix2((0.7, 0.9), (0.1, 1.1), ease(seg(t, 0.95, 1.05)))         # to his shoes, where it lands
        face = "shock" if t < 1.10 else "neutral"             # 1.10: the shock goes out of his face (confused read angry)

        def eyes(keep):
            def don(k, x_, f_, s_=0.60, pose="stand", face_="neutral", look=(0, 0), *a, **kw):
                return keep(k, x_, f_, s_, pose, face, lk, *a, **kw)
            return don
        ctx.append(patch(dp, "don", eyes))
        return None, ctx
    if sid == "5.3":                                          # v2: closer on Father, the invoice and the robot (Don is out of
        sp = A1.SHOTS["5.3"]()                                # this shot: at 1.7 he was missing from a near-identical frame)
        sp["cam"] = (565, 420, 1.7 * 1.4)
        return sp, ctx
    if sid == "5.4":                                          # v2: the sheet goes BEHIND the pocket's front: 55 units down,
        u = ease(seg(t, 0.15, 0.85))                          # ~40 % hidden, $80 seen until the middle of the move

        def wrap(keep):
            def g54(k):
                import kit
                c = k.c
                x, y = A5.INS
                c.save()
                c.translate(x, y); c.rotate(math.radians(3 * u)); c.translate(-x, -y + 55 * u)
                try:
                    o = keep(k)
                finally:
                    c.restore()
                kit.cut(k, [(x - 90, y + 86), (x + 90, y + 80), (x + 90, y + 130), (x - 90, y + 130)], (0.27, 0.03, 0.09),
                        shadow=True, lw=2.0)                  # the pocket's front, over the sheet and the fingers
                c.set_source_rgba(0.55, 0.10, 0.20, 0.8); c.set_line_width(1.6)   # its welt, catching the light
                c.move_to(x - 88, y + 89); c.line_to(x + 88, y + 83); c.stroke()
                return o
            return g54
        ctx.append(patch(A5, "_gemini_54", wrap))
        return None, ctx
    if sid == "5.8b":                                         # v2: the look to the robot, "Excellent" (a small nod), a pause,
        ctx.append(patch(A5, "DON_T", lambda keep: (keep[0] + DON_58B_DX, keep[1])))   # v9: his hip over the knob
        if t < 0.15:                                          # "margins" (a slower, bigger nod), then the smug reward
            face, nod = "neutral", 0.0
        elif t < 1.35:
            face = "grin"
            nod = 0.25 * math.sin(math.pi * seg(t, 0.18, 0.50)) + 0.55 * math.sin(math.pi * seg(t, 0.75, 1.30))
        else:
            face, nod = "smug", 0.0

        def wrap(keep):
            def don(k, x, f, s_=0.60, pose="stand", face_="neutral", look=(0, 0), *a, **kw):
                return keep(k, x, f, s_, pose, face, (look[0], look[1] + nod), *a, **kw)
            return don
        ctx.append(patch(dp, "don", wrap))
        return None, ctx
    if sid == "5.9":                                          # v2: eyes to Don first, then up to the throne; the head tips
        sp59 = A1.SHOTS["5.9"]()                              # v5 (camera audit): F9, Father alone: only his hands listed
        sp59["hands"] = "father: quiet, quiet; pam: quiet, quiet"   # Pam at her desk is in F9
        up = ease(seg(t, 0.10, 0.35))                         # a little; still for the last 0.2 s
        a1 = ease(seg(t, 0.05, 0.25))
        a2 = ease(seg(t, 0.32, 0.55))
        tip = 0.035 * ease(seg(t, 0.35, 0.60))

        def wrap(keep):
            def father_seat(k, look=A5.FATHER_EYES):
                c = k.c
                lk = (look[0] + (-1.4 - look[0]) * a1, look[1] + (0.4 - look[1]) * a1)
                lk = (lk[0] + (-0.8 - lk[0]) * a2, lk[1] + (-1.0 - lk[1]) * a2)
                cx, cy = A5.S.MARKS["chair"][0], A5.S.MARKS["chair"][1]
                c.save(); c.translate(0, -3 * up); c.translate(cx, cy - 60); c.rotate(-tip); c.translate(-cx, -(cy - 60))
                try:
                    return keep(k, lk)
                finally:
                    c.restore()
            return father_seat
        ctx.append(patch(A5, "father_seat", wrap))
        import rv_props2 as p2                                # v3 (Tomas: the chair's physics): his weight shifts as he
        dip = 2.0 * math.sin(math.pi * seg(t, 0.08, 0.30))    # straightens: the chair gives 2 units and rocks on its feet,
        rk = math.radians(1.6) * math.exp(-6.0 * max(0.0, t - 0.20)) * math.sin(2 * math.pi * 2.0 * max(0.0, t - 0.20))

        def chair_w(keep):
            def chair(k, x, feet, s_=1.0, state="neutral"):
                c = k.c
                px, py = x + p2.FOOT_L[0] * s_, feet            # the rock about the left foot (the long one)
                c.save(); c.translate(px, py); c.rotate(rk); c.translate(-px, -py); c.translate(0, dip)
                try:
                    return keep(k, x, feet, s_, state)
                finally:
                    c.restore()
            return chair
        ctx.append(patch(p2, "chair", chair_w))
        return sp59, ctx
    if sid == "5.10":                                         # the push on the back: lean 0.11 -> 0.14 under his palm (the
        sp = A1.SHOTS["5.10"]()                               # D-510 paint holds both hands: turning it with the back moved
        lean = 0.11 + 0.03 * ease(seg(t, 0.25, 0.75))         # his hanging hand off the frame; ~4 px under a still palm)
        sp["state"] = dict(sp["state"], throne_lean=lean)
        import rv_props as pr                                 # v2: the tag on the crown swings from the push and settles
        sw = 0.0 if t < 0.50 else 0.10 * math.exp(-4.0 * (t - 0.45)) * math.sin(2 * math.pi * 2.2 * (t - 0.45))   # v3: from 0.50 (the first frame at 1.6 deg tripped the COVER check, letters seen whole)

        def wrap(keep):
            def tag(k, x, y, s_=1.0, word="TOMORROW"):
                c = k.c
                c.save(); c.translate(x, y); c.rotate(sw); c.translate(-x, -y)
                try:
                    return keep(k, x, y, s_, word)
                finally:
                    c.restore()
            return tag
        ctx.append(patch(pr, "review_tag", wrap))
        return sp, ctx
    return None, ctx


def main(mode="strip"):
    F.SHOTS[:] = SHOTS
    F.beats = beats
    F.V = V
    F._picks()
    out = "/tmp/rv_act5"
    n, log, marks = F.frames(out)
    print(n, "frames; faults:", log)
    if mode == "strip":
        p = F.strip(out, marks)
        q = p.replace("rv_film4_act1_", "rv_film4_act5_")
        os.replace(p, q)
        print(q)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "strip")
