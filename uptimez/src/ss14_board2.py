"""Secret Santa v14 board v2 (Tomas 14 Dec: "Darom" to set sheet v3). Stills only, no render.

Every line in its own shot (set sheet v3's cameras, solved by ss14_set_v3), drawn with v13's characters, poses and
hands (ss_hands6, edition 2026-12-10, unchanged) at set sheet v2/v3's marks, its box by the canon's one drawer
(speech.draw, series look). Reactions without text keep set sheet v2's cameras. Close-ups and inserts without a line
are v13's frames with v13's old boxes left out; the two off-frame speakers get the canon's `card`.
The hard stop: every box goes through speech_gate.check and the full-type check (ss14_set_v3.full_type); any fault
and nothing is written, exit 1.
python3 ss14_board2.py OUTDIR"""
import os
import sys

import cairo
import kit
import ss14_board as B                         # sh.setup(), speech.series_look(), the rig helpers, v13(), say()
import ss14_set_v3 as V
import ss14_set_sheet as S
import ss_hands6 as sh
import ss_mid62 as mid
import ss_sb as sb
import pam_ss as ps
import don_ss as ds
import robot_ss as rs
import speech
import xmas_bubbles as xb
import math
import ss14_hands as SH
SH.install()
import ss14_motion as SM
SM.install()
import speech_gate as gate

W, H = S.W, S.H
CAMV2 = {n.split()[0]: cam for n, _, cam, _ in S.CAMS}


# Tomas 14 Dec, "B2": Sofía's mirror arm, elbow down by her side, the forearm level and out, the mirror upright beside
# her (v13's MIRROR_POSE (-70, 210) put the hand on her cheek and the handle's knob beside her lips). v13 is untouched.
sh.MIRROR_POSE = (-10, -80, 8, 0)

KIND = {"don": "DON", "pam": "PAM", "sofia": "SOFIA", "robot": "ROBOT"}


def room_hands(people, v13_name="s2b"):
    """Every hand of the people as drawn, room units: (x, y, kind). Drawn once on a scrap surface."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
    k = kit.Ctx(cairo.Context(s), 0)
    with SH.collecting(), sh.frame(), sh.shot(v13_name), mid.frame(v13_name):
        people(kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)), 0))   # which hand holds
        del sh._LATE_CMP[:]
    del SH.CARD_BOX[:]
    with sh.frame(), sh.shot(v13_name), mid.frame(v13_name):
        outs = people(k) or {}
        V.PROPS[:] = list(SH.CARD_BOX)                   # the hand card: kept clear of the box, whole in frame
        V.WHOLE[:] = list(SH.CARD_BOX)
        if sh._LATE_CMP:                          # her mirror: measured where it is drawn, kept clear like a hand
            m_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1100, 640)
            flush_mirror(kit.Ctx(cairo.Context(m_), 0))
            m_.flush()
            import numpy as np
            a = np.ndarray((640, 1100, 4), np.uint8, m_.get_data())[:, :, 3]
            ys, xs = np.nonzero(a)
            if len(xs):
                V.PROPS.append((xs.min(), ys.min(), xs.max(), ys.max()))
                V.WHOLE.append((xs.min(), ys.min(), xs.max(), ys.max()))   # her mirror: whole in the frame too
        del sh._LATE_CMP[:]
    return [(x, y, KIND[n]) for n, o in outs.items() for x, y in o.get("hands", ())]


def flush_mirror(k):
    """v13's hand mirror (ss_hands6, HAND_MIRROR v11, Tomas 2 Dec "D"): her hand and the mirror are queued while she
    is drawn and drawn after her, in v13 by its own desk (ss_set.desk). The canon room has no ss_set desk, so the
    queue is drawn here, the same call v13's desk makes (_mirror_wrapped: wrap_palm back, the mirror, wrap_palm front)."""
    for m0, _p, m, (hx, hy, w, skin, d, arm) in sh._LATE_CMP:
        sh._mirror_wrapped(k, m, hx, hy, w, skin, d, arm, _p[4])
    del sh._LATE_CMP[:]


LAST_OUTS = [{}]
PIN = {}            # animating: a line's box where its first drawing put it (lesson 784's pin); only the tail moves


