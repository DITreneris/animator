"""Approved. (E16): Act IV acted, 0:23.0-0:28.9 (acting sheet act4 v1, 20 Dec, after Act III v2 "proceed").

4.2b a (2.45): FATHER "Good hands." lip-synced from 0.15, his barely visible smile before and after the line (the
     smile is drawn only while he is not speaking: over the mouths it hid them); his eyes on the Client's hand.
     Don beams at Father; DON "Thank you, Dad." from 1.82, lip-synced, still beaming.
4.2b b (0.73): the cut on "...Dad": Don looks down at his own palms (D-palms), the palms rise a little (P); his line
     ends on them. Father does not look at him.
4.4a / 4.4b (1.36 each): PAM "Did anyone review the business?" lip-synced from 0.50 (her own mouth); her eyes on
     Father, sliding to the corner (the robot) before the cut; b: the doubt face, eyes on the robot.
The 4.2b split moved from 1.90/1.28 to 2.45/0.73 so Don's line is said beaming and the palms get their 0.6 s at its end
(the act's length is unchanged: 3.18 + 2.72).
"""
import contextlib
import math
import os
import sys

import rv_film4_act1 as F
import rv_board4_act1 as A1

V = "v4"
ease, seg = F.ease, F.seg

# v4 (21 Dec, outside review 2 + the stills review, Tomas "proceed"): "Thank you, Dad." moved onto 4.2b b, a closer
# shot on Don (the bubble had no place off the Client's mug in the wide): palms, eyes up to Father, the line, a forced
# smile. Don stands DX_42 units right in both shots (the machine grew out of his head in the close).
MUG_GLANCE = [True]               # v11 (21 Dec): 4.2b b, Don's eyes on the mug before Father; False = v10
MUG_LOOK = (-1.6, 0.45)
DX_42 = 0.0                       # 26 tried: the machine is wider than his head (still behind it) and in a he hit the edge
HEAD_42B = (806.0, 318.7)           # his head in world units on DON_37 (dry-measured in the 4.2b wide)


