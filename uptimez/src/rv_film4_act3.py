"""Approved. (E16): Act III acted, 0:16.6-0:23.0 (acting sheet act3 v1, Tomas "proceed" 20 Dec).

The Act I machine (rv_film4_act1) with Act III's shots and beats; seg3's coded keys reused.
3.2  0-0.45 Don looks up at his filter on the machine (neutral); 0.5 turns to Father, proud (grin) - a cut of the
     head; the Client's eyes on Don; Pam still.
3.3  the panel; on the panel's voice (0.3) the screen's glow pulses once; the needle trembles in the green.
3.4a "Approved." lip-synced (0.5), eyes on Father, a small chin lift on it.
3.4b the press (seg3's slide of D3 onto the button).
3.7a/b/c/i  seg3's keys (the shake, the hook, the steam, the cut-in).
"""
import contextlib
import math
import os
import sys

import rv_film4_act1 as F
import rv_board4_act3 as A3
import rv_board4_act1 as A1

V = "v4"
ease, seg = F.ease, F.seg

# v2 (outside review + Tomas "improve", 20 Dec): 3.3 1.80 -> 1.55 (the panel's line from 0.10), 3.4a 1.59 -> 1.45,
# the catch 1.40 -> 1.80 (a 0.55 / b 0.45 / c 0.45 / i 0.35): Act III stays 6.40 s.
SHOTS = [("3.2", 1.00, []), ("3.3", 1.55, []), ("3.4a", 1.20, [("3.4", 0.50, "don")]), ("3.4b", 0.85, []), ("3.4c", 0.40, []),
         ("3.7a", 0.55, []), ("3.7b", 0.45, []), ("3.7c", 0.45, []), ("3.7i", 0.35, [])]
PANEL_AT = 0.10
A1.SHOTS.setdefault("3.4c", A1.SHOTS.get("3.4a") or (lambda: A3.SHOTS["3.4a"]()))
import rv_cams as _rc
_rc.NO_DRIFT.add("3.4c")       # 3.4c: no drift (it slid Pam's hand into the frame edge for 4 frames)
C34C_FOLLOW = 0.6                 # 3.4c: the camera follows him part of the way (the red panel stays in frame)
GROPE = [True]                    # v3 opt-in: 3.4b gropes (0.85 s; 3.4a 1.45 -> 1.20)


@contextlib.contextmanager
def patch(mod, name, fn):
    keep = getattr(mod, name)
    setattr(mod, name, fn(keep))
    try:
        yield
    finally:
        setattr(mod, name, keep)


def don_look(face, look):
    return patch(A3, "don_at", lambda keep: (lambda k, x, f, face_="smug", look_=(-1, -0.2), **kw:
                                             keep(k, x, f, face, look, **kw)))


MUG_PATH = [(0.00, (0, 0), 0.0), (0.15, (0, 0), 0.0), (0.25, (5, 0), -0.05), (0.40, (8, 2), -0.70),
            (0.55, (4, 16), -1.10)]                                       # 3.7a: shake, slide, tip, drop (from DESK_END)
MUG_AIR = [(0.00, (4, 16), -1.10), (0.12, (-6, 30), -1.55)]               # 3.7b: still falling, not yet caught


def _path(P, t):
    for (t0, p0, r0), (t1, p1, r1) in zip(P, P[1:]):
        if t <= t1:
            u = ease(seg(t, t0, t1))
            return (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u), r0 + (r1 - r0) * u
    return P[-1][1], P[-1][2]


def mug_at(P, t):
    """the mug from DESK_END along a path (dx, dy, turn); a tremble while the machine shakes, then off the edge."""
    import da_cups as cups
    (dx, dy), rot = _path(P, t)
    jit = 0.8 * math.sin(t * 90.0) if P is MUG_PATH and t < 0.25 else 0.0

    def mug_tipping(k):
        cups.install()
        c = k.c
        c.save(); c.translate(A3.DESK_END[0] - 4 + dx + jit, A3.DESK_END[1] + 2 + dy); c.rotate(rot)
        cups.mug(k, 0, 0, cups.MUG_FLOOR * 0.8, handle=-1, kind="mustard", state="rest")
        c.restore()
    return patch(A3, "mug_tipping", lambda keep: mug_tipping)


def mug_swing(ang):
    """the caught mug swings once on his finger (about the hand)."""
    import rv_board4_hold as hold

    def wrap(keep):
        def mug_hold(k, wrist, w, out, s_, skin, kind="mustard", d=None):
            c = k.c
            c.save(); c.translate(*wrist); c.rotate(ang); c.translate(-wrist[0], -wrist[1])
            try:
                return keep(k, wrist, w, out, s_, skin, kind, d)
            finally:
                c.restore()
        return mug_hold
    return patch(hold, "mug_hold", wrap)


