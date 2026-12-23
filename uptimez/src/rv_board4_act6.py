"""Approved. (E16): board v4, act VI on the canon room (14 Dec): 6.1-6.10b. 6.2 is K2 v7 (locked, a file).
Same machine as act I (rv_board4_act1.still).

Staging from K2 v7: Father stands at the throne's right, Don at its left, the robot on the cushion.
Reused, not drawn again: board v3's act VI (rv_layouts.robot_in_throne, RAISED, HIPS2, the folded chair in a clutch),
act I's 1.7 cord-and-tag drawing (6.10a), act II's Sofía with the HR card, act III's Client with the mug (the Gemini
pair), the machine's shudder, act V's dial insert.

  python3 rv_board4_act6.py   ->  ../the-review/rv_board4_act6_v1.png (+ /tmp/rv_b4_<sid>.png)
"""
import math
import os
import sys

from PIL import Image

import rv_board4_act1 as A1
import rv_board4_act2 as A2
import rv_board4_act3 as A3
import rv_board4 as B
import rv_set_bp as S
import rv_props as pr
import rv_props2 as p2
import rv_hands as rh
import rv_layouts as RL
import robot_ps as rp
import kit
import canon_enforce as CE

for _job in ("quiet", "point", "fist", "pinch", "clutch"):
    CE.job(_job)

EP = B.EP
DYF = A1.DY_FLOOR                                  # old floor to canon floor (-330)
FATHER_6 = (584 + A1.OLD2NEW[0], 800 + 38 + DYF)   # K2 v7's Father (562, 508)
DON_6 = (372 + A1.OLD2NEW[0], 800 + 58 + DYF)      # K2 v7's Don (350, 528)
DON_6R = (DON_6[0] + RL.DX_6, DON_6[1])            # 6.5-6.7: board v3's 18 nearer the throne (the finger's reach)
CAM_6W = (462, 380, 1.75)                          # W widened to hold Don and the standing Father
ROBOT_ASIDE = (498, S.FRONT)                       # 6.9: it stepped aside, between the throne and Father
STATE = dict(tag="TODAY", chair="fixed", needle="orange", mug="none")   # 15 Dec: his empty chair on its mark until 6.10b


def robot_throne(k, kind, look=(1, 0), arms=None):
    o = A1.moved(k, A1.OLD2NEW[0], A1.DY_SEAT, lambda: RL.robot_in_throne(k, kind, look, arms))
    return (o[0] + A1.OLD2NEW[0], o[1] + A1.DY_SEAT) + tuple(o[2:])


def screen_pt():
    """the robot's screen centre on the canon seat (a dry draw)."""
    import cairo
    k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)), 0)
    keep = RL.drawn
    try:
        with RL.no_badge():
            r = rp.robot(k, RL.TX + A1.OLD2NEW[0], RL.SEAT_Y + 4 + A1.DY_SEAT, RL.SC["robot"])
    finally:
        RL.drawn = keep
    return r["screen"][:2]


def father_stand(k, look=(-1, 0.2), pose=(-6, 0, 6, 0), hands=("quiet", "quiet")):
    import hands_lr
    hands_lr.figure()
    B.contact(k, FATHER_6[0], FATHER_6[1], 30)
    return rh.father(k, FATHER_6[0], FATHER_6[1], B.F_S, hands=hands, pose=pose, look=look)["head"]


def don(k, xy=DON_6, pose="stand", face="shock", look=(1, -0.5), hands=None):
    import don_ps as dp
    import hands_lr
    hands_lr.figure()
    B.contact(k, xy[0], xy[1], 34)
    return dp.don(k, xy[0], xy[1], 0.60, pose, face, look, hands=hands)


# ---- 6.1 W: the robot sits in the throne, formally: HUMAN APPROVAL REQUIRED -----------------------------------------
def s61():
    def draw(k):
        h = {"robot": robot_throne(k, "HUMAN APPROVAL REQUIRED")}
        h["father"] = father_stand(k, (-1, -0.3))
        h["don"] = don(k, face="shock", look=(1, -0.4))["head"]
        return h
    return dict(cam=CAM_6W, state=STATE, behind=[], draw=draw, hands="father: quiet, quiet; don: quiet, quiet",
                note="the robot sits in the throne, formally: HUMAN APPROVAL REQUIRED (as 3.3); Father up beside it, "
                "Don at its left")


