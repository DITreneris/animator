"""v2 (mf_yank_v1.py = v1, kept), after the timing review: taut at 0.80 and held 0.25 s with a strain tremble;
the release takes 3 frames (1.05-1.15) into the overshoot, held 2 frames; the cap launches on the release and lands
with a tap at 1.65; the body thud at 1.50; Pam's glasses at 2.0, her look at 2.4; 2.9 s in all.
Mandatory Fun, the yank motion test (shot 11, wide and locked), about 3.4 s at 540x960 for engine_v.py.
Beats at real timing: Sofia walks out left (0.0-1.6); Don lunges after her (0.35-0.85); the chain goes taut, a
held frame with a twang (0.85-1.0); he snaps back with an overshoot, a two-frame shake, the cap pops up (1.0-1.3);
he drops into his chair (1.3-1.6), the cap lands back crooked (1.75); his slump; Pam straightens her glasses
(2.3) and looks at him, shy (2.8). Silent apart from temporary effects (sound_mf_yank.py)."""
import math
import kit
from kit import INK, W, H
import mf_set as ms
import sofia_mf as sm
import don_mf as dm
import pam_mf as pm
import robot_mf as rm
import props_mf as pr

DURATION = 2.9
RAW_T = 0.0
CAM = (612, 486, 0.95)
X = ms.POS
SEAT = ms.FEET + ms.SEAT_DROP
PAM_ARM = pm.ik(-1, -34, pm.BT + 52) + (8, 0)
STAND = (-8, 0, 8, 0)
CHAIN_L = 205                       # world units of chain between the two cuffs: taut at this distance
CUFF_CANON = [False]                # v5 (Tomas 11 Dec): the cuffs on the rigs' own wrists (mf_cuffs, canon cuffed_wrist)
PAM_CUFF = pm.ik(-1, -70, ms.TABLE_TOP + 8 - SEAT)  # her cuffed (screen-left) hand on the table, toward Don


def clamp(v, a=0.0, b=1.0):
    return max(a, min(b, v))


