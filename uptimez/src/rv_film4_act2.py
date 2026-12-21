"""Approved. (E16): Act II acted, 0:10.2-0:16.6 (acting sheet act2 v1; Tomas 20 Dec: 2.1 in code, held keys).

The Act I machine (rv_film4_act1: render, life layer, lip sync, frames, strip) with Act II's shots and beats.
2.1  Don: D-back -> D-back2 (the scramble, a cut at 0.15, the body up 4 px); Sofia drops into the throne (0-0.15,
     from 10 px above, a squash on the landing), the cushion puffs (0.12-0.45); Father: FS2 (rest) -> FS1 (the palm,
     a cut at 0.70); 1.05-1.25 her eyes slide to the robot. The board keeps her in the throne (2.3 opens on it).
2.3  the robot rolls the last 28 px up to Father (0-0.6, ease out; 70 crossed Sofia in the throne), the report held out; 0.5-0.75 Father's palm lifts again
     (the cut-out 8 px, P); 0.9 the report arm withdraws (a cut), a settle.
2.4  hold (the insert's own push).
2.5  Sofia: "We'll be in touch." lip-synced (sofia_da's own mouth); 0.9-1.3 the robot's eyes slide to its corner.
2.5i the card off the clip (seg4's slide).
2.6a the oil tear runs down (0.05-0.40, eased); 2.6b NOTED. held.
"""
import contextlib
import math
import os
import sys

import rv_film4_act1 as F
import rv_board4_act2 as A2
import rv_board4_act1 as A1

V = "v7"
ease, seg = F.ease, F.seg


def lerp(a, b, u):
    return a + (b - a) * u

# v2 (grill after the outside audit, 20 Dec): 2.5i before 2.5 (the theft, then HR's verdict); 2.3 1.40 -> 1.00 and
# 2.4 0.80 -> 0.60 pay for the tear and NOTED. (one shot "2.6", 1.40): the film stays 55.8 s.
SHOTS = [("2.1", 1.40, []), ("2.3", 1.00, []), ("2.4", 0.60, []), ("2.5i", 0.60, []),
         ("2.5", 1.47, [("2.5", 0.15, "sofia")]), ("2.6", 1.40, [])]
T0 = 10.18
SEATED_HANDS = {"2.1", "2.3", "2.4"}   # 21 Dec: Sofía in the throne, Gemini hands (S21)
ROLL_23 = 200.0
ROBOT_25_DX = 14                  # v3: 20 -> 14 (21 Dec): at 20 the plant's leaves sat on its antenna


@contextlib.contextmanager
def patch(mod, name, fn):
    keep = getattr(mod, name)
    setattr(mod, name, fn(keep))
    try:
        yield
    finally:
        setattr(mod, name, keep)


def sofia_drop(t):
    """2.1: she drops into the throne from 10 px above; a squash on the landing; the cushion puffs."""
    u = ease(seg(t, 0.0, 0.15))
    dy = -10 * (1 - u)
    sq = 1.0 - 0.05 * math.sin(math.pi * seg(t, 0.12, 0.32))

    def wrap(keep):
        def sofia_throne(k, look=(0.3, -0.5)):
            c = k.c
            c.save()
            c.translate(0, dy)
            head = [None]
            # the squash about the seat: measured after a dry call would cost a draw; the seat is ~0.47*190 below the head
            c.save()
            o = keep(k, look)
            c.restore()
            c.restore()
            head[0] = o
            p = ease(seg(t, 0.12, 0.45))
            if 0 < p < 1:                                     # the cushion puffs out at both hips and fades
                hx, hy = o
                for sx in (-1, 1):
                    for i in range(3):
                        r = (4 + 6 * p) * (1 - 0.2 * i)
                        cx = hx + sx * (34 + 16 * p + 7 * i)
                        cy = hy + 88 - 6 * i * p
                        c.set_source_rgba(0.93, 0.92, 0.88, 0.75 * (1 - p))
                        c.arc(cx, cy, r, 0, 2 * math.pi); c.fill()
            return o
        return sofia_throne
    return wrap, sq



@contextlib.contextmanager
def sofia_rig_patch():
    """21 Dec (Tomas: "Sofía's hand with the pearl plays badly"): her Gemini hands (rv_patch, row 52) laid in her rig's
    coordinates, not on the screen: the screen-space patch slid under the film's camera and drift."""
    import rv_board4_patch as P
    keep = P.ON[0]
    P.ON[0] = False
    try:
        yield
    finally:
        P.ON[0] = keep


def with_sofia_hands(sp, pid):
    import rv_gemini_hands as gh
    import rv_board4_act2 as A2_
    d0 = sp["draw"]

    def draw(k):
        h = d0(k)
        gh.paste_pose(k, pid, A2_.SOF_25[0], A2_.SOF_25[1], A2_.SOF_S)
        return h
    sp = dict(sp)
    sp["draw"] = draw
    return sp


