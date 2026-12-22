"""Approved. (E16): Act VI acted, 0:39.8-0:52.1 (acting sheet act6 v1, 21 Dec, after Act V v3 committed, "proceed").

On the Act I film machine (rv_film4_act1), seg2's moves reused (6.4 push, 6.5 hover, 6.9 rise, 6.10a turn).
6.1   the screen's rim on the chime; the empty folding chair still rocks on its short leg and settles (he just got up).
6.2   K2 v7 (locked file), held; the life drift on its pixels.
6.3a/b the heads turn to Don.
6.4   the push in; Don's eyes from the text down to his own face on the screen.
6.5   D-point hovers (3 units up).
6.6   eyes to the robot in his throne, up to the crown; neutral -> hard; the hand frozen.
6.7 / 6.8  held: the silence (2.0 s).
6.7b  eyes up to Father, DON "...Tomorrow?" (0.30) lip-synced.
6.9   seated 0.40 s, then up and aside (seg2).
6.10a TODAY -> TOMORROW on 0.45; the tag swings and settles.
6.10b F6 held; Don's eyes follow Father out.
"""
import contextlib
import math
import os
import sys

import rv_film4_act1 as F
import rv_board4_act1 as A1
import rv_board4_act6 as M
import rv_film4_life as L
import rv_board4 as B
import robot_ps as rp

V = "v7"
ease, seg, lerp = F.ease, F.seg, F.lerp

SHOTS = [("6.1", 1.00, []), ("6.2", 1.20, []), ("6.3a", 0.70, []), ("6.3b", 0.40, []), ("6.4", 0.90, []),
         ("6.5", 1.00, []), ("6.6", 0.80, []), ("6.7", 0.90, []), ("6.8", 0.60, []),
         ("6.7b", 1.20, [("6.7b_don", 0.30, "don")]), ("6.9", 1.00, []), ("6.10a", 0.90, []), ("6.10b", 1.00, [])]


@contextlib.contextmanager
def patch(mod, name, fn):
    keep = getattr(mod, name)
    setattr(mod, name, fn(keep))
    try:
        yield
    finally:
        setattr(mod, name, keep)


