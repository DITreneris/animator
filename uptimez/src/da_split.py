"""The Double Agent split into 15a and 15b (split plan v1, Tomas /grill-me 8 Dec): the new shots, opt-in, nothing
here changes the scene files of rough cut v21.

5.2e  (15a's loop) Don's heel steps back onto the roll's sticky tail; cut to 1.1, where his foot lands on it.
      Tomas: "kulna mes turejom" -> episode 14's foot insert: ps_ending_v2.don_foot_55b (Don's shoe side on, the shin in
      from the frame's edge, lesson 38) on ps_ending_v2.ins_55b's floor, with da_layouts' roll and tape strip.

  python3 da_split.py stills  -> ../the-double-agent/da_split_stills_v1.png
"""
import math
import os
import sys

import cairo

import kit
from kit import Ctx, INK
import da_layouts as dl
import ps_ending_v2 as pe

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-double-agent")
W, H = 540, 960


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def ins_52e(k, t, dur=0.6):
    """15a's frame 0 (8 Dec v4: moved from the end to the start, the 0:01 joke): a low side view; Don's shoe, toes left
    to the throne as in 1.1, steps back heel first onto the free end of the tape that runs from the roll behind him
    (screen right, as in 1.1); at 0.35 s it lands and sticks; the tape pulls taut and the roll starts to lift after it,
    which 1.1 picks up at the same moment."""
    c = k.c
    c.set_source_rgb(*kit.FLOOR); c.paint()
    c.set_source_rgba(0, 0, 0, 0.06)
    c.rectangle(0, 0, W, 210); c.fill()
    fl = 700
    RK, up = __import__("da_rake15"), None                          # (30 Dec) part 2: the roll swings up like a rake
    if RK.ON[0]:
        t, up = RK.heel(t, 262 + 104, fl, 492, 2.6)
    land = _ease(t / 0.35)
    stuck = t >= 0.35
    lift = _ease((t - 0.42) / 0.18) if t > 0.42 else 0.0            # the roll starts up after the heel
    rs, rx = 2.6, 492
    ry = fl - 46 * lift
    tx = 262                                                        # the shoe's origin: toes ~x 167, heel ~x 376
    hx = tx + 104
    if stuck:
        tail = [(rx - 46, ry - 6), (hx + 6, fl - 10 - 6 * lift)]
    else:
        tail = [(rx - 46, fl - 1), (330, fl - 1), (240, fl - 1), (150, fl - 1)]
    if up:
        rx, ry, th_, u_ = up; g_ = math.atan2(fl - 8 - ry, hx - rx)     # the tape runs into the roll's rim, one piece
        tail = [(rx + 45 * math.cos(g_), ry + 45 * math.sin(g_)), (hx + 6, fl - 8)]; ry += 18 * rs
    c.save(); c.translate(rx, ry); c.scale(rs, rs)
    dl.roll_at(k, 0, 0, rot=0.6 - 0.5 * lift - (up[2] if up else 0))
    c.restore()
    dl.tape_strip(k, tail, w=14.0)
    drop = (1 - land) * (RK.DROP if RK.ON[0] else 150)
    c.save(); c.translate(tx, fl - 28 - drop); c.scale(-1, 1)       # don_foot_55b draws toes right: mirrored, toes left
    pe.don_foot_55b(k, ax=0, ay=0, s=1.9)
    c.scale(1.9, 1.9)                                               # (12 Dec, Tomas: the shin stopped in mid-air) the
    import don_v4 as dv_                                            # trouser leg on, up and out past the frame's top
    a_, b_ = (-146.2, -144), (-95.9, -163)                          # (inside the shin's top, on its two edges' lines)
    da, db = (-92 * 3.2, -146 * 3.2), (-94 * 3.2, -160 * 3.2)       # each edge on in its own direction
    c.new_path(); c.move_to(*a_); c.line_to(*b_); c.line_to(b_[0] + db[0], b_[1] + db[1])
    c.line_to(a_[0] + da[0], a_[1] + da[1]); c.close_path()
    c.set_source_rgb(*dv_.KHAKI); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2)
    for p_, d_ in ((a_, da), (b_, db)):
        c.new_path(); c.move_to(p_[0] - 0.01 * d_[0], p_[1] - 0.01 * d_[1]); c.line_to(p_[0] + d_[0], p_[1] + d_[1]); c.stroke()
    c.restore()
    if stuck and t < 0.5:                                           # the tacky contact at the heel
        c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
        for dx in (-14, 10):
            c.new_path(); c.move_to(hx + dx, fl + 8); c.line_to(hx + dx + 6, fl + 20); c.stroke()
        c.set_line_cap(0)


# ---- the lines: takes and mouths -----------------------------------------------------------------------------------------
TAKES = os.path.join(HERE, "da_voices", "takes")
_ENV = {}


def take_path(lid):
    import json
    m = json.load(open(os.path.join(TAKES, "sp_takes.json")))[lid]
    return os.path.join(TAKES, "sp_%s_%s.wav" % (lid, m["pick"]))


def talk(lid, start, t):
    """is the mouth open at t (seconds in the shot) for take lid starting at start: the take's level per drawing."""
    if lid in ("a4", "a6"):                                          # (30 Dec) 15a, close up: on its syllables
        import da_lips15 as LP
        if LP.on():
            import soundfile as sf
            return LP.talk(lid, start, t, lambda: sf.read(take_path(lid)))
    if lid not in _ENV:
        import numpy as np
        import soundfile as sf
        a, sr = sf.read(take_path(lid))
        a = a if a.ndim == 1 else a.mean(1)
        step = int(sr / 15)
        lv = [float(np.sqrt(np.mean(a[j:j + step] ** 2))) for j in range(0, len(a), step)]
        _ENV[lid] = [v > 0.18 * max(lv) for v in lv]
    n = int((t - start) * 15)
    return 0 <= n < len(_ENV[lid]) and _ENV[lid][n]


def speaking(lid, start, t, ramp=0.2):
    """0..1: ease in over `ramp` from the take's first voiced drawing, out after its last (an accent's envelope)."""
    talk(lid, start, t)
    on = [i for i, v in enumerate(_ENV[lid]) if v]
    if not on:
        return 0.0
    a, b = start + on[0] / 15.0, start + (on[-1] + 1) / 15.0
    if t <= a - ramp or t >= b + ramp:
        return 0.0
    u = min(1.0, (t - (a - ramp)) / ramp, ((b + ramp) - t) / ramp)
    return 0.5 - 0.5 * math.cos(math.pi * max(0.0, u))


def warp(t, pts):
    """piecewise-linear time map: pts = [(new, old), ...]; holds the ends."""
    if t <= pts[0][0]:
        return pts[0][1]
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if t <= b:
            return x + (y - x) * (t - a) / (b - a)
    return pts[-1][1]


# ---- 15a 2.4: the gift and the recruiting ("I want you to spy on me.") ----------------------------------------------------
LEN24 = 5.3
AT24 = {"a5": 0.25, "a6": 2.55, "a7": 3.6}                        # Don's offer; her start on "on me" (~1.4 s)
W24 = [(0.0, 0.0), (0.5, 0.40), (1.4, 0.80), (1.87, 1.27), (2.4, 1.80)]   # her clock: raise, wait, slip, take, home


DON24DX = -14                                                       # (13 Dec, Tomas at 0:18: "the elbow's angle is bad")
STEP24 = 0                                                          # (12 Dec audit) v21: 26, his step in to her. Their shoulders
# were then 26 apart: his giving forearm came back across his own body, the palm pointing back along it, its wrist a stub on
# his shirt. He stays on his mark and offers the mug out to her: the wrist right of his shoulder, the mug in the gap.
HOLD24 = {"take": (-52, -62), "chest": (-14, -80), "blue": (40, -72)}   # Pam's wrist targets from her mark (12 Dec audit:
# v21's (-66,-70), (-26,-100), (30,-88) sat 1.2 bones from her shoulder: bend 73 deg, the elbow out at shoulder height,
# and in the carry the elbow went into her torso; lower and further out: bend 112-134 deg, the elbow low, on its side)
# (12 Dec, Tomas's pick A after three failed takes by the handle: her fist had to sit in front of her own chest, where the
# arm has two answers and the mug jumped between them) she takes it by its BODY (the canon's taker's hold); he offers it
# with its handle on his side; the hand that dropped the blue mug comes across for it (the forearm toward the mug). At
# her chest her other hand takes the handle and the first lets go. The mug itself is drawn at its own place all through: it cannot jump.
HOLD24D = 1.30                                                      # her clock: his palm leaves the mug
SW24 = (0, -56)                                                     # the mug's base where she changes hold, from her mark
LETGO24, FREE24 = (2.15, 2.6), (2.75, 3.0)                          # (shot time) her other hand to the handle; the first lets go
AWAY24 = [(-8, -50)]
START24 = (-10, 8)                                                   # (12 Dec audit 2: from (30, 150) the mug rose up
# his own forearm and hid it: the hand read stuck on) the palm starts out beside him, the forearm seen all the way
REST24 = (2.00, 2.35)                                               # Don's giving hand back to rest, before "...For you?"


def body_hold(T, s, kind="gift", out=None, name=None, got=None):
    """(12 Dec, H1/H3: the hold reads only with fingers on the thing's front) a mug held by its body from the side:
    GRAB behind it, the mug, then da_cups.thumb_on_body's four fingers over its near wall; its handle away from the
    hand. The cold-tested mug hold of 3.4 (28 Nov), as a rig_hands job."""
    import da_cups as cu

    def obj(k, P, w, info):
        side = cu._away(info)
        x, y = P[0] + side * 13 * s, P[1] + 23 * s
        cu.mug(k, x, y, s, handle=side, kind=kind, state="held", name=name)
        if got is not None:
            got["base"] = (x, y); got["handle"] = side

    def front(k, P, w, info):
        side = cu._away(info)
        cu.thumb_on_body(k, P[0] + side * 13 * s, P[1] + 23 * s, s, -side, w, info["skin"])
    j = dict(T=T, pose="GRAB", obj=obj, front=front, contact="object", behind=True, reach=True, obj_info=True)
    if out is not None:
        j["out"] = out
    return j


def CA_COFFEE():
    import da_canon_mug as M
    return M.COFFEE


def ds_MUG():
    import da_set as ds
    return ds.MUG


