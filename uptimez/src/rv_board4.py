"""Approved. (E16): board v4 on the canon room, 14 Dec. Order §7 step 1; lessons `the-review-board4-lessons-v1.md`.
Father's four shots first: 1.4a (camera LL), 1.6 and 5.9 (L), 4.2 (E), at night (rv_night_bp v2), the real cast with
the canon hands (rv_board3.install: canon_hands.setup, sheet_hold), props v2 in their states.

Reused, not drawn again: board v3's 1.4 held chair (rv_layouts.held_sheet, the CLUTCH row) and its 4.2 lean and smile
(da_layouts.tilted, rv_layouts.father_smile), rv_poses.father_folding (opt-in chair_fn: props v2's chair) and
don_on_back, rv_client_flat. Every still runs the hand gate (rv_hands.check against the declared rows), COVER (the
REVIEW ticket whole or out), the zones (story props out of the dead zones) and an edge / headroom measure.

  python3 rv_board4.py father   ->  ../the-review/rv_board4_father_v8.png (+ the stills in /tmp/rv_b4_*.png)
"""
import os
import sys
import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import rv_night_bp as N                 # installs rv_board3 (canon hands), the night v2, props v2
import rv_set_bp as S
import rv_props as pr
import rv_props2 as p2
import rv_layouts as RL
import rv_hands as rh
import rv_poses as rpo
import rv_scenes as v5
import dh_cast as dc
import kit
import da_hand_gate as _g
# 14 Dec (Tomas "darom ir father, ir client"): VESSEL_FIST no longer set: canon rules-hands 166, a mug is held by its
# handle; the opt-in stays in da_hand_gate, off

EP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-review")
N.GLASS_SPARES_PAM[0] = True   # 15 Dec (review 3): the office glass's dark kept off Pam (she sits in front)
PEOPLE_LIFT = [0.07]   # opt-in (15 Dec, Tomas A): the cast's pixels x(1 + this) after the night grade; 0 = off
import pam_mf as _pm                                     # H12 (15 Dec, Tomas "taip, tvarkom"): Pam's hands at the
_pm.HAND_SCALE[0] = 15.0 / 17.0                         # canon's female size (the gate measured Don's size on her)
import sofia_da as _sd                                  # H14: Sofía v5's look with the canon's hands_ps hands
_sd.CANON_HANDS_V5[0] = True
import rv_gemini_hands as _gh                           # 19 Dec (hands plan step 5, Tomas "tinka"): Sofía's
_gh.SOFIA_STAND[0] = True                               # rest hands in pose "stand" = the Gemini cut-out (5.1, 6.3a)
_gh.install()
_gh.POSES_ON.add("D-stand")                             # 19 Dec (steps 7b): Don's standing rest = Gemini (rv_gemini_work)
_gh.POSES_ON.update({"D-12", "D-sleep", "D-fists", "D-palms", "D-52", "D-point", "D-510", "D-report", "D-report2", "D-back", "D-back2", "G7", "D3"})                # 20 Dec (step 7b): Don asleep on the throne, fists on hips = Gemini
_gh.install_poses()
_gh.POSES_ON.update({"F5", "F4", "F3", "F3h", "FS2", "FS1", "FS3", "F1", "F2", "F6", "C1", "C3"})                                # 19 Dec (step 7, Tomas "Taip, imk"): Father at rest = The Big Bang's W2 paint
import bp_set as _bp                                     # 20 Dec (Tomas C: "ją išvis reikia išjungti"): the ARCHIVE shredder
_bp._shredder = lambda k: None                           # stood in front of Father's chair (its feet 470 behind the box's
                                                         # 504) and was drawn under it: E16 draws the room without it
                                                         # (the canon room keeps it; only bp_set's room draw calls it)