def line_box(k, text, head, mouth, scalp, hs, avoid, mono, shout):
    """speech.draw, or, while animating and the line already has a box, the same box with the tail to the head as
    it is now (overhead: the scalp; else the cheek on the box's side, as speech.draw aims it)."""
    if SM.TIME[0] is None or text not in PIN:
        box, tip = speech.draw(k, text, head, mouth=mouth, above=scalp, others=hs, avoid=avoid, mono=mono, shout=shout)
        if SM.TIME[0] is None:                               # the board still (rest pose) pins the box for the film
            PIN[text] = (box, head)
        return box, tip
    box, h0 = PIN[text]                                       # the box rides with the head (a tilt, a push): its
    q = head[2] / h0[2]                                       # offset from the head scales with the head (a push),
    bw, bh = box[2] - box[0], box[3] - box[1]                 # its size does not; the tail keeps the board's length
    cx0 = head[0] + ((box[0] + box[2]) / 2 - h0[0]) * q
    cy0 = head[1] + ((box[1] + box[3]) / 2 - h0[1]) * q
    gx = (bw / 2) * (q - 1) * (1 if cx0 > head[0] else -1) if abs(cx0 - head[0]) > bw / 2 else 0.0
    gy = (bh / 2) * (q - 1) * (1 if cy0 > head[1] else -1) if abs(cy0 - head[1]) > bh / 2 else 0.0
    cx0, cy0 = cx0 - gx, cy0 - gy
    sx0, sy0, sx1, sy1 = gate.SAFE                            # 14 Dec (Lilita One installed: the boxes widened): a ride
    cx0 = min(max(cx0, sx0 + bw / 2 + 1), sx1 - bw / 2 - 1)   # never carries the box out of the safe area; the tail
    cy0 = min(max(cy0, sy0 + bh / 2 + 1), sy1 - bh / 2 - 1)   # reaches the head from where it stays
    box = (cx0 - bw / 2, cy0 - bh / 2, cx0 + bw / 2, cy0 + bh / 2)
    hx, hy, r = head
    if scalp is not None and box[3] <= scalp[1]:
        tip = scalp
    else:                                                     # as speech.draw aims a side tail: the cheek on the box's
        side = 1 if (box[0] + box[2]) / 2.0 > hx else -1      # side, at the mouth's height (the robot: its screen's)
        tip = (hx + side * r * 0.82, mouth[1] if mouth is not None else hy + 0.35 * r)
    speech.SHOUT[0] = bool(shout)
    try:
        rows, size, font, _bw, _bh = speech._metrics(k, text.upper() if mono else text, mono,
                                                      None if shout else max(48, box[2] - box[0] - 28))
        speech._paint(k, box, tip, rows, size, font, mono)
    finally:
        speech.SHOUT[0] = False
    return box, tip


def compose(cam, draw_people, line=None, v13_name="s2b", gifts=False):
    """The frame, with the held-prop hands by the canon's rows (ss14_hands) and the two hand checks on it."""
    sc = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)              # scrap pass: which hand will hold a prop
    with SH.collecting(), sh.frame(), sh.shot(v13_name), mid.frame(v13_name):
        draw_people(kit.Ctx(cairo.Context(sc), 0))
        del sh._LATE_CMP[:]
    del SH.LOG[:]
    s = _compose_raw(cam, draw_people, line, v13_name, gifts)
    for f in SH.faults_two_shapes():
        B.FAULTS.append((B.KEY[0], "hands", f))
    for n, o in LAST_OUTS[0].items():
        for hx, hy in o.get("hands", ()):
            x, y = B.scr(cam, hx, hy)
            if not (0 <= x < W and 0 <= y < H):
                continue
            if not any(math.hypot(e[1] - x, e[2] - y) < 1.5 * e[3] for e in SH.LOG):   # a grip's centre sits off the wrist
                B.FAULTS.append((B.KEY[0], "hands", "HAND missing: %s's hand at (%d, %d) is not drawn" % (n, x, y)))
    log = list(SH.LOG)
    SH.RECOLOR[0] = {}                                             # each hand in its own flat colour, counted
    try:
        a = _compose_raw(cam, draw_people, None, v13_name, gifts)
        seen = SH.count_visible(a, W, H)
        for (kx, ky), px in seen.items():
            x, y = kx * 6, ky * 6
            if not (0 <= x < W and 0 <= y < H):
                continue
            wd = min(log, key=lambda e: math.hypot(e[1] - x, e[2] - y))[3] if log else 20
            clasp = [p2 for (k2x, k2y), p2 in seen.items() if (k2x, k2y) != (kx, ky)
                     and math.hypot(k2x * 6 - x, k2y * 6 - y) < 1.2 * wd]
            if clasp and px + clasp[0] >= 0.60 * wd * wd:            # her two hands clasped: one over the other is the
                continue                                           # pose (v13's), the pair must show as two hands' worth
            if px < 0.30 * wd * wd:
                B.FAULTS.append((B.KEY[0], "hands", "HAND hidden: %d px of a %.0f px hand show at (%d, %d)" % (px, wd, x, y)))
    finally:
        SH.RECOLOR[0] = None
    return s