def mix2(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


SHOTS = [("4.2b a", 2.05, [("4.2", 0.15, "father")]),
         ("4.2b b", 1.60, [("4.2b_don", 0.45, "don")]),
         ("4.4a", 1.36, [("4.4", 0.50, "pam")]),
         ("4.4b", 1.36, [("4.4", 0.50 - 1.36, "pam")])]


@contextlib.contextmanager
def patch(mod, name, fn):
    keep = getattr(mod, name)
    setattr(mod, name, fn(keep))
    try:
        yield
    finally:
        setattr(mod, name, keep)


def beats(sid, t, dur):
    """v2 (outside review, Tomas "tvarkom"): the listeners listen (the Client's eyes to Father, then late to Don; Pam in
    the wide follows the speaker); Father's chin on "hands"; Don's palms dip before they rise; 4.4 closer (1.12x) and
    Pam's realisation in her body: eyes first, the doubt face, her head back 8 px, frozen with her mouth shut."""
    import rv_layouts as RL
    import rv_board4_act3 as A3
    import rv_hands as rh
    ctx = []
    if sid in ("4.2b a", "4.2b b"):
        T = t if sid == "4.2b a" else t + 2.05                # time in the whole 4.2b
        import rv_board4_act4 as A4
        dx_ = DX_42
        ctx.append(patch(A3, "DON_37", lambda keep: (keep[0] + dx_, keep[1])))
        to_don = ease(seg(T, 2.00, 2.30))                     # the Client's eyes: Father, then (late) Don
        cl = (-1.2 + 2.4 * to_don, 0.3 - 0.3 * to_don)
        ctx.append(patch(A3, "_client_catch", lambda keep: (lambda k, pose, look, lean=0.0: keep(k, pose, cl, lean))))
        sp = A1.SHOTS[sid]()
        pm_ = ease(seg(T, 1.85, 2.10))                        # Pam behind: on Father while he speaks, then on Don
        sp["pam_look"] = (-0.9 + 1.6 * pm_, 0.4 - 0.2 * pm_)
        if sid == "4.2b a":
            chin = math.sin(math.pi * seg(t, 0.55, 0.95))     # his chin on "hands"
            ctx.append(F.force(rh, "father", look=(1.3, 1.0 - 0.6 * chin)))
            if 0.15 <= t < 0.15 + 1.42:
                ctx.append(patch(RL, "father_smile", lambda keep: (lambda *a, **kw: None)))
            return sp, ctx
        import rv_gemini_hands as gh
        import rv_board4 as B_
        cx, cy, z = sp["cam"]                                 # the close: on his head (dry-measured), 1.6 x 1.08 nearer
        hx, hy = HEAD_42B
        sp = dict(sp)
        sp["cam"] = (hx + dx_ + 10, hy + 40, z * 1.6 * 1.08)      # +10: Pam out (the cut to 4.4a: a 273 px jump)
        sp["hands"] = "client: -, point; don: palm, palm; pam: quiet, -"   # the close: Pam's near hand, his hook only
        sp["edge_ok"] = True                                  # the Client's hook (and mug) from the left edge (Tomas "proceed")
        if MUG_GLANCE[0] and t < 0.30:                        # v11 (outside review B): his palms, a glance at the Client's
            lk = mix2((0, 1.0), MUG_LOOK, ease(seg(t, 0.08, 0.18)))   # mug (the praise is about it), then up to Father
            lk, face = lk, "neutral"
        elif MUG_GLANCE[0] and t < 0.40:
            lk, face = mix2(MUG_LOOK, (-1.5, -0.4), ease(seg(t, 0.30, 0.40))), "neutral"
        elif t < 0.25:                                        # his palms; eyes up to Father (off left); the line; a forced
            lk, face = (0, 1.0), "neutral"                    # smile after it
        elif t < 0.40:
            lk, face = mix2((0, 1.0), (-1.5, -0.4), ease(seg(t, 0.25, 0.40))), "neutral"
        elif t < 1.46:
            lk, face = (-1.5, -0.4), "neutral"
        else:
            lk, face = (-1.5, -0.4), "grin"
        ctx.append(patch(A4, "don_hands", lambda keep: (lambda k, x, f, face_="neutral", look=(0, 1.0), **kw:
                                                        (B_.contact(k, x, f, 30), keep(k, x, f, face, lk, **kw))[1])))
        dip = math.sin(math.pi * seg(t, 0.0, 0.10))           # 3 frames down first, then the rise
        u = ease(seg(t, 0.10, 0.40))
        dy = 1.6 * (1 - u) + 0.8 * dip
        gh.WRIST_TURN["D-palms"] = (-6.0, (420, 1075), (343, 1069, 500, 1266), (0, -9))   # his right palm a little higher,
                                                                                          # turned (not a mirrored pair)

        @contextlib.contextmanager
        def rise():
            gh.NUDGE["D-palms"] = (0.0, dy)
            try:
                yield
            finally:
                gh.NUDGE.pop("D-palms", None)
                gh.WRIST_TURN.pop("D-palms", None)
        ctx.append(rise())
        return sp, ctx
    if sid in ("4.4a", "4.4b"):
        sp = A1.SHOTS[sid]()
        cx, cy, z = sp["cam"]
        sp["cam"] = (cx, cy + 10, z * 1.12)                   # 12 % closer, less wall over her
        if sid == "4.4a":                                     # her eyes go first, before the cut
            e = ease(seg(t, 1.05, 1.36))
            sp["pam_look"] = (-1.0 - 0.4 * e, 0.5 - 0.6 * e)
            return sp, ctx
        back = ease(seg(t, 0.15, 0.45))                       # the doubt lands: her head (her whole figure) back 8 px
        import pam_mf as pm

        def wrap(keep):
            def pam(k, x, feet, *a, **kw):
                c = k.c
                c.save(); c.translate(1.4 * back, -0.6 * back)   # away from the corner, a touch up (units: ~5.5 px)
                try:
                    return keep(k, x, feet, *a, **kw)
                finally:
                    c.restore()
            return pam
        ctx.append(patch(pm, "pam", wrap))
        return sp, ctx
    return None, ctx


@contextlib.contextmanager
def pam_mouth(code):
    if not code:
        yield
        return
    import pam_mf as pm
    keep = pm.pam

    def pam(*a, **kw):
        kw["mouth"] = code
        return keep(*a, **kw)
    pm.pam = pam
    try:
        yield
    finally:
        pm.pam = keep


def main(mode="strip"):
    F.SHOTS[:] = SHOTS
    F.beats = beats
    F.V = V
    keep_speaking = F.L.speaking

    @contextlib.contextmanager
    def speaking(m):
        with keep_speaking(m), pam_mouth(m.get("pam")):
            yield
    F.L.speaking = speaking
    F._picks()
    out = "/tmp/rv_act4"
    n, log, marks = F.frames(out)
    print(n, "frames; faults:", log)
    if mode == "strip":
        p = F.strip(out, marks)
        q = p.replace("rv_film4_act1_", "rv_film4_act4_")
        os.replace(p, q)
        print(q)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "strip")