import rv_props2 as _p2
_p2.FOOT_SHADOWS[0] = True                               # 20 Dec: a contact shadow under each of the chair's feet
_gh.install_father()
_gh.install_client()                                     # 20 Dec (step 7): the Client at rest = Gemini (C1)
F_S = 0.581672                           # Father's rig scale (dh_cast, E12-15)
CS = S.MARKS["chair"][2]                 # the chair's scale on the set (0.60)
MID, BACK = S.MID, S.BACK
# try 2 (14 Dec): the REVIEW ticket was cut by the left edge in L and LL (G3: signs whole or out; EDGE, a gate fault I
# had not run on the cameras). L 545 -> 520 and LL 520 -> 505 bring the card in whole; Don's floor mark 560 -> 548 keeps
# his feet inside LL. Everything else in the cameras stays.
CAM_L = (520, 400, 1.7)
CAM_LL = (505, 415, 1.85)
DON_FLOOR = (548, 528)
PAM = "pam: quiet, -"
CLIENT_FIX = "client: palm, palm"   # client_of.profile's two hands at the leg (rv_poses.client_fix, board v3's 1.5 study)             # her screen-right hand is past the frame's right edge in L, LL and E (by the set)


def contact(k, x, f, w):
    S.R.contact(k, x, f, w)


# ---- the shots: (camera, prop states, behind-the-throne layer, the cast's draw, the declared hands) ----------------
def s14a():
    def draw(k):
        h = {}
        contact(k, 470, 480, 34)
        dc.FATHER_HEM[0] = True; dc.FATHER_STEP[0] = ((-10, 9), (8, 0))   # mid-step: the back foot lifting (lesson 55)
        gem = "F1" in _gh.POSES_ON                          # 20 Dec (step 7, G5): both hands = the Gemini paint, laid last
        try:
            o_f, held = rh.without_hands(k, lambda: dc.father(k, 470, 480, F_S, pose=(-30, -40, 20, 0), look=(0.6, 1.0)),
                                         (0, 1) if gem else (0,))
        finally:
            dc.FATHER_STEP[0] = None
        h0 = held[0]                                          # H1: the canon's clutch (v6, with a side), not
        P = rh.clutch(k, h0)                                   # board v3's held_sheet (of_cast.clutch, v1)
        pr.folding_chair(k, P[0], P[1] + 150 * CS - 2, CS, "folded")          # the thing first
        x_, y_, d_, w_ = rh._local(k, h0)
        import canon_hands as ch
        if gem:
            _gh.lay(k, "F1", 470, 480, F_S)
        else:
            ch.clutch(k, P[0], P[1], w_, h0["skin"], h0["arm"])                # then the fingers over its edge
        import da_hand_gate as g_
        g_.prop(k, "the folded chair", P[0] - 14, P[1], 28, 150 * CS) if hasattr(g_, "prop") else None
        dc.FATHER_HEM[0] = False
        h["father"] = o_f["head"]
        o_d = rpo.don_on_back(k, *DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, 8, 0))   # try 2: no cup on a palm
                                                                                          # (saucer_hold, withdrawn)
        h["don"] = o_d["head"]
        return h
    return dict(cam=CAM_LL, state=dict(tag="TOMORROW", chair="none"), behind=[], draw=draw,
                hands="father: clutch, quiet; don: quiet, quiet; " + PAM,
                note="Father mid-step over Don; the folded chair by its top edge; the ticket TOMORROW at the crown")


def _father_seated(k, lean_side, look, state):
    return rpo.father_folding(k, S.MARKS["chair"][0], S.MARKS["chair"][1], F_S, "C", lean_side=lean_side, chair_s=CS,
                              look=look, head_level=False,                     # try 2: the second pass drew
                                                                               # his hands twice (hands_lr: THUMB)
                              chair_fn=lambda k_, x, f: p2.chair(k_, x, f, CS, state))


def fist_mug(k, held, s_mug):
    """the canon's row "a bottle (or glass) whose long axis runs along the forearm": the mug drawn first, upright, its
    body where the fist closes; then hands_ps' fist over it at the freed wrist (rv_hands.without_hands)."""
    import hands_ps as hp
    import da_cups as cups
    import client_ob as co
    x, y, d, w = rh._local(k, held)
    fx, fy = x + d[0] * 0.55 * w, y + d[1] * 0.55 * w          # the fist's middle
    cups.install()
    cups.mug(k, fx, fy + 16 * s_mug, s_mug, handle=1, kind="mustard", state="held")
    hp.draw(k, "fist", x, y, w, co.SKIN, d, held["arm"])
    return (fx, fy)


