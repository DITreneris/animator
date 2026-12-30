"""The Double Agent (15a, 15b) on the canon's painted hands (28 Dec; Tomas: "tikrink ranku kanonus" + the uptimez link).

Canon: uptimez docs/rules-hands-and-phones.md "Look before you draw" and the pose libraries (docs/cast-pose-library-v1.md,
the-blueprint/rough_work/pic_hands/<who>_gemini). da_gem_cut.py cuts the hands; here every place where a code hand was
drawn lays the painted one of the SAME job at the same wrist, along the same forearm. One hand per wrist: the paint is
drawn INSTEAD of the code shape, never over it.

  install()    wraps hands_ps.draw, canon_hands.pinch / sheet_hold / clutch, hands_v4.handle_grip_v5b, hand_lib_v4's saucer
  ON[0]        opt-in (the canon build of 15a and 15b); off, everything draws as before
  FORCE        {(shot, who, job, arm or None): cut} the shot's own exception, with the reason beside it
  MISSING      jobs that had no paint and were drawn by the code: must stay empty but for ALLOWED"""
import json
import math
import os

import cairo

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-double-agent", "gem_hands")
ON = [False]
BARE = [True]                                               # (28 Dec, Tomas: "nuimk visas senas rankas, kad daugiau
                                                            # nematyčiau nei vienos") no hand is painted at all: neither the
                                                            # code's nor the glued cuts. Sleeves end empty until the canon's
                                                            # own arms go on, one by one; the things they hold stay in place
SHOT = [None]
MISSING = {}
LAID = []                                                   # (who, cut, wrist on the frame, d) of the frame being drawn
SKIN = {"don": (0.96, 0.78, 0.66), "pam": (0.99, 0.86, 0.66), "father": (0.93, 0.76, 0.65), "client": (0.90, 0.69, 0.55),
        "client2": (0.80, 0.66, 0.54), "sofia": (0.87, 0.67, 0.52), "mom": (0.94, 0.76, 0.64)}
USE = {"don": {"grab": "grip", "fist": "grip", "quiet": "rest", "relax": "rest", "palm": "give", "point": "aim", "point_t": "press", "grip": "grip", "mug": "mug", "saucer": "give", "clutch": "flatL"},
       "pam": {"quiet": "rest", "relax": "rest", "palm": "give", "point": "press", "grab": "grip", "grip": "grip", "mug": "mug", "saucer": "give"},
       "father": {"quiet": "rest", "relax": "rest", "point": "down", "point_t": "down", "mug": "mug", "grip": "grip"},
       "client": {"quiet": "rest", "relax": "rest", "point": "point", "point_t": "down", "palm": "flat", "grab": "grip"},
       "mom": {"quiet": "rest", "relax": "rest", "fist": "hip", "palm": "open"}}
FORCE = {("4.2", "don", "grip", None): "press",             # he draws the crown on the glass with a finger, not a fist
         ("7.3", "pam", "grip", None): "wrist", ("8", "pam", "grip", None): "wrist",   # her hand is the four fingers over the
         ("7.3", "pam", "quiet", None): "give"}             # plan's edge (over_plan), only the wrist behind; reaching: open hand
BACK = {"pam": 0.45}                                        # the paint's cuff this far back along the forearm, in hand widths
GRIP_BACK = {"client": 0.28}                              # (his big fist hid the name on the mug)
STUB = {"pam": 0.55}
INK = (0.15, 0.10, 0.08)
BACK0 = 0.12                                                # (pam_mf ends her sleeve half a hand before the wrist)
LEVEL = ("give", "aim", "press", "grip", "mug", "chest", "point")   # painted on a level forearm, the thumb up
EDGE = {"don": 0.86, "pam": 0.86, "father": 0.62, "client": 0.80}   # the held edge from the cuff (cell 15's bar), hand widths
_B, _S, _O = {}, {}, {}


def who(skin):
    n = min(SKIN, key=lambda q: sum(abs(a - b) for a, b in zip(SKIN[q], skin)))
    return "client" if n == "client2" else n