def s24_cast(t):
    """2.4 re-timed on two clocks: Pam and the mugs on W24 (the blue mug slips on "on me"), Don's turn after his
    "That's what I said."; the mouths on the takes."""
    import da_anim_s2 as S2
    import da_cups as cu
    from da_layouts import MARKS, SC, dp, rig_hands, shadow, _head, FEMALE
    from da_motion import ease, seg
    from da_anim_s1 import drawn
    t = drawn(t)
    td = warp(t, W24)

    def cast(k_):
        h = {}
        px, pf = MARKS["pam_counter"]
        px -= 38 if _GEM() else 0                                    # (28 Dec) within an arm's reach of his gift
        x, f = MARKS["don_gift"]; x += DON24DX; dl.DON_FEET[0] = (x, f)
        s_ = SC["don"]; sp = SC["pam"]
        ms = cu.MUG_FLOOR * sp / 0.54
        raise_ = ease(seg(td, 0.0, 0.40))
        T = (px + HOLD24["take"][0], pf + HOLD24["take"][1])
        start = (T[0] + START24[0], T[1] + START24[1])
        give = (start[0] + (T[0] - start[0]) * raise_ ** 1.6, start[1] + (T[1] - start[1]) * raise_)
        home = ease(seg(td, 1.33, 1.80))
        F_ = S2._FELL
        gb = F_.get("gave", T)
        sw = (px + SW24[0], pf + SW24[1])
        home = ease(seg(td, 1.33, 1.80))
        B = (gb[0] + (sw[0] - gb[0]) * home, gb[1] + (sw[1] - gb[1]) * home)   # the gift mug's base from his palm on
        wp = cu.hand_w(sp, "f")
        fall = seg(td, 0.80, 1.07)
        mug_hand = (px + HOLD24["blue"][0], pf + HOLD24["blue"][1])
        rest_r = (px + 44, pf - 58)                                  # her screen-right hand hanging, where the blue mug left it
        import da_hand_gate as gj                                    # (12 Dec, H3/H4: 2.4's own job list, not S2's)
        letgo, free = seg(t, *LETGO24), seg(t, *FREE24)
        lj = "quiet" if letgo <= 0 else ("palm" if letgo < 1 else "pinch_pinky")
        one = __import__("da_beat15").ON[0]                          # (30 Dec, Tomas: "labai painiai") one mug: she comes with
        rj = ("quiet" if one and td < 0.80 else "pinch_pinky" if td < 0.80 else "palm" if td < 1.20 else "grab" if free <= 0 else "palm" if free < 1
              else "quiet")
        gj.jobs(("don", "R", "saucer_hold" if td < HOLD24D else ("palm" if t < REST24[1] else "quiet"),
                 "SAUCER_SUPPORT: the gift on his palm -> palm: let go -> quiet: at his side"),
                ("don", "L", "quiet", "quiet"),
                ("pam", "R", rj, "CUP_GRIP: the blue mug -> palm: it slips, she reaches across -> GRAB: the gift by its "
                                 "body (the taker's hold) -> palm: lets go -> quiet"),
                ("pam", "L", lj, "quiet -> palm: reaching -> CUP_GRIP: the gift by its handle"))

        def mug_at(k, P, w, info):                                   # the mug where it should be, whatever the wrist found
            cu.mug(k, B[0], B[1], ms, handle=-1, kind="gift", state="held", name="gift")

        def solve(key, kind, want, arm=-1):
            """her wrist target for a hold of `kind` whose contact point lands on `want` (the fist turns with the arm)."""
            T_ = F_.get(key, want)
            with gj.paused():
                kk = Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8)), 0)
                for _ in range(6):
                    pr = {}
                    job = (body_hold(T_, ms, got=pr, out=-1) if kind == "grab" else cu.by_handle(T_, ms, kind="gift", out=1, got=pr))
                    rig_hands(kk, lambda k2, a4: S2.pam_held(k2, px, pf, sp, a4, "hopeful", (-1, 0.6), mug=False), sp,
                              {arm: job}, sex="f", skin=FEMALE)
                    hd_ = pr["handle"]
                    Pa = ((pr["base"][0] - hd_ * 13 * ms, pr["base"][1] - 23 * ms) if kind == "grab" else
                          (pr["base"][0] + hd_ * cu.HC * ms, pr["base"][1] - 15 * ms))
                    ex, ey = want[0] - Pa[0], want[1] - Pa[1]
                    if abs(ex) + abs(ey) < 0.7:
                        break
                    T_ = (T_[0] + 0.6 * ex, T_[1] + 0.6 * ey)
            F_[key] = T_; F_["err_" + key] = (round(ex, 1), round(ey, 1))
            return T_
        Pg = (B[0] + 13 * ms, B[1] - 23 * ms)                        # GRAB: on its wall toward her
        Ph = (B[0] - cu.HC * ms, B[1] - 15 * ms)                     # CUP_GRIP: its handle, on his side of it

        def pam_part():
            shadow(k_, px, pf + 2, 32)
            face = "doubt" if td < 0.80 or one else ("shock" if td < 1.27 else "doubt")   # empty hands and takes his gift
            pj = {}
            if td < 0.80:
                pj[1] = cu.by_handle(mug_hand, ms, kind="blue", out=-1, name="blue mug", got=F_)
            elif td < 0.93:
                pj[1] = dict(T=mug_hand, pose="PALM", out=-1, reach=True)
            elif td < 1.20:                                             # the hand that dropped it comes across for the gift
                r = ease(seg(td, 0.93, 1.20))
                e_ = (Pg[0] + 8, Pg[1] + 4)
                pj[1] = dict(T=(mug_hand[0] + (e_[0] - mug_hand[0]) * r, mug_hand[1] + (e_[1] - mug_hand[1]) * r),
                             pose="PALM", out=-1, reach=True)
            elif free <= 0:                                             # (12 Dec, Tomas's pick A) the taker's hold: by its
                Tg = solve("tg", "grab", Pg, 1)                         # body, her fingers on its front
                pj[1] = dict(T=Tg, pose="GRAB", obj=mug_at, contact="object", behind=True, reach=True, obj_info=True,
                             out=-1, front=lambda k, P, w, info: cu.thumb_on_body(k, B[0], B[1], ms, 1, w, info["skin"]))
            elif free < 1:                                              # open, and back to her side
                a_ = F_.get("tg", Pg); u_ = ease(free)
                pj[1] = dict(T=(a_[0] + (rest_r[0] - a_[0]) * u_, a_[1] + (rest_r[1] - a_[1]) * u_), pose="PALM", out=-1,
                             reach=True)
            aw_ = ease(seg(td, 1.20, 1.50))                             # (audit 4: at her hip it showed through the carried
            away = (px + AWAY24[0][0] - 34 * aw_, pf + AWAY24[0][1] + 4 * aw_)   # mug's handle) out to her side once his hand has gone
            if letgo <= 0:                                              # (12 Dec audit 2: her hanging hand sat under his
                pj[-1] = dict(T=away, pose="RELAXED", out=-1)           # fingers: the two merged) held at her hip
            elif letgo < 1:                                             # up to the handle, on the mug's other side
                b_ = solve("th", "handle", Ph); u_ = ease(letgo)
                pj[-1] = dict(T=(away[0] + (b_[0] - 6 - away[0]) * u_, away[1] + (b_[1] - away[1]) * u_), pose="PALM",
                              out=1, reach=True)
            else:
                Th = solve("th", "handle", Ph)
                hj = dict(T=Th, pose="CUP_GRIP", contact="handle", behind=True, reach=True, obj_info=True, out=1,
                          obj=(mug_at if free > 0 else (lambda k, P, w, info: None)),
                          front=lambda k, P, w, info: cu.thumb_on_handle(k, B[0], B[1], ms, -1, w, info["skin"]))
                pj[-1] = hj
            if _GEM():                                                  # (28 Dec) her canon cells, the far arm across as H10-H12:
                import da_canon_arms as CA                              # D14 holds the blue mug by its handle; it slips, the palm
                pj = {}; CA.want(k_, 1, None); CA.want(k_, -1, None)    # comes out under the gift (H10's open hand), and as he
                if one and td < 0.80:
                    pass
                elif td < 0.80:                                         # lets go D14 holds the gift, one hold to the shot's end
                    CA.want(k_, 1, "PMUG", mug=cu.BLUE, inside=CA_COFFEE())
                elif td < 1.20:
                    r = 0.48 * ease(seg(td, 0.87, 1.13)); g_ = S2._GAVE.get("base", give); a0 = (px + 2, pf - 84)
                    CA.want(k_, 1, "palm", at=(a0[0] + (g_[0] + 14 - a0[0]) * r, a0[1] + (g_[1] - 4 - a0[1]) * r), flip=False)
                else:
                    CA.want(k_, 1, "PMUG", mug=ds_MUG(), inside=CA_COFFEE(), gift=True, at=gb, home=0.3 + 0.7 * ease(seg(td, 1.20, 1.62)))
            mouth = "A" if talk("a6", AT24["a6"], t) else None
            look = (-1, 0.6) if td < 1.6 else ((-1, 0.2) if t < (3.25 if __import__("da_lips15").on() else 3.5) else (-1, 0.9))   # up at him for "For you?"
            op = rig_hands(k_, lambda kk, a4: S2.pam_held(kk, px, pf, sp, a4, face, look, mug=False, mouth=mouth),
                           sp, pj, sex="f", skin=FEMALE)
            h["pam"] = _head(op, "pam")
            if _GEM() and td < 0.80 and not one:
                import da_canon_mug as M
                F_["base"] = k_.c.device_to_user(*M.LAST["pmug"]["base"]); F_["handle"] = 1
            if 0.80 <= td and fall < 1 and not one:                                 # (12 Dec audit 2: it hung upright for a frame, its
                bx, by = F_["base"]                                     # handle swapped sides) tipped from its first frame,
                hs_ = F_.get("handle", 1)                               # the handle on the side her fist had it
                fr_ = 0.35 + 0.65 * fall
                bx -= hs_ * 14 * fr_                                    # off her fingers at once (audit 3: "hooked on them")
                fy = by + 18 * fr_ + (pf - by - 6) * fall * fall
                c = k_.c; c.save(); c.translate(bx, fy - 15 * ms); c.rotate(-hs_ * 2.2 * fr_); c.translate(-bx, -(fy - 15 * ms))
                cu.mug(k_, bx, fy, ms, handle=hs_, kind="blue", state="free", name="blue mug")
                c.restore()
            if td >= 1.07 and not one:
                dl.dpr.shards_v2(k_, F_["base"][0] - 4, pf + 8, 0.6)   # (where it fell, not between her feet)

        def don_part():
            if _GEM():
                import da_canon_arms as CA
                CA.MUG["give"] = td < 1.20
            turn = ease(seg(t, 4.85, 5.25))                              # only after "That's what I said."
            xd = x + STEP24 * raise_ - 26 * turn
            shadow(k_, xd, f + 2, 40)
            dface = "grin" if td < 1.20 else ("smug" if t < 4.85 else "pleased")
            if td < HOLD24D:                                             # (13 Dec, 3/3 fresh viewers: her grab and his letting go
                dj = {1: cu.on_palm(give, ms, kind="gift", out=-1, handle=-1, got=S2._GAVE)}   # fell on one frame) his palm
                # stays under it two drawings after her fingers close: both hold it, then he lets go
                dj[1]["elbow"] = "down"                                  # (audit 3: the elbow hid behind the mug, then popped low)
                if _GEM():                                           # (28 Dec) the canon's hold: H12's arm, hand and mug in one
                    dj = {}
            elif t < REST24[1]:                                          # (12 Dec audit 4: his arm popped from under the mug
                r_ = ease(seg(t, 1.9, REST24[1]))                           # to his hip in one step) the open palm comes down
                e_ = (xd + 30 * s_, f - 84 * s_)                            # from where it let go, to his side
                dj = {1: dict(T=(give[0] + (e_[0] - give[0]) * r_, give[1] + 6 + (e_[1] - give[1] - 6) * r_), pose="PALM",
                              out=-1, reach=True, elbow="down")}
            else:
                dj = {}
            kit.MOUTH[0] = 0.8 if (talk("a5", AT24["a5"], t) or talk("a7", AT24["a7"], t)) else None
            try:
                lean = LEAN_TALK * max(speaking("a5", AT24["a5"], t), speaking("a7", AT24["a7"], t))   # (12 Dec) toward her
                od = rig_hands(k_, lambda kk, a4: dp.don(kk, xd - 14 * turn, f, s_, a4, dface, (1 - 2 * turn, 0),
                                                         lean=lean, hands=False), s_, dj)
            finally:
                kit.MOUTH[0] = None
            h["don"] = _head(od, "don")
            if _GEM() and td < 1.20:
                import da_canon_mug as M
                S2._GAVE["base"] = k_.c.device_to_user(*M.LAST["give"]["base"])

        LP = __import__("da_lips15")
        for part in ((don_part, pam_part) if td >= 1.20 else (pam_part, don_part)):
            k_.c.save()
            if part is pam_part and LP.on():
                LP.pam_start(k_.c, t, AT24["a6"] + 0.02, px, pf)
            part()
            k_.c.restore()
        if "base" in S2._GAVE:
            F_["gave"] = S2._GAVE["base"]
        gp = give if td < 1.20 else B
        h["gift"] = (gp[0], gp[1] - 20, 14)
        return h
    return cast


# ---- 15a 3.1 (12 Dec, H2): the cup drawn first, his hand over its handle (it was drawn over the hand: it hung) ----
_S31 = {}


def s31_surface(t):
    """3.1 with the new gesture (s31n_cast below)."""
    import da_anim_s3 as S3
    keep = S3.s31_cast
    S3.s31_cast = s31n_cast
    try:
        return S3.render_shot("3.1", t)
    finally:
        S3.s31_cast = keep


# ---- 15a 3.1 v2 (12 Dec cold test: the upturned cup over his shoulder read "a cloth, a sheet of paper" 4/5; 28 Nov it
# read "a lampshade": the gesture changes, Tomas's pick A) the empty cup by its handle in front of his chest, tipped
# over, its inside toward us, one last drop out of it. GEST31: the variant the silhouette test picks.
GEST31 = ["A"]


def _drop(k, x, yy, r_=4.0):
    c = k.c; c.new_path(); c.move_to(x, yy - 2.2 * r_); c.curve_to(x + r_ * 1.3, yy - r_ * 0.2, x + r_, yy + r_, x, yy + r_)
    c.curve_to(x - r_, yy + r_, x - r_ * 1.3, yy - r_ * 0.2, x, yy - 2.2 * r_); c.set_source_rgb(0.55, 0.36, 0.20); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()


def tipped_cup(tilt, s, drop=None, got=None):
    """a rig_hands job's obj: Don's white cup held by its handle (CUP_GRIP), turned by `tilt` about the handle so its
    mouth tips down and away from the hand; drop 0..1: the last drop on its way down from the rim."""
    import da_cups as cu
    import da_hand_gate as g

    def obj(k, P, w, info):
        if _GEM():                                          # (28 Dec) the cup is the canon cell's own; here only its last drop
            import da_canon_mug as M
            rim = k.c.device_to_user(*M.LAST["mug"]["rim"][1])
            if drop is not None and 0 <= drop < 1:
                _drop(k, rim[0], rim[1] + 6 + 70 * drop * drop)
            return
        side = cu._away(info)
        bx, by = P[0] + side * 21.5 * s, P[1] + 12 * s
        a = side * tilt
        c = k.c
        c.save(); c.translate(P[0], P[1]); c.rotate(a); c.translate(-P[0], -P[1])
        cu.dpr.dh.cup(k, bx, by, s, -side)
        kit.ellipse(k, bx, by - 23.4 * s, 9.5 * s, 2.2 * s, (0.95, 0.94, 0.90), 7113, shadow=False, lw=0.8)   # empty: bare china
        c.set_source_rgb(0.62, 0.45, 0.30); c.set_line_width(1.4 * s); c.new_path()                              # a coffee ring
        c.save(); c.translate(bx, by - 23.0 * s); c.scale(7.5 * s, 1.5 * s); c.arc(0, 0, 1, 0.2, 2.9); c.restore(); c.stroke()
        c.restore()
        lx, ly = bx + side * 13 * s - P[0], by - 24 * s - P[1]          # the rim's far end, turned with the cup
        rim = (P[0] + lx * math.cos(a) - ly * math.sin(a), P[1] + lx * math.sin(a) + ly * math.cos(a))
        if drop is not None and 0 <= drop < 1:
            r_ = 4.0                                                   # one last drop (audit: two big ones read "pours it out")
            yy = rim[1] + 6 + 70 * drop * drop
            c.new_path(); c.move_to(rim[0], yy - 2.2 * r_)
            c.curve_to(rim[0] + r_ * 1.3, yy - r_ * 0.2, rim[0] + r_, yy + r_, rim[0], yy + r_)
            c.curve_to(rim[0] - r_, yy + r_, rim[0] - r_ * 1.3, yy - r_ * 0.2, rim[0], yy - 2.2 * r_)
            c.set_source_rgb(0.55, 0.36, 0.20); c.fill_preserve()
            c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
        g.vessel(k, "cup", "held", handle=P, base=rim, rect=(min(rim[0], P[0]) - 24 * s, min(rim[1], P[1]) - 30 * s, 60 * s, 60 * s))
        if got is not None:
            got["rim"] = rim
    return obj


def s31n_cast(t):
    import da_anim_s3 as S3
    from da_layouts import MARKS, SC, dp, rig_hands, shadow, _head
    from da_motion import ease, seg
    td = S3.drawn(t)
    v = GEST31[0]

    def cast(k_):
        x, f = MARKS["don_counter"][0] + 24, MARKS["don_counter"][1]
        dl.DON_FEET[0] = (x, f); s_ = SC["don"]
        shadow(k_, x, f + 2, 40)
        up = ease(seg(td, 0.0, 0.27))                                # the cup comes up in front of him
        tip = ease(seg(td, 0.27, 0.53))                              # then tips over
        drop = seg(td, 0.53, 1.0) if td >= 0.53 else None
        if _GEM():
            import da_canon_arms as CA
            CA.MUG.update(turn=34 * tip, u=0.0, inside=None)
        cs = 0.9                                                     # (between 3.3r's small cup and v21's 3.1 cup: it
                                                                     # must read here and still be the small cup he ends with)
        jobs = {}
        hi = 62 if v == "B" else 0                                   # (silhouette test 12 Dec, 2 viewers: held low and
                                                                     # fully upside down said "empty" 2/2; the open second
                                                                     # hand said "bring me" 2/2: A is both)
        T = (x - (150 - 40 * (1 - up)) * s_, f - (215 + hi - 60 * (1 - up)) * s_)   # held out at arm's length, tipped over
        jobs[-1] = dict(T=T, pose="CUP_GRIP", out=-1, reach=True, obj=tipped_cup(2.0 * tip, cs, drop), contact="handle",   # (audit:
                        # at 2.6 the cup swung round over his own wrist; at 2.0 it hangs under the fist, mouth down and out)
                        behind=True, obj_info=True)
        rows = [("don", "L", "pinch_pinky", "CUP_GRIP: the empty cup by its handle, held out, tipped over")]
        if v == "A":                                                 # the other hand open, out to his side: "empty!"
            ask = ease(seg(td, 0.53, 0.80))                              # the open hand comes up as the cup is shown
            jobs[1] = dict(T=(x + (60 + 22 * ask) * s_, f - (150 + 44 * ask) * s_), pose="PALM", out=1, reach=True)
            rows.append(("don", "R", "palm", "palm: open, out to his side"))
        else:
            rows.append(("don", "R", "quiet", "quiet"))
        S3.declare(tuple(rows), k_)
        kit.MOUTH[0] = 0.8 if S3.talking("3.1", t) else None
        try:
            o = rig_hands(k_, lambda kk, a4: dp.don(kk, x, f, s_, a4, "smug", (-0.4, -0.1), chin=1, hands=False), s_, jobs)
        finally:
            kit.MOUTH[0] = None
        return {"don": _head(o, "don")}
    return cast


# ---- 15a 3.3 (12 Dec audit, the worst hand of the film: her saucer hand a bare wrist stub on her cardigan, no arm into
# it, for over 2 s): the hold that passed in 4.1: the saucer at her waist, her elbow down, the forearm level into the palm
_S33N = {}
CAM33 = (-14, 22, 0.86)
CUP33 = (-46, -60)


def s33_surface(t):
    import inspect
    import da_anim_s3 as S3
    SN = __import__("da_snatch15"); fk_ = "fn16" if SN.ON[0] else "fn"
    if fk_ not in _S33N:
        src_ = inspect.getsource(S3.s33_parts)
        rep = [("        cupT = (x - 16, f - 88)", "        cupT = (x + _CUP33[0], f + _CUP33[1])"),
               ("        pj = {-1: cu.on_palm(cupT, cu.CUP_FLOOR, kind=\"cup\", out=-1)}\n",
                "        pj = {-1: cu.on_palm(cupT, cu.CUP_FLOOR, kind=\"cup\", out=-1)}\n        pj[-1][\"elbow\"] = \"down\"\n")]
        rep += SN.rep() if SN.ON[0] else ()
        for a_, b_ in rep:
            assert src_.count(a_) == 1, a_
            src_ = src_.replace(a_, b_)
        ns = dict(vars(S3)); ns["_CUP33"] = CUP33
        exec(compile(src_, "s33_parts", "exec"), ns)
        _S33N[fk_] = ns["s33_parts"]
    keep = S3.s33_parts
    S3.s33_parts = _S33N[fk_] if not (SN.ON[0] and S3.drawn(t) >= SN.T1 - .01) else (lambda t_: (SN.cast33(S3.drawn(t_), _S33N[fk_]), None))
    try:
        return S3.render_shot("3.3", t)
    finally:
        S3.s33_parts = keep


# ---- 15a 2.2: "Who's this?" / "An expense." -------------------------------------------------------------------------------
AT22 = {"a3": 0.20, "a4": 1.30}
W22 = [(0.0, 0.0), (0.95, 0.13), (1.55, 0.73), (3.28, 2.46)]    # his reach waits for her question; the clack at 1.55


REACT22 = (2.25, (360, 520, 1.5))                                   # (12 Dec, dynamics) after "An expense.": cut in on Sofía