def sofia_seated_hands():
    """21 Dec (Tomas: "Sofía's first shot: a bad hand"): her seated hands = the Gemini paint S21 (both hands on the
    clipboard's lower edge in her lap), laid over the throne rig in the rig's coordinates (anchor in poses.json)"""
    import rv_gemini_hands as gh

    def wrap(keep):
        def sofia_throne(k, *a, **kw):
            o = keep(k, *a, **kw)
            an = gh._meta()["S21"]["anchor"]
            gh.paste_pose(k, "S21", an["x"], an["feet"], an["s"])
            return o
        return sofia_throne
    return patch(A2, "sofia_throne", wrap)

def beats(sid, t, dur):
    if sid in SEATED_HANDS:
        ctx0 = [sofia_seated_hands()]
    else:
        ctx0 = []
    import rv_poses as rpo
    ctx = list(ctx0)
    if sid == "2.1":
        wrap, _ = sofia_drop(t)
        ctx.append(patch(A2, "sofia_throne", wrap))
        if t < 0.15 or t >= 0.95:                             # the scramble: flat, the arms bent pushing up, and (v2,
            ctx.append(F.force(rpo, "don_on_back", arm=(-8, 0, 8, 0)))   # Q3 A) flat again: he stays on the floor
        if t < 0.70:                                          # Father at rest, then the palm (a cut, FS2 -> FS1)
            ctx.append(F.force(rpo, "father_folding", arms=(-30, 26, 30, -26), hands=("quiet", "quiet")))
        lk = ease(seg(t, 1.05, 1.25))
        ctx.append(patch(A2, "sofia_throne", lambda keep: (lambda k, look=(0.3, -0.5):
                                                           keep(k, (lerp(0.3, 1.0, lk), lerp(-0.5, 0.2, lk))))))
        return None, ctx
    if sid == "2.3":
        import rv_board4 as B
        import rv_layouts as RL
        ctx.append(patch(A2, "father_palm", lambda keep: (lambda k, look=(-1, 0): keep(k, (-1.0, 0.45)))))   # eyes on it
        ctx.append(patch(RL, "sofia_in_throne", lambda keep: (lambda k, face="smile", look=(0, -0.3):
                                                             keep(k, "interested", (0.7, 0.7)))))   # eyes down to its card
        sp23 = with_don(A2.s23())                          # v2 (Q3 A): Don still on the floor beside it
        u = ease(seg(t, 0.0, 0.75))                          # v7 (cold test 2: 0.50 caught one tile); v5 (21 Dec, cold test 3/3 "pops in"): from past the frame's
        x0, f0 = A2.ROBOT_AT                                  # left edge (W: 520 - 540/2/1.7 = 361), not 28 units off its mark
        ctx.append(patch(A2, "ROBOT_AT", lambda keep: (x0 - ROLL_23 * (1 - u), f0)))
        if t >= 0.85:
            ctx.append(patch(A2, "robot_with_report", lambda keep: (lambda k, x, f, look=(1, -0.3), badge=True, out=True:
                                                                   keep(k, x, f, look, badge, False))))
        import rv_gemini_hands as gh
        lift = -8 * math.sin(math.pi * seg(t, 0.35, 0.6))

        @contextlib.contextmanager
        def nudge():
            gh.NUDGE["FS1"] = (0.0, lift)
            try:
                yield
            finally:
                gh.NUDGE.pop("FS1", None)
        ctx.append(nudge())
        return sp23, ctx
    if sid == "2.5":                                          # v2 (Q2 A): closer, the pair apart
        sp = A1.SHOTS["2.5"]()
        cx, cy, z = sp["cam"]
        sp["cam"] = (cx + 30, cy + 22, z * 1.3)
        ctx.append(patch(A2, "STATION", lambda keep: (keep[0] - ROBOT_25_DX, keep[1] - 6)))
        sp["plant_fade"] = 0.80                               # v3 (21 Dec, Tomas b): the plant quieter, as 5.1; the robot 6
        import rv_board4 as B_                                # units right (its head off the trunk); contact shadows doubled
        ctx.append(patch(B_, "contact", lambda keep: (lambda k, x, f, w=30: (keep(k, x, f, w), keep(k, x, f, w * 0.7))[0])))
        e = ease(seg(t, 0.9, 1.3))
        ctx.append(patch(A2, "flat_face", lambda keep: (lambda k, sx, sy, look=(0, 0):
                                                       keep(k, sx, sy, (lerp(1, -1, e), lerp(0.3, -0.6, e))))))
        ctx.append(sofia_rig_patch())                         # v6 (21 Dec): her Gemini hands in her rig's coordinates
        return with_sofia_hands(sp, "S25"), ctx
    if sid == "2.5i":
        import rv_gemini_hands as gh

        @contextlib.contextmanager
        def slide():
            import robot_tg as rt
            r = math.sin(math.pi * seg(t, 0.12, 0.26))        # v2 (audit): the pinch closes, the card resists (it stretches
            dx = -0.5 * r - 3.0 * ease(seg(t, 0.28, 0.48))     # 0.5 off and springs), snaps at 0.27, comes away
            dy = 0.15 * r + 0.8 * ease(seg(t, 0.28, 0.48))
            gh.NUDGE["G7"] = (dx, dy)
            keep = rt.tg_badge

            def badge(k, x0, y0, seed, label="HR"):          # the card rides the pinch (drawn inside scale 0.42)
                return keep(k, x0 + dx / 0.42, y0 + dy / 0.42, seed, label)
            rt.tg_badge = badge
            try:
                yield
            finally:
                gh.NUDGE.pop("G7", None)
                rt.tg_badge = keep
        ctx.append(slide())
        return None, ctx
    if sid == "2.6":
        return tear_shot(t), ctx
    return None, ctx