def _compose_raw(cam, draw_people, line=None, v13_name="s2b", gifts=False):
    """The room through `cam`, the wall dressing, the counter, the gifts, the people (v13's rigs) and, for a line,
    the box: (speaker key in the people's outputs, rig kind, text, mono, shout)."""
    back, desk = S.layers([cam])[0]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_surface(back, 0, 0); c.paint()
    c.save(); S.cam(c, *cam); S.wall_dressing(k); c.restore()
    c.set_source_surface(desk, 0, 0); c.paint()
    with sh.frame(), sh.shot(v13_name), mid.frame(v13_name):
        c.save(); S.cam(c, *cam)
        if gifts:
            S.gifts(k)
            B.barred_on_gift(k)
        outs = draw_people(k) or {}
        LAST_OUTS[0] = outs
        flush_mirror(k)
        c.restore()
    pop = SM.bubble_scale() if line else None
    if line and pop is not None and pop < 1.0:              # the pop: the box drawn alone, scaled about its centre
        key, kind, text, mono, shout = line
        o = outs[key]
        pt = o["screen"] if kind == "ROBOT" else o["head"]
        hx, hy = B.scr(cam, *pt)
        head = (hx, hy, V.FACE_R[kind] * V.SC[kind] * cam[2])
        hs = V.hands_scr([(x, y, KIND[n]) for n, oo in outs.items() for x, y in oo.get("hands", ())], cam)
        scalp = (head[0], head[1] - head[2] * 0.88) if kind == "DON" else None
        bs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        box, tip = line_box(kit.Ctx(cairo.Context(bs), 0), text, head, (hx, hy) if kind == "ROBOT" else None, scalp, hs,
                            V.keep_clear(cam), mono, shout)
        if pop > 0:
            cx_, cy_ = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
            c.save(); c.translate(cx_, cy_); c.scale(pop, pop); c.translate(-cx_, -cy_)
            c.set_source_surface(bs, 0, 0); c.paint(); c.restore()
        line = None                                         # the gates read the box at rest (pop 1)
    elif pop is None:
        line = None
    if line:
        key, kind, text, mono, shout = line
        o = outs[key]
        pt = o["screen"] if kind == "ROBOT" else o["head"]
        hx, hy = B.scr(cam, *pt)
        head = (hx, hy, V.FACE_R[kind] * V.SC[kind] * cam[2])
        mouth = (hx, hy) if kind == "ROBOT" else None
        s.flush()
        before = B.gate.snapshot(s)
        hs = V.hands_scr([(x, y, KIND[n]) for n, oo in outs.items() for x, y in oo.get("hands", ())], cam)
        scalp = (head[0], head[1] - head[2] * 0.88) if kind == "DON" else None
        box, tip = line_box(k, text, head, mouth, scalp, hs, V.keep_clear(cam), mono, shout)
        hf = V.hand_fault(box, tip, hs)
        if hf:
            B.FAULTS.append((B.KEY[0], text, hf))
        s.flush()
        fill = speech.SHOUT_FILL if shout else (speech.TINT if mono else None)
        for f in B.gate.check(s, box, tip, [head], before=before, avoid=V.keep_clear(cam), fill=fill,
                                above=scalp):
            B.FAULTS.append((B.KEY[0], text, f))
        ft = V.full_type(k, text, box, mono, shout)
        if ft:
            B.FAULTS.append((B.KEY[0], text, ft))
    return s


_CAM = {}


def cam_of(lab, hands=()):
    if SM.TIME[0] is not None and lab in _CAM:              # animating: the shot's camera does not move
        return _CAM[lab]
    _CAM[lab] = _cam_of(lab, hands)
    return _CAM[lab]


def _cam_of(lab, hands=()):
    for l in V.LINES:
        if l[0] == lab:
            lab_, t, spk, text, present, mono, shout = l
            return V.solve(spk, present, text, mono, shout, present is V.L or lab == "L11", hands)
    raise KeyError(lab)


def _push_args(lab):
    for l in V.LINES:
        if l[0] == lab:
            _l, t, spk, text, present, mono, shout = l
            return spk, present, present is V.L or lab == "L11", V.HANDS_NOW[0]
    raise KeyError(lab)


def line_shot(lab, people, key, kind, text, mono=False, shout=False, v13_name="s2b", gifts=False):
    def make():
        V.HANDS_NOW[0] = room_hands(people, v13_name)
        cam = cam_of(lab, V.HANDS_NOW[0])
        if cam is not None and SM.push_z(lab) != 1.0:           # the slow push (grill Q3): z up about the frame centre,
            pz = SM.push_z(lab)                                  # its frame gated like the board's (whole or out)
            pc = (cam[0], cam[1], cam[2] * pz)                   # about the frame's centre
            if not V.frame_ok(pc, *_push_args(lab)):
                B.FAULTS.append((B.KEY[0], text, "PUSH frame breaks the set rules at z x%.3f" % pz))
            cam = pc
        if cam is None:
            B.FAULTS.append((B.KEY[0], text, "NO CAMERA"))
            return cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        return compose(cam, people, (key, kind, text, mono, shout), v13_name, gifts)
    return make


# ---------------------------------------------------------------- the people, v13's poses, faces turned to v14's marks
def p_whisper(k):
    o = B.pam(k, pose=ps.POSE_WHISPER, face="neutral", look=(-1, 0), lean=4, lips=None)
    sb.lipstick_in_hand(k, o, B.SC["PAM"], 1.0)
    return {"pam": o}


def p_sofia_lips(k):
    return {"sofia": B.sofia(k, "compact", "knowing", look=(1, 0.1), compact_open=1.0)}


def p_pam_apply(k):
    return {"pam": B.pam(k, pose="stand", face="neutral", look=(-1, 0.1), apply=True)}


def p_two(k):
    o2 = B.sofia(k, "compact", "neutral", look=(1, 0.1), compact_open=1.0)
    o = B.pam(k, pose=ps.POSE_WHISPER, face="neutral", look=(-1, 0), lean=4, lips=None)
    sb.lipstick_in_hand(k, o, B.SC["PAM"], 1.0)
    return {"pam": o, "sofia": o2}


def p_don_shout(k):
    return {"don": B.don(k, "DON_DOOR", ds.POSE_WIDE_CARD, "showman", card="hand")}


def p_door_thunk(k):
    r = B.robot(k, "ROBOT_DOOR", rs.POSE_CLIP, "tick")
    hx, hy = r["hands"][1]
    rs.clipboard(k, hx + 6 * B.SC["ROBOT"], hy - 4 * B.SC["ROBOT"], 1.2 * B.SC["ROBOT"], True, 42)
    d = B.don(k, "DON_DOOR", ds.POSE_WIDE_CARD, "showman", card="hand")
    return {"don": d, "robot": r}