def s22_surface(t):
    """2.2 with Sofía's question first (she looks at the photo, reading), then his finger tips it over and he answers."""
    import da_anim_s2 as S2
    import sofia_da as sd
    from da_anim_s1 import drawn
    t = drawn(t)
    keep = (S2.drawn, S2.father_talks, sd.sofia)
    S2.drawn = lambda tt: warp(drawn(tt), W22)
    S2.father_talks = lambda tt: talk("a4", AT22["a4"], t)
    mouth = "A" if talk("a3", AT22["a3"], t) else None

    react = t >= REACT22[0]

    def sofia(*a, **kw):
        kw["mouth"] = mouth
        if t < 1.6 and "look" in kw:                                 # at the photo (screen left, by his hand), not her binder
            kw["look"] = (-1.0, 0.35)
        if react:                                                    # (12 Dec) her side-glance at him, the smirk
            kw["face_kind"], kw["look"] = "interested", (-1.0, -0.4)
        return keep[2](*a, **kw)
    sd.sofia = sofia
    import dh_props as dhp                                           # (13 Dec, Tomas: "better to replace the tag than to have
    keep_chair = dhp.ceo_chair                                       # two": Father's ticket has taken the price's place, so
                                                                     # through the glass the throne shows REVIEW TOMORROW too)
    def chair(k_, tx, tf, ts, *a, **kw):
        old = dhp.TAG[0]; dhp.TAG[0] = False
        try:
            r_ = keep_chair(k_, tx, tf, ts, *a, **kw)
        finally:
            dhp.TAG[0] = old
        sc_ = ts * 0.885
        dl.review_tag(k_, tx - 52 * ts, tf - 404 * ts - 24 * sc_, sc_, "A")
        return r_
    dhp.ceo_chair = chair
    try:
        surf = S2.s22_surface(t)
    finally:
        S2.drawn, S2.father_talks, sd.sofia = keep
        dhp.ceo_chair = keep_chair
    if not react or __import__("da_glass15").on():                   # (30 Dec: the camera stays, Don is seen behind the glass)
        return surf
    cx, cy, z = REACT22[1]                                           # the cut-in on her (the 540 drawing, enlarged)
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, dl.W, dl.H)
    c = cairo.Context(out)
    c.translate(270, 480); c.scale(z, z); c.translate(-cx, -cy)
    c.set_source_surface(surf, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
    return out


# ---- 15a 3.4: "Mom! That's for THEM!" (his toe jabs his own line again: it beeps at him) ---------------------------------
JAB34 = (2.3, 3.7)                                               # inserted after the feint's hold; Mom's line 1.4 s later
AT34 = {"a8": 2.42}
LEN34 = 4.15 + 1.4
_S34 = {}
# (12 Dec, MUST 1: cold viewers 2/5 read "Mom on the other side, Don stopped by his own rule": the two stood shoulder to
# shoulder and the tape ran under them) Tomas's pick A: a wider frame, the yellow line seen between them, Mom walks in
# over 0.4 s, his foot stops short of the line (no crossing: no beep)
BEEP34 = False
CUT34 = (0.60, 1.74)   # (13 Dec /grill-me, pick A) 0.60-2.34 s of the shot's clock is skipped: with the line between them his
                       # leans and her slides read as "1.5 s of the same glare" (2/3) and "a plank" (1/3). The shot's clock,
                       # AT34 and JAB34 stay as they were; its length, its sound and its bubbles move 1.74 s earlier.
LEN34C = LEN34 - CUT34[1]                                               # its length on screen
DON34, MOM34 = -18, 46
WALK34 = (120, (0.08, 0.5), 5.0)  # (v12 test, 3/3: from 250 off she was in frame only her last 0.2 s: "slides in"): three steps, in frame from the first
_WALK34_OLD = (250, (0.08, 0.5))                                         # (cold test: with ease-out she "popped in": even steps)
LEAN34 = (12, 0.10)                                                 # (v21: 44, 0.22: his lean right now tipped him over the line: "a plank")
KNEE34 = 0.6


def _s34_fn():
    """da_anim_s3.s34_cast's source with the jab added (a copy made at run time: the scene file stays as it is)."""
    if "fn" not in _S34:
        import inspect
        import da_anim_s3 as S3
        src_ = inspect.getsource(S3.s34_cast)
        rep = [
            ("        c.save(); c.translate(0, -12 * SC[\"don\"] / 0.6)", "        c.save(); c.translate(0, -_LIFT[0] * SC[\"don\"] / 0.6)"),
            ("        for ddx in (-14, 10):\n", "        for ddx in ((-14, 10) if _LIFT[0] else ()):\n"),   # (30 Dec: close up he hung over the floor)
            ("    pre = td < 0.5", "    jab = _JAB(t)\n    pre = td < 0.5"),
            ("        knee = 0.0\n", "        knee = 0.0\n        if jab is not None:\n"
             "            knee = _KNEE * math.sin(math.pi * seg(jab, 0.07, 0.47)) ** 0.7 if 0.07 < jab < 0.47 else 0.0\n"
             "            ang = 0.10 * math.sin(math.pi * seg(jab, 0.07, 0.33)) - (0.08 if 0.33 <= jab < 0.47 else 0.0)\n"
             "            dface = 'hard'\n"),
            ("        c.translate(x, f); c.rotate(ang); c.translate(-x, -f)\n", "        if _WL[0]:\n            knee, ang = _WL[0][0][:2]\n"
             "        c.translate(x, f); c.rotate(ang); c.translate(-x, -f)\n"),                      # (30 Dec, da_beat15: the wall)
            ("        hx, hy, r_ = _head(hd[\"h\"], \"don\")\n", "        if _WL[0]:\n            _WL[1](k_, _WL[0][1], x, f, SC[\"don\"])\n"
             "        hx, hy, r_ = _head(hd[\"h\"], \"don\")\n"),
            ("        if pre and 0.27 <= tp < 0.47:", "        if _BEEP and ((pre and 0.27 <= tp < 0.47) or (jab is not None and 0.27 <= jab < 0.47)):"),
            ('        x, f = MARKS["don_peek"]; x += dxd\n', '        x, f = MARKS["don_peek"]; x += dxd + _DONDX + (_WL[0][0][2] if _WL[0] else 0)\n'),
            ("        mx += 24      ", "        mx += 24 + _MOMDX      "),
            ("        dxd = 0 * lean_l + 44 * lean_r ", "        dxd = 0 * lean_l + _LEAN[0] * lean_r "),
            ("        ang = 0.12 - 0.20 * lean_l + 0.22 * lean_r - 0.34 * feint", "        ang = 0.12 - 0.20 * lean_l + _LEAN[1] * lean_r - 0.34 * feint"),
            ("            mx += 150 * (1 - ease_out(seg(tp, 0.2, 0.5)))",
             "            mx += _WALK[0] * (1 - seg(tp, *_WALK[1]))\n"
             "            mf -= 9 * abs(math.sin(math.pi * 3 * seg(tp, *_WALK[1])))"),
            ('mface, look=(-1, 0.2), chin=True, mouth=mouth)', 'mface, look=(-1, 0.2), chin=True, mouth=mouth,\n'
             '                         lean=(_WALK[2] * math.sin(math.pi * 3 * seg(tp, *_WALK[1])) if pre and 0 < seg(tp, *_WALK[1]) < 1 else 0.0))'),
            ("            knee = 0.75 * math.sin(math.pi * seg(tp, 0.07, 0.47)) ** 0.7 if 0.07 < tp < 0.47 else 0.0\n            ang = 0.10 * math.sin(math.pi * seg(tp, 0.07, 0.33))",
             "            knee = _KNEE * math.sin(math.pi * seg(tp, 0.07, 0.47)) ** 0.7 if 0.07 < tp < 0.47 else 0.0\n            ang = 0.10 * math.sin(math.pi * seg(tp, 0.07, 0.33))"),
            ("        hd[\"h\"] = rig_hands(", "        kit.MOUTH[0] = 0.8 if _TALK(t) else None\n        hd[\"h\"] = rig_hands("),
            ("        if knee <= 0:\n            L.don_shoes", "        kit.MOUTH[0] = None\n        if knee <= 0:\n            L.don_shoes"),
        ]
        for a, b in rep:
            assert src_.count(a) == 1, a
            src_ = src_.replace(a, b)
        ns = dict(vars(S3))
        ns["_JAB"] = lambda t: (t - JAB34[0]) if JAB34[0] <= t < JAB34[1] else None
        ns["_TALK"] = lambda t: talk("a8", AT34["a8"], t)
        ns.update(_BEEP=BEEP34, _DONDX=DON34, _MOMDX=MOM34, _WALK=WALK34, _KNEE=KNEE34, _LEAN=LEAN34)
        exec(compile(src_, "<s34 split>", "exec"), ns)
        _S34["fn"] = ns["s34_cast"]
        _S34["ns"] = ns
    return _S34["fn"]


def s01t_surface(t):
    return __import__("da_rake15").surface(t)


def s02_surface(t):
    return __import__("da_parts15").s02_surface(t)


MOM_SWEET = 1.05                                                 # "sweetheart" in her take, s after its start


def s34_cast(t):
    """3.4 with the jab: everything but Don holds at the feint's end (old 2.3 s) for 1.4 s, then runs on."""
    from da_anim_s1 import drawn
    fn = _s34_fn()
    ns = _S34["ns"]
    ns["_LIFT"] = [0 if __import__("da_frame15").ON[0] else 12]
    B15 = __import__("da_beat15"); w_ = B15.step(drawn(t)); ns["_WL"] = [(w_, drawn(t)) if w_ else None, B15.wall]
    ns["_KNEE"] = 0.0 if B15.ON[0] else KNEE34                       # (30 Dec) one step, not three pokes
    if B15.ON[0]:
        t = max(0.0, t - B15.MOM_IN) if w_ else t - B15.ADD34
    if t >= CUT34[0]:                                                # (13 Dec, Tomas's pick: the leans and the feint cut)
        t += CUT34[1]
    t = drawn(t)
    old = t if t < JAB34[0] else (JAB34[0] if t < JAB34[1] else t - (JAB34[1] - JAB34[0]))
    ns["drawn"] = lambda tt: drawn(old) if abs(tt - t) < 1e-9 else drawn(tt)
    S3, LP = __import__("da_anim_s3"), __import__("da_lips15")
    ns["talking"] = lambda sid, tt: S3.talking(sid, old)
    if LP.on():
        st_, _, v_, sr_ = S3.env("3.4")
        ns["talking"] = lambda sid, tt: LP.talk("mom", st_, old, lambda: (v_, sr_))
    cast = fn(t)

    def wrapped(k_):
        ns["drawn"] = lambda tt: drawn(old)
        if LP.on() and old >= st_ - 0.3:                             # (30 Dec) she leans in with it, fists where they are
            keep_ = dl.mom

            def mom(k2, mark, *a, **kw):
                a_, z_ = LP.mom_lean(old, st_, st_ + MOM_SWEET)
                k2.c.save(); k2.c.translate(mark[0], mark[1]); k2.c.rotate(a_); k2.c.scale(z_, z_); k2.c.translate(-mark[0], -mark[1])
                try:
                    return keep_(k2, mark, *a, **kw)
                finally:
                    k2.c.restore()
            dl.mom = mom
            try:
                return cast(k_)
            finally:
                dl.mom = keep_
        return cast(k_)
    return wrapped


# ---- 15b 5.4: the silent Don-and-Mom shot gets an exchange (13 Dec, Tomas /grill-me) --------------------------------------
# DON: "Pam is my double agent." / MOM: "Double means two, sweetheart."  v21's 5.4 (da_anim_s5.s54_cast) drawn again,
# longer, through its own hooks: Don's mouth and face, Mom's mouth, and the robot between them turning its head from
# him to her with each line (the HR robot is the witness). The scene file stays as it is.
LEN54 = 4.75
AT54 = {"d1": 0.7, "d2": 2.55}                            # (the takes: 1.67 s and 1.90 s)
TURN54 = 0.22                                                    # the robot's head comes round to her over this long


def s54_talk(t):
    import da_anim_s5 as S5
    from da_motion import ease, seg, frame as mframe
    L_ = S5.L
    don_on, mom_on = talk("d1", AT54["d1"], t), talk("d2", AT54["d2"], t)
    bragging = AT54["d1"] - 0.1 <= t < AT54["d2"] - 0.1
    to_mom = ease(seg(t, AT54["d2"] - TURN54, AT54["d2"]))
    keep = (S5.RN.on, S5.A.robot_canon, L_.mom, S5.don_rig, L_.rp.HEAD_ROT)

    def on(scene, sid, rid, td_):
        if (scene, sid) == ("s5", "5.4"):                           # v21's runner lines are not in this cut
            return bool(don_on) if rid == "r2a" else False
        return keep[0](scene, sid, rid, td_)

    def robot_canon(k_, x, f, jobs, tilt=0.0, look=(0, 0)):
        return keep[1](k_, x, f, jobs, tilt=tilt * (1 - 2 * to_mom), look=(-1 + 2 * to_mom, look[1]))

    def mom(k, mark, pose="fists", face="unimpressed", look=(0, 0), **kw):
        if mom_on:
            kw["mouth"] = "E"                                       # (as 3.4: the smaller mouth)
        return keep[2](k, mark, pose, face, look, **kw)

    def don_rig(x, f, face, look, knee=0.0, s_=None):
        if bragging:
            face = "smug"                                           # proud of it, to her face
        return keep[3](x, f, face, look, knee=knee, s_=s_)
    S5.RN.on, S5.A.robot_canon, L_.mom, S5.don_rig = on, robot_canon, mom, don_rig
    import ps_set as pss
    import mom_fs as mfs_
    keep_g = mfs_.TALK_GLARE[0]; mfs_.TALK_GLARE[0] = True          # (29 Dec: her glare kept its lips shut through her line)
    small = pss.MARK_SMALL[0]; pss.MARK_SMALL[0] = False            # (v21's scene 5: the big DON on the floor; scene 7 set it small)
    try:
        return mframe(S5.s54_cast(t), S5.CAMS["5.4"][0], tag=True, clips=11, office=dict(client="seated", sofia=True, mug=True))
    finally:
        S5.RN.on, S5.A.robot_canon, L_.mom, S5.don_rig = keep[:4]
        pss.MARK_SMALL[0] = small; mfs_.TALK_GLARE[0] = keep_g


# ---- 15b 7.2: Don's bow at his belt (13 Dec, Tomas at 0:26: "sulauzytos DON kojos") ---------------------------------------
# v21 drew the bow in two passes: the legs upright in a strip 60 units wide (his trousers are ~97: their sides cut off)
# up to a line 150 units above his feet (chest height, his belt is at 98: the vest's lower half stayed upright under
# the turned chest, loose navy and white pieces). Here: the legs whole up to his belt, and the top turned about the back
# of his belt, clipped along his own turned belt line (no seam, no wedge). The shot's v21 sound is kept.
BOW72 = dict(hip=98, pivot=-44)                                  # his units: the belt's height, the pivot's x (his back)
_S72 = {}


def _s72_fn():
    if "fn" not in _S72:
        import inspect
        import da_anim_s7 as S7
        src_ = inspect.getsource(S7.s72_cast)
        rep = [
            ("        hy = f - 150 * s_\n", "        hy = f - _BOW['hip'] * s_\n        px_ = x + _BOW['pivot'] * s_\n"),
            ("""            c.save()                                                   # his legs, upright (L.bow, the gate paused for
            if L.ELBOW_RULE[0]:                                        # (v18 check 2/2: his arms below the waist line
                c.rectangle(x - 30 * s_, hy, 60 * s_, 5000)            # came from this unbowed pass: a straight stick, a
            else:                                                      # cut sleeve: the legs only)
                c.rectangle(-5000, hy, 10000, 5000)
            c.clip()""", """            c.save()
            c.rectangle(-5000, hy, 10000, 5000)
            c.clip()"""),
            ("""            c.save()
            if L.ELBOW_RULE[0]:                                        # (the bowed pass above the waist, and round his two
                c.rectangle(-5000, -5000, 10000, hy + 5000 + 2)        # hands below it: the arms whole, the legs upright)
                for j_ in jobs.values():
                    tx, ty = j_["T"][0] - x, j_["T"][1] - hy
                    rx = x + tx * math.cos(ang) - ty * math.sin(ang); ry = hy + tx * math.sin(ang) + ty * math.cos(ang)
                    c.new_sub_path(); c.arc(rx, ry, 46 * s_, 0, 2 * math.pi)
                c.clip()
            else:
                c.rectangle(-5000, -5000, 10000, hy + 5000 + 2); c.clip()
            c.translate(x, hy); c.rotate(ang); c.translate(-x, -hy); o = draw(); c.restore()""",
             """            c.save()
            c.translate(px_, hy); c.rotate(ang); c.translate(-px_, -hy)
            c.rectangle(-5000, -5000, 10000, hy + 5000 + 1); c.clip()
            o = draw(); c.restore()"""),
            ("""        dx, dy = hx - x, hy0 - hy
        h["don"] = (x + dx * math.cos(ang) - dy * math.sin(ang), hy + dx * math.sin(ang) + dy * math.cos(ang), r_)""",
             """        dx, dy = hx - px_, hy0 - hy
        h["don"] = (px_ + dx * math.cos(ang) - dy * math.sin(ang), hy + dx * math.sin(ang) + dy * math.cos(ang), r_)"""),
            ("        step = math.sin(math.pi * 2 * walk * 3) if not (t_stick <= td < t_stick + HOLD) else 0\n",
             "        step = math.sin(math.pi * 2 * walk * 3) if not (t_stick <= td < t_stick + HOLD) else 0\n"
             "        _PHASE[0] = (math.pi * 2 * walk * 3) if (0 < walk < 1 and not (t_stick <= td < t_stick + HOLD)) else None\n"),
        ]
        rep.append(("        kit.MOUTH[0] = 0.8 if talking(\"7.2\", t) else None\n",      # (28 Dec, opt-in da_gem_hands: his near arm
                    "        if __import__('da_gem_hands').ON[0]:\n            jobs.pop(-1, None)\n"      # lay across his belly, two palms
                    "        kit.MOUTH[0] = 0.8 if talking(\"7.2\", t) else None\n"))                  # side by side: one arm sweeps)
        for a, b in rep:
            assert src_.count(a) == 1, a[:80]
            src_ = src_.replace(a, b)
        ns = dict(vars(S7)); ns["_BOW"] = BOW72; ns["_PHASE"] = _PHASE72
        exec(compile(src_, "<s72 split>", "exec"), ns)
        _S72["fn"] = ns["s72_cast"]
    return _S72["fn"]


_PHASE72 = [None]
STRIDE72 = 30.0                                                  # (13 Dec audit: "slides 385 px on frozen legs") her feet,
                                                                 # in her units: each swings this far ahead and behind


def _pam_stride_legs(k, seed, stance=1.0):
    """pam_xmas._legs with a walk: the same two legs from the same hips, the feet swung ahead and behind (screen right is
    ahead) by the walk's phase, the passing foot lifted; drawn as pam_xmas draws them (cut, crease, trainer, sole)."""
    import pam_xmas as px
    from kit import cut, ellipse
    c = k.c
    ph = _PHASE72[0]
    sw = math.sin(ph)
    for leg, sx0 in ((-1, -15 * stance), (1, 15 * stance)):
        top = sx0 / stance
        sx_ = sx0 + leg * STRIDE72 * sw                           # (one foot ahead while the other is behind)
        lift = 7 * max(0.0, -leg * math.cos(ph)) if abs(sw) < 0.7 else 0.0   # the passing foot, off the floor
        cut(k, [(top - 11, px.HEM - 6), (top + 11, px.HEM - 6), (sx_ + 10, -12 - lift), (sx_ - 10, -12 - lift)], px.TROUSERS,
            shadow=False, lw=1.8)
        c.set_source_rgb(*px.TROUSERS_DARK); c.set_line_width(1.6)
        c.move_to(top, px.HEM + 6); c.line_to(sx_, -16 - lift); c.stroke()
        o = 1 if sx0 > 0 else -1
        ellipse(k, sx_ + o * 3, -6 - lift, 15, 8, px.TRAINER, seed + 70 + sx0, lw=2)
        c.set_source_rgb(0.55, 0.58, 0.64); c.set_line_width(1.6)
        c.move_to(sx_ + o * 3 - 12, -2 - lift); c.line_to(sx_ + o * 3 + 12, -2 - lift); c.stroke()


def s72_surface(t):
    import da_anim_s7 as S7
    import pam_xmas as px
    from da_motion import frame as mframe, camera_of
    if "7.2" not in S7.CAMS:
        S7.CAMS["7.2"] = camera_of("7.2")
    fn = _s72_fn() if BOW72 else S7.s72_cast
    keep = px._legs
    _PHASE72[0] = None

    def legs(k, seed, stance=1.0):
        if _PHASE72[0] is None or not STRIDE72:
            return keep(k, seed, stance)
        return _pam_stride_legs(k, seed, stance)
    px._legs = legs
    try:
        return mframe(fn(t), S7.CAMS["7.2"][0], tag=True, clips=1, office=dict(client="seated", sofia=True, roll="held"))
    finally:
        px._legs = keep


# ---- 15b 6.4m: Mom's button (13 Dec, Tomas /grill-me) ----------------------------------------------------------------------
# after Don's "Good. Keep spying on me.": a cut-in of Mom at her desk, the glare over her glasses, one slow blink. It pays
# off "Double means two, sweetheart." and keeps her in the film (split cold test: "unexplained and never returns", 2/3).
LEN64M = 0.7
BLINK64M = (0.2, 0.33, 0.47, 0.6)                                # open, closing, shut, opening
CAM64M = (30, -166, 3.9)                                          # from her mark: the frame's centre, and the zoom


def s64m_surface(t):
    import da_anim_s6 as S6
    import mom_fs as mfs
    from da_motion import ease, seg, frame as mframe
    L_ = S6.L
    a, b, c_, d = BLINK64M
    mfs.LID[0] = ease(seg(t, a, b)) * (1 - ease(seg(t, c_, d)))

    def back(k_):
        h_ = {"mom": L_.mom(k_, "mom_desk_s", "fists", "glare", look=(1, 0.3), chin=False)}
        S6.declare((("mom", "L", "fist", "FIST: on her hip, behind her counter"),
                    ("mom", "R", "fist", "FIST: on her hip, behind her counter")), k_)
        return h_
    mx, mf = L_.MARKS["mom_desk_s"]
    try:
        return mframe(lambda k_: {}, (mx + CAM64M[0], mf + CAM64M[1], CAM64M[2]), tag=True, clips=6, back=[back])
    finally:
        mfs.LID[0] = None


# ---- 15b 0.1: frame 0's tug -> the yank -> the slip on the last clip -> he stops dead at his own line ---------------------
LEN01 = 5.6
AT01 = {"b1": 2.2, "b2": 3.38, "b3": 4.5}                         # (13 Dec: b2 3.45, b3 4.7; "With who?" was 1.0 s on screen)
DROP01 = (3.3, 3.75)                                             # his arm comes down over the robot's line
HANG01 = (-4.0, -4.0)                                            # the arm's two angles hanging (degrees from straight down)
_DOWN01 = [False]
SLIDE = 45.0                                                     # Don's skid: his toes from frame 0 to the tape's edge
ROLL_ON = 120.0                                                  # the throne rolls on, empty-handed of him


def _shift01(t):
    from da_motion import ease, seg
    a = SLIDE * seg(t, 0.40, 0.90) ** 1.6                          # the yank, then the skid, faster
    b = ROLL_ON * ease(seg(t, 0.90, 1.50))                          # after he stops: the throne goes on
    return a, b


END01 = (18, 34)               # how far his freed arm swings out after the throne (upper arm, forearm; degrees)
POSE01 = [None]                # opt-in (15b canon build): the left hand's canon pose by time, see da15_canon_shots.s01cc


def _don_free(R, k, arms, face, look, talk_):
    """da_s8r.don_tug with this drawing's face and an open, empty hand where the armrest was."""
    import hands_ps as hp
    import don_ps as dpm
    x, feet, s = R.L["DON_X"], R.L["DON_FEET"], R.DON[2]
    c = k.c
    old = kit.HAND[0]; kit.HAND[0] = hp.hand
    hp.reset(POSE01[0] or ("quiet" if _DOWN01[0] else "palm"), "quiet")
    wy = feet + dpm.WAIST_Y * s
    c.save()
    c.translate(x, wy); c.rotate(R.L["LEAN"] + 0.05); c.translate(-x, -wy)       # still leaning after it, a touch more
    c.rectangle(x - 400, feet - 2000, 800, 2000 + dpm.WAIST_Y * s + 2); c.clip()
    kit.MOUTH[0] = 0.8 if talk_ else None
    try:
        o = dpm.don(k, x, feet, s, arms, face, look, lean=0.0, hands=False)
        hp.redraw_late(k)
    finally:
        kit.MOUTH[0] = None
        kit.HAND[0] = old
        c.restore()
    R._tug_legs(k, x, feet, s)
    return o


def s01_surface(t):
    import da_s8r as R
    import da_hand_gate as g
    from da_anim_s1 import drawn, _s8r
    from da_layouts import ds
    t = drawn(t)
    if t < 0.40:
        return _s8r(R, None)                                         # the seam: frame 0 itself
    R.V2[0] = True; R.use("v4")
    a, b = _shift01(t)
    held = t < 0.90
    base = dict(R.LAYOUTS["v4"])
    th, rb = base["THRONE"], base["ROBOT"]
    R.L["THRONE"] = R.THRONE = (th[0] - a - b, th[1], th[2])
    from da_motion import ease as _e, seg as _sg
    rob_x = rb[0] - a + 40 * _e(_sg(t, 0.90, 1.35))                 # with the throne; let go, it rolls back into the light
    bob = -4 if (talk("b2", AT01["b2"], t) and int(t * 7.5) % 2) else 0   # no mouth: it bobs on its wheel with its words
    R.L["ROBOT"] = R.ROBOT = (rb[0] - a - b, rb[1], rb[2])       # (solve with it on the post, as it was)
    R.L["DON_X"] = base["DON_X"] - a
    R._SOLVED.clear()
    sol = R.solve()
    R.L["ROBOT"] = R.ROBOT = (rob_x, rb[1] + bob, rb[2])
    if not held:                                                    # it lets go too: the throne rolls on behind it
        sol["robot"] = (R.ROBOT_BACK, R.ROBOT_BACK)
        d = sol["don"]                                              # his empty hand drops a little, the elbow bends
        from da_motion import ease as _e2, seg as _s2
        u_ = _e2(_s2(t, 0.90, 1.40))
        sol["don"] = (d[0] - END01[0] * u_, d[1] - END01[1] * u_) + tuple(d[2:])
        # (13 Dec audit: "4 s frozen with the arm out through three lines, close to a pole") at the robot's "File a
        # complaint." the arm comes down to his side (quiet), so "With who?" is said from a new pose
        dn = _e2(_s2(t, DROP01[0], DROP01[1]))
        if dn > 0:
            a_, b_ = sol["don"][0], sol["don"][1]
            e1, e2 = 1 - (1 - dn) ** 3, dn ** 5                      # the upper arm falls first; the elbow opens last, by his side
            sol["don"] = (a_ + (HANG01[0] - a_) * e1, b_ + (HANG01[1] - b_) * e2) + tuple(d[2:])
            if dn < 1:                                               # (the size of the moment, lesson 263: an arm let fall is
                g.arms_ok("15b 0.1: his pointing arm let fall to his side, 0.45 s")   # straight on its way down; a bend
                                                                     # added to pass the gate folded it up into a raised fist)
        if t < 1.45:                                                 # (the throne going: his arm flung out after it)
            g.arms_ok("15b 0.1: his empty arm flung out after the throne as it rolls away from him")
    keep = (R._don_held, R.clutch_v4)
    face = "confused" if t < 0.50 else ("shock" if t < 2.1 else "hard")
    look = (-1, 0) if t < 1.6 else ((-1, 0.2) if t < 3.4 else (-1, 0))
    talk_ = talk("b1", AT01["b1"], t) or talk("b3", AT01["b3"], t)
    if not held:
        R._don_held = lambda k, sol_: _don_free(R, k, sol_["don"], face, look, talk_)
        R.clutch_v4 = lambda *a_, **kw: None
        down = t >= DROP01[1] - 0.12
        _DOWN01[0] = down
        jobs = ((("don", "L", "quiet", "quiet: the arm has come down to his side") if down else
                 ("don", "L", POSE01[0], POSE01[0] + ": the canon's order, quiet while the arm travels") if POSE01[0] else
                 ("don", "L", "palm", "palm: open and empty where the armrest was")), ("don", "R", "quiet", "quiet"),
                ("robot", "R", "robot_rest", "at rest: it let go"), ("robot", "L", "robot_rest", "at rest"))
    keep_jobs = R.JOBS_V4
    if not held:
        R.JOBS_V4 = jobs
    keep_tug = R.don_tug
    if held:                                                        # his face while he is dragged
        def tug(k, arms, x=None, feet=None, s=None):
            import don_ps as dpm
            c = k.c
            x_, f_, s_ = R.L["DON_X"], R.L["DON_FEET"], R.DON[2]
            wy = f_ + dpm.WAIST_Y * s_
            c.save(); c.translate(x_, wy); c.rotate(R.L["LEAN"]); c.translate(-x_, -wy)
            c.rectangle(x_ - 400, f_ - 2000, 800, 2000 + dpm.WAIST_Y * s_ + 2); c.clip()
            o = dpm.don(k, x_, f_, s_, arms, face, look, lean=0.0, hands=False)
            c.restore()
            R._tug_legs(k, x_, f_, s_)
            return o
        R.don_tug = tug
    keep_grip = g.robot_grip
    if not held:
        g.robot_grip = g.robot_rest
    try:
        with ds.no_badges():
            surf, _ = R.render("start", scale=1)
    finally:
        g.robot_grip = keep_grip
        R._don_held, R.clutch_v4 = keep
        R.JOBS_V4 = keep_jobs
        R.don_tug = keep_tug
        R.use("v4"); R._SOLVED.clear()
    k = Ctx(cairo.Context(surf), int(t * 7.5) % 3)
    c = k.c
    from da_motion import ease, seg
    dx, df, ds_ = base["DON_X"] - a, base["DON_FEET"], R.DON[2]
    toe = (dx - 58 * ds_, df + 2)
    u = seg(t, 0.42, 0.56)                                          # the last clip pops out from under the caster ...
    if u < 1:
        x0, y0 = th[0] - a, th[1] - 8
        cx_, cy_ = x0 + (toe[0] - 2 - x0) * u, y0 + (toe[1] - y0) * u - 40 * math.sin(math.pi * u)
    else:                                                           # ... and is at his front shoe's toe: he rides it
        cx_, cy_ = toe[0] - 2, toe[1] + 2
    dl._paperclip3(k, cx_, cy_, 1.6, ang=0.3 + 6 * u)                  # the episode's floor clip, big enough at feed size
    if 0.50 <= t < 0.95:                                            # the skid's lines behind his shoes
        c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
        for yy in (-4, 4):
            c.new_path(); c.move_to(dx + 64 * ds_, df + yy); c.line_to(dx + 64 * ds_ + 40, df + yy); c.stroke()
        c.set_line_cap(0)
    if 0.90 <= t < 1.25:                                            # the border's beep at his toe: his own line
        c.set_source_rgb(0.85, 0.12, 0.12); c.set_line_width(2.6); c.set_line_cap(1)
        for r_ in (14, 22, 30):
            c.new_path(); c.arc(toe[0] - 4, toe[1] - 6, r_, 2.3, 4.0); c.stroke()
        c.set_line_cap(0)
    return surf



def frame(draw, t, scale=2):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * scale, H * scale)
    c = cairo.Context(s); c.scale(scale, scale)
    draw(Ctx(c, int(t * 7.5) % 3), t)
    return s