def with_don(sp):
    """2.3 (v2, Q3 A): the board's 2.3 has no Don; he is drawn where 2.1 left him, flat on the floor, after the cast
    (2.1's order: he is the nearest to the lens)."""
    import rv_board4 as B
    import rv_poses as rpo
    d0 = sp["draw"]

    def draw(k):
        h = d0(k)
        h["don"] = rpo.don_on_back(k, *B.DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, 8, 0), face="neutral",
                                   look=(1.0, -0.4))["head"]
        return h
    sp["draw"] = draw
    sp["hands"] = sp["hands"] + "; don: quiet, quiet"
    return sp


TEAR = [(0.00, 0.20, "down"), (0.20, 0.35, "up"), (0.35, 0.45, "bead"), (0.45, 0.60, "stretch"), (0.60, 0.80, "run"),
        (0.80, 0.95, "pause"), (0.95, 1.40, "NOTED.")]


def tear_shot(t):
    """2.6 (v2, the audit's beat): it looks at its empty chest, back up; a bead grows at the eye, stretches, runs down
    touching the screen; a deadpan pause; NOTED. The tear 25 % smaller than the board's; the mouth stays flat."""
    import robot_ps as rp
    import rv_layouts as RL
    import rv_board4 as B
    x, f = A2.STATION
    sp = A2.close_spec(x, f, "2.6: the tear, then NOTED.", flat=True, badge=False)
    look = (0, 2.0) if t < 0.20 else (0, lerp(2.0, 0.0, ease(seg(t, 0.20, 0.35))))   # its eyes down to the empty chest

    def draw(k):
        c = k.c
        with RL.no_badge():
            B.contact(k, x, f, 26)
            o = rp.robot(k, x, f, 0.48, look=(0, 0))
        sx, sy = o["screen"][:2]
        if t >= 0.95:
            import rv_props as pr
            pr.screen(k, sx, sy, A2.SCREEN_R, "NOTED.")
            return {}
        A2.flat_face(k, sx, sy, look)
        if t < 0.35:
            return {}
        g = ease(seg(t, 0.35, 0.45))                          # the bead grows at the eye's outer corner
        st = ease(seg(t, 0.45, 0.60))                         # it stretches
        run = ease(seg(t, 0.60, 0.80))                        # it runs down, touching the screen
        ex, ey = sx + 14, sy - 3                              # under the right eye's outer corner, clear of the mouth
        y = ey + 13 * run
        sc = 0.75 * 0.75 * (0.30 + 0.70 * g)            # the board's 2.1 drop read as a sticker: a quarter less than a bead's own size
        if run > 0:                                           # the wet trail behind it
            c.set_source_rgba(0.12, 0.11, 0.10, 0.5); c.set_line_width(1.4); c.set_line_cap(1)
            c.move_to(ex, ey); c.line_to(ex + 1.5 * run, y - 3); c.stroke(); c.set_line_cap(0)
        c.save(); c.translate(ex + 1.5 * run, y + 4 * st); c.scale(sc, sc * (1 + 0.35 * st * (1 - run)))
        c.move_to(0, -6); c.curve_to(5, 0, 5, 6, 0, 7); c.curve_to(-5, 6, -5, 0, 0, -6); c.close_path()
        c.set_source_rgb(0.12, 0.11, 0.10); c.fill_preserve(); c.set_source_rgb(0.62, 0.66, 0.72)
        c.set_line_width(0.9 / max(sc, 0.4)); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.9); c.arc(-1.5, 1, 1.4, 0, 2 * math.pi); c.fill()
        c.restore()
        return {}
    sp["draw"] = draw
    return sp


@contextlib.contextmanager
def sofia_mouth(code):
    import rv_props as pr
    if not code:
        yield
        return
    keep = pr.sd.sofia

    def sofia(*a, **kw):
        kw["mouth"] = code
        return keep(*a, **kw)
    pr.sd.sofia = sofia
    try:
        yield
    finally:
        pr.sd.sofia = keep


def main(mode="strip"):
    A1.SHOTS.setdefault("2.6", lambda: tear_shot(0.0))
    F.SHOTS[:] = SHOTS
    F.beats = beats
    F.V = V
    keep_speaking = F.L.speaking

    @contextlib.contextmanager
    def speaking(m):
        with keep_speaking(m), sofia_mouth(m.get("sofia")):
            yield
    F.L.speaking = speaking
    F._picks()
    out = "/tmp/rv_act2"
    n, log, marks = F.frames(out)
    print(n, "frames; faults:", log)
    if mode == "strip":
        p = F.strip(out, marks)
        q = p.replace("rv_film4_act1_", "rv_film4_act2_")
        os.replace(p, q)
        print(q)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "strip")
