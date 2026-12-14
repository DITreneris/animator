"""Approved. (E16): board v4, act VII on the canon room (14 Dec): 7.1a, 7.1b, 7.2 (the seam).
Same machine as act I (rv_board4_act1.still).

Frame 0 in board v4 has the TOMORROW ticket on the crown (Tomas's grill pick A), turned there by Father in 6.10a, so
7.1 has no caster wedge (script v8). 7.1b is 1.1a's drawing without the gripper; 7.2 IS 1.1a (one function: the seam).

  python3 rv_board4_act7.py   ->  ../the-review/rv_board4_act7_v1.png (+ /tmp/rv_b4_<sid>.png)
"""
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


def s71a():
    def draw(k):
        import don_ps as dp
        import hands_lr
        import rv_hands as rh
        hands_lr.figure()
        x, f = A6.DON_6R
        B.contact(k, x, f, 34)
        o, held = rh.without_hands(k, lambda: dp.don(k, x, f, 0.60, (-8, 0, 60, -100), "neutral", (1, -0.3),
                                                     hands=False), (1,))
        RL.held_sheet(k, held[1], lambda k_, P: p2.report(k_, P[0], P[1] + 20 * 1.3, 1.3, u=0.0),
                      "the report's tail", 40, 50, pose="PINCH")
        return {"don": o["head"]}
    return dict(cam=A1._cam("W"), state=STATE, behind=[], draw=draw, hands="don: quiet, sheet_hold",
                note="a: the room empty; Don has picked up the report's spilled tail, folded once; his eyes on the "
                "throne (the TOMORROW ticket on the crown, as Father left it)")


def s71b():
    def draw(k):
        o = A1.moved(k, A1.OLD2NEW[0], A1.DY_SEAT, lambda: rpo.don_sprawl(k, "T", report=True))
        return {"don": (o["head"][0] + A1.OLD2NEW[0], o["head"][1] + A1.DY_SEAT)}
    return dict(cam=A1._cam("T"), state=STATE, behind=[], draw=draw, hands="don: quiet, quiet",
                note="b: across the throne, legs over the right armrest, the paper over his belly, chin down, eyes "
                "shut (1.1a's drawing, the robot not yet there)")


def s72():
    sp = A1.SHOTS["1.1a"]()
    sp["note"] = "= 1.1a (the same function, pixel-identical): the robot's gripper from behind the throne closes on the lever's knob -> frame 0"
    return sp


SHOTS = {"7.1a": s71a, "7.1b": s71b, "7.2": s72}
CAMS = {"7.1a": "W", "7.1b": "T", "7.2": "T (= 1.1a)"}


if __name__ == "__main__":
    A1.SHOTS.update(SHOTS); A1.CAMS.update(CAMS)
    sids = sys.argv[1:] or list(SHOTS)
    A1.sheet(os.path.join(EP, "rv_board4_act7_v1.png"), sids, "act VII v1")