def stills():
    from PIL import Image, ImageDraw
    import io
    keys = [("5.2e", ins_52e, t) for t in (0.0, 0.2, 0.36, 0.58)]
    tiles = []
    for sid, fn, t in keys:
        b = io.BytesIO(); frame(fn, t, 1).write_to_png(b); b.seek(0)
        im = Image.open(b).convert("RGB")
        ImageDraw.Draw(im).text((8, 8), "%s  %.2f s" % (sid, t), fill=(200, 0, 0))
        tiles.append(im)
    out = Image.new("RGB", (W * len(tiles) + 10 * (len(tiles) - 1), H), "white")
    for i, im in enumerate(tiles):
        out.paste(im, (i * (W + 10), 0))
    p = os.path.join(EP, "da_split_stills_v1.png"); out.save(p); print(p)


# ---- 15b 0.1b: the slip, close (fix plan, Tomas 8 Dec: the cold viewers read the wide skid 0/3) ---------------------------
def ins_01b(k, t, dur=0.6):
    """a low side view: the yellow line at screen left; Don's shoe (toes left, sliding left) rides the paperclip under its
    toe, skids, and its toe stops dead at the line's edge at 0.36 s (the line beeps, red, as in 3.4)."""
    c = k.c
    c.set_source_rgb(*kit.FLOOR); c.paint()
    c.set_source_rgba(0, 0, 0, 0.06); c.rectangle(0, 0, W, 210); c.fill()
    fl = 700
    c.set_source_rgb(0.98, 0.76, 0.10)                                 # the tape line, his border, seen end-on: a band
    c.rectangle(-10, fl - 12, 200, 28); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.rectangle(-10, fl - 12, 200, 28); c.stroke()
    edge = 190                                                          # the line's edge on his side
    u = min(1.0, t / 0.36)
    stop = t >= 0.36
    toe = edge + 4 + (1 - u) ** 1.4 * 230                               # the toe slides from the right, eases to the edge
    tx = toe + 1.9 * 50                                                 # don_foot_55b's toe sits ~50*s left of its origin
    if not stop:                                                        # speed lines behind the heel
        c.set_source_rgb(*INK); c.set_line_width(2.6); c.set_line_cap(1)
        for yy in (-36, -18, 0):
            c.new_path(); c.move_to(tx + 130, fl - 20 + yy); c.line_to(tx + 200, fl - 20 + yy); c.stroke()
        c.set_line_cap(0)
    dl._paperclip3(k, toe + 34, fl + 4, 3.4, ang=0.15 + (0 if stop else 3 * t))   # the clip under the toe: he rides it
    c.save(); c.translate(tx, fl - 28); c.scale(-1, 1)
    pe.don_foot_55b(k, ax=0, ay=0, s=1.9)
    c.restore()
    if stop and t < 0.6:                                                # the beep at the line
        c.set_source_rgb(0.85, 0.12, 0.12); c.set_line_width(3.4); c.set_line_cap(1)
        for r_ in (22, 36, 50):
            c.new_path(); c.arc(edge - 6, fl - 30, r_, 2.2, 4.1); c.stroke()
        c.set_line_cap(0)