# ---- 6.3 (Tomas A): two quick cuts: a: Sofía, the robot, Father (and Don); b: the Client with the mug and Pam ---------
def s63(key):
    pose, _ = A3._fit_catch()

    def draw(k):
        h = {}
        if key == "a":
            x, f = A2.SOF_25
            B.contact(k, x, f, 28)
            h["sofia"] = pr.sofia_ceo(k, x, f, A2.SOF_S, "stand", "knowing", look=(1, 0.4))["head"]
            h["robot"] = robot_throne(k, "APPROVER: CEO", look=(-1, 0.3))
            h["father"] = father_stand(k, (-1.4, 0.2))
            h["don"] = don(k, face="shock", look=(0, 0))["head"]   # panic read angry (as 6.7b)
        else:                                                    # Father off left (he is in a; with him the mug
            h["client"] = A3._client_catch(k, pose, (-1.6, 0.2))["head"]   # still with the mug (Tomas, 14 Dec)
        return h
    if key == "a":
        return dict(cam=(430, 380, 1.5), state=STATE, behind=[], draw=draw,
                    hands="sofia: -, -; father: quiet, quiet; don: quiet, quiet",   # 19 Dec: Sofía's Gemini cut-out (rv_gemini_hands)
                    note="a: Father turns to Don; Sofía and the robot in the throne turn to Don")
    return dict(cam=(690, 360, 2.0), state=STATE, behind=[], draw=draw, pam_look=(-1.4, 0.3), pam_face="peer",
                hands="client: quiet, point; pam: quiet, quiet",
                note="b: the Client with the mug and Pam turn to Don (off left; Father is off left too)")


# ---- 6.4-6.7 T: Don and the screen ----------------------------------------------------------------------------------
DON_65 = DON_6                                     # 15 Dec: 6.5/6.6 at K2's place (at DON_6R his head hid the hand)


TIP_POSE = [None]                    # v11 (21 Dec, Tomas "darom"): 6.5/6.6's arm by the raised-point row (aim 2 deg, tip
                                     # 0.62 of a hand short, 24 clear of his head): (-8, 0, 84, 75); None = the fit below


def _fit_tip():
    if TIP_POSE[0] is not None:
        return TIP_POSE[0], 9.2
    """Don's screen-right arm (from RAISED) whose fingertip stops a finger short of the screen's edge, the hand clear
    of his own head (15 Dec: at DON_6R the best fit sat behind it)."""
    import cairo
    import don_ps as dp
    sx, sy = screen_pt()
    r = 50 * RL.SC["robot"] * 1.16
    best = None
    for sh in range(80, 150, 3):
        for el in range(20, 70, 5):
            k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)), 0)
            pose = (-8, 0, sh, el)
            o, held = rh.without_hands(k, lambda: dp.don(k, DON_65[0], DON_65[1], 0.60, pose, "neutral", (1, -0.5),
                                                         hands=False), (1,))
            hx, hy = held[1]["dev"]; d = held[1]["d"]; n = math.hypot(*d); w = held[1]["w"]
            tx, ty = hx + d[0] / n * 1.0 * w, hy + d[1] / n * 1.0 * w
            gap = math.hypot(tx - sx, ty - sy) - r
            hdx, hdy = o["head"][0], o["head"][1]
            clear = (hx - 0.6 * w) - (hdx + 50 * 0.60)          # the hand's near edge past the head's right edge
            e = abs(gap - 8) + (0 if clear > 2 else 1000 + abs(clear))                                 # a finger short of the edge (K2's rule: >= 8 at feed)
            if best is None or e < best[0]:
                best = (e, pose, gap)
    return best[1], best[2]


def close(face, look, pose="stand", hands=None, cam=None, xy=DON_6, note="", hands_spec="don: quiet, quiet"):
    def draw(k):
        h = {"robot": robot_throne(k, "APPROVER: CEO", arms=RL.ROBOT_ARMS_6)}
        h["don"] = don(k, xy, pose, face, look, hands)["head"]
        return h
    return dict(cam=cam or (DON_6[0] + 40, 360, 2.6), state=STATE, behind=[], draw=draw, hands=hands_spec, note=note)


def s64():
    return close("confused", (1, -0.6), cam=(391, 330, 3.2),
                 note="push in on Don's eyes: for the first time he reads what he is approving")


def s65():
    pose, gap = _fit_tip()
    return close("neutral", (1, -0.5), pose, ("relax", "point"), xy=DON_65, hands_spec="don: quiet, point",
                 note="his fingertip rises toward the screen, the same gesture as 3.4, and hovers (%.0f short)" % gap)


def s66():
    pose, gap = _fit_tip()
    return close("hard", (0.6, -1.0), pose, ("relax", "point"), xy=DON_65, hands_spec="don: quiet, point",   # 15 Dec: computes
                 note="his eyes go to the robot in his throne, up to the crown: the hand freezes")