def p_glasses(k):
    d = B.don(k, "DON", "stand", "smug", look=(-1, 0.4), shades="down", lean=-8)
    o = B.pam(k, pose=ps.POSE_GLASSES_OUT, face="hopeful", look=(1, -0.35), glasses="hand", lean=2)
    return {"pam": o, "don": d}


def v13_clock(t13):
    """Set ss_sb.RAW_T (the storyboard clock v13's shot patches read) for v13 film time t13, the way v13 itself does:
    by drawing that v13 frame on a scrap surface (engine_v sets the clock while it draws)."""
    import engine_v
    import ss_anim6 as A
    import ss_sb as sb_
    engine_v.render(A, int(round(t13 * 30)), cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960))
    return sb_.RAW_T


def p_glasses_live(k):
    """Tomas 14 Dec ("0:11 kabo pam ranka, tu ismetei, kai ji nusiima akinius"): v13's own glasses-off in the canon room,
    not board v2's still. ss_sb's Pam and Don (s4b's patches: ss_glasses63's canon pinch reach, grip, forward, out,
    held; ss_hands6's walk-in) at their v14 marks and scales, on v13's storyboard clock (v13_clock)."""
    if SM.TIME[0] is None:
        return p_glasses(k)
    tl = sb.RAW_T - 8.0                                      # s4b's clock (ss_glasses63.patch reads the same)
    d = None
    if tl > 0.7:
        lean = -8.0 * SM._ease((tl - 0.8) / 0.4) if tl > 0.8 else 0.0
        x, f = S.MARK["DON"]
        d = sb.ds.don(k, x, f, B.SC["DON"], "stand", "smug", look=(-1, 0.4), shades="down", lean=lean)
    x, f = S.MARK["PAM"]
    o = sb.ps.pam(k, x, f, B.SC["PAM"], ps.POSE_GLASSES_OUT if tl >= 0.7 else "stand", "hopeful",
                  look=(1, -0.35), glasses="hand", lean=2)
    out = {"pam": o}
    if d is not None:
        out["don"] = d
    return out


def p_pam_bring(k):
    return {"pam": B.pam(k, pose=ps.POSE_SHY, face="hopeful", look=(1, -0.1), glasses="chain", lean=4)}


def p_don(face, look):
    def f(k):
        return {"don": B.don(k, "DON", "stand", face, look=look, shades="down")}
    return f


def p_robot_door(face, talk=0.0):
    def f(k):
        return {"robot": B.robot(k, "ROBOT_DOOR", "stand", face, talk=talk)}
    return f


def p_pam_ask(k):
    return {"pam": B.pam(k, pose=ps.POSE_SHY, face="incredulous", look=(1, 0.3), glasses="chain")}


def p_wide(face_r):
    def f(k):
        r = B.robot(k, "ROBOT", "stand", face_r)
        d = B.don(k, "DON_END", "stand", "smug", look=(-1, -0.2), shades="down")
        o = B.pam(k, pose=ps.POSE_SHY, face="incredulous", look=(1, 0.3), glasses="chain")
        return {"pam": o, "don": d, "robot": r}
    return f


def door_burst(base):
    def make():
        s = base()
        cam = CAMV2["3"]
        k = kit.Ctx(cairo.Context(s), 0)
        x, y = B.scr(cam, *S.MARK["ROBOT_DOOR"])
        xb.burst(k, "THUNK", min(x - 40, 390), y - 200, B.T1, 0, size=34)
        return s
    return make


THUNK_AT = 10.85                                   # v13 seconds: the THUNK shot's first frame (the animatic)


def robot_thunk():
    """Option A (14 Dec): the THUNK as the robot's own single at the door (L10's camera), its screen the green tick:
    the two-shot at the door cut a sign at every size."""
    V.WHOLE[:] = []; V.PROPS[:] = []                       # no held card or mirror in this shot
    cam = cam_of("L10")
    s = compose(cam, p_robot_door("tick"), None, "s3b")
    k = kit.Ctx(cairo.Context(s), 0)
    # Tomas 14 Dec ("Uzdengia ranka!"): the burst sits on clear wall, never over a hand or the screen. Its drawn
    # extent is measured on a scrap surface, then the first spot near the robot that clears every hand and the face.
    sc = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    xb.burst(kit.Ctx(cairo.Context(sc), 0), "THUNK", 270, 480, B.T1, 0, size=34)
    sc.flush()
    import numpy as np
    import ss14_hi
    a = ss14_hi.logical(sc)[:, :, 3]                       # 540 grid at 1080 too
    ys, xs = np.nonzero(a)
    l, r, t, b = xs.min() - 270, xs.max() - 270, ys.min() - 480, ys.max() - 480
    outs = {}
    sc2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
    with sh.frame(), sh.shot("s3b"), mid.frame("s3b"):
        o = p_robot_door("tick")(kit.Ctx(cairo.Context(sc2), 0))["robot"]
    hs = V.hands_scr([(x, y, "ROBOT") for x, y in o["hands"]], cam)
    fx, fy = B.scr(cam, *o["screen"])
    face = (fx, fy, V.FACE_R["ROBOT"] * V.SC["ROBOT"] * cam[2])
    spot = None
    for px, py in ((134, 450), (134, 500), (134, 400), (410, 470)):
        box = (px + l, py + t, px + r, py + b)
        if box[0] < gate.SAFE[0] or box[2] > gate.SAFE[2] or box[1] < gate.SAFE[1] or box[3] > gate.SAFE[3]:
            continue
        if V.hand_fault(box, None, hs) or gate._over_face(box, face) or gate._overlap(box, gate.RAIL):
            continue
        spot = (px, py)
        break
    if spot is None:
        B.FAULTS.append((B.KEY[0], "THUNK", "NO clear wall for the burst"))
        return s
    ws = SM.thunk_word_scale()                             # the word on the impact frame: 70 -> 115 -> 103 -> 100 %
    if ws is not None:
        c_ = k.c
        c_.save(); c_.translate(spot[0], spot[1]); c_.scale(ws, ws); c_.translate(-spot[0], -spot[1])
        xb.burst(k, "THUNK", spot[0], spot[1], B.T1, 0, size=34)
        c_.restore()
    return s