# ---- 15a 1.4: held on for the exchange ("Forget them." / "Four cents each.") ---------------------------------------------
LEN14 = 3.0 + 0.60                                                  # (12 Dec, 3/3 fresh viewers: "Forget them." was on for
AT14 = {"a1": 1.25, "a2": 2.15 + 0.35}                              # 0.75 s) the robot answers 0.35 s later


def s14_surface(t):
    """1.4 as v21 to its end (1.2 s), then held on Don and the kneeling robot for the two lines: his mouth on his take,
    the robot bobbing with its words (it has no mouth)."""
    import da_anim_s1 as S1
    from da_motion import frame
    t = S1.drawn(t)
    keep = (S1.don_lib, S1.robot_canon)
    talk_d = talk("a1", AT14["a1"], t)
    bob = -4 if (talk("a2", AT14["a2"], t) and int(t * 7.5) % 2) else 0

    def don_lib(*a, **kw):
        kit.MOUTH[0] = 0.8 if talk_d else None
        try:
            return keep[0](*a, **kw)
        finally:
            kit.MOUTH[0] = None

    def robot_canon(k_, x, y, *a, **kw):
        return keep[1](k_, x, y + bob, *a, **kw)
    S1.don_lib, S1.robot_canon = don_lib, robot_canon
    try:
        tt = t if t < 1.2 else 1.2 - 1.0 / 15
        return S1.floor_frame("1.4", S1.s14_cast(tt), dict(tag=True, clips=0), clips_idx=S1.s14_clips(tt))
    finally:
        S1.don_lib, S1.robot_canon = keep


# ---- 15a 5.2: "I'm fine." after the sip (held 0.5 s longer) ---------------------------------------------------------------
LEN52 = 3.3 + 0.7                                                   # (12 Dec, MUST 6) "I'm fine." held 1.3 s, then the camera
AT52 = {"a9": 2.30}                                                 # whips down to the floor: frame 0 is his shoe at the tape
WHIP52 = (3.85, 4.0)
REST52 = (3.2, 3.55)                                                # the cup comes down onto its saucer
DROP52 = (3.55, 3.95)                                               # the camera down to his feet
STEP52 = (3.7, 4.0)                                                 # his knee up: frame 0 is that shoe coming down
KNEE52 = 0.8
FEET52 = (14, -34, 4.6)                                             # from his feet mark: the camera's centre, its zoom


def _roll52(k, don):
    """(12 Dec, the loop's seam: 3/3 fresh viewers: "a tape roll appears from nowhere" in frame 0) the roll lies on the
    floor behind his heel all through 5.2, below the frame until the camera drops: frame 0 finds it there."""
    c = k.c
    x, f, s = don
    c.save(); c.translate(x + ROLL52[0] * s, f + ROLL52[1] * s); c.scale(ROLL52[2] * s, ROLL52[2] * s)
    dl.roll_at(k, 0, 0, rot=0.6)
    c.restore()


ROLL52 = (118, 6, 1.25)                                             # from his feet: screen right of him, as in frame 0


def _GEM():
    import da_gem_hands as GH
    return GH.ON[0]


def s52_surface(t):
    import da_anim_s5 as S5
    from da_anim_s1 import drawn
    t = drawn(t + CUT52)                                             # (13 Dec: its first 0.6 s, the fumble before the sip, cut)
    kit.MOUTH[0] = 0.8 if talk("a9", AT52["a9"], t) else None
    import da_s52_anim as S52
    from da_motion import seg as seg_, ease as ease_
    S52.DROP = -45.0 if __import__("da_frame15").ON[0] else 0.0      # (29 Dec, cold test 2 of 2: "the arm ends in a stump")
    if True:                                                         # (12 Dec, MUST 6) after the line: (the cup back on its
        d_ = ease_(seg_(t, *DROP52))                                 # saucer, his knee lifts into the step, the camera drops
        S52.END[0] = dict(rest=0.0, aside=_GEM(), knee=KNEE52 * ease_(seg_(t, *STEP52)), shoes=True, under=_roll52,   # to his shoes (drawn
                          # all through: his trousers ended in nothing at the frame's foot, and shoes could not pop in)
                          cam=lambda cam, don: (cam[0] + (don[0] + FEET52[0] - cam[0]) * d_,
                                                cam[1] + (don[1] + FEET52[1] - cam[1]) * d_, cam[2] + (FEET52[2] - cam[2]) * d_))
    try:
        surf = S5.s52_surface(min(t, 2.8 - 1.0 / 30))
    finally:
        kit.MOUTH[0] = None
        S52.END[0] = None
    if t < WHIP52[0]:
        return surf
    from da_motion import seg
    e = seg(t, *WHIP52) ** 2                                         # the whip down: the picture runs up out of the frame,
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, dl.W, dl.H)         # smeared along its way; under it the floor's colour
    c = cairo.Context(out)
    px = surf if surf.get_device_scale()[0] != 1 else cairo.ImageSurface.create_for_data(surf.get_data(), cairo.FORMAT_RGB24, dl.W, dl.H, surf.get_stride())
    c.set_source_surface(px, 0, 0); c.rectangle(0, dl.H - 2, dl.W, 2); c.fill()
    pat = cairo.SurfacePattern(px); pat.set_extend(cairo.EXTEND_PAD)  # the floor at the frame's bottom runs on below
    n_ = 5
    for i_ in range(n_):
        dy = -dl.H * 0.95 * (e - 0.10 * e * i_ / (n_ - 1))
        m = cairo.Matrix(); m.translate(0, -dy); pat.set_matrix(m)
        c.set_source(pat); c.paint_with_alpha(1.0 if i_ == 0 else 1.0 / (i_ + 1))
    return out


# ---- 15b 6.4: "Good. Keep spying on me." ---------------------------------------------------------------------------------
AT64 = {"b4": 0.55}


def s64_surface(t):
    import da_anim_s6 as S6
    keep = S6.talking
    S6.talking = lambda sid, tt: talk("b4", AT64["b4"], tt) if sid == "6.4" else keep(sid, tt)
    try:
        return S6.render_shot("6.4", t)
    finally:
        S6.talking = keep


# ---- 15b 6.6b: her mug on Father's table (5.1's drawing) -------------------------------------------------------------------
def s66b_surface(t):
    import da_anim_s5 as S5
    return S5.s51_surface(t)


# ---- fix plan (8 Dec): v21 shots redrawn with her name on the mug, their v21 sound kept -----------------------------------
LABELLED = ("2.4", "3.2b", "3.3", "5.1", "6.6b", "7.3")       # (12 Dec: 3.3 too: at the door her gift mug had lost its name)
OFFHANDS = {"5.2": DROP52[0] + 0.33 - 0.60}                                # (the camera has dropped to his feet: his saucer hand
# is out of the frame, which the gate reads as a saucer held by nobody)
NOGATE = ("2.2", "8.1h", "8.1", "9.1", "7.2", "7.3")   # (7.3 as v21's scene build: S8's layers, their own gate;
                                                       # its composite logs one hand many times in hands_lr)   # (7.2, 13 Dec: redrawn for the bow; in this harness v21's own drawing
                                               # reads AIR on her mask pinch and JOB/WRIST on frame 0, the same as the fix)                                                 # (as v21: 2.2 is S8's locked layers, their own gate)


def s32b_surface(t):
    import da_anim_s3 as S3
    return S3.render_shot("3.2b", t)


# ---- 15a 4.1: Don's elbow when he draws the cup in (13 Dec, Tomas at 0:34) ------------------------------------------------
CAM41 = (522.0089982003599, 746.0, 1.667)   # the scene build's own camera for 4.1 (camera_of gives another one after this
                                            # file's _setup: measured, the redraw then matches v21's frames to 1 %)
HOME41 = (64, 100)                          # v21: (40, 116): the saucer came in to his belly and the arm folded to a "<";
                                            # held out beside him at his waist the elbow hangs and the forearm is level
_S41 = {}


def s41_surface(t):
    import inspect
    import da_anim_s4 as S4
    B15 = __import__("da_beat15"); fk_ = "fn16" if B15.ON[0] else "fn"
    if fk_ not in _S41:
        src_ = inspect.getsource(S4.s41_parts)
        for a, b in (("(dx + 40 - B0[0])", "(dx + _HOME[0] - B0[0])"),
                     ("(df - 116 * sd / 0.6 - B0[1])", "(df - _HOME[1] * sd / 0.6 - B0[1])")) + (B15.REP41 if B15.ON[0] else ()):
            assert src_.count(a) == 1, a
            src_ = src_.replace(a, b)
        ns = dict(vars(S4)); ns["_HOME"] = HOME41; ns["_MEM"] = {}
        exec(compile(src_, "<s41 split>", "exec"), ns)
        _S41[fk_] = ns["s41_parts"]
    cast, back = _S41[fk_](t)
    return S4.frame(cast, CAM41, tag=True, clips=18, office=dict(client="seated", sofia=True, mug=True), back=[back])


def s51_surface(t):
    import da_anim_s5 as S5
    return S5.s51_surface(t)




import contextlib


@contextlib.contextmanager
def review_front(force=False, at=(-52, -404, 0.885)):
    """(13 Dec, 15b: the audit read "$49,999 -> REVIEW TOMORROW -> $49,999 -> no tag") Tomas's 15a pick, "better to
    replace the tag than to have two": from 15a's 0:07 Father's ticket hangs where the price hung, so in 15b the throne's
    front carries REVIEW TOMORROW wherever a camera sees it (as 15a's 2.2 through the glass). The price is not drawn; the
    ticket is, at the same crown point. force: also where v21 drew no tag at all (7.4)."""
    import dh_props as dhp
    keep = dhp.ceo_chair

    def chair(k_, tx, tf, ts, *a, **kw):
        had = dhp.TAG[0]; dhp.TAG[0] = False
        try:
            r_ = keep(k_, tx, tf, ts, *a, **kw)
        finally:
            dhp.TAG[0] = had
        if had or force:
            sc_ = ts * at[2]
            lean = kw.get("lean", 0.0)
            dl.review_tag(k_, tx + at[0] * ts - at[1] * ts * math.sin(lean), tf + at[1] * ts - 24 * sc_, sc_, "A", ang=-lean)
        return r_
    dhp.ceo_chair = chair
    try:
        yield
    finally:
        dhp.ceo_chair = keep


def s01a_surface(t):
    with review_front():
        return s01_surface(t)


def s01c_surface(t):
    with review_front():
        return s01_surface(t + 0.9)


# ---- 15b 7.3 insert v2 (fix plan, 8 Dec: the take still read as "she gives it to him" 2/3) -------------------------------
HIS73 = [50.0, -66.0, 1.5, -84.0, -60.0]                          # his hand on the mug: its place off the mug's foot, its scale


def s73_insert_tug(u_t):
    """7.3i as a tug: his hand alone holds the mug first (0-0.22 s: it's on his side); her open hand comes in from her
    side (0.10-0.26), her fist takes the handle and they tug (0.26-0.44: the mug jerks between them); she wins: the mug
    flies out of the frame to her side, speed lines, his hand left open grabbing air (0.44-0.75)."""
    import hand_lib_v4 as hl
    import da_cups as cu
    import da_hand_gate as g
    import hands_lr as lr
    from da_motion import ease, seg
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, dl.W, dl.H)
    c = cairo.Context(surf); k_ = kit.Ctx(c, 0)
    c.set_source_rgb(0.66, 0.49, 0.32); c.paint()
    c.set_source_rgb(0.58, 0.42, 0.27); c.set_line_width(3)
    for y_ in (300, 470, 820):
        c.move_to(0, y_); c.curve_to(180, y_ - 14, 360, y_ + 12, 540, y_ - 6); c.stroke()
    kit.cut(k_, [(-10, 760), (150, 700), (230, 980), (-10, 980)], (0.16, 0.42, 0.80), lw=3)
    c.set_source_rgb(1, 1, 1); c.set_line_width(3)
    for i_ in range(3):
        c.move_to(20 + 40 * i_, 800 + 6 * i_); c.line_to(60 + 40 * i_, 788 + 6 * i_); c.stroke()
    s_ = 3.2
    my = 640
    tug = 0.26 <= u_t < 0.44
    if u_t < 0.44:
        mx = 372 + (14 * math.sin((u_t - 0.26) * 2 * math.pi / 0.09) if tug else 0)   # it jerks between them
    else:
        mx = 372 - 520 * ease(seg(u_t, 0.44, 0.62)) ** 0.8                          # she wins: gone to her side
    held_his = u_t < 0.44
    fx = 452 + (mx - 372 if held_his else -40 * ease(seg(u_t, 0.44, 0.7)))        # his hand moves with the mug while it holds
    CAf = __import__("sys").modules.get("da_canon_arms"); CAf = CAf if CAf and CAf.gem() else None
    CAf or kit.cut(k_, [(560, 520), (fx, 560), (fx + 18, 650), (560, 630)], (0.47, 0.07, 0.12), lw=3)
    hl.LWS[0] = 2.6
    if held_his:
        hl.draw_lr(k_, "GRAB", fx, 606, (-1.0, 0.1), 66, dl.MALE, 1)
        fj = ("father", "R", "grab", "GRAB: the mug's body")
    else:
        hl.draw_lr(k_, "PALM", fx, 606, (-1.0, 0.1), 66, dl.MALE, 1)
        fj = ("father", "R", "palm", "PALM: open, grabbing air after it")
    hers = u_t >= 0.26 and mx > 120
    reaching = 0.10 <= u_t < 0.26
    if hers:
        g.jobs(("pam", "R", "pinch_pinky", "CUP_GRIP: the big mug's handle"), fj)
    elif reaching:
        g.jobs(("pam", "R", "palm", "PALM: reaching in for it"), fj)
    else:
        g.jobs(fj)
    g.prop(k_, "big mug", mx - 40 * s_, my - 40 * s_, 80 * s_, 40 * s_)
    CA = __import__("sys").modules.get("da_canon_arms"); CA = CA if CA and CA.gem() else None
    if not (CA and (hers or mx <= 120)):
        cu.mug(k_, mx, my, s_ * (1.27 if CA else 1), handle=-1, state="held" if (held_his or hers) else "rest", name="big mug")
    if _gem() and held_his and not CAf:                             # (28 Dec) his fingers on the mug's front
        cu.thumb_on_body(k_, mx, my, s_, 1, 66, dl.MALE)
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(5); c.set_line_cap(1)
    for dx in (-24, 6, 32) if __import__("da_s8").HOT[0] else ():
        c.new_path(); c.move_to(mx + dx, my - 150)
        c.curve_to(mx + dx - 14, my - 175, mx + dx + 14, my - 200, mx + dx, my - 228); c.stroke()
    c.set_line_cap(0)
    gx, gy = mx - cu.HC * s_, my - 15 * s_
    if CA:                                                          # (28 Dec) her canon cells, big: the open palm, then D14
        import da_canon_mug as CM_; col_ = (0.40, 0.27, 0.57)
        if reaching:
            r_ = ease(seg(u_t, 0.10, 0.26))
            CA.big_palm(k_, (gx - 200 * (1 - r_) - 34, gy + 4), -6, 3.4, col_, dl.FEMALE)
        elif hers or mx > -160:
            if u_t >= 0.26:
                CA.big(k_, "pmug", (mx, my), -19, 3.0, col_, dl.FEMALE, base=True, flip=False, kind="unit", mug=ds_MUG(), inside=CM_.COFFEE, gift=None)
    elif reaching:                                                   # her open hand coming in toward the handle
        r_ = ease(seg(u_t, 0.10, 0.26))
        wx, wy = -40 + (gx - 70 - (-40)) * r_, gy - 6
        kit.cut(k_, [(-40, wy - 40), (wx + 6, wy - 24), (wx + 8, wy + 22), (-40, wy + 40)], (0.40, 0.24, 0.50), lw=3)
        hl.draw_lr(k_, "PALM", wx, wy, (1.0, 0.0), 66, dl.FEMALE, 1)
    elif hers:
        sd_ = lr.side(1, (1.0, 0.0))
        cx_, cy_ = hl.contact("CUP_GRIP", "handle")
        wx, wy = gx - 66 * cx_, gy - sd_ * 66 * cy_
        kit.cut(k_, [(-40, wy - 40), (wx + 6, wy - 24), (wx + 8, wy + 22), (-40, wy + 40)], (0.40, 0.24, 0.50), lw=3)
        hl.draw_lr(k_, "CUP_GRIP", wx, wy, (1.0, 0.0), 66, dl.FEMALE, 1)
        cu.thumb_on_handle(k_, mx, my, s_, -1, 66, dl.FEMALE)
    if CAf:                                                         # (29 Dec) Father: A8, his fingers round the mug's body; B3, empty
        import da_canon_father as CF
        CF.reach(k_, *(("body", mx + HIS73[0], my + HIS73[1]) if held_his else ("empty", fx + HIS73[3], my + HIS73[4])), HIS73[2], far=(420, 60))
    if 0.44 <= u_t < 0.66:                                          # the yank's speed lines, toward her side
        c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
        for yy in (-90, -50, -10):
            x0 = max(mx + 90, 140)
            x1 = min(x0 + 120, fx - 105) if _gem() else x0 + 120   # (28 Dec: clear of his open hand)
            if x1 > x0 + 20:
                c.new_path(); c.move_to(x0, my + yy); c.line_to(x1, my + yy); c.stroke()
        c.set_line_cap(0)
    hl.LWS[0] = 1.0
    return surf