def beats(sid, t, dur):
    ctx = []
    if sid == "3.2":                                          # v2: the eyes go to Father first, then the head; the grin
        if t < 0.40:                                          # comes late, the chin up; then he freezes for his praise
            ctx.append(don_look("neutral", (0.9, -1.2)))
        elif t < 0.48:
            ctx.append(don_look("neutral", (-1.6, -0.3)))
        else:
            ctx.append(don_look("grin", (-1.7, -0.75)))
        return None, ctx
    if sid == "3.3":
        import rv_props as pr
        p = math.sin(math.pi * seg(t, PANEL_AT, PANEL_AT + 0.35))

        def wrap(keep):
            def screen(k, x, y, r, kind, *a, **kw):
                o = keep(k, x, y, r, kind, *a, **kw)
                if p > 0 and kind == "HUMAN APPROVAL REQUIRED":
                    c = k.c
                    for lw, a_ in ((5.0, 0.18), (2.5, 0.35)):  # a glow on its rim, not a tint over the words
                        c.set_source_rgba(0.55, 1.0, 0.65, a_ * p); c.set_line_width(lw)
                        c.rectangle(x - r * 1.30, y - r * 0.80, r * 2.6, r * 1.6); c.stroke()
                return o
            return screen
        ctx.append(patch(pr, "screen", wrap))
        return None, ctx
    if sid == "3.4a":                                         # v2: the eyes narrow before the word (a solemn decision),
        if 0.28 <= t < 0.50:                                  # the chin up on "-PROVED", the smug grin back after it
            ctx.append(don_look("smug", (-1.8, -0.4)))
        else:
            lift = math.sin(math.pi * seg(t, 0.62, 1.10))
            ctx.append(don_look("grin", (-1.8, -0.4 - 0.5 * lift)))
        return None, ctx
    if sid == "3.4c":                                         # v4 (cold test 2: "whose finger?" 3/3, the red 0/3): back on
        import rv_props as pr                                 # his close (3.4a's frame), still grinning at Father, the panel
        sp = A1.SHOTS["3.4a"]()                               # behind him gone red: the press was his, and he never looked
        sp["state"] = dict(sp["state"], needle="red")
        ctx.append(don_look("grin", (-1.8, -0.5)))
        dx = A3.DON_37[0] - A3.DON_M[0]                      # on 3.7's mark (he has stepped to the machine's front: the
        ctx.append(patch(A3, "DON_M", lambda keep: (A3.DON_37[0], keep[1])))   # cut gate, 76 units on the cut to 3.7a)
        cx, cy, z = sp["cam"]
        sp["cam"] = (cx + dx * C34C_FOLLOW, cy, z)
        sp["hands"] = "don: quiet, quiet; pam: quiet, -"                    # Pam's near hand at the frame's edge

        def wrap(keep):
            def screen(k, x, y, r, kind, *a, **kw):
                o = keep(k, x, y, r, kind, *a, **kw)
                if kind == "HUMAN APPROVAL REQUIRED":
                    c = k.c
                    c.save(); c.set_source_rgba(0.95, 0.10, 0.10, 0.45)
                    c.rectangle(x - r * 1.25, y - r * 0.75, r * 2.5, r * 1.5); c.fill()
                    for lw, a_ in ((6.0, 0.30), (3.0, 0.6)):
                        c.set_source_rgba(1.0, 0.15, 0.12, a_); c.set_line_width(lw)
                        c.rectangle(x - r * 1.30, y - r * 0.80, r * 2.6, r * 1.6); c.stroke()
                    c.restore()
                return o
            return screen
        ctx.append(patch(pr, "screen", wrap))
        return sp, ctx
    if sid == "3.4b" and GROPE[0]:                           # v3 (cold test 0/3 "he approves without looking"): the
        import rv_gemini_hands as gh                          # finger gropes blind: lands on the panel above the button,
        pts = [(0.00, (-15.0, -9.0)), (0.10, (-1.0, -9.0)), (0.20, (-1.0, -9.0)), (0.28, (3.0, -3.0)),
               (0.36, (3.0, -3.0)), (0.46, (0.0, 0.0)), (0.52, (0.0, 0.0)), (0.56, (0.6, 0.0)), (9.0, (0.6, 0.0))]
        for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
            if t <= t1:
                v = ease(seg(t, t0, t1))
                dx, dy = p0[0] + (p1[0] - p0[0]) * v, p0[1] + (p1[1] - p0[1]) * v
                break
        touch = t >= 0.52

        @contextlib.contextmanager
        def grope():
            gh.NUDGE["D3"] = (dx, dy)
            keep = gh._SURF.get("D3")
            if not touch:
                gh._SURF["D3"] = gh._surface("D3hand")
            try:
                yield
            finally:
                gh.NUDGE.pop("D3", None)
                if keep is None:
                    gh._SURF.pop("D3", None)
                else:
                    gh._SURF["D3"] = keep
        ctx.append(grope())
        ctx.append(patch(A3, "panel", lambda keep: (lambda k, text=True, button=True, pressed=False: keep(k, text, button, touch))))
        sp = A1.SHOTS["3.4b"]()
        if t >= 0.62:
            sp["state"] = dict(sp["state"], needle="red")
        return sp, ctx
    if sid == "3.4b":                                         # v2: the finger comes in, stops short, touches, presses
        import rv_gemini_hands as gh
        touch = t >= 0.27
        if t < 0.07:
            dx = -15.0
        elif t < 0.17:
            dx = -15.0 + 14.5 * ease(seg(t, 0.07, 0.17))      # in fast, stops 0.5 short of the button
        elif t < 0.23:
            dx = -0.5
        elif t < 0.27:
            dx = -0.5 + 0.5 * ease(seg(t, 0.23, 0.27))
        else:
            dx = 0.6 * ease(seg(t, 0.27, 0.32))               # the button dips under it

        @contextlib.contextmanager
        def press():
            gh.NUDGE["D3"] = (dx, 0.0)
            keep = gh._SURF.get("D3")
            if not touch:                                     # before the touch: the hand alone (the paint's button and
                gh._SURF["D3"] = gh._surface("D3hand")        # its pressed glow stay off until the contact)
            try:
                yield
            finally:
                gh.NUDGE.pop("D3", None)
                if keep is None:
                    gh._SURF.pop("D3", None)
                else:
                    gh._SURF["D3"] = keep
        ctx.append(press())
        ctx.append(patch(A3, "panel", lambda keep: (lambda k, text=True, button=True, pressed=False: keep(k, text, button, touch))))
        return None, ctx
    if sid == "3.7a":
        ctx.append(mug_at(MUG_PATH, t))
        return None, ctx
    if sid == "3.7b":                                         # the mug still in the air, his hand not there yet; then the hook
        if t < 0.12:
            ctx.append(mug_at(MUG_AIR, t))
            return A3.s37("a"), ctx
        ctx.append(mug_swing(0.35 * math.exp(-8 * (t - 0.12)) * math.sin(2 * math.pi * 3.0 * (t - 0.12))))
        return None, ctx
    if sid == "3.7c":                                         # the swing settles; his eyes drop to it and back, deadpan;
        tt = t + 0.33                                         # the steam lower, off Pam's face
        ctx.append(mug_swing(0.35 * math.exp(-8 * tt) * math.sin(2 * math.pi * 3.0 * tt)))
        e = math.sin(math.pi * seg(t, 0.08, 0.36))
        ctx.append(patch(A3, "_client_catch", lambda keep: (lambda k, pose, look, lean=0.0:
                                                            keep(k, pose, (look[0] + 1.8 * e, look[1] + 0.7 * e), lean))))

        def steam_low(keep):
            def steam_at_him(k):
                c = k.c
                c.save(); c.translate(0, 30)
                try:
                    return keep(k)
                finally:
                    c.restore()
            return steam_at_him
        ctx.append(patch(A3, "steam_at_him", steam_low))
        return None, ctx
    if sid == "3.7i":                                         # v2: the screen direction of the wide: his wrist from the left,
        sp = A3.s37i()                                        # the mug on his right (the cast layer mirrored about the camera)
        d0 = sp["draw"]
        cx = sp["cam"][0]

        def draw(k):
            c = k.c
            c.save(); c.translate(2 * cx, 0); c.scale(-1, 1)
            try:
                return d0(k)
            finally:
                c.restore()
        sp["draw"] = draw
        ctx.append(mug_swing(0.06 * math.exp(-6 * t) * math.sin(2 * math.pi * 2.5 * t)))
        return sp, ctx
    return None, ctx


def main(mode="strip"):
    F.SHOTS[:] = SHOTS
    F.beats = beats
    F.V = V
    F._picks()
    out = "/tmp/rv_act3"
    n, log, marks = F.frames(out)
    print(n, "frames; faults:", log)
    if mode == "strip":
        p = F.strip(out, marks)
        q = p.replace("rv_film4_act1_", "rv_film4_act3_")
        os.replace(p, q)
        print(q)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "strip")
