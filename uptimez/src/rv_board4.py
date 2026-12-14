"""Approved. (E16): board v4 on the canon room, 14 Dec. Order §7 step 1; lessons `the-review-board4-lessons-v1.md`.
Father's four shots first: 1.4a (camera LL), 1.6 and 5.9 (L), 4.2 (E), at night (rv_night_bp v2), the real cast with
the canon hands (rv_board3.install: canon_hands.setup, sheet_hold), props v2 in their states.

Reused, not drawn again: board v3's 1.4 held chair (rv_layouts.held_sheet, the CLUTCH row) and its 4.2 lean and smile
(da_layouts.tilted, rv_layouts.father_smile), rv_poses.father_folding (opt-in chair_fn: props v2's chair) and
don_on_back, rv_client_flat. Every still runs the hand gate (rv_hands.check against the declared rows), COVER (the
REVIEW ticket whole or out), the zones (story props out of the dead zones) and an edge / headroom measure.

  python3 rv_board4.py father   ->  ../the-review/rv_board4_father_v3.png (+ the stills in /tmp/rv_b4_*.png)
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

EP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-review")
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
        try:
            o_f, held = rh.without_hands(k, lambda: dc.father(k, 470, 480, F_S, pose=(-30, -40, 20, 0), look=(0.6, 1.0)),
                                         (0,))
        finally:
            dc.FATHER_STEP[0] = None
        RL.held_sheet(k, held[0], lambda k_, P: pr.folding_chair(k_, P[0], P[1] + 150 * CS - 2, CS, "folded"),
                      "the folded chair", 14, 130)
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


def s16():
    def draw(k):
        h = {}
        cx_, cf_ = S.MARKS["chair"][0], S.MARKS["chair"][1]                         # try 3 (Tomas, A): the Client is
        leg = (cx_ + p2.FOOT_R[0] * CS, cf_ - 4)                                    # still kneeling at the short leg
        contact(k, 668, cf_ + 6, 30)                                                # after 1.5, below seated Father
        h["client"] = rpo.client_fix(k, 668, cf_ + 6, 0.52, leg, "A")["head"]
        h["father"] = _father_seated(k, 0.10, (-0.8, -0.2), "fixed")["head"]       # leans hard; eyes to the throne
        h["don"] = rpo.don_on_back(k, *DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, 8, 0))["head"]
        return h
    return dict(cam=CAM_L, state=dict(tag="TOMORROW", chair="none"), behind=[], draw=draw,
                hands=CLIENT_FIX + "; father: quiet, quiet; don: quiet, quiet; " + PAM,
                note="Father sits, leans hard: the chair holds; the Client looks up at OUR FIRST CLIENT")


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
    def draw(k):
        import rv_client_flat as cf
        import da_layouts as dl
        h = {}
        import da_cups as cups
        cf.client_flat(k, 860, 452, mug_hand=False)                     # try 2: under the desk, an open palm (canon);
        cups.install()                                                  # the caught mug stands by it on the floor
        cups.mug(k, 740, 452, cups.MUG_FLOOR * 0.8, handle=1, kind="mustard", state="rest")
        contact(k, 630, 484, 34)

        def fa():
            o_ = rh.father(k, 630, 482, F_S, hands=("quiet", "point"), pose=(-8, 0, 50, 30), look=(1, 1.0))
            RL.father_smile(k, o_, F_S)
            return o_
        h["father"] = dl.tilted(k, 630, 482, 0.24, fa)["head"]
        return h
    return dict(cam=S.CAMS_V3["E"][0], state=dict(tag="TODAY", chair="fixed"), behind=[], draw=draw,
                hands="father: quiet, point; client: -, palm; pam: quiet, quiet",
                note="Father leans to the Client under the desk, a barely visible smile; his finger toward the mug")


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
    pr.begin_frame()
    rh.begin()
    try:
        s = N.night(cam, before=cast)
    finally:
        S.PROPS_V2[0] = False; N.V2[0] = False; N.RIM_LOOK[0] = False
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(keep[0]); S.EXTRA_BEHIND[:] = keep[1]
    faults = list(rh.check(v5._h(spec["hands"]))) + list(pr.cover_faults(s)) + list(RL.zone_faults())
    # the cast's edges and headroom (as the cameras' sheets): the cast drawn alone under the camera
    one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    k = kit.Ctx(cairo.Context(one), 0)
    k.c.save(); S.R.view(k.c, *cam)
    S.PROPS_STATE.update(spec["state"])
    try:
        spec["draw"](k)
    finally:
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(keep[0])
    k.c.restore(); one.flush()
    a = np.ndarray((960, one.get_stride() // 4, 4), np.uint8, one.get_data())[:, :540, 3] > 20
    ys, xs = np.nonzero(a)
    if len(xs):
        if xs.min() <= 1 or xs.max() >= 538:
            faults.append("CAST cut at the %s edge" % ("left" if xs.min() <= 1 else "right"))
        if ys.min() < 0.05 * 960:
            faults.append("CAST headroom %d px" % ys.min())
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
    d.text((20, 18), "APPROVED. (E16) board v4 · Father's shots v3 (try 3) · night, canon room, real cast, canon hands",
           fill=(0, 0, 0), font=fb)
    import textwrap
    for i, (sid, im, fl, note) in enumerate(tiles):
        x0 = 20 + i * (tw + 20)
        Sh.paste(im.resize((tw, th), Image.LANCZOS), (x0, 56))
        cam = {"1.4a": "LL", "1.6": "L", "4.2": "E", "5.9": "L"}[sid]
        d.text((x0, 56 + th + 8), "%s · %s" % (sid, cam), fill=(0, 0, 0), font=fb)
        for j, ln in enumerate(textwrap.wrap(note, 52)[:3]):
            d.text((x0, 56 + th + 32 + 17 * j), ln, fill=(60, 60, 60), font=f)
        d.text((x0, 56 + th + 88), ("; ".join(fl)[:60]) or "gates clear (hands, COVER, zones, edges)",
               fill=(170, 30, 30) if fl else (20, 110, 40), font=f)
    Sh.save(out)
    print("wrote", out)


if __name__ == "__main__":
    if sys.argv[1:] == ["father"]:
        sheet_father(os.path.join(EP, "rv_board4_father_v3.png"))