def s73_surface(t):
    """7.3 with the tug insert; and (bubbles, 8 Dec) opened on the Client and Pam: v21's crop moved CROP73[0] left, so
    the Client's "Don't lose it." has the wall on his left; it pans back to v21's crop after his line."""
    import da_anim_s7 as S7
    import da_layouts as L
    from da_motion import ease, seg
    keep, keep_crop = S7.s73_insert, L.crop
    if ZOOM73:
        e = 1 - ease(seg(S7.drawn(t), ZOOM73[3], ZOOM73[4]))
        dx, dy, zf = ZOOM73[0] * e, ZOOM73[1] * e, 1 + (ZOOM73[2] - 1) * e
    else:
        dx, dy, zf = CROP73[0] * (1 - ease(seg(S7.drawn(t), CROP73[1], CROP73[2]))), 0, 1.0

    def crop(k, z, cx, cy, draw):
        if (z, cx, cy) == (1.12, 262, 548):
            return keep_crop(k, z * zf, cx + dx, cy + dy, draw)
        return keep_crop(k, z, cx, cy, draw)
    S7.s73_insert, L.crop = s73_insert_tug, crop
    import da_s8 as s8
    final = s8.PLAN_AT                                               # (the plan's place when it has slid over to Pam)
    keep_cod, keep_s73 = s8.client_over_desk, S7.s73_surface

    def client_over_desk(k):
        """(13 Dec audit + 3 cold viewers: "his arm shoots out past the desk, a detached hand") da_s8's Client over the
        desk, his free hand where it ends on the desk (the plan's final place), not following the sliding plan off it."""
        import client_ps as cps
        import client_on3 as co
        px, py, _ = s8.PLAN_AT
        fx = final[0]
        o = cps.cast_client(k, 62, 712 - co.HIP * 0.70, 0.70, look=(1.0, 1.0), targets=[(fx - 190, py + 14), (px - 74, py + 20)],
                            clip_hip=True, hands={1: "point"}, aim=(px - 50, py + 18))
        return {"client": o["head"]}
    if CLIENT73:
        s8.client_over_desk = client_over_desk
    if not MARKS73:
        S7.s73_surface = _s73_nomarks()
    import of_cast as oc                                             # (29 Dec: his lips on "Don't lose it.": they were shut)
    keep_m = oc.MOUTH[0]; oc.MOUTH[0] = "E" if S7.talking("7.3a", t) else keep_m
    try:
        with review_front():                                         # (13 Dec) the throne through the glass: the ticket
            return S7.render_shot("7.3", t)
    finally:
        oc.MOUTH[0] = keep_m
        S7.s73_insert, L.crop = keep, keep_crop
        s8.client_over_desk, S7.s73_surface = keep_cod, keep_s73


CLIENT73 = True                                                      # (13 Dec) his free hand stays on the desk
MARKS73 = False                                                      # (13 Dec) the plan's slide marks: off (they fell on
_S73N = {}                                                           # his shirt: "≡", "a broken arm layer", 3/3)


def _s73_nomarks():
    if "fn" not in _S73N:
        import inspect
        import da_anim_s7 as S7
        src_ = inspect.getsource(S7.s73_surface)
        a = "            if 0.1 < slide < 0.95:                                     # its slide marks"
        assert src_.count(a) == 1
        src_ = src_.replace(a, "            if False and 0.1 < slide < 0.95:")
        ns = vars(S7)                                                # (its own module: render_shot finds it there)
        code = compile(src_, "<s73 split>", "exec")
        ns2 = dict(ns); exec(code, ns2)
        _S73N["fn"] = ns2["s73_surface"]
    return _S73N["fn"]


# ---- 12 Dec (Tomas): two more exchanges, Don and the robot ----------------------------------------------------------------
# 15a 1.1: after the heel insert, the wide held on its 0.6 s drawing (Don at the throne, the robot beside it) for
# "Robots are not allowed." / "It's racism!", then 1.1 runs on as v21 (the foot comes up with the roll)
LEN11H = 3.0
AT11H = {"c1": 0.15, "c2": 1.85}


SHOT11H = ((0.0, (300, 420, 1.3)), (1.75, (270, 480, 1.0)))     # (12 Dec, dynamics) close on Don and the price tag for
                                                                    # his line, then the wide for the robot's (the robot stands
                                                                    # at the set's left edge: no closer shot keeps it whole)
OUTRAGE = (1.85, 2.75)                                              # the robot rocks back on its wheels, two hops


def cam11h(t):
    cam = SHOT11H[0][1]
    for t0, c_ in SHOT11H:
        if t >= t0:
            cam = c_
    return cam


TUG11H = ((0, 0, 0), (.20, 11, .035), (.42, 6, .02), (.70, -9, -.03), (.95, 12, .04), (1.25, 7, .02), (1.60, 12, .035), (1.85, 4, .0),
          (2.05, -4, -.012), (2.35, 5, .02), (2.60, -4, -.012), (2.90, 0, 0), (9, 0, 0))   # (s, slide px, lean): Don hauls, the robot hauls back


def tug11h(t):
    from da_motion import ease
    for (t0, a0, b0), (t1, a1, b1) in zip(TUG11H, TUG11H[1:]):
        if t < t1:
            u = ease((t - t0) / (t1 - t0)); return a0 + (a1 - a0) * u, b0 + (b1 - b0) * u
    return 0.0, 0.0


def s11_hold(t):
    import da_anim_s1 as S1
    import da_s8r as R
    from da_motion import seg
    keep, keep_render = R._robot_v2, R.render
    u = seg(t, *OUTRAGE)
    import da_frame15 as FR
    rock = -(0.012 if FR.ON[0] else 0.09) * math.sin(math.pi * u) if 0 < u < 1 else 0.0   # (30 Dec: 0.09 cut its head at the edge)
    hop = -10 * abs(math.sin(2 * math.pi * 1.25 * (t - OUTRAGE[0]))) if 0 < u < 0.8 else 0.0

    def robot_v2(k, *a, **kw):
        rx, rf = R.ROBOT[0], R.ROBOT[1]
        import da_robot15 as RB
        RB.BASE[0] = k.c.get_matrix()                               # (30 Dec: its gripper stays on the post as it rocks)
        k.c.save(); k.c.translate(rx, rf + hop); k.c.rotate(rock); k.c.translate(-rx, -rf)
        try:
            return keep(k, *a, **kw)
        finally:
            k.c.restore(); RB.BASE[0] = None

    cx, cy, z = cam11h(t)
    import da_frame15 as FR
    n_ = 4 if FR.ON[0] else 2                                       # (29 Dec: drawn bigger for the closer framing)
    keep_roll = R.roll_on_floor

    def roll(k):                                                    # (29 Dec, cold test 2 of 2: "they just stand and hold a chair")
        keep_roll(k)                                                # everything after the floor slides and leans with the haul:
        if FR.ON[0]:                                                # hands and armrests in one piece, the feet skid
            from da_anim_s1 import drawn
            a, b = tug11h(drawn(t)); a = max(a, -1.0) if t > OUTRAGE[0] else a; k.c.transform(cairo.Matrix(1, 0, -b, 1, a + b * R.THRONE[1], 0))

    def render(state, scale=1):
        big, heads = keep_render(state, scale=n_)
        out = cairo.ImageSurface(cairo.FORMAT_RGB24, dl.W, dl.H)
        c = cairo.Context(out)
        c.translate(270, 480); c.scale(z / n_, z / n_); c.translate(-n_ * cx, -n_ * cy)
        c.set_source_surface(big, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
        return out, heads
    R._robot_v2, R.render, R.roll_on_floor = robot_v2, render, roll
    kit.MOUTH[0] = 0.8 if talk("c1", AT11H["c1"], t) else None
    try:
        return S1.s11_surface(0.6)
    finally:
        R._robot_v2, R.render, R.roll_on_floor = keep, keep_render, keep_roll
        kit.MOUTH[0] = None


# 15b 7.4: redrawn, longer: "One clip. Four cents." (runner), Don's "I will kill you!" where "NOT THE CHAIR!" was, the
# robot's "Threat logged." after it; the throne keeps rocking under the haul
LEN74 = 3.95                                                      # (13 Dec: 3.75; "Threat logged." was 1.0 s on screen)
CAM74 = (188, 415, 1.5)                                           # the new frame's centre on v21's frame, and its zoom
PAN74 = (40, 15)                                                  # it pans right with the throne's roll, then part of the way back


def cam74(t):
    """7.4's frame at shot time t: Don is at the left edge when the shot opens and the robot at the right edge when the
    throne has rolled out, so the closer frame follows the roll (smoothly: not the rocking after it)."""
    import da_anim_s7 as S7
    from da_motion import ease, seg
    td = S7.drawn(t)
    return (CAM74[0] + PAN74[0] * ease(seg(td, 0.13, 0.93)) - PAN74[1] * ease(seg(td, 1.07, 1.4)), CAM74[1], CAM74[2])
AT74 = {"run:r3a": 0.10, "s7:7.4g": 0.75, "c3": 1.4, "c4": 2.67}


def s74_talk(t):
    import da_anim_s7 as S7
    import da_motion as dm
    keep_t, keep_r = S7.talking, S7.A.robot_canon
    bob = -3 if (talk("c4", AT74["c4"], t) and int(t * 7.5) % 2) else 0

    def talking(name, t_):
        if name == "7.4":
            return talk("c3", AT74["c3"], S7.drawn(t_))
        return keep_t(name, t_)

    def robot_canon(k_, x, y, *a, **kw):
        return keep_r(k_, x, y + bob, *a, **kw)
    S7.talking, S7.A.robot_canon = talking, robot_canon
    keep_cam = S7.CAMS["7.4"]
    (cx, cy, z), fr = keep_cam                                      # (13 Dec audit: Don's head 70 px, the robot's 45, under
    fx, fy, zf = cam74(t)                                           # 380 px of bare floor) the whole shot 1.5x closer
    S7.CAMS["7.4"] = ((cx + (fx - 270) / z, cy + (fy - 480) / z, z * zf), fr)
    try:
        with review_front(force=True):                               # (13 Dec) v21 drew no tag on it here
            surf = S7.render_shot("7.4", t)
    finally:
        S7.talking, S7.A.robot_canon = keep_t, keep_r
        S7.CAMS["7.4"] = keep_cam
    return dm.shaken(surf, t - S7.HITS["7.4"])


# ---- bubbles' reframes (Tomas 8 Dec, "A. Reframe visus tris" and "A. Atrakinti 8.1") -----------------------------------
REFRAME = {"3.4": (26, 14, 0.90),
           "1.4": (6, 0, 0.85),       # the whole shot 15 % wider: the robot off the button rail, Don whole
           "2.4": (0, 30, 1.0)}       # the whole shot tilted down: "...For you?" right of Pam, over the counter
CROP73 = (-210, 1.72, 1.97)           # world units; the pan back after the Client's line (0.8-1.72), before Father's glance
# (13 Dec audit + 3 cold viewers: the pan left opened on "the left third bare wall", heads 80-90 px) instead: close on the
# Client, Pam and the plan, his line over his head; then out to v21's wide before Father's line
ZOOM73 = (-127, -9, 1.6, 1.72, 2.05)  # world dx, dy, zoom factor; the move back to v21's crop (shot time)
# 8.1: the pull-back as v21 (to 1.8 s), the wide held, a push to Pam for her line, back to the wide, then 9.1 as v21
S81_PUSH = (0.3, 0.65)                # in the hold's time (0 = 8.1's 1.8 s)
S81_BACK = (3.2, 3.6)
S81_LEN = 3.6
S81_LINE = 0.6                        # Pam's "Some take sides. Others take notes." (8.1_B, 2.45 s)
S81_CAM = (286.0, 553.0, 1.6)         # Pam at (150, 520), the bubble right of her, under Father's face, off the rail
S81_BLINKS = ((1.3, 1.57), (2.5, 2.7))   # Father's lids (v21: 2 blinks in the held still)
S81_STILLS = ("/tmp/da_s8_v17_open.png", "/tmp/da_s8_v17_shut.png")


def _s81_stills():
    """S8 v17 at 2x, lids open and shut, drawn by da_roughcut in its own process (its flags would leak into S7)."""
    import subprocess
    if all(os.path.exists(p_) for p_ in S81_STILLS):
        return
    code = ("import sys; sys.path.insert(0, %r); import da_push91 as pu, da_roughcut as R; pu.V[0] = 'v17'; "
            "pu.setup(R.EP); from PIL import ImageChops, Image; import os; a = R._still(False).convert('RGB'); "
            "f = Image.open(os.path.join(R.EP, pu.FILES['v17'][0])).convert('RGB'); "
            "assert ImageChops.difference(a, f).getbbox() is None; a.save(%r); R._still(True).convert('RGB').save(%r)"
            % (HERE, S81_STILLS[0], S81_STILLS[1]))
    subprocess.run([sys.executable, "-c", code], check=True, cwd=HERE)


# (13 Dec) 15b's ending with the throne's ticket: 8.1's pull, the held still and 9.1's push drawn again by
# da_split_end.py (v21's own route, da_roughcut.frames_89, inside review_front()), in two processes
END15B = "/tmp/da_15b_end"
LOW81 = [False]                                                    # opt-in (30 Dec, 15b in two parts): the seat stays down after the clip is gone


def _end_dir():
    import da15_canon_shots as CS
    return END15B + ("_canon" if CANON15[0] else "") + ("_desk" if CS.ON[0] else "") + ("_gem" if _gem() else "") + ("_low_seat" if LOW81[0] else "")


def _gem():
    GH = sys.modules.get("da_gem_hands")
    return bool(GH is not None and GH.ON[0])


def _end15b():
    import subprocess
    d = _end_dir()
    todo = ([] if os.path.exists(os.path.join(d, "push_53.png")) else ["s8r", "rest"]) + \
           ([] if os.path.exists(os.path.join(d, "pam_low_talk_blink.png")) else ["pam"])
    for step in todo:
        subprocess.run([sys.executable, os.path.join(HERE, "da_split_end.py"), step, d] + (["canon"] if CANON15[0] else [])
                       + (["desk"] if __import__("da15_canon_shots").ON[0] else []) + (["gem"] if _gem() else []) + (["low", "seat"] if LOW81[0] else []),
                       check=True, cwd=HERE)


def _end_png(name, t):
    _end15b()
    return cairo.ImageSurface.create_from_png(os.path.join(_end_dir(), "%s_%02d.png" % (name, min(53, int(round(t * 30))))))


def s81_pull(t):
    return _end_png("pull", t)


def s91_push(t):
    return _end_png("push", t)


def s81_cam(u):
    from da_motion import ease, seg
    if LOW81[0]:                                                    # (31 Dec) her line close from its first frame: her face, the plan, her mug
        return 255.0, 639.0, 2.55
    e = ease(seg(u, *S81_PUSH)) * (1 if LOW81[0] else 1 - ease(seg(u, *S81_BACK)))
    cx, cy, z = S81_CAM
    return (270 + (cx - 270) * e, 480 + (cy - 480) * e, z ** e)


PAM81 = (0.32, 0.44)                                              # her mug goes aside (the half-way still between these)


def _env81():
    """8.1's take (as _new_audio trims it) as open/shut per drawing, like talk()."""
    if "pam81" not in _ENV:
        import numpy as np
        import soundfile as sf
        v, sr = sf.read(os.path.join(TAKES, "8.1_B.wav"))
        v = v if v.ndim == 1 else v.mean(1)
        i_ = np.where(np.abs(v) > 0.02 * np.abs(v).max())[0]; v = v[i_[0]:i_[-1]]
        step = int(sr / 15)
        lv = [float(np.sqrt(np.mean(v[j:j + step] ** 2))) for j in range(0, len(v), step)]
        _ENV["pam81"] = [x > 0.18 * max(lv) for x in lv]
    return _ENV["pam81"]


# her line in poses, one a drawing from 0.8 s: in to us on "take sides", held; on "Others take notes" back, and the mug goes up
LEAN81 = ["a0", "a1", "a2", "a3", "a3"] + ["a2"] * 8 + ["a1", "a0", "c1", "c2", "c3", "c4", "c5", "c5"]


def s81_name(u):
    """the still of 8.1's hold at u"""
    shut = any(a_ <= u < b_ for a_, b_ in S81_BLINKS)
    # (13 Dec, Tomas /grill-me: "Pam owns the last line"; the audit gave it to her "about 80 %": the mug at her chin, her
    # mouth still) the mug goes out to her side before the line and comes back after it; her mouth moves with the take
    back = S81_BACK[0] - 0.14
    if u < PAM81[0] or u >= back + 0.12:
        name = "shut.png" if shut else "da_s8_final_v17.png"
    elif u < PAM81[1] or u >= back:
        name = "pam_mid.png"
    else:
        env = _env81(); n_ = int((u - S81_LINE) * 15)
        name = "pam_low%s%s.png" % ("_talk" if (0 <= n_ < len(env) and env[n_] and n_ % 2 == 0) else "", "_blink" if shut else "")
    if LOW81[0] and int(u * 15) >= 4 and not name.startswith("pam_low"):
        name = "pam_low.png"
    if LOW81[0]:                                                    # (31 Dec) her two moves, pose to pose, then still
        k_ = int(u * 15); lv = (LEAN81[k_ - 12] if 12 <= k_ < 12 + len(LEAN81) else "c6" if k_ > 12 else None)
        if lv:
            name = ("pam_low_talk_%s.png" if "_talk" in name else "pam_low_%s.png") % lv
    return name


def s81_hold(u):
    from PIL import Image
    _end15b(); name = s81_name(u)
    if name not in _S81:
        _S81[name] = Image.open(os.path.join(_end_dir(), name)).convert("RGB")
    cx, cy, z = s81_cam(u)
    box = [2 * (cx - 270 / z), 2 * (cy - 480 / z), 2 * (cx + 270 / z), 2 * (cy + 480 / z)]
    _S81_TMP = "/tmp/_s81.png"
    _S81[name].resize((540, 960), Image.LANCZOS, box=box).save(_S81_TMP)
    return cairo.ImageSurface.create_from_png(_S81_TMP)


_S81 = {}


# ---- 15a 2.4 polish (8 Dec: the gift read 1-2/3; at 2.4's size her name can't be read) -----------------------------------
GIFT_INS = (0.45, 0.95)                                            # replaces 2.4's frames there; the line runs on over it


INS_GIFT = (95, 500, 5.4)                                              # where his cuff is, and the scale (28 Dec, D14 whole)
GIFT_H = (-136, -92)                                                # the handle's middle from the mug's base


def ins_gift(t):
    """close: Don's hand (white cuff, navy sleeve from his side) holds the bowed mug out by its body, toward her; PAM on
    its front; it rises a little as he presents it."""
    import hand_lib_v4 as hl
    import da_cups as cu
    import da_hand_gate as g
    from da_motion import ease, seg
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, dl.W, dl.H)
    c = cairo.Context(surf); k_ = kit.Ctx(c, 0)
    c.set_source_rgb(0.91, 0.86, 0.76); c.paint()                    # the counter's wall, soft
    c.set_source_rgb(0.80, 0.74, 0.62); c.rectangle(0, 760, dl.W, 200); c.fill()   # the counter's top edge
    c.set_source_rgb(*INK); c.set_line_width(3); c.move_to(0, 760); c.line_to(dl.W, 760); c.stroke()
    u = ease(seg(t, 0.0, 0.5))
    s_ = 6.8
    # (12 Dec, H1: his fingers hid behind the mug, then over its name) as in the wide: the mug stands on his palm,
    # SAUCER_SUPPORT, the job 2.4 draws; the wrist from his sleeve at the frame's right edge
    w = 120
    wx, wy = 150, 600 - 30 * u                                       # (audit 12 Dec) from the LEFT edge, as in the wide: he
    if not _GEM():
      kit.cut(k_, [(-20, wy - 44), (wx - 4, wy - 40), (wx - 10, wy + 36), (-20, wy + 40)], (0.97, 0.97, 0.95), lw=3)   # stands
    # left of her and offers it to the right; his white shirt sleeve (the navy sleeve and cuff read as someone else's arm)
    hl.LWS[0] = 2.6
    d = (1.0, 0.0)
    P = hl.to_screen("SAUCER_SUPPORT", wx, wy, math.atan2(d[1], d[0]), w, 1, hl.contact("SAUCER_SUPPORT", "saucer"))
    g.jobs(("don", "R", "saucer_hold", "SAUCER_SUPPORT: the gift mug standing on his palm, held out to her"))
    g.prop(k_, "gift mug", P[0] - 40 * s_, P[1] - 40 * s_, 80 * s_, 40 * s_)
    hl.draw_lr(k_, "SAUCER_SUPPORT", wx, wy, d, w, dl.MALE, 1,
               obj=(lambda kk: None) if _GEM() else lambda kk: cu.mug(kk, P[0], P[1] + 9, s_, handle=-1, kind="gift", state="held", name="gift mug"))
    if _GEM():                                                       # (28 Dec) his fist round its handle, the canon's whole arm
        import da_canon_arms as CA
        import da_canon_mug as M, da_set as ds
        z_ = INS_GIFT[2]; wx_, wy_ = INS_GIFT[0] / z_, (INS_GIFT[1] - 30 * u) / z_; c.save(); c.scale(z_, z_)
        M.bent(k_, "mug", False, wx_ - 90, wy_ + 60, (0.97, 0.97, 0.95), dl.MALE, W=(90, -60), E=(90 - 52, -60 + 18), mug=ds.MUG, inside=M.COFFEE, gift=True)
        c.restore()
    hl.LWS[0] = 1.0
    return surf