def ease(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


def blend(p, q, u):
    return tuple(lerp(a, b, u) for a, b in zip(p, q))


def don_state(t):
    """x, feet, lean, pose, face, cap (True or a flying offset)."""
    if t < 0.30:
        return X["don"], ms.FEET, 0.0, STAND, "pout", True
    if t < 0.80:                                            # the lunge
        u = ease((t - 0.30) / 0.5)
        return lerp(X["don"], X["don"] - 70, u), ms.FEET, lerp(0, -20, u), blend(STAND, dm.POSE_LUNGE, u), "hero", True
    if t < 1.05:                                            # taut, held 0.25 s, straining (a small tremble)
        tr = 1.5 * math.sin(t * 90)
        return X["don"] - 70 + tr, ms.FEET, -20.0 + tr * 0.4, dm.POSE_LUNGE, "snap", True
    if t < 1.15:                                            # the release: 3 frames to the overshoot
        u = (t - 1.05) / 0.10
        cap = (lerp(0, 18, u), -lerp(0, 60, u), lerp(-4, 120, u))
        return lerp(X["don"] - 70, X["don"] + 10, u), lerp(ms.FEET, ms.FEET + 24, u), lerp(-20, 14, u), \
            blend(dm.POSE_LUNGE, dm.POSE_SNAP, u), "snap", cap
    if t < 1.20:                                            # overshoot held 2 frames, cap still rising
        v = (t - 1.15) / 0.5
        cap = (18 + 30 * v, -60 - 120 * math.sin(v * math.pi), 120 + 400 * v)
        return X["don"] + 10, ms.FEET + 24, 14.0, dm.POSE_SNAP, "snap", cap
    if t < 1.65:                                            # drops into the chair (lands 1.50); cap comes down
        u = ease((t - 1.20) / 0.30)
        v = (t - 1.15) / 0.5
        cap = (18 + 30 * v - 40 * max(0, v - 0.6), -60 - 120 * math.sin(min(v, 1) * math.pi), 120 + 400 * v)
        return lerp(X["don"] + 10, X["don"], u), lerp(ms.FEET + 24, SEAT - 20, u), lerp(14, 0, u), \
            blend(dm.POSE_SNAP, STAND, u), "snap" if t < 1.4 else "collapse", cap
    return X["don"], SEAT - 20, 0.0, STAND, "collapse", (10, -8, -14)


def frame(k, t, tl):
    if YANK_V6[0]:
        return frame_v6(k, t, tl)
    c = k.c
    T = RAW_T
    c.save()
    push = 1 + 0.03 * (tl / DURATION)                       # undo the engine's slow push: this shot is locked
    c.translate(W / 2, H / 2); c.scale(1 / push, 1 / push); c.translate(-W / 2, -H / 2)
    sh = 0.0
    if 1.05 <= T < 1.12:
        sh = 9 if int(T * 30) % 2 == 0 else -9
    c.translate(0, sh)
    ms.with_cam(c, CAM)
    ms.set_dressing(k, door_open=0.6)
    for key in ("sofia", "pam"):
        ms.chair_back(k, X[key], seed=130)
    if t < 0.2:
        ms.chair_back(k, X["don"], seed=130)
    # Sofia: up and out, notebook at her chest
    sx = lerp(X["sofia"] - 20, X["door"] + 40, ease(t / 1.6))
    if t < 1.75:
        sm.sofia(k, sx, ms.FEET, 1.0, "walk", "neutral", look=(-0.9, 0), step=(t * 1.6) % 1.0, carry=True, seed=99)
    # Pam: anchored in her seat; her arm jerks at the taut frame; then the glasses, then the look
    jerk = 6 if 0.80 <= t < 1.05 else 0
    if t < 2.0:
        pf, pose, kw = "neutral", PAM_ARM, dict(look=(-1, 0))
    elif t < 2.4:
        pf, pose, kw = "avert", PAM_ARM[:2] + pm.POSE_GLASSES[2:], dict(glasses="up", finger="bridge")
    else:
        pf, pose, kw = "dinner", PAM_ARM, dict(glasses="up")
    o_p = {}
    if CUFF_CANON[0]:
        return _frame_v5(k, t, c, jerk, pose, pf, kw)
    ms.seated(k, lambda: o_p.update(pm.pam(k, X["pam"] - jerk, SEAT, 1.0, pose, pf, seed=96, **kw)))
    rm.robot(k, X["robot"], ms.FEET_BACK, 1.0, "stand", "eager", seed=97)
    # Don
    dx, dfeet, lean, pose, face, cap = don_state(t)
    if t >= 0.2 and dfeet < ms.FEET + 31:
        ms.chair_back(k, X["don"], seed=130)
    head_cap = cap if (cap is True or abs(cap[1]) < 20) else False
    c.save(); c.rectangle(-4000, -4000, 9000, 4000 + ms.FEET + 14); c.clip()   # nothing below the table's foot
    d = dm.don(k, dx, dfeet, 1.0, pose, face, lean=lean, look=(-1, 0) if t < 1.0 else (0, 0.4), cuff="R",
               belt_cuffs_on=False, cap=head_cap, seed=98)
    c.restore()
    if cap is not True and head_cap is False:              # the cap in flight, in the head's frame
        hx, hy = d["head"]
        dm.police_cap(k, hx + cap[0], hy - 70 + cap[1], 1.0, cap[2], seed=5)
    if 1.75 <= t:                                          # it landed crooked: drawn by don() via cap tuple
        pass
    ms.table(k)
    # Pam's cuffed wrist on the table and the chain to Don's cuff
    px_, py_ = X["pam"] - 52 - jerk, ms.TABLE_TOP - 2
    kit.ellipse(k, px_ - 8, py_, 9, 9, pm.SKIN, 7, shadow=False, lw=2)
    pc = pr.cuff(k, px_ + 6, py_ - 1, 1.0, math.pi / 2, loop_side=1)
    dc = d["cuff"]
    dist = math.hypot(pc[0] - dc[0], pc[1] - dc[1])
    sag = clamp((CHAIN_L - dist) / CHAIN_L, 0, 1) * 0.55
    pr.chain(k, dc[0], dc[1], pc[0], pc[1], 1.0, sag=sag)
    if 0.80 <= t < 1.05:                                   # the twang
        mx, my = (dc[0] + pc[0]) / 2, (dc[1] + pc[1]) / 2
        c.set_source_rgb(*INK); c.set_line_width(3); c.set_line_cap(1)
        for j in range(3):
            c.move_to(mx - 20 + j * 18, my - 22); c.line_to(mx - 12 + j * 18, my - 34); c.stroke()
    if 0.30 <= t < 0.75:                                   # lunge speed lines behind him
        c.set_source_rgba(0.35, 0.40, 0.50, 0.8); c.set_line_width(3)
        for j in range(3):
            c.move_to(dx + 60, 420 + j * 40); c.line_to(dx + 110, 420 + j * 40); c.stroke()
    c.restore()


def _frame_v5(k, t, c, jerk, pose, pf, kw):
    """v5: Pam's own screen-left hand on the table, Don's own right hand, each with the canon's cuff; the chain of
    fixed length (taut at CHAIN_L) behind the hands; no hand-drawn skin ball. Everything else as v4."""
    import mf_cuffs as mc
    pose = PAM_CUFF + tuple(pose[2:])
    dx, dfeet, lean, dpose, face, cap = don_state(t)
    head_cap = cap if (cap is True or abs(cap[1]) < 20) else False
    don_hand = "fist" if 0.30 <= t < 1.20 else "quiet"            # the canon's hands: a fist while he pulls

    def draw_pam(k_):
        with mc.hands("quiet", "quiet"):
            ms.seated(k_, lambda: pm.pam(k_, X["pam"] - jerk, SEAT, 1.0, pose, pf, seed=96, **kw))

    def draw_don(k_):
        k_.c.save(); k_.c.rectangle(-4000, -4000, 9000, 4000 + ms.FEET + 14); k_.c.clip()
        try:
            with mc.hands("quiet", don_hand):
                return dm.don(k_, dx, dfeet, 1.0, dpose, face, lean=lean, look=(-1, 0) if t < 1.0 else (0, 0.4),
                              belt_cuffs_on=False, cap=head_cap, seed=98)
        finally:
            k_.c.restore()
    rp, rd = mc.record(c, draw_pam)[0], mc.record(c, draw_don)[1]
    wp, wd = mc.wrist(c, rp), mc.wrist(c, rd)
    pull = 1.0 if 0.80 <= t < 1.05 else (0.6 if 0.55 <= t < 0.80 else 0.0)
    lp = mc.cuff(kit.Ctx(_scratch(c), 0), rp, "back", wd, pull)
    ld = mc.cuff(kit.Ctx(_scratch(c), 0), rd, "back", wp, pull)
    behind = ld[1] < lp[1] - 110                                   # his hand flung up: the chain passes behind her head
    if behind:
        mc.chain(k, ld, lp)
    mc.cuff(k, rp, "back", wd, pull)
    draw_pam(k)
    rm.robot(k, X["robot"], ms.FEET_BACK, 1.0, "stand", "eager", seed=97)
    if t >= 0.2 and dfeet < ms.FEET + 31:
        ms.chair_back(k, X["don"], seed=130)
    mc.cuff(k, rd, "back", wp, pull)
    d = draw_don(k)
    if cap is not True and head_cap is False:
        hx, hy = d["head"]
        dm.police_cap(k, hx + cap[0], hy - 70 + cap[1], 1.0, cap[2], seed=5)
    ms.table(k)
    if behind:                                                     # again only over the table's top, under her hand
        c.save(); c.rectangle(-4000, ms.TABLE_TOP - 40, 9000, 58); c.clip()
        info = mc.chain(k, ld, lp)
        c.restore()
    else:
        info = mc.chain(k, ld, lp)                                 # behind the hands; at rest it hangs over the edge
    mc.arm_again_canon(k, rp, ms.TABLE_TOP - 30, ms.TABLE_TOP + 18, "quiet", -1)   # her hand lies on the table's top
    mc.arm_again_canon(k, rd, -4000, ms.TABLE_TOP + 18, don_hand, 1)                # his arm over the chain
    mc.cuff(k, rp, "front", wd, pull)
    mc.cuff(k, rd, "front", wp, pull)
    FRAME_INFO[:] = [info]
    if 0.80 <= t < 1.05:                                   # the twang
        mx, my = (ld[0] + lp[0]) / 2, (ld[1] + lp[1]) / 2
        c.set_source_rgb(*INK); c.set_line_width(3); c.set_line_cap(1)
        for j in range(3):
            c.move_to(mx - 20 + j * 18, my - 22); c.line_to(mx - 12 + j * 18, my - 34); c.stroke()
    if 0.30 <= t < 0.75:
        c.set_source_rgba(0.35, 0.40, 0.50, 0.8); c.set_line_width(3)
        for j in range(3):
            c.move_to(dx + 60, 420 + j * 40); c.line_to(dx + 110, 420 + j * 40); c.stroke()
    c.restore()


FRAME_INFO = []


def _scratch(c):
    import cairo
    sc = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)); sc.set_matrix(c.get_matrix())
    return sc