def v13_sofia_left(t):
    """v13's close-up of Pam (s7b) with the soft Sofía behind her on v14's side, a little left of Pam (Tomas 14 Dec:
    "tegul buna sofia sone"; in v14's room she stands at x 470, left of Pam at 640). v13 drew her at x + 82 of the
    98-wide panel (the right, the old geography); here at x + 16, at the left edge, the edge cutting her face as v13's
    right edge did (Tomas: "gali kirsti jos veida"). Same size, blur and look (toward Pam); nothing else changes."""
    import ss_set_sheet as v13set
    orig = v13set.soft_sofia

    def left(k, x, face="eyebrow", look=(0.8, 0)):
        return orig(k, x - 66, face, look)
    v13set.soft_sofia = left
    try:
        return B.v13(t)
    finally:
        v13set.soft_sofia = orig


BRAND_GREEN = (0x2B / 255, 0xB6 / 255, 0x73 / 255)   # brand.GREEN, the UptimeZ mark's pulse (Tomas 14 Dec "A"): the
#   print's ink. v13 used the robot screen's #4CF26B, a glow for a dark screen: 1.44 contrast on the white card.


def _knob_x98(c, x, s):
    import ss_mid62 as mid_
    kx, ky = c.user_to_device(x + 3.5 * s, 0)
    c.save(); c.set_matrix(mid_._M98[0]); tx = c.device_to_user(kx, ky)[0]; c.restore()
    return tx


def v13_stamps(t, line=None):
    """v13 30.14-34.14 (the three stamps): the robot itself holds every stamp (ss14_stamp_owner)."""
    import ss_mid62 as mid_
    import ss_sb as sb_
    import ss14_stamp_owner as so
    o_arm = mid_._arm_to

    def arm(k, x, y, s, shoulder):
        if mid_._M98[0] is None:
            return
        c = k.c
        dx, dy = c.user_to_device(x + 3.5 * s, y - 44 * s)
        c.save(); c.set_matrix(mid_._M98[0])
        tx, ty = c.device_to_user(dx, dy)
        nm = [f.__name__ for a, b, f in sb_.PANELS if a <= sb_.RAW_T < b]
        nm = so.shot(nm[0] if nm else "s13b", tx)
        t0 = [a for a, b, f in sb_.PANELS if f.__name__ == nm][0]
        so.draw(k, nm, tx, so.lift(nm, ty), sb_.RAW_T - t0)                     # the stamp was drawn lifted the same way
        c.restore()
    import robot_ss as rs_
    o_stamp = rs_.stamp_prop

    def stamp(k, x, y, s=1.0, state="up", rot=0.0, seed=0):        # half the lift (ss14_stamp_owner.TRAVEL)
        if mid_._M98[0] is not None:
            c = k.c
            nm = [f.__name__ for a, b, f in sb_.PANELS if a <= sb_.RAW_T < b]
            nm = nm[0] if nm else "s13b"
            if nm in so.PLACE:
                nm = so.shot(nm, c.user_to_device(x, y)[0] * 0 + _knob_x98(c, x, s))
                kx, ky = c.user_to_device(x + 3.5 * s, y - 44 * s)
                c.save(); c.set_matrix(mid_._M98[0]); tx, ty = c.device_to_user(kx, ky)
                nx, ny = c.user_to_device(tx, so.lift(nm, ty)); c.restore()
                ux, uy = c.device_to_user(nx, ny); ux0, uy0 = c.device_to_user(kx, ky)
                y += uy - uy0
        return o_stamp(k, x, y, s, state, rot, seed)
    mid_._arm_to = arm
    rs_.stamp_prop = stamp
    try:
        return v13_one_arm(t, line) if t >= 32.44 else B.v13(t, line)
    finally:
        mid_._arm_to = o_arm
        rs_.stamp_prop = o_stamp