# ---- the two episodes -----------------------------------------------------------------------------------------------------
V21 = os.path.join(EP, "da_roughcut_v21.mp4")
SCENE0 = {"s1": 0, "s2": 273, "s3": 536, "s4": 904, "s5": 1156, "s6": 1396, "s7": 1764, "end": 2244}


def _shot_frames(mod):
    import importlib
    m = importlib.import_module(mod)
    out, n = {}, 0
    for sid, d in m.SHOTS:
        k = int(round(d * 30)); out[sid] = (n, n + k); n += k
    return out


def src(scene, mod, first, last=None):
    """('src', a, b): v21's frames a..b (picture and its mix) from shot first to shot last of a scene."""
    fr = _shot_frames(mod)
    a = SCENE0[scene] + fr[first][0]
    b = SCENE0[scene] + fr[last or first][1]
    return ("src", a, b, "%s %s-%s" % (scene, first, last or first))


BUBBLES = [True]                                                    # 8 Dec (Tomas: "bubles pagal canon")
V81 = (2063, 2190)                                                  # v21's 8.1 and 9.1 first frames (measured on its frames)
TRIM21, TRIM42, TRIM43 = 15, 9, 9     # frames: 2.1's still tail, 4.2's held end, 4.3's still start (13 Dec /grill-me: only
TRIM22 = 0.40                         # trims inside shots); 2.2's tail after "An expense."; 5.2's fumble before the sip
CUT52 = 0.60


def trim(seg_, head=0, tail=0):
    return (seg_[0], seg_[1] + head, seg_[2] - tail, seg_[3])


LEN66B = 0.9                          # (13 Dec: 0.6; the lines after it move with it, da_split_bubbles.windows)
EPISODES = {
    "15a": [
        ("new", "0.0", 0.6, "ins_52e", [(0.0, "swishes", 0.3), (0.35, "thk", 1.0)], {}),   # (12 Dec audit: 0.45 s of
        # silence sat on the seam; the leg's swish runs from frame 0)
        ("new", "1.1h", LEN11H, "s11_hold", [], AT11H),
        ("src", 18, src("s1", "da_anim_s1", "1.1", "1.3")[2], "s1 1.1 from 0.6 s - 1.3"),
        src("s1", "da_anim_s1", "1.3b"),
        ("new", "1.4", LEN14, "s14_surface", [(0.10, "clatter", 0.0)], AT14),        # (its clatter is in v21's 1.4: below)
        src("s1", "da_anim_s1", "1.5"),
        trim(src("s2", "da_anim_s2", "2.1"), tail=TRIM21),
        ("new", "2.2", 3.28 - TRIM22, "s22_surface", [(1.55, "clack", 1.0)], AT22),
        ("new", "2.4", LEN24, "s24_cast", [(1.4 + 0.47 * 0.57, "shatter", 1.0)], AT24),
        ("re", "3.1", src("s3", "da_anim_s3", "3.1"), "s31_surface"),
        src("s3", "da_anim_s3", "3.2"),
        ("re", "3.2b", src("s3", "da_anim_s3", "3.2b"), "s32b_surface"),
        ("re", "3.3", src("s3", "da_anim_s3", "3.3"), "s33_surface"),
        src("s3", "da_anim_s3", "3.3r"),
        ("new", "3.4", LEN34C, "s34_cast", [(0.12, "quiet steps", 0.6), (0.3, "skid", 0.5), (2.3 + 0.27 - CUT34[1], "skid", 0.6),
                                            (4.25 - CUT34[1], "needles", 0.4)], {"a8": AT34["a8"] - CUT34[1], "mom": 3.9 - CUT34[1]}),
        ("re", "4.1", src("s4", "da_anim_s4", "4.1"), "s41_surface"),      # (13 Dec: redrawn for his elbow)
        ("re", "5.1", src("s4", "da_anim_s4", "5.1"), "s51_surface"),
        trim(src("s4", "da_anim_s4", "4.2"), tail=TRIM42), trim(src("s4", "da_anim_s4", "4.3"), head=TRIM43),
        ("new", "5.2", LEN52 - CUT52, "s52_surface", [(0.05, "cup clink", 0.5), (1.35 - CUT52, "slurp", 0.6), (2.0 - CUT52, "cup clink", 0.5),
                                                      (2.6 - CUT52, "cup clink", 0.5), (WHIP52[0] - CUT52, "swishes", 0.5)],
         {"a9": AT52["a9"] - CUT52}),
    ],
    "15b": [
        ("new", "0.1", 0.56, "s01a_surface", [(0.0, "casters squeak", 0.5), (0.42, "tik", 0.8)], {}),
        ("new", "0.1b", 0.6, "ins_01b", [(0.0, "skid", 0.9), (0.36, "border beep", 0.9)], {}),
        ("new", "0.1c", LEN01 - 0.9, "s01c_surface", [(0.1, "casters squeak", 0.6)],
         {k_: v - 0.9 for k_, v in AT01.items()}),
        ("new", "5.4", LEN54, "s54_talk", [(0.0, "swishes", 0.7)], AT54),     # (13 Dec: v21's 2.6 s shot, with the exchange)
        *[("re", sid_, src("s6", "da_anim_s6", sid_), "s6_shot:" + sid_) for sid_ in ("6.1", "6.2", "6.3")],   # (13 Dec:
                                                                     # redrawn for the hands canon, da_canon15; v21 sound)
        ("new", "6.4", 2.23, "s64_surface", [], AT64),
        ("new", "6.4m", LEN64M, "s64m_surface", [], {}),                        # (13 Dec: Mom's button)
        *[("re", sid_, src("s6", "da_anim_s6", sid_), "s6_shot:" + sid_) for sid_ in ("6.5", "6.6")],
        ("new", "6.6b", LEN66B, "s66b_surface", [], {}),              # (13 Dec audit: at 0.5 s her name on his mug went unread)
        *[("re", sid_, src("s6", "da_anim_s6", sid_), "s6_shot:" + sid_) for sid_ in ("6.7", "6.8", "6.8b")],
        ("re", "7.2", src("s7", "da_anim_s7", "7.2"), "s72_surface"),   # (13 Dec: Don's bow at his belt, v21 sound)
        ("re", "7.3", src("s7", "da_anim_s7", "7.3"), "s73_surface"),
        ("new", "7.4", LEN74, "s74_talk", [(0.13, "casters", 0.28), (1.07, "squeaks of the tug", 0.32),
                                           (1.9, "tug's squeak", 0.28)], AT74),
        ("new", "8.1", 1.8, "s81_pull", [(0.2, "squeaks of the tug", 0.14), (1.0, "pen", 0.2)], {}),   # (13 Dec: drawn again
        ("new", "8.1h", S81_LEN, "s81_hold", [], {"pam81": S81_LINE}),                                  # with the ticket)
        ("re", "9.1", ("src", V81[1], SCENE0["end"], "9.1"), "s91_push"),
    ],
}
CAM_OF = {"1.4": "1.4", "2.4": "2.4", "3.4": "3.4"}


CAMS6 = {"6.2": (557.0035992801439, 785.5946010797841, 1.667)}     # da_anim_s6.build's own camera for 6.2 (13 Dec)
CANON15 = [False]                                                   # (13 Dec, Tomas "A": the hands canon, da_canon15)
EPISODES.update(__import__("da_parts15").episodes(EPISODES["15a"]))         # (30 Dec, Tomas: 15a in two parts)
GATE_AS = {"0.2": "3.4", "0.1t": "3.4"}                                                    # the new shot stands in 3.4's place
CANON_EPS = ("15a", "15a1", "15a2", "15b")                                                # (15b now; 15a right after)


def _setup():
    _setup0()
    if CANON15[0]:
        import da_canon15
        da_canon15.setup()
        import da_gem_hands as GH                                   # (28 Dec, Tomas: the hands canon) the painted hands
        GH.install(); GH.ON[0] = True; GH.staging()
        __import__("da_canon_arms").install()                      # (from zero: the canon's whole arms, one by one)


_SRC_CAMS = []


def _src_frames(a, b):
    """v21's own shots drawn again, not copied out of its video (28 Dec: their hands change too): (sid, i, draw) a frame."""
    import importlib
    from da_motion import camera_of, shaken
    mods = {k: importlib.import_module(m) for k, m in (("s1", "da_anim_s1"), ("s2", "da_anim_s2"), ("s3", "da_anim_s3"), ("s4", "da_anim_s4"))}
    if not _SRC_CAMS:
        for k, sids in (("s1", ("1.2", "1.3", "1.3c", "1.3b", "1.5")), ("s2", ("2.1",)), ("s4", ("4.1", "5.1", "4.2", "4.2b", "4.3"))):
            for sid in sids:
                mods[k].CAMS[sid] = camera_of(sid)
        _SRC_CAMS.append(1)
    out = []
    for n in range(a, b):
        for v, k in sorted(((v, k) for k, v in SCENE0.items() if k in mods), reverse=True):
            hit = [(sid, n - v - p) for sid, (p, q) in _shot_frames(MOD_OF[k]).items() if p <= n - v < q] if n >= v else []
            if hit:
                sid, i = hit[0]; M = mods[k]

                def draw(M=M, sid=sid, i=i):
                    su = M.render_shot(sid, i / 30.0); H = getattr(M, "HITS", {})
                    return shaken(su, i / 30.0 - H[sid]) if sid in H else su
                out.append((sid, i, draw)); break
    assert len(out) == b - a, (a, b, len(out))
    return out


MOD_OF = {"s1": "da_anim_s1", "s2": "da_anim_s2", "s3": "da_anim_s3", "s4": "da_anim_s4"}


