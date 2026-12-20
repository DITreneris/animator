"""Approved. (E16): board v4, act VII on the canon room (14 Dec): 7.1a, 7.1b, 7.2 (the seam).
Same machine as act I (rv_board4_act1.still).

Frame 0 in board v4 has the TOMORROW ticket on the crown (Tomas's grill pick A), turned there by Father in 6.10a, so
7.1 has no caster wedge (script v8). 7.1b is 1.1a's drawing without the gripper; 7.2 IS 1.1a (one function: the seam).

  python3 rv_board4_act7.py   ->  ../the-review/rv_board4_act7_v1.png (+ /tmp/rv_b4_<sid>.png)
"""
import math
import os
import sys

import rv_board4_act1 as A1
import rv_board4_act6 as A6
import rv_board4 as B
import rv_set_bp as S
import rv_props2 as p2
import rv_poses as rpo
import rv_layouts as RL
import canon_enforce as CE

for _job in ("quiet", "sheet_hold"):
    try:
        CE.job(_job)
    except RuntimeError:                          # sheet_hold is drawn by held_sheet (rv_layouts.SHEET_HOLD)
        pass

EP = B.EP
STATE = dict(tag="TOMORROW", chair="none", needle="red", mug="none")


REPORT_LEFT = [True]          # 20 Dec (Tomas B): the report's tail in the hanging hand (screen left); False = 7b's D-report


def s71a(key="2"):
    def draw(k):
        import don_ps as dp
        import hands_lr
        import rv_hands as rh
        hands_lr.figure()
        x, f = A6.DON_6R
        B.contact(k, x, f, 34)
        face, look = {"1": ("neutral", (0.3, 1.0)), "2": ("grin", (0.6, -1.0))}[key]   # review 15 Dec: the decision (pleased shut his eyes: the look was lost)
        import rv_gemini_hands as gh
        pid = "D-report2" if REPORT_LEFT[0] else "D-report"     # 20 Dec (Tomas B): the report in his right hand,
        gem = pid in gh.POSES_ON                               # the mug in his left (on the hip), as in 1.2
        hi = 0 if REPORT_LEFT[0] else 1                        # 20 Dec (step 7b, D5): both hands = the Gemini paint
        o, held = rh.without_hands(k, lambda: dp.don(k, x, f, 0.60, (-8, 0, 60, -100), face, look,
                                                     hands=False), (0, 1) if gem else (hi,))
        if gem:
            pc = gh.props_only(); pc.__enter__()
        try:
            RL.held_sheet(k, held[hi], lambda k_, P: p2.report(k_, P[0], P[1] + 20 * 1.3, 1.3, u=0.0),
                          "the report's tail", 40, 50, pose="PINCH")
        finally:
            if gem:
                pc.__exit__(None, None, None)
        if gem:
            gh.lay(k, pid, x, f, 0.60, "don")
        return {"don": o["head"]}
    cw = A1._cam("W")
    if REPORT_LEFT[0]:                                         # 20 Dec (Tomas A): the report hangs lower in his right
        cw = (cw[0], cw[1] + 22.0 / cw[2], cw[2])              # hand: the frame up ~22 px, out of the bottom quarter
    return dict(cam=cw, state=STATE, behind=[], draw=draw, hands="don: quiet, sheet_hold",
                note={"1": "a1: the room empty; the report's spilled tail picked up, folded once: his eyes down on it",
                      "2": "a2: his eyes up to REVIEW TOMORROW on the crown; pleased: the work or the chair? the chair"}[key])


HEEL_SHORT = (536, 744)       # b0 (review 15 Dec): the heel a finger short of the knob, up and right of it
HEEL_FOOT = (527, 752)        # old (sprawl) units: the heel's corner on the knob's top (world (503, 430))
TIP = 0.14                    # a proper recline (Tomas: "turi sujudėti normaliai, bet nenukristi"), as 5.10
PIVOT = (430, 478)            # the throne's own pivot (dh_props.ceo_chair rotates about its floor point)


def _sprawl(k, foot=None, face="squint"):
    o = A1.moved(k, A1.OLD2NEW[0], A1.DY_SEAT, lambda: rpo.don_sprawl(k, "T", report=True, foot=foot, face=face))
    return (o["head"][0] + A1.OLD2NEW[0], o["head"][1] + A1.DY_SEAT)


def s71b(key):
    def draw(k):
        if key == "1":                                       # he and the throne tip together about its pivot
            c = k.c
            c.save(); c.translate(*PIVOT); c.rotate(TIP); c.translate(-PIVOT[0], -PIVOT[1])
            try:
                hd = _sprawl(k, HEEL_FOOT, "pleased")              # review 15 Dec: a smaller satisfaction than smug
            finally:
                c.restore()
            hx, hy = hd[0] - PIVOT[0], hd[1] - PIVOT[1]       # the head point turned with him (for the face zone)
            hd = (PIVOT[0] + hx * math.cos(TIP) - hy * math.sin(TIP), PIVOT[1] + hx * math.sin(TIP) + hy * math.cos(TIP))
            return {"don": hd}
        if key == "0":
            return {"don": _sprawl(k, HEEL_SHORT, "neutral")}
        return {"don": _sprawl(k)}
    st = dict(STATE, throne_lean=TIP) if key == "1" else STATE
    notes = {"0": "b0: without moving his upper body he feels for the lever with his heel: a finger short",
             "1": "b1: too lazy to sit up, he presses the red lever down with his heel: the throne tips back properly, "
                  "he rides it, quietly pleased (legs row `heel`)",
             "2": "b2: it springs up; he stays on, the paper over his belly, chin down, eyes shut (1.1a's drawing, the "
                  "robot not yet there)"}
    return dict(cam=A1._cam("T"), state=st, behind=[], draw=draw, hands="don: quiet, quiet", note=notes[key])


def s72():
    sp = A1.SHOTS["1.1a"]()
    sp["note"] = "= 1.1a (the same function, pixel-identical): the robot's gripper from behind the throne closes on the lever's knob -> frame 0"
    return sp


SHOTS = {"7.1a1": lambda: s71a("1"), "7.1a2": lambda: s71a("2"), "7.1b0": lambda: s71b("0"), "7.1b1": lambda: s71b("1"), "7.1b2": lambda: s71b("2"), "7.2": s72}
CAMS = {"7.1a1": "W", "7.1a2": "W", "7.1b0": "T", "7.1b1": "T", "7.1b2": "T", "7.2": "T (= 1.1a)"}


if __name__ == "__main__":
    A1.SHOTS.update(SHOTS); A1.CAMS.update(CAMS)
    sids = sys.argv[1:] or list(SHOTS)
    A1.sheet(os.path.join(EP, "rv_board4_act7_v1.png"), sids, "act VII v1")
