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

V = "v3"
ease, seg = F.ease, F.seg

SHOTS = [("4.2b a", 2.45, [("4.2", 0.15, "father"), ("4.2b_don", 1.82, "don")]),
         ("4.2b b", 0.45, [("4.2b_don", 1.82 - 2.45, "don")]),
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
        T = t if sid == "4.2b a" else t + 2.45                # time in the whole 4.2b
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
        dip = math.sin(math.pi * seg(t, 0.0, 0.10))           # 3 frames down first, then the rise
        u = ease(seg(t, 0.10, 0.40))
        dy = 1.6 * (1 - u) + 0.8 * dip

        @contextlib.contextmanager
        def rise():
            gh.NUDGE["D-palms"] = (0.0, dy)
            try:
                yield
            finally:
                gh.NUDGE.pop("D-palms", None)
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