def s67():
    return close("hard", (1, -0.2), RL.HIPS2, ("fist", "fist"), cam=(DON_6[0] + 40, 380, 2.0), xy=DON_6R,
                 hands_spec="don: fist, fist", note="the hand pulls back: fists on his hips. The silence starts (2.0 s)")


# ---- 6.8: Sofía adjusts her new HR card (a cut-away inside the silence) ---------------------------------------------
def s68():
    def draw(k):
        import robot_tg as rt
        x, f = A2.SOF_25
        B.contact(k, x, f, 28)
        o_s = pr.sofia_ceo(k, x, f, A2.SOF_S, "pinch", "knowing", look=(0.4, 0.6))
        hx, hy = o_s["head"][:2]
        c = k.c
        c.save(); c.translate(hx + 12 * A2.SOF_S, hy + 118 * A2.SOF_S); c.scale(0.42, 0.42)
        rt.tg_badge(k, -29, -20, 5010)
        c.restore()
        return {"sofia": o_s["head"]}
    return dict(cam=(250, 380, 2.4), state=STATE, behind=[], draw=draw, hands="sofia: -, -",   # 19 Dec: both hands the Gemini patch (rv_board4_patch)
               
                note="Sofía adjusts her new HR card (her canon pinch on it); the silence ends")


# ---- 6.7b T: after the silence, fearful, Don's eyes up to Father (his shoulder at the frame's right edge) -------------
def s67b():
    def draw(k):
        h = {"robot": robot_throne(k, "APPROVER: CEO", arms=RL.ROBOT_ARMS_6)}
        h["father"] = father_stand(k, (-1.2, 0.4))
        h["don"] = don(k, DON_6R, RL.HIPS2, "hard", (1.4, -0.7), ("fist", "fist"))["head"]   # 15 Dec reviews: calculating, not fear
        return h
    return dict(cam=(452, 360, 1.8), state=STATE, behind=[], draw=draw,
                hands="father: quiet, quiet; don: fist, fist",
                note="calculating, not scared: Don's eyes up to Father (his shoulder at the right edge): DON, dry: \"...Tomorrow?\"")


# ---- 6.9 W: the robot rises stiffly out of the throne and steps aside -------------------------------------------------
def s69():
    def draw(k):
        B.contact(k, ROBOT_ASIDE[0], ROBOT_ASIDE[1], 26)
        with RL.no_badge():
            o = rp.robot(k, ROBOT_ASIDE[0], ROBOT_ASIDE[1], 0.48, look=(1, 0))
        h = {"robot": o["head"]}
        h["father"] = father_stand(k, (-1, 0.1))
        h["don"] = don(k, DON_6R, RL.HIPS2, "neutral", (1, -0.2), ("fist", "fist"))["head"]
        return h
    return dict(cam=CAM_6W, state=STATE, behind=[], draw=draw, hands="father: quiet, quiet; don: fist, fist",
                note="the robot rises slowly and stiffly out of the throne, formal to the last, and steps aside")


# ---- 6.9b I: the dial in the red, the machine shudders, nobody looks ------------------------------------------------
def s69b():
    MX, MY, MS = A3.MX, A3.MY, A3.MS
    cx, cy = MX + p2.DIAL[0] * MS, MY + p2.DIAL[1] * MS
    return dict(cam=(cx - 8, cy + 4, 7.0), state=dict(STATE, needle="red"), behind=[],
                draw=lambda k: (A3.shudder(k), {})[1], insert=True, hands="pam: -, -",
                note="the dial: the needle in the red; the machine shudders; nobody looks")


# ---- 6.10a T: Father, saying nothing, turns the tag at the crown: TODAY -> TOMORROW (act I's 1.7 drawing) ------------
def s610a():
    sp = A1.SHOTS["1.7a"]()
    sp["note"] = "Father, saying nothing, turns the tag at the crown: REVIEW · TODAY → REVIEW · TOMORROW (act I's 1.7a)"
    sp["state"] = dict(sp["state"], needle="red")
    return sp


# ---- 6.10b L: he leaves with his folded chair; the report's tail stays on the floor; Don watches ----------------------
FATHER_OUT = (628, S.FRONT)