def client_with_mug(k, x, f, s, pose, look, mug_side=1):
    """the Client's screen-right hand is the canon fist round the caught mug (the mug first, the fist over its body).
    His hands go through rv_hands.client_hand (hands_ps); for this call that hook, on the screen-right arm, draws the
    mug and then hands_ps' fist at the same wrist: one hand per wrist, the canon's function."""
    import client_ps as cp
    import hands_ps as hp
    import da_cups as cups
    cups.install()
    orig = cp.hand

    def hand(k_, hx, hy, w, skin, seed, d, side):
        if (hx > 0) != (mug_side > 0):
            return orig(k_, hx, hy, w, skin, seed, d, side)
        import math
        n = math.hypot(*d) or 1.0
        ux, uy = d[0] / n, d[1] / n
        fx, fy = hx + ux * 0.45 * w, hy + uy * 0.45 * w          # the fist's middle, along the forearm
        cups.mug(k_, fx, fy + 15 * 0.9 / s * s, 0.9 / s * 0.9, handle=1, kind="mustard", state="held")
        return hp.draw(k_, "fist", hx, hy, w, skin, d, mug_side)
    cp.hand = hand
    try:
        return cp.client(k, x, f, s, pose=pose, look=look)
    finally:
        cp.hand = orig


def s16():
    def draw(k):
        h = {}
        h["father"] = _father_seated(k, 0.10, (-0.8, -0.2), "fixed")["head"]       # leans hard; eyes to the throne
        h["don"] = rpo.don_on_back(k, *DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, 8, 0))["head"]
        return h
    return dict(cam=CAM_L, state=dict(tag="TOMORROW", chair="none"), behind=[], draw=draw,
                hands="father: quiet, quiet; don: quiet, quiet; " + PAM,
                note="Father sits alone, leans hard: the chair holds; Don, still flat, watches (catch A: the Client is at "
                "the desk)")


def s59():
    def draw(k):
        import don_ps as dp
        h = {}
        contact(k, 476, 500, 34)
        h["don"] = dp.don(k, 476, 500, 0.60, "stand", "neutral", (-1, 0))["head"]
        h["father"] = _father_seated(k, 0.0, (-1, -1), "fixed")["head"]            # straightens; eyes up to the throne
        return h
    return dict(cam=CAM_L, state=dict(tag="TODAY", chair="none"), behind=[], draw=draw,
                hands="don: quiet, quiet; father: quiet, quiet; " + PAM,
                note="Father straightens in the cheap chair and looks up at the throne; Don by it")