def shake(t):
    return 0


PANELS = [(0.0, DURATION, frame)]


# ---------------------------------------------------------------- v6 (Tomas 11 Dec, /grill-me: A, A, C, A, A, A)
# Pam is the anchor; a two-shot; two tugs (lesson 149); Pam only jerks and her glasses slide; Don's take on landing,
# the chain swings out, everyone breathes. Opt-in: YANK_V6[0] = True; t runs the whole shot (5.2 s).
YANK_V6 = [False]
CAM6 = (664, 500, 1.22)                       # Don's lunge and Pam, the chain across the empty wall
CAM_NOW = CAM
LUNGE6 = [58, 24]                            # how far he gets: the chain (170) taut, never longer than it


def cam_at(t):
    if not YANK_V6[0]:
        return CAM
    u = ease((t - 0.20) / 0.40)
    return tuple(lerp(a, b, u) for a, b in zip(CAM, CAM6))


BREATH_LOCAL = [True]                        # False when the film breathes everyone itself (mf_anim6)


def breath(t, ph=0.0):
    return 1.2 * math.sin(2 * math.pi * t / 2.3 + ph) if BREATH_LOCAL[0] else 0.0


def don_state_v6(t):
    """x, feet, lean, pose, face, cap. 0.30 lunge, 0.70 taut (held 6 frames), 0.90 the wind-up (leans back),
    1.05 tug 2, 1.20 taut held 4 frames with a bigger strain, 1.35 released: 3 frames to the overshoot, 2 held,
    1.52-1.80 into the chair, a 3-frame squash, then dazed; the cap comes down on his head at 2.30."""
    x0, b = X["don"], breath(t)
    L1, L2 = LUNGE6
    def cap_at(t):
        v = clamp((t - 1.35) / 0.95)
        if v >= 1.0:
            return (10, -8, -14)
        return (lerp(0, 10, v) + 34 * math.sin(math.pi * v), -230 * math.sin(math.pi * v) + lerp(0, -8, v),
                lerp(-4, 346, v))
    if t < 0.30:
        return x0, ms.FEET + b, 0.0, STAND, "pout", True
    if t < 0.70:
        u = ease((t - 0.30) / 0.40)
        return lerp(x0, x0 - L1, u), ms.FEET, lerp(0, -20, u), blend(STAND, dm.POSE_LUNGE, u), "hero", True
    if t < 0.90:
        tr = 1.5 * math.sin(t * 90)
        return x0 - L1 + tr, ms.FEET, -20.0 + tr * 0.4, dm.POSE_LUNGE, "snap", True
    if t < 1.05:                                            # the wind-up: he leans back to pull harder
        u = ease((t - 0.90) / 0.15)
        return lerp(x0 - L1, x0 - L1 + 12, u), ms.FEET, lerp(-20, -4, u), dm.POSE_LUNGE, "pout", True
    if t < 1.20:                                            # tug 2
        u = ease((t - 1.05) / 0.15)
        return lerp(x0 - L1 + 12, x0 - L2, u), ms.FEET, lerp(-4, -32, u), dm.POSE_LUNGE, "hero", True
    if t < 1.35:
        tr = 2.6 * math.sin(t * 110)
        return x0 - L2 + tr, ms.FEET, -32.0 + tr * 0.5, dm.POSE_LUNGE, "snap", True
    if t < 1.45:
        u = (t - 1.35) / 0.10
        return lerp(x0 - L2, x0 + 10, u), lerp(ms.FEET, ms.FEET + 24, u), lerp(-32, 14, u), \
            blend(dm.POSE_LUNGE, dm.POSE_SNAP, u), "snap", cap_at(t)
    if t < 1.52:
        return x0 + 10, ms.FEET + 24, 14.0, dm.POSE_SNAP, "snap", cap_at(t)
    if t < 1.80:
        u = ease((t - 1.52) / 0.28)
        return lerp(x0 + 10, x0, u), lerp(ms.FEET + 24, SEAT - 20, u), lerp(14, 0, u), \
            blend(dm.POSE_SNAP, STAND, u), "snap", cap_at(t)
    sq = 7 * max(0.0, 1 - abs(t - 1.85) / 0.05) if t < 1.90 else 0.0          # the landing squash, 3 frames
    wob = 3.0 * math.sin((t - 1.9) * 14) * math.exp(-(t - 1.9) * 3) if t >= 1.9 else 0.0
    return x0, SEAT - 20 + sq + b, wob, STAND, "collapse", cap_at(t)