def v13_one_arm(t, line=None):
    """Tomas 14 Dec ("kodel du stampai deda viena robot ranka, o trencia kita"): v13's third stamp (s13b) drew its own
    arm, one straight bone from a white body in the corner, while stamps 1 and 2 (s11b, s12b) hang on ss_mid62's
    two-bone arm from the same corner. Here s13b's stamp is carried by that same arm (ARM_SHOTS / ARM_SHOULDER, the
    elbow up, the same bones and grey), and its own body, bone and knob are not drawn. Nothing else changes."""
    import ss_mid62 as mid_
    import props_ss as props
    import ss_sb as sb_
    o_shots, o_sh = mid_.ARM_SHOTS, dict(mid_.ARM_SHOULDER)
    o_soft, o_ell = props.soft, kit.ellipse
    mid_.ARM_SHOTS = o_shots + ("s13b",)
    mid_.ARM_SHOULDER["s13b"] = mid_.ARM_SHOULDER["s11b"]

    def soft(c, fn, r):
        if getattr(fn, "__name__", "") == "fg":
            return None                                       # s13b's own arm and body
        return o_soft(c, fn, r)

    def ell(k, x, y, rx, ry, col, *a, **kw):
        if tuple(col) == (0.60, 0.62, 0.66) and abs(rx - 5.5) < 1e-6:
            return None                                       # its own knob
        import waiter_kit as w
        if tuple(col) == tuple(w.BODY) and abs(rx - 7) < 1e-6 and abs(x - 14) < 1e-6 and abs(y - 34) < 1e-6:
            return None                                       # its own cuff (ss_anim5.s13_new)
        return o_ell(k, x, y, rx, ry, col, *a, **kw)
    o_s13 = sb_.s13b

    def s13b(k, t_, tl):                                      # ss_anim5.s13_new draws s13b's fg sharp itself, so the
        o2 = props.soft                                       # skip goes on inside its call
        props.soft = soft
        try:
            return o_s13(k, t_, tl)
        finally:
            props.soft = o2
    sb_.s13b = s13b
    props.soft, kit.ellipse = soft, ell
    t = max(t, S13_ARM_T0)                                    # lesson 926: shorten the travel; v13's first three
    try:                                                      # drawings lift the knob to 67 deg at the elbow (FOLD)
        return B.v13(t, line)
    finally:
        mid_.ARM_SHOTS = o_shots
        mid_.ARM_SHOULDER.clear(); mid_.ARM_SHOULDER.update(o_sh)
        props.soft, kit.ellipse = o_soft, o_ell
        sb_.s13b = o_s13


_S13_T0 = [0.0]
S13_ARM_T0 = 32.60     # v13 s: stamp 3's first drawing with the elbow inside the corridor (74-145 deg, lesson 268)


def _s13_start():
    import ss_sb as sb_
    for t0, t1, fn in sb_.PANELS:
        if fn.__name__ == "s13b":
            return t0
    return 0.0


_S13_T0[0] = _s13_start()


def v13_approved(t, line):
    """The APPROVED insert with the print as Tomas picked it (grill Q5, 14 Dec: solid, 2x, mid-card): v13's print was a
    green outline at IMP_K 0.55 right of centre (33 x 8 units on the 80-wide card, "pale"). Here: a filled green box,
    white letters, twice the size (66 x 17), centred across the card in its lower white band (y 18-41), clear of
    TO / FROM written above it (v9's audit: the stamp over the handwriting). v13's other drawing is unchanged; the
    held +1 s belongs to the render's timing, not to this still."""
    import ss_mid62 as mid_
    import ss_anim4 as M4
    import robot_ss as rs
    orig = mid_._s15_card

    def patched():
        out = orig()
        (mod, name, o_card, _new), = out

        def card(k, x, y, s, lift):
            if s != 1.0:
                return o_card(k, x, y, s, lift)
            _new(k, x, y, s, None)                          # v13's taller card, no print
            if lift is not None and lift < 1:
                c = k.c
                ks = mid_.IMP_K * 2.0
                c.save(); c.translate(x, y + 29.5 * s); c.rotate(-0.10); c.scale(ks * s, ks * s)
                c.set_source_rgb(*BRAND_GREEN); c.rectangle(-30, -8, 60, 15); c.fill()
                c.set_source_rgb(1, 1, 1)
                c.select_font_face("Inter", 0, 1); c.set_font_size(10.5); e = c.text_extents("APPROVED")
                c.move_to(-e.x_advance / 2, 4); c.show_text("APPROVED")
                c.restore()
        return [(mod, name, o_card, card)]
    mid_._s15_card = patched
    o_stamp, o_arm = rs.stamp_prop, mid_._arm_to
    tau = V14_T[0]
    up = tau is not None and tau >= APPR_UP[0]

    def stamp(k, x, y, s=1.0, state="up", rot=0.0, seed=0):
        if REC is not None and abs(t - 39.50) < 1e-6:
            REC.update(m=k.c.get_matrix(), x=x, y=y, s=s, rot=rot, seed=seed)
        if up:
            return None                                       # from here the lift is drawn below
        return o_stamp(k, x, y, s * APPR_K, state, rot, seed)
    rs.stamp_prop = stamp
    mid_._arm_to = lambda *a, **kw: None                     # Tomas 14 Dec: no arm here, "kartotinis veiksmas"
    try:
        surf = B.v13(t, line)
    finally:
        mid_._s15_card = orig
        rs.stamp_prop, mid_._arm_to = o_stamp, o_arm
    if up:
        _appr_lift(surf, tau)
    return surf


# Tomas 14 Dec ("didinam antspauda ir rankos nera, nes cia jau kartotinis veiksmas"): the APPROVED insert's stamp
# 1.25x, no arm (lesson 1060: the owner, or no arm at all); after the print it rises off it and slowly up out of the
# frame through the held print (rules-motion 2: the hold keeps moving; the print stays down, as picked in Q5)
APPR_K = 1.25
APPR_UP = (37.97, 38.22, 40.45)        # v14 s: off the print / 90 px above it / out of the top at the shot's cut
APPR_DRIFT = 0.45                       # it leaves up and to the right, clear of the line's card at the top left
V14_T = [None]                          # the render's own time (ss14_animatic sets it in this shot; the hold repeats t)
REC = {}


