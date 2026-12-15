"""Approved. (E16) board v4: the canon's holds shared by the acts (14 Dec, Tomas "darom ir father, ir client").

  client_hand_size()   canon "one size per person" (ob_hands.TARGET, Tomas 7 Dec): every hand the Client's rig draws at
                       ob_hands.rig_w("client") (as wide as his cuff and watch).
  mug_by_handle(...)   canon rules-hands 166, "a mug is held by its handle (handle_grip)": the handle upright, the canon's
                       handle_grip (hands_v4.handle_grip_v5b; canon_hands.setup routes a film-size grip to v6) in two parts
                       round it, the mug drawn between (da_canon15's CUP_GRIP method); the forearm comes in level to the
                       wrist anchor. Logs the grip (AIR) and the vessel (VESSEL) to the gate.
"""
import contextlib
import math

import da_hand_gate as _g
_g.VESSEL_HANDLE[0] = True          # board v4: the canon handle_grip at a mug's handle holds it (selftest below)

GRIP_W = [0.80]                     # handle_grip's w for the person's hand w (da_canon15.GRIP_W)
MUG_HOLD = ["traced"]               # "handle" (canon 166), "fist", "rim" (canon clutch on the rim), "hook" (a finger
                                    # through the handle): Tomas picks (14 Dec)
HC = 22.5                           # da_cups.HC: the handle's grip point from the mug's base middle (x s)


@contextlib.contextmanager
def client_hand_size():
    import client_ps as cp
    import ob_hands as oh
    orig = cp.hand

    def hand(k_, hx, hy, w, skin, seed, d, side):
        return orig(k_, hx, hy, oh.rig_w("client"), skin, seed, d, side)
    cp.hand = hand
    try:
        yield
    finally:
        cp.hand = orig


def mug_by_handle(k, wrist, w, out, s, skin, kind="mustard", name="the mug"):
    """wrist: where the forearm ends (current user units); out: +1 the hand points screen-right of the wrist, -1 left;
    w: the person's hand w here; s: the mug's scale. Returns the grip point."""
    import hands_v4 as hv
    import da_cups as cups
    import da_hand_gate as g
    cups.install()
    hw = GRIP_W[0] * w
    ga = math.pi / 2                                    # the handle upright
    arm = 1 if out > 0 else -1                          # v5b: arm >= 0 puts the wrist anchor to the grip's left
    P = (wrist[0] + out * 0.98 * hw, wrist[1])          # wrist_anchor_v5b(P) == wrist
    hv.handle_grip_v5b(k.c, P[0], P[1], hw, ga, skin, arm=arm, part="back")
    bx, by = P[0] + out * HC * s, P[1] + 15 * s         # the mug beyond the hand, its handle toward it
    cups.mug(k, bx, by, s, handle=-out, kind=kind, state="held")
    # (da_cups.mug registers the vessel itself, its handle at P)
    hv.handle_grip_v5b(k.c, P[0], P[1], hw, ga, skin, arm=arm, part="front")
    c = k.c
    g.HANDS.append(dict(g="handle_grip", at=g._f(c, *wrist), d=(out, 0.0), d_user=(out, 0.0), arm=arm,
                        w=w * c.get_matrix()[0] / g.S[0], contacts={"handle": g._f(c, *P)}))   # VESSEL_HANDLE reads it
    return P


def selftest():
    """VESSEL_HANDLE on a plant: the grip at the handle passes; the same grip 40 px off fails; flag off fails."""
    import cairo
    import kit
    import da_hand_gate as g
    import rv_board4_act1                                 # the board's own setup order (canon_enforce, da_arms first)
    res = []
    for off, flag in ((0, True), (40, True), (0, False)):
        g.HANDS.clear(); g.VESSELS.clear(); g.PROPS.clear()
        s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
        k = kit.Ctx(cairo.Context(s_), 0)
        g.S[0] = 1.0
        P = mug_by_handle(k, (300.0, 400.0), 20.0, 1, 1.0, (0.9, 0.75, 0.6))
        if off:
            g.HANDS[-1]["contacts"]["handle"] = (g.HANDS[-1]["contacts"]["handle"][0] + off, g.HANDS[-1]["contacts"]["handle"][1])
        g.VESSEL_HANDLE[0] = flag
        f = [x for x in g.check() if x.startswith("VESSEL")] if hasattr(g, "check") else None
        res.append((off, flag, f))
    g.VESSEL_HANDLE[0] = True
    return res


if __name__ == "__main__":
    for r in selftest():
        print(r)