def mix(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def arg_at(idx, value_fn, kw_name="look"):
    """wrap a rig call: its argument at position idx (or keyword kw_name) -> value_fn(old)"""
    def wrap(keep):
        def f(*a, **kw):
            a = list(a)
            if len(a) > idx:
                a[idx] = value_fn(a[idx])
            else:
                kw[kw_name] = value_fn(kw.get(kw_name))
            return keep(*a, **kw)
        return f
    return wrap


def look_from(start, u):
    return lambda end: mix(start, end, u) if end is not None else end


def rim_glow(p):
    import rv_film4_act5 as F5
    return F5.screen_glow(p)


def tag_swing(t, t0):
    import rv_props as pr
    sw = 0.0 if t < t0 else 0.10 * math.exp(-4.0 * (t - t0 + 0.05)) * math.sin(2 * math.pi * 2.2 * (t - t0 + 0.05))

    def wrap(keep):
        def tag(k, x, y, s_=1.0, word="TOMORROW"):
            c = k.c
            c.save(); c.translate(x, y); c.rotate(sw); c.translate(-x, -y)
            try:
                return keep(k, x, y, s_, word)
            finally:
                c.restore()
        return tag
    return patch(pr, "review_tag", wrap)


@contextlib.contextmanager
def drift_file(t, dur):
    """a locked key frame: the life drift on its pixels (rv_film4_seg2's way)"""
    keep = M.still

    def still(sid, *a, **kw):
        im, f, n = keep(sid, *a, **kw)
        return L.drift_image(im.convert("RGB"), t, dur), f, n
    F.A6.still = still
    try:
        yield
    finally:
        F.A6.still = keep


# ---- v2 (21 Dec, the outside review of v1 + "proceed") ----------------------------------------------------------------
FACE = {}                      # the sandbox face for this drawing (opt-in, this film only; kit untouched)
ROW_32 = "point"               # docs/rules-hands-and-phones.md: fingertip raised to a screen above, aimed at its middle


def dawn_face(**p):
    """Don's realisation face, a sandbox face (as Father's 4.2): kit.face_draw wrapped for the name "rv_dawn".
    p: look scale 'ps' (pupil reach), 'brow_up' (his screen-right brow raised, units), 'brow_down' (both toward the nose),
    'lower_lid' (0..1 the lower lids rise: narrowed, the pupils kept), 'mouth' ('open' o, 'press', or 'flat')."""
    import kit

    def wrap(keep):
        def face_draw(k, x, y, face, look, glasses=False, seed=0):
            if face != "rv_dawn":
                return keep(k, x, y, face, look, glasses=glasses, seed=seed)
            c = k.c
            lx, ly = look
            ps = p.get("ps", 4.5)
            ll = p.get("lower_lid", 0.0)
            skin = kit.PEOPLE["DON"]["skin"]
            for sx in (-17, 17):
                kit.ellipse(k, sx, y, 10, 10, (1, 1, 1), seed + sx, shadow=False, lw=2)
                kit.ellipse(k, sx + lx * ps, y + ly * ps, 4.5, 4.5, kit.INK, seed + sx + 1, shadow=False, outline=False)
                if ll > 0:                                   # the lower lid rises (narrowed, still on the thing)
                    top = y + 11 - 9 * ll
                    c.save(); c.new_path(); c.arc(sx, y, 11, 0, 2 * math.pi); c.clip()
                    c.set_source_rgb(*skin); c.rectangle(sx - 12, top, 24, 30); c.fill(); c.restore()
                    c.set_source_rgb(*kit.INK); c.set_line_width(3.0)
                    c.move_to(sx - 10, top + 1); c.curve_to(sx - 4, top - 1.5, sx + 4, top - 1.5, sx + 10, top + 1); c.stroke()
            c.set_source_rgb(*kit.INK); c.set_line_width(4)
            bu, bd = p.get("brow_up", 0.0), p.get("brow_down", 0.0)
            c.move_to(-26, y - 17 + 0 * bd); c.line_to(-9, y - 17 + 5 * bd); c.stroke()                 # his left brow
            c.move_to(9, y - 17 + 5 * bd - bu); c.line_to(26, y - 17 - bu - 0 * bd); c.stroke()     # his right brow
            my = y + 28
            if kit.MOUTH[0]:
                o = kit.MOUTH[0] * p.get("talk", 1.0)          # v5: a smaller mouth while he talks (6.7b: not a shout)
                kit.ellipse(k, 0, my + 1, 8 + 4 * o, 3 + 8 * o, (0.35, 0.08, 0.08), seed + 5, shadow=False, lw=2)
                return
            m = p.get("mouth", "flat")
            if m == "open":
                o = p.get("o", 0.3)
                kit.ellipse(k, 0, my, 6 + 3 * o, 2 + 7 * o, (0.35, 0.08, 0.08), seed + 5, shadow=False, lw=2)
            elif m == "side":                                 # v4 (cold test: the hold read as anger 3/3): pulled to
                c.set_line_width(4); c.move_to(-9, my + 1); c.curve_to(-2, my + 2, 5, my, 11, my - 4); c.stroke()   # one side
            elif m == "press":
                c.set_line_width(5); c.move_to(-8, my); c.line_to(8, my); c.stroke()
            else:
                c.move_to(-11, my); c.line_to(11, my); c.stroke()
        return face_draw
    return patch(kit, "face_draw", wrap)


def don_face_look(look_fn, face="rv_dawn"):
    """M.don called with the sandbox face and this look"""
    def wrap(keep):
        def don(k, xy=M.DON_6, pose="stand", face_=None, look=(1, -0.5), hands=None):
            return keep(k, xy, pose, face, look_fn(look), hands)
        return don
    return patch(M, "don", wrap)


AIM = (30.0, (728, 720), (640, 460, 830, 745), (-50, 45))   # D-point: turned along the forearm, a finger short (t65 tries)
AIM_FROM = (0.0, (0, 0))                                     # the cut's rise: the finger up, as painted


CAM_63A_DY = [16.0]                # v11 (outside review B, 21 Dec): the UPTIMEZ INC. logo cut by 6.3a's top edge
POINT_V2 = [True]                 # 21 Dec (Tomas A): D-point2's paint already aims the finger at the screen; no turn


@contextlib.contextmanager
def wrist(u):
    import rv_gemini_hands as gh
    if POINT_V2[0]:
        gh.CUT_FILE["D-point"] = "D-point2_cut.png"
        gh._SURF.pop("D-point", None) if gh._SURF.get("D-point") is not None and not getattr(gh, "_V2", False) else None
        gh._V2 = True
        yield
        return
    deg = AIM_FROM[0] + (AIM[0] - AIM_FROM[0]) * u
    sl = (AIM_FROM[1][0] + (AIM[3][0] - AIM_FROM[1][0]) * u, AIM_FROM[1][1] + (AIM[3][1] - AIM_FROM[1][1]) * u)
    gh.WRIST_TURN["D-point"] = (deg, AIM[1], AIM[2], sl)
    try:
        yield
    finally:
        gh.WRIST_TURN.pop("D-point", None)


@contextlib.contextmanager
def faded(mod, name, alpha):
    """a set piece drawn at less contrast (painted over the room at alpha)"""
    keep = getattr(mod, name)

    def f(k, *a, **kw):
        c = k.c
        c.push_group()
        try:
            return keep(k, *a, **kw)
        finally:
            c.pop_group_to_source(); c.paint_with_alpha(alpha)
    setattr(mod, name, f)
    try:
        yield
    finally:
        setattr(mod, name, keep)


def edge_band(im):
    """v2 check (6.10b v1: the drift's pull showed the set's lower edge, a grey band the gates missed): the bottom
    rows much lighter or darker than the floor just above them"""
    import numpy as np
    a = np.asarray(im.convert("L"), dtype=np.float32)
    h = a.shape[0]
    low = a[h - 8:].mean()
    above = a[h - 60:h - 30].mean()
    top, under = a[:8].mean(), a[30:60].mean()
    floor = a[int(h * 0.66):int(h * 0.70)].mean()           # v2 (rough cut v2 6.9): a band thicker than 60 px was
    out = []                                                 # missed (both rows inside it): the floor at 2/3 too
    if low - above > 40 or (low > 120 and low - floor > 50):     # a LIGHT band (the set's grey edge); dark counters pass
        out.append("EDGE band at the bottom (%.0f vs %.0f, floor %.0f)" % (low, above, floor))
    if abs(top - under) > 60:
        out.append("EDGE band at the top (%.0f vs %.0f)" % (top, under))
    return out


def _with_edge(render):
    def r(sid, t, dur, lines, t_film):
        im, faults = render(sid, t, dur, lines, t_film)
        return im, list(faults) + edge_band(im)
    return r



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

def beats(sid, t, dur):
    import rv_props as pr
    import rv_props2 as p2
    ctx = []
    if sid == "6.1":
        ctx.append(rim_glow(math.sin(math.pi * seg(t, 0.15, 0.45))))
        import rv_board4 as B_                                # v3 (camera audit): WX shows Pam at her desk
        sp61 = A1.SHOTS["6.1"](); sp61["hands"] = "don: -, -"   # C61: Don and the robot only
        rk = math.radians(1.8) * math.exp(-5.0 * t) * math.cos(2 * math.pi * 2.0 * t) * (1 if t < 0.6 else 0)

        def chair_w(keep):                                    # the empty chair settles on its short leg (he just got up)
            def chair(k, x, feet, s_=1.0, state="neutral"):
                c = k.c
                px, py = x + p2.FOOT_L[0] * s_, feet
                c.save(); c.translate(px, py); c.rotate(rk); c.translate(-px, -py)
                try:
                    return keep(k, x, feet, s_, state)
                finally:
                    c.restore()
            return chair
        ctx.append(patch(p2, "chair", chair_w))
        return sp61, ctx
    if sid == "6.2":
        ctx.append(drift_file(t, dur))
        return None, ctx
    if sid in ("6.3a", "6.3b"):                               # eyes first, the head with them
        u = ease(seg(t, 0.0, 0.28))
        if sid == "6.3a":                                     # v2: from the screen (up) to Don, a bigger turn; Sofía more air
            ctx.append(patch(M, "father_stand", arg_at(1, look_from((-0.2, -1.0), u))))
            ctx.append(patch(M, "robot_throne", arg_at(2, look_from((0.2, -1.0), u))))
            ctx.append(patch(pr, "sofia_ceo", arg_at(99, look_from((0.4, -1.0), u))))
            import rv_board4_act2 as A2
            sx, sf = A2.SOF_25
            ctx.append(patch(A2, "SOF_25", lambda keep: (sx - SOF_AIR, sf)))
            sp = A1.SHOTS["6.3a"]()                           # 6 units left, 6 % wider: room for her (at 14 / as drawn: CAST
            x, y, z = sp["cam"]                               # cut at the left edge)
            sp["cam"] = (x - 6, y + CAM_63A_DY[0], z * 0.94)
            return sp, ctx
        sp = A1.SHOTS["6.3b"]()
        sp["pam_look"] = mix((0.2, 0.6), sp["pam_look"], u)
        import rv_board4_act3 as A3
        ctx.append(patch(A3, "_client_catch", arg_at(2, look_from((0.2, 0.3), u))))
        return sp, ctx
    if sid == "6.4":                                          # seg2's push; his eyes from the text down to his own face
        sp = A1.SHOTS["6.4"]()
        import rv_cams                                        # 21 Dec (camera audit): the push ends where 6.5 opens (D6);
        c1 = rv_cams.SETUPS["D6"]                             # v2 ended at 3.2 and 6.5 opened at 2.6 (a pull on the cut)
        c0 = (c1[0], c1[1] + 12, 2.0)
        sp["cam"] = lerp(c0, c1, ease(seg(t, 0.15, 1.0)))
        u = ease(seg(t, 0.25, 0.60))                          # v2: he reads; then "wait, that's me" (review timings)
        bu = 7.0 * ease(seg(t, 0.55, 0.75))
        o = 0.35 * ease(seg(t, 0.60, 0.80))
        ctx.append(dawn_face(brow_up=bu, mouth="open" if o > 0.02 else "flat", o=o))
        ctx.append(don_face_look(lambda end: mix((1.0, -1.1), (1.0, -0.3), u)))
        return sp, ctx
    if sid == "6.5":                                          # v2: the rise (the cut), then the finger turns along the
        import rv_gemini_hands as gh                          # forearm to the screen's middle and stops a finger short
        gh.NUDGE["D-point"] = (0.0, -3.0 * ease(seg(t, 0.2, 1.0)))   # (D-point3: no slide; its arm is the rig's)
        ctx.append(wrist(ease(seg(t, 0.10, 0.60))))
        ctx.append(dawn_face(brow_up=3.0))
        ctx.append(don_face_look(lambda end: (1.0, -0.4)))

        @contextlib.contextmanager
        def undo():
            try:
                yield
            finally:
                gh.NUDGE.pop("D-point", None)
        ctx.append(undo())
        return None, ctx
    if sid == "6.6":                                          # eyes to the robot, up to the crown; then he computes
        ctx.append(wrist(1.0))                                # v2 (the review's beats): the hand frozen, aimed
        if t < 0.12:
            lk = (1.0, -0.4)                                  # still on his portrait
        elif t < 0.25:
            lk = mix((1.0, -0.4), (1.0, 0.5), ease(seg(t, 0.12, 0.25)))      # down to the robot's body in his throne
        elif t < 0.40:
            lk = mix((1.0, 0.5), (0.5, -1.2), ease(seg(t, 0.25, 0.33)))      # up to the crown
        elif t < 0.55:
            lk = mix((0.5, -1.2), (1.0, 0.5), ease(seg(t, 0.40, 0.47)))      # v4: back to the robot (CEO if I approve)
        else:
            lk = mix((1.0, 0.5), (0.5, -1.2), ease(seg(t, 0.55, 0.62)))      # and the crown again: he computes
        ctx.append(dawn_face(ps=5.0, brow_up=3.0 + 4.0 * ease(seg(t, 0.40, 0.60)),   # v4: one brow climbs (calculating),
                             lower_lid=0.35 * ease(seg(t, 0.55, 0.70)),              # no brows to the nose (read angry 3/3)
                             mouth="side" if t >= 0.60 else "flat"))
        ctx.append(don_face_look(lambda end: lk))
        return None, ctx
    if sid == "6.7":                                          # 21 Dec (camera audit): on DON_6, his mark in 6.4-6.6 (v2
        ctx.append(patch(M, "don", arg_at(1, lambda xy: M.DON_6)))   # stepped to DON_6R on the cut)
        ctx.append(dawn_face(ps=5.0, brow_up=7.0, lower_lid=0.35, mouth="side"))   # v4: not "hard" (read as anger 3/3):
        ctx.append(don_face_look(lambda end: (0.5, -1.2) if t < 0.55 else mix((0.5, -1.2), (0.2, 0.2),   # 6.6's sly
                                                                                 ease(seg(t, 0.55, 0.75)))))   # face; eyes off the crown
        return None, ctx
    if sid == "6.8":                                          # v2: the plant less loud; her eyes on Don (documenting him)
        import bp_set as bp
        ctx.append(faded(bp, "_ficus", 0.80))
        ctx.append(patch(pr, "sofia_ceo", arg_at(99, lambda end: (1.4, -0.1))))
        ctx.append(sofia_rig_patch())                         # v4 (21 Dec): her Gemini hands in her rig's coordinates
        return with_sofia_hands(A1.SHOTS["6.8"](), "S68"), ctx
    if sid == "6.7b":                                         # eyes up to Father, then the line
        sp67b = A1.SHOTS["6.7b"]()
        u = ease(seg(t, 0.0, 0.25))
        ctx.append(dawn_face(ps=5.0, brow_up=8.0, lower_lid=0.15, mouth="side", talk=0.45))
        ctx.append(patch(L, "DON_MOUTH_SCALE", lambda keep: [0.62]))   # v5 (cold test 2: "hard" read as
        ctx.append(don_face_look(lambda end: mix((0.6, -0.2), (1.4, -0.7), u)))    # shouting 3/3): 6.6's sly face, asking
        return sp67b, ctx
    if sid == "6.9":                                          # seg2: seated, dead still; then up and aside
        if t < 0.40:
            sp = A1.SHOTS["6.9"]()

            def draw(k):
                h = {"robot": M.robot_throne(k, "APPROVER: CEO", arms=M.RL.ROBOT_ARMS_6)}
                h["father"] = M.father_stand(k, (-1, 0.1))
                h["don"] = M.don(k, M.DON_6R, M.RL.HIPS2, "neutral", (1, -0.2), ("fist", "fist"))["head"]
                return h
            sp["draw"] = draw
            return sp, ctx
        sp = A1.SHOTS["6.9"]()                               # v4 (21 Dec, cold test 3/3 "seated, then on the floor"): it
        sx0, sf0 = M.RL.TX + A1.OLD2NEW[0], M.RL.SEAT_Y + 4 + A1.DY_SEAT   # rises in the seat, hops down and over to its
        ax, af = M.ROBOT_ASIDE                                # mark, stiffly; the CEO screen stays on until it lands
        up = ease(seg(t, 0.40, 0.55))
        u = ease(seg(t, 0.55, 0.88))
        x = sx0 + (ax - sx0) * u
        f = sf0 - 8 * up * (1 - u) + (af - sf0) * u - 22 * math.sin(math.pi * u)
        w = max(0.0, t - 0.88)
        tilt = -0.10 * up * (1 - u) + 0.06 * math.exp(-8 * w) * math.sin(2 * math.pi * 3 * w) * (t >= 0.88)

        def draw(k):
            import rv_keys as rk
            import rv_props as pr
            if t >= 0.88:
                B.contact(k, x, f, 26)
            with M.RL.no_badge():
                a6 = M.RL.ROBOT_ARMS_6 or ((-8, 0), (8, 0))
                ua = 0.0 if t < 0.55 else 1.0                 # seated arms while it rises in the seat; hanging as it hops (a blend read POLE)
                arms = tuple(tuple(a6[i][j] + (((-8, 0), (8, 0))[i][j] - a6[i][j]) * ua for j in (0, 1)) for i in (0, 1))
                o = rp.robot(k, x, f, 0.48, arms=arms, tilt=tilt, look=(1, 0) if t >= 0.88 else (1, -0.2))
            if t < 0.88:
                sx_, sy_ = o["screen"][:2]
                M.RL.drawn(lambda: pr.screen(k, sx_, sy_, 50 * 0.48 * 1.16, "APPROVER: CEO", face_fn=rk._don_head))
            h = {"robot": o["head"]}
            h["father"] = M.father_stand(k, (-1, 0.1))
            h["don"] = M.don(k, M.DON_6R, M.RL.HIPS2, "neutral", (1, -0.2), ("fist", "fist"))["head"]
            return h
        sp["draw"] = draw
        return sp, ctx
    if sid == "6.10a":                                        # TODAY under his pinch, turned on 0.45, then the swing
        if t < 0.45:
            sp = A1.SHOTS["1.7b"]()
            sp["state"] = dict(sp["state"], needle="red")
            return sp, ctx
        ctx.append(tag_swing(t, 0.50))
        return None, ctx
    if sid == "6.10b":                                        # Don's eyes follow Father out to screen right
        u = ease(seg(t, 0.10, 0.80))
        ctx.append(patch(M, "don", arg_at(4, lambda end: mix(end, (1.5, 0.15), u))))
        sp = A1.SHOTS["6.10b"]()                              # v4 (21 Dec, cold test 3/3 "gone with no exit"): the robot
        d0 = sp["draw"]                                       # stays on its mark from 6.9, eyes after Father

        ax, af = M.ROBOT_ASIDE                                # v4 (Tomas A): once Father is gone it rolls out to screen
        ur = seg(t, 0.15, 1.0)                                # v5 (cold test 2: behind Don it "vanished"): from 0.15, in front                                # left, past the throne's foot and behind Don (his plane is
        xr = ax + (EXIT_X - ax) * ur * ur                     # nearer): 7.1a has no robot, so it leaves, not vanishes
        tilt = -0.08 * math.sin(math.pi * min(1.0, ur * 1.6))
        if EXIT_LEAN[0]:                                      # v11 (outside review A): a small lean back as it starts, then
            tilt = (0.05 * math.sin(math.pi * seg(t, 0.15, 0.27))         # it leans into the roll as it speeds up
                    - EXIT_LEAN[0] * ease(seg(t, 0.24, 0.55)))            # and holds the lean out of the frame

        fr = af + 34 * ease(seg(t, 0.15, 0.45))              # a step nearer the camera than Don's feet (528): in front

        def draw(k):
            h = d0(k)
            B.contact(k, xr, fr, 26)
            with M.RL.no_badge():
                o = rp.robot(k, xr, fr, 0.48, arms=((-14, 78), (14, -78)) if t >= 0.15 else None, tilt=tilt,
                             look=mix((1, 0), (1.5, 0.1), u) if t < 0.15 else (-1, 0))
            h["robot"] = o["head"]
            return h
        sp["draw"] = draw
        return sp, ctx
    return None, ctx


import rv_props as _pr
_pr.CEO_FACE[0] = 1.35
POINT3 = [True]                   # v11 (21 Dec, Tomas "darom"): 6.5/6.6 on the raised-point row's arm (84/75) with
if POINT3[0]:                     # Gemini's D-point3 hand; False = v10 (D-point2)
    import rv_board4_act6 as _B6
    import rv_gemini_hands as _gh6
    _B6.TIP_POSE[0] = (-8, 0, 84, 75)
    _gh6.POSES_ON.add("D-point3")            # v6 (outside review 2): Don's face on APPROVER: CEO +35 %
SOF_AIR = 12
EXIT_LEAN = [0.15]                # v11 (21 Dec): 6.10b's lean into the exit (radians); 0 = v10's hump
EXIT_X = 240.0                    # 6.10b: past WX's left edge (480 - 540/2/1.3 = 272) by the robot's width


REMAP = {"6.4": 1.20 / 0.90}      # v6 (outside review 2, polish: the realisation -0.8 s): its moves played faster


def beats_w6(sid, t, dur):
    """v3 (camera audit): on W6 the run's pull shows Pam's near hand at her desk: listed for the hand gate"""
    q = REMAP.get(sid, 1.0)
    sp, ctx = beats(sid, t * q, dur * q)
    if sid == "6.9":
        sp = dict(sp) if sp is not None else A1.SHOTS[sid]()
        if "pam" not in sp.get("hands", ""):
            sp["hands"] = sp.get("hands", "") + "; pam: quiet, -"
    return sp, ctx


def main(mode="strip"):
    F.render = _with_edge(F.render)
    F.SHOTS[:] = SHOTS
    F.beats = beats_w6
    F.V = V
    F._picks()
    out = "/tmp/rv_act6_%s" % V
    n, log, marks = F.frames(out)
    print(n, "frames; faults:", log)
    if mode == "strip":
        p = F.strip(out, marks)
        q = p.replace("rv_film4_act1_", "rv_film4_act6_")
        os.replace(p, q)
        print(q)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "strip")