def _appr_lift(surf, tau):
    import cairo
    import robot_ss as rs
    if "m" not in REC:
        V14_T[0], keep = None, V14_T[0]
        try:
            v13_approved(39.50, ("card", "You're welcome.", "HR"))
        finally:
            V14_T[0] = keep
    a, b, e = APPR_UP
    if tau < b:
        u = (tau - a) / (b - a); lift = 90 * (1 - (1 - u) ** 2)
    else:
        u = min(1.0, (tau - b) / (e - b)); lift = 90 + 760 * u ** 1.3
    c = cairo.Context(surf)
    m = cairo.Matrix(*REC["m"]).multiply(cairo.Matrix(1, 0, 0, 1, APPR_DRIFT * max(0.0, lift - 90), -lift))
    c.set_matrix(m)
    import kit as kit_
    rs.stamp_prop(kit_.Ctx(c, 0), REC["x"], REC["y"], REC["s"] * APPR_K, "up", REC["rot"], REC["seed"])


KEYS = [
    ("0.0", "CU Pam: frame 0 (v13)", lambda: B.v13(0.0)),
    ("1.6", "L1 Pam", line_shot("L1", p_whisper, "pam", "PAM", "Sofía… do you think I could pull off nude?", v13_name="s1")),
    ("3.0", "L2 Sofía", line_shot("L2", p_sofia_lips, "sofia", "SOFIA", "On your lips, Pam.")),
    ("5.3", "L3 Pam", line_shot("L3", p_pam_apply, "pam", "PAM", "Would Don notice?")),
    ("6.5", "L4 Sofía", line_shot("L4", p_sofia_lips, "sofia", "SOFIA", "Don notices mirrors.")),
    ("9.0", "L5 Don (shout)", line_shot("L5", p_don_shout, "don", "DON", "Secret Santa! HR-approved!", shout=True,
                                         v13_name="s3b")),
    ("9.8", "Robot at the door: THUNK (reaction)", robot_thunk),
    ("12.5", "4 Glasses out (reaction)", lambda: compose(CAMV2["4"], p_glasses_live, None, "s4b")),
    ("13.6", "Glasses insert: card DON (v13)", lambda: B.v13(13.6, ("card", "Agent Santa. Licensed to gift.", "DON"))),
    ("16.0", "L7 Pam", line_shot("L7", p_pam_bring, "pam", "PAM", "Don… what would you like Santa to bring?", v13_name="s5b")),
    ("18.2", "L8 Don", line_shot("L8", p_don("smug", (-1, 0)), "don", "DON", "Sofía.", v13_name="s5b")),
    ("19.8", "L9 Don", line_shot("L9", p_don("smug", (-1, 0)), "don", "DON", "Or a full-length mirror.", v13_name="s5b")),
    ("21.8", "CU Pam (v13, Sofía behind her, left)", lambda: v13_sofia_left(21.8)),
    ("24.5", "Writing insert (v13)", lambda: B.v13(24.5)),
    ("26.5", "CU Pam kiss (v13)", lambda: B.v13(26.5)),
    ("27.5", "L10 robot", line_shot("L10", p_robot_door("eager"), "robot", "ROBOT", "Personal data detected. Anonymizing.",
                                     mono=True, v13_name="s15b")),
    ("32.5", "Bars insert (v13)", lambda: B.v13(32.5)),
    ("34.6", "L11 Pam", line_shot("L11", p_pam_ask, "pam", "PAM", "Will Don get it?", v13_name="s15b", gifts=True)),
    ("35.4", "L12 robot", line_shot("L12", p_robot_door("proud", 0.6), "robot", "ROBOT", "He won't.", mono=True,
                                     v13_name="s15b")),
    ("36.0", "7 Wide (reaction)", lambda: compose(CAMV2["7"], p_wide("eager"), None, "s15b", gifts=True)),
    ("40.0", "APPROVED insert: card HR (v13, the print solid 2x mid-card)",
     lambda: v13_approved(40.4, ("card", "You're welcome.", "HR"))),
    ("41.5", "7 Last wide (reaction)", lambda: compose(CAMV2["7"], p_wide("tick"), None, "s15b", gifts=True)),
    ("42.4", "CU Pam: the end (v13)", lambda: B.v13(42.4)),
]


def main(d):
    frames = B.build(KEYS)
    if B.FAULTS:
        for f in B.FAULTS:
            print("FAULT", *f)
        print("faults: %d. NOTHING WRITTEN." % len(B.FAULTS))
        sys.exit(1)
    os.makedirs(d, exist_ok=True)
    for t, lab, f in frames:
        f.write_to_png(os.path.join(d, "ss14_b2_%05.1f.png" % float(t)))
    B.sheet(os.path.join(d, "ss14_board_v2.png"), frames)
    print("written: %d frames" % len(frames))


def selftest_hands_shout():
    """Planted faults must stop the board: a box on a hand, a tail across a hand, a shout too tight for its text."""
    sc = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
    k = kit.Ctx(cairo.Context(sc), 0)
    bad = []
    if not V.hand_fault((100, 100, 300, 200), (150, 215), [(200, 150, 30)]):
        bad.append("a box over a hand passed")
    if not V.hand_fault((100, 100, 300, 200), (150, 240), [(150, 228, 12)]):
        bad.append("a tail across a hand passed")
    if not V.shout_fit(k, "Secret Santa! HR-approved!", (0, 0, 262, 104)):
        bad.append("a shout too tight for its text passed")
    for b in bad:
        print("SELFTEST", b)
    return not bad