def s610b():
    def draw(k):
        import dh_cast as dc
        c = k.c                                               # the spilled tail on the floor (5.2's run, left behind)
        c.save(); c.rectangle(0, S.FRONT + 4, 2000, 200); c.clip()     # try 2: the floor run only (its hanging
        c.translate(468, S.FRONT + 18); p2.report(k, 0, -60, 0.6, u=1.0); c.restore()   # column stood up on its own)
        B.contact(k, FATHER_OUT[0], FATHER_OUT[1], 30)
        o, held = rh.without_hands(k, lambda: dc.father(k, FATHER_OUT[0], FATHER_OUT[1], B.F_S, pose=(-30, 20, 30, -40),
                                                        look=(1, 0)), (0, 1))
        import rv_gemini_hands as gh
        gem = "F6" in gh.POSES_ON                              # 20 Dec (step 7, G5): both hands = the Gemini paint
        if gem:
            pc = gh.props_only(); pc.__enter__()
        try:
            RL.held_sheet(k, held[1], lambda k_, P: p2.report(k_, P[0], P[1] + 20 * 0.7, 0.7, u=0.0),
                          "the report", 22, 32, pose="PINCH")      # 15 Dec: he leaves with it (script 6.10b)
            RL.held_sheet(k, held[0], lambda k_, P: p2.chair(k_, P[0], P[1] + 150 * B.CS * 0.9 - 2, B.CS * 0.9, "folded"),
                          "the folded chair", 14, 130)
        finally:
            if gem:
                pc.__exit__(None, None, None)
        if gem:
            gh.lay(k, "F6", FATHER_OUT[0], FATHER_OUT[1], B.F_S)
        h = {"father": o["head"]}
        h["don"] = don(k, DON_6R, RL.HIPS2, "neutral", (1, 0), ("fist", "fist"))["head"]
        return h
    return dict(cam=(520, 374, 1.26), state=dict(STATE, needle="red", tag="TOMORROW", chair="none"), behind=[], draw=draw,
                hands="father: clutch, sheet_hold; don: fist, fist; pam: quiet, quiet",
                note="he leaves with his chair folded and the report, the invoice in his pocket; the report's tail stays on the floor; "
                "Don watches him go")


def s62():
    return dict(file=os.path.join(EP, "rv_K2_v7.png"), note="K2 v7 (locked): Father's finger toward the screen; it "
                "changes to APPROVER: CEO with Don's face; the finger stops, clearly apart")


SHOTS = {"6.1": s61, "6.2": s62, "6.3a": lambda: s63("a"), "6.3b": lambda: s63("b"), "6.4": s64, "6.5": s65, "6.6": s66, "6.7": s67, "6.8": s68,
         "6.7b": s67b, "6.9": s69, "6.9b": s69b, "6.10a": s610a, "6.10b": s610b}
def _with_glow(fn):                         # 15 Dec: the robot in the throne lights it (its screen's glow)
    def spec():
        sp = fn()
        sp["robot_glow"] = screen_pt()
        return sp
    return spec


for _sid in ("6.1", "6.3a", "6.4", "6.5", "6.6", "6.7", "6.7b"):
    SHOTS[_sid] = _with_glow(SHOTS[_sid])
CAMS = {"6.1": "W", "6.2": "T (K2)", "6.3a": "W\u2032", "6.3b": "E\u2032", "6.4": "T push", "6.5": "T", "6.6": "T", "6.7": "T", "6.8": "S",
        "6.7b": "T", "6.9": "W", "6.9b": "I", "6.10a": "T", "6.10b": "L"}


def still(sid, _orig=A1.still):
    im, f, n = _still(sid, _orig)
    import rv_board4_patch as P                               # 15 Dec: per-shot patches on the finished still (opt-in)
    return P.apply(sid, im), f, n


def _still(sid, _orig):
    sp = A1.SHOTS[sid]()
    if "file" in sp:                                          # a locked key frame: shown as it is
        import rv_scale
        f = sp["file"]
        if rv_scale.S[0] != 1:                                # 21 Dec, the 1080 master: the same key drawn natively at 2x
            f = f.replace(".png", "_%dx.png" % rv_scale.S[0])   # (rv_K2_v7_2x.png; PSNR 34.6 against the locked 540)
            assert os.path.exists(f), "no %dx key: %s" % (rv_scale.S[0], f)
        return Image.open(f).convert("RGB"), [], sp["note"]
    if sp.get("robot_glow"):                                  # 15 Dec: the robot's screen lights the throne (glows and
        import rv_night_bp as N                               # lights at its screen, this still only)
        keep_face, keep_night = N.ROBOT_FACE, N.night
        N.ROBOT_FACE = sp["robot_glow"]
        N.night = lambda cam, before=None, robot=False: keep_night(cam, before, robot=True)
        try:
            return _orig(sid)
        finally:
            N.ROBOT_FACE, N.night = keep_face, keep_night
    return _orig(sid)


if __name__ == "__main__":
    A1.SHOTS.update(SHOTS); A1.CAMS.update(CAMS)
    A1.still = still
    sids = sys.argv[1:] or list(SHOTS)
    A1.sheet(os.path.join(EP, "rv_board4_act6_v1.png"), sids, "act VI v1")