def chain_swing(t):
    if t < 1.45:
        return 0.0
    u = t - 1.45
    return 30 * math.exp(-u * 2.0) * math.sin(2 * math.pi * u / 0.5)


def frame_v6(k, t, tl):
    """the whole shot (5.2 s) under YANK_V6"""
    global CAM_NOW
    import mf_cuffs as mc
    c = k.c
    c.save()
    push = 1 + 0.03 * (tl / 5.2)
    c.translate(W / 2, H / 2); c.scale(1 / push, 1 / push); c.translate(-W / 2, -H / 2)
    if 1.35 <= t < 1.42:
        c.translate(0, 9 if int(t * 30) % 2 == 0 else -9)
    CAM_NOW = cam_at(t)
    ms.with_cam(c, CAM_NOW)
    ms.set_dressing(k, door_open=0.6)
    for key in ("sofia", "pam"):
        ms.chair_back(k, X[key], seed=130)
    sx = lerp(X["sofia"] - 20, X["door"] + 40, ease(t / 1.6))
    if t < 1.75:
        sm.sofia(k, sx, ms.FEET, 1.0, "walk", "neutral", look=(-0.9, 0), step=(t * 1.6) % 1.0, carry=True, seed=99)
    taut1, taut2 = 0.70 <= t < 0.90, 1.20 <= t < 1.35
    jk = max([clamp(1 - (t - t0) / 0.13) if t >= t0 else 0.0 for t0 in (0.70, 1.20)])   # 4 frames back
    jerk = 7 * jk                                           # her shoulders and head pulled toward him, then back
    pm.GLASS_DROP[0] = 0.0 if t >= 2.45 else (9.0 if t >= 1.22 else (4.0 if t >= 0.72 else 0.0))
    if t < 2.45:
        pf, ppose, kw = "neutral", PAM_ARM, dict(look=(0.2, 0.8))           # she doesn't look up
    elif t < 2.85:
        pf, ppose, kw = "avert", PAM_ARM[:2] + pm.POSE_GLASSES[2:], dict(glasses="up", finger="bridge")
    else:
        pf, ppose, kw = "dinner", PAM_ARM, dict(glasses="up", look=(-1, 0))
    ppose = PAM_CUFF + tuple(ppose[2:])
    pb = breath(t, 1.7)
    dx, dfeet, lean, dpose, face, cap = don_state_v6(t)
    head_cap = cap if (cap is True or abs(cap[1]) < 20) else False
    don_hand = "fist" if 0.30 <= t < 1.45 else "quiet"

    def draw_pam(k_):
        with mc.hands("quiet", "quiet"):
            ms.seated(k_, lambda: pm.pam(k_, X["pam"] - jerk, SEAT + pb, 1.0, ppose, pf, seed=96, lean=-4.0 * jk, **kw))

    def draw_don(k_):
        k_.c.save(); k_.c.rectangle(-4000, -4000, 9000, 4000 + ms.FEET + 14); k_.c.clip()
        try:
            with mc.hands("quiet", don_hand):
                return dm.don(k_, dx, dfeet, 1.0, dpose, face, lean=lean,
                              look=(-1, 0) if t < 1.35 else (0, 0.4), belt_cuffs_on=False, cap=head_cap, seed=98)
        finally:
            k_.c.restore()
    try:
        rp, rd = mc.record(c, draw_pam)[0], mc.record(c, draw_don)[1]
        wp, wd = mc.wrist(c, rp), mc.wrist(c, rd)
        pull = 1.0 if (taut1 or taut2) else (0.6 if (0.55 <= t < 0.70 or 1.05 <= t < 1.20) else 0.0)
        lp = mc.cuff(kit.Ctx(_scratch(c), 0), rp, "back", wd, pull)
        ld = mc.cuff(kit.Ctx(_scratch(c), 0), rd, "back", wp, pull)
        sw = chain_swing(t)
        behind = ld[1] < lp[1] - 110 and t >= 1.35            # only when his arm is flung up over her head
        if behind:
            mc.chain(k, ld, lp, sw)
        mc.cuff(k, rp, "back", wd, pull)
        draw_pam(k)
        rm.robot(k, X["robot"], ms.FEET_BACK, 1.0, "stand", "eager", seed=97)
        if t >= 0.2 and dfeet < ms.FEET + 31:
            ms.chair_back(k, X["don"], seed=130)
        mc.cuff(k, rd, "back", wp, pull)
        d = draw_don(k)
        if cap is not True and head_cap is False:
            hx, hy = d["head"]
            dm.police_cap(k, hx + cap[0], hy - 70 + cap[1], 1.0, cap[2], seed=5)
        ms.table(k)
        if behind:
            c.save(); c.rectangle(-4000, ms.TABLE_TOP - 40, 9000, 58); c.clip()
            info = mc.chain(k, ld, lp, sw)
            c.restore()
        else:
            info = mc.chain(k, ld, lp, sw)
        mc.arm_again_canon(k, rp, ms.TABLE_TOP - 30, ms.TABLE_TOP + 18, "quiet", -1)
        mc.arm_again_canon(k, rd, -4000, ms.TABLE_TOP + 18, don_hand, 1)
        mc.cuff(k, rp, "front", wd, pull)
        mc.cuff(k, rd, "front", wp, pull)
        FRAME_INFO[:] = [info]
        if taut1 or taut2:                                  # the twang, bigger on tug 2
            mx, my = (ld[0] + lp[0]) / 2, (ld[1] + lp[1]) / 2
            n = 3 if taut1 else 5
            c.set_source_rgb(*INK); c.set_line_width(3 if taut1 else 4); c.set_line_cap(1)
            for j in range(n):
                c.move_to(mx - 10 * n + j * 18, my - 22); c.line_to(mx - 10 * n + 8 + j * 18, my - 36); c.stroke()
        if 0.30 <= t < 0.60 or 1.05 <= t < 1.20:
            c.set_source_rgba(0.35, 0.40, 0.50, 0.8); c.set_line_width(3)
            for j in range(3):
                c.move_to(dx + 60, 420 + j * 40); c.line_to(dx + 110, 420 + j * 40); c.stroke()
    finally:
        pm.GLASS_DROP[0] = 0.0
    c.restore()