if __name__ == "__main__":
    if not B.selftest() or not selftest_hands_shout():
        sys.exit(1)
    main(sys.argv[1] if len(sys.argv) > 1 else "../secret-santa")


# ---------------------------------------------------------------- the last CU (Tomas 14 Dec, set sheet v1 pick:
# "in the last CU Pam lets the barred tag drop out of frame", replacing the shredder): the barred tag (as in the
# stare, shot 14) slips out of her hand and falls out of the bottom; her empty hand goes down; it comes back up with
# a new signed tag; the last drawing is frame 0 (the loop, rules-loops 0: "bring a new one"). Her hand is v13's own
# wrap_palm (ss_anim6.tag_in_hand), drawn with no tag while empty: no new hand.
END_HOLD, END_DROP, END_DOWN, END_UP = 0.08, 0.48, 0.64, 0.86   # cold test v14i 2/2: the 2-drawing fall was missed   # tl (s): barred held / fallen / hand gone / new tag up
END_BARS = ("to", "from", "kiss")
END_OUT = 90.0                                                   # units: below the frame's bottom


def _ending14(k, tl):
    import ss_anim6 as A6
    import ss6_props as p6
    import kit as kit_
    c = k.c
    if tl >= END_UP:
        return A6.opening(kit_.Ctx(c, 0), 0.0)
    c.set_source_rgb(*A6.PINK); c.rectangle(-2, -2, 102, 180); c.fill()
    # cold test v14i 2/2 ("why does she smile at the barred tag?"): hurt while it falls, her eyes after it; then the
    # v13 end's own faces (hopeful, decide) as the new one comes up
    if tl < END_DOWN:
        face = "pressed" if tl < END_HOLD else "hurt"
        look = (0.1, 1.0)
    else:
        face = "hopeful" if tl < END_UP - 0.08 else "decide"
        look = (0.1, 0.6 * (1 - (tl - END_DOWN) / (END_UP - END_DOWN)))
    A6._face(k, A6.CAM_S, A6.CAM_FEET, face, look)
    x, y, sc, rot = A6.HELD
    if tl < END_DOWN:
        hand_dy = END_OUT * A6.ease(max(0.0, tl - END_DROP) / (END_DOWN - END_DROP))     # the empty hand goes down
        if tl < END_HOLD:
            A6.tag_in_hand(k, x, y, sc, rot, lambda: p6.tag6(k, x, y, sc, rot=rot, bars=END_BARS, state="kissed"))
            return
        u = (tl - END_HOLD) / (END_DROP - END_HOLD)                                      # it falls, turning a little
        fall = 170.0 * u ** 1.6
        if u < 1:
            p6.tag6(k, x, y + fall, sc, rot=rot + 0.5 * u, bars=END_BARS, state="kissed")
        A6.tag_in_hand(k, x, y + hand_dy, sc, rot, lambda: None)
        return
    u = A6.ease((tl - END_DOWN) / (END_UP - END_DOWN))                                    # up with a new one
    A6._held(k, "signed", dy=END_OUT * (1 - u))


def _install_ending():
    import ss_anim6 as A6
    if getattr(A6, "_ending14", False):
        return
    A6.ending = _ending14
    A6._ending14 = True


_install_ending()


# Tomas 14 Dec, cold test v14i (2/2 "a different person?": glasses in the wides, none in the close-ups): her folded
# readers on the chain sat under her crossed arms (a white crescent, "a bowl"). Here they hang higher and 1.5x, in the
# open V of her chest above the arms, so the glasses she took off at 0:11 stay on screen (lesson 305: plants 2-3x bigger).
CHAIN_AT = (2.0, 104.0, 1.4)


def _chain_glasses14(k, x, y, seed=0):
    import math as m_
    import pam_mf as pm
    from kit import INK
    c = k.c
    dx, dy, sc = CHAIN_AT
    gx, gy = x + dx, y + dy
    c.set_source_rgb(*pm.GOLD)
    for sx in (-1, 1):
        x0, y0 = x + sx * 40, y + 14
        x1, y1 = gx + sx * 13 * sc, gy - 6 * sc
        for i in range(12):
            t = i / 11
            bx = x0 + (x1 - x0) * t - sx * 5 * m_.sin(m_.pi * t)
            by = y0 + (y1 - y0) * t + 4 * m_.sin(m_.pi * t)
            c.arc(bx, by, 1.5, 0, 2 * m_.pi); c.fill()
    c.save(); c.translate(gx, gy); c.rotate(-0.12); c.scale(1.25 * sc, 1.25 * sc)
    for ox in (-8, 8):
        pm.half_moon(c, ox, -5, 22, 9)
        c.set_source_rgba(0.93, 0.97, 1.0, 0.95); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(3.0 / sc); c.stroke()
    c.set_source_rgb(1, 1, 1); c.set_line_width(1.8 / sc); c.set_line_cap(1)
    c.move_to(-12, 2); c.line_to(-7, -3); c.stroke()
    c.restore()


def _install_chain():
    import pam_ss as ps_
    if not getattr(ps_, "_chain14", False):
        ps_.chain_glasses = _chain_glasses14
        ps_._chain14 = True


# _install_chain()   # two tries (collar height: merged with the collar; open chest: under her forearms): stopped, options to Tomas