def mug_hold(k, wrist, w, out, s, skin, kind="mustard", d=None):
    """the Client's mug hold as MUG_HOLD says: "handle" -> mug_by_handle; "fist" -> the mug first, the canon fist
    round its body (hands_ps), the forearm along d (default level, toward `out`)."""
    if MUG_HOLD[0] == "handle":
        return mug_by_handle(k, wrist, w, out, s, skin, kind)
    if MUG_HOLD[0] == "rim":
        return mug_by_rim(k, wrist, w, out, s, skin, kind, d)
    if MUG_HOLD[0] == "hook":
        return mug_on_finger(k, wrist, w, out, s, skin, kind, d)
    if MUG_HOLD[0] == "traced":                         # the trace's wrist sits 16.5 trace units up the forearm
        sc = w / TRACE_W                                # from where our forearm ends (3.7i: 744.5 vs 728)
        dd = d or (out, 0.0)
        n = math.hypot(*dd) or 1.0
        tw = (wrist[0] - dd[0] / n * 16.5 * sc, wrist[1] - dd[1] / n * 16.5 * sc + 1.2 * sc)
        return mug_on_finger_traced(k, tw, w, out, skin, kind, d)
    import hands_ps as hp
    import da_cups as cups
    cups.install()
    d = d or (out, 0.0)
    n = math.hypot(*d) or 1.0
    ux, uy = d[0] / n, d[1] / n
    fx, fy = wrist[0] + ux * 0.45 * w, wrist[1] + uy * 0.45 * w
    cups.mug(k, fx, fy + 15 * s, s, handle=out, kind=kind, state="held")
    hp.draw(k, "fist", wrist[0], wrist[1], w, skin, d, 1 if out > 0 else -1)
    return (fx, fy)


def mug_by_rim(k, wrist, w, out, s, skin, kind="mustard", d=None):
    """the canon clutch from above (rules-hands: clutch, "the back of the hand on the edge's top, four fingers down over
    its front"): the mug first, its rim's top under the hand, the fingers over its front."""
    import canon_hands as ch
    import da_cups as cups
    import da_hand_gate as g
    cups.install()
    d = d or (out, 0.0)
    n = math.hypot(*d) or 1.0
    P = (wrist[0] + d[0] / n * 0.30 * w, wrist[1] + d[1] / n * 0.30 * w)   # rv_hands.clutch's lift
    bx, by = P[0], P[1] + 26 * s
    cups.mug(k, bx, by, s, handle=out, kind=kind, state="held")
    ch.clutch(k, P[0], P[1], w, skin, 1 if out > 0 else -1)
    c = k.c
    g.HANDS.append(dict(g="clutch", at=g._f(c, *wrist), d=d, d_user=d, arm=1 if out > 0 else -1,
                        w=w * c.get_matrix()[0] / g.S[0], contacts={"rim": g._f(c, *P)}))
    return P


def mug_on_finger(k, wrist, w, out, s, skin, kind="mustard", d=None):
    """one finger through the handle (canon point, the fingertip in the ring), the mug hanging from it, not a drop
    spilled. A pending row (Tomas to approve)."""
    import hands_ps as hp
    import da_cups as cups
    import da_hand_gate as g
    cups.install()
    d = d or (out, 0.0)
    n = math.hypot(*d) or 1.0
    u = (d[0] / n, d[1] / n)
    ring = (wrist[0] + u[0] * 1.05 * w, wrist[1] + u[1] * 1.05 * w)
    c = k.c
    c.save(); c.translate(*ring); c.rotate(out * 0.12)         # nearly upright on the finger (0.9 tipped the coffee: the
                                                               # script says not a drop spilled; the cartoon keeps it level)
    cups.mug(k, out * HC * s, 15 * s, s, handle=-out, kind=kind, state="held")
    c.restore()
    hp.draw(k, "point", wrist[0], wrist[1], w, skin, u, 1 if out > 0 else -1)
    g.HANDS[-1].setdefault("contacts", {})["handle"] = g._f(c, *ring)
    return ring


# ---- the traced hook (14 Dec, Tomas: "duok darbinį failą ir promptą, Gemini sugeneruos", as The Best Candidate's pen
# hand): Gemini painted the hand on our 3.7i frame; /tmp/gemtool/trace.py traced it into three flat layers (skin, the
# handle's yellow where it crosses the fingers, the ink), in 3.7i's user units from the trace's wrist (rv_hook_trace.json)
import json as _json
import os as _os
_TRACE = [None]
TRACE_W = 16.8                       # the Client's hand w in 3.7i, the trace's own scale
CUTOUT = [True]                      # v5: Gemini's pixels cut out (the vector trace's ink broke at its holes)