def bank():
    if not _B:
        _B.update(json.load(open(os.path.join(OUT, "bank.json"))))
    return _B


def _surf(f):
    if f not in _S:
        _S[f] = cairo.ImageSurface.create_from_png(os.path.join(OUT, f + ".png"))
    return _S[f]


NOTE = []                                                   # (who, cut, the wrist on the frame, hand width) of the real passes
ALLOWED = (("mom", "clutch"),)                              # her knitting behind the counter: no hand is seen


def _note(c, w_, cut, x, y, w):
    import da_hand_gate as g
    if g._ON[0] and not g._IN_REDRAW[0] and g._real(c):
        M = c.get_matrix(); NOTE.append((w_, cut, g._f(c, x, y), w * math.hypot(M.xx, M.yx) / g.S[0]))


def check():
    """the painted hands of the frame just drawn. JOIN: a hand further than 0.8 of its width from every sleeve's wrist
    (Pam's stumps of 28 Dec: the old gates did not see the gap). PAINT: a hand still drawn by the code."""
    import da_hand_gate as g
    ends = [a["h"] for a in g.ARMS if not a["robot"]]; out = []
    for w_, cut, p, w in NOTE:
        if w_ == "client":                                   # (his rig draws its own limbs: no arm log to measure from)
            continue
        if ends and -10 < p[0] < 550 and -10 < p[1] < 970 and cut not in ("sheet", "holdL", "holdR"):  # (the fingers over an edge: their wrist is behind it)
            q = min(math.hypot(p[0] - e[0], p[1] - e[1]) for e in ends)
            if q > (1.15 if cut == "mug" else 0.8) * w + 1:
                out.append("JOIN %s's %s at (%d, %d): %.1f from the nearest sleeve (hand %.1f wide)" % (w_, cut, p[0], p[1], q, w))
    out += ["PAINT %s's '%s' drawn by the code" % k[1:] for k in MISSING if k[0] == SHOT[0] and k[1:] not in ALLOWED]
    return out


def _stub(c, x, y, d, w, back, fwd, w_):
    if BARE[0]:
        return
    """a plain wrist along the forearm, from under the sleeve to the hand"""
    c.save(); c.translate(x, y); c.rotate(math.atan2(d[1], d[0])); r = 0.27 * w
    c.new_path(); c.rectangle(-back, -r, back + fwd, 2 * r); c.set_source_rgb(*SKIN[w_]); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(max(0.9, 0.075 * w))
    for q_ in (-r, r):
        c.new_path(); c.move_to(fwd, q_); c.line_to(-back, q_); c.stroke()
    c.restore()