def s42():
    """4.2, an insert (Tomas 14 Dec, A): the Client's fist round the caught mug (canon: a glass along the forearm,
    `fist`, the mug first), his forearm and rolled white sleeve from the frame's bottom-right edge; Father's fingertip
    from the left edge (canon: "Fingertip, down or in an insert", `point_t`), his velvet sleeve and white cuff, stopped
    just apart from the mug. No line here: "Good hands." opens 4.2b (lesson 266)."""
    import math
    import hands_ps as hp
    import da_cups as cups
    import client_ob as co
    cam = (598, 366, 5.0)                    # v3 (Tomas "taip"): x 544..652, Pam out of it; y 270..462

    def sleeve(k, a, b, w0, w1, col, cuff=None, seed=0):
        (ax, ay), (bx, by) = a, b
        n = math.hypot(bx - ax, by - ay); nx, ny = -(by - ay) / n, (bx - ax) / n
        kit.cut(k, [(ax + nx * w0, ay + ny * w0), (bx + nx * w1, by + ny * w1), (bx - nx * w1, by - ny * w1),
                    (ax - nx * w0, ay - ny * w0)], col, shadow=False, lw=1.4)
        if cuff:
            ux, uy = (bx - ax) / n, (by - ay) / n
            cx, cy = bx - ux * 2.2, by - uy * 2.2
            kit.cut(k, [(cx + nx * (w1 + 0.6), cy + ny * (w1 + 0.6)), (bx + nx * (w1 + 0.6), by + ny * (w1 + 0.6)),
                        (bx - nx * (w1 + 0.6), by - ny * (w1 + 0.6)), (cx - nx * (w1 + 0.6), cy - ny * (w1 + 0.6))],
                    cuff, shadow=False, lw=1.0)

    def draw(k):
        import canon_hands as ch
        import arm_taper
        cups.install()
        import ob_hands as oh
        import rv_board4_hold as hold
        w = oh.rig_w("client") * 0.52                           # 14 Dec: the Client's one size (was hand_w(0.52): thin)
        # 14 Dec (canon rules-hands 166): the mug by its handle. The canon's tapered arm from off the frame's right edge,
        # its forearm level into the handle grip's wrist anchor; the arm's own hand off (the grip is the hand)
        W0 = (640.0, 382.0)
        a1, a2, ln = 211, 59, 56
        d1 = (math.sin(math.radians(a1)), math.cos(math.radians(a1)))
        d2 = (math.sin(math.radians(a1 + a2)), math.cos(math.radians(a1 + a2)))
        E0 = (W0[0] - 0.7 * w, W0[1])                           # try 2: the arm runs on under the grip's back (it
        sx, sy = E0[0] - (d1[0] + d2[0]) * ln, E0[1] - (d1[1] + d2[1]) * ln   # stopped short: a thin neck to the hand)
        keep = kit.HAND[0]; kit.HAND[0] = lambda *a: None
        try:
            arm_taper.arm(k, sx, sy, a1, a2, co.SKIN, co.SKIN, 5, ln=ln, w=w)
        finally:
            kit.HAND[0] = keep
        hold.mug_hold(k, W0, w, -1, 1.0, co.SKIN)
        # Father: the canon's insert tap (v10): the pad in the air above the rim, the hand's back, his velvet cuff out
        # of the frame's left edge
        wf = cups.hand_w(0.52)                                  # Father's finger as approved (H1): unchanged
        ch.tap_insert(k, 572, 392, "left", wf, dc.SKIN_F, cuff=dc.VELVET, arm=-1)   # at the mug, apart, under LOST FILES
        import da_hand_gate as g_                               # tap_insert_v10 draws its own hand (not hands_ps.draw):
        c_ = k.c                                                # logged here as its row, where its pad is
        g_.HANDS.append(dict(g="tap_insert", at=g_._f(c_, 572, 392), d=(1.0, 0.0), d_user=(1.0, 0.0), arm=-1,
                             w=wf * c_.get_matrix()[0] / g_.S[0]))
        return {}
    return dict(cam=cam, state=dict(tag="TODAY", chair="fixed", mug="none"), behind=[], draw=draw,
                hands="client: -, point; father: tap_insert, -", insert=True,
                note="insert (Tomas A): the Client's fist round the caught mug; Father's fingertip in from the left, "
                "stopped just apart; the line opens 4.2b (lesson 266)")


SHOTS = {"1.4a": s14a, "1.6": s16, "4.2": s42, "5.9": s59}