def _setup0():
    import da_anim_s1 as A
    import da_cups as cu
    import da_hand_gate as g
    import hands_v4 as hv
    import da_arms
    from da_motion import camera_of
    import da_anim_s1 as S1
    import da_anim_s5 as S5
    import da_anim_s6 as S6
    da_arms.setup(); hv.enable(); g.install(); cu.install(); A._SETUP.append(1)
    g.ARM_RULES[0] = True; dl.ELBOW_RULE[0] = True; dl.ELBOW_OUT[0] = True
    S1.CAMS["1.4"] = camera_of("1.4")
    for sid in ("2.4", "3.4"):
        _CAM[sid] = camera_of(sid)
    for sid, (dx, dy, zf) in REFRAME.items():                       # (the bubbles' walls: a whole shot reframed)
        cams = S1.CAMS if sid == "1.4" else _CAM
        (cx, cy, z), fr = cams[sid]
        cams[sid] = ((cx + dx, cy + dy, z * zf), fr)
    import da_anim_s3 as S3
    import da_anim_s7 as S7
    for sid in ("3.1", "3.2", "3.3"):
        S3.CAMS[sid] = camera_of(sid)
    (cx, cy, z), fr = S3.CAMS["3.3"]                                 # (12 Dec) 3.3 a little wider and left: her saucer, now
    S3.CAMS["3.3"] = ((cx + CAM33[0], cy + CAM33[1], z * CAM33[2]), fr)   # held out at her waist, whole in the frame
    S7.PAM_TAKES[0] = True; __import__("da_s8").PAM_V4[0] = True
    S7.CAMS["7.4"] = camera_of("7.4")                               # (12 Dec: 7.4 redrawn for "I will kill you!")
    for sid in ("5.3", "5.4"):
        S5.CAMS[sid] = camera_of(sid)
    for sid, _ in S6.SHOTS:
        if sid not in ("6.3",):
            S6.CAMS[sid] = camera_of(sid)


LEAN_TALK = 0.045                                                   # radians about his feet, eased over each of his lines
PUSH = {"s14_surface": "1.4", "s24_cast": "2.4", "s34_cast": "3.4"}   # (12 Dec, dynamics) a slow push over the whole shot
PUSH_Z = 0.045                                                      # +4.5 % by the shot's end


def push_len(sid):
    return {"1.4": LEN14, "2.4": LEN24, "3.4": LEN34C}[sid]


def push_cam(sid, t):
    """(base camera, this frame's camera) for a pushed shot."""
    import da_anim_s1 as S1
    cams = S1.CAMS if sid == "1.4" else _CAM
    (cx, cy, z), fr = cams[sid]
    f = 1 + PUSH_Z * min(1.0, max(0.0, t / push_len(sid)))
    sx, sy = PUSH_FOCUS.get(sid, (270, 480))                        # the screen point that stays put
    wx, wy = (sx - 270) / z + cx, (sy - 480) / z + cy
    z2 = z * f
    return (cx, cy, z), (wx - (sx - 270) / z2, wy - (sy - 480) / z2, z2)


PUSH_FOCUS = {"3.4": (260, 280)}                                    # 3.4: between Don's and Mom's heads (his box is overhead,
                                                                    # under the title bar: a push about the centre lifted it out)


def _draw_new(name, t):
    if name in PUSH and not (name == "s24_cast" and GIFT_INS[0] <= t < GIFT_INS[1]):
        import da_anim_s1 as S1
        sid = PUSH[name]
        cams = S1.CAMS if sid == "1.4" else _CAM
        keep = cams[sid]
        cams[sid] = (push_cam(sid, t)[1], keep[1])
        try:
            return _draw_new0(name, t)
        finally:
            cams[sid] = keep
    return _draw_new0(name, t)


def _draw_new0(name, t):
    from da_motion import frame as mframe, camera_of
    import da15_canon_shots as CS
    if CS.ON[0] and not CS.IN[0] and name in CS.MAP:                 # (13 Dec) 15b's shots on the hands canon: the approved
        CS.IN[0] = True                                              # stills' drawers (they call back here for the v21 shot)
        try:
            return getattr(CS, CS.MAP[name])(t)
        finally:
            CS.IN[0] = False
    if name.startswith("s6_shot:"):                                  # (13 Dec) a v21 scene-6 shot drawn by its own scene file
        import da_anim_s6 as S6
        sid = name.split(":", 1)[1]
        keep = S6.CAMS.get(sid)
        if sid in CAMS6:                                             # (camera_of gives another camera after this file's
            S6.CAMS[sid] = (CAMS6[sid], keep[1])                     # _setup: the scene build's own, measured)
        try:
            surf = S6.render_shot(sid, t)
        finally:
            if keep is not None:
                S6.CAMS[sid] = keep
        if sid in getattr(S6, "HITS", {}):
            surf = __import__("da_motion").shaken(surf, t - S6.HITS[sid])
        return surf
    fn = globals()[name]
    if name == "s24_cast" and GIFT_INS[0] <= t < GIFT_INS[1]:
        return ins_gift(t - GIFT_INS[0])
    if name in ("s24_cast", "s34_cast"):
        sid = "2.4" if name == "s24_cast" else "3.4"
        cam = _CAM[sid]                                              # (set in _setup: camera_of renders a layout)
        return mframe(fn(t), cam[0], tag=True, clips=25)
    if name in ("ins_52e", "ins_01b"):
        return frame(fn, t, 1)
    return fn(t)


_CAM = {}


def _fx(word):
    import da_animatic as AN
    RK = __import__("da_rake15")
    if word in RK.FX:
        return RK.FX[word]()
    if word == "boing":
        return __import__("da_beat15").boing()
    return dict(AN.FX)[word]()


def _new_audio(dur, cues, at, sr=48000):
    import numpy as np
    import soundfile as sf
    import da_animatic as AN
    n = int(round(dur * 30)) * sr // 30
    m = 0.0012 / 0.0045 * 0.004 * AN._lp(AN._noise(dur + 0.2), 200)[:n]
    for t0, word, gain in cues:
        if gain <= 0:
            continue
        w = np.asarray(_fx(word), dtype=np.float64)
        i = int(t0 * sr)
        w = 0.45 * gain * w / (np.max(np.abs(w)) + 1e-9)
        m[i:i + len(w)] += w[:max(0, n - i)]
    for lid, t0 in at.items():
        if lid == "mom":                                            # v21's own take, as da_anim_s3 plays it
            import da_anim_s3 as S3
            _, _, v, _ = S3.env("3.4")
        elif lid.startswith("s3:"):                                  # a v21 take of scene 3 at the start given here
            import da_anim_s3 as S3
            _, _, v, _ = S3.env(lid[3:])
        elif lid.startswith("s7:"):                                  # a v21 take as da_anim_s7 plays it (its own start)
            import da_anim_s7 as S7
            t0, _, v, _ = S7.env(lid[3:])                            # (placed at its own start, as v21)
        elif lid.startswith("run:"):                                 # a da_runner take at its own gain
            import da_runner as RN
            inf = RN._info()[lid[4:]]
            v, _ = sf.read(os.path.join(TAKES, "%s_%s.wav" % (lid[4:], inf["who"])))
            v = v if v.ndim == 1 else v.mean(1)
            v = 0.6 * inf["gain"] * v
            i = int(t0 * sr); m[i:i + len(v)] += v[:max(0, n - i)]
            continue
        elif lid == "pam81":                                        # 8.1's take as da_roughcut played it (trimmed)
            v, _ = sf.read(os.path.join(TAKES, "8.1_B.wav"))
            v = v if v.ndim == 1 else v.mean(1)
            i_ = np.where(np.abs(v) > 0.02 * np.abs(v).max())[0]; v = v[i_[0]:i_[-1]]
        else:
            v, _ = sf.read(take_path(lid))
            v = v if v.ndim == 1 else v.mean(1)
        v = 0.6 * v / (np.max(np.abs(v)) + 1e-9)
        i = int(t0 * sr)
        m[i:i + len(v)] += v[:max(0, n - i)]
    return m


UNDRAWN = ("THUMB", "VESSEL", "POLE", "STRAIGHT")                    # these four read the code's hands and arms


def _painted(found):
    """(29 Dec) under the canon the people's hands are painted and the code's are not drawn: the four rules that read the
    code's arms go, da_canon_arms.check_elbows() reads the painted ones; every other rule stays"""
    import da_canon_arms as CA
    return [f for f in found if not f.startswith(UNDRAWN)] + ["ELBOW painted " + f for f in CA.check_elbows()]


CLOSER = ("15a", "15a1", "15a2")                       # (30 Dec, Tomas) the closer framing, the library faces, Don behind the glass


def _closer(ep):
    """da_frame15, da_faces15, da_glass15 for the episodes in CLOSER; installed last, OFF for the others"""
    import da_faces15 as F5
    import da_frame15 as FR
    import da_glass15 as GL
    on = ep in CLOSER
    if on:
        FR.install(dl.sbv); F5.install(); GL.install(); __import__("da_robot15").install(); __import__("da_tag15").install(); __import__("da_pour15").install()
    FR.ON[0] = F5.ON[0] = GL.ON[0] = on
    if on or "da_pour15" in __import__("sys").modules:
        __import__("da_pour15").ON[0] = on
    __import__("da_beat15").tables(ep == "15a2")
    GL.LOOP[0] = GL.RIDE[0] = __import__("da_tag15").ON[0] = ep == "15a1"
    return FR


def build(ep, tag="v1"):
    import subprocess
    import numpy as np
    import da_hand_gate as g
    from da_layouts import ds
    CANON15[0] = ep in CANON_EPS
    __import__("da15_canon_shots").ON[0] = ep in CANON_EPS
    _setup()
    if ep in CANON_EPS:
        __import__("da15_canon_shots").prepare()                       # (setup passes before the first frame's gate reset)
    FR = _closer(ep)
    tmp = "/tmp/da_split_%s" % ep
    os.makedirs(tmp, exist_ok=True)
    for f_ in os.listdir(tmp):
        os.remove(os.path.join(tmp, f_))
    sr = 48000
    a21 = np.fromfile(_v21_audio(), dtype=np.float32).astype(np.float64)
    pics, aud, marks, faults = [], [], [], []
    n = 0
    for seg_ in EPISODES[ep]:
        marks.append((n, seg_[3] if seg_[0] == "src" else seg_[1]))
        if seg_[0] in ("src", "pic"):
            s_ = seg_ if seg_[0] == "src" else seg_[2]
            a, b = s_[1], s_[2]
            if CANON15[0]:                                          # (28 Dec) drawn again with the painted hands
                import da_canon15 as C15
                import da_gem_hands as GH
                for j_, (sid_, i_, dr_) in enumerate(_src_frames(a, b)):
                    dl.ELBOW_OUT[0] = sid_[:2] in ("2.", "3.")
                    with ds.no_badges(), dl.don_legs(), dl.sofia_lib_hands(), dl.face_guard(), C15.shot(sid_):
                        def again():
                            g.reset(); C15.cut(sid_, i_); GH.frame(sid_); del C15.FUNC[:]
                        again(); FR.AGAIN[0] = again
                        FR.draw(marks[-1][1], j_, dr_).write_to_png(os.path.join(tmp, "%05d.png" % n)); n += 1
                    faults += ["%s %.2fs  %s" % (sid_, i_ / 30.0, f) for f in GH.check() + _painted([])]
                    del C15.FUNC[:]
            else:
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V21, "-vf", "select='between(n\\,%d\\,%d)',setpts=N/FRAME_RATE/TB" % (a, b - 1),
                                "-vsync", "0", os.path.join(tmp, "src_%05d_%%04d.png" % n)], check=True)
                got = sorted(f_ for f_ in os.listdir(tmp) if f_.startswith("src_%05d_" % n))
                for f_ in got:
                    os.rename(os.path.join(tmp, f_), os.path.join(tmp, "%05d.png" % n)); n += 1
                assert len(got) == b - a, (seg_, len(got))
            if seg_[0] == "src":
                aud.append(a21[a * sr // 30:b * sr // 30] * 10 ** (_db(ep, seg_[3]) / 20))
            else:
                aud.append(_new_audio((b - a) / 30.0, seg_[3], {}))
            continue
        if seg_[0] == "re":                                          # a v21 shot redrawn (her name on the mug), its sound kept
            _, sid, s_, fn = seg_
            dur, cues, at = (s_[2] - s_[1]) / 30.0, [], {}
        else:
            _, sid, dur, fn, cues, at = seg_
        dl.ELBOW_OUT[0] = sid[:2] in ("2.", "3.")                   # (as v21: the elbow-out rule only in scenes 2 and 3)
        import da_cups as cu_
        cu_.LABEL[0] = "PAM" if sid in LABELLED else None
        import da_canon15 as C15
        with ds.no_badges(), dl.don_legs(), dl.sofia_lib_hands(), dl.face_guard(), C15.shot(GATE_AS.get(sid, sid)):
            for i in range(int(round(dur * 30))):
                def again():
                    g.reset(); del C15.FUNC[:]
                    C15.cut(GATE_AS.get(sid, sid), i)
                    if CANON15[0]:
                        __import__("da_gem_hands").frame(GATE_AS.get(sid, sid))
                    if fn.startswith("ins_"):
                        g.nohands()                                # (a foot insert: no hand in it)
                again(); FR.AGAIN[0] = again
                surf = FR.draw(sid, i, lambda: _draw_new(fn, i / 30.0))
                if i % 2 == 0 and sid not in NOGATE and not (sid in OFFHANDS and i / 30.0 >= OFFHANDS[sid]):
                    found = g.check()
                    if CANON15[0]:                                  # (13 Dec: the canon's FUNC in place of the name count)
                        found = _painted(__import__("da_canon15").faults(found))
                        found += __import__("da_gem_hands").check()
                    faults += ["%s %.2fs  %s" % (sid, i / 30.0, f) for f in found]
                elif CANON15[0]:
                    del __import__("da_canon15").FUNC[:]
                if FR.size(surf)[0] != 540:                         # (S8r and the insert draw at 1x already)
                    raise SystemExit("%s: %dx%d" % (sid, surf.get_width(), surf.get_height()))
                surf.write_to_png(os.path.join(tmp, "%05d.png" % n)); n += 1
        cu_.LABEL[0] = None
        if seg_[0] == "re":
            aud.append(a21[s_[1] * sr // 30:s_[2] * sr // 30]) if not _db(ep, seg_[1]) else aud.append(a21[s_[1] * sr // 30:s_[2] * sr // 30] * 10 ** (_db(ep, seg_[1]) / 20))
            continue
        a = _new_audio(dur, cues, at)
        if sid == "4.1" and __import__("da_beat15").ON[0]:          # (30 Dec) its own sound, longer by the last look
            a = __import__("da_beat15").sound41(a21, sr)
        if sid == "1.4":                                            # v21's 1.4 sound (the clatter, the pincer) under the hold
            a0, b0 = SCENE0["s1"] + _shot_frames("da_anim_s1")["1.4"][0], SCENE0["s1"] + _shot_frames("da_anim_s1")["1.4"][1]
            o = a21[a0 * sr // 30:b0 * sr // 30]
            a[:len(o)] += o
        aud.append(a)
    if faults:
        print("HAND GATE FAIL: %d" % len(faults))
        for f in sorted(set(x.split("  ", 1)[1][:90] for x in faults))[:12]:
            print("  " + f)
        raise SystemExit(1)
    print("hand gate: PASS on the new shots")
    if BUBBLES[0]:                                                  # (8 Dec: the lines as canon bubbles)
        import da_split_bubbles as B
        bf = B.overlay(ep, marks, n)
        if bf:
            print("BUBBLE GATE FAIL: %d" % len(bf))
            for f in bf[:12]:
                print("  " + f)
            raise SystemExit(1)
        print("bubble gate: PASS on every frame")
    m = np.concatenate(aud)[: n * sr // 30]
    m = np.pad(m, (0, max(0, n * sr // 30 - len(m))))
    k_ = 480                                                        # the seam: the tail eases into the head (no click)
    m[-k_:] = m[-k_:] * np.linspace(1, 0.5, k_) + m[:k_] * np.linspace(0, 0.5, k_)
    n, m, marks = __import__("da_beat15").trim(ep, tmp, n, m, marks)          # (30 Dec) the pauses out, after the gates
    raw = os.path.join(tmp, "mix.f32"); m.astype(np.float32).tofile(raw)
    out = os.path.join(EP, "da_%s_%s.mp4" % (ep, tag))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(tmp, "%05d.png"),
                    "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", raw, "-map", "0:v", "-map", "1:a",
                    "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                    "-af", "loudnorm=I=-15:TP=-2:LRA=11,alimiter=limit=0.82:level=false", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-shortest", out],
                   check=True)
    print("wrote %s: %d frames, %.2f s" % (out, n, n / 30.0))
    for a, lab in marks:
        print("  %6.2f  %s" % (a / 30.0, lab))
    return out


def _db(ep, lab):
    B15 = __import__("da_beat15")
    return B15.GAIN.get(lab, 0.0) if B15.ON[0] else 0.0


def _v21_audio():
    p = "/tmp/v21.f32"
    if not os.path.exists(p):
        import subprocess
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V21, "-vn", "-ac", "1", "-ar", "48000", "-f", "f32le", p], check=True)
    return p


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in EPISODES:
        build(sys.argv[1], *sys.argv[2:])
    else:
        stills()