def lay(k, w_, cut, x, y, w, d, arm, part="", back=None, size=1.0, flip=None):
    """the painted hand `cut` of `w_`, its cuff at the wrist (x, y), its forearm along d; w the rig's hand width"""
    if BARE[0]:
        if w_ in ("don", "pam"):                            # (the canon's whole arm is drawn already: its hand over the thing)
            import da_canon_arms as CA
            CA.top(k, x, y, w_)
        return
    if cut == "wrist":                                      # the wrist alone: the fingers come over the thing's edge
        n = math.hypot(*d) or 1.0; c = k.c if hasattr(k, "c") else k; d = (d[0] / n, d[1] / n)
        LAID.append((w_, cut)); return _stub(c, x, y, d, w, STUB.get(w_, 0.25) * w, 0.55 * w, w_)
    q = "%s_%s" % (w_, cut); e = bank()[q]; f = q + part
    n = math.hypot(*d) or 1.0; d = (d[0] / n, d[1] / n); c = k.c if hasattr(k, "c") else k
    if cut == "grip" and back is None:                      # the wall held stands 0.86 w from the wrist: the paint stays there,
        back = GRIP_BACK.get(w_, 0.0)                       # a plain wrist joins it to the sleeve
        if not part:
            _stub(c, x, y, d, w, STUB.get(w_, 0.25) * w, 0.2 * w, w_)
    b = (BACK.get(w_, BACK0) if back is None else back) * w
    x, y = x - d[0] * b, y - d[1] * b
    if flip is None:
        if cut in LEVEL:                                    # the thumb up on a level forearm, whichever way it reaches
            flip = (d[0] < 0) != (e["d"][0] < 0)
        else:                                               # hanging: the thumb toward the body
            flip = arm != e["side"]
            if d[1] < 0 < e["d"][1]:
                flip = not flip
    s = w / e["w"] * size
    c.save(); c.translate(x, y); c.rotate(math.atan2(d[1], d[0]))
    if flip:
        c.scale(1, -1)
    c.scale(s, s); c.rotate(-math.atan2(e["d"][1], e["d"][0]))
    at = e["at" + part]
    c.translate(at[0] - e["p"][0], at[1] - e["p"][1])
    c.set_source_surface(_surf(f), 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    if not part:
        _note(c, w_, cut, x + d[0] * b, y + d[1] * b, w); m = c.get_matrix(); LAID.append((w_, cut, m.transform_point(x, y), m.transform_distance(*d), arm, w * math.hypot(m.xx, m.yx)))


def bend(d, lim):
    """a hand that must stay near level (a mug by its handle, a palm under a saucer): the wrist bends, the hand's axis at
    most lim degrees off level, on the side the forearm comes from"""
    a = math.degrees(math.atan2(d[1], abs(d[0]))); a = max(-lim, min(lim, a)); sx = 1 if d[0] >= 0 else -1
    return (sx * math.cos(math.radians(a)), math.sin(math.radians(a)))


def pick(w_, job, arm):
    for key in ((SHOT[0], w_, job, arm), (SHOT[0], w_, job, None)):
        if key in FORCE:
            return FORCE[key]
    return USE.get(w_, {}).get(job)


def install():
    if _O:
        return
    import canon_hands as ch
    import hand_lib_v4 as hl
    import hands_ps as hp
    import hands_v4 as hv
    _O.update(draw=hp.draw, pinch=ch.pinch, sheet=ch.sheet_hold, edge=ch.sheet_edge, handle=hv.handle_grip_v5b, lib=hl.draw, clutch=ch.clutch)

    def mute(name):
        """a code hand's function goes on running (the gates and the rigs read its logs), its picture thrown away"""
        fn = _O[name]

        def run(k, *a, **kw):
            if not BARE[0]:
                return fn(k, *a, **kw)
            c = k.c if hasattr(k, "c") else k; c.push_group()
            try:
                return fn(k, *a, **kw)
            finally:
                c.pop_group()
        _O["raw_" + name] = fn; _O[name] = run
    for n_ in ("draw", "pinch", "sheet", "handle", "clutch"):
        mute(n_)

    def log_only(k, g, hx, hy, w, skin, d, arm):            # the gates' logs still see the hand; nothing is painted
        k.c.push_group()
        try:
            _O["draw"](k, g, hx, hy, w, skin, d, arm)
        finally:
            k.c.pop_group()

    def draw(k, g, hx, hy, w, skin, d, arm):
        w_ = who(skin); q = pick(w_, g, arm) if ON[0] else None
        if q is None:
            if ON[0]:
                MISSING[(SHOT[0], w_, g)] = MISSING.get((SHOT[0], w_, g), 0) + 1
            return _O["draw"](k, g, hx, hy, w, skin, d, arm)
        log_only(k, g, hx, hy, w, skin, d, arm)
        lay(k, w_, q, hx, hy, w, d, arm)
        if g == "grab":                                     # its fingers come after the mug (thumb_on_body below)
            GRAB[0] = (w_, q, k.c.get_matrix(), hx, hy, w, d, arm); return
        if "at_front" in bank().get(w_ + "_" + q, ()):
            lay(k, w_, q, hx, hy, w, d, arm, "_front")
    hp.draw = draw; _O["paint"] = draw

    def sheet_hold(k, x, y, w, skin, d, arm, part="all"):
        w_ = who(skin)
        if not ON[0] or w_ + "_grip" not in bank():
            return _O["sheet"](k, x, y, w, skin, d, arm, part)
        if part in ("back", "all"):
            lay(k, w_, "grip", x, y, w, d, arm)
        if part in ("front", "all"):
            lay(k, w_, "grip", x, y, w, d, arm, "_front")
    ch.sheet_hold = sheet_hold

    def sheet_edge(x, y, w, d):
        if not ON[0]:
            return _O["edge"](x, y, w, d)
        n = math.hypot(*d) or 1.0; b = EDGE_AT[0] * w
        return (x + d[0] / n * b, y + d[1] / n * b)
    ch.sheet_edge = sheet_edge

    def pinch(k, x, y, w, skin, d, arm, pose="grip", rim=False):
        w_ = who(skin); q = pick(w_, "grip", arm) if ON[0] else None
        if q is None:
            if ON[0]:
                MISSING[(SHOT[0], w_, "pinch")] = MISSING.get((SHOT[0], w_, "pinch"), 0) + 1
            return _O["pinch"](k, x, y, w, skin, d, arm, pose, rim)
        lay(k, w_, q, x, y, w, d, arm)
        if "at_front" in bank().get(w_ + "_" + q, ()):
            lay(k, w_, q, x, y, w, d, arm, "_front")
    ch.pinch = pinch

    def clutch(k, x, y, w, skin, arm):
        w_ = who(skin); q = pick(w_, "clutch", arm) if ON[0] else None
        if ON[0] and w_ == "sofia":                         # two hands on the page's top edge, her red nails over its front
            e = SOFIA; return lay(k, w_, "holdL" if arm < 0 else "holdR", x + arm * e[0] * w, y + e[1] * w, w, (-arm, e[2]), arm, back=0, flip=False, size=e[3])
        if q is None:
            if ON[0]:
                MISSING[(SHOT[0], w_, "clutch")] = MISSING.get((SHOT[0], w_, "clutch"), 0) + 1
            return _O["clutch"](k, x, y, w, skin, arm)
        lay(k, w_, q, x, y, w, (0, 1), arm)
    ch.clutch = clutch

    def handle(c, x, y, w, ang, skin, arm=1, handle=None, part="all", ink=None):
        """a mug by its handle: the painted fist closes ON the handle (its grip point there), so it is one piece, drawn
        after the mug; the forearm comes in where the rig's wrist is"""
        w_ = who(skin); q = pick(w_, "mug", arm) if ON[0] else None
        if q is None:
            if ON[0]:
                MISSING[(SHOT[0], w_, "mug")] = MISSING.get((SHOT[0], w_, "mug"), 0) + 1
            return _O["handle"](c, x, y, w, ang, skin, arm, handle, part, ink)
        if part == "back":
            return
        if handle and part == "all":
            handle(c)
        a = hv.wrist_anchor_v5b(x, y, w, ang, arm); d = (x - a[0], y - a[1]); n = math.hypot(*d) or 1.0; d = (d[0] / n, d[1] / n)
        W_ = w / 0.80; g = MUG_AT[0] * W_                    # (da_canon15.GRIP_W: this function's w is 0.80 of the hand's)
        if FROM[0] is not None:                             # the rig's own arm comes from there: the fist leans that way
            d = bend(FROM[0], 66)
        _stub(c, x - d[0] * g, y - d[1] * g, d, W_ * 0.8, 0.30 * W_, 0.25 * W_, w_)
        lay(c, w_, q, x - d[0] * g, y - d[1] * g, W_, d, arm, back=0)
    hv.handle_grip_v5b = handle

    lr0 = _O["draw_lr"] = hl.draw_lr

    def draw_lr(k, pose, x, y, d, w, skin, arm, **kw):
        FROM[0] = tuple(d) if pose == "CUP_GRIP" else None
        try:
            return lr0(k, pose, x, y, d, w, skin, arm, **kw)
        finally:
            FROM[0] = None
    hl.draw_lr = draw_lr

    def lib(k, pose, x, y, ang, w, skin, side=1, obj=None, back_obj=None):
        w_ = who(skin); q = pick(w_, "saucer", side) if ON[0] and pose == "SAUCER_SUPPORT" else None
        if ON[0] and pose == "CUP_GRIP_TUCK" and pick(w_, "mug", side):   # his cup by its handle: the same fist as every mug
            if back_obj:
                back_obj(k)
            h = hl.to_screen(pose, x, y, ang, w, side, hl.contact(pose, "handle")); d = bend((math.cos(ang), math.sin(ang)), 40)
            G_ = MUG_AT[0] * w; lay(k, w_, pick(w_, "mug", side), h[0] - d[0] * G_, h[1] - d[1] * G_, w, d, side, back=0)
            return obj(k) if obj else None
        if q is None:
            if BARE[0]:                                     # (the things in the hand stay)
                for q_ in (back_obj, obj):
                    if q_:
                        q_(k)
                if w_ == "don":
                    import da_canon_arms as CA
                    CA.top(k, x, y)
                return
            if ON[0]:
                MISSING[(SHOT[0], w_, pose)] = MISSING.get((SHOT[0], w_, pose), 0) + 1
            return _O["lib"](k, pose, x, y, ang, w, skin, side, obj, back_obj)
        if back_obj:
            back_obj(k)
        lay(k, w_, q, x, y, w, (side, PALM_UP.get(w_, 0)), side)
        if obj:
            obj(k)
        if BARE[0] and w_ == "don":                         # (a fist round the gift's handle: over it; a palm stays under)
            import da_canon_arms as CA
            CA.top(k, x, y)
    hl.draw = lib
    import da_cups as cu
    _O.update(tbody=cu.thumb_on_body, thandle=cu.thumb_on_handle)
    import da_s8r as r8
    import hands_v6 as h6
    import of_cast as oc
    import on10_press as op
    import client_ps as cps
    import mom_bc
    for key, M_, name in (("hvdraw", hv, "draw"), ("cpshand", cps, "hand"), ("cpscrease", cps, "_creases"), ("mombc", mom_bc, "_hand"), ("r8clutch", r8, "clutch_v4"), ("occlutch", oc, "clutch"), ("press", op, "press_from_left"), ("wrap", h6, "wrap_palm"),
                          ("ps", oc, "ps_hand"), ("cartoon", oc, "cartoon_hand"), ("ochandle", oc, "handle_grip")):
        if not hasattr(M_, name):
            continue
        _O[key] = getattr(M_, name); mute(key); setattr(M_, name, _O[key]); RESTORE.append((M_, name, _O["raw_" + key]))
    mute("tbody"); mute("thandle")

    def on_body(k, x, y, s, from_side, w, skin):
        if not ON[0] or GRAB[0] is None:
            return _O["tbody"](k, x, y, s, from_side, w, skin)
        w_, q, m, hx, hy, w1, d, arm = GRAB[0]; k.c.save(); k.c.set_matrix(m)
        lay(k, w_, q, hx, hy, w1, d, arm, "_front"); k.c.restore()
    cu.thumb_on_body = on_body

    def on_handle(k, x, y, s, handle, w, skin):             # the painted fist is whole: nothing more on the handle
        if not ON[0] or who(skin) + "_mug" not in bank():
            return _O["thandle"](k, x, y, s, handle, w, skin)
    cu.thumb_on_handle = on_handle


GRAB = [None]
RESTORE = []
FROM = [None]
SOFIA = [0.62, -0.10, -0.05, 1.15]


CORNERS = ((-62, -38), (72, -46))
PLAN_W, PLAN_DY = 13.0, 0.0


def over_plan(k, hands, at, left_only):
    """her four fingers over the plan's top edge, on the hand that holds it from behind (one hand: palm behind, fingers here)"""
    for arm, (hx, hy) in zip((-1, 1), hands):
        if left_only and arm > 0:
            continue
        lay(k, "pam", "sheet", hx, hy + PLAN_DY, PLAN_W, (0.10 * arm, 1), arm, back=0, flip=arm > 0)


def one_mouth():
    """(28 Dec, Tomas: "kodėl Donas turi dvi lūpas?") don_v4's "grin" lays its smile over the talking mouth: while he talks,
    the talking mouth alone"""
    import don_v4, kit
    w0 = getattr(don_v4._face_wrap, "under", don_v4._face_wrap)

    def wrap(orig, chin):
        f0 = w0(orig, chin)

        def face_draw(k, x, y, face, look, glasses=False, seed=0):
            if face == "grin" and kit.MOUTH[0]:
                return orig(k, x, y - 7 * chin, "neutral", look, glasses=glasses, seed=seed)
            return f0(k, x, y, face, look, glasses=glasses, seed=seed)
        return face_draw
    wrap.under = w0; don_v4._face_wrap = wrap


DON_ROOM = 34                                               # (28 Dec) by the throne: Don this far right, so his hand reaches the


def staging():
    import da_s8r as R8
    one_mouth()
    R8.LAYOUTS["v4"].update(DON_X=384 + DON_ROOM, ROLL=(446 + DON_ROOM,) + tuple(R8.LAYOUTS["v4"]["ROLL"][1:])); R8.use("v4")   # armrest with the elbow under his shoulder (D15), not in his belly
    import da15_canon_shots as CS
    import da_s8 as s8
    if BARE[0]:
        import dh_cast as dhc
        import da_anim_s6 as S6_
        S6_.POCKET64[0] = (52, -66)
        dhc.RING_ON[0] = False                              # (a ring on a hand that is not there)
        import client_ob as co, mom_fs
        CA = __import__("sys").modules.get("da_canon_arms")   # (his canon cells stay on when the staging runs again)
        co.CANON_HANDS[0] = ("client", "client") if CA and "kit" in CA._O else (None, None)                    # (his hands off, their oil strokes too)
        mom_fs._body.__globals__["_hand"] = lambda *a, **kw: None      # (Mom's ball hands: her own drawer)
    s8.PAM_CORNERS[1], s8.PAM_CORNERS[2] = CORNERS             # (7.3-9.1: the wrists at the plan's top edge)
    CS.WANT.update(WANT); CS.WANT72[0] = WANT72
    import da_minutes as M
    M.ANCHOR = 0.52                                         # (the painted fist is taller: its fingers on the grey lines, off the words)


def frame(sid):
    import da_canon_arms as CA
    del CA.TOP[:], CA.ELBOWS[:]
    SHOT[0] = sid; del LAID[:], NOTE[:]; MISSING.clear(); ensure()


def ensure():
    """before every frame: a shot that switches the canon's edition puts hands_ps.draw back without the paint"""
    import hands_ps as hp
    GRAB[0] = None
    if _O and hp.draw is not _O["paint"]:
        fn = _O["raw_draw"] = hp.draw

        def run(k, *a, **kw):                               # (muted again: the edition's own hands came back through here)
            if not BARE[0]:
                return fn(k, *a, **kw)
            k.c.push_group()
            try:
                return fn(k, *a, **kw)
            finally:
                k.c.pop_group()
        _O["draw"] = run; hp.draw = _O["paint"]


PALM_UP = {"pam": -0.40, "don": -0.16}                  # the painted palm turned level under a saucer
MUG_AT = [1.15]
EDGE_AT = [0.82]                                            # a sheet's edge in the painted grip: under the fingers' roots
# where the minutes hang (28 Dec): lower, off Don's face (6.2); further out, so her elbow leaves her chest (6.4, 7.2)
WANT = {"6.2": (3.0 - 21, 26.0), "6.4": (-7.0 - 21, 12.0)}   # (- 16: da_anim_s6.ROOM6)
WANT72 = (-52.0, 46.0)