# ---- one still: the night frame with the cast, its gates ---------------------------------------------------------
def still(sid):
    spec = SHOTS[sid]()
    cam = spec["cam"]
    keep = dict(S.PROPS_STATE), list(S.EXTRA_BEHIND)
    S.PROPS_STATE.update(spec["state"]); S.EXTRA_BEHIND[:] = spec["behind"]
    heads = {}

    def cast(k):
        heads.update(spec["draw"](k) or {})
    S.PROPS_V2[0] = True; N.V2[0] = True; N.RIM_LOOK[0] = True
    RL.INSERT[0] = bool(spec.get("insert"))                   # an insert is the prop itself: the zones exempt it (G3)
    pr.begin_frame()
    rh.begin()
    del _gh.PASTED[:]
    try:
        s = N.night(cam, before=cast)
    finally:
        S.PROPS_V2[0] = False; N.V2[0] = False; N.RIM_LOOK[0] = False
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(keep[0]); S.EXTRA_BEHIND[:] = keep[1]
    faults = list(rh.check(v5._h(_gh.jobs_without_pasted(spec["hands"])))) + list(pr.cover_faults(s)) + list(RL.zone_faults())
    # the cast's edges and headroom (as the cameras' sheets): the cast drawn alone under the camera
    import rv_scale
    one = rv_scale.surf()                                     # 21 Dec: 540 x 960, or natively 2x for the master
    k = kit.Ctx(cairo.Context(one), 0)
    k.c.save(); S.R.view(k.c, *cam)
    S.PROPS_STATE.update(spec["state"])
    try:
        spec["draw"](k)
    finally:
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(keep[0])
    k.c.restore(); one.flush()
    alpha = N.rn._arr(one)[:, :, 3]
    a = alpha > 20
    if PEOPLE_LIFT[0]:                                        # 15 Dec (Tomas A): the people lighter at night, evenly
        s.flush()
        px = N.rn._arr(s)[:, :, :3]
        mk = alpha.astype(np.float32) / 255.0
        try:                                                  # Pam is the set's (S.pam), not the cast's: her own mask
            mk = np.maximum(mk, N._pam_mask(cam).astype(np.float32))
        except Exception:
            pass
        m = mk[..., None] * PEOPLE_LIFT[0]
        px[:] = np.clip(px.astype(np.float32) * (1 + m), 0, 255).astype(np.uint8)
        s.mark_dirty()
    ys, xs = np.nonzero(a)
    if len(xs) and not spec.get("insert") and not spec.get("edge_ok"):   # an insert's arms come in from the edges by
                                                              # design; edge_ok (opt-in, 21 Dec): a hand from the edge in a close
        q = rv_scale.S[0]
        if xs.min() <= 1 * q or xs.max() >= 540 * q - 2 * q:
            faults.append("CAST cut at the %s edge" % ("left" if xs.min() <= 1 * q else "right"))
        if ys.min() < 0.05 * 960 * q:
            faults.append("CAST headroom %d px" % ys.min())
    RL.INSERT[0] = False
    for who, hd in heads.items():                       # no face in the bottom dead zone
        hy = 480 + (hd[1] - cam[1]) * cam[2]
        if hy > 720:
            faults.append("FACE %s in the bottom zone (y %d)" % (who, hy))
    return N._png(s), faults, spec["note"]


def sheet_father(out):
    tiles = []
    for sid in ("1.4a", "1.6", "4.2", "5.9"):
        im, faults, note = still(sid)
        im.save("/tmp/rv_b4_%s.png" % sid)
        tiles.append((sid, im, faults, note))
        print(sid, "faults:", faults or "none")
    tw, th = 405, 720
    Sh = Image.new("RGB", (20 + 4 * (tw + 20), 60 + th + 140), (246, 244, 238))
    d = ImageDraw.Draw(Sh)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 18); f = ImageFont.truetype("DejaVuSans.ttf", 13)
    d.text((20, 18), "APPROVED. (E16) board v4 · Father's shots v8 (H1: canon hands) · night, canon room, real cast, canon hands",
           fill=(0, 0, 0), font=fb)
    import textwrap
    for i, (sid, im, fl, note) in enumerate(tiles):
        x0 = 20 + i * (tw + 20)
        Sh.paste(im.resize((tw, th), Image.LANCZOS), (x0, 56))
        cam = {"1.4a": "LL", "1.6": "L", "4.2": "I", "5.9": "L"}[sid]
        d.text((x0, 56 + th + 8), "%s · %s" % (sid, cam), fill=(0, 0, 0), font=fb)
        for j, ln in enumerate(textwrap.wrap(note, 52)[:3]):
            d.text((x0, 56 + th + 32 + 17 * j), ln, fill=(60, 60, 60), font=f)
        d.text((x0, 56 + th + 88), ("; ".join(fl)[:60]) or "gates clear (hands, COVER, zones, edges)",
               fill=(170, 30, 30) if fl else (20, 110, 40), font=f)
    Sh.save(out)
    print("wrote", out)


if __name__ == "__main__":
    if sys.argv[1:] == ["father"]:
        sheet_father(os.path.join(EP, "rv_board4_father_v8.png"))