def _trace():
    if _TRACE[0] is None:
        _TRACE[0] = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "rv_hook_trace.json")))
    return _TRACE[0]


def mug_on_finger_traced(k, wrist, w, out, skin, kind="mustard", d=None):
    """the mug hanging on the traced hand: wrist = the trace's wrist point (at the watch's edge); out -1 the hand points
    left (as traced), +1 mirrored; w the person's hand w (scales the trace)."""
    import da_cups as cups
    import da_set as ds
    import da_hand_gate as g
    import kit
    cups.install()
    T = _trace()
    sc = w / TRACE_W
    d = d or (out, 0.0)
    rot = 0.0                                           # polish (14 Dec, Tomas: "a double handle"): the hand stays
    c = k.c                                             # level as Gemini drew it, so its handle and the mug's coincide
    ring_rel = (710.4 - T["wrist_user_37i"][0], 384.0 - T["wrist_user_37i"][1])   # 3.7i's ring from the trace's wrist
    c.save(); c.translate(*wrist); c.rotate(rot); c.scale(-out * sc, sc)
    ring = (ring_rel[0], ring_rel[1])
    c.save(); c.translate(*ring); c.rotate(-rot * (-out) - 0.12)   # the mug hangs upright whatever the hand's turn
    cups.mug(k, -1 * HC * 1.0, 15 * 1.0, 1.0, handle=1, kind=kind, state="held")
    c.restore()
    ring_dev = g._f(c, *ring)
    if CUTOUT[0]:                                       # v5: Gemini's own pixels, the background removed
        import cairo
        J = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "rv_hook_cut.json")))
        img = cairo.ImageSurface.create_from_png(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "rv_hook_cut.png"))
        c.save(); c.translate(*J["tl"]); c.scale(J["px_user"], J["px_user"])
        c.set_source_surface(img, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
        c.restore()
    else:
        for layer, col in (("skin", skin), ("yellow", ds.MUG), ("ink", kit.INK)):
            c.new_path()
            for poly in T[layer]:
                c.move_to(*poly[0])
                for p in poly[1:]:
                    c.line_to(*p)
                c.close_path()
            c.set_fill_rule(0 if layer == "skin" else 1)
            c.set_source_rgb(*col); c.fill(); c.set_fill_rule(0)
    c.restore()
    wd = g._f(c, *wrist)                                # logged at the hand's middle (its wrist, at the watch, can
    at = ((wd[0] + ring_dev[0]) / 2, (wd[1] + ring_dev[1]) / 2)   # lie past the frame's edge in an insert: 4.2)
    g.HANDS.append(dict(g="point", at=at, d=d, d_user=d, arm=1 if out > 0 else -1,
                        w=w * c.get_matrix()[0] / g.S[0], contacts={"handle": ring_dev}))
    return ring_dev


# ---- 14 Dec (Tomas: "padarom klientui jo ranką"): his other hand, Gemini's, as a cut-out --------------------------
LEFT_SX = [1.0]
CLIENT_LEFT = ["gemini"]   # opt-in for the Client with the mug: his hanging hand painted by Gemini beside his hook hand
                           # (the canon quiet at his size read as a second, cruder hand); None: the canon quiet


def left_hand_cut(k, hx, hy, w, d):
    """Gemini's hanging hand (rv_lefthand_cut.png) at the rig's hand anchor, upright as Gemini drew it (4.2b a)."""
    import cairo
    import da_hand_gate as g
    here = _os.path.dirname(_os.path.abspath(__file__))
    J = _json.load(open(_os.path.join(here, "rv_lefthand_cut.json")))
    img = cairo.ImageSurface.create_from_png(_os.path.join(here, "rv_lefthand_cut.png"))
    c = k.c
    c.save(); c.translate(hx, hy); c.rotate(-J["rot_cal"])
    c.translate(*J["tl_rig"]); c.scale(J["px_rig"], J["px_rig"])
    sx = LEFT_SX[0]                       # Gemini's forearm is ~3 px narrower than the rig's: widened about its right edge
    c.translate(img.get_width(), 0); c.scale(sx, 1); c.translate(-img.get_width(), 0)
    c.set_source_surface(img, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
    c.restore()
    at = g._f(c, hx, hy)
    g.HANDS.append(dict(g="quiet", at=at, d=d, d_user=d, arm=-1, w=w * c.get_matrix()[0] / g.S[0], contacts={}))
